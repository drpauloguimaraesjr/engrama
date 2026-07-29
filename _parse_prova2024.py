# -*- coding: utf-8 -*-
import io, re, json

raw = io.open("_prova2024_raw.txt", encoding="utf-8").read()

GAB = {1:'C',2:'A',3:'C',4:'C',5:'E',6:'E',7:'C',8:'B',9:'B',10:'C',
11:'C',12:'C',13:'C',14:'B',15:'C',16:'B',17:'C',18:'A',19:'D',20:'B',
21:'D',22:'A',23:'C',24:'B',25:'C',26:'C',27:'B',28:'D',29:'B',30:'E',
31:'C',32:'E',33:'D',34:'C',35:'B',36:'A',37:'C',38:'C',39:'C',40:'A',
41:'B',42:'B',43:'A',44:'B',45:'B',46:'C',47:'D',48:'A',49:'D',50:'C',
51:'B',52:'C',53:'E',54:'A',55:'C',56:'E',57:'B',58:'D',59:'C',60:'E',
61:'A',62:'C',63:'A',64:'D',65:'E',66:'D',67:'B',68:'D',69:'A',70:'C',
71:'A',72:'D',73:'D',74:'A',75:'A',76:'B',77:'C',78:'E',79:'C',80:'D',
81:'B',82:'C',83:'E',84:'E',85:'C',86:'B',87:'E',88:'B',89:'D',90:'B',
91:'C'}
INFER = {91:'C'}  # Franz não concluiu o gabarito (transcrição truncada); C = boliche (Bethesda 1A p/ CMH)

AREA = {}
def setar(area, nums):
    for n in nums: AREA[n]=area
setar("Doping & WADA",[53,58,76,77,78,79,80,81,82,83,84])
setar("Ergometria & teste de esforço",[86,87,88])
setar("Ergoespirometria & limiares",[37,38,39,40,52,55,56,59])
setar("Morte súbita & ECG do atleta",[85,89,90,91])
setar("Fisiologia do exercício",[1,2,3,12,13,15,18,19,20,21,22,23,24,34,35,36,42,57,60])
setar("Nutrição esportiva",[16,17,25,26,32,33,41])
setar("Populações especiais & clínica",[4,5,7,8,9,27,28,43,51,54])
setar("Emergências & trauma",[10,11,14,29,30,31,44,45,46,47,48,49,50,65,72])
setar("Ortopedia esportiva",[6,61,62,63,64,66,67,68,69,70,71,73,74,75])

parts = re.split(r'Quest[aã]o n[uú]mero\s+(\d+)\s*[.\-]?', raw)
blocos = {}
i = 1
while i < len(parts)-1:
    try: n = int(parts[i])
    except: i += 2; continue
    seg = parts[i+1]
    if n in blocos:
        blocos[n] += " Questão número %d. %s" % (n, seg)
    else:
        blocos[n] = seg
    i += 2
blocos = {k: v.strip() for k, v in blocos.items()}

from _split import split_block

questoes = []
NMAX = max(blocos) if blocos else 0
for n in range(1, NMAX+1):
    if n not in blocos:
        questoes.append({"n":n,"area":AREA.get(n,"?"),"gab":GAB.get(n) or INFER.get(n),
                         "inferido":n in INFER,"stem":"[bloco não encontrado]","opts":{},"com":""})
        continue
    stem, opts, com = split_block(blocos[n])
    questoes.append({"n":n,"area":AREA.get(n,"?"),"gab":GAB.get(n) or INFER.get(n),
                     "inferido":n in INFER,"stem":re.sub(r'\s+',' ',stem).strip(),"opts":opts,"com":com})

io.open("_prova2024.json","w",encoding="utf-8").write(json.dumps(questoes,ensure_ascii=False,indent=1))

print("questões parseadas:", len(questoes))
print("sem gabarito:", [q["n"] for q in questoes if not q["gab"]])
print("inferidos:", [q["n"] for q in questoes if q["inferido"]])
print("com <4 opções:", [q["n"] for q in questoes if len(q["opts"])<4])
print("comentário curto:", [q["n"] for q in questoes if len(q["com"])<40])
from collections import Counter
print("\n=== distribuição por área ===")
for area,c in Counter(q["area"] for q in questoes).most_common():
    print("  %2d  %s" % (c,area))
