/* ref-credit.js — selo lateral com os autores/livros de referência da seção.
   Autossuficiente (injeta o próprio CSS). Escolhe a lista pelo nome do arquivo.
   Cardiopulmonar (Modulo-*) → McArdle, Katch, Wasserman, Ellestad, ACSM.
   Ortopedia (BK-*) → Brukner & Khan. */
(function () {
  "use strict";
  if (window.__refCredit) return;
  window.__refCredit = true;

  var file = location.pathname.split("/").pop() || "";
  var SETS = {
    cardio: {
      titulo: "Livros de referência",
      itens: [
        ["McArdle, Katch &amp; Katch", "Fisiologia do Exercício"],
        ["Wasserman et al.", "Exercise Testing & Interpretation"],
        ["Ellestad", "Stress Testing"],
        ["ACSM", "Diretrizes de prescrição"]
      ]
    },
    ortho: {
      titulo: "Livro de referência",
      itens: [
        ["Brukner &amp; Khan", "Clinical Sports Medicine"]
      ]
    },
    phsls: {
      titulo: "Autores de referência",
      itens: [
        ["Dr. Gustavo Torres", "Bases do APH esportivo"],
        ["Dr. Fernando Hess", "Concussão"],
        ["Dr. Hassan Yassine", "Ambientes extremos · Afogamento"]
      ]
    }
  };

  var set = null;
  if (/^Modulo-\d+-(Bases-APH|Concussao|Ambientes-Extremos|Afogamento)/i.test(file)) set = SETS.phsls;
  else if (/^Modulo-/i.test(file)) set = SETS.cardio;
  else if (/^BK-/i.test(file)) set = SETS.ortho;
  if (!set) return;

  var css = '' +
  '#refcredit{position:fixed;left:14px;top:96px;z-index:2147481000;width:158px;' +
    'font-family:"Inter","DM Sans",system-ui,sans-serif;background:rgba(250,246,238,.92);' +
    'border:1px solid #e6dcc8;border-left:3px solid #b08d57;border-radius:6px;' +
    'box-shadow:0 3px 12px rgba(0,0,0,.10);padding:11px 12px 12px;backdrop-filter:blur(3px)}' +
  '#refcredit .rc-h{font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;color:#b08d57;' +
    'font-weight:700;margin-bottom:8px;display:flex;align-items:center;gap:5px}' +
  '#refcredit .rc-x{margin-left:auto;cursor:pointer;color:#bcae92;font-size:13px;line-height:1}' +
  '#refcredit .rc-i{margin-bottom:7px}' +
  '#refcredit .rc-a{font-size:12px;font-weight:600;color:#2b2b2b;line-height:1.25}' +
  '#refcredit .rc-w{font-size:10px;color:#8a7f6b;line-height:1.3;font-style:italic}' +
  '#refcredit .rc-i:last-child{margin-bottom:0}' +
  '@media print{#refcredit{display:none!important}}' +
  '@media (max-width:1180px){#refcredit{display:none!important}}';
  var st = document.createElement("style");
  st.textContent = css;
  document.head.appendChild(st);

  function build() {
    var box = document.createElement("aside");
    box.id = "refcredit";
    var h = '<div class="rc-h">📚 ' + set.titulo + '<span class="rc-x" title="ocultar">×</span></div>';
    var body = set.itens.map(function (it) {
      return '<div class="rc-i"><div class="rc-a">' + it[0] + '</div><div class="rc-w">' + it[1] + '</div></div>';
    }).join("");
    box.innerHTML = h + body;
    document.body.appendChild(box);
    box.querySelector(".rc-x").onclick = function () { box.remove(); };
  }

  if (document.body) build();
  else document.addEventListener("DOMContentLoaded", build);
})();
