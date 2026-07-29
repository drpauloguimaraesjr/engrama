# Documento Ilustrado — Guia de Blocos

Template editorial (sistema Paulo Guimarães) para resumos/apostilas ilustradas,
prontos para PDF. Cada bloco abaixo é HTML puro com **estilos inline** — copie,
cole e troque o conteúdo. Sem classes próprias: a estética vem dos tokens do
design system + destas peças.

**Arquivos do template**
- `Template - Documento Ilustrado.dc.html` — esqueleto montável.
- `doc-page.js` — shell paginado (Letter, imprime em PDF sem cabeçalho do navegador).
- `cpet-charts.js` — web component `<cpet-chart panel="…">` que desenha as curvas.
- `_ds/…/` — design system (cores, tipografia).

**Como usar**: duplique o `.dc.html`, mantenha o bloco `<helmet>` e o
`<x-import … doc-page …>`, e monte o miolo empilhando os blocos.

---

## 0 · Fundações (tokens fixos)

Cole SEMPRE literalmente — são os valores do design system usados nos blocos.

| Papel | Valor |
|---|---|
| Fundo página / papel | `#fdfcf9` (paper) · `#f8f6f2` (cream) · `#fff` (card) |
| Tinta / texto | `#1a1a18` (títulos) · `#26251f` (corpo) · `#3a392f` (corpo em card) |
| Texto suave | `#57564e` · `#78776e` (mono/legenda) |
| Hairline | `#e2ded4` (borda) · `#e6e2d8` / `#ece9e0` (linhas de tabela/lista) |
| Zebra de tabela | `#faf8f3` |
| Ouro (kicker/ponto de prova) | `#b58a12` |
| Acentos | verde LV1 `#5b7553` · vermelho LV2 `#c75146` · azul cardiovascular `#2d4a6b` |

**Tipografia** — serifa nos títulos/numerais, mono nos eyebrows/metadados, sans no corpo:
- `font-family:'Playfair Display',serif` — h1/h2/h3 e numerais.
- `font-family:'JetBrains Mono',monospace` — eyebrows, legendas, rótulos.
- `font-family:'Inter',sans-serif` — corpo e tabelas.

**Regra de cor**: neutros dominam; cor só onde carrega significado
(verde = LV1, vermelho = LV2, ouro = "decore isto"). Nunca floreie.

---

## 1 · Cabeçalho do arquivo (`<helmet>` + shell)

```html
<helmet>
  <link rel="stylesheet" href="_ds/paulo-guimar-es-design-system-ea5893a0-e2df-41d8-a000-92ee43de5d04/colors_and_type.css">
  <link rel="stylesheet" href="_ds/paulo-guimar-es-design-system-ea5893a0-e2df-41d8-a000-92ee43de5d04/tokens.css">
  <script src="_ds/paulo-guimar-es-design-system-ea5893a0-e2df-41d8-a000-92ee43de5d04/_ds_bundle.js"></script>
  <script src="doc-page.js"></script>
  <script src="cpet-charts.js"></script>
  <style>doc-page:not(:defined){visibility:hidden}</style>
</helmet>
<x-import component-from-global-scope="doc-page" size="letter" margin="0.72in" hint-size="100%,100%">
  <!-- … blocos aqui … -->
</x-import>
```

---

## 2 · Capa

```html
<section data-screen-label="Capa" style="padding:8px 0 4px">
  <div style="font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:#78776e">Eyebrow · contexto</div>
  <div style="height:2px;background:#1a1a18;margin:18px 0 20px;width:100%"></div>
  <h1 style="font-family:'Playfair Display',serif;font-weight:600;font-size:58px;line-height:1;letter-spacing:-.02em;margin:0;color:#1a1a18">Título</h1>
  <p style="font-family:'Playfair Display',serif;font-style:italic;font-size:23px;color:#57564e;margin:12px 0 0;line-height:1.25">Subtítulo</p>
  <p style="font-family:'Inter',sans-serif;font-size:15px;line-height:1.6;color:#57564e;margin:22px 0 0;max-width:46em">Abertura.</p>
</section>
```

## 3 · Divisória de parte (força quebra de página)

```html
<div style="margin:40px 0 0;padding:16px 0 10px;border-top:2px solid #1a1a18;break-before:page">
  <div style="font-family:'Playfair Display',serif;font-size:15px;color:#b58a12;letter-spacing:.02em">Parte I</div>
  <h2 style="font-family:'Playfair Display',serif;font-weight:600;font-size:30px;margin:2px 0 0;color:#1a1a18">Título da parte</h2>
</div>
```
> Troque `#b58a12` (ouro) por `#c75146` (vermelho) para diferenciar partes,
> como na Parte III do resumo.

## 4 · Cabeçalho de seção numerada

O tique mais forte do sistema: numeral serifado grande a 32% + kicker mono + título serifado.

```html
<header style="display:flex;gap:18px;align-items:flex-start;margin:30px 0 12px;padding-top:18px;border-top:1px solid #e2ded4;break-after:avoid">
  <div style="font-family:'Playfair Display',serif;font-size:40px;line-height:.85;color:rgba(120,119,110,.32);flex:none;width:52px">01</div>
  <div>
    <div style="font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:#b58a12;margin-bottom:3px">Kicker</div>
    <h3 style="font-family:'Playfair Display',serif;font-weight:600;font-size:24px;line-height:1.1;margin:0;color:#1a1a18">Título da seção</h3>
  </div>
</header>
```

## 5 · Parágrafo de corpo

```html
<p style="font-family:'Inter',sans-serif;font-size:14.5px;line-height:1.62;color:#26251f;margin:0 0 12px">Texto com <strong style="font-weight:600">termo-chave</strong> em negrito.</p>
```

## 6 · Cartão "Ponto de prova" (ouro)

```html
<aside style="margin:16px 0;background:#f8f6f2;border:1px solid #e2ded4;border-top:2.5px solid #b58a12;padding:13px 16px 14px;break-inside:avoid">
  <div style="font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:.16em;text-transform:uppercase;color:#b58a12;margin-bottom:6px">Ponto de prova</div>
  <p style="font-family:'Inter',sans-serif;font-size:13.5px;line-height:1.55;color:#3a392f;margin:0">Ideia a decorar.</p>
</aside>
```

## 7 · Cartão "Como interpretar" (tom por tema)

Fica **logo abaixo da figura**. Troque as 3 cores conforme o tema:

| Tema | fundo | borda | eyebrow |
|---|---|---|---|
| Verde (LV1 / ventilatório) | `#f1f5ee` | `#dbe3d4` | `#5b7553` |
| Vermelho (LV2 / compensação) | `#f8f1f0` | `#ecdcd9` | `#c75146` |
| Azul (cardiovascular / síntese) | `#eef2f6` | `#d7e0e8` | `#2d4a6b` |

```html
<aside style="margin:12px 0 14px;background:#f1f5ee;border:1px solid #dbe3d4;padding:14px 16px;break-inside:avoid">
  <div style="font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:.16em;text-transform:uppercase;color:#5b7553;margin-bottom:9px">Como interpretar</div>
  <ul style="margin:0;padding-left:17px;font-family:'Inter',sans-serif;font-size:13px;line-height:1.55;color:#3a392f">
    <li style="margin-bottom:6px">Ponto 1.</li>
    <li style="margin-bottom:0">Valores normais.</li>
  </ul>
</aside>
```

## 8 · Figura com gráfico

```html
<figure style="margin:14px 0;break-inside:avoid;background:#fdfcf9;border:1px solid #e2ded4;padding:14px 14px 10px">
  <x-import component-from-global-scope="cpet-chart" panel="vslope_big" from="./cpet-charts.js" hint-size="100%,380px"></x-import>
  <figcaption style="font-family:'JetBrains Mono',monospace;font-size:10px;color:#78776e;margin-top:8px;text-align:center">Legenda.</figcaption>
</figure>
```

### Catálogo de `panel=` (cpet-charts.js)

| `panel` | Gráfico | hint-size sugerido |
|---|---|---|
| `wasserman9` | Painel de 9 gráficos (grade 3×3) | `100%,540px` |
| `vslope_big` | V-slope (V̇CO₂ × V̇O₂), quebra S1→S2 no LV1 | `100%,380px` |
| `equiv_big` | Equivalentes V̇E/V̇O₂ e V̇E/V̇CO₂ (nadires) | `100%,380px` |
| `o2pulse` | Pulso de O₂ | `100%,300px` |
| `vo2wr` | V̇O₂ × carga | `100%,300px` |
| `fcvo2_big` | FC × V̇O₂ | `100%,300px` |
| `flowvolume` | Alça fluxo-volume + reserva ventilatória | `100%,400px` |
| individuais do painel | `ve` `fc` `vo2vco2` `equiv` `vslope` `vevco2` `fcvo2` `r` `pet` | `100%,220px` |

Trio cardiovascular lado a lado:
```html
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px">
  <x-import component-from-global-scope="cpet-chart" panel="o2pulse"   from="./cpet-charts.js" hint-size="100%,300px"></x-import>
  <x-import component-from-global-scope="cpet-chart" panel="vo2wr"     from="./cpet-charts.js" hint-size="100%,300px"></x-import>
  <x-import component-from-global-scope="cpet-chart" panel="fcvo2_big" from="./cpet-charts.js" hint-size="100%,300px"></x-import>
</div>
```

> As curvas são calculadas em JS dentro de `cpet-charts.js` (modelo de rampa
> 0→250 W, LV1≈125 W, LV2≈200 W). Para outro assunto, edite o modelo lá ou
> troque a `<figure>` por outra imagem/SVG.

## 9 · Tabela de referência (com zebra)

```html
<div style="break-inside:avoid">
<table style="width:100%;border-collapse:collapse;margin:8px 0 14px;font-family:'Inter',sans-serif;font-size:12.8px">
  <thead><tr>
    <th style="text-align:left;padding:7px 10px;border-bottom:1.5px solid #1a1a18;font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:.06em;text-transform:uppercase;color:#78776e;font-weight:500">Coluna A</th>
    <th style="text-align:left;padding:7px 10px;border-bottom:1.5px solid #1a1a18;font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:.06em;text-transform:uppercase;color:#78776e;font-weight:500">Coluna B</th>
  </tr></thead>
  <tbody>
    <tr><td style="padding:7px 10px;border-bottom:1px solid #e6e2d8;color:#1a1a18;font-weight:600">Item</td><td style="padding:7px 10px;border-bottom:1px solid #e6e2d8;color:#3a392f">Descrição.</td></tr>
    <tr style="background:#faf8f3"><td style="padding:7px 10px;border-bottom:1px solid #e6e2d8;color:#1a1a18;font-weight:600">Item</td><td style="padding:7px 10px;border-bottom:1px solid #e6e2d8;color:#3a392f">Linha zebra.</td></tr>
  </tbody>
</table>
</div>
```
> Última linha sem `border-bottom`. Cabeçalho mono uppercase; corpo Inter.

## 10 · Fórmula em destaque

```html
<div style="font-family:'JetBrains Mono',monospace;background:#f8f6f2;border:1px solid #e2ded4;padding:12px 14px;font-size:14px;color:#1a1a18;text-align:center;margin:12px 0;break-inside:avoid">V̇O₂ = FC × VS × C(a–v̄)O₂</div>
```

## 11 · Lista-roteiro numerada

```html
<ol style="margin:0;padding:0;list-style:none;font-family:'Inter',sans-serif;font-size:14px;line-height:1.5;color:#26251f">
  <li style="display:flex;gap:14px;padding:9px 0;border-bottom:1px solid #ece9e0"><span style="font-family:'JetBrains Mono',monospace;font-size:12px;color:#b58a12;flex:none;width:22px">01</span><span><strong style="font-weight:600">Passo.</strong> Descrição.</span></li>
</ol>
```

## 12 · Referências / rodapé

```html
<section data-screen-label="Referências" style="margin-top:38px;padding-top:18px;border-top:2px solid #1a1a18;break-inside:avoid">
  <div style="font-family:'JetBrains Mono',monospace;font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:#78776e;margin-bottom:12px">Referências</div>
  <ol style="margin:0;padding-left:20px;font-family:'Inter',sans-serif;font-size:13px;line-height:1.6;color:#3a392f">
    <li style="margin-bottom:8px">Autor. <em>Título.</em> Editora, ano.</li>
  </ol>
</section>
```

---

## Regras de quebra para PDF

- `break-before:page` numa divisória → começa em página nova.
- `break-inside:avoid` em `figure`, cartões e no wrapper `<div>` de cada tabela → não corta no meio.
- `break-after:avoid` no `<header>` de seção → título não fica órfão no fim da página.
- O `doc-page.js` cuida do resto (margens, sem cabeçalho do navegador). Imprima com Cmd/Ctrl+P → Salvar como PDF.

## Exportar

- **PDF**: abrir o `.dc.html`, Cmd/Ctrl+P → Salvar como PDF.
- **HTML offline único**: empacotar o `.dc.html` (inclui `_ds`, `doc-page.js`,
  `cpet-charts.js` embutidos) — foi assim que geramos o `(standalone).html`.
