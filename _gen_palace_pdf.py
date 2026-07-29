# -*- coding: utf-8 -*-
# Gera um "apêndice do Palácio" (páginas com os microtextos) e o anexa ao final de cada PDF.
import json, os, re, sys, subprocess, glob, html as htmllib

BASE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(os.environ.get("PW_WORK", BASE), "_pdfappend")
STORE = os.environ["PW_STORE"]              # caminho do _store.json
STAGING = os.environ["PW_STAGING"]          # dir de staging do vercel
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
os.makedirs(WORK, exist_ok=True)

store = json.load(open(STORE, encoding="utf-8"))
pal = json.load(open(os.path.join(BASE, "palacio.json"), encoding="utf-8"))
LOCI = pal.get("lugares", [])

def num_ref(ref):
    m = re.match(r'^(?:M|BK|PHSLS-)0*(\d+)$', ref or "")
    return int(m.group(1)) if m else None

# índice de cômodos
COM = {}   # (ala_id, num) -> comodo dict ; e por pagina
COM_PAG = {}
for a in pal["alas"]:
    coms = a.get("comodos") or [c for an in a.get("andares", []) for c in an["comodos"]]
    for c in coms:
        n = num_ref(c["ref"])
        COM[(a["id"], n)] = (a, c)
        if c.get("pagina"):
            COM_PAG[c["pagina"].lower()] = (a, c)

FONTS = "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&family=Playfair+Display:wght@400;500;600;700&display=swap');"

def page_html(ala, com, blocos):
    css = (FONTS +
      "@page{size:letter;margin:16mm 15mm}"
      "*{-webkit-print-color-adjust:exact;print-color-adjust:exact;box-sizing:border-box}"
      "body{font-family:'Inter',sans-serif;color:#2e2e2b;margin:0}"
      ".cover{border-top:3px solid #c0872e;padding-top:14px;margin:0 0 18px}"
      ".eyebrow{font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.18em;text-transform:uppercase;color:#8a7f6b}"
      ".title{font-family:'Playfair Display',serif;font-weight:600;font-size:30px;color:#1c1c1a;margin:8px 0 2px}"
      ".sub{font-family:'Playfair Display',serif;font-style:italic;font-size:15px;color:#57564e}"
      ".mv{break-inside:avoid;margin:0 0 11px;border:1px solid #e6dcc8;border-left:3px solid #c0872e;border-radius:6px;background:#fffdf8;padding:10px 13px}"
      ".mv .lab{font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.05em;text-transform:uppercase;color:#8a5a1e;margin-bottom:5px}"
      ".mv .tx{font-size:12.3px;line-height:1.5;white-space:pre-wrap;color:#2e2e2b}"
      ".foot{margin-top:12px;padding-top:8px;border-top:1px solid #eee6d6;font-family:'JetBrains Mono',monospace;font-size:8.5px;letter-spacing:.04em;color:#9a9a93}")
    head = ('<div class="cover"><div class="eyebrow">Palácio da Memória · método de loci · ' +
            htmllib.escape(ala["nome"]) + '</div><div class="title">' + com["icone"] + " " +
            htmllib.escape(com["comodo"]) + '</div><div class="sub">Suas histórias de memorização — ' +
            str(len(blocos)) + (' móveis' if len(blocos) != 1 else ' cômodo') + '</div></div>')
    body = "".join(
        '<div class="mv"><div class="lab">' + b[0] + '</div><div class="tx">' + htmllib.escape(b[1]) + '</div></div>'
        for b in blocos)
    foot = ('<div class="foot">Regra da banca: ' + htmllib.escape(com.get("mnemonica", "") or "—") +
            '</div>')
    return ("<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'><style>" + css +
            "</style></head><body>" + head + body + foot + "</body></html>")

def blocos_para_pdf(pdfname):
    """Retorna (ala, com, [(label, texto)]) ou None se o PDF não tem cômodo."""
    base = pdfname[:-4]  # tira .pdf
    m = re.match(r'^Modulo-(\d+)-', base)
    if m:
        n = int(m.group(1)); key = ("motor", n)
        if key not in COM: return None
        ala, com = COM[key]
        blocos = []
        i = 0
        while True:
            k = "pal-lig::medicina-do-esporte-aprender.html::%d::%d" % (n, i)
            if k not in store:
                # pode haver buracos? tenta mais alguns
                if i > 40: break
                # se nada a partir daqui, encerra quando 3 vazios seguidos
                if i > 0 and all(("pal-lig::medicina-do-esporte-aprender.html::%d::%d" % (n, j)) not in store for j in range(i, i+3)):
                    break
                i += 1; continue
            v = (store[k].get("v") or "").strip()
            if v:
                lug = LOCI[i % len(LOCI)] if LOCI else {"nome": "", "icone": ""}
                lab = (lug.get("icone", "") + " " + lug.get("nome", "") + " · " + str(i+1) + "º lugar").strip()
                blocos.append((lab, v))
            i += 1
        return (ala, com, blocos) if blocos else None
    m = re.match(r'^BK-(\d+)-', base)
    if m:
        n = int(m.group(1)); key = ("corpo", n)
        if key not in COM: return None
        ala, com = COM[key]
        blocos = []
        i = 0
        while True:
            k = "pal-lig::ortopedia-aprender.html::%d::%d" % (n, i)
            if k not in store:
                if i > 40: break
                if i > 0 and all(("pal-lig::ortopedia-aprender.html::%d::%d" % (n, j)) not in store for j in range(i, i+3)):
                    break
                i += 1; continue
            v = (store[k].get("v") or "").strip()
            if v:
                lug = LOCI[i % len(LOCI)] if LOCI else {"nome": "", "icone": ""}
                lab = (lug.get("icone", "") + " " + lug.get("nome", "") + " · " + str(i+1) + "º lugar").strip()
                blocos.append((lab, v))
            i += 1
        return (ala, com, blocos) if blocos else None
    m = re.match(r'^TEME-Revisao-', base)
    if m:
        pagina = (base + ".clareza.html").lower()
        if pagina not in COM_PAG: return None
        ala, com = COM_PAG[pagina]
        k = "pal-ligpag::" + pagina
        v = (store.get(k, {}).get("v") or "").strip()
        if not v: return None
        return (ala, com, [(com["icone"] + " " + com["comodo"], v)])
    return None

def render(html_path, pdf_out, ud):
    src = "file:///" + html_path.replace("\\", "/").replace(" ", "%20")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--run-all-compositor-stages-before-draw", "--virtual-time-budget=6000",
                    "--user-data-dir=" + ud, "--print-to-pdf=" + pdf_out, src],
                   capture_output=True)

def merge(orig, appendix, out):
    from PyPDF2 import PdfReader, PdfWriter
    w = PdfWriter()
    for p in PdfReader(orig).pages: w.add_page(p)
    for p in PdfReader(appendix).pages: w.add_page(p)
    with open(out, "wb") as f: w.write(f)

def paginas(pdf):
    from PyPDF2 import PdfReader
    return len(PdfReader(pdf).pages)

def processa(pdfname, idx):
    r = blocos_para_pdf(pdfname)
    if not r: return (pdfname, "sem cômodo", None, None)
    ala, com, blocos = r
    html = page_html(ala, com, blocos)
    hpath = os.path.join(WORK, pdfname[:-4] + ".apx.html")
    open(hpath, "w", encoding="utf-8").write(html)
    apxpdf = os.path.join(WORK, pdfname[:-4] + ".apx.pdf")
    render(hpath, apxpdf, os.path.join(WORK, "ud%d" % idx))
    orig = os.path.join(BASE, pdfname)
    p0 = paginas(orig)
    outpdf = os.path.join(WORK, pdfname)
    merge(orig, apxpdf, outpdf)
    p1 = paginas(outpdf)
    # grava por cima do projeto e do staging
    import shutil
    shutil.copyfile(outpdf, orig)
    shutil.copyfile(outpdf, os.path.join(STAGING, pdfname))
    return (pdfname, "ok", p0, p1)

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode == "all":
        alvos = sorted([os.path.basename(p) for p in glob.glob(os.path.join(BASE, "*.pdf"))])
    else:
        alvos = [mode]
    idx = 0
    for pdfname in alvos:
        idx += 1
        res = processa(pdfname, idx)
        print("%-42s %s  %s->%s" % (res[0], res[1], res[2], res[3]))
