#!/usr/bin/env node
/**
 * Servidor local do acervo — Medicina do Esporte
 * Roda em Mac, Windows e Linux. Zero dependências (só Node).
 *
 *   npx .            (dentro da pasta do acervo)
 *   npx . --porta 8080 --sem-abrir
 *
 * Serve os HTML e PDFs da pasta e abre o navegador. Nada sai do computador.
 */
const http = require('http');
const fs = require('fs');
const path = require('path');
const { execFile } = require('child_process');

const RAIZ = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const arg = (n, d) => { const i = args.indexOf(n); return i >= 0 && args[i + 1] ? args[i + 1] : d; };
const tem = n => args.includes(n);

const PORTA_INICIAL = parseInt(arg('--porta', process.env.PORT || '4321'), 10);
const ABRIR = !tem('--sem-abrir');

const TIPOS = {
  '.html': 'text/html; charset=utf-8', '.htm': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8', '.pdf': 'application/pdf',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
  '.gif': 'image/gif', '.webp': 'image/webp', '.svg': 'image/svg+xml',
  '.woff': 'font/woff', '.woff2': 'font/woff2', '.ttf': 'font/ttf',
  '.mp3': 'audio/mpeg', '.mp4': 'video/mp4', '.txt': 'text/plain; charset=utf-8',
  '.md': 'text/plain; charset=utf-8'
};

function abrirNavegador(url) {
  const p = process.platform;
  const cmd = p === 'darwin' ? 'open' : p === 'win32' ? 'cmd' : 'xdg-open';
  const a = p === 'win32' ? ['/c', 'start', '', url] : [url];
  try { execFile(cmd, a, () => {}); } catch (e) { /* silencioso */ }
}

const servidor = http.createServer((req, res) => {
  let caminho;
  try { caminho = decodeURIComponent(new URL(req.url, 'http://x').pathname); }
  catch (e) { res.writeHead(400); return res.end('URL inválida'); }

  if (caminho === '/' || caminho === '') caminho = '/Cerebro.html';

  // impede sair da pasta do acervo
  const alvo = path.join(RAIZ, path.normalize(caminho).replace(/^([\\/])+/, ''));
  if (!alvo.startsWith(RAIZ)) { res.writeHead(403); return res.end('Fora do acervo'); }

  fs.stat(alvo, (err, st) => {
    if (err || !st.isFile()) {
      // fallback: tenta index.html; senão, 404 amigável
      if (!err && st.isDirectory()) {
        const idx = path.join(alvo, 'index.html');
        if (fs.existsSync(idx)) return entregar(idx, res);
      }
      res.writeHead(404, { 'Content-Type': 'text/html; charset=utf-8' });
      return res.end(`<meta charset="utf-8"><body style="font-family:system-ui;padding:40px;background:#f6f6f4">
        <h2 style="margin:0 0 6px">Não encontrei esse arquivo</h2>
        <p style="color:#57564e">${caminho}</p>
        <p><a href="/" style="color:#b3841f">&larr; voltar ao Cérebro de Estudo</a></p></body>`);
    }
    entregar(alvo, res);
  });
});

function entregar(arquivo, res) {
  const ext = path.extname(arquivo).toLowerCase();
  res.writeHead(200, {
    'Content-Type': TIPOS[ext] || 'application/octet-stream',
    'Cache-Control': 'no-cache'
  });
  fs.createReadStream(arquivo).pipe(res);
}

function subir(porta, tentativas) {
  servidor.listen(porta, () => {
    const url = `http://localhost:${porta}/`;
    const n = fs.readdirSync(RAIZ).filter(f => /\.(html|pdf)$/i.test(f)).length;
    console.log('');
    console.log('  \x1b[1mAcervo · Medicina do Esporte\x1b[0m');
    console.log('  \x1b[2m' + n + ' arquivos · rodando só na sua máquina\x1b[0m');
    console.log('');
    console.log('  \x1b[33m' + url + '\x1b[0m');
    console.log('');
    console.log('  \x1b[2mCtrl+C para parar\x1b[0m');
    console.log('');
    if (ABRIR) abrirNavegador(url);
  });
  servidor.on('error', e => {
    if (e.code === 'EADDRINUSE' && tentativas > 0) {
      servidor.removeAllListeners('error');
      return subir(porta + 1, tentativas - 1);
    }
    console.error('  Erro ao subir o servidor:', e.message);
    process.exit(1);
  });
}

subir(PORTA_INICIAL, 15);
