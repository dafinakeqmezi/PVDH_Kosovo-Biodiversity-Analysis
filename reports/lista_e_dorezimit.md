# Lista e dorëzimit të Pjesës I dhe II

## Të përfunduara

- [x] Raporti i përbashkët: [raporti_pjesa_1.md](raporti_pjesa_1.md).
- [x] Dataset-i origjinal i pandryshuar; checkpoint-i me schema, manifest dhe log.
- [x] Mungesat, konvertimet, duplikatet, pastrimi dhe validimi.
- [x] Integrimi, agregimet v1/v2 dhe krahasimi i mostrimit mbi origjinalin.
- [x] Përgatitja e vetive, kodimi, transformimi dhe PCA.
- [x] Notebook-u 03 ka qelizë ekzekutimi dhe eksportimi.
- [x] Prova e pipeline-it në mjedis virtual të ri: [riprodhueshmeria.md](riprodhueshmeria.md).
- [x] Varësitë e drejtpërdrejta dhe ato transitore janë regjistruar.

## Pjesa II

- [x] Notebook-ët [04](../notebooks/04_perjashtuesit.ipynb), [05](../notebooks/05_menjanimi.ipynb) dhe [06](../notebooks/06_eksplorimi.ipynb) janë në repo.
- [x] CSV-ja finale ka 46 456 regjistrime dhe 138 kolona. Pesë korrigjimet e lartësisë janë dokumentuar në [log](../processed/menjanimi_log.csv). Nuk u largua asnjë rresht.
- [x] Flamujt dhe shqyrtimet [v1](05_shqyrtimi_v1.csv), [v2](05_shqyrtimi_v2.csv) dhe tabela e [anomalive kolektive](05_anomalite_kolektive.csv) janë ruajtur.
- [x] [Harta e tipeve](../processed/dtypes_optimized.json), [matjet e kohës](05_koha_ekzekutimit.csv) dhe figurat [lineare](figures/05_koha_lineare.png) e [log-log](figures/05_koha_loglog.png) janë ruajtur.
- [x] [Pipeline-i](../scripts/run_pipeline.py) rindërton rezultatet në një klon të përkohshëm me [varësi të fiksuara](../requirements-lock.txt). [Rezultati i integrimit](ekzekutimi_pipeline_pjesa2.json)
- [x] [Verifikuesi](../scripts/verify_processed.py) dha **31 PASS dhe 0 FAIL**, prej tyre 9 kontrolle për Pjesën II. [Validimi i checkpoint-it](validimi_pjesa2.md)
- [x] Seksionet për [detektimin](raporti_pjesa_2_detektimi.md) dhe [mënjanimin](raporti_pjesa_2_menjanimi.md) janë gati për bashkim.
- [x] Prova e fundit nga një klon i pastër. Notebook-u 05 ka 20 qeliza të ekzekutuara, 19 me rezultate të dukshme.
- [x] Prova nga zero në Windows 11, me Python 3.14.2 dhe `requirements.txt` (6 dhjetor): 12 faza PASS, verifikuesi 31 PASS / 0 FAIL dhe 19 nga 19 teste. [Regjistri](ekzekutimi_nga_zero_pjesa2.json) · [Riprodhueshmëria](riprodhueshmeria.md#pjesa-ii)
- [x] [Raporti i bashkuar](raporti_pjesa_2.md) me tri seksionet është në repo.
- [x] Kontrolli i materialeve finale dhe publikimi i tag-ut `faza1-pjesa2`. Në një klon të ri të `main`, notebook-ët 04, 05 dhe 06 janë me rezultate dhe pa gabime, verifikuesi dha 31 PASS dhe 0 FAIL, dhe kaluan 19 nga 19 testet.
