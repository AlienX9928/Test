# -*- coding: utf-8 -*-
"""
Sistema visual da homenagem: tipografia, paleta em preto/cinza,
ilustracoes vetoriais (onibus, bandeirinhas, estrelas, confete...).
Tudo desenhado em vetor, sem imagens rasterizadas.
"""
import os
import math

from reportlab.lib.units import mm
from reportlab.lib.colors import Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(BASE, "fontes")

# ---------------------------------------------------------------- tipografia
FAMILIAS = {
    "baloo": [
        ("Regular", "Baloo2-Regular.ttf"),
        ("SemiBold", "Baloo2-SemiBold.ttf"),
        ("Bold", "Baloo2-Bold.ttf"),
        ("ExtraBold", "Baloo2-ExtraBold.ttf"),
    ],
    "nunito": [
        ("Regular", "Nunito-Regular.ttf"),
        ("SemiBold", "Nunito-SemiBold.ttf"),
        ("Bold", "Nunito-Bold.ttf"),
        ("ExtraBold", "Nunito-ExtraBold.ttf"),
    ],
    "caveat": [
        ("Regular", "Caveat-Regular.ttf"),
        ("SemiBold", "Caveat-SemiBold.ttf"),
    ],
}

REGISTRADAS = False


def registrar_fontes():
    global REGISTRADAS
    if REGISTRADAS:
        return
    for familia, variantes in FAMILIAS.items():
        for estilo, arquivo in variantes:
            pdfmetrics.registerFont(
                TTFont("%s-%s" % (familia, estilo), os.path.join(FONT_DIR, arquivo))
            )
    REGISTRADAS = True
    return


def F(familia, estilo):
    return "%s-%s" % (familia, estilo)


# --------------------------------------------------------------------- cores
# Somente tons neutros (R = G = B): preto, branco e cinzas.
TINTA = Color(0.075, 0.075, 0.075)        # quase preto, para textos
PRETO = Color(0.055, 0.055, 0.055)
BRANCO = Color(1, 1, 1)
PAPEL = Color(0.962, 0.960, 0.951)        # off-white do fundo
CINZA_1 = Color(0.90, 0.90, 0.895)
CINZA_2 = Color(0.79, 0.79, 0.785)
CINZA_3 = Color(0.62, 0.62, 0.615)
CINZA_4 = Color(0.45, 0.45, 0.445)
CINZA_5 = Color(0.28, 0.28, 0.278)


def cinza(v):
    return Color(v, v, v)


# ------------------------------------------------------------- texto / medida
def largura(txt, fonte, tamanho):
    return pdfmetrics.stringWidth(txt, fonte, tamanho)


def tamanho_para_caber(txt, fonte, max_larg, tamanho_inicial, minimo=4.0):
    """Maior tamanho de fonte (ate tamanho_inicial) que faz o texto caber."""
    w = largura(txt, fonte, tamanho_inicial)
    if w <= max_larg or w <= 0:
        return tamanho_inicial
    return max(minimo, tamanho_inicial * max_larg / w)


def quebra_linhas(txt, fonte, tamanho, max_larg):
    """Quebra de linha gulosa; respeita palavras que nao devem ser partidas."""
    palavras = txt.split(" ")
    linhas, atual = [], ""
    for p in palavras:
        teste = p if not atual else atual + " " + p
        if largura(teste, fonte, tamanho) <= max_larg or not atual:
            atual = teste
        else:
            linhas.append(atual)
            atual = p
    if atual:
        linhas.append(atual)
    return linhas


def quebra_equilibrada(txt, fonte, tamanho, max_larg):
    """Tenta dividir em N linhas com larguras parecidas (bom para titulos)."""
    n = max(1, len(quebra_linhas(txt, fonte, tamanho, max_larg)))
    palavras = txt.split(" ")
    melhor, melhor_score = None, None
    for i in range(1, len(palavras)):
        a, b = " ".join(palavras[:i]), " ".join(palavras[i:])
        wa, wb = largura(a, fonte, tamanho), largura(b, fonte, tamanho)
        if wa > max_larg or wb > max_larg:
            continue
        score = abs(wa - wb)
        if melhor_score is None or score < melhor_score:
            melhor, melhor_score = [a, b], score
    if melhor:
        return melhor
    return quebra_linhas(txt, fonte, tamanho, max_larg)


def bloco_texto(c, txt, x, y_topo, max_larg, fonte, tamanho, entrelinha,
                cor=TINTA, alinhamento="esq", tracking=0.0):
    """Desenha um paragrafo ja quebrado. Devolve o y final (base da ultima linha)."""
    linhas = quebra_linhas(txt, fonte, tamanho, max_larg)
    c.setFont(fonte, tamanho)
    c.setFillColor(cor)
    y = y_topo - tamanho * 0.82
    for ln in linhas:
        if alinhamento == "centro":
            x_real = x + (max_larg - (largura(ln, fonte, tamanho)
                                      + tracking * max(0, len(ln) - 1))) / 2.0
        elif alinhamento == "dir":
            x_real = x + max_larg - (largura(ln, fonte, tamanho)
                                     + tracking * max(0, len(ln) - 1))
        else:
            x_real = x
        if tracking:
            _texto_tracking(c, ln, x_real, y, fonte, tamanho, tracking)
        else:
            c.drawString(x_real, y, ln)
        y -= entrelinha
    return y + entrelinha


def _texto_tracking(c, txt, x, y, fonte, tamanho, tracking):
    c.setFont(fonte, tamanho)
    cx = x
    for ch in txt:
        c.drawString(cx, y, ch)
        cx += largura(ch, fonte, tamanho) + tracking


def texto_tracking(txt, fonte, tamanho, tracking):
    return largura(txt, fonte, tamanho) + tracking * max(0, len(txt) - 1)


def caps_espacado(c, txt, x, y, fonte, tamanho, tracking, cor, alinhamento="esq",
                  largura_caixa=None):
    """Texto em caixa alta com espacamento entre letras."""
    txt = txt.upper()
    total = texto_tracking(txt, fonte, tamanho, tracking)
    if alinhamento == "centro" and largura_caixa is not None:
        x = x + (largura_caixa - total) / 2.0
    elif alinhamento == "dir" and largura_caixa is not None:
        x = x + largura_caixa - total
    c.setFillColor(cor)
    _texto_tracking(c, txt, x, y, fonte, tamanho, tracking)
    return total


# ------------------------------------------------------------------- formas
def retangulo_arredondado(c, x, y, w, h, r, preenchimento=None, contorno=None,
                          espessura=1.0, tracejado=None, alpha=None):
    c.saveState()
    if alpha is not None:
        c.setFillAlpha(alpha)
        c.setStrokeAlpha(alpha)
    if tracejado:
        c.setDash(tracejado, 0)
    if preenchimento is not None:
        c.setFillColor(preenchimento)
    if contorno is not None:
        c.setStrokeColor(contorno)
        c.setLineWidth(espessura)
    c.roundRect(x, y, w, h, r,
                stroke=1 if contorno is not None else 0,
                fill=1 if preenchimento is not None else 0)
    c.restoreState()


def sombra_suave(c, x, y, w, h, r, desloc=1.6 * mm, alpha=0.10, camadas=5):
    """Sombra difusa em cinza (apenas tons neutros)."""
    for i in range(camadas, 0, -1):
        f = i / float(camadas)
        c.saveState()
        c.setFillColor(cinza(0.35))
        c.setFillAlpha(alpha * (0.40 / camadas) * (1.25 - f * 0.5))
        c.roundRect(x - desloc * f * 0.35, y - desloc * f, w + 2 * desloc * 0.35 * f,
                    h + 2 * desloc * 0.35 * f, r + desloc * 0.2, stroke=0, fill=1)
        c.restoreState()


def circulo(c, cx, cy, raio, preenchimento=None, contorno=None, espessura=1.0,
            alpha=None):
    c.saveState()
    if alpha is not None:
        c.setFillAlpha(alpha)
        c.setStrokeAlpha(alpha)
    if preenchimento is not None:
        c.setFillColor(preenchimento)
    if contorno is not None:
        c.setStrokeColor(contorno)
        c.setLineWidth(espessura)
    c.circle(cx, cy, raio, stroke=1 if contorno is not None else 0,
             fill=1 if preenchimento is not None else 0)
    c.restoreState()


def linha(c, x1, y1, x2, y2, cor=TINTA, espessura=1.0, tracejado=None,
          ponta=None, alpha=None):
    c.saveState()
    c.setStrokeColor(cor)
    c.setLineWidth(espessura)
    if alpha is not None:
        c.setStrokeAlpha(alpha)
    if tracejado:
        c.setDash(tracejado, 0)
    if ponta:
        c.setLineCap(ponta)
    c.line(x1, y1, x2, y2)
    c.restoreState()


# -------------------------------------------------------------- ilustracoes
def estrela(c, cx, cy, r, pontas=5, preenchimento=PRETO, contorno=None,
            espessura=0.8, giro=-90, raio_interno=0.44):
    pts = []
    for i in range(pontas * 2):
        ang = math.radians(giro + i * 180.0 / pontas)
        rr = r if i % 2 == 0 else r * raio_interno
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    p = c.beginPath()
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        p.lineTo(*pt)
    p.close()
    c.saveState()
    if preenchimento is not None:
        c.setFillColor(preenchimento)
    if contorno is not None:
        c.setStrokeColor(contorno)
        c.setLineWidth(espessura)
    c.drawPath(p, stroke=1 if contorno is not None else 0,
               fill=1 if preenchimento is not None else 0)
    c.restoreState()


def brilho(c, cx, cy, r, cor=PRETO, alpha=None, espessura=None):
    """Pequeno 'sparkle' de quatro pontas."""
    c.saveState()
    if alpha is not None:
        c.setFillAlpha(alpha)
        c.setStrokeAlpha(alpha)
    c.setFillColor(cor)
    p = c.beginPath()
    p.moveTo(cx, cy + r)
    p.curveTo(cx + r * 0.12, cy + r * 0.28, cx + r * 0.28, cy + r * 0.12, cx + r, cy)
    p.curveTo(cx + r * 0.28, cy - r * 0.12, cx + r * 0.12, cy - r * 0.28, cx, cy - r)
    p.curveTo(cx - r * 0.12, cy - r * 0.28, cx - r * 0.28, cy - r * 0.12, cx - r, cy)
    p.curveTo(cx - r * 0.28, cy + r * 0.12, cx - r * 0.12, cy + r * 0.28, cx, cy + r)
    p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()


def raios_sol(c, cx, cy, r_int, r_ext, n=28, cor=CINZA_1, alpha=1.0):
    """Raios irradiando de um centro (fundo atras do onibus)."""
    c.saveState()
    c.setFillColor(cor)
    c.setFillAlpha(alpha)
    passo = 360.0 / n
    for i in range(n):
        a1 = math.radians(i * passo)
        a2 = math.radians(i * passo + passo * 0.5)
        p = c.beginPath()
        p.moveTo(cx + r_int * math.cos(a1), cy + r_int * math.sin(a1))
        p.lineTo(cx + r_ext * math.cos(a1), cy + r_ext * math.sin(a1))
        p.lineTo(cx + r_ext * math.cos(a2), cy + r_ext * math.sin(a2))
        p.lineTo(cx + r_int * math.cos(a2), cy + r_int * math.sin(a2))
        p.close()
        c.drawPath(p, stroke=0, fill=1)
    c.restoreState()


def bandeirinhas(c, x1, y1, x2, y2, altura, n, cor_a=PRETO, cor_b=CINZA_2,
                 espessura_cordao=1.3, alternar=True):
    """Varal de bandeirinhas em curva suave entre dois pontos."""
    c.saveState()
    c.setStrokeColor(cinza(0.35))
    c.setLineWidth(espessura_cordao)
    p = c.beginPath()
    p.moveTo(x1, y1)
    cx1 = x1 + (x2 - x1) * 0.33
    cx2 = x1 + (x2 - x1) * 0.67
    c.setLineCap(1)
    p.curveTo(cx1, y1 - altura * 1.15, cx2, y2 - altura * 1.15, x2, y2)
    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()

    for i in range(n):
        t = (i + 0.5) / n
        # ponto sobre a curva de Bezier cubica
        px = ((1 - t) ** 3 * x1 + 3 * (1 - t) ** 2 * t * cx1 +
              3 * (1 - t) * t ** 2 * cx2 + t ** 3 * x2)
        py = ((1 - t) ** 3 * y1 + 3 * (1 - t) ** 2 * t * (y1 - altura * 1.15) +
              3 * (1 - t) * t ** 2 * (y2 - altura * 1.15) + t ** 3 * y2)
        h = altura * (0.92 + 0.10 * math.sin(i * 1.7))
        w = h * 0.82
        cor = cor_a if (i % 2 == 1 or not alternar) else cor_b
        # ponta do triangulo com leve inclinacao
        c.saveState()
        c.translate(px, py)
        c.rotate(math.degrees(math.atan2(
            ((1 - t) ** 2 * 0 + t * 0), 1)) if False else 0)
        p2 = c.beginPath()
        p2.moveTo(-w / 2, 0)
        p2.lineTo(w / 2, 0)
        p2.lineTo(0, -h)
        p2.close()
        c.setFillColor(cor)
        c.setStrokeColor(cor)
        c.drawPath(p2, stroke=0, fill=1)
        c.restoreState()


def confete(c, itens):
    """Lista de tuplas (x, y, tipo, tamanho, cor, giro)."""
    for x, y, tipo, s, cor, giro in itens:
        c.saveState()
        c.translate(x, y)
        c.rotate(giro)
        if tipo == "estrela":
            estrela(c, 0, 0, s, preenchimento=cor)
        elif tipo == "brilho":
            brilho(c, 0, 0, s, cor=cor)
        elif tipo == "circulo":
            circulo(c, 0, 0, s * 0.42, preenchimento=cor)
        elif tipo == "risco":
            retangulo_arredondado(c, -s * 0.16, -s, s * 0.32, s * 2, s * 0.16,
                                  preenchimento=cor)
        elif tipo == "triangulo":
            p = c.beginPath()
            p.moveTo(-s * 0.8, -s * 0.6)
            p.lineTo(s * 0.8, -s * 0.6)
            p.lineTo(0, s * 0.9)
            p.close()
            c.setFillColor(cor)
            c.drawPath(p, stroke=0, fill=1)
        elif tipo == "anel":
            circulo(c, 0, 0, s * 0.8, contorno=cor, espessura=s * 0.28)
        c.restoreState()


def capelo(c, cx, cy, w, cor=PRETO, cor_fita=None, giro=0, halo=None,
           halo_w=None):
    """Capelo de formatura centrado em cx, cy (cy = centro da aba).

    halo: cor de contorno grosso (ex.: PAPEL) para descolar do fundo.
    """
    if cor_fita is None:
        cor_fita = cor
    c.saveState()
    c.translate(cx, cy)
    c.rotate(giro)
    h = w * 0.55
    hw = halo_w if halo_w else w * 0.075

    def _pinta(path, cor_fill):
        if halo is not None:
            c.saveState()
            c.setStrokeColor(halo)
            c.setLineWidth(hw)
            c.setLineJoin(1)
            c.setLineCap(1)
            c.drawPath(path, stroke=1, fill=0)
            c.restoreState()
        c.setFillColor(cor_fill)
        c.drawPath(path, stroke=0, fill=1)

    # ---- copa
    p = c.beginPath()
    p.moveTo(-w * 0.235, h * 0.02)
    p.lineTo(-w * 0.235, -h * 0.44)
    p.curveTo(-w * 0.235, -h * 0.70, w * 0.235, -h * 0.70, w * 0.235, -h * 0.44)
    p.lineTo(w * 0.235, h * 0.02)
    p.close()
    _pinta(p, cor)

    # sombra interna suave
    if cor == PRETO:
        c.saveState()
        c.setFillColor(cinza(0.24))
        p2 = c.beginPath()
        p2.moveTo(-w * 0.235, h * 0.02)
        p2.lineTo(-w * 0.235, -h * 0.44)
        p2.curveTo(-w * 0.235, -h * 0.70, -w * 0.03, -h * 0.70, -w * 0.03, -h * 0.44)
        p2.lineTo(-w * 0.03, h * 0.02)
        p2.close()
        c.drawPath(p2, stroke=0, fill=1)
        c.restoreState()

    # ---- aba (losango)
    def _aba_path(escala):
        p = c.beginPath()
        p.moveTo(0, h * 0.27 * escala)
        p.lineTo(w * 0.50 * escala, -h * 0.02 * escala)
        p.lineTo(0, -h * 0.31 * escala)
        p.lineTo(-w * 0.50 * escala, -h * 0.02 * escala)
        p.close()
        return p

    _pinta(_aba_path(1.0), cor)

    # ---- botao central
    circulo(c, 0, -h * 0.02, w * 0.036, preenchimento=cor_fita)

    # ---- tassel
    c.setStrokeColor(cor_fita)
    c.setLineWidth(max(0.9, w * 0.023))
    c.setLineCap(1)
    c.setLineJoin(1)
    p = c.beginPath()
    p.moveTo(w * 0.030, -h * 0.04)
    p.curveTo(w * 0.17, h * 0.05, w * 0.305, -h * 0.09, w * 0.310, -h * 0.33)
    c.drawPath(p, stroke=1, fill=0)
    p = c.beginPath()
    p.moveTo(w * 0.286, -h * 0.31)
    p.lineTo(w * 0.328, -h * 0.31)
    p.lineTo(w * 0.340, -h * 0.52)
    p.lineTo(w * 0.272, -h * 0.52)
    p.close()
    c.setFillColor(cor_fita)
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()


def balao(c, cx, cy, r, cor, corda_ate, corda_cor=None, contorno=None):
    """Balao redondo com cordinha curva."""
    if corda_cor is None:
        corda_cor = cinza(0.42)
    # cordinha primeiro (fica atras)
    c.saveState()
    c.setStrokeColor(corda_cor)
    c.setLineWidth(max(0.7, r * 0.045))
    c.setLineCap(1)
    p = c.beginPath()
    p.moveTo(cx, cy - r * 1.02)
    p.curveTo(cx - r * 0.45, cy - r * 1.9, corda_ate[0] - r * 0.35,
              corda_ate[1] + r * 0.9, corda_ate[0], corda_ate[1])
    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()

    c.saveState()
    if contorno is not None:
        # borda clara para separar do fundo
        c.setFillColor(contorno)
        c.circle(cx, cy, r * 1.045, stroke=0, fill=1)
    c.setFillColor(cor)
    c.circle(cx, cy, r, stroke=0, fill=1)
    # nó
    p = c.beginPath()
    p.moveTo(cx - r * 0.10, cy - r * 0.96)
    p.lineTo(cx + r * 0.10, cy - r * 0.96)
    p.lineTo(cx, cy - r * 1.10)
    p.close()
    c.setFillColor(cor)
    c.drawPath(p, stroke=0, fill=1)
    # brilho
    c.setFillColor(BRANCO)
    c.setFillAlpha(0.62)
    p = c.beginPath()
    p.moveTo(cx - r * 0.62, cy + r * 0.10)
    p.curveTo(cx - r * 0.66, cy + r * 0.58, cx - r * 0.34, cy + r * 0.80,
              cx - r * 0.10, cy + r * 0.80)
    p.curveTo(cx - r * 0.38, cy + r * 0.62, cx - r * 0.48, cy + r * 0.40,
              cx - r * 0.44, cy + r * 0.08)
    p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()


def balao_fala(c, x, y, w, h, rabo_para, raio=6, preenchimento=None,
               contorno=PRETO, espessura=1.4, rabo_dir="baixo", rabo_larg=None):
    """Balao de fala arredondado com rabicho integrado ao caminho."""
    if preenchimento is None:
        preenchimento = BRANCO
    r = min(raio, w * 0.4, h * 0.4)
    bx = rabo_para[0]
    bw = rabo_larg if rabo_larg else w * 0.10
    c.saveState()
    p = c.beginPath()
    p.moveTo(x + r, y)
    p.lineTo(bx - bw * 0.55, y)
    p.lineTo(bx - bw * 0.10, rabo_para[1])
    p.lineTo(bx + bw * 0.42, y)
    p.lineTo(x + w - r, y)
    p.curveTo(x + w - r * 0.45, y, x + w, y + r * 0.45, x + w, y + r)
    p.lineTo(x + w, y + h - r)
    p.curveTo(x + w, y + h - r * 0.45, x + w - r * 0.45, y + h, x + w - r, y + h)
    p.lineTo(x + r, y + h)
    p.curveTo(x + r * 0.45, y + h, x, y + h - r * 0.45, x, y + h - r)
    p.lineTo(x, y + r)
    p.curveTo(x, y + r * 0.45, x + r * 0.45, y, x + r, y)
    p.close()
    c.setFillColor(preenchimento)
    c.setStrokeColor(contorno)
    c.setLineWidth(espessura)
    c.setLineJoin(1)
    c.drawPath(p, stroke=1 if contorno is not None else 0, fill=1)
    c.restoreState()


def _caminho_carroceria(c, x, y, w, h, raio_topo, raio_base):
    """Silhueta do onibus: cantos arredondados, frente levemente inclinada."""
    p = c.beginPath()
    p.moveTo(x, y + raio_base)
    p.curveTo(x, y + raio_base * 0.40, x + raio_base * 0.40, y,
              x + raio_base, y)
    p.lineTo(x + w - raio_base * 0.9, y)
    p.lineTo(x + w, y + raio_base * 1.9)
    p.lineTo(x + w, y + h - raio_topo * 1.25)
    p.curveTo(x + w, y + h - raio_topo * 0.50, x + w - raio_topo * 0.50,
              y + h, x + w - raio_topo * 1.25, y + h)
    p.lineTo(x + raio_topo, y + h)
    p.curveTo(x + raio_topo * 0.42, y + h, x, y + h - raio_topo * 0.42,
              x, y + h - raio_topo)
    p.lineTo(x, y + raio_base)
    p.close()
    return p


def onibus(c, x, y, w, h=None, cor=PRETO, cor_vidro=CINZA_2,
           texto_destino="5\u00ba ANO", texto_linha="LINHA 7.2",
           com_capelo=True, com_baloes=True, rodas=True):
    """
    Onibus escolar de perfil, olhando para a direita.
    (x, y) = canto inferior esquerdo da carroceria; as rodas descem abaixo de y.
    Proporcao recomendada: h = w * 0.44.
    Devolve a altura total ocupada (rodas + capelo).
    """
    if h is None:
        h = w * 0.40
    raio_topo = h * 0.11
    raio_base = h * 0.060
    rr = h * 0.180                     # raio da roda
    centros_roda = (x + w * 0.245, x + w * 0.725)
    roda_cy = y - h * 0.030

    c.saveState()

    # sombra no chao
    c.saveState()
    c.setFillColor(cinza(0.62))
    c.setFillAlpha(0.22)
    c.ellipse(x - w * 0.01, y - rr * 1.06, x + w * 1.01, y - rr * 0.60,
              stroke=0, fill=1)
    c.restoreState()

    # ==================================================== carroceria
    forma = _caminho_carroceria(c, x, y, w, h, raio_topo, raio_base)
    c.setFillColor(cor)
    c.drawPath(forma, stroke=0, fill=1)

    # ==================================================== janelas
    c.saveState()
    c.clipPath(forma, stroke=0, fill=0)

    fy, fh = y + h * 0.495, h * 0.355          # faixa clara do vidro
    c.setFillColor(cinza(0.975))
    c.rect(x, fy, w * 1.02, fh, stroke=0, fill=1)

    # janelas de passageiros
    n_jan = 5
    jy, jh = y + h * 0.535, h * 0.278
    ini, fim = x + w * 0.042, x + w * 0.700
    gap = w * 0.016
    jw = (fim - ini - gap * (n_jan - 1)) / n_jan
    for i in range(n_jan):
        jx = ini + i * (jw + gap)
        retangulo_arredondado(c, jx, jy, jw, jh, h * 0.030,
                              preenchimento=cor_vidro, contorno=cinza(0.13),
                              espessura=max(0.9, h * 0.014))
        c.saveState()
        p2 = c.beginPath()
        p2.moveTo(jx + jw * 0.24, jy + jh * 0.07)
        p2.lineTo(jx + jw * 0.54, jy + jh * 0.07)
        p2.lineTo(jx + jw * 0.32, jy + jh * 0.93)
        p2.lineTo(jx + jw * 0.08, jy + jh * 0.93)
        p2.close()
        c.setFillColor(BRANCO)
        c.setFillAlpha(0.75)
        c.drawPath(p2, stroke=0, fill=1)
        c.restoreState()

    # para-brisa (inclinado)
    p = c.beginPath()
    p.moveTo(x + w * 0.800, jy - h * 0.008)
    p.lineTo(x + w * 0.952, jy - h * 0.008)
    p.lineTo(x + w * 0.968, jy + jh * 0.96)
    p.lineTo(x + w * 0.812, jy + jh)
    p.close()
    c.setFillColor(cor_vidro)
    c.setStrokeColor(cinza(0.13))
    c.setLineWidth(max(0.9, h * 0.014))
    c.drawPath(p, stroke=1, fill=1)
    c.saveState()
    c.setFillColor(BRANCO)
    c.setFillAlpha(0.65)
    p2 = c.beginPath()
    p2.moveTo(x + w * 0.828, jy + jh * 0.11)
    p2.lineTo(x + w * 0.862, jy + jh * 0.11)
    p2.lineTo(x + w * 0.878, jy + jh * 0.87)
    p2.lineTo(x + w * 0.844, jy + jh * 0.89)
    p2.close()
    c.drawPath(p2, stroke=0, fill=1)
    c.restoreState()

    # porta dianteira (vidro duplo, sobe ate a faixa)
    porta_x, porta_w = x + w * 0.716, w * 0.070
    porta_y, porta_h = y + h * 0.080, h * 0.330
    retangulo_arredondado(c, porta_x, porta_y, porta_w, porta_h, h * 0.022,
                          preenchimento=cinza(0.88), contorno=cinza(0.15),
                          espessura=max(0.9, h * 0.013))
    retangulo_arredondado(c, porta_x + porta_w * 0.15, porta_y + porta_h * 0.46,
                          porta_w * 0.70, porta_h * 0.40, h * 0.012,
                          preenchimento=cinza(0.70), contorno=cinza(0.22),
                          espessura=max(0.8, h * 0.010))
    c.setStrokeColor(cinza(0.22))
    c.setLineWidth(max(0.8, h * 0.010))
    c.line(porta_x, porta_y + porta_h * 0.40, porta_x + porta_w,
           porta_y + porta_h * 0.40)

    c.restoreState()    # fim do clip

    # ==================================================== placa de destino
    pl_w, pl_h = w * 0.168, h * 0.100
    pl_x, pl_y = x + w * 0.535, y + h * 0.878
    retangulo_arredondado(c, pl_x, pl_y, pl_w, pl_h, pl_h * 0.34,
                          preenchimento=cinza(0.985))
    if texto_destino:
        f = F("nunito", "ExtraBold")
        tam = tamanho_para_caber(texto_destino, f, pl_w * 0.84, pl_h * 0.64)
        c.setFillColor(cor)
        c.setFont(f, tam)
        c.drawCentredString(pl_x + pl_w / 2, pl_y + pl_h / 2 - tam * 0.35,
                            texto_destino)

    # ==================================================== faixa da linha
    fa_y, fa_h, fa_w = y + h * 0.275, h * 0.092, w * 0.44
    retangulo_arredondado(c, x + w * 0.052, fa_y, fa_w, fa_h, fa_h * 0.46,
                          preenchimento=cinza(0.965))
    if texto_linha:
        f = F("nunito", "Bold")
        tam = tamanho_para_caber(texto_linha, f, fa_w * 0.90, fa_h * 0.64)
        c.setFillColor(cor)
        c.setFont(f, tam)
        c.drawCentredString(x + w * 0.052 + fa_w / 2, fa_y + fa_h / 2 - tam * 0.35,
                            texto_linha)

    # friso discreto separando as duas metades
    linha(c, x + w * 0.052, y + h * 0.195, x + w * 0.700, y + h * 0.195,
          cor=cinza(0.30), espessura=max(0.8, h * 0.009))

    # ==================================================== frente
    circulo(c, x + w * 0.958, y + h * 0.245, h * 0.050,
            preenchimento=cinza(0.98), contorno=cinza(0.28),
            espessura=max(0.8, h * 0.012))
    circulo(c, x + w * 0.958, y + h * 0.245, h * 0.021, preenchimento=cinza(0.50))
    retangulo_arredondado(c, x + w * 0.862, y + h * 0.030, w * 0.098, h * 0.072,
                          h * 0.024, preenchimento=cinza(0.42))
    retangulo_arredondado(c, x + w * 0.014, y + h * 0.048, w * 0.040, h * 0.078,
                          h * 0.024, preenchimento=cinza(0.42))
    retangulo_arredondado(c, x + w * 0.012, y + h * 0.37, w * 0.012, h * 0.062,
                          h * 0.006, preenchimento=cinza(0.66))
    retangulo_arredondado(c, x + w * 0.986, y + h * 0.575, w * 0.013, h * 0.045,
                          h * 0.012, preenchimento=cinza(0.28))

    # ==================================================== rodas (a frente)
    if rodas:
        for wx in centros_roda:
            circulo(c, wx, roda_cy, rr, preenchimento=cinza(0.26))
            circulo(c, wx, roda_cy, rr * 0.955, contorno=cinza(0.40),
                    espessura=max(0.7, rr * 0.05))
            circulo(c, wx, roda_cy, rr * 0.56, preenchimento=cinza(0.93))
            circulo(c, wx, roda_cy, rr * 0.56, contorno=cinza(0.22),
                    espessura=max(0.7, rr * 0.05))
            c.saveState()
            c.setStrokeColor(cinza(0.40))
            c.setLineWidth(max(0.8, rr * 0.09))
            c.setLineCap(1)
            for k in range(5):
                ang = math.radians(k * 72 + 24)
                c.line(wx + rr * 0.16 * math.cos(ang),
                       roda_cy + rr * 0.16 * math.sin(ang),
                       wx + rr * 0.46 * math.cos(ang),
                       roda_cy + rr * 0.46 * math.sin(ang))
            c.restoreState()
            circulo(c, wx, roda_cy, rr * 0.17, preenchimento=cinza(0.30))
            circulo(c, wx, roda_cy, rr * 0.075, preenchimento=cinza(0.90))

    # ==================================================== capelo no teto
    if com_capelo:
        capelo(c, x + w * 0.270, y + h * 1.135, w * 0.175,
               cor=PRETO, cor_fita=cinza(0.45), giro=-8, halo=PAPEL)
        brilho(c, x + w * 0.152, y + h * 1.205, h * 0.032, cor=cinza(0.50))
        brilho(c, x + w * 0.386, y + h * 1.190, h * 0.022, cor=cinza(0.64))

    # ==================================================== baloes na traseira
    if com_baloes:
        ancora = (x + w * 0.014, y + h * 0.88)
        balao(c, x - w * 0.028, y + h * 1.010, h * 0.082, cinza(0.86), ancora)
        balao(c, x - w * 0.072, y + h * 1.225, h * 0.058, cinza(0.60), ancora)
        balao(c, x - w * 0.012, y + h * 1.320, h * 0.044, cinza(0.42), ancora)

    c.restoreState()
    return h * 1.36 + rr * 0.95


def onibus_mini(c, x, y, w, cor=PRETO):
    """Versao minuscula do onibus, para marcas dos cartoes."""
    h = w * 0.60
    retangulo_arredondado(c, x, y, w, h, h * 0.22, preenchimento=cor)
    # janelas
    for i in range(3):
        retangulo_arredondado(c, x + w * 0.12 + i * w * 0.24, y + h * 0.48,
                              w * 0.18, h * 0.32, h * 0.06,
                              preenchimento=cinza(0.93))
    circulo(c, x + w * 0.24, y - h * 0.02, h * 0.16, preenchimento=cor)
    circulo(c, x + w * 0.76, y - h * 0.02, h * 0.16, preenchimento=cor)
    circulo(c, x + w * 0.24, y - h * 0.02, h * 0.07, preenchimento=cinza(0.9))
    circulo(c, x + w * 0.76, y - h * 0.02, h * 0.07, preenchimento=cinza(0.9))


def pista(c, x, y, w, cor=cinza(0.16), cor_faixa=BRANCO, dash=8 * mm,
          espessura=None):
    """Faixa de asfalto com tracejado central (linha 7.2 a caminho)."""
    h = espessura or 7 * mm
    c.saveState()
    c.setFillColor(cor)
    c.rect(x, y, w, h, stroke=0, fill=1)
    c.setStrokeColor(cor_faixa)
    c.setLineWidth(h * 0.10)
    c.setDash(dash * 0.55, dash * 0.45)
    c.setLineCap(0)
    c.line(x, y + h * 0.5, x + w, y + h * 0.5)
    c.restoreState()


def coracao(c, cx, cy, s, cor=PRETO):
    c.saveState()
    p = c.beginPath()
    p.moveTo(cx, cy - s * 0.95)
    p.curveTo(cx - s * 1.40, cy + s * 0.10, cx - s * 0.72, cy + s * 1.18, cx, cy + s * 0.42)
    p.curveTo(cx + s * 0.72, cy + s * 1.18, cx + s * 1.40, cy + s * 0.10, cx, cy - s * 0.95)
    p.close()
    c.setFillColor(cor)
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()


def tesoura_icone(c, cx, cy, s, cor=CINZA_4):
    """Tesourinha discreta para indicar o corte."""
    c.saveState()
    c.setStrokeColor(cor)
    c.setLineWidth(s * 0.22)
    c.setLineCap(1)
    c.line(cx - s, cy - s * 0.7, cx + s * 0.55, cy + s * 0.5)
    c.line(cx - s, cy + s * 0.7, cx + s * 0.55, cy - s * 0.5)
    circulo(c, cx + s * 0.78, cy + s * 0.72, s * 0.34, contorno=cor, espessura=s * 0.2)
    circulo(c, cx + s * 0.78, cy - s * 0.72, s * 0.34, contorno=cor, espessura=s * 0.2)
    c.restoreState()


def marcas_corte(c, x, y, w, h, cor=CINZA_2, tam=2.0 * mm, esp=0.6):
    """Marcas de corte nos quatro cantos da pagina (sangria)."""
    c.saveState()
    c.setStrokeColor(cor)
    c.setLineWidth(esp)
    for (px, py, dx, dy) in [(x, y, 1, 1), (x + w, y, -1, 1),
                             (x, y + h, 1, -1), (x + w, y + h, -1, -1)]:
        c.line(px, py, px + dx * tam, py)
        c.line(px, py, px, py + dy * tam)
    c.restoreState()
