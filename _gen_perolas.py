# -*- coding: utf-8 -*-
import json, re, html as H, io, os

PROVAS={y:json.load(io.open("_prova%s.json"%y,encoding="utf-8")) for y in ("2022","2023","2024")}

AREA2REV={
 "Fisiologia do exercício":"Aula02","Ergoespirometria & limiares":"Aula05",
 "Ergometria & teste de esforço":"Aula06","Morte súbita & ECG do atleta":"Aula07",
 "Reabilitação cardíaca":"CardioEsporte","Doping & WADA":"Doping",
 "Ortopedia esportiva":"Semiologia","Nutrição esportiva":"Ergogenicos",
 "Emergências & trauma":"Aula08","Populações especiais & clínica":"Aula03"}
# ordem temática para o documento-índice
ORDER=["Fisiologia do exercício","Ergoespirometria & limiares","Ergometria & teste de esforço",
 "Morte súbita & ECG do atleta","Reabilitação cardíaca","Populações especiais & clínica",
 "Ortopedia esportiva","Emergências & trauma","Nutrição esportiva","Doping & WADA"]

def esc(s): return H.escape(s or "")

# coleta: area -> lista de (ano, q)
byarea={}
for y,arr in PROVAS.items():
    for q in arr:
        byarea.setdefault(q["area"],[]).append((y,q))
for a in byarea: byarea[a].sort(key=lambda t:(t[0],t[1]["n"]))

def card(y,q):
    gab=q.get("gab","")
    opt=(q.get("opts",{}) or {}).get(gab,"")
    h=('<div class="card card--prova" style="margin:0 0 12px">'
       '<div class="k">'+y+' · Q'+str(q["n"])+' · gabarito '+gab+'</div>'
       '<p style="margin:0 0 6px;font-size:13.5px;line-height:1.5;color:#2e2e2b">'
       '<strong style="color:#1a1a18">Pergunta.</strong> '+esc(q["stem"])+'</p>')
    if opt and opt not in ("—",""):
        h+=('<p style="margin:0 0 6px;font-size:13px;line-height:1.5;color:#3a6b52">'
            '<strong>Resposta ('+gab+').</strong> '+esc(opt)+'</p>')
    if (q.get("com") or "").strip():
        h+=('<p style="margin:0;font-size:13px;line-height:1.55;color:#57564e">'
            '<strong style="color:#1a1a18">Comentário do Franz.</strong> '+esc(q["com"])+'</p>')
    return h+'</div>'

def section_for_area(a, num=None):
    items=byarea.get(a,[])
    head_num = num if num else "★"
    h='<!-- PEROLAS-PROVA --><section class="section" data-perolas="1">'
    h+='<div class="sec-head"><div class="sec-num">'+str(head_num)+'</div><div class="sec-titles">'
    h+='<div class="sec-eyebrow">Comentários das provas 2022–2024</div>'
    h+='<h2 class="sec-title">Pérolas de prova · '+esc(a)+'</h2></div></div>'
    h+='<p class="note">Cada questão deste tema (provas 2022–2024) com a <strong>pergunta</strong>, a <strong>resposta correta</strong> e o <strong>comentário do Prof. Franz</strong> — '+str(len(items))+' questões, para você entender o contexto, não só o gabarito.</p>'
    h+="".join(card(y,q) for y,q in items)
    h+='</section>'
    return h

# ---------- 1) injeta em cada resumo ----------
rev2area={v:k for k,v in AREA2REV.items()}
inj_log=[]
for rev,a in [(AREA2REV[a],a) for a in AREA2REV]:
    path="TEME-Revisao-%s.clareza.html"%rev
    if not os.path.exists(path): inj_log.append((rev,"NAO EXISTE")); continue
    src=io.open(path,encoding="utf-8").read()
    # remove seção antiga marcada
    src=re.sub(r'<!-- PEROLAS-PROVA -->.*?</section>','',src,flags=re.S)
    sec=section_for_area(a)
    if '<div class="refs">' in src:
        src=src.replace('<div class="refs">', sec+'\n\n  <div class="refs">',1)
    else:
        # insere antes do último </div> antes dos scripts
        idx=src.rfind('</div>\n  <script')
        if idx<0: idx=src.rfind('</div>')
        src=src[:idx]+sec+'\n'+src[idx:]
    io.open(path,"w",encoding="utf-8").write(src)
    inj_log.append((rev,str(len(byarea.get(a,[])))+" comentários"))

# ---------- 2) documento-índice ----------
total=sum(len(v) for v in byarea.values())
secs=""
for i,a in enumerate(ORDER,1):
    secs+=section_for_area(a,"%02d"%i).replace(' data-perolas="1"','')  # sem marcador no doc próprio
doc='''<!DOCTYPE html>
<html lang="pt-BR"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>TEME · Pérolas das Provas 2022–2024 · comentários do Prof. Franz</title>
<link rel="stylesheet" href="clareza.css">
</head>
<body>
<div class="doc">
  <div class="eyebrow">Revisão TEME · Curso Franz (SBME) · Comentários de prova</div>
  <div class="cover-rule"></div>
  <h1 class="cover-title">Pérolas das Provas</h1>
  <div class="cover-sub">Todos os comentários do Prof. Franz nas provas de título 2022, 2023 e 2024 — reunidos por tema (quase na íntegra)</div>
  <p class="lede">Este documento recolhe os <strong>comentários questão a questão</strong> das três últimas provas ('''+str(total)+''' questões) e os organiza por tema. É o material de leitura corrida do raciocínio do professor — cada pérola marcada com a prova, o número da questão e o gabarito. Os mesmos comentários também aparecem distribuídos dentro de cada revisão temática correspondente.</p>
  <div class="chips">
    <span class="chip chip--ok">'''+str(total)+''' comentários · 3 provas</span>
    <span class="chip chip--muted">Organizado por tema · citando prova/questão</span>
  </div>
'''+secs+'''
  <div class="refs">
    <div class="eyebrow" style="margin-bottom:8px">Referências</div>
    <ol>
      <li>Provas de título SBME 2022, 2023 e 2024 — comentários em vídeo-apostila do Prof. Dr. Franz Burini.</li>
      <li>Transcrições próprias (limpas de ruído de ASR), preservando o comentário por questão.</li>
    </ol>
    <div class="foot">Revisão TEME · Pérolas das Provas 2022–2024 · Design Clareza · Satoshi · DM Sans · IBM Plex Mono</div>
  </div>
</div>
  <script src="/theme.js" defer></script>
<script src="/logout.js" defer></script>
<script src="/guestui.js" defer></script>
<script src="/palsync.js" defer></script>
<script src="/pomodoro.js" defer></script>
<script src="/annotations.js" defer></script>
  <script src="/palacio.js" defer></script>
</body></html>'''
io.open("TEME-Revisao-Perolas.clareza.html","w",encoding="utf-8").write(doc)

print("=== injeções nos resumos ===")
for r,m in inj_log: print("  %-14s %s"%(r,m))
print("total comentários:",total)
print("doc-índice: TEME-Revisao-Perolas.clareza.html (%d bytes)"%len(doc))
