# -*- coding: utf-8 -*-
# Fisiologia Essencial — VO2max & Sistema Cardiovascular (denso, design Clareza)
# Base: McArdle/Katch/Katch, Essentials of Exercise Physiology (digitalizado) + Fick/Weber do nosso material.
import io, html
def esc(s): return html.escape(str(s), quote=False)
def sec(num, eyebrow, title):
    return ('<section class="section"><div class="sec-head"><div class="sec-num">%s</div>'
            '<div class="sec-titles"><div class="sec-eyebrow">%s</div>'
            '<h2 class="sec-title">%s</h2></div></div>' % (esc(num), esc(eyebrow), title))
def prova(t): return '<div class="card card--prova"><div class="k">Ponto de prova</div><p>%s</p></div>' % t
def info(t,k="Princípio"): return '<div class="card card--info"><div class="k">%s</div><p>%s</p></div>'%(esc(k),t)
def warn(t,k="Cuidado"): return '<div class="card card--warn"><div class="k">%s</div><p>%s</p></div>'%(esc(k),t)
def table(hs, rows):
    h='<table class="data"><thead><tr>'+''.join('<th>%s</th>'%c for c in hs)+'</tr></thead><tbody>'
    for i,r in enumerate(rows):
        h+='<tr%s>'%(' class="zebra"' if i%2 else '')+''.join('<td>%s</td>'%c for c in r)+'</tr>'
    return h+'</tbody></table>'
def bullets(items):
    return '<ul class="clean" style="margin:8px 0 0;padding-left:20px;line-height:1.6">'+''.join('<li style="margin-bottom:5px">%s</li>'%b for b in items)+'</ul>'
def flash(title,pairs):
    h='<div class="recall"><div class="q" style="font-weight:700;background:#efe7d6;border-color:#e0d3b3">%s</div>'%esc(title)
    for q,a in pairs: h+='<div class="q"><strong>%s</strong> &nbsp;→&nbsp; %s</div>'%(q,a)
    return h+'</div>'

B=[]
# 1 · VO2max
B.append(sec('01','O teto aeróbio','VO₂máx — o que é e como se crava'))
B.append('<p class="lede">A maior taxa em que o organismo capta, transporta e utiliza oxigênio. É o melhor índice isolado de capacidade aeróbia e um dos preditores prognósticos mais fortes que existem.</p>')
B.append('<p>Ao aumentar a carga progressivamente, o consumo de O₂ sobe de forma linear até atingir um <strong>platô</strong> — mais carga já não eleva o VO₂. Esse platô é o <strong>VO₂máx verdadeiro</strong>. Quando não há platô claro (comum na prática), fala-se em <strong>VO₂ pico</strong>.</p>')
B.append(table(['Critério de VO₂máx (maximal)','Valor'],
    [['Platô do VO₂','↑ carga sem ↑ VO₂ (&lt;150 mL/min ou &lt;2,1 mL/kg/min)'],
     ['Quociente respiratório (R/RER)','&gt;1,10–1,15'],
     ['FC','≈ FC máxima prevista (220 − idade)'],
     ['Lactato','&gt; 8 mmol/L'],
     ['Percepção de esforço (Borg)','≥ 17–19 / 20']]))
B.append(prova('Sem platô = <strong>VO₂ pico</strong>, não VO₂máx. Na prática clínica, a maioria dos testes atinge VO₂ pico; usam-se critérios secundários (R&gt;1,10, FC máxima, lactato) para confirmar esforço máximo.'))

# 2 · Fick
B.append(sec('02','A equação que organiza tudo','Princípio de Fick — central × periférico'))
B.append(info('<strong>V̇O₂ = Débito cardíaco × diferença arteriovenosa de O₂</strong><br>V̇O₂ = (FC × Volume sistólico) × dif(a-v)O₂','A fórmula-mãe'))
B.append('<p>Todo o desempenho aeróbio se decompõe em dois blocos: o <strong>transporte</strong> (débito cardíaco — o componente <strong>central</strong>) e a <strong>extração</strong> (diferença arteriovenosa — o componente <strong>periférico</strong>). Treino e doença agem sobre esses dois termos.</p>')
B.append(table(['Componente','Repouso','Exercício máximo','Como muda'],
    [['V̇O₂', '~3,5 mL/kg/min (1 MET)', '35–85 mL/kg/min', 'Produto dos demais'],
     ['Débito cardíaco', '~5 L/min', '20–40 L/min', '↑ 4–8× (FC + VS)'],
     ['Frequência cardíaca', '60–70 bpm', '~190–200 bpm', '↑ ~3× (linear com a carga)'],
     ['Volume sistólico', '~70–80 mL', '100–140 (até 200 em atletas)', '↑ até ~40–60% do VO₂máx, depois platô'],
     ['Dif(a-v)O₂', '~4–5 mL/100 mL', '~15–17 mL/100 mL', '↑ ~3× (mais extração periférica)']]))
B.append(prova('No <strong>indivíduo saudável</strong>, o fator limitante do VO₂máx é o <strong>débito cardíaco</strong> (transporte central) — não a ventilação nem a extração. Por isso o coração é o "teto". Na cardiopatia/pneumopatia, o limitante muda.'))

# 3 · Débito cardíaco
B.append(sec('03','O componente central','Débito cardíaco no exercício'))
B.append('<p><strong>DC = FC × VS.</strong> A <strong>FC</strong> sobe de forma praticamente linear com a intensidade até a FC máxima. O <strong>volume sistólico</strong> sobe no início do exercício (maior retorno venoso → maior enchimento → Frank-Starling, e maior contratilidade adrenérgica), mas <strong>estabiliza em torno de 40–60% do VO₂máx</strong>. A partir daí, o aumento do débito depende quase só da FC.</p>')
B.append(bullets([
    '<strong>Atleta de endurance:</strong> VS de repouso e de esforço muito maiores (coração maior, mais enchimento) → mesmo débito com FC menor → <strong>bradicardia de repouso</strong>.',
    'O maior VS do atleta explica a maior parte do seu VO₂máx superior (Fick: DC é o termo que mais varia entre pessoas).',
    'Queda do VS/DC no esforço (ex.: queda da PAS) é sinal de disfunção — critério de interrupção.']))

# 4 · dif a-v
B.append(sec('04','O componente periférico','Diferença arteriovenosa de O₂'))
B.append('<p>É quanto O₂ o tecido <strong>extrai</strong> do sangue: a diferença entre o conteúdo arterial (~20 mL O₂/100 mL) e o venoso misto. Em repouso extrai-se pouco (~4–5 mL/100 mL, SvO₂ ~75%); no exercício máximo a extração muscular sobe muito (dif a-v ~15–17 mL/100 mL, SvO₂ pode cair a &lt;25%).</p>')
B.append('<p>O que amplia a extração: mais capilares e mitocôndrias (treino), desvio de fluxo para o músculo ativo, e o <strong>efeito Bohr</strong> (↑CO₂, ↓pH, ↑temperatura, ↑2,3-DPG deslocam a curva da hemoglobina para a direita → libera mais O₂).</p>')
B.append(info('O treino aeróbio melhora o VO₂máx pelos <strong>dois lados</strong> da equação de Fick: central (↑volume sistólico) e periférico (↑densidade capilar e mitocondrial → ↑dif a-v).'))

# 5 · Cinética do O2 e déficit
B.append(sec('05','McArdle · Cap. 6','Cinética do O₂ — déficit no início do exercício'))
B.append('<p>Ao iniciar um esforço de intensidade constante, o consumo de O₂ <strong>não sobe instantaneamente</strong> ao valor de estado estável: há um atraso (inércia metabólica + lentidão da entrega de O₂ à mitocôndria). Nesse intervalo, a energia vem dos <strong>fosfagênios (ATP-PCr)</strong> e da <strong>glicólise anaeróbia</strong>.</p>')
B.append(info('<strong>Déficit de O₂</strong> = diferença entre o O₂ que <em>seria</em> consumido se o estado estável fosse atingido imediatamente e o O₂ realmente consumido no início. Representa a energia anaeróbia gasta até o VO₂ atingir o platô.','Definição — McArdle'))
B.append('<p>Reservas de fosfagênio (McArdle): cada kg de músculo estoca ~<strong>5 mmol de ATP + 15 mmol de PCr</strong>. Com 20 kg de músculo ativo, isso banca ~6–8 s de sprint máximo. A creatina quinase regula a hidrólise de PCr para ressintetizar ATP.</p>')

# 6 · Steady rate + EPOC
B.append(sec('06','Estado estável e recuperação','Steady-rate e EPOC (dívida de O₂)'))
B.append('<p>Quando a demanda é submáxima e o O₂ passa a suprir todo o custo, atinge-se o <strong>estado estável (steady-rate)</strong> — VO₂ constante, lactato estabilizado. Acima do limiar, o VO₂ não estabiliza (domínio severo).</p>')
B.append('<p>Na recuperação, o VO₂ permanece elevado acima do repouso: é o <strong>EPOC</strong> (excess post-exercise oxygen consumption), o antigo "débito de O₂". Serve para ressintetizar ATP-PCr, remover/converter lactato, reoxigenar mioglobina e hemoglobina, e cobrir o custo elevado de temperatura, catecolaminas e ventilação. Tem fase rápida (aláctica, minutos) e lenta (horas).</p>')
B.append(prova('Déficit de O₂ = no <strong>início</strong> (energia anaeróbia adiantada). EPOC = na <strong>recuperação</strong> (O₂ "pago" a mais). Não são numericamente iguais: o EPOC costuma superar o déficit por causa dos custos térmico, hormonal e ventilatório do pós-esforço.'))

# 7 · Determinantes / limitação
B.append(sec('07','O que fixa o teto','Determinantes e limitação do VO₂máx'))
B.append(table(['Fator','Efeito no VO₂máx'],
    [['Débito cardíaco máximo','<strong>Principal limitante</strong> no saudável (Fick).'],
     ['Volume sistólico','Maior determinante da diferença entre pessoas e do ganho com treino.'],
     ['Massa e tipo de músculo','Mais massa ativa e mais fibras oxidativas → maior extração.'],
     ['Hemoglobina / volume sanguíneo','↑ transporte de O₂ (base do doping sanguíneo/altitude).'],
     ['Densidade capilar e mitocondrial','↑ extração periférica (dif a-v).'],
     ['Idade / sexo / genética','Declínio com a idade; diferença por sexo é quantitativa.']]))
B.append(prova('A diferença de VO₂máx entre <strong>sexos</strong> é <strong>quantitativa</strong> (massa muscular, hemoglobina, volume sistólico), não qualitativa — a fisiologia é a mesma. Ajustado para massa magra, a diferença encolhe muito.'))

# 8 · Aplicação clínica
B.append(sec('08','Do laboratório à prova','VO₂ pico na prática — Weber e prognóstico'))
B.append('<p>Na ergoespirometria, o VO₂ pico estratifica gravidade e prognóstico, sobretudo na insuficiência cardíaca.</p>')
B.append(table(['Classe de Weber','VO₂ pico (mL/kg/min)','Gravidade'],
    [['A','&gt; 20','Leve / normal'],['B','16–20','Leve a moderada'],
     ['C','10–16','Moderada a grave'],['D','&lt; 10','Grave']]))
B.append(bullets([
    '<strong>VO₂ pico &lt; 14</strong> mL/kg/min (ou &lt;12 se em betabloqueador) = critério para <strong>transplante cardíaco</strong>.',
    'O <strong>slope V̇E/V̇CO₂</strong> (eficiência ventilatória) soma-se ao VO₂ pico como preditor — quanto maior, pior.',
    'Cada MET a mais de capacidade funcional reduz a mortalidade em ~12%; capacidade funcional é preditor prognóstico mais forte que o infra de ST.']))
B.append('</section>')

# FLASHCARDS
B.append(sec('#','A prova crava','Flashcards de números-chave'))
B.append('<p class="lede">Tape a coluna da direita e responda em voz alta.</p>')
B.append(flash('VO₂máx & Fick',[
    ('Equação de Fick','V̇O₂ = (FC × VS) × dif(a-v)O₂'),
    ('1 MET','3,5 mL O₂/kg/min'),
    ('Critério de platô (VO₂máx)','↑carga sem ↑VO₂ (&lt;150 mL/min)'),
    ('R (RER) no esforço máximo','&gt; 1,10–1,15'),
    ('Limitante do VO₂máx no saudável','Débito cardíaco (central)'),
    ('Diferença de VO₂máx por sexo','Quantitativa (não qualitativa)')]))
B.append(flash('Hemodinâmica repouso → máximo',[
    ('Débito cardíaco','~5 → 20–40 L/min'),
    ('Frequência cardíaca','~65 → ~190–200 bpm'),
    ('Volume sistólico','~75 → 100–140 mL (platô ~40–60% VO₂máx)'),
    ('Dif(a-v)O₂','~4–5 → ~15–17 mL/100 mL'),
    ('Conteúdo arterial de O₂','~20 mL O₂/100 mL')]))
B.append(flash('Cinética e recuperação (McArdle)',[
    ('Déficit de O₂','anaeróbio no INÍCIO do exercício'),
    ('EPOC / dívida de O₂','O₂ extra na RECUPERAÇÃO'),
    ('Estoque de fosfagênio','~5 mmol ATP + 15 mmol PCr por kg músculo'),
    ('Duração do sprint máximo (ATP-PCr)','~6–8 s'),
    ('Enzima da hidrólise de PCr','creatina quinase')]))
B.append(flash('Weber / prognóstico',[
    ('Weber A / B / C / D','&gt;20 / 16–20 / 10–16 / &lt;10 mL/kg/min'),
    ('Transplante cardíaco','VO₂ pico &lt;14 (&lt;12 se β-bloq)'),
    ('Eficiência ventilatória','slope V̇E/V̇CO₂ (↑ = pior)'),
    ('Cada MET a mais','~12% menos mortalidade')]))
B.append('</section>')

head=('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'
      '<meta name="viewport" content="width=device-width, initial-scale=1">'
      '<title>Fisiologia Essencial · VO₂máx &amp; Cardiovascular</title>'
      '<link rel="stylesheet" href="clareza.css">'
      '<style>h3{font-family:"Playfair Display",Georgia,serif;font-size:17px;color:var(--ink,#1c1c1a);margin:20px 0 6px;font-weight:700}.recall .q{font-size:13px}</style>'
      '</head><body><div class="doc">'
      '<div class="eyebrow">Revisão TEME · Fisiologia do exercício · Resumo do resumo</div>'
      '<div class="cover-rule"></div>'
      '<h1 class="cover-title">VO₂máx &amp; Sistema Cardiovascular</h1>'
      '<p class="cover-sub">O teto aeróbio decomposto pela equação de Fick — transporte central × extração periférica.</p>'
      '<p class="lede">Base: <strong>McArdle, Katch &amp; Katch — Essentials of Exercise Physiology</strong> (Cap. 6, transferência de energia no exercício) + Fick/Weber do nosso material. Foco no que a prova cobra: VO₂máx, débito cardíaco, diferença arteriovenosa, cinética do O₂ e prognóstico.</p>')
refs=('<div class="refs"><div class="eyebrow" style="margin-bottom:8px">Base</div><ol>'
      '<li>McArdle WD, Katch FI, Katch VL. <em>Essentials of Exercise Physiology</em> — Cap. 6 (Human Energy Transfer During Exercise), digitalizado na biblioteca do sistema.</li>'
      '<li>Princípio de Fick, classificação de Weber e critérios de VO₂máx — ancorados nas questões de ergoespirometria das provas 2022–2025 (ver revisão da Aula 05).</li>'
      '</ol><div class="foot">Revisão TEME · Fisiologia Essencial · VO₂máx &amp; Cardiovascular · Design Clareza</div></div>')
out=head+''.join(B)+refs+'</div></body></html>'
io.open('TEME-Revisao-FisiologiaVO2.clareza.html','w',encoding='utf-8').write(out)
print('gerado TEME-Revisao-FisiologiaVO2.clareza.html',len(out),'bytes')
