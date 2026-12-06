# Statistikat përmbledhëse numerike

**Data:** 19.11.2026

Tabela është `reports/eda_numerike.csv`. Janë 47 kolona numerike. `gbifID`, `taxonKey` dhe `speciesKey` nuk hyjnë, sepse janë identifikues.

Mesatarja dhe mediana ndahen aty ku pak vlera ekstreme e tërheqin mesataren, ndërsa mediana mbetet te vlera e zakonshme. Te `individualCount` mesatarja është 23.14 dhe mediana 2: shumica e numërimeve të njohura janë 1 ose 2, kurse bishti shkon deri në 10200 dhe skewness është 26.63. `individualCount_log1p` i afron qendrat, 1.51 kundrejt 1.10, por shpërndarja mbetet e anuar djathtas. Te `coordinateUncertaintyInMeters` mediana është 7071 dhe mesatarja 4905, pra mesatarja është më e ulët: 8,225 nga 14,643 vlerat e njohura janë pikërisht 7,071 m, vlerat e vogla e tërheqin mesataren poshtë, dhe disa vlera deri në 4226661 m e bëjnë skewness 102 pa e kaluar medianën. Pas `log1p` mediana mbetet më lart se mesatarja, 8.86 kundrejt 7.01. Te `elevation` mesatarja 924 është mbi medianën 665, sepse lartësitë malore e tërheqin mesataren; njihen vetëm 6,168 vlera. Te `year` mesatarja 2016 është para medianës 2020, sepse shumica e rreshtave janë të viteve të fundit dhe pak rreshta historikë, që nga 1826, e tërheqin mesataren mbrapa; e njëjta ndodh te `decade`. Te gjerësia dhe gjatësia gjeografike dy qendrat janë pothuajse të njëjta. Te kolonat 0/1 mediana është 0 ose 1 dhe mesatarja është vetëm përqindja e njëshave, jo një bisht matjesh.

## Skewness dhe kurtosis në kolonat e matjes

Tabela mbulon 13 kolonat jobinare të matjes, me vlerat nga përmbledhja numerike. U përjashtuan 34 kolonat 0/1. Për shembull, `basisOfRecord_Tjera` ka vetëm një vlerë 1 në 46,456 rreshta dhe kurtosis 46,456. Në një flamur binar, kjo vlerë pasqyron rrallësinë e kategorisë 1. [Statistikat numerike](eda_numerike.csv) · [Përzgjedhja e kolonave të matjes](eda_asimetria.csv)

Sipas rregullit për këtë analizë, |skewness| < 0.5 tregon simetri të përafërt, shenja tregon drejtimin e asimetrisë dhe |skewness| > 1 tregon anim të fortë. `kurt()` i pandas jep kurtosis-in e tepërt, me 0 si referencë për shpërndarjen normale. Vlerat pozitive tregojnë ndikim më të madh të skajeve në momentin e katërt. Vlerat negative tregojnë ndikim më të vogël të skajeve kundrejt së njëjtës referencë.

| Kolona | Skewness | Kurtosis e tepërt | Forma |
| --- | ---: | ---: | --- |
| `year` | -3.769 | 19.512 | Shumë e anuar majtas |
| `month` | 0.133 | -0.792 | Afërsisht simetrike |
| `day` | -0.107 | -1.264 | Afërsisht simetrike |
| `decimalLatitude` | -0.122 | 1.858 | Afërsisht simetrike |
| `decimalLongitude` | -0.755 | 0.596 | E anuar majtas |
| `coordinateUncertaintyInMeters` | 101.732 | 11,272.056 | Shumë e anuar djathtas |
| `elevation` | 1.389 | 0.816 | Shumë e anuar djathtas |
| `individualCount` | 26.630 | 766.393 | Shumë e anuar djathtas |
| `decade` | -3.367 | 15.649 | Shumë e anuar majtas |
| `n_issues` | 6.184 | 41.441 | Shumë e anuar djathtas |
| `iucn_rank` | 5.190 | 28.301 | Shumë e anuar djathtas |
| `individualCount_log1p` | 2.071 | 6.724 | Shumë e anuar djathtas |
| `coordinateUncertaintyInMeters_log1p` | -1.001 | -0.515 | Shumë e anuar majtas |

Te `coordinateUncertaintyInMeters`, pak rreze shumë të mëdha japin skewness 101.732 dhe kurtosis 11,272.056. Mesatarja prej 4,905 m mbetet nën medianën 7,071 m, sepse një pjesë e madhe e regjistrimeve përqendrohen te 7 071 m dhe vlerat e vogla e ulin mesataren. Te `individualCount`, numërimet e larta japin skewness 26.630 dhe kurtosis 766.393. Vlerat ekstreme ndikojnë në mesatare dhe devijim standard, ndaj pragu klasik |Z| > 3 lexohet si sinjal për shqyrtim kur shpërndarja është kaq e anuar. Në notebook-un 04, Z-score për numërimet u llogarit mbi `log1p`, ndërsa pasiguria u kontrollua në shkallën lineare. [Krahasimi me Z-score në 04](perjashtuesit_zscore.md)

Pas `log1p`, skewness-i i numërimeve bie në 2.071 dhe kurtosis-i në 6.724. Numërimet mbeten fort të anuara djathtas. Për pasigurinë, skewness kalon në -1.001 dhe kurtosis në -0.515. Kompresimi i rrezeve të mëdha nxjerr në pah bishtin e vlerave të vogla në shkallën logaritmike. [Shpërndarja e numërimeve](figures/06_normaliteti_individualCount_log1p.png) · [Shpërndarja e pasigurisë](figures/06_normaliteti_coordinateUncertaintyInMeters_log1p.png)

### Dokumentimi i detyrës

- **Input** — `reports/eda_numerike.csv` dhe përzgjedhja e kolonave jobinare nga `reports/eda_asimetria.csv`.
- **Çka u bë** — u klasifikua forma e 13 kolonave sipas skewness-it dhe u interpretua kurtosis-i i tepërt dhe ndikimi i transformimit.
- **Rreshta para / pas** — 46 456 / 46 456 në të dhënat burimore. 34 nga 47 kolona u përjashtuan sepse janë binare.
- **Pse u bë** — për të interpretuar bishtat e shpërndarjeve, flamujt e Z-score dhe efektin e shkallës logaritmike.
- **Output** — ky seksion. Skripti `python scripts/describe_eda_distributions.py` e riprodhon si Markdown.
- **Commit** — `Describe EDA distributions using skewness and kurtosis`.
