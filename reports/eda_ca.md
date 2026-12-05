# Analiza e korrespondencës

**Autor:** Jeta Syla
**Data:** 05.12.2026

Tabela është `district` × `taxon_group`: 7 rajone, 6 grupe dhe 46,456 regjistrime. Është e njëjta tabelë me χ² të 25 nëntorit. Analiza përdor SVD, jo një paketë të jashtme. Mbetja e standardizuar është `(P - rcᵀ) / √(rcᵀ)`. Inercia e një dimensioni është katrori i vlerës singulare. Inercia e plotë është χ² / n. Koordinatat janë koordinata principale. Shenja e boshtit është drejtim. Rajoni dhe grupi që bien në të njëjtën anë të boshtit lidhen. Largësia mes një pike rajoni dhe një pike grupi nuk është distancë euklidiane.

## Vendimi

Dy dimensionet e para mbajnë 92.9% të inercisë. Dimensioni 1 është Prishtina me zogjtë, kundrejt rajoneve të tjera me insektet. Dimensioni 2 është Gjakova me kërpudhat.

| Dimensioni | Inercia | Pjesa | Kumulative |
| ---: | ---: | ---: | ---: |
| 1 | 0.3772 | 74.8% | 74.8% |
| 2 | 0.0914 | 18.1% | 92.9% |
| 3 | 0.0250 | 5.0% | 97.9% |
| 4 | 0.0102 | 2.0% | 99.9% |
| 5 | 0.0004 | 0.1% | 100.0% |
| 6 | 0.0000 | 0.0% | 100.0% |

Inercia e plotë është 0.5042. χ² është 23,424.88, i njëjtë me 23,424.9 të 25 nëntorit, sepse χ² = n × inercia.

Dimensioni 1 mban 74.8%. Prishtina jep 44.3% të boshtit dhe zogjtë 37.3%. Të dyja janë në anën pozitive. Insektet japin 47.4% dhe janë në anën negative, bashkë me gjashtë rajonet e tjera. Prishtina ka 87.9% zogj, kundrejt 61.4% në të gjithë tabelën. Gjilani ka 62.4% insekte dhe Mitrovica 60.9%.

Dimensioni 2 mban 18.1%. Kërpudhat japin 73.7% të boshtit dhe Gjakova 60.7%. Gjakova ka 18.2% kërpudha. Gjilani jep 22.6% dhe qëndron në anën tjetër, sepse kërpudhat aty janë 0.1%.

Kjo është shpërndarje e regjistrimeve, jo listë e specieve. I njëjti kufizim u tha te χ².

Figura është `reports/figures/06_ca.png`. Asnjë rresht i të dhënave nuk u ndryshua.
