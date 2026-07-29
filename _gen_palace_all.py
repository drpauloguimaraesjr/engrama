# -*- coding: utf-8 -*-
# Monta UM PDF com TODOS os textos do Palácio da Imaginação (microtextos do dono), do sistema inteiro.
import json, io, re, os, subprocess, html as H

BASE = os.path.dirname(os.path.abspath(__file__))
store = json.load(io.open("_store.json", encoding="utf-8"))
if "store" in store and isinstance(store["store"], dict):
    store = store["store"]
pal = json.load(io.open("palacio.json", encoding="utf-8"))
LOCI = pal.get("lugares", [])

def val(k):
    v = store.get(k)
    if isinstance(v, dict): v = v.get("v")
    return (v or "").strip()

def num_ref(ref):
    m = re.match(r'^(?:M|BK|PHSLS-?)0*(\d+)$', ref or "")
    return int(m.group(1)) if m else None

def movel(i):
    if not LOCI: return "%dº lugar" % (i+1)
    l = LOCI[i % len(LOCI)]
    return (l.get("icone", "") + " " + l.get("nome", "") + " · " + str(i+1) + "º lugar").strip()

def keys_for(ala, com):
    """Retorna lista (label_movel, texto) já preenchidos para um cômodo."""
    aid = ala.get("id", "")
    ref = com.get("ref", "")
    pagina = com.get("pagina")
    out = []
    if pagina:  # TEME (um campo por página)
        t = val("pal-ligpag::" + pagina.lower())
        if t: out.append((com["icone"] + " " + com["comodo"], t))
        return out
    n = num_ref(ref)
    if aid == "motor" and n is not None:
        base = "pal-lig::medicina-do-esporte-aprender.html::%d::" % n
    elif aid == "corpo" and n is not None:
        base = "pal-lig::ortopedia-aprender.html::%d::" % n
    elif "phsls" in aid.lower() or (ref or "").upper().startswith("PHSLS"):
        base = "pal-ligmod::phsls-interativo.html::"
    else:
        return out
    i = 0; vazios = 0
    while i < 60 and vazios < 6:
        t = val(base + str(i))
        if t: out.append((movel(i), t)); vazios = 0
        else: vazios += 1
        i += 1
    return out

CSS = ("@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&family=Playfair+Display:wght@500;600;700&display=swap');"
 "@page{size:letter;margin:15mm 14mm}*{-webkit-print-color-adjust:exact;print-color-adjust:exact;box-sizing:border-box}"
 "body{font-family:'Inter',sans-serif;color:#2e2e2b;margin:0;font-size:12.5px;line-height:1.5}"
 ".cover{page-break-after:always;padding-top:120px}"
 ".cover .ey{font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:#b58a12}"
 ".cover h1{font-family:'Playfair Display',serif;font-weight:700;font-size:56px;line-height:1;margin:14px 0 6px;color:#1a1a18}"
 ".cover .sub{font-family:'Playfair Display',serif;font-style:italic;font-size:20px;color:#57564e}"
 ".cover .meta{margin-top:30px;font-family:'JetBrains Mono',monospace;font-size:11px;color:#8a7f6b;line-height:1.9}"
 ".ala{page-break-before:always;border-top:3px solid #c0872e;padding-top:12px;margin:0 0 6px}"
 ".ala .k{font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:#8a5a1e}"
 ".ala h2{font-family:'Playfair Display',serif;font-weight:600;font-size:30px;color:#1a1a18;margin:6px 0 0}"
 ".comodo{break-inside:avoid-page;margin:20px 0 0;padding-top:10px;border-top:1px solid #e7e6e2}"
 ".comodo h3{font-family:'Inter',sans-serif;font-weight:700;font-size:16px;color:#1a1a18;margin:0}"
 ".comodo .mn{font-family:'JetBrains Mono',monospace;font-size:9.5px;color:#9a9a93;margin:2px 0 8px;letter-spacing:.03em}"
 ".mv{break-inside:avoid;margin:0 0 9px;border:1px solid #e6dcc8;border-left:3px solid #c0872e;border-radius:6px;background:#fffdf8;padding:9px 12px}"
 ".mv .lab{font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:.04em;text-transform:uppercase;color:#8a5a1e;margin-bottom:4px}"
 ".mv .tx{font-size:12px;line-height:1.5;white-space:pre-wrap;color:#2e2e2b}"
 ".toc{font-size:12px;line-height:1.7}.toc .t{font-family:'JetBrains Mono',monospace;font-size:10px;color:#8a7f6b}")

alas = pal["alas"]
total_comodos = 0; total_moveis = 0
# monta corpo
body = ""
grand = []
for ala in alas:
    coms = ala.get("comodos") or [c for an in ala.get("andares", []) for c in an["comodos"]]
    ala_blocks = []
    for com in coms:
        items = keys_for(ala, com)
        if items:
            ala_blocks.append((com, items))
    if not ala_blocks: continue
    body += '<div class="ala"><div class="k">%s</div><h2>%s</h2></div>' % (
        H.escape(ala.get("nome", "")), H.escape(ala.get("subtitulo", ala.get("nome", ""))))
    for com, items in ala_blocks:
        total_comodos += 1
        mn = com.get("mnemonica", "") or ""
        body += ('<div class="comodo"><h3>%s %s</h3><div class="mn">%s</div>' %
                 (com.get("icone", ""), H.escape(com.get("comodo", "")),
                  ("Regra da banca: " + H.escape(mn)) if mn else ""))
        for lab, tx in items:
            total_moveis += 1
            body += '<div class="mv"><div class="lab">%s</div><div class="tx">%s</div></div>' % (H.escape(lab), H.escape(tx))
        body += '</div>'

cover = ('<div class="cover"><div class="ey">Palácio da Imaginação · método de loci · sistema completo</div>'
         '<h1>Campos da<br>Imaginação</h1>'
         '<div class="sub">Todos os seus microtextos de memorização — do sistema inteiro, num lugar só</div>'
         '<div class="meta">Dr. Paulo Guimarães · Medicina do Esporte<br>%d cômodos · %d microtextos<br>gerado do Palácio da Memória (nuvem)</div></div>'
         % (total_comodos, total_moveis))

html = "<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'><style>%s</style></head><body>%s%s</body></html>" % (CSS, cover, body)
io.open("Palacio-Textos.html", "w", encoding="utf-8").write(html)
print("cômodos:", total_comodos, "| microtextos:", total_moveis, "| html:", len(html), "bytes")
