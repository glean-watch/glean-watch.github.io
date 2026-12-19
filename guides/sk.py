"""The guides in Slovak: guides/en.py's, translated; the syntax is there."""

GUIDES = [
    {
        "slug": "install-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Ako nainštalovať ciferník do hodiniek Garmin · Glean",
        "h1": "Ako nainštalovať ciferník do hodiniek Garmin",
        "description": "Nainštalujte ciferník Connect IQ z telefónu za minútu, prepínajte ciferníky na hodinkách, "
                       "meňte ich nastavenia a odstráňte tie, ktoré už nenosíte.",
        "text": """
Každé hodinky Garmin s Connect IQ môžu nosiť ciferník, ktorý nevyrobil Garmin: fēnix, epix, Forerunner, Venu, vívoactive, Instinct, Enduro, MARQ a ďalšie. Inštaluje sa z telefónu cez aplikáciu Connect IQ Store od Garminu a hodinky si ho potom ponechajú.

## Nainštalujte ciferník z telefónu

1. Nainštalujte aplikáciu Connect IQ Store z App Store alebo Google Play a prihláste sa svojím účtom Garmin: tým istým, ktorý používa Garmin Connect.
2. Skontrolujte, či sú hore v aplikácii vybraté vaše hodinky. Ak máte viac zariadení Garmin, obchod ukazuje iba ciferníky, ktoré fungujú na vybratom.
3. Nájdite ciferník podľa názvu vo vyhľadávaní obchodu alebo z jeho stránky tu: stránka každého ciferníka má tlačidlo, ktoré ho otvorí v obchode.
4. Zvoľte Inštalovať. Platený ciferník najprv požiada o platbu, jednorazovú, cez Garmin.
5. Počas synchronizácie majte hodinky pri telefóne. Ciferník sa na hodinkách objaví, keď sa sťahovanie skončí.

## Prepínajte ciferníky na hodinkách

Na ciferníku podržte tlačidlo Menu a zvoľte ponuku ciferníka hodiniek; na dotykových Venu alebo vívoactive môžete aj podržať prst na samotnom ciferníku. Prejdite nainštalované ciferníky a jeden vyberte. Ciferníky Garminu zostávajú v zozname, takže sa vždy môžete vrátiť.

## Zmeňte, čo ciferník ukazuje

Nastavenia ciferníka sa menia v telefóne, nie na hodinkách. V aplikácii Connect IQ Store otvorte nainštalované ciferníky svojich hodiniek, zvoľte ciferník a potom Nastavenia. Uložte a hodinky zmenu prevezmú pri ďalšej synchronizácii. [[customize-garmin-watch-face|Ako zmeniť, čo ukazuje ciferník]] prechádza tým, čo si môžete vybrať.

## Odstráňte ciferník

V tom istom zozname nainštalovaných ciferníkov v aplikácii zvoľte ciferník a vymažte ho. Hodinky majú miesto iba na obmedzený počet ciferníkov a aplikácií, takže sa oplatí odstrániť tie, ktoré už nenosíte. Kúpený ciferník môžete kedykoľvek nainštalovať znova bez toho, aby ste platili dvakrát.

## Vyskúšajte, než zaplatíte

[[siffra]], [[kol]], [[gitter]], [[flyg]] a [[glob]] majú v obchode každý bezplatnú skúšobnú verziu: nainštalujte ju ako každý iný ciferník a celý ciferník beží dva dni, kým sa rozhodnete. Ak si ho chcete ponechať, kúpte ciferník v obchode alebo tu [[unlock|odomykací kód]].

[[cards:siffra,kol,glob]]

## Keď niečo ukazuje --

Ciferník ukazuje -- tam, kde ešte nemá čo pravdivé ukázať: počasie, kým hodinky nedostanú predpoveď cez Garmin Connect v telefóne, východ a západ slnka, kým hodinky nevedia, kde ste. [[help|Stránka pomoci]] (v angličtine) vysvetľuje každý prípad.

## Keď sa ciferník nechce nainštalovať

Ciferník, ktorý zostáva vo fronte alebo sa nikdy neobjaví v zozname na hodinkách, sa k nim ešte nedostal: [[garmin-watch-face-not-showing|ciferník, ktorý sa nenainštaluje alebo nezobrazí]] prechádza riešeniami.
""",
    },
    {
        "slug": "customize-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Ako zmeniť, čo ukazuje ciferník Garmin · Glean",
        "h1": "Ako zmeniť, čo ukazuje ciferník hodiniek Garmin",
        "description": "Vyberte údaje, farby a formát času ciferníka Connect IQ: tep, Body Battery, počasie, východ "
                       "slnka, 12 alebo 24 hodín a nastavenia, ktoré sa oplatí poznať.",
        "text": """
Väčšina ciferníkov Connect IQ nechá voľbu na vás: ktoré údaje kde sú, aké farby, či vidno sekundy. Garmin tieto voľby uchováva v telefóne, aby samotný ciferník zostal jednoduchý.

## Kde sú nastavenia

1. Otvorte v telefóne aplikáciu Connect IQ Store, s vašimi hodinkami vybratými hore.
2. Otvorte nainštalované ciferníky hodiniek a zvoľte ciferník.
3. Zvoľte Nastavenia, zmeňte, čo chcete, a uložte.
4. Majte hodinky pri telefóne: zmenu prevezmú pri ďalšej synchronizácii.

## Čo si môžete vybrať

Na ciferníku Glean môže každé miesto pre údaj ukazovať jeden z až dvadsiatich zdrojov alebo zostať prázdne:

- Tep, kroky, kalórie, vzdialenosť, poschodia a minúty intenzity
- Body Battery, stres, dýchanie a Pulse Ox
- Počasie s najvyššou a najnižšou teplotou dňa, východ a západ slnka
- Barometrický tlak a nadmorská výška
- Čas zotavenia a na novších hodinkách VO2 max a skóre spánku
- Upozornenia a batéria hodiniek

Ukazovatele, prstence a oblúky berú zdroj s cieľom alebo plnou stupnicou: kroky, Body Battery, stres, poschodia, minúty intenzity alebo batériu.

## Farby, čas a sekundy

Väčšina ciferníkov má témy alebo farebné varianty na výber. Platené ciferníky, ktoré píšu čas číslicami, sa riadia 12- alebo 24-hodinovým nastavením hodiniek alebo tým, ktoré si vyberiete; platené ciferníky ukazujú teplotu v °C alebo °F podľa hodiniek alebo podľa vašej voľby; a každý platený ciferník má nastavenie Sekundy, predvolene zapnuté.

## Podržte údaj a otvorte ho

Na hodinkách s dotykovou obrazovkou a aktuálnym firmvérom podržte prst na údaji plateného ciferníka Glean: hodinky otvoria vlastný prehľad toho údaja, ten, ku ktorému by ste sa dostali posúvaním, so všetkými podrobnosťami. Podržte dátum a otvorí sa kalendár.

## Ciferníky s najväčším výberom

[[datum]] má šesť údajov a dva ukazovatele na lunete; [[lage]] šesť, z ktorých každý povie, či ste v pláne, nad grafom posledných hodín; [[knut]] šesť s dvoma ukazovateľmi cieľa; a [[ruta]] päť, na výrazných farebných dlaždiciach. Všetky [[data|naše dátové ciferníky]] fungujú rovnako.

[[cards:datum,lage,ruta]]
""",
    },
    {
        "slug": "garmin-instinct-watch-faces",
        "date": "2026-12-07",
        "title": "Ciferníky pre Garmin Instinct 3, Instinct E a Instinct 2 · Glean",
        "h1": "Ciferníky pre hodinky Garmin Instinct",
        "description": "Ciferníky Connect IQ vytvorené pre čiernobielu obrazovku Instinctu a jej okrúhle okienko: "
                       "ktoré fungujú na Instinct 3 Solar, Instinct E a Instinct 2 a ako ich vyskúšať zadarmo.",
        "text": """
Obrazovka Instinctu sa nepodobá na žiadnu inú od Garminu: čiernobiela, v tvare zrezaného osemuholníka, s malým okrúhlym okienkom vpravo hore. Ciferník pre okrúhle farebné obrazovky sa do nej nezmestí, preto na Instincte funguje tak málo ciferníkov Connect IQ. [[kol]], [[gitter]] a [[flyg]] boli nakreslené preň: každý rozloží svoj ciferník okolo okienka a využije ho a každý má verziu svetlú na čiernej aj tmavú na svetlej.

[[cards:kol,gitter,flyg]]

## Kol: veľký čas a vaše údaje

[[kol]] je taktický ciferník: pás karbónového kepru, čas taký veľký, aký panel dovolí, so sekundami, pruh krokov a tri údaje s popiskami. Okrúhle okienko nesie tep na prstenci, vedľa neho dátum a pruh Body Battery.

## Gitter: švajčiarska mriežka

[[gitter]] kladie hodiny nad minúty veľmi tučným groteskom, minúty vyrezané z čierneho bloku, sekundy z okrúhleho okienka a tri údaje v bunkách mriežky.

## Flyg: výškomer pilota

[[flyg]] stavia vedľa okienka letecký výškomer so širokými ručičkami hodín a minút a z okienka robí bubon výšky: vaša nadmorská výška, odčítaná ako v kokpite.

## Ktoré Instincty

- Instinct 3 Solar 45 mm a 50 mm, Instinct E 40 mm a 45 mm: obchod Garminu predáva všetky tri ciferníky aj ich bezplatné skúšobné verzie.
- Instinct 2, Instinct 2S, Instinct 2X Solar a Descent G1: Garmin na ne platené ciferníky nepredáva, takže cesta vedie cez bezplatnú skúšobnú verziu. Nainštalujte ju z obchodu, a keď uplynú jej dva dni, [[unlock|odomykací kód]] z tejto stránky ju nechá na hodinkách natrvalo.

Instinct Crossover, po ktorého obrazovke prechádzajú skutočné ručičky, a farebný Instinct 3 AMOLED zatiaľ v zozname nie sú.

## Aj na okrúhlych hodinkách

Všetky tri ciferníky fungujú aj na okrúhlych farebných hodinkách Garmin, od fēnixu a Forerunneru po Venu, takže ciferník môže ísť s vami aj na ďalšie hodinky. [[instinct|Stránka Instinct]] ich ukazuje spolu a [[install-garmin-watch-face|ako nainštalovať ciferník]] prevedie krokmi.
""",
    },
    {
        "slug": "garmin-fenix-8-watch-faces",
        "date": "2026-12-07",
        "title": "Ciferníky pre Garmin fēnix 8: AMOLED, Solar a Pro · Glean",
        "h1": "Ciferníky pre hodinky Garmin fēnix 8",
        "description": "Ciferníky Connect IQ pre každý fēnix 8: čo sa hodí k AMOLED, k obrazovke memory-in-pixel verzie "
                       "Solar a k Pro, a čo na ňom ciferník dokáže, čo staršie hodinky nedokážu.",
        "text": """
Každý ciferník Glean funguje na každom fēnixe 8: AMOLED 43, 47 a 51 mm, Solar 47 a 51 mm a fēnix 8 Pro vrátane MicroLED, spolu s tactix 8 a quatix 8, ktoré majú rovnaké obrazovky. Ktorý ciferník sa hodí k vašim, závisí predovšetkým od obrazovky.

## Na AMOLED

AMOLED ukazuje hlbokú čiernu a celú škálu farieb, takže ciferníky postavené na obraze na ňom vyzerajú najlepšie: polárna žiara [[norrsken]], žeravý fraktálový strom [[gren]], vianočný stromček [[julnatt]] na zasneženom námestí. Keď hodinky odpočívajú, režim vždy zapnutého displeja vynechá obraz a ponechá úspornú, stlmenú verziu ciferníka, aby obrazovka míňala málo.

[[cards:norrsken,gren,julnatt]]

## Na Solar

Obrazovka memory-in-pixel verzie Solar je stále zapnutá, najlepšie sa číta na priamom slnku a má 64 farieb. Hodia sa k nej ciferníky s veľkými číslicami a jasným kontrastom: [[klar]] tam kreslí tmavý čas na svetlom podklade, [[stor]] má tému Paper a [[siffra]] kladie hodiny nad minúty také veľké, aké obrazovka dovolí. Na tejto obrazovke sekundy tikajú ďalej, aj keď hodinky odpočívajú.

[[cards:klar,stor,siffra]]

## Čo pridáva fēnix 8

- Dotyk: podržte údaj na platenom ciferníku Glean a hodinky otvoria jeho vlastný prehľad; podržte dátum pre kalendár.
- VO2 max a skóre spánku, údaje, ktoré staršie hodinky ciferníku dať nevedia.
- Pamäť na vygenerovaný obraz za ciferníkom, preto naše ciferníky s obrazom fungujú iba na novších hodinkách.

## Údaje na túru

fēnix sú hodinky na dlhé dni vonku a dátový ciferník dá všetko, čo kontrolujete, na jednu obrazovku: [[karta]] kladie sedem údajov na tmavú topografickú mapu, [[knut]] šesť s dvoma ukazovateľmi cieľa a [[lage]] šesť, z ktorých každý povie, či ste pred plánom alebo za ním, s grafom posledných hodín. [[flyg]] odčíta vašu výšku ako výškomer pilota.

[[cards:karta,knut,lage]]

Stránka každého ciferníka uvádza hodinky, na ktorých funguje, a [[install-garmin-watch-face|ako nainštalovať ciferník]] prevedie krokmi.
""",
    },
    {
        "slug": "body-battery-watch-face",
        "date": "2026-12-07",
        "title": "Ciferníky Garmin, ktoré ukazujú Body Battery · Glean",
        "h1": "Ciferníky Garmin, ktoré ukazujú Body Battery",
        "description": "Ciferníky, ktoré ukazujú vašu Body Battery: ako číslo, ukazovateľ, graf posledných hodín alebo "
                       "obraz, ktorý sa s ňou mení, od padajúceho lístia po odliv.",
        "text": """
Body Battery je odhad Garminu, koľko energie máte v zálohe, od 0 do 100: nabíja sa, keď spíte a odpočívate, a vybíja sa aktivitou a stresom. Ciferníky Garminu ju schovávajú do malého poľa, ak ju vôbec ukazujú. Tieto ciferníky ju dávajú tam, kde ju vidíte jedným pohľadom.

## Obraz, ktorý je vašou Body Battery

Na týchto ciferníkoch vám samotný obraz povie, koľko vám zostáva:

- [[lov]]: oddýchnutí máte na konári všetkých osemnásť listov v červenej, oranžovej a zlatej; ako deň míňa vašu energiu, opadávajú a padajú na kopec pod ním.
- [[blom]]: po dobrej noci je každý kvet čerešne otvorený a zatvárajú sa jeden po druhom.
- [[eng]]: levanduľové pole v kvete až po obzor, ktoré sa vracia do pukov.
- [[hav]]: ráno siaha príliv k úpätiu duny a počas dňa voda ustupuje.
- [[fjaril]]: vitrážový motýľ, ktorého sklíčka tmavnú od špičiek krídel. Je zadarmo.

[[cards:lov,hav,fjaril]]

## Graf posledných hodín

[[kurva]] kreslí Body Battery vedľa tepu, stresu, tlaku alebo výšky, až dvanásť hodín dozadu, s najvyššou a najnižšou hodnotou obdobia. [[lage]] kreslí pod časom graf posledných 4, 12 alebo 24 hodín a [[logg]] jej dáva vlastný riadok s pruhom desiatich buniek.

## Ukazovateľ alebo prstenec

[[kol]] začína s Body Battery na jednom z dvoch oblúkov po obvode, [[datum]] ju môže dať na ukazovateľ na lunete a [[ringar]] na jeden z troch prstencov cieľa.

[[cards:kurva,kol,ringar]]

## Akékoľvek miesto, na každom ciferníku

Na každom ciferníku Glean s údajmi môže ktorékoľvek miesto ukazovať Body Battery: vyberte ju v nastaveniach ciferníka v aplikácii Connect IQ Store. [[customize-garmin-watch-face|Ako zmeniť, čo ukazuje ciferník]] vysvetľuje ako. Ciferník ju ukazuje na všetkých hodinkách, ktoré merajú Body Battery.
""",
    },
    {
        "slug": "garmin-forerunner-watch-faces",
        "date": "2026-12-07",
        "title": "Ciferníky pre Garmin Forerunner 255, 265, 955 a všetky modely · Glean",
        "updated": "2026-12-11",
        "h1": "Ciferníky pre Garmin Forerunner",
        "description": "Ciferníky Connect IQ pre každý Forerunner: čo sa hodí k AMOLED na 165, 265, 570, 965 a 970, "
                       "k 255 a 955 na ostrom slnku a ktoré bežia na starších 245 a 945.",
        "text": """
Forerunner sú hodinky na tréning a ich ciferník je to, na čo sa pozeráte medzi behmi: čas, vaša regenerácia, koľko energie ešte dňu zostáva. Každý ciferník Glean beží na Forerunneroch 70, 165, 170, 255, 265, 570, 955, 965 a 970, v každej veľkosti a edícii Music. Ktorý sa hodí k vašim, závisí najmä od displeja.

## Na Forerunneroch s AMOLED

Forerunnery 70, 165, 170, 265, 570, 965 a 970 majú AMOLED displej: hlbokú čiernu a plnú škálu farieb, takže ciferníky postavené na obraze na nich vyzerajú najlepšie. [[norrsken]] dáva čas nad polárnu žiaru, [[gren]] vedľa fraktálového stromu zo žeravého svetla, [[dyning]] vedľa lámajúcej sa vlny. Keď hodinky odpočívajú, always-on vynechá obraz a nechá úspornú, stlmenú verziu ciferníka.

[[cards:norrsken,gren,dyning]]

## Na 255 a 955

Forerunnery 255 a 955 majú displej memory-in-pixel: vždy zapnutý, najčitateľnejší na ostrom slnku, so 64 farbami. Hodia sa k nemu ciferníky s veľkými číslicami a jasným kontrastom: [[klar]] tam kreslí tmavý čas na svetlom pozadí, [[stor]] má tému Papier a [[tavla]] dáva pod čas štyri údaje veľkým písmom. Na tomto displeji sekundy bežia ďalej, aj keď hodinky odpočívajú.

[[cards:klar,stor,tavla]]

## Údaje na tréningové dni

Dátový ciferník zhrnie na jednu obrazovku to, čo bežec kontroluje. [[lage]] dáva štrnásť údajov okolo veľkého času a každý vám povie, či ste pred svojím tempom, alebo za ním. [[kurva]] kreslí grafy posledných hodín vášho tepu, Body Battery a stresu. [[ruta]] kladie každý údaj na výraznú farebnú dlaždicu, čitateľnú na vystretú ruku. Na každom z nich môže miesto ukazovať váš čas regenerácie a na novších Forerunneroch aj VO2 max a skóre spánku.

[[cards:lage,kurva,ruta]]

## Čo pridávajú novšie Forerunnery

- Dotyk: na Forerunneri s dotykovým displejom podržte údaj na platenom ciferníku Glean a hodinky preň otvoria svoj vlastný prehľad; podržte dátum pre kalendár.
- VO2 max a skóre spánku, údaje, ktoré staršie hodinky ciferníku nedajú.
- Pamäť na vygenerovaný obraz za ciferníkom, a preto naše ciferníky s obrazom potrebujú novšie hodinky.

## Forerunner 245, 645, 745 a 945

Garmin pre tieto hodinky nepredáva platené ciferníky, takže naše platené pre ne v obchode nie sú. Bezplatné áno: [[vila]], [[fjaril]] a [[lykt]]. A tiež bezplatné skúšobné edície ciferníkov [[siffra]], [[kol]], [[gitter]] a [[flyg]]: nainštalujte jednu z obchodu a keď uplynú jej dva dni, [[unlock|odomykací kód]] z tejto stránky ju nechá na vašich hodinkách natrvalo.

[[cards:siffra,kol,vila]]

Stránka každého ciferníka uvádza hodinky, na ktorých beží, a [[install-garmin-watch-face|ako nainštalovať ciferník]] vás prevedie krokmi.
""",
    },
    {
        "slug": "garmin-weather-watch-face",
        "date": "2026-12-07",
        "title": "Ciferníky Garmin s počasím a predpoveďou · Glean",
        "h1": "Ciferníky Garmin s počasím",
        "description": "Ciferníky, ktoré ukazujú počasie: teplotu, najvyššiu a najnižšiu teplotu dňa, predpoveď nakreslenú "
                       "ako krajinu, východ a západ slnka, a prečo ciferník niekedy ukazuje --.",
        "text": """
Hodinky Garmin dostávajú počasie z telefónu: Garmin Connect stiahne predpoveď pre miesto, kde ste, a pri synchronizácii ju odovzdá hodinkám. Ciferník z nej môže ukázať všetko, od teploty teraz po najbližších dvanásť hodín.

## Predpoveď ako obraz

V [[prognos]] je krajina predpoveďou: kopec, ktorého hrebeň je teplota na najbližších dvanásť hodín, najteplejšia hodina najvyššie, s čiarkami dažďa nad hodinami, keď asi bude pršať, a pod ním teplota o tri, šesť a deväť hodín. [[dygn]] kreslí váš deň ako 24-hodinový prstenec osvetlený od východu po západ slnka, pod oblohou vo farbe danej hodiny, s počasím a najvyššou a najnižšou teplotou dňa. [[karta]] dáva osem údajov na tmavej topografickej mape, medzi nimi počasie.

[[cards:prognos,dygn,karta]]

## Počasie na vlastnom mieste

Niektoré ciferníky majú pre počasie stále miesto vedľa času. [[klar]] ho ukazuje pod svojím obrovským časom v dvoch riadkoch, vedľa dátumu; [[tavla]] začína s ním na jednej zo svojich štyroch veľkých dlaždíc; [[dag]] ho ukazuje pod dňom v týždni.

[[cards:klar,tavla,dag]]

## Na ktoromkoľvek mieste

Na každom ciferníku Glean s údajmi môže miesto ukazovať:

- Počasie: teplotu teraz, s ikonou oblohy
- Predpovedanú najvyššiu a najnižšiu teplotu dňa, ako 19°/9°
- Najbližší východ alebo západ slnka

Vyberte ich v nastaveniach ciferníka; [[customize-garmin-watch-face|Ako zmeniť, čo ukazuje ciferník]] vysvetľuje ako. Teploty sa riadia jednotkou vašich hodiniek a platené ciferníky vám dovolia zvoliť °C alebo °F len pre ciferník.

## Obloha, ktorá sleduje slnko

Na [[fjell]], [[hav]], [[eng]], [[blom]] a [[lov]] hovorí čas dňa samotná obloha: prechádza od svitania cez deň a súmrak do noci podľa toho, kde slnko naozaj je, vypočítaného z vašej polohy.

[[cards:fjell,hav,eng]]

## Keď počasie ukazuje --

Ciferník ukazuje -- tam, kde nemá nič pravdivé na ukázanie, nikdy nehádá. Počasie sa objaví, keď hodinky dostanú predpoveď: majte telefón pripojený a Garmin Connect spustený a skontrolujte, či ho ukazuje vlastný prehľad počasia na hodinkách. Východ a západ slnka potrebujú vedieť, kde ste, z miesta počasia alebo z vašej poslednej aktivity s GPS. [[help|Stránka pomoci]] vysvetľuje každý prípad.
""",
    },
    {
        "slug": "garmin-moon-phase-watch-face",
        "date": "2026-12-07",
        "title": "Ciferníky Garmin s fázou mesiaca · Glean",
        "h1": "Ciferníky Garmin s fázou mesiaca",
        "description": "Ciferníky, ktoré ukazujú mesiac v jeho skutočnej dnešnej fáze, vypočítanej na hodinkách: v okienku "
                       "na šiestej, vedľa dátumu, nad cintorínom, tekvicovým poľom alebo morom.",
        "text": """
Málo ciferníkov ukazuje mesiac taký, aký dnes v noci naozaj je. Tieto áno: každý vypočíta fázu na hodinkách, len z dátumu, a nakreslí mesiac od tenkého kosáka cez spln a späť. Nepotrebuje telefón ani pripojenie, takže sedí aj na chodníku a na mori.

## V okienku

[[natt]] je gotický analógový ciferník: ručičky farby kosti nad tmavou doskou a na šiestej polkruhové okienko do nočnej oblohy s mesiacom v skutočnej fáze. [[stjarna]] rozsvieti vaše znamenie zverokruhu skutočnými hviezdami podľa Body Battery a dá mesiac vedľa dátumu; always-on ponechá jeho osvetlený okraj.

[[cards:natt,stjarna,raket]]

[[raket]] posiela raketu okolo ciferníka od Zeme k Mesiacu, ako chodíte, a pristane s ňou vedľa mesiaca, v dnešnej fáze, keď splníte cieľ krokov.

## V krajine

- [[hav]]: po zotmení sa obloha zmení na Måne, mesiac nad vodou v skutočnej fáze, so svetelnou cestou na mori.
- [[dimma]]: cintorín na kopci pod mesiacom, ktorého hmla sa dvíha, ako sa vaša Body Battery plní. Je bezplatný.
- [[pumpa]]: tekvicové pole pod mesiacom žatvy, ktorého lampáše sa rozsvecujú, ako chodíte. Aj ten je bezplatný.

[[cards:hav,dimma,pumpa]]

## Prečo mesiac

Spln osvetlí nočný beh alebo neskorý návrat domov; nov dá najtmavšiu oblohu na hviezdy. Rybári, fotografi a záhradkári sa podľa neho riadia a niekto to jednoducho rád vie. Stránka každého ciferníka uvádza hodinky, na ktorých beží, a [[install-garmin-watch-face|ako nainštalovať ciferník]] vás prevedie krokmi.
""",
    },
    {
        "slug": "easy-to-read-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Dobre čitateľné ciferníky Garmin: veľké číslice, bez okuliarov · Glean",
        "h1": "Dobre čitateľné ciferníky Garmin",
        "description": "Ciferníky, ktoré prečítate bez okuliarov, na ostrom slnku aj v polospánku: veľké číslice, vysoký "
                       "kontrast, svetlé témy a hodiny dňa, ktoré povedia, aký je deň.",
        "text": """
Displej hodiniek je malý a veľa ciferníkov ho zapĺňa drobným písmom. Tieto sú urobené na čítanie na vystretú ruku, jedným pohľadom, bez okuliarov: veľké číslice, jednoduché tvary a silný kontrast, a nič na ciferníku, čo nepotrebujete.

## Najväčšie číslice

[[stor]] dáva hodiny nad minúty, každý riadok takmer na tretinu výšky displeja: prečítate ho z druhého konca izby. [[klar]] ich tiež kladie nad seba, dvakrát vyššie, než dovolí jeden riadok, s údajom na každej strane. [[siffra]] robí číslice také veľké, aké sa zmestia na okrúhly displej, s ukazovateľom na každej strane, a má bezplatnú skúšobnú edíciu.

[[cards:stor,klar,siffra]]

## Veľké číslice a vaše údaje

[[tavla]] píše čas do jedného riadku číslicami ako z dopravných značiek a pod neho štyri údaje veľkým písmom na dlaždiciach, s denným cieľom po obvode. [[rad]] má rovnaké číslice s dvoma údajmi v zaoblených poliach. [[ruta]] dáva každému údaju výraznú farebnú dlaždicu, každé číslo také veľké, ako dlaždica dovolí.

[[cards:tavla,rad,ruta]]

## Analógovo, bez okuliarov

[[visare]] má dvanásť veľkých číslic okolo ciferníka a dve ručičky, ktoré si nepomýlite: krátku, širokú bielu hodinovú a dlhú minútovú vo farbe. Kde ručička prechádza cez údaj, otvorí sa na obrys, takže nič nezakryje.

## Hodiny dňa

[[dag]] vám povie, aký je deň: STREDA celým slovom cez displej a pod ňou RÁNO, POPOLUDNIE, VEČER alebo NOC, s časom a dátumom. Je pre každého, kto chce poznať deň jedným pohľadom, a pre každého, kto nastavuje hodinky rodičovi alebo starým rodičom.

[[cards:visare,dag]]

## Svetlý alebo tmavý

Tavla, Rad, Stor, Visare a Dag majú tému Papier: tmavé číslice na svetlom pozadí, pre tých, ktorým sa tak číta lepšie. Na displeji memory-in-pixel, ako má fēnix Solar, Forerunner 255 alebo Instinct, sa svetlé pozadie najlepšie číta na ostrom slnku. Na displeji AMOLED sa svetlé číslice na čiernom najlepšie čítajú v noci.

## Zjednodušte ktorýkoľvek ciferník

Menej sa číta rýchlejšie. V nastaveniach ktoréhokoľvek ciferníka vypnite údaje, ktoré nepotrebujete, skryte sekundy a zvoľte 12 alebo 24 hodín; [[customize-garmin-watch-face|Ako zmeniť, čo ukazuje ciferník]] vysvetľuje ako. [[big-numbers|Stránka s veľkými číslicami]] ukazuje všetky ciferníky s veľkými číslicami.
""",
    },
    {
        "slug": "garmin-watch-face-battery-life",
        "date": "2026-12-07",
        "title": "Vybíjajú ciferníky batériu hodiniek Garmin? Always-on a výdrž batérie · Glean",
        "h1": "Ciferníky a batéria vašich hodiniek Garmin",
        "description": "Koľko batérie stojí ciferník Connect IQ, koľko stojí always-on displej na hodinkách Garmin s AMOLED "
                       "a nastavenia, s ktorými hodinky vydržia dlhšie.",
        "text": """
Ciferník z obchodu Connect IQ beží na vašich hodinkách ako ciferníky Garminu: kreslí sa raz za minútu a medzitým spí. O batérii rozhoduje hlavne displej a senzory, nie ciferník. Ale na hodinkách s AMOLED jedno nastavenie znamená viac než všetky ostatné a ciferník ho môže zlacniť.

## Na hodinkách s AMOLED je najdôležitejší always-on

Venu, vívoactive 5 alebo 6, Forerunner 165, 265, 570, 965 alebo 970, fēnix 8 AMOLED či epix rozsvecujú každý pixel displeja samy. S always-on displejom nechávajú časť z nich svietiť celý deň a celú noc a vlastné údaje Garminu o výdrži týchto hodiniek s ním výrazne klesajú. Prepnete ho v nastaveniach displeja hodiniek. Keď je vypnutý, displej sa zobudí, keď zdvihnete zápästie, a zhasne, keď ho spustíte.

## Čo ciferník kreslí, keď hodinky odpočívajú

Ak always-on necháte zapnutý, o tom, koľko displeja svieti, rozhoduje ciferník. Každý ciferník Glean na to kreslí samostatný always-on ciferník, navrhnutý, nie len stlmený: bez obrazu, čas tenkým písmom, pár značiek. Každý rozsvieti menej ako desatinu pixelov displeja a mnohé oveľa menej: [[atelier]] ponechá ručičky a štyri indexy v obryse pri 1 %, [[artefact]] číslice ako tenký drôt pri 1 %, [[fjell]] siluetu hôr a čas pri 3 %, [[klar]] svoj čas v dvoch riadkoch pri 4 %.

[[cards:atelier,artefact,klar]]

## Tmavé ciferníky na AMOLED

Na displeji AMOLED je čierny pixel vypnutý, takže tmavý ciferník spotrebuje menej ako svetlý, aj keď je displej zapnutý. Svetlé témy, ako naše témy Papier, si nechajte na displeje memory-in-pixel a ostré slnko a na hodinkách s AMOLED zvoľte tmavú tému.

## Na hodinkách s memory-in-pixel

fēnix Solar, Forerunner 255 alebo 955, Instinct či Enduro majú displej, ktorý je stále zapnutý a takmer nič nestojí, takže always-on tam nerieši. Ciferník, ktorý ukazuje sekundy, sa každú sekundu zobudí, aby prekreslil malé pole: Garmin mu na to dáva prísny energetický rozpočet a sekundy zastaví, ak ho ciferník prekročí. Vypnite sekundy v nastaveniach ciferníka, aby ste ušetrili aj to.

## Čo ešte ciferník číta

Ciferníky Glean čítajú to, čo hodinky už majú: počasie najviac raz za minútu, grafy z vlastnej histórie hodiniek po troškách. Žiadny nežiada vašu polohu, takže žiadny nezapína GPS.

## Nastavenia, ktoré ušetria najviac

- Na AMOLED: always-on vypnutý, alebo zapnutý s ciferníkom, ktorého always-on verzia je úsporná.
- Na AMOLED: tmavá téma.
- Sekundy vypnuté, na každom displeji.
- Nižší jas displeja, v nastaveniach hodiniek.
- Pulse Ox celý deň, v nastaveniach zdravia hodiniek, stojí viac než ktorýkoľvek ciferník: prepnite ho na počas spánku alebo ho vypnite.

[[customize-garmin-watch-face|Ako zmeniť, čo ukazuje ciferník]] vysvetľuje nastavenia ciferníka.
""",
    },
    {
        "slug": "garmin-watch-face-icons-explained",
        "date": "2026-12-11",
        "title": "Ikony a symboly na ciferníku Garmin: čo znamenajú · Glean",
        "h1": "Ikony a symboly na ciferníku Garmin: čo znamenajú",
        "description": "Čo znamenajú malé obrázky na ciferníku Garmin: srdce, stopy, plameň, blesk, schody, "
                       "telefón, zvonček a mesiac, a prečo údaj ukazuje --.",
        "text": """
Na ciferníku je miesto na číslo, nie na slovo, ktoré povie, čo znamená. Preto ciferníky označujú každý údaj malým obrázkom: srdce pri tepe, stopy pri krokoch. Väčšina ciferníkov, aj tie od Garminu, používa pre tie isté veci podobné obrázky, hoci každý ich kreslí po svojom. Tu je, čo znamenajú, tak ako ich kreslia naše ciferníky.

## Údaje

- Srdce: váš aktuálny tep, v úderoch za minútu.
- Stopy: dnešné kroky.
- Plameň: dnes spálené kalórie.
- Kľukatá trasa: dnešná vzdialenosť, v kilometroch alebo míľach podľa nastavenia hodiniek.
- Schody: dnes vystúpané poschodia.
- Stopky: minúty intenzity za tento týždeň, teda minúty strednej alebo vysokej aktivity, ktoré Garmin počíta do týždenného cieľa.
- Blesk: Body Battery, odhad Garminu, koľko energie máte v zálohe, od 0 do 100.
- Hlava s ozubeným kolesom: stres, od 0 do 100; pod 25 je odpočinok.
- Hory: nadmorská výška, v metroch alebo stopách.
- Ručičkový ukazovateľ: barometrický tlak.
- Pľúca: dýchanie, počet nádychov za minútu.
- Kvapka s nápisom O2: Pulse Ox, kyslík v krvi.
- Presýpacie hodiny: čas zotavenia, teda hodiny, kým budete znova pripravení na tvrdý tréning.
- Srdce s pruhmi: VO2 max, miera vašej kondície podľa Garminu.
- Kosák mesiaca: skóre spánku, minulá noc zo 100.

## Počasie a slnko

- Slnko, oblaky, dážď, sneh, búrka alebo hmla: aktuálne počasie, s teplotou vedľa.
- Teplomer: predpovedaná najvyššia a najnižšia teplota dňa, zapísaná ako 19°/9°.
- Slnko na obzore: najbližší východ slnka, s lúčmi, alebo najbližší západ, polovica slnka klesajúca pod čiaru.

## Symboly hore

Niektoré symboly nie sú údaje, ale stav hodiniek, a dobre urobený ciferník ich ukazuje, len keď majú čo povedať:

- Batéria: nabitie hodiniek, jej výplň a často percentá.
- Prečiarknutý symbol Bluetooth alebo telefón: telefón nie je pripojený, takže neprichádzajú upozornenia ani počasie.
- Zvonček, často s číslom: čakajúce upozornenia.
- Kruh s vodorovnou čiarou, na mnohých ciferníkoch kosák mesiaca: je zapnutý režim Nerušiť.
- Budík: je nastavený budík.

Na našich ciferníkoch mesiac vždy znamená skóre spánku a režim Nerušiť je vždy kruh s čiarou, takže si ich nikdy nepomýlite.

## Skratky namiesto obrázkov

Niekoľko ciferníkov označuje údaje krátkymi slovami, ako terminál alebo prístroj: HR je tep, STP kroky, CAL kalórie, FLR poschodia, BOD Body Battery, STR stres, ELV nadmorská výška, PRS tlak, TMP teplota, SUN východ alebo západ slnka, REC zotavenie, SLP skóre spánku. [[logg]] sa číta ako terminál; [[blackline]] označuje každé zo svojich šiestich polí ikonou nad údajom v šablónovom písme.

[[cards:datum,blackline,matare]]

## Keď údaj ukazuje --

Dve pomlčky znamenajú, že ciferník ešte nemá nič pravdivé na ukázanie a nebude hádať: počasie, kým hodinky nedostanú predpoveď z telefónu, východ a západ slnka, kým nevedia, kde ste, VO2 max, kým nebudete dosť behať alebo chodiť vonku, aby ho Garmin vedel vypočítať. [[help|Stránka pomoci]] vysvetľuje každý prípad.

## Vyberte, čo ukazuje každé miesto

Na každom ciferníku Glean s údajmi môže každé miesto ukazovať jeden z až dvadsiatich údajov alebo zostať prázdne a jeho obrázok sa riadi vašou voľbou: [[customize-garmin-watch-face|ako zmeniť, čo ukazuje ciferník]] vysvetľuje ako. Stavové ikony ciferníkov Garminu nájdete v návode k vašim hodinkám.
""",
    },
    {
        "slug": "garmin-fenix-9-watch-faces",
        "date": "2026-12-11",
        "title": "Ciferníky pre Garmin fēnix 9, fēnix 9 Pro a Pro Solar · Glean",
        "h1": "Ciferníky pre hodinky Garmin fēnix 9",
        "description": "Ciferníky Connect IQ pre každý fēnix 9: AMOLED 43, 47 a 51 mm, Pro s 51 mm displejom, "
                       "displej memory-in-pixel verzie Pro Solar a ako zmeniť ciferník.",
        "text": """
Každý ciferník Glean funguje na každom fēnixe 9: fēnix 9 v 43, 47 a 51 mm, fēnix 9 Pro v 43, 47 a 51 mm a fēnix 9 Pro Solar v 47 a 51 mm. Majú medzi sebou štyri displeje a každý ciferník je nakreslený pre každý z nich, s písmom a číslicami urobenými pre danú veľkosť, nie natiahnutými z inej.

## Aký displej má váš fēnix 9

- fēnix 9 a fēnix 9 Pro, 43 mm: AMOLED, 416 na 416 pixelov.
- fēnix 9 47 a 51 mm a fēnix 9 Pro 47 mm: AMOLED, 454 na 454.
- fēnix 9 Pro 51 mm: AMOLED, 466 na 466, najväčší displej zo všetkých hodiniek, na ktorých naše ciferníky fungujú.
- fēnix 9 Pro Solar 47 a 51 mm: memory-in-pixel, 260 a 280 pixelov, stále zapnutý a najčitateľnejší na ostrom slnku.

## Zmeňte ciferník na fēnixe 9

1. Nainštalujte ciferník z aplikácie Connect IQ Store v telefóne, s fēnixom 9 vybratým hore: [[install-garmin-watch-face|ako nainštalovať ciferník]] vás prevedie krokmi.
2. Na hodinkách na ciferníku podržte tlačidlo MENU (prostredné vľavo) a zvoľte ponuku ciferníka hodiniek.
3. Prejdite na ciferník a vyberte ho. Jeho nastavenia sú v telefóne, v aplikácii Connect IQ Store.

## Na AMOLED

Ciferníky postavené na obraze vyzerajú najlepšie na hlbokej čiernej AMOLED: polárna žiara [[norrsken]] nad zasneženými horami, fraktálový strom zo žeravého svetla [[gren]], lámajúca sa vlna [[dyning]]. Keď hodinky odpočívajú, always-on vynechá obraz a nechá svietiť úsporný ciferník, čo je dôležité na hodinkách, ktoré nosíte celé dni v horách: [[garmin-watch-face-battery-life|koľko batérie stojí ciferník]] to vysvetľuje.

[[cards:norrsken,gren,dyning]]

## Na Pro Solar

Displej memory-in-pixel verzie Pro Solar ukazuje 64 farieb a svetlo potrebuje, namiesto toho, aby ho míňal. Najlepšie sa na ňom čítajú ciferníky s veľkými číslicami a silným kontrastom: [[klar]], [[stor]] s témou Papier a [[kol]], taktický panel na tkanom karbóne. Tu sekundy tikajú ďalej, aj keď máte ruku dole.

[[cards:klar,stor,kol]]

## Údaje na dlhé dni vonku

fēnix sú hodinky na dni v horách a dátový ciferník dá všetko, čo kontrolujete, na jednu obrazovku. [[karta]] kladie vaše údaje a ukazovateľ po obvode na tmavú topografickú mapu; [[lage]] dáva každému údaju verdikt, pred plánom alebo za ním; [[blackline]] má hore živý pás kurzu, kompas priamo na ciferníku; a [[flyg]] odčíta vašu výšku ako výškomer pilota.

[[cards:karta,lage,blackline]]

## Čo pridáva fēnix 9

- Dotyk: podržte údaj na platenom ciferníku Glean a hodinky otvoria jeho vlastný prehľad; podržte dátum pre kalendár.
- VO2 max a skóre spánku ako údaje, vedľa tepu, Body Battery, stresu a ďalších: [[garmin-watch-face-icons-explained|čo znamená každá ikona]].
- Pamäť na vygenerovaný obraz za ciferníkom.

Prechádzate z fēnixu 8? [[garmin-fenix-8-watch-faces|Ciferníky pre fēnix 8]] ukazujú, čo sa k nemu hodí; kúpený ciferník funguje aj na nových hodinkách, bez toho, aby ste platili dvakrát.
""",
    },
    {
        "slug": "garmin-venu-watch-faces",
        "date": "2026-12-11",
        "title": "Ciferníky pre Garmin Venu 4, Venu 3 a Venu 2 · Glean",
        "h1": "Ciferníky pre hodinky Garmin Venu",
        "description": "Ciferníky Connect IQ pre Venu 4, Venu 3, 3S, Venu 2, 2S a 2 Plus: ako zmeniť ciferník, "
                       "ktoré sa hodia k AMOLED displeju a koľko stojí always-on displej.",
        "text": """
Venu sú každodenné smart hodinky Garminu s jasným AMOLED displejom, na ktorom ciferník vyzerá najlepšie. Každý ciferník Glean funguje na Venu 4 41 a 45 mm, Venu 3 a 3S a Venu 2, 2S a 2 Plus, nakreslený pre veľkosť každého displeja.

## Zmeňte ciferník na Venu

1. Nainštalujte ciferník z aplikácie Connect IQ Store v telefóne, s vašimi hodinkami Venu vybratými hore: [[install-garmin-watch-face|ako nainštalovať ciferník]] vás prevedie krokmi.
2. Na hodinkách podržte prst na ciferníku alebo otvorte nastavenia hodiniek a zvoľte ponuku ciferníka hodiniek.
3. Potiahnite na ciferník a vyberte ho. Jeho nastavenia sú v telefóne, v aplikácii Connect IQ Store.

## Ciferníky pre AMOLED

Displej Venu ukazuje hlbokú čiernu a celú škálu farieb. [[norrsken]] dáva veľké číslice nad polárnu žiaru; [[blom]] čerešňovú vetvičku, ktorej kvety sú vašou Body Battery, pod oblohou, ktorá sleduje slnko; [[glimt]] jemný pozdrav v prechode modrej, fialovej a ružovej.

[[cards:norrsken,blom,glimt]]

## Elegantné ciferníky pre menšie Venu

Na Venu 4 41 mm, Venu 3S a Venu 2S vyzerá ciferník s jemnými detailmi ako šperk. [[parla]] má perleťový ciferník, ručičky farby ružového zlata a brúsené kamene pri hodinách; [[krans]] veniec ruží, ktorý otvorí kvet za každú dvanástinu vášho cieľa krokov; [[stjarna]] vaše znamenie zverokruhu zo skutočných hviezd, s mesiacom v skutočnej fáze.

[[cards:parla,krans,stjarna]]

## Always-on na Venu

S always-on displejom nechávajú Venu časť displeja svietiť, aj keď sa nepozeráte, a batéria sa vybíja citeľne rýchlejšie. Každý ciferník Glean kreslí vlastný úsporný always-on ciferník, ktorý rozsvieti menej ako desatinu pixelov displeja, a obraz vynechá. Vypnite always-on a ciferník sa zobudí, keď zdvihnete zápästie. [[garmin-watch-face-battery-life|Ciferníky a batéria vašich hodiniek Garmin]] to vysvetľuje.

## Podržte prst

Na Venu 3 alebo 4 podržte prst na údaji plateného ciferníka Glean a hodinky otvoria jeho vlastný prehľad so všetkými podrobnosťami; podržte dátum a otvorí sa kalendár. Venu 3 a 4 dávajú ciferníku aj skóre spánku a VO2 max.

## Ktoré Venu

Pôvodné Venu spustí iba bezplatné ciferníky a bezplatné skúšobné verzie, pretože Garmin preň platené ciferníky nepredáva. Venu Sq a Venu X1 majú obdĺžnikové displeje a naše ciferníky sú nakreslené pre okrúhle.

Keď sa niečo nezobrazuje tak, ako má, [[garmin-watch-face-not-showing|ciferník, ktorý sa nenainštaluje alebo nezobrazí]] má riešenia.
""",
    },
    {
        "slug": "garmin-vivoactive-watch-faces",
        "date": "2026-12-11",
        "title": "Ciferníky pre Garmin vívoactive 6 a vívoactive 5 · Glean",
        "h1": "Ciferníky pre hodinky Garmin vívoactive",
        "description": "Ciferníky Connect IQ pre vívoactive 6 a vívoactive 5: ako zmeniť ciferník, ciferníky pre "
                       "jasný AMOLED displej a ktoré fungujú na vívoactive 4.",
        "text": """
vívoactive 5 a 6 majú rovnaký displej: jasný, okrúhly AMOLED s rozlíšením 390 na 390 pixelov, s dotykom a dvoma tlačidlami. Každý ciferník Glean funguje na oboch, nakreslený pre tento displej.

## Zmeňte ciferník na vívoactive 5 alebo 6

1. Nainštalujte ciferník z aplikácie Connect IQ Store v telefóne, s vašimi hodinkami vívoactive vybratými hore: [[install-garmin-watch-face|ako nainštalovať ciferník]] vás prevedie krokmi.
2. Na hodinkách podržte prst na ciferníku alebo otvorte nastavenia hodiniek a zvoľte ponuku ciferníka hodiniek.
3. Potiahnite na ciferník a vyberte ho. Jeho nastavenia sú v telefóne, v aplikácii Connect IQ Store.

Ak sa ciferník nechce zmeniť alebo nový ciferník nie je v zozname, inštalácia sa k hodinkám zvyčajne ešte nedostala: [[garmin-watch-face-not-showing|ciferník, ktorý sa nenainštaluje alebo nezobrazí]] má riešenia.

## Ciferníky pre jasný displej

AMOLED vívoactive rozžiari farby. [[lov]] je javorový konár, ktorého jesenné listy sú vašou Body Battery a opadávajú, ako deň míňa vašu energiu; [[raket]] posiela raketu okolo ciferníka na Mesiac, ako chodíte; [[kompis]] je malé zvieratko, ktorého nálada sa riadi vašou Body Battery.

[[cards:lov,raket,kompis]]

## Na každý deň a každý tréning

vívoactive sa nosia na všetko a tieto ciferníky vám ukážu deň jedným pohľadom: [[ringar]] dáva tri prstence cieľov okolo veľkého, pokojného času; [[ruta]] kladie vaše údaje na výrazné farebné dlaždice, čitateľné na vystretú ruku; [[vecka]] kreslí váš týždeň ako sedem stĺpcov oproti cieľu.

[[cards:ringar,ruta,vecka]]

## Podržte prst

Podržte prst na údaji plateného ciferníka Glean a hodinky otvoria jeho vlastný prehľad so všetkými podrobnosťami; podržte dátum pre kalendár.

## Batéria

Na vívoactive s AMOLED rozhoduje o batérii always-on displej, viac než ktorýkoľvek ciferník. Každý ciferník Glean kreslí vlastný úsporný always-on ciferník; s vypnutým always-on sa ciferník zobudí, keď zdvihnete zápästie. [[garmin-watch-face-battery-life|Ciferníky a batéria vašich hodiniek Garmin]] to vysvetľuje.

## vívoactive 4, 4S a 3 Music

Garmin pre tieto hodinky nepredáva platené ciferníky, takže naše platené pre ne v obchode nie sú. Bezplatné ciferníky áno, [[vila]], [[fjaril]] a [[lykt]], a tiež bezplatné skúšobné verzie ciferníkov [[siffra]], [[kol]], [[gitter]] a [[flyg]]: keď uplynú dva dni skúšobnej verzie, [[unlock|odomykací kód]] z tejto stránky ju ponechá na hodinkách.
""",
    },
    {
        "slug": "garmin-forerunner-165-watch-faces",
        "date": "2026-12-11",
        "title": "Ciferníky pre Garmin Forerunner 165, 170 a 70 · Glean",
        "h1": "Ciferníky pre hodinky Garmin Forerunner 165",
        "description": "Ciferníky Connect IQ pre Forerunner 165 a 165 Music a pre 170 a 70 s rovnakým displejom: "
                       "ako zmeniť ciferník a ktoré sa hodia k bežeckým hodinkám s AMOLED.",
        "text": """
Forerunner 165 priniesol AMOLED displej do najdostupnejších bežeckých hodiniek Garminu: 390 na 390 pixelov, jasný a ostrý. Forerunner 170 a 70 majú rovnaký displej a každý ciferník Glean funguje na všetkých troch, vrátane edícií Music, nakreslený pre túto veľkosť.

## Zmeňte ciferník na Forerunneri 165

1. Nainštalujte ciferník z aplikácie Connect IQ Store v telefóne, s vaším Forerunnerom vybratým hore: [[install-garmin-watch-face|ako nainštalovať ciferník]] vás prevedie krokmi.
2. Na hodinkách na ciferníku podržte tlačidlo UP (je na ňom aj MENU) a zvoľte ponuku ciferníka hodiniek.
3. Prejdite na ciferník a vyberte ho. Jeho nastavenia sú v telefóne, v aplikácii Connect IQ Store.

## Veľké a čitateľné medzi behmi

Na hodinkách tejto veľkosti má veľkú cenu ciferník, ktorý prečítate jedným pohľadom aj v behu. [[tavla]] píše čas číslicami ako z dopravných značiek a pod neho štyri údaje veľkým písmom; [[siffra]] robí číslice také veľké, aké sa zmestia na okrúhly displej, a má bezplatnú skúšobnú verziu; [[klar]] kladie hodiny nad minúty.

[[cards:tavla,siffra,klar]]

## Tréningové údaje na ciferníku

Nastavte miesto na čas zotavenia a uvidíte, kedy budete znova pripravení na tvrdý tréning; tep, Body Battery a stres ukazujú, ako ide deň. [[lage]] dáva každému údaju verdikt, pred plánom alebo za ním; [[kurva]] kreslí grafy posledných hodín tepu, Body Battery a stresu; [[vecka]] kreslí váš týždeň ako sedem stĺpcov oproti cieľu. Viac nájdete v sprievodcovi [[garmin-running-watch-face|ciferníky pre bežcov]].

[[cards:lage,kurva,vecka]]

## Obraz na AMOLED

Displej 165 si poradí aj s farbou: polárna žiara [[norrsken]], fraktálový strom zo žeravého svetla [[gren]], neónový západ slnka nad morom [[kust]].

[[cards:norrsken,gren,kust]]

## Dotyk a batéria

Forerunner 165 má dotykový displej: podržte údaj na platenom ciferníku Glean a hodinky otvoria jeho vlastný prehľad; podržte dátum a otvorí sa kalendár. S always-on displejom sa batéria vybíja rýchlejšie; každý ciferník Glean kreslí vlastný úsporný always-on ciferník a [[garmin-watch-face-battery-life|ciferníky a batéria vašich hodiniek Garmin]] vysvetľuje túto voľbu.

[[garmin-forerunner-watch-faces|Sprievodca Forerunnermi]] pokrýva všetky ostatné Forerunnery a [[garmin-forerunner-970-watch-faces|sprievodca Forerunnerom 970]] vlajkový model.
""",
    },
    {
        "slug": "garmin-forerunner-970-watch-faces",
        "date": "2026-12-11",
        "title": "Ciferníky pre Garmin Forerunner 970, 965 a 570 · Glean",
        "h1": "Ciferníky pre hodinky Garmin Forerunner 970",
        "description": "Ciferníky Connect IQ pre Forerunner 970 a pre 965 a 570 47 mm s rovnakým displejom: ako "
                       "zmeniť ciferník, dátové ciferníky na tréning a obrazy pre AMOLED.",
        "text": """
Forerunner 970 sú vlajkové bežecké hodinky Garminu s AMOLED displejom 454 na 454 pixelov; Forerunner 965 a 570 47 mm majú rovnaký a 570 42 mm má displej s 390 pixelmi. Každý ciferník Glean funguje na všetkých, nakreslený pre každú veľkosť.

## Zmeňte ciferník na Forerunneri 970

1. Nainštalujte ciferník z aplikácie Connect IQ Store v telefóne, s vaším Forerunnerom vybratým hore: [[install-garmin-watch-face|ako nainštalovať ciferník]] vás prevedie krokmi.
2. Na hodinkách na ciferníku podržte tlačidlo UP (je na ňom aj MENU) a zvoľte ponuku ciferníka hodiniek; alebo podržte prst na samotnom ciferníku.
3. Prejdite na ciferník a vyberte ho. Jeho nastavenia sú v telefóne, v aplikácii Connect IQ Store.

## Údaje na tréningový blok

Hodinky na vážny tréning si zaslúžia ciferník, ktorý ukáže, kde stojíte. [[lage]] dáva každému údaju okolo veľkého času verdikt: pred vaším tempom alebo za ním, stúpa alebo klesá. [[knut]] má šesť údajov, dva ukazovatele cieľa a včera, dnes a zajtra vnútri spleteného povrázku. [[logg]] ukazuje sedem riadkov údajov, každý s pruhom k cieľu alebo dvojhodinovým minigrafom.

[[cards:lage,knut,logg]]

Každé miesto môže ukazovať čas zotavenia, VO2 max alebo skóre spánku, údaje, ktoré 970 dáva ciferníku a staršie hodinky nie: [[garmin-watch-face-icons-explained|čo znamená každá ikona]]. Viac nájdete v sprievodcovi [[garmin-running-watch-face|ciferníky pre bežcov]].

## Obraz na veľkom AMOLED

Displej 970 je dosť veľký a ostrý na ciferník postavený na obraze: polárna žiara [[norrsken]], lámajúca sa vlna tyrkysového svetla [[dyning]], fraktálová papraď [[ormbunke]].

[[cards:norrsken,dyning,ormbunke]]

## Dotyk a batéria

Podržte údaj na platenom ciferníku Glean a hodinky otvoria jeho vlastný prehľad; podržte dátum pre kalendár. S always-on displejom sa batéria vybíja rýchlejšie, preto každý ciferník Glean kreslí vlastný úsporný always-on ciferník: [[garmin-watch-face-battery-life|ciferníky a batéria vašich hodiniek Garmin]] to vysvetľuje.

[[garmin-forerunner-watch-faces|Sprievodca Forerunnermi]] pokrýva všetky ostatné Forerunnery a [[garmin-forerunner-165-watch-faces|sprievodca Forerunnerom 165]] menší AMOLED.
""",
    },
    {
        "slug": "garmin-fenix-7-epix-watch-faces",
        "date": "2026-12-11",
        "title": "Ciferníky pre Garmin fēnix 7 a epix (Gen 2, Pro) · Glean",
        "h1": "Ciferníky pre hodinky Garmin fēnix 7 a epix",
        "description": "Ciferníky Connect IQ pre fēnix 7, 7S, 7X a Pro a pre epix Gen 2 a epix Pro: ako zmeniť "
                       "ciferník, čo sa hodí k memory-in-pixel a AMOLED a údaje na ňom.",
        "text": """
fēnix 7 a epix (Gen 2) sú tie isté hodinky s dvoma druhmi displeja: fēnix 7 má displej memory-in-pixel, stále zapnutý a najčitateľnejší na slnku, epix AMOLED. Každý ciferník Glean funguje na všetkých, od fēnixu 7S po epix Pro 51 mm, nakreslený pre každý displej.

## Aký displej majú vaše hodinky

- fēnix 7S a 7S Pro: memory-in-pixel, 240 pixelov.
- fēnix 7 a 7 Pro: memory-in-pixel, 260 pixelov.
- fēnix 7X a 7X Pro, spolu s Enduro 2 a tactix 7: memory-in-pixel, 280 pixelov.
- epix Pro 42 mm: AMOLED, 390 pixelov. epix (Gen 2) a epix Pro 47 mm: 416. epix Pro 51 mm: 454.

## Zmeňte ciferník

1. Nainštalujte ciferník z aplikácie Connect IQ Store v telefóne, s vašimi hodinkami vybratými hore: [[install-garmin-watch-face|ako nainštalovať ciferník]] vás prevedie krokmi.
2. Na hodinkách na ciferníku podržte tlačidlo MENU (prostredné vľavo) a zvoľte ponuku ciferníka hodiniek.
3. Prejdite na ciferník a vyberte ho. Jeho nastavenia sú v telefóne, v aplikácii Connect IQ Store.

## Na fēnixe 7

Memory-in-pixel ukazuje 64 farieb a najlepšie sa číta na jasnom svetle, takže sa k nemu hodia ciferníky s veľkými číslicami a silným kontrastom a sekundy tikajú ďalej, aj keď máte ruku dole. [[klar]] kreslí tmavý čas na svetlom podklade; [[blackline]] je taktický prístroj so živým pásom kurzu, kompasom cez hornú časť ciferníka; [[fjell]] je hora, ktorá sa plní snehom, ako sa hýbete, pod oblohou, ktorá sleduje slnko.

[[cards:klar,blackline,fjell]]

## Na epixe

AMOLED epixu rozžiari obraz: polárna žiara [[norrsken]], gotický ciferník [[natt]] s mesiacom v skutočnej fáze, fraktálový strom zo žeravého svetla [[gren]]. Keď hodinky odpočívajú, always-on nechá svietiť úsporný ciferník a obraz vynechá: [[garmin-watch-face-battery-life|koľko batérie stojí ciferník]] to vysvetľuje.

[[cards:norrsken,natt,gren]]

## Dátové polia

fēnix ukazuje veľa a dátový ciferník to rozloží tak, aby sa to dalo prečítať: [[datum]] kladie údaje okolo veľkého, jasného času; [[karta]] kladie vaše údaje a ukazovateľ po obvode na tmavú topografickú mapu; [[kol]] dáva veľmi veľký čas, dva oblúkové ukazovatele a päť údajov na tkanom karbóne. Každý údaj je označený ikonou: [[garmin-watch-face-icons-explained|čo znamená každá ikona]].

[[cards:datum,karta,kol]]

## Dotyk na fēnixe 7 a epixe

Oba majú dotykový displej: podržte údaj na platenom ciferníku Glean a hodinky otvoria jeho vlastný prehľad; podržte dátum pre kalendár. Neskôr prejdete na fēnix 8 alebo 9? Kúpený ciferník pôjde s vami: pozrite [[garmin-fenix-8-watch-faces|fēnix 8]] a [[garmin-fenix-9-watch-faces|fēnix 9]].
""",
    },
    {
        "slug": "garmin-watch-face-not-showing",
        "date": "2026-12-11",
        "title": "Ciferník Garmin sa nezobrazuje, neinštaluje alebo čaká vo fronte · Glean",
        "h1": "Keď sa ciferník Garmin nechce nainštalovať, zobraziť ani zmeniť",
        "description": "Čo robiť, keď ciferník Connect IQ zostal vo fronte, nenainštaluje sa, nie je v zozname "
                       "na hodinkách, nedá sa zmeniť, ukazuje -- alebo symbol IQ.",
        "text": """
Inštalácia ciferníka ide z aplikácie Connect IQ Store cez Garmin Connect a Bluetooth do hodiniek. Keď sa ciferník neobjaví, niektorý z týchto krokov ešte neprebehol. Toto sú obvyklé príčiny, v poradí, v akom sa ich oplatí skontrolovať.

## Zostal vo fronte alebo sa neinštaluje

Ciferník, ktorý je vo fronte, čaká na synchronizáciu hodiniek. Prejde do nich pri ďalšej synchronizácii s Garmin Connect v telefóne.

1. Majte hodinky pri telefóne, so zapnutým Bluetooth.
2. Otvorte v telefóne Garmin Connect a synchronizujte hodinky ručne: potiahnite nadol na hlavnej obrazovke alebo použite tlačidlo synchronizácie na stránke zariadenia.
3. Nechajte Garmin Connect otvorené, kým sa synchronizácia neskončí; ciferník trvá minútu alebo dve.
4. Stále vo fronte? Reštartujte hodinky aj telefón a synchronizujte znova.

Obe aplikácie by mali byť aktuálne, rovnako ako firmvér hodiniek: staršia aplikácia Connect IQ Store alebo starší firmvér sú častou príčinou.

## Ciferník nie je v zozname na hodinkách

Na ciferníku otvorte zoznam ciferníkov (podržte MENU alebo UP a zvoľte ponuku ciferníka hodiniek, alebo na dotykových hodinkách podržte prst na ciferníku). Ak tam nový ciferník nie je, inštalácia sa k hodinkám nedostala: synchronizujte ako vyššie. Skontrolujte tiež, či zariadenie vybraté hore v aplikácii Connect IQ Store sú hodinky, ktoré máte na ruke: ak máte viac zariadení Garmin, ciferník môže odísť do iného.

## Hodinky sú plné

Hodinky pojmú obmedzený počet ciferníkov, aplikácií a miniaplikácií. Keď sú plné, nový sa do nich nedostane. V aplikácii Connect IQ Store otvorte nainštalované ciferníky hodiniek, vymažte tie, ktoré už nenosíte, a synchronizujte. Kúpený ciferník môžete kedykoľvek nainštalovať znova bez toho, aby ste platili dvakrát.

## Ciferník sa nedá zmeniť

Ciferník, ktorý vyberiete na hodinkách, je ten, ktorý nosia. Ak sa vráti späť alebo sa zoznam nehýbe, reštartujte hodinky. Na dotykových hodinkách skontrolujte, či nie je zamknutý dotykový displej.

## Nastavenia sa neprejavia

Nastavenia ciferníka sa ukladajú v telefóne a do hodiniek idú pri ďalšej synchronizácii. Uložte ich v aplikácii Connect IQ Store, majte hodinky pri telefóne a synchronizujte. Ak sa stále neprejavia, prepnite na iný ciferník a späť, čím ciferník načíta nastavenia znova.

## Ciferník zamrzol alebo ukazuje symbol IQ

Ciferník, ktorý sa zastavil, alebo písmená IQ s výkričníkom tam, kde má byť ciferník, znamenajú, že ciferník narazil na chybu. Najprv reštartujte hodinky. Ak sa to zopakuje, pozrite v obchode, či je k ciferníku aktualizácia, a ak nie je, napíšte jeho vývojárovi cez kontakt na jeho stránke v obchode, ako vysvetľuje [[help#contact|stránka pomoci]]: čo nám nahlásite, opravíme.

## Údaj ukazuje --

Ciferník je vtedy poctivý, nie pokazený: ešte nemá nič pravdivé na ukázanie. Počasie sa objaví, keď hodinky dostanú predpoveď z telefónu; východ a západ slnka, keď budú vedieť, kde ste. [[help|Stránka pomoci]] vysvetľuje každý prípad a [[garmin-watch-face-icons-explained|čo znamená každá ikona]] zvyšok ciferníka.

## Skúšobná verzia hlási „Skúšobná doba skončila“

Bezplatná skúšobná verzia spustí celý ciferník na dva dni, potom sa zamkne a ukáže QR kód. Ak si ciferník chcete ponechať, kúpte ho v obchode alebo si tu zaobstarajte [[unlock|odomykací kód]].
""",
    },
    {
        "slug": "garmin-sunrise-sunset-watch-face",
        "date": "2026-12-11",
        "title": "Ciferníky Garmin s časom východu a západu slnka · Glean",
        "h1": "Ciferníky Garmin s východom a západom slnka",
        "description": "Ciferníky, ktoré ukazujú východ a západ slnka: ako čas na ľubovoľnom mieste, 24-hodinový "
                       "prstenec dňa, oblúk denného svetla, oblohu podľa slnka a zlatú hodinu pre fotografov.",
        "text": """
Vaše hodinky Garmin vedia, kedy slnko vychádza a zapadá tam, kde ste, a ciferník to môže ukázať: ako čas najbližšieho východu alebo západu slnka, ako svetlo celého dňa nakreslené okolo ciferníka alebo ako oblohu vo farbe danej hodiny. Nepotrebuje na to GPS: ciferník použije miesto, pre ktoré majú hodinky počasie, alebo miesto vašej poslednej aktivity.

## Svetlo celého dňa

[[dygn]] kreslí váš deň ako 24-hodinový prstenec s poludním hore: dnešné denné svetlo teplo rozsvietené od východu po západ slnka, slnko na mieste aktuálneho času a dole dnešný východ a západ slnka alebo zostávajúce denné svetlo. [[blackline]] má po spodnom okraji oblúk denného svetla, ktorý sa plní od východu po západ slnka, pod živým pásom kurzu.

[[cards:dygn,blackline]]

## Obloha, ktorá sleduje slnko

Na týchto krajinách vám samotná obloha povie, kde je slnko: svitanie, deň, súmrak a noc, vypočítané z vašej polohy, nikdy len z hodín.

- [[fjell]]: hora, ktorá sa plní snehom, ako sa hýbete.
- [[hav]]: zátoka, ktorej príliv je vašou Body Battery, s mesiacom nad vodou po zotmení.
- [[eng]], [[blom]] a [[lov]]: levanduľové pole, čerešňová vetvička a javorový konár.

[[cards:fjell,hav,eng]]

## Najbližší východ alebo západ slnka na ľubovoľnom mieste

Na každom ciferníku Glean s údajmi môže ktorékoľvek miesto ukazovať najbližší východ alebo západ slnka: ráno nadchádzajúci západ, po zotmení najbližší východ, označený slnkom na obzore. Vyberte ho v nastaveniach ciferníka: [[customize-garmin-watch-face|ako zmeniť, čo ukazuje ciferník]] vysvetľuje ako. [[siffra]] po západe slnka navyše prepne číslice na nočnú červenú, aby šetrila oči v tme.

## Zlatá a modrá hodina

Pre fotografov je tu [[ljus]], miniaplikácia pre samotné svetlo: odpočítavanie do zlatej a modrej hodiny v prehľade, dnešné svetlo okolo ciferníka a kompas k západu slnka.

[[cards:ljus,siffra]]

## Keď východ slnka ukazuje --

Ciferník ukazuje --, kým nevie, kde ste, namiesto toho, aby hádal. Nechajte hodinky prijať počasie cez Garmin Connect v telefóne alebo zaznamenajte aktivitu vonku s GPS a časy sa objavia. [[help|Stránka pomoci]] to vysvetľuje.
""",
    },
    {
        "slug": "garmin-watch-face-with-seconds",
        "date": "2026-12-11",
        "title": "Ciferníky Garmin so sekundami a sekundovou ručičkou · Glean",
        "h1": "Ciferníky Garmin so sekundami",
        "description": "Ciferníky so sekundami v číslach alebo s plynulou sekundovou ručičkou: prečo sa sekundy "
                       "na niektorých displejoch zastavia, keď spustíte ruku, a koľko stoja batérie.",
        "text": """
Veľa ciferníkov Connect IQ ukazuje len hodiny a minúty. Každý platený ciferník Glean vie ukázať sekundy a má nastavenie, ktorým ich vypnete. Či bežia ďalej, aj keď máte ruku dole, závisí od displeja vašich hodiniek.

## Sekundová ručička

Na týchto analógových ciferníkoch majú sekundy vlastnú ručičku:

- [[visare]]: štíhla sekundová ručička s okrúhlou protiváhou, ktorá tiká alebo plynie, na ciferníku s dvanástimi veľkými číslicami.
- [[frost]]: sekundová ručička s protiváhou v tvare snehovej vločky, tikajúca alebo plynúca, nad ciferníkom z ľadu.
- [[matare]]: sekundová ručička, ktorá tiká alebo plynie okolo minútovej stupnice, nad tromi prístrojovými ukazovateľmi.
- [[atelier]]: malá sekundová ručička plynúca na šiestej, vo vlastnom subciferníku, ako na spoločenských hodinkách.
- [[flyg]]: oranžová značka, ktorá obchádza okraj spolu so sekundami, na výškomere pilota.

[[cards:visare,frost,matare]]

## Sekundy v číslach

Digitálne ciferníky dávajú sekundy vedľa času alebo pod neho: [[kol]] vedľa obrovského bieleho času na tkanom karbóne, [[knut]] vedľa času s číslom týždňa a [[datum]] so živými sekundami pri dátume. [[artefact]] každú sekundu pulzuje neónovou dvojbodkou medzi svojimi digitrónmi.

[[cards:kol,knut,artefact]]

## Prečo sa sekundy zastavia, keď spustíte ruku

- Na displeji memory-in-pixel, ako má fēnix 7, fēnix Solar, Forerunner 255 alebo Instinct, bežia sekundy stále: Garmin dovolí ciferníku každú sekundu prekresliť malú časť displeja, v rámci prísneho energetického rozpočtu.
- Na displeji AMOLED, ako má Venu, vívoactive 5, Forerunner 165 alebo 970, fēnix 8 či epix, sú sekundy vidieť, kým je displej zapnutý. Always-on displej ich vynechá, aby šetril displej aj batériu.

## Koľko stoja sekundy

Na displeji memory-in-pixel veľmi málo, pretože ciferník prekresľuje iba malé pole sekúnd. Ak chcete z batérie vyžmýkať každú hodinu, vypnite ich v nastaveniach ciferníka: [[garmin-watch-face-battery-life|ciferníky a batéria vašich hodiniek Garmin]] uvádza ďalšie nastavenia, na ktorých záleží viac.

[[customize-garmin-watch-face|Ako zmeniť, čo ukazuje ciferník]] prechádza nastaveniami ciferníka a stránka [[analog|analógových ciferníkov]] ukazuje všetky ciferníky s ručičkami.
""",
    },
    {
        "slug": "garmin-running-watch-face",
        "date": "2026-12-11",
        "title": "Najlepšie ciferníky Garmin pre bežcov · Glean",
        "h1": "Ciferníky Garmin pre bežcov",
        "description": "Ciferníky na beh: čas zotavenia, VO2 max, tep, Body Battery a aktivita za týždeň na jednej "
                       "obrazovke a veľké číslice, ktoré prečítate aj v pohybe.",
        "text": """
Počas behu ukazujú hodinky obrazovky aktivity, nie ciferník. Ciferník je to, na čo sa pozeráte zvyšok dňa: či ste sa zotavili, ako ide týždeň, koľko energie vám zostáva na večerný tréning. Tieto ciferníky to dajú na jednu obrazovku.

## Údaje, na ktorých bežcovi záleží

Na každom ciferníku Glean s údajmi môže každé miesto ukazovať jeden z až dvadsiatich údajov. Pre bežca sú užitočné:

- Čas zotavenia: hodiny, kým budete znova pripravení na tvrdý tréning.
- VO2 max: miera vašej kondície podľa Garminu, na hodinkách, ktoré ju udávajú.
- Aktuálny tep a Body Battery a stres, aby ste vedeli, ako ste dnes pripravení.
- Skóre spánku, aby ste vedeli, aká bola noc.
- Minúty intenzity za tento týždeň, dnešná vzdialenosť a kroky.

Na súčasných hodinkách môže miesto Vzdialenosť ukazovať aj vzdialenosť nabehanú tento týždeň, počítanú od prvého dňa týždňa nastaveného v hodinkách. [[customize-garmin-watch-face|Ako zmeniť, čo ukazuje ciferník]] vysvetľuje ako a [[garmin-watch-face-icons-explained|čo znamená každá ikona]] obrázky vedľa údajov.

## Ciferníky postavené na vašich údajoch

[[lage]] dáva každému údaju okolo veľkého času verdikt, pred vaším tempom alebo za ním, nad grafom posledných hodín. [[kurva]] kreslí grafy tepu, Body Battery, stresu a tlaku za posledné hodiny, každý s najvyššou a najnižšou hodnotou. [[vecka]] kreslí váš týždeň ako sedem stĺpcov, každý deň oproti jeho cieľu, s dňami minulého týždňa, ktoré ešte len prídu, v obryse, takže vždy je čo prekonať.

[[cards:lage,kurva,vecka]]

## Čitateľné v pohybe

Pri rozklusávaní alebo ceste domov má ciferník čitateľný jedným pohľadom väčšiu cenu než hustý. [[tavla]] píše čas číslicami ako z dopravných značiek so štyrmi údajmi veľkým písmom; [[ruta]] kladie každý údaj na výraznú farebnú dlaždicu; [[ringar]] dáva tri prstence cieľov okolo veľkého, pokojného času.

[[cards:tavla,ruta,ringar]]

## Každý krok sa niekam počíta

[[one-more-step]] pripočítava vzdialenosť, ktorú vaše hodinky každý deň namerajú, k ceste okolo rovníka, 40 075 km, so slávnymi vzdialenosťami, ktoré cestou prejdete: počítajú sa do nej všetky vaše behy aj prechádzky.

Sprievodcovia pre [[garmin-forerunner-watch-faces|Forerunner]], [[garmin-forerunner-165-watch-faces|Forerunner 165]] a [[garmin-forerunner-970-watch-faces|Forerunner 970]] ukazujú, čo sa hodí ku každému displeju.
""",
    },
    {
        "slug": "garmin-analog-watch-face",
        "date": "2026-12-11",
        "title": "Najlepšie analógové ciferníky pre Garmin: klasické ručičky a dáta · Glean",
        "h1": "Analógové ciferníky pre Garmin",
        "description": "Analógové ciferníky Connect IQ so skutočnými ručičkami: spoločenské hodinky, čitateľný ciferník, "
                       "prístrojová doska, výškomer pilota a ďalšie, s vašimi údajmi okolo.",
        "text": """
Analógový ciferník prečítate jedným pohľadom, z uhla ručičiek, skôr než prečítate jedinú číslicu. Tieto ciferníky sú nakreslené ako skutočné ciferníky hodiniek, každý s vlastným charakterom, a vaše údaje majú poruke okolo ručičiek.

## Klasické a elegantné

[[atelier]] je ciferník spoločenských hodiniek pre smart hodinky: slnečné gilošovanie, leštené ručičky dauphine, okienko dňa a dátumu a tri subciferníky, s vaším menom alebo iniciálami pod dvanástkou. [[parla]] je šperk: perleťový ciferník, ručičky farby ružového zlata a brúsený kameň pri každej hodine. [[frost]] je zimný ciferník z ľadu s kryštálovými indexmi a snehovou vločkou v strede, ktorá rastie s vašimi krokmi.

[[cards:atelier,parla,frost]]

## Dobre čitateľné

[[visare]] má dvanásť veľkých číslic a dve ručičky, ktoré si nepomýlite: krátku, širokú bielu hodinovú a dlhú minútovú vo farbe. Je urobený na čítanie bez okuliarov.

## Prístroje

[[matare]] je prístrojová doska: tri ukazovatele so stupnicami a ručičkami, štyri údaje v rohoch a ručičky v obryse, čitateľné nad všetkým. [[flyg]] je výškomer pilota so širokými bielymi ručičkami a vašou výškou v okienkach; má bezplatnú skúšobnú verziu. [[dack]] je pretekárske koleso z boku, ktorého pneumatika sa plní vašimi krokmi.

[[cards:matare,flyg,dack]]

## S príbehom

[[natt]] je gotický ciferník s mesiacom v skutočnej fáze v okienku na šiestej. [[skold]] je okrúhly vikingský štít, ktorého 24 rún sa rozsvecuje jedna po druhej, ako sa vaše kroky blížia k cieľu.

[[cards:natt,skold,visare]]

## Sekundy a always-on ciferník

Väčšina týchto ciferníkov má sekundovú ručičku, tikajúcu alebo plynúcu, alebo vypnutú: [[garmin-watch-face-with-seconds|ciferníky so sekundami]] vysvetľujú, kedy beží. Na hodinkách s AMOLED v pokoji si každý ponechá úsporný ciferník s ručičkami v obryse; [[atelier]] rozsvieti len 1 % displeja.

Stránka [[analog|analógových ciferníkov]] ich ukazuje všetky spolu.
""",
    },
    {
        "slug": "minimalist-garmin-watch-face",
        "date": "2026-12-11",
        "title": "Jednoduché, minimalistické ciferníky pre Garmin · Glean",
        "h1": "Jednoduché, minimalistické ciferníky pre Garmin",
        "description": "Čisté ciferníky Connect IQ bez ničoho zbytočného: švajčiarska mriežka, veľké číslice, horizont "
                       "planéty, tri pokojné prstence a ako zjednodušiť každý ciferník.",
        "text": """
Minimalistický ciferník ukazuje najprv čas a všetko ostatné nechá v tichosti. Tieto sú nakreslené práve tak: každý s jedným silným nápadom, s množstvom čiernej a s údajmi len tam, kde o ne požiadate.

## Čas a len málo ďalšieho

[[stor]] kladie hodiny nad minúty číslicami takými vysokými, aké vaše hodinky dovolia. [[klar]] tiež kladie čas do dvoch riadkov, taký veľký, aký displej dovolí, s údajom na každej strane. [[siffra]] robí číslice také veľké, aké sa zmestia na okrúhly displej, s ukazovateľom na každej strane; má bezplatnú skúšobnú verziu.

[[cards:stor,klar,siffra]]

## Dizajn, ktorý si všimnete

[[gitter]] je medzinárodný typografický štýl na zápästí: šesťstĺpcová mriežka, tučné hodiny nad minútami vo vašej akcentovej farbe, tri údaje v bunkách mriežky. [[horisont]] má tmavú planétu vychádzajúcu cez ciferník, ktorej horizont je tenká čiara svetla, čo rastie s vašimi krokmi, v čiernej a bielej alebo v jednom zo štyroch odtieňov. [[ringar]] dáva tri pokojné prstence cieľov okolo veľkého času.

[[cards:gitter,horisont,ringar]]

## Tichý ako papier

Bezplatný [[vila]] sa číta ako čítačka kníh: veľký pätkový čas nad gravírovanými presýpacími hodinami, ktorých piesok sa sype, ako chodíte.

[[cards:vila]]

## Zjednodušte ktorýkoľvek ciferník

Každý ciferník Glean vám v nastaveniach dovolí vypnúť údaje, jeden po druhom, a skryť sekundy. Menej vecí sa číta rýchlejšie a minie trochu menej batérie: [[customize-garmin-watch-face|ako zmeniť, čo ukazuje ciferník]] vysvetľuje ako. Stránka [[simple|jednoduchých ciferníkov]] ich ukazuje všetky spolu a [[easy-to-read-garmin-watch-face|dobre čitateľné ciferníky]] tie, ktoré sú urobené na čítanie bez okuliarov.
""",
    },
    {
        "slug": "garmin-christmas-tree-watch-face",
        "date": "2026-12-11",
        "updated": "2026-12-19",
        "title": "Vianočný stromček na hodinkách Garmin: ako ho tam dostať · Glean",
        "h1": "Ako dostať vianočný stromček do hodiniek Garmin",
        "description": "Vianočný stromček na vašom Garmine za dve minúty: ciferník, ktorého stromček zdobíte chôdzou, "
                       "svetielko po svetielku, s hviezdou pri cieli a odpočítavaním do Vianoc.",
        "text": """
Vianočný stromček na Garmine je ciferník: nainštalujete ho z telefónu a hodinky ho nosia, kým si nevyberiete iný. Tento robí viac, než že len stojí: stromček si ozdobíte sami, každým krokom.

## Krok za krokom

1. V telefóne otvorte aplikáciu Connect IQ Store a skontrolujte, že sú hore vybraté vaše hodinky.
2. Vyhľadajte Gran alebo tu otvorte [[gran]] a zvoľte tlačidlo obchodu.
3. Zvoľte Inštalovať. Gran zaplatíte raz, cez Garmin; počas synchronizácie držte hodinky pri telefóne.
4. Na hodinkách podržte tlačidlo Menu, zvoľte Ciferník a vyberte Gran. Na dotykovom Venu alebo vívoactive namiesto toho podržte prst na samotnom ciferníku.

[[cards:gran]]

## Ozdobte stromček, keď sa hýbete

[[gran]] je smrek v zasneženej noci s 24 svetielkami na vetvách. Ráno sú zhasnuté a rozsvecujú sa jedno po druhom, ako pribúdajú kroky; hviezda na špičke sa rozsvieti, keď dosiahnete denný cieľ. Choďte viac a stromček je celý ozdobený; oddychujte a počká na vás. V nastaveniach môžu svetielka namiesto krokov sledovať Body Battery, minúty intenzívnej aktivity alebo poschodia.

## Dni do Vianoc pod stromčekom

Gran počíta pod stromčekom, vedľa darčekov, dni do prvého sviatku vianočného. Môže odpočítavať aj do Štedrého dňa alebo Silvestra, alebo nechať odpočítavanie vypnuté, a jeho štyri údaje ukazujú tep, počasie, Body Battery a ďalšie.

## Podľa vás

- Päť motívov: Midnight, Snowfall, Nordic, Gold a Candy
- Svetielka farebné, teplé biele, zlaté alebo modré
- Padajúci sneh slabý, hustý alebo žiadny, a sneh na vetvách alebo nie
- 12 alebo 24 hodín, sekundy a dátum zapnuté alebo nie

## Obrovský stromček alebo stromček v snežnej guli

[[julnatt]] kladie veľké, dobre čitateľné číslice nad obrovský rozsvietený stromček na zasneženom námestí. [[glob]] uzatvára do snežnej gule chalúpku, jej vianočný stromček a Santove sane a má bezplatnú skúšobnú verziu: nainštalujte ju a celý ciferník beží dva dni, kým sa rozhodnete. Ak si ho chcete nechať, kúpte ho v obchode alebo si tu vezmite [[unlock|kód na odomknutie]].

[[cards:julnatt,glob]]

## Keď sa stromček neukáže

Ciferník, ktorý zostane vo fronte alebo sa na hodinkách nikdy neobjaví, sa k nim ešte nedostal: [[garmin-watch-face-not-showing|ciferník, ktorý sa nenainštaluje alebo neukáže]] prechádza riešeniami a [[install-garmin-watch-face|ako nainštalovať ciferník]] každým krokom.

## Viac na sviatky

Santove sane na pozadí mesiaca, samotný Santa Claus, rodina snehuliakov a vianočný sveter, ktorý sa sám pletie, keď chodíte: stránka [[christmas|vianočných ciferníkov]] ich ukazuje všetky.
""",
    },
    {
        "slug": "garmin-new-year-countdown-watch-face",
        "date": "2026-12-19",
        "title": "Ciferníky Garmin s odpočítavaním do Nového roka: ohňostroj, šampanské, polnoc · Glean",
        "h1": "Ciferníky Garmin s odpočítavaním do Nového roka",
        "description": "Odpočítavajte na Garmine do Nového roka: ohňostroj, ktorý sa rozsvecuje s vašimi krokmi, veža zo "
                       "šampanského, hodiny s rímskymi číslicami na polnoc a ciferník pre vaše predsavzatie.",
        "text": """
Na Silvestra odpočítavajú hodinky za vás: celý december dni do Nového roka a na väčšine týchto ciferníkov v posledný deň hodiny a minúty a potom posledné sekundy do polnoci. Fungujú na okrúhlych hodinkách Garmin, od fēnixu a Forerunneru po Venu a vívoactive.

## Ohňostroj z vašich údajov

[[salva]] odpáli tri ohňostroje nad nočným mestom a každý je ukazovateľom: jeho lúče sa rozsvecujú jeden po druhom, ako stúpajú kroky, Body Battery alebo tep, a pri cieli rozkvitne druhým prstencom iskier. Odpočítavanie stojí na strechách, pod veľkým, výrazným časom.

[[nyar]] kladie veľké, dobre čitateľné číslice pod silvestrovský ohňostroj nad zasneženým starým mestom, s dňami do Nového roka, údajom podľa výberu a lištou cieľa.

[[cards:salva,nyar]]

## Šampanské o polnoci

[[bubbel]] je art deco v zlatej na čiernej: veža z pohárov šampanského, ktorá sa s vašimi krokmi plní pohár po pohári, štyri údaje, elegantný čas a odpočítavanie do Nového roka vedľa fľaše bubliniek.

## Hodinová veža o dvanástej

[[tolv]] je klasický analógový ciferník na polnoc: rímske číslice so zlatou XII, zlaté ručičky, malý ciferník odpočítavajúci do Nového roka a konfety padajúce cez ciferník od desať minút pred polnocou do jednej v noci.

[[cards:bubbel,tolv]]

## Prskavka, ktorá horí s vaším dňom

[[bloss]] ohýba pozdĺž okraja prskavku, ktorá dohára, ako plynie deň, pod žiarivým neónovým časom, s tromi poľami na odpočítavanie, tep a kroky.

## Dodržte predsavzatie

[[lofte]] rozkladá celý rok ako hodiny: dvanásť mesačných kalendárov, v ktorých sa rozsvieti každý deň, keď dosiahnete cieľ, s vašou sériou a splnenými dňami v strede. Ako predsavzatie zvoľte kroky, poschodia alebo minúty intenzívnej aktivity. Do polnoci odpočítava do Nového roka; 1. januára sa začína nový rok.

[[cards:bloss,lofte]]

## Po polnoci

Na Nový rok ukazujú Salva, Bubbel, Tolv a Bloss číslice nového roka. Ak radšej chcete vidieť niečo iné, miesto odpočítavania celý rok prijme ktorýkoľvek z ich ďalších údajov. Z [[christmas|vianočných ciferníkov]] môžu do Silvestra odpočítavať aj [[gran]], [[tomte]] a [[snemand]].

## Ako ho nainštalovať

V telefóne otvorte aplikáciu Connect IQ Store s vybratými hodinkami, vyhľadajte ciferník podľa názvu alebo ho otvorte z jeho stránky tu a zvoľte Inštalovať. [[install-garmin-watch-face|Ako nainštalovať ciferník]] prechádza každým krokom.
""",
    },
    {
        "slug": "chinese-new-year-garmin-watch-face",
        "date": "2026-12-19",
        "title": "Ciferník na čínsky Nový rok pre Garmin: odpočítavanie do lunárneho Nového roka 2027 · Glean",
        "h1": "Ciferník na čínsky Nový rok pre Garmin",
        "description": "Odpočítavajte na Garmine do lunárneho Nového roka 6. februára 2027, roku Kozy, pod červenými "
                       "lampiónmi, s veľkými číslicami, vašimi údajmi a lištou cieľa.",
        "text": """
Lunárny Nový rok 2027 pripadá na sobotu 6. februára, prvý deň roku Kozy. [[varfest]] k nemu odpočítava na vašom Garmine, pod červenými lampiónmi nad starou uličkou v noci.

[[cards:varfest]]

## Odpočítavanie

Malý lampión a zostávajúce dni stoja vedľa času. Počas sviatkov, od Nového roka po Sviatok lampiónov na pätnásty deň, svieti lampión sám; potom ciferník odpočítava do ďalšieho roka, s dátumami zabudovanými až do roku 2038, takže je pripravený na každý Sviatok jari.

## Čas, ktorý sa dá prečítať

Čas stojí na jednom riadku, takom širokom, ako dovolí okrúhly displej: hodiny bielou, minúty vo farbe motívu, každá číslica obrysovaná, aby zostala ostrá na lampiónoch. Dátum je v jazyku hodiniek, sekundy vedľa času a batéria hore.

## Vaše údaje

- Dva údaje: odpočítavanie, tep, počasie, kroky, Body Battery, skóre spánku a ďalšie, z dvadsiatich zdrojov
- Lišta cieľa pre kroky, poschodia, minúty intenzívnej aktivity, Body Battery, batériu alebo stres
- Štyri motívy, Gold, Red, Jade a Blossom, alebo obrázok vypnutý pre jednoduchý čierny ciferník
- 12 alebo 24 hodín, °C alebo °F

## Ako ho nainštalovať

V telefóne otvorte aplikáciu Connect IQ Store s vybratými hodinkami, vyhľadajte Varfest alebo ho otvorte z jeho stránky tu a zvoľte Inštalovať. [[install-garmin-watch-face|Ako nainštalovať ciferník]] prechádza každým krokom.

## Ďalšie sviatočné ciferníky

[[christmas|Vianočné ciferníky]] odpočítavajú do Vianoc a [[garmin-new-year-countdown-watch-face|ciferníky s odpočítavaním do Nového roka]] do polnoci 31. decembra.
""",
    },
]
