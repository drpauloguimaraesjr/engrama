// Serverless Function — lista de quem se cadastrou (SOMENTE o dono).
// GET /api/registros            → JSON com os últimos acessos
// GET /api/registros?fmt=html   → página legível no navegador
// Protegido: exige o cookie mde_role=owner + o cookie de portão do dono.

function creds() {
  const url = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL || '';
  const token = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN || '';
  return { url: url.replace(/\/$/, ''), token };
}

export default async function handler(req, res) {
  const owner = process.env.SITE_TOKEN || '';
  const cookie = req.headers.cookie || '';
  const parts = cookie.split(/;\s*/);
  const ehDono = owner && parts.includes('mde_gate=' + owner) && parts.includes('mde_role=owner');
  if (!ehDono) { res.statusCode = 403; res.setHeader('Content-Type', 'application/json'); return res.end(JSON.stringify({ erro: 'restrito ao dono' })); }

  const { url, token } = creds();
  if (!url || !token) { res.setHeader('Content-Type', 'application/json'); return res.end(JSON.stringify({ off: true, itens: [], aviso: 'KV não configurado — os cadastros não estão sendo gravados' })); }

  let itens = [];
  try {
    const r = await fetch(url + '/lrange/acessos/0/499', { headers: { Authorization: 'Bearer ' + token } });
    const j = await r.json();
    itens = (j.result || []).map(s => { try { return JSON.parse(s); } catch (e) { return null; } }).filter(Boolean);
  } catch (e) { /* segue com lista vazia */ }

  if ((req.query && req.query.fmt) === 'html' || /fmt=html/.test(req.url || '')) {
    const esc = s => String(s || '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
    const linhas = itens.map(i => `<tr><td>${esc(i.nome)}</td><td>${esc(i.email)}</td><td>${esc(i.telefone)}</td><td class="q">${esc((i.quando || '').replace('T', ' ').slice(0, 16))}</td><td class="q">${esc(i.ip)}</td></tr>`).join('');
    res.setHeader('Content-Type', 'text/html; charset=utf-8');
    return res.end(`<!doctype html><meta charset="utf-8"><title>Acessos cadastrados</title>
<style>body{font-family:system-ui,sans-serif;background:#f6f6f4;color:#1c1c1a;margin:0;padding:28px}
h1{font-size:26px;margin:0 0 4px}p.s{color:#57564e;margin:0 0 18px;font-size:14px}
table{border-collapse:collapse;width:100%;background:#fff;border:1px solid #e7e6e2;border-radius:10px;overflow:hidden}
th{background:#1c1c1a;color:#fff;text-align:left;padding:8px 11px;font-size:12px;letter-spacing:.04em;text-transform:uppercase}
td{padding:7px 11px;border-top:1px solid #eee;font-size:14px}
td.q{font-family:ui-monospace,monospace;font-size:12px;color:#6a6a62}
a{color:#b3841f}</style>
<h1>Acessos cadastrados</h1><p class="s">${itens.length} registro(s) &middot; mais recentes primeiro &middot; <a href="/">voltar ao site</a></p>
<table><thead><tr><th>Nome</th><th>E-mail</th><th>Telefone</th><th>Quando</th><th>IP</th></tr></thead><tbody>${linhas || '<tr><td colspan="5">nenhum cadastro ainda</td></tr>'}</tbody></table>`);
  }

  res.setHeader('Content-Type', 'application/json');
  return res.end(JSON.stringify({ total: itens.length, itens }));
}
