/* pagehead.js — cabeçalho contextual dos guias.
   No painel de módulos mantém o título padrão ("Aprenda módulo por módulo").
   Dentro de um módulo  -> mostra o nome e o subtítulo do módulo.
   Dentro de uma lição  -> mostra o nome do módulo e o da lição.
   Funciona envolvendo (sem reescrever) as funções globais do guia. */
(function () {
  "use strict";
  if (window.__pagehead) return;
  window.__pagehead = true;

  function q(sel) { return document.querySelector(sel); }
  var h1 = q("h1.page") || q(".hero h1");
  var sub = q("p.page-sub") || q(".hero .sub");
  if (!h1) return;

  var DEF_T = (h1.textContent || "").trim();
  var DEF_S = sub ? (sub.textContent || "").trim() : "";

  function set(t, s) {
    h1.textContent = t;
    if (sub) sub.textContent = (s == null ? "" : s);
  }
  function reset() { set(DEF_T, DEF_S); }

  function mod(n) {
    try {
      if (typeof CONTENT === "undefined" || !CONTENT.filter) return null;
      return CONTENT.filter(function (x) { return x.n === n; })[0] || null;
    } catch (e) { return null; }
  }
  function lessonOf(m, li) {
    if (!m || !m.lessons) return null;
    if (typeof li === "number") return m.lessons[li] || null;      // guia Cardiopulmonar (índice)
    return m.lessons.filter(function (x) { return x.id === li; })[0] || null; // Ortopedia (id)
  }
  // envolve uma função global preservando o comportamento original
  function wrap(name, after) {
    var f = window[name];
    if (typeof f !== "function") return;
    window[name] = function () {
      var r = f.apply(this, arguments);
      try { after.apply(null, arguments); } catch (e) {}
      return r;
    };
  }

  wrap("renderDash", function () { reset(); });
  wrap("openModule", function (n) {
    var m = mod(n);
    if (m) set(m.title, m.subtitle || "");
  });
  wrap("openLesson", function (n, li) {
    var m = mod(n);
    if (!m) return;
    var l = lessonOf(m, li);
    set(m.title, l ? (l.title || m.subtitle || "") : (m.subtitle || ""));
  });
  wrap("openCheckpoint", function (n) {
    var m = mod(n);
    if (m) set(m.title, "Checkpoint do módulo");
  });

  // trocar de aba (Trilha/Flashcards/Quiz/Ferramentas) volta ao título padrão
  document.addEventListener("click", function (e) {
    var t = e.target;
    while (t && t !== document.body) {
      if (t.classList && t.classList.contains("tab")) { setTimeout(reset, 0); return; }
      t = t.parentElement;
    }
  }, false);
})();
