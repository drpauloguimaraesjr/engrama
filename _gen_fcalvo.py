# -*- coding: utf-8 -*-
import io
HTML = u"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
<title>FC-alvo no treinamento — Karvonen (FC de reserva) · parede</title>
<style>
  @page{ size: A3 portrait; margin: 11mm; }
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#141412;--body:#2b2b28;--mut:#6a6a62;--line:#d9d3c6;--paper:#fbf9f4;
        --indigo:#3b5bdb;--indigobg:#eef1fb;--red:#c2453a;--redbg:#fbeeec;--green:#3f7d5f;--greenbg:#eef4ef;
        --gold:#b3841f;--goldbg:#faf3e3;--blue:#2f6f8f;--bluebg:#eaf2f6;--accent:#2f6f8f}
  html,body{background:#fff;font-family:'Inter',system-ui,sans-serif;color:var(--body);font-size:11px;line-height:1.4}
  .head{display:flex;align-items:baseline;gap:14px;border-bottom:3px solid var(--accent);padding-bottom:6px;margin-bottom:9px}
  .head .em{font-size:32px;line-height:1}
  .head h1{font-family:'Playfair Display',Georgia,serif;font-size:28px;font-weight:800;color:var(--ink);line-height:1}
  .head .kick{font-family:'JetBrains Mono',monospace;font-size:9px;letter-spacing:.13em;text-transform:uppercase;color:var(--accent)}
  .head .tag{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:9px;color:var(--mut);text-align:right;line-height:1.4}
  .formula{background:var(--bluebg);border:1.5px solid var(--accent);border-radius:8px;padding:12px 16px;margin-bottom:10px;text-align:center}
  .formula .big{font-family:'Playfair Display',Georgia,serif;font-size:21px;font-weight:800;color:var(--ink);line-height:1.15}
  .formula .fcr{color:var(--green)} .formula .alvo{color:var(--red)}
  .formula .note{font-size:10px;color:var(--mut);margin-top:5px;font-family:'JetBrains Mono',monospace}
  .cols{column-count:2;column-gap:11px}
  .card{break-inside:avoid;border:1px solid var(--line);border-radius:6px;padding:8px 11px 9px;margin:0 0 9px;background:var(--paper);border-left:4px solid var(--jc)}
  .card.ex{border-left:4px solid var(--gold);background:var(--goldbg)} .card.ex .h{color:var(--gold)}
  .card.aula{border-left:4px solid var(--red);background:var(--redbg)} .card.aula .h{color:var(--red)}
  .card.livro{border-left:4px solid var(--green);background:var(--greenbg)} .card.livro .h{color:var(--green)}
  .h{font-family:'JetBrains Mono',monospace;font-size:10.5px;letter-spacing:.04em;text-transform:uppercase;font-weight:600;margin-bottom:5px;display:block;color:var(--jc)}
  .card p{margin:0 0 3px} .card b{color:var(--ink)}
  ul{list-style:none;margin:0} li{margin:0 0 3px;padding-left:11px;position:relative}
  li::before{content:"\\2022";position:absolute;left:1px;color:var(--mut)}
  .kv{display:flex;justify-content:space-between;gap:9px;border-bottom:1px dotted #ddd6c8;padding:2.5px 0}
  .kv b{color:var(--ink);text-align:right;white-space:nowrap}
  .hot{color:var(--red);font-weight:700} .ok{color:var(--green);font-weight:700}
  table.t{width:100%;border-collapse:collapse;margin-top:3px;font-size:10px}
  table.t th{text-align:left;font-family:'JetBrains Mono',monospace;font-size:8.5px;text-transform:uppercase;letter-spacing:.03em;color:var(--mut);border-bottom:1.5px solid var(--line);padding:3px}
  table.t td{border-bottom:1px solid #e6e0d3;padding:3px;vertical-align:top}
  table.t td.n{white-space:nowrap;font-weight:700;color:var(--ink)}
  .step{display:flex;gap:8px;align-items:baseline;margin:2px 0}
  .step .s{font-family:'JetBrains Mono',monospace;font-size:9px;color:var(--accent);font-weight:700;min-width:16px}
  .big2{font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:15px;color:var(--ink)}
  .src{font-family:'JetBrains Mono',monospace;font-size:8.5px;color:var(--mut)}
  .foot{font-family:'JetBrains Mono',monospace;font-size:9px;color:var(--mut);margin-top:6px;border-top:1px solid var(--line);padding-top:6px}
</style></head><body>
<div class="head"><div class="em">&#128147;</div>
  <div><div class="kick">TEME 2026 &middot; aula do Franz + provas + McArdle &middot; p&ocirc;ster de parede</div>
  <h1>FC-alvo no treinamento &mdash; m&eacute;todo de Karvonen</h1></div>
  <div class="tag">frequ&ecirc;ncia card&iacute;aca de reserva (FCR)<br>prescri&ccedil;&atilde;o de intensidade &middot; o que cai</div>
</div>

<div class="formula">
  <div class="big">FC-alvo = (<span class="fcr">FC<sub>m&aacute;x</sub> &minus; FC<sub>repouso</sub></span>) &times; %intensidade + FC<sub>repouso</sub></div>
  <div class="note">a <span class="fcr">FCR (verde)</span> = a "reserva" &uarr; &middot; multiplica pela intensidade &middot; SOMA de volta a FC de repouso &rarr; <span class="alvo">FC-alvo</span></div>
</div>

<div class="cols" style="--jc:var(--accent)">

  <div class="card aula"><span class="h">&#127908; Como o Franz cobrou (conceitual)</span>
    <p><i>"Atleta com FC m&aacute;xima 190 e repouso 60 &mdash; qual a FC-alvo a 60%?"</i></p>
    <div class="step"><span class="s">1&ordm;</span><span>FCR = 190 &minus; 60 = <b>130</b></span></div>
    <div class="step"><span class="s">2&ordm;</span><span>130 &times; 0,60 = <b>78</b></span></div>
    <div class="step"><span class="s">3&ordm;</span><span>78 + 60 (repouso) = <b class="hot big2">138 bpm</b></span></div>
    <p style="margin-top:4px">"Tem que levar em considera&ccedil;&atilde;o a <b>m&aacute;xima menos a de repouso</b>, vezes a intensidade, e <b>somar o de repouso</b>." <span class="hot">O erro cl&aacute;ssico &eacute; esquecer de somar a FC de repouso.</span></p></div>

  <div class="card ex"><span class="h">&#9733; A mesma conta em v&aacute;rias intensidades</span>
    <p class="src">FCm&aacute;x 190 &middot; repouso 60 &middot; FCR = 130</p>
    <table class="t"><tr><th>Intensidade (%FCR)</th><th>Conta</th><th>FC-alvo</th></tr>
      <tr><td>50%</td><td class="src">130&times;0,50+60</td><td class="n">125 bpm</td></tr>
      <tr><td>60%</td><td class="src">130&times;0,60+60</td><td class="n">138 bpm</td></tr>
      <tr><td>70%</td><td class="src">130&times;0,70+60</td><td class="n">151 bpm</td></tr>
      <tr><td>85%</td><td class="src">130&times;0,85+60</td><td class="n">171 bpm</td></tr>
    </table></div>

  <div class="card livro"><span class="h">&#128218; McArdle &mdash; por que Karvonen &eacute; melhor</span>
    <p>McArdle credita a <b>Martti Karvonen</b> a f&oacute;rmula da <b>FC de reserva</b> ("heart rate reserve", Cap. 14).</p>
    <p>Vantagem sobre a <b>%FCm&aacute;x pura</b>: a FCR <b>incorpora a FC de repouso</b> do indiv&iacute;duo &rarr; alvo <b>individualizado</b> e mais fiel &agrave; intensidade metab&oacute;lica real.</p>
    <p class="src">McArdle, Katch &amp; Katch &middot; Cap. 14 (Treinamento aer&oacute;bio) &middot; ver Fisiologia Essencial no site.</p></div>

  <div class="card"><span class="h">A rela&ccedil;&atilde;o de ouro (ponto de prova)</span>
    <p class="big2">%FCR &asymp; %V&#775;O&#8322;R</p>
    <p>A % da FC de reserva corresponde bem &agrave; % do V&#775;O&#8322; de reserva &mdash; por isso a <b>%FCR</b> &eacute; melhor &acirc;ncora que a %FCm&aacute;x (que superestima) e que a %V&#775;O&#8322;m&aacute;x.</p></div>

  <div class="card"><span class="h">&Acirc;ncoras de intensidade &mdash; comparativo</span>
    <table class="t"><tr><th>&Acirc;ncora</th><th>Observa&ccedil;&atilde;o</th></tr>
      <tr><td class="n">%FCm&aacute;x</td><td>simples, mas ignora a FC de repouso</td></tr>
      <tr><td class="n">%FCR (Karvonen)</td><td>+ FCrepouso &middot; <b>individualizada</b></td></tr>
      <tr><td class="n">%V&#775;O&#8322;m&aacute;x</td><td>exige medida/estimativa direta</td></tr>
      <tr><td class="n">%V&#775;O&#8322;R</td><td><b>&asymp; %FCR</b> &middot; + preciso que %V&#775;O&#8322;m&aacute;x</td></tr>
      <tr><td class="n">METs</td><td>1 MET = 3,5 mL&middot;kg&#8315;&sup1;&middot;min&#8315;&sup1;</td></tr>
      <tr><td class="n">RPE / Borg</td><td>6&ndash;20 &middot; robusta com <b>&beta;-bloqueador</b></td></tr>
      <tr><td class="n">Teste da fala</td><td>confort&aacute;vel &asymp; &lt;LV1 &middot; ofegante &asymp; &gt;LV1</td></tr>
    </table></div>

  <div class="card"><span class="h">Zonas de intensidade (ACSM)</span>
    <div class="kv"><span>Leve</span><b>30&ndash;39% FCR &middot; 57&ndash;63% FCm&aacute;x</b></div>
    <div class="kv"><span>Moderada</span><b>40&ndash;59% FCR &middot; 64&ndash;76% FCm&aacute;x</b></div>
    <div class="kv"><span>Vigorosa</span><b>60&ndash;89% FCR &middot; 77&ndash;95% FCm&aacute;x</b></div>
    <p class="src">RPE moderada ~12&ndash;13 &middot; vigorosa ~14&ndash;17.</p></div>

  <div class="card"><span class="h">Estimar a FCm&aacute;x (quando n&atilde;o medida)</span>
    <div class="kv"><span>Fox (cl&aacute;ssica)</span><b>220 &minus; idade</b></div>
    <div class="kv"><span>Tanaka (+ acurada)</span><b>208 &minus; 0,7 &times; idade</b></div>
    <p class="src">O ideal &eacute; a FCm&aacute;x <b>medida</b> em teste; a estimada tem erro de &plusmn;10&ndash;12 bpm.</p></div>

  <div class="card aula"><span class="h">&#9888; Armadilhas de prova</span>
    <ul><li><b>Somar a FC de repouso</b> no fim &mdash; distrator zera se voc&ecirc; esquecer</li>
    <li>Karvonen usa <b>%FCR</b>, N&Atilde;O %FCm&aacute;x &mdash; n&atilde;o confundir os alvos</li>
    <li>Com <b>&beta;-bloqueador</b>, FC deprimida &rarr; use <b>RPE/Borg</b>, n&atilde;o a FC</li>
    <li>%FCR &asymp; %V&#775;O&#8322;R (n&atilde;o %V&#775;O&#8322;m&aacute;x)</li></ul></div>

</div>
<div class="foot">TEME 2026 &middot; s&iacute;ntese: aula do Prof. Franz + quest&otilde;es das provas + McArdle, Katch &amp; Katch (Karvonen / FC de reserva) + diretrizes ACSM &middot; material de estudo pessoal</div>
</body></html>"""
io.open("_fcalvo.html","w",encoding="utf-8").write(HTML)
print("ok")
