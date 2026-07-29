// Serverless Function — sincronização das histórias do Palácio na nuvem.
// Guarda um único objeto { chave: {v: valor, t: timestamp} } no Vercel KV (Upstash Redis),
// via REST puro (sem dependências). Fica atrás do mesmo portão de PIN (Edge Middleware),
// então só quem tem o cookie mde_gate acessa. Merge por campo, last-write-wins pelo t.
//
// Requer as variáveis de ambiente do Vercel KV / Upstash:
//   KV_REST_API_URL  (ou UPSTASH_REDIS_REST_URL)
//   KV_REST_API_TOKEN (ou UPSTASH_REDIS_REST_TOKEN)

function creds() {
  const url = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL || '';
  const token = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN || '';
  return { url: url.replace(/\/$/, ''), token };
}

async function kvRead(storeKey) {
  const { url, token } = creds();
  const r = await fetch(url + '/get/' + storeKey, { headers: { Authorization: 'Bearer ' + token } });
  const j = await r.json();
  if (!j || j.result == null) return {};
  try { return JSON.parse(j.result) || {}; } catch (e) { return {}; }
}

async function kvWrite(storeKey, obj) {
  const { url, token } = creds();
  await fetch(url + '/set/' + storeKey, {
    method: 'POST',
    headers: { Authorization: 'Bearer ' + token },
    body: JSON.stringify(obj)
  });
}

export default async function handler(req, res) {
  res.setHeader('Content-Type', 'application/json');

  // Cada usuário tem o SEU cofre, isolado: dono → palace:store; convidado → palace:store:guest.
  // Assim os dois podem escrever os próprios microtextos sem interferir um no outro.
  const owner = process.env.SITE_TOKEN || '';
  const guest = process.env.SITE_TOKEN_GUEST || '';
  const cookies = (req.headers.cookie || '').split(/;\s*/);
  let STORE_KEY = null;
  if (owner && cookies.includes('mde_gate=' + owner)) STORE_KEY = 'palace:store';
  else if (guest && cookies.includes('mde_gate=' + guest)) STORE_KEY = 'palace:store:guest';
  if (!STORE_KEY) { res.statusCode = 200; return res.end(JSON.stringify({ store: {}, denied: true })); }

  const { url, token } = creds();
  if (!url || !token) { res.statusCode = 200; return res.end(JSON.stringify({ off: true, store: {} })); }

  try {
    if (req.method === 'GET') {
      const store = await kvRead(STORE_KEY);
      return res.end(JSON.stringify({ store }));
    }
    if (req.method === 'POST') {
      let body = req.body;
      if (typeof body === 'string') { try { body = JSON.parse(body); } catch (e) { body = {}; } }
      const entries = (body && body.entries) || {};
      const store = await kvRead(STORE_KEY);
      let changed = 0;
      for (const k in entries) {
        const e = entries[k];
        if (!e || typeof e.t !== 'number') continue;
        if (!store[k] || e.t >= store[k].t) { store[k] = { v: e.v == null ? '' : e.v, t: e.t }; changed++; }
      }
      if (changed) await kvWrite(STORE_KEY, store);
      return res.end(JSON.stringify({ store, merged: changed }));
    }
    res.statusCode = 405; return res.end(JSON.stringify({ error: 'method' }));
  } catch (err) {
    res.statusCode = 200; return res.end(JSON.stringify({ error: 'kv', store: {} }));
  }
}
