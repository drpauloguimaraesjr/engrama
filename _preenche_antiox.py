# -*- coding: utf-8 -*-
"""Preenche a classe Antioxidantes & detox (antiox) — 25 ativos, zero fontes.

Rodada 2 (02/08/2026). Fontes: PubMed/literatura primária pesquisada na web.
Registro denso: n, desenho, desfecho, e a limitação colada no achado.
"""
import io, json, re, unicodedata

ARQ = "_injetaveis_ativos.json"


def norm(s):
    s = unicodedata.normalize('NFD', s or '')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


# ── ÁCIDO ALFA-LIPOICO ────────────────────────────────────────
ALA = dict(
    mecanismo=(
        "Ditiol de 8 carbonos, cofator da piruvato-desidrogenase e da alfa-cetoglutarato-desidrogenase. "
        "Anfipático — atua em fase aquosa e lipídica. Regenera glutationa, vitamina C e vitamina E; "
        "quela metais de transição. Em dose farmacológica aumenta o fluxo sanguíneo endoneural e a "
        "condução nervosa, que é o racional na polineuropatia diabética."),
    indicacoes=(
        "Polineuropatia diabética sintomática — única indicação com ensaio de fase III por via EV. "
        "Todo o resto (hepatopatia, 'detox', antienvelhecimento, performance) é extrapolação."),
    evidencia=(
        "Ziegler et al., Diabet Med 2004 — meta-análise de 4 ECRs duplo-cegos placebo-controlados "
        "(ALADIN I, ALADIN III, SYDNEY, NATHAN II), n=1.258 (716 ALA / 542 placebo). "
        "600 mg/dia EV por 3 semanas melhorou de forma clinicamente relevante tanto sintomas positivos "
        "(TSS — Total Symptom Score no pé, medido diariamente) quanto déficits neuropáticos ao exame. "
        "LIMITE: 3 semanas é o horizonte testado por via EV — não há dado de manutenção parenteral longa. "
        "Meta-análises posteriores da via ORAL mostram efeito menor e mais heterogêneo; a robustez do "
        "resultado geral se sustentou em subanálise oral × EV, mas os ensaios-âncora de 600 mg são EV."),
    doses=(
        "600 mg/dia EV, diluído, por 3 semanas — é a posologia dos ensaios, não uma extrapolação. "
        "Infundir protegido da luz (fotossensível). Doses acima de 600 mg não mostraram ganho adicional "
        "em ALADIN III e aumentaram efeito adverso."),
    complicacoes=(
        "Perfil favorável nos ensaios. Náusea dose-dependente é o mais frequente. "
        "Risco real e subvalorizado: HIPOGLICEMIA — melhora a captação de glicose e pode exigir ajuste "
        "de insulina/secretagogo. Descrita síndrome autoimune de insulina (anticorpo anti-insulina, "
        "hipoglicemia grave), com predomínio em portadores de HLA-DRB1*04:06 — relevante em população "
        "de origem asiática. Deficiência de tiamina agrava: repor B1 antes em etilista ou desnutrido."),
    artigos=[
        "Ziegler D, Nowak H, Kempler P, Vargha P, Low PA. Treatment of symptomatic diabetic polyneuropathy "
        "with the antioxidant alpha-lipoic acid: a meta-analysis. Diabet Med. 2004;21(2):114-21. "
        "PMID 14984445 — 4 ECRs, n=1.258, 600 mg/dia EV × 3 semanas.",
        "Mijnhout GS et al. Alpha lipoic acid for symptomatic peripheral neuropathy in patients with "
        "diabetes: a meta-analysis of randomized controlled trials. Int J Endocrinol. 2012;2012:456279.",
    ])

# ── NAC ───────────────────────────────────────────────────────
NAC = dict(
    mecanismo=(
        "Precursor de cisteína — o aminoácido limitante da síntese de glutationa. Repõe GSH hepática "
        "consumida pela conjugação do NAPQI (metabólito tóxico do paracetamol). Efeito adicional "
        "mucolítico por cisão de pontes dissulfeto e vasodilatador/inotrópico na fase tardia."),
    indicacoes=(
        "Intoxicação por paracetamol — indicação com bula, protocolo definido e mortalidade evitada. "
        "É o padrão-ouro do uso EV. Nefroproteção por contraste: literatura ampla e NEGATIVA "
        "(PRESERVE, NEJM 2018, n=5.177: sem benefício). Uso como 'antioxidante geral' ou 'detox': "
        "sem desfecho."),
    evidencia=(
        "O regime EV de 21 h (150 mg/kg → 50 mg/kg → 100 mg/kg) é padrão desde Prescott. "
        "Regime SNAP de 12 h (Escócia/Newcastle): análise secundária mostra REDUÇÃO das reações "
        "anafilactoides sem comprometer a proteção hepática em todas as faixas etárias — é a direção "
        "para onde o padrão está migrando. "
        "Fora do paracetamol o quadro é outro: em nefropatia por contraste os ensaios grandes são negativos."),
    doses=(
        "Paracetamol, regime clássico 21 h EV: 150 mg/kg em 15–60 min → 50 mg/kg em 4 h → "
        "100 mg/kg em 16 h. Diluir; infusão da dose de ataque em 60 min (e não em 15) reduz reação "
        "anafilactoide. Fora dessa indicação não há posologia validada."),
    complicacoes=(
        "REAÇÃO ANAFILACTOIDE é o evento definidor: 17% nas primeiras 2 h (18% com ataque em 15 min "
        "× 14% com ataque em 60 min). Não é IgE-mediada — é liberação direta de histamina, "
        "dose e velocidade dependente. Predomínio cutâneo (urticária, prurido, angioedema); "
        "forma sistêmica com hipotensão e broncoespasmo é minoria. Pico entre 1–5 h do início. "
        "Mais grave em mulheres e em overdose aguda única; PARADOXO ÚTIL: concentração sérica de "
        "paracetamol mais ALTA associa-se a MENOS reação. "
        "Conduta: 92% resolvem com anti-histamínico; suspender a infusão, tratar, reiniciar em ritmo menor. "
        "Nunca abortar o tratamento definitivamente por reação cutânea."),
    artigos=[
        "Yarema M et al. Anaphylactoid reactions to intravenous N-acetylcysteine during treatment for "
        "acetaminophen poisoning. J Med Toxicol. 2018;14(2):120-127. PMID 29423816 — revisão retrospectiva, "
        "34 hospitais canadenses, 1980–2005.",
        "Acetadote (acetylcysteine) injection — bula FDA (NDA 21-539): 17% de reação anafilactoide nas 2 h.",
        "SNAP 12-hour acetylcysteine regimen — análise secundária: menos reação anafilactoide sem perda "
        "de proteção hepática.",
    ])

# ── GLUTATIONA ────────────────────────────────────────────────
GSH = dict(
    mecanismo=(
        "Tripeptídeo (glutamato-cisteína-glicina), principal tampão redox intracelular e substrato da "
        "glutationa-peroxidase e das GSTs. PROBLEMA FARMACOCINÉTICO CENTRAL: a GSH exógena é degradada "
        "pela gama-glutamil-transpeptidase na membrana; a captação celular do tripeptídeo íntegro é "
        "mínima. O que sobe intracelularmente vem da cisteína liberada — o que torna NAC um caminho "
        "mais direto e mais barato para o mesmo alvo."),
    indicacoes=(
        "Nenhuma indicação com desfecho positivo em ECR por via EV. "
        "Quimioproteção contra cisplatina e Parkinson são os cenários mais estudados — ambos sem "
        "confirmação. Uso estético para clareamento cutâneo: sem eficácia demonstrada e com alerta "
        "regulatório (FDA e ANVISA)."),
    evidencia=(
        "Hauser RA et al., Mov Disord 2009 — ECR duplo-cego placebo-controlado, n=21 (11 GSH / 10 placebo), "
        "1.400 mg EV 3×/semana por 4 semanas em Parkinson com controle motor inadequado. "
        "RESULTADO NEGATIVO: UPDRS AVD+motor melhorou 2,8 unidades a mais no grupo GSH (p=0,32) e nas "
        "8 semanas seguintes PIOROU 3,5 unidades a mais (p=0,54). Bem tolerada, sem sinal de segurança. "
        "Leitura honesta: é um piloto com n=21 — não tem poder para excluir efeito pequeno, mas também "
        "não sustenta nenhuma promessa. Os autores falam em 'possibilidade de efeito sintomático leve, "
        "a ser avaliada em estudo maior'. Esse estudo maior não veio."),
    doses=(
        "1.400 mg EV 3×/semana é a dose do único ECR publicado — e o ensaio foi negativo. "
        "Não existe posologia validada por desfecho para nenhuma indicação."),
    complicacoes=(
        "Bem tolerada nos ensaios; sem retirada por evento adverso no ECR de Hauser. "
        "Descritos broncoespasmo em asmático (relatos com a forma inalatória) e reação no sítio. "
        "O risco maior aqui não é toxicológico, é de comunicação: prometer 'detox' ou clareamento "
        "com um fármaco cujo único ECR foi negativo entra no que o CFM veda como promessa terapêutica."),
    artigos=[
        "Hauser RA, Lyons KE, McClain T, Carter S, Perlmutter D. Randomized, double-blind, pilot evaluation "
        "of intravenous glutathione in Parkinson's disease. Mov Disord. 2009;24(7):979-83. PMID 19230029 — "
        "n=21, 1.400 mg EV 3×/sem × 4 sem, desfecho primário NEGATIVO.",
    ])

# ── EDTA SÓDICO ───────────────────────────────────────────────
EDTA_NA = dict(
    mecanismo=(
        "Quelante hexadentado. Liga cálcio e metais divalentes/trivalentes. "
        "DISTINÇÃO QUE MATA: o edetato DISSÓDICO (Na2EDTA) sequestra cálcio sérico e causa hipocalcemia "
        "aguda; o edetato CÁLCICO DISSÓDICO (CaNa2EDTA) já vem saturado com cálcio e é o de intoxicação "
        "por chumbo. Trocar um pelo outro é erro fatal documentado."),
    indicacoes=(
        "Doença cardiovascular: NÃO — ver evidência abaixo. "
        "Hipercalcemia e intoxicação digitálica são usos históricos, hoje superados por opções melhores. "
        "'Detox' de metais em paciente sem intoxicação comprovada não tem indicação."),
    evidencia=(
        "A história completa em dois ensaios, e o segundo derruba o primeiro. "
        "TACT (JAMA 2013, n=1.708, pós-IAM): redução de 18% em eventos cardiovasculares, com maior "
        "benefício no subgrupo diabético — resultado que sempre foi contestado por problemas de conduta "
        "e perda de seguimento. "
        "TACT2 (JAMA 2024, n≈1.000, 88 sítios EUA/Canadá, 2×2 fatorial, duplo-mascarado, pós-IAM COM "
        "diabetes — desenhado exatamente para confirmar o subgrupo que mais respondeu): "
        "reduziu o chumbo sanguíneo em >60%, provando que quelou de verdade — e NÃO teve efeito no "
        "desfecho primário composto (mortalidade total, IAM, AVC, revascularização, internação por angina "
        "instável) nem em nenhum secundário. "
        "CONCLUSÃO: quelação com EDTA não reduz evento cardiovascular. O sinal do TACT não se replicou "
        "no cenário mais favorável possível."),
    doses=(
        "Não há posologia a recomendar para uso cardiovascular — a indicação não se sustenta. "
        "Se usado para hipercalcemia (hoje excepcional), infusão lenta e obrigatoriamente monitorizada."),
    complicacoes=(
        "HIPOCALCEMIA AGUDA com tetania, arritmia e parada — mecanismo das mortes descritas por troca "
        "de edetato dissódico por cálcico dissódico. Nefrotoxicidade por necrose tubular. "
        "Infusão rápida é o fator de risco central."),
    artigos=[
        "Lamas GA et al. Edetate disodium-based chelation for patients with a previous myocardial infarction "
        "and diabetes: TACT2 randomized clinical trial. JAMA. 2024. PMID 39141382 — n≈1.000, 88 sítios; "
        "chumbo −60%, desfecho primário NEGATIVO.",
        "Lamas GA et al. Effect of disodium EDTA chelation regimen on cardiovascular events in patients with "
        "previous myocardial infarction: TACT randomized trial. JAMA. 2013;309(12):1241-50 — n=1.708, "
        "sinal positivo NÃO replicado.",
    ])

# ── EDTA CÁLCICO ──────────────────────────────────────────────
EDTA_CA = dict(
    mecanismo=(
        "Edetato cálcico dissódico (CaNa2EDTA). Já saturado com cálcio — troca o cálcio pelo chumbo, "
        "formando quelato estável de excreção renal. Não causa a hipocalcemia do edetato dissódico. "
        "Não atravessa bem a barreira hematoencefálica: não remove chumbo do SNC."),
    indicacoes=(
        "Intoxicação por chumbo — indicação clássica, com bula e recomendação de CDC/AAP. "
        "Chumbo >70 µg/dL, com ou sem encefalopatia: internar e quelar."),
    evidencia=(
        "Indicação estabelecida por décadas de uso, não por ECR moderno de desfecho duro. "
        "Em intoxicação MODERADA na infância o quadro é diferente: quelação reduz a plumbemia, "
        "mas o benefício cognitivo é o ponto frágil — o ensaio TLC com succímero não demonstrou ganho "
        "de desenvolvimento. Quelar não desfaz a lesão já instalada."),
    doses=(
        "50 mg/kg/dia EV, em dose única em várias horas ou em infusão contínua. "
        "REGRA DE OURO NA ENCEFALOPATIA: BAL PRIMEIRO, pelo menos 4 h antes do CaNa2EDTA. "
        "CaNa2EDTA isolado pode AGRAVAR a encefalopatia por redistribuir chumbo para o SNC. "
        "Com edema cerebral, preferir a via IM — a infusão EV pode elevar a pressão intracraniana "
        "de forma letal."),
    complicacoes=(
        "Necrose tubular aguda (dose e hidratação dependentes) — monitorar função renal e diurese. "
        "Depleção de zinco com uso prolongado. Elevação de transaminases. "
        "Aumento letal da PIC na encefalopatia com edema, se administrado EV."),
    artigos=[
        "Calcium Disodium Versenate (edetate calcium disodium) — bula FDA (NDA 8-922): 50 mg/kg/dia; "
        "BAL antes do EDTA na encefalopatia; via IM se edema cerebral.",
        "CDC/AAP — manejo da intoxicação por chumbo na infância: quelação se plumbemia >70 µg/dL.",
    ])

# ── DMPS ──────────────────────────────────────────────────────
DMPS = dict(
    mecanismo=(
        "Ácido 2,3-dimercapto-1-propanossulfônico. Ditiol hidrossolúvel — os dois grupos sulfidrila "
        "quelam mercúrio e arsênico. Vantagem sobre o BAL: hidrossolúvel, menos tóxico e, "
        "crucialmente, NÃO redistribui mercúrio para o cérebro."),
    indicacoes=(
        "Intoxicação por mercúrio (inorgânico) e por arsênico, com exposição documentada. "
        "Não é agente de 'detox de metais' em paciente assintomático com exame de cabelo alterado."),
    evidencia=(
        "AQUI ESTÁ A LACUNA, E ELA É GRANDE: em modelo animal o DMPS reduz a toxicidade aguda de sais "
        "inorgânicos de mercúrio e de arsênico quando dado precocemente (minutos a horas). "
        "Em humanos, NÃO HÁ ECR duplo-cego placebo-controlado demonstrando eficácia terapêutica — "
        "nem na intoxicação aguda, nem na crônica. O uso é sustentado por farmacologia, série de casos "
        "e consenso toxicológico. "
        "Registrado ainda: em injeção intencional de mercúrio ELEMENTAR, nem DMPS nem DMSA eliminam "
        "quantitativamente o metal — a quelação não resolve esse cenário."),
    doses=(
        "3–5 mg/kg a cada 4 h por infusão EV LENTA em 20 min (solução aquosa, tipicamente 50 mg/mL). "
        "Via oral na intoxicação crônica: 100 mg 3–4×/dia. "
        "Diluição e velocidade importam — o bolus rápido é o que provoca hipotensão."),
    complicacoes=(
        "Hipotensão e taquicardia se infundido rápido. Reação cutânea (exantema, Stevens-Johnson raro). "
        "Depleção de oligoelementos essenciais — cobre e zinco — com uso repetido; dosar e repor. "
        "Náusea, cefaleia."),
    artigos=[
        "Kosnett MJ. The role of chelation in the treatment of arsenic and mercury poisoning. "
        "J Med Toxicol. 2013;9(4):347-54. PMID 24178900 — ausência de ECR em humanos.",
        "Unithiol (DMPS). In: Poisoning & Drug Overdose, 7e — posologia 3–5 mg/kg a cada 4 h EV em 20 min.",
    ])

# ── DMSO ──────────────────────────────────────────────────────
DMSO = dict(
    mecanismo=(
        "Solvente aprótico dipolar. Atravessa membranas e carreia solutos com ele. "
        "Captura radical hidroxila, inibe agregação plaquetária e reduz edema. "
        "É também o crioprotetor padrão de produtos celulares — e é por essa porta que a maior parte "
        "da experiência humana com DMSO endovenoso existe: infusão de células criopreservadas."),
    indicacoes=(
        "Cistite intersticial / síndrome da bexiga dolorosa, por via INTRAVESICAL. "
        "É a única via aprovada — RIMSO-50, FDA 1978, e segue sendo a única instilação vesical aprovada "
        "para essa indicação."),
    evidencia=(
        "ALERTA DE CATÁLOGO: a bula do RIMSO-50 diz textualmente que NÃO é para injeção intramuscular "
        "ou intravenosa. O produto listado no seu catálogo como 'DMSO — EV (exclusivo)' contraria a "
        "única bula existente do fármaco. "
        "A experiência com DMSO EV vem de análise retrospectiva de toxicidade em transplantados "
        "(veículo do criopreservante), não de ensaio terapêutico — e nessa série a toxicidade é "
        "proporcional à carga infundida."),
    doses=(
        "Intravesical: 50 mL de solução a 50%, retido 15 min, a cada 1–2 semanas. "
        "Por via EV não há posologia terapêutica validada. Não improvisar."),
    complicacoes=(
        "Perfil EV mediado por liberação de histamina: tosse, rubor, exantema, aperto torácico, "
        "sibilância, náusea/vômito, instabilidade cardiovascular. "
        "EM DOSE MAIS ALTA, descritos em humanos: arritmia fatal, parada respiratória com hemorragia "
        "alveolar difusa, convulsão, leucoencefalopatia e hemoglobinúria. "
        "Há relato forense de morte durante infusão de DMSO em contexto de medicina alternativa. "
        "Hálito e odor corporal sulfuroso são universais e inevitáveis (dimetilsulfeto exalado)."),
    artigos=[
        "RIMSO-50 (dimethyl sulfoxide irrigation, USP) — bula FDA: aprovado 1978, intravesical; "
        "NOT FOR INTRAMUSCULAR OR INTRAVENOUS INJECTION.",
        "Retrospective analysis of intravenous DMSO toxicity in transplant patients. "
        "Biol Blood Marrow Transplant. 2013 — toxicidade proporcional à carga infundida.",
        "Causes of death during the intravenous infusion of dimethylsulphoxide and hydrogen peroxide in "
        "the course of alternative medicine therapy. 2023 (relato forense).",
    ])

# ── PERÓXIDO DE HIDROGÊNIO ────────────────────────────────────
H2O2 = dict(
    mecanismo=(
        "Oxidante. Decomposto pela catalase em água e OXIGÊNIO MOLECULAR — e é exatamente esse "
        "oxigênio, liberado dentro do vaso, que forma o êmbolo gasoso. O mecanismo terapêutico "
        "proposto e o mecanismo letal são o mesmo mecanismo."),
    indicacoes=(
        "NENHUMA por via endovenosa. Não há indicação aprovada em nenhuma agência."),
    evidencia=(
        "Não existe ECR de qualquer porte que valide infusão EV de peróxido para qualquer condição. "
        "O FDA não aprova a via e emitiu alerta formal contra o uso interno de peróxido de alta "
        "concentração. "
        "O que a literatura registra são desfechos: relato forense de 2023 documenta óbito de mulher "
        "após infusão preparada em concentração muito acima do seguro — causa da morte estabelecida "
        "como falência cardiopulmonar aguda por embolia gasosa em vasos coronarianos e cerebrais."),
    doses="Não se aplica. Não há dose segura estabelecida por via endovenosa.",
    complicacoes=(
        "EMBOLIA GASOSA — AVC, IAM, parada, morte. Hemólise intravascular e anemia hemolítica. "
        "Flebite química no sítio. Reação alérgica grave. "
        "Este é o único ativo desta classe cuja ficha existe para DESACONSELHAR, não para orientar uso."),
    artigos=[
        "FDA — alerta ao consumidor contra uso interno de peróxido de hidrogênio de alta concentração (2006).",
        "Causes of death during the intravenous infusion of dimethylsulphoxide and hydrogen peroxide in "
        "the course of alternative medicine therapy. 2023 — óbito por embolia gasosa coronariana e cerebral.",
    ])

# ── MSM ───────────────────────────────────────────────────────
MSM = dict(
    mecanismo=(
        "Dimetilsulfona — metabólito oxidado do DMSO. Doador de enxofre; ação anti-inflamatória "
        "atribuída à inibição de NF-κB e à redução de IL-6 e TNF-α."),
    indicacoes=(
        "Osteoartrite de joelho e dor musculoesquelética — por via ORAL, com efeito pequeno. "
        "Por via injetável: nenhuma indicação sustentada."),
    evidencia=(
        "Toda a base humana é ORAL: 500 mg a 6 g/dia, 10 dias a 16 semanas, incluindo piloto em "
        "osteoartrite de joelho e estudo de estresse oxidativo pós-exercício exaustivo. "
        "Para a via INJETÁVEL a busca não recuperou ensaio clínico humano — as alegações de benefício "
        "'dramático' em doente agudo por via EV aparecem em documento de PATENTE, não em literatura "
        "revisada por pares. Isso é um tipo de fonte, mas não é evidência."),
    doses=(
        "Oral: 1,5–6 g/dia nos estudos. Por via injetável não há posologia validada em humanos."),
    complicacoes=(
        "Oral: desconforto gastrintestinal, náusea, cefaleia — leves. "
        "Parenteral: perfil não caracterizado em humanos. Ausência de relato de dano não é "
        "demonstração de segurança; é ausência de dado."),
    artigos=[
        "Butawan M, Benjamin RL, Bloomer RJ. Methylsulfonylmethane: applications and safety of a novel "
        "dietary supplement. Nutrients. 2017;9(3):290 — revisão; base humana oral.",
        "Kim LS et al. Efficacy of methylsulfonylmethane (MSM) in osteoarthritis pain of the knee: "
        "a pilot clinical trial. Osteoarthritis Cartilage. 2006;14(3):286-94 — oral.",
    ])

# ── NANOMICELAS / POLIFENÓIS ──────────────────────────────────
def polifenol(nome, extra=""):
    return dict(
        mecanismo=(
            "Polifenol de baixa solubilidade aquosa. Alvos pleiotrópicos in vitro — NF-κB, Nrf2, "
            "COX-2, sirtuínas. A formulação micelar existe para contornar o problema real destas "
            "moléculas, que é farmacocinético: absorção oral <1%."),
        indicacoes=(
            "Nenhuma indicação estabelecida por via parenteral em humanos. " + extra),
        evidencia=(
            "O desenvolvimento parenteral existe, mas está em fase PRÉ-CLÍNICA. Soluções injetáveis de "
            "curcumina e resveratrol foram desenvolvidas e testadas contra linhagens de câncer de pulmão "
            "in vitro, com hemólise <10% (considerado não-hemolítico) — isso é caracterização "
            "físico-química, não desfecho clínico. "
            "A literatura HUMANA de micelas é ORAL e mede biodisponibilidade, não desfecho: formulação "
            "micelar de curcumina atingiu exposição 24× maior que extrato padrão em 24 h; formulação "
            "micelar de crisina-quercetina-rutina teve exposição sistêmica >2× a da forma não formulada, "
            "bem tolerada, com eventos adversos leves e reversíveis. "
            "Ou seja: sabe-se como fazer o composto circular. Não se sabe se, circulando, ele muda "
            "algum desfecho — e por via EV em humano isso não foi testado."),
        doses=(
            "Sem posologia parenteral validada em humanos. Os números que circulam são derivados de "
            "estudo oral ou de modelo animal e não se transportam para a via EV."),
        complicacoes=(
            "Não caracterizadas em humanos por via parenteral. "
            "Atenção ao VEÍCULO: em formulação micelar boa parte do risco de infusão vem do "
            "surfactante (reação de hipersensibilidade, liberação de histamina), não do polifenol. "
            "Curcumina em dose alta tem interação relevante: inibe CYP3A4 e P-gp, e potencializa "
            "anticoagulante."),
        artigos=[
            "Utility of intravenous curcumin nanodelivery systems for improving in vivo pharmacokinetics "
            "and anticancer pharmacodynamics. 2022 — revisão; estágio pré-clínico.",
            "Development and in vitro cytotoxicity evaluation of individual and combined injectable "
            "solutions of curcumin and resveratrol against lung cancer cells. Antioxidants. 2025;14(8):983 "
            "— in vitro; hemólise <10%.",
            "Comparative pharmacokinetics and safety of a micellar chrysin-quercetin-rutin formulation: "
            "a randomized crossover trial — ORAL, exposição >2×.",
        ])


# ── mapa: fragmento normalizado do nome → conteúdo ────────────
MAPA = [
    ('acido lipoico', ALA), ('acido alfa lipoico', ALA),
    ('nac n acetil cisteina', NAC), ('n acetil cisteina', NAC),
    ('l glutathion', GSH),
    ('edta sodico', EDTA_NA), ('edta de sodio', EDTA_NA),
    ('edta calcico', EDTA_CA),
    ('dmps', DMPS),
    ('dmso', DMSO),
    ('peroxido de hidrogenio', H2O2),
    ('msm', MSM),
    ('nanomicelas de curcuminoides', polifenol('curcumina')),
    ('curcumina', polifenol('curcumina')),
    ('nanomicelas de quercetina', polifenol('quercetina')),
    ('nanomicelas de resveratrol', polifenol('resveratrol')),
    ('nanomicelas de luteolina', polifenol('luteolina')),
    ('nanomicelas de baicalina', polifenol('baicalina')),
    ('nanomicelas de troxerrutina', polifenol('troxerrutina')),
]


def preenche():
    with io.open(ARQ, encoding='utf-8') as fh:
        j = json.load(fh)

    g = next(x for x in j['grupos'] if x['id'] == 'antiox')
    n = 0
    tocados = []
    for a in g['ativos']:
        nn = norm(a['nome'])
        achou = None
        for frag, cont in MAPA:
            if nn.startswith(frag) or frag in nn:
                achou = cont
                break
        if not achou:
            continue
        for k, v in achou.items():
            a[k] = list(v) if isinstance(v, list) else v
        a['status'] = 'consolidado'
        n += 1
        tocados.append(a['nome'])

    with io.open(ARQ, 'w', encoding='utf-8') as fh:
        json.dump(j, fh, ensure_ascii=False, indent=1)

    print('antiox: %d de %d fichas preenchidas' % (n, len(g['ativos'])))
    for t in tocados:
        print('  ·', t)
    faltam = [a['nome'] for a in g['ativos'] if a['status'] != 'consolidado']
    if faltam:
        print('AINDA AGUARDANDO:', ' | '.join(faltam))


if __name__ == '__main__':
    preenche()
