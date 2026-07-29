// Serverless Function — "Pergunte ao material" (RAG sobre os resumos do Dr. Paulo).
// Busca os trechos mais relevantes no corpus (corpus estático _corpus.json) e pede ao
// Kimi (Moonshot) que responda SÓ com base neles, citando a fonte. Atrás do mesmo portão de PIN.
//
// Variáveis de ambiente no Vercel:
//   MOONSHOT_API_KEY   (obrigatória — chave da plataforma Moonshot)
//   MOONSHOT_MODEL     (opcional — default "kimi-k2-0711-preview")
//   MOONSHOT_BASE      (opcional — default "https://api.moonshot.ai/v1")

const CORPUS = require('./_corpus.json');

// o Kimi K3 "raciocina" e pode levar 30–50 s; deixa a função rodar até 60 s (evita 504)
export const config = { maxDuration: 60 };

const STOP = new Set(('a o e de da do das dos que em no na nos nas um uma com por para se ao aos as os '
  + 'qual quais como onde quando porque pra pro sobre entre ou nao é ser sao seu sua meu minha isso '
  + 'esse essa este esta the of and').split(' '));

function norm(s) {
  return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
}
function terms(s) {
  // mantém siglas de 2 caracteres (VD, VT, FC, R2…) — só descarta 1 char e stopwords
  return norm(s).split(/[^a-z0-9]+/).filter(w => w.length >= 2 && !STOP.has(w));
}

function retrieve(question, k) {
  const qt = terms(question);
  if (!qt.length) return [];
  const scored = CORPUS.map(c => {
    const t = norm(c.text), src = norm(c.src);
    let s = 0;
    for (const w of qt) {
      let idx = 0, n = 0;
      while ((idx = t.indexOf(w, idx)) !== -1) { n++; idx += w.length; }
      s += n;
      if (src.indexOf(w) !== -1) s += 2; // termo no título da fonte pesa mais
    }
    return { c, s };
  }).filter(x => x.s > 0);
  scored.sort((a, b) => b.s - a.s);
  return scored.slice(0, k).map(x => x.c);
}

export default async function handler(req, res) {
  res.setHeader('Content-Type', 'application/json');

  // portão: só quem tem o cookie mde_gate (dono ou convidado)
  const owner = process.env.SITE_TOKEN || '', guest = process.env.SITE_TOKEN_GUEST || '';
  const cookies = (req.headers.cookie || '').split(/;\s*/);
  const authed = (owner && cookies.includes('mde_gate=' + owner)) ||
                 (guest && cookies.includes('mde_gate=' + guest));
  if (!authed) { res.statusCode = 200; return res.end(JSON.stringify({ denied: true })); }

  if (req.method !== 'POST') { res.statusCode = 405; return res.end(JSON.stringify({ error: 'method' })); }

  let body = req.body;
  if (typeof body === 'string') { try { body = JSON.parse(body); } catch (e) { body = {}; } }
  const question = ((body && body.q) || '').toString().slice(0, 500).trim();
  if (!question) { res.statusCode = 200; return res.end(JSON.stringify({ answer: 'Escreva uma pergunta.', sources: [] })); }

  const key = process.env.MOONSHOT_API_KEY || '';
  if (!key) {
    return res.end(JSON.stringify({
      answer: '⚙️ A IA ainda não foi configurada. Falta adicionar a chave MOONSHOT_API_KEY nas variáveis de ambiente do Vercel (Settings → Environment Variables) e refazer o deploy.',
      sources: []
    }));
  }

  const hits = retrieve(question, 8);
  if (!hits.length) {
    return res.end(JSON.stringify({
      answer: 'Não encontrei nada sobre isso no material (resumos/módulos). Tente reformular com outros termos.',
      sources: []
    }));
  }

  const context = hits.map((c, i) => '[' + (i + 1) + '] (' + c.src + ')\n' + c.text).join('\n\n');
  const sources = [];
  const seen = new Set();
  for (const c of hits) { if (!seen.has(c.src)) { seen.add(c.src); sources.push({ src: c.src, url: c.url }); } }

  const system = 'Você é um tutor de Medicina do Esporte que responde EXCLUSIVAMENTE com base nos trechos '
    + 'do material de estudo do Dr. Paulo fornecidos abaixo. Regras: (1) Use SÓ a informação dos trechos; '
    + 'NÃO acrescente conhecimento externo. (2) Se a resposta não estiver nos trechos, diga claramente '
    + '"Isso não está no material" e pare. (3) Responda em português, de forma direta e didática, com números/valores quando houver. '
    + '(4) Ao final, indique entre colchetes os números dos trechos usados, ex.: [1][3].\n\n=== TRECHOS DO MATERIAL ===\n' + context;

  const base = (process.env.MOONSHOT_BASE || 'https://api.moonshot.ai/v1').replace(/\/$/, '');
  // Descobre um modelo válido para ESTA chave (a lista varia por conta). Cacheia em memória.
  let model = process.env.MOONSHOT_MODEL || '';
  if (!model) {
    if (global.__mdeModel) model = global.__mdeModel;
    else {
      try {
        const mr = await fetch(base + '/models', { headers: { Authorization: 'Bearer ' + key } });
        const mj = await mr.json();
        const ids = ((mj && mj.data) || []).map(function (m) { return m.id; });
        model = ids.find(function (i) { return /^kimi-k3$/i.test(i); })
             || ids.find(function (i) { return /kimi-k3/i.test(i); })
             || ids.find(function (i) { return /kimi-k2(?!\.\d*-code)/i.test(i); })
             || ids.find(function (i) { return /kimi/i.test(i); })
             || ids.find(function (i) { return /moonshot-v1-32k/i.test(i); })
             || ids.find(function (i) { return /moonshot/i.test(i); })
             || ids[0] || 'kimi-k3';
        global.__mdeModel = model;
      } catch (e) { model = 'moonshot-v1-32k'; }
    }
  }

  // chamada genérica a um endpoint OpenAI-compatível
  async function chat(cbase, ckey, cmodel, ctemp) {
    const r = await fetch(cbase.replace(/\/$/, '') + '/chat/completions', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Authorization': 'Bearer ' + ckey },
      body: JSON.stringify({
        model: cmodel, temperature: ctemp,
        messages: [{ role: 'system', content: system }, { role: 'user', content: question }]
      })
    });
    let j = {}; try { j = await r.json(); } catch (e) {}
    const answer = j && j.choices && j.choices[0] && j.choices[0].message && j.choices[0].message.content;
    return { ok: r.ok && !!answer, status: r.status, answer: answer || '',
      err: (j && j.error && (j.error.message || j.error)) || ('HTTP ' + r.status) };
  }

  let out = null; const tries = [];

  // 1) KIMI (primário)
  try {
    const k = await chat(base, key, model, 1);
    if (k.ok) out = k.answer;
    else { tries.push('Kimi(' + model + '): ' + k.status + ' ' + k.err); if (k.status === 404) global.__mdeModel = null; }
  } catch (e) { tries.push('Kimi: ' + e); }

  // 2) GLM (fallback) — só se configurado
  if (out === null) {
    const gkey = process.env.GLM_API_KEY || '';
    if (gkey) {
      const gbase = process.env.GLM_BASE || 'https://api.z.ai/api/paas/v4';
      const gmodel = process.env.GLM_MODEL || 'glm-5.2';
      try {
        const g = await chat(gbase, gkey, gmodel, 0.6);
        if (g.ok) out = g.answer + '\n\n— _(resposta via GLM, reserva)_';
        else tries.push('GLM(' + gmodel + '): ' + g.status + ' ' + g.err);
      } catch (e) { tries.push('GLM: ' + e); }
    }
  }

  if (out === null) {
    return res.end(JSON.stringify({ answer: '⚠️ As IAs não responderam agora. Tente de novo em instantes. (' + tries.join(' | ') + ')', sources: [] }));
  }
  return res.end(JSON.stringify({ answer: out, sources }));
}
