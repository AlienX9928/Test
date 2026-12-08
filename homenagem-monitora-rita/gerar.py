# -*- coding: utf-8 -*-
"""
Gera o PDF final:
  pagina 1        -> cartaz A3 paisagem
  paginas 2 a 5   -> 21 cartoes A4 (16 com nome + 5 de reserva)

Uso:  python gerar.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.pdfgen import canvas as canvas_lib
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm

from lib import estilo
from lib.estilo import F, registrar_fontes
from lib import cartaz, cartoes
from lib.conteudo import ALUNOS, RESERVA

BASE = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(BASE, "Homenagem-Monitora-Rita.pdf")

POR_PAGINA = 6


def montar_cartoes():
    itens = []
    for nome, msg in ALUNOS:
        itens.append({"nome": nome, "mensagem": msg, "tipo": "aluno"})
    for msg in RESERVA:
        itens.append({"nome": "", "mensagem": msg, "tipo": "reserva"})
    return itens


def gerar(caminho=SAIDA):
    registrar_fontes()
    cartoes_todos = montar_cartoes()

    c = canvas_lib.Canvas(caminho, pagesize=cartaz.PAGINA,
                          pageCompression=1)
    c.setTitle("Parab\u00e9ns, Turma do 5\u00ba Ano! \u2014 Homenagem da Monitora Rita")
    c.setAuthor("Monitora Rita \u2014 Linha 7.2")
    c.setSubject("Formatura do 5\u00ba ano \u2014 cartaz e cart\u00f5es")
    c.setCreator("Homenagem Monitora Rita")

    # ---------------- pagina 1: cartaz A3 paisagem
    c.setPageSize(cartaz.PAGINA)
    cartaz.desenhar(c, numero_pagina="Cartaz \u00b7 A3 paisagem")
    c.showPage()

    # ---------------- paginas 2+: cartoes A4 retrato
    total_paginas = (len(cartoes_todos) + POR_PAGINA - 1) // POR_PAGINA
    for p in range(total_paginas):
        lote = cartoes_todos[p * POR_PAGINA:(p + 1) * POR_PAGINA]
        c.setPageSize(A4)
        cartoes.desenhar_folha(
            c, lote,
            rodape_pagina="Cart\u00f5es para recortar \u00b7 A4 \u00b7 %d de %d \u00b7 "
                          "Homenagem da Monitora Rita \u2014 Linha 7.2"
                          % (p + 1, total_paginas))
        c.showPage()

    c.save()
    return caminho


if __name__ == "__main__":
    destino = sys.argv[1] if len(sys.argv) > 1 else SAIDA
    print("Gerando:", gerar(destino))
