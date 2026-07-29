# Paulo Guimarães · Design System

> Sistema de design editorial para o portfólio de produtos do Dr. Paulo Guimarães Jr.
> Sóbrio, inspirado em impressos, científico.

## Para quem é

O design system é usado em duas superfícies principais:

| Produto / Superfície | O que é |
|---|---|
| **Paulo Guimarães — System Design** (showcase) | A referência canônica: um showcase em Next.js que cataloga efeitos interativos (shaders WebGL, Framer Motion, reveals em CSS). O próprio layout editorial sidebar-índice-preview **é** a marca. |
| **NutriBuddy** | App de nutrição personalizada por DNA. Usa o glifo **DNA-em-moldura-quadrada** (ícone azul + traço branco) como marca de produto. |

O fio condutor é um layout **editorial, estilo galeria** — itens numerados, numerais serifados grandes, eyebrows em mono, fundos cream quentes com tipografia preta.

## Origem dos arquivos

- **GitHub — `drpauloguimaraesjr/DiretorioSystemDesign`**: codebase Next.js do *Paulo Guimarães · System Design*. Importados `design-system/`, `app/`, `components/`.
  - `tailwind.config.js`, `app/globals.css` (tokens HSL light + dark)
  - `app/page.tsx` (o layout canônico sidebar-índice-preview)
  - `design-system/foundations/{colors,typography,spacing,animations}.ts`
  - `components/NutriBuddyLogo.tsx`, `AnimatedLogoDNA.tsx`, primitivos shadcn
- **`logos/`** (pasta anexada): `nutribuddy-logo.svg`, `nutribuddy-icon.svg`, `nutribuddy-icon-white.svg` + guia de uso.
- **`uploads/animation-dna-data.json`**: Lottie da animação de DNA (25fps, 411 frames).

## Índice deste folder

```
/
├ README.md                  Este arquivo.
├ SKILL.md                   Manifesto de skill (compatível Claude Code).
├ colors_and_type.css        Tokens: cores, tipografia, espaçamento, raios, sombras, motion.
├ assets/
│  ├ logos/                  Marca DNA: logo completo, ícone colorido, ícone branco + variantes cropadas.
│  └ animation-dna-data.json Lottie do DNA.
├ preview/                   Cards HTML que populam a aba Design System.
├ ui_kits/
│  ├ system_design/          Recreation do showcase Paulo Guimarães · System Design.
│  └ nutribuddy/             Recreation do app NutriBuddy.
└ _arquivo/                  Trabalho arquivado (não ativo).
```

---

## CONTENT FUNDAMENTALS

**Voz.** Português (pt-BR), com inglês para termos técnicos (*WebGL*, *shader*, *Framer Motion*). Tom **sóbrio, confiante, editorial** — lê como uma monografia de design, não como marketing. Sem pontos de exclamação, sem "destrave", "eleve", "potencialize".

**Registro.** Terceira pessoa / impessoal. O produto se descreve (*"Showcase de efeitos interativos"*), nunca se dirige a *você*. Listas são factuais.

**Casing.** Title Case para nomes de produto (*NutriBuddy*, *Text Scramble*). Sentence case para descrições. **ALLCAPS apenas em eyebrows mono** (`SISTEMA`, `WEBGL SHADERS`) com `letter-spacing: 0.1em`.

**Numeração é tipográfica.** Todo item de lista recebe um **numeral de dois dígitos zero-padded** (`01`, `02`, … `12`) em **Playfair Display grande** a `muted-foreground/30`. Este é o tique mais forte do sistema.

**Emoji.** Não usar em UI de produto.

---

## VISUAL FOUNDATIONS

### Paleta

Editorial **cream quente, preto-tinta e dourado** — deliberadamente NÃO um palette SaaS típico.

| Token | Hex / HSL | Papel |
|---|---|---|
| `--bg` | `hsl(45 10% 96%)` ≈ `#f5f3ef` | Fundo da página — cream quente |
| `--bg-cream` | `#f8f6f2` | Stage do logo, superfícies de papel |
| `--bg-card` | `#ffffff` | Cards de papel branco sobre cream |
| `--fg` / `--bg-ink` | `#1a1a18` | Tinta editorial quase-preta |
| `--fg-muted` | `hsl(45 5% 45%)` ≈ `#78776e` | Cinza quente body-muted |
| `--border` | `hsl(45 10% 88%)` | Divisórias hairline |
| `--primary` | `hsl(45 80% 55%)` ≈ `#e3b728` | Dourado quente |
| **NutriBuddy** | `#0ea5e9` (sky-500) | Acento de produto específico |

Acentos editoriais opcionais em pequenas proporções: terracotta `#c75146`, sage `#5b7553`, indigo `#2d4a6b`, ocre `#d4a373`, lavanda `#8a6e9e`.

### Tipografia

- **Playfair Display** (serif) — display, títulos, numerais.
- **Inter** (sans) — corpo, labels de UI, botões.
- **JetBrains Mono** (mono) — eyebrows, código, labels de categoria, metadados.

A tri-stack **serif-para-títulos + mono-para-meta + sans-para-corpo** é a impressão digital visual mais reconhecível.

### Espaçamento & raios

Escala rem do Tailwind. **Raios pequenos** — `--radius: 0.5rem` (8px), botões em `md` (6px), chips em `sm` (4px). O showcase usa `rounded-sm` (2px) agressivamente para um feel impresso e crisp.

### Animação

Animações **curtas (150–300ms)** sobre `cubic-bezier(0.4, 0, 0.2, 1)`. Transições de página fazem fade + translate 8–16px. **Sem parallax, sem bounces pesados.**

### Bordas, sombras, elevação

- **Bordas hairline**: 1px, `hsl(45 10% 88%)`.
- **Sombras suaves e baixas** — elevação por bordas + offset, não sombras pesadas.
- **Sombra do logo**: stack de drop-shadow duplo (`0 0 1px` × 2 + `0 4px 6px .3`) para feel impresso.

---

## ICONOGRAPHY

Ícones são **usados com parcimônia**. O sistema é tipograficamente rico o suficiente para dispensar a maioria.

- **`lucide-react`** é a biblioteca instalada. Stroke-based, 24px default, 2px.
- **SVG inline** preferido sobre icon fonts. O glifo NutriBuddy é SVG inline, `fill="currentColor"`.
- **Sem emoji em UI.**

**Marca (em `assets/logos/`):**
- `nutribuddy-logo.svg` — marca completa, 1920×1080.
- `nutribuddy-icon.svg` — tile azul com DNA branco, 446×446.
- `nutribuddy-icon-white.svg` — variante invertida.
- `dna-mark-{black,white,gold,cream}.svg` — variantes cropadas (viewBox justo) para uso direto.

### Substituições / caveats

- **Fontes via Google Fonts CDN.** Se precisar de `.woff2` locais, coloque em `fonts/` e troque o `@import` em `colors_and_type.css`.
