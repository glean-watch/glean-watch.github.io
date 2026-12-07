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
]
