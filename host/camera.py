"""Kamera okuma sarmalayici.

LifeCam HD-3000 icin OpenCV VideoCapture kurar.
Kamera indexini otomatik bulmaya calisir; bulamazsa 0 dener.
"""
from __future__ import annotations

import cv2
import numpy as np

DEFAULT_WIDTH  = 1280
DEFAULT_HEIGHT = 720
DEFAULT_FPS    = 30


def list_cameras(max_index: int = 5) -> list[int]:
    """Acilabilir kamera indexlerini doner."""
    available = []
    for i in range(max_index):
        cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
        if cap.isOpened():
            available.append(i)
            cap.release()
    return available


class Camera:
    def __init__(self, index: int = 0,
                 width: int = DEFAULT_WIDTH,
                 height: int = DEFAULT_HEIGHT,
                 fps: int = DEFAULT_FPS):
        self.cap = cv2.VideoCapture(index, cv2.CAP_DSHOW)
        if not self.cap.isOpened():
            raise RuntimeError(f"Kamera {index} acilamadi. "
                               f"Mevcut kameralar: {list_cameras()}")
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH,  width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
        self.cap.set(cv2.CAP_PROP_FPS,          fps)
        # Otomatik pozlama kapat — kalibrasyonda tutarli parlaklik icin
        self.cap.set(cv2.CAP_PROP_AUTO_EXPOSURE, 0.25)  # 0.25 = manual mode
        self._width  = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self._height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    @property
    def width(self) -> int:
        return self._width

    @property
    def height(self) -> int:
        return self._height

    def read(self) -> np.ndarray:
        """Bir kare okur. Basarisizsa RuntimeError firlatir."""
        ok, frame = self.cap.read()
        if not ok:
            raise RuntimeError("Kameradan kare okunamadi.")
        return frame

    def read_gray(self) -> np.ndarray:
        return cv2.cvtColor(self.read(), cv2.COLOR_BGR2GRAY)

    def release(self) -> None:
        if self.cap.isOpened():
            self.cap.release()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.release()
