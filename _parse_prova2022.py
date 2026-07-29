# -*- coding: utf-8 -*-
import io, re, json

raw = io.open("_prova2022_raw.txt", encoding="utf-8").read()
raw = raw.replace("Questão número dois", "Questão número 2")

# gabaritos que o Franz NÃO explicitou (cortou/seguiu adiante) — inferidos, marcar p/ conferência
INFER = {78:'E', 94:'E'}

# gabaritos curados (lidos da transcrição do Franz). 78 e 94 = Franz não explicitou (cortou/seguiu adiante)
GAB = {1:'B',2:'B',3:'C',4:'D',5:'C',6:'E',7:'D',8:'B',9:'B',10:'A',
11:'B',12:'E',13:'B',14:'D',15:'A',16:'D',17:'C',18:'E',19:'E',20:'C',
21:'D',22:'D',23:'B',24:'E',25:'B',26:'C',27:'A',28:'E',29:'C',30:'E',
31:'E',32:'B',33:'D',34:'B',35:'E',36:'B',37:'E',38:'D',39:'A',40:'D',
41:'E',42:'B',43:'D',44:'C',45:'C',46:'E',47:'E',48:'D',49:'D',50:'A',
51:'B',52:'D',53:'C',54:'A',55:'B',56:'A',57:'A',58:'B',59:'D',60:'A',
61:'B',62:'C',63:'C',64:'D',65:'E',66:'B',67:'A',68:'D',69:'C',70:'C',
71:'A',72:'C',73:'C',74:'B',75:'E',76:'A',77:'D',78:None,79:'E',80:'C',
81:'D',82:'E',83:'E',84:'D',85:'E',86:'B',87:'A',88:'D',89:'B',90:'A',
91:'C',92:'E',93:'B',94:None,95:'D',96:'B',97:'D',98:'E',99:'A',100:'B'}

AREA = {}
def setar(area, nums):
    for n in nums: AREA[n]=area
setar("Doping & WADA",[1,2,3,4,5,6,50,52,53,54])
setar("Ergometria & teste de esforço",[7,8,9,10,59,60,62])
setar("Ergoespirometria & limiares",[31,32,33,34,35,36,48,86,87,98])
setar("Morte súbita & ECG do atleta",[11,13,51,55,56,58])
setar("Reabilitação cardíaca",[14,15,16,17,18,19,20,64,65,66])
setar("Fisiologia do exercício",[12,30,37,61,82,84,85,93,94,95,99,100])
setar("Nutrição esportiva",[21,29,88,89,90,96])
setar("Populações especiais & clínica",[23,25,26,27,28,57,63,83,91,92,97])
setar("Emergências & trauma",[22,24,44,45,46,49,67,68,69,70,72])
setar("Ortopedia esportiva",[38,39,40,41,42,43,47,71,73,74,75,76,77,78,79,80,81])

# split em blocos por "Questão número N"
parts = re.split(r'Quest[aã]o n[uú]mero\s+(\d+)\s*[.\-]?', raw)
# parts[0] = intro; depois pares (num, texto)
blocos = {}
i = 1
while i < len(parts)-1:
    try: n = int(parts[i])
    except: i += 2; continue
    seg = parts[i+1]
    if n in blocos:
        # Franz repete "Questão número N" no fim do bloco → reanexar segmento
        blocos[n] += " Questão número %d. %s" % (n, seg)
    else:
        blocos[n] = seg
    i += 2
blocos = {k: v.strip() for k, v in blocos.items()}

from _split import split_block

questoes = []
for n in range(1,101):
    if n not in blocos:
        questoes.append({"n":n,"area":AREA.get(n,"?"),"gab":GAB.get(n),"stem":"[bloco não encontrado]","opts":{},"com":""})
        continue
    stem, opts, com = split_block(blocos[n])
    gab = GAB.get(n) or INFER.get(n)
    questoes.append({"n":n,"area":AREA.get(n,"?"),"gab":gab,"inferido":n in INFER,
                     "stem":re.sub(r'\s+',' ',stem).strip(),"opts":opts,"com":com})

io.open("_prova2022.json","w",encoding="utf-8").write(json.dumps(questoes,ensure_ascii=False,indent=1))

# relatório
print("questões parseadas:", len(questoes))
faltando_gab = [q["n"] for q in questoes if not q["gab"]]
print("sem gabarito (Franz não explicitou):", faltando_gab)
poucas_opts = [q["n"] for q in questoes if len(q["opts"])<4]
print("com <4 opções extraídas:", poucas_opts)
sem_com = [q["n"] for q in questoes if len(q["com"])<30]
print("comentário curto/ausente:", sem_com)
# distribuição por área
from collections import Counter
print("\n=== distribuição por área ===")
for area,c in Counter(q["area"] for q in questoes).most_common():
    print("  %2d  %s" % (c,area))
