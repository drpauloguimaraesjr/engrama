# -*- coding: utf-8 -*-
"""Gera Injetaveis.html a partir de _injetaveis_grupos.json.

Para ADICIONAR conteúdo: inclua itens no array "itens" do grupo desejado
em _injetaveis_grupos.json e rode este script.
"""
import json, io, re, html

G = json.load(io.open('_injetaveis_grupos.json', encoding='utf-8'))

def e(s): return html.escape(str(s or ''), quote=False)

NIV = {'essencial': ('essencial', '#c2453a'), 'importante': ('importante', '#b3841f'),
       'avancado': ('avançado', '#6a6a62')}
ORD = {'essencial': 0, 'importante': 1, 'avancado': 2}
CAMPOS = [('mecanismo','Mecanismo','&#9881;'), ('apresentacao','Apresentação &amp; diluição','&#129514;'),
          ('indicacoes','Indicações &amp; evidência','&#128203;'), ('tecnica','Técnica','&#128137;'),
          ('doses','Doses','&#128290;'), ('complicacoes','Complicações &amp; manejo','&#9888;'),
          ('risco_anatomico','Anatomia de risco','&#128721;'), ('regulatorio','Regulatório','&#9878;')]

def ficha(a):
    nlab, ncor = NIV.get(a.get('nivel','avancado'), NIV['avancado'])
    cps = ''
    for k, rot, ic in CAMPOS:
        v = a.get(k)
        if not v or not str(v).strip() or str(v).strip() == '-': continue
        cls = ' crit' if k in ('complicacoes','risco_anatomico') else (' reg' if k=='regulatorio' else '')
        cps += '<div class="cp%s"><span class="rot">%s %s</span><span class="val">%s</span></div>' % (cls, ic, rot, e(v))
    per = '<div class="per">&#128161; %s</div>' % e(a['perola']) if a.get('perola') else ''
    return ('<article class="fic" data-n="%s"><header><h3>%s</h3><span class="cl">%s</span>'
            '<span class="niv" style="--n:%s">%s</span></header><div class="corpo">%s%s</div></article>'
            % (a.get('nivel','avancado'), e(a['nome']), e(a.get('classe','')), ncor, nlab, cps, per))

secs, tot, vazios = '', 0, 0
for T in G['territorios']:
    grupos_html = ''
    n_terr = 0
    for gr in T['grupos']:
        itens = sorted(gr.get('itens', []), key=lambda a: (ORD.get(a.get('nivel','avancado'),3), a.get('nome','')))
        n = len(itens); n_terr += n; tot += n
        if n == 0: vazios += 1
        nota = ('<span class="gn">%s</span>' % gr['nota']) if gr.get('nota') else ''
        if itens:
            corpo = '<div class="fichas">%s</div>' % ''.join(ficha(a) for a in itens)
        else:
            corpo = ('<div class="prat"><span>prateleira vazia</span>'
                     '<code>_injetaveis_grupos.json &rarr; %s &rarr; itens[]</code></div>' % gr['id'])
        grupos_html += ('<section class="grupo" id="g-%s"><div class="gh">'
                        '<h3>%s</h3>%s<span class="gc">%s</span></div>%s</section>'
                        % (gr['id'], gr['nome'], nota,
                           ('%d' % n) if n else '&mdash;', corpo))
    secs += ('<section class="terr" style="--c:%s" id="t-%s"><div class="th"><span class="te">%s</span>'
             '<div><h2>%s</h2><p>%s</p></div><span class="tc">%d ficha(s) &middot; %d grupos</span></div>%s</section>'
             % (T['cor'], T['id'], T['icone'], T['nome'], T.get('descricao',''),
                n_terr, len(T['grupos']), grupos_html))

n_grupos = sum(len(t['grupos']) for t in G['territorios'])

HTML = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Injetáveis · ENGRAMA</title>
<style>
@import url("https://api.fontshare.com/v2/css?f[]=satoshi@400,500,700,900&display=swap");
:root{--bg:#f6f6f4;--ink:#1c1c1a;--soft:#57564e;--gold:#c0872e;--line:#e7e6e2;--card:#fff;--red:#c2453a;
--sans:'Satoshi',system-ui,sans-serif;--mono:'IBM Plex Mono',ui-monospace,monospace}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);line-height:1.55}
.topnav{display:flex;flex-wrap:wrap;gap:16px;align-items:center;padding:14px 22px;border-bottom:1px solid var(--line);font-family:var(--mono);font-size:12px}
.topnav a{color:var(--soft);text-decoration:none}.topnav a:hover{color:var(--ink)}
.topnav a.on{color:var(--ink);font-weight:700}
.wrap{max-width:1180px;margin:0 auto;padding:28px 22px 90px}
.eyebrow{font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold)}
h1{font-weight:900;font-size:40px;margin:8px 0 6px;letter-spacing:-.02em}
.sub{color:var(--soft);font-size:15px;margin:0 0 6px;max-width:62em}
.stats{font-family:var(--mono);font-size:11.5px;color:#a7a69f;margin-bottom:16px}
.aviso{background:#fbeeec;border:1px solid #eecfc9;border-left:4px solid var(--red);border-radius:9px;padding:11px 15px;font-size:13px;margin-bottom:18px;color:#7a3228}
.aviso b{color:#5c241c}
.find{position:sticky;top:0;z-index:20;background:var(--bg);padding:12px 0 10px;border-bottom:1px solid var(--line);margin-bottom:4px}
#q{width:100%;font-family:var(--sans);font-size:15px;padding:11px 14px;border:1px solid var(--line);border-radius:10px;background:var(--card);outline:none}
#q:focus{border-color:var(--gold);box-shadow:0 0 0 3px rgba(192,135,46,.13)}
.filtros{display:flex;flex-wrap:wrap;gap:6px;margin-top:9px}
.fb{font-family:var(--mono);font-size:11px;padding:5px 11px;border:1px solid var(--line);border-radius:16px;background:var(--card);color:var(--soft);cursor:pointer}
.fb.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.terr{margin:30px 0 0}
.th{display:flex;align-items:center;gap:12px;padding-bottom:8px;border-bottom:2px solid var(--c);margin-bottom:6px}
.th .te{font-size:26px}
.th h2{font-size:22px;font-weight:900;margin:0;color:var(--c)}
.th p{margin:0;font-size:12.5px;color:var(--soft)}
.th .tc{margin-left:auto;font-family:var(--mono);font-size:10.5px;color:#a7a69f;text-align:right}
.grupo{margin:14px 0 0}
.gh{display:flex;align-items:baseline;gap:9px;padding:5px 0 6px;border-bottom:1px dashed #ded9cc;margin-bottom:9px}
.gh h3{margin:0;font-size:15.5px;font-weight:800}
.gh .gn{font-size:12px;color:#a7a69f}
.gh .gc{margin-left:auto;font-family:var(--mono);font-size:11px;color:#a7a69f;background:#efece4;border-radius:10px;padding:1px 9px}
.prat{border:1px dashed #d8d3c4;border-radius:9px;padding:13px 15px;background:#fbfaf7;
  display:flex;align-items:center;gap:11px;flex-wrap:wrap}
.prat span{font-size:12.5px;color:#a7a69f;font-style:italic}
.prat code{font-family:var(--mono);font-size:10.5px;color:#8b8a82;background:#f2f0ea;padding:2px 7px;border-radius:5px}
.fichas{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:11px;align-items:start}
.fic{border:1px solid var(--line);border-radius:11px;background:var(--card);border-left:4px solid var(--c);overflow:hidden}
.fic header{padding:11px 14px 9px;border-bottom:1px solid #f2f1ed}
.fic h3{margin:0 0 3px;font-size:15px;font-weight:800;line-height:1.28}
.fic .cl{font-size:11.5px;color:var(--soft);display:block;margin-bottom:5px}
.fic .niv{font-family:var(--mono);font-size:9.5px;text-transform:uppercase;letter-spacing:.06em;color:var(--n);border:1px solid currentColor;border-radius:10px;padding:1px 7px}
.corpo{padding:4px 14px 12px}
.cp{padding:7px 0;border-bottom:1px solid #f5f4f0}
.cp:last-child{border:0}
.rot{display:block;font-family:var(--mono);font-size:9.5px;text-transform:uppercase;letter-spacing:.05em;color:#a7a69f;margin-bottom:2px}
.val{font-size:12.5px;line-height:1.5;color:#3a3a36}
.cp.crit .rot{color:var(--red)} .cp.crit .val{color:#7a3228}
.cp.reg .rot{color:#7a6a2c}
.cp.reg .val{background:#fdf9ee;display:block;padding:5px 8px;border-radius:6px;border:1px solid #eee3c8}
.per{margin-top:9px;background:#f4f6fd;border:1px solid #dbe2f5;border-radius:8px;padding:8px 10px;font-size:12.5px;color:#2b3a63;line-height:1.45}
.empty{display:none;padding:30px;text-align:center;color:#a7a69f;font-family:var(--mono);font-size:13px}
.foot{margin-top:36px;padding-top:14px;border-top:1px solid var(--line);font-family:var(--mono);font-size:11px;color:#a7a69f;line-height:1.7}
@media(max-width:640px){h1{font-size:30px}.fichas{grid-template-columns:1fr}}
</style></head><body>
<nav class="topnav">
  <a href="index.html">&larr; Central</a>
  <a href="Cerebro.html">&#129504; Medicina do Esporte</a>
  <a href="Injetaveis.html" class="on">&#128137; Injet&aacute;veis</a>
  <a href="Baixar-PDFs.html">&#11015; PDFs</a>
</nav>
<div class="wrap">
  <div class="eyebrow">ENGRAMA &middot; raiz de mentoria</div>
  <h1>Injet&aacute;veis</h1>
  <p class="sub">Estrutura por grupo. Cada ficha traz <b>mecanismo, apresenta&ccedil;&atilde;o, indica&ccedil;&otilde;es com n&iacute;vel de evid&ecirc;ncia, t&eacute;cnica, doses, complica&ccedil;&otilde;es e manejo, anatomia de risco e o recorte regulat&oacute;rio</b>.</p>
  <div class="stats">__TOT__ fichas &middot; __NG__ grupos em __NT__ territ&oacute;rios &middot; __VZ__ prateleiras aguardando conte&uacute;do</div>

  <div class="aviso"><b>Material de mentoria — não é bula nem protocolo institucional.</b> Doses, diluições e vias devem ser conferidas na bula vigente antes de qualquer aplicação. O regulatório muda: confirme registro na ANVISA e a Lista WADA do ano corrente.</div>

  <div class="find">
    <input id="q" type="search" placeholder="Buscar em tudo — ex.: hialuronidase, glabela, magnésio, WADA…" autocomplete="off">
    <div class="filtros">
      <button class="fb on" data-f="todos">todos</button>
      <button class="fb" data-f="essencial">essencial</button>
      <button class="fb" data-f="importante">importante</button>
      <button class="fb" data-f="avancado">avançado</button>
      <button class="fb" data-f="vazios">prateleiras vazias</button>
    </div>
  </div>

  <div id="all">__SECS__</div>
  <div class="empty" id="empty">nada encontrado</div>

  <div class="foot">ENGRAMA &middot; raiz de Injet&aacute;veis &middot; Dr. Paulo Guimar&atilde;es<br>
  Para adicionar conte&uacute;do: <code>_injetaveis_grupos.json</code> &rarr; grupo &rarr; <code>itens[]</code>, depois <code>python _gen_injetaveis2.py</code></div>
</div>
<script>
(function(){
  var q=document.getElementById('q'), terrs=[].slice.call(document.querySelectorAll('.terr')),
      empty=document.getElementById('empty'), modo='todos';
  function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');}
  function run(){
    var t=norm(q.value.trim()), achou=0;
    terrs.forEach(function(sec){
      var gs=[].slice.call(sec.querySelectorAll('.grupo')), vis=0;
      gs.forEach(function(g){
        var fs=[].slice.call(g.querySelectorAll('.fic')), prat=g.querySelector('.prat'), n=0;
        fs.forEach(function(f){
          var okN = (modo==='todos'||modo==='vazios') || f.getAttribute('data-n')===modo;
          var okT = !t || norm(f.textContent).indexOf(t)>=0;
          var hit = okN && okT;
          f.style.display=hit?'':'none'; if(hit) n++;
        });
        var gtxt = norm(g.querySelector('.gh').textContent);
        var mostra;
        if(modo==='vazios'){ mostra = !!prat && (!t || gtxt.indexOf(t)>=0); }
        else if(prat){ mostra = !t || gtxt.indexOf(t)>=0; }
        else { mostra = n>0; }
        g.style.display = mostra?'':'none';
        if(mostra) vis++; achou += n + (mostra&&prat?1:0);
      });
      sec.style.display = vis?'':'none';
    });
    empty.style.display = achou?'none':'block';
  }
  q.addEventListener('input',run);
  q.addEventListener('keydown',function(e){ if(e.key==='Escape'){q.value='';run();} });
  [].slice.call(document.querySelectorAll('.fb')).forEach(function(b){
    b.onclick=function(){
      [].slice.call(document.querySelectorAll('.fb')).forEach(function(x){x.classList.remove('on');});
      b.classList.add('on'); modo=b.getAttribute('data-f'); run();
    };
  });
  document.addEventListener('keydown',function(e){ if(e.key==='/'&&document.activeElement!==q){e.preventDefault();q.focus();} });
})();
</script>
<script src="/theme.js" defer></script>
<script src="/pomodoro.js" defer></script>
<script src="/annotations.js" defer></script>
<script src="/cerebro-db.js" defer></script>
<script src="/cerebro-ui.js" defer></script>
</body></html>"""
io.open('Injetaveis.html','w',encoding='utf-8').write(
    HTML.replace('__SECS__',secs).replace('__TOT__',str(tot))
        .replace('__NG__',str(n_grupos)).replace('__NT__',str(len(G['territorios'])))
        .replace('__VZ__',str(vazios)))
print('Injetaveis.html: %d fichas | %d grupos | %d prateleiras vazias' % (tot, n_grupos, vazios))
