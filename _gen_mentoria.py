# -*- coding: utf-8 -*-
"""Gera a raiz Mentoria do ENGRAMA:

  Mentoria.html        — índice dos módulos (as "pastas")
  Ment-<modulo>.html   — uma página por módulo, com as aulas

Fonte: _mentoria.json
"""
import io, json
from _engrama_ui import e, norm, CSS, nav, SCRIPTS

M = json.load(io.open('_mentoria.json', encoding='utf-8'))

ST = {'publicado': ('publicado', '#3f7d5f'), 'gravado': ('gravado', '#2f6f8f'),
      'roteirizado': ('roteirizado', '#b3841f'), 'rascunho': ('rascunho', '#a7a69f')}
SORD = {'publicado': 0, 'gravado': 1, 'roteirizado': 2, 'rascunho': 3}

VISU = {
 'fundamentos': ('&#129513;', '#8a4b8f'), 'avaliacao': ('&#128300;', '#2f6f8f'),
 'injetaveis': ('&#128137;', '#8a4b8f'), 'hormonal': ('&#9794;', '#c2453a'),
 'metabolico': ('&#128293;', '#b5623a'), 'regulatorio': ('&#9878;', '#a06a2c'),
 'clinica': ('&#129658;', '#3f7d5f'), 'negocio': ('&#128188;', '#6a6a62'),
 'oquecaiu': ('&#128201;', '#c2453a'), 'esteril': ('&#129514;', '#2f6f8f'),
 'ia': ('&#129302;', '#5a5f8f'),
}

EXTRA_CSS = """
.aulas{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:10px;align-items:start}
.aula{border:1px solid var(--line);border-radius:11px;background:var(--card);border-left:4px solid var(--c);overflow:hidden}
.aula header{padding:12px 14px 9px}
.aula h3{margin:0 0 6px;font-size:15.5px;font-weight:800;line-height:1.3}
.aula .meta{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.aula .du{font-family:var(--mono);font-size:9.5px;color:#2f6f8f;background:#eaf2f6;border-radius:9px;padding:1px 7px}
.aula .st{font-family:var(--mono);font-size:9px;text-transform:uppercase;letter-spacing:.05em;color:var(--s);
  border:1px solid currentColor;border-radius:9px;padding:1px 6px;margin-left:auto}
.corpo{padding:0 14px 12px}
.cp{padding:7px 0;border-top:1px solid #f3f2ee}
.rot{display:block;font-family:var(--mono);font-size:9px;text-transform:uppercase;letter-spacing:.05em;color:#a7a69f;margin-bottom:3px}
.val{font-size:12.5px;line-height:1.5;color:#3a3a36}
.obj{font-size:13px;line-height:1.5;color:var(--ink);font-weight:500}
ul.li{margin:0;padding-left:17px}
ul.li li{font-size:12.5px;line-height:1.5;color:#3a3a36;margin-bottom:2px}
ul.anc li{font-family:var(--mono);font-size:10.5px;color:var(--soft)}
.promessa{background:#f3f6f4;border-left:4px solid #3f7d5f;border-radius:9px;padding:11px 15px;
  font-size:14px;color:#2c4a3a;margin-bottom:18px}
.promessa b{display:block;font-family:var(--mono);font-size:9.5px;text-transform:uppercase;
  letter-spacing:.1em;color:#5a8f6b;margin-bottom:3px;font-weight:700}
.conv{background:#eef2f6;border:1px solid #d6e0e8;border-left:4px solid #2f6f8f;border-radius:9px;
  padding:11px 15px;font-size:12.5px;color:#2b4a5e;margin-bottom:18px;line-height:1.55}
.conv b{display:block;font-family:var(--mono);font-size:9.5px;text-transform:uppercase;
  letter-spacing:.1em;color:#2f6f8f;margin-bottom:3px;font-weight:700}
.prod{background:var(--card);border:1px solid var(--line);border-left:4px solid #3f7d5f;
  border-radius:12px;padding:18px 22px;margin-bottom:16px}
.prod .pr{font-size:16.5px;line-height:1.5;color:var(--ink);font-weight:500;margin-bottom:12px}
.prod .meta2{display:flex;flex-wrap:wrap;gap:18px;padding:12px 0;border-top:1px solid #f2f1ed;
  border-bottom:1px solid #f2f1ed;margin-bottom:12px}
.prod .mi{font-family:var(--mono);font-size:10.5px;color:#a7a69f;line-height:1.5}
.prod .mi b{display:block;font-family:var(--sans);font-size:13.5px;color:var(--ink);font-weight:800}
.prod h4{font-family:var(--mono);font-size:9.5px;text-transform:uppercase;letter-spacing:.1em;
  color:#a7a69f;margin:12px 0 5px;font-weight:700}
.prod ul{margin:0;padding-left:17px}
.prod li{font-size:12.5px;line-height:1.55;color:#3a3a36;margin-bottom:2px}
.prod .dif li{color:#2c4a3a}
.selos2{display:flex;flex-wrap:wrap;gap:4px;margin-top:8px;min-height:17px}
.bl{font-family:var(--mono);font-size:9px;text-transform:uppercase;letter-spacing:.06em;
  color:#fff;background:#57564e;border-radius:4px;padding:2px 7px}
.dfl{font-family:var(--mono);font-size:9px;text-transform:uppercase;letter-spacing:.06em;
  color:#fff;background:#3f7d5f;border-radius:4px;padding:2px 7px}
.difbox{background:#f3f6f4;border-left:4px solid #3f7d5f;border-radius:0 9px 9px 0;padding:10px 14px;
  font-size:12.5px;color:#2c4a3a;margin-bottom:16px;line-height:1.5}
.marca{background:#fdf8ef;border:1px solid #f0e4cd;border-radius:9px;padding:11px 15px;font-size:12.5px;
  color:#7a5c22;margin-bottom:18px}
@media(max-width:640px){.aulas{grid-template-columns:1fr}}
"""


def pagina_modulo(m, vizinhos):
    ico, cor = VISU.get(m['id'], ('&#128218;', '#6a6a62'))
    aulas = sorted(m['aulas'], key=lambda a: SORD.get(a['status'], 9))

    cards = ''
    for a in aulas:
        st, stc = ST.get(a['status'], ('?', '#a7a69f'))
        corpo = '<div class="cp"><span class="rot">Objetivo</span><span class="obj">%s</span></div>' % e(a['objetivo'])
        if a.get('conteudo'):
            corpo += ('<div class="cp"><span class="rot">Conteúdo</span><ul class="li">%s</ul></div>'
                      % ''.join('<li>%s</li>' % e(x) for x in a['conteudo']))
        if a.get('ancoras'):
            corpo += ('<div class="cp"><span class="rot">Já existe no Engrama</span><ul class="li anc">%s</ul></div>'
                      % ''.join('<li>%s</li>' % e(x) for x in a['ancoras']))
        else:
            corpo += ('<div class="cp"><span class="rot">Já existe no Engrama</span>'
                      '<span class="val" style="color:#b8b7af;font-style:italic">nada ainda — conteúdo a criar do zero</span></div>')
        if a.get('material'):
            corpo += ('<div class="cp"><span class="rot">Material entregue</span><ul class="li">%s</ul></div>'
                      % ''.join('<li>%s</li>' % e(x) for x in a['material']))
        if a.get('avaliacao'):
            corpo += '<div class="cp"><span class="rot">Como sei que aprendeu</span><span class="val">%s</span></div>' % e(a['avaliacao'])
        if a.get('notas'):
            corpo += '<div class="cp"><span class="rot">Notas</span><span class="val">%s</span></div>' % e(a['notas'])

        du = '<span class="du">%s</span>' % e(a['duracao']) if a.get('duracao') else ''
        cards += ('<article class="aula" data-s="%s"><header><h3>%s</h3>'
                  '<div class="meta">%s<span class="st" style="--s:%s">%s</span></div></header>'
                  '<div class="corpo">%s</div></article>'
                  % (a['status'], e(a['titulo']), du, stc, st, corpo))

    irmas = ''.join('<a class="irma" href="Ment-%s.html">%s %s <b>%d</b></a>'
                    % (v['id'], VISU.get(v['id'], ('&#128218;', ''))[0], e(v['nome']), len(v['aulas']))
                    for v in vizinhos if v['id'] != m['id'])

    cont = [(sum(1 for a in aulas if a['status'] == k), ST[k][1], ST[k][0])
            for k in ('publicado', 'gravado', 'roteirizado', 'rascunho')]
    tot = max(len(aulas), 1)
    bar = ''.join('<i style="background:%s;width:%d%%"></i>' % (c[1], round(100 * c[0] / tot)) for c in cont)
    leg = ''.join('<span><span class="dot" style="background:%s"></span><b>%d</b> %s</span>' % (c[1], c[0], c[2])
                  for c in cont if c[0])

    return ("""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(nome)s · Mentoria · ENGRAMA</title>
<style>%(css)s%(extra)s</style></head><body>
%(nav)s
<div class="wrap" style="--c:%(cor)s">
  <div class="trilha"><a href="index.html">Engrama</a> &middot; <a href="Mentoria.html">Mentoria</a> &middot; %(nome)s</div>
  <div class="tit"><span class="ic">%(ico)s</span><h1>%(nome)s</h1></div>
  <div class="promessa"><b>A promessa deste módulo</b>%(prom)s</div>%(conv)s%(dif)s
  <p class="sub">%(n)d aulas.</p>
  <div class="barra">%(bar)s</div><div class="legenda">%(leg)s</div>
  <div class="aulas">%(cards)s</div>
  <div class="irmas">%(irmas)s</div>
  <div class="foot">ENGRAMA &middot; Mentoria &middot; %(nome)s<br>
  Para editar: <code>_mentoria.json</code> &rarr; <code>%(mid)s</code>, depois <code>python _gen_mentoria.py</code></div>
</div>
%(scripts)s
</body></html>""" % dict(css=CSS, extra=EXTRA_CSS, nav=nav('mentoria'), nome=e(m['nome']),
                         ico=ico, cor=cor, prom=e(m['promessa']), n=len(aulas),
                         conv=('<div class="conv"><b>Aula com convidada</b>%s</div>' % e(m['convidada'])) if m.get('convidada') else '',
                         dif=('<div class="difbox"><b>Diferencial competitivo &mdash;</b> %s</div>' % e(m['diferencial'])) if m.get('diferencial') else '',
                         bar=bar, leg=leg, cards=cards, irmas=irmas, mid=m['id'], scripts=SCRIPTS))


# ══════════ ÍNDICE ══════════
mods = M['modulos']
TOTA = sum(len(m['aulas']) for m in mods)
CNT = {k: sum(1 for m in mods for a in m['aulas'] if a['status'] == k)
       for k in ('publicado', 'gravado', 'roteirizado', 'rascunho')}

pastas = ''
for m in mods:
    ico, cor = VISU.get(m['id'], ('&#128218;', '#6a6a62'))
    n = len(m['aulas'])
    pron = sum(1 for a in m['aulas'] if a['status'] in ('publicado', 'gravado'))
    pct = round(100 * pron / max(n, 1))
    pastas += ('<a class="pasta" href="Ment-%s.html" style="--c:%s">'
               '<span class="pi">%s</span><span class="pn">%s</span>'
               '<span class="pa">%s</span>'
               '<span class="pb"><i style="width:%d%%"></i></span>'
               '<span class="pm"><b>%d</b> aulas &middot; %d prontas</span>'
               '<span class="selos2">%s%s</span></a>'
               % (m['id'], cor, ico, e(m['nome']), e(m['promessa']), pct, n, pron,
                  ('<span class="bl">%s</span>' % e(m['bloco'])) if m.get('bloco') else '',
                  '<span class="dfl">diferencial</span>' if m.get('diferencial') else ''))

bar = ''.join('<i style="background:%s;width:%d%%"></i>' % (ST[k][1], round(100 * CNT[k] / max(TOTA, 1)))
              for k in ('publicado', 'gravado', 'roteirizado', 'rascunho'))
leg = ''.join('<span><span class="dot" style="background:%s"></span><b>%d</b> %s</span>' % (ST[k][1], CNT[k], ST[k][0])
              for k in ('publicado', 'gravado', 'roteirizado', 'rascunho') if CNT[k])

C = M.get('curso', {})
def _li(xs): return ''.join('<li>%s</li>' % e(x) for x in xs)
PRODBOX = ''
if C:
    PRODBOX = ('<div class="prod"><div class="pr">%s</div>'
      '<div class="meta2">'
      '<span class="mi"><b>%s</b>formato</span>'
      '<span class="mi"><b>%s</b>carga</span>'
      '<span class="mi"><b>%d</b>m&oacute;dulos</span>'
      '<span class="mi"><b>%d</b>aulas</span>'
      '</div>'
      '<h4>Para quem</h4><div style="font-size:12.5px;color:#3a3a36;line-height:1.55">%s</div>'
      '<h4>O que s&oacute; existe aqui</h4><ul class="dif">%s</ul>'
      '<h4>O que o aluno leva</h4><ul>%s</ul></div>'
      % (e(C.get('promessa','')), e(C.get('formato','')), e(C.get('carga','')),
         len(M['modulos']), sum(len(m['aulas']) for m in M['modulos']),
         e(C.get('publico','')), _li(C.get('diferenciais',[])), _li(C.get('entregaveis',[]))))

mk = M.get('marca', {})
indice = ("""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mentoria · ENGRAMA</title>
<style>%(css)s%(extra)s</style></head><body>
%(nav)s
<div class="wrap">
  <div class="trilha"><a href="index.html">Engrama</a> &middot; Mentoria</div>
  <h1>Mentoria</h1>
  <p class="sub">O sistema de constru&ccedil;&atilde;o do curso. Cada m&oacute;dulo &eacute; uma pasta; dentro dela, as aulas com promessa,
  conte&uacute;do, material entregue e o que <b>j&aacute; existe no Engrama</b> para sustentar cada uma.</p>
  %(prodbox)s
  <div class="marca"><b>Nome ainda em aberto.</b> A base &eacute; a antiga &laquo;%(ant)s&raquo;. As propostas de nome est&atilde;o em <code>MENTORIA-NOMES.md</code>.</div>
  <a class="pasta" href="Carreira.html" style="--c:#c0872e;display:block;margin-bottom:20px">
    <span class="pi">&#128225;</span>
    <span class="pn">Carreira &amp; Conte&uacute;do</span>
    <span class="pa" style="height:auto">A opera&ccedil;&atilde;o de presen&ccedil;a: pilares, pauta de reels, p&uacute;blicos, concorrentes e radar de not&iacute;cias.</span>
    <span class="pm"><b>4</b> reels j&aacute; roteirizados &middot; esperando c&acirc;mera</span>
  </a>
  <div class="barra">%(bar)s</div><div class="legenda">%(leg)s
    <span style="margin-left:auto">%(tota)d aulas &middot; %(nm)d m&oacute;dulos</span></div>
  <div class="pastas">%(pastas)s</div>
  <div class="foot">ENGRAMA &middot; raiz de Mentoria &middot; Dr. Paulo Guimar&atilde;es<br>
  O conhecimento vem das outras ra&iacute;zes: Medicina do Esporte, Injet&aacute;veis e Consci&ecirc;ncia.</div>
</div>
%(scripts)s
</body></html>""" % dict(css=CSS, extra=EXTRA_CSS, nav=nav('mentoria'), pastas=pastas,
                         bar=bar, leg=leg, tota=TOTA, nm=len(mods),
                         ant=e(mk.get('nome_anterior', '')), prodbox=PRODBOX, scripts=SCRIPTS))

io.open('Mentoria.html', 'w', encoding='utf-8').write(indice)
for m in mods:
    io.open('Ment-%s.html' % m['id'], 'w', encoding='utf-8').write(pagina_modulo(m, mods))

print('Mentoria.html (índice com %d módulos)' % len(mods))
print('%d páginas de módulo geradas' % len(mods))
print('%d aulas | %s' % (TOTA, ' | '.join('%d %s' % (CNT[k], k) for k in CNT if CNT[k])))
