/* guestui.js — ajustes de interface só para o CONVIDADO (cookie mde_role=guest).
   Esconde as abas "Palácio" e "Arquivos" da navegação e bloqueia o acesso direto
   a essas páginas. O dono (mde_role=owner ou sem cookie) não é afetado. */
(function () {
  if (!/(?:^|;\s*)mde_role=guest/.test(document.cookie)) return;

  var OCULTAR = /(?:^|\/)(palacio|arquivos|baixar-pdfs)\.html/i;

  // acesso direto por URL a Palácio/Arquivos/Baixar-PDFs → volta para a Central
  var page = (location.pathname.split("/").pop() || "").toLowerCase();
  if (page === "palacio.html" || page === "arquivos.html" || page === "baixar-pdfs.html") {
    location.replace("/index.html");
    return;
  }

  function esconder() {
    var links = document.querySelectorAll("a[href]");
    for (var i = 0; i < links.length; i++) {
      var h = links[i].getAttribute("href") || "";
      if (OCULTAR.test(h)) links[i].style.display = "none";
    }
  }
  if (document.readyState !== "loading") esconder();
  else document.addEventListener("DOMContentLoaded", esconder);
})();
