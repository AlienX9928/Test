# -*- coding: utf-8 -*-
"""
Pagina 1 - cartaz A3 paisagem (420 x 297 mm).

Hierarquia pensada para o fundo de um onibus escolar: quem olha de longe le
"PARABENS, TURMA DO 5o ANO!" e o painel preto "A AVENTURA CONTINUA!"; quem
chega perto le a mensagem, os selos e a assinatura.
"""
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

M = 15 * mm                     # margem de seguranca
BARRA_H = 19 * mm               # faixa preta do topo
ASFALTO_H = 13 * mm             # asfalto do rodape


def desenhar(c, numero_pagina=None):
    c.setFillColor(PAPEL)
    c.rect(0, 0, W, H, stroke=0, fill=1)

    _fundo(c)
    _ilustracao(c)
    _texto(c)
    _barra_topo(c)
    _rodape(c)


# ------------------------------------------------------------------- fundo
def _fundo(c):
    cx, cy = 291 * mm, 147 * mm
    circulo(c, cx, cy, 110 * mm, preenchimento=cinza(0.925))
    raios_sol(c, cx, cy, 106 * mm, 123 * mm, n=52, cor=cinza(0.898))
    circulo(c, cx, cy, 110 * mm, preenchimento=cinza(0.955))

    # meio-tom no canto superior direito
    c.saveState()
    for i in range(22):
        for j in range(12):
            x = W - 7 * mm - i * 5.2 * mm
            y = H - 26 * mm - j * 5.2 * mm
            if y < 208 * mm or x < 302 * mm:
                continue
            dist = math.hypot(x - (W - 4 * mm), y - (H - 20 * mm))
            if dist > 66 * mm:
                continue
            r = 0.58 * mm * (0.30 + 0.70 * (dist / (66 * mm)))
            circulo(c, x, y, r, preenchimento=cinza(0.68), alpha=0.40)
    c.restoreState()

    # forma organica clara no canto inferior esquerdo
    c.saveState()
    p = c.beginPath()
    p.moveTo(0, 0)
    p.lineTo(0, 74 * mm)
    p.curveTo(32 * mm, 82 * mm, 62 * mm, 62 * mm, 84 * mm, 40 * mm)
    p.curveTo(100 * mm, 24 * mm, 106 * mm, 9 * mm, 108 * mm, 0)
    p.close()
    c.setFillColor(cinza(0.940))
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()

    # asfalto no rodape (o onibus roda por cima)
    c.setFillColor(cinza(0.125))
    c.rect(0, 0, W, ASFALTO_H, stroke=0, fill=1)


# -------------------------------------------------------------- ilustracao
def _ilustracao(c):
    base_y = 30 * mm                       # rodas assentam aqui

    onibus(c, 194 * mm, base_y, 212 * mm, texto_destino="5\u00ba ANO",
           texto_linha="LINHA 7.2")

    # varal de bandeirinhas no alto
    bandeirinhas(c, 196 * mm, 260 * mm, 412 * mm, 246 * mm, 10.5 * mm, n=10,
                 cor_a=PRETO, cor_b=cinza(0.76))

    # balao de fala acima do onibus
    bf_w, bf_h = 84 * mm, 23 * mm
    bf_x, bf_y = 293 * mm, 166 * mm
    sombra_suave(c, bf_x, bf_y, bf_w, bf_h, 7 * mm, desloc=1.2 * mm)
    txt = CARTAZ["balao"]
    balao_fala(c, bf_x, bf_y, bf_w, bf_h, (bf_x + bf_w * 0.36, bf_y - 13 * mm),
               raio=7 * mm, contorno=PRETO, espessura=1.9, rabo_larg=9 * mm)
    tam = tamanho_para_caber(txt, F("baloo", "ExtraBold"), bf_w - 13 * mm, 23)
    c.setFillColor(PRETO)
    c.setFont(F("baloo", "ExtraBold"), tam)
    c.drawCentredString(bf_x + bf_w / 2, bf_y + bf_h / 2 - tam * 0.35, txt)

    confete(c, [
        (158 * mm, 253 * mm, "estrela", 3.0 * mm, PRETO, 14),
        (160 * mm, 216 * mm, "brilho", 3.0 * mm, cinza(0.42), 0),
        (392 * mm, 212 * mm, "estrela", 4.2 * mm, PRETO, -12),
        (405 * mm, 188 * mm, "triangulo", 3.0 * mm, cinza(0.52), 26),
        (372 * mm, 198 * mm, "risco", 2.8 * mm, cinza(0.60), 34),
        (262 * mm, 247 * mm, "circulo", 3.2 * mm, cinza(0.36), 0),
        (222 * mm, 235 * mm, "brilho", 2.6 * mm, cinza(0.55), 0),
        (395 * mm, 166 * mm, "circulo", 3.0 * mm, cinza(0.42), 0),
        (183 * mm, 230 * mm, "risco", 2.4 * mm, cinza(0.55), -20),
        (340 * mm, 240 * mm, "estrela", 2.4 * mm, cinza(0.48), 8),
        (414 * mm, 143 * mm, "estrela", 2.6 * mm, cinza(0.40), -6),
    ])


# ------------------------------------------------------------------- texto
def _texto(c):
    """
    Coluna esquerda em pilha vertical. O titulo usa o maior corpo possivel
    (mesmo tamanho nas 3 linhas) para ser lido do fundo de um onibus; a
    mensagem de apoio fica logo abaixo e os vaos absorvem a sobra de espaco.
    """
    x0 = 16 * mm
    max_w = 149 * mm
    topo = H - BARRA_H - 10 * mm
    base_limite = 10 * mm

    f_tit = F("baloo", "ExtraBold")
    f_msg = F("nunito", "Regular")
    linhas_tit = CARTAZ["titulo_linhas"]

    # ------------------------------------------------ mensagem (5 linhas)
    tam_msg, ent_msg = 12.3, 5.80 * mm
    linhas_msg = quebra_linhas(CARTAZ["mensagem"], f_msg, tam_msg, max_w)
    alt_msg = len(linhas_msg) * ent_msg

    # ------------------------------------------------ alturas fixas
    H_CHAMADA = 4.2 * mm
    H_PAINEL = 39 * mm
    H_SELOS = 38 * mm
    H_ASSIN = 13 * mm
    g = [4.6, 3.6, 7.5, 5.6, 8.0, 12.0]      # vaos minimos

    # ------------------------------------------------ corpo do titulo
    # a tarja da ultima linha e mais larga que o texto
    maior = max(largura(l, f_tit, 100) for l in linhas_tit)
    tam = 100 * (max_w + 5.5 * mm) / maior
    tam = min(tam, 112.0)
    ent_tit = tam * 0.995

    for _ in range(120):
        h_tarja = tam * 1.14
        h_tit = ent_tit * (len(linhas_tit) - 1) + h_tarja
        total = (H_CHAMADA + h_tit + H_PAINEL + alt_msg + H_SELOS + H_ASSIN +
                 sum(g) * mm)
        sobra = (topo - base_limite) - total
        if sobra >= 0:
            break
        tam *= 0.985
        ent_tit = tam * 0.995

    # distribui a sobra (ate 5 mm por vao) e reavalia altura do titulo
    if sobra > 0:
        extra = min(5.0, sobra / (len(g) * mm))
        g = [v + extra for v in g]
        sobra2 = (topo - base_limite) - (
            H_CHAMADA + h_tit + H_PAINEL + alt_msg + H_SELOS + H_ASSIN +
            sum(g) * mm)
        if sobra2 > 0 and tam < 118.0:
            tam = min(118.0, tam + sobra2 / (mm * 3.05))
            ent_tit = tam * 0.995
            h_tarja = tam * 1.14
            h_tit = ent_tit * (len(linhas_tit) - 1) + h_tarja

    g = [v * mm for v in g]

    # ------------------------------------------------ posicoes (topo -> base)
    y = topo
    y_chamada = y - H_CHAMADA
    y -= H_CHAMADA + g[0]

    y_tit1_base = y - tam * 0.76
    y -= ent_tit * (len(linhas_tit) - 1)
    y_tarja_base = y - h_tarja
    y -= h_tarja + g[1]

    y_painel_base = y - H_PAINEL
    y -= H_PAINEL + g[2]

    y_msg_base = y - alt_msg
    y -= alt_msg + g[3]

    y_selos_base = y - H_SELOS
    y -= H_SELOS + g[4]

    y_ass_base = y

    # ------------------------------------------------ desenho
    f_ch = F("nunito", "Bold")
    caps_espacado(c, CARTAZ["chamada"], x0, y_chamada, f_ch, 8.4, 2.6, CINZA_4)
    linha(c, x0, y_chamada - 1.6 * mm, x0 + 15 * mm, y_chamada - 1.6 * mm,
          cor=cinza(0.30), espessura=1.5)

    # linhas 1 e 2 em preto
    c.setFillColor(PRETO)
    c.setFont(f_tit, tam)
    yy = y_tit1_base
    for l in linhas_tit[:2]:
        c.drawString(x0, yy, l)
        yy -= ent_tit

    # ultima linha em tarja preta
    ultima = linhas_tit[2]
    w2 = largura(ultima, f_tit, tam)
    tarja_w = w2 + 12 * mm
    tarja_x = x0 - 5.5 * mm
    sombra_suave(c, tarja_x, y_tarja_base, tarja_w, h_tarja, 4 * mm,
                 desloc=2.4 * mm)
    retangulo_arredondado(c, tarja_x, y_tarja_base, tarja_w, h_tarja, 4 * mm,
                          preenchimento=PRETO)
    c.setFillColor(BRANCO)
    c.setFont(f_tit, tam)
    c.drawString(tarja_x + 6.2 * mm, y_tarja_base + h_tarja / 2 - tam * 0.35,
                 ultima)

    estrela(c, tarja_x + tarja_w + 6.5 * mm, y_tarja_base + h_tarja * 0.66,
            2.6 * mm, preenchimento=cinza(0.30))
    estrela(c, tarja_x + tarja_w + 12.5 * mm, y_tarja_base + h_tarja * 0.22,
            1.7 * mm, preenchimento=cinza(0.52))

    _painel(c, x0 - 5.5 * mm, y_painel_base, max_w + 11 * mm, H_PAINEL)

    bloco_texto(c, CARTAZ["mensagem"], x0, y_painel_base - 5.8 * mm, max_w, f_msg,
                tam_msg, ent_msg, cor=cinza(0.28), alinhamento="esq")

    _selos(c, x0, y_selos_base, max_w, H_SELOS)
    _assinatura(c, x0, y_ass_base, max_w)


def _painel(c, x, y, w, h):
    """Painel preto: a frase que precisa ser lida de longe."""
    retangulo_arredondado(c, x, y, w, h, 4 * mm, preenchimento=cinza(0.10))
    # fio claro interno
    retangulo_arredondado(c, x + 2.2 * mm, y + 2.2 * mm, w - 4.4 * mm,
                          h - 4.4 * mm, 2.5 * mm, contorno=cinza(0.42),
                          espessura=0.8)

    txt_peq = CARTAZ["painel_pequeno"]
    txt_gra = CARTAZ["painel_grande"]
    f_peq = F("nunito", "Bold")
    f_gra = F("baloo", "ExtraBold")

    tam_p = min(10.2, tamanho_para_caber(txt_peq, f_peq, w - 30 * mm, 10.2))
    # desconta o espacamento entre letras para nao vazar do painel
    while texto_tracking(txt_peq, f_peq, tam_p, 2.6) > w - 14 * mm and tam_p > 6:
        tam_p -= 0.2
    tam_g = min(44.0, tamanho_para_caber(txt_gra, f_gra, w - 24 * mm, 44.0))

    total = tam_p * 1.0 + 4.0 * mm + tam_g
    y_base = y + (h + total) / 2.0

    caps_espacado(c, txt_peq, x, y_base - tam_p, f_peq, tam_p, 2.6,
                  cinza(0.72), alinhamento="centro", largura_caixa=w)
    c.setFillColor(BRANCO)
    c.setFont(f_gra, tam_g)
    c.drawCentredString(x + w / 2,
                        y_base - tam_p - 4.0 * mm - tam_g * 0.90, txt_gra)

    # estrelinhas nos cantos do painel
    for ex, ey in ((x + 7.0 * mm, y + h - 7.0 * mm),
                   (x + w - 7.0 * mm, y + h - 7.0 * mm)):
        estrela(c, ex, ey, 1.7 * mm, preenchimento=cinza(0.55))


def _selos(c, x0, y, max_w, h=36 * mm):
    """Tres selos circulares que resumem a mensagem (base do bloco em y)."""
    itens = [("APRENDIZADOS", "livro", "li\u00e7\u00f5es que ficam"),
             ("AMIZADES", "coracao", "parceria de verdade"),
             ("NOVAS AVENTURAS", "estrela", "o 6\u00ba ano chegando")]
    n = len(itens)
    col_w = max_w / n
    r = 12.0 * mm
    cy = y + h - r                      # topo do bloco
    y_rotulo = y + h - 2 * r - 5.0 * mm
    y_legenda = y_rotulo - 5.4 * mm

    for i, (rotulo, icone, legenda) in enumerate(itens):
        cx = x0 + col_w * (i + 0.5)
        circulo(c, cx, cy, r, contorno=cinza(0.74), espessura=1.1)
        circulo(c, cx, cy, r * 0.855, contorno=cinza(0.88), espessura=0.6)
        if icone == "livro":
            _icone_livro(c, cx, cy, r * 0.50)
        elif icone == "coracao":
            coracao(c, cx, cy - 0.4 * mm, r * 0.29, cor=cinza(0.26))
        else:
            estrela(c, cx, cy + 0.4 * mm, r * 0.42, preenchimento=cinza(0.26))

        f = F("nunito", "Bold")
        tam = tamanho_para_caber(rotulo, f, col_w - 1 * mm, 7.0)
        caps_espacado(c, rotulo, cx - (col_w - 1 * mm) / 2, y_rotulo, f, tam,
                      1.5, CINZA_4, alinhamento="centro",
                      largura_caixa=col_w - 1 * mm)
        c.setFillColor(cinza(0.52))
        c.setFont(F("nunito", "Regular"), 9.0)
        c.drawCentredString(cx, y_legenda, legenda)


def _icone_livro(c, cx, cy, s):
    """Livro aberto (duas paginas) visto de frente."""
    c.saveState()
    c.setFillColor(cinza(0.26))
    for lado in (-1, 1):
        p = c.beginPath()
        p.moveTo(cx, cy - s * 0.30)
        p.lineTo(cx + lado * s * 0.92, cy - s * 0.52)
        p.lineTo(cx + lado * s * 0.92, cy + s * 0.40)
        p.lineTo(cx, cy + s * 0.56)
        p.close()
        c.drawPath(p, stroke=0, fill=1)
    c.setStrokeColor(PAPEL)
    c.setLineWidth(max(0.9, s * 0.070))
    c.setLineCap(1)
    for lado in (-1, 1):
        for fy in (0.14, -0.06, -0.26):
            c.line(cx + lado * s * 0.16, cy - fy * s - s * 0.04,
                   cx + lado * s * 0.80, cy - fy * s - s * 0.13)
    c.setLineWidth(max(1.4, s * 0.13))
    c.line(cx, cy - s * 0.30, cx, cy + s * 0.56)
    c.restoreState()


def _ondulacao(c, x0, y, max_w, cor=None):
    """Linha ondulada decorativa (fecha o bloco de texto com leveza)."""
    if cor is None:
        cor = cinza(0.72)
    c.saveState()
    c.setStrokeColor(cor)
    c.setLineWidth(1.1)
    p = c.beginPath()
    p.moveTo(x0, y)
    passo = max_w / 9.0
    for i in range(9):
        x1 = x0 + passo * i
        p.curveTo(x1 + passo * 0.28, y + 1.5 * mm, x1 + passo * 0.5, y + 1.5 * mm,
                  x1 + passo * 0.5, y)
        p.curveTo(x1 + passo * 0.5, y - 1.5 * mm, x1 + passo * 0.72, y - 1.5 * mm,
                  x1 + passo, y)
    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()


def _assinatura(c, x0, y_base, max_w):
    """Assinatura em uma linha (compacta), com coracao e onibuszinho."""
    y = y_base + 3.2 * mm

    c.setFillColor(CINZA_4)
    f_mao = F("caveat", "Regular")
    c.setFont(f_mao, 18)
    c.drawString(x0, y, CARTAZ["assinatura_1"])
    w1 = largura(CARTAZ["assinatura_1"], f_mao, 18)

    c.setFillColor(PRETO)
    f_nome = F("baloo", "Bold")
    c.setFont(f_nome, 18.5)
    x_nome = x0 + w1 + 3.0 * mm
    c.drawString(x_nome, y - 0.4 * mm, CARTAZ["assinatura_2"])
    w2 = largura(CARTAZ["assinatura_2"], f_nome, 18.5)

    c.setFillColor(CINZA_4)
    f_lin = F("nunito", "Bold")
    c.setFont(f_lin, 10.0)
    c.drawString(x_nome + w2 + 2.8 * mm, y + 0.6 * mm,
                 "\u2014  " + CARTAZ["assinatura_3"])


    onibus_mini(c, x0 + max_w - 14 * mm, y - 1.6 * mm, 11 * mm, cor=cinza(0.45))



# --------------------------------------------------------------- barra topo
def _barra_topo(c):
    c.setFillColor(PRETO)
    c.rect(0, H - BARRA_H, W, BARRA_H, stroke=0, fill=1)

    for i in range(3):
        circulo(c, M + 1.4 * mm + i * 4.0 * mm, H - BARRA_H / 2, 0.8 * mm,
                preenchimento=cinza(0.70))

    txt = CARTAZ["faixa_topo"]
    f = F("nunito", "Bold")
    tam = tamanho_para_caber(txt, f, 175 * mm, 8.8)
    caps_espacado(c, txt, M + 15 * mm, H - BARRA_H / 2 - tam * 0.35, f, tam, 2.1,
                  BRANCO)

    x_dir = W - M
    estrela(c, x_dir - 4 * mm, H - BARRA_H / 2, 2.4 * mm, preenchimento=cinza(0.88))
    estrela(c, x_dir - 12.5 * mm, H - BARRA_H / 2 + 1.4 * mm, 1.6 * mm,
            preenchimento=cinza(0.62))
    estrela(c, x_dir - 19 * mm, H - BARRA_H / 2 - 1.3 * mm, 1.3 * mm,
            preenchimento=cinza(0.80))


# ------------------------------------------------------------------ rodape
def _rodape(c):
    tam = 6.9
    f = F("nunito", "Bold")
    txt = CARTAZ["faixa_rodape"]
    y = 4.6 * mm
    w = texto_tracking(txt, f, tam, 2.4)
    x_ini = (W - w) / 2.0
    caps_espacado(c, txt, x_ini, y, f, tam, 2.4, cinza(0.92))
    estrela(c, x_ini - 7 * mm, y + 2.0 * mm, 1.9 * mm, preenchimento=cinza(0.72))
    estrela(c, x_ini + w + 7 * mm, y + 2.0 * mm, 1.9 * mm, preenchimento=cinza(0.72))

    c.saveState()
    c.setStrokeColor(cinza(0.86))
    c.setLineWidth(2.4)
    c.setDash(7 * mm, 5 * mm)
    c.setLineCap(0)
    c.line(M + 2 * mm, y + 2.4 * mm, x_ini - 14 * mm, y + 2.4 * mm)
    c.line(x_ini + w + 14 * mm, y + 2.4 * mm, W - M - 2 * mm, y + 2.4 * mm)
    c.restoreState()
