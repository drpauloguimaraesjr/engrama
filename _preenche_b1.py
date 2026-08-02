# -*- coding: utf-8 -*-
"""Tiamina (B1) injetável — fichas escritas a partir dos artigos que o Dr. Paulo
separou em G:\\Meu Drive\\dev\\artigos vitamina b1 (lidos em 02/08/2026).

Fontes lidas na íntegra:
  · Smith H, McCoy M, Varughese K, Reinert JP. J Pharm Technol. 2021;37(2):107-113
  · Galvin R et al. EFNS guidelines. Eur J Neurol. 2010;17(11):1408-1418
"""
import io, json, re, unicodedata

ARQ = "_injetaveis_ativos.json"


def norm(s):
    s = unicodedata.normalize('NFD', s or '')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


ART = [
    "Galvin R, Bråthen G, Ivashynka A, Hillbom M, Tanasescu R, Leone MA. EFNS guidelines for "
    "diagnosis, therapy and prevention of Wernicke encephalopathy. Eur J Neurol. 2010;17(11):1408-18. "
    "doi:10.1111/j.1468-1331.2010.03153.x — recomendação de 200 mg 3×/dia EV, antes de qualquer carboidrato.",
    "Smith H, McCoy M, Varughese K, Reinert JP. Thiamine dosing for the treatment of alcohol-induced "
    "Wernicke's encephalopathy: a review of the literature. J Pharm Technol. 2021;37(2):107-113. "
    "doi:10.1177/8755122520962859 — 6 publicações, n=138; 100 a 1.500 mg EV sem diferença de desfecho.",
    "Plasma thiamine concentrations after intramuscular and oral multiple dosage regimens in healthy men "
    "— comparação direta IM × oral. (Drive.)",
    "[2023] A importância da tiamina (vitamina B1) em humanos. (Drive.)",
    "[2015] Deficiência de tiamina em pessoas com obesidade. (Drive.)",
]

MEC = (
    "Tiamina → pirofosfato de tiamina (TPP), cofator da piruvato-desidrogenase, da "
    "alfa-cetoglutarato-desidrogenase e da transcetolase. Sem TPP o piruvato não entra no ciclo de Krebs: "
    "o metabolismo desvia para lactato e o SNC, que depende de glicose e tem reserva de tiamina de "
    "apenas 2–3 semanas, é o primeiro a falhar. "
    "O magnésio é cofator obrigatório da conversão tiamina → TPP: em hipomagnesemia, repor tiamina sem "
    "repor magnésio não corrige o defeito."
)

IND = (
    "Encefalopatia de Wernicke suspeita ou manifesta — indicação central e urgência médica. "
    "Profilaxia parenteral em todo paciente de risco admitido na emergência (EFNS, GPP). "
    "Pós-cirurgia bariátrica: acompanhar status de tiamina por pelo menos 6 meses (Nível B) com reposição "
    "parenteral (GPP). "
    "Outros cenários de risco além do álcool: hiperêmese gravídica, anorexia, doença inflamatória "
    "intestinal, nutrição parenteral, gastrectomia, quimioterapia."
)

EVID = (
    "O ARGUMENTO DA VIA AQUI É O MAIS FORTE DE TODO O ACERVO, e é mecanístico, não estatístico: "
    "o próprio álcool REDUZ a absorção intestinal de tiamina. Prescrever tiamina oral a etilista é "
    "administrar por uma via que a doença de base bloqueou. Os relatos de caso confirmam — pacientes em "
    "200–400 mg/dia VO evoluíram com melhora apenas parcial e nistagmo residual. "
    "EFNS 2010 (Eur J Neurol): tiamina indicada na WE suspeita ou manifesta, "
    "200 mg 3×/dia, PREFERENCIALMENTE ENDOVENOSA, e SEMPRE ANTES DE QUALQUER CARBOIDRATO (Nível C). "
    "Segurança global da tiamina classificada como muito boa (Nível B). "
    "Smith 2021 (J Pharm Technol): revisão de 6 publicações, n=138, doses de 100 a 1.500 mg EV e até "
    "300 mg IM — TODOS melhoraram e NÃO houve diferença aparente de desfecho entre as doses. "
    "Leitura honesta: a heterogeneidade dos estudos impede consenso sobre a dose ótima; o que está "
    "estabelecido é o piso (≥100 mg parenteral) e a via. "
    "Britânicos (British Association for Psychopharmacology e Royal College of Physicians) são mais "
    "agressivos: >500 mg/dia parenteral por 3–5 dias na WE confirmada."
)

DOSES = (
    "EFNS: 200 mg 3×/dia EV (600 mg/dia) na WE suspeita ou manifesta. "
    "Bula clássica: 100 mg EV seguidos de 50–100 mg IM até o paciente voltar à dieta. "
    "Guias britânicos: >500 mg/dia parenteral por 3–5 dias. "
    "REGRA QUE SALVA VIDA: tiamina ANTES de qualquer carboidrato. Infundir glicose em paciente "
    "depletado consome a tiamina residual e PRECIPITA a encefalopatia. "
    "Repor magnésio junto — sem ele a tiamina não vira TPP. "
    "Dosar tiamina total no sangue IMEDIATAMENTE ANTES da primeira dose (GPP); depois de administrar, "
    "o exame perde o valor."
)

COMPL = (
    "Segurança muito boa (EFNS, Nível B); eventos adversos mínimos na revisão de Smith (n=138). "
    "O medo histórico de anafilaxia por tiamina EV é desproporcional ao risco real e faz mais mal que "
    "bem quando atrasa a dose. Ainda assim: infundir diluída e lentamente, com o paciente monitorado. "
    "Sem teto de toxicidade relevante — é hidrossolúvel, o excesso é excretado. "
    "O erro grave desta molécula não é dar demais: é dar de menos, dar tarde, dar por via oral, "
    "ou dar glicose antes."
)

NOTAS_DIAG = (
    "Diagnóstico: a tríade clássica (confusão, ataxia, oftalmoplegia) é POUCO CONFIÁVEL — a maioria "
    "não a apresenta completa. EFNS, em etilista, exige 2 de 4: (i) deficiência dietética, "
    "(ii) sinais oculares, (iii) disfunção cerebelar, (iv) alteração do estado mental ou déficit leve "
    "de memória (Nível B). RM apoia o diagnóstico (Nível B). "
    "A escala do subdiagnóstico, em série de autópsias: prevalência de 1,3% no geral e 9,3% em "
    "etilistas — e a WE foi suspeitada em vida em apenas cerca de 1/3 dos etilistas e em 6% dos "
    "não etilistas. É doença que se perde por não pensar nela."
)

FICHA = dict(mecanismo=MEC, indicacoes=IND, evidencia=EVID, doses=DOSES,
             complicacoes=COMPL, notas=NOTAS_DIAG, artigos=ART)

# Complexo B com e sem B1 — a distinção do catálogo importa
CB_COM = dict(
    mecanismo=MEC,
    indicacoes=("Reposição de complexo B com tiamina incluída. Para Wernicke suspeita, NÃO usar "
                "complexo: use tiamina isolada em dose alta — a fração de B1 do complexo é insuficiente."),
    evidencia=("A escolha entre 'com B1' e 'sem B1' é a decisão clínica desta ficha. "
               "Complexo B com B1 serve à reposição de manutenção. Na emergência neurológica a dose "
               "necessária (200 mg 3×/dia, EFNS) não é alcançável por complexo multivitamínico. "
               "Ver a ficha de Vitamina B1 – Tiamina HCl para a evidência completa."),
    doses="Reposição, conforme a formulação. Não substitui tiamina isolada na WE.",
    complicacoes=("Reação ao veículo e à piridoxina em uso prolongado — B6 em dose alta e crônica causa "
                  "neuropatia sensitiva, que é o efeito adverso relevante dos complexos."),
    artigos=ART)

CB_SEM = dict(
    mecanismo=("Complexo B formulado SEM tiamina. Existe para quem já recebe B1 isolada em dose alta, "
               "evitando duplicidade — ou por incompatibilidade de formulação."),
    indicacoes=("Reposição das demais vitaminas do complexo quando a B1 é administrada à parte."),
    evidencia=("ARMADILHA DE PRESCRIÇÃO: se este for o único complexo em uso e ninguém prescrever B1 "
               "separada, o paciente de risco fica SEM tiamina. Conferir sempre se há B1 isolada na "
               "prescrição antes de escolher a versão 'sem B1'."),
    doses="Conforme a formulação.",
    complicacoes=("Mesma advertência de B6 em uso crônico. E o risco específico desta apresentação: "
                  "falsa sensação de cobertura vitamínica em paciente que precisa de tiamina."),
    artigos=ART)

# ATENÇÃO: casar por IGUALDADE, nunca por prefixo.
# 'vitamina b1' como prefixo casa com 'vitamina b12 metilcobalamina' e já
# sobrescreveu 4 fichas de B12 com conteúdo de tiamina numa rodada anterior.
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
        cont = MAPA.get(norm(a['nome']))   # igualdade exata
        if not cont:
            continue
        for k, v in cont.items():
            a[k] = list(v) if isinstance(v, list) else v
        a['status'] = 'consolidado'
        n += 1
        print('  ·', a['nome'])
    with io.open(ARQ, 'w', encoding='utf-8') as fh:
        json.dump(j, fh, ensure_ascii=False, indent=1)
    cons = sum(1 for a in g['ativos'] if a['status'] == 'consolidado')
    print('vit-b: +%d nesta rodada | %d/%d consolidadas' % (n, cons, len(g['ativos'])))


if __name__ == '__main__':
    preenche()
