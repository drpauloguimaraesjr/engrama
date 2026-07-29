# -*- coding: utf-8 -*-
# Gera UM PDF único (compêndio) com TODOS os PDFs de estudo do sistema:
# capa + divisória por frente + bookmarks navegáveis (índice) por documento.
import glob, re, io, os, subprocess
from PyPDF2 import PdfReader, PdfWriter

BASE = os.path.dirname(os.path.abspath(__file__))
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
WORK = os.path.join(os.environ.get("TEMP", BASE), "_compendio_tmp")
os.makedirs(WORK, exist_ok=True)

def render(html, out, budget=4000):
    hp = os.path.join(WORK, os.path.basename(out) + ".html")
    io.open(hp, "w", encoding="utf-8").write(html)
    src = "file:///" + hp.replace("\\", "/").replace(" ", "%20")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--run-all-compositor-stages-before-draw", "--virtual-time-budget=%d" % budget,
                    "--user-data-dir=" + os.path.join(WORK, "ud_" + os.path.basename(out)),
                    "--print-to-pdf=" + out, src], capture_output=True)

def page(bg, eyebrow, title, sub=""):
    css = ("@page{size:letter;margin:0}*{margin:0;box-sizing:border-box}"
           "body{font-family:'Segoe UI',Arial,sans-serif;height:100vh}"
           ".p{height:100vh;display:flex;flex-direction:column;justify-content:center;padding:60px 70px;color:#fff;background:%s}"
           ".ey{font-family:'Consolas',monospace;font-size:14px;letter-spacing:.22em;text-transform:uppercase;color:rgba(255,255,255,.75)}"
           ".t{font-size:64px;font-weight:800;line-height:1.02;margin:14px 0 8px}"
           ".s{font-size:20px;color:rgba(255,255,255,.85);font-style:italic;max-width:30em}" % bg)
    return ("<!doctype html><html><head><meta charset='utf-8'><style>%s</style></head><body>"
            "<div class='p'><div class='ey'>%s</div><div class='t'>%s</div><div class='s'>%s</div></div></body></html>"
            % (css, eyebrow, title, sub))

def modnum(f):
    m = re.match(r'^(?:Modulo|BK)-(\d+)-', f); return int(m.group(1)) if m else 999

def lab(f):
    b = f[:-4]
    m = re.match(r'^Modulo-(\d+)-(.+)$', b)
    if m: return "Módulo %s · %s" % (m.group(1), m.group(2).replace('-', ' '))
    m = re.match(r'^BK-(\d+)-(.+)$', b)
    if m: return "Cap. %s · %s" % (m.group(1), m.group(2).replace('-', ' '))
    m = re.match(r'^TEME-Revisao-(.+)$', b)
    if m: return "TEME · " + m.group(1)
    return b.replace('-', ' ')

allp = set(os.path.basename(p) for p in glob.glob(os.path.join(BASE, "*.pdf")))
def pick(rgx): return sorted([f for f in allp if re.match(rgx, f)], key=modnum)

# ordem TEME: aulas numeradas primeiro, depois o resto alfabético
teme = [f for f in allp if f.startswith("TEME-Revisao-")]
def teme_key(f):
    m = re.search(r'Aula(\d+)', f); return (0, int(m.group(1))) if m else (1, f.lower())
teme = sorted(teme, key=teme_key)

SECTIONS = [
    ("#7a1f1f", "Frente 01 · Cardiopulmonar", "Cardiopulmonar", "17 módulos — McArdle · Wasserman · Ellestad", pick(r'^Modulo-\d+-')),
    ("#1f3a5f", "Frente 02 · Ortopedia", "Brukner &amp; Khan", "18 capítulos — Clinical Sports Medicine", pick(r'^BK-\d+-')),
    ("#7a5a12", "Frente 03 · Preparatório", "TEME 2026", "Revisões condensadas do curso Franz + posicionamentos", teme),
    ("#3a5a3a", "Referência", "Extras", "Dicionário de ECG e apêndice de valores", [f for f in ["ECG-Dicionario.pdf", "Apendice-A-valores-normais-casos.pdf"] if f in allp]),
]

writer = PdfWriter()
pos = 0
def add_pdf(path):
    global pos
    r = PdfReader(path); n = len(r.pages)
    for pg in r.pages: writer.add_page(pg)
    start = pos; pos += n; return start

# capa
cover = os.path.join(WORK, "cover.pdf")
render(page("linear-gradient(135deg,#1a1a18,#3a2a1a)", "Medicina do Esporte · Dr. Paulo Guimarães",
            "Compêndio<br>Completo", "Todo o material de estudo num arquivo só — para a prova de título"), cover, 3000)
add_pdf(cover)

total_docs = 0
for bg, ey, title, sub, files in SECTIONS:
    if not files: continue
    dv = os.path.join(WORK, "dv_%s.pdf" % re.sub(r'\W+', '', title)[:10])
    render(page("linear-gradient(135deg,%s,%s)" % (bg, bg), ey, title, sub), dv, 3000)
    sec_start = add_pdf(dv)
    sec_bm = writer.add_outline_item(re.sub('<[^>]+>', '', title).replace("&amp;", "&"), sec_start)
    for f in files:
        st = add_pdf(os.path.join(BASE, f))
        writer.add_outline_item(lab(f), st, parent=sec_bm)
        total_docs += 1

out = os.path.join(BASE, "Compendio-Completo.pdf")
with open(out, "wb") as fh: writer.write(fh)
mb = os.path.getsize(out) / 1048576
print("documentos:", total_docs, "| páginas:", pos, "| tamanho: %.1f MB" % mb)
