/* keynav.js — navegação por teclado nos guias de estudo.
   →  marcar como lida / avançar lição
   ←  lição anterior / índice do módulo
   ↑ ↓ rolagem de página
   Não age enquanto você digita (nota, quiz) nem com Ctrl/Alt/Cmd/Shift. */
(function () {
  "use strict";
  if (window.__keynav) return;
  window.__keynav = true;

  function isTyping() {
    var a = document.activeElement;
    if (!a) return false;
    var t = a.tagName;
    return t === "INPUT" || t === "TEXTAREA" || t === "SELECT" || a.isContentEditable;
  }
  function usable(el) { return el && el.offsetParent !== null; }
  function byId(id) { var e = document.getElementById(id); return usable(e) ? e : null; }
  function byText(res) {
    var all = document.querySelectorAll("button, a.mini-btn, .mini-btn");
    for (var i = 0; i < all.length; i++) {
      var e = all[i];
      if (!usable(e)) continue;
      var txt = (e.textContent || "").trim();
      for (var j = 0; j < res.length; j++) { if (res[j].test(txt)) return e; }
    }
    return null;
  }
  // botões do rodapé do leitor de lição (.reader-nav), presente em todos os guias
  function readerBtns() {
    var nav = document.querySelector(".reader-nav");
    return nav ? [].slice.call(nav.querySelectorAll("button")).filter(usable) : [];
  }
  function hasClass(el, c) { return (" " + (el.className || "") + " ").indexOf(" " + c + " ") > -1; }
  function goNext() {
    // 1) guia Cardiopulmonar/TEME: id fixo
    var b = byId("next-l");
    // 2) guia Ortopedia e afins: botão de avançar dentro do reader-nav (classe "p" / seta → / concluir)
    if (!b) {
      var rb = readerBtns();
      for (var i = 0; i < rb.length; i++) {
        var t = (rb[i].textContent || "").trim();
        if (hasClass(rb[i], "p") || /→|marcar como lida|concluir|continuar|ir ao checkpoint/i.test(t)) { b = rb[i]; break; }
      }
    }
    // 3) fallback por texto (fora do reader-nav)
    if (!b) b = byText([/marcar como lida/i, /^continuar\b/i, /ir ao checkpoint/i]);
    if (b) { b.click(); return true; }
    return false;
  }
  function goPrev() {
    var b = byId("prev-l") || byId("to-mod");
    if (!b) {
      // Ortopedia: botão de voltar dentro do reader-nav (classe rbtn SEM "p", texto começa com ←)
      var rb = readerBtns();
      for (var i = 0; i < rb.length; i++) {
        var t = (rb[i].textContent || "").trim();
        if (!hasClass(rb[i], "p") && (hasClass(rb[i], "rbtn") || t.charAt(0) === "←")) { b = rb[i]; break; }
      }
    }
    if (!b) b = byText([/anterior/i, /índice do módulo/i]);
    if (b) { b.click(); return true; }
    return false;
  }
  function pageScroll(dir) {
    var step = Math.round(window.innerHeight * 0.72) * dir;
    try { window.scrollBy({ top: step, behavior: "smooth" }); }
    catch (e) { window.scrollBy(0, step); }
  }

  document.addEventListener("keydown", function (e) {
    if (e.ctrlKey || e.altKey || e.metaKey || e.shiftKey) return;
    if (isTyping()) return;
    switch (e.key) {
      case "ArrowRight": if (goNext()) e.preventDefault(); break;
      case "ArrowLeft":  if (goPrev()) e.preventDefault(); break;
      case "ArrowDown":  pageScroll(1); e.preventDefault(); break;
      case "ArrowUp":    pageScroll(-1); e.preventDefault(); break;
    }
  }, false);
})();
