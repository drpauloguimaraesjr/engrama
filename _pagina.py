# -*- coding: utf-8 -*-
# Carimba numero de pagina (rodape central) + rótulo à direita em um PDF. Uso: _pagina.py in.pdf out.pdf "Rótulo"
import sys, io
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

inp, out = sys.argv[1], sys.argv[2]
label = sys.argv[3] if len(sys.argv)>3 else ""
r = PdfReader(inp); n = len(r.pages)
W,H = A4
buf = io.BytesIO()
c = canvas.Canvas(buf, pagesize=A4)
for i in range(n):
    c.setFont("Helvetica", 8); c.setFillGray(0.5)
    c.drawCentredString(W/2, 12, str(i+1))
    if label:
        c.setFont("Helvetica", 6.5); c.setFillGray(0.6)
        c.drawRightString(W-28, 12, label)
    c.showPage()
c.save(); buf.seek(0)
ov = PdfReader(buf)
w = PdfWriter()
for i in range(n):
    pg = r.pages[i]; pg.merge_page(ov.pages[i]); w.add_page(pg)
with open(out,'wb') as fh: w.write(fh)
print('carimbado', out, n, 'paginas')
