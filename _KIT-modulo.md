# KIT — como montar um módulo (leia junto com Modulo-1 como referência de ouro)

Você produz UM arquivo `Modulo-N-<slug>.dc.html` na pasta de trabalho, espelhando
EXATAMENTE `Modulo-1-sistemas-energeticos.dc.html`. Clone o esqueleto; troque só o conteúdo.

## Esqueleto obrigatório (copie do M1, sem alterar)
- `<!DOCTYPE html>…<script src="./support.js"></script>` no head.
- `<x-dc><helmet>…</helmet>` IDÊNTICO ao M1 (links _ds, doc-page.js, cpet-charts.js, o `<style>`).
- `<x-import component-from-global-scope="doc-page" size="letter" margin="0.72in" hint-size="100%,100%">` … `</x-import></x-dc>`.
- Blocos na ordem: CAPA → SUMÁRIO → DIVISÓRIA DE PARTE → seções numeradas 01.. → REFERÊNCIAS/rodapé.

## Capa (mesma estrutura do M1)
- Eyebrow mono: `Medicina do Esporte · Curso ilustrado · Módulo N de 14`.
- `<h1>` Playfair 54px (pode quebrar em 2 linhas com `<br>`), subtítulo itálico serifado 23px, parágrafo de abertura Inter 15px citando as fontes.
- Grade de 3 colunas (3 números serifados + kicker mono + descrição) resumindo o módulo.
- Caixa "Onde este módulo se encaixa · didática em espiral" (borda esquerda tinta) conectando aos módulos vizinhos.

## Tokens fixos (cole literalmente)
- Fundo: `#fdfcf9` paper · `#f8f6f2` cream · `#fff` card. Tinta: `#1a1a18` títulos · `#26251f` corpo · `#3a392f` corpo em card. Suave: `#57564e` · `#78776e` mono/legenda.
- Hairline: `#e2ded4` · linhas tabela/lista `#e6e2d8`/`#ece9e0`. Zebra: `#faf8f3`.
- Ouro `#b58a12` (kicker/ponto de prova). Verde LV1 `#5b7553`. Vermelho LV2 `#c75146`. Azul `#2d4a6b`.
- Fontes: `'Playfair Display',serif` (h1/h2/h3/numerais) · `'Inter',sans-serif` (corpo/tabela) · `'JetBrains Mono',monospace` (eyebrows/rótulos/legendas).

## Regras de conteúdo
- pt-BR sóbrio, editorial, factual, foco em PROVA DE ESPECIALISTA. Parágrafos de 3–6 linhas, negrito Inter 600 em termos-chave.
- ~6–8 seções numeradas. Cada seção: `<header>` (numeral 40px 32% + kicker mono ouro + h3 24px).
- **≥3 (ideal 4) figuras SVG ORIGINAIS inline** — `viewBox` + `width="100%"`, `role="img"` + `aria-label`. Fluxogramas, cascatas, linhas do tempo, gráficos de caixa-e-seta ou eixos (estilo M1). Setas via `<defs><marker>`. Cada figura em `<figure style="…break-inside:avoid…">` com `<figcaption>` mono. SEM imagens externas, SEM `<img>`.
- Abaixo de figuras-chave: cartão "Como interpretar" (verde `#f1f5ee`/`#dbe3d4`/`#5b7553`, vermelho `#f8f1f0`/`#ecdcd9`/`#c75146` ou azul `#eef2f6`/`#d7e0e8`/`#2d4a6b` conforme o tema).
- **≥2 cartões "Ponto de prova"** (ouro). **≥1 tabela zebra**. **≥1 fórmula** em destaque mono. Uma **lista-roteiro** de síntese numerada no fim + cartão "Gancho para o próximo módulo".
- Seção final **Referências** (mesmo formato do M1) citando as fontes do brief. Rodapé mono de identificação: `Medicina do Esporte · Curso ilustrado · Módulo N — <título>`.

## Quebras para PDF
- `break-before:page` na divisória de parte e no sumário. `break-inside:avoid` em figuras/cartões/wrapper de tabela. `break-after:avoid` no `<header>` de seção.

## Proibições
- NÃO invente números/valores — use os do brief. NÃO use `<img>` nem CDN de imagem. NÃO altere o helmet. Feche TODAS as tags e TODOS os `<svg>`.
- Você pode usar `<x-import … cpet-chart panel="…">` do cpet-charts.js SE o tema for curva de TECP, mas dê preferência a SVGs próprios; para temas não-TECP, só SVG próprio.
