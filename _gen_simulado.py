# -*- coding: utf-8 -*-
import json
qs=json.load(open("_quiz.json",encoding="utf-8"))
data=json.dumps(qs,ensure_ascii=False).replace("</","<\\/")

TPL = r"""<!DOCTYPE html>
<html lang="pt-BR"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Preparatorio TEME - Simulado interativo</title>
<link rel="stylesheet" href="clareza.css">
<style>
.wrap{max-width:760px;margin:0 auto;padding:0 26px 90px}
.switch{display:flex;gap:0;border-bottom:2px solid var(--ink);position:sticky;top:0;background:var(--paper);z-index:10;padding-top:16px;flex-wrap:wrap}
.switch a{font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase;text-decoration:none;color:var(--muted);padding:12px 16px;border-bottom:2px solid transparent;margin-bottom:-2px}
.switch a.on{color:var(--ink);border-bottom-color:var(--amber);font-weight:600}
.hero{margin:30px 0 22px}
.h1{font-family:var(--display);font-weight:900;font-size:44px;line-height:1.06;letter-spacing:-.02em;color:var(--ink);margin:10px 0 0}
.hsub{font-family:var(--display);font-weight:500;font-size:17px;color:var(--muted);margin:8px 0 0}
.eyebrow{font-family:var(--mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
.bar{height:6px;background:var(--border);border-radius:99px;overflow:hidden;margin:18px 0 6px}
.bar>i{display:block;height:100%;background:var(--amber);width:0;transition:.3s}
.meta{font-family:var(--mono);font-size:11px;color:var(--muted);display:flex;justify-content:space-between;margin-bottom:22px}
.card{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:22px 24px}
.qnum{font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--amber);margin-bottom:8px}
.qtema{font-family:var(--mono);font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.stem{font-size:16px;line-height:1.55;color:var(--ink);font-weight:500;margin:6px 0 16px}
.opt{display:flex;gap:12px;align-items:flex-start;width:100%;text-align:left;background:var(--paper);border:1px solid var(--border);border-radius:9px;padding:12px 14px;margin:8px 0;cursor:pointer;font-family:var(--sans),'DM Sans';font-size:14.5px;line-height:1.45;color:var(--body);transition:.12s}
.opt:hover{border-color:var(--amber)}
.opt .k{flex:none;width:24px;height:24px;border-radius:6px;background:#fafaf8;border:1px solid var(--border);display:flex;align-items:center;justify-content:center;font-family:var(--mono);font-weight:600;font-size:12px;color:var(--muted)}
.opt.sel{border-color:var(--amber);background:#fbf3e4}
.opt.sel .k{background:var(--amber);color:#fff;border-color:var(--amber)}
.opt.correct{border-color:var(--sage);background:#eef4ef}
.opt.correct .k{background:var(--sage);color:#fff;border-color:var(--sage)}
.opt.wrong{border-color:var(--terra);background:#fbefec}
.opt.wrong .k{background:var(--terra);color:#fff;border-color:var(--terra)}
.nav{display:flex;gap:10px;justify-content:space-between;align-items:center;margin-top:18px}
.btn{font-family:var(--sans),'DM Sans';font-size:15px;font-weight:600;border:none;border-radius:8px;padding:13px 24px;cursor:pointer;background:var(--ink);color:var(--paper);transition:.15s}
.btn:hover{background:var(--primary)}
.btn:disabled{opacity:.4;cursor:default}
.btn.ghost{background:none;border:1px solid var(--border);color:var(--muted)}
.btn.ghost:hover{border-color:var(--ink);color:var(--ink);background:none}
.expl{margin-top:14px;padding:14px 16px;border-radius:9px;background:#edf0fc;border:1px solid #d3dcf7;border-left:3px solid var(--primary);font-size:13.5px;line-height:1.55;color:var(--body)}
.expl .k{font-family:var(--mono);font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--primary);margin-bottom:6px}
.verdict{font-family:var(--mono);font-size:11px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;margin-bottom:8px}
.verdict.ok{color:var(--sage)} .verdict.no{color:var(--terra)}
.score{text-align:center;padding:30px 0}
.score .n{font-family:var(--display);font-weight:900;font-size:64px;color:var(--ink);line-height:1}
.score .l{font-family:var(--mono);font-size:12px;color:var(--muted);letter-spacing:.06em;margin-top:6px}
.setup{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0}
.chipbtn{font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;padding:9px 14px;border-radius:99px;border:1px solid var(--border);background:var(--surface);color:var(--muted);cursor:pointer}
.chipbtn.on{background:var(--amber);color:#fff;border-color:var(--amber)}
.hint{font-size:13px;color:var(--muted);line-height:1.5;margin:8px 0 0}
</style></head><body>
<div class="wrap">
  <nav class="switch">
    <a href="Medicina-do-Esporte-Aprender.html">Cardiopulmonar</a>
    <a href="Ortopedia-Aprender.html">Ortopedia &middot; Brukner &amp; Khan</a>
    <a href="TEME-Aprender.html">Preparatorio TEME 2026</a>
    <a class="on" href="TEME-Simulado.html">Simulado</a>
  </nav>
  <div class="hero">
    <div class="eyebrow">Preparatorio TEME 2026 &middot; Simulado interativo</div>
    <div class="h1">Simulado</div>
    <div class="hsub">Responda em blocos de 10 &middot; corrija e revise questao por questao, com calma</div>
  </div>
  <div id="app"></div>
</div>
<script>
const QS = __DATA__;
const BATCH = 10;
const AREAS = Array.from(new Set(QS.map(function(q){return q.area;})));
var pool=[], idx=0, answers=[], mode='setup', reviewI=0, chosenAreas=new Set(AREAS);
const app=document.getElementById('app');
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
function start(){var sel=QS.filter(function(q){return chosenAreas.has(q.area);});pool=shuffle(sel.slice());idx=0;answers=new Array(pool.length).fill(null);mode='quiz';render();}
function render(){if(mode==='setup')return renderSetup();if(mode==='quiz')return renderQuiz();if(mode==='review')return renderReview();if(mode==='done')return renderDone();}
function bounds(i){var s=Math.floor(i/BATCH)*BATCH;return [s, Math.min(s+BATCH, pool.length)];}
function renderSetup(){
  app.innerHTML='<div class="card"><div class="qnum">Configurar</div>'+
    '<div class="stem">Escolha as areas (ou deixe todas) e comece. Sao '+QS.length+' questoes; voce responde em blocos de '+BATCH+' e corrige ao fim de cada bloco &mdash; revisando devagar, questao por questao.</div>'+
    '<div class="setup">'+AREAS.map(function(a){return '<button class="chipbtn on" data-a="'+a+'">'+a+'</button>';}).join('')+'</div>'+
    '<div class="hint">Selecionadas: <b id="cnt"></b> questoes &middot; <b>'+BATCH+'</b> por bloco.</div>'+
    '<div class="nav"><span></span><button class="btn" id="go">Comecar simulado &rarr;</button></div></div>';
  function upd(){document.getElementById('cnt').textContent=QS.filter(function(q){return chosenAreas.has(q.area);}).length;}
  upd();
  var chips=app.querySelectorAll('.chipbtn');
  chips.forEach(function(b){b.onclick=function(){var a=b.dataset.a;if(chosenAreas.has(a))chosenAreas.delete(a);else chosenAreas.add(a);if(chosenAreas.size===0)chosenAreas.add(a);b.classList.toggle('on',chosenAreas.has(a));upd();};});
  document.getElementById('go').onclick=function(){if(chosenAreas.size)start();};
}
function renderQuiz(){
  var q=pool[idx];var b=bounds(idx);var bs=b[0],be=b[1];
  var pct=Math.round((idx/pool.length)*100);
  var opts=['A','B','C','D','E'].filter(function(L){return q.opts[L];}).map(function(L){return '<button class="opt'+(answers[idx]===L?' sel':'')+'" data-l="'+L+'"><span class="k">'+L+'</span><span>'+q.opts[L]+'</span></button>';}).join('');
  app.innerHTML='<div class="bar"><i style="width:'+pct+'%"></i></div>'+
    '<div class="meta"><span>Questao '+(idx+1)+' de '+pool.length+'</span><span>Bloco '+(Math.floor(idx/BATCH)+1)+' &middot; '+(idx-bs+1)+'/'+(be-bs)+'</span></div>'+
    '<div class="card"><div class="qtema">'+q.area+' &middot; '+q.tema+'</div><div class="stem">'+q.stem+'</div>'+
    '<div id="opts">'+opts+'</div>'+
    '<div class="nav"><button class="btn ghost" id="prev"'+(idx===0?' disabled':'')+'>&larr; anterior</button>'+
    '<button class="btn" id="next">'+((idx+1===be)?'Corrigir este bloco &rarr;':'Proxima &rarr;')+'</button></div>'+
    '<div class="hint">Responda de cabeca primeiro. Voce pode voltar e mudar antes de corrigir o bloco.</div></div>';
  app.querySelectorAll('.opt').forEach(function(bt){bt.onclick=function(){answers[idx]=bt.dataset.l;app.querySelectorAll('.opt').forEach(function(x){x.classList.toggle('sel',x.dataset.l===bt.dataset.l);});};});
  document.getElementById('prev').onclick=function(){if(idx>0){idx--;render();}};
  document.getElementById('next').onclick=function(){if(idx+1===be){mode='review';reviewI=bs;render();}else{idx++;render();}};
}
function renderReview(){
  var q=pool[reviewI];var b=bounds(reviewI);var bs=b[0],be=b[1];
  var chosen=answers[reviewI], ok=chosen===q.gab;
  var opts=['A','B','C','D','E'].filter(function(L){return q.opts[L];}).map(function(L){var cls='opt';if(L===q.gab)cls+=' correct';else if(L===chosen)cls+=' wrong';return '<div class="'+cls+'"><span class="k">'+L+'</span><span>'+q.opts[L]+'</span></div>';}).join('');
  var vv= chosen ? (ok?'&#10003; Voce acertou':'&#10007; Voce marcou '+chosen+' &middot; gabarito '+q.gab) : 'Nao respondida &middot; gabarito '+q.gab;
  app.innerHTML='<div class="meta"><span>Revisao &middot; bloco '+(Math.floor(reviewI/BATCH)+1)+'</span><span>'+(reviewI-bs+1)+' de '+(be-bs)+'</span></div>'+
    '<div class="card"><div class="qtema">'+q.area+' &middot; '+q.tema+'</div><div class="stem">'+q.stem+'</div>'+
    '<div>'+opts+'</div>'+
    '<div class="expl"><div class="verdict '+(ok?'ok':'no')+'">'+vv+'</div><div class="k">Comentario</div>'+q.com+'</div>'+
    '<div class="nav"><button class="btn ghost" id="rprev"'+(reviewI===bs?' disabled':'')+'>&larr; anterior</button>'+
    '<button class="btn" id="rnext">'+((reviewI+1===be)?'Concluir bloco &rarr;':'Proxima revisao &rarr;')+'</button></div></div>';
  document.getElementById('rprev').onclick=function(){if(reviewI>bs){reviewI--;render();}};
  document.getElementById('rnext').onclick=function(){if(reviewI+1===be){if(be>=pool.length){mode='done';}else{idx=be;mode='quiz';}render();}else{reviewI++;render();}};
}
function renderDone(){
  var c=0;pool.forEach(function(q,i){if(answers[i]===q.gab)c++;});
  var pct=Math.round(100*c/pool.length);
  app.innerHTML='<div class="card"><div class="score"><div class="n">'+c+'/'+pool.length+'</div><div class="l">'+pct+'% de acerto</div></div>'+
    '<div class="hint" style="text-align:center">Simulado concluido. Refaca quando quiser &mdash; as questoes vem embaralhadas.</div>'+
    '<div class="nav" style="justify-content:center"><button class="btn" id="again">Novo simulado</button></div></div>';
  document.getElementById('again').onclick=function(){mode='setup';render();};
}
render();
</script></body></html>"""

out = TPL.replace("__DATA__", data)
open("TEME-Simulado.html","w",encoding="utf-8").write(out)
print("gerado TEME-Simulado.html", len(out), "bytes")
