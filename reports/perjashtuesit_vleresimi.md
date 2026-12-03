# Vlerësimi i metodave dhe grafiku i anomalive

**Versioni:** 1.0
**Data:** 28.11.2026
**Statusi:** Pesë metodat multivariante u vlerësuan me 200 gabime të futura qëllimisht dhe me flamurin IQR. Kopja me gabime nuk ruhet. Asnjë vlerë nuk fshihet.

## Referencat

- **(a) 200 gabime të futura** (`random_state=42`) në një kopje të matricës (28,705 rreshta). Metodat ri-ekzekutohen mbi kopjen me të njëjtat parametra (standardizimi gjithashtu). Precision, Recall dhe F1 masin saktësinë e vërtetë.
- **(b) `iqr_individualCount`** nga `outlier_flags_v1.csv` mbi të dhënat origjinale. Precision, Recall dhe F1 masin vetëm pajtimin.
- Para vlerësimit u kontrollua që funksioni `run_methods` i riprodhon saktësisht flamujt e seksioneve 7–13.

| Lloji | Rreshta | Shembull |
|---|---|---|
| Koordinata të zhvendosura 65–130 km | 67 | 20 mbeten brenda kutisë së Kosovës, 47 dalin jashtë |
| `individualCount` × 100 | 67 | mediana bëhet 200 (ishte 2) |
| Viti 100–200 vjet më herët | 66 | vitet bëhen 1824–1922 |

## Tabela

| Metoda | Referenca | Precision | Recall | F1 |
|---|---|---|---|---|
| KNN (Euklidiane) | (a) 200 gabime të futura | 0.109 | 0.785 | 0.192 |
| KNN (Manhattan) | (a) 200 gabime të futura | 0.109 | 0.780 | 0.191 |
| LOF | (a) 200 gabime të futura | 0.128 | 0.410 | 0.195 |
| K-Means | (a) 200 gabime të futura | 0.114 | 0.790 | 0.199 |
| Isolation Forest | (a) 200 gabime të futura | 0.107 | 0.765 | 0.187 |
| KNN (Euklidiane) | (b) IQR i 20 nëntorit | 0.018 | 0.144 | 0.032 |
| KNN (Manhattan) | (b) IQR i 20 nëntorit | 0.017 | 0.139 | 0.031 |
| LOF | (b) IQR i 20 nëntorit | 0.064 | 0.178 | 0.094 |
| K-Means | (b) IQR i 20 nëntorit | 0.129 | 1.000 | 0.228 |
| Isolation Forest | (b) IQR i 20 nëntorit | 0.064 | 0.472 | 0.112 |

Përmbledhja e crosstab-eve:

| Metoda | Referenca | TP | FP | FN | TN | Të shënuara |
|---|---|---|---|---|---|---|
| KNN (Euklidiane) | (a) 200 gabime të futura | 157 | 1,279 | 43 | 27,226 | 1,436 |
| KNN (Manhattan) | (a) 200 gabime të futura | 156 | 1,280 | 44 | 27,225 | 1,436 |
| LOF | (a) 200 gabime të futura | 82 | 561 | 118 | 27,944 | 643 |
| K-Means | (a) 200 gabime të futura | 158 | 1,226 | 42 | 27,279 | 1,384 |
| Isolation Forest | (a) 200 gabime të futura | 153 | 1,283 | 47 | 27,222 | 1,436 |
| KNN (Euklidiane) | (b) IQR i 20 nëntorit | 26 | 1,410 | 154 | 27,115 | 1,436 |
| KNN (Manhattan) | (b) IQR i 20 nëntorit | 25 | 1,410 | 155 | 27,115 | 1,435 |
| LOF | (b) IQR i 20 nëntorit | 32 | 466 | 148 | 28,059 | 498 |
| K-Means | (b) IQR i 20 nëntorit | 180 | 1,218 | 0 | 27,307 | 1,398 |
| Isolation Forest | (b) IQR i 20 nëntorit | 85 | 1,251 | 95 | 27,274 | 1,336 |

## Crosstab (`pd.crosstab`) për secilën metodë

### (a) 200 gabime të futura

**KNN (Euklidiane)**

| E vërteta | Metoda: normal | Metoda: anomali |
|---|---|---|
| normal | 27,226 | 1,279 |
| anomali | 43 | 157 |

**KNN (Manhattan)**

| E vërteta | Metoda: normal | Metoda: anomali |
|---|---|---|
| normal | 27,225 | 1,280 |
| anomali | 44 | 156 |

**LOF**

| E vërteta | Metoda: normal | Metoda: anomali |
|---|---|---|
| normal | 27,944 | 561 |
| anomali | 118 | 82 |

**K-Means**

| E vërteta | Metoda: normal | Metoda: anomali |
|---|---|---|
| normal | 27,279 | 1,226 |
| anomali | 42 | 158 |

**Isolation Forest**

| E vërteta | Metoda: normal | Metoda: anomali |
|---|---|---|
| normal | 27,222 | 1,283 |
| anomali | 47 | 153 |

### (b) IQR i 20 nëntorit

**KNN (Euklidiane)**

| E vërteta | Metoda: normal | Metoda: anomali |
|---|---|---|
| normal | 27,115 | 1,410 |
| anomali | 154 | 26 |

**KNN (Manhattan)**

| E vërteta | Metoda: normal | Metoda: anomali |
|---|---|---|
| normal | 27,115 | 1,410 |
| anomali | 155 | 25 |

**LOF**

| E vërteta | Metoda: normal | Metoda: anomali |
|---|---|---|
| normal | 28,059 | 466 |
| anomali | 148 | 32 |

**K-Means**

| E vërteta | Metoda: normal | Metoda: anomali |
|---|---|---|
| normal | 27,307 | 1,218 |
| anomali | 0 | 180 |

**Isolation Forest**

| E vërteta | Metoda: normal | Metoda: anomali |
|---|---|---|
| normal | 27,274 | 1,251 |
| anomali | 95 | 85 |

## Sipas llojit të gabimit dhe sipas renditjes

| Metoda | Të shënuara | Precision maksimale | Recall: koordinata | Recall: numri | Recall: viti | AP | Precision në 200 më të veçuarit |
|---|---|---|---|---|---|---|---|
| KNN (Euklidiane) | 1,436 | 0.139 | 1.00 | 0.36 | 1.00 | 0.562 | 0.590 |
| KNN (Manhattan) | 1,436 | 0.139 | 1.00 | 0.34 | 1.00 | 0.573 | 0.605 |
| LOF | 643 | 0.311 | 0.91 | 0.31 | 0.00 | 0.141 | 0.255 |
| K-Means | 1,384 | 0.145 | 0.97 | 0.60 | 0.80 | 0.309 | 0.315 |
| Isolation Forest | 1,436 | 0.139 | 0.87 | 0.43 | 1.00 | 0.296 | 0.420 |

## classification_report, referenca (a)

**KNN (Euklidiane)**

```
              precision    recall  f1-score   support

      normal      0.998     0.955     0.976     28505
     anomali      0.109     0.785     0.192       200

    accuracy                          0.954     28705
   macro avg      0.554     0.870     0.584     28705
weighted avg      0.992     0.954     0.971     28705
```

**KNN (Manhattan)**

```
              precision    recall  f1-score   support

      normal      0.998     0.955     0.976     28505
     anomali      0.109     0.780     0.191       200

    accuracy                          0.954     28705
   macro avg      0.554     0.868     0.583     28705
weighted avg      0.992     0.954     0.971     28705
```

**LOF**

```
              precision    recall  f1-score   support

      normal      0.996     0.980     0.988     28505
     anomali      0.128     0.410     0.195       200

    accuracy                          0.976     28705
   macro avg      0.562     0.695     0.591     28705
weighted avg      0.990     0.976     0.982     28705
```

**K-Means**

```
              precision    recall  f1-score   support

      normal      0.998     0.957     0.977     28505
     anomali      0.114     0.790     0.199       200

    accuracy                          0.956     28705
   macro avg      0.556     0.873     0.588     28705
weighted avg      0.992     0.956     0.972     28705
```

**Isolation Forest**

```
              precision    recall  f1-score   support

      normal      0.998     0.955     0.976     28505
     anomali      0.107     0.765     0.187       200

    accuracy                          0.954     28705
   macro avg      0.552     0.860     0.582     28705
weighted avg      0.992     0.954     0.971     28705
```

## Grafiku i anomalive

![Anomalitë e metodave](figures/04_anomalite_scatter.png)

## Vendimi dhe arsyetimi

| Vendimi | Arsyetimi |
|---|---|
| Referenca (a) mat saktësinë, (b) vetëm pajtimin | Te (a) dihet cilat 200 rreshta janë gabime. Te (b) IQR shënon numra ekstremë, që shpesh janë tufa reale (27 nëntor); një Recall i ulët kundrejt IQR do të thotë vetëm që metoda shikon diçka tjetër, jo që gabon. |
| Për gabimet e futura, renditja më e mirë: KNN (Manhattan) (AP 0.573) | AP: KNN (Manhattan) 0.573, KNN (Euklidiane) 0.562, K-Means 0.309, Isolation Forest 0.296, LOF 0.141. F1 me pragjet e zgjedhura: KNN (Euklidiane) 0.192, KNN (Manhattan) 0.191, LOF 0.195, K-Means 0.199, Isolation Forest 0.187. |
| Precision e ulët është pasojë e pragut, jo e metodës | Me pragun P95 (KNN, K-Means, Isolation Forest) shënohen 1,384–1,436 rreshta për 200 gabime, prandaj Precision nuk mund të kalojë 0.139–0.145 edhe për një metodë të përsosur (LOF: 0.311). Rreshtat e tjerë të shënuar nuk janë domosdo „gabime false”: janë vlerat më të rralla të të dhënave reale (p.sh. regjistrimet para 1990). |
| Llojet e gabimeve kapen ndryshe | Recall sipas llojit (koordinata / numri / viti): KNN (Euklidiane) 1.00 / 0.36 / 1.00; KNN (Manhattan) 1.00 / 0.34 / 1.00; LOF 0.91 / 0.31 / 0.00; K-Means 0.97 / 0.60 / 0.80; Isolation Forest 0.87 / 0.43 / 1.00. LOF nuk gjen asnjë gabim te viti: 66 rreshtat me vit të zhvendosur janë më shumë se n = 35 dhe 84% e fqinjëve të tyre janë gabime të tjera të vitit, prandaj dendësia krahasohet brenda grupit (LOF maks 1.20 < 1.5). 23 gabime nuk i gjen asnjë metodë; të gjitha janë te numri, ku vlera origjinale ishte 1–2 dhe pas × 100 mbetet brenda vlerave reale. |
| Asnjë metodë e vetme nuk mjafton; propozim për rregullën e konsensusit të Delizës: një metodë globale, një lokale dhe IQR-ja | Kundrejt IQR (b): K-Means i kap 100% e 180 rreshtave IQR, sepse distanca nga centroidi rritet me numrin; KNN dhe LOF vetëm 14%–18%, sepse numrat e mëdhenj kanë fqinjë të ngjashëm. IQR-ja shikon vetëm `individualCount` dhe nuk sheh gabimet e vitit dhe të vendndodhjes, që te (a) i kapin KNN dhe K-Means. |

## Dokumentimi i detyrës

- **Input:** matrica e standardizuar e 23 nëntorit (28,705 rreshta); flamujt e seksioneve 7–13; `iqr_individualCount` nga `processed/outlier_flags_v1.csv`.
- **Çka u bë:** 200 gabime të futura në një kopje (koordinata 65–130 km, numri × 100, viti 100–200 vjet më herët); KNN (L2, L1), LOF, K-Means dhe Isolation Forest u ri-ekzekutuan; `pd.crosstab`, Precision, Recall, F1, `classification_report`, AP dhe Precision në 200 për secilën metodë dhe referencë; scatter i anomalive.
- **Rreshta para / pas:** 46,456 / 46,456. Kopja me gabime përdoret vetëm në memorie. Asnjë vlerë nuk u fshi ose u ndryshua.
- **Pse u bë:** Pa etiketa të vërteta, gabimet e futura janë mënyra e vetme për të matur sa mirë i gjen një metodë gabimet; IQR tregon sa pajtohen metodat me njëra-tjetrën.
- **Output:** tabela Metoda | Referenca | Precision | Recall | F1, crosstab për secilën metodë te `reports/perjashtuesit_vleresimi.md`; `reports/figures/04_anomalite_scatter.png`; seksioni 16 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: vlerësimi i metodave`.
- **Decision + Rationale:** shih seksionin "Vendimi dhe arsyetimi".
