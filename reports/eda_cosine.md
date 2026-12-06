# Ngjashmëria cosine mes komunave

Krahasimi përdor 38 komuna, 4,095 specie dhe 703 çifte. Cosine llogaritet si prodhim skalar i vektorëve të normalizuar. Të tria matricat e NumPy-t përputheshin me `sklearn.metrics.pairwise.cosine_similarity` brenda tolerancës absolute 1e-12. Matrica e ruajtur e Jaccard-it u verifikua nga e njëjta matricë e pranisë së specieve. [Matrica Jaccard](eda_jaccard.csv) · [Tabela e 703 çifteve](eda_cosine_cifte.csv)

## Pajtimi i renditjeve

| Hyrja për cosine | Spearman ρ me Jaccard |
| --- | ---: |
| Prania binare | 0.966 |
| Numrat me log1p | 0.881 |
| Numrat origjinalë | 0.619 |

Çifti me ngjashmërinë më të lartë në të katër masat ishte **Fushë Kosovë–Graçanicë**. [Grafiku i krahasimit](figures/06_cosine.png)

| Çifti | Jaccard | Cosine binare | Cosine log1p | Cosine me numra |
| --- | ---: | ---: | ---: | ---: |
| Fushë Kosovë – Graçanicë | 0.378 | 0.575 | 0.869 | 0.857 |
| Podujevë – Viti | 0.056 | 0.137 | 0.366 | 0.844 |

Te Podujeva dhe Vitia, *Gyps fulvus* jep 59.0% të prodhimit skalar mbi numrat origjinalë. Regjistrimet e shumta të një specieje ndikojnë fort në drejtimin e të dy vektorëve, edhe kur pjesa e specieve të përbashkëta është e vogël. Transformimi `log1p` zbut peshën e numrave të mëdhenj.

## Vendimi

Për krahasimin e përbërjes së regjistruar të specieve mbahet varianti binar. Çdo specie e regjistruar ka një peshë të barabartë përpara normalizimit dhe renditja ka pajtimin më të lartë me Jaccard. Matrica 38 × 38 për këtë variant ruhet te `eda_cosine.csv`. Variantet me numra dhe `log1p` mbeten në tabelën e çifteve për krahasim. [Matrica cosine binare](eda_cosine.csv)

## Dokumentimi i detyrës

- **Input** — `municipality_sq` dhe `species` nga `processed/biodiversity_features.csv`, si dhe matrica e ngjashmërisë Jaccard.
- **Çka u bë** — u llogaritën tri variante të cosine me NumPy dhe scikit-learn dhe u krahasuan renditjet me Spearman.
- **Rreshta para / pas** — 38 / 38 komuna dhe 703 çifte të krahasuara.
- **Pse u bë** — për të matur sa ndikon forma e numërimeve në ngjashmërinë e komunave.
- **Output** — matrica binare, tabela e çifteve dhe figura. Riekzekutimi bëhet me `python scripts/compare_eda_cosine.py`.
- **Commit** — `Compare municipality cosine similarities with Jaccard`.
