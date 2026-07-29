/* theme.js — modo claro/escuro para todo o sistema.
   Auto: escuro se o aparelho está em dark mode OU se for noite (18h–6h).
   Botão 🌙/☀️ (canto inferior direito) para alternar; a escolha fica salva. */
(function () {
  if (window.__theme) return; window.__theme = 1;
  var KEY = "mde-theme";

  function autoMode() {
    try { if (window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches) return "dark"; } catch (e) {}
    var h; try { h = new Date().getHours(); } catch (e) { h = 12; }
    return (h >= 18 || h < 6) ? "dark" : "light";
  }
  function current() {
    var v = null; try { v = localStorage.getItem(KEY); } catch (e) {}
    return (v === "dark" || v === "light") ? v : autoMode();
  }

  var st = document.createElement("style");
  st.textContent =
    "html.mde-night{filter:invert(0.92) hue-rotate(180deg);background:#f6f6f4}" +
    "html.mde-night img,html.mde-night canvas,html.mde-night video,html.mde-night [data-noinvert]{filter:invert(1) hue-rotate(180deg)}" +
    "#mde-theme{position:fixed;right:150px;bottom:24px;z-index:2147483360;" +
    "font-family:'IBM Plex Mono','JetBrains Mono',monospace;font-size:14px;line-height:1;" +
    "background:rgba(255,255,255,.92);border:1px solid #e0d8c4;border-radius:99px;" +
    "padding:6px 10px;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.09)}" +
    "@media print{html.mde-night{filter:none!important}#mde-theme{display:none!important}}";
  document.head.appendChild(st);

  function apply(m) {
    document.documentElement.classList.toggle("mde-night", m === "dark");
    var b = document.getElementById("mde-theme");
    if (b) b.textContent = m === "dark" ? "☀️" : "🌙";
  }
  apply(current());

  function add() {
    if (!document.body || document.getElementById("mde-theme")) return;
    var b = document.createElement("button");
    b.id = "mde-theme"; b.type = "button";
    b.setAttribute("data-noinvert", "");
    b.title = "Alternar claro / escuro";
    b.textContent = current() === "dark" ? "☀️" : "🌙";
    b.onclick = function () {
      var now = document.documentElement.classList.contains("mde-night") ? "dark" : "light";
      var nx = now === "dark" ? "light" : "dark";
      try { localStorage.setItem(KEY, nx); } catch (e) {}
      apply(nx);
    };
    document.body.appendChild(b);
  }
  if (document.readyState !== "loading") add();
  else document.addEventListener("DOMContentLoaded", add);
})();
