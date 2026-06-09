# -*- coding: utf-8 -*-
"""
fix_refs.py
  1. Yanlis yere eklenen [5]-[10] paragraflarini sil (para 243-248)
  2. [4] kaynakcasinin (para 361'e esit baslayan) ARKASINDAN dogru ekle
"""
import sys, io, copy
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC  = r"C:\Users\ozang\OneDrive\Desktop\MatrixHeadlight_son\dolu_rapor.docx"
doc = Document(SRC)
paras = doc.paragraphs

# ──────────────────────────────────────────────────────────
# 1. Yanlis yere eklenenleri bul ve XML'den sil
# ──────────────────────────────────────────────────────────
to_delete = []
for i, para in enumerate(paras):
    t = "".join(r.text for r in para.runs if r.text).strip()
    if t.startswith("[5]") or t.startswith("[6]") or t.startswith("[7]") or \
       t.startswith("[8]") or t.startswith("[9]") or t.startswith("[10]"):
        to_delete.append(para._p)

for elem in to_delete:
    elem.getparent().remove(elem)
print(f"{len(to_delete)} yanlis paragraf silindi.")

# Yeniden yukle (XML degisti)
doc.save(SRC)
doc = Document(SRC)
paras = doc.paragraphs

# ──────────────────────────────────────────────────────────
# 2. [4] ile baslayan paragraf — dogru konuma ekle
# ──────────────────────────────────────────────────────────
KAYNAKLAR = [
    '[5] G. Jocher, A. Chaurasia ve J. Qiu, YOLO by Ultralytics, 2023. [Online]. Erisim: https://github.com/ultralytics/ultralytics',
    '[6] M. Hamm, N. Vietz, S. Selle ve P. Stuber, A versatile driving simulator for the evaluation of adaptive headlight systems, SAE Technical Paper 2012-01-0299, 2012.',
    '[7] T. Bucher, C. Curio, J. Edelbrunner et al., Image processing and behavior planning for intelligent vehicles, IEEE Trans. Ind. Electron., vol. 50, no. 1, pp. 62-75, 2003.',
    '[8] M. Maier, A. Dorri ve M. Bhatt, Embedded real-time control using ESP32 and RTOS for automotive applications, Proc. IEEE ICIT, Melbourne, 2021.',
    '[9] G. Bradski ve A. Kaehler, Learning OpenCV: Computer Vision with the OpenCV Library, 1. baski. O\'Reilly Media, 2008.',
    '[10] W. W. Peterson ve D. T. Brown, Cyclic codes for error detection, Proc. IRE, vol. 49, no. 1, ss. 228-235, Ocak 1961.',
]

ref4_para = None
for para in paras:
    t = "".join(r.text for r in para.runs if r.text).strip()
    if t.startswith("[4]"):
        ref4_para = para
        break

if ref4_para:
    print(f"[4] bulundu: {ref4_para._p}")
    current_p = ref4_para._p
    for ref_text in KAYNAKLAR:
        new_p = OxmlElement("w:p")
        src_pPr = current_p.find(qn("w:pPr"))
        if src_pPr is not None:
            new_p.append(copy.deepcopy(src_pPr))
        new_r = OxmlElement("w:r")
        # rPr kopyala
        for r_elem in current_p.findall(qn("w:r")):
            rpr = r_elem.find(qn("w:rPr"))
            if rpr is not None:
                new_r.append(copy.deepcopy(rpr))
                break
        new_t = OxmlElement("w:t")
        new_t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        new_t.text = ref_text
        new_r.append(new_t)
        new_p.append(new_r)
        current_p.addnext(new_p)
        current_p = new_p
    print("Kaynakca [5]-[10] dogru konuma eklendi.")
else:
    print("HATA: [4] ile baslayan paragraf bulunamadi!")

# ──────────────────────────────────────────────────────────
# Kaydet ve dogrula
# ──────────────────────────────────────────────────────────
doc.save(SRC)
print("Kaydedildi.")

# Dogrulama
doc2 = Document(SRC)
print("\n=== Kaynakca Dogrulama ===")
in_ref = False
for para in doc2.paragraphs:
    t = "".join(r.text for r in para.runs if r.text).strip()
    if "KAYNAKÇA" in t or "KAYNAKCA" in t.upper():
        in_ref = True
    if in_ref and t:
        print(f"  {t[:100]}")
    if in_ref and ("ESP32 Firmware" in t or "EK " in t):
        break
