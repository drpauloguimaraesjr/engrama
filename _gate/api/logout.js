// Serverless Function — encerra a sessão: expira os cookies do portão e volta ao login.
export default function handler(req, res) {
  const kill = 'Max-Age=0; Path=/; Secure; SameSite=Lax';
  res.setHeader('Set-Cookie', [
    `mde_gate=; HttpOnly; ${kill}`,
    `mde_role=; ${kill}`
  ]);
  res.statusCode = 302;
  res.setHeader('Location', '/login.html');
  return res.end();
}
