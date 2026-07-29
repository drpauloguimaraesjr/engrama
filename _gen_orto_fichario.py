# -*- coding: utf-8 -*-
import io
import _gen_orto_posters as M  # reaproveita POSTERS (cada um tem cards, h1, emoji)

# limpa os 6 html individuais que o import regravou
import os
for P in M.POSTERS:
    try: os.remove(P["fn"]+".html")
    except OSError: pass

DOC = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
<title>Ortopedia TEME &mdash; ficha de revis&atilde;o (tudo em 2 p&aacute;ginas)</title>
<style>
  @page{ size: A4 portrait; margin: 7mm; }
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#141412;--body:#2b2b28;--mut:#6a6a62;--line:#d9d3c6;--paper:#fbf9f4;
        --indigo:#3b5bdb;--indigobg:#eef1fb;--red:#c2453a;--redbg:#fbeeec;--green:#3f7d5f;--greenbg:#eef4ef;
        --gold:#b3841f;--goldbg:#faf3e3;--terra:#b5623a;--terrabg:#faf0ea;--blue:#2f6f8f;--bluebg:#eaf2f6}
  html,body{background:#fff;font-family:'Inter',system-ui,sans-serif;color:var(--body);font-size:7px;line-height:1.24}
  .head{display:flex;align-items:baseline;gap:9px;border-bottom:2px solid var(--ink);padding-bottom:3px;margin-bottom:5px}
  .head h1{font-family:'Playfair Display',Georgia,serif;font-size:16px;font-weight:800;color:var(--ink);line-height:1}
  .head .kick{font-family:'JetBrains Mono',monospace;font-size:6.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--terra)}
  .head .tag{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:6px;color:var(--mut);text-align:right;line-height:1.3}
  .master{border:1px solid var(--gold);background:var(--goldbg);border-radius:4px;padding:4px 6px;margin-bottom:5px}
  .master .h{font-family:'JetBrains Mono',monospace;font-size:6.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--gold);font-weight:600;margin-bottom:1px;display:block}
  .master p{font-size:7px} .master b{color:var(--ink)}
  .seclabel{break-inside:avoid;column-span:all;font-family:'Playfair Display',Georgia,serif;font-weight:800;font-size:12px;color:#fff;background:var(--jc);border-radius:4px;padding:2px 8px;margin:5px 0 5px}
  .cols{column-count:3;column-gap:6px}
  .card{break-inside:avoid;border:1px solid var(--line);border-radius:4px;padding:4px 5px 5px;margin:0 0 5px;background:var(--paper);border-left:2.5px solid var(--jc)}
  .card.star{border-left:2.5px solid var(--gold);background:var(--goldbg)} .card.star .h{color:var(--gold)}
  .card.disc{border-left:2.5px solid var(--indigo);background:var(--indigobg)} .card.disc .h{color:var(--indigo)}
  .h{font-family:'JetBrains Mono',monospace;font-size:6.5px;letter-spacing:.03em;text-transform:uppercase;font-weight:600;margin-bottom:2px;display:block;color:var(--jc)}
  .card p{margin:0 0 2px} .card b{color:var(--ink)}
  .card .big{font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:9px;color:var(--ink);line-height:1.04;margin:1px 0 2px}
  ul{list-style:none;margin:0} li{margin:0 0 1.5px;padding-left:7px;position:relative}
  li::before{content:"\\2022";position:absolute;left:1px;color:var(--mut)}
  .kv{display:flex;justify-content:space-between;gap:5px;border-bottom:1px dotted #ddd6c8;padding:1.5px 0}
  .kv b{color:var(--ink);text-align:right;white-space:nowrap}
  .hot{color:var(--red);font-weight:700} .ok{color:var(--green);font-weight:700}
  table.dec{width:100%;border-collapse:collapse;margin-top:2px;font-size:6.5px}
  table.dec td{border-bottom:1px solid #e6e0d3;padding:1.5px 2px;vertical-align:top}
  table.dec td.c{white-space:nowrap;font-weight:700;text-align:right}
  .cir{color:var(--red)} .cons{color:var(--green)}
  .q{font-style:italic;color:var(--mut);font-size:6.5px}
  .foot{font-family:'JetBrains Mono',monospace;font-size:6px;color:var(--mut);margin-top:3px;border-top:1px solid var(--line);padding-top:3px}
</style></head><body>
<div class="head">
  <div><div class="kick">Revis&atilde;o TEME &middot; aula de ortopedia do Franz &middot; ficha de fich&aacute;rio</div>
  <h1>Ortopedia &mdash; como pensar (tudo)</h1></div>
  <div class="tag">Tornozelo &middot; Joelho &middot; Ombro &middot; Quadril &middot; Cotovelo/punho &middot; Coluna<br>cir&uacute;rgico &times; conservador &middot; manobras &middot; o que cai</div>
</div>
<div class="master">
  <span class="h">&#9733; Princ&iacute;pio-mestre (o Franz repetiu o dia todo)</span>
  <p>Foco = <b>evitar ao m&aacute;ximo a cirurgia</b>, mas <b>o que &eacute; cir&uacute;rgico &eacute; indiscut&iacute;vel</b>. Na discursiva, <b>responda como m&eacute;dico do esporte, com objetividade</b>: <b>N&Atilde;O</b> descreva o ato cir&uacute;rgico (enxerto, parafuso, osteoss&iacute;ntese) &mdash; direcione a conduta. A prova <b>foge da anatomia pura</b>; cobra <b>aplica&ccedil;&atilde;o conceitual</b>.</p>
</div>
__BODY__
<div class="foot">TEME 2026 &middot; s&iacute;ntese integral da aula de ortopedia do Prof. Franz Burini &middot; material de estudo pessoal &middot; ficha de revis&atilde;o pr&eacute;-prova</div>
</body></html>"""

JC = {"TEME-Orto-Tornozelo-Parede":"var(--terra)","TEME-Orto-Joelho-Parede":"var(--blue)",
      "TEME-Orto-Ombro-Parede":"var(--terra)","TEME-Orto-Quadril-Parede":"var(--blue)",
      "TEME-Orto-Cotovelo-Punho-Parede":"var(--terra)","TEME-Orto-Coluna-Parede":"var(--blue)"}

body = u""
for P in M.POSTERS:
    jc = JC[P["fn"]]
    body += u'<div class="cols" style="--jc:%s">' % jc
    body += u'<div class="seclabel" style="--jc:%s">%s %s</div>' % (jc, P["emoji"], P["h1"])
    body += P["cards"]
    body += u'</div>'

html = DOC.replace("__BODY__", body)
io.open("TEME-Ortopedia-Ficha-Completa.html","w",encoding="utf-8").write(html)
print("escrito: TEME-Ortopedia-Ficha-Completa.html")
