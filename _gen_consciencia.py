# -*- coding: utf-8 -*-
"""Gera a raiz Consciência do ENGRAMA:

  Consciencia.html — registros das consultas e reuniões, com busca e filtro

Fonte: _consciencia.json
Raiz OCULTA para o convidado (guestui.js). Nada identificável entra aqui.
"""
import io, json
from _engrama_ui import e, CSS, nav, SCRIPTS

C = json.load(io.open('_consciencia.json', encoding='utf-8'))

ST = {'destilado': ('destilado', '#3f7d5f'), 'a destilar': ('a destilar', '#b3841f')}
TIPO = {'consulta': ('&#129658;', '#2f6f8f'), 'retorno': ('&#128260;', '#5a8f6b'),
        'reunião': ('&#128172;', '#a06a2c'), 'monólogo': ('&#127908;', '#8a4b8f')}

EXTRA_CSS = """
.regs{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:10px;align-items:start}
.reg{border:1px solid var(--line);border-radius:11px;background:var(--card);border-left:4px solid var(--c);overflow:hidden}
.reg header{padding:12px 14px 9px}
.reg .cod{font-family:var(--mono);font-size:10px;color:#a7a69f;letter-spacing:.08em}
.reg h3{margin:3px 0 7px;font-size:15px;font-weight:800;line-height:1.3}
.reg .meta{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.reg .tp{font-family:var(--mono);font-size:9.5px;color:var(--c);background:#f2f1ed;border-radius:9px;padding:1px 8px}
.reg .st{font-family:var(--mono);font-size:9px;text-transform:uppercase;letter-spacing:.05em;color:var(--s);
  border:1px solid currentColor;border-radius:9px;padding:1px 6px;margin-left:auto}
.corpo{padding:0 14px 12px}
.cp{padding:7px 0;border-top:1px solid #f3f2ee}
.rot{display:block;font-family:var(--mono);font-size:9px;text-transform:uppercase;letter-spacing:.05em;color:#a7a69f;margin-bottom:3px}
.val{font-size:12.5px;line-height:1.5;color:#3a3a36}
.ens{font-size:13px;line-height:1.5;color:#2c4a3a;background:#f3f6f4;border-left:3px solid #3f7d5f;
  border-radius:0 7px 7px 0;padding:8px 11px}
.vira{font-family:var(--mono);font-size:10.5px;color:#8a4b8f}
.tags{display:flex;flex-wrap:wrap;gap:4px;margin-top:8px}
.tag{font-family:var(--mono);font-size:9.5px;color:var(--soft);background:#f2f1ed;border-radius:9px;padding:1px 8px}
.priv{background:#eef2f6;border:1px solid #d6e0e8;border-left:4px solid #2f6f8f;border-radius:9px;
  padding:11px 15px;font-size:12.5px;color:#2b4a5e;margin-bottom:18px}
.priv b{display:block;margin-bottom:3px}
@media(max-width:640px){.regs{grid-template-columns:1fr}}
"""

regs = sorted(C['registros'], key=lambda r: r.get('data', ''), reverse=True)
dest = sum(1 for r in regs if r['status'] == 'destilado')
adest = len(regs) - dest

cards = ''
for r in regs:
    ico, cor = TIPO.get(r['tipo'], ('&#128196;', '#6a6a62'))
    st, stc = ST.get(r['status'], ('?', '#a7a69f'))
    corpo = ''
    if r.get('resumo'):
        corpo += '<div class="cp"><span class="rot">Resumo</span><span class="val">%s</span></div>' % e(r['resumo'])
    if r.get('achados'):
        corpo += '<div class="cp"><span class="rot">Achados</span><span class="val">%s</span></div>' % e(r['achados'])
    if r.get('conduta'):
        corpo += '<div class="cp"><span class="rot">Conduta</span><span class="val">%s</span></div>' % e(r['conduta'])
    if r.get('ensinamento'):
        corpo += '<div class="cp"><span class="rot">O que isto ensina</span><div class="ens">%s</div></div>' % e(r['ensinamento'])
    if r.get('vira_aula'):
        corpo += '<div class="cp"><span class="rot">Vira aula em</span><span class="vira">%s</span></div>' % e(r['vira_aula'])
    if r.get('origem'):
        corpo += '<div class="cp"><span class="rot">Transcrição íntegra</span><span class="val" style="font-family:var(--mono);font-size:10.5px">%s</span></div>' % e(r['origem'])
    if r.get('tags'):
        corpo += '<div class="tags">%s</div>' % ''.join('<span class="tag">%s</span>' % e(t) for t in r['tags'])

    cards += ('<article class="reg" data-s="%s" data-t="%s" style="--c:%s">'
              '<header><span class="cod">%s &middot; %s</span><h3>%s</h3>'
              '<div class="meta"><span class="tp">%s %s</span>'
              '<span class="st" style="--s:%s">%s</span></div></header>'
              '<div class="corpo">%s</div></article>'
              % (r['status'].replace(' ', '-'), r['tipo'], cor,
                 e(r['id']), e(r.get('data', '')), e(r['tema']),
                 ico, e(r['tipo']), stc, st, corpo))

tipos = sorted(set(r['tipo'] for r in regs))
fbs = '<button class="fb on" data-f="todos">todos</button>'
fbs += ''.join('<button class="fb" data-f="t:%s">%s</button>' % (t, t) for t in tipos)
fbs += '<button class="fb" data-f="s:a-destilar">a destilar</button><button class="fb" data-f="s:destilado">destilados</button>'

pagina = ("""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Consciência · ENGRAMA</title>
<style>%(css)s%(extra)s</style></head><body>
%(nav)s
<div class="wrap">
  <div class="trilha"><a href="index.html">Engrama</a> &middot; Consci&ecirc;ncia</div>
  <div class="tit"><span class="ic">&#128173;</span><h1>Consci&ecirc;ncia</h1></div>
  <p class="sub">O que a pr&aacute;tica ensina. Cada consulta vira um registro destilado &mdash; e cada registro aponta
  para a aula da <a href="Mentoria.html" style="color:var(--gold)">Mentoria</a> que ele sustenta.</p>

  <div class="priv"><b>&#128274; Raiz privada &mdash; s&oacute; o dono acessa</b>
  Dado de sa&uacute;de &eacute; dado pessoal sens&iacute;vel (LGPD, art. 11). Aqui mora apenas o <b>destilado</b>, sob c&oacute;digo.
  Sem nome, sem nascimento, sem CPF, sem telefone, sem nada que permita reconhecer a pessoa.
  A transcri&ccedil;&atilde;o &iacute;ntegra fica no Drive e n&atilde;o &eacute; copiada para c&aacute;.</div>

  <div class="barra">
    <i style="background:#3f7d5f;width:%(pd)d%%"></i><i style="background:#b3841f;width:%(pa)d%%"></i></div>
  <div class="legenda">
    <span><span class="dot" style="background:#3f7d5f"></span><b>%(dest)d</b> destilados</span>
    <span><span class="dot" style="background:#b3841f"></span><b>%(adest)d</b> a destilar</span>
    <span style="margin-left:auto">%(n)d registros</span></div>

  <div class="find">
    <input id="q" type="search" placeholder="Buscar nos registros…" autocomplete="off">
    <div class="filtros">%(fbs)s</div>
  </div>

  <div class="regs" id="lista">%(cards)s</div>
  <div class="empty" id="empty">nenhum registro encontrado</div>

  <div class="foot">ENGRAMA &middot; raiz de Consci&ecirc;ncia &middot; Dr. Paulo Guimar&atilde;es<br>
  Para editar: <code>_consciencia.json</code>, depois <code>python _gen_consciencia.py</code></div>
</div>
<script>
(function(){
  var q=document.getElementById('q'), rs=[].slice.call(document.querySelectorAll('.reg')),
      empty=document.getElementById('empty'), f='todos';
  function n(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');}
  function run(){
    var t=n(q.value.trim()), c=0;
    rs.forEach(function(r){
      var ok=true;
      if(f.indexOf('t:')===0) ok = r.getAttribute('data-t')===f.slice(2);
      else if(f.indexOf('s:')===0) ok = r.getAttribute('data-s')===f.slice(2);
      if(ok && t) ok = n(r.textContent).indexOf(t)>=0;
      r.style.display=ok?'':'none'; if(ok)c++;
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
</body></html>""" % dict(css=CSS, extra=EXTRA_CSS, nav=nav('consciencia'), cards=cards, fbs=fbs,
                         n=len(regs), dest=dest, adest=adest,
                         pd=round(100 * dest / max(len(regs), 1)),
                         pa=100 - round(100 * dest / max(len(regs), 1)), scripts=SCRIPTS))

io.open('Consciencia.html', 'w', encoding='utf-8').write(pagina)
print('Consciencia.html gerada — %d registros (%d destilados, %d a destilar)' % (len(regs), dest, adest))
