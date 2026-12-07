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
]
