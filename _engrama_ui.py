# -*- coding: utf-8 -*-
"""Peças de interface compartilhadas pelas raízes do ENGRAMA.

Importado por _gen_ativos.py (Injetáveis), _gen_mentoria.py e _gen_consciencia.py
para que as quatro raízes nunca divirjam de estilo ou de navegação.
"""
import re, html, unicodedata


def e(s):
    return html.escape(str(s or ''), quote=False)


def norm(s):
    s = unicodedata.normalize('NFD', s or '')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', norm(s)).strip('-')


CSS = """
@import url("https://api.fontshare.com/v2/css?f[]=satoshi@400,500,700,900&display=swap");
:root{--bg:#f6f6f4;--ink:#1c1c1a;--soft:#57564e;--gold:#c0872e;--line:#e7e6e2;--card:#fff;--red:#c2453a;
--sans:'Satoshi',system-ui,sans-serif;--mono:'IBM Plex Mono',ui-monospace,monospace}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);line-height:1.55}
.topnav{display:flex;flex-wrap:wrap;gap:15px;align-items:center;padding:13px 22px;border-bottom:1px solid var(--line);font-family:var(--mono);font-size:12px}
.topnav a{color:var(--soft);text-decoration:none}.topnav a:hover{color:var(--ink)}
.topnav a.on{color:var(--ink);font-weight:700}
.topnav .sp{margin-left:auto}
.wrap{max-width:1180px;margin:0 auto;padding:26px 22px 90px}
.trilha{font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:#a7a69f;margin-bottom:10px}
.trilha a{color:var(--gold);text-decoration:none}
h1{font-weight:900;font-size:38px;margin:0 0 6px;letter-spacing:-.025em}
.sub{color:var(--soft);font-size:15px;margin:0 0 16px;max-width:62em}
.barra{display:flex;gap:2px;height:8px;border-radius:5px;overflow:hidden;margin:12px 0 6px;background:#e7e6e2}
.barra i{display:block;height:100%}
.legenda{display:flex;gap:15px;font-family:var(--mono);font-size:11px;color:var(--soft);flex-wrap:wrap;margin-bottom:16px}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:5px;vertical-align:middle}
.aviso{background:#fbeeec;border:1px solid #eecfc9;border-left:4px solid var(--red);border-radius:9px;padding:10px 14px;font-size:12.5px;margin-bottom:18px;color:#7a3228}
#q{width:100%;font-family:var(--sans);font-size:15px;padding:11px 14px;border:1px solid var(--line);border-radius:10px;background:var(--card);outline:none}
#q:focus{border-color:var(--gold);box-shadow:0 0 0 3px rgba(192,135,46,.13)}
.find{position:sticky;top:0;z-index:20;background:var(--bg);padding:11px 0 10px;border-bottom:1px solid var(--line);margin-bottom:6px}
.filtros{display:flex;flex-wrap:wrap;gap:6px;margin-top:9px}
.fb{font-family:var(--mono);font-size:11px;padding:5px 11px;border:1px solid var(--line);border-radius:16px;background:var(--card);color:var(--soft);cursor:pointer}
.fb.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.empty{display:none;padding:30px;text-align:center;color:#a7a69f;font-family:var(--mono);font-size:13px}
.foot{margin-top:36px;padding-top:14px;border-top:1px solid var(--line);font-family:var(--mono);font-size:11px;color:#a7a69f;line-height:1.7}
.pastas{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:11px}
.pasta{position:relative;display:block;text-decoration:none;color:inherit;background:var(--card);
  border:1px solid var(--line);border-radius:13px;padding:16px 17px 14px;overflow:hidden;transition:.15s}
.pasta:hover{transform:translateY(-2px);box-shadow:0 6px 20px rgba(0,0,0,.08);border-color:var(--c)}
.pasta::before{content:"";position:absolute;left:0;top:0;bottom:0;width:4px;background:var(--c)}
.pi{font-size:24px;display:block;margin-bottom:8px}
.pn{display:block;font-size:15.5px;font-weight:800;line-height:1.28;margin-bottom:5px}
.pa{display:block;font-family:var(--mono);font-size:10px;color:#b8b7af;line-height:1.45;margin-bottom:11px;
  height:2.9em;overflow:hidden}
.pb{display:block;height:5px;background:#eeede8;border-radius:3px;overflow:hidden;margin-bottom:7px}
.pb i{display:block;height:100%;background:var(--c)}
.pm{font-family:var(--mono);font-size:10px;color:#a7a69f}
.pm b{color:var(--ink)}
.tit{display:flex;align-items:center;gap:13px;margin-bottom:4px}
.tit .ic{font-size:32px}
.irmas{display:flex;flex-wrap:wrap;gap:6px;margin-top:30px;padding-top:16px;border-top:1px solid var(--line)}
.irma{font-family:var(--mono);font-size:11px;padding:6px 11px;border:1px solid var(--line);border-radius:16px;
  background:var(--card);color:var(--soft);text-decoration:none}
.irma:hover{border-color:var(--c);color:var(--ink)}
.irma b{color:#a7a69f;font-weight:600}
@media(max-width:640px){h1{font-size:30px}.pastas{grid-template-columns:1fr}}
"""

# ── navegação das quatro raízes ───────────────────────────────
# `atual` é uma das chaves de ABAS; a raiz Consciência é escondida
# do convidado pelo guestui.js.
ABAS = [
    ('esporte',    'Esporte.html',     'Medicina do Esporte'),
    ('injetaveis', 'Injetaveis.html',  '&#128137; Injet&aacute;veis'),
    ('mentoria',   'Mentoria.html',    '&#127891; Mentoria'),
    ('editor',     'Editor.html',      '&#9998; Editor'),
    ('consciencia','Consciencia.html', '&#128173; Consci&ecirc;ncia'),
]


def nav(atual=''):
    itens = '<a href="index.html">&#129504; ENGRAMA</a>'
    for k, href, rot in ABAS:
        itens += '<a href="%s"%s>%s</a>' % (href, ' class="on"' if k == atual else '', rot)
    return '<nav class="topnav">%s<span class="sp"></span></nav>' % itens


SCRIPTS = ('<script src="/theme.js" defer></script>'
           '<script src="/pomodoro.js" defer></script>'
           '<script src="/annotations.js" defer></script>'
           '<script src="/guestui.js" defer></script>'
           '<script src="/cerebro-db.js" defer></script>'
           '<script src="/cerebro-ui.js" defer></script>')


def barra(cont, cores):
    """cont = lista de (n, cor, rótulo). Devolve barra + legenda."""
    tot = max(sum(c[0] for c in cont), 1)
    b = ''.join('<i style="background:%s;width:%d%%"></i>' % (c[1], round(100 * c[0] / tot)) for c in cont)
    l = ''.join('<span><span class="dot" style="background:%s"></span><b>%d</b> %s</span>'
                % (c[1], c[0], c[2]) for c in cont)
    return '<div class="barra">%s</div><div class="legenda">%s</div>' % (b, l)
