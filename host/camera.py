"""Kamera / video okuma sarmalayici.

Iki kaynak destekler:
  - Canli kamera (int index, ornegin 0 veya 1)
  - Video dosyasi (str path, ornegin "../videos/yol.mp4")

Video dosyasinda dongu (loop) destegi vardir — juri sunumu icin uygun.
"""
from __future__ import annotations

import time
from pathlib import Path
from typing import Union

import cv2
import numpy as np

DEFAULT_WIDTH  = 1280
DEFAULT_HEIGHT = 720
DEFAULT_FPS    = 30

CameraSource = Union[int, str, Path]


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
    def __init__(self,
                 source: CameraSource = 0,
                 width: int = DEFAULT_WIDTH,
                 height: int = DEFAULT_HEIGHT,
                 fps: int = DEFAULT_FPS,
                 loop: bool = True):
        """source: int (kamera indeksi) veya str/Path (video dosyasi)
        loop: video dosyasi sona erince basa donsun mu (juri demosu icin)"""
        self._is_video = not isinstance(source, int)
        self._loop = loop

        if self._is_video:
            path_str = str(source)
            if not Path(path_str).exists():
                raise FileNotFoundError(f"Video dosyasi bulunamadi: {path_str}")
            self.cap = cv2.VideoCapture(path_str)
            if not self.cap.isOpened():
                raise RuntimeError(f"Video acilamadi: {path_str}")
            # Video dosyasinda boyut/FPS degistirilmez, dosyadan okunur
            self._width  = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            self._height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            self._fps    = self.cap.get(cv2.CAP_PROP_FPS) or DEFAULT_FPS
            self._frame_interval = 1.0 / self._fps
            self._last_frame_t = 0.0
            print(f"[camera] Video: {Path(path_str).name} "
                  f"({self._width}x{self._height} @ {self._fps:.1f} FPS, "
                  f"loop={'evet' if loop else 'hayir'})")
        else:
            self.cap = cv2.VideoCapture(int(source), cv2.CAP_DSHOW)
            if not self.cap.isOpened():
                raise RuntimeError(f"Kamera {source} acilamadi. "
                                   f"Mevcut kameralar: {list_cameras()}")
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH,  width)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
            self.cap.set(cv2.CAP_PROP_FPS,          fps)
            self.cap.set(cv2.CAP_PROP_AUTO_EXPOSURE, 0.25)  # manual mode
            self._width  = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            self._height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            self._fps    = fps

    @property
    def is_video(self) -> bool:
        return self._is_video

    @property
    def width(self) -> int:
        return self._width

    @property
    def height(self) -> int:
        return self._height

    @property
    def fps(self) -> float:
        return self._fps

    def read(self) -> np.ndarray:
        """Bir kare okur. Video dosyasinda gercek zamanli oynatim icin
        kare araliklarini bekler."""
        if self._is_video:
            # Gercek zamanli oynatim icin frame araligi kadar bekle
            now = time.perf_counter()
            wait = self._frame_interval - (now - self._last_frame_t)
            if wait > 0:
                time.sleep(wait)
            self._last_frame_t = time.perf_counter()

            ok, frame = self.cap.read()
            if not ok:
                if self._loop:
                    # Video sonuna geldi, basa sar
                    self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    ok, frame = self.cap.read()
                    if not ok:
                        raise RuntimeError("Video loop basarisiz oldu.")
                else:
                    raise RuntimeError("Video sona erdi.")
            return frame
        else:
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
