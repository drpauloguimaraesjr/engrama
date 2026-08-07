# -*- coding: utf-8 -*-
"""Conserta o que a auditoria encontrou:
   1. Ícone próprio do módulo 'ia' em _gen_mentoria.py
   2. Os 13 resumões .dc.html órfãos ganham link (9 revisões TEME + 4 módulos PHSLS)
"""
import io, os, re, sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# ── 1. ícone do módulo de IA ─────────────────────────────────
p = '_gen_mentoria.py'
s = io.open(p, encoding='utf-8').read()
if "'ia':" not in s:
    s = s.replace(" 'oquecaiu': ('&#128201;', '#c2453a'), 'esteril': ('&#129514;', '#2f6f8f'),",
                  " 'oquecaiu': ('&#128201;', '#c2453a'), 'esteril': ('&#129514;', '#2f6f8f'),\n"
                  " 'ia': ('&#129302;', '#5a5f8f'),")
    io.open(p, 'w', encoding='utf-8').write(s)
    print("1. ícone do módulo 'ia' adicionado")
else:
    print("1. ícone do módulo 'ia' já existia")

CSS_RES = """
.resumoes{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 26px}
.rz{display:inline-flex;align-items:center;gap:6px;font-family:'IBM Plex Mono',ui-monospace,monospace;
  font-size:11px;padding:7px 12px;border:1px solid #e7e6e2;border-radius:16px;background:#fff;
  color:#57564e;text-decoration:none;transition:.14s}
.rz:hover{border-color:#c0872e;color:#1c1c1a;transform:translateY(-1px)}
.rz b{font-family:'Satoshi',system-ui,sans-serif;font-weight:800;color:#1c1c1a}
"""


def titulo_de(arq):
    """Extrai o h1 do resumão para rotular o link."""
    try:
        t = io.open(arq, encoding='utf-8', errors='replace').read()
        m = re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)
        if not m:
            return None
        # o h1 costuma ter <br> ou <span> colados — separa e limpa
        x = re.sub(r'<br\s*/?>', ' ', m.group(1))
        x = re.sub(r'<[^>]+>', '', x)
        x = re.sub(r'\s+', ' ', x).strip()
        # separa palavras coladas por remoção de tag: "APHEsportivo" -> "APH Esportivo"
        x = re.sub(r'([a-zà-ÿ])([A-ZÀ-Ý])', r'\1 \2', x)
        return x
    except Exception:
        return None


def injeta(pagina, arquivos, titulo_secao, lead):
    if not os.path.exists(pagina):
        print('   ! %s não existe' % pagina)
        return False
    s = io.open(pagina, encoding='utf-8').read()
    presentes = [a for a in arquivos if os.path.exists(a)]
    faltando = [a for a in presentes if ('href="%s"' % a) not in s]
    if not faltando:
        print('   %s: já linkava todos' % pagina)
        return False

    chips = ''.join(
        '<a class="rz" href="%s" target="_blank" rel="noopener">&#128209; <b>%s</b></a>'
        % (a, (titulo_de(a) or a.replace('.dc.html', '')))
        for a in presentes)

    bloco = ('\n  <div class="sec-h">%s</div>\n'
             '  <p class="sec-lead">%s</p>\n'
             '  <div class="resumoes">%s</div>\n' % (titulo_secao, lead, chips))

    # CSS antes de </style>
    if '.resumoes{' not in s:
        s = s.replace('</style>', CSS_RES + '</style>', 1)
    # bloco antes do fechamento do wrapper principal
    m = list(re.finditer(r'\n\s*</div>\s*\n\s*<script', s))
    if m:
        i = m[-1].start()
        s = s[:i] + bloco + s[i:]
    else:
        s = s.replace('</body>', bloco + '</body>', 1)
    io.open(pagina, 'w', encoding='utf-8').write(s)
    print('   %s: +%d resumões linkados' % (pagina, len(presentes)))
    return True


print()
print('2. resumões órfãos')

teme = ['TEME-Revisao-Aula%02d.dc.html' % n for n in (1, 2, 3, 4, 5, 6, 7, 8, 10)]
injeta('TEME-Aprender.html', teme, 'Resum&otilde;es',
       'A vers&atilde;o condensada de cada revis&atilde;o &mdash; o mesmo conte&uacute;do, no formato de repasse r&aacute;pido.')

phsls = ['Modulo-1-Bases-APH.dc.html', 'Modulo-2-Concussao.dc.html',
         'Modulo-3-Ambientes-Extremos.dc.html', 'Modulo-4-Afogamento.dc.html']
injeta('PHSLS-Interativo.html', phsls, 'Resum&otilde;es dos m&oacute;dulos',
       'A vers&atilde;o condensada de cada m&oacute;dulo do PHSLS.')
