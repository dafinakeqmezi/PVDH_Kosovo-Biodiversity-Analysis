# One-class SVM

**Versioni:** 1.0
**Data:** 06.12.2026 (detyra e 26 nëntorit)
**Statusi:** One-class SVM u ekzekutua mbi matricën e KNN me `nu` = 0.01, 0.05 dhe 0.10, u krahasua me KNN, K-Means, Isolation Forest dhe LOF dhe u vlerësua me gabimet e futura. Asnjë vlerë nuk fshihet dhe nuk shtohet flamur.

## Metoda

- Matrica e 23 nëntorit: `log1p(individualCount)`, gjerësia, gjatësia dhe viti, të standardizuara, 28,705 rreshta.
- `OneClassSVM(kernel='rbf', gamma='scale', nu=...)`: mëson një kufi rreth pjesës më të dendur të të dhënave; pikat jashtë kufirit janë anomali. `nu` cakton afërsisht pjesën e pikave jashtë kufirit, si `contamination` te Isolation Forest.
- Vlerësimi: e njëjta kopje me 200 gabime të futura dhe i njëjti flamur IQR si te seksioni 16.

## Tabela sipas nu

| nu | n anomali | % | Mbivendosja me KNN (nga 1,436) | Mbivendosja me K-Means (nga 1,398) | Mbivendosja me Isolation Forest (nga 1,336) | Mbivendosja me LOF (nga 498) |
|---|---|---|---|---|---|---|
| 0.01 | 311 | 1.1% | 189 | 220 | 243 | 95 |
| 0.05 (zgjedhja) | 1,437 | 5.0% | 558 | 854 | 922 | 200 |
| 0.10 | 3,046 | 10.6% | 815 | 1,247 | 1,191 | 269 |

## Krahasimi me metodat e seksionit 13

| Metoda | n anomali | % | Me flamur univariat te individualCount (nga 2,129) | Me ndonjë flamur v1 | Para 1990 (nga 152) | individualCount ≥ 100 | Distanca KNN 0 |
|---|---|---|---|---|---|---|---|
| Isolation Forest | 1,336 | 4.7% | 333 | 358 | 152 | 10% | 333 |
| LOF (n = 35) | 498 | 1.7% | 157 | 173 | 28 | 16% | 0 |
| KNN | 1,436 | 5.0% | 274 | 309 | 65 | 6% | 0 |
| K-Means | 1,398 | 4.9% | 396 | 416 | 152 | 18% | 561 |
| One-class SVM (nu = 0.05) | 1,437 | 5.0% | 370 | 403 | 152 | 13% | 337 |

Jaccard me flamujt e tjerë (rreshtat e matricës):

| Jaccard | Isolation Forest | LOF (n = 35) | KNN | K-Means | Univariat (individualCount) |
|---|---|---|---|---|---|
| One-class SVM (nu = 0.05) | 0.50 | 0.12 | 0.24 | 0.43 | 0.12 |

## Vlerësimi (Precision, Recall, F1)

| Metoda | Referenca | Precision | Recall | F1 |
|---|---|---|---|---|
| KNN (Euklidiane) | (a) 200 gabime të futura | 0.109 | 0.785 | 0.192 |
| KNN (Manhattan) | (a) 200 gabime të futura | 0.109 | 0.780 | 0.191 |
| LOF | (a) 200 gabime të futura | 0.128 | 0.410 | 0.195 |
| K-Means | (a) 200 gabime të futura | 0.114 | 0.790 | 0.199 |
| Isolation Forest | (a) 200 gabime të futura | 0.107 | 0.765 | 0.187 |
| One-class SVM | (a) 200 gabime të futura | 0.116 | 0.840 | 0.204 |
| KNN (Euklidiane) | (b) IQR i 20 nëntorit | 0.018 | 0.144 | 0.032 |
| KNN (Manhattan) | (b) IQR i 20 nëntorit | 0.017 | 0.139 | 0.031 |
| LOF | (b) IQR i 20 nëntorit | 0.064 | 0.178 | 0.094 |
| K-Means | (b) IQR i 20 nëntorit | 0.129 | 1.000 | 0.228 |
| Isolation Forest | (b) IQR i 20 nëntorit | 0.064 | 0.472 | 0.112 |
| One-class SVM | (b) IQR i 20 nëntorit | 0.077 | 0.617 | 0.137 |

Sipas llojit të gabimit dhe sipas renditjes:

| Metoda | Të shënuara | Precision maksimale | Recall: koordinata | Recall: numri | Recall: viti | AP | Precision në 200 më të veçuarit |
|---|---|---|---|---|---|---|---|
| KNN (Euklidiane) | 1,436 | 0.139 | 1.00 | 0.36 | 1.00 | 0.562 | 0.590 |
| KNN (Manhattan) | 1,436 | 0.139 | 1.00 | 0.34 | 1.00 | 0.573 | 0.605 |
| LOF | 643 | 0.311 | 0.91 | 0.31 | 0.00 | 0.141 | 0.255 |
| K-Means | 1,384 | 0.145 | 0.97 | 0.60 | 0.80 | 0.309 | 0.315 |
| Isolation Forest | 1,436 | 0.139 | 0.87 | 0.43 | 1.00 | 0.296 | 0.420 |
| One-class SVM | 1,447 | 0.138 | 1.00 | 0.52 | 1.00 | 0.563 | 0.585 |

Crosstab (`pd.crosstab`) i one-class SVM:

**(a) 200 gabime të futura**

| E vërteta | Metoda: normal | Metoda: anomali |
|---|---|---|
| normal | 27,226 | 1,279 |
| anomali | 32 | 168 |

**(b) IQR i 20 nëntorit**

| E vërteta | Metoda: normal | Metoda: anomali |
|---|---|---|
| normal | 27,199 | 1,326 |
| anomali | 69 | 111 |

`classification_report`, referenca (a):

```
              precision    recall  f1-score   support

      normal      0.999     0.955     0.976     28505
     anomali      0.116     0.840     0.204       200

    accuracy                          0.954     28705
   macro avg      0.557     0.898     0.590     28705
weighted avg      0.993     0.954     0.971     28705
```

## Vendimi dhe arsyetimi

| Vendimi | Arsyetimi |
|---|---|
| `nu = 0.05`, kernel RBF, `gamma='scale'` | `nu` = 0.05 është e njëjta pjesë si `contamination` e Isolation Forest dhe pragu P95, që metodat të krahasohen me numër të ngjashëm rreshtash (1,437). Me 0.01 shënohen 311 rreshta (1.1%) dhe me 0.10 3,046 (10.6%): si te pragjet e tjera, numri caktohet nga parametri, jo nga të dhënat. `gamma='scale'` është 0.25 për 4 veti të standardizuara. |
| One-class SVM sillet si metodë globale | Mbivendosja është më e madhe me Isolation Forest (922 nga 1,336) dhe K-Means (854 nga 1,398) se me KNN (558 nga 1,436) dhe LOF (200 nga 498). Jaccard: Isolation Forest 0.50, K-Means 0.43, KNN 0.24, LOF 0.12. Shënon të 152 regjistrimet para 1990, si Isolation Forest dhe K-Means: kufiri mbyll masën kryesore të të dhënave dhe lë jashtë gjithçka larg saj. |
| Te gabimet e futura është e krahasueshme me KNN | Referenca (a): Precision 0.116, Recall 0.840 dhe F1 0.204, më i larti nga 6 metodat. AP 0.563, i dyti pas KNN (Manhattan) (0.573). Recall sipas llojit (koordinata / numri / viti): 1.00 / 0.52 / 1.00: i gjen të gjitha gabimet e koordinatave dhe të vitit, si KNN, dhe më shumë gabime të numrit (0.52 kundrejt 0.36). Nga 23 gabimet te numri që nuk i gjejnë pesë metodat, one-class SVM gjen 2. Dallimet janë të vogla: me rreth 5% të rreshtave të shënuar, Precision nuk mund të kalojë 0.138. Kundrejt IQR (b): Recall 0.617, pas K-Means (1.000). |
| Mbetet kontroll; nuk shtohet flamur te v2 | `outlier_flags_v2.csv` nuk ndryshon pas checkpoint-it, dhe mënjanimi (05) është bërë mbi ata flamuj. 82% e rreshtave që shënon one-class SVM kanë tashmë së paku një nga katër flamujt multivariantë; 253 i shënon vetëm ajo. Me rezultatin e referencës (a), one-class SVM do të ishte kandidate për një version të ardhshëm të flamujve. |

## Dokumentimi i detyrës

- **Input:** matrica e standardizuar e 23 nëntorit (28,705 rreshta); flamujt `knn_outlier`, `kmeans_outlier`, `if_outlier` dhe `lof_outlier`; kopja me 200 gabime të futura dhe `iqr_individualCount` nga seksioni 16.
- **Çka u bë:** `OneClassSVM` me `nu` = 0.01, 0.05 dhe 0.10; mbivendosja dhe Jaccard me katër metodat; rreshti i one-class SVM te tabela e krahasimit të seksionit 13; Precision, Recall, F1, crosstab, `classification_report`, AP dhe Recall sipas llojit te vlerësimi i seksionit 16.
- **Rreshta para / pas:** 46,456 / 46,456. Asnjë vlerë nuk u fshi ose u ndryshua; `outlier_flags_v2.csv` nuk ndryshoi.
- **Pse u bë:** One-class SVM është metoda e Ligjëratës VII që mëson një kufi rreth të dhënave normale. Krahasimi tregon nëse gjen diçka që metodat e tjera nuk e gjejnë.
- **Output:** tabela nu | n anomali | % | Mbivendosja me KNN, K-Means, IF, LOF dhe rreshti i one-class SVM te vlerësimi (Precision, Recall, F1) te `reports/perjashtuesit_ocsvm.md`; nënseksionet 13.6 dhe 16.8 të `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: one-class SVM`.
- **Decision + Rationale:** shih seksionin "Vendimi dhe arsyetimi".
