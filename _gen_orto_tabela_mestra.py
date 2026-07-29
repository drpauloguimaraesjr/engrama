# -*- coding: utf-8 -*-
import io

# cada articulação: (nome, cor, ligamentos_html, exames_html, radio_html, lesoes_html)
ROWS = [
("Tornozelo &amp; p&eacute;","#b5623a",
 # ligamentos
 "<b>Complexo LATERAL</b> (entorse em invers&atilde;o):<br>"
 "&bull; <b>Talofibular anterior (LTFA)</b> &mdash; f&iacute;bula&harr;t&aacute;lus ant.; <span class='hot'>o mais acometido</span> e o mais fraco.<br>"
 "&bull; <b>Calcaneofibular (CFL)</b> &mdash; f&iacute;bula&harr;calc&acirc;neo.<br>"
 "&bull; Talofibular posterior &mdash; o menos acometido.<br>"
 "<b>Deltoide (MEDIAL)</b> &mdash; mal&eacute;olo medial&harr;t&aacute;lus/navicular/calc&acirc;neo; forte; les&atilde;o na <b>evers&atilde;o</b>.<br>"
 "<b>Sindesmose tibiofibular</b> (tibiofib. ant.-inf., post., interósseo) &mdash; entre t&iacute;bia e f&iacute;bula; <span class='hot'>&#8220;entorse alta&#8221; = norteador cir&uacute;rgico</span>.",
 # exames
 "&bull; <b>Gaveta anterior do tornozelo</b> &rarr; LTFA.<br>"
 "&bull; <b>Inclina&ccedil;&atilde;o talar / invers&atilde;o for&ccedil;ada</b> (talar tilt) &rarr; CFL.<br>"
 "&bull; <b>Squeeze test</b> (compress&atilde;o t&iacute;bia-f&iacute;bula) + <b>rota&ccedil;&atilde;o externa</b> &rarr; sindesmose.<br>"
 "&bull; <b>Thompson</b> (comprime panturrilha; + = SEM flex&atilde;o plantar) &rarr; ruptura de Aquiles.<br>"
 "&bull; Palpar <b>base do 5&ordm; MT</b> (avuls&atilde;o do fibular curto).<br>"
 "<i>Regras de Ottawa</i> decidem necessidade de RX.",
 # radiologia
 "&bull; <b>RX</b> (Ottawa): fratura, mortise, base 5&ordm; MT, desvio maleolar. <b>RX sob estresse</b> (c/ seda&ccedil;&atilde;o) p/ sindesmose.<br>"
 "&bull; <b>RM</b>: ligamentos, sindesmose, les&atilde;o osteocondral do t&aacute;lus, tend&otilde;es.<br>"
 "&bull; <b>USG</b>: tend&atilde;o de Aquiles/fibulares (din&acirc;mico).",
 # lesoes/conduta
 "Entorse graus I&ndash;III &middot; <b>Weber A</b> (abaixo da sindesmose, est&aacute;vel) / <b>B</b> (ao n&iacute;vel) / <b>C</b> (acima &rarr; sindesmose).<br>"
 "<b class='cons'>Conservador:</b> PRICE na fase 1; funcional/propriocep&ccedil;&atilde;o depois.<br>"
 "<b class='hot'>Cir&uacute;rgico:</b> les&atilde;o de <b>sindesmose</b>; fratura maleolar com <b>desvio &gt; 2 mm</b>; fratura articular; instabilidade cr&ocirc;nica refrat&aacute;ria.<br>"
 "Pista: <b>tra&ccedil;o espiral</b> = mecanismo torsional &rarr; suspeitar sindesmose."),

("Joelho","#2f6f8f",
 "&bull; <b>LCA (cruzado anterior)</b> &mdash; impede <b>anterioriza&ccedil;&atilde;o</b> da t&iacute;bia; c&ocirc;ndilo lat.&harr;espinha tibial. <span class='hot'>Hemartrose aguda = LCA</span>.<br>"
 "&bull; <b>LCP (cruzado posterior)</b> &mdash; impede posterioriza&ccedil;&atilde;o; mais forte.<br>"
 "&bull; <b>LCM (colateral medial)</b> &mdash; estabiliza <b>valgo</b>; geralmente conservador.<br>"
 "&bull; <b>LCL (colateral lateral)</b> &mdash; f&ecirc;mur&harr;f&iacute;bula; estabiliza <b>varo</b>.<br>"
 "Meniscos: <b>medial &#8220;C&#8221;</b> &middot; <b>lateral &#8220;O&#8221;</b>. (meniscofemorais Humphry/Wrisberg = anatomia complementar).",
 "&bull; <b>Lachman (30&deg;)</b> &rarr; LCA (<b>mais sens&iacute;vel</b>).<br>"
 "&bull; <b>Gaveta anterior (90&deg;)</b> &rarr; LCA; <b>gaveta posterior</b> &rarr; LCP.<br>"
 "&bull; <b>Pivot shift</b> &rarr; LCA (<b>mais espec&iacute;fico</b>, sob anestesia).<br>"
 "&bull; <b>Estresse valgo (0&deg; e 30&deg;)</b> &rarr; LCM; <b>estresse varo</b> &rarr; LCL.<br>"
 "&bull; <b>McMurray / Apley</b> &rarr; menisco.<br>"
 "&bull; Compress&atilde;o patelar (condropatia).",
 "&bull; <b>RX</b>: fratura, alinhamento, <b>fratura de Segond</b> (avuls&atilde;o lateral = marcador de LCA).<br>"
 "&bull; <b>RM</b>: <span class='ok'>padr&atilde;o-ouro</span> p/ LCA/LCP, meniscos, cartilagem.<br>"
 "&bull; <b>USG</b>: tend&otilde;es (patelar/quadricipital), cisto de Baker; <b>N&Atilde;O avalia cruzados</b>.",
 "<b>LCA:</b> parcial (conservador se est&aacute;vel) &times; <b class='hot'>completa em atleta = cir&uacute;rgico</b> (reconstru&ccedil;&atilde;o). Retorno futebol <b>8 meses</b>.<br>"
 "<b>Menisco &mdash; 2 tipos que operam:</b> <span class='hot'>flap que TRAVA</span> e <span class='hot'>al&ccedil;a de balde</span>. Zona <b>vermelha</b> (sutura) &times; <b>branca</b> (resse&ccedil;&atilde;o).<br>"
 "Conservar ao m&aacute;ximo; meniscectomia &rarr; artrose (5a 70% / 10a 100%).<br>"
 "Condromal&aacute;cia / tendinite patelar: <b class='cons'>conservador</b> (exc&ecirc;ntrico)."),

("Ombro","#8a4b8f",
 "&bull; <b>Labrum glenoidal</b> &mdash; fibrocartilagem que aprofunda a glenoide (quase plana).<br>"
 "&bull; <b>Lig. glenoumerais</b> (sup., m&eacute;dio, <b>inferior</b>) &mdash; estabilizadores <b>est&aacute;ticos</b>.<br>"
 "&bull; <b>Manguito rotador</b> (supra, infra, subescapular, redondo menor) &mdash; estabilizadores <b>din&acirc;micos</b>.<br>"
 "&bull; Cabe&ccedil;a longa do b&iacute;ceps &mdash; insere no labrum <b>superior</b> (&#8220;meio-dia&#8221;).",
 "&bull; <b>Jobe</b> (esvaziar a lata) &rarr; supraespinhoso.<br>"
 "&bull; <b>Gerber / lift-off</b> (variante <b>belly-press</b>) &rarr; subescapular.<br>"
 "&bull; <b>Rota&ccedil;&atilde;o externa resistida / Patte</b> &rarr; infraespinhoso/redondo menor.<br>"
 "&bull; <b>Yergason / Speed</b> &rarr; SLAP / cabe&ccedil;a longa do b&iacute;ceps.<br>"
 "&bull; <b>Apreens&atilde;o + recoloca&ccedil;&atilde;o</b> &rarr; instab. anterior; <b>sinal do sulco</b> &rarr; instab. inferior.<br>"
 "&bull; Neer / Hawkins &rarr; impacto.",
 "&bull; <b>RX</b>: luxa&ccedil;&atilde;o, <b>Hill-Sachs</b>, Bankart &oacute;sseo, calcifica&ccedil;&atilde;o.<br>"
 "&bull; <b>Artro-RM</b>: <span class='ok'>padr&atilde;o p/ labrum</span> (SLAP/Bankart) e manguito.<br>"
 "&bull; <b>USG</b>: &oacute;tima p/ <b>manguito</b> (din&acirc;mico) &mdash; <span class='hot'>mas N&Atilde;O v&ecirc; labrum</span> (a&iacute; USG sim, RM/artro-RM p/ o labrum).",
 "<b>2 les&otilde;es do labrum:</b><br>"
 "&bull; <b>SLAP</b> (labrum <b>superior</b>, b&iacute;ceps) &mdash; overhead/overuse.<br>"
 "&bull; <b>Bankart</b> (labrum <b>&acirc;ntero-inferior</b>) &mdash; luxa&ccedil;&atilde;o anterior; <b>Bankart &oacute;sseo</b> se fratura.<br>"
 "&bull; <b>Hill-Sachs</b> &mdash; fratura da cabe&ccedil;a umeral posterior.<br>"
 "Manguito: conservador &times; reparo. <b class='hot'>Cir&uacute;rgico:</b> luxa&ccedil;&atilde;o <b>recidivante</b>, Bankart &oacute;sseo, Hill-Sachs amplo. Capsulite adesiva (diab&eacute;tico) = <b class='cons'>conservador, autolimitada</b>."),

("Quadril","#2f6f8f",
 "&bull; <b>Iliofemoral (Y de Bigelow)</b> &mdash; <span class='hot'>o mais forte do corpo</span>; limita a extens&atilde;o.<br>"
 "&bull; <b>Pubofemoral</b> &mdash; limita abdu&ccedil;&atilde;o/extens&atilde;o.<br>"
 "&bull; <b>Isquiofemoral</b> &mdash; posterior; limita rota&ccedil;&atilde;o interna.<br>"
 "&bull; <b>Labrum acetabular</b> &mdash; aprofunda o acet&aacute;bulo.<br>"
 "&bull; Lig. redondo (teres) &mdash; cabe&ccedil;a femoral&harr;acet&aacute;bulo.",
 "&bull; <b>FADIR</b> (flex&atilde;o+adu&ccedil;&atilde;o+rot. interna) &rarr; <b>impacto f&ecirc;moro-acetabular</b>.<br>"
 "&bull; <b>FABER / Patrick</b> (flex&atilde;o+abdu&ccedil;&atilde;o+rot. externa) &rarr; <b>sacroil&iacute;aca</b>.<br>"
 "&bull; <b>Trendelenburg</b> &rarr; gl&uacute;teo m&eacute;dio.<br>"
 "&bull; Log roll, Thomas (flexor).",
 "&bull; <b>RX</b> (AP + Dunn/perfil): <b>&acirc;ngulo alfa</b> (CAM), cobertura acetabular (pincer), morfologia.<br>"
 "&bull; <b>Artro-RM</b>: labrum, condral.<br>"
 "&bull; <b>USG</b>: bursa, derrame, guia de infiltra&ccedil;&atilde;o.",
 "<b>Impacto f&ecirc;moro-acetabular:</b> <b>CAM</b> (f&ecirc;mur) / <b>Pincer</b> (acet&aacute;bulo) / <b>misto</b> (o mais comum). &Acirc;ngulo alfa <b>&gt; 55&ndash;60&deg;</b> = CAM.<br>"
 "<b class='cons'>Conservador</b> (reabilita&ccedil;&atilde;o) &rarr; <span class='hot'>falha do conservador = cir&uacute;rgico</span> (artroscopia com resse&ccedil;&atilde;o do CAM)."),

("Cotovelo","#b5623a",
 "&bull; <b>Colateral ulnar (LCU)</b> &mdash; estabilizador do <b>valgo</b>; arremessadores (<i>Tommy John</i>).<br>"
 "&bull; <b>Complexo colateral lateral (LUCL)</b> &mdash; estabilizador varo/rotat&oacute;rio.<br>"
 "Estruturas: epic&ocirc;ndilo lateral (<b>extensor radial curto</b>), medial (flexores), tend&atilde;o distal do b&iacute;ceps.",
 "&bull; <b>Cozen</b> (extens&atilde;o de punho resistida) &rarr; epicondilite <b>lateral</b>.<br>"
 "&bull; <b>Flex&atilde;o de punho resistida (golfer)</b> &rarr; epicondilite <b>medial</b>.<br>"
 "&bull; <b>Hook test</b> &rarr; tend&atilde;o distal do b&iacute;ceps.<br>"
 "&bull; <b>Estresse em valgo / moving valgo</b> &rarr; LCU.",
 "&bull; <b>RX</b>: fratura, avuls&atilde;o, corpo livre, fratura supracondilar (&rarr; <b>nervo radial</b>).<br>"
 "&bull; <b>RM</b>: LCU, tend&otilde;es, epicondilite.<br>"
 "&bull; <b>USG</b>: <span class='ok'>muito &uacute;til</span> p/ epicondilite (tend&atilde;o), b&iacute;ceps distal, LCU din&acirc;mico.",
 "&bull; <b>Epicondilite lateral</b> (extensor radial curto) &middot; <b>medial</b> (flexores): <b class='cons'>conservador</b> (exc&ecirc;ntrico, <b>PRP aprovado pelo CFM</b>).<br>"
 "&bull; <b class='hot'>Ruptura do tend&atilde;o distal do b&iacute;ceps = cir&uacute;rgico</b>.<br>"
 "&bull; Insufici&ecirc;ncia do LCU: conservador &times; reconstru&ccedil;&atilde;o (Tommy John) em arremessador."),

("Punho &amp; m&atilde;o","#3f7d5f",
 "&bull; <b>Escafolunar (SL)</b> &mdash; estabilidade do carpo; les&atilde;o &rarr; instabilidade (DISI).<br>"
 "&bull; <b>Lunopiramidal</b>.<br>"
 "&bull; <b>TFCC</b> (complexo fibrocartilaginoso triangular) &mdash; estabiliza a radioulnar distal.<br>"
 "&bull; Ligamentos colaterais.",
 "&bull; <b>Finkelstein</b> &rarr; De Quervain.<br>"
 "&bull; <b>Watson (scaphoid shift)</b> &rarr; instabilidade escafolunar.<br>"
 "&bull; Teste do <b>flexor profundo</b> (Jersey finger: n&atilde;o flete a IFD).",
 "&bull; <b>RX</b>: fraturas (<b>escafoide!</b>), gap SL (sinal de Terry-Thomas), semilunar.<br>"
 "&bull; <b>RM</b>: SL, TFCC, <b>fratura oculta de escafoide</b>, tend&otilde;es.<br>"
 "&bull; <b>USG</b>: tend&otilde;es, De Quervain, g&acirc;nglio.",
 "&bull; <b>Jersey finger</b> (avuls&atilde;o do <b>flexor profundo dos dedos</b>) &rarr; <b class='hot'>cir&uacute;rgico</b> (reinser&ccedil;&atilde;o).<br>"
 "&bull; Les&atilde;o <b>escafolunar</b> / <b>fratura-luxa&ccedil;&atilde;o do semilunar</b> &rarr; frequentemente <b class='hot'>cir&uacute;rgico</b>.<br>"
 "&bull; De Quervain: <b class='cons'>conservador</b> &rarr; infiltra&ccedil;&atilde;o &rarr; cirurgia."),
]

HEAD = ["Articula&ccedil;&atilde;o","Principais ligamentos &middot; inser&ccedil;&atilde;o &middot; particularidade","Exames semiol&oacute;gicos (+ variantes)","Conduta radiol&oacute;gica (RX / RM / USG)","Tipos de les&atilde;o &middot; conduta &middot; gatilho cir&uacute;rgico"]

def rowhtml(r):
    nome,cor,lig,ex,rad,les = r
    return ('<tr style="--c:%s">'
            '<th class="art">%s</th>'
            '<td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>')%(cor,nome,lig,ex,rad,les)

body="".join(rowhtml(r) for r in ROWS)
ths="".join('<th>%s</th>'%h for h in HEAD)

HTML = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@600&display=swap" rel="stylesheet">
<title>Ortopedia — tabela-mestra por articulação (A3)</title>
<style>
  @page{ size: A3 landscape; margin: 8mm; }
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#141412;--body:#2b2b28;--mut:#6a6a62;--line:#d9d3c6;--paper:#fbf9f4;--red:#c2453a;--green:#3f7d5f}
  html,body{background:#fff;font-family:'Inter',system-ui,sans-serif;color:var(--body);font-size:9px;line-height:1.34}
  .head{display:flex;align-items:baseline;gap:12px;border-bottom:3px solid var(--ink);padding-bottom:4px;margin-bottom:7px}
  .head h1{font-family:'Playfair Display',Georgia,serif;font-size:22px;font-weight:800;color:var(--ink);line-height:1}
  .head .kick{font-family:'JetBrains Mono',monospace;font-size:8px;letter-spacing:.13em;text-transform:uppercase;color:var(--mut)}
  .head .tag{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:8px;color:var(--mut);text-align:right;line-height:1.4}
  table.m{width:100%;border-collapse:collapse;table-layout:fixed}
  table.m th,table.m td{border:1px solid #ded7c7;padding:5px 6px;vertical-align:top;text-align:left}
  table.m thead th{background:#141412;color:#fff;font-family:'JetBrains Mono',monospace;font-size:8px;letter-spacing:.02em;text-transform:uppercase;font-weight:600}
  table.m thead th:nth-child(1){width:8%} table.m thead th:nth-child(2){width:25%} table.m thead th:nth-child(3){width:21%} table.m thead th:nth-child(4){width:20%} table.m thead th:nth-child(5){width:26%}
  table.m th.art{background:var(--c);color:#fff;font-family:'Playfair Display',Georgia,serif;font-weight:800;font-size:13px;text-align:left;vertical-align:middle;line-height:1.1}
  table.m tbody tr{page-break-inside:avoid;break-inside:avoid}
  table.m td{border-left:3px solid var(--c)}
  table.m b{color:var(--ink)}
  .hot{color:var(--red);font-weight:700} .cons{color:var(--green);font-weight:700} .ok{color:var(--green);font-weight:700}
  .foot{font-family:'JetBrains Mono',monospace;font-size:8px;color:var(--mut);margin-top:6px;border-top:1px solid var(--line);padding-top:5px}
</style></head><body>
<div class="head">
  <div><div class="kick">TEME 2026 &middot; aula do Franz + provas 2024/2025 + Brukner &amp; Khan &middot; estudo A3</div>
  <h1>Ortopedia &mdash; tabela-mestra por articula&ccedil;&atilde;o</h1></div>
  <div class="tag">ligamentos &middot; exames &middot; imagem &middot; tipos de les&atilde;o &amp; conduta<br><span class="hot">vermelho = gatilho cir&uacute;rgico</span> &middot; <span class="cons">verde = conservador/ouro</span></div>
</div>
<table class="m"><thead><tr>__THS__</tr></thead><tbody>__BODY__</tbody></table>
<div class="foot">TEME 2026 &middot; s&iacute;ntese: aula de semiologia/ortopedia do Prof. Franz + quest&otilde;es discursivas e objetivas 2024&ndash;2025 + Brukner &amp; Khan &middot; material de estudo pessoal &mdash; n&atilde;o substitui julgamento cl&iacute;nico</div>
</body></html>"""
HTML=HTML.replace("__THS__",ths).replace("__BODY__",body)
io.open("_orto_tabela_mestra.html","w",encoding="utf-8").write(HTML)
print("ok",len(ROWS),"articulacoes")
