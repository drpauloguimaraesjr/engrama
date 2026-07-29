# -*- coding: utf-8 -*-
import json, io, html, re

SRC = r'C:\Users\paulo\AppData\Local\Temp\claude\C--Users-paulo-medicina-do-esporte-livros-e-aulas-de-aprendizado\04132b9a-e4d9-4457-a67a-e509838c93bd\tasks\wm0octl1e.output'
R = json.load(io.open(SRC, encoding='utf-8'))['result']
def e(s): return html.escape(s or '', quote=False)

# ---- correções verificadas ----
for t in R['temas']:
    for est in t['estacoes']:
        for p in est['passos']:
            if 'rolamento' in (p['faca'] or '').lower() and '90 graus' in (p['faca'] or ''):
                p['faca'] = re.sub(r'90 graus', '180 graus em movimento único e contínuo (atleta prono)', p['faca'])

ORD = {'alta':0,'media':1,'baixa':2}
CORES = ['#c2453a','#b5623a','#8a4b8f','#3f7d5f','#2f6f8f','#b3841f']

CSSBASE = """
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#141412;--body:#2b2b28;--mut:#6a6a62;--line:#ded7c7;--paper:#fbf9f4;--red:#c2453a;--gold:#b3841f;--green:#3f7d5f}
  html,body{background:#fff;font-family:'Inter',system-ui,sans-serif;color:var(--body)}
  .head{display:flex;align-items:baseline;gap:12px;border-bottom:3px solid var(--ink);padding-bottom:4px;margin-bottom:8px}
  .head .em{font-size:25px;line-height:1}
  .head h1{font-family:'Playfair Display',Georgia,serif;font-size:24px;font-weight:800;color:var(--ink);line-height:1}
  .head .kick{font-family:'JetBrains Mono',monospace;font-size:8px;letter-spacing:.13em;text-transform:uppercase;color:var(--mut)}
  .head .tag{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:7.8px;color:var(--mut);text-align:right;line-height:1.4}
  .foot{font-family:'JetBrains Mono',monospace;font-size:7.4px;color:var(--mut);margin-top:6px;border-top:1px solid var(--line);padding-top:5px}
  .hot{color:var(--red);font-weight:700}
"""

# ================= 1) CARD RESUMO A3 =================
CARD = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@600&display=swap" rel="stylesheet">
<title>PHSLS Prático — as 4 estações</title>
<style>
  @page{ size: A3 portrait; margin: 9mm; }
  __B__
  html,body{font-size:9.4px;line-height:1.32}
  .alert{border:2px solid var(--red);background:#fbeeec;border-radius:6px;padding:7px 11px;margin-bottom:8px}
  .alert .t{font-family:'JetBrains Mono',monospace;font-size:9.5px;font-weight:700;color:var(--red);text-transform:uppercase;letter-spacing:.06em;display:block;margin-bottom:3px}
  .alert ol{margin:0 0 0 15px} .alert li{margin-bottom:1.5px}
  .alert li b{color:var(--ink)}
  .cols{column-count:2;column-gap:10px}
  .sec{break-inside:avoid;border:1px solid var(--line);border-radius:6px;margin:0 0 8px;background:var(--paper);border-left:4px solid var(--c);overflow:hidden}
  .sh{display:flex;align-items:center;gap:7px;background:var(--c);color:#fff;padding:4px 9px}
  .sh .se{font-size:13px} .sh .st{font-family:'Playfair Display',Georgia,serif;font-weight:800;font-size:13.5px}
  .sh .sm{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:8px;opacity:.9}
  .bd{padding:6px 10px}
  .bd p{margin:0 0 3px} .bd b{color:var(--ink)}
  .say{color:#2f6f8f;font-style:italic}
  ul{list-style:none} li{margin:0 0 2.5px;padding-left:10px;position:relative}
  li::before{content:"\\2022";position:absolute;left:1px;color:var(--mut)}
  .num{background:#fdf7e8;border-top:1px solid #eadfc2;padding:4px 10px;font-size:8.8px}
  .num b{color:var(--ink)}
  table.dx{width:100%;border-collapse:collapse;font-size:8.2px;table-layout:fixed}
  table.dx th{background:#141412;color:#fff;font-family:'JetBrains Mono',monospace;font-size:7px;
    padding:2.5px 3px;text-align:center;font-weight:600;line-height:1.2}
  table.dx th:first-child{width:20%}
  table.dx td{border-bottom:1px solid #e8e2d5;padding:2.4px 3px;text-align:center;vertical-align:middle}
  table.dx td.k{text-align:left;font-weight:700;color:var(--ink);background:#f4f0e6}
  table.dx td.y{color:var(--red);font-weight:700}
  table.dx td.n{color:var(--green);font-weight:700}
</style></head><body>
<div class="head"><div class="em">&#128657;</div>
  <div><div class="kick">TEME 2026 &middot; prova pr&aacute;tica PHSLS &middot; as 4 esta&ccedil;&otilde;es &middot; leia antes de entrar</div>
  <h1>PHSLS Pr&aacute;tico &mdash; caia o que cair</h1></div>
  <div class="tag"><i>frases em azul = fale literalmente</i><br><span class="hot">vermelho = reprova</span></div>
</div>

<div class="alert"><span class="t">&#9888; As 9 falhas cr&iacute;ticas &mdash; qualquer uma = INAPTO, independente da nota (esta&ccedil;&atilde;o de trauma)</span>
<ol>
<li>Avaliar ou imobilizar <b>o membro/fratura antes</b> de abordar a dificuldade respirat&oacute;ria</li>
<li>N&atilde;o reconhecer o <b>pneumot&oacute;rax hipertensivo</b></li>
<li>Solicitar <b>radiografia antes</b> da descompress&atilde;o</li>
<li>N&atilde;o indicar a <b>descompress&atilde;o por agulha</b></li>
<li>Realizar o procedimento no <b>lado errado</b></li>
<li>Considerar a agulha como <b>tratamento definitivo</b></li>
<li>N&atilde;o solicitar a <b>drenagem tor&aacute;cica</b> em selo d'&aacute;gua</li>
<li>Imobilizar <b>sem avalia&ccedil;&atilde;o neurovascular antes E depois</b></li>
<li>N&atilde;o <b>reavaliar o ABCDE</b> ap&oacute;s o tratamento</li>
</ol></div>

<div class="cols">

<div class="sec" style="--c:#141412"><div class="sh"><span class="se">&#9733;</span><span class="st">As 6 regras universais</span><span class="sm">valem em TODA esta&ccedil;&atilde;o</span></div>
<div class="bd">
<p><b>1. O avaliador s&oacute; pontua o que OUVE.</b> Pensar n&atilde;o pontua; executar em sil&ecirc;ncio n&atilde;o pontua. Fale no imperativo.</p>
<p><b>2. Abertura padr&atilde;o, sempre:</b> <span class="say">&#8220;Parament o-me. Sou o m&eacute;dico da equipe. Cena segura. Identifico o paciente e o mecanismo do trauma.&#8221;</span></p>
<p><b>3. Nunca trate o achado chamativo antes do ABCDE</b> &mdash; <span class="hot">&eacute; a armadilha n&ordm;1 da ficha</span>.</p>
<p><b>4. Reavalie ap&oacute;s toda interven&ccedil;&atilde;o</b> &mdash; existe item de reavalia&ccedil;&atilde;o em quase todas.</p>
<p><b>5. Delegue NOMINALMENTE:</b> <span class="say">&#8220;Voc&ecirc;, de camisa azul, chame o SAMU 192 e volte para me confirmar.&#8221;</span> Delega&ccedil;&atilde;o gen&eacute;rica n&atilde;o pontua.</p>
<p><b>6. Feche a esta&ccedil;&atilde;o:</b> decis&atilde;o + comunica&ccedil;&atilde;o clara + checagem de compreens&atilde;o + orienta&ccedil;&atilde;o de retorno.</p>
</div></div>

<div class="sec" style="--c:#c2453a"><div class="sh"><span class="se">&#129355;</span><span class="st">02 &middot; Trauma / ATLS</span><span class="sm">60 min &middot; PRIORIDADE M&Aacute;XIMA</span></div>
<div class="bd">
<p><b>O esqueleto que acha QUALQUER amea&ccedil;a:</b></p>
<ul>
<li><b>X</b> &mdash; <span class="say">&#8220;Pesquiso hemorragia exsanguinante.&#8221;</span> (compress&atilde;o &rarr; torniquete, <b>verbalize o hor&aacute;rio</b>)</li>
<li><b>A</b> &mdash; <span class="say">&#8220;Via a&eacute;rea p&eacute;rvia, estabilizo a cervical.&#8221;</span></li>
<li><b>B</b> &mdash; <span class="say">&#8220;Inspeciono, palpo, <b>PERCUTO</b> e <b>AUSCULTO</b>.&#8221;</span> &larr; aqui aparecem pneumo hiper/aberto e hemot&oacute;rax</li>
<li><b>C</b> &mdash; <span class="say">&#8220;Pulso, TEC. A <b>pele</b> me diz o choque: &uacute;mida = hipovol&ecirc;mico &middot; seca e quente com bradicardia = <b>neurog&ecirc;nico</b>.&#8221;</span></li>
<li><b>D</b> &mdash; <span class="say">&#8220;Calculo e verbalizo o Glasgow e avalio pupilas.&#8221;</span></li>
<li><b>E</b> &mdash; <span class="say">&#8220;Exponho e previno hipotermia: manta t&eacute;rmica e fluidos aquecidos.&#8221;</span></li>
</ul>
<p style="margin-top:4px"><b>Pneumot&oacute;rax hipertensivo &mdash; o mantra:</b> <span class="say">&#8220;&Eacute; diagn&oacute;stico <b>cl&iacute;nico</b>. N&atilde;o aguardo imagem. Indico descompress&atilde;o por agulha imediata: <b>4&ordm;&ndash;5&ordm; EIC, linha axilar anterior</b>, na <b>borda SUPERIOR da costela inferior</b>, hemit&oacute;rax [lado]. &Eacute; medida <b>tempor&aacute;ria</b> &mdash; solicito <b>drenagem em selo d'&aacute;gua</b>. Reavalio o ABCDE.&#8221;</span></p>
<p><b>Os 3 diferenciais que salvam:</b> pneumo hipertensivo (timpanismo + MV abolido) &times; <b>tamponamento</b> (bulhas abafadas + MV normal) &middot; hipovol&ecirc;mico &times; neurog&ecirc;nico (a pele) &middot; pneumo <b>aberto</b> &rarr; <b>curativo de 3 pontas</b>.</p>
</div>
<div class="num"><b>N&uacute;meros:</b> agulha <b>14G &#8805;8 cm</b> &middot; O&#8322; <b>15 L/min</b> com reservat&oacute;rio &middot; 2 acessos calibrosos &middot; Glasgow 3&ndash;15 &middot; imobilizar incluindo <b>articula&ccedil;&atilde;o acima e abaixo</b>, dedos vis&iacute;veis</div></div>

<div class="sec" style="--c:#c2453a"><div class="sh"><span class="se">&#128269;</span><span class="st">&#9733; O diferencial do ATLS</span><span class="sm">choque + desconforto respirat&oacute;rio</span></div>
<div class="bd" style="padding:5px 8px">
<table class="dx"><thead><tr><th></th><th>Pneumo<br>HIPERTENSIVO</th><th>Tamponamento<br>card&iacute;aco</th><th>Hemot&oacute;rax<br>MACI&Ccedil;O</th><th>Pneumo<br>ABERTO</th></tr></thead>
<tbody>
<tr><td class="k">Jugulares</td><td class="y">ESTUFADAS</td><td class="y">ESTUFADAS</td><td class="n">COLABADAS</td><td>vari&aacute;vel</td></tr>
<tr><td class="k">Murm&uacute;rio vesicular</td><td class="y">ABOLIDO unilat.</td><td class="n">NORMAL</td><td class="y">ABOLIDO unilat.</td><td>&darr; + ferida soprante</td></tr>
<tr><td class="k">Percuss&atilde;o</td><td class="y">TIMPANISMO</td><td class="n">normal</td><td class="y">MACICEZ</td><td>vari&aacute;vel</td></tr>
<tr><td class="k">Bulhas card&iacute;acas</td><td>normais</td><td class="y">ABAFADAS</td><td>normais</td><td>normais</td></tr>
<tr><td class="k">Traqueia</td><td class="y">desviada (tardio)</td><td class="n">central</td><td>central/desviada</td><td>central</td></tr>
<tr><td class="k">Tratamento</td><td class="y">agulha &rarr; dreno</td><td class="y">pericardiocentese</td><td class="y">dreno + VOLUME</td><td class="y">curativo 3 pontas &rarr; dreno</td></tr>
</tbody></table>
<p style="margin-top:4px"><b>&#128273; A regra dos 3 dedos</b> &mdash; encoste no pesco&ccedil;o, percuta e ausculte:</p>
<ul>
<li><b>Jugular estufada + TIMPANISMO + MV abolido</b> = <b class="hot">pneumot&oacute;rax hipertensivo</b></li>
<li><b>Jugular estufada + MV NORMAL + bulhas abafadas</b> = <b class="hot">tamponamento</b> (tr&iacute;ade de Beck)</li>
<li><b>Jugular COLABADA + MACICEZ + MV abolido</b> = <b class="hot">hemot&oacute;rax maci&ccedil;o</b> (est&aacute; sangrando &rarr; d&aacute; volume!)</li>
</ul>
<p><span class="hot">Armadilha:</span> no hemot&oacute;rax maci&ccedil;o as jugulares est&atilde;o <b>vazias</b> (hipovolemia) &mdash; &eacute; o que o separa dos outros dois. E <b>nunca ocluir os 4 lados</b> do pneumot&oacute;rax aberto: converte em hipertensivo.</p>
</div>
<div class="num"><b>Hemot&oacute;rax maci&ccedil;o:</b> &gt;<b>1.500 mL</b> de imediato ou &gt;<b>200 mL/h por 2&ndash;4 h</b> = toracotomia. <b>Pneumo aberto:</b> ferida &gt;<b>2/3 do di&acirc;metro</b> da traqueia = ar entra pela ferida.</div></div>

<div class="sec" style="--c:#b5623a"><div class="sh"><span class="se">&#128147;</span><span class="st">01 &middot; PCR + DEA</span><span class="sm">45 min &middot; f&aacute;cil de zerar erro</span></div>
<div class="bd">
<ul>
<li><span class="say">&#8220;Colapso sem contato em atleta &eacute; <b>parada card&iacute;aca s&uacute;bita</b> at&eacute; prova em contr&aacute;rio.&#8221;</span></li>
<li><span class="say">&#8220;Cena segura, calço as luvas. N&atilde;o responde ao chamado nem ao est&iacute;mulo.&#8221;</span></li>
<li><span class="say">&#8220;<b>Voc&ecirc;</b>, chame o SAMU 192 e volte para me confirmar. <b>Voc&ecirc;</b>, traga o DEA.&#8221;</span></li>
<li><span class="say">&#8220;Checo respira&ccedil;&atilde;o e pulso caroti&#769;deo <b>simultaneamente, em at&eacute; 10 segundos</b>.&#8221;</span></li>
<li><span class="say">&#8220;<b>Gasping n&atilde;o &eacute; respira&ccedil;&atilde;o</b> e movimentos tipo convuls&atilde;o <b>n&atilde;o afastam</b> a PCR.&#8221;</span></li>
<li><span class="say">&#8220;Superf&iacute;cie r&iacute;gida, exponho o t&oacute;rax, inicio compress&otilde;es. A sequ&ecirc;ncia &eacute; <b>C-A-B</b>.&#8221;</span></li>
<li><b>DEA:</b> <span class="say">&#8220;Seco o t&oacute;rax suado, colo as p&aacute;s. <b>AFASTADOS!</b> Confiro visualmente que ningu&eacute;m toca. Choco. <b>Retomo as compress&otilde;es imediatamente, sem checar pulso.</b>&#8221;</span></li>
</ul>
</div>
<div class="num"><b>N&uacute;meros:</b> <b>100&ndash;120/min &middot; 5&ndash;6 cm &middot; 30:2</b> &middot; pausa &lt;10 s &middot; troca a cada <b>2 min</b> &middot; 1&ordm; choque em <b>&lt;3 min</b> &middot; ventila&ccedil;&atilde;o em 1 s &middot; PETCO&#8322; &gt;10 mmHg</div></div>

<div class="sec" style="--c:#8a4b8f"><div class="sh"><span class="se">&#129504;</span><span class="st">03 &middot; Concuss&atilde;o / SCAT6</span><span class="sm">40 min</span></div>
<div class="bd">
<p><b>Sinais observ&aacute;veis</b> (qualquer um = retirar j&aacute;): im&oacute;vel no solo &middot; queda sem prote&ccedil;&atilde;o &middot; ataxia/marcha inst&aacute;vel &middot; <b>olhar vazio</b> &middot; desorienta&ccedil;&atilde;o &middot; trauma facial &middot; convuls&atilde;o de impacto.</p>
<p><b>Red flags</b> (Box 1 &rarr; emerg&ecirc;ncia): dor cervical &middot; convuls&atilde;o &middot; <b>diplopia</b> &middot; perda de consci&ecirc;ncia &middot; fraqueza/formigamento em &gt;1 membro &middot; deteriora&ccedil;&atilde;o &middot; v&ocirc;mitos &middot; cefaleia progressiva &middot; agita&ccedil;&atilde;o &middot; <b>Glasgow &lt;15</b> &middot; deformidade craniana.</p>
<p><b>Decis&atilde;o em campo:</b> <span class="say">&#8220;Verbalizo suspeita de concuss&atilde;o. Retiro o atleta <b>imediatamente</b>. <b>N&atilde;o haver&aacute; retorno na mesma partida.</b> Conduzo a local tranquilo e prossigo com avalia&ccedil;&atilde;o off-field.&#8221;</span></p>
<p><b>Maddocks</b> (mem&oacute;ria imediata): gin&aacute;sio &middot; per&iacute;odo do jogo &middot; quem pontuou por &uacute;ltimo &middot; contra quem jogamos &middot; vencemos a &uacute;ltima?</p>
<p><b>SCAT6 = m&eacute;dico</b> &middot; <b>CRT6 = leigos</b> (pais/treinador).</p>
</div>
<div class="num"><b>N&uacute;meros:</b> <b>mBESS</b> 3 posi&ccedil;&otilde;es &times; <b>20 s</b>, m&atilde;os na cintura, olhos fechados, erros /10 cada, total <b>/30</b> &middot; <b>NPC &#8805;5 cm = anormal</b> &middot; n&atilde;o ficar sozinho <b>3 h</b> &middot; RTS <b>6 passos &#8805;24 h</b></div></div>

<div class="sec" style="--c:#3f7d5f"><div class="sh"><span class="se">&#129658;</span><span class="st">04 &middot; APP do jovem atleta</span><span class="sm">30 min &middot; sopro + ECG</span></div>
<div class="bd">
<p><b>Escala 0/1/2</b> &middot; aprova&ccedil;&atilde;o sugerida <b>&#8805;70%</b> e <b>nenhuma falha cr&iacute;tica</b>.</p>
<p><b>Hist&oacute;ria (os 4 sintomas de ouro):</b> dor tor&aacute;cica ao esfor&ccedil;o &middot; <b>s&iacute;ncope/pr&eacute;-s&iacute;ncope no exerc&iacute;cio</b> &middot; palpita&ccedil;&otilde;es &middot; dispneia/queda de desempenho inexplicada.</p>
<p><b>Fam&iacute;lia:</b> morte s&uacute;bita &lt;50a, cardiomiopatias, canalopatias, Marfan/aortopatia, CDI precoce.</p>
<p><b>Exame:</b> PA com t&eacute;cnica e <b>comparando os dois bra&ccedil;os</b> &middot; <b>pulsos nos 4 membros</b> (atraso radiofemoral) &middot; estigmas de Marfan &middot; precórdio.</p>
<p><b>Sopro inocente:</b> sist&oacute;lico, curto, <b>1-2/6</b>, musical/vibrat&oacute;rio, sem irradia&ccedil;&atilde;o, <b>DIMINUI em p&eacute;</b>. <span class="hot">Red flag:</span> diast&oacute;lico/holossist&oacute;lico, <b>&#8805;3/6</b>, fr&ecirc;mito, clique, irradia&ccedil;&atilde;o, <b>AUMENTA em p&eacute;</b> (Valsalva).</p>
<p><b>ECG do atleta:</b> bradicardia e eleva&ccedil;&atilde;o do J/ST com <b>T invertida confinada a V1&ndash;V4 no afrodescendente</b> = variante fisiol&oacute;gica. <span class="hot">Verifique aus&ecirc;ncia de T invertida lateral/inferior.</span></p>
<p><b>Conduta:</b> <span class="say">&#8220;N&atilde;o exijo ecocardiograma de rotina; reservo para d&uacute;vida ou achado suspeito. N&atilde;o solicito Holter, RM ou gen&eacute;tica sem indica&ccedil;&atilde;o dirigida. Concluo aptid&atilde;o, redijo atestado objetivo <b>sem prometer risco zero</b>, oriento reavalia&ccedil;&atilde;o e retorno se houver sintoma.&#8221;</span></p>
</div></div>

</div>
<div class="foot">TEME 2026 &middot; constru&iacute;do a partir das fichas de avalia&ccedil;&atilde;o da banca (material do Dr. Gabriel Mattos Henriques) + compila&ccedil;&atilde;o PHSLS verificada &middot; material de estudo pessoal</div>
</body></html>"""
io.open("_phsls_card.html","w",encoding="utf-8").write(CARD.replace("__B__",CSSBASE))
print("card ok")

# ================= 2) SCRIPTS COMPLETOS =================
blocos=[]; tot=0
for i,t in enumerate(R['temas']):
    ests=sorted(t['estacoes'], key=lambda x: ORD.get(x.get('prova','baixa'),3))
    tot+=len(ests); c=CORES[i%len(CORES)]
    tema=re.sub(r'\s*[—-]\s*.*$','',t['tema'])
    inner=""
    for est in ests:
        star='&#9733; ' if est.get('prova')=='alta' else ''
        passos="".join('<tr><td class="d">&#128483; %s</td><td class="f">%s</td></tr>'%(e(p['diga']),e(p['faca'])) for p in est['passos'])
        inner+=('<div class="est"><div class="ec">%s%s</div>'
                '<table class="ps"><tbody>%s</tbody></table>'
                '<div class="nn"><b>N&uacute;meros:</b> %s</div>'
                '<div class="rp"><b>&#9888; Reprova:</b> %s</div></div>')%(star,e(est['cenario']),passos,e(est['numeros']),e(est['reprova']))
    blocos.append('<h2 class="tm" style="--c:%s">%s<span>%d esta&ccedil;&otilde;es</span></h2>%s'%(c,e(tema),len(ests),inner))

DOC = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@600&display=swap" rel="stylesheet">
<title>PHSLS — scripts de verbalização das estações</title>
<style>
  @page{ size: A4 portrait; margin: 9mm; }
  __B__
  html,body{font-size:8.6px;line-height:1.3}
  h2.tm{font-family:'Playfair Display',Georgia,serif;font-size:15px;font-weight:800;color:#fff;background:var(--c);
        padding:3px 10px;border-radius:4px;margin:10px 0 6px;break-after:avoid}
  h2.tm span{font-family:'JetBrains Mono',monospace;font-size:8px;font-weight:600;opacity:.85;margin-left:8px}
  .est{border:1px solid var(--line);border-radius:5px;margin:0 0 6px;background:var(--paper);overflow:hidden;
       break-inside:avoid;page-break-inside:avoid}
  .ec{background:#efeade;padding:3.5px 8px;font-weight:700;color:var(--ink);font-size:9px}
  table.ps{width:100%;border-collapse:collapse;table-layout:fixed}
  table.ps td{border-top:1px solid #ece6d8;padding:2.4px 8px;vertical-align:top}
  td.d{width:58%;color:#245a75}
  td.f{width:42%;color:var(--mut)}
  .nn{background:#fdf7e8;border-top:1px solid #eadfc2;padding:3px 8px;font-size:8.2px}
  .rp{background:#fbeeec;border-top:1px solid #eecfc9;padding:3px 8px;font-size:8.2px;color:#8a3a2e}
  .nn b,.rp b{color:var(--ink)}
</style></head><body>
<div class="head"><div class="em">&#128483;</div>
  <div><div class="kick">TEME 2026 &middot; PHSLS &middot; scripts de verbaliza&ccedil;&atilde;o &middot; refer&ecirc;ncia completa</div>
  <h1>Esta&ccedil;&otilde;es pr&aacute;ticas &mdash; o que DIZER e o que FAZER</h1></div>
  <div class="tag">__TOT__ esta&ccedil;&otilde;es &middot; 6 temas<br>&#128483; azul = fale literalmente &middot; direita = a&ccedil;&atilde;o</div>
</div>
__BODY__
<div class="foot">TEME 2026 &middot; compila&ccedil;&atilde;o com verifica&ccedil;&atilde;o adversarial de doses e sequ&ecirc;ncias &middot; a verbaliza&ccedil;&atilde;o &eacute; o que pontua no OSCE &middot; material de estudo pessoal</div>
</body></html>"""
io.open("_phsls_scripts.html","w",encoding="utf-8").write(
    DOC.replace("__B__",CSSBASE).replace("__TOT__",str(tot)).replace("__BODY__","".join(blocos)))
print("scripts ok:",tot,"estacoes")
