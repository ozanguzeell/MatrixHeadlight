# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
from docx import Document

PATH = r"C:\Users\ozang\OneDrive\Desktop\MatrixHeadlight_son\rapor_english.docx"
doc = Document(PATH)

def get_text(para):
    return "".join(r.text for r in para.runs if r.text)

def set_text(para, text):
    runs = para.runs
    if not runs:
        para.add_run(text)
        return
    runs[0].text = text
    for r in runs[1:]:
        r.text = ""

# Para 68 — araştırma fonu notu
for i, para in enumerate(doc.paragraphs):
    t = get_text(para)
    if "Bilimsel Araştırma" in t or "Koordinatörlüğü" in t:
        set_text(para,
            'This study was supported by project No. "1234A" of the '
            'Istanbul Atlas University Scientific Research Projects '
            'Coordination Unit (BAP).')
        print(f"Para[{i}] translated: {get_text(para)[:90]}")

doc.save(PATH)
print("Saved.")
