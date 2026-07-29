# -*- coding: utf-8 -*-
import io

# continuum: colunas = estágios; linhas = dimensões
STAGES = ["Repouso / muito leve","In&iacute;cio (0&ndash;~2 min)","&rarr; LV1 (limiar 1)","Entre LV1 e LV2","LV2 (compensa&ccedil;&atilde;o resp.)","M&aacute;ximo &rarr; exaust&atilde;o"]
ROWS = [
 ("Sistema energ&eacute;tico", ["oxidativo (aer&oacute;bio)","ATP-CP &rarr; gl&iacute;colise r&aacute;pida","oxidativo + gl&iacute;colise &uarr;","gl&iacute;colise &uarr;, lactato acumula","gl&iacute;colise quase m&aacute;xima","glicol&iacute;tico no teto"]),
 ("Fibra (princ. do tamanho)", ["tipo I","I (+ IIa)","I + IIa","IIa","IIa + IIx","IIx"]),
 ("Substrato predominante", ["<b>gordura</b>","mista","<b>Fatmax</b> &rarr; CHO assume","CHO domina","CHO","CHO quase total"]),
 ("Lactato", ["basal","basal","<b>~2 mmol/L</b>","sobe","<b>~4 mmol (OBLA)</b>","alto"]),
 ("Marcador ventilat&oacute;rio", ["&mdash;","linear","<b>VE/VO&#8322;&uarr; &middot; PetO&#8322;&uarr;</b>","est&aacute;vel","<b>VE/VCO&#8322;&uarr; &middot; PetCO&#8322;&darr;</b>","RER&gt;1,1 &middot; hiperventila&ccedil;&atilde;o"]),
]

def cont_table():
    ths="".join('<th>%s</th>'%s for s in STAGES)
    body=""
    for (lab,cells) in ROWS:
        tds="".join('<td>%s</td>'%c for c in cells)
        body+='<tr><th class="rl">%s</th>%s</tr>'%(lab,tds)
    return '<table class="cont"><thead><tr><th class="rl">est&aacute;gio &rarr;</th>%s</tr></thead><tbody>%s</tbody></table>'%(ths,body)

def card(jc,h,body,cls=""):
    return '<div class="card %s" style="--jc:%s"><span class="h">%s</span>%s</div>'%(cls,jc,h,body)

BL,GR,RD,GD,IN = "var(--blue)","var(--green)","var(--red)","var(--gold)","var(--indigo)"
cards=[]
cards.append(card(BL,"&#129504; Recrutamento &mdash; princ&iacute;pio do tamanho (Henneman)",
  "<p>O SNC recruta do menor para o maior motoneur&ocirc;nio: <b>tipo I &rarr; IIa &rarr; IIx</b> conforme a carga sobe (+ aumento da frequ&ecirc;ncia de disparo). N&atilde;o &eacute; escolha &mdash; &eacute; ordem autom&aacute;tica.</p>"
  "<p>As <b>tipo II s&atilde;o glicol&iacute;ticas</b> &rarr; produzem mais lactato. Por isso o recrutamento de II <b>coincide com os limiares</b>.</p>"))
cards.append(card(GR,"&#127793; LV1 &mdash; por que aparece",
  "<p>O lactato come&ccedil;a a acumular e &eacute; <b>tamponado pelo bicarbonato</b> &rarr; gera <b>CO&#8322; extra (n&atilde;o-metab&oacute;lico)</b>.</p>"
  "<p>A VE sobe p/ acompanhar a VCO&#8322;: <b>VE/VO&#8322;&uarr; e PetO&#8322;&uarr;</b>, enquanto <b>VE/VCO&#8322; e PetCO&#8322; ainda est&aacute;veis</b>. Lactato ~2 mmol.</p>"))
cards.append(card(RD,"&#128293; LV2 &mdash; ponto de compensa&ccedil;&atilde;o respirat&oacute;ria",
  "<p>A acidose vence o tamp&atilde;o &rarr; <b>hiperventila&ccedil;&atilde;o</b> al&eacute;m do CO&#8322;.</p>"
  "<p>Assinatura: <b>VE/VCO&#8322;&uarr; e PetCO&#8322;&darr;</b> &middot; OBLA ~4 mmol &middot; RER passa de 1,0 rumo a &gt;1,1.</p>"))
cards.append(card(GD,"&#9857; Crossover de substrato",
  "<p>Repouso = <b>gordura</b> (O&#8322; sobra, β-oxida&ccedil;&atilde;o rende mais ATP/mol). Subindo a carga &rarr; <b>crossover para carboidrato</b> (gl&iacute;colise &eacute; mais r&aacute;pida; adrenalina ativa glicogen&oacute;lise).</p>"
  "<p>A oxida&ccedil;&atilde;o de gordura pica no <b>Fatmax (~LV1)</b> e depois <b>cai</b>. <span class='hot'>No TESTE incremental a gordura N&Atilde;O volta</span> &mdash; isso s&oacute; ocorre em carga fixa prolongada.</p>"))
cards.append(card(RD,"&#128147; O teto &eacute; card&iacute;aco (no normal)",
  "<p>Chega um ponto em que o <b>d&eacute;bito card&iacute;aco n&atilde;o sobe mais</b> &rarr; <b>plat&ocirc; de VO&#8322;</b>.</p>"
  "<ul><li><b>Cronotropismo:</b> FC atinge a m&aacute;xima (acaba a reserva)</li>"
  "<li><b>Volume sist&oacute;lico:</b> em FC altíssima o enchimento diast&oacute;lico encurta &rarr; VS plateia/cai</li>"
  "<li><b>Pulso de O&#8322;</b> (VO&#8322;/FC) achatado = assinatura do limite card&iacute;aco</li></ul>"))
cards.append(card(IN,"&#128128; S&iacute;ncope p&oacute;s-esfor&ccedil;o (caiu na prova)",
  "<p>Parar <b>de golpe</b> no fim &rarr; perde a <b>bomba muscular</b> + vasodilata&ccedil;&atilde;o mantida &rarr; sangue <b>empo&ccedil;a nas pernas</b>.</p>"
  "<p><b>&darr; pr&eacute;-carga &rarr; &darr; VS &rarr; &darr; d&eacute;bito &rarr; &darr; PA &rarr; hipoperfus&atilde;o cerebral &rarr; s&iacute;ncope.</b> Da&iacute; a import&acirc;ncia do <b>cool-down</b>. Queda de PAS no esfor&ccedil;o = sinal ominoso.</p>"))
cards.append(card(BL,"&#128170; Muito m&uacute;sculo &times; sarcop&ecirc;nico",
  "<p><b>Massa = tamanho do motor de extra&ccedil;&atilde;o de O&#8322; (dif a-vO&#8322;)</b>, mas <b>mitoc&ocirc;ndria/treino manda mais que tamanho bruto.</b></p>"
  "<ul><li><b>Hipertr&oacute;fico (for&ccedil;a):</b> VO&#8322; absoluto alto, mas <b>VO&#8322;/kg mediano</b>, limiares precoces, muito lactato (massa tipo II)</li>"
  "<li><b>Sarcop&ecirc;nico:</b> VO&#8322; e pulso de O&#8322; baixos, limita&ccedil;&atilde;o <b>perif&eacute;rica</b></li>"
  "<li><b>Corredor magro:</b> pouca massa, muita mitoc&ocirc;ndria &rarr; VO&#8322;/kg alto</li></ul>"))

HTML = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@600&display=swap" rel="stylesheet">
<title>TCPE integrado — do recrutamento ao teto cardíaco · parede</title>
<style>
  @page{ size: A3 portrait; margin: 10mm; }
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#141412;--body:#2b2b28;--mut:#6a6a62;--line:#d9d3c6;--paper:#fbf9f4;
        --indigo:#3b5bdb;--indigobg:#eef1fb;--red:#c2453a;--redbg:#fbeeec;--green:#3f7d5f;--greenbg:#eef4ef;
        --gold:#b3841f;--goldbg:#faf3e3;--blue:#2f6f8f;--bluebg:#eaf2f6}
  html,body{background:#fff;font-family:'Inter',system-ui,sans-serif;color:var(--body);font-size:10px;line-height:1.34}
  .head{display:flex;align-items:baseline;gap:13px;border-bottom:3px solid var(--blue);padding-bottom:5px;margin-bottom:8px}
  .head .em{font-size:28px;line-height:1}
  .head h1{font-family:'Playfair Display',Georgia,serif;font-size:26px;font-weight:800;color:var(--ink);line-height:1}
  .head .kick{font-family:'JetBrains Mono',monospace;font-size:8.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--blue)}
  .head .tag{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:8px;color:var(--mut);text-align:right;line-height:1.4}
  .band{font-family:'JetBrains Mono',monospace;font-size:9px;color:var(--mut);margin:0 0 5px;text-align:center;letter-spacing:.02em}
  table.cont{width:100%;border-collapse:collapse;table-layout:fixed;margin-bottom:9px}
  table.cont th,table.cont td{border:1px solid #e2dccd;padding:4px 5px;text-align:left;vertical-align:top;font-size:9px}
  table.cont thead th{background:#2f6f8f;color:#fff;font-family:'JetBrains Mono',monospace;font-size:8px;text-transform:uppercase;letter-spacing:.02em}
  table.cont th.rl{width:118px;background:var(--paper);color:var(--ink);font-weight:700;font-size:8.5px;font-family:'Inter',sans-serif}
  table.cont tbody tr:nth-child(even) td{background:#faf8f2}
  table.cont td b{color:var(--ink)}
  .cols{column-count:2;column-gap:9px}
  .card{break-inside:avoid;border:1px solid var(--line);border-radius:6px;padding:7px 10px 8px;margin:0 0 8px;background:var(--paper);border-left:4px solid var(--jc)}
  .h{font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:.03em;text-transform:uppercase;font-weight:600;margin-bottom:4px;display:block;color:var(--jc)}
  .card p{margin:0 0 3px} .card b{color:var(--ink)}
  ul{list-style:none;margin:0} li{margin:0 0 2.5px;padding-left:10px;position:relative}
  li::before{content:"\\2022";position:absolute;left:1px;color:var(--mut)}
  .hot{color:var(--red);font-weight:700}
  .link{background:var(--bluebg);border:1px solid #bcd4e0;border-radius:6px;padding:6px 10px;margin-top:2px;font-size:9.5px}
  .link b{color:var(--ink)}
  .foot{font-family:'JetBrains Mono',monospace;font-size:8px;color:var(--mut);margin-top:5px;border-top:1px solid var(--line);padding-top:5px}
</style></head><body>
<div class="head"><div class="em">&#127939;</div>
  <div><div class="kick">TEME 2026 &middot; complementa a Bioenerg&eacute;tica Integrada + a tabela-diferencial do TCPE &middot; p&ocirc;ster de parede</div>
  <h1>TCPE integrado &mdash; do recrutamento ao teto card&iacute;aco</h1></div>
  <div class="tag">a carga sobe &rarr; fibra I&rarr;II &rarr; lactato &rarr; LV1/LV2<br>&rarr; crossover de substrato &rarr; teto do d&eacute;bito &rarr; s&iacute;ncope</div>
</div>
<div class="band">&#9654; A CARGA SOBE (rampa) &mdash; leia a tabela da esquerda (repouso) para a direita (exaust&atilde;o) &#9654;</div>
__CONT__
<div class="cols">
__CARDS__
</div>
<div class="link">&#128279; <b>Como usar:</b> este p&ocirc;ster &eacute; o <b>&#8220;filme&#8221;</b> do esfor&ccedil;o (o que acontece do repouso &agrave; exaust&atilde;o) &mdash; a <b>Bioenerg&eacute;tica Integrada</b> mostra o <i>mecanismo</i> (por onde o substrato entra no Krebs) e a <b>tabela-diferencial do TCPE</b> mostra o <i>quem &eacute; o limitante</i> (cora&ccedil;&atilde;o &times; pulm&atilde;o). Os tr&ecirc;s juntos fecham a ergoespirometria.</div>
<div class="foot">TEME 2026 &middot; s&iacute;ntese: aula do Prof. Franz + Wasserman/Weber & McArdle (fisiologia do exerc&iacute;cio e TCPE) &middot; material de estudo pessoal</div>
</body></html>"""
HTML=HTML.replace("__CONT__",cont_table()).replace("__CARDS__","".join(cards))
io.open("_tcpe_integrado.html","w",encoding="utf-8").write(HTML)
print("ok")
