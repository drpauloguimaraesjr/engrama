# -*- coding: utf-8 -*-
"""Indexa as pastas de artigos do Drive: abre cada PDF, extrai título, DOI e ano,
detecta duplicatas por hash e mapeia a pasta para a classe do ENGRAMA.

O ARQUIVO NÃO SAI DO DRIVE. O que entra no sistema é o índice — leve, buscável
e versionado. Saída: _artigos_drive.json

  python _indexa_artigos.py
"""
import os, re, io, json, hashlib, sys
import fitz

RAIZ = r'G:\Meu Drive\dev'

# pasta do Drive → (id da classe no ENGRAMA, rótulo)
PASTAS = {
    'artigos vitamina b1':          ('vit-b',     'Complexo B & hidrossolúveis'),
    'artigos acido alfa lipoico':   ('antiox',    'Antioxidantes & detox'),
    'vitamina d':                   ('vit-lipo',  'Vitaminas lipossolúveis'),
}

DOI = re.compile(r'\b(10\.\d{4,9}/[-._;()/:A-Za-z0-9]+)')
ANO = re.compile(r'\b(19[89]\d|20[0-2]\d)\b')
LIXO = re.compile(r'^(downloaded|open access|review|original|article|abstract|http|www|doi|©|licensee|'
                  r'citation|academic editor|received|accepted|published|copyright|full terms)', re.I)


def sha(p, blocos=8):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for _ in range(blocos):
            b = fh.read(65536)
            if not b:
                break
            h.update(b)
    return h.hexdigest()[:16]


def titulo_provavel(linhas):
    """A primeira linha longa que não é cabeçalho de editora."""
    cands = []
    for ln in linhas[:60]:
        s = ' '.join(ln.split())
        if len(s) < 25 or len(s) > 220:
            continue
        if LIXO.match(s):
            continue
        if sum(c.isdigit() for c in s) > len(s) * 0.3:
            continue
        cands.append(s)
    return cands[0] if cands else ''


def indexa():
    saida = {'_leiame': ('Índice dos artigos que moram no Google Drive do Dr. Paulo. '
                         'O PDF NÃO é copiado para o sistema: aqui fica só o metadado, '
                         'que é o que se busca. Gerado por _indexa_artigos.py.'),
             'raiz_drive': RAIZ, 'pastas': []}

    for nome, (cid, rot) in PASTAS.items():
        cam = os.path.join(RAIZ, nome)
        if not os.path.isdir(cam):
            print('  ! pasta ausente:', cam)
            continue
        arts, vistos = [], {}
        for f in sorted(os.listdir(cam)):
            p = os.path.join(cam, f)
            if not f.lower().endswith('.pdf'):
                if not f.startswith('~'):
                    arts.append({'arquivo': f, 'tipo': os.path.splitext(f)[1].lstrip('.') or 'sem extensão',
                                 'nota': 'não é PDF — não indexado'})
                continue
            try:
                d = fitz.open(p)
                t = ''.join(d[i].get_text() for i in range(min(2, d.page_count)))
                pgs = d.page_count
                d.close()
            except Exception as ex:
                arts.append({'arquivo': f, 'erro': str(ex)[:80]})
                continue

            h = sha(p)
            dup = vistos.get(h)
            vistos.setdefault(h, f)

            m = DOI.search(t)
            doi = m.group(1).rstrip('.,;)') if m else ''
            anos = ANO.findall(t[:2500])
            reg = {
                'arquivo': f,
                'titulo': titulo_provavel(t.split('\n')),
                'doi': doi,
                'ano': max(anos) if anos else '',
                'paginas': pgs,
                'kb': round(os.path.getsize(p) / 1024),
                'hash': h,
            }
            if dup:
                reg['duplicata_de'] = dup
            arts.append(reg)

        pdfs = [a for a in arts if 'hash' in a]
        dups = [a for a in arts if a.get('duplicata_de')]
        saida['pastas'].append({
            'pasta': nome, 'classe_id': cid, 'classe': rot,
            'caminho': cam, 'total': len(arts), 'pdfs': len(pdfs),
            'duplicatas': len(dups), 'artigos': arts,
        })
        print('%-32s → %-10s %2d PDFs%s'
              % (nome, cid, len(pdfs), ('  [%d duplicata(s)]' % len(dups)) if dups else ''))

    with io.open('_artigos_drive.json', 'w', encoding='utf-8') as fh:
        json.dump(saida, fh, ensure_ascii=False, indent=1)
    tot = sum(p['pdfs'] for p in saida['pastas'])
    print('\n_artigos_drive.json — %d PDFs em %d pastas' % (tot, len(saida['pastas'])))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    indexa()
