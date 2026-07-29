# -*- coding: utf-8 -*-
import io, json

d22 = json.load(io.open("_prova2022.json", encoding="utf-8"))
d23 = json.load(io.open("_prova2023.json", encoding="utf-8"))
d24 = json.load(io.open("_prova2024.json", encoding="utf-8"))
d25 = json.load(io.open("_prova2025.json", encoding="utf-8"))
dvirt = json.load(io.open("_prova_virtual.json", encoding="utf-8"))
dvhard = json.load(io.open("_prova_virtual_hard.json", encoding="utf-8"))
daula1 = json.load(io.open("_prova_aula1.json", encoding="utf-8"))
daula2 = json.load(io.open("_prova_aula2.json", encoding="utf-8"))
daula3 = json.load(io.open("_prova_aula3.json", encoding="utf-8"))
daula4 = json.load(io.open("_prova_aula4.json", encoding="utf-8"))
# --- Discursivas (prova teórico-prática 2020-2025) + figuras reconstruídas ---
import _figs_disc
disc = {y: json.load(io.open("_disc%s.json"%y, encoding="utf-8")) for y in ["2020","2021","2022","2023","2024","2025"]}
try:
    dtreino = json.load(io.open("_disc_treino.json", encoding="utf-8"))
except FileNotFoundError:
    dtreino = []
DATA = {"2022": d22, "2023": d23, "2024": d24, "2025": d25, "Virtual": dvirt, "VirtualHard": dvhard, "Aula1": daula1, "Aula2": daula2, "Aula3": daula3, "Aula4": daula4}
for _y in ["2020","2021","2022","2023","2024","2025"]:
    DATA["Disc"+_y] = disc[_y]
if dtreino:
    DATA["DiscTreino"] = dtreino

HTML = r"""<!DOCTYPE html>
<html lang="pt-BR"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Provas Comentadas · TEME</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
  :root{--paper:#f6f4ef;--card:#fff;--ink:#1c1c1a;--body:#2e2e2b;--mut:#6e6e68;--line:#e7e3d9;
        --gold:#b8892b;--green:#4e8a6b;--red:#c25646;--indigo:#3b5bdb;--greenbg:#eef4ef;--redbg:#fbefec;--goldbg:#fbf3e6}
  *{box-sizing:border-box}
  body{margin:0;background:var(--paper);color:var(--body);font-family:'Inter',system-ui,sans-serif;font-size:15.5px;line-height:1.6}
  a{color:inherit}
  .switch{display:flex;gap:0;border-bottom:2px solid var(--ink);position:sticky;top:0;background:var(--paper);z-index:30;padding:14px 20px 0;flex-wrap:wrap}
  .switch a{font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:.1em;text-transform:uppercase;text-decoration:none;color:var(--mut);padding:11px 15px;border-bottom:2px solid transparent;margin-bottom:-2px}
  .switch a:hover{color:var(--ink)}
  .switch a.on{color:var(--ink);border-bottom-color:var(--gold);font-weight:600}
  .switch-toggle{display:none!important}
  .sw-arrow{display:none}
  .switch>a[href="TEME-Provas.html"]{order:-1}
  @media(max-width:760px){
    html,body{overflow-x:hidden!important;max-width:100vw}
    .switch{flex-wrap:nowrap!important;overflow-x:auto!important;-webkit-overflow-scrolling:touch;scrollbar-width:none;padding:8px 14px 0!important;gap:0}
    .switch::-webkit-scrollbar{display:none;height:0}
    .switch>a{display:inline-block!important;white-space:nowrap!important;flex:0 0 auto!important;padding:10px 12px!important;margin:0!important}
    .switch>a[href="TEME-Provas.html"]{order:-1;border-radius:7px;animation:swPulse 2.1s ease-in-out infinite}
    @keyframes swPulse{0%,100%{box-shadow:0 0 0 0 rgba(179,132,31,0)}50%{box-shadow:0 0 12px 1px rgba(179,132,31,.55)}}
    .sw-arrow{display:flex;position:sticky;right:0;flex:0 0 auto;align-items:center;justify-content:flex-end;min-width:40px;padding:0 4px 0 22px;font:700 22px/1 system-ui,sans-serif;color:#b3841f;background:linear-gradient(90deg,rgba(246,244,239,0),rgba(246,244,239,.96) 55%);pointer-events:none;transition:opacity .2s;align-self:stretch}
  }
  .wrap{max-width:820px;margin:0 auto;padding:26px 20px 90px}
  h1{font-family:'Playfair Display',serif;font-weight:700;font-size:40px;line-height:1.05;margin:0 0 6px;color:var(--ink)}
  .sub{font-family:'Playfair Display',serif;font-style:italic;font-size:19px;color:var(--mut);margin:0 0 26px}
  .eyebrow{font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);margin:0 0 8px}
  .card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:20px 22px;margin:0 0 16px}
  .row{display:flex;gap:10px;flex-wrap:wrap}
  .opt{cursor:pointer;border:1.5px solid var(--line);background:var(--card);border-radius:7px;padding:11px 15px;font-size:12.5px;font-weight:600;color:var(--body);font-family:'JetBrains Mono',monospace;transition:.1s}
  .opt:hover{border-color:var(--ink)}
  .opt.sel{border-color:var(--indigo);background:#edf0fc;color:var(--indigo)}
  .btn{cursor:pointer;border:none;border-radius:7px;padding:12px 22px;font-size:13px;font-weight:700;font-family:'Inter';background:var(--ink);color:#fff;letter-spacing:.02em}
  .btn:hover{opacity:.9}
  .btn.ghost{background:transparent;color:var(--ink);border:1.5px solid var(--ink)}
  .btn:disabled{opacity:.35;cursor:not-allowed}
  .pill{display:inline-block;font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:.08em;text-transform:uppercase;padding:4px 9px;border-radius:20px;background:#efece4;color:var(--mut);border:1px solid var(--line)}
  .donebadge{display:inline-block;font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:.05em;padding:4px 9px;border-radius:20px;background:#eef4ef;color:#3f7d5f;border:1px solid #cfe0d4;margin-left:7px;font-weight:600;vertical-align:middle}
  .eyehide{font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.03em;padding:4px 10px;border-radius:20px;background:#fff;color:#8a6a2f;border:1px solid #e3d6b8;margin-left:7px;cursor:pointer;vertical-align:middle}
  .eyehide:hover{border-color:var(--gold);color:var(--gold);background:#faf3e3}
  .qstem{font-size:15.5px;line-height:1.6;color:var(--ink);margin:12px 0 16px}
  .qstem p{margin:0 0 8px} .qstem p:last-child{margin-bottom:0}
  .qfigs{margin:0 0 16px;display:flex;flex-direction:column;gap:12px}
  .qfig{margin:0}
  .qfig svg{width:100%}
  .qfig-img img{width:100%;border:1px solid #d7dde3;border-radius:8px;display:block}
  .realcap{font-size:11px;color:#5b6672;text-align:center;margin-top:4px}
  .capfull{margin-top:6px;padding:7px 10px;background:#eef4ef;border:1px solid #cfe0d4;border-left:3px solid var(--green);border-radius:7px;text-align:left;font-size:11.5px;line-height:1.5;color:#3b4a42}
  .capfull b{color:#2e7d5b}
  .qwrite{width:100%;min-height:120px;margin-top:10px;padding:11px 13px;border:1.5px solid #cdd8f0;border-radius:10px;
    font-family:'Inter',system-ui,sans-serif;font-size:14px;line-height:1.55;color:var(--ink);background:#fcfdff;resize:vertical;box-sizing:border-box}
  .qwrite:focus{outline:none;border-color:var(--indigo);background:#fff}
  .ab-compare{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:10px}
  .ab-col{border:1px solid #dfe5ec;border-radius:10px;padding:11px 13px}
  .ab-col .k{font-family:'JetBrains Mono',monospace;font-size:10.5px;letter-spacing:.06em;text-transform:uppercase;margin-bottom:6px}
  .ab-mine{background:#fbfaf4;border-color:#e3dcc3} .ab-mine .k{color:#9a6b12}
  .ab-gab{background:#eef4ef;border-color:#cfe0d4} .ab-gab .k{color:var(--green)}
  .mine-txt{font-size:14px;line-height:1.55;white-space:normal;color:var(--ink)}
  .mine-empty{font-size:13px;color:var(--mut);font-style:italic}
  .ab-note{font-size:11.5px;color:var(--mut);margin:6px 2px 0}
  @media(max-width:720px){ .ab-compare{grid-template-columns:1fr} }
  .subq{margin-top:12px}
  .subq-h{display:flex;gap:8px;align-items:flex-start;font-size:14px;line-height:1.5;color:var(--ink)}
  .sublab{flex:none;width:20px;height:20px;border-radius:50%;background:#141412;color:#e9c46a;
    font-family:'JetBrains Mono',monospace;font-size:11px;font-weight:700;display:flex;align-items:center;
    justify-content:center;margin-top:2px;text-transform:lowercase}
  .subq .qwrite{min-height:86px;margin-top:6px}
  .cmp-head{font-family:'JetBrains Mono',monospace;font-size:10.5px;letter-spacing:.06em;text-transform:uppercase;
    color:var(--green);margin:12px 0 6px}
  .sub-cmp{margin-bottom:12px;padding-bottom:10px;border-bottom:1px dashed #dfe5ec}
  .sub-cmp:last-child{border-bottom:0}
  .sub-cmp .ab-compare{margin-top:7px}
  .qletter{display:inline-block;width:22px;font-weight:700}
  .ansline{display:flex;gap:10px;align-items:flex-start;padding:9px 12px;border-radius:6px;margin:5px 0;font-size:13.5px}
  .ansline.correct{background:var(--greenbg);border:1px solid #cfe0d4}
  .ansline.wrong{background:var(--redbg);border:1px solid #ecd3ce}
  .ansline.neutral{background:#faf9f6;border:1px solid var(--line)}
  .verdict{font-family:'JetBrains Mono',monospace;font-size:12px;font-weight:600;margin:0 0 8px}
  .verdict.ok{color:var(--green)} .verdict.no{color:var(--red)}
  .com{background:var(--goldbg);border:1px solid #ecd9b3;border-left:3px solid var(--gold);border-radius:6px;padding:14px 16px;font-size:13.5px;line-height:1.62;color:var(--body);margin:12px 0 0}
  .com .k{font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--gold);margin-bottom:7px}
  .prog{font-family:'JetBrains Mono',monospace;font-size:11px;color:var(--mut);letter-spacing:.06em}
  .bar{height:5px;background:#e7e3d9;border-radius:3px;overflow:hidden;margin:10px 0 0}
  .bar>i{display:block;height:100%;background:var(--gold)}
  table{width:100%;border-collapse:collapse;font-size:13px;margin:8px 0}
  th,td{text-align:left;padding:8px 6px;border-bottom:1px solid var(--line)}
  th{font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--mut);font-weight:500}
  td.num{text-align:right;font-family:'JetBrains Mono',monospace}
  .segbar{display:flex;height:9px;border-radius:5px;overflow:hidden;background:#eee;margin-top:3px}
  .foot{font-family:'JetBrains Mono',monospace;font-size:10px;color:var(--mut);margin-top:4px}
  .toggle{display:flex;gap:8px;margin:6px 0 14px;flex-wrap:wrap}
  .infomark{font-family:'JetBrains Mono',monospace;font-size:10px;color:var(--red)}
  .study-grid{display:grid;grid-template-columns:1fr 320px;gap:20px;align-items:start}
  .qtimer{position:absolute;top:10px;right:12px;font-family:'JetBrains Mono',monospace;font-size:11.5px;font-weight:600;padding:2px 9px;border:1px solid #4e8a6b;border-radius:20px;letter-spacing:.02em;background:#fff;color:#4e8a6b;opacity:.9;z-index:2}
  .qnav{display:inline-flex;align-items:center;gap:5px;vertical-align:middle;margin:0 2px}
  .qarrow{border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:6px;min-width:24px;height:24px;line-height:1;font-size:16px;cursor:pointer;padding:0 3px;font-family:inherit}
  .qarrow:hover{border-color:var(--ink)}
  .qarrow:disabled{opacity:.3;cursor:not-allowed}
  .qjump{width:48px;padding:3px 4px;border:1px solid var(--line);border-radius:6px;font-family:'JetBrains Mono',monospace;font-size:12px;font-weight:600;text-align:center;color:var(--ink);background:#fff}
  .qtot{font-family:'JetBrains Mono',monospace;font-size:11px;color:var(--mut)}
  .study-side{position:sticky;top:70px;display:flex;flex-direction:column;gap:12px}
  .side-card{background:#eef2f6;border:1px solid #d7e0e8;border-left:3px solid var(--indigo);border-radius:8px;padding:14px 16px}
  .side-card .k{font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--indigo);margin-bottom:7px}
  .side-card p{font-size:13px;line-height:1.6;color:var(--body);margin:0}
  .ref-line{margin-top:9px;padding-top:7px;border-top:1px dashed #cdd6e0;font-size:11px;line-height:1.45;color:#6a6a62}
  table.wtbl{width:100%;border-collapse:collapse;font-size:11.5px;line-height:1.4;margin:2px 0}
  table.wtbl th{background:#141412;color:#fff;font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:.04em;text-transform:uppercase;padding:4px 6px;text-align:left}
  table.wtbl td{border:1px solid #e2e2da;padding:5px 6px;vertical-align:top}
  table.wtbl .wsec{background:#f2efe7;font-weight:700;font-size:12px;text-align:center;color:#141412}
  table.wtbl .wc{text-align:center;font-family:'JetBrains Mono',monospace;white-space:nowrap;background:#fbfbf8}
  table.wtbl .wa{color:#b5651d;font-weight:700;white-space:nowrap}
  table.wtbl .ws{color:#c0392b;font-weight:700;white-space:nowrap}
  table.wtbl .wm{color:#2e7d5b;font-weight:700;white-space:nowrap}
  table.wtbl .wok{background:#f4f7f2}
  table.wtbl .wd{color:#8a8a80;font-size:10.5px}
  .ref-line b{color:#3b5bdb}
  .side-link{display:block;text-align:center;text-decoration:none;background:var(--ink);color:#fff;border-radius:8px;padding:11px 14px;font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:.06em}
  .side-link:hover{background:#000}
  .study-grid.solo{grid-template-columns:1fr}
  .study-side.rich{position:static}
  .side-head{font-family:'Playfair Display',serif;font-size:18px;font-weight:700;color:var(--ink);margin:2px 0 4px;line-height:1.15}
  .side-card h5{margin:13px 0 3px;font-family:'JetBrains Mono',monospace;font-size:9px;letter-spacing:.13em;text-transform:uppercase;color:var(--indigo)}
  .side-card h5:first-of-type{margin-top:6px}
  .side-card p b{color:var(--ink)}
  .ecg-fig{margin:2px 0 10px;background:#fff;border:1px solid #d7e0e8;border-radius:8px;padding:8px}
  .ecg-fig img{width:100%;display:block;border-radius:4px}
  .ecg-fig figcaption{font-family:'JetBrains Mono',monospace;font-size:9px;color:var(--mut);margin-top:6px;line-height:1.45;text-align:center}
  @media(max-width:760px){.study-grid{grid-template-columns:1fr}.study-side{position:static}}
</style>
</head><body>
<nav class="switch">
  <button class="switch-toggle" type="button" aria-label="menu" onclick="this.closest('.switch').classList.toggle('open')"><span class="bars"></span><span id="sw-label">Menu</span></button>
  <a href="Medicina-do-Esporte-Aprender.html">Cardiopulmonar</a>
  <a href="Ortopedia-Aprender.html">Ortopedia &middot; Brukner &amp; Khan</a>
  <a href="PHSLS-Interativo.html">PHSLS &middot; Emerg&ecirc;ncias</a>
  <a href="PHSLS-Roteiros.html">Roteiros da Pr&aacute;tica</a>
  <a href="TEME-Aprender.html">Preparat&oacute;rio TEME 2026</a>
  <a href="TEME-Simulado.html">Simulado</a>
  <a class="on" href="TEME-Provas.html">Provas Comentadas</a>
</nav>
<script>(function(){var nav=document.querySelector('.switch,.gswitch');if(!nav)return;var a=document.createElement('span');a.className='sw-arrow';a.setAttribute('aria-hidden','true');a.textContent='›';nav.appendChild(a);function u(){var e=nav.scrollLeft+nav.clientWidth>=nav.scrollWidth-4;a.style.opacity=e?'0':'1';}nav.addEventListener('scroll',u,{passive:true});window.addEventListener('resize',u);setTimeout(u,120);})();</script>
<div class="wrap">
  <div class="eyebrow">Provas de t&iacute;tulo &middot; comentadas pelo Prof. Franz</div>
  <h1>Provas Comentadas</h1>
  <p class="sub">Fa&ccedil;a as quest&otilde;es &mdash; a corre&ccedil;&atilde;o vem devagar, com o coment&aacute;rio do professor.</p>
  <div class="toggle">
    <button class="opt" id="tab-fazer" onclick="show('setup')">&#9654; Fazer prova</button>
    <button class="opt" id="tab-study" onclick="show('study')">&#127891; Estudar por quest&otilde;es (one by one)</button>
    <button class="opt" id="tab-stats" onclick="show('stats')">&#128202; Estat&iacute;stica</button>
  </div>
  <div id="app"></div>
</div>
<script>
var PROVAS = __DATA__;
var FIGS = __FIGS__;
var LETTERS = ["A","B","C","D","E"];
var PLABEL = {"Virtual":"Virtual · base","VirtualHard":"Virtual · difícil ⚡","Aula1":"Aula 1","Aula2":"Aula 2","Aula3":"Aula 3 · Ergoespirometria","Aula4":"Aula 4 · Cardio + Ortopedia",
  "Disc2020":"2020 · discursiva","Disc2021":"2021 · discursiva","Disc2022":"2022 · discursiva","Disc2023":"2023 · discursiva","Disc2024":"2024 · discursiva","Disc2025":"2025 · discursiva","DiscTreino":"Treino · inéditas ✎"};
function pgroup(p){ if(/^Disc/.test(p)) return "Discursivas (teórico-prática)"; if(/^\d{4}$/.test(p)) return "Provas de título"; if(/^Aula\d+$/.test(p)) return "Questões resolvidas em aula"; return "Simulados virtuais"; }
var GORDER = ["Discursivas (teórico-prática)","Provas de título","Questões resolvidas em aula","Simulados virtuais"];
// renderiza as figuras anexas a uma questão. Cada item pode ser:
//   - objeto {src, cap}  -> imagem real com legenda própria (figura de livro / anexo)
//   - string "img/..."   -> imagem real com legenda genérica
//   - string id de FIGS  -> SVG reconstruído
//   - string "<svg...>"  -> SVG inline
function qFigs(q,rev){ if(!q.figs||!q.figs.length) return "";
  var h='<div class="qfigs">'; for(var i=0;i<q.figs.length;i++){ var f=q.figs[i];
    if(f&&typeof f==="object"&&f.src){
      if(f.after&&!rev) continue;                       // figura-resumo: só após revelar
      var cap=(f.cap||"&#128248; figura real");
      if(rev&&f.capFull) cap+='<div class="capfull">'+f.capFull+'</div>';
      h+='<figure class="qfig qfig-img"><img src="'+f.src+'" alt="figura do caso" loading="lazy">'
        +'<figcaption class="realcap">'+cap+'</figcaption></figure>';
    } else if(typeof f==="string" && (/\.(jpg|jpeg|png|gif|webp)$/i.test(f)||/^\/?img\//.test(f))){
      h+='<figure class="qfig qfig-img"><img src="'+f+'" alt="anexo do caso" loading="lazy">'
        +'<figcaption class="realcap">&#128248; ECG/imagem real — anexo do caso</figcaption></figure>';
    } else {
      var svg=(f&&f.charAt(0)==="<")?f:(FIGS[f]||""); if(svg) h+='<figure class="qfig">'+svg+'</figure>';
    } }
  return h+'</div>'; }
var st = {prova:null, size:10, start:0, order:[], idx:0, ans:{}, mode:"setup"};
var HKEY = "teme_provas_hist_v1";
function hist(){ try{return JSON.parse(localStorage.getItem(HKEY)||"{}");}catch(e){return {};} }
function saveHist(h){ try{localStorage.setItem(HKEY, JSON.stringify(h));}catch(e){} }

// ===== Memória das questões já respondidas (Provas Comentadas) =====
// DONO (Paulo, cookie mde_role=owner): grava na NUVEM (Vercel KV via /api/palace),
// então o "já respondi" segue entre aparelhos. CONVIDADO (teme2025, mde_role=guest):
// memória só do navegador (não sobe nada). Cada questão guarda a resposta escrita/
// marcada + o carimbo. temeAns.clear() = apagar p/ refazer (o olhinho).
var _AK="teme_ans_v1";
var _isGuest=/(?:^|;\s*)mde_role=guest/.test(document.cookie);
function _ansLoad(){ try{return JSON.parse(localStorage.getItem(_AK))||{};}catch(e){return {};} }
function _ansSave(o){ try{localStorage.setItem(_AK,JSON.stringify(o));}catch(e){} }
var ANS=_ansLoad();
var temeAns={
  get:function(qid){ var r=ANS[qid]; return (r&&r.r)?r:null; },
  set:function(qid,w,p){ ANS[qid]={w:w||{},p:p||null,r:1,t:Date.now()}; _ansSave(ANS); _ansPush(qid); },
  clear:function(qid){ ANS[qid]={w:{},p:null,r:0,t:Date.now()}; _ansSave(ANS); _ansPush(qid); }
};
window.temeAns=temeAns;
var _AAPI="/api/palace", _APFX="prov::", _aoff=false, _abusy=false;
function _entry(qid){ var r=ANS[qid]; return {v:JSON.stringify(r), t:r.t||0}; }
function _apply(j){ if(!j||!j.store)return; var s=j.store,ch=false;
  for(var k in s){ if(k.indexOf(_APFX)!==0)continue; var e=s[k]; if(!e||typeof e.t!=="number")continue;
    var qid=k.slice(_APFX.length), cur=ANS[qid];
    if(!cur||e.t>(cur.t||0)){ var rec; try{rec=JSON.parse(e.v);}catch(_){continue;} if(!rec)continue; rec.t=e.t; ANS[qid]=rec; ch=true; } }
  if(ch) _ansSave(ANS); }
function _apost(entries){ if(_isGuest||_aoff)return;
  fetch(_AAPI,{method:"POST",credentials:"same-origin",headers:{"Content-Type":"application/json"},body:JSON.stringify({entries:entries})})
   .then(function(r){return r.json();}).then(function(j){ if(j&&j.off){_aoff=true;return;} _apply(j); }).catch(function(){}); }
function _ansPush(qid){ if(_isGuest)return; var e={}; e[_APFX+qid]=_entry(qid); _apost(e); }
function _ansSyncAll(){ if(_isGuest||_aoff||_abusy)return; _abusy=true; var e={}; for(var q in ANS){ e[_APFX+q]=_entry(q); }
  fetch(_AAPI,{method:"POST",credentials:"same-origin",headers:{"Content-Type":"application/json"},body:JSON.stringify({entries:e})})
   .then(function(r){return r.json();}).then(function(j){ _abusy=false; if(j&&j.off){_aoff=true;return;} _apply(j); }).catch(function(){_abusy=false;}); }
if(!_isGuest){ _ansSyncAll(); setInterval(_ansSyncAll,15000); window.addEventListener("focus",_ansSyncAll); }

var root = document.getElementById("app");
function esc(s){ return (s||"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;"); }

function show(which){
  document.getElementById("tab-fazer").className = which==="setup"?"opt sel":"opt";
  document.getElementById("tab-study").className = which==="study"?"opt sel":"opt";
  document.getElementById("tab-stats").className = which==="stats"?"opt sel":"opt";
  if(which==="stats"){ st.mode="stats"; renderStats(); }
  else if(which==="study"){ st.mode="study"; renderStudyThemes(); }
  else { st.mode="setup"; renderSetup(); }
}

/* ===== Estudar por questões (one by one) — todas as provas juntas, por tema ===== */
// normaliza qualquer "area" para um dos temas canônicos
function themeOf(area){
  var a=(area||"").toLowerCase();
  if(/ortoped|aquiles|lombar|fratura|entorse|menisco|lca|tendin|ombro|joelho|tornozelo|luxa|semiolog/.test(a)) return "Ortopedia esportiva";
  if(/doping|wada|ergog[êe]nico|beta-alanina|creatina|cafe[íi]na|anaboliz|suplement/.test(a)) return "Doping & ergogênicos";
  if(/ergoespiro|limiar|lv1|lv2|v-slope|tecp|pulso de o|equivalente ventil/.test(a)) return "Ergoespirometria & limiares";
  if(/ergometr|teste de esfor|infra de st|isquemi|duke|bruce/.test(a)) return "Ergometria & teste de esforço";
  if(/morte s[úu]bita|ecg|arritmia|canalopat|hcm|cmh|davd|brugada|qt longo|commotio|coronari|s[íi]ncope|septo/.test(a)) return "Cardiologia · morte súbita & ECG";
  if(/reabilita|dac|coronariopat|insufici[êe]ncia card|p[óo]s-iam|transplante|weber/.test(a)) return "Reabilitação & cardiopatia";
  if(/nutri|prote[íi]na|whey|ferro|anemia|carboidrat|hidrata|red-s|red s/.test(a)) return "Nutrição & RED-S";
  if(/emerg|trauma|concuss|calor|heat|afogamento|hipotermia|pneumot|rcp|dea|anafilax/.test(a)) return "Emergências & trauma";
  if(/popula[çc]|idoso|envelhec|gestante|crian|paral[íi]mpic|diabet|c[âa]ncer|mulher/.test(a)) return "Populações especiais & clínica";
  // fisiologia é o guarda-chuva do resto (bioenergética, fibras, substratos, força, destreino, respostas)
  return "Fisiologia do exercício";
}
// resumo científico + link por tema
var THEME_CONTENT = {
 "Fisiologia do exercício":{r:"3 sistemas simultâneos (ATP-CP 1 ATP / glicolítico 2–3 / oxidativo 36–129). Fibras I (vermelha/oxidativa) × II (branca/glicolítica); idoso perde a II. R 0,70 gordura / 1,00 CHO. Fick: V̇O₂=(FC×VS)×dif(a-v)O₂.",ref:"McArdle, Katch & Katch — <i>Essentials of Exercise Physiology</i> (cap. 6); ver Fisiologia Essencial (VO₂máx & Cardiovascular).",h:"TEME-Revisao-FisiologiaVO2.clareza.html"},
 "Ergoespirometria & limiares":{r:"LV1 pelo V-slope (quebra ~1→>1) e nadir V̇E/V̇O₂; LV2 = compensação respiratória (nadir V̇E/V̇CO₂, ↓PetCO₂). No saudável o limitante é o débito cardíaco. Prognóstico IC: V̇O₂ pico (Weber) + V̇E/V̇CO₂ slope.",h:"TEME-Revisao-Aula05.clareza.html"},
 "Ergometria & teste de esforço":{r:"Isquemia = infra ST ≥1 mm horizontal/descendente a 60–80 ms do ponto J (ECG é evento tardio). Capacidade funcional (METs) = preditor mais forte. Duke = tempo − 5×infra − 4×angina. Queda da PAS = alerta.",h:"TEME-Revisao-Aula05.clareza.html"},
 "Cardiologia · morte súbita & ECG":{r:"MS bimodal: <35a CMH/anomalia de coronária/DAVD/canalopatias; ≥35a DAC. Septo ≤12 fisiológico / 13–15 cinzenta / ≥15 patológico. Onda T negativa = investigar. Commotio cordis = FV em coração normal.",h:"TEME-Revisao-Aula07.clareza.html"},
 "Reabilitação & cardiopatia":{r:"Reab. cardíaca (classe I) reduz mortalidade ~20–25%; Fase II supervisionada é o núcleo. Regressão de placa >2200 kcal/sem. Transplante: V̇O₂ pico <14 (<12 se β-bloq). Weber A>20/B16–20/C10–16/D<10.",h:"TEME-Revisao-CardioEsporte.clareza.html"},
 "Doping & ergogênicos":{r:"Lista WADA S0–S9, M1–M3, P1. Anabolizante = ano todo; glicocorticoide/estimulante = só competição. Beta-bloqueador proibido no tiro (P1). Infusão IV >100 mL/12h = M2.2. TUE: 4 critérios. Substâncias de abuso = cocaína/THC/MDMA/heroína.",h:"TEME-Revisao-Doping.clareza.html"},
 "Nutrição & RED-S":{r:"Glicogênio ~300–500 g (limita a fadiga). CHO 3–5 a 8–12 g/kg/dia; 30–60 g/h no exercício. Proteína 1,2–2,0 g/kg. RED-S: disponibilidade energética <30 kcal/kg MLG. Whey: caseína<isolado<hidrolisado.",h:"TEME-Revisao-Ergogenicos.clareza.html"},
 "Populações especiais & clínica":{r:"Diferença de V̇O₂máx por sexo é quantitativa. Tríade/RED-S: baixa energia → disfunção menstrual → baixa DMO. Idoso perde fibra tipo 2 → treino de força. Gestação de baixo risco: exercício liberado.",h:"TEME-Revisao-Aula03.clareza.html"},
 "Emergências & trauma":{r:"XABCDE (X = hemorragia). Intermação = T>40°C + SNC → resfriar antes de transportar. Afogamento = hipóxico (A-B-C). Pneumotórax hipertensivo = clínico → agulha 5º EIC. Concussão: na dúvida, remove.",h:"TEME-Revisao-Aula08.clareza.html"},
 "Ortopedia esportiva":{r:"Entorse (ligamento) × estiramento (músculo). LTFA = entorse mais comum; sindesmose = entorse alta. Testes: Lachman (LCA), McMurray (menisco), Thompson (Aquiles), Finkelstein (De Quervain). Colo do fêmur = fratura de estresse de alto risco.",h:"TEME-Revisao-OrtopediaEssencial.clareza.html"}
};
/* ===== Conteúdo DIRIGIDO por subtema (cardio + ergoespirometria) — texto elucidativo + traçado ===== */
var RICH = {
 // ---------- Cardiologia · morte súbita & ECG ----------
 "miocardite":{t:"Miocardite aguda e morte súbita",
   dx:"O mecanismo da MS é <b>arritmia ventricular por reentrada</b>: os focos de inflamação e fibrose criam ilhas de condução lenta que fecham o circuito reentrante (TV → FV). O ECG é inespecífico — pode haver supra de ST côncavo (se pericardite associada), alterações difusas de ST-T, BAV, extrassístoles e TV. Marcadores (troponina) elevados; RM cardíaca com realce tardio meso/epicárdico fecha o diagnóstico.",
   cond:"<b>Afastamento esportivo de 3 a 6 meses.</b> Retorno somente com função de VE normal, ausência de arritmias em Holter e teste ergométrico, e normalização de marcadores/RM. Na fase aguda o exercício é proibido (aumenta necrose e risco de MS).",
   epi:"Responsável por ~5–10% das mortes súbitas em atletas jovens. Etiologia mais comum é <b>viral</b> (Coxsackie B, adenovírus, parvovírus B19).",
   img:"img/ecg-tv-complexo-largo-clean.jpg", cap:"TV de complexo largo — via final comum da MS na miocardite.",
   h:"TEME-Revisao-Aula07.clareza.html"},
 "cmh":{t:"Cardiomiopatia hipertrófica (CMH)",
   dx:"Hipertrofia de VE não explicada por sobrecarga. <b>Septo ≥15 mm</b> (13–15 mm = zona cinzenta, 13–15 sobreposto ao coração de atleta; ≤12 mm fisiológico). ECG anormal em ~90%: ondas Q patológicas, inversão de T, sobrecarga de VE. Diferencia-se do coração de atleta por: cavidade VE pequena (não dilatada), disfunção diastólica, história familiar e ausência de regressão com destreino.",
   cond:"Estratificação de risco de MS (espessura ≥30 mm, síncope, TVNS, HF de MS, resposta pressórica anormal) → <b>CDI</b> nos de alto risco. Liberação esportiva individualizada (diretrizes recentes menos restritivas). Rastreio familiar de 1º grau.",
   epi:"<b>Causa nº 1 de MS em atletas jovens</b> (EUA). Prevalência ~1:500. Herança autossômica dominante (genes sarcoméricos).",
   ref:"Maron BJ — CMH como principal causa de MS em atletas jovens (registros dos EUA); septo ≥15 mm (diretrizes AHA/ESC).",
   img:"img/ecg-hve-atleta.jpg", cap:"HVE por critério de voltagem (ECG de marchador olímpico, 1973→1979) — o padrão fisiológico do coração de atleta, a diferenciar da CMH.",
   figs:[
     {src:"img/ell-qpatol-1227.jpg",cap:"Ondas Q septais — ajudam a caracterizar a hipertrofia septal."},
     {src:"img/ell-cmh-2128.jpg",cap:"Dados de exercício em paciente com CMH não-obstrutiva."}
   ],
   h:"TEME-Revisao-Aula07.clareza.html"},
 "davd":{t:"DAVD / displasia arritmogênica do VD",
   dx:"Substituição fibrogordurosa progressiva do miocárdio do VD. Tríade no ECG: <b>onda épsilon</b> (deflexão no fim do QRS em V1–V3), <b>inversão de T em V1–V3</b> (após os 14 anos, sem BRD) e <b>prolongamento do QRS / TAD</b>. A TV tem morfologia de BRE (origem no VD). Critérios de Task Force (imagem + ECG + arritmia + histologia + família).",
   cond:"<b>Restrição a exercício de alta intensidade — o esforço acelera a doença.</b> Betabloqueador, antiarrítmico e <b>CDI</b> nos de alto risco. Rastreio familiar.",
   epi:"Causa importante de MS em jovens, com destaque no <b>Vêneto (nordeste da Itália)</b>. Herança autossômica dominante (proteínas desmossômicas).",
   img:"img/ecg-arvc-triade-clean.jpg", cap:"Tríade da DAVD: onda épsilon + T invertida V1–V3 + alargamento terminal do QRS.",
   figs:[
     {src:"img/ell-ondat-1230.jpg",cap:"Inversão de onda T em V1–V3 — achado de investigação (também visto na DAVD)."}
   ],
   h:"ECG-Dicionario.html#davd"},
 "brugada":{t:"Síndrome de Brugada",
   dx:"Canalopatia de sódio (SCN5A). <b>Padrão tipo 1 (diagnóstico)</b>: supra de ST ≥2 mm com formato <b>coved</b> (descendente) seguido de T negativa em V1–V2. Desmascarado por febre, bloqueadores de sódio e vagotonia. Tipo 2 (saddleback) não é diagnóstico isolado.",
   cond:"<b>Tratar febre agressivamente</b> (antitérmico), evitar drogas gatilho (lista brugadadrugs), evitar álcool/refeição copiosa. <b>CDI</b> se sintomático (síncope, MS abortada) ou TV/FV documentada.",
   epi:"Predomínio em <b>homens</b>, ascendência do sudeste asiático; eventos e MS tipicamente <b>noturnos / em repouso</b> (tônus vagal).",
   img:"img/ecg-brugada.jpg", cap:"Padrão de Brugada tipo 1 — supra de ST coved em V1–V2.",
   h:"ECG-Dicionario.html#brugada"},
 "qt":{t:"Síndrome do QT longo",
   dx:"Prolongamento do intervalo QTc (<b>>460 ms mulher / >480 ms homem</b>; >500 ms alto risco) → risco de <b>torsades de pointes</b>. Formas congênitas com gatilhos característicos: <b>LQT1</b> (exercício, sobretudo natação), <b>LQT2</b> (susto/emoção, som), <b>LQT3</b> (sono/repouso).",
   cond:"<b>Betabloqueador</b> (base do tratamento, esp. LQT1/2), evitar drogas que prolongam QT, corrigir eletrólitos (K/Mg). CDI nos de alto risco.",
   epi:"Canalopatia; causa de síncope/MS e de <b>afogamento inexplicado</b> em jovens (LQT1 na natação).",
   img:"img/ecg-qt-longo.jpg", cap:"ECG de repouso e recuperação — homem de 40a com QT longo e forte história familiar (Ellestad).",
   figs:[
     {src:"img/ell-qtlongo-1228.jpg",cap:"QTc corrigido plotado a cada minuto do exercício — o QT longo não encurta adequadamente."}
   ],
   h:"ECG-Dicionario.html#qt"},
 "commotio":{t:"Commotio cordis",
   dx:"Impacto torácico de baixa energia sobre o precórdio num <b>período elétrico vulnerável</b> (~10–30 ms na fase ascendente da onda T), em <b>coração estruturalmente normal</b> — mecanismo de <b>acoplamento mecanoelétrico</b>. O desfecho mais comum é a <b>FV</b>, mas a série de casos mostra um leque de arritmias: TV, flutter ventricular, TSV, FA, taquicardia da via de saída do VD, EV e assístole. Impacto que cai sobre o <b>QRS</b> tende a gerar BAV/BRE/supra de ST em vez de FV.",
   cond:"<b>Desfibrilação precoce é tudo</b> — RCP de alta qualidade + <b>DEA imediato</b>. Com RCP+DEA a sobrevida subiu para <b>>50%</b> nos anos recentes (era <15% no passado). Prevenção: <b>bolas mais macias</b> (safety balls) e protetores torácicos — que reduzem, mas não eliminam, o risco.",
   epi:"302 casos esportivos + 132 não-esportivos publicados; forte predomínio <b>masculino (~94%)</b>. Nos esportes: <b>beisebol 38%</b>, futebol americano 12%, futebol 11%, lacrosse 11%, softball 7%, hóquei 6%. Fora do esporte: violência 46%, atividade diária 43%, acidente automobilístico 11%.",
   img:"img/ecg-commotio-arritmias.jpg", cap:"Leque de arritmias do commotio cordis — de EV e FA à FV e assístole (Dickey et al., JAHA 2026).",
   img2:"img/commotio-esportes.jpg", cap2:"Distribuição por esporte — beisebol lidera com 38% dos casos.",
   h:"TEME-Revisao-Aula07.clareza.html"},
 "coronaria":{t:"Anomalia de origem das coronárias",
   dx:"Origem anômala — a mais perigosa é a <b>coronária esquerda saindo do seio de Valsalva direito com trajeto interarterial</b> (entre aorta e tronco pulmonar) → compressão e isquemia no esforço. ECG e teste ergométrico costumam ser <b>normais em repouso</b>; diagnóstico por angioTC/RM.",
   cond:"<b>Correção cirúrgica</b> (reimplante/unroofing) nos de alto risco anatômico; restrição esportiva até correção.",
   epi:"<b>2ª causa de MS em atletas jovens</b> nos EUA (após a CMH). Muitas vezes a MS é a primeira manifestação.",
   img:"img/coronarias-territorios-ve.jpg", cap:"Territórios coronarianos do VE — referência anatômica.",
   h:"TEME-Revisao-Aula07.clareza.html"},
 "atleta-ecg":{t:"ECG do atleta — fisiológico × patológico",
   dx:"Adaptações <b>fisiológicas</b> (critérios internacionais/Seattle, não investigar isolados): bradicardia sinusal, BAV de 1º grau, repolarização precoce, BRD incompleto, sobrecarga de VE por voltagem isolada. Achados <b>patológicos</b> (investigar): inversão de T (fora de V1–V3), infra de ST, Q patológica, onda épsilon, pré-excitação, QT longo/curto, padrão de Brugada, BAV avançado.",
   cond:"Achado patológico → <b>ecocardiograma ± RM cardíaca</b> e avaliação especializada antes de liberar.",
   epi:"O rastreamento pré-participação com ECG (modelo italiano do Vêneto) reduziu a MS em atletas em ~<b>90%</b> ao longo de duas décadas.",
   img:"img/ecg-conducao-brd.jpg", cap:"BRD incompleto — padrão de condução comum e benigno no atleta treinado.",
   figs:[
     {src:"img/ell-ondat-1229.jpg",cap:"Onda T: pseudonormalização com o exercício (mulher 32a assintomática, teste normal)."}
   ],
   h:"TEME-Revisao-Aula07.clareza.html"},
 "sincope":{t:"Síncope no atleta",
   dx:"O que muda o prognóstico é o <b>momento</b>: síncope <b>durante o esforço</b> = bandeira vermelha (cardiopatia estrutural ou canalopatia) → investigação completa. Síncope <b>pós-esforço</b> ou com pródromos (calor, sudorese, visão turva) = geralmente <b>neuromediada/benigna</b>.",
   cond:"Síncope durante o exercício → afastar e investigar (ECG, eco, Holter, teste, ± RM) antes de liberar. Neuromediada → medidas posturais e hidratação.",
   epi:"A síncope de esforço pode ser o único aviso de risco de MS.",
   h:"TEME-Revisao-CardioEsporte.clareza.html"},
 "tv":{t:"Taquicardia ventricular",
   dx:"≥3 batimentos de origem ventricular, <b>QRS largo (>120 ms)</b>, dissociação AV, capturas/fusões. <b>Monomórfica</b> (mesma morfologia = cicatriz/reentrada) × <b>polimórfica</b> (morfologia variável = isquemia aguda ou QT longo→torsades). <b>Sustentada ≥30 s</b> ou com instabilidade; não sustentada <30 s.",
   cond:"Com pulso e instável → <b>cardioversão sincronizada</b>; sem pulso / FV → <b>desfibrilação</b> imediata + RCP. Estável monomórfica → antiarrítmico.",
   epi:"Via final comum da MS relacionada ao esforço.",
   img:"img/ecg-tv-complexo-largo-clean.jpg", cap:"TV monomórfica de complexo largo.",
   h:"ECG-Dicionario.html#tv"},
 // ---------- Reabilitação & cardiopatia ----------
 "reab-fases":{t:"Reabilitação cardíaca — fases",
   dx:"<b>Fase I</b> (hospitalar): mobilização precoce, baixa intensidade. <b>Fase II</b> (ambulatorial supervisionada, 3–6 meses): núcleo do programa, ECG/monitorização, é a fase que mais reduz eventos. <b>Fase III/IV</b> (manutenção, longo prazo): autonomia e aderência.",
   cond:"Prescrição por FC de reserva (Karvonen) ou pela FC de limiar do teste; iniciar 50–60% e progredir. Componente de força liberado após avaliação.",
   epi:"Reabilitação cardíaca é <b>recomendação classe I</b> e reduz mortalidade cardiovascular em ~<b>20–25%</b>.",
   h:"TEME-Revisao-CardioEsporte.clareza.html"},
 "weber":{t:"Classificação de Weber / VO₂ pico",
   dx:"Estratifica gravidade da IC pelo <b>VO₂ pico</b> na ergoespirometria: <b>A >20</b> · <b>B 16–20</b> · <b>C 10–16</b> · <b>D <10</b> mL/kg/min. Quanto menor o VO₂ pico e maior o slope VE/VCO₂, pior o prognóstico.",
   cond:"<b>VO₂ pico <14</b> mL/kg/min (ou <b><12</b> se em betabloqueador) é critério para <b>transplante cardíaco</b>. Guia a intensidade e a indicação de dispositivos.",
   epi:"O VO₂ pico é um dos preditores prognósticos mais fortes na insuficiência cardíaca.",
   ref:"Classificação de Weber; VO₂ pico &lt;14 (&lt;12 se β-bloq) p/ transplante — Mancini DM; slope VE/VCO₂ &gt;35 (Wasserman).",
   h:"TEME-Revisao-CardioEsporte.clareza.html"},
 "dac-reab":{t:"Prescrição pós-IAM / DAC",
   dx:"Após IAM/revascularização, o teste ergométrico (ou ergoespirometria) define a <b>capacidade funcional</b> e a <b>FC de treino</b>. Isquemia residual, arritmia ou queda de PAS contraindicam progressão.",
   cond:"Exercício aeróbio 3–5×/sem em intensidade moderada guiada por limiar/FC de reserva; força após estabilização. Gasto <b>>2200 kcal/semana</b> associa-se a regressão de placa.",
   epi:"Programa estruturado reduz reinternação e mortalidade pós-evento.",
   h:"TEME-Revisao-CardioEsporte.clareza.html"},
 // ---------- Ergoespirometria & limiares ----------
 "lv1":{t:"Primeiro limiar (LV1 / limiar aeróbio)",
   dx:"Ponto em que o lactato começa a subir e o tamponamento gera CO₂ extra. Identificado pelo <b>V-slope</b> (VCO₂ passa a subir mais que VO₂) e pelo <b>nadir do equivalente ventilatório de O₂ (VE/VO₂)</b>, sem queda do PetO₂ ainda.",
   cond:"Marca a transição do domínio moderado→pesado; base para prescrição de intensidade aeróbia.",
   epi:"No indivíduo saudável, o fator limitante do VO₂máx é o <b>débito cardíaco</b>, não a ventilação.",
   h:"TEME-Revisao-Aula05.clareza.html"},
 "lv2":{t:"Segundo limiar (LV2 / compensação respiratória)",
   dx:"Ponto de <b>compensação respiratória</b>: a hiperventilação já não neutraliza a acidose. Identificado pelo <b>nadir do VE/VCO₂</b> e pela <b>queda do PetCO₂</b>. Acima dele, domínio severo (VO₂ não estabiliza).",
   cond:"Delimita o topo da zona sustentável; útil para prescrever e prever tolerância de alta intensidade.",
   epi:"LV2 corresponde aproximadamente ao limiar anaeróbio 'clássico'.",
   h:"TEME-Revisao-Aula05.clareza.html"},
 "vo2max":{t:"VO₂máx e equação de Fick",
   dx:"<b>VO₂ = (FC × VS) × dif(a-v)O₂</b>. Platô do VO₂ apesar do aumento de carga = VO₂máx verdadeiro (critério: R >1,10, FC máx prevista, platô, lactato alto). Sem platô = VO₂ pico.",
   cond:"Determinante central: o <b>débito cardíaco</b> (FC × VS) responde pela maior parte da diferença entre indivíduos e do ganho com treino.",
   epi:"A diferença de VO₂máx entre sexos é <b>quantitativa</b> (massa muscular, Hb, volume sistólico), não qualitativa.",
   ref:"Equação de Fick; VO₂máx limitado pelo débito cardíaco no saudável — McArdle / Wasserman, <i>Principles of Exercise Testing</i>.",
   h:"TEME-Revisao-FisiologiaVO2.clareza.html"},
 "pulso-o2":{t:"Pulso de oxigênio",
   dx:"<b>Pulso de O₂ = VO₂ / FC</b>, surrogate do <b>volume sistólico</b>. Curva que aplaina precocemente ou cai sugere limitação cardíaca (isquemia, disfunção de VE).",
   cond:"Ajuda a diferenciar limitação cardíaca de ventilatória/periférica no TCPE.",
   epi:"Marcador indireto de desempenho do VS ao esforço.",
   h:"TEME-Revisao-Aula05.clareza.html"},
 "prognostico-ic":{t:"Ergoespirometria na IC — prognóstico",
   dx:"Os dois marcadores prognósticos mais fortes: <b>VO₂ pico</b> (Weber) e o <b>slope VE/VCO₂</b> (eficiência ventilatória — quanto maior, pior). Oscilação ventilatória ao exercício também é ominosa.",
   cond:"VO₂ pico <14 (<12 se betabloqueado) → avaliar transplante; slope VE/VCO₂ >35 = alto risco.",
   epi:"Combinar VO₂ pico + slope VE/VCO₂ refina a estratificação na IC.",
   h:"TEME-Revisao-CardioEsporte.clareza.html"},
 // ---------- Ergometria & teste de esforço ----------
 "isquemia-st":{t:"Isquemia no teste ergométrico",
   dx:"Critério de isquemia: <b>infra de ST ≥1 mm horizontal ou descendente, a 60–80 ms do ponto J</b>. O infra de ST é <b>evento tardio</b> da cascata isquêmica (perfusão e função alteram antes). Supra de ST em derivação sem Q prévia = isquemia transmural (raro, grave).",
   cond:"Positividade + clínica define conduta; teste de imagem (cintilografia/eco-estresse) aumenta acurácia quando o ECG basal é alterado.",
   epi:"Sensibilidade limitada isoladamente; a <b>capacidade funcional (METs)</b> é preditor prognóstico mais forte que o infra de ST.",
   ref:"Infra de ST a 60–80 ms do ponto J; METs &gt; infra como preditor — Ellestad, <i>Stress Testing</i>; Escore de Duke (Mark DB).",
   img:"img/ecg-infra-st-medida.jpg", cap:"Como medir o infra de ST: a partir da linha P-Q, no ponto J e a 80 ms (0,08 s) — depressões de 1, 2 e 3 mm.",
   figs:[
     {src:"img/ell-infrast-218.jpg",cap:"Contornos de ST ANORMAIS (ascendente, horizontal, descendente) — repouso × exercício máximo."},
     {src:"img/ell-infrast-125.jpg",cap:"Infra ASCENDENTE (upsloping): medir o ângulo; ascendente rápido costuma ser benigno."}
   ],
   h:"TEME-Revisao-Aula05.clareza.html"},
 "duke":{t:"Escore de Duke (treadmill)",
   dx:"<b>Duke = tempo de exercício (min) − 5 × (infra de ST em mm) − 4 × (índice de angina)</b> [0 nenhuma, 1 limitante, 2 interrompe]. Estratifica risco: ≥+5 baixo · −10 a +4 intermediário · ≤−11 alto risco.",
   cond:"Escore alto risco → investigação anatômica/revascularização; baixo risco → conduta conservadora.",
   epi:"Ferramenta prognóstica validada no protocolo de Bruce.",
   figs:[
     {src:"img/ell-infrast-145.jpg",cap:"Família de curvas de infra de ST e a probabilidade de doença coronariana associada."}
   ],
   h:"TEME-Revisao-Aula05.clareza.html"},
 "mets":{t:"Capacidade funcional (METs)",
   dx:"1 MET = 3,5 mL O₂/kg/min. A capacidade funcional atingida no teste é o <b>preditor prognóstico isolado mais forte</b>; cada MET a mais reduz mortalidade ~12%.",
   cond:"<b><5 METs</b> = alto risco / mau prognóstico; ≥10 METs = excelente prognóstico independentemente de outros achados.",
   epi:"Vale para populações amplas (cardiopatas e saudáveis).",
   h:"TEME-Revisao-Aula05.clareza.html"},
 "criterios-interrupcao":{t:"Critérios de interrupção do teste",
   dx:"Absolutos (parar sempre): queda de PAS >10 mmHg com isquemia, angina moderada-grave, sintomas de SNC, sinais de má perfusão, <b>TV sustentada</b>, supra de ST, vontade do paciente. Relativos: infra de ST ≥2 mm, arritmia complexa, PAS >250/115, fadiga/dispneia, BRE novo.",
   cond:"Diferença de referência: <b>ACC/AHA</b> e <b>ESC/ACSM</b> têm listas ligeiramente distintas (nº de itens) — conheça as duas.",
   epi:"Segurança do teste depende de reconhecer os critérios absolutos.",
   h:"TEME-Revisao-Aula05.clareza.html"},
 "resposta-pas":{t:"Resposta pressórica ao esforço",
   dx:"O normal é a <b>PAS subir</b> progressivamente e a PAD manter/cair levemente. <b>Queda da PAS ≥10 mmHg</b> abaixo do basal com esforço crescente = resposta anormal (disfunção de VE grave, isquemia extensa, obstrução) e critério de parada.",
   cond:"Resposta hipotensiva → interromper e investigar. Resposta hipertensiva exagerada (PAS >210 H / >190 M) associa-se a HAS futura.",
   epi:"A hipotensão de esforço é marcador de mau prognóstico.",
   h:"TEME-Revisao-Aula05.clareza.html"},
 // ---------- Fisiologia do exercício ----------
 "aptidao-cardio":{t:"Aptidão cardiorrespiratória & prognóstico",
   dx:"A aptidão cardiorrespiratória (VO₂ pico / capacidade funcional em METs) é <b>inversamente associada</b> à mortalidade geral e cardiovascular, ao IAM, ao AVE isquêmico, ao diabetes tipo 2 e à <b>insuficiência cardíaca</b> — é um dos marcadores de risco mais fortes que existem.",
   cond:"Medida objetivamente no TCPE (padrão-ouro) ou estimada em METs no teste ergométrico. Baixa aptidão é fator de risco <b>independente e modificável</b> — prescrição de exercício melhora o VO₂ e o prognóstico.",
   epi:"Cada <b>1 MET</b> a mais de capacidade funcional associa-se a ~<b>12–17% menor mortalidade</b>. Capacidade funcional é preditor prognóstico mais forte que fatores de risco clássicos.",
   ref:"Kokkinos P. et al. — capacidade funcional (METs) e mortalidade (coortes de teste de esforço); ACSM Guidelines 10ª ed. · ver Fisiologia Essencial (VO₂máx & Cardiovascular).",
   h:"TEME-Revisao-FisiologiaVO2.clareza.html"},
 "fibras":{t:"Tipos de fibra muscular",
   dx:"<b>Tipo I</b> (vermelha, oxidativa, lenta, resistente à fadiga) × <b>Tipo II</b> (branca, glicolítica, rápida, potente, fadigável — IIa intermediária, IIx pura). A proporção é geneticamente determinada; o treino muda pouco o tipo, mais o desempenho de cada uma.",
   cond:"Endurance recruta preferencialmente as I; força/potência, as II. Recrutamento segue o <b>princípio do tamanho</b> (Henneman): I primeiro, II conforme a carga.",
   epi:"O <b>idoso perde seletivamente fibra tipo II</b> (sarcopenia) → treino de força é a intervenção-chave.",
   ref:"Henneman (princípio do tamanho); Lexell — perda seletiva de fibras II no envelhecimento; McArdle, <i>Essentials of Exercise Physiology</i>.",
   h:"TEME-Revisao-FisiologiaVO2.clareza.html"},
 "bioenergetica":{t:"Sistemas energéticos",
   dx:"Três sistemas simultâneos, predomínio conforme duração/intensidade: <b>ATP-CP</b> (fosfagênio, ~0–10 s, 1 ATP), <b>glicolítico</b> (anaeróbio láctico, ~10 s–2 min, 2–3 ATP) e <b>oxidativo</b> (aeróbio, &gt;2–3 min, 36–129 ATP).",
   cond:"Quociente respiratório (R): <b>0,70 = gordura</b>, <b>1,00 = carboidrato</b>. Lactato não é 'lixo' — é lançadeira/substrato (Cori, oxidação em outras fibras).",
   epi:"Base da prescrição por zonas e da interpretação da ergoespirometria.",
   ref:"Estoque de fosfagênio ~5 mmol ATP + 15 mmol PCr/kg músculo (McArdle, cap. 6); lançadeira de lactato — Brooks.",
   h:"TEME-Revisao-FisiologiaVO2.clareza.html"},
 "termorregulacao":{t:"Termorregulação no exercício",
   dx:"Calor perdido por <b>radiação, condução, convecção e evaporação</b>. No calor/umidade, a evaporação (suor) domina — e cai quando a umidade sobe. Aclimatação (10–14 dias) ↑ taxa de suor, ↓ concentração de Na⁺ no suor, ↑ volume plasmático.",
   cond:"Prevenção: hidratação, WBGT, roupas, pausas. Reconhecer o espectro: cãibra → exaustão → <b>golpe de calor</b> (T&gt;40 °C + SNC).",
   epi:"Criança tem maior superfície/massa e menor taxa de suor → mais vulnerável ao calor.",
   ref:"WBGT — índice ACSM de estresse térmico; aclimatação em 10–14 dias (McArdle). Ver revisão da Aula 03.",
   h:"TEME-Revisao-Aula03.clareza.html"},
 // ---------- Doping & ergogênicos ----------
 "aut-medicamentos":{t:"Medicamentos WADA — cardíaco & diabético (AUT / substituir / manter)",
   tbl:'<p style="font-size:12.5px;color:#5b6672;margin:0 0 8px">O caso clássico das discursivas: coronariopata pós-IAM + hipertenso + diabético. Decore <b>classe WADA → conduta</b>.</p>'
     +'<div style="overflow-x:auto"><table class="wtbl"><thead><tr><th>Fármaco</th><th>WADA</th><th>Conduta</th><th>Por quê</th></tr></thead><tbody>'
     +'<tr><td colspan="4" class="wsec">❤️ Cardíaco</td></tr>'
     +'<tr><td><b>Betabloqueador</b><br><span class="wd">bisoprolol, atenolol, carvedilol</span></td><td class="wc"><b>P1</b></td><td class="wa">AUT<br><span class="wd">(ou manter)</span></td><td>Reduz mortalidade pós-IAM e na ICFEr; sem classe equivalente. P1 só proíbe <b>em competição</b> e em esportes de precisão (tiro, arco, automobilismo, dardos, golfe, bilhar, subaquáticos).</td></tr>'
     +'<tr><td><b>Diurético tiazídico/de alça</b><br><span class="wd">indapamida, hidroclorotiazida, furosemida</span></td><td class="wc"><b>S5</b></td><td class="ws">Substituir</td><td>Como anti-hipertensivo há alternativa permitida (bloqueador de cálcio, IECA/BRA). Também é <b>mascarante</b>.</td></tr>'
     +'<tr><td><b>Espironolactona</b></td><td class="wc"><b>S5</b></td><td class="wa">AUT</td><td>Na ICFEr (antagonista de aldosterona) reduz mortalidade — sem substituto permitido.</td></tr>'
     +'<tr><td><b>Trimetazidina</b></td><td class="wc"><b>S4</b></td><td class="wa">AUT</td><td>Anti-isquêmico (modulador metabólico) quando há isquemia residual sem revascularização possível.</td></tr>'
     +'<tr><td class="wok"><b>Permitidos</b>: AAS, estatina, ezetimiba, clopidogrel/prasugrel, IECA/BRA (valsartana, telmisartana, olmesartana), bloq. de cálcio (anlodipino), nitrato</td><td class="wc">—</td><td class="wm">Manter</td><td>Não constam da Lista.</td></tr>'
     +'<tr><td colspan="4" class="wsec">🩸 Diabético</td></tr>'
     +'<tr><td><b>Insulina</b> (todas)</td><td class="wc"><b>S4</b></td><td class="wa">AUT</td><td><b>DM tipo I</b>: insulino-dependente, sem alternativa → AUT concedida. <b>DM tipo II</b>: há alternativas permitidas → AUT dificilmente aprovada.</td></tr>'
     +'<tr><td class="wok"><b>Permitidos</b>: metformina, iDPP-4 (sitagliptina), iSGLT2 (empagliflozina, dapagliflozina), glitazona (pioglitazona), sulfonilureia, análogo de GLP-1</td><td class="wc">—</td><td class="wm">Manter</td><td>Não constam da Lista.</td></tr>'
     +'</tbody></table></div>'
     +'<div style="margin-top:9px;padding:9px 11px;background:#fff7e8;border:1px solid #e6c884;border-radius:8px;font-size:12px;line-height:1.5">'
     +'<b>Regras rápidas p/ prova:</b> Lista atualizada <b>anualmente</b> (1º/jan). <b>β2-agonistas (S3):</b> proibidos, exceto <b>inalados</b> salbutamol, formoterol, salmeterol e vilanterol (nas doses). <b>Glicocorticoide (S9):</b> proibido <b>só em competição</b> por via oral, retal ou injetável (IM/IV). <b>4 critérios da AUT:</b> piora clínica sem a substância · sem vantagem além do retorno ao normal · sem alternativa permitida · não decorrente de doping prévio. Solicitar à <b>CAUT/ABCD</b>.</div>',
   ref:"Lista de Substâncias e Métodos Proibidos da WADA (atual) + Padrão Internacional para AUT (ISTUE). Confirma com os gabaritos oficiais das provas TEME.",
   h:"TEME-Revisao-Doping.clareza.html"},
 "lista-wada":{t:"Lista proibida da WADA",
   dx:"Classes: <b>S0</b> não aprovadas · <b>S1</b> anabolizantes · <b>S2</b> hormônios/EPO · <b>S3</b> β2-agonistas · <b>S4</b> moduladores hormonais/metabólicos · <b>S5</b> diuréticos/mascarantes · <b>S6–S9</b> estimulantes/narcóticos/canabinoides/glicocorticoides · <b>M1–M3</b> métodos (sangue, físico-químico, genético) · <b>P1</b> betabloqueadores.",
   cond:"<b>Sempre proibidas</b> (S0–S5, M1–M3) × <b>só em competição</b> (S6–S9). Betabloqueador (P1) só em esportes de precisão (tiro, arco).",
   epi:"Infusão IV &gt;100 mL/12h = M2.2 (exceto hospitalar). Ver material de Doping.",
   h:"TEME-Revisao-Doping.clareza.html"},
 "tue":{t:"Autorização de Uso Terapêutico (TUE)",
   dx:"Permite usar substância proibida com 4 critérios: (1) prejuízo agudo à saúde sem ela; (2) sem <b>vantagem</b> de desempenho além do retorno ao normal; (3) sem alternativa terapêutica permitida; (4) necessidade não decorrente de doping prévio.",
   cond:"Ex.: atirador com AVNRT que precisa de betabloqueador — o betabloqueador <b>melhora a mira</b> (vantagem) e há alternativa (ablação) → <b>TUE negada</b> para competir com ele no tiro.",
   epi:"Ponto clássico: a exceção da TUE exige ausência de vantagem competitiva.",
   h:"TEME-Revisao-Doping.clareza.html"},
 "substancias-abuso":{t:"Substâncias de abuso",
   dx:"Definidas pela WADA (uso social, fora do esporte): <b>cocaína, THC (maconha), MDMA (ecstasy) e heroína</b>.",
   cond:"Se o atleta prova que o uso foi <b>fora de competição e não relacionado ao desempenho</b>, a sanção cai para <b>3 meses</b> (1 mês se fizer programa de tratamento).",
   epi:"Diferencia-se do doping 'de performance' — sanção reduzida.",
   h:"TEME-Revisao-Doping.clareza.html"},
 "ergo-suplementos":{t:"Ergogênicos com evidência",
   dx:"Os 4 com evidência forte (IOC): <b>cafeína</b> (3–6 mg/kg), <b>creatina</b> (força/potência, 3–5 g/dia), <b>β-alanina</b> (tampão, esforços 1–4 min), <b>bicarbonato</b> e <b>nitrato/beterraba</b> (endurance).",
   cond:"Cafeína e creatina são os mais consistentes; β-alanina causa parestesia; bicarbonato, desconforto GI.",
   epi:"A maioria dos demais suplementos não tem suporte — risco de contaminação/doping inadvertido.",
   h:"TEME-Revisao-Ergogenicos.clareza.html"},
 // ---------- Nutrição & RED-S ----------
 "reds":{t:"RED-S / baixa disponibilidade energética",
   dx:"<b>Disponibilidade energética = (ingestão − gasto do exercício) / massa magra</b>. <b>&lt;30 kcal/kg MLG/dia</b> = baixa disponibilidade → disfunção endócrina (eixo, tireoide), óssea, imune, cardiovascular e de desempenho (RED-S).",
   cond:"Tratamento: aumentar ingestão / reduzir gasto para restaurar o balanço; equipe multidisciplinar. A tríade (baixa energia → disfunção menstrual → baixa DMO) é a face feminina do RED-S.",
   epi:"Atinge ambos os sexos; comum em esportes de estética/peso/endurance.",
   h:"TEME-Revisao-Ergogenicos.clareza.html"},
 "cho-proteina":{t:"Carboidrato e proteína",
   dx:"Glicogênio (~300–500 g) limita o endurance. CHO: <b>3–5 a 8–12 g/kg/dia</b> conforme carga; <b>30–60 g/h</b> no exercício prolongado (até 90 g/h com mix glicose+frutose). Proteína: <b>1,2–2,0 g/kg/dia</b>, ~20 g pós-treino.",
   cond:"Supercompensação de glicogênio pré-prova; janela de reposição pós-esforço (CHO + proteína).",
   epi:"Whey: caseína &lt; isolado &lt; hidrolisado (velocidade de absorção).",
   h:"TEME-Revisao-Ergogenicos.clareza.html"},
 "hidratacao-eah":{t:"Hidratação e hiponatremia (EAH)",
   dx:"<b>Hiponatremia associada ao exercício (EAH)</b>: Na⁺ &lt;135 — quase sempre por <b>excesso de água</b> (hiper-hidratação), não por perda de sal. Clínica de intoxicação hídrica: cefaleia, náusea, confusão, convulsão, edema cerebral.",
   cond:"Prevenção: beber <b>conforme a sede</b>, não em excesso. Grave/sintomática = <b>salina hipertônica 3%</b>, NUNCA fluido hipotônico.",
   epi:"Mais em maratonas/ultras e em quem bebe demais 'por precaução'.",
   h:"TEME-Revisao-Aula08.clareza.html"},
 // ---------- Populações especiais & clínica ----------
 "idoso":{t:"Idoso e sarcopenia",
   dx:"Perda de massa/força com a idade, com <b>perda seletiva de fibras tipo II</b> (rápidas) → queda de potência antes da força, risco de queda. VO₂máx cai ~10%/década (atenuável com treino).",
   cond:"<b>Treino de força/potência</b> é a intervenção central + aeróbio + equilíbrio; proteína ~1,2–1,6 g/kg.",
   epi:"Base das questões de envelhecimento (provas 2022/2023).",
   h:"TEME-Revisao-Aula03.clareza.html"},
 "gestante-mulher":{t:"Gestante e diferenças por sexo",
   dx:"Gestação de <b>baixo risco</b>: exercício <b>liberado e recomendado</b> (moderado, evitar decúbito dorsal prolongado, hipertermia e trauma). Diferença de VO₂máx entre sexos é <b>quantitativa</b> (massa magra, Hb, VS).",
   cond:"Contraindicações obstétricas específicas (sangramento, pré-eclâmpsia, colo incompetente) suspendem o exercício.",
   epi:"Benefícios: menos diabetes gestacional, ganho de peso adequado, bem-estar.",
   h:"TEME-Revisao-Aula03.clareza.html"},
 "paralimpico":{t:"Atleta paralímpico / lesão medular",
   dx:"Lesão &gt;T6 → risco de <b>disreflexia autonômica</b> (HAS paroxística + bradicardia + cefaleia, por estímulo abaixo da lesão) e de <b>termorregulação prejudicada</b> (perde controle vasomotor/sudomotor abaixo da lesão).",
   cond:"Disreflexia: sentar, afrouxar roupas, procurar o gatilho (bexiga/intestino). <b>Boosting</b> (induzir disreflexia para melhorar desempenho) é <b>proibido</b>.",
   epi:"Termorregulação exige atenção redobrada ao calor nesses atletas.",
   h:"TEME-Revisao-Semiologia.clareza.html"},
 // ---------- Ortopedia esportiva ----------
 "tornozelo":{t:"Entorse de tornozelo",
   tbl:'<table class="wtbl"><thead><tr><th>Ligamento do tornozelo</th><th>O que saber</th></tr></thead><tbody>'
     +'<tr><td class="drug"><b>Talofibular anterior (LTFA)</b></td><td>⭐ <b>o mais lesado</b> (inversão) · teste: <b>gaveta anterior</b></td></tr>'
     +'<tr><td>Calcaneofibular (LCF)</td><td>2º mais acometido · teste: inversão/tilt talar</td></tr>'
     +'<tr><td>Talofibular posterior (LTFP)</td><td>raramente lesado</td></tr>'
     +'<tr><td>Deltoide (medial)</td><td>forte · mecanismo de <b>eversão</b></td></tr>'
     +'<tr><td>Tibiofibular ântero-inf. (sindesmose)</td><td>"entorse alta" · squeeze / rotação externa</td></tr>'
     +'</tbody></table>',
   dx:"Mecanismo em <b>inversão</b> → <b>ligamento talofibular anterior (LTFA)</b>, o mais lesado. Dor/edema abaixo e à frente do maléolo lateral. <b>Sindesmose</b> (entorse 'alta') = dor acima da articulação, teste de squeeze/rotação externa positivos.",
   cond:"<b>Regras de Ottawa</b> decidem a radiografia. Tratamento funcional (PRICE + reabilitação proprioceptiva); sindesmose demora mais e às vezes opera.",
   epi:"Entorse é a lesão mais comum do esporte.",
   h:"TEME-Revisao-OrtopediaEssencial.clareza.html"},
 "joelho":{t:"Joelho — LCA e menisco",
   tbl:'<table class="wtbl"><thead><tr><th>Ligamento do joelho</th><th>O que saber</th></tr></thead><tbody>'
     +'<tr><td class="drug"><b>Cruzado anterior (LCA)</b></td><td>⭐ giro sem contato · teste + sensível: <b>Lachman</b> (+ pivot-shift)</td></tr>'
     +'<tr><td>Cruzado posterior (LCP)</td><td>trauma direto na tíbia ("dashboard") · <b>gaveta posterior</b></td></tr>'
     +'<tr><td>Colateral medial (LCM/tibial)</td><td>estresse em <b>valgo a 30°</b></td></tr>'
     +'<tr><td>Colateral lateral (LCL/fibular)</td><td>estresse em <b>varo a 30°</b> · canto posterolateral</td></tr>'
     +'<tr><td>Patelofemoral medial (LPFM)</td><td>rompe na <b>luxação patelar</b> · teste de apreensão</td></tr>'
     +'</tbody></table>',
   dx:"<b>Lachman</b> (mais sensível) e gaveta anterior = <b>LCA</b>; <b>McMurray</b>/dor na interlinha = menisco; estresse em valgo/varo = colaterais. LCA: trauma sem contato, rotação, estalo, derrame precoce (hemartrose).",
   cond:"LCA: reconstrução nos ativos com instabilidade; menisco: reparar quando possível (zona vascular).",
   epi:"LCA sem contato é comum e mais frequente em mulheres.",
   h:"TEME-Revisao-OrtopediaEssencial.clareza.html"},
 "ombro":{t:"Ombro — manguito e impacto",
   tbl:'<table class="wtbl"><thead><tr><th>Ligamento do ombro</th><th>O que saber</th></tr></thead><tbody>'
     +'<tr><td class="drug"><b>Glenoumeral inferior (LGUI)</b></td><td>⭐ principal estabilizador <b>anterior</b> (abdução+RE) · lesão de <b>Bankart</b> · teste de apreensão</td></tr>'
     +'<tr><td>Glenoumerais médio e superior</td><td>estabilizadores em graus menores de abdução</td></tr>'
     +'<tr><td>Coracoumeral</td><td>intervalo dos rotadores</td></tr>'
     +'<tr><td>Coracoclaviculares (conoide + trapezoide)</td><td>estabilidade <b>vertical</b> da AC · <b>luxação AC</b> (Rockwood)</td></tr>'
     +'<tr><td>Acromioclaviculares / coracoacromial</td><td>estab. horizontal da AC / arco do impacto</td></tr>'
     +'</tbody></table>',
   dx:"<b>Neer e Hawkins</b> = impacto subacromial; <b>Jobe</b> (lata vazia) = supraespinhal; <b>Gerber</b> (lift-off) = subescapular. Instabilidade anterior: apreensão + recolocação.",
   cond:"Impacto/tendinopatia: reabilitação do manguito e escápula; ruptura completa em jovem ativo → cirurgia.",
   epi:"Dor de ombro em esportes overhead (natação, vôlei, arremesso).",
   h:"TEME-Revisao-OrtopediaEssencial.clareza.html"},
 "fratura-estresse":{t:"Fratura por estresse",
   dx:"Dor progressiva relacionada à carga, sem trauma agudo. Sítios de <b>alto risco</b> (má consolidação): <b>colo do fêmur (tensão), base do 5º metatarso, escafoide, sesamoides, maléolo medial, patela</b>.",
   cond:"Alto risco → descarga/imobilização ou cirurgia. Investigar <b>RED-S/tríade</b> nas recorrentes. RM é o exame mais sensível precoce.",
   epi:"Corrida e sobrecarga de treino; relacionada a baixa disponibilidade energética.",
   h:"TEME-Revisao-OrtopediaEssencial.clareza.html"},
 "quadril":{t:"Quadril — impacto femoroacetabular e ligamentos",
   tbl:'<table class="wtbl"><thead><tr><th>Ligamento do quadril</th><th>O que saber</th></tr></thead><tbody>'
     +'<tr><td class="drug"><b>Iliofemoral (Y de Bigelow)</b></td><td>⭐ <b>o mais forte do corpo</b> · limita a extensão</td></tr>'
     +'<tr><td>Pubofemoral</td><td>limita abdução/extensão</td></tr>'
     +'<tr><td>Isquiofemoral</td><td>posterior · limita rotação interna</td></tr>'
     +'<tr><td>Redondo (da cabeça femoral / teres)</td><td>carrega a artéria do ligamento redondo</td></tr>'
     +'<tr><td class="wok">Labrum acetabular</td><td>não é ligamento, mas é o foco do <b>impacto (FADIR)</b></td></tr>'
     +'</tbody></table>',
   dx:"<b>Impacto femoroacetabular (IFA)</b>: dor inguinal, ↓rotação interna, teste <b>FADIR/FADDIR</b> positivo. Subtipos: <b>Cam</b> (deformidade femoral, ↑ângulo alfa), <b>Pincer</b> (sobrecobertura acetabular), <b>Misto</b>.",
   cond:"Fisioterapia inicial; artroscopia (osteoplastia + reparo labral) nos refratários. O aumento do ângulo alfa associa-se ao subtipo <b>Cam</b>.",
   epi:"Comum em atletas de flexão repetida de quadril (futebol, hóquei).",
   h:"TEME-Revisao-OrtopediaEssencial.clareza.html"},
 // ---------- Emergências & trauma ----------
 "emerg-xabcde":{t:"Avaliação primária — XABCDE",
   dx:"Ordem: <b>X</b> hemorragia exsanguinante (antes do A) → <b>A</b> via aérea + cervical → <b>B</b> ventilação → <b>C</b> circulação → <b>D</b> neuro → <b>E</b> exposição. No C, a pele diz o choque: <b>úmida = hipovolêmico, seca = neurogênico</b>.",
   cond:"Trata cada letra antes de seguir; hemorragia catastrófica → pressão direta/torniquete imediato.",
   epi:"Espinha dorsal de toda estação de trauma na prova prática.",
   h:"PHSLS-Roteiros.html"},
 "emerg-pcr":{t:"Parada no esporte (PCR)",
   dx:"Colapso súbito sem contato = <b>parada cardíaca súbita</b> (protocolo FIFA), não convulsão; gasping é indicação de RCP. Confirmar em ≤10 s (não responde, não respira normal, sem pulso).",
   cond:"RCP <b>100–120/min, 5–6 cm, 30:2</b>, pausa &lt;10 s; <b>DEA precoce</b>. Chocável (FV/TV sem pulso) → choque; não chocável (assistolia/AESP) → RCP + adrenalina 1 mg a cada 3–5 min.",
   epi:"Sobrevida cai ~10%/min sem desfibrilação. Commotio cordis: DEA precoce salva.",
   h:"PHSLS-Roteiros.html"},
 "emerg-heat":{t:"Golpe de calor por exercício",
   dx:"<b>T retal &gt;40 °C + disfunção do SNC</b> (confusão, agitação, convulsão, coma). Temperatura sempre <b>retal</b> — axilar/timpânica subestimam. Não usar antitérmico (não é febre hipotalâmica).",
   cond:"<b>Stay and cool</b>: <b>imersão em água gelada</b> ANTES de transportar. Alvo &lt;38,9 °C em ≤30 min; <b>freio a 38,6 °C</b>. Reduz mortalidade de ~50% para &lt;5%.",
   epi:"Vigiar rabdomiólise, lesão renal/hepática e coagulopatia.",
   h:"PHSLS-Roteiros.html"},
 "emerg-afogamento":{t:"Afogamento",
   dx:"Insulto <b>hipóxico</b> → a sequência é <b>A-B-C</b> (ventilar primeiro, ao contrário da PCR cardíaca). Dar 2–10 ventilações de resgate iniciais. Não comprimir o abdome (86% vomitam → risco de aspiração).",
   cond:"DEA com <b>tórax seco</b>; RCP mantida até reaquecer (T&gt;34 °C) no afogamento com hipotermia. Classificação de Szpilman (6 graus) guia a conduta.",
   epi:"Toda vítima resgatada deve ser avaliada (edema pulmonar tardio).",
   h:"PHSLS-Roteiros.html"},
 "emerg-concussao":{t:"Concussão — reconhecer e remover",
   dx:"XABCDE e coluna cervical <b>antes</b> do SCAT. Red flags (rebaixamento, pupila anisocórica, vômitos repetidos, cefaleia progressiva, déficit, convulsão, dor cervical) → hospital/TC.",
   cond:"<b>Na dúvida, remove — zero retorno no mesmo dia.</b> Retorno gradual em 6 degraus, ≥24 h cada, assintomático.",
   epi:"2ª concussão precoce → síndrome do segundo impacto (rara, catastrófica).",
   h:"PHSLS-Roteiros.html"}
};
function subOf(theme,q){
  var s=((q.area||"")+" "+(q.stem||"")+" "+(q.opts?Object.keys(q.opts).map(function(k){return q.opts[k];}).join(" "):"")).toLowerCase();
  if(theme==="Cardiologia · morte súbita & ECG"){
    if(/miocardite/.test(s)) return "miocardite";
    if(/davd|arvc|arritmog|displasia|épsilon|epsilon/.test(s)) return "davd";
    if(/brugada/.test(s)) return "brugada";
    if(/qt longo|qtc|torsades|canalopat/.test(s)) return "qt";
    if(/commotio/.test(s)) return "commotio";
    if(/anomalia.{0,12}coron|coron.{0,12}an[ôo]mal|origem an[ôo]mal|seio de valsalva/.test(s)) return "coronaria";
    if(/hipertr[óo]fic|\bcmh\b|\bhcm\b|septo|espessura parietal|espessura do septo/.test(s)) return "cmh";
    if(/s[íi]ncope/.test(s)) return "sincope";
    if(/cora[çc][ãa]o de atleta|ecg do atleta|repolariza[çc][ãa]o precoce|seattle|remodelamento|adapta[çc].{0,10}atleta/.test(s)) return "atleta-ecg";
    if(/taquicardia ventricular|fibrila[çc][ãa]o ventricular|arritmia ventricular|reentrada/.test(s)) return "tv";
    return null;
  }
  if(theme==="Reabilitação & cardiopatia"){
    if(/weber|vo2 pico|vo₂ pico|transplante/.test(s)) return "weber";
    if(/fase i|fase 1|fase ii|fase 2|supervisionad|programa de reabilita/.test(s)) return "reab-fases";
    if(/p[óo]s-iam|infarto|revasculariza|angioplastia|karvonen|regress[ãa]o de placa/.test(s)) return "dac-reab";
    return null;
  }
  if(theme==="Ergoespirometria & limiares"){
    if(/lv2|segundo limiar|compensa[çc][ãa]o respirat|petco2|pet co2/.test(s)) return "lv2";
    if(/lv1|primeiro limiar|limiar aer[óo]bio|v-slope|vslope|nadir/.test(s)) return "lv1";
    if(/pulso de o2|pulso de oxig|pulso de o₂/.test(s)) return "pulso-o2";
    if(/vco2|vco₂|slope|prognóstic|insufici[êe]ncia/.test(s)) return "prognostico-ic";
    if(/vo2 m[áa]x|vo₂ m[áa]x|consumo m[áa]ximo|fick|débito|d[ée]bito|dif.{0,4}a-v/.test(s)) return "vo2max";
    return null;
  }
  if(theme==="Ergometria & teste de esforço"){
    if(/duke/.test(s)) return "duke";
    if(/interrup|crit[ée]rio.{0,15}parada|indica[çc].{0,10}parar|contraindica[çc].{0,10}teste/.test(s)) return "criterios-interrupcao";
    if(/press[óo]rica|\bpas\b|hipotens|resposta pressor|queda.{0,10}press/.test(s)) return "resposta-pas";
    if(/\bmet\b|\bmets\b|capacidade funcional|equivalente metab/.test(s)) return "mets";
    if(/infra.{0,6}st|isquemi|depress[ãa]o.{0,6}st|ponto j|supra.{0,6}st/.test(s)) return "isquemia-st";
    return null;
  }
  if(theme==="Fisiologia do exercício"){
    if(/aptid[ãa]o cardiorrespirat|capacidade funcional|marcador de risco|\bmets?\b|mortalidade|preditor|progn[óo]stic/.test(s)) return "aptidao-cardio";
    if(/fibra|tipo i|tipo ii|lenta|r[áa]pida|sarcopen/.test(s)) return "fibras";
    if(/termorregula|calor|suor|evapora|aclimata|hipertermia|frio/.test(s)) return "termorregulacao";
    if(/atp|fosfag|glicol[íi]|aer[óo]bi|anaer[óo]bi|sistema energ|substrato|quociente|lactato|creatina fosf/.test(s)) return "bioenergetica";
    return null;
  }
  if(theme==="Doping & ergogênicos"){
    if(/bisoprolol|indapamida|trimetazidina|espironolactona|insulina|prescri[çc]|substitu[íi]|anti-isqu|glargina|glulisina/.test(s)) return "aut-medicamentos";
    if(/tue|autoriza[çc][ãa]o.{0,10}terap|uso terap[êe]utico/.test(s)) return "tue";
    if(/subst[âa]ncia.{0,10}abuso|coca[íi]na|maconha|thc|mdma|ecstasy|hero[íi]na|3 meses/.test(s)) return "substancias-abuso";
    if(/cafe[íi]na|creatina|beta-alanina|β-alanina|bicarbonato|nitrato|beterraba|suplement/.test(s)) return "ergo-suplementos";
    if(/wada|lista|proibid|anaboliz|epo|diur[ée]tico|s[0-9]|m[123]|betabloq/.test(s)) return "lista-wada";
    return null;
  }
  if(theme==="Nutrição & RED-S"){
    if(/red-s|red s|tr[íi]ade|disponibilidade energ|30 kcal|amenorr/.test(s)) return "reds";
    if(/hidrata|hiponatremia|s[óo]dio|na\+|desidrata|[áa]gua/.test(s)) return "hidratacao-eah";
    if(/carboidrat|glicog[êe]nio|prote[íi]na|whey|cho|g\/kg/.test(s)) return "cho-proteina";
    return null;
  }
  if(theme==="Populações especiais & clínica"){
    if(/idoso|envelhec|sarcopen|geront/.test(s)) return "idoso";
    if(/gestant|gr[áa]vid|gesta[çc][ãa]o|mulher|sexo|menstrua/.test(s)) return "gestante-mulher";
    if(/paral[íi]mpic|medular|les[ãa]o.{0,8}medula|disreflexia|boosting|cadeirante|tetra|paraple/.test(s)) return "paralimpico";
    return null;
  }
  if(theme==="Ortopedia esportiva"){
    if(/tornozelo|entorse|ltfa|sindesmose|invers[ãa]o|ottawa/.test(s)) return "tornozelo";
    if(/joelho|lca|lcp|menisco|lachman|mcmurray|gaveta|colateral/.test(s)) return "joelho";
    if(/quadril|femoroacetabular|\bifa\b|\bcam\b|pincer|labr|inguinal|[âa]ngulo alfa|fadir|faddir|iliofemoral/.test(s)) return "quadril";
    if(/ombro|manguito|supraespinh|impacto|neer|hawkins|jobe|subescapular|slap|luxa[çc][ãa]o.{0,12}gleno/.test(s)) return "ombro";
    if(/fratura.{0,8}estresse|estresse|colo do f[êe]mur|metatarso|escafoide|sesamoi/.test(s)) return "fratura-estresse";
    return null;
  }
  if(theme==="Emergências & trauma"){
    if(/concuss[ãa]o|scat|maddocks|traumatismo cranio|segundo impacto/.test(s)) return "emerg-concussao";
    if(/afoga|submers|szpilman/.test(s)) return "emerg-afogamento";
    if(/calor|heat|interma[çc][ãa]o|golpe de calor|retal.{0,6}40/.test(s)) return "emerg-heat";
    if(/parada|pcr|rcp|reanima|dea|desfibr|fibrila[çc][ãa]o ventric|commotio/.test(s)) return "emerg-pcr";
    if(/xabcde|abcde|hemorragia|torniquete|via a[ée]rea|cervical|choque|trauma/.test(s)) return "emerg-xabcde";
    return null;
  }
  return null;
}
function figHTML(src,cap){ return '<figure class="ecg-fig"><img src="'+src+'" loading="lazy" alt="'+esc(cap||"")+'"><figcaption>'+esc(cap||"")+'</figcaption></figure>'; }
function richBody(R){
  // reúne todas as figuras: img/cap, img2/cap2 e o array figs:[{src,cap}]
  var figs=[];
  if(R.img) figs.push({src:R.img,cap:R.cap});
  if(R.img2) figs.push({src:R.img2,cap:R.cap2});
  if(R.figs) for(var i=0;i<R.figs.length;i++) figs.push(R.figs[i]);
  var h='<div class="side-card"><div class="k">Conteúdo dirigido</div><div class="side-head">'+esc(R.t)+'</div>';
  if(figs.length) h+=figHTML(figs[0].src,figs[0].cap);      // 1ª figura no topo
  if(R.tbl) h+=R.tbl;                                        // quadro/tabela livre (sem rótulo)
  if(R.dx) h+='<h5>Diagnóstico</h5><p>'+R.dx+'</p>';
  if(R.cond) h+='<h5>Conduta</h5><p>'+R.cond+'</p>';
  if(R.epi) h+='<h5>Epidemiologia</h5><p>'+R.epi+'</p>';
  for(var j=1;j<figs.length;j++) h+=figHTML(figs[j].src,figs[j].cap);  // demais figuras embaixo
  if(R.ref) h+='<div class="ref-line">&#128218; <b>Fonte:</b> '+R.ref+'</div>';
  h+='</div>';
  return h;
}
var STUDY=null; // {theme, list:[{p,qi}], idx, picked, corrected, results}
/* cronômetro por questão: 4:00 regressivo, verde>=2min, azul 1-2min, vermelho <1min, reinicia ao zerar */
var studyT={sec:240, iv:null};
function fmtT(s){ var m=Math.floor(s/60), r=s%60; return m+':'+(r<10?'0':'')+r; }
function paintTimer(){ var el=document.getElementById('q-timer'); if(!el)return;
  var c = studyT.sec>=120 ? '#4e8a6b' : (studyT.sec>=60 ? '#3b5bdb' : '#c25646');
  el.textContent='⏱ '+fmtT(studyT.sec); el.style.color=c; el.style.borderColor=c; }
function startTimer(){ if(studyT.iv)clearInterval(studyT.iv); studyT.sec=240;
  studyT.iv=setInterval(function(){ studyT.sec--; if(studyT.sec<0)studyT.sec=240; paintTimer(); },1000); paintTimer(); }
function stopTimer(){ if(studyT.iv){ clearInterval(studyT.iv); studyT.iv=null; } }
function studyPool(){
  var pool={}; var provas=Object.keys(PROVAS);
  for(var i=0;i<provas.length;i++){ var p=provas[i]; var arr=PROVAS[p];
    for(var j=0;j<arr.length;j++){ var t=themeOf(arr[j].area); (pool[t]=pool[t]||[]).push({p:p,qi:j}); } }
  return pool;
}
function renderStudyThemes(){ stopTimer();
  var pool=studyPool();
  var order=["Fisiologia do exercício","Ergoespirometria & limiares","Ergometria & teste de esforço","Cardiologia · morte súbita & ECG","Reabilitação & cardiopatia","Doping & ergogênicos","Nutrição & RED-S","Populações especiais & clínica","Ortopedia esportiva","Emergências & trauma"];
  var h='<div class="card"><div class="eyebrow">Estudar por questões · one by one</div>';
  // ---- SIMULADO por estatística da prova ----
  var _od=objDoneCount();
  h+='<div style="margin:6px 0 18px;padding:12px 14px;border:1.5px solid #b9cdf0;border-radius:10px;background:#eef1fb">';
  h+='<div class="eyebrow" style="color:#3b5bdb">&#127919; Simulado por estat&iacute;stica da prova</div>';
  h+='<p class="sub" style="font-size:14.5px;margin:5px 0 9px">Sorteia questões <b>objetivas</b> em <b>ordem aleat&oacute;ria</b>, na <b>mesma propor&ccedil;&atilde;o por tema</b> em que caem nas provas de t&iacute;tulo (2022&ndash;2025). Prioriza sempre as que voc&ecirc; <b>ainda n&atilde;o fez</b> &mdash; conforme voc&ecirc; responde, elas saem do sorteio dos pr&oacute;ximos simulados. <b style="color:#3f7d5f">&#10003; '+_od.done+'/'+_od.tot+'</b> objetivas j&aacute; respondidas.</p>';
  h+='<div class="row" style="gap:8px"><button class="opt" style="background:#fff;border-color:#3b5bdb;color:#3b5bdb;font-weight:700" onclick="startSim(100)">100 quest&otilde;es</button>'
    +'<button class="opt" style="background:#fff;border-color:#3b5bdb;color:#3b5bdb;font-weight:700" onclick="startSim(120)">120 quest&otilde;es</button>'
    +'<button class="opt" style="background:#fff;border-color:#3b5bdb;color:#3b5bdb;font-weight:700" onclick="startSim(150)">150 quest&otilde;es</button></div>';
  h+='</div>';
  h+='<p class="sub" style="font-size:16px">Ou escolha um <b>tema</b>. As questões de TODAS as provas entram juntas — você responde, corrige, e vê o gabarito, o comentário e um resumo do conteúdo com link.</p>';
  h+='<div class="row" style="margin-top:6px">';
  for(var k=0;k<order.length;k++){ var t=order[k]; var c=(pool[t]||[]).length; if(!c) continue;
    h+='<button class="opt" onclick="startTheme(\''+t.replace(/'/g,"\\'")+'\')">'+t+' &middot; '+c+'</button>'; }
  h+='</div>';
  // ---- sessão dedicada só de DISCURSIVAS (teórico-prática) ----
  var discP=Object.keys(PROVAS).filter(function(p){return /^Disc/.test(p);}).sort();
  if(discP.length){
    var tot=0; for(var i=0;i<discP.length;i++){ if(discP[i]==="DiscTreino")continue; tot+=PROVAS[discP[i]].length; }
    h+='<div style="margin-top:20px;padding-top:14px;border-top:2px dashed #d8c48a">';
    h+='<div class="eyebrow" style="color:#9a6b12">&#9997; Sessão só de discursivas · prova teórico-prática</div>';
    h+='<p class="sub" style="font-size:14.5px;margin:4px 0 8px">Os anexos originais (gráficos e ECG) não foram cedidos — as figuras foram <b>reconstruídas</b> a partir do enunciado e do gabarito.</p>';
    h+='<div class="row"><button class="opt" style="background:#fff7e8;border-color:#e6c884" onclick="startDisc(\'all\')">Todas as discursivas &middot; '+tot+'</button>';
    for(var i=0;i<discP.length;i++){ var p=discP[i]; if(p==="DiscTreino")continue;
      h+='<button class="opt" onclick="startDisc(\''+p+'\')">'+(PLABEL[p]||p)+' &middot; '+PROVAS[p].length+'</button>'; }
    if(PROVAS["DiscTreino"]) h+='<button class="opt" style="background:#eef4ff;border-color:#b9cdf0" onclick="startDisc(\'DiscTreino\')">'+(PLABEL["DiscTreino"])+' &middot; '+PROVAS["DiscTreino"].length+'</button>';
    h+='</div></div>';
  }
  h+='</div>';
  root.innerHTML=h;
}
function startDisc(which){
  var list=[]; var provas=Object.keys(PROVAS).filter(function(p){return /^Disc/.test(p);}).sort();
  for(var i=0;i<provas.length;i++){ var p=provas[i];
    if(which==="all"){ if(p==="DiscTreino")continue; }         // "todas" = provas reais
    else if(p!==which) continue;
    var arr=PROVAS[p]; for(var j=0;j<arr.length;j++) list.push({p:p,qi:j});
  }
  var label = which==="all" ? "✎ Discursivas · todas as provas" : ("✎ "+(PLABEL[which]||which));
  STUDY={theme:label, list:list, idx:0, picked:null, corrected:false, results:{}, written:{}, disc:true};
  startTimer(); renderStudyOne();
}
function shuffle(a){ for(var i=a.length-1;i>0;i--){ var j=(i*7+3)%(i+1); var t=a[i];a[i]=a[j];a[j]=t; } return a; }
function startTheme(t){
  var pool=studyPool(); var list=(pool[t]||[]).slice();
  STUDY={theme:t, list:list, idx:0, picked:null, corrected:false, results:{}, written:{}};
  startTimer(); renderStudyOne();
}
// ===== Simulado por ESTATÍSTICA da prova (objetivas, ordem aleatória, prioriza não-feitas) =====
function rshuffle(a){ for(var i=a.length-1;i>0;i--){ var j=Math.floor(Math.random()*(i+1)); var t=a[i];a[i]=a[j];a[j]=t; } return a; }
// pesos por tema = distribuição observada nas PROVAS DE TÍTULO objetivas (a estatística real)
function examWeights(){ var w={},tot=0,provas=Object.keys(PROVAS);
  for(var i=0;i<provas.length;i++){ var p=provas[i]; if(!/^\d{4}$/.test(p)) continue;
    var arr=PROVAS[p]; for(var j=0;j<arr.length;j++){ if(arr[j].aberta) continue; var t=themeOf(arr[j].area); w[t]=(w[t]||0)+1; tot++; } }
  return {w:w,tot:tot}; }
// banco de TODAS as objetivas (qualquer grupo não-discursivo), agrupado por tema
function objPoolByTheme(){ var pool={},provas=Object.keys(PROVAS);
  for(var i=0;i<provas.length;i++){ var p=provas[i]; if(/^Disc/.test(p)) continue;
    var arr=PROVAS[p]; for(var j=0;j<arr.length;j++){ if(arr[j].aberta) continue; var t=themeOf(arr[j].area); (pool[t]=pool[t]||[]).push({p:p,qi:j}); } }
  return pool; }
// quantas objetivas já respondidas / total (para mostrar progresso)
function objDoneCount(){ var pool=objPoolByTheme(),done=0,tot=0;
  for(var t in pool){ for(var k=0;k<pool[t].length;k++){ tot++; var r=pool[t][k]; if(temeAns.get(r.p+"#"+r.qi)) done++; } }
  return {done:done,tot:tot}; }
function startSim(n){ n=parseInt(n,10)||100;
  var ew=examWeights(), W=ew.w, TOT=ew.tot, pool=objPoolByTheme();
  var themes=[]; for(var t in W) themes.push(t);
  themes.sort(function(a,b){return W[b]-W[a];});               // maiores primeiro (ajuste de arredondamento)
  var targets={}, sum=0;
  for(var i=0;i<themes.length;i++){ var q=Math.round(n*(W[themes[i]]/TOT)); targets[themes[i]]=q; sum+=q; }
  var d=n-sum, di=0;
  while(d!==0 && themes.length){ var th=themes[di%themes.length];
    if(d>0){ targets[th]++; d--; } else if(targets[th]>0){ targets[th]--; d++; } di++; if(di>5000)break; }
  var list=[];
  for(var i=0;i<themes.length;i++){ var t=themes[i]; var arr=(pool[t]||[]).slice(), undone=[],done=[];
    for(var k=0;k<arr.length;k++){ var qid=arr[k].p+"#"+arr[k].qi; if(temeAns.get(qid)) done.push(arr[k]); else undone.push(arr[k]); }
    rshuffle(undone); rshuffle(done);
    var picked=undone.concat(done).slice(0,targets[t]||0);      // NÃO-feitas primeiro; feitas só p/ completar
    for(var k=0;k<picked.length;k++) list.push(picked[k]);
  }
  rshuffle(list);
  STUDY={theme:"🎯 Simulado · estatística da prova", list:list, idx:0, picked:null, corrected:false, results:{}, written:{}, sim:true, simN:n};
  startTimer(); renderStudyOne();
}
function renderStudyOne(){
  var S=STUDY; if(!S){ renderStudyThemes(); return; }
  if(S.idx>=S.list.length){
    stopTimer();
    if(S.sim){
      var _a=0,_e=0,_r=0; for(var _k in S.results){ _r++; if(S.results[_k])_a++; else _e++; }
      var _pct=_r? Math.round(100*_a/_r):0;
      root.innerHTML='<div class="card"><div class="eyebrow">&#127919; Simulado conclu&iacute;do</div>'
        +'<h1 style="font-size:28px">'+S.list.length+' quest&otilde;es no padr&atilde;o da prova.</h1>'
        +'<p class="sub" style="font-size:17px">Corrigidas: <b>'+_r+'</b> &middot; <b style="color:#5f9e7e">'+_a+' acertos</b> &middot; <b style="color:#cf7a6d">'+_e+' erros</b> &middot; aproveitamento <b>'+_pct+'%</b>.</p>'
        +'<p class="sub" style="font-size:14px;color:var(--mut)">As que voc&ecirc; respondeu saem do sorteio &mdash; o pr&oacute;ximo simulado puxa outras n&atilde;o-feitas.</p>'
        +'<div class="row"><button class="btn" onclick="startSim('+S.simN+')">novo simulado ('+S.simN+') &#8635;</button><button class="btn ghost" onclick="renderStudyThemes()">voltar ao menu</button></div></div>';
      return; }
    root.innerHTML='<div class="card"><div class="eyebrow">Fim do tema</div><h1 style="font-size:28px">Você percorreu as '+S.list.length+' questões de '+esc(S.theme)+'.</h1><div class="row"><button class="btn" onclick="renderStudyThemes()">escolher outro tema</button><button class="btn ghost" onclick="startTheme(\''+S.theme.replace(/\x27/g,"\\x27")+'\')">refazer o tema</button></div></div>';
    return; }
  var ref=S.list[S.idx]; var q=PROVAS[ref.p][ref.qi];
  var _qid=ref.p+"#"+ref.qi;
  var _saved = temeAns.get(_qid);
  if(_saved && !S.corrected){ S.corrected=true; S.picked=_saved.p||null; S.written=S.written||{}; S.written[S.idx]=_saved.w||{}; if(!q.aberta && _saved.p) S.results[S.idx]=(_saved.p===q.gab); }
  var effTheme = (S.disc||S.sim) ? themeOf(q.area) : S.theme;   // discursivas/simulado: tema derivado da área da questão
  var C=THEME_CONTENT[effTheme]||{r:"",h:""};
  var srcLabel = (PLABEL[ref.p]||("Prova "+ref.p));
  var h='<div class="study-grid'+(S.corrected?'':' solo')+'">';
  // ----- coluna esquerda: questão -----
  var _A=0,_E=0; for(var _k in S.results){ if(S.results[_k])_A++; else _E++; }
  var _done=0; for(var _di=0;_di<S.list.length;_di++){ var _rr=S.list[_di]; if(temeAns.get(_rr.p+"#"+_rr.qi))_done++; }
  h+='<div class="study-q"><div class="prog">'+esc(S.theme)
    +' &middot; <span class="qnav"><button class="qarrow" '+(S.idx===0?"disabled":"")+' onclick="studyNav(-1)" aria-label="anterior">&#8249;</button>'
    +'<input class="qjump" type="number" min="1" max="'+S.list.length+'" value="'+(S.idx+1)+'" style="'+(_saved?'border-color:#3f7d5f;color:#3f7d5f;font-weight:700':'')+'" onchange="studyGoto(this.value)" onkeydown="if(event.key===\'Enter\')studyGoto(this.value)">'
    +'<span class="qtot">/'+S.list.length+'</span>'
    +'<button class="qarrow" onclick="studyNav(1)" aria-label="próxima">&#8250;</button></span>'
    +' &middot; <span style="color:var(--mut)">'+esc(srcLabel)+' · Q'+q.n+'</span>'
    +'<span style="float:right;font-family:JetBrains Mono,monospace;font-size:11px;letter-spacing:.02em"><b style="color:#3f7d5f;font-weight:600" title="questões já respondidas neste tema">&#10003;&nbsp;'+_done+'/'+S.list.length+'</b><b style="color:#cf7a6d;font-weight:600;margin-left:9px">E&nbsp;'+_E+'</b><b style="color:#5f9e7e;font-weight:600;margin-left:9px">A&nbsp;'+_A+'</b></span></div>';
  h+='<div class="bar"><i style="width:'+Math.round(100*(S.idx)/S.list.length)+'%"></i></div>';
  var _temSubs = !!(q.subs && q.subs.length);
  var _stemBody = _temSubs ? (q.introHtml||"") : (q.stemHtml||esc(q.stem));
  var _doneTag = (S.corrected && _saved) ? '<span class="donebadge" title="você já respondeu esta questão — fica revelada">&#10003; já respondida</span>' : '';
  var _eyeBtn = S.corrected ? '<button class="eyehide" title="ocultar e refazer do zero (apaga sua resposta salva)" onclick="studyHide()">&#128065; refazer</button>' : '';
  h+='<div class="card" style="margin-top:12px;position:relative"><div id="q-timer" class="qtimer">⏱ '+fmtT(studyT.sec)+'</div><span class="pill">'+esc(q.area)+'</span>'+_doneTag+_eyeBtn+'<div class="qstem">'+_stemBody+'</div>'+qFigs(q,S.corrected);
  if(q.aberta){
    var _W=respostasDe(S,S.idx);
    h+='<div class="ansline neutral" style="background:#eef2fb;border-color:#cdd8f0;font-size:12.5px;display:block"><b>&#9997; Questão dissertativa (aberta).</b> '+(_temSubs?"Responda <b>cada item</b> no seu campo.":"Escreva sua resposta no campo abaixo.")+' Depois clique em <b>revelar resposta</b> para comparar com '+(q.treino?"o espelho de resposta.":S.disc?"o gabarito oficial.":"a discussão do Prof. Franz.")+'</div>';
    if(_temSubs){
      for(var si=0;si<q.subs.length;si++){ var sb=q.subs[si];
        h+='<div class="subq"><div class="subq-h"><span class="sublab">'+sb.l+'</span><span>'+sb.t+'</span></div>';
        if(!S.corrected) h+='<textarea class="qwrite" data-l="'+sb.l+'" placeholder="sua resposta do item '+sb.l+'…">'+esc(_W[sb.l]||"")+'</textarea>';
        h+='</div>';
      }
    } else if(!S.corrected){
      h+='<textarea class="qwrite" data-l="_" placeholder="Escreva aqui a sua resposta — livre, não é corrigida automaticamente.">'+esc(_W["_"]||"")+'</textarea>';
    }
  } else {
    for(var i=0;i<5;i++){ var L=LETTERS[i]; var txt=q.opts[L]||""; if(!txt) continue;
      var cls="ansline neutral"; var extra="cursor:pointer";
      if(S.corrected){ if(L===q.gab){cls="ansline correct";} if(S.picked===L&&L!==q.gab){cls="ansline wrong";} extra=""; }
      else if(S.picked===L){ cls="ansline neutral"; extra="cursor:pointer;border-color:var(--indigo);background:#edf0fc"; }
      var mk=""; if(S.corrected&&L===q.gab)mk=" &#10003;"; if(S.corrected&&S.picked===L&&L!==q.gab)mk=" &#10007;";
      h+='<div class="'+cls+'" style="'+extra+'" '+(S.corrected?"":'onclick="studyPick(\''+L+'\')"')+'><span class="qletter">'+L+'</span><span>'+esc(txt)+'<b style="font-family:JetBrains Mono,monospace;font-size:10px">'+mk+'</b></span></div>'; }
  }
  h+='<div class="row" style="margin-top:14px;justify-content:flex-end">';
  if(!S.corrected) h+='<button class="btn" onclick="studyCorrect()">'+(q.aberta?"revelar resposta &#10003;":"corrigir &#10003;")+'</button>';
  else h+='<button class="btn" onclick="studyNav(1)">próxima &rarr;</button>';
  h+='</div></div>';
  // gabarito + comentário (embaixo, esquerda) — só após corrigir
  if(S.corrected){
    if(q.aberta){
      var _W2=respostasDe(S,S.idx);
      var _gabk=(q.treino?"Espelho de resposta · questão inédita de treino":S.disc?"Gabarito oficial · espelho de resposta da banca":"Resposta esperada · discussão do Prof. Franz");
      function _mineBox(txt){ return '<div class="ab-col ab-mine"><div class="k">&#9997; a sua resposta</div>'
          +(txt?'<div class="mine-txt">'+esc(txt).replace(/\n/g,"<br>")+'</div>':'<div class="mine-empty">(em branco)</div>')+'</div>'; }
      if(q.subs&&q.subs.length){
        h+='<div class="cmp-head">'+_gabk+' &middot; <span style="color:var(--mut);font-weight:400">item a item</span></div>';
        var _semGab=false;
        for(var ci=0;ci<q.subs.length;ci++){ var s2=q.subs[ci];
          if(!s2.r) _semGab=true;
          h+='<div class="sub-cmp"><div class="subq-h"><span class="sublab">'+s2.l+'</span><span>'+s2.t+'</span></div>'
            +'<div class="ab-compare">'+_mineBox(_W2[s2.l]||"")
            +'<div class="ab-col ab-gab"><div class="k">gabarito</div>'+(s2.r||'<div class="mine-empty">(ver gabarito completo abaixo)</div>')+'</div></div></div>';
        }
        if(_semGab&&q.resposta) h+='<div class="com" style="background:#eef4ef;border-color:#cfe0d4;border-left-color:var(--green)"><div class="k" style="color:var(--green)">Gabarito completo</div>'+q.resposta+'</div>';
      } else {
        h+='<div class="ab-compare">'+_mineBox(_W2["_"]||"")
          +'<div class="ab-col ab-gab"><div class="k">'+_gabk+'</div>'+(q.resposta||"")+'</div></div>';
      }
      h+='<p class="ab-note">Comparação livre — nada aqui corrige ou pontua automaticamente a sua escrita.</p>';
    } else {
      var ok=S.picked===q.gab;
      h+='<div class="verdict '+(ok?"ok":"no")+'" style="margin-top:8px">'+(S.picked?(ok?'&#10003; Você acertou — gabarito '+q.gab:'&#10007; Você marcou '+S.picked+' · gabarito '+q.gab):'&mdash; Em branco · gabarito '+q.gab)+'</div>';
    }
    if(q.inferido) h+='<div class="infomark">&#9888; gabarito inferido (do áudio, não cravado)</div>';
    if(q.com){ var comk=(ref.p==="2025")?"Análise TEME · o Prof. Franz não comentou a prova 2025":"Comentário do Prof. Franz";
      h+='<div class="com"><div class="k">'+comk+'</div>'+esc(q.com)+'</div>'; }
  }
  h+='</div>'; // fim coluna esquerda
  // ----- coluna direita: SÓ aparece depois de corrigir; dirigida à questão quando há subtema -----
  if(S.corrected){
    var rid=subOf(effTheme,q); var R=rid?RICH[rid]:null;
    h+='<div class="study-side'+(R?' rich':'')+'">';
    if(R){
      h+=richBody(R);
      var href=R.h||C.h;
      if(href) h+='<a class="side-link" href="'+href+'" target="_blank">&#128218; Abrir o conteúdo original &rarr;</a>';
    } else {
      h+='<div class="side-card"><div class="k">Resumo do conteúdo · '+esc(effTheme)+'</div><p>'+esc(C.r)+'</p>'+(C.ref?'<div class="ref-line">&#128218; <b>Fonte:</b> '+C.ref+'</div>':'')+'</div>';
      if(C.h) h+='<a class="side-link" href="'+C.h+'" target="_blank">&#128218; Abrir o conteúdo original &rarr;</a>';
    }
    h+='</div>';
  }
  h+='</div>';
  root.innerHTML=h; window.scrollTo(0,0); paintTimer();
}
// respostas escritas de uma questão, sempre como objeto {letra:texto}
function respostasDe(S,idx){ var w=(S.written&&S.written[idx])||{};
  if(typeof w==="string") return {"_":w};
  return w; }
function captureWrite(){ if(!STUDY)return;
  var tas=document.querySelectorAll('.qwrite'); if(!tas.length) return;
  var o={}; for(var i=0;i<tas.length;i++){ var v=tas[i].value; if(v&&v.trim()) o[tas[i].getAttribute('data-l')||'_']=v; }
  STUDY.written=STUDY.written||{}; STUDY.written[STUDY.idx]=o; }
function studyPick(L){ if(STUDY&&!STUDY.corrected){ STUDY.picked=L; renderStudyOne(); } }
function studyCorrect(){ if(!STUDY)return; captureWrite(); STUDY.corrected=true;
  var ref=STUDY.list[STUDY.idx]; var q=PROVAS[ref.p][ref.qi];
  if(!q.aberta && STUDY.picked){ STUDY.results[STUDY.idx]=(STUDY.picked===q.gab); }
  temeAns.set(ref.p+"#"+ref.qi, (STUDY.written&&STUDY.written[STUDY.idx])||{}, STUDY.picked||null);
  renderStudyOne(); }
function studyHide(){ if(!STUDY)return; var ref=STUDY.list[STUDY.idx]; var qid=ref.p+"#"+ref.qi;
  temeAns.clear(qid);
  STUDY.corrected=false; STUDY.picked=null;
  if(STUDY.written) delete STUDY.written[STUDY.idx];
  if(STUDY.results) delete STUDY.results[STUDY.idx];
  studyT.sec=240; renderStudyOne(); }
function studyNav(d){ if(!STUDY)return; captureWrite(); STUDY.idx+=d; if(STUDY.idx<0)STUDY.idx=0; STUDY.picked=null; STUDY.corrected=false; studyT.sec=240; renderStudyOne(); }
function studyGoto(n){ if(!STUDY)return; captureWrite(); n=parseInt(n,10); if(isNaN(n))return; n=Math.max(1,Math.min(STUDY.list.length,n)); STUDY.idx=n-1; STUDY.picked=null; STUDY.corrected=false; studyT.sec=240; renderStudyOne(); }

function renderSetup(){
  var h = '<div class="card"><div class="eyebrow">Escolha a prova</div>';
  var provas = Object.keys(PROVAS).sort();
  var grouped = {};
  for(var gi0=0;gi0<provas.length;gi0++){ var g0=pgroup(provas[gi0]); (grouped[g0]=grouped[g0]||[]).push(provas[gi0]); }
  for(var gi=0;gi<GORDER.length;gi++){
    var gname=GORDER[gi]; if(!grouped[gname]) continue;
    h += '<div style="font-family:JetBrains Mono,monospace;font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--mut);margin:2px 0 8px;font-weight:600">'+gname+'</div><div class="row" style="margin-bottom:16px">';
    var garr=grouped[gname];
    for(var gk=0;gk<garr.length;gk++){ var p=garr[gk], on = st.prova===p?" sel":"";
      h += '<button class="opt'+on+'" onclick="setProva(\''+p+'\')">'+(PLABEL[p]||('Prova '+p))+' &middot; '+PROVAS[p].length+' quest&otilde;es</button>';
    }
    h += '</div>';
  }
  h += '<div class="eyebrow">Tamanho do bloco</div><div class="row" style="margin-bottom:20px">';
  var sizes=[[10,"10 em 10"],[50,"50 em 50"],[999,"Prova inteira"]];
  for(var j=0;j<sizes.length;j++){
    var on2 = st.size===sizes[j][0]?" sel":"";
    h += '<button class="opt'+on2+'" onclick="setSize('+sizes[j][0]+')">'+sizes[j][1]+'</button>';
  }
  h += '</div><button class="btn" id="go" '+(st.prova?"":"disabled")+' onclick="startBlock(0)">Come&ccedil;ar &rarr;</button></div>';
  if(st.prova){
    var done = blocksDone(st.prova);
    if(done>0) h += '<p class="foot">Voc&ecirc; j&aacute; respondeu '+done+' quest&otilde;es desta prova nesta sess&atilde;o (ver Estat&iacute;stica).</p>';
  }
  root.innerHTML = h;
}
function setProva(p){ st.prova=p; renderSetup(); }
function setSize(s){ st.size=s; renderSetup(); }
function blocksDone(p){ var h=hist(),c=0; for(var k in h){ if(k.indexOf(p+"#")===0) c++; } return c; }

function startBlock(start){
  var qs = PROVAS[st.prova];
  st.start = start;
  st.order = [];
  for(var i=start;i<Math.min(start+st.size, qs.length);i++) st.order.push(i);
  st.idx = 0; st.ans = {}; st.mode="quiz";
  renderQuiz();
}
function renderQuiz(){
  var qs = PROVAS[st.prova];
  var qi = st.order[st.idx]; var q = qs[qi];
  var total = st.order.length;
  var h = '<div class="prog">Prova '+st.prova+' &middot; quest&atilde;o '+q.n+' &middot; '+(st.idx+1)+' de '+total+' do bloco</div>';
  h += '<div class="bar"><i style="width:'+Math.round(100*(st.idx)/total)+'%"></i></div>';
  h += '<div class="card" style="margin-top:14px"><span class="pill">'+esc(q.area)+'</span>';
  h += '<div class="qstem">'+(q.stemHtml||esc(q.stem))+'</div>'+qFigs(q,false);
  var picked = st.ans[q.n];
  if(q.aberta || !q.opts){
    h += '<div class="ansline neutral" style="background:#eef2fb;border-color:#cdd8f0;display:block;font-size:12.5px"><b>&#9997; Quest&atilde;o dissertativa.</b> Elabore mentalmente sua resposta; a discuss&atilde;o do Prof. Franz aparece na corre&ccedil;&atilde;o.</div>';
  } else for(var i=0;i<5;i++){
    var L=LETTERS[i]; var txt = q.opts[L]||"";
    var on = picked===L?" sel":"";
    h += '<div class="ansline neutral opt-pick'+(picked===L?' sel':'')+'" style="cursor:pointer;'+(picked===L?'border-color:var(--indigo);background:#edf0fc':'')+'" onclick="pick(\''+L+'\')"><span class="qletter">'+L+'</span><span>'+esc(txt)+'</span></div>';
  }
  h += '<div class="row" style="margin-top:16px;justify-content:space-between">';
  h += '<button class="btn ghost" '+(st.idx===0?"disabled":"")+' onclick="qprev()">&larr; anterior</button>';
  if(st.idx < total-1) h += '<button class="btn" onclick="qnext()">pr&oacute;xima &rarr;</button>';
  else h += '<button class="btn" onclick="finishBlock()">corrigir o bloco &#10003;</button>';
  h += '</div></div>';
  root.innerHTML = h;
}
function pick(L){ var q=PROVAS[st.prova][st.order[st.idx]]; st.ans[q.n]=L; renderQuiz(); }
function qnext(){ if(st.idx<st.order.length-1){st.idx++;renderQuiz();} }
function qprev(){ if(st.idx>0){st.idx--;renderQuiz();} }

function finishBlock(){
  // grava histórico
  var h = hist(); var qs=PROVAS[st.prova];
  for(var i=0;i<st.order.length;i++){
    var q=qs[st.order[i]]; var ch=st.ans[q.n]||null;
    h[st.prova+"#"+q.n] = {area:q.area, chosen:ch, gab:q.gab, ok: ch===q.gab};
  }
  saveHist(h);
  st.idx=0; st.mode="review"; renderReview();
}
function renderReview(){
  var qs=PROVAS[st.prova]; var qi=st.order[st.idx]; var q=qs[qi];
  var total=st.order.length; var ch=st.ans[q.n]||null; var ok = ch===q.gab;
  var h = '<div class="prog">Corre&ccedil;&atilde;o &middot; quest&atilde;o '+q.n+' &middot; '+(st.idx+1)+' de '+total+'</div>';
  h += '<div class="bar"><i style="width:'+Math.round(100*(st.idx+1)/total)+'%"></i></div>';
  h += '<div class="card" style="margin-top:14px"><span class="pill">'+esc(q.area)+'</span>';
  h += '<div class="qstem">'+(q.stemHtml||esc(q.stem))+'</div>'+qFigs(q,true);
  if(!q.aberta && q.opts) for(var i=0;i<5;i++){
    var L=LETTERS[i]; var txt=q.opts[L]||"";
    var cls="neutral", mark="";
    if(L===q.gab){ cls="correct"; mark=" &#10003;"; }
    if(ch===L && L!==q.gab){ cls="wrong"; mark=" &#10007; sua resposta"; }
    if(!txt && L!==q.gab && ch!==L) continue;
    h += '<div class="ansline '+cls+'"><span class="qletter">'+L+'</span><span>'+esc(txt)+'<b style="font-family:JetBrains Mono,monospace;font-size:10px">'+mark+'</b></span></div>';
  }
  if(q.aberta){ if(q.resposta) h += '<div class="com" style="background:#eef4ef;border-color:#cfe0d4;border-left-color:var(--green)"><div class="k" style="color:var(--green)">'+(/^Disc/.test(st.prova)?"Gabarito oficial &middot; espelho de resposta da banca":"Resposta esperada &middot; discuss&atilde;o do Prof. Franz")+'</div>'+q.resposta+'</div>'; }
  else if(ch) h += '<div class="verdict '+(ok?'ok':'no')+'">'+(ok?'&#10003; Voc&ecirc; acertou &mdash; gabarito '+q.gab:'&#10007; Voc&ecirc; marcou '+ch+' &middot; gabarito '+q.gab)+'</div>';
  else h += '<div class="verdict no">&mdash; Em branco &middot; gabarito '+q.gab+'</div>';
  if(q.inferido) h += '<div class="infomark">&#9888; gabarito inferido (Franz n&atilde;o explicitou nesta grava&ccedil;&atilde;o)</div>';
  if(q.com){ var qk=(st.prova==="2025")?"An&aacute;lise TEME &middot; o Prof. Franz n&atilde;o comentou a prova 2025":"Coment&aacute;rio do Prof. Franz";
    h += '<div class="com"><div class="k">'+qk+'</div>'+esc(q.com)+'</div>'; }
  else h += '<div class="com" style="background:#f4f2ec;border-color:#e2ddd0;border-left-color:#a7a69f"><div class="k" style="color:#8a7f6b">Sem coment&aacute;rio ainda</div>Esta quest&atilde;o ainda n&atilde;o tem an&aacute;lise.</div>';
  h += '<div class="row" style="margin-top:16px;justify-content:space-between">';
  h += '<button class="btn ghost" '+(st.idx===0?"disabled":"")+' onclick="rprev()">&larr; anterior</button>';
  if(st.idx<total-1) h += '<button class="btn" onclick="rnext()">pr&oacute;xima quest&atilde;o &rarr;</button>';
  else h += '<button class="btn" onclick="endBlock()">terminar bloco &#10003;</button>';
  h += '</div></div>';
  root.innerHTML=h;
}
function rnext(){ if(st.idx<st.order.length-1){st.idx++;renderReview();window.scrollTo(0,0);} }
function rprev(){ if(st.idx>0){st.idx--;renderReview();window.scrollTo(0,0);} }
function endBlock(){
  var qs=PROVAS[st.prova];
  var acertos=0; for(var i=0;i<st.order.length;i++){var q=qs[st.order[i]]; if(st.ans[q.n]===q.gab) acertos++;}
  var nextStart = st.start + st.size;
  var temMais = nextStart < qs.length && st.size<999;
  var h='<div class="card"><div class="eyebrow">Bloco conclu&iacute;do</div>';
  h+='<h1 style="font-size:30px">'+acertos+' / '+st.order.length+'</h1>';
  h+='<p class="sub" style="font-size:16px">acertos neste bloco da prova '+st.prova+'.</p>';
  h+='<div class="row">';
  if(temMais) h+='<button class="btn" onclick="startBlock('+nextStart+')">pr&oacute;ximo bloco &rarr;</button>';
  h+='<button class="btn ghost" onclick="show(\'stats\')">ver estat&iacute;stica</button>';
  h+='<button class="btn ghost" onclick="show(\'setup\')">voltar ao in&iacute;cio</button>';
  h+='</div></div>';
  root.innerHTML=h; window.scrollTo(0,0);
}

function renderStats(){
  // frequência por área nas provas (fixa) + desempenho do usuário (histórico)
  var freq={}, provas=Object.keys(PROVAS).filter(function(p){return /^\d{4}$/.test(p);}).sort(), tot=0;
  for(var pi=0;pi<provas.length;pi++){ var arr=PROVAS[provas[pi]];
    for(var i=0;i<arr.length;i++){ var a=arr[i].area; freq[a]=(freq[a]||{}); freq[a][provas[pi]]=(freq[a][provas[pi]]||0)+1; tot++; } }
  var h=hist(); var perf={};
  for(var k in h){ var a=h[k].area; perf[a]=perf[a]||{n:0,ok:0}; if(h[k].chosen){perf[a].n++; if(h[k].ok)perf[a].ok++;} }
  var areas=Object.keys(freq).sort(function(a,b){ return totFreq(freq[b])-totFreq(freq[a]); });
  function totFreq(o){var s=0;for(var p in o)s+=o[p];return s;}
  var out='<div class="card"><div class="eyebrow">Frequ&ecirc;ncia por tema &middot; provas 2022 + 2023 + 2024 + 2025</div>';
  out+='<p style="font-size:13.5px;color:var(--mut);margin:0 0 4px">Onde priorizar: temas mais frequentes no topo. Se voc&ecirc; j&aacute; respondeu quest&otilde;es, mostra tamb&eacute;m seu aproveitamento.</p>';
  out+='<table><thead><tr><th>Tema</th>';
  for(var p=0;p<provas.length;p++) out+='<th class="num">'+provas[p]+'</th>';
  out+='<th class="num">Total</th><th class="num">%prova</th><th class="num">Seu acerto</th></tr></thead><tbody>';
  for(var i=0;i<areas.length;i++){ var a=areas[i]; var t=totFreq(freq[a]);
    out+='<tr><td>'+esc(a)+'</td>';
    for(var p2=0;p2<provas.length;p2++) out+='<td class="num">'+(freq[a][provas[p2]]||0)+'</td>';
    out+='<td class="num"><b>'+t+'</b></td><td class="num">'+(100*t/tot).toFixed(1)+'%</td>';
    var pf=perf[a];
    if(pf&&pf.n>0){ var pct=Math.round(100*pf.ok/pf.n);
      var col = pct>=70?'var(--green)':(pct>=50?'var(--gold)':'var(--red)');
      out+='<td class="num" style="color:'+col+';font-weight:700">'+pct+'% <span style="color:var(--mut);font-weight:400">('+pf.ok+'/'+pf.n+')</span></td>';
    } else out+='<td class="num" style="color:var(--mut)">&mdash;</td>';
    out+='</tr>';
  }
  out+='</tbody></table>';
  out+='<p class="foot">Total de quest&otilde;es analisadas: '+tot+' ('+provas.length+' provas objetivas). O aproveitamento &eacute; salvo neste navegador conforme voc&ecirc; responde.</p>';
  out+='<div class="row" style="margin-top:12px"><button class="btn ghost" onclick="resetHist()">zerar meu hist&oacute;rico</button></div></div>';
  out+=discStatsHTML();
  root.innerHTML=out;
}
// ---- estatística das DISCURSIVAS (prova teórico-prática 2020-2025) ----
function discStatsHTML(){
  var years=Object.keys(PROVAS).filter(function(p){return /^Disc\d{4}$/.test(p);}).sort();
  if(!years.length) return "";
  var mat={}, ytot={}, tot=0, figc=0;
  for(var yi=0;yi<years.length;yi++){ var y=years[yi]; ytot[y]=PROVAS[y].length; var arr=PROVAS[y];
    for(var i=0;i<arr.length;i++){ var t=themeOf(arr[i].area); mat[t]=mat[t]||{}; mat[t][y]=(mat[t][y]||0)+1; tot++;
      if(arr[i].figs&&arr[i].figs.length) figc++; } }
  function rowTot(o){var s=0;for(var k in o)s+=o[k];return s;}
  var themes=Object.keys(mat).sort(function(a,b){return rowTot(mat[b])-rowTot(mat[a]);});
  var o='<div class="card" style="margin-top:18px;border-color:#e6c884"><div class="eyebrow" style="color:#9a6b12">&#9997; Estat&iacute;stica das discursivas &middot; prova te&oacute;rico-pr&aacute;tica '+years[0].replace("Disc","")+'&ndash;'+years[years.length-1].replace("Disc","")+'</div>';
  o+='<p style="font-size:13.5px;color:var(--mut);margin:0 0 8px">Cada prova te&oacute;rico-pr&aacute;tica tem <b>10 quest&otilde;es dissertativas</b>. Abaixo, quantas caem de cada tema por ano &mdash; o topo &eacute; o que voc&ecirc; <b>mais precisa dominar por escrito</b>.</p>';
  o+='<table><thead><tr><th>Tema</th>';
  for(var yi=0;yi<years.length;yi++) o+='<th class="num">'+years[yi].replace("Disc","")+'</th>';
  o+='<th class="num">Total</th><th class="num">m&eacute;dia/prova</th></tr></thead><tbody>';
  for(var ti=0;ti<themes.length;ti++){ var t=themes[ti]; var rt=rowTot(mat[t]);
    o+='<tr><td>'+esc(t)+'</td>';
    for(var yi=0;yi<years.length;yi++){ var v=mat[t][years[yi]]||0;
      o+='<td class="num"'+(v?' style="font-weight:700;color:var(--ink)"':' style="color:#cfd6dd"')+'>'+(v||'·')+'</td>'; }
    var med=(rt/years.length);
    o+='<td class="num"><b>'+rt+'</b></td><td class="num" style="color:'+(med>=1.3?'var(--red)':med>=0.8?'var(--gold)':'var(--mut)')+';font-weight:700">'+med.toFixed(1)+'</td></tr>';
  }
  o+='</tbody></table>';
  o+='<p class="foot">'+tot+' quest&otilde;es discursivas ('+years.length+' provas). '+figc+' delas tinham anexo (gr&aacute;fico/ECG) &mdash; <b>reconstru&iacute;do</b> aqui a partir do enunciado e do gabarito.</p>';
  // leitura rápida: top 3 temas
  var top=themes.slice(0,3).map(function(t){return esc(t)+' ('+rowTot(mat[t])+')';});
  o+='<div style="margin-top:6px;padding:10px 12px;background:#fff7e8;border:1px solid #e6c884;border-radius:8px;font-size:13.5px">';
  o+='<b>Onde o dissertativo mais bate:</b> '+top.join(' &middot; ')+'. ';
  o+='Ergoespirometria (curvas/limiares), ECG do atleta (5 tra&ccedil;ados), emerg&ecirc;ncias (APH/RCP/afogamento) e doping/AUT s&atilde;o quase <b>certos todo ano</b>.</div>';
  o+='<div class="row" style="margin-top:12px"><button class="btn" onclick="show(\'study\')">&#9997; treinar as discursivas</button></div>';
  return o+'</div>';
}
function resetHist(){ if(confirm("Apagar seu hist&oacute;rico de respostas?")){ saveHist({}); renderStats(); } }

// pré-seleciona a aula mais recente ao abrir
(function(){ var aulas=Object.keys(PROVAS).filter(function(p){return /^Aula\d+$/.test(p);})
  .sort(function(a,b){return (+a.replace("Aula",""))-(+b.replace("Aula",""));});
  if(aulas.length) st.prova=aulas[aulas.length-1]; })();
renderSetup();
</script>
</body></html>
"""

HTML = HTML.replace("__DATA__", json.dumps(DATA, ensure_ascii=False))
HTML = HTML.replace("__FIGS__", json.dumps(_figs_disc.FIGS, ensure_ascii=False))
io.open("TEME-Provas.html","w",encoding="utf-8").write(HTML)
print("TEME-Provas.html gerado:", len(HTML), "bytes")
