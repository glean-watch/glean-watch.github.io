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

## Když se ciferník nechce nainstalovat

Ciferník, který zůstává ve frontě nebo se nikdy neobjeví v seznamu na hodinkách, se do nich ještě nedostal: [[garmin-watch-face-not-showing|ciferník, který se nenainstaluje nebo neukáže]] prochází řešení.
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
        "title": "Ciferníky pro Garmin Forerunner 255, 265, 955 a všechny modely · Glean",
        "updated": "2026-12-11",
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
    {
        "slug": "garmin-watch-face-icons-explained",
        "date": "2026-12-11",
        "title": "Ikony a symboly na ciferníku Garmin: co znamenají · Glean",
        "h1": "Co znamenají ikony a symboly na ciferníku Garmin",
        "description": "Co znamenají malé obrázky na ciferníku Garmin: srdce, stopy, plamen, blesk, schody, symboly "
                       "telefonu, zvonku a měsíce, a proč údaj ukazuje --.",
        "text": """
Ciferník má místo na číslo, ne na slovo, které říká, co to je. Ciferníky proto každý údaj označují malým obrázkem: srdce pro tep, stopy pro kroky. Většina ciferníků, včetně těch od Garminu, používá pro stejné věci obrázky stejného druhu, i když je každý kreslí po svém. Tady je, co znamenají, tak jak je kreslí naše ciferníky.

## Údaje

- Srdce: váš aktuální tep, v úderech za minutu.
- Stopy: dnešní kroky.
- Plamen: dnes spálené kalorie.
- Klikatá trasa: dnešní vzdálenost, v kilometrech nebo mílích podle nastavení hodinek.
- Schody: dnes vystoupaná patra.
- Stopky: minuty intenzity tento týden, minuty střední nebo vysoké aktivity, které Garmin započítává do týdenního cíle.
- Blesk: Body Battery, odhad Garminu, kolik energie máte v záloze, od 0 do 100.
- Hlava s ozubeným kolečkem: stres, od 0 do 100; pod 25 je odpočinek.
- Hory: nadmořská výška, v metrech nebo stopách.
- Stupnice s ručkou: barometrický tlak.
- Plíce: dýchání, počet vašich nádechů za minutu.
- Kapka s nápisem O2: Pulse Ox, kyslík ve vaší krvi.
- Přesýpací hodiny: doba zotavení, hodiny, než budete znovu připraveni na tvrdý trénink.
- Srdce s pruhy přes sebe: VO2 max, míra vaší kondice podle Garminu.
- Srpek měsíce: skóre spánku, za minulou noc, ze 100.

## Počasí a slunce

- Slunce, mraky, déšť, sníh, bouřka nebo mlha: aktuální počasí, s teplotou vedle.
- Teploměr: předpovídaná nejvyšší a nejnižší teplota dne, zapsaná jako 19°/9°.
- Slunce na obzoru: nejbližší východ slunce, s paprsky, nebo nejbližší západ, polovina slunce klesající pod čáru.

## Symboly nahoře

Některé symboly nejsou údaje, ale stav hodinek, a dobře udělaný ciferník je ukazuje, jen když mají co říct:

- Baterie: nabití hodinek, její výplň a často procenta.
- Přeškrtnutý symbol Bluetooth nebo telefon: telefon není připojený, takže nepřicházejí upozornění ani počasí.
- Zvonek, často s číslem: čekající upozornění.
- Kruh s vodorovnou čárkou, nebo na mnoha cifernících srpek měsíce: je zapnutý režim Nerušit.
- Budík: je nastavený budík.

Na našich cifernících měsíc vždy znamená skóre spánku a režim Nerušit je vždy kruh s čárkou, takže si je nikdy nespletete.

## Krátká slova místo obrázků

Několik ciferníků označuje údaje krátkými slovy, jako terminál nebo přístroj: HR pro tep, STP kroky, CAL kalorie, FLR patra, BOD Body Battery, STR stres, ELV výšku, PRS tlak, TMP teplotu, SUN východ nebo západ slunce, REC zotavení, SLP skóre spánku. [[logg]] se čte jako terminál; [[blackline]] označuje každé ze svých šesti polí ikonou nad údajem ve vojenském šablonovém písmu.

[[cards:datum,blackline,matare]]

## Když údaj ukazuje --

Dvě čárky znamenají, že ciferník ještě nemá nic pravdivého k ukázání a nebude hádat: počasí, dokud hodinky nemají předpověď z telefonu, východ a západ slunce, dokud nevědí, kde jste, VO2 max, dokud jste venku neuběhli nebo neušli dost na to, aby ho Garmin spočítal. [[help|Stránka nápovědy]] vysvětluje každý případ.

## Vyberte, co které místo ukazuje

Na každém ciferníku Glean s údaji může každé místo ukazovat kterýkoli z až dvaceti údajů, nebo zůstat prázdné, a jeho obrázek se řídí vaší volbou: [[customize-garmin-watch-face|Jak změnit, co ukazuje ciferník]] vysvětluje jak. Stavové ikony ciferníků Garminu najdete v příručce svých hodinek.
""",
    },
    {
        "slug": "garmin-fenix-9-watch-faces",
        "date": "2026-12-11",
        "title": "Ciferníky pro Garmin fēnix 9, fēnix 9 Pro a Pro Solar · Glean",
        "h1": "Ciferníky pro hodinky Garmin fēnix 9",
        "description": "Ciferníky Connect IQ pro každý fēnix 9: AMOLED 43, 47 a 51 mm, Pro a jeho 51mm displej, "
                       "displej memory-in-pixel verze Pro Solar a jak změnit ciferník.",
        "text": """
Každý ciferník Glean běží na každém fēnixu 9: fēnix 9 ve velikostech 43, 47 a 51 mm, fēnix 9 Pro ve 43, 47 a 51 mm a fēnix 9 Pro Solar ve 47 a 51 mm. Mají mezi sebou čtyři displeje a každý ciferník je nakreslený pro každý z nich, s písmem a číslicemi udělanými pro danou velikost, ne roztaženými z jiné.

## Jaký displej má váš fēnix 9

- fēnix 9 a fēnix 9 Pro, 43 mm: AMOLED, 416 na 416 pixelů.
- fēnix 9 47 a 51 mm a fēnix 9 Pro 47 mm: AMOLED, 454 na 454.
- fēnix 9 Pro 51 mm: AMOLED, 466 na 466, největší displej ze všech hodinek, na kterých naše ciferníky běží.
- fēnix 9 Pro Solar 47 a 51 mm: memory-in-pixel, 260 a 280 pixelů, stále zapnutý a nejčitelnější na ostrém slunci.

## Jak změnit ciferník na fēnixu 9

1. Nainstalujte ciferník z aplikace Connect IQ Store v telefonu, s vaším fēnixem 9 vybraným nahoře: [[install-garmin-watch-face|jak nainstalovat ciferník]] vás provede.
2. Na hodinkách na ciferníku podržte tlačítko MENU (prostřední vlevo) a zvolte nabídku ciferníku hodinek.
3. Přejděte na ciferník a vyberte ho. Jeho nastavení jsou v telefonu, v aplikaci Connect IQ Store.

## Na AMOLED

Ciferníky postavené na obrázku vyniknou na hluboké černé displeje AMOLED: polární záře [[norrsken]] nad zasněženými horami, fraktálový strom ze žhnoucího světla [[gren]], lámající se vlna [[dyning]]. Když hodinky odpočívají, always-on vynechá obrázek a nechá svítit úsporný ciferník, což se počítá na hodinkách, které nosíte celé dny na horách: [[garmin-watch-face-battery-life|kolik baterie stojí ciferník]] to vysvětluje.

[[cards:norrsken,gren,dyning]]

## Na Pro Solar

Displej memory-in-pixel verze Pro Solar ukazuje 64 barev a světlo potřebuje, místo aby ho spotřeboval. Nejlépe se na něm čtou ciferníky s velkými číslicemi a silným kontrastem: [[klar]], [[stor]] s motivem Papír a [[kol]], taktický panel na tkaném karbonu. Tady sekundy tikají dál, i když máte ruku dole.

[[cards:klar,stor,kol]]

## Data na dlouhé dny venku

fēnix je na dny v horách a datový ciferník dá všechno, co kontrolujete, na jeden displej. [[karta]] klade vaše údaje a ukazatel po obvodu na tmavou topografickou mapu; [[lage]] dává každému údaji verdikt, před plánem, nebo za ním; [[blackline]] má nahoře živou pásku kurzu, kompas přímo na ciferníku; a [[flyg]] odečítá vaši výšku jako výškoměr pilota.

[[cards:karta,lage,blackline]]

## Co přidává fēnix 9

- Dotyk: podržte údaj na placeném ciferníku Glean a hodinky otevřou jeho vlastní přehled; podržte datum pro kalendář.
- VO2 max a skóre spánku jako údaje, vedle tepu, Body Battery, stresu a dalších: [[garmin-watch-face-icons-explained|co znamená která ikona]].
- Paměť na vygenerovaný obrázek za ciferníkem.

Přecházíte z fēnixu 8? [[garmin-fenix-8-watch-faces|Ciferníky pro fēnix 8]] ukazují, co se k němu hodí; koupený ciferník běží i na nových hodinkách, aniž byste platili dvakrát.
""",
    },
    {
        "slug": "garmin-venu-watch-faces",
        "date": "2026-12-11",
        "title": "Ciferníky pro Garmin Venu 4, Venu 3 a Venu 2 · Glean",
        "h1": "Ciferníky pro hodinky Garmin Venu",
        "description": "Ciferníky Connect IQ pro Venu 4, Venu 3, 3S, Venu 2, 2S a 2 Plus: jak změnit ciferník, které "
                       "se hodí k displeji AMOLED a kolik stojí always-on displej.",
        "text": """
Venu jsou každodenní chytré hodinky Garminu s jasným displejem AMOLED, na kterém ciferník vynikne. Každý ciferník Glean běží na Venu 4 ve velikostech 41 a 45 mm, na Venu 3 a 3S a na Venu 2, 2S a 2 Plus, pokaždé nakreslený pro jejich vlastní velikost displeje.

## Jak změnit ciferník na Venu

1. Nainstalujte ciferník z aplikace Connect IQ Store v telefonu, s vašimi Venu vybranými nahoře: [[install-garmin-watch-face|jak nainstalovat ciferník]] vás provede.
2. Na hodinkách podržte prst na ciferníku, nebo otevřete nastavení hodinek a zvolte nabídku ciferníku hodinek.
3. Přejeďte prstem na ciferník a vyberte ho. Jeho nastavení jsou v telefonu, v aplikaci Connect IQ Store.

## Ciferníky pro AMOLED

Displej Venu ukazuje hlubokou černou a plnou škálu barev. [[norrsken]] dává velké číslice nad polární záři; [[blom]] třešňovou větev, jejíž květy jsou vaše Body Battery, pod oblohou, která sleduje slunce; [[glimt]] jemný pozdrav v přechodu modré, fialové a růžové.

[[cards:norrsken,blom,glimt]]

## Elegantní ciferníky pro menší Venu

Na Venu 4 41 mm, Venu 3S a Venu 2S působí ciferník s jemnými detaily jako šperk. [[parla]] má perleťový ciferník s ručičkami z růžového zlata a broušenými kameny u hodin; [[krans]] věnec růží, který otevře květ za každou dvanáctinu vašeho cíle kroků; [[stjarna]] vaše znamení zvěrokruhu ve skutečných hvězdách, s měsícem ve skutečné fázi.

[[cards:parla,krans,stjarna]]

## Always-on na Venu

S always-on displejem nechávají Venu část displeje svítit, i když se nedíváte, a baterie se vybíjí znatelně rychleji. Každý ciferník Glean kreslí vlastní úsporný always-on ciferník, který rozsvítí méně než desetinu pixelů displeje, a obrázek vynechá. Vypněte always-on a ciferník se probudí, když zvednete zápěstí. [[garmin-watch-face-battery-life|Ciferníky a baterie vašich hodinek Garmin]] to vysvětlují.

## Podržte prst

Na Venu 3 nebo 4 podržte prst na údaji placeného ciferníku Glean a hodinky otevřou jeho vlastní přehled se všemi podrobnostmi; podržte datum a otevře se kalendář. Venu 3 a 4 také ciferníku dávají skóre spánku a VO2 max.

## Které Venu

Původní Venu spouští jen ciferníky zdarma a bezplatné zkušební verze, protože Garmin pro ně placené ciferníky neprodává. Venu Sq a Venu X1 mají obdélníkové displeje a naše ciferníky jsou nakreslené pro kulaté.

Když se něco neukazuje, jak má, [[garmin-watch-face-not-showing|ciferník, který se nenainstaluje nebo neukáže]] nabízí řešení.
""",
    },
    {
        "slug": "garmin-vivoactive-watch-faces",
        "date": "2026-12-11",
        "title": "Ciferníky pro Garmin vívoactive 6 a vívoactive 5 · Glean",
        "h1": "Ciferníky pro hodinky Garmin vívoactive",
        "description": "Ciferníky Connect IQ pro vívoactive 6 a vívoactive 5: jak změnit ciferník, ciferníky pro "
                       "jasný displej AMOLED a které fungují na vívoactive 4.",
        "text": """
vívoactive 5 a 6 mají stejný displej: jasný, kulatý AMOLED 390 na 390 pixelů, s dotykem a dvěma tlačítky. Každý ciferník Glean běží na obou, nakreslený pro tento displej.

## Jak změnit ciferník na vívoactive 5 nebo 6

1. Nainstalujte ciferník z aplikace Connect IQ Store v telefonu, s vašimi vívoactive vybranými nahoře: [[install-garmin-watch-face|jak nainstalovat ciferník]] vás provede.
2. Na hodinkách podržte prst na ciferníku, nebo otevřete nastavení hodinek a zvolte nabídku ciferníku hodinek.
3. Přejeďte prstem na ciferník a vyberte ho. Jeho nastavení jsou v telefonu, v aplikaci Connect IQ Store.

Pokud se ciferník nezmění nebo nový ciferník není v seznamu, instalace se do hodinek obvykle ještě nedostala: [[garmin-watch-face-not-showing|ciferník, který se nenainstaluje nebo neukáže]] nabízí řešení.

## Ciferníky pro jasný displej

AMOLED vívoactive rozzáří barvy. [[lov]] je javorová větev, jejíž podzimní listy jsou vaše Body Battery a opadávají, jak den spotřebovává vaši energii; [[raket]] posílá raketu kolem ciferníku k Měsíci, jak chodíte; [[kompis]] chová malého mazlíčka, jehož nálada se řídí vaší Body Battery.

[[cards:lov,raket,kompis]]

## Na každý den a každý trénink

vívoactive se nosí na všechno a tyto ciferníky vám ukážou den jedním pohledem: [[ringar]] dává tři prstence cíle kolem velkého, klidného času; [[ruta]] klade vaše údaje na výrazné barevné dlaždice, čitelné na nataženou ruku; [[vecka]] kreslí váš týden jako sedm sloupců proti vašemu cíli.

[[cards:ringar,ruta,vecka]]

## Podržte prst

Podržte prst na údaji placeného ciferníku Glean a hodinky otevřou jeho vlastní přehled se všemi podrobnostmi; podržte datum pro kalendář.

## Baterie

Na vívoactive s AMOLED rozhoduje o baterii always-on displej, víc než jakýkoli ciferník. Každý ciferník Glean kreslí vlastní úsporný always-on ciferník; s vypnutým always-on se ciferník probudí, když zvednete zápěstí. [[garmin-watch-face-battery-life|Ciferníky a baterie vašich hodinek Garmin]] to vysvětlují.

## vívoactive 4, 4S a 3 Music

Garmin pro tyto hodinky neprodává placené ciferníky, takže naše placené v jejich obchodě nejsou. Ciferníky zdarma ano, [[vila]], [[fjaril]] a [[lykt]], a také bezplatné zkušební verze ciferníků [[siffra]], [[kol]], [[gitter]] a [[flyg]]: když uplynou dva dny zkušební verze, [[unlock|odemykací kód]] z tohoto webu vám ji ponechá.
""",
    },
    {
        "slug": "garmin-forerunner-165-watch-faces",
        "date": "2026-12-11",
        "title": "Ciferníky pro Garmin Forerunner 165, 170 a 70 · Glean",
        "h1": "Ciferníky pro Garmin Forerunner 165",
        "description": "Ciferníky Connect IQ pro Forerunner 165 a 165 Music a pro 170 a 70 se stejným displejem: jak "
                       "změnit ciferník a které se hodí k běžeckým hodinkám s AMOLED.",
        "text": """
Forerunner 165 přinesl displej AMOLED do nejdostupnějších běžeckých hodinek Garminu: 390 na 390 pixelů, jasný a ostrý. Forerunner 170 a 70 mají stejný displej a každý ciferník Glean běží na všech třech, včetně edic Music, nakreslený pro tuto velikost.

## Jak změnit ciferník na Forerunneru 165

1. Nainstalujte ciferník z aplikace Connect IQ Store v telefonu, s vaším Forerunnerem vybraným nahoře: [[install-garmin-watch-face|jak nainstalovat ciferník]] vás provede.
2. Na hodinkách na ciferníku podržte tlačítko UP (je u něj také MENU) a zvolte nabídku ciferníku hodinek.
3. Přejděte na ciferník a vyberte ho. Jeho nastavení jsou v telefonu, v aplikaci Connect IQ Store.

## Velké a jasné mezi běhy

Na hodinkách této velikosti má velkou cenu ciferník, který přečtete jedním pohledem i v běhu. [[tavla]] píše čas číslicemi jako z dopravních značek a pod něj čtyři údaje velkým písmem; [[siffra]] dělá číslice tak velké, jak se vejdou na kulatý displej, a má bezplatnou zkušební verzi; [[klar]] klade hodiny nad minuty.

[[cards:tavla,siffra,klar]]

## Tréninková data na ciferníku

Nastavte místo na dobu zotavení a uvidíte, kdy jste znovu připraveni na tvrdý trénink; tep, Body Battery a stres ukazují, jak den probíhá. [[lage]] dává každému údaji verdikt, před plánem, nebo za ním; [[kurva]] kreslí grafy posledních hodin tepu, Body Battery a stresu; [[vecka]] kreslí váš týden jako sedm sloupců proti vašemu cíli. Víc najdete v [[garmin-running-watch-face|ciferníkách pro běžce]].

[[cards:lage,kurva,vecka]]

## Obrázek na AMOLED

Displej 165 dělá čest i barvám: polární záře [[norrsken]], fraktálový strom ze žhnoucího světla [[gren]], neonový západ slunce nad mořem [[kust]].

[[cards:norrsken,gren,kust]]

## Dotyk a baterie

Forerunner 165 má dotykový displej: podržte údaj na placeném ciferníku Glean a hodinky otevřou jeho vlastní přehled, a podržte datum pro kalendář. S always-on displejem se baterie vybíjí rychleji; každý ciferník Glean kreslí vlastní úsporný always-on ciferník a [[garmin-watch-face-battery-life|ciferníky a baterie vašich hodinek Garmin]] vám pomohou se rozhodnout.

[[garmin-forerunner-watch-faces|Průvodce Forerunnery]] pokrývá všechny ostatní Forerunnery a [[garmin-forerunner-970-watch-faces|průvodce Forerunnerem 970]] vlajkovou loď.
""",
    },
    {
        "slug": "garmin-forerunner-970-watch-faces",
        "date": "2026-12-11",
        "title": "Ciferníky pro Garmin Forerunner 970, 965 a 570 · Glean",
        "h1": "Ciferníky pro Garmin Forerunner 970",
        "description": "Ciferníky Connect IQ pro Forerunner 970 a pro 965 a 570 47 mm se stejným displejem: jak "
                       "změnit ciferník, datové ciferníky na trénink a obrázky pro AMOLED.",
        "text": """
Forerunner 970 jsou vlajkové běžecké hodinky Garminu s displejem AMOLED 454 na 454 pixelů; Forerunner 965 a 570 ve velikosti 47 mm mají stejný a 570 ve velikosti 42 mm má displej 390 pixelů. Každý ciferník Glean běží na všech, nakreslený pro každou velikost.

## Jak změnit ciferník na Forerunneru 970

1. Nainstalujte ciferník z aplikace Connect IQ Store v telefonu, s vaším Forerunnerem vybraným nahoře: [[install-garmin-watch-face|jak nainstalovat ciferník]] vás provede.
2. Na hodinkách na ciferníku podržte tlačítko UP (je u něj také MENU) a zvolte nabídku ciferníku hodinek; nebo podržte prst na samotném ciferníku.
3. Přejděte na ciferník a vyberte ho. Jeho nastavení jsou v telefonu, v aplikaci Connect IQ Store.

## Data na tréninkový blok

Hodinky na vážný trénink si zaslouží ciferník, který ukáže, kde stojíte. [[lage]] dává každému údaji kolem velkého času verdikt: před vaším tempem, nebo za ním, stoupá, nebo klesá. [[knut]] má šest údajů, dva ukazatele cíle a včerejšek, dnešek a zítřek uvnitř spleteného provazu. [[logg]] ukazuje sedm řádků dat, každý s pruhem k cíli nebo dvouhodinovým minigrafem.

[[cards:lage,knut,logg]]

Kterékoli místo může ukazovat dobu zotavení, VO2 max nebo skóre spánku, údaje, které 970 ciferníku dává a starší hodinky ne: [[garmin-watch-face-icons-explained|co znamená která ikona]]. Víc najdete v [[garmin-running-watch-face|ciferníkách pro běžce]].

## Obrázek na velkém AMOLED

Displej 970 je dost velký a ostrý pro ciferník postavený na obrázku: polární záře [[norrsken]], lámající se vlna tyrkysového světla [[dyning]], fraktálová kapradina [[ormbunke]].

[[cards:norrsken,dyning,ormbunke]]

## Dotyk a baterie

Podržte údaj na placeném ciferníku Glean a hodinky otevřou jeho vlastní přehled; podržte datum pro kalendář. S always-on displejem se baterie vybíjí rychleji, proto každý ciferník Glean kreslí vlastní úsporný always-on ciferník: [[garmin-watch-face-battery-life|ciferníky a baterie vašich hodinek Garmin]] to vysvětlují.

[[garmin-forerunner-watch-faces|Průvodce Forerunnery]] pokrývá všechny ostatní Forerunnery a [[garmin-forerunner-165-watch-faces|průvodce Forerunnerem 165]] menší AMOLED.
""",
    },
    {
        "slug": "garmin-fenix-7-epix-watch-faces",
        "date": "2026-12-11",
        "title": "Ciferníky pro Garmin fēnix 7 a epix (Gen 2, Pro) · Glean",
        "h1": "Ciferníky pro hodinky Garmin fēnix 7 a epix",
        "description": "Ciferníky Connect IQ pro fēnix 7, 7S, 7X a Pro a pro epix Gen 2 a epix Pro: jak změnit "
                       "ciferník, co se hodí k memory-in-pixel a AMOLED a jaká data na něm mít.",
        "text": """
fēnix 7 a epix (Gen 2) jsou tytéž hodinky se dvěma druhy displeje: fēnix 7 s displejem memory-in-pixel, stále zapnutým a nejčitelnějším na slunci, epix s AMOLED. Každý ciferník Glean běží na všech, od fēnixu 7S po epix Pro 51 mm, nakreslený pro každý displej.

## Jaký displej mají ty vaše

- fēnix 7S a 7S Pro: memory-in-pixel, 240 pixelů.
- fēnix 7 a 7 Pro: memory-in-pixel, 260 pixelů.
- fēnix 7X a 7X Pro, spolu s Enduro 2 a tactix 7: memory-in-pixel, 280 pixelů.
- epix Pro 42 mm: AMOLED, 390 pixelů. epix (Gen 2) a epix Pro 47 mm: 416. epix Pro 51 mm: 454.

## Jak změnit ciferník

1. Nainstalujte ciferník z aplikace Connect IQ Store v telefonu, s vašimi hodinkami vybranými nahoře: [[install-garmin-watch-face|jak nainstalovat ciferník]] vás provede.
2. Na hodinkách na ciferníku podržte tlačítko MENU (prostřední vlevo) a zvolte nabídku ciferníku hodinek.
3. Přejděte na ciferník a vyberte ho. Jeho nastavení jsou v telefonu, v aplikaci Connect IQ Store.

## Na fēnixu 7

Memory-in-pixel ukazuje 64 barev a nejlépe se čte na ostrém světle, takže se k němu hodí ciferníky s velkými číslicemi a silným kontrastem, a sekundy tikají dál i s rukou dole. [[klar]] kreslí tmavý čas na světlém podkladu; [[blackline]] je taktický přístroj s živou páskou kurzu, kompasem přes horní okraj ciferníku; [[fjell]] je hora, která se zaplňuje sněhem, jak se hýbete, pod oblohou, která sleduje slunce.

[[cards:klar,blackline,fjell]]

## Na epixu

AMOLED epixu rozzáří obrázek: polární záře [[norrsken]], gotický ciferník [[natt]] s měsícem ve skutečné fázi, fraktálový strom ze žhnoucího světla [[gren]]. Když hodinky odpočívají, always-on nechá svítit úsporný ciferník a obrázek vynechá: [[garmin-watch-face-battery-life|kolik baterie stojí ciferník]] to vysvětluje.

[[cards:norrsken,natt,gren]]

## Datová pole

fēnix toho ukazuje hodně a datový ciferník to rozvrhne tak, abyste to přečetli: [[datum]] dává údaje kolem velkého, jasného času; [[karta]] klade vaše údaje a ukazatel po obvodu na tmavou topografickou mapu; [[kol]] dává velmi velký čas, dva obloukové ukazatele a pět údajů na tkaném karbonu. Každý údaj je označený ikonou: [[garmin-watch-face-icons-explained|co znamená která ikona]].

[[cards:datum,karta,kol]]

## Dotyk na fēnixu 7 a epixu

Oba mají dotykový displej: podržte údaj na placeném ciferníku Glean a hodinky otevřou jeho vlastní přehled; podržte datum pro kalendář. Přejdete později na fēnix 8 nebo 9? Koupený ciferník jde s vámi: viz [[garmin-fenix-8-watch-faces|fēnix 8]] a [[garmin-fenix-9-watch-faces|fēnix 9]].
""",
    },
    {
        "slug": "garmin-watch-face-not-showing",
        "date": "2026-12-11",
        "title": "Ciferník Garmin se neinstaluje, nezobrazuje nebo je ve frontě · Glean",
        "h1": "Když se ciferník Garmin nenainstaluje, nezobrazí nebo nezmění",
        "description": "Co dělat, když ciferník Connect IQ uvízl ve frontě, nenainstaluje se, není v seznamu na "
                       "hodinkách, nejde změnit, ukazuje -- nebo symbol IQ.",
        "text": """
Instalace ciferníku vede z aplikace Connect IQ Store přes Garmin Connect a Bluetooth do hodinek. Když se ciferník neobjeví, jeden z těch kroků ještě neproběhl. Toto jsou obvyklé příčiny, v pořadí, v jakém se vyplatí je kontrolovat.

## Uvízl ve frontě, nebo se neinstaluje

Ciferník, který hlásí, že je ve frontě, čeká na synchronizaci hodinek. Do hodinek přejde, až se příště synchronizují s Garmin Connect v telefonu.

1. Mějte hodinky u telefonu se zapnutým Bluetooth.
2. Otevřete v telefonu Garmin Connect a synchronizujte hodinky ručně: stáhněte hlavní obrazovku dolů, nebo použijte tlačítko synchronizace na stránce svého zařízení.
3. Nechte Garmin Connect otevřený, dokud synchronizace neskončí; ciferník trvá minutu nebo dvě.
4. Pořád ve frontě? Restartujte hodinky i telefon a synchronizujte znovu.

Obě aplikace by měly být aktuální, a firmware hodinek také: starší aplikace Connect IQ Store nebo starší firmware jsou častou příčinou.

## Ciferník není v seznamu na hodinkách

Na ciferníku otevřete seznam ciferníků (podržte MENU nebo UP a zvolte nabídku ciferníku hodinek, nebo na dotykových hodinkách podržte prst na ciferníku). Pokud tam nový ciferník není, instalace do hodinek nedorazila: synchronizujte jako výše. Zkontrolujte také, že zařízení vybrané nahoře v aplikaci Connect IQ Store jsou hodinky, které právě nosíte: s více zařízeními Garmin může ciferník odejít do těch druhých.

## Hodinky jsou plné

Hodinky pojmou omezený počet ciferníků, aplikací a widgetů. Když jsou plné, nový se do nich nedostane. V aplikaci Connect IQ Store otevřete nainstalované ciferníky svých hodinek, smažte ty, které už nenosíte, a synchronizujte. Koupený ciferník můžete kdykoli nainstalovat znovu, aniž byste platili dvakrát.

## Ciferník nejde změnit

Ciferník, který na hodinkách vyberete, je ten, který hodinky nosí. Pokud se vrací zpět nebo se seznam nehýbe, restartujte hodinky. Na dotykových hodinkách zkontrolujte, že dotykový displej není zamčený.

## Nastavení se neprojeví

Nastavení ciferníku se ukládá v telefonu a do hodinek jde při příští synchronizaci. Uložte ho v aplikaci Connect IQ Store, mějte hodinky blízko a synchronizujte. Pokud se stále neprojeví, přepněte na jiný ciferník a zpět, čímž ciferník znovu načte své nastavení.

## Ciferník zamrzl nebo ukazuje symbol IQ

Ciferník, který se zastavil, nebo písmena IQ s vykřičníkem místo ciferníku znamenají, že ciferník narazil na chybu. Nejdřív restartujte hodinky. Pokud se to stane znovu, podívejte se v obchodě po aktualizaci ciferníku, a pokud žádná není, napište jeho vývojáři přes kontakt na jeho stránce v obchodě, jak vysvětluje [[help#contact|stránka nápovědy]]: co je nahlášeno, opravíme.

## Údaj ukazuje --

To je ciferník poctivý, ne rozbitý: zatím nemá nic pravdivého k ukázání. Počasí se objeví, jakmile hodinky mají předpověď z telefonu; východ a západ slunce, jakmile vědí, kde jste. [[help|Stránka nápovědy]] vysvětluje každý případ a [[garmin-watch-face-icons-explained|co znamená která ikona]] zbytek ciferníku.

## Zkušební verze hlásí „Zkušební doba skončila“

Bezplatná zkušební verze spouští celý ciferník dva dny, pak se zamkne a ukáže QR kód. Chcete-li si ciferník ponechat, kupte ho v obchodě nebo si tady pořiďte [[unlock|odemykací kód]].
""",
    },
    {
        "slug": "garmin-sunrise-sunset-watch-face",
        "date": "2026-12-11",
        "title": "Ciferníky Garmin s časem východu a západu slunce · Glean",
        "h1": "Ciferníky Garmin s východem a západem slunce",
        "description": "Ciferníky s východem a západem slunce: jako čas na kterémkoli místě, 24hodinový prstenec "
                       "denního světla, oblouk světla, obloha podle slunce a zlatá hodinka.",
        "text": """
Vaše hodinky Garmin vědí, kdy tam, kde jste, vychází a zapadá slunce, a ciferník to může ukázat: jako čas nejbližšího východu nebo západu, jako světlo celého dne nakreslené kolem ciferníku, nebo jako oblohu v barvě dané hodiny. Nepotřebuje k tomu GPS: ciferník použije místo počasí vašich hodinek, nebo vaší poslední aktivity.

## Světlo celého dne

[[dygn]] kreslí váš den jako 24hodinový prstenec s polednem nahoře, dnešní denní světlo teple osvětlené od východu do západu slunce a slunce stojící na aktuálním čase, s dnešním východem a západem slunce dole, nebo se zbývajícím denním světlem. [[blackline]] má po spodním okraji oblouk denního světla, který se plní od východu do západu slunce, pod živou páskou kurzu.

[[cards:dygn,blackline]]

## Obloha, která sleduje slunce

Na těchto krajinách vám sama obloha řekne, kde je slunce: svítání, den, soumrak a noc, spočítané z vaší polohy, nikdy jen z hodin.

- [[fjell]]: hora, která se zaplňuje sněhem, jak se hýbete.
- [[hav]]: zátoka, jejíž příliv je vaše Body Battery, s měsícem nad vodou po setmění.
- [[eng]], [[blom]] a [[lov]]: levandulové pole, třešňová větev a javorová větev.

[[cards:fjell,hav,eng]]

## Nejbližší východ nebo západ slunce na kterémkoli místě

Na každém ciferníku Glean s údaji může kterékoli místo ukazovat nejbližší východ nebo západ slunce: ráno nadcházející západ, po setmění příští východ, označený sluncem na obzoru. Vyberte ho v nastavení ciferníku: [[customize-garmin-watch-face|Jak změnit, co ukazuje ciferník]] vysvětluje jak. [[siffra]] navíc po západu slunce přepne číslice do noční červené, aby ve tmě šetřila vaše oči.

## Zlatá a modrá hodinka

Pro fotografy je tu [[ljus]], widget přímo pro světlo: odpočet do zlaté a modré hodinky v přehledu, dnešní světlo kolem ciferníku a kompas k západu slunce.

[[cards:ljus,siffra]]

## Když východ slunce ukazuje --

Ciferník ukazuje --, dokud neví, kde jste, místo aby hádal. Nechte hodinky přijmout počasí přes Garmin Connect v telefonu, nebo zaznamenejte venkovní aktivitu s GPS, a časy se objeví. [[help|Stránka nápovědy]] to vysvětluje.
""",
    },
    {
        "slug": "garmin-watch-face-with-seconds",
        "date": "2026-12-11",
        "title": "Ciferníky Garmin se sekundami a sekundovou ručičkou · Glean",
        "h1": "Ciferníky Garmin se sekundami",
        "description": "Ciferníky se sekundami v číslicích nebo se sekundovou ručičkou: proč se na některých "
                       "displejích sekundy zastaví, když spustíte ruku, a kolik stojí baterie.",
        "text": """
Mnoho ciferníků Connect IQ ukazuje jen hodiny a minuty. Každý placený ciferník Glean umí ukázat sekundy a má nastavení, kterým je vypnete. Zda běží dál, i když máte ruku dole, záleží na displeji vašich hodinek.

## Sekundová ručička

Na těchto analogových cifernících mají sekundy vlastní ručičku:

- [[visare]]: štíhlá sekundová ručička s kulatou protiváhou, která skáče nebo plynule běží, na ciferníku s dvanácti velkými číslicemi.
- [[frost]]: sekundová ručička s protiváhou ve tvaru sněhové vločky, skákající nebo plynulá, nad ciferníkem z ledu.
- [[matare]]: sekundová ručička, která skáče nebo plynule běží po minutové stupnici, nad třemi přístrojovými ukazateli.
- [[atelier]]: malá sekundovka plynule běžící na šesté, ve vlastním subciferníku, jako na společenských hodinkách.
- [[flyg]]: oranžová značka, která obchází okraj se sekundami, na výškoměru pilota.

[[cards:visare,frost,matare]]

## Sekundy v číslicích

Digitální ciferníky dávají sekundy vedle času nebo pod něj: [[kol]] vedle obrovského bílého času na tkaném karbonu, [[knut]] vedle času s číslem týdne a [[datum]] jako živé sekundy u data. [[artefact]] každou sekundu rozbliká neonovou dvojtečku mezi svými digitronovými trubicemi.

[[cards:kol,knut,artefact]]

## Proč se sekundy s rukou dole zastaví

- Na displeji memory-in-pixel, jaký má fēnix 7, fēnix Solar, Forerunner 255 nebo Instinct, běží sekundy pořád: Garmin ciferníku dovolí překreslit každou sekundu malou část displeje, v přísném energetickém rozpočtu.
- Na displeji AMOLED, jaký má Venu, vívoactive 5, Forerunner 165 nebo 970, fēnix 8 nebo epix, jsou sekundy vidět, dokud je displej zapnutý. Always-on displej je vynechá, aby šetřil displej i baterii.

## Kolik sekundy stojí

Na displeji memory-in-pixel velmi málo, protože ciferník překresluje jen malé pole sekund. Pokud chcete z baterie vytěžit každou hodinu, vypněte je v nastavení ciferníku: [[garmin-watch-face-battery-life|ciferníky a baterie vašich hodinek Garmin]] uvádějí další nastavení, na kterých záleží víc.

[[customize-garmin-watch-face|Jak změnit, co ukazuje ciferník]] prochází nastavení ciferníku a stránka [[analog|analogových ciferníků]] ukazuje všechny ciferníky s ručičkami.
""",
    },
    {
        "slug": "garmin-running-watch-face",
        "date": "2026-12-11",
        "title": "Nejlepší ciferníky Garmin pro běžce · Glean",
        "h1": "Ciferníky Garmin pro běžce",
        "description": "Ciferníky pro běh: doba zotavení, VO2 max, tep, Body Battery a aktivita za týden na jednom "
                       "displeji a velké číslice, které přečtete v pohybu.",
        "text": """
Během běhu ukazují hodinky obrazovky aktivity, ne ciferník. Ciferník je to, na co se díváte po zbytek dne: zda jste zregenerovaní, jak jde váš týden, kolik energie vám zbývá na večerní trénink. Tyto ciferníky to dávají na jeden displej.

## Údaje, na kterých běžcům záleží

Na každém ciferníku Glean s údaji může každé místo ukazovat kterýkoli z až dvaceti údajů. Pro běžce jsou užitečné tyto:

- Doba zotavení: hodiny, než budete znovu připraveni na tvrdý trénink.
- VO2 max: míra vaší kondice podle Garminu, na hodinkách, které ji uvádějí.
- Aktuální tep, Body Battery a stres: jak jste na tom dnes.
- Skóre spánku: jak se vydařila minulá noc.
- Minuty intenzity tento týden, dnešní vzdálenost a kroky.

Na současných hodinkách může místo Vzdálenost ukazovat i vzdálenost naběhanou tento týden, počítanou od prvního dne týdne podle vašich hodinek. [[customize-garmin-watch-face|Jak změnit, co ukazuje ciferník]] vysvětluje jak a [[garmin-watch-face-icons-explained|co znamená která ikona]] obrázky vedle údajů.

## Ciferníky postavené na vašich datech

[[lage]] dává každému údaji kolem velkého času verdikt, před vaším tempem, nebo za ním, nad grafem posledních hodin. [[kurva]] kreslí grafy tepu, Body Battery, stresu a tlaku za poslední hodiny, každý s nejvyšší a nejnižší hodnotou. [[vecka]] kreslí váš týden jako sedm sloupců, každý den proti jeho cíli, a dny minulého týdne, které teprve přijdou, v obrysu, takže je vždy co překonat.

[[cards:lage,kurva,vecka]]

## Čitelné v pohybu

Při rozklusu nebo cestě domů má ciferník, který přečtete jedním pohledem, větší cenu než hustě zaplněný. [[tavla]] píše čas číslicemi jako z dopravních značek se čtyřmi údaji velkým písmem; [[ruta]] klade každý údaj na výraznou barevnou dlaždici; [[ringar]] dává tři prstence cíle kolem velkého, klidného času.

[[cards:tavla,ruta,ringar]]

## Každý krok se někde počítá

[[one-more-step]] sčítá vzdálenost, kterou vaše hodinky každý den naměří, do cesty kolem rovníku, 40 075 km, se slavnými vzdálenostmi, které cestou minete: počítají se do ní všechny vaše běhy a procházky.

Průvodci pro [[garmin-forerunner-watch-faces|Forerunner]], [[garmin-forerunner-165-watch-faces|Forerunner 165]] a [[garmin-forerunner-970-watch-faces|Forerunner 970]] ukazují, co se hodí ke kterému displeji.
""",
    },
    {
        "slug": "garmin-analog-watch-face",
        "date": "2026-12-11",
        "title": "Nejlepší analogové ciferníky pro Garmin: ručičky a chytrá data · Glean",
        "h1": "Analogové ciferníky pro Garmin",
        "description": "Analogové ciferníky Connect IQ se skutečnými ručičkami: společenské hodinky, dobře čitelný "
                       "ciferník, přístrojová deska, výškoměr pilota a další, s údaji kolem.",
        "text": """
Analogový ciferník přečtete jedním pohledem, z úhlu ručiček, dřív než přečtete jedinou číslici. Tyto ciferníky jsou nakreslené jako skutečné ciferníky hodinek, každý s vlastním charakterem, a vaše údaje mají po ruce kolem sebe.

## Klasické a společenské

[[atelier]] jsou společenské hodinky pro chytré hodinky: paprskový gilošovaný ciferník, leštěné ručičky dauphine, okénko dne a data a tři subciferníky, s vaším jménem nebo iniciálami pod dvanáctkou. [[parla]] je šperk: perleťový ciferník, ručičky z růžového zlata a broušený kámen u každé hodiny. [[frost]] je zimní ciferník z ledu s křišťálovými indexy a sněhovou vločkou uprostřed, která roste s vašimi kroky.

[[cards:atelier,parla,frost]]

## Dobře čitelné

[[visare]] má dvanáct velkých číslic a dvě ručičky, které si nespletete: krátkou, širokou bílou hodinovou a dlouhou minutovou v barvě. Je udělaný ke čtení bez brýlí.

## Přístroje

[[matare]] je přístrojová deska: tři ukazatele se stupnicemi a ručkami, čtyři údaje v rozích a ručičky v obrysu, aby šlo číst přes všechno. [[flyg]] je výškoměr pilota se širokými bílými ručičkami a vaší výškou v okénkách; má bezplatnou zkušební verzi. [[dack]] je závodní kolo z boku, jehož pneumatika se plní vašimi kroky.

[[cards:matare,flyg,dack]]

## S příběhem

[[natt]] je gotický ciferník s měsícem ve skutečné fázi v okénku na šesté. [[skold]] je kulatý vikingský štít, jehož 24 run se rozsvěcuje jedna po druhé, jak vaše kroky plní cíl.

[[cards:natt,skold,visare]]

## Sekundy a always-on ciferník

Většina těchto ciferníků má sekundovou ručičku, skákající nebo plynulou, nebo vypnutou: [[garmin-watch-face-with-seconds|ciferníky se sekundami]] vysvětlují, kdy běží. Na hodinkách s AMOLED v klidu si každý ponechá úsporný ciferník s ručičkami v obrysu; [[atelier]] rozsvítí jen 1 % displeje.

Stránka [[analog|analogových ciferníků]] je ukazuje všechny pohromadě.
""",
    },
    {
        "slug": "minimalist-garmin-watch-face",
        "date": "2026-12-11",
        "title": "Jednoduché, minimalistické ciferníky pro Garmin · Glean",
        "h1": "Jednoduché, minimalistické ciferníky pro Garmin",
        "description": "Čisté ciferníky Connect IQ bez zbytečností: švýcarská mřížka, velké číslice, "
                       "obzor planety, tři klidné prstence a jak zjednodušit kterýkoli ciferník.",
        "text": """
Minimalistický ciferník ukazuje především čas a všechno ostatní nechává v klidu. Tyto jsou tak nakreslené: každý jeden silný nápad, hodně černé a údaje jen tam, kde si o ně řeknete.

## Čas a málo dalšího

[[stor]] klade hodiny nad minuty číslicemi tak vysokými, jak vaše hodinky dovolí. [[klar]] také skládá čas nad sebe, tak velký, jak displej dovolí, s údajem na každé straně. [[siffra]] dělá číslice tak velké, jak se vejdou na kulatý displej, s ukazatelem na každé straně; má bezplatnou zkušební verzi.

[[cards:stor,klar,siffra]]

## Design, kterého si všimnete

[[gitter]] je mezinárodní typografický styl na zápěstí: šestisloupcová mřížka, tučné hodiny nad minutami ve vaší zvýrazňující barvě, tři údaje v buňkách mřížky. [[horisont]] má přes ciferník vycházející tmavou planetu, jejíž obzor je tenká linka světla, která roste s vašimi kroky, černobíle nebo v jednom ze čtyř odstínů. [[ringar]] dává tři klidné prstence cíle kolem velkého času.

[[cards:gitter,horisont,ringar]]

## Tichý jako papír

Ciferník zdarma, který se čte jako čtečka knih: [[vila]] klade velký patkový čas nad rytinu přesýpacích hodin, jejichž písek se sype, jak chodíte.

[[cards:vila]]

## Zjednodušte kterýkoli ciferník

Každý ciferník Glean vám v nastavení dovolí vypnout údaje jeden po druhém a skrýt sekundy. Méně se čte rychleji a spotřebuje o trochu méně baterie: [[customize-garmin-watch-face|Jak změnit, co ukazuje ciferník]] vysvětluje jak. Stránka [[simple|jednoduchých ciferníků]] je ukazuje všechny pohromadě a [[easy-to-read-garmin-watch-face|dobře čitelné ciferníky]] ty, které jsou udělané ke čtení bez brýlí.
""",
    },
    {
        "slug": "garmin-christmas-tree-watch-face",
        "date": "2026-12-11",
        "updated": "2026-12-19",
        "title": "Vánoční stromek na hodinkách Garmin: jak ho tam dostat · Glean",
        "h1": "Jak dostat vánoční stromek do hodinek Garmin",
        "description": "Vánoční stromek na vašem Garminu za dvě minuty: ciferník, jehož stromek zdobíte chůzí, světýlko "
                       "po světýlku, s hvězdou u cíle a odpočtem do Vánoc.",
        "text": """
Vánoční stromek na Garminu je ciferník: nainstalujete ho z telefonu a hodinky ho nosí, dokud si nevyberete jiný. Tenhle dělá víc, než že jen stojí: stromek si ozdobíte sami, každým krokem.

## Krok za krokem

1. V telefonu otevřete aplikaci Connect IQ Store a zkontrolujte, že jsou nahoře vybrané vaše hodinky.
2. Vyhledejte Gran, nebo tady otevřete [[gran]] a zvolte tlačítko obchodu.
3. Zvolte Instalovat. Gran zaplatíte jednou, přes Garmin; během synchronizace držte hodinky u telefonu.
4. Na hodinkách podržte tlačítko Menu, zvolte Ciferník a vyberte Gran. Na dotykovém Venu nebo vívoactive místo toho podržte prst na samotném ciferníku.

[[cards:gran]]

## Ozdobte stromek, když se hýbete

[[gran]] je smrk v zasněžené noci s 24 světýlky na větvích. Ráno jsou zhasnutá a rozsvěcují se jedno po druhém, jak přibývají kroky; hvězda na špičce se rozsvítí, když dosáhnete denního cíle. Choďte víc a stromek je celý ozdobený; odpočívejte a počká na vás. V nastavení mohou světýlka místo kroků sledovat Body Battery, minuty intenzivní aktivity nebo patra.

## Dny do Vánoc pod stromkem

Gran počítá pod stromkem, vedle dárků, dny do Božího hodu. Umí odpočítávat i do Štědrého dne nebo Silvestra, nebo nechat odpočet vypnutý, a jeho čtyři údaje ukazují tep, počasí, Body Battery a další.

## Podle vás

- Pět motivů: Midnight, Snowfall, Nordic, Gold a Candy
- Světýlka barevná, teple bílá, zlatá nebo modrá
- Padající sníh slabý, hustý nebo žádný, a sníh na větvích nebo ne
- 12 nebo 24 hodin, sekundy a datum zapnuté nebo ne

## Obrovský stromek, nebo stromek ve sněžítku

[[julnatt]] klade velké, dobře čitelné číslice nad obrovský rozsvícený stromek na zasněženém náměstí. [[glob]] uzavírá do sněžítka chaloupku, její vánoční stromek a Santovy saně a má bezplatnou zkušební verzi: nainstalujte ji a celý ciferník běží dva dny, než se rozhodnete. Chcete-li si ho nechat, kupte ho v obchodě nebo si tady vezměte [[unlock|kód k odemčení]].

[[cards:julnatt,glob]]

## Když se stromek neukáže

Ciferník, který zůstane ve frontě nebo se na hodinkách nikdy neobjeví, k nim ještě nedorazil: [[garmin-watch-face-not-showing|ciferník, který se nenainstaluje nebo neukáže]] prochází řešení a [[install-garmin-watch-face|jak nainstalovat ciferník]] každý krok.

## Další na sváteční čas

Saně Santa Clause přes měsíc, sám Santa Claus, rodina sněhuláků a vánoční svetr, který se sám plete, když chodíte: stránka [[christmas|vánočních ciferníků]] je ukazuje všechny.
""",
    },
    {
        "slug": "garmin-new-year-countdown-watch-face",
        "date": "2026-12-19",
        "title": "Ciferníky Garmin s odpočtem do Nového roku: ohňostroj, šampaňské, půlnoc · Glean",
        "h1": "Ciferníky Garmin s odpočtem do Nového roku",
        "description": "Odpočítávejte na Garminu do Nového roku: ohňostroj, který se rozsvěcuje s vašimi kroky, věž ze "
                       "šampaňského, hodiny s římskými číslicemi na půlnoc a ciferník pro vaše předsevzetí.",
        "text": """
Na Silvestra odpočítávají hodinky za vás: celý prosinec dny do Nového roku a na většině těchto ciferníků poslední den hodiny a minuty a pak poslední sekundy do půlnoci. Fungují na kulatých hodinkách Garmin, od fēnixu a Forerunneru po Venu a vívoactive.

## Ohňostroj z vašich údajů

[[salva]] odpálí tři ohňostroje nad nočním městem a každý je ukazatelem: jeho paprsky se rozsvěcují jeden po druhém, jak stoupají kroky, Body Battery nebo tep, a u cíle rozkvete druhým prstencem jisker. Odpočet stojí na střechách, pod velkým, výrazným časem.

[[nyar]] klade velké, dobře čitelné číslice pod silvestrovský ohňostroj nad zasněženým starým městem, s dny do Nového roku, údajem podle výběru a lištou cíle.

[[cards:salva,nyar]]

## Šampaňské o půlnoci

[[bubbel]] je art deco ve zlaté na černé: věž ze sklenek šampaňského, která se s vašimi kroky plní sklenka po sklence, čtyři údaje, elegantní čas a odpočet do Nového roku vedle láhve bublinek.

## Hodinová věž ve dvanáct

[[tolv]] je klasický analogový ciferník na půlnoc: římské číslice se zlatou XII, zlaté ručičky, malý ciferník odpočítávající do Nového roku a konfety padající přes ciferník od deseti minut před půlnocí do jedné v noci.

[[cards:bubbel,tolv]]

## Prskavka, která hoří s vaším dnem

[[bloss]] ohýbá podél okraje prskavku, která dohořívá, jak plyne den, pod zářivým neonovým časem, se třemi poli pro odpočet, tep a kroky.

## Dodržte předsevzetí

[[lofte]] rozkládá celý rok jako hodiny: dvanáct měsíčních kalendářů, ve kterých se rozsvítí každý den, kdy dosáhnete cíle, s vaší sérií a splněnými dny uprostřed. Jako předsevzetí zvolte kroky, patra nebo minuty intenzivní aktivity. Do půlnoci odpočítává do Nového roku; 1. ledna začíná nový rok.

[[cards:bloss,lofte]]

## Po půlnoci

Na Nový rok ukazují Salva, Bubbel, Tolv a Bloss číslice nového roku. Pokud raději chcete vidět něco jiného, místo odpočtu celý rok přijme kterýkoli z jejich dalších údajů. Z [[christmas|vánočních ciferníků]] umí do Silvestra odpočítávat i [[gran]], [[tomte]] a [[snemand]].

## Jak ho nainstalovat

V telefonu otevřete aplikaci Connect IQ Store s vybranými hodinkami, vyhledejte ciferník podle názvu nebo ho otevřete z jeho stránky tady a zvolte Instalovat. [[install-garmin-watch-face|Jak nainstalovat ciferník]] prochází každý krok.
""",
    },
    {
        "slug": "chinese-new-year-garmin-watch-face",
        "date": "2026-12-19",
        "title": "Ciferník na čínský Nový rok pro Garmin: odpočet do lunárního Nového roku 2027 · Glean",
        "h1": "Ciferník na čínský Nový rok pro Garmin",
        "description": "Odpočítávejte na Garminu do lunárního Nového roku 6. února 2027, roku Kozy, pod červenými "
                       "lampiony, s velkými číslicemi, vašimi údaji a lištou cíle.",
        "text": """
Lunární Nový rok 2027 připadá na sobotu 6. února, první den roku Kozy. [[varfest]] k němu odpočítává na vašem Garminu, pod červenými lampiony nad starou uličkou v noci.

[[cards:varfest]]

## Odpočet

Malý lampion a zbývající dny stojí vedle času. Během svátků, od Nového roku po Svátek lampionů patnáctý den, svítí lampion sám; pak ciferník odpočítává do dalšího roku, s daty zabudovanými až do roku 2038, takže je připravený na každý Svátek jara.

## Čas, který se dá přečíst

Čas stojí na jednom řádku, tak širokém, jak dovolí kulatý displej: hodiny bíle, minuty v barvě motivu, každá číslice obtažená, aby zůstala ostrá na lampionech. Datum je v jazyce hodinek, sekundy vedle času a baterie nahoře.

## Vaše údaje

- Dva údaje: odpočet, tep, počasí, kroky, Body Battery, skóre spánku a další, z dvaceti zdrojů
- Lišta cíle pro kroky, patra, minuty intenzivní aktivity, Body Battery, baterii nebo stres
- Čtyři motivy, Gold, Red, Jade a Blossom, nebo obrázek vypnutý pro prostý černý ciferník
- 12 nebo 24 hodin, °C nebo °F

## Jak ho nainstalovat

V telefonu otevřete aplikaci Connect IQ Store s vybranými hodinkami, vyhledejte Varfest nebo ho otevřete z jeho stránky tady a zvolte Instalovat. [[install-garmin-watch-face|Jak nainstalovat ciferník]] prochází každý krok.

## Další sváteční ciferníky

[[christmas|Vánoční ciferníky]] odpočítávají do Vánoc a [[garmin-new-year-countdown-watch-face|ciferníky s odpočtem do Nového roku]] do půlnoci 31. prosince.
""",
    },
]
