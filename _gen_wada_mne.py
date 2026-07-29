# -*- coding: utf-8 -*-
import io
BL,GD,RD,GR,PU,TE = "#2f6f8f","#b3841f","#c2453a","#3f7d5f","#8a4b8f","#b5623a"

SECS = [
("O conceito &mdash; o que entra na lista","&#9733;",GD,[
  ("A regra dos 2 de 3","<b>2 de 3 crit&eacute;rios</b>: (1) melhora a performance &middot; (2) faz mal &agrave; sa&uacute;de &middot; (3) fere o esp&iacute;rito do esporte"),
  ("Calend&aacute;rio da lista","<b>Sai set/out &middot; VALE a partir de 1&ordm; de janeiro</b> &mdash; revisada todo ano"),
  ("Idioma oficial","<b>Ingl&ecirc;s e franc&ecirc;s valem; portugu&ecirc;s (ABCD) &eacute; tradu&ccedil;&atilde;o</b> &mdash; conflito &rarr; vale o ingl&ecirc;s"),
  ("Responsabilidade estrita","<b>&#8220;Est&aacute; no seu corpo, o problema &eacute; seu&#8221;</b> &mdash; o ATLETA responde, n&atilde;o o m&eacute;dico"),
  ("Lista de monitoramento","<b>N&atilde;o &eacute; proibida &mdash; est&aacute; sendo vigiada</b> (j&aacute; passaram cafe&iacute;na e creatina)"),
]),
("Proibido S&Oacute; em competi&ccedil;&atilde;o","&#127881;",RD,[
  ("O gancho","<b>&#8220;O que rola na FESTA&#8221;</b> = uso social: <b>Estimulante &middot; Narc&oacute;tico &middot; Canabinoide &middot; Glicocorticoide</b>"),
  ("Quando come&ccedil;a a competi&ccedil;&atilde;o","<b>23h59 da v&eacute;spera</b> at&eacute; o fim da premia&ccedil;&atilde;o"),
  ("Glicocorticoide &mdash; a via decide","<b class='hot'>Proibido: Oral, Retal, Injet&aacute;vel</b> (EV, IM, <b>intra-articular</b>) &middot; <b class='ok'>Liberado: inalat&oacute;rio e t&oacute;pico</b>"),
  ("Estimulantes","<b>Lisdexanfetamina (Vyvanse), cocaína, pseudoefedrina</b>. <b class='hot'>Neosaldina tem isometepteno = S6</b>"),
  ("Narc&oacute;ticos","<b>Tramadol entrou</b> (onda anti-opioide) &middot; morfina, oxicodona"),
  ("Canabinoide","<b class='hot'>S&Oacute; o CBD ISOLADO &eacute; liberado</b> &mdash; broad e full spectrum, N&Atilde;O (a via n&atilde;o importa, o composto sim)"),
]),
("Proibido O TEMPO TODO (dentro e fora)","&#128260;",BL,[
  ("A ordem das classes","<b>S0 n&atilde;o aprovada &middot; S1 anabolizante &middot; S2 peptídeo/EPO/GH &middot; S3 &beta;&#8322; &middot; S4 modulador metab&oacute;lico &middot; S5 diur&eacute;tico</b>"),
  ("S0","<b>Nem no mercado chegou</b>: retatrutida, <b>BPC-157, TB-500</b> (peptídeos sem aprova&ccedil;&atilde;o humana)"),
  ("S1 anabolizantes","Testosterona <b>1:1</b> &middot; estanozolol <b>30&times;</b> mais anab&oacute;lico &middot; SARMs entram aqui"),
  ("S4 &mdash; a pegadinha","<b class='hot'>INSULINA &eacute; S4</b> (modulador metab&oacute;lico), n&atilde;o S2. Tamb&eacute;m: meld&ocirc;nio, tamoxifeno, inibidor de miostatina"),
  ("S5 diur&eacute;tico","<b>Dilui a urina = mascarante</b>. 1&ordm; crit&eacute;rio do exame &eacute; a <b>densidade urin&aacute;ria</b> (1010&ndash;1030; pH 6&ndash;8)"),
]),
("&beta;&#8322;-agonistas &mdash; cai TODO ANO","&#129696;",GR,[
  ("Os 4 liberados","<b>2S + F + V</b>: <b>S</b>albutamol &middot; <b>S</b>almeterol &middot; <b>F</b>ormoterol &middot; <b>V</b>ilanterol"),
  ("A condi&ccedil;&atilde;o","<b>S&oacute; INALAT&Oacute;RIO e em dose terap&ecirc;utica</b> (salbutamol 1600 mcg/24h; formoterol 54; salmeterol 200; vilanterol 25)"),
  ("O que sempre cai como errado","<b class='hot'>FEnoterol &mdash; &#8220;FE de FErrado&#8221;</b> &middot; terbutalina tamb&eacute;m N&Atilde;O"),
  ("Sistêmico","<b>Salbutamol por via ORAL &eacute; proibido</b> &mdash; a via muda tudo"),
]),
("Esporte espec&iacute;fico &mdash; &beta;-bloqueador","&#127919;",PU,[
  ("A l&oacute;gica","<b>Onde precisa de MIRA e m&atilde;o firme</b> (P1) &mdash; tira o tremor"),
  ("Dentro E fora","<b>Tiro com arco &middot; Tiro esportivo &middot; Subaqu&aacute;tico/mergulho</b> (os 3 do asterisco)"),
  ("S&oacute; em competi&ccedil;&atilde;o","<b>Golfe, dardo, automobilismo, bilhar</b>"),
  ("A pergunta cl&aacute;ssica","Atleta de tiro hipertenso: <b class='hot'>evita &beta;-bloq e diur&eacute;tico</b> &rarr; usa <b>IECA/BRA</b> (enalapril, losartana)"),
  ("A exce&ccedil;&atilde;o","Se for <b>p&oacute;s-IAM</b> (&beta;-bloq reduz mortalidade, insubstitu&iacute;vel) &rarr; a&iacute; sim <b>pede AUT</b>"),
]),
("M&eacute;todos proibidos (M1&ndash;M3)","&#9878;",TE,[
  ("M1 sangue","<b>Auto-hemotransfus&atilde;o, EPO</b> &middot; <b class='hot'>NOVO 2026: MON&Oacute;XIDO DE CARBONO</b>"),
  ("M2 manipula&ccedil;&atilde;o","<b class='hot'>Infus&atilde;o IV &gt;100 mL em 12 h</b> sem indica&ccedil;&atilde;o cl&iacute;nica (&#8220;festa do soro&#8221;) &middot; adulterar amostra"),
  ("M3 gen&eacute;tico","<b>&Aacute;cido nucleico, c&eacute;lula modificada</b> (at&eacute; infundir mitoc&ocirc;ndria entra aqui)"),
  ("&Aacute;gua","<b>Beber &aacute;gua &agrave; vontade N&Atilde;O &eacute; doping</b> (a regra dos 100 mL &eacute; s&oacute; IV)"),
]),
("AUT / TUE","&#128221;",GD,[
  ("O crit&eacute;rio-mestre","<b>S&oacute; se N&Atilde;O houver alternativa permitida</b> + h&aacute; indica&ccedil;&atilde;o cl&iacute;nica + n&atilde;o melhora al&eacute;m do normal"),
  ("O exemplo did&aacute;tico","<b>Diab&eacute;tico tipo 1 &rarr; insulina</b> (n&atilde;o tem substituto) &mdash; AUT aprovada"),
  ("O contra-exemplo","<b>Hipertenso com diur&eacute;tico</b> &rarr; AUT NEGADA (existem outros anti-hipertensivos)"),
  ("Quem julga","<b>CAUT, ligada &agrave; ABCD</b> no Brasil &middot; pedir <b>&#8805;30 dias antes</b>; existe AUT retroativa em emerg&ecirc;ncia"),
  ("Diabetes tipo 2","<b>Nenhum</b> (metformina, iSGLT2, iDPP-4, GLP-1) precisa de AUT"),
]),
("2025&ndash;2026 &mdash; o que mudou","&#128276;",RD,[
  ("Monitoramento 2025","<b>Semaglutida</b> (e a tirzepatida na fila) &mdash; classe dos <b>an&aacute;logos de GLP-1</b>"),
  ("Novo m&eacute;todo 2026","<b>Mon&oacute;xido de carbono</b> (usado no ciclismo) &mdash; dentro e fora"),
  ("N&Atilde;O &eacute; proibida","<b>Levotiroxina</b> &middot; <b>cafe&iacute;na</b> (saiu at&eacute; do monitoramento)"),
  ("Suplementos","<b>~15% contaminados</b> (estudo de Colônia) &mdash; compre 2 do mesmo lote, guarde 1"),
]),
]

def sechtml(titulo,emoji,cor,itens):
    rows="".join('<tr><td class="fato">%s</td><td class="mne">%s</td></tr>'%(f,m) for (f,m) in itens)
    return ('<div class="sec" style="--c:%s"><div class="sh"><span class="se">%s</span><span class="st">%s</span></div>'
            '<table class="mt"><tbody>%s</tbody></table></div>')%(cor,emoji,titulo,rows)

HTML = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@600&display=swap" rel="stylesheet">
<title>Doping / WADA — mnemônicos (A3)</title>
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
  table.mt td.fato{width:29%;color:var(--mut);font-weight:600}
  table.mt td.mne b{color:var(--ink)}
  table.mt tr:first-child td{border-top:0}
  .hot{color:var(--red);font-weight:700} .ok{color:var(--green);font-weight:700}
  .foot{font-family:'JetBrains Mono',monospace;font-size:8px;color:var(--mut);margin-top:5px;border-top:1px solid var(--line);padding-top:5px}
</style></head><body>
<div class="head"><div class="em">&#128137;</div>
  <div><div class="kick">TEME 2026 &middot; doping / WADA &middot; atualizado com a aula de 24/07 &middot; estudo A3</div>
  <h1>Doping &amp; WADA &mdash; mnem&ocirc;nicos pra grudar</h1></div>
  <div class="tag">o fato &agrave; esquerda &middot; o gancho &agrave; direita<br><span class="hot">vermelho = pegadinha da prova</span></div>
</div>
<div class="cols">__BODY__</div>
<div class="foot">TEME 2026 &middot; aula de doping do Prof. Franz (24/07) + Dr. Solera + provas 2022&ndash;2025 &middot; lista WADA 2025/2026 &middot; material de estudo pessoal</div>
</body></html>"""
HTML=HTML.replace("__BODY__","".join(sechtml(*s) for s in SECS))
io.open("_wada_mne.html","w",encoding="utf-8").write(HTML)
print("ok",sum(len(s[3]) for s in SECS),"ganchos")
