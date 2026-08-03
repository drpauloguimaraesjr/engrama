# -*- coding: utf-8 -*-
"""Gera Carreira.html — a operação de conteúdo, dentro da raiz Mentoria.

Fonte: _carreira.json
"""
import io, json
from _engrama_ui import e, CSS, nav, SCRIPTS

K = json.load(io.open('_carreira.json', encoding='utf-8'))

ST = {'publicado': ('publicado', '#3f7d5f'), 'gravado': ('gravado', '#2f6f8f'),
      'roteirizado': ('roteirizado', '#b3841f'), 'ideia': ('ideia', '#a7a69f')}
SORD = {'publicado': 0, 'gravado': 1, 'roteirizado': 2, 'ideia': 3}
FMT = {'reel': '&#127909;', 'post': '&#128196;', 'carrossel': '&#128209;', 'video': '&#127916;'}

EXTRA = """
.secao{margin-top:34px}
.secao h2{font-size:21px;font-weight:900;margin:0 0 4px;letter-spacing:-.02em}
.secao .sd{color:var(--soft);font-size:13.5px;margin:0 0 14px;max-width:56em}
.pil{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px}
.p{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--c);border-radius:11px;padding:14px 16px}
.p h3{margin:0 0 6px;font-size:15px;font-weight:800}
.p .d{font-size:12.5px;color:#3a3a36;line-height:1.5;margin-bottom:8px}
.p .pv{font-family:var(--mono);font-size:10px;color:var(--c);line-height:1.5}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:10px;align-items:start}
.c{border:1px solid var(--line);border-radius:11px;background:var(--card);border-left:4px solid var(--s);overflow:hidden}
.c header{padding:12px 14px 8px}
.c .nn{font-family:var(--mono);font-size:10px;color:#a7a69f}
.c h3{margin:3px 0 7px;font-size:15px;font-weight:800;line-height:1.3}
.c .meta{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.c .pl{font-family:var(--mono);font-size:9.5px;color:var(--soft);background:#f2f1ed;border-radius:9px;padding:1px 8px}
.c .st{font-family:var(--mono);font-size:9px;text-transform:uppercase;letter-spacing:.05em;color:var(--s);
  border:1px solid currentColor;border-radius:9px;padding:1px 6px;margin-left:auto}
.c .corpo{padding:0 14px 12px}
.cp{padding:7px 0;border-top:1px solid #f3f2ee}
.rot{display:block;font-family:var(--mono);font-size:9px;text-transform:uppercase;letter-spacing:.05em;color:#a7a69f;margin-bottom:3px}
.gan{font-size:13.5px;line-height:1.45;color:var(--ink);font-weight:600;font-style:italic}
.val{font-size:12.5px;line-height:1.5;color:#3a3a36}
.anc{font-family:var(--mono);font-size:10px;color:#8a4b8f}
.pub{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px}
.pb2{background:var(--card);border:1px solid var(--line);border-radius:11px;padding:14px 16px}
.pb2 h3{margin:0 0 5px;font-size:14.5px;font-weight:800}
.pb2 .dor{font-size:12.5px;color:#3a3a36;line-height:1.5;margin-bottom:7px}
.pb2 .og{font-family:var(--mono);font-size:9.5px;color:#a7a69f}
.vazio2{background:#faf9f6;border:1px dashed #ddd9cf;border-radius:11px;padding:22px;text-align:center;
  font-size:13px;color:#a7a69f;line-height:1.6}
@media(max-width:640px){.cards,.pil,.pub{grid-template-columns:1fr}}
"""

pil = ''.join('<div class="p" style="--c:%s"><h3>%s</h3><div class="d">%s</div><div class="pv">%s</div></div>'
              % (p['cor'], e(p['nome']), e(p['desc']), e(p['prova'])) for p in K['pilares'])

pub = ''.join('<div class="pb2"><h3>%s</h3><div class="dor">%s</div><div class="og">%s</div></div>'
              % (e(p['nome']), e(p['dor']), e(p['origem'])) for p in K['publicos'])

pauta = sorted(K['pauta'], key=lambda x: (SORD.get(x['status'], 9), x['n']))
cards = ''
for c in pauta:
    st, stc = ST.get(c['status'], ('?', '#a7a69f'))
    corpo = ''
    if c.get('gancho'):
        corpo += '<div class="cp"><span class="rot">Gancho</span><div class="gan">&ldquo;%s&rdquo;</div></div>' % e(c['gancho'])
    if c.get('chave'):
        corpo += '<div class="cp"><span class="rot">O dado que sustenta</span><span class="val">%s</span></div>' % e(c['chave'])
    if c.get('ancora'):
        corpo += '<div class="cp"><span class="rot">Onde está no Engrama</span><span class="anc">%s</span></div>' % e(c['ancora'])
    if c.get('origem'):
        corpo += '<div class="cp"><span class="rot">Origem</span><span class="val" style="font-family:var(--mono);font-size:10px;color:#a7a69f">%s</span></div>' % e(c['origem'])
    cards += ('<article class="c" data-s="%s" style="--s:%s"><header>'
              '<span class="nn">%s #%s</span><h3>%s</h3>'
              '<div class="meta"><span class="pl">%s</span><span class="st">%s</span></div></header>'
              '<div class="corpo">%s</div></article>'
              % (c['status'], stc, FMT.get(c['formato'], '&#128196;'), c['n'], e(c['titulo']),
                 e(c['pilar']), st, corpo))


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

cnt = {k: sum(1 for c in pauta if c['status'] == k) for k in ST}
tot = max(len(pauta), 1)
bar = ''.join('<i style="background:%s;width:%d%%"></i>' % (ST[k][1], round(100 * cnt[k] / tot))
              for k in ('publicado', 'gravado', 'roteirizado', 'ideia'))
leg = ''.join('<span><span class="dot" style="background:%s"></span><b>%d</b> %s</span>' % (ST[k][1], cnt[k], ST[k][0])
              for k in ('publicado', 'gravado', 'roteirizado', 'ideia') if cnt[k])


def vazia(txt):
    return '<div class="vazio2">%s</div>' % txt


conc = vazia('Nenhum concorrente mapeado ainda.<br>Me passe 3 a 5 perfis que voc&ecirc; considera refer&ecirc;ncia ou concorr&ecirc;ncia &mdash; eu monto a an&aacute;lise de posicionamento, frequ&ecirc;ncia e temas.')
if K.get('concorrentes'):
    conc = ''.join('<div class="pb2"><h3>%s</h3><div class="dor">%s</div></div>' % (e(x.get('nome')), e(x.get('nota', '')))
                   for x in K['concorrentes'])

radar = vazia('Radar vazio.<br>Aqui entram as not&iacute;cias e publica&ccedil;&otilde;es que viram pauta &mdash; um estudo que saiu, uma decis&atilde;o da ANVISA, uma pol&ecirc;mica.')
if K.get('radar'):
    radar = ''.join('<div class="pb2"><h3>%s</h3><div class="dor">%s</div></div>' % (e(x.get('titulo')), e(x.get('nota', '')))
                    for x in K['radar'])

pagina = ("""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Carreira &amp; Conteúdo · Mentoria · ENGRAMA</title>
<style>%(css)s%(extra)s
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
</style></head><body>
%(nav)s
<div class="wrap">
  <div class="trilha"><a href="index.html">Engrama</a> &middot; <a href="Mentoria.html">Mentoria</a> &middot; Carreira &amp; Conte&uacute;do</div>
  <div class="tit"><span class="ic">&#128225;</span><h1>Carreira &amp; Conte&uacute;do</h1></div>
  <p class="sub">A opera&ccedil;&atilde;o que transforma o que voc&ecirc; j&aacute; sabe em presen&ccedil;a. Cada pauta nasce ancorada
  em algo que <b>j&aacute; existe no Engrama</b> &mdash; por isso ela n&atilde;o depende de inspira&ccedil;&atilde;o.</p>

  <div class="barra">%(bar)s</div><div class="legenda">%(leg)s
    <span style="margin-left:auto">%(n)d pautas</span></div>

  <div class="secao">
    <h2>Pilares</h2>
    <p class="sd">Todo conte&uacute;do sai de um destes quatro. Se n&atilde;o couber em nenhum, provavelmente n&atilde;o &eacute; seu.</p>
    <div class="pil">%(pil)s</div>
  </div>

  %(tese)s

  <div class="secao">
    <h2>A rotina que constr&oacute;i autoridade</h2>
    <p class="sd">N&atilde;o &eacute; postar mais &mdash; &eacute; postar o que voc&ecirc; j&aacute; produz.
    Cada linha aqui sai de trabalho que voc&ecirc; faria de qualquer jeito.</p>
    <div class="rot2">%(rotina)s</div>
  </div>

  <div class="secao">
    <h2>O que medir</h2>
    <p class="sd">Curtida n&atilde;o diz nada. Estes quatro dizem.</p>
    <div class="met">%(metricas)s</div>
  </div>

  <div class="secao">
    <h2>Pauta</h2>
    <p class="sd">O funil: <b>ideia</b> &rarr; <b>roteirizado</b> &rarr; <b>gravado</b> &rarr; <b>publicado</b>.
    Os quatro roteirizados vieram prontos do seu documento no Drive &mdash; est&atilde;o s&oacute; esperando a c&acirc;mera.</p>
    <div class="cards">%(cards)s</div>
  </div>

  <div class="secao">
    <h2>P&uacute;blicos</h2>
    <p class="sd">Os tr&ecirc;s que voc&ecirc; j&aacute; segmentou nos Roteiros de Lan&ccedil;amento. Toda pauta deve saber para qual dos tr&ecirc;s fala.</p>
    <div class="pub">%(pub)s</div>
  </div>

  <div class="secao">
    <h2>Concorrentes</h2>
    <p class="sd">Quem ocupa o espa&ccedil;o &mdash; o que dizem, com que frequ&ecirc;ncia, e o que <b>n&atilde;o</b> dizem.</p>
    %(conc)s
  </div>

  <div class="secao">
    <h2>Radar</h2>
    <p class="sd">O que saiu esta semana e pode virar pauta amanh&atilde;.</p>
    %(radar)s
  </div>

  <div class="foot">ENGRAMA &middot; Mentoria &middot; Carreira &amp; Conte&uacute;do<br>
  Para editar: <code>_carreira.json</code>, depois <code>python _gen_carreira.py</code></div>
</div>
%(scripts)s
</body></html>""" % dict(css=CSS, extra=EXTRA, nav=nav('mentoria'), pil=pil, pub=pub, cards=cards,
                         conc=conc, radar=radar, tese=tese, rotina=rotina, metricas=metricas, bar=bar, leg=leg, n=len(pauta), scripts=SCRIPTS))

io.open('Carreira.html', 'w', encoding='utf-8').write(pagina)
print('Carreira.html — %d pautas (%s)' % (len(pauta), ', '.join('%d %s' % (cnt[k], k) for k in cnt if cnt[k])))
