# Vlerësimi i pikave të reja (novelty)

**Versioni:** 1.0
**Data:** 06.12.2026 (detyra e 26 nëntorit)
**Statusi:** LOF me `novelty=True`, Isolation Forest dhe one-class SVM u trajnuan mbi regjistrimet deri më 2020 dhe vlerësuan regjistrimet nga 2021. Asnjë vlerë nuk fshihet dhe nuk shtohet flamur.

## Tri variantet e problemit (Ligjërata VI)

1. Gjej anomalitë në një dataset: seksionet 3–13 të `notebooks/04_perjashtuesit.ipynb`.
2. Gjej n rastet me rezultatin më të lartë: 20 rastet me `n_metoda` më të lartë (seksioni 14).
3. Mëso nga të dhëna kryesisht normale dhe vlerëso nëse një pikë e re është anomali: ky raport.

## Metoda

- Matrica e 23 nëntorit pa `year`: `log1p(individualCount)`, gjerësia dhe gjatësia gjeografike.
- Trajnimi: 13,258 rreshta me vit ≤ 2020. Testi: 15,447 rreshta me vit ≥ 2021. `StandardScaler` mësohet vetëm nga trajnimi.
- `LocalOutlierFactor(n_neighbors=35, novelty=True)` mbi 2,362 kombinimet unike të trajnimit, LOF > 1.5.
- `IsolationForest(n_estimators=200, contamination=0.05, random_state=42)` dhe `OneClassSVM(kernel='rbf', gamma='scale', nu=0.05)` mbi rreshtat e trajnimit.

## Tabela

| Metoda | Rreshta trajnimi | Rreshta testi | n anomali | % |
|---|---|---|---|---|
| LOF (`novelty=True`) | 13,258 (2,362 kombinime unike) | 15,447 | 1,491 | 9.7% |
| Isolation Forest | 13,258 | 15,447 | 941 | 6.1% |
| One-class SVM | 13,258 | 15,447 | 1,265 | 8.2% |

Me dhe pa `year` në matricë:

| Metoda | Pa `year` (mbahet) | Me `year` |
|---|---|---|
| LOF (`novelty=True`) | 1,491 (9.7%) | 2,866 (18.6%) |
| Isolation Forest | 941 (6.1%) | 537 (3.5%) |
| One-class SVM | 1,265 (8.2%) | 9,275 (60.0%) |

## Krahasimi me variantin 1

Numrat janë për rreshtat e testit. Te varianti 1 modeli trajnohet mbi të gjithë rreshtat, edhe mbi ata të testit.

| Metoda | Varianti 1, seksioni 13 (me `year`) | Varianti 1 me 3 veti | Varianti 3 (novelty) | Të përbashkëta (3 veti) | Jaccard |
|---|---|---|---|---|---|
| LOF (`novelty=True`) | 232 | 443 | 1,491 | 183 | 0.10 |
| Isolation Forest | 502 | 762 | 941 | 697 | 0.69 |
| One-class SVM | 563 | 704 | 1,265 | 624 | 0.46 |

Çka janë rreshtat e shënuar:

| Rreshtat | n | Në koordinata që nuk janë në trajnim | eBird (CLO) | HabiProt | individualCount ≥ 100 |
|---|---|---|---|---|---|
| Të gjithë rreshtat e testit | 15,447 | 49% | 82% | 7% | 1.5% |
| Anomali: LOF (`novelty=True`) | 1,491 | 94% | 82% | 1% | 2.7% |
| Anomali: Isolation Forest | 941 | 61% | 35% | 44% | 5.3% |
| Anomali: One-class SVM | 1,265 | 70% | 27% | 45% | 5.5% |

## Vendimi dhe arsyetimi

| Vendimi | Arsyetimi |
|---|---|
| Trajnimi deri më 2020, testi nga 2021 | Ndarja sipas kohës e imiton përdorimin real: modeli njeh të dhënat e vjetra dhe vlerëson regjistrimet që vijnë më vonë. Trajnimi ka 13,258 rreshta dhe testi 15,447. Parametrat janë ata të seksionit 13: LOF me n_neighbors = 35 dhe LOF > 1.5 mbi 2,362 kombinimet unike të trajnimit, Isolation Forest me contamination = 0.05, one-class SVM me nu = 0.05. |
| `year` nuk hyn në matricë | Me `year`, one-class SVM shënon 60.0% të testit dhe LOF 18.6% (pa të: 8.2% dhe 9.7%), sepse çdo vit pas 2020 është jashtë diapazonit të trajnimit. Kjo do të maste vetëm që regjistrimi është i ri, jo që është i veçantë. Isolation Forest nuk ndikohet njësoj (3.5%), sepse pemët ndajnë vetëm brenda diapazonit të trajnimit dhe një vit më i madh bie në të njëjtën gjethe si vitet e fundit. Standardizimi mësohet vetëm nga trajnimi, që testi të mos ndikojë në model. |
| Rezultati lexohet si „ndryshe nga të dhënat deri më 2020”, jo si gabim | Në trajnim Isolation Forest dhe one-class SVM shënojnë 5.0% dhe 5.0%, kurse në test 6.1% dhe 8.2% (LOF 9.7%). Teprica vjen nga vendet e reja: 49% e rreshtave të testit janë në koordinata që nuk shfaqen në trajnim, dhe te anomalitë e LOF-it kjo pjesë është 94%. Isolation Forest dhe one-class SVM shënojnë më shumë regjistrime të HabiProt (44% dhe 45% e anomalive, kundrejt 7% të testit). |
| Dallimi nga varianti 1 | Te varianti 1 pikat e testit janë pjesë e trajnimit: një vend i ri me shumë regjistrime e bën vetveten të dendur dhe nuk shënohet. Te varianti 3 i njëjti vend është larg çdo pike të trajnimit. Prandaj LOF ndryshon më shumë (Jaccard 0.10: 443 kundrejt 1,491 rreshta), kurse Isolation Forest, që është metodë globale, më pak (Jaccard 0.69). |
| Kontroll për regjistrimet që shtohen më vonë; nuk shtohet flamur | Varianti 3 është mënyra për të kontrolluar një shkarkim të ri nga GBIF pa ri-trajnuar modelin mbi të. `outlier_flags_v2.csv` nuk ndryshon, sepse checkpoint-i ka kaluar; rreshtat e testit janë vlerësuar tashmë me variantin 1 (seksioni 13). |

## Dokumentimi i detyrës

- **Input:** matrica e 23 nëntorit (28,705 rreshta) pa `year`; parametrat e seksionit 13 (LOF, Isolation Forest) dhe të 13.6 (one-class SVM).
- **Çka u bë:** ndarja sipas vitit (≤ 2020 / ≥ 2021); LOF me `novelty=True`, Isolation Forest dhe one-class SVM të trajnuara vetëm mbi trajnimin; kontrolli me `year`; krahasimi me variantin 1 (4 veti dhe 3 veti); profili i rreshtave të shënuar (koordinata të reja, burimi, numri).
- **Rreshta para / pas:** 46,456 / 46,456. Asnjë vlerë nuk u fshi ose u ndryshua; nuk u shtua flamur.
- **Pse u bë:** Varianti 3 i Ligjëratës VI nuk ishte në projekt. Ai tregon si kontrollohen regjistrimet që shtohen pas trajnimit të modelit.
- **Output:** tabela Metoda | Rreshta trajnimi | Rreshta testi | n anomali | % dhe krahasimi me variantin 1 te `reports/perjashtuesit_novelty.md`; nënseksioni 13.7 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: vlerësimi i pikave të reja (novelty)`.
- **Decision + Rationale:** shih seksionin "Vendimi dhe arsyetimi".
