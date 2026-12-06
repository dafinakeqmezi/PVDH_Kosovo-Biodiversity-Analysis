# Ndikimi i përjashtuesve në statistika

**Versioni:** 1.0
**Data:** 29.11.2026
**Statusi:** Provë e ndjeshmërisë në memorie. Asnjë vlerë nuk fshihet; `biodiversity_features.csv` dhe flamujt nuk ndryshojnë.

## Skenarët

- **Të gjitha:** të gjitha vlerat që nuk mungojnë.
- **Pa IQR e kolonës:** pa rreshtat me flamurin IQR të 20 nëntorit te ajo kolonë (te `year` nuk zbatohet).
- **Pa asnjë flamur:** pa 5,463 rreshtat me `n_metoda` ≥ 1 te `processed/outlier_flags_v2.csv`.

| Kolona | Vlera | Të hequra (IQR e kolonës) | Të hequra (asnjë flamur) |
|---|---|---|---|
| `individualCount` | 28,869 | 180 | 4,490 |
| `elevation` | 6,168 | 4 | 1,715 |
| `coordinateUncertaintyInMeters` | 14,643 | 54 | 1,415 |
| `year` | 44,188 | — | 5,447 |

## Tabela e ndjeshmërisë

| Kolona | Statistika | Lloji | Të gjitha | Pa IQR e kolonës | Ndryshimi (IQR) | Pa asnjë flamur | Ndryshimi (flamur) |
|---|---|---|---|---|---|---|---|
| `individualCount` | Mesatarja | klasike | 23.14 | 7.59 | -67.2% | 3.77 | -83.7% |
| `individualCount` | Devijimi standard | klasike | 323.95 | 18.95 | -94.1% | 4.31 | -98.7% |
| `individualCount` | Mediana | robuste | 2.00 | 2.00 | +0.0% | 2.00 | +0.0% |
| `individualCount` | MAD (× 1.4826) | robuste | 1.48 | 1.48 | +0.0% | 1.48 | +0.0% |
| `individualCount` | IQR (Q3 − Q1) | robuste | 5.00 | 5.00 | +0.0% | 4.00 | -20.0% |
| `elevation` | Mesatarja | klasike | 924.3 | 923.0 | -0.1% | 689.0 | -25.5% |
| `elevation` | Devijimi standard | klasike | 569.8 | 567.8 | -0.3% | 268.2 | -52.9% |
| `elevation` | Mediana | robuste | 665.1 | 665.0 | -0.0% | 588.0 | -11.6% |
| `elevation` | MAD (× 1.4826) | robuste | 273.0 | 272.8 | -0.1% | 158.6 | -41.9% |
| `elevation` | IQR (Q3 − Q1) | robuste | 566.6 | 562.0 | -0.8% | 295.0 | -47.9% |
| `coordinateUncertaintyInMeters` | Mesatarja | klasike | 4,905 | 4,340 | -11.5% | 4,330 | -11.7% |
| `coordinateUncertaintyInMeters` | Devijimi standard | klasike | 37,305 | 3,368 | -91.0% | 3,342 | -91.0% |
| `coordinateUncertaintyInMeters` | Mediana | robuste | 7,071 | 7,071 | +0.0% | 7,071 | +0.0% |
| `coordinateUncertaintyInMeters` | MAD (× 1.4826) | robuste | 0 | 0 | — (vlera 0) | 0 | — (vlera 0) |
| `coordinateUncertaintyInMeters` | IQR (Q3 − Q1) | robuste | 6,821 | 6,821 | +0.0% | 6,821 | +0.0% |
| `year` | Mesatarja | klasike | 2,015.8 | — | — | 2,015.8 | +0.02 vjet |
| `year` | Devijimi standard | klasike | 14.2 | — | — | 14.1 | -0.7% |
| `year` | Mediana | robuste | 2,020.0 | — | — | 2,020.0 | +0.00 vjet |
| `year` | MAD (× 1.4826) | robuste | 3.0 | — | — | 3.0 | +0.0% |
| `year` | IQR (Q3 − Q1) | robuste | 4.0 | — | — | 4.0 | +0.0% |

Të gjitha vlerat janë edhe te `reports/04_ndjeshmeria.csv`.

## Korrelacionet

| Çifti | n (të gjitha) | Pearson: të gjitha | Pearson: pa iqr | Pearson: pa asnjë flamur | Spearman: të gjitha | Spearman: pa iqr | Spearman: pa asnjë flamur |
|---|---|---|---|---|---|---|---|
| `individualCount` × `elevation` | 2,163 | -0.062 | -0.062 | -0.068 | +0.005 | +0.005 | -0.150 |
| `individualCount` × `coordinateUncertaintyInMeters` | 3,374 | -0.013 | +0.056 | -0.038 | +0.125 | +0.126 | +0.066 |
| `individualCount` × `year` | 28,705 | +0.001 | +0.004 | -0.079 | -0.118 | -0.118 | -0.133 |
| `elevation` × `coordinateUncertaintyInMeters` | 4,979 | -0.029 | -0.017 | +0.006 | +0.018 | +0.022 | +0.031 |
| `elevation` × `year` | 5,892 | -0.169 | -0.156 | -0.244 | -0.061 | -0.059 | +0.064 |
| `coordinateUncertaintyInMeters` × `year` | 13,795 | -0.033 | -0.464 | -0.512 | -0.583 | -0.593 | -0.624 |

Ndryshimi kundrejt skenarit "Të gjitha":

| Skenari | |Δ Pearson| maks | |Δ Spearman| maks | |Δ Pearson| mesatare | |Δ Spearman| mesatare |
|---|---|---|---|---|
| Pa IQR | 0.431 | 0.010 | 0.088 | 0.003 |
| Pa asnjë flamur | 0.480 | 0.155 | 0.117 | 0.068 |

Të gjitha vlerat janë edhe te `reports/04_ndjeshmeria_korrelacioni.csv`.

## Interpretimi

- **Më shumë ndryshon devijimi standard i `individualCount`:** 323.95 me të gjitha vlerat, 18.95 pa vlerat IQR (-94.1%) dhe 4.31 pa asnjë flamur (-98.7%).
- **Kur hiqen vetëm vlerat ekstreme të kolonës (IQR), lëvizin vetëm statistikat klasike.** `individualCount`: hiqen 180 nga 28,869 vlera (0.6%), mesatarja ndryshon -67.2% dhe std -94.1%, kurse mediana +0.0%, MAD +0.0% dhe IQR +0.0%. `coordinateUncertaintyInMeters`: hiqen 54 vlera, std ndryshon -91.0% (maksimumi ishte 4,226,661 m), mediana +0.0% dhe IQR +0.0%. `elevation`: hiqen 4 vlera dhe asnjë statistikë nuk lëviz më shumë se 0.8%. Gjithsej, ndryshimi maksimal në këtë skenar është 94.1% te statistikat klasike dhe 0.8% te ato robuste.
- **Skenari pa asnjë flamur heq shumë më tepër vlera** (`individualCount` 4,490, `elevation` 1,715, `coordinateUncertaintyInMeters` 1,415), edhe rreshta që nuk janë ekstremë te ajo kolonë. Te `elevation` 948 nga 1,715 vlerat e hequra kanë flamurin Mz, me lartësi 1,626–3,050 m (mediana 2,072 m). Ato janë 15% e vlerave të lartësisë, pra një nëngrup real i vendeve malore, jo pak pika. Prandaj këtu lëvizin edhe mediana (-11.6%), MAD (-41.9%) dhe IQR (-47.9%): statistikat robuste mbrohen nga pak vlera ekstreme, jo nga heqja e një pjese të madhe të shpërndarjes.
- **MAD e `coordinateUncertaintyInMeters` është 0**, sepse 56% e vlerave janë 7,071 m (ka gjasë qendra e një katrori 10×10 km). Për këtë kolonë masë robuste e shpërndarjes është IQR (6,821 m), që nuk ndryshon në asnjë skenar.
- **`year`:** flamujt heqin vetëm 215 nga 3,532 regjistrimet para 1990, sepse shumica nuk kanë `individualCount` dhe nuk hyjnë në matricën multivariante. Prandaj mesatarja lëviz +0.02 vjet dhe std -0.7%. Std e vitit vjen pothuaj e gjitha nga këto regjistrime: pa të gjitha vitet para 1990, std bie nga 14.2 në 5.5, kurse MAD mbetet 3.0.
- **Pearson ndryshon shumë më tepër se Spearman.** Pa vlerat IQR, Pearson ndryshon deri në 0.431 (`coordinateUncertaintyInMeters × year`: -0.033 → -0.464), kurse Spearman deri në 0.010. Spearman e tregon lidhjen negative mes vitit dhe pasigurisë së koordinatave (-0.583: regjistrimet e reja janë më të sakta) edhe me përjashtuesit; Pearson e fsheh derisa të hiqen 54 vlerat ekstreme. Te skenari pa asnjë flamur ndryshon edhe Spearman (deri në 0.155, `individualCount × elevation`), sepse hiqet një nënmostër e madhe.

**Përfundimi.** Mesatarja, devijimi standard dhe Pearson varen nga pak vlera ekstreme: heqja e 180 numrave të mëdhenj e ul std-në e `individualCount` me 94%, dhe heqja e 54 pasigurive ekstreme e ndryshon Pearson-in e `coordinateUncertaintyInMeters × year` me 0.43. Mediana, MAD, IQR dhe Spearman nuk lëvizin më shumë se 0.8% (Spearman 0.010) në të njëjtin skenar. Shumica e përjashtuesve janë vlera reale (tufa zogjsh, vende malore, regjistrime historike) dhe mbeten në të dhëna, prandaj në raport dhe në EDA rekomandohet të jepen mediana me IQR (MAD nuk vlen te `coordinateUncertaintyInMeters`) dhe Spearman. Kur jepen mesatarja ose std, duhet të shënohet që varen nga skajet. Heqja e të gjithë rreshtave me flamur nuk është zgjidhje: ndryshon edhe statistikat robuste, sepse heq nëngrupe të tëra reale si lartësitë mbi 1,626 m.

## Mesatarja e prerë dhe AAD (Ligjërata IX)

Mesatarja e prerë (`scipy.stats.trim_mean`) heq 5% ose 10% të vlerave nga secili skaj. AAD është mesatarja e |x − x̄|, kurse MeanAD mesatarja e |x − mediana|. Këtu MAD jepet pa faktorin 1.4826.

| Kolona | Skenari | Mesatarja | Mesatarja e prerë 5% | Mesatarja e prerë 10% | Mediana | Devijimi standard | AAD | MeanAD | MAD | IQR |
|---|---|---|---|---|---|---|---|---|---|---|
| `individualCount` | Të gjitha | 23.14 | 4.59 | 3.63 | 2.00 | 323.95 | 35.82 | 21.90 | 1.00 | 5.00 |
| `individualCount` | Pa IQR e kolonës | 7.59 | 4.41 | 3.54 | 2.00 | 18.95 | 8.50 | 6.36 | 1.00 | 5.00 |
| `individualCount` | Pa asnjë flamur | 3.77 | 3.15 | 2.76 | 2.00 | 4.31 | 3.05 | 2.58 | 1.00 | 4.00 |
| `elevation` | Të gjitha | 924.3 | 870.3 | 818.6 | 665.1 | 569.8 | 447.3 | 400.2 | 184.1 | 566.6 |
| `elevation` | Pa IQR e kolonës | 923.0 | 869.3 | 817.8 | 665.0 | 567.8 | 445.9 | 399.0 | 184.0 | 562.0 |
| `elevation` | Pa asnjë flamur | 689.0 | 661.0 | 641.0 | 588.0 | 268.2 | 207.3 | 187.8 | 107.0 | 295.0 |
| `coordinateUncertaintyInMeters` | Të gjitha | 4,905 | 4,405 | 4,513 | 7,071 | 37,305 | 3,683 | 3,340 | 0 | 6,821 |
| `coordinateUncertaintyInMeters` | Pa IQR e kolonës | 4,340 | 4,394 | 4,500 | 7,071 | 3,368 | 3,231 | 2,795 | 0 | 6,821 |
| `coordinateUncertaintyInMeters` | Pa asnjë flamur | 4,330 | 4,389 | 4,495 | 7,071 | 3,342 | 3,220 | 2,793 | 0 | 6,821 |
| `year` | Të gjitha | 2,015.8 | 2,017.9 | 2,019.2 | 2,020.0 | 14.2 | 8.4 | 6.5 | 2.0 | 4.0 |
| `year` | Pa asnjë flamur | 2,015.8 | 2,017.9 | 2,019.3 | 2,020.0 | 14.1 | 8.4 | 6.5 | 2.0 | 4.0 |

Ndryshimi kur hiqen vlerat IQR të kolonës:

| Statistika | `individualCount` | `elevation` | `coordinateUncertaintyInMeters` |
|---|---|---|---|
| Mesatarja | -67.2% | -0.1% | -11.5% |
| Mesatarja e prerë 5% | -3.9% | -0.1% | -0.3% |
| Mesatarja e prerë 10% | -2.5% | -0.1% | -0.3% |
| Mediana | +0.0% | -0.0% | +0.0% |
| Devijimi standard | -94.1% | -0.3% | -91.0% |
| AAD | -76.3% | -0.3% | -12.3% |
| MeanAD | -71.0% | -0.3% | -16.3% |
| MAD | +0.0% | -0.1% | — (vlera 0) |
| IQR | +0.0% | -0.8% | +0.0% |

- **Mesatarja e prerë bie mes medianës dhe mesatares te shpërndarjet e anuara nga një anë.** Te `individualCount` (skewness 26.63): mediana 2.00, mesatarja e prerë 10% 3.63, 5% 4.59 dhe mesatarja 23.14. Prerja 5% heq 1,443 vlera nga secili skaj, pra edhe tufat e mëdha që e tërheqin mesataren lart; nga skaji i poshtëm hiqen vetëm vlera 1, afër medianës. Sa më e madhe prerja, aq më afër medianës: mediana është mesatarja e prerë 50%. E njëjta renditje del te `elevation` (665.1 < 818.6 < 870.3 < 924.3) dhe, në anën tjetër, te `year`, që është i anuar majtas (2,015.8 < 2,017.9 < 2,019.2 < 2,020.0).
- **Te `coordinateUncertaintyInMeters` rregulla nuk vlen.** Mesatarja (4,905 m) është nën medianë (7,071 m), edhe pse maksimumi është 4,226,661 m: 56% e vlerave janë 7,071 m dhe 42% janë më të vogla. Prerja heq vlerat shumë të mëdha që e ngrinin mesataren, prandaj mesatarja e prerë (4,405 dhe 4,513 m) bie edhe më larg medianës. Shpërndarja ka dy grupe vlerash, dhe asnjë mesatare nuk e përshkruan mirë.
- **AAD ≤ devijimi standard gjithmonë.** Mesatarja e katrorëve nuk është kurrë më e vogël se katrori i mesatares (pabarazia e Jensen-it), prandaj mesatarja e |x − x̄| ≤ rrënja e mesatares së (x − x̄)². Std i ngre devijimet në katror dhe u jep më shumë peshë vlerave të largëta; AAD i mbledh ashtu siç janë. Te shpërndarja normale AAD / std = 0.80; këtu del 0.11 te `individualCount`, 0.79 te `elevation`, 0.10 te `coordinateUncertaintyInMeters`, 0.59 te `year`. Sa më i vogël raporti, aq më shumë std vjen nga pak vlera ekstreme. MeanAD ≤ AAD, sepse mediana e minimizon shumën e devijimeve absolute.
- **AAD nuk është robuste.** Pa 180 vlerat IQR të `individualCount`, AAD ndryshon -76.3% dhe std -94.1%, kurse mesatarja e prerë 5% -3.9%, 10% -2.5% dhe MAD +0.0%. Te `coordinateUncertaintyInMeters` MAD është 0, kurse AAD (3,683 m) dhe MeanAD (3,340 m) nuk janë: përdorin të gjitha vlerat, jo vetëm renditjen. Prandaj seksioni 4 e përdor MeanAD kur MAD = 0.
- **Përfundimi:** mesatarja e prerë është masë e qendrës mes mesatares dhe medianës: mbrohet nga pak vlera ekstreme, por i përdor më shumë vlera se mediana. AAD është më pak e ndjeshme se std, por jo robuste. Rekomandimi i seksionit mbetet: mediana me IQR; mesatarja e prerë 10% mund të jepet krahas saj te `individualCount`.

## Dokumentimi i detyrës

- **Input:** `processed/biodiversity_features.csv` (46,456 rreshta), kolonat `individualCount`, `elevation`, `coordinateUncertaintyInMeters` dhe `year`; flamujt nga `processed/outlier_flags_v2.csv`.
- **Çka u bë:** mesatarja, devijimi standard, mediana, MAD (× 1.4826) dhe IQR për çdo kolonë, si dhe Pearson dhe Spearman për 6 çiftet, në tre skenarë: të gjitha, pa flamurin IQR të kolonës dhe pa asnjë rresht me flamur.
- **Rreshta para / pas:** 46,456 / 46,456. Rreshtat hiqen vetëm në kopjet e llogaritjes. Asnjë vlerë nuk u fshi ose u ndryshua.
- **Pse u bë:** Për të treguar sa varen statistikat përmbledhëse nga përjashtuesit, dhe cilat statistika duhen raportuar kur përjashtuesit mbahen si vlera reale.
- **Output:** tabela e ndjeshmërisë dhe paragrafi te `reports/perjashtuesit_ndjeshmeria.md`; `reports/04_ndjeshmeria.csv`, `reports/04_ndjeshmeria_korrelacioni.csv`; seksioni 17 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: ndikimi i përjashtuesve në statistika`.

## Dokumentimi i detyrës (mesatarja e prerë dhe AAD)

- **Input:** të njëjtat kolona dhe skenarë si më lart.
- **Çka u bë:** `scipy.stats.trim_mean` me 0.05 dhe 0.10; AAD dhe MeanAD me NumPy; krahasimi me mesataren, medianën, std, MAD dhe IQR në tre skenarët.
- **Rreshta para / pas:** 46,456 / 46,456. Asnjë vlerë nuk u fshi ose u ndryshua.
- **Pse u bë:** Mesatarja e prerë dhe AAD janë statistikat përmbledhëse të Ligjëratës IX që mungonin te krahasimi i statistikave klasike me ato robuste.
- **Output:** kolonat e reja Mesatarja e prerë 5% | 10% | AAD | MeanAD te tabela e këtij raporti dhe paragrafi; nënseksioni 17.4 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: mesatarja e prerë dhe AAD`.
