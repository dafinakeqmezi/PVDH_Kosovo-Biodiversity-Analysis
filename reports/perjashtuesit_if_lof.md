# Isolation Forest dhe LOF

**Versioni:** 1.0
**Data:** 26.11.2026
**Statusi:** Isolation Forest dhe LOF u ekzekutuan mbi matricën e KNN dhe u krahasuan me flamujt univariatë, KNN dhe K-Means. Flamujt `if_outlier` dhe `lof_outlier` shtohen te flamujt v2 më 27 nëntor. Asnjë vlerë nuk fshihet.

## Metoda

- Matrica e 23 nëntorit: `log1p(individualCount)`, gjerësia, gjatësia dhe viti, të standardizuara, 28,705 rreshta.
- `IsolationForest(n_estimators=200, contamination=0.05, random_state=42)` mbi rreshtat.
- `LocalOutlierFactor(n_neighbors=35)` mbi 6,105 kombinimet unike, LOF > 1.5; rreshtat në kombinime me ≥ 6 kopje nuk shënohen.

## Isolation Forest

| contamination | Pragu (−score_samples) | n anomali | % |
|---|---|---|---|
| 'auto' | 0.500 | 5,144 | 17.9% |
| 0.05 (zgjedhja) | 0.568 | 1,336 | 4.7% |

## LOF

| Hapi | Kombinime | Rreshta |
|---|---|---|
| Kombinime me LOF > 1.5 | 408 | 955 |
| prej tyre me ≥ 6 rreshta identikë (distanca KNN 0) | 22 | 457 |
| `lof_outlier` | 386 | 498 |

## Krahasimi

| Metoda | n anomali | % | Me flamur univariat te individualCount (nga 2,129) | Me ndonjë flamur v1 | Para 1990 (nga 152) | individualCount ≥ 100 | Distanca KNN 0 |
|---|---|---|---|---|---|---|---|
| Isolation Forest | 1,336 | 4.7% | 333 | 358 | 152 | 10% | 333 |
| LOF (n = 35) | 498 | 1.7% | 157 | 173 | 28 | 16% | 0 |
| KNN | 1,436 | 5.0% | 274 | 309 | 65 | 6% | 0 |
| K-Means | 1,398 | 4.9% | 396 | 416 | 152 | 18% | 561 |

Jaccard mes flamujve (rreshtat e matricës):

| Jaccard | Isolation Forest | LOF (n = 35) | KNN | K-Means | Univariat (individualCount) |
|---|---|---|---|---|---|
| Isolation Forest | 1.00 | 0.09 | 0.22 | 0.49 | 0.11 |
| LOF (n = 35) | 0.09 | 1.00 | 0.15 | 0.07 | 0.06 |
| KNN | 0.22 | 0.15 | 1.00 | 0.17 | 0.08 |
| K-Means | 0.49 | 0.07 | 0.17 | 1.00 | 0.13 |
| Univariat (individualCount) | 0.11 | 0.06 | 0.08 | 0.13 | 1.00 |

| Sa metoda multivariante e shënojnë | Rreshta |
|---|---|
| 0 | 25,795 |
| 1 | 1,650 |
| 2 | 846 |
| 3 | 330 |
| 4 | 84 |

![Isolation Forest dhe LOF](figures/04_if_lof.png)

## Vendimi dhe arsyetimi

| Vendimi | Arsyetimi |
|---|---|
| Isolation Forest: `contamination=0.05`, `n_estimators=200`, `random_state=42` | Me 'auto' shënohen 5,144 rreshta (17.9%), shumë për 4 veti. 0.05 e barazon me pragun P95 të KNN-së dhe K-Means, që metodat të krahasohen me të njëjtin numër. Edhe këtu numri lexohet si renditje, jo si numër gabimesh. |
| LOF: `n_neighbors=35`, pragu LOF > 1.5, pa rreshtat me ≥ 6 kopje | n = 35 nga seksioni 12. LOF llogaritet mbi kombinimet unike; 457 rreshta janë në kombinime të shënuara që kanë ≥ 6 rreshta identikë dhe hiqen nga flamuri, si te KNN: një kombinim me shumë regjistrime nuk është i rrallë. |
| Isolation Forest sillet si metodë globale, LOF si lokale | Jaccard Isolation Forest–K-Means 0.49, Isolation Forest–KNN 0.22; LOF–KNN 0.15, LOF–K-Means 0.07. Isolation Forest shënon 152 nga 152 regjistrimet para 1990, LOF 28. Si K-Means, Isolation Forest shënon edhe 333 rreshta me ≥ 5 kopje, sepse vlerat e tyre janë ekstreme në të gjithë matricën; LOF dhe KNN nuk i shënojnë. |
| Metodat multivariante nuk e zëvendësojnë IQR-në univariate | Nga 2,129 rreshtat e matricës me flamur univariat te `individualCount`, Isolation Forest shënon 333 dhe LOF 157. Multivariantet gjejnë kryesisht kombinime të rralla (vend, vit), jo numra ekstremë; të dy llojet shkojnë te flamujt v2. |
| `if_outlier` dhe `lof_outlier` shkojnë te flamujt v2; asgjë nuk fshihet | Vetëm 84 rreshta i shënojnë të katër metodat multivariante. Më 27 nëntor `n_metoda` i rendit rastet sipas pajtimit, dhe më 28 nëntor metodat vlerësohen me gabime të futura qëllimisht. |

## Dokumentimi i detyrës

- **Input:** matrica e standardizuar e 23 nëntorit (28,705 rreshta); `n_neighbors = 35` nga seksioni 12; flamujt v1, `knn_outlier` dhe `kmeans_outlier` për krahasim.
- **Çka u bë:** Isolation Forest me contamination 'auto' dhe 0.05; LOF me n = 35; krahasimi me metodat univariate dhe multivariante (numri, të përbashkëtat, Jaccard, regjistrimet para 1990).
- **Rreshta para / pas:** 46,456 / 46,456. `if_outlier` = 1 te 1,336 rreshta, `lof_outlier` = 1 te 498. Asnjë vlerë nuk u fshi ose u ndryshua.
- **Pse u bë:** Dy metoda multivariante pa distancë nga një qendër: njëra izolon pikat me ndarje të rastësishme, tjetra krahason dendësinë lokale.
- **Output:** tabela e krahasimit te `reports/perjashtuesit_if_lof.md`; `reports/figures/04_if_lof.png`; kolonat `if_outlier`, `if_score`, `lof_outlier`, `lof_score` në memorie; seksioni 13 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: Isolation Forest dhe LOF`.
- **Decision + Rationale:** shih seksionin "Vendimi dhe arsyetimi".
