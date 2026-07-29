/* cerebro-db.js — camada de dados do Cérebro (Firebase / Firestore)
 * ---------------------------------------------------------------
 * Guarda o que faz o sistema virar cérebro: o que você respondeu, o que
 * acertou, o que precisa rever e quando. Funciona OFFLINE: grava local
 * primeiro e sincroniza quando houver rede e login.
 *
 * COMO LIGAR:
 *   1. Preencha o objeto FIREBASE abaixo com a config do seu projeto
 *      (Firebase Console → Configurações do projeto → Seus apps → Web).
 *   2. Ative Firestore e Authentication (provedor Google) no console.
 *   3. Publique as regras de segurança sugeridas em REGRAS.md.
 *
 * Sem a config preenchida, tudo continua funcionando — só não sincroniza.
 */
(function () {
  if (window.cerebroDB) return;

  // ── 1. CONFIG ──────────────────────────────────────────────────────
  // Projeto: engrama-65782
  // FALTAM 3 VALORES — pegue em: Firebase Console → ⚙️ Configurações do
  // projeto → Seus apps → app Web → "Configuração do SDK".
  // (Estas chaves são públicas por design no Firebase Web; quem protege os
  //  dados são as Regras do Firestore — veja FIREBASE.md.)
  var FIREBASE = {
    apiKey: "",                                   // ← COLAR (começa com AIza...)
    authDomain: "engrama-65782.firebaseapp.com",
    projectId: "engrama-65782",
    storageBucket: "engrama-65782.appspot.com",
    messagingSenderId: "",                        // ← COLAR (só números)
    appId: ""                                     // ← COLAR (1:...:web:...)
  };

  var LIGADO = !!FIREBASE.projectId;
  var LKEY = "cerebro::fila";     // fila local de escritas pendentes
  var CKEY = "cerebro::cache";    // último estado conhecido

  // ── 2. armazenamento local (sempre funciona) ───────────────────────
  function carrega(k) { try { return JSON.parse(localStorage.getItem(k)) || {}; } catch (e) { return {}; } }
  function grava(k, o) { try { localStorage.setItem(k, JSON.stringify(o)); } catch (e) {} }

  var fila = carrega(LKEY);
  var cache = carrega(CKEY);

  // ── 3. repetição espaçada (o coração do cérebro) ───────────────────
  // Intervalos em dias. Acertou → avança; errou → volta ao começo.
  var INTERVALOS = [1, 3, 7, 16, 35, 90, 180];

  function proximaRevisao(nivel, acertou) {
    var n = acertou ? Math.min((nivel || 0) + 1, INTERVALOS.length - 1) : 0;
    var d = new Date();
    d.setDate(d.getDate() + INTERVALOS[n]);
    return { nivel: n, quando: d.toISOString().slice(0, 10) };
  }

  // ── 4. API pública ─────────────────────────────────────────────────
  var db = {

    /** Registra uma questão respondida e agenda a próxima revisão. */
    responder: function (qid, acertou, extra) {
      var ant = cache["q:" + qid] || {};
      var prox = proximaRevisao(ant.nivel, acertou);
      var rec = {
        qid: qid,
        acertou: !!acertou,
        nivel: prox.nivel,
        revisarEm: prox.quando,
        vezes: (ant.vezes || 0) + 1,
        erros: (ant.erros || 0) + (acertou ? 0 : 1),
        quando: new Date().toISOString(),
        tema: (extra && extra.tema) || ant.tema || "",
        escrito: (extra && extra.escrito) || null
      };
      cache["q:" + qid] = rec;
      fila["q:" + qid] = rec;
      grava(CKEY, cache); grava(LKEY, fila);
      sincroniza();
      return rec;
    },

    /** O que este qid já tem registrado (ou null). */
    consultar: function (qid) { return cache["q:" + qid] || null; },

    /** Apaga o registro de uma questão (o "olhinho refazer"). */
    esquecer: function (qid) {
      delete cache["q:" + qid];
      fila["q:" + qid] = { qid: qid, apagar: true, quando: new Date().toISOString() };
      grava(CKEY, cache); grava(LKEY, fila);
      sincroniza();
    },

    /** ⭐ O que revisar HOJE — a pergunta que só um cérebro responde. */
    paraRevisarHoje: function () {
      var hoje = new Date().toISOString().slice(0, 10), out = [];
      for (var k in cache) {
        if (k.indexOf("q:") !== 0) continue;
        var r = cache[k];
        if (r.revisarEm && r.revisarEm <= hoje) out.push(r);
      }
      // os que você mais erra vêm primeiro
      return out.sort(function (a, b) { return (b.erros || 0) - (a.erros || 0); });
    },

    /** Estatísticas por tema — onde você está fraco. */
    estatisticas: function () {
      var t = {};
      for (var k in cache) {
        if (k.indexOf("q:") !== 0) continue;
        var r = cache[k], tema = r.tema || "sem tema";
        t[tema] = t[tema] || { total: 0, erros: 0, revisar: 0 };
        t[tema].total++;
        t[tema].erros += (r.erros || 0);
        if (r.revisarEm && r.revisarEm <= new Date().toISOString().slice(0, 10)) t[tema].revisar++;
      }
      return t;
    },

    /** Salva uma anotação ligada a um material. */
    anotar: function (material, texto) {
      var rec = { material: material, texto: texto, quando: new Date().toISOString() };
      cache["n:" + material] = rec;
      fila["n:" + material] = rec;
      grava(CKEY, cache); grava(LKEY, fila);
      sincroniza();
    },

    /** Estado da sincronização, para mostrar na interface. */
    estado: function () {
      return {
        ligado: LIGADO,
        autenticado: !!(window.__cerebroUser),
        pendentes: Object.keys(fila).length,
        registros: Object.keys(cache).filter(function (k) { return k.indexOf("q:") === 0; }).length
      };
    },

    entrar: function () { return autenticar(); },
    sair: function () { return window.__cerebroAuth && window.__cerebroAuth.signOut(); }
  };

  // ── 5. sincronização com o Firestore ───────────────────────────────
  var ocupado = false;

  function sincroniza() {
    if (!LIGADO || ocupado || !window.__cerebroUser || !window.__cerebroFS) return;
    var pend = Object.keys(fila);
    if (!pend.length) return;
    ocupado = true;

    var fs = window.__cerebroFS, uid = window.__cerebroUser.uid;
    var promessas = pend.map(function (k) {
      var rec = fila[k];
      var ref = fs.doc(fs.db, "usuarios", uid, "cerebro", k.replace(/[/:]/g, "_"));
      return rec.apagar ? fs.deleteDoc(ref) : fs.setDoc(ref, rec, { merge: true });
    });

    Promise.allSettled(promessas).then(function (rs) {
      rs.forEach(function (r, i) { if (r.status === "fulfilled") delete fila[pend[i]]; });
      grava(LKEY, fila);
      ocupado = false;
      try { window.dispatchEvent(new Event("cerebro:sync")); } catch (e) {}
    });
  }

  function puxaDaNuvem() {
    if (!LIGADO || !window.__cerebroUser || !window.__cerebroFS) return;
    var fs = window.__cerebroFS, uid = window.__cerebroUser.uid;
    fs.getDocs(fs.collection(fs.db, "usuarios", uid, "cerebro")).then(function (snap) {
      var mudou = false;
      snap.forEach(function (d) {
        var r = d.data(), k = r.qid ? "q:" + r.qid : (r.material ? "n:" + r.material : null);
        if (!k) return;
        var local = cache[k];
        // o mais recente vence
        if (!local || (r.quando || "") > (local.quando || "")) { cache[k] = r; mudou = true; }
      });
      if (mudou) { grava(CKEY, cache); try { window.dispatchEvent(new Event("cerebro:atualizado")); } catch (e) {} }
    }).catch(function () {});
  }

  // ── 6. carregamento do Firebase (só se configurado) ────────────────
  function autenticar() {
    if (!LIGADO) return Promise.reject(new Error("Firebase não configurado"));
    return import("https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js").then(function (A) {
      var p = new A.GoogleAuthProvider();
      return A.signInWithPopup(window.__cerebroAuth, p);
    });
  }

  if (LIGADO) {
    Promise.all([
      import("https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js"),
      import("https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js"),
      import("https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js")
    ]).then(function (m) {
      var App = m[0], Auth = m[1], FS = m[2];
      var app = App.initializeApp(FIREBASE);
      var auth = Auth.getAuth(app);
      var dbf = FS.getFirestore(app);
      window.__cerebroAuth = auth;
      window.__cerebroFS = { db: dbf, doc: FS.doc, setDoc: FS.setDoc, deleteDoc: FS.deleteDoc, collection: FS.collection, getDocs: FS.getDocs };
      Auth.onAuthStateChanged(auth, function (u) {
        window.__cerebroUser = u || null;
        if (u) { puxaDaNuvem(); sincroniza(); }
        try { window.dispatchEvent(new Event("cerebro:auth")); } catch (e) {}
      });
    }).catch(function () { LIGADO = false; });

    setInterval(sincroniza, 15000);
    window.addEventListener("focus", sincroniza);
  }

  window.cerebroDB = db;
})();
