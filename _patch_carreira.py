# -*- coding: utf-8 -*-
"""Acrescenta ao _gen_carreira.py as seções de tese, rotina, métricas e concorrentes."""
import io

p = '_gen_carreira.py'
s = io.open(p, encoding='utf-8').read()

# ── CSS ───────────────────────────────────────────────────────
CSS_NOVO = """
.tese{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--gold);
  border-radius:11px;padding:15px 19px;font-size:14px;line-height:1.6;color:#3a3a36;margin-bottom:22px}
.rot2{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:10px;align-items:start}
.rc{border:1px solid var(--line);border-radius:11px;background:var(--card);border-left:4px solid #3f7d5f;padding:14px 16px}
.rc .cad{font-family:var(--mono);font-size:9.5px;text-transform:uppercase;letter-spacing:.07em;
  color:#fff;background:#3f7d5f;border-radius:4px;padding:2px 8px;display:inline-block;margin-bottom:8px}
.rc h4{margin:0 0 7px;font-size:14.5px;font-weight:800;line-height:1.3;color:var(--ink)}
.rc .ex{font-size:12.5px;line-height:1.55;color:#3a3a36;background:#f7f6f2;border-radius:8px;
  padding:9px 12px;margin-bottom:8px}
.rc .pq{font-size:12px;line-height:1.5;color:var(--soft)}
.rc .fo2{font-family:var(--mono);font-size:9.5px;color:#a7a69f;margin-top:8px;display:block}
.met{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.mt{border:1px solid var(--line);border-radius:9px;background:var(--card);padding:10px 13px;flex:1 1 210px}
.mt b{display:block;font-size:13px;color:var(--ink);margin-bottom:3px}
.mt span{font-size:11.5px;color:var(--soft);line-height:1.45}
.cc{border:1px solid var(--line);border-radius:11px;background:var(--card);border-left:4px solid #c2453a;
  padding:15px 18px;margin-bottom:10px}
.cc h4{margin:0 0 2px;font-size:16px;font-weight:800}
.cc .on{font-family:var(--mono);font-size:10.5px;color:#a7a69f;margin-bottom:4px;display:block}
.cc .pr2{font-size:12.5px;color:#3a3a36;margin-bottom:10px;line-height:1.5}
.cc .col{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.cc h5{font-family:var(--mono);font-size:9px;text-transform:uppercase;letter-spacing:.08em;margin:0 0 4px}
.cc .f h5{color:#2f7d4f}.cc .w h5{color:#c2453a}
.cc ul{margin:0;padding-left:16px}
.cc li{font-size:12px;line-height:1.5;color:#3a3a36;margin-bottom:2px}
.cc .le{margin-top:11px;padding-top:9px;border-top:1px solid #f2f1ed;font-size:12.5px;
  color:#2c4a3a;line-height:1.5}
.cc .le b{color:var(--ink)}
@media(max-width:640px){.rot2{grid-template-columns:1fr}.cc .col{grid-template-columns:1fr}}
"""
s = s.replace('<style>%(css)s%(extra)s</style>', '<style>%(css)s%(extra)s' + CSS_NOVO + '</style>')

# ── blocos montados ───────────────────────────────────────────
BLOCO = '''
tese = ('<div class="tese">%s</div>' % e(K['tese'])) if K.get('tese') else ''

rotina = ''.join(
    '<div class="rc"><span class="cad">%s</span><h4>%s</h4>'
    '<div class="ex">%s</div><div class="pq">%s</div>'
    '<span class="fo2">fonte: %s</span></div>'
    % (e(r['cadencia']), e(r['o_que']), e(r['exemplo']), e(r['porque']), e(r['fonte']))
    for r in K.get('rotina', []))

metricas = ''.join('<div class="mt"><b>%s</b><span>%s</span></div>'
                   % (e(m['o_que']), e(m['porque'])) for m in K.get('metricas', []))

def _ul(xs):
    return ''.join('<li>%s</li>' % e(x) for x in xs)

conc2 = ''.join(
    '<div class="cc"><h4>%s</h4><span class="on">%s</span>'
    '<div class="pr2">%s</div>'
    '<div class="col"><div class="f"><h5>For&ccedil;as</h5><ul>%s</ul></div>'
    '<div class="w"><h5>Vulnerabilidades</h5><ul>%s</ul></div></div>'
    '<div class="le"><b>Leitura:</b> %s</div></div>'
    % (e(x['nome']), e(x['onde']), e(x['produto']),
       _ul(x['forcas']), _ul(x['fraquezas']), e(x['leitura']))
    for x in K.get('concorrentes', []))
if conc2:
    conc = conc2
'''
s = s.replace('cnt = {k: sum(1 for c in pauta', BLOCO + '\ncnt = {k: sum(1 for c in pauta')

# ── seções no HTML, antes do bloco de concorrentes ────────────
SECOES = '''  %(tese)s

  <section>
    <h2>A rotina que constr&oacute;i autoridade</h2>
    <p class="sd">N&atilde;o &eacute; postar mais &mdash; &eacute; postar o que voc&ecirc; j&aacute; produz.
    Cada linha aqui sai de trabalho que voc&ecirc; faria de qualquer jeito.</p>
    <div class="rot2">%(rotina)s</div>
  </section>

  <section>
    <h2>O que medir</h2>
    <p class="sd">Curtida n&atilde;o diz nada. Estes quatro dizem.</p>
    <div class="met">%(metricas)s</div>
  </section>

'''
s = s.replace('    %(conc)s', SECOES + '    %(conc)s')
s = s.replace('conc=conc, radar=radar,', 'conc=conc, radar=radar, tese=tese, rotina=rotina, metricas=metricas,')

io.open(p, 'w', encoding='utf-8').write(s)
print('tese:', s.count('%(tese)s'), '| rotina:', s.count('%(rotina)s'),
      '| metricas:', s.count('%(metricas)s'), '| conc2:', s.count('conc2'))
