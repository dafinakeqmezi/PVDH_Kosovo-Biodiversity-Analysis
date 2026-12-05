# PCA eksploruese

**Autor:** Jeta Syla
**Data:** 05.12.2026

Hyrja është profili i 38 komunave. Pesë vetitë janë ato të 25 nëntorit: regjistrimet, speciet unike, speciet/km², regjistrimet për 1,000 banorë dhe përqindja e specieve të kërcënuara (`specie_te_kercenuara` / `specie_unike` × 100). Ato kalojnë në `log1p`, pastaj në Z-score me pjesëtues 38, si te distanca Mahalanobis. Gjashtë përqindjet e `taxon_group` janë përpjesëtimet e `regjistrime_*`, pastaj i njëjti Z-score. Ato nuk kalojnë në `log1p`, sepse kështu është bërë PCA e Pjesës I dhe përqindja e standardizuar është e njëjta kolonë me përpjesëtimin e standardizuar. PCA përdor `svd_solver="full"`. Shenja e komponentit është drejtim.

## Vendimi

Dy komponentët e parë shpjegojnë 53.6% të variancës. PC1 është përpjekja e mbledhjes. PC2 është profili i zogjve, boshti që në Pjesën I ishte PC1.

| Vetia | PC1 | PC2 |
| --- | ---: | ---: |
| Regjistrime | +0.453 | -0.125 |
| Specie unike | +0.400 | -0.243 |
| Specie / km² | +0.463 | -0.105 |
| Regjistrime / 1,000 banorë | +0.464 | -0.124 |
| % e kërcënuara | +0.085 | +0.407 |
| Zogj | +0.212 | +0.572 |
| Insekte | -0.108 | -0.447 |
| Bimë | -0.307 | -0.131 |
| Kërpudha | +0.164 | -0.200 |
| Tjera | -0.109 | -0.172 |
| E panjohur | -0.085 | -0.346 |

| Komponenti | Varianca | Pjesa | Kumulative |
| --- | ---: | ---: | ---: |
| PC1 | 3.724 | 0.330 | 0.330 |
| PC2 | 2.336 | 0.207 | 0.536 |
| PC3 | 1.579 | 0.140 | 0.676 |
| PC4 | 1.061 | 0.094 | 0.770 |
| PC5 | 0.899 | 0.080 | 0.850 |
| PC6 | 0.766 | 0.068 | 0.917 |
| PC7 | 0.468 | 0.041 | 0.959 |
| PC8 | 0.265 | 0.023 | 0.982 |
| PC9 | 0.157 | 0.014 | 0.996 |
| PC10 | 0.043 | 0.004 | 1.000 |
| PC11 | 0.000 | 0.000 | 1.000 |

PC1 (33.0%) peshon te regjistrimet për 1,000 banorë (+0.464), speciet/km² (+0.463), regjistrimet (+0.453) dhe speciet unike (+0.400). Përqindja e kërcënuara është +0.085. Nga grupet, bimët kanë peshën më të madhe, -0.307. Rezultat i lartë do të thotë më shumë regjistrime dhe specie se mesatarja. Graçanica është +4.27: 14,563 regjistrime dhe 787.79 regjistrime për 1,000 banorë. Ranillugu është +2.98, me 392.18 regjistrime për 1,000 banorë. Mamusha është -4.57, sepse ka 1 regjistrim.

PC2 (20.7%) ka peshë +0.572 te zogjtë dhe +0.407 te përqindjes së kërcënuara. Insektet janë -0.447 dhe «E panjohur» është -0.346. Rezultat i lartë do të thotë më shumë zogj se mesatarja. Kllokoti është +4.52: 92.3% e 13 regjistrimeve janë zogj dhe 1 nga 13 speciet është e kërcënuar, pra 7.69%. Kjo është vlera maksimale e asaj përqindjeje. Më 25 nëntor u tha që kjo përqindje nuk është e qëndrueshme, sepse vjen nga një specie në 13 regjistrime. Graçanica dhe Fushë Kosova qëndrojnë lart edhe këtu, me 98.54% dhe 98.0% zogj. Kamenica ka 80.7% insekte dhe Leposaviqi 81.2%, prandaj qëndrojnë në anën tjetër. Zveçani ka 73.0% insekte.

PC3 peshon te Tjera (+0.619); PC4 peshon te Kërpudha (+0.783). Detyra kërkon interpretimin e dy të parëve. Katër komponentë kanë variancë mbi 1 dhe bashkë shpjegojnë 77.0%. Komponenti i fundit është 0.000, sepse gjashtë përqindjet mblidhen në 100.

## Krahasimi me PCA-në e Pjesës I

PCA e Pjesës I, versioni mbi të dhënat e pastra, përdor vetëm gjashtë përqindjet. PC1 atje është zogjtë, PC2 insektet, PC3 kërpudhat. Tri të parët shpjegojnë 76.9% dhe PC6 është 0.

Këtu PC1 i komunave ka korrelacion +0.447 me PC1 e Pjesës I dhe +0.252 me PC2 e Pjesës I. PC2 i ri ka korrelacion +0.859 me PC1 e Pjesës I. Kosiniusi i peshave të gjashtë grupeve, mes PC2 të ri dhe PC1 të Pjesës I, është +0.966.

Graçanica del në skaj në të dyja analizat. Në Pjesën I është +3.201 te PC1 sepse 98.54% e regjistrimeve janë zogj. Këtu është +4.27 te PC1 sepse ka vëllimin më të madh, 787.79 regjistrime për 1,000 banorë. Juniku në Pjesën I është komunë kërpudhash te PC3 (+3.206). Këtu është +2.38 te PC1 sepse speciet/km² janë 3.368, maksimumi i 38 komunave, edhe pse zogjtë janë vetëm 34.7%. Mamusha në Pjesën I është +3.346 te PC2 sepse i vetmi regjistrim është insekt. Këtu ai fakt e çon te fundi i PC1, jo te një bosht insektesh.

Fushë Kosova, Graçanica, Mamusha dhe Kllokoti janë katër komunat mbi pragun e Mahalanobis më 25 nëntor. Këtu dalin në skajet: dy të parat lart te përpjekja dhe te zogjtë, Mamusha poshtë te përpjekja, Kllokoti lart te PC2 për shkak të përqindjes së kërcënuara.

Z-score i gjashtë përqindjeve përputhet me `matrica_pca_komuna_taxon_v2.csv`. Shuma e `regjistrime_*` përputhet me `regjistrime` te `agg_municipality_v2.csv`. Minimumi, mediana dhe maksimumi i pesë vetive përputhen me tabelën e 25 nëntorit.

Figura është `reports/figures/06_pca_biplot.png`. Shigjeta është loading i PC1 dhe PC2, e shumëzuar me një konstante që të hyjë në të njëjtin grafik me komunat. Gjatësia krahasohet mes shigjetave. Asnjë rresht i të dhënave të përpunuara nuk u ndryshua.
