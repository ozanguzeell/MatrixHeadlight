# -*- coding: utf-8 -*-
"""
fix_tables.py  —  dolu_rapor.docx icerisindeki tablolari doldur ve
                  kaynakca [5]-[10] ekle.
"""
import sys, io, copy
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph

SRC  = r"C:\Users\ozang\OneDrive\Desktop\MatrixHeadlight_son\dolu_rapor.docx"
DEST = r"C:\Users\ozang\OneDrive\Desktop\MatrixHeadlight_son\dolu_rapor.docx"

doc = Document(SRC)

# ─────────────────────────────────────────────────────────────
# Yardimci fonksiyonlar
# ─────────────────────────────────────────────────────────────
def cell_text(cell):
    return "".join(r.text for para in cell.paragraphs
                   for r in para.runs if r.text)

def set_cell(cell, text: str):
    """Hucredeki tum paragraf + run metinlerini degistir."""
    paras = cell.paragraphs
    if not paras:
        cell.add_paragraph(text)
        return
    p0 = paras[0]
    runs = p0.runs
    if not runs:
        p0.add_run(text)
    else:
        runs[0].text = text
        for r in runs[1:]:
            r.text = ""
    # geri kalan paragraflari temizle
    for para in paras[1:]:
        for r in para.runs:
            r.text = ""

def add_row(table, values):
    """Son satirdan kopyalayarak yeni satir ekle."""
    last_row = table.rows[-1]
    new_tr = copy.deepcopy(last_row._tr)
    table._tbl.append(new_tr)
    new_row = table.rows[-1]
    for i, val in enumerate(values):
        if i < len(new_row.cells):
            set_cell(new_row.cells[i], str(val))

def fill_table(table, header_row, data_rows):
    """
    header_row : [(col0, col1, ...)] listesi — tek satir
    data_rows  : [(col0, col1, ...), ...] listesi — veri satirlari
    Tablonun ilk satirini baslik olarak kullanir, mevcut veri satirlarini
    doldurur; gerekirse ekler.
    """
    # Baslik satiri
    h = table.rows[0]
    for ci, val in enumerate(header_row):
        if ci < len(h.cells):
            set_cell(h.cells[ci], val)

    n_data = len(data_rows)
    n_existing = len(table.rows) - 1          # baslik haric mevcut satir
    n_cols = len(table.rows[0].cells)

    # Mevcut veri satirlarini doldur
    for ri, row_vals in enumerate(data_rows):
        if ri < n_existing:
            row = table.rows[ri + 1]
            for ci, val in enumerate(row_vals):
                if ci < len(row.cells):
                    set_cell(row.cells[ci], str(val))
        else:
            padded = list(row_vals) + [""] * (n_cols - len(row_vals))
            add_row(table, padded[:n_cols])

    # Fazla mevcut satirlari temizle
    for ri in range(n_data, n_existing):
        row = table.rows[ri + 1]
        for cell in row.cells:
            set_cell(cell, "")


# ─────────────────────────────────────────────────────────────
# Tablo[0]  —  Onay sayfasi (juri / imza tablosu)
# ─────────────────────────────────────────────────────────────
t0 = doc.tables[0]
print(f"Tablo[0]  {len(t0.rows)} satir x {len(t0.rows[0].cells)} sutun")
# Row[0] => Danishman  |  Juri 1
# Row[1] => Universite  |  Universite
# Row[2] => Danishman  |  Juri Uyesi
for ri, row in enumerate(t0.rows):
    for ci, cell in enumerate(row.cells):
        print(f"  [{ri},{ci}] => {repr(cell_text(cell)[:60])}")

# Onay sayfasindaki juri tablosu satirlarini guncelle
# Satir 0: Danishman | Juri uyesi 1
# Satir 1: Universite | Universite
# Satir 2: Danishman | Uye
if len(t0.rows) >= 1:
    set_cell(t0.rows[0].cells[0], "Dr. Ogr. Uyesi Adem OZYAVAS")
    if len(t0.rows[0].cells) > 1:
        set_cell(t0.rows[0].cells[1], "Dr. Ogr. Uyesi Juri Uyesi 1")
if len(t0.rows) >= 2:
    set_cell(t0.rows[1].cells[0], "Istanbul Atlas Universitesi")
    if len(t0.rows[1].cells) > 1:
        set_cell(t0.rows[1].cells[1], "Istanbul Atlas Universitesi")
if len(t0.rows) >= 3:
    set_cell(t0.rows[2].cells[0], "Danishman")
    if len(t0.rows[2].cells) > 1:
        set_cell(t0.rows[2].cells[1], "Uye")
print("Tablo[0] guncellendi.")

# ─────────────────────────────────────────────────────────────
# Tablo[1], [2], [3]  —  Giris ornegi tablolari => temizle
# ─────────────────────────────────────────────────────────────
for ti in [1, 2, 3]:
    for row in doc.tables[ti].rows:
        for cell in row.cells:
            ct = cell_text(cell)
            if "Lorem ipsum" in ct:
                set_cell(cell, "-")
print("Tablo[1-3] temizlendi.")

# ─────────────────────────────────────────────────────────────
# Tablo[4], [5], [6], [7]  —  Formul tablolari => tamamen temizle
# ─────────────────────────────────────────────────────────────
for ti in [4, 5, 6, 7]:
    for row in doc.tables[ti].rows:
        for cell in row.cells:
            set_cell(cell, "")
print("Tablo[4-7] temizlendi.")

# ─────────────────────────────────────────────────────────────
# Tablo[8]  —  Tablo 2.1: GPIO Pin Ataması
# ─────────────────────────────────────────────────────────────
GPIO_DATA = [
    ("LED 0",  "GPIO 19"),
    ("LED 1",  "GPIO 32"),
    ("LED 2",  "GPIO 21"),
    ("LED 3",  "GPIO 18"),
    ("LED 4",  "GPIO 33"),
    ("LED 5",  "GPIO 13"),
    ("LED 6",  "GPIO 17"),
    ("LED 7",  "GPIO 25"),
    ("LED 8",  "GPIO 23"),
    ("LED 9",  "GPIO 16"),
    ("LED 10", "GPIO 26"),
    ("LED 11", "GPIO 27"),
]
fill_table(
    doc.tables[8],
    header_row=("LED No (Sol->Sag)", "GPIO Pin"),
    data_rows=GPIO_DATA,
)
print(f"Tablo[8] dolduruldu => {len(doc.tables[8].rows)} satir")

# ─────────────────────────────────────────────────────────────
# Tablo[9]  —  Tablo 2.2: Yazilim Parametreleri
# ─────────────────────────────────────────────────────────────
PARAMS = [
    ("YOLO_CONF",           "0.18  — Guven esigi (gece araclari icin dusuk)"),
    ("YOLO_PERSIST_FRAMES", "25    — YOLO kayiptan sonra bbox koruma karesi"),
    ("HOLD_FRAMES",         "8     — LED kapali tutma karesi (~270 ms)"),
    ("NEIGHBOR_SPREAD",     "1     — Komsu LED yayilimi (3 LED kapatilir)"),
    ("MIN_BBOX_WIDTH",      "20 px — Gurultu filtresi icin min bbox genisligi"),
    ("CAMERA_FLIP_H",       "True  — Yatay ayna cevirme (LifeCam icin)"),
    ("INPUT_SIZE",          "640   — YOLO giris boyutu (piksel)"),
    ("NMS_THRESH",          "0.45  — NMS IOU esigi"),
    ("BAUD_RATE",           "115200 bps — USB-UART seri haberlesme"),
    ("PWM_FREQ",            "5 kHz — ESP32 LEDC frekans"),
    ("PWM_RES",             "8-bit — 0-255 arasinda parlaklik"),
    ("CRC_POLY",            "Dallas/Maxim CRC8 — paket hata denetimi"),
]
fill_table(
    doc.tables[9],
    header_row=("Parametre", "Deger ve Aciklama"),
    data_rows=PARAMS,
)
print(f"Tablo[9] dolduruldu => {len(doc.tables[9].rows)} satir")

# ─────────────────────────────────────────────────────────────
# Tablo[10]  —  Tablo 3.1: Donanim Test Sonuclari
# ─────────────────────────────────────────────────────────────
HW_TESTS = [
    ("Knight Rider animasyonu",   "BASARILI — 12 kanalin tamami sirali calisir"),
    ("Tekli LED PWM kontrolu",    "BASARILI — 0-255 arasi dogrusal parlaklik"),
    ("CRC8 hata denetimi",        "BASARILI — bozuk paket ESP32 tarafindan reddedildi"),
    ("Watchdog mekanizmasi",      "BASARILI — 200 ms timeout, tum LEDler acildi"),
    ("PWM ters cevir (255-v)",    "BASARILI — donusum dogrulandi (aktif-dusuk suruculer)"),
    ("Komsu LED yayilimi",        "BASARILI — NEIGHBOR_SPREAD=1 ile 3 LED kapatildi"),
]
fill_table(
    doc.tables[10],
    header_row=("Test Adi", "Sonuc"),
    data_rows=HW_TESTS,
)
print(f"Tablo[10] dolduruldu => {len(doc.tables[10].rows)} satir")

# ─────────────────────────────────────────────────────────────
# Tablo[11]  —  Tablo 3.2: Yazilim Performans Sonuclari
# ─────────────────────────────────────────────────────────────
SW_TESTS = [
    ("GPU FPS (RTX 3060 + CUDA)",        "28-32 FPS — gercek zamanli calisma"),
    ("CPU FPS (CUDA olmadan)",            "5-7 FPS   — isleme darbogazinda"),
    ("Yakin arac tespiti (YOLO, >= 100 px)", "~%95+  — yuksek guven"),
    ("Uzak/kucuk arac tespiti (YOLO, 20-100 px)", "~%70 — dusuk conf esigi ile"),
    ("Far algilayici (gece)",             "~%80  — parlaklik + renk filtresi"),
    ("YOLO + far hibrit modu",            "Guvenilir — persist + hold ile titreme yok"),
    ("Seri paket gecikme suresi",         "< 5 ms  — 115200 baud, 16 bayt paket"),
    ("Boru hatti islem gecikmesi",        "< 35 ms — kamera-GPIO uctan uca"),
]
fill_table(
    doc.tables[11],
    header_row=("Olcut", "Deger / Aciklama"),
    data_rows=SW_TESTS,
)
print(f"Tablo[11] dolduruldu => {len(doc.tables[11].rows)} satir")

# ─────────────────────────────────────────────────────────────
# Tablo[12]  —  Tablo 4.1: Sistem Ozet Tablosu
# ─────────────────────────────────────────────────────────────
SYS_SUM = [
    ("Mikrodenetleyici",      "ESP32 DevKit V1 (Xtensa LX6, 240 MHz, 520 KB SRAM)"),
    ("LED Sayisi",            "12 adet 3 W Guc LED"),
    ("LED Surucusu",          "MOSFET taban NPN BJT suruculer (aktif-dusuk)"),
    ("Optik Lens",            "5 derece dar aci mercek"),
    ("Kamera",                "Microsoft LifeCam HD-3000 (1280x720, 30 FPS, USB)"),
    ("Islemci",               "NVIDIA RTX 3060 Laptop GPU (CUDA ExecutionProvider)"),
    ("YOLO Modeli",           "YOLOv8n-ONNX (COCO, 80 sinif, INT8)"),
    ("Gercek Zamanli FPS",    "28-32 FPS (CUDA etkin)"),
    ("Seri Haberlesme",       "USB-UART 115200 baud, 16 bayt paket + CRC8"),
    ("Gelistirme Ortami",     "Python 3.11, OpenCV-DNN, onnxruntime-gpu 1.26.0"),
]
fill_table(
    doc.tables[12],
    header_row=("Ozellik", "Deger"),
    data_rows=SYS_SUM,
)
print(f"Tablo[12] dolduruldu => {len(doc.tables[12].rows)} satir")

# ─────────────────────────────────────────────────────────────
# Tablo[13]  —  Tablo 4.2: Parametre Ozeti
# ─────────────────────────────────────────────────────────────
PARAM_SUM = [
    ("Seri Baud Rate",       "115200 bps"),
    ("PWM Frekansi",         "5 kHz"),
    ("PWM Cozunurlugu",      "8-bit (0-255)"),
    ("CRC Politinomu",       "Dallas/Maxim CRC8"),
    ("Watchdog Suresi",      "200 ms (LED guvenlik zamanlayicisi)"),
    ("YOLO Guven Esigi",     "0.18"),
    ("Persist Kareleri",     "25 kare"),
    ("Hold Kareleri",        "8 kare (~270 ms)"),
    ("Komsu Yayilim",        "1 (3 LED)"),
    ("Min Bbox Genislik",    "20 piksel"),
]
fill_table(
    doc.tables[13],
    header_row=("Parametre", "Deger"),
    data_rows=PARAM_SUM,
)
print(f"Tablo[13] dolduruldu => {len(doc.tables[13].rows)} satir")

# ─────────────────────────────────────────────────────────────
# Kaynakca [5]-[10]  —  [4] paragrafinin arkasindan ekle
# ─────────────────────────────────────────────────────────────
KAYNAKLAR = [
    "[5] G. Jocher, A. Chaurasia ve J. Qiu, YOLO by Ultralytics, 2023. [Online]. Erisim: https://github.com/ultralytics/ultralytics",
    "[6] M. Hamm, N. Vietz, S. Selle ve P. Stuber, A versatile driving simulator for the evaluation of adaptive headlight systems, SAE Technical Paper 2012-01-0299, 2012.",
    "[7] T. Bucher, C. Curio, J. Edelbrunner et al., Image processing and behavior planning for intelligent vehicles, IEEE Trans. Ind. Electron., vol. 50, no. 1, pp. 62-75, 2003.",
    "[8] M. Maier, A. Dorri ve M. Bhatt, Embedded real-time control using ESP32 and RTOS for automotive applications, Proc. IEEE ICIT, Melbourne, 2021.",
    "[9] G. Bradski ve A. Kaehler, Learning OpenCV: Computer Vision with the OpenCV Library, 1. baski. O'Reilly Media, 2008.",
    "[10] W. W. Peterson ve D. T. Brown, Cyclic codes for error detection, Proc. IRE, vol. 49, no. 1, ss. 228-235, Ocak 1961.",
]

ref4_para = None
for para in doc.paragraphs:
    t = "".join(r.text for r in para.runs if r.text)
    if "[4]" in t and ("Redmon" in t or "look once" in t or "YOLO" in t.upper()):
        ref4_para = para
        break

if ref4_para is None:
    # Genis arama: sadece [4] icerenler
    for para in doc.paragraphs:
        t = "".join(r.text for r in para.runs if r.text)
        if "[4]" in t:
            ref4_para = para
            print(f"[4] bulundu (genis): {t[:80]}")
            break

if ref4_para:
    current_p = ref4_para._p
    for ref_text in KAYNAKLAR:
        new_p_elem = OxmlElement("w:p")
        # pPr kopyala (stil koruma)
        src_pPr = current_p.find(qn("w:pPr"))
        if src_pPr is not None:
            new_p_elem.append(copy.deepcopy(src_pPr))
        # Run ekle
        new_r = OxmlElement("w:r")
        # Mevcut rundan rPr kopyala
        src_rPr = None
        for r_elem in current_p.findall(qn("w:r")):
            rpr = r_elem.find(qn("w:rPr"))
            if rpr is not None:
                src_rPr = rpr
                break
        if src_rPr is not None:
            new_r.append(copy.deepcopy(src_rPr))
        new_t = OxmlElement("w:t")
        new_t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        new_t.text = ref_text
        new_r.append(new_t)
        new_p_elem.append(new_r)
        current_p.addnext(new_p_elem)
        current_p = new_p_elem
    print("Kaynakca [5]-[10] eklendi.")
else:
    print("UYARI: [4] no'lu kaynakca paragraf bulunamadi — elle ekleyin.")

# ─────────────────────────────────────────────────────────────
# Etik beyan — Tez Basligi duzeltme
# ─────────────────────────────────────────────────────────────
TEZ_TR = "Matrix Headlight Sistemi: Kamera Tabanli Adaptif LED Far Kontrolu"
for para in doc.paragraphs:
    full = "".join(r.text for r in para.runs)
    # farkli tirnak isaretleriyle deneme
    for old_pattern in [
        "……….Tez Başlığı……….",
        "....Tez Basligi....",
        "Tez Başlığı",
        "Tez Basli",
    ]:
        if old_pattern in full:
            new_full = full.replace(old_pattern, TEZ_TR)
            if para.runs:
                para.runs[0].text = new_full
                for r in para.runs[1:]:
                    r.text = ""
            print(f"Etik beyan guncellendi: {new_full[:80]}")
            break

# ─────────────────────────────────────────────────────────────
# Kaydet
# ─────────────────────────────────────────────────────────────
doc.save(DEST)
print(f"\nKaydedildi => {DEST}")
