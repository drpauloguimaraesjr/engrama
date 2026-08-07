# -*- coding: utf-8 -*-
"""Auditoria do ENGRAMA: JSON, links, contagens, órfãos e cobertura de ícones."""
import io, os, re, json, sys, glob

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ERROS, AVISOS = [], []

def erro(m):  ERROS.append(m)
def aviso(m): AVISOS.append(m)

print('=' * 62)
print(' 1. JSON')
print('=' * 62)
DADOS = {}
for f in sorted(glob.glob('_*.json')):
    try:
        DADOS[f] = json.load(io.open(f, encoding='utf-8'))
        print('  ok   %s' % f)
    except Exception as ex:
        erro('JSON inválido: %s — %s' % (f, ex))
        print('  ERRO %s — %s' % (f, ex))

print()
print('=' * 62)
print(' 2. LINKS INTERNOS')
print('=' * 62)
htmls = [f for f in os.listdir('.') if f.endswith('.html')]
existe = set(x.lower() for x in os.listdir('.'))
quebrados = {}
for h in htmls:
    s = io.open(h, encoding='utf-8', errors='replace').read()
    for href in set(re.findall(r'href="([^"#?:]+\.html)"', s)):
        alvo = href.lstrip('/').lower()
        if alvo not in existe:
            quebrados.setdefault(h, []).append(href)
if quebrados:
    for h, ls in sorted(quebrados.items()):
        erro('link quebrado em %s -> %s' % (h, ', '.join(ls)))
        print('  ERRO %-26s -> %s' % (h, ', '.join(ls)))
else:
    print('  ok   nenhum link .html quebrado (%d páginas varridas)' % len(htmls))

# PDFs referenciados
faltapdf = {}
for h in htmls:
    s = io.open(h, encoding='utf-8', errors='replace').read()
    for href in set(re.findall(r'href="([^"#?:]+\.pdf)"', s)):
        if not os.path.exists(href.lstrip('/')):
            faltapdf.setdefault(h, []).append(href)
if faltapdf:
    for h, ls in sorted(faltapdf.items())[:6]:
        aviso('PDF ausente em %s: %s' % (h, ', '.join(ls[:3])))
        print('  AVISO %-25s PDF ausente: %s' % (h, ', '.join(ls[:3])))
else:
    print('  ok   todos os PDFs referenciados existem')

print()
print('=' * 62)
print(' 3. CONTAGENS DO index.html')
print('=' * 62)
idx = io.open('index.html', encoding='utf-8').read()
def num_idx(rot):
    m = re.search(r'<b>(\d+)</b><span>%s</span>' % rot, idx)
    return int(m.group(1)) if m else None

inj = DADOS.get('_injetaveis_ativos.json')
if inj:
    tot = sum(len(g['ativos']) for g in inj['grupos'])
    cons = sum(1 for g in inj['grupos'] for a in g['ativos'] if a['status'] == 'consolidado')
    cls = len([g for g in inj['grupos'] if g['ativos']])
    for rot, real in (('ativos', tot), ('consolidados', cons), ('classes', cls)):
        v = num_idx(rot)
        if v != real:
            erro('index.html: %s diz %s, real é %d' % (rot, v, real))
            print('  ERRO %-14s index=%s  real=%d' % (rot, v, real))
        else:
            print('  ok   %-14s %d' % (rot, real))

men = DADOS.get('_mentoria.json')
if men:
    nm = len(men['modulos'])
    na = sum(len(m['aulas']) for m in men['modulos'])
    nr = sum(1 for m in men['modulos'] for a in m['aulas'] if a['status'] == 'roteirizado')
    for rot, real in (('m&oacute;dulos', nm), ('aulas', na), ('roteirizadas', nr)):
        v = num_idx(rot)
        if v != real:
            erro('index.html: %s diz %s, real é %d' % (rot.replace('&oacute;','ó'), v, real))
            print('  ERRO %-14s index=%s  real=%d' % (rot.replace('&oacute;','ó'), v, real))
        else:
            print('  ok   %-14s %d' % (rot.replace('&oacute;','ó'), real))

con = DADOS.get('_consciencia.json')
if con:
    v = num_idx('registros')
    real = len(con['registros'])
    if v != real:
        erro('index.html: registros diz %s, real é %d' % (v, real))
        print('  ERRO %-14s index=%s  real=%d' % ('registros', v, real))
    else:
        print('  ok   %-14s %d' % ('registros', real))

print()
print('=' * 62)
print(' 4. ÍCONES / COBERTURA DOS GERADORES')
print('=' * 62)
def visu_de(arq):
    s = io.open(arq, encoding='utf-8').read()
    m = re.search(r'VISU = \{(.*?)\n\}', s, re.S)
    return set(re.findall(r"'([a-z0-9\-]+)':", m.group(1))) if m else set()

if men:
    tem = visu_de('_gen_mentoria.py')
    falta = [m['id'] for m in men['modulos'] if m['id'] not in tem]
    if falta:
        aviso('módulos sem ícone em _gen_mentoria.py: %s' % ', '.join(falta))
        print('  AVISO sem ícone próprio (usa fallback): %s' % ', '.join(falta))
    else:
        print('  ok   todos os módulos têm ícone')
if inj:
    tem = visu_de('_gen_ativos.py')
    falta = [g['id'] for g in inj['grupos'] if g['ativos'] and g['id'] not in tem]
    print('  ok   todas as classes têm ícone' if not falta
          else '  AVISO classes sem ícone: %s' % ', '.join(falta))

print()
print('=' * 62)
print(' 5. COERÊNCIA DAS FICHAS')
print('=' * 62)
if inj:
    sem_nivel = [a['nome'] for g in inj['grupos'] for a in g['ativos']
                 if a['status'] == 'consolidado' and not a.get('nivel')]
    nivel_orfao = [a['nome'] for g in inj['grupos'] for a in g['ativos']
                   if a.get('nivel') and a['status'] != 'consolidado']
    vazias = [a['nome'] for g in inj['grupos'] for a in g['ativos']
              if a['status'] == 'consolidado' and not (a.get('mecanismo') or a.get('indicacoes'))]
    print('  %-42s %d' % ('consolidadas SEM nível (pendência conhecida)', len(sem_nivel)))
    if nivel_orfao:
        erro('ficha com nível mas não consolidada: %s' % ', '.join(nivel_orfao))
        print('  ERRO nível em ficha não consolidada: %s' % ', '.join(nivel_orfao))
    if vazias:
        erro('consolidada mas vazia: %s' % ', '.join(vazias))
        print('  ERRO consolidada porém sem mecanismo/indicação: %s' % ', '.join(vazias))
    if not nivel_orfao and not vazias:
        print('  ok   nenhuma ficha consolidada vazia ou com nível órfão')

    # contaminação cruzada conhecida
    cont = [a['nome'] for g in inj['grupos'] for a in g['ativos']
            if 'b12' in a['nome'].lower() and 'Wernicke' in (a.get('indicacoes','') + a.get('evidencia',''))]
    print('  ok   sem contaminação B1→B12' if not cont else '  ERRO contaminação: %s' % cont)

art = DADOS.get('_artigos.json')
if art:
    ids = [a['id'] for a in art['artigos']]
    dup = set(x for x in ids if ids.count(x) > 1)
    sem_res = [a['id'] for a in art['artigos'] if a.get('status') == 'lido' and not a.get('resultado')]
    print('  ok   %d artigos, ids únicos' % len(ids) if not dup else '  ERRO ids duplicados: %s' % dup)
    if sem_res:
        erro('artigo marcado lido sem resultado: %s' % ', '.join(sem_res))
        print('  ERRO lido sem resultado: %s' % ', '.join(sem_res))

print()
print('=' * 62)
print(' 6. PÁGINAS ÓRFÃS (existem mas ninguém aponta)')
print('=' * 62)
apontadas = set()
for h in htmls:
    s = io.open(h, encoding='utf-8', errors='replace').read()
    for href in re.findall(r'href="([^"#?:]+\.html)"', s):
        apontadas.add(href.lstrip('/').lower())
orfas = sorted(h for h in htmls if h.lower() not in apontadas and h != 'index.html')
if orfas:
    for o in orfas[:12]:
        aviso('página órfã: %s' % o)
    print('  AVISO %d órfã(s): %s' % (len(orfas), ', '.join(orfas[:10])))
else:
    print('  ok   nenhuma página órfã')

print()
print('=' * 62)
print(' RESUMO:  %d erro(s)   %d aviso(s)' % (len(ERROS), len(AVISOS)))
print('=' * 62)
for e_ in ERROS:
    print('  ERRO  ' + e_)
