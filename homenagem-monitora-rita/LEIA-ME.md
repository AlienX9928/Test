# Homenagem da Monitora Rita — Linha 7.2

Materiais prontos para impressão da formatura do 5º ano, em preto, branco e cinzas.

## Arquivos

| Arquivo | O que é |
| --- | --- |
| **Homenagem-Monitora-Rita.pdf** | Arquivo completo: 1 cartaz A3 paisagem + 4 folhas A4 com os 21 cartões (5 páginas). |
| **Cartaz-A3-paisagem.pdf** | Só o cartaz (página 1), para levar direto à gráfica. |
| **Cartoes-A4-recortar.pdf** | Só os cartões (4 páginas A4), 6 cartões por folha. |
| `previa/` | Imagens de conferência de cada página. |
| `gerar.py`, `lib/`, `verificar.py` | Código que gera e valida o PDF (caso queira ajustar algo). |

## O que tem dentro

**Página 1 — Cartaz A3 paisagem (420 × 297 mm)**
Ilustração vetorial de um ônibus escolar com capelo de formatura, balões, varal de
bandeirinhas e confete. Título em três linhas — *PARABÉNS, TURMA DO 5º ANO!* — sendo
a última em tarja preta para leitura de longe. Mensagem sobre conclusão da etapa,
aprendizados, amizades e novas aventuras. Assinatura: *Com carinho, Monitora Rita —
Linha 7.2*. Tudo em tons neutros (nenhuma cor).

**Páginas 2 a 5 — Cartões A4 (210 × 297 mm), 6 por folha**
- 16 cartões com nome + mensagem individual (um texto diferente para cada aluno).
- 5 cartões de reserva, sem nome, marcados com a etiqueta **PARA VOCÊ**.
- Todos com a mesma identidade do cartaz: tarja preta no topo, estrelas, faixa clara
  e a assinatura *Monitora Rita · Linha 7.2* no rodapé.

## Como imprimir

1. **Cartaz:** papel A3, orientação **paisagem**, escala **100%** (não usar “ajustar à página”).
   No fundo do ônibus, um A3 fica ótimo; se a escola só tiver A4, dá para imprimir em
   “pôster 2×2” e emendar as folhas pelas marquinhas.
2. **Cartões:** papel A4, orientação **retrato**, escala **100%**, papel mais firme
   (180–250 g/m²) se possível.
3. As **marcas de canto** indicam a área segura; a **linha pontilhada fina** em volta de
   cada cartão é o lugar do corte. Cortar com estilete e régua deixa o acabamento melhor
   que tesoura.
4. Impressão em preto e branco puro já fica bonita; se a impressora tiver “escala de
   cinza”, os detalhes ficam ainda mais suaves.

## Cartões, na ordem de impressão

| Folha | Cartões |
| --- | --- |
| 1 | Bianca Antunes da Cruz · Breiner Henrique Maita Rondon · Clarice Matos da Silva · Isabella Ribeiro de Carvalho · Isadora Alves Rangel Oliveira · Manuela Almeida da Silva Ribeiro |
| 2 | Raquel Reis Pires · Sophia Lorrany dos Santos Medeiros · Thayllon de Lima Mota · Arthu · Alice Araujo de Oliveira · Ana Sophia Lisboa Magalhaes |
| 3 | Graziely de Amorim Santos · Heitor Luis Campos Nascimento · Jhenneffer Silva Muniz · Zara da Silva de souza · 2 cartões de reserva |
| 4 | 3 cartões de reserva |

Os nomes foram mantidos exatamente como enviados (incluindo “Arthu”, “Magalhaes” e
“souza”), sem ajuste de acentuação. As mensagens são votos gerais e positivos, sem
afirmar nada sobre a personalidade ou a vida de cada aluno.

## Como regerar / ajustar

```bash
pip install reportlab pymupdf fonttools
python gerar.py          # gera Homenagem-Monitora-Rita.pdf
python verificar.py      # confere tamanhos, nomes, contagens e textos na borda
python render.py         # gera as imagens de conferência em previa/
```

Os textos ficam em `lib/conteudo.py`; a arte (ônibus, estrelas, bandeirinhas) em
`lib/estilo.py`; o layout do cartaz em `lib/cartaz.py` e o dos cartões em `lib/cartoes.py`.
Fontes usadas: Baloo 2, Nunito e Caveat (licença SIL Open Font License).
