# LOF me vlera të ndryshme të n_neighbors

**Versioni:** 1.0
**Data:** 26.11.2026
**Statusi:** LOF u krahasua për n_neighbors = 5, 10, 20, 35, 50. Vlera e zgjedhur, 35, përdoret te Isolation Forest dhe LOF. Asnjë vlerë nuk fshihet.

## Metoda

- E njëjta matricë si më 23 nëntor: `log1p(individualCount)`, gjerësia, gjatësia dhe viti, të standardizuara, 28,705 rreshta.
- `LocalOutlierFactor(n_neighbors=n)` mbi 6,105 kombinimet unike; LOF = −`negative_outlier_factor_`; anomali kur LOF > 1.5 (`contamination='auto'`).
- Mbi rreshtat, me n = 20, LOF arrin 9,714,726,489 dhe scikit-learn paralajmëron: „Duplicate values are leading to incorrect results. Increase the number of neighbors for more accurate results.”

## Tabela

| n_neighbors | n anomali | % | Të përbashkëta me n = 20 |
|---|---|---|---|
| 5 | 730 | 12.0% | 177 |
| 10 | 516 | 8.5% | 278 |
| 20 | 478 | 7.8% | 478 |
| 35 | 408 | 6.7% | 280 |
| 50 | 423 | 6.9% | 232 |

Shpërndarja e `negative_outlier_factor_` (si LOF = −vlera):

| n_neighbors | LOF maks | P50 | P95 | P99 | Pika me k-distancë < 0.01 | k-distanca min | Jaccard me n-në pasardhëse | Rreshta (kombinimet e shënuara) |
|---|---|---|---|---|---|---|---|---|
| 5 | 1,640.0 | 1.04 | 2.14 | 6.69 | 188 | 3.4e-05 | 0.35 | 5,191 |
| 10 | 1,077.3 | 1.04 | 1.75 | 4.82 | 87 | 1.5e-04 | 0.39 | 1,532 |
| 20 | 516.0 | 1.04 | 1.67 | 3.66 | 69 | 5.6e-04 | 0.46 | 1,581 |
| 35 | 7.2 | 1.05 | 1.60 | 2.21 | 0 | 0.0410 | 0.62 | 955 |
| 50 | 7.9 | 1.05 | 1.60 | 2.36 | 0 | 0.0593 | — | 856 |

Pika me LOF 516 (n = 20) i ka 20 fqinjët në distancë 0.39, kurse fqinjët e saj i kanë 20 fqinjët e tyre brenda 0.0011: janë një grup kombinimesh pothuajse identike. LOF ≈ 0.39 / 0.0007, prandaj del në qindra.

![LOF sipas n_neighbors](figures/04_lof_n_neighbors.png)

## Vendimi dhe arsyetimi

| Vendimi | Arsyetimi |
|---|---|
| `n_neighbors = 35` | Është vlera më e vogël ku asnjë pikë nuk ka k-distancë < 0.01 (min 0.041). Për n ≤ 20 grupet e kombinimeve pothuajse identike e bëjnë LOF-in e fqinjëve të tyre qindra herë më të madh (maks 516 me n = 20, 7.2 me n = 35). Nga n = 35 rezultati stabilizohet: Jaccard 35–50 është 0.62, 20–35 vetëm 0.46. Zgjidhet vlera më e vogël e qëndrueshme, sepse LOF me n më të madh bëhet më pak lokal. |
| LOF llogaritet mbi kombinimet unike, jo mbi rreshtat | Mbi rreshtat LOF arrin 9,714,726,489 dhe scikit-learn paralajmëron për vlerat e përsëritura. Kjo është devijim i qëllimshëm nga KNN-ja e 23 nëntorit, që llogaritet mbi rreshtat. |
| Pragu `contamination='auto'` (LOF > 1.5) | Pragu ka kuptim: pika është 1.5 herë më e rrallë se fqinjët. Numri i anomalive ndryshon me n, prandaj krahasimi tregon ndikimin e n-së. Vlera e zgjedhur përdoret te Isolation Forest dhe LOF (seksioni 13). |

## Dokumentimi i detyrës

- **Input:** matrica e standardizuar e 23 nëntorit (28,705 rreshta, 6,105 kombinime unike).
- **Çka u bë:** LOF me n_neighbors = 5, 10, 20, 35, 50, pragu LOF > 1.5; numri dhe % i anomalive, të përbashkëtat me n = 20, shpërndarja e rezultatit dhe k-distanca.
- **Rreshta para / pas:** 46,456 / 46,456. Me n = 35 shënohen 408 kombinime (955 rreshta). Asnjë vlerë nuk u fshi ose u ndryshua.
- **Pse u bë:** Rezultati i LOF varet shumë nga n_neighbors; vlera duhet zgjedhur para se të përdoret te krahasimi me Isolation Forest.
- **Output:** tabela n_neighbors | n anomali | % | Të përbashkëta me n = 20 dhe vlera e zgjedhur te `reports/perjashtuesit_lof.md`; `reports/figures/04_lof_n_neighbors.png`; seksioni 12 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: LOF me vlera të ndryshme të n_neighbors`.
- **Decision + Rationale:** shih seksionin "Vendimi dhe arsyetimi".
