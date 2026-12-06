# Vetitë metrike të distancave mes komunave

U kontrolluan 8 masa mbi matricat 38 × 38. Distancat L1, L2 dhe L∞ u krahasuan me rillogaritjen mbi 11 vetitë e standardizuara të përdorura para PCA-së në notebook-un 06. I njëjti profil u përdor për L2 në katror, 1 − cosine dhe 1 − Pearson. Distanca Jaccard dhe 1 − SMC bazohen në matricën binare të pranisë së 4,095 specieve. Vlerat e ruajtura të të dyja masave u verifikuan me rillogaritje. [Distancat](eda_distancat.md) · [Profilet e PCA-së](eda_pca.md) · [Jaccard](eda_jaccard.csv) · [SMC](eda_smc_jaccard.csv)

NumPy kontrolloi të gjitha 54,872 treshet e renditura (a, b, c) me broadcasting. Një shkelje numërohet kur d(a, c) − [d(a, b) + d(b, c)] > 10⁻¹⁰. Kolona e pozitivitetit kërkon vlera jonegative në gjithë matricën dhe distancë pozitive mes komunave të ndryshme. Kolona e fundit përshkruan rezultatin në matricën e kontrolluar.

| Masa | Simetrike | Diagonalja 0 | Pozitive | Shkelje të trekëndëshit | Metrikë në këtë matricë? |
| --- | --- | --- | --- | ---: | --- |
| Manhattan (L1) | Po | Po | Po | 0 | Po |
| Euklidiane (L2) | Po | Po | Po | 0 | Po |
| Chebyshev (L∞) | Po | Po | Po | 0 | Po |
| Distanca Jaccard | Po | Po | Po | 0 | Po |
| 1 − SMC | Po | Po | Po | 0 | Po |
| L2 në katror | Po | Po | Po | 6,252 | Jo |
| 1 − cosine | Po | Po | Po | 2,030 | Jo |
| 1 − Pearson | Po | Po | Po | 1,968 | Jo |

## Shembull nga L2 në katror

Distanca nga **Graçanicë** në **Mamushë** është 108.527. Nëpërmjet **Novobërdë**, vlerat në katror janë 22.328 dhe 41.658, me shumë 63.986. Vlera direkte e tejkalon këtë shumë. Para ngritjes në katror, distanca direkte L2 është 10.418 dhe dy segmentet kanë shumë 11.180.

L1, L2, L∞, Jaccard dhe 1 − SMC i plotësuan kushtet në të dhënat e kontrolluara. 1 − SMC është distanca Hamming e normalizuar për profile binare të së njëjtës gjatësi. Tre masat e tjera shkelën mosbarazimin e trekëndëshit në këto profile.

## Dokumentimi i detyrës

- **Input** — matricat L1, L2, L∞ dhe Jaccard, tabela SMC, agregatet komunale dhe regjistrimet e specieve.
- **Çka u bë** — u rillogaritën masat dhe u kontrolluan simetria, diagonalja, pozitiviteti dhe çdo treshe komunash.
- **Rreshta para / pas** — 38 / 38 komuna. Për çdo masë u kontrolluan 54,872 treshe.
- **Pse u bë** — për të përcaktuar cilat masa sillen si distanca metrike në profilet e përdorura për eksplorim.
- **Output** — kjo tabelë dhe shembulli i një shkeljeje. Riekzekutimi bëhet me `python scripts/check_eda_distance_metrics.py`.
- **Commit** — `Check metric properties of municipality distances`.
