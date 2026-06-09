"""Far (headlight) algilayici — YOLO arac bulamadiginda yedek detector.

YOLO gece araclarinin govdesini yutan parlak farlardan kaynakli kacirir.
Bu modul direkt FARLARI yakalar:

  1. Yol bolgesi maskesi (sokak dukkanlari, gokyuzu, on tampon disarda)
  2. Yuksek mutlak parlaklik (sadece *cok* parlak noktalar)
  3. Renk filtresi (kirmizi stop isiklari elenir)
  4. Boyut filtresi

Ana fonksiyon: detect_headlights(frame_bgr) -> list[float]
"""
from __future__ import annotations

import cv2
import numpy as np


# --- Yol bolgesi (goruntu boyutuna gore oran) ---
# Kenarlar biraz genisletildi ki gelen arac kenara dogru hareket ederken
# YOLO devreye girene kadar far algilayicisi tutmaya devam etsin.
ROAD_Y_TOP_FRAC    = 0.42   # ufuk hizasi sokak lambalarini eler
ROAD_Y_BOTTOM_FRAC = 0.85   # on tampon/hood'u eler ama biraz daha asagi
ROAD_X_LEFT_FRAC   = 0.12   # sol kenara dogru biraz daha geniş
ROAD_X_RIGHT_FRAC  = 0.88   # sag kenara dogru biraz daha geniş

# --- Parlaklik / boyut esikleri ---
MIN_ABS_BRIGHTNESS = 200     # gece kameralari icin makul
MIN_AREA_PX        = 20      # tek piksel gurultusu / kucuk parlamalar elenir
MAX_AREA_PX        = 1500    # buyuk parlak tabela/reklam panosu elenir

# --- Renk filtresi (HSV) - kirmizi pikselleri eler ---
RED_HUE_RANGE_1 = (0,   12)
RED_HUE_RANGE_2 = (168, 179)
RED_SAT_MIN     = 80
RED_VAL_MIN     = 100


def _build_road_mask(h: int, w: int) -> np.ndarray:
    mask = np.zeros((h, w), dtype=np.uint8)
    y1 = int(h * ROAD_Y_TOP_FRAC)
    y2 = int(h * ROAD_Y_BOTTOM_FRAC)
    x1 = int(w * ROAD_X_LEFT_FRAC)
    x2 = int(w * ROAD_X_RIGHT_FRAC)
    mask[y1:y2, x1:x2] = 255
    return mask


def _exclude_red(frame_bgr: np.ndarray) -> np.ndarray:
    """Kirmizi olmayan piksel maskesi doner."""
    hsv = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    is_red = (
        ((h <= RED_HUE_RANGE_1[1]) | (h >= RED_HUE_RANGE_2[0])) &
        (s >= RED_SAT_MIN) &
        (v >= RED_VAL_MIN)
    )
    return (~is_red).astype(np.uint8) * 255


def detect_headlights(frame_bgr: np.ndarray,
                       debug: bool = False) -> list[float]:
    """Far merkezlerinin x koordinatlarini doner."""
    h, w = frame_bgr.shape[:2]

    gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)

    road_mask    = _build_road_mask(h, w)
    nonred_mask  = _exclude_red(frame_bgr)
    _, bright_mask = cv2.threshold(gray, MIN_ABS_BRIGHTNESS, 255,
                                   cv2.THRESH_BINARY)

    combined = cv2.bitwise_and(bright_mask, road_mask)
    combined = cv2.bitwise_and(combined, nonred_mask)

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    combined = cv2.morphologyEx(combined, cv2.MORPH_CLOSE, kernel)

    contours, _ = cv2.findContours(combined, cv2.RETR_EXTERNAL,
                                   cv2.CHAIN_APPROX_SIMPLE)

    x_coords: list[float] = []
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < MIN_AREA_PX or area > MAX_AREA_PX:
            continue
        M = cv2.moments(cnt)
        if M["m00"] == 0:
            continue
        cx = M["m10"] / M["m00"]
        cy = M["m01"] / M["m00"]
        x_coords.append(cx)
        if debug:
            print(f"  [headlight] x={cx:.1f} y={cy:.1f} alan={area:.0f}")
    return x_coords


def draw_road_region(frame_bgr: np.ndarray) -> np.ndarray:
    """Yol bolgesi sinirlarini gosterir (debug icin)."""
    h, w = frame_bgr.shape[:2]
    y1 = int(h * ROAD_Y_TOP_FRAC)
    y2 = int(h * ROAD_Y_BOTTOM_FRAC)
    x1 = int(w * ROAD_X_LEFT_FRAC)
    x2 = int(w * ROAD_X_RIGHT_FRAC)
    out = frame_bgr.copy()
    cv2.rectangle(out, (x1, y1), (x2, y2), (255, 200, 0), 1)
    cv2.putText(out, "yol bolgesi", (x1 + 5, y1 + 18),
                cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 200, 0), 1)
    return out
