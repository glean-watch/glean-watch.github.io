"""The guides in Czech: guides/en.py's, translated; the syntax is there."""

GUIDES = [
    {
        "slug": "install-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Jak nainstalovat ciferník do hodinek Garmin · Glean",
        "h1": "Jak nainstalovat ciferník do hodinek Garmin",
        "description": "Nainstalujte ciferník Connect IQ z telefonu za minutu, přepínejte ciferníky na hodinkách, "
                       "měňte jejich nastavení a odstraňte ty, které už nenosíte.",
        "text": """
Každé hodinky Garmin s Connect IQ mohou nosit ciferník, který nevyrobil Garmin: fēnix, epix, Forerunner, Venu, vívoactive, Instinct, Enduro, MARQ a další. Instaluje se z telefonu přes aplikaci Connect IQ Store od Garminu a hodinky si ho pak ponechají.

## Nainstalujte ciferník z telefonu

1. Nainstalujte aplikaci Connect IQ Store z App Store nebo Google Play a přihlaste se svým účtem Garmin: tím samým, který používá Garmin Connect.
2. Zkontrolujte, že jsou nahoře v aplikaci vybrané vaše hodinky. Máte-li více zařízení Garmin, obchod ukazuje jen ciferníky, které běží na vybraném.
3. Najděte ciferník podle názvu ve vyhledávání obchodu, nebo z jeho stránky tady: stránka každého ciferníku má tlačítko, které ho otevře v obchodě.
4. Zvolte Instalovat. Placený ciferník nejdřív požádá o platbu, jednorázovou, přes Garmin.
5. Během synchronizace mějte hodinky u telefonu. Ciferník se na hodinkách objeví, jakmile stahování skončí.

## Přepínejte ciferníky na hodinkách

Na ciferníku podržte tlačítko Menu a zvolte nabídku ciferníku hodinek; na dotykových Venu nebo vívoactive můžete také podržet prst na samotném ciferníku. Projděte nainstalované ciferníky a jeden vyberte. Ciferníky Garminu v seznamu zůstávají, takže se vždy můžete vrátit.

## Změňte, co ciferník ukazuje

Nastavení ciferníku se mění v telefonu, ne na hodinkách. V aplikaci Connect IQ Store otevřete nainstalované ciferníky svých hodinek, zvolte ciferník a pak Nastavení. Uložte a hodinky změnu převezmou při příští synchronizaci. [[customize-garmin-watch-face|Jak změnit, co ukazuje ciferník]] prochází, co si můžete vybrat.

## Odstraňte ciferník

Ve stejném seznamu nainstalovaných ciferníků v aplikaci zvolte ciferník a smažte ho. Hodinky mají místo jen pro omezený počet ciferníků a aplikací, a tak se vyplatí odstranit ty, které už nenosíte. Koupený ciferník můžete kdykoli nainstalovat znovu, aniž byste platili dvakrát.

## Vyzkoušejte, než zaplatíte

[[siffra]], [[kol]], [[gitter]], [[flyg]] a [[glob]] mají v obchodě každý bezplatnou zkušební verzi: nainstalujte ji jako jakýkoli jiný ciferník a celý ciferník běží dva dny, než se rozhodnete. Chcete-li si ho ponechat, kupte ciferník v obchodě, nebo tady [[unlock|odemykací kód]].

[[cards:siffra,kol,glob]]

## Když něco ukazuje --

Ciferník ukazuje -- tam, kde ještě nemá nic pravdivého k ukázání: počasí, dokud hodinky nedostanou předpověď přes Garmin Connect v telefonu, východ a západ slunce, dokud hodinky nevědí, kde jste. [[help|Stránka nápovědy]] (v angličtině) vysvětluje každý případ.
""",
    },
    {
        "slug": "customize-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Jak změnit, co ukazuje ciferník Garmin · Glean",
        "h1": "Jak změnit, co ukazuje ciferník hodinek Garmin",
        "description": "Vyberte údaje, barvy a formát času ciferníku Connect IQ: tep, Body Battery, počasí, východ "
                       "slunce, 12 nebo 24 hodin a nastavení, která stojí za to znát.",
        "text": """
Většina ciferníků Connect IQ nechává volbu na vás: které údaje kde jsou, jaké barvy, zda jsou vidět sekundy. Garmin tyto volby uchovává v telefonu, aby samotný ciferník zůstal jednoduchý.

## Kde jsou nastavení

1. Otevřete v telefonu aplikaci Connect IQ Store, s vašimi hodinkami vybranými nahoře.
2. Otevřete nainstalované ciferníky hodinek a zvolte ciferník.
3. Zvolte Nastavení, změňte, co chcete, a uložte.
4. Mějte hodinky u telefonu: změnu převezmou při příští synchronizaci.

## Co si můžete vybrat

Na ciferníku Glean může každé místo pro údaj ukazovat jeden z až dvaceti zdrojů, nebo zůstat prázdné:

- Tep, kroky, kalorie, vzdálenost, patra a minuty intenzity
- Body Battery, stres, dýchání a Pulse Ox
- Počasí s nejvyšší a nejnižší teplotou dne, východ a západ slunce
- Barometrický tlak a nadmořská výška
- Doba zotavení a na novějších hodinkách VO2 max a skóre spánku
- Upozornění a baterie hodinek

Ukazatele, prstence a oblouky berou zdroj s cílem nebo plnou stupnicí: kroky, Body Battery, stres, patra, minuty intenzity nebo baterii.

## Barvy, čas a sekundy

Většina ciferníků má témata nebo barevné varianty na výběr. Placené ciferníky, které píšou čas číslicemi, se řídí 12- nebo 24hodinovým nastavením hodinek, nebo tím, které zvolíte; placené ciferníky ukazují teplotu v °C nebo °F podle hodinek, nebo podle vaší volby; a každý placený ciferník má nastavení Sekundy, ve výchozím stavu zapnuté.

## Podržte údaj a otevřete ho

Na hodinkách s dotykovým displejem a aktuálním firmwarem podržte prst na údaji placeného ciferníku Glean: hodinky otevřou vlastní přehled toho údaje, ten, ke kterému byste se dostali posouváním, se všemi podrobnostmi. Podržte datum a otevře se kalendář.

## Ciferníky s největším výběrem

[[datum]] má šest údajů a dva ukazatele na lunetě; [[lage]] šest, z nichž každý řekne, zda jste v plánu, nad grafem posledních hodin; [[knut]] šest se dvěma ukazateli cíle; a [[ruta]] pět, na výrazných barevných dlaždicích. Všechny [[data|naše datové ciferníky]] fungují stejně.

[[cards:datum,lage,ruta]]
""",
    },
    {
        "slug": "garmin-instinct-watch-faces",
        "date": "2026-12-07",
        "title": "Ciferníky pro Garmin Instinct 3, Instinct E a Instinct 2 · Glean",
        "h1": "Ciferníky pro hodinky Garmin Instinct",
        "description": "Ciferníky Connect IQ vytvořené pro černobílý displej Instinctu a jeho kulaté okénko: které "
                       "běží na Instinct 3 Solar, Instinct E a Instinct 2 a jak je vyzkoušet zdarma.",
        "text": """
Displej Instinctu se nepodobá žádnému jinému od Garminu: černobílý, ve tvaru seříznutého osmiúhelníku, s malým kulatým okénkem vpravo nahoře. Ciferník pro kulaté barevné displeje se do něj nevejde, proto na Instinctu běží tak málo ciferníků Connect IQ. [[kol]], [[gitter]] a [[flyg]] byly nakresleny pro něj: každý rozvrhne svůj ciferník kolem okénka a využije ho a každý má verzi světlou na černé i tmavou na světlé.

[[cards:kol,gitter,flyg]]

## Kol: velký čas a vaše údaje

[[kol]] je taktický ciferník: pás karbonového kepru, čas tak velký, jak panel dovolí, se sekundami, pruh kroků a tři údaje s popisky. Kulaté okénko nese tep na prstenci, vedle něj datum a pruh Body Battery.

## Gitter: švýcarská mřížka

[[gitter]] klade hodiny nad minuty velmi tučným groteskem, minuty vyříznuté z černého bloku, sekundy z kulatého okénka a tři údaje v buňkách mřížky.

## Flyg: výškoměr pilota

[[flyg]] staví vedle okénka letecký výškoměr se širokými ručičkami hodin a minut a z okénka dělá buben výšky: vaše nadmořská výška, odečtená jako v kokpitu.

## Které Instincty

- Instinct 3 Solar 45 mm a 50 mm, Instinct E 40 mm a 45 mm: obchod Garminu prodává všechny tři ciferníky i jejich bezplatné zkušební verze.
- Instinct 2, Instinct 2S, Instinct 2X Solar a Descent G1: Garmin na ně placené ciferníky neprodává, takže cesta vede přes bezplatnou zkušební verzi. Nainstalujte ji z obchodu, a až uplynou její dva dny, [[unlock|odemykací kód]] z tohoto webu ji nechá na hodinkách natrvalo.

Instinct Crossover, po jehož displeji přejíždějí skutečné ručičky, a barevný Instinct 3 AMOLED zatím v seznamu nejsou.

## I na kulatých hodinkách

Všechny tři ciferníky běží i na kulatých barevných hodinkách Garmin, od fēnixu a Forerunneru po Venu, takže ciferník může jít s vámi i na další hodinky. [[instinct|Stránka Instinct]] je ukazuje pohromadě a [[install-garmin-watch-face|jak nainstalovat ciferník]] provede jednotlivými kroky.
""",
    },
    {
        "slug": "garmin-fenix-8-watch-faces",
        "date": "2026-12-07",
        "title": "Ciferníky pro Garmin fēnix 8: AMOLED, Solar a Pro · Glean",
        "h1": "Ciferníky pro hodinky Garmin fēnix 8",
        "description": "Ciferníky Connect IQ pro každý fēnix 8: co se hodí k AMOLED, k displeji memory-in-pixel verze "
                       "Solar a k Pro, a co na něm ciferník dokáže, co starší hodinky nedokážou.",
        "text": """
Každý ciferník Glean běží na každém fēnixu 8: AMOLED 43, 47 a 51 mm, Solar 47 a 51 mm a fēnix 8 Pro včetně MicroLED, spolu s tactix 8 a quatix 8, které mají stejné displeje. Který ciferník se hodí k vašim, záleží především na displeji.

## Na AMOLED

AMOLED ukazuje hlubokou černou a celou škálu barev, takže ciferníky postavené na obrázku na něm vypadají nejlépe: polární záře [[norrsken]], žhnoucí fraktálový strom [[gren]], vánoční strom [[julnatt]] na zasněženém náměstí. Když hodinky odpočívají, režim stále zapnutého displeje vynechá obrázek a ponechá úspornou, ztlumenou verzi ciferníku, aby displej spotřeboval málo.

[[cards:norrsken,gren,julnatt]]

## Na Solar

Displej memory-in-pixel verze Solar je stále zapnutý, nejlépe se čte na přímém slunci a má 64 barev. Hodí se k němu ciferníky s velkými číslicemi a jasným kontrastem: [[klar]] tam kreslí tmavý čas na světlém podkladu, [[stor]] má téma Paper a [[siffra]] klade hodiny nad minuty tak velké, jak displej dovolí. Na tomto displeji sekundy tikají dál, i když hodinky odpočívají.

[[cards:klar,stor,siffra]]

## Co přidává fēnix 8

- Dotyk: podržte údaj na placeném ciferníku Glean a hodinky otevřou jeho vlastní přehled; podržte datum pro kalendář.
- VO2 max a skóre spánku, údaje, které starší hodinky ciferníku dát neumějí.
- Paměť na vygenerovaný obrázek za ciferníkem, proto naše ciferníky s obrázkem běží jen na novějších hodinkách.

## Data na stezku

fēnix jsou hodinky na dlouhé dny venku a datový ciferník dá všechno, co kontrolujete, na jeden displej: [[karta]] klade sedm údajů na tmavou topografickou mapu, [[knut]] šest se dvěma ukazateli cíle a [[lage]] šest, z nichž každý řekne, zda jste před plánem, nebo za ním, s grafem posledních hodin. [[flyg]] odečítá vaši výšku jako výškoměr pilota.

[[cards:karta,knut,lage]]

Stránka každého ciferníku uvádí hodinky, na kterých běží, a [[install-garmin-watch-face|jak nainstalovat ciferník]] provede jednotlivými kroky.
""",
    },
    {
        "slug": "body-battery-watch-face",
        "date": "2026-12-07",
        "title": "Ciferníky Garmin, které ukazují Body Battery · Glean",
        "h1": "Ciferníky Garmin, které ukazují Body Battery",
        "description": "Ciferníky, které ukazují vaši Body Battery: jako číslo, ukazatel, graf posledních hodin nebo "
                       "obrázek, který se s ní mění, od padajícího listí po odliv.",
        "text": """
Body Battery je odhad Garminu, kolik energie máte v záloze, od 0 do 100: nabíjí se, když spíte a odpočíváte, a vybíjí se aktivitou a stresem. Ciferníky Garminu ji schovávají do malého pole, pokud ji vůbec ukazují. Tyto ciferníky ji dávají tam, kde ji vidíte jedním pohledem.

## Obrázek, který je vaší Body Battery

Na těchto cifernících vám sám obrázek řekne, kolik vám zbývá:

- [[lov]]: odpočatí máte na větvi všech osmnáct listů v červené, oranžové a zlaté; jak den spotřebovává vaši energii, opadávají a snášejí se na kopec pod ní.
- [[blom]]: po dobré noci je každý květ třešně otevřený a zavírají se jeden po druhém.
- [[eng]]: levandulové pole v květu až k obzoru, které se vrací do poupat.
- [[hav]]: ráno sahá příliv k úpatí duny a během dne voda ustupuje.
- [[fjaril]]: vitrážový motýl, jehož sklíčka tmavnou od špiček křídel. Je zdarma.

[[cards:lov,hav,fjaril]]

## Graf posledních hodin

[[kurva]] kreslí Body Battery vedle tepu, stresu, tlaku nebo výšky, až dvanáct hodin zpátky, s nejvyšší a nejnižší hodnotou období. [[lage]] kreslí pod časem graf posledních 4, 12 nebo 24 hodin a [[logg]] jí dává vlastní řádek s pruhem deseti buněk.

## Ukazatel nebo prstenec

[[kol]] začíná s Body Battery na jednom ze dvou oblouků po obvodu, [[datum]] ji může dát na ukazatel na lunetě a [[ringar]] na jeden ze tří prstenců cíle.

[[cards:kurva,kol,ringar]]

## Jakékoli místo, na každém ciferníku

Na každém ciferníku Glean s údaji může kterékoli místo ukazovat Body Battery: vyberte ji v nastavení ciferníku v aplikaci Connect IQ Store. [[customize-garmin-watch-face|Jak změnit, co ukazuje ciferník]] vysvětluje jak. Ciferník ji ukazuje na všech hodinkách, které měří Body Battery.
""",
    },
    {
        "slug": "garmin-forerunner-watch-faces",
        "date": "2026-12-07",
        "title": "Ciferníky pro Garmin Forerunner 265, 965, 570 a 970 · Glean",
        "h1": "Ciferníky pro Garmin Forerunner",
        "description": "Ciferníky Connect IQ pro každý Forerunner: co se hodí k AMOLED na 165, 265, 570, 965 a 970, "
                       "k 255 a 955 na ostrém slunci a které běží na starších 245 a 945.",
        "text": """
Forerunner jsou hodinky na trénink a jejich ciferník je to, na co se díváte mezi běhy: čas, vaše regenerace, kolik energie dni ještě zbývá. Každý ciferník Glean běží na Forerunnerech 70, 165, 170, 255, 265, 570, 955, 965 a 970, v každé velikosti a edici Music. Který se hodí k vašim, záleží především na displeji.

## Na Forerunnerech s AMOLED

Forerunnery 70, 165, 170, 265, 570, 965 a 970 mají displej AMOLED: hlubokou černou a plnou škálu barev, takže ciferníky postavené na obrazu na nich vypadají nejlépe. [[norrsken]] dává čas nad polární záři, [[gren]] vedle fraktálového stromu ze žhnoucího světla, [[dyning]] vedle lámající se vlny. Když hodinky odpočívají, always-on vynechá obraz a ponechá úspornou, ztlumenou verzi ciferníku.

[[cards:norrsken,gren,dyning]]

## Na 255 a 955

Forerunnery 255 a 955 mají displej memory-in-pixel: stále zapnutý, nejčitelnější na ostrém slunci, s 64 barvami. Hodí se k němu ciferníky s velkými číslicemi a jasným kontrastem: [[klar]] na něm kreslí tmavý čas na světlém pozadí, [[stor]] má motiv Papír a [[tavla]] dává pod čas čtyři údaje velkým písmem. Na tomto displeji sekundy běží dál, i když hodinky odpočívají.

[[cards:klar,stor,tavla]]

## Údaje na tréninkové dny

Datový ciferník shrne na jednu obrazovku, co běžec kontroluje. [[lage]] dává čtrnáct údajů kolem velkého času a každý vám řekne, jestli jste před svým tempem, nebo za ním. [[kurva]] kreslí grafy posledních hodin vašeho tepu, Body Battery a stresu. [[ruta]] klade každý údaj na výraznou barevnou dlaždici, čitelnou na nataženou ruku. Na každém z nich může místo ukazovat váš čas regenerace a na novějších Forerunnerech i VO2 max a skóre spánku.

[[cards:lage,kurva,ruta]]

## Co přidávají novější Forerunnery

- Dotyk: na Forerunneru s dotykovým displejem podržte údaj na placeném ciferníku Glean a hodinky pro něj otevřou svůj vlastní přehled; podržte datum pro kalendář.
- VO2 max a skóre spánku, údaje, které starší hodinky ciferníku nedají.
- Paměť na vygenerovaný obraz za ciferníkem, a proto naše ciferníky s obrazem potřebují novější hodinky.

## Forerunner 245, 645, 745 a 945

Garmin pro tyto hodinky neprodává placené ciferníky, takže naše placené pro ně v obchodě nejsou. Ty zdarma ano: [[vila]], [[fjaril]] a [[lykt]]. A také bezplatné zkušební edice ciferníků [[siffra]], [[kol]], [[gitter]] a [[flyg]]: nainstalujte jednu z obchodu a až uplynou její dva dny, [[unlock|odemykací kód]] z tohoto webu ji nechá na vašich hodinkách natrvalo.

[[cards:siffra,kol,vila]]

Stránka každého ciferníku uvádí hodinky, na kterých běží, a [[install-garmin-watch-face|jak nainstalovat ciferník]] vás provede kroky.
""",
    },
    {
        "slug": "garmin-weather-watch-face",
        "date": "2026-12-07",
        "title": "Ciferníky Garmin s počasím a předpovědí · Glean",
        "h1": "Ciferníky Garmin s počasím",
        "description": "Ciferníky, které ukazují počasí: teplotu, nejvyšší a nejnižší teplotu dne, předpověď nakreslenou "
                       "jako krajinu, východ a západ slunce, a proč ciferník někdy ukazuje --.",
        "text": """
Hodinky Garmin dostávají počasí z telefonu: Garmin Connect stáhne předpověď pro místo, kde jste, a při synchronizaci ji předá hodinkám. Ciferník z ní může ukázat cokoli, od teploty teď po příštích dvanáct hodin.

## Předpověď jako obraz

V [[prognos]] je krajina předpovědí: kopec, jehož hřeben je teplota na příštích dvanáct hodin, nejteplejší hodina nejvýš, s čárkami deště nad hodinami, kdy asi bude pršet, a pod ním teplota za tři, šest a devět hodin. [[dygn]] kreslí váš den jako 24hodinový prstenec osvětlený od východu do západu slunce, pod oblohou v barvě dané hodiny, s počasím a nejvyšší a nejnižší teplotou dne. [[karta]] dává osm údajů na tmavé topografické mapě, mezi nimi počasí.

[[cards:prognos,dygn,karta]]

## Počasí na vlastním místě

Některé ciferníky mají pro počasí stálé místo vedle času. [[klar]] ho ukazuje pod svým obrovským časem ve dvou řádcích, vedle data; [[tavla]] začíná s ním na jedné ze svých čtyř velkých dlaždic; [[dag]] ho ukazuje pod dnem v týdnu.

[[cards:klar,tavla,dag]]

## Na kterémkoli místě

Na každém ciferníku Glean s údaji může místo ukazovat:

- Počasí: teplotu teď, s ikonou oblohy
- Předpovídanou nejvyšší a nejnižší teplotu dne, jako 19°/9°
- Nejbližší východ nebo západ slunce

Vyberte je v nastavení ciferníku; [[customize-garmin-watch-face|Jak změnit, co ukazuje ciferník]] vysvětluje jak. Teploty se řídí jednotkou vašich hodinek a placené ciferníky vám dovolí zvolit °C nebo °F jen pro ciferník.

## Obloha, která sleduje slunce

Na [[fjell]], [[hav]], [[eng]], [[blom]] a [[lov]] říká denní dobu samotná obloha: přechází od svítání přes den a soumrak do noci podle toho, kde slunce opravdu je, spočítaného z vaší polohy.

[[cards:fjell,hav,eng]]

## Když počasí ukazuje --

Ciferník ukazuje -- tam, kde nemá nic pravdivého k ukázání, nikdy nehádá. Počasí se objeví, jakmile hodinky dostanou předpověď: mějte telefon připojený a Garmin Connect spuštěný a zkontrolujte, zda ho ukazuje vlastní přehled počasí na hodinkách. Východ a západ slunce potřebují vědět, kde jste, z místa počasí nebo z vaší poslední aktivity s GPS. [[help|Stránka nápovědy]] vysvětluje každý případ.
""",
    },
    {
        "slug": "garmin-moon-phase-watch-face",
        "date": "2026-12-07",
        "title": "Ciferníky Garmin s fází měsíce · Glean",
        "h1": "Ciferníky Garmin s fází měsíce",
        "description": "Ciferníky, které ukazují měsíc v jeho skutečné dnešní fázi, spočítané na hodinkách: v okénku na "
                       "šesté, vedle data, nad hřbitovem, dýňovým polem nebo mořem.",
        "text": """
Málokterý ciferník ukazuje měsíc takový, jaký dnes v noci opravdu je. Tyto ano: každý spočítá fázi na hodinkách, jen z data, a nakreslí měsíc od tenkého srpku přes úplněk a zpět. Nepotřebuje telefon ani připojení, takže sedí i na stezce a na moři.

## V okénku

[[natt]] je gotický analogový ciferník: ručičky barvy kosti nad tmavou deskou a na šesté půlkruhové okénko do noční oblohy s měsícem ve skutečné fázi. [[stjarna]] rozsvítí vaše znamení zvěrokruhu skutečnými hvězdami podle Body Battery a dá měsíc vedle data; always-on ponechá jeho osvětlený okraj.

[[cards:natt,stjarna,raket]]

[[raket]] posílá raketu kolem ciferníku od Země k Měsíci, jak chodíte, a přistane s ní vedle měsíce, v dnešní fázi, když splníte cíl kroků.

## V krajině

- [[hav]]: po setmění se obloha změní na Måne, měsíc nad vodou ve skutečné fázi, se světelnou cestou na moři.
- [[dimma]]: hřbitov na kopci pod měsícem, jehož mlha se zvedá, jak se vaše Body Battery plní. Je zdarma.
- [[pumpa]]: dýňové pole pod měsícem sklizně, jehož lucerny se rozsvěcují, jak chodíte. I ten je zdarma.

[[cards:hav,dimma,pumpa]]

## Proč měsíc

Úplněk osvětlí noční běh nebo pozdní cestu domů; nov dá nejtmavší oblohu pro hvězdy. Rybáři, fotografové a zahrádkáři se jím řídí a někdo to prostě rád ví. Stránka každého ciferníku uvádí hodinky, na kterých běží, a [[install-garmin-watch-face|jak nainstalovat ciferník]] vás provede kroky.
""",
    },
    {
        "slug": "easy-to-read-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Dobře čitelné ciferníky Garmin: velké číslice, bez brýlí · Glean",
        "h1": "Dobře čitelné ciferníky Garmin",
        "description": "Ciferníky, které přečtete bez brýlí, na ostrém slunci i v polospánku: velké číslice, vysoký "
                       "kontrast, světlé motivy a hodiny dne, které řeknou, jaký je den.",
        "text": """
Displej hodinek je malý a mnoho ciferníků ho zaplňuje drobným písmem. Tyto jsou udělané ke čtení na nataženou ruku, jedním pohledem, bez brýlí: velké číslice, jednoduché tvary a silný kontrast, a nic na ciferníku, co nepotřebujete.

## Největší číslice

[[stor]] dává hodiny nad minuty, každý řádek skoro na třetinu výšky displeje: přečtete ho z druhého konce pokoje. [[klar]] je také klade nad sebe, dvakrát vyšší, než dovolí jeden řádek, s údajem na každé straně. [[siffra]] dělá číslice tak velké, jak se vejdou na kulatý displej, s ukazatelem na každé straně, a má bezplatnou zkušební edici.

[[cards:stor,klar,siffra]]

## Velké číslice a vaše údaje

[[tavla]] píše čas do jednoho řádku číslicemi jako z dopravních značek a pod něj čtyři údaje velkým písmem na dlaždicích, s denním cílem po obvodu. [[rad]] má stejné číslice se dvěma údaji v zaoblených polích. [[ruta]] dává každému údaji výraznou barevnou dlaždici, každé číslo tak velké, jak dlaždice dovolí.

[[cards:tavla,rad,ruta]]

## Analogově, bez brýlí

[[visare]] má dvanáct velkých číslic kolem ciferníku a dvě ručičky, které si nespletete: krátkou, širokou bílou hodinovou a dlouhou minutovou v barvě. Kde ručička přechází přes údaj, otevře se na obrys, takže nic nezakryje.

## Hodiny dne

[[dag]] vám řekne, jaký je den: STŘEDA celým slovem přes displej a pod ní RÁNO, ODPOLEDNE, VEČER nebo NOC, s časem a datem. Je pro každého, kdo chce znát den jedním pohledem, a pro každého, kdo nastavuje hodinky rodičům nebo prarodičům.

[[cards:visare,dag]]

## Světlý, nebo tmavý

Tavla, Rad, Stor, Visare a Dag mají motiv Papír: tmavé číslice na světlém pozadí, pro ty, kterým se tak čte lépe. Na displeji memory-in-pixel, jaký má fēnix Solar, Forerunner 255 nebo Instinct, se světlé pozadí nejlépe čte na ostrém slunci. Na displeji AMOLED se světlé číslice na černé nejlépe čtou v noci.

## Zjednodušte kterýkoli ciferník

Méně se čte rychleji. V nastavení kteréhokoli ciferníku vypněte údaje, které nepotřebujete, skryjte sekundy a zvolte 12 nebo 24 hodin; [[customize-garmin-watch-face|Jak změnit, co ukazuje ciferník]] vysvětluje jak. [[big-numbers|Stránka s velkými číslicemi]] ukazuje všechny ciferníky s velkými číslicemi.
""",
    },
    {
        "slug": "garmin-watch-face-battery-life",
        "date": "2026-12-07",
        "title": "Vybíjejí ciferníky baterii hodinek Garmin? Always-on a výdrž baterie · Glean",
        "h1": "Ciferníky a baterie vašich hodinek Garmin",
        "description": "Kolik baterie stojí ciferník Connect IQ, kolik stojí always-on displej na hodinkách Garmin s AMOLED "
                       "a nastavení, se kterými hodinky vydrží déle.",
        "text": """
Ciferník z obchodu Connect IQ běží na vašich hodinkách jako ciferníky Garminu: kreslí se jednou za minutu a mezitím spí. O baterii rozhoduje hlavně displej a senzory, ne ciferník. Ale na hodinkách s AMOLED jedno nastavení znamená víc než všechna ostatní a ciferník ho může zlevnit.

## Na hodinkách s AMOLED je nejdůležitější always-on

Venu, vívoactive 5 nebo 6, Forerunner 165, 265, 570, 965 nebo 970, fēnix 8 AMOLED či epix rozsvěcují každý pixel displeje samy. S always-on displejem nechávají část z nich svítit celý den a celou noc a vlastní údaje Garminu o výdrži těchto hodinek s ním výrazně klesají. Přepnete ho v nastavení displeje hodinek. Když je vypnutý, displej se probudí, když zvednete zápěstí, a zhasne, když ho spustíte.

## Co ciferník kreslí, když hodinky odpočívají

Pokud always-on necháte zapnutý, o tom, kolik displeje svítí, rozhoduje ciferník. Každý ciferník Glean na to kreslí samostatný always-on ciferník, navržený, ne jen ztlumený: bez obrazu, čas tenkým písmem, pár značek. Každý rozsvítí méně než desetinu pixelů displeje a mnohé mnohem méně: [[atelier]] ponechá ručičky a čtyři indexy v obrysu při 1 %, [[artefact]] číslice jako tenký drát při 1 %, [[fjell]] siluetu hor a čas při 3 %, [[klar]] svůj čas ve dvou řádcích při 4 %.

[[cards:atelier,artefact,klar]]

## Tmavé ciferníky na AMOLED

Na displeji AMOLED je černý pixel vypnutý, takže tmavý ciferník spotřebuje méně než světlý, i když je displej zapnutý. Světlé motivy, jako naše motivy Papír, si nechte pro displeje memory-in-pixel a ostré slunce a na hodinkách s AMOLED zvolte tmavý motiv.

## Na hodinkách s memory-in-pixel

fēnix Solar, Forerunner 255 nebo 955, Instinct či Enduro mají displej, který je stále zapnutý a skoro nic nestojí, takže always-on tam neřešíte. Ciferník, který ukazuje sekundy, se každou sekundu probudí, aby překreslil malé pole: Garmin mu na to dává přísný energetický rozpočet a sekundy zastaví, pokud ho ciferník překročí. Vypněte sekundy v nastavení ciferníku, abyste ušetřili i to.

## Co ještě ciferník čte

Ciferníky Glean čtou to, co hodinky už mají: počasí nejvýš jednou za minutu, grafy z vlastní historie hodinek po troškách. Žádný nežádá vaši polohu, takže žádný nezapíná GPS.

## Nastavení, která ušetří nejvíc

- Na AMOLED: always-on vypnutý, nebo zapnutý s ciferníkem, jehož always-on verze je úsporná.
- Na AMOLED: tmavý motiv.
- Sekundy vypnuté, na každém displeji.
- Nižší jas displeje, v nastavení hodinek.
- Pulse Ox celý den, v nastavení zdraví hodinek, stojí víc než kterýkoli ciferník: přepněte ho na během spánku, nebo ho vypněte.

[[customize-garmin-watch-face|Jak změnit, co ukazuje ciferník]] vysvětluje nastavení ciferníku.
""",
    },
]
