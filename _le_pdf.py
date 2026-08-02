# -*- coding: utf-8 -*-
"""Extrai texto de PDF para leitura. Uso:
     python _le_pdf.py "caminho.pdf" [n_chars] [pag_ini]
"""
import sys, io, fitz

p = sys.argv[1]
lim = int(sys.argv[2]) if len(sys.argv) > 2 else 14000
ini = int(sys.argv[3]) if len(sys.argv) > 3 else 0

d = fitz.open(p)
print('=== %s | %d páginas ===' % (p.split('\\')[-1], d.page_count))
buf = []
n = 0
for i in range(ini, d.page_count):
    t = d[i].get_text()
    buf.append('\n--- p.%d ---\n%s' % (i + 1, t))
    n += len(t)
    if n > lim:
        break
s = ''.join(buf)
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
print(s[:lim])
