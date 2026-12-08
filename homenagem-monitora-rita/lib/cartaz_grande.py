# -*- coding: utf-8 -*-
"""
Cartaz GRANDE em 4 folhas A4: monta um poster de 554 x 380 mm (quase A2).

Cercadura de montagem:
  - cada folha A4 (paisagem) mostra um quarto do cartaz mais 8 mm de sangria
    nas bordas internas, para colar sem emenda;
  - as folhas 2, 3 e 4 tem linha de corte nos 8 mm excedentes;
  - as folhas 1, 2 e 3 tem uma guia tracejada clara exatamente onde a folha
    vizinha deve encostar -- a guia fica coberta depois de colada;
  - os vaos do desenho foram planejados para as emendas cairem em fundo liso
    (nenhum texto ou parte importante e cortado).
"""
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm

from .estilo import (
    BRANCO, CINZA_1, CINZA_2, CINZA_3, CINZA_4, CINZA_5, PAPEL, PRETO,
    F, largura, tamanho_para_caber, bloco_texto, caps_espacado, cinza, circulo,
    confete, coracao, estrela, linha, retangulo_arredondado, raios_sol, brilho,
    onibus, balao_fala, bandeirinhas, sombra_suave, texto_tracking,
    quebra_linhas, onibus_mini, capelo,
)
from .conteudo import CARTAZ

# --------------------------------------------------------------- dimensoes
FOLHA = landscape(A4)              # 297 x 210 mm
P_W, P_H = 554 * mm, 380 * mm      # cartaz montado (montagem final 55,4 x 38 cm)

MARGEM_FOLHA = 6 * mm              # margem de impressao (area segura)
SANGRIA = 8 * mm                   # sobreposicao para colar

# quarto do cartaz (area exclusiva de cada folha)
Q_W, Q_H = P_W / 2.0, P_H / 2.0

# linha de emenda (em coordenadas do cartaz)
EMENDA_X = Q_W                     # 277 mm
EMENDA_Y = Q_H                     # 190 mm

AREA_W = Q_W + SANGRIA             # 285 mm de largura por folha
AREA_H = Q_H + SANGRIA             # 198 mm de altura por folha

MOV = 34 * mm                      # altura da faixa preta do topo
ASF = 13 * mm                      # asfalto

X0 = 17 * mm                       # coluna de texto
COL_W = 245 * mm


# ================================================================== cartaz
def desenhar_cartaz(c):
    """Desenha o cartaz inteiro em coordenadas do cartaz (0..P_W, 0..P_H)."""
    # fundo
    c.setFillColor(PAPEL)
    c.rect(0, 0, P_W, P_H, stroke=0, fill=1)

    _fundo(c)
    _ilustracao(c)
    _coluna_texto(c)
    _barra_topo(c)
    _rodape(c)


def _fundo(c):
    # halo de raios atras do onibus (fica todo na metade direita)
    cx, cy = 411 * mm, 150 * mm
    circulo(c, cx, cy, 120 * mm, preenchimento=cinza(0.918))
    raios_sol(c, cx, cy, 116 * mm, 136 * mm, n=56, cor=cinza(0.888))
    circulo(c, cx, cy, 120 * mm, preenchimento=cinza(0.955))

    # meio-tom no canto superior direito
    c.saveState()
    import math
    for i in range(26):
        for j in range(14):
            x = P_W - 8 * mm - i * 5.4 * mm
            y = P_H - 30 * mm - j * 5.4 * mm
            if x < 430 * mm or y < 250 * mm:
                continue
            d = math.hypot(x - (P_W - 4 * mm), y - (P_H - 22 * mm))
            if d > 78 * mm:
                continue
            r = 0.62 * mm * (0.28 + 0.72 * d / (78 * mm))
            circulo(c, x, y, r, preenchimento=cinza(0.66), alpha=0.36)
    c.restoreState()

    # forma organica clara no canto inferior esquerdo
    c.saveState()
    p = c.beginPath()
    p.moveTo(0, 0)
    p.lineTo(0, 84 * mm)
    p.curveTo(38 * mm, 94 * mm, 74 * mm, 70 * mm, 100 * mm, 44 * mm)
    p.curveTo(118 * mm, 26 * mm, 126 * mm, 10 * mm, 128 * mm, 0)
    p.close()
    c.setFillColor(cinza(0.938))
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()

    # asfalto
    c.setFillColor(cinza(0.125))
    c.rect(0, 0, P_W, ASF, stroke=0, fill=1)


def _ilustracao(c):
    """
    Metade direita do cartaz, distribuida para as duas folhas nao ficarem
    desequilibradas:
      - folha 2 (em cima): varal, capelo grande flutuando, confete, estrelas;
      - folha 4 (embaixo): balao de fala + onibus + asfalto.
    """
    # ---------------------------------------------------------- onibus
    onibus(c, 283 * mm, 35 * mm, 263 * mm, texto_destino="5\u00ba ANO",
           texto_linha="LINHA 7.2", com_capelo=False, com_baloes=False)

    # ---------------------------------------------------------- varal
    bandeirinhas(c, 294 * mm, 330 * mm, 540 * mm, 314 * mm, 13 * mm, n=10,
                 cor_a=PRETO, cor_b=cinza(0.74))

    # ---------------------------------------------------------- capelo grande
    capelo(c, 372 * mm, 268 * mm, 62 * mm, cor=PRETO, cor_fita=cinza(0.55),
           giro=-9, halo=PAPEL, halo_w=3.2 * mm)
    brilho(c, 330 * mm, 284 * mm, 6.5 * mm, cor=cinza(0.55))
    brilho(c, 416 * mm, 276 * mm, 5.0 * mm, cor=cinza(0.66))
    brilho(c, 344 * mm, 234 * mm, 3.6 * mm, cor=cinza(0.72))

    # ---------------------------------------------------------- balao de fala
    bf_w, bf_h = 112 * mm, 31 * mm
    bf_x, bf_y = 392 * mm, 150 * mm
    sombra_suave(c, bf_x, bf_y, bf_w, bf_h, 8 * mm, desloc=1.8 * mm)
    txt = CARTAZ["balao"]
    tam = tamanho_para_caber(txt, F("baloo", "ExtraBold"), bf_w - 20 * mm, 32)
    balao_fala(c, bf_x, bf_y, bf_w, bf_h, (bf_x + bf_w * 0.33, bf_y - 15 * mm),
               raio=9 * mm, contorno=PRETO, espessura=2.6, rabo_larg=13 * mm)
    c.setFillColor(PRETO)
    c.setFont(F("baloo", "ExtraBold"), tam)
    c.drawCentredString(bf_x + bf_w / 2, bf_y + bf_h / 2 - tam * 0.35, txt)

    # ---------------------------------------------------------- confete
    confete(c, [
        # folha 2 (acima de 190 mm)
        (306 * mm, 300 * mm, "estrela", 5.0 * mm, PRETO, 12),
        (330 * mm, 316 * mm, "circulo", 4.4 * mm, cinza(0.36), 0),
        (452 * mm, 300 * mm, "estrela", 4.0 * mm, cinza(0.46), -8),
        (486 * mm, 322 * mm, "risco", 4.6 * mm, cinza(0.54), 30),
        (512 * mm, 288 * mm, "triangulo", 4.6 * mm, cinza(0.42), 22),
        (536 * mm, 258 * mm, "estrela", 3.8 * mm, cinza(0.34), -14),
        (306 * mm, 246 * mm, "brilho", 4.0 * mm, cinza(0.52), 0),
        (438 * mm, 250 * mm, "circulo", 3.6 * mm, cinza(0.40), 0),
        (540 * mm, 214 * mm, "estrela", 3.2 * mm, cinza(0.44), 6),
        (316 * mm, 208 * mm, "risco", 3.2 * mm, cinza(0.50), -20),
        # folha 4 (abaixo de 190 mm)
        (546 * mm, 172 * mm, "circulo", 3.4 * mm, cinza(0.40), 0),
        (298 * mm, 166 * mm, "estrela", 3.0 * mm, cinza(0.46), 8),
        (528 * mm, 96 * mm, "risco", 3.0 * mm, cinza(0.52), -26),
        (292 * mm, 66 * mm, "estrela", 3.2 * mm, cinza(0.42), 16),
        (544 * mm, 48 * mm, "estrela", 2.6 * mm, cinza(0.50), -10),
    ])


def _coluna_texto(c):
    """
    Pilha medida de cima para baixo. A emenda horizontal do cartaz cai num vao
    livre entre o titulo e o painel preto (nada e cortado).
    """
    topo = P_H - MOV - 13 * mm
    base_limite = 13 * mm

    f_tit = F("baloo", "ExtraBold")
    f_msg = F("nunito", "Regular")
    linhas = CARTAZ["titulo_linhas"]

    # altura reservada para a parte de baixo (painel, mensagem, selos, assinatura)
    H_CHAMADA = 6.0 * mm
    H_PAINEL = 46 * mm
    H_SELOS = 50 * mm
    H_ASSIN = 26 * mm
    H_VAO_EMENDA = 22 * mm          # vao livre em volta da emenda
    vao = 9.0 * mm

    tam_msg, ent_msg = 14.6, 7.0 * mm
    linhas_msg = quebra_linhas(CARTAZ["mensagem"], f_msg, tam_msg, COL_W)
    alt_msg = len(linhas_msg) * ent_msg

    # espaco disponivel para o titulo
    fixo = (H_CHAMADA + H_PAINEL + alt_msg + H_SELOS + H_ASSIN +
            H_VAO_EMENDA + 6 * vao)
    alt_tit = (topo - base_limite) - fixo
    tam = alt_tit / (len(linhas) * 0.99)
    tam_w = 100 * COL_W / max(largura(l, f_tit, 100) for l in linhas)
    tam = min(tam, tam_w, 150.0)
    ent = tam * 0.99

    # ---------------------------------------------------------- posicoes
    y = topo
    y_chamada = y - H_CHAMADA
    y -= H_CHAMADA + vao

    y_tit_base = y - tam * 0.76
    y -= ent * (len(linhas) - 1)
    y_tarja_base = y - tam * 1.14
    y -= tam * 1.14

    # vao da emenda: garante que o titulo termine acima e o painel comece abaixo
    y_painel_base = min(y - H_VAO_EMENDA, EMENDA_Y - 12 * mm) - H_PAINEL
    y_msg_base = y_painel_base - vao - alt_msg
    y_selos_base = y_msg_base - 11 * mm - H_SELOS
    y_ass_base = base_limite

    # ---------------------------------------------------------- desenho
    f_ch = F("nunito", "Bold")
    caps_espacado(c, CARTAZ["chamada"], X0, y_chamada, f_ch, 11.5, 3.6, CINZA_4)
    linha(c, X0, y_chamada - 2.4 * mm, X0 + 22 * mm, y_chamada - 2.4 * mm,
          cor=cinza(0.28), espessura=2.0)

    c.setFillColor(PRETO)
    c.setFont(f_tit, tam)
    yy = y_tit_base
    for l in linhas[:2]:
        c.drawString(X0, yy, l)
        yy -= ent

    ultima = linhas[2]
    w2 = largura(ultima, f_tit, tam)
    tarja_w = w2 + 16 * mm
    tarja_x = X0 - 7 * mm
    sombra_suave(c, tarja_x, y_tarja_base, tarja_w, tam * 1.14, 6 * mm,
                 desloc=3.2 * mm)
    retangulo_arredondado(c, tarja_x, y_tarja_base, tarja_w, tam * 1.14, 6 * mm,
                          preenchimento=PRETO)
    c.setFillColor(BRANCO)
    c.setFont(f_tit, tam)
    c.drawString(tarja_x + 8.5 * mm, y_tarja_base + tam * 1.14 / 2 - tam * 0.35,
                 ultima)

    estrela(c, tarja_x + tarja_w + 9 * mm, y_tarja_base + tam * 0.80, 3.6 * mm,
            preenchimento=cinza(0.28))
    estrela(c, tarja_x + tarja_w + 17 * mm, y_tarja_base + tam * 0.28, 2.3 * mm,
            preenchimento=cinza(0.50))

    _painel(c, X0 - 7 * mm, y_painel_base, COL_W + 14 * mm, H_PAINEL)

    bloco_texto(c, CARTAZ["mensagem"], X0, y_painel_base - 7.0 * mm, COL_W,
                f_msg, tam_msg, ent_msg, cor=cinza(0.26), alinhamento="esq")

    _selos(c, X0, y_selos_base, COL_W, H_SELOS)
    _assinatura(c, X0, y_ass_base, COL_W)


def _painel(c, x, y, w, h):
    retangulo_arredondado(c, x, y, w, h, 6 * mm, preenchimento=cinza(0.10))
    retangulo_arredondado(c, x + 3.0 * mm, y + 3.0 * mm, w - 6.0 * mm,
                          h - 6.0 * mm, 3.6 * mm, contorno=cinza(0.40),
                          espessura=1.1)

    txt_peq = CARTAZ["painel_pequeno"]
    txt_gra = CARTAZ["painel_grande"]
    f_peq = F("nunito", "Bold")
    f_gra = F("baloo", "ExtraBold")

    tam_p = 13.0
    while texto_tracking(txt_peq, f_peq, tam_p, 3.4) > w - 26 * mm and tam_p > 7:
        tam_p -= 0.2
    tam_g = min(58.0, tamanho_para_caber(txt_gra, f_gra, w - 24 * mm, 58.0))

    total = tam_p + 5.0 * mm + tam_g
    y_base = y + (h + total) / 2.0 - tam_p * 0.15

    caps_espacado(c, txt_peq, x, y_base - tam_p, f_peq, tam_p, 3.4, cinza(0.74),
                  alinhamento="centro", largura_caixa=w)
    c.setFillColor(BRANCO)
    c.setFont(f_gra, tam_g)
    c.drawCentredString(x + w / 2, y_base - tam_p - 5.0 * mm - tam_g * 0.92,
                        txt_gra)

    for ex, ey in ((x + 9 * mm, y + h - 9 * mm), (x + w - 9 * mm, y + h - 9 * mm)):
        estrela(c, ex, ey, 2.2 * mm, preenchimento=cinza(0.52))


def _selos(c, x0, y, max_w, h):
    itens = [("APRENDIZADOS", "livro", "li\u00e7\u00f5es que ficam"),
             ("AMIZADES", "coracao", "parceria de verdade"),
             ("NOVAS AVENTURAS", "estrela", "o 6\u00ba ano chegando")]
    col_w = max_w / len(itens)
    r = 19.0 * mm
    cy = y + h - r
    y_rot = y + h - 2 * r - 6.4 * mm
    y_leg = y_rot - 6.8 * mm

    for i, (rotulo, icone, legenda) in enumerate(itens):
        cx = x0 + col_w * (i + 0.5)
        circulo(c, cx, cy, r, contorno=cinza(0.72), espessura=1.5)
        circulo(c, cx, cy, r * 0.86, contorno=cinza(0.87), espessura=0.8)
        if icone == "livro":
            _icone_livro(c, cx, cy, r * 0.52)
        elif icone == "coracao":
            coracao(c, cx, cy - 0.6 * mm, r * 0.30, cor=cinza(0.24))
        else:
            estrela(c, cx, cy + 0.6 * mm, r * 0.44, preenchimento=cinza(0.24))

        f = F("nunito", "Bold")
        tam = tamanho_para_caber(rotulo, f, col_w - 2 * mm, 9.0)
        caps_espacado(c, rotulo, cx - (col_w - 2 * mm) / 2, y_rot, f, tam, 1.9,
                      CINZA_4, alinhamento="centro", largura_caixa=col_w - 2 * mm)
        c.setFillColor(cinza(0.50))
        c.setFont(F("nunito", "Regular"), 11.6)
        c.drawCentredString(cx, y_leg, legenda)


def _icone_livro(c, cx, cy, s):
    c.saveState()
    c.setFillColor(cinza(0.24))
    for lado in (-1, 1):
        p = c.beginPath()
        p.moveTo(cx, cy - s * 0.30)
        p.lineTo(cx + lado * s * 0.92, cy - s * 0.52)
        p.lineTo(cx + lado * s * 0.92, cy + s * 0.40)
        p.lineTo(cx, cy + s * 0.56)
        p.close()
        c.drawPath(p, stroke=0, fill=1)
    c.setStrokeColor(PAPEL)
    c.setLineWidth(max(1.2, s * 0.07))
    c.setLineCap(1)
    for lado in (-1, 1):
        for fy in (0.14, -0.06, -0.26):
            c.line(cx + lado * s * 0.16, cy - fy * s - s * 0.04,
                   cx + lado * s * 0.80, cy - fy * s - s * 0.13)
    c.setLineWidth(max(1.8, s * 0.13))
    c.line(cx, cy - s * 0.30, cx, cy + s * 0.56)
    c.restoreState()


def _assinatura(c, x0, y_base, max_w):
    y = y_base + 7.0 * mm
    linha(c, x0, y_base + 17.5 * mm, x0 + 96 * mm, y_base + 17.5 * mm,
          cor=cinza(0.58), espessura=1.2, tracejado=[3.4, 2.8])
    estrela(c, x0 + 100 * mm, y_base + 17.5 * mm, 2.2 * mm,
            preenchimento=cinza(0.60))

    c.setFillColor(CINZA_4)
    f_mao = F("caveat", "Regular")
    c.setFont(f_mao, 27)
    c.drawString(x0, y + 5.4 * mm, CARTAZ["assinatura_1"])
    w1 = largura(CARTAZ["assinatura_1"], f_mao, 27)

    c.setFillColor(PRETO)
    f_nome = F("baloo", "Bold")
    c.setFont(f_nome, 27)
    x_nome = x0 + w1 + 6.0 * mm
    c.drawString(x_nome, y, CARTAZ["assinatura_2"])
    w2 = largura(CARTAZ["assinatura_2"], f_nome, 27)

    c.setFillColor(CINZA_4)
    f_lin = F("nunito", "Bold")
    c.setFont(f_lin, 14.5)
    c.drawString(x_nome + w2 + 4.4 * mm, y + 2.2 * mm,
                 "\u2014  " + CARTAZ["assinatura_3"])

    onibus_mini(c, x0 + max_w - 18 * mm, y - 1.0 * mm, 15 * mm, cor=cinza(0.44))


def _barra_topo(c):
    c.setFillColor(PRETO)
    c.rect(0, P_H - MOV, P_W, MOV, stroke=0, fill=1)

    for i in range(4):
        circulo(c, 20 * mm + i * 5.6 * mm, P_H - MOV / 2, 1.15 * mm,
                preenchimento=cinza(0.70))

    txt = CARTAZ["faixa_topo"]
    f = F("nunito", "Bold")
    tam = 12.0
    while texto_tracking(txt, f, tam, 2.9) > 330 * mm and tam > 7:
        tam -= 0.2
    caps_espacado(c, txt, 44 * mm, P_H - MOV / 2 - tam * 0.35, f, tam, 2.9,
                  BRANCO)

    estrela(c, P_W - 21 * mm, P_H - MOV / 2, 3.4 * mm, preenchimento=cinza(0.90))
    estrela(c, P_W - 33 * mm, P_H - MOV / 2 + 2.0 * mm, 2.2 * mm,
            preenchimento=cinza(0.62))
    estrela(c, P_W - 43 * mm, P_H - MOV / 2 - 1.8 * mm, 1.8 * mm,
            preenchimento=cinza(0.80))


def _rodape(c):
    tam = 9.2
    f = F("nunito", "Bold")
    txt = CARTAZ["faixa_rodape"]
    y = 4.4 * mm
    w = texto_tracking(txt, f, tam, 3.0)
    x_ini = (P_W - w) / 2.0
    caps_espacado(c, txt, x_ini, y, f, tam, 3.0, cinza(0.93))
    estrela(c, x_ini - 9 * mm, y + 2.4 * mm, 2.5 * mm, preenchimento=cinza(0.74))
    estrela(c, x_ini + w + 9 * mm, y + 2.4 * mm, 2.5 * mm,
            preenchimento=cinza(0.74))

    c.saveState()
    c.setStrokeColor(cinza(0.88))
    c.setLineWidth(3.0)
    c.setDash(9 * mm, 6 * mm)
    c.setLineCap(0)
    c.line(19 * mm, y + 2.8 * mm, x_ini - 18 * mm, y + 2.8 * mm)
    c.line(x_ini + w + 18 * mm, y + 2.8 * mm, P_W - 19 * mm, y + 2.8 * mm)
    c.restoreState()


# ================================================================ folhas A4
# (coluna, linha de baixo para cima) e origem mostrada em cada folha
_FOLHAS = [
    # n, nome, x0, y0
    (1, "SUPERIOR ESQUERDA", 0.0, EMENDA_Y - SANGRIA),          # mostra y 182..380
    (2, "SUPERIOR DIREITA", EMENDA_X - SANGRIA, EMENDA_Y - SANGRIA),
    (3, "INFERIOR ESQUERDA", 0.0, 0.0),
    (4, "INFERIOR DIREITA", EMENDA_X - SANGRIA, 0.0),
]

_CORTES = {
    1: (False, False),     # (corte vertical em EMENDA_X, corte horizontal em EMENDA_Y)
    2: (True, False),
    3: (False, True),
    4: (True, True),
}

_GUIAS = {
    1: (True, True),       # guia da folha vizinha (fica coberta depois de colar)
    2: (False, True),
    3: (True, False),
    4: (False, False),
}


def desenhar_folha(c, numero):
    """Desenha a folha A4 de numero 1..4 (paisagem)."""
    n, nome, ox, oy = [f for f in _FOLHAS if f[0] == numero][0]

    c.setPageSize(FOLHA)
    c.setFillColor(BRANCO)
    c.rect(0, 0, FOLHA[0], FOLHA[1], stroke=0, fill=1)

    # ---- recorte da area util (seguranca de impressao)
    c.saveState()
    p = c.beginPath()
    p.rect(MARGEM_FOLHA, MARGEM_FOLHA, AREA_W, AREA_H)
    c.clipPath(p, stroke=0, fill=0)

    # ---- cartaz inteiro, deslocado para mostrar so este quarto
    c.saveState()
    c.translate(MARGEM_FOLHA - ox, MARGEM_FOLHA - oy)
    desenhar_cartaz(c)
    c.restoreState()
    c.restoreState()

    # ---- guias de encaixe (tracejado bem claro, some apos colar)
    gx, gy = _GUIAS[numero]
    c.saveState()
    c.setStrokeColor(cinza(0.55))
    c.setLineWidth(0.5)
    c.setDash([3.0, 3.0], 0)
    if gx:
        px = MARGEM_FOLHA + (EMENDA_X - ox) + 1.5 * mm
        c.line(px, MARGEM_FOLHA, px, MARGEM_FOLHA + AREA_H)
    if gy:
        py = MARGEM_FOLHA + (EMENDA_Y - oy) - 1.5 * mm
        c.line(MARGEM_FOLHA, py, MARGEM_FOLHA + AREA_W, py)
    c.restoreState()

    # ---- linha de corte nas sobras de sangria
    cx_, cy_ = _CORTES[numero]
    c.saveState()
    c.setStrokeColor(cinza(0.35))
    c.setLineWidth(0.8)
    c.setDash([5.0, 3.0], 0)
    if cx_:
        px = MARGEM_FOLHA + (EMENDA_X - ox)
        c.line(px, MARGEM_FOLHA, px, MARGEM_FOLHA + AREA_H)
    if cy_:
        py = MARGEM_FOLHA + (EMENDA_Y - oy)
        c.line(MARGEM_FOLHA, py, MARGEM_FOLHA + AREA_W, py)
    c.restoreState()

    _etiqueta_folha(c, n, nome, cx_, cy_)


def _etiqueta_folha(c, n, nome, tem_corte_v, tem_corte_h):
    """Legenda discreta na margem branca (nao aparece no cartaz montado)."""
    f = F("nunito", "Bold")
    f2 = F("nunito", "Regular")
    y = 2.4 * mm

    txt = "FOLHA %d DE 4  \u00b7  %s" % (n, nome)
    c.setFillColor(CINZA_4)
    c.setFont(f, 6.6)
    c.drawString(MARGEM_FOLHA, y, txt)

    dicas = []
    if tem_corte_v or tem_corte_h:
        dicas.append("corte na linha tracejada escura")
    else:
        dicas.append("nao cortar")
    dicas.append("guia clara = borda da folha vizinha")
    c.setFillColor(cinza(0.62))
    c.setFont(f2, 6.0)
    c.drawRightString(MARGEM_FOLHA + AREA_W, y, "   \u00b7   ".join(dicas))


