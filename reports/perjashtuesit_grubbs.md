# Testi i Grubbs-it dhe kufiri (N − 1)/√N

**Versioni:** 1.0
**Data:** 06.12.2026 (detyra e 21 nëntorit)
**Statusi:** Grubbs u aplikua mbi 5 vetitë e 38 komunave. 2 komuna dalin përjashtues, të dyja edhe te Mahalanobis. Asnjë vlerë nuk fshihet dhe nuk shtohet flamur.

## Metoda

- Input: `processed/agg_municipality_v2.csv` (38 komuna), 5 vetitë e Mahalanobis-it pas `log1p`.
- G = max |x − x̄| / s; G_krit = (N − 1)/√N · √(t² / (N − 2 + t²)), me t nga shpërndarja t me N − 2 shkallë lirie për α / (2N), α = 0.05.
- Kur G > G_krit, vlera hiqet dhe testi përsëritet. Normaliteti kontrollohet me Shapiro-Wilk.

## Rezultati

| Vetia | Shapiro p | Hapi | Komuna | G | G_krit |
|---|---|---|---|---|---|
| Regjistrime | 0.087 | 1 | **Mamushë** | 3.070 | 3.014 |
| Regjistrime | 0.087 | 2 | Graçanicë | 2.371 | 3.003 |
| Specie unike | 0.005 | 1 | **Mamushë** | 3.469 | 3.014 |
| Specie unike | 0.005 | 2 | Kllokot | 2.470 | 3.003 |
| Specie / km² | 0.010 | 1 | Junik | 1.960 | 3.014 |
| Regjistrime / 1,000 banorë | 0.043 | 1 | Graçanicë | 2.467 | 3.014 |
| % e kërcënuara | 0.004 | 1 | **Kllokot** | 3.103 | 3.014 |
| % e kërcënuara | 0.004 | 2 | Shtime | 2.578 | 3.003 |

Komuna është ajo me |z| më të madh në atë hap. Me të zeza: G > G_krit, pra përjashtues. Hapi 2 bëhet mbi 37 komunat që mbeten.

## Kufiri (N − 1)/√N

Në çdo mostër me N vlera |z| ≤ (N − 1)/√N. Me 9 zero dhe një vlerë 1,000,000, |z| është vetëm 2.846.

| N | Kufiri (N − 1)/√N | G_krit (α = 0.05) | \|z\| > 3 i mundshëm? |
|---|---|---|---|
| 5 | 1.789 | 1.715 | **jo** |
| 10 | 2.846 | 2.290 | **jo** |
| 11 | 3.015 | 2.355 | po |
| 38 | 6.002 | 3.014 | po |

Te lartësia sipas klasës (seksioni 5), 13 nga 19 klasa kanë ≤ 10 vlera (44 rreshta), prandaj |z| > 3 nuk mund t'i shënojë.

## Vendimi dhe arsyetimi

| Vendimi | Arsyetimi |
|---|---|
| Grubbs përdoret si kontroll, pa flamur të ri | Testi supozon normalitet, por Shapiro-Wilk e refuzon te 4 nga 5 vetitë edhe pas `log1p`. Të dy komunat që shënon (Mamushë, Kllokot) janë tashmë përjashtues te Mahalanobis. |
| Grubbs nuk zëvendëson Mahalanobis | Grubbs e sheh çdo veti veç e veç, prandaj nuk i gjen Graçanicën dhe Fushë Kosovën, që dalin nga kombinimi i vetive (shumë regjistrime për pak specie). |
| Z-score dhe Grubbs vetëm për grupe me ≥ 30 vlera | Me N vlera \|z\| nuk e kalon (N − 1)/√N. Me N ≤ 10 rregulla \|z\| > 3 nuk shënon kurrë asgjë: te lartësia sipas klasës kjo vlen për 13 nga 19 klasa. Seksioni 5 i përjashton grupet me më pak se 30 vlera, ku kufiri është 5.29. |

## Dokumentimi i detyrës

- **Input:** `processed/agg_municipality_v2.csv`: 5 vetitë e Mahalanobis-it (38 komuna), pas `log1p`; `elevation` sipas `class` nga `processed/biodiversity_features.csv` për kufirin.
- **Çka u bë:** Testi i Grubbs-it me dy anë, i përsëritur, me α = 0.05; Shapiro-Wilk për normalitetin; tabela e kufirit (N − 1)/√N dhe G_krit për N = 5, 10, 11, 38; prova te lartësia sipas klasës.
- **Rreshta para / pas:** 38 / 38 komuna. Asnjë vlerë nuk u fshi ose u ndryshua; nuk u shtua flamur.
- **Pse u bë:** Grubbs është testi statistikor klasik për një përjashtues në një mostër normale (Ligjërata VII). Kufiri (N − 1)/√N tregon kur Z-score nuk mund të shënojë asgjë.
- **Output:** tabela Vetia | Shapiro p | Hapi | Komuna | G | G_krit dhe tabela e kufirit te `reports/perjashtuesit_grubbs.md`; paragrafi te seksioni i raportit për detektimin; nënseksioni 10.7 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: testi i Grubbs-it`.
- **Decision + Rationale:** shih seksionin "Vendimi dhe arsyetimi".
