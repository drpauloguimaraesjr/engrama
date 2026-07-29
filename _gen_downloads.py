# -*- coding: utf-8 -*-
import glob, re, io
def titf(slug): return slug.replace("-", " ").strip().capitalize()
temelabels = {"Aula01":"Aula 01 · Introdução/Fisiologia","Aula02":"Aula 02 · Fisiologia & RED-S","Aula03":"Aula 03 · Avaliação física/motora","Aula04":"Aula 04 · Avaliação pré-participação","Aula05":"Aula 05 · Ergoespirometria","Aula06":"Aula 06 · DAC","Aula07":"Aula 07 · Morte súbita","Aula08":"Aula 08 · Emergências médicas","Aula10":"Aula 10 · Concussão","Aula11":"Aula 11 · Bioquímica e integração","CardioEsporte":"Cardio Esporte (Dr Nabil)","Doping":"Doping (Dr Solera)","Ergogenicos":"Ergogênicos e suplementação","Semiologia":"Semiologia ortopédica (Dr Daniel)","Analise":"O que mais cai (2022–2024)","Questoes":"Banco de questões comentadas","UPS":"Emergências pré-hospitalares (UPS)","Perolas":"Pérolas das Provas (comentários 2022–2024)","PontosDeOuro":"Pontos de Ouro (o que saber de cor)","MorteSubitaBR":"Morte Súbita — COPAMEDE/SBMEE","Screening":"Rastreamento & Emergência (Baggish 2025)","ECGAnormal":"ECG anormal no atleta (EAPC/ESC 2025)","OrtopediaEssencial":"Ortopedia Essencial (resumo do resumo)"}
items = []
for p in sorted(glob.glob("*.pdf")):
    b = p[:-4]
    m = re.match(r'^Modulo-(\d+)-(.+)$', b)
    if m: items.append({"f":p,"g":"Cardiopulmonar · 17 módulos","n":int(m.group(1)),"lab":"Módulo %s · %s"%(m.group(1),titf(m.group(2)))}); continue
    m = re.match(r'^BK-(\d+)-(.+)$', b)
    if m: items.append({"f":p,"g":"Ortopedia · Brukner & Khan","n":int(m.group(1)),"lab":"Cap. %s · %s"%(m.group(1),titf(m.group(2)))}); continue
    m = re.match(r'^TEME-Revisao-(.+)$', b)
    if m: items.append({"f":p,"g":"Preparatório TEME 2026","n":999,"lab":temelabels.get(m.group(1),titf(m.group(1)))}); continue
    items.append({"f":p,"g":"Extras","n":0,"lab":titf(b)})
order = ["Cardiopulmonar · 17 módulos","Ortopedia · Brukner & Khan","Preparatório TEME 2026","Extras"]
items.sort(key=lambda x:(order.index(x["g"]),x["n"],x["f"]))
groups_html = ""; gid = 0
for g in order:
    gi = [it for it in items if it["g"]==g]
    if not gi: continue
    rows = "".join('<label class="row"><input type="checkbox" class="cb" data-f="%s" data-g="%d"><span class="lab">%s</span><span class="fn">%s</span></label>'%(it["f"].replace('"','&quot;'),gid,it["lab"],it["f"]) for it in gi)
    groups_html += '<section class="grp"><div class="ghead"><label class="gsel"><input type="checkbox" class="gall" data-g="%d">%s</label><span class="gc">%d</span></div>%s</section>'%(gid,g,len(gi),rows)
    gid += 1

TPL = io.open("_downloads_template.html", encoding="utf-8").read()
io.open("Baixar-PDFs.html","w",encoding="utf-8").write(TPL.replace("__GROUPS__", groups_html))
print("Baixar-PDFs.html regenerado — PDFs:", len(items))
