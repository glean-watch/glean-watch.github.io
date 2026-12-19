"""Vlastní slova stránek se seznamem, česky: build.py's guide() puts each
under its page's grid; the keys and the syntax are as in en.py."""

PAGES = {
    "christmas": """
## Jak dostat vánoční stromek do hodinek Garmin

Nainstalujte [[gran]] z aplikace Connect IQ Store v telefonu a pak ho vyberte na hodinkách: smrk, jehož 24 světýlek rozsvěcujete kroky, s hvězdou u cíle. [[garmin-christmas-tree-watch-face|Jak dostat vánoční stromek do hodinek Garmin]] to prochází krok za krokem a po Vánocích převezmou štafetu [[garmin-new-year-countdown-watch-face|ciferníky s odpočtem do Nového roku]].

## Odpočítávání do Vánoc

Většina těchto ciferníků odpočítává dny do Vánoc. [[gran]] je ukazuje pod stromečkem, vedle dárků; [[tomte]], [[snemand]], [[julnatt]] a [[glob]] mají na odpočítávání vlastní údaj: malý balíček a počet zbývajících dní. Gran, Tomte a Snemand umí odpočítávat i do Štědrého dne nebo do Silvestra a na Tomte, Snemand, Julnatt a Glob může po svátcích místo odpočítávání zaujmout jiný údaj.

## Obrázek a čas, který se dá přečíst

[[tomte]] je smějící se Santa Claus vedle velkého, jasného času, [[snemand]] rodina sněhuláků v červených šálách. [[julnatt]] staví velké číslice nad obrovský rozsvícený vánoční strom na zasněženém náměstí a [[glob]] uzavírá do sněžítka zasněžený domek a Santovy sáně. Každá číslice má tmavý obrys, takže čas zůstává ostrý na světlech i na sněhu.

## Ciferníky, které se plní pohybem

[[gran]] rozsvěcuje jedno po druhém 24 světýlek na stromečku, jak přibývají vaše kroky, a hvězdu, když dosáhnete cíle. [[kofta]] oblékne hodinky do severského vánočního svetru, jehož pruh se soby se sám plete, očko po očku, když chodíte.

## Nejdřív vyzkoušejte

[[glob]] má bezplatnou zkušební verzi: nainstalujte ji z obchodu Connect IQ Store a celý ciferník běží dva dny, než se rozhodnete. Jak ciferník nainstalovat, ukazuje [[help#install|stránka nápovědy]] (v angličtině).
""",

    "big-numbers": """
## Ke čtení jedním pohledem

Tyto ciferníky dávají čas na první místo, v číslicích tak velkých, jak dovolí kulatý displej: při běhu, na ostrém slunci, z druhého konce místnosti nebo ráno, než si nasadíte brýle. Liší se tím, co ukazují kromě něj.

## Největší číslice

[[siffra]], [[stor]] a [[klar]] staví hodiny nad minuty, takže každá číslice může být dvakrát vyšší, než dovolí jeden řádek. [[gitter]] skládá tentýž sloupec do švýcarské mřížky. [[rad]] a [[tavla]] drží čas na jednom řádku velkými číslicemi, pod ním údaje velkým písmem.

## Velké číslice a vaše data

[[knut]], [[kol]] a [[datum]] spojují velký čas s množstvím údajů: tep, kroky, Body Battery, počasí a další. [[ringar]] přidává tři klidné prstence cílů.

## Analogový ciferník a hodiny dne

[[visare]] je analogový ciferník s dvanácti velkými číslicemi a dvěma ručičkami, které nelze zaměnit. [[dag]] vypíše celý název dne v týdnu a zda je ráno, odpoledne, večer nebo noc.

## Na každém displeji

Na displeji MIP (memory-in-pixel), který se nejlépe čte za denního světla, bývá nejzřetelnější tmavá číslice na světlém pozadí: tak ji tam kreslí [[klar]] a [[stor]] má motiv Paper. Na AMOLED jsou číslice bílé nebo barevné na černé.
""",

    "data": """
## Vše, co kontrolujete, na jednom ciferníku

Datový ciferník obklopí čas čísly, na která se díváte celý den: tepem, kroky, Body Battery, stresem, počasím s nejvyšší a nejnižší teplotou dne, východem a západem slunce, kaloriemi, patry, nadmořskou výškou a na novějších hodinkách i VO2 max a skóre spánku. Na většině těchto ciferníků si každé pole vyberete z až dvaceti zdrojů, nebo ho necháte prázdné.

## Kolik údajů

[[datum]] ukazuje dvanáct, [[lage]] čtrnáct a každé číslo na Lage Pro vám zároveň řekne, zda je dobré: zda jste před svým tempem, nebo za ním. [[karta]] klade osm na tmavou topografickou mapu, [[logg]] sedm řádků, každý s pruhem nebo dvouhodinovým grafem, a [[knut]] šest se dvěma ukazateli cíle a číslem týdne.

## Čitelné na délku paže

[[ruta]] dává každému údaji výraznou barevnou dlaždici s číslem tak velkým, jak dlaždice dovolí, a [[tavla]] a [[rad]] píšou své údaje velkým písmem. [[dygn]] kreslí váš den jako 24hodinový prstenec rozsvícený od východu do západu slunce; [[prognos]] promění teplotu na příštích dvanáct hodin v hřeben kopce.

## Dotkněte se údaje

Na většině těchto ciferníků, na hodinkách s dotykovým displejem, podržte údaj, aby se otevřel celý na hodinkách, nebo datum, aby se otevřel kalendář.
""",

    "instinct": """
## Ciferníky pro černobílý Instinct

Garmin Instinct 3 Solar a Instinct E mají vlastní displej: černobílý, s malým kulatým okénkem vpravo nahoře. Kreslí se pro něj jen málo ciferníků. Tyto ano a každý běží i na kulatých barevných hodinkách.

## Co dělá každý z nich

[[kol]] je taktický datový panel na tkaném karbonu: velmi velký čas, dva obloukové ukazatele, pět údajů a pruh cíle. [[gitter]] klade těžké hodiny nad minuty do šestisloupcové švýcarské mřížky, se třemi údaji v jejích polích. [[flyg]] je letecký výškoměr se širokými ručičkami, s výškou a tlakem v okénkách.

## Kulaté okénko

Ani jeden není barevný ciferník zmenšený násilím: každý je nakreslený znovu pro černobílý displej a každý dává kulatému okénku úkol. Kol v něm ukazuje tep na prstenci, Gitter sekundy a na Flyg se z něj stává buben výšky výškoměru. Vyberte si tmavé na světlém, nebo světlé na černém.

## Nejdřív vyzkoušejte

Každý má bezplatnou zkušební verzi v obchodě Connect IQ Store: celý ciferník na dva dny, na vašich vlastních hodinkách, ještě před koupí.

## Jak stáhnout ciferník do Instinct 3

V telefonu otevřete aplikaci Connect IQ Store s Instinctem vybraným nahoře, vyhledejte Kol, Gitter nebo Flyg a zvolte Instalovat: každý má vedle placené verze bezplatnou zkušební verzi. Na hodinkách podržte tlačítko Menu, zvolte Ciferník a vyberte ho. [[garmin-instinct-watch-faces|Ciferníky pro Garmin Instinct]] říká, na kterých Instinctech každý funguje.
""",

    "halloween": """
## Dýně, hřbitov a měsíc

[[lykt]] promění celý ciferník ve vyřezanou dýni: čas je její úšklebek, v každém oku je údaj a nos se plní vaší Body Battery. [[pumpa]] je dýňové pole za soumraku, na kterém se sedm lampionů rozsvítí jeden po druhém, jak přibývají vaše kroky. [[dimma]] je hřbitov v měsíčním světle, ze kterého se mlha zvedá, jak se vaše Body Battery plní.

## Vyberte si noc

Lykt má pět dýní: klasickou oranžovou, bílou dýni-ducha se studenou modrou září, žhavě červenou, jedovatě zelenou a černou půlnoční dýni. Pole na Pumpa může zůstat za soumraku, nebo přejít do jinovatky, zlata žní, noci či krvavého měsíce, nebo nechat oblohu sledovat slunce. Noc na Dimma může být jasná, s krvavým měsícem, v hodině duchů, v mlze, nebo v modré hodině.

## Všechny jsou zdarma

Všechny tři jsou zdarma v obchodě Connect IQ Store. Měsíc na Pumpa a Dimma ukazuje skutečnou fázi, takže dobře vypadají i dlouho po říjnu.
""",

    "digital": """
## Čas v číslech a kolem něj váš den

Digitální ciferníky píšou čas číslicemi a zbytek staví z vašich dat. Některé jsou o čtení jedním pohledem, jiné o tom, vidět všechno najednou.

## Velké a jasné

[[rad]] a [[tavla]] dávají čas na jeden řádek velkými číslicemi, pod ním údaje velkým písmem. [[kol]] je taktický panel s velmi velkým časem a běží i na černobílém Instinctu.

## Mnoho údajů

[[datum]] ukazuje dvanáct údajů, [[lage]] čtrnáct a u každého řekne, zda je dobrý, [[karta]] osm na topografické mapě a [[knut]] šest s ukazateli cíle. [[ruta]] dává každému výraznou barevnou dlaždici, [[blackline]] přidává pásku kurzu kompasu a [[kurva]] kreslí grafy posledních hodin tepu, Body Battery, stresu a tlaku.

## Den a počasí

[[dygn]] kreslí den jako 24hodinový prstenec rozsvícený od východu do západu slunce a [[prognos]] promění předpověď na příštích dvanáct hodin v krajinu.

## Závody

[[varv]] je obrazovka závodní časomíry, jejíž sektory zfialoví, když splníte cíle, a [[ratt]] střed závodního volantu s patnácti kontrolkami řazení, které se rozsvěcují s vašimi kroky.
""",

    "fun": """
## Ciferníky, které něco dělají, když se hýbete

Zábavné ciferníky promění váš den v obrázek, který se mění. Jděte a něco se stane: [[raket]] letí raketou ze Země na Měsíc a přistane, když splníte cíl kroků, a na [[bana]] auto jednou za hodinu objede okruh. Na [[klotter]] se počmáraná stránka sešitu vybarvuje, jak se plní vaše cíle.

## Vánoce

Tady bydlí většina vánočních ciferníků: Santa Claus na [[tomte]], rodina sněhuláků na [[snemand]], sněžítko na [[glob]], rozsvícený strom nad náměstím na [[julnatt]], stromek, jehož světýlka se plní kroky, na [[gran]] a pletený vánoční svetr na [[kofta]]. Všechny najdete na [[christmas|vánoční stránce]].

## Halloween

[[lykt]] je vyřezaná dýně, ve které má každý otvor svůj úkol, a [[pumpa]] dýňové pole, které se rozzáří, když chodíte. Oba jsou zdarma.
""",

    "nature": """
## Krajina, která sleduje váš den

Na přírodních cifernících je obrázek vašimi daty a čtete ho tak, jak čtete skutečnou krajinu. Na [[fjell]] jsou štíty u snídaně holá skála a sněžná čára sestupuje z hory, jak se plní cíl kroků. Na [[blom]] se osmnáct květů třešně zavírá od konců větví, jak den spotřebovává vaši Body Battery, a každý upustí okvětní lístek do trávy. [[eng]] je levandulové pole a [[lov]] podzimní javorová větev, obě sledují vaši Body Battery, a [[krans]] je věnec dvanácti květů, které se otevírají jeden po druhém, když chodíte.

## Obloha, která sleduje slunce

Fjell, Blom, Eng a Löv malují oblohu barvou hodiny: svítání po východu slunce, modrou přes den, soumrak před západem a hvězdnou noc po něm. Nebo si nechte jednu oblohu celý den.

## Světlo

[[gren]], [[ormbunke]] a [[dyning]] jsou fraktály ze světla: strom z řeřavých uhlíků, zelená kapradina a tyrkysová vlna, každý vedle čistého sloupce s časem, datem a čtyřmi údaji podle vás. [[norrsken]] klade velké, snadno čitelné číslice nad polární záři nad zasněženými horami, s tmavým obrysem, aby zůstaly ostré i na nejjasnější oponě světla.
""",

    "analog": """
## Ručičky a to, co je mezi nimi

Analogové ciferníky si nechávají ručičky a přidávají to, co umí chytré hodinky. [[atelier]] jsou klasické elegantní hodinky s gilošovaným paprskovitým ciferníkem, třemi počítadly a okénkem dne a data, a [[matare]] přístrojová deska se třemi ukazateli se stupnicemi a ručkami, čtyřmi údaji v rozích a obrysovanými ručičkami, čitelnými přes všechno.

## Snadno čitelné

[[visare]] je stvořený ke čtení bez brýlí: dvanáct velkých číslic ve stylu dopravních značek a dvě ručičky, které si nikdy nespletete, hodinová krátká, široká a bílá, minutová dlouhá a barevná.

## Každý se svým příběhem

[[parla]] je perleť a růžové zlato, s broušenými kameny u hodin a perlou, která putuje k vašemu cíli kroků. [[natt]] je gotický, s kostěnými ručičkami, frakturou a měsícem ve skutečné fázi v okénku u šestky. [[frost]] má ledový ciferník s jinovatkou na okraji a sněhovou vločku, která roste s vašimi kroky. [[dack]] je nakreslený jako závodní kolo, jehož pruh na pneumatice se plní kroky, a [[flyg]] je letecký výškoměr s výškou a tlakem v okénkách, který běží i na černobílém Instinctu.
""",

    "simple": """
## Čas a málo dalšího

Jednoduché ciferníky ukazují čas velký a všechno ostatní odklidí z cesty. [[klar]] staví těžké hodiny nad minuty, takže číslice mohou být dvakrát vyšší, než dovolí jeden řádek, s jedním údajem na každé straně a ničím víc. Na displejích MIP je černý na bílém, což se za denního světla čte nejlépe; nastavení to obrátí.

[[stor]] dělá každou číslici vysokou skoro třetinu displeje, bílou na černé nebo tmavou v bílém motivu Paper, abyste ji přečetli z druhého konce místnosti, než si nasadíte brýle. Tenký pruh mezi řádky se plní kroky, takže pokrok je vidět bez čtení.

## Klidné detaily

[[ringar]] obklopí velký, klidný čas třemi prstenci cílů, každý označený vlastní barvou, aby bylo jasné, který je který. [[gitter]] klade těžké hodiny nad minuty do švýcarské šestisloupcové mřížky se třemi údaji v polích a běží i na černobílém Instinctu.
""",

    "geek": """
## Pro ty, kdo čtou kód

[[kod]] ukazuje čas jako diff: minuta, která právě uplynula, odstraněná v červeném řádku, aktuální přidaná v zeleném a vaše údaje jako odrážky, které zezelenají, když splníte cíl. [[tanke]] je terminál, který pořád přemýšlí: vedle spinneru se každou minutu objeví nové sloveso a vaše cíle pod ním visí jako seznam úkolů, který se sám odškrtává.

## Data po terminálovsku

[[logg]] píše pod čas sedm řádků dat neproporcionálním písmem, každý s pruhem deseti políček k cíli nebo s grafem posledních dvou hodin, nad výzvou s nehybným kurzorem. Jeho kurzor nebliká, stejně jako v Tanke: blikání by budilo hodinky každou sekundu.

## HUD ze hry

[[stad]] je HUD ze hry s otevřeným světem nad mapou smyšleného města: pět hvězd za stres, kroky jako peníze, ukazatele zdraví a brnění pro Body Battery a baterii a šipka hráče, která ukazuje na minutu.
""",

    "stylish": """
## Ciferníky k nošení

U stylových ciferníků záleží na tom, jak vypadají, stejně jako na tom, co ukazují. [[glimt]] vás pozdraví, od dobrého rána po dobrou noc podle hodiny, v přechodu od modré přes fialovou do růžové, vaše kroky plní oblouk ve stejných barvách na okraji a čtyři údaje jsou v zaoblených štítcích.

[[horisont]] nechá nad ciferníkem vyjít tmavou planetu. Její horizont je tenká linka světla, která se rozsvěcuje zleva, jak přibývají kroky, se zábleskem na čele jako východ slunce z oběžné dráhy, pod časem v širokém, těžkém písmu.

[[stjarna]] kreslí vaše souhvězdí zvěrokruhu ze skutečných hvězd, každou na jejím skutečném místě a s její skutečnou jasností. Hvězdy jsou vaše Body Battery a hasnou jedna po druhé, jak ji den spotřebovává, a vedle data ukazuje měsíc svou skutečnou fázi.

## Zdarma

[[vila]] je obrazovka, kterou čtečka e-knih ukazuje v klidu: velký čas patkovým písmem nad rytými přesýpacími hodinami, jejichž písek se sype, když chodíte. Je zdarma v obchodě Connect IQ Store.
""",

    "fantasy": """
## Příběhy na zápěstí

Fantasy ciferníky vyprávějí přes váš den malý příběh. Na [[vik]], severské zátoce za soumraku pod větvemi stromu světa, vypluje ráno od západního břehu vikingská loď s pruhovanou plachtou a vesluje přes vodu, jak přicházejí vaše kroky, až u vašeho cíle přistane.

[[skold]] je kulatý vikingský štít z dubových prken se železnou obručí. Na jeho okraji je vyryto 24 run staršího futharku a jedna po druhé se rozžhaví jako uhlíky, jak kroky plní cíl, až hoří celý okraj. Vyberte si holý dub, nebo nátěr: krvavý, havraní, mrazivý či mechový.

[[dimma]] je hřbitov na kopci v noci, kde vrstva mlhy zakryje každý náhrobek, když jste vyčerpaní, a zvedá se, jak se vaše Body Battery obnovuje. Její měsíc ukazuje skutečnou fázi. Dimma je zdarma.
""",

    "retro": """
## Stará technika, nové hodinky

[[artefact]] je historický přístroj v soustružené skříňce: čtyři digitrony Nixie s nerozsvícenými katodami viditelnými za každou číslicí, neonová dvojtečka pulzující každou sekundu, VU metr, jehož ručka sleduje cíl kroků, a neonové kontrolky telefonu, zpráv, budíku a režimu Nerušit. Pět barev digitronů a tři povrchové úpravy skříňky.

[[kust]] píše čas zářícími neonovými trubicemi nad pobřežím při západu slunce, s palmami po obou stranách, a jeho slunce se noří do moře, jak kroky plní cíl.

[[hoppa]] je úroveň z pixel-art hry: zrzavá kočka v červené šále běží k vlajce, když chodíte, a sbírá mince, a pět srdcí nad ní je vaše Body Battery. Splňte cíl a vlajka vyletí nahoru. Číslice se skládají blok po bloku pro každý displej, takže zůstávají dokonale ostré.
""",

    "utility": """
## Ciferníky, které dobře dělají jednu věc

[[siffra]] ukazuje čas tak velký, jaký se vejde na kulatý displej, hodiny nad minutami, s ukazatelem podél každé strany a dvěma údaji, a po západu slunce přejde do noční červené, která ve tmě šetří oči. Má bezplatnou zkušební verzi.

[[dag]] jsou hodiny dne. Vypíšou celý název dne v týdnu velkými písmeny a pod ním, zda je ráno, odpoledne, večer nebo noc, s časem a datem s rokem. Jsou pro každého, komu se pletou dny, a části dne píšou v deseti jazycích.

[[vecka]] ukazuje váš týden jako sedm sloupců, jeden za den, od prvního dne týdne nastaveného v hodinkách. Dny se splněným cílem svítí a dny, které teprve přijdou, ukazují v obrysu tytéž dny z minulého týdne, takže je vždy co překonat. Pod nimi součet týdne, denní průměr a počet dní se splněným cílem.
""",

    "paid": """
## Koupíte jednou

Placený ciferník Glean je jednorázový nákup v obchodě Connect IQ Store, přes Garmin: bez předplatného a každá pozdější aktualizace ciferníku je v ceně. Obchod ukáže cenu před koupí a ciferník se instaluje jako každý jiný, z aplikace Connect IQ v telefonu nebo z obchodu v hodinkách.

## Co má placený ciferník

Většina placených ciferníků vám dovolí vybrat každý údaj z až dvaceti zdrojů, od tepu a Body Battery po počasí, VO2 max a skóre spánku. Mají několik motivů, řídí se 12-, nebo 24hodinovým formátem hodinek, případně vám ho dovolí nastavit, a píšou datum v jazyce hodinek. Na hodinkách s dotykovým displejem podržte údaj, aby se otevřel celý.

## Vyzkoušejte před koupí

Některé placené ciferníky mají i bezplatnou zkušební verzi: celý ciferník na dva dny, na vašich vlastních hodinkách. Najdete je na [[trial|stránce Zkouška zdarma]].
""",

    "trial": """
## Jak funguje bezplatná zkušební verze

Každý z těchto ciferníků má v obchodě Connect IQ Store druhou položku, svou bezplatnou zkušební verzi. Nainstalujte ji a celý ciferník běží na vašich hodinkách dva dny, se všemi nastaveními, abyste viděli, jak se čte na vašem displeji a ve vašem světle, ještě než zaplatíte.

## Po zkušební době

Po dvou dnech ciferník ukáže zamčenou obrazovku bez času, jen s QR kódem stránky pro odemknutí a svým Watch ID. Pokud si ho chcete nechat, kupte ciferník v obchodě Connect IQ Store, nebo si kupte [[unlock|odemykací kód]] na tomto webu a zadejte ho v nastavení zkušební verze v aplikaci Garmin Connect: od té chvíle běží natrvalo, bez přeinstalování.

## Pokud obchod nepřijme vaši platbu

Garmin neprodává placené aplikace v každé zemi. Odemykací kód se místo toho platí přes tento web, takže zkušební verze se stane plným ciferníkem, ať jste kdekoli. Kód je pro jedny hodinky a vytváří se z Watch ID, které ciferník ukazuje.
""",
}
