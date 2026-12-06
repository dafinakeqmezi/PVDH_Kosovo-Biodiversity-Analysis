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
