# Jaccard: ngjashmëria e komunave sipas specieve

**Autor:** Jeta Syla
**Data:** 03.12.2026

Matrica binare është 38 × 4095. 4095 është numri i specieve jo-bosh që kanë komunë. Distanca manuale dhe `pdist(metric="jaccard")` kanë diferencë maksimale 1.11e-16. 7.3% e qelizave janë 1. 35 çifte kanë ngjashmëri 0.

## 5 çiftet më të ngjashme

- Graçanicë – Fushë Kosovë: ngjashmëria 0.378, specie 334 dhe 180, regjistrime 14,563 dhe 3,562
- Fushë Kosovë – Skenderaj: ngjashmëria 0.307, specie 180 dhe 114, regjistrime 3,562 dhe 164
- Fushë Kosovë – Obiliq: ngjashmëria 0.301, specie 180 dhe 114, regjistrime 3,562 dhe 299
- Graçanicë – Ranillug: ngjashmëria 0.294, specie 334 dhe 247, regjistrime 14,563 dhe 973
- Fushë Kosovë – Ranillug: ngjashmëria 0.294, specie 180 dhe 247, regjistrime 3,562 dhe 973

## 5 çiftet më të ndryshme

- Deçan – Mamushë: ngjashmëria 0.000, specie 729 dhe 1, regjistrime 1,399 dhe 1
- Dragash – Mamushë: ngjashmëria 0.000, specie 475 dhe 1, regjistrime 924 dhe 1
- Ferizaj – Mamushë: ngjashmëria 0.000, specie 158 dhe 1, regjistrime 337 dhe 1
- Fushë Kosovë – Mamushë: ngjashmëria 0.000, specie 180 dhe 1, regjistrime 3,562 dhe 1
- Gjakovë – Mamushë: ngjashmëria 0.000, specie 265 dhe 1, regjistrime 525 dhe 1

Komunat me pak regjistrime kanë pak specie. Bashkimi me një komunë të madhe mbetet i madh, prandaj Jaccard bie edhe kur speciet e pakta të komunës së vogël janë të pranishme te tjetra. Ngjashmëria e ulët aty është edhe pasojë e përpjekjes së mbledhjes, jo vetëm e përbërjes së specieve.

Asnjë rresht nuk u ndryshua.
