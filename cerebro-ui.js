/* cerebro-ui.js — barra de status do ENGRAMA
 * Mostra login, pendências de sincronização e o que revisar hoje.
 * Depende de cerebro-db.js (carregue-o antes).
 */
(function () {
  if (window.__cerebroUI) return; window.__cerebroUI = 1;
  if (!window.cerebroDB) return;

  var CSS = `
  #eng-bar{position:fixed;right:14px;bottom:14px;z-index:9998;font-family:'IBM Plex Mono',ui-monospace,monospace;
    font-size:11.5px;display:flex;align-items:center;gap:8px;background:#141412;color:#e8e4da;
    padding:7px 12px;border-radius:22px;box-shadow:0 3px 14px rgba(0,0,0,.22);cursor:pointer;
    transition:.15s;border:1px solid #2e2e2b;user-select:none}
  #eng-bar:hover{background:#000;transform:translateY(-1px)}
  #eng-bar .dot{width:7px;height:7px;border-radius:50%;background:#6a6a62;flex:none}
  #eng-bar.on .dot{background:#4e8a6b;box-shadow:0 0 6px #4e8a6b}
  #eng-bar.pend .dot{background:#c0872e;box-shadow:0 0 6px #c0872e}
  #eng-bar b{color:#fff;font-weight:600}
  #eng-rev{background:#c0872e;color:#fff;border-radius:11px;padding:1px 7px;font-weight:700}
  #eng-pop{position:fixed;right:14px;bottom:56px;z-index:9999;width:290px;background:#fff;color:#1c1c1a;
    border:1px solid #e7e6e2;border-radius:13px;box-shadow:0 8px 30px rgba(0,0,0,.16);padding:15px;
    font-family:'Satoshi',system-ui,sans-serif;font-size:13px;display:none}
  #eng-pop.open{display:block}
  #eng-pop h4{margin:0 0 3px;font-size:15px;font-weight:800}
  #eng-pop .s{color:#57564e;font-size:11.5px;margin:0 0 11px;font-family:'IBM Plex Mono',monospace}
  #eng-pop .lin{display:flex;justify-content:space-between;padding:5px 0;border-bottom:1px solid #f0efec}
  #eng-pop .lin:last-of-type{border:0}
  #eng-pop .lin b{font-weight:700}
  #eng-pop .hoje{background:#fdf7e8;border:1px solid #eadfc2;border-radius:9px;padding:9px 11px;margin:10px 0}
  #eng-pop .hoje .n{font-size:26px;font-weight:900;line-height:1;color:#b3841f}
  #eng-pop .hoje .l{font-size:11.5px;color:#57564e;margin-top:2px}
  #eng-pop button{width:100%;font-family:inherit;font-size:13px;font-weight:700;padding:9px;border:0;
    border-radius:8px;background:#141412;color:#fff;cursor:pointer;margin-top:9px}
  #eng-pop button:hover{background:#000}
  #eng-pop button.g{background:#fff;color:#57564e;border:1px solid #e7e6e2}
  #eng-pop .tema{display:flex;justify-content:space-between;font-size:11.5px;padding:3px 0;color:#57564e}
  #eng-pop .tema b{color:#c2453a}
  @media print{#eng-bar,#eng-pop{display:none!important}}`;

  var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);

  var bar = document.createElement('div'); bar.id = 'eng-bar';
  var pop = document.createElement('div'); pop.id = 'eng-pop';
  document.body.appendChild(bar); document.body.appendChild(pop);

  function pinta() {
    var e = cerebroDB.estado();
    var rev = cerebroDB.paraRevisarHoje().length;
    bar.className = e.autenticado ? (e.pendentes ? 'pend' : 'on') : '';
    bar.innerHTML = '<span class="dot"></span><span>ENGRAMA</span>' +
      (rev ? '<span id="eng-rev">' + rev + '</span>' : '') +
      (e.autenticado ? '' : '<b>entrar</b>');

    var est = cerebroDB.estatisticas();
    var temas = Object.keys(est).sort(function (a, b) { return est[b].erros - est[a].erros; }).slice(0, 4);
    pop.innerHTML =
      '<h4>Cérebro</h4><div class="s">' +
        (e.autenticado ? 'sincronizando' : (e.ligado ? 'só neste aparelho' : 'Firebase não configurado')) +
      '</div>' +
      '<div class="hoje"><div class="n">' + rev + '</div><div class="l">para revisar hoje</div></div>' +
      '<div class="lin"><span>questões registradas</span><b>' + e.registros + '</b></div>' +
      '<div class="lin"><span>aguardando sincronizar</span><b>' + e.pendentes + '</b></div>' +
      (temas.length ? '<div style="margin-top:10px;font-size:11px;color:#a7a69f;font-family:\'IBM Plex Mono\',monospace">ONDE VOCÊ MAIS ERRA</div>' +
        temas.map(function (t) {
          return '<div class="tema"><span>' + t + '</span><b>' + est[t].erros + '</b></div>';
        }).join('') : '') +
      (e.autenticado
        ? '<button class="g" id="eng-sair">sair</button>'
        : (e.ligado ? '<button id="eng-entrar">entrar com Google</button>' : ''));

    var b1 = document.getElementById('eng-entrar'), b2 = document.getElementById('eng-sair');
    if (b1) b1.onclick = function () { cerebroDB.entrar().catch(function (x) { alert('Não consegui entrar: ' + x.message); }); };
    if (b2) b2.onclick = function () { cerebroDB.sair(); };
  }

  bar.onclick = function () { pop.classList.toggle('open'); pinta(); };
  document.addEventListener('click', function (e) {
    if (!pop.contains(e.target) && e.target !== bar && !bar.contains(e.target)) pop.classList.remove('open');
  });

  ['cerebro:auth', 'cerebro:sync', 'cerebro:atualizado'].forEach(function (ev) {
    window.addEventListener(ev, pinta);
  });
  pinta();
  setInterval(pinta, 30000);
})();
