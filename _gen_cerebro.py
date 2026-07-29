# -*- coding: utf-8 -*-
import io, os

# tipos: pag (página interativa) | rev (revisão .clareza) | pdf (pôster/referência) | mne (mnemônico)
# (rótulo, href, tipo, nota)
TEMAS = [
("Fisiologia &amp; Bioenerg&eacute;tica", "&#129516;", "#b3841f",
 "Como o corpo faz e gasta energia &mdash; a base de tudo.", [
  ("Bioenerg&eacute;tica &mdash; mnem&ocirc;nicos", "TEME-Bioenergetica-Mnemonicos-A3.pdf", "mne", "30 ganchos"),
  ("Bioenerg&eacute;tica Integrada (p&ocirc;ster)", "TEME-Bioenergetica-Integrada-Parede.pdf", "pdf", "do carbono ao sarc&ocirc;mero"),
  ("Integra&ccedil;&atilde;o metab&oacute;lica (p&ocirc;ster)", "TEME-Metabolismo-Integracao-Parede.pdf", "pdf", "substratos &rarr; ATP"),
  ("Fisiologia Essencial &mdash; VO&#8322;m&aacute;x &amp; CV", "TEME-Revisao-FisiologiaVO2.clareza.html", "rev", ""),
  ("Aula 11 &middot; Bioqu&iacute;mica e integra&ccedil;&atilde;o", "TEME-Revisao-Aula11.clareza.html", "rev", ""),
  ("Aula 01 &middot; Introdu&ccedil;&atilde;o / Fisiologia", "TEME-Revisao-Aula01.clareza.html", "rev", ""),
  ("Aula 02 &middot; Fisiologia &amp; RED-S", "TEME-Revisao-Aula02.clareza.html", "rev", ""),
 ]),
("Ergoespirometria / TCPE", "&#129985;", "#2f6f8f",
 "Interpretar o teste: quem &eacute; o limitante?", [
  ("TCPE &mdash; revis&atilde;o COMPLETA", "TEME-TCPE-Revisao-Completa.pdf", "pdf", "159 itens &middot; refer&ecirc;ncia"),
  ("Ergo &mdash; mnem&ocirc;nicos", "TEME-Ergo-Mnemonicos-A3.pdf", "mne", "29 ganchos"),
  ("Tabela-diferencial dos padr&otilde;es", "TEME-Ergo-Tabela-Diferencial-Parede.pdf", "pdf", "&aacute;rvore de 2 perguntas"),
  ("TCPE integrado &mdash; do recrutamento ao teto", "TEME-TCPE-Integrado-Parede.pdf", "pdf", "o &#8220;filme&#8221; do esfor&ccedil;o"),
  ("FC-alvo &mdash; Karvonen", "TEME-FC-Alvo-Karvonen-Parede.pdf", "pdf", "prescri&ccedil;&atilde;o"),
  ("Aula 05 &middot; Ergoespirometria", "TEME-Revisao-Aula05.clareza.html", "rev", ""),
  ("Aula 03 &middot; Avalia&ccedil;&atilde;o f&iacute;sica/motora", "TEME-Revisao-Aula03.clareza.html", "rev", ""),
 ]),
("Cardiologia do esporte &amp; ECG", "&#10084;", "#c2453a",
 "Morte s&uacute;bita, ECG do atleta, isquemia e reabilita&ccedil;&atilde;o.", [
  ("ECG do Atleta &mdash; crit&eacute;rios (Drezner)", "ECG-Atleta-Criterios.html", "pag", "tra&ccedil;ados reais"),
  ("Dicion&aacute;rio de ECG", "ECG-Dicionario.html", "pag", ""),
  ("Cardio &mdash; mnem&ocirc;nicos", "TEME-Cardio-Mnemonicos-A3.pdf", "mne", "32 ganchos"),
  ("ECG do atleta (p&ocirc;ster A3)", "TEME-ECG-Atleta-Parede.pdf", "pdf", ""),
  ("Cardio Esporte (Dr Nabil)", "TEME-Revisao-CardioEsporte.clareza.html", "rev", ""),
  ("Cardio Essencial", "TEME-Revisao-CardioEssencial.clareza.html", "rev", ""),
  ("ECG anormal", "TEME-Revisao-ECGAnormal.clareza.html", "rev", ""),
  ("Aula 07 &middot; Morte s&uacute;bita", "TEME-Revisao-Aula07.clareza.html", "rev", ""),
  ("Morte s&uacute;bita no Brasil", "TEME-Revisao-MorteSubitaBR.clareza.html", "rev", ""),
  ("Aula 06 &middot; DAC", "TEME-Revisao-Aula06.clareza.html", "rev", ""),
  ("Aula 04 &middot; Pr&eacute;-participa&ccedil;&atilde;o", "TEME-Revisao-Aula04.clareza.html", "rev", ""),
  ("Screening / triagem", "TEME-Revisao-Screening.clareza.html", "rev", ""),
 ]),
("Ortopedia", "&#129355;", "#b5623a",
 "Semiologia, ligamentos, imagem e conduta.", [
  ("Semiologia COMPLETA &mdash; 459 testes", "TEME-Semiologia-Ortopedica-Completa.pdf", "pdf", "7 regi&otilde;es &middot; refer&ecirc;ncia"),
  ("Tabela-mestra por articula&ccedil;&atilde;o", "TEME-Orto-Tabela-Mestra-A3.pdf", "pdf", "ligamento&rarr;exame&rarr;imagem&rarr;conduta"),
  ("Ortopedia &mdash; mnem&ocirc;nicos", "TEME-Orto-Mnemonicos-A3.pdf", "mne", ""),
  ("Ficha completa (2 p&aacute;g)", "TEME-Ortopedia-Ficha-Completa.pdf", "pdf", "fich&aacute;rio"),
  ("Figurinhas &mdash; exames (10&times;6)", "TEME-Figurinhas-Ortopedia-Exames.pdf", "pdf", "recorte"),
  ("Figurinhas &mdash; condutas (verso)", "TEME-Figurinhas-Ortopedia-Condutas.pdf", "pdf", "recorte"),
  ("Como pensar (tornozelo &amp; joelho)", "TEME-Ortopedia-Raciocinio-Parede.pdf", "pdf", ""),
  ("Ligamentos por articula&ccedil;&atilde;o", "TEME-Ligamentos-Articulacoes-Parede.pdf", "pdf", ""),
  ("Ortopedia &middot; Brukner &amp; Khan (18 caps)", "Ortopedia-Aprender.html", "pag", "guia interativo"),
  ("Ortopedia Essencial", "TEME-Revisao-OrtopediaEssencial.clareza.html", "rev", ""),
  ("Semiologia ortop&eacute;dica", "TEME-Revisao-Semiologia.clareza.html", "rev", ""),
 ]),
("Emerg&ecirc;ncias &amp; PHSLS", "&#128657;", "#8a4b8f",
 "O que fazer &mdash; e o que DIZER &mdash; na beira do campo.", [
  ("PHSLS Pr&aacute;tico &mdash; as 4 esta&ccedil;&otilde;es", "TEME-PHSLS-Pratica-4-Estacoes.pdf", "mne", "9 falhas cr&iacute;ticas"),
  ("Fluxograma &mdash; trauma tor&aacute;cico", "TEME-Fluxograma-Trauma-Toracico.pdf", "pdf", "raciocínio diagn&oacute;stico"),
  ("Scripts de verbaliza&ccedil;&atilde;o", "TEME-PHSLS-Scripts-Verbalizacao.pdf", "pdf", "86 esta&ccedil;&otilde;es DIGA/FA&Ccedil;A"),
  ("Cart&atilde;o de Bolso", "PHSLS-Cartao-Bolso.clareza.html", "rev", "11 cards"),
  ("PHSLS &middot; Emerg&ecirc;ncias (interativo)", "PHSLS-Interativo.html", "pag", ""),
  ("Roteiros da Pr&aacute;tica (OSCE)", "PHSLS-Roteiros.html", "pag", "modo ensaio"),
  ("Material Denso", "PHSLS-Material-Denso.clareza.html", "rev", "4 m&oacute;dulos"),
  ("Aula 08 &middot; Emerg&ecirc;ncias m&eacute;dicas", "TEME-Revisao-Aula08.clareza.html", "rev", ""),
  ("Aula 10 &middot; Concuss&atilde;o", "TEME-Revisao-Aula10.clareza.html", "rev", ""),
 ]),
("Doping &amp; ergog&ecirc;nicos", "&#128137;", "#3f7d5f",
 "Lista WADA, AUT e suplementa&ccedil;&atilde;o.", [
  ("Doping &amp; WADA &mdash; mnem&ocirc;nicos", "TEME-Doping-WADA-Mnemonicos-A3.pdf", "mne", "38 ganchos &middot; 2025/26"),
  ("Medicamentos WADA (p&ocirc;ster)", "TEME-Doping-Medicamentos-Parede.pdf", "pdf", "card&iacute;aco &amp; diab&eacute;tico"),
  ("Doping (Dr Solera)", "TEME-Revisao-Doping.clareza.html", "rev", ""),
  ("Ergog&ecirc;nicos e suplementa&ccedil;&atilde;o", "TEME-Revisao-Ergogenicos.clareza.html", "rev", ""),
 ]),
("Provas &amp; treino", "&#9997;", "#3b5bdb",
 "Onde voc&ecirc; testa se sabe.", [
  ("Provas Comentadas", "TEME-Provas.html", "pag", "one-by-one &middot; simulado por estat&iacute;stica"),
  ("Simulado", "TEME-Simulado.html", "pag", ""),
  ("Discursiva &mdash; molde de resposta", "TEME-Discursiva-Molde-A3.pdf", "mne", "48 ganchos"),
  ("PONTOS DE OURO &mdash; destilado", "TEME-PontosDeOuro-Destilado-A3.pdf", "mne", "69 linhas &middot; tudo"),
  ("Roteiro de v&eacute;spera &middot; objetivas", "TEME-Roteiro-Objetivas.pdf", "pdf", ""),
  ("Roteiro de v&eacute;spera &middot; discursivas", "TEME-Roteiro-Discursivas.pdf", "pdf", ""),
  ("O que mais cai (2022&ndash;2024)", "TEME-Revisao-Analise.clareza.html", "rev", ""),
  ("P&eacute;rolas das provas", "TEME-Revisao-Perolas.clareza.html", "rev", ""),
  ("Dicas do Franz (p&ocirc;ster)", "TEME-Dicas-Franz-Parede.pdf", "pdf", ""),
  ("Quest&otilde;es da aula presencial", "Aula-Presencial-2026-Questoes.html", "pag", ""),
 ]),
("Nutri&ccedil;&atilde;o, popula&ccedil;&otilde;es &amp; ambiente", "&#127807;", "#5a8f6b",
 "RED-S, idoso, gestante, calor e altitude.", [
  ("Aula 02 &middot; RED-S", "TEME-Revisao-Aula02.clareza.html", "rev", ""),
  ("Ergog&ecirc;nicos e suplementa&ccedil;&atilde;o", "TEME-Revisao-Ergogenicos.clareza.html", "rev", ""),
  ("M&oacute;dulo 17 &middot; Nutri&ccedil;&atilde;o esportiva", "Modulo-17-nutricao-esportiva.pdf", "pdf", ""),
  ("M&oacute;dulo 9 &middot; Popula&ccedil;&otilde;es especiais", "Modulo-9-populacoes-especiais.pdf", "pdf", ""),
  ("M&oacute;dulo 11 &middot; Ambiente e performance", "Modulo-11-ambiente-e-performance.pdf", "pdf", ""),
  ("UPS &middot; ultraprocessados", "TEME-Revisao-UPS.clareza.html", "rev", ""),
 ]),
("Cursos completos", "&#128218;", "#6a6a62",
 "As bases &mdash; onde tudo foi constru&iacute;do.", [
  ("Cardiopulmonar &middot; 17 m&oacute;dulos", "Medicina-do-Esporte-Aprender.html", "pag", "guia interativo"),
  ("Ortopedia &middot; Brukner &amp; Khan", "Ortopedia-Aprender.html", "pag", "18 cap&iacute;tulos"),
  ("Preparat&oacute;rio TEME 2026", "TEME-Aprender.html", "pag", "27 revis&otilde;es"),
  ("Ap&ecirc;ndice &middot; valores normais", "Apendice-A-valores-normais-casos.pdf", "pdf", ""),
  ("&#11015; Baixar PDFs", "Baixar-PDFs.html", "pag", "104 arquivos"),
  ("Arquivos", "Arquivos.html", "pag", ""),
 ]),
("Mem&oacute;ria &amp; m&eacute;todo", "&#127963;", "#a06a2c",
 "Onde o conte&uacute;do vira lembran&ccedil;a.", [
  ("Pal&aacute;cio da Mem&oacute;ria", "Palacio.html", "pag", "59 c&ocirc;modos &middot; 5 alas"),
  ("Textos do Pal&aacute;cio", "Palacio-Textos.html", "pag", ""),
 ]),
]

TIPO = {"pag": ("&#9654;", "interativo", "#3b5bdb"),
        "rev": ("&#128196;", "revis&atilde;o", "#6a6a62"),
        "pdf": ("&#128209;", "PDF", "#b5623a"),
        "mne": ("&#9733;", "mnem&ocirc;nico", "#b3841f")}

secs = ""
ntot = 0
for (nome, emoji, cor, desc, itens) in TEMAS:
    ntot += len(itens)
    li = ""
    for (lab, href, tp, nota) in itens:
        ic, tnome, tcor = TIPO[tp]
        ex = ' target="_blank"' if href.endswith('.pdf') else ''
        li += ('<a class="it %s" href="%s"%s><span class="ic">%s</span>'
               '<span class="lb">%s%s</span></a>'
               % (tp, href, ex, ic, lab,
                  ('<span class="nt">%s</span>' % nota) if nota else ''))
    secs += ('<section class="tema" style="--c:%s">'
             '<div class="th"><span class="te">%s</span>'
             '<div><h2>%s</h2><p>%s</p></div><span class="tc">%d</span></div>'
             '<div class="grid">%s</div></section>') % (cor, emoji, nome, desc, len(itens), li)

HTML = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cérebro de Estudo · Medicina do Esporte</title>
<style>
@import url("https://api.fontshare.com/v2/css?f[]=satoshi@400,500,700,900&display=swap");
:root{--bg:#f6f6f4;--ink:#1c1c1a;--soft:#57564e;--gold:#c0872e;--line:#e7e6e2;--card:#fff;
--sans:'Satoshi','DM Sans',system-ui,sans-serif;--mono:'IBM Plex Mono','JetBrains Mono',monospace}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);line-height:1.5}
.topnav{display:flex;flex-wrap:wrap;gap:16px;align-items:center;padding:14px 22px;border-bottom:1px solid var(--line);font-family:var(--mono);font-size:12px}
.topnav a{color:var(--soft);text-decoration:none}.topnav a:hover{color:var(--ink)}
.topnav a.on{color:var(--ink);font-weight:700}
.wrap{max-width:1180px;margin:0 auto;padding:30px 22px 90px}
.eyebrow{font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold)}
h1{font-weight:900;font-size:42px;margin:8px 0 6px;letter-spacing:-.02em}
.sub{color:var(--soft);font-size:15.5px;margin:0 0 8px;max-width:60em}
.stats{font-family:var(--mono);font-size:11.5px;color:#a7a69f;margin-bottom:18px}
.find{position:sticky;top:0;z-index:20;background:var(--bg);padding:12px 0 10px;border-bottom:1px solid var(--line);margin-bottom:6px}
#q{width:100%;font-family:var(--sans);font-size:15px;padding:11px 14px;border:1px solid var(--line);
  border-radius:10px;background:var(--card);color:var(--ink);outline:none}
#q:focus{border-color:var(--gold);box-shadow:0 0 0 3px rgba(192,135,46,.13)}
.hint{font-family:var(--mono);font-size:10.5px;color:#a7a69f;margin-top:6px}
.tema{margin:26px 0 0}
.th{display:flex;align-items:center;gap:12px;padding:0 0 8px;border-bottom:2px solid var(--c);margin-bottom:12px}
.th .te{font-size:26px;line-height:1}
.th h2{font-size:21px;font-weight:900;margin:0;color:var(--c);letter-spacing:-.01em}
.th p{margin:1px 0 0;font-size:13px;color:var(--soft)}
.th .tc{margin-left:auto;font-family:var(--mono);font-size:11px;color:#a7a69f}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(268px,1fr));gap:8px}
.it{display:flex;align-items:flex-start;gap:9px;padding:10px 12px;border:1px solid var(--line);border-radius:9px;
  background:var(--card);text-decoration:none;color:var(--ink);transition:.13s;border-left:3px solid var(--c)}
.it:hover{border-color:var(--c);transform:translateY(-1px);box-shadow:0 2px 10px rgba(0,0,0,.06)}
.it .ic{font-size:13px;line-height:1.35;flex:none;opacity:.75}
.it .lb{font-size:13.5px;font-weight:600;line-height:1.32}
.it .nt{display:block;font-family:var(--mono);font-size:10px;color:#a7a69f;font-weight:400;margin-top:2px}
.it.mne{background:#fdf9ee;border-color:#ecdcb4;border-left-color:#b3841f}
.it.mne:hover{border-color:#b3841f}
.it.pag{background:#f4f6fd}
.legend{display:flex;flex-wrap:wrap;gap:14px;font-family:var(--mono);font-size:10.5px;color:#a7a69f;margin:14px 0 0}
.legend b{color:var(--soft);font-weight:600}
.empty{display:none;padding:26px;text-align:center;color:#a7a69f;font-family:var(--mono);font-size:13px}
.foot{margin-top:36px;padding-top:14px;border-top:1px solid var(--line);font-family:var(--mono);font-size:11px;color:#a7a69f}
@media(max-width:640px){h1{font-size:32px}.grid{grid-template-columns:1fr}}
</style></head><body>
<nav class="topnav">
  <a href="index.html">&larr; Central</a>
  <a href="Cerebro.html" class="on">&#129504; C&eacute;rebro</a>
  <a href="Medicina-do-Esporte-Aprender.html">Cardiopulmonar</a>
  <a href="Ortopedia-Aprender.html">Ortopedia</a>
  <a href="PHSLS-Interativo.html">PHSLS</a>
  <a href="TEME-Provas.html">Provas</a>
  <a href="TEME-Aprender.html">TEME 2026</a>
  <a href="Palacio.html">Pal&aacute;cio</a>
  <a href="Baixar-PDFs.html">&#11015; PDFs</a>
</nav>
<div class="wrap">
  <div class="eyebrow">Medicina do Esporte &middot; tudo em um lugar s&oacute;</div>
  <h1>C&eacute;rebro de Estudo</h1>
  <p class="sub">Todo o conte&uacute;do organizado <b>por tema</b> &mdash; n&atilde;o por onde veio. Cada assunto re&uacute;ne a p&aacute;gina interativa, as revis&otilde;es, os p&ocirc;steres e o card de mnem&ocirc;nicos.</p>
  <div class="stats">__NTOT__ materiais &middot; __NT__ temas &middot; acesso privado</div>

  <div class="find">
    <input id="q" type="search" placeholder="Buscar em tudo — ex.: Lachman, VE/VCO2, sindesmose, WADA, Krebs…" autocomplete="off">
    <div class="hint">digite para filtrar &middot; ESC limpa</div>
  </div>

  <div class="legend">
    <span><b>&#9654;</b> interativo</span><span><b>&#9733;</b> mnem&ocirc;nico (o atalho)</span>
    <span><b>&#128209;</b> p&ocirc;ster / refer&ecirc;ncia PDF</span><span><b>&#128196;</b> revis&atilde;o</span>
  </div>

  <div id="all">__SECS__</div>
  <div class="empty" id="empty">nada encontrado &mdash; tente outro termo</div>

  <div class="foot">Medicina do Esporte &middot; c&eacute;rebro de estudo do Dr. Paulo Guimar&atilde;es &middot; material pessoal e privado</div>
</div>
<script>
(function(){
  var q=document.getElementById('q'), temas=[].slice.call(document.querySelectorAll('.tema')), empty=document.getElementById('empty');
  function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');}
  function run(){
    var t=norm(q.value.trim()), achou=0;
    temas.forEach(function(sec){
      var its=[].slice.call(sec.querySelectorAll('.it')), n=0;
      var tema=norm(sec.querySelector('h2').textContent+' '+sec.querySelector('p').textContent);
      its.forEach(function(it){
        var hit = !t || norm(it.textContent).indexOf(t)>=0 || tema.indexOf(t)>=0;
        it.style.display = hit?'':'none'; if(hit) n++;
      });
      sec.style.display = n?'':'none'; achou+=n;
    });
    empty.style.display = achou?'none':'block';
  }
  q.addEventListener('input',run);
  q.addEventListener('keydown',function(e){ if(e.key==='Escape'){q.value='';run();} });
  document.addEventListener('keydown',function(e){
    if(e.key==='/' && document.activeElement!==q){ e.preventDefault(); q.focus(); }
  });
})();
</script>
<script src="/theme.js" defer></script>
<script src="/logout.js" defer></script>
<script src="/pomodoro.js" defer></script>
<script src="/annotations.js" defer></script>
</body></html>"""
HTML = HTML.replace("__SECS__", secs).replace("__NTOT__", str(ntot)).replace("__NT__", str(len(TEMAS)))
io.open("Cerebro.html", "w", encoding="utf-8").write(HTML)
print("Cerebro.html:", ntot, "materiais em", len(TEMAS), "temas")

# checagem de links quebrados
faltando = []
for (_, _, _, _, itens) in TEMAS:
    for (lab, href, tp, _) in itens:
        if not os.path.exists(href):
            faltando.append((lab, href))
if faltando:
    print("\n!! ARQUIVOS NAO ENCONTRADOS:")
    for l, h in faltando: print("   -", h)
else:
    print("todos os links existem")
