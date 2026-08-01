/* guestui.js — ajustes de interface só para o CONVIDADO (cookie mde_role=guest).
   Esconde da navegação e bloqueia o acesso direto às páginas privadas.
   O dono (mde_role=owner ou sem cookie) não é afetado.

   Consciência é a mais sensível: guarda o destilado de consultas reais.
   Fica fora do alcance do convidado por página E por link. */
(function () {
  if (!/(?:^|;\s*)mde_role=guest/.test(document.cookie)) return;

  var PRIVADAS = ["palacio.html", "arquivos.html", "baixar-pdfs.html", "consciencia.html"];
  var OCULTAR = /(?:^|\/)(palacio|arquivos|baixar-pdfs|consciencia)\.html/i;

  // acesso direto por URL a uma página privada → volta para a raiz
  var page = (location.pathname.split("/").pop() || "").toLowerCase();
  if (PRIVADAS.indexOf(page) >= 0) {
    location.replace("/index.html");
    return;
  }

  function esconder() {
    var links = document.querySelectorAll("a[href]");
    for (var i = 0; i < links.length; i++) {
      var h = links[i].getAttribute("href") || "";
      if (OCULTAR.test(h)) {
        // esconde o cartão inteiro da raiz, não só o link
        var alvo = links[i].closest(".raiz") || links[i];
        alvo.style.display = "none";
      }
    }
  }
  if (document.readyState !== "loading") esconder();
  else document.addEventListener("DOMContentLoaded", esconder);
})();
