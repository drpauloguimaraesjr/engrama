/* annotations.js — camada de post-its / anotações para todo o sistema
   Autossuficiente: injeta seu próprio CSS. Salva local (localStorage) por página.
   Exporta/importa todas as notas do sistema num único arquivo JSON.
   Funciona em qualquer página (Clareza ou Documento Ilustrado). */
(function () {
  "use strict";
  if (window.__anotLoaded) return;
  window.__anotLoaded = true;

  var PREFIX = "anot::";
  var KEY = PREFIX + location.pathname.replace(/index\.html$/, "");
  var COLORS = { amarelo: "#fff3b0", azul: "#cfe3ff", rosa: "#ffd6e0", verde: "#d3f0d8" };
  var notes = [];
  var visible = true;
  var saveTimer = null;

  /* ---------- estilos ---------- */
  var css = '' +
  '.anot-fab{position:fixed;right:18px;bottom:18px;z-index:2147483000;display:flex;flex-direction:column;gap:8px;align-items:flex-end;font-family:"DM Sans","Inter",system-ui,sans-serif}' +
  '.anot-fab button{border:none;cursor:pointer;border-radius:999px;box-shadow:0 3px 10px rgba(0,0,0,.18);font-size:13px;font-weight:600;padding:9px 14px;background:#3b5bdb;color:#fff;transition:transform .1s}' +
  '.anot-fab button:hover{transform:translateY(-1px)}' +
  '.anot-fab .anot-mini{width:40px;height:40px;padding:0;font-size:16px;background:#2b2b2b}' +
  '.anot-menu{display:none;flex-direction:column;gap:6px;align-items:flex-end}' +
  '.anot-menu.open{display:flex}' +
  '.anot-menu button{background:#fff;color:#2b2b2b;border:1px solid #e3e3dd;font-size:12px;padding:7px 12px}' +
  '.anot-note{position:absolute;z-index:2147482000;width:210px;min-height:96px;background:#fff3b0;border-radius:6px;' +
    'box-shadow:0 4px 14px rgba(0,0,0,.18);font-family:"DM Sans","Inter",system-ui,sans-serif;display:flex;flex-direction:column;' +
    'transform:rotate(-.5deg)}' +
  '.anot-note .anot-bar{display:flex;align-items:center;gap:4px;padding:5px 6px;cursor:grab;border-bottom:1px solid rgba(0,0,0,.08)}' +
  '.anot-note .anot-bar:active{cursor:grabbing}' +
  '.anot-dot{width:13px;height:13px;border-radius:50%;border:1px solid rgba(0,0,0,.2);cursor:pointer}' +
  '.anot-grow{flex:1}' +
  '.anot-resize{position:absolute;right:0;bottom:0;width:0;height:0;cursor:nwse-resize;z-index:3;' +
    'border-style:solid;border-width:0 0 22px 22px;border-color:transparent transparent rgba(0,0,0,.3) transparent;' +
    'border-bottom-right-radius:6px;transition:border-color .12s}' +
  '.anot-resize:hover{border-color:transparent transparent rgba(0,0,0,.6) transparent}' +
  '.anot-x{cursor:pointer;font-size:15px;line-height:1;color:#7a2e2e;padding:0 4px;font-weight:700}' +
  '.anot-note textarea{border:none;background:transparent;resize:none;flex:1;padding:8px;font-size:12.5px;line-height:1.45;' +
    'color:#2b2b2b;font-family:inherit;outline:none;min-height:64px}' +
  '.anot-note .anot-loc{font-size:9.5px;color:rgba(0,0,0,.45);padding:0 8px 6px;font-style:italic}' +
  '.anot-hidden .anot-note{display:none}' +
  '@media print{.anot-fab{display:none!important}.anot-note{box-shadow:none;transform:none;border:1px solid #ccc;break-inside:avoid}.anot-note .anot-bar,.anot-note .anot-x,.anot-dot,.anot-resize{display:none}.anot-note textarea{color:#000}}';
  var st = document.createElement("style");
  st.textContent = css;
  document.head.appendChild(st);

  /* ---------- persistência ---------- */
  function load() {
    try { notes = JSON.parse(localStorage.getItem(KEY) || "[]"); }
    catch (e) { notes = []; }
    if (!Array.isArray(notes)) notes = [];
  }
  function save() {
    clearTimeout(saveTimer);
    saveTimer = setTimeout(function () {
      try { localStorage.setItem(KEY, JSON.stringify(notes)); } catch (e) {}
    }, 250);
  }
  function uid() { return "n" + (notes.length + 1) + "_" + Math.floor(performance.now()); }

  function nearestHeading(y) {
    var hs = document.querySelectorAll("h1,h2,h3,.sec-title,.q, .card .k");
    var best = "", bd = Infinity;
    for (var i = 0; i < hs.length; i++) {
      var r = hs[i].getBoundingClientRect();
      var ay = r.top + window.scrollY;
      var d = Math.abs(ay - y);
      if (ay <= y + 40 && d < bd) { bd = d; best = (hs[i].textContent || "").trim().slice(0, 60); }
    }
    return best;
  }

  /* ---------- render ---------- */
  var layer = document.createElement("div");
  layer.id = "anot-layer";
  document.body.appendChild(layer);

  function renderNote(n) {
    var el = document.createElement("div");
    el.className = "anot-note";
    el.style.left = n.x + "px";
    el.style.top = n.y + "px";
    el.style.background = COLORS[n.color] || COLORS.amarelo;
    if (n.w) el.style.width = n.w + "px";
    if (n.h) el.style.height = n.h + "px";

    var bar = document.createElement("div");
    bar.className = "anot-bar";
    Object.keys(COLORS).forEach(function (c) {
      var d = document.createElement("span");
      d.className = "anot-dot";
      d.style.background = COLORS[c];
      d.title = c;
      d.onclick = function (ev) { ev.stopPropagation(); n.color = c; el.style.background = COLORS[c]; save(); };
      bar.appendChild(d);
    });
    var grow = document.createElement("span"); grow.className = "anot-grow"; bar.appendChild(grow);
    var x = document.createElement("span");
    x.className = "anot-x"; x.textContent = "×"; x.title = "apagar";
    x.onclick = function () {
      if (!confirm("Apagar esta nota?")) return;
      notes = notes.filter(function (m) { return m.id !== n.id; });
      el.remove(); save();
    };
    bar.appendChild(x);

    var ta = document.createElement("textarea");
    ta.value = n.text || "";
    ta.placeholder = "escreva aqui…";
    ta.oninput = function () { n.text = ta.value; save(); };

    var loc = document.createElement("div");
    loc.className = "anot-loc";
    loc.textContent = n.loc ? "↪ " + n.loc : "";

    el.appendChild(bar); el.appendChild(ta); if (n.loc) el.appendChild(loc);
    layer.appendChild(el);

    /* arrastar */
    var dragging = false, ox = 0, oy = 0;
    bar.addEventListener("mousedown", function (e) {
      if (e.target.classList.contains("anot-dot") || e.target.classList.contains("anot-x")) return;
      dragging = true; ox = e.clientX - el.offsetLeft; oy = e.clientY - el.offsetTop;
      e.preventDefault();
    });
    document.addEventListener("mousemove", function (e) {
      if (!dragging) return;
      n.x = Math.max(4, e.clientX - ox); n.y = Math.max(4, e.clientY - oy);
      el.style.left = n.x + "px"; el.style.top = n.y + "px";
    });
    document.addEventListener("mouseup", function () { if (dragging) { dragging = false; save(); } });

    /* redimensionar */
    var rz = document.createElement("span");
    rz.className = "anot-resize"; rz.title = "arraste para redimensionar";
    el.appendChild(rz);
    var sizing = false, sx = 0, sy = 0, sw = 0, sh = 0;
    rz.addEventListener("mousedown", function (e) {
      sizing = true;
      sx = e.clientX; sy = e.clientY;
      sw = el.offsetWidth; sh = el.offsetHeight;
      e.preventDefault(); e.stopPropagation();
    });
    document.addEventListener("mousemove", function (e) {
      if (!sizing) return;
      n.w = Math.max(140, sw + (e.clientX - sx));
      n.h = Math.max(90, sh + (e.clientY - sy));
      el.style.width = n.w + "px"; el.style.height = n.h + "px";
    });
    document.addEventListener("mouseup", function () { if (sizing) { sizing = false; save(); } });
    return el;
  }

  function renderAll() { layer.innerHTML = ""; notes.forEach(renderNote); }

  function addNote() {
    var y = window.scrollY + window.innerHeight / 3;
    var contentRight = Math.min(document.documentElement.scrollWidth, window.innerWidth) - 232;
    var n = { id: uid(), text: "", x: Math.max(12, contentRight), y: Math.round(y), color: "amarelo", loc: nearestHeading(y) };
    notes.push(n);
    var el = renderNote(n);
    var ta = el.querySelector("textarea"); if (ta) ta.focus();
    save();
  }

  /* ---------- exportar / importar (todo o sistema) ---------- */
  function exportAll() {
    var dump = { _tipo: "anotacoes-medicina-esporte", exportadoEm: new Date().toISOString(), paginas: {} };
    for (var i = 0; i < localStorage.length; i++) {
      var k = localStorage.key(i);
      if (k && k.indexOf(PREFIX) === 0) dump.paginas[k] = JSON.parse(localStorage.getItem(k) || "[]");
    }
    var blob = new Blob([JSON.stringify(dump, null, 2)], { type: "application/json" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "minhas-anotacoes.json";
    a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
  }
  function importAll() {
    var inp = document.createElement("input");
    inp.type = "file"; inp.accept = "application/json,.json";
    inp.onchange = function () {
      var f = inp.files[0]; if (!f) return;
      var rd = new FileReader();
      rd.onload = function () {
        try {
          var data = JSON.parse(rd.result);
          var pages = data.paginas || data;
          var count = 0;
          Object.keys(pages).forEach(function (k) {
            if (k.indexOf(PREFIX) !== 0) return;
            var incoming = pages[k] || [];
            var existing = [];
            try { existing = JSON.parse(localStorage.getItem(k) || "[]"); } catch (e) {}
            var ids = {}; existing.forEach(function (m) { ids[m.id] = 1; });
            incoming.forEach(function (m) { if (!ids[m.id]) { existing.push(m); count++; } });
            localStorage.setItem(k, JSON.stringify(existing));
          });
          alert(count + " nota(s) importada(s). Recarregando a página.");
          location.reload();
        } catch (e) { alert("Arquivo inválido."); }
      };
      rd.readAsText(f);
    };
    inp.click();
  }

  function toggleVisible() {
    visible = !visible;
    document.body.classList.toggle("anot-hidden", !visible);
  }

  /* ---------- FAB ---------- */
  var fab = document.createElement("div");
  fab.className = "anot-fab";
  var menu = document.createElement("div");
  menu.className = "anot-menu";
  function mkBtn(label, fn) { var b = document.createElement("button"); b.textContent = label; b.onclick = fn; return b; }
  menu.appendChild(mkBtn("👁  Mostrar / ocultar", toggleVisible));
  menu.appendChild(mkBtn("🖨  Imprimir / PDF", function () { window.print(); }));
  menu.appendChild(mkBtn("⬇  Exportar notas", exportAll));
  menu.appendChild(mkBtn("⬆  Importar notas", importAll));
  var main = document.createElement("button");
  main.innerHTML = "＋ Nota";
  main.onclick = addNote;
  var toggle = document.createElement("button");
  toggle.className = "anot-mini"; toggle.innerHTML = "⋯"; toggle.title = "opções de anotação";
  toggle.onclick = function () { menu.classList.toggle("open"); };
  fab.appendChild(menu); fab.appendChild(main); fab.appendChild(toggle);
  document.body.appendChild(fab);

  /* ---------- init ---------- */
  load();
  renderAll();
})();
