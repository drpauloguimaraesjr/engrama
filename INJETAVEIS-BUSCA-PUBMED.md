# Injetáveis · roteiro de busca no PubMed

As duas classes com mais ativos e **nenhuma fonte**: `Outros aminoácidos` (50) e `Antioxidantes & detox` (25).
Aqui estão os nomes agrupados por substância real (tirando as duplicatas do catálogo), com o termo em inglês
e a busca pronta.

## Modelo de busca — cole no PubMed e troque só o nome

```
"SUBSTÂNCIA"[tiab] AND (intravenous[tiab] OR parenteral[tiab] OR intramuscular[tiab] OR infusion[tiab])
```

Depois filtre na barra lateral: **Randomized Controlled Trial**, **Meta-Analysis**, **Systematic Review**.
Se voltar vazio com o filtro de via, tire o filtro — a ausência já é um achado e deve ir para o campo
`evidencia` da ficha como *"não há literatura por via parenteral"*.

---

# 🧩 Outros aminoácidos & derivados — 50 ativos → 27 substâncias

## 🟢 Prioridade alta — literatura endovenosa existe de verdade

| Ficha (pt) | Termo PubMed (en) | Por onde começar |
|---|---|---|
| Alanil-glutamina | `alanyl-glutamine` OR `glutamine dipeptide` | nutrição parenteral, ESPEN, paciente crítico |
| L-Glutamina | `glutamine` | parenteral nutrition, critically ill |
| L-Ornitina | `L-ornithine L-aspartate` OR `LOLA` | encefalopatia hepática — há meta-análises de EV |
| Acetil-L-carnitina | `acetyl-L-carnitine` | neuropatia diabética, neuropatia por quimioterapia |
| L-Carnitina *(já consolidada)* | `levocarnitine` | hemodiálise — é indicação aprovada em bula |
| L-Arginina | `L-arginine` | função endotelial, teste de estímulo de GH |
| L-Citrulina | `L-citrulline` | hipertensão pulmonar, pós-operatório cardíaco |
| Alfa-GPC | `choline alfoscerate` OR `alpha-GPC` | há estudos IM e EV em declínio cognitivo |
| Glicina | `glycine` | solução de irrigação, síndrome pós-RTU |
| SAMe | `S-adenosylmethionine` OR `ademetionine` | colestase, hepatopatia — formulação EV existe |
| Pool de aminoácidos / essenciais | `amino acid solution` `parenteral nutrition` | base da nutrição parenteral |

## 🟡 Prioridade média — pode existir, vale a busca

| Ficha (pt) | Termo PubMed (en) |
|---|---|
| L-Lisina | `lysine` |
| L-Prolina | `proline` |
| L-Metionina | `methionine` |
| L-Treonina | `threonine` |
| L-Fenilalanina / DL-fenilalanina | `phenylalanine` |
| L-Tirosina / N-acetil-L-tirosina | `tyrosine` OR `N-acetyltyrosine` |
| L-Serina | `serine` |
| Ácido aspártico | `aspartic acid` OR `aspartate` |
| Colina / cloreto de colina | `choline chloride` |
| Inositol | `myo-inositol` OR `inositol` |
| L-Carnosina | `carnosine` |
| L-Triptofano | `tryptophan` |

## 🔴 Prováveis desertos — busque, mas espere não achar nada por via injetável

Estes existem fartamente **por via oral**. Se não houver nada parenteral, isso precisa estar escrito
na ficha — é informação clínica, não lacuna a esconder.

- Beta-alanina — `beta-alanine` *(literatura de performance é toda oral, carnosina muscular)*
- L-Theanina — `theanine`
- GABA — `gamma-aminobutyric acid` *(não atravessa bem a barreira hematoencefálica)*
- 5-HTP / hidroxitriptofano — `5-hydroxytryptophan`
- L-BAIBA — `beta-aminoisobutyric acid` *(quase só ciência básica e modelo animal)*

---

# 🔮 Antioxidantes & detox — 25 ativos → 18 substâncias

## 🟢 Prioridade alta — são fármacos com uso EV consagrado

| Ficha (pt) | Termo PubMed (en) | Por onde começar |
|---|---|---|
| Ácido alfa-lipoico *(já consolidada)* | `alpha-lipoic acid` OR `thioctic acid` | polineuropatia diabética — ensaios da série ALADIN/SYDNEY, todos EV |
| NAC – N-acetilcisteína | `acetylcysteine` | intoxicação por paracetamol (regime EV padrão), nefroproteção |
| EDTA cálcico | `edetate calcium disodium` OR `CaNa2EDTA` | intoxicação por chumbo — indicação clássica |
| EDTA sódico | `edetate disodium` OR `chelation therapy` | ensaio **TACT** pós-infarto — leitura obrigatória |
| DMPS | `DMPS` OR `dimercaptopropane sulfonate` | intoxicação por mercúrio e arsênico |
| Glutationa | `glutathione` | Parkinson (ensaios pequenos EV), quimioproteção contra cisplatina |

## 🟡 Prioridade média

| Ficha (pt) | Termo PubMed (en) | Observação |
|---|---|---|
| Coenzima Q10 | `coenzyme Q10` OR `ubiquinone` | busque formulação parenteral — a oral já está no Drive |
| Tocoferóis | `alpha-tocopherol` OR `vitamin E` | há vitamina E parenteral em neonatologia |
| DMSO | `dimethyl sulfoxide` | cistite intersticial (intravesical), extravasamento |
| MSM | `methylsulfonylmethane` | quase toda a literatura é oral |
| Catalase | `catalase` | praticamente só ciência básica |
| Peróxido de hidrogênio | `hydrogen peroxide` `intravenous` | **buscar por RELATO DE DANO**: há descrição de embolia gasosa e hemólise fatal. Esta ficha precisa nascer com o alerta, não com a indicação |

## 🔴 As nanomicelas — o buraco real

Curcumina, quercetina, resveratrol, luteolina, baicalina e troxerrutina têm **muita** literatura oral e
**pré-clínica**. Por via injetável em humanos, o esperado é achar pouco ou nada.

| Ficha (pt) | Termo PubMed (en) |
|---|---|
| Curcumina | `curcumin` |
| Quercetina | `quercetin` |
| Resveratrol | `resveratrol` |
| Luteolina | `luteolin` |
| Baicalina | `baicalin` |
| Troxerrutina | `troxerutin` |

Busca específica que vale para todas seis:

```
(curcumin OR quercetin OR resveratrol OR luteolin OR baicalin OR troxerutin)
AND (micelle*[tiab] OR nanoparticle*[tiab] OR liposom*[tiab])
AND (intravenous[tiab] OR parenteral[tiab])
AND humans[Filter]
```

O filtro `humans[Filter]` é o que separa o que serve do que é modelo animal. Se sobrar só rato,
a ficha tem que dizer isso.

---

# ⚖️ Bônus — Minerais & oligoelementos

A classe tem 37 ativos e só ferro e zinco embasados. Os que valem busca imediata:

| Ficha (pt) | Termo PubMed (en) | Por onde começar |
|---|---|---|
| Ferro carboximaltose | `ferric carboxymaltose` | literatura enorme e de alta qualidade — anemia, IC, atleta |
| Cloreto/gluconato de cálcio | `calcium gluconate` OR `calcium chloride` | hipocalcemia, hipercalemia |
| Fosfato de potássio | `potassium phosphate` | reposição, síndrome de realimentação |
| Bicarbonato de sódio | `sodium bicarbonate` | acidose; e tamponamento no esporte (oral) |
| Vanádio | `vanadyl sulfate` OR `vanadium` | busque **toxicidade** — a via injetável é problemática |
| Boro, silício (monometilsilanetriol), cromo | `boron` · `silicon` · `chromium picolinate` | provável deserto por via injetável |

---

## Como me entregar o que achar

Não precisa formatar nada. Manda o PDF, o link do PubMed ou só o **PMID**. Eu leio, escrevo a ficha
no padrão das outras (mecanismo · indicações · evidência · doses · complicações) e registro a fonte
em `artigos[]`.

E se a busca voltar vazia, me avise também — *"não há evidência por via parenteral"* é uma das
frases mais úteis que uma ficha de mentoria pode ter.
