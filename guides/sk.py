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
]
