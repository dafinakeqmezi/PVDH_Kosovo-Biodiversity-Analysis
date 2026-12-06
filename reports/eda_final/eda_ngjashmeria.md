# Ngjashmëria për atributet e thjeshta

**Autor:** Jeta Syla
**Data:** 06.12.2026

Tabela është në nivel specie. Nga 4,095 speciet jo-bosh që kanë komunë, 775 kanë kategori LC–CR dhe 1,606 kanë të paktën një lartësi. Të tria atributet i kanë 176 specie: 93 insekte, 78 bimë, 3 kërpudha dhe 2 të tjera. NE (3,308 specie), DD (11) dhe EX (1, Calathus mollis) nuk hyjnë në renditje. Zogjtë janë 255 specie dhe asnjëra nuk ka lartësi të njohur, prandaj nuk hyjnë te 176. E njëjta gjë vlen për 63 speciet e grupit E panjohur.

Grupi dhe kategoria janë një vlerë për specie. Lartësia është mediana e rreshtave me lartësi të njohur. Hendeku i medianave është 2086.32 m, nga Lycopus europaeus (374.68 m) te Oropodisma macedonica (2461 m).

## Vendimi

Çifti quhet i ngjashëm sipas një atributi kur s = 1. Sipas të treve, kjo do të thotë i njëjti grup, i njëjti kod IUCN dhe e njëjta medianë lartësie. Ka 18 çifte të tilla, nga 15,400 çifte. Te atributi nominal s është vetëm 0 ose 1, prandaj i njëjti prag u përdor edhe te renditja dhe te lartësia.

Matrica e lartësisë përdor s = 1 − (d − min d) / (max d − min d). Këtu min d është 0 dhe max d është 2086.32 m. Formula s = 1 / (1 + d) mbi metrat e papërpunuara ka medianë 0.0029. 81.1% e çifteve kanë s < 0.01, dhe vetëm 47 çifte kanë s > 0.5. Ato 47 kanë d < 1 m. Shembulli me d = 32 m jep 1 / 33 = 0.030, kurse ngjashmëria e normalizuar është 0.985. Pasi lartësia pjesëtohet me hendekun 2086.32 m, e njëjta formulë 1 / (1 + d) për këtë çift jep 0.985, dhe mediana e të gjitha çifteve bëhet 0.859.

s = −d mbetet në metra. Për shembullin është −32, prandaj nuk krahasohet me s = 0 ose s = 1 të grupit.

## Tabela

| Tipi | Atributi | Distanca | Ngjashmëria | Shembull me 2 specie |
| --- | --- | --- | --- | --- |
| Nominal | `taxon_group` | d = 0 kur vlerat janë të njëjta, përndryshe 1 | s = 1 − d | Lycaena dispar dhe Morimus funereus janë Insekte. d = 0, s = 1 |
| Ordinal | `iucnRedListCategory`, LC < NT < VU < EN < CR, kodet 0–4 | d = |x − y| / 4 | s = 1 − d | NT = 1 dhe VU = 2. d = 0.25, s = 0.75 |
| Raport | mediana e `elevation` | d = |x − y| në metra | s = 1 − (d − min d) / (max d − min d) | 481 m dhe 449 m. d = 32 m. s = 0.985. Pa normalizim, 1 / (1 + d) = 0.030 |

## Kontrolli me dorë

- Lycaena dispar (Insekte, NT, 481 m) dhe Morimus funereus (Insekte, VU, 449 m). Nominal: d = 0, s = 1. Ordinal: d = 0.25, s = 0.75. Lartësia: d = 32 m, 1 / (1 + d) = 0.030, s e normalizuar = 0.985.
- Gomphus vulgatissimus (Insekte, LC, 906.5 m) dhe Isophya modestior (Insekte, LC, 906.5 m). Nominal: d = 0, s = 1. Ordinal: d = 0.00, s = 1.00. Lartësia: d = 0 m, 1 / (1 + d) = 1.000, s e normalizuar = 1.000.
- Aesculus hippocastanum (Bimë, VU, 626.26 m) dhe Cheilosia balkana (Insekte, EN, 997 m). Nominal: d = 1, s = 0. Ordinal: d = 0.25, s = 0.75. Lartësia: d = 370.74 m, 1 / (1 + d) = 0.003, s e normalizuar = 0.822.

Vlerat e dorës përputhen me tri qelizat përkatëse të matricave.

## Çiftet me s = 1 te të tria

- Lysimachia punctata – Trifolium pratense: Bimë, LC, 586 m (1 dhe 1 lartësi)
- Medicago prostrata – Pinus mugo: Bimë, LC, 1800 m (2 dhe 1 lartësi)
- Boloria pales – Erebia epiphron: Insekte, LC, 2075 m (1 dhe 1 lartësi)
- Erebia gorge – Erebia tyndarus: Insekte, LC, 1714 m (1 dhe 5 lartësi)
- Erebia oeme – Hipparchia fagi: Insekte, LC, 1033 m (6 dhe 8 lartësi)
- Gomphus vulgatissimus – Isophya modestior: Insekte, LC, 906.5 m (2 dhe 2 lartësi)
- Ischnura elegans – Pyrrhosoma nymphula: Insekte, LC, 779 m (2 dhe 2 lartësi)
- Isophya speciosa – Pholidoptera aptera: Insekte, LC, 966 m (5 dhe 1 lartësi)
- Leptophyes punctatissima – Mantis religiosa: Insekte, LC, 490 m (1 dhe 25 lartësi)
- Leptophyes punctatissima – Pieris balcana: Insekte, LC, 490 m (1 dhe 7 lartësi)
- Leptophyes punctatissima – Saturnia pavoniella: Insekte, LC, 490 m (1 dhe 1 lartësi)
- Mantis religiosa – Pieris balcana: Insekte, LC, 490 m (25 dhe 7 lartësi)
- Mantis religiosa – Saturnia pavoniella: Insekte, LC, 490 m (25 dhe 1 lartësi)
- Meconema thalassinum – Sympetrum meridionale: Insekte, LC, 717 m (5 dhe 1 lartësi)
- Pieris balcana – Saturnia pavoniella: Insekte, LC, 490 m (7 dhe 1 lartësi)
- Parmelia saxatilis – Parmeliopsis ambigua: Kërpudha, LC, 2000 m (7 dhe 2 lartësi)
- Parmelia saxatilis – Parmeliopsis hyperopta: Kërpudha, LC, 2000 m (7 dhe 1 lartësi)
- Parmeliopsis ambigua – Parmeliopsis hyperopta: Kërpudha, LC, 2000 m (2 dhe 1 lartësi)

5 çifte kanë të paktën dy lartësi te secila specie. Te 13 çiftet e tjera, të paktën njëra specie ka një lartësi të vetme. s = 1 aty është përputhje e medianës së llogaritur.

Tri matricat 176 × 176 janë `reports/eda_ngjashmeria_nominal.csv`, `reports/eda_ngjashmeria_ordinal.csv` dhe `reports/eda_ngjashmeria_lartesi.csv`. Figura është `reports/figures/06_ngjashmeria.png`. Asnjë rresht i të dhënave nuk u ndryshua.
