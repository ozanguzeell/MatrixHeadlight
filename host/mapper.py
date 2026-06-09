"""Piksel x-koordinatini LED segmentine esler.

Kalibrasyon verisi (calibration.json) yuklenince:
  - pixel_to_led_index(x) -> hangi LED en yakin
  - pixel_to_led_weights(x) -> 12 uzunluklu agirlik dizisi (kararma miktarlari)

Agirlik dizisi softmax-benzeri bir Gaussian dagilimiyla komsu LED'leri de
kismi karatir, boylece kararma bandinin kenarlari kesmez gorunmez.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Optional

NUM_LEDS = 12
CALIBRATION_PATH = Path(__file__).parent.parent / "config" / "calibration.json"


def default_calibration(img_width: int = 1280) -> dict:
    """Goruntu genisligini 12 esit dilime bolen varsayilan kalibrasyon.

    Fiziksel kalibrasyon yapilmadan da sistemi test etmeye yarar.
    LED'lerin gercek optik acilariyla birebir usmayabilir ama el feneri
    ve fonksiyonel testler icin yeterlidir.
    """
    step = img_width / NUM_LEDS
    centers = [step * (i + 0.5) for i in range(NUM_LEDS)]
    return {
        "timestamp": "varsayilan-lineer",
        "num_leds": NUM_LEDS,
        "image_width": img_width,
        "led_x_pixels": centers,
        "gpio_pins": [19, 32, 21, 18, 33, 13, 17, 25, 23, 16, 26, 27],
    }


class LEDMapper:
    def __init__(self, calibration_path: Path = CALIBRATION_PATH):
        self._cal = self._load(calibration_path)
        self._centers: list[float] = self._cal["led_x_pixels"]
        self._img_width: int = self._cal["image_width"]

    @staticmethod
    def _load(path: Path) -> dict:
        if not path.exists():
            print(f"[mapper] Kalibrasyon dosyasi yok ({path.name}), "
                  "varsayilan lineer esleme kullaniliyor.")
            return default_calibration()
        with open(path, encoding="utf-8") as f:
            return json.load(f)

    @property
    def image_width(self) -> int:
        return self._img_width

    def pixel_to_led_index(self, x: float) -> int:
        """Piksel x konumuna en yakin LED indeksini doner."""
        return int(min(range(NUM_LEDS),
                       key=lambda i: abs(self._centers[i] - x)))

    def set_image_width(self, w: int) -> None:
        """Gercek goruntu genisligini ayarla; LED merkezleri yeniden hesaplanir.
        Varsayilan kalibrasyon (calibration.json yok) modunda gereklidir."""
        if self._cal.get("timestamp") == "varsayilan-lineer" and w != self._img_width:
            self._img_width = w
            step = w / NUM_LEDS
            self._centers = [step * (i + 0.5) for i in range(NUM_LEDS)]

    def _led_segment(self, i: int) -> tuple[float, float]:
        """LED i'nin kapladigi x araligi (sol komsu merkezi - sag komsu merkezi
        ortasi). En sol/sag LED icin 0 ve img_width sinirlari kullanilir."""
        if i == 0:
            left = 0.0
        else:
            left = (self._centers[i - 1] + self._centers[i]) / 2.0
        if i == NUM_LEDS - 1:
            right = float(self._img_width)
        else:
            right = (self._centers[i] + self._centers[i + 1]) / 2.0
        return left, right

    def bbox_to_led_indices(self, x1: float, x2: float) -> list[int]:
        """Bbox'in x aralığına KISMEN DAHI dokunan tum LED indekslerini doner.

        Eski mantik (sadece LED merkezi bbox icinde): bbox kenarinda olan
        LED'leri kaciriyordu. Yeni mantik: LED'in segmenti (kapsama alani)
        bbox ile cakisiyorsa o LED dahildir.
        """
        leds: list[int] = []
        for i in range(NUM_LEDS):
            seg_left, seg_right = self._led_segment(i)
            # Iki aralik cakisma kontrolu
            if seg_right > x1 and seg_left < x2:
                leds.append(i)
        if not leds:
            cx = (x1 + x2) / 2.0
            leds = [self.pixel_to_led_index(cx)]
        return leds

    def pixel_to_led_weights(self, x: float,
                              sigma_frac: float = 0.08) -> list[float]:
        """12 uzunluklu kararma agirlik dizisi doner.

        sigma_frac: Gaussian genisliginin goruntu genisligine orani.
                    0.08 = goruntu genisliginin %8'i.
                    Kucukse daha dar bant, buyukse komsu LED'lere tasar.
        """
        sigma = self._img_width * sigma_frac
        weights = [
            math.exp(-0.5 * ((self._centers[i] - x) / sigma) ** 2)
            for i in range(NUM_LEDS)
        ]
        return weights

    def brightness_array(self, x: float,
                          min_duty: int = 0,
                          sigma_frac: float = 0.08) -> list[int]:
        """Kararma konumuna gore 12 LED parlaklik degerini doner.

        x: kamera goruntusu uzerinde karsi aracin far x-pikseli
        min_duty: karartilan LED'lerin minimum parlaklik degeri (0..255)
        Donus degeri: [255, 255, kararma_degeri, 255, ...] seklinde tam
        parlakliktan min_duty'ye inen dizi.
        """
        weights = self.pixel_to_led_weights(x, sigma_frac)
        result = []
        for w in weights:
            # w=1 -> tam karartma (min_duty), w=0 -> tam parlak (255)
            duty = int(255 - (255 - min_duty) * w)
            result.append(max(min_duty, min(255, duty)))
        return result

    def multi_source_brightness(self,
                                 sources: list[float],
                                 min_duty: int = 0,
                                 sigma_frac: float = 0.08) -> list[int]:
        """Birden fazla isiik kaynagi varsa en dusuk (en karanlik) degeri al."""
        if not sources:
            return [255] * NUM_LEDS
        combined = [255] * NUM_LEDS
        for x in sources:
            arr = self.brightness_array(x, min_duty, sigma_frac)
            for i in range(NUM_LEDS):
                combined[i] = min(combined[i], arr[i])
        return combined
