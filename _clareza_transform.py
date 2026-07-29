# -*- coding: utf-8 -*-
# Transforma um .dc.html / guia do "Documento Ilustrado" para o visual Clareza:
# troca fontes (Playfair/Inter/JetBrains -> Satoshi/DM Sans/IBM Plex Mono),
# troca a paleta (cream/gold/ink -> off-white/amber/indigo) e injeta as fontes Clareza.
import re, sys

FONT_IMPORT = ("<style>@import url(\"https://api.fontshare.com/v2/css?f[]=satoshi@400,500,700,900&display=swap\");"
  "@import url(\"https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&family=IBM+Plex+Mono:wght@400;500;600&display=swap\");"
  "doc-page,x-dc,body{background:#f6f6f4}"
  "doc-page{--cl:1}"
  "</style>")

# fontes — específico antes de genérico
FONTS = [
  (r"'Playfair Display',\s*Georgia,\s*serif", "'Satoshi','DM Sans',sans-serif"),
  (r"'Playfair Display',\s*serif", "'Satoshi','DM Sans',sans-serif"),
  (r"'Playfair Display'", "'Satoshi'"),
  (r"'Inter',\s*sans-serif", "'DM Sans',sans-serif"),
  (r"'Inter'", "'DM Sans'"),
  (r"'JetBrains Mono',\s*monospace", "'IBM Plex Mono',monospace"),
  (r"'JetBrains Mono'", "'IBM Plex Mono'"),
]

# paleta (hex minúsculo) — Documento Ilustrado -> Clareza
COLORS = {
  "#1a1a18":"#1c1c1a", "#26251f":"#2e2e2b", "#3a392f":"#2e2e2b",
  "#78776e":"#6e6e68", "#a5a299":"#9a9a93",
  "#b58a12":"#c0872e", "#8f6d0e":"#8a5a1e", "#c99a1a":"#b7801f",
  "#5b7553":"#4e8a6b", "#3a5a32":"#3f7355", "#48603d":"#3f7355",
  "#c75146":"#c25646", "#a63a30":"#a83f30",
  "#2d4a6b":"#3b5bdb",
  "#fdfcf9":"#f6f6f4", "#f8f6f2":"#fafaf8", "#faf8f3":"#fafaf8",
  "#e2ded4":"#e7e6e2", "#e6e2d8":"#eeede9", "#ece9e0":"#eeede9",
  "#d9d6cd":"#e7e6e2", "#d6d3ca":"#e7e6e2",
  "#f1f5ee":"#eef4ef", "#dbe3d4":"#d8e6dc",
  "#f8f1f0":"#fbefec", "#ecdcd9":"#f0d9d3", "#f0d9d3":"#f0d9d3",
  "#eef2f6":"#edf0fc", "#d7e0e8":"#d3dcf7", "#d3ddea":"#d3dcf7",
  "#fff8ec":"#fbf3e4", "#e8c468":"#efe0c4", "#ecd39a":"#efe0c4",
  "#fdf6e9":"#fbf3e4",
}

def transform(s):
    # 1) fontes
    for pat,rep in FONTS:
        s=re.sub(pat,rep,s)
    # 2) cores (case-insensitive)
    def repl(m):
        h=m.group(0).lower()
        return COLORS.get(h,m.group(0))
    s=re.sub(r"#[0-9a-fA-F]{6}", repl, s)
    # 3) entrelinhas um pouco mais folgadas
    s=s.replace("line-height:1.62","line-height:1.68").replace("line-height:1.55","line-height:1.6")
    # 4) injetar fontes Clareza logo após a abertura do <helmet> (módulos) ou do <head> (guias)
    if "<helmet>" in s:
        s=s.replace("<helmet>","<helmet>\n  "+FONT_IMPORT,1)
    elif "</title>" in s:
        s=s.replace("</title>","</title>\n"+FONT_IMPORT,1)
    elif "<head>" in s:
        s=s.replace("<head>","<head>\n"+FONT_IMPORT,1)
    return s

if __name__=="__main__":
    src,dst=sys.argv[1],sys.argv[2]
    s=open(src,encoding="utf-8").read()
    open(dst,"w",encoding="utf-8").write(transform(s))
    print("ok:",dst)
