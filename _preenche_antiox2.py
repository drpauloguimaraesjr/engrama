# -*- coding: utf-8 -*-
"""Fecha a classe Antioxidantes & detox: CoQ10, tocoferóis, catalase.
Corrige também a ficha da cápsula gastrorresistente de ALA, que na rodada
anterior recebeu por engano o conteúdo da forma injetável.
"""
import io, json, re, unicodedata

ARQ = "_injetaveis_ativos.json"


def norm(s):
    s = unicodedata.normalize('NFD', s or '')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


COQ10 = dict(
    mecanismo=(
        "Ubiquinona — transportador de elétrons entre os complexos I/II e III da cadeia respiratória e "
        "antioxidante lipofílico de membrana. Altamente hidrofóbica: é exatamente essa hidrofobicidade "
        "que cria o problema de formulação e o argumento para a micela."),
    indicacoes=(
        "Nenhuma indicação parenteral estabelecida. Por via ORAL há sinal em insuficiência cardíaca "
        "(Q-SYMBIO) e uso consolidado em miopatia mitocondrial e deficiência primária de CoQ10."),
    evidencia=(
        "O dado do próprio acervo do Dr. Paulo é o mais informativo aqui — e ele NÃO favorece a micela: "
        "Vitetta et al., J Funct Biomater 2018;9(4):73, n=11 adultos, desenho comparativo com washout de "
        "3 semanas entre formulações (ubiquinol cápsula, ubiquinona cápsula 150 mg, ubiquinona lipossomal "
        "40 mg/mL). Achado central: a absorção intestinal de CoQ10 é altamente variável e INDEPENDENTE da "
        "forma molecular administrada — e a formulação LIPOSSOMAL teve a PIOR resposta de "
        "biodisponibilidade das três. Os autores concluem que lipossoma não é veículo eficaz para "
        "administração oral/sublingual de CoQ10. "
        "Isso não refuta a via EV, que não foi testada — mas desmonta o argumento de que 'encapsular "
        "resolve'. Para via parenteral em humanos, não há ensaio."),
    doses=(
        "Sem posologia parenteral validada. Oral, nos ensaios: 100–300 mg/dia, com refeição gordurosa "
        "(a absorção depende de micela biliar)."),
    complicacoes=(
        "Oral: excelente tolerância; dispepsia leve. "
        "Parenteral: não caracterizada. Interação clinicamente relevante e frequentemente esquecida — "
        "CoQ10 tem estrutura análoga à vitamina K e pode ANTAGONIZAR varfarina, reduzindo o INR."),
    artigos=[
        "Vitetta L, Leong A, Zhou J, Dal Forno S, Hall S, Rutolo D. The plasma bioavailability of coenzyme "
        "Q10 absorbed from the gut and the oral mucosa. J Funct Biomater. 2018;9(4):73 — n=11, absorção "
        "variável e independente da forma; lipossoma com a PIOR resposta. (Já no Drive.)",
    ])

TOCO = dict(
    mecanismo=(
        "Alfa-tocoferol — antioxidante lipofílico que interrompe a peroxidação lipídica de membrana "
        "doando hidrogênio ao radical peroxil. Lipossolúvel: exige veículo para uso parenteral, e o "
        "veículo é o ponto crítico desta ficha."),
    indicacoes=(
        "Nutrição parenteral — como componente de emulsão lipídica multivitamínica, em dose de reposição. "
        "Não há indicação para dose farmacológica isolada por via EV."),
    evidencia=(
        "A lição desta molécula é histórica e definitiva. E-FEROL, 1983–84: preparação EV de vitamina E "
        "lançada como suplemento nutricional e usada farmacologicamente para prevenir retinopatia da "
        "prematuridade. Provocou síndrome fatal em prematuros — ascite, hepatoesplenomegalia, icterícia "
        "colestática, azotemia e trombocitopenia — com relação dose-resposta acima de 20 U/kg/dia. "
        "Recall prioritário do FDA em abril de 1984, depois de mais de três dezenas de óbitos (39 na "
        "contagem mais citada). "
        "A CAUSA NÃO FOI A VITAMINA: a formulação continha 25 mg/mL de vitamina E, 9% de polissorbato 80 "
        "e 1% de polissorbato 20, e estudos toxicológicos reproduziram os efeitos com polissorbato "
        "isolado em dose alta. "
        "Consequência direta para esta classe inteira: em produto parenteral lipofílico, a toxicidade "
        "mora no VEÍCULO, não no princípio ativo. Vale para as nanomicelas todas."),
    doses=(
        "Reposição em nutrição parenteral, conforme a multivitamínica. "
        "Não existe dose farmacológica parenteral validada — e a tentativa histórica de estabelecer uma "
        "matou pacientes."),
    complicacoes=(
        "Síndrome do E-Ferol (colestase, ascite, trombocitopenia, azotemia) — atribuída ao polissorbato. "
        "Dose alta prolonga o tempo de protrombina por antagonismo com vitamina K: risco hemorrágico "
        "somado a anticoagulante. "
        "Sempre perguntar qual é o excipiente antes de infundir qualquer lipossolúvel."),
    artigos=[
        "Bove KE et al. Vasculopathic hepatotoxicity associated with E-Ferol syndrome in low-birth-weight "
        "infants. Ver também: Illness with fatalities in premature infants: association with an "
        "intravenous vitamin E preparation, E-Ferol. PMID 3763266.",
        "Alade SL et al. Polysorbate 80 and E-Ferol toxicity. Pediatrics. 1986. PMID 3960626 — "
        "efeitos reproduzidos pelo veículo.",
        "E-Ferol: what happened and what now? Pediatrics. 1984;74(6):1114.",
    ])

CATALASE = dict(
    mecanismo=(
        "Hemenzima tetramérica que decompõe peróxido de hidrogênio em água e oxigênio, com uma das "
        "maiores constantes catalíticas conhecidas. É proteína de ~240 kDa."),
    indicacoes=(
        "Nenhuma. Não há indicação clínica para catalase exógena parenteral em humanos."),
    evidencia=(
        "Deserto declarado. A literatura é de ciência básica, engenharia de nanocarreadores e modelo "
        "animal. Duas barreiras farmacológicas explicam por que não avançou: como proteína grande e "
        "estranha, tem meia-vida plasmática curtíssima e é imunogênica; e não penetra a célula, onde "
        "está o peróxido que se quer neutralizar. "
        "Registrar isso na ficha é o conteúdo — não há o que prescrever."),
    doses="Não se aplica. Sem posologia humana.",
    complicacoes=(
        "Não caracterizadas em humanos. Risco teórico previsível de proteína heteróloga: "
        "hipersensibilidade e formação de anticorpo neutralizante."),
    artigos=[
        "Sem literatura clínica humana por via parenteral recuperada na busca de 02/08/2026. "
        "Lacuna registrada deliberadamente.",
    ])

ALA_ORAL = dict(
    mecanismo=(
        "Mesmo ácido alfa-lipoico das apresentações injetáveis — ver a ficha de Ácido Lipoico (EV)."),
    indicacoes=(
        "ATENÇÃO — ESTE ITEM NÃO É INJETÁVEL. É cápsula gastrorresistente de 300 mg, via oral. "
        "Entrou no catálogo junto com os injetáveis e por isso está nesta classe."),
    evidencia=(
        "A distinção importa clinicamente: os ensaios-âncora de 600 mg (ALADIN I, ALADIN III, SYDNEY, "
        "NATHAN II) são ENDOVENOSOS, 3 semanas. As meta-análises da via ORAL mostram efeito menor e mais "
        "heterogêneo. Citar o resultado dos ensaios EV para justificar a cápsula é erro de leitura — "
        "e é um erro comum. "
        "O revestimento gastrorresistente existe porque o ALA é instável em pH ácido; ainda assim a "
        "biodisponibilidade oral fica em torno de 30% e cai com alimento."),
    doses=(
        "Oral: 600 mg/dia é a dose mais estudada; tomar em jejum (alimento reduz a absorção). "
        "300 mg é meia-dose — dois comprimidos para chegar ao patamar dos ensaios."),
    complicacoes=(
        "Náusea e desconforto epigástrico. Hipoglicemia — mesmo alerta da forma EV, com ajuste de "
        "insulina/secretagogo. Repor tiamina antes em etilista ou desnutrido."),
    artigos=[
        "Ziegler D et al. Diabet Med. 2004;21(2):114-21. PMID 14984445 — os ensaios-âncora são EV.",
        "Mijnhout GS et al. Int J Endocrinol. 2012;2012:456279 — via oral, efeito menor.",
    ])

MAPA = [
    ('nanomicelas de coenzima q10', COQ10),
    ('nanomicelas de tocoferois', TOCO),
    ('catalase', CATALASE),
    ('acido alfa lipoico 300mg', ALA_ORAL),
]


def preenche():
    with io.open(ARQ, encoding='utf-8') as fh:
        j = json.load(fh)
    g = next(x for x in j['grupos'] if x['id'] == 'antiox')
    n = 0
    for a in g['ativos']:
        nn = norm(a['nome'])
        for frag, cont in MAPA:
            if nn.startswith(frag):
                for k, v in cont.items():
                    a[k] = list(v) if isinstance(v, list) else v
                a['status'] = 'consolidado'
                n += 1
                print('  ·', a['nome'])
                break
    with io.open(ARQ, 'w', encoding='utf-8') as fh:
        json.dump(j, fh, ensure_ascii=False, indent=1)
    falta = [a['nome'] for a in g['ativos'] if a['status'] != 'consolidado']
    print('antiox: +%d nesta rodada | %d/%d consolidadas' %
          (n, len(g['ativos']) - len(falta), len(g['ativos'])))
    if falta:
        print('AINDA AGUARDANDO:', ' | '.join(falta))


if __name__ == '__main__':
    preenche()
