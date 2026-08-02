# -*- coding: utf-8 -*-
"""Gera Artigos.html — o catálogo de evidência do ENGRAMA.

Um cartão por artigo, com desenho, n, PICO, resultado e veredito.
Busca por texto, filtro por veredito e por classe.

Fonte: _artigos.json
"""
import io, json
from _engrama_ui import e, CSS, nav, SCRIPTS

A = json.load(io.open('_artigos.json', encoding='utf-8'))
ARTS = A['artigos']

VER = {
 'positivo':   ('positivo',   '#2f7d4f'),
 'negativo':   ('negativo',   '#c2453a'),
 'seguranca':  ('seguran&ccedil;a', '#2f6f8f'),
 'descritivo': ('descritivo', '#7a6a52'),
 'normativo':  ('normativo',  '#a06a2c'),
}
VORD = {'positivo': 0, 'negativo': 1, 'seguranca': 2, 'descritivo': 3, 'normativo': 4}

CLASSE_ROT = {
 'vit-b': 'Complexo B', 'vit-c': 'Vitamina C', 'vit-lipo': 'Lipossol&uacute;veis',
 'minerais': 'Minerais', 'antiox': 'Antioxidantes', 'mito': 'Mitocondriais',
 'aa-outros': 'Amino&aacute;cidos', 'androgenos': 'Androg&ecirc;nios',
}

EXTRA = """
.arts{display:grid;grid-template-columns:repeat(auto-fill,minmax(410px,1fr));gap:11px;align-items:start}
.art{border:1px solid var(--line);border-radius:11px;background:var(--card);border-left:4px solid var(--v);overflow:hidden}
.art header{padding:13px 15px 10px}
.art .aut{font-family:var(--mono);font-size:10px;color:#a7a69f;line-height:1.4}
.art h3{margin:4px 0 6px;font-size:14.5px;font-weight:800;line-height:1.35}
.art .rev{font-family:var(--mono);font-size:10.5px;color:var(--soft)}
.art .rev b{color:var(--ink)}
.vd{display:inline-block;font-family:var(--mono);font-size:9px;font-weight:700;text-transform:uppercase;
  letter-spacing:.06em;color:#fff;background:var(--v);border-radius:5px;padding:2px 8px;margin-top:7px}
.corpo{padding:0 15px 13px}
.cp{padding:7px 0;border-top:1px solid #f3f2ee}
.rot{display:block;font-family:var(--mono);font-size:9px;text-transform:uppercase;letter-spacing:.05em;color:#a7a69f;margin-bottom:2px}
.val{font-size:12.5px;line-height:1.5;color:#3a3a36}
.pico{display:flex;flex-wrap:wrap;gap:5px;margin-top:3px}
.pc{font-family:var(--mono);font-size:9.5px;color:var(--soft);background:#f2f1ed;border-radius:9px;padding:2px 8px}
.pc b{color:var(--ink)}
.lim{color:#8a5a2e}
.aula{background:#f3f6f4;border-left:3px solid #3f7d5f;border-radius:0 7px 7px 0;padding:8px 11px;
  font-size:12.5px;line-height:1.5;color:#2c4a3a}
.tags{display:flex;flex-wrap:wrap;gap:4px;margin-top:9px}
.tg{font-family:var(--mono);font-size:9.5px;color:var(--soft);background:#f2f1ed;border-radius:9px;padding:1px 8px}
@media(max-width:640px){.arts{grid-template-columns:1fr}}
"""

arts = sorted(ARTS, key=lambda a: (VORD.get(a.get('veredito'), 9), -(a.get('ano') or 0)))

cards = ''
for a in arts:
    vr, vc = VER.get(a.get('veredito'), ('?', '#a7a69f'))
    corpo = ''
    pico = ''
    if a.get('desenho'):
        pico += '<span class="pc"><b>desenho</b> %s</span>' % e(a['desenho'])
    if a.get('n'):
        pico += '<span class="pc"><b>n</b> %s</span>' % format(a['n'], ',d').replace(',', '.')
    if pico:
        corpo += '<div class="cp"><span class="rot">Método</span><div class="pico">%s</div></div>' % pico
    for k, rot in (('populacao', 'População'), ('intervencao', 'Intervenção'),
                   ('comparador', 'Comparador'), ('desfecho', 'Desfecho')):
        if a.get(k):
            corpo += '<div class="cp"><span class="rot">%s</span><span class="val">%s</span></div>' % (rot, e(a[k]))
    if a.get('resultado'):
        corpo += '<div class="cp"><span class="rot">Resultado</span><span class="val">%s</span></div>' % e(a['resultado'])
    if a.get('limitacoes') and a['limitacoes'] != '—':
        corpo += '<div class="cp"><span class="rot">Limitações</span><span class="val lim">%s</span></div>' % e(a['limitacoes'])
    if a.get('contraindicacoes'):
        corpo += '<div class="cp"><span class="rot">Contraindicações</span><span class="val lim">%s</span></div>' % e(a['contraindicacoes'])
    if a.get('aula'):
        corpo += '<div class="cp"><span class="rot">O que isto ensina</span><div class="aula">%s</div></div>' % e(a['aula'])
    tags = ''.join('<span class="tg">%s</span>' % CLASSE_ROT.get(c, c) for c in (a.get('classes') or []))
    tags += ''.join('<span class="tg">%s</span>' % e(x) for x in (a.get('ativos') or [])[:3])
    if tags:
        corpo += '<div class="tags">%s</div>' % tags

    cards += ('<article class="art" data-v="%s" data-c="%s" style="--v:%s">'
              '<header><div class="aut">%s</div><h3>%s</h3>'
              '<div class="rev"><b>%s</b> %s &middot; %s</div>'
              '<span class="vd">%s</span></header>'
              '<div class="corpo">%s</div></article>'
              % (a.get('veredito', ''), ' '.join(a.get('classes') or []), vc,
                 e(a['autores']), e(a['titulo']),
                 e(a['revista']), a.get('ano', ''), e(a.get('ref', '')), vr, corpo))

cnt = {}
for a in arts:
    cnt[a.get('veredito')] = cnt.get(a.get('veredito'), 0) + 1
leg = ''.join('<span><span class="dot" style="background:%s"></span><b>%d</b> %s</span>'
              % (VER[k][1], cnt[k], VER[k][0]) for k in VORD if cnt.get(k))
bar = ''.join('<i style="background:%s;width:%d%%"></i>'
              % (VER[k][1], round(100 * cnt[k] / max(len(arts), 1))) for k in VORD if cnt.get(k))

fbs = '<button class="fb on" data-f="todos">todos</button>'
for k in VORD:
    if cnt.get(k):
        fbs += '<button class="fb" data-f="v:%s" style="border-color:%s;color:%s">%s</button>' % (
            k, VER[k][1], VER[k][1], VER[k][0])

pagina = ("""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Artigos · ENGRAMA</title>
<style>%(css)s%(extra)s</style></head><body>
%(nav)s
<div class="wrap">
  <div class="trilha"><a href="index.html">Engrama</a> &middot; <a href="Injetaveis.html">Injet&aacute;veis</a> &middot; Artigos</div>
  <div class="tit"><span class="ic">&#128218;</span><h1>Artigos</h1></div>
  <p class="sub">O cat&aacute;logo de evid&ecirc;ncia. Um registro por artigo, com desenho, n, PICO, resultado e
  limita&ccedil;&atilde;o &mdash; n&atilde;o a cita&ccedil;&atilde;o solta. S&oacute; entra artigo <b>lido</b>: se o resultado est&aacute; vazio, ele n&atilde;o foi destilado.</p>

  <div class="barra">%(bar)s</div><div class="legenda">%(leg)s
    <span style="margin-left:auto">%(n)d artigos</span></div>

  <div class="aviso" style="background:#f7f6f2;border-color:var(--line);border-left-color:var(--gold);color:#57564e">
  <b>Veredito n&atilde;o &eacute; qualidade.</b> Um ensaio <b>negativo</b> bem feito vale mais que um positivo pequeno &mdash;
  o TACT2 e o ATESS s&atilde;o os dois artigos mais &uacute;teis deste cat&aacute;logo. <b>Descritivo</b> quer dizer que o estudo
  n&atilde;o testou hip&oacute;tese: farmacocin&eacute;tica, s&eacute;rie de casos, revis&atilde;o. N&atilde;o &eacute; defeito &mdash; &eacute; desenho.</div>

  <div class="find">
    <input id="q" type="search" placeholder="Buscar por autor, revista, molécula, desfecho…" autocomplete="off">
    <div class="filtros">%(fbs)s</div>
  </div>

  <div class="arts" id="lista">%(cards)s</div>
  <div class="empty" id="empty">nenhum artigo encontrado</div>

  <div class="foot">ENGRAMA &middot; cat&aacute;logo de evid&ecirc;ncia &middot; Dr. Paulo Guimar&atilde;es<br>
  Para acrescentar: <code>_artigos.json</code>, depois <code>python _gen_artigos.py</code></div>
</div>
<script>
(function(){
  var q=document.getElementById('q'), as=[].slice.call(document.querySelectorAll('.art')),
      empty=document.getElementById('empty'), f='todos';
  function n(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');}
  function run(){
    var t=n(q.value.trim()), c=0;
    as.forEach(function(a){
      var ok = (f==='todos') || (f.indexOf('v:')===0 && a.getAttribute('data-v')===f.slice(2));
      if(ok&&t) ok=n(a.textContent).indexOf(t)>=0;
      a.style.display=ok?'':'none'; if(ok)c++;
    });
    empty.style.display=c?'none':'block';
  }
  q.addEventListener('input',run);
  q.addEventListener('keydown',function(e){if(e.key==='Escape'){q.value='';run();}});
  [].slice.call(document.querySelectorAll('.fb')).forEach(function(b){
    b.onclick=function(){[].slice.call(document.querySelectorAll('.fb')).forEach(function(x){x.classList.remove('on');});
    b.classList.add('on');f=b.getAttribute('data-f');run();};
  });
  document.addEventListener('keydown',function(e){if(e.key==='/'&&document.activeElement!==q){e.preventDefault();q.focus();}});
})();
</script>
%(scripts)s
</body></html>""" % dict(css=CSS, extra=EXTRA, nav=nav('injetaveis'), bar=bar, leg=leg,
                         n=len(arts), fbs=fbs, cards=cards, scripts=SCRIPTS))

io.open('Artigos.html', 'w', encoding='utf-8').write(pagina)
print('Artigos.html — %d artigos | %s' % (len(arts), ' · '.join('%d %s' % (cnt[k], k) for k in VORD if cnt.get(k))))
