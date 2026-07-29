/* palacio.js — o Palácio da Memória.
   Lê palacio.json (fonte da verdade, extensível) e acrescenta duas camadas:
     1) RADAR: planta baixa fixa no canto, com o cômodo atual aceso e navegação por clique.
     2) SELO: na página de lições do módulo, mostra em que cômodo do palácio você está.
   Não reescreve nada do guia — apenas envolve as funções globais existentes. */
(function () {
  "use strict";
  if (window.__palacio) return;
  window.__palacio = true;

  var PAGE = (location.pathname.split("/").pop() || "").toLowerCase();
  var MAPA = null, IDX = {}, ATUAL = null;

  /* ---------- CSS ---------- */
  var css = ''
  + '#pal-radar{position:fixed;left:14px;bottom:14px;z-index:2147481500;width:250px;'
  +   'background:rgba(250,246,238,.96);border:1px solid #e6dcc8;border-radius:8px;'
  +   'box-shadow:0 6px 22px rgba(0,0,0,.16);font-family:"DM Sans","Inter",system-ui,sans-serif;'
  +   'backdrop-filter:blur(4px);overflow:hidden}'
  + '#pal-radar .pr-h{display:flex;align-items:center;gap:6px;padding:8px 10px;cursor:pointer;'
  +   'background:#1c1c1a;color:#f6f6f4;font-family:"IBM Plex Mono",monospace;font-size:9.5px;'
  +   'letter-spacing:.14em;text-transform:uppercase}'
  + '#pal-radar .pr-h .pr-you{margin-left:auto;color:#e0b050;text-transform:none;letter-spacing:0;font-size:9px}'
  + '#pal-radar .pr-body{padding:8px;display:grid;grid-template-columns:1fr 1fr;gap:6px}'
  + '#pal-radar.col .pr-body{display:none}'
  + '.pr-ala{border:1px solid #e0d8c4;border-radius:5px;padding:5px 6px 6px;background:#fffdf8}'
  + '.pr-ala.wide{grid-column:1 / -1}'
  + '.pr-ala .pr-nome{font-family:"IBM Plex Mono",monospace;font-size:7.5px;letter-spacing:.08em;'
  +   'text-transform:uppercase;color:#8a7f6b;margin-bottom:4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
  + '.pr-cells{display:flex;flex-wrap:wrap;gap:3px}'
  + '.pr-c{width:11px;height:11px;border-radius:2px;background:#e7e0d0;cursor:pointer;'
  +   'transition:transform .1s,box-shadow .1s}'
  + '.pr-c:hover{transform:scale(1.35)}'
  + '.pr-c.on{box-shadow:0 0 0 2px #fff,0 0 0 3.5px currentColor;animation:pr-pulse 1.6s infinite}'
  + '@keyframes pr-pulse{0%,100%{opacity:1}50%{opacity:.45}}'
  + '#pal-radar .pr-foot{padding:0 10px 8px;font-family:"IBM Plex Mono",monospace;font-size:8px;color:#8a7f6b;'
  +   'white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
  /* selo do cômodo na página do módulo */
  + '.pal-selo{margin:0 0 16px;border:1px solid #e6dcc8;border-left:3px solid var(--pal-cor,#c0872e);'
  +   'background:linear-gradient(90deg,rgba(250,246,238,.9),rgba(255,255,255,.5));border-radius:6px;padding:12px 14px}'
  + '.pal-selo .ps-trilha{font-family:"IBM Plex Mono",monospace;font-size:9px;letter-spacing:.12em;'
  +   'text-transform:uppercase;color:#8a7f6b;margin-bottom:5px}'
  + '.pal-selo .ps-nome{font-family:"DM Sans",sans-serif;font-size:17px;font-weight:600;color:#1c1c1a;'
  +   'display:flex;align-items:center;gap:8px}'
  + '.pal-selo .ps-img{font-family:"DM Sans",sans-serif;font-size:12.5px;line-height:1.5;color:#57564e;'
  +   'margin-top:6px;font-style:italic}'
  + '.pal-selo .ps-mn{margin-top:9px;padding:7px 10px;background:#1c1c1a;color:#f6f6f4;border-radius:4px;'
  +   'font-family:"DM Sans",sans-serif;font-size:12px;line-height:1.5}'
  + '.pal-selo .ps-mn b{color:#e0b050;font-family:"IBM Plex Mono",monospace;font-size:8.5px;'
  +   'letter-spacing:.14em;text-transform:uppercase;display:block;margin-bottom:3px;font-weight:400}'
  /* etiqueta do lugar em cada lição da lista */
  + '.pal-lug{display:inline-flex;align-items:center;gap:4px;margin-left:8px;padding:1px 6px;border-radius:9px;'
  +   'background:#f1ece0;border:1px solid #e0d8c4;font-family:"IBM Plex Mono",monospace;font-size:8.5px;'
  +   'letter-spacing:.06em;color:#8a7f6b;white-space:nowrap;vertical-align:middle}'
  /* faixa do lugar dentro da lição aberta */
  + '.pal-faixa{display:flex;align-items:center;gap:9px;margin:0 0 14px;padding:8px 12px;border-radius:6px;'
  +   'background:#f6f2e8;border:1px solid #e6dcc8;border-left:3px solid var(--pal-cor,#c0872e);'
  +   'font-family:"DM Sans",sans-serif;font-size:12.5px;color:#57564e}'
  + '.pal-faixa .pf-ico{font-size:17px;line-height:1}'
  + '.pal-faixa b{color:#1c1c1a}'
  + '.pal-faixa .pf-onde{font-family:"IBM Plex Mono",monospace;font-size:8.5px;letter-spacing:.1em;'
  +   'text-transform:uppercase;color:#8a7f6b;margin-left:auto;white-space:nowrap}'
  /* --- campo da imaginação: onde VOCÊ escreve a ligação lição ↔ lugar --- */
  + '.pal-lig{margin:0 0 16px;border:1px solid #e6dcc8;border-left:3px solid var(--pal-cor,#c0872e);'
  +   'border-radius:6px;background:#fffdf8;overflow:hidden}'
  + '.pal-lig .pl-h{display:flex;align-items:center;gap:7px;padding:7px 11px;cursor:pointer;'
  +   'font-family:"IBM Plex Mono",monospace;font-size:8.5px;letter-spacing:.13em;text-transform:uppercase;'
  +   'color:#8a7f6b;background:#f6f2e8;border-bottom:1px solid #eee6d6}'
  + '.pal-lig .pl-cue{margin-left:auto;color:#c0872e;text-transform:none;letter-spacing:0;font-size:9px}'
  + '.pal-lig.col .pl-b{display:none}'
  + '.pal-lig .pl-b{padding:9px 11px 11px}'
  + '.pal-lig .pl-dica{font-family:"DM Sans",sans-serif;font-size:11.5px;color:#8a7f6b;'
  +   'font-style:italic;margin-bottom:7px;line-height:1.45}'
  + '.pal-lig textarea{width:100%;box-sizing:border-box;min-height:76px;resize:vertical;border:1px solid #e0d8c4;'
  +   'border-radius:4px;padding:8px 9px;font-family:"DM Sans",sans-serif;font-size:13px;line-height:1.55;'
  +   'color:#2e2e2b;background:#fff;outline:none}'
  + '.pal-lig textarea:focus{border-color:var(--pal-cor,#c0872e);box-shadow:0 0 0 2px rgba(192,135,46,.14)}'
  + '.pal-lig textarea.prov{color:#9a8f78;font-style:italic;background:#fffdf6}'
  + '.pal-lig .pl-cue.prov{color:#b58a4a}'
  + '.pal-lig .pl-f{display:flex;align-items:center;gap:8px;margin-top:6px;'
  +   'font-family:"IBM Plex Mono",monospace;font-size:8.5px;color:#a8a08e}'
  + '.pal-lig .pl-st{margin-left:auto;color:#4e8a6b}'
  + '.pal-lug.tem{background:#fdf4e0;border-color:#e6c98a;color:#8a5a1e}'
  /* trilha vertical dos móveis do cômodo (você-está-aqui por lição) */
  + '#pal-moveis{position:fixed;left:12px;top:76px;z-index:60;width:174px;max-height:calc(100vh - 210px);'
  +   'display:flex;flex-direction:column;background:rgba(255,253,248,.97);border:1px solid #e6dcc8;'
  +   'border-radius:10px;box-shadow:0 8px 26px rgba(0,0,0,.10);overflow:hidden}'
  + '#pal-moveis .pm-h{display:flex;align-items:center;gap:7px;padding:9px 11px;background:#1c1c1a;color:#fff;'
  +   'font-family:"DM Sans",sans-serif;font-weight:600;font-size:12.5px;line-height:1.15}'
  + '#pal-moveis .pm-h span:first-child{font-size:15px;flex:none}'
  + '#pal-moveis .pm-list{overflow-y:auto;padding:5px}'
  + '#pal-moveis .pm-row{display:flex;align-items:center;gap:7px;padding:5px 7px;border-radius:6px;cursor:pointer;'
  +   'font-family:"DM Sans",sans-serif;font-size:12px;color:#57564e;line-height:1.1}'
  + '#pal-moveis .pm-row:hover{background:#f1ece0}'
  + '#pal-moveis .pm-row.atual{background:var(--pal-cor,#c0872e);color:#fff;font-weight:600}'
  + '#pal-moveis .pm-row.atual .pm-n{color:rgba(255,255,255,.7)}'
  + '#pal-moveis .pm-n{font-family:"IBM Plex Mono",monospace;font-size:9.5px;color:#b9b09a;width:15px;text-align:right;flex:none}'
  + '#pal-moveis .pm-ic{font-size:14px;flex:none}'
  + '#pal-moveis .pm-nm{flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
  + '#pal-moveis .pm-tem{font-size:10px;flex:none}'
  + '#pal-moveis .pm-row.tem .pm-nm{color:#8a5a1e}'
  + '#pal-moveis .pm-row.atual.tem .pm-nm{color:#fff}'
  + '#pal-moveis .pm-f{padding:7px 11px;border-top:1px solid #eee6d6;font-family:"IBM Plex Mono",monospace;'
  +   'font-size:9px;letter-spacing:.08em;text-transform:uppercase;color:#8a7f6b;text-align:center}'
  + '@media print{#pal-radar,#pal-moveis{display:none!important}.pal-lig .pl-h{display:none}}'
  + '#pal-fab{position:fixed;left:14px;bottom:14px;z-index:2147481502;display:none;width:42px;height:42px;'
  +   'border-radius:50%;border:1px solid #e6dcc8;background:#faf7ef;color:#8a5a1e;font-size:19px;cursor:pointer;'
  +   'box-shadow:0 2px 9px rgba(0,0,0,.14);align-items:center;justify-content:center;line-height:1}'
  + '#pal-fab.on{background:#8a5a1e;color:#faf7ef}'
  /* telas estreitas OU qualquer dispositivo de toque (iPad): esconde os paineis fixos e mostra so o botao */
  + '@media (max-width:1180px),(pointer:coarse){'
  +   '#pal-radar,#pal-moveis{display:none!important}'
  +   '#pal-fab{display:flex}'
  +   'body.pal-open #pal-radar{display:block!important}'
  + '}';
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  /* ---------- utilidades ---------- */
  function comodosDe(ala) {
    var out = [];
    (ala.andares || [{ comodos: ala.comodos || [] }]).forEach(function (g) {
      (g.comodos || []).forEach(function (c) {
        out.push({ c: c, andar: g.nome || "", ala: ala });
      });
    });
    return out;
  }
  function numDoRef(ref) {
    var m = /^(?:M|BK|PHSLS-)0*(\d+)$/.exec(ref);
    return m ? parseInt(m[1], 10) : null;
  }
  function alaDaPagina() {
    if (!MAPA) return null;
    for (var i = 0; i < MAPA.alas.length; i++) {
      var g = (MAPA.alas[i].guia || "").toLowerCase();
      if (g && g === PAGE) return MAPA.alas[i];
    }
    return null;
  }

  /* ---------- radar (planta baixa) ---------- */
  function montaRadar() {
    var box = document.createElement("div");
    box.id = "pal-radar";
    var h = '<div class="pr-h">🏛 Palácio<span class="pr-you" id="pr-you">—</span></div><div class="pr-body">';
    MAPA.alas.forEach(function (ala) {
      var lista = comodosDe(ala);
      var wide = lista.length <= 4 ? " wide" : "";
      h += '<div class="pr-ala' + wide + '"><div class="pr-nome">' + ala.nome + '</div><div class="pr-cells">';
      lista.forEach(function (o) {
        h += '<span class="pr-c" data-ref="' + o.c.ref + '" title="' + (o.c.comodo + " — " + o.c.modulo).replace(/"/g, "&quot;") + '" style="color:' + ala.cor + '"></span>';
      });
      h += '</div></div>';
    });
    h += '</div><div class="pr-foot" id="pr-foot">clique num cômodo para ir até ele</div>';
    box.innerHTML = h;
    document.body.appendChild(box);

    box.querySelector(".pr-h").onclick = function () {
      box.classList.toggle("col");
      try { localStorage.setItem("pal-col", box.classList.contains("col") ? "1" : "0"); } catch (e) {}
    };
    try { if (localStorage.getItem("pal-col") === "1") box.classList.add("col"); } catch (e) {}

    box.querySelectorAll(".pr-c").forEach(function (el) {
      el.onclick = function () { irPara(el.getAttribute("data-ref")); };
    });

    /* botao flutuante para tablet/toque: abre e fecha o palacio sem cobrir o texto */
    var fab = document.createElement("button");
    fab.id = "pal-fab";
    fab.type = "button";
    fab.title = "Palácio da Memória";
    fab.textContent = "🏛";
    fab.onclick = function () {
      var open = document.body.classList.toggle("pal-open");
      fab.classList.toggle("on", open);
    };
    document.body.appendChild(fab);
  }

  function irPara(ref) {
    var o = IDX[ref]; if (!o) return;
    if (o.c.pagina) { location.href = o.c.pagina; return; }           // cômodo = documento estático (revisões TEME)
    var guia = (o.ala.guia || "").toLowerCase();
    var n = numDoRef(ref);
    if (guia === PAGE && n && typeof window.openModule === "function") { window.openModule(n); return; }
    if (o.ala.guia) location.href = o.ala.guia + (n ? "#p-" + n : "");
  }

  function acende(ref) {
    ATUAL = ref;
    var box = document.getElementById("pal-radar"); if (!box) return;
    box.querySelectorAll(".pr-c").forEach(function (el) {
      var on = el.getAttribute("data-ref") === ref;
      el.classList.toggle("on", on);
      el.style.background = on ? el.style.color : "#e7e0d0";
    });
    var o = IDX[ref];
    var you = document.getElementById("pr-you"), foot = document.getElementById("pr-foot");
    if (you) you.textContent = o ? (o.c.icone + " " + o.c.comodo) : "—";
    if (foot) foot.textContent = o ? (o.ala.nome + (o.andar ? " › " + o.andar : "")) : "clique num cômodo para ir até ele";
  }
  function apaga() {
    ATUAL = null;
    var box = document.getElementById("pal-radar"); if (!box) return;
    box.querySelectorAll(".pr-c").forEach(function (el) { el.classList.remove("on"); el.style.background = "#e7e0d0"; });
    var you = document.getElementById("pr-you"), foot = document.getElementById("pr-foot");
    if (you) you.textContent = "—";
    if (foot) foot.textContent = "clique num cômodo para ir até ele";
  }

  /* ---------- selo do cômodo (página de lições) ---------- */
  function selo(ref) {
    var o = IDX[ref]; if (!o) return;
    var cont = document.getElementById("trilha-root") || document.getElementById("app");
    if (!cont) return;
    var old = cont.querySelector(".pal-selo"); if (old) old.remove();
    var d = document.createElement("div");
    d.className = "pal-selo";
    d.style.setProperty("--pal-cor", o.ala.cor);
    d.innerHTML =
      '<div class="ps-trilha">Você está em · ' + o.ala.nome + (o.andar ? " › " + o.andar : "") + '</div>' +
      '<div class="ps-nome"><span>' + o.c.icone + '</span><span>' + o.c.comodo + '</span></div>' +
      '<div class="ps-img">' + o.c.imagem + '</div>' +
      (o.c.mnemonica ? '<div class="ps-mn"><b>A regra deste cômodo</b>' + o.c.mnemonica + '</div>' : '');
    cont.insertBefore(d, cont.firstChild);
  }

  /* ---------- lugares: 1 lição = 1 móvel, sempre na mesma ordem ---------- */
  function lugarDe(i) {
    var L = (MAPA && MAPA.lugares) || [];
    if (!L.length) return null;
    var volta = Math.floor(i / L.length) + 1;
    var lug = L[i % L.length];
    return { lug: lug, volta: volta, rot: volta > 1 ? (" · " + volta + "ª volta") : "" };
  }
  // etiqueta o lugar em cada lição da lista do módulo
  function etiquetaLicoes(n) {
    var cont = document.getElementById("trilha-root") || document.getElementById("app");
    if (!cont) return;
    var itens = cont.querySelectorAll(".lesson-item");
    for (var i = 0; i < itens.length; i++) {
      if (itens[i].querySelector(".pal-lug")) continue;
      var o = lugarDe(i); if (!o) break;
      var alvo = itens[i].querySelector(".li-t") || itens[i].querySelector(".lt") || itens[i];
      var tag = document.createElement("span");
      tag.className = "pal-lug";
      var tem = n != null && leLig(n, i).trim();
      if (tem) tag.classList.add("tem");
      tag.title = tem ? "Você já escreveu sua ligação para este lugar" : ("Lugar " + (i + 1) + " do cômodo — sempre na mesma ordem");
      tag.innerHTML = o.lug.icone + " " + o.lug.nome + o.rot + (tem ? " ✍️" : "");
      alvo.appendChild(tag);
    }
  }
  // lista de lições de um módulo (cardio/ortho usam CONTENT)
  function licoesDoModulo(n) {
    try { var m = CONTENT.filter(function (x) { return x.n === n; })[0]; return m ? m.lessons : []; }
    catch (e) { return []; }
  }
  function abreLicao(n, k) {
    try {
      var ls = licoesDoModulo(n); if (!ls[k] || typeof window.openLesson !== "function") return;
      var usaId = (PAGE === "ortopedia-aprender.html") && typeof ls[k].id !== "undefined";
      window.openLesson(n, usaId ? ls[k].id : k);
    } catch (e) {}
  }
  function removeMoveis() { var b = document.getElementById("pal-moveis"); if (b) b.remove(); }
  // trilha vertical: os móveis do cômodo, marcando em qual lição você está
  function trilhaMoveis(ref, n, iAtual) {
    var o = IDX[ref]; if (!o) return;
    var ls = licoesDoModulo(n); if (!ls.length) { removeMoveis(); return; }
    var box = document.getElementById("pal-moveis");
    if (!box) { box = document.createElement("div"); box.id = "pal-moveis"; document.body.appendChild(box); }
    box.style.setProperty("--pal-cor", o.ala.cor);
    var rows = "";
    for (var k = 0; k < ls.length; k++) {
      var l = lugarDe(k); if (!l) break;
      var tem = n != null && leLig(n, k).trim();
      rows += '<div class="pm-row' + (k === iAtual ? " atual" : "") + (tem ? " tem" : "") + '" data-k="' + k + '">' +
        '<span class="pm-n">' + (k + 1) + '</span><span class="pm-ic">' + l.lug.icone + '</span>' +
        '<span class="pm-nm">' + l.lug.nome + '</span>' + (tem ? '<span class="pm-tem">✍️</span>' : '') + '</div>';
    }
    box.innerHTML =
      '<div class="pm-h"><span>' + o.c.icone + '</span><span>' + o.c.comodo + '</span></div>' +
      '<div class="pm-list">' + rows + '</div>' +
      '<div class="pm-f">' + (iAtual >= 0 ? "lugar " + (iAtual + 1) : "escolha um lugar") + ' de ' + ls.length + '</div>';
    box.querySelectorAll(".pm-row").forEach(function (el) {
      el.onclick = function () { abreLicao(n, parseInt(el.getAttribute("data-k"), 10)); };
    });
    // rola pro atual
    var at = box.querySelector(".pm-row.atual"); if (at) at.scrollIntoView({ block: "nearest" });
  }
  // faixa dentro da lição aberta
  function faixaLicao(ref, i) {
    var o = IDX[ref]; if (!o) return;
    var body = document.querySelector(".reader-body") || document.querySelector(".reader-nav");
    if (!body) return;
    var old = document.querySelector(".pal-faixa"); if (old) old.remove();
    var l = lugarDe(i); if (!l) return;
    var d = document.createElement("div");
    d.className = "pal-faixa";
    d.style.setProperty("--pal-cor", o.ala.cor);
    d.innerHTML =
      '<span class="pf-ico">' + l.lug.icone + '</span>' +
      '<span><b>' + l.lug.nome + '</b>' + l.rot + ' — o ' + (i + 1) + 'º lugar de <b>' +
      o.c.comodo + '</b>. É aqui que esta lição mora.</span>' +
      '<span class="pf-onde">' + o.c.icone + ' ' + o.ala.nome + '</span>';
    body.parentNode.insertBefore(d, body);
  }
  /* ---------- história provisória (só aparece se o campo está vazio) ---------- */
  function tituloLicao(n, i) {
    try {
      var m = CONTENT.filter(function (x) { return x.n === n; })[0];
      if (m && m.lessons[i]) return m.lessons[i].title || m.lessons[i].kicker || "";
    } catch (e) {}
    return "";
  }
  function provLicao(ref, n, i) {
    var l = lugarDe(i); if (!l) return "";
    var t = tituloLicao(n, i);
    var g = l.lug.gancho ? " (" + l.lug.gancho + ")" : "";
    return "[sugestão — reescreva com a SUA imagem] " + l.lug.nome + g +
      (t ? ": aqui mora “" + t + "”." : ".") + " Que cena absurda amarra isso ao lugar?";
  }
  function prov(hist) {
    return hist ? "[sugestão — reescreva com a SUA imagem] " + hist : "";
  }
  // aplica o texto provisório num textarea vazio, sem salvar; vira "seu" ao editar
  function aplicaProv(ta, texto, marcaFn) {
    if (!texto || ta.value) return;
    ta.value = texto;
    ta.classList.add("prov");
    ta.addEventListener("focus", function once() {
      if (ta.classList.contains("prov")) { ta.value = ""; ta.classList.remove("prov"); if (marcaFn) marcaFn(); }
      ta.removeEventListener("focus", once);
    });
    if (marcaFn) marcaFn();
  }

  /* ---------- campo da imaginação (uma ligação por lição) ---------- */
  function chaveLig(n, i) { return "pal-lig::" + PAGE + "::" + n + "::" + i; }
  function leLig(n, i) { try { return localStorage.getItem(chaveLig(n, i)) || ""; } catch (e) { return ""; } }
  function gravaLig(n, i, v) {
    try { v ? localStorage.setItem(chaveLig(n, i), v) : localStorage.removeItem(chaveLig(n, i)); } catch (e) {}
  }
  var tSave = null;
  function campoLig(ref, n, i) {
    var o = IDX[ref]; if (!o) return;
    var l = lugarDe(i); if (!l) return;
    var anchor = document.querySelector(".pal-faixa"); if (!anchor) return;
    var old = document.querySelector(".pal-lig"); if (old) old.remove();

    var d = document.createElement("div");
    d.className = "pal-lig";
    d.style.setProperty("--pal-cor", o.ala.cor);
    d.innerHTML =
      '<div class="pl-h">✍️ Sua ligação — ' + l.lug.nome + ' · ' + o.c.comodo +
      '<span class="pl-cue" id="pl-cue"></span></div>' +
      '<div class="pl-b">' +
      '<div class="pl-dica">Como esta lição vira uma cena <b>' + l.lug.nome.toLowerCase() +
      '</b>? Quanto mais absurda, exagerada e sua, mais gruda. Escreva do seu jeito.</div>' +
      '<textarea id="pl-ta" placeholder="Ex.: no cabideiro está pendurado um jaleco com 14 bolsos — 7 na frente, 3 nas costas, 4 nas mangas…"></textarea>' +
      '<div class="pl-f"><span>salva sozinho, só neste navegador</span><span class="pl-st" id="pl-st"></span></div>' +
      '</div>';
    // o campo entra LOGO ACIMA do marcador do lugar
    anchor.parentNode.insertBefore(d, anchor);

    var ta = d.querySelector("#pl-ta"), st = d.querySelector("#pl-st"), cue = d.querySelector("#pl-cue");
    ta.value = leLig(n, i);
    function marca() {
      var prov = ta.classList.contains("prov");
      if (cue) { cue.textContent = prov ? "sugestão" : (ta.value.trim() ? "✓ escrita" : "em branco"); cue.classList.toggle("prov", prov); }
      var tag = document.querySelector(".pal-lug.atual");
      if (tag) tag.classList.toggle("tem", !prov && !!ta.value.trim());
    }
    aplicaProv(ta, provLicao(ref, n, i), marca);
    marca();
    // começa recolhido se já houver algo escrito (não atrapalha a leitura)
    try { if (localStorage.getItem("pal-lig-col") === "1") d.classList.add("col"); } catch (e) {}
    d.querySelector(".pl-h").onclick = function () {
      d.classList.toggle("col");
      try { localStorage.setItem("pal-lig-col", d.classList.contains("col") ? "1" : "0"); } catch (e) {}
    };
    ta.addEventListener("input", function () {
      clearTimeout(tSave);
      tSave = setTimeout(function () {
        gravaLig(n, i, ta.value.trim());
        marca();
        if (st) { st.textContent = "salvo"; setTimeout(function () { st.textContent = ""; }, 1200); }
      }, 350);
    });
  }

  // índice da lição atual (o guia usa índice OU id)
  function idxLicao(n, li) {
    if (typeof li === "number") return li;
    try {
      var m = CONTENT.filter(function (x) { return x.n === n; })[0];
      if (!m) return null;
      for (var i = 0; i < m.lessons.length; i++) if (m.lessons[i].id === li) return i;
    } catch (e) {}
    return null;
  }

  /* ---------- ligação com o guia ---------- */
  function wrap(name, after) {
    var f = window[name];
    if (typeof f !== "function") return;
    window[name] = function () {
      var r = f.apply(this, arguments);
      try { after.apply(null, arguments); } catch (e) {}
      return r;
    };
  }
  function refDoModulo(n) {
    var ala = alaDaPagina(); if (!ala) return null;
    var achado = null;
    comodosDe(ala).forEach(function (o) { if (numDoRef(o.c.ref) === n) achado = o.c.ref; });
    return achado;
  }

  /* ---------- MODO DOCUMENTO ÚNICO (revisões TEME): 1 página = 1 cômodo ---------- */
  function refDaPagina() {
    for (var r in IDX) {
      if (IDX[r].c.pagina && IDX[r].c.pagina.toLowerCase() === PAGE) return r;
    }
    return null;
  }
  function seloEcampoDoc(ref) {
    var o = IDX[ref]; if (!o) return;
    var cont = document.querySelector(".doc") || document.body;
    var ancora = cont.querySelector(".eyebrow") || cont.firstChild;
    // selo
    var d = document.createElement("div");
    d.className = "pal-selo"; d.style.setProperty("--pal-cor", o.ala.cor);
    d.innerHTML =
      '<div class="ps-trilha">Você está em · ' + o.ala.nome + '</div>' +
      '<div class="ps-nome"><span>' + o.c.icone + '</span><span>' + o.c.comodo + '</span></div>' +
      '<div class="ps-img">' + o.c.imagem + '</div>' +
      (o.c.mnemonica ? '<div class="ps-mn"><b>A regra deste cômodo</b>' + o.c.mnemonica + '</div>' : '');
    // campo da imaginação (1 por documento)
    var chave = "pal-ligpag::" + PAGE;
    var lig = document.createElement("div");
    lig.className = "pal-lig"; lig.style.setProperty("--pal-cor", o.ala.cor);
    lig.innerHTML =
      '<div class="pl-h">✍️ Sua ligação — ' + o.c.comodo + '<span class="pl-cue" id="pl-cue"></span></div>' +
      '<div class="pl-b"><div class="pl-dica">Como você amarra esta revisão ao cômodo <b>' + o.c.comodo +
      '</b>? Escreva a cena do seu jeito — quanto mais absurda e sua, mais gruda.</div>' +
      '<textarea id="pl-ta" placeholder="Ex.: ao entrar nesta estante, a lombada do livro range e cai o número que eu preciso lembrar…"></textarea>' +
      '<div class="pl-f"><span>salva sozinho, só neste navegador</span><span class="pl-st" id="pl-st"></span></div></div>';
    if (ancora && ancora.parentNode) {
      ancora.parentNode.insertBefore(lig, ancora.nextSibling);
      ancora.parentNode.insertBefore(d, lig);
    } else { cont.insertBefore(d, cont.firstChild); cont.insertBefore(lig, d.nextSibling); }

    var ta = lig.querySelector("#pl-ta"), stx = lig.querySelector("#pl-st"), cue = lig.querySelector("#pl-cue"), tt = null;
    try { ta.value = localStorage.getItem(chave) || ""; } catch (e) {}
    function mk() { var p = ta.classList.contains("prov"); if (cue) { cue.textContent = p ? "sugestão" : (ta.value.trim() ? "✓ escrita" : "em branco"); cue.classList.toggle("prov", p); } }
    aplicaProv(ta, prov(o.c.historia), mk);
    mk();
    try { if (localStorage.getItem("pal-lig-col") === "1") lig.classList.add("col"); } catch (e) {}
    lig.querySelector(".pl-h").onclick = function () {
      lig.classList.toggle("col");
      try { localStorage.setItem("pal-lig-col", lig.classList.contains("col") ? "1" : "0"); } catch (e) {}
    };
    ta.addEventListener("input", function () {
      clearTimeout(tt);
      tt = setTimeout(function () {
        try { ta.value.trim() ? localStorage.setItem(chave, ta.value.trim()) : localStorage.removeItem(chave); } catch (e) {}
        mk(); if (stx) { stx.textContent = "salvo"; setTimeout(function () { stx.textContent = ""; }, 1200); }
      }, 350);
    });
    acende(ref);
  }

  /* ---------- MODO PHSLS (app): 1 módulo = 1 cômodo, sem lições ---------- */
  // curMod/MOD são const/let (não vão ao window) → lemos o módulo ativo pelo DOM.
  function refPhsls() {
    var ativo = document.querySelector(".nav-mod.active");
    if (!ativo) return null;
    var i = parseInt(ativo.getAttribute("data-i") || "0", 10);
    var ala = null;
    for (var k = 0; k < MAPA.alas.length; k++) if (MAPA.alas[k].id === "patio") ala = MAPA.alas[k];
    if (!ala) return null;
    var achado = null;
    comodosDe(ala).forEach(function (o) { if (numDoRef(o.c.ref) === i + 1) achado = o.c.ref; });
    return achado;
  }
  function modoLearnPhsls() {
    var b = document.querySelector(".mode-btn.active");
    return !b || (b.getAttribute("data-mode") === "learn");
  }
  function pintaPhsls() {
    var ref = refPhsls(); if (!ref) return;
    var o = IDX[ref];
    var main = document.getElementById("main"); if (!main) return;
    if (!modoLearnPhsls()) { acende(ref); return; }        // flashcards/quiz: só acende o radar
    if (main.querySelector(".pal-selo")) { acende(ref); return; }
    var idxAtual = parseInt((document.querySelector(".nav-mod.active") || {}).getAttribute ? document.querySelector(".nav-mod.active").getAttribute("data-i") : "0", 10) || 0;
    var d = document.createElement("div");
    d.className = "pal-selo"; d.style.setProperty("--pal-cor", o.ala.cor);
    var chave = "pal-ligmod::" + PAGE + "::" + idxAtual;
    d.innerHTML =
      '<div class="ps-trilha">Você está em · ' + o.ala.nome + '</div>' +
      '<div class="ps-nome"><span>' + o.c.icone + '</span><span>' + o.c.comodo + '</span></div>' +
      '<div class="ps-img">' + o.c.imagem + '</div>' +
      (o.c.mnemonica ? '<div class="ps-mn"><b>A regra deste cômodo</b>' + o.c.mnemonica + '</div>' : '') +
      '<div class="pal-lig" style="margin-top:12px"><div class="pl-h">✍️ Sua ligação — ' + o.c.comodo +
      '<span class="pl-cue"></span></div><div class="pl-b"><div class="pl-dica">Monte a sua história para este cômodo — do seu jeito.</div>' +
      '<textarea placeholder="Escreva a cena que amarra este módulo ao cômodo…"></textarea>' +
      '<div class="pl-f"><span>salva sozinho, só neste navegador</span><span class="pl-st"></span></div></div></div>';
    main.insertBefore(d, main.firstChild);
    var ta = d.querySelector("textarea"), cue = d.querySelector(".pl-cue"), stx = d.querySelector(".pl-st"), tt = null;
    try { ta.value = localStorage.getItem(chave) || ""; } catch (e) {}
    function mk() { var p = ta.classList.contains("prov"); cue.textContent = p ? "sugestão" : (ta.value.trim() ? "✓ escrita" : "em branco"); cue.classList.toggle("prov", p); }
    aplicaProv(ta, prov(o.c.historia), mk);
    mk();
    d.querySelector(".pl-h").onclick = function () { d.querySelector(".pal-lig").classList.toggle("col"); };
    ta.addEventListener("input", function () {
      clearTimeout(tt);
      tt = setTimeout(function () {
        try { ta.value.trim() ? localStorage.setItem(chave, ta.value.trim()) : localStorage.removeItem(chave); } catch (e) {}
        mk(); stx.textContent = "salvo"; setTimeout(function () { stx.textContent = ""; }, 1200);
      }, 350);
    });
    acende(ref);
  }

  /* ---------- MODO LANDING (TEME-Aprender): selo nos cards ---------- */
  function pintaTemeLanding() {
    document.querySelectorAll('a.mod[href]').forEach(function (a) {
      var href = (a.getAttribute("href") || "").toLowerCase();
      var ref = null;
      for (var r in IDX) { if (IDX[r].c.pagina && IDX[r].c.pagina.toLowerCase() === href) ref = r; }
      if (!ref || a.querySelector(".pal-lug")) return;
      var o = IDX[ref];
      var tag = document.createElement("span");
      tag.className = "pal-lug"; tag.style.marginLeft = "0"; tag.style.marginTop = "6px";
      var chave = "pal-ligpag::" + href;
      var tem = false; try { tem = !!(localStorage.getItem(chave) || "").trim(); } catch (e) {}
      if (tem) tag.classList.add("tem");
      tag.innerHTML = o.c.icone + " " + o.c.comodo + (tem ? " ✍️" : "");
      a.appendChild(tag);
    });
  }

  function ligar() {
    // documento estático (revisões TEME)
    var rp = refDaPagina();
    if (rp) { seloEcampoDoc(rp); return; }
    // app PHSLS: detecta pelo DOM (nav de módulos + #main) e observa mudanças
    if (PAGE === "phsls-interativo.html" && document.getElementById("main") && document.querySelector(".nav-mod")) {
      var main = document.getElementById("main");
      var obs = new MutationObserver(function () { setTimeout(pintaPhsls, 0); });
      obs.observe(main, { childList: true });
      setTimeout(pintaPhsls, 150);
      return;
    }
    // landing TEME
    if (PAGE === "teme-aprender.html") { setTimeout(pintaTemeLanding, 60); }

    wrap("renderDash", function () { apaga(); removeMoveis(); });
    wrap("openModule", function (n) {
      var ref = refDoModulo(n);
      if (ref) { acende(ref); selo(ref); trilhaMoveis(ref, n, -1); }
      etiquetaLicoes(n);
    });
    wrap("openLesson", function (n, li) {
      var ref = refDoModulo(n);
      if (!ref) return;
      acende(ref);
      var i = idxLicao(n, li);
      if (i !== null && i >= 0) { faixaLicao(ref, i); campoLig(ref, n, i); }
      trilhaMoveis(ref, n, i == null ? -1 : i);
    });
    // chegada por link do radar: #p-9 abre o módulo 9
    var m = /^#p-(\d+)$/.exec(location.hash || "");
    if (m && typeof window.openModule === "function") {
      setTimeout(function () { window.openModule(parseInt(m[1], 10)); }, 60);
    }
  }

  /* ---------- boot ---------- */
  fetch("/palacio.json").then(function (r) { return r.json(); }).then(function (j) {
    MAPA = j;
    MAPA.alas.forEach(function (ala) {
      comodosDe(ala).forEach(function (o) { IDX[o.c.ref] = o; });
    });
    montaRadar();
    ligar();
  }).catch(function () {});
})();
