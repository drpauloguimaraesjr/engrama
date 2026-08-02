// _fs_inspect.js — só leitura. Mostra o que já existe no Firestore do ENGRAMA.
const { db } = require('./_fs');

(async () => {
  const d = db();
  const cols = await d.listCollections();
  if (!cols.length) {
    console.log('\nBANCO VAZIO — nenhuma coleção de topo.');
    return;
  }
  console.log('\ncoleções de topo: ' + cols.map(c => c.id).join(', ') + '\n');

  for (const c of cols) {
    const snap = await c.limit(25).get();
    console.log('/' + c.id + '  → ' + snap.size + ' doc(s)' + (snap.size === 25 ? '+' : ''));
    for (const doc of snap.docs) {
      const sub = await doc.ref.listCollections();
      const campos = Object.keys(doc.data() || {});
      console.log('   ' + doc.id
        + (campos.length ? '   campos: ' + campos.slice(0, 6).join(', ') : '   (sem campos)')
        + (sub.length ? '   subcoleções: ' + sub.map(s => s.id).join(', ') : ''));
      for (const s of sub) {
        const ss = await s.limit(5).get();
        console.log('      └ ' + s.id + ': ' + ss.size + ' doc(s) — '
          + ss.docs.map(x => x.id).slice(0, 5).join(', '));
      }
    }
    console.log('');
  }
})().catch(e => { console.error('ERRO:', e.message); process.exit(1); });
