# -*- coding: utf-8 -*-
"""Ácido alfa-lipoico — 2ª rodada, a partir da pasta que o Dr. Paulo montou em
"G:\\Meu Drive\\dev\\artigos acido alfa lipoico" (15 PDFs + nota do Consensus).

Corrige DOIS pontos da rodada anterior:
  1. Não existe produto ALA parenteral aprovado por FDA ou EMA.
  2. Faltava o dado de segurança agregado (Fogacci 2020, 71 estudos, n=4.749).
"""
import io, json, re, unicodedata

ARQ = "_injetaveis_ativos.json"


def norm(s):
    s = unicodedata.normalize('NFD', s or '')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


ART = [
    "Ziegler D, Nowak H, Kempler P, Vargha P, Low PA. Treatment of symptomatic diabetic polyneuropathy "
    "with the antioxidant alpha-lipoic acid: a meta-analysis. Diabet Med. 2004;21(2):114-21. PMID 14984445 "
    "— 4 ECRs (ALADIN I, ALADIN III, SYDNEY, NATHAN II), n=1.258, 600 mg/dia EV × 3 semanas.",
    "Carnib BL et al. Therapeutic applications of alpha-lipoic acid: a review of clinical and preclinical "
    "evidence (1998-2024). Biomed Pharmacother. 2025;191:118480. doi:10.1016/j.biopha.2025.118480 — "
    "revisão focada na VIA INJETÁVEL: biodisponibilidade superior, mas ensaios humanos com formulação "
    "injetável permanecem escassos.",
    "Fogacci F et al. Safety evaluation of α-lipoic acid supplementation: a systematic review and "
    "meta-analysis of randomized placebo-controlled clinical studies. Antioxidants. 2020;9(10):1011. "
    "doi:10.3390/antiox9101011 — 71 estudos, 4.749 sujeitos, sem aumento de eventos adversos.",
    "Yunusoğlu O, Koyuncu E. Alpha-lipoic acid in pharmaceutical development. Prospects Pharm Sci. 2025. "
    "doi:10.56782/pps.456 — biodisponibilidade oral ~30%; SEM produto parenteral aprovado por FDA/EMA.",
    "Salinas AV et al. Effectiveness of alpha lipoic acid supplementation on biochemical, clinical and "
    "inflammatory parameters in diabetic polyneuropathy. Diabetes Metab Syndr. 2026;20(2):103374. "
    "doi:10.1016/j.dsx.2026.103374",
    "Hsieh RY, Huang IC, Chen C, Sung JY. Effects of oral alpha-lipoic acid treatment on diabetic "
    "polyneuropathy: a meta-analysis and systematic review. Nutrients. 2023;15(16):3634.",
    "Nguyen NH, Takemoto JK. A case for alpha-lipoic acid as an alternative treatment for diabetic "
    "polyneuropathy. J Pharm Pharm Sci. 2018;21(1s):177s-191s.",
    "Foster TS. Efficacy and safety of α-lipoic acid supplementation in the treatment of symptomatic "
    "diabetic neuropathy. Diabetes Educ. 2007;33(1):111-17. doi:10.1177/0145721706297450",
    "Mijnhout GS et al. Alpha lipoic acid for symptomatic peripheral neuropathy in patients with "
    "diabetes: a meta-analysis of RCTs. Int J Endocrinol. 2012;2012:456279.",
]

MEC = (
    "Ditiol de 8 carbonos, cofator da piruvato-desidrogenase e da alfa-cetoglutarato-desidrogenase. "
    "Anfipático — age em fase aquosa e lipídica, o que o distingue dos demais antioxidantes desta classe. "
    "Regenera glutationa, vitamina C e vitamina E; quela metais de transição. "
    "Em dose farmacológica aumenta o fluxo sanguíneo endoneural e a velocidade de condução — o racional "
    "mecanístico na polineuropatia diabética."
)

IND = (
    "Polineuropatia diabética sintomática — única indicação com ensaio de fase III por via EV. "
    "Todo o resto (hepatopatia, 'detox', antienvelhecimento, performance, fertilidade) é extrapolação "
    "ou literatura preliminar."
)

EVID = (
    "1) O QUE ESTÁ FIRME. Ziegler 2004 (Diabet Med), meta-análise de 4 ECRs duplo-cegos "
    "placebo-controlados — ALADIN I, ALADIN III, SYDNEY, NATHAN II —, n=1.258 (716 ALA / 542 placebo). "
    "600 mg/dia EV por 3 semanas melhorou de forma clinicamente relevante os sintomas positivos "
    "(TSS — Total Symptom Score no pé, diário) e os déficits ao exame (NIS — Neuropathy Impairment Score). "
    "Os ensaios clássicos testaram 100 a 1.200 mg, 4–5 dias por semana, por 3 semanas; a significância "
    "apareceu nos braços de 600 e 1.200 mg, sem ganho adicional do 1.200 sobre o 600 e com mais efeito "
    "adverso. 600 mg/dia é o patamar. "
    "\n\n2) A NUANCE QUE QUASE SEMPRE SE PERDE. Carnib 2025 (Biomed Pharmacother), revisão sistemática "
    "focada especificamente na VIA INJETÁVEL, conclui que faltam ensaios clínicos padronizados com "
    "formulações parenterais em humanos, com a maior parte do dado de eficácia injetável vindo de "
    "modelo animal. Isso NÃO contradiz os ALADIN/SYDNEY — aqueles foram, sim, EV e em humanos. "
    "A distinção é outra: existe evidência de fase III para o ATIVO por via EV, e não existe evidência "
    "para as FORMULAÇÕES injetáveis modernas que se desenvolvem hoje. São afirmações diferentes e as "
    "duas são verdadeiras. "
    "\n\n3) O QUE SEGUE INCONCLUSIVO, mesmo com via parenteral: efeito sobre condução nervosa e sobre "
    "controle glicêmico de longo prazo (Salinas 2026; Hsieh 2023). Melhora sintoma; não está demonstrado "
    "que muda a história natural da neuropatia. "
    "\n\n4) VIA ORAL: biodisponibilidade ~30%, por clearance pré-sistêmico e metabolismo de primeira "
    "passagem — é o que justifica o interesse pela via parenteral. Mas NÃO HÁ estudo comparativo direto "
    "oral × EV em humanos (Yunusoğlu 2025). O argumento da via aqui é farmacocinético e plausível, "
    "não demonstrado por desfecho — diferente da tiamina, onde é mecanístico e fechado."
)

DOSES = (
    "600 mg/dia EV, diluído, por 3 semanas — posologia dos ensaios, não extrapolação. "
    "Nos protocolos clássicos: 4–5 dias por semana. "
    "1.200 mg não superou 600 mg e produziu mais efeito adverso. "
    "Infundir protegido da luz (fotossensível). "
    "Sequencial EV → oral mostrou tendência de manutenção do ganho no NIS, com significância marginal."
)

COMPL = (
    "Segurança bem documentada em agregado: Fogacci 2020 (Antioxidants), meta-análise de 71 estudos "
    "placebo-controlados com 4.749 sujeitos — SEM aumento de eventos adversos emergentes do tratamento "
    "em nenhum subgrupo, incluindo diabéticos, renais e neurológicos. É um dos melhores dados de "
    "segurança de toda a classe. "
    "\nNáusea dose-dependente é o mais frequente. "
    "\nRISCO REAL E SUBVALORIZADO: HIPOGLICEMIA — melhora a captação de glicose e pode exigir ajuste de "
    "insulina ou secretagogo. Descrita síndrome autoimune de insulina (anticorpo anti-insulina, "
    "hipoglicemia grave), com predomínio em portadores de HLA-DRB1*04:06 — relevante em população de "
    "origem asiática. "
    "\nDeficiência de tiamina agrava: repor B1 antes em etilista ou desnutrido."
)

REG = (
    "PONTO REGULATÓRIO DECISIVO: não existe medicamento de ácido alfa-lipoico aprovado pelo FDA ou pela "
    "EMA para uso PARENTERAL (Yunusoğlu 2025) — as formulações injetáveis seguem em desenvolvimento "
    "farmacêutico. Consequência direta: toda ALA endovenosa usada no Brasil é preparação magistral, "
    "e portanto está integralmente sujeita à RDC 67/2007 e à Nota Técnica 172/2025 da ANVISA — "
    "manipulação sob demanda, prescrição individualizada, proibição de estoque, aplicação supervisionada. "
    "Isto precisa estar no consentimento: o paciente deve saber que recebe preparação magistral de um "
    "ativo sem registro parenteral, e não um medicamento industrializado aprovado."
)

FICHA = dict(mecanismo=MEC, indicacoes=IND, evidencia=EVID, doses=DOSES,
             complicacoes=COMPL, regulatorio=REG, artigos=ART)

ORAL = dict(
    mecanismo="Mesmo ácido alfa-lipoico das apresentações injetáveis — ver a ficha de Ácido Lipoico (EV).",
    indicacoes=("ATENÇÃO — ESTE ITEM NÃO É INJETÁVEL. É cápsula gastrorresistente de 300 mg, via oral. "
                "Entrou no catálogo junto com os injetáveis e por isso está nesta classe."),
    evidencia=("Os ensaios-âncora de 600 mg (ALADIN I, ALADIN III, SYDNEY, NATHAN II) são ENDOVENOSOS, "
               "3 semanas. As meta-análises da via oral (Hsieh 2023; Salinas 2026) mostram efeito menor e "
               "mais heterogêneo. Citar o resultado dos ensaios EV para justificar a cápsula é erro de "
               "leitura — e é comum. "
               "O revestimento gastrorresistente existe porque o ALA é instável em pH ácido; ainda assim "
               "a biodisponibilidade oral fica em ~30%, por clearance pré-sistêmico e primeira passagem, "
               "e cai com alimento."),
    doses=("Oral: 600 mg/dia é a dose mais estudada; em jejum, porque alimento reduz a absorção. "
           "300 mg é meia-dose — dois comprimidos para chegar ao patamar dos ensaios."),
    complicacoes=("Náusea e desconforto epigástrico. Hipoglicemia — mesmo alerta da forma EV, com ajuste "
                  "de insulina ou secretagogo. Repor tiamina antes em etilista ou desnutrido. "
                  "Segurança agregada favorável (Fogacci 2020: 71 estudos, n=4.749)."),
    artigos=ART)

MAPA = {
    'acido lipoico': FICHA,
    'acido alfa lipoico': FICHA,
    'acido alfa lipoico 300mg 30 cap gastrorresisentes': ORAL,
}


def preenche():
    with io.open(ARQ, encoding='utf-8') as fh:
        j = json.load(fh)
    g = next(x for x in j['grupos'] if x['id'] == 'antiox')
    n = 0
    for a in g['ativos']:
        cont = MAPA.get(norm(a['nome']))     # igualdade exata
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
    print('antiox: %d fichas reescritas | %d/%d consolidadas' % (n, cons, len(g['ativos'])))


if __name__ == '__main__':
    preenche()
