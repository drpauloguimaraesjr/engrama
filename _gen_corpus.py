# -*- coding: utf-8 -*-
# Monta corpus.json: pedaços de texto de todos os resumos, para o "Pergunte ao material" (RAG).
import glob, re, json, io, os

def strip_html(h):
    h = re.sub(r'(?is)<script.*?</script>', ' ', h)
    h = re.sub(r'(?is)<style.*?</style>', ' ', h)
    h = re.sub(r'(?is)<svg.*?</svg>', ' ', h)
    h = re.sub(r'(?is)<head.*?</head>', ' ', h)
    h = re.sub(r'(?is)<!--.*?-->', ' ', h)
    h = re.sub(r'(?s)<[^>]+>', ' ', h)          # tira tags
    h = (h.replace('&nbsp;', ' ').replace('&amp;', '&').replace('&lt;', '<')
           .replace('&gt;', '>').replace('&middot;', '·').replace('&mdash;', '—')
           .replace('&ndash;', '–').replace('&eacute;', 'é').replace('&aacute;', 'á')
           .replace('&atilde;', 'ã').replace('&ccedil;', 'ç').replace('&oacute;', 'ó')
           .replace('&iacute;', 'í').replace('&ecirc;', 'ê').replace('&otilde;', 'õ'))
    h = re.sub(r'&#\d+;', ' ', h)
    h = re.sub(r'[ \t]+', ' ', h)
    h = re.sub(r'\s*\n\s*', '\n', h)
    return h.strip()

def label_for(fn, text):
    b = fn.rsplit('.', 1)[0]
    b = b.replace('.dc', '').replace('.clareza', '')
    m = re.match(r'^Modulo-(\d+)-(.+)$', b)
    if m: return "Módulo %s · %s" % (m.group(1), m.group(2).replace('-', ' '))
    m = re.match(r'^BK-(\d+)-(.+)$', b)
    if m: return "Brukner & Khan · Cap %s · %s" % (m.group(1), m.group(2).replace('-', ' '))
    m = re.match(r'^TEME-Revisao-(.+)$', b)
    if m: return "TEME · %s" % m.group(1)
    if b == "Apendice-A-valores-normais-casos": return "Apêndice A · valores normais e casos"
    return b.replace('-', ' ')

def chunks(text, size=850):
    # quebra por parágrafos, acumula até ~size
    paras = [p.strip() for p in text.split('\n') if len(p.strip()) > 3]
    out, cur = [], ""
    for p in paras:
        if len(cur) + len(p) + 1 <= size:
            cur = (cur + " " + p).strip()
        else:
            if cur: out.append(cur)
            if len(p) <= size:
                cur = p
            else:
                for i in range(0, len(p), size):
                    out.append(p[i:i+size])
                cur = ""
    if cur: out.append(cur)
    return [c for c in out if len(c) > 40]

FILES = sorted(glob.glob("*.dc.html") + glob.glob("TEME-Revisao-*.clareza.html") + ["ECG-Dicionario.html"])
corpus, cid = [], 0
for fn in FILES:
    if fn.startswith("_"): continue
    raw = io.open(fn, encoding="utf-8", errors="ignore").read()
    txt = strip_html(raw)
    lab = label_for(fn, txt)
    for ch in chunks(txt):
        corpus.append({"id": cid, "src": lab, "url": fn, "text": ch}); cid += 1

io.open("corpus.json", "w", encoding="utf-8").write(json.dumps(corpus, ensure_ascii=False))
kb = os.path.getsize("corpus.json") / 1024
print("docs indexados:", len(FILES))
print("chunks:", len(corpus))
print("corpus.json:", round(kb), "KB")
