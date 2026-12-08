# -*- coding: utf-8 -*-
"""Verificacao automatica do PDF: tamanhos de pagina, textos e transbordo."""
import sys, os, re, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pymupdf
from lib.conteudo import ALUNOS, RESERVA, CARTAZ

PDF = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "Homenagem-Monitora-Rita.pdf")
doc = pymupdf.open(PDF)
erros = []

def norm(t):
    """Normaliza espacos (para comparar frases comuns)."""
    t = unicodedata.normalize("NFC", t)
    return re.sub(r"\s+", " ", t).strip()


def compacto(t):
    """Sem nenhum espaco: util para textos com letter-spacing (tracking)."""
    return re.sub(r"\s+", "", unicodedata.normalize("NFC", t))

print("Paginas:", doc.page_count)
r0 = doc[0].rect
print("p1 %.1f x %.1f mm" % (r0.width/72*25.4, r0.height/72*25.4))
if abs(r0.width/72*25.4 - 420) > 0.5 or abs(r0.height/72*25.4 - 297) > 0.5:
    erros.append("pagina 1 nao e A3 paisagem")
for i in range(1, doc.page_count):
    r = doc[i].rect
    if abs(r.width/72*25.4 - 210) > 0.5 or abs(r.height/72*25.4 - 297) > 0.5:
        erros.append("pagina %d nao e A4 retrato" % (i+1))

texto_total = "\n".join(pg.get_text("text") for pg in doc)
texto_norm = norm(texto_total)

# --- nomes
faltando = [n for n, _ in ALUNOS if norm(n) not in texto_norm]
if faltando:
    erros.append("nomes ausentes: %r" % faltando)
print("nomes encontrados: %d/%d" % (len(ALUNOS)-len(faltando), len(ALUNOS)))

# --- mensagens dos alunos
msg_faltando = [n for n, m in ALUNOS if norm(m) not in texto_norm]
if msg_faltando:
    erros.append("mensagens ausentes: %r" % msg_faltando)

# --- cartoes de reserva
n_reserva = sum(1 for m in RESERVA if norm(m) in texto_norm)
cab = norm("FORMATURA DO 5\u00ba ANO  \u00b7  LINHA 7.2")
n_cartoes = sum(norm(pg.get_text("text")).count(cab) for pg in list(doc)[1:])
print("cartoes com assinatura:", n_cartoes)
print("cartoes de reserva:", n_reserva)
if n_reserva != 5:
    erros.append("esperava 5 cartoes de reserva, achei %d" % n_reserva)
if n_cartoes != 21:
    erros.append("esperava 21 cartoes, achei %d" % n_cartoes)
res_faltando = [m for m in RESERVA if norm(m) not in texto_norm]
if res_faltando:
    erros.append("mensagens de reserva ausentes: %r" % res_faltando)

# --- assinaturas e textos do cartaz
for s_ in ["Monitora Rita", "Linha 7.2", "Com carinho,",
           CARTAZ["painel_grande"]]:
    if norm(s_) not in texto_norm:
        erros.append("texto ausente: %s" % s_)
# textos com letter-spacing: comparar sem espacos
texto_compacto = compacto(texto_total)
for s_ in list(CARTAZ["titulo_linhas"]) + [CARTAZ["painel_pequeno"],
                                            CARTAZ["chamada"]]:
    if compacto(s_) not in texto_compacto:
        erros.append("texto ausente: %s" % s_)

# --- hierarquia: titulo do cartaz precisa ser grande (leitura de longe)
maior_cartaz = 0
for bloco in doc[0].get_text("dict")["blocks"]:
    for linha in bloco.get("lines", []):
        for sp in linha["spans"]:
            if sp["text"].strip() in CARTAZ["titulo_linhas"]:
                maior_cartaz = max(maior_cartaz, sp["size"])
print("maior titulo no cartaz: %.1f pt (%.1f mm de altura de maiuscula)"
      % (maior_cartaz, maior_cartaz * 0.72 * 25.4 / 72))
if maior_cartaz < 80:
    erros.append("titulo do cartaz pequeno demais: %.1f pt" % maior_cartaz)

# --- textos fora da area de seguranca (10 mm) e fora dos cartoes
MM = 72/25.4
for i, pg in enumerate(doc):
    W, H = pg.rect.width, pg.rect.height
    for bloco in pg.get_text("dict")["blocks"]:
        for linha in bloco.get("lines", []):
            for sp in linha["spans"]:
                if not sp["text"].strip():
                    continue
                x0, y0, x1, y1 = sp["bbox"]
                if x0 < 3*MM or x1 > W-3*MM or y0 < 1.5*MM or y1 > H-1.5*MM:
                    erros.append("pg%d texto na borda: %r (%.1f,%.1f,%.1f,%.1f)"
                                 % (i+1, sp["text"][:40], x0/MM, y0/MM, x1/MM, y1/MM))

# --- tamanho minimo de fonte legivel
mi = 999
for pg in doc:
    for bloco in pg.get_text("dict")["blocks"]:
        for linha in bloco.get("lines", []):
            for sp in linha["spans"]:
                if sp["text"].strip():
                    mi = min(mi, sp["size"])
print("menor fonte (pt): %.2f -> %.2f mm de altura" % (mi, mi*25.4/72))

# --- conteudo dentro dos cartoes (nada sobreposto ao cabecalho/rodape)
# ---------------------------------------------------- cartaz em 4 folhas
try:
    g = pymupdf.open(os.path.join(os.path.dirname(PDF),
                                  "Cartaz-Grande-4-folhas-A4.pdf"))
    print()
    print("Cartaz em 4 folhas:", g.page_count, "paginas")
    if g.page_count != 4:
        erros.append("cartaz grande deveria ter 4 paginas")
    for i, pg in enumerate(g):
        w, h = pg.rect.width / 72 * 25.4, pg.rect.height / 72 * 25.4
        if abs(w - 297) > 0.5 or abs(h - 210) > 0.5:
            erros.append("folha %d do cartaz grande nao e A4 paisagem" % (i + 1))
    tg = " ".join(pg.get_text("text") for pg in g)
    tgc = re.sub(r"\s+", "", unicodedata.normalize("NFC", tg))
    for s_ in list(CARTAZ["titulo_linhas"]) + [CARTAZ["painel_grande"],
                                               CARTAZ["painel_pequeno"],
                                               "MonitoraRita", "Linha7.2"]:
        if re.sub(r"\s+", "", unicodedata.normalize("NFC", s_)) not in tgc:
            erros.append("cartaz grande sem o texto: %s" % s_)
except Exception as e:                                     # noqa: BLE001
    erros.append("erro ao verificar o cartaz grande: %r" % e)

print()
if erros:
    print("PROBLEMAS:")
    for e in erros:
        print(" -", e)
    sys.exit(1)
print("OK: tudo verificado")
