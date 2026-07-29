# -*- coding: utf-8 -*-
# Condensa os .dc.html (design system) num PDF compacto de 2 colunas com nº de página.
import io, re, glob, sys

def numkey(f, pref):
    m=re.search(pref+r'-(\d+)', f); return int(m.group(1)) if m else 999

def clean_section(s):
    # remove atributos de estilo/classe/data do design system, mantendo a estrutura
    s=re.sub(r'<svg.*?</svg>','',s,flags=re.S)
    s=re.sub(r'\s(style|class|data-[\w-]+|id|contenteditable|width|height|viewBox|fill|stroke)="[^"]*"','',s)
    # tags do design system -> unwrap (mantem conteudo)
    for tag in ['x-dc','doc-page','helmet','header','aside','line','text','main','article']:
        s=re.sub(r'</?%s[^>]*>'%tag,'',s)
    return s

def extract(fname):
    h=io.open(fname,encoding='utf-8').read()
    b=h.split('<body>',1)[1] if '<body>' in h else h
    b=re.sub(r'<script.*?</script>','',b,flags=re.S)
    b=re.sub(r'<style.*?</style>','',b,flags=re.S)
    b=re.sub(r'<link[^>]*>','',b)
    secs=re.findall(r'<section\b.*?</section>', b, flags=re.S)
    titulo=None; body=''
    for s in secs:
        lab=re.search(r'data-screen-label="([^"]*)"', s)
        h1=re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        if lab and 'capa' in lab.group(1).lower():
            if h1: titulo=re.sub(r'<[^>]+>',' ',h1.group(1)); titulo=re.sub(r'\s+',' ',titulo).strip()
            continue  # pula a capa
        if re.search(r'refer|fonte', (lab.group(1).lower() if lab else '')):
            pass  # mantém referências
        body+='<section>'+clean_section(re.sub(r'<section\b[^>]*>','',s[:-10]))+'</section>'
    return titulo, body

def build(files, out, titulo_geral, pref):
    files=sorted(files, key=lambda f:numkey(f,pref))
    parts=[]
    for i,f in enumerate(files):
        t,b=extract(f)
        n=numkey(f,pref)
        label=('Módulo %d'%n if pref=='Modulo' else 'Cap. %d'%n)
        parts.append('<div class="mod"><div class="modh"><span class="modn">%s</span> %s</div>%s</div>'%(label, (t or ''), b))
    css='''
    @page{ size:A4; margin:11mm 10mm 13mm; }
    *{box-sizing:border-box;margin:0;padding:0}
    body{font-family:'Inter',system-ui,sans-serif;font-size:8.6px;line-height:1.3;color:#20201d}
    .cover{margin:0 0 8px;border-bottom:2px solid #141412;padding-bottom:5px}
    .cover h1{font-family:Georgia,serif;font-size:20px;color:#141412}
    .cover .k{font-family:'JetBrains Mono',monospace;font-size:8px;letter-spacing:.1em;text-transform:uppercase;color:#b3841f}
    .wrap{column-count:2;column-gap:8mm}
    .mod{break-inside:auto}
    .modh{break-after:avoid;column-span:all;background:#141412;color:#fff;font-family:Georgia,serif;font-size:12px;font-weight:700;padding:3px 8px;border-radius:4px;margin:9px 0 5px}
    .mod:first-child .modh{margin-top:0}
    .modn{font-family:'JetBrains Mono',monospace;font-size:8.5px;letter-spacing:.08em;color:#e9c46a;margin-right:6px}
    section{break-inside:avoid;margin:0 0 6px}
    h1,h2{font-family:Georgia,serif;color:#141412;font-size:11px;margin:6px 0 2px;break-after:avoid}
    h3{font-size:9.4px;color:#3b3b36;margin:5px 0 2px;font-weight:700;break-after:avoid}
    p{margin:0 0 3px}
    strong{color:#141412}
    ul,ol{margin:0 0 3px 0;padding-left:13px}
    li{margin:0 0 1.5px}
    figure{break-inside:avoid;margin:3px 0}
    figure img{max-width:100%}
    figcaption{font-size:7.5px;color:#77776e;text-align:center}
    table{column-span:all;width:100%;border-collapse:collapse;font-size:7.8px;margin:3px 0;break-inside:avoid}
    th,td{border:1px solid #d9d3c6;padding:2px 4px;text-align:left;vertical-align:top}
    th{background:#f2efe7;font-weight:700}
    /* numeração de página */
    @page{ @bottom-center{ content: counter(page); font-family:'JetBrains Mono',monospace; font-size:8px; color:#8a8a80; } }
    '''
    html=('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'
      '<link rel="preconnect" href="https://fonts.googleapis.com">'
      '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">'
      '<title>'+titulo_geral+'</title><style>'+css+'</style></head><body>'
      '<div class="cover"><div class="k">Revisão TEME · versão condensada para impressão</div><h1>'+titulo_geral+'</h1></div>'
      '<div class="wrap">'+''.join(parts)+'</div></body></html>')
    io.open(out,'w',encoding='utf-8').write(html)
    print('gerado',out,len(html),'bytes ·',len(files),'itens')

PHSLS=('Bases-APH','Concussao','Ambientes-Extremos','Afogamento')  # excluir modulos do PHSLS do cardio
if __name__=='__main__':
    which=sys.argv[1] if len(sys.argv)>1 else 'both'
    if which in ('cardio','both'):
        mods=[f for f in glob.glob('Modulo-*.dc.html') if not any(p in f for p in PHSLS)]
        build(mods,'_cond_cardio.html','Cardiopulmonar — 17 módulos condensados','Modulo')
    if which in ('orto','both'):
        build(glob.glob('BK-*.dc.html')+glob.glob('Apendice-A*.dc.html'),'_cond_orto.html','Ortopedia (Brukner & Khan) — condensado','BK')
