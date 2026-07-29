# -*- coding: utf-8 -*-
import glob, re, html as H, json, fitz
def strip(s): s=re.sub(r'-\s*<br\s*/?>','-',s);s=re.sub(r'<br\s*/?>',' ',s);s=re.sub(r'<[^>]+>','',s);s=H.unescape(s);return re.sub(r'\s+',' ',s).strip()
def esc(x): return H.escape(x)

def build_meta(pattern, num_re):
    out=[]
    for f in sorted(glob.glob(pattern), key=lambda f:int(re.search(num_re,f).group(1))):
        s=open(f,encoding="utf-8").read(); n=int(re.search(num_re,f).group(1))
        t=strip(re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S).group(1))
        sub=re.search(r"font-style:italic;font-size:23px[^>]*>(.*?)</p>",s,re.S); sub=strip(sub.group(1)) if sub else ""
        pages=len(fitz.open(f.replace('.dc.html','.pdf')))
        out.append({"n":n,"title":t,"subtitle":sub,"dc":f,"pdf":f.replace('.dc.html','.pdf'),"pages":pages})
    return out

# ---- CARDIO ----
cardio=build_meta("Modulo-*.dc.html", r'Modulo-(\d+)')
CPART={1:"I",2:"I",3:"I",4:"II",5:"II",6:"II",7:"III",8:"III",9:"IV",10:"IV",11:"IV",12:"IV",13:"IV",14:"IV",15:"IV",16:"IV",17:"IV"}
for m in cardio: m["parte"]=CPART[m["n"]]
apf="Apendice-A-valores-normais-casos.dc.html"; aps=open(apf,encoding="utf-8").read()
cardio.append({"n":99,"label":"A","parte":"AP","title":strip(re.search(r'<h1[^>]*>(.*?)</h1>',aps,re.S).group(1)),
  "subtitle":strip(re.search(r"font-style:italic;font-size:23px[^>]*>(.*?)</p>",aps,re.S).group(1)),
  "dc":apf,"pdf":apf.replace('.dc.html','.pdf'),"pages":len(fitz.open(apf.replace('.dc.html','.pdf')))})
CPN={"I":"Parte I · Fundamentos fisiológicos","II":"Parte II · Avaliação do atleta","III":"Parte III · Prescrição & performance","IV":"Parte IV · Temas especiais & clínica","AP":"Apêndices · referência rápida"}

# ---- BRUKNER ----
bk=build_meta("BK-*.dc.html", r'BK-(\d+)')
BKPART={1:"F",2:"F",3:"F",4:"F",5:"R",6:"R",7:"R",8:"R",9:"R",10:"R",11:"R",12:"R",13:"P",14:"P",15:"M",16:"M",17:"M",18:"M"}
for m in bk: m["parte"]=BKPART[m["n"]]
BKPN={"F":"Fundamentos · princípios da lesão","R":"Regional · da cabeça aos pés","P":"Performance & populações","M":"Medicina & prática do esporte"}

cardio_pages=sum(m["pages"] for m in cardio)
bk_pages=sum(m["pages"] for m in bk)

# ---- TEME (revisão condensada do curso Franz) ----
TEME=[
 (1,"Fundamentos clínicos e fisiológicos","Da homeostase à morte súbita","corr","1 correção"),
 (2,"Fisiologia do exercício & RED-S","Vias energéticas, lactato, suplementação","corr","2 correções"),
 (3,"Avaliação física e motora","Sistemas energéticos, FMS, potência","corr","2 correções"),
 (4,"Avaliação pré-participação e risco CV","Contraindicações, DEA, limiar anaeróbio","corr","1 correção"),
 (5,"Ergoespirometria e adaptações CV","QR, débito cardíaco, V̇O₂máx, limiares","fiel","aula fiel"),
 (6,"Doença arterial coronariana","Exercício × stent, limiar de isquemia","fiel","aula fiel"),
 (7,"Morte súbita em atletas","Síndromes arritmogênicas, diagnóstico diferencial","corr","1 ressalva"),
 (8,"Emergências e urgências no esporte","Parada, calor, rabdomiólise, hiponatremia","fiel","aula fiel"),
 (10,"Concussão no esporte","Amsterdam 2022/2023, SCAT6, retorno em 6 passos","fiel","aula fiel"),
]
TEME_EXTRA=[
 ("UPS","Under Performance Syndrome","Estresse × adaptação, RED-S, CK/lactato/VFC","fiel","aula fiel"),
 ("Aula11","Bioquímica aplicada e integração","CPK/troponina/ferritina no contexto","fiel","tópico novo"),
 ("CardioEsporte","Cardiologia do esporte (Dr. Nabil)","Coração de atleta, zona cinzenta, síncope","corr","1 nota"),
 ("Doping","Doping no esporte (Dr. Solera)","Código WADA, classes, TUE","fiel","tópico novo"),
 ("Ergogenicos","Ergogênicos e suplementação","Creatina, cafeína, hidratação, RED-S","corr","1 correção"),
 ("Semiologia","Semiologia ortopédica (Dr. Daniel)","Testes de tornozelo, joelho, ombro, coluna","fiel","tópico novo"),
 ("Analise","O que mais cai na prova (2022–2024)","Frequência dos temas e prioridades 2025","fiel","estratégico"),
 ("Questoes","Banco de questões (70 simuladas)","Gabarito comentado, por tema — autoteste","fiel","prática"),
]
teme_pages=sum(len(fitz.open("TEME-Revisao-Aula%02d.pdf"%n)) for n,_,_,_,_ in TEME)+sum(len(fitz.open("TEME-Revisao-%s.pdf"%fn)) for fn,_,_,_,_ in TEME_EXTRA)
def teme_cards():
    out='<div class="grid">\n'
    for n,t,s,cls,lbl in TEME:
        out+=('  <a class="mod" href="TEME-Revisao-Aula%02d.pdf" target="_blank" rel="noopener">\n    <div class="mnum">%02d</div>\n    <div class="mbody"><div class="mt">%s</div><div class="ms">%s</div>\n    <div class="mmeta">PDF ↓</div><span class="tag %s">%s</span></div></a>\n'%(n,n,esc(t),esc(s),cls,esc(lbl)))
    for fn,t2,s2,cls,lbl in TEME_EXTRA:
        out+=('  <a class="mod" href="TEME-Revisao-%s.pdf" target="_blank" rel="noopener">\n    <div class="mnum">★</div>\n    <div class="mbody"><div class="mt">%s</div><div class="ms">%s</div>\n    <div class="mmeta">PDF ↓</div><span class="tag %s">%s</span></div></a>\n'%(fn,esc(t2),esc(s2),cls,esc(lbl)))
    out+="</div>\n"
    return out

def cards(meta, partenome, kind):
    out=""
    for pk,pn in partenome.items():
        mods=[m for m in meta if m["parte"]==pk]
        if not mods: continue
        out+='<div class="pgrp">%s</div>\n<div class="grid">\n'%esc(pn)
        for m in mods:
            title=esc(m["title"].replace("\n"," "))
            href=esc(m["dc"]) if kind=="ilustrada" else esc(m["pdf"])
            meta_line="Ler ilustrada ↗" if kind=="ilustrada" else "PDF · %d pág ↓"%m["pages"]
            num=m.get("label") or ("%02d"%m["n"])
            out+=('  <a class="mod" href="%s" target="_blank" rel="noopener">\n    <div class="mnum">%s</div>\n    <div class="mbody"><div class="mt">%s</div><div class="ms">%s</div>\n    <div class="mmeta">%s</div></div></a>\n'%(href,num,title,esc(m["subtitle"]),meta_line))
        out+="</div>\n"
    return out

CSS="""
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&family=Playfair+Display:wght@400;500;600;700&display=swap');
:root{--paper:#fdfcf9;--cream:#f8f6f2;--card:#fff;--ink:#1a1a18;--body:#26251f;--soft:#57564e;--mono:#78776e;--hair:#e2ded4;--gold:#b58a12;--green:#5b7553;--red:#c75146;--blue:#2d4a6b;--serif:'Playfair Display',Georgia,serif;--sans:'Inter',sans-serif;--jb:'JetBrains Mono',monospace}
*{box-sizing:border-box}html,body{margin:0;background:var(--paper);color:var(--body);font-family:var(--sans)}
body{max-width:1020px;margin:0 auto;padding:42px 26px 90px}
.eyebrow{font-family:var(--jb);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--mono)}
.hr{height:2px;background:var(--ink);margin:16px 0 26px}
h1{font-family:var(--serif);font-weight:600;font-size:clamp(40px,7vw,70px);line-height:1;letter-spacing:-.02em;margin:0;color:var(--ink)}
.sub{font-family:var(--serif);font-style:italic;font-size:22px;color:var(--soft);margin:14px 0 0;line-height:1.25}
.lede{font-size:15px;line-height:1.62;color:var(--soft);margin:20px 0 0;max-width:49em}
.sec-h{font-family:var(--jb);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--mono);margin:46px 0 4px;padding-top:16px;border-top:2px solid var(--ink)}
.sec-lead{font-size:14px;color:var(--soft);margin:0 0 16px;line-height:1.55;max-width:46em}
.guia{background:var(--ink);color:var(--paper);padding:28px;margin-top:12px;display:flex;gap:26px;flex-wrap:wrap;align-items:center;justify-content:space-between}
.guia h2{font-family:var(--serif);font-weight:600;font-size:30px;margin:0 0 8px;color:#fff}
.guia p{font-size:14px;line-height:1.55;color:#d9d6cd;margin:0;max-width:34em}
.guia .modes{font-family:var(--jb);font-size:10.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--gold);margin-top:12px}
.btn{display:inline-flex;align-items:center;gap:10px;font-family:var(--sans);font-size:15px;font-weight:600;text-decoration:none;padding:16px 26px;background:var(--gold);color:#fff;border:1px solid var(--gold);transition:.15s;white-space:nowrap}
.btn:hover{background:#c99a1a;border-color:#c99a1a}
.startbar{margin:30px 0 0}
.bkbanner{margin:16px 0 0;padding:22px 24px;background:#f4efe6;border:1px solid var(--hair);border-left:3px solid var(--blue)}
.bkbanner .k{font-family:var(--jb);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--blue)}
.bkbanner h2{font-family:var(--serif);font-weight:600;font-size:27px;margin:6px 0 6px;color:var(--ink)}
.bkbanner p{font-size:13.5px;line-height:1.55;color:var(--soft);margin:0;max-width:52em}
.pgrp{font-family:var(--serif);font-size:15px;color:var(--gold);letter-spacing:.02em;margin:22px 0 10px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:11px}
.mod{display:flex;gap:13px;background:var(--card);border:1px solid var(--hair);padding:14px 16px;text-decoration:none;color:inherit;transition:.15s;align-items:flex-start}
.mod:hover{border-color:var(--gold);border-top:2.5px solid var(--gold)}
.mnum{font-family:var(--serif);font-size:28px;color:rgba(120,119,110,.3);line-height:.9;flex:none;width:38px}
.mt{font-family:var(--sans);font-weight:600;font-size:14px;color:var(--ink);line-height:1.22}
.ms{font-family:var(--serif);font-style:italic;font-size:12px;color:var(--soft);margin-top:3px;line-height:1.3}
.mmeta{font-family:var(--jb);font-size:9.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--gold);margin-top:8px}
.stats{display:flex;gap:26px;margin:30px 0 4px;flex-wrap:wrap}
.stat .n{font-family:var(--serif);font-size:30px;color:var(--ink);line-height:1}
.stat .l{font-family:var(--jb);font-size:9px;letter-spacing:.08em;text-transform:uppercase;color:var(--gold);margin-top:4px}
footer{margin-top:52px;padding-top:18px;border-top:2px solid var(--ink);font-family:var(--jb);font-size:9.5px;color:#a5a299;letter-spacing:.04em;line-height:1.8}
.topnav{display:flex;gap:0;border-bottom:2px solid var(--ink);margin:0 0 8px;position:sticky;top:0;background:var(--paper);z-index:20;padding-top:14px}
.topnav a{font-family:var(--jb);font-size:11px;letter-spacing:.1em;text-transform:uppercase;text-decoration:none;color:var(--mono);padding:12px 16px;border-bottom:2px solid transparent;margin-bottom:-2px}
.topnav a:hover{color:var(--ink)}
.tag{display:inline-block;font-family:var(--jb);font-size:8.5px;letter-spacing:.06em;text-transform:uppercase;padding:2px 6px;margin-top:6px}
.tag.corr{color:var(--red);background:#f8f1f0;border:1px solid #ecdcd9}
.tag.fiel{color:var(--green);background:#f1f5ee;border:1px solid #dbe3d4}
.temebanner{margin:16px 0 0;padding:22px 24px;background:#fff8ec;border:1px solid #e8c468;border-left:3px solid var(--gold)}
.temebanner .k{font-family:var(--jb);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:#8f6d0e}
.temebanner h2{font-family:var(--serif);font-weight:600;font-size:27px;margin:6px 0 6px;color:var(--ink)}
.temebanner p{font-size:13.5px;line-height:1.55;color:var(--soft);margin:0 0 12px;max-width:52em}
"""

body="""
  <nav class="topnav">
    <a href="Medicina-do-Esporte-Aprender.html">Cardiopulmonar</a>
    <a href="Ortopedia-Aprender.html">Ortopedia · Brukner &amp; Khan</a>
    <a href="TEME-Aprender.html">Preparatório TEME 2026</a>
    <a href="TEME-Simulado.html">Simulado</a>
  </nav>
  <div class="eyebrow">Medicina do Esporte · Central de Estudo · Prova de título de especialista</div>
  <div class="hr"></div>
  <h1>Medicina<br>do Esporte</h1>
  <p class="sub">Curso ilustrado em 17 módulos + resumo de ortopedia (Brukner &amp; Khan) em 18 capítulos</p>
  <p class="lede">Material de estudo e revisão em duas frentes: o <strong style="color:var(--body)">curso cardiopulmonar/fisiológico</strong> (17 módulos + guia interativo) e o <strong style="color:var(--body)">resumo do Brukner &amp; Khan, Clinical Sports Medicine</strong> — a referência de ortopedia do edital, em 18 capítulos. Construído a partir de McArdle, Wasserman/Whipp, Ellestad e Brukner &amp; Khan.</p>
  <div class="stats">
    <div class="stat"><div class="n">35</div><div class="l">Capítulos-resumo</div></div>
    <div class="stat"><div class="n">%d</div><div class="l">Páginas</div></div>
    <div class="stat"><div class="n">2</div><div class="l">Guias interativos</div></div>
  </div>
  <div class="startbar"><a class="btn" href="Medicina-do-Esporte-Aprender.html">→ Comece por aqui — Guia de aprendizado</a></div>

  <div class="sec-h">01 · Guia interativo</div>
  <p class="sec-lead">Aprenda módulo por módulo, com o conteúdo lido dentro do app, progresso salvo e checkpoint por módulo. Traz também flashcards, quiz e ferramentas clínicas. A aba <strong style="color:var(--body)">Ortopedia</strong> reúne os capítulos do Brukner &amp; Khan.</p>
  <div class="guia">
    <div>
      <h2>Aprenda módulo por módulo</h2>
      <p>Leia as lições ilustradas dentro do app, com progresso salvo e checkpoint (acerte ≥70%% para dominar). Duas frentes: Cardiopulmonar e Ortopedia (Brukner &amp; Khan).</p>
      <div class="modes">Trilha · Flashcards · Quiz · Ferramentas</div>
    </div>
    <div><a class="btn" href="Medicina-do-Esporte-Aprender.html">Abrir guia →</a></div>
  </div>

  <div class="sec-h">02 · Curso cardiopulmonar · apostilas ilustradas</div>
  <p class="sec-lead">Os 17 módulos para ler na tela ou imprimir — figuras SVG, cartões "Ponto de prova" e "Como interpretar", tabelas e fórmulas.</p>
  %s
  <div class="sec-h">03 · Curso cardiopulmonar · baixar em PDF</div>
  <p class="sec-lead">Versões prontas para impressão, Letter retrato — %d páginas.</p>
  %s

  <div class="bkbanner">
    <div class="k">Nova aba · complementar</div>
    <h2>Ortopedia no Esporte · Brukner &amp; Khan</h2>
    <p>Resumo em nível intermediário do <em>Clinical Sports Medicine</em> (3ª ed.), a referência de ortopedia do edital — 18 capítulos, da fisiologia da lesão às regiões da cabeça aos pés, fiéis ao texto do livro e com a lógica clínica "comum / menos comum / não pode passar".</p>
  </div>
  <div class="sec-h">04 · Ortopedia (Brukner &amp; Khan) · apostilas ilustradas</div>
  <p class="sec-lead">Os 18 capítulos-resumo para ler ou imprimir.</p>
  %s
  <div class="sec-h">05 · Ortopedia (Brukner &amp; Khan) · baixar em PDF</div>
  <p class="sec-lead">Letter retrato — %d páginas.</p>
  %s

  <div class="temebanner">
    <div class="k">Nova frente · revisão de véspera</div>
    <h2>Preparatório TEME 2026 · curso Franz condensado</h2>
    <p>As 9 aulas do curso preparatório do Prof. Franz (SBME), condensadas em revisões densas de 2–3 páginas — tabelas, mantras e "números que caem". Cada número foi verificado contra as nossas fontes; onde o Franz diverge, a correção está marcada. Use como camada de revisão rápida sobre o curso completo.</p>
    <a class="btn" href="TEME-Aprender.html">Abrir preparatório TEME →</a>
  </div>
  <div class="sec-h">06 · Preparatório TEME · revisões em PDF</div>
  <p class="sec-lead">As 9 aulas condensadas — %d páginas. Etiqueta vermelha = há correção/ressalva ao material do Franz; verde = aula fiel.</p>
  %s

  <footer>
    Medicina do Esporte · Central de Estudo · 17 módulos + 18 capítulos de ortopedia · %d páginas · Letter retrato<br>
    Ferramenta de estudo — não substitui diretrizes, protocolos institucionais nem julgamento clínico. Resumo de Brukner &amp; Khan para fins de estudo.<br>
    Sistema de design Paulo Guimarães · Playfair Display · Inter · JetBrains Mono
  </footer>
"""%(cardio_pages+bk_pages, cards(cardio,CPN,"ilustrada"), cardio_pages, cards(cardio,CPN,"pdf"),
     cards(bk,BKPN,"ilustrada"), bk_pages, cards(bk,BKPN,"pdf"), teme_pages, teme_cards(), cardio_pages+bk_pages)

doc="<!DOCTYPE html>\n<html lang=\"pt-BR\"><head>\n<meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n<title>Medicina do Esporte · Central de Estudo</title>\n<style>%s</style></head><body>%s</body></html>"%(CSS,body)
open("index.html","w",encoding="utf-8").write(doc)
print("index.html: cardio=%d mods (%d pg) + brukner=%d caps (%d pg) | total %d pg"%(len(cardio),cardio_pages,len(bk),bk_pages,cardio_pages+bk_pages))
