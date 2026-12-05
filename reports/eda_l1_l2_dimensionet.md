# Raporti L1/L2 sipas numrit të dimensioneve

**Autor:** Jeta Syla
**Data:** 05.12.2026

Matrica vjen nga e njëjta `pd.crosstab` e 23 nëntorit: 38 komuna dhe 4,095 specie. Vlera është `log1p` i numrit të regjistrimeve, jo matrica binare e Jaccard. Për d = 2, 5, 10, 50, 100, 500 dhe 1,000 zgjidhen d kolona me `random_state=42`. Për d = 4,095 hyjnë të gjitha. L1 është `np.abs(a - b).sum()` dhe L2 është `np.sqrt(((a - b) ** 2).sum())`, si te seksioni 12. Mesatarja merret mbi çiftet me L2 > 0. Për çdo vektor jo zero, 1 ≤ L1/L2 ≤ √d.

## Vendimi

| d | L1 mesatare | L2 mesatare | L1/L2 | √d |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 0.703 | 0.697 | 1.006 | 1.414 |
| 5 | 1.129 | 0.990 | 1.122 | 2.236 |
| 10 | 1.487 | 1.128 | 1.282 | 3.162 |
| 50 | 6.853 | 2.720 | 2.258 | 7.071 |
| 100 | 11.511 | 3.276 | 2.999 | 10.000 |
| 500 | 61.595 | 8.072 | 6.702 | 22.361 |
| 1,000 | 122.855 | 11.456 | 9.496 | 31.623 |
| 4,095 | 524.222 | 24.040 | 19.402 | 63.992 |

Te d = 2, 630 nga 703 çifte kanë L2 = 0, sepse dy specie të zgjedhura mungojnë te shumica e komunave. Raporti i çifteve që mbeten është 1.006, pranë kufirit të poshtëm 1. Te d = 4,095, të 703 çiftet kanë L2 > 0. L1 mesatare është 524.222, L2 mesatare është 24.040 dhe raporti është 19.402. √d është 63.992. Raporti është 0.30 e kufirit të sipërm. Një çift ndryshon mesatarisht në 532 specie. Kufiri √d arrihet kur diferenca është e njëjtë në çdo kolonë. Shumica e specieve mungojnë te të dyja komunat, prandaj raporti mbetet nën √d.

Për klasterizimin, kjo do të thotë që metrika fillon të ndryshojë rezultatin kur dimensionet shtohen. Mbi 11 vetitë e standardizuara, √11 është 3.32. Aty L1 dhe L2 dhanë të njëjtin çift më të afërt dhe më të largët, me Spearman 0.962. K-means dhe Ward përdorin L2, dhe në atë hapësirë L1 nuk e ndërron skajin. Mbi 4,095 speciet, L1 është mesatarisht 19.4 herë L2. L2 i jep më pak peshë diferencës që shpërndahet në shumë specie. L1 i mbledh ato diferenca. Një klasterizim direkt mbi matricën e specieve do të varej nga kjo zgjedhje. Klasterizimi i komunave mbetet mbi 11 vetitë, ku kufiri është i vogël.

Figura është `reports/figures/06_l1_l2_dimensionet.png`. Asnjë rresht i të dhënave nuk u ndryshua.
