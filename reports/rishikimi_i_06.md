# Rishikimi i `06_eksplorimi.ipynb`

**Rishikoi:** Dafina Keqmezi
**Data:** 06.12.2026
**Versioni i rishikuar:** commit `a7d3db6` (ndryshimi i fundit i 06, 05.12.2026)
**Statusi:** Notebook-u ekzekutohet nga fillimi në fund pa gabime, dhe numrat në raportet `eda_*.md` përputhen me notebook-un. Mbeten 2 probleme të rëndësishme dhe 5 vërejtje më të vogla, të listuara më poshtë. Asnjë skedar i 06 nuk u ndryshua gjatë rishikimit.
**Rishikimi i dytë:** 06.12.2026, commit `f4a3175`. Të 7 vërejtjet janë mbyllur dhe mbeten 3 vërejtje të ulëta. Shih seksionin "Rishikimi i dytë" në fund.

## Si u kontrollua

- Repo-ja u klonua në një folder të përkohshëm, dhe 06 u ekzekutua atje me **Restart & Run All** (`jupyter nbconvert --execute`, kernel i ri). Kështu skedarët e repo-s mbetën të paprekur, dhe çdo output që ndryshon duket te `git status` i klonit.
- Mjedisi: Python 3.14.2, pandas 3.0.1, numpy 2.4.0, scipy 1.16.3, scikit-learn 1.8.0, matplotlib 3.10.8. Këto versione nuk janë ato të `requirements.txt`, prandaj rezultati tregon edhe sa i qëndrueshëm është notebook-u ndaj versioneve.
- Daljet e reja u krahasuan me ato të commit-uara:
  - Markdown-et: tekst identik.
  - CSV-të: krahasim numerik i çdo qelize.
  - Figurat: krahasim piksel për piksel, plus një kontroll vizual.
- `reports/eda_numerike.csv` u rillogarit nga `processed/biodiversity_features.csv`.
- 06 u ekzekutua edhe mbi `processed/biodiversity_final.csv` në klon, për të parë çka ndryshon në detyrën e 30 nëntorit.

## Rezultati i ekzekutimit

| Kontrolli | Rezultati |
|---|---|
| Ekzekutimi nga zero | 17 qeliza kodi, 0 gabime, 34 sekonda. `execution_count` i commit-uar është 1–17 me radhë. |
| Raportet `eda_*.md` dhe `eksplorimi_plani.md` | Identike me commit-in. Numrat në tekst përputhen me notebook-un. |
| CSV-të | 6 skedarë ndryshojnë vetëm në shifrat e fundit të presjes dhjetore (diferenca relative ≤ 1e-13): `eda_ca_inercia`, `eda_ca_koordinatat`, `eda_diferencat`, `eda_klasteret_k`, `eda_normaliteti`, `eda_perpjekje_pritja`. Nuk është gabim. |
| Figurat | 27 figura ndryshojnë në 2–16% të pikselëve, sepse janë vizatuar me matplotlib 3.11.2 dhe këtu me 3.10.8. Përmbajtja është e njëjtë: u kontrollua vizualisht `06_distancat.png`. |
| Referencat e figurave | Çdo figurë që përmendet në raporte ekziston në `reports/figures/`. |
| `eda_numerike.csv` | 47 kolona × 12 statistika: 0 dallime nga rillogaritja. |

## Gabimet dhe vërejtjet

| # | Rëndësia | Ku | Problemi | Sugjerimi |
|---|---|---|---|---|
| 1 | E lartë | `reports/eda_numerike.csv`, `reports/eda_numerike.md` (detyra e 19 nëntorit) | Asnjë qelizë e 06 nuk i prodhon. U shtuan në commit-in `39b9ca7` pa kodin që i llogarit. Seksioni 4 e lexon CSV-në (`pd.read_csv(REPORTS_DIR / "eda_numerike.csv")`), prandaj 06 nuk mund të rindërtohet nga zero pa këtë skedar. Numrat janë të saktë. | Shto një seksion "Statistikat përmbledhëse numerike" para seksionit 4, me kodin që shkruan CSV-në dhe paragrafin. |
| 2 | E lartë | Gjithë notebook-u (detyra e 30 nëntorit) | 06 lexon ende `biodiversity_features.csv`. Rezultatet mbi `biodiversity_final.csv` dhe tabela e diferencave para/pas mungojnë. | Shih seksionin "Prova mbi të dhënat finale" më poshtë: duhet ndryshuar rruga e skedarit dhe dy `assert`. |
| 3 | Mesatare | Seksionet 2–15 | Vetëm seksioni 1 ka fushat e dokumentimit (Input, Çka u bë, Rreshta para/pas, Pse, Output, Commit). Raportet `eda_*.md` kanë "Vendimi", por jo këto fusha. Sipas README-së, çdo seksion mbyllet me këtë qelizë. | Shto qelizën e dokumentimit në fund të çdo seksioni. |
| 4 | Mesatare | `requirements.txt` | 06 importon `matplotlib`, por paketa nuk është në `requirements.txt`. Me një version tjetër figurat dalin me piksel të ndryshëm (pika "Figurat" më lart). | Shto `matplotlib==3.11.2`, versionin me të cilin janë bërë figurat. Kjo lidhet me detyrën e Delizës për `requirements.txt` (3 dhjetor). |
| 5 | E ulët | Qeliza 0 | Shkruan "Versioni 1.0, Data 19.11.2026" dhe "Deri më 29.11.2026 punohet mbi `biodiversity_features.csv`", ndërsa notebook-u ka seksione deri më 5 dhjetor. | Përditësoje pas ri-ekzekutimit mbi skedarin final. |
| 6 | E ulët | Titujt e seksioneve | Vetëm seksionet 1 dhe 10 kanë datë në titull: "(19 nëntor)" dhe "(26 nëntor)". Plani e ka planin e eksplorimit më 18 nëntor. | Njëso titujt: ose datë te të gjithë, ose te asnjëri. |
| 7 | E ulët | `reports/eda_korrelacioni.md` | Heatmap-et `06_korrelacioni_komuna.png` dhe `06_korrelacioni_regjistrime.png` (output i planit më 24 nëntor) nuk përmenden në raport. | Përmendi te raporti. Kjo hyn te detyra "Figurat finale" (3 dhjetor). |

## Prova mbi të dhënat finale

Në klon, `FEATURES_PATH` u ndryshua në `processed/biodiversity_final.csv`. Për ta çuar notebook-un deri në fund u desh të ndryshohen dy `assert`:

- `assert df.shape == (46_456, 128)`, që përsëritet në 9 qeliza. Skedari final ka 138 kolona: 10 flamujt e mënjanimit.
- `assert int(df["elevation"].isna().sum()) == 40_288` te seksioni 10. Te skedari final vlera është 40,293, sepse 5 lartësi mbi Gjeravicë janë maskuar.

Me këto dy ndryshime notebook-u përfundon pa gabime. Asnjë rresht nuk është larguar, prandaj ndryshojnë vetëm rezultatet që përdorin `elevation`:

| Seksioni | Para (features) | Pas (final) |
|---|---|---|
| 10. Kruskal-Wallis (Insekte, Bimë, Kërpudha) | n = 6,148, H = 1,622.6, ε² = 0.264 | n = 6,143, H = 1,626.4, ε² = 0.265 |
| 10. Dunn, Bimë kundrejt Kërpudha | r = −0.877 | r = −0.887 |
| 10. Dunn, Insekte kundrejt Bimë | r = −0.080 | r = −0.074 |
| 10. Mann-Whitney brenda/jashtë, Bimë | r = 0.898 | r = 0.895 |
| 10. Lartësia e njohur | 6,168 rreshta | 6,163 rreshta |
| 4. Normaliteti i `elevation` | n = 6,168 | n = 6,163; vendimi mbetet "jo normale" |
| 7. Korrelacionet me `elevation` | Pearson `year` × `elevation` −0.169 | −0.154; Spearman ndryshon më së shumti 0.005 |
| `eda_numerike.csv` | — | ndryshojnë statistikat e `elevation` (count, mesatarja, maksimumi etj.) |

Të gjitha përfundimet dhe etiketat e efektit ("e fortë", "e papërfillshme") mbeten të njëjta. Seksionet e tjera, si kategoriket, χ², Jaccard, SMC, PCA, distancat, klasterët dhe CA, japin të njëjtat rezultate, sepse numrat e rreshtave sipas komunës, rajonit, grupit dhe species nuk ndryshojnë.

## Çka nuk u kontrollua

Seksioni i raportit të Jetës (1 dhjetor, "Dokumentimi: eksplorimi + gjetjet") nuk është ende në repo. Prandaj numrat u krahasuan me raportet `eda_*.md`, nga të cilat do të ndërtohet ai seksion. Kur seksioni të shtohet, numrat e tij duhet krahasuar me këto raporte.

## Dokumentimi i detyrës (3 dhjetor, rishikimi i 06)

1. **Input:** `notebooks/06_eksplorimi.ipynb` (commit `a7d3db6`), raportet `reports/eda_*.md` dhe `eda_*.csv`, figurat `reports/figures/06_*.png`, `processed/biodiversity_features.csv` dhe `processed/biodiversity_final.csv`.
2. **Çka u bë:**
   - Restart & Run All në një klon të repo-s.
   - Krahasimi i çdo outputi me versionin e commit-uar.
   - Rillogaritja e `eda_numerike.csv`.
   - Kontrolli i referencave të figurave dhe i fushave të dokumentimit.
   - Prova mbi `biodiversity_final.csv`.
3. **Rreshta para / pas:** 46,456 / 46,456. Asnjë skedar i 06, i `processed/` ose i `reports/` nuk u ndryshua. Të gjitha provat u bënë në klon.
4. **Pse u bë:** Sipas planit, çdo notebook rishikohet nga një anëtare tjetër para bashkimit të raportit final (4 dhjetor). Rishikimi kontrollon që notebook-u ekzekutohet nga zero dhe që numrat në raporte përputhen me të.
5. **Output:** lista e gabimeve në 06: `reports/rishikimi_i_06.md`.
6. **Commit:** `Dafina: rishikimi i 06`.

## Rishikimi i dytë (06.12.2026)

**Versioni i rishikuar:** commit `f4a3175` (ndryshimi i fundit i 06 është `aa82cd1`, 06.12.2026)
**Statusi:** Të 7 vërejtjet e rishikimit të parë janë mbyllur. 06 ekzekutohet nga zero pa gabime, edhe mbi të dhënat finale. Seksioni i raportit të Jetës u kontrollua dhe nuk ka mospërputhje. Mbeten 3 vërejtje të ulëta, dhe asnjëra nuk i ndryshon rezultatet. Asnjë skedar i 06 nuk u ndryshua.

### Si u kontrollua

- Klon i ri i repo-s, në të njëjtin mjedis si herën e parë: Python 3.14.2, pandas 3.0.1, numpy 2.4.0, scipy 1.16.3, scikit-learn 1.8.0, matplotlib 3.10.8.
- 06 u ekzekutua nga zero në të dy mënyrat: parazgjedhja (`biodiversity_features.csv`) dhe `EDA_SOURCE=final` (`biodiversity_final.csv`). Pastaj u ekzekutua `scripts/compare_eda_final.py`.
- U ekzekutuan edhe katër skriptat e tjera: `describe_eda_distributions.py`, `compare_eda_skewness.py`, `check_eda_distance_metrics.py`, `compare_eda_cosine.py`.
- Numrat e `reports/raporti_pjesa_2_eksplorimi.md` u krahasuan me daljet e notebook-ut dhe me raportet `eda_*`.

### Rezultati i ekzekutimit

| Kontrolli | Rezultati |
|---|---|
| Ekzekutimi nga zero | 21 qeliza kodi, 0 gabime, 0 paralajmërime, 43 sekonda. `execution_count` i commit-uar është 1–21 me radhë. |
| Raportet `.md` | Identike me commit-in. |
| CSV-të | 33 skedarë `eda_*.csv`. 25 janë numerikisht identikë. 8 ndryshojnë vetëm në shifrat e fundit: `eda_boxcox_normaliteti` deri në 1.9e-05, `eda_boxcox` 6.2e-07, `eda_normaliteti` 4.3e-07, të tjerët nën 1e-13. Asnjë vendim nuk ndryshon. |
| Figurat | Ndryshojnë në piksel, si herën e parë, sepse këtu matplotlib është 3.10.8 dhe jo 3.11.2. |
| Ekzekutimi me `EDA_SOURCE=final` | 21 qeliza kodi, 0 gabime, 52 sekonda. `reports/eda_final.md` del identik me commit-in, dhe numrat e tij përputhen me tabelën "Prova mbi të dhënat finale" më lart: Kruskal-Wallis n = 6,143, H = 1,626.4, ε² = 0.265; Dunn −0.887 dhe −0.074; Mann-Whitney te bimët 0.895; 6,163 rreshta me lartësi; Pearson `year` × `elevation` −0.154. |
| Skriptat | `describe_eda_distributions.py`, `compare_eda_skewness.py` dhe `check_eda_distance_metrics.py` përfundojnë pa gabime, dhe daljet përputhen me commit-in (diferenca më e madhe 4.6e-15). `compare_eda_final.py` përfundon pa gabime: te `eda_final_diferencat.csv` 3 nga 144 rreshtat ndryshojnë në shifrën e tetë (Yeo-Johnson i `elevation`). `compare_eda_cosine.py` ndalet pa `MPLBACKEND=Agg`: vërejtja 8. |
| Seksioni i raportit | `reports/raporti_pjesa_2_eksplorimi.md`: 378 numra të kontrolluar, 0 mospërputhje. Të 16 figurat e tij ekzistojnë. |

### Statusi i vërejtjeve të rishikimit të parë

| # | Vërejtja | Statusi | Si u verifikua |
|---|---|---|---|
| 1 | `eda_numerike.csv` nuk prodhohej nga asnjë qelizë | Mbyllur | Seksioni 1A e llogarit dhe e shkruan CSV-në, dhe e krahason me versionin e commit-uar. |
| 2 | 06 nuk ishte ekzekutuar mbi `biodiversity_final.csv` | Mbyllur | Mënyra `EDA_SOURCE=final` shkruan te `reports/eda_final/`, dhe `reports/eda_final.md` jep tabelën para/pas. |
| 3 | Fushat e dokumentimit vetëm te seksioni 1 | Mbyllur | 19 qeliza dokumentimi, një për çdo seksion (1, 1A, 2–18). |
| 4 | `matplotlib` mungonte te `requirements.txt` | Mbyllur | `matplotlib==3.11.2` është te `requirements.txt`. |
| 5 | Versioni dhe data te qeliza 0 | Mbyllur | Qeliza 0 shkruan versionin 1.1 dhe datën 06.12.2026. |
| 6 | Data vetëm te dy tituj seksionesh | Mbyllur | Asnjë titull seksioni nuk ka datë. |
| 7 | Heatmap-et nuk përmendeshin te `eda_korrelacioni.md` | Mbyllur | Të dyja përmenden te rreshti 12 i raportit. |

Pika te "Çka nuk u kontrollua" është mbyllur po ashtu: seksioni i raportit të Jetës është në repo dhe u kontrollua (rreshti i fundit i tabelës së rezultateve).

### Vërejtje të reja

| # | Rëndësia | Ku | Problemi | Sugjerimi |
|---|---|---|---|---|
| 8 | E ulët | `scripts/compare_eda_cosine.py`, rreshti 94 | Skripta përdor backend-in e parazgjedhur të matplotlib. Në këtë kompjuter Tk nuk funksionon, prandaj ajo ndalet me `TclError` te `plt.subplots`. Me `MPLBACKEND=Agg` përfundon pa gabime dhe daljet përputhen me commit-in. | Shto `matplotlib.use("Agg")` para importit të `pyplot`. |
| 9 | E ulët | `scripts/compare_eda_final.py` | Skripta i krahason figurat bajt për bajt me ato te `reports/figures/`. Docstring-u thotë të ekzekutohet vetëm 06 me `EDA_SOURCE=final` para saj. Në një mjedis me version tjetër të matplotlib kjo jep 0 nga 29 figura identike: `eda_final.md` shkruan "Ndryshojnë 29, të gjitha të lidhura me lartësinë" dhe 147 vlera në vend të 144, dhe 25 figura të panevojshme mbeten te `reports/eda_final/figures/`. Kur 06 ekzekutohet së pari në mënyrën e parazgjedhur në të njëjtin mjedis, `eda_final.md` del identik me commit-in. | Shkruaj radhën te docstring-u dhe te README: 06 në mënyrën e parazgjedhur, 06 me `EDA_SOURCE=final`, pastaj skripta. |
| 10 | E ulët | Thirrjet `to_csv` të 06 dhe të skriptave | Në Windows CSV-të shkruhen me fund rreshti CRLF. `.gitattributes` i kthen në LF në commit, prandaj përmbajtja nuk ndryshon. Megjithatë, pas çdo ekzekutimi `git status` i tregon të 33 CSV-të si të ndryshuara. | Shto `lineterminator="\n"` te `to_csv`, si te 05. |

### Çka nuk u kontrollua

- Ekzekutimi me versionet e `requirements.txt` (Python 3.13.5, pandas 3.0.6, numpy 2.5.4, scipy 1.18.1, matplotlib 3.11.2) ose në macOS. Prandaj nuk u vërtetua që figurat dalin bajt për bajt si ato të commit-uara.

### Dokumentimi i detyrës (rishikimi i dytë i 06)

1. **Input:** `notebooks/06_eksplorimi.ipynb` (commit `f4a3175`), `scripts/*eda*.py`, raportet `reports/eda_*.md` dhe `eda_*.csv`, `reports/eda_final.md`, `reports/eda_final/`, `reports/raporti_pjesa_2_eksplorimi.md`, `processed/biodiversity_features.csv` dhe `processed/biodiversity_final.csv`.
2. **Çka u bë:**
   - Restart & Run All në një klon të ri, në të dy mënyrat.
   - Krahasimi i çdo outputi me versionin e commit-uar.
   - Ekzekutimi i pesë skriptave të eksplorimit.
   - Kontrolli i 7 vërejtjeve të rishikimit të parë.
   - Kontrolli i numrave dhe i figurave të seksionit të raportit.
3. **Rreshta para / pas:** 46,456 / 46,456. Asnjë skedar i 06, i `processed/` ose i `reports/` nuk u ndryshua, përveç këtij rishikimi. Të gjitha provat u bënë në klon.
4. **Pse u bë:** rishikimi i parë la 7 vërejtje dhe një pjesë të pakontrolluar. Para dorëzimit duhej vërtetuar që janë mbyllur dhe që seksioni i raportit përputhet me notebook-un.
5. **Output:** seksioni "Rishikimi i dytë" te `reports/rishikimi_i_06.md`.
6. **Commit:** `Re-check the reviews of notebooks 05 and 06 after the fixes`.
