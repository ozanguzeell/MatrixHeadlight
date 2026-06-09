# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
from docx import Document

PATH = r"C:\Users\ozang\OneDrive\Desktop\MatrixHeadlight_son\dolu_rapor_en.docx"
doc = Document(PATH)

def ct(cell):
    return "".join(r.text for p in cell.paragraphs for r in p.runs if r.text)

print("=== TUM PARAGRAFLAR ===")
for i, p in enumerate(doc.paragraphs):
    t = "".join(r.text for r in p.runs if r.text).strip()
    if t:
        print(f"[{i:3d}] {t[:110]}")

print()
print("=== TUM TABLO HUCRELERI ===")
for ti, tbl in enumerate(doc.tables):
    for ri, row in enumerate(tbl.rows):
        for ci, cell in enumerate(row.cells):
            t = ct(cell).strip()
            if t:
                print(f"T[{ti}][{ri},{ci}] {t[:100]}")
