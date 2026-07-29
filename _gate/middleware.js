// Edge Middleware — portão de acesso por PIN (Vercel)
// Protege TODAS as rotas, exceto a página de login e a função de autenticação.
export const config = { matcher: '/((?!api/auth|login\\.html|favicon\\.ico|robots\\.txt).*)' };

// ACESSO FECHADO (2026-07-26): somente o dono entra. O papel de convidado
// foi desativado no código — sessões de convidado que ainda existam param de
// valer aqui, mesmo que a variável SITE_TOKEN_GUEST continue definida na Vercel.
// Para reabrir, volte a aceitar `guest` na linha do `authed`.
export default function middleware(request) {
  const owner = process.env.SITE_TOKEN || '__unset__';
  const cookie = request.headers.get('cookie') || '';
  const parts = cookie.split(/;\s*/);
  const authed = parts.includes('mde_gate=' + owner);
  if (authed) return; // só o dono segue para o conteúdo
  return Response.redirect(new URL('/login.html', request.url), 307);
}
