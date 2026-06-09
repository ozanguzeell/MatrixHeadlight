"""Parlak nokta algilayici.

Adaptif esikleme: karenin en parlak noktasinin belirli yuzdesi esik olur.
Boylece kamera otomatik pozlamasi algilamayi bozmaz.

Ana fonksiyonlar:
  - detect_spots(frame) -> list[BrightSpot]   (yeni; x, y, area iceren)
  - detect(frame) -> list[float]              (eski uyumluluk; sadece x'ler)
"""
from __future__ import annotations

from dataclasses import dataclass

import cv2
import numpy as np

BLUR_KERNEL    = (7, 7)
PEAK_RATIO     = 0.88    # Maksimum parlaklığın bu oranı esik (0-1)
MIN_PEAK_ABS   = 80      # Bu degerden dusuk max parlaklik -> bos sonuc
MIN_AREA_PX    = 15      # Bu alandan kucuk lekeler gurultu
MAX_AREA_FRAC  = 0.20    # Goruntu alaninin bu kadarindan buyuk lekeler atilir


@dataclass
class BrightSpot:
    x: float       # merkez x (piksel)
    y: float       # merkez y (piksel)
    area: float    # alan (piksel^2)


def detect_spots(frame_bgr: np.ndarray,
                 peak_ratio: float = PEAK_RATIO,
                 debug: bool = False) -> list[BrightSpot]:
    """Parlak noktalari (x, y, area) olarak doner."""
    gray    = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, BLUR_KERNEL, 0)

    _, max_val, _, _ = cv2.minMaxLoc(blurred)
    if max_val < MIN_PEAK_ABS:
        return []

    thresh_val = int(max_val * peak_ratio)
    _, mask = cv2.threshold(blurred, thresh_val, 255, cv2.THRESH_BINARY)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL,
                                   cv2.CHAIN_APPROX_SIMPLE)

    img_area = frame_bgr.shape[0] * frame_bgr.shape[1]
    max_area = img_area * MAX_AREA_FRAC

    spots: list[BrightSpot] = []
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < MIN_AREA_PX or area > max_area:
            continue
        M = cv2.moments(cnt)
        if M["m00"] == 0:
            continue
        cx = M["m10"] / M["m00"]
        cy = M["m01"] / M["m00"]
        spots.append(BrightSpot(cx, cy, area))
        if debug:
            print(f"  [bright] x={cx:.1f}  y={cy:.1f}  alan={area:.0f}px  "
                  f"esik={thresh_val}  max={max_val:.0f}")
    return spots


def detect(frame_bgr: np.ndarray,
           peak_ratio: float = PEAK_RATIO,
           debug: bool = False) -> list[float]:
    """Eski API: sadece x-koordinatlarini doner."""
    return [s.x for s in detect_spots(frame_bgr, peak_ratio, debug)]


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
