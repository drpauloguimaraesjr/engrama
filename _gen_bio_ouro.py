# -*- coding: utf-8 -*-
import io

BL,GD,RD,GR,PU,TE = "#2f6f8f","#b3841f","#c2453a","#3f7d5f","#8a4b8f","#b5623a"

# ==================== 1) BIOENERGÉTICA — mnemônicos ====================
HEAD_M = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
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
  .head h1{font-family:'Playfair Display',Georgia,serif;font-size:26px;font-weight:800;color:var(--ink);line-height:1}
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
<div class="cols">__BODY__</div>
<div class="foot">__FOOT__</div>
</body></html>"""

def sechtml(titulo,emoji,cor,itens):
    rows="".join('<tr><td class="fato">%s</td><td class="mne">%s</td></tr>'%(f,m) for (f,m) in itens)
    return ('<div class="sec" style="--c:%s"><div class="sh"><span class="se">%s</span><span class="st">%s</span></div>'
            '<table class="mt"><tbody>%s</tbody></table></div>')%(cor,emoji,titulo,rows)

BIO = [
("As 3 vias &mdash; o n&uacute;mero que mais cai","&#9733;",GD,[
  ("A escada dos ATP","<b>1 &rarr; 2/3 &rarr; 36 &rarr; 129</b>: alática 1 &middot; lática 2&ndash;3 &middot; oxidativa CHO 36 &middot; oxidativa gordura 129"),
  ("Tempo de cada uma","<b>Al&aacute;tica 15&ndash;30 s &middot; l&aacute;tica at&eacute; ~3 min &middot; oxidativa daí em diante</b>"),
  ("Pot&ecirc;ncia &times; capacidade","<b>Quem d&aacute; mais r&aacute;pido d&aacute; menos total</b> (ATP-CP = m&aacute;xima pot&ecirc;ncia, m&iacute;nima capacidade)"),
  ("Come&ccedil;o de QUALQUER esfor&ccedil;o","<b>Toda prova come&ccedil;a pelo ATP-CP</b> &mdash; at&eacute; a maratona"),
  ("Exemplos","<b>100 m / LPO = al&aacute;tica &middot; 400&ndash;800 m = l&aacute;tica &middot; S&atilde;o Silvestre = oxidativa</b>"),
]),
("Krebs &mdash; a porta de entrada","&#9851;",GR,[
  ("Como nasce o citrato","<b>Acetil-CoA (2C) + Oxaloacetato (4C) = Citrato (6C)</b> &mdash; <i>2+4=6</i>"),
  ("Quem &eacute; o porteiro","<b>Tudo entra pelo OXALOACETATO</b> (gordura e amino&aacute;cido dependem dele)"),
  ("&#8220;A gordura queima na fogueira do CHO&#8221;","<b>Sem oxaloacetato (vindo do piruvato/CHO) a &beta;-oxida&ccedil;&atilde;o trava</b>"),
  ("Atalho anaplerótico","<b>Piruvato &rarr; piruvato carboxilase &rarr; oxaloacetato</b> (repõe o ciclo)"),
  ("Onde acontece","<b>Mitoc&ocirc;ndria</b> &middot; produtos finais <b>CO&#8322; + H&#8322;O</b>"),
]),
("Substratos &mdash; quem entra por onde","&#9917;",BL,[
  ("Carboidrato","<b>Glicose 6C &rarr; 2 piruvato 3C &rarr; acetil-CoA 2C</b> (perde 1 C como CO&#8322;)"),
  ("Gordura","<b>&beta;-oxida&ccedil;&atilde;o</b>; entra na mitoc&ocirc;ndria pela <b>carnitina</b> (&#8220;a carnitina &eacute; o t&aacute;xi da gordura&#8221;)"),
  ("Prote&iacute;na","<b>Tira o N primeiro</b> (desamina&ccedil;&atilde;o) &rarr; <b>ureia</b>; esqueleto vira piruvato/acetil-CoA"),
  ("Glicog&ecirc;nio","<b>~300&ndash;500 g</b> &mdash; &eacute; ele que acaba e traz a fadiga"),
  ("Quociente respirat&oacute;rio","<b>0,70 gordura &middot; 1,00 carboidrato</b> (gordura precisa de mais O&#8322;)"),
]),
("Intensidade &times; substrato","&#128293;",RD,[
  ("A regra dos 3 tempos","<b>Leve = gordura &middot; sobe a intensidade = carboidrato &middot; MESMA carga + tempo = a gordura volta</b>"),
  ("&#9888; A pegadinha","<b>No teste incremental a gordura N&Atilde;O volta</b> (a carga s&oacute; sobe)"),
  ("Fat Max","<b>&Eacute; a maior taxa RELATIVA de gordura</b> &mdash; n&atilde;o &eacute; a maior queima absoluta"),
  ("Repouso","<b>~70% do metabolismo de repouso vem da gordura</b>"),
]),
("Fibras musculares","&#128170;",PU,[
  ("Tipo 1","<b>1 = 1 marat&ocirc;maratona</b>: vermelha, oxidativa, lenta, muita mitoc&ocirc;ndria, resiste &agrave; fadiga"),
  ("Tipo 2","<b>2 = 2 segundos</b>: branca, glicol&iacute;tica, r&aacute;pida, fadiga f&aacute;cil (2A intermedi&aacute;ria, 2X pura)"),
  ("Idoso e destreino","<b>Cabelo branco perde fibra branca</b> (sarcopenia bate no <b>tipo 2</b>)"),
  ("Ordem de recrutamento","<b>Do menor pro maior: I &rarr; IIa &rarr; IIx</b>"),
  ("Ganho inicial de for&ccedil;a","<b>&Eacute; NEURAL, n&atilde;o hipertrofia</b> (Sale 1988) &mdash; hipertrofia vem depois"),
]),
("Sinaliza&ccedil;&atilde;o &amp; adapta&ccedil;&atilde;o","&#129504;",TE,[
  ("Constr&oacute;i m&uacute;sculo","<b>GH &rarr; IGF-1 &rarr; PI3K &rarr; AKT &rarr; mTOR</b> (&#8220;a escada do anabolismo&#8221;)"),
  ("Destr&oacute;i m&uacute;sculo","<b>FoxO &rarr; MuRF-1 / atrogina</b>; inflama&ccedil;&atilde;o (TNF&alpha;/IL-6) &rarr; NF-&kappa;B"),
  ("O elo","<b>O mesmo AKT que constr&oacute;i DESLIGA o FoxO</b> que destr&oacute;i"),
  ("Freio natural","<b>Miostatina freia o m&uacute;sculo</b> (inibi-la = crescer)"),
  ("Endurance &times; for&ccedil;a","<b>C&aacute;lcio &rarr; PGC-1&alpha; = mitoc&ocirc;ndria</b> &middot; <b>mTOR = sarc&ocirc;mero</b>"),
  ("Destreino","<b>Cai primeiro a fibra 1 / mitoc&ocirc;ndria</b>; em 15 dias <b>VS cai, FCm&aacute;x n&atilde;o</b>"),
]),
]

html=(HEAD_M.replace("__TITLE__","Bioenergética — mnemônicos (A3)").replace("__EMOJI__","&#129516;")
      .replace("__H1__","Bioenerg&eacute;tica &amp; fisiologia energ&eacute;tica &mdash; mnem&ocirc;nicos")
      .replace("__KICK__","TEME 2026 &middot; bioenerg&eacute;tica &middot; ganchos de mem&oacute;ria &middot; estudo A3")
      .replace("__FOOT__","TEME 2026 &middot; ganchos mnem&ocirc;nicos &middot; aula do Prof. Franz + provas + McArdle &middot; material de estudo pessoal")
      .replace("__BODY__","".join(sechtml(*s) for s in BIO)))
io.open("_TEME-Bioenergetica-Mnemonicos-A3.html","w",encoding="utf-8").write(html)
print("bio ok:",sum(len(s[3]) for s in BIO),"ganchos")

# ==================== 2) PONTOS DE OURO — destilado (letra pequena) ====================
# (bloco, cor, [ (rotulo, texto) ... ])
OURO = [
("Vias &amp; fisiologia",GD,[
 ("Vias/ATP","al&aacute;tica <b>1</b> (15&ndash;30 s) &middot; l&aacute;tica <b>2&ndash;3</b> (~3 min) &middot; oxid. CHO <b>36</b> &middot; gordura <b>129</b>; fim = CO&#8322;+H&#8322;O. Todo esfor&ccedil;o come&ccedil;a al&aacute;tico."),
 ("Krebs","acetil-CoA (2C) + oxaloacetato &rarr; <b>citrato</b>."),
 ("Fibras","<b>1</b> vermelha/oxidativa/lenta &middot; <b>2X</b> branca/glicol&iacute;tica/r&aacute;pida &middot; 2A intermedi&aacute;ria. Sarcopenia e destreino batem na <b>2</b>."),
 ("Substrato","mesma carga + <b>tempo</b> &rarr; ↑% gordura. <b>Fat Max</b> = maior taxa RELATIVA (n&atilde;o absoluta). Repouso: gordura predomina."),
 ("VO&#8322;m&aacute;x","<b>FC N&Atilde;O &eacute; crit&eacute;rio</b>. Vale <b>plat&ocirc;</b> e RER <b>&gt;1,1</b>. Comparar em <b>ml/kg/min</b>. Repouso <b>3,5</b>."),
 ("Pulso de O&#8322;","<b>VO&#8322;&divide;FC</b>; proxy do <b>volume sist&oacute;lico</b>/efici&ecirc;ncia do VE. <b>Queda</b> = isquemia/contratilidade."),
 ("VS no incremental","sobe s&oacute; no in&iacute;cio e faz <b>plat&ocirc; em 40&ndash;60% do VO&#8322;m&aacute;x</b>; limitado pelo <b>retorno venoso</b>."),
 ("Ventila&ccedil;&atilde;o","sobe <b>volume corrente</b> primeiro, depois <b>FR</b>."),
 ("Destreino","<b>15 dias</b>: FCm&aacute;x n&atilde;o muda, <b>VS cai</b>. <b>2 meses</b>: ↓dif a-v, ↓VS, ↓DC. Perde primeiro fibra 1/mitoc&ocirc;ndria."),
 ("For&ccedil;a inicial","adapta&ccedil;&atilde;o <b>neural</b> (Sale 1988); depois hipertrofia."),
 ("Tapering","reduz <b>volume</b>, <b>preserva intensidade</b>."),
 ("CK/CPK","marcador <b>agudo</b>, oscila <b>24&ndash;72 h</b>."),
 ("GH","<b>lipol&iacute;tico + hiperglicemiante</b>. Testosterona sobe com <b>for&ccedil;a</b>. Aer&oacute;bio cr&ocirc;nico &rarr; <b>t&ocirc;nus vagal</b>."),
 ("Wingate","<b>30 s all-out</b>; &iacute;ndice de fadiga = (Pm&aacute;x&minus;Pm&iacute;n)&divide;Pm&aacute;x&times;100."),
 ("EPOC","~<b>5 kcal/L O&#8322;</b>; maior na alta intensidade; <b>n&atilde;o</b> &eacute; o motor do emagrecimento."),
 ("Altitude","hip&oacute;xia &rarr; eritropoiese; padr&atilde;o-ouro <b>Live High, Train Low</b>."),
]),
("Limiares &amp; TCPE",BL,[
 ("1&ordm; limiar","↑<b>VE/VO&#8322;</b> + ↑<b>PetO&#8322;</b>, <b>sem</b> mudar VE/VCO&#8322;. Lactato ~<b>2</b>."),
 ("2&ordm; limiar (PCR)","↑<b>VE/VCO&#8322;</b> + ↓<b>PetCO&#8322;</b>. OBLA ~<b>4</b>. <span class='hot'>2025: o VE/VO&#8322; sobe DE NOVO aqui</span>."),
 ("Entre VT1 e VT2","&eacute; <b>efici&ecirc;ncia</b> da hiperventila&ccedil;&atilde;o, n&atilde;o insufici&ecirc;ncia. <b>1&ordm; limiar &ne; RER 1</b>."),
 ("Limita&ccedil;&atilde;o","reserva ventilat&oacute;ria <b>&gt;20% = circulat&oacute;ria</b> &middot; <b>&lt;20% = ventilat&oacute;ria</b>."),
 ("Progn&oacute;stico IC","<b>VE/VCO&#8322; &gt;35</b>, <b>VO&#8322; pico baixo</b>, <b>PetCO&#8322;</b>. Weber A&gt;20/B16&ndash;20/C10&ndash;16/D&lt;10. Transplante <b>VO&#8322;&lt;14</b> (&lt;12 c/ &beta;-bloq)."),
 ("Protocolo","<b>rampa</b> = melhor discrimina&ccedil;&atilde;o; teste <b>8&ndash;12 min</b>. FC&gt;85% prevista <b>n&atilde;o</b> &eacute; crit&eacute;rio de parada."),
 ("FCm&aacute;x por f&oacute;rmula","erro <b>10&ndash;12 bpm</b> (at&eacute; 24). Ideal = teste."),
 ("Karvonen","<b>(FCm&aacute;x&minus;FCrep)&times;% + FCrep</b>; mais individualizada. <b>%FCR &asymp; %VO&#8322;R</b>."),
 ("Duplo produto","<b>FC &times; PAS</b> = MVO&#8322;; marca o limiar isqu&ecirc;mico."),
]),
("Cardiologia &amp; ergometria",RD,[
 ("Isquemia","infra de ST <b>horizontal ou descendente</b> (&#8805;1 mm, 60&ndash;80 ms do J). <b>Ascendente n&atilde;o conta</b>; BRD novo n&atilde;o conta."),
 ("Pior sinal","<b>queda da PA</b> no esfor&ccedil;o. Melhor preditor de sobrevida = <b>METs</b>."),
 ("Morte s&uacute;bita","<b>&#8220;principal&#8221; &lt;35 = CMH</b>; <b>&#8220;principais&#8221; (plural) inclui canalopatias</b>. &gt;35 = <b>DAC</b>. Cora&ccedil;&atilde;o normal &agrave; necr&oacute;psia = <b>canalopatias</b>."),
 ("V&ecirc;neto","<b>DAVD</b> &rarr; It&aacute;lia inclui <b>eco</b> na triagem; DAVD = contraindica&ccedil;&atilde;o absoluta."),
 ("ECG normal do atleta","↑voltagem, <b>BRD incompleto</b>, repolariza&ccedil;&atilde;o precoce, <b>BAV 1&ordm;</b>, <b>Mobitz I</b>, bradicardia."),
 ("ECG anormal","<b>Mobitz II</b>, <b>BRE</b>, <b>PR curto/WPW</b>, <b>QT longo</b>. Onda J &rarr; hipotermia. <span class='hot'>Borderline 2017: BRD completo + SAE</span>."),
 ("Miocardite","afastar <b>3&ndash;6 meses</b>; febre/infec&ccedil;&atilde;o aguda = contraindica&ccedil;&atilde;o absoluta."),
 ("S&iacute;ncope","<b>AP&Oacute;S</b> o esfor&ccedil;o = bom progn&oacute;stico; <b>DURANTE</b> = alerta."),
 ("Reabilita&ccedil;&atilde;o","<b>Borg</b> quando FC n&atilde;o &eacute; confi&aacute;vel. <b>2.200 kcal/sem</b> regride placa &middot; 1.533 estabiliza &middot; 1.000 progride."),
 ("Transplantado","FC repouso <b>alta</b>, pico <b>baixa</b>, resposta lenta."),
 ("Claudica&ccedil;&atilde;o","treinar no limiar ou <b>10&ndash;15% abaixo</b>; melhor na <b>bicicleta</b>."),
 ("Pr&eacute;-condicionamento","agudo <b>NO</b> &middot; m&eacute;dio <b>VEGF</b> &middot; longo regress&atilde;o de placa."),
]),
("Prescri&ccedil;&atilde;o &amp; popula&ccedil;&otilde;es",GR,[
 ("ACSM adulto","aer&oacute;bio <b>150 min/sem</b> moderado (ou 75 vigoroso) + <b>for&ccedil;a 2&times;/sem</b>; resistido <b>8&ndash;12 rep</b>; flexibilidade 2&times;/sem, 10&ndash;30 s."),
 ("Crian&ccedil;a","<b>&#8805;60 min/dia</b>; vigoroso+resistido+impacto <b>3&times;/sem</b>. <b>Impacto n&atilde;o se proíbe</b>."),
 ("Idoso","<b>multicomponente</b> + neuromotor (equil&iacute;brio). <b>Vigoroso n&atilde;o &eacute; contraindicado</b>. Sarcopenia = fibra <b>2</b>; sentar-levantar avalia <b>for&ccedil;a</b>."),
 ("Osso","carga/tra&ccedil;&atilde;o tend&atilde;o-osso (<b>piezoel&eacute;trico</b>) estimula osteoblasto; <b>&aacute;gua n&atilde;o</b>."),
 ("Gesta&ccedil;&atilde;o","absolutas: <b>incompet&ecirc;ncia cervical</b> e <b>RCIU</b>."),
 ("Diab&eacute;tico","<b>GLUT-4</b> capta glicose <b>independente de insulina</b>; iniciar com glicemia <b>150&ndash;250</b>; retinopatia &rarr; evitar <b>Valsalva</b>."),
 ("RED-S","<b>&lt;30 kcal/kg MLG</b>; n&atilde;o exige transtorno alimentar nem alto rendimento; tratar <b>corrigindo energia</b>."),
 ("Overtraining","<b>POMS</b> + IVAS de repeti&ccedil;&atilde;o; conduta = <b>repouso</b> prolongado."),
 ("HDL","<b>&lt;40 H / &lt;50 M</b> = risco; <b>&gt;60 subtrai</b> um fator."),
 ("Hiponatremia","causa = <b>hiper-hidrata&ccedil;&atilde;o</b> (diluicional); maratonista que <b>ganha peso</b>."),
 ("Composi&ccedil;&atilde;o","comparar sempre o <b>mesmo m&eacute;todo</b>; bexiga cheia/refei&ccedil;&atilde;o distorce bioimped&acirc;ncia."),
 ("C&acirc;ncer","evid&ecirc;ncia mais forte: <b>c&oacute;lon e mama</b>."),
]),
("Ortopedia",TE,[
 ("Joelho","<b>Lachman 30&deg;</b> = mais sens&iacute;vel (LCA). <b>Hemartrose aguda = LCA</b>. Luxa&ccedil;&atilde;o mais comum = <b>anterior</b>. Menisco: <b>preservar</b>; opera se <b>trava</b> (flap/al&ccedil;a de balde)."),
 ("Tornozelo","entorse <b>lateral por invers&atilde;o</b>, <b>talofibular anterior</b>. Fase aguda <b>PRICE</b>. <b class='hot'>Sindesmose = cir&uacute;rgico</b>; desvio <b>&gt;2 mm</b> = cir&uacute;rgico."),
 ("Ombro","impacto = <b>dor noturna</b>/overhead. Capsulite = <b>diab&eacute;tico</b>, autolimitada, n&atilde;o cir&uacute;rgica. Luxa&ccedil;&atilde;o &rarr; <b>Bankart</b> (labrum &acirc;ntero-inf.) e <b>Hill-Sachs</b> (osso posterior). SLAP = b&iacute;ceps/overhead."),
 ("Cotovelo/punho","epicondilite lateral = <b>extensor radial curto</b> (Cozen). <b>Hook</b> = b&iacute;ceps distal. <b>Jersey finger</b> = flexor profundo. Supracondilar &rarr; <b>nervo radial</b>."),
 ("Quadril","<b>FADIR</b> = impacto &middot; <b>FABER</b> = sacroil&iacute;aca. CAM &alpha;&gt;55&ndash;60&deg;. Falha do conservador &rarr; <b>artroscopia</b>."),
 ("Tend&atilde;o","colágeno; <b>Aquiles roto em jovem = cir&uacute;rgico</b>; tendinopatia <b>n&atilde;o</b> &eacute; AINE/corticoide &mdash; &eacute; <b>exc&ecirc;ntrico</b>."),
 ("Imagem","<b>osso RX &middot; mole RM &middot; tend&atilde;o USG</b>. Fratura por estresse = <b>RM</b>."),
]),
("Emerg&ecirc;ncias &amp; doping",PU,[
 ("Golpe de calor","<b>&gt;40 &deg;C retal + SNC</b> &rarr; <b>esfria antes de transportar</b> (imers&atilde;o)."),
 ("WBGT","crian&ccedil;a cancelar <b>&gt;29</b>; n&atilde;o-aclimatizado <b>&gt;32,3</b>; FIFA cooling break <b>&gt;32</b>."),
 ("Triagem SNC","<b>&gt;40 calor &middot; &lt;35 hipotermia &middot; T normal = hiponatremia</b>."),
 ("Afogamento","<b>grau 3 = edema pulmonar</b> (PA normal) &middot; grau 4 = hipotens&atilde;o; <b>A-B-C</b>; interna a partir do grau 2."),
 ("Concuss&atilde;o","suspeitou, <b>tira e n&atilde;o volta no mesmo dia</b>; <b>SCAT6 m&eacute;dico &middot; CRT6 leigo</b>; RTS 6 passos &#8805;24 h."),
 ("Altitude","<b>AMS acetazolamida</b> &middot; <b>HACE dexametasona + descer</b> &middot; <b>HAPE nifedipina + descer</b>."),
 ("Mergulho","descompressiva/embolia &rarr; <b>recompress&atilde;o + O&#8322;</b>."),
 ("Doping &mdash; entrar na lista","<b>2 de 3</b>: melhora performance, faz mal, fere o esp&iacute;rito. Lista sai set/out, <b>vale 1&ordm; jan</b>."),
 ("S&oacute; em competi&ccedil;&atilde;o","<b>uso social</b>: estimulante, narc&oacute;tico, canabinoide, <b>glicocorticoide</b> (oral/retal/injet&aacute;vel; inalat&oacute;rio e t&oacute;pico liberados)."),
 ("&beta;&#8322;-agonistas","<b>2S + F + V</b>: salbutamol, salmeterol, formoterol, vilanterol (inalat&oacute;rios). <b class='hot'>Fenoterol proibido</b>."),
 ("Esporte espec&iacute;fico","<b>&beta;-bloqueador</b>: tiro com arco, tiro esportivo e <b>subaqu&aacute;tico</b> (dentro E fora)."),
 ("Infus&atilde;o IV","<b>&gt;100 mL/12 h</b> sem indica&ccedil;&atilde;o = m&eacute;todo proibido. CBD <b>isolado</b> &eacute; o &uacute;nico liberado."),
 ("AUT","s&oacute; se <b>n&atilde;o houver alternativa permitida</b>; atleta &eacute; <b>estritamente respons&aacute;vel</b>. Monitoramento 2025: <b>semaglutida</b>. Levotiroxina <b>n&atilde;o</b> &eacute; proibida."),
]),
]

HEAD_O = HEAD_M.replace("font-size:10px;line-height:1.34","font-size:8.6px;line-height:1.3")\
  .replace("table.mt td{border-top:1px solid #e6e0d3;padding:4px 8px;vertical-align:top;font-size:9.5px}",
           "table.mt td{border-top:1px solid #e6e0d3;padding:2.6px 7px;vertical-align:top;font-size:8.4px}")\
  .replace("table.mt td.fato{width:31%","table.mt td.fato{width:23%")\
  .replace("column-count:2","column-count:2")\
  .replace('<div class="tag">o fato &agrave; esquerda &middot; o gancho &agrave; direita<br>leia o gancho em voz alta &mdash; repita 3&times;</div>',
           '<div class="tag">destilado dos coment&aacute;rios das provas<br>letra pequena &mdash; leve no bolso e leia antes de entrar</div>')

htmlO=(HEAD_O.replace("__TITLE__","Pontos de Ouro — destilado (A3)").replace("__EMOJI__","&#127942;")
      .replace("__H1__","Pontos de Ouro &mdash; tudo o que cai, destilado")
      .replace("__KICK__","TEME 2026 &middot; o que saber DE COR &middot; s&iacute;ntese das provas 2022&ndash;2025")
      .replace("__FOOT__","TEME 2026 &middot; destilado dos coment&aacute;rios do Prof. Franz (provas 2022&ndash;2025) &middot; material de estudo pessoal")
      .replace("__BODY__","".join(sechtml(t,"&#9679;",c,i) for (t,c,i) in OURO)))
io.open("_TEME-PontosDeOuro-Destilado-A3.html","w",encoding="utf-8").write(htmlO)
print("ouro ok:",sum(len(b[2]) for b in OURO),"linhas")
