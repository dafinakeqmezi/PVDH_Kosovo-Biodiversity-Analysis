# Qasja likelihood: përzierja e dy shpërndarjeve

**Versioni:** 1.0
**Data:** 06.12.2026 (detyra e 25 nëntorit)
**Statusi:** Qasja likelihood u aplikua mbi 5 vetitë e 38 komunave. Me λ = 0.05 dhe c = 0 kalojnë në A 5 komuna: katër të Mahalanobis-it dhe Viti. Asnjë vlerë nuk fshihet dhe nuk shtohet flamur.

## Metoda

- Input: `processed/agg_municipality_v2.csv` (38 komuna), 5 vetitë e Mahalanobis-it pas `log1p` dhe standardizimit.
- Modeli: D = (1 − λ)·M + λ·A. M është normale shumëdimensionale, me μ dhe Σ nga komunat në M (maximum likelihood). A është uniforme mbi kutinë e vlerave të 5 vetive.
- LL = |M|·log(1 − λ) + Σ log P_M(x) + |A|·log λ + Σ log P_A(x). Në fillim të gjitha komunat janë në M.
- Secila komunë provohet në A, sipas renditjes së ΔLL nga gjendja fillestare. Kur ΔLL > c, komuna mbetet në A, dhe μ e Σ rillogariten pa të.
- ΔLL është e njëjtë mbi `log1p` dhe pas standardizimit, sepse standardizimi e ndryshon dendësinë e M dhe të A me të njëjtin faktor.

## Rezultati

10 komunat me ΔLL më të madh kur të gjitha janë në M, krahasuar me metodat e tjera:

| Komuna | ΔLL | Anomali sipas c | Mahalanobis | Grubbs |
|---|---|---|---|---|
| Graçanicë | 6.60 | c = 0, 2, 5 | **po** (D² 19.44) | jo |
| Kllokot | 3.02 | c = 0, 2 | **po** (D² 15.90) | % e kërcënuara |
| Mamushë | 1.54 | c = 0 | **po** (D² 14.22) | Regjistrime, Specie unike |
| Fushë Kosovë | 0.71 | c = 0, 2, 5 | **po** (D² 13.22) | jo |
| Zubin Potok | -0.04 | jo | jo (D² 12.28) | jo |
| Viti | -4.00 | c = 0 | jo (D² 6.61) | jo |
| Leposaviq | -4.22 | jo | jo (D² 6.25) | jo |
| Junik | -4.23 | jo | jo (D² 6.25) | jo |
| Shtime | -4.24 | jo | jo (D² 6.23) | jo |
| Prishtinë | -4.29 | jo | jo (D² 6.14) | jo |

ΔLL është ndryshimi kur vetëm ajo komunë kalon në A dhe të tjerat janë në M. Kolona e tretë tregon për cilat c komuna mbetet në A pas algoritmit të plotë, me λ = 0.05. MCD (10.3) shënon 16 nga 38 komuna, mes tyre 5 nga 5 komunat e likelihood-it.

Gjurma e algoritmit për λ = 0.05 dhe c = 0:

| Hapi | Komuna | ΔLL kur të gjitha janë në M | ΔLL në hyrje |
|---|---|---|---|
| 1 | Graçanicë | 6.60 | 6.60 |
| 2 | Kllokot | 3.02 | 2.59 |
| 3 | Mamushë | 1.54 | 1.23 |
| 4 | Fushë Kosovë | 0.71 | 11.50 |
| 5 | Viti | -4.00 | 1.87 |

## Ndjeshmëria ndaj λ dhe c

| λ | c | Komuna | Cilat |
|---|---|---|---|
| 0.01 | 0 | 3 | Graçanicë, Kllokot, Fushë Kosovë |
| 0.01 | 2 | 2 | Graçanicë, Fushë Kosovë |
| 0.01 | 5 | 0 | asnjë |
| 0.05 | 0 | 5 | Graçanicë, Kllokot, Mamushë, Fushë Kosovë, Viti |
| 0.05 | 2 | 3 | Graçanicë, Kllokot, Fushë Kosovë |
| 0.05 | 5 | 2 | Graçanicë, Fushë Kosovë |
| 0.1 | 0 | 7 | Graçanicë, Kllokot, Mamushë, Fushë Kosovë, Zubin Potok, Viti, Ranillug |
| 0.1 | 2 | 3 | Graçanicë, Kllokot, Fushë Kosovë |
| 0.1 | 5 | 2 | Graçanicë, Fushë Kosovë |

## Vendimi dhe arsyetimi

| Vendimi | Arsyetimi |
|---|---|
| λ = 0.05 dhe c = 0 | λ është pjesa e pritur e anomalive: 0.05, e njëjta vlerë si `contamination` te Isolation Forest (seksioni 13). c = 0 është rregulla e maximum likelihood: komuna kalon në A kur kjo e rrit likelihood-in. Rezultati varet shumë nga të dyja: nga 0 komuna (λ = 0.01, c = 5) deri në 7 (λ = 0.1, c = 0). |
| Likelihood përdoret si kontroll, pa flamur të ri | Katër komunat e para që kalojnë në A janë pikërisht ato të Mahalanobis-it (Graçanicë, Kllokot, Mamushë, Fushë Kosovë). Viti hyn i pesti, vetëm pasi katër të parat kanë dalë nga M: ΔLL i tij është -4.00 kur të gjitha janë në M dhe 1.87 në hyrje, sepse pa katër komunat Σ tkurret. D² e Vitit është 6.61 (p = 0.25), prandaj nuk shënohet. |
| Graçanica dhe Fushë Kosova e maskojnë njëra-tjetrën | Fushë Kosova ka ΔLL vetëm 0.71 kur të gjitha janë në M, por 12.74 kur vetëm Graçanica është në A. Dalja e Kllokotit dhe e Mamushës nuk e rrit (0.16). Edhe anasjelltas: ΔLL e Graçanicës rritet nga 6.60 në 18.64 pa Fushë Kosovën. Të dyja kanë të njëjtin kombinim (shumë regjistrime për pak specie), prandaj bashkë e zmadhojnë Σ dhe duken më pak të pazakonta. Për këtë arsye mbeten të dyja edhe me c = 5. |
| Kufizimet e modelit | M supozohet normale shumëdimensionale, por Shapiro-Wilk e refuzon normalitetin te 4 nga 5 vetitë (10.7). A uniforme mbi kutinë e vlerave është zgjedhja më e thjeshtë. Me 38 komuna, μ dhe Σ kanë 20 parametra, prandaj çdo komunë që del nga M i ndryshon dukshëm. |

## Dokumentimi i detyrës

- **Input:** `processed/agg_municipality_v2.csv`: 5 vetitë e Mahalanobis-it (38 komuna), pas `log1p` dhe standardizimit.
- **Çka u bë:** Modeli i përzierjes me M normale shumëdimensionale dhe A uniforme; ΔLL për secilën komunë; algoritmi me λ = 0.05 dhe c = 0; gjurma hap pas hapi; ndjeshmëria për λ = 0.01, 0.05, 0.1 dhe c = 0, 2, 5; krahasimi me Mahalanobis, MCD dhe Grubbs.
- **Rreshta para / pas:** 38 / 38 komuna. Asnjë vlerë nuk u fshi ose u ndryshua; nuk u shtua flamur.
- **Pse u bë:** Qasja likelihood është metoda statistikore e Ligjëratës VII për të dhëna që vijnë nga dy shpërndarje. Këtu kontrollon nëse përjashtuesit e Mahalanobis-it dalin edhe me një model tjetër.
- **Output:** tabela Komuna | ΔLL | Anomali sipas c | Mahalanobis | Grubbs, gjurma dhe tabela e ndjeshmërisë λ × c te `reports/perjashtuesit_likelihood.md`; nënseksioni 10.8 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: qasja likelihood`.
- **Decision + Rationale:** shih seksionin "Vendimi dhe arsyetimi".
