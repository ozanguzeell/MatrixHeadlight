"""Matrix Headlight - ana real-time dongu.

Baslatma:
    python main.py [--port COM5] [--no-yolo] [--no-debug] [--video PATH]

--no-yolo    : YOLO devre disi, sadece parlak nokta algilama
--no-debug   : Debug penceresini gizle (headless mod)
--video PATH : Canli kamera yerine video dosyasi kullan (juri demosu icin)
               Ornek: --video ../videos/yol1.mp4
--no-loop    : Video sonunda basa donme, programi sonlandir
--no-flip    : Kamerayi/videoyu yatay cevirme

Cikis: Ctrl+C veya debug penceresi aciksa 'q' tusu.
"""
from __future__ import annotations

import argparse
import time

import cv2

import config
from camera import Camera
from detector_brightspot import detect as detect_bright, draw_detections
from detector_headlight import detect_headlights, draw_road_region
from mapper import LEDMapper
from serial_link import MatrixHeadlightLink
from fusion import fuse, draw_fusion_debug

NUM_LEDS = 12


def build_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Matrix Headlight ana dongusu")
    p.add_argument("--port",     help="ESP32 COM portu")
    p.add_argument("--no-yolo",  action="store_true", help="YOLO devre disi")
    p.add_argument("--no-debug", action="store_true", help="Debug penceresi gosterme")
    p.add_argument("--video",    help="Canli kamera yerine video dosyasi kullan")
    p.add_argument("--no-loop",  action="store_true",
                   help="Video sonunda basa donme")
    p.add_argument("--no-flip",  action="store_true",
                   help="Goruntuyu yatay cevirme (video icin kullanis)")
    return p.parse_args()


def main() -> None:
    args = build_args()
    show_debug = config.SHOW_DEBUG_WINDOW and not args.no_debug

    # --- Detector / mapper yukle ---
    mapper = LEDMapper()

    yolo = None
    if not args.no_yolo:
        try:
            from detector_yolo import YOLODetector
            yolo = YOLODetector(use_cuda=config.YOLO_USE_CUDA)
            print("YOLO yuklendi.")
        except FileNotFoundError as e:
            print(f"UYARI: {e}")
            print("--no-yolo ile veya modeli yukledikten sonra tekrar deneyin.")
            return

    # --- Donanim baglantilari ---
    print("ESP32 baglantisi kuruluyor...")
    with MatrixHeadlightLink(port=args.port) as link:
        print(f"Bagli: {link.port}")

        # Video dosyasi mi yoksa canli kamera mi?
        source = args.video if args.video else config.CAMERA_INDEX

        with Camera(source=source,
                    width=config.CAMERA_WIDTH,
                    height=config.CAMERA_HEIGHT,
                    fps=config.CAMERA_FPS,
                    loop=not args.no_loop) as cam:
            print(f"Kaynak: {'video' if cam.is_video else 'kamera'} "
                  f"{cam.width}x{cam.height}")
            # Mapper'a gercek goruntu genisligini bildir (LED merkezleri eslesir)
            mapper.set_image_width(cam.width)
            print("Baslatildi. Cikmak icin Ctrl+C veya 'q'.")

            # Video dosyasinda genelde flip gerekmez; --no-flip ile zorla kapatilabilir
            do_flip = config.CAMERA_FLIP_H and not cam.is_video and not args.no_flip


            frame_no   = 0
            yolo_boxes: list = []
            yolo_last_hit = -10000   # son YOLO basari kare numarasi
            hold_count = 0           # kac karedir kaynak yok
            last_target = [255] * NUM_LEDS
            t_prev     = time.perf_counter()

            try:
                while True:
                    frame = cam.read()
                    if do_flip:
                        frame = cv2.flip(frame, 1)
                    frame_no += 1

                    # --- YOLO (her N karede bir) + bbox kaliciligi ---
                    if yolo is not None and (frame_no % config.YOLO_SKIP_FRAMES == 0):
                        new_boxes = yolo.detect(frame)
                        if new_boxes:
                            # Yeni tespit -> guncelle
                            yolo_boxes = new_boxes
                            yolo_last_hit = frame_no
                        elif frame_no - yolo_last_hit > config.YOLO_PERSIST_FRAMES:
                            # Uzun suredir tespit yok -> bbox'i unut
                            yolo_boxes = []
                        # else: son bbox'i tutmaya devam et (flicker onleme)

                    # --- LED segmentlerini belirle ---
                    # Hibrit pipeline:
                    #   * Far algilayici HER ZAMAN gorsel olarak calisir
                    #     (ekranda yesil cizgi/halka). Bu jurinin gormesi icin.
                    #   * LED kararma karari:
                    #       - YOLO arac bulduysa  -> sadece YOLO bbox'i kullan
                    #         (boylece sokak lambasi false positive LED'leri etkilemez)
                    #       - YOLO arac bulmadiysa -> yedek olarak far algilayiciya
                    #         dus (uzak araclari yakalamak icin)
                    active_leds: set[int] = set()
                    headlight_xs: list[float] = []   # her zaman gosterim icin
                    bright_xs_debug: list[float] = []
                    led_source = "YOK"               # debug etiketi

                    if yolo is not None:
                        # Her iki detector ayni anda calisir
                        headlight_xs = detect_headlights(frame, debug=False)
                        yolo_active_boxes = [b for b in yolo_boxes
                                              if b.width >= config.MIN_BBOX_WIDTH]

                        # 1) YOLO bbox'larindan gelen LED'ler
                        for box in yolo_active_boxes:
                            for i in mapper.bbox_to_led_indices(box.x1, box.x2):
                                active_leds.add(i)

                        # 2) Far algilayicisindan gelen LED'ler — YOLO bbox'i
                        #    icindeki farlari atla (cunku zaten kapsanmis).
                        #    Bu sayede yan dukkani algilarsa LED kapanir ama
                        #    YOLO'nun bulamadigi uzak arac da yakalanir.
                        for x in headlight_xs:
                            inside_yolo = any(b.x1 <= x <= b.x2
                                              for b in yolo_active_boxes)
                            if not inside_yolo:
                                active_leds.add(mapper.pixel_to_led_index(x))

                        # Debug etiketi
                        if yolo_active_boxes and headlight_xs:
                            led_source = "YOLO+FAR"
                        elif yolo_active_boxes:
                            led_source = "YOLO"
                        elif headlight_xs:
                            led_source = "FAR"
                    else:
                        bright_xs_debug = detect_bright(frame, debug=False)
                        for x in bright_xs_debug:
                            active_leds.add(mapper.pixel_to_led_index(x))
                        led_source = "BRIGHTSPOT"

                    # --- LED hesabi: binary + komsu yayilimi + hold ---
                    if active_leds:
                        hold_count = 0
                        target = [255] * NUM_LEDS
                        for idx in active_leds:
                            lo = max(0, idx - config.NEIGHBOR_SPREAD)
                            hi = min(NUM_LEDS - 1, idx + config.NEIGHBOR_SPREAD)
                            for j in range(lo, hi + 1):
                                target[j] = 0
                        last_target = target
                    else:
                        hold_count += 1
                        if hold_count <= config.HOLD_FRAMES:
                            target = last_target   # kaynakta kalki, hold suresi dolana dek bekle
                        else:
                            target = [255] * NUM_LEDS
                            last_target = target

                    # Donanim PWM'i ters: 0=tam parlak, 255=sonuk
                    link.send_brightness([255 - v for v in target])

                    # --- FPS hesapla ---
                    t_now = time.perf_counter()
                    fps = 1.0 / max(t_now - t_prev, 1e-6)
                    t_prev = t_now

                    # --- Debug goruntu ---
                    if show_debug:
                        dbg = frame.copy()
                        if yolo is not None:
                            # Yol bolgesi (ince gri dikdortgen)
                            dbg = draw_road_region(dbg)
                            # YOLO bbox'lari (sari)
                            for box in yolo_boxes:
                                cv2.rectangle(dbg, (box.x1, box.y1),
                                              (box.x2, box.y2), (0, 200, 255), 2)
                                cv2.putText(dbg, f"{box.conf:.2f}",
                                            (box.x1, box.y1 - 6),
                                            cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                                            (0, 200, 255), 1)
                            # Far tespitleri (yesil dikey cizgi + cember)
                            dbg = draw_detections(dbg, headlight_xs, color=(0, 255, 0))
                        # No-yolo modu: parlak noktalari ciz (kirmizi)
                        dbg = draw_detections(dbg, bright_xs_debug, color=(0, 0, 255))

                        # LED durum bandi (alt serit): beyaz=acik, siyah=kapali
                        h, w = dbg.shape[:2]
                        band_h = 30
                        seg_w  = w // NUM_LEDS
                        for i, duty in enumerate(target):
                            x1 = i * seg_w
                            color = (255, 255, 255) if duty == 255 else (0, 0, 0)
                            cv2.rectangle(dbg,
                                          (x1, h - band_h), (x1 + seg_w - 1, h),
                                          color, -1)
                            cv2.line(dbg, (x1, h - band_h), (x1, h), (100, 100, 100), 1)
                            # LED indeks numarasi (band uzerinde)
                            txt_color = (0, 0, 0) if duty == 255 else (200, 200, 200)
                            cv2.putText(dbg, str(i),
                                        (x1 + seg_w // 2 - 6, h - 10),
                                        cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                                        txt_color, 1)

                        cv2.putText(dbg, f"FPS: {fps:.1f}", (10, 25),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
                        mode = f"LED kaynak: {led_source}" if yolo else "BrightOnly"
                        cv2.putText(dbg, mode, (10, 55),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)

                        cv2.imshow("Matrix Headlight", dbg)
                        key = cv2.waitKey(1) & 0xFF
                        if key == ord('q'):
                            break
                        elif key == ord(' '):
                            # PAUSE: bir tusa basana kadar bekle
                            cv2.putText(dbg, "DURDU - SPACE devam, N kareyi gec",
                                        (10, 90), cv2.FONT_HERSHEY_SIMPLEX,
                                        0.6, (0, 255, 255), 2)
                            cv2.imshow("Matrix Headlight", dbg)
                            while True:
                                k = cv2.waitKey(50) & 0xFF
                                if k == ord(' '):     # devam
                                    break
                                elif k == ord('n'):   # sonraki kareye gec
                                    break
                                elif k == ord('q'):
                                    raise KeyboardInterrupt

            except KeyboardInterrupt:
                pass
            finally:
                link.send_uniform(255)  # cikista LED'leri tam ac
                cv2.destroyAllWindows()
                print("\nKapatildi.")


if __name__ == "__main__":
    main()
