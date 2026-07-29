/* logout.js — botão "Sair" discreto em todas as páginas (encerra a sessão via /api/logout). */
(function () {
  if (window.__logout) return; window.__logout = 1;
  var st = document.createElement("style");
  st.textContent =
    '.mde-sair{position:fixed;right:92px;bottom:24px;z-index:2147483350;' +
    'font-family:"IBM Plex Mono","JetBrains Mono",monospace;font-size:10px;letter-spacing:.08em;' +
    'text-transform:uppercase;color:#8a7f6b;background:rgba(255,255,255,.92);border:1px solid #e0d8c4;' +
    'border-radius:99px;padding:6px 12px;text-decoration:none;box-shadow:0 2px 8px rgba(0,0,0,.09)}' +
    '.mde-sair:hover{color:#c25646;border-color:#c25646}' +
    '@media print{.mde-sair{display:none!important}}';
  document.head.appendChild(st);
  function add() {
    if (!document.body || document.querySelector(".mde-sair")) return;
    var a = document.createElement("a");
    a.href = "/api/logout"; a.className = "mde-sair";
    a.textContent = "⎋ Sair"; a.title = "Encerrar sessão";
    a.addEventListener("click", function (ev) {
      ev.preventDefault();
      // Ao sair, apaga a cópia LOCAL dos microtextos do palácio (estão na nuvem → voltam no relogin).
      try {
        var rm = [];
        for (var i = 0; i < localStorage.length; i++) {
          var k = localStorage.key(i);
          if (/^pal-(lig|ligpag|ligmod)::/.test(k) || k === "pal::snap2" || k === "pal::ts2" || k === "pal::role") rm.push(k);
        }
        rm.forEach(function (x) { localStorage.removeItem(x); });
      } catch (e) {}
      location.href = "/api/logout";
    });
    document.body.appendChild(a);
  }
  if (document.readyState !== "loading") add();
  else document.addEventListener("DOMContentLoaded", add);
})();
