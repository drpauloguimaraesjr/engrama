// Serverless Function — cadastro de acesso.
// Em vez de bloquear terceiros, o portão IDENTIFICA quem entra: a pessoa informa
// nome, e-mail e telefone, o registro é gravado no KV e ela recebe o cookie de sessão.
// O dono entra pelo PIN (caminho rápido, sem cadastro).
//
// Vars de ambiente: SITE_TOKEN (obrigatória), SITE_PIN (atalho do dono),
//                   KV_REST_API_URL + KV_REST_API_TOKEN (registro; opcionais).

function creds() {
  const url = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL || '';
  const token = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN || '';
  return { url: url.replace(/\/$/, ''), token };
}

// Guarda cada cadastro numa lista do Redis (LPUSH). Nunca derruba o acesso se o KV falhar.
async function registra(rec) {
  const { url, token } = creds();
  if (!url || !token) return 'kv-off';
  try {
    const r = await fetch(url + '/lpush/acessos/' + encodeURIComponent(JSON.stringify(rec)), {
      method: 'POST',
      headers: { Authorization: 'Bearer ' + token }
    });
    return r.ok ? 'ok' : 'kv-erro';
  } catch (e) { return 'kv-erro'; }
}

function campo(b, nome) {
  if (b && typeof b === 'object') return String(b[nome] || '').trim();
  if (typeof b === 'string') {
    const m = new RegExp('(?:^|&)' + nome + '=([^&]*)').exec(b);
    return m ? decodeURIComponent(m[1].replace(/\+/g, ' ')).trim() : '';
  }
  return '';
}

export default async function handler(req, res) {
  if (req.method !== 'POST') { res.statusCode = 405; return res.end('Method Not Allowed'); }

  const TOKEN = process.env.SITE_TOKEN || '';
  const PIN = process.env.SITE_PIN || '';
  if (!TOKEN) { res.statusCode = 500; return res.end('SITE_TOKEN não configurada'); }

  const b = req.body;
  const pin = campo(b, 'pin');
  const nome = campo(b, 'nome');
  const email = campo(b, 'email');
  const tel = campo(b, 'telefone');

  const ANO = 31536000, TRIM = 7776000;

  // --- caminho do dono: PIN, sem cadastro. Sessão de 1 ano. ---
  // Compara sem espaços em volta e tolera o PIN colado com espaço.
  if (PIN && pin && pin.replace(/\s/g, '') === PIN.replace(/\s/g, '')) {
    res.setHeader('Set-Cookie', [
      `mde_gate=${TOKEN}; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=${ANO}`,
      `mde_role=owner; Secure; SameSite=Lax; Path=/; Max-Age=${ANO}`
    ]);
    res.statusCode = 302; res.setHeader('Location', '/'); return res.end();
  }
  if (pin) { // PIN informado e errado
    res.statusCode = 302; res.setHeader('Location', '/cadastro.html?e=pin'); return res.end();
  }

  const cookies = [
    `mde_gate=${TOKEN}; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=${TRIM}`
  ];

  // --- caminho do visitante: cadastro obrigatório ---
  const emailOk = /^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(email);
  const telOk = tel.replace(/\D/g, '').length >= 10;
  if (nome.length < 3 || !emailOk || !telOk) {
    res.statusCode = 302; res.setHeader('Location', '/cadastro.html?e=dados'); return res.end();
  }

  await registra({
    nome: nome.slice(0, 120),
    email: email.slice(0, 160).toLowerCase(),
    telefone: tel.slice(0, 40),
    quando: new Date().toISOString(),
    ip: (req.headers['x-forwarded-for'] || '').split(',')[0].trim(),
    ua: String(req.headers['user-agent'] || '').slice(0, 200)
  });

  cookies.push(`mde_role=guest; Secure; SameSite=Lax; Path=/; Max-Age=7776000`);
  cookies.push(`mde_quem=${encodeURIComponent(nome.split(/\s+/)[0])}; Secure; SameSite=Lax; Path=/; Max-Age=7776000`);
  res.setHeader('Set-Cookie', cookies);
  res.statusCode = 302; res.setHeader('Location', '/'); return res.end();
}
