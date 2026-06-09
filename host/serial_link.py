"""ESP32 Matrix Headlight serial baglantisi.

Protokol (16 byte):
    [0xAA][0x55][b0][b1]...[b11][CRC8]

CRC8 polinomu: 0x07, init 0x00 (firmware ile ayni).
"""
from __future__ import annotations

import time
from typing import Iterable, Optional, Sequence

import serial
from serial.tools import list_ports

NUM_LEDS = 12
HEADER = bytes((0xAA, 0x55))
DEFAULT_BAUD = 115200
PACKET_LEN = 2 + NUM_LEDS + 1  # 16


def crc8(data: bytes) -> int:
    """Polinom 0x07, init 0x00 (firmware ile birebir ayni)."""
    crc = 0
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = ((crc << 1) ^ 0x07) & 0xFF if (crc & 0x80) else (crc << 1) & 0xFF
    return crc


def find_esp32_port() -> Optional[str]:
    """ESP32 USB-UART seri portunu bulmaya calisir.

    CP210x veya CH340 cipleri Silicon Labs / WCH VID'leriyle gelir.
    Bulamazsa None doner; kullanici elle vermeli.
    """
    candidates = []
    for p in list_ports.comports():
        desc = (p.description or "").lower()
        manuf = (p.manufacturer or "").lower()
        if any(k in desc or k in manuf for k in
               ("cp210", "ch340", "ch9102", "silicon labs", "wch", "esp32")):
            candidates.append(p.device)
    return candidates[0] if candidates else None


class MatrixHeadlightLink:
    """ESP32 firmware'a 12 LED parlakligini gonderir.

    Watchdog firmware tarafinda 200 ms; sistemin LED'leri kontrol etmeye
    devam etmesi icin en az ~50-100 ms'de bir send_brightness() cagrilmali.
    """

    def __init__(self, port: Optional[str] = None, baud: int = DEFAULT_BAUD,
                 timeout: float = 0.1):
        if port is None:
            port = find_esp32_port()
            if port is None:
                raise RuntimeError(
                    "ESP32 portu otomatik bulunamadi. "
                    "Elle port belirtin (orn. COM5 veya /dev/ttyUSB0)."
                )
        self.port = port
        self.ser = serial.Serial(port, baud, timeout=timeout)
        # ESP32 reset bazi kartlarda ~1.5 sn aliyor; bos beklemek yerine
        # ilk paketi denemeden once kisa bir tampon birakmak yeterli.
        time.sleep(0.2)

    def close(self) -> None:
        if self.ser and self.ser.is_open:
            self.ser.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    @staticmethod
    def build_packet(values: Sequence[int]) -> bytes:
        if len(values) != NUM_LEDS:
            raise ValueError(f"{NUM_LEDS} deger bekleniyor, {len(values)} geldi")
        body = bytes(int(v) & 0xFF for v in values)
        return HEADER + body + bytes((crc8(body),))

    def send_brightness(self, values: Sequence[int]) -> None:
        self.ser.write(self.build_packet(values))

    def send_uniform(self, value: int) -> None:
        self.send_brightness([value] * NUM_LEDS)

    def read_log_lines(self) -> Iterable[str]:
        """Firmware tarafindan gelen ASCII log satirlari (debug icin)."""
        if self.ser.in_waiting:
            try:
                raw = self.ser.read(self.ser.in_waiting)
                yield from raw.decode("utf-8", errors="ignore").splitlines()
            except Exception:
                return
