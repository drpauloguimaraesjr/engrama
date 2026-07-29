# -*- coding: utf-8 -*-
"""
Constrói os JSONs das provas DISCURSIVAS (2020-2025) a partir dos MDs oficiais
(Telegram Desktop). Parseia cada '## Questão N' + '**Resposta:**', formata em HTML
fiel ao gabarito, classifica área e anexa as figuras RECONSTRUÍDAS por questão.
Saída: _disc2020.json ... _disc2025.json
"""
import io, os, re, json, html
_CAPS=json.load(io.open('_figcaps.json',encoding='utf-8'))

SRC = r"C:/Users/paulo/Downloads/Telegram Desktop"

# ---- limpeza de artefatos de OCR (principalmente 2024) --------------------
FIX = {
    "ﬁ":"fi","ﬂ":"fl","ﬀ":"ff","msico":"físico","msica":"física",
    "ibia":"tíbia","Fbula":"fíbula","conenuos":"contínuos","Jpo":"tipo",
    "Jpos":"tipos","enxerco":"enxerto","Shik":"Shift","compallvel":"compatível",
    "signiﬁ":"signifi","idenlﬁ":"identifi","supermcie":"superfície",
    "superpcie":"superfície","aﬁrma":"afirma","conﬁrmar":"confirmar",
}
def clean(t):
    for a,b in FIX.items(): t=t.replace(a,b)
    t=re.sub(r"[ \t]+"," ",t)
    return t

# ---- figuras REAIS do Wasserman (extraídas do livro pelo Dr. Paulo) --------
_WCH={"2":"Cap. 2 · pp. 9–61","4":"Cap. 4 · pp. 71–106","7":"Cap. 7 · pp. 154–180",
      "8":"Cap. 8 · pp. 181–193","9":"Cap. 9 · pp. 194–234"}
def _full(desc, key):
    """bloco que só aparece DEPOIS de revelar a resposta"""
    h="<b>O que a figura mostra:</b> "+desc
    if key in _CAPS:
        h+="<br><b>Legenda original do livro:</b> <i>"+_CAPS[key]+"</i>"
    return h

def W(fig, desc):
    ch=_WCH[fig.split("-")[0]]
    return {"src":"img/wass-%s.png"%fig,
            "cap":"📖 Wasserman · <b>Fig. %s</b> (%s) · <i>ilustrativa — não é o anexo original da prova</i>"
                  % (fig.replace("-","."), ch),
            "capFull":_full(desc,"wass-"+fig)}

# ---- figuras REAIS do McArdle (Essentials, 4ª ed.) — página exata do OCR ----
_MCP={"5-5":"p. 160","5-7":"p. 162","5-8":"p. 162","5-13":"p. 170","6-2":"p. 187","6-4":"p. 191","6-5":"p. 191"}
def McA(fig, desc):
    return {"src":"img/mca-%s.png"%fig,
            "cap":"📖 McArdle · <b>Fig. %s</b> (%s)"%(fig.replace("-","."), _MCP.get(fig,"")),
            "capFull":_full(desc,"mca-"+fig)}

# ---- ECGs REAIS de 12 derivações (Petek BJ, Drezner JA, Churchill TW.
#      "The International Criteria for ECG Interpretation in Athletes: Common
#       Pitfalls and Future Directions". Cardiol Clin 2023;41(1):35-49) ----------
def ECGR(nome, fig, desc):
    return {"src":"img/ecgreal-%s.png"%nome,
            "cap":"📈 ECG real de 12 derivações · <i>Petek, Drezner &amp; Churchill, Cardiol Clin 2023</i>",
            "capFull":"<b>Achado:</b> "+desc+" · <i>Fig. "+str(fig)+" do artigo</i>"}


# ---- figuras do artigo ORIGINAL dos Critérios Internacionais
#      (Drezner JA, Sharma S, et al. Br J Sports Med 2017;51:704-731) -----------
def DRZ(nome, desc, ext="jpg"):
    caps={"criterios-tabela":"📋 Critérios Internacionais de ECG no atleta · <i>tabela de referência (Drezner, Sharma et al., BJSM 2017)</i>"}
    return {"src":"img/ecgreal-%s.%s"%(nome,ext),
            "cap":caps.get(nome,"📈 ECG · <i>Drezner, Sharma et al., Br J Sports Med 2017</i>"),
            "capFull":("" if nome=="criterios-tabela" else desc+" · <i>Critérios Internacionais 2017</i>")}


def ACERVO(src, cap, desc):
    """ECG real que já estava no acervo do projeto"""
    return {"src":src, "cap":cap, "capFull":"<b>Achado:</b> "+desc}

# diagrama de integração metabólica (feito para o material, ancorado no McArdle)
DIAG_METAB={"src":"img/metab-integracao.png","after":True,
  "cap":"🔎 <b>Integração metabólica</b> — glicose / lipídio / proteína → acetil-CoA → Krebs → ATP · <i>diagrama do material (base McArdle)</i>"}

# ---- metadados por questão: (área curta, [figuras]) -----------------------
# figuras = ids do _figs_disc.FIGS (SVG reconstruído), OU dict W(...) (figura real do livro),
# OU "img/....webp" (anexo real). Para "5 traçados", lista de 5 ECGs na ordem a..e.
META = {
"2020":{
 1:("Doping & AUT",[]),
 2:("Morte súbita & ECG do atleta",["img/ecg-2020q2-cmh.webp"]),
 3:("Reabilitação cardíaca & zona isquêmica",[]),
 4:("Emergências · TCE/cervical",[]),
 5:("Emergências · afogamento",[]),
 6:("Fisiologia · VO₂ e mortalidade",[]),
 7:("Ergoespirometria · isquemia",[W("7-7","pulso de O₂ de 5 indivíduos (curva achatada = disfunção/isquemia)"),W("4-5","relação VO₂–carga: posição, inclinação e linearidade"),W("8-3","fluxograma: VO₂ pico baixo com AT normal → isquemia miocárdica")]),
 8:("Ortopedia · fratura/vascular",[]),
 9:("Bioenergética · vias do ATP",[McA("5-7","ATP como moeda energética de todo trabalho biológico"),McA("5-8","ATP + fosfocreatina = sistema anaeróbio alático (fosfagênio)"),McA("5-13","glicólise: 10 reações → lactato = anaeróbio lático"),DIAG_METAB]),
 10:("Ergoespirometria · VO₂ pico/MET",[McA("6-5","atingimento do VO₂máx (platô ao subir a intensidade)"),McA("6-2","curso temporal do consumo de O₂ até o steady-state")]),
},
"2021":{
 1:("Doping & AUT",[]),
 2:("Emergências · APH (ABCDE)",[]),
 3:("Ergoespirometria · limiares",[W("4-21","VE–VCO₂ (painéis de cima) e VE/VCO₂ com setas de AT e VCP (painéis de baixo)"),W("4-32","array de 9 painéis do TCPE")]),
 4:("Ergoespirometria · ventilação/limiares",[W("4-21","comportamento de VE e VE/VCO₂ nos limiares (AT/VCP)"),W("4-19","PCO₂ arterial × end-tidal nos limiares")]),
 5:("Emergências · concussão/cervical",[]),
 6:("Emergências · PCR",[]),
 7:("Emergências · fratura de perna",[]),
 8:("Reabilitação cardíaca · modelos de treino",[W("4-32","9 painéis — usar a FC nos limiares (AT/VCP) para definir zonas de treino")]),
 9:("Ergoespirometria · isquemia (pulso O₂)",[W("7-7","pulso de O₂ achatado = disfunção de VE ao esforço"),W("8-3","fluxograma: VO₂ baixo/AT normal → isquemia")]),
 10:("Bioenergética · vias do ATP",[McA("5-8","ATP + fosfocreatina (anaeróbio alático)"),McA("5-13","glicólise (anaeróbio lático)"),DIAG_METAB]),
},
"2022":{
 1:("Doping & AUT",[]),
 2:("Reabilitação cardíaca & zona isquêmica",[]),
 3:("Ergoespirometria · verdadeiro positivo",[W("7-7","pulso de O₂ com platô precoce → verdadeiro positivo (isquemia)"),W("8-3","fluxograma diagnóstico da isquemia")]),
 4:("ECG do atleta · 5 traçados",[DRZ("criterios-tabela","<b>Tabela-mãe dos Critérios Internacionais</b>: achados NORMAIS (não investigar) × BORDERLINE (investigar se ≥2) × ANORMAIS (investigar sempre)"),"ecg_brady_sinusal","ecg_bav1","ecg_mobitz1","ecg_sve",ECGR("repol-afro","2","repolarização do atleta negro: elevação do ponto J + ST convexo e T invertida confinada a V1–V4 = NORMAL (TWI que passa de V5 é sempre anormal)")]),
 5:("Emergências · concussão (C7)",[]),
 6:("Ortopedia · fratura por insuficiência",[]),
 7:("Ergoespirometria · inclinação das curvas",[W("4-21","inclinação de VE–VCO₂ e VE/VCO₂ nos limiares"),W("4-19","PetCO₂ nos limiares")]),
 8:("Bioenergética · vias do ATP",[McA("5-8","ATP + fosfocreatina (anaeróbio alático)"),McA("5-13","glicólise (anaeróbio lático)"),DIAG_METAB]),
 9:("Emergências · PCR (CAB)",[]),
 10:("Avaliação · bioimpedância",[]),
},
"2023":{
 1:("Ergoespirometria · prognóstico",[W("7-7","pulso de O₂ achatado (mau prognóstico)"),W("4-21","VE–VCO₂ slope elevado (39% acima do normal)"),W("7-17","VE/VCO₂ slope normal por peso — referência")]),
 2:("Ergoespirometria · inclinação das curvas",[W("4-21","inclinação de VE–VCO₂ e VE/VCO₂ nos limiares"),W("4-19","PetCO₂ nos limiares")]),
 3:("ECG do atleta · 5 traçados",[DRZ("criterios-tabela","<b>Tabela-mãe dos Critérios Internacionais</b>: achados NORMAIS (não investigar) × BORDERLINE (investigar se ≥2) × ANORMAIS (investigar sempre)"),"ecg_mobitz1","ecg_bav1","ecg_sve",ACERVO("img/ecg-brugada.jpg","📈 ECG real de 12 derivações · <i>Arq Bras Cardiol 2023;120(3)</i>","<b>Brugada tipo I</b> — supra de ST ≥ 2 mm com padrão <i>coved</i> (em cúpula) descendente seguido de T invertida em V1–V2. <b>Sempre investigar.</b>"),DRZ("twi-normal-anormal","<b>A</b> = T invertida em V1–V4 precedida de elevação do ponto J = variante NORMAL do atleta negro · <b>B</b> = T invertida estendendo-se até V5–V6 = <b>ANORMAL</b>, investigar")]),
 4:("Emergências · afogamento (grau 3)",[]),
 5:("Emergências · concussão/cervical",[]),
 6:("Emergências · trauma raquimedular",[]),
 7:("Ortopedia · síndrome compartimental",[]),
 8:("Reabilitação cardíaca & zona isquêmica",[]),
 9:("Doping & AUT",[]),
 10:("Bioenergética · vias do ATP",[McA("5-8","ATP + fosfocreatina (anaeróbio alático)"),McA("5-13","glicólise (anaeróbio lático)"),DIAG_METAB]),
},
"2024":{
 1:("Doping & AUT",[]),
 2:("Ortopedia · entorse/fratura tornozelo",[]),
 3:("Ortopedia · ombro (SLAP/bíceps)",[]),
 4:("Ortopedia · LCA + menisco",[]),
 5:("Ergoespirometria · prognóstico/limiares",[W("9-7","PetO₂/PetCO₂ vs tempo (setas verde/vermelha = LV1 e PCR) — painel B é um 47M com DAC"),W("4-21","VE–VCO₂ slope 46 (muito elevado, classe IV)")]),
 6:("Ergoespirometria · insuficiência cardíaca",[W("7-7","pulso de O₂ achatado (disfunção de VE)"),W("4-21","VE–VCO₂ slope 46 — ineficiência ventilatória")]),
 7:("ECG do atleta · 5 traçados",[DRZ("criterios-tabela","<b>Tabela-mãe dos Critérios Internacionais</b>: achados NORMAIS (não investigar) × BORDERLINE (investigar se ≥2) × ANORMAIS (investigar sempre)"),ECGR("ev-vsvd","6","EV de via de saída de VD: padrão de BRE, eixo inferior e transição precordial tardia — curso benigno"),"ecg_brady_sinusal","ecg_wpw",ECGR("repol-afro","2","repolarização do atleta negro: elevação do ponto J + ST convexo e T invertida confinada a V1–V4 = NORMAL (TWI que passa de V5 é sempre anormal)"),ACERVO("img/ecg-brugada.jpg","📈 ECG real de 12 derivações · <i>Arq Bras Cardiol 2023;120(3)</i>","<b>Brugada tipo I</b> — supra de ST ≥ 2 mm com padrão <i>coved</i> (em cúpula) descendente seguido de T invertida em V1–V2. <b>Sempre investigar.</b>")]),
 8:("Emergências · APH (XABCDE)",[]),
 9:("Fisiologia · prescrição de intensidade",[]),
 10:("Fisiologia · Fick/destreino/termorregulação",[McA("6-4","consumo de O₂ e déficit de O₂: treinado × destreinado (cinética do VO₂)")]),
},
"2025":{
 1:("Ergoespirometria · teste submáximo",[W("9-7","PetO₂/PetCO₂ vs tempo — as setas de cor marcam LV1 (limiar anaeróbio) e PCR (compensação respiratória)")]),
 2:("ECG do atleta · 5 traçados",[DRZ("criterios-tabela","<b>Tabela-mãe dos Critérios Internacionais</b>: achados NORMAIS (não investigar) × BORDERLINE (investigar se ≥2) × ANORMAIS (investigar sempre)"),ACERVO("img/ecg-brugada.jpg","📈 ECG real de 12 derivações · <i>Arq Bras Cardiol 2023;120(3)</i>","<b>Brugada tipo I</b> — supra de ST ≥ 2 mm com padrão <i>coved</i> (em cúpula) descendente seguido de T invertida em V1–V2. <b>Sempre investigar.</b>"),"ecg_arritmia_sinusal","ecg_ev_polimorfica",ACERVO("img/ecg-qt-longo.jpg","📈 Registro real · <i>teste de esforço/recuperação</i>","<b>QT longo</b> — prolongamento do intervalo QT/QTc (T afastada do QRS), acentuado na recuperação. <b>Investigar.</b>"),ECGR("brd","4","bloqueio completo do ramo direito isolado — sem desvio de eixo ≥120°, considerado normal pelos Critérios Internacionais")]),
 3:("Reabilitação cardíaca · DAOP/claudicação",[]),
 4:("Ortopedia · impacto femoroacetabular",[]),
 5:("Ortopedia · entorse tornozelo (Ottawa)",[]),
 6:("Ortopedia · lesão meniscal (alça de balde)",[]),
 7:("Doping · lista WADA/AUT",[]),
 8:("Emergências · APH/Glasgow/RCP",[]),
 9:("Ergoespirometria · lactato/limiares",[W("2-9","aumento do lactato arterial vs VO₂ (ativos × sedentários × cardiopatas)"),W("2-10","lactato e bicarbonato vs tempo em cargas moderada/pesada/muito pesada")]),
 10:("Fisiologia · termorregulação e sexos",[]),
},
}

def parse_md(year):
    raw=io.open(os.path.join(SRC,"TEME_%s_Questoes_e_Gabarito.md"%year),encoding="utf-8").read()
    # p/ 2025, restringir à Parte 2 (discursiva)
    if year=="2025":
        raw=raw.split("# Parte 2",1)[1]
    # corta anexos finais
    raw=re.split(r"\n#+ Anexos", raw)[0]
    blocks=re.split(r"\n##\s+Quest[ãa]o\s+\d+\s*\n", "\n"+raw)
    out=[]
    qnum=0
    for blk in blocks[1:]:
        qnum+=1
        # separa enunciado / resposta
        m=re.split(r"\*\*Respostas?:\*\*|\nRESPOSTAS?\s*\n|\nRespostas?\s*\(", blk, maxsplit=1)
        stem=m[0]; resp=m[1] if len(m)>1 else ""
        # remove o "N)" inicial e "Prescrição/curvas/dados em anexo"
        stem=clean(stem).strip()
        stem=re.sub(r"^\d+\)\s*","",stem)
        stem=re.sub(r"(?im)^\s*(Prescri[çc][aã]o.*em anexo.*|Resultados em anexo.*|Seguem em anexo.*|.*curvas em anexo.*|.*gr[áa]ficos.*em anexo.*|Dados de exame.*em anexo\.?)\s*$","",stem)
        stem=re.sub(r"\n{3,}","\n\n",stem).strip()
        resp=clean(resp).strip()
        out.append((qnum,stem,resp))
    return out

def to_html(txt):
    """Formata a resposta oficial em HTML legível, juntando linhas quebradas."""
    if not txt: return ""
    txt=html.escape(txt)
    raw=[l.strip() for l in txt.split("\n")]
    # 1) reagrupa: cada bloco começa num rótulo (a), 1), •, -, –, >); linhas
    #    seguintes sem rótulo são continuação e se juntam ao bloco atual.
    LAB=re.compile(r"^([a-jA-J]\d?\)|\d+\)|[•\-–>])\s*(.*)$")
    blocks=[]  # (kind, label, text)
    for l in raw:
        if not l:
            continue
        m=LAB.match(l)
        if m:
            lab,rest=m.group(1),m.group(2)
            kind="li" if lab in ("•","-","–",">") else "p"
            blocks.append([kind,("" if kind=="li" else lab),rest])
        else:
            if blocks:
                blocks[-1][2]=(blocks[-1][2]+" "+l).strip()
            else:
                blocks.append(["p","",l])
    # 2) renderiza, agrupando <li> consecutivos em <ul>
    out=[]; inul=False
    for kind,lab,text in blocks:
        if kind=="li":
            if not inul: out.append("<ul>"); inul=True
            out.append("<li>%s</li>"%text)
        else:
            if inul: out.append("</ul>"); inul=False
            out.append(('<p><b>%s</b> %s</p>'%(lab,text)) if lab else "<p>%s</p>"%text)
    if inul: out.append("</ul>")
    return "".join(out)


_LABRE=re.compile(r"^([a-jA-J]\d?)\)\s*(.*)$")

def split_subs(raw):
    """separa o enunciado em (intro, [(letra, texto da sub-pergunta)])"""
    linhas=[l.strip() for l in raw.splitlines() if l.strip()]
    intro=[]; subs=[]; cur=None
    for l in linhas:
        m=_LABRE.match(l)
        if m:
            if cur: subs.append(cur)
            cur=[m.group(1).lower(), m.group(2)]
        else:
            if cur: cur[1]=(cur[1]+" "+l).strip()
            else: intro.append(l)
    if cur: subs.append(cur)
    return " ".join(intro), [(a, re.sub(r"\s+"," ",b).strip()) for a,b in subs if b]

def split_resp(raw):
    """separa o gabarito por letra -> texto bruto (mantém bullets)"""
    linhas=raw.splitlines(); out={}; cur=None; buf=[]
    NL=chr(10)
    for l in linhas:
        m=_LABRE.match(l.strip())
        if m and len(m.group(1))<=2:
            if cur: out[cur]=NL.join(buf).strip()
            cur=m.group(1).lower(); buf=[m.group(2)]
        else:
            if cur is not None: buf.append(l)
    if cur: out[cur]=NL.join(buf).strip()
    return {k:v for k,v in out.items() if v}

def stem_html(txt):
    """Enunciado em HTML: parágrafos, com sub-perguntas a)/b) em linhas próprias."""
    txt=html.escape(txt)
    LAB=re.compile(r"^([a-jA-J]\d?\)|[•\-–])\s+")
    paras=[p.strip() for p in txt.split("\n\n") if p.strip()]
    out=[]
    for p in paras:
        lines=[l.strip() for l in p.split("\n") if l.strip()]
        buf=""; frag=[]
        for l in lines:
            if LAB.match(l):
                if buf: frag.append(buf)
                buf=l
            else:
                buf=(buf+" "+l).strip() if buf else l
        if buf: frag.append(buf)
        # se há sub-itens rotulados, um por linha (<br>)
        if any(LAB.match(f) for f in frag) and len(frag)>1:
            out.append("<p>"+ "<br>".join(frag) +"</p>")
        else:
            out.append("<p>"+" ".join(frag)+"</p>")
    return "".join(out)

def build(year):
    meta=META[year]; qs=parse_md(year); out=[]
    for (n,stem,resp) in qs:
        area,figs=meta.get(n,("Discursiva",[]))
        intro,subs=split_subs(stem)
        rsubs=split_resp(resp)
        q={"n":n,"area":area,"aberta":True,
           "stem":re.sub(r"\s+"," ",stem).strip(),
           "stemHtml":stem_html(stem),
           "resposta":to_html(resp)}
        if len(subs)>=2:
            q["introHtml"]="<p>"+html.escape(intro)+"</p>" if intro else ""
            q["subs"]=[{"l":a,"t":html.escape(b),
                        "r":(to_html(rsubs[a]) if a in rsubs else "")} for a,b in subs]
        if figs: q["figs"]=figs
        out.append(q)
    io.open("_disc%s.json"%year,"w",encoding="utf-8").write(json.dumps(out,ensure_ascii=False,indent=1))
    return len(out)

if __name__=="__main__":
    tot=0
    for y in ["2020","2021","2022","2023","2024","2025"]:
        n=build(y); tot+=n; print("_disc%s.json"%y, n, "questões")
    print("TOTAL discursivas:", tot)
