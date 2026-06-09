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
