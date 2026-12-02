# Flamujt univariatë v1

**Versioni:** 1.0
**Data:** 23.11.2026
**Statusi:** `processed/outlier_flags_v1.csv` është gati për Delizën. Asnjë vlerë nuk fshihet.

## Skedari

`processed/outlier_flags_v1.csv`: 46,456 rreshta, një për çdo regjistrim të `biodiversity_features.csv`, në të njëjtin rend. Kolonat: `gbifID`, 11 flamuj 0/1 dhe `n_metoda`, numri i flamujve të rreshtit. 3,148 rreshta (6.78%) kanë së paku një flamur.

| Kolona e flamurit | Metoda | Kufijtë | Rreshta |
|---|---|---|---|
| `iqr_individualCount` | IQR, log1p, k = 3 | [-1.0, 299.1] | 180 |
| `z_individualCount` | Z-score, log1p, |Z| > 3 | [-0.8, 100.9] | 419 |
| `mz_individualCount` | Z-score i modifikuar, log1p, |Mz| > 3.5 | [-0.6, 23.6] | 2,111 |
| `ctx_individualCount` | IQR brenda `species`, log1p, k = 3 | sipas grupit, te `reports/04_kontekstual_grupet.csv` | 49 |
| `iqr_elevation` | IQR, lineare, k = 3 | [-1,201.9, 2,764.6] | 4 |
| `z_elevation` | Z-score, lineare, |Z| > 3 | [-785.1, 2,633.6] | 25 |
| `mz_elevation` | Z-score i modifikuar, lineare, |Mz| > 3.5 | [-290.3, 1,620.6] | 948 |
| `ctx_elevation` | IQR brenda `class`, lineare, k = 3 | sipas grupit, te `reports/04_kontekstual_grupet.csv` | 46 |
| `iqr_coordinateUncertaintyInMeters` | IQR, lineare, k = 3 | [-20,213.0, 27,534.0] | 54 |
| `z_coordinateUncertaintyInMeters` | Z-score, lineare, |Z| > 3 | [-107,009.5, 116,820.1] | 5 |
| `mz_coordinateUncertaintyInMeters` | Z-score i modifikuar, lineare, |Mz| > 3.5 | [-7,579.8, 21,721.8] | 60 |

## Si lexohet

- **Flamuri nuk është vendim.** Tregon që vlera del jashtë kufijve të një metode. Vendimin gabim apo vlerë reale e merr Deliza më 24 nëntor.
- **Te secila kolonë, IQR, Z dhe Mz janë të ndërthurura:** bashkësia e metodës më të kujdesshme është brenda asaj më të gjerë. Prandaj numri i këtyre flamujve te një kolonë tregon sa ekstreme është vlera.
- **`z_<kolona>` është vetëm për krahasim.** Kufiri i Z-score varet nga vetë vlerat ekstreme (21 nëntor); nuk është arsye më vete për të dyshuar një vlerë.
- **`ctx_<kolona>` tregon vlerë të pazakontë për grupin e vet** (specia për numrin e individëve, klasa për lartësinë). Mund të jetë normale globalisht.
- **Vlerat që mungojnë marrin 0.** Rregullat fizike (19 nëntor) janë te Deliza dhe nuk përfshihen këtu.

## Mbivendosja e metodave

| Kolona | IQR | Z | Mz | Kontekstuale | Së paku një metodë | Të gjitha metodat |
|---|---|---|---|---|---|---|
| `individualCount` | 180 | 419 | 2,111 | 49 | 2,135 | 5 |
| `elevation` | 4 | 25 | 948 | 46 | 954 | 0 |
| `coordinateUncertaintyInMeters` | 54 | 5 | 60 | — | 60 | 5 |

Kombinimet e metodave:

| Kolona | Metodat që e shënojnë | Rreshta |
|---|---|---|
| `individualCount` | Mz | 1,678 |
| `individualCount` | Z + Mz | 233 |
| `individualCount` | IQR + Z + Mz | 175 |
| `individualCount` | Kontekstuale | 24 |
| `individualCount` | Mz + Kontekstuale | 14 |
| `individualCount` | Z + Mz + Kontekstuale | 6 |
| `individualCount` | IQR + Z + Mz + Kontekstuale | 5 |
| `elevation` | Mz | 884 |
| `elevation` | Mz + Kontekstuale | 39 |
| `elevation` | Z + Mz | 20 |
| `elevation` | Kontekstuale | 6 |
| `elevation` | IQR + Z + Mz | 4 |
| `elevation` | Z + Mz + Kontekstuale | 1 |
| `coordinateUncertaintyInMeters` | IQR + Mz | 49 |
| `coordinateUncertaintyInMeters` | Mz | 6 |
| `coordinateUncertaintyInMeters` | IQR + Z + Mz | 5 |

Shpërndarja e `n_metoda`:

| n_metoda | Rreshta | % |
|---|---|---|
| 0 | 43,308 | 93.22 |
| 1 | 2,596 | 5.59 |
| 2 | 356 | 0.77 |
| 3 | 191 | 0.41 |
| 4 | 5 | 0.01 |

## Komunat

Flamujt e agregateve të komunave (20–21 nëntor) nuk janë në nivel rreshti, prandaj nuk janë në skedar. Numri i komunave që shënon secila metodë:

| Kolona | IQR | Z | Mz | Të tria | Vetëm një ose dy metoda |
|---|---|---|---|---|---|
| `regjistrime` | 3 | 1 | 1 | Mamushë | Graçanicë, Kllokot |
| `specie_unike` | 4 | 1 | 1 | Mamushë | Mitrovicë e Veriut, Partesh, Kllokot |
| `specie_per_km2` | 0 | 0 | 1 | asnjë | Junik |
| `regjistrime_per_1000_banore` | 0 | 0 | 0 | asnjë | asnjë |
| `specie_te_kercenuara` | 0 | 0 | 0 | asnjë | asnjë |
| `regjistrime_te_kercenuara` | 2 | 1 | 1 | Graçanicë | Fushë Kosovë |

## Rastet me më shumë flamuj, sipas kolonës

Për çdo kolonë, 5 rreshtat me më shumë flamuj te ajo kolonë (te barazimi, vlera më e madhe). Pikënisje për kontrollin manual në `gbif.org/occurrence/{gbifID}`:

| Kolona | gbifID | Specia | Burimi | Vlera | Viti | Flamujt e kolonës | n_metoda (rreshti) |
|---|---|---|---|---|---|---|---|
| `individualCount` | 2227182603 | *Coloeus monedula* | CLO | 4,000 | 2018 | iqr, z, mz, ctx | 4 |
| `individualCount` | 3220302170 | *Corvus frugilegus* | CLO | 848 | 2020 | iqr, z, mz, ctx | 4 |
| `individualCount` | 3277918634 | *Corvus frugilegus* | CLO | 700 | 2020 | iqr, z, mz, ctx | 4 |
| `individualCount` | 3280971591 | *Corvus frugilegus* | CLO | 518 | 2020 | iqr, z, mz, ctx | 4 |
| `individualCount` | 4184599753 | *Chroicocephalus ridibundus* | CLO | 400 | 2022 | iqr, z, mz, ctx | 4 |
| `elevation` | 1830967907 | *Anthyllis vulneraria* | WU | 3,050 | 1890 | iqr, z, mz | 3 |
| `elevation` | 2028433750 | *Cardamine glauca* | WU | 2,800 | 1890 | iqr, z, mz | 3 |
| `elevation` | 1831004196 | *Thymus albanus* | WU | 2,800 | 1890 | iqr, z, mz | 3 |
| `elevation` | 1830967944 | *Alyssum pirinicum* | WU | 2,800 | 1890 | iqr, z, mz | 3 |
| `elevation` | 1830992741 | *Poa glauca* | WU | 2,650 | 2010 | z, mz, ctx | 3 |
| `coordinateUncertaintyInMeters` | 1850948272 | *Pica pica* | iNaturalist | 4,226,661 | 2018 | iqr, z, mz | 3 |
| `coordinateUncertaintyInMeters` | 1850924580 | *Merops apiaster* | iNaturalist | 1,056,666 | 2018 | iqr, z, mz | 3 |
| `coordinateUncertaintyInMeters` | 1920790254 | *Cyclamen hederifolium* | iNaturalist | 881,334 | 2018 | iqr, z, mz | 3 |
| `coordinateUncertaintyInMeters` | 1850948733 | *Motacilla alba* | iNaturalist | 528,333 | 2018 | iqr, z, mz | 3 |
| `coordinateUncertaintyInMeters` | 2901537439 | *Calystegia silvatica* | iNaturalist | 462,462 | 2020 | iqr, z, mz | 3 |

## Dokumentimi i detyrës

- **Input:** flamujt e 20–22 nëntorit nga `notebooks/04_perjashtuesit.ipynb` (IQR, Z, Mz, kontekstualë), mbi `processed/biodiversity_features.csv` (46,456 rreshta).
- **Çka u bë:** 11 flamuj 0/1 u bashkuan sipas `gbifID` dhe u shtua `n_metoda`. Numri i çdo flamuri u kontrollua kundrejt raporteve të 20–22 nëntorit. Tabela e mbivendosjes për çdo kolonë dhe për komunat.
- **Rreshta para / pas:** 46,456 / 46,456. 3,148 rreshta kanë së paku një flamur. Asnjë vlerë nuk u fshi ose u ndryshua.
- **Pse u bë:** Që Deliza t'i shqyrtojë flamujt në një vend, sipas `gbifID`, dhe të shohë sa metoda pajtohen.
- **Output:** `processed/outlier_flags_v1.csv`, tabela e mbivendosjes te `reports/perjashtuesit_flamujt_v1.md`, seksioni 6 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: flamujt univariatë v1`.
