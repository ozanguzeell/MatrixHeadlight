# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
from docx import Document

PATH = r"C:\Users\ozang\OneDrive\Desktop\MatrixHeadlight_son\rapor_english.docx"
doc = Document(PATH)

def ct(cell):
    return "".join(r.text for p in cell.paragraphs for r in p.runs if r.text)

# Turkce kalip listesi - kapsamli
TR = [
    "şeklindedir","edilmiştir","bulunmaktadır","oluşmaktadır","verilmektedir",
    "tarafından","hazırlanan","yapılmıştır","sağlanmaktadır","çalışmaktadır",
    "gözlemlenmiştir","aktarılarak","filtrelenmektedir","kılmaktadır",
    "sunulmaktadır","geçmektedir","görülmektedir","aşağıdaki","kıyasla",
    "korunmaktadır","elde edilmiştir","sorumluluğunda","oluşturmaktadır",
    "kullanılmıştır","kullanılmamış","çalıştırılmıştır","belirlenmiştir",
    "gerçekleşmektedir","kurulmakta","yer almakta","kapatmakta","önlemektedir",
    "yönetmek","sıralanmıştır","aştığından","aktarılarak","korunmaktadır",
    "kısa geçici","dönüştürülür","yumuşatılmaktadır","olanaklı","artırmaktadır",
    "giderilmiştir","önlemektedir","geçmiştir","doğrulanmıştır","reddedilmiştir",
    "gözlemlenmiştir","başlatılan","doğrulamıştır","aktarılarak",
    # Simge aciklamalari
    "Genislik Modulas","Artiklik","Asenkron Alici",
    # Tablo icerik
    "kanalinin","sirali calisir","parlaklik","reddedildi",
    "kayiptan sonra","dusuk conf","Yakin arac","Uzak/kucuk",
    # Kurumsal
    "Üniversitesi","Mühendisliği","Fakültesi","Bitirme",
]

issues = []
for i, p in enumerate(doc.paragraphs):
    t = "".join(r.text for r in p.runs if r.text)
    for tm in TR:
        if tm in t:
            issues.append(("BODY", i, t[:100]))
            break

for ti, tbl in enumerate(doc.tables):
    for ri, row in enumerate(tbl.rows):
        for ci, cell in enumerate(row.cells):
            t = ct(cell)
            for tm in TR:
                if tm in t:
                    issues.append(("TBL", f"{ti}[{ri},{ci}]", t[:100]))
                    break

if issues:
    print(f"KALAN TURKCE ({len(issues)} oge):")
    for src, loc, text in issues:
        print(f"  {src}[{loc}] {text}")
else:
    print("Hicbir Turkce kelime kalmadi!")

print()
print("=== KAPAK ===")
for p in doc.paragraphs[:30]:
    t = "".join(r.text for r in p.runs if r.text).strip()
    if t: print(f"  {t[:90]}")

print()
print("=== TABLO 9 (Params) ===")
for row in doc.tables[9].rows[:5]:
    print(f"  {ct(row.cells[0])!r:30} | {ct(row.cells[1])!r}")

print()
print("=== TABLO 10 (HW Tests) ===")
for row in doc.tables[10].rows:
    print(f"  {ct(row.cells[0])!r:35} | {ct(row.cells[1])!r}")

print()
print("=== TABLO 11 (SW Perf) ===")
for row in doc.tables[11].rows:
    print(f"  {ct(row.cells[0])!r:45} | {ct(row.cells[1])!r}")

print()
print("=== TABLO 12 (System Summary) ===")
for row in doc.tables[12].rows:
    print(f"  {ct(row.cells[0])!r:25} | {ct(row.cells[1])!r}")

print()
print("=== TABLO 13 (Param Summary) ===")
for row in doc.tables[13].rows:
    print(f"  {ct(row.cells[0])!r:30} | {ct(row.cells[1])!r}")
