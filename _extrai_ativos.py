# -*- coding: utf-8 -*-
"""Extrai os ATIVOS injetáveis dos catálogos e monta a estrutura por classe.

Fonte: catálogos Essentia (178 fórmulas) e Tabela Ortomolecular (Bioquímica Estéreis).
Saída: _injetaveis_ativos.json — cada ativo é uma ficha-stub aguardando pesquisa.
"""
import io, re, json, os, unicodedata
from collections import OrderedDict

BASE = r'C:\Users\paulo\Downloads\Telegram Desktop'
F_ESS = os.path.join(BASE, 'Essentia Injetáveis - Catálogo Completo.md')
F_ORT = os.path.join(BASE, 'Tabela Ortomolecular - Catálogo Completo.md')

def norm(s):
    s = unicodedata.normalize('NFD', s or '')
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()

# ══════════════════ TAXONOMIA ══════════════════
# (id, nome do grupo, [padrões regex que identificam o ativo])
GRUPOS = [
 # ---- Vitaminas ----
 ('vit-b', 'Complexo B &amp; vitaminas hidrossolúveis', [
   r'\bvitamina b', r'tiamina', r'riboflavina', r'niacin|nicotinamida', r'pantoten|pantenol',
   r'piridoxina', r'biotina', r'acido folico|folato', r'cobalamina', r'\bb12\b', r'complexo b',
   r'\bnadh\b', r'\bnmn\b', r'\bnad\+']),
 ('vit-c', 'Vitamina C &amp; derivados', [r'vitamina c', r'ascorb']),
 ('vit-lipo', 'Vitaminas lipossolúveis (A, D, E, K)', [
   r'vitamina [adek]\b', r'colecalciferol', r'retinol', r'tocoferol|tocotrienol',
   r'menadiona', r'\bk2\b|mk-?7', r'\badek\b', r'geranilgeraniol']),
 # ---- Minerais ----
 ('minerais', 'Minerais &amp; oligoelementos', [
   r'magnesio', r'\bzinco\b', r'selenio', r'\bcobre\b', r'manganes', r'\bcromo\b',
   r'\bboro\b', r'vanadio', r'\bcalcio\b', r'\bferro\b|ferrica|ferrico|derisomaltose|carboximaltose',
   r'potassio', r'\bsodio\b.*cloreto|cloreto de sodio', r'oligoelement', r'\biodo\b|lugol',
   r'bicarbonato de sodio', r'\bfosfato\b']),
 # ---- Aminoácidos ----
 ('aa-ramificados', 'Aminoácidos ramificados &amp; HMB', [r'\bbcaa', r'l-?leucina', r'l-?isoleucina', r'l-?valina', r'\bhmb\b']),
 ('aa-outros', 'Outros aminoácidos &amp; derivados', [
   r'l-?carnitina|acetil.*carnitina', r'l-?arginina', r'l-?citrulina', r'l-?glutamina|alanil glutamina',
   r'l-?glicina|^glicina', r'l-?lisina', r'l-?metionina', r'l-?prolina', r'l-?taurina|taurato',
   r'l-?tirosina', r'l-?triptofano|5-?oh-?triptofano', r'l-?fenilalanina', r'l-?treonina',
   r'l-?ornitina', r'l-?serina|^serina', r'l-?theanina|teanina', r'aminoacido',
   r'\bcarnosina\b', r'beta-?alanina', r'\bcreatina\b', r'\bgaba\b', r'\bbaiba\b',
   r'acido aspartico', r'\bsame\b|s-?adenosil', r'betaina', r'\bcolina\b|fosfatidilcolina']),
 # ---- Antioxidantes / mitocondriais ----
 ('mito', 'Mitocondriais &amp; energéticos', [
   r'\batp\b|adenosina trifosfato', r'coenzima q|ubiquinol', r'\bpqq\b|pirroloquinolina',
   r'd-?ribose', r'acido malico', r'\bdca\b|dicloroacetato', r'azul de metileno', r'succinato']),
 ('antiox', 'Antioxidantes &amp; detox', [
   r'glutation|glutathion', r'acido (alfa )?lipoico|acido tioctico', r'n-?acetil-?cisteina|\bnac\b',
   r'\bmsm\b|metilsulfonil', r'curcumina', r'resveratrol', r'catalase', r'\bsod\b|superoxido dismutase',
   r'peroxido de hidrogenio', r'\bdmso\b', r'\bedta\b', r'quelacao', r'silimarina', r'\bpicnogenol|pycnogenol']),
 # ---- Neuro ----
 ('neuro', 'Neuro &amp; cognição', [
   r'alfa-?gpc|glicerilfosfatidilcolina', r'\bdmae\b', r'piracetam', r'citicolina|\bcdp\b',
   r'melatonina', r'\bocitocina\b|oxitocina', r'pinetonina', r'fosfatidilserina', r'vimpocetina|vinpocetina', r'pentoxifilina']),
 # ---- Estimulantes / performance ----
 ('perf', 'Estimulantes &amp; performance', [
   r'cafeina', r'teacrina|teacrine', r'\bmorusil|morosil', r'\bteacrina\b', r'oxido nitrico',
   r'sinefrina', r'\bzma\b', r'\bcrisina\b', r'tribulus', r'ioimbina|yohimb', r'citrus sinensis|moro']),
 # ---- Hormonal ----
 ('androgenos', 'Androgênios &amp; anabólicos', [
   r'testosterona', r'nandrolona', r'boldenona', r'estanozolol', r'oximetolona',
   r'trembolona', r'drostanolona', r'metenolona', r'\bsarm']),
 ('mod-horm', 'Moduladores hormonais', [
   r'anastrozol', r'letrozol', r'exemestano', r'tamoxifeno', r'clomifeno', r'raloxifeno',
   r'finasterida', r'dutasterida', r'espironolactona', r'furosemida']),
 ('gonado', 'Gonadotrofinas &amp; fertilidade', [r'\bhcg\b|gonadotrof', r'\bhmg\b|menotropina', r'\bfsh\b', r'\blh\b']),
 ('hormonios', 'Outros hormônios', [
   r'progesterona', r'estradiol|estriol', r'\bdhea\b', r'pregnenolona', r'hidrocortisona|cortisol',
   r'\bt3\b|liotironina', r'\bt4\b|levotiroxina', r'insulina', r'somatropina|\bgh\b',
   r'\bigf-?1\b', r'melanotan|afamelanotida', r'pt-?141|bremelanotida']),
 ('incretinas', 'Incretinas (GLP-1 / GIP)', [
   r'semaglutida', r'tirzepatida', r'liraglutida', r'dulaglutida', r'retatrutida', r'exenatida']),
 ('peptideos', 'Peptídeos', [
   r'bpc-?157', r'tb-?500|timosina', r'ghk-?cu', r'ipamorelina', r'cjc-?1295', r'sermorelina',
   r'hexarelina', r'tesamorelina', r'\bghrp', r'follistatina', r'peptide?o', r'timomodulina',
   r'epitalon', r'\bara-?290\b']),
 # ---- Anestésicos / adjuvantes ----
 ('anest', 'Anestésicos &amp; adjuvantes', [
   r'lidocaina', r'procaina', r'bupivacaina', r'ropivacaina', r'prilocaina', r'tetracaina',
   r'mepivacaina', r'\bagua para injet|agua bidest', r'soro fisiologico|cloreto de sodio 0,9',
   r'ringer', r'glicosad|dextrose|^glicose', r'\bveiculo\b']),
 # ---- Osteoarticular / estética ----
 ('osteo', 'Osteoarticular &amp; tecido conectivo', [
   r'triancinolona|acetonido', r'colchicina', r'condroitina', r'glucosamina',
   r'acido hialuronico|hialuronato', r'colageno', r'\bpdrn\b|polidesoxirribo', r'silicio organico']),
 ('estetica', 'Estética &amp; dermatológicos injetáveis', [
   r'acido kojico', r'minoxidil', r'\btgp-?2\b', r'acido tranexamico', r'benzopirona|cumarina',
   r'desoxicolato|acido desoxicolico', r'fosfatidilcolina.*desoxi', r'hialuronidase',
   r'toxina botulinica', r'\bdmae\b.*derm', r'biotina.*derm', r'organic silicium']),
 # ---- Outros ----
 ('imuno', 'Imunomodulação', [r'timomodulina', r'\bgcmaf\b', r'transfer factor', r'imunomodul']),
 ('diversos', 'Diversos &amp; a classificar', []),
]

# ══════════════════ EXTRAÇÃO ══════════════════
def linhas_tabela(caminho):
    out = []
    for ln in io.open(caminho, encoding='utf-8', errors='replace'):
        if not ln.startswith('|'): continue
        cels = [c.strip() for c in ln.strip().strip('|').split('|')]
        if len(cels) < 2: continue
        if set(''.join(cels)) <= set('-: '): continue
        if norm(cels[0]) in ('codigo', '#') or norm(cels[1]) == 'produto': continue
        out.append(cels)
    return out

achados = OrderedDict()   # nome_ativo -> {vias:set, apres:set, fonte:set}

def registra(nome, vias='', apres='', fonte=''):
    nome = re.sub(r'\s+', ' ', nome).strip(' -–—.')
    if not nome or len(nome) < 3: return
    k = norm(nome)
    if k not in achados:
        achados[k] = {'nome': nome, 'vias': set(), 'apres': set(), 'fonte': set()}
    if vias: achados[k]['vias'].add(vias.strip())
    if apres: achados[k]['apres'].add(apres.strip())
    if fonte: achados[k]['fonte'].add(fonte)

# --- Essentia: "| 01 | Fórmula | Vias | Apresentação | Valor |"
for cels in linhas_tabela(F_ESS):
    if len(cels) < 3: continue
    formula, vias = cels[1], cels[2]
    if not re.match(r'^\d', cels[0] or ''): continue
    # separa componentes de fórmulas compostas
    partes = re.split(r'\s\+\s', formula)
    for p in partes:
        # remove concentração/dose para virar nome de ativo
        nome = re.sub(r'\(\s*[\d,\.]+\s*%\s*\)', '', p)
        nome = re.sub(r'[\d,\.]+\s*(mg|mcg|g|UI|ml|mL)\b.*$', '', nome)
        nome = re.sub(r'[–-]\s*ve[ií]culo.*$', '', nome, flags=re.I)
        nome = re.sub(r'/\s*\d+\s*mL.*$', '', nome)
        registra(nome, vias, p.strip(), 'Essentia')

# --- Ortomolecular: seção "Bioquímica Estéreis" traz os ativos isolados
dentro = False
for ln in io.open(F_ORT, encoding='utf-8', errors='replace'):
    if ln.startswith('## '):
        dentro = 'bioquimica esterei' in norm(ln)
        continue
    if not dentro or not ln.startswith('|'): continue
    cels = [c.strip() for c in ln.strip().strip('|').split('|')]
    if len(cels) < 2 or set(''.join(cels)) <= set('-: '): continue
    if norm(cels[0]) == 'codigo': continue
    nome = cels[1]
    if not nome or nome.lower().startswith('cód'): continue
    # descarta formas orais/tópicas dessa seção
    apres = cels[2] if len(cels) > 2 else ''
    if re.search(r'c[áa]psula|pastilha|sach[êe]|creme|gotas|spray|comprimid|bombom|unidades|prote(tor|cao)|capa', norm(nome + ' ' + apres)):
        continue
    if re.search(r'agulha|seringa|c[âa]nula|bandagem|scalp', norm(nome)): continue
    nome = re.sub(r'\s*-\s*\d+\s*m[lL].*$', '', nome)
    registra(nome, '', apres, 'Ortomolecular')

# ══════════════════ AGRUPAMENTO ══════════════════
def grupo_de(nome):
    n = norm(nome)
    n = n.replace(chr(8211),chr(45)).replace(chr(8212),chr(45))
    n = re.sub(r'\s*-\s*', '-', n)      # "L- Fenilalanina" -> "l-fenilalanina"
    n = re.sub(r'(?<=[a-z])\s+(?=[a-z])', lambda m: ' ', n)
    n2 = n.replace('-',' ')                 # tolera hifen ausente
    n3 = n.replace(' ','-')                 # tolera hifen presente
    # mapa explícito para nomes que fogem dos padrões gerais
    EXTRAS = [
      ('minerais',  ['silicio','silanetriol','citrato','acido citrico','^minerais']),
      ('antiox',    ['nanomicela','quercetina','luteolina','baicalina','troxerrutina','curcuminoid','dmps','dimercapto']),
      ('vit-lipo',  ['tocoferol','adek','urucum','vitamina dk2','vit e']),
      ('aa-outros', ['^taurina','hidroxitriptofano','inositol']),
      ('hormonios', ['tri-?iodotironina','^igf','bfgf','vegf']),
      ('anest',     ['dextrose','^glicose']),
      ('neuro',     ['vimpocetina','vinpocetina','pentoxifilina']),
      ('perf',      ['ioimbina','yohimb','citrus sinensis','moro']),
      ('mod-horm',  ['furosemida']),
      ('estetica',  ['minoxidil']),
    ]
    for gid, pads in EXTRAS:
        for p in pads:
            if re.search(p, n) or re.search(p, n2): return gid
    for gid, _, pads in GRUPOS:
        for p in pads:
            if re.search(p, n) or re.search(p, n2) or re.search(p, n3): return gid
    return 'diversos'

buckets = OrderedDict((gid, []) for gid, _, _ in GRUPOS)
for k, v in achados.items():
    gid = grupo_de(v['nome'])
    buckets[gid].append({
        'nome': v['nome'],
        'vias': ' / '.join(sorted(v['vias'])) if v['vias'] else '',
        'apresentacoes': sorted(v['apres'])[:4],
        'fonte': ' + '.join(sorted(v['fonte'])),
        'status': 'aguardando pesquisa',
        'mecanismo': '', 'indicacoes': '', 'evidencia': '', 'doses': '',
        'complicacoes': '', 'regulatorio': '', 'artigos': [], 'notas': ''
    })

SAIDA = {
  '_leiame': ('Ativos injetáveis extraídos dos catálogos Essentia e Ortomolecular. '
              'Cada ativo é uma ficha-stub: preencha mecanismo, indicacoes, evidencia, doses, '
              'complicacoes, regulatorio e artigos[] conforme a pesquisa avança. '
              'Mude status para "em pesquisa" ou "consolidado". '
              'Depois rode _gen_ativos.py para reconstruir a página.'),
  'grupos': [{'id': gid, 'nome': nome, 'ativos': buckets[gid]} for gid, nome, _ in GRUPOS]
}
json.dump(SAIDA, io.open('_injetaveis_ativos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

tot = sum(len(b) for b in buckets.values())
print('ativos extraídos:', tot, '\n')
for gid, nome, _ in GRUPOS:
    n = len(buckets[gid])
    if n: print('  %-16s %3d  %s' % (gid, n, re.sub(r'&amp;', '&', nome)))
print('\n--- os "diversos" (para eu reclassificar) ---')
for a in buckets['diversos'][:60]:
    print('   ', a['nome'][:64])
