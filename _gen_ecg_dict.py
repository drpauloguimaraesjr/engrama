# -*- coding: utf-8 -*-
# Gera o Dicionário de ECG (TEME) — traçados SVG ORIGINAIS + estudo, no design Clareza.
import io

BL = 95          # linha de base
BW = 150         # largura de um batimento "normal"
INK = "#1c1c1a"

def poly(pts, color=INK, w=2):
    s = " ".join("%.1f,%.1f" % (x, y) for x, y in pts)
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"/>' % (s, color, w)

def beat(x, p=11, pr=16, q=3, r=46, s=11, stoff=0, t=13, qw=7, delta=False, tw=18, flat_end=54):
    """Um batimento P-QRS-T começando em x. stoff>0 = supra de ST (para cima). t<0 = T invertida."""
    pts = [(x, BL), (x+8, BL)]
    xx = x+8
    if p != 0:
        pts += [(xx+5, BL-p), (xx+10, BL)]
    xx += 10
    xx += pr
    pts.append((xx, BL))
    if delta:                       # onda delta (WPW): subida lenta antes do R
        pts.append((xx+7, BL-10))
    if q:
        pts.append((xx+3, BL+q)); xx += 3
    pts.append((xx+qw/2.0, BL-r))   # R
    pts.append((xx+qw, BL+s))       # S
    xx += qw
    pts.append((xx+4, BL-stoff))    # ponto J
    xx += 4
    pts.append((xx+12, BL-stoff))   # segmento ST
    xx += 12
    if t != 0:
        pts += [(xx+tw/2.0, BL-t), (xx+tw, BL)]
    xx += tw
    pts.append((x+ (BW if flat_end is None else flat_end)+abs(0), BL)) if False else None
    pts.append((x+BW, BL))          # TP plano até o próximo
    return pts

def strip(beats_pts, width=520, label=None, marks=None):
    grid = ('<defs><pattern id="g" width="13" height="13" patternUnits="userSpaceOnUse">'
            '<path d="M13 0H0V13" fill="none" stroke="#f0d9d3" stroke-width="0.6"/></pattern>'
            '<pattern id="G" width="65" height="65" patternUnits="userSpaceOnUse">'
            '<path d="M65 0H0V65" fill="none" stroke="#e8c4bc" stroke-width="1"/></pattern></defs>')
    body = '<rect x="0" y="0" width="%d" height="130" fill="url(#g)"/><rect x="0" y="0" width="%d" height="130" fill="url(#G)"/>' % (width, width)
    for bp in beats_pts:
        body += poly(bp)
    extra = marks or ""
    return ('<svg viewBox="0 0 %d 130" width="100%%" style="max-width:%dpx;display:block;margin:0 auto;background:#fff" '
            'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="%s">%s%s%s</svg>'
            % (width, width, (label or "traçado de ECG"), grid, body, extra))

def normal_strip(n=3, **kw):
    return [beat(20 + i*BW, **kw) for i in range(n)]

# ---------- entradas do dicionário ----------
E = []  # (grupo, titulo, svg, achado, significado, cor)

# 0. Anatomia
b = beat(40)
lbls = ('<text x="63" y="86" font-size="9" fill="#8a5a1e" font-family="monospace">P</text>'
        '<text x="96" y="40" font-size="9" fill="#8a5a1e" font-family="monospace">R</text>'
        '<text x="90" y="120" font-size="9" fill="#8a5a1e" font-family="monospace">Q  S</text>'
        '<text x="140" y="70" font-size="9" fill="#8a5a1e" font-family="monospace">T</text>'
        '<text x="70" y="112" font-size="8" fill="#3b5bdb" font-family="monospace">PR</text>'
        '<text x="118" y="112" font-size="8" fill="#3b5bdb" font-family="monospace">ST</text>')
E.append(("Anatomia", "A onda normal — P · QRS · T", strip([b], width=260, label="Onda de ECG normal com P, QRS, T", marks=lbls),
          "P = despolarização atrial · QRS = despolarização ventricular · T = repolarização ventricular.",
          "PR normal 120–200 ms · QRS <120 ms · QTc ♂<450/♀<460 ms. As bases de tudo.", "amber"))

# BENIGNOS (atleta)
E.append(("Adaptações benignas do atleta", "Bradicardia sinusal",
          strip([beat(20), beat(20+210), beat(20+420)], width=640, label="Bradicardia sinusal"),
          "Ritmo sinusal (P antes de cada QRS) com FC baixa — batimentos bem espaçados.",
          "Até 80% dos atletas. FC repouso >30 bpm assintomática = normal. <30 sem resposta ao esforço → investigar.", "sage"))

# BAV 1o grau (PR longo)
E.append(("Adaptações benignas do atleta", "BAV de 1º grau",
          strip(normal_strip(3, pr=44), width=520, label="Bloqueio AV de primeiro grau, PR longo"),
          "Todo P conduz, mas o intervalo PR está alongado (>200 ms) — constante.",
          "Comum no atleta (vagal). Encurta no esforço. PR ≥400 ms → investigar.", "sage"))

# Wenckebach (Mobitz I) — PR progressivo + QRS caído
w1 = beat(20, pr=20); w2 = beat(20+150, pr=34); w3 = beat(20+300, pr=50)
# 4o P sem QRS (P sozinho) e reinicia
drop = [(20+450, BL), (20+458, BL), (20+463, BL-11), (20+468, BL), (20+560, BL)]
E.append(("Adaptações benignas do atleta", "Mobitz I (Wenckebach)",
          strip([w1, w2, w3, drop], width=600, label="Wenckebach: PR aumenta até cair um QRS"),
          "PR aumenta progressivamente até um P NÃO conduzir (QRS 'cai'). Depois reinicia.",
          "Noturno/vagal = benigno no atleta; melhora no esforço. Diurno e persistente → investigar.", "sage"))

# Repolarizacao precoce (J point elevation + T alta)
rp = beat(40, stoff=6, t=17)
E.append(("Adaptações benignas do atleta", "Repolarização precoce (ponto J)",
          strip([rp, beat(40+210, stoff=6, t=17)], width=460, label="Repolarização precoce, elevação do ponto J"),
          "Elevação do ponto J com ST côncavo ascendente e T alta/apiculada.",
          "Muito comum no atleta (sobretudo negro). Benigno quando ST côncavo + T positiva. Não confundir com Brugada/STEMI.", "sage"))

# BRD incompleto / completo (rSR')
def rsr_beat(x, wide=True):
    qw = 22 if wide else 12
    pts = [(x, BL), (x+8, BL), (x+13, BL-11), (x+18, BL), (x+34, BL)]  # P + PR
    xx = x+34
    pts += [(xx+3, BL+4), (xx+7, BL-40), (xx+11, BL-4), (xx+15, BL-34), (xx+15+qw*0.5, BL+14), (xx+20+qw, BL)]  # rSR'
    xx = xx+20+qw
    pts += [(xx+14, BL+13), (xx+26, BL)]   # T invertida discreta
    pts.append((x+BW+40, BL))
    return pts
E.append(("Adaptações benignas do atleta", "BRD (bloqueio de ramo direito)",
          strip([rsr_beat(30)], width=300, label="Bloqueio de ramo direito, padrão rSR' em V1"),
          "Padrão rSR' ('orelha de coelho') em V1, S larga em V6.",
          "BRD incompleto (QRS<120) é comum e benigno. Completo com QRS ≥130 ms → TTE ao menos 1×.", "sage"))

# ALARME
# BRE (QRS largo monofasico, T oposta)
def lbbb_beat(x):
    pts = [(x, BL), (x+8, BL), (x+13, BL-10), (x+18, BL), (x+34, BL)]
    xx = x+34
    pts += [(xx+6, BL-20), (xx+16, BL-44), (xx+28, BL-40), (xx+34, BL)]   # QRS largo entalhado
    xx += 34
    pts += [(xx+14, BL+16), (xx+28, BL)]   # T oposta ao QRS
    pts.append((x+BW+50, BL))
    return pts
E.append(("Sinais de alarme (sempre investigar)", "BRE (bloqueio de ramo esquerdo)",
          strip([lbbb_beat(30)], width=320, label="Bloqueio de ramo esquerdo",),
          "QRS largo (≥120 ms), entalhado/monofásico, com T em direção OPOSTA ao QRS.",
          "🔴 NÃO é adaptação ao treino — sempre investigar (MS 10× maior). TTE → CMR mesmo se ECO normal.", "terra"))

# TWI (T invertida)
E.append(("Sinais de alarme (sempre investigar)", "Inversão de onda T (TWI)",
          strip(normal_strip(3, t=-15), width=520, label="Inversão da onda T"),
          "T negativa ≥1 mm em ≥2 derivações contíguas (fora aVR, III, V1).",
          "🔴 LATERAL (V5-V6/I/aVL) = sempre investigar (HCM/ACM). Anterior com J↑+ST convexo pode ser benigna.", "terra"))

# Baixa voltagem
E.append(("Sinais de alarme (sempre investigar)", "Baixa voltagem do QRS",
          strip(normal_strip(3, r=14, s=4, p=5, t=6), width=520, label="Baixa voltagem do QRS"),
          "QRS <0,5 mV em TODAS as derivações dos membros (traçado 'baixinho').",
          "Inespecífico, mas 14–22% na cardiomiopatia arritmogênica (ACM)/fibrose. Investigar com TTE→CMR.", "terra"))

# CANALOPATIAS / ISQUEMIA
# Brugada tipo 1 coved
def brugada1(x):
    pts = [(x, BL), (x+10, BL), (x+14, BL-8), (x+20, BL), (x+40, BL)]
    xx = x+40
    pts += [(xx+3, BL+4), (xx+7, BL-44), (xx+10, BL-30)]   # r + J alto
    pts += [(xx+40, BL+4), (xx+56, BL+18)]                 # ST descendente -> T negativa (coved)
    pts.append((x+BW+30, BL))
    return pts
E.append(("Canalopatias e isquemia", "Brugada tipo 1 (coved)",
          strip([brugada1(30)], width=320, label="Brugada tipo 1 coved"),
          "Ponto J ≥2 mm + ST DESCENDENTE ('coved') + T negativa em V1-V2.",
          "🔴 Único padrão DIAGNÓSTICO — investigar sempre. Pôr V1-V2 no 2º/3º EIC pode desmascarar.", "terra"))
# Brugada 2/3 saddle
def brugada23(x):
    pts = [(x, BL), (x+10, BL), (x+14, BL-8), (x+20, BL), (x+40, BL)]
    xx = x+40
    pts += [(xx+3, BL+4), (xx+7, BL-44), (xx+12, BL-16)]   # r + J
    pts += [(xx+26, BL-4), (xx+40, BL-16), (xx+56, BL-8)]  # ST em sela + T positiva/bifásica
    pts.append((x+BW+30, BL))
    return pts
E.append(("Canalopatias e isquemia", "Brugada tipo 2/3 (saddle)",
          strip([brugada23(30)], width=320, label="Brugada tipo 2/3 saddle"),
          "Ponto J ≥2 mm + ST em SELA ('saddle') + T positiva/bifásica.",
          "NÃO diagnóstico. Tentar desmascarar tipo 1 com derivações altas.", "amber"))
# QT longo
E.append(("Canalopatias e isquemia", "QT longo",
          strip([beat(40, tw=30, t=13, flat_end=None), beat(40+240, tw=30, t=13)], width=520, label="QT longo, T afastada"),
          "Intervalo QT prolongado — a onda T fica 'longe' do QRS.",
          "🔴 Suspeita: QTc ♂≥470 / ♀≥480 ms. Diagnóstico ≥480 ms ou Schwartz>3. Risco de torsades.", "terra"))
# WPW (PR curto + delta)
E.append(("Canalopatias e isquemia", "Wolff-Parkinson-White (WPW)",
          strip(normal_strip(3, pr=4, delta=True), width=520, label="WPW: PR curto e onda delta"),
          "PR curto (<120 ms) + onda DELTA (subida lenta do QRS) → pré-excitação.",
          "Via acessória. Risco de taquiarritmia/MS. PR curto SEM delta e assintomático = benigno.", "terra"))
# PVC (extrassistole ventricular larga entre normais)
def pvc_beat(x):
    pts = [(x, BL)]
    pts += [(x+10, BL-24), (x+26, BL-48), (x+44, BL+36), (x+60, BL)]  # QRS largo bizarro, sem P
    pts += [(x+78, BL+18), (x+96, BL)]                                # T oposta
    pts.append((x+BW, BL))
    return pts
E.append(("Canalopatias e isquemia", "Extrassístole ventricular (PVC)",
          strip([beat(20), pvc_beat(20+150), beat(20+300)], width=520, label="Extrassístole ventricular isolada"),
          "Batimento largo e precoce, sem P, com T oposta — surge entre batimentos normais.",
          "Morfologia > carga. Fascicular (QRS<130) = benigna. RBBB largo+eixo superior, R-on-T, não suprime no esforço = alto risco.", "amber"))
# Supra de ST
E.append(("Canalopatias e isquemia", "Supradesnível de ST (STEMI)",
          strip(normal_strip(3, stoff=16, t=8), width=520, label="Supradesnivelamento de ST"),
          "ST elevado (convexo) acima da linha de base — lesão transmural aguda.",
          "🔴 Emergência (IAM). Diferenciar da repolarização precoce (côncava, atleta jovem, sem dor).", "terra"))
# Infra de ST
def infra_beat(x):
    pts = [(x, BL), (x+8, BL), (x+13, BL-11), (x+18, BL), (x+34, BL)]
    xx = x+34
    pts += [(xx+3, BL+3), (xx+7, BL-46), (xx+11, BL+11), (xx+15, BL)]
    pts += [(xx+19, BL+12), (xx+34, BL+12)]     # ST DEPRIMIDO horizontal
    xx += 34
    pts += [(xx+14, BL-2), (xx+26, BL)]
    pts.append((x+BW, BL))
    return pts
E.append(("Canalopatias e isquemia", "Infradesnível de ST (isquemia)",
          strip([infra_beat(20), infra_beat(20+150), infra_beat(20+300)], width=520, label="Infradesnivelamento de ST"),
          "ST deprimido. HORIZONTAL ou descendente ≥1 mm = isquemia.",
          "🔴 Ascendente rápido NÃO conta (falso-positivo no esforço). Horizontal/descendente = critério válido.", "terra"))
# Onda J / Osborn (hipotermia)
def osborn(x):
    pts = [(x, BL), (x+8, BL), (x+13, BL-10), (x+18, BL), (x+34, BL)]
    xx = x+34
    pts += [(xx+3, BL+3), (xx+7, BL-44), (xx+11, BL+8), (xx+14, BL-16), (xx+18, BL-14), (xx+22, BL)]  # onda J (Osborn) no fim do QRS
    xx += 22
    pts += [(xx+14, BL-11), (xx+28, BL)]
    pts.append((x+BW, BL))
    return pts
E.append(("Canalopatias e isquemia", "Onda J de Osborn",
          strip([osborn(20), osborn(20+150), osborn(20+300)], width=520, label="Onda J de Osborn"),
          "Deflexão positiva no fim do QRS (junção J) — 'corcova'.",
          "Clássica da HIPOTERMIA (também hipercalcemia). Cai como 'pegadinha' vs Brugada.", "amber"))
# Fibrilacao atrial (irregular, sem P, baseline fibrilatoria)
def af_strip():
    import math
    pts=[]
    # baseline fibrilatória ondulada
    base=[]
    x=10
    while x<520:
        base.append((x, BL + (3 if (x//7)%2 else -3)))
        x+=7
    # QRS irregulares (sem P)
    xs=[70, 190, 250, 360, 470]
    qrs=[]
    for xi in xs:
        qrs += [(xi, BL), (xi+3, BL+4), (xi+7, BL-42), (xi+11, BL+8), (xi+15, BL), (xi+28, BL-11), (xi+40, BL)]
    return strip([base, qrs], width=520, label="Fibrilação atrial")
E.append(("Canalopatias e isquemia", "Fibrilação atrial",
          af_strip(),
          "SEM onda P; linha de base fibrilatória; QRS irregularmente irregulares.",
          "No jovem/atleta pode indicar via acessória, tireoide, álcool. Investigar 1º episódio.", "amber"))
# TV (wide, fast, monomorphic)
def tv_strip():
    pts=[]
    x=20
    while x<510:
        pts += [(x, BL), (x+8, BL-40), (x+20, BL+30), (x+34, BL)]
        x+=44
    return strip([pts], width=520, label="Taquicardia ventricular")
E.append(("Canalopatias e isquemia", "Taquicardia ventricular",
          tv_strip(),
          "QRS largos, rápidos e monomórficos, sem P — 'pente' largo e regular.",
          "🔴 Ritmo associado à morte súbita no atleta. Emergência.", "terra"))

# SOBRECARGAS E OUTROS RITMOS
# HVE (Sokolow) — R muito alta
E.append(("Sobrecargas e outros ritmos", "Hipertrofia de VE (critério de Sokolow)",
          strip(normal_strip(3, r=68, s=6, t=-9), width=520, label="Hipertrofia ventricular esquerda, QRS de alta voltagem"),
          "QRS de voltagem alta. Sokolow-Lyon: S(V1) + R(V5/V6) > 35 mm.",
          "No atleta, alta voltagem ISOLADA é comum e benigna. Preocupa se vier com TWI, ondas Q ou átrio esquerdo aumentado.", "amber"))
# Flutter atrial — dente de serra
def flutter_strip():
    saw=[]; x=10
    while x<520:
        saw += [(x, BL+10), (x+9, BL-10)]
        x+=9
    qrs=[]
    for xi in (110, 250, 390, 500):
        qrs += [(xi, BL), (xi+4, BL-34), (xi+9, BL+10), (xi+14, BL)]
    return strip([saw, qrs], width=520, label="Flutter atrial em dente de serra")
E.append(("Sobrecargas e outros ritmos", "Flutter atrial",
          flutter_strip(),
          "Ondas F em 'dente de serra' (~300/min), QRS conduzido (ex.: 2:1 → 150 bpm).",
          "FC ~150 fixa? Suspeitar de flutter 2:1. Manobra vagal/adenosina 'abre' as ondas F.", "amber"))
# TSV (SVT) — QRS estreito, rápido, regular
def svt_strip():
    pts=[]; x=16
    while x<510:
        pts += [(x, BL), (x+4, BL-40), (x+9, BL+8), (x+14, BL), (x+26, BL-9), (x+38, BL)]
        x+=42
    return strip([pts], width=520, label="Taquicardia supraventricular")
E.append(("Sobrecargas e outros ritmos", "Taquicardia supraventricular (TSV)",
          svt_strip(),
          "QRS ESTREITO, muito rápido e regular; P geralmente não visível.",
          "Reentrada nodal/via acessória. Adenosina reverte. QRS estreito = supraventricular (diferencia de TV).", "amber"))
# Pericardite — supra difuso côncavo + infra de PR
def peri_beat(x):
    pts = [(x, BL), (x+8, BL), (x+13, BL-10), (x+18, BL+5)]      # P + infra de PR
    xx = x+18
    pts += [(xx+16, BL+5), (xx+19, BL+3), (xx+23, BL-44), (xx+27, BL+6), (xx+31, BL-8)]  # PR deprimido -> QRS -> J
    xx += 31
    pts += [(xx+14, BL-8), (xx+22, BL-14), (xx+34, BL)]          # ST supra CÔNCAVO + T
    pts.append((x+BW, BL))
    return pts
E.append(("Sobrecargas e outros ritmos", "Pericardite aguda",
          strip([peri_beat(20), peri_beat(20+150), peri_beat(20+300)], width=520, label="Pericardite: supra de ST difuso côncavo e infra de PR"),
          "Supra de ST DIFUSO e CÔNCAVO + infra do segmento PR. Sem imagem em espelho.",
          "Difuso + côncavo + PR deprimido = pericardite (não IAM, que é localizado, convexo, com espelho).", "amber"))
# Extrassístole atrial (PAC) — P precoce diferente
def pac_strip():
    b1=beat(20); b3=beat(20+300)
    # batimento 2 precoce com P diferente
    x=20+150
    pac=[(x,BL),(x+6,BL-16),(x+11,BL),(x+22,BL),(x+25,BL+3),(x+29,BL-44),(x+33,BL+10),(x+37,BL),(x+52,BL-12),(x+66,BL),(x+BW,BL)]
    return strip([b1, pac, b3], width=520, label="Extrassístole supraventricular")
E.append(("Sobrecargas e outros ritmos", "Extrassístole supraventricular",
          pac_strip(),
          "Batimento precoce com onda P de morfologia DIFERENTE, mas QRS ESTREITO (normal).",
          "QRS estreito = origem supraventricular (benigna). Contrasta com a PVC (QRS largo, sem P).", "sage"))

# ---------- monta HTML ----------
COLORS = {"amber": "card--prova", "sage": "card--interp", "terra": "card--warn"}
groups = []
seen = []
for g, *_ in E:
    if g not in seen:
        seen.append(g)
secs = ""
GN = 0
for g in seen:
    GN += 1
    items = [e for e in E if e[0] == g]
    body = ""
    for (_, titulo, svg, achado, sig, cor) in items:
        body += ('<div class="card %s" style="break-inside:avoid;margin:0 0 14px">'
                 '<div class="k">%s</div>'
                 '<figure style="margin:8px 0;background:#fff;border:1px solid #e7e6e2;padding:8px">%s</figure>'
                 '<p style="margin:6px 0 0;font-size:13.5px;line-height:1.55"><strong>Traçado:</strong> %s</p>'
                 '<p style="margin:4px 0 0;font-size:13px;line-height:1.5;color:#57564e"><strong>Prova:</strong> %s</p>'
                 '</div>') % (COLORS[cor], titulo, svg, achado, sig)
    secs += ('<section class="section"><div class="sec-head"><div class="sec-num">%02d</div><div class="sec-titles">'
             '<div class="sec-eyebrow">Dicionário · traçados</div><h2 class="sec-title">%s</h2></div></div>%s</section>' % (GN, g, body))

HTML = ('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>TEME · Dicionário de ECG — traçados e estudo</title>'
        '<link rel="stylesheet" href="clareza.css"></head><body><div class="doc">'
        '<div class="eyebrow">Arquivos · Cardiologia do esporte · Referência visual</div>'
        '<div class="cover-rule"></div>'
        '<h1 class="cover-title">Dicionário de ECG</h1>'
        '<div class="cover-sub">Os traçados que caem na prova — desenho + o que significa + a pegadinha</div>'
        '<p class="lede">Uma referência visual rápida: cada padrão de ECG com um <strong>traçado esquemático</strong> (desenho original nosso, não são imagens de livro) e duas linhas — o que ver e o que a banca cobra. Casa com a revisão <em>ECG anormal no atleta</em> (consenso EAPC) e a <em>Morte Súbita</em>.</p>'
        '<div class="chips"><span class="chip chip--ok">Referência de consulta</span>'
        '<span class="chip chip--muted">Traçados originais · Clareza</span></div>'
        + secs +
        '<div class="refs"><div class="eyebrow" style="margin-bottom:8px">Nota</div>'
        '<ol><li>Todos os traçados são <strong>esquemas originais</strong> deste material (SVG), feitos para estudo — não reproduzem ECGs de livros/artigos.</li>'
        '<li>Baseado nos critérios do consenso EAPC/ESC de ECG no atleta e nas recomendações internacionais de interpretação.</li></ol>'
        '<div class="foot">Arquivos · Dicionário de ECG · traçados originais · Design Clareza</div></div>'
        '</div>'
        '<script src="/ask.js" defer></script><script src="/theme.js" defer></script>'
        '<script src="/logout.js" defer></script><script src="/guestui.js" defer></script>'
        '<script src="/palsync.js" defer></script><script src="/pomodoro.js" defer></script>'
        '<script src="/annotations.js" defer></script><script src="/palacio.js" defer></script>'
        '</body></html>')

io.open("ECG-Dicionario.html", "w", encoding="utf-8").write(HTML)
print("ECG-Dicionario.html:", len(HTML), "bytes ·", len(E), "entradas")
