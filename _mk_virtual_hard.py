# -*- coding: utf-8 -*-
import json, io
ERGO="Ergoespirometria & limiares"; FIS="Fisiologia do exercício"; ERG="Ergometria & teste de esforço"; REAB="Reabilitação cardíaca"; MS="Morte súbita & ECG do atleta"
Q=[]
def add(area,gab,stem,opts,com): Q.append({"n":len(Q)+1,"area":area,"gab":gab,"inferido":False,"stem":stem,"opts":opts,"com":com})

add(ERGO,"D",
"Num TECP máximo, um atleta apresenta V̇O₂ de pico de 3,0 L/min e diferença arteriovenosa de O₂ estimada em 15 mL/dL no pico. Assumindo a equação de Fick, qual o débito cardíaco aproximado nesse momento?",
{"A":"5 L/min","B":"10 L/min","C":"15 L/min","D":"20 L/min","E":"30 L/min"},
"Gabarito D. Fick: V̇O₂ = DC × dif(a-v)O₂, logo DC = V̇O₂ / dif(a-v)O₂. Converta: 15 mL/dL = 150 mL/L. DC = 3000 mL/min ÷ 150 mL/L = 20 L/min. Valor típico de pico em atleta treinado (repouso ~5 L/min).")

add(FIS,"C",
"Uma atividade física é realizada a 8 METs por um indivíduo de 70 kg. Qual o consumo de oxigênio ABSOLUTO aproximado durante essa atividade? (considere 1 MET = 3,5 mL/kg/min)",
{"A":"0,6 L/min","B":"1,2 L/min","C":"2,0 L/min","D":"2,8 L/min","E":"3,5 L/min"},
"Gabarito C. 8 METs × 3,5 = 28 mL/kg/min (relativo). Absoluto = 28 × 70 = 1960 mL/min ≈ 2,0 L/min. Repouso (1 MET) num adulto de 70 kg = 3,5×70 ≈ 245 mL/min.")

add(ERG,"B",
"Durante uma rampa em cicloergômetro, observa-se ACHATAMENTO da relação ΔV̇O₂/Δcarga no meio do esforço, com inclinação caindo para ~6 mL·min⁻¹·W⁻¹ (normal ~10). A interpretação mais adequada é:",
{"A":"Resposta normal ao incremento de carga","B":"Entrega de O₂ insuficiente para o trabalho (limitação cardiovascular/isquemia)","C":"Erro de calibração do fluxômetro","D":"Predomínio de oxidação de gordura","E":"Hiperventilação por ansiedade"},
"Gabarito B. Normalmente V̇O₂ sobe ~10 mL/min por watt de forma LINEAR (acoplamento trabalho↔metabolismo). Um achatamento/queda da inclinação (<8) durante o esforço indica que a entrega de O₂ não acompanha a demanda — o trabalho extra vira anaeróbio: sinal de limitação cardiovascular/isquemia.")

add(MS,"C",
"Homem de 58 anos, coronariopata, faz TECP. Até 100 W o pulso de O₂ sobe normalmente; a partir daí ele se ACHATA e depois CAI, acompanhado de infra de ST. A melhor interpretação desse achado do pulso de O₂ é:",
{"A":"Atingiu o V̇O₂máx verdadeiro","B":"Limiar anaeróbio precoce por destreino","C":"Limiar de isquemia — queda do volume sistólico por disfunção isquêmica do VE","D":"Hiperventilação compensatória","E":"Erro de sincronização do ECG"},
"Gabarito C. Pulso de O₂ = V̇O₂/FC ≈ VS × extração (proxy do volume sistólico). Uma queda/platô do pulso de O₂ durante o esforço progressivo, ainda mais com infra de ST, sinaliza o LIMIAR DE ISQUEMIA: o VS deixa de crescer (ou cai) por disfunção isquêmica do ventrículo esquerdo.")

add(REAB,"A",
"Paciente com insuficiência cardíaca faz TECP para estratificação. Qual conjunto de achados indica o PIOR prognóstico?",
{"A":"V̇O₂ de pico baixo, V̇E/V̇CO₂ slope > 35 e PetCO₂ baixa","B":"V̇O₂ de pico alto, V̇E/V̇CO₂ slope < 30 e PetCO₂ normal","C":"R de pico 1,15 e FC máxima atingida","D":"Reserva ventilatória ampla e SpO₂ normal","E":"Pulso de O₂ ascendente contínuo"},
"Gabarito A. Os marcadores prognósticos do TECP na IC: V̇O₂ de pico BAIXO, V̇E/V̇CO₂ slope ALTO (>35 = ruim; é o mais forte) e PetCO₂ baixa. Juntos indicam ineficiência ventilatória e baixa capacidade funcional — pior sobrevida.")

add(ERGO,"D",
"Atleta jovem com dispneia aos esforços faz TECP: V̇E/V̇CO₂ elevado, VD/VT que NÃO cai (chega a subir), dessaturação (queda de SpO₂) no esforço e reserva ventilatória preservada. O padrão sugere:",
{"A":"Limitação cardíaca por disfunção sistólica","B":"Descondicionamento simples","C":"Broncoespasmo induzido pelo exercício","D":"Doença vascular pulmonar (ex.: hipertensão pulmonar)","E":"Anemia isolada"},
"Gabarito D. Muito espaço morto (VD/VT que não cai) + V̇E/V̇CO₂ alto (ventilação ineficiente) + DESSATURAÇÃO no esforço + reserva ventilatória preservada = padrão VASCULAR pulmonar. O sangue ventila mas não perfunde adequadamente (espaço morto alveolar).")

add(ERGO,"C",
"Analise as afirmações sobre os limiares no TECP: I) O 1º limiar (LV1) é marcado por aumento do V̇E/V̇O₂ e da PetO₂ sem subir o V̇E/V̇CO₂. II) O 2º limiar (LV2) é marcado por aumento do V̇E/V̇CO₂ e queda da PetCO₂. III) Entre LV1 e LV2, a PetCO₂ costuma cair progressivamente. IV) O V-slope localiza o LV1 pela quebra de inclinação de ~1 para >1. Assinale a alternativa CORRETA:",
{"A":"Apenas I e III","B":"Apenas II e IV","C":"Apenas I, II e IV","D":"Todas estão corretas","E":"Apenas III e IV"},
"Gabarito C. I, II e IV corretas. III é FALSA: entre LV1 e LV2 é a zona de TAMPONAMENTO ISOCÁPNICO — a PetCO₂ fica ESTÁVEL (não cai); ela só cai a partir do LV2 (ponto de compensação respiratória).")

add(FIS,"B",
"Ciclista suspende o treino por 12 dias. Qual alteração ocorre de forma MAIS RÁPIDA e significativa nesse destreino de curto prazo?",
{"A":"Perda de força máxima por atrofia de fibras tipo II","B":"Queda do V̇O₂máx por redução do volume plasmático/volume sistólico e da densidade/enzimas mitocondriais","C":"Aumento do limiar de lactato","D":"Ganho de massa óssea","E":"Redução da frequência cardíaca de repouso"},
"Gabarito B. No destreino de curto prazo (dias a ~2 semanas) o V̇O₂máx já cai ~7%: primeiro pela redução do VOLUME PLASMÁTICO → menor volume sistólico, e pela queda rápida de densidade/tamanho mitocondrial e enzimas oxidativas (capacidades da fibra tipo I). Força se mantém por mais tempo.")

add(ERG,"C",
"Um homem de 40 anos, FC de repouso 60 bpm, quer treinar entre 60% e 70% da frequência cardíaca de reserva (Karvonen). Usando FC máxima estimada por Tanaka, qual a faixa-alvo aproximada?",
{"A":"108 a 126 bpm","B":"120 a 132 bpm","C":"132 a 144 bpm","D":"144 a 156 bpm","E":"150 a 165 bpm"},
"Gabarito C. Tanaka: FCmáx = 208 − 0,7×40 = 180. Reserva = 180 − 60 = 120. Karvonen: alvo = %×reserva + FCrep. 60% → 0,6×120+60 = 132. 70% → 0,7×120+60 = 144. Faixa 132–144 bpm.")

add(ERGO,"E",
"Sobre o R (RER) medido na boca durante o esforço, é INCORRETO afirmar:",
{"A":"No repouso reflete aproximadamente o quociente respiratório (QR) tecidual","B":"Acima de 1,0 há contribuição de CO₂ não-metabólico do tamponamento do lactato","C":"No máximo pode superestimar o QR celular por conta da hiperventilação","D":"R ≈ 0,70 indica predomínio de oxidação de gordura","E":"Um R de pico abaixo de 1,10 confirma que o esforço foi máximo"},
"Gabarito E (a INCORRETA). R de pico < 1,10 sugere esforço SUBmáximo, não máximo. As demais são corretas: em repouso R≈QR; >1,0 entra CO₂ do bicarbonato; no máximo a hiperventilação (eliminando CO₂ dos estoques) faz o R 'de boca' superestimar o QR celular; R~0,70 = gordura.")

add(FIS,"B",
"Durante exercício incremental, à medida que a intensidade aumenta do leve ao máximo, o que acontece com a oxidação ABSOLUTA de gordura (g/min) e com o R?",
{"A":"A gordura aumenta continuamente e o R cai","B":"A gordura sobe até um pico (Fatmax, perto do LV1) e depois cai, enquanto o R sobe rumo a 1,0 e além","C":"A gordura e o carboidrato se mantêm constantes","D":"A gordura só é usada acima do LV2","E":"O R permanece fixo em 0,85"},
"Gabarito B. A oxidação absoluta de gordura sobe com a intensidade até um pico (Fatmax, ~perto/abaixo do LV1) e então CAI (malonil-CoA inibe a CPT-1; lactato inibe a lipólise). Em paralelo o R sobe rumo a 1,0 (carbo dominando) e passa de 1,0 no máximo (CO₂ do tamponamento).")

add(ERGO,"C",
"Num TECP, o consumo de oxigênio deixa de subir apesar do aumento contínuo da carga, formando um platô. Simultaneamente o R está em 1,18 e o lactato em 9 mmol/L. Sobre esse achado, é correto afirmar:",
{"A":"O teste foi submáximo","B":"O maior valor deve ser chamado de V̇O₂ de pico","C":"O platô caracteriza o V̇O₂máx verdadeiro; R>1,15 e lactato alto reforçam esforço máximo","D":"Houve erro de medida","E":"Indica limitação ventilatória"},
"Gabarito C. O PLATÔ do V̇O₂ apesar do incremento de carga é o critério primário de V̇O₂MÁX verdadeiro. R>1,15 e lactato elevado são critérios secundários que reforçam o esforço máximo. 'V̇O₂ de pico' seria o termo quando NÃO há platô.")

json.dump(Q, io.open("_prova_virtual_hard.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print("virtuais difíceis:", len(Q), "| áreas:", dict(Counter(q["area"] for q in Q)), "| gab:", dict(Counter(q["gab"] for q in Q)))
