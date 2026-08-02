# -*- coding: utf-8 -*-
"""Conserta o estrago do _preenche_b1.py: o prefixo 'vitamina b1' casou também
com 'vitamina b12...' e 'complexo b com b1' casou com 'complexo b com b12 e p5f'.
Quatro fichas de B12 receberam conteúdo de tiamina.

Restaura essas fichas exatamente como estavam no commit anterior.
"""
import io, json, subprocess, sys

ARQ = "_injetaveis_ativos.json"
ERRADAS = [
    "Vitamina B12 – Metilcobalamina",
    "Vitamina B12 – Hidroxocobalamina",
    "Vitamina B12",
    "Complexo B – com B12 e P5F/",
]

# versão do arquivo no último commit (antes do estrago)
antigo = subprocess.run(['git', 'show', 'HEAD:' + ARQ], capture_output=True)
if antigo.returncode != 0:
    sys.exit('nao consegui ler a versao do git: ' + antigo.stderr.decode('utf-8', 'replace'))
J0 = json.loads(antigo.stdout.decode('utf-8'))

with io.open(ARQ, encoding='utf-8') as fh:
    J = json.load(fh)


def acha(doc, nome):
    for g in doc['grupos']:
        if g['id'] != 'vit-b':
            continue
        for a in g['ativos']:
            if a['nome'] == nome:
                return a
    return None


n = 0
for nome in ERRADAS:
    velho, novo = acha(J0, nome), acha(J, nome)
    if not velho or not novo:
        print('  ! nao encontrei:', nome)
        continue
    novo.clear()
    novo.update(json.loads(json.dumps(velho)))  # cópia limpa
    n += 1
    print('  restaurada:', nome, '->', novo['status'])

with io.open(ARQ, 'w', encoding='utf-8') as fh:
    json.dump(J, fh, ensure_ascii=False, indent=1)

g = next(x for x in J['grupos'] if x['id'] == 'vit-b')
cons = sum(1 for a in g['ativos'] if a['status'] == 'consolidado')
print('%d fichas restauradas | vit-b agora: %d/%d consolidadas' % (n, cons, len(g['ativos'])))
