"""Manuel LED test scripti.

Kullanim:
    python test_pattern.py knight             # knight rider animasyonu
    python test_pattern.py wave               # sinus dalgasi
    python test_pattern.py all 200            # hepsi parlaklik 200
    python test_pattern.py off                # hepsi 0
    python test_pattern.py one 6 0            # LED 6'yi 0, digerlerini 255
    python test_pattern.py one 3 0 --base 80  # digerleri 80, LED 3 = 0

Watchdog 200 ms; bu script sureki paket gonderir (loop), Ctrl+C ile cikilir.
"""
from __future__ import annotations

import argparse
import math
import sys
import time

from serial_link import MatrixHeadlightLink, NUM_LEDS

SEND_INTERVAL = 0.05  # 20 Hz


def cmd_knight(link: MatrixHeadlightLink) -> None:
    pos = 0
    direction = 1
    while True:
        values = [0] * NUM_LEDS
        values[pos] = 255
        link.send_brightness(values)
        time.sleep(0.08)
        pos += direction
        if pos == NUM_LEDS - 1 or pos == 0:
            direction = -direction


def cmd_wave(link: MatrixHeadlightLink) -> None:
    t0 = time.time()
    while True:
        t = time.time() - t0
        values = [
            int(127 + 127 * math.sin(2 * math.pi * (i / NUM_LEDS) + t * 2.0))
            for i in range(NUM_LEDS)
        ]
        link.send_brightness(values)
        time.sleep(SEND_INTERVAL)


def cmd_all(link: MatrixHeadlightLink, value: int) -> None:
    while True:
        link.send_uniform(value)
        time.sleep(SEND_INTERVAL)


def cmd_one(link: MatrixHeadlightLink, idx: int, value: int, base: int) -> None:
    if not 0 <= idx < NUM_LEDS:
        sys.exit(f"LED indeksi 0..{NUM_LEDS-1} araliginda olmali")
    while True:
        values = [base] * NUM_LEDS
        values[idx] = value
        link.send_brightness(values)
        time.sleep(SEND_INTERVAL)


def main() -> None:
    p = argparse.ArgumentParser(description="Matrix Headlight LED test scripti")
    p.add_argument("--port", help="ESP32 seri portu (otomatik bulamazsa)")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("knight")
    sub.add_parser("wave")
    sub.add_parser("off")

    a = sub.add_parser("all")
    a.add_argument("value", type=int)

    o = sub.add_parser("one")
    o.add_argument("idx", type=int)
    o.add_argument("value", type=int)
    o.add_argument("--base", type=int, default=255)

    args = p.parse_args()

    with MatrixHeadlightLink(port=args.port) as link:
        print(f"Bagli: {link.port}. Cikmak icin Ctrl+C.")
        try:
            if args.cmd == "knight":
                cmd_knight(link)
            elif args.cmd == "wave":
                cmd_wave(link)
            elif args.cmd == "off":
                cmd_all(link, 0)
            elif args.cmd == "all":
                cmd_all(link, args.value)
            elif args.cmd == "one":
                cmd_one(link, args.idx, args.value, args.base)
        except KeyboardInterrupt:
            print("\nCikiliyor.")


if __name__ == "__main__":
    main()
