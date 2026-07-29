# -*- coding: utf-8 -*-
import io

HEAD = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
<title>__TITLE__</title>
<style>
  @page{ size: A3 portrait; margin: 10mm; }
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#141412;--body:#2b2b28;--mut:#6a6a62;--line:#d9d3c6;--paper:#fbf9f4;
        --indigo:#3b5bdb;--indigobg:#eef1fb;--red:#c2453a;--redbg:#fbeeec;--green:#3f7d5f;--greenbg:#eef4ef;
        --gold:#b3841f;--goldbg:#faf3e3;--terra:#b5623a;--terrabg:#faf0ea;--blue:#2f6f8f;--bluebg:#eaf2f6;--accent:__ACCENT__;--accentbg:__ACCENTBG__}
  html,body{background:#fff;font-family:'Inter',system-ui,sans-serif;color:var(--body);font-size:10px;line-height:1.32}
  .head{display:flex;align-items:baseline;gap:14px;border-bottom:3px solid var(--accent);padding-bottom:6px;margin-bottom:9px}
  .head .em{font-size:30px;line-height:1}
  .head h1{font-family:'Playfair Display',Georgia,serif;font-size:30px;font-weight:800;color:var(--ink);line-height:.98}
  .head .kick{font-family:'JetBrains Mono',monospace;font-size:9px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
  .head .tag{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:8.5px;color:var(--mut);text-align:right;line-height:1.4}
  .imgbox{border:1.5px dashed var(--accent);border-radius:7px;background:var(--accentbg);min-height:150px;display:flex;align-items:center;justify-content:center;text-align:center;color:var(--accent);font-family:'JetBrains Mono',monospace;font-size:9px;letter-spacing:.05em;padding:12px;margin-bottom:9px}
  .cols{column-count:2;column-gap:9px}
  .card{break-inside:avoid;border:1px solid var(--line);border-radius:6px;padding:7px 8px 8px;margin:0 0 8px;background:var(--paper);border-left:3px solid var(--accent)}
  .card.star{border-left:3px solid var(--gold);background:var(--goldbg)} .card.star .h{color:var(--gold)}
  .card.disc{border-left:3px solid var(--indigo);background:var(--indigobg)} .card.disc .h{color:var(--indigo)}
  .h{font-family:'JetBrains Mono',monospace;font-size:9px;letter-spacing:.05em;text-transform:uppercase;font-weight:600;margin-bottom:4px;display:block;color:var(--accent)}
  .card p{margin:0 0 3px} .card b{color:var(--ink)}
  .card .big{font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:14px;color:var(--ink);line-height:1.06;margin:2px 0 3px}
  ul{list-style:none;margin:0} li{margin:0 0 3px;padding-left:10px;position:relative}
  li::before{content:"\\2022";position:absolute;left:1px;color:var(--mut)}
  .kv{display:flex;justify-content:space-between;gap:7px;border-bottom:1px dotted #ddd6c8;padding:2.5px 0}
  .kv b{color:var(--ink);text-align:right;white-space:nowrap}
  .hot{color:var(--red);font-weight:700} .ok{color:var(--green);font-weight:700}
  table.dec{width:100%;border-collapse:collapse;margin-top:3px;font-size:9px}
  table.dec td{border-bottom:1px solid #e6e0d3;padding:3px 3px;vertical-align:top}
  table.dec td.c{white-space:nowrap;font-weight:700;text-align:right}
  .cir{color:var(--red)} .cons{color:var(--green)}
  .q{font-style:italic;color:var(--mut);font-size:9px}
  .foot{font-family:'JetBrains Mono',monospace;font-size:7.5px;color:var(--mut);margin-top:4px;border-top:1px solid var(--line);padding-top:5px}
</style></head><body>
<div class="head">
  <div class="em">__EMOJI__</div>
  <div><div class="kick">Revis&atilde;o TEME &middot; aula de ortopedia do Franz &middot; p&ocirc;ster de parede</div>
  <h1>__H1__</h1></div>
  <div class="tag">__TAG__<br>cir&uacute;rgico &times; conservador &middot; o que cai<br>imprimir em A3 retrato</div>
</div>
<div class="imgbox">__IMG__</div>
<div class="cols">
__CARDS__
</div>
<div class="foot">TEME 2026 &middot; s&iacute;ntese da aula de ortopedia do Prof. Franz Burini &middot; material de estudo pessoal &middot; espa&ccedil;o reservado p/ figura de anatomia</div>
</body></html>"""

def card(cls, h, body):
    return u'<div class="card %s"><span class="h">%s</span>%s</div>' % (cls, h, body)

POSTERS = []

# ---------------- 1 · TORNOZELO ----------------
c = []
c.append(card("star", u"&#9733; SINDESMOSE = o highlight (repetido 4&times;)",
  u'<p class="big">Les&atilde;o de sindesmose &rarr; CIR&Uacute;RGICO. Indiscut&iacute;vel.</p>'
  u'<p>Les&atilde;o <b>s&oacute; ligamentar</b> (LTFA/calcaneofibular) <b>n&atilde;o</b> &eacute; cir&uacute;rgica. <b>Sempre pergunte:</b> tem sindesmose?</p>'
  u'<p><b>Como avaliar:</b> sem padr&atilde;o-ouro cl&iacute;nico &mdash; squeeze (compress&atilde;o t&iacute;bia-f&iacute;bula) &middot; <b>RX sob estresse com seda&ccedil;&atilde;o</b> &middot; teste de Cotton <b>intraoperat&oacute;rio</b>. Pista no enunciado: <b>tra&ccedil;o espiral</b> = mecanismo torsional.</p>'))
c.append(card("", u"Mecanismo &mdash; invers&atilde;o &times; evers&atilde;o",
  u'<div class="kv"><span><b>Invers&atilde;o</b> (sola p/ dentro)</span><b>lateral: LTFA / calcaneofibular</b></div>'
  u'<div class="kv"><span><b>Evers&atilde;o</b> (oposto)</span><b>medial: lig. deltoide</b></div>'
  u'<p style="margin-top:3px">Invers&atilde;o = <b>mais comum</b>. Ligamento mais acometido = <b>talofibular anterior</b>; depois calcaneofibular; posterior &eacute; o menos.</p>'
  u'<p class="q">"&Eacute; dif&iacute;cil um ano n&atilde;o cair &mdash; objetiva ou aberta."</p>'))
c.append(card("", u"Semiologia do entorse",
  u'<ul><li><b>Inspe&ccedil;&atilde;o:</b> edema; <b>equimose gravitacional</b> (evolui em dias)</li>'
  u'<li><b>Palpar a base do 5&ordm; metatarso</b> (f&iacute;bular curto) &rarr; poss&iacute;vel <b>avuls&atilde;o/fratura</b></li>'
  u'<li>Acometimento &oacute;sseo &rarr; pede <b>raio-X</b></li></ul>'))
c.append(card("star", u"&#9733; Fase 1 = PRICE",
  u'<p class="big">Prote&ccedil;&atilde;o &middot; Repouso &middot; Ice &middot; Compress&atilde;o &middot; Eleva&ccedil;&atilde;o</p>'
  u'<p class="hot">N&Atilde;O na fase aguda: fortalecimento &middot; propriocep&ccedil;&atilde;o &middot; alongamento &middot; pliometria.</p>'))
c.append(card("", u"Tend&atilde;o de Aquiles &mdash; Thompson",
  u'<p>Dec&uacute;bito ventral, comprime a panturrilha (gastrocn&ecirc;mio).</p>'
  u'<p><b class="hot">Positivo = SEM flex&atilde;o plantar</b> (h&aacute; ruptura). Cuidado com a pegadinha positivo/negativo.</p>'
  u'<ul><li>Ruptura: maioria em <b>atleta jovem</b> (n&atilde;o 60&ndash;80a)</li>'
  u'<li>~20% <b>negligenciados</b> no 1&ordm; atendimento</li>'
  u'<li>"Nunca conservador" &eacute; ERRADO &mdash; depende do <b>grau</b> e do <b>progn&oacute;stico</b></li>'
  u'<li>Reabilita&ccedil;&atilde;o de tend&atilde;o: <b>exc&ecirc;ntrico</b></li></ul>'))
c.append(card("disc", u"&#9998; Discursiva &mdash; caso JPBO (futebol, 27a)",
  u'<p>Supina&ccedil;&atilde;o + rota&ccedil;&atilde;o externa; edema, equimose, dor bimaleolar, n&atilde;o suporta peso.</p>'
  u'<p><b>a)</b> Exame antes de tratar? <b>SIM &rarr; raio-X</b> (fratura? base do 5&ordm; MT?). <span class="hot">Errado ir direto &agrave; RM.</span></p>'
  u'<p><b>b)</b> Fratura mal&eacute;olo lateral, <b>tra&ccedil;o espiral 2&ndash;6cm</b>, desvio ~0,5cm &rarr; <b class="cir">CIR&Uacute;RGICO</b> (osteoss&iacute;ntese) <b>+ abordar a sindesmose</b>.</p>'
  u'<p><b>c)</b> Retorno? <b>Padronize:</b> depende do paciente, cirurgia, p&oacute;s-op e reabilita&ccedil;&atilde;o.</p>'))
c.append(card("", u"Outros &mdash; p&eacute;",
  u'<ul><li><b>Fascite plantar:</b> dor no <b>calcanhar</b>, pior de manh&atilde; e 1&ordm;s passos, melhora ao caminhar, piora no fim do dia</li>'
  u'<li><b>Fratura por estresse:</b> exame + sens&iacute;vel hoje = <b>resson&acirc;ncia</b> (antes cintilografia)</li></ul>'))
c.append(card("", u"Decis&atilde;o &mdash; tornozelo/p&eacute;",
  u'<table class="dec">'
  u'<tr><td>Entorse ligamentar isolado</td><td class="c cons">conservador (PRICE)</td></tr>'
  u'<tr><td>Avuls&atilde;o base 5&ordm; MT</td><td class="c cons">RX; geralmente conserv.</td></tr>'
  u'<tr><td><b>Les&atilde;o de sindesmose</b></td><td class="c cir">CIR&Uacute;RGICO</td></tr>'
  u'<tr><td>Fratura desvio <b>&gt; 2 mm</b></td><td class="c cir">cir&uacute;rgico</td></tr>'
  u'<tr><td>Fratura espiral maleolar</td><td class="c cir">cir&uacute;rgico + sindesmose</td></tr>'
  u'</table>'))
POSTERS.append(dict(fn="TEME-Orto-Tornozelo-Parede", title=u"Tornozelo &amp; p&eacute; &mdash; como pensar (parede)",
  emoji=u"\U0001F9B6", h1=u"Tornozelo &amp; p&eacute;", tag=u"Entorse &middot; sindesmose &middot; Aquiles",
  accent="var(--terra)", accentbg="var(--terrabg)",
  img=u"[ reservado p/ sua figura: ligamentos laterais (LTFA, calcaneofibular), sindesmose e base do 5&ordm; metatarso ]",
  cards=u"\n".join(c)))

# ---------------- 2 · JOELHO ----------------
c = []
c.append(card("star", u"&#9733; Manobras do LCA &mdash; p&eacute;rolas dos &acirc;ngulos",
  u'<table class="dec">'
  u'<tr><td><b>Lachman</b> (+ sens&iacute;vel)</td><td class="c"><b>30&deg;</b> flex&atilde;o</td></tr>'
  u'<tr><td>Gaveta anterior</td><td class="c"><b>90&deg;</b> flex&atilde;o</td></tr>'
  u'<tr><td>Pivot shift (+ espec&iacute;fico)</td><td class="c">valgo+RI+flex&atilde;o</td></tr>'
  u'</table>'
  u'<p style="margin-top:3px"><b>Lachman = 30&deg; &middot; Gaveta = 90&deg;.</b> Pivot shift s&oacute; fica evidente <b>sob anestesia</b> &mdash; cite os tr&ecirc;s, mas <b>o que manda &eacute; Lachman</b>.</p>'))
c.append(card("", u"Anatomia &mdash; o essencial",
  u'<ul><li>Patela articula <b>s&oacute; com o f&ecirc;mur</b></li>'
  u'<li>Est&aacute;ticos = <b>ligamentos</b> &middot; din&acirc;micos = <b>m&uacute;sculos</b> (posterior de coxa forte poupa o LCA)</li>'
  u'<li><b>LCA</b> impede anterioriza&ccedil;&atilde;o da t&iacute;bia &middot; LCP o oposto</li>'
  u'<li>Menisco <b>externo "O"</b> &middot; <b>interno "C"</b></li>'
  u'<li>(Meniscofemorais Humphry-anterior / Wrisberg-posterior)</li></ul>'))
c.append(card("", u"Manobras do menisco",
  u'<div class="kv"><span><b>McMurray</b></span><b>sentado, flex&atilde;o + rota&ccedil;&atilde;o</b></div>'
  u'<div class="kv"><span><b>Apley</b></span><b>ventral, compress&atilde;o axial + rot.</b></div>'))
c.append(card("", u"Sinais que caem",
  u'<ul><li><b>Hemartrose aguda p&oacute;s-entorse = pensa LCA</b> (art&eacute;ria espiralada)</li>'
  u'<li><b>Condromal&aacute;cia patelar:</b> valgo din&acirc;mico cisalha a face interna da patela. Fator de risco n&ordm;1 = <b>diabetes</b></li>'
  u'<li><b>Tendinite patelar:</b> dor anterior, pior subindo escada, dor no <b>polo inferior da patela</b></li>'
  u'<li><b>Pata de ganso:</b> gr&aacute;cil + sart&oacute;rio + semitendinoso (medial, abaixo do joelho)</li></ul>'))
c.append(card("star", u"&#9733; Menisco &mdash; cir&uacute;rgico ou n&atilde;o?",
  u'<p>Regra: <b>conservar ao m&aacute;ximo, fazer o m&iacute;nimo</b>. O que define a meniscectomia &eacute; <b>estar TRAVANDO o joelho</b>.</p>'
  u'<p><b>Operar (trava):</b> <b>flap</b> intra-articular &middot; <b>al&ccedil;a de balde</b>.</p>'
  u'<p class="hot">N&atilde;o tirar &agrave; toa: intra-articular &rarr; 5 anos = 70% artrose; 10 anos = 100%.</p>'))
c.append(card("disc", u"&#9998; Discursiva &mdash; caso RTNM (rugby, 25a)",
  u'<p>Tackle, p&eacute; fixo, tor&ccedil;&atilde;o; suspeita de LCA + menisco medial.</p>'
  u'<p><b>a)</b> Exame: inspe&ccedil;&atilde;o/palpa&ccedil;&atilde;o + <b>Lachman (1&ordm;)</b>, gaveta, opc. pivot; menisco = <b>McMurray/Apley</b>.</p>'
  u'<p><b>b)</b> Complementar: <b>resson&acirc;ncia</b> (RX &eacute; p/ fratura aguda).</p>'
  u'<p><b>c)</b> Conduta: <b class="cir">LCA completo &rarr; cir&uacute;rgico</b>; <b>menisco &rarr; depende</b> (se travar, artroscopia). <span class="hot">N&atilde;o descreva o ato cir&uacute;rgico.</span></p>'))
c.append(card("", u"Retorno ao esporte &mdash; LCA",
  u'<p class="big">Futebol: n&atilde;o antes de 8 meses</p>'
  u'<p>Proje&ccedil;&atilde;o geral <b>6&ndash;12 meses</b> (osteointegra&ccedil;&atilde;o at&eacute; ~12m). Progn&oacute;stico: <b>padronize</b>.</p>'))
c.append(card("", u"Decis&atilde;o &mdash; joelho",
  u'<table class="dec">'
  u'<tr><td><b>LCA ruptura completa</b> (atleta)</td><td class="c cir">CIR&Uacute;RGICO</td></tr>'
  u'<tr><td>LCA incompleto, evoluindo bem</td><td class="c cons">conservador</td></tr>'
  u'<tr><td><b>Menisco travando</b> (flap/al&ccedil;a)</td><td class="c cir">cir&uacute;rgico</td></tr>'
  u'<tr><td>Menisco sem trava, cicatriz&aacute;vel</td><td class="c cons">conserv./sutura</td></tr>'
  u'<tr><td>Condromal&aacute;cia &middot; tendinite patelar</td><td class="c cons">conservador</td></tr>'
  u'</table>'))
POSTERS.append(dict(fn="TEME-Orto-Joelho-Parede", title=u"Joelho &mdash; como pensar (parede)",
  emoji=u"\U0001F9B5", h1=u"Joelho", tag=u"LCA &middot; menisco &middot; patela",
  accent="var(--blue)", accentbg="var(--bluebg)",
  img=u"[ reservado p/ sua figura: LCA/LCP, colaterais, meniscos (O externo, C interno) e aparelho extensor ]",
  cards=u"\n".join(c)))

# ---------------- 3 · OMBRO ----------------
c = []
c.append(card("star", u"&#9733; Manguito rotador &mdash; 4 m&uacute;sculos e seus testes",
  u'<table class="dec">'
  u'<tr><td><b>Supraespinhoso</b> (abdu&ccedil;&atilde;o)</td><td class="c">teste de <b>Jobe</b> (esvaziar a lata)</td></tr>'
  u'<tr><td><b>Subescapular</b> (rot. interna)</td><td class="c"><b>Gerber</b> / take-off</td></tr>'
  u'<tr><td><b>Infraespinhoso</b> (rot. externa)</td><td class="c">RE resistida 90&deg;</td></tr>'
  u'<tr><td><b>Redondo menor</b> (RE/adu&ccedil;&atilde;o)</td><td class="c">RE resistida</td></tr>'
  u'</table>'
  u'<p class="q" style="margin-top:2px">Maior amplitude de movimento do corpo &rarr; 4 estabilizadores.</p>'))
c.append(card("", u"Les&atilde;o SLAP (overuse do arremessador)",
  u'<p>SLAP = <b>S</b>uperior <b>L</b>abrum <b>A</b>nterior to <b>P</b>osterior. Acomete a <b>inser&ccedil;&atilde;o da cabe&ccedil;a longa do b&iacute;ceps</b> ("meio-dia" do labrum).</p>'
  u'<div class="kv"><span><b>Yergason</b></span><b>flex&atilde;o 90&deg;, PRONA&ccedil;&Atilde;O + supina&ccedil;&atilde;o resistida</b></div>'
  u'<div class="kv"><span><b>Speed</b></span><b>cotovelo em EXTENS&Atilde;O, SUPINA&ccedil;&Atilde;O, eleva&ccedil;&atilde;o resistida</b></div>'
  u'<p class="q">Handebol, beisebol, saque do t&ecirc;nis &mdash; alta demanda repetitiva.</p>'))
c.append(card("star", u"&#9733; Luxa&ccedil;&atilde;o &mdash; Bankart &times; Hill-Sachs",
  u'<p>Luxa&ccedil;&atilde;o mais comum = <b>anterior</b>. Perde a linearidade e <b>se sustenta</b> (entorse volta sozinho).</p>'
  u'<div class="kv"><span><b>Bankart</b></span><b>labrum antero-inferior</b></div>'
  u'<div class="kv"><span><b>Hill-Sachs</b></span><b>fratura da cabe&ccedil;a umeral posterior</b></div>'
  u'<p class="hot">Redu&ccedil;&atilde;o NEM sempre &eacute; f&aacute;cil; NEM por qualquer um. Sempre reavaliar (vaso/nervo, cartilagem).</p>'
  u'<p>Cir&uacute;rgico se <b>recidiva</b> importante.</p>'))
c.append(card("", u"S&iacute;ndrome do impacto &amp; outros",
  u'<ul><li><b>S&iacute;ndrome do impacto:</b> <b>dor noturna</b>, dificuldade de deitar sobre o lado</li>'
  u'<li>Pode cair: tendinite do supraespinhoso, bursite</li></ul>'))
c.append(card("star", u"&#9733; Capsulite adesiva = jovem DIAB&Eacute;TICO",
  u'<p class="big">Ombro doloroso + diab&eacute;tico &rarr; capsulite adesiva.</p>'
  u'<p>Fibrose/espessamento da c&aacute;psula, rigidez progressiva. Geralmente <b>autolimitada</b>, <b>n&atilde;o</b> cir&uacute;rgica. O gatilho na quest&atilde;o &eacute; sempre o <b>diabetes</b>.</p>'))
c.append(card("", u"Decis&atilde;o &mdash; ombro",
  u'<table class="dec">'
  u'<tr><td>Capsulite adesiva</td><td class="c cons">conservador (autolim.)</td></tr>'
  u'<tr><td>S&iacute;ndrome do impacto</td><td class="c cons">conservador</td></tr>'
  u'<tr><td>SLAP</td><td class="c cons">geralmente conserv.</td></tr>'
  u'<tr><td><b>Luxa&ccedil;&atilde;o com recidiva</b></td><td class="c cir">cir&uacute;rgico</td></tr>'
  u'<tr><td>Bankart &oacute;sseo / Hill-Sachs amplo</td><td class="c cir">cir&uacute;rgico</td></tr>'
  u'</table>'))
POSTERS.append(dict(fn="TEME-Orto-Ombro-Parede", title=u"Ombro &mdash; como pensar (parede)",
  emoji=u"\U0001F4AA", h1=u"Ombro", tag=u"Manguito &middot; SLAP &middot; luxa&ccedil;&atilde;o &middot; capsulite",
  accent="var(--terra)", accentbg="var(--terrabg)",
  img=u"[ reservado p/ sua figura: manguito rotador (4 m&uacute;sculos), labrum, Bankart e Hill-Sachs ]",
  cards=u"\n".join(c)))

# ---------------- 4 · QUADRIL ----------------
c = []
c.append(card("star", u"&#9733; FADIR &times; FABER &mdash; as duas manobras",
  u'<div class="kv"><span><b>FADIR</b> (Flex + ADu&ccedil;&atilde;o + Rot. Interna)</span><b>impacto f&ecirc;moro-acetabular</b></div>'
  u'<div class="kv"><span><b>FABER</b> (Flex + ABdu&ccedil;&atilde;o + Rot. Externa)</span><b>sacroil&iacute;aca</b></div>'
  u'<p style="margin-top:3px">Dor no impacto f&ecirc;moro-acetabular = movimento de <b>flex&atilde;o + rota&ccedil;&atilde;o interna (FADIR)</b>.</p>'))
c.append(card("", u"Impacto f&ecirc;moro-acetabular &mdash; tipos",
  u'<ul><li><b>CAM (came):</b> deformidade da cabe&ccedil;a/colo do f&ecirc;mur</li>'
  u'<li><b>PINCER (pin&ccedil;a):</b> sobrecobertura do acet&aacute;bulo</li>'
  u'<li><b>Misto:</b> o mais comum</li></ul>'
  u'<p>Dor no quadril com <b>rota&ccedil;&atilde;o interna</b> &rarr; pensa impacto.</p>'))
c.append(card("star", u"&#9733; Ligamento mais forte do corpo",
  u'<p class="big">Iliofemoral (Y de Bigelow)</p>'
  u'<p>Limita a extens&atilde;o do quadril. (pubofemoral e isquiofemoral completam a c&aacute;psula)</p>'))
c.append(card("disc", u"&#9998; Discursiva 2025 &mdash; impacto tipo CAM",
  u'<p>Deformidade acentuada, &acirc;ngulo alfa 60&deg;, <b>falha do tratamento conservador</b>.</p>'
  u'<p><b>Conduta:</b> reabilitou bem e <b>n&atilde;o</b> respondeu &rarr; <b class="cir">cir&uacute;rgico</b>. N&atilde;o insistir mais 6 meses de conservador.</p>'
  u'<p class="q">Modelo: LCA incompleto / menisco / impacto &mdash; falhou o conservador, opera.</p>'))
c.append(card("", u"Decis&atilde;o &mdash; quadril",
  u'<table class="dec">'
  u'<tr><td>Impacto f&ecirc;moro-acetabular inicial</td><td class="c cons">conservador (reab.)</td></tr>'
  u'<tr><td><b>Falha do conservador</b></td><td class="c cir">cir&uacute;rgico</td></tr>'
  u'<tr><td>Dor sacroil&iacute;aca</td><td class="c cons">conservador</td></tr>'
  u'</table>'))
POSTERS.append(dict(fn="TEME-Orto-Quadril-Parede", title=u"Quadril &mdash; como pensar (parede)",
  emoji=u"\U0001F574", h1=u"Quadril", tag=u"FADIR/FABER &middot; impacto CAM/pincer",
  accent="var(--blue)", accentbg="var(--bluebg)",
  img=u"[ reservado p/ sua figura: acet&aacute;bulo e cabe&ccedil;a femoral (CAM &times; pincer), &acirc;ngulo alfa e Y de Bigelow ]",
  cards=u"\n".join(c)))

# ---------------- 5 · COTOVELO & PUNHO ----------------
c = []
c.append(card("star", u"&#9733; Epicondilite lateral (tennis elbow)",
  u'<p class="big">Tend&atilde;o: extensor radial CURTO do carpo</p>'
  u'<p>Dor na face lateral do cotovelo, piora com extens&atilde;o de punho contra resist&ecirc;ncia.</p>'
  u'<p><b>Manobra de Cozen:</b> cotovelo 90&deg;, prona&ccedil;&atilde;o, extens&atilde;o de punho resistida &rarr; dor no epic&ocirc;ndilo lateral.</p>'
  u'<p class="q">Caiu 2 anos seguidos. PRP aprovado pelo CFM p/ epicondilite lateral.</p>'))
c.append(card("", u"Teste de Hook &mdash; b&iacute;ceps distal",
  u'<p>Avalia a <b>integridade do tend&atilde;o distal do b&iacute;ceps</b> na fossa antecubital.</p>'
  u'<p><b>Ruptura total</b> = n&atilde;o se engancha o tend&atilde;o. Resolu&ccedil;&atilde;o = <b class="cir">cir&uacute;rgica</b>. (comum em lutadores)</p>'))
c.append(card("", u"Jersey finger",
  u'<p><b>Avuls&atilde;o do tend&atilde;o flexor profundo dos dedos</b> (n&atilde;o &eacute; extensor).</p>'
  u'<p>Mecanismo: flex&atilde;o for&ccedil;ada vencida (agarrar kimono/camisa). Rugby, futebol americano, judo.</p>'))
c.append(card("", u"Punho &mdash; a lembrar",
  u'<ul><li>Les&atilde;o ligamentar escafo-semilunar</li>'
  u'<li>Fratura-luxa&ccedil;&atilde;o do semilunar</li></ul>'))
c.append(card("", u"Decis&atilde;o &mdash; cotovelo/punho",
  u'<table class="dec">'
  u'<tr><td>Epicondilite lateral</td><td class="c cons">conservador (exc&ecirc;ntrico / PRP)</td></tr>'
  u'<tr><td><b>Ruptura total do b&iacute;ceps distal</b></td><td class="c cir">cir&uacute;rgico</td></tr>'
  u'<tr><td>Jersey finger (avuls&atilde;o)</td><td class="c cir">geralmente cir&uacute;rgico</td></tr>'
  u'</table>'))
POSTERS.append(dict(fn="TEME-Orto-Cotovelo-Punho-Parede", title=u"Cotovelo &amp; punho &mdash; como pensar (parede)",
  emoji=u"\U0001F4AA", h1=u"Cotovelo &amp; punho", tag=u"Epicondilite &middot; Hook &middot; Jersey finger",
  accent="var(--terra)", accentbg="var(--terrabg)",
  img=u"[ reservado p/ sua figura: epic&ocirc;ndilo lateral / extensor radial curto, tend&atilde;o distal do b&iacute;ceps e flexor profundo dos dedos ]",
  cards=u"\n".join(c)))

# ---------------- 6 · COLUNA / LOMBAR & NEURO ----------------
c = []
c.append(card("star", u"&#9733; Lombalgia &mdash; os conceitos que caem",
  u'<ul><li>2&ordf; maior causa de consulta (s&oacute; perde p/ gripal)</li>'
  u'<li>~84% dos adultos t&ecirc;m em algum momento</li>'
  u'<li>Na maioria das vezes <b>autolimitada</b></li>'
  u'<li><b>Raramente</b> pren&uacute;ncio de doen&ccedil;a grave</li>'
  u'<li>Investigar se: <b>bandeiras vermelhas</b> (c&acirc;ncer/fator de risco, d&eacute;ficit neurol&oacute;gico)</li></ul>'))
c.append(card("", u"Dermátomos / mi&oacute;tomos (para-atleta)",
  u'<div class="kv"><span><b>C6</b></span><b>flex&atilde;o de cotovelo + extens&atilde;o de punho</b></div>'
  u'<div class="kv"><span><b>C7</b></span><b>extens&atilde;o de cotovelo + flex&atilde;o de punho</b></div>'
  u'<p class="q" style="margin-top:2px">N&iacute;vel da les&atilde;o &rarr; repercuss&atilde;o funcional. Oscila &mdash; n&atilde;o cai todo ano.</p>'))
c.append(card("", u"Coluna &mdash; contagem",
  u'<p>8 cervicais &middot; 12 tor&aacute;cicas &middot; 5 lombares &middot; sacrais &middot; 1 cocc&iacute;geo.</p>'
  u'<p>12 pares cranianos (I olfat&oacute;rio &hellip; XII hipoglosso).</p>'))
c.append(card("", u"Colar cervical &mdash; emerg&ecirc;ncia",
  u'<p>Imobiliza&ccedil;&atilde;o + maca r&iacute;gida &eacute; o padr&atilde;o.</p>'
  u'<p class="hot">Contraindicado quando N&Atilde;O se consegue alinhar a cabe&ccedil;a.</p>'))
c.append(card("", u"Costela &mdash; primeiros socorros",
  u'<ul><li>Retirar da atividade, imobilizar o arco costal, gelo local</li>'
  u'<li>Encaminhar p/ exame de imagem (magnitude / esp&iacute;cula)</li>'
  u'<li class="hot">Erro: mandar o atleta inclinar/mexer o tronco</li></ul>'))
POSTERS.append(dict(fn="TEME-Orto-Coluna-Parede", title=u"Coluna &amp; neuro &mdash; como pensar (parede)",
  emoji=u"\U0001F9B4", h1=u"Coluna &amp; neuro", tag=u"Lombalgia &middot; dermátomos &middot; cervical",
  accent="var(--blue)", accentbg="var(--bluebg)",
  img=u"[ reservado p/ sua figura: mapa de dermátomos (C6/C7) e coluna vertebral por segmentos ]",
  cards=u"\n".join(c)))

# ---------------- EMIT ----------------
for P in POSTERS:
    html = (HEAD.replace("__TITLE__", P["title"]).replace("__EMOJI__", P["emoji"])
            .replace("__H1__", P["h1"]).replace("__TAG__", P["tag"])
            .replace("__ACCENT__", P["accent"]).replace("__ACCENTBG__", P["accentbg"])
            .replace("__IMG__", P["img"]).replace("__CARDS__", P["cards"]))
    io.open(P["fn"]+".html", "w", encoding="utf-8").write(html)
    print("escrito:", P["fn"]+".html")
