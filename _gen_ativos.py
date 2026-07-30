# -*- coding: utf-8 -*-
"""Gera a raiz de Injetáveis do ENGRAMA:

  Injetaveis.html          — índice das classes (as "pastas")
  Inj-<classe>.html        — uma página por classe, com as fichas dos ativos

Fonte: _injetaveis_ativos.json
"""
import io, json, re, html, os, unicodedata

A = json.load(io.open('_injetaveis_ativos.json', encoding='utf-8'))

def e(s): return html.escape(str(s or ''), quote=False)
def norm(s):
    s = unicodedata.normalize('NFD', s or '')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()

ST = {'consolidado': ('consolidado', '#3f7d5f'), 'em pesquisa': ('em pesquisa', '#b3841f'),
      'aguardando': ('aguardando', '#a7a69f')}
SORD = {'consolidado': 0, 'em pesquisa': 1, 'aguardando': 2}
CAMPOS = [('mecanismo','Mecanismo'), ('indicacoes','Indicações'), ('doses','Doses'),
          ('complicacoes','Complicações'), ('regulatorio','Regulatório'),
          ('evidencia','Pérola / evidência'), ('notas','Notas')]

# ícone e cor por classe
VISU = {
 'vit-b':('&#128138;','#b3841f'), 'vit-c':('&#127818;','#c0872e'), 'vit-lipo':('&#129370;','#b5623a'),
 'minerais':('&#9878;','#2f6f8f'), 'aa-ramificados':('&#128170;','#3f7d5f'), 'aa-outros':('&#129513;','#3f7d5f'),
 'mito':('&#9889;','#8a4b8f'), 'antiox':('&#128302;','#5a8f6b'), 'neuro':('&#129504;','#8a4b8f'),
 'perf':('&#128293;','#c2453a'), 'androgenos':('&#9794;','#c2453a'), 'mod-horm':('&#128137;','#a06a2c'),
 'gonado':('&#128142;','#8a4b8f'), 'hormonios':('&#129516;','#2f6f8f'), 'incretinas':('&#128138;','#3f7d5f'),
 'peptideos':('&#129516;','#8a4b8f'), 'anest':('&#128137;','#6a6a62'), 'osteo':('&#129355;','#b5623a'),
 'estetica':('&#128132;','#8a4b8f'), 'imuno':('&#128737;','#3f7d5f'), 'diversos':('&#128230;','#6a6a62'),
}

CSS_COMUM = """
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
"""

NAV = ('<nav class="topnav">'
       '<a href="index.html">&#129504; ENGRAMA</a>'
       '<a href="Esporte.html">Medicina do Esporte</a>'
       '<a href="Injetaveis.html"%s>&#128137; Injet&aacute;veis</a>'
       '<span class="sp"></span>%s'
       '</nav>')

SCRIPTS = ('<script src="/theme.js" defer></script>'
           '<script src="/pomodoro.js" defer></script>'
           '<script src="/annotations.js" defer></script>'
           '<script src="/cerebro-db.js" defer></script>'
           '<script src="/cerebro-ui.js" defer></script>')

# ══════════ PÁGINA POR CLASSE ══════════
def pagina_classe(g, vizinhos):
    ats = sorted(g['ativos'], key=lambda x: (SORD[x['status']], norm(x['nome'])))
    ico, cor = VISU.get(g['id'], ('&#128230;', '#6a6a62'))
    cons = sum(1 for a in ats if a['status'] == 'consolidado')
    pesq = sum(1 for a in ats if a['status'] == 'em pesquisa')
    agua = len(ats) - cons - pesq
    tot = max(len(ats), 1)
    pc, pp = round(100*cons/tot), round(100*pesq/tot)

    cards = ''
    for at in ats:
        st, stc = ST[at['status']]
        meta = ''
        if at.get('vias'): meta += '<span class="via">%s</span>' % e(at['vias'])
        if at.get('fonte'): meta += '<span class="fo">%s</span>' % e(at['fonte'])
        corpo = ''
        for k, rot in CAMPOS:
            if at.get(k): corpo += '<div class="cp"><span class="rot">%s</span><span class="val">%s</span></div>' % (rot, e(at[k]))
        if at.get('apresentacoes'):
            corpo += ('<div class="cp"><span class="rot">Apresentações no catálogo</span>'
                      '<span class="val ap">%s</span></div>' % '<br>'.join(e(x) for x in at['apresentacoes']))
        if at.get('artigos'):
            corpo += ('<div class="cp"><span class="rot">Artigos</span><span class="val">%s</span></div>'
                      % '<br>'.join(e(x) for x in at['artigos']))
        if not corpo: corpo = '<div class="vazio">sem conte&uacute;do ainda &mdash; aguardando pesquisa</div>'
        cards += ('<article class="at" data-s="%s"><header><h3>%s</h3>'
                  '<div class="meta">%s<span class="st" style="--s:%s">%s</span></div></header>'
                  '<div class="corpo">%s</div></article>'
                  % (at['status'].replace(' ','-'), e(at['nome']), meta, stc, st, corpo))

    irmas = ''.join('<a class="irma" href="Inj-%s.html">%s %s <b>%d</b></a>'
                    % (v['id'], VISU.get(v['id'],('&#128230;',''))[0], v['nome'], len(v['ativos']))
                    for v in vizinhos if v['id'] != g['id'])

    return ("""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(nome_txt)s · Injetáveis · ENGRAMA</title>
<style>%(css)s
.ativos{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:9px;align-items:start}
.at{border:1px solid var(--line);border-radius:10px;background:var(--card);border-left:4px solid var(--c);overflow:hidden}
.at header{padding:10px 13px 8px}
.at h3{margin:0 0 5px;font-size:14.5px;font-weight:800;line-height:1.3}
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
.tit{display:flex;align-items:center;gap:13px;margin-bottom:4px}
.tit .ic{font-size:32px}
.irmas{display:flex;flex-wrap:wrap;gap:6px;margin-top:30px;padding-top:16px;border-top:1px solid var(--line)}
.irma{font-family:var(--mono);font-size:11px;padding:6px 11px;border:1px solid var(--line);border-radius:16px;
  background:var(--card);color:var(--soft);text-decoration:none}
.irma:hover{border-color:var(--c);color:var(--ink)}
.irma b{color:#a7a69f;font-weight:600}
@media(max-width:640px){h1{font-size:28px}.ativos{grid-template-columns:1fr}}
</style></head><body>
%(nav)s
<div class="wrap" style="--c:%(cor)s">
  <div class="trilha"><a href="index.html">Engrama</a> &middot; <a href="Injetaveis.html">Injet&aacute;veis</a> &middot; %(nome)s</div>
  <div class="tit"><span class="ic">%(ico)s</span><h1>%(nome)s</h1></div>
  <p class="sub">%(n)d ativos nesta classe.</p>

  <div class="barra">
    <i style="background:#3f7d5f;width:%(pc)d%%"></i><i style="background:#b3841f;width:%(pp)d%%"></i>
    <i style="background:#d8d7d1;width:%(pa)d%%"></i></div>
  <div class="legenda">
    <span><span class="dot" style="background:#3f7d5f"></span><b>%(cons)d</b> consolidados</span>
    <span><span class="dot" style="background:#b3841f"></span><b>%(pesq)d</b> em pesquisa</span>
    <span><span class="dot" style="background:#d8d7d1"></span><b>%(agua)d</b> aguardando</span>
  </div>

  <div class="find">
    <input id="q" type="search" placeholder="Buscar nesta classe…" autocomplete="off">
    <div class="filtros">
      <button class="fb on" data-f="todos">todos</button>
      <button class="fb" data-f="consolidado">consolidados</button>
      <button class="fb" data-f="em-pesquisa">em pesquisa</button>
      <button class="fb" data-f="aguardando">aguardando</button>
    </div>
  </div>

  <div class="ativos" id="lista">%(cards)s</div>
  <div class="empty" id="empty">nada encontrado nesta classe</div>

  <div class="irmas">%(irmas)s</div>
  <div class="foot">ENGRAMA &middot; Injet&aacute;veis &middot; %(nome)s<br>
  Para preencher: <code>_injetaveis_ativos.json</code> &rarr; <code>%(gid)s</code> &rarr; ativo, depois <code>python _gen_ativos.py</code></div>
</div>
<script>
(function(){
  var q=document.getElementById('q'), as=[].slice.call(document.querySelectorAll('.at')),
      empty=document.getElementById('empty'), st='todos';
  function n(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');}
  function run(){
    var t=n(q.value.trim()), c=0;
    as.forEach(function(a){
      var ok=(st==='todos'||a.getAttribute('data-s')===st)&&(!t||n(a.textContent).indexOf(t)>=0);
      a.style.display=ok?'':'none'; if(ok)c++;
    });
    empty.style.display=c?'none':'block';
  }
  q.addEventListener('input',run);
  q.addEventListener('keydown',function(e){if(e.key==='Escape'){q.value='';run();}});
  [].slice.call(document.querySelectorAll('.fb')).forEach(function(b){
    b.onclick=function(){[].slice.call(document.querySelectorAll('.fb')).forEach(function(x){x.classList.remove('on');});
    b.classList.add('on');st=b.getAttribute('data-f');run();};
  });
  document.addEventListener('keydown',function(e){if(e.key==='/'&&document.activeElement!==q){e.preventDefault();q.focus();}});
})();
</script>
%(scripts)s
</body></html>""" % dict(css=CSS_COMUM, nav=NAV % (' class="on"', ''), nome=g['nome'],
        nome_txt=re.sub(r'&[a-z]+;','&',g['nome']), ico=ico, cor=cor, n=len(ats),
        cons=cons, pesq=pesq, agua=agua, pc=pc, pp=pp, pa=100-pc-pp,
        cards=cards, irmas=irmas, gid=g['id'], scripts=SCRIPTS))

# ══════════ ÍNDICE DAS CLASSES ══════════
grupos = [g for g in A['grupos'] if g['ativos']]
tot = sum(len(g['ativos']) for g in grupos)
CONS = sum(1 for g in grupos for a in g['ativos'] if a['status']=='consolidado')
PESQ = sum(1 for g in grupos for a in g['ativos'] if a['status']=='em pesquisa')
AGUA = tot - CONS - PESQ

pastas = ''
for g in grupos:
    ico, cor = VISU.get(g['id'], ('&#128230;', '#6a6a62'))
    c = sum(1 for a in g['ativos'] if a['status']=='consolidado')
    n = len(g['ativos'])
    pct = round(100*c/max(n,1))
    amostra = ' &middot; '.join(e(a['nome'])[:26] for a in g['ativos'][:3])
    pastas += ('<a class="pasta" href="Inj-%s.html" style="--c:%s">'
               '<span class="pi">%s</span>'
               '<span class="pn">%s</span>'
               '<span class="pa">%s</span>'
               '<span class="pb"><i style="width:%d%%"></i></span>'
               '<span class="pm"><b>%d</b> ativos &middot; %d consolidados</span>'
               '</a>' % (g['id'], cor, ico, g['nome'], amostra, pct, n, c))

indice = ("""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Injetáveis · ENGRAMA</title>
<style>%(css)s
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
.pb i{display:block;height:100%%;background:var(--c)}
.pm{font-family:var(--mono);font-size:10px;color:#a7a69f}
.pm b{color:var(--ink)}
@media(max-width:640px){h1{font-size:30px}.pastas{grid-template-columns:1fr}}
</style></head><body>
%(nav)s
<div class="wrap">
  <div class="trilha"><a href="index.html">Engrama</a> &middot; Injet&aacute;veis</div>
  <h1>Injet&aacute;veis</h1>
  <p class="sub">Os ativos organizados por classe. Cada classe &eacute; uma pasta &mdash; entre nela para ver as fichas e ir construindo o conte&uacute;do conforme a pesquisa avan&ccedil;a.</p>

  <div class="barra">
    <i style="background:#3f7d5f;width:%(pc)d%%"></i><i style="background:#b3841f;width:%(pp)d%%"></i>
    <i style="background:#d8d7d1;width:%(pa)d%%"></i></div>
  <div class="legenda">
    <span><span class="dot" style="background:#3f7d5f"></span><b>%(cons)d</b> consolidados</span>
    <span><span class="dot" style="background:#b3841f"></span><b>%(pesq)d</b> em pesquisa</span>
    <span><span class="dot" style="background:#d8d7d1"></span><b>%(agua)d</b> aguardando</span>
    <span style="margin-left:auto">%(tot)d ativos &middot; %(ng)d classes</span>
  </div>

  <div class="aviso"><b>Material de mentoria — não é bula.</b> Muitos destes ativos são manipulados e de uso off-label. Confirme registro, via e dose antes de qualquer prescrição.</div>

  <div class="pastas">%(pastas)s</div>

  <div class="foot">ENGRAMA &middot; raiz de Injet&aacute;veis &middot; Dr. Paulo Guimar&atilde;es<br>
  Fontes dos cat&aacute;logos: Essentia Injet&aacute;veis e Tabela Ortomolecular.</div>
</div>
%(scripts)s
</body></html>""" % dict(css=CSS_COMUM, nav=NAV % (' class="on"', ''), pastas=pastas,
        tot=tot, ng=len(grupos), cons=CONS, pesq=PESQ, agua=AGUA,
        pc=round(100*CONS/max(tot,1)), pp=round(100*PESQ/max(tot,1)),
        pa=100-round(100*CONS/max(tot,1))-round(100*PESQ/max(tot,1)), scripts=SCRIPTS))

io.open('Injetaveis.html','w',encoding='utf-8').write(indice)
for g in grupos:
    io.open('Inj-%s.html' % g['id'], 'w', encoding='utf-8').write(pagina_classe(g, grupos))

print('Injetaveis.html  (índice com %d pastas)' % len(grupos))
print('%d páginas de classe geradas' % len(grupos))
print('%d ativos | %d consolidados | %d em pesquisa | %d aguardando' % (tot, CONS, PESQ, AGUA))
