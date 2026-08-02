# -*- coding: utf-8 -*-
"""Tiamina — 2ª rodada: cenários de indicação e desfechos, a partir dos 13 artigos
que o Dr. Paulo separou (Consensus app) em "G:\\Meu Drive\\dev\\artigos vitamina b1".
Lidos em 02/08/2026. Casamento por IGUALDADE EXATA (ver _conserta_b12.py).
"""
import io, json, re, unicodedata

ARQ = "_injetaveis_ativos.json"


def norm(s):
    s = unicodedata.normalize('NFD', s or '')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


ART = [
    "Galvin R et al. EFNS guidelines for diagnosis, therapy and prevention of Wernicke encephalopathy. "
    "Eur J Neurol. 2010;17(11):1408-18 — 200 mg 3×/dia EV, antes de qualquer carboidrato (Nível C).",
    "Smith H, McCoy M, Varughese K, Reinert JP. Thiamine dosing for alcohol-induced Wernicke's "
    "encephalopathy. J Pharm Technol. 2021;37(2):107-113 — 6 publicações, n=138; 100–1.500 mg EV sem "
    "diferença de desfecho.",
    "Oudman E et al. Wernicke-Korsakoff syndrome despite no alcohol abuse: a summary of systematic "
    "reports. J Neurol Sci. 2021;426:117482 — 586 casos não alcoólicos, 11 revisões sistemáticas.",
    "Oudman E et al. Wernicke's encephalopathy in hyperemesis gravidarum: a systematic review. 2019 — "
    "146 estudos, 177 casos; depleção entre 10–15 semanas de gestação.",
    "Oudman E et al. Wernicke's encephalopathy in Crohn's disease and ulcerative colitis. 2021 — "
    "28 estudos, 31 casos; em 9 deles deu-se glicose ou NP SEM tiamina parenteral.",
    "Oudman E et al. Preventing Wernicke encephalopathy in anorexia nervosa: a systematic review. 2018 — "
    "12 casos; tríade completa em 8/12 (contra 16% no alcoolismo).",
    "Oudman E et al. Wernicke encephalopathy in schizophrenia: a systematic review. "
    "Int J Psychiatry Clin Pract. 2020 — recusa alimentar por delírio como causa.",
    "Hwang SY et al. Combination therapy of vitamin C and thiamine for septic shock (ATESS): "
    "multicentre, double-blinded RCT. Intensive Care Med. 2020;46:2015-2025 — n=111, ΔSOFA p=0,96. NEGATIVO.",
    "Xu X et al. Efficacy of thiamine in sepsis and septic shock: a meta-analysis of RCTs. 2026 — "
    "9 ECRs, n=520; RRT OR 0,26 (p=0,0007), mortalidade OR 0,78 (p=0,18, NS).",
    "Vine J et al. Thiamine as adjunctive therapy for diabetic ketoacidosis (DKAT): trial protocol. "
    "BMJ Open. 2024;14:e077586 — PROTOCOLO, ainda sem desfecho publicado.",
    "Eshak ES, Arafa AE. Thiamine deficiency and cardiovascular disorders. 2018 — revisão.",
    "Serra M et al. A systematic review of thiamine supplementation in improving diabetes and its "
    "related cardiovascular dysfunction. Int J Mol Sci. 2025;26:3932.",
    "Radkowski P et al. The role of vitamins in sepsis: a narrative review. Nutrients. 2025;17:3330.",
    "Plasma thiamine concentrations after intramuscular and oral multiple dosage regimens in healthy men. (Drive.)",
]

MEC = (
    "Tiamina → pirofosfato de tiamina (TPP), cofator da piruvato-desidrogenase, da "
    "alfa-cetoglutarato-desidrogenase e da transcetolase. Sem TPP o piruvato não entra no ciclo de Krebs: "
    "o metabolismo desvia para lactato e o SNC — que depende de glicose e tem reserva de tiamina de "
    "apenas 2–3 semanas — é o primeiro a falhar. "
    "Magnésio é cofator OBRIGATÓRIO da conversão tiamina → TPP: em hipomagnesemia, repor tiamina sem "
    "repor magnésio não corrige o defeito."
)

IND = (
    "ENCEFALOPATIA DE WERNICKE suspeita ou manifesta — indicação central, urgência médica. "
    "Profilaxia parenteral em todo paciente de risco admitido na emergência (EFNS, GPP). "
    "\n\nO MAPA DA WE SEM ÁLCOOL (Oudman 2021, 586 casos não alcoólicos reunidos de 11 revisões "
    "sistemáticas) — em ordem de frequência: hiperêmese gravídica 177 · câncer 129 · cirurgia "
    "bariátrica 118 · greve de fome 41 · dieta de refrigerante em crianças 33 · depressão 21 · "
    "doença de Crohn 21 · esquizofrenia 15 · anorexia nervosa 12 · retocolite ulcerativa 10. "
    "\n\nRegra prática que sai daí: pense em tiamina em QUALQUER quadro com ≥2–3 semanas de ingesta "
    "insuficiente, vômito persistente ou má absorção — com ou sem álcool. "
    "Pós-bariátrica: acompanhar status por ≥6 meses (Nível B) com reposição parenteral (GPP)."
)

EVID = (
    "1) A VIA. O argumento é mecanístico, não estatístico: o álcool REDUZ a absorção intestinal de "
    "tiamina — prescrever VO a etilista é usar a via que a doença bloqueou. Relatos com 200–400 mg/dia "
    "VO evoluíram com melhora só parcial e nistagmo residual. "
    "EFNS 2010: 200 mg 3×/dia, preferencialmente EV, SEMPRE antes de qualquer carboidrato (Nível C); "
    "segurança global muito boa (Nível B). "
    "Smith 2021 (n=138, 6 publicações): 100 a 1.500 mg EV, TODOS melhoraram, SEM diferença aparente "
    "entre as doses — o que está firme é o piso (≥100 mg parenteral) e a via, não a dose ótima. "
    "Hiperêmese (Oudman 2019, 177 casos): tratamento adequado definido como >500 mg/dia IM ou EV. "
    "\n\n2) SEPSE — e aqui a leitura precisa ser dura. ATESS (Hwang 2020, Intensive Care Med), ECR "
    "multicêntrico duplo-cego, n=111: vitamina C 50 mg/kg + tiamina 200 mg a cada 12 h por 48 h no "
    "choque séptico precoce. ΔSOFA em 72 h: 3 (IIQ −1 a 5) no tratamento vs 3 (IIQ 0–4) no placebo, "
    "p=0,96. Todos os 18 desfechos secundários também sem diferença. Os autores registram o essencial: "
    "não houve melhora de função orgânica APESAR de os níveis séricos de vitamina C e tiamina terem "
    "subido. CORRIGIR O NÍVEL NÃO É MUDAR O DESFECHO. "
    "Meta-análise de Xu 2026 (9 ECRs, n=520) é mais generosa e mais frágil: redução de terapia de "
    "substituição renal (OR 0,26; p=0,0007), queda do lactato em 24 h (DM −0,35; p=0,004) e maior "
    "variação do SOFA em 24 h (DM 1,15; p<0,00001) — MAS mortalidade de curto prazo sem significância "
    "(OR 0,78; p=0,18), e 4 dos 9 estudos classificados como ALTO risco de viés. "
    "O único sinal de mortalidade aparece no subgrupo JÁ DEFICIENTE em tiamina (2 estudos, 51 pacientes: "
    "OR 0,18; p=0,01) — análise exploratória, amostra pequena. É o princípio de sempre: repor vitamina "
    "funciona em quem está sem a vitamina. "
    "\n\n3) CETOACIDOSE DIABÉTICA: o ensaio DKAT (Vine 2024, BMJ Open) é PROTOCOLO — desenho publicado, "
    "desfecho ainda não. Não citar como evidência de eficácia."
)

DOSES = (
    "EFNS, WE suspeita ou manifesta: 200 mg 3×/dia EV (600 mg/dia). "
    "Bula clássica: 100 mg EV, depois 50–100 mg IM até retorno à dieta. "
    "Guias britânicos e literatura de hiperêmese: >500 mg/dia parenteral por 3–5 dias. "
    "\nREGRA QUE SALVA VIDA: tiamina ANTES de qualquer carboidrato. Glicose em paciente depletado "
    "consome a tiamina residual e PRECIPITA a encefalopatia — e isso não é teórico: na série de "
    "Crohn/RCU (Oudman 2021), em 9 de 31 casos deu-se nutrição parenteral ou glicose SEM tiamina "
    "parenteral. É iatrogenia documentada e evitável. "
    "\nRepor magnésio junto. Dosar tiamina total no sangue IMEDIATAMENTE ANTES da primeira dose (GPP) — "
    "depois de administrar, o exame perde o valor."
)

COMPL = (
    "Segurança muito boa (EFNS, Nível B); eventos adversos mínimos em Smith (n=138). "
    "O medo histórico de anafilaxia por tiamina EV é desproporcional ao risco real e causa mais dano "
    "quando atrasa a dose. Ainda assim: diluída, lenta, paciente monitorado. "
    "Hidrossolúvel, sem teto de toxicidade relevante — o excesso é excretado. "
    "O erro grave desta molécula não é dar demais: é dar de menos, dar tarde, dar por via oral em quem "
    "não absorve, ou dar glicose antes."
)

NOTAS = (
    "DIAGNÓSTICO — a tríade clássica (confusão, ataxia, oftalmoplegia) é POUCO CONFIÁVEL, mas o quanto "
    "ela falha DEPENDE DA CAUSA: no alcoolismo a tríade completa aparece em apenas 16% dos casos; "
    "na anorexia nervosa, em 8 de 12 (Oudman 2018). Ou seja — no etilista, esperar a tríade é perder o "
    "diagnóstico. "
    "EFNS, em etilista, exige 2 de 4: (i) deficiência dietética, (ii) sinais oculares, (iii) disfunção "
    "cerebelar, (iv) alteração do estado mental ou déficit leve de memória (Nível B). RM apoia (Nível B). "
    "\nPrimeiros sinais na doença inflamatória intestinal, por frequência: náusea e vômito (13/31), "
    "diplopia (10), visão borrada (10), perda auditiva (4) — sintoma ocular precoce, e ressecção "
    "intestinal esteve entre as causas em 12 dos 31. "
    "\nESCALA DO SUBDIAGNÓSTICO (autópsias): prevalência de 1,3% no geral e 9,3% em etilistas; a WE foi "
    "suspeitada em vida em cerca de 1/3 dos etilistas e em apenas 6% dos não etilistas."
)

FICHA = dict(mecanismo=MEC, indicacoes=IND, evidencia=EVID, doses=DOSES,
             complicacoes=COMPL, notas=NOTAS, artigos=ART)

CB_COM = dict(
    mecanismo=MEC,
    indicacoes=("Reposição de complexo B com tiamina incluída. Para Wernicke suspeita, NÃO usar "
                "complexo: use tiamina isolada em dose alta — a fração de B1 do complexo não chega "
                "aos 600 mg/dia do EFNS."),
    evidencia=("A escolha entre 'com B1' e 'sem B1' é a decisão clínica desta ficha. O complexo serve à "
               "manutenção; na emergência neurológica a dose necessária não é alcançável por "
               "multivitamínico. Ver a ficha de Vitamina B1 – Tiamina HCl para a evidência completa."),
    doses="Reposição, conforme a formulação. Não substitui tiamina isolada na WE.",
    complicacoes=("Reação ao veículo. E o efeito adverso relevante dos complexos em uso crônico: "
                  "piridoxina em dose alta e prolongada causa neuropatia sensitiva."),
    artigos=ART)

CB_SEM = dict(
    mecanismo=("Complexo B formulado SEM tiamina. Existe para quem já recebe B1 isolada em dose alta, "
               "evitando duplicidade — ou por incompatibilidade de formulação."),
    indicacoes="Reposição das demais vitaminas do complexo quando a B1 é administrada à parte.",
    evidencia=("ARMADILHA DE PRESCRIÇÃO: se este for o único complexo em uso e ninguém prescrever B1 "
               "separada, o paciente de risco fica SEM tiamina. Na série de Crohn/RCU, 9 de 31 casos "
               "receberam glicose ou nutrição parenteral sem tiamina parenteral — o mesmo erro, por "
               "outro caminho. Conferir sempre se há B1 isolada antes de escolher a versão 'sem B1'."),
    doses="Conforme a formulação.",
    complicacoes=("Mesma advertência de B6 crônica. E o risco específico desta apresentação: falsa "
                  "sensação de cobertura vitamínica em paciente que precisa de tiamina."),
    artigos=ART)

MAPA = {
    'vitamina b1 tiamina hcl': FICHA,
    'coenzimaticos vit b1 tiamina hcl': FICHA,
    'vitamina b1': FICHA,
    'complexo b com b1': CB_COM,
    'complexo b sem b1': CB_SEM,
}


def preenche():
    with io.open(ARQ, encoding='utf-8') as fh:
        j = json.load(fh)
    g = next(x for x in j['grupos'] if x['id'] == 'vit-b')
    n = 0
    for a in g['ativos']:
        cont = MAPA.get(norm(a['nome']))    # igualdade exata — nunca prefixo
        if not cont:
            continue
        for k, v in cont.items():
            a[k] = list(v) if isinstance(v, list) else v
        a['status'] = 'consolidado'
        n += 1
        print('  ·', a['nome'])
    with io.open(ARQ, 'w', encoding='utf-8') as fh:
        json.dump(j, fh, ensure_ascii=False, indent=1)

    mal = [a['nome'] for a in g['ativos']
           if 'b12' in a['nome'].lower() and 'Wernicke' in (a.get('indicacoes', '') + a.get('evidencia', ''))]
    print('contaminacao em B12:', mal if mal else 'nenhuma')
    cons = sum(1 for a in g['ativos'] if a['status'] == 'consolidado')
    print('vit-b: %d fichas reescritas | %d/%d consolidadas' % (n, cons, len(g['ativos'])))


if __name__ == '__main__':
    preenche()
