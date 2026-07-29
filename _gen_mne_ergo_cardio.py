# -*- coding: utf-8 -*-
import io

HEAD = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@600&display=swap" rel="stylesheet">
<title>__TITLE__</title>
<style>
  @page{ size: A3 portrait; margin: 10mm; }
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#141412;--body:#2b2b28;--mut:#6a6a62;--line:#d9d3c6;--paper:#fbf9f4;--red:#c2453a;--green:#3f7d5f}
  html,body{background:#fff;font-family:'Inter',system-ui,sans-serif;color:var(--body);font-size:10px;line-height:1.34}
  .head{display:flex;align-items:baseline;gap:13px;border-bottom:3px solid var(--ink);padding-bottom:5px;margin-bottom:9px}
  .head .em{font-size:28px;line-height:1}
  .head h1{font-family:'Playfair Display',Georgia,serif;font-size:27px;font-weight:800;color:var(--ink);line-height:1}
  .head .kick{font-family:'JetBrains Mono',monospace;font-size:8.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--mut)}
  .head .tag{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:8.5px;color:var(--mut);text-align:right;line-height:1.4}
  .cols{column-count:2;column-gap:10px}
  .sec{break-inside:avoid;border:1px solid var(--line);border-radius:6px;margin:0 0 9px;background:var(--paper);border-left:4px solid var(--c);overflow:hidden}
  .sh{display:flex;align-items:center;gap:7px;background:var(--c);color:#fff;padding:4px 9px}
  .sh .se{font-size:14px} .sh .st{font-family:'Playfair Display',Georgia,serif;font-weight:800;font-size:14px}
  table.mt{width:100%;border-collapse:collapse}
  table.mt td{border-top:1px solid #e6e0d3;padding:4px 8px;vertical-align:top;font-size:9.5px}
  table.mt td.fato{width:31%;color:var(--mut);font-weight:600}
  table.mt td.mne b{color:var(--ink)}
  table.mt tr:first-child td{border-top:0}
  .hot{color:var(--red);font-weight:700} .ok{color:var(--green);font-weight:700}
  .foot{font-family:'JetBrains Mono',monospace;font-size:8px;color:var(--mut);margin-top:6px;border-top:1px solid var(--line);padding-top:5px}
</style></head><body>
<div class="head"><div class="em">__EMOJI__</div>
  <div><div class="kick">__KICK__</div><h1>__H1__</h1></div>
  <div class="tag">o fato &agrave; esquerda &middot; o gancho &agrave; direita<br>leia o gancho em voz alta &mdash; repita 3&times;</div>
</div>
<div class="cols">
__BODY__
</div>
<div class="foot">__FOOT__</div>
</body></html>"""

def sechtml(titulo,emoji,cor,itens):
    rows="".join('<tr><td class="fato">%s</td><td class="mne">%s</td></tr>'%(f,m) for (f,m) in itens)
    return ('<div class="sec" style="--c:%s">'
            '<div class="sh"><span class="se">%s</span><span class="st">%s</span></div>'
            '<table class="mt"><tbody>%s</tbody></table></div>')%(cor,emoji,titulo,rows)

BL,GD,RD,GR,PU,TE = "#2f6f8f","#b3841f","#c2453a","#3f7d5f","#8a4b8f","#b5623a"

# ============ ERGOESPIROMETRIA ============
ERGO = [
("A pergunta-mestra: quem limitou?","&#9733;",GD,[
  ("A &aacute;rvore de 2 perguntas","<b>1) Sobrou f&ocirc;lego? 2) O cora&ccedil;&atilde;o deu sinal?</b>"),
  ("A frase que resolve tudo","<b>&#8220;Sobra f&ocirc;lego = CORA&Ccedil;&Atilde;O. Falta f&ocirc;lego = PULM&Atilde;O.&#8221;</b>"),
  ("Reserva ventilat&oacute;ria","<b>&gt;20% sobrou &rarr; circulat&oacute;ria</b> &middot; <b>&lt;20% esgotou &rarr; ventilat&oacute;ria</b>"),
  ("Vascular pulmonar","<b>VE/VCO&#8322; nas alturas + PetCO&#8322; no ch&atilde;o + dessatura</b>"),
]),
("Foi m&aacute;ximo? (o carimbo)","&#9989;",GR,[
  ("RER","<b>R de RER = R de Real. Passou de 1,10, o teste &eacute; real</b> (m&aacute;ximo)"),
  ("Se n&atilde;o chegou a 1,10","<b>Ou o pulm&atilde;o travou antes, ou n&atilde;o fez for&ccedil;a</b> (exame n&atilde;o conclui)"),
  ("FC n&atilde;o vale","<b class='hot'>FC N&Atilde;O &eacute; crit&eacute;rio de m&aacute;ximo</b>"),
  ("Dura&ccedil;&atilde;o ideal","<b>8 a 12 minutos</b> (rampa no atleta)"),
]),
("Os dois limiares","&#128200;",BL,[
  ("O gancho das letras","<b>1&ordm; limiar tem &#8220;O&#8221; de Oxig&ecirc;nio &rarr; VE/VO&#8322; e PetO&#8322;</b> &middot; <b>2&ordm; limiar tem &#8220;C&#8221; de Carb&ocirc;nico &rarr; VE/VCO&#8322; e PetCO&#8322;</b>"),
  ("Dire&ccedil;&atilde;o das curvas","<b>PetO&#8322; sobe (inflex&atilde;o) no 1&ordm;</b> &middot; <b>PetCO&#8322; cai (deflex&atilde;o) no 2&ordm;</b>"),
  ("Por que o 1&ordm; acontece","<b>Lactato tamponado pelo bicarbonato &rarr; CO&#8322; extra &rarr; ventila mais</b>"),
  ("Por que o 2&ordm; acontece","<b>A acidose venceu o tamp&atilde;o &rarr; hiperventila</b> (compensa&ccedil;&atilde;o respirat&oacute;ria)"),
  ("Lactato","<b>1&ordm; = 2 mmol &middot; 2&ordm; (OBLA) = 4 mmol</b> (2 e 4, na ordem)"),
  ("&#9888; Detalhe da prova 2025","<b>No 2&ordm; limiar o VE/VO&#8322; TAMB&Eacute;M sobe de novo</b> (o VE/VO&#8322; tem 2 momentos; o VE/VCO&#8322; s&oacute; 1)"),
]),
("Progn&oacute;stico &mdash; os 3 do mau agouro","&#9888;",RD,[
  ("Decore os tr&ecirc;s","<b>VE/VCO&#8322; slope &gt; 35 &middot; VO&#8322; pico baixo &middot; reserva ventilat&oacute;ria &lt; 20%</b>"),
  ("Pulso de O&#8322;","<b>VO&#8322;/FC = sangue por batida.</b> Achatou = <b>volume sist&oacute;lico fraco = cora&ccedil;&atilde;o</b>"),
  ("&Delta;VO&#8322;/&Delta;Watt","<b>Aumentei a carga e o VO&#8322; n&atilde;o subiu = bomba insuficiente</b>"),
  ("FC na recupera&ccedil;&atilde;o","<b>Cai 12&ndash;18 no 1&ordm; min; menos de 12 = ruim</b>"),
]),
("F&oacute;rmulas &amp; n&uacute;meros","&#128290;",PU,[
  ("1 MET","<b>3,5</b> mL/kg/min (todo mundo igual em repouso)"),
  ("Pulso de O&#8322;","<b>VO&#8322; &divide; FC</b>"),
  ("Duplo produto","<b>FC &times; PAS = consumo do mioc&aacute;rdio</b>"),
  ("Fick","<b>VO&#8322; = D&eacute;bito &times; dif(a-v)O&#8322;</b> &mdash; <i>bomba &times; extra&ccedil;&atilde;o</i>"),
  ("Karvonen","<b>(FCm&aacute;x &minus; FCrep) &times; % + FCrep</b> &mdash; <b class='hot'>o erro &eacute; esquecer de somar o repouso</b>"),
  ("Rela&ccedil;&atilde;o de ouro","<b>%FCR &asymp; %VO&#8322;R</b>"),
  ("PAS","<b>hiperreativa &#8805;220 &middot; interrompe &#8805;250</b> &middot; PAD sobe &#8804;10"),
]),
("Substrato &amp; fibras","&#9917;",TE,[
  ("Ordem do recrutamento","<b>Do menor pro maior: I &rarr; IIa &rarr; IIx</b> (princ&iacute;pio do tamanho)"),
  ("Substrato no teste","<b>Repouso = gordura &rarr; sobe a carga = carboidrato</b> (crossover)"),
  ("&#9888; Pegadinha","<b>No TESTE incremental a gordura N&Atilde;O volta</b>; ela s&oacute; volta em <b>carga fixa por muito tempo</b>"),
  ("RER e substrato","<b>0,70 = gordura &middot; 1,00 = carboidrato</b>"),
]),
]

# ============ CARDIOLOGIA ============
CARDIO = [
("Morte s&uacute;bita &mdash; o divisor de &aacute;guas","&#9733;",RD,[
  ("A idade decide","<b>Jovem (&lt;35) = m&uacute;sculo doente (CMH)</b> &middot; <b>Velho (&gt;35) = cano entupido (DAC)</b>"),
  ("N&uacute;meros do jovem","<b>CMH 36% &middot; coron&aacute;ria an&ocirc;mala 17%</b>"),
  ("Cora&ccedil;&atilde;o NORMAL na necr&oacute;psia","<b>Pensa CANAL: canalopatias &mdash; Brugada e QT longo</b> (+ estimulantes/coca&iacute;na)"),
  ("Commotio cordis","<b>Bolada no peito na hora errada</b> (in&iacute;cio da onda T), cora&ccedil;&atilde;o normal &rarr; FV"),
  ("S&iacute;ncope","<b>DURANTE o esfor&ccedil;o = grave</b> (morte s&uacute;bita abortada) &middot; <b>DEPOIS, com pr&oacute;dromo = benigna</b>"),
]),
("ECG do atleta","&#128147;",BL,[
  ("O que &eacute; normal","<b>Devagar e forte</b>: bradicardia, BAV 1&ordm;, BRD incompleto, repolariza&ccedil;&atilde;o precoce, voltagem alta isolada"),
  ("O que &eacute; anormal","<b>T invertida &middot; infra de ST &middot; Q patol&oacute;gica &middot; BRE &middot; QT longo &middot; WPW &middot; Brugada</b>"),
  ("Borderline 2017","<b>BRD COMPLETO + sobrecarga atrial esquerda</b> (2 achados = investiga)"),
  ("Regra do lado","<b>Bloqueio &agrave; DIREITA pode; &agrave; ESQUERDA nunca</b> (BRE = sempre anormal)"),
  ("QT longo","<b>&gt;440 ms homem &middot; &gt;460 ms mulher</b>"),
  ("Brugada","<b>V1&ndash;V2 com tobog&atilde;</b> (supra descendente + T invertida)"),
]),
("Cora&ccedil;&atilde;o de atleta &times; doen&ccedil;a","&#129505;",PU,[
  ("Septo","<b>at&eacute; 12 fisiol&oacute;gico &middot; 13&ndash;15 zona cinzenta &middot; &#8805;15 patol&oacute;gico</b>"),
  ("Tipo de hipertrofia","<b>Aer&oacute;bio enche (volume) &rarr; EXC&Ecirc;NTRICA</b> &middot; <b>For&ccedil;a aperta (press&atilde;o) &rarr; CONC&Ecirc;NTRICA</b>"),
  ("Destreino resolve?","<b>Cora&ccedil;&atilde;o de atleta regride com 4&ndash;6 semanas sem treino</b>; doen&ccedil;a n&atilde;o"),
  ("Zona cinzenta","<b>RM + gen&eacute;tica + teste &rarr; decis&atilde;o compartilhada</b>"),
]),
("Fisiologia cardiovascular","&#128200;",GR,[
  ("VO&#8322; (Fick)","<b>VO&#8322; = (FC &times; VS) &times; dif(a-v)O&#8322;</b>"),
  ("Quem manda no VO&#8322;m&aacute;x","<b>D&eacute;bito card&iacute;aco</b> &mdash; e no atleta o que difere &eacute; o <b>VOLUME SIST&Oacute;LICO</b> (FCm&aacute;x &eacute; igual)"),
  ("Destreino","<b>Primeiro cai o volume sist&oacute;lico</b>"),
  ("Plat&ocirc; do VS no esfor&ccedil;o","<b>Pr&eacute;-carga limita</b> (+ FC alta encurta o enchimento)"),
  ("S&iacute;ncope p&oacute;s-esfor&ccedil;o","<b>Parou de repente &rarr; sangue empo&ccedil;a na perna &rarr; pr&eacute;-carga despenca</b> (fa&ccedil;a cool-down)"),
  ("PA","<b>PA = d&eacute;bito &times; resist&ecirc;ncia perif&eacute;rica</b>"),
]),
("Isquemia &amp; reabilita&ccedil;&atilde;o","&#129658;",TE,[
  ("Crit&eacute;rio de isquemia","<b>Infra de ST &#8805; 1 mm</b> horizontal/descendente a 60&ndash;80 ms do ponto J"),
  ("Duke","<b>tempo &minus; 5&times;infra &minus; 4&times;angina</b>"),
  ("Sinal mais grave no teste","<b>PAS que CAI com o esfor&ccedil;o</b> (falha de bomba)"),
  ("Melhor preditor de sobrevida","<b>Capacidade funcional (METs)</b>"),
  ("Weber","<b>A &gt;20 &middot; B 16&ndash;20 &middot; C 10&ndash;16 &middot; D &lt;10</b>"),
  ("Transplante","<b>VO&#8322; pico &lt; 14</b> (&lt;12 se em beta-bloqueador)"),
]),
("Receptores &amp; f&aacute;rmacos","&#128138;",GD,[
  ("Beta-1 &times; beta-2","<b>1 cora&ccedil;&atilde;o (1 cora&ccedil;&atilde;o s&oacute;) &middot; 2 pulm&otilde;es</b> &mdash; &beta;1 crono/inotropismo, &beta;2 broncodilata"),
  ("Alfa-1","<b>vasoconstri&ccedil;&atilde;o</b>"),
  ("Neurotransmissor","<b>NORadrenalina &eacute; a do NERVO</b>; adrenalina &eacute; horm&ocirc;nio (adrenal)"),
  ("Atleta hipertenso","<b class='hot'>Evitar beta-bloqueador</b> (derruba a pot&ecirc;ncia aer&oacute;bia) e diur&eacute;tico (mascarante)"),
  ("Se usa beta-bloqueador","<b>Prescreve por RPE/Borg</b>, n&atilde;o por FC"),
]),
]

DOCS = [
 dict(fn="TEME-Ergo-Mnemonicos-A3", title=u"Ergoespirometria &mdash; mnem&ocirc;nicos (A3)", emoji=u"&#129985;", h1=u"Ergoespirometria &mdash; mnem&ocirc;nicos pra grudar",
      kick=u"TEME 2026 &middot; ergoespirometria/TCPE &middot; ganchos de mem&oacute;ria &middot; estudo A3",
      foot=u"TEME 2026 &middot; ganchos mnem&ocirc;nicos &middot; aula do Prof. Franz + provas 2024&ndash;2025 + Wasserman/McArdle &middot; material de estudo pessoal",
      secs=ERGO),
 dict(fn="TEME-Cardio-Mnemonicos-A3", title=u"Cardiologia do esporte &mdash; mnem&ocirc;nicos (A3)", emoji=u"&#10084;", h1=u"Cardiologia do esporte &mdash; mnem&ocirc;nicos pra grudar",
      kick=u"TEME 2026 &middot; cardiologia do esporte &middot; ganchos de mem&oacute;ria &middot; estudo A3",
      foot=u"TEME 2026 &middot; ganchos mnem&ocirc;nicos &middot; aula do Prof. Franz + provas 2024&ndash;2025 + Drezner/Ellestad &middot; material de estudo pessoal",
      secs=CARDIO),
]
for D in DOCS:
    body="".join(sechtml(*s) for s in D["secs"])
    html=(HEAD.replace("__TITLE__",D["title"]).replace("__EMOJI__",D["emoji"]).replace("__H1__",D["h1"])
          .replace("__KICK__",D["kick"]).replace("__FOOT__",D["foot"]).replace("__BODY__",body))
    io.open("_"+D["fn"]+".html","w",encoding="utf-8").write(html)
    print("escrito:",D["fn"], sum(len(s[3]) for s in D["secs"]),"ganchos")
