# -*- coding: utf-8 -*-
"""Pagina 1 - cartaz A3 paisagem (420 x 297 mm)."""
import math

from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.units import mm

from .estilo import (
    BRANCO, CINZA_1, CINZA_2, CINZA_3, CINZA_4, CINZA_5, PAPEL, PRETO, TINTA,
    F, largura, tamanho_para_caber, bloco_texto, caps_espacado, cinza, circulo,
    confete, coracao, estrela, linha, retangulo_arredondado, raios_sol, brilho,
    onibus, pista, balao_fala, bandeirinhas, sombra_suave, texto_tracking,
    quebra_linhas, onibus_mini, capelo,
)
from .conteudo import CARTAZ

PAGINA = landscape(A3)          # 1190.55 x 841.89 pt
W, H = PAGINA                   # em pontos

M = 16 * mm                     # margem de seguranca
BARRA_H = 20 * mm
ASFALTO_H = 12 * mm


def desenhar(c, numero_pagina=None):
    c.setFillColor(PAPEL)
    c.rect(0, 0, W, H, stroke=0, fill=1)

    _fundo(c)
    _ilustracao(c)
    _texto(c)
    _barra_topo(c)
    _rodape(c)

    if numero_pagina:
        pass


# ------------------------------------------------------------------- fundo
def _fundo(c):
    cx, cy = 292 * mm, 150 * mm
    # halo de raios
    circulo(c, cx, cy, 108 * mm, preenchimento=cinza(0.928))
    raios_sol(c, cx, cy, 104 * mm, 121 * mm, n=48, cor=cinza(0.905))
    circulo(c, cx, cy, 108 * mm, preenchimento=cinza(0.955))

    # meio-tom no canto superior direito
    c.saveState()
    c.setFillColor(cinza(0.76))
    for i in range(20):
        for j in range(11):
            x = W - 8 * mm - i * 5.6 * mm
            y = H - 30 * mm - j * 5.6 * mm
            if y < 205 * mm or x < 300 * mm:
                continue
            dist = math.hypot(x - (W - 6 * mm), y - (H - 22 * mm))
            if dist > 62 * mm:
                continue
            r = 0.55 * mm * (0.35 + 0.65 * (dist / (62 * mm)))
            circulo(c, x, y, r, preenchimento=cinza(0.70), alpha=0.42)
    c.restoreState()

    # forma organica clara no canto inferior esquerdo
    c.saveState()
    p = c.beginPath()
    p.moveTo(0, 0)
    p.lineTo(0, 78 * mm)
    p.curveTo(34 * mm, 86 * mm, 66 * mm, 64 * mm, 88 * mm, 42 * mm)
    p.curveTo(104 * mm, 26 * mm, 110 * mm, 10 * mm, 112 * mm, 0)
    p.close()
    c.setFillColor(cinza(0.942))
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()

    # "asfalto" no rodape: o onibus roda por cima dele
    c.setFillColor(cinza(0.125))
    c.rect(0, 0, W, ASFALTO_H, stroke=0, fill=1)


# -------------------------------------------------------------- ilustracao
def _ilustracao(c):
    base_y = 30 * mm            # rodas assentam no asfalto

    # ------- onibus
    bx, bw = 187 * mm, 220 * mm
    onibus(c, bx, base_y, bw, texto_destino="5\u00ba ANO", texto_linha="LINHA 7.2")

    # ------- varal de bandeirinhas no alto a direita
    bandeirinhas(c, 196 * mm, 262 * mm, 411 * mm, 249 * mm, 10.5 * mm, n=10,
                 cor_a=PRETO, cor_b=cinza(0.76))

    # ------- balao de fala acima do onibus
    bf_w, bf_h = 82 * mm, 23 * mm
    bf_x, bf_y = 292 * mm, 167 * mm
    sombra_suave(c, bf_x, bf_y, bf_w, bf_h, 7 * mm, desloc=1.2 * mm)
    txt = CARTAZ["balao"]
    tam = tamanho_para_caber(txt, F("baloo", "ExtraBold"), bf_w - 14 * mm, 22)
    balao_fala(c, bf_x, bf_y, bf_w, bf_h, (bf_x + bf_w * 0.36, bf_y - 13 * mm),
               raio=7 * mm, contorno=PRETO, espessura=1.8,
               rabo_larg=9 * mm)
    c.setFillColor(PRETO)
    c.setFont(F("baloo", "ExtraBold"), tam)
    c.drawCentredString(bf_x + bf_w / 2, bf_y + bf_h / 2 - tam * 0.35, txt)

    # ------- confete e brilhos
    confete(c, [
        (150 * mm, 246 * mm, "estrela", 3.4 * mm, PRETO, 14),
        (160 * mm, 226 * mm, "brilho", 3.6 * mm, cinza(0.42), 0),
        (146 * mm, 209 * mm, "estrela", 2.2 * mm, cinza(0.55), 20),
        (392 * mm, 214 * mm, "estrela", 4.2 * mm, PRETO, -12),
        (405 * mm, 190 * mm, "triangulo", 3.0 * mm, cinza(0.52), 26),
        (372 * mm, 200 * mm, "risco", 2.8 * mm, cinza(0.60), 34),
        (262 * mm, 250 * mm, "circulo", 3.2 * mm, cinza(0.36), 0),
        (222 * mm, 238 * mm, "brilho", 2.6 * mm, cinza(0.55), 0),
        (395 * mm, 168 * mm, "circulo", 3.0 * mm, cinza(0.42), 0),
        (183 * mm, 232 * mm, "risco", 2.4 * mm, cinza(0.55), -20),
        (340 * mm, 243 * mm, "estrela", 2.4 * mm, cinza(0.48), 8),
        (416 * mm, 145 * mm, "estrela", 2.8 * mm, cinza(0.40), -6),
    ])


# ------------------------------------------------------------------- texto
def _texto(c):
    x0 = 17 * mm
    max_w = 131 * mm
    topo = H - BARRA_H - 12 * mm

    # ---- chamada
    tam_ch = 8.2
    f_ch = F("nunito", "Bold")
    caps_espacado(c, CARTAZ["chamada"], x0, topo - 2 * mm, f_ch, tam_ch, 2.5, CINZA_4)
    linha(c, x0, topo - 6.0 * mm, x0 + 16 * mm, topo - 6.0 * mm,
          cor=cinza(0.30), espessura=1.4)

    # ---- titulo
    f_tit = F("baloo", "ExtraBold")
    linhas = CARTAZ["titulo"]
    maior = max(largura(l, f_tit, 100) for l in linhas[:2])
    tam_t = 100 * max_w / maior
    tam_t = min(tam_t, 97.0)
    ent = tam_t * 0.875

    y = topo - 20 * mm
    for ln in linhas[:2]:
        c.setFillColor(PRETO)
        c.setFont(f_tit, tam_t)
        c.drawString(x0, y - tam_t * 0.80, ln)
        y -= ent

    # terceira linha em tarja preta
    ultima = linhas[2]
    tam_u = min(tam_t * 1.10, 108.0)
    w_txt = largura(ultima, f_tit, tam_u)
    while w_txt > max_w - 6 * mm and tam_u > 20:
        tam_u *= 0.97
        w_txt = largura(ultima, f_tit, tam_u)
    tarja_w = w_txt + 15 * mm
    tarja_h = tam_u * 1.02
    tarja_x = x0 - 5.5 * mm
    tarja_y = y - tam_u * 1.06
    sombra_suave(c, tarja_x, tarja_y, tarja_w, tarja_h, 3 * mm, desloc=1.8 * mm)
    retangulo_arredondado(c, tarja_x, tarja_y, tarja_w, tarja_h, 3 * mm,
                          preenchimento=PRETO)
    c.setFillColor(BRANCO)
    c.setFont(f_tit, tam_u)
    c.drawString(tarja_x + 6.4 * mm, tarja_y + tarja_h / 2 - tam_u * 0.35, ultima)

    # estrelinhas na tarja
    estrela(c, tarja_x + tarja_w + 8 * mm, tarja_y + tarja_h * 0.80, 3.0 * mm,
            preenchimento=cinza(0.28))
    estrela(c, tarja_x + tarja_w + 15 * mm, tarja_y + tarja_h * 0.34, 1.8 * mm,
            preenchimento=cinza(0.48))

    # ---- mensagem
    y_msg = tarja_y - 10 * mm
    tam_msg = 12.3
    ent_msg = 5.75 * mm
    bloco_texto(c, CARTAZ["mensagem"], x0, y_msg, max_w, F("nunito", "Regular"),
                tam_msg, ent_msg, cor=cinza(0.26), alinhamento="esq")

    # ---- selos (aprendizados / amizades / novas aventuras)
    _selos(c, x0, 72 * mm, max_w)

    # ---- assinatura
    _assinatura(c, x0, 30 * mm, max_w)


def _selos(c, x0, y, max_w):
    """Tres pequenos selos circulares que resumem a mensagem."""
    itens = [("APRENDIZADOS", "livro"), ("AMIZADES", "coracao"),
             ("NOVAS AVENTURAS", "estrela")]
    n = len(itens)
    col_w = max_w / n
    r = 13.5 * mm
    for i, (rotulo, icone) in enumerate(itens):
        cx = x0 + col_w * (i + 0.5)
        cy = y + r
        circulo(c, cx, cy, r, preenchimento=None, contorno=cinza(0.72),
                espessura=1.0)
        circulo(c, cx, cy, r * 0.86, preenchimento=None, contorno=cinza(0.86),
                espessura=0.6)
        if icone == "livro":
            _icone_livro(c, cx, cy, r * 0.52)
        elif icone == "coracao":
            coracao(c, cx, cy - 0.6 * mm, r * 0.30, cor=cinza(0.30))
        else:
            estrela(c, cx, cy + 0.6 * mm, r * 0.44, preenchimento=cinza(0.30))

        f = F("nunito", "Bold")
        tam = tamanho_para_caber(rotulo, f, col_w - 2 * mm, 7.4)
        caps_espacado(c, rotulo, cx - (col_w - 2 * mm) / 2, y - 7.2 * mm, f, tam,
                      1.3, CINZA_4, alinhamento="centro",
                      largura_caixa=col_w - 2 * mm)


def _icone_livro(c, cx, cy, s):
    """Livro aberto (duas paginas) visto de frente."""
    c.saveState()
    c.setFillColor(cinza(0.30))
    for lado in (-1, 1):
        p = c.beginPath()
        p.moveTo(cx, cy - s * 0.30)
        p.lineTo(cx + lado * s * 0.92, cy - s * 0.52)
        p.lineTo(cx + lado * s * 0.92, cy + s * 0.40)
        p.lineTo(cx, cy + s * 0.56)
        p.close()
        c.drawPath(p, stroke=0, fill=1)
    # paginas (linhas claras)
    c.setStrokeColor(PAPEL)
    c.setLineWidth(max(0.9, s * 0.075))
    c.setLineCap(1)
    for lado in (-1, 1):
        for k, fy in enumerate((0.18, -0.04, -0.26)):
            x1 = cx + lado * s * 0.18
            x2 = cx + lado * s * 0.78
            c.line(x1, cy - fy * s - s * 0.06, x2, cy - fy * s - s * 0.15)
    # lombada
    c.setLineWidth(max(1.4, s * 0.13))
    c.setStrokeColor(PAPEL)
    c.line(cx, cy - s * 0.30, cx, cy + s * 0.56)
    c.restoreState()


def _assinatura(c, x0, y, max_w):
    # fio pontilhado
    linha(c, x0, y + 13 * mm, x0 + max_w - 28 * mm, y + 13 * mm,
          cor=cinza(0.62), espessura=0.9, tracejado=[2.4, 2.0])

    c.setFillColor(CINZA_4)
    f_mao = F("caveat", "Regular")
    tam_mao = 21
    c.setFont(f_mao, tam_mao)
    c.drawString(x0, y, CARTAZ["assinatura_1"])
    w1 = largura(CARTAZ["assinatura_1"], f_mao, tam_mao)

    c.setFillColor(PRETO)
    f_ass = F("baloo", "SemiBold")
    tam_ass = 15.5
    c.setFont(f_ass, tam_ass)
    c.drawString(x0 + w1 + 3.6 * mm, y + 1.0 * mm, CARTAZ["assinatura_2"])

    # onibuszinho discreto na assinatura
    onibus_mini(c, x0 + max_w - 16 * mm, y + 3.4 * mm, 11 * mm, cor=cinza(0.45))


# --------------------------------------------------------------- barra topo
def _barra_topo(c):
    c.setFillColor(PRETO)
    c.rect(0, H - BARRA_H, W, BARRA_H, stroke=0, fill=1)

    for i in range(3):
        circulo(c, M + 1.6 * mm + i * 4.0 * mm, H - BARRA_H / 2, 0.8 * mm,
                preenchimento=cinza(0.70))

    txt = CARTAZ["faixa_topo"]
    f = F("nunito", "Bold")
    tam = tamanho_para_caber(txt, f, 170 * mm, 8.8)
    caps_espacado(c, txt, M + 15 * mm, H - BARRA_H / 2 - tam * 0.35, f, tam, 2.0,
                  BRANCO)

    # lado direito: estrelas
    x_dir = W - M
    estrela(c, x_dir - 4 * mm, H - BARRA_H / 2, 2.4 * mm, preenchimento=cinza(0.88))
    estrela(c, x_dir - 13 * mm, H - BARRA_H / 2 + 1.5 * mm, 1.6 * mm,
            preenchimento=cinza(0.62))
    estrela(c, x_dir - 20 * mm, H - BARRA_H / 2 - 1.4 * mm, 1.3 * mm,
            preenchimento=cinza(0.80))


# ------------------------------------------------------------------ rodape
def _rodape(c):
    tam = 6.8
    f = F("nunito", "Bold")
    txt = CARTAZ["faixa_rodape"]
    y = 4.4 * mm
    w = texto_tracking(txt, f, tam, 2.4)
    x_ini = (W - w) / 2.0
    caps_espacado(c, txt, x_ini, y, f, tam, 2.4, cinza(0.90))
    estrela(c, x_ini - 7 * mm, y + 2.0 * mm, 1.9 * mm, preenchimento=cinza(0.72))
    estrela(c, x_ini + w + 7 * mm, y + 2.0 * mm, 1.9 * mm, preenchimento=cinza(0.72))

    # tracejado de pista dos dois lados do texto
    c.saveState()
    c.setStrokeColor(cinza(0.86))
    c.setLineWidth(2.6)
    c.setDash(7 * mm, 5 * mm)
    c.setLineCap(0)
    c.line(M + 2 * mm, y + 2.4 * mm, x_ini - 14 * mm, y + 2.4 * mm)
    c.line(x_ini + w + 14 * mm, y + 2.4 * mm, W - M - 2 * mm, y + 2.4 * mm)
    c.restoreState()
