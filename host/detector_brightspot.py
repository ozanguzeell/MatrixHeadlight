"""Parlak nokta algilayici — YOLO olmaksizin hizli baseline.

Karanlik veya aydinlik ortamda far isigindan gelen parlak lekelerin
x-koordinatlarini bulur. Sabit esik yerine adaptif esikleme kullanir:
karenin en parlak noktasinin belirli bir yuzdesi esik olarak alinir.
Boylece kameranin otomatik pozlamasi algilamayi bozmaz.

Ana fonksiyon: detect(frame_bgr) -> list[float]
"""
from __future__ import annotations

import cv2
import numpy as np

BLUR_KERNEL    = (7, 7)
PEAK_RATIO     = 0.88    # Maksimum parlaklığın bu oranı eşik olur (0-1)
                          # 0.88: en parlak yerin %88'inden yukarisi isaretlenir
MIN_PEAK_ABS   = 80      # Bu degerden dusuk maksimum parlaklik -> hicbir sey yok
MIN_AREA_PX    = 15      # Bu alandan kucuk lekeler gurultu sayilir
MAX_AREA_FRAC  = 0.20    # Goruntu alaninin bu kadarindan buyuk lekeler atilir


def detect(frame_bgr: np.ndarray,
           peak_ratio: float = PEAK_RATIO,
           debug: bool = False) -> list[float]:
    """Parlak noktalarin x-koordinatlarini doner.

    peak_ratio: max_parlaklık * peak_ratio => esik degeri.
    debug=True ise terminale tespit bilgisi yazdirir.
    """
    gray    = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, BLUR_KERNEL, 0)

    _, max_val, _, _ = cv2.minMaxLoc(blurred)

    if max_val < MIN_PEAK_ABS:
        return []

    thresh_val = int(max_val * peak_ratio)
    _, mask = cv2.threshold(blurred, thresh_val, 255, cv2.THRESH_BINARY)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL,
                                   cv2.CHAIN_APPROX_SIMPLE)

    img_area  = frame_bgr.shape[0] * frame_bgr.shape[1]
    max_area  = img_area * MAX_AREA_FRAC

    x_coords: list[float] = []
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < MIN_AREA_PX or area > max_area:
            continue
        M = cv2.moments(cnt)
        if M["m00"] == 0:
            continue
        cx = M["m10"] / M["m00"]
        x_coords.append(cx)
        if debug:
            cy = M["m01"] / M["m00"]
            print(f"  [bright] x={cx:.1f}  y={cy:.1f}  alan={area:.0f}px  "
                  f"esik={thresh_val}  max={max_val:.0f}")

    return x_coords


def draw_detections(frame_bgr: np.ndarray,
                    x_coords: list[float],
                    color: tuple[int, int, int] = (0, 255, 0)) -> np.ndarray:
    out = frame_bgr.copy()
    h = out.shape[0]
    for x in x_coords:
        xi = int(x)
        cv2.line(out, (xi, 0), (xi, h), color, 1)
        cv2.circle(out, (xi, h // 2), 8, color, 2)
    return out
