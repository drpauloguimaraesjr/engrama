# -*- coding: utf-8 -*-
import json, io, html

M = json.load(io.open("_cardio_essencial.json", encoding="utf-8"))

def esc(s): return html.escape(str(s), quote=False)

# ---- legenda: merge/dedupe siglas ----
seen = {}
for m in M:
    for s in m.get("siglas", []):
        k = s["sigla"].strip()
        if k not in seen:
            seen[k] = s["sig"]
leg_rows = ""
for i, (sig, meaning) in enumerate(sorted(seen.items(), key=lambda x: x[0].lower())):
    z = ' class="zebra"' if i % 2 else ''
    leg_rows += '<tr%s><td><strong>%s</strong></td><td>%s</td></tr>' % (z, esc(sig), esc(meaning))

head = ('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>TEME · Cardiopulmonar Essencial — tudo que cai</title>'
        '<link rel="stylesheet" href="clareza.css"></head><body><div class="doc">'
        '<div class="eyebrow">Revisão TEME · Medicina do Esporte cardiopulmonar · Resumo do resumo</div>'
        '<div class="cover-rule"></div>'
        '<h1 class="cover-title">Cardiopulmonar Essencial</h1>'
        '<p class="cover-sub">Os 17 módulos do curso condensados — um resumo por lição, o que mais cai em profundidade e a legenda das siglas.</p>'
        '<p class="lede">Espelho do "Ortopedia Essencial", para o primeiro livro (fisiologia, cardiologia, ergoespirometria, prescrição, doping, emergências e nutrição). Cada módulo traz o card <strong>“O que mais cai”</strong> e os pontos-chave. Fiel ao conteúdo dos seus 17 módulos.</p>')

# ---- legenda section ----
body = ('<section class="section"><div class="sec-head"><div class="sec-num">★</div>'
        '<div class="sec-titles"><div class="sec-eyebrow">Comece por aqui</div>'
        '<h2 class="sec-title">Legenda — siglas e termos (todos os módulos)</h2></div></div>'
        '<table class="data"><thead><tr><th>Sigla / termo</th><th>Significado</th></tr></thead><tbody>'
        + leg_rows + '</tbody></table></section>')

# ---- one section per module ----
for m in M:
    n = m["n"]; tit = esc(m["titulo"])
    body += ('<section class="section"><div class="sec-head"><div class="sec-num">%02d</div>'
             '<div class="sec-titles"><div class="sec-eyebrow">Módulo %d · Cardiopulmonar</div>'
             '<h2 class="sec-title">%s</h2></div></div>' % (n, n, tit))
    body += ('<div class="card card--prova"><div class="k">O que mais cai (aprofundado)</div><p>%s</p></div>'
             % esc(m["ponto_prova"]))
    body += '<ul class="clean" style="margin:12px 0 0;padding-left:20px;line-height:1.62">'
    for b in m["resumo"]:
        body += '<li style="margin-bottom:6px">%s</li>' % esc(b)
    body += '</ul></section>'

refs = ('<div class="refs"><div class="eyebrow" style="margin-bottom:8px">Base</div><ol>'
        '<li>Curso Medicina do Esporte cardiopulmonar — os 17 módulos condensados (McArdle, Wasserman, Ellestad).</li>'
        '<li>Ancorado nas questões de fisiologia/cardiologia das provas de título 2022–2025 e nas questões do sistema.</li>'
        '</ol><div class="foot">Revisão TEME · Cardiopulmonar Essencial · Design Clareza</div></div>')

out = head + body + refs + '</div></body></html>'
io.open("TEME-Revisao-CardioEssencial.clareza.html", "w", encoding="utf-8").write(out)
print("gerado: TEME-Revisao-CardioEssencial.clareza.html", len(out), "bytes ·", len(M), "módulos ·", len(seen), "siglas")
