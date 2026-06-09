"""YOLOv8n ONNX tabanli arac algilayici.

ultralytics paketi KULLANILMAZ. OpenCV DNN veya onnxruntime ile dogrudan
ONNX modeli calistirilir. RTX 3060 icin CUDAExecutionProvider secilir.

Model: yolov8n.onnx  (models/ klasorunde olmali)
  - Indirmek icin: python detector_yolo.py --export   (bir kez yapilir)
  - COCO sinifi filtresi: car, truck, bus, motorcycle

Ana fonksiyon: detect(frame_bgr) -> list[BBox]
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

import cv2
import numpy as np

MODELS_DIR  = Path(__file__).parent.parent / "models"
MODEL_PATH  = MODELS_DIR / "yolov8n.onnx"

INPUT_SIZE  = 640          # Standart YOLOv8 girisi; CPU'da hizli
try:
    import config as _cfg
    CONF_THRESH = _cfg.YOLO_CONF
except Exception:
    CONF_THRESH = 0.50     # Fallback
NMS_THRESH  = 0.45         # NMS IOU esigi

# COCO sinif indeksleri (arac kategorileri)
VEHICLE_CLASS_IDS = {1, 2, 3, 5, 7}  # bicycle, car, motorcycle, bus, truck


@dataclass
class BBox:
    x1: int
    y1: int
    x2: int
    y2: int
    conf: float
    class_id: int

    @property
    def cx(self) -> float:
        return (self.x1 + self.x2) / 2.0

    @property
    def cy(self) -> float:
        return (self.y1 + self.y2) / 2.0

    @property
    def width(self) -> int:
        return self.x2 - self.x1

    @property
    def height(self) -> int:
        return self.y2 - self.y1


class YOLODetector:
    def __init__(self, model_path: Path = MODEL_PATH, use_cuda: bool = True):
        if not model_path.exists():
            raise FileNotFoundError(
                f"YOLO modeli bulunamadi: {model_path}\n"
                "  python detector_yolo.py --export   komutuyla indirin."
            )
        self._load_model(model_path, use_cuda)

    def _load_model(self, path: Path, use_cuda: bool) -> None:
        try:
            import onnxruntime as ort
            providers = []
            if use_cuda:
                avail = ort.get_available_providers()
                if "CUDAExecutionProvider" in avail:
                    providers.append("CUDAExecutionProvider")
                    print("YOLO: CUDA (RTX 3060) kullaniliyor.")
                else:
                    print("YOLO: CUDA bulunamadi, CPU kullaniliyor.")
            providers.append("CPUExecutionProvider")

            self._session = ort.InferenceSession(str(path), providers=providers)
            self._input_name = self._session.get_inputs()[0].name
            self._backend = "onnxruntime"

        except ImportError:
            # onnxruntime yuklu degilse OpenCV DNN'e dusunce
            print("YOLO: onnxruntime bulunamadi, OpenCV DNN kullaniliyor (sadece CPU).")
            net = cv2.dnn.readNetFromONNX(str(path))
            if use_cuda and cv2.cuda.getCudaEnabledDeviceCount() > 0:
                net.setPreferableBackend(cv2.dnn.DNN_BACKEND_CUDA)
                net.setPreferableTarget(cv2.dnn.DNN_TARGET_CUDA)
                print("YOLO: OpenCV CUDA backend aktif.")
            self._net = net
            self._backend = "opencv"

    def _preprocess(self, frame_bgr: np.ndarray) -> tuple[np.ndarray, float, int, int]:
        h, w = frame_bgr.shape[:2]
        scale = INPUT_SIZE / max(h, w)
        new_h, new_w = int(h * scale), int(w * scale)
        resized = cv2.resize(frame_bgr, (new_w, new_h))

        # Padding ile 640x640 kareye tamponla
        padded = np.zeros((INPUT_SIZE, INPUT_SIZE, 3), dtype=np.uint8)
        padded[:new_h, :new_w] = resized

        blob = padded.astype(np.float32) / 255.0
        blob = blob.transpose(2, 0, 1)           # HWC -> CHW
        blob = np.expand_dims(blob, axis=0)       # CHW -> NCHW
        return blob, scale, w, h

    def _postprocess(self, output: np.ndarray,
                     scale: float, orig_w: int, orig_h: int) -> list[BBox]:
        # YOLOv8 cikisi: [1, 84, 8400] -> [8400, 84]
        predictions = output[0].T  # (8400, 84)
        cx_a  = predictions[:, 0]
        cy_a  = predictions[:, 1]
        w_a   = predictions[:, 2]
        h_a   = predictions[:, 3]
        scores = predictions[:, 4:]  # (8400, 80)

        class_ids = np.argmax(scores, axis=1)
        confidences = scores[np.arange(len(scores)), class_ids]

        vehicle_mask = np.isin(class_ids, list(VEHICLE_CLASS_IDS))
        conf_mask    = confidences >= CONF_THRESH
        mask = vehicle_mask & conf_mask

        if not np.any(mask):
            return []

        cx_f  = cx_a[mask] / scale
        cy_f  = cy_a[mask] / scale
        w_f   = w_a[mask]  / scale
        h_f   = h_a[mask]  / scale
        confs = confidences[mask]
        cids  = class_ids[mask]

        boxes_xywh = np.stack([cx_f - w_f / 2, cy_f - h_f / 2, w_f, h_f], axis=1)
        indices = cv2.dnn.NMSBoxes(
            boxes_xywh.tolist(), confs.tolist(), CONF_THRESH, NMS_THRESH
        )
        if len(indices) == 0:
            return []

        results = []
        for idx in np.array(indices).flatten():
            x1 = int(max(0, cx_f[idx] - w_f[idx] / 2))
            y1 = int(max(0, cy_f[idx] - h_f[idx] / 2))
            x2 = int(min(orig_w - 1, cx_f[idx] + w_f[idx] / 2))
            y2 = int(min(orig_h - 1, cy_f[idx] + h_f[idx] / 2))
            results.append(BBox(x1, y1, x2, y2, float(confs[idx]), int(cids[idx])))
        return results

    def detect(self, frame_bgr: np.ndarray) -> list[BBox]:
        blob, scale, w, h = self._preprocess(frame_bgr)

        if self._backend == "onnxruntime":
            output = self._session.run(None, {self._input_name: blob})[0]
        else:
            self._net.setInput(blob)
            output = self._net.forward()

        return self._postprocess(output, scale, w, h)


def draw_boxes(frame_bgr: np.ndarray, boxes: list[BBox]) -> np.ndarray:
    NAMES = {1: "bicycle", 2: "car", 3: "motorcycle", 5: "bus", 7: "truck"}
    out = frame_bgr.copy()
    for b in boxes:
        label = f"{NAMES.get(b.class_id, str(b.class_id))} {b.conf:.2f}"
        cv2.rectangle(out, (b.x1, b.y1), (b.x2, b.y2), (0, 200, 255), 2)
        cv2.putText(out, label, (b.x1, b.y1 - 6),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 200, 255), 1)
    return out


# ---- Model export yardimcisi (bir kez calistirilir) ----------------------

def export_model(model_name: str = "yolov8s") -> None:
    """YOLOv8 modelini ONNX'e cevirir.

    model_name: "yolov8n" (hizli, az dogru) veya "yolov8s" (yavas, daha dogru)
    Uzak/gece araclari icin "yolov8s" onerilir.

    ultralytics paketi sadece bu export adimi icin kullanilir.
    """
    try:
        from ultralytics import YOLO
    except ImportError:
        print("Export icin: pip install ultralytics")
        return

    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    print(f"{model_name} indiriliyor ve {INPUT_SIZE}x{INPUT_SIZE} ONNX'e donusturuluyor...")
    model = YOLO(f"{model_name}.pt")
    model.export(format="onnx", imgsz=INPUT_SIZE, opset=12, simplify=True)

    import shutil, glob
    onnx_files = glob.glob(f"{model_name}.onnx") + glob.glob("runs/**/*.onnx", recursive=True)
    if onnx_files:
        # MODEL_PATH "yolov8n.onnx" ariyor; dosya adini sabit yap
        dest = MODELS_DIR / "yolov8n.onnx"  # detector_yolo bu adi ariyor
        shutil.move(onnx_files[0], dest)
        print(f"Model kopyalandi: {dest}")
        print(f"NOT: Dosya adi 'yolov8n.onnx' olarak kaydedildi (sistem bu adi ariyor),")
        print(f"     ama icerigi {model_name} modeli.")
    else:
        print("ONNX dosyasi bulunamadi; manuel olarak models/ klasorune kopyalayin.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--export", action="store_true",
                    help="ONNX'e export et")
    ap.add_argument("--model", default="yolov8s",
                    help="Model adi: yolov8n (hizli), yolov8s (varsayilan, daha dogru)")
    ap.add_argument("--test", help="Test icin goruntu dosyasi yolu")
    args = ap.parse_args()

    if args.export:
        export_model(args.model)
    elif args.test:
        img = cv2.imread(args.test)
        if img is None:
            print(f"Goruntu acilamadi: {args.test}")
        else:
            det = YOLODetector()
            boxes = det.detect(img)
            print(f"{len(boxes)} arac bulundu:")
            for b in boxes:
                print(f"  {b}")
            cv2.imshow("YOLO", draw_boxes(img, boxes))
            cv2.waitKey(0)
    else:
        print("--export veya --test <dosya> kullanin.")
