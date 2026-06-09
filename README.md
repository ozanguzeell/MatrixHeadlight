# Matrix Headlight System

Camera-based adaptive LED headlight control system. Detects oncoming vehicles in real time using AI and dims only the relevant LED segments — preventing glare without leaving the driver in the dark.

---

## How It Works

A laptop runs the Python host application, which processes video input frame by frame. It uses a hybrid detection pipeline (YOLOv8n + a custom headlight detector) to locate oncoming vehicles and determine which of the 12 LEDs should be dimmed. The brightness commands are sent over USB serial to an ESP32 microcontroller, which drives each LED independently using PWM.

```
Video Input → YOLO + Headlight Detector → LED Mapping → Serial (USB) → ESP32 → 12 LEDs
```

---

## Project Structure

```
MatrixHeadlight/
├── host/                   # Python host application (runs on laptop)
│   ├── main.py             # Entry point — main loop
│   ├── config.py           # All tunable parameters
│   ├── camera.py           # Video/camera input handler
│   ├── detector_yolo.py    # YOLOv8n ONNX vehicle detector
│   ├── detector_headlight.py  # Threshold-based headlight detector
│   ├── detector_brightspot.py # Bright spot fallback detector
│   ├── fusion.py           # Merges YOLO + headlight detector decisions
│   ├── mapper.py           # Maps pixel coordinates to LED indices
│   ├── serial_link.py      # Sends 16-byte packets to ESP32
│   └── test_pattern.py     # Hardware test utility
│
├── firmware/               # ESP32 firmware (PlatformIO / Arduino)
│   └── src/
│       └── main.cpp        # LEDC PWM control, serial parser, watchdog
│
├── videos/                 # Demo video files
└── models/                 # ONNX model files
```

---

## Requirements

### Python (host)

Python 3.10+

```bash
pip install opencv-python onnxruntime-gpu pyserial numpy
```

> Use `onnxruntime` instead of `onnxruntime-gpu` if you don't have a CUDA-capable GPU.

### ESP32 Firmware

- [PlatformIO](https://platformio.org/) (VS Code extension recommended)
- Board: `esp32dev`
- Framework: Arduino (via espressif32 @ 6.4.0)

Flash the firmware:
```bash
cd firmware
pio run --target upload
```

---

## Running the System

**1. Connect ESP32 via USB**

Find your COM port:
```bash
python -c "import serial.tools.list_ports; [print(p) for p in serial.tools.list_ports.comports()]"
```

**2. Run with a video file**
```bash
cd host
python main.py --port COM4 --video ..\videos\video1.mp4
```

**3. Run with live camera**
```bash
cd host
python main.py --port COM4
```

**Available arguments:**

| Argument | Description |
|----------|-------------|
| `--port COM4` | ESP32 serial port |
| `--video PATH` | Use a video file instead of live camera |
| `--no-yolo` | Disable YOLO, use headlight detector only |
| `--no-debug` | Hide the debug window |
| `--no-loop` | Don't loop the video |
| `--no-flip` | Disable horizontal flip |

**Controls (debug window):**
- `Q` — quit
- `Space` — pause / resume

---

## Serial Protocol

16-byte binary packet sent at 115200 baud:

| Byte | Content |
|------|---------|
| 0 | `0xAA` (sync) |
| 1 | `0x55` (sync) |
| 2–13 | LED brightness values (0–255, inverted PWM: 0 = full on, 255 = off) |
| 15 | CRC8 checksum (Dallas/Maxim polynomial) |

If no packet is received within **200 ms**, the ESP32 turns all LEDs fully on (fail-safe).

---

## Hardware

| Component | Details |
|-----------|---------|
| Microcontroller | ESP32 DevKit V1 |
| LEDs | 12 × 3W Power LEDs with 5° optical lenses |
| Driver | Transistor-based, one per LED (350 mA) |
| Communication | USB-UART bridge, 115200 baud |
| 3D Housing | Designed in Autodesk Fusion 360 |

**GPIO Pin Map:**

| LED | GPIO | LED | GPIO |
|-----|------|-----|------|
| 0 | 19 | 6 | 17 |
| 1 | 32 | 7 | 25 |
| 2 | 21 | 8 | 23 |
| 3 | 18 | 9 | 16 |
| 4 | 33 | 10 | 26 |
| 5 | 13 | 11 | 27 |

---

## Key Parameters (`host/config.py`)

| Parameter | Default | Description |
|-----------|---------|-------------|
| `YOLO_CONF` | `0.18` | Detection confidence threshold |
| `YOLO_PERSIST_FRAMES` | `25` | Frames to keep bbox after YOLO loss |
| `HOLD_FRAMES` | `8` | Frames to keep LED off after target loss (~270ms) |
| `NEIGHBOR_SPREAD` | `1` | Extra LEDs dimmed on each side of detected LED |
| `MIN_BBOX_WIDTH` | `20` | Minimum bbox width in pixels (noise filter) |

---

## Detection Pipeline

The system uses two detection methods that work together:

**Method 1 — YOLOv8n (primary)**
Pre-trained on the COCO dataset. Detects cars, trucks, and buses. Runs at ~30 FPS with a CUDA-capable GPU. Converted to ONNX format — no Ultralytics dependency required.

**Method 2 — Headlight Detector (fallback)**
Rule-based, no model. Looks for bright white/yellow regions in the lower half of the frame using brightness thresholding and HSV color filtering. Catches distant vehicles that YOLO may miss.

If YOLO finds a vehicle → use YOLO bounding box.
If YOLO finds nothing → fall back to the headlight detector.

---

## Author

**Vehbi Ozan GÜZEL** 
Software Engineering
Graduation Project — June 2026  
