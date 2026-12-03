# Përjashtuesit hapësinorë

**Versioni:** 1.0
**Data:** 24.11.2026
**Statusi:** Pikat e izoluara u gjetën me distancën haversine deri te 5 fqinjët. Flamuri `spatial_outlier` shtohet te flamujt v2 më 27 nëntor. Asnjë vlerë nuk fshihet.

## Metoda

- `BallTree(metric='haversine')` mbi gjerësinë dhe gjatësinë në radianë, rrezja e Tokës 6371.0088 km.
- Për çdo rresht: distanca mesatare deri te 5 fqinjët më të afërt, në km. Llogaritja bëhet mbi 46,456 rreshta, jo mbi 7,567 pikat unike.
- Pragu: IQR me k = 3 mbi `log1p` të distancave > 0.
- Kontroll i dytë: `DBSCAN(metric='haversine', min_samples=6)` me eps 1 km, 2 km dhe sa pragu.

## Distanca

| Niveli | n | Distanca 0 | P50 | P90 | P95 | P99 | Maks |
|---|---|---|---|---|---|---|---|
| Rreshta | 46,456 rreshta | 81.6% | 0.00 | 0.13 | 0.43 | 1.58 | 5.14 |
| Pika unike | 7,567 pika | 0.0% | 0.24 | 1.60 | 2.19 | 3.34 | 5.96 |

## Pragu

| Pragu | Si llogaritet | Kufiri (km) | Rreshta | Pika unike |
|---|---|---|---|---|
| P95 | P95 e të gjithë rreshtave | 0.43 | 2,322 | 1,991 |
| IQR të gjithë | IQR mbi log1p, k = 3, të gjithë rreshtat | 0.00 | 8,551 | 6,914 |
| IQR > 0, k = 1.5 | IQR mbi log1p, k = 1.5, rreshtat me distancë > 0 | 1.47 | 526 | 481 |
| IQR > 0, k = 3 | IQR mbi log1p, k = 3, rreshtat me distancë > 0 | 3.14 | 42 | 39 |
| IQR lineare > 0 | IQR lineare, k = 3, rreshtat me distancë > 0 | 1.76 | 354 | 325 |
| IQR pika | IQR mbi log1p, k = 1.5, pikat unike | 2.61 | 101 | 94 |

Pragu i zgjedhur: **3.14 km**; `spatial_outlier` = 1 te **42 rreshta** në 39 pika.

## Sipas grupit dhe burimit

| Grupi | Rreshta | Distanca mediane (km) | P95 (km) | Të izoluara | % e grupit | % e të izoluarave |
|---|---|---|---|---|---|---|
| Zogj | 28,532 | 0.00 | 0.13 | 17 | 0.06% | 40% |
| Bimë | 3,723 | 0.08 | 1.39 | 15 | 0.40% | 36% |
| Insekte | 11,447 | 0.00 | 0.35 | 6 | 0.05% | 14% |
| Tjera | 1,396 | 0.02 | 1.16 | 4 | 0.29% | 10% |
| Kërpudha | 970 | 0.00 | 0.30 | 0 | 0.00% | 0% |
| E panjohur | 388 | 0.00 | 0.74 | 0 | 0.00% | 0% |

| institutionCode | Rreshta | Distanca mediane (km) | P95 (km) | Të izoluara | % e grupit | % e të izoluarave |
|---|---|---|---|---|---|---|
| FWFF | 356 | 0.78 | 3.00 | 15 | 4.21% | 36% |
| — | 3,576 | 0.07 | 1.47 | 10 | 0.28% | 24% |
| iNaturalist | 4,264 | 0.08 | 1.12 | 6 | 0.14% | 14% |
| HabiProt | 8,122 | 0.00 | 0.00 | 2 | 0.02% | 5% |
| MES | 280 | 0.00 | 0.72 | 2 | 0.71% | 5% |
| Bioversity-ECPGR | 153 | 0.07 | 2.18 | 1 | 0.65% | 2% |
| YUG001 | 152 | 0.07 | 2.18 | 1 | 0.66% | 2% |
| DBE-UNS | 91 | 0.26 | 1.12 | 1 | 1.10% | 2% |
| të tjera | 29,462 | — | — | 4 | 0.01% | 10% |

| basisOfRecord | Rreshta | Distanca mediane (km) | P95 (km) | Të izoluara | % e grupit | % e të izoluarave |
|---|---|---|---|---|---|---|
| HUMAN_OBSERVATION | 42,185 | 0.00 | 0.29 | 17 | 0.04% | 40% |
| MACHINE_OBSERVATION | 376 | 0.72 | 2.95 | 15 | 3.99% | 36% |
| PRESERVED_SPECIMEN | 1,747 | 0.00 | 0.91 | 4 | 0.23% | 10% |
| OCCURRENCE | 1,208 | 0.00 | 1.35 | 4 | 0.33% | 10% |
| MATERIAL_SAMPLE | 622 | 0.00 | 0.82 | 1 | 0.16% | 2% |
| MATERIAL_CITATION | 317 | 0.07 | 1.32 | 1 | 0.32% | 2% |
| OBSERVATION | 1 | 0.04 | 0.04 | 0 | 0.00% | 0% |

| Karakteristika | Të izoluarat | Të gjitha |
|---|---|---|
| Para vitit 1990 | 7.1% | 7.6% |
| Pasiguria mungon | 54.8% | 68.5% |
| Pasiguria ≥ 1 km | 11.9% | 20.6% |
| Koordinata me ≤ 2 decimale | 4.8% | 1.3% |
| Brenda kutisë së Kosovës | 100.0% | 100.0% |

## Pikat e izoluara

| Gjerësia | Gjatësia | Distanca (km) | Rreshta | Komuna | Grupi | Specia | Burimi | basisOfRecord | Viti | Pasiguria (m) |
|---|---|---|---|---|---|---|---|---|---|---|
| 42.3274 | 20.3214 | 5.14 | 1 | Gjakovë / Đakovica | Bimë | *Carduus nutans* | iNaturalist | HUMAN_OBSERVATION | 2024 | 4 |
| 42.3484 | 20.2798 | 4.85 | 1 | Gjakovë / Đakovica | Bimë | *Allium flavum* | iNaturalist | HUMAN_OBSERVATION | 2024 | 40 |
| 42.4702 | 20.8703 | 4.85 | 1 | Suharekë / Suva Reka | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2021 | — |
| 42.3070 | 20.3732 | 4.67 | 1 | Gjakovë / Đakovica | Bimë | *Potentilla alba* | — | HUMAN_OBSERVATION | 2020 | 5 |
| 42.3031 | 20.3825 | 4.49 | 1 | Gjakovë / Đakovica | Bimë | *Forsythia europaea* | GJO | PRESERVED_SPECIMEN | 1914 | 1,000 |
| 43.1228 | 20.8752 | 4.39 | 1 | Leposaviq / Leposavić | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2021 | — |
| 42.8496 | 20.4599 | 4.16 | 1 | Istog / Istok | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2021 | — |
| 42.4069 | 21.3038 | 4.03 | 2 | Viti / Vitina | Insekte | *Parnassius mnemosyne*, *Dorcadion pedestre* | HabiProt | HUMAN_OBSERVATION | 1989–2002 | 7,071 |
| 42.6344 | 20.6348 | 3.85 | 1 | Klinë / Klina | Bimë | *Odontites luteus* | — | HUMAN_OBSERVATION | 2022 | 5 |
| 42.8917 | 20.9859 | 3.85 | 1 | Vushtrri / Vučitrn | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2024 | — |
| 42.8170 | 20.3330 | 3.83 | 1 | Pejë / Peć | Tjera | — | Marshall University | MATERIAL_SAMPLE | 2004 | — |
| 42.3453 | 21.5185 | 3.83 | 1 | Gjilan / Gnjilane | Insekte | *Merodon bessarabicus* | DBE-UNS | PRESERVED_SPECIMEN | 2016 | — |
| 42.6496 | 20.7542 | 3.82 | 1 | Skenderaj / Srbica | Bimë | *Secale cereale* | USDA_NPGS | OCCURRENCE | — | — |
| 42.3455 | 21.5182 | 3.81 | 1 | Gjilan / Gnjilane | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2021 | — |
| 42.5582 | 20.7758 | 3.69 | 1 | Malishevë / Mališevo | Tjera | *Vulpes vulpes* | — | HUMAN_OBSERVATION | 2020 | 50 |
| 42.7167 | 20.6833 | 3.63 | 2 | Skenderaj / Srbica | Bimë | *Zea mays* | Bioversity-ECPGR, YUG001 | OCCURRENCE, PRESERVED_SPECIMEN | 1989 | — |
| 43.0674 | 20.6780 | 3.57 | 1 | Leposaviq / Leposavić | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2021 | — |
| 42.9201 | 21.0822 | 3.50 | 1 | Podujevë / Podujevo | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2024 | — |
| 42.9800 | 20.7600 | 3.50 | 1 | Zveçan / Zvečan | Tjera | *Ursus arctos* | — | PRESERVED_SPECIMEN | — | — |
| 42.9345 | 20.4916 | 3.48 | 1 | Zubin Potok | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2021 | — |
| 42.2644 | 20.9789 | 3.48 | 1 | Shtërpcë / Štrpce | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2021 | — |
| 43.0635 | 21.1155 | 3.44 | 1 | Podujevë / Podujevo | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2024 | — |
| 42.5941 | 20.6374 | 3.44 | 1 | Klinë / Klina | Bimë | *Prunus tenella* | — | HUMAN_OBSERVATION | 2020 | 5 |
| 42.9289 | 20.4927 | 3.41 | 1 | Zubin Potok | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2021 | — |
| 43.0910 | 20.8657 | 3.39 | 1 | Leposaviq / Leposavić | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2024 | — |
| 42.9030 | 21.0302 | 3.39 | 1 | Vushtrri / Vučitrn | Insekte | *Morimus funereus* | iNaturalist | HUMAN_OBSERVATION | 2019 | 526 |
| 42.9605 | 20.5272 | 3.33 | 1 | Zubin Potok | Bimë | *Carpinus betulus* | iNaturalist | HUMAN_OBSERVATION | 2025 | 3 |
| 42.5070 | 20.4111 | 3.33 | 1 | Gjakovë / Đakovica | Bimë | *Juniperus communis* | — | HUMAN_OBSERVATION | 2022 | 4 |
| 42.8218 | 20.6467 | 3.33 | 1 | Istog / Istok | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2021 | — |
| 42.0647 | 20.7785 | 3.32 | 2 | Dragash / Dragaš | Insekte | *Otiorhynchus koritnicensis*, *Otiorhynchus ganglbaueri* | MES | OCCURRENCE | 2009 | 1,000 |
| 42.6599 | 20.7672 | 3.30 | 1 | Skenderaj / Srbica | Tjera | *Lacinius horridus* | iNaturalist | HUMAN_OBSERVATION | 2020 | 122 |
| 42.0718 | 20.7706 | 3.27 | 1 | Dragash / Dragaš | Bimë | *Pulsatilla vernalis* | UPH | MATERIAL_CITATION | 1993 | — |
| 43.0986 | 20.9173 | 3.27 | 1 | Leposaviq / Leposavić | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2021 | — |
| 42.6377 | 21.5111 | 3.24 | 1 | Kamenicë / Kamenica | Zogj | *Pernis apivorus* | — | HUMAN_OBSERVATION | 2025 | 282 |
| 42.7059 | 20.9577 | 3.20 | 1 | Gllogoc / Glogovac | Bimë | *Ajuga laxmannii* | iNaturalist | HUMAN_OBSERVATION | 2025 | 3 |
| 42.7934 | 20.6932 | 3.19 | 1 | Skenderaj / Srbica | Bimë | *Saponaria officinalis* | — | HUMAN_OBSERVATION | 2018 | 24 |
| 42.5677 | 20.7467 | 3.19 | 1 | Malishevë / Mališevo | Zogj | *Buteo buteo* | — | HUMAN_OBSERVATION | 2025 | 5 |
| 42.2629 | 20.9459 | 3.17 | 1 | Shtërpcë / Štrpce | Zogj | *Gyps fulvus* | FWFF | MACHINE_OBSERVATION | 2021 | — |
| 42.6628 | 21.4817 | 3.16 | 1 | Kamenicë / Kamenica | Bimë | *Clematis vitalba* | — | HUMAN_OBSERVATION | 2018 | — |

- **Shkaba me GPS:** 15 nga 42 rreshta janë *Gyps fulvus* nga FWFF, `MACHINE_OBSERVATION` (2021–2024). Të gjithë 356 rreshtat e FWFF janë të tillë, me gjasë pozicione nga transmetues GPS. Shkaba fluturon dhjetëra km në ditë, prandaj pikat e saj bien kudo në Kosovë dhe rrallë kanë fqinjë afër. FWFF ka 4.21% të rreshtave të izoluar, më shumë se çdo burim tjetër.
- **Bimë në Gjakovë:** 5 rreshta, ndër to 4 nga 5 më të izoluarat (*Carduus nutans*, *Allium flavum*, *Potentilla alba*, *Forsythia europaea*, *Juniperus communis*). Janë vëzhgime të vetme në një zonë me pak regjistrime, jo koordinata të gabuara.
- **Koordinatat nuk janë më pak të sakta:** pasiguria ≥ 1 km te 11.9% e të izoluarave kundrejt 20.6% te të gjitha; vetëm 2 rreshta kanë ≤ 2 decimale.
- **Historike ose pa vit:** 6 rreshta para 1990 ose pa `year`, p.sh. *Forsythia europaea* (1914), *Zea mays* (1989) dhe *Secale cereale* pa vit, nga herbariumet dhe koleksionet e farërave.

![Harta e pikave të izoluara](figures/04_hapesinor.png)

## DBSCAN

| eps (km) | Grupime | Zhurmë (rreshta) | Zhurmë dhe spatial_outlier | spatial_outlier jashtë zhurmës | Zhurmë me distancë > 0 |
|---|---|---|---|---|---|
| 1.00 | 357 | 1,393 | 42 | 0 | 100% |
| 2.00 | 170 | 394 | 42 | 0 | 100% |
| 3.14 | 27 | 54 | 30 | 12 | 100% |

## Vendimi dhe arsyetimi

| Vendimi | Arsyetimi |
|---|---|
| Distanca haversine deri te 5 fqinjët, mbi rreshta | Njësoj si KNN-ja e 23 nëntorit: një pikë me ≥ 6 regjistrime ka distancë 0 dhe nuk është e izoluar. Haversine mat distancën në km mbi sipërfaqen e Tokës, ndërsa gradët e gjatësisë në Kosovë janë rreth 74% e gradëve të gjerësisë. |
| Pragu: IQR me k = 3 mbi `log1p` të distancave > 0, 3.14 km | Mbi të gjithë rreshtat Q1 = Q3 = 0, kufiri del 0.00 km dhe çdo rresht me distancë > 0 do të shënohej (8,551). P95 (0.43 km) shënon 2,322 rreshta, që janë vetëm pak larg fqinjëve. Distanca është e anuar, prandaj `log1p` dhe k = 3, si më 20 nëntor. |
| Flamuri do të thotë „i izoluar”, jo „gabim”; asnjë rresht nuk hiqet | Të gjitha pikat janë brenda kutisë së Kosovës (100%) dhe distanca maksimale është 5.14 km. Të izoluarat nuk kanë koordinata më pak të sakta se të tjerat; janë kryesisht shkaba me GPS dhe vëzhgime të vetme në zona pak të vizituara (shih gjetjet). Flamuri shkon te flamujt v2 (27 nëntor). |
| DBSCAN vetëm si kontroll, jo si flamur | Me eps 2 km DBSCAN jep 394 rreshta zhurmë; 42 nga 42 rreshtat `spatial_outlier` janë zhurmë. Rezultati ndryshon shumë me eps dhe `min_samples`, kurse distanca deri te 5 fqinjët jep një renditje të vazhdueshme. |

## Dokumentimi i detyrës

- **Input:** `processed/biodiversity_features.csv`: `decimalLatitude`, `decimalLongitude` (46,456 rreshta, të gjithë me koordinata), plus `taxon_group`, `institutionCode`, `basisOfRecord`, `coordinateUncertaintyInMeters` dhe `year` për krahasim.
- **Çka u bë:** distanca haversine deri te 5 fqinjët me `BallTree`, pragu IQR mbi `log1p` të distancave > 0, krahasimi sipas grupit dhe burimit, DBSCAN si kontroll.
- **Rreshta para / pas:** 46,456 / 46,456. `spatial_outlier` u shënua te 42 rreshta. Asnjë vlerë nuk u fshi ose u ndryshua.
- **Pse u bë:** Kontrolli i Pjesës I shihte vetëm nëse koordinatat janë brenda Kosovës. Këtu shihet nëse një pikë është larg të gjitha të tjerave.
- **Output:** harta `reports/figures/04_hapesinor.png`, tabelat te `reports/perjashtuesit_hapesinor.md`, flamuri `spatial_outlier` në memorie, seksioni 9 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: përjashtuesit hapësinorë`.
- **Decision + Rationale:** shih seksionin "Vendimi dhe arsyetimi".
