# Rishikimi i notebook-ut 04 për detektimin e përjashtuesve

Notebook-u `04_perjashtuesit.ipynb` përfundoi me **100 qeliza kodi dhe 0 gabime** në një kernel të ri, për rreth 35 sekonda. Prova u krye në një kopje të përkohshme të repo-s me checkpoint-in e Pjesës II. Versioni i fundit i notebook-ut në këtë kopje ishte `da95de2`.

## Rezultati i krahasimit

| Output-i | Rezultati |
| --- | --- |
| Flamujt v1 dhe v2 | CSV-ja v1 ishte identike. V2 ruajti të gjitha ID-të dhe flamujt. Vetëm `lof_score` ndryshoi në 426 rreshta, me diferencë maksimale absolute 0,0262. |
| Kontrolli mbi dataset-in final | Tabela para/pas dhe lista e 1 425 rasteve pa etiketë ishin identike. Pesë korrigjimet e lartësisë hoqën flamujt e atyre rreshtave. Nuk u shtua asnjë flamur. |
| Raporti i detektimit | Seksioni i raportit ishte identik. Raporti kontekstual ndërroi rendin e dy shembujve me të njëjtën frekuencë. |
| CSV-të e raporteve | Dhjetë prej 11 ishin identike. Në skedarin e korrelacioneve të ndjeshmërisë, diferenca maksimale e Pearson ishte rreth 1,1 × 10⁻¹⁵. |
| Figurat | Të 23 PNG-të u prodhuan me dimensionet e ruajtura. Nga 3,44% deri në 9,75% e pikselëve ndryshuan. Te figura KNN e kontrolluar vizualisht, pragjet, numrat dhe forma e grafikëve përputheshin. |

[Raporti i detektimit](raporti_pjesa_2_detektimi.md) · [Tabela para/pas](04_para_pas.csv) · [Lista e rasteve pa etiketë](04_final_pa_etikete.csv)

## Vërejtje për Dafinën

- **Rendi në pipeline.** Seksioni 18 e lexon menjëherë `processed/biodiversity_final.csv` dhe hapin `05:freeze` nga log-u. Në një mjedis pa checkpoint, 04 duhet të prodhojë flamujt para 05, ndërsa seksioni 18 duhet të ekzekutohet pasi 05 të krijojë dataset-in final.
- **Toleranca e krahasimit.** `same_values()` në seksionin 18 përdor tolerancën e parazgjedhur të `np.isclose`. Për shembull, e trajton ndryshimin nga 42,5000 në 42,5004 gradë si barazi. Një tolerancë absolute e deklaruar sipas kolonës do t’i bënte ndryshimet e koordinatave të dallueshme. Tabelat e checkpoint-it u riprodhuan në këtë provë.
- **Paralajmërim i Matplotlib.** Boxplot-et dhanë 26 paralajmërime për parametrin e vjetruar `vert=False`. Me matplotlib 3.11.2 mund të përdoret `orientation="horizontal"`. Në mjedisin pa ekran, `plt.show()` gjithashtu dha paralajmërim, ndërsa figurat u ruajtën.

## Dokumentimi i detyrës

- **Input** — `04_perjashtuesit.ipynb`, CSV-të e Pjesës I dhe II, log-u dhe rezultatet e ruajtura të 04.
- **Çka u bë** — Restart & Run All në një kopje të përkohshme. Mjedisi përdori Python 3.13.5, pandas 3.0.6, NumPy 2.5.4, SciPy 1.18.1, scikit-learn 1.9.1 dhe Matplotlib 3.11.2 me backend Agg.
- **Rreshta para / pas** — 46 456 / 46 456 në të dy skedarët e flamujve dhe në checkpoint.
- **Pse u bë** — për të verifikuar që notebook-u mund të ri-ekzekutohet dhe për të identifikuar varësitë që duhen trajtuar në pipeline.
- **Output** — ky raport, me krahasimin e rezultateve dhe vërejtjet.
- **Commit** — `Review the outlier notebook from a fresh kernel`.
