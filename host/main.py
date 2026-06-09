"""Matrix Headlight - ana real-time dongu.

Baslatma:
    python main.py [--port COM5] [--no-yolo] [--no-debug]

--no-yolo  : Sadece parlak nokta algilamasiyla calis (YOLO olmadan)
             Kalibre ortamda test ederken veya YOLO modeli yokken kullan.
--no-debug : Debug goruntusu gosterme (headless mod)

Cikis: Ctrl+C veya debug penceresi aciksa 'q' tusu.
"""
from __future__ import annotations

import argparse
import time

import cv2

import config
from camera import Camera
from detector_brightspot import detect as detect_bright, draw_detections
from mapper import LEDMapper
from serial_link import MatrixHeadlightLink
from fusion import fuse, draw_fusion_debug

NUM_LEDS = 12


def build_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Matrix Headlight ana dongusu")
    p.add_argument("--port",     help="ESP32 COM portu")
    p.add_argument("--no-yolo",  action="store_true", help="YOLO devre disi")
    p.add_argument("--no-debug", action="store_true", help="Debug penceresi gosterme")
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

        with Camera(index=config.CAMERA_INDEX,
                    width=config.CAMERA_WIDTH,
                    height=config.CAMERA_HEIGHT,
                    fps=config.CAMERA_FPS) as cam:
            print(f"Kamera: {cam.width}x{cam.height}")
            print("Baslatildi. Cikmak icin Ctrl+C veya 'q'.")


            frame_no   = 0
            yolo_boxes: list = []
            hold_count = 0          # kac karedir kaynak yok
            last_target = [255] * NUM_LEDS
            t_prev     = time.perf_counter()

            try:
                while True:
                    frame = cam.read()
                    if config.CAMERA_FLIP_H:
                        frame = cv2.flip(frame, 1)
                    frame_no += 1

                    # --- Parlak nokta algilama (her kare) ---
                    bright_xs = detect_bright(frame, debug=False)

                    # --- YOLO (her N karede bir) ---
                    if yolo is not None and (frame_no % config.YOLO_SKIP_FRAMES == 0):
                        yolo_boxes = yolo.detect(frame)

                    # --- Fuzyon ---
                    if yolo is not None:
                        fused = fuse(yolo_boxes, bright_xs, cam.width, cam.height)
                        sources = fused if fused else bright_xs
                    else:
                        sources = bright_xs

                    # --- LED hesabi: binary + komsu yayilimi + hold ---
                    if sources:
                        hold_count = 0
                        target = [255] * NUM_LEDS
                        for x in sources:
                            idx = mapper.pixel_to_led_index(x)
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
                        dbg = draw_detections(dbg, bright_xs)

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

                        cv2.putText(dbg, f"FPS: {fps:.1f}", (10, 25),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
                        mode = "YOLO+Bright" if yolo else "BrightOnly"
                        cv2.putText(dbg, mode, (10, 55),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)

                        cv2.imshow("Matrix Headlight", dbg)
                        if cv2.waitKey(1) & 0xFF == ord('q'):
                            break

            except KeyboardInterrupt:
                pass
            finally:
                link.send_uniform(255)  # cikista LED'leri tam ac
                cv2.destroyAllWindows()
                print("\nKapatildi.")


if __name__ == "__main__":
    main()
