# EDA mbi të dhënat finale

**Autor:** Jeta Syla
**Data:** 06.12.2026

Notebook-u `06_eksplorimi.ipynb` u ri-ekzekutua me `EDA_SOURCE=final` mbi `processed/biodiversity_final.csv` (46,456 rreshta × 138 kolona). Para mënjanimit është `processed/biodiversity_features.csv` (46,456 rreshta × 128 kolona), me rezultatet e ruajtura te `reports/eda_*.csv`. Rezultatet e reja janë te `reports/eda_final/`. Rezultatet e para mënjanimit nuk u prekën.

## Vendimi

Të dhënat finale e ruajnë të gjithë EDA-n. Asnjë përfundim nuk ndryshon: 13 nga 13 kolonat e testuara refuzojnë normalitetin para dhe pas, etiketat e efektit te Kruskal-Wallis, Dunn dhe Mann-Whitney janë të njëjta, dhe asnjë koeficient korrelacioni nuk ndryshon shenjë. Ndryshon vetëm ajo që përdor `elevation`. Nga 33 CSV të krahasuara, 25 janë identike dhe 8 kanë ndryshime: `eda_boxcox.csv`, `eda_boxcox_normaliteti.csv`, `eda_diferencat.csv`, `eda_dunn.csv`, `eda_korrelacioni.csv`, `eda_korrelacioni_pearson_spearman.csv`, `eda_normaliteti.csv`, dhe `eda_numerike.csv`, ku ndryshon vetëm rreshti i `elevation`.

Arsyeja është në skedar. 46,456 rreshtat janë të njëjtët dhe në të njëjtin rend. Në 2 kolona ndryshojnë vlera, të gjitha te 5 rreshtat me lartësi të maskuar: `elevation` (5), `elevation_is_missing` (5). Rreshtat janë Kaçanik / Bimë, 2,750 m; Kaçanik / Bimë, 2,800 m; Kaçanik / Bimë, 2,800 m; Kaçanik / Bimë, 2,800 m; Kaçanik / Bimë, 3,050 m. Skedari final ka 10 kolona të reja (`coord_reliable`, `id_uncertain`, `date_uncertain`, `elevation_invalid`, `coordinate_uncertainty_invalid`, `individual_count_invalid`, `event_interval_invalid`, `is_outlier`, `multivariate_consensus`, `multivariate_context_false_positive`). Ato janë flamuj dhe notebook-u 06 nuk i përdor. Numërimet sipas komunës, rajonit, grupit dhe specieve nuk ndryshojnë, prandaj agregatet v2 vlejnë edhe për skedarin final.

## Statistikat numerike të `elevation`

Përmbledhja numerike u rillogarit mbi të dyja skedarët, me të njëjtat formula si `reports/eda_numerike.csv`. Mbi skedarin e para mënjanimit rillogaritja përputhet me skedarin e ruajtur. 46 nga 47 kolonat e matjes janë identike.

| Statistika | Para | Pas | Diferenca |
| --- | ---: | ---: | ---: |
| `count` | 6,168 | 6,163 | -5 |
| `mean` | 924.252 | 922.698 | -1.554 |
| `median` | 665.135 | 665.000 | -0.135 |
| `std` | 569.791 | 567.394 | -2.397 |
| `min` | 100.000 | 100.000 | 0.000 |
| `max` | 3,050.000 | 2,650.000 | -400.000 |
| `q1` | 498.000 | 498.000 | 0.000 |
| `q3` | 1,064.638 | 1,055.000 | -9.638 |
| `iqr` | 566.638 | 557.000 | -9.638 |
| `skewness` | 1.389 | 1.385 | -0.004 |
| `kurtosis` | 0.816 | 0.792 | -0.024 |
| `cv` | 0.616 | 0.615 | -0.002 |

## Tabela e diferencave

| Analiza | Statistika | Para | Pas | Diferenca |
| --- | --- | ---: | ---: | ---: |
| Normaliteti, `elevation` | n | 6,168 | 6,163 | -5 |
| Normaliteti, `elevation` | skewness | 1.389 | 1.385 | -0.004 |
| Kruskal-Wallis | n | 6,148 | 6,143 | -5 |
| Kruskal-Wallis | H | 1,622.6 | 1,626.4 | 3.8 |
| Kruskal-Wallis | ε² | 0.264 | 0.265 | 0.001 |
| Dunn, Insekte kundrejt Bimë | r | -0.080 | -0.074 | 0.005 |
| Dunn, Insekte kundrejt Kërpudha | r | -0.970 | -0.970 | 0.000 |
| Dunn, Bimë kundrejt Kërpudha | r | -0.877 | -0.887 | -0.011 |
| Mann-Whitney, brenda / jashtë | n | 6,168 | 6,163 | -5 |
| Mann-Whitney, brenda / jashtë | U | 5,993,494 | 5,969,089 | -24,405 |
| Mann-Whitney, brenda / jashtë | r | 0.908 | 0.908 | 0.000 |
| Mann-Whitney, brenda / jashtë, Insekte | n | 4,597 | 4,597 | 0 |
| Mann-Whitney, brenda / jashtë, Insekte | U | 1,564,386 | 1,564,386 | 0 |
| Mann-Whitney, brenda / jashtë, Insekte | r | 0.795 | 0.795 | 0.000 |
| Mann-Whitney, brenda / jashtë, Bimë | n | 894 | 889 | -5 |
| Mann-Whitney, brenda / jashtë, Bimë | U | 141,119 | 137,754 | -3,365 |
| Mann-Whitney, brenda / jashtë, Bimë | r | 0.898 | 0.895 | -0.002 |
| Box-Cox, `elevation` | skewness origjinal | 1.389 | 1.385 | -0.004 |
| Box-Cox, `elevation` | skewness log1p | 0.745 | 0.744 | -0.001 |
| Box-Cox, `elevation` | skewness Box-Cox | 0.069 | 0.068 | -0.001 |
| Box-Cox, `elevation` | λ Box-Cox | -0.760 | -0.760 | 0.000 |
| Korrelacioni, `year` × `elevation` | Pearson | -0.169 | -0.154 | 0.015 |

Koeficientët me `elevation` ndryshojnë te 9 çifte (27 vlera në tre metodat): `coordinateUncertaintyInMeters × elevation`, `day × elevation`, `decimalLatitude × elevation`, `decimalLongitude × elevation`, `elevation × coordinateUncertaintyInMeters_log1p`, `elevation × decade`, `elevation × n_issues`, `month × elevation`, `year × elevation`. Ndryshimi maksimal është 0.015 te Pearson, 0.005 te Spearman dhe 0.004 te Kendall. Spearman mbetet koeficienti i vendimit.

Të gjitha 144 vlerat që ndryshojnë janë te `reports/eda_final_diferencat.csv`, me skedarin, rreshtin, kolonën, vlerën para, vlerën pas dhe diferencën.

## Çfarë mbeti identik

Identike, deri në tolerancën 1e-9, janë 25 CSV: `eda_ca_inercia.csv`, `eda_ca_koordinatat.csv`, `eda_chi2.csv`, `eda_chi2_qelizat.csv`, `eda_distancat_cifte.csv`, `eda_distancat_l1.csv`, `eda_distancat_l2.csv`, `eda_distancat_linf.csv`, `eda_jaccard.csv`, `eda_jaccard_cifte.csv`, `eda_kategorike.csv`, `eda_klasteret.csv`, `eda_klasteret_k.csv`, `eda_l1_l2_dimensionet.csv`, `eda_ngjashmeria_cifte.csv`, `eda_ngjashmeria_lartesi.csv`, `eda_ngjashmeria_nominal.csv`, `eda_ngjashmeria_ordinal.csv`, `eda_ngjashmeria_speciet.csv`, `eda_ngjashmeria_tabela.csv`, `eda_pca_komunat.csv`, `eda_pca_loadings.csv`, `eda_perpjekje_pritja.csv`, `eda_sipas_grupeve.csv`, `eda_smc_jaccard.csv`.

Tekstet që ndryshojnë janë 6 nga 17: `eda_boxcox.md`, `eda_chi2.md`, `eda_diferencat.md`, `eda_korrelacioni.md`, `eda_ngjashmeria.md`, `eksplorimi_plani.md`. Dy prej tyre ndryshojnë vetëm emrin e skedarit dhe numrin e kolonave të futur në tekst (`eda_chi2.md`, `eksplorimi_plani.md`). Te `eda_ngjashmeria.md` ndryshon vetëm numri i specieve me të paktën një lartësi, nga 1,610 në 1,606; të 176 speciet me të tria atributet mbeten të njëjta. Tre të tjerat (`eda_boxcox.md`, `eda_diferencat.md`, `eda_korrelacioni.md`) ndjekin tabelën e diferencave.

## Kufizimet

- `eda_numerike.csv` e shkruan seksioni 1A i notebook-ut 06, edhe me `EDA_SOURCE=final`. `scripts/compare_eda_final.py` e rillogarit për të dyja skedarët dhe kontrollon që përputhet me `reports/eda_numerike.csv`.
- Agregatet v2 dhe matricat e PCA-së së Pjesës I nuk u rillogaritën. Ato numërojnë rreshta sipas komunës, grupit dhe specieve, dhe këta numra janë të njëjtë.
- Figurat u ri-vizatuan mbi të dhënat finale dhe u krahasuan byte për byte me ato të para mënjanimit. 25 nga 29 janë identike. Ndryshojnë 4, të gjitha të lidhura me lartësinë: `06_boxcox_qq.png`, `06_diferencat.png`, `06_korrelacioni_regjistrime.png`, `06_normaliteti_elevation.png`.
- Te `reports/eda_final/` mbeten vetëm skedarët që ndryshojnë: 8 CSV, 6 tekste dhe 4 figura. Skedarët identikë u hoqën, sepse janë të njëjtë me ato te `reports/`.
- P-vlerat e Kruskal-Wallis, Dunn (Holm) dhe Mann-Whitney janë nën 0.001 para dhe pas, prandaj nuk futen te tabela.

## Si përsëritet

Notebook-u 06 ekzekutohet i plotë me `EDA_SOURCE=final`, që skedarët të shkruhen te `reports/eda_final/`. Pa këtë ndryshore ai lexon `biodiversity_features.csv` dhe shkruan te `reports/`. Pastaj:

```
python scripts/compare_eda_final.py
```

Skedarët te `processed/` nuk u ndryshuan.
