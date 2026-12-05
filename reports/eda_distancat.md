# Distancat L1, L2 dhe L∞

**Autor:** Jeta Syla
**Data:** 05.12.2026

Profilet janë të njëjtat 38 komuna dhe 11 veti të standardizuara si te PCA eksploruese. L1 është `np.abs(a - b).sum()`, L2 është `np.sqrt(((a - b) ** 2).sum())` dhe L∞ është `np.abs(a - b).max()`. SciPy i llogarit me `cityblock`, `euclidean`, `chebyshev` dhe me `cdist`. Ka 703 çifte. Distanca e një komune me veten është 0 dhe nuk hyn në renditje.

## Vendimi

| Metrika | Çifti më i afërt | Çifti më i largët |
| --- | --- | --- |
| Manhattan (L1) | Rahovec – Gllogoc (2.437) | Graçanicë – Mamushë (26.383) |
| Euklidiane (L2) | Rahovec – Gllogoc (0.819) | Graçanicë – Mamushë (10.418) |
| Chebyshev (L∞) | Rahovec – Gllogoc (0.385) | Graçanicë – Mamushë (5.288) |

NumPy dhe SciPy përputhen. `np.allclose` është i vërtetë për tri matricat. Diferenca më e madhe është 7.1e-15 te L1, 1.8e-15 te L2 dhe 0.0e+00 te L∞.

Çifti më i afërt është i njëjtë te tri metrikat: Rahovec – Gllogoc. Çifti më i largët është i njëjtë: Graçanicë – Mamushë. Graçanica dhe Mamusha janë skajet edhe te PCA, sepse Mamusha ka 1 regjistrim dhe Graçanica ka vëllimin më të madh.

Renditja e çifteve të tjera ndryshon. Spearman mes L1 dhe L2 është 0.962, mes L2 dhe L∞ është 0.865, mes L1 dhe L∞ është 0.724. Lipjan – Istog është renditja 58 te L1 dhe 584 te L∞. Diferenca më e madhe është te Tjera (3.611) dhe mban 62% të shumës L1. L∞ sheh vetëm atë veti. L1 i mbledh edhe vetitë e tjera, të cilat këtu ndryshojnë pak.

Pesë çiftet më të afërta te L1: Rahovec – Gllogoc (2.437); Ferizaj – Skenderaj (2.597); Vushtrri – Skenderaj (2.678); Vushtrri – Zubin Potok (2.710); Gjilan – Rahovec (2.730). Te L2: Rahovec – Gllogoc (0.819); Ferizaj – Skenderaj (1.033); Lipjan – Vushtrri (1.061); Vushtrri – Skenderaj (1.155); Kamenicë – Leposaviq (1.159). Te L∞: Rahovec – Gllogoc (0.385); Lipjan – Vushtrri (0.534); Ferizaj – Skenderaj (0.583); Lipjan – Skenderaj (0.663); Kamenicë – Leposaviq (0.716).

Pesë çiftet më të largëta te L1: Graçanicë – Mamushë (26.383); Junik – Mamushë (26.189); Deçan – Mamushë (24.607); Prishtinë – Mamushë (24.500); Zveçan – Kllokot (24.245). Te L2: Graçanicë – Mamushë (10.418); Fushë Kosovë – Mamushë (9.287); Prishtinë – Mamushë (9.174); Junik – Mamushë (9.008); Zveçan – Kllokot (8.865). Te L∞: Graçanicë – Mamushë (5.288); Prizren – Mamushë (5.090); Prishtinë – Mamushë (5.028); Pejë – Mamushë (4.956); Kamenicë – Zveçan (4.828).

Matricat janë `reports/eda_distancat_l1.csv`, `reports/eda_distancat_l2.csv` dhe `reports/eda_distancat_linf.csv`. Asnjë rresht i të dhënave të përpunuara nuk u ndryshua.
