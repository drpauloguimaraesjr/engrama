# -*- coding: utf-8 -*-
import json, io, re, html

SRC = r'C:\Users\paulo\AppData\Local\Temp\claude\C--Users-paulo-medicina-do-esporte-livros-e-aulas-de-aprendizado\04132b9a-e4d9-4457-a67a-e509838c93bd\tasks\w7kxdz6j3.output'
R = json.load(io.open(SRC, encoding='utf-8'))['result']

# ══════════ CORREÇÕES DA VERIFICAÇÃO ADVERSARIAL ══════════
# Cada uma foi apontada por um revisor independente (farmacologia,
# anatomia ou regulatório). Aplicadas por substituição dirigida.
COR = 0
def fix(cond_nome, campo, de, para):
    """Substitui texto em fichas cujo nome casa com cond_nome."""
    global COR
    for t in R['territorios']:
        for a in t['agentes']:
            if cond_nome.lower() not in a['nome'].lower(): continue
            v = a.get(campo) or ''
            if de in v:
                a[campo] = v.replace(de, para); COR += 1

def fix_re(cond_nome, campo, padrao, para):
    global COR
    for t in R['territorios']:
        for a in t['agentes']:
            if cond_nome.lower() not in a['nome'].lower(): continue
            v = a.get(campo) or ''
            novo = re.sub(padrao, para, v)
            if novo != v: a[campo] = novo; COR += 1

# 1. BMAC — trajeto do trocarte (ALTA: angulação medial aponta para sacroilíaca)
fix_re('BMAC', 'risco_anatomico', r'30[-–]45[°º]?\s*MEDIALMENTE|medialmente',
       'ANTEROLATERALMENTE (30-45° para LATERAL do plano sagital, mirando a espinha ilíaca ântero-inferior, entre as tábuas)')
fix_re('BMAC', 'tecnica', r'medialmente', 'anterolateralmente (nunca medial: aponta para a sacroilíaca)')

# 2. Dexametasona — a FDA advertiu CONTRA a via peridural, não recomendou
fix('dexametasona', 'regulatorio', 'e da FDA', '')
fix('dexametasona', 'regulatorio', 'é a recomendação de segurança das sociedades de dor',
    'é adotado por sociedades de dor — a FDA (2014) exigiu advertência em bula: a via peridural NÃO é aprovada nem teve segurança estabelecida')

# 3. WADA — a subseção S2.2.4 não existe
for t in R['territorios']:
    for a in t['agentes']:
        if a.get('regulatorio') and 'S2.2.4' in a['regulatorio']:
            a['regulatorio'] = a['regulatorio'].replace('S2.2.4', 'S2.2.3'); COR += 1

# 4. PRP — coxim de Hoffa é risco das vias INFRApatelares
fix('LP-PRP', 'risco_anatomico', 'não atravessar o coxim de Hoffa (dor persistente)',
    'o risco é depósito extracapsular ou no coxim suprapatelar/pré-femoral; a punção do coxim de HOFFA, com dor anterior persistente, é risco das vias INFRApatelares')

# 5. SVF — a barreira é a aponeurose muscular, não a fáscia de Scarpa
fix_re('SVF', 'risco_anatomico', r'nunca ultrapassar a f[áa]scia de Scarpa em dire[çc][ãa]o [àa] cavidade',
       'manter a cânula superficial à APONEUROSE MUSCULAR (bainha do reto/oblíquo externo) — é a perfuração dela e do peritônio que lesa alça')

# 6. Tornozelo — o feixe fica entre EHL e extensor longo dos dedos
fix_re('membro inferior', 'risco_anatomico', r'entre tibial anterior e EHL',
       'entre o EHL e o extensor longo dos dedos (lateral ao EHL); a via anteromedial, medial ao tibial anterior, é a segura')

# 7. Células-tronco expandidas — WADA M3.2 não é "permitido"
fix_re('c[ée]lulas-tronco', 'regulatorio', r'WADA:?\s*permitido,? mas irrelevante\.?',
       'WADA: NÃO é automaticamente permitido — M3.2 (dopagem genética e celular) proíbe uso de células com potencial ergogênico; tratamento local documentado é tolerado, uso sistêmico não.')

# 8. hMG contém atividade de LH → recai na proibição em homens
fix_re('hMG', 'regulatorio', r'FSH isolado n[ãa]o consta como proibido na Lista',
       'FSH isolado não consta na Lista, MAS a menotropina (hMG/Menopur) CONTÉM atividade de LH e recai na proibição S2.2.1 em atletas do sexo masculino')

# 9. Toxina musculoesquelética — agulha curta não alcança músculo profundo
fix_re('toxina botul[íi]nica tipo A \\(uso musculoesquel', 'tecnica', r'agulha 27[-–]30G',
       'agulha 27-30G x 13-25 mm nos superficiais; nos PROFUNDOS (piriforme, iliopsoas, escalenos) agulha espinhal 22-25G x 50-90 mm com USG/eletroestimulação')

# 10. CFM 2.333/2023 — aplicar a vedação de forma consistente
CFM = ' CFM 2.333/2023 veda prescrição de terapia hormonal com finalidade estética, de ganho de massa muscular ou de melhora de desempenho.'
for t in R['territorios']:
    for a in t['agentes']:
        n = a['nome'].lower()
        if any(k in n for k in ['igf-1', 'ipamorelina', 'cjc-1295', 'sermorelina', 'hexarelina', 'tesamorelina', 'gh ', 'somatropina']):
            if a.get('regulatorio') and '2.333' not in a['regulatorio']:
                a['regulatorio'] = a['regulatorio'].rstrip() + CFM; COR += 1

# 11. Triancinolona — o washout de 60 dias é da via INTRAMUSCULAR
fix_re('triancinolona', 'regulatorio', r'washout (?:mais longo \()?(?:at[ée] )?(?:de )?[36]0[-–]?6?0? ?dias\)?',
       'WADA S9: glicocorticoide injetável é proibido EM COMPETIÇÃO, inclusive intra-articular. O washout de 60 dias da tabela WADA é da acetonida INTRAMUSCULAR; para intra-articular a tabela indica 60 dias para hexacetonida e 30 para acetonida')

# 12. Ácido desoxicólico — as duas fichas se contradiziam
for t in R['territorios']:
    for a in t['agentes']:
        if 'desoxic' in a['nome'].lower():
            a['regulatorio'] = ('Aprovado pelo FDA desde 2015 (Kybella) para gordura submentual. '
                'No Brasil, CONFIRMAR a situação atual na Consulta de Produtos da ANVISA antes de prescrever — '
                'houve registro (Belkyra) com comercialização intermitente. Uso fora da região submentual é off-label. '
                'Fórmulas manipuladas de "lipotrópicos" com desoxicolato NÃO têm registro. WADA: não consta na Lista.')
            COR += 1

print('correções aplicadas:', COR)

# ══════════ PÁGINA ══════════
def e(s): return html.escape(s or '', quote=False)

CORES = ['#b5623a', '#8a4b8f', '#2f6f8f', '#3f7d5f']
ICO = ['&#129355;', '&#128132;', '&#128167;', '&#129516;']
NIV = {'essencial': ('essencial', '#c2453a'), 'importante': ('importante', '#b3841f'), 'avancado': ('avançado', '#6a6a62')}
ORD = {'essencial': 0, 'importante': 1, 'avancado': 2}

CAMPOS = [
    ('mecanismo', 'Mecanismo', '&#9881;'),
    ('apresentacao', 'Apresentação &amp; diluição', '&#129514;'),
    ('indicacoes', 'Indicações &amp; evidência', '&#128203;'),
    ('tecnica', 'Técnica', '&#128137;'),
    ('doses', 'Doses', '&#128290;'),
    ('complicacoes', 'Complicações &amp; manejo', '&#9888;'),
    ('risco_anatomico', 'Anatomia de risco', '&#128721;'),
    ('regulatorio', 'Regulatório', '&#9878;'),
]

secs, tot = '', 0
for i, t in enumerate(R['territorios']):
    ags = sorted(t['agentes'], key=lambda a: (ORD.get(a.get('nivel', 'avancado'), 3), a['nome']))
    tot += len(ags)
    cor = CORES[i % 4]
    cards = ''
    for a in ags:
        nlab, ncor = NIV.get(a.get('nivel', 'avancado'), NIV['avancado'])
        campos = ''
        for k, rot, ic in CAMPOS:
            v = a.get(k)
            if not v or not str(v).strip() or str(v).strip() == '-': continue
            cls = ' crit' if k in ('complicacoes', 'risco_anatomico') else (' reg' if k == 'regulatorio' else '')
            campos += ('<div class="cp%s"><span class="rot">%s %s</span><span class="val">%s</span></div>'
                       % (cls, ic, rot, e(str(v))))
        perola = ('<div class="per">&#128161; %s</div>' % e(a['perola'])) if a.get('perola') else ''
        cards += ('<article class="fic" data-n="%s"><header><h3>%s</h3>'
                  '<span class="cl">%s</span><span class="niv" style="--n:%s">%s</span></header>'
                  '<div class="corpo">%s%s</div></article>'
                  % (a.get('nivel', 'avancado'), e(a['nome']), e(a['classe']), ncor, nlab, campos, perola))
    secs += ('<section class="terr" style="--c:%s" id="t%d"><div class="th"><span class="te">%s</span>'
             '<div><h2>%s</h2><p>%d fichas</p></div></div><div class="fichas">%s</div></section>'
             % (cor, i, ICO[i % 4], e(re.sub(r'\s*—.*$', '', t['territorio'])), len(ags), cards))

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
.aviso{background:#fbeeec;border:1px solid #eecfc9;border-left:4px solid var(--red);border-radius:9px;
  padding:11px 15px;font-size:13px;margin-bottom:18px;color:#7a3228}
.aviso b{color:#5c241c}
.find{position:sticky;top:0;z-index:20;background:var(--bg);padding:12px 0 10px;border-bottom:1px solid var(--line);margin-bottom:4px}
#q{width:100%;font-family:var(--sans);font-size:15px;padding:11px 14px;border:1px solid var(--line);border-radius:10px;background:var(--card);outline:none}
#q:focus{border-color:var(--gold);box-shadow:0 0 0 3px rgba(192,135,46,.13)}
.filtros{display:flex;flex-wrap:wrap;gap:6px;margin-top:9px}
.fb{font-family:var(--mono);font-size:11px;padding:5px 11px;border:1px solid var(--line);border-radius:16px;
  background:var(--card);color:var(--soft);cursor:pointer}
.fb.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.terr{margin:26px 0 0}
.th{display:flex;align-items:center;gap:12px;padding-bottom:8px;border-bottom:2px solid var(--c);margin-bottom:14px}
.th .te{font-size:26px}
.th h2{font-size:21px;font-weight:900;margin:0;color:var(--c)}
.th p{margin:0;font-size:12px;color:var(--soft);font-family:var(--mono)}
.fichas{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:11px;align-items:start}
.fic{border:1px solid var(--line);border-radius:11px;background:var(--card);border-left:4px solid var(--c);overflow:hidden}
.fic header{padding:11px 14px 9px;border-bottom:1px solid #f2f1ed}
.fic h3{margin:0 0 3px;font-size:15px;font-weight:800;line-height:1.28}
.fic .cl{font-size:11.5px;color:var(--soft);display:block;margin-bottom:5px}
.fic .niv{font-family:var(--mono);font-size:9.5px;text-transform:uppercase;letter-spacing:.06em;
  color:var(--n);border:1px solid currentColor;border-radius:10px;padding:1px 7px}
.corpo{padding:4px 14px 12px}
.cp{padding:7px 0;border-bottom:1px solid #f5f4f0}
.cp:last-child{border:0}
.rot{display:block;font-family:var(--mono);font-size:9.5px;text-transform:uppercase;letter-spacing:.05em;color:#a7a69f;margin-bottom:2px}
.val{font-size:12.5px;line-height:1.5;color:#3a3a36}
.cp.crit .rot{color:var(--red)}
.cp.crit .val{color:#7a3228}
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
  <p class="sub">Cada ficha traz <b>mecanismo, apresenta&ccedil;&atilde;o, indica&ccedil;&otilde;es com n&iacute;vel de evid&ecirc;ncia, t&eacute;cnica, doses, complica&ccedil;&otilde;es e como trat&aacute;-las, anatomia de risco e o recorte regulat&oacute;rio</b> (ANVISA, CFM, WADA).</p>
  <div class="stats">__TOT__ fichas &middot; 4 territ&oacute;rios &middot; revisado por farmacologia, anatomia e regulat&oacute;rio</div>

  <div class="aviso"><b>Material de mentoria — não é bula nem protocolo institucional.</b> Doses, diluições e vias devem ser conferidas na bula vigente e na literatura antes de qualquer aplicação. O campo regulatório muda: confirme registro na ANVISA e o status na Lista WADA do ano corrente.</div>

  <div class="find">
    <input id="q" type="search" placeholder="Buscar — ex.: hialuronidase, PRP, glabela, WADA, anafilaxia…" autocomplete="off">
    <div class="filtros">
      <button class="fb on" data-f="todos">todos</button>
      <button class="fb" data-f="essencial">essencial</button>
      <button class="fb" data-f="importante">importante</button>
      <button class="fb" data-f="avancado">avançado</button>
    </div>
  </div>

  <div id="all">__SECS__</div>
  <div class="empty" id="empty">nada encontrado</div>

  <div class="foot">ENGRAMA &middot; raiz de Injet&aacute;veis &middot; Dr. Paulo Guimar&atilde;es<br>
  Constru&iacute;do com verifica&ccedil;&atilde;o adversarial independente de doses, anatomia de risco e regulat&oacute;rio.</div>
</div>
<script>
(function(){
  var q=document.getElementById('q'), terrs=[].slice.call(document.querySelectorAll('.terr')),
      empty=document.getElementById('empty'), nivel='todos';
  function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');}
  function run(){
    var t=norm(q.value.trim()), achou=0;
    terrs.forEach(function(sec){
      var fs=[].slice.call(sec.querySelectorAll('.fic')), n=0;
      fs.forEach(function(f){
        var okN = nivel==='todos' || f.getAttribute('data-n')===nivel;
        var okT = !t || norm(f.textContent).indexOf(t)>=0;
        var hit = okN && okT;
        f.style.display = hit?'':'none'; if(hit) n++;
      });
      sec.style.display = n?'':'none'; achou+=n;
    });
    empty.style.display = achou?'none':'block';
  }
  q.addEventListener('input',run);
  q.addEventListener('keydown',function(e){ if(e.key==='Escape'){q.value='';run();} });
  [].slice.call(document.querySelectorAll('.fb')).forEach(function(b){
    b.onclick=function(){
      [].slice.call(document.querySelectorAll('.fb')).forEach(function(x){x.classList.remove('on');});
      b.classList.add('on'); nivel=b.getAttribute('data-f'); run();
    };
  });
  document.addEventListener('keydown',function(e){ if(e.key==='/' && document.activeElement!==q){e.preventDefault();q.focus();} });
})();
</script>
<script src="/theme.js" defer></script>
<script src="/pomodoro.js" defer></script>
<script src="/annotations.js" defer></script>
<script src="/cerebro-db.js" defer></script>
<script src="/cerebro-ui.js" defer></script>
</body></html>"""
io.open('Injetaveis.html', 'w', encoding='utf-8').write(
    HTML.replace('__SECS__', secs).replace('__TOT__', str(tot)))
print('Injetaveis.html:', tot, 'fichas')
