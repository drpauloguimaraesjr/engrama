# -*- coding: utf-8 -*-
"""Gera Injetaveis.html a partir de _injetaveis_ativos.json.

Cruza cada ativo com as 121 fichas já produzidas e marca o status:
  consolidado    — já tem conteúdo aprofundado
  em pesquisa    — tem material parcial
  aguardando     — só o nome, via e apresentação dos catálogos
"""
import io, json, re, html, os, unicodedata

A = json.load(io.open('_injetaveis_ativos.json', encoding='utf-8'))
SRC = r'C:\Users\paulo\AppData\Local\Temp\claude\C--Users-paulo-medicina-do-esporte-livros-e-aulas-de-aprendizado\04132b9a-e4d9-4457-a67a-e509838c93bd\tasks\w7kxdz6j3.output'

def norm(s):
    s = unicodedata.normalize('NFD', s or '')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()

# ── carrega as 121 fichas já prontas (se existirem) ──
FICHAS = []
if os.path.exists(SRC):
    R = json.load(io.open(SRC, encoding='utf-8'))['result']
    for t in R['territorios']:
        for f in t['agentes']:
            FICHAS.append(f)

def casa(ativo, ficha):
    a, f = norm(ativo), norm(ficha['nome'])
    if not a or len(a) < 4: return False
    # o nome do ativo aparece inteiro no nome da ficha, ou vice-versa
    return (' %s ' % a) in (' %s ' % f) or (' %s ' % f) in (' %s ' % a)

vinc = 0
for g in A['grupos']:
    for at in g['ativos']:
        for f in FICHAS:
            if casa(at['nome'], f):
                at['mecanismo']    = at['mecanismo']    or f.get('mecanismo','')
                at['indicacoes']   = at['indicacoes']   or f.get('indicacoes','')
                at['doses']        = at['doses']        or f.get('doses','')
                at['complicacoes'] = at['complicacoes'] or f.get('complicacoes','')
                at['regulatorio']  = at['regulatorio']  or f.get('regulatorio','')
                at['evidencia']    = at['evidencia']    or f.get('perola','')
                at['status'] = 'consolidado'
                vinc += 1
                break
        if at['status'] != 'consolidado':
            preenchidos = sum(1 for k in ('mecanismo','indicacoes','doses','complicacoes','regulatorio') if at.get(k))
            at['status'] = 'em pesquisa' if preenchidos else 'aguardando'

json.dump(A, io.open('_injetaveis_ativos.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)

def e(s): return html.escape(str(s or ''), quote=False)
ST = {'consolidado':('consolidado','#3f7d5f'), 'em pesquisa':('em pesquisa','#b3841f'), 'aguardando':('aguardando','#a7a69f')}
CAMPOS = [('mecanismo','Mecanismo'),('indicacoes','Indicações'),('doses','Doses'),
          ('complicacoes','Complicações'),('regulatorio','Regulatório'),('evidencia','Pérola / evidência'),('notas','Notas')]

secs, tot, cons, pesq, aguard = '', 0, 0, 0, 0
for g in A['grupos']:
    ats = sorted(g['ativos'], key=lambda x: ({'consolidado':0,'em pesquisa':1,'aguardando':2}[x['status']], norm(x['nome'])))
    if not ats: continue
    tot += len(ats)
    cards = ''
    for at in ats:
        st, stc = ST[at['status']]
        if at['status']=='consolidado': cons += 1
        elif at['status']=='em pesquisa': pesq += 1
        else: aguard += 1
        meta = []
        if at.get('vias'): meta.append('<span class="via">%s</span>' % e(at['vias']))
        if at.get('fonte'): meta.append('<span class="fo">%s</span>' % e(at['fonte']))
        corpo = ''
        for k, rot in CAMPOS:
            v = at.get(k)
            if v: corpo += '<div class="cp"><span class="rot">%s</span><span class="val">%s</span></div>' % (rot, e(v))
        if at.get('apresentacoes'):
            corpo += ('<div class="cp"><span class="rot">Apresentações no catálogo</span><span class="val ap">%s</span></div>'
                      % '<br>'.join(e(x) for x in at['apresentacoes']))
        if at.get('artigos'):
            corpo += ('<div class="cp"><span class="rot">Artigos</span><span class="val">%s</span></div>'
                      % '<br>'.join(e(x) for x in at['artigos']))
        if not corpo:
            corpo = '<div class="vazio">sem conteúdo ainda &mdash; aguardando pesquisa</div>'
        cards += ('<article class="at" data-s="%s"><header><h3>%s</h3>'
                  '<div class="meta">%s<span class="st" style="--s:%s">%s</span></div></header>'
                  '<div class="corpo">%s</div></article>'
                  % (at['status'].replace(' ','-'), e(at['nome']), ''.join(meta), stc, st, corpo))
    secs += ('<section class="grupo" id="g-%s"><div class="gh"><h2>%s</h2>'
             '<span class="gc">%d</span></div><div class="ativos">%s</div></section>'
             % (g['id'], g['nome'], len(ats), cards))

HTML = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Injetáveis · ENGRAMA</title>
<style>
@import url("https://api.fontshare.com/v2/css?f[]=satoshi@400,500,700,900&display=swap");
:root{--bg:#f6f6f4;--ink:#1c1c1a;--soft:#57564e;--gold:#c0872e;--line:#e7e6e2;--card:#fff;--red:#c2453a;--green:#3f7d5f;
--sans:'Satoshi',system-ui,sans-serif;--mono:'IBM Plex Mono',ui-monospace,monospace}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);line-height:1.55}
.topnav{display:flex;flex-wrap:wrap;gap:16px;align-items:center;padding:14px 22px;border-bottom:1px solid var(--line);font-family:var(--mono);font-size:12px}
.topnav a{color:var(--soft);text-decoration:none}.topnav a:hover{color:var(--ink)}
.topnav a.on{color:var(--ink);font-weight:700}
.wrap{max-width:1200px;margin:0 auto;padding:28px 22px 90px}
.eyebrow{font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold)}
h1{font-weight:900;font-size:40px;margin:8px 0 6px;letter-spacing:-.02em}
.sub{color:var(--soft);font-size:15px;margin:0 0 14px;max-width:60em}
.barra{display:flex;gap:2px;height:8px;border-radius:5px;overflow:hidden;margin:14px 0 6px;background:#e7e6e2}
.barra i{display:block;height:100%}
.legenda{display:flex;gap:16px;font-family:var(--mono);font-size:11px;color:var(--soft);flex-wrap:wrap;margin-bottom:16px}
.legenda b{font-weight:700}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:5px;vertical-align:middle}
.aviso{background:#fbeeec;border:1px solid #eecfc9;border-left:4px solid var(--red);border-radius:9px;padding:11px 15px;font-size:13px;margin-bottom:18px;color:#7a3228}
.find{position:sticky;top:0;z-index:20;background:var(--bg);padding:12px 0 10px;border-bottom:1px solid var(--line);margin-bottom:4px}
#q{width:100%;font-family:var(--sans);font-size:15px;padding:11px 14px;border:1px solid var(--line);border-radius:10px;background:var(--card);outline:none}
#q:focus{border-color:var(--gold);box-shadow:0 0 0 3px rgba(192,135,46,.13)}
.filtros{display:flex;flex-wrap:wrap;gap:6px;margin-top:9px}
.fb{font-family:var(--mono);font-size:11px;padding:5px 11px;border:1px solid var(--line);border-radius:16px;background:var(--card);color:var(--soft);cursor:pointer}
.fb.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.grupo{margin:26px 0 0}
.gh{display:flex;align-items:baseline;gap:10px;padding-bottom:7px;border-bottom:2px solid var(--ink);margin-bottom:11px}
.gh h2{font-size:19px;font-weight:900;margin:0}
.gh .gc{margin-left:auto;font-family:var(--mono);font-size:11px;color:#a7a69f;background:#efece4;border-radius:10px;padding:1px 9px}
.ativos{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:9px;align-items:start}
.at{border:1px solid var(--line);border-radius:10px;background:var(--card);overflow:hidden}
.at header{padding:10px 13px 8px}
.at h3{margin:0 0 5px;font-size:14px;font-weight:800;line-height:1.3}
.at .meta{display:flex;flex-wrap:wrap;gap:5px;align-items:center}
.at .via{font-family:var(--mono);font-size:9.5px;color:#2f6f8f;background:#eaf2f6;border-radius:9px;padding:1px 7px}
.at .fo{font-family:var(--mono);font-size:9.5px;color:#a7a69f}
.at .st{font-family:var(--mono);font-size:9px;text-transform:uppercase;letter-spacing:.05em;color:var(--s);border:1px solid currentColor;border-radius:9px;padding:1px 6px;margin-left:auto}
.corpo{padding:0 13px 11px}
.cp{padding:6px 0;border-top:1px solid #f3f2ee}
.rot{display:block;font-family:var(--mono);font-size:9px;text-transform:uppercase;letter-spacing:.05em;color:#a7a69f;margin-bottom:2px}
.val{font-size:12px;line-height:1.48;color:#3a3a36}
.val.ap{font-family:var(--mono);font-size:10.5px;color:var(--soft)}
.vazio{font-size:11.5px;color:#b8b7af;font-style:italic;padding:7px 0 2px;border-top:1px solid #f3f2ee}
.empty{display:none;padding:30px;text-align:center;color:#a7a69f;font-family:var(--mono);font-size:13px}
.foot{margin-top:36px;padding-top:14px;border-top:1px solid var(--line);font-family:var(--mono);font-size:11px;color:#a7a69f;line-height:1.7}
@media(max-width:640px){h1{font-size:30px}.ativos{grid-template-columns:1fr}}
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
  <p class="sub">Os ativos injet&aacute;veis, agrupados por classe. Cada um &eacute; uma ficha que vai sendo constru&iacute;da &agrave; medida que a pesquisa avan&ccedil;a &mdash; via e apresenta&ccedil;&atilde;o v&ecirc;m dos cat&aacute;logos; mecanismo, evid&ecirc;ncia, doses e regulat&oacute;rio v&ecirc;m dos artigos.</p>

  <div class="barra">
    <i style="background:#3f7d5f;width:__PC__%"></i>
    <i style="background:#b3841f;width:__PP__%"></i>
    <i style="background:#d8d7d1;width:__PA__%"></i>
  </div>
  <div class="legenda">
    <span><span class="dot" style="background:#3f7d5f"></span><b>__CONS__</b> consolidados</span>
    <span><span class="dot" style="background:#b3841f"></span><b>__PESQ__</b> em pesquisa</span>
    <span><span class="dot" style="background:#d8d7d1"></span><b>__AGUA__</b> aguardando</span>
    <span style="margin-left:auto">__TOT__ ativos &middot; __NG__ classes</span>
  </div>

  <div class="aviso"><b>Material de mentoria — não é bula.</b> Muitos destes ativos são manipulados e de uso off-label. Confirme registro, via e dose antes de qualquer prescrição.</div>

  <div class="find">
    <input id="q" type="search" placeholder="Buscar ativo — ex.: glutationa, magnésio, NAD, taurina…" autocomplete="off">
    <div class="filtros">
      <button class="fb on" data-f="todos">todos</button>
      <button class="fb" data-f="consolidado">consolidados</button>
      <button class="fb" data-f="em-pesquisa">em pesquisa</button>
      <button class="fb" data-f="aguardando">aguardando pesquisa</button>
    </div>
  </div>

  <div id="all">__SECS__</div>
  <div class="empty" id="empty">nada encontrado</div>

  <div class="foot">ENGRAMA &middot; raiz de Injet&aacute;veis &middot; Dr. Paulo Guimar&atilde;es<br>
  Fontes dos cat&aacute;logos: Essentia Injet&aacute;veis e Tabela Ortomolecular.<br>
  Para preencher: <code>_injetaveis_ativos.json</code> &rarr; ativo &rarr; campos + <code>artigos[]</code>, depois <code>python _gen_ativos.py</code></div>
</div>
<script>
(function(){
  var q=document.getElementById('q'), grs=[].slice.call(document.querySelectorAll('.grupo')),
      empty=document.getElementById('empty'), st='todos';
  function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');}
  function run(){
    var t=norm(q.value.trim()), achou=0;
    grs.forEach(function(g){
      var as=[].slice.call(g.querySelectorAll('.at')), n=0;
      as.forEach(function(a){
        var okS = st==='todos' || a.getAttribute('data-s')===st;
        var okT = !t || norm(a.textContent).indexOf(t)>=0;
        var hit = okS && okT;
        a.style.display=hit?'':'none'; if(hit) n++;
      });
      g.style.display=n?'':'none'; achou+=n;
    });
    empty.style.display=achou?'none':'block';
  }
  q.addEventListener('input',run);
  q.addEventListener('keydown',function(e){ if(e.key==='Escape'){q.value='';run();} });
  [].slice.call(document.querySelectorAll('.fb')).forEach(function(b){
    b.onclick=function(){
      [].slice.call(document.querySelectorAll('.fb')).forEach(function(x){x.classList.remove('on');});
      b.classList.add('on'); st=b.getAttribute('data-f'); run();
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
pc = round(100*cons/max(tot,1)); pp = round(100*pesq/max(tot,1)); pa = 100-pc-pp
io.open('Injetaveis.html','w',encoding='utf-8').write(
  HTML.replace('__SECS__',secs).replace('__TOT__',str(tot))
      .replace('__NG__',str(sum(1 for g in A['grupos'] if g['ativos'])))
      .replace('__CONS__',str(cons)).replace('__PESQ__',str(pesq)).replace('__AGUA__',str(aguard))
      .replace('__PC__',str(pc)).replace('__PP__',str(pp)).replace('__PA__',str(pa)))
print('vinculados às fichas prontas: %d' % vinc)
print('Injetaveis.html: %d ativos | %d consolidados | %d em pesquisa | %d aguardando' % (tot, cons, pesq, aguard))
