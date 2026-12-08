# Homenagem da Monitora Rita — Linha 7.2

Materiais prontos para impressão da formatura do 5º ano, em preto, branco e cinzas.

## Arquivos

| Arquivo | O que é |
| --- | --- |
| **Homenagem-Monitora-Rita.pdf** | Arquivo completo: 1 cartaz A3 paisagem + 4 folhas A4 com os 21 cartões (5 páginas). |
| **Cartaz-A3-paisagem.pdf** | Só o cartaz (página 1), para levar direto à gráfica. |
| **Cartoes-A4-recortar.pdf** | Só os cartões (4 páginas A4), 6 cartões por folha. |
| **Cartaz-Grande-4-folhas-A4.pdf** | Cartaz GRANDE em 4 folhas A4 paisagem (montado: 55,4 × 38 cm). |
| **Guia-de-montagem.pdf** | A4 com o esquema das 4 folhas e o passo a passo da montagem. |
| `previa/` | Imagens de conferência de cada página (inclui `cartaz-montado.png`). |
| `gerar.py`, `lib/`, `verificar.py` | Código que gera e valida o PDF (caso queira ajustar algo). |

## O que tem dentro

**Página 1 — Cartaz A3 paisagem (420 × 297 mm)**
Feito para ser lido do fundo do ônibus: o título ocupa metade da altura da folha,
em três linhas do mesmo tamanho (**PARABÉNS, / TURMA DO / 5º ANO!**), com a última
linha em tarja preta e letra branca — as letras têm cerca de 20 mm de altura (≈ 86 pt),
legíveis a mais de 10 metros. Logo abaixo, um painel preto reforça a mensagem:
*O 5º ANO TERMINA AQUI / A AVENTURA CONTINUA!*

Quem chega perto encontra a mensagem de apoio (aprendizados, amizades e novas
aventuras), três selos ilustrados e a assinatura *Com carinho, Monitora Rita — Linha 7.2*.
A ilustração é um ônibus escolar vetorial com capelo de formatura, balões, varal de
bandeirinhas, confete e sol de raios em cinza. Tudo em preto, branco e cinzas.

**Páginas 2 a 5 — Cartões A4 (210 × 297 mm), 6 por folha**
- 16 cartões com o nome do aluno precedido de "PARA", mensagem individual
  (um texto diferente para cada) e a assinatura *Monitora Rita · Linha 7.2*.
- 5 cartões de reserva, sem nome, marcados com a etiqueta **PARA VOCÊ**.
- Todos com a mesma identidade do cartaz: tarja preta no topo com pontilhado,
  estrelas, faixa clara de assinatura e onibuszinho.
- O corpo do texto é calculado cartão por cartão: fica sempre entre ~11 e 13 pt
  (nada de letra miúda) e nunca é cortado, sobreposto ou empurrado para a borda.

## Cartaz grande em 4 folhas (55,4 × 38 cm)

Para quem quer o cartaz bem maior que o A3, imprimindo só em A4:

- **4 páginas A4 paisagem**, impressas em **100%** (nunca "ajustar à página").
- Cada folha mostra um quarto do cartaz **mais 8 mm de sangria** nas bordas internas,
  então nada se perde na emenda.
- **Folhas 2, 3 e 4**: corte o excedente na **linha tracejada escura** (os 8 mm).
- **Folhas 1, 2 e 3**: há uma **guia tracejada clara** exatamente onde a folha vizinha
  deve encostar. Cole a folha 2 sobre a guia da 1 e a folha 4 sobre a guia da 3.
- As legendas "FOLHA 1 DE 4" ficam na margem branca e desaparecem no corte.
- Resultado: **554 × 380 mm**, com as emendas caindo em fundo liso (nenhuma letra
  ou parte do ônibus é cortada).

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
