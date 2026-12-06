# Validimi i Pjesës II

**Rezultati: 10 PASS / 0 FAIL.**

Checkpoint-i: 46,456 regjistrime × 138 kolona. Rreshta të larguar: 0. Vlera të maskuara: 5.

| Kontrolli | Rezultati |
| --- | --- |
| Diapazoni i koordinatave | PASS |
| Numërimet, pasiguria dhe lartësitë e vlefshme | PASS |
| Skajet e intervaleve janë të parsueshme dhe të renditura | PASS |
| Të pesë gabimet e konfirmuara mbeten të maskuara | PASS |
| ID-të e larguara përputhen saktësisht me log-un | PASS |
| Vlerat e maskuara përputhen me log-un | PASS |
| Dimensionet përputhen me checkpoint-in dhe log-un | PASS |
| Dhjetë flamujt e Pjesës II përmbajnë vetëm 0 dhe 1 | PASS |
| Dataset-i origjinal dhe CSV-të e Pjesës I përputhen me SHA-256 | PASS |
| Checkpoint-i i Pjesës II përputhet me SHA-256 | PASS |

Vlerat me verifikim të hapur ruhen sipas vendimeve të dokumentuara. Kontrollet e vlefshmërisë mbulojnë rregullat e mënjanimit dhe gabimet e konfirmuara.

Suita e testeve ekzekutohet nga rrënja e repo-s me `python -m pytest -q tests`.
