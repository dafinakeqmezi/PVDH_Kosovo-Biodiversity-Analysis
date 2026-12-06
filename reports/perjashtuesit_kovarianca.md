# Kovarianca kundrejt korrelacionit

**Versioni:** 1.0
**Data:** 06.12.2026 (detyra e 25 nëntorit)
**Statusi:** Kovarianca dhe korrelacioni u krahasuan mbi 5 vetitë e komunave që hyjnë te Mahalanobis. Asnjë vlerë nuk ndryshon dhe nuk shtohet asnjë flamur.

## Metoda

- Input: `processed/agg_municipality_v2.csv` (38 komuna), të njëjtat 5 veti si te Mahalanobis, në shkallën `log1p`.
- Kovarianca me `DataFrame.cov()` (n − 1 në emërues), korrelacioni Pearson me `DataFrame.corr()`.
- Kontrolli: pas `StandardScaler`, `np.allclose(np.cov(Z, rowvar=False, ddof=0), korrelacioni)` = True; me `ddof=1` = False.

## Matricat

Kovarianca (log1p, n − 1):

| Vetia | Regjistrime | Specie unike | Specie / km² | Regjistrime / 1,000 banorë | % e kërcënuara |
|---|---|---|---|---|---|
| Regjistrime | 2.904 | 2.012 | 0.464 | 1.842 | 0.050 |
| Specie unike | 2.012 | 1.640 | 0.316 | 1.181 | 0.024 |
| Specie / km² | 0.464 | 0.316 | 0.163 | 0.509 | -0.002 |
| Regjistrime / 1,000 banorë | 1.842 | 1.181 | 0.509 | 2.323 | -0.043 |
| % e kërcënuara | 0.050 | 0.024 | -0.002 | -0.043 | 0.242 |

Korrelacioni Pearson:

| Vetia | Regjistrime | Specie unike | Specie / km² | Regjistrime / 1,000 banorë | % e kërcënuara |
|---|---|---|---|---|---|
| Regjistrime | 1.000 | 0.922 | 0.673 | 0.709 | 0.060 |
| Specie unike | 0.922 | 1.000 | 0.610 | 0.605 | 0.039 |
| Specie / km² | 0.673 | 0.610 | 1.000 | 0.827 | -0.011 |
| Regjistrime / 1,000 banorë | 0.709 | 0.605 | 0.827 | 1.000 | -0.057 |
| % e kërcënuara | 0.060 | 0.039 | -0.011 | -0.057 | 1.000 |

![Kovarianca dhe korrelacioni](figures/04_kovarianca_korrelacioni.png)

## Kovarianca | Korrelacioni

| Aspekti | Kovarianca | Korrelacioni |
|---|---|---|
| Çka mat | Si ndryshojnë dy veti së bashku: Σ (x − x̄)(y − ȳ) / (n − 1). Shenja jep drejtimin e lidhjes. | Drejtimin dhe fuqinë e lidhjes lineare: cov(x, y) / (s_x · s_y). |
| Vlerat | Pa kufi. Këtu, jashtë diagonales, nga -0.043 deri në 2.012. | Në [−1, 1]. Këtu, jashtë diagonales, nga -0.057 deri në 0.922. |
| Njësitë | Prodhimi i njësive të dy vetive. Para `log1p` varianca shkon nga 0.848 (Specie / km²) deri në 6,534,642 (Regjistrime). | Pa njësi, prandaj çiftet krahasohen drejtpërdrejt. |
| Standardizimi | Pas `StandardScaler` bëhet e njëjtë me korrelacionin: `np.allclose` = True me `ddof=0`, sepse `StandardScaler` pjesëton me n. Me n − 1 çdo vlerë del 38/37 = 1.027 herë më e madhe. | Nuk ndryshon nga standardizimi. |
| Interpretimi | Madhësia nuk e tregon fuqinë e lidhjes: Specie / km² × Regjistrime / 1,000 banorë ka vetëm kovariancën e 4-t (0.509), sepse varianca e Specie / km² është vetëm 0.163. | I njëjti çift ka korrelacionin e 2-të (0.827), pra lidhje të fortë. |
| Diagonalja | Varianca e secilës veti: nga 0.163 (Specie / km²) deri në 2.904 (Regjistrime). | Gjithmonë 1. |

## Çiftet sipas kovariancës dhe sipas korrelacionit

| Çifti | Kovarianca | Renditja sipas kovariancës | Korrelacioni | Renditja sipas korrelacionit |
|---|---|---|---|---|
| Regjistrime × Specie unike | 2.012 | 1 | 0.922 | 1 |
| Regjistrime × Regjistrime / 1,000 banorë | 1.842 | 2 | 0.709 | 3 |
| Specie unike × Regjistrime / 1,000 banorë | 1.181 | 3 | 0.605 | 6 |
| Specie / km² × Regjistrime / 1,000 banorë | 0.509 | 4 | 0.827 | 2 |
| Regjistrime × Specie / km² | 0.464 | 5 | 0.673 | 4 |
| Specie unike × Specie / km² | 0.316 | 6 | 0.610 | 5 |
| Regjistrime × % e kërcënuara | 0.050 | 7 | 0.060 | 7 |
| Specie unike × % e kërcënuara | 0.024 | 8 | 0.039 | 8 |
| Specie / km² × % e kërcënuara | -0.002 | 9 | -0.011 | 9 |
| Regjistrime / 1,000 banorë × % e kërcënuara | -0.043 | 10 | -0.057 | 10 |

## Pse Mahalanobis përdor Σ⁻¹

Distanca Euklidiane mbi `log1p` i jep çdo vetie peshë sa varianca e saj: Regjistrime 39.9% të variancës totale, Specie / km² vetëm 2.2%. Standardizimi i barazon shkallët, por i trajton vetitë si të pavarura: me distancën Euklidiane pas standardizimit, 4 komunat më të largëta janë Mamushë, Kllokot, Graçanicë, Shtime. Σ⁻¹ i rregullon të dyja: i peshon vetitë sipas variancës së tyre dhe e zbret pjesën që dy veti e ndajnë, si korrelacioni 0.92 mes regjistrimeve dhe specieve. Prandaj D² del i njëjtë mbi `log1p` dhe pas standardizimit (`np.allclose` = True), dhe 4 komunat mbi pragun janë Graçanicë, Kllokot, Mamushë, Fushë Kosovë. Fushë Kosovë del vetëm me Σ⁻¹: asnjë veti e saj nuk është ekstreme (|z| maks 1.34), por ka shumë regjistrime për pak specie, kombinim që bie ndesh me lidhjen e zakonshme.

## Dokumentimi i detyrës

- **Input:** `processed/agg_municipality_v2.csv`: 5 vetitë e Mahalanobis-it (38 komuna), në shkallën `log1p`.
- **Çka u bë:** Matrica e kovariancës (`DataFrame.cov()`, n − 1) dhe e korrelacionit Pearson, me heatmap dhe vlerat në qeliza. Krahasimi i renditjes së çifteve sipas secilës. Kontrolli `np.allclose` pas `StandardScaler` me `ddof=0` dhe `ddof=1`. Krahasimi i D² me distancën Euklidiane.
- **Rreshta para / pas:** 38 / 38 komuna. Asnjë vlerë nuk u fshi ose u ndryshua; nuk shtohet asnjë flamur.
- **Pse u bë:** Mahalanobis përdor Σ⁻¹. Krahasimi tregon çka mat kovarianca, pse vlerat e saj nuk krahasohen mes çifteve dhe çka i shton Σ⁻¹ distancës.
- **Output:** tabela Kovarianca | Korrelacioni te `reports/perjashtuesit_kovarianca.md`; `reports/figures/04_kovarianca_korrelacioni.png`; kontrolli `np.allclose`; nënseksioni 10.6 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: kovarianca kundrejt korrelacionit`.
