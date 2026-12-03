# Flamujt v2

**Versioni:** 1.0
**Data:** 27.11.2026
**Statusi:** `processed/outlier_flags_v2.csv` është gati për Delizën (vendimet për përjashtuesit multivariantë, 28 nëntor). Asnjë vlerë nuk fshihet.

## Skedari

`processed/outlier_flags_v2.csv`: 46,456 rreshta, një për çdo regjistrim të `biodiversity_features.csv`, në të njëjtin rend, 28 kolona. `n_metoda` numëron 16 flamuj. 5,463 rreshta (11.76%) kanë së paku një flamur (v1: 3,148).

| Kolona | Lloji | Numërohet | Rreshta me 1 |
|---|---|---|---|
| `iqr_individualCount` | univariat (v1, 20–22 Nov) | po | 180 |
| `z_individualCount` | univariat (v1, 20–22 Nov) | po | 419 |
| `mz_individualCount` | univariat (v1, 20–22 Nov) | po | 2,111 |
| `ctx_individualCount` | univariat (v1, 20–22 Nov) | po | 49 |
| `iqr_elevation` | univariat (v1, 20–22 Nov) | po | 4 |
| `z_elevation` | univariat (v1, 20–22 Nov) | po | 25 |
| `mz_elevation` | univariat (v1, 20–22 Nov) | po | 948 |
| `ctx_elevation` | univariat (v1, 20–22 Nov) | po | 46 |
| `iqr_coordinateUncertaintyInMeters` | univariat (v1, 20–22 Nov) | po | 54 |
| `z_coordinateUncertaintyInMeters` | univariat (v1, 20–22 Nov) | po | 5 |
| `mz_coordinateUncertaintyInMeters` | univariat (v1, 20–22 Nov) | po | 60 |
| `spatial_outlier` | Hapësinor (24 Nov) | po | 42 |
| `knn_outlier` | KNN (23 Nov) | po | 1,436 |
| `kmeans_outlier` | K-Means (25 Nov) | po | 1,398 |
| `if_outlier` | Isolation Forest (26 Nov) | po | 1,336 |
| `lof_outlier` | LOF (26 Nov) | po | 498 |
| `knn_l1_outlier` | KNN me Manhattan (24 Nov), për krahasim | jo | 1,435 |
| `komuna_mahalanobis` | komuna me D² mbi prag (25 Nov) | jo | 18,139 |
| `ne_matricen` | rreshti u vlerësua nga metodat multivariante | jo | 28,705 |
| `n_univariat` | numri i flamujve univariatë (= n_metoda e v1) | jo | — |
| `n_multivariat` | numri i flamujve hapësinorë dhe multivariantë | jo | — |
| `n_metoda` | n_univariat + n_multivariat | jo | — |
| `spatial_distanca_km` | distanca mesatare deri te 5 fqinjët, km | jo | — |
| `knn_distanca` | distanca KNN (euklidiane) | jo | — |
| `kmeans_distanca` | distanca nga centroidi, K = 5 | jo | — |
| `if_score` | −score_samples, më i lartë = më i izoluar | jo | — |
| `lof_score` | LOF i kombinimit, n = 35 | jo | — |

## Si lexohet

- **Flamuri nuk është vendim.** Rregullën e konsensusit (sa metoda duhet të pajtohen) e vendos Deliza më 28 nëntor.
- **Flamujt multivariantë vlejnë vetëm kur `ne_matricen` = 1** (28,705 rreshta, me `individualCount`, koordinata dhe vit). Te të tjerët janë 0 sepse rreshti nuk u vlerësua.
- **`n_metoda` e mbipeshon `individualCount`:** te kjo kolonë ka deri në 4 flamuj univariatë të ndërthurur, dhe numri është edhe në matricën multivariante. Për rregullën e konsensusit është më mirë të shihen veç `n_univariat` dhe `n_multivariat`.
- **KNN dhe LOF janë lokale; K-Means dhe Isolation Forest globale** (26 nëntor). Pajtimi i një metode lokale me një globale është sinjal më i fortë se pajtimi i K-Means me Isolation Forest (Jaccard 0.49).
- **`spatial_outlier` mbulon edhe rreshtat pa numër ose vit**; shumica e tyre nuk kanë flamur tjetër.

## Flamujt e rinj

| Flamuri | Metoda | Rreshta | Me së paku një flamur univariat | Me së paku një flamur tjetër multivariant | Vetëm ky flamur |
|---|---|---|---|---|---|
| `spatial_outlier` | Hapësinor (24 Nov) | 42 | 1 | 10 | 32 |
| `knn_outlier` | KNN (23 Nov) | 1,436 | 309 | 708 | 662 |
| `kmeans_outlier` | K-Means (25 Nov) | 1,398 | 416 | 962 | 319 |
| `if_outlier` | Isolation Forest (26 Nov) | 1,336 | 358 | 1,061 | 251 |
| `lof_outlier` | LOF (26 Nov) | 498 | 173 | 293 | 160 |

`n_univariat` × `n_multivariat`:

| n_univariat \ n_multivariat | 0 | 1 | 2 | 3 | 4 | 5 | Gjithsej |
|---|---|---|---|---|---|---|---|
| 0 | 40,993 | 1,424 | 674 | 189 | 26 | 2 | 43,308 |
| 1 | 2,239 | 117 | 112 | 97 | 31 | 0 | 2,596 |
| 2 | 271 | 41 | 18 | 15 | 11 | 0 | 356 |
| 3 | 11 | 94 | 47 | 28 | 11 | 0 | 191 |
| 4 | 0 | 0 | 0 | 1 | 4 | 0 | 5 |
| Gjithsej | 43,514 | 1,676 | 851 | 330 | 83 | 2 | 46,456 |

Shpërndarja e `n_metoda`:

| n_metoda | Rreshta | % |
|---|---|---|
| 0 | 40,993 | 88.24 |
| 1 | 3,663 | 7.88 |
| 2 | 1,062 | 2.29 |
| 3 | 353 | 0.76 |
| 4 | 235 | 0.51 |
| 5 | 95 | 0.20 |
| 6 | 39 | 0.08 |
| 7 | 12 | 0.03 |
| 8 | 4 | 0.01 |

## 20 rastet me `n_metoda` më të lartë

| # | gbifID | Specia | individualCount | Viti | Komuna | Burimi | n_metoda | Univ. / multiv. | Flamujt |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4184599753 | *Chroicocephalus ridibundus* | 400 | 2022 | Prizren | CLO, human observation | 8 | 4 / 4 | numri: IQR/Z/Mz/Ktx; KNN, K-Means, IF, LOF |
| 2 | 2227182603 | *Coloeus monedula* | 4,000 | 2018 | Prishtinë | CLO, human observation | 8 | 4 / 4 | numri: IQR/Z/Mz/Ktx; KNN, K-Means, IF, LOF |
| 3 | 3277918634 | *Corvus frugilegus* | 700 | 2020 | Prishtinë | CLO, human observation | 8 | 4 / 4 | numri: IQR/Z/Mz/Ktx; KNN, K-Means, IF, LOF |
| 4 | 3280971591 | *Corvus frugilegus* | 518 | 2020 | Prishtinë | CLO, human observation | 8 | 4 / 4 | numri: IQR/Z/Mz/Ktx; KNN, K-Means, IF, LOF |
| 5 | 6423993734 | *Pyrrhocorax graculus* | 500 | 2026 | Dragash | —, human observation | 7 | 3 / 4 | numri: IQR/Z/Mz; KNN, K-Means, IF, LOF |
| 6 | 939732719 | *Larus canus* | 1,050 | 2013 | Prizren | CLO, human observation | 7 | 3 / 4 | numri: IQR/Z/Mz; KNN, K-Means, IF, LOF |
| 7 | 4291964442 | *Sturnus vulgaris* | 1,500 | 2022 | Prizren | CLO, human observation | 7 | 3 / 4 | numri: IQR/Z/Mz; KNN, K-Means, IF, LOF |
| 8 | 938805598 | *Coloeus monedula* | 300 | 2004 | Prishtinë | CLO, human observation | 7 | 3 / 4 | numri: IQR/Z/Mz; KNN, K-Means, IF, LOF |
| 9 | 6177303677 | *Culex pipiens* | 600 | 2025 | Ferizaj | —, human observation | 7 | 3 / 4 | numri: IQR/Z/Mz; KNN, K-Means, IF, LOF |
| 10 | 2119687196 | *Coloeus monedula* | 1,000 | 2018 | Obiliq | CLO, human observation | 7 | 3 / 4 | numri: IQR/Z/Mz; KNN, K-Means, IF, LOF |
| 11 | 5234685403 | *Sturnus vulgaris* | 5,000 | 2018 | Lipjan | —, human observation | 7 | 3 / 4 | numri: IQR/Z/Mz; KNN, K-Means, IF, LOF |
| 12 | 5324558167 | *Corvus cornix* | 200 | 2024 | Prishtinë | CLO, human observation | 7 | 3 / 4 | numri: Z/Mz/Ktx; KNN, K-Means, IF, LOF |
| 13 | 4307841878 | *Sturnus vulgaris* | 10,000 | 2022 | Graçanicë | CLO, human observation | 7 | 3 / 4 | numri: IQR/Z/Mz; KNN, K-Means, IF, LOF |
| 14 | 4230781884 | *Sturnus vulgaris* | 10,000 | 2022 | Graçanicë | CLO, human observation | 7 | 3 / 4 | numri: IQR/Z/Mz; KNN, K-Means, IF, LOF |
| 15 | 3214050700 | *Corvus frugilegus* | 327 | 2020 | Prishtinë | CLO, human observation | 7 | 3 / 4 | numri: IQR/Z/Mz; KNN, K-Means, IF, LOF |
| 16 | 3220302170 | *Corvus frugilegus* | 848 | 2020 | Prishtinë | CLO, human observation | 7 | 4 / 3 | numri: IQR/Z/Mz/Ktx; KNN, K-Means, IF |
| 17 | 5284457049 | *Erebia tyndarus* | 50 | 2014 | Dragash | HabiProt, human observation | 6 | 2 / 4 | numri: Mz; lartësia: Mz; KNN, K-Means, IF, LOF |
| 18 | 5284649286 | *Melanargia galathea* | 150 | 2020 | Leposaviq | HabiProt, human observation | 6 | 2 / 4 | numri: Z/Mz; KNN, K-Means, IF, LOF |
| 19 | 3257444363 | *Anas platyrhynchos* | 230 | 2020 | Zubin Potok | CLO, human observation | 6 | 2 / 4 | numri: Z/Mz; KNN, K-Means, IF, LOF |
| 20 | 4795423809 | *Vanellus vanellus* | 125 | 2001 | Graçanicë | CLO, human observation | 6 | 2 / 4 | numri: Z/Mz; KNN, K-Means, IF, LOF |

| # | gbifID | Specia | Përshkrimi | Kontrolli |
|---|---|---|---|---|
| 1 | 4184599753 | *Chroicocephalus ridibundus* | Tufë me 400 zogj (gusht), listë eBird | gbif.org/occurrence/4184599753 |
| 2 | 2227182603 | *Coloeus monedula* | Tufë me 4,000 zogj (dhjetor), listë eBird | gbif.org/occurrence/2227182603 |
| 3 | 3277918634 | *Corvus frugilegus* | Tufë me 700 zogj (nëntor), listë eBird | gbif.org/occurrence/3277918634 |
| 4 | 3280971591 | *Corvus frugilegus* | Tufë me 518 zogj (tetor), listë eBird | gbif.org/occurrence/3280971591 |
| 5 | 6423993734 | *Pyrrhocorax graculus* | Tufë me 500 zogj (shkurt), vëzhgim | gbif.org/occurrence/6423993734 |
| 6 | 939732719 | *Larus canus* | Tufë me 1,050 zogj (shkurt), listë eBird | gbif.org/occurrence/939732719 |
| 7 | 4291964442 | *Sturnus vulgaris* | Tufë me 1,500 zogj (tetor), listë eBird | gbif.org/occurrence/4291964442 |
| 8 | 938805598 | *Coloeus monedula* | Tufë me 300 zogj (korrik), listë eBird | gbif.org/occurrence/938805598 |
| 9 | 6177303677 | *Culex pipiens* | 600 mushkonja (qershor), ka gjasë numërim në kurth | gbif.org/occurrence/6177303677 |
| 10 | 2119687196 | *Coloeus monedula* | Tufë me 1,000 zogj (janar), listë eBird | gbif.org/occurrence/2119687196 |
| 11 | 5234685403 | *Sturnus vulgaris* | Tufë me 5,000 zogj (mars), vëzhgim | gbif.org/occurrence/5234685403 |
| 12 | 5324558167 | *Corvus cornix* | Tufë me 200 zogj (tetor), listë eBird | gbif.org/occurrence/5324558167 |
| 13 | 4307841878 | *Sturnus vulgaris* | Tufë me 10,000 zogj (korrik), listë eBird; komunë me D² mbi prag | gbif.org/occurrence/4307841878 |
| 14 | 4230781884 | *Sturnus vulgaris* | Tufë me 10,000 zogj (gusht), listë eBird; komunë me D² mbi prag | gbif.org/occurrence/4230781884 |
| 15 | 3214050700 | *Corvus frugilegus* | Tufë me 327 zogj (nëntor), listë eBird | gbif.org/occurrence/3214050700 |
| 16 | 3220302170 | *Corvus frugilegus* | Tufë me 848 zogj (janar), listë eBird | gbif.org/occurrence/3220302170 |
| 17 | 5284457049 | *Erebia tyndarus* | 50 insekte (gusht), numërim në terren; lartësia 2,075 m | gbif.org/occurrence/5284457049 |
| 18 | 5284649286 | *Melanargia galathea* | 150 insekte (korrik), numërim në terren | gbif.org/occurrence/5284649286 |
| 19 | 3257444363 | *Anas platyrhynchos* | Tufë me 230 zogj (janar), listë eBird | gbif.org/occurrence/3257444363 |
| 20 | 4795423809 | *Vanellus vanellus* | Tufë me 125 zogj (shtator), listë eBird; komunë me D² mbi prag | gbif.org/occurrence/4795423809 |

- **Të 20 kanë numër të madh individësh** (50–10,000); te 100% numri shënohet nga së paku një metodë univariate te `individualCount`. `n_metoda` i lartë do të thotë që shumë metoda pajtohen se numri është ekstrem, jo që gabimi është më i sigurt.
- **17 janë zogj, 15 nga listat eBird (CLO).** 9 janë korvidë (*Corvus*, *Coloeus*, *Pyrrhocorax*) dhe 4 *Sturnus vulgaris*, specie që mblidhen në tufa të mëdha; 8 nga 20 janë në nëntor–shkurt. Ka gjasë të jenë vlera reale.
- **Rastet që duan kontroll më të kujdesshëm:** 2 regjistrimet me saktësisht 10,000 *Sturnus vulgaris* në Graçanicë (numër i rrumbullakët, i përsëritur) dhe 3 insektet (mushkonjat dhe fluturat, ku numri varet nga metoda e numërimit).
- **Flamuri hapësinor nuk shfaqet te 20 rastet** (0); 32 nga 42 rreshtat `spatial_outlier` nuk kanë asnjë flamur tjetër. Ato duhen parë veç, sipas `spatial_distanca_km`.

## Dokumentimi i detyrës

- **Input:** `processed/outlier_flags_v1.csv` dhe flamujt e 24–26 nëntorit nga `notebooks/04_perjashtuesit.ipynb` (`spatial_outlier`, `knn_outlier`, `knn_l1_outlier`, `kmeans_outlier`, `if_outlier`, `lof_outlier`, Mahalanobis i komunave).
- **Çka u bë:** flamujt u bashkuan sipas `gbifID`; u shtuan `n_univariat`, `n_multivariat` dhe `n_metoda` (16 flamuj), kolonat e kontekstit dhe distancat. Numri i çdo flamuri u kontrollua kundrejt seksioneve 6–13. U renditën 20 rastet me `n_metoda` më të lartë.
- **Rreshta para / pas:** 46,456 / 46,456. 5,463 rreshta kanë së paku një flamur. Asnjë vlerë nuk u fshi ose u ndryshua.
- **Pse u bë:** Që Deliza t'i ketë të gjithë flamujt në një skedar për rregullën e konsensusit dhe vendimet e 28 nëntorit.
- **Output:** `processed/outlier_flags_v2.csv`, lista e 20 rasteve te `reports/perjashtuesit_flamujt_v2.md`, seksioni 14 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: flamujt v2`.
