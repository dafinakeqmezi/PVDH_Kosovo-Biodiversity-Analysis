# K-Means: distanca nga centroidi

**Versioni:** 1.0
**Data:** 25.11.2026
**Statusi:** K-Means u ekzekutua me K = 2..10 mbi matricën e KNN. Me K = 5, flamuri `kmeans_outlier` shtohet te flamujt v2 më 27 nëntor. Asnjë vlerë nuk fshihet.

## Metoda

- E njëjta matricë si më 23 nëntor: `log1p(individualCount)`, gjerësia, gjatësia dhe viti, të standardizuara, 28,705 rreshta.
- `KMeans(n_clusters=K, random_state=42, n_init=10)` për K = 1..10; inertia dhe silhouette (mostër 5,000 rreshta).
- Për K = 5: distanca nga centroidi më i afërt, `kmeans.transform(X).min(axis=1)`, dhe pragu P95.

## Tabela

| K | Inertia | n anomali |
|---|---|---|
| 2 | 93,000 | 1,435 |
| 3 | 75,756 | 1,435 |
| 4 | 60,178 | 1,434 |
| 5 | 44,958 | 1,398 |

Lakorja e plotë:

| K | Inertia | Rënia nga K − 1 | Silhouette (mostër 5,000) | Pragu P95 | Të përbashkëta me KNN | Para 1990 të shënuara (nga 152) |
|---|---|---|---|---|---|---|
| 1 | 114,820 | — | — | 3.664 | 311 | 152 |
| 2 | 93,000 | 21,820 | 0.511 | 3.186 | 336 | 152 |
| 3 | 75,756 | 17,244 | 0.367 | 2.974 | 335 | 152 |
| 4 | 60,178 | 15,578 | 0.418 | 2.264 | 417 | 152 |
| 5 | 44,958 | 15,220 | 0.434 | 2.261 | 415 | 152 |
| 6 | 39,761 | 5,197 | 0.452 | 2.223 | 408 | 129 |
| 7 | 33,275 | 6,486 | 0.478 | 1.904 | 516 | 152 |
| 8 | 28,118 | 5,157 | 0.486 | 1.886 | 530 | 133 |
| 9 | 24,059 | 4,059 | 0.444 | 1.797 | 570 | 133 |
| 10 | 22,227 | 1,832 | 0.412 | 1.781 | 560 | 133 |

![Inertia dhe silhouette](figures/04_kmeans_inertia.png)

## Klasterët për K = 5

| Klasteri | Rreshta | individualCount (mediana) | Gjerësia (mediana) | Gjatësia (mediana) | Viti (mediana, min–maks) | Anomali | % e klasterit | Vetia që i largon nga centroidi |
|---|---|---|---|---|---|---|---|---|
| pjesa kryesore | 17,971 | 2 | 42.58 | 21.05 | 2021 (2000–2026) | 154 | 0.9% | viti 74%, vendndodhja 26% |
| numra të mëdhenj individësh | 6,019 | 15 | 42.58 | 21.05 | 2020 (2001–2026) | 320 | 5.3% | numri i individëve 65%, vendndodhja 28%, viti 7% |
| perëndimi (Pejë, Deçan) | 2,334 | 1 | 42.69 | 20.29 | 2023 (1996–2026) | 500 | 21.4% | vendndodhja 89%, numri i individëve 6%, viti 5% |
| jugu (Prizren, Dragash) | 2,222 | 2 | 42.21 | 20.75 | 2020 (1993–2026) | 265 | 11.9% | viti 43%, numri i individëve 35%, vendndodhja 22% |
| regjistrime historike | 159 | 1 | 42.59 | 20.82 | 1979 (1905–1991) | 159 | 100.0% | viti 86%, vendndodhja 14% |

## Krahasimi me KNN

| Grupi | Rreshta | Para 1990 | individualCount (mediana) | individualCount ≥ 100 | Distanca KNN (mediana) | Distanca nga centroidi (mediana) |
|---|---|---|---|---|---|---|
| Të dyja | 415 | 65 | 10 | 15% | 0.493 | 2.96 |
| Vetëm K-Means | 983 | 87 | 2 | 20% | 0.000 | 2.94 |
| Vetëm KNN | 1,021 | 0 | 4 | 2% | 0.333 | 1.65 |

## Vendimi dhe arsyetimi

| Vendimi | Arsyetimi |
|---|---|
| K = 5 | Mbi K = 2..5 inertia bie pothuajse njëtrajtësisht (21,820, 17,244, 15,578, 15,220), pa bërryl. Me lakoren deri në K = 10 bërryli duket: deri te K = 5 çdo hap e ul inertia me së paku 15,220, pas saj asnjë hap nuk e kalon 6,486. Ndër K = 2..5 silhouette është më i lartë te K = 2 (0.511), por K = 2 vetëm e ndan jugperëndimin nga pjesa tjetër; te K = 5 (0.434) klasterët kanë kuptim: pjesa kryesore, numrat e mëdhenj, jugu, perëndimi dhe regjistrimet historike. Për K = 7–8 silhouette rritet pak (deri 0.486), por inertia bie pak dhe shfaqen klasterë të vegjël (më i vogli te K = 8: 41 rreshta). |
| Pragu P95, 2.261 | Njësoj si te KNN, që të krahasohen. Pragu shënon rreth 5% dhe lexohet si renditje. Shënohen 1,398, jo 1,435, sepse 61 rreshta identikë janë saktësisht te pragu dhe nuk e kalojnë. |
| Anomalitë janë vlera të rralla, jo domosdo gabime | Distanca nga centroidi shënon skajet: të 152 regjistrimet para 1990 (për çdo K nga 2 deri në 5), numrat e mëdhenj dhe skajet gjeografike. Këto janë kryesisht vëzhgime reale; asgjë nuk fshihet. |
| `kmeans_outlier` shkon te flamujt v2 bashkë me `knn_outlier` | Vetëm 30% e anomalive janë të përbashkëta me KNN. KNN gjen rreshta të veçuar lokalisht; K-Means gjen rreshta larg qendrës së klasterit, edhe kur kanë fqinjë identikë (561 anomali të K-Means kanë distancë KNN 0). Më 28 nëntor të dyja vlerësohen me gabime të futura qëllimisht. |

## Dokumentimi i detyrës

- **Input:** matrica e standardizuar e 23 nëntorit (28,705 rreshta, 4 veti).
- **Çka u bë:** `KMeans` me K = 2..5 për tabelën dhe K = 1..10 për lakoren, inertia dhe silhouette, distanca nga centroidi për K = 5, pragu P95, krahasimi me KNN.
- **Rreshta para / pas:** 46,456 / 46,456. `kmeans_outlier` u shënua te 1,398 rreshta. Asnjë vlerë nuk u fshi ose u ndryshua.
- **Pse u bë:** Për një metodë të dytë multivariante me distancë, që shikon largësinë nga qendra e grupit dhe jo nga fqinjët.
- **Output:** tabela K | Inertia | n anomali te `reports/perjashtuesit_kmeans.md`; `reports/figures/04_kmeans_inertia.png`; flamuri `kmeans_outlier` në memorie; seksioni 11 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: K-Means distanca nga centroidi`.
- **Decision + Rationale:** shih seksionin "Vendimi dhe arsyetimi".
