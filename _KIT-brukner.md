# KIT — série "Ortopedia no Esporte · Brukner & Khan" (resumo do livro)

Cada arquivo `BK-NN-<slug>.dc.html` é um capítulo-resumo (nível INTERMEDIÁRIO) do livro
Brukner & Khan, *Clinical Sports Medicine* (3ª ed.), fiel ao texto real dos capítulos.
Clone o design system do curso; muda só a identidade da série e a lógica clínica.

## Fonte (fidelidade obrigatória)
- Leia (Read) os arquivos de capítulo indicados no seu brief, em:
  `C:\Users\paulo\AppData\Local\Temp\claude\C--Users-paulo-medicina-do-esporte-livros-e-aulas-de-aprendizado\04132b9a-e4d9-4457-a67a-e509838c93bd\scratchpad\bk_chapters\chNN.txt`
- Resuma o que ESTÁ no texto. **Não invente** dados/números; se não estiver na fonte, não afirme.
- Nível intermediário: o cerne clínico, como um profissional experiente que usa o livro de referência — nem raso, nem exaustivo.

## Design system (idêntico ao curso)
- Leia `Modulo-1-sistemas-energeticos.dc.html` (ouro) e `_KIT-modulo.md`. Clone o esqueleto:
  helmet idêntico; `<x-import doc-page size="letter" margin="0.72in">`; capa (grade 3-col + caixa
  de escopo) → sumário → divisória → seções numeradas → referências → rodapé.
- Tokens: cream `#fdfcf9`/`#f8f6f2`, tinta `#1a1a18`/`#26251f`, ouro `#b58a12`, verde `#5b7553`,
  vermelho `#c75146`, azul `#2d4a6b`. Playfair (títulos/numerais), Inter (corpo), JetBrains Mono (rótulos).
- Página Letter RETRATO. SEM imagens externas, SEM `<img>`. Não altere o helmet.

## Identidade da série (diferente do curso cardio)
- Eyebrow da capa: `Clinical Sports Medicine · Brukner & Khan · Capítulo N de 18`.
- Abertura da capa cita quais capítulos do livro o resumo cobre.
- Rodapé: `Ortopedia no Esporte · Resumo de Brukner & Khan · Capítulo N — <título>`.

## Lógica clínica (o diferencial do livro — USE nos capítulos regionais)
Para cada região/quadro: **Visão clínica → Avaliação (história + exame/testes especiais) →
Diagnóstico diferencial ranqueado em COMUM / MENOS COMUM / NÃO PODE PASSAR → Tratamento/reabilitação.**
- Cartão **"NÃO PODE PASSAR"** = estilo vermelho (fundo `#f8f1f0`, borda `#ecdcd9`, eyebrow/topo `#c75146`)
  para diagnósticos que não podem ser perdidos (fratura, luxação, lesão vascular/nervosa, infecção,
  tumor, TVP/TEP, dor referida — atenção à criança/adolescente).

## Blocos obrigatórios por capítulo
- **≥4 figuras SVG ORIGINAIS inline** (esquemas anatômicos, mecanismos de lesão, algoritmos/fluxogramas,
  mapas de dor por localização, linhas do tempo de cicatrização). `viewBox`+`width="100%"`, `<figure break-inside:avoid>`
  + `<figcaption>` mono; "Como interpretar" (verde/vermelho/azul) onde couber.
- **≥2 "Ponto de prova"** (ouro). **≥1 tabela zebra** (ex.: diferencial por localização; testes especiais e o que avaliam; graus de lesão).
- **≥1 quadro/regra em destaque** quando o livro trouxer (ex.: regras de Ottawa, critérios).
- Lista-roteiro final + gancho para o próximo capítulo. Seção **Referências**: `Brukner P, Khan K. Clinical Sports Medicine. 3ª ed. McGraw-Hill; cap. XX–YY.`

## Regras
- pt-BR sóbrio. Feche TODAS as tags e todos os `<svg>`. ~7–9 seções. ~9–12 páginas.
