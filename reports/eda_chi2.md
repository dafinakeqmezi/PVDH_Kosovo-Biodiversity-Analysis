# Tabelat e kryqëzuara dhe χ²

**Autor:** Jeta Syla
**Data:** 04.12.2026

Testi është χ² i Pearson-it, pa korrigjimin e Yates-it. Cramér's V lexohet me pragjet e Cohen-it për df* = min(r − 1, c − 1). Për df* = 1 pragjet janë 0.10, 0.30 dhe 0.50. Për df* = 5 janë 0.04, 0.13 dhe 0.22. Vendimi mbështetet te V, sepse me dhjetëra mijëra rreshta p bie nën 0.001 edhe kur lidhja është e vogël. Regjistrimet nuk janë të pavarura nga njëra-tjetra, prandaj p nuk lexohet si shkak.

## Vendimi

| Çifti | χ² | p | V | Interpretimi |
| --- | ---: | ---: | ---: | --- |
| taxon_group × district | 23,424.9 | < 0.001 | 0.318 | E fortë. Grupi biologjik dhe rajoni nuk janë të pavarur. |
| is_threatened × in_protected_area | 36.5 | < 0.001 | 0.035 | E papërfillshme. p është i vogël sepse n është i madh, por V mbetet nën 0.10. |
| basisOfRecord × period | 4,007.7 | < 0.001 | 0.301 | E mesme, mbi tabelën e bashkuar. Tabela e plotë ka pritje nën 5 dhe nuk përdoret për vendim. |

`taxon_group` × `district` ka 46,456 rreshta dhe 0 nga 42 qeliza me pritje nën 5. Pritja më e vogël është 21.3. V = 0.318 është mbi pragun 0.22 për df* = 5. Nga 28,532 regjistrimet e zogjve, 22,475 janë në Prishtinë / Priština. Brenda atij rajoni zogjtë janë 87.9% e regjistrimeve, kundrejt 61.4% në të gjithë tabelën. Kjo është shpërndarje e regjistrimeve, jo listë e plotë e specieve.

`is_threatened` × `in_protected_area` ka 29,630 rreshta. 16,826 rreshta pa `is_threatened` dolën jashtë dhe nuk u kthyen në 0. Të katër pritjet janë mbi 5, më e vogla 312.0. 63.6% e regjistrimeve të kërcënuara janë brenda zonës, kundrejt 51.7% të regjistrimeve jo të kërcënuara. Diferenca është e vogël për V = 0.035. Te grupet e 21 nëntorit përqindja e kërcënuara numëron specie unike. Këtu numërohen regjistrime.

`basisOfRecord` × `period` në tabelën e plotë ka 15 nga 42 qeliza me pritje nën 5, dhe pritja më e vogël është 0.00. Ai χ² nuk përdoret për vendim. Gjashtë periudhat e `add_period()` mbeten në të dhëna. Bashkimi bëhet vetëm këtu: bazat e rralla te «tjetër», dhe 1826–1899 me 1900–1949 te «para 1950». Tabela e re ka 0 pritje nën 5 dhe df* = 1, prandaj pragjet janë 0.10, 0.30 dhe 0.50. V = 0.301 kalon 0.30 dhe mbetet nën 0.50. 96.2% e regjistrimeve të 2020–2026 janë `HUMAN_OBSERVATION`, kundrejt 17.2% para vitit 1950. 2,268 rreshta pa periudhë dolën jashtë. Kjo përputhet me vendimin që viti nuk trajtohet me IQR globale, sepse ekzemplarët historikë dhe vëzhgimet e reja nuk kanë të njëjtën bazë regjistrimi.

Numrat e periudhës këtu janë mbi `biodiversity_features.csv` (46,456 rreshta), si gjithë fleta 06. Tabela e 24 tetorit te `reports/periudhat_kohore.md` është mbi 46,831 rreshtat, para heqjes së 375 dyfishimeve.

Asnjë rresht i të dhënave nuk u ndryshua.
