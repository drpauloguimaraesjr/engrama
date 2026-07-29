// Gera _roteiros_print.html COMPACTO (cada caso em 1-2 paginas) a partir do array CASES do PHSLS-Roteiros.html
const fs = require('fs');
const src = fs.readFileSync('PHSLS-Roteiros.html', 'utf8');

const m = src.match(/var CASES\s*=\s*(\[[\s\S]*?\n\]);/);
if (!m) { console.error('CASES nao encontrado'); process.exit(1); }
const CASES = eval(m[1]);

function stepHTML(p,i){
  let h='<div class="step"><div class="sn">'+(i+1)+'</div><div class="sb">';
  h+='<div class="fase">'+p.fase+'</div>';
  if(p.diz) h+='<div class="ln diz"><b>Diga:</b> '+p.diz+'</div>';
  if(p.faz) h+='<div class="ln"><b>Faça:</b> '+p.faz+'</div>';
  if(p.nota) h+='<div class="ln nota">▸ '+p.nota+'</div>';
  return h+'</div></div>';
}
let body='';
CASES.forEach(function(c){
  body+='<section class="case">';
  body+='<div class="ch"><span class="cn">'+c.n+'</span><h2>'+c.titulo+'</h2><span class="cd">'+c.desc+'</span></div>';
  if(c.ref){ body+='<div class="refwrap">'+c.html+'</div></section>'; return; }
  body+='<div class="scen">'+c.cenario+'</div>';
  if(c.fig) body+=c.fig;
  body+='<div class="steps">';
  c.passos.forEach(function(p,i){ body+=stepHTML(p,i); });
  body+='</div>';
  if(c.extra) body+='<div class="extra">'+c.extra+'</div>';
  body+='<div class="rc">';
  if(c.redflags){ body+='<div class="rf"><div class="bl">⚠ Red flags</div><ul>'; c.redflags.forEach(r=>body+='<li>'+r+'</li>'); body+='</ul></div>'; }
  if(c.checklist){ body+='<div class="ck"><div class="bl">✓ Checklist</div><ol>'; c.checklist.forEach(x=>body+='<li>'+x+'</li>'); body+='</ol></div>'; }
  body+='</div>';
  if(c.pearl) body+='<div class="pearl"><b>Pérola.</b> '+c.pearl+'</div>';
  body+='</section>';
});

const css = `
*{box-sizing:border-box}
@page{margin:9mm 10mm}
body{font-family:'Inter',system-ui,sans-serif;font-size:10px;line-height:1.3;color:#1f1f1c;background:#fff;margin:0}
.cap{margin:0 0 8px}
.kick{font-family:'JetBrains Mono',monospace;font-size:8px;letter-spacing:.14em;text-transform:uppercase;color:#b8892b}
h1{font-family:'Playfair Display',Georgia,serif;font-size:22px;margin:2px 0 1px;color:#141412}
.sub{font-family:'Playfair Display',Georgia,serif;font-style:italic;font-size:11px;color:#6e6e68;margin:0}
.case{page-break-before:always;break-before:page}
.case:first-of-type{page-break-before:avoid}
.ch{border-bottom:1.5px solid #141412;padding-bottom:3px;margin-bottom:5px;display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.cn{font-family:'JetBrains Mono',monospace;font-size:8px;letter-spacing:.1em;text-transform:uppercase;color:#b8892b;white-space:nowrap}
.ch h2{font-family:'Playfair Display',Georgia,serif;font-size:16px;margin:0;color:#141412}
.cd{font-size:9.5px;color:#57564e}
.scen{background:#f6f2ea;border-left:2px solid #b8892b;padding:4px 8px;margin:5px 0;font-size:9.5px;color:#3a392f;border-radius:0 4px 4px 0}
.steps{margin:4px 0}
.step{display:flex;gap:6px;margin:0 0 2.5px;break-inside:avoid;page-break-inside:avoid}
.sn{flex:none;width:14px;height:14px;border-radius:50%;background:#141412;color:#fff;font-size:8.5px;line-height:14px;text-align:center;font-weight:700;margin-top:1px}
.sb{flex:1}
.fase{font-weight:700;font-size:10px;color:#141412}
.ln{font-size:9.3px;color:#2e2e2b;margin:.5px 0}
.ln b{color:#141412}
.diz{color:#7a5a12}
.nota{color:#6e6e68;font-style:italic}
.rc{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:5px;break-inside:avoid}
.bl{font-family:'JetBrains Mono',monospace;font-size:7.5px;letter-spacing:.1em;text-transform:uppercase;color:#b8892b;margin-bottom:2px}
.rf .bl{color:#c25646}
.rf ul,.ck ol{margin:0;padding-left:13px}
.rf li,.ck li{font-size:9px;margin:1px 0;color:#3a392f}
.rf li{color:#8a3a30}
.pearl{background:#faf3e6;border:1px solid #ecd9b3;border-left:2px solid #b8892b;border-radius:4px;padding:4px 8px;font-size:9.3px;margin-top:5px;break-inside:avoid}
/* figuras compactas */
.fig{margin:4px 0}
.fig2{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.fig-col{border:1px solid #e0ddd3;border-radius:5px;padding:4px 7px;background:#fff}
.fig-col .fh{font-family:'JetBrains Mono',monospace;font-size:7.5px;letter-spacing:.06em;text-transform:uppercase;color:#6e6e68;margin-bottom:2px}
.fig-col b{font-size:11px;color:#141412}
.fig-col.ok{background:#eef4ef;border-color:#cfe0d4}.fig-col.ok .fh{color:#4e8a6b}
.fig-col.no{background:#fbefec;border-color:#ecd3ce}.fig-col.no .fh{color:#c25646}
.fig-note{font-size:9px;color:#57564e;margin-top:3px;line-height:1.4}
.ladder{display:flex;gap:3px;flex-wrap:wrap}
.ladder span{flex:1;min-width:70px;background:#f6f2ea;border:1px solid #e0ddd3;border-radius:5px;padding:4px 3px;font-size:8.5px;text-align:center;font-weight:600;color:#141412}
.ladder span::after{content:""}
.thermo{display:flex;align-items:center;background:#fff;border:1px solid #e0ddd3;border-radius:6px;padding:4px 8px}
.thermo svg{max-width:300px}
/* casos-referencia */
.refwrap{font-size:9.5px}
.refwrap h3{font-family:'Playfair Display',Georgia,serif;font-size:13px;margin:8px 0 3px;color:#141412}
.refwrap table{width:100%;border-collapse:collapse;font-size:9px;margin:4px 0}
.refwrap th,.refwrap td{border:1px solid #e0ddd3;padding:3px 5px;text-align:left;vertical-align:top}
.refwrap th{background:#f6f2ea;font-family:'JetBrains Mono',monospace;font-size:7.5px;letter-spacing:.06em;text-transform:uppercase;color:#6e6e68}
.refwrap ul{margin:3px 0;padding-left:15px}.refwrap li{margin:1.5px 0}
.refwrap .pearl,.refwrap .decor{margin:5px 0}
.refwrap .decor{background:#f6f2ea;border:1px solid #e0ddd3;border-radius:6px;padding:6px 9px}
.refwrap .decor .dh{font-family:'JetBrains Mono',monospace;font-size:8px;letter-spacing:.1em;text-transform:uppercase;color:#b8892b;margin-bottom:2px}
.refwrap .decor .big{font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:14px;color:#141412;margin-bottom:2px}
.refwrap .decor p{font-size:9px;color:#57564e;margin:0}
.tag2{display:inline-block;font-size:8px;padding:1px 5px;border-radius:10px;font-weight:700;margin-right:3px}
.tag2.ok{background:#eef4ef;color:#4e8a6b}.tag2.no{background:#fbefec;color:#c25646}
.foot{font-family:'JetBrains Mono',monospace;font-size:8px;color:#8a8a80;margin-top:14px;border-top:1px solid #e0ddd3;padding-top:8px}
`;

const out = '<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'
 + '<link rel="preconnect" href="https://fonts.googleapis.com">'
 + '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">'
 + '<style>'+css+'</style></head><body>'
 + '<div class="cap"><div class="kick">PHSLS · Prova prática · estações OSCE</div>'
 + '<h1>Roteiros da Prova Prática</h1>'
 + '<p class="sub">Cada estação em 1–2 páginas — o que dizer e o que fazer, na sequência XABCDE.</p></div>'
 + body
 + '<p class="foot">Roteiros para treino de estações (Torres, Hess &amp; Yassine). Doses/joules conforme ACLS/AHA. Não substitui o protocolo da banca.</p>'
 + '</body></html>';

fs.writeFileSync('_roteiros_print.html', out);
console.log('gerado _roteiros_print.html', out.length, 'bytes ·', CASES.length, 'casos');
