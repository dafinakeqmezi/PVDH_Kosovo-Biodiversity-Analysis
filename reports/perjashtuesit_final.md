# Detektimi mbi të dhënat finale

**Versioni:** 1.1
**Data:** 30.11.2026
**Përditësimi (4.12.2026):** u shtua vendimi i Delizës për rastet pa etiketë. Numrat nuk ndryshuan.
**Statusi:** Metodat e seksioneve 3–15 u ri-ekzekutuan mbi `processed/biodiversity_final.csv`. Asnjë skedar i Delizës nuk u ndryshua.

## Çka ndryshoi në skedarin final

| Kolona | Rreshta të ndryshuar | Para | Pas | Të gjithë te gabimet e konfirmuara |
|---|---|---|---|---|
| `elevation` | 5 | 2,750, 2,800, 3,050 | mungon | po |
| `elevation_is_missing` | 5 | 0 | 1 | po |

| Kolona e re | Rreshta me 1 | Kuptimi |
|---|---|---|
| `coord_reliable` | 17,582 | 1 = koordinata e besueshme (20 nëntor) |
| `id_uncertain` | 2,829 | 1 = identifikim taksonomik i pasigurt (21 nëntor) |
| `date_uncertain` | 595 | 1 = datë e pasigurt (22 nëntor) |
| `elevation_invalid` | 5 | 1 = lartësia u maskua si gabim i konfirmuar (23 nëntor) |
| `coordinate_uncertainty_invalid` | 0 | 1 = pasiguria u maskua si gabim i konfirmuar (23 nëntor) |
| `individual_count_invalid` | 0 | 1 = numri u maskua si gabim i konfirmuar (23 nëntor) |
| `event_interval_invalid` | 0 | 1 = intervali i datave u maskua si gabim i konfirmuar (23 nëntor) |
| `is_outlier` | 3,143 | 1 = së paku një flamur univariat v1 mbi një vlerë që u ruajt (25 nëntor) |
| `multivariate_consensus` | 414 | 1 = ≥ 3 nga 4 metodat multivariante pajtohen (28 nëntor) |
| `multivariate_context_false_positive` | 889 | 1 = një metodë multivariante, pa flamur hapësinor, normal brenda `species` dhe `basisOfRecord` (28 nëntor) |

## Tabela e përjashtuesve para/pas mënjanimit

**Para:** `biodiversity_features.csv`; **Pas:** `biodiversity_final.csv`. Pragjet u llogaritën përsëri mbi secilin skedar. Mbi skedarin e parë funksionet i riprodhojnë saktësisht flamujt e `outlier_flags_v2.csv`.

| Flamuri | Metoda | Para | Pas | Ndryshimi | U hoqën | U shtuan |
|---|---|---|---|---|---|---|
| `iqr_individualCount` | IQR, log1p, k = 3 | 180 | 180 | 0 | 0 | 0 |
| `z_individualCount` | Z-score, log1p, |Z| > 3 | 419 | 419 | 0 | 0 | 0 |
| `mz_individualCount` | Z-score i modifikuar, log1p, |Mz| > 3.5 | 2,111 | 2,111 | 0 | 0 | 0 |
| `ctx_individualCount` | IQR brenda `species`, k = 3 | 49 | 49 | 0 | 0 | 0 |
| `iqr_elevation` | IQR, lineare, k = 3 | 4 | 0 | -4 | 4 | 0 |
| `z_elevation` | Z-score, lineare, |Z| > 3 | 25 | 20 | -5 | 5 | 0 |
| `mz_elevation` | Z-score i modifikuar, lineare, |Mz| > 3.5 | 948 | 943 | -5 | 5 | 0 |
| `ctx_elevation` | IQR brenda `class`, k = 3 | 46 | 46 | 0 | 0 | 0 |
| `iqr_coordinateUncertaintyInMeters` | IQR, lineare, k = 3 | 54 | 54 | 0 | 0 | 0 |
| `z_coordinateUncertaintyInMeters` | Z-score, lineare, |Z| > 3 | 5 | 5 | 0 | 0 | 0 |
| `mz_coordinateUncertaintyInMeters` | Z-score i modifikuar, lineare, |Mz| > 3.5 | 60 | 60 | 0 | 0 | 0 |
| `spatial_outlier` | Hapësinor (24 Nov) | 42 | 42 | 0 | 0 | 0 |
| `knn_outlier` | KNN (23 Nov) | 1,436 | 1,436 | 0 | 0 | 0 |
| `kmeans_outlier` | K-Means (25 Nov) | 1,398 | 1,398 | 0 | 0 | 0 |
| `if_outlier` | Isolation Forest (26 Nov) | 1,336 | 1,336 | 0 | 0 | 0 |
| `lof_outlier` | LOF (26 Nov) | 498 | 498 | 0 | 0 | 0 |
| **Së paku një flamur** | 16 flamujt | 5,463 | 5,458 | -5 | 5 | 0 |

| Metoda | Inputi nga skedari final | Para | Pas |
|---|---|---|---|
| Mahalanobis mbi komunat (seksioni 10) | `regjistrime`, `specie_unike`, `specie_te_kercenuara`, `regjistrime_te_kercenuara` për 38 komunat: identike | 4 komuna | 4 komuna |
| Filtri Hampel, vitet dhe muajt (seksioni 15) | regjistrimet sipas vitit dhe muajit: identike | 3 vite, 8 muaj | 3 vite, 8 muaj |

## A ka çdo përjashtues i mbetur etiketën e Delizës?

| Kategoria | Rreshta | Etiketa e pritur | Me etiketën e pritur | Me etiketë tjetër | Pa asnjë etiketë |
|---|---|---|---|---|---|
| 1. Së paku një flamur univariat | 3,143 | `is_outlier` | 3,143 | 0 | 0 |
| 2. ≥ 3 metoda multivariante | 414 | `multivariate_consensus` | 414 | 0 | 0 |
| 3. 2 metoda multivariante | 846 | — (rregulla nuk e mbulon) | — | 177 | 669 |
| 4. 1 metodë multivariante, pa flamur hapësinor | 1,644 | `multivariate_context_false_positive` | 889 | 37 | 718 |
| 5. 1 metodë multivariante, me flamur hapësinor | 6 | — (rregulla nuk e mbulon) | — | 0 | 6 |
| 6. Vetëm flamur hapësinor | 32 | — (rregulla nuk e mbulon) | — | 0 | 32 |
| **Të gjitha rreshtat me flamur** | 5,458 | njëra nga të trija | 4,033 | — | **1,425** |

| Arsyeja (kategoria 4, pa etiketë; një rresht mund të ketë dy arsye) | Rreshta |
|---|---|
| specia nuk ka kufij konteksti për numrin (< 30 vlera ose Q1 = Q3) | 644 |
| numri jashtë kufijve të species | 0 |
| viti jashtë kufijve të basisOfRecord | 104 |
| vetëm specia pa kufij konteksti, viti brenda kufijve | 614 |

| Shqyrtimi | Vendimi i Delizës | Rreshta | Në skedarin final |
|---|---|---|---|
| v1 (24 nëntor) | `ekstrem_i_besueshem` | 9 | me etiketë te 9 nga 9 (`is_outlier` 9) |
| v1 (24 nëntor) | `gabim_i_konfirmuar` | 5 | vlera mungon te 5 nga 5; flamuj pas: 0 |
| v1 (24 nëntor) | `pasiguri_e_raportuar` | 6 | me etiketë te 6 nga 6 (`is_outlier` 6) |
| v2 (28 nëntor) | `mbahet_i_verifikuar_ne_v1` | 4 | me etiketë te 4 nga 4 (`is_outlier` 4) |
| v2 (28 nëntor) | `mbahet_ekstrem_i_besueshem` | 11 | me etiketë te 11 nga 11 (`is_outlier` 11) |
| v2 (28 nëntor) | `mbahet_per_verifikim` | 5 | me etiketë te 5 nga 5 (`is_outlier` 5) |

## Përfundimi

- **Skedari final ka të njëjtat 46,456 rreshta; asnjë rresht nuk u largua.** Ndryshojnë vetëm 5 vlera te `elevation` (2,750–3,050 m, mbi Gjeravicën 2,656 m), që Deliza i bëri NaN si gabime të konfirmuara, dhe kolona `elevation_is_missing`.
- **Metodat japin të njëjtët flamuj, përveç 3 flamujve të lartësisë** (`iqr_elevation`, `z_elevation`, `mz_elevation`): humbin flamurin 5 rreshta, të gjithë te vlerat e maskuara; nuk shtohet asnjë flamur i ri. Rreshtat me së paku një flamur bëhen 5,458 (ishin 5,463).
- **Metodat hapësinore dhe multivariante nuk ndryshojnë**, sepse koordinatat, numri dhe viti janë të njëjtë dhe lartësia nuk është në matricë (pragu hapësinor 3.14 km). Edhe Mahalanobis (4 komuna) dhe filtri Hampel (3 vite, 8 muaj) japin të njëjtin rezultat, sepse agregatet janë identike.
- **Etiketat e Delizës përputhen me rillogaritjen:** `is_outlier` = flamujt univariatë mbi skedarin final (3,143 rreshta), `multivariate_consensus` = ≥ 3 metoda (414), `multivariate_context_false_positive` = kontrolli i kontekstit (889). Asnjë rresht me gabim të konfirmuar nuk ka më flamur.
- **1,425 nga 5,458 rreshtat me flamur (26.1%) nuk kanë asnjë etiketë:** 669 me 2 metoda multivariante (më shpesh K-Means + Isolation Forest, 406: dy metoda globale, pra sinjal më i dobët se pajtimi i një metode lokale me një globale, seksioni 14), 718 me një metodë që nuk e kalon kontrollin e kontekstit (te 614 prej tyre arsyeja e vetme është që specia ka më pak se 30 vlera ose Q1 = Q3, pra nuk ka kufij konteksti), 6 me një metodë dhe flamur hapësinor, 32 vetëm hapësinorë. Skedari final nuk ka etiketë për ta.
- **Rastet e kontrolluara manualisht:** gabimet e konfirmuara janë NaN dhe pa flamur; të gjitha rastet e tjera të shqyrtimeve v1 dhe v2 kanë etiketë. 5 raste të v2 mbahen për verifikim në burim.

**Konfirmimi.** Asnjë përjashtues i mbetur nuk është gabim i konfirmuar. 4,033 rreshta (73.9%) kanë njërën nga tri etiketat e Delizës si vlerë që mbahet. Për 1,425 rreshtat e tjerë, që rregullat e 28 nëntorit nuk i mbulojnë, Deliza e dokumentoi vendimin pas këtij kontrolli te `05_menjanimi.ipynb` ("Vendimi pas riekzekutimit të detektimit në dataset-in final"): mbahen si vlera të raportuara, me status verifikimi të hapur, dhe korrigjohen vetëm kur ka provë konkrete të gabimit. `biodiversity_final.csv` nuk ndryshoi pas checkpoint-it të 29 nëntorit. Kështu çdo përjashtues i mbetur ka një status të dokumentuar: etiketë në skedarin final ose këtë vendim. Lista e 1,425 rasteve, me arsyen për secilin, është te `reports/04_final_pa_etikete.csv`.

## Dokumentimi i detyrës

- **Input:** `processed/biodiversity_final.csv` (46,456 rreshta, 138 kolona); për krahasim `processed/biodiversity_features.csv` dhe `processed/outlier_flags_v2.csv`; `reports/05_shqyrtimi_v1.csv`, `reports/05_shqyrtimi_v2.csv`, `reports/04_kontekstual_grupet.csv`.
- **Çka u bë:** 16 flamujt (IQR, Z, Mz, kontekstual, hapësinor, KNN, K-Means, Isolation Forest, LOF) u rillogaritën mbi të dy skedarët me të njëjtat parametra; agregatet e Mahalanobis-it dhe të filtrit Hampel u krahasuan; çdo rresht me flamur u krahasua me etiketat e Delizës. Lista e rasteve pa etiketë iu dërgua Delizës, që e dokumentoi vendimin për to te `notebooks/05_menjanimi.ipynb`.
- **Rreshta para / pas:** 46,456 / 46,456. Rreshta me së paku një flamur: 5,463 / 5,458. Asnjë vlerë nuk u fshi ose u ndryshua në këtë notebook.
- **Pse u bë:** Për të konfirmuar që pas mënjanimit nuk mbetet asnjë gabim i konfirmuar dhe që përjashtuesit që mbeten janë të shënuar si vlera reale.
- **Output:** tabela e përjashtuesve para/pas te `reports/perjashtuesit_final.md` dhe `reports/04_para_pas.csv`; lista e rreshtave pa etiketë te `reports/04_final_pa_etikete.csv`; seksioni 18 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: detektimi mbi të dhënat finale`.
