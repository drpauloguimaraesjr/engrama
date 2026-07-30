# -*- coding: utf-8 -*-
"""Distribui as 121 fichas já produzidas nos grupos de _injetaveis_grupos.json."""
import json, io, re

SRC = r'C:\Users\paulo\AppData\Local\Temp\claude\C--Users-paulo-medicina-do-esporte-livros-e-aulas-de-aprendizado\04132b9a-e4d9-4457-a67a-e509838c93bd\tasks\w7kxdz6j3.output'
R = json.load(io.open(SRC, encoding='utf-8'))['result']
G = json.load(io.open('_injetaveis_grupos.json', encoding='utf-8'))

# ── correções da verificação adversarial (as mesmas de antes) ──
COR = 0
def sub(cond, campo, de, para, regex=False):
    global COR
    for t in R['territorios']:
        for a in t['agentes']:
            if cond.lower() not in a['nome'].lower(): continue
            v = a.get(campo) or ''
            novo = re.sub(de, para, v) if regex else v.replace(de, para)
            if novo != v: a[campo] = novo; COR += 1

sub('BMAC','risco_anatomico', r'30[-–]45[°º]?\s*MEDIALMENTE|medialmente',
    'ANTEROLATERALMENTE (30-45° para LATERAL do plano sagital, mirando a espinha ilíaca ântero-inferior)', True)
sub('BMAC','tecnica', r'medialmente','anterolateralmente (nunca medial: aponta para a sacroilíaca)', True)
sub('dexametasona','regulatorio','e da FDA','')
sub('dexametasona','regulatorio','é a recomendação de segurança das sociedades de dor',
    'é adotado por sociedades de dor — a FDA (2014) exigiu advertência: a via peridural NÃO é aprovada nem teve segurança estabelecida')
sub('LP-PRP','risco_anatomico','não atravessar o coxim de Hoffa (dor persistente)',
    'o risco é depósito extracapsular ou no coxim suprapatelar; a punção do coxim de HOFFA é risco das vias INFRApatelares')
sub('SVF','risco_anatomico', r'nunca ultrapassar a f[áa]scia de Scarpa em dire[çc][ãa]o [àa] cavidade',
    'manter a cânula superficial à APONEUROSE MUSCULAR — é a perfuração dela e do peritônio que lesa alça', True)
sub('membro inferior','risco_anatomico', r'entre tibial anterior e EHL',
    'entre o EHL e o extensor longo dos dedos (lateral ao EHL); a via anteromedial é a segura', True)
sub('c[ée]lulas-tronco','regulatorio', r'WADA:?\s*permitido,? mas irrelevante\.?',
    'WADA: NÃO é automaticamente permitido — M3.2 (dopagem genética e celular) proíbe células com potencial ergogênico.', True)
sub('hMG','regulatorio', r'FSH isolado n[ãa]o consta como proibido na Lista',
    'FSH isolado não consta, MAS a menotropina (hMG) CONTÉM atividade de LH e recai na proibição S2.2.1 em homens', True)
sub('toxina botul[íi]nica tipo A \\(uso musculoesquel','tecnica', r'agulha 27[-–]30G',
    'agulha 27-30G x 13-25 mm nos superficiais; nos PROFUNDOS (piriforme, iliopsoas) agulha espinhal 22-25G x 50-90 mm com USG', True)
sub('triancinolona','regulatorio', r'washout (?:mais longo \()?(?:at[ée] )?(?:de )?[36]0[-–]?6?0? ?dias\)?',
    'WADA S9: proibido EM COMPETIÇÃO, inclusive intra-articular. Os 60 dias da tabela WADA são da acetonida INTRAMUSCULAR', True)

for t in R['territorios']:
    for a in t['agentes']:
        if a.get('regulatorio') and 'S2.2.4' in a['regulatorio']:
            a['regulatorio'] = a['regulatorio'].replace('S2.2.4','S2.2.3'); COR += 1
        n = a['nome'].lower()
        if any(k in n for k in ['igf-1','ipamorelina','cjc-1295','sermorelina','hexarelina','tesamorelina','somatropina']):
            if a.get('regulatorio') and '2.333' not in a['regulatorio']:
                a['regulatorio'] += ' CFM 2.333/2023 veda terapia hormonal com finalidade estética, de ganho de massa muscular ou de desempenho.'; COR += 1
        if 'desoxic' in n:
            a['regulatorio'] = ('Aprovado pelo FDA desde 2015 (Kybella) para gordura submentual. No Brasil, CONFIRMAR '
                'a situação atual na Consulta de Produtos da ANVISA antes de prescrever. Uso fora da região submentual '
                'é off-label. Fórmulas manipuladas de lipotrópicos com desoxicolato NÃO têm registro. WADA: não consta.'); COR += 1

# ── roteamento por palavra-chave (ordem importa: primeira que casar vence) ──
ROTAS = [
 ('vitaminas-hidro',  r'vitamina c|ácido ascórb|complexo b|tiamina|b1\b|riboflavina|b2\b|niacina|b3\b|pantoten|b5\b|piridoxina|b6\b|biotina|b7\b|folat|b9\b|cobalamina|b12|hidroxocobalamina|cianocobalamina'),
 ('vitaminas-lipo',   r'vitamina d|colecalciferol|vitamina a|retinol|vitamina e|tocoferol|vitamina k|fitomenadiona'),
 ('minerais',         r'magnésio|zinco|selênio|ferro|sacarato|carboximaltose|cobre|manganês|cromo|cálcio glucon|fosfato de potáss|cloreto de'),
 ('aminoacidos',      r'aminoácid|taurina|arginina|glutamina|glicina|carnitina|bcaa|ornitina'),
 ('antioxidantes',    r'glutation|alfa-lipoico|ácido tióctico|nad\+|nadh|coenzima q|resverat|ozôni'),
 ('veiculos',         r'soro fisiol|ringer|solução balancead|glicosad|água para injet|diluent|cristaloid'),
 ('lipotropicos',     r'lipotróp|metionina.*inositol|colina|desoxicól|deoxicól|fosfatidilcolin'),

 ('prp',              r'\bprp\b|plaquet|lr-prp|lp-prp|\bacp\b|fibrina rica'),
 ('celulares',        r'bmac|medula óssea|células?-tronco|mesenquim|\bsvf\b|lipogems|adipos.*microfrag|exossom.*ortop'),
 ('hialuronico',      r'hialurônico de|hylan|viscossuplement|durolane|synvisc|ostenil'),
 ('corticoides',      r'triancinolona|metilprednisolona|betametasona|dexametasona|hidrocortisona|corticoid'),
 ('anestesicos',      r'lidoca|bupivac|ropivac|mepivac|prilocaín|anestésico local'),
 ('proloterapia',     r'proloterap|dextrose hipertôn|esclerosant|polidocanol'),
 ('outros-orto',      r'\bpdrn\b|polidesoxirribo|colágeno injet|md-|ácido hialurônico.*tend|toxina.*musculoesquel|bloqueio'),
 ('vias-acesso',      r'via de acesso|vias de acesso|membro inferior|membro superior|critérios de ultras|acesso articular'),

 ('toxinas',          r'botul|onabotul|abobotul|incobotul|prabotul|daxibotul|botox|dysport|xeomin'),
 ('preenchedores',    r'preenched|filler|restylane|juvéderm|juvederm|belotero|teosyal|ácido hialurônico dérmic'),
 ('bioestimuladores', r'poli-l-lác|pll[ao]|sculptra|hidroxiapatita|radiesse|policaprolact|ellansé|pmma|metacrilato'),
 ('skinboosters',     r'skinbooster|revitaliz|profhilo|exossom|mesoterap|vitamin.*intraderm'),
 ('enzimas',          r'hialuronidase|colagenase|enzima'),
 ('corporal',         r'gordura localiz|celulite|submentual|corporal|glúte'),
 ('zonas-risco',      r'zona de risco|zonas de risco|anatomia vascular|glabela|artéria facial|artéria angular'),
 ('emergencias-est',  r'emergência.*preench|oclusão vascular|necrose|cegueira|amaurose|protocolo de resgate'),

 ('peptideos',        r'bpc-157|tb-500|timosina|ghk-cu|peptíde'),
 ('secretagogos',     r'ipamorelina|cjc-1295|sermorelina|hexarelina|tesamorelina|grelina|secretagog|ghrp'),
 ('gh-igf',           r'somatropina|hormônio do crescimento|\bgh\b|igf-1|mecaserm'),
 ('androgenos',       r'testosterona|cipionato|enantato|undecilato|nandrolona|boldenona|estanozolol|oximetolona|anaboliz|\bsarm'),
 ('gonadotrofinas',   r'gonadotrof|\bhcg\b|\bhmg\b|menotrop|\bfsh\b|\blh\b|menopur'),
 ('moduladores',      r'anastrozol|letrozol|exemestano|tamoxifeno|clomifeno|raloxifeno|inibidor de aromat|serm'),
 ('incretinas',       r'semaglutida|tirzepatida|liraglutida|dulaglutida|retatrutida|glp-1|\bgip\b|incretin'),
 ('insulina',         r'insulina'),
 ('outros-horm',      r'melanotan|pt-141|bremelanot|oxitocina|hormônio'),

 ('anafilaxia',       r'anafilax|adrenalina|epinefrina|reação alérg|choque anafil'),
 ('materiais',        r'agulha|cânula|seringa|calibre'),
 ('usg',              r'ultrassom|ecoguiad|guiado por us'),
 ('assepsia',         r'assepsia|antissep|clorexidina|preparo da pele'),
 ('regulatorio',      r'regulatóri|resolução cfm|lista wada|anvisa'),
]

IDX = {}
for T in G['territorios']:
    for gr in T['grupos']:
        gr['itens'] = []
        IDX[gr['id']] = gr

# fallback por território de origem
FALLBACK = {
 'Ortobiológicos': 'outros-orto', 'Estética': 'corporal',
 'Soroterapia': 'veiculos', 'Peptídeos': 'outros-horm',
}
def fallback_de(nome_terr):
    for k, v in FALLBACK.items():
        if k.lower() in nome_terr.lower(): return v
    return 'outros-orto'

dist, naodist = 0, []
for T in R['territorios']:
    for a in T['agentes']:
        alvo = None
        texto = (a['nome'] + ' ' + a.get('classe','')).lower()
        for gid, pad in ROTAS:
            if re.search(pad, texto):
                alvo = gid; break
        if not alvo:
            alvo = fallback_de(T['territorio']); naodist.append(a['nome'])
        IDX[alvo]['itens'].append(a); dist += 1

json.dump(G, io.open('_injetaveis_grupos.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('correções aplicadas:', COR)
print('fichas distribuídas:', dist)
if naodist:
    print('\ncaíram no fallback (revisar o grupo depois):')
    for n in naodist[:15]: print('  -', n[:70])
print('\ndistribuição por grupo:')
for T in G['territorios']:
    for gr in T['grupos']:
        if gr['itens']: print('  %-22s %2d' % (gr['id'], len(gr['itens'])))
