# -*- coding: utf-8 -*-
import io

HEAD = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
<title>__TITLE__</title>
<style>
  @page{ size: A3 portrait; margin: 11mm; }
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#141412;--body:#2b2b28;--mut:#6a6a62;--line:#d9d3c6;--paper:#fbf9f4;
        --indigo:#3b5bdb;--indigobg:#eef1fb;--red:#c2453a;--redbg:#fbeeec;--green:#3f7d5f;--greenbg:#eef4ef;
        --gold:#b3841f;--goldbg:#faf3e3;--terra:#b5623a;--terrabg:#faf0ea;--blue:#2f6f8f;--bluebg:#eaf2f6;--accent:__ACCENT__}
  html,body{background:#fff;font-family:'Inter',system-ui,sans-serif;color:var(--body);font-size:11px;line-height:1.38}
  .head{display:flex;align-items:baseline;gap:14px;border-bottom:3px solid var(--accent);padding-bottom:6px;margin-bottom:9px}
  .head .em{font-size:32px;line-height:1}
  .head h1{font-family:'Playfair Display',Georgia,serif;font-size:30px;font-weight:800;color:var(--ink);line-height:1}
  .head .kick{font-family:'JetBrains Mono',monospace;font-size:9px;letter-spacing:.13em;text-transform:uppercase;color:var(--accent)}
  .head .tag{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:9px;color:var(--mut);text-align:right;line-height:1.4}
  .lead{background:var(--goldbg);border:1.5px solid var(--gold);border-radius:6px;padding:8px 12px;margin-bottom:9px;font-size:11.5px}
  .lead b{color:var(--ink)}
  .cols{column-count:2;column-gap:11px}
  .card{break-inside:avoid;border:1px solid var(--line);border-radius:6px;padding:7px 10px 8px;margin:0 0 9px;background:var(--paper);border-left:4px solid var(--jc)}
  .h{font-family:'JetBrains Mono',monospace;font-size:10.5px;letter-spacing:.04em;text-transform:uppercase;font-weight:600;margin-bottom:5px;display:block;color:var(--jc)}
  .card p{margin:0 0 3px} .card b{color:var(--ink)}
  ul{list-style:none;margin:0} li{margin:0 0 3px;padding-left:11px;position:relative}
  li::before{content:"\\2022";position:absolute;left:1px;color:var(--mut)}
  .kv{display:flex;justify-content:space-between;gap:9px;border-bottom:1px dotted #ddd6c8;padding:2.5px 0}
  .kv b{color:var(--ink);text-align:right;white-space:nowrap}
  .hot{color:var(--red);font-weight:700} .ok{color:var(--green);font-weight:700}
  .num{font-family:'Playfair Display',Georgia,serif;font-weight:700;color:var(--ink)}
  .mold{border-left:4px solid var(--indigo);background:var(--indigobg)} .mold .h{color:var(--indigo)}
  .foot{font-family:'JetBrains Mono',monospace;font-size:9px;color:var(--mut);margin-top:6px;border-top:1px solid var(--line);padding-top:6px}
</style></head><body>
<div class="head"><div class="em">__EMOJI__</div>
  <div><div class="kick">TEME 2026 &middot; roteiro de v&eacute;spera &middot; gatilho de mem&oacute;ria</div><h1>__H1__</h1></div>
  <div class="tag">passe o olho hoje &amp; 10 min antes<br>voc&ecirc; j&aacute; estudou &mdash; isto s&oacute; reativa</div>
</div>
__LEAD__
<div class="cols">
__CARDS__
</div>
<div class="foot">TEME 2026 &middot; roteiro de recorr&ecirc;ncia (o que mais cai) &middot; material de estudo pessoal &middot; n&atilde;o substitui o conte&uacute;do completo</div>
</body></html>"""

def card(jc,h,body): return u'<div class="card" style="--jc:%s"><span class="h">%s</span>%s</div>'%(jc,h,body)
def mold(h,body): return u'<div class="card mold"><span class="h">%s</span>%s</div>'%(h,body)

# ==================== OBJETIVAS ====================
TE, BL, GD, RD, GR = "var(--terra)","var(--blue)","var(--gold)","var(--red)","var(--green)"
c=[]
c.append(card(BL,u"Ergoespirometria / TCPE",
  u'<div class="kv"><span>Teste M&Aacute;XIMO</span><b>plat&ocirc; VO&#8322; &middot; RER &gt;<span class="num">1,10</span></b></div>'
  u'<div class="kv"><span class="hot">FC N&Atilde;O</span><b class="hot">n&atilde;o &eacute; crit&eacute;rio de m&aacute;ximo</b></div>'
  u'<div class="kv"><span>Mau progn&oacute;stico</span><b>VE/VCO&#8322; slope &gt;<span class="num">35</span></b></div>'
  u'<div class="kv"><span>Reserva ventilat.</span><b>&gt;20% circulat. &middot; &lt;20% ventil.</b></div>'
  u'<div class="kv"><span>1 MET</span><b><span class="num">3,5</span> mL/kg/min</b></div>'
  u'<div class="kv"><span>Pulso de O&#8322;</span><b>VO&#8322;/FC</b></div>'
  u'<div class="kv"><span>FC recupera&ccedil;&atilde;o</span><b>cai 12&ndash;18/1&ordm;min (&lt;12 ruim)</b></div>'
  u'<div class="kv"><span>Limiares (lactato)</span><b>1&ordm; ~2 &middot; 2&ordm;/OBLA ~4 mmol</b></div>'
  u'<div class="kv"><span>Interromper PAS</span><b>&#8805;250 AHA / 260 ACC</b></div>'))
c.append(card(RD,u"ECG do atleta (Seattle / Drezner)",
  u'<p><b class="ok">Normal no atleta (n&atilde;o investiga):</b> bradi sinusal, BAV 1&ordm;, BRD incompleto, repolariza&ccedil;&atilde;o precoce, voltagem isolada de HVE.</p>'
  u'<p><b class="hot">Anormal (investiga):</b> invers&atilde;o de T (exceto V1&ndash;V2), infra-ST, Q patol&oacute;gica, BRE, <b>QT longo</b>, pr&eacute;-excita&ccedil;&atilde;o/WPW, Brugada, ESV frequentes.</p>'
  u'<p>Atualiza&ccedil;&atilde;o: <b>BRD completo</b> agora pede aten&ccedil;&atilde;o (DAVD).</p>'))
c.append(card(TE,u"Ortopedia · joelho",
  u'<div class="kv"><span>+ sens&iacute;vel LCA</span><b>Lachman <span class="num">30&deg;</span></b></div>'
  u'<div class="kv"><span>Gaveta anterior</span><b><span class="num">90&deg;</span></b></div>'
  u'<div class="kv"><span>+ espec&iacute;fico LCA</span><b>pivot shift (s&oacute; sob anestesia)</b></div>'
  u'<div class="kv"><span>Menisco: opera se</span><b>TRAVA (flap/al&ccedil;a de balde)</b></div>'
  u'<div class="kv"><span>Hemartrose aguda</span><b>= LCA</b></div>'
  u'<div class="kv"><span>Menisco O/C</span><b>externo O &middot; interno C</b></div>'
  u'<div class="kv"><span>Retorno LCA futebol</span><b><span class="num">8</span> meses</b></div>'))
c.append(card(TE,u"Ortopedia · tornozelo",
  u'<div class="kv"><span>Mais comum</span><b>invers&atilde;o &rarr; talofibular ant.</b></div>'
  u'<div class="kv"><span class="hot">SINDESMOSE</span><b class="hot">= CIR&Uacute;RGICO</b></div>'
  u'<div class="kv"><span>Fase 1</span><b>PRICE</b></div>'
  u'<div class="kv"><span>Thompson +</span><b>SEM flex&atilde;o plantar (= ruptura)</b></div>'
  u'<div class="kv"><span>Desvio fratura</span><b>&gt;2mm &rarr; cir&uacute;rgico</b></div>'
  u'<div class="kv"><span>Palpar</span><b>base do 5&ordm; metatarso</b></div>'))
c.append(card(TE,u"Ortopedia · ombro / quadril / cotovelo",
  u'<div class="kv"><span>Supraespinhoso</span><b>Jobe</b></div>'
  u'<div class="kv"><span>Subescapular</span><b>Gerber</b></div>'
  u'<div class="kv"><span>SLAP (b&iacute;ceps)</span><b>Yergason / Speed</b></div>'
  u'<div class="kv"><span>Luxa&ccedil;&atilde;o ant.</span><b>Bankart + Hill-Sachs</b></div>'
  u'<div class="kv"><span>Ombro + diab&eacute;tico</span><b>capsulite adesiva</b></div>'
  u'<div class="kv"><span>Impacto FA / sacroil.</span><b>FADIR / FABER</b></div>'
  u'<div class="kv"><span>Epicondilite lateral</span><b>extensor radial curto / Cozen</b></div>'
  u'<div class="kv"><span>+ forte do corpo</span><b>iliofemoral (Y de Bigelow)</b></div>'))
c.append(card(GR,u"Morte s&uacute;bita &amp; triagem",
  u'<div class="kv"><span>Jovem &lt;35a</span><b>cardiomiopatia hipertr&oacute;fica*</b></div>'
  u'<div class="kv"><span>&gt;35a</span><b>DAC (ateroscler&oacute;tica)</b></div>'
  u'<div class="kv"><span>Bola no t&oacute;rax</span><b>commotio cordis</b></div>'
  u'<p class="hot">*anomalia coron&aacute;ria tamb&eacute;m entre as principais no jovem. Triagem europeia/FIFA inclui ECG.</p>'))
c.append(card(GD,u"Doping / WADA",
  u'<p><b>Sempre proibidas:</b> S1 anab&oacute;licos &middot; S2 horm&ocirc;nios/EPO &middot; S4 moduladores metab./hormonais &middot; S5 diur&eacute;ticos e mascarantes.</p>'
  u'<div class="kv"><span>Beta-bloq.</span><b>proibido em precis&atilde;o (tiro/arco)</b></div>'
  u'<div class="kv"><span>Glicocorticoide</span><b>sist&ecirc;mico proibido EM competi&ccedil;&atilde;o</b></div>'
  u'<div class="kv"><span>Cafe&iacute;na</span><b>monitorada, N&Atilde;O proibida</b></div>'
  u'<div class="kv"><span>Diur&eacute;tico</span><b>mascarante</b> &middot; <span>AUT</span><b>= TUE</b></div>'))
c.append(card(GR,u"Emerg&ecirc;ncias &amp; nutri&ccedil;&atilde;o",
  u'<ul><li>PCR: <b>RCP + DEA precoce</b></li>'
  u'<li><b>Hipertermia por esfor&ccedil;o:</b> resfriar PRIMEIRO (imers&atilde;o), transportar depois</li>'
  u'<li>Colar cervical: contraindicado se <b>n&atilde;o alinha a cabe&ccedil;a</b></li>'
  u'<li>CHO endurance: <b>30&ndash;60 g/h</b></li>'
  u'<li><b>RED-S</b> = baixa disponibilidade energ&eacute;tica (tr&iacute;ade + amplo)</li></ul>'))
OBJ_LEAD=u'<div class="lead"><b>&#9733; Como usar:</b> isto responde por <b>reconhecimento</b> &mdash; leia devagar uma vez hoje e bata o olho amanh&atilde;. Na prova objetiva, a maioria se resolve por <b>elimina&ccedil;&atilde;o</b>: ache o n&uacute;mero/gatilho, exclua o absurdo, marque. N&atilde;o precisa lembrar tudo &mdash; precisa <b>reconhecer</b>.</div>'

# ==================== DISCURSIVAS ====================
d=[]
d.append(mold(u"&#9733; A regra de ouro (Franz repetiu o dia todo)",
  u'<p>Responda como <b>M&Eacute;DICO DO ESPORTE</b>, com <b>OBJETIVIDADE</b>. <b class="hot">N&Atilde;O descreva o ato cir&uacute;rgico</b> (tipo de enxerto, parafuso, osteoss&iacute;ntese). Deixe evidente que voc&ecirc; sabe e <b>direcione a conduta</b>. N&atilde;o tente esgotar o assunto &mdash; o excesso confunde e gasta tempo.</p>'))
d.append(mold(u"Molde 1 &middot; EXAME F&Iacute;SICO",
  u'<p><b>Inspe&ccedil;&atilde;o &rarr; palpa&ccedil;&atilde;o &rarr; manobras espec&iacute;ficas.</b></p>'
  u'<p>Ex. joelho: inspe&ccedil;&atilde;o/edema &rarr; palpa interlinha &rarr; <b>Lachman (30&deg;)</b>, gaveta, McMurray/Apley. Cite as manobras pelo nome &mdash; mostra dom&iacute;nio.</p>'))
d.append(mold(u"Molde 2 &middot; EXAME COMPLEMENTAR",
  u'<div class="kv"><span>Fratura aguda?</span><b>Raio-X (1&ordm;, sempre)</b></div>'
  u'<div class="kv"><span>Ligamento/menisco/tend&atilde;o</span><b>Resson&acirc;ncia</b></div>'
  u'<p class="hot">Errado: pedir RM "de cara". Primeiro RX (fratura, base do 5&ordm; MT).</p>'))
d.append(mold(u"Molde 3 &middot; CONDUTA (cir&uacute;rgico &times; n&atilde;o)",
  u'<p>Foco = <b>evitar cirurgia</b>, mas o cir&uacute;rgico &eacute; <b>indiscut&iacute;vel</b>. Diga o <b>norteador</b>:</p>'
  u'<div class="kv"><span>Sindesmose</span><b class="hot">cir&uacute;rgico</b></div>'
  u'<div class="kv"><span>LCA completo (atleta)</span><b class="hot">cir&uacute;rgico</b></div>'
  u'<div class="kv"><span>Menisco que TRAVA</span><b class="hot">cir&uacute;rgico</b></div>'
  u'<div class="kv"><span>Falha do conservador</span><b class="hot">cir&uacute;rgico</b></div>'
  u'<p>Sen&atilde;o: <b class="ok">conservador</b> (PRICE, reabilita&ccedil;&atilde;o, exc&ecirc;ntrico).</p>'))
d.append(mold(u"Molde 4 &middot; PROGN&Oacute;STICO / RETORNO",
  u'<p class="num" style="font-size:10px">"Depende do indiv&iacute;duo, do procedimento cir&uacute;rgico, do p&oacute;s-operat&oacute;rio e da reabilita&ccedil;&atilde;o."</p>'
  u'<p><b>Padronize</b> &mdash; n&atilde;o crave n&uacute;mero. Refer&ecirc;ncia: LCA <b>6&ndash;12 meses</b> (futebol n&atilde;o antes de <b>8m</b>, osteointegra&ccedil;&atilde;o).</p>'))
d.append(card(BL,u"Discursiva de ERGO (a mais provável)",
  u'<p>Interpretar tra&ccedil;ado/tabela do TCPE. Diga: <b>foi m&aacute;ximo?</b> (RER&gt;1,10, plat&ocirc;), <b>onde est&atilde;o os limiares</b> (VE/VO&#8322; sobe = 1&ordm;; VE/VCO&#8322; sobe = 2&ordm;), <b>tipo de limita&ccedil;&atilde;o</b> (reserva vent. &gt;/&lt;20%) e <b>progn&oacute;stico</b> (VE/VCO&#8322; slope, VO&#8322; pico).</p>'
  u'<p class="hot">Aqui, diferente da orto, VOC&Ecirc; PRECISA escrever/justificar cada valor.</p>'))
d.append(card(RD,u"Discursiva de ECG do atleta",
  u'<p>Classifique: <b>normal do atleta</b> vs <b>anormal (investiga)</b>. Se anormal, diga a hip&oacute;tese (HCM, DAVD, QT longo, WPW, Brugada) e o pr&oacute;ximo passo (eco, RM, Holter, teste).</p>'))
d.append(card(TE,u"Temas discursivos recorrentes",
  u'<ul><li><b>Entorse/fratura de tornozelo</b> (sindesmose, RX, retorno)</li>'
  u'<li><b>Les&atilde;o de joelho</b> (LCA + menisco, exame, conduta)</li>'
  u'<li><b>Ergoespirometria</b> (interpreta&ccedil;&atilde;o)</li>'
  u'<li><b>ECG do atleta</b></li>'
  u'<li><b>Ruptura de Aquiles / Thompson</b></li>'
  u'<li>Impacto f&ecirc;moro-acetabular (falha do conservador)</li></ul>'))
d.append(card(GR,u"Checklist de 10 seg antes de escrever",
  u'<ul><li>Li <b>todos os itens</b> (a, b, c)? Responda cada um no seu campo.</li>'
  u'<li>Respondi <b>o que foi perguntado</b> (n&atilde;o o que sei a mais)?</li>'
  u'<li>Citei <b>manobra/exame pelo nome</b>?</li>'
  u'<li>Dei a <b>conduta</b> (cir&uacute;rgico &times; conservador + norteador)?</li>'
  u'<li>Progn&oacute;stico <b>padronizado</b>, sem cravar n&uacute;mero?</li>'
  u'<li>Fui <b>objetivo</b> (sem descrever ato cir&uacute;rgico)?</li></ul>'))
DISC_LEAD=u'<div class="lead"><b>&#9733; A verdade sobre discursiva:</b> ela n&atilde;o se decora &mdash; se <b>responde por molde</b>. Se voc&ecirc; internalizar os 4 moldes (exame &rarr; complementar &rarr; conduta &rarr; progn&oacute;stico), responde <b>qualquer</b> quest&atilde;o nova. Objetividade vale mais que profundidade.</div>'

DOCS=[
  dict(fn="TEME-Roteiro-Objetivas", title=u"Roteiro de v&eacute;spera &mdash; OBJETIVAS", emoji=u"☑️",
       h1=u"Objetivas &mdash; o que mais cai", accent="var(--blue)", lead=OBJ_LEAD, cards=u"\n".join(c)),
  dict(fn="TEME-Roteiro-Discursivas", title=u"Roteiro de v&eacute;spera &mdash; DISCURSIVAS", emoji=u"✍️",
       h1=u"Discursivas &mdash; moldes de resposta", accent="var(--indigo)", lead=DISC_LEAD, cards=u"\n".join(d)),
]
for P in DOCS:
    html=(HEAD.replace("__TITLE__",P["title"]).replace("__EMOJI__",P["emoji"]).replace("__H1__",P["h1"])
          .replace("__ACCENT__",P["accent"]).replace("__LEAD__",P["lead"]).replace("__CARDS__",P["cards"]))
    io.open(P["fn"]+".html","w",encoding="utf-8").write(html)
    print("escrito:",P["fn"]+".html")
