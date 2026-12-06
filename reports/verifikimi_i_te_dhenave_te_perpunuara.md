# Verifikimi i të dhënave të përpunuara

**Data:** 31.10.2026  
**Rezultati:** 22 PASS / 0 FAIL në kontrollin e rezultateve; 14 teste ekzistuese kalojnë.

Pjesa II është në seksionin [Pjesa II](#pjesa-ii), më poshtë: 31 PASS / 0 FAIL dhe 19 teste.

Ky është kontroll vetëm për lexim. Nuk u ndryshua asnjë skedar në `dataset/` ose `processed/`. Hash-et e të gjithë skedarëve ekzistues në këto dy dosje u krahasuan para dhe pas kontrollit.

## Metoda dhe rezultatet

U ekzekutua [skripti i verifikimit](../scripts/verify_processed.py), i cili lexon funksionet e notebook-ëve pa ekzekutuar qelizat që shkruajnë skedarë. Vetitë, agregimet dhe PCA u rindërtuan në memorie. Krahasimi i agregimeve bëhet sipas çelësit unik, jo sipas renditjes së rreshtave me numërime të barabarta. Krahasimi i PCA lejon ndryshimin ekuivalent të shenjës së komponentëve dhe tolerancë numerike.

| Kontrolli | Rezultati | Evidenca |
| --- | --- | --- |
| Integriteti i checkpoint-it | PASS | Hash-et e burimit, CSV-së dhe schema-s përputhen me manifestin; origjinali përputhet me Git HEAD. |
| Dimensionet dhe identifikuesit | PASS | 46,831 × 42 në origjinal; 46,456 × 83 në të pastruar; saktësisht 375 ID të miratuara largohen. |
| Schema dhe rregullat e vlerave | PASS | Rileximi me schema dhe rregullat numerike/kalendarike të implementuara kalojnë. |
| Duplikatet | PASS | Fituesit dhe grupet e përjashtuara përputhen me vendimin dhe referencën historike. |
| Kolonat bazë në dataset-in e vetive | PASS | Të 83 kolonat e checkpoint-it ruhen, me të njëjtat ID dhe vlera. |
| Ndërtimi i vetive | PASS | Rindërtimi jep 46,456 × 128 dhe përputhet me skedarin e ruajtur. |
| Pesë agregimet v1 | PASS | Komunë, komunë × grup, kohë, klasë × rajon dhe specie përputhen me origjinalin. |
| Pesë agregimet v2 | PASS | Të njëjtat agregime përputhen me dataset-in e pastruar. |
| Matricat e standardizuara dhe PCA, v1/v2 | PASS | Z-score dhe rezultatet e tre komponentëve përputhen me llogaritjet nga matricat përkatëse. |
| One-hot, IUCN dhe log1p | PASS | Kontrolle shtesë të formulave: një 1 për grup dummy, NE/DD pa rang, log1p dhe mungesat të ruajtura. |
| Inventari i mungesave dhe burimet | PASS | Numërimet NaN dhe përqindjet përputhen me origjinalin; totalet për datasetKey përputhen me përmbledhjen e publikuesve. |
| Integrimi i komunave | PASS | Kolonat origjinale ruhen; atributet e bashkuara përputhen me tabelën e komunave. |
| Kopja e ndërmjetme dhe rreshtat e larguar | PASS | Kopja e ndërmjetme është identike me CSV-në e checkpoint-it; ID-të e larguara përputhen me listën e vendimit. |
| Dy mostrat | PASS për origjinalin | Secila ka 10,000 ID unike dhe vlera identike me rreshtat përkatës të origjinalit. |

Tabela grupon kontrollet; numri 22 i referohet grupeve të kontrollit të ekzekutuara nga skripti. [Validimi ekzistues](validimi.md) me 23 PASS është kontroll tjetër i checkpoint-it, jo i njëjti numër testesh.

## Mostrat: kufizim i rëndësishëm

| Skedari | Burimi | Rreshta | ID të larguara më vonë si duplikate |
| --- | --- | ---: | ---: |
| sample_random.csv | Origjinali | 10,000 | 85 |
| sample_stratified.csv | Origjinali | 10,000 | 89 |

Këto nuk janë mostra të pastrimit. Janë të vlefshme për krahasimin e metodave të mostrimit mbi origjinalin. Nëse duhen përdorur për analizë mbi checkpoint-in, duhen rinxjerrë me metodën dhe farën e dokumentuar dhe të ruhen si version i ri. Nuk mjafton të fshihen këto ID nga mostrat: kjo do të ndryshonte madhësinë dhe shpërndarjen pa e përsëritur mostrimin.

## Kufijtë e verifikimit

- Krahasimi konfirmon konsistencën me kodin dhe input-et lokale; nuk provon saktësinë biologjike ose gjeografike të burimit.
- Nuk u rikontrolluan burimet e jashtme/API dhe nuk u krye verifikim GIS i zonave të mbrojtura.
- Për shumicën e daljeve përdoren funksionet ekzistuese për rindërtim, krahas kontrolleve të pavarura për ID, one-hot, rangun IUCN dhe log1p. Një gabim konceptual i përbashkët mes kodit dhe vendimit mund të kërkojë shqyrtim tjetër.
- Notebook-u 03 tani ka qelizë fundore që lexon input-et, thërret funksionet dhe eksporton daljet. Prova e veçantë në mjedis të pastër përfundoi me sukses; shih [riprodhueshmërinë](riprodhueshmeria.md). Ky audit vetë mbetet vetëm për lexim.
- Vlerat ekstreme të ruajtura, NaN-të e lejuara, kufijtë e diskretizimit dhe supozimi semantik për protectedArea mbeten kufizime të dokumentuara, jo gabime që korrigjohen automatikisht këtu.

## Riekzekutimi

Nga rrënja e repo-s, me varësitë të instaluara:

```bash
python scripts/verify_processed.py
python -m unittest discover -s tests -v
```

## Dokumentimi i detyrës

1. **Input:** dataset-i origjinal, skedarët në `processed/`, manifesti/schema, vendimi i duplikateve dhe funksionet e notebook-ëve.
2. **Çka u bë:** Kontroll i integritetit dhe rindërtim në memorie i daljeve kryesore, pa eksportim mbi to.
3. **Rreshta para / pas:** 46,456 / 46,456; **kolona para / pas:** 83 / 83 në checkpoint.
4. **Pse u bë:** Të verifikohet përputhja e rezultateve para përfshirjes në raportin e përbashkët.
5. **Output:** ky raport dhe `scripts/verify_processed.py`.
6. **Commit:** `Consolidate Part I report and verify processed outputs` (mesazh i propozuar).

**Decision + Rationale:** Nuk u gjet mospërputhje numerike në kontrollet e listuara, prandaj nuk u ndryshuan të dhënat. Mostrat etiketohen sipas burimit të tyre real; kufizimet e riprodhueshmërisë nuk fshihen nga rezultati PASS.

## Pjesa II

**Data:** 04.12.2026, ekzekutuar përsëri më 06.12.2026
**Rezultati:** 31 PASS / 0 FAIL, nga 22 kontrollet e Pjesës I dhe 9 të Pjesës II. Kaluan 19 nga 19 testet.

[Skripti i verifikimit](../scripts/verify_processed.py) u zgjerua me nëntë kontrolle për checkpoint-in final dhe për daljet e notebook-ëve 04 dhe 05. Si te Pjesa I, kontrolli është vetëm për lexim.

| Kontrolli | Rezultati | Evidenca |
| --- | --- | --- |
| Skedarët e detyrueshëm | PASS | 21 skedarë të Pjesës II ekzistojnë dhe nuk janë bosh; figurat janë PNG të vlefshme. |
| Dimensionet dhe schema e checkpoint-it | PASS | 46,456 rreshta; 128 kolonat e dataset-it me veti, në të njëjtin rend, dhe 10 flamujt e Pjesës II. |
| Hash-et e ngrira | PASS | SHA-256 i `biodiversity_features.csv`, `biodiversity_final.csv` dhe `menjanimi_log.csv` përputhet me [regjistrin e pipeline-it](ekzekutimi_pipeline_pjesa2.json). |
| Rreshtat në log | PASS | 0 rreshta të larguar; ID-të dhe dimensionet pajtohen me log-un. |
| Vlerat e korrigjuara | PASS | 5 vlera të maskuara, secila me vlerën origjinale dhe arsyen në log. |
| Vlerat e vlefshme dhe intervalet | PASS | Koordinatat, numërimet, pasiguria dhe datat kalojnë rregullat e vlefshmërisë. |
| Flamujt dhe vendimet | PASS | 10 flamuj me vetëm 0 dhe 1, numrat e pritur të vlerave ekstreme dhe 5 lartësi të korrigjuara. |
| Skedarët e flamujve të detektimit | PASS | ID-të e v1 dhe v2, flamujt 0/1 të metodave dhe totalet për metodë pajtohen. |
| Harta e tipeve dhe tabelat e analizës | PASS | Rileximi me tipet e optimizuara, 21 rreshtat e matjeve të kohës dhe 85 grupet kolektive. |

Lista e dorëzimit mori seksionin "Pjesa II": [lista_e_dorezimit.md](lista_e_dorezimit.md). Më 6 dhjetor verifikimi u përsërit në klonin e ri të pipeline-it në Windows, me të njëjtin rezultat; shih [riprodhueshmërinë](riprodhueshmeria.md#pjesa-ii).

### Kufijtë e verifikimit të Pjesës II

- Hash-et krahasohen byte për byte. Në Windows, një kopje pune e krijuar para `.gitattributes` (rregullimi `91352dd`) mund t'i ketë `processed/biodiversity_clean.csv`, `processed/biodiversity_features.csv` dhe dy JSON-at e checkpoint-it me CRLF. Atëherë verifikuesi jep 29 PASS / 2 FAIL ("Checkpoint integrity" dhe "Part II frozen checksums"), edhe pse përmbajtja pa `\r` ka të njëjtin SHA-256. Në një klon të ri skedarët vijnë me LF dhe rezultati është 31 PASS / 0 FAIL.
- Kontrollet konfirmojnë që skedarët përputhen me kodin dhe me vendimet e dokumentuara. Ato nuk vërtetojnë që vendimet për vlerat ekstreme janë të sakta biologjikisht.

### Dokumentimi i detyrës: verifikimi dhe lista e dorëzimit (4 dhjetor)

1. **Input:** `scripts/verify_processed.py` me 22 kontrollet e Pjesës I, `processed/biodiversity_final.csv`, `processed/menjanimi_log.csv`, `processed/outlier_flags_v1.csv`, `processed/outlier_flags_v2.csv`, `processed/dtypes_optimized.json`, tabelat `reports/05_*.csv`, figurat e 05 dhe `reports/ekzekutimi_pipeline_pjesa2.json`.
2. **Çka u bë:** u shtuan nëntë kontrollet e tabelës më sipër dhe skripti u ekzekutua. Lista e dorëzimit mori seksionin "Pjesa II". Më 6 dhjetor verifikimi u përsërit në klonin e ri të pipeline-it në Windows.
3. **Rreshta para / pas:** 46,456 / 46,456. Kontroll vetëm për lexim; asnjë skedar te `dataset/` ose `processed/` nuk ndryshoi.
4. **Pse u bë:** që dorëzimi të mbështetet në një kontroll automatik të skedarëve, jo vetëm në rezultatet e ruajtura të notebook-ëve.
5. **Output:** verifikimi PASS, 31 PASS / 0 FAIL, dhe [lista e dorëzimit](lista_e_dorezimit.md).
6. **Commit:** `Verify Part II outputs and update the submission checklist`.
