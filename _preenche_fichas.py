# -*- coding: utf-8 -*-
"""
Preenche fichas de _injetaveis_ativos.json a partir das fontes do Google Drive.

Rodada 1 (30/07/2026):
  · regulatório transversal (NT 172/2025 ANVISA + RDC 67/2007) em todas as fichas vazias
  · classe Vitamina C consolidada (Padayatty 2004 Ann Intern Med; Padayatty 2010 PLoS ONE)
"""
import json, io, sys

ARQ = "_injetaveis_ativos.json"

# ─────────────────────────────────────────────────────────────
# 1. REGULATÓRIO TRANSVERSAL — vale para toda preparação estéril manipulada
# ─────────────────────────────────────────────────────────────
REG = (
    "Base legal da manipulação: Leis 5.991/1973 e 13.021/2014 e RDC 67/2007 — "
    "o Anexo IV traz as Boas Práticas de Manipulação de Produtos Estéreis (BPMPE). "
    "Toda manipulação é sob demanda, a partir de prescrição individualizada ou requisição formal; "
    "produção para estoque é expressamente vedada. "
    "Nota Técnica 172/2025/SEI/GIMED/GGFIS/DIRE4/ANVISA (proc. 25351.925853/2025-63, 18/07/2025): "
    "a dispensação direta de injetável manipulado ao paciente não tem vedação expressa, mas a Anvisa "
    "recomenda restrição justamente para as vias parenterais (EV, IM, SC) pela complexidade técnica e "
    "pelo risco do uso domiciliar — e adverte que fornecimento direto e frequente pode configurar "
    "indício de estoque prévio. O caminho previsto é o institucional (item 5.10 do Anexo IV): contrato, "
    "requisição por profissional habilitado, rótulo identificando a instituição e arquivo da documentação "
    "por 1 ano. A norma também lembra que lotes de 1–2 unidades podem não atingir os mínimos validados "
    "de esterilidade. Consequência prática: aplicação supervisionada por profissional habilitado, "
    "registro da requisição, da viabilidade técnica e das medidas de mitigação de risco."
)

# ─────────────────────────────────────────────────────────────
# 2. VITAMINA C
# ─────────────────────────────────────────────────────────────
ART_VC = [
    "Padayatty SJ, Sun H, Wang Y, Riordan HD, Hewitt SM, Katz A, Wesley RA, Levine M. "
    "Vitamin C pharmacokinetics: implications for oral and intravenous use. "
    "Ann Intern Med. 2004;140(7):533-537. — NIH, 17 voluntários, desenho depleção-repleção.",
    "Padayatty SJ, Sun AY, Chen Q, Espey MG, Drisko J, Levine M. "
    "Vitamin C: intravenous use by complementary and alternative medicine practitioners "
    "and adverse effects. PLoS ONE. 2010;5(7):e11414. — 172 prescritores, 20.109 pacientes.",
    "Vitamina C IV em altas doses atenua a hiperinflamação na COVID-19 grave (2021) — Drive.",
    "Eficácia da vitamina C intravenosa em pacientes sépticos: revisão sistemática e meta-análise (2021) — Drive.",
    "Efeito agudo da vitamina C intravenosa em altas doses na pressão arterial (2016) — Drive.",
    "Efeito do ácido ascórbico IV em pacientes em hemodiálise com anemia EPO-hiporresponsiva (2006) — Drive.",
    "Revisão de altas doses de vitamina C intravenosa como agente anticâncer (2014) — Drive.",
]

MEC_EV = (
    "Dose fisiológica: cofator de hidroxilases (colágeno, carnitina, catecolaminas) e antioxidante. "
    "Dose farmacológica só é alcançável por via parenteral — e aí o papel se inverte: o ascorbato passa "
    "a agir como pró-droga de entrega de peróxido de hidrogênio ao líquido extracelular (não ao sangue), "
    "gerando estresse oxidativo que a célula normal repara e a tumoral, in vitro, não."
)

EVID_EV = (
    "O ponto farmacocinético é sólido e é o que sustenta a via (Padayatty 2004): a concentração plasmática "
    "por via ORAL é rigidamente controlada — 70–85 µmol/L no estado de equilíbrio, e mesmo 3 g a cada 4 h "
    "(o máximo tolerável) só prevê pico de ~220 µmol/L. A mesma dose de 1,25 g deu 134,8 ± 20,6 µmol/L "
    "por via oral contra 885 ± 201,2 µmol/L por via EV. A modelagem prevê ~1.760 µmol/L para 3 g EV, "
    "~5.580 para 10 g e ~13.400 para 50 g. Como a citotoxicidade tumoral in vitro exige >1.000 µmol/L, "
    "SÓ a via endovenosa entra nessa faixa — e por isso os ensaios negativos da Mayo Clinic, que usaram "
    "vitamina C ORAL, não refutam a via EV: eles simplesmente não a testaram. "
    "ATENÇÃO À HONESTIDADE DO DADO: os próprios autores registram, em quadro de cautela, que o estudo "
    "'não fornece evidência de que a vitamina C tenha qualquer efeito sobre células cancerosas e não pode "
    "ser usado para sustentar seu uso clínico terapêutico'. É um argumento de EXPOSIÇÃO, não de desfecho. "
    "Em sepse, os grandes ensaios (CITRIS-ALI, VITAMINS, LOVIT) foram negativos — o LOVIT com sinal de dano."
)

DOSES_EV = (
    "O que se pratica no mundo real (levantamento de 2010 com 172 prescritores): dose média de 28 g por "
    "sessão, mediana de 31–50 g, faixa de 1 a 200 g; cerca de 22 sessões por paciente, uma a cada 4 dias; "
    "velocidade mediana de infusão 0,5 g/min; duração mediana de 90 min. "
    "Antes de qualquer dose ≥15 g: dosar G6PD e função renal. Sem G6PD, não infunda."
)

COMPL_EV = (
    "Perfil de segurança bom QUANDO há triagem prévia. No levantamento de 9.328 pacientes com dado "
    "disponível, 101 tiveram efeito adverso, quase todos leves: letargia/fadiga (59), alteração do estado "
    "mental (21), irritação venosa/flebite (6). "
    "Os eventos graves da literatura são poucos e concentrados em quem não deveria ter recebido: "
    "3 casos de insuficiência renal aguda por nefropatia oxálica — TODOS com comprometimento renal prévio, "
    "um deles fatal (45 g EV em paciente com síndrome nefrótica); e 2 casos de hemólise intravascular em "
    "deficiência de G6PD, um fatal no 22º dia. "
    "CONTRAINDICAÇÕES que os autores listam explicitamente: doença/insuficiência renal prévia, deficiência "
    "de G6PD, história de nefrolitíase por oxalato e hemoglobinúria paroxística noturna. "
    "Interação descrita: amigdalina (laetrile) + vitamina C em alta dose → intoxicação por cianeto com "
    "risco de vida. Ácido desidroascórbico NÃO deve ser administrado por via parenteral. "
    "Armadilha de beira de leito: por até 24 h o glicosímetro superestima a glicemia — já houve "
    "hipoglicemia grave por insulina indevida. Avise o paciente e o laboratório."
)

IND_EV = (
    "Deficiência/escorbuto: respaldo alto (e nesse caso a via oral resolve). "
    "Oncologia: apenas fase I/II, sem desfecho de sobrevida — uso investigacional. "
    "Sepse: ensaios negativos. "
    "'Imunidade', 'detox', pós-treino e bem-estar: uso comercial, sem evidência de desfecho."
)


def preenche():
    with io.open(ARQ, encoding="utf-8") as fh:
        j = json.load(fh)

    n_reg = 0
    n_vc = 0
    for g in j["grupos"]:
        for a in g["ativos"]:
            # regulatório transversal só onde está vazio
            if not a.get("regulatorio", "").strip():
                a["regulatorio"] = REG
                n_reg += 1

            if g["id"] != "vit-c":
                continue

            a["artigos"] = list(ART_VC)
            nome = a["nome"]

            if nome.startswith("Vitamina C") and "EV" in a.get("vias", ""):
                a["mecanismo"] = MEC_EV
                a["indicacoes"] = IND_EV
                a["evidencia"] = EVID_EV
                a["doses"] = DOSES_EV
                a["complicacoes"] = COMPL_EV
                a["status"] = "consolidado"
                a["notas"] = (
                    "Apresentações de 20% a 50% — conferir sempre a concentração antes de calcular a dose: "
                    "1 g/5 mL e 5 g/10 mL são frascos muito diferentes. Diluir; não infundir puro."
                )
                n_vc += 1

            elif nome.startswith("Vit C") and a.get("vias", "").startswith("IM"):
                a["mecanismo"] = MEC_EV
                a["indicacoes"] = (
                    "Reposição em deficiência/escorbuto quando a via oral não é possível. "
                    "NÃO serve a protocolo de alta dose."
                )
                a["evidencia"] = (
                    "Distinção que a farmacocinética impõe: 250 mg IM é dose de REPOSIÇÃO, não dose "
                    "farmacológica. Pela curva de Padayatty 2004, mesmo 1,25 g EV chega a ~885 µmol/L; "
                    "250 mg por via IM fica na faixa fisiológica, longe dos >1.000 µmol/L discutidos em "
                    "oncologia. Não há, no acervo, estudo de farmacocinética da vitamina C por via IM — "
                    "os dados comparativos disponíveis são EV × oral. Lacuna registrada."
                )
                a["doses"] = "250 mg/5 mL por ampola. Esquema de reposição, não de infusão de alta dose."
                a["complicacoes"] = (
                    "Dor e irritação no sítio de aplicação. As complicações graves descritas "
                    "(nefropatia oxálica, hemólise em G6PD) são da alta dose EV e não se transportam "
                    "automaticamente para esta apresentação."
                )
                a["status"] = "consolidado"
                n_vc += 1

            elif nome.startswith("Ascorbato de sódio"):
                # já consolidada em rodada anterior — só recebe as fontes
                n_vc += 1

    with io.open(ARQ, "w", encoding="utf-8") as fh:
        json.dump(j, fh, ensure_ascii=False, indent=1)

    print("regulatório transversal preenchido em %d fichas" % n_reg)
    print("vitamina C: %d fichas com fontes/conteúdo" % n_vc)


if __name__ == "__main__":
    preenche()
