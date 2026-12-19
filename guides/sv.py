"""The guides in Swedish: guides/en.py's, translated; the syntax is there."""

GUIDES = [
    {
        "slug": "install-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Så installerar du en urtavla på en Garmin-klocka · Glean",
        "h1": "Så installerar du en urtavla på en Garmin-klocka",
        "description": "Installera en Connect IQ-urtavla från telefonen på en minut, byt urtavla på klockan, ändra "
                       "dess inställningar och ta bort de du inte längre bär.",
        "text": """
Varje Garmin-klocka med Connect IQ kan bära en urtavla gjord av någon annan än Garmin: fēnix, epix, Forerunner, Venu, vívoactive, Instinct, Enduro, MARQ med flera. Du installerar den från telefonen, med Garmins app Connect IQ Store, och klockan behåller den sedan.

## Installera en urtavla från telefonen

1. Installera appen Connect IQ Store från App Store eller Google Play och logga in med ditt Garmin-konto: samma som Garmin Connect använder.
2. Kontrollera att din klocka är vald högst upp i appen. Har du flera Garmin-enheter visar butiken bara de urtavlor som fungerar på den valda.
3. Hitta urtavlan på namn i butikens sökning, eller från dess sida här: varje urtavlas sida har en knapp som öppnar den i butiken.
4. Välj Installera. En betald urtavla ber dig först betala, en gång, via Garmin.
5. Håll klockan nära telefonen medan den synkar. Urtavlan dyker upp på klockan när nedladdningen är klar.

## Byt urtavla på klockan

Håll in Menu-knappen på urtavlan och välj menyn för urtavlor; på en Venu eller vívoactive med pekskärm kan du också hålla fingret på själva urtavlan. Bläddra bland de installerade urtavlorna och välj en att bära. Garmins egna urtavlor finns kvar i listan, så du kan alltid gå tillbaka.

## Ändra vad en urtavla visar

En urtavlas inställningar ändras i telefonen, inte på klockan. Öppna klockans installerade urtavlor i appen Connect IQ Store, välj urtavlan och sedan Inställningar. Spara, så tar klockan emot ändringen vid nästa synkning. [[customize-garmin-watch-face|Ändra vad din urtavla visar]] går igenom vad du kan välja.

## Ta bort en urtavla

Välj urtavlan i samma lista över installerade urtavlor i appen och ta bort den. En klocka har plats för ett begränsat antal urtavlor och appar, så det lönar sig att ta bort dem du inte bär längre. En urtavla du har köpt kan installeras igen när som helst, utan att du betalar två gånger.

## Prova innan du betalar

[[siffra]], [[kol]], [[gitter]], [[flyg]] och [[glob]] har var sin gratis provversion i butiken: installera den som vilken urtavla som helst, så går hela urtavlan i två dagar innan du bestämmer dig. För att behålla den köper du urtavlan i butiken, eller en [[unlock|upplåsningskod]] här.

[[cards:siffra,kol,glob]]

## När något visar --

En urtavla visar -- där den ännu inte har något sant att visa: vädret tills klockan har fått en prognos via Garmin Connect i telefonen, soluppgång och solnedgång tills klockan vet var du är. [[help|Hjälpsidan]] (på engelska) förklarar varje fall.

## När en urtavla inte vill installeras

En urtavla som står kvar i kö, eller aldrig dyker upp i listan på klockan, har inte nått den ännu: [[garmin-watch-face-not-showing|en urtavla som inte installeras eller visas]] går igenom lösningarna.
""",
    },
    {
        "slug": "customize-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Ändra vad din Garmin-urtavla visar · Glean",
        "h1": "Så ändrar du vad din Garmin-urtavla visar",
        "description": "Välj värden, färger och klocka på en Connect IQ-urtavla: puls, Body Battery, vädret, "
                       "soluppgång, 12 eller 24 timmar och inställningarna som är värda att känna till.",
        "text": """
De flesta Connect IQ-urtavlor lämnar valen till dig: vilka värden som står var, vilka färger, om sekunderna syns. Garmin sparar valen i telefonen, så att själva urtavlan förblir enkel.

## Var inställningarna finns

1. Öppna appen Connect IQ Store i telefonen, med din klocka vald högst upp.
2. Öppna klockans installerade urtavlor och välj urtavlan.
3. Välj Inställningar, ändra det du vill och spara.
4. Håll klockan nära telefonen: den tar emot ändringen vid nästa synkning.

## Vad du kan välja

På en Glean-urtavla kan varje plats för ett värde visa någon av upp till tjugo källor, eller lämnas tom:

- Puls, steg, kalorier, distans, våningar och intensitetsminuter
- Body Battery, stress, andning och Pulse Ox
- Vädret med dagens högsta och lägsta temperatur, soluppgång och solnedgång
- Lufttryck och höjd
- Återhämtningstid, och på nyare klockor VO2 max och sömnpoäng
- Aviseringar och klockans batteri

Mätare, ringar och bågar tar en källa med ett mål eller en full skala: steg, Body Battery, stress, våningar, intensitetsminuter eller batteri.

## Färger, klockan och sekunderna

De flesta urtavlor har teman eller färgvarianter att välja bland. De betalda urtavlorna som skriver tiden med siffror följer klockans 12- eller 24-timmarsinställning, eller den du väljer; de betalda urtavlorna visar temperaturen i °C eller °F som klockan är inställd, eller som du väljer; och varje betald urtavla har inställningen Sekunder, påslagen från början.

## Håll in ett värde för att öppna det

På en klocka med pekskärm och aktuell programvara håller du fingret på ett värde på en betald Glean-urtavla: klockan öppnar sin egen översikt för värdet, den du annars når genom att bläddra, med alla detaljer. Håll in datumet för att öppna kalendern.

## Urtavlor med mest att välja

[[datum]] har sex värden och två mätare i ringen; [[lage]] sex som vart och ett säger om du ligger i fas, ovanför ett diagram över de senaste timmarna; [[knut]] sex med två målmätare; och [[ruta]] fem, på kraftiga färgrutor. Alla [[data|våra dataurtavlor]] fungerar på samma sätt.

[[cards:datum,lage,ruta]]
""",
    },
    {
        "slug": "garmin-instinct-watch-faces",
        "date": "2026-12-07",
        "title": "Urtavlor för Garmin Instinct 3, Instinct E och Instinct 2 · Glean",
        "h1": "Urtavlor för Garmin Instinct",
        "description": "Connect IQ-urtavlor gjorda för Instincts svartvita skärm och dess runda fönster: vilka som "
                       "fungerar på Instinct 3 Solar, Instinct E och Instinct 2, och hur du provar dem gratis.",
        "text": """
Instincts skärm liknar ingen annan Garmins: svartvit, skuren som en halv åttahörning, med ett litet runt fönster uppe till höger. En urtavla gjord för runda färgskärmar passar inte, och därför fungerar så få Connect IQ-urtavlor alls på en Instinct. [[kol]], [[gitter]] och [[flyg]] ritades för den: var och en lägger sin urtavla runt fönstret och använder det, och var och en finns ljus på svart och mörk på ljust.

[[cards:kol,gitter,flyg]]

## Kol: en stor tid och dina data

[[kol]] är en taktisk urtavla: ett band av kolfiberkypert, tiden så stor som panelen tillåter med sekunder, en stegstapel och tre värden med etiketter. Det runda fönstret bär din puls på en ring, med datumet och en Body Battery-stapel bredvid.

## Gitter: ett schweiziskt rutnät

[[gitter]] sätter timmarna över minuterna i en mycket fet grotesk, minuterna urtagna ur ett svart block och sekunderna ur det runda fönstret, med tre värden i rutnätets celler.

## Flyg: en pilots höjdmätare

[[flyg]] ställer en flygplanshöjdmätare bredvid fönstret, med breda visare för timmar och minuter, och gör fönstret till sin höjdtrumma: din höjd, avläst som en pilot läser den.

## Vilka Instinct

- Instinct 3 Solar 45 mm och 50 mm, Instinct E 40 mm och 45 mm: Garmins butik säljer alla tre urtavlorna, och deras gratis provversioner.
- Instinct 2, Instinct 2S, Instinct 2X Solar och Descent G1: Garmin säljer inga betalda urtavlor för dem, så den gratis provversionen är vägen in. Installera den från butiken, och när dess två dagar har gått behåller en [[unlock|upplåsningskod]] från den här webbplatsen den på din klocka för gott.

Instinct Crossover, där riktiga visare sveper över skärmen, och färgskärmens Instinct 3 AMOLED finns inte på listan ännu.

## Även på runda klockor

Alla tre urtavlorna fungerar också på runda Garmin-klockor i färg, från fēnix och Forerunner till Venu, så urtavlan kan följa med dig till nästa klocka. [[instinct|Instinct-sidan]] visar dem tillsammans, och [[install-garmin-watch-face|så installerar du en urtavla]] går igenom stegen.
""",
    },
    {
        "slug": "garmin-fenix-8-watch-faces",
        "date": "2026-12-07",
        "title": "Urtavlor för Garmin fēnix 8: AMOLED, Solar och Pro · Glean",
        "h1": "Urtavlor för Garmin fēnix 8",
        "description": "Connect IQ-urtavlor för varje fēnix 8: vad som passar AMOLED, Solarns memory-in-pixel-skärm "
                       "och Pro, och vad en urtavla kan göra på den som äldre klockor inte kan.",
        "text": """
Varje Glean-urtavla fungerar på varje fēnix 8: AMOLED i 43, 47 och 51 mm, Solar i 47 och 51 mm och fēnix 8 Pro, MicroLED inräknad, med tactix 8 och quatix 8 som delar deras skärmar. Vilken urtavla som passar din beror först och främst på skärmen.

## På AMOLED

AMOLED visar djup svärta och hela färgregistret, så urtavlor byggda på en bild gör sig bäst där: norrskenet i [[norrsken]], det glödande fraktalträdet i [[gren]], julgranen i [[julnatt]] på ett snöigt torg. När klockan vilar lämnar alltid-på-läget bilden och behåller en sparsam, dämpad version av urtavlan, så att skärmen drar lite.

[[cards:norrsken,gren,julnatt]]

## På Solar

Solarns memory-in-pixel-skärm är alltid på, läses bäst i starkt solljus och har 64 färger. Urtavlor med stora siffror och tydlig kontrast passar den: [[klar]] ritar där en mörk tid på ljus botten, [[stor]] har temat Paper, och [[siffra]] staplar timmarna över minuterna så stora som skärmen tillåter. På den här skärmen fortsätter sekunderna att ticka medan klockan vilar.

[[cards:klar,stor,siffra]]

## Vad fēnix 8 lägger till

- Pekskärm: håll in ett värde på en betald Glean-urtavla så öppnar klockan sin egen översikt för det; håll in datumet för kalendern.
- VO2 max och sömnpoäng, värden som äldre klockor inte kan ge en urtavla.
- Minnet för en genererad bild bakom urtavlan, och därför fungerar våra bildurtavlor bara på nyare klockor.

## Data för leden

En fēnix är en klocka för långa dagar ute, och en dataurtavla samlar allt du kollar på en skärm: [[karta]] lägger sju värden över en mörk topografisk karta, [[knut]] sex med två målmätare och [[lage]] sex som vart och ett säger om du ligger före eller efter, med ett diagram över de senaste timmarna. [[flyg]] läser din höjd som en pilots höjdmätare.

[[cards:karta,knut,lage]]

Varje urtavlas sida listar klockorna den fungerar på, och [[install-garmin-watch-face|så installerar du en urtavla]] går igenom stegen.
""",
    },
    {
        "slug": "body-battery-watch-face",
        "date": "2026-12-07",
        "title": "Garmin-urtavlor som visar Body Battery · Glean",
        "h1": "Garmin-urtavlor som visar Body Battery",
        "description": "Urtavlor som visar din Body Battery: som ett tal, en mätare, ett diagram över de senaste "
                       "timmarna eller en bild som ändras med den, från fallande löv till ett ebbande tidvatten.",
        "text": """
Body Battery är Garmins uppskattning av hur mycket energi du har i reserv, från 0 till 100: den laddas medan du sover och vilar, och töms av aktivitet och stress. Garmins egna urtavlor stoppar in den i ett litet fält, om alls. De här urtavlorna sätter den där du ser den med en blick.

## En bild som är din Body Battery

På de här urtavlorna säger själva bilden hur mycket du har kvar:

- [[lov]]: utvilad har du alla arton löv på grenen, i rött, orange och guld; när dagen gör av med din energi faller de och singlar ner mot kullen nedanför.
- [[blom]]: efter en god natt är varje körsbärsblomma öppen, och de sluter sig en efter en.
- [[eng]]: ett lavendelfält i blom ända till horisonten, som går tillbaka till knopp.
- [[hav]]: på morgonen står vattnet vid dynens fot och drar sig undan under dagen.
- [[fjaril]]: en fjäril i blyinfattat glas vars rutor släcks från vingspetsarna och nedåt. Den är gratis.

[[cards:lov,hav,fjaril]]

## Ett diagram över de senaste timmarna

[[kurva]] ritar Body Battery bredvid puls, stress, lufttryck eller höjd, upp till tolv timmar tillbaka, med periodens högsta och lägsta värde. [[lage]] ritar under tiden ett diagram över de senaste 4, 12 eller 24 timmarna, och [[logg]] ger den en egen rad med en stapel av tio celler.

## En mätare eller en ring

[[kol]] börjar med Body Battery på en av sina två bågar runt kanten, [[datum]] kan lägga den på en mätare i ringen och [[ringar]] på en av sina tre målringar.

[[cards:kurva,kol,ringar]]

## Vilken plats som helst, på varje urtavla

På varje Glean-urtavla med värden kan vilken plats som helst visa Body Battery: välj den i urtavlans inställningar i appen Connect IQ Store. [[customize-garmin-watch-face|Ändra vad din urtavla visar]] förklarar hur. En urtavla visar den på varje klocka som mäter Body Battery.
""",
    },
    {
        "slug": "garmin-forerunner-watch-faces",
        "date": "2026-12-07",
        "title": "Urtavlor för Garmin Forerunner 255, 265, 955 och alla modeller · Glean",
        "updated": "2026-12-11",
        "h1": "Urtavlor för Garmin Forerunner",
        "description": "Connect IQ-urtavlor för varje Forerunner: vad som passar AMOLED på 165, 265, 570, 965 och 970, "
                       "255 och 955 i starkt solljus, och vilka som går på de äldre 245 och 945.",
        "text": """
En Forerunner är en klocka för träning, och urtavlan är det du tittar på mellan passen: tiden, din återhämtning, hur mycket energi dagen har kvar. Varje Glean-urtavla går på Forerunner 70, 165, 170, 255, 265, 570, 955, 965 och 970, i alla storlekar och Music-utgåvor. Vilken som passar din beror först och främst på skärmen.

## På Forerunner med AMOLED

Forerunner 70, 165, 170, 265, 570, 965 och 970 har AMOLED-skärm: djupt svart och hela färgskalan, så urtavlor byggda på en bild gör sig bäst på dem. [[norrsken]] ställer tiden över norrskenet, [[gren]] bredvid ett fraktalt träd av glödande ljus, [[dyning]] bredvid en brytande våg. När klockan vilar lämnar always-on bilden utanför och behåller en sparsam, dämpad version av urtavlan.

[[cards:norrsken,gren,dyning]]

## På 255 och 955

Forerunner 255 och 955 har en memory-in-pixel-skärm: alltid på, lättast att läsa i starkt solljus, med 64 färger. Urtavlor med stora siffror och tydlig kontrast passar den: [[klar]] ritar där en mörk tid på ljus botten, [[stor]] har ett Papper-tema och [[tavla]] ställer fyra värden i stor stil under tiden. På den här skärmen fortsätter sekunderna att ticka medan klockan vilar.

[[cards:klar,stor,tavla]]

## Data för träningsdagar

En dataurtavla samlar det en löpare kollar på en skärm. [[lage]] ger fjorton värden runt en stor tid, och varje värde säger om du ligger före eller efter ditt tempo. [[kurva]] ritar de senaste timmarna av din puls, Body Battery och stress som kurvor. [[ruta]] lägger varje värde på en kraftig färgruta, läsbar på armlängds avstånd. På alla tre kan en plats visa din återhämtningstid, och på nyare Forerunner även VO2 max och sömnpoäng.

[[cards:lage,kurva,ruta]]

## Vad de nyare Forerunner tillför

- Pekskärm: på en Forerunner med pekskärm, håll in ett värde på en betald Glean-urtavla så öppnar klockan sin egen översikt för det; håll in datumet för kalendern.
- VO2 max och sömnpoäng, värden som äldre klockor inte kan ge en urtavla.
- Minnet för en genererad bild bakom urtavlan, och därför behöver våra bildurtavlor en nyare klocka.

## Forerunner 245, 645, 745 och 945

Garmin säljer inga betalda urtavlor för de här klockorna, så våra betalda finns inte i butiken för dem. De gratis gör det: [[vila]], [[sida]], [[fjaril]] och [[lykt]]. Det gör också de kostnadsfria provversionerna av [[siffra]], [[kol]], [[gitter]] och [[flyg]]: installera en från butiken, och när dess två dagar är slut håller en [[unlock|upplåsningskod]] från den här webbplatsen den kvar på din klocka för gott.

[[cards:siffra,kol,vila]]

Varje urtavlas sida listar klockorna den går på, och [[install-garmin-watch-face|så installerar du en urtavla]] går igenom stegen.
""",
    },
    {
        "slug": "garmin-weather-watch-face",
        "date": "2026-12-07",
        "title": "Garmin-urtavlor med väder och prognos · Glean",
        "h1": "Garmin-urtavlor med vädret",
        "description": "Urtavlor som visar vädret: temperaturen, dagens högsta och lägsta, en prognos ritad som ett "
                       "landskap, soluppgång och solnedgång, och varför en urtavla ibland visar --.",
        "text": """
En Garmin-klocka får sitt väder från telefonen: Garmin Connect hämtar prognosen för där du är och lämnar den till klockan när de synkar. En urtavla kan visa allt av det, från temperaturen nu till de kommande tolv timmarna.

## Prognosen som bild

I [[prognos]] är landskapet prognosen: en kulle vars ås är temperaturen de kommande tolv timmarna, den varmaste timmen högst, med regnstreck över timmarna som troligen blir blöta och under den temperaturen om tre, sex och nio timmar. [[dygn]] ritar din dag som en 24-timmarsring, upplyst från soluppgång till solnedgång, under en himmel i timmens färg, med vädret och dagens högsta och lägsta. [[karta]] ger åtta värden över en mörk topografisk karta, vädret bland dem.

[[cards:prognos,dygn,karta]]

## Vädret på en egen plats

Vissa urtavlor har en fast plats för vädret bredvid tiden. [[klar]] visar det vid foten av sin enorma staplade tid, bredvid datumet; [[tavla]] börjar med det på en av sina fyra stora rutor; [[dag]] visar det under veckodagen.

[[cards:klar,tavla,dag]]

## På vilken plats som helst

På varje Glean-urtavla med värden kan en plats visa:

- Vädret: temperaturen nu, med en ikon för himlen
- Dagens prognos för högsta och lägsta, som 19°/9°
- Nästa soluppgång eller solnedgång

Välj dem i urtavlans inställningar; [[customize-garmin-watch-face|Ändra vad din urtavla visar]] förklarar hur. Temperaturerna följer klockans enhet, och de betalda urtavlorna låter dig välja °C eller °F för urtavlan ensam.

## En himmel som följer solen

På [[fjell]], [[hav]], [[eng]], [[blom]] och [[lov]] berättar himlen själv vilken tid på dygnet det är: den går från gryning via dag och skymning till natt efter var solen verkligen står, räknat från din plats.

[[cards:fjell,hav,eng]]

## När vädret visar --

En urtavla visar -- där den inte har något sant att visa, aldrig en gissning. Vädret dyker upp när klockan har fått en prognos: håll telefonen ansluten och Garmin Connect igång, och kontrollera att klockans egen väderöversikt visar det. Soluppgång och solnedgång behöver veta var du är, från vädrets plats eller din senaste aktivitet med GPS. [[help|Hjälpsidan]] förklarar varje fall.
""",
    },
    {
        "slug": "garmin-moon-phase-watch-face",
        "date": "2026-12-07",
        "title": "Garmin-urtavlor med månfas · Glean",
        "h1": "Garmin-urtavlor med månfasen",
        "description": "Urtavlor som visar månen i kvällens verkliga fas, beräknad på klockan: i ett fönster vid sex, "
                       "bredvid datumet, över en kyrkogård, ett pumpafält eller havet.",
        "text": """
Få urtavlor visar månen som den verkligen står i kväll. De här gör det: var och en räknar ut fasen på klockan, bara från datumet, och ritar månen från en tunn skära via fullmåne och tillbaka. Den behöver ingen telefon och ingen uppkoppling, så den stämmer på leden och till sjöss.

## I ett fönster

[[natt]] är en gotisk analog urtavla: benvita visare över en mörk platta och vid sex ett halvrunt fönster mot natthimlen, med månen i sin verkliga fas. [[stjarna]] tänder ditt stjärntecken i verkliga stjärnor med din Body Battery och ställer månen bredvid datumet; always-on behåller dess upplysta kant.

[[cards:natt,stjarna,raket]]

[[raket]] flyger en raket runt urtavlan från jorden till månen medan du går, och landar den bredvid månen, i kvällens fas, när ditt stegmål är nått.

## I ett landskap

- [[hav]]: efter mörkrets inbrott blir himlen Måne, månen över vattnet i sin verkliga fas, med sin ljusgata på havet.
- [[dimma]]: en kyrkogård på en kulle under månen, där dimman lättar när din Body Battery fylls. Den är gratis.
- [[pumpa]]: ett pumpafält under en skördemåne, där lyktorna tänds medan du går. Även den är gratis.

[[cards:hav,dimma,pumpa]]

## Varför månen

En fullmåne lyser upp en nattlöpning eller en sen promenad hem; en nymåne ger den mörkaste himlen för stjärnorna. Fiskare, fotografer och odlare planerar efter den, och vissa vill helt enkelt veta. Varje urtavlas sida listar klockorna den går på, och [[install-garmin-watch-face|så installerar du en urtavla]] går igenom stegen.
""",
    },
    {
        "slug": "easy-to-read-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Lättlästa Garmin-urtavlor: stora siffror, utan glasögon · Glean",
        "h1": "Lättlästa Garmin-urtavlor",
        "description": "Urtavlor du läser utan glasögon, i starkt solljus eller halvsovande: stora siffror, hög kontrast, "
                       "ljusa teman och en dagklocka som säger vilken dag det är.",
        "text": """
En klockskärm är liten, och många urtavlor fyller den med liten text. De här är gjorda för att läsas på armlängds avstånd, med en blick, utan glasögon: stora siffror, enkla former och stark kontrast, och inget på urtavlan som du inte behöver.

## De största siffrorna

[[stor]] ställer timmarna över minuterna, varje rad nästan en tredjedel av skärmens höjd: du läser den tvärs över rummet. [[klar]] staplar dem också, dubbelt så höga som en rad tillåter, med ett värde på var sida. [[siffra]] gör siffrorna så stora som den runda skärmen rymmer, med en mätare längs var sida, och har en kostnadsfri provversion.

[[cards:stor,klar,siffra]]

## Stora siffror och dina data

[[tavla]] sätter tiden på en rad i vägskyltssiffror och under den fyra värden i stor stil på rutor, med dagens mål runt kanten. [[rad]] har samma siffror med två värden i rundade fält. [[ruta]] ger varje värde en kraftig färgruta, varje tal så stort som rutan tillåter.

[[cards:tavla,rad,ruta]]

## Analogt, utan glasögon

[[visare]] har tolv stora siffror runt urtavlan och två visare du inte kan förväxla: en kort, bred vit timvisare och en lång minutvisare i färg. Där en visare korsar ett värde öppnar den sig till en kontur, så att inget döljs.

## En dagklocka

[[dag]] berättar vilken dag det är: veckodagen utskriven över hela skärmen, och under den om det är morgon, eftermiddag, kväll eller natt, med tiden och datumet. Den är gjord för alla som vill veta dagen med en blick, och för den som ställer i ordning en klocka åt en förälder eller en mor- eller farförälder.

[[cards:visare,dag]]

## Ljust eller mörkt

Tavla, Rad, Stor, Visare och Dag har var sitt Papper-tema: mörka siffror på ljus botten, för den som läser bättre så. På en memory-in-pixel-skärm, som på en fēnix Solar, en Forerunner 255 eller en Instinct, läses en ljus botten bäst i starkt solljus. På en AMOLED-skärm läses ljusa siffror på svart bäst i mörker.

## Gör vilken urtavla som helst enklare

Mindre läses fortare. Stäng av de värden du inte behöver i urtavlans inställningar, dölj sekunderna och välj 12 eller 24 timmar; [[customize-garmin-watch-face|Ändra vad din urtavla visar]] förklarar hur. [[big-numbers|Sidan med stora siffror]] visar varje urtavla med stora siffror.
""",
    },
    {
        "slug": "garmin-watch-face-battery-life",
        "date": "2026-12-07",
        "title": "Drar urtavlor batteri på en Garmin? Always-on och batteritid · Glean",
        "h1": "Urtavlor och batteriet i din Garmin",
        "description": "Vad en Connect IQ-urtavla kostar i batteri, vad always-on kostar på en Garmin med AMOLED, och "
                       "inställningarna som gör att klockan räcker längre.",
        "text": """
En urtavla från Connect IQ Store går på din klocka som Garmins egna gör: den ritas en gång i minuten och sover däremellan. Det som avgör batteriet är främst skärmen och sensorerna, inte urtavlan. Men på en klocka med AMOLED betyder en inställning mer än alla andra, och en urtavla kan göra den billigare.

## På en klocka med AMOLED är always-on den stora

En Venu, en vívoactive 5 eller 6, en Forerunner 165, 265, 570, 965 eller 970, en fēnix 8 AMOLED eller en epix tänder själv varje pixel på skärmen. Med always-on håller den en del av dem tända hela dagen och hela natten, och Garmins egna batterisiffror för de här klockorna sjunker tydligt med den påslagen. Du ändrar det i klockans skärminställningar. Avstängd vaknar skärmen när du lyfter handleden och släcks när du sänker den.

## Vad en urtavla ritar medan klockan vilar

Behåller du always-on är det urtavlan som avgör hur mycket av skärmen som lyser. Varje Glean-urtavla ritar en egen always-on-urtavla för det, formgiven och inte bara dämpad: bilden borta, tiden i en tunn vikt, några markeringar. Var och en tänder mindre än en tiondel av skärmens pixlar, och många betydligt färre: [[atelier]] behåller visarna och fyra index i kontur vid 1 %, [[artefact]] sina siffror som tunn tråd vid 1 %, [[fjell]] sin bergssiluett och tiden vid 3 %, [[klar]] sin staplade tid vid 4 %.

[[cards:atelier,artefact,klar]]

## Mörka urtavlor på AMOLED

På en AMOLED-skärm är en svart pixel avstängd, så en mörk urtavla drar mindre än en ljus även när skärmen är vaken. Spara ljusa teman, som våra Papper-teman, till memory-in-pixel-skärmar och starkt solljus, och välj ett mörkt tema på en klocka med AMOLED.

## På en klocka med memory-in-pixel

En fēnix Solar, en Forerunner 255 eller 955, en Instinct eller en Enduro har en skärm som alltid är på och nästan inte kostar något att visa, så där är always-on ingen fråga. En urtavla som visar sekunder vaknar varje sekund för att rita om en liten ruta: Garmin ger den en strikt energibudget för det och stoppar sekunderna om en urtavla går över den. Stäng av sekunderna i urtavlans inställningar för att spara även det.

## Vad mer en urtavla läser

Glean-urtavlor läser det klockan redan har: vädret högst en gång i minuten, kurvor ur klockans egen historik lite i taget. Ingen av dem ber om din position, så ingen av dem slår på GPS.

## Inställningarna som sparar mest

- På AMOLED: always-on av, eller på med en urtavla vars always-on-version är sparsam.
- På AMOLED: ett mörkt tema.
- Sekunderna av, på alla skärmar.
- Lägre ljusstyrka, i klockans egna inställningar.
- Pulse Ox hela dagen, i klockans hälsoinställningar, kostar mer än någon urtavla: ställ den på under sömn, eller av.

[[customize-garmin-watch-face|Ändra vad din urtavla visar]] går igenom en urtavlas inställningar.
""",
    },
    {
        "slug": "garmin-watch-face-icons-explained",
        "date": "2026-12-11",
        "title": "Ikoner och symboler på Garmin-urtavlan förklarade · Glean",
        "h1": "Ikoner och symboler på Garmin-urtavlan förklarade",
        "description": "Vad de små bilderna på en Garmin-urtavla betyder: hjärta, fotspår, låga, blixt, trappa, "
                       "telefon, klocka och måne, och varför ett värde visar --.",
        "text": """
En urtavla har plats för ett tal, inte för ordet som säger vad det är. Därför märker urtavlor varje värde med en liten bild i stället: ett hjärta för puls, fotspår för steg. De flesta urtavlor, Garmins egna inräknade, använder samma slags bilder för samma saker, även om var och en ritar dem på sitt sätt. Här är vad de betyder, så som våra urtavlor ritar dem.

## Värdena

- Ett hjärta: din puls just nu, i slag per minut.
- Fotspår: dagens steg.
- En låga: kalorier förbrända i dag.
- En slingrande väg: dagens distans, i kilometer eller miles efter klockans inställning.
- En trappa: våningar du gått upp i dag.
- Ett stoppur: veckans intensitetsminuter, minuterna med måttlig eller hög aktivitet som Garmin räknar mot ett veckomål.
- En blixt: Body Battery, Garmins uppskattning av din energi i reserv, från 0 till 100.
- Ett huvud med ett kugghjul: stress, från 0 till 100; under 25 är vila.
- Berg: höjd, i meter eller fot.
- En mätartavla: lufttryck.
- Lungor: andning, dina andetag per minut.
- En droppe märkt O2: Pulse Ox, syret i ditt blod.
- Ett timglas: återhämtningstid, timmarna tills du är redo för hård träning igen.
- Ett hjärta med band över: VO2 max, Garmins mått på din kondition.
- En månskära: sömnpoäng, för natten som gick, av 100.

## Vädret och solen

- En sol, moln, regn, snö, åska eller dimma: vädret nu, med temperaturen bredvid.
- En termometer: dagens prognos för högsta och lägsta, skriven som 19°/9°.
- En sol vid horisonten: nästa soluppgång, med sina strålar, eller nästa solnedgång, en halv sol som sjunker under linjen.

## Symbolerna högst upp

Vissa symboler är inga värden utan klockans tillstånd, och en välgjord urtavla visar dem bara när de har något att säga:

- Ett batteri: klockans laddning, dess fyllnad och ofta en procentsats.
- En överstruken Bluetooth-symbol, eller en telefon: telefonen är inte ansluten, så inga aviseringar eller väder kommer in.
- En klocka, ofta med en siffra: aviseringar som väntar.
- En cirkel med ett streck, eller på många urtavlor en månskära: stör ej är på.
- En väckarklocka: ett larm är ställt.

På våra urtavlor betyder en måne alltid sömnpoäng och stör ej är alltid cirkeln med ett streck, så de två blandas aldrig ihop.

## Korta ord i stället för bilder

Några urtavlor märker sina värden med korta ord, som en terminal eller ett instrument: HR för puls, STP steg, CAL kalorier, FLR våningar, BOD Body Battery, STR stress, ELV höjd, PRS lufttryck, TMP temperaturen, SUN soluppgång eller solnedgång, REC återhämtning, SLP sömnpoäng. [[logg]] läses som en terminal; [[blackline]] märker vart och ett av sina sex fält med sin ikon över en avläsning i schablonstil.

[[cards:datum,blackline,matare]]

## När ett värde visar --

Två streck betyder att urtavlan ännu inte har något sant att visa, och den gissar inte: vädret tills klockan har en prognos från telefonen, soluppgång och solnedgång tills den vet var du är, VO2 max tills du har sprungit eller gått utomhus tillräckligt för att Garmin ska kunna räkna ut det. [[help|Hjälpsidan]] förklarar varje fall.

## Välj vad varje plats visar

På varje Glean-urtavla med värden kan varje plats visa vilket som helst av upp till tjugo värden, eller lämnas tom, och dess bild följer det du väljer: [[customize-garmin-watch-face|Ändra vad din urtavla visar]] förklarar hur. Statusikonerna på Garmins egna urtavlor står i klockans egen handbok.
""",
    },
    {
        "slug": "garmin-fenix-9-watch-faces",
        "date": "2026-12-11",
        "title": "Urtavlor för Garmin fēnix 9, fēnix 9 Pro och Pro Solar · Glean",
        "h1": "Urtavlor för Garmin fēnix 9",
        "description": "Connect IQ-urtavlor för varje fēnix 9: AMOLED i 43, 47 och 51 mm, Pro och dess 51 mm-skärm, "
                       "Pro Solars memory-in-pixel-skärm, och hur du byter urtavla.",
        "text": """
Varje Glean-urtavla går på varje fēnix 9: fēnix 9 i 43, 47 och 51 mm, fēnix 9 Pro i 43, 47 och 51 mm och fēnix 9 Pro Solar i 47 och 51 mm. Bland dem finns fyra skärmar, och varje urtavla är ritad för var och en, med typsnitt och siffror gjorda för den storleken i stället för utdragna från en annan.

## Vilken skärm din fēnix 9 har

- fēnix 9 och fēnix 9 Pro, 43 mm: AMOLED, 416 gånger 416 pixlar.
- fēnix 9 47 och 51 mm, och fēnix 9 Pro 47 mm: AMOLED, 454 gånger 454.
- fēnix 9 Pro 51 mm: AMOLED, 466 gånger 466, den största skärmen av alla klockor våra urtavlor går på.
- fēnix 9 Pro Solar 47 och 51 mm: memory-in-pixel, 260 och 280 pixlar, alltid på och bäst i starkt solljus.

## Byt urtavla på en fēnix 9

1. Installera urtavlan från appen Connect IQ Store i telefonen, med din fēnix 9 vald högst upp: [[install-garmin-watch-face|så installerar du en urtavla]] går igenom det.
2. På klockan håller du in MENU-knappen (den mittersta till vänster) på urtavlan och väljer menyn för urtavlor.
3. Bläddra till urtavlan och välj den. Dess inställningar finns i telefonen, i appen Connect IQ Store.

## På AMOLED

Urtavlor byggda på en bild gör sig bäst mot AMOLED-skärmens djupa svärta: norrskenet över snöiga berg i [[norrsken]], fraktalträdet av glödande ljus i [[gren]], den brytande vågen i [[dyning]]. När klockan vilar lämnar always-on bilden och håller en sparsam urtavla tänd, vilket spelar roll på en klocka du bär i flera dagar på fjället: [[garmin-watch-face-battery-life|vad en urtavla kostar i batteri]] förklarar det.

[[cards:norrsken,gren,dyning]]

## På Pro Solar

Pro Solars memory-in-pixel-skärm visar 64 färger och behöver ljus i stället för att göra av med det. Urtavlor med stora siffror och stark kontrast läses bäst på den: [[klar]], [[stor]] med sitt Papper-tema, och [[kol]], en taktisk panel på vävt kolfiber. Här fortsätter sekunderna att ticka med handleden nere.

[[cards:klar,stor,kol]]

## Data för långa dagar ute

En fēnix är gjord för dagar på fjället, och en dataurtavla samlar allt du kollar på en skärm. [[karta]] lägger dina värden och en mätare längs kanten över en mörk topografisk karta; [[lage]] ger varje värde ett omdöme, före eller efter; [[blackline]] har ett levande kursband överst, en kompass på själva urtavlan; och [[flyg]] läser din höjd som en pilots höjdmätare.

[[cards:karta,lage,blackline]]

## Vad fēnix 9 lägger till

- Pekskärm: håll in ett värde på en betald Glean-urtavla så öppnar klockan sin egen översikt för det; håll in datumet för kalendern.
- VO2 max och sömnpoäng som värden, bredvid puls, Body Battery, stress och resten: [[garmin-watch-face-icons-explained|vad varje ikon betyder]].
- Minnet för en genererad bild bakom urtavlan.

Kommer du från en fēnix 8? [[garmin-fenix-8-watch-faces|Urtavlor för fēnix 8]] visar vad som passar den; en urtavla du har köpt går på din nya klocka också, utan att du betalar två gånger.
""",
    },
    {
        "slug": "garmin-venu-watch-faces",
        "date": "2026-12-11",
        "title": "Urtavlor för Garmin Venu 4, Venu 3 och Venu 2 · Glean",
        "h1": "Urtavlor för Garmin Venu",
        "description": "Connect IQ-urtavlor för Venu 4, Venu 3, 3S, Venu 2, 2S och 2 Plus: hur du byter urtavla, "
                       "vilka som passar AMOLED-skärmen och vad always-on kostar.",
        "text": """
Venu är Garmins smartklocka för vardagen, med en ljusstark AMOLED-skärm som visar en urtavla från sin bästa sida. Varje Glean-urtavla går på Venu 4 i 41 och 45 mm, Venu 3 och 3S, och Venu 2, 2S och 2 Plus, var och en ritad för sin egen skärmstorlek.

## Byt urtavla på en Venu

1. Installera urtavlan från appen Connect IQ Store i telefonen, med din Venu vald högst upp: [[install-garmin-watch-face|så installerar du en urtavla]] går igenom det.
2. På klockan håller du fingret på urtavlan, eller öppnar klockans inställningar och väljer menyn för urtavlor.
3. Svep till urtavlan och välj den. Dess inställningar finns i telefonen, i appen Connect IQ Store.

## Urtavlor gjorda för AMOLED

En Venus skärm visar djup svärta och hela färgregistret. [[norrsken]] ställer stora siffror över norrskenet; [[blom]] en körsbärskvist vars blommor är din Body Battery, under en himmel som följer solen; [[glimt]] en mjuk hälsning i en övergång av blått, violett och rosa.

[[cards:norrsken,blom,glimt]]

## Eleganta urtavlor för den mindre Venu

På Venu 4 i 41 mm, Venu 3S och Venu 2S blir en urtavla med fina detaljer som ett smycke. [[parla]] har en urtavla av pärlemor med visare i roséguld och slipade stenar vid timmarna; [[krans]] en krans av rosor som slår ut en blomma för varje tolftedel av ditt stegmål; [[stjarna]] ditt stjärntecken i verkliga stjärnor, med månen i sin verkliga fas.

[[cards:parla,krans,stjarna]]

## Always-on på en Venu

Med always-on håller en Venu en del av skärmen tänd medan du inte tittar, och batteriet tar märkbart snabbare slut. Varje Glean-urtavla ritar en egen sparsam always-on-urtavla, som tänder mindre än en tiondel av skärmens pixlar, och lämnar bilden utanför. Stäng av always-on så vaknar urtavlan när du lyfter handleden. [[garmin-watch-face-battery-life|Urtavlor och batteriet i din Garmin]] går igenom det.

## Håll in

På en Venu 3 eller 4 håller du in ett värde på en betald Glean-urtavla så öppnar klockan sin egen översikt för det, med alla detaljer; håll in datumet för att öppna kalendern. Venu 3 och 4 ger också en urtavla din sömnpoäng och VO2 max.

## Vilka Venu

Den första Venu kör bara de gratis urtavlorna och de gratis provversionerna, eftersom Garmin inte säljer några betalda urtavlor för den. Venu Sq och Venu X1 har rektangulära skärmar, och våra urtavlor är ritade för runda.

När något inte visas som det ska har [[garmin-watch-face-not-showing|en urtavla som inte installeras eller visas]] lösningarna.
""",
    },
    {
        "slug": "garmin-vivoactive-watch-faces",
        "date": "2026-12-11",
        "title": "Urtavlor för Garmin vívoactive 6 och vívoactive 5 · Glean",
        "h1": "Urtavlor för Garmin vívoactive",
        "description": "Connect IQ-urtavlor för vívoactive 6 och vívoactive 5: hur du byter urtavla, urtavlor som "
                       "passar den ljusa AMOLED-skärmen, och vilka som går på vívoactive 4.",
        "text": """
vívoactive 5 och 6 delar samma skärm: en ljusstark, rund AMOLED på 390 gånger 390 pixlar, med pekskärm och två knappar. Varje Glean-urtavla går på båda, ritad för just den skärmen.

## Byt urtavla på en vívoactive 5 eller 6

1. Installera urtavlan från appen Connect IQ Store i telefonen, med din vívoactive vald högst upp: [[install-garmin-watch-face|så installerar du en urtavla]] går igenom det.
2. På klockan håller du fingret på urtavlan, eller öppnar klockans inställningar och väljer menyn för urtavlor.
3. Svep till urtavlan och välj den. Dess inställningar finns i telefonen, i appen Connect IQ Store.

Byts urtavlan inte, eller finns den nya urtavlan inte i listan, har installationen oftast inte nått klockan ännu: [[garmin-watch-face-not-showing|en urtavla som inte installeras eller visas]] har lösningarna.

## Urtavlor för den ljusa skärmen

vívoactives AMOLED får färgerna att glöda. [[lov]] är en lönnkvist vars höstlöv är din Body Battery och faller när dagen gör av med din energi; [[raket]] flyger en raket runt urtavlan till månen medan du går; [[kompis]] har ett litet husdjur vars humör följer din Body Battery.

[[cards:lov,raket,kompis]]

## För varje dag och varje pass

En vívoactive bärs till allt, och de här urtavlorna ger dig dagen med en blick: [[ringar]] lägger tre målringar runt en stor, lugn tid; [[ruta]] lägger dina värden på kraftiga färgrutor, läsbara på armlängds avstånd; [[vecka]] ritar din vecka som sju staplar mot ditt mål.

[[cards:ringar,ruta,vecka]]

## Håll in

Håll in ett värde på en betald Glean-urtavla så öppnar klockan sin egen översikt för det, med alla detaljer; håll in datumet för kalendern.

## Batteri

På en vívoactive med AMOLED är det always-on som avgör batteriet, mer än någon urtavla. Varje Glean-urtavla ritar en egen sparsam always-on-urtavla; med always-on avstängd vaknar urtavlan när du lyfter handleden. [[garmin-watch-face-battery-life|Urtavlor och batteriet i din Garmin]] förklarar det.

## vívoactive 4, 4S och 3 Music

Garmin säljer inga betalda urtavlor för de här klockorna, så våra betalda finns inte i butiken för dem. De gratis urtavlorna gör det, [[vila]], [[sida]], [[fjaril]] och [[lykt]], och likaså de gratis provversionerna av [[siffra]], [[kol]], [[gitter]] och [[flyg]]: när en provversions två dagar har gått behåller en [[unlock|upplåsningskod]] från den här webbplatsen den.
""",
    },
    {
        "slug": "garmin-forerunner-165-watch-faces",
        "date": "2026-12-11",
        "title": "Urtavlor för Garmin Forerunner 165, 170 och 70 · Glean",
        "h1": "Urtavlor för Garmin Forerunner 165",
        "description": "Connect IQ-urtavlor för Forerunner 165 och 165 Music, och 170 och 70 som delar dess skärm: hur "
                       "du byter urtavla och vilka som passar en löparklocka med AMOLED.",
        "text": """
Forerunner 165 gav Garmins billigaste löparklocka en AMOLED-skärm: 390 gånger 390 pixlar, ljusstark och skarp. Forerunner 170 och 70 har samma skärm, och varje Glean-urtavla går på alla tre, Music-utgåvorna inräknade, ritad för den storleken.

## Byt urtavla på en Forerunner 165

1. Installera urtavlan från appen Connect IQ Store i telefonen, med din Forerunner vald högst upp: [[install-garmin-watch-face|så installerar du en urtavla]] går igenom det.
2. På klockan håller du in UP-knappen (där det också står MENU) på urtavlan och väljer menyn för urtavlor.
3. Bläddra till urtavlan och välj den. Dess inställningar finns i telefonen, i appen Connect IQ Store.

## Stort och tydligt mellan passen

På en klocka i den här storleken är en urtavla du läser med en blick mitt i steget värd mycket. [[tavla]] sätter tiden i vägskyltssiffror med fyra värden i stor stil under; [[siffra]] gör siffrorna så stora som den runda skärmen rymmer, och har en gratis provversion; [[klar]] staplar timmarna över minuterna.

[[cards:tavla,siffra,klar]]

## Träningsdata på urtavlan

Ställ en plats på återhämtningstid så ser du när du är redo för hård träning igen; puls, Body Battery och stress visar hur dagen går. [[lage]] ger varje värde ett omdöme, före eller efter; [[kurva]] ritar de senaste timmarna av puls, Body Battery och stress; [[vecka]] ritar din vecka som sju staplar mot ditt mål. [[garmin-running-watch-face|Urtavlor för löpare]] har fler.

[[cards:lage,kurva,vecka]]

## En bild på AMOLED

165:ans skärm gör färgerna rättvisa också: norrskenet i [[norrsken]], fraktalträdet av glödande ljus i [[gren]], neonsolnedgången över havet i [[kust]].

[[cards:norrsken,gren,kust]]

## Pekskärm och batteri

Forerunner 165 har pekskärm: håll in ett värde på en betald Glean-urtavla så öppnar klockan sin egen översikt för det, och håll in datumet för kalendern. Med always-on tar batteriet slut fortare; varje Glean-urtavla ritar en egen sparsam always-on-urtavla, och [[garmin-watch-face-battery-life|urtavlor och batteriet i din Garmin]] förklarar valet.

[[garmin-forerunner-watch-faces|Forerunner-guiden]] tar upp varje annan Forerunner, och [[garmin-forerunner-970-watch-faces|guiden för Forerunner 970]] flaggskeppet.
""",
    },
    {
        "slug": "garmin-forerunner-970-watch-faces",
        "date": "2026-12-11",
        "title": "Urtavlor för Garmin Forerunner 970, 965 och 570 · Glean",
        "h1": "Urtavlor för Garmin Forerunner 970",
        "description": "Connect IQ-urtavlor för Forerunner 970 och för 965 och 570 47 mm som delar dess skärm: hur du "
                       "byter urtavla, dataurtavlor för träning och bilder för AMOLED.",
        "text": """
Forerunner 970 är Garmins flaggskepp bland löparklockorna, med en AMOLED-skärm på 454 gånger 454 pixlar; Forerunner 965 och 570 i 47 mm delar den, och 570 i 42 mm har en på 390 pixlar. Varje Glean-urtavla går på alla, ritad för varje storlek.

## Byt urtavla på en Forerunner 970

1. Installera urtavlan från appen Connect IQ Store i telefonen, med din Forerunner vald högst upp: [[install-garmin-watch-face|så installerar du en urtavla]] går igenom det.
2. På klockan håller du in UP-knappen (där det också står MENU) på urtavlan och väljer menyn för urtavlor; eller håll fingret på själva urtavlan.
3. Bläddra till urtavlan och välj den. Dess inställningar finns i telefonen, i appen Connect IQ Store.

## Data för ett träningsblock

En klocka för seriös träning förtjänar en urtavla som visar var du står. [[lage]] ger varje värde runt sin stora tid ett omdöme: före ditt tempo eller efter, stigande eller fallande. [[knut]] har sex värden, två målmätare och i går, i dag och i morgon inuti en flätad snodd. [[logg]] visar sju rader data, var och en med en stapel mot sitt mål eller en kurva över två timmar.

[[cards:lage,knut,logg]]

Vilken plats som helst kan visa återhämtningstid, VO2 max eller sömnpoäng, värdena 970 kan ge en urtavla som äldre klockor inte kan: [[garmin-watch-face-icons-explained|vad varje ikon betyder]]. [[garmin-running-watch-face|Urtavlor för löpare]] har fler.

## En bild på den stora AMOLED-skärmen

970:ns skärm är stor och skarp nog för en urtavla byggd på en bild: norrskenet i [[norrsken]], den brytande vågen av blågrönt ljus i [[dyning]], fraktalormbunken i [[ormbunke]].

[[cards:norrsken,dyning,ormbunke]]

## Pekskärm och batteriet

Håll in ett värde på en betald Glean-urtavla så öppnar klockan sin egen översikt för det; håll in datumet för kalendern. Med always-on tar batteriet slut fortare, så varje Glean-urtavla ritar en egen sparsam always-on-urtavla: [[garmin-watch-face-battery-life|urtavlor och batteriet i din Garmin]] förklarar det.

[[garmin-forerunner-watch-faces|Forerunner-guiden]] tar upp varje annan Forerunner, och [[garmin-forerunner-165-watch-faces|guiden för Forerunner 165]] den mindre AMOLED-modellen.
""",
    },
    {
        "slug": "garmin-fenix-7-epix-watch-faces",
        "date": "2026-12-11",
        "title": "Urtavlor för Garmin fēnix 7 och epix (Gen 2, Pro) · Glean",
        "h1": "Urtavlor för Garmin fēnix 7 och epix",
        "description": "Connect IQ-urtavlor för fēnix 7, 7S, 7X och Pro, och epix Gen 2 och epix Pro: hur du byter "
                       "urtavla, vad som passar memory-in-pixel och AMOLED, och data på den.",
        "text": """
fēnix 7 och epix (Gen 2) är samma klocka med två slags skärmar: fēnix 7 med en memory-in-pixel-skärm, alltid på och bäst i solljus, epix med AMOLED. Varje Glean-urtavla går på alla, från fēnix 7S till epix Pro 51 mm, ritad för varje skärm.

## Vilken skärm din har

- fēnix 7S och 7S Pro: memory-in-pixel, 240 pixlar.
- fēnix 7 och 7 Pro: memory-in-pixel, 260 pixlar.
- fēnix 7X och 7X Pro, med Enduro 2 och tactix 7: memory-in-pixel, 280 pixlar.
- epix Pro 42 mm: AMOLED, 390 pixlar. epix (Gen 2) och epix Pro 47 mm: 416. epix Pro 51 mm: 454.

## Byt urtavla

1. Installera urtavlan från appen Connect IQ Store i telefonen, med din klocka vald högst upp: [[install-garmin-watch-face|så installerar du en urtavla]] går igenom det.
2. På klockan håller du in MENU-knappen (den mittersta till vänster) på urtavlan och väljer menyn för urtavlor.
3. Bläddra till urtavlan och välj den. Dess inställningar finns i telefonen, i appen Connect IQ Store.

## På en fēnix 7

Memory-in-pixel visar 64 färger och läses bäst i starkt ljus, så urtavlor med stora siffror och stark kontrast passar den, och sekunderna fortsätter att ticka med handleden nere. [[klar]] ritar en mörk tid på ljus botten; [[blackline]] är ett taktiskt instrument med ett levande kursband, en kompass tvärs över urtavlans överkant; [[fjell]] är ett berg som fylls med snö medan du rör dig, under en himmel som följer solen.

[[cards:klar,blackline,fjell]]

## På en epix

epixens AMOLED får en bild att glöda: norrskenet i [[norrsken]], den gotiska urtavlan i [[natt]] med månen i sin verkliga fas, fraktalträdet av glödande ljus i [[gren]]. När den vilar håller always-on en sparsam urtavla tänd och lämnar bilden utanför: [[garmin-watch-face-battery-life|vad en urtavla kostar i batteri]] förklarar det.

[[cards:norrsken,natt,gren]]

## Datafälten

En fēnix visar mycket, och en dataurtavla lägger upp det så att du kan läsa det: [[datum]] ställer sina värden runt en stor, tydlig tid; [[karta]] lägger dina värden och en mätare längs kanten över en mörk topografisk karta; [[kol]] ger en mycket stor tid, två bågmätare och fem värden på vävt kolfiber. Varje värde är märkt med sin ikon: [[garmin-watch-face-icons-explained|vad varje ikon betyder]].

[[cards:datum,karta,kol]]

## Pekskärm på fēnix 7 och epix

Båda har pekskärm: håll in ett värde på en betald Glean-urtavla så öppnar klockan sin egen översikt för det; håll in datumet för kalendern. Byter du till en fēnix 8 eller 9 senare? En urtavla du har köpt följer med dig: se [[garmin-fenix-8-watch-faces|fēnix 8]] och [[garmin-fenix-9-watch-faces|fēnix 9]].
""",
    },
    {
        "slug": "garmin-watch-face-not-showing",
        "date": "2026-12-11",
        "title": "Garmin-urtavlan visas inte, installeras inte eller står i kö · Glean",
        "h1": "När en Garmin-urtavla inte installeras, visas eller byts",
        "description": "Vad du gör när en Connect IQ-urtavla står i kö, inte installeras, inte finns i listan på "
                       "klockan, inte går att byta, visar -- eller visar en IQ-symbol.",
        "text": """
En urtavla går från appen Connect IQ Store, via Garmin Connect och Bluetooth, till klockan. När en urtavla inte dyker upp har ett av de stegen inte skett ännu. Här är de vanliga orsakerna, i den ordning det lönar sig att kontrollera dem.

## Står i kö, eller installeras inte

En urtavla som står i kö väntar på att klockan ska synka. Den går över nästa gång klockan synkar med Garmin Connect i telefonen.

1. Håll klockan nära telefonen, med Bluetooth på.
2. Öppna Garmin Connect i telefonen och synka klockan för hand: dra ner på huvudskärmen, eller använd synkknappen på enhetens sida.
3. Låt Garmin Connect vara öppen tills synkningen är klar; en urtavla tar en minut eller två.
4. Står den fortfarande i kö? Starta om klockan och telefonen och synka igen.

Båda apparna bör vara uppdaterade, och klockans programvara också: en äldre version av appen Connect IQ Store eller av programvaran är en vanlig orsak.

## Urtavlan finns inte i listan på klockan

Öppna listan över urtavlor från urtavlan (håll in MENU eller UP och välj menyn för urtavlor, eller håll fingret på urtavlan på en klocka med pekskärm). Finns den nya urtavlan inte där har installationen inte nått klockan: synka som ovan. Kontrollera också att enheten som är vald högst upp i appen Connect IQ Store är klockan du bär: med flera Garmin-enheter kan en urtavla hamna på den andra.

## Klockan är full

En klocka rymmer ett begränsat antal urtavlor, appar och widgetar. När den är full får inte en ny plats. Öppna klockans installerade urtavlor i appen Connect IQ Store och ta bort dem du inte bär längre, och synka sedan. En urtavla du har köpt kan installeras igen när som helst, utan att du betalar två gånger.

## Urtavlan byts inte

Urtavlan du väljer på klockan är den den bär. Byter den tillbaka, eller rör sig listan inte, starta om klockan. På en klocka med pekskärm, kontrollera att pekskärmen inte är låst.

## Inställningar som inte går igenom

En urtavlas inställningar sparas i telefonen och går till klockan vid nästa synkning. Spara i appen Connect IQ Store, håll klockan nära och synka. Syns de ändå inte, byt till en annan urtavla och tillbaka, så läser urtavlan in sina inställningar igen.

## Urtavlan har frusit, eller visar en IQ-symbol

En urtavla som har stannat, eller bokstäverna IQ med ett utropstecken där urtavlan borde vara, betyder att urtavlan har stött på ett fel. Starta om klockan först. Händer det igen, se efter i butiken om det finns en uppdatering av urtavlan, och finns ingen, skriv till dess utvecklare via kontakten på dess sida i butiken, som [[help#contact|hjälpsidan]] förklarar: vi rättar det som rapporteras.

## Ett värde visar --

Det är urtavlan som är ärlig, inte trasig: den har inget sant att visa ännu. Vädret dyker upp när klockan har en prognos från telefonen; soluppgång och solnedgång när den vet var du är. [[help|Hjälpsidan]] förklarar varje fall, och [[garmin-watch-face-icons-explained|vad varje ikon betyder]] resten av urtavlan.

## En provversion visar Trial over

En gratis provversion kör hela urtavlan i två dagar, låser sig sedan och visar en QR-kod. För att behålla urtavlan köper du den i butiken eller skaffar en [[unlock|upplåsningskod]] här.
""",
    },
    {
        "slug": "garmin-sunrise-sunset-watch-face",
        "date": "2026-12-11",
        "title": "Garmin-urtavlor med tider för soluppgång och solnedgång · Glean",
        "h1": "Garmin-urtavlor med soluppgång och solnedgång",
        "description": "Urtavlor som visar soluppgång och solnedgång: som en tid på valfri plats, en dagsljusring "
                       "på 24 timmar, en dagsljusbåge, en himmel efter solen, gyllene timmen.",
        "text": """
Din Garmin vet när solen går upp och ner där du är, och en urtavla kan visa det: som tiden för nästa soluppgång eller solnedgång, som hela dagens ljus ritat runt urtavlan, eller som en himmel i timmens färg. Det behövs ingen GPS: urtavlan använder platsen för klockans väder, eller för din senaste aktivitet.

## Hela dagens ljus

[[dygn]] ritar din dag som en 24-timmarsring med middag överst, dagens dagsljus varmt upplyst från soluppgång till solnedgång och solen stående vid klockslaget just nu, med dagens soluppgång och solnedgång längst ner, eller dagsljuset som är kvar. [[blackline]] har en dagsljusbåge längs sin nedre kant som fylls från soluppgång till solnedgång, under ett levande kursband.

[[cards:dygn,blackline]]

## En himmel som följer solen

I de här landskapen berättar himlen själv var solen står: gryning, dag, skymning och natt, räknat från din plats, aldrig bara från klockan.

- [[fjell]]: ett berg som fylls med snö medan du rör dig.
- [[hav]]: en vik vars tidvatten är din Body Battery, med månen över vattnet efter mörkrets inbrott.
- [[eng]], [[blom]] och [[lov]]: ett lavendelfält, en körsbärskvist och en lönnkvist.

[[cards:fjell,hav,eng]]

## Nästa soluppgång eller solnedgång på valfri plats

På varje Glean-urtavla med värden kan vilken plats som helst visa nästa soluppgång eller solnedgång: på morgonen den kommande solnedgången, efter mörkrets inbrott nästa soluppgång, märkt med en sol vid horisonten. Välj den i urtavlans inställningar: [[customize-garmin-watch-face|Ändra vad din urtavla visar]] förklarar hur. [[siffra]] byter dessutom sina siffror till nattrött efter solnedgången, för att skona ögonen i mörkret.

## Gyllene timmen och blå timmen

För fotografer är [[ljus]] en widget för själva ljuset: en nedräkning till gyllene timmen och blå timmen i översikten, dagens ljus runt urtavlan och en kompass mot solnedgången.

[[cards:ljus,siffra]]

## När soluppgången visar --

En urtavla visar -- tills den vet var du är, i stället för att gissa. Låt klockan ta emot vädret via Garmin Connect i telefonen, eller spela in en aktivitet utomhus med GPS, så dyker tiderna upp. [[help|Hjälpsidan]] förklarar det.
""",
    },
    {
        "slug": "garmin-watch-face-with-seconds",
        "date": "2026-12-11",
        "title": "Garmin-urtavlor med sekunder och sekundvisare · Glean",
        "h1": "Garmin-urtavlor med sekunder",
        "description": "Urtavlor med sekunder i siffror eller en svepande sekundvisare: varför sekunderna stannar på "
                       "vissa skärmar när du sänker handleden, och vad de kostar i batteri.",
        "text": """
Många Connect IQ-urtavlor visar bara timmar och minuter. Varje betald Glean-urtavla kan visa sekunderna, och har en inställning för att stänga av dem. Om de fortsätter att gå med handleden nere beror på klockans skärm.

## En sekundvisare

På de här analoga urtavlorna har sekunderna en egen visare:

- [[visare]]: en smal sekundvisare med en rund motvikt som tickar eller sveper, på en urtavla med tolv stora siffror.
- [[frost]]: en sekundvisare med en snöflinga som motvikt, tickande eller svepande, över en urtavla av is.
- [[matare]]: en sekundvisare som tickar eller sveper runt en minutskala, över tre instrumentmätare.
- [[atelier]]: små sekunder som sveper vid sex, i en egen subdial, som på en dressklocka.
- [[flyg]]: en orange markör som vandrar runt kanten med sekunderna, på en pilots höjdmätare.

[[cards:visare,frost,matare]]

## Sekunder i siffror

Digitala urtavlor ställer sekunderna bredvid eller under tiden: [[kol]] bredvid en enorm vit tid på vävt kolfiber, [[knut]] bredvid tiden med veckonumret, och [[datum]] med levande sekunder vid datumet. [[artefact]] pulserar neonkolonet mellan sina nixierör varje sekund.

[[cards:kol,knut,artefact]]

## Varför sekunderna stannar med handleden nere

- På en memory-in-pixel-skärm, som på en fēnix 7, en fēnix Solar, en Forerunner 255 eller en Instinct, går sekunderna hela tiden: Garmin låter en urtavla rita om en liten del av skärmen varje sekund, inom en strikt energibudget.
- På en AMOLED-skärm, som på en Venu, en vívoactive 5, en Forerunner 165 eller 970, en fēnix 8 eller en epix, syns sekunderna medan skärmen är vaken. Always-on-skärmen lämnar dem utanför, för att skona skärmen och batteriet.

## Vad sekunder kostar

Mycket lite på en memory-in-pixel-skärm, eftersom en urtavla bara ritar om sekundernas lilla ruta. Vill du ha varenda timme av batteriet, stäng av dem i urtavlans inställningar: [[garmin-watch-face-battery-life|urtavlor och batteriet i din Garmin]] har de andra inställningarna som betyder mer.

[[customize-garmin-watch-face|Ändra vad din urtavla visar]] går igenom en urtavlas inställningar, och sidan med [[analog|analoga urtavlor]] visar varje urtavla med visare.
""",
    },
    {
        "slug": "garmin-running-watch-face",
        "date": "2026-12-11",
        "title": "De bästa Garmin-urtavlorna för löpare · Glean",
        "h1": "Garmin-urtavlor för löpare",
        "description": "Urtavlor för löpning: återhämtningstid, VO2 max, puls, Body Battery och veckans aktivitet "
                       "på en skärm, och stora siffror du kan läsa i farten.",
        "text": """
Under ett löppass visar klockan sina aktivitetsskärmar, inte urtavlan. Urtavlan är det du tittar på resten av dagen: om du har återhämtat dig, hur veckan går, hur mycket energi du har kvar till kvällens pass. De här urtavlorna samlar det på en skärm.

## Värdena som spelar roll för en löpare

På varje Glean-urtavla med värden kan varje plats visa vilket som helst av upp till tjugo värden. För en löpare är de användbara:

- Återhämtningstid: timmarna tills du är redo för hård träning igen.
- VO2 max: Garmins mått på din kondition, på klockor som rapporterar det.
- Puls just nu, och Body Battery och stress, för hur redo du är i dag.
- Sömnpoäng, för hur natten gick.
- Veckans intensitetsminuter, dagens distans och steg.

På aktuella klockor kan en Distans-plats också visa veckans löpdistans, räknad från klockans första veckodag. [[customize-garmin-watch-face|Ändra vad din urtavla visar]] förklarar hur, och [[garmin-watch-face-icons-explained|vad varje ikon betyder]] bilderna bredvid dem.

## Urtavlor byggda på dina data

[[lage]] ger varje värde runt sin stora tid ett omdöme, före ditt tempo eller efter, ovanför ett diagram över de senaste timmarna. [[kurva]] ritar puls, Body Battery, stress och lufttryck över de senaste timmarna, var och en med sitt högsta och lägsta. [[vecka]] ritar din vecka som sju staplar, varje dag mot sitt mål, med förra veckans kommande dagar i kontur, så att det alltid finns något att slå.

[[cards:lage,kurva,vecka]]

## Läsbar i farten

På en uppvärmningsjogg eller promenaden hem är en urtavla du läser med en blick värd mer än en tät. [[tavla]] sätter tiden i vägskyltssiffror med fyra värden i stor stil; [[ruta]] lägger varje värde på en kraftig färgruta; [[ringar]] lägger tre målringar runt en stor, lugn tid.

[[cards:tavla,ruta,ringar]]

## Varje steg räknas någonstans

[[one-more-step]] lägger ihop distansen klockan mäter varje dag till en resa runt ekvatorn, 40 075 km, med kända sträckor att passera på vägen: alla dina löprundor och promenader räknas.

Guiderna för [[garmin-forerunner-watch-faces|Forerunner]], [[garmin-forerunner-165-watch-faces|Forerunner 165]] och [[garmin-forerunner-970-watch-faces|Forerunner 970]] visar vad som passar varje skärm.
""",
    },
    {
        "slug": "garmin-analog-watch-face",
        "date": "2026-12-11",
        "title": "Analoga urtavlor för Garmin: klassiska visare, smarta data · Glean",
        "h1": "Analoga urtavlor för Garmin",
        "description": "Analoga Connect IQ-urtavlor med riktiga visare: en dressklocka, en lättläst urtavla, en "
                       "instrumentpanel, en pilots höjdmätare med mera, med värden runt dem.",
        "text": """
En analog urtavla läses med en blick, av visarnas vinkel, innan du har läst en enda siffra. De här urtavlorna är ritade som riktiga urtavlor, var och en med sin egen karaktär, och har dina värden nära till hands runt sig.

## Klassiskt och elegant

[[atelier]] är en dressklocka för en smartklocka: en guillocherad urtavla med solstrålemönster, polerade dauphinevisare, ett fönster för veckodag och datum och tre subdialer, med ditt namn eller dina initialer under tolv. [[parla]] är ett smycke: en urtavla av pärlemor, visare i roséguld och en slipad sten vid varje timme. [[frost]] är en vinterurtavla av is med kristallindex och en snöflinga i mitten som växer med dina steg.

[[cards:atelier,parla,frost]]

## Lättläst

[[visare]] har tolv stora siffror och två visare du inte kan förväxla: en kort, bred vit timvisare och en lång minutvisare i färg. Den är gjord för att läsas utan glasögon.

## Instrument

[[matare]] är en instrumentpanel: tre mätare med skalor och nålar, fyra värden i hörnen och visare i kontur som går att läsa över alltihop. [[flyg]] är en pilots höjdmätare, med breda vita visare och din höjd i sina fönster; den har en gratis provversion. [[dack]] är ett racinghjul sett från sidan, vars däck fylls med dina steg.

[[cards:matare,flyg,dack]]

## Med en berättelse

[[natt]] är en gotisk urtavla med månen i sin verkliga fas i ett fönster vid sex. [[skold]] är en rund vikingasköld vars 24 runor tänds en efter en när dina steg fyller sitt mål.

[[cards:natt,skold,visare]]

## Sekunder, och always-on-urtavlan

De flesta av de här urtavlorna har en sekundvisare, tickande eller svepande, eller avstängd: [[garmin-watch-face-with-seconds|urtavlor med sekunder]] förklarar när den går. På en klocka med AMOLED i vila behåller var och en en sparsam urtavla, med visarna i kontur; [[atelier]] tänder bara 1 % av skärmen.

Sidan med [[analog|analoga urtavlor]] visar dem alla tillsammans.
""",
    },
    {
        "slug": "minimalist-garmin-watch-face",
        "date": "2026-12-11",
        "title": "Enkla, minimalistiska urtavlor för Garmin · Glean",
        "h1": "Enkla, minimalistiska urtavlor för Garmin",
        "description": "Rena Connect IQ-urtavlor: ett schweiziskt rutnät, stora siffror, "
                       "en planets horisont, tre lugna ringar, och hur du förenklar vilken urtavla som helst.",
        "text": """
En minimalistisk urtavla visar tiden först och håller allt annat tyst. De här är ritade så: en stark idé var, mycket svart och värden bara där du ber om dem.

## Tiden, och lite till

[[stor]] ställer timmarna över minuterna i siffror så höga som din klocka tillåter. [[klar]] staplar också tiden, så stor som skärmen tillåter, med ett värde på var sida. [[siffra]] gör siffrorna så stora som den runda skärmen rymmer, med en mätare längs var sida; den har en gratis provversion.

[[cards:stor,klar,siffra]]

## Design du lägger märke till

[[gitter]] är den internationella typografiska stilen på handleden: ett rutnät med sex kolumner, feta timmar över minuterna i din accentfärg, tre värden i rutnätets celler. [[horisont]] har en mörk planet som stiger över urtavlan, dess horisont en tunn ljuslinje som växer med dina steg, i svartvitt eller en av fyra toner. [[ringar]] lägger tre lugna målringar runt en stor tid.

[[cards:gitter,horisont,ringar]]

## Stilla som papper

Två gratis urtavlor läses som en läsplatta: [[sida]] skriver ut tiden som en mening i en boktypsserif, "It is a quarter to noon", och [[vila]] ställer en stor tid i serif över ett graverat timglas vars sand rinner medan du går.

[[cards:sida,vila]]

## Gör vilken urtavla som helst enklare

Varje Glean-urtavla låter dig stänga av sina värden, ett i taget, i sina inställningar, och dölja sekunderna. Mindre läses fortare och drar lite mindre batteri: [[customize-garmin-watch-face|Ändra vad din urtavla visar]] förklarar hur. Sidan med [[simple|enkla urtavlor]] visar dem alla tillsammans, och [[easy-to-read-garmin-watch-face|lättlästa urtavlor]] de som är gjorda för att läsas utan glasögon.
""",
    },
    {
        "slug": "garmin-christmas-tree-watch-face",
        "date": "2026-12-11",
        "updated": "2026-12-19",
        "title": "Julgran på Garmin: så får du en julgran på din Garmin-klocka · Glean",
        "h1": "Så får du en julgran på din Garmin-klocka",
        "description": "En julgran på din Garmin på två minuter: en urtavla vars gran du klär medan du går, ljus för ljus, "
                       "med en stjärna vid ditt mål och nedräkning till jul.",
        "text": """
En julgran på din Garmin är en urtavla: du installerar den från telefonen, och klockan bär den tills du väljer en annan. Den här gör mer än att bara stå där: granen klär du själv, med varje steg du tar.

## Steg för steg

1. Öppna appen Connect IQ Store i telefonen och kontrollera att din klocka är vald högst upp.
2. Sök efter Gran, eller öppna [[gran]] här och välj knappen till butiken.
3. Välj Installera. Gran betalar du en gång, via Garmin; håll klockan nära telefonen medan den synkar.
4. Håll in Menu-knappen på klockan, välj Urtavla och välj Gran. På en Venu eller vívoactive med pekskärm håller du i stället fingret på själva urtavlan.

[[cards:gran]]

## Klä granen medan du rör dig

[[gran]] är en gran en snöig natt med 24 ljus i grenarna. På morgonen är de släckta och tänds ett i taget när stegen blir fler; stjärnan i toppen tänds när du når ditt dagsmål. Gå mer och granen är helt klädd; vila och den väntar på dig. I inställningarna kan ljusen följa Body Battery, intensitetsminuter eller våningar i stället för steg.

## Dagarna till jul under granen

Gran räknar under granen, bredvid paketen, dagarna till juldagen. Den kan också räkna till julafton eller nyårsafton, eller låta nedräkningen vara av, och dess fyra värden visar puls, vädret, Body Battery och mer.

## Gör den till din

- Fem teman: Midnight, Snowfall, Nordic, Gold och Candy
- Ljus i många färger, varmvitt, guld eller blått
- Fallande snö lätt, tät eller ingen, och snö på grenarna eller inte
- 12 eller 24 timmar, sekunder och datum på eller av

## En jättegran, eller en gran i en snöglob

[[julnatt]] sätter stora, lättlästa siffror över en jättelik upplyst gran på ett snöigt torg. [[glob]] rymmer en stuga, dess julgran och tomtens släde i en snöglob, och har en gratis provversion: installera den så går hela urtavlan i två dagar innan du bestämmer dig. Vill du behålla den köper du den i butiken eller hämtar en [[unlock|upplåsningskod]] här.

[[cards:julnatt,glob]]

## När granen inte syns

En urtavla som blir kvar i kö, eller aldrig dyker upp på klockan, har inte nått fram än: [[garmin-watch-face-not-showing|en urtavla som inte installeras eller syns]] går igenom lösningarna, och [[install-garmin-watch-face|så installerar du en urtavla]] varje steg.

## Mer för säsongen

Tomtens släde över månen, tomten själv, en snögubbsfamilj och en jultröja som stickar sig själv medan du går: sidan med [[christmas|julurtavlor]] visar dem alla.
""",
    },
    {
        "slug": "garmin-new-year-countdown-watch-face",
        "date": "2026-12-19",
        "title": "Urtavlor för Garmin med nedräkning till nyår: fyrverkerier, champagne, midnatt · Glean",
        "h1": "Urtavlor för Garmin med nedräkning till nyår",
        "description": "Räkna ner till nyår på din Garmin: fyrverkerier som tänds med dina steg, ett champagnetorn, en "
                       "klocka med romerska siffror för midnatt och en urtavla för ditt nyårslöfte.",
        "text": """
På nyårsafton räknar klockan åt dig: dagarna till nyår hela december och, på de flesta av de här urtavlorna, timmarna och minuterna sista dagen och sedan de sista sekunderna till midnatt. De fungerar på runda Garmin-klockor, från fēnix och Forerunner till Venu och vívoactive.

## Fyrverkerier som är dina data

[[salva]] skjuter upp tre fyrverkerier över en stad om natten, och varje är en mätare: strålarna tänds en i taget när steg, Body Battery eller puls stiger, och vid målet slår den ut i en andra ring av gnistor. Nedräkningen står på taken, under en stor, kraftig tid.

[[nyar]] sätter stora, lättlästa siffror under nyårsfyrverkerier över en snöig gammal stad, med dagarna till nyår, ett valfritt värde och en målstapel.

[[cards:salva,nyar]]

## Champagne vid midnatt

[[bubbel]] är art déco i guld på svart: ett torn av champagneglas som fylls glas för glas med dina steg, fyra värden, en elegant tid och nedräkningen till nyår bredvid en flaska bubbel.

## Ett klocktorn klockan tolv

[[tolv]] är en klassisk analog urtavla för midnatt: romerska siffror med XII i guld, gyllene visare, en liten urtavla som räknar ner till nyår, och konfetti som faller över urtavlan från tio i tolv till ett på natten.

[[cards:bubbel,tolv]]

## Ett tomtebloss som brinner med din dag

[[bloss]] böjer ett tomtebloss längs kanten som brinner ner medan dagen går, under en glödande neontid, med tre brickor för nedräkningen, din puls och dina steg.

## Håll ditt nyårslöfte

[[lofte]] lägger ut hela året som en klocka: tolv månadskalendrar där varje dag du når ditt mål lyser upp, med din svit och klarade dagar i mitten. Välj steg, våningar eller intensitetsminuter som löfte. Fram till midnatt räknar den ner till nyår; den 1 januari börjar ett nytt år.

[[cards:bloss,lofte]]

## Efter midnatt

På nyårsdagen visar Salva, Bubbel, Tolv och Bloss det nya årets siffror. Vill du hellre se något annat tar nedräkningens plats vilket av deras andra värden som helst, året runt. Bland [[christmas|julurtavlorna]] kan även [[gran]], [[tomte]] och [[snemand]] räkna ner till nyårsafton.

## Så installerar du en

Öppna appen Connect IQ Store i telefonen med din klocka vald, sök efter urtavlan med namn eller öppna den från dess sida här, och välj Installera. [[install-garmin-watch-face|Så installerar du en urtavla]] går igenom varje steg.
""",
    },
    {
        "slug": "chinese-new-year-garmin-watch-face",
        "date": "2026-12-19",
        "title": "Urtavla för kinesiskt nyår till Garmin: nedräkning till månnyåret 2027 · Glean",
        "h1": "En urtavla för kinesiskt nyår till Garmin",
        "description": "Räkna ner på din Garmin till månnyåret den 6 februari 2027, Getens år, under röda lyktor, med "
                       "stora siffror, dina data och en målstapel.",
        "text": """
Månnyåret 2027 infaller lördagen den 6 februari, första dagen i Getens år. [[varfest]] räknar ner till det på din Garmin, under röda lyktor uppträdda över en gammal gata om natten.

[[cards:varfest]]

## Nedräkningen

En liten lykta och dagarna som är kvar står bredvid tiden. Under högtiden, från nyårsdagen till lyktfesten på den femtonde dagen, lyser lyktan ensam; sedan räknar urtavlan ner till nästa års, med datumen inbyggda fram till 2038, så den är redo för varje vårfest efter den här.

## En tid som går att läsa

Tiden står på en rad, så bred som den runda skärmen tillåter: timmarna i vitt, minuterna i ditt temas färg, varje siffra konturerad så att den håller sig skarp mot lyktorna. Datumet står på klockans språk, med sekunderna bredvid tiden och batteriet överst.

## Dina data

- Två värden: nedräkningen, puls, vädret, steg, Body Battery, sömnpoäng och mer, från tjugo källor
- En målstapel för steg, våningar, intensitetsminuter, Body Battery, batteri eller stress
- Fyra teman, Gold, Red, Jade och Blossom, eller bilden av för en enkel svart urtavla
- 12 eller 24 timmar, °C eller °F

## Så installerar du den

Öppna appen Connect IQ Store i telefonen med din klocka vald, sök efter Varfest eller öppna den från dess sida här, och välj Installera. [[install-garmin-watch-face|Så installerar du en urtavla]] går igenom varje steg.

## Fler festliga urtavlor

[[christmas|Julurtavlorna]] räknar ner till jul, och [[garmin-new-year-countdown-watch-face|urtavlorna med nedräkning till nyår]] till midnatt den 31 december.
""",
    },
]
