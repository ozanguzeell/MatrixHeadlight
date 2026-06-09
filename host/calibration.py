"""Kalibrasyon araci: her LED'in kamera goruntusu uzerindeki x-pikselini olcer.

Nasil calisir:
  1. ESP32'yi USB ile bagla.
  2. Karlik bir ortamda LED'leri 3-5 metre uzaktaki bir yuzey (duvar, zemin)
     ile karsilikli konumlandir. Kamera LED'lerin gormesi gereken yonu gormeli.
  3. Calistir:  python calibration.py
  4. Script her LED'i sirayla yaker, kameradan parlak nokta x'ini kaydeder.
  5. config/calibration.json olarak kaydeder.

Interaktif mod (--interactive): her LED'i aktiflestirir, Enter'a basinca
otomatik okuma yapar. Boylece kullanici her LED'in dogru yuzey noktasini
aydinlattigini gorebilir.

Otomatik mod (--auto, varsayilan): LED'leri 0.8 saniye araliklarla otomatik
gec er, hicbir kullanici mudahalesi gerekmez.
"""
from __future__ import annotations

import argparse
import json
import time
from datetime import datetime
from pathlib import Path

import cv2
import numpy as np

from camera import Camera, list_cameras
from serial_link import MatrixHeadlightLink, NUM_LEDS

CONFIG_DIR  = Path(__file__).parent.parent / "config"
OUTPUT_PATH = CONFIG_DIR / "calibration.json"

SETTLE_S   = 0.6   # LED'in stabilize olmasi icin bekleme suresi (saniye)
CAPTURE_N  = 5     # Ortalama alinacak kare sayisi
BLUR_K     = 9     # Parlak nokta bulmadan once Gauss blur kernel boyutu
MIN_PEAK   = 200   # Gecerli parlak nokta icin minimum piksel yogunlugu (0-255)


def find_bright_centroid(gray: np.ndarray) -> tuple[float | None, np.ndarray]:
    """Gri goruntude en parlak bolgenin x-merkezini doner.

    Donus: (x_center veya None, debug_goruntu_BGR)
    """
    blurred = cv2.GaussianBlur(gray, (BLUR_K, BLUR_K), 0)
    _, peak_val, _, peak_loc = cv2.minMaxLoc(blurred)

    debug = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    if peak_val < MIN_PEAK:
        cv2.putText(debug, f"UYARI: cok karanlik (peak={peak_val:.0f})",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        return None, debug

    # Esikleme ile sadece parlak bolge
    thresh_val = int(peak_val * 0.85)
    _, mask = cv2.threshold(blurred, thresh_val, 255, cv2.THRESH_BINARY)

    # Moment ile centroid
    M = cv2.moments(mask)
    if M["m00"] == 0:
        return None, debug
    cx = M["m10"] / M["m00"]
    cy = M["m01"] / M["m00"]

    cv2.circle(debug, (int(cx), int(cy)), 12, (0, 255, 0), 2)
    cv2.line(debug, (int(cx), 0), (int(cx), gray.shape[0]), (0, 255, 0), 1)
    cv2.putText(debug, f"x={cx:.1f}  peak={peak_val:.0f}",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    return cx, debug


def capture_centroid_avg(cam: Camera, n: int = CAPTURE_N) -> tuple[float | None, np.ndarray]:
    """n kare ortalamasiyla centroid doner. Son kareyi debug goruntu olarak verir."""
    frames = []
    for _ in range(n):
        frames.append(cam.read_gray())
        time.sleep(0.03)
    avg = np.mean(frames, axis=0).astype(np.uint8)
    return find_bright_centroid(avg)


def calibrate(link: MatrixHeadlightLink, cam: Camera, interactive: bool) -> list[float]:
    """12 LED'in x-piksellerini olcer ve liste olarak doner."""
    centers: list[float | None] = [None] * NUM_LEDS

    print(f"\nKalibrasyon basliyor ({NUM_LEDS} LED).")
    print("Kamera goruntusu acilacak — q ile iptal edebilirsin.\n")

    for i in range(NUM_LEDS):
        # Sadece bu LED'i yak
        values = [0] * NUM_LEDS
        values[i] = 255
        link.send_brightness(values)
        print(f"  LED {i:2d} (GPIO {_gpio(i)}) aktif...", end="", flush=True)

        time.sleep(SETTLE_S)

        if interactive:
            print(" [Enter'a bas]", end="", flush=True)
            # Canli onizleme goster
            while True:
                frame_gray = cam.read_gray()
                cx, debug = find_bright_centroid(frame_gray)
                label = f"LED {i} | Enter=kaydet  q=iptal"
                cv2.putText(debug, label, (10, debug.shape[0] - 15),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 1)
                cv2.imshow("Kalibrasyon", debug)
                key = cv2.waitKey(30) & 0xFF
                if key == ord('\r') or key == ord('\n') or key == 13:
                    centers[i] = cx
                    break
                if key == ord('q'):
                    link.send_uniform(255)
                    cv2.destroyAllWindows()
                    raise KeyboardInterrupt("Kullanici iptal etti.")
        else:
            cx, debug = capture_centroid_avg(cam)
            centers[i] = cx
            cv2.imshow("Kalibrasyon", debug)
            cv2.waitKey(1)

        status = f"x={centers[i]:.1f}" if centers[i] is not None else "OKUNAMADI"
        print(f"  -> {status}")

    link.send_uniform(255)
    cv2.destroyAllWindows()
    return centers


def _gpio(i: int) -> int:
    pins = [19, 32, 21, 18, 33, 13, 17, 25, 23, 16, 26, 27]
    return pins[i]


def save_calibration(centers: list[float | None], img_width: int) -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)

    missing = [i for i, c in enumerate(centers) if c is None]
    if missing:
        print(f"\nUYARI: {len(missing)} LED okunamadi: {missing}")
        print("Bu LED'ler icin komsu LED'lerin ortalamasi kullanilacak.")
        # Eksik degerleri lineer interpolasyonla doldur
        xs = list(range(NUM_LEDS))
        known_i = [i for i in xs if centers[i] is not None]
        known_v = [centers[i] for i in known_i]
        filled = list(np.interp(xs, known_i, known_v))
    else:
        filled = [float(c) for c in centers]

    # Monotonik kontrolu (LED'ler soldan saga siralanmali)
    ordered = all(filled[i] < filled[i + 1] for i in range(NUM_LEDS - 1))
    if not ordered:
        print("\nUYARI: LED x-degerleri monotonik degil! Fiziksel siralama "
              "bekleniyor (soldan saga artan x). Kalibrasyon hatalı olabilir.")

    data = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "num_leds": NUM_LEDS,
        "image_width": img_width,
        "led_x_pixels": filled,
        "gpio_pins": [_gpio(i) for i in range(NUM_LEDS)],
    }
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"\nKalibrasyon kaydedildi: {OUTPUT_PATH}")
    print("LED x-merkezleri (soldan saga):")
    for i, x in enumerate(filled):
        print(f"  LED {i:2d} (GPIO {_gpio(i)}): x = {x:.1f} px")


def main() -> None:
    p = argparse.ArgumentParser(description="Matrix Headlight kalibrasyon araci")
    p.add_argument("--port", help="ESP32 seri portu (otomatik bulamazsa)")
    p.add_argument("--cam", type=int, default=0,
                   help="Kamera indeksi (varsayilan 0)")
    p.add_argument("--interactive", action="store_true",
                   help="Her LED icin Enter'a basarak onay al (varsayilan: otomatik)")
    p.add_argument("--list-cameras", action="store_true",
                   help="Mevcut kameralari listele ve cik")
    args = p.parse_args()

    if args.list_cameras:
        cams = list_cameras()
        print("Mevcut kamera indeksleri:", cams if cams else "yok")
        return

    print("ESP32'ye baglaniliyor...")
    with MatrixHeadlightLink(port=args.port) as link:
        print(f"Bagli: {link.port}")
        print(f"Kamera {args.cam} aciliyor...")
        with Camera(index=args.cam) as cam:
            print(f"Cozunurluk: {cam.width}x{cam.height}")
            try:
                centers = calibrate(link, cam, interactive=args.interactive)
                save_calibration(centers, cam.width)
            except KeyboardInterrupt:
                print("\nKalibrasyon iptal edildi.")


if __name__ == "__main__":
    main()
