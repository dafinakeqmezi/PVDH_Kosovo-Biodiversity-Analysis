# Riprodhueshmëria e Pjesës I dhe II

**Data:** 31.10.2026  
**Rezultati:** të gjitha fazat kaluan në një mjedis virtual të ri, me Python 3.13.5 në macOS arm64.

Pjesa II është në seksionin [Pjesa II](#pjesa-ii), më poshtë.

Varësitë u instaluan nga `requirements.txt` në një venv të ri, pa përdorur paketat e mjedisit ekzistues. Versionet e varësive të drejtpërdrejta janë të fiksuara; `requirements-lock.txt` regjistron edhe varësitë transitore të këtij mjedisi. Instalimi në platforma të tjera nuk është testuar.

## Procedura

[run_pipeline.py](../scripts/run_pipeline.py) krijon një klon lokal të përkohshëm dhe kopjon notebook-ët, skriptet dhe testet aktuale. Të dhënat e repo-s së punës nuk ndryshohen. Kernel-i i çdo notebook-u përdor pikërisht Python-in me të cilin thirret skripti, jo një kernel tjetër të instaluar globalisht.

Në klonin e provës largohen daljet e derivuara nga `processed/`, përveç cache-it të publikuesve dhe CSV/schema/manifestit të ngrirë që shërbejnë si referencë krahasimi. Kështu, tabela e komunave, inventarët, log-u, kopja e ndërmjetme, agregimet, mostrat, vetitë dhe PCA rigjenerohen nga kodi. Burimet e jashtme përdoren nga cache-i dhe tabelat referuese të dokumentuara, jo nga një shkarkim i ri API.

| Rendi | Faza | Rezultati |
| --- | --- | --- |
| 1 | Notebook-u 01b: përmbledhja e burimeve nga cache-i | PASS |
| 2 | Notebook-u 01, para seksionit 8: diagnostikimi dhe tabela e komunave | PASS |
| 3 | Notebook-u 02: pastrimi, checkpoint-i dhe validimi | PASS |
| 4 | Notebook-u 01 i plotë: agregimet origjinale dhe v2 | PASS |
| 5 | Notebook-u 03 i plotë: vetitë dhe eksportimi i matricave/PCA v1/v2 | PASS |
| 6 | Verifikimi i daljeve të rigjeneruara | 22 PASS / 0 FAIL |
| 7 | Testet ekzistuese | 14 kalojnë |

Faza paraprake e notebook-ut 01 zgjidh varësinë e pastrimit nga `municipalities.csv`. Seksioni 8 i notebook-ut 01 ekzekutohet vetëm pasi ekziston checkpoint-i i pastruar. Gjurmët e fazave janë në [ekzekutimi_pipeline.json](ekzekutimi_pipeline.json).

## Notebook-u 03

Qeliza `execute-feature-pipeline` lexon checkpoint-in me schema-n ekzistuese, kontrollon hash-et dhe ndërton vetitë. Ajo thërret standardizimin dhe PCA-në për të dy versionet e agregimit dhe shkruan pesë skedarë:

- `processed/biodiversity_features.csv`: 46,456 × 128.
- `processed/matrica_pca_komuna_taxon.csv` dhe versionin `_v2`: 38 × 8.
- `processed/pca_municipalities.csv` dhe versionin `_v2`: 38 × 5.

Kontrollohen ID-të unike, 83 kolonat bazë të pandryshuara, mbulimi i publikuesve, kodimi one-hot dhe standardizimi. Loader-i i schema-s importohet nga notebook-u 02 si përkufizim funksioni; qelizat e pastrimit nuk ekzekutohen nga notebook-u 03.

**Decision + Rationale:** Prova kryhet në kopje të izoluar për të ruajtur checkpoint-in. Daljet e rigjeneruara verifikohen para çdo propozimi për zëvendësim; këtu nuk nevojitet ndryshim i të dhënave të ruajtura.

## Pjesa II

**Data:** 06.12.2026
**Rezultati:** pipeline-i me notebook-ët 04, 05 dhe 06 kaloi në macOS më 3 dhe 5 dhjetor, dhe në Windows më 6 dhjetor. Në ekzekutimin e fundit kaluan të 12 fazat, verifikuesi dha 31 PASS / 0 FAIL dhe kaluan 19 nga 19 testet.

### Procedura

Pas notebook-ut 03, [run_pipeline.py](../scripts/run_pipeline.py) vazhdon me Pjesën II. Notebook-u 04 ekzekutohet së pari deri para seksionit 18, sepse 05 lexon flamujt që shkruan 04, ndërsa seksionet 18 dhe 19 të 04 lexojnë dataset-in final që shkruan 05. Pastaj ekzekutohen 05, 04 i plotë dhe 06, dhe në fund `scripts/verify_processed.py` dhe `pytest`. Notebook-ët 02 dhe 05 i rindërtojnë checkpoint-et dhe i krahasojnë me kopjet e ngrira. Hash-et e skedarëve te `dataset/` dhe `processed/` të repo-s krahasohen para dhe pas ekzekutimit, dhe skripti dështon nëse ndryshon ndonjëri.

Tabela jep fazat e ekzekutimit të 6 dhjetorit. Kohët varen nga kompjuteri.

| Rendi | Faza | Rezultati | Koha (s) |
| --- | --- | --- | ---: |
| 1 | Notebook-u 01b | PASS | 1.84 |
| 2 | Notebook-u 01, para seksionit 8 | PASS | 15.56 |
| 3 | Notebook-u 02 | PASS | 34.28 |
| 4 | Notebook-u 01 i plotë | PASS | 18.47 |
| 5 | Notebook-u 03 | PASS | 8.23 |
| 6 | Krahasimi i vetive me checkpoint-in e ngrirë | PASS | 2.62 |
| 7 | Notebook-u 04, para seksionit 18 | PASS | 79.14 |
| 8 | Notebook-u 05 | PASS | 29.97 |
| 9 | Notebook-u 04 i plotë | PASS | 89.71 |
| 10 | Notebook-u 06 | PASS | 16.78 |
| 11 | Verifikuesi | 31 PASS / 0 FAIL | 13.36 |
| 12 | pytest | 19 kalojnë | 10.87 |

### Ekzekutimet

| Data | Burimi | Mjedisi | Fazat | Verifikuesi | Testet |
| --- | --- | --- | --- | --- | --- |
| 3 dhjetor | nuk u regjistrua | macOS arm64, Python 3.13.5, `requirements-lock.txt` | 12 PASS | 22 PASS te Pjesa I; validimi i 05: 10 PASS | 18 kalojnë |
| 5 dhjetor | `b867a4b` dhe 2 skedarë jashtë commit-it | Python 3.13.5, `requirements-lock.txt` | 12 PASS | 31 PASS / 0 FAIL | 18 kalojnë |
| 6 dhjetor, prova e parë | `a79ecdd` dhe 4 skedarë jashtë commit-it | Windows 11, Python 3.14.2, `requirements.txt` | FAIL te 02 | — | — |
| 6 dhjetor | `a79ecdd` dhe 5 skedarë jashtë commit-it | Windows 11, Python 3.14.2, `requirements.txt` | 12 PASS | 31 PASS / 0 FAIL | 19 kalojnë |

Ekzekutimi i 3 dhjetorit është te [ekzekutimi_pipeline_pjesa2.json](ekzekutimi_pipeline_pjesa2.json). Ai i 6 dhjetorit është te [ekzekutimi_nga_zero_pjesa2.json](ekzekutimi_nga_zero_pjesa2.json), me atë të 5 dhjetorit te `previous_run`. Skedarët jashtë commit-it janë skedarët e kopjes së punës që pipeline-i i kopjon mbi klonin. Më 6 dhjetor ishin katër notebook-ë (02, 04, 05, 06) dhe `scripts/compare_eda_skewness.py`, dhe janë pjesë e commit-it që e regjistron këtë ekzekutim. Testi i 19-të, për tolerancën e kolonave `log1p`, u shtua me rregullimin `91352dd`.

### Prova në Windows

Ekzekutimi i parë në Windows u ndal te notebook-u 02. Manifesti i rindërtuar kishte rrugën `dataset\kosovo_overall_biodiversity.csv`, ndërsa manifesti i ngrirë ka `dataset/kosovo_overall_biodiversity.csv`, sepse `str()` i një rruge përdor ndarësin e sistemit. Hash-et e CSV-së, të schema-s dhe të log-ut të pastrimit përputheshin. Rregullimi `91352dd` i kishte njësuar fundet e rreshtave, por jo ndarësin. Tani tri rrugët e manifestit shkruhen me `as_posix()`. Në macOS dhe Linux teksti është i njëjtë, prandaj manifesti i ngrirë dhe daljet e ruajta të notebook-ut 02 nuk ndryshojnë. Ekzekutimi i dytë kaloi i plotë.

Në klonin e përkohshëm, skedarët e rindërtuar ndryshojnë nga ata të repo-s vetëm në fundet e rreshtave (CRLF), me dy përjashtime: te `processed/pca_municipalities.csv` dhe `reports/eda_klasteret_k.csv` diferenca më e madhe është 8e-15 dhe 6e-14, pra rrumbullakim. Verifikuesi i krahason me tolerancë. `processed/menjanimi_log.csv` i rindërtuar ka të njëjtin SHA-256 si ai i repo-s, dhe `reports/05_anomalite_kolektive.csv` po ashtu, pas kthimit në LF. Seksioni i detektimit i raportit, që e shkruan notebook-u 04, doli identik me atë të repo-s. Figurat e 06 dhe `05_anomalite_kolektive.png` dolën identike byte për byte. Figurat e 04 dhe dy figurat e kohës së 05 nuk janë identike byte për byte me ato të repo-s, dhe matjet e kohës varen nga kompjuteri.

### Kufizimet

- `requirements-lock.txt` u krijua në macOS. Në Windows u përdor `requirements.txt`, me të njëjtat versione të varësive të drejtpërdrejta, në një venv të ri ku nuk u instalua asgjë tjetër.
- Python 3.14.2, në vend të 3.13.5, nuk ndryshoi asnjë nga rezultatet e kontrolluara.
- Burimet e jashtme përdoren nga cache-i, si te Pjesa I.

### Dokumentimi i detyrës: ekzekutimi i plotë (3 dhjetor)

1. **Input:** `scripts/run_pipeline.py` i Pjesës I, notebook-ët 04, 05 dhe 06, `requirements.txt` dhe `requirements-lock.txt`.
2. **Çka u bë:**
   - U shtuan në pipeline fazat 04 (para seksionit 18), 05, 04 i plotë dhe 06, pas fazave të Pjesës I.
   - `requirements.txt` mban versionet e fiksuara të varësive të drejtpërdrejta të të dy pjesëve: pandas 3.0.6, numpy 2.5.4, scipy 1.18.1, scikit-learn 1.9.1, matplotlib 3.11.2, jupyter 1.1.1, nbclient 0.11.0, nbconvert 7.17.1, ipykernel 7.4.0 dhe pytest 9.0.2. Për Pjesën II u shtuan pytest (`2ff9eff`) dhe matplotlib (`69552ca`).
   - Ekzekutimi në një venv të ri në macOS kaloi të 12 fazat.
3. **Rreshta para / pas:** 46,456 / 46,456, me 128 kolona në hyrje dhe 138 në dataset-in final. Ekzekutimi bëhet në një klon të përkohshëm, prandaj skedarët e repo-s nuk ndryshojnë.
4. **Pse u bë:** që rezultatet e Pjesës II të rindërtohen nga kodi, në rendin e duhur dhe me varësi të njohura, jo nga një kernel me gjendje të mbetur.
5. **Output:** rezultati i ekzekutimit, [ekzekutimi_pipeline_pjesa2.json](ekzekutimi_pipeline_pjesa2.json), dhe `requirements.txt`.
6. **Commit:** `Run the Part II notebooks in the reproducible pipeline`.

### Dokumentimi i detyrës: ekzekutimi i fundit nga zero (5 dhjetor, përsëritur më 6 dhjetor)

1. **Input:** një klon i ri i repo-s, një venv i ri me `requirements.txt`, `scripts/run_pipeline.py`, `scripts/verify_processed.py` dhe `tests/`.
2. **Çka u bë:**
   - 5 dhjetor: ekzekutimi nga `b867a4b`, me dy skedarë jashtë commit-it, kaloi të 12 fazat. Verifikuesi dha 31 PASS / 0 FAIL dhe kaluan 18 teste. Notebook-u 05 u ruajt me rezultatet e ekzekutimit.
   - 6 dhjetor: rregullimi `91352dd` njësoi fundet e rreshtave të checkpoint-eve dhe shtoi testin e 19-të. Prova në Windows gjeti gabimin e ndarësit në manifestin e notebook-ut 02, i cili u rregullua. Ekzekutimi i përsëritur kaloi të 12 fazat, me 31 PASS / 0 FAIL dhe 19 nga 19 teste.
3. **Rreshta para / pas:** 46,456 / 46,456. Hash-et e `dataset/` dhe `processed/` të repo-s ishin të njëjta para dhe pas ekzekutimit.
4. **Pse u bë:** që të konfirmohet se dikush që ka vetëm repo-n dhe `requirements.txt` merr të njëjtat rezultate, edhe në një sistem tjetër operativ.
5. **Output:** konfirmimi PASS nga klonimi i ri, [ekzekutimi_nga_zero_pjesa2.json](ekzekutimi_nga_zero_pjesa2.json), dhe ky seksion.
6. **Commit:** `Record the clean pipeline run and save notebook outputs`, `Fix cross-platform checkpoint reproducibility` dhe `Finalize Part II documentation and rerun the pipeline on Windows` (mesazh i propozuar).
