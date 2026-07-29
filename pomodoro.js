/* pomodoro.js — cronômetro Pomodoro retrátil, canto inferior direito.
   Autossuficiente (injeta o próprio CSS). Persiste em localStorage e
   continua contando entre páginas (usa timestamp-alvo). Não colide com
   o FAB de notas (annotations.js), que fica em right:18px/bottom:18px:
   este fica logo acima. */
(function () {
  if (window.__pomo) return; window.__pomo = 1;

  var DUR = { foco: 25 * 60, curta: 5 * 60, longa: 15 * 60 };
  var ROT = { foco: "Foco", curta: "Pausa", longa: "Pausa longa" };
  var KEY = "pomo::v1";

  // estado persistido: modo, rodando, fimTs (ms), restante (s), ciclos, colapsado
  function load() {
    try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; }
  }
  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {}
  }
  var d0 = load();
  var S = {
    modo: d0.modo || "foco",
    rodando: !!d0.rodando,
    fimTs: d0.fimTs || 0,
    restante: typeof d0.restante === "number" ? d0.restante : DUR[d0.modo || "foco"],
    ciclos: d0.ciclos || 0,
    col: d0.col != null ? d0.col : true // começa retraído
  };

  // se estava rodando, recalcula a partir do relógio (sobreviveu à navegação)
  if (S.rodando && S.fimTs) {
    var rem = Math.round((S.fimTs - Date.now()) / 1000);
    if (rem <= 0) { S.rodando = false; S.restante = 0; } else { S.restante = rem; }
  }

  var CSS =
    '.pomo{position:fixed;right:18px;bottom:106px;z-index:2147483200;font-family:"DM Sans","Inter",system-ui,sans-serif;-webkit-user-select:none;user-select:none}' +
    '@media print{.pomo{display:none!important}}' +
    /* pílula retraída */
    '.pomo-pill{display:flex;align-items:center;gap:8px;background:#1c1c1a;color:#fff;border:none;cursor:pointer;' +
    'padding:9px 14px;border-radius:999px;box-shadow:0 4px 16px rgba(0,0,0,.22);font-size:13px;font-weight:600;transition:.15s}' +
    '.pomo-pill:hover{background:#2e2e2b}' +
    '.pomo-pill .pt{font-family:"IBM Plex Mono","JetBrains Mono",monospace;font-variant-numeric:tabular-nums;letter-spacing:.02em}' +
    '.pomo-pill .dot{width:8px;height:8px;border-radius:50%;background:#6e6e68}' +
    '.pomo-pill .dot.on{background:#c25646;animation:pomo-bl 1.6s ease-in-out infinite}' +
    '.pomo-pill.pausa .dot.on{background:#4e8a6b}' +
    '@keyframes pomo-bl{50%{opacity:.35}}' +
    /* painel aberto */
    '.pomo-card{width:214px;background:#fafaf8;border:1px solid #e7e6e2;border-radius:12px;box-shadow:0 10px 34px rgba(0,0,0,.20);overflow:hidden}' +
    '.pomo-hd{display:flex;align-items:center;justify-content:space-between;padding:9px 12px;background:#1c1c1a;color:#fff}' +
    '.pomo-hd b{font-size:12px;font-weight:600;letter-spacing:.02em}' +
    '.pomo-hd .x{background:none;border:none;color:#cfcec8;cursor:pointer;font-size:16px;line-height:1;padding:2px 4px}' +
    '.pomo-hd .x:hover{color:#fff}' +
    '.pomo-modes{display:flex;gap:0;border-bottom:1px solid #e7e6e2}' +
    '.pomo-modes button{flex:1;background:#f1f0ec;border:none;border-right:1px solid #e7e6e2;cursor:pointer;' +
    'font-family:"IBM Plex Mono",monospace;font-size:9.5px;letter-spacing:.06em;text-transform:uppercase;color:#6e6e68;padding:8px 2px}' +
    '.pomo-modes button:last-child{border-right:none}' +
    '.pomo-modes button.sel{background:#fff;color:#1c1c1a;box-shadow:inset 0 -2px 0 #c0872e}' +
    '.pomo-time{font-family:"IBM Plex Mono","JetBrains Mono",monospace;font-variant-numeric:tabular-nums;' +
    'font-size:46px;font-weight:500;text-align:center;color:#1c1c1a;padding:16px 0 4px;letter-spacing:.01em}' +
    '.pomo-time.pausa{color:#4e8a6b}' +
    '.pomo-sub{text-align:center;font-family:"IBM Plex Mono",monospace;font-size:9.5px;letter-spacing:.1em;' +
    'text-transform:uppercase;color:#9a9a93;margin-bottom:12px}' +
    '.pomo-btns{display:flex;gap:8px;padding:0 12px 12px}' +
    '.pomo-btns button{flex:1;border-radius:8px;cursor:pointer;font-size:13px;font-weight:600;padding:10px 0;border:1px solid #e7e6e2;background:#fff;color:#2e2e2b;transition:.15s}' +
    '.pomo-btns button:hover{border-color:#c0872e}' +
    '.pomo-btns .go{background:#c0872e;border-color:#c0872e;color:#fff}' +
    '.pomo-btns .go:hover{background:#b7801f}' +
    '.pomo-ft{display:flex;align-items:center;justify-content:center;gap:6px;padding:0 12px 12px;' +
    'font-size:12px;color:#57564e}' +
    '.pomo-ft .tom{letter-spacing:1px}' +
    '.pomo-ft .testar{margin-left:auto;background:none;border:none;cursor:pointer;font-size:14px;opacity:.55;padding:0 2px}' +
    '.pomo-ft .testar:hover{opacity:1}';

  var st = document.createElement("style"); st.textContent = CSS; document.head.appendChild(st);

  var wrap = document.createElement("div"); wrap.className = "pomo"; document.body.appendChild(wrap);

  function limpaTitulo() { document.title = document.title.replace(/^\(\d\d:\d\d\)\s/, ""); }
  function fmt(s) {
    s = Math.max(0, s | 0); var m = (s / 60) | 0, x = s % 60;
    return (m < 10 ? "0" : "") + m + ":" + (x < 10 ? "0" : "") + x;
  }
  function ehPausa() { return S.modo !== "foco"; }

  function render() {
    if (S.col) {
      wrap.innerHTML =
        '<button class="pomo-pill' + (ehPausa() ? " pausa" : "") + '" id="p-open" title="Pomodoro">' +
        '<span class="dot' + (S.rodando ? " on" : "") + '"></span>' +
        '<span>🍅</span><span class="pt" id="p-pt">' + fmt(S.restante) + '</span></button>';
      wrap.querySelector("#p-open").onclick = function () { S.col = false; save(); render(); };
      return;
    }
    wrap.innerHTML =
      '<div class="pomo-card">' +
      '<div class="pomo-hd"><b>🍅 Pomodoro</b><button class="x" id="p-min" title="Retrair">▾</button></div>' +
      '<div class="pomo-modes">' +
      '<button data-m="foco" class="' + (S.modo === "foco" ? "sel" : "") + '">Foco 25</button>' +
      '<button data-m="curta" class="' + (S.modo === "curta" ? "sel" : "") + '">Pausa 5</button>' +
      '<button data-m="longa" class="' + (S.modo === "longa" ? "sel" : "") + '">Longa 15</button>' +
      '</div>' +
      '<div class="pomo-time' + (ehPausa() ? " pausa" : "") + '" id="p-t">' + fmt(S.restante) + '</div>' +
      '<div class="pomo-sub">' + ROT[S.modo] + '</div>' +
      '<div class="pomo-btns">' +
      '<button class="go" id="p-go">' + (S.rodando ? "Pausar" : "Iniciar") + '</button>' +
      '<button id="p-rs">Zerar</button>' +
      '</div>' +
      '<div class="pomo-ft"><span class="tom" id="p-tom"></span><button class="testar" id="p-test" title="Testar som">🔔</button></div>' +
      '</div>';
    wrap.querySelector("#p-min").onclick = function () { S.col = true; save(); render(); };
    var bt = wrap.querySelector("#p-test"); if (bt) bt.onclick = beep;
    wrap.querySelectorAll(".pomo-modes button").forEach(function (b) {
      b.onclick = function () { trocaModo(b.getAttribute("data-m")); };
    });
    wrap.querySelector("#p-go").onclick = toggle;
    wrap.querySelector("#p-rs").onclick = zera;
    pintaTom();
  }
  function pintaTom() {
    var e = wrap.querySelector("#p-tom"); if (!e) return;
    e.textContent = S.ciclos > 0 ? ("Ciclos hoje: " + "🍅".repeat(Math.min(S.ciclos, 8)) + (S.ciclos > 8 ? " +" + (S.ciclos - 8) : "")) : "Nenhum ciclo ainda";
  }

  function trocaModo(m) {
    S.modo = m; S.rodando = false; S.fimTs = 0; S.restante = DUR[m]; save(); render();
  }
  function toggle() {
    if (S.rodando) { // pausar
      S.restante = Math.max(0, Math.round((S.fimTs - Date.now()) / 1000));
      S.rodando = false; S.fimTs = 0; limpaTitulo();
    } else { // iniciar
      if (S.restante <= 0) S.restante = DUR[S.modo];
      S.fimTs = Date.now() + S.restante * 1000; S.rodando = true;
    }
    save(); render();
  }
  function zera() { S.rodando = false; S.fimTs = 0; S.restante = DUR[S.modo]; limpaTitulo(); save(); render(); }

  function terminou() {
    var eraFoco = S.modo === "foco";
    if (eraFoco) { S.ciclos++; }
    S.rodando = false; S.fimTs = 0; limpaTitulo();
    beep();
    try {
      if (window.Notification && Notification.permission === "granted")
        new Notification(eraFoco ? "🍅 Foco concluído — hora da pausa" : "Pausa acabou — de volta ao foco");
    } catch (e) {}
    // sugere o próximo modo
    S.modo = eraFoco ? (S.ciclos % 4 === 0 ? "longa" : "curta") : "foco";
    S.restante = DUR[S.modo];
    save();
    if (S.col) { S.col = false; } // abre para o usuário ver que virou
    render();
  }

  // Toca o SEU som se existir; senão, cai no bip sintético.
  // Coloque o arquivo na raiz do site com um destes nomes (a 1ª que existir vence):
  var SONS = ["/pomodoro-alert.mp3", "/pomodoro-alert.ogg", "/pomodoro-alert.wav"];
  var somOk = null; // memoriza qual funcionou
  function beep() {
    var lista = somOk ? [somOk] : SONS.slice();
    (function tenta(i) {
      if (i >= lista.length) { beepSintetico(); return; }
      try {
        var a = new Audio(lista[i]); a.volume = 0.7;
        var p = a.play();
        if (p && p.then) p.then(function () { somOk = lista[i]; })
                          .catch(function () { tenta(i + 1); });
        else somOk = lista[i];
      } catch (e) { tenta(i + 1); }
    })(0);
  }
  function beepSintetico() {
    try {
      var Ac = window.AudioContext || window.webkitAudioContext; if (!Ac) return;
      var ac = new Ac(), t = ac.currentTime;
      [0, 0.18, 0.36].forEach(function (dt) {
        var o = ac.createOscillator(), g = ac.createGain();
        o.type = "sine"; o.frequency.value = 660; o.connect(g); g.connect(ac.destination);
        g.gain.setValueAtTime(0.0001, t + dt);
        g.gain.exponentialRampToValueAtTime(0.22, t + dt + 0.02);
        g.gain.exponentialRampToValueAtTime(0.0001, t + dt + 0.16);
        o.start(t + dt); o.stop(t + dt + 0.17);
      });
    } catch (e) {}
  }

  // tick
  setInterval(function () {
    if (!S.rodando) return;
    var rem = Math.round((S.fimTs - Date.now()) / 1000);
    if (rem <= 0) { S.restante = 0; paint(); terminou(); return; }
    S.restante = rem; paint();
  }, 250);

  var lastSave = 0;
  function paint() {
    var t = wrap.querySelector("#p-t"), pt = wrap.querySelector("#p-pt");
    if (t) t.textContent = fmt(S.restante);
    if (pt) pt.textContent = fmt(S.restante);
    // título da aba
    document.title = document.title.replace(/^\(\d\d:\d\d\)\s/, "");
    if (S.rodando) document.title = "(" + fmt(S.restante) + ") " + document.title;
    if (Date.now() - lastSave > 4000) { save(); lastSave = Date.now(); } // persiste de vez em quando
  }

  // pede permissão de notificação na 1ª interação de início
  var pediu = false;
  document.addEventListener("click", function (e) {
    if (pediu) return;
    if (e.target && (e.target.id === "p-go")) {
      pediu = true;
      try { if (window.Notification && Notification.permission === "default") Notification.requestPermission(); } catch (x) {}
    }
  }, true);

  render();
  if (S.rodando) paint();
})();
