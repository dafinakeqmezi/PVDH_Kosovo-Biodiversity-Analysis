# Korrelacioni

**Autor:** Jeta Syla
**Data:** 03.12.2026

## Vendimi

Koeficienti që përdoret për vendim është Spearman. Seksioni 4 e refuzon normalitetin për shumicën e kolonave të matjes, prandaj Pearson nuk është supozimi i duhur. Spearman ruan renditjen dhe nuk kërkon normalitet. Kendall është në tabelë sepse përdor të njëjtën renditje dhe ndikohet më pak nga distanca mes rendeve. Pearson mbetet në tabelë si përshkrim i lidhjes lineare.

`perqindja_e_regjistrimeve` është e njëjta madhësi me `regjistrime`, e shkallëzuar me totalin. Pearson mes tyre është 1.000. Spearman dhe Kendall mbeten pak nën 1 sepse dy çifte komunash kanë të njëjtin numër regjistrimesh.

Heatmap-et janë [`06_korrelacioni_regjistrime.png`](figures/06_korrelacioni_regjistrime.png), për 13 kolonat e matjes të nivelit të regjistrimeve, dhe [`06_korrelacioni_komuna.png`](figures/06_korrelacioni_komuna.png), për 9 madhësitë e 38 komunave. Secila ka tri panele, Pearson, Spearman dhe Kendall, me të njëjtën shkallë nga −1 deri në 1.

## Pearson kundrejt Spearman

Tabela vjen nga `reports/eda_korrelacioni.csv`. Për secilin nivel u mor trekëndëshi i sipërm i matricës (`np.triu`, k = 1). U lënë jashtë 4 çifte që janë e njëjta madhësi në dy forma: `individualCount` me `individualCount_log1p`, `coordinateUncertaintyInMeters` me `coordinateUncertaintyInMeters_log1p`, `regjistrime` me `perqindja_e_regjistrimeve` dhe `year` me `decade`. Mbeten 110 çifte: 75 te regjistrimet dhe 35 te komunat. Spearman mbetet koeficienti i vendimit.

### Çifti më i fortë

- **Regjistrimet:** `year` × `coordinateUncertaintyInMeters`, Spearman −0.583, Pearson −0.033, n = 13,795. Regjistrimet e reja kanë pasiguri më të vogël të koordinatës. Pearson e fsheh këtë, sepse pak vlera shumë të mëdha e tërheqin. `year` × `coordinateUncertaintyInMeters_log1p` ka të njëjtin Spearman (−0.583), sepse `log1p` e ruan renditjen; atje Pearson është −0.475. Sipas Pearson, çifti më i fortë është `decimalLongitude` × `elevation` (−0.614, Spearman −0.582): këtu të dy koeficientet përputhen.
- **Komunat:** `regjistrime` × `specie_unike`, Spearman 0.938, Pearson 0.429, pas `log1p` Pearson 0.922, n = 38. Sipas rregullit, maksimumi i trekëndëshit është `specie_unike` × `perqindja_e_regjistrimeve` (0.938). Ai është i njëjti çift, sepse `perqindja_e_regjistrimeve` është `regjistrime` e pjesëtuar me totalin dhe e rrumbullakosur, prandaj çifti emërohet me `regjistrime`. Pa Graçanicë Pearson është 0.836. Sipas Pearson, çifti më i fortë është `regjistrime` × `regjistrime_te_kercenuara` (0.937, Spearman 0.804).

### Diferenca

87 nga 110 çifte kanë |Pearson − Spearman| ≤ 0.2. Aty lidhja monotone mund të përshkruhet edhe si lineare. 23 çifte kanë diferencë mbi 0.2: 19 te komunat dhe 4 te regjistrimet.

Për çdo çift me diferencë mbi 0.2 u bënë dy prova. Te e para, Pearson llogaritet pas `log1p` të të dy kolonave. Spearman nuk ndryshon, sepse `log1p` ruan renditjen. Te e dyta, hiqen rreshtat jashtë 3 · IQR në cilëndo nga dy kolonat, dhe Pearson me Spearman llogariten përsëri. Te komunat, e dyta përfshin edhe heqjen e një komune të vetme, asaj që e ndryshon më shumë Pearson-in. Shpjegimi vlen kur prova e ul diferencën në gjysmë ose më shumë. 15 çifte i plotësojnë të dyja, 6 vetëm `log1p`, 2 vetëm heqjen e skajeve dhe 0 asnjërën. Dy provat nuk janë të pavarura: `log1p` ul edhe tërheqjen e vlerave më të mëdha.

3 çifte te komunat kanë Pearson më të lartë se Spearman në vlerë absolute. Aty një komunë e madhe e fryn Pearson-in, jo e kundërta. Te `regjistrime_te_kercenuara` × `regjistrime_per_1000_banore`, Pearson bie nga 0.838 në 0.066 kur hiqet Graçanicë. Në 19 çiftet e komunave, pika më ndikuese është Graçanicë te 13 çifte dhe Prishtinë te 4. 4 nga 19 çiftet përmbajnë `perqindja_e_regjistrimeve`, prandaj përsëriten.

| Niveli | Çifti | n | Pearson | Spearman | Diferenca | Pearson pas log1p | Pearson pa skajet (rreshta të hequr) | Pearson pa komunën më ndikuese | Shpjegimi |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| regjistrime | `year` × `coordinateUncertaintyInMeters` | 13795 | −0.033 | −0.583 | 0.550 | −0.472 | −0.446 (−47) | – | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |
| regjistrime | `coordinateUncertaintyInMeters` × `decade` | 13795 | −0.034 | −0.547 | 0.513 | −0.467 | −0.420 (−18) | – | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |
| regjistrime | `month` × `coordinateUncertaintyInMeters` | 13783 | +0.027 | +0.394 | 0.367 | +0.343 | +0.395 (−7) | – | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |
| regjistrime | `day` × `coordinateUncertaintyInMeters` | 13657 | +0.020 | +0.344 | 0.323 | +0.219 | +0.288 (−15) | – | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |
| komuna | `specie_te_kercenuara` × `regjistrime_te_kercenuara` | 38 | +0.152 | +0.925 | 0.773 | +0.800 | +0.879 (−4) | Graçanicë: +0.582 | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |
| komuna | `specie_unike` × `regjistrime_per_1000_banore` | 38 | +0.111 | +0.700 | 0.589 | +0.605 | +0.631 (−5) | Graçanicë: +0.185 | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |
| komuna | `specie_unike` × `regjistrime_te_kercenuara` | 38 | +0.123 | +0.704 | 0.581 | +0.580 | +0.610 (−5) | Graçanicë: +0.426 | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |
| komuna | `specie_unike` × `perqindja_e_regjistrimeve` | 38 | +0.429 | +0.938 | 0.509 | +0.691 | +0.944 (−5) | Graçanicë: +0.836 | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |
| komuna | `regjistrime` × `specie_unike` | 38 | +0.429 | +0.938 | 0.509 | +0.922 | +0.944 (−5) | Graçanicë: +0.836 | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |
| komuna | `regjistrime_te_kercenuara` × `siperfaqja_njesise_km2` | 38 | −0.136 | +0.268 | 0.403 | +0.191 | +0.346 (−4) | Graçanicë: +0.093 | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |
| komuna | `specie_te_kercenuara` × `regjistrime_per_1000_banore` | 38 | +0.026 | +0.418 | 0.392 | +0.363 | +0.162 (−3) | Prishtinë: +0.059 | Monotone, jo lineare: vetëm log1p e afron Pearson-in |
| komuna | `regjistrime` × `specie_te_kercenuara` | 38 | +0.421 | +0.786 | 0.365 | +0.696 | +0.705 (−4) | Graçanicë: +0.837 | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |
| komuna | `specie_te_kercenuara` × `perqindja_e_regjistrimeve` | 38 | +0.421 | +0.784 | 0.363 | +0.676 | +0.705 (−4) | Graçanicë: +0.837 | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |
| komuna | `specie_unike` × `popullsia_2024` | 38 | +0.557 | +0.233 | 0.324 | +0.406 | −0.088 (−3) | Prishtinë: +0.385 | Vlera ekstreme: vetëm heqja e skajeve e afron Pearson-in |
| komuna | `specie_te_kercenuara` × `popullsia_2024` | 38 | +0.700 | +0.396 | 0.304 | +0.448 | +0.534 (−1) | Prishtinë: +0.534 | Bisht i gjatë e fryn Pearson-in: vetëm log1p e afron |
| komuna | `regjistrime_te_kercenuara` × `regjistrime_per_1000_banore` | 38 | +0.838 | +0.542 | 0.296 | +0.568 | +0.317 (−5) | Graçanicë: +0.066 | Bisht i gjatë e fryn Pearson-in: vetëm log1p e afron |
| komuna | `specie_per_km2` × `perqindja_e_regjistrimeve` | 38 | +0.501 | +0.760 | 0.259 | +0.699 | +0.544 (−4) | Junik: +0.567 | Monotone, jo lineare: vetëm log1p e afron Pearson-in |
| komuna | `regjistrime` × `siperfaqja_njesise_km2` | 38 | +0.043 | +0.301 | 0.258 | +0.525 | +0.411 (−4) | Graçanicë: +0.379 | Vlera ekstreme: vetëm heqja e skajeve e afron Pearson-in |
| komuna | `regjistrime` × `specie_per_km2` | 38 | +0.501 | +0.758 | 0.258 | +0.673 | +0.544 (−4) | Junik: +0.567 | Monotone, jo lineare: vetëm log1p e afron Pearson-in |
| komuna | `siperfaqja_njesise_km2` × `perqindja_e_regjistrimeve` | 38 | +0.043 | +0.299 | 0.257 | +0.243 | +0.411 (−4) | Graçanicë: +0.380 | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |
| komuna | `regjistrime_te_kercenuara` × `popullsia_2024` | 38 | +0.028 | +0.267 | 0.240 | +0.301 | +0.107 (−4) | Graçanicë: +0.456 | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |
| komuna | `specie_per_km2` × `regjistrime_per_1000_banore` | 38 | +0.570 | +0.804 | 0.234 | +0.827 | +0.621 (−2) | Graçanicë: +0.657 | Monotone, jo lineare: vetëm log1p e afron Pearson-in |
| komuna | `popullsia_2024` × `specie_per_km2` | 38 | −0.010 | −0.240 | 0.230 | −0.189 | −0.194 (−1) | Prishtinë: −0.194 | Të dyja: log1p dhe heqja e skajeve e afrojnë Pearson-in |

### Krahasimi me seksionin 17.2 të 04

Seksioni 17.2 i 04 krahason Pearson dhe Spearman pas heqjes së vlerave IQR për 6 çifte. Nga ata 6, vetëm `coordinateUncertaintyInMeters × year` ka diferencë mbi 0.2 këtu (0.550), dhe është i njëjti çift me `year` × `coordinateUncertaintyInMeters` më sipër. Në 04, pa vlerat IQR Pearson shkon nga −0.033 në −0.464, kurse Spearman nga −0.583 në −0.593. Ndryshimi maksimal i Pearson-it është 0.431 dhe i Spearman-it 0.010. Kjo përputhet me shpjegimin e vlerave ekstreme këtu: heqja e 47 rreshtave jashtë 3 · IQR e con Pearson-in në −0.446. Numri i rreshtave dallon nga 54 vlerat e 04, sepse këtu fshihen rreshtat që dalin jashtë kufirit në cilëndo nga dy kolonat, kurse 04 përdor flamurin e kolonës.

Tre çiftet e tjera të regjistrimeve me diferencë mbi 0.2 përmbajnë të njëjtën kolonë me bisht të gjatë, `coordinateUncertaintyInMeters`. Ato nuk janë në 04, sepse `decade`, `month` dhe `day` nuk janë te 6 çiftet e tij.

Asnjë rresht nuk u ndryshua.
