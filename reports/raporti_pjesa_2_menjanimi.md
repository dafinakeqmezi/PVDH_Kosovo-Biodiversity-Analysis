## 2. Mënjanimi i zbulimeve jo të sakta

Nga 46 456 regjistrime, u korrigjuan pesë vlera të lartësisë dhe u ruajtën të gjithë rreshtat. CSV-ja finale ka 138 kolona, dhjetë më shumë se hyrja nga Pjesa I. Flamujt dokumentojnë sigurinë e të dhënave dhe rastet për shqyrtim. Korrigjimi kërkon provë nga burimi ose shkelje të një rregulle të vlefshmërisë. [Notebook-u i mënjanimit](../notebooks/05_menjanimi.ipynb)

### 2.1 Rregullat e vlefshmërisë

Tabela 2.1 përmbledh kontrollin dhe vendimin për secilën kategori të zbulimeve jo të sakta.

*Tabela 2.1. Kategoritë e zbulimeve jo të sakta, kontrolli dhe vendimi.*

| Kategoria | Kontrolli dhe vendimi |
| --- | --- |
| Vlera fizikisht të pamundshme | Diapazoni i kontrollit për lartësinë ishte 265–2 658 m. Tri lartësi nën minimum mbetën për verifikim të lokalitetit. Pesë lartësi mbi maksimum u maskuan pas verifikimit të vendit të raportuar. Numërimet negative dhe pasiguritë jopozitive do të maskoheshin. Të dhënat nuk përmbanin raste të tilla. |
| Gabime gjeografike | U kontrolluan rrumbullakimi në rrjetën 0,01°, çiftet e koordinatave me së paku 100 përsëritje, pasiguria 7 071 m dhe rastet kur sipërfaqja e rrethit të pasigurisë tejkalon sipërfaqen e komunës. Gjithsej 28 874 rreshta morën `coord_reliable=0`. Ky flamur orienton analizën në nivel komune. |
| Identifikim taksonomik i dyshimtë | U shqyrtuan flamujt e GBIF për përputhjen e përafërt, në rang më të lartë ose pa përputhje, identifikimet automatike nga Pl@ntNet dhe speciet me një regjistrim të vetëm nga shkenca qytetare. U shënuan 2 829 rreshta me `id_uncertain=1`. |
| Gabime kohore | U kontrolluan rendi i intervaleve, përputhja e vitit me periudhën e raportuar dhe flamujt e GBIF për datat. Data e skedarit, 5 tetor 2026, u përdor si prag provizor sepse data e saktë e shkarkimit mbetet e pakonfirmuar. U shënuan 595 rreshta me `date_uncertain=1`. Regjistrimi i vitit 1826 i kaloi të njëjtat kontrolle. |
| Vlera reale të shënuara si përjashtues | Vlerat ekstreme të besueshme dhe rastet me verifikim të hapur u ruajtën. Një flamur statistikor cakton rastin për shqyrtim. |

Për kontrollin e lartësisë u përdorën 265 m në Vërmicë, sipas Planit Hapësinor të Kosovës, dhe 2 658 m në Rudokën e Madhe, sipas raportit për modelin e terrenit. Rrezja 200 km u përdor si prag orientues për pasigurinë në shkallë vendi. Pesë regjistrime e tejkaluan këtë prag. [Plani Hapësinor i Kosovës](https://mmphi.rks-gov.net/MMPHIFolder/DivisionDocs/2024_0adf8d8c-ad73-47ec-a9c9-4d2da8c58d08.pdf#page=35) · [Raporti i Bankës Botërore për modelin e terrenit](https://akee.rks-gov.net/wp-content/uploads/2021/02/REPORT-PDF-1.pdf#page=38)

### 2.2 Shqyrtimi manual dhe trajtimi univariat

Mostra e qëllimshme prej 20 rastesh përmbante shtatë numërime, shtatë lartësi dhe gjashtë vlera të pasigurisë së koordinatave. Vlerat e projektit u krahasuan me fushat e interpretuara të GBIF dhe vlerat origjinale të ofruesit. Nëntë vlera u vlerësuan si ekstreme të besueshme dhe gjashtë u mbajtën si pasiguri të raportuara hapësinore. Numërimi i 10 200 individëve të *Sturnus vulgaris* përputhej me listën eBird. Dy lista të tjera nga i njëjti lokalitet raportonin 10 004 dhe 10 002 individë. [Tabela e rasteve v1 dhe burimet e GBIF](05_shqyrtimi_v1.csv)

Pesë ekzemplarë të Herbarium WU kishin lartësi 2 750–3 050 m dhe përmendnin Ljubotenin, maja e të cilit dokumentohet në 2 499 m. `apply_error_rules(df)` i vendosi këto lartësi si të munguara, ruajti vlerat e mëparshme në log dhe rifreskoi `elevation_zone` me funksionin e Pjesës I. Nga 3 148 regjistrime me flamur univariat para mënjanimit, 3 143 ruajtën një vlerë të shënuar dhe morën `is_outlier=1`. [Plani Hapësinor i Parkut Kombëtar “Sharri”](https://gzk.rks-gov.net/ActDocumentDetail.aspx?ActID=9009) · [Log-u i mënjanimit](../processed/menjanimi_log.csv)

### 2.3 Konsensusi multivariat

Nga 28 705 regjistrimet në matricë, 414 u shënuan për shqyrtim kur u pajtuan të paktën tri nga katër metodat KNN, LOF, K-Means dhe Isolation Forest. Pragu kërkon sinjale nga metodat lokale dhe globale. Nga sinjalet e një metode të vetme pa flamur hapësinor, 889 u trajtuan si zbulime kontekstuale të rreme. Numri i individëve dhe viti ishin brenda kufijve IQR të grupit përkatës, me të paktën 30 vlera dhe IQR pozitiv. Të 20 rastet e renditura nga Dafina u mbajtën. Katër ishin verifikuar në v1, njëmbëdhjetë u vlerësuan si ekstreme të besueshme dhe pesë mbetën për verifikim të burimit. [Tabela e rasteve v2](05_shqyrtimi_v2.csv)

Në riekzekutimin mbi të dhënat finale, 4 033 nga 5 458 regjistrimet me flamur kishin së paku një etiketë të mënjanimit. Për 1 425 rastet e tjera u dokumentua vendimi për t’i mbajtur siç janë raportuar, me verifikim të hapur. Te 614 prej tyre, kontrolli kontekstual nuk mund të vlerësonte numërimin, sepse specia përkatëse nuk kishte kufij IQR të llogaritur. [Riekzekutimi mbi të dhënat finale](perjashtuesit_final.md) · [Lista e rasteve pa etiketë](04_final_pa_etikete.csv)

### 2.4 Ndikimi në agregate dhe gjurmueshmëria

U krahasuan numri i regjistrimeve, numri i specieve unike dhe mbulimi i lartësisë për 176 grupe sipas komunës, grupit taksonomik, periudhës dhe burimit. Numri i regjistrimeve dhe i specieve mbetën të njëjtë në çdo grup. Pesë lartësitë e maskuara i përkisnin të gjitha Kaçanikut, bimëve, periudhës 1826–1899 dhe Herbarium WU. Lartësitë e njohura ranë nga 40 në 35 në Kaçanik, nga 11 në 6 në periudhën 1826–1899 dhe nga 27 në 22 te Herbarium WU. Analizat e lartësisë për këto grupe kanë mbulim më të ulët. [Tabela e agregateve para dhe pas](05_ndikimi_ne_agregate.csv)

Log-u ka 14 hyrje për 10 hapa, përfshirë pesë korrigjimet individuale. Çdo korrigjim përmban `gbifID`, kolonën, vlerën para, vlerën pas dhe arsyen. Validimi i checkpoint-it dha 10 PASS dhe 0 FAIL, ndërsa suita automatike kaloi të 19 testet. U verifikuan vlerat e pavlefshme, ID-të, përputhja me log-un, flamujt binarë dhe hash-et SHA-256 të skedarëve të mbrojtur. [Log-u i mënjanimit](../processed/menjanimi_log.csv) · [Raporti i validimit](validimi_pjesa2.md)

### 2.5 Memoria dhe koha e ekzekutimit

Me pandas 3.0.6, memoria e matur me `memory_usage(deep=True)` për `biodiversity_features.csv` ra nga 155,90 MB në 74,52 MB pas konvertimit të 27 kolonave me më pak se 50 vlera të ndryshme. Downcast-i numerik e uli në 61,01 MB, rreth 61% nën matjen fillestare. `gbifID` mbeti `int64`. Prova me `float32` bashkoi dhjetë çifte të dallueshme koordinatash, kështu që koordinatat mbetën `float64`. Harta e tipeve u verifikua duke rilexuar CSV-në me `pd.read_csv(dtype=...)`. [Harta e tipeve të optimizuara](../processed/dtypes_optimized.json)

Benchmark-u mbi CSV-në finale përdori shtatë madhësi nga 1 000 deri në 1 000 000 rreshta dhe medianën e pesë provave për secilin kombinim. Në vëllimet mbi 46 456 rreshta u përsërit e njëjta përbërje e dataset-it. Leximi i CSV-së dhe ndërtimi i mostrave u kryen para matjes së operacioneve. Në një milion rreshta, renditja mori 400,94 dhe 235,76 ms me tipet origjinale dhe të optimizuara. Filtrimi mori 106,76 dhe 57,49 ms në të njëjtin rend (Tabela 2.2). [Tabela e kohëve](05_koha_ekzekutimit.csv)

*Tabela 2.2. Koha mediane e tri operacioneve në 1 000 000 rreshta, sipas tipeve.*

| Operacioni në 1 000 000 rreshta | Tipet origjinale (ms) | Tipet e optimizuara (ms) |
| --- | ---: | ---: |
| Mesatarja e `individualCount` | 0,98 | 0,90 |
| Renditja sipas `year` | 400,94 | 235,76 |
| Filtrimi i grupit `Insekte` | 106,76 | 57,49 |

Në grafikun log-log, pjerrtësitë para dhe pas optimizimit ishin 0,99 dhe 0,98 për renditjen, 0,96 dhe 0,92 për filtrimin, dhe 0,77 dhe 0,72 për mesataren. Pjerrtësia afër 1 te renditja dhe filtrimi do të thotë që koha rritet pothuaj në përpjesëtim me numrin e rreshtave: dhjetë herë më shumë rreshta kërkojnë rreth dhjetë herë më shumë kohë. Te mesatarja pjerrtësia është nën 1. Kjo përputhet me një kosto fikse të thirrjes, që në vëllime të vogla zë pjesë të dukshme të kohës, sepse operacioni lexon vetëm një kolonë. Tipet e optimizuara e ulin kohën, por nuk e ndryshojnë mënyrën si rritet ajo me vëllimin. [Grafiku linear](figures/05_koha_lineare.png) · [Grafiku log-log](figures/05_koha_loglog.png)

### 2.6 Anomalitë kolektive

Grupimi sipas koordinatave dhe vlerës së raportuar të `eventDate` prodhoi 10 831 grupe. Percentili i 99-të i madhësisë ishte 46 regjistrime. Me pragun orientues prej 50 regjistrimesh u përzgjodhën 85 grupe me 6 136 rreshta. Tetë nga këto grupe nuk kanë datë. Ato përfaqësojnë përqendrime hapësinore me 771 rreshta, ndërsa 77 grupet me datë të raportuar përmbajnë 5 365 rreshta. [Tabela dhe vendimet për grupet](05_anomalite_kolektive.csv) · [Histogrami i madhësisë së grupeve](figures/05_anomalite_kolektive.png)

Shqyrtimi i 27 regjistrimeve përfaqësuese nga dhjetë grupet më të mëdha dalloi tri grupe me vëzhgime të raportuara në një qelizë, pesë grupe me datë historike për verifikim dhe dy grupe hapësinore pa datë. Grupi më i madh, në Leposaviq më 5 korrik 2024, ka 255 regjistrime dhe 145 specie. Burimi përshkruan vëzhgime rastësore, me koordinata në qendrën e një qelize UTM prej 10 km. Protokolli i mostrës nuk konfirmon përdorimin e kurthit të dritës. Në Pejë, data 30 nëntor 1979 figuron në burim dhe përsëritet në 695 rreshta të HabiProt-it, në 28 qendra. Kjo e bën datën kandidate për verifikim me ofruesin. Në grupin pa datë në 43°, 21°, burimet japin lokalitete të ndryshme dhe një shënim për mospërputhjen e koordinatave me shtetin e burimit. [Regjistrimi nga Leposaviqi](https://www.gbif.org/occurrence/5284680278) · [Regjistrimi nga Peja](https://www.gbif.org/occurrence/5284494253) · [Shënimi për mospërputhjen gjeografike](https://www.gbif.org/occurrence/1300571216) · [Lokaliteti pranë Paraqinit](https://www.gbif.org/occurrence/1698356833)

Grupet e mëdha lidhen me koordinatat e përsëritura të kontrollit gjeografik (2.1). 85 grupet bien në 34 pika, dhe 72 prej tyre, me 5 293 rreshta, janë në pika me së paku 100 regjistrime. Pika dhe data bashkë tregojnë se një pjesë e përsëritjes vjen nga data. 16 grupe me 1 325 rreshta kanë datën 30 nëntor, në vitet 1979, 1987 dhe 1994, të gjitha nga HabiProt, ku 3 598 nga 8 122 regjistrimet bien në këtë datë. Seksioni i detektimit (1.3) e shpjegon këtë si artefakt të datës: burimi vendos 30 nëntorin kur dihet vetëm viti. Prandaj këto grupe trajtohen si anomali kolektive e datës dhe jo e vëzhgimit, dhe verifikimi me ofruesin mbetet i hapur.

Kontrolli sipas pikës, datës dhe species gjeti 4 585 regjistrime në 1 881 grupe të përsëritura. Prej tyre, 593 janë pa datë të raportuar. Në 62 grupe shfaqen disa burime, kurse 1 422 nëngrupe brenda të njëjtit burim kanë të paktën dy numra të ndryshëm katalogu. Një çift ka të njëjtin katalog, `NHMW:111653`, dhe dy sekuenca të veçanta, `MG991756` dhe `MG991757`. Kjo mbështet dy regjistrime molekulare për një ekzemplar referues muzeal. Asnjë ID nga grupet e përsëritura nuk përputhet me listën e largimeve të Pjesës I. Përputhja e tri fushave shërben për shqyrtim dhe çdo gjetje raportohet veçmas nga checkpoint-i. [Regjistrimi i parë me katalog të përbashkët](https://www.gbif.org/occurrence/2250037901) · [Regjistrimi i sekuencës së dytë në GBIF](https://www.gbif.org/occurrence/2250036688) · [Përkufizimi i duplikateve në Pjesën I](unikaliteti.md)
