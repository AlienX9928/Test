# -*- coding: utf-8 -*-
"""
Gera o cartaz GRANDE em 4 folhas A4 (montagem 554 x 380 mm) + o guia de montagem.

Uso:  python gerar_grande.py
Saida:
  Cartaz-Grande-4-folhas-A4.pdf   (4 paginas A4 paisagem, prontas para imprimir)
  Guia-de-montagem.pdf            (1 pagina A4 com o esquema e o passo a passo)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.pdfgen import canvas as canvas_lib
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm

from lib.estilo import (
    registrar_fontes, F, cinza,
)
from lib.estilo import (
    BRANCO, PAPEL, PRETO, CINZA_4, circulo, estrela, linha,
    retangulo_arredondado, caps_espacado, tamanho_para_caber, onibus_mini,
)
from lib import cartaz_grande as cg
from lib.conteudo import CARTAZ

BASE = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(BASE, "Cartaz-Grande-4-folhas-A4.pdf")
GUIA = os.path.join(BASE, "Guia-de-montagem.pdf")


def gerar(caminho=SAIDA):
    registrar_fontes()
    c = canvas_lib.Canvas(caminho, pagesize=landscape(A4), pageCompression=1)
    c.setTitle("Parab\u00e9ns, Turma do 5\u00ba Ano! \u2014 Cartaz grande em 4 folhas A4")
    c.setAuthor("Monitora Rita \u2014 Linha 7.2")
    c.setSubject("Cartaz de formatura para montar em 4 folhas A4 (554 x 380 mm)")

    for n in (1, 2, 3, 4):
        cg.desenhar_folha(c, n)
        c.showPage()
    c.save()

    _pos_processar(caminho)
    _guia(GUIA)
    return caminho


def _pos_processar(caminho):
    try:
        import pymupdf
    except ImportError:
        return
    doc = pymupdf.open(caminho)
    doc.set_metadata({
        "title": "Parab\u00e9ns, Turma do 5\u00ba Ano! \u2014 Cartaz 4 folhas A4",
        "author": "Monitora Rita \u2014 Linha 7.2",
        "subject": "Cartaz grande montado em 4 folhas A4 (54,6 x 37,4 cm)",
        "keywords": "formatura, 5\u00ba ano, \u00f4nibus escolar, cartaz, 4 folhas",
        "creator": "Homenagem Monitora Rita",
    })
    doc.save(caminho + ".tmp", garbage=3, deflate=True, clean=True)
    doc.close()
    os.replace(caminho + ".tmp", caminho)


# ------------------------------------------------------------ guia impresso
def _guia(caminho):
    W, H = A4
    c = canvas_lib.Canvas(caminho, pagesize=A4, pageCompression=1)
    c.setTitle("Guia de montagem \u2014 Cartaz em 4 folhas A4")

    c.setFillColor(PAPEL)
    c.rect(0, 0, W, H, stroke=0, fill=1)

    # faixa preta do topo
    c.setFillColor(PRETO)
    c.rect(0, H - 26 * mm, W, 26 * mm, stroke=0, fill=1)
    f = F("baloo", "ExtraBold")
    c.setFillColor(BRANCO)
    c.setFont(f, 15)
    c.drawString(15 * mm, H - 16 * mm, "COMO MONTAR O CARTAZ")
    c.setFont(F("nunito", "Bold"), 7.6)
    c.setFillColor(cinza(0.78))
    c.drawString(15 * mm, H - 21.4 * mm,
                 "4 FOLHAS A4 PAISAGEM  \u00b7  RESULTADO: 55,4 \u00d7 38 CM  \u00b7  "
                 "IMPRIMA EM 100%")

    # -------------------------------------------------- esquema de montagem
    x0, y0 = 15 * mm, 200 * mm
    w, h = 105 * mm, 64 * mm
    c.setStrokeColor(cinza(0.30))
    c.setLineWidth(1.2)
    c.rect(x0, y0, w, h, stroke=1, fill=0)

    labels = {1: "1", 2: "2", 3: "3", 4: "4"}
    nomes = {1: "SUP. ESQ.", 2: "SUP. DIR.", 3: "INF. ESQ.", 4: "INF. DIR."}
    for i in range(2):
        for j in range(2):
            n = (1 - j) * 2 + i + 1
            x = x0 + i * w / 2
            y = y0 + j * h / 2
            c.setFillColor(cinza(0.93) if (i + j) % 2 else cinza(0.965))
            c.rect(x, y, w / 2, h / 2, stroke=0, fill=1)
            c.setStrokeColor(cinza(0.45))
            c.setLineWidth(0.6)
            c.rect(x, y, w / 2, h / 2, stroke=1, fill=0)
            c.setFillColor(PRETO)
            c.setFont(F("baloo", "ExtraBold"), 26)
            c.drawCentredString(x + w / 4, y + h / 4 - 3 * mm, labels[n])
            c.setFillColor(cinza(0.42))
            c.setFont(F("nunito", "Bold"), 6.4)
            c.drawCentredString(x + w / 4, y + h / 4 - 10 * mm, nomes[n])

    # setas de encaixe
    c.setFillColor(cinza(0.32))
    c.setFont(F("nunito", "Bold"), 7.2)
    c.drawCentredString(x0 + w / 2, y0 - 5.4 * mm,
                        "a folha 2 encosta na guia da folha 1  \u00b7  "
                        "as folhas 3 e 4 vao embaixo")

    # -------------------------------------------------- passos
    passos = [
        ("Imprima as 4 paginas em A4 paisagem, escala 100%.",
         "Nunca use \u201cajustar \u00e0 p\u00e1gina\u201d: o tamanho tem de ser o real."),
        ("Corte o excedente das folhas 2, 3 e 4.",
         "Nas bordas com linha tracejada ESCURA, corte os 8 mm que sobram."),
        ("Junte as duas de cima.",
         "A folha 2 encosta a borda na guia tracejada clara da folha 1, "
         "alinhando a imagem (o desenho continua sem salto)."),
        ("Junte as duas de baixo.",
         "Mesmo processo: a folha 4 encosta na guia da folha 3."),
        ("Cole as duas metades.",
         "Passe fita adesiva atr\u00e1s ou cole em uma cartolina A2 de base."),
        ("Deixe secar e pendure.",
         "Se quiser, plastifique ou passe fita larga nas bordas para durar."),
    ]
    y = 186 * mm
    for i, (titulo, det) in enumerate(passos, 1):
        circulo(c, 19 * mm, y + 1.2 * mm, 4.2 * mm, preenchimento=PRETO)
        c.setFillColor(BRANCO)
        c.setFont(F("baloo", "Bold"), 9.5)
        c.drawCentredString(19 * mm, y - 0.2 * mm, str(i))
        c.setFillColor(PRETO)
        c.setFont(F("nunito", "Bold"), 9.6)
        c.drawString(27 * mm, y, titulo)
        c.setFillColor(cinza(0.38))
        c.setFont(F("nunito", "Regular"), 8.4)
        c.drawString(27 * mm, y - 5.2 * mm, det)
        y -= 16.6 * mm

    # -------------------------------------------------- dicas
    caixa_y = 12 * mm
    retangulo_arredondado(c, 15 * mm, caixa_y, W - 30 * mm, 58 * mm, 4 * mm,
                          preenchimento=cinza(0.945))
    c.setFillColor(PRETO)
    c.setFont(F("nunito", "Bold"), 8.6)
    c.drawString(21 * mm, caixa_y + 48 * mm, "ANTES DE IMPRIMIR")
    dicas = [
        "Confira no visualizador se a p\u00e1gina est\u00e1 em A4 PAISAGEM e a escala em 100%.",
        "Imprima uma folha de teste em preto e branco para ver o contraste dos cinzas.",
        "As legendas \u201cFOLHA 1 DE 4\u201d ficam na margem branca e desaparecem depois do corte.",
        "As guias claras somem quando a folha vizinha \u00e9 colada por cima delas.",
        "O resultado montado tem 55,4 \u00d7 38 cm \u2014 cabe no fundo do \u00f4nibus.",
    ]
    yy = caixa_y + 40 * mm
    for d in dicas:
        c.setFillColor(cinza(0.25))
        c.setFont(F("nunito", "Regular"), 8.0)
        c.drawString(21 * mm, yy, "\u2022  " + d)
        yy -= 6.6 * mm

    # onibuszinho decorativo
    onibus_mini(c, W - 34 * mm, 64 * mm, 16 * mm, cor=cinza(0.55))
    estrela(c, W - 44 * mm, 74 * mm, 2.2 * mm, preenchimento=cinza(0.70))

    c.setFillColor(cinza(0.55))
    c.setFont(F("nunito", "Regular"), 6.6)
    c.drawCentredString(W / 2, 7.0 * mm,
                        "Homenagem da Monitora Rita \u2014 Linha 7.2  \u00b7  "
                        "formatura do 5\u00ba ano")
    c.save()

    try:
        import pymupdf
        doc = pymupdf.open(caminho)
        doc.set_metadata({
            "title": "Guia de montagem \u2014 cartaz em 4 folhas A4",
            "author": "Monitora Rita \u2014 Linha 7.2",
        })
        doc.save(caminho + ".tmp", garbage=3, deflate=True, clean=True)
        doc.close()
        os.replace(caminho + ".tmp", caminho)
    except ImportError:
        pass


if __name__ == "__main__":
    destino = sys.argv[1] if len(sys.argv) > 1 else SAIDA
    print("Gerando:", gerar(destino))
    print("Guia:", GUIA)
