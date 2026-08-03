# -*- coding: utf-8 -*-
"""Acrescenta:
   1. Carreira — tese, rotina de autoridade, métricas e ficha dos concorrentes
   2. Mentoria — módulo de IA e sistemas de conhecimento
"""
import io, json

# ══════════ 1. CARREIRA ══════════
p = '_carreira.json'
c = json.load(io.open(p, encoding='utf-8'))

c['tese'] = (
    "A vantagem injusta não é postar mais — é que o conteúdo é SUBPRODUTO do trabalho. "
    "O concorrente precisa inventar pauta. Cada ficha que você consolida já é um post pronto: "
    "o ativo, o selo e a frase honesta. 260 ativos são 260 posts que você escreveria de qualquer jeito.")

c['rotina'] = [
    {"cadencia": "Todo dia · 5 min",
     "o_que": "1 story do que você está fazendo AGORA",
     "exemplo": "Print da ficha que acabou de escrever, do PDF que está lendo, do gráfico do ensaio. Sem produção.",
     "porque": "Frequência constrói lembrança. Story não exige qualidade — exige existir.",
     "fonte": "o próprio trabalho do dia"},
    {"cadencia": "3×/semana · 20 min",
     "o_que": "1 post de ficha: ativo + selo + uma frase honesta",
     "exemplo": "Ácido alfa-lipoico endovenoso: fase III positivo. 4 ECRs, n=1.258, 600 mg/dia por 3 semanas. "
                "E não existe produto parenteral aprovado por FDA ou EMA — toda ALA EV no Brasil é magistral.",
     "porque": "É o formato que ninguém copia sem ter a régua. O número no post é a prova.",
     "fonte": "Injetáveis · 59 fichas consolidadas"},
    {"cadencia": "1×/semana · 1 h",
     "o_que": "1 reel do banco roteirizado",
     "exemplo": "Os 4 já escritos. Gravar em bloco: 4 reels numa tarde é 1 mês de pauta resolvido.",
     "porque": "Reel alcança fora da sua base. Gravar em bloco derruba a barreira da câmera.",
     "fonte": "Carreira · pauta"},
    {"cadencia": "1×/mês · 2 h",
     "o_que": "1 conteúdo longo sobre algo que CAIU",
     "exemplo": "O TACT2 e o fim da quelação cardiovascular — carrossel ou artigo. Contrarian, citável, gera salvamento.",
     "porque": "Gera autoridade real e o concorrente não pode publicar sem se contradizer.",
     "fonte": "Artigos · 4 vereditos negativos"},
    {"cadencia": "Quando acontecer",
     "o_que": "Reagir a notícia regulatória em 24 h",
     "exemplo": "Nota técnica da ANVISA, decisão do CFM, audiência pública. Você tem ~18 transcrições e o "
                "regulatório escrito nas 260 fichas.",
     "porque": "Quem comenta primeiro com propriedade vira referência. Sua base te dá vantagem de horas.",
     "fonte": "Drive · transcrições regulatórias"},
]

c['metricas'] = [
    {"o_que": "Salvamentos por post",
     "porque": "Mede utilidade real, não vaidade. Conteúdo denso salva mais do que curte."},
    {"o_que": "Direct pedindo a fonte",
     "porque": "O sinal mais forte de autoridade: o médico quer o artigo."},
    {"o_que": "Paciente que chega citando um post",
     "porque": "Sinal de que o conteúdo saiu da bolha médica."},
    {"o_que": "Convite para dar aula",
     "porque": "Indicador antecedente de venda de curso — vem antes do faturamento."},
]

c['concorrentes'] = [
    {"nome": "Gabriel Almeida", "onde": "Núcleo GA · Salvador e São Paulo",
     "produto": "Terapias injetáveis + empreendedorismo médico · R$ 8 mil · 2 dias · 300+ alunos (ago/2024)",
     "forcas": ["Vigilância sanitária com especialista convidado",
                "MasterClass de farmacologia da aplicação, densa",
                "Protocolos prontos para aplicar na segunda-feira",
                "Promessa comercial forte de faturamento",
                "Ecossistema: parceiros que se vendem mutuamente"],
     "fraquezas": ["Nenhuma aula sobre ensaio negativo em 15 gravações",
                   "100% tem algum artigo — sem gradação de evidência",
                   "Deleta o que é frágil (tirou o PQQ) em vez de classificar",
                   "Orientação sobre origem do produto desatualizada pela NT 172/2025",
                   "Conteúdo de ago/2024 — dois anos de literatura atrás"],
     "leitura": "Não competir em promessa de faturamento. Competir em: você sabe o que pode defender."},
    {"nome": "Vital Araújo", "onde": "Instituto Brasileiro de Excelência Humana · parceiro do Núcleo GA",
     "produto": "PNL Med · R$ 7.997 · online + imersão 2 dias em SP + 2 meses de mentoria quinzenal",
     "forcas": ["Comunicação e persuasão com base científica real",
                "Depoimentos ao vivo, não gravados — o mais forte do funil dele",
                "Funil bem construído: promessa, ameaça de mercado, prova, história, oferta, escassez",
                "É o segundo degrau da escada: vende para quem já comprou injetáveis"],
     "fraquezas": ["8.047 artigos no PubMed é contagem de busca, não evidência",
                   "Aritmética da oferta não fecha: R$ 7.997 à vista contra R$ 10.799 em 10× sem juros",
                   "Descreve montar o consultório para emprestar autoridade que ainda não tinha"],
     "leitura": "Copiar a mecânica do funil. Recusar a autoridade fabricada — e dizer por quê."},
]

io.open(p, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False, indent=1))
print('carreira: %d rotinas | %d métricas | %d concorrentes'
      % (len(c['rotina']), len(c['metricas']), len(c['concorrentes'])))

# ══════════ 2. MENTORIA — módulo de IA ══════════
p2 = '_mentoria.json'
m = json.load(io.open(p2, encoding='utf-8'))

ia = {
 "id": "ia",
 "nome": "IA e o conhecimento que não apodrece",
 "bloco": "Acompanhamento",
 "promessa": "O aluno sai com a própria base de conhecimento montada — e nunca mais depende de um PDF de curso que envelhece.",
 "diferencial": "Nenhum concorrente tem isto, e não é questão de vontade: exige saber construir. É a vantagem mais difícil de copiar.",
 "aulas": [
  {"titulo": "O problema real: todo curso apodrece",
   "objetivo": "Entender por que material de curso envelhece e o que fazer a respeito.",
   "conteudo": [
    "O caso concreto: orientação de agosto/2024 sobre origem de magistral virou risco depois da NT 172/2025",
    "Meia-vida da evidência: o TACT (2013) durou 11 anos até o TACT2 derrubá-lo",
    "Por que PDF e slide são o formato errado para conhecimento que muda",
    "A alternativa: base viva, versionada, com data e fonte em cada afirmação"],
   "ancoras": ["Injetáveis · 260 fichas versionadas em git",
               "Artigos · catálogo com veredito e limitação",
               "A régua de evidência aplicada ficha a ficha"],
   "material": ["Comparação lado a lado: PDF de curso × base viva"],
   "avaliacao": "O aluno aponta 3 coisas que aprendeu em algum curso e que hoje estão desatualizadas.",
   "duracao": "45 min", "status": "rascunho",
   "notas": "Abre o módulo justificando por que ele existe. Usa o caso real sem citar nome de concorrente."},

  {"titulo": "IA que não inventa: fazer a máquina trabalhar com a SUA fonte",
   "objetivo": "Usar IA sobre a própria biblioteca em vez de perguntar ao vazio.",
   "conteudo": [
    "Por que perguntar direto ao modelo produz referência falsa — e por que isso é fatal em medicina",
    "A diferença entre gerar e destilar: a IA lê o PDF que VOCÊ escolheu",
    "Fluxo real: pasta de artigos → índice com DOI → ficha com PICO e veredito",
    "Verificação adversarial: usar a IA para tentar derrubar a própria conclusão",
    "O que NÃO delegar: o veredito de evidência e a decisão clínica"],
   "ancoras": ["_indexa_artigos.py · 31 PDFs do Drive indexados com DOI",
               "_artigos.json · 23 artigos com desenho, n e limitação",
               "O erro de prefixo que sobrescreveu 4 fichas de B12 — e como o histórico salvou"],
   "material": ["Fluxo em 1 página: da pasta do Drive à ficha pronta"],
   "avaliacao": "O aluno pega 3 PDFs próprios e produz 1 ficha com desenho, n e limitação.",
   "duracao": "90 min", "status": "rascunho",
   "notas": "Mostrar o erro real do B12 é o que dá credibilidade: IA erra, e o sistema tem que pegar o erro."},

  {"titulo": "Monte a sua base — mão na massa",
   "objetivo": "Sair do encontro com a estrutura da própria base rodando.",
   "conteudo": [
    "Escolher o recorte: não comece por 260 ativos, comece por 10",
    "Os 6 campos que toda ficha precisa: mecanismo, indicação, evidência, dose, complicação, regulatório",
    "A régua de evidência aplicada ao que VOCÊ usa",
    "Versionamento: por que ter histórico importa mais do que parece",
    "Rotina de manutenção: 1 pasta nova de artigos = 1 lote de fichas"],
   "ancoras": ["Injetáveis · a estrutura completa como referência",
               "Carreira · a base alimenta a pauta de conteúdo sozinha"],
   "material": ["Template da base", "Roteiro de manutenção mensal"],
   "avaliacao": "O aluno apresenta a própria base com 10 ativos preenchidos ao final dos 2 meses.",
   "duracao": "120 min", "status": "rascunho",
   "notas": "Aula de acompanhamento, não de intensivo — precisa de tempo entre encontros para o aluno executar."},
 ]}

mods = {x['id']: x for x in m['modulos']}
mods['ia'] = ia
ordem = ['fundamentos', 'oquecaiu', 'avaliacao', 'injetaveis', 'esteril', 'hormonal',
         'metabolico', 'regulatorio', 'clinica', 'ia', 'negocio']
m['modulos'] = [mods[k] for k in ordem if k in mods]

d = m['curso']['diferenciais']
nova = "Módulo de IA aplicada: o aluno monta a própria base viva e sai com ela rodando"
if nova not in d:
    d.append(nova)
ent = m['curso']['entregaveis']
nova2 = "Template e fluxo para o aluno construir a própria base de conhecimento"
if nova2 not in ent:
    ent.append(nova2)

io.open(p2, 'w', encoding='utf-8').write(json.dumps(m, ensure_ascii=False, indent=1))
print('curso: %d módulos | %d aulas' % (len(m['modulos']), sum(len(x['aulas']) for x in m['modulos'])))
