# Raporti i Pjesës II: përjashtuesit, mënjanimi dhe eksplorimi

**Projekt grupor: biodiversiteti në Kosovë**  
**Versioni i raportit:** 06.12.2026

Ky raport vazhdon Pjesën I. Input-i i përbashkët është `processed/biodiversity_features.csv`. Pjesa II gjen vlerat e rralla, vendos cilat janë gabime dhe eksploron të dhënat. Seksionet organizohen sipas fazës së analizës, pa ndarje të punës sipas personave. Numrat merren nga notebook-ët `04_perjashtuesit.ipynb`, `05_menjanimi.ipynb` dhe `06_eksplorimi.ipynb`. Tabela A jep dy versionet e dataset-it.

*Tabela A. Dy versionet e dataset-it në Pjesën II.*

| Versioni | Rreshta | Kolona | Përdorimi |
| --- | ---: | ---: | --- |
| Dataset-i me veti | 46,456 | 128 | Input-i i detektimit dhe i mënjanimit |
| Dataset-i final | 46,456 | 138 | Rezultati i mënjanimit: 128 kolonat + 10 flamuj |


## 1. Detektimi i përjashtuesve

Kjo pjesë përshkruan si u gjetën vlerat ekstreme dhe kombinimet e rralla në `biodiversity_features.csv` (46,456 rreshta). Detektimi vetëm shënon: çdo metodë jep një flamur 0/1, kurse vendimin gabim apo vlerë reale e merr mënjanimi. Asnjë vlerë nuk u fshi gjatë detektimit. Në fund metodat u ri-ekzekutuan mbi `biodiversity_final.csv`.

### 1.1 Qasja

- **Flamuri nuk është vendim.** Një vlerë e rrallë shpesh është reale: tufë zogjsh, vend malor ose ekzemplar historik.
- **Të dhënat:** `individualCount`, `elevation`, `coordinateUncertaintyInMeters`, `year` dhe koordinatat në nivel rreshti; agregatet e 38 komunave; numri i regjistrimeve sipas vitit dhe muajit.
- **Shkalla:** te kolonat shumë të anuara pragjet llogariten mbi `log1p`. Te `individualCount` skewness bie nga 26.63 në 2.07.
- **Matrica multivariante:** `log1p(individualCount)`, gjerësia, gjatësia dhe viti, për 28,705 rreshta (61.8%) që i kanë të katra. Lartësia nuk hyn: me të do të mbeteshin 2,163 rreshta, pa asnjë zog. Vetitë standardizohen me `StandardScaler`, sepse pa të viti do të kishte 96% të peshës në distancë.
- **Pragu P95** te KNN, K-Means dhe Isolation Forest shënon gjithmonë rreth 5% të rreshtave, edhe kur nuk ka gabime. Prandaj lexohet si renditje e rasteve më të veçuara, jo si numër gabimesh.

### 1.2 Metodat dhe parametrat

Tabela 1.1 jep metodat, parametrat dhe numrin e vlerave të shënuara. Te kolonat univariate numrat janë për `individualCount` / `elevation` / `coordinateUncertaintyInMeters`.

*Tabela 1.1. Metodat e detektimit, parametrat dhe numri i vlerave të shënuara.*

| Metoda | Të dhënat | Parametrat dhe pragu | Të shënuara |
|---|---|---|---|
| IQR | `individualCount` (log1p), `elevation`, `coordinateUncertaintyInMeters` | k = 3; jashtë [Q1 − 3·IQR, Q3 + 3·IQR] | 180 / 4 / 54 |
| Z-score | të njëjtat | \|Z\| > 3, vetëm për krahasim | 419 / 25 / 5 |
| Z-score i modifikuar (MAD) | të njëjtat | \|Mz\| > 3.5; te `coordinateUncertaintyInMeters` me MeanAD, sepse MAD = 0 | 2,111 / 948 / 60 |
| Kontekstuale | `individualCount` brenda species, `elevation` brenda klasës | IQR, k = 3 në shkallën e kolonës, vetëm grupet me ≥ 30 vlera dhe Q1 ≠ Q3 | 49 / 46 |
| Hapësinore | koordinatat e 46,456 rreshtave | haversine deri te 5 fqinjët; IQR k = 3 mbi log1p të distancave > 0: 3.14 km | 42 rreshta (39 pika) |
| Mahalanobis | 38 komuna, 5 veti (log1p, standardizim) | χ²(5), p = 0.975: D² > 12.83 | 4 komuna |
| Grubbs (kontroll) | 38 komuna, secila nga 5 vetitë veç (log1p) | me dy anë, i përsëritur, α = 0.05: G > 3.01 | 2 komuna |
| Likelihood (kontroll) | 38 komuna, 5 veti (log1p, standardizim) | M normale, A uniforme, λ = 0.05; ΔLL > 0 | 5 komuna |
| KNN | matrica 28,705 × 4 | 5 fqinjë, euklidiane; P95 = 0.243 (Manhattan 0.310) | 1,436 (1,435) |
| K-Means | matrica | K = 5, distanca nga centroidi; P95 = 2.261 | 1,398 |
| Isolation Forest | matrica | 200 pemë, contamination = 0.05 | 1,336 |
| LOF | 6,105 kombinimet unike të matricës | n_neighbors = 35, LOF > 1.5 | 498 |
| One-class SVM (kontroll) | matrica | kernel RBF, gamma = 'scale', nu = 0.05 | 1,437 |
| Hampel (kohore) | regjistrimet sipas vitit dhe muajit | mediana ± 3·1.4826·MAD mbi log1p; vitet nga 1970, dritare 7 vjet; muajt nga 2012, krahasuar me të njëjtin muaj ±2 vjet | 3 vite, 8 muaj |

- **k = 3 te kolonat në nivel rreshti.** Te `individualCount` mbi `log1p`, k = 1.5 shënon 1,093 vlera mbi 44.8 individë, që është tufë e zakonshme. Me k = 3 kufiri është 299.1 individë.
- **`coordinateUncertaintyInMeters` mbetet lineare.** Mbi `log1p` kutia është shumë e gjerë: kufiri del 1,057,656 m që me k = 1.5, më i madh se vetë Kosova. Linearisht, me k = 3, kufiri është 27,534 m.
- **Z-score klasik përdoret vetëm për krahasim.** Te `individualCount` mesatarja është 23.14, mediana 2.00 dhe devijimi standard 323.95. Devijimin standard e fryjnë vetë vlerat ekstreme, prandaj kufiri i Z-së lëviz bashkë me vlerat që kërkon. Mz mbështetet te mediana dhe MAD, që nuk lëvizin, por shënon shumë: 7.31% te numri dhe 15.37% te lartësia, sepse qendra e shpërndarjes është e ngjeshur.
- **Konteksti i numrit është specia,** jo grupi taksonomik, që përzien speciet që shihen në tufa me ato që shihen një nga një. 173 nga 178 vlerat që i shënon kufiri global dalin normale për specien e tyre, p.sh. 103 tufa *Sturnus vulgaris* me 300–10,200 individë. Normale brenda grupit nuk do të thotë e saktë: 5 lartësitë mbi Gjeravicën dalin normale brenda klasës Magnoliopsida.
- **LOF llogaritet mbi kombinimet unike.** Mbi rreshtat, kombinimet e përsëritura (deri në 1,588 rreshta identikë) e çojnë LOF-in deri në 9.7 × 10⁹. n = 35 është vlera më e vogël ku asnjë kombinim nuk ka k-distancë < 0.01; nga aty rezultati stabilizohet.
- **Isolation Forest me contamination = 0.05**, që të krahasohet me pragjet P95; 'auto' do të shënonte 17.9% të rreshtave.

Burimi: seksionet 3–15 të `notebooks/04_perjashtuesit.ipynb`; `reports/perjashtuesit_iqr.md`, `perjashtuesit_zscore.md`, `perjashtuesit_kontekstual.md`, `perjashtuesit_knn.md`, `perjashtuesit_hapesinor.md`, `perjashtuesit_mahalanobis.md`, `perjashtuesit_grubbs.md`, `perjashtuesit_likelihood.md`, `perjashtuesit_kmeans.md`, `perjashtuesit_lof.md`, `perjashtuesit_if_lof.md`, `perjashtuesit_ocsvm.md`, `perjashtuesit_kohore.md`.

### 1.3 Krahasimi i metodave

- **IQR, Z dhe Mz janë të ndërthurura.** Te secila kolonë, vlerat që shënon metoda më e kujdesshme janë brenda atyre të metodës më të gjerë, prandaj numri i këtyre flamujve te një kolonë tregon sa ekstreme është vlera. 3,148 rreshta kanë së paku një flamur univariat.
- **KNN dhe LOF janë lokale, K-Means dhe Isolation Forest globale (Figurat 1.1 dhe 1.2).** Jaccard: Isolation Forest–K-Means 0.49, Isolation Forest–KNN 0.22, LOF–KNN 0.15, LOF–K-Means 0.07. K-Means dhe Isolation Forest shënojnë të 152 regjistrimet e matricës para vitit 1990, LOF 28. Vetëm 84 rreshta i shënojnë të katra.
- **Metodat multivariante nuk e zëvendësojnë IQR-në.** Nga 2,129 rreshtat e matricës me flamur univariat te `individualCount`, K-Means shënon 396, Isolation Forest 333, KNN 274 dhe LOF 157. Ato gjejnë kryesisht kombinime të rralla vendi dhe kohe, jo numra ekstremë.
- **Euklidiane apo Manhattan:** 1,335 nga 1,436 anomali janë të përbashkëta, dhe korrelacioni Spearman i distancave është 0.995. Rezultati është pothuajse i njëjtë, prandaj u mbajt metrika euklidiane.
- **Pikat e izoluara hapësinore** janë të gjitha brenda Kosovës. 15 nga 42 janë *Gyps fulvus* me transmetues GPS (FWFF); të tjerat janë kryesisht vëzhgime të vetme në zona pak të vizituara. Flamuri do të thotë „i izoluar”, jo „gabim”.
- **Komunat mbi pragun e Mahalanobis-it (Figura 1.3):** Graçanica (D² 19.44) dhe Fushë Kosova (13.22) kanë shumë regjistrime për numrin e specieve, të dyja me 97% të regjistrimeve nga eBird (CLO): anshmëri e mbledhjes, jo gabim. Mamusha (1 regjistrim) dhe Kllokoti (13) kanë raporte të paqëndrueshme. Zubin Potok (D² 12.28) është rast kufitar. Mahalanobis përdor Σ⁻¹, prandaj D² nuk varet nga njësitë e vetive dhe e merr parasysh lidhjen regjistrime–specie (r = 0.92): me distancën Euklidiane pas standardizimit, Fushë Kosovë nuk del mes 4 komunave më të largëta.
- **Kontrollet me Grubbs dhe likelihood:** Testi i Grubbs-it (α = 0.05) shënon Mamushë dhe Kllokot, të dyja edhe te Mahalanobis. Shapiro-Wilk e refuzon normalitetin te 4 nga 5 vetitë, prandaj testi mbetet kontroll. Qasja likelihood (λ = 0.05, c = 0) nxjerr të katër komunat e Mahalanobis-it dhe Vitin, që hyn vetëm pasi katër të parat dalin nga M (D² 6.61, p = 0.25), prandaj nuk shënohet. Asnjëri kontroll nuk shton flamur. Në një mostër me N vlera |Z| ≤ (N − 1)/√N: me 38 komuna kufiri është 6.00, dhe me N ≤ 10 rregulla |Z| > 3 nuk shënon kurrë asgjë.
- **One-class SVM (kontroll):** me nu = 0.05 shënon 1,437 rreshta. Mbivendosja është më e madhe me Isolation Forest (922 nga 1,336) dhe K-Means (854 nga 1,398) se me KNN (558 nga 1,436) dhe LOF (200 nga 498), dhe shënohen të 152 regjistrimet para vitit 1990: sillet si metodë globale. 82% e rreshtave të saj kanë tashmë një flamur multivariant, prandaj nuk shton flamur te v2.
- **Pikat e reja (novelty):** modelet e trajnuara mbi 13,258 regjistrimet deri më 2020, pa `year`, shënojnë 9.7% (LOF), 6.1% (Isolation Forest) dhe 8.2% (one-class SVM) të 15,447 regjistrimeve nga 2021. 49% e regjistrimeve të reja janë në koordinata që nuk shfaqen në trajnim, dhe te anomalitë e LOF-it 94%: janë vende të reja vëzhgimi, jo gabime. Me `year` në matricë one-class SVM do të shënonte 60.0% të tyre, vetëm sepse viti është jashtë diapazonit të trajnimit.
- **Periudhat kohore (Figura 1.4):** të 11 periudhat e shënuara shpjegohen me burimin, jo me ndryshim në biodiversitet: 1987 është artefakt i datës (HabiProt vendos 30 nëntor kur dihet vetëm viti), 1999 ka gjasë lidhet me luftën, dhe 9 të tjerat me rritje ose rënie të regjistrimeve të një burimi (6 prej tyre eBird).
- **Flamujt v2:** 5,463 rreshta (11.76%) kanë së paku një nga 16 flamujt, dhe `n_metoda` arrin deri në 8. Të 20 rastet me `n_metoda` më të lartë kanë 50–10,000 individë (mediana 559), dhe 17 prej tyre janë zogj. `n_metoda` i lartë do të thotë që shumë metoda pajtohen se rasti është i veçuar, jo që gabimi është më i sigurt.

![Isolation Forest dhe LOF](figures/04_if_lof.png)

*Figura 1.1. Anomalitë e Isolation Forest (contamination 0.05) dhe të LOF (n = 35, LOF > 1.5) mbi 28,705 rreshtat e matricës: viti × `individualCount` në shkallë logaritmike (majtas) dhe vendndodhja në gradë (djathtas). Rrathët janë rreshtat që i shënon vetëm Isolation Forest (1,190), katrorët vetëm LOF (352) dhe pikat e mbushura të dyja (146). Isolation Forest shënon vitet e hershme dhe skajet e hartës, kurse LOF pika të rralla brenda zonave me shumë regjistrime.*

![Anomalitë e pesë metodave multivariante](figures/04_anomalite_scatter.png)

*Figura 1.2. Anomalitë e pesë metodave multivariante mbi të dhënat origjinale (28,705 rreshta): gjatësia × gjerësia gjeografike në gradë (majtas) dhe viti × `individualCount` në shkallë logaritmike (djathtas). Secila metodë ka simbolin dhe ngjyrën e vet; numri i rreshtave që shënon është në legjendë.*

![Distanca Mahalanobis e komunave](figures/04_mahalanobis.png)

*Figura 1.3. Distanca Mahalanobis D² e 38 komunave, mbi 5 veti pas `log1p` dhe standardizimit. Vija e ndërprerë është pragu χ² (12.83, p = 0.975) dhe vija me pika pragu Beta për n = 38 (11.49). 4 komuna janë mbi pragun χ² (blu e errët); Zubin Potok (gri, D² 12.28) është rast kufitar.*

![Regjistrimet sipas kohës](figures/04_kohore.png)

*Figura 1.4. Regjistrimet sipas vitit nga 1970 (lart) dhe sipas muajit nga 2012 (në mes), në shkallë logaritmike, me medianën lëvizëse. Brezi i hijezuar është mediana ± 3·1.4826·MAD. Rrathët janë 3 vitet dhe 8 muajt e shënuar. Poshtë: regjistrimet sipas burimit; rritja pas 2018 vjen nga eBird (CLO).*

Burimi: seksionet 6–15; `reports/perjashtuesit_flamujt_v1.md`, `perjashtuesit_knn_metrika.md`, `perjashtuesit_flamujt_v2.md`, `perjashtuesit_kovarianca.md`, `perjashtuesit_novelty.md`; figurat `04_hapesinor.png`, `04_mahalanobis.png`, `04_kovarianca_korrelacioni.png`, `04_if_lof.png`, `04_kohore.png`.

### 1.4 Vlerësimi me Precision, Recall dhe F1

Të dhënat nuk kanë etiketa të vërteta, prandaj u përdorën dy referenca. **(a)** Në një kopje të matricës u futën 200 gabime të njohura: 67 koordinata të zhvendosura 65–130 km, 67 vlera `individualCount` × 100 dhe 66 vite 100–200 vjet më herët. Këtu Precision, Recall dhe F1 masin saktësinë e vërtetë. **(b)** Flamuri IQR i `individualCount`: këtu masin vetëm pajtimin me metodën univariate. AP (Average Precision) mat renditjen pa varësi nga pragu. Rezultatet janë te Tabela 1.2.

*Tabela 1.2. Precision, Recall, F1 dhe AP sipas metodës, me gabimet e futura (a) dhe kundrejt IQR (b).*

| Metoda | Precision | Recall | F1 | AP | Recall: koordinata / numri / viti | Recall kundrejt IQR (b) |
|---|---|---|---|---|---|---|
| KNN (Euklidiane) | 0.109 | 0.785 | 0.192 | 0.562 | 1.00 / 0.36 / 1.00 | 0.14 |
| KNN (Manhattan) | 0.109 | 0.780 | 0.191 | 0.573 | 1.00 / 0.34 / 1.00 | 0.14 |
| LOF | 0.128 | 0.410 | 0.195 | 0.141 | 0.91 / 0.31 / 0.00 | 0.18 |
| K-Means | 0.114 | 0.790 | 0.199 | 0.309 | 0.97 / 0.60 / 0.80 | 1.00 |
| Isolation Forest | 0.107 | 0.765 | 0.187 | 0.296 | 0.87 / 0.43 / 1.00 | 0.47 |
| One-class SVM (kontroll) | 0.116 | 0.840 | 0.204 | 0.563 | 1.00 / 0.52 / 1.00 | 0.62 |

- **Precision e ulët vjen nga pragu.** Me P95 shënohen 1,384–1,436 rreshta për 200 gabime, prandaj Precision nuk mund të kalojë 0.139–0.145, edhe për një metodë të përsosur. Te LOF, që shënon më pak rreshta, kufiri është 0.311.
- **KNN i rendit më mirë gabimet:** AP 0.562 (Manhattan 0.573), K-Means 0.309, Isolation Forest 0.296, LOF 0.141. KNN i gjen të gjitha gabimet e koordinatave dhe të vitit; te numri Recall i metodave është 0.31–0.60.
- **23 gabime nuk i gjen asnjë nga pesë metodat,** të gjitha te numri: vlera origjinale 1–2 pas × 100 mbetet brenda vlerave reale.
- **LOF nuk gjen asnjë gabim të vitit.** 66 rreshtat me vit të zhvendosur janë më shumë se n = 35, dhe 84% e fqinjëve të tyre janë gabime të tjera të vitit. Grupi e maskon vetveten: LOF maksimal është 1.20, nën pragun 1.5.
- **Kundrejt IQR (b),** K-Means i kap 100% e flamujve, sepse distanca nga centroidi rritet me numrin. KNN dhe LOF kapin vetëm 14%–18%, sepse numrat e mëdhenj kanë fqinjë të ngjashëm.
- **One-class SVM (kontroll)** del e krahasueshme me KNN: F1 0.204, më i larti nga 6 metodat, dhe AP 0.563, i dyti pas KNN (Manhattan) (0.573). Nga 23 gabimet që nuk i gjejnë pesë metodat gjen 2. Nuk shton flamur, sepse `outlier_flags_v2.csv` nuk ndryshon pas checkpoint-it.
- **Përfundimi:** asnjë metodë nuk mjafton vetëm. KNN e rendit më mirë, IQR mbetet e nevojshme për numrin, dhe rregulla e konsensusit në mënjanim i kombinon.

Burimi: seksioni 16; `reports/perjashtuesit_vleresimi.md`; figura `04_anomalite_scatter.png`.

### 1.5 Ndjeshmëria e statistikave

Statistikat u llogaritën me të gjitha vlerat dhe pa vlerat që i shënon IQR te secila kolonë (180 te `individualCount`, 54 te `coordinateUncertaintyInMeters`). Tabela 1.3 i krahason.

*Tabela 1.3. Statistikat me të gjitha vlerat dhe pa vlerat që i shënon IQR.*

| Statistika | Të gjitha | Pa vlerat IQR | Ndryshimi |
|---|---|---|---|
| Mesatarja e `individualCount` | 23.14 | 7.59 | -67.2% |
| Devijimi standard i `individualCount` | 323.95 | 18.95 | -94.1% |
| Mediana e `individualCount` | 2.00 | 2.00 | +0.0% |
| MAD (× 1.4826) e `individualCount` | 1.48 | 1.48 | +0.0% |
| Devijimi standard i `coordinateUncertaintyInMeters` (m) | 37,305 | 3,368 | -91.0% |
| IQR e `coordinateUncertaintyInMeters` (m) | 6,821 | 6,821 | +0.0% |
| Pearson `coordinateUncertaintyInMeters` × `year` | -0.033 | -0.464 | -0.431 |
| Spearman `coordinateUncertaintyInMeters` × `year` | -0.583 | -0.593 | -0.010 |

- **Lëvizin vetëm statistikat klasike.** Në këtë skenar ndryshimi maksimal është 94.1% te statistikat klasike dhe 0.8% te ato robuste.
- **Pearson e fsheh lidhjen që Spearman e tregon:** regjistrimet e reja kanë pasiguri më të vogël (Spearman -0.583). Pearson del -0.033 derisa të hiqen vlerat ekstreme të pasigurisë.
- **MAD e `coordinateUncertaintyInMeters` është 0,** sepse 56% e vlerave janë 7,071 m. Për këtë kolonë përdoret IQR.
- **Heqja e të gjithë rreshtave me flamur nuk është zgjidhje.** Te `elevation` do të hiqeshin edhe 948 vlerat që shënon Mz, mbi 1,626 m (15% e lartësive), një nëngrup real i vendeve malore. Mediana e lartësisë do të ndryshonte -11.6% dhe IQR -47.9%.
- **Mesatarja e prerë dhe AAD:** te `individualCount` mesatarja e prerë 10% është 3.63 dhe 5% 4.59, mes medianës (2.00) dhe mesatares (23.14). AAD (35.82) është gjithmonë nën devijimin standard (323.95), por nuk është robuste: pa vlerat IQR ndryshon -76.3%, kurse mesatarja e prerë 5% -3.9%.
- **Rekomandimi:** në raport dhe në eksplorim jepen mediana me IQR dhe Spearman. Mesatarja dhe devijimi standard, kur jepen, shoqërohen me shënimin që varen nga skajet.

Burimi: seksioni 17; `reports/perjashtuesit_ndjeshmeria.md`.

### 1.6 Kontrolli mbi të dhënat finale

- `biodiversity_final.csv` ka të njëjtat 46,456 rreshta; asnjë rresht nuk u largua. Ndryshojnë vetëm 5 vlera të `elevation` (2,750–3,050 m, mbi Gjeravicën), të maskuara si gabime të konfirmuara.
- Me të njëjtat parametra ndryshojnë vetëm 3 flamujt e lartësisë: 5 rreshta humbin flamurin dhe nuk shtohet asnjë i ri. Rreshtat me flamur bien nga 5,463 në 5,458. Metodat hapësinore e multivariante, Mahalanobis dhe filtri Hampel japin të njëjtin rezultat.
- 4,033 rreshta me flamur (73.9%) kanë një nga tri etiketat e mënjanimit. 1,425 të tjerët (669 me 2 metoda multivariante, 718 me një metodë që nuk e kalon kontrollin e kontekstit, 38 me flamur hapësinor) mbahen si vlera të raportuara, me status verifikimi të hapur, sipas vendimit të dokumentuar te `notebooks/05_menjanimi.ipynb`.

Burimi: seksioni 18; `reports/perjashtuesit_final.md`, `reports/04_para_pas.csv`, `reports/04_final_pa_etikete.csv`.

### 1.7 Kufizimet

- Gabimet e futura janë sintetike dhe vetëm të tre llojeve. Precision dhe Recall vlejnë për to, jo për gabimet reale që nuk njihen.
- Metodat multivariante mbulojnë 61.8% të rreshtave; lartësia dhe pasiguria nuk janë në matricë.
- Pragjet P95 dhe contamination = 0.05 shënojnë rreth 5% me ndërtim.
- Pika e Ligatinave të Henc-it ka 27.9% të rreshtave dhe 71.9% e rreshtave të matricës kanë së paku 5 regjistrime identike. Kjo e bën LOF-in të paqëndrueshëm mbi rreshta, prandaj ai llogaritet mbi kombinimet unike.
- Numri i regjistrimeve sipas kohës dhe komunës mat përpjekjen e mbledhjes, jo biodiversitetin.

### 1.8 Teknikat e ligjëratave që nuk aplikohen

- **SMOTE dhe ADASYN** krijojnë rreshta sintetikë për klasën e vogël para trajnimit të një klasifikuesi. Ky projekt nuk ka klasifikues: detektimi është i pambikëqyrur dhe të dhënat nuk kanë etiketa. Rreshtat sintetikë do të ishin regjistrime të shpikura, kundër rregullës që asnjë vlerë nuk shtohet pa burim. Pabalancimi ekziston: zogjtë janë 61.4% e regjistrimeve, kurse speciet e kërcënuara 2.2% e regjistrimeve me kategori IUCN (649). Ai raportohet me përqindje dhe trajtohet me pragje brenda grupit (metoda kontekstuale, 1.2), jo me rreshta të rinj.
- **Teorema qendrore e limitit (CLT)** thotë që mesataret e mostrave afrohen te shpërndarja normale edhe kur vlerat janë shumë të anuara. Kjo nuk e zgjidh anshmërinë në detektim: Z-score dhe Grubbs gjykojnë vlera individuale, jo mesatare, dhe `individualCount` mbetet me skewness 26.63 sado e madhe të jetë mostra. Edhe mesataret afrohen ngadalë. Te 1,000 mostra me zëvendësim, skewness-i i mesatareve është 15.27 me n = 5, 5.01 me n = 30 dhe 1.16 me n = 500, dhe Shapiro-Wilk e refuzon normalitetin në të tria (p < 0.001). Prandaj u përdorën `log1p`, IQR dhe statistikat robuste, jo supozimi i normalitetit.

Tabela 1.4 jep mesataret e mostrave sipas madhësisë n; rreshti i parë janë vlerat vetë.

*Tabela 1.4. Mesataret e 1,000 mostrave të `individualCount` sipas madhësisë n.*

| n | Mesatarja | Mediana | Devijimi standard | σ/√n | Skewness |
|---|---|---|---|---|---|
| 1 (vlerat vetë) | 23.14 | 2.00 | 323.95 | 323.95 | 26.63 |
| 5 | 18.06 | 4.60 | 105.92 | 144.87 | 15.27 |
| 30 | 21.78 | 7.73 | 53.87 | 59.14 | 5.01 |
| 500 | 23.64 | 19.53 | 14.81 | 14.49 | 1.16 |

Burimi: nënseksioni 19.2 i `notebooks/04_perjashtuesit.ipynb`.

## 2. Mënjanimi i zbulimeve jo të sakta

Nga 46,456 regjistrime, u korrigjuan pesë vlera të lartësisë dhe u ruajtën të gjithë rreshtat. CSV-ja finale ka 138 kolona, dhjetë më shumë se hyrja nga Pjesa I. Flamujt dokumentojnë sigurinë e të dhënave dhe rastet për shqyrtim. Korrigjimi kërkon provë nga burimi ose shkelje të një rregulle të vlefshmërisë. [Notebook-u i mënjanimit](../notebooks/05_menjanimi.ipynb)

### 2.1 Rregullat e vlefshmërisë

Tabela 2.1 përmbledh kontrollin dhe vendimin për secilën kategori të zbulimeve jo të sakta.

*Tabela 2.1. Kategoritë e zbulimeve jo të sakta, kontrolli dhe vendimi.*

| Kategoria | Kontrolli dhe vendimi |
| --- | --- |
| Vlera fizikisht të pamundshme | Diapazoni i kontrollit për lartësinë ishte 265–2,658 m. Tri lartësi nën minimum mbetën për verifikim të lokalitetit. Pesë lartësi mbi maksimum u maskuan pas verifikimit të vendit të raportuar. Numërimet negative dhe pasiguritë jopozitive do të maskoheshin. Të dhënat nuk përmbanin raste të tilla. |
| Gabime gjeografike | U kontrolluan rrumbullakimi në rrjetën 0.01°, çiftet e koordinatave me së paku 100 përsëritje, pasiguria 7,071 m dhe rastet kur sipërfaqja e rrethit të pasigurisë tejkalon sipërfaqen e komunës. Gjithsej 28,874 rreshta morën `coord_reliable=0`. Ky flamur orienton analizën në nivel komune. |
| Identifikim taksonomik i dyshimtë | U shqyrtuan flamujt e GBIF për përputhjen e përafërt, në rang më të lartë ose pa përputhje, identifikimet automatike nga Pl@ntNet dhe speciet me një regjistrim të vetëm nga shkenca qytetare. U shënuan 2,829 rreshta me `id_uncertain=1`. |
| Gabime kohore | U kontrolluan rendi i intervaleve, përputhja e vitit me periudhën e raportuar dhe flamujt e GBIF për datat. Data e skedarit, 5 tetor 2026, u përdor si prag provizor sepse data e saktë e shkarkimit mbetet e pakonfirmuar. U shënuan 595 rreshta me `date_uncertain=1`. Regjistrimi i vitit 1826 i kaloi të njëjtat kontrolle. |
| Vlera reale të shënuara si përjashtues | Vlerat ekstreme të besueshme dhe rastet me verifikim të hapur u ruajtën. Një flamur statistikor cakton rastin për shqyrtim. |

Për kontrollin e lartësisë u përdorën 265 m në Vërmicë, sipas Planit Hapësinor të Kosovës, dhe 2,658 m në Rudokën e Madhe, sipas raportit për modelin e terrenit. Rrezja 200 km u përdor si prag orientues për pasigurinë në shkallë vendi. Pesë regjistrime e tejkaluan këtë prag. [Plani Hapësinor i Kosovës](https://mmphi.rks-gov.net/MMPHIFolder/DivisionDocs/2024_0adf8d8c-ad73-47ec-a9c9-4d2da8c58d08.pdf#page=35) · [Raporti i Bankës Botërore për modelin e terrenit](https://akee.rks-gov.net/wp-content/uploads/2021/02/REPORT-PDF-1.pdf#page=38)

### 2.2 Shqyrtimi manual dhe trajtimi univariat

Mostra e qëllimshme prej 20 rastesh përmbante shtatë numërime, shtatë lartësi dhe gjashtë vlera të pasigurisë së koordinatave. Vlerat e projektit u krahasuan me fushat e interpretuara të GBIF dhe vlerat origjinale të ofruesit. Nëntë vlera u vlerësuan si ekstreme të besueshme dhe gjashtë u mbajtën si pasiguri të raportuara hapësinore. Numërimi i 10,200 individëve të *Sturnus vulgaris* përputhej me listën eBird. Dy lista të tjera nga i njëjti lokalitet raportonin 10,004 dhe 10,002 individë. [Tabela e rasteve v1 dhe burimet e GBIF](05_shqyrtimi_v1.csv)

Pesë ekzemplarë të Herbarium WU kishin lartësi 2,750–3,050 m dhe përmendnin Ljubotenin, maja e të cilit dokumentohet në 2,499 m. `apply_error_rules(df)` i vendosi këto lartësi si të munguara, ruajti vlerat e mëparshme në log dhe rifreskoi `elevation_zone` me funksionin e Pjesës I. Nga 3,148 regjistrime me flamur univariat para mënjanimit, 3,143 ruajtën një vlerë të shënuar dhe morën `is_outlier=1`. [Plani Hapësinor i Parkut Kombëtar “Sharri”](https://gzk.rks-gov.net/ActDocumentDetail.aspx?ActID=9009) · [Log-u i mënjanimit](../processed/menjanimi_log.csv)

### 2.3 Konsensusi multivariat

Nga 28,705 regjistrimet në matricë, 414 u shënuan për shqyrtim kur u pajtuan të paktën tri nga katër metodat KNN, LOF, K-Means dhe Isolation Forest. Pragu kërkon sinjale nga metodat lokale dhe globale. Nga sinjalet e një metode të vetme pa flamur hapësinor, 889 u trajtuan si zbulime kontekstuale të rreme. Numri i individëve dhe viti ishin brenda kufijve IQR të grupit përkatës, me të paktën 30 vlera dhe IQR pozitiv. Të 20 rastet e renditura nga Dafina u mbajtën. Katër ishin verifikuar në v1, njëmbëdhjetë u vlerësuan si ekstreme të besueshme dhe pesë mbetën për verifikim të burimit. [Tabela e rasteve v2](05_shqyrtimi_v2.csv)

Në riekzekutimin mbi të dhënat finale, 4,033 nga 5,458 regjistrimet me flamur kishin së paku një etiketë të mënjanimit. Për 1,425 rastet e tjera u dokumentua vendimi për t’i mbajtur siç janë raportuar, me verifikim të hapur. Te 614 prej tyre, kontrolli kontekstual nuk mund të vlerësonte numërimin, sepse specia përkatëse nuk kishte kufij IQR të llogaritur. [Riekzekutimi mbi të dhënat finale](perjashtuesit_final.md) · [Lista e rasteve pa etiketë](04_final_pa_etikete.csv)

### 2.4 Ndikimi në agregate dhe gjurmueshmëria

U krahasuan numri i regjistrimeve, numri i specieve unike dhe mbulimi i lartësisë për 176 grupe sipas komunës, grupit taksonomik, periudhës dhe burimit. Numri i regjistrimeve dhe i specieve mbetën të njëjtë në çdo grup. Pesë lartësitë e maskuara i përkisnin të gjitha Kaçanikut, bimëve, periudhës 1826–1899 dhe Herbarium WU. Lartësitë e njohura ranë nga 40 në 35 në Kaçanik, nga 11 në 6 në periudhën 1826–1899 dhe nga 27 në 22 te Herbarium WU. Analizat e lartësisë për këto grupe kanë mbulim më të ulët. [Tabela e agregateve para dhe pas](05_ndikimi_ne_agregate.csv)

Log-u ka 14 hyrje për 10 hapa, përfshirë pesë korrigjimet individuale. Çdo korrigjim përmban `gbifID`, kolonën, vlerën para, vlerën pas dhe arsyen. Validimi i checkpoint-it dha 10 PASS dhe 0 FAIL, ndërsa suita automatike kaloi të 19 testet. U verifikuan vlerat e pavlefshme, ID-të, përputhja me log-un, flamujt binarë dhe hash-et SHA-256 të skedarëve të mbrojtur. [Log-u i mënjanimit](../processed/menjanimi_log.csv) · [Raporti i validimit](validimi_pjesa2.md)

### 2.5 Memoria dhe koha e ekzekutimit

Me pandas 3.0.6, memoria e matur me `memory_usage(deep=True)` për `biodiversity_features.csv` ra nga 155.90 MB në 74.52 MB pas konvertimit të 27 kolonave me më pak se 50 vlera të ndryshme. Downcast-i numerik e uli në 61.01 MB, rreth 61% nën matjen fillestare. `gbifID` mbeti `int64`. Prova me `float32` bashkoi dhjetë çifte të dallueshme koordinatash, kështu që koordinatat mbetën `float64`. Harta e tipeve u verifikua duke rilexuar CSV-në me `pd.read_csv(dtype=...)`. [Harta e tipeve të optimizuara](../processed/dtypes_optimized.json)

Benchmark-u mbi CSV-në finale përdori shtatë madhësi nga 1,000 deri në 1,000,000 rreshta dhe medianën e pesë provave për secilin kombinim. Në vëllimet mbi 46,456 rreshta u përsërit e njëjta përbërje e dataset-it. Leximi i CSV-së dhe ndërtimi i mostrave u kryen para matjes së operacioneve. Në një milion rreshta, renditja mori 400.94 dhe 235.76 ms me tipet origjinale dhe të optimizuara. Filtrimi mori 106.76 dhe 57.49 ms në të njëjtin rend (Tabela 2.2). [Tabela e kohëve](05_koha_ekzekutimit.csv)

*Tabela 2.2. Koha mediane e tri operacioneve në 1,000,000 rreshta, sipas tipeve.*

| Operacioni në 1,000,000 rreshta | Tipet origjinale (ms) | Tipet e optimizuara (ms) |
| --- | ---: | ---: |
| Mesatarja e `individualCount` | 0.98 | 0.90 |
| Renditja sipas `year` | 400.94 | 235.76 |
| Filtrimi i grupit `Insekte` | 106.76 | 57.49 |

Në grafikun log-log, pjerrtësitë para dhe pas optimizimit ishin 0.99 dhe 0.98 për renditjen, 0.96 dhe 0.92 për filtrimin, dhe 0.77 dhe 0.72 për mesataren. Pjerrtësia afër 1 te renditja dhe filtrimi do të thotë që koha rritet pothuaj në përpjesëtim me numrin e rreshtave: dhjetë herë më shumë rreshta kërkojnë rreth dhjetë herë më shumë kohë. Te mesatarja pjerrtësia është nën 1. Kjo përputhet me një kosto fikse të thirrjes, që në vëllime të vogla zë pjesë të dukshme të kohës, sepse operacioni lexon vetëm një kolonë. Tipet e optimizuara e ulin kohën, por nuk e ndryshojnë mënyrën si rritet ajo me vëllimin. [Grafiku linear](figures/05_koha_lineare.png) · [Grafiku log-log](figures/05_koha_loglog.png)

### 2.6 Anomalitë kolektive

Grupimi sipas koordinatave dhe vlerës së raportuar të `eventDate` prodhoi 10,831 grupe. Percentili i 99-të i madhësisë ishte 46 regjistrime. Me pragun orientues prej 50 regjistrimesh u përzgjodhën 85 grupe me 6,136 rreshta. Tetë nga këto grupe nuk kanë datë. Ato përfaqësojnë përqendrime hapësinore me 771 rreshta, ndërsa 77 grupet me datë të raportuar përmbajnë 5,365 rreshta. [Tabela dhe vendimet për grupet](05_anomalite_kolektive.csv) · [Histogrami i madhësisë së grupeve](figures/05_anomalite_kolektive.png)

Shqyrtimi i 27 regjistrimeve përfaqësuese nga dhjetë grupet më të mëdha dalloi tri grupe me vëzhgime të raportuara në një qelizë, pesë grupe me datë historike për verifikim dhe dy grupe hapësinore pa datë. Grupi më i madh, në Leposaviq më 5 korrik 2024, ka 255 regjistrime dhe 145 specie. Burimi përshkruan vëzhgime rastësore, me koordinata në qendrën e një qelize UTM prej 10 km. Protokolli i mostrës nuk konfirmon përdorimin e kurthit të dritës. Në Pejë, data 30 nëntor 1979 figuron në burim dhe përsëritet në 695 rreshta të HabiProt-it, në 28 qendra. Kjo e bën datën kandidate për verifikim me ofruesin. Në grupin pa datë në 43°, 21°, burimet japin lokalitete të ndryshme dhe një shënim për mospërputhjen e koordinatave me shtetin e burimit. [Regjistrimi nga Leposaviqi](https://www.gbif.org/occurrence/5284680278) · [Regjistrimi nga Peja](https://www.gbif.org/occurrence/5284494253) · [Shënimi për mospërputhjen gjeografike](https://www.gbif.org/occurrence/1300571216) · [Lokaliteti pranë Paraqinit](https://www.gbif.org/occurrence/1698356833)

Grupet e mëdha lidhen me koordinatat e përsëritura të kontrollit gjeografik (2.1). 85 grupet bien në 34 pika, dhe 72 prej tyre, me 5,293 rreshta, janë në pika me së paku 100 regjistrime. Pika dhe data bashkë tregojnë se një pjesë e përsëritjes vjen nga data. 16 grupe me 1,325 rreshta kanë datën 30 nëntor, në vitet 1979, 1987 dhe 1994, të gjitha nga HabiProt, ku 3,598 nga 8,122 regjistrimet bien në këtë datë. Seksioni i detektimit (1.3) e shpjegon këtë si artefakt të datës: burimi vendos 30 nëntorin kur dihet vetëm viti. Prandaj këto grupe trajtohen si anomali kolektive e datës dhe jo e vëzhgimit, dhe verifikimi me ofruesin mbetet i hapur.

Kontrolli sipas pikës, datës dhe species gjeti 4,585 regjistrime në 1,881 grupe të përsëritura. Prej tyre, 593 janë pa datë të raportuar. Në 62 grupe shfaqen disa burime, kurse 1,422 nëngrupe brenda të njëjtit burim kanë të paktën dy numra të ndryshëm katalogu. Një çift ka të njëjtin katalog, `NHMW:111653`, dhe dy sekuenca të veçanta, `MG991756` dhe `MG991757`. Kjo mbështet dy regjistrime molekulare për një ekzemplar referues muzeal. Asnjë ID nga grupet e përsëritura nuk përputhet me listën e largimeve të Pjesës I. Përputhja e tri fushave shërben për shqyrtim dhe çdo gjetje raportohet veçmas nga checkpoint-i. [Regjistrimi i parë me katalog të përbashkët](https://www.gbif.org/occurrence/2250037901) · [Regjistrimi i sekuencës së dytë në GBIF](https://www.gbif.org/occurrence/2250036688) · [Përkufizimi i duplikateve në Pjesën I](unikaliteti.md)

## 3. Eksplorimi i të dhënave

Kjo pjesë përshkruan çfarë tregojnë të dhënat pas pastrimit. Analiza është në [notebook-un 06](../notebooks/06_eksplorimi.ipynb) dhe vjen nga `biodiversity_features.csv` (46,456 rreshta). Asnjë rresht nuk u ndryshua. Notebook-u u ri-ekzekutua edhe mbi `biodiversity_final.csv` (138 kolona). Aty ndryshojnë vetëm rezultatet që përdorin `elevation`, shih 3.9. Regjistrimet nuk janë të pavarura nga njëra-tjetra, sepse një vëzhgues mund të japë dhjetëra rreshta. Me dhjetëra mijëra rreshta p bie nën 0.001 edhe kur lidhja është e vogël, prandaj vendimet mbështeten te madhësia e efektit: Cramér's V, ε², r dhe Spearman ρ. Analizat sipas komunave përdorin 38 komuna.

### 3.1 Statistikat përmbledhëse

Përmbledhja numerike ka 47 kolona dhe 12 statistika për secilën (numri, mesatarja, mediana, devijimi standard, minimumi, maksimumi, Q1, Q3, IQR, skewness, kurtosis dhe koeficienti i variacionit). Identifikuesit `gbifID`, `taxonKey` dhe `speciesKey` nuk hyjnë. [Tabela numerike](eda_numerike.csv) · [Interpretimi](eda_numerike.md)

Mesatarja dhe mediana ndahen aty ku pak vlera ekstreme e tërheqin mesataren. Te `individualCount` mesatarja është 23.14 dhe mediana 2, me maksimum 10,200. Te `coordinateUncertaintyInMeters` mediana është 7,071 m dhe mesatarja 4,905 m: 8,225 nga 14,643 vlerat e njohura janë pikërisht 7,071 m. Te `elevation` mesatarja është 924 m dhe mediana 665 m, por lartësia njihet vetëm në 6,168 rreshta. Te `year` mesatarja është 2016 dhe mediana 2020, sepse pak rreshta historikë, që nga viti 1826, e tërheqin mesataren prapa.

Kolonat kategorike tregojnë një skedar që mbështetet te një grup, një rajon dhe një mënyrë regjistrimi. Përqindjet janë ndaj 46,456 rreshtave. Tabela 3.1 jep modën e secilës kolonë. [Statistikat kategorike](eda_kategorike.md)

*Tabela 3.1. Moda e kolonave kategorike.*

| Kolona | Moda | Rreshta | Përqindja |
| --- | --- | ---: | ---: |
| `taxon_group` | Zogj | 28,532 | 61.4% |
| `district` | Prishtinë / Priština | 25,581 | 55.1% |
| `basisOfRecord` | HUMAN_OBSERVATION | 42,185 | 90.8% |
| `iucnRedListCategory` | LC | 28,224 | 60.8% |
| `season` | verë | 15,854 | 34.1% |
| `period` | 2020–2026 | 28,168 | 60.6% |
| `elevation_zone` | E panjohur | 40,297 | 86.7% |

Specia më e regjistruar është *Pica pica* me 946 rreshta (2.0%), pastaj *Columba livia* me 931. Familja më e shpeshtë është Corvidae me 3,590 rreshta (7.7%).

Sipas grupit biologjik (Tabela 3.2), zogjtë kanë më së shumti rreshta, kurse insektet më së shumti specie. `% e kërcënuara` është përqindja e specieve unike të grupit me `is_threatened = 1`. `% në zonë të mbrojtur` është përqindja e regjistrimeve me `in_protected_area = 1`. [Statistikat sipas grupeve](eda_sipas_grupeve.csv)

*Tabela 3.2. Regjistrimet, speciet dhe përqindjet sipas grupit biologjik.*

| Grupi | Regjistrime | Specie unike | % e kërcënuara | % në zonë të mbrojtur |
| --- | ---: | ---: | ---: | ---: |
| Zogj | 28,532 | 255 | 2.35 | 53.99 |
| Insekte | 11,447 | 2,226 | 0.72 | 20.93 |
| Bimë | 3,723 | 935 | 0.11 | 39.65 |
| Kërpudha | 970 | 360 | 0.00 | 93.20 |
| Tjera | 1,396 | 256 | 3.91 | 40.11 |
| E panjohur | 388 | 63 | 6.35 | 35.05 |

Sipas rajonit, Prishtina ka 25,581 rreshta dhe 1,491 specie, ndërsa Prizreni ka 5,227 rreshta dhe 1,582 specie, numrin më të madh të specieve. Në Gjilan vetëm 0.27% e regjistrimeve janë në zonë të mbrojtur dhe në Mitrovicë 0.03%.

### 3.2 Shpërndarjet dhe normaliteti

Histogrami, KDE dhe QQ-plot u bënë për kolonat e matjes. Kolonat 0/1 janë kode dhe nuk hyjnë në testin e normalitetit. Shapiro përdor një mostër prej 5,000 rreshtash me `random_state = 42`. D'Agostino përdor të gjitha vlerat e njohura. KS krahason me normalen që ka mesataren dhe devijimin e vetë kolonës. Të 13 kolonat e matjes e refuzojnë normalitetin: së paku dy teste japin p < 0.05, ose |skewness| > 1. Tabela 3.3 jep formën e shpërndarjes për shtatë prej tyre. [Normaliteti](eda_normaliteti.md) · [Tabela](eda_normaliteti.csv)

*Tabela 3.3. Skewness dhe kurtosis e tepërt për shtatë kolona të matjes.*

| Kolona | n | Skewness | Kurtosis e tepërt |
| --- | ---: | ---: | ---: |
| `year` | 44,188 | −3.769 | 19.512 |
| `coordinateUncertaintyInMeters` | 14,643 | 101.732 | 11,272.056 |
| `individualCount` | 28,869 | 26.630 | 766.393 |
| `elevation` | 6,168 | 1.389 | 0.816 |
| `decimalLongitude` | 46,456 | −0.755 | 0.596 |
| `decimalLatitude` | 46,456 | −0.122 | 1.858 |
| `month` | 43,589 | 0.133 | −0.792 |

Pas `log1p`, skewness i `individualCount` bie nga 26.630 në 2.071 (Figura 3.1) dhe ai i pasigurisë bëhet −1.001. Box-Cox e afron skewness më shumë (Figura 3.2): 0.273 për `individualCount`, 0.069 për `elevation` dhe −0.190 për pasigurinë. Asnjë transformim nuk e bën shpërndarjen normale: të 12 versionet e krahasuara refuzohen nga të tria testet. Vendimi është që `log1p` mbetet, sepse notebook-u 04 e përdor për `individualCount` dhe `coordinateUncertaintyInMeters`. Testet në vazhdim janë joparametrike dhe koeficienti i vendimit për korrelacionin është Spearman. [Box-Cox dhe Yeo-Johnson kundrejt log1p](eda_boxcox.md)

![individualCount pas log1p](figures/06_normaliteti_individualCount_log1p.png)

*Figura 3.1. `individualCount` pas `log1p`: histogram me KDE (majtas) dhe QQ-plot kundrejt normales (djathtas). Boshti x është `log1p` i numrit të individëve për regjistrim. Pikat e QQ-plot-it largohen nga vija, prandaj shpërndarja nuk është normale. Skewness është 2.071 pas `log1p`, kundrejt 26.630 para tij.*

![QQ-plot para dhe pas Box-Cox](figures/06_boxcox_qq.png)

*Figura 3.2. QQ-plot për `individualCount`, `elevation` dhe `coordinateUncertaintyInMeters` para (majtas) dhe pas Box-Cox (djathtas). Para transformimit vlerat janë në njësinë e kolonës (individë, m, m). Pas Box-Cox nuk kanë njësi. |skewness| bie nën 1 (0.273, 0.069 dhe −0.190), por pikat mbeten larg vijës dhe të 12 versionet e krahasuara refuzohen nga të tria testet.*

### 3.3 Korrelacioni

Pearson, Spearman dhe Kendall u llogaritën për regjistrimet (Figura 3.3) dhe për agregatet e 38 komunave (Figura 3.4). U lanë jashtë 4 çifte që janë e njëjta madhësi në dy forma, si `individualCount` me `individualCount_log1p`. Mbetën 110 çifte, 75 te regjistrimet dhe 35 te komunat. Për 87 çifte |Pearson − Spearman| ≤ 0.2, dhe aty lidhja monotone mund të përshkruhet edhe si lineare. Për 23 çifte diferenca është mbi 0.2, 19 te komunat dhe 4 te regjistrimet. [Korrelacioni](eda_korrelacioni.md)

![Korrelacioni mes kolonave të matjes, regjistrime](figures/06_korrelacioni_regjistrime.png)

*Figura 3.3. Heatmap i korrelacionit (Pearson, Spearman dhe Kendall) mes 13 kolonave të matjes, niveli i regjistrimeve. Blu e errët është koeficient pozitiv, kafe negativ dhe e bardhë afër 0, në shkallën −1 deri 1. Çifti më i fortë është `year` × `coordinateUncertaintyInMeters`: Spearman −0.583, Pearson −0.033.*

![Korrelacioni mes madhësive të komunave](figures/06_korrelacioni_komuna.png)

*Figura 3.4. Heatmap i korrelacionit mes 9 madhësive të 38 komunave, me të njëjtën shkallë dhe ngjyra si Figura 3.3. `regjistrime` dhe `perqindja_e_regjistrimeve` janë e njëjta madhësi në dy forma, prandaj Pearson mes tyre është 1.000.*

Çifti më i fortë te regjistrimet është `year` × `coordinateUncertaintyInMeters`: Spearman −0.583 dhe Pearson −0.033, për n = 13,795. Regjistrimet e reja kanë pasiguri më të vogël të koordinatës. Pearson e fsheh këtë, sepse pak vlera shumë të mëdha e tërheqin. Pas `log1p` te të dyja kolonat Pearson bëhet −0.472, dhe pa 47 rreshtat jashtë 3 · IQR −0.446.

Te komunat çifti më i fortë është `regjistrime` × `specie_unike`: Spearman 0.938 dhe Pearson 0.429. Pas `log1p` Pearson është 0.922, dhe pa Graçanicën 0.836. Pra pasuria e specieve rritet me përpjekjen, por një komunë e vetme e bën lidhjen lineare të duket më e dobët.

Për çdo çift me diferencë mbi 0.2 u provuan dy shpjegime: shkalla (`log1p`) dhe vlerat ekstreme (jashtë 3 · IQR). 15 çifte e ulin diferencën në gjysmë ose më shumë me të dyja provat, 6 vetëm me `log1p`, 2 vetëm me heqjen e skajeve, dhe asnjë çift pa asnjërën. Te `regjistrime_te_kercenuara` × `regjistrime_per_1000_banore`, Pearson bie nga 0.838 në 0.066 kur hiqet Graçanica. Në 19 çiftet e komunave, pika më ndikuese është Graçanica te 13 çifte dhe Prishtina te 4.

### 3.4 Testet

Testet janë joparametrike. Për madhësinë e efektit përdoren ε² = H / (n − 1) për Kruskal-Wallis, me pragjet 0.01, 0.06 dhe 0.14, dhe r = 2U / (n1 n2) − 1 për Mann-Whitney, me pragjet 0.10, 0.30 dhe 0.50. Figura 3.5 tregon lartësinë sipas grupit biologjik dhe sipas zonës së mbrojtur. [Testet e diferencave](eda_diferencat.md)

![Lartësia sipas grupit biologjik dhe zonës së mbrojtur](figures/06_diferencat.png)

*Figura 3.5. Lartësia (m) sipas grupit biologjik (majtas) dhe brenda ose jashtë zonës së mbrojtur (djathtas). Kutia shkon nga Q1 te Q3, vija e zezë është mediana dhe mustaqet shkojnë deri në 1.5 · IQR, pa pika të jashtme. Numrat nën emra janë rreshtat me lartësi të njohur. Medianat sipas grupit: Insekte 605 m, Bimë 639.6 m, Kërpudha 2,173 m.*

**Lartësia sipas grupit biologjik.** Kruskal-Wallis përdor 6,148 rreshta në 3 grupe: Insekte, Bimë dhe Kërpudha. Zogjtë (0 lartësi të njohura), «E panjohur» (3) dhe «Tjera» (17) kanë më pak se 20 vlera dhe nuk hyjnë. Rezultati është H = 1,622.6, ε² = 0.264, e fortë. Medianat janë 605 m te insektet, 639.6 m te bimët dhe 2,173 m te kërpudhat. Dunn me korrigjimin Holm tregon se dallimi është te kërpudhat: Insekte kundrejt Kërpudha r = −0.970 dhe Bimë kundrejt Kërpudha r = −0.877, të dyja të forta. Insekte kundrejt Bimë ka r = −0.080, e papërfillshme.

**Lartësia brenda dhe jashtë zonës së mbrojtur.** Mann-Whitney mbi 6,168 rreshta jep r = 0.908, e fortë, me mediana 1,856 m brenda dhe 588 m jashtë. Ky krahasim përzien grupet, sepse 643 nga 657 kërpudha me lartësi janë brenda zonës. Brenda grupeve diferenca mbetet: te insektet r = 0.795 (mediana 1,221 m brenda dhe 588 m jashtë), te bimët r = 0.898 (1,768 m brenda dhe 586 m jashtë). Kërpudhat kanë më pak se 20 rreshta jashtë zonës dhe nuk kanë test të veçantë.

**Tabelat e kryqëzuara.** Testi është χ² i Pearson-it pa korrigjimin e Yates-it. Vendimi mbështetet te V me pragjet e Cohen-it për df* = min(r − 1, c − 1). Përbërja e tabelave është te Figura 3.6 dhe rezultati i testit te Tabela 3.4. [Tabelat e kryqëzuara dhe χ²](eda_chi2.md)

![Tabelat e kryqëzuara: përbërja e çdo kolone](figures/06_chi2.png)

*Figura 3.6. Tri tabela të kryqëzuara. Numri në çdo qelizë është numri i regjistrimeve, ndërsa ngjyra është përqindja brenda kolonës. Brenda rajonit Prishtinë / Priština zogjtë janë 87.9% e regjistrimeve, kundrejt 61.4% në të gjithë tabelën (V = 0.318, e fortë). Për `is_threatened` × `in_protected_area` V është 0.035, e papërfillshme.*

*Tabela 3.4. Testi χ² dhe Cramér's V për tri tabelat e kryqëzuara.*

| Çifti | χ² | V | Interpretimi |
| --- | ---: | ---: | --- |
| `taxon_group` × `district` | 23,424.9 | 0.318 | E fortë |
| `is_threatened` × `in_protected_area` | 36.5 | 0.035 | E papërfillshme |
| `basisOfRecord` × `period` | 4,007.7 | 0.301 | E mesme, mbi tabelën e bashkuar |

Nga 28,532 regjistrimet e zogjve, 22,475 janë në Prishtinë / Priština. Brenda atij rajoni zogjtë janë 87.9% e regjistrimeve, kundrejt 61.4% në të gjithë tabelën. Për speciet e kërcënuara, 63.6% e regjistrimeve janë brenda zonës së mbrojtur, kundrejt 51.7% të regjistrimeve jo të kërcënuara. Diferenca është e vogël, V = 0.035, dhe p është i vogël vetëm sepse n është i madh. Te `basisOfRecord` × `period`, 96.2% e regjistrimeve të 2020–2026 janë `HUMAN_OBSERVATION`, kundrejt 17.2% para vitit 1950. Tabela e plotë ka pritje nën 5 në 15 nga 42 qeliza, prandaj bashkimi i kategorive të rralla bëhet vetëm për këtë test.

### 3.5 Distancat dhe ngjashmëria

#### Distancat L1, L2 dhe L∞

Profilet janë 38 komuna me 11 veti të standardizuara, të njëjtat si te PCA. Ka 703 çifte. Distancat u llogaritën me NumPy dhe u verifikuan me SciPy, me diferencë më të madhe 7.1e-15. Matricat janë te Figura 3.7 dhe çiftet e skajshme te Tabela 3.5. [Distancat](eda_distancat.md)

![Distancat L1, L2 dhe L∞ mes komunave](figures/06_distancat.png)

*Figura 3.7. Matricat e distancave L1, L2 dhe L∞ mes 38 komunave, mbi 11 veti të standardizuara. Ngjyra e errët është distancë më e madhe dhe çdo panel ka shkallën e vet. Çifti më i afërt është Rahovec – Gllogoc dhe më i largët Graçanicë – Mamushë, te të tri metrikat.*

*Tabela 3.5. Çifti më i afërt dhe më i largët i komunave sipas metrikës.*

| Metrika | Çifti më i afërt | Çifti më i largët |
| --- | --- | --- |
| Manhattan (L1) | Rahovec – Gllogoc (2.437) | Graçanicë – Mamushë (26.383) |
| Euklidiane (L2) | Rahovec – Gllogoc (0.819) | Graçanicë – Mamushë (10.418) |
| Chebyshev (L∞) | Rahovec – Gllogoc (0.385) | Graçanicë – Mamushë (5.288) |

Të tria metrikat japin të njëjtin çift më të afërt dhe më të largët. Renditja e çifteve të tjera ndryshon: Spearman është 0.962 mes L1 dhe L2, 0.865 mes L2 dhe L∞, dhe 0.724 mes L1 dhe L∞. Lipjan – Istog është çifti i 58-të te L1 dhe i 584-ti te L∞. L∞ sheh vetëm diferencën më të madhe, te «Tjera» (3.611), që mban 62% të shumës L1.

Raporti L1/L2 rritet me numrin e dimensioneve (Figura 3.8). Te matrica komunë × specie (38 × 4,095, `log1p` i numrit të regjistrimeve) ai është 1.006 për d = 2 dhe 19.402 për d = 4,095, ndërsa kufiri i sipërm √d është 63.992. Mbi 11 vetitë e standardizuara kufiri √11 është 3.32 dhe L1 me L2 nuk e ndërrojnë skajin. [Raporti L1/L2](eda_l1_l2_dimensionet.md)

![L1/L2 sipas numrit të dimensioneve](figures/06_l1_l2_dimensionet.png)

*Figura 3.8. Raporti mesatar L1/L2 sipas numrit të dimensioneve d, me kufirin e poshtëm 1 dhe kufirin e sipërm √d. Raporti rritet nga 1.006 (d = 2) në 19.402 (d = 4,095) dhe mbetet nën √d, që për d = 4,095 është 63.992.*

Pesë masa plotësojnë simetrinë, diagonalen 0, pozitivitetin dhe mosbarazimin e trekëndëshit mbi të gjitha 54,872 treshet e renditura: L1, L2, L∞, distanca Jaccard dhe 1 − SMC. Tri të tjerat nuk janë metrika në këto matrica: L2 në katror ka 6,252 shkelje, 1 − cosine 2,030 dhe 1 − Pearson 1,968. [Vetitë metrike](eda_vetite_e_distances.md)

#### Jaccard, SMC dhe cosine

Matrica binare e pranisë është 38 × 4,095, ku 4,095 është numri i specieve jo-bosh që kanë komunë. 7.3% e qelizave janë 1. Distanca e llogaritur me dorë dhe `pdist(metric="jaccard")` ndryshojnë më së shumti 1.11e-16. 35 çifte komunash kanë ngjashmëri 0 (Figura 3.9). [Jaccard](eda_jaccard.md)

![Ngjashmëria Jaccard mes komunave](figures/06_jaccard.png)

*Figura 3.9. Matrica Jaccard 38 × 38 e komunave, nga matrica binare e pranisë së specieve (38 × 4,095). Ngjyra e errët është ngjashmëri më e lartë. Çifti më i ngjashëm është Graçanicë – Fushë Kosovë, 0.378, dhe 35 çifte kanë ngjashmëri 0.*

Çifti më i ngjashëm është Graçanicë – Fushë Kosovë me ngjashmëri 0.378, pastaj Fushë Kosovë – Skenderaj (0.307) dhe Fushë Kosovë – Obiliq (0.301). Çiftet më të ndryshme janë të gjitha me Mamushën, e cila ka 1 specie dhe 1 regjistrim, dhe kanë ngjashmëri 0.000. Kjo është pasojë e përpjekjes, jo vetëm e përbërjes së specieve. Bashkimi me një komunë të madhe mbetet i madh, prandaj Jaccard bie edhe kur specia e vetme është e pranishme te tjetra.

SMC kundrejt Jaccard (Figura 3.10): mediana e SMC është 0.918 dhe ajo e Jaccard 0.087. SMC e numëron mungesën e përbashkët (`f00`) si ngjashmëri. Në një matricë ku shumica e qelizave janë 0, ajo është gjendja e zakonshme dhe jo një ngjashmëri biologjike. Për praninë e specieve mbahet Jaccard. 702 çifte nuk e kanë të njëjtën renditje me të dyja masat. [SMC kundrejt Jaccard](eda_smc_jaccard.md)

![SMC kundrejt Jaccard](figures/06_smc_jaccard.png)

*Figura 3.10. SMC kundrejt Jaccard për 703 çiftet e komunave. Mediana e SMC është 0.918 dhe e Jaccard 0.087, sepse 92.7% e qelizave të matricës janë 0 dhe SMC e numëron mungesën e përbashkët si ngjashmëri.*

Cosine me prani binare ka Spearman 0.966 me Jaccard. Me `log1p` bie në 0.881 dhe me numrat origjinalë në 0.619. Te Podujeva dhe Vitia Jaccard është 0.056, kurse cosine me numra është 0.844, sepse *Gyps fulvus* jep 59.0% të prodhimit skalar. Për përbërjen e specieve mbahet varianti binar. [Cosine](eda_cosine.md)

#### Ngjashmëria për atributet e thjeshta

Tabela është në nivel specie dhe ka tri atribute: `taxon_group` (nominal), `iucnRedListCategory` (ordinal, LC < NT < VU < EN < CR) dhe mediana e `elevation` (raport). Nga 4,095 speciet, 176 i kanë të tria atributet (93 insekte, 78 bimë, 3 kërpudha dhe 2 të tjera). Speciet NE (3,308), DD (11) dhe EX (1) nuk hyjnë në renditje. Zogjtë nuk kanë asnjë lartësi të njohur dhe nuk hyjnë. Ka 18 çifte me s = 1 sipas të treve nga 15,400. Hendeku i medianave të lartësisë është 2,086.32 m. Pa normalizim, s = 1 / (1 + d) ka medianë 0.0029, dhe 81.1% e çifteve kanë s < 0.01. Me normalizim mediana është 0.859 (Figura 3.11). [Ngjashmëria](eda_ngjashmeria.md)

![Ngjashmëria e specieve sipas lartësisë](figures/06_ngjashmeria.png)

*Figura 3.11. Ngjashmëria e specieve sipas lartësisë, me formulën 1 / (1 + d) mbi metrat e papërpunuara dhe me normalizim min–max. Majtas: ngjashmëria sipas distancës d (m), me vijën vertikale te mediana e d. Djathtas: shpërndarja e ngjashmërisë për 15,400 çiftet. Pa normalizim mediana është 0.0029, me normalizim 0.859.*

### 3.6 PCA

PCA eksploruese përdor 38 komuna dhe 11 veti: regjistrimet, speciet unike, speciet/km², regjistrimet për 1,000 banorë, përqindjen e specieve të kërcënuara dhe gjashtë përpjesëtimet e grupeve. Pesë të parat kalojnë në `log1p`, pastaj të gjitha në Z-score. Dy komponentët e parë shpjegojnë 53.6% të variancës, PC1 33.0% dhe PC2 20.7% (Figura 3.12). Katër komponentë kanë variancë mbi 1 dhe bashkë shpjegojnë 77.0%. [PCA eksploruese](eda_pca.md)

![Profilet e komunave: përpjekja dhe përqindja e grupeve](figures/06_pca_biplot.png)

*Figura 3.12. Biplot i PCA-së mbi 38 komuna dhe 11 veti. Pikat janë komunat dhe shigjetat janë ngarkesat e vetive. PC1 (33.0%) është përpjekja e mbledhjes dhe PC2 (20.7%) është profili i zogjve. Bashkë shpjegojnë 53.6% të variancës.*

PC1 është përpjekja e mbledhjes. Peshat më të mëdha janë regjistrimet për 1,000 banorë (+0.464), speciet/km² (+0.463), regjistrimet (+0.453) dhe speciet unike (+0.400). Graçanica ka +4.27 (14,563 regjistrime, 787.79 për 1,000 banorë) dhe Mamusha −4.57, sepse ka 1 regjistrim. PC2 është profili i zogjve: pesha është +0.572 te zogjtë dhe −0.447 te insektet. Kllokoti ka +4.52, sepse 92.3% e 13 regjistrimeve janë zogj. Përqindja e kërcënuara aty është 7.69%, nga një specie në 13, prandaj nuk është e qëndrueshme.

PC2 i ri lidhet me PC1 të PCA-së së Pjesës I me korrelacion +0.859. Pra boshti i zogjve, që në Pjesën I ishte i pari, tani është i dyti, pas përpjekjes.

### 3.7 Klasterët

K-Means dhe Ward u provuan për k nga 2 deri në 8 mbi të njëjtat 11 veti. K-Means përdor `random_state = 42` dhe `n_init = 10`. Silhouette është më e larta te k = 2, 0.235, dhe bie në 0.209 te k = 3 (Figura 3.13). Kjo është ndarje e dobët. Elbow nuk ka qoshe: inertia zbret nga 311.4 te k = 2 në 128.5 te k = 8. Hapi i fundit i dendrogramit është 5.69, kundrejt 0.08 për hapin para tij (Figura 3.14). Figura 3.15 i tregon dy klasterët mbi komponentët e PCA-së. [Klasterët](eda_klasteret.md)

![Elbow dhe silhouette për k nga 2 deri në 8](figures/06_klasteret_k.png)

*Figura 3.13. Zgjedhja e k për klasterët e komunave. Majtas: inertia e K-Means, që zbret nga 311.4 te k = 2 në 128.5 te k = 8 pa qoshe të qartë. Djathtas: silhouette e K-Means dhe Ward. Më e larta për K-Means është te k = 2, 0.235. Vija vertikale shënon k = 2, të zgjedhurin.*

![Dendrogrami Ward i 38 komunave](figures/06_klasteret_dendrogram.png)

*Figura 3.14. Dendrogrami Ward i 38 komunave. Dy degët kryesore janë klasteri 1 (përpjekje më e lartë, blu e errët) dhe klasteri 2 (përpjekje më e ulët, blu). Hapi i fundit është 5.69, kundrejt 0.08 për hapin para tij.*

![Klasterët mbi dy komponentët e PCA-së](figures/06_klasteret_pca.png)

*Figura 3.15. Klasterët e K-Means (k = 2) mbi dy komponentët e parë të PCA-së. Klasteri 1 (blu e errët) ka 16 komuna me përpjekje më të lartë dhe klasteri 2 (blu) ka 22. Silhouette është 0.235, pra ndarja është e dobët.*

Ward ka silhouette 0.232 te k = 2 dhe përputhet me K-Means në 37 nga 38 komuna. I vetmi ndryshim është Kaçaniku. Ward ka silhouette 0.236 te k = 3, por me një klaster prej 1 komune, prandaj vendimi mbetet k = 2. Tabela 3.6 jep profilin e dy klasterëve.

*Tabela 3.6. Profili i dy klasterëve të K-Means (k = 2).*

| Klasteri | Komuna | Mediana e regjistrimeve | Mediana e specieve | % zogj | % insekte | % bimë |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1, përpjekje më e lartë | 16 | 1,277 | 421 | 33.0 | 42.7 | 10.3 |
| 2, përpjekje më e ulët | 22 | 239.5 | 115.5 | 35.1 | 27.5 | 20.7 |

Zogjtë janë pothuaj të njëjtë në të dy grupet. Ndryshimi i përbërjes është te insektet dhe te bimët. Ky është boshti i PC1: vëllimi i mbledhjes, me bimët në anën e përpjekjes më të ulët. Mamusha mbetet brenda klasterit 2.

### 3.8 Analiza e korrespondencës

Tabela është `district` × `taxon_group`: 7 rajone, 6 grupe dhe 46,456 regjistrime. Mbetja e standardizuar është `(P − rcᵀ) / √(rcᵀ)`, dhe analiza bëhet me SVD. Inercia e plotë është 0.5042 dhe χ² = 23,424.88, i njëjtë me χ² te 3.4. Dy dimensionet e para mbajnë 92.9% të inercisë: 74.8% dhe 18.1% (Figura 3.16). [Analiza e korrespondencës](eda_ca.md)

![Korrespondenca: rajoni dhe grupi biologjik](figures/06_ca.png)

*Figura 3.16. Analiza e korrespondencës e rajoneve dhe grupeve biologjike. Rrathët janë rajonet dhe katrorët janë grupet. Dy dimensionet e para mbajnë 92.9% të inercisë (74.8% dhe 18.1%). Prishtina bie në të njëjtën anë me zogjtë, kundrejt rajoneve të tjera me insektet.*

Dimensioni 1 është Prishtina me zogjtë kundrejt rajoneve të tjera me insektet. Prishtina jep 44.3% të boshtit dhe zogjtë 37.3%, të dyja në anën pozitive. Insektet japin 47.4% të boshtit, në anën negative. Prishtina ka 87.9% zogj, Gjilani 62.4% insekte dhe Mitrovica 60.9%. Dimensioni 2 është Gjakova me kërpudhat. Kërpudhat japin 73.7% të boshtit dhe Gjakova 60.7%. Gjakova ka 18.2% kërpudha, kurse Gjilani 0.1%. Kjo është shpërndarje e regjistrimeve, jo listë e specieve.

### 3.9 Mbi të dhënat finale

Notebook-u 06 u ri-ekzekutua mbi `biodiversity_final.csv` me `EDA_SOURCE=final`. Rezultatet janë te `reports/eda_final/` dhe krahasimi te [EDA mbi të dhënat finale](eda_final.md). Skedari final ka të njëjtat 46,456 rreshta. Ndryshon vetëm `elevation` te 5 rreshta të maskuar, prandaj lartësia njihet në 6,163 rreshta dhe maksimumi bie nga 3,050 m në 2,650 m. Nga 33 CSV të krahasuara, 25 janë identike dhe 8 ndryshojnë, të gjitha te lartësia. Kruskal-Wallis jep H = 1,626.4 dhe ε² = 0.265, Pearson për `year` × `elevation` shkon nga −0.169 në −0.154, dhe Spearman ndryshon më së shumti 0.005. Asnjë etiketë e efektit dhe asnjë vendim nuk ndryshon. PCA, distancat, klasterët, CA, χ², Jaccard dhe SMC janë të njëjta.

### 3.10 Gjetjet kryesore

1. **Asnjë kolonë e matjes nuk është normale.** 13 nga 13 e refuzojnë normalitetin. `individualCount` ka skewness 26.630 dhe `coordinateUncertaintyInMeters` 101.732. Pas `log1p` ato bien në 2.071 dhe −1.001. Prandaj testet janë joparametrike dhe Spearman është koeficienti i vendimit.
2. **Të dhënat tregojnë ku është mbledhur, jo vetëm çfarë ka.** Prishtina ka 25,581 nga 46,456 rreshta (55.1%) dhe zogjtë 28,532 (61.4%). PC1 është përpjekja e mbledhjes dhe shpjegon 33.0% të variancës mes komunave.
3. **Pasuria e specieve ndjek përpjekjen.** Spearman ρ mes regjistrimeve dhe specieve unike mes 38 komunave është 0.938. Pritja është `specie = exp(0.919 + 0.710 · log(regjistrime))`. Pejë, Prizren dhe Deçan janë mbi vijë, Ranillug, Fushë Kosovë dhe Graçanicë nën të.
4. **Pearson e fsheh një lidhje që Spearman e tregon.** `year` × `coordinateUncertaintyInMeters` ka Pearson −0.033 dhe Spearman −0.583 (n = 13,795): regjistrimet e reja kanë pasiguri më të vogël. 23 nga 110 çifte kanë diferencë mbi 0.2, dhe 19 prej tyre janë te komunat.
5. **Lartësia ndan kërpudhat nga të tjerat.** Kruskal-Wallis ka ε² = 0.264. Mediana e kërpudhave është 2,173 m, e insekteve 605 m dhe e bimëve 639.6 m. Brenda zonës së mbrojtur lartësia është më e lartë: mediana 1,856 m kundrejt 588 m jashtë, r = 0.908. Brenda grupeve diferenca mbetet, me r = 0.795 te insektet dhe 0.898 te bimët.
6. **Grupi biologjik lidhet fort me rajonin, kurse statusi i kërcënimit lidhet shumë pak me zonën e mbrojtur.** `taxon_group` × `district` ka V = 0.318 (e fortë), ndërsa `is_threatened` × `in_protected_area` ka V = 0.035 (e papërfillshme), edhe pse p < 0.001. Prishtina ka 87.9% zogj kundrejt 61.4% në total.
7. **Komunat ndahen në dy grupe sipas përpjekjes së mbledhjes, por ndarja është e dobët.** K-Means jep k = 2 me silhouette 0.235, ndarje të dobët: 16 komuna me mediana 1,277 regjistrime dhe 22 me 239.5. Zogjtë janë 33.0% dhe 35.1%, kurse ndryshojnë insektet (42.7% kundrejt 27.5%) dhe bimët (10.3% kundrejt 20.7%). Graçanicë – Mamushë është çifti më i largët te L1, L2 dhe L∞ (26.383, 10.418, 5.288).
8. **Zgjedhja e masës ndryshon përgjigjen.** Mediana e SMC është 0.918 dhe e Jaccard 0.087, sepse matrica 38 × 4,095 ka vetëm 7.3% njësha. Cosine me numrat origjinalë ka Spearman vetëm 0.619 me Jaccard. L1/L2 rritet nga 1.006 në 19.402 kur dimensionet shkojnë nga 2 në 4,095. Pesë masa janë metrika në këto matrica dhe tri nuk janë.
