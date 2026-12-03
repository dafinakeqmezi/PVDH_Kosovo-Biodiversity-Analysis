# Përjashtuesit kohorë

**Versioni:** 1.0
**Data:** 28.11.2026
**Statusi:** Vitet dhe muajt me numër anormal regjistrimesh u shënuan me filtrin Hampel dhe u shpjeguan me burimin. Asnjë vlerë nuk fshihet.

## Metoda

- Input: `processed/agg_time_v2.csv` (44,188 regjistrime me vit). Data e fundit: 22.08.2026.
- Filtri Hampel: mediana lëvizëse ± 3 · 1.4826 · MAD mbi `log1p(regjistrime)`.
- Vitet 1970–2026, dritare 7 vjet. Muajt 2012–2026, krahasim me të njëjtin muaj në 5 vite (±2); muajt pas gusht 2026 nuk përfshihen.

## Ndjeshmëria e viteve

| Dritarja (vjet) | k | Vitet e shënuara |
|---|---|---|
| 5 | 2 | 1974, 1987, 2010 |
| 5 | 3 | 1974, 1987, 2010 |
| 7 | 2 | 1974, 1979, 1987, 1999, 2010 |
| 7 | 3 | 1987, 1999, 2010 |

## Periudhat e shënuara

| Periudha | Regjistrime | Mediana lëvizëse | Kufijtë | Drejtimi | Shkaku |
|---|---|---|---|---|---|
| 1987 | 1,348 | 28 | 6–121 | lart | Artefakt i datës: 98% e regjistrimeve janë të HabiProt me datë 30 nëntor (data e vendosur kur dihet vetëm viti) |
| 1999 | 13 | 51 | 15–170 | poshtë | Ka gjasë lufta e 1998–1999: mbledhja pothuajse ndalet (13 regjistrime, 100% nga CLO; HabiProt ka 0 kundrejt medianës 50) |
| 2010 | 47 | 280 | 146–535 | poshtë | Përpjekja e mbledhjes: HabiProt ka 6 regjistrime kundrejt medianës 215 në periudhat përreth (më pak) |
| maj 2012 | 118 | 204 | 158–263 | poshtë | Përpjekja e mbledhjes: NABU|naturgucker ka 0 regjistrime kundrejt medianës 105 në periudhat përreth (më pak) |
| maj 2020 | 1,493 | 366 | 244–550 | lart | Përpjekja e mbledhjes: CLO ka 1,348 regjistrime kundrejt medianës 272 në periudhat përreth (më shumë) |
| tetor 2020 | 505 | 29 | 1–490 | lart | Përpjekja e mbledhjes: CLO ka 437 regjistrime kundrejt medianës 8 në periudhat përreth (më shumë) |
| qershor 2023 | 135 | 845 | 470–1,518 | poshtë | Përpjekja e mbledhjes: CLO ka 78 regjistrime kundrejt medianës 381 në periudhat përreth (më pak) |
| korrik 2023 | 91 | 572 | 94–3,468 | poshtë | Përpjekja e mbledhjes: CLO ka 15 regjistrime kundrejt medianës 322 në periudhat përreth (më pak) |
| dhjetor 2023 | 208 | 13 | 1–99 | lart | Përpjekja e mbledhjes: CLO ka 191 regjistrime kundrejt medianës 1 në periudhat përreth (më shumë) |
| qershor 2024 | 964 | 148 | 98–223 | lart | Përpjekja e mbledhjes: HabiProt ka 473 regjistrime kundrejt medianës 4 në periudhat përreth (më shumë) |
| prill 2025 | 47 | 304 | 151–608 | poshtë | Përpjekja e mbledhjes: CLO ka 0 regjistrime kundrejt medianës 244 në periudhat përreth (më pak) |

![Grafiku kohor](figures/04_kohore.png)

## Rritja e eBird

| Viti | CLO | iNaturalist | HabiProt | Të tjera | Gjithsej | % CLO | Specie unike | Regjistrime / specie |
|---|---|---|---|---|---|---|---|---|
| 2012 | 4 | 96 | 413 | 395 | 908 | 0% | 468 | 1.9 |
| 2013 | 62 | 43 | 202 | 682 | 989 | 6% | 525 | 1.9 |
| 2014 | 15 | 39 | 296 | 128 | 478 | 3% | 298 | 1.6 |
| 2015 | 16 | 185 | 59 | 242 | 502 | 3% | 300 | 1.7 |
| 2016 | 210 | 64 | 127 | 174 | 575 | 37% | 233 | 2.5 |
| 2017 | 113 | 203 | 108 | 161 | 585 | 19% | 352 | 1.7 |
| 2018 | 3,513 | 471 | 49 | 239 | 4,272 | 82% | 512 | 8.3 |
| 2019 | 817 | 417 | 61 | 236 | 1,531 | 53% | 529 | 2.9 |
| 2020 | 7,525 | 364 | 27 | 454 | 8,370 | 90% | 466 | 18.0 |
| 2021 | 6,033 | 146 | 22 | 528 | 6,729 | 90% | 364 | 18.5 |
| 2022 | 3,568 | 435 | 292 | 771 | 5,066 | 70% | 724 | 7.0 |
| 2023 | 1,577 | 217 | 17 | 128 | 1,939 | 81% | 363 | 5.3 |
| 2024 | 2,051 | 198 | 1,125 | 356 | 3,730 | 55% | 773 | 4.8 |
| 2025 | 0 | 554 | 77 | 423 | 1,054 | 0% | 511 | 2.1 |
| 2026 | 0 | 686 | 0 | 594 | 1,280 | 0% | 579 | 2.2 |

## Vendimi dhe arsyetimi

| Vendimi | Arsyetimi |
|---|---|
| Filtri Hampel mbi `log1p`, k = 3; vitet me dritare 7, muajt me të njëjtin muaj ±2 vjet | Numri i regjistrimeve rritet me qindra herë, prandaj `log1p`. Mediana dhe MAD nuk ndikohen nga vetë kërcimet. Me dritare 5 ose 7 dhe k = 2 ose 3 dalin pothuajse të njëjtat vite (tabela e ndjeshmërisë). Te muajt, krahasimi me të njëjtin muaj heq sezonalitetin. |
| Asnjë periudhë nuk tregon ndryshim real në biodiversitet | Të 11 periudhat e shënuara shpjegohen me burimin: 1 me datën 30 nëntor të HabiProt, 1999 ka gjasë me luftën dhe të tjerat me rritje ose rënie të një burimi (kryesisht CLO/eBird). Numri i regjistrimeve mat përpjekjen e mbledhjes, jo numrin e organizmave. |
| Rritja e eBird pas 2018 dhe rënia pas 2024 janë përpjekje dhe publikim, jo trend | Në 2020 CLO jep 90% të regjistrimeve, kurse speciet unike (466) janë më pak se në 2022 ose 2024. Pas 2024 nuk ka asnjë regjistrim CLO: ka gjasë që të dhënat e eBird për 2025 ende nuk janë publikuar në GBIF. Analizat kohore të Jetës duhet ta kenë parasysh. |
| Data 30 nëntor e HabiProt trajtohet si datë e pasigurt; vitet mbahen | Viti ka gjasë të jetë i saktë, kurse muaji dhe dita jo. Kolona `data_30_nentor_habiprot` e Pjesës I i shënon këto regjistrime; analizat sezonale (sipas muajit) duhet t'i përjashtojnë. |
| Flamuri është në nivel periudhe, jo rreshti | Një vit ose muaj i shënuar nuk do të thotë që regjistrimet e tij janë të gabuara. Periudhat ruhen te `reports/04_kohore_periudhat.csv`. |

## Dokumentimi i detyrës

- **Input:** `processed/agg_time_v2.csv` (regjistrimet sipas vitit dhe muajit); `processed/biodiversity_features.csv` për burimin dhe datën 30 nëntor.
- **Çka u bë:** filtri Hampel (k = 3) mbi vitet (dritare 7) dhe muajt (i njëjti muaj ±2 vjet); shkaku i çdo periudhe të shënuar sipas burimit; përbërja sipas burimit për 2012–2026.
- **Rreshta para / pas:** 46,456 / 46,456. U shënuan 3 vite dhe 8 muaj. Asnjë vlerë nuk u fshi ose u ndryshua.
- **Pse u bë:** Që të dallohet nëse një kërcim në numrin e regjistrimeve është ndryshim real apo ndryshim në mbledhje.
- **Output:** grafiku `reports/figures/04_kohore.png`, tabelat te `reports/perjashtuesit_kohore.md`, `reports/04_kohore_periudhat.csv`, seksioni 15 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: përjashtuesit kohorë`.
- **Decision + Rationale:** shih seksionin "Vendimi dhe arsyetimi".
