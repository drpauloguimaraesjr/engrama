// _fs_auth.js — só leitura. Quem já entrou com Google no ENGRAMA.
const fsn = require('fs');
const path = require('path');
const { initializeApp, cert } = require('firebase-admin/app');
const { getAuth } = require('firebase-admin/auth');

const KEY = 'engrama-65782-firebase-adminsdk-fbsvc-04a9fe3288.json';
const CAMINHOS = [
  process.env.ENGRAMA_KEY,
  path.join(process.env.USERPROFILE || '', 'firebase', KEY),
  path.join(process.env.USERPROFILE || '', '.secrets', KEY),
  path.join('G:', 'Meu Drive', 'dev', KEY),
].filter(Boolean);

const p = CAMINHOS.find(x => fsn.existsSync(x));
if (!p) { console.error('chave nao encontrada'); process.exit(1); }

initializeApp({ credential: cert(JSON.parse(fsn.readFileSync(p, 'utf8'))) });

getAuth().listUsers(20).then(r => {
  if (!r.users.length) {
    console.log('AUTH: nenhum usuario — ninguem nunca fez login com Google.');
    return;
  }
  console.log('AUTH: ' + r.users.length + ' usuario(s)');
  r.users.forEach(u => console.log('  uid=' + u.uid + '  ' + (u.email || '(sem email)')
    + '  criado ' + u.metadata.creationTime));
}).catch(e => console.error('ERRO auth:', e.message));
