# -*- coding: utf-8 -*-
"""Gera _disc_treino.json — discursivas INÉDITAS de treino (estilo TEME).
Reaproveita a formatação de _build_disc (stem_html / to_html)."""
import io, json
from _build_disc import stem_html, to_html

def crit(txt):
    """bloco de critérios de pontuação ao final do espelho."""
    return ('<div style="margin-top:10px;padding:9px 11px;background:#eef4ff;border:1px solid #cdd8f0;'
            'border-radius:8px;font-size:12.5px;color:#33507a"><b>Critérios de pontuação (0–1,0):</b> '+txt+'</div>')

# (área, figs, enunciado, espelho, criterios)
Q = [
("Ergoespirometria · teste máximo/prognóstico", ["pulso_o2_achatado","ve_vco2_43"],
 """Paciente MSC, 61 anos, masculino, hipertenso, sedentário, procura avaliação para retomar exercício. Refere dispneia progressiva aos esforços. Realiza TCPE em esteira, interrompido por dispneia.
Dados: VO2 pico 15,8 mL/kg/min (previsto 26,0); FC máx 118 bpm (prevista 138); R no pico 1,12; VE/VCO2 slope 41; VO2 no LV1 8,9 mL/kg/min; reserva respiratória 48%.
a) O teste pode ser considerado máximo? Justifique.
b) A limitação é de natureza circulatória ou ventilatória? Justifique.
c) Cite dois parâmetros de mau prognóstico presentes.
d) A curva de pulso de O2 está achatada — o que isso sugere fisiopatologicamente?""",
 """a) Sim, teste máximo — R no pico ≥ 1,10 (aqui 1,12).
b) Limitação circulatória: VO2 pico muito abaixo do previsto (~61%), reserva respiratória preservada (48%, normal >20%) e VO2 no LV1 < 40% do VO2 previsto.
c) Dois de: VO2 pico < 14 mL/kg/min; VE/VCO2 slope 41 (classe III/IV de Arena); pulso de O2 achatado ao longo do teste.
d) Achatamento/platô do pulso de O2 (VO2/FC) sugere que o volume sistólico deixou de aumentar — disfunção sistólica de VE ao esforço / isquemia miocárdica induzida.""",
 "0,25 por item. Em (b) exigir a justificativa tripla (VO2, reserva respiratória, LV1). Em (c) aceitar quaisquer 2 dos 3 parâmetros."),

("Ergoespirometria · limiares e prescrição", ["ve_lv1_lv2","lactato"],
 """Corredor amador, TCPE em esteira: LV1 (1º limiar ventilatório) na FC 148 bpm (10,5 km/h) e LV2 (ponto de compensação respiratória) na FC 168 bpm (13,5 km/h).
a) Descreva o comportamento da ventilação (VE) ao ultrapassar o LV1 e depois o LV2.
b) Para um treino contínuo de base (moderado), em que faixa de FC você prescreveria?
c) Para um treino intervalado de alta intensidade, como usaria os dois limiares?
d) Ao treinar de forma constante ACIMA do LV2, qual a situação metabólica esperada quanto ao equilíbrio ácido-base?""",
 """a) Acima do LV1 há quebra de linearidade da VE (aumento desproporcional) pelo estímulo do CO2 extra do tamponamento do lactato; acima do LV2 a VE dispara ainda mais (hiperventilação de compensação), pois o tamponamento já não é suficiente.
b) Entre LV1 e LV2 — aproximadamente 148–168 bpm, tendendo à porção inferior da faixa para treino de base.
c) Fase intensa ACIMA do LV2 (>168 bpm) alternada com recuperação próxima do LV1 (~148 bpm).
d) Acidose metabólica progressiva — falência dos sistemas de tamponamento, acúmulo de lactato e queda do pH.""",
 "0,25 por item. Em (a) exigir menção ao CO2 do tamponamento. Em (d) aceitar 'acidose progressiva / não-sustentável'."),

("ECG do atleta · interpretação", ["ecg_wpw","ecg_qt_longo","ecg_repol_afro"],
 """Analise 3 traçados e diga o achado e se há necessidade de investigação adicional (critérios internacionais de ECG do atleta, 2017):
a) Jogador de futebol, masculino, 20 anos: PR curto (<120 ms) com empastamento inicial do QRS (onda delta).
b) Nadadora, feminina, 17 anos: QT com QTc 0,49 s.
c) Basquetebolista, masculino, afrodescendente, 24 anos: supra de ST convexo (“em domo”) seguido de T invertida de V1 a V4, isolado.""",
 """a) Pré-excitação ventricular (padrão WPW). Achado ANORMAL — investigar (risco de taquiarritmias / avaliar via acessória).
b) QT longo (QTc ≥ 0,47 s em homens / ≥ 0,48 s em mulheres é limítrofe; 0,49 s é anormal). Investigar.
c) Repolarização precoce “em domo” com T invertida de V1–V4 — variante NORMAL no atleta afrodescendente quando isolada. Não requer investigação.""",
 "0,33 por item; exigir a conclusão investigar/não-investigar coerente com o achado. Em (c) a normalidade depende de ser afrodescendente e restrita a V1–V4."),

("Emergências · PCR no esporte (RCP)", [],
 """Durante uma partida de futebol amador, um atleta cai subitamente, sem contato, e fica imóvel. Ninguém viu trauma. Você é o médico da beira do campo.
a) Qual a hipótese e a conduta imediata?
b) Descreva a sequência correta da RCP (sigla e o que cada letra representa).
c) Parâmetros de compressão torácica de alta qualidade (profundidade, frequência, troca de socorrista).
d) Chegando o DEA e indicado choque, qual a conduta imediatamente após o choque?""",
 """a) Considerar PCR até prova em contrário (colapso não testemunhado por trauma). Checar responsividade e respiração/pulso simultaneamente (≤10 s), acionar emergência e pedir o DEA, iniciar RCP.
b) C-A-B: C = compressões torácicas (circulação); A = abertura de via aérea (airway); B = ventilação (breathing).
c) Compressões de ~5 cm (não >6 cm), 100–120/min, retorno total do tórax entre compressões, minimizar interrupções, trocar o socorrista a cada 2 min.
d) Reiniciar imediatamente as compressões por 2 min antes de reavaliar ritmo/pulso (não checar pulso logo após o choque).""",
 "0,25 por item. Em (b) exigir a ordem C-A-B. Em (d) o ponto central é 'retomar compressões imediatamente'."),

("Emergências · concussão + coluna cervical", [],
 """Atleta de rugby sofre choque cabeça-com-cabeça, fica desorientado por ~20 s, depois orientado, mas queixa dor cervical e parestesia no polegar direito.
a) Conduta inicial de atendimento.
b) A parestesia no polegar sugere acometimento de qual raiz cervical?
c) Se estiver de capacete, retira ou não? Justifique.
d) O diagnóstico de concussão pode ser encerrado por já estar orientado na chegada ao hospital?""",
 """a) Atendimento como TCE + suspeita de lesão cervical: ABCDE com controle/imobilização cervical (colar), retirar do jogo, avaliação neurológica (orientação, motor e sensitivo comparando lados), aplicar protocolo de concussão (SCAT).
b) C6 (dermátomo do polegar).
c) Retira apenas se necessário para via aérea/ventilação e SEMPRE em bloco, com controle cervical (técnica adequada); do contrário, mantém.
d) Não — sintomas de concussão evoluem; o atleta deve permanecer em observação e afastado, com protocolo de retorno gradual.""",
 "0,25 por item. Em (a) exigir imobilização cervical. Em (b) aceitar C6. Em (d) o núcleo é 'não encerrar / observação'."),

("Doping · AUT e Lista WADA", [],
 """Atleta de tiro esportivo, 50 anos, hipertenso e coronariopata pós-IAM, em uso de: Bisoprolol, Indapamida, Trimetazidina, AAS, Rosuvastatina.
a) Quais substâncias constam da Lista Proibida e em que categorias?
b) Para qual(is) você pediria AUT e com que justificativa?
c) Qual poderia ser substituída, e por quê, segundo o Padrão Internacional de AUT?
d) Com que periodicidade a Lista da WADA é atualizada?""",
 """a) Bisoprolol — P1 (Betabloqueadores, proibido para o Tiro); Indapamida — S5 (Diuréticos); Trimetazidina — S4 (Moduladores metabólicos). (AAS e rosuvastatina são permitidos.)
b) Bisoprolol — reduz mortalidade pós-IAM, sem classe alternativa equivalente; Trimetazidina — anti-isquêmico necessário à otimização do tratamento.
c) Indapamida — usada como anti-hipertensivo, pode ser trocada por classe permitida (ex.: bloqueador dos canais de cálcio); logo, não se justifica AUT.
d) Anualmente.""",
 "0,25 por item. Penalizar marcar como proibida uma substância permitida. Em (c) exigir a proposta de classe alternativa."),

("Reabilitação cardíaca · treino em zona isquêmica", [],
 """Homem de 70 anos, coronariopata revascularizado, DAC difusa sem opção intervencionista, plenamente medicado. Cintilografia de esforço: angina a partir de 7 METs (FC 120 bpm), defeito reversível leve de parede anterior, CF 9 METs.
a) Como planejar a intensidade do treino aeróbico?
b) Incluiria treino de força? Justifique.
c) O treino em zona isquêmica traz benefício com segurança? Em que condições?""",
 """a) Treinar abaixo do limiar de angina — ~10–15 bpm (ou 10–20%) abaixo de 120 bpm; contínuo pela idade/aptidão, podendo ser intervalado.
b) Sim — melhora a execução das tarefas aeróbicas, reduz risco de lesões musculoesqueléticas e melhora a reatividade vascular periférica; duplo-produto baixo, risco isquêmico pequeno.
c) Sim, com benefícios (circulação colateral, aumento do limiar isquêmico, remodelamento positivo) DESDE QUE supervisionado por equipe experiente, monitorizado, mantendo dor fraca e sem infra de ST > 2 mm.""",
 "0,33 por item. Em (a) exigir 'abaixo do limiar de angina'. Em (c) exigir as condições de segurança (supervisão/monitorização/dor fraca)."),

("Ortopedia · entorse de tornozelo (Ottawa)", [],
 """Jogadora de vôlei, 24 anos, torce o tornozelo em inversão ao aterrissar; dor intensa, edema rápido, dificuldade de apoio.
a) Quais critérios clínicos indicam radiografia (regras de Ottawa)?
b) Qual ligamento é mais comumente lesado nesse mecanismo?
c) Qual teste avalia a instabilidade tibiotalar?""",
 """a) Regras de Ottawa: incapacidade de dar 4 passos (apoiar peso) logo após e no atendimento; dor à palpação da borda posterior/ponta do maléolo lateral ou medial; dor na base do 5º metatarso ou no navicular.
b) Ligamento talofibular anterior (LTFA). Aceitável: calcaneofibular.
c) Teste da gaveta anterior do tornozelo.""",
 "0,33 por item. Em (a) exigir ao menos apoio de peso + dor maleolar. Em (b) aceitar LTFA."),

("Ortopedia · joelho (LCA + menisco)", [],
 """Atleta de 26 anos torce o joelho com o pé fixo, sente estalo, dor e derrame; refere episódios de travamento.
a) Cite o teste mais sensível para lesão do LCA e por que pode dar falso-negativo na fase aguda.
b) Cite dois testes para lesão meniscal.
c) Sinal de travamento articular sugere qual tipo de lesão meniscal?""",
 """a) Teste de Lachman — mais sensível para LCA; pode dar falso-negativo na fase aguda por dor/espasmo/derrame que limitam o exame.
b) Dois de: McMurray, Thessaly, Apley (compressão), palpação da linha articular.
c) Lesão em alça de balde (fragmento deslocado que bloqueia a extensão).""",
 "0,33 por item. Em (a) exigir Lachman + razão do falso-negativo. Em (c) aceitar 'alça de balde / fragmento deslocado'."),

("Fisiologia · VO2 (equação de Fick) e destreino", [],
 """Maratonista afastada 12 semanas por lesão, com queda progressiva do VO2 máx.
a) Nas 2 primeiras semanas de destreino, qual variável da equação de Fick explica principalmente a queda?
b) Nas semanas seguintes, qual variável passa a predominar?
c) Cite 3 motivos fisiológicos para o VO2 máx relativo médio da mulher ser menor que o do homem.""",
 """a) Queda do volume sistólico (e, por consequência, do débito cardíaco) — perda rápida da volemia/volume plasmático.
b) Redução da diferença arteriovenosa de O2 (perdas periféricas: capilarização, enzimas oxidativas, mitocôndrias).
c) Três de: maior % de gordura / menor massa magra; menor hemoglobina; menor volume cardíaco / VE / volume sistólico / débito; menor volume pulmonar / VE.""",
 "0,33 por item. Em (a) volume sistólico; (b) dif. arteriovenosa. VO2 = DC × dif(a-v)O2."),

("Fisiologia · termorregulação e sexo", [],
 """Compare homens e mulheres em maratonas sob condições térmicas extremas.
a) Em ambiente quente e úmido, quem tende a ter vantagem? Justifique pela sudorese.
b) Em ambiente frio, qual característica dá vantagem protetiva à mulher?
c) Quanto à relação superfície corporal/massa, quem se beneficia no frio?""",
 """a) Mulheres — com alta umidade a evaporação do suor é ineficiente; como produzem menos suor, têm menor perda líquida desnecessária, com menor risco de desequilíbrio hidroeletrolítico.
b) Maior percentual de gordura corporal/tecido subcutâneo, que atua como isolante térmico.
c) Homens — têm menor relação superfície/massa, logo menor exposição e menor perda de calor para o ambiente.""",
 "0,33 por item. Em (a) exigir a lógica evaporação/umidade. Em (c) aceitar 'homens' com a razão superfície/massa."),

("Emergências · afogamento em evento aquático", [],
 """Você é o médico de uma maratona aquática. Os guarda-vidas trazem um competidor resgatado: responsivo, grande quantidade de espuma na boca/nariz, pulso radial presente.
a) Qual o grau de afogamento (classificação de Szpilman)?
b) Qual a posição de segurança?
c) Estando com edema agudo de pulmão e SatO2 > 90%, qual a conduta?
d) Cite 3 alterações da fisiopatologia pulmonar do afogado.""",
 """a) Grau 3 (responsivo, com espuma/edema e pulso radial presente).
b) Decúbito lateral direito.
c) Oxigênio em máscara facial de alto fluxo / não-reinalante, 15 L/min; observar para eventual parada respiratória; remoção hospitalar.
d) Três de: redução da complacência; colabamento/atelectasia alveolar; aumento do shunt arteriovenoso; redução da troca gasosa; broncoespasmo.""",
 "0,25 por item. Em (a) aceitar 'grau 3'. Em (c) o núcleo é O2 alto fluxo 15 L/min."),
]

out=[]
for i,(area,figs,stem,resp,criterios) in enumerate(Q,1):
    q={"n":i,"area":area,"aberta":True,"treino":True,
       "stem":" ".join(stem.split()),
       "stemHtml":stem_html(stem),
       "resposta":to_html(resp)+crit(criterios)}
    if figs: q["figs"]=figs
    out.append(q)
io.open("_disc_treino.json","w",encoding="utf-8").write(json.dumps(out,ensure_ascii=False,indent=1))
print("_disc_treino.json:",len(out),"questões inéditas")
