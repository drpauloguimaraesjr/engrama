# -*- coding: utf-8 -*-
import json, io, re, html

SRC = r'C:\Users\paulo\AppData\Local\Temp\claude\C--Users-paulo-medicina-do-esporte-livros-e-aulas-de-aprendizado\04132b9a-e4d9-4457-a67a-e509838c93bd\tasks\wwa8e412k.output'
R = json.load(io.open(SRC, encoding='utf-8'))['result']

# ---------- correções verificadas pelos agentes adversariais ----------
def corrigir(orto):
    n = 0
    for reg in orto:
        for t in reg['testes']:
            nm = t['nome'].lower()
            if 'distra' in nm and 'sacroil' in reg['regiao'].lower() + t['estrutura'].lower():
                if 'posterior' in t['estrutura'].lower():
                    t['estrutura'] = 'Ligamentos sacroilíacos anteriores / articulação sacroilíaca'; n += 1
            if 'eleva' in nm and 'extensor' in t.get('estrutura','').lower():
                if t.get('perola') and 'patela' in t['perola'].lower():
                    t['perola'] = 'Patela ALTA = ruptura do tendão PATELAR · patela BAIXA = ruptura do tendão do QUADRÍCEPS.'; n += 1
            if 'metatars' in nm and t.get('perola') and 'dancer' in t['perola'].lower():
                t['perola'] = "Zona 2 (Jones verdadeira) = alto risco de pseudartrose. Avulsão da tuberosidade (zona 1) é a pseudo-Jones."; n += 1
    return n

print('correções aplicadas:', corrigir(R['orto']))

ORD = {'alta': 0, 'media': 1, 'baixa': 2}
CORES = {
 'Ombro': '#8a4b8f', 'Cotovelo': '#b5623a', 'Punho e mão': '#3f7d5f',
 'Quadril e pelve': '#2f6f8f', 'Joelho': '#2f6f8f', 'Tornozelo e Pé': '#b5623a',
}
def cor(reg):
    for k, v in CORES.items():
        if k.lower()[:6] in reg.lower(): return v
    return '#5a6b7a'

def esc(s):
    return html.escape(s or '', quote=False)

CSS = """
  @page{ size: A3 landscape; margin: 8mm; }
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#141412;--body:#2b2b28;--mut:#6a6a62;--line:#ded7c7;--paper:#fbf9f4;--red:#c2453a;--gold:#b3841f}
  html,body{background:#fff;font-family:'Inter',system-ui,sans-serif;color:var(--body);font-size:8.2px;line-height:1.28}
  .head{display:flex;align-items:baseline;gap:12px;border-bottom:3px solid var(--ink);padding-bottom:4px;margin-bottom:7px}
  .head .em{font-size:24px;line-height:1}
  .head h1{font-family:'Playfair Display',Georgia,serif;font-size:23px;font-weight:800;color:var(--ink);line-height:1}
  .head .kick{font-family:'JetBrains Mono',monospace;font-size:8px;letter-spacing:.13em;text-transform:uppercase;color:var(--mut)}
  .head .tag{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:7.6px;color:var(--mut);text-align:right;line-height:1.4}
  h2.reg{font-family:'Playfair Display',Georgia,serif;font-size:16px;font-weight:800;color:#fff;background:var(--c);
         padding:3px 10px;border-radius:4px;margin:9px 0 5px;break-after:avoid;page-break-after:avoid}
  h2.reg span{font-family:'JetBrains Mono',monospace;font-size:8.5px;font-weight:600;opacity:.85;margin-left:8px;letter-spacing:.04em}
  table.t{width:100%;border-collapse:collapse;table-layout:fixed;margin-bottom:4px}
  table.t thead th{background:#141412;color:#fff;font-family:'JetBrains Mono',monospace;font-size:7.2px;
    text-transform:uppercase;letter-spacing:.03em;padding:3px 5px;text-align:left;font-weight:600}
  table.t thead{display:table-header-group}
  table.t th:nth-child(1){width:15%} table.t th:nth-child(2){width:14%}
  table.t th:nth-child(3){width:30%} table.t th:nth-child(4){width:19%} table.t th:nth-child(5){width:22%}
  table.t td{border-bottom:1px solid #e8e2d5;padding:2.6px 5px;vertical-align:top}
  table.t tr{page-break-inside:avoid;break-inside:avoid}
  table.t tr.alta td{background:#fdf7e8}
  td.nm{font-weight:700;color:var(--ink)}
  td.nm .st{color:var(--gold)}
  td.es{color:var(--mut)}
  td.po{color:#8a3a2e}
  td.pe{color:var(--mut);font-style:italic}
  .foot{font-family:'JetBrains Mono',monospace;font-size:7.4px;color:var(--mut);margin-top:6px;border-top:1px solid var(--line);padding-top:5px}
"""

# ============ 1) SEMIOLOGIA ORTOPÉDICA ============
blocos = []
tot = 0
for reg in R['orto']:
    ts = sorted(reg['testes'], key=lambda t: (ORD.get(t.get('prova','baixa'), 3), t['nome']))
    tot += len(ts)
    c = cor(reg['regiao'])
    nalta = sum(1 for t in ts if t.get('prova') == 'alta')
    rows = ""
    for t in ts:
        star = '<span class="st">&#9733;</span> ' if t.get('prova') == 'alta' else ''
        cls = ' class="alta"' if t.get('prova') == 'alta' else ''
        rows += ('<tr%s><td class="nm">%s%s</td><td class="es">%s</td><td>%s</td><td class="po">%s</td><td class="pe">%s</td></tr>'
                 % (cls, star, esc(t['nome']), esc(t['estrutura']), esc(t['tecnica']), esc(t['positivo']), esc(t.get('perola',''))))
    blocos.append(
        '<h2 class="reg" style="--c:%s">%s<span>%d testes &middot; %d de alta probabilidade</span></h2>'
        '<table class="t"><thead><tr><th>Teste</th><th>Estrutura avaliada</th><th>T&eacute;cnica</th><th>Positivo</th><th>P&eacute;rola / armadilha</th></tr></thead>'
        '<tbody>%s</tbody></table>' % (c, esc(reg['regiao']), len(ts), nalta, rows))

H1 = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@600&display=swap" rel="stylesheet">
<title>Semiologia ortopédica completa — todos os testes</title>
<style>__CSS__</style></head><body>
<div class="head"><div class="em">&#129355;</div>
  <div><div class="kick">TEME 2026 &middot; semiologia ortop&eacute;dica &middot; compila&ccedil;&atilde;o exaustiva &middot; refer&ecirc;ncia A3</div>
  <h1>Todos os testes semiol&oacute;gicos da ortopedia</h1></div>
  <div class="tag">__TOT__ testes &middot; 7 regi&otilde;es<br><span style="color:#b3841f">&#9733; = alta probabilidade de prova</span></div>
</div>
__BODY__
<div class="foot">TEME 2026 &middot; compila&ccedil;&atilde;o por regi&atilde;o com verifica&ccedil;&atilde;o cruzada &middot; nome &middot; estrutura &middot; t&eacute;cnica &middot; achado positivo &middot; p&eacute;rola &middot; material de estudo pessoal &mdash; n&atilde;o substitui julgamento cl&iacute;nico</div>
</body></html>"""
io.open("_semio_completa.html","w",encoding="utf-8").write(
    H1.replace("__CSS__",CSS).replace("__TOT__",str(tot)).replace("__BODY__","".join(blocos)))
print("semiologia:", tot, "testes")

# ============ 2) TCPE ============
CT = {0:'#b3841f',1:'#2f6f8f',2:'#c2453a',3:'#3f7d5f'}
blocos2 = []
tot2 = 0
for i, b in enumerate(R['tcpe']):
    its = sorted(b['itens'], key=lambda x: (ORD.get(x.get('prova','baixa'), 3), x['rotulo']))
    tot2 += len(its)
    nalta = sum(1 for x in its if x.get('prova') == 'alta')
    rows = ""
    for x in its:
        star = '<span class="st">&#9733;</span> ' if x.get('prova') == 'alta' else ''
        cls = ' class="alta"' if x.get('prova') == 'alta' else ''
        rows += ('<tr%s><td class="nm">%s%s</td><td>%s</td><td class="pe">%s</td></tr>'
                 % (cls, star, esc(x['rotulo']), esc(x['conteudo']), esc(x.get('perola',''))))
    titulo = re.sub(r'\s*[—-]\s*.*$', '', b['bloco'])
    blocos2.append(
        '<h2 class="reg" style="--c:%s">%s<span>%d itens &middot; %d de alta probabilidade</span></h2>'
        '<table class="t2"><thead><tr><th>Conceito</th><th>Conte&uacute;do &middot; n&uacute;meros &middot; interpreta&ccedil;&atilde;o</th><th>P&eacute;rola / pegadinha</th></tr></thead>'
        '<tbody>%s</tbody></table>' % (CT[i % 4], esc(titulo), len(its), nalta, rows))

CSS2 = CSS + """
  table.t2{width:100%;border-collapse:collapse;table-layout:fixed;margin-bottom:4px}
  table.t2 thead th{background:#141412;color:#fff;font-family:'JetBrains Mono',monospace;font-size:7.2px;
    text-transform:uppercase;letter-spacing:.03em;padding:3px 5px;text-align:left;font-weight:600}
  table.t2 thead{display:table-header-group}
  table.t2 th:nth-child(1){width:19%} table.t2 th:nth-child(2){width:52%} table.t2 th:nth-child(3){width:29%}
  table.t2 td{border-bottom:1px solid #e8e2d5;padding:2.8px 5px;vertical-align:top}
  table.t2 tr{page-break-inside:avoid;break-inside:avoid}
  table.t2 tr.alta td{background:#fdf7e8}
"""
H2 = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@600&display=swap" rel="stylesheet">
<title>TCPE — revisão completa</title>
<style>__CSS__</style></head><body>
<div class="head"><div class="em">&#129985;</div>
  <div><div class="kick">TEME 2026 &middot; teste cardiopulmonar de exerc&iacute;cio &middot; revis&atilde;o completa &middot; refer&ecirc;ncia A3</div>
  <h1>TCPE / Ergoespirometria &mdash; revis&atilde;o completa</h1></div>
  <div class="tag">__TOT__ itens &middot; 4 blocos<br><span style="color:#b3841f">&#9733; = alta probabilidade de prova</span></div>
</div>
__BODY__
<div class="foot">TEME 2026 &middot; base Wasserman / Ellestad / McArdle + diretrizes ACSM-AHA &middot; compila&ccedil;&atilde;o com verifica&ccedil;&atilde;o cruzada &middot; material de estudo pessoal</div>
</body></html>"""
io.open("_tcpe_completo.html","w",encoding="utf-8").write(
    H2.replace("__CSS__",CSS2).replace("__TOT__",str(tot2)).replace("__BODY__","".join(blocos2)))
print("tcpe:", tot2, "itens")
