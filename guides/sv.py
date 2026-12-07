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
        "title": "Urtavlor för Garmin Forerunner 265, 965, 570 och 970 · Glean",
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

Garmin säljer inga betalda urtavlor för de här klockorna, så våra betalda finns inte i butiken för dem. De gratis gör det: [[vila]], [[fjaril]] och [[lykt]]. Det gör också de kostnadsfria provversionerna av [[siffra]], [[kol]], [[gitter]] och [[flyg]]: installera en från butiken, och när dess två dagar är slut håller en [[unlock|upplåsningskod]] från den här webbplatsen den kvar på din klocka för gott.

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
]
