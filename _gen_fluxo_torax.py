# -*- coding: utf-8 -*-
import io

W, H = 1480, 1030
RED, BLU, GRN, GLD, PUR, INK, MUT = "#c2453a", "#2f6f8f", "#3f7d5f", "#b3841f", "#8a4b8f", "#141412", "#6a6a62"

def box(x, y, w, h, fill, stroke, rx=8, sw=1.6, dash=""):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" stroke="%s" stroke-width="%g"%s/>' % (x, y, w, h, rx, fill, stroke, sw, d)

def txt(x, y, s, size=15, fill=INK, weight="400", anchor="middle", ff="Inter", ls="0", style=""):
    return '<text x="%g" y="%g" font-family="%s,system-ui,sans-serif" font-size="%g" fill="%s" font-weight="%s" text-anchor="%s" letter-spacing="%s" %s>%s</text>' % (x, y, ff, size, fill, weight, anchor, ls, style, s)

def lines(x, y, arr, size=14, fill=INK, weight="400", anchor="middle", lh=17, ff="Inter"):
    o = ""
    for i, s in enumerate(arr):
        o += txt(x, y + i * lh, s, size, fill, weight, anchor, ff)
    return o

def conn(x1, y1, x2, y2, color=MUT, sw=2, arrow=True):
    o = '<path d="M %g %g L %g %g" stroke="%s" stroke-width="%g" fill="none" marker-end="url(#a)"/>' % (x1, y1, x2, y2, color, sw)
    return o

def elbow(x1, y1, x2, y2, color=MUT, sw=2):
    my = (y1 + y2) / 2
    return '<path d="M %g %g V %g H %g V %g" stroke="%s" stroke-width="%g" fill="none" marker-end="url(#a)"/>' % (x1, y1, my, x2, y2, color, sw)

S = []
S.append('<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker></defs>' % MUT)
S.append('<rect width="%g" height="%g" fill="#fff"/>' % (W, H))

# ---------- cabeçalho ----------
S.append(txt(40, 40, "TEME 2026 &#183; PHSLS / ATLS &#183; raciocínio clínico", 13, MUT, "600", "start", "JetBrains Mono", "1.6"))
S.append(txt(40, 76, "Trauma torácico no atleta — fluxograma diagnóstico", 32, INK, "800", "start", "Playfair Display"))
S.append(txt(W - 40, 46, "a pergunta-chave é sempre a MESMA:", 13, MUT, "400", "end", "JetBrains Mono"))
S.append(txt(W - 40, 68, "olhe a JUGULAR &#183; PERCUTA &#183; AUSCULTE", 15, RED, "700", "end", "JetBrains Mono"))
S.append('<line x1="40" y1="92" x2="%g" y2="92" stroke="%s" stroke-width="3"/>' % (W - 40, INK))

# ---------- faixa XABCDE ----------
y0 = 108
S.append(txt(40, y0 + 24, "1&#186;", 15, MUT, "700", "start", "JetBrains Mono"))
etapas = [("X", "hemorragia\nexsanguinante", RED), ("A", "via aérea +\ncervical", "#a06a2c"),
          ("B", "PERCUTA e\nAUSCULTE", RED), ("C", "pulso, TEC\ne a PELE", BLU),
          ("D", "Glasgow\ne pupilas", PUR), ("E", "expõe, evita\nhipotermia", GRN)]
bx, bw, gap = 92, 196, 20
for i, (L, sub, col) in enumerate(etapas):
    x = bx + i * (bw + gap)
    forte = L in ("B", "X")
    S.append(box(x, y0, bw, 62, "#fbeeec" if forte else "#faf8f2", col, 8, 2.4 if forte else 1.4))
    S.append(txt(x + 26, y0 + 40, L, 26, col, "800", "middle", "Playfair Display"))
    for j, ln in enumerate(sub.split("\n")):
        S.append(txt(x + 52, y0 + 26 + j * 16, ln, 12.5, INK if forte else MUT, "700" if forte else "500", "start"))
    if i < 5:
        S.append('<path d="M %g %g L %g %g" stroke="%s" stroke-width="2" marker-end="url(#a)"/>' % (x + bw + 2, y0 + 31, x + bw + gap - 4, y0 + 31, MUT))
S.append(txt(W - 40, y0 + 84, "&#9888; nunca trate o achado chamativo (fratura) antes de completar o ABCDE — é a falha crítica n&#186;1", 13, RED, "700", "end"))

# ---------- pergunta-chave ----------
yq = 216
S.append(box(W/2 - 300, yq, 600, 58, "#141412", "#141412", 10, 0))
S.append(txt(W/2, yq + 25, "No B e no C, faça SEMPRE as três:", 14, "#cfcabb", "600"))
S.append(txt(W/2, yq + 47, "1. olhe a JUGULAR&#8195;2. PERCUTA&#8195;3. AUSCULTE", 18, "#fff", "800"))

# ---------- fork jugular ----------
yj = 306
S.append(txt(W/2, yj + 4, "como está a JUGULAR?", 16, INK, "800"))
S.append('<path d="M %g %g V %g" stroke="%s" stroke-width="2"/>' % (W/2, yq + 58, yj - 16, MUT))

yb = 340
LX, RX = 375, 1105
S.append('<path d="M %g %g V %g H %g V %g" stroke="%s" stroke-width="2.5" fill="none" marker-end="url(#a)"/>' % (W/2, yj + 14, yj + 26, LX, yb - 2, RED))
S.append('<path d="M %g %g V %g H %g V %g" stroke="%s" stroke-width="2.5" fill="none" marker-end="url(#a)"/>' % (W/2, yj + 14, yj + 26, RX, yb - 2, BLU))

S.append(box(LX - 190, yb, 380, 48, "#fbeeec", RED, 8, 2.4))
S.append(txt(LX, yb + 31, "ESTUFADA / turgida", 21, RED, "800"))
S.append(txt(LX, yb + 68, "o sangue não CONSEGUE VOLTAR ao coração", 13, MUT, "600"))

S.append(box(RX - 190, yb, 380, 48, "#eaf2f6", BLU, 8, 2.4))
S.append(txt(RX, yb + 31, "COLABADA / vazia", 21, BLU, "800"))
S.append(txt(RX, yb + 68, "está FALTANDO volume — está sangrando", 13, MUT, "600"))

# ---------- nível 2 ----------
y2 = 432
c = [
 (185, "PERCUSSÃO", "TIMPANISMO", "ausculta: MV ABOLIDO", RED),
 (565, "AUSCULTA", "MV NORMAL", "bulhas ABAFADAS", PUR),
 (915, "PERCUSSÃO", "MACICEZ", "ausculta: MV ABOLIDO", GLD),
 (1270, "PELE / MV", "MV normal", "olhe a PELE", GRN),
]
for (x, cab, dest, sub, col) in c:
    orig = LX if x < 700 else RX
    S.append('<path d="M %g %g V %g H %g V %g" stroke="%s" stroke-width="2" fill="none" marker-end="url(#a)"/>' % (orig, yb + 78, yb + 96, x, y2 - 2, col))
    S.append(box(x - 168, y2, 336, 62, "#fff", col, 8, 1.8))
    S.append(txt(x, y2 + 17, cab, 11, MUT, "700", "middle", "JetBrains Mono", "1.2"))
    S.append(txt(x, y2 + 39, dest, 18, col, "800"))
    S.append(txt(x, y2 + 55, sub, 12.5, INK, "600"))

# ---------- diagnósticos ----------
y3 = 546
dx = [
 (185, "PNEUMOTÓRAX", "HIPERTENSIVO", RED, "#fbeeec"),
 (565, "TAMPONAMENTO", "CARDÍACO", PUR, "#f5edf6"),
 (915, "HEMOTÓRAX", "MACIÇO", GLD, "#faf3e3"),
]
for (x, l1, l2, col, bg) in dx:
    S.append('<path d="M %g %g V %g" stroke="%s" stroke-width="2.5" marker-end="url(#a)"/>' % (x, y2 + 64, y3 - 4, col))
    S.append(box(x - 168, y3, 336, 62, bg, col, 8, 2.8))
    S.append(txt(x, y3 + 26, l1, 17, col, "800"))
    S.append(txt(x, y3 + 48, l2, 19, col, "800"))

# pele → 2 saídas
S.append('<path d="M %g %g V %g H %g V %g" stroke="%s" stroke-width="2" fill="none" marker-end="url(#a)"/>' % (1270, y2 + 64, y2 + 78, 1195, y3 - 4, GRN))
S.append('<path d="M %g %g V %g H %g V %g" stroke="%s" stroke-width="2" fill="none" marker-end="url(#a)"/>' % (1270, y2 + 64, y2 + 78, 1370, y3 - 4, GRN))
S.append(box(1195 - 92, y3, 184, 62, "#eef4ef", GRN, 8, 2.2))
S.append(txt(1195, y3 + 20, "pele FRIA e ÚMIDA", 11.5, INK, "700"))
S.append(txt(1195, y3 + 36, "taquicárdico", 11.5, MUT, "600"))
S.append(txt(1195, y3 + 54, "HIPOVOLÊMICO", 15, GRN, "800"))
S.append(box(1370 - 92, y3, 184, 62, "#eef4ef", GRN, 8, 2.2))
S.append(txt(1370, y3 + 20, "pele SECA e QUENTE", 11.5, INK, "700"))
S.append(txt(1370, y3 + 36, "BRADICÁRDICO", 11.5, RED, "700"))
S.append(txt(1370, y3 + 54, "NEUROGÊNICO", 15, GRN, "800"))

# ---------- condutas ----------
y4 = 650
S.append(txt(40, y4 + 22, "CONDUTA", 12, MUT, "700", "start", "JetBrains Mono", "1.6"))
cond = [
 (185, RED, ["Agulha JÁ, sem imagem", "4&#186;–5&#186; EIC, linha axilar ant.", "borda SUPERIOR da costela inf.", "&#8594; DRENO em selo d'água"]),
 (565, PUR, ["Pericardiocentese", "(ou toracotomia)", "volume enquanto isso", "&#8594; centro cirúrgico"]),
 (915, GLD, ["DRENO de tórax", "+ VOLUME / sangue", "&gt;1.500 mL de imediato ou", "&gt;200 mL/h &#8594; toracotomia"]),
 (1195, GRN, ["Controle do foco:", "tórax, abdome, pelve,", "ossos longos, externo", "+ volume / hemoderivado"]),
 (1370, GRN, ["Imobiliza a coluna", "volume + VASOPRESSOR", "(não responde só a volume)", "atropina se bradi"]),
]
for (x, col, arr) in cond:
    w = 336 if x < 1100 else 184
    S.append('<path d="M %g %g V %g" stroke="%s" stroke-width="2" marker-end="url(#a)"/>' % (x, y3 + 62, y4 - 4, col))
    S.append(box(x - w/2, y4, w, 78, "#faf8f2", col, 8, 1.4))
    fs = 12.5 if x < 1100 else 10.5
    for j, ln in enumerate(arr):
        S.append(txt(x, y4 + 20 + j * 15.5, ln, fs, INK if j == 0 else MUT, "700" if j == 0 else "500"))

# ---------- ramo lateral: pneumo aberto ----------
ya = 760
S.append(box(40, ya, 470, 96, "#fff7ed", "#a06a2c", 8, 2, "6 4"))
S.append(txt(58, ya + 24, "&#9888; ATALHO — vale a qualquer momento", 12, "#a06a2c", "800", "start", "JetBrains Mono"))
S.append(txt(58, ya + 46, "Viu ferida SOPRANTE no tórax?", 15, INK, "800", "start"))
S.append(txt(58, ya + 66, "&#8594; PNEUMOTÓRAX ABERTO &#8594; curativo de 3 pontas (valvular)", 13, INK, "600", "start"))
S.append(txt(58, ya + 84, "Ocluir os 4 lados converte em HIPERTENSIVO.", 12.5, RED, "700", "start"))

# ---------- regra de ouro ----------
S.append(box(540, ya, 560, 96, "#141412", "#141412", 8, 0))
S.append(txt(560, ya + 26, "A REGRA DOS 3 DEDOS", 13, GLD, "800", "start", "JetBrains Mono", "1.4"))
reg = [("Jugular CHEIA + TIMPANISMO + MV abolido", "pneumotórax hipertensivo"),
       ("Jugular CHEIA + MV NORMAL + bulha abafada", "tamponamento (Beck)"),
       ("Jugular VAZIA + MACICEZ + MV abolido", "hemotórax maciço")]
for j, (a, b) in enumerate(reg):
    S.append(txt(560, ya + 48 + j * 17, a, 11.5, "#cfcabb", "500", "start"))
    S.append(txt(1082, ya + 48 + j * 17, "= " + b, 11.5, "#fff", "700", "end"))

# ---------- fecho ----------
S.append(box(1130, ya, 310, 96, "#eef4ef", GRN, 8, 2))
S.append(txt(1285, ya + 26, "DEPOIS DE TODA INTERVENÇÃO", 11, GRN, "800", "middle", "JetBrains Mono"))
S.append(txt(1285, ya + 52, "REAVALIE O ABCDE", 20, GRN, "800"))
S.append(txt(1285, ya + 76, "e verbalize que está reavaliando", 12, MUT, "600"))

S.append(txt(40, H - 22, "TEME 2026 &#183; fluxograma de raciocínio clínico &#183; base ATLS / PHSLS &#183; material de estudo pessoal — não substitui julgamento clínico", 11.5, MUT, "400", "start", "JetBrains Mono"))

SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %g %g" width="%g" height="%g">%s</svg>' % (W, H, W, H, "".join(S))

HTML = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@600;700;800&display=swap" rel="stylesheet">
<title>Fluxograma — trauma torácico no atleta</title>
<style>@page{size:A3 landscape;margin:6mm}*{margin:0;padding:0}body{background:#fff}svg{width:100%;height:auto;display:block}</style>
</head><body>__SVG__</body></html>"""
io.open("_fluxo_torax.html", "w", encoding="utf-8").write(HTML.replace("__SVG__", SVG))
print("ok")
