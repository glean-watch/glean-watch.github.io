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
        "title": "Ciferníky pre Garmin Forerunner 265, 965, 570 a 970 · Glean",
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
]
