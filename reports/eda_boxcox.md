# Box-Cox dhe Yeo-Johnson kundrejt log1p

**Autor:** Jeta Syla
**Data:** 06.12.2026

Krahasohen `individualCount`, `elevation` dhe `coordinateUncertaintyInMeters`. Skewness është i njëjtë me seksionin e statistikave numerike. Box-Cox dhe Yeo-Johnson marrin λ nga maximum likelihood. λ = 0 është logaritmi dhe λ = 1 e lë formën të pandryshuar. Asnjë λ i përshtatur nuk është 0 ose 1.

Çdo vlerë e njohur është mbi 0, prandaj Box-Cox dhe Yeo-Johnson përdorin të njëjtin numër rreshtash. Yeo-Johnson do të pranonte edhe 0 dhe vlera negative, por këtu të tilla nuk ka.

## Vendimi

Transformimi që mbetet është `log1p`. Kundrejt `log1p`, Box-Cox e afron |skewness| te 0 në të tria kolonat. Kundrejt Yeo-Johnson, Box-Cox është më afër te numërimi (0.273 kundrejt 0.377) dhe te lartësia (0.069 kundrejt 0.070). Te pasiguria Yeo-Johnson është pak më afër (-0.178 kundrejt -0.190). Të dyja janë afër sepse kampioni nuk ka zero. Asnjëri nuk e bën shpërndarjen normale: të 12 versionet refuzohen nga Shapiro, D'Agostino dhe KS, me të njëjtin rregull si seksioni 4. Pas Box-Cox, |skewness| bie nën 1, por p-vlerat mbeten nën 0.001 sepse n është i madh.

`log1p` lexohet si log(1 + x). Notebook-u 04 e përdor për `individualCount` dhe `coordinateUncertaintyInMeters`. Lartësia në atë notebook mbetet në metra, sepse kufijtë janë fizikë. λ e Box-Cox nuk ka njësi të tillë.

Te numërimi, λ = -0.480 është afër logaritmit: skewness bie nga 26.630 te 2.071, dhe Box-Cox e çon te 0.273. Te pasiguria, λ = 0.288 qëndron mes logaritmit dhe formës së pandryshuar. `log1p` e kalon anën dhe skewness bëhet -1.001, kurse Box-Cox e lë te -0.190.

## Skewness

| Kolona | n | Origjinale | log1p | Box-Cox (λ) | Yeo-Johnson (λ) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `individualCount` | 28,869 | 26.630 | 2.071 | 0.273 (-0.480) | 0.377 (-0.749) |
| `elevation` | 6,168 | 1.389 | 0.745 | 0.069 (-0.760) | 0.070 (-0.763) |
| `coordinateUncertaintyInMeters` | 14,643 | 101.732 | -1.001 | -0.190 (0.288) | -0.178 (0.288) |

## Normaliteti

Shapiro është mbi 5,000 rreshta me `random_state = 42`. D'Agostino dhe KS janë mbi të gjitha vlerat e versionit. KS krahason me normalen që ka mesataren dhe devijimin e vetë versionit.

| Kolona | Versioni | Skewness | Shapiro | D'Agostino | KS | Refuzohet |
| --- | --- | ---: | --- | --- | --- | --- |
| `individualCount` | origjinale | 26.630 | < 0.001 | < 0.001 | < 0.001 | po |
| `individualCount` | log1p | 2.071 | < 0.001 | < 0.001 | < 0.001 | po |
| `individualCount` | boxcox | 0.273 | < 0.001 | < 0.001 | < 0.001 | po |
| `individualCount` | yeojohnson | 0.377 | < 0.001 | < 0.001 | < 0.001 | po |
| `elevation` | origjinale | 1.389 | < 0.001 | < 0.001 | < 0.001 | po |
| `elevation` | log1p | 0.745 | < 0.001 | < 0.001 | < 0.001 | po |
| `elevation` | boxcox | 0.069 | < 0.001 | < 0.001 | < 0.001 | po |
| `elevation` | yeojohnson | 0.070 | < 0.001 | < 0.001 | < 0.001 | po |
| `coordinateUncertaintyInMeters` | origjinale | 101.732 | < 0.001 | < 0.001 | < 0.001 | po |
| `coordinateUncertaintyInMeters` | log1p | -1.001 | < 0.001 | < 0.001 | < 0.001 | po |
| `coordinateUncertaintyInMeters` | boxcox | -0.190 | < 0.001 | < 0.001 | < 0.001 | po |
| `coordinateUncertaintyInMeters` | yeojohnson | -0.178 | < 0.001 | < 0.001 | < 0.001 | po |

Figura është `reports/figures/06_boxcox_qq.png`. Tabelat janë `reports/eda_boxcox.csv` dhe `reports/eda_boxcox_normaliteti.csv`. Asnjë rresht i të dhënave nuk u ndryshua.
