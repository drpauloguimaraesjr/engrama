# -*- coding: utf-8 -*-
"""Atribui o NÍVEL DE EVIDÊNCIA a cada ficha consolidada.

A régua é a mesma para todos: o que existe PARA A VIA PARENTERAL, em humanos.
Um ensaio de fase III com desfecho negativo continua sendo fase III — e vale
mais como aula do que um positivo pequeno. Por isso positivo e negativo são
níveis separados, não o mesmo nível com uma ressalva.

Ordem de força didática (é a ordem em que aparecem na página):
  f3+   fase III positivo por via parenteral
  f3-   ensaio de porte NEGATIVO — a aula mais valiosa que existe
  ecr   ECR humano pequeno, piloto ou heterogêneo
  guia  diretriz/consenso onde o ECR não existe ou é ineticável
  obs   série de casos, revisão de casos, uso consagrado sem ECR moderno
  pre   só pré-clínico (animal/in vitro) ou só via oral
  zero  nada por via parenteral em humanos
  nao   ficha existe para DESACONSELHAR
"""
import io, json, re, unicodedata

ARQ = "_injetaveis_ativos.json"


def norm(s):
    s = unicodedata.normalize('NFD', s or '')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


# nome normalizado → (nivel, justificativa curta que aparece na ficha)
N = {
 # ── ANTIOXIDANTES ────────────────────────────────────────────
 'acido lipoico': ('f3+', 'ALADIN I, ALADIN III, SYDNEY, NATHAN II — meta-análise Ziegler 2004, '
                          'n=1.258, 600 mg/dia EV × 3 semanas, desfecho positivo em TSS e NIS.'),
 'acido alfa lipoico': ('f3+', 'ALADIN I, ALADIN III, SYDNEY, NATHAN II — meta-análise Ziegler 2004, '
                               'n=1.258, EV, positivo.'),
 'acido alfa lipoico 300mg 30 cap gastrorresisentes': (
     'pre', 'Apresentação ORAL. Os ensaios de fase III do ativo são endovenosos; '
            'as meta-análises da via oral mostram efeito menor e heterogêneo.'),
 'nac n acetil cisteina': ('f3+', 'Regime EV de 21 h no paracetamol é padrão de cuidado com bula. '
                                  'Fora dessa indicação (nefroproteção), PRESERVE n=5.177 foi negativo.'),
 'n acetil cisteina': ('f3+', 'Padrão de cuidado no paracetamol, com bula FDA.'),
 'edta sodico': ('f3-', 'TACT (JAMA 2013, n=1.708) positivo → TACT2 (JAMA 2024, n≈1.000) NÃO replicou: '
                        'chumbo −60% e nenhum desfecho cardiovascular. A indicação CV não se sustenta.'),
 'edta de sodio': ('f3-', 'TACT2 (JAMA 2024) negativo em todos os desfechos.'),
 'l glutathion': ('ecr', 'Único ECR publicado (Hauser 2009, Mov Disord) tem n=21 e foi NEGATIVO no '
                         'desfecho primário. Piloto sem poder para excluir efeito pequeno.'),
 'edta calcico': ('obs', 'Indicação clássica com bula e recomendação CDC/AAP, firmada por décadas de '
                         'uso — não por ECR moderno de desfecho duro.'),
 'dmps': ('pre', 'Funciona em modelo animal e tem farmacologia favorável (não redistribui mercúrio ao '
                 'SNC), mas NÃO há ECR duplo-cego em humanos, nem agudo nem crônico.'),
 'msm metilsulfonilmetano': ('pre', 'Toda a base humana é ORAL. Por via injetável, as alegações vêm de '
                                    'documento de patente — não de literatura revisada por pares.'),
 'msm': ('pre', 'Base humana oral; sem ensaio parenteral.'),
 'dmso dimetilsulfoxido': ('nao', 'A bula do RIMSO-50 diz NOT FOR INTRAMUSCULAR OR INTRAVENOUS INJECTION. '
                                  'Em dose alta EV: arritmia fatal, hemorragia alveolar, leucoencefalopatia.'),
 'dmso': ('nao', 'Aprovado só por via intravesical; a bula veda uso IV/IM.'),
 'peroxido de hidrogenio': ('nao', 'Sem indicação aprovada em qualquer agência. Óbito forense por embolia '
                                   'gasosa coronariana e cerebral. Ficha existe para desaconselhar.'),
 'catalase': ('zero', 'Sem literatura clínica humana parenteral. Proteína de 240 kDa: meia-vida curta, '
                      'imunogênica, não penetra a célula.'),
 'nanomicelas de curcuminoides': ('pre', 'Injetável em fase pré-clínica: in vitro e modelo animal. '
                                         'A literatura humana de micela é ORAL e mede biodisponibilidade.'),
 'curcumina': ('pre', 'Humano só por via oral; parenteral em desenvolvimento.'),
 'nanomicelas de quercetina': ('pre', 'Sem ensaio humano parenteral.'),
 'nanomicelas de resveratrol': ('pre', 'Injetável testado in vitro contra linhagens tumorais; sem humano.'),
 'nanomicelas de luteolina': ('pre', 'Sem ensaio humano parenteral.'),
 'nanomicelas de baicalina': ('pre', 'Sem ensaio humano parenteral.'),
 'nanomicelas de troxerrutina': ('pre', 'Sem ensaio humano parenteral.'),
 'nanomicelas de coenzima q10': ('pre', 'O dado do próprio acervo (Vitetta 2018) mostra a formulação '
                                        'LIPOSSOMAL com a PIOR biodisponibilidade das três testadas. Sem ensaio EV.'),
 'nanomicelas de tocoferois': ('nao', 'E-Ferol (1984): 39 óbitos de prematuros. A toxicidade era do '
                                      'polissorbato do veículo, não da vitamina. Lição para toda a classe.'),

 # ── COMPLEXO B ───────────────────────────────────────────────
 'vitamina b1 tiamina hcl': ('guia', 'EFNS 2010 recomenda 200 mg 3×/dia EV em Nível C. Não há — e não '
                                     'haverá — ECR: a diretriz registra que ensaio controlado em doença '
                                     'com alta mortalidade e terapia estabelecida é ineticável.'),
 'coenzimaticos vit b1 tiamina hcl': ('guia', 'EFNS 2010, Nível C. ECR ineticável nesta indicação.'),
 'vitamina b1': ('guia', 'EFNS 2010, Nível C, 200 mg 3×/dia EV. Smith 2021 revisou n=138 sem ECR.'),
 'complexo b com b1': ('guia', 'Segue a régua da tiamina, mas a fração de B1 do complexo não alcança a '
                               'dose da diretriz.'),
 'complexo b sem b1': ('guia', 'Reposição. O risco desta apresentação é de omissão, não de dose.'),

 # ── VITAMINA C ───────────────────────────────────────────────
 'vitamina c acido ascorbico': ('f3-', 'CITRIS-ALI, VITAMINS e LOVIT — ensaios de porte em sepse, todos '
                                       'NEGATIVOS, o LOVIT com sinal de dano. Em oncologia só há fase I/II. '
                                       'A farmacocinética de Padayatty 2004 sustenta a VIA, não o desfecho.'),
 'ascorbato de sodio': ('f3-', 'CITRIS-ALI, VITAMINS e LOVIT negativos em sepse. Oncologia em fase I/II.'),
 'vit c acido ascorbico': ('obs', '250 mg IM é dose de REPOSIÇÃO, não farmacológica — não entra na faixa '
                                  'discutida em oncologia. Sem ensaio de desfecho para esta apresentação.'),

 # ── MINERAIS ─────────────────────────────────────────────────
 'sulfato de magnesio': ('f3+', 'Magpie Trial (Lancet 2002, n=10.141): sulfato de magnésio EV reduziu à '
                                'metade o risco de eclâmpsia. É um dos fase III parenterais mais sólidos '
                                'da medicina. Vale para a indicação obstétrica e para torsades — não para '
                                '"modulação".'),
 'magnesio': ('f3+', 'Magpie Trial (Lancet 2002, n=10.141) na eclâmpsia. A força é da indicação obstétrica.'),
 'gluconato de calcio': ('obs', 'Padrão de cuidado em hipercalemia e hipocalcemia sintomática, firmado por '
                                'uso e bula — sem ECR moderno de desfecho.'),

 # ── ANESTÉSICOS & ADJUVANTES ─────────────────────────────────
 'lidocaina hci': ('obs', 'Anestésico local com registro há décadas; uso consagrado com bula.'),
 'lidocaina hcl': ('obs', 'Anestésico local com registro há décadas; uso consagrado com bula.'),
 'lidocaina cloridrato': ('obs', 'Anestésico local com registro há décadas; uso consagrado com bula.'),
 'lidocaina hci 1%': ('obs', 'Anestésico local com registro; uso consagrado com bula.'),
 'lidocaina 2%': ('obs', 'Anestésico local com registro; uso consagrado com bula.'),
 'dextrose': ('ecr', 'Proloterapia com dextrose tem ECRs, mas pequenos, heterogêneos em concentração, '
                     'volume e protocolo — sem ensaio de porte que padronize a técnica.'),

 # ── correção de chave ────────────────────────────────────────
 'dmps acido dimercaptopropanosulfato': (
     'pre', 'Funciona em modelo animal e não redistribui mercúrio ao SNC (vantagem sobre o BAL), mas '
            'NÃO há ECR duplo-cego em humanos, nem na intoxicação aguda nem na crônica.'),
}

ROT = {
 'f3+':  ('fase III +',  '#2f7d4f'),
 'f3-':  ('fase III −', '#c2453a'),
 'ecr':  ('ECR pequeno', '#2f6f8f'),
 'guia': ('diretriz',    '#a06a2c'),
 'obs':  ('uso consagrado', '#7a6a52'),
 'pre':  ('pré-clínico', '#8a8a80'),
 'zero': ('sem dado parenteral', '#a7a69f'),
 'nao':  ('desaconselhado', '#8c2f26'),
}


def aplica():
    with io.open(ARQ, encoding='utf-8') as fh:
        j = json.load(fh)
    n = 0
    faltam = []
    for g in j['grupos']:
        for a in g['ativos']:
            if a['status'] != 'consolidado':
                a.pop('nivel', None)
                a.pop('nivel_nota', None)
                continue
            v = N.get(norm(a['nome']))
            if not v:
                faltam.append('%s / %s' % (g['id'], a['nome']))
                continue
            a['nivel'], a['nivel_nota'] = v
            n += 1
    with io.open(ARQ, 'w', encoding='utf-8') as fh:
        json.dump(j, fh, ensure_ascii=False, indent=1)

    cnt = {}
    for g in j['grupos']:
        for a in g['ativos']:
            if a.get('nivel'):
                cnt[a['nivel']] = cnt.get(a['nivel'], 0) + 1
    print('%d fichas classificadas' % n)
    for k in ('f3+', 'f3-', 'ecr', 'guia', 'obs', 'pre', 'zero', 'nao'):
        if cnt.get(k):
            print('  %-5s %-22s %d' % (k, ROT[k][0], cnt[k]))
    if faltam:
        print('\nSEM NÍVEL (consolidadas em sessões anteriores, a revisar): %d' % len(faltam))
        for f in faltam:
            print('   ', f)


if __name__ == '__main__':
    aplica()
