# -*- coding: utf-8 -*-
# Gera PHSLS-Material-Denso.clareza.html (design Clareza) a partir do material denso do PHSLS.
import io, html

def esc(s): return html.escape(str(s), quote=False)

def sec(num, eyebrow, title):
    return ('<section class="section"><div class="sec-head"><div class="sec-num">%s</div>'
            '<div class="sec-titles"><div class="sec-eyebrow">%s</div>'
            '<h2 class="sec-title">%s</h2></div></div>' % (esc(num), esc(eyebrow), title))

def prova(txt):
    return '<div class="card card--prova"><div class="k">Ponto de prova</div><p>%s</p></div>' % txt

def warn(txt, k="Cuidado"):
    return '<div class="card card--warn"><div class="k">%s</div><p>%s</p></div>' % (esc(k), txt)

def info(txt, k="Princípio"):
    return '<div class="card card--info"><div class="k">%s</div><p>%s</p></div>' % (esc(k), txt)

def anchor(txt, k="Frase-âncora"):
    return '<div class="card card--interp"><div class="k">%s</div><p>%s</p></div>' % (esc(k), txt)

def table(headers, rows):
    h = '<table class="data"><thead><tr>'
    for c in headers: h += '<th>%s</th>' % c
    h += '</tr></thead><tbody>'
    for i, r in enumerate(rows):
        z = ' class="zebra"' if i % 2 else ''
        h += '<tr%s>' % z
        for c in r: h += '<td>%s</td>' % c
        h += '</tr>'
    return h + '</tbody></table>'

def bullets(items):
    return '<ul class="clean" style="margin:8px 0 0;padding-left:20px;line-height:1.6">' + \
           ''.join('<li style="margin-bottom:5px">%s</li>' % b for b in items) + '</ul>'

def flashblock(title, pairs):
    h = '<div class="recall"><div class="q" style="font-weight:700;background:#efe7d6;border-color:#e0d3b3">%s</div>' % esc(title)
    for q, a in pairs:
        h += '<div class="q"><strong>%s</strong> &nbsp;→&nbsp; %s</div>' % (q, a)
    return h + '</div>'

B = []  # body

# ============ MÓDULO 1 ============
B.append(sec('01', 'Dr. Gustavo Starling Torres', 'Módulo 1 · Bases do APH Esportivo'))
B.append('<p class="lede">Preparação do local, avaliação primária XABCDE, PCR e morte súbita no esporte.</p>')

B.append('<h3>1.1 Urgência × Emergência</h3>')
B.append(table(['Critério', 'Urgência', 'Emergência'],
    [['Risco de morte', 'Não iminente', '<strong>Iminente</strong>'],
     ['Tempo de resolução', 'Horas a dias', '<strong>Minutos</strong>'],
     ['Atendimento', 'O mais rápido possível', '<strong>Imediato</strong>']]))
B.append(prova('O que separa os dois é o <strong>risco de morte iminente</strong> e a janela de tempo: emergência = minutos, atendimento imediato; urgência = horas/dias, o mais rápido possível.'))

B.append('<h3>1.2 Objetivos do APH esportivo</h3>')
B.append(bullets([
    '<strong>Segurança de cena</strong> — condição para qualquer atendimento.',
    'Intervenções protocolares, eficientes, no menor tempo possível.',
    'Superar o ambiente hostil (esportes radicais).',
    'Entregar a vítima ao serviço de referência em condições adequadas para o tratamento definitivo.']))

B.append('<h3>1.3 Preparação do local e responsabilidades do médico</h3>')
B.append('<p>Não há plano único: cada evento tem local, fatores ambientais, gesto esportivo/mecanismo de lesão e gerência de staff próprios. Esportes de trauma neurológico/musculoesquelético grave (combate, hóquei no gelo, alta velocidade) exigem atenção especial. As reuniões de planejamento pré-evento ocorrem com antecedência, com equipe médica e organização juntas.</p>')
B.append(table(['#', 'Responsabilidades do médico responsável'],
    [['1', 'Equipamentos necessários'], ['2', 'Recrutar equipes treinadas'],
     ['3', 'Protocolos e treinamentos periódicos'], ['4', 'Comunicação e logística'],
     ['5', 'Transporte e remoção'], ['6', 'Hospital terciário de referência']]))

B.append('<h3>1.4 Kit — itens comuns a todos os eventos</h3>')
B.append('<p>Além de EPI e insumos, memorize os <strong>cinco itens de trauma</strong> comuns a qualquer evento: <strong>colar cervical, prancha rígida, mala de trauma, mala de vias aéreas e medicamentos</strong>. Confira sempre ambulâncias e postos de atendimento.</p>')

B.append('<h3>1.5 As 5 armadilhas do atendimento</h3>')
B.append(table(['#', 'Armadilha', 'Por que compromete'],
    [['1', 'Abordagem', 'Técnica inadequada à vítima e à cena.'],
     ['2', 'Vestimentas', 'Uniforme não apropriado / sem identificação da equipe.'],
     ['3', 'Falta de treinamento', 'Equipe sem preparo protocolar reage mal sob pressão.'],
     ['4', 'Falta de integração', 'Funções mal definidas e comunicação frágil.'],
     ['5', 'Posicionamento', 'Materiais e ambulâncias mal posicionados.']]))

B.append('<h3>1.6 Avaliação primária — a sequência XABCDE</h3>')
B.append('<p>Cada letra é uma prioridade avaliada e tratada na ordem. <em>“Diagnosticou agora, trata agora”</em>: só avança quando o passo anterior está controlado. O <strong>X vem antes do A</strong> — exsanguinação externa mata mais rápido que via aérea obstruída.</p>')
B.append(table(['Letra', 'O que avaliar / fazer'],
    [['<strong>X</strong>', 'Hemorragia catastrófica — controlar exsanguinação externa ANTES da via aérea.'],
     ['<strong>A</strong>', 'Vias aéreas + controle cervical. Responsividade (tátil/verbal), cavidade oral, manobra de liberação. Observar desvio de traqueia, turgência jugular, enfisema subcutâneo.'],
     ['<strong>B</strong>', 'Ventilação. FR, esforço/amplitude/ritmo, O₂ se necessário. Consciente = cateter/máscara; inconsciente = cânula de Guedel + BVM (Ambu).'],
     ['<strong>C</strong>', 'Circulação. Hemorragias visíveis/ocultas, pele (cor/temperatura), pulsos central × periférico, perfusão capilar.'],
     ['<strong>D</strong>', 'Disfunção neurológica. Glasgow, pupilas (tamanho/simetria/reação), função sensitivo-motora dos membros.'],
     ['<strong>E</strong>', 'Exposição. Exame de cabeça a membros; prevenir hipotermia.']]))
B.append(prova('Pele <strong>diaforética</strong> (úmida/pegajosa) = choque <strong>hipovolêmico</strong>. Pele <strong>seca</strong> = choque <strong>neurogênico</strong> (lesão médulo-espinhal). Um único achado da pele muda a hipótese e a conduta. Na vítima inconsciente, via aérea = Guedel + BVM. Em cenário de RCP, a lógica vira <strong>C-A-B</strong> (compressões primeiro).'))

B.append('<h3>1.7 Coluna, pelve e movimentação para a prancha</h3>')
B.append(bullets([
    'Cuidado no manuseio; prevenir movimentos ativos da vítima (cabeça e pescoço).',
    'Estabilização alinhada e pélvica se necessária; corpo sempre alinhado.',
    'Maca cesto <strong>“padrão FIFA”</strong> — recurso de remoção consagrado (Copas, Libertadores, Brasileirão).',
    'Movimentação solo→prancha: pessoa apropriada lidera · equipe ciente das lesões antes · alinhar na prancha · reavaliar depois de posicionada.']))

B.append('<h3>1.8 PCR — as três fases (a prioridade muda no tempo)</h3>')
B.append(table(['Fase', 'Janela', 'Prioridade'],
    [['Elétrica', '0–4 min', '<strong>CHOQUE (DEA)</strong> — desfibrilação precoce'],
     ['Circulatória', '4–10 min', '<strong>RCP</strong> — compressões de qualidade'],
     ['Mista / metabólica', '10–20 min', 'RCP + SAV']]))
B.append(prova('Na fase elétrica (&lt;4 min), a prioridade é <strong>desfibrilar</strong>. RCP eficiente + DEA em &lt;4 min e SAV em &lt;8 min mudam a sobrevida — ~43% das PCRs são revertidas (5–25% recebem alta).'))

B.append('<h3>1.9 Reconhecer PCR e respiração agônica (gasping)</h3>')
B.append('<p>PCR = vítima <strong>não responde</strong>, <strong>não respira ou tem gasping</strong>, e <strong>não tem pulso</strong>. Socorrista treinado checa pulso e respiração simultaneamente; pulso carotídeo por no máximo <strong>10 s</strong>. O gasping (movimentos assíncronos, curtos, seguidos de apneia) <strong>NÃO é respiração normal</strong> — é indicação para iniciar RCP.</p>')
B.append(table(['Achado', 'Conduta'],
    [['Pulso ausente', 'RCP 30:2 até chegar DEA / SAV.'],
     ['Pulso presente, sem ventilação', 'Abrir via aérea + ventilação de resgate 1 a cada 6 s; checar pulso a cada minuto.']]))

B.append('<h3>1.10 RCP de alta qualidade (C-A-B) — os 4 componentes de prova</h3>')
B.append(table(['Componente', 'Padrão'],
    [['Relação', '<strong>30:2</strong> (1 socorrista, sem via aérea avançada). Cada ventilação em 1 s, elevando o tórax.'],
     ['Frequência', '<strong>100–120/min</strong> (100 = “Stayin’ Alive” · 120 = Marcha Imperial)'],
     ['Profundidade', '<strong>5–6 cm</strong> (5 cm, não exceder 6). Metade inferior do esterno, 2 mãos.'],
     ['Retorno / pausas', 'Retorno total do tórax (não se apoiar) · interrupções &lt;10 s.']]))

B.append('<h3>1.11 Morte súbita no esporte e protocolo FIFA</h3>')
B.append('<p>Incidência <strong>0,5–2,1/100 mil/ano</strong>; a maioria por arritmia maligna — <strong>~84% em ritmos chocáveis</strong>, o que faz do DEA o determinante entre reversão e óbito.</p>')
B.append(bullets([
    'Jogador que colapsa <strong>sem contato</strong> (com outro jogador ou bola em movimento) = considerar <strong>PCS</strong> (parada cardiorrespiratória súbita) até prova em contrário.',
    'Gasping ocorre nos primeiros minutos e não é respiração; após 60–90 s toda respiração cessa. Não espere — RCP + DEA.',
    'Atividade tipo convulsão (movimentos involuntários) não deve ser confundida com crise convulsiva — considere PCS.']))
B.append(prova('Jogador que colapsa <strong>sem contato = PCS</strong> até prova em contrário. Sem DEA, morte súbita = óbito.'))

B.append('<h3>1.12 Comunicação — passagem de caso e SAMPLA</h3>')
B.append('<p>Comunicação em <strong>cadeia fechada</strong> (feedback) com a equipe; com a vítima, linguagem simples. Passagem de caso: incidente/mecanismo → estado inicial → lesões/tratamentos → estado atual → SAMPLA.</p>')
B.append(table(['Letra', 'SAMPLA'],
    [['S', 'Sinais e sintomas'], ['A', 'Alergias'], ['M', 'Medicamentos em uso'],
     ['P', 'Passado médico'], ['L', 'Líquidos/alimentos (última ingestão)'], ['A', 'Ambiente/eventos do agravo']]))
B.append('</section>')

# ============ MÓDULO 2 ============
B.append(sec('02', 'Dr. Fernando Hess C. Melo · Consenso de Amsterdã 2023', 'Módulo 2 · Concussão Cerebral no Esporte'))

B.append('<h3>2.1 O que é — e as armadilhas de diagnóstico</h3>')
B.append('<p>Lesão cerebral traumática por golpe direto ou indireto na cabeça, pescoço ou corpo, com força transmitida ao cérebro. Dispara uma <strong>cascata neurometabólica</strong> (não estrutural). Sintomas surgem imediatamente ou em minutos/horas e em geral resolvem em dias. É <strong>diagnóstico clínico e de exclusão</strong>.</p>')
B.append(table(['Característica', 'O que significa na prova'],
    [['Mecanismo', 'Direto ou indireto — <strong>não precisa bater a cabeça</strong>.'],
     ['Perda de consciência', '<strong>70% ocorrem SEM</strong> perda de consciência.'],
     ['Neuroimagem', 'TC/RM estruturais <strong>normais</strong> — lesão funcional.'],
     ['Diagnóstico', 'Clínico e de exclusão; pode ser difícil reconhecer.']]))
B.append(prova('<strong>70% das concussões ocorrem sem perda de consciência</strong> e a neuroimagem é normal. Esperar desmaio ou TC alterada é a armadilha que deixa passar a concussão.'))

B.append('<h3>2.2 Cascata neurometabólica (por que os sintomas flutuam)</h3>')
B.append('<p>Efluxo de K⁺ (despolarização + liberação de glutamato) → influxo de Ca²⁺ → <strong>crise energética</strong> (hiperglicólise para repor ATP num momento de fluxo sanguíneo reduzido) → disfunção mitocondrial e lesão axonal secundária. A célula fica vulnerável por dias — <strong>a recuperação clínica pode preceder a fisiológica</strong>. É a base da <strong>síndrome do segundo impacto</strong>: janela de vulnerabilidade em que um novo trauma pode ser catastrófico.</p>')

B.append('<h3>2.3 Riscos de curto e longo prazo</h3>')
B.append(table(['Complicação', 'Descrição'],
    [['Síndrome pós-concussão', 'Sintomas &gt;4 semanas: cefaleia, tontura, névoa mental, sono/humor.'],
     ['Síndrome do segundo impacto', 'Novo trauma antes da recuperação → edema cerebral catastrófico.'],
     ['Encefalopatia traumática crônica (CTE)', 'Diagnóstico neuropatológico por exposição repetida a impactos.'],
     ['Neurodegeneração', 'Associação relatada com Parkinson, Alzheimer e ELA.']]))
B.append(anchor('<em>“Nem sempre teremos uma segunda chance.”</em> — o custo de perder uma concussão é assimétrico: errar para menos pode ser irreversível.'))

B.append('<h3>2.4 Reconhecimento em campo (CRT6) — <em>Recognise &amp; Remove</em></h3>')
B.append('<p>O <strong>CRT6</strong> (Concussion Recognition Tool) é para <strong>leigos</strong>: identifica e retira — não diagnostica. Suspeite quando o atleta parece <strong>“diferente do habitual”</strong>. Sinais visíveis: não responsivo/imóvel, confusão, desequilíbrio/ataxia, olhar vago, lentidão para se levantar, dificuldade de responder, deformidade craniofacial. Procure ativamente — os sintomas flutuam e podem surgir minutos a horas depois.</p>')
B.append(warn('<strong>Red flags</strong> (qualquer uma → ambulância / emergência): dor ou rigidez cervical · diplopia / perda de visão · fraqueza ou parestesia em membros · cefaleia crescente/intensa · convulsão · perda de consciência · queda do nível de consciência (sonolência) · vômitos repetidos · agitação/agressividade crescente · deformidade do crânio.<br>Com red flag: <strong>assuma lesão medular, não mova o atleta e não retire o capacete</strong> sem treino.', 'Red flags'))
B.append(prova('Qualquer suspeita → <strong>remover imediatamente e NÃO retornar no mesmo dia</strong> a atividade com risco de contato/queda/colisão — mesmo se os sintomas se resolverem. Não deixar o atleta sozinho nas primeiras <strong>3 horas</strong>.'))

B.append('<h3>2.5 Ferramentas por quem usa e quando (Amsterdã 2023)</h3>')
B.append(table(['Ferramenta', 'Quem usa', 'Quando', 'Para quê'],
    [['CRT6', 'Leigos', 'Imediato, em campo', 'Identificar e retirar (não diagnostica).'],
     ['SCAT6', 'Profissional', 'Beira do campo · ≤72 h', 'Avaliação multimodal aguda (Maddocks, memória, concentração, equilíbrio).'],
     ['SCOAT6', 'Profissional', 'Consultório · ≥72 h', 'Avaliação seriada subaguda (PA em 2 posições, cervical, VOMS, marcha).'],
     ['Child SCAT6/SCOAT6', 'Profissional', 'Crianças 8–12 anos', 'Versões pediátricas (relato da criança e dos pais).'],
     ['VOMS', 'Profissional', '~3 min', 'Rastreio vestíbulo-óculo-motor; integrado ao SCOAT6.']]))
B.append(info('<strong>CRT6</strong> = identificar (leigo) · <strong>SCAT6</strong> = beira do campo (agudo ≤72 h) · <strong>SCOAT6</strong> = consultório (subagudo ≥72 h). Testes computadorizados comparam a um baseline, mas nunca decidem manejo isoladamente.', 'Regra'))

B.append('<h3>2.6 Retorno ao esporte (RTS) — 6 passos, ≥24 h cada</h3>')
B.append(table(['Passo', 'Atividade'],
    [['1', 'Atividade limitada por sintomas (repouso relativo, caminhar).'],
     ['2', 'Aeróbico leve — <strong>2A ≈55%</strong>, <strong>2B ≈70% FCmáx</strong> (bike/caminhada).'],
     ['3', 'Específico do esporte (corrida, mudança de direção), <strong>sem contato</strong>.'],
     ['4', 'Treino sem contato — drills mais intensos, reintegração. <em>(exige liberação médica)</em>'],
     ['5', 'Treino com contato total (após liberação).'],
     ['6', 'Retorno ao jogo — aptidão por escrito.']]))
B.append(prova('Só progride se <strong>assintomático</strong>. Exacerbação mais que leve/breve (aumento <strong>&gt;2 pontos</strong> numa escala 0–10, ou <strong>&gt;1 h</strong>) manda voltar um degrau. Passos 4–6 só após resolução completa, inclusive sob esforço e sob carga cognitiva. Retorno típico ~1 mês, mas individual. Antes do esporte, completar o <em>return-to-learn</em> (escola/trabalho).'))

B.append('<h3>2.7 Critérios de liberação (os 5 juntos)</h3>')
B.append(table(['Critério', 'Detalhe'],
    [['Sem medicamentos', 'Nada que mascare sintomas.'],
     ['Assintomático em repouso', 'Resolução dos sintomas em repouso.'],
     ['Assintomático sob carga cognitiva', 'Sem sintomas durante/após esforço mental.'],
     ['Assintomático sob exercício', 'Sem sintomas com/após esforço físico máximo.'],
     ['Avaliação normal', 'Exame clínico e testes normais (vs. baseline).']]))
B.append(info('Fratura maleolar ≈ 3 meses · doença febril ≈ 5 dias · miocardiopatia hipertrófica = inapto · <strong>concussão = “quanto tempo for necessário”</strong>. Ninguém apressa a consolidação de um osso — não se negocia com o cérebro.'))
B.append('</section>')

# ============ MÓDULO 3 ============
B.append(sec('03', 'Dr. Hassan A. Yassine Neto · ACSM 2021 / AHA 2020-2025', 'Módulo 3 · APH em Ambientes Extremos'))

B.append('<h3 style="color:var(--terra)">Parte A — Lesões por calor</h3>')
B.append('<h3>3.1 Termorregulação e IBUTG</h3>')
B.append('<p>Quatro vias de dissipação: <strong>evaporação</strong> (domina no exercício; suor evaporado retira ~0,58 kcal/g; bloqueada pela umidade), radiação, convecção e condução. No calor úmido o ambiente saturado desliga o motor evaporativo. O <strong>IBUTG</strong> (Índice de Bulbo Úmido Termômetro de Globo) integra temperatura, umidade, vento e radiação — o semáforo térmico.</p>')
B.append(table(['IBUTG', 'Zona', 'Conduta'],
    [['≤22,2 °C', '🟢 Verde', 'Risco baixo. Atividade normal.'],
     ['22,3–25,6 °C', '🟡 Amarelo', 'Risco moderado. ↑ descanso e hidratação.'],
     ['27,9–30,0 °C', '🔴 Vermelho', 'Risco altíssimo. ↓ intensidade; vigiar risco.'],
     ['≥32,3 °C', '⚫ Preto', 'Cancelar exercício extremo (incompensável).']]))

B.append('<h3>3.2 Golpe de calor (T&gt;40 °C) — cascata e diagnóstico</h3>')
B.append('<p>Acima de 40 °C, destruição em 4 fases: colapso termorregulatório → lesão celular direta (desnaturação proteica, queda de ATP) → tempestade inflamatória (IL-1, IL-6, TNF-α) → falência múltipla (edema/coma, rabdomiólise, NTA, translocação intestinal/sepse).</p>')
B.append(table(['Condição', 'Temp. central', 'SNC', 'Ação imediata'],
    [['Câimbras térmicas', 'Normal', 'Lúcido', 'Repouso, alongamento, sódio oral.'],
     ['Síncope térmica', 'Normal', 'Recupera deitado', 'Elevar pernas, reidratar.'],
     ['Exaustão térmica', '&lt;40 °C', 'Preservado/fadiga', 'Parar, resfriar, fluidos VO/IV.'],
     ['<strong>Golpe de calor</strong>', '<strong>&gt;40 °C</strong>', '<strong>ALTERADO</strong>', '<strong>RESFRIAMENTO AGRESSIVO IMEDIATO.</strong>']]))
B.append(prova('Golpe de calor = <strong>T&gt;40 °C + SNC alterado</strong> (confusão, coma, convulsão). Confirmação pela temperatura <strong>RETAL</strong> — timpânica, axilar e oral subestimam e mascaram a emergência.'))

B.append('<h3>3.3 Resfrie primeiro, transporte depois</h3>')
B.append(table(['Trauma padrão', 'Golpe de calor'],
    [['<em>Scoop and run</em> — transporte imediato.', '<strong><em>Stay and cool</em></strong> — resfriar no local.'],
     ['Tempo de trânsito é risco aceitável.', 'Transporte quente sem resfriar é frequentemente fatal.'],
     ['Prioridade: chegar ao hospital.', 'Prioridade: retal &lt;38,9 °C antes de sair.']]))
B.append(prova('Imersão precoce em água gelada reduz a mortalidade do golpe de calor de <strong>~50% para &lt;5%</strong>. Diagnóstico exige temperatura retal &gt;40 °C.'))

B.append('<h3>3.4 Imersão em água gelada — alvo e freio</h3>')
B.append(table(['Parâmetro', 'Valor'],
    [['Água', '~2 °C a 15 °C.'], ['Ritmo', '≈ −0,2 °C por minuto.'],
     ['Alvo', '<strong>Retal &lt;38,9 °C em até 30 min.</strong>'],
     ['Freio (<em>stop threshold</em>)', 'Parar em <strong>38,6 °C</strong> — evita reversão hipotérmica.']]))

B.append('<h3>3.5 Hiponatremia associada ao exercício (EAH) e prevenção</h3>')
B.append('<p>Beber além da perda dilui o sódio (EAH; forma grave com encefalopatia = EAHE). Defesa é <strong>hidratação tática, não máxima</strong>: <strong>400–800 mL/h com 20–30 mmol/L de sódio</strong>. Regra de ouro: <strong>nunca perder &gt;2% do peso corporal</strong> — nem por desidratação, nem por sobre-hidratação. Aclimatação: <strong>7–14 dias</strong> de exposição gradual.</p>')

B.append('<h3 style="color:var(--terra)">Parte B — Lesões por frio</h3>')
B.append('<h3>3.6 Balança térmica, Wind Chill e espectro clínico</h3>')
B.append('<p>Termogênese por calafrios cessa <strong>~31 °C</strong> por esgotamento. Roupa molhada/imersão perde calor até <strong>25× mais rápido</strong> (condução). Wind Chill: −10 °C com vento 30 km/h ≈ sensação −20 °C.</p>')
B.append(table(['Injúria', 'Natureza', 'Congela o tecido?'],
    [['Hipotermia acidental', 'Sistêmica — temp. central &lt;35 °C.', 'Não.'],
     ['NFCI (não-congelante)', 'Local (perniose, pé de trincheira). Frio úmido &gt;0 °C, tecido &lt;15 °C.', 'Não.'],
     ['Congelamento (frostbite)', 'Local. Morte celular por cristais de gelo.', '<strong>Sim.</strong>']]))
B.append(prova('<strong>Paradoxo da sobrevivência:</strong> a vasoconstrição periférica salva o núcleo (cérebro/coração) mas condena as extremidades à isquemia/frostbite. E <strong>“ninguém está morto até estar quente e morto”</strong>: na morte aparente (&lt;24 °C) reavalie rigorosamente antes de declarar óbito.'))

B.append('<h3>3.7 Estadiamento da hipotermia (marco = tremores cessam)</h3>')
B.append(table(['Estágio', 'Temp.', 'Clínica'],
    [['Leve', '35–32 °C', 'Consciência plena, tremores rigorosos, autocuidado mantido.'],
     ['Moderada', '32–28 °C', 'Consciência comprometida; <strong>tremores cessam (~32 °C = falência metabólica)</strong>.'],
     ['Grave', '&lt;28 °C', 'Inconsciência, sinais vitais mínimos, alto risco de FV.'],
     ['Morte aparente', '&lt;24 °C', 'Ausência de sinais vitais — avaliar rigorosamente antes do óbito.']]))

B.append('<h3>3.8 Frostbite — 4 graus e reaquecimento</h3>')
B.append('<p>Bolha <strong>clara = superficial (grau 2)</strong>; <strong>hemorrágica = profunda (grau 3)</strong>. Grau 1 = epiderme (pele cérea, dormência); grau 4 = subcutâneo/músculo/osso (risco de amputação). Lesão em 3 tempos — o <strong>reaquecimento (reperfusão) é tão destrutivo quanto o gelo</strong>.</p>')
B.append(table(['✅ Fazer', '⛔ Jamais fazer'],
    [['Remover roupas molhadas; reaquecer lento <strong>0,75–1,0 °C/h</strong>.', 'Aquecer periferia antes do centro (<em>afterdrop</em>).'],
     ['Frostbite: imersão em água morna <strong>37–39 °C, 15–30 min</strong>, com analgesia prévia.', 'Fogueira / aquecedor direto / bolsa muito quente (queima tecido insensível).'],
     ['Manuseio <strong>ultra-suave</strong> (miocárdio frio = risco de FV).', 'Esfregar/massagear área congelada; recongelar.'],
     ['Na hipotermia grave, checar pulso/respiração por <strong>até 1 min</strong> antes de comprimir.', 'Movimentos bruscos.']]))
B.append(prova('As duas travas do frio: <strong>manuseio ultra-suave</strong> (risco de FV) e <strong>reaquecimento 0,75–1,0 °C/h</strong>. Arritmias são comuns durante o reaquecimento — monitorize.'))
B.append('</section>')

# ============ MÓDULO 4 ============
B.append(sec('04', 'Dr. Hassan A. Yassine Neto · SOBRASA / Szpilman · AHA 2025', 'Módulo 4 · Afogamento em Eventos Esportivos'))

B.append('<h3>4.1 Terminologia que cai na prova</h3>')
B.append(table(['Termo', 'Definição'],
    [['Afogamento', 'Aspiração de líquido não corporal por submersão/imersão.'],
     ['Resgate', 'Vítima removida da água <strong>sem sinais de aspiração — não é afogado</strong>.'],
     ['Óbito', 'Submersão &gt;1 h ou sinais irreversíveis (rigor mortis, decomposição, livores).']]))
B.append(prova('<strong>Resgate ≠ afogamento.</strong> Sem tosse, espuma ou dispneia, a vítima é avaliada e liberada no local — atenção apenas a comorbidades (álcool, convulsão, cardiopatia).'))

B.append('<h3>4.2 Epidemiologia e DUBB</h3>')
B.append('<p>Brasil: <strong>~6.500 óbitos/ano</strong> (≈6/dia); <strong>80% homens jovens</strong> (15–35 a); 85–90% em águas naturais; <strong>94% evitáveis</strong>. DUBB (apneia subaquática perigosa) atinge nadadores saudáveis/experientes: hiperventilação reduz o CO₂ e atrasa o estímulo de respirar → apneia → submersão → hipóxia → perda de consciência.</p>')
B.append(anchor('<em>“Afogamento não é acidente, não acontece por acaso, tem prevenção — e esta é a melhor forma de tratamento.”</em> — Szpilman, 2012'))

B.append('<h3>4.3 Fisiopatologia e síndrome de imersão</h3>')
B.append('<p>Aspiração → laringoespasmo → hipóxia + apneia → bradicardia → AESP → assistolia. A água inativa o surfactante → colabamento alveolar, shunt e hipoxemia refratária. Por ser <strong>primariamente hipóxico, oxigenar/ventilar tem prioridade absoluta</strong>. <strong>Síndrome de imersão</strong>: síncope por arritmia ao entrar em água ≥5 °C abaixo da temperatura corporal (pode ocorrer até a 31 °C) → prevenir molhando face/cabeça antes de entrar.</p>')

B.append('<h3>4.4 Triagem de Szpilman — 6 graus (SOBRASA)</h3>')
B.append('<p>Bifurcações objetivas: a <strong>ausculta</strong> separa 1–2; a <strong>pressão arterial</strong> separa 3–4; o <strong>pulso/respiração</strong> separam 5–6.</p>')
B.append(table(['Grau', 'Características', 'Conduta'],
    [['Resgate', 'Sem tosse/queixas', 'Dispensado em cena.'],
     ['1', 'Tosse, ausculta normal', 'Observação (sem O₂).'],
     ['2', 'Poucos estertores', 'Cateter nasal de O₂.'],
     ['3', 'Estertores difusos · <strong>PA normal</strong>', 'Máscara O₂ 15 L/min (IOT+VM se SatO₂&lt;90%). <strong>Sem volume.</strong>'],
     ['4', 'Estertores difusos · <strong>hipotensão</strong>', 'Máscara O₂ 15 L/min + <strong>volume IV</strong>.'],
     ['5', 'Parada respiratória (com pulso)', 'TOT + VM / ventilação de resgate.'],
     ['6', 'PCR', 'RCP (30:2) + DEA.'],
     ['Óbito', 'Submersão &gt;1 h / rigor mortis', 'Não iniciar RCP (IML).']]))
B.append(prova('Graus <strong>3 e 4 têm a MESMA ausculta</strong> — o que os separa é a <strong>PA</strong> (3 = normal, 4 = hipotensão). No grau 3 <strong>não se dá volume</strong>. Após RCP bem-sucedida (grau 6), trate como grau 4 e vigie: nova parada pode ocorrer nos primeiros 30 min.'))

B.append('<h3>4.5 RCP no afogamento (Grau 6) — A-B-C, não C-A-B</h3>')
B.append(bullets([
    '<strong>A-B-C</strong>: comece por 2 (até 10) ventilações — a causa é <strong>hipóxica</strong>. Depois 30:2 (sem via aérea avançada).',
    'Compressões 5–6 cm, 100–120/min, retorno total; troca de compressor a cada 2 min.',
    '<strong>Não comprimir o abdome</strong> — 86% vomitam.',
    'DEA se disponível. Epinefrina 1 mg IV/IO a cada 3–5 min; amiodarona 300 mg → 150 mg.',
    'Inicie RCP se submersão &lt;1 h (ou desconhecida) sem rigidez cadavérica/decomposição/livores.']))
B.append(prova('<strong>“Ninguém está morto até estar quente e morto.”</strong> Mantenha RCP até temperatura corporal <strong>&gt;34 °C e &lt;37,5 °C</strong> (AHA 2025). Nenhum índice atual é confiável para interromper RCP no afogado hipotérmico.'))

B.append('<h3>4.6 DEA em ambiente molhado</h3>')
B.append(bullets([
    'Remova a vítima da água → superfície seca e isolante.',
    'Seque o tórax antes dos eletrodos; ninguém toca a vítima no choque.',
    'Nunca desfibrile com a vítima dentro da água (piscina).',
    'Exceção extrema (não há como mover): seque rápido o tórax e garanta que ninguém toque; não interrompa RCP &gt;10 s.']))

B.append('<h3>4.7 Afogamento + trauma</h3>')
B.append('<p>Vítima viva: proteção cervical em posição neutra é prioridade. Vítima em parada respiratória: <strong>ventilação vem primeiro</strong> — não atrase a via aérea pela imobilização.</p>')
B.append('</section>')

# ============ PARTE II — ESTAÇÕES ============
B.append(sec('II', 'O que falar em voz alta', 'Roteiros de estação (estilo OSCE)'))
B.append('<p class="lede">A Prova de Habilidades pontua o que você <strong>faz e fala</strong>. O erro que reprova não é errar o conceito — é <strong>travar, pular etapa ou inverter a ordem</strong>. Treine cada roteiro em voz alta, de pé, gesticulando, 3× até sair automático. Grave no celular e ouça onde hesita.</p>')

def estacao(titulo, passos):
    h = '<div class="card card--interp"><div class="k">%s</div>' % esc(titulo)
    h += '<ol style="margin:6px 0 0;padding-left:20px;line-height:1.6">'
    for p in passos: h += '<li style="margin-bottom:6px">%s</li>' % p
    return h + '</ol></div>'

B.append(estacao('Estação 1 · Atleta colapsa na quadra (PCR / DEA) — a estação nº 1', [
    '“<strong>Cena segura?</strong>” — avalio riscos para mim e para a vítima.',
    'Avalio <strong>responsividade</strong>: toco os ombros, chamo em voz alta.',
    'Não responde → <strong>aciono ajuda / SAMU 192 e peço o DEA</strong> (aponto para alguém específico).',
    'Checo <strong>respiração e pulso carotídeo simultaneamente, ≤10 s</strong>. Colapso sem contato = PCS até prova em contrário; gasping não é respiração.',
    'Sem pulso → <strong>inicio compressões JÁ</strong>. Sequência C-A-B: C 100–120/min, 5–6 cm, retorno total, pausas &lt;10 s → A abrir via aérea (chin lift/jaw thrust) → B 30:2, cada ventilação 1 s elevando o tórax.',
    'DEA chega → ligo → pás no tórax seco → “afastem-se, analisando ritmo” → chocável (FV/TV sem pulso) → carrego → “todos afastados” → choco → <strong>retomo compressões imediatamente</strong>.',
    'Se “não respondeu ao choque”: penso alto — pás aderidas? posição correta? — e continuo RCP. Não chocáveis (AESP/assistolia) = RCP + adrenalina, não choca.']))

B.append(estacao('Estação 2 · Trauma no esporte (XABCDE)', [
    'Abro sempre: “Cena segura, equipe com funções definidas, me identifico, avalio o mecanismo.”',
    '<strong>X</strong> — controlo hemorragia exsanguinante antes de tudo (torniquete/compressão).',
    '<strong>A</strong> — vias aéreas com estabilização cervical manual; cavidade oral; desvio de traqueia, jugular, enfisema.',
    '<strong>B</strong> — FR, inspeção do tórax; O₂ (inconsciente = Guedel + BVM).',
    '<strong>C</strong> — hemorragias visíveis/ocultas; pele: úmida = hipovolêmico, seca = neurogênico; pulsos; perfusão.',
    '<strong>D</strong> — Glasgow, pupilas, função sensitivo-motora.',
    '<strong>E</strong> — exponho e examino cabeça a membros; previno hipotermia.',
    'Suspeita cervical → colar + prancha, rolamento em bloco com comando único; reavalio na prancha.']))

B.append(estacao('Estação 3 · Suspeita de concussão à beira do campo', [
    'Impacto na cabeça/pescoço/corpo + atleta “diferente do habitual” → suspeito de concussão.',
    'Procuro <strong>RED FLAGS</strong> (rigidez cervical, diplopia, fraqueza/parestesia, cefaleia crescente, convulsão, perda/queda de consciência, vômitos repetidos, agitação, deformidade craniana). Se houver → emergência, ambulância, assumo lesão medular, não movo, não retiro capacete.',
    'Sem red flag → aplico a lógica do <strong>CRT6</strong>: reconhecer e retirar. Retiro imediatamente e <strong>não retorno no mesmo dia</strong>, mesmo que os sintomas sumam.',
    'Não deixo o atleta sozinho nas primeiras <strong>3 h</strong>; oriento sinais de alarme e reavaliação seriada (SCAT6 é do profissional, ≤72 h).',
    'Retorno só pela <strong>escada de 6 passos</strong> (≥24 h cada), assintomático, com liberação médica.']))

B.append(estacao('Estação 4 · Golpe de calor (colapso em prova de fundo)', [
    'Atleta com <strong>SNC alterado</strong> (confusão/coma) no calor → suspeito de golpe de calor.',
    'Confirmo com <strong>temperatura RETAL (&gt;40 °C)</strong> — não confio em axilar/timpânica.',
    'Garanto A/B, exponho e removo roupas.',
    '<strong>“Stay and cool”</strong>: resfrio no local ANTES de transportar — imersão em água gelada (2–15 °C).',
    'Alvo retal &lt;38,9 °C em ≤30 min; <strong>freio em 38,6 °C</strong> para não virar hipotermia.',
    'Só então transporto. Digo: imersão precoce reduz mortalidade de ~50% para &lt;5%.']))

B.append(estacao('Estação 5 · Afogamento (resgate aquático)', [
    'Removo da água; se vítima viva com trauma, protejo cervical em posição neutra.',
    'Classifico por <strong>Szpilman</strong>: tosse? ausculta? PA? pulso/respiração?',
    'Conduta pelo grau — 3 (PA normal) = O₂ máscara 15 L, <strong>sem volume</strong>; 4 (hipotensão) = O₂ + volume IV; 5 = ventilação/TOT; 6 = RCP.',
    'Grau 6 → <strong>A-B-C</strong> (2 ventilações primeiro, causa hipóxica), 30:2, não comprimo o abdome (86% vomitam).',
    'DEA: tórax seco, superfície isolante, nunca dentro da água.',
    '“Quente e morto”: mantenho RCP até &gt;34 °C.']))

B.append(estacao('Estação 6 · Hipotermia / frostbite (ambiente frio)', [
    'Paro o resfriamento: removo do vento, troco roupas molhadas, isolo do chão gelado.',
    '<strong>Manuseio ultra-suave</strong> — miocárdio frio = risco de FV.',
    'Hipotermia grave: checo pulso/respiração por <strong>até 1 min</strong> antes de comprimir (bradicardia extrema pode bastar).',
    'Reaqueço lento, <strong>0,75–1,0 °C/h</strong>, do centro para a periferia (evito afterdrop); líquidos quentes açucarados.',
    'Frostbite: água morna <strong>37–39 °C, 15–30 min</strong>, com analgesia; bolha clara = superficial, hemorrágica = profunda.',
    '“Ninguém está morto até estar quente e morto” — na morte aparente, reavalio antes de declarar óbito.']))

B.append(info('Toda emergência abre igual: <strong>cena segura → responsividade → chama ajuda + DEA → checa respiração/pulso</strong>. RCP = C-A-B. Trauma = (X)-A-B-C-D-E com cervical. Afogamento = A-B-C. <strong>Não inverta.</strong> Concussão: tirar e não voltar no mesmo dia — sempre. Verbalize cada passo. Se travar: respire, volte ao ABC.', 'Checklist mental antes de QUALQUER estação'))
B.append('</section>')

# ============ PARTE III — FLASHCARDS ============
B.append(sec('III', 'A prova crava em números', 'Flashcards de números-chave'))
B.append('<p class="lede">Tape a coluna da direita e responda em voz alta.</p>')

B.append(flashblock('RCP / PCR / DEA', [
    ('Frequência de compressão', '100–120/min'),
    ('Profundidade de compressão', '5–6 cm (5, não exceder 6)'),
    ('Relação compressão:ventilação', '30:2'),
    ('Tempo máx. checando pulso carotídeo', '≤10 s'),
    ('Pausa máxima nas compressões', '&lt;10 s'),
    ('Ventilação de resgate (pulso, sem respirar)', '1 a cada 6 s'),
    ('% de PCRs em ritmo chocável (esporte)', '~84%'),
    ('Ritmos chocáveis / não chocáveis', 'FV, TV sem pulso / AESP, assistolia'),
    ('Janela “fase elétrica” (prioridade = choque)', '&lt;4 min'),
    ('Metas de tempo: RCP+DEA / SAV', '&lt;4 min / &lt;8 min')]))

B.append(flashblock('Concussão', [
    ('% sem perda de consciência', '70%'),
    ('Neuroimagem estrutural', 'Normal (lesão funcional)'),
    ('Não deixar o atleta sozinho por', '3 horas'),
    ('Retorno ao esporte: passos / tempo mínimo', '6 passos / ≥24 h cada'),
    ('Voltar um degrau se piora', '&gt;2 pontos (0–10) ou &gt;1 h'),
    ('2A / 2B do aeróbico leve', '≈55% / ≈70% FCmáx'),
    ('Ferramentas: leigo / beira / consultório', 'CRT6 / SCAT6 (≤72 h) / SCOAT6 (≥72 h)'),
    ('Regra do afastamento', '“Quanto tempo for necessário”')]))

B.append(flashblock('Calor', [
    ('Golpe de calor =', 'T&gt;40 °C + SNC alterado'),
    ('Sítio de temperatura confiável', 'Retal'),
    ('Água da imersão', '2–15 °C'),
    ('Ritmo de resfriamento', '≈ −0,2 °C/min'),
    ('Alvo da imersão', 'retal &lt;38,9 °C em ≤30 min'),
    ('Freio (stop threshold)', '38,6 °C'),
    ('Mortalidade com/sem imersão precoce', '~50% → &lt;5%'),
    ('Hidratação tática', '400–800 mL/h + 20–30 mmol/L Na'),
    ('Perda de peso máxima tolerada', '2% do peso corporal'),
    ('IBUTG zona preta (cancelar)', '≥32,3 °C'),
    ('Aclimatação', '7–14 dias')]))

B.append(flashblock('Frio', [
    ('Limiar de hipotermia (temp. central)', '&lt;35 °C'),
    ('Tremores cessam (marco de gravidade)', '~32 °C'),
    ('Hipotermia grave / morte aparente', '&lt;28 °C / &lt;24 °C'),
    ('Reaquecimento', '0,75–1,0 °C/h, centro→periferia'),
    ('Frostbite: água morna', '37–39 °C, 15–30 min, com analgesia'),
    ('Bolha clara / hemorrágica', 'superficial / profunda'),
    ('Checar pulso na hipotermia grave por', 'até 1 min antes de comprimir'),
    ('Perda de calor por imersão', 'até 25× mais rápida')]))

B.append(flashblock('Afogamento', [
    ('Óbito / não iniciar RCP', 'submersão &gt;1 h ou sinais irreversíveis'),
    ('Óbitos/ano no Brasil', '~6.500 (≈6/dia)'),
    ('% evitáveis', '94%'),
    ('Grau 3 vs 4 — o que separa', 'PA (3 normal / 4 hipotensão)'),
    ('Grau 3 — conduta', 'O₂ máscara 15 L/min, SEM volume'),
    ('Grau 4 — conduta', 'O₂ 15 L/min + volume IV'),
    ('RCP no afogado — sequência', 'A-B-C (2 ventilações primeiro)'),
    ('% que vomita (não comprimir abdome)', '86%'),
    ('Manter RCP até temperatura', '&gt;34 °C (e &lt;37,5 °C)'),
    ('Síndrome de imersão', 'água ≥5 °C abaixo do corpo (até 31 °C)')]))

B.append(flashblock('APH geral / XABCDE', [
    ('Ordem da avaliação primária', 'X-A-B-C-D-E'),
    ('Pele diaforética / seca', 'hipovolêmico / neurogênico'),
    ('Via aérea no inconsciente', 'Guedel + BVM (Ambu)'),
    ('5 itens de trauma comuns a todo evento', 'colar, prancha, mala trauma, mala VA, medicações'),
    ('Maca de remoção padrão', 'maca cesto “padrão FIFA”'),
    ('Mnemônico de história', 'SAMPLA'),
    ('Colapso sem contato (futebol)', 'considerar PCS')]))
B.append('</section>')

# ============ MONTAGEM ============
head = ('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>PHSLS · Material Denso de Estudo</title>'
        '<link rel="stylesheet" href="clareza.css">'
        '<style>h3{font-family:"Playfair Display",Georgia,serif;font-size:17px;color:var(--ink,#1c1c1a);'
        'margin:20px 0 6px;font-weight:700} .recall .q{font-size:13px}</style>'
        '</head><body><div class="doc">'
        '<div class="eyebrow">PHSLS · Prehospital Sports Life Support · Prova de Habilidades TEME 2026</div>'
        '<div class="cover-rule"></div>'
        '<h1 class="cover-title">Material Denso de Estudo</h1>'
        '<p class="cover-sub">Módulos condensados · Roteiros de estação · Flashcards de números-chave</p>'
        '<p class="lede">Foco na Prova de Habilidades do TEME/SBMEE 2026 — estações práticas de emergência no esporte. '
        'Baseado no curso PHSLS (10ª Turma, 2026) dos Drs. Gustavo Starling Torres, Fernando Hess C. Melo e Hassan A. Yassine Neto, '
        'e nas diretrizes <strong>AHA 2020/2025, ACSM 2021, Consenso de Amsterdã 2023 e SOBRASA/Szpilman</strong>.</p>')

refs = ('<div class="refs"><div class="eyebrow" style="margin-bottom:8px">Base</div><ol>'
        '<li>Curso PHSLS — 10ª Turma (2026): Drs. Gustavo Starling Torres, Fernando Hess C. Melo, Hassan A. Yassine Neto.</li>'
        '<li>AHA 2020/2025 (RCP/ACLS); ACSM 2021 (calor/hidratação); Consenso de Amsterdã 2023 (concussão); SOBRASA/Szpilman (afogamento).</li>'
        '</ol><p class="foot" style="margin-top:8px">Ferramenta de estudo pessoal — não substitui protocolos institucionais nem julgamento clínico. '
        'As ferramentas CRT6/SCAT6/SCOAT6 são © Concussion in Sport Group / BJSM: aqui descreve-se apenas sua estrutura e uso, sem reprodução dos formulários.</p>'
        '<div class="foot">Revisão TEME · PHSLS Material Denso · Design Clareza</div></div>')

out = head + ''.join(B) + refs + '</div></body></html>'
io.open('PHSLS-Material-Denso.clareza.html', 'w', encoding='utf-8').write(out)
print('gerado PHSLS-Material-Denso.clareza.html', len(out), 'bytes')
