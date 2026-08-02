# -*- coding: utf-8 -*-
"""Extrai o começo de vários PDFs de uma pasta, para triagem de abstracts.
   python _le_lote.py "pasta" 1600 0 6      # chars por artigo, indice ini, qtd
"""
import sys, os, fitz

pasta = sys.argv[1]
lim = int(sys.argv[2]) if len(sys.argv) > 2 else 1600
ini = int(sys.argv[3]) if len(sys.argv) > 3 else 0
qtd = int(sys.argv[4]) if len(sys.argv) > 4 else 99

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
arqs = sorted(f for f in os.listdir(pasta) if f.lower().endswith('.pdf'))
for f in arqs[ini:ini + qtd]:
    d = fitz.open(os.path.join(pasta, f))
    t = ''
    for i in range(min(3, d.page_count)):
        t += d[i].get_text()
        if len(t) > lim:
            break
    t = ' '.join(t.split())
    print('\n############ %s  (%d pág.)\n%s' % (f, d.page_count, t[:lim]))
