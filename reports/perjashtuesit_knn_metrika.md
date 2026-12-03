# KNN: Manhattan kundrejt Euklidianes

**Versioni:** 1.0
**Data:** 24.11.2026
**Statusi:** KNN u përsërit me distancën Manhattan dhe u krahasua me atë euklidiane. Asnjë vlerë nuk fshihet.

## Metoda

- E njëjta matricë si më 23 nëntor: `log1p(individualCount)`, gjerësia, gjatësia dhe viti, të standardizuara, 28,705 rreshta.
- `NearestNeighbors(n_neighbors=6, metric='manhattan')` kundrejt `metric='euclidean'`; distanca mesatare deri te 5 fqinjët; pragu P95 për secilën metrikë.
- **Euklidiane (L2):** √(Σ dᵢ²): diferenca më e madhe peshon më shumë. **Manhattan (L1):** Σ |dᵢ|: të gjitha diferencat mblidhen njësoj. Për 4 veti, 1 ≤ L1 / L2 ≤ 2.

## Tabela

| Metrika | Pragu P95 | n anomali | Të përbashkëta | Vetëm te kjo metrikë |
|---|---|---|---|---|
| Euklidiane (L2) | 0.243 | 1,436 | 1,335 | 101 |
| Manhattan (L1) | 0.310 | 1,435 | 1,335 | 100 |

- Spearman mes dy distancave, pa rreshtat me distancë 0: 0.995. Të përbashkëtat / bashkimi i anomalive: 0.869.
- Nga 10 rastet më të veçuara te secila metrikë, 8 janë të njëjta.

## Pse ndryshojnë rezultatet

| Grupi | Rreshta | Mediana L1 / L2 | Q1–Q3 L1 / L2 | Vetia me diferencën më të madhe |
|---|---|---|---|---|
| Të dyja | 1,335 | 1.37 | 1.25–1.48 | vendndodhja 40%, numri i individëve 34%, viti 26% |
| Vetëm L2 | 101 | 1.06 | 1.00–1.12 | numri i individëve 56%, vendndodhja 27%, viti 17% |
| Vetëm L1 | 100 | 1.50 | 1.43–1.56 | viti 53%, vendndodhja 34%, numri i individëve 13% |

10 rastet me distancën më të madhe te secila metrikë:

| gbifID | Specia | individualCount | Viti | Distanca L2 | Renditja L2 | Distanca L1 | Renditja L1 |
|---|---|---|---|---|---|---|---|
| 3071190621 | *Otiorhynchus mendax* | 1 | 1905 | 3.48 | 1 | 4.91 | 1 |
| 3071190555 | *Nebria bosnica* | 30 | 1937 | 3.14 | 2 | 4.40 | 3 |
| 3447690094 | *Syritta pipiens* | 1 | 1954 | 2.88 | 3 | 3.44 | 7 |
| 43964871 | *Bryotropha affinis* | 1 | 1918 | 2.88 | 4 | 3.86 | 5 |
| 2570082394 | *Helix lucorum* | 9 | 1963 | 2.86 | 5 | 4.67 | 2 |
| 3071190328 | *Trechus subnotatus* | 1 | 1954 | 2.73 | 6 | 3.37 | 8 |
| 3071189692 | *Zabrus albanicus* | 1 | 1954 | 2.73 | 6 | 3.37 | 8 |
| 5284528401 | *Himacerus apterus* | 1 | 1954 | 2.72 | 8 | 4.03 | 4 |
| 3071190282 | *Stenochoromus montenegrinus* | 1 | 1917 | 2.63 | 9 | 3.12 | 11 |
| 1019083018 | — | 1 | 1954 | 2.15 | 10 | 2.63 | 17 |
| 5284583511 | *Conocephalus fuscus* | 9 | 1973 | 2.08 | 12 | 3.72 | 6 |
| 6423993734 | *Pyrrhocorax graculus* | 500 | 2026 | 2.06 | 13 | 3.32 | 10 |

Rreshtat që i shënon vetëm njëra metrikë janë në kufi: te metrika tjetër kanë distancë mediane 0.91 (vetëm L2) dhe 0.94 (vetëm L1) herë pragun.

Figura `reports/figures/04_knn_metrika.png`: majtas rreshtat rreth dy pragjeve, djathtas raporti L1 / L2 sipas grupit.

## Vendimi dhe arsyetimi

| Vendimi | Arsyetimi |
|---|---|
| Mbahet metrika euklidiane si `knn_outlier` | Dy metrikat pajtohen shumë: Spearman 0.995 mes distancave pozitive dhe 1,335 nga 1,436 anomali të përbashkëta (93.0%). Ndryshimi është te 101 + 100 rreshta në kufi: te metrika tjetër kanë distancë mediane 0.91 dhe 0.94 herë pragun. L2 i rendit më lart rreshtat ku një veti dominon (mediana L1 / L2 te „vetëm L2” 1.06, te „vetëm L1” 1.50). Gabimet e zakonshme janë në një fushë (numër i shtypur gabim, vit ose koordinatë e gabuar), prandaj L2 u përshtatet më mirë. |
| Manhattan ruhet si `knn_l1_outlier`, vetëm për krahasim | Më 28 nëntor të dy metrikat vlerësohen me gabime të futura qëllimisht; nëse L1 del më e mirë, vendimi rishikohet atje. |
| Distanca 0 dhe rreshtat identikë trajtohen njësoj te të dyja | Rreshtat me së paku 5 regjistrime identike kanë distancë 0 te të dyja metrikat (71.9%), sepse diferenca 0 jep 0 në çdo metrikë. |

## Dokumentimi i detyrës

- **Input:** matrica e standardizuar e 23 nëntorit (28,705 rreshta, 4 veti).
- **Çka u bë:** KNN me `metric='manhattan'`, pragu P95, krahasim me KNN euklidiane: anomalitë e përbashkëta dhe ato vetëm te njëra metrikë, raporti L1 / L2, 10 rastet më të veçuara.
- **Rreshta para / pas:** 46,456 / 46,456. Manhattan shënon 1,435 rreshta, 1,335 prej tyre të përbashkëta me L2. Asnjë vlerë nuk u fshi ose u ndryshua.
- **Pse u bë:** Që të shihet sa varet rezultati i KNN nga metrika dhe cila metrikë mbahet.
- **Output:** tabela Metrika | Pragu P95 | n anomali | Të përbashkëta | Vetëm te kjo metrikë dhe vendimi te `reports/perjashtuesit_knn_metrika.md`, `reports/figures/04_knn_metrika.png`, seksioni 8 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: KNN Manhattan kundrejt Euklidianes`.
- **Decision + Rationale:** shih seksionin "Vendimi dhe arsyetimi".
