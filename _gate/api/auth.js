// Serverless Function — valida o PIN no servidor e emite o cookie de sessão.
export default function handler(req, res) {
  if (req.method !== 'POST') { res.statusCode = 405; return res.end('Method Not Allowed'); }
  let pin = '';
  const b = req.body;
  if (b && typeof b === 'object') pin = String(b.pin || '');
  else if (typeof b === 'string') {
    const m = /(?:^|&)pin=([^&]*)/.exec(b);
    pin = m ? decodeURIComponent(m[1].replace(/\+/g, ' ')) : '';
  }
  const PIN = process.env.SITE_PIN || '';
  const TOKEN = process.env.SITE_TOKEN || '';

  // ACESSO FECHADO (2026-07-26): o PIN de convidado foi DESATIVADO no código.
  // Mesmo que SITE_PIN_GUEST / SITE_TOKEN_GUEST continuem definidos na Vercel,
  // nenhum PIN de convidado autentica mais. Para reabrir, restaure o ramo `guest`.
  let token = '', role = '';
  if (PIN && pin === PIN) { token = TOKEN; role = 'owner'; }

  if (token) {
    // cookies de 90 dias. mde_gate = HttpOnly (portão); mde_role = legível pelo JS (só papel, não dá acesso).
    res.setHeader('Set-Cookie', [
      `mde_gate=${token}; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=7776000`,
      `mde_role=${role}; Secure; SameSite=Lax; Path=/; Max-Age=7776000`
    ]);
    res.statusCode = 302; res.setHeader('Location', '/'); return res.end();
  }
  res.statusCode = 302; res.setHeader('Location', '/login.html?e=1'); return res.end();
}
