// _fs.js — conexão administrativa com o Firestore do ENGRAMA.
//
// A chave de service account NUNCA entra no repositório. Caminho por variável
// de ambiente, com fallback para onde ela está hoje.
//   ENGRAMA_KEY=C:\caminho\chave.json  node _fs_inspect.js
//
// Lembrete: esta credencial IGNORA as Regras do Firestore. Só para script local.

const fs = require('fs');
const { initializeApp, cert } = require('firebase-admin/app');
const { getFirestore, FieldValue } = require('firebase-admin/firestore');

const KEY = 'engrama-65782-firebase-adminsdk-fbsvc-04a9fe3288.json';
const CAMINHOS = [
  process.env.ENGRAMA_KEY,
  require('path').join(process.env.USERPROFILE || '', 'firebase', KEY),  // local — o certo
  require('path').join(process.env.USERPROFILE || '', '.secrets', KEY),
  'G:\\Meu Drive\\dev\\' + KEY,                                          // legado sincronizado
].filter(Boolean);

function credencial() {
  for (const p of CAMINHOS) {
    if (fs.existsSync(p)) return { caminho: p, json: JSON.parse(fs.readFileSync(p, 'utf8')) };
  }
  throw new Error('Chave nao encontrada. Tentei:\n  ' + CAMINHOS.join('\n  '));
}

let _db = null;
function db() {
  if (_db) return _db;
  const { caminho, json } = credencial();
  if (json.project_id !== 'engrama-65782') {
    throw new Error('Chave e do projeto "' + json.project_id + '", esperado engrama-65782');
  }
  initializeApp({ credential: cert(json) });
  const emDrive = /Meu Drive|Google Drive|^G:/i.test(caminho);
  console.log('conectado a ' + json.project_id + (emDrive ? '  [!] chave em pasta sincronizada' : ''));
  _db = getFirestore();
  return _db;
}

module.exports = { db, FieldValue };
