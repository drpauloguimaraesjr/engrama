# -*- coding: utf-8 -*-
# Extração robusta de enunciado / opções / comentário de um bloco de questão.
import re

# Cue = onde começa o COMENTÁRIO do Franz (verdito/gabarito/explicação).
# Case-sensitive nos casos em que a maiúscula distingue o início do comentário
# de um trecho do enunciado (ex.: enunciado "assinale a alternativa incorreta").
# Case-insensitive: o comentário do Franz sempre contém uma destas marcas de veredito.
# A busca é feita SÓ depois do início das opções, então frases do enunciado
# ("assinale a alternativa incorreta") não disparam o corte.
CUE = re.compile(
    r'\bgabarito\b'
    r'|\ba resposta (?:correta|apropriada|é)\b'
    r'|\bresposta (?:correta|apropriada)\b'
    r'|\bo que (?:está|é) incorret'
    r'|\bé incorret[ao]\b'
    r'|\ba (?:alternativa|afirmação|opção) (?:correta|incorreta)\b'
    r'|\bé a letra [A-E]\b'
    r'|\ba letra (?:errada|correta)\b'
    r'|\bdentro d[oa]s? (?:crit|op)'
    r'|\bo que não faz parte\b'
    r'|\ba exceção\b'
    r'|\bcorreta (?:aqui )?é a\b'
    r'|\bquest[aã]o n[uú]mero \d+[,\.]',
    re.IGNORECASE
)

def _cue(txt, after=0):
    """Início do comentário. Recua até o começo da FRASE que contém o veredito,
    para o comentário ler naturalmente e a última alternativa não ficar cortada."""
    m = CUE.search(txt, after)
    if not m:
        return None
    start = m.start()
    b = None
    for mm in re.finditer(r'[.!?]\s+', txt[:start]):
        b = mm.end()
    if b is not None and b > after:
        return b
    return start

def _norm_letras(s):
    # normaliza "letra X", "E letra X", "e letra X", "Em letra X" -> "Letra X"
    s = re.sub(r'\b[Ee](?:m)? letra ([A-E])\b', r'Letra \1', s)
    s = re.sub(r'\bletra ([A-E])\b', r'Letra \1', s)
    return s

def _parse_opts(region):
    region = _norm_letras(region)
    opts = {}
    for mm in re.finditer(r'Letra ([A-E])[.,)]\s*(.*?)(?=Letra [A-E][.,)]|$)', region, re.S):
        v = re.sub(r'\s+', ' ', mm.group(2)).strip()
        v = re.sub(r'[,;:\s]+$', '', v)          # vírgula/; solta no fim ("bupropiona,")
        v = re.sub(r'^\s*[eE]\s+', '', v)        # "e codeína" -> "codeína"
        opts[mm.group(1)] = v.strip()
    return opts

def _clean(s):
    return re.sub(r'\s+', ' ', s or '').strip()

def _trim_ultima_opcao(opts, com):
    """A última alternativa não tem 'Letra X' seguinte que a delimite, então costuma
    absorver a 1ª frase do comentário. Corta no fim da primeira frase e devolve o
    excedente para o início do comentário."""
    if not opts:
        return opts, com
    last = sorted(opts.keys())[-1]
    txt = opts[last]
    m = re.search(r'(?<=[.!?])\s+(?=[A-ZÀ-Ú])', txt)
    if not m:
        return opts, com
    head = txt[:m.start()].strip()
    tail = txt[m.end():].strip()
    if head and tail:
        opts[last] = head
        com = _clean(tail + ' ' + (com or ''))
    return opts, com

def split_block(txt):
    # 1) Delimitador manual explícito >>> tem prioridade total
    if '>>>' in txt:
        left, com = txt.split('>>>', 1)
        mo = re.search(r'\b[Ll]etra A[.,]', left)
        if mo:
            stem = left[:mo.start()]; opts = _parse_opts(left[mo.start():])
        else:
            stem = left; opts = {}
        return _clean(stem), opts, _clean(com)
    # 2) Heurística: acha início das opções e início do comentário
    mo = re.search(r'\b[Ll]etra A[.,]', txt)
    if not mo:
        mo = re.search(r'\bItem 1[.,]', txt)
    optstart = mo.start() if mo else None
    cue = _cue(txt, (optstart + 5) if optstart is not None else 0)
    if optstart is not None:
        stem = txt[:optstart]
        optregion = txt[optstart:cue] if cue is not None else txt[optstart:]
        opts = _parse_opts(optregion)
    else:
        stem = txt[:cue] if cue is not None else txt
        opts = {}
    com = txt[cue:] if cue is not None else ''
    opts, com = _trim_ultima_opcao(opts, _clean(com))
    return _clean(stem), opts, _clean(com)
