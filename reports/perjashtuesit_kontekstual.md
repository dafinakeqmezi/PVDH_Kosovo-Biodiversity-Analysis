# Përjashtuesit kontekstualë sipas grupit

**Versioni:** 1.0
**Data:** 22.11.2026
**Statusi:** IQR u rillogarit brenda grupeve. Asnjë vlerë nuk fshihet.

## Metoda

- **Shkalla dhe k:** të njëjtat si vendimi i 20 nëntorit: `individualCount` mbi `log1p` me k = 3, `elevation` dhe `coordinateUncertaintyInMeters` lineare me k = 3. Te `year` IQR globale nuk u mbajt; këtu përdoret lineare me k = 3, si te kolonat tjera në nivel rreshti.
- **Grupimet**, sipas planit të 18 nëntorit: `taxon_group` për `individualCount`, `elevation` dhe `coordinateUncertaintyInMeters`; `species` për `individualCount`; `class` për `elevation`; `basisOfRecord` për `year`.
- **Kur llogaritet një grup:** vetëm me së paku 30 vlera dhe Q1 ≠ Q3. Me më pak vlera kuartilet nuk janë të qëndrueshme. Me Q1 = Q3 kufijtë mbyllen te një vlerë dhe shënohet çdo vlerë tjetër.
- **n global:** sa vlera të grupit i shënon kufiri global. **n brenda grupit:** sa i shënon kufiri i llogaritur vetëm me vlerat e grupit.
- Kufijtë dhe numërimet për çdo grup, përfshirë 1,309 speciet, janë te `reports/04_kontekstual_grupet.csv` (1352 rreshta).

## Tabela

| Grupi | Kolona | n global | n brenda grupit |
|---|---|---|---|
| `taxon_group` = Zogj (25,477 vlera) | `individualCount` (log1p, k = 3) | 179 | 105 |
| `taxon_group` = Insekte (2,366 vlera) | `individualCount` (log1p, k = 3) | 1 | 301 |
| `taxon_group` = Bimë (817 vlera) | `individualCount` (log1p, k = 3) | 0 | — (IQR = 0) |
| `taxon_group` = Tjera (206 vlera) | `individualCount` (log1p, k = 3) | 0 | — (IQR = 0) |
| `taxon_group` = Kërpudha (2 vlera) | `individualCount` (log1p, k = 3) | 0 | — (pak vlera) |
| `taxon_group` = E panjohur (1 vlera) | `individualCount` (log1p, k = 3) | 0 | — (pak vlera) |
| `species`: 112 specie me ≥ 30 vlera dhe Q1 ≠ Q3 (23,451 vlera) | `individualCount` (log1p, k = 3) | 178 | 49 |
| `species`: 15 specie me Q1 = Q3 (1,084 vlera) | `individualCount` (log1p, k = 3) | 0 | — (IQR = 0) |
| `species`: 1,182 specie me < 30 vlera (3,984 vlera) | `individualCount` (log1p, k = 3) | 2 | — (pak vlera) |
| `taxon_group` = Insekte (4,597 vlera) | `elevation` (lineare, k = 3) | 0 | 29 |
| `taxon_group` = Bimë (894 vlera) | `elevation` (lineare, k = 3) | 4 | 15 |
| `taxon_group` = Kërpudha (657 vlera) | `elevation` (lineare, k = 3) | 0 | 0 |
| `taxon_group` = Tjera (17 vlera) | `elevation` (lineare, k = 3) | 0 | — (pak vlera) |
| `taxon_group` = E panjohur (3 vlera) | `elevation` (lineare, k = 3) | 0 | — (pak vlera) |
| `class` = Insecta (4,597 vlera) | `elevation` (lineare, k = 3) | 0 | 29 |
| `class` = Magnoliopsida (637 vlera) | `elevation` (lineare, k = 3) | 4 | 0 |
| `class` = Lecanoromycetes (589 vlera) | `elevation` (lineare, k = 3) | 0 | 0 |
| `class` = Liliopsida (240 vlera) | `elevation` (lineare, k = 3) | 0 | 15 |
| `class` = Eurotiomycetes (46 vlera) | `elevation` (lineare, k = 3) | 0 | 2 |
| `class`: 14 klasa me < 30 vlera (56 vlera) | `elevation` (lineare, k = 3) | 0 | — (pak vlera) |
| `taxon_group` = Insekte (9,802 vlera) | `coordinateUncertaintyInMeters` (lineare, k = 3) | 11 | — (IQR = 0) |
| `taxon_group` = Bimë (2,214 vlera) | `coordinateUncertaintyInMeters` (lineare, k = 3) | 6 | 264 |
| `taxon_group` = Zogj (1,717 vlera) | `coordinateUncertaintyInMeters` (lineare, k = 3) | 10 | 203 |
| `taxon_group` = Tjera (694 vlera) | `coordinateUncertaintyInMeters` (lineare, k = 3) | 21 | 26 |
| `taxon_group` = Kërpudha (186 vlera) | `coordinateUncertaintyInMeters` (lineare, k = 3) | 3 | 26 |
| `taxon_group` = E panjohur (30 vlera) | `coordinateUncertaintyInMeters` (lineare, k = 3) | 3 | 5 |
| `basisOfRecord` = HUMAN_OBSERVATION (41,264 vlera) | `year` (lineare, k = 3) | 4,155 | 4,155 |
| `basisOfRecord` = PRESERVED_SPECIMEN (1,428 vlera) | `year` (lineare, k = 3) | 390 | 66 |
| `basisOfRecord` = OCCURRENCE (548 vlera) | `year` (lineare, k = 3) | 485 | 1 |
| `basisOfRecord` = MACHINE_OBSERVATION (376 vlera) | `year` (lineare, k = 3) | 0 | 0 |
| `basisOfRecord` = MATERIAL_SAMPLE (355 vlera) | `year` (lineare, k = 3) | 9 | 19 |
| `basisOfRecord` = MATERIAL_CITATION (216 vlera) | `year` (lineare, k = 3) | 4 | — (IQR = 0) |
| `basisOfRecord` = OBSERVATION (1 vlera) | `year` (lineare, k = 3) | 1 | — (pak vlera) |

## Ekstreme globalisht por normale brenda grupit, dhe anasjelltas

Vetëm grupet që u llogaritën. Për çdo rast: grupi, numri i vlerave dhe diapazoni i tyre.

| Kolona | Grupimi | Ekstreme globalisht, normale brenda grupit | Normale globalisht, ekstreme brenda grupit |
|---|---|---|---|
| `individualCount` | `taxon_group` | **74**: Zogj 74 (300–506) | **300**: Insekte 300 (10–292) |
| `individualCount` | `species` | **173**: *Sturnus vulgaris* 103 (300–10,200); *Anas platyrhynchos* 55 (300–1,014); *Coloeus monedula* 10 (300–1,000); *Corvus frugilegus* 2 (300–327); edhe 3 specie me 3 raste | **44**: *Columba palumbus* 7 (40–183); *Motacilla alba* 7 (10–20); *Buteo buteo* 3 (10–13); *Egretta garzetta* 3 (31–64); edhe 17 specie me 24 raste |
| `elevation` | `taxon_group` | **0**: asnjë | **40**: Insekte 29 (2,173–2,600); Bimë 11 (2,421–2,750) |
| `elevation` | `class` | **4**: Magnoliopsida 4 (2,800–3,050) | **46**: Insecta 29 (2,173–2,600); Liliopsida 15 (1,349–2,650); Eurotiomycetes 2 (1,567) |
| `coordinateUncertaintyInMeters` | `taxon_group` | **0**: asnjë | **481**: Bimë 258 (1,134–20,000); Zogj 193 (977–22,014); Kërpudha 23 (1,500–20,075); Tjera 5 (12,754–27,505); edhe 1 grup me 2 raste |
| `year` | `basisOfRecord` | **808**: OCCURRENCE 484 (1905–2004); PRESERVED_SPECIMEN 324 (1913–2005) | **10**: MATERIAL_SAMPLE 10 (2008–2013) |

Figura `reports/figures/04_kontekstual.png` tregon lartësinë sipas klasës dhe numrin e individëve te 8 speciet me më shumë vlera, me kufijtë e grupit dhe kufirin global.

### Lartësia: IQR kundrejt Mz brenda klasës

| Klasa | Vlera | Skewness | Kufijtë IQR (k = 3) | n IQR | Kufijtë Mz | n Mz |
|---|---|---|---|---|---|---|
| Insecta | 4,597 | 1.76 | [-746.0, 2,138.0] | 29 | [-38.4, 1,248.4] | 398 |
| Magnoliopsida | 637 | 1.21 | [-1,806.0, 3,710.0] | 0 | [-340.0, 1,670.5] | 122 |
| Lecanoromycetes | 589 | -0.52 | [453.0, 3,806.0] | 0 | [912.1, 3,433.9] | 0 |
| Liliopsida | 240 | 3.03 | [-130.0, 1,340.0] | 15 | [114.2, 1,037.8] | 20 |
| Eurotiomycetes | 46 | -1.13 | [1,674.2, 2,838.0] | 2 | [1,971.5, 2,438.5] | 9 |

## Vendimi dhe arsyetimi

| Kolona | Grupimi | Mbahet | Arsyetimi |
|---|---|---|---|
| `individualCount` | `taxon_group` | jo | Nuk mbahet. Te zogjtë 74 nga 179 vlerat që i shënon kufiri global dalin normale (300–506 individë). Te insektet kutia është e ngjeshur (Q1 = 1, Q3 = 2) dhe kufiri bie te 9.1 individë: shënohen 301 insekte (12.7%), kryesisht mushkonja dhe flebotome nga kurthet (*Aedes albopictus* 96, *Phlebotomus neglectus* 29, *Culex pipiens* 24). Te Bimë dhe Tjera Q1 = Q3 = 1. Grupi është shumë i gjerë: përzien speciet që shihen në tufa me ato që shihen një nga një. |
| `individualCount` | `species` | po, `ctx_individualCount` | Mbahet si `ctx_individualCount`. 112 specie me ≥ 30 vlera dhe Q1 ≠ Q3 mbulojnë 23,451 nga 28,869 vlera (81.2%). 173 nga 178 vlerat globale të këtyre specieve janë normale për specien, p.sh. 103 tufa *Sturnus vulgaris* me 300–10,200 individë. Mbeten ekstreme edhe brenda species 5 vlera (*Chroicocephalus ridibundus* 400, *Coloeus monedula* 4,000, *Corvus frugilegus* 518, 700 dhe 848). Brenda species shënohen gjithsej 49 vlera; 44 prej tyre janë normale globalisht, por të pazakonta për specien (p.sh. *Columba palumbus* 40–183, *Motacilla alba* 10–20). Të 167 insektet që i shënon `taxon_group` dhe që i përkasin këtyre specieve dalin normale brenda species. Vlerat e specieve pa llogaritje nuk marrin flamur kontekstual; flamuri global mbetet. |
| `elevation` | `taxon_group` | jo | Nuk mbahet, sepse `class` e ndan grupin më mirë. Bimët përziejnë Magnoliopsida (Q3 = 1,346 m) dhe Liliopsida (Q3 = 710 m). Te insektet grupi dhe klasa janë i njëjti (Insecta). Zogjtë nuk kanë asnjë vlerë lartësie. |
| `elevation` | `class` | po, `ctx_elevation` | Mbahet si `ctx_elevation`. 5 klasa me ≥ 30 vlera mbulojnë 6,109 nga 6,168 lartësi (99.0%). Brenda klasës shënohen 46 vlera, asnjëra globalisht: Insecta 29 mbi 2,138 m, Liliopsida 15 mbi 1,340 m, Eurotiomycetes 2 nën 1,674 m. Janë lartësi të pazakonta për klasën (insekte dhe njëfarëshe lart në male, Eurotiomycetes më poshtë se zakonisht), për shqyrtim, jo për fshirje. Anasjelltas, të 5 vlerat mbi Gjeravicën (2,750–3,050 m, herbariumi WU, 1890) dalin normale brenda Magnoliopsida, sepse kufiri i klasës është 3,710 m: normale brenda grupit nuk do të thotë e saktë. 4 prej tyre i shënon IQR globale dhe të gjitha i mbulon rregulla fizike (Deliza, 19 nëntor). Mz brenda klasës shënon 549 vlera (globalisht 948), sepse klasat mbeten të anuara; prandaj mbahet IQR. |
| `coordinateUncertaintyInMeters` | `taxon_group` | jo | Nuk mbahet. Pasiguria varet nga mënyra e regjistrimit dhe nga burimi, jo nga grupi taksonomik. Te insektet (9,802 vlera, 66.9% e kolonës) Q1 = Q3 = 7,071 m, sepse 82.7% e vlerave janë 7,071 m. Te grupet tjera kufiri i sipërm bie në 905–10,466 m dhe shënohen 481 pasiguri që globalisht janë normale. 54 vlerat globale shpërndahen në të gjitha grupet (Tjera 21, Insekte 11, Zogj 10, Bimë 6, Kërpudha 3, E panjohur 3), prandaj mbetet flamuri global dhe kontrolli i koordinatave i Delizës (20 nëntor). |
| `year` | `basisOfRecord` | jo | Nuk mbahet si flamur. Te `HUMAN_OBSERVATION` (93.4% e viteve) kutia mbetet 2018–2022, kufiri (2006) është i njëjtë me atë global dhe shënohen po ato 4,155 regjistrime: rritja e përpjekjes pas vitit 2018, jo gabime. E dobishme është ana tjetër: 808 regjistrime të vjetra janë normale brenda grupit të vet (OCCURRENCE 484 nga 485, PRESERVED_SPECIMEN 324 nga 390). Viti kontrollohet me metodën kohore më 28 nëntor. |

- **Grupi duhet të jetë sa më i ngushtë, por me mjaft vlera.** `taxon_group` është shumë i gjerë për numrin e individëve: te insektet e ngjesh kutinë dhe shënon 12.7% të vlerave. Specia e jep kontekstin e duhur, me kusht që të ketë së paku 30 vlera.
- **Normale brenda grupit nuk do të thotë e saktë.** Të 5 lartësitë mbi Gjeravicën dalin normale brenda Magnoliopsida. Flamuri kontekstual nuk e zëvendëson flamurin global as rregullën fizike; të gjithë bashkohen më 23 nëntor.
- **Flamuri kontekstual nuk është vendim.** `ctx_individualCount` (49 vlera) dhe `ctx_elevation` (46 vlera) shënojnë vlera të pazakonta për grupin. Shumica janë reale (tufa, regjistrime malore) dhe i shqyrton Deliza më 24 nëntor.
- **Pasiguria dhe viti nuk marrin flamur kontekstual.** Pasiguria nuk varet nga grupi taksonomik. Te viti, grupi më i madh e përsërit kufirin global; rezultati tregon vetëm që regjistrimet e vjetra janë normale për burimin e tyre.

## Dokumentimi i detyrës

- **Input:** `processed/biodiversity_features.csv` (46,456 rreshta): `individualCount`, `elevation`, `coordinateUncertaintyInMeters`, `year`, `taxon_group`, `species`, `class`, `basisOfRecord`. Shkalla dhe k vijnë nga detyra e 20 nëntorit.
- **Çka u bë:** IQR brenda çdo grupi për 6 kombinime kolonë–grupim, me prag 30 vlera dhe Q1 ≠ Q3. Krahasim me kufirin global në të dy drejtimet. Mz brenda klasës për lartësinë.
- **Rreshta para / pas:** 46,456 / 46,456. U shënuan 49 vlera te `ctx_individualCount` dhe 46 te `ctx_elevation` (95 rreshta). Asnjë vlerë nuk u fshi ose u ndryshua.
- **Pse u bë:** Që të ndahen vlerat ekstreme për shkak të grupit (tufat e zogjve, likenet në male) nga vlerat e pazakonta për grupin e vet.
- **Output:** tabela Grupi | Kolona | n global | n brenda grupit te `reports/perjashtuesit_kontekstual.md`, `reports/04_kontekstual_grupet.csv`, `reports/figures/04_kontekstual.png`, seksioni 5 i `notebooks/04_perjashtuesit.ipynb`.
- **Commit:** `Dafina: përjashtuesit kontekstualë sipas grupit`.
- **Decision + Rationale:** shih seksionin "Vendimi dhe arsyetimi".
