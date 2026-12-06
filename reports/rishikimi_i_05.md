# Rishikimi i `05_menjanimi.ipynb`

**Rishikoi:** Jeta Syla
**Për:** Deliza Kadriu (autore e 05)
**Data:** 06.12.2026
**Versioni i rishikuar:** commit `bcde718` (ndryshimi i fundit i 05 është `6d23892`)
**Statusi:** Në Windows notebook-u nuk përfundon me Restart & Run All. Ka 2 gabime të rëndësishme, 1 të mesëm dhe 1 të ulët, të listuara më poshtë. Me dy ndryshime të vogla ai përfundon pa gabime. Asnjë skedar i 05 nuk u ndryshua gjatë rishikimit.

## Si u kontrollua

- Repo-ja u klonua në një folder të përkohshëm (`git clone`), dhe 05 u ekzekutua atje me **Restart & Run All** (`jupyter nbconvert --execute`, kernel i ri). Kështu skedarët e repo-s mbetën të paprekur.
- Kernel-i `python3` i parazgjedhur në këtë kompjuter tregon te Python 3.14 i sistemit, jo te `.venv`. Për këtë arsye u krijua një kernel i veçantë që tregon te `.venv`.
- Mjedisi: Python 3.12.10, pandas 3.0.6, NumPy 2.5.3, SciPy 1.18.1, scikit-learn 1.9.1, Matplotlib 3.11.2. `requirements.txt` kërkon Python 3.13.5 dhe NumPy 2.5.4. Këto dallime u vunë re, por nuk u provuan si shkak i ndonjë gabimi.
- Windows, Git me `core.autocrlf=true`. Repo-ja nuk ka `.gitattributes`.
- Daljet e reja u krahasuan me ato të commit-uara: CSV-të numerikisht, figurat sipas përmbajtjes.
- Për shkakun e gabimeve u bënë një provë e dytë, me kopje me fund rreshti LF dhe me kontrollin e bajteve të qelizës 40 të zëvendësuar me kontroll numerik.

## Rezultati i ekzekutimit

| Kontrolli | Rezultati |
| --- | --- |
| Ekzekutimi nga zero, pa ndryshime | Ndalet te qeliza 40 (`In[14]`) me `ValueError`. Qeliza 43 jep 8 PASS / 2 FAIL. |
| Ekzekutimi pas dy ndryshimeve të sugjeruara | 20 nga 20 qelizat e kodit ekzekutohen, 0 gabime, 56 sekonda. Validimi jep 10 PASS / 0 FAIL. |
| Rezultatet pas ekzekutimit të dytë | Përmbajtja ndryshon vetëm te matjet e kohës: `05_koha_ekzekutimit.csv` dhe dy figurat e kohës. Kjo pritej. |
| `scripts/verify_processed.py` | `UnicodeDecodeError` (cp1252) në Windows. Me `PYTHONUTF8=1`: 31 PASS / 0 FAIL. |
| `pytest tests/test_menjanimi.py` | Nuk u ekzekutua (shih "Çka nuk u kontrollua"). |

## Gabimet dhe vërejtjet

| # | Rëndësia | Ku | Problemi | Sugjerimi |
| --- | --- | --- | --- | --- |
| 1 | E lartë | Qeliza 40 (`In[14]`), seksioni i checkpoint-it | `ValueError: Checkpoint-i i ngrirë ndryshon nga eksporti i ri.` Qeliza krahason bajtat e CSV-së së commit-uar me eksportin e ri. Dallojnë 19 vlera: 13 te `individualCount_log1p` dhe 6 te `coordinateUncertaintyInMeters_log1p`, me diferencë maksimale 1.8e-15. Të gjitha kolonat e tjera janë identike, 46,456 × 138. Pandas në Windows shkruan edhe fund rreshti CRLF, ndërsa skedari i commit-uar është LF. | Krahaso me tolerancë (`assert_frame_equal`, p.sh. `rtol=atol=1e-12`) në vend të bajteve, dhe shkruaj me `lineterminator="\n"`. |
| 2 | E lartë | Qeliza 43, validimi | `AssertionError`, me 8 PASS / 2 FAIL. Të dy FAIL janë kontrollet SHA-256: «Dataset-i origjinal dhe CSV-të e Pjesës I» dhe «Checkpoint-i i Pjesës II». Në Windows, Git me `core.autocrlf=true` i kthen CSV-të në CRLF. Hash-i i `biodiversity_final.csv` në kopje është `3b2e7ee9…`, ndërsa i skedarit të commit-uar është `4694902d…`. Kur qeliza 40 ndalet, hapi `05:freeze` nuk regjistrohet, prandaj ky gabim del bashkë me të parin. | Shto `.gitattributes` me `*.csv text eol=lf`, që CSV-të të mbeten LF në çdo sistem. |
| 3 | Mesatare | `scripts/verify_processed.py`, rreshti 51 | `UnicodeDecodeError` (cp1252) në Windows, sepse `read_text()` thirret pa kodim. Me `PYTHONUTF8=1` jep 31 PASS / 0 FAIL. | Përdor `read_text(encoding="utf-8")`. |
| 4 | E ulët | Rezultatet e 05 | Ndryshojnë vetëm matjet e kohës (`05_koha_ekzekutimit.csv` dhe dy figurat). | Asnjë veprim. Matjet e kohës ndryshojnë çdo herë. |

Gabimet 1 dhe 2 janë të vetmet që e ndalojnë notebook-un. Ato dalin në Windows. Mjedisi i dorëzuar, macOS, nuk i ka.

## Çka nuk u kontrollua

- `pytest tests/test_menjanimi.py` nuk u ekzekutua, sepse `pytest` nuk është i instaluar në `.venv`, edhe pse është te `requirements.txt`.
- Ekzekutimi në macOS ose me Python 3.13.5 dhe NumPy 2.5.4, versionet e `requirements.txt`.

## Dokumentimi i detyrës (rishikimi i 05)

1. **Input:** `notebooks/05_menjanimi.ipynb` (commit `bcde718`), `scripts/verify_processed.py`, `processed/biodiversity_final.csv`, `processed/menjanimi_log.csv` dhe CSV-të `reports/05_*.csv`.
2. **Çka u bë:**
   - Restart & Run All në një klon të repo-s, me kernel që tregon te `.venv`.
   - Krahasimi i çdo outputi me versionin e commit-uar.
   - Gjetja e shkakut të dy gabimeve (tolerancë numerike dhe CRLF).
   - Provë e dytë me dy ndryshimet e sugjeruara.
   - `scripts/verify_processed.py` me dhe pa `PYTHONUTF8=1`.
3. **Rreshta para / pas:** 46,456 / 46,456. Asnjë skedar i 05, i `processed/` ose i `reports/` nuk u ndryshua. Të gjitha provat u bënë në klone.
4. **Pse u bë:** sipas planit, çdo notebook rishikohet nga një anëtare tjetër para bashkimit të raportit final. Rishikimi kontrollon që notebook-u ekzekutohet nga zero dhe tregon çka e ndalon.
5. **Output:** lista e gabimeve në 05: `reports/rishikimi_i_05.md`.
6. **Commit:** `Review the cleaning notebook from a fresh kernel`.

## Rishikimi i dytë, pas korrigjimit

Ky seksion u shtua nga Dafina Keqmezi. Teksti më lart është i Jetës dhe nuk u ndryshua.

**Kontrolloi:** Dafina Keqmezi
**Data:** 06.12.2026
**Versioni i rishikuar:** commit `f4a3175` (ndryshimi i fundit i 05 është `91352dd`, "Fix cross-platform checkpoint reproducibility")
**Statusi:** Të 4 vërejtjet janë mbyllur. Në Windows 05 përfundon me Restart & Run All pa asnjë ndryshim në kod. `pytest`, që mungonte në rishikimin e parë, kalon. Ka një vërejtje të re të ulët: numrat e memories varen nga `pyarrow`. Asnjë skedar i 05 nuk u ndryshua.

### Si u kontrollua

- Klon i ri i repo-s në Windows 11, Git me `core.autocrlf=true`. Repo-ja tani ka `.gitattributes` (`*.csv text eol=lf`), dhe CSV-të e `processed/` dalin me LF në klon.
- Mjedisi: Python 3.14.2, pandas 3.0.1, NumPy 2.4.0, SciPy 1.16.3, scikit-learn 1.8.0, Matplotlib 3.10.8, pyarrow 24.0.0. Nuk janë versionet e `requirements.txt`.
- 05 u ekzekutua nga zero me kernel të ri (`nbclient`), pa asnjë ndryshim.
- U ekzekutuan `python scripts/verify_processed.py`, pa `PYTHONUTF8`, dhe `python -m pytest`.
- Daljet e reja u krahasuan me ato të commit-uara: CSV-të pa fundin e rreshtit, figurat piksel për piksel, daljet e qelizave si tekst.

### Rezultati i ekzekutimit

| Kontrolli | Rezultati |
| --- | --- |
| Ekzekutimi nga zero, pa ndryshime | 20 nga 20 qelizat e kodit ekzekutohen, 0 gabime, 69 sekonda. Validimi (qeliza 43) jep 10 PASS / 0 FAIL. |
| `processed/` | Asnjë skedar nuk ndryshon. `biodiversity_final.csv` dhe `menjanimi_log.csv` mbeten LF. |
| Daljet te `reports/` | Përmbajtja ndryshon vetëm te `05_koha_ekzekutimit.csv`. Tri CSV të tjera (`05_anomalite_kolektive.csv`, `05_ndikimi_ne_agregate.csv`, `05_shqyrtimi_v2.csv`) ndryshojnë vetëm në fundin e rreshtit (CRLF). |
| Figurat | Dy figurat e kohës ndryshojnë, siç pritej. `05_anomalite_kolektive.png` ndryshon në 7.2% të pikselëve, sepse këtu Matplotlib është 3.10.8 dhe jo 3.11.2. |
| `scripts/verify_processed.py`, pa `PYTHONUTF8` | 31 PASS / 0 FAIL. |
| `pytest tests/test_menjanimi.py` | 5 teste, të gjitha kalojnë. Gjithë suita: 19 nga 19. |

### Statusi i vërejtjeve të rishikimit të parë

| # | Vërejtja | Statusi | Si u verifikua |
| --- | --- | --- | --- |
| 1 | Qeliza 40: `ValueError` nga krahasimi i bajteve | Mbyllur | Qeliza 40 thërret `assert_checkpoint_values` nga `scripts/checkpoint_validation.py`. Dy kolonat `log1p` krahasohen me tolerancë absolute 1e-12, të gjitha të tjerat saktësisht. Checkpoint-i shkruhet me `lineterminator="\n"`. Qeliza ekzekutohet pa gabim. |
| 2 | Qeliza 43: 8 PASS / 2 FAIL te SHA-256 | Mbyllur | `.gitattributes` i mban CSV-të me LF. Të dy kontrollet SHA-256 japin PASS. |
| 3 | `scripts/verify_processed.py`: `UnicodeDecodeError` | Mbyllur | Të katër thirrjet `read_text` kanë `encoding="utf-8"`. Skripta jep 31 PASS / 0 FAIL pa `PYTHONUTF8`. |
| 4 | Ndryshojnë vetëm matjet e kohës | Pa veprim | U vërtetua përsëri. Në këtë kompjuter kohët janë rreth 10 herë më të gjata, dhe raportet origjinale / të optimizuara janë të ngjashme (p.sh. 0.80 këtu, 0.77 në commit). |

Nga "Çka nuk u kontrollua", `pytest` tani është ekzekutuar. Ekzekutimi në macOS dhe me versionet e `requirements.txt` mbetet i pakontrolluar edhe këtu.

### Vërejtje e re

| # | Rëndësia | Ku | Problemi | Sugjerimi |
| --- | --- | --- | --- | --- |
| 5 | E ulët | Qelizat 28 dhe 32 (optimizimi i memories) dhe paragrafi i memories te `reports/raporti_pjesa_2_menjanimi.md` | Numrat e memories varen nga `pyarrow`, që nuk është te `requirements.txt`. Raporti jep 155,90 MB → 74,52 MB → 61,01 MB. Në këtë mjedis, ku `pyarrow` është i instaluar, dalin 65.22 MB → 41.46 MB → 27.94 MB. Shkaku u vërtetua me leximin e `biodiversity_features.csv` në të dy mënyrat: 65.22 MB me `string_storage="pyarrow"` dhe 151.53 MB me `"python"`. Me pandas 3 kolonat tekst ruhen me `pyarrow` kur ai është i instaluar. Numrat e raportit janë të saktë për mjedisin e `requirements.txt`, dhe përfundimi (memoria ulet) mbetet. Dallimi i mbetur, 151.53 kundrejt 155.90 MB, nuk u hetua. | Shto te paragrafi "pa `pyarrow`", ose vendos `pd.options.mode.string_storage = "python"` në fillim të 05, që matja të mos varet nga paketat e instaluara. |

### Dokumentimi i detyrës (rishikimi i dytë i 05)

1. **Input:** `notebooks/05_menjanimi.ipynb` (commit `f4a3175`), `scripts/checkpoint_validation.py`, `scripts/verify_processed.py`, `tests/`, `.gitattributes`, `processed/biodiversity_final.csv`, `processed/menjanimi_log.csv` dhe CSV-të `reports/05_*.csv`.
2. **Çka u bë:**
   - Restart & Run All në një klon të ri në Windows, pa asnjë ndryshim.
   - Krahasimi i çdo outputi me versionin e commit-uar.
   - Kontrolli i 4 vërejtjeve të rishikimit të parë kundrejt commit-it `91352dd`.
   - `scripts/verify_processed.py` pa `PYTHONUTF8`, dhe `pytest` për gjithë suitën.
   - Gjetja e shkakut të dallimit te numrat e memories.
3. **Rreshta para / pas:** 46,456 / 46,456. Asnjë skedar i 05, i `processed/` ose i `reports/` nuk u ndryshua, përveç këtij rishikimi. Të gjitha provat u bënë në klon.
4. **Pse u bë:** rishikimi i parë gjeti dy gabime që e ndalonin 05 në Windows dhe nuk e ekzekutoi `pytest`. Para dorëzimit duhej vërtetuar që korrigjimi i mbyll ato.
5. **Output:** seksioni "Rishikimi i dytë, pas korrigjimit" te `reports/rishikimi_i_05.md`.
6. **Commit:** `Re-check the reviews of notebooks 05 and 06 after the fixes`.
