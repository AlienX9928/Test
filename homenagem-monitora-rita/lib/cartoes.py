# -*- coding: utf-8 -*-
"""
Cartoes A4 retrato, 6 por folha (2 colunas x 3 linhas), com marcas de corte.

Regra de ouro: nada de texto cortado, sobreposto ou pequeno demais.
Cada cartao primeiro descobre o maior tamanho de fonte em que o bloco inteiro
cabe na area util; so entao desenha.
"""
import math

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm

from .estilo import (
    BRANCO, CINZA_1, CINZA_2, CINZA_3, CINZA_4, CINZA_5, PAPEL, PRETO, TINTA,
    F, largura, tamanho_para_caber, quebra_linhas, quebra_equilibrada,
    retangulo_arredondado, circulo, estrela, brilho, linha, onibus_mini,
    marcas_corte, cinza, tesoura_icone, confete, coracao, balao_fala,
    caps_espacado, texto_tracking,
)
from .conteudo import ALUNOS, RESERVA, RODAPE_CARTAO

PAGINA = A4
PW, PH = PAGINA

# grade: 2 colunas x 3 linhas, com margens generosas
MARGEM_X = 10 * mm
MARGEM_Y = 11 * mm
GAP_X = 6 * mm
GAP_Y = 6 * mm

COLS, ROWS = 2, 3
CARD_W = (PW - 2 * MARGEM_X - (COLS - 1) * GAP_X) / COLS
CARD_H = (PH - 2 * MARGEM_Y - (ROWS - 1) * GAP_Y) / ROWS
RAIO = 3.6 * mm

# area util interna
PAD = 5.2 * mm


def _posicao(indice, n_cartoes=6):
    """Canto inferior esquerdo do cartao na pagina (ordem de leitura).

    Em folhas com menos de 6 cartoes, o bloco fica centralizado na pagina
    para nao parecer que faltou algo.
    """
    col = indice % COLS
    lin = indice // COLS
    linhas = (n_cartoes + COLS - 1) // COLS
    sobra_v = (ROWS - linhas) * (CARD_H + GAP_Y)
    y0 = PH - MARGEM_Y - CARD_H - max(0.0, sobra_v / 2.0)
    x = MARGEM_X + col * (CARD_W + GAP_X)
    y = y0 - lin * (CARD_H + GAP_Y)
    return x, y


# --------------------------------------------------------------- tipografia
def _maior_fonte_que_cabe(nome, msg, max_w, max_h_nome, max_h_msg,
                          linhas_nome=2, linhas_msg=None):
    """
    Maior tamanho base em que nome (ate 2 linhas) e mensagem cabem na largura
    e na altura reservadas. Escala proporcional, entao basta achar a razao.
    """
    base_nome, base_msg = 15.5, 9.6
    ent_nome, ent_msg = 1.13, 1.38   # multiplicadores de entrelinha

    for escala in [1.0 - i * 0.02 for i in range(26)]:
        tn = base_nome * escala
        tm = base_msg * escala
        ln = quebra_linhas(nome, F("baloo", "Bold"), tn, max_w)
        if len(ln) > 2:
            continue
        if largura(max(ln, key=len), F("baloo", "Bold"), tn) > max_w:
            continue
        if len(ln) * tn * ent_nome > max_h_nome:
            continue
        lm = quebra_linhas(msg, F("nunito", "Regular"), tm, max_w)
        if linhas_msg and len(lm) > linhas_msg:
            continue
        if len(lm) * tm * ent_msg > max_h_msg:
            continue
        if largura(max(lm, key=len), F("nunito", "Regular"), tm) > max_w:
            continue
        return escala
    return 1.0 - 25 * 0.02


# ------------------------------------------------------------------- cartao
def desenhar_cartao(c, x, y, nome, mensagem, tipo="aluno", semente=0):
    """
    tipo: 'aluno' (com nome) ou 'reserva' (sem nome, mensagem generica).
    """
    # ---- papel / sombra
    c.saveState()
    c.setFillColor(cinza(0.86))
    c.setFillAlpha(0.55)
    c.roundRect(x + 0.7 * mm, y - 0.9 * mm, CARD_W, CARD_H, RAIO, stroke=0, fill=1)
    c.restoreState()
    retangulo_arredondado(c, x, y, CARD_W, CARD_H, RAIO, preenchimento=BRANCO)
    # linha-guia de corte (hairline tracejada exatamente na borda)
    c.saveState()
    c.setStrokeColor(cinza(0.74))
    c.setLineWidth(0.35)
    c.setDash([2.0, 2.4], 0)
    c.roundRect(x, y, CARD_W, CARD_H, RAIO, stroke=1, fill=0)
    c.restoreState()

    # ---- moldura interna fina
    inset = 2.1 * mm
    retangulo_arredondado(c, x + inset, y + inset, CARD_W - 2 * inset,
                          CARD_H - 2 * inset, RAIO * 0.55,
                          contorno=cinza(0.80), espessura=0.7)

    # ---- cabecalho preto
    cab_h = 9.2 * mm
    cab_y = y + CARD_H - cab_h
    c.saveState()
    p = c.beginPath()
    r = RAIO
    p.moveTo(x, cab_y)
    p.lineTo(x + CARD_W, cab_y)
    p.lineTo(x + CARD_W, cab_y + cab_h - r)
    p.curveTo(x + CARD_W, cab_y + cab_h - r * 0.42, x + CARD_W - r * 0.42,
              cab_y + cab_h, x + CARD_W - r, cab_y + cab_h)
    p.lineTo(x + r, cab_y + cab_h)
    p.curveTo(x + r * 0.42, cab_y + cab_h, x, cab_y + cab_h - r * 0.42,
              x, cab_y + cab_h - r)
    p.close()
    c.setFillColor(PRETO)
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()

    # texto do cabecalho
    txt = "FORMATURA DO 5\u00ba ANO  \u00b7  LINHA 7.2"
    fonte_cab = F("nunito", "Bold")
    tam_cab = tamanho_para_caber(txt, fonte_cab, CARD_W - 9 * mm, 7.2)
    w_txt_cab = largura(txt, fonte_cab, tam_cab)

    # pontinhos decorativos nas pontas da tarja (sem cruzar o texto)
    c.saveState()
    c.setFillColor(BRANCO)
    c.setFillAlpha(0.30)
    cx_ini = x + 5.0 * mm
    while cx_ini < x + CARD_W / 2 - w_txt_cab / 2 - 2.6 * mm:
        i = int((cx_ini - x) / mm) % 3
        c.circle(cx_ini, cab_y + cab_h * 0.5, 0.34 * mm if i else 0.46 * mm,
                 stroke=0, fill=1)
        cx_ini += 2.2 * mm
    cx_fim = x + CARD_W / 2 + w_txt_cab / 2 + 2.6 * mm
    while cx_fim < x + CARD_W - 5.0 * mm:
        i = int((cx_fim - x) / mm) % 3
        c.circle(cx_fim, cab_y + cab_h * 0.5, 0.34 * mm if i else 0.46 * mm,
                 stroke=0, fill=1)
        cx_fim += 2.2 * mm
    c.restoreState()
    c.setFillColor(BRANCO)
    c.setFont(fonte_cab, tam_cab)
    c.drawCentredString(x + CARD_W / 2, cab_y + cab_h / 2 - tam_cab * 0.36, txt)

    # ---- conteudo
    inner_x = x + PAD + 1.2 * mm
    inner_w = CARD_W - 2 * (PAD + 1.2 * mm)

    # zona do rodape
    rodape_h = 9.0 * mm
    rodape_y = y + 3.0 * mm

    topo = cab_y - 4.0 * mm
    base_conteudo = rodape_y + rodape_h + 1.5 * mm
    altura_disp = topo - base_conteudo

    topo_txt = topo    # referencia; o ornamento acompanha o bloco

    if tipo == "aluno":
        # ---------------- nome + mensagem formam um bloco, centralizado
        melhor = None
        for escala in [1.20 - i * 0.016 for i in range(44)]:
            tn = 16.8 * min(escala, 1.06)
            tm = 10.8 * escala
            ln = quebra_linhas(nome, F("baloo", "Bold"), tn, inner_w)
            lm = quebra_linhas(mensagem, F("nunito", "Regular"), tm, inner_w)
            if len(ln) > 2 or len(lm) > 8:
                continue
            alt_nome = len(ln) * tn * 1.16
            alt_msg = len(lm) * tm * 1.46
            total = alt_nome + 6.6 * mm + 4.4 * mm + 4.6 * mm + alt_msg
            if total <= altura_disp:
                melhor = (escala, tn, tm, ln, lm, alt_nome, alt_msg, total)
                break
        if melhor is None:
            escala = 0.52
            tn, tm = 16.8 * escala, 10.8 * escala
            ln = quebra_linhas(nome, F("baloo", "Bold"), tn, inner_w)[:2]
            lm = quebra_linhas(mensagem, F("nunito", "Regular"), tm, inner_w)[:8]
            alt_nome = len(ln) * tn * 1.16
            alt_msg = len(lm) * tm * 1.46
            total = alt_nome + 6.6 * mm + 4.4 * mm + 4.6 * mm + alt_msg
            melhor = (escala, tn, tm, ln, lm, alt_nome, alt_msg, total)
        escala, tn, tm, ln, lm, alt_nome, alt_msg, total = melhor

        y_cursor = base_conteudo + max(0.0, (altura_disp - total - 6.0 * mm) / 2.0) \
            + total

        _ornamento(c, x + CARD_W / 2, min(y_cursor + 5.0 * mm, topo - 1.0 * mm),
                   inner_w, semente)

        # kicker "PARA"
        f_kick = F("nunito", "Bold")
        tam_kick = max(6.4, min(8.4, tn * 0.52))
        caps_espacado(c, "PARA", x + (CARD_W - 30 * mm) / 2,
                      y_cursor - tam_kick, f_kick, tam_kick, 2.6, CINZA_4,
                      alinhamento="centro", largura_caixa=30 * mm)
        y_cursor -= 4.6 * mm

        c.setFillColor(PRETO)
        c.setFont(F("baloo", "Bold"), tn)
        y_nome = y_cursor - tn * 0.80
        for l in ln:
            c.drawCentredString(x + CARD_W / 2, y_nome, l)
            y_nome -= tn * 1.16

        # fio curto sob o nome
        y_fio = y_nome + tn * 1.16 - tn * 0.30 - 2.0 * mm
        linha(c, x + CARD_W / 2 - 7 * mm, y_fio, x + CARD_W / 2 - 2.2 * mm, y_fio,
              cor=cinza(0.58), espessura=1.0)
        linha(c, x + CARD_W / 2 + 2.2 * mm, y_fio, x + CARD_W / 2 + 7 * mm, y_fio,
              cor=cinza(0.58), espessura=1.0)
        estrela(c, x + CARD_W / 2, y_fio + 0.15 * mm, 1.25 * mm,
                preenchimento=cinza(0.52))

        yy = y_fio - 4.4 * mm - tm * 0.80
        c.setFillColor(cinza(0.24))
        c.setFont(F("nunito", "Regular"), tm)
        for l in lm:
            c.drawCentredString(x + CARD_W / 2, yy, l)
            yy -= tm * 1.46

    else:
        # ---------------- cartao de reserva: sem nome, mensagem maior
        melhor = None
        for escala in [1.16 - i * 0.02 for i in range(32)]:
            tm = 11.0 * escala
            lm = quebra_linhas(mensagem, F("nunito", "Regular"), tm, inner_w)
            if len(lm) > 9:
                continue
            alt_msg = len(lm) * tm * 1.52
            total = 9.0 * mm + 4.0 * mm + alt_msg
            if total <= altura_disp:
                melhor = (escala, tm, lm, alt_msg, total)
                break
        if melhor is None:
            tm = 10.9 * 0.52
            lm = quebra_linhas(mensagem, F("nunito", "Regular"), tm, inner_w)[:9]
            alt_msg = len(lm) * tm * 1.52
            total = 9.0 * mm + 4.0 * mm + alt_msg
            melhor = (0.52, tm, lm, alt_msg, total)
        escala, tm, lm, alt_msg, total = melhor

        y_cursor = base_conteudo + max(0.0, (altura_disp - total - 6.0 * mm) / 2.0) \
            + total

        _ornamento(c, x + CARD_W / 2, min(y_cursor + 5.0 * mm, topo - 1.0 * mm),
                   inner_w, semente)

        # etiqueta "PARA VOCE"
        f_etq = F("nunito", "Bold")
        txt_etq = "PARA VOC\u00ca"
        tam_etq = 10.0 * escala
        w_etq = texto_tracking(txt_etq, f_etq, tam_etq, 2.2)
        etq_y = y_cursor - 9.0 * mm
        caps_espacado(c, txt_etq, x + (CARD_W - w_etq) / 2, etq_y, f_etq,
                      tam_etq, 2.2, CINZA_4)
        linha(c, x + CARD_W / 2 - w_etq / 2 - 6 * mm, etq_y - 0.8 * mm,
              x + CARD_W / 2 - w_etq / 2 - 2.2 * mm, etq_y - 0.8 * mm,
              cor=cinza(0.68), espessura=0.8)
        linha(c, x + CARD_W / 2 + w_etq / 2 + 2.2 * mm, etq_y - 0.8 * mm,
              x + CARD_W / 2 + w_etq / 2 + 6 * mm, etq_y - 0.8 * mm,
              cor=cinza(0.68), espessura=0.8)

        yy = y_cursor - 9.0 * mm - 4.0 * mm - tm * 0.80
        c.setFillColor(cinza(0.24))
        c.setFont(F("nunito", "Regular"), tm)
        for l in lm:
            c.drawCentredString(x + CARD_W / 2, yy, l)
            yy -= tm * 1.52

    # ---- rodape do cartao
    _rodape_cartao(c, x, rodape_y, rodape_h)


def _ornamento(c, cx, y, w, semente=0):
    """Enfeite discreto: estrela central com fitas e pontinhos."""
    estrela(c, cx, y, 2.1 * mm, preenchimento=cinza(0.62))
    estrela(c, cx - 5.4 * mm, y - 0.5 * mm, 1.05 * mm, preenchimento=cinza(0.75))
    estrela(c, cx + 5.4 * mm, y - 0.5 * mm, 1.05 * mm, preenchimento=cinza(0.75))
    linha(c, cx - w * 0.30, y, cx - 7.4 * mm, y, cor=cinza(0.82), espessura=0.6)
    linha(c, cx + 7.4 * mm, y, cx + w * 0.30, y, cor=cinza(0.82), espessura=0.6)


def _rodape_cartao(c, x, y, h):
    """Faixa clara com assinatura da monitora."""
    retangulo_arredondado(c, x + 2.1 * mm, y, CARD_W - 4.2 * mm, h, 2.0 * mm,
                          preenchimento=cinza(0.945))
    linha(c, x + 2.1 * mm, y + h, x + CARD_W - 2.1 * mm, y + h,
          cor=cinza(0.84), espessura=0.6)

    # coracao + "Monitora Rita"
    nome = RODAPE_CARTAO[0]
    linha2 = RODAPE_CARTAO[1]
    c.setFillColor(PRETO)
    f1 = F("baloo", "SemiBold")
    t1 = 7.4
    coracao(c, x + 5.0 * mm, y + h * 0.55, 1.9 * mm, cor=cinza(0.30))
    c.setFont(f1, t1)
    c.drawString(x + 8.0 * mm, y + h / 2 - t1 * 0.36, nome)

    c.setFillColor(CINZA_4)
    f2 = F("nunito", "Bold")
    t2 = 6.4
    c.setFont(f2, t2)
    c.drawRightString(x + CARD_W - 5.0 * mm, y + h / 2 - t2 * 0.36, linha2)

    # onibuszinho central
    onibus_mini(c, x + CARD_W / 2 - 3.6 * mm, y + h * 0.28, 7.2 * mm,
                cor=cinza(0.72))


# -------------------------------------------------------------------- folha
def _marcas_folha(c):
    """Marcas de corte discretas nos cantos da folha."""
    marcas_corte(c, MARGEM_X - 3.2 * mm, MARGEM_Y - 3.2 * mm,
                 PW - 2 * (MARGEM_X - 3.2 * mm), PH - 2 * (MARGEM_Y - 3.2 * mm),
                 cor=cinza(0.66), tam=2.6 * mm, esp=0.55)


def desenhar_folha(c, cartoes, titulo_folha=None, rodape_pagina=None):
    """
    cartoes: lista de dicts {nome, mensagem, tipo}
    """
    c.setFillColor(PAPEL)
    c.rect(0, 0, PW, PH, stroke=0, fill=1)

    # textura discreta: trama de pontos muito leve no fundo
    c.saveState()
    c.setFillColor(cinza(0.88))
    c.setFillAlpha(0.35)
    passo = 5.0 * mm
    yy = MARGEM_Y * 0.5
    while yy < PH:
        xx = MARGEM_X * 0.4
        while xx < PW:
            c.circle(xx, yy, 0.22 * mm, stroke=0, fill=1)
            xx += passo
        yy += passo
    c.restoreState()

    _marcas_folha(c)

    for i, cartao in enumerate(cartoes):
        x, y = _posicao(i, len(cartoes))
        desenhar_cartao(c, x, y, cartao.get("nome", ""), cartao["mensagem"],
                        tipo=cartao.get("tipo", "aluno"), semente=i)

    if rodape_pagina:
        c.setFillColor(CINZA_4)
        c.setFont(F("nunito", "SemiBold"), 6.4)
        c.drawCentredString(PW / 2, 5.0 * mm, rodape_pagina)
