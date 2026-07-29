/* ask.js — "Pergunte ao material": ícone flutuante 💬 que abre uma caixa de pergunta.
   Envia a pergunta para /api/ask (RAG sobre os resumos) e mostra a resposta + fontes.
   Injetado em todas as páginas. Some no print. */
(function () {
  if (window.__ask) return; window.__ask = 1;

  var st = document.createElement('style');
  st.textContent =
    "#mde-ask-btn{position:fixed;right:208px;bottom:24px;z-index:2147483360;width:auto;" +
    "font-family:'IBM Plex Mono','JetBrains Mono',monospace;font-size:13px;line-height:1;" +
    "background:#3b5bdb;color:#fff;border:none;border-radius:99px;padding:9px 14px;cursor:pointer;" +
    "box-shadow:0 2px 10px rgba(0,0,0,.18)}" +
    "#mde-ask-btn:hover{background:#2f49b0}" +
    "#mde-ask-panel{position:fixed;right:20px;bottom:70px;z-index:2147483361;width:min(420px,92vw);" +
    "max-height:74vh;display:none;flex-direction:column;background:#fff;border:1px solid #e0d8c4;" +
    "border-radius:14px;box-shadow:0 8px 40px rgba(0,0,0,.22);overflow:hidden;" +
    "font-family:'Inter','DM Sans',system-ui,sans-serif}" +
    "#mde-ask-panel.on{display:flex}" +
    "#mde-ask-head{display:flex;align-items:center;gap:8px;padding:12px 14px;border-bottom:1px solid #eee;" +
    "font-weight:600;font-size:14px;color:#1c1c1a}" +
    "#mde-ask-head .x{margin-left:auto;cursor:pointer;color:#999;font-size:18px;border:none;background:none}" +
    "#mde-ask-body{padding:12px 14px;overflow-y:auto;flex:1}" +
    "#mde-ask-a{font-size:14px;line-height:1.6;color:#2e2e2b;white-space:pre-wrap}" +
    "#mde-ask-src{margin-top:10px;display:flex;flex-wrap:wrap;gap:6px}" +
    "#mde-ask-src a{font-family:'IBM Plex Mono',monospace;font-size:10.5px;color:#3b5bdb;text-decoration:none;" +
    "background:#eef0fc;border:1px solid #d7ddf7;border-radius:20px;padding:3px 9px}" +
    "#mde-ask-foot{display:flex;gap:8px;padding:10px 12px;border-top:1px solid #eee;background:#faf9f6}" +
    "#mde-ask-in{flex:1;border:1px solid #ddd;border-radius:9px;padding:9px 11px;font-size:14px;" +
    "font-family:inherit;resize:none;outline:none}" +
    "#mde-ask-go{border:none;background:#3b5bdb;color:#fff;border-radius:9px;padding:0 15px;cursor:pointer;font-weight:600}" +
    "#mde-ask-go:disabled{opacity:.5;cursor:not-allowed}" +
    "#mde-ask-hint{font-size:11.5px;color:#9a9a93;margin:0 0 8px}" +
    "@media print{#mde-ask-btn,#mde-ask-panel{display:none!important}}";
  document.head.appendChild(st);

  function build() {
    if (!document.body || document.getElementById('mde-ask-btn')) return;

    var btn = document.createElement('button');
    btn.id = 'mde-ask-btn'; btn.type = 'button'; btn.setAttribute('data-noinvert', '');
    btn.innerHTML = '💬 Perguntar';
    document.body.appendChild(btn);

    var panel = document.createElement('div');
    panel.id = 'mde-ask-panel';
    panel.innerHTML =
      '<div id="mde-ask-head">💬 Pergunte ao material<button class="x" title="Fechar">&times;</button></div>' +
      '<div id="mde-ask-body"><p id="mde-ask-hint">Responde com base nos seus resumos (módulos, Brukner &amp; Khan, revisões TEME) e cita a fonte. Ex.: <em>o que é VD/VT?</em></p><div id="mde-ask-a"></div><div id="mde-ask-src"></div></div>' +
      '<div id="mde-ask-foot"><textarea id="mde-ask-in" rows="1" placeholder="Digite sua pergunta…"></textarea><button id="mde-ask-go">Enviar</button></div>';
    document.body.appendChild(panel);

    var inp = panel.querySelector('#mde-ask-in');
    var go = panel.querySelector('#mde-ask-go');
    var ans = panel.querySelector('#mde-ask-a');
    var src = panel.querySelector('#mde-ask-src');

    function open() { panel.classList.add('on'); setTimeout(function () { inp.focus(); }, 50); }
    function close() { panel.classList.remove('on'); }
    btn.onclick = function () { panel.classList.contains('on') ? close() : open(); };
    panel.querySelector('.x').onclick = close;

    function ask() {
      var q = inp.value.trim();
      if (!q) return;
      go.disabled = true; ans.textContent = 'Pensando…'; src.innerHTML = '';
      fetch('/api/ask', {
        method: 'POST', credentials: 'same-origin',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ q: q })
      }).then(function (r) { return r.json(); }).then(function (j) {
        go.disabled = false;
        if (j.denied) { ans.textContent = 'Sessão expirada — recarregue a página e entre de novo.'; return; }
        ans.textContent = j.answer || 'Sem resposta.';
        src.innerHTML = '';
        (j.sources || []).forEach(function (s) {
          var a = document.createElement('a');
          a.href = s.url; a.target = '_blank'; a.rel = 'noopener'; a.textContent = '📄 ' + s.src;
          src.appendChild(a);
        });
      }).catch(function () { go.disabled = false; ans.textContent = 'Erro de conexão. Tente de novo.'; });
    }
    go.onclick = ask;
    inp.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); ask(); }
    });
  }

  if (document.readyState !== 'loading') build();
  else document.addEventListener('DOMContentLoaded', build);
})();
