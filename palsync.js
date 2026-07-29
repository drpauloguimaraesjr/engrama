/* palsync.js — sincroniza as histórias do Palácio entre dispositivos (Vercel KV).
   v2 (2026-07-18): À PROVA DE PERDA. Nunca sobe nem aplica valor vazio, então um
   campo jamais é apagado pela sincronização. Merge por campo, last-write-wins pelo t.
   (A v1 tinha "tombstones" de deleção que, numa corrida entre abas/aparelhos,
   sobrescreviam texto com vazio — removido.) */
(function () {
  if (window.__palsync) return; window.__palsync = 1;

  // Cada usuário (dono/convidado) sincroniza o SEU cofre — o servidor isola por token.
  var API = "/api/palace";
  var RE = /^pal-(lig|ligpag|ligmod)::/;
  // chaves v2: reset proposital após a correção — força cada aparelho a reenviar
  // o conteúdo atual com carimbo novo, curando os vazios que ficaram na nuvem.
  var TSKEY = "pal::ts2", SNAPKEY = "pal::snap2";

  function load(k) { try { return JSON.parse(localStorage.getItem(k)) || {}; } catch (e) { return {}; } }
  function save(k, o) { try { localStorage.setItem(k, JSON.stringify(o)); } catch (e) {} }
  function agora() { return Date.now(); }

  // Isolamento por usuário: se o MESMO navegador trocar de dono↔convidado,
  // limpa o local (microtextos) para não misturar os cofres. O conteúdo real
  // fica na nuvem (cada um no seu), então nada se perde — só é rebaixado ao cofre certo.
  (function guardaPapel() {
    try {
      var papel = /(?:^|;\s*)mde_role=guest/.test(document.cookie) ? "guest" : "owner";
      var salvo = localStorage.getItem("pal::role");
      if (salvo && salvo !== papel) {
        var rm = [];
        for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (RE.test(k)) rm.push(k); }
        rm.forEach(function (x) { localStorage.removeItem(x); });
        localStorage.removeItem(SNAPKEY); localStorage.removeItem(TSKEY);
      }
      localStorage.setItem("pal::role", papel);
    } catch (e) {}
  })();

  // só considera campos COM conteúdo (vazio nunca entra no jogo)
  function scan() {
    var o = {};
    for (var i = 0; i < localStorage.length; i++) {
      var k = localStorage.key(i);
      if (RE.test(k)) { var v = localStorage.getItem(k); if (v && v.trim()) o[k] = v; }
    }
    return o;
  }

  function carimba() {
    var cur = scan(), snap = load(SNAPKEY), ts = load(TSKEY), mudou = false;
    for (var k in cur) { if (snap[k] !== cur[k]) { ts[k] = agora(); mudou = true; } }
    if (mudou) { save(TSKEY, ts); save(SNAPKEY, cur); }
    return { cur: cur, ts: ts };
  }

  // aplica o que veio da nuvem — NUNCA aplica vazio (não apaga nada local)
  function aplica(store) {
    var ts = load(TSKEY), snap = load(SNAPKEY), mudou = false, aplicados = 0;
    for (var k in store) {
      var e = store[k]; if (!e || typeof e.t !== "number") continue;
      var v = e.v == null ? "" : e.v;
      if (!v) continue;                              // vazio da nuvem é ignorado
      if (e.t > (ts[k] || 0)) {
        if (v !== (localStorage.getItem(k) || "")) { localStorage.setItem(k, v); aplicados++; }
        ts[k] = e.t; snap[k] = v; mudou = true;
      }
    }
    if (mudou) { save(TSKEY, ts); save(SNAPKEY, snap); }
    if (aplicados > 0) { try { window.dispatchEvent(new Event("palsync:updated")); } catch (e) {} }
    return aplicados;
  }

  var ocupado = false, ligado = true;
  function sync() {
    if (ocupado || !ligado) return; ocupado = true;
    var st = carimba();
    var payload = { entries: {} };
    for (var k in st.cur) payload.entries[k] = { v: st.cur[k], t: st.ts[k] || 0 };  // só não-vazios
    fetch(API, {
      method: "POST", credentials: "same-origin",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    })
      .then(function (r) { return r.json(); })
      .then(function (j) { if (j && j.off) { ligado = false; } if (j && j.store) aplica(j.store); ocupado = false; })
      .catch(function () { ocupado = false; });
  }

  window.palsync = { agora: sync };
  sync();
  setInterval(sync, 12000);
  window.addEventListener("focus", sync);
  window.addEventListener("beforeunload", function () { try { carimba(); } catch (e) {} });
})();
