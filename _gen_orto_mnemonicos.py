# -*- coding: utf-8 -*-
import io

# secao: (titulo, emoji, cor, [ (fato, mnemonico) ... ])
SECS = [
("Regras gerais &mdash; valem p/ tudo","&#9733;","#b3841f",[
  ("Que exame de imagem pedir","<b>Osso &rarr; RX</b> &middot; <b>Mole</b> (ligamento/menisco/labrum) <b>&rarr; RM</b> (padr&atilde;o-ouro) &middot; <b>Tend&atilde;o que mexe &rarr; USG</b> (n&atilde;o v&ecirc; cruzado nem labrum)"),
  ("Fratura por estresse","<b>estRESSe &rarr; RESSon&acirc;ncia</b> (hoje; antes era cintilografia)"),
  ("Quando &eacute; cir&uacute;rgico","<b>TRAVOU &middot; DESVIOU (&gt;2mm) &middot; ROMPEU inteiro &middot; FALHOU o conservador &rarr; BISTURI</b>"),
  ("Como responder na discursiva","<b>Como m&eacute;dico do esporte:</b> objetivo, <b>direciona a conduta</b>, N&Atilde;O descreve o ato cir&uacute;rgico"),
]),
("Tornozelo &amp; p&eacute;","&#129358;","#b5623a",[
  ("Ordem dos ligamentos laterais","<b>A-C-P</b>: <b>A</b>nterior talofibular (1&ordm;, mais fraco) &rarr; <b>C</b>alcaneofibular &rarr; <b>P</b>osterior. <i>&#8220;o Anterior &eacute; o primeiro a cair&#8221;</i>"),
  ("Invers&atilde;o &times; evers&atilde;o","<b>INvers&atilde;o</b> vira pra dentro (IN) e rasga o <b>lado de fora (LTFA)</b> &middot; <b>Evers&atilde;o &rarr; dEltoide</b> (E com E), lado de dentro"),
  ("Sindesmose","<b>SINdesmose pede SERRA</b> (cir&uacute;rgico). Pista: <b>tra&ccedil;o espiral = tor&ccedil;&atilde;o</b>"),
  ("Fratura maleolar","<b>Passou de 2 (mm), vai pro bloco</b>"),
  ("Thompson","<b>Aperto a panturrilha; p&eacute; N&Atilde;O mexe = Aquiles rompeu</b> (positivo = p&eacute; parado)"),
]),
("Joelho","&#129357;","#2f6f8f",[
  ("&Acirc;ngulos das manobras","<b>Menos grau, mais sens&iacute;vel: LACHMAN 30</b> &middot; <b>mais grau, GAVETA 90</b>"),
  ("Fun&ccedil;&atilde;o dos cruzados","<b>Cruzado Anterior = Anterioriza</b> (segura a t&iacute;bia pra n&atilde;o ir pra frente)"),
  ("Formato dos meniscos","<b>Medial = C</b> (meia-lua Curva) &middot; <b>Lateral = O</b> (anel redOndo) &mdash; <i>&#8220;inCo / lat-O&#8221;</i>"),
  ("Hemartrose aguda","<b>Sangrou dentro = Cruzado Anterior</b>"),
  ("Pivot shift","<b>PIVÔ s&oacute; aparece com o paciente anestesiado</b> (mais espec&iacute;fico)"),
  ("Menisco: operar?","<b>TRAVOU (flap / al&ccedil;a de balde) = corta</b>; sen&atilde;o poupa (sutura na zona vermelha)"),
  ("Pre&ccedil;o da meniscectomia","<b>Tirou menisco &rarr; artrose: 5 anos 70%, 10 anos 100%</b>"),
  ("Retorno do LCA","<b>Futebol = 8 meses</b> (o &#8734; deitado vira 8)"),
]),
("Ombro","&#128170;","#8a4b8f",[
  ("Manguito &mdash; fun&ccedil;&atilde;o","<b>Supra sobe o bra&ccedil;o</b> (Jobe/abdu&ccedil;&atilde;o) &middot; <b>Infra + redondo giram pra fora</b> (rot. ext.) &middot; <b>Sub esconde a m&atilde;o atr&aacute;s</b> (Gerber/rot. int.)"),
  ("SLAP","<b>SLAP = tapa no ombro do arremessador</b>; labrum de <b>cima (Superior)</b>, pega o <b>b&iacute;ceps</b>"),
  ("Bankart &times; Hill-Sachs","<b>Bankart = mole, na frente</b> (labrum &acirc;ntero-inferior) &middot; <b>Hill-Sachs = osso, atr&aacute;s</b> (cabe&ccedil;a umeral posterior)"),
  ("Luxa&ccedil;&atilde;o","<b>Luxa pra frente</b> (anterior = mais comum)"),
  ("Capsulite adesiva","<b>Ombro CONGELADO = Diab&eacute;tico + dor &agrave; noite</b>, autolimitada"),
]),
("Quadril","&#128692;","#2f6f8f",[
  ("FADIR &times; FABER","<b>aDu&ccedil;&atilde;o+rot.Interna (Dentro) &rarr; quaDril</b> (FADIR / impacto) &middot; <b>aBdu&ccedil;&atilde;o+rot.Externa (Fora) &rarr; sacro</b> (FABER / sacroil&iacute;aca)"),
  ("O gancho da letra","<b>D de Dentro/aDu&ccedil;&atilde;o = quaDril</b> &middot; <b>B de aBdu&ccedil;&atilde;o = sacroil&iacute;aca</b>"),
  ("Ligamento mais forte","<b>O Y &eacute; o mais forte</b> (iliofemoral / Y de Bigelow)"),
  ("Impacto CAM","<b>&acirc;ngulo alfa &gt; 55&deg; = corcova (CAM) no f&ecirc;mur</b>"),
]),
("Cotovelo &amp; punho","&#9995;","#b5623a",[
  ("Epicondilite lateral","<b>Tenista faz backhand (estende o punho) &rarr; LATERAL, extensor radial CURTO</b> (teste de Cozen)"),
  ("Epicondilite medial","<b>Golfista fecha a m&atilde;o (flete) &rarr; MEDIAL, flexores</b>"),
  ("Hook test","<b>Hook = gancho no b&iacute;ceps distal</b> (rompeu = n&atilde;o engancha) &rarr; cir&uacute;rgico"),
  ("Fratura supracondilar","<b>SupraCondilar da crian&ccedil;a &rarr; nervo RADIAL</b>"),
  ("Jersey finger","<b>Segurou a camisa, arrancou o FLEXOR profundo</b> (n&atilde;o dobra a ponta do dedo) &rarr; cir&uacute;rgico"),
  ("Escafoide","<b>Dor na tabaqueira anat&ocirc;mica; RX normal + suspeita &rarr; RM</b> (fratura oculta)"),
]),
]

def sechtml(titulo,emoji,cor,itens):
    rows="".join('<tr><td class="fato">%s</td><td class="mne">%s</td></tr>'%(f,m) for (f,m) in itens)
    return ('<div class="sec" style="--c:%s">'
            '<div class="sh"><span class="se">%s</span><span class="st">%s</span></div>'
            '<table class="mt"><tbody>%s</tbody></table></div>')%(cor,emoji,titulo,rows)

body="".join(sechtml(*s) for s in SECS)

HTML = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@600&display=swap" rel="stylesheet">
<title>Ortopedia — mnemônicos p/ decorar (A3)</title>
<style>
  @page{ size: A3 portrait; margin: 10mm; }
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#141412;--body:#2b2b28;--mut:#6a6a62;--line:#d9d3c6;--paper:#fbf9f4;--red:#c2453a}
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
  .foot{font-family:'JetBrains Mono',monospace;font-size:8px;color:var(--mut);margin-top:6px;border-top:1px solid var(--line);padding-top:5px}
</style></head><body>
<div class="head"><div class="em">&#129504;</div>
  <div><div class="kick">TEME 2026 &middot; ortopedia &middot; ganchos de mem&oacute;ria &middot; estudo A3</div>
  <h1>Ortopedia &mdash; mnem&ocirc;nicos pra grudar</h1></div>
  <div class="tag">o fato &agrave; esquerda &middot; o gancho &agrave; direita<br>leia o gancho em voz alta &mdash; repita 3&times;</div>
</div>
<div class="cols">
__BODY__
</div>
<div class="foot">TEME 2026 &middot; ganchos mnem&ocirc;nicos sobre a aula do Prof. Franz + provas 2024&ndash;2025 &middot; material de estudo pessoal &mdash; associa&ccedil;&atilde;o livre p/ mem&oacute;ria</div>
</body></html>"""
HTML=HTML.replace("__BODY__",body)
io.open("_orto_mnemonicos.html","w",encoding="utf-8").write(HTML)
print("ok",sum(len(s[3]) for s in SECS),"ganchos")
