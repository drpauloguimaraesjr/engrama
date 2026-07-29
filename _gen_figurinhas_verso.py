# -*- coding: utf-8 -*-
import io

# verso (pagina 2): (titulo, cor, subtitulo, [ (rotulo, texto) ... ])
FIGS = [
 ("Tornozelo &amp; p&eacute;","#b5623a","conduta &middot; imagem &amp; cirurgia",[
   ("&#129701; RX (Ottawa)","fratura, mortise, base do 5&ordm; MT; <b>RX sob estresse</b> (seda&ccedil;&atilde;o) p/ sindesmose"),
   ("RM","ligamentos, sindesmose, les&atilde;o osteocondral do t&aacute;lus"),
   ("USG","Aquiles / fibulares (din&acirc;mico)"),
   ("Conservador","<b>PRICE</b> (fase 1) &rarr; funcional / propriocep&ccedil;&atilde;o"),
   ("&#9888; Cir&uacute;rgico","<b>sindesmose</b> &middot; desvio <b>&gt;2mm</b> &middot; fratura articular &middot; Weber C &rarr; <b>osteoss&iacute;ntese</b> + fixa&ccedil;&atilde;o da sindesmose"),
 ]),
 ("Joelho","#2f6f8f","conduta &middot; imagem &amp; cirurgia",[
   ("&#129701; RX","fratura, alinhamento, <b>Segond</b> (avuls&atilde;o = marcador de LCA)"),
   ("RM","<b>padr&atilde;o-ouro</b>: LCA/LCP, meniscos, cartilagem"),
   ("USG","tend&otilde;es, cisto de Baker; <b>N&Atilde;O v&ecirc; cruzados</b>"),
   ("LCA completo (atleta)","<b>reconstru&ccedil;&atilde;o</b> (enxerto patelar/isquiotibiais). Retorno futebol <b>8 meses</b>"),
   ("Menisco","opera se <b>TRAVA</b> (flap / al&ccedil;a de balde): sutura (zona vermelha) &times; meniscectomia parcial. Condromal&aacute;cia/tendinite = conservador"),
 ]),
 ("Quadril","#2f6f8f","conduta &middot; imagem &amp; cirurgia",[
   ("&#129701; RX (AP + Dunn)","<b>&acirc;ngulo alfa</b> (CAM &gt;55&ndash;60&deg;), cobertura acetabular (pincer)"),
   ("Artro-RM","labrum, condral"),
   ("USG","bursa, derrame, guia de infiltra&ccedil;&atilde;o"),
   ("Conservador","reabilita&ccedil;&atilde;o do impacto f&ecirc;moro-acetabular"),
   ("&#9888; Falha do conservador","<b>cir&uacute;rgico</b>: artroscopia com <b>resse&ccedil;&atilde;o do CAM</b> (osteoplastia) + reparo do labrum"),
 ]),
 ("Ombro &middot; manguito","#b5623a","conduta &middot; imagem &amp; cirurgia",[
   ("&#129701; RX","espa&ccedil;o subacromial, calcifica&ccedil;&atilde;o"),
   ("USG","&oacute;tima p/ <b>manguito</b> (din&acirc;mico) &mdash; <b>N&Atilde;O v&ecirc; labrum</b>"),
   ("Artro-RM","manguito + labrum"),
   ("Conservador","reabilita&ccedil;&atilde;o do manguito / impacto"),
   ("&#9888; Cir&uacute;rgico","<b>reparo artrosc&oacute;pico</b> do manguito (grau/idade/demanda). Capsulite (diab&eacute;tico) = conservador, autolimitada"),
 ]),
 ("Ombro &middot; labrum","#8a4b8f","conduta &middot; imagem &amp; cirurgia",[
   ("&#129701; RX","<b>Hill-Sachs</b>, <b>Bankart &oacute;sseo</b>"),
   ("Artro-RM","<b>padr&atilde;o p/ labrum</b> (SLAP / Bankart)"),
   ("SLAP","conservador; refrat&aacute;rio &rarr; reparo / <b>tenodese do b&iacute;ceps</b>"),
   ("&#9888; Luxa&ccedil;&atilde;o recidivante","<b>Bankart artrosc&oacute;pico</b>; com perda &oacute;ssea (Bankart &oacute;sseo/Hill-Sachs amplo) &rarr; <b>Latarjet</b>"),
   ("Gatilho","recidiva / perda &oacute;ssea"),
 ]),
 ("Cotovelo","#b5623a","conduta &middot; imagem &amp; cirurgia",[
   ("&#129701; RX","fratura, corpo livre, supracondilar (&rarr; nervo radial)"),
   ("RM","LCU, tend&otilde;es, epicondilite"),
   ("USG","<b>muito &uacute;til</b>: epicondilite, b&iacute;ceps distal, LCU din&acirc;mico"),
   ("Epicondilite","conservador (exc&ecirc;ntrico, <b>PRP aprovado CFM</b>); refrat&aacute;rio &rarr; cirurgia"),
   ("&#9888; Cir&uacute;rgico","<b>ruptura do b&iacute;ceps distal</b> (reinser&ccedil;&atilde;o); LCU &rarr; reconstru&ccedil;&atilde;o (<b>Tommy John</b>) em arremessador"),
 ]),
 ("Punho &amp; m&atilde;o","#3f7d5f","conduta &middot; imagem &amp; cirurgia",[
   ("&#129701; RX","<b>escafoide!</b>, gap SL (Terry-Thomas), semilunar"),
   ("RM","SL, TFCC, <b>fratura oculta de escafoide</b>"),
   ("USG","tend&otilde;es, De Quervain, g&acirc;nglio"),
   ("&#9888; Cir&uacute;rgico","<b>Jersey finger</b> (reinser&ccedil;&atilde;o do flexor profundo); <b>escafolunar / peri-semilunar</b> (redu&ccedil;&atilde;o + fixa&ccedil;&atilde;o/reparo)"),
   ("De Quervain","conservador &rarr; infiltra&ccedil;&atilde;o &rarr; libera&ccedil;&atilde;o cir&uacute;rgica"),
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
<title>Figurinhas de ortopedia — VERSO: condutas (10×6 cm)</title>
<style>
  @page{ size: A4 portrait; margin: 3mm; }
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#141412;--body:#2b2b28;--mut:#6a6a62;--line:#d9d3c6;--red:#c2453a}
  html,body{background:#fff;font-family:'Inter',system-ui,sans-serif;color:var(--body)}
  .sheet{display:flex;flex-wrap:wrap;gap:2mm;justify-content:center;align-content:flex-start}
  .fig{width:100mm;height:60mm;border:1px dashed #b9b3a4;border-radius:2.5mm;padding:3mm 3.6mm;overflow:hidden;
       page-break-inside:avoid;break-inside:avoid;position:relative;background:#fff}
  .fig::before{content:"";position:absolute;left:0;top:0;bottom:0;width:2.4mm;background:var(--c);border-radius:2.5mm 0 0 2.5mm}
  .fh{display:flex;align-items:baseline;gap:6px;border-bottom:1.5px solid var(--c);padding:0 0 1.4mm 2mm;margin-bottom:1.6mm}
  .ft{font-size:13px;font-weight:800;color:var(--ink);line-height:1}
  .fs{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:6.5px;letter-spacing:.05em;text-transform:uppercase;color:var(--c);font-weight:600}
  ul{list-style:none;margin:0;padding-left:2mm}
  li{display:flex;gap:4px;margin:0 0 1.15mm;font-size:8px;line-height:1.28}
  li .mn{color:var(--c);font-weight:700;white-space:nowrap;flex:none}
  li .mn::after{content:" —";color:var(--mut)}
  li span{color:var(--body)}
  li b{color:var(--ink)}
</style></head><body>
<div class="sheet">
__CARDS__
</div>
</body></html>"""
HTML=HTML.replace("__CARDS__",cards)
io.open("_figurinhas_verso.html","w",encoding="utf-8").write(HTML)
print("ok",len(FIGS),"versos")
