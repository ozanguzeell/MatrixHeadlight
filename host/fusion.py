"""YOLO bbox + parlak nokta algilama fuzyonu.

Mantik:
  1. YOLO bir arac bbox'i bulduysa, o bbox ICINDEKI parlak noktalari al.
  2. YOLO'dan bbox yoksa: parlak noktalari atla (false positive onlemi).
  3. Sonuc: gerçekten arac olan bolgelerdeki far x-koordinatlari.

Ana fonksiyon: fuse(boxes, bright_xs, img_width, img_height) -> list[float]
"""
from __future__ import annotations

from detector_yolo import BBox

# Bbox'in ne kadarinin goruntu alani kapladiginda "tum ekran" sayilip
# atilacagi (gunduzleri veya yanlislikla tum sahne eslendiginde).
MAX_BBOX_AREA_FRAC = 0.70


def _bbox_contains(box: BBox, x: float, y: float) -> bool:
    return box.x1 <= x <= box.x2 and box.y1 <= y <= box.y2


def fuse(boxes: list[BBox],
         bright_xs: list[float],
         img_width: int,
         img_height: int) -> list[float]:
    """Arac bbox'lari icindeki parlak noktalarin x-koordinatlarini doner.

    boxes     : YOLO'dan gelen arac tespitleri
    bright_xs : parlak nokta algilamasindan gelen x listesi
    Donus     : gerçek karsi arac farlari olarak kabul edilen x degerleri
    """
    if not boxes or not bright_xs:
        return []

    img_area = img_width * img_height
    valid_sources: list[float] = []

    for x in bright_xs:
        # Parlak noktanin y'si: goruntunun alt yarisinda aranir
        # (arac farlari ufuk cizgisi altinda gorulur)
        y_est = img_height * 0.6  # tahmini y; bbox yuksekligi genis tutulur

        for box in boxes:
            box_area = box.width * box.height
            if box_area / img_area > MAX_BBOX_AREA_FRAC:
                continue  # devasa bbox'lar atilir
            # x-ekseninde bbox icinde mi? (y esnemeli tutulur)
            if box.x1 <= x <= box.x2:
                valid_sources.append(x)
                break

    return valid_sources


def draw_fusion_debug(frame_bgr,
                      boxes: list[BBox],
                      bright_xs: list[float],
                      fused_xs: list[float],
                      led_weights: list[float]) -> None:
    """Debug goruntusu: bbox, parlak nokta ve aktif LED bandini cizer."""
    import cv2
    import numpy as np
    h, w = frame_bgr.shape[:2]

    # YOLO bbox'lari (sari)
    for b in boxes:
        cv2.rectangle(frame_bgr, (b.x1, b.y1), (b.x2, b.y2), (0, 200, 255), 2)

    # Parlak noktalar (yesil dikey cizgi)
    for x in bright_xs:
        cv2.line(frame_bgr, (int(x), 0), (int(x), h), (0, 255, 0), 1)

    # Fuzyon sonuclari (kirmizi dikey cizgi)
    for x in fused_xs:
        cv2.line(frame_bgr, (int(x), 0), (int(x), h), (0, 0, 255), 2)

    # LED kararma bandi (alt serit)
    band_h = 30
    band_y = h - band_h
    for i, w_val in enumerate(led_weights):
        # w_val: 0=tam parlak, 1=tam karanlik; burada parlaklik gosterilir
        brightness = 1.0 - w_val
        seg_w = w // len(led_weights)
        x1 = i * seg_w
        color_val = int(brightness * 255)
        cv2.rectangle(frame_bgr,
                      (x1, band_y), (x1 + seg_w, h),
                      (color_val, color_val, color_val), -1)
        cv2.line(frame_bgr, (x1, band_y), (x1, h), (100, 100, 100), 1)
