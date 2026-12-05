# Klasterizimi i komunave

**Autor:** Jeta Syla
**Data:** 05.12.2026

Profilet janë të njëjtat 38 komuna dhe 11 veti të standardizuara si te PCA. K-means përdor `random_state=42` dhe `n_init=10`. Ward përdor distancën euklidiane mbi të njëjtën matricë. k provohet nga 2 deri në 8. Numri i klasterit 1 është grupi me medianë më të lartë të regjistrimeve. Numri 2 është grupi tjetër.

## Vendimi

k = 2. Silhouette e K-means është më e larta te k = 2, 0.235. Te k = 3 bie në 0.209. Kjo vlerë është ndarje e dobët: grupet ndryshojnë, por kufiri nuk është i mprehtë. Elbow nuk ka qoshe. Inertia zbret nga 311.4 te k = 2 deri në 128.5 te k = 8. Hapi më i madh i dendrogramit është i fundit, 5.69, kundrejt 0.08 për hapin para tij. Ai hap i ndan komunat në dy grupe.

| k | Inertia | Silhouette K-means | Silhouette Ward |
| ---: | ---: | ---: | ---: |
| 2 | 311.4 | 0.235 | 0.232 |
| 3 | 272.9 | 0.209 | 0.236 |
| 4 | 233.1 | 0.181 | 0.163 |
| 5 | 207.4 | 0.197 | 0.203 |
| 6 | 166.4 | 0.231 | 0.226 |
| 7 | 146.5 | 0.219 | 0.234 |
| 8 | 128.5 | 0.223 | 0.233 |

Silhouette e Ward arrin 0.236 te k = 3, me një klaster prej 1 komune. Vendimi mbetet k = 2. Te k = 2, Ward ka silhouette 0.232 dhe përputhet me K-means në 37 nga 38 komuna. I vetmi ndryshim është Kaçanik: K-means e vendos te klasteri 1, Ward te klasteri 2. Ka 655 regjistrime, 367 specie dhe 1.737 specie/km².

Klasteri 1, përpjekje më e lartë, ka 16 komuna. Mediana është 1,277 regjistrime, 421 specie, 2.062 specie/km² dhe 66.47 regjistrime për 1,000 banorë. Përqindjet mediane janë 33.0% zogj, 42.7% insekte dhe 10.3% bimë.

Klasteri 2, përpjekje më e ulët, ka 22 komuna. Mediana është 239.5 regjistrime, 115.5 specie, 0.435 specie/km² dhe 4.36 regjistrime për 1,000 banorë. Përqindjet mediane janë 35.1% zogj, 27.5% insekte dhe 20.7% bimë.

Zogjtë janë pothuaj të njëjtë në të dy grupet. Ndryshimi i përbërjes është te insektet dhe te bimët. Kjo është boshti i PC1 nga PCA eksploruese: vëllimi i mbledhjes, me bimët në anën e përpjekjes më të ulët. Mamusha mbetet brenda klasterit 2. Me k = 2 ajo nuk bën grup të vetëm.

| Komuna | Klasteri |
| --- | ---: |
| Deçan | 1 |
| Dragash | 1 |
| Fushë Kosovë | 1 |
| Graçanicë | 1 |
| Hani i Elezit | 1 |
| Junik | 1 |
| Kamenicë | 1 |
| Kaçanik | 1 |
| Leposaviq | 1 |
| Novobërdë | 1 |
| Pejë | 1 |
| Prishtinë | 1 |
| Prizren | 1 |
| Ranillug | 1 |
| Shtërpcë | 1 |
| Zveçan | 1 |
| Ferizaj | 2 |
| Gjakovë | 2 |
| Gjilan | 2 |
| Gllogoc | 2 |
| Istog | 2 |
| Klinë | 2 |
| Kllokot | 2 |
| Lipjan | 2 |
| Malishevë | 2 |
| Mamushë | 2 |
| Mitrovicë e Jugut | 2 |
| Mitrovicë e Veriut | 2 |
| Obiliq | 2 |
| Partesh | 2 |
| Podujevë | 2 |
| Rahovec | 2 |
| Shtime | 2 |
| Skenderaj | 2 |
| Suharekë | 2 |
| Viti | 2 |
| Vushtrri | 2 |
| Zubin Potok | 2 |

Tabela e vendimit është K-means. Kolona `ward` te `reports/eda_klasteret.csv` ruan krahasimin. Asnjë rresht i të dhënave të përpunuara nuk u ndryshua.
