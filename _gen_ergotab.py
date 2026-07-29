# -*- coding: utf-8 -*-
import io

# cada célula: (texto, chave?)  — chave = marcador discriminante (vai em vermelho)
COLS = ["VO&#8322; pico","LV1 (AT)","Pulso O&#8322;","VE/VCO&#8322; slope","Reserva ventilat.","Reserva de FC","RER pico","Pista extra (PetCO&#8322;/SpO&#8322;/ECG)"]
def c(t,k=False): return (t,k)
ROWS = [
 ("NORMAL","norm",[c("N (&#8805;84%)"),c("N (&gt;40%)"),c("sobe &rarr; plat&ocirc;"),c("N (&lt;30)"),c("N (&gt;20%)"),c("atinge FCm&aacute;x"),c("&gt;1,10"),c("PetCO&#8322; sobe; SpO&#8322; mant&eacute;m")]),
 ("Descondicionamento","dec",[c("&darr;"),c("N / precoce"),c("N"),c("N"),c("preservada",1),c("FC alta p/ carga",1),c("&gt;1,10"),c("tudo &darr; proporcional, SEM marcador",1)]),
 ("Cardíaco / IC","car",[c("&darr;"),c("&darr; precoce"),c("&darr; ACHATADO",1),c("&uarr;&uarr; (&gt;35)",1),c("preservada (sobra)"),c("vari&aacute;vel"),c("pode chegar"),c("plat&ocirc; precoce = &darr; vol. sist&oacute;lico")]),
 ("Isquemia miocárdica","isq",[c("&darr;"),c("&darr;"),c("plat&ocirc;/queda no ponto isqu&ecirc;mico",1),c("N / &uarr;"),c("preservada"),c("&mdash;"),c("&mdash;"),c("infra de ST / queda da PAS",1)]),
 ("Vascular pulmonar (HP/TEP)","vas",[c("&darr;"),c("&darr; precoce"),c("&darr;"),c("&uarr;&uarr;&uarr; (o mais alto)",1),c("preservada"),c("&mdash;"),c("&mdash;"),c("PetCO&#8322; muito baixo + SpO&#8322; cai",1)]),
 ("Ventilatório obstrutivo (DPOC)","obs",[c("&darr;"),c("dif&iacute;cil / N"),c("N"),c("N / &uarr;"),c("ESGOTADA (&lt;15%)",1),c("sobra (n&atilde;o atinge FCm&aacute;x)",1),c("&lt; 1,10",1),c("SpO&#8322; pode cair; para por falta de ar")]),
 ("Restritivo (fibrose)","res",[c("&darr;"),c("N / &darr;"),c("N / &darr;"),c("&uarr;"),c("reduzida (r&aacute;pido e superficial)",1),c("sobra"),c("&lt; 1,10"),c("SpO&#8322; cai muito (dessatura&ccedil;&atilde;o)",1)]),
 ("Obesidade","obe",[c("&darr; (relativo /kg)",1),c("N"),c("N"),c("N"),c("N"),c("N"),c("&gt;1,10"),c("VO&#8322; ABSOLUTO normal, s&oacute; o /kg baixo")]),
 ("Mitocondrial / metabólica","mit",[c("&darr;"),c("muito precoce",1),c("alto (hipercin&eacute;tico)"),c("&uarr;"),c("N"),c("N"),c("alto e precoce (lactato precoce)",1),c("resposta hipercin&eacute;tica")]),
 ("Esforço submáximo","sub",[c("“&darr;” (irreal)"),c("n&atilde;o atingido",1),c("&mdash;"),c("&mdash;"),c("alta (sobra)",1),c("alta (sobra)",1),c("&lt; 1,05",1),c("exame N&Atilde;O conclusivo &mdash; refazer")]),
]

def rowhtml(name,cls,cells):
    tds=""
    for (t,k) in cells:
        cl="k" if k else ""
        tds+='<td class="%s">%s</td>'%(cl,t)
    rc = "rownorm" if cls=="norm" else ""
    return '<tr class="%s"><th class="rn">%s</th>%s</tr>'%(rc,name,tds)

body="".join(rowhtml(r[0],r[1],r[2]) for r in ROWS)
ths="".join('<th>%s</th>'%h for h in COLS)

HTML = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
<title>Ergoespirometria — tabela-diferencial dos padrões · parede</title>
<style>
  @page{ size: A3 landscape; margin: 9mm; }
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#141412;--body:#2b2b28;--mut:#6a6a62;--line:#d9d3c6;--paper:#fbf9f4;
        --indigo:#3b5bdb;--indigobg:#eef1fb;--red:#c2453a;--redbg:#fbeeec;--green:#3f7d5f;--greenbg:#eef4ef;
        --gold:#b3841f;--goldbg:#faf3e3;--blue:#2f6f8f;--bluebg:#eaf2f6}
  html,body{background:#fff;font-family:'Inter',system-ui,sans-serif;color:var(--body);font-size:10px;line-height:1.32}
  .head{display:flex;align-items:baseline;gap:14px;border-bottom:3px solid var(--blue);padding-bottom:5px;margin-bottom:8px}
  .head .em{font-size:26px;line-height:1}
  .head h1{font-family:'Playfair Display',Georgia,serif;font-size:25px;font-weight:800;color:var(--ink);line-height:1}
  .head .kick{font-family:'JetBrains Mono',monospace;font-size:8.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--blue)}
  .head .tag{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:8px;color:var(--mut);text-align:right;line-height:1.4}
  .ref{background:var(--greenbg);border:1px solid #cfe0d4;border-radius:6px;padding:6px 10px;margin-bottom:8px;font-size:9.5px}
  .ref b{color:var(--ink)}
  table.m{width:100%;border-collapse:collapse;table-layout:fixed}
  table.m th,table.m td{border:1px solid #e2dccd;padding:4px 5px;vertical-align:top;text-align:left}
  table.m thead th{background:#2f6f8f;color:#fff;font-family:'JetBrains Mono',monospace;font-size:8px;letter-spacing:.02em;text-transform:uppercase;font-weight:600}
  table.m th.rn{width:130px;background:var(--paper);color:var(--ink);font-weight:700;font-size:9.5px;font-family:'Inter',sans-serif}
  table.m td{font-size:9px}
  table.m tr:nth-child(even) td{background:#faf8f2}
  table.m tr.rownorm th.rn,table.m tr.rownorm td{background:var(--greenbg);font-weight:600}
  table.m td.k{background:var(--redbg)!important;color:var(--red);font-weight:700;border-color:#e6b9b0}
  .legend{font-family:'JetBrains Mono',monospace;font-size:8px;color:var(--mut);margin:4px 0 9px}
  .legend b{color:var(--ink)}
  .panels{display:grid;grid-template-columns:1.3fr 1fr;gap:9px}
  .card{border:1px solid var(--line);border-radius:6px;padding:8px 11px;background:var(--paper);border-left:4px solid var(--jc)}
  .card.tree{--jc:var(--indigo);background:var(--indigobg)} .card.anchor{--jc:var(--gold);background:var(--goldbg)}
  .h{font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:.04em;text-transform:uppercase;font-weight:600;margin-bottom:5px;display:block;color:var(--jc)}
  .card p{margin:0 0 3px} .card b{color:var(--ink)}
  .q{font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:12px;color:var(--ink);margin:4px 0 2px}
  ul{list-style:none;margin:0} li{margin:0 0 3px;padding-left:11px;position:relative}
  li::before{content:"\\2192";position:absolute;left:0;color:var(--mut)}
  .an{border-left:3px solid var(--gold);padding-left:8px;margin:4px 0;font-size:10px}
  .foot{font-family:'JetBrains Mono',monospace;font-size:8px;color:var(--mut);margin-top:6px;border-top:1px solid var(--line);padding-top:5px}
</style></head><body>
<div class="head"><div class="em">&#129829;</div>
  <div><div class="kick">TEME 2026 &middot; ergoespirometria (TCPE) &middot; padr&atilde;o Wasserman/Weber &middot; p&ocirc;ster de parede</div>
  <h1>Interpreta&ccedil;&atilde;o do TCPE &mdash; tabela-diferencial dos padr&otilde;es</h1></div>
  <div class="tag">quem &eacute; o limitante? &middot; VO&#8322; &middot; VE/VCO&#8322; &middot; pulso O&#8322; &middot; reservas &middot; LV1/LV2<br>a "chave" de cada padr&atilde;o em vermelho</div>
</div>

<div class="ref"><b>&#127919; Refer&ecirc;ncia (o NORMAL):</b> VO&#8322; pico &#8805;84% previsto &middot; LV1/AT &gt;40% do VO&#8322;m&aacute;x &middot; VE/VCO&#8322; slope &lt;30 (anormal &gt;34&ndash;35) &middot; reserva ventilat. &gt;20&ndash;30% (VE/MVV &lt;85%) &middot; reserva de FC &lt;15 bpm (atinge FCm&aacute;x) &middot; <b>RER pico &gt;1,10 = foi m&aacute;ximo</b> (sem isso, o exame quase n&atilde;o conclui) &middot; LV2/PCR: &uarr;VE/VCO&#8322; + &darr;PetCO&#8322; &asymp; OBLA 4 mmol.</div>

<table class="m"><thead><tr><th class="rn">Padr&atilde;o</th>__THS__</tr></thead><tbody>__BODY__</tbody></table>
<div class="legend"><b>Legenda:</b> N = normal &middot; &darr; baixo &middot; &uarr; alto &middot; &uarr;&uarr; muito alto &middot; <b style="color:#c2453a">c&eacute;lula vermelha = a "chave" (marcador discriminante) do padr&atilde;o</b>. LV2/PCR vem <b>precoce</b> no card&iacute;aco/vascular e muitas vezes <b>n&atilde;o &eacute; atingido</b> no ventilat&oacute;rio/submáximo.</div>

<div class="panels">
  <div class="card tree"><span class="h">&#129504; Como decorar &mdash; a &aacute;rvore de 2 perguntas</span>
    <div class="q">1. "Sobrou f&ocirc;lego?" (reserva ventilat&oacute;ria)</div>
    <ul><li><b>N&Atilde;O sobrou</b> (reserva esgotada + reserva de FC sobrando + RER &lt;1,10) = <b>PULM&Atilde;O</b>. Dessatura muito + r&aacute;pido/superficial &rarr; <b>restritivo</b>; sen&atilde;o &rarr; <b>obstrutivo</b>.</li>
    <li><b>SIM, sobrou</b> &rarr; limite &eacute; <b>card&iacute;aco ou descondicionamento</b> &rarr; vai &agrave; pergunta 2.</li></ul>
    <div class="q">2. "O cora&ccedil;&atilde;o deu sinal?" (pulso O&#8322; + VE/VCO&#8322;)</div>
    <ul><li><b>Pulso O&#8322; achatou + VE/VCO&#8322; subiu</b> &rarr; <b>CARD&Iacute;ACO / IC</b>.</li>
    <li>VE/VCO&#8322; alt&iacute;ssimo + <b>PetCO&#8322; baixo + dessatura</b> &rarr; <b>VASCULAR PULMONAR</b>.</li>
    <li><b>Infra de ST / queda de PAS</b> &rarr; <b>ISQUEMIA</b>.</li>
    <li>Nenhum marcador, tudo baixo proporcional + FC alta &rarr; <b>DESCONDICIONAMENTO</b>.</li></ul></div>

  <div class="card anchor"><span class="h">&#9733; As 3 frases-&acirc;ncora (decore estas)</span>
    <div class="an">&#8220;Sobra f&ocirc;lego + cora&ccedil;&atilde;o fraco = <b>card&iacute;aco</b>. Falta f&ocirc;lego = <b>pulm&atilde;o</b>.&#8221;</div>
    <div class="an">&#8220;VE/VCO&#8322; nas alturas + PetCO&#8322; no ch&atilde;o + dessatura = <b>vascular pulmonar</b>.&#8221;</div>
    <div class="an">&#8220;RER n&atilde;o chegou a 1,10 &rarr; ou o pulm&atilde;o travou antes, ou n&atilde;o fez for&ccedil;a (<b>submáximo</b> &mdash; exame n&atilde;o vale).&#8221;</div>
    <span class="h" style="margin-top:7px">&#128273; Os 2 curingas</span>
    <ul><li><b>RER &gt;1,10</b> = carimbo de que foi m&aacute;ximo (sem ele, nada conclui).</li>
    <li><b>Pulso de O&#8322; achatado</b> = baixo volume sist&oacute;lico = assinatura do <b>cora&ccedil;&atilde;o</b>.</li></ul></div>
</div>
<div class="foot">TEME 2026 &middot; s&iacute;ntese: aula do Prof. Franz + quest&otilde;es das provas + Wasserman/Weber &amp; McArdle (ergoespirometria) &middot; material de estudo pessoal</div>
</body></html>"""
HTML=HTML.replace("__THS__",ths).replace("__BODY__",body)
io.open("_ergotab.html","w",encoding="utf-8").write(HTML)
print("ok")
