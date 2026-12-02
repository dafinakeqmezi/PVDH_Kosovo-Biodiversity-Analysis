# Standardizimi dhe KNN

**Versioni:** 1.0
**Data:** 23.11.2026
**Statusi:** KNN u llogarit mbi 28,705 rreshta. Flamuri `knn_outlier` shtohet te flamujt v2 më 27 nëntor. Asnjë vlerë nuk fshihet.

## Metoda

- Për çdo rresht: distanca mesatare deri te 5 fqinjët më të afërt (`NearestNeighbors(n_neighbors=6)`, distanca euklidiane), në hapësirën e vetive të standardizuara. Fqinji i parë është vetë rreshti, ose një rresht identik, me distancë 0, prandaj nuk numërohet.
- Pragu: percentili i 95-të i distancës. Rreshtat mbi të marrin `knn_outlier` = 1.

## Matrica e vetive

| Vetia | Hyn | Rreshta të plotë | Pse |
|---|---|---|---|
| `log1p(individualCount)` | po | 28,705 | Sa individë u regjistruan. Mbi `log1p`, si te IQR, sepse shpërndarja është shumë e anuar (skewness 26.63). |
| `decimalLatitude`, `decimalLongitude` | po | 28,705 | Ku u regjistrua. Të dyja janë të plota. |
| `year` | po | 28,705 | Kur u regjistrua. Mungon te 2,268 rreshta. |
| `elevation` | jo | 2,163 | Vetëm 2,163 nga 28,705 rreshta (7.5%) kanë edhe lartësi. Matrica do të humbte shumicën e rreshtave dhe të gjithë 25,477 zogjtë, që nuk kanë lartësi. |
| `coordinateUncertaintyInMeters` | jo | 3,257 | Mat cilësinë e koordinatës, jo vetë vëzhgimin, dhe 56.2% e vlerave janë kodi 7,071 m. Kontrollohet veçmas (20–22 nëntor; Deliza, 20 nëntor). |
| `n_issues` | jo | 28,705 | Numër flamujsh të GBIF (0–3): variabël konteksti, jo veti e vëzhgimit (20 nëntor). |

## Tabela e standardizimit

`StandardScaler` (std me n, jo n − 1). `Pesha` është pjesa e secilës veti në distancën katrore mesatare mes dy rreshtave.

| Vetia | Mesatarja para | Std para | Pesha para (%) | Mesatarja pas | Std pas | Pesha pas (%) |
|---|---|---|---|---|---|---|
| `log1p(individualCount)` | 1.5098 | 1.0397 | 3.71 | 0.000 | 1.000 | 25.00 |
| `decimalLatitude` | 42.5813 | 0.1401 | 0.07 | 0.000 | 1.000 | 25.00 |
| `decimalLongitude` | 21.0334 | 0.2680 | 0.25 | 0.000 | 1.000 | 25.00 |
| `year` | 2,020.3338 | 5.2900 | 95.98 | 0.000 | 1.000 | 25.00 |

## Pragu P95 dhe anomalitë

| Mënyra | Pika | Pragu P95 | Rreshta të shënuar | % e rreshtave | Prej tyre në kombinime me ≥ 6 regjistrime |
|---|---|---|---|---|---|
| Mbi rreshtat (mbahet) | 28,705 | 0.243 | 1,436 | 5.00 | 0 |
| Mbi kombinimet unike | 6,105 | 0.594 | 531 | 1.85 | 154 |

- 71.9% e rreshtave kanë distancë 0, sepse kanë së paku 5 regjistrime identike (i njëjti numër individësh, në të njëjtën pikë dhe në të njëjtin vit, kryesisht te pika e Henc-it).
- Pragu P95 mbi rreshtat është 0.243 dhe shënon 1,436 rreshta (5.00%).

Figura `reports/figures/04_knn_distanca.png` tregon shpërndarjen e distancës dhe distancën e renditur me pragun.

## Çka shënon KNN

| Vetia që e veçon | Rreshta | % |
|---|---|---|
| vendndodhja | 557 | 38.8 |
| numri i individëve | 516 | 35.9 |
| viti | 363 | 25.3 |

| Karakteristika | Të shënuarat nga KNN | Të gjitha rreshtat e matricës |
|---|---|---|
| Zogj | 57.7% | 88.8% |
| Insekte | 28.6% | 8.1% |
| Viti para 1990 | 4.5% | 0.5% |
| `iqr_individualCount` = 1 | 1.8% | 0.6% |
| Së paku një flamur v1 | 21.5% | 7.7% |
| Pika e Henc-it | 0.8% | 44.6% |

10 rreshtat më të veçuar:

| gbifID | Specia | individualCount | Gjerësia | Gjatësia | Viti | Distanca | Vetia që e veçon |
|---|---|---|---|---|---|---|---|
| 3071190621 | *Otiorhynchus mendax* | 1 | 42.6669 | 20.1322 | 1905 | 3.48 | viti |
| 3071190555 | *Nebria bosnica* | 30 | 42.6256 | 20.2078 | 1937 | 3.14 | numri i individëve |
| 3447690094 | *Syritta pipiens* | 1 | 42.6300 | 21.1200 | 1954 | 2.88 | vendndodhja |
| 43964871 | *Bryotropha affinis* | 1 | 42.8000 | 20.5000 | 1918 | 2.88 | viti |
| 2570082394 | *Helix lucorum* | 9 | 42.2200 | 21.2500 | 1963 | 2.86 | viti |
| 3071190328 | *Trechus subnotatus* | 1 | 42.2054 | 21.1203 | 1954 | 2.73 | viti |
| 3071189692 | *Zabrus albanicus* | 1 | 42.2054 | 21.1203 | 1954 | 2.73 | viti |
| 5284528401 | *Himacerus apterus* | 1 | 43.1273 | 20.6926 | 1954 | 2.72 | vendndodhja |
| 3071190282 | *Stenochoromus montenegrinus* | 1 | 42.6242 | 20.1845 | 1917 | 2.63 | viti |
| 1019083018 | — | 1 | 43.0000 | 21.0000 | 1954 | 2.15 | viti |

## Vendimi dhe arsyetimi

| Vendimi | Arsyetimi |
|---|---|
| Vetitë: `log1p(individualCount)`, gjerësia, gjatësia dhe viti | Përshkruajnë sa, ku dhe kur, dhe janë të plota te 28,705 rreshta (61.8%). Me lartësinë do të mbeteshin 2,163 rreshta, pa asnjë zog. Pasiguria dhe `n_issues` matin cilësinë e regjistrimit, jo vetë vëzhgimin. |
| Standardizim me `StandardScaler` mbi të gjithë rreshtat e matricës | Vetitë kanë njësi të ndryshme. Pa standardizim viti do të kishte 96.0% të peshës në distancë dhe numri i individëve 3.7%, prandaj KNN do të gjente vetëm vite të rralla. Pas standardizimit secila veti ka 25%. |
| KNN mbi rreshtat, jo mbi kombinimet unike (ndryshim nga plani) | Plani propozonte kombinimet unike, sepse 72% e rreshtave kanë distancë 0. Por distanca 0 do të thotë që rreshti ka së paku 5 regjistrime identike, pra nuk është i veçuar; kjo është përgjigje e saktë, jo problem. Mbi kombinimet unike një kombinim me qindra regjistrime vlen sa një pikë: 154 nga 531 rreshtat që do të shënoheshin janë në kombinime me ≥ 6 regjistrime. Problemi numerik me rreshtat identikë mbetet te LOF (26 nëntor), jo te KNN. |
| Pragu: percentili i 95-të (0.243) | Pragu shënon gjithmonë 5% të rreshtave (1,436), edhe kur nuk ka gabime, prandaj lexohet si renditje e rasteve më të veçuara, jo si numër gabimesh. Sa i mirë është renditja matet më 28 nëntor me gabime të futura qëllimisht. |
| Flamuri `knn_outlier` dhe `knn_distanca` shkojnë te flamujt v2 (27 nëntor) | KNN shënon kombinime të rralla, jo domosdo gabime: vendndodhja e veçon 39% të rasteve, viti 25% dhe numri i individëve 36%. Vetëm 26 nga 180 vlerat IQR te `individualCount` janë mes tyre, sepse një tufë e madhe në një vend të vizituar shpesh ka fqinjë afër. Rreshtat pa `individualCount`, lat, lon ose vit marrin 0. |

## Dokumentimi i detyrës

- **Input:** `processed/biodiversity_features.csv`: `individualCount`, `decimalLatitude`, `decimalLongitude`, `year`; 28,705 rreshta me të katërta vlerat.
- **Çka u bë:** `log1p` te numri i individëve, `StandardScaler`, `NearestNeighbors(n_neighbors=6)`, distanca mesatare deri te 5 fqinjët, pragu P95. Krahasim me KNN mbi 6,105 kombinimet unike.
- **Rreshta para / pas:** 46,456 / 46,456. U shënuan 1,436 rreshta me `knn_outlier`. Asnjë vlerë nuk u fshi ose u ndryshua.
- **Pse u bë:** Metodat univariate shohin një kolonë në një kohë. KNN gjen kombinime të rralla të numrit, vendit dhe vitit.
- **Output:** tabela e standardizimit, pragu P95 dhe numri i anomalive te `reports/perjashtuesit_knn.md`, figura `reports/figures/04_knn_distanca.png`, flamuri `knn_outlier` (në memorie, për flamujt v2), seksioni 7 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: standardizimi dhe KNN`.
- **Decision + Rationale:** shih seksionin "Vendimi dhe arsyetimi".
