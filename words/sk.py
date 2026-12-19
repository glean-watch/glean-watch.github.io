"""Vlastné slová stránok so zoznamom, po slovensky: build.py's guide() puts
each under its page's grid; the keys and the syntax are as in en.py."""

PAGES = {
    "christmas": """
## Ako dostať vianočný stromček do hodiniek Garmin

Nainštalujte [[gran]] z aplikácie Connect IQ Store v telefóne a potom ho vyberte na hodinkách: smrek, ktorého 24 svetielok rozsvecujete krokmi, s hviezdou pri cieli. [[garmin-christmas-tree-watch-face|Ako dostať vianočný stromček do hodiniek Garmin]] to prechádza krok za krokom a po Vianociach prevezmú štafetu [[garmin-new-year-countdown-watch-face|ciferníky s odpočítavaním do Nového roka]].

## Odpočítavanie do Vianoc

Väčšina týchto ciferníkov odpočítava dni do Vianoc. [[gran]] ich ukazuje pod stromčekom, vedľa darčekov; [[tomte]], [[snemand]], [[julnatt]] a [[glob]] majú na odpočítavanie vlastný údaj: malý balíček a počet zostávajúcich dní. Gran, Tomte a Snemand môžu odpočítavať aj do Štedrého dňa alebo do Silvestra a na Tomte, Snemand, Julnatt a Glob môže po sviatkoch miesto odpočítavania zaujať iný údaj.

## Obrázok a čas, ktorý sa dá prečítať

[[tomte]] je smejúci sa Santa Claus vedľa veľkého, jasného času, [[snemand]] rodina snehuliakov v červených šáloch. [[julnatt]] kladie veľké číslice nad obrovský rozsvietený vianočný stromček na zasneženom námestí a [[glob]] uzatvára do snežítka zasnežený domček a Santove sane. Každá číslica má tmavý obrys, takže čas zostáva ostrý na svetlách aj na snehu.

## Ciferníky, ktoré sa plnia pohybom

[[gran]] rozsvecuje jedno po druhom 24 svetielok na stromčeku, ako pribúdajú vaše kroky, a hviezdu, keď dosiahnete cieľ. [[kofta]] oblečie hodinky do severského vianočného svetra, ktorého pás so sobmi sa sám pletie, očko po očku, keď chodíte.

## Najprv vyskúšajte

[[glob]] má bezplatnú skúšobnú verziu: nainštalujte ju z obchodu Connect IQ Store a celý ciferník beží dva dni, kým sa rozhodnete. Ako nainštalovať ciferník, ukazuje [[help#install|stránka pomocníka]] (v angličtine).
""",

    "big-numbers": """
## Na prečítanie jedným pohľadom

Tieto ciferníky dávajú čas na prvé miesto, v číslicach takých veľkých, aké dovolí okrúhly displej: pri behu, na ostrom slnku, z druhého konca izby alebo ráno, kým si nasadíte okuliare. Líšia sa tým, čo ukazujú okrem neho.

## Najväčšie číslice

[[siffra]], [[stor]] a [[klar]] kladú hodiny nad minúty, takže každá číslica môže byť dvakrát vyššia, než dovolí jeden riadok. [[gitter]] skladá ten istý stĺpec do švajčiarskej mriežky. [[rad]] a [[tavla]] držia čas v jednom riadku veľkými číslicami, pod ním údaje veľkým písmom.

## Veľké číslice a vaše dáta

[[knut]], [[kol]] a [[datum]] spájajú veľký čas s množstvom údajov: tep, kroky, Body Battery, počasie a ďalšie. [[ringar]] pridáva tri pokojné prstence cieľov.

## Analógový ciferník a hodiny dňa

[[visare]] je analógový ciferník s dvanástimi veľkými číslicami a dvoma ručičkami, ktoré sa nedajú zameniť. [[dag]] vypíše celý názov dňa v týždni a či je ráno, popoludnie, večer alebo noc.

## Na každom displeji

Na displeji MIP (memory-in-pixel), ktorý sa najlepšie číta za denného svetla, býva najzreteľnejšia tmavá číslica na svetlom pozadí: tak ju tam kreslí [[klar]] a [[stor]] má motív Paper. Na AMOLED sú číslice biele alebo farebné na čiernom.
""",

    "data": """
## Všetko, čo kontrolujete, na jednom ciferníku

Dátový ciferník obklopí čas číslami, na ktoré sa pozeráte celý deň: tepom, krokmi, Body Battery, stresom, počasím s najvyššou a najnižšou teplotou dňa, východom a západom slnka, kalóriami, poschodiami, nadmorskou výškou a na novších hodinkách aj VO2 max a skóre spánku. Na väčšine týchto ciferníkov si každé pole vyberiete z až dvadsiatich zdrojov, alebo ho necháte prázdne.

## Koľko údajov

[[datum]] ukazuje dvanásť, [[lage]] štrnásť a každé číslo na Lage Pro vám zároveň povie, či je dobré: či ste pred svojím tempom, alebo za ním. [[karta]] kladie osem na tmavú topografickú mapu, [[logg]] sedem riadkov, každý s pruhom alebo dvojhodinovým grafom, a [[knut]] šesť s dvoma ukazovateľmi cieľa a číslom týždňa.

## Čitateľné na dĺžku ruky

[[ruta]] dáva každému údaju výraznú farebnú dlaždicu s číslom takým veľkým, ako dlaždica dovolí, a [[tavla]] a [[rad]] píšu svoje údaje veľkým písmom. [[dygn]] kreslí váš deň ako 24-hodinový prstenec rozsvietený od východu po západ slnka; [[prognos]] premení teplotu na najbližších dvanásť hodín na hrebeň kopca.

## Dotknite sa údaja

Na väčšine týchto ciferníkov, na hodinkách s dotykovým displejom, podržte údaj, aby sa otvoril celý na hodinkách, alebo dátum, aby sa otvoril kalendár.
""",

    "instinct": """
## Ciferníky pre čiernobiely Instinct

Garmin Instinct 3 Solar a Instinct E majú vlastný displej: čiernobiely, s malým okrúhlym okienkom vpravo hore. Kreslí sa preň len málo ciferníkov. Tieto áno a každý beží aj na okrúhlych farebných hodinkách.

## Čo robí každý z nich

[[kol]] je taktický dátový panel na tkanom karbóne: veľmi veľký čas, dva oblúkové ukazovatele, päť údajov a pruh cieľa. [[gitter]] kladie ťažké hodiny nad minúty do šesťstĺpcovej švajčiarskej mriežky, s tromi údajmi v jej poliach. [[flyg]] je letecký výškomer so širokými ručičkami, s výškou a tlakom v okienkach.

## Okrúhle okienko

Ani jeden nie je farebný ciferník zmenšený nasilu: každý je nakreslený nanovo pre čiernobiely displej a každý dáva okrúhlemu okienku úlohu. Kol v ňom ukazuje tep na prstenci, Gitter sekundy a na Flyg sa z neho stáva bubon výšky výškomera. Vyberte si tmavé na svetlom alebo svetlé na čiernom.

## Najprv vyskúšajte

Každý má bezplatnú skúšobnú verziu v obchode Connect IQ Store: celý ciferník na dva dni, na vašich vlastných hodinkách, ešte pred kúpou.

## Ako stiahnuť ciferník do Instinct 3

V telefóne otvorte aplikáciu Connect IQ Store s Instinctom vybratým hore, vyhľadajte Kol, Gitter alebo Flyg a zvoľte Inštalovať: každý má popri platenej verzii bezplatnú skúšobnú verziu. Na hodinkách podržte tlačidlo Menu, zvoľte Ciferník a vyberte ho. [[garmin-instinct-watch-faces|Ciferníky pre Garmin Instinct]] hovorí, na ktorých Instinctoch funguje každý z nich.
""",

    "halloween": """
## Tekvice, cintorín a mesiac

[[lykt]] premení celý ciferník na vyrezanú tekvicu: čas je jej úškrn, v každom oku je údaj a nos sa plní vašou Body Battery. [[pumpa]] je tekvicové pole za súmraku, na ktorom sa sedem lampášov rozsvieti jeden po druhom, ako pribúdajú vaše kroky. [[dimma]] je cintorín v mesačnom svetle, z ktorého sa hmla dvíha, ako sa vaša Body Battery plní.

## Vyberte si noc

Lykt má päť tekvíc: klasickú oranžovú, bielu tekvicu-ducha so studenou modrou žiarou, žeravo červenú, jedovato zelenú a čiernu polnočnú tekvicu. Pole na Pumpa môže zostať za súmraku alebo prejsť do inovaťe, zlata žatvy, noci či krvavého mesiaca, alebo nechať oblohu sledovať slnko. Noc na Dimma môže byť jasná, s krvavým mesiacom, v hodine duchov, v hmle alebo v modrej hodine.

## Všetky sú zadarmo

Všetky tri sú zadarmo v obchode Connect IQ Store. Mesiac na Pumpa a Dimma ukazuje skutočnú fázu, takže dobre vyzerajú aj dlho po októbri.
""",

    "digital": """
## Čas v číslach a okolo neho váš deň

Digitálne ciferníky píšu čas číslicami a zvyšok stavajú z vašich dát. Niektoré sú o čítaní jedným pohľadom, iné o tom, vidieť všetko naraz.

## Veľké a jasné

[[rad]] a [[tavla]] dávajú čas do jedného riadku veľkými číslicami, pod ním údaje veľkým písmom. [[kol]] je taktický panel s veľmi veľkým časom a beží aj na čiernobielom Instincte.

## Veľa údajov

[[datum]] ukazuje dvanásť údajov, [[lage]] štrnásť a pri každom povie, či je dobrý, [[karta]] osem na topografickej mape a [[knut]] šesť s ukazovateľmi cieľa. [[ruta]] dáva každému výraznú farebnú dlaždicu, [[blackline]] pridáva pásku kurzu kompasu a [[kurva]] kreslí grafy posledných hodín tepu, Body Battery, stresu a tlaku.

## Deň a počasie

[[dygn]] kreslí deň ako 24-hodinový prstenec rozsvietený od východu po západ slnka a [[prognos]] premení predpoveď na najbližších dvanásť hodín na krajinu.

## Preteky

[[varv]] je obrazovka pretekárskej časomiery, ktorej sektory sa sfarbia do fialova, keď splníte ciele, a [[ratt]] stred pretekárskeho volantu s pätnástimi kontrolkami radenia, ktoré sa rozsvecujú s vašimi krokmi.
""",

    "fun": """
## Ciferníky, ktoré niečo robia, keď sa hýbete

Zábavné ciferníky premenia váš deň na obrázok, ktorý sa mení. Choďte a niečo sa stane: [[raket]] letí raketou zo Zeme na Mesiac a pristane, keď splníte cieľ krokov, a na [[bana]] auto raz za hodinu obehne okruh. Na [[klotter]] sa pokreslená stránka zo zošita vyfarbuje, ako sa plnia vaše ciele.

## Vianoce

Tu býva väčšina vianočných ciferníkov: Santa Claus na [[tomte]], rodina snehuliakov na [[snemand]], snežítko na [[glob]], rozsvietený stromček nad námestím na [[julnatt]], stromček, ktorého svetielka sa plnia krokmi, na [[gran]] a pletený vianočný sveter na [[kofta]]. Všetky nájdete na [[christmas|vianočnej stránke]].

## Halloween

[[lykt]] je vyrezaná tekvica, v ktorej má každý otvor svoju úlohu, a [[pumpa]] tekvicové pole, ktoré sa rozžiari, keď chodíte. Oba sú zadarmo.
""",

    "nature": """
## Krajina, ktorá sleduje váš deň

Na prírodných ciferníkoch je obrázok vašimi dátami a čítate ho tak, ako čítate skutočnú krajinu. Na [[fjell]] sú štíty pri raňajkách holá skala a snežná čiara schádza dolu horou, ako sa plní cieľ krokov. Na [[blom]] sa osemnásť kvetov čerešne zatvára od koncov konárov, ako deň míňa vašu Body Battery, a každý pustí okvetný lístok do trávy. [[eng]] je levanduľové pole a [[lov]] jesenná javorová vetva, obe sledujú vašu Body Battery, a [[krans]] je veniec dvanástich kvetov, ktoré sa otvárajú jeden po druhom, keď chodíte.

## Obloha, ktorá sleduje slnko

Fjell, Blom, Eng a Löv maľujú oblohu farbou hodiny: úsvit po východe slnka, modrú cez deň, súmrak pred západom a hviezdnu noc po ňom. Alebo si nechajte jednu oblohu celý deň.

## Svetlo

[[gren]], [[ormbunke]] a [[dyning]] sú fraktály zo svetla: strom zo žeravých uhlíkov, zelená papraď a tyrkysová vlna, každý vedľa čistého stĺpca s časom, dátumom a štyrmi údajmi podľa vás. [[norrsken]] kladie veľké, ľahko čitateľné číslice nad polárnu žiaru nad zasneženými horami, s tmavým obrysom, aby zostali ostré aj na najjasnejšej opone svetla.
""",

    "analog": """
## Ručičky a to, čo je medzi nimi

Analógové ciferníky si nechávajú ručičky a pridávajú to, čo vedia chytré hodinky. [[atelier]] sú klasické elegantné hodinky s gilošovaným slnečným ciferníkom, tromi počítadlami a okienkom dňa a dátumu, a [[matare]] prístrojová doska s tromi ukazovateľmi so stupnicami a ručičkami, štyrmi údajmi v rohoch a obrysovanými ručičkami, čitateľnými ponad všetko.

## Ľahko čitateľné

[[visare]] je stvorený na čítanie bez okuliarov: dvanásť veľkých číslic v štýle dopravných značiek a dve ručičky, ktoré si nikdy nezameníte, hodinová krátka, široká a biela, minútová dlhá a farebná.

## Každý so svojím príbehom

[[parla]] je perleť a ružové zlato, s brúsenými kameňmi pri hodinách a perlou, ktorá putuje k vášmu cieľu krokov. [[natt]] je gotický, s kostenými ručičkami, fraktúrou a mesiacom v skutočnej fáze v okienku na šiestke. [[frost]] má ľadový ciferník s inovaťou na okraji a snehovú vločku, ktorá rastie s vašimi krokmi. [[dack]] je nakreslený ako pretekárske koleso, ktorého pás na pneumatike sa plní krokmi, a [[flyg]] je letecký výškomer s výškou a tlakom v okienkach, ktorý beží aj na čiernobielom Instincte.
""",

    "simple": """
## Čas a máloco ďalšie

Jednoduché ciferníky ukazujú čas veľký a všetko ostatné odpratú z cesty. [[klar]] kladie ťažké hodiny nad minúty, takže číslice môžu byť dvakrát vyššie, než dovolí jeden riadok, s jedným údajom na každej strane a ničím viac. Na displejoch MIP je čierny na bielom, čo sa za denného svetla číta najlepšie; nastavenie to obráti.

[[stor]] robí každú číslicu vysokú takmer tretinu displeja, bielu na čiernom alebo tmavú v bielom motíve Paper, aby ste ju prečítali z druhého konca izby, kým si nasadíte okuliare. Tenký pruh medzi riadkami sa plní krokmi, takže pokrok vidno bez čítania.

## Pokojné detaily

[[ringar]] obklopí veľký, pokojný čas tromi prstencami cieľov, každý označený vlastnou farbou, aby bolo jasné, ktorý je ktorý. [[gitter]] kladie ťažké hodiny nad minúty do švajčiarskej šesťstĺpcovej mriežky s tromi údajmi v poliach a beží aj na čiernobielom Instincte.
""",

    "geek": """
## Pre tých, čo čítajú kód

[[kod]] ukazuje čas ako diff: minúta, ktorá práve uplynula, odstránená v červenom riadku, aktuálna pridaná v zelenom a vaše údaje ako odrážky, ktoré zozelenú, keď splníte cieľ. [[tanke]] je terminál, ktorý stále premýšľa: vedľa spinnera sa každú minútu objaví nové sloveso a vaše ciele pod ním visia ako zoznam úloh, ktorý sa sám odškrtáva.

## Dáta po terminálovsky

[[logg]] píše pod čas sedem riadkov dát neproporcionálnym písmom, každý s pruhom desiatich políčok k cieľu alebo s grafom posledných dvoch hodín, nad výzvou s nehybným kurzorom. Jeho kurzor nebliká, rovnako ako v Tanke: blikanie by budilo hodinky každú sekundu.

## HUD z hry

[[stad]] je HUD z hry s otvoreným svetom nad mapou vymysleného mesta: päť hviezd za stres, kroky ako peniaze, pruhy zdravia a brnenia pre Body Battery a batériu a šípka hráča, ktorá ukazuje na minútu.
""",

    "stylish": """
## Ciferníky na nosenie

Na štýlových ciferníkoch záleží na tom, ako vyzerajú, rovnako ako na tom, čo ukazujú. [[glimt]] vás pozdraví, od dobrého rána po dobrú noc podľa hodiny, v prechode od modrej cez fialovú po ružovú, vaše kroky plnia oblúk v tých istých farbách na okraji a štyri údaje sú v zaoblených štítkoch.

[[horisont]] nechá nad ciferníkom vyjsť tmavú planétu. Jej horizont je tenká línia svetla, ktorá sa rozsvecuje zľava, ako pribúdajú kroky, so zábleskom na čele ako východ slnka z obežnej dráhy, pod časom v širokom, ťažkom písme.

[[stjarna]] kreslí vaše súhvezdie zverokruhu zo skutočných hviezd, každú na jej skutočnom mieste a s jej skutočnou jasnosťou. Hviezdy sú vaša Body Battery a hasnú jedna po druhej, ako ju deň míňa, a vedľa dátumu ukazuje mesiac svoju skutočnú fázu.

## Zadarmo

[[vila]] je obrazovka, ktorú čítačka e-kníh ukazuje v pokoji: veľký čas pätkovým písmom nad rytými presýpacími hodinami, ktorých piesok sa sype, keď chodíte. Je zadarmo v obchode Connect IQ Store.
""",

    "fantasy": """
## Príbehy na zápästí

Fantasy ciferníky rozprávajú cez váš deň malý príbeh. Na [[vik]], severskom zálive za súmraku pod konármi stromu sveta, vypláva ráno od západného brehu vikinská loď s pruhovanou plachtou a vesluje cez vodu, ako prichádzajú vaše kroky, až kým pri vašom cieli nepristane.

[[skold]] je okrúhly vikinský štít z dubových dosiek so železnou obručou. Na jeho okraji je vyrytých 24 rún staršieho futharku a jedna po druhej sa rozžeravia ako uhlíky, ako kroky plnia cieľ, až kým nehorí celý okraj. Vyberte si holý dub alebo náter: krvavý, havraní, mrazivý či machový.

[[dimma]] je cintorín na kopci v noci, kde vrstva hmly zakryje každý náhrobok, keď ste vyčerpaní, a dvíha sa, ako sa vaša Body Battery obnovuje. Jej mesiac ukazuje skutočnú fázu. Dimma je zadarmo.
""",

    "retro": """
## Stará technika, nové hodinky

[[artefact]] je historický prístroj v sústruženej skrinke: štyri digitróny Nixie s nerozsvietenými katódami viditeľnými za každou číslicou, neónová dvojbodka pulzujúca každú sekundu, VU meter, ktorého ručička sleduje cieľ krokov, a neónové kontrolky telefónu, správ, budíka a režimu Nerušiť. Päť farieb digitrónov a tri povrchové úpravy skrinky.

[[kust]] píše čas žiariacimi neónovými trubicami nad pobrežím pri západe slnka, s palmami po oboch stranách, a jeho slnko sa ponára do mora, ako kroky plnia cieľ.

[[hoppa]] je úroveň z pixel-art hry: ryšavá mačka v červenom šále beží k vlajke, keď chodíte, a zbiera mince, a päť sŕdc nad ňou je vaša Body Battery. Splňte cieľ a vlajka vyletí hore. Číslice sa skladajú blok po bloku pre každý displej, takže zostávajú dokonale ostré.
""",

    "utility": """
## Ciferníky, ktoré dobre robia jednu vec

[[siffra]] ukazuje čas taký veľký, aký sa zmestí na okrúhly displej, hodiny nad minútami, s ukazovateľom pozdĺž každej strany a dvoma údajmi, a po západe slnka prejde do nočnej červenej, ktorá v tme šetrí oči. Má bezplatnú skúšobnú verziu.

[[dag]] sú hodiny dňa. Vypíšu celý názov dňa v týždni veľkými písmenami a pod ním, či je ráno, popoludnie, večer alebo noc, s časom a dátumom s rokom. Sú pre každého, komu sa pletú dni, a časti dňa píšu v desiatich jazykoch.

[[vecka]] ukazuje váš týždeň ako sedem stĺpcov, jeden za deň, od prvého dňa týždňa nastaveného v hodinkách. Dni so splneným cieľom svietia a dni, ktoré ešte prídu, ukazujú v obryse tie isté dni z minulého týždňa, takže vždy je čo prekonať. Pod nimi súčet týždňa, denný priemer a počet dní so splneným cieľom.
""",

    "paid": """
## Kúpite raz

Platený ciferník Glean je jednorazový nákup v obchode Connect IQ Store, cez Garmin: bez predplatného a každá neskoršia aktualizácia ciferníka je v cene. Obchod ukáže cenu pred kúpou a ciferník sa inštaluje ako každý iný, z aplikácie Connect IQ v telefóne alebo z obchodu v hodinkách.

## Čo má platený ciferník

Väčšina platených ciferníkov vám dovolí vybrať každý údaj z až dvadsiatich zdrojov, od tepu a Body Battery po počasie, VO2 max a skóre spánku. Majú niekoľko motívov, riadia sa 12- alebo 24-hodinovým formátom hodiniek alebo vám ho dovolia nastaviť a píšu dátum v jazyku hodiniek. Na hodinkách s dotykovým displejom podržte údaj, aby sa otvoril celý.

## Vyskúšajte pred kúpou

Niektoré platené ciferníky majú aj bezplatnú skúšobnú verziu: celý ciferník na dva dni, na vašich vlastných hodinkách. Nájdete ich na [[trial|stránke Skúška zadarmo]].
""",

    "trial": """
## Ako funguje bezplatná skúšobná verzia

Každý z týchto ciferníkov má v obchode Connect IQ Store druhú položku, svoju bezplatnú skúšobnú verziu. Nainštalujte ju a celý ciferník beží na vašich hodinkách dva dni, so všetkými nastaveniami, aby ste videli, ako sa číta na vašom displeji a vo vašom svetle, ešte kým zaplatíte.

## Po skúšobnej dobe

Po dvoch dňoch ciferník ukáže zamknutú obrazovku bez času, len s QR kódom stránky na odomknutie a svojím Watch ID. Ak si ho chcete nechať, kúpte ciferník v obchode Connect IQ Store, alebo si kúpte [[unlock|odomykací kód]] na tejto stránke a zadajte ho v nastaveniach skúšobnej verzie v aplikácii Garmin Connect: odvtedy beží natrvalo, bez preinštalovania.

## Ak obchod neprijme vašu platbu

Garmin nepredáva platené aplikácie v každej krajine. Odomykací kód sa namiesto toho platí cez túto stránku, takže skúšobná verzia sa stane plným ciferníkom, nech ste kdekoľvek. Kód je pre jedny hodinky a vytvára sa z Watch ID, ktoré ciferník ukazuje.
""",
}
