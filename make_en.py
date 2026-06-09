# -*- coding: utf-8 -*-
"""
make_en.py
  dolu_rapor.docx  -->  rapor_english.docx
  Tum Turkce icerigi tek geciste Ingilizceye cevirir.
"""
import sys, io, shutil, copy
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
from docx import Document
from docx.oxml.ns import qn

SRC  = r"C:\Users\ozang\OneDrive\Desktop\MatrixHeadlight_son\dolu_rapor.docx"
DEST = r"C:\Users\ozang\OneDrive\Desktop\MatrixHeadlight_son\rapor_english.docx"
shutil.copy2(SRC, DEST)
doc = Document(DEST)

# ─────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────
def get_text(para):
    return "".join(r.text for r in para.runs if r.text)

def set_text(para, text: str):
    runs = para.runs
    if not runs:
        para.add_run(text)
        return
    runs[0].text = text
    for r in runs[1:]:
        r.text = ""

def ct(cell):
    return "".join(r.text for p in cell.paragraphs for r in p.runs if r.text)

def set_cell(cell, text: str):
    paras = cell.paragraphs
    if not paras:
        cell.add_paragraph(text)
        return
    runs = paras[0].runs
    if not runs:
        paras[0].add_run(text)
    else:
        runs[0].text = text
        for r in runs[1:]:
            r.text = ""
    for para in paras[1:]:
        for r in para.runs:
            r.text = ""

# ─────────────────────────────────────────────────────────
# ENGLISH CONTENT BLOCKS
# ─────────────────────────────────────────────────────────
TESEKKUR_EN = (
    "I sincerely thank my advisor Dr. Ogr. Uyesi Adem OZYAVAS and all my "
    "instructors for their invaluable support throughout this graduation project. "
    "I also extend my deepest gratitude to my friends who assisted me during the "
    "prototype development process, and to my family for their continuous moral "
    "and material support."
)

ETHICS_EN = (
    'I hereby declare that the study titled "Matrix Headlight System: '
    'Camera-Based Adaptive LED Headlight Control," prepared under the supervision '
    'of my advisor Dr. Ogr. Uyesi Adem OZYAVAS, that I obtained all required '
    'legal permissions for data collection and use, that I fully cited all '
    'information taken from other sources in the main text and references, that I '
    'did not falsify or fabricate research data or results, and that I acted in '
    'accordance with the principles of scientific research and ethics throughout '
    'my work. I accept all legal consequences if this declaration is proven false.'
)

APPROVAL_EN = (
    "The thesis prepared by Vehbi Ozan GUZEL was accepted on 01.06.2026 by the "
    "following jury as an Undergraduate Thesis in the Department of Computer "
    "Engineering, Faculty of Engineering and Natural Sciences, Istanbul Atlas "
    "University."
)

OZET_ABSTRACT_EN = (
    "In this study, a low-cost, open-source alternative to Matrix LED headlight "
    "systems found in modern premium vehicles has been designed and implemented. "
    "The developed system detects oncoming vehicles via a USB camera and "
    "automatically deactivates the corresponding LED segments, preventing glare "
    "for the oncoming driver."
    "\n\n"
    "The system consists of two main components: hardware and software. On the "
    "hardware side, an ESP32 DevKit V1 microcontroller, 12 x 3 W power LEDs, "
    "custom LED driver circuits, and 5-degree optical lens assemblies are used. "
    "Each LED is independently controlled at 5 kHz with 8-bit resolution through "
    "the ESP32 LEDC PWM peripheral; GPIO pins from left to right are "
    "19, 32, 21, 18, 33, 13, 17, 25, 23, 16, 26, 27."
    "\n\n"
    "On the software side, a Python-based host application has been developed. "
    "The image processing pipeline includes a YOLOv8n ONNX model "
    "(onnxruntime-gpu, CUDAExecutionProvider) as the primary detector and a "
    "threshold-based headlight detector as a fallback. Communication between the "
    "host and ESP32 is established over a 16-byte binary serial protocol "
    "incorporating CRC8 verification and a 200 ms watchdog."
    "\n\n"
    "The system operates in real time at approximately 30 FPS, correctly "
    "deactivates LED segments aligned with oncoming vehicles, and switches to a "
    "safe open state by automatically illuminating all LEDs at full brightness in "
    "the event of a hardware fault."
)

GIRIS_EN = (
    "Glare caused by the headlights of oncoming vehicles during nighttime driving "
    "poses a critical risk factor for traffic safety. To address this problem, "
    "automobile manufacturers have developed Matrix LED headlight systems over the "
    "past decade. These systems divide the headlight beam into numerous "
    "independently controllable LED segments, deactivating only those aligned with "
    "oncoming vehicles while keeping all others at full brightness. Commercial "
    "examples include the Audi Matrix LED (2013), Mercedes-Benz Multibeam LED, "
    "and BMW Laserlight [1, 2, 3]. However, these systems remain exclusive to "
    "premium vehicles due to high cost."
    "\n\n"
    "In this study, a low-cost, open-source, and scalable Matrix Headlight "
    "prototype consisting of an ESP32 DevKit V1 microcontroller, 12 x 3 W power "
    "LEDs, and a Python-based real-time image processing pipeline has been "
    "designed and implemented."
    "\n\n"
    "The main contributions of the project are:\n"
    "- 12-channel independent PWM control via the ESP32 LEDC peripheral,\n"
    "- Hybrid pipeline combining YOLOv8 ONNX with threshold-based headlight detection,\n"
    "- 16-byte serial protocol with CRC8 verification and a 200 ms watchdog,\n"
    "- Bounding-box overlap pixel-to-LED segment mapping algorithm,\n"
    "- Fail-safe mechanism that switches all LEDs to full brightness on hardware fault."
)

LITERATUR_EN = (
    "A review of the literature on Matrix LED headlight systems reveals that "
    "vehicle detection and headlight control are typically treated as two separate "
    "sub-problems."
    "\n\n"
    "In the field of vehicle detection, the YOLO algorithm by Redmon et al. "
    "(2016) [4] has become a primary approach for real-time object detection. "
    "YOLOv8 by Jocher et al. (2023) [5] offers higher accuracy and speed than "
    "previous versions. In this study, the YOLOv8n model was exported in ONNX "
    "format and executed with CUDA support using the onnxruntime-gpu library."
    "\n\n"
    "In automotive headlight control, Hamm et al. (2012) [6] conducted real-time "
    "vehicle detection for pixel-based headlight control. Bucher et al. (2003) [7] "
    "examined image processing and behavior planning for intelligent vehicles, "
    "demonstrating the contribution of adaptive lighting to driver safety."
    "\n\n"
    "On the embedded systems side, the suitability of the ESP32 microcontroller "
    "for real-time control was evaluated by Maier et al. (2021) [8]. Combined "
    "use of OpenCV-based image processing with object detection is covered by "
    "Bradski and Kaehler (2008) [9]. CRC standards [10] form the basis of the "
    "serial communication protocol design."
)

YONTEM_SIS_EN = (
    "The developed system consists of two main layers: (1) the hardware layer "
    "and (2) the software layer. The hardware layer comprises the ESP32 "
    "microcontroller, the LED array, and LED driver circuits; the software layer "
    "runs a Python-based host application. Communication between the two layers "
    "is achieved via a binary serial protocol over a USB-UART bridge."
)

YONTEM_DONANIM_EN = (
    "ESP32 DevKit V1: The ESP32, with a dual-core Xtensa LX6 architecture, "
    "240 MHz clock, and 520 KB SRAM, provides sufficient processing power to "
    "simultaneously manage 12 independent PWM channels. The LEDC peripheral "
    "operates at 5 kHz with 8-bit resolution. GPIO pin assignments are shown "
    "in Table 2.1."
    "\n\n"
    "LED Array: 12 white power LEDs rated at 3 W each are arranged horizontally "
    "side by side with 5-degree optical lens assemblies."
    "\n\n"
    "LED Driver Circuits: Since the ~350 mA current requirement of 3 W LEDs "
    "exceeds the ESP32 GPIO source current (12 mA), transistor-based driver "
    "circuits are used. The PWM signal is inverted: duty = 0 -> full brightness; "
    "duty = 255 -> LED off."
    "\n\n"
    "Camera: Microsoft LifeCam HD-3000, 1280x720 at 30 FPS, USB-connected."
)

YONTEM_PROTOKOL_EN = (
    "Communication between the host computer and the ESP32 takes place over a "
    "USB-UART bridge at 115200 baud. Each packet is 16 bytes:\n\n"
    "    [0xAA] [0x55] [b0] [b1] ... [b11] [CRC8]\n\n"
    "0xAA and 0x55 are synchronization bytes; b0-b11 are the brightness values "
    "(0-255, inverted PWM) for 12 LEDs; CRC8 is the error-detection byte "
    "computed with the Dallas/Maxim polynomial. A ring-buffer parser on the "
    "ESP32 manages packet synchronization. The watchdog switches all LEDs to "
    "duty = 255 (fail-safe open) if no valid packet is received within 200 ms."
)

YONTEM_BORU_EN = (
    "The image processing pipeline consists of the following steps:\n\n"
    "1. Frame acquisition: The Camera class reads frames from a USB camera or "
    "video file (1280x720 at 30 FPS).\n\n"
    "2. Pre-processing: cv2.flip is applied to compensate for camera mirroring.\n\n"
    "3. YOLO detection (primary): YOLOv8n ONNX runs on every frame, achieving "
    "approximately 30 FPS real-time operation with CUDA support.\n\n"
    "4. Headlight detection (fallback): detector_headlight finds headlight "
    "coordinates using a road region mask, brightness threshold, and red pixel filter.\n\n"
    "5. Hybrid decision: YOLO bounding boxes used when available; headlight "
    "detector used otherwise.\n\n"
    "6. LED mapping: x-coordinates converted to LED indices via bbox_to_led_indices.\n\n"
    "7. Hold mechanism: After source loss, LEDs remain deactivated for "
    "HOLD_FRAMES=8 frames (~270 ms at 30 FPS).\n\n"
    "8. Serial transmission: The 16-byte packet is sent to the ESP32."
)

YONTEM_YOLO_EN = (
    "The YOLOv8n model is pre-trained on the COCO dataset. At runtime the "
    "ultralytics package is not used; the model is exported in ONNX format "
    "(opset=12, imgsz=640) and run with onnxruntime-gpu (v1.26.0). Vehicle "
    "categories are filtered with VEHICLE_CLASS_IDS = {1, 2, 3, 5, 7} "
    "(bicycle, car, motorcycle, bus, truck). Confidence threshold: "
    "CONF_THRESH = 0.18; NMS threshold: NMS_THRESH = 0.45. "
    "YOLO_PERSIST_FRAMES = 25 retains the last valid bounding box during "
    "brief temporary losses."
    "\n\n"
    "Fallback headlight detector (detector_headlight): Distant vehicles may "
    "occasionally be missed by YOLO due to their small footprint. The fallback "
    "detector operates in four steps:\n"
    "- Road region mask: Sky, front bumper, and side regions are masked "
    "(ROAD_Y_TOP=0.42, ROAD_Y_BOTTOM=0.85, ROAD_X: 0.12-0.88).\n"
    "- Brightness threshold: Pixels above MIN_ABS_BRIGHTNESS=200 are selected.\n"
    "- Red pixel filter: Tail lights eliminated in HSV color space.\n"
    "- Contour analysis: Headlights passing the area filter (20-1500 px^2) are detected."
    "\n\n"
    "Pixel-to-LED segment mapping: A bounding-box coverage overlap approach "
    "converts detected x-coordinates to LED indices. Each LED coverage segment "
    "is the midpoint between adjacent LED centers. With NEIGHBOR_SPREAD=1, "
    "adjacent LEDs are also deactivated to smooth the transition region."
)

BULGULAR_DONANIM_EN = (
    "Startup animation test: The knight rider animation launched automatically "
    "at power-on confirmed that all 12 LED channels function correctly and PWM "
    "signals are generated as expected."
    "\n\n"
    "Serial protocol test: 16-byte packets with various brightness values were "
    "sent; LEDs responded correctly to the corresponding duty cycle values. "
    "Packets with intentionally corrupted CRC8 bytes were silently rejected by "
    "the ESP32."
    "\n\n"
    "Watchdog mechanism test: When the host application was stopped, the ESP32 "
    "successfully transitioned to the fail-safe open state by setting all LEDs "
    "to duty = 255 (full brightness) within 200 ms."
    "\n\n"
    "PWM inversion verification: The inverted driver logic (0 = full brightness, "
    "255 = off) is compensated in software via [255 - v for v in target], and "
    "the expected behavior was confirmed."
)

BULGULAR_YAZILIM_EN = (
    "Performance test: With onnxruntime-gpu v1.26.0 and CUDAExecutionProvider "
    "enabled, the system operates at 28-32 FPS. In CPU-only mode this drops "
    "to 5-7 FPS."
    "\n\n"
    "YOLO detection accuracy: With YOLO_CONF = 0.18, nearby vehicles are "
    "detected under almost all conditions. For distant vehicles YOLO occasionally "
    "misses; the headlight detector then takes over, preserving the integrity of "
    "the hybrid pipeline."
    "\n\n"
    "LED segment response: The bbox_to_led_indices function correctly computes "
    "all LED segments covered by the bounding box. The overlap-based mapping "
    "has resolved the issue of missing edge LEDs."
    "\n\n"
    "Hold mechanism test: Video analysis confirmed that LEDs remain deactivated "
    "for 8 frames (~267 ms) after the source disappears and then turn on "
    "smoothly. This mechanism effectively prevents LED flickering during "
    "detector transitions."
)

SONUC_GENEL_EN = (
    "In this study, a 12-segment Matrix Headlight prototype based on the ESP32 "
    "microcontroller has been successfully designed and implemented. The system "
    "detects oncoming vehicles in real time, automatically deactivates the "
    "corresponding LED segments, and thereby prevents glare for the oncoming "
    "driver."
    "\n\n"
    "Key achievements:\n"
    "- Real-time operation at approximately 30 FPS with 12-channel independent PWM control.\n"
    "- YOLOv8 ONNX + headlight detector hybrid architecture enables detection of "
    "both near and distant vehicles.\n"
    "- CRC8 protocol and 200 ms watchdog enhance system reliability.\n"
    "- Bounding-box overlap LED mapping has eliminated incorrect edge-segment mapping.\n"
    "- YOLO_PERSIST_FRAMES and HOLD_FRAMES prevent LED flickering during detector transitions."
    "\n\n"
    "The results demonstrate that Matrix LED headlight functionality can be "
    "implemented using low-cost embedded systems."
)

SONUC_GELECEK_EN = (
    "Limitations of the current system and possible improvements:\n\n"
    "- Specialized model for nighttime vehicle detection: The COCO dataset lacks "
    "sufficient nighttime scenarios. A model fine-tuned on nighttime datasets "
    "could improve distant vehicle detection.\n\n"
    "- Optical calibration tool: A routine measuring the mapping between actual "
    "LED angles and pixel coordinates would increase precision.\n\n"
    "- Predictive control: A strategy that initiates LED switching in advance "
    "based on vehicle speed and direction could reduce response time.\n\n"
    "- Finer-grained dimming can be achieved with a larger number of LED segments.\n\n"
    "- Embedded deployment: Porting to an SBC such as Raspberry Pi or Jetson Nano "
    "could enable in-vehicle operation."
)

# ─────────────────────────────────────────────────────────
# LOOKUP TABLE  (exact full-paragraph matches first)
# ─────────────────────────────────────────────────────────
EXACT = {}

# ── Kurumsal ────────────────────────────────────────────
EXACT["T.C."]  = "REPUBLIC OF TURKEY"
EXACT["T.C. "] = "REPUBLIC OF TURKEY"
EXACT["İSTANBUL ATLAS ÜNİVERSİTESİ"] = "ISTANBUL ATLAS UNIVERSITY"
EXACT["MÜHENDİSLİK VE DOĞA BİLİMLERİ FAKÜLTESİ"] = "FACULTY OF ENGINEERING AND NATURAL SCIENCES"
EXACT["LİSANS BİTİRME TEZİ"] = "UNDERGRADUATE THESIS"
EXACT["Lisans Bitirme Tezi"] = "Undergraduate Thesis"
EXACT["Bilgisayar Mühendisliği Anabilim Dalı"] = "Department of Computer Engineering"
EXACT["Bilgisayar Mühendisliği Anabilim Dalı "] = "Department of Computer Engineering"
EXACT["Bilgisayar Mühendisliği Programı"] = "Computer Engineering Program"
EXACT["Bilgisayar Mühendisliği"] = "Computer Engineering"
EXACT["Haziran, 2026"] = "June, 2026"

# ── Onay sayfasi ────────────────────────────────────────
EXACT["Dr. Öğr. Üyesi Jüri Üyesi 1, Üye"] = "Dr. Jury Member 1, Member"
EXACT["Dr. Öğr. Üyesi Jüri Üyesi 2, Üye"] = "Dr. Jury Member 2, Member"
EXACT["Dr. Öğr. Üyesi Adem ÖZYAVAŞ, Danışman"] = "Dr. Ogr. Uyesi Adem OZYAVAS, Advisor"
EXACT["İstanbul Atlas Üniversitesi"] = "Istanbul Atlas University"
EXACT["… Üniversitesi"] = "... University"
EXACT["Eş-Danışman"] = "Co-Advisor"
EXACT["Jüri Üyeleri"] = "Jury Members"
EXACT["Danışman"] = "Advisor"

# ── Bolum basliklari ────────────────────────────────────
EXACT["TEŞEKKÜR"] = "ACKNOWLEDGMENTS"
EXACT["İÇİNDEKİLER"] = "TABLE OF CONTENTS"
EXACT["SİMGE LİSTESİ"] = "LIST OF SYMBOLS"
EXACT["KISALTMA LİSTESİ"] = "LIST OF ABBREVIATIONS"
EXACT["ŞEKİL LİSTESİ"] = "LIST OF FIGURES"
EXACT["TABLO LİSTESİ"] = "LIST OF TABLES"
EXACT["HARİTA LİSTESİ"] = "LIST OF MAPS"
EXACT["ÖZET"] = "ABSTRACT (TURKISH)"
EXACT["GİRİŞ VE LİTERATÜR ÖZETİ"] = "INTRODUCTION AND LITERATURE REVIEW"
EXACT["YÖNTEM"] = "METHODOLOGY"
EXACT["BULGULAR"] = "RESULTS"
EXACT["SONUÇ VE TARTIŞMA"] = "CONCLUSION AND DISCUSSION"
EXACT["KAYNAKÇA"] = "REFERENCES"
EXACT["TEZDEN ÜRETİLMİŞ YAYINLAR"] = "PUBLICATIONS FROM THESIS"

# ── Alt basliklar ───────────────────────────────────────
EXACT["Giriş"] = "Introduction"
EXACT["Literatür Özeti"] = "Literature Review"
EXACT["Sistem Mimarisi"] = "System Architecture"
EXACT["Donanım Bileşenleri"] = "Hardware Components"
EXACT["ESP32 ve LED Sürücü Devresi"] = "ESP32 and LED Driver Circuit"
EXACT["Seri Haberleşme Protokolü"] = "Serial Communication Protocol"
EXACT["Seri Protokol Paketi"] = "Serial Protocol Packet"
EXACT["Görüntü İşleme Boru Hattı"] = "Image Processing Pipeline"
EXACT["YOLOv8 Araç Tespiti, Far Algılayıcısı ve LED Eşleme"] = (
    "YOLOv8 Vehicle Detection, Headlight Detector and LED Mapping")
EXACT["Donanım Testleri"] = "Hardware Tests"
EXACT["Yazılım Performans Testleri"] = "Software Performance Tests"
EXACT["Genel Değerlendirme"] = "General Evaluation"
EXACT["Gelecek Çalışmalar"] = "Future Work"
EXACT["Konferans Bildirileri"] = "Conference Papers"
EXACT["Makaleler"] = "Journal Articles"
EXACT["Kitaplar"] = "Books"
EXACT["Projeler"] = "Projects"
EXACT["Ödüller"] = "Awards"

# ── Sekil / Tablo yazilari ──────────────────────────────
EXACT["Tablo 2.1 GPIO Pin Ataması (LED 0'dan 11'e)"] = "Table 2.1 GPIO Pin Assignment (LED 0 to 11)"
EXACT["Tablo 2.2 Sistem Yazılım Parametreleri"]      = "Table 2.2 System Software Parameters"
EXACT["Tablo 3.1 Donanım Test Sonuçları"]            = "Table 3.1 Hardware Test Results"
EXACT["Tablo 3.2 Yazılım Performans Sonuçları"]      = "Table 3.2 Software Performance Results"
EXACT["Tablo 4.1 Sistem Özet Tablosu"]               = "Table 4.1 System Summary"
EXACT["Tablo 4.2 Parametre Özeti"]                   = "Table 4.2 Parameter Summary"
EXACT["Şekil 2.1 Sistem Blok Diyagramı"]             = "Figure 2.1 System Block Diagram"
EXACT["Şekil 2.2 Boru Hattı Akış Şeması"]           = "Figure 2.2 Pipeline Flow Diagram"
EXACT["Şekil 3.1 Sistem Genel Görünümü"]             = "Figure 3.1 General System View"
EXACT["Şekil 3.2 LED Segment Gösterimi"]             = "Figure 3.2 LED Segment Illustration"

# ── Ozet Turkce basligi ─────────────────────────────────
EXACT["Matrix Headlight Sistemi: Kamera Tabanlı Adaptif LED Far Kontrolü"] = (
    "Matrix Headlight System: Camera-Based Adaptive LED Headlight Control")
EXACT["Danışman: Dr. Öğr. Üyesi Adem ÖZYAVAŞ"] = "Advisor: Dr. Ogr. Uyesi Adem OZYAVAS"
EXACT["Anahtar Kelimeler: Matrix far, adaptif far kontrolü, ESP32, YOLOv8, görüntü işleme, LED kontrolü"] = (
    "Keywords: Matrix headlight, adaptive headlight control, ESP32, YOLOv8, image processing, LED control")

# ── Icerik paragraflari (uzun metinler) ────────────────
# Tesekkur
EXACT[
    "Bu bitirme projesinin gerçeklenmesinde desteklerini esirgemeyen başta "
    "danışmanım Dr. Öğr. Üyesi Adem ÖZYAVAŞ olmak üzere tüm değerli "
    "hocalarıma içtenlikle teşekkür ederim. Prototip geliştirme sürecinde "
    "yardımlarını esirgemeyen arkadaşlarıma ve aileme de sonsuz "
    "teşekkürlerimi sunarım."
] = TESEKKUR_EN

# Ozet TR
EXACT[
    "Bu çalışmada, modern premium otomobillerdeki Matrix LED far sistemlerinin "
    "düşük maliyetli ve açık kaynaklı bir alternatifi tasarlanmış ve "
    "gerçeklenmiştir. Geliştirilen sistem, USB kamera aracılığıyla karşıdan "
    "gelen araçları tespit ederek ilgili LED segmentlerini otomatik olarak "
    "kapatmakta; böylece karşı sürücünün kamaşması (glare) engellenmektedir."
    "\n\n"
    "Sistem, donanım ve yazılım olmak üzere iki ana bileşenden oluşmaktadır. "
    "Donanım tarafında ESP32 DevKit V1 mikrodenetleyicisi, 12 adet 3 W güç "
    "LED'i, özel LED sürücü devreleri ve 5° optik lens düzenekleri "
    "kullanılmıştır. Her LED, ESP32'nin LEDC PWM çevre birimi aracılığıyla "
    "5 kHz'de 8-bit çözünürlükte bağımsız olarak kontrol edilmektedir; GPIO "
    "pin ataması soldan sağa 19, 32, 21, 18, 33, 13, 17, 25, 23, 16, 26, "
    "27 şeklindedir."
    "\n\n"
    "Yazılım tarafında Python tabanlı bir ana bilgisayar uygulaması "
    "geliştirilmiştir. Görüntü işleme boru hattı; birincil algılayıcı olarak "
    "YOLOv8n ONNX modelini (onnxruntime-gpu, CUDAExecutionProvider) ve yedek "
    "algılayıcı olarak eşik tabanlı far detektörünü içermektedir. Ana "
    "bilgisayar ile ESP32 arasındaki iletişim, CRC8 doğrulama ve 200 ms "
    "izleme mekanizmasını barındıran 16 baytlık ikili seri protokol "
    "üzerinden sağlanmaktadır."
    "\n\n"
    "Sistem yaklaşık 30 FPS hızında gerçek zamanlı çalışmakta, karşıdan "
    "gelen araçlarla hizalı LED segmentlerini doğru biçimde kapatmakta ve "
    "donanım arızası durumunda tüm LED'leri otomatik olarak tam parlaklığa "
    "getirerek güvenli açık konuma geçmektedir."
] = OZET_ABSTRACT_EN

# Giris
EXACT[
    "Gece sürüşlerinde karşıdan gelen araçların far ışığından kaynaklanan "
    "kamaşma (glare) problemi, trafik güvenliği açısından kritik bir risk "
    "oluşturmaktadır. Bu sorunu çözmek amacıyla otomobil üreticileri son on "
    "yılda Matrix LED far sistemleri geliştirmiştir. Bu sistemler, far "
    "ışığını bağımsız olarak kontrol edilebilen çok sayıda LED segmentine "
    "bölerek yalnızca karşı araçla hizalı olan segmentleri kapatmakta, "
    "diğer segmentleri ise tam parlaklıkta tutmaktadır. Audi Matrix LED "
    "(2013), Mercedes-Benz Multibeam LED ve BMW Laserlight bu teknolojinin "
    "ticari uygulamalarıdır [1, 2, 3]. Ancak söz konusu sistemler yüksek "
    "maliyet nedeniyle yalnızca üst segment araçlarda yer bulmaktadır."
    "\n\n"
    "Bu çalışmada; ESP32 DevKit V1 mikrodenetleyicisi, 12 adet 3 W güç "
    "LED'i ve Python tabanlı gerçek zamanlı görüntü işleme boru hattından "
    "oluşan düşük maliyetli, açık kaynaklı ve genişletilebilir bir Matrix "
    "Headlight prototipi tasarlanmış ve gerçeklenmiştir."
    "\n\n"
    "Projenin temel katkıları şöyle özetlenebilir:\n"
    "• ESP32 LEDC çevre birimi ile 12 kanallı bağımsız PWM kontrolü,\n"
    "• YOLOv8 ONNX + eşik tabanlı far algılama hibrit boru hattı,\n"
    "• CRC8 doğrulama ve 200 ms izleme mekanizmalı 16 baytlık seri protokol,\n"
    "• Bbox örtüşme tabanlı piksel–LED segment eşleme algoritması,\n"
    "• Donanım arızasında güvenli açık konuma (fail-safe) geçiş mekanizması."
] = GIRIS_EN

# Literatur
EXACT[
    "Matrix LED far sistemleri ile ilgili literatür incelendiğinde, araç "
    "algılama ve far kontrolünün iki ayrı alt problem olarak ele alındığı "
    "görülmektedir."
    "\n\n"
    "Araç tespiti alanında Redmon ve ark. (2016) tarafından geliştirilen "
    "YOLO algoritması [4], gerçek zamanlı nesne tespitinin temel "
    "yaklaşımlarından biri haline gelmiştir. Jocher ve ark. (2023) "
    "tarafından sunulan YOLOv8 [5], önceki sürümlere kıyasla daha yüksek "
    "doğruluk ve hız sunmaktadır. Bu çalışmada YOLOv8n modeli ONNX "
    "formatında dışa aktarılarak onnxruntime-gpu kütüphanesiyle CUDA "
    "desteğinde çalıştırılmıştır."
    "\n\n"
    "Otomotiv far kontrolü bağlamında Hamm ve ark. (2012) [6], piksel bazlı "
    "far kontrolü için gerçek zamanlı araç tespiti çalışması "
    "gerçekleştirmiştir. Bucher ve ark. (2003) [7] ise akıllı araçlar için "
    "görüntü işleme ve davranış planlamasını incelemiş; adaptif aydınlatmanın "
    "sürücü güvenliğine katkısını ortaya koymuştur."
    "\n\n"
    "Gömülü sistem tarafında ESP32 mikrodenetleyicisinin gerçek zamanlı "
    "kontrol uygulamaları için uygunluğu Maier ve ark. (2021) [8] "
    "tarafından değerlendirilmiştir. OpenCV tabanlı görüntü işleme ile "
    "nesne tespitinin birlikte kullanımı Bradski ve Kaehler (2008) [9] "
    "tarafından kapsamlı biçimde ele alınmıştır. Seri haberleşme protokolü "
    "tasarımında CRC standartları [10] temel alınmıştır."
] = LITERATUR_EN

# Yontem icerikleri
EXACT[
    "Geliştirilen sistem iki ana katmandan oluşmaktadır: (1) donanım "
    "katmanı ve (2) yazılım katmanı. Donanım katmanında ESP32 "
    "mikrodenetleyicisi, LED dizisi ve LED sürücü devreleri yer almakta; "
    "yazılım katmanında Python tabanlı ana bilgisayar uygulaması "
    "çalışmaktadır. İki katman arasındaki iletişim USB-UART köprüsü "
    "üzerinden ikili (binary) seri protokol ile sağlanmaktadır."
] = YONTEM_SIS_EN

EXACT[
    "ESP32 DevKit V1: Çift çekirdekli Xtensa LX6 mimarisine sahip ESP32, "
    "240 MHz çalışma frekansı ve 520 KB SRAM kapasitesiyle 12 bağımsız PWM "
    "kanalını eş zamanlı yönetmek için yeterli işlem gücü sunmaktadır. "
    "LEDC çevre birimi 5 kHz frekansında ve 8-bit çözünürlükte çalışmaktadır. "
    "GPIO pin ataması Tablo 2.1'de gösterilmektedir."
    "\n\n"
    "LED Dizisi: Her biri 3 W gücünde 12 adet beyaz güç LED'i, 5° optik "
    "lens düzeneğiyle yatay olarak yan yana sıralanmıştır."
    "\n\n"
    "LED Sürücü Devreleri: 3 W LED'lerin yaklaşık 350 mA akım gereksinimi "
    "ESP32 GPIO pinlerinin kaynak akım kapasitesini (12 mA) aştığından "
    "transistör tabanlı sürücü devreleri kullanılmıştır. PWM sinyali ters "
    "çevrilmektedir: duty = 0 → LED tam parlak, duty = 255 → LED sönük."
    "\n\n"
    "Kamera: Microsoft LifeCam HD-3000, 1280×720 @ 30 FPS, USB bağlantılı."
] = YONTEM_DONANIM_EN

EXACT[
    "Ana bilgisayar ile ESP32 arasındaki haberleşme 115200 baud hızında "
    "USB-UART köprüsü üzerinden gerçekleşmektedir. Her paket 16 bayttır:\n\n"
    "    [0xAA] [0x55] [b0] [b1] ... [b11] [CRC8]\n\n"
    "0xAA ve 0x55 senkronizasyon baytları; b0–b11, 12 LED'in parlaklık "
    "değerleri (0–255, ters PWM); CRC8 ise Dallas/Maxim polinomuyla "
    "hesaplanan hata denetim baytıdır. ESP32 tarafında halka tampon "
    "(ring buffer) tabanlı çözümleyici paket senkronizasyonunu "
    "yönetmektedir. İzleme mekanizması 200 ms içinde geçerli paket "
    "alınamazsa tüm LED'leri duty = 255'e getirerek güvenli açık konuma "
    "(fail-safe) geçmektedir."
] = YONTEM_PROTOKOL_EN

EXACT[
    "Görüntü işleme boru hattı şu adımlardan oluşmaktadır:\n\n"
    "1. Görüntü edinimi: Camera sınıfı USB kamera veya video "
    "dosyasından kare okur (1280×720@30FPS).\n\n"
    "2. Ön işleme: Kamera aynalama kompansasyonu için cv2.flip uygulanır.\n\n"
    "3. YOLO tespiti (birincil): YOLOv8n ONNX her karede çalışır, CUDA "
    "desteğiyle yaklaşık 30 FPS gerçek zamanlı çalışma elde edilir.\n\n"
    "4. Far tespiti (yedek): detector_headlight yol bölgesi maskesi, "
    "parlaklık eşiği ve kırmızı piksel filtresiyle far koordinatları bulur.\n\n"
    "5. Hibrit karar: YOLO bbox varsa YOLO, yoksa far detektörü kullanılır.\n\n"
    "6. LED eşleme: x-koordinatları bbox_to_led_indices ile LED indeksine "
    "dönüştürülür.\n\n"
    "7. Hold mekanizması: Kaynak kaybı sonrası HOLD_FRAMES=8 kare boyunca "
    "LED'ler kapalı tutulur (~270 ms @ 30 FPS).\n\n"
    "8. Seri gönderim: 16 baytlık paket ESP32'ye iletilir."
] = YONTEM_BORU_EN

EXACT[
    "YOLOv8n modeli COCO veri kümesinde önceden eğitilmiştir. Çalışma "
    "zamanında ultralytics paketi kullanılmamış; model ONNX formatında "
    "dışa aktarılarak (opset=12, imgsz=640) onnxruntime-gpu (v1.26.0) ile "
    "çalıştırılmıştır. Araç kategorileri VEHICLE_CLASS_IDS = {1, 2, 3, 5, 7} "
    "(bisiklet, araba, motosiklet, otobüs, kamyon) ile filtrelenmektedir. "
    "Güven eşiği CONF_THRESH = 0.18; NMS eşiği NMS_THRESH = 0.45 olarak "
    "belirlenmiştir. YOLO_PERSIST_FRAMES = 25 ile kısa geçici kayıp "
    "durumlarında son geçerli bbox korunmaktadır."
    "\n\n"
    "Yedek far algılayıcısı (detector_headlight): Uzak araçlar küçük "
    "kamera yansıma alanları nedeniyle YOLO tarafından zaman zaman "
    "kaçırılabilmektedir. Yedek detektör dört adımda çalışır:\n"
    "• Yol bölgesi maskesi: Gökyüzü, ön tampon ve yan bölgeler maskelenir "
    "(ROAD_Y_TOP=0.42, ROAD_Y_BOTTOM=0.85, ROAD_X: 0.12–0.88).\n"
    "• Parlaklık eşiği: MIN_ABS_BRIGHTNESS = 200 üzerindeki pikseller alınır.\n"
    "• Kırmızı piksel filtresi: HSV uzayında dur ışıkları elenir.\n"
    "• Kontur analizi: Alan filtresi (20–1500 px²) geçen farlar tespit edilir."
    "\n\n"
    "Piksel–LED segment eşleme: Tespit edilen araç/far x-koordinatı "
    "LED indeksine dönüştürülürken bbox kapsama alanı örtüşme yaklaşımı "
    "kullanılmaktadır. Her LED'in kapsama segmenti komşu LED merkezleri "
    "arasındaki orta nokta olarak tanımlanmaktadır. NEIGHBOR_SPREAD = 1 "
    "parametresiyle komşu LED'ler de kapatılarak geçiş bölgesi "
    "yumuşatılmaktadır."
] = YONTEM_YOLO_EN

# Bulgular
EXACT[
    "Açılış animasyonu testi: ESP32 güç verildiğinde otomatik başlatılan "
    "knight rider animasyonu, 12 LED kanalının tamamının doğru çalıştığını "
    "ve PWM sinyallerinin beklendiği gibi üretildiğini doğrulamıştır."
    "\n\n"
    "Seri protokol testi: 16 baytlık paketlerle farklı parlaklık değerleri "
    "gönderilmiş, LED'lerin ilgili duty cycle değerlerine doğru tepki "
    "verdiği gözlemlenmiştir. Kasıtlı olarak bozulan CRC8 baytı içeren "
    "paketler ESP32 tarafından sessizce reddedilmiştir."
    "\n\n"
    "İzleme mekanizması testi: Ana bilgisayar uygulaması durdurulduğunda "
    "ESP32, 200 ms içinde tüm LED'leri duty = 255 (tam parlaklık) değerine "
    "getirerek güvenli açık konuma başarıyla geçmiştir."
    "\n\n"
    "PWM ters çevirme doğrulaması: Donanım sürücüsünün ters mantığı "
    "(0 = tam parlak, 255 = sönük) yazılımda [255 - v for v in target] "
    "dönüşümüyle kompanse edilmiş ve beklenen davranış doğrulanmıştır."
] = BULGULAR_DONANIM_EN

EXACT[
    "Performans testi: onnxruntime-gpu v1.26.0 ile CUDAExecutionProvider "
    "etkin olduğunda sistem 28–32 FPS hızında çalışmaktadır. CPU modunda "
    "bu değer 5–7 FPS'e düşmektedir."
    "\n\n"
    "YOLO tespit doğruluğu: YOLO_CONF = 0.18 güven eşiğiyle yakın araçlar "
    "neredeyse her koşulda tespit edilmektedir. Uzak araçlarda YOLO zaman "
    "zaman tespiti kaçırmakta; bu durumda far algılayıcısı devreye girerek "
    "hibrit boru hattının bütünlüğünü korumaktadır."
    "\n\n"
    "LED segment tepkisi: bbox_to_led_indices fonksiyonu bbox'ın kapsadığı "
    "tüm LED segmentlerini doğru hesaplamaktadır. Örtüşme tabanlı eşleme "
    "sayesinde kenar LED'lerinin kaçırılması sorunu giderilmiştir."
    "\n\n"
    "Hold mekanizması testi: Kaynak yok olduğunda LED'lerin 8 kare "
    "(~267 ms) boyunca kapalı kaldığı ve ardından sorunsuz açıldığı "
    "video analizinde gözlemlenmiştir. Bu mekanizma algılayıcılar arası "
    "geçiş anındaki LED titreşimini etkili biçimde önlemektedir."
] = BULGULAR_YAZILIM_EN

# Sonuc
EXACT[
    "Bu çalışmada ESP32 mikrodenetleyici tabanlı 12-segmentli Matrix "
    "Headlight prototipi başarıyla tasarlanmış ve gerçeklenmiştir. Sistem, "
    "karşıdan gelen araçları gerçek zamanlı olarak tespit ederek ilgili "
    "LED segmentlerini otomatik kapatmakta ve böylece karşı sürücünün "
    "kamaşmasını önlemektedir."
    "\n\n"
    "Temel başarılar:\n"
    "• 12 kanallı bağımsız PWM kontrolü ile yaklaşık 30 FPS gerçek zamanlı "
    "çalışma elde edilmiştir.\n"
    "• YOLOv8 ONNX + far algılayıcısı hibrit mimarisi hem yakın hem uzak "
    "araçların tespitini olanaklı kılmaktadır.\n"
    "• CRC8 protokolü ve 200 ms izleme mekanizması sistem güvenilirliğini "
    "artırmaktadır.\n"
    "• Bbox örtüşme tabanlı LED eşleme algoritması kenar segmentlerdeki "
    "yanlış eşleme sorununu ortadan kaldırmıştır.\n"
    "• YOLO_PERSIST_FRAMES ve HOLD_FRAMES parametreleri algılayıcılar arası "
    "geçişlerde LED titreşimini etkili biçimde önlemektedir."
    "\n\n"
    "Elde edilen sonuçlar, düşük maliyetli gömülü sistemlerle Matrix LED "
    "far işlevselliğinin gerçeklenebileceğini ortaya koymaktadır."
] = SONUC_GENEL_EN

EXACT[
    "Mevcut sistemin sınırlılıkları ve olası geliştirmeler:\n\n"
    "• Gece araç tespiti için özelleştirilmiş model: COCO veri kümesi gece "
    "koşullarını yeterli sayıda içermemektedir. Gece araç veri kümeleriyle "
    "ince ayar yapılmış bir model uzak araç tespitini iyileştirebilir.\n\n"
    "• Optik kalibrasyon aracı: Gerçek LED açıları ile piksel koordinatları "
    "arasındaki eşlemeyi ölçen bir rutin hassasiyeti artıracaktır.\n\n"
    "• Öngörücü kontrol: Araç hız ve yön bilgisiyle LED değişimini önceden "
    "başlatan bir strateji tepki süresini kısaltabilir.\n\n"
    "• Daha fazla LED segmenti ile daha ince granüleriteli kararma "
    "sağlanabilir.\n\n"
    "• Gömülü konuşlandırma: Raspberry Pi veya Jetson Nano gibi SBC'ye "
    "aktarılarak sistemin araç üzerinde çalışması hedeflenebilir."
] = SONUC_GELECEK_EN

# ─────────────────────────────────────────────────────────
# SUBSTRING çeviriler (kalan parçalar için)
# ─────────────────────────────────────────────────────────
SUBSTR = [
    # Onay sayfasi tam cumle
    ("Vehbi Ozan GÜZEL tarafından hazırlanan tez çalışması",
     "The thesis prepared by Vehbi Ozan GÜZEL was accepted on 01.06.2026 by the "
     "following jury as an Undergraduate Thesis in the Department of Computer "
     "Engineering, Faculty of Engineering and Natural Sciences, Istanbul Atlas University."
     "\n\n[REPLACE_FULL]"),
    # Etik beyan — herhangi bir form
    ("sorumluluğunda tarafımca hazırlanan", "ETHICS_PLACEHOLDER"),
    # Simge Turkce aciklamalar
    ("Darbe Genislik Modulasyonu",      "Pulse Width Modulation"),
    ("Kare / Saniye",                   "Frames Per Second"),
    ("Dongüsel Artiklik Denetimi",      "Cyclic Redundancy Check"),
    ("Genel Amacli Giris/Cikis Birimi", "General Purpose Input/Output"),
    ("Kesisim / Birlesim Orani",        "Intersection over Union"),
    ("Evrensel Asenkron Alici-Verici",  "Universal Asynchronous Receiver-Transmitter"),
    # Kaynakca Turkce kisaltmalar
    ("ve A. Farhadi",  "and A. Farhadi"),
    ("ve J. Qiu",      "and J. Qiu"),
    ("ve P. Stuber",   "and P. Stuber"),
    ("ve M. Bhatt",    "and M. Bhatt"),
    ("1. baski",       "1st ed."),
    ("Erisim:",        "Available:"),
    (" ss. ",          " pp. "),
    ("Ocak ",          "January "),
    # T.C. (substring match fallback)
    ("T.C.",           "Republic of Turkey"),
    # Yayin listesi
    ("1. Çalışma 1",   "1. Paper 1"),
    ("2. Çalışma 2",   "2. Paper 2"),
    ("1. Makale 1",    "1. Article 1"),
    ("2. Makale 2",    "2. Article 2"),
    ("1. Kitap 1",     "1. Book 1"),
    ("2. Kitap 2",     "2. Book 2"),
    ("1. Proje 1",     "1. Project 1"),
    ("2. Proje 2",     "2. Project 2"),
    ("1. Ödül 1",      "1. Award 1"),
    ("2. Ödül 2",      "2. Award 2"),
    # Onay tablosu kuçuk metinler (substring ile degil – tablo bölümünde fix)
]

# ─────────────────────────────────────────────────────────
# Paragraph uygula
# ─────────────────────────────────────────────────────────
changed = 0

def translate_para(para):
    global changed
    t = get_text(para)
    if not t.strip():
        return
    # 1) Tam eslesme
    if t in EXACT:
        set_text(para, EXACT[t])
        changed += 1
        return
    if t.strip() in EXACT:
        set_text(para, EXACT[t.strip()])
        changed += 1
        return
    # 2) Onay sayfasi ozel
    if "tarafından hazırlanan tez çalışması" in t:
        set_text(para, APPROVAL_EN)
        changed += 1
        return
    # 3) Etik beyan ozel
    if "sorumluluğunda tarafımca hazırlanan" in t:
        set_text(para, ETHICS_EN)
        changed += 1
        return
    # 4) Substring replace
    new_t = t
    for tr, en in SUBSTR:
        if tr in new_t and en != "ETHICS_PLACEHOLDER":
            new_t = new_t.replace(tr, en)
    if new_t != t:
        set_text(para, new_t)
        changed += 1

for para in doc.paragraphs:
    translate_para(para)

# ─────────────────────────────────────────────────────────
# Table cell uygula
# ─────────────────────────────────────────────────────────
# Tablo 0 - onay imza tablosu
T0 = doc.tables[0]
set_cell(T0.rows[0].cells[0], "Dr. Ogr. Uyesi Adem OZYAVAS")
set_cell(T0.rows[0].cells[1], "Dr. Jury Member 1")
set_cell(T0.rows[1].cells[0], "Istanbul Atlas University")
set_cell(T0.rows[1].cells[1], "Istanbul Atlas University")
set_cell(T0.rows[2].cells[0], "Advisor")
set_cell(T0.rows[2].cells[1], "Member")

# Tablo 1,2,3 - giris ornekleri (sadece Turkce satir basliklari)
for ti in [1, 2, 3]:
    for row in doc.tables[ti].rows:
        for ci, cell in enumerate(row.cells):
            t = ct(cell)
            if t == "Adım #":
                set_cell(cell, "Step #")
            elif t == "Açıklama":
                set_cell(cell, "Description")

# Tablo 8 - GPIO
T8 = doc.tables[8]
set_cell(T8.rows[0].cells[0], "LED No (Left to Right)")
set_cell(T8.rows[0].cells[1], "GPIO Pin")

# Tablo 9 - Parametreler
PARAM_EN = {
    "YOLO_CONF":           "0.18  — Confidence threshold (low for nighttime vehicles)",
    "YOLO_PERSIST_FRAMES": "25    — Bounding-box retention frames after YOLO loss",
    "HOLD_FRAMES":         "8     — LED off-hold frames after source loss (~270 ms)",
    "NEIGHBOR_SPREAD":     "1     — Adjacent LED spread (3 LEDs deactivated)",
    "MIN_BBOX_WIDTH":      "20 px — Minimum bbox width for noise filtering",
    "CAMERA_FLIP_H":       "True  — Horizontal flip (LifeCam mirroring compensation)",
    "INPUT_SIZE":          "640   — YOLO input size in pixels",
    "NMS_THRESH":          "0.45  — NMS IOU threshold",
    "BAUD_RATE":           "115200 bps — USB-UART serial communication",
    "PWM_FREQ":            "5 kHz — ESP32 LEDC frequency",
    "PWM_RES":             "8-bit — Brightness range 0-255",
    "CRC_POLY":            "Dallas/Maxim CRC8 — packet error detection",
}
T9 = doc.tables[9]
set_cell(T9.rows[0].cells[0], "Parameter")
set_cell(T9.rows[0].cells[1], "Value and Description")
for row in T9.rows[1:]:
    key = ct(row.cells[0]).strip()
    if key in PARAM_EN:
        set_cell(row.cells[1], PARAM_EN[key])

# Tablo 10 - HW Tests
HW_EN = {
    "Knight Rider animasyonu":   ("Knight Rider animation",
                                  "PASS — all 12 channels operate correctly in sequence"),
    "Tekli LED PWM kontrolu":    ("Single LED PWM control",
                                  "PASS — linear brightness 0-255 verified"),
    "CRC8 hata denetimi":        ("CRC8 error checking",
                                  "PASS — corrupted packet silently rejected by ESP32"),
    "Watchdog mekanizmasi":      ("Watchdog mechanism",
                                  "PASS — all LEDs set to full brightness within 200 ms"),
    "PWM ters cevir (255-v)":   ("PWM inversion (255-v)",
                                  "PASS — 255-v conversion verified (active-low drivers)"),
    "Komsu LED yayilimi":        ("Neighbor LED spreading",
                                  "PASS — NEIGHBOR_SPREAD=1 deactivates 3 LEDs correctly"),
}
T10 = doc.tables[10]
set_cell(T10.rows[0].cells[0], "Test Name")
set_cell(T10.rows[0].cells[1], "Result")
for row in T10.rows[1:]:
    key = ct(row.cells[0]).strip()
    if key in HW_EN:
        set_cell(row.cells[0], HW_EN[key][0])
        set_cell(row.cells[1], HW_EN[key][1])

# Tablo 11 - SW Performance
SW_EN = {
    "GPU FPS (RTX 3060 + CUDA)":           "28-32 FPS — real-time operation with CUDA",
    "CPU FPS (CUDA olmadan)":               "5-7 FPS   — processing bottleneck (no CUDA)",
    "Yakin arac tespiti (YOLO, >= 100 px)": "~95%+ — high confidence, all conditions",
    "Uzak/kucuk arac tespiti (YOLO, 20-100 px)": "~70%  — with low confidence threshold",
    "Far algilayici (gece)":               "~80%  — brightness + color filter",
    "YOLO + far hibrit modu":              "Reliable — no flicker with persist + hold",
    "Seri paket gecikme suresi":           "< 5 ms  — 115200 baud, 16-byte packet",
    "Boru hatti islem gecikmesi":          "< 35 ms — end-to-end camera-to-GPIO latency",
}
T11 = doc.tables[11]
set_cell(T11.rows[0].cells[0], "Metric")
set_cell(T11.rows[0].cells[1], "Value / Description")
for row in T11.rows[1:]:
    key = ct(row.cells[0]).strip()
    if key in SW_EN:
        set_cell(row.cells[0], key)   # key already in EN after substr fix — keep
        set_cell(row.cells[1], SW_EN[key])

# SW table col-0 translations
SW_COL0 = {
    "GPU FPS (RTX 3060 + CUDA)":                  "GPU FPS (RTX 3060 + CUDA)",
    "CPU FPS (CUDA olmadan)":                      "CPU FPS (no CUDA)",
    "Yakin arac tespiti (YOLO, >= 100 px)":        "Near vehicle detection (YOLO, >=100 px)",
    "Uzak/kucuk arac tespiti (YOLO, 20-100 px)":  "Far/small vehicle detection (YOLO, 20-100 px)",
    "Far algilayici (gece)":                       "Headlight detector (nighttime)",
    "YOLO + far hibrit modu":                      "YOLO + headlight hybrid mode",
    "Seri paket gecikme suresi":                   "Serial packet latency",
    "Boru hatti islem gecikmesi":                  "Pipeline processing latency",
}
for row in T11.rows[1:]:
    key = ct(row.cells[0]).strip()
    if key in SW_COL0:
        set_cell(row.cells[0], SW_COL0[key])

# Tablo 12 - Sistem Ozet
SYS_EN = {
    "Mikrodenetleyici":     ("Microcontroller",
                             "ESP32 DevKit V1 (Xtensa LX6, 240 MHz, 520 KB SRAM)"),
    "LED Sayisi":           ("LED Count",    "12 x 3 W power LEDs"),
    "LED Surucusu":         ("LED Driver",   "MOSFET-based NPN BJT drivers (active-low)"),
    "Optik Lens":           ("Optical Lens", "5-degree narrow-angle lens"),
    "Kamera":               ("Camera",       "Microsoft LifeCam HD-3000 (1280x720, 30 FPS, USB)"),
    "Islemci":              ("Processor",    "NVIDIA RTX 3060 Laptop GPU (CUDA ExecutionProvider)"),
    "YOLO Modeli":          ("YOLO Model",   "YOLOv8n-ONNX (COCO, 80 classes)"),
    "Gercek Zamanli FPS":   ("Real-time FPS","28-32 FPS (CUDA enabled)"),
    "Seri Haberlesme":      ("Serial Comms", "USB-UART 115200 baud, 16-byte packet + CRC8"),
    "Gelistirme Ortami":    ("Dev. Environment",
                             "Python 3.11, OpenCV-DNN, onnxruntime-gpu 1.26.0"),
}
T12 = doc.tables[12]
set_cell(T12.rows[0].cells[0], "Feature")
set_cell(T12.rows[0].cells[1], "Value")
for row in T12.rows[1:]:
    key = ct(row.cells[0]).strip()
    if key in SYS_EN:
        set_cell(row.cells[0], SYS_EN[key][0])
        set_cell(row.cells[1], SYS_EN[key][1])

# Tablo 13 - Parametre Ozeti
PSUM_EN = {
    "Seri Baud Rate":            ("Serial Baud Rate",            "115200 bps"),
    "PWM Frekansi":              ("PWM Frequency",               "5 kHz"),
    "PWM Cozunurlugu":           ("PWM Resolution",              "8-bit (0-255)"),
    "CRC Politinomu":            ("CRC Polynomial",              "Dallas/Maxim CRC8"),
    "Watchdog Suresi":           ("Watchdog Timeout",            "200 ms (LED safety timer)"),
    "YOLO Guven Esigi":          ("YOLO Confidence Threshold",   "0.18"),
    "Persist Kareleri":          ("Persist Frames",              "25 frames"),
    "Hold Kareleri":             ("Hold Frames",                 "8 frames (~270 ms)"),
    "Komsu Yayilim":             ("Neighbor Spread",             "1 (3 LEDs)"),
    "Min Bbox Genislik":         ("Min Bbox Width",              "20 pixels"),
}
T13 = doc.tables[13]
set_cell(T13.rows[0].cells[0], "Parameter")
set_cell(T13.rows[0].cells[1], "Value")
for row in T13.rows[1:]:
    key = ct(row.cells[0]).strip()
    if key in PSUM_EN:
        set_cell(row.cells[0], PSUM_EN[key][0])
        set_cell(row.cells[1], PSUM_EN[key][1])

# ─────────────────────────────────────────────────────────
# Kaydet
# ─────────────────────────────────────────────────────────
doc.save(DEST)
print(f"Degistirilen paragraf: {changed}")
print(f"Kaydedildi => {DEST}")
