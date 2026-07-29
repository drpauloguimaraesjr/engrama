# -*- coding: utf-8 -*-
import io
BL,GD,RD,GR,PU,TE = "#2f6f8f","#b3841f","#c2453a","#3f7d5f","#8a4b8f","#b5623a"

SECS = [
("A REGRA DE OURO da discursiva","&#9733;",GD,[
  ("Como responder","<b>Como M&Eacute;DICO DO ESPORTE</b> &mdash; objetivo. <b class='hot'>N&Atilde;O descreva o ato cir&uacute;rgico</b> (enxerto, parafuso, t&eacute;cnica)"),
  ("O tamanho","<b>&#8220;A quest&atilde;o &eacute; meia folha, a resposta &eacute; dois dedos&#8221;</b> &mdash; n&atilde;o tente esgotar o assunto"),
  ("Cite pelo nome","<b>Nomear a manobra/exame j&aacute; entrega o ponto</b> (Lachman, McMurray, Thompson, FADIR...)"),
  ("Leia os itens","<b>a) b) c) &mdash; responda CADA UM no seu campo</b>. Item n&atilde;o respondido = zero naquele item"),
  ("Nunca deixe em branco","<b>Resposta padronizada quase sempre pontua algo</b>"),
]),
("MOLDE 1 &mdash; Exame f&iacute;sico","&#129331;",BL,[
  ("A sequ&ecirc;ncia","<b>Inspe&ccedil;&atilde;o &rarr; Palpa&ccedil;&atilde;o &rarr; Manobras espec&iacute;ficas</b>"),
  ("Frase pronta","<i>&#8220;Realizo inspe&ccedil;&atilde;o (edema, equimose, deformidade), palpa&ccedil;&atilde;o dirigida e testes espec&iacute;ficos: [nomes].&#8221;</i>"),
  ("Joelho","Lachman (30&deg;), gaveta anterior (90&deg;), pivot shift; menisco: McMurray/Apley"),
  ("Tornozelo","Gaveta anterior, invers&atilde;o for&ccedil;ada, <b>squeeze (sindesmose)</b>, Thompson, palpar <b>base do 5&ordm; MT</b>"),
  ("Ombro","Jobe, Gerber, RE resistida, Yergason/Speed, apreens&atilde;o"),
]),
("MOLDE 2 &mdash; Exame complementar","&#129701;",GR,[
  ("A regra","<b>Osso &rarr; RX &middot; Mole &rarr; RM &middot; Tend&atilde;o &rarr; USG</b>"),
  ("Sempre come&ccedil;a por","<b class='hot'>RX PRIMEIRO</b> na les&atilde;o aguda (afastar fratura) &mdash; errado pedir RM &#8220;de cara&#8221;"),
  ("Frase pronta","<i>&#8220;Solicito radiografia para afastar fratura; a seguir, resson&acirc;ncia para avaliar [ligamento/menisco].&#8221;</i>"),
  ("Justifique","<b>Sempre diga POR QUE pede o exame</b> &mdash; &eacute; o que pontua"),
]),
("MOLDE 3 &mdash; Conduta","&#9878;",RD,[
  ("O princ&iacute;pio","<b>Evitar cirurgia ao m&aacute;ximo, MAS o cir&uacute;rgico &eacute; indiscut&iacute;vel</b>"),
  ("Gatilhos cir&uacute;rgicos","<b>TRAVOU &middot; DESVIOU &gt;2 mm &middot; ROMPEU inteiro &middot; FALHOU o conservador</b>"),
  ("Frase pronta","<i>&#8220;Diante de [achado], direciono para tratamento cir&uacute;rgico, com aten&ccedil;&atilde;o &agrave; avalia&ccedil;&atilde;o da sindesmose.&#8221;</i>"),
  ("Conservador","<b>PRICE na fase aguda</b> &rarr; reabilita&ccedil;&atilde;o funcional &rarr; propriocep&ccedil;&atilde;o &rarr; retorno guiado por <b>teste funcional</b>"),
]),
("MOLDE 4 &mdash; Progn&oacute;stico / retorno","&#8987;",PU,[
  ("A frase que salva","<i>&#8220;<b>Depende do indiv&iacute;duo, do procedimento cir&uacute;rgico, da evolu&ccedil;&atilde;o do p&oacute;s-operat&oacute;rio e da reabilita&ccedil;&atilde;o.</b>&#8221;</i>"),
  ("N&atilde;o crave n&uacute;mero","<b>Franz: &#8220;padroniza&#8221;</b> &mdash; se quiser citar: LCA <b>6&ndash;12 meses</b> (futebol n&atilde;o antes de <b>8</b>)"),
  ("Crit&eacute;rio de alta","<b>Teste funcional</b>, n&atilde;o s&oacute; imagem nem s&oacute; tempo"),
]),
("ORTOPEDIA &mdash; os casos que mais caem","&#129357;",TE,[
  ("Tornozelo (o cl&aacute;ssico)","Supina&ccedil;&atilde;o+rot. externa &rarr; <b>RX</b> &rarr; fratura maleolar espiral/desvio &rarr; <b>cir&uacute;rgico + CITAR SINDESMOSE</b>"),
  ("Joelho (o cl&aacute;ssico)","Tackle/p&eacute; fixo &rarr; Lachman/gaveta + McMurray &rarr; <b>RM</b> &rarr; <b>LCA completo = reconstru&ccedil;&atilde;o</b>; menisco depende"),
  ("Hemartrose","<b>= LCA</b> at&eacute; prova em contr&aacute;rio"),
  ("Aquiles","<b>Thompson</b>; roto em jovem = <b>cir&uacute;rgico</b>; ~20% negligenciados"),
  ("Ombro luxado","<b>Bankart</b> (labrum &acirc;ntero-inf.) + <b>Hill-Sachs</b> (osso posterior); recidiva = cir&uacute;rgico"),
  ("Quadril","Impacto CAM/pincer &rarr; <b>falhou conservador = artroscopia</b>"),
]),
("ERGO &mdash; a discursiva mais prov&aacute;vel","&#129985;",BL,[
  ("Passo 1: foi m&aacute;ximo?","<b>RER &gt; 1,10</b> (ou plat&ocirc; de VO&#8322;). <i>&#8220;Sim, pois o R atingiu 1,10.&#8221;</i>"),
  ("Passo 2: quem limitou?","<b>Reserva ventilat&oacute;ria &gt;20% = CIRCULAT&Oacute;RIA &middot; &lt;20% = VENTILAT&Oacute;RIA</b>"),
  ("Passo 3: limiares","<b>1&ordm;: &uarr;VE/VO&#8322; e &uarr;PetO&#8322;</b> &middot; <b>2&ordm;: &uarr;VE/VCO&#8322; e &darr;PetCO&#8322;</b>"),
  ("Passo 4: progn&oacute;stico","<b>VE/VCO&#8322; &gt;35 &middot; VO&#8322; pico baixo &middot; reserva &lt;20%</b> = mau progn&oacute;stico"),
  ("&#9888; Diferen&ccedil;a da orto","<b>Aqui VOC&Ecirc; PRECISA justificar cada valor</b> &mdash; cite o n&uacute;mero e o que ele significa"),
  ("Prescri&ccedil;&atilde;o","150 min/sem moderado + <b>for&ccedil;a 2&times;/sem</b>; idoso: acrescentar <b>equil&iacute;brio</b>"),
]),
("ECG / cardio na discursiva","&#128147;",RD,[
  ("Classifique","<b>Normal do atleta &times; Borderline &times; Anormal</b> (Drezner 2017)"),
  ("Se anormal","D&ecirc; a hip&oacute;tese (<b>CMH, DAVD, QT longo, WPW, Brugada</b>) + pr&oacute;ximo passo (<b>eco, RM, Holter, teste, gen&eacute;tica</b>)"),
  ("Conduta-modelo","<i>&#8220;Investigo com RM card&iacute;aca, teste de esfor&ccedil;o e avalia&ccedil;&atilde;o gen&eacute;tica, com <b>decis&atilde;o compartilhada</b>.&#8221;</i>"),
  ("Septo","&#8804;12 fisiol&oacute;gico &middot; 13&ndash;15 cinzenta &middot; &#8805;15 patol&oacute;gico"),
  ("Miocardite","<b>afastar 3&ndash;6 meses</b> + fun&ccedil;&atilde;o normal + sem arritmia + marcadores normais"),
]),
("AUT / doping na discursiva","&#128137;",GD,[
  ("A estrutura da resposta","<b>1) diagn&oacute;stico &middot; 2) exames &middot; 3) medica&ccedil;&atilde;o+dose+via &middot; 4) por que N&Atilde;O h&aacute; alternativa</b>"),
  ("Frase-chave","<i>&#8220;N&atilde;o h&aacute; alternativa terap&ecirc;utica permitida igualmente eficaz para o controle do quadro.&#8221;</i>"),
  ("Exemplo cl&aacute;ssico","<b>DM1 &rarr; insulina</b> (AUT sim) &middot; hipertenso &rarr; diur&eacute;tico (AUT <b>n&atilde;o</b>, h&aacute; alternativa)"),
  ("Onde pedir","<b>CAUT / ABCD</b>, &#8805;30 dias antes; existe retroativa em emerg&ecirc;ncia"),
  ("Atirador","&beta;-bloq proibido (dentro E fora) &mdash; troca por <b>IECA/BRA</b>; s&oacute; pede AUT se insubstitu&iacute;vel (p&oacute;s-IAM)"),
]),
("Emerg&ecirc;ncias na discursiva","&#128680;",GR,[
  ("Golpe de calor","<b>&gt;40&deg;C retal + SNC alterado &rarr; ESFRIA ANTES de transportar</b> (imers&atilde;o)"),
  ("Triagem por temperatura","<b>&gt;40 calor &middot; &lt;35 hipotermia &middot; T normal = hiponatremia</b> (ganhou peso)"),
  ("PCR no campo","<b>Pulso + DEA imediato</b>; s&iacute;ncope durante esfor&ccedil;o = investigar sempre"),
  ("Concuss&atilde;o","<b>Tira e n&atilde;o volta no mesmo dia</b>; SCAT6 m&eacute;dico / CRT6 leigo; RTS 6 passos &#8805;24 h"),
  ("Afogamento","<b>Grau 3 = edema pulmonar</b> com PA normal; A-B-C"),
]),
]

def sechtml(t,e,c,itens):
    rows="".join('<tr><td class="fato">%s</td><td class="mne">%s</td></tr>'%(f,m) for (f,m) in itens)
    return ('<div class="sec" style="--c:%s"><div class="sh"><span class="se">%s</span><span class="st">%s</span></div>'
            '<table class="mt"><tbody>%s</tbody></table></div>')%(c,e,t,rows)

HTML = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@600&display=swap" rel="stylesheet">
<title>Discursiva — molde de resposta (A3)</title>
<style>
  @page{ size: A3 portrait; margin: 10mm; }
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#141412;--body:#2b2b28;--mut:#6a6a62;--line:#d9d3c6;--paper:#fbf9f4;--red:#c2453a;--green:#3f7d5f}
  html,body{background:#fff;font-family:'Inter',system-ui,sans-serif;color:var(--body);font-size:9.6px;line-height:1.32}
  .head{display:flex;align-items:baseline;gap:13px;border-bottom:3px solid var(--ink);padding-bottom:5px;margin-bottom:8px}
  .head .em{font-size:26px;line-height:1}
  .head h1{font-family:'Playfair Display',Georgia,serif;font-size:25px;font-weight:800;color:var(--ink);line-height:1}
  .head .kick{font-family:'JetBrains Mono',monospace;font-size:8.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--mut)}
  .head .tag{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:8.5px;color:var(--mut);text-align:right;line-height:1.4}
  .cols{column-count:2;column-gap:10px}
  .sec{break-inside:avoid;border:1px solid var(--line);border-radius:6px;margin:0 0 8px;background:var(--paper);border-left:4px solid var(--c);overflow:hidden}
  .sh{display:flex;align-items:center;gap:7px;background:var(--c);color:#fff;padding:4px 9px}
  .sh .se{font-size:13px} .sh .st{font-family:'Playfair Display',Georgia,serif;font-weight:800;font-size:13.5px}
  table.mt{width:100%;border-collapse:collapse}
  table.mt td{border-top:1px solid #e6e0d3;padding:3.4px 8px;vertical-align:top;font-size:9.2px}
  table.mt td.fato{width:27%;color:var(--mut);font-weight:600}
  table.mt td.mne b{color:var(--ink)} table.mt td.mne i{color:#2f6f8f}
  table.mt tr:first-child td{border-top:0}
  .hot{color:var(--red);font-weight:700}
  .foot{font-family:'JetBrains Mono',monospace;font-size:8px;color:var(--mut);margin-top:5px;border-top:1px solid var(--line);padding-top:5px}
</style></head><body>
<div class="head"><div class="em">&#9997;</div>
  <div><div class="kick">TEME 2026 &middot; prova te&oacute;rico-pr&aacute;tica &middot; molde de resposta &middot; leia antes de entrar</div>
  <h1>Discursiva &mdash; como responder e ganhar ponto</h1></div>
  <div class="tag"><i>frases prontas em azul</i><br><span class="hot">vermelho = o que zera a quest&atilde;o</span></div>
</div>
<div class="cols">__BODY__</div>
<div class="foot">TEME 2026 &middot; moldes destilados dos coment&aacute;rios do Prof. Franz &middot; discursivas 2020&ndash;2025 &middot; material de estudo pessoal &mdash; boa prova!</div>
</body></html>"""
HTML=HTML.replace("__BODY__","".join(sechtml(*s) for s in SECS))
io.open("_disc_mne.html","w",encoding="utf-8").write(HTML)
print("ok",sum(len(s[3]) for s in SECS))
