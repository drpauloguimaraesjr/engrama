// Edge Middleware — portão de identificação (Vercel)
//
// Regra: quem não tem sessão é levado para /cadastro.html, onde se identifica
// (nome, e-mail, telefone) OU entra com o PIN do dono. Não bloqueia ninguém de
// forma definitiva — apenas exige identificação antes de abrir o acervo.
//
// SEGURANÇA CONTRA TRANCA: se SITE_TOKEN não estiver configurada na Vercel, o
// middleware LIBERA o acesso em vez de trancar todo mundo do lado de fora.
// Assim uma variável faltando nunca deixa o dono sem o próprio site.

export const config = {
  matcher: '/((?!api/|cadastro\\.html|favicon\\.ico|robots\\.txt|_next/).*)'
};

export default function middleware(request) {
  const owner = process.env.SITE_TOKEN || '';
  if (!owner) return; // não configurado → não tranca ninguém

  const cookie = request.headers.get('cookie') || '';
  const autenticado = cookie.split(/;\s*/).includes('mde_gate=' + owner);
  if (autenticado) return;

  return Response.redirect(new URL('/cadastro.html', request.url), 307);
}
