# -*- coding: utf-8 -*-
"""
Biblioteca de FIGURAS RECONSTRUÍDAS para as questões discursivas do TEME.
Os anexos originais (gráficos de ergoespirometria e traçados de ECG) NÃO foram
cedidos com as provas. Estas figuras foram RECONSTRUÍDAS a partir do enunciado
e do gabarito oficial — são interpretações esquemáticas fiéis ao que se descreve,
não os anexos originais. Cada figura carrega um selo "reconstruída".

Exporta FIGS: dict id -> string SVG (auto-contido, sem dependências externas).
"""
import math

W, H = 520, 260            # tamanho padrão dos painéis de curva
GRID = "#eef1f4"
AXIS = "#9aa3ad"
INK  = "#20303a"

# ---------------------------------------------------------------- utilidades

def _wrap(inner, w=W, h=H, cap=""):
    """Envolve o conteúdo num SVG com moldura + selo de reconstruída + legenda."""
    seal = ('<g font-family="JetBrains Mono,ui-monospace,monospace">'
            '<rect x="6" y="6" width="150" height="16" rx="3" fill="#fff4e0" stroke="#e6c884"/>'
            '<text x="12" y="17" font-size="9" fill="#9a6b12">⚠ figura reconstruída</text></g>')
    capel = ('<text x="%d" y="%d" font-size="10.5" fill="#5b6672" font-family="Inter,system-ui,sans-serif" text-anchor="middle">%s</text>'
             % (w//2, h-6, cap)) if cap else ""
    return ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" '
            'style="width:100%%;max-width:%dpx;height:auto;background:#fbfcfd;'
            'border:1px solid #e2e7ec;border-radius:8px;display:block;margin:4px auto">'
            '%s%s%s</svg>') % (w, h, w, inner, capel, seal)

def _axes(x0, y0, x1, y1, xl, yl):
    return ('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.2"/>'
            '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.2"/>'
            '<text x="%d" y="%d" font-size="10" fill="#5b6672" text-anchor="middle" font-family="Inter,sans-serif">%s</text>'
            '<text x="%d" y="%d" font-size="10" fill="#5b6672" text-anchor="middle" font-family="Inter,sans-serif" transform="rotate(-90 %d %d)">%s</text>'
            ) % (x0,y0,x0,y1,AXIS, x0,y0,x1,y0,AXIS,
                 (x0+x1)//2, y0+22, xl,
                 x0-24, (y0+y1)//2, x0-24, (y0+y1)//2, yl)

def _poly(pts, color, w=2.4, dash=""):
    d = " ".join("%.1f,%.1f" % p for p in pts)
    da = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"%s stroke-linejoin="round"/>' % (d, color, w, da)

def _vline(x, y0, y1, color, label="", dash="5,4"):
    t = ('<text x="%.0f" y="%.0f" font-size="10" fill="%s" text-anchor="middle" font-weight="700" font-family="Inter,sans-serif">%s</text>'
         % (x, y1-4, color, label)) if label else ""
    return '<line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="%s" stroke-width="1.4" stroke-dasharray="%s"/>%s' % (x,y0,x,y1,color,dash,t)

# =================================================================
#  CURVAS DE ERGOESPIROMETRIA (TCPE)
# =================================================================

def pulso_o2(mode="achatado"):
    """Curva de Pulso de O2 (VO2/FC) x tempo/carga.
       mode: 'normal' (sobe e continua subindo até o pico)
             'achatado' (sobe e faz platô/queda precoce = isquemia/disfunção VE)."""
    x0,y0,x1,y1 = 60,210,480,30
    span = x1-x0
    pts=[]
    for i in range(0,101):
        t=i/100.0; x=x0+span*t
        if mode=="normal":
            y = 200 - 150*(1-math.exp(-2.6*t))           # sobe e satura suave
        else:
            # sobe até ~45% e faz platô, depois leve queda (deflexão)
            if t<0.42: y = 200 - 150*(t/0.42)*0.72
            else:      y = 200 - 150*(0.72 + 0.02*math.sin((t-0.42)*6)) + 26*(t-0.42)
        pts.append((x, y0-(200-y)))
    curve=_poly(pts, "#c0392b" if mode=="achatado" else "#2e7d5b")
    mark=""
    if mode=="achatado":
        mx=x0+span*0.5
        mark=(_vline(mx,y0,60,"#c0392b","")+
              '<text x="%d" y="52" font-size="10.5" fill="#c0392b" font-weight="700" text-anchor="middle" font-family="Inter,sans-serif">platô/deflexão precoce</text>' % int(mx))
    cap = ("Pulso de O₂ normal — ascende até o pico" if mode=="normal"
           else "Pulso de O₂ achatado — platô precoce (sugere isquemia/disfunção de VE ao esforço)")
    return _wrap(_axes(x0,y0,x1,y1,"carga / tempo →","Pulso O₂ (mL/bat)")+curve+mark, cap=cap)

def ve_vco2_slope(slope=29, label=""):
    """VE (y) x VCO2 (x): reta cujo coeficiente angular é o VE/VCO2 slope."""
    x0,y0,x1,y1 = 60,210,480,30
    span=x1-x0; vspan=y0-y1
    # slope visual: mapeia 24..48 -> inclinação
    frac=min(max((slope-22)/28.0,0.15),0.95)
    pts=[(x0,y0-8)]
    for i in range(1,101):
        t=i/100.0; x=x0+span*t
        y=y0-8-vspan*0.92*t*frac - vspan*0.06*t
        pts.append((x,y))
    cls = "#c0392b" if slope>=35 else ("#d99a1c" if slope>=30 else "#2e7d5b")
    txt = ("classe ventilatória %s de Arena" %
           ("IV (≥45) — muito ruim" if slope>=45 else "III (35–44) — ruim" if slope>=35 else "II (30–34)" if slope>=30 else "I (&lt;30) — normal"))
    ann=('<text x="300" y="70" font-size="12" fill="%s" font-weight="700" font-family="Inter,sans-serif">VE/VCO₂ slope = %s</text>'
         '<text x="300" y="86" font-size="10" fill="#5b6672" font-family="Inter,sans-serif">%s</text>') % (cls, slope, txt)
    return _wrap(_axes(x0,y0,x1,y1,"VCO₂ (L/min) →","VE (L/min)")+_poly(pts,cls)+ann,
                 cap=(label or "Relação VE–VCO₂ (eficiência ventilatória)"))

def peto2_petco2():
    """PetO2 (inferior) e PetCO2 (superior) com setas coloridas: LV1 (limiar anaeróbio) e PCR."""
    x0,y0,x1,y1 = 60,225,480,25
    span=x1-x0
    # PetCO2: sobe, platô, cai após PCR
    co2=[]; o2=[]
    for i in range(0,101):
        t=i/100.0; x=x0+span*t
        # petco2
        if t<0.35: yc=95-30*(t/0.35)
        elif t<0.66: yc=65
        else: yc=65+70*((t-0.66)/0.34)
        # peto2 (espelho): cai, platô, sobe após LV1
        if t<0.35: yo=150+28*(t/0.35)
        elif t<0.66: yo=178
        else: yo=178-78*((t-0.66)/0.34)
        co2.append((x,yc)); o2.append((x,yo))
    lv1=x0+span*0.35; pcr=x0+span*0.66
    arrows=""
    # setas: vermelha=LV1 na PetO2 (inferior); laranja=PCR nas duas
    def arw(x,y,color,up=True):
        d=-14 if up else 14
        return ('<line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="%s" stroke-width="2.4"/>'
                '<polygon points="%.0f,%.0f %.0f,%.0f %.0f,%.0f" fill="%s"/>'
                % (x,y+ (0 if up else 0), x,y+d, color, x-4,y+d+(5 if up else -5), x+4,y+d+(5 if up else -5), x,y+d, color))
    arrows+=arw(lv1,o2[35][1]+8,"#c0392b",up=True)       # LV1 seta vermelha inferior (PetO2)
    arrows+=arw(pcr,co2[66][1]-8,"#e08a1e",up=False)     # PCR seta laranja superior (PetCO2)
    arrows+=arw(pcr,o2[66][1]+8,"#e08a1e",up=True)       # PCR seta laranja inferior (PetO2)
    lab=('<text x="%.0f" y="248" font-size="9.5" fill="#c0392b" text-anchor="middle" font-weight="700" font-family="Inter,sans-serif">LV1</text>'
         '<text x="%.0f" y="248" font-size="9.5" fill="#e08a1e" text-anchor="middle" font-weight="700" font-family="Inter,sans-serif">PCR</text>'
         '<text x="470" y="60" font-size="10" fill="#2e6dda" text-anchor="end" font-family="Inter,sans-serif">PetCO₂</text>'
         '<text x="470" y="170" font-size="10" fill="#2e7d5b" text-anchor="end" font-family="Inter,sans-serif">PetO₂</text>') % (lv1,pcr)
    return _wrap(_axes(x0,y0,x1,y1,"carga / tempo →","pressões expiratórias finais")
                 +_poly(co2,"#2e6dda")+_poly(o2,"#2e7d5b")+arrows+lab,
                 cap="PetO₂ e PetCO₂ — seta vermelha = limiar anaeróbio (LV1); setas laranja = ponto de compensação respiratória (PCR)")

def ve_lv1_lv2():
    """Ventilação (VE) x carga com dois pontos de quebra (LV1 e LV2)."""
    x0,y0,x1,y1 = 60,210,480,30
    span=x1-x0
    pts=[]
    for i in range(0,101):
        t=i/100.0; x=x0+span*t
        if t<0.4: y=y0-8-120*(t/0.4)*0.42                 # linear suave
        elif t<0.7: y=y0-8-120*(0.42+ (t-0.4)/0.3*0.28)    # inclina mais (após LV1)
        else: y=y0-8-120*(0.70+ (t-0.7)/0.3*0.30)*1.15     # inclina muito (após LV2)
        pts.append((x,y))
    lv1=x0+span*0.4; lv2=x0+span*0.7
    ann=_vline(lv1,y0,72,"#2e7d5b","LV1")+_vline(lv2,y0,72,"#c0392b","LV2")
    return _wrap(_axes(x0,y0,x1,y1,"carga (W) →","VE (L/min)")+_poly(pts,"#2e6dda")+ann,
                 cap="Ventilação com quebra de linearidade em LV1 (limiar anaeróbio) e LV2 (ponto de compensação respiratória)")

def vslope():
    """Método V-slope: VCO2 (y) x VO2 (x), quebra no LV1."""
    x0,y0,x1,y1 = 60,210,480,30
    span=x1-x0; vspan=y0-y1
    pts=[]
    for i in range(0,101):
        t=i/100.0; x=x0+span*t
        if t<0.55: y=y0-8-vspan*0.55*t/0.55*0.85
        else: y=y0-8-vspan*(0.47+ (t-0.55)/0.45*0.5)
        pts.append((x,y))
    # linha de identidade
    ident=[(x0,y0-8),(x1,y1+40)]
    lv1=x0+span*0.55
    ann=_vline(lv1,y0,80,"#c0392b","LV1 (S1→S2)")
    return _wrap(_axes(x0,y0,x1,y1,"VO₂ (L/min) →","VCO₂ (L/min)")
                 +_poly(ident,"#c9d2da",1.4,"4,4")+_poly(pts,"#7b3fbf")+ann,
                 cap="Método V-slope (VCO₂×VO₂) — a mudança de inclinação (S1→S2) marca o limiar anaeróbio")

def delta_vo2_w():
    """ΔVO2/ΔW: normal linear (~10 mL/min/W); com platô = limitação circulatória."""
    x0,y0,x1,y1 = 60,210,480,30
    span=x1-x0
    pts=[]
    for i in range(0,101):
        t=i/100.0; x=x0+span*t
        if t<0.6: y=y0-8-150*t/0.6*0.72
        else: y=y0-8-150*(0.72+ (t-0.6)*0.12)             # achata (platô)
        pts.append((x,y))
    mx=x0+span*0.6
    ann=_vline(mx,y0,64,"#c0392b","")+('<text x="%d" y="56" font-size="10.5" fill="#c0392b" font-weight="700" text-anchor="middle" font-family="Inter,sans-serif">platô</text>'%int(mx))
    return _wrap(_axes(x0,y0,x1,y1,"carga (W) →","VO₂ (mL/min)")+_poly(pts,"#c0392b")+ann,
                 cap="ΔVO₂/ΔW com platô — achatamento sugere limitação do transporte de O₂ (isquemia/disfunção de VE)")

def lactato_curva():
    """Lactato x velocidade com LV1 e LV2 e zona de acidose."""
    x0,y0,x1,y1 = 60,210,480,30
    span=x1-x0
    pts=[]
    for i in range(0,101):
        t=i/100.0; x=x0+span*t
        # baseline até LV1, sobe suave até LV2, dispara depois
        if t<0.4: y=y0-8-14
        elif t<0.68: y=y0-8-14-70*((t-0.4)/0.28)
        else: y=y0-8-84-110*((t-0.68)/0.32)
        pts.append((x,y))
    lv1=x0+span*0.4; lv2=x0+span*0.68
    ann=(_vline(lv1,y0,72,"#2e7d5b","LV1")+_vline(lv2,y0,72,"#c0392b","LV2")+
         '<rect x="%.0f" y="30" width="%.0f" height="180" fill="#c0392b" opacity="0.06"/>'%(lv2,x1-lv2)+
         '<text x="%.0f" y="46" font-size="9.5" fill="#c0392b" text-anchor="middle" font-family="Inter,sans-serif">acidose / ↓pH</text>'%((lv2+x1)/2))
    return _wrap(_axes(x0,y0,x1,y1,"velocidade (km/h) →","lactato (mmol/L)")+_poly(pts,"#b5651d")+ann,
                 cap="Cinética do lactato — estável até LV1, novo equilíbrio entre LV1–LV2, acúmulo progressivo e queda de pH acima de LV2")

# =================================================================
#  TRAÇADOS DE ECG (esquemáticos, 1 tira de ritmo por diagnóstico)
# =================================================================

def _ecg_strip(beat_fn, n=4, cap="", hr_note="", color="#111"):
    """Desenha uma tira de ritmo com n batimentos usando beat_fn(cursor)->(pts,newcursor)."""
    w,h=520,150; x0,y=40,88; base=y
    # grade de ECG
    grid='<g stroke="#f3d6d6" stroke-width="0.6">'
    for gx in range(x0, w-6, 10): grid+='<line x1="%d" y1="14" x2="%d" y2="132"/>'%(gx,gx)
    for gy in range(18, 133, 10): grid+='<line x1="%d" y1="%d" x2="%d" y2="%d"/>'%(x0,gy,w-6,gy)
    grid+='</g><g stroke="#e7a9a9" stroke-width="1">'
    for gx in range(x0, w-6, 50): grid+='<line x1="%d" y1="14" x2="%d" y2="132"/>'%(gx,gx)
    for gy in range(18, 133, 50): grid+='<line x1="%d" y1="%d" x2="%d" y2="%d"/>'%(x0,gy,w-6,gy)
    grid+='</g>'
    cur=x0+6; pts=[(cur,base)]
    for _ in range(n):
        seg,cur=beat_fn(cur,base)
        pts+=seg
    pts.append((min(cur,w-8),base))
    strip=_poly(pts,color,1.7)
    note=('<text x="46" y="26" font-size="10" fill="#7a3838" font-weight="700" font-family="Inter,sans-serif">%s</text>'%hr_note) if hr_note else ""
    inner=grid+strip+note
    seal=('<g font-family="JetBrains Mono,monospace">'
          '<rect x="372" y="16" width="142" height="15" rx="3" fill="#fff4e0" stroke="#e6c884"/>'
          '<text x="378" y="27" font-size="8.5" fill="#9a6b12">⚠ traçado reconstruído</text></g>')
    capel=('<text x="260" y="146" font-size="10.5" fill="#5b6672" text-anchor="middle" font-family="Inter,sans-serif">%s</text>'%cap) if cap else ""
    return ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" '
            'style="width:100%%;max-width:%dpx;height:auto;background:#fffafa;'
            'border:1px solid #e7cccc;border-radius:8px;display:block;margin:4px auto">%s%s%s</svg>'
            )%(w,h,w,inner,capel,seal)

# --- componentes de onda (retornam lista de pontos relativos ao cursor) ---
def _wave_normal(x,base,pr=34,st=0,tdir=1,delta=False,qrs=1.0,twave=1.0,pamp=1.0):
    p=[]
    # P
    p+=[(x+6,base),(x+10,base-6*pamp),(x+16,base)]
    x_p=x+16
    if delta:
        # onda delta: subida lenta antes do QRS
        p+=[(x_p+pr*0.5,base),(x_p+pr-6,base-8)]
        xq=x_p+pr
    else:
        p+=[(x_p+pr,base)]                       # PR segmento
        xq=x_p+pr
    # QRS
    p+=[(xq+3,base+7*qrs),(xq+7,base-46*qrs),(xq+12,base+12*qrs),(xq+16,base)]
    xs=xq+16
    # ST
    p+=[(xs+10,base-st),(xs+18,base-st)]
    # T
    p+=[(xs+26,base-st-16*twave*tdir),(xs+36,base-st-16*twave*tdir),(xs+44,base)]
    return p, x+ (92)

def ecg(kind):
    """Retorna SVG de tira de ECG para o diagnóstico 'kind'."""
    if kind=="brugada":
        def beat(x,b):
            p=[(x+6,b),(x+10,b-5),(x+16,b)]
            xq=x+50
            p+=[(x+34,b)]
            # coved ST: elevação com descida convexa e T invertida
            p+=[(xq,b+4),(xq+5,b-40),(xq+9,b-30),(xq+16,b-24),(xq+28,b-6),(xq+40,b+8),(xq+52,b)]
            return p,x+96
        return _ecg_strip(beat,4,"Padrão de Brugada tipo I — supra de ST “em cúpula” (coved) descendente em V1–V2 + T invertida","V1–V2",color="#8a1f1f")
    if kind=="qt_longo":
        def beat(x,b):
            p,_=_wave_normal(x,b,st=0,twave=1.0)
            # alonga o QT: empurra T e alarga
            p=[(x+6,b),(x+10,b-6),(x+16,b),(x+50,b),(x+53,b+7),(x+57,b-46),(x+62,b+10),(x+66,b),
               (x+120,b),(x+140,b-14),(x+160,b-14),(x+178,b)]
            return p,x+188
        return _ecg_strip(beat,2,"QT longo — QT/QTc prolongados (T afastada do QRS)","QTc ≈ 0,53 s",color="#7a2a7a")
    if kind=="wpw":
        def beat(x,b):
            p,nx=_wave_normal(x,b,pr=14,delta=True)
            return p,nx
        return _ecg_strip(beat,4,"Pré-excitação (WPW) — PR curto + onda delta (empastamento inicial do QRS)","PR curto",color="#1f5a8a")
    if kind=="ev_polimorfica":
        def beat(x,b):
            if (x//96)%2==0:
                p,nx=_wave_normal(x,b); return p,nx
            # EV larga e bizarra, morfologia variável
            p=[(x+8,b),(x+18,b),(x+24,b+18),(x+30,b-52),(x+40,b+40),(x+52,b-8),(x+64,b),(x+90,b)]
            return p,x+96
        return _ecg_strip(beat,4,"Extrassístoles ventriculares polimórficas/frequentes (>2 em 10 s) — investigar",">2/10 s",color="#8a1f1f")
    if kind=="ev_benigna_vsvd":
        def beat(x,b):
            if (x//96)%3==2:
                # EV com morfologia BRE, eixo inferior (VSVD, benigna)
                p=[(x+8,b),(x+16,b),(x+22,b+10),(x+30,b-50),(x+42,b+30),(x+56,b),(x+90,b)]
                return p,x+96
            p,nx=_wave_normal(x,b); return p,nx
        return _ecg_strip(beat,4,"EV isolada morfologia BRE + eixo inferior (via de saída de VD) — padrão benigno","benigna",color="#2e6d3a")
    if kind=="bav1":
        def beat(x,b):
            p,nx=_wave_normal(x,b,pr=64); return p,nx        # PR longo
        return _ecg_strip(beat,4,"BAV de 1º grau — PR prolongado (>200 ms), constante","PR>0,20 s",color="#1f5a8a")
    if kind=="mobitz1":
        def beat(x,b):
            i=(x-46)//96
            pr=34+i*20                                       # PR aumenta progressivamente
            if i>=3:
                # P bloqueada (onda P sem QRS)
                p=[(x+6,b),(x+10,b-6),(x+16,b),(x+90,b)]
                return p,x+96
            p,nx=_wave_normal(x,b,pr=pr); return p,nx
        return _ecg_strip(beat,4,"BAV 2º grau Mobitz I (Wenckebach) — PR aumenta até bloquear uma P","Wenckebach",color="#1f5a8a")
    if kind=="brady_sinusal":
        def beat(x,b):
            p,_=_wave_normal(x,b)
            return p, x+150                                  # batimentos espaçados
        return _ecg_strip(beat,3,"Bradicardia sinusal — ritmo sinusal, FC baixa (adaptação do atleta)","FC ≈ 38 bpm")
    if kind=="arritmia_sinusal":
        def beat(x,b):
            i=(x-46)//96
            gap=90+ (26 if i%2 else -14)
            p,_=_wave_normal(x,b)
            return p, x+gap
        return _ecg_strip(beat,5,"Arritmia sinusal — variação do intervalo RR com a respiração (benigna)","RR variável")
    if kind=="sve":
        def beat(x,b):
            # QRS de alta voltagem + infra ST + T invertida
            p=[(x+6,b),(x+10,b-6),(x+16,b),(x+50,b),(x+53,b+9),(x+57,b-70),(x+62,b+16),(x+66,b+8),
               (x+80,b+8),(x+92,b-12),(x+104,b-12),(x+116,b)]
            return p,x+120
        return _ecg_strip(beat,3,"Sobrecarga ventricular esquerda — critérios de voltagem + infra de ST/T invertida (strain)","alta voltagem",color="#8a1f1f")
    if kind=="repol_afro":
        def beat(x,b):
            # supra ST em domo + T invertida V1-V4 (normal em afrodescendente)
            p=[(x+6,b),(x+10,b-6),(x+16,b),(x+50,b),(x+53,b+7),(x+57,b-46),(x+62,b+8),(x+66,b-14),
               (x+74,b-20),(x+86,b-14),(x+98,b+10),(x+110,b),(x+118,b)]
            return p,x+120
        return _ecg_strip(beat,3,"Repolarização precoce “em domo” + T invertida V1–V4 — variante normal no atleta afrodescendente","variante normal",color="#2e6d3a")
    if kind=="brd":
        def beat(x,b):
            # rSR' em V1 (orelha de coelho)
            p=[(x+6,b),(x+10,b-6),(x+16,b),(x+50,b),(x+54,b-30),(x+58,b+6),(x+62,b-40),(x+68,b+10),
               (x+78,b),(x+90,b-12),(x+102,b-12),(x+114,b)]
            return p,x+120
        return _ecg_strip(beat,3,"Bloqueio de ramo direito — padrão rSR' (“orelha de coelho”) em V1","BRD",color="#1f5a8a")
    if kind=="t_invertida":
        def beat(x,b):
            p=[(x+6,b),(x+10,b-6),(x+16,b),(x+50,b),(x+53,b+7),(x+57,b-46),(x+62,b+10),(x+66,b),
               (x+78,b),(x+90,b+16),(x+102,b+16),(x+114,b)]     # T invertida (para baixo)
            return p,x+120
        return _ecg_strip(beat,3,"Ondas T invertidas inferolaterais — padrão patológico, investigar","T invertida",color="#8a1f1f")
    if kind=="pr_curto":
        def beat(x,b):
            p,nx=_wave_normal(x,b,pr=10); return p,nx
        return _ecg_strip(beat,4,"PR curto (&lt;120 ms) — investigar pré-excitação","PR curto",color="#1f5a8a")
    return _ecg_strip(lambda x,b:_wave_normal(x,b),4,"Traçado sinusal normal")

# =================================================================
#  FIGURAS DE ORTOPEDIA / TESTES (simples, esquemáticas)
# =================================================================

def teste_generico(nome, desc):
    return _wrap('<text x="260" y="120" font-size="15" fill="%s" text-anchor="middle" font-family="Georgia,serif" font-weight="700">%s</text>'
                 '<text x="260" y="150" font-size="11" fill="#5b6672" text-anchor="middle" font-family="Inter,sans-serif">%s</text>'%(INK,nome,desc),
                 w=520,h=200, cap="Manobra semiológica (esquema)")

# =================================================================
#  MONTAGEM DO DICIONÁRIO
# =================================================================
FIGS = {
    "pulso_o2_normal":     pulso_o2("normal"),
    "pulso_o2_achatado":   pulso_o2("achatado"),
    "ve_vco2_29":          ve_vco2_slope(29),
    "ve_vco2_43":          ve_vco2_slope(43, "VE/VCO₂ slope elevado — mau prognóstico"),
    "ve_vco2_46":          ve_vco2_slope(46, "VE/VCO₂ slope muito elevado — classe IV de Arena"),
    "peto2_petco2":        peto2_petco2(),
    "ve_lv1_lv2":          ve_lv1_lv2(),
    "vslope":              vslope(),
    "delta_vo2_w":         delta_vo2_w(),
    "lactato":             lactato_curva(),
}
# ECGs
for _k in ["brugada","qt_longo","wpw","ev_polimorfica","ev_benigna_vsvd","bav1","mobitz1",
           "brady_sinusal","arritmia_sinusal","sve","repol_afro","brd","t_invertida","pr_curto"]:
    FIGS["ecg_"+_k]=ecg(_k)

if __name__=="__main__":
    import io
    # dump de teste: um HTML com todas as figuras
    body="".join('<h3>%s</h3>%s'%(k,v) for k,v in FIGS.items())
    io.open("_figs_preview.html","w",encoding="utf-8").write(
        '<!doctype html><meta charset=utf-8><body style="font-family:Inter,sans-serif;max-width:600px;margin:auto">'+body)
    print("FIGS:",len(FIGS),"-> _figs_preview.html")
