# -*- coding: utf-8 -*-
import json, io
A_ERGO = "Ergoespirometria & limiares"; A_FIS = "Fisiologia do exercício"; A_ERG = "Ergometria & teste de esforço"
Q = []
def add(area, gab, stem, opts, com):
    Q.append({"n": len(Q)+1, "area": area, "gab": gab, "inferido": False, "stem": stem, "opts": opts, "com": com})

add(A_ERGO, "B",
"Durante um teste incremental máximo, o que se espera do comportamento da relação VD/VT (fração de espaço morto) no pico do esforço, em relação ao repouso?",
{"A": "Aumenta progressivamente, por piora da troca gasosa", "B": "Diminui, porque o volume corrente sobe e melhora a eficiência da ventilação", "C": "Permanece constante durante todo o esforço", "D": "Aumenta só acima do 2º limiar ventilatório", "E": "Cai a zero no pico do exercício"},
"Gabarito B. VD/VT = espaço morto / volume corrente. No exercício o VT sobe muito (o espaço morto anatômico é fixo, pesa proporcionalmente menos) e melhora a perfusão dos ápices, então VD/VT CAI de ~0,25-0,35 para ~0,15-0,20. Não cair/subir sugere doença vascular pulmonar (HP/TEP) ou DPOC.")

add(A_ERGO, "C",
"Um atleta atinge, no pico de um TECP, um R (RER = VCO2/VO2) de 1,14. Isso indica principalmente:",
{"A": "Predomínio de oxidação de gordura", "B": "Esforço submáximo", "C": "Esforço de intensidade máxima, com grande produção de CO2 pelo tamponamento do lactato", "D": "Erro de calibração do analisador", "E": "Hiperventilação psicogênica isolada"},
"Gabarito C. R>1,10-1,15 é critério de esforço máximo: o bicarbonato tampona o lactato gerando CO2 'extra' (não-metabólico), e a VCO2 dispara. Gordura daria R BAIXO (~0,70) - o oposto.")

add(A_ERGO, "A",
"No método V-slope (VCO2 no eixo Y contra VO2 no eixo X), o primeiro limiar (LV1) é identificado como:",
{"A": "O ponto de quebra em que a inclinação passa de ~1 (S1) para >1 (S2)", "B": "O ponto em que a inclinação cai abaixo de 1", "C": "O momento em que o R iguala 0,85", "D": "O pico do VO2", "E": "A carga em que a FC atinge 85% da máxima prevista"},
"Gabarito A. Abaixo do LV1, VCO2 acompanha VO2 (inclinação S1 aprox. 1). A partir do LV1 o tamponamento do lactato adiciona CO2 e a inclinação sobe (S2>1). A quebra S1->S2 é o LV1. O diagnóstico é a QUEBRA, não o valor absoluto.")

add(A_ERGO, "D",
"Qual conjunto identifica corretamente o PRIMEIRO limiar ventilatório (LV1) num TECP?",
{"A": "Aumento do VE/VCO2 com queda da PetCO2", "B": "Queda simultânea de VE/VO2 e VE/VCO2", "C": "Aumento isolado do R acima de 1,0", "D": "Aumento do VE/VO2 e da PetO2, SEM aumento concomitante do VE/VCO2", "E": "Platô do VO2 apesar do incremento de carga"},
"Gabarito D. LV1 = 1º limiar: sobe o equivalente ventilatório de O2 (VE/VO2) e a PetO2, mas ainda SEM subir o VE/VCO2. Já o LV2 (ponto de compensação respiratória) = sobe VE/VCO2 e CAI a PetCO2.")

add(A_ERGO, "E",
"O ponto de compensação respiratória (2º limiar, LV2) é marcado por:",
{"A": "Aumento da PetCO2", "B": "Queda do VE/VCO2", "C": "Estabilização do VO2", "D": "R igual a 0,80", "E": "Aumento do VE/VCO2 com queda progressiva da PetCO2"},
"Gabarito E. No LV2 o bicarbonato não tampona mais o lactato, surge acidose metabólica e hiperventilação compensatória: o VE/VCO2 sobe e a PetCO2 CAI (perde-se o isocapnismo).")

add(A_ERGO, "C",
"O 'pulso de oxigênio' (VO2/FC) é usado no TECP como marcador não invasivo de qual variável?",
{"A": "Extração periférica de O2 isolada", "B": "Ventilação-minuto", "C": "Volume sistólico (função sistólica do ventrículo esquerdo)", "D": "Resistência vascular periférica", "E": "Débito cardíaco máximo absoluto"},
"Gabarito C. Rearranjando Fick (VO2 = FC x VS x dif.a-vO2): VO2/FC = VS x extração. Como a extração se aproxima do máximo, o pulso de O2 funciona como PROXY do volume sistólico. Queda/platô precoce sugere limitação cardíaca (ex.: isquemia).")

add(A_ERGO, "B",
"Qual é o critério mais robusto para caracterizar que o VO2max VERDADEIRO foi atingido num teste incremental?",
{"A": "Atingir >=95% da FC máxima prevista para a idade", "B": "Platô do VO2 apesar do aumento da carga", "C": "R acima de 0,9", "D": "Lactato acima de 4 mmol/L", "E": "Percepção de esforço 17 na escala de Borg"},
"Gabarito B. O critério primário é o PLATÔ do VO2 (não sobe mesmo aumentando a carga). A FC prevista NÃO é critério (erro de 10-12 bpm). Sem platô, o maior valor é VO2 de PICO, não máximo.")

add(A_ERG, "C",
"A relação DeltaVO2/Deltacarga (~10 mL/min por watt), que avalia o acoplamento entre trabalho externo e metabolismo, é obtida tipicamente em qual ergômetro - e por quê?",
{"A": "Esteira, porque mede a potência diretamente", "B": "Qualquer ergômetro, pois a potência é sempre medida", "C": "Cicloergômetro, porque a carga é imposta e medida diretamente em watts", "D": "Esteira, porque independe do peso corporal", "E": "Teste de Wingate, por ser de 30 s"},
"Gabarito C. Só o cicloergômetro impõe/mede a POTÊNCIA (watts) diretamente (freio x cadência), independente do peso. Por isso a relação 'mL/min por watt' e a rampa 'W/min' são da bike. Na esteira a carga é velocidade+inclinação, e a potência dependeria do peso e da economia de corrida.")

add(A_FIS, "D",
"Num corredor com LV1 a 10 km/h e LV2 a 13 km/h, em qual velocidade de treino contínuo se espera que o lactato aumente de forma CONTÍNUA, sem estabilização, com queda significativa de pH?",
{"A": "8 km/h", "B": "10 km/h", "C": "11,5 km/h", "D": "14,5 km/h", "E": "Em nenhuma delas há queda de pH"},
"Gabarito D. Acima do LV2 (>13 km/h) a produção de lactato/H+ supera o tamponamento pelo bicarbonato: o lactato sobe sem steady-state e o pH cai (acidose descompensada). Entre LV1 e LV2 (11,5) há tamponamento isocápnico (pH mantido); no LV1 (10) o lactato ainda estabiliza.")

add(A_FIS, "B",
"Sobre a zona de intensidade entre o LV1 e o LV2 ('tamponamento isocápnico'), é correto afirmar:",
{"A": "O pH cai acentuadamente desde o início da zona", "B": "O H+ do lactato é tamponado pelo bicarbonato, gerando CO2 que é eliminado pela ventilação, mantendo a PetCO2 e o pH relativamente estáveis", "C": "O lactato permanece igual ao repouso", "D": "A PetCO2 cai desde o LV1", "E": "É a zona de máxima oxidação de gordura em termos absolutos"},
"Gabarito B. Entre LV1 e LV2, cada H+ é neutralizado: H+ + HCO3- -> H2O + CO2, e esse CO2 'extra' é eliminado pela ventilação, mantendo a PetCO2 estável (isocápnico) e o pH preservado. A queda franca de pH só vem acima do LV2.")

add(A_ERGO, "A",
"A Ventilação Voluntária Máxima (VVM), usada para calcular a reserva ventilatória (BR), quando não é medida diretamente, é estimada por:",
{"A": "VEF1 x 40", "B": "CVF x 10", "C": "VO2max / 200", "D": "FC máxima x volume corrente", "E": "VE pico x 2"},
"Gabarito A. VVM aprox. VEF1 x 40 (o VEF1 vem da espirometria de repouso do próprio exame). BR = (VVM - VE pico)/VVM; normal 20-40% sobrando. BR baixa (<15%) = limitação ventilatória.")

add(A_FIS, "C",
"Em relação à taxa de oxidação de gordura (Fatmax) durante um teste incremental, é correto afirmar:",
{"A": "É máxima no pico do esforço", "B": "Ocorre acima do LV2", "C": "Atinge seu pico numa intensidade em torno/logo abaixo do LV1 e depois cai", "D": "É maior quanto maior o R", "E": "Independe da intensidade do exercício"},
"Gabarito C. A oxidação absoluta de gordura sobe com a intensidade até um pico (Fatmax) perto/abaixo do LV1 e então CAI: acima do LV1 a gordura é barrada na mitocôndria (malonil-CoA inibe a CPT-1) e o lactato inibe a lipólise. Base do treino em Zona 2.")

add(A_ERG, "A",
"Comparando um TECP em esteira e em cicloergômetro no MESMO indivíduo, espera-se que o VO2max seja:",
{"A": "Cerca de 5-10% MAIOR na esteira, por recrutar mais massa muscular", "B": "Cerca de 20% menor na esteira", "C": "Idêntico nos dois", "D": "Sempre maior na bicicleta", "E": "Impossível de comparar"},
"Gabarito A. A esteira (corrida) recruta mais massa muscular, então o VO2max sai ~5-10% maior. A bike dá quantificação precisa de potência (watts) e mais segurança, mas VO2max um pouco menor.")

add(A_FIS, "D",
"Um quociente respiratório (QR) celular de 0,70 indica oxidação predominante de qual substrato, e por quê?",
{"A": "Carboidrato, porque produz muito CO2", "B": "Proteína, pelo nitrogênio", "C": "Lactato, por tamponamento", "D": "Gordura, porque a molécula é muito reduzida e consome muito O2 para pouco CO2 produzido", "E": "Corpos cetônicos exclusivamente"},
"Gabarito D. Palmitato: C16H32O2 + 23 O2 -> 16 CO2, QR = 16/23 = 0,70. A gordura é muito reduzida (cadeia C-H), exige muito O2 e devolve pouco CO2. Carboidrato = QR 1,0 (já 'meio oxidado').")

json.dump(Q, io.open("_prova_virtual.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print("questões virtuais:", len(Q))
print("áreas:", dict(Counter(q["area"] for q in Q)))
print("gabaritos:", dict(Counter(q["gab"] for q in Q)))
