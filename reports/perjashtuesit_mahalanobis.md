# Mahalanobis mbi komunat

**Versioni:** 1.0
**Data:** 25.11.2026
**Statusi:** Distanca Mahalanobis u llogarit për 38 komunat. 4 komuna dalin mbi pragun χ². Asnjë vlerë nuk fshihet.

## Metoda

- Input: `processed/agg_municipality_v2.csv` (38 komuna). % e kërcënuara = `specie_te_kercenuara` / `specie_unike` × 100.
- `log1p` për të 5 vetitë (të gjitha janë të anuara djathtas), pastaj `StandardScaler`.
- D² = (x − μ)ᵀ Σ⁻¹ (x − μ), me kovariancën e mostrës. p = P(χ²(5) > D²). Përjashtues kur D² > 12.83 (p < 0.025).

## Vetitë

| Vetia | Min | Mediana | Maks | Anshmëria para | Anshmëria pas log1p |
|---|---|---|---|---|---|
| Regjistrime | 1.00 | 343.00 | 14,563.00 | 4.25 | -0.64 |
| Specie unike | 1.00 | 189.00 | 1,243.00 | 1.76 | -1.22 |
| Specie / km² | 0.09 | 0.80 | 3.37 | 0.87 | 0.43 |
| Regjistrime / 1,000 banorë | 0.18 | 11.64 | 787.79 | 4.22 | 0.58 |
| % e kërcënuara | 0.00 | 0.84 | 7.69 | 3.10 | 0.75 |

Korrelacioni pas `log1p` dhe standardizimit:

| Vetia | Regjistrime | Specie unike | Specie / km² | Regjistrime / 1,000 banorë | % e kërcënuara |
|---|---|---|---|---|---|
| Regjistrime | 1.00 | 0.92 | 0.67 | 0.71 | 0.06 |
| Specie unike | 0.92 | 1.00 | 0.61 | 0.60 | 0.04 |
| Specie / km² | 0.67 | 0.61 | 1.00 | 0.83 | -0.01 |
| Regjistrime / 1,000 banorë | 0.71 | 0.60 | 0.83 | 1.00 | -0.06 |
| % e kërcënuara | 0.06 | 0.04 | -0.01 | -0.06 | 1.00 |

## Tabela

| Komuna | D² | p | Përjashtues? |
|---|---|---|---|
| Graçanicë | 19.44 | 0.0016 | **po** |
| Kllokot | 15.90 | 0.0071 | **po** |
| Mamushë | 14.22 | 0.0143 | **po** |
| Fushë Kosovë | 13.22 | 0.0214 | **po** |
| Zubin Potok | 12.28 | 0.0311 | jo |
| Viti | 6.61 | 0.2513 | jo |
| Leposaviq | 6.25 | 0.2826 | jo |
| Junik | 6.25 | 0.2830 | jo |
| Shtime | 6.23 | 0.2847 | jo |
| Prishtinë | 6.14 | 0.2926 | jo |
| Mitrovicë e Veriut | 6.09 | 0.2972 | jo |
| Ranillug | 6.02 | 0.3045 | jo |
| Partesh | 5.09 | 0.4051 | jo |
| Novobërdë | 5.02 | 0.4140 | jo |
| Zveçan | 4.96 | 0.4213 | jo |
| Prizren | 4.25 | 0.5147 | jo |
| Podujevë | 3.88 | 0.5668 | jo |
| Deçan | 3.72 | 0.5903 | jo |
| Hani i Elezit | 3.47 | 0.6280 | jo |
| Suharekë | 3.34 | 0.6476 | jo |
| Shtërpcë | 3.15 | 0.6763 | jo |
| Malishevë | 2.89 | 0.7165 | jo |
| Pejë | 2.89 | 0.7175 | jo |
| Istog | 2.85 | 0.7237 | jo |
| Ferizaj | 2.33 | 0.8019 | jo |
| Gjakovë | 2.30 | 0.8061 | jo |
| Kamenicë | 2.09 | 0.8367 | jo |
| Skenderaj | 1.81 | 0.8741 | jo |
| Kaçanik | 1.78 | 0.8785 | jo |
| Gjilan | 1.73 | 0.8857 | jo |
| Lipjan | 1.56 | 0.9059 | jo |
| Vushtrri | 1.44 | 0.9197 | jo |
| Dragash | 1.28 | 0.9373 | jo |
| Gllogoc | 1.17 | 0.9478 | jo |
| Klinë | 1.05 | 0.9581 | jo |
| Mitrovicë e Jugut | 0.96 | 0.9659 | jo |
| Rahovec | 0.75 | 0.9804 | jo |
| Obiliq | 0.61 | 0.9875 | jo |

![Distanca Mahalanobis](figures/04_mahalanobis.png)

## Pse dalin këto komuna

| Komuna | D² | Regjistrime | Specie | Specie / km² | Regj. / 1,000 banorë | % e kërcënuara | |z| maks | Vetia kryesore | Burimi dhe grupi |
|---|---|---|---|---|---|---|---|---|---|
| Graçanicë | 19.44 | 14,563 | 334 | 2.73 | 787.8 | 0.90 | 2.50 | Specie unike (D² pa të: 7.4) | CLO 97%, Zogj 99% |
| Kllokot | 15.90 | 13 | 13 | 0.56 | 4.3 | 7.69 | 3.14 | % e kërcënuara (D² pa të: 4.8) | CLO 77%, Zogj 92% |
| Mamushë | 14.22 | 1 | 1 | 0.09 | 0.2 | 0.00 | 3.52 | Specie unike (D² pa të: 11.2) | iNaturalist 100%, Insekte 100% |
| Fushë Kosovë | 13.22 | 3,562 | 180 | 2.14 | 55.7 | 2.22 | 1.34 | Specie unike (D² pa të: 3.3) | CLO 97%, Zogj 98% |
| Zubin Potok | 12.28 | 270 | 117 | 0.35 | 79.8 | 1.71 | 0.98 | Regjistrime / 1,000 banorë (D² pa të: 1.8) | HabiProt 27%, Zogj 52% |

Krahasimi i pragjeve dhe i metodave:

| Metoda | Kufiri D² | Komuna | Cilat |
|---|---|---|---|
| χ²(5), p = 0.975 (zgjedhja) | 12.83 | 4 | Graçanicë, Kllokot, Mamushë, Fushë Kosovë |
| Pragu i saktë Beta për n = 38 | 11.49 | 5 | Graçanicë, Kllokot, Mamushë, Fushë Kosovë, Zubin Potok |
| Leave-one-out (μ dhe Σ pa komunën), χ² | 12.83 | 5 | Graçanicë, Kllokot, Mamushë, Fushë Kosovë, Zubin Potok |
| MCD (robuste, 22 komuna në bazë), χ² | 12.83 | 16 | 16 nga 38, pra 42% |

## Vendimi dhe arsyetimi

| Vendimi | Arsyetimi |
|---|---|
| Pragu χ²(5) me p = 0.975, 12.83 | Siç e kërkon plani. Për n = 38 pragu i saktë Beta është më i ulët (11.49) dhe shton Zubin Potok; leave-one-out jep të njëjtat komuna. Zubin Potok shënohet si rast kufitar, jo përjashtues: e shtyn kryesisht vetia regjistrime / 1,000 banorë, ku popullsia është vlerësim i ASK (komunat veriore e bojkotuan regjistrimin e 2024). |
| Kovarianca klasike, jo MCD | MCD me 38 komuna e llogarit kovariancën nga vetëm 22 prej tyre dhe shënon 16 komuna (42%). Me kaq pak vëzhgime nuk është e qëndrueshme. |
| Graçanica dhe Fushë Kosova: anshmëri e mbledhjes, jo gabim | Kanë shumë regjistrime për numrin e specieve (14,563 regjistrime për 334 specie, 3,562 për 180), pothuajse të gjitha zogj nga CLO (eBird). Asnjë veti e vetme nuk është ekstreme te Fushë Kosova; kombinimi është. |
| Mamusha dhe Kllokoti: shumë pak regjistrime | Mamusha ka 1 regjistrim dhe Kllokoti 13. Me kaq pak regjistrime raportet nuk janë të qëndrueshme: te Kllokoti 1 specie e kërcënuar nga 13 jep 7.69%, më shumë se në çdo komunë tjetër. |
| Flamuri `mahalanobis_outlier` në nivel komune; asgjë nuk fshihet | Përjashtuesit e komunave përshkruajnë përpjekjen e mbledhjes, jo vëzhgime të gabuara. Analizat sipas komunës (PCA dhe klasterizimi i Jetës, 27–28 nëntor) duhet t'i dinë këto katër komuna. |

## Dokumentimi i detyrës

- **Input:** `processed/agg_municipality_v2.csv`: `regjistrime`, `specie_unike`, `specie_per_km2`, `regjistrime_per_1000_banore`, `specie_te_kercenuara` (38 komuna).
- **Çka u bë:** `log1p` dhe standardizimi, distanca Mahalanobis me kovariancën e mostrës, pragu χ²(5) me p = 0.975. Kontroll: pragu i saktë Beta, leave-one-out dhe MCD.
- **Rreshta para / pas:** 38 / 38 komuna. 4 komuna u shënuan me `mahalanobis_outlier`. Asnjë vlerë nuk u fshi ose u ndryshua.
- **Pse u bë:** Metodat univariate të 20–21 nëntorit e shohin çdo veti veç e veç. Mahalanobis gjen komunat me kombinim të pazakontë vetish.
- **Output:** tabela Komuna | D² | p | Përjashtues? te `reports/perjashtuesit_mahalanobis.md`; `reports/04_mahalanobis_komunat.csv`; `reports/figures/04_mahalanobis.png`; seksioni 10 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: Mahalanobis mbi komunat`.
- **Decision + Rationale:** shih seksionin "Vendimi dhe arsyetimi".
