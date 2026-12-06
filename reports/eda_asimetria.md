# Koeficientët e asimetrisë për kolonat e matjes

U krahasuan 13 kolona të matjes. U përjashtuan 34 kolonat 0/1 nga përmbledhja e Jetës. Për çdo kolonë u përdorën vetëm vlerat e njohura. Skewness-i i rillogaritur me pandas përputhej me përmbledhjen e ruajtur. [Statistikat numerike të EDA-së](eda_numerike.csv) · [Tabela me kuartile dhe modë](eda_asimetria.csv)

SK1 = (mesatarja − moda) / s. SK2 = 3 × (mesatarja − mediana) / s. Bowley = (Q3 + Q1 − 2 × Q2) / (Q3 − Q1). Devijimi standard s vlerësohet mbi mostrën me `ddof=1`. SK1 lihet bosh kur ka disa moda ose kur s = 0. Bowley lihet bosh kur Q3 = Q1. Te boxplot-i, Q3 − Q2 > Q2 − Q1 tregon se gjysma e sipërme e kutisë është më e gjatë. Ky krahasim përshkruan 50% qendrore të të dhënave.

| Kolona | Skewness | SK1 | SK2 | Bowley | Rregulli i boxplot-it | Masa për interpretim |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `year` | -3.769 | -0.298 | -0.895 | 0.000 | Qendër simetrike | Skewness për bishtin historik. Bowley për qendrën simetrike. |
| `month` | 0.133 | 0.540 | 0.529 | 0.000 | Qendër simetrike | Bowley për kutinë. Frekuencat mujore ruajnë kuptimin kalendarik. |
| `day` | -0.107 | -1.384 | -0.249 | -0.059 | Kutia më e gjatë majtas | Bowley për qendrën. Moda në ditën 30 e ndikon fort SK1. |
| `decimalLatitude` | -0.122 | -0.069 | -0.206 | 0.635 | Kutia më e gjatë djathtas | Bowley për 50% qendrore. Skewness për formën e plotë të koordinatave. |
| `decimalLongitude` | -0.755 | -0.225 | -0.674 | -0.419 | Kutia më e gjatë majtas | Bowley për qendrën. Edhe skewness jep shenjë negative. |
| `coordinateUncertaintyInMeters` | 101.732 | -0.058 | -0.174 | -1.000 | Kutia më e gjatë majtas | Bowley për qendrën e grumbulluar. Skewness për skajin e lartë. |
| `elevation` | 1.389 | 0.778 | 1.364 | 0.410 | Kutia më e gjatë djathtas | Bowley për qendrën. Të katër koeficientët janë pozitivë. |
| `individualCount` | 26.630 | 0.068 | 0.196 | 0.600 | Kutia më e gjatë djathtas | Bowley për numërimin tipik. Skewness për numërimet ekstreme. |
| `decade` | -3.367 | -0.498 | -1.493 | -1.000 | Kutia më e gjatë majtas | Skewness për bishtin historik. Barazimi i Q2 me Q3 e çon Bowley në −1. |
| `n_issues` | 6.184 | 0.180 | 0.540 | — | IQR zero | SK2 për drejtimin. Frekuencat shpjegojnë përqendrimin në zero. |
| `iucn_rank` | 5.190 | 0.209 | 0.627 | — | IQR zero | SK2 për drejtimin. Përqindjet tregojnë përqendrimin e kodit ordinal. |
| `individualCount_log1p` | 2.071 | 0.784 | 1.180 | 0.353 | Kutia më e gjatë djathtas | Skewness për krahasimin para dhe pas transformimit. |
| `coordinateUncertaintyInMeters_log1p` | -1.001 | -0.713 | -2.138 | -1.000 | Kutia më e gjatë majtas | Skewness për ndryshimin e bishtit pas log1p. Bowley për qendrën. |

## Ku ndryshojnë matjet

- **Pasiguria e koordinatave.** Skewness është 101.732. Pak rreze shumë të mëdha dominojnë momentin e tretë. Mesatarja (4,905 m) bie nën modën dhe medianën (7,071 m), ndaj SK1 dhe SK2 dalin negativë. Q2 dhe Q3 përputhen dhe Bowley është -1.000. Për trupin e shpërndarjes përdoren mediana dhe kuartilet. Skewness përshkruan ndikimin e skajit të lartë.
- **Viti.** Skewness është -3.769 dhe pasqyron vitet historike. Q1 = 2018, Q2 = 2020 dhe Q3 = 2022, ndaj Bowley është 0.000. Kutia është simetrike rreth vitit 2020.
- **Gjerësia gjeografike.** Bowley është 0.635, ndërsa skewness është -0.122. Gjysma e sipërme e kutisë shtrihet më gjatë. Përshkrimi i gjithë shpërndarjes përfshin edhe regjistrimet jashtë kutisë.
- **Lartësia.** Të katër masat kanë të njëjtën shenjë. Bowley është 0.410 dhe skewness 1.389. Për raportim, kuartilet japin madhësinë e përhapjes qendrore.

## Dokumentimi i detyrës

- **Input** — `processed/biodiversity_features.csv` dhe `reports/eda_numerike.csv`.
- **Çka u bë** — u llogaritën SK1, SK2, Bowley dhe skewness-i i pandas. U krahasua edhe pozicioni i medianës brenda kutisë.
- **Rreshta para / pas** — 46 456 / 46 456 në hyrje. Numri i vlerave të njohura raportohet për çdo kolonë.
- **Pse u bë** — për të dalluar asimetrinë e qendrës nga ndikimi i vlerave ekstreme.
- **Output** — tabela `Kolona | Skewness | SK1 | SK2 | Bowley | Rregulli i boxplot-it` dhe paragrafi te `reports/eda_numerike.md`, ky tekst me kolonën shtesë të interpretimit, `reports/eda_asimetria.csv` dhe skripti `python scripts/compare_eda_skewness.py`.
- **Commit** — `Compare Pearson and Bowley skewness measures`.
- **Decision + Rationale** — asnjë koeficient i vetëm nuk përdoret për të gjitha kolonat. Skewness-i përshkruan bishtin, Bowley dhe rregulli i boxplot-it përshkruajnë 50% qendrore, dhe SK2 jep drejtimin kur IQR është zero. SK1 raportohet, por nuk përdoret si masë kryesore, sepse varet nga një vlerë e vetme, moda. Arsyeja: skewness-i mbështetet te momenti i tretë dhe e përcaktojnë vlerat më të largëta, ndërsa kuartilet nuk preken prej tyre, prandaj dy masat u përgjigjen pyetjeve të ndryshme.
