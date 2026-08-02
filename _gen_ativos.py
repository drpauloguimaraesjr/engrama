# -*- coding: utf-8 -*-
"""Gera a raiz de Injetáveis do ENGRAMA:

  Injetaveis.html          — índice das classes (as "pastas")
  Inj-<classe>.html        — uma página por classe, com as fichas dos ativos

Fonte: _injetaveis_ativos.json
"""
import io, json, re, html, os, unicodedata
from _engrama_ui import e, norm, CSS as CSS_COMUM, nav, SCRIPTS

A = json.load(io.open('_injetaveis_ativos.json', encoding='utf-8'))

ST = {'consolidado': ('consolidado', '#3f7d5f'), 'em pesquisa': ('em pesquisa', '#b3841f'),
      'aguardando': ('aguardando', '#a7a69f')}

# nível de evidência PARA A VIA PARENTERAL, em humanos. Ver _niveis.py.
NIV = {
 'f3+':  ('fase III +', '#2f7d4f'), 'f3-':  ('fase III &minus;', '#c2453a'),
 'ecr':  ('ECR pequeno', '#2f6f8f'), 'guia': ('diretriz', '#a06a2c'),
 'obs':  ('uso consagrado', '#7a6a52'), 'pre':  ('pr&eacute;-cl&iacute;nico', '#8a8a80'),
 'zero': ('sem dado parenteral', '#a7a69f'), 'nao':  ('desaconselhado', '#8c2f26'),
 '?':    ('n&iacute;vel a definir', '#c9c8c1'),
}
NORD = {'f3+': 0, 'f3-': 1, 'ecr': 2, 'guia': 3, 'obs': 4, 'pre': 5, 'zero': 6, 'nao': 7, '?': 8}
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




# ══════════ PÁGINA POR CLASSE ══════════
def pagina_classe(g, vizinhos):
    # consolidadas primeiro; dentro delas, do fase III ao deserto
    ats = sorted(g['ativos'], key=lambda x: (SORD[x['status']],
                                             NORD.get(x.get('nivel') or '?', 8),
                                             norm(x['nome'])))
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
        # selo de nível vem primeiro: é o que decide como o ativo vira aula
        if at['status'] == 'consolidado':
            nv = at.get('nivel') or '?'
            nrot, ncor = NIV[nv]
            corpo += ('<div class="cp nvbox"><span class="nv" style="--n:%s">%s</span>%s</div>'
                      % (ncor, nrot,
                         ('<span class="nvn">%s</span>' % e(at['nivel_nota'])) if at.get('nivel_nota')
                         else '<span class="nvn" style="font-style:italic">a classificar — ficha escrita antes desta régua</span>'))
        for k, rot in CAMPOS:
            if at.get(k): corpo += '<div class="cp"><span class="rot">%s</span><span class="val">%s</span></div>' % (rot, e(at[k]))
        if at.get('apresentacoes'):
            corpo += ('<div class="cp"><span class="rot">Apresentações no catálogo</span>'
                      '<span class="val ap">%s</span></div>' % '<br>'.join(e(x) for x in at['apresentacoes']))
        if at.get('artigos'):
            corpo += ('<div class="cp"><span class="rot">Artigos</span><span class="val">%s</span></div>'
                      % '<br>'.join(e(x) for x in at['artigos']))
        if not corpo: corpo = '<div class="vazio">sem conte&uacute;do ainda &mdash; aguardando pesquisa</div>'
        cards += ('<article class="at" data-s="%s" data-n="%s"><header><h3>%s</h3>'
                  '<div class="meta">%s<span class="st" style="--s:%s">%s</span></div></header>'
                  '<div class="corpo">%s</div></article>'
                  % (at['status'].replace(' ','-'),
                     (at.get('nivel') or '?') if at['status'] == 'consolidado' else '',
                     e(at['nome']), meta, stc, st, corpo))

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
.nvbox{border-top:0!important;padding-top:9px}
.nv{display:inline-block;font-family:var(--mono);font-size:9.5px;font-weight:700;text-transform:uppercase;
  letter-spacing:.06em;color:#fff;background:var(--n);border-radius:5px;padding:2px 8px;margin-bottom:5px}
.nvn{display:block;font-size:11.5px;line-height:1.45;color:#57564e}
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
      <button class="fb" data-f="n:f3+" style="border-color:#2f7d4f;color:#2f7d4f">fase III &#43;</button>
      <button class="fb" data-f="n:f3-" style="border-color:#c2453a;color:#c2453a">fase III &minus;</button>
      <button class="fb" data-f="n:nao" style="border-color:#8c2f26;color:#8c2f26">desaconselhados</button>
      <button class="fb" data-f="n:pre">pr&eacute;-cl&iacute;nico</button>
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
      var ok;
      if(st==='todos') ok=true;
      else if(st.indexOf('n:')===0) ok=(a.getAttribute('data-n')===st.slice(2));
      else ok=(a.getAttribute('data-s')===st);
      if(ok&&t) ok=n(a.textContent).indexOf(t)>=0;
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
</body></html>""" % dict(css=CSS_COMUM, nav=nav('injetaveis'), nome=g['nome'],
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
    f3p = sum(1 for a in g['ativos'] if a.get('nivel') == 'f3+')
    f3n = sum(1 for a in g['ativos'] if a.get('nivel') == 'f3-')
    nao = sum(1 for a in g['ativos'] if a.get('nivel') == 'nao')
    selos = ''
    if f3p: selos += '<span class="sel" style="--n:#2f7d4f">%d fase III &#43;</span>' % f3p
    if f3n: selos += '<span class="sel" style="--n:#c2453a">%d fase III &minus;</span>' % f3n
    if nao: selos += '<span class="sel" style="--n:#8c2f26">%d desaconselhado%s</span>' % (nao, 's' if nao > 1 else '')
    pastas += ('<a class="pasta" href="Inj-%s.html" style="--c:%s">'
               '<span class="pi">%s</span>'
               '<span class="pn">%s</span>'
               '<span class="pa">%s</span>'
               '<span class="pb"><i style="width:%d%%"></i></span>'
               '<span class="pm"><b>%d</b> ativos &middot; %d consolidados</span>'
               '<span class="selos">%s</span>'
               '</a>' % (g['id'], cor, ico, g['nome'], amostra, pct, n, c, selos))

_cn = {}
for _g in grupos:
    for _a in _g['ativos']:
        if _a.get('nivel'): _cn[_a['nivel']] = _cn.get(_a['nivel'], 0) + 1
LEGENDA = ''.join('<span class="sel" style="--n:%s">%s &middot; %d</span>' % (NIV[k][1], NIV[k][0], _cn[k])
                  for k in ('f3+','f3-','ecr','guia','obs','pre','zero','nao','?') if _cn.get(k))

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
.regua{background:#f7f6f2;border:1px solid var(--line);border-left:4px solid var(--gold);
  border-radius:9px;padding:12px 16px;font-size:12.5px;color:#57564e;margin-bottom:18px;line-height:1.55}
.regua .rt{display:block;font-family:var(--mono);font-size:9.5px;text-transform:uppercase;
  letter-spacing:.1em;color:var(--gold);margin-bottom:4px;font-weight:700}
.regua b{color:var(--ink)}
.leg2{display:flex;flex-wrap:wrap;gap:5px;margin-top:9px}
.leg2 .sel{cursor:default}
.ctx{display:block;margin-top:11px;padding-top:10px;border-top:1px solid var(--line);font-size:12px;
  line-height:1.55;color:#6a6a62}
.ctx b{color:var(--ink)}
.catlink{display:block;margin-top:14px;padding:13px 17px;background:var(--card);
  border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:11px;text-decoration:none;
  color:var(--soft);font-size:13px;line-height:1.5;transition:.15s}
.catlink:hover{transform:translateY(-2px);box-shadow:0 6px 20px rgba(0,0,0,.07)}
.catlink b{color:var(--ink)}
.selos{display:flex;flex-wrap:wrap;gap:4px;margin-top:8px;min-height:17px}
.sel{font-family:var(--mono);font-size:9px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;
  color:#fff;background:var(--n);border-radius:4px;padding:1px 6px}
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

  <div class="regua"><span class="rt">A r&eacute;gua do n&iacute;vel de evid&ecirc;ncia</span>
  O selo de cada ficha responde a uma pergunta s&oacute;: <i>o que existe para a VIA PARENTERAL, em humanos?</i>
  Um ensaio de fase III com desfecho <b>negativo</b> continua sendo fase III &mdash; e costuma render aula melhor
  que um positivo pequeno. Por isso positivo e negativo s&atilde;o selos separados.
  <span class="leg2">%(legenda)s</span>
  <span class="ctx">E antes de olhar para a base desta pir&acirc;mide com desconforto: ela &eacute; assim
  <b>em toda a medicina</b>. Fanaroff <i>et al.</i>, JAMA 2019;321(11):1069-80 &mdash; das 2.930 recomenda&ccedil;&otilde;es
  das diretrizes ACC/AHA, apenas <b>8,5%%</b> t&ecirc;m n&iacute;vel de evid&ecirc;ncia A; nas 3.399 da ESC, <b>14,2%%</b>.
  Em dez anos essa propor&ccedil;&atilde;o <b>caiu</b> (ACC/AHA 11,7%% &rarr; 9,0%%; ESC 17,6%% &rarr; 15,1%%): o n&uacute;mero de
  recomenda&ccedil;&otilde;es cresce mais r&aacute;pido que o de ensaios. O selo cinza n&atilde;o &eacute; vergonha &mdash; &eacute; a regra.
  O que n&atilde;o se admite &eacute; <b>n&atilde;o saber</b> de que cor o selo &eacute;.</span></div>

  <div class="pastas">%(pastas)s</div>

  <a class="catlink" href="Artigos.html">&#128218; <b>Cat&aacute;logo de artigos</b> &mdash; um registro por artigo, com desenho, n, PICO,
  resultado e limita&ccedil;&atilde;o. &Eacute; a camada de evid&ecirc;ncia por tr&aacute;s das fichas. &rarr;</a>

  <div class="foot">ENGRAMA &middot; raiz de Injet&aacute;veis &middot; Dr. Paulo Guimar&atilde;es<br>
  Fontes dos cat&aacute;logos: Essentia Injet&aacute;veis e Tabela Ortomolecular.</div>
</div>
%(scripts)s
</body></html>""" % dict(css=CSS_COMUM, nav=nav('injetaveis'), pastas=pastas,
        tot=tot, ng=len(grupos), cons=CONS, pesq=PESQ, agua=AGUA, legenda=LEGENDA,
        pc=round(100*CONS/max(tot,1)), pp=round(100*PESQ/max(tot,1)),
        pa=100-round(100*CONS/max(tot,1))-round(100*PESQ/max(tot,1)), scripts=SCRIPTS))

io.open('Injetaveis.html','w',encoding='utf-8').write(indice)
for g in grupos:
    io.open('Inj-%s.html' % g['id'], 'w', encoding='utf-8').write(pagina_classe(g, grupos))

print('Injetaveis.html  (índice com %d pastas)' % len(grupos))
print('%d páginas de classe geradas' % len(grupos))
print('%d ativos | %d consolidados | %d em pesquisa | %d aguardando' % (tot, CONS, PESQ, AGUA))
