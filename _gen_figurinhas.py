# -*- coding: utf-8 -*-
import io

# cada figurinha: (titulo, cor, subtitulo, [ (nome, texto) ... ])
FIGS = [
 ("Tornozelo &amp; p&eacute;","#b5623a","exame semiol&oacute;gico",[
   ("Inspe&ccedil;&atilde;o","edema e equimose (torna-se <b>gravitacional</b> com o tempo)"),
   ("Palpa&ccedil;&atilde;o","base do <b>5&ordm; metatarso</b> &mdash; avuls&atilde;o do fibular curto (entorse em invers&atilde;o)"),
   ("Thompson","DV, comprime o tr&iacute;ceps sural; <b>+ (ruptura de Aquiles) = p&eacute; N&Atilde;O se move</b>"),
   ("Sindesmose","entorse em invers&atilde;o &rarr; checar t&iacute;bia-f&iacute;bula; <b>les&atilde;o = cir&uacute;rgico</b>"),
 ]),
 ("Joelho","#2f6f8f","exame semiol&oacute;gico",[
   ("Lachman","<b>30&deg;</b> flex&atilde;o, estabiliza f&ecirc;mur distal, anterioriza a t&iacute;bia &mdash; <b>+ sens&iacute;vel (LCA)</b>"),
   ("Gaveta anterior / posterior","<b>90&deg;</b> &mdash; anterioriza (LCA) / empurra a t&iacute;bia (LCP)"),
   ("Pivot shift","RI + valgo + flex&atilde;o (clique) &mdash; + espec&iacute;fico, sob seda&ccedil;&atilde;o"),
   ("McMurray / Apley","flex&atilde;o + rota&ccedil;&atilde;o (dor = menisco) / DV, compress&atilde;o axial"),
   ("Condropatia patelar","empurra a patela p/ baixo + contrai qu&aacute;dr&iacute;ceps &rarr; dor"),
   ("&#9888; Hemartrose aguda","= forte indicativo de les&atilde;o do <b>LCA</b>"),
 ]),
 ("Quadril","#2f6f8f","exame semiol&oacute;gico",[
   ("FADIR","<b>F</b>lex&atilde;o + <b>AD</b>u&ccedil;&atilde;o + <b>I</b>R (rot. interna) &rarr; <b>impacto f&ecirc;moro-acetabular</b>"),
   ("FABER (Patrick)","<b>F</b>lex&atilde;o + <b>AB</b>du&ccedil;&atilde;o + <b>E</b>R (rot. externa) &rarr; <b>sacroil&iacute;aca</b>"),
   ("Grupos musculares","dor &agrave; rota&ccedil;&atilde;o interna &rarr; gl&uacute;teo m&eacute;dio / tensor da f&aacute;scia lata"),
 ]),
 ("Ombro","#b5623a","exames semiol&oacute;gicos",[
   ("Jobe (esvaziar a lata)","abdu&ccedil;&atilde;o resistida &rarr; <b>supraespinhoso</b>"),
   ("Gerber / take-off","dorso da m&atilde;o nas costas, afasta contra resist&ecirc;ncia &rarr; <b>subescapular</b>"),
   ("Infraespinhoso","bra&ccedil;o em flex&atilde;o 90&deg;, <b>rota&ccedil;&atilde;o externa</b> resistida"),
   ("Yergason","cotovelo 90&deg; pronado, <b>supina&ccedil;&atilde;o</b> resistida &rarr; <b>SLAP</b>"),
   ("Speed","ombro 90&deg;, cotovelo estendido, supinado, eleva contra resist&ecirc;ncia &rarr; SLAP"),
 ]),
 ("Ombro","#8a4b8f","les&otilde;es",[
   ("Labrum","fibrocartilagem que estabiliza (glenoide plana + cabe&ccedil;a redonda)"),
   ("SLAP","labrum <b>superior</b> (inser&ccedil;&atilde;o da cabe&ccedil;a longa do b&iacute;ceps, &#8220;meio-dia&#8221;) &mdash; overhead/overuse"),
   ("Bankart","labrum <b>&acirc;ntero-inferior</b> &mdash; luxa&ccedil;&atilde;o anterior"),
   ("Hill-Sachs","fratura da <b>cabe&ccedil;a umeral posterior</b> &mdash; luxa&ccedil;&atilde;o anterior"),
   ("Capsulite adesiva","jovem <b>diab&eacute;tico</b>, rigidez progressiva, autolimitada"),
   ("S&iacute;ndrome do impacto","<b>dor noturna</b>, dif&iacute;cil deitar sobre o lado"),
 ]),
 ("Cotovelo","#b5623a","exame semiol&oacute;gico",[
   ("Epicondilite lateral","<i>tennis elbow</i> &mdash; <b>extensor radial curto do carpo</b>"),
   ("Cozen","cotovelo 90&deg;, pronado, <b>extens&atilde;o de punho</b> resistida &rarr; dor no epic&ocirc;ndilo lateral"),
   ("Epicondilite medial","<i>golfer</i> &mdash; flexores; cotovelo 90&deg; supinado, <b>flex&atilde;o de punho</b> resistida"),
   ("Hook test","engancha o <b>tend&atilde;o distal do b&iacute;ceps</b>; ruptura = n&atilde;o palp&aacute;vel"),
   ("&#9888; Fratura supracondilar","(p&oacute;stero-medial) &rarr; les&atilde;o do <b>nervo radial</b>"),
 ]),
 ("Punho","#2f6f8f","les&otilde;es",[
   ("Jersey finger","avuls&atilde;o do <b>flexor profundo dos dedos</b>"),
   ("Como identificar","n&atilde;o flete o dedo ap&oacute;s trauma (segurar o kimono; rugby / FA)"),
   ("Escafolunar","les&atilde;o ligamentar"),
   ("Semilunar","fratura-luxa&ccedil;&atilde;o"),
 ]),
]

def fightml(titulo,cor,sub,itens):
    lis="".join('<li><b class="mn">%s</b><span>%s</span></li>'%(n,t) for (n,t) in itens)
    return ('<div class="fig" style="--c:%s">'
            '<div class="fh"><span class="ft">%s</span><span class="fs">%s</span></div>'
            '<ul>%s</ul></div>')%(cor,titulo,sub,lis)

cards="".join(fightml(*f) for f in FIGS)

HTML = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@600&display=swap" rel="stylesheet">
<title>Figurinhas de ortopedia — exames semiológicos (10×6 cm)</title>
<style>
  @page{ size: A4 portrait; margin: 3mm; }
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#141412;--body:#2b2b28;--mut:#6a6a62;--line:#d9d3c6}
  html,body{background:#fff;font-family:'Inter',system-ui,sans-serif;color:var(--body)}
  .sheet{display:flex;flex-wrap:wrap;gap:2mm;justify-content:center;align-content:flex-start}
  .fig{width:100mm;height:60mm;border:1px dashed #b9b3a4;border-radius:2.5mm;padding:3mm 3.6mm;overflow:hidden;
       page-break-inside:avoid;break-inside:avoid;position:relative;background:#fff}
  .fig::before{content:"";position:absolute;left:0;top:0;bottom:0;width:2.4mm;background:var(--c);border-radius:2.5mm 0 0 2.5mm}
  .fh{display:flex;align-items:baseline;gap:6px;border-bottom:1.5px solid var(--c);padding:0 0 1.4mm 2mm;margin-bottom:1.6mm}
  .ft{font-size:13.5px;font-weight:800;color:var(--ink);line-height:1}
  .fs{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:7px;letter-spacing:.06em;text-transform:uppercase;color:var(--c);font-weight:600}
  ul{list-style:none;margin:0;padding-left:2mm}
  li{display:flex;gap:4px;margin:0 0 1.15mm;font-size:8px;line-height:1.28}
  li .mn{color:var(--c);font-weight:700;white-space:nowrap;flex:none}
  li .mn::after{content:" —";color:var(--mut)}
  li span{color:var(--body)}
  li b{color:var(--ink)}
  .foot{width:100%;text-align:center;font-family:'JetBrains Mono',monospace;font-size:6.5px;color:var(--mut);margin-top:1.5mm}
</style></head><body>
<div class="sheet">
__CARDS__
</div>
</body></html>"""
HTML=HTML.replace("__CARDS__",cards)
io.open("_figurinhas.html","w",encoding="utf-8").write(HTML)
print("ok",len(FIGS),"figurinhas")
