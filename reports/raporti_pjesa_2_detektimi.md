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
