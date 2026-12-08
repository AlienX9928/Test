# -*- coding: utf-8 -*-
"""Previa do cartaz montado: recorta a area util de cada folha e posiciona."""
import pymupdf
from PIL import Image

DPI = 110
PX = DPI / 25.4                      # px por mm
M = 6                                # margem da folha (mm)
AREA_W, AREA_H = 285, 198            # area util impressa (mm)
P_W, P_H = 554, 380                  # cartaz (mm)
EM_X, EM_Y = 277, 190

origens = {1: (0, EM_Y - 8), 2: (EM_X - 8, EM_Y - 8), 3: (0, 0), 4: (EM_X - 8, 0)}

doc = pymupdf.open("Cartaz-Grande-4-folhas-A4.pdf")
tela = Image.new("RGB", (int(P_W * PX), int(P_H * PX)), "white")

for i, page in enumerate(doc):
    ox, oy = origens[i + 1]
    pix = page.get_pixmap(matrix=pymupdf.Matrix(DPI / 72, DPI / 72))
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    # recorta so a area util (dentro das margens de 6 mm)
    box = (int(M * PX), int(M * PX),
           int((M + AREA_W) * PX), int((M + AREA_H) * PX))
    img = img.crop(box)
    # posicao da area util no cartaz
    left_mm = ox
    top_mm = P_H - (oy + AREA_H)
    tela.paste(img, (int(left_mm * PX), int(top_mm * PX)))

tela.save("previa/cartaz-montado.png")
print("ok", tela.size)
