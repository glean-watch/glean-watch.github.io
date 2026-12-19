"""The guides in Italian: guides/en.py's, translated; the syntax is there."""

GUIDES = [
    {
        "slug": "install-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Come installare un quadrante su un orologio Garmin · Glean",
        "h1": "Come installare un quadrante su un orologio Garmin",
        "description": "Installa un quadrante Connect IQ dal telefono in un minuto, cambia quadrante sull'orologio, "
                       "modificane le impostazioni e rimuovi quelli che non usi più.",
        "text": """
Ogni orologio Garmin con Connect IQ può indossare un quadrante creato da qualcuno che non è Garmin: fēnix, epix, Forerunner, Venu, vívoactive, Instinct, Enduro, MARQ e altri. Lo installi dal telefono, con l'app Connect IQ Store di Garmin, e l'orologio lo tiene da quel momento in poi.

## Installare un quadrante dal telefono

1. Installa l'app Connect IQ Store dall'App Store o da Google Play e accedi con il tuo account Garmin: lo stesso di Garmin Connect.
2. Controlla che in alto nell'app sia selezionato il tuo orologio. Se hai più di un Garmin, lo store mostra solo i quadranti che funzionano su quello selezionato.
3. Trova il quadrante per nome nella ricerca dello store, oppure dalla sua pagina qui: ogni pagina di quadrante ha un pulsante che lo apre nello store.
4. Scegli Installa. Un quadrante a pagamento ti chiede prima di pagare, una sola volta, tramite Garmin.
5. Tieni l'orologio vicino al telefono durante la sincronizzazione. Il quadrante compare sull'orologio a download finito.

## Cambiare quadrante sull'orologio

Dal quadrante, tieni premuto il tasto Menu e scegli il menu del quadrante; su un Venu o un vívoactive touch puoi anche tenere premuto il quadrante stesso. Scorri i quadranti installati e selezionane uno per indossarlo. I quadranti di Garmin restano nell'elenco, quindi puoi sempre tornare indietro.

## Cambiare ciò che mostra un quadrante

Le impostazioni di un quadrante si cambiano sul telefono, non sull'orologio. Nell'app Connect IQ Store apri i quadranti installati del tuo orologio, scegli il quadrante e poi Impostazioni. Salva, e l'orologio applica la modifica alla sincronizzazione successiva. [[customize-garmin-watch-face|Come cambiare ciò che mostra il quadrante]] spiega cosa puoi scegliere.

## Rimuovere un quadrante

Nello stesso elenco dei quadranti installati nell'app, scegli il quadrante ed eliminalo. Un orologio ha spazio per un numero limitato di quadranti e app, quindi conviene togliere quelli che non porti più. Un quadrante acquistato si può reinstallare in qualsiasi momento, senza pagare due volte.

## Prova prima di pagare

[[siffra]], [[kol]], [[gitter]], [[flyg]] e [[glob]] hanno ciascuno un'edizione di prova gratuita nello store: installala come qualsiasi altro quadrante e il quadrante completo funziona per due giorni prima che tu decida. Per tenerlo, acquista il quadrante nello store oppure un [[unlock|codice di sblocco]] qui.

[[cards:siffra,kol,glob]]

## Quando qualcosa mostra --

Un quadrante mostra -- dove non ha ancora nulla di vero da mostrare: il meteo finché l'orologio non riceve una previsione tramite Garmin Connect sul telefono, alba e tramonto finché l'orologio non sa dove sei. La [[help|pagina di aiuto]] (in inglese) spiega ogni caso.

## Quando un quadrante non si installa

Un quadrante che resta in coda, o che non compare mai nell'elenco sull'orologio, non lo ha ancora raggiunto: [[garmin-watch-face-not-showing|un quadrante che non si installa o non compare]] spiega le soluzioni.
""",
    },
    {
        "slug": "customize-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Come cambiare ciò che mostra il quadrante Garmin · Glean",
        "h1": "Come cambiare ciò che mostra il quadrante Garmin",
        "description": "Scegli dati, colori e formato dell'ora di un quadrante Connect IQ: frequenza cardiaca, Body "
                       "Battery, meteo, alba, 12 o 24 ore e le impostazioni da conoscere.",
        "text": """
La maggior parte dei quadranti Connect IQ lascia a te le scelte: quali dati e dove, quali colori, se mostrare i secondi. Garmin tiene queste scelte sul telefono, così il quadrante resta semplice.

## Dove sono le impostazioni

1. Apri l'app Connect IQ Store sul telefono, con il tuo orologio selezionato in alto.
2. Apri i quadranti installati del tuo orologio e scegli il quadrante.
3. Scegli Impostazioni, cambia ciò che vuoi e salva.
4. Tieni l'orologio vicino al telefono: applica la modifica alla sincronizzazione successiva.

## Cosa puoi scegliere

Su un quadrante Glean, ogni spazio che mostra un dato può prendere una tra fino a venti fonti, oppure restare vuoto:

- Frequenza cardiaca, passi, calorie, distanza, piani e minuti di intensità
- Body Battery, stress, respirazione e Pulse Ox
- Il meteo con la massima e la minima del giorno, alba e tramonto
- Pressione barometrica e altitudine
- Tempo di recupero e, sugli orologi più recenti, VO2 max e punteggio del sonno
- Le notifiche e la batteria dell'orologio

Indicatori, anelli e archi prendono una fonte con un obiettivo o una scala piena: passi, Body Battery, stress, piani, minuti di intensità o batteria.

## Colori, l'ora e i secondi

La maggior parte dei quadranti ha temi o varianti di colore tra cui scegliere. I quadranti a pagamento che scrivono l'ora in cifre seguono l'impostazione 12 o 24 ore dell'orologio, o quella che scegli; i quadranti a pagamento mostrano le temperature in °C o °F come è impostato l'orologio, o come scegli; e ogni quadrante a pagamento ha un'impostazione Secondi, attiva di default.

## Tieni premuto un dato per aprirlo

Su un orologio touch con firmware aggiornato, tieni premuto un dato su un quadrante Glean a pagamento: l'orologio apre il proprio sguardo rapido per quel dato, quello che raggiungeresti scorrendo, con tutti i dettagli. Tieni premuta la data per aprire il calendario.

## I quadranti con più scelta

[[datum]] ha sei dati e due indicatori sulla lunetta; [[lage]] sei che ti dicono ciascuno se sei in linea, sopra un grafico delle ultime ore; [[knut]] sei con due indicatori di obiettivo; e [[ruta]] cinque, su vivaci riquadri colorati. Tutti [[data|i nostri quadranti di dati]] funzionano allo stesso modo.

[[cards:datum,lage,ruta]]
""",
    },
    {
        "slug": "garmin-instinct-watch-faces",
        "date": "2026-12-07",
        "title": "Quadranti per Garmin Instinct 3, Instinct E e Instinct 2 · Glean",
        "h1": "Quadranti per il Garmin Instinct",
        "description": "Quadranti Connect IQ fatti per lo schermo in bianco e nero dell'Instinct e la sua finestra "
                       "rotonda: quali funzionano su Instinct 3 Solar, Instinct E e Instinct 2, e come provarli gratis.",
        "text": """
Lo schermo dell'Instinct non somiglia a nessun altro Garmin: in bianco e nero, tagliato a semiottagono, con una piccola finestra rotonda in alto a destra. Un quadrante pensato per gli schermi rotondi a colori non ci sta, ed è per questo che così pochi quadranti Connect IQ funzionano su un Instinct. [[kol]], [[gitter]] e [[flyg]] sono stati disegnati per lui: ognuno dispone il quadrante attorno alla finestra e la usa, e ognuno ha una versione chiara su nero e una scura su chiaro.

[[cards:kol,gitter,flyg]]

## Kol: un'ora grande e i tuoi dati

[[kol]] è un quadrante tattico: una fascia di carbonio a saia, l'ora grande quanto il pannello permette con i suoi secondi, una barra dei passi e tre dati con la loro etichetta. La finestra rotonda tiene la frequenza cardiaca su un anello, con accanto la data e una barra di Body Battery.

## Gitter: una griglia svizzera

[[gitter]] mette le ore sopra i minuti in un bastoni molto nero, i minuti in negativo su un blocco nero e i secondi nella finestra rotonda, con tre dati nelle celle della griglia.

## Flyg: l'altimetro di un pilota

[[flyg]] mette un altimetro aeronautico accanto alla finestra, con lancette larghe per ore e minuti, e fa della finestra il suo tamburo dell'altitudine: la tua quota, letta come la legge un pilota.

## Quali Instinct

- Instinct 3 Solar 45 mm e 50 mm, Instinct E 40 mm e 45 mm: lo store di Garmin vende tutti e tre i quadranti e le loro edizioni di prova gratuite.
- Instinct 2, Instinct 2S, Instinct 2X Solar e Descent G1: Garmin non vende quadranti a pagamento per questi modelli, quindi l'edizione di prova gratuita è la via d'accesso. Installala dallo store e, passati i suoi due giorni, un [[unlock|codice di sblocco]] da questo sito la tiene sul tuo orologio per sempre.

L'Instinct Crossover, con lancette vere che scorrono sullo schermo, e l'Instinct 3 AMOLED a colori non sono ancora nell'elenco.

## Anche sugli orologi rotondi

Tutti e tre i quadranti funzionano anche sugli orologi Garmin rotondi a colori, dal fēnix e dal Forerunner al Venu, così il quadrante può seguirti sul tuo prossimo orologio. La [[instinct|pagina Instinct]] li mostra insieme, e [[install-garmin-watch-face|come installare un quadrante]] spiega i passaggi.
""",
    },
    {
        "slug": "garmin-fenix-8-watch-faces",
        "date": "2026-12-07",
        "title": "Quadranti per Garmin fēnix 8: AMOLED, Solar e Pro · Glean",
        "h1": "Quadranti per il Garmin fēnix 8",
        "description": "Quadranti Connect IQ per ogni fēnix 8: cosa si addice all'AMOLED, allo schermo memory-in-pixel "
                       "del Solar e al Pro, e cosa può fare un quadrante su di esso che gli orologi più vecchi non possono.",
        "text": """
Ogni quadrante Glean funziona su ogni fēnix 8: l'AMOLED da 43, 47 e 51 mm, il Solar da 47 e 51 mm e il fēnix 8 Pro, MicroLED compreso, con i tactix 8 e quatix 8 che ne condividono gli schermi. Quale quadrante si addice al tuo dipende prima di tutto dallo schermo.

## Sull'AMOLED

L'AMOLED mostra neri profondi e tutta la gamma dei colori, quindi i quadranti costruiti su un'immagine danno il meglio qui: l'aurora di [[norrsken]], l'albero frattale incandescente di [[gren]], l'albero di Natale di [[julnatt]] in una piazza innevata. Quando l'orologio riposa, la modalità sempre attiva lascia fuori l'immagine e tiene una versione essenziale e attenuata del quadrante, così lo schermo consuma poco.

[[cards:norrsken,gren,julnatt]]

## Sul Solar

Lo schermo memory-in-pixel del Solar è sempre acceso, si legge al meglio in pieno sole e ha 64 colori. Gli si addicono quadranti dalle cifre grandi e dal contrasto netto: [[klar]] vi disegna un'ora scura su fondo chiaro, [[stor]] ha un tema Paper e [[siffra]] impila le ore sopra i minuti grandi quanto lo schermo consente. Su questo schermo i secondi continuano a scorrere mentre l'orologio riposa.

[[cards:klar,stor,siffra]]

## Cosa aggiunge il fēnix 8

- Il touch: tieni premuto un dato su un quadrante Glean a pagamento e l'orologio apre il proprio sguardo rapido; tieni premuta la data per il calendario.
- VO2 max e punteggio del sonno, dati che gli orologi più vecchi non possono dare a un quadrante.
- La memoria per portare un'immagine generata dietro il quadrante, motivo per cui i nostri quadranti con immagine funzionano solo sugli orologi più recenti.

## Dati per il sentiero

Il fēnix è un orologio per lunghe giornate all'aperto, e un quadrante di dati mette tutto ciò che controlli su un solo schermo: [[karta]] posa sette dati su una mappa topografica scura, [[knut]] sei con due indicatori di obiettivo e [[lage]] sei che ti dicono ciascuno se sei avanti o indietro, con un grafico delle ultime ore. [[flyg]] legge la tua quota come l'altimetro di un pilota.

[[cards:karta,knut,lage]]

La pagina di ogni quadrante elenca gli orologi su cui funziona, e [[install-garmin-watch-face|come installare un quadrante]] spiega i passaggi.
""",
    },
    {
        "slug": "body-battery-watch-face",
        "date": "2026-12-07",
        "title": "Quadranti Garmin che mostrano la Body Battery · Glean",
        "h1": "Quadranti Garmin che mostrano la Body Battery",
        "description": "Quadranti che mostrano la tua Body Battery: come numero, indicatore, grafico delle ultime ore "
                       "o un'immagine che cambia con lei, dalle foglie che cadono alla marea che cala.",
        "text": """
La Body Battery è la stima di Garmin dell'energia che hai in riserva, da 0 a 100: si ricarica mentre dormi e riposi, e si scarica con l'attività e lo stress. I quadranti di Garmin la infilano in un piccolo spazio, quando la mostrano. Questi quadranti la mettono dove la vedi a colpo d'occhio.

## Un'immagine che è la tua Body Battery

Su questi quadranti è l'immagine stessa a dirti quanta ne resta:

- [[lov]]: riposato, hai tutte le diciotto foglie sul ramo, in rosso, arancio e oro; man mano che la giornata spende la tua energia cadono e scendono sulla collina sottostante.
- [[blom]]: dopo una buona notte ogni fiore di ciliegio è aperto, e si chiudono uno alla volta.
- [[eng]]: un campo di lavanda in fiore fino all'orizzonte, che torna a bocciolo.
- [[hav]]: al mattino la marea arriva ai piedi della duna e si ritira nel corso della giornata.
- [[fjaril]]: una farfalla di vetro colorato i cui vetri si spengono dalle punte delle ali. È gratuita.

[[cards:lov,hav,fjaril]]

## Un grafico delle ultime ore

[[kurva]] traccia la Body Battery accanto a frequenza cardiaca, stress, pressione o altitudine, fino a dodici ore indietro, con il massimo e il minimo del periodo. [[lage]] disegna sotto l'ora un grafico delle ultime 4, 12 o 24 ore, e [[logg]] le dà una riga tutta sua con una barra di dieci celle.

## Un indicatore o un anello

[[kol]] parte con la Body Battery su uno dei due archi del bordo, [[datum]] può metterla su un indicatore della lunetta e [[ringar]] su uno dei suoi tre anelli obiettivo.

[[cards:kurva,kol,ringar]]

## Qualsiasi spazio, su ogni quadrante

Su ogni quadrante Glean con dati, qualsiasi spazio può mostrare la Body Battery: sceglila nelle impostazioni del quadrante, nell'app Connect IQ Store. [[customize-garmin-watch-face|Come cambiare ciò che mostra il quadrante]] spiega come. Un quadrante la mostra su qualsiasi orologio che misuri la Body Battery.
""",
    },
    {
        "slug": "garmin-forerunner-watch-faces",
        "date": "2026-12-07",
        "title": "Quadranti per Garmin Forerunner 255, 265, 955 e ogni modello · Glean",
        "updated": "2026-12-11",
        "h1": "Quadranti per il Garmin Forerunner",
        "description": "Quadranti Connect IQ per ogni Forerunner: cosa si adatta all'AMOLED di 165, 265, 570, 965 e 970, "
                       "ai 255 e 955 in pieno sole, e quali funzionano sui vecchi 245 e 945.",
        "text": """
Un Forerunner è un orologio per allenarsi, e il suo quadrante è ciò che guardi tra una corsa e l'altra: l'ora, il recupero, quanta energia resta alla giornata. Ogni quadrante Glean funziona sui Forerunner 70, 165, 170, 255, 265, 570, 955, 965 e 970, in ogni misura ed edizione Music. Quale si adatta al tuo dipende prima di tutto dallo schermo.

## Sui Forerunner AMOLED

I Forerunner 70, 165, 170, 265, 570, 965 e 970 hanno schermi AMOLED: neri profondi e tutta la gamma dei colori, quindi i quadranti costruiti su un'immagine danno il meglio su di loro. [[norrsken]] mette l'ora sopra l'aurora boreale, [[gren]] accanto a un albero frattale di luce di brace, [[dyning]] accanto a un'onda che si frange. Quando l'orologio riposa, il display sempre attivo lascia fuori l'immagine e tiene una versione sobria e attenuata del quadrante.

[[cards:norrsken,gren,dyning]]

## Sui 255 e 955

I Forerunner 255 e 955 hanno uno schermo memory-in-pixel: sempre acceso, leggibilissimo in pieno sole, con 64 colori. Gli si addicono quadranti con cifre grandi e contrasto netto: [[klar]] vi disegna un'ora scura su fondo chiaro, [[stor]] ha un tema Carta e [[tavla]] mette quattro dati in caratteri grandi sotto l'ora. Su questo schermo i secondi continuano a scorrere mentre l'orologio riposa.

[[cards:klar,stor,tavla]]

## Dati per i giorni di allenamento

Un quadrante di dati raccoglie in una schermata ciò che controlla un runner. [[lage]] dà quattordici dati attorno a un'ora grande, e ognuno ti dice se sei avanti o indietro rispetto al tuo ritmo. [[kurva]] traccia le ultime ore di frequenza cardiaca, Body Battery e stress. [[ruta]] mette ogni dato su una piastrella di colore deciso, leggibile a braccio teso. Su ognuno di essi uno spazio può mostrare il tempo di recupero, e sui Forerunner più recenti il VO2 max e il punteggio del sonno.

[[cards:lage,kurva,ruta]]

## Cosa aggiungono i Forerunner più recenti

- Il touch: su un Forerunner touch, tieni premuto un dato su un quadrante Glean a pagamento e l'orologio apre il proprio riepilogo per quel dato; tieni premuta la data per il calendario.
- VO2 max e punteggio del sonno, dati che gli orologi più vecchi non possono dare a un quadrante.
- La memoria per portare un'immagine generata dietro il quadrante, ed è per questo che i nostri quadranti con immagine richiedono un orologio più recente.

## I Forerunner 245, 645, 745 e 945

Garmin non vende quadranti a pagamento per questi orologi, quindi i nostri quadranti a pagamento non sono nel loro store. Quelli gratuiti sì: [[vila]], [[fjaril]] e [[lykt]]. E anche le edizioni di prova gratuite di [[siffra]], [[kol]], [[gitter]] e [[flyg]]: installane una dallo store e, finiti i suoi due giorni, un [[unlock|codice di sblocco]] da questo sito la tiene sul tuo orologio per sempre.

[[cards:siffra,kol,vila]]

La pagina di ogni quadrante elenca gli orologi su cui funziona, e [[install-garmin-watch-face|come installare un quadrante]] spiega i passaggi.
""",
    },
    {
        "slug": "garmin-weather-watch-face",
        "date": "2026-12-07",
        "title": "Quadranti Garmin con meteo e previsioni · Glean",
        "h1": "Quadranti Garmin con il meteo",
        "description": "Quadranti che mostrano il meteo: la temperatura, la massima e la minima del giorno, una previsione "
                       "disegnata come paesaggio, alba e tramonto, e perché a volte un quadrante mostra --.",
        "text": """
Un orologio Garmin riceve il meteo dal telefono: Garmin Connect scarica la previsione per il luogo in cui sei e la passa all'orologio quando si sincronizzano. Un quadrante può mostrarne tutto, dalla temperatura di adesso alle prossime dodici ore.

## La previsione come immagine

In [[prognos]] il paesaggio è la previsione: una collina il cui crinale è la temperatura delle prossime dodici ore, l'ora più calda in alto, con tratti di pioggia sopra le ore che saranno probabilmente bagnate e, sotto, la temperatura fra tre, sei e nove ore. [[dygn]] disegna la tua giornata come un anello di 24 ore illuminato dall'alba al tramonto, sotto un cielo del colore dell'ora, con il meteo e la massima e la minima del giorno. [[karta]] dà otto dati su una mappa topografica scura, il meteo tra questi.

[[cards:prognos,dygn,karta]]

## Il meteo al suo posto

Alcuni quadranti tengono un posto per il meteo accanto all'ora. [[klar]] lo mostra ai piedi della sua enorme ora sovrapposta, accanto alla data; [[tavla]] parte con il meteo su una delle sue quattro grandi piastrelle; [[dag]] lo mostra sotto il giorno della settimana.

[[cards:klar,tavla,dag]]

## In qualsiasi spazio

Su ogni quadrante Glean con dati, uno spazio può mostrare:

- Il meteo: la temperatura di adesso, con un'icona per il cielo
- La massima e la minima previste del giorno, come 19°/9°
- La prossima alba o il prossimo tramonto

Sceglili nelle impostazioni del quadrante; [[customize-garmin-watch-face|Come cambiare ciò che mostra il quadrante]] spiega come. Le temperature seguono l'unità del tuo orologio, e i quadranti a pagamento ti lasciano scegliere °C o °F solo per il quadrante.

## Un cielo che segue il sole

Su [[fjell]], [[hav]], [[eng]], [[blom]] e [[lov]] è il cielo stesso a dire il momento della giornata: passa dall'alba al giorno, al tramonto e alla notte secondo la posizione reale del sole, calcolata dalla tua posizione.

[[cards:fjell,hav,eng]]

## Quando il meteo mostra --

Un quadrante mostra -- dove non ha nulla di vero da mostrare, mai una stima. Il meteo compare appena l'orologio ha ricevuto una previsione: tieni il telefono connesso e Garmin Connect attivo, e controlla che il riepilogo meteo dell'orologio lo mostri. Alba e tramonto hanno bisogno di sapere dove sei, dalla località del meteo o dall'ultima attività con GPS. La [[help|pagina di aiuto]] spiega ogni caso.
""",
    },
    {
        "slug": "garmin-moon-phase-watch-face",
        "date": "2026-12-07",
        "title": "Quadranti Garmin con la fase lunare · Glean",
        "h1": "Quadranti Garmin con la fase lunare",
        "description": "Quadranti che mostrano la luna nella sua vera fase di stanotte, calcolata sull'orologio: in una "
                       "finestra a ore sei, accanto alla data, sopra un cimitero, un campo di zucche o il mare.",
        "text": """
Pochi quadranti mostrano la luna com'è davvero stanotte. Questi sì: ognuno calcola la fase sull'orologio, partendo solo dalla data, e disegna la luna da una sottile falce fino alla luna piena e ritorno. Non servono telefono né connessione, quindi è giusta anche sul sentiero e in mare.

## In una finestra

[[natt]] è un quadrante analogico gotico: lancette color osso su una piastra scura e, a ore sei, una finestra semicircolare sul cielo notturno, con la luna nella sua vera fase. [[stjarna]] accende la tua costellazione dello zodiaco in stelle vere con la tua Body Battery e mette la luna accanto alla data; il display sempre attivo ne tiene il bordo illuminato.

[[cards:natt,stjarna,raket]]

[[raket]] fa volare un razzo attorno al quadrante dalla Terra alla Luna mentre cammini, e lo posa accanto alla luna, nella fase di stanotte, quando raggiungi l'obiettivo di passi.

## In un paesaggio

- [[hav]]: dopo il tramonto il cielo diventa Måne, la luna sull'acqua nella sua vera fase, con la sua scia di luce sul mare.
- [[dimma]]: un cimitero su una collina sotto la luna, la cui nebbia si alza man mano che la tua Body Battery si riempie. È gratuito.
- [[pumpa]]: un campo di zucche sotto una luna del raccolto, le cui lanterne si accendono mentre cammini. Anche questo è gratuito.

[[cards:hav,dimma,pumpa]]

## Perché la luna

La luna piena illumina una corsa notturna o un rientro tardi; la luna nuova dà il cielo più buio per le stelle. Pescatori, fotografi e giardinieri si regolano su di lei, e ad alcuni piace semplicemente saperlo. La pagina di ogni quadrante elenca gli orologi su cui funziona, e [[install-garmin-watch-face|come installare un quadrante]] spiega i passaggi.
""",
    },
    {
        "slug": "easy-to-read-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Quadranti Garmin facili da leggere: numeri grandi, senza occhiali · Glean",
        "h1": "Quadranti Garmin facili da leggere",
        "description": "Quadranti che leggi senza occhiali, in pieno sole o mezzo addormentato: cifre grandi, contrasto "
                       "forte, temi chiari e un orologio del giorno che dice che giorno è.",
        "text": """
Lo schermo di un orologio è piccolo, e molti quadranti lo riempiono di caratteri minuti. Questi sono fatti per essere letti a braccio teso, con un'occhiata, senza occhiali: cifre grandi, forme semplici, contrasto forte, e niente sul quadrante che non ti serva.

## Le cifre più grandi

[[stor]] mette le ore sopra i minuti, ogni riga quasi un terzo dell'altezza dello schermo: lo leggi dall'altro capo della stanza. [[klar]] le sovrappone anche lui, alte il doppio di quanto consenta una sola riga, con un dato per lato. [[siffra]] fa le cifre grandi quanto lo schermo rotondo le contiene, con un indicatore su ogni lato, e ha un'edizione di prova gratuita.

[[cards:stor,klar,siffra]]

## Cifre grandi e i tuoi dati

[[tavla]] scrive l'ora su una riga in cifre da cartello stradale e sotto quattro dati in caratteri grandi su piastrelle, con il tuo obiettivo del giorno sul bordo. [[rad]] tiene le stesse cifre con due dati in capsule arrotondate. [[ruta]] dà a ogni dato una piastrella di colore deciso, ogni numero grande quanto la sua piastrella permette.

[[cards:tavla,rad,ruta]]

## Analogico, senza occhiali

[[visare]] ha dodici grandi numeri attorno al quadrante e due lancette che non puoi confondere: una lancetta delle ore corta, larga e bianca, e una lunga lancetta dei minuti a colori. Dove una lancetta incrocia un dato si apre in un contorno, così niente resta nascosto.

## Un orologio del giorno

[[dag]] ti dice che giorno è: MERCOLEDÌ per intero su tutto lo schermo e, sotto, MATTINA, POMERIGGIO, SERA o NOTTE, con l'ora e la data. È fatto per chi ama sapere il giorno con un'occhiata, e per chi prepara un orologio per un genitore o un nonno.

[[cards:visare,dag]]

## Chiaro o scuro

Tavla, Rad, Stor, Visare e Dag hanno ciascuno un tema Carta: cifre scure su fondo chiaro, per chi legge meglio così. Su uno schermo memory-in-pixel, come quello di un fēnix Solar, di un Forerunner 255 o di un Instinct, un fondo chiaro si legge meglio in pieno sole. Su uno schermo AMOLED, cifre chiare sul nero si leggono meglio di notte.

## Rendere più semplice qualsiasi quadrante

Meno cose si leggono più in fretta. Nelle impostazioni di qualsiasi quadrante, spegni i dati che non ti servono, nascondi i secondi e scegli 12 o 24 ore; [[customize-garmin-watch-face|Come cambiare ciò che mostra il quadrante]] spiega come. La [[big-numbers|pagina dei numeri grandi]] mostra tutti i quadranti con cifre grandi.
""",
    },
    {
        "slug": "garmin-watch-face-battery-life",
        "date": "2026-12-07",
        "title": "I quadranti scaricano la batteria di un Garmin? Display sempre attivo · Glean",
        "h1": "I quadranti e la batteria del tuo Garmin",
        "description": "Quanto costa in batteria un quadrante Connect IQ, quanto costa il display sempre attivo su un "
                       "Garmin AMOLED, e le impostazioni che fanno durare di più il tuo orologio.",
        "text": """
Un quadrante del Connect IQ Store funziona sul tuo orologio come quelli di Garmin: viene disegnato una volta al minuto e dorme nel frattempo. A decidere la batteria sono soprattutto lo schermo e i sensori, non il quadrante. Ma su un orologio AMOLED un'impostazione conta più di tutte le altre, e un quadrante può renderla meno costosa.

## Su un orologio AMOLED conta soprattutto il display sempre attivo

Un Venu, un vívoactive 5 o 6, un Forerunner 165, 265, 570, 965 o 970, un fēnix 8 AMOLED o un epix accende da sé ogni pixel dello schermo. Con il display sempre attivo ne tiene accesi alcuni tutto il giorno e tutta la notte, e i dati di autonomia di Garmin stessa per questi orologi calano nettamente quando è attivo. Lo cambi nelle impostazioni del display dell'orologio. Spento, lo schermo si accende quando alzi il polso e torna buio quando lo abbassi.

## Cosa disegna un quadrante mentre l'orologio riposa

Se tieni il display sempre attivo, è il quadrante a decidere quanta parte dello schermo resta accesa. Ogni quadrante Glean disegna per questo un quadrante a parte, progettato e non solo attenuato: senza l'immagine, l'ora in un peso leggero, pochi segni. Ognuno accende meno di un decimo dei pixel dello schermo, e molti molto meno: [[atelier]] tiene lancette e quattro indici in contorno all'1%, [[artefact]] le sue cifre come filo sottile all'1%, [[fjell]] il profilo dei monti e l'ora al 3%, [[klar]] la sua ora sovrapposta al 4%.

[[cards:atelier,artefact,klar]]

## Quadranti scuri su AMOLED

Su uno schermo AMOLED un pixel nero è spento, quindi un quadrante scuro consuma meno di uno chiaro anche a schermo acceso. Tieni i temi chiari, come i nostri temi Carta, per gli schermi memory-in-pixel e il pieno sole, e scegli un tema scuro su un orologio AMOLED.

## Su un orologio memory-in-pixel

Un fēnix Solar, un Forerunner 255 o 955, un Instinct o un Enduro ha uno schermo sempre acceso che non costa quasi nulla mostrare, quindi lì il display sempre attivo non è una questione. Un quadrante con i secondi si sveglia ogni secondo per ridisegnare una piccola area: Garmin gli dà un budget di energia rigoroso e ferma i secondi se un quadrante lo supera. Spegni i secondi nelle impostazioni del quadrante per risparmiare anche quello.

## Cos'altro legge un quadrante

I quadranti Glean leggono ciò che l'orologio ha già: il meteo al massimo una volta al minuto, i grafici dalla cronologia dell'orologio un po' alla volta. Nessuno chiede la tua posizione, quindi nessuno accende il GPS.

## Le impostazioni che fanno risparmiare di più

- Su AMOLED: display sempre attivo spento, oppure acceso con un quadrante il cui display sempre attivo sia sobrio.
- Su AMOLED: un tema scuro.
- Secondi spenti, su qualsiasi schermo.
- Una luminosità più bassa, nelle impostazioni dell'orologio.
- Pulse Ox tutto il giorno, nelle impostazioni salute dell'orologio, costa più di qualsiasi quadrante: impostalo su durante il sonno, o spegnilo.

[[customize-garmin-watch-face|Come cambiare ciò che mostra il quadrante]] spiega le impostazioni di un quadrante.
""",
    },
    {
        "slug": "garmin-watch-face-icons-explained",
        "date": "2026-12-11",
        "title": "Icone e simboli dei quadranti Garmin: cosa significano · Glean",
        "h1": "Icone e simboli dei quadranti Garmin spiegati",
        "description": "Cosa significano i piccoli disegni su un quadrante Garmin: cuore, impronte, fiamma, fulmine, "
                       "scale, telefono, campanella e luna, e perché un dato mostra --.",
        "text": """
Un quadrante ha spazio per un numero, non per la parola che dice cos'è. Così i quadranti segnano ogni dato con un piccolo disegno: un cuore per la frequenza cardiaca, delle impronte per i passi. La maggior parte dei quadranti, compresi quelli di Garmin, usa disegni dello stesso tipo per le stesse cose, anche se ognuno li disegna a modo suo. Ecco cosa significano, così come li disegnano i nostri quadranti.

## I dati

- Un cuore: la frequenza cardiaca di adesso, in battiti al minuto.
- Delle impronte: i passi di oggi.
- Una fiamma: le calorie bruciate oggi.
- Un percorso tortuoso: la distanza di oggi, in chilometri o miglia secondo l'impostazione dell'orologio.
- Delle scale: i piani saliti oggi.
- Un cronometro: i minuti di intensità della settimana, i minuti di attività moderata o intensa che Garmin conta verso un obiettivo settimanale.
- Un fulmine: la Body Battery, la stima di Garmin dell'energia che hai in riserva, da 0 a 100.
- Una testa con un ingranaggio: lo stress, da 0 a 100; sotto 25 è riposo.
- Delle montagne: l'altitudine, in metri o piedi.
- Un quadrante con lancetta: la pressione barometrica.
- Dei polmoni: la respirazione, i tuoi respiri al minuto.
- Una goccia con la scritta O2: Pulse Ox, l'ossigeno nel sangue.
- Una clessidra: il tempo di recupero, le ore che mancano prima di essere pronto per un allenamento duro.
- Un cuore attraversato da bande: il VO2 max, la misura di Garmin della tua forma fisica.
- Una falce di luna: il punteggio del sonno, la notte scorsa su 100.

## Il meteo e il sole

- Un sole, nuvole, pioggia, neve, un temporale o nebbia: il meteo di adesso, con la temperatura accanto.
- Un termometro: la massima e la minima previste del giorno, scritte come 19°/9°.
- Un sole sull'orizzonte: la prossima alba, con i suoi raggi, o il prossimo tramonto, un mezzo sole che scende sotto la linea.

## I simboli in alto

Alcuni simboli non sono dati ma lo stato dell'orologio, e un quadrante fatto bene li mostra solo quando hanno qualcosa da dire:

- Una batteria: la carica dell'orologio, il suo livello e spesso una percentuale.
- Un simbolo Bluetooth barrato, o un telefono: il telefono non è connesso, quindi non arrivano né notifiche né meteo.
- Una campanella, spesso con un numero: notifiche in attesa.
- Un cerchio con una barra, o su molti quadranti una falce di luna: è attivo il Non disturbare.
- Una sveglia: è impostata una sveglia.

Sui nostri quadranti una luna significa sempre punteggio del sonno e il Non disturbare è sempre il cerchio con la barra, così i due non si confondono mai.

## Parole brevi al posto dei disegni

Alcuni quadranti segnano i dati con parole brevi, come un terminale o uno strumento: HR per la frequenza cardiaca, STP i passi, CAL le calorie, FLR i piani, BOD la Body Battery, STR lo stress, ELV l'altitudine, PRS la pressione, TMP la temperatura, SUN alba o tramonto, REC il recupero, SLP il punteggio del sonno. [[logg]] si legge come un terminale; [[blackline]] segna ciascuno dei suoi sei campi con la sua icona sopra una lettura in stencil.

[[cards:datum,blackline,matare]]

## Quando un dato mostra --

Due trattini significano che il quadrante non ha ancora nulla di vero da mostrare, e non tira a indovinare: il meteo finché l'orologio non ha una previsione dal telefono, alba e tramonto finché non sa dove sei, il VO2 max finché non hai corso o camminato all'aperto abbastanza perché Garmin lo calcoli. La [[help|pagina di aiuto]] (in inglese) spiega ogni caso.

## Scegli cosa mostra ogni spazio

Su ogni quadrante Glean con dati, ogni spazio può mostrare uno tra fino a venti dati, oppure restare vuoto, e il suo disegno segue ciò che scegli: [[customize-garmin-watch-face|come cambiare ciò che mostra il quadrante]] spiega come. Il manuale del tuo orologio elenca le icone di stato dei quadranti di Garmin.
""",
    },
    {
        "slug": "garmin-fenix-9-watch-faces",
        "date": "2026-12-11",
        "title": "Quadranti per Garmin fēnix 9, fēnix 9 Pro e Pro Solar · Glean",
        "h1": "Quadranti per il Garmin fēnix 9",
        "description": "Quadranti Connect IQ per ogni fēnix 9: l'AMOLED da 43, 47 e 51 mm, il Pro e il suo schermo da "
                       "51 mm, lo schermo memory-in-pixel del Pro Solar, e come cambiare quadrante.",
        "text": """
Ogni quadrante Glean funziona su ogni fēnix 9: il fēnix 9 da 43, 47 e 51 mm, il fēnix 9 Pro da 43, 47 e 51 mm e il fēnix 9 Pro Solar da 47 e 51 mm. Tra loro ci sono quattro schermi, e ogni quadrante è disegnato per ciascuno, con caratteri e cifre fatti per quella misura invece che allungati da un'altra.

## Quale schermo ha il tuo fēnix 9

- fēnix 9 e fēnix 9 Pro, 43 mm: AMOLED, 416 per 416 pixel.
- fēnix 9 da 47 e 51 mm, e fēnix 9 Pro da 47 mm: AMOLED, 454 per 454.
- fēnix 9 Pro da 51 mm: AMOLED, 466 per 466, lo schermo più grande di tutti gli orologi su cui funzionano i nostri quadranti.
- fēnix 9 Pro Solar da 47 e 51 mm: memory-in-pixel, 260 e 280 pixel, sempre acceso e al meglio in pieno sole.

## Cambiare quadrante su un fēnix 9

1. Installa il quadrante dall'app Connect IQ Store sul telefono, con il tuo fēnix 9 selezionato in alto: [[install-garmin-watch-face|come installare un quadrante]] spiega come.
2. Sull'orologio, dal quadrante, tieni premuto il tasto MENU (quello centrale a sinistra) e scegli Quadrante.
3. Scorri fino al quadrante e selezionalo. Le sue impostazioni sono sul telefono, nell'app Connect IQ Store.

## Sull'AMOLED

I quadranti costruiti su un'immagine danno il meglio sui neri profondi dell'AMOLED: l'aurora di [[norrsken]] sopra montagne innevate, l'albero frattale di luce di brace di [[gren]], l'onda che si frange di [[dyning]]. Quando l'orologio riposa, il display sempre attivo lascia fuori l'immagine e tiene acceso un quadrante essenziale, cosa che conta su un orologio che porti per giorni in montagna: [[garmin-watch-face-battery-life|quanto costa un quadrante in batteria]] lo spiega.

[[cards:norrsken,gren,dyning]]

## Sul Pro Solar

Lo schermo memory-in-pixel del Pro Solar mostra 64 colori e ha bisogno di luce invece di consumarla. Su di lui si leggono meglio i quadranti con cifre grandi e contrasto forte: [[klar]], [[stor]] con il suo tema Carta e [[kol]], un pannello tattico su carbonio intrecciato. Qui i secondi continuano a scorrere anche con il polso abbassato.

[[cards:klar,stor,kol]]

## Dati per le lunghe giornate fuori

Il fēnix è fatto per le giornate in montagna, e un quadrante di dati mette ciò che controlli su un solo schermo. [[karta]] posa i tuoi dati e un indicatore sul bordo su una mappa topografica scura; [[lage]] dà a ogni dato un verdetto, avanti o indietro; [[blackline]] fa scorrere in alto un nastro della direzione in tempo reale, una bussola sul quadrante stesso; e [[flyg]] legge la tua quota come l'altimetro di un pilota.

[[cards:karta,lage,blackline]]

## Cosa aggiunge il fēnix 9

- Il touch: tieni premuto un dato su un quadrante Glean a pagamento e l'orologio apre il proprio riepilogo; tieni premuta la data per il calendario.
- VO2 max e punteggio del sonno come dati, accanto a frequenza cardiaca, Body Battery, stress e il resto: [[garmin-watch-face-icons-explained|cosa significa ogni icona]].
- La memoria per portare un'immagine generata dietro il quadrante.

Arrivi da un fēnix 8? [[garmin-fenix-8-watch-faces|Quadranti per il fēnix 8]] mostra cosa gli si addice; un quadrante che hai acquistato funziona anche sul nuovo orologio, senza pagare due volte.
""",
    },
    {
        "slug": "garmin-venu-watch-faces",
        "date": "2026-12-11",
        "title": "Quadranti per Garmin Venu 4, Venu 3 e Venu 2 · Glean",
        "h1": "Quadranti per il Garmin Venu",
        "description": "Quadranti Connect IQ per Venu 4, Venu 3, 3S, Venu 2, 2S e 2 Plus: come cambiare quadrante, "
                       "quali si addicono allo schermo AMOLED e quanto costa il display sempre attivo.",
        "text": """
Il Venu è lo smartwatch di tutti i giorni di Garmin, con uno schermo AMOLED luminoso che mostra un quadrante al suo meglio. Ogni quadrante Glean funziona sul Venu 4 da 41 e 45 mm, sui Venu 3 e 3S e sui Venu 2, 2S e 2 Plus, disegnato per la misura di ciascuno schermo.

## Cambiare quadrante su un Venu

1. Installa il quadrante dall'app Connect IQ Store sul telefono, con il tuo Venu selezionato in alto: [[install-garmin-watch-face|come installare un quadrante]] spiega come.
2. Sull'orologio, tieni premuto il quadrante, oppure apri le impostazioni dell'orologio e scegli Quadrante.
3. Scorri fino al quadrante e selezionalo. Le sue impostazioni sono sul telefono, nell'app Connect IQ Store.

## Quadranti fatti per l'AMOLED

Lo schermo di un Venu mostra neri profondi e tutta la gamma dei colori. [[norrsken]] mette cifre grandi sopra l'aurora boreale; [[blom]] un ramo di ciliegio i cui fiori sono la tua Body Battery, sotto un cielo che segue il sole; [[glimt]] un saluto delicato su una sfumatura blu, viola e rosa.

[[cards:norrsken,blom,glimt]]

## Quadranti eleganti per i Venu più piccoli

Sul Venu 4 da 41 mm, sul Venu 3S e sul Venu 2S, un quadrante con dettagli fini si porta come un gioiello. [[parla]] ha un quadrante di madreperla con lancette in oro rosa e pietre tagliate alle ore; [[krans]] una ghirlanda di rose che apre un fiore per ogni dodicesimo del tuo obiettivo di passi; [[stjarna]] la tua costellazione dello zodiaco in stelle vere, con la luna nella sua vera fase.

[[cards:parla,krans,stjarna]]

## Il display sempre attivo su un Venu

Con il display sempre attivo, un Venu tiene accesa una parte dello schermo mentre non lo guardi, e la batteria si scarica sensibilmente più in fretta. Ogni quadrante Glean disegna il proprio quadrante sempre attivo essenziale, che accende meno di un decimo dei pixel dello schermo, e lascia fuori l'immagine. Spegni il display sempre attivo e il quadrante si accende quando alzi il polso. [[garmin-watch-face-battery-life|I quadranti e la batteria del tuo Garmin]] spiega tutto.

## Tieni premuto

Su un Venu 3 o 4, tieni premuto un dato su un quadrante Glean a pagamento e l'orologio apre il proprio riepilogo per quel dato, con tutti i dettagli; tieni premuta la data per aprire il calendario. I Venu 3 e 4 danno a un quadrante anche il punteggio del sonno e il VO2 max.

## Quali Venu

Il Venu originale fa funzionare solo i quadranti gratuiti e le edizioni di prova gratuite, perché Garmin non vende quadranti a pagamento per lui. Il Venu Sq e il Venu X1 hanno schermi rettangolari, e i nostri quadranti sono disegnati per quelli rotondi.

Quando qualcosa non si vede come dovrebbe, [[garmin-watch-face-not-showing|un quadrante che non si installa o non compare]] ha le soluzioni.
""",
    },
    {
        "slug": "garmin-vivoactive-watch-faces",
        "date": "2026-12-11",
        "title": "Quadranti per Garmin vívoactive 6 e vívoactive 5 · Glean",
        "h1": "Quadranti per il Garmin vívoactive",
        "description": "Quadranti Connect IQ per vívoactive 6 e vívoactive 5: come cambiare quadrante, quadranti per "
                       "il luminoso schermo AMOLED, e quali funzionano sul vívoactive 4.",
        "text": """
I vívoactive 5 e 6 condividono lo stesso schermo: un AMOLED rotondo e luminoso da 390 per 390 pixel, con touch e due tasti. Ogni quadrante Glean funziona su entrambi, disegnato per quello schermo.

## Cambiare quadrante su un vívoactive 5 o 6

1. Installa il quadrante dall'app Connect IQ Store sul telefono, con il tuo vívoactive selezionato in alto: [[install-garmin-watch-face|come installare un quadrante]] spiega come.
2. Sull'orologio, tieni premuto il quadrante, oppure apri le impostazioni dell'orologio e scegli Quadrante.
3. Scorri fino al quadrante e selezionalo. Le sue impostazioni sono sul telefono, nell'app Connect IQ Store.

Se il quadrante non cambia, o il nuovo quadrante non è nell'elenco, di solito l'installazione non ha ancora raggiunto l'orologio: [[garmin-watch-face-not-showing|un quadrante che non si installa o non compare]] ha le soluzioni.

## Quadranti per lo schermo luminoso

L'AMOLED del vívoactive fa brillare i colori. [[lov]] è un ramo d'acero le cui foglie d'autunno sono la tua Body Battery, e cadono man mano che la giornata spende la tua energia; [[raket]] fa volare un razzo attorno al quadrante fino alla luna mentre cammini; [[kompis]] tiene un piccolo animaletto il cui umore segue la tua Body Battery.

[[cards:lov,raket,kompis]]

## Per ogni giorno e ogni allenamento

Il vívoactive si porta per tutto, e questi quadranti ti danno la giornata con un'occhiata: [[ringar]] mette tre anelli obiettivo attorno a un'ora grande e calma; [[ruta]] mette i tuoi dati su piastrelle di colore deciso, leggibili a braccio teso; [[vecka]] disegna la tua settimana in sette barre rispetto al tuo obiettivo.

[[cards:ringar,ruta,vecka]]

## Tieni premuto

Tieni premuto un dato su un quadrante Glean a pagamento e l'orologio apre il proprio riepilogo per quel dato, con tutti i dettagli; tieni premuta la data per il calendario.

## Batteria

Su un vívoactive AMOLED è il display sempre attivo a decidere la batteria, più di qualsiasi quadrante. Ogni quadrante Glean disegna il proprio quadrante sempre attivo essenziale; con il display sempre attivo spento, il quadrante si accende quando alzi il polso. [[garmin-watch-face-battery-life|I quadranti e la batteria del tuo Garmin]] lo spiega.

## I vívoactive 4, 4S e 3 Music

Garmin non vende quadranti a pagamento per questi orologi, quindi i nostri quadranti a pagamento non sono nel loro store. Quelli gratuiti sì, [[vila]], [[fjaril]] e [[lykt]], e anche le edizioni di prova gratuite di [[siffra]], [[kol]], [[gitter]] e [[flyg]]: finiti i due giorni di una prova, un [[unlock|codice di sblocco]] da questo sito la tiene.
""",
    },
    {
        "slug": "garmin-forerunner-165-watch-faces",
        "date": "2026-12-11",
        "title": "Quadranti per Garmin Forerunner 165, 170 e 70 · Glean",
        "h1": "Quadranti per il Garmin Forerunner 165",
        "description": "Quadranti Connect IQ per Forerunner 165 e 165 Music, e per i 170 e 70 che ne condividono lo "
                       "schermo: come cambiare quadrante e quali si addicono a un orologio da corsa AMOLED.",
        "text": """
Il Forerunner 165 ha portato uno schermo AMOLED sull'orologio da corsa più accessibile di Garmin: 390 per 390 pixel, luminoso e nitido. I Forerunner 170 e 70 hanno lo stesso schermo, e ogni quadrante Glean funziona su tutti e tre, edizioni Music comprese, disegnato per quella misura.

## Cambiare quadrante su un Forerunner 165

1. Installa il quadrante dall'app Connect IQ Store sul telefono, con il tuo Forerunner selezionato in alto: [[install-garmin-watch-face|come installare un quadrante]] spiega come.
2. Sull'orologio, dal quadrante, tieni premuto il tasto UP (che riporta anche MENU) e scegli Quadrante.
3. Scorri fino al quadrante e selezionalo. Le sue impostazioni sono sul telefono, nell'app Connect IQ Store.

## Grande e chiaro tra una corsa e l'altra

Su un orologio di queste dimensioni, un quadrante che si legge con un'occhiata in piena falcata vale molto. [[tavla]] scrive l'ora in cifre da cartello stradale con quattro dati in caratteri grandi sotto; [[siffra]] fa le cifre grandi quanto lo schermo rotondo le contiene, e ha un'edizione di prova gratuita; [[klar]] impila le ore sopra i minuti.

[[cards:tavla,siffra,klar]]

## Dati di allenamento sul quadrante

Imposta uno spazio sul tempo di recupero e vedi quando sarai pronto per un allenamento duro; frequenza cardiaca, Body Battery e stress mostrano come sta andando la giornata. [[lage]] dà a ogni dato un verdetto, avanti o indietro; [[kurva]] traccia le ultime ore di frequenza cardiaca, Body Battery e stress; [[vecka]] disegna la tua settimana in sette barre rispetto al tuo obiettivo. [[garmin-running-watch-face|Quadranti per chi corre]] ne ha altri.

[[cards:lage,kurva,vecka]]

## Un'immagine sull'AMOLED

Lo schermo del 165 rende giustizia anche ai colori: l'aurora boreale di [[norrsken]], l'albero frattale di luce di brace di [[gren]], il tramonto al neon sul mare di [[kust]].

[[cards:norrsken,gren,kust]]

## Touch e batteria

Il Forerunner 165 ha uno schermo touch: tieni premuto un dato su un quadrante Glean a pagamento e l'orologio apre il proprio riepilogo per quel dato, e tieni premuta la data per il calendario. Con il display sempre attivo la batteria si scarica più in fretta; ogni quadrante Glean disegna il proprio quadrante sempre attivo essenziale, e [[garmin-watch-face-battery-life|i quadranti e la batteria del tuo Garmin]] spiega la scelta.

La [[garmin-forerunner-watch-faces|guida Forerunner]] copre tutti gli altri Forerunner, e la [[garmin-forerunner-970-watch-faces|guida al Forerunner 970]] il modello di punta.
""",
    },
    {
        "slug": "garmin-forerunner-970-watch-faces",
        "date": "2026-12-11",
        "title": "Quadranti per Garmin Forerunner 970, 965 e 570 · Glean",
        "h1": "Quadranti per il Garmin Forerunner 970",
        "description": "Quadranti Connect IQ per il Forerunner 970 e per i 965 e 570 da 47 mm che ne condividono lo "
                       "schermo: come cambiare quadrante, quadranti di dati e immagini per l'AMOLED.",
        "text": """
Il Forerunner 970 è l'orologio da corsa di punta di Garmin, con uno schermo AMOLED da 454 per 454 pixel; il Forerunner 965 e il 570 da 47 mm lo condividono, e il 570 da 42 mm ne ha uno da 390 pixel. Ogni quadrante Glean funziona su tutti, disegnato per ciascuna misura.

## Cambiare quadrante su un Forerunner 970

1. Installa il quadrante dall'app Connect IQ Store sul telefono, con il tuo Forerunner selezionato in alto: [[install-garmin-watch-face|come installare un quadrante]] spiega come.
2. Sull'orologio, dal quadrante, tieni premuto il tasto UP (che riporta anche MENU) e scegli Quadrante; oppure tieni premuto il quadrante stesso.
3. Scorri fino al quadrante e selezionalo. Le sue impostazioni sono sul telefono, nell'app Connect IQ Store.

## Dati per un blocco di allenamento

Un orologio per allenarsi sul serio merita un quadrante che mostri a che punto sei. [[lage]] dà un verdetto a ogni dato attorno alla sua ora grande: avanti o indietro rispetto al tuo ritmo, in salita o in discesa. [[knut]] ha sei dati, due indicatori di obiettivo e ieri, oggi e domani dentro un cordoncino intrecciato. [[logg]] mostra sette righe di dati, ognuna con una barra verso il suo obiettivo o una minicurva delle ultime due ore.

[[cards:lage,knut,logg]]

Qualsiasi spazio può mostrare il tempo di recupero, il VO2 max o il punteggio del sonno, i dati che il 970 dà a un quadrante e che gli orologi più vecchi non possono dare: [[garmin-watch-face-icons-explained|cosa significa ogni icona]]. [[garmin-running-watch-face|Quadranti per chi corre]] ne ha altri.

## Un'immagine sul grande AMOLED

Lo schermo del 970 è grande e nitido abbastanza per un quadrante costruito su un'immagine: l'aurora di [[norrsken]], l'onda di luce verde acqua che si frange di [[dyning]], la felce frattale di [[ormbunke]].

[[cards:norrsken,dyning,ormbunke]]

## Touch e batteria

Tieni premuto un dato su un quadrante Glean a pagamento e l'orologio apre il proprio riepilogo per quel dato; tieni premuta la data per il calendario. Con il display sempre attivo la batteria si scarica più in fretta, per questo ogni quadrante Glean disegna il proprio quadrante sempre attivo essenziale: [[garmin-watch-face-battery-life|i quadranti e la batteria del tuo Garmin]] lo spiega.

La [[garmin-forerunner-watch-faces|guida Forerunner]] copre tutti gli altri Forerunner, e la [[garmin-forerunner-165-watch-faces|guida al Forerunner 165]] l'AMOLED più piccolo.
""",
    },
    {
        "slug": "garmin-fenix-7-epix-watch-faces",
        "date": "2026-12-11",
        "title": "Quadranti per Garmin fēnix 7 ed epix (Gen 2, Pro) · Glean",
        "h1": "Quadranti per i Garmin fēnix 7 ed epix",
        "description": "Quadranti Connect IQ per fēnix 7, 7S, 7X e Pro, ed epix Gen 2 ed epix Pro: come cambiare "
                       "quadrante, cosa si addice a memory-in-pixel e AMOLED, e i dati sul quadrante.",
        "text": """
Il fēnix 7 e l'epix (Gen 2) sono lo stesso orologio con due tipi di schermo: il fēnix 7 uno schermo memory-in-pixel, sempre acceso e al meglio alla luce del sole, l'epix un AMOLED. Ogni quadrante Glean funziona su tutti, dal fēnix 7S all'epix Pro da 51 mm, disegnato per ciascuno schermo.

## Quale schermo ha il tuo

- fēnix 7S e 7S Pro: memory-in-pixel, 240 pixel.
- fēnix 7 e 7 Pro: memory-in-pixel, 260 pixel.
- fēnix 7X e 7X Pro, con l'Enduro 2 e il tactix 7: memory-in-pixel, 280 pixel.
- epix Pro da 42 mm: AMOLED, 390 pixel. epix (Gen 2) ed epix Pro da 47 mm: 416. epix Pro da 51 mm: 454.

## Cambiare quadrante

1. Installa il quadrante dall'app Connect IQ Store sul telefono, con il tuo orologio selezionato in alto: [[install-garmin-watch-face|come installare un quadrante]] spiega come.
2. Sull'orologio, dal quadrante, tieni premuto il tasto MENU (quello centrale a sinistra) e scegli Quadrante.
3. Scorri fino al quadrante e selezionalo. Le sue impostazioni sono sul telefono, nell'app Connect IQ Store.

## Su un fēnix 7

Il memory-in-pixel mostra 64 colori e si legge al meglio in piena luce, quindi gli si addicono quadranti con cifre grandi e contrasto forte, e i secondi continuano a scorrere con il polso abbassato. [[klar]] disegna un'ora scura su fondo chiaro; [[blackline]] è uno strumento tattico con un nastro della direzione in tempo reale, una bussola in cima al quadrante; [[fjell]] è una montagna che si riempie di neve man mano che ti muovi, sotto un cielo che segue il sole.

[[cards:klar,blackline,fjell]]

## Su un epix

L'AMOLED dell'epix fa brillare un'immagine: l'aurora boreale di [[norrsken]], il quadrante gotico di [[natt]] con la luna nella sua vera fase, l'albero frattale di luce di brace di [[gren]]. Quando riposa, il display sempre attivo tiene acceso un quadrante essenziale e lascia fuori l'immagine: [[garmin-watch-face-battery-life|quanto costa un quadrante in batteria]] lo spiega.

[[cards:norrsken,natt,gren]]

## I dati

Un fēnix mostra molto, e un quadrante di dati lo dispone in modo che tu possa leggerlo: [[datum]] mette i suoi dati attorno a un'ora grande e chiara; [[karta]] posa i tuoi dati e un indicatore sul bordo su una mappa topografica scura; [[kol]] dà un'ora grandissima, due indicatori ad arco e cinque dati su carbonio intrecciato. Ogni dato è segnato dalla sua icona: [[garmin-watch-face-icons-explained|cosa significa ogni icona]].

[[cards:datum,karta,kol]]

## Il touch su fēnix 7 ed epix

Entrambi hanno uno schermo touch: tieni premuto un dato su un quadrante Glean a pagamento e l'orologio apre il proprio riepilogo; tieni premuta la data per il calendario. Passerai più avanti a un fēnix 8 o 9? Un quadrante che hai acquistato viene con te: vedi [[garmin-fenix-8-watch-faces|il fēnix 8]] e [[garmin-fenix-9-watch-faces|il fēnix 9]].
""",
    },
    {
        "slug": "garmin-watch-face-not-showing",
        "date": "2026-12-11",
        "title": "Quadrante Garmin che non si installa, non compare o in coda · Glean",
        "h1": "Quando un quadrante Garmin non si installa, non compare o non cambia",
        "description": "Cosa fare quando un quadrante Connect IQ resta in coda, non si installa, non è nell'elenco "
                       "sull'orologio, non cambia, mostra -- o un simbolo IQ.",
        "text": """
L'installazione di un quadrante passa dall'app Connect IQ Store, attraverso Garmin Connect e il Bluetooth, fino all'orologio. Quando un quadrante non compare, uno di questi passaggi non è ancora avvenuto. Queste sono le cause abituali, nell'ordine in cui conviene controllarle.

## Bloccato in coda, o non si installa

Un quadrante che risulta in coda sta aspettando che l'orologio si sincronizzi. Passa all'orologio alla sua prossima sincronizzazione con Garmin Connect sul telefono.

1. Tieni l'orologio vicino al telefono, con il Bluetooth attivo.
2. Apri Garmin Connect sul telefono e sincronizza l'orologio a mano: trascina verso il basso nella schermata principale, o usa il pulsante di sincronizzazione nella pagina del tuo dispositivo.
3. Lascia Garmin Connect aperto finché la sincronizzazione non finisce; un quadrante richiede un minuto o due.
4. Ancora in coda? Riavvia l'orologio e il telefono, poi sincronizza di nuovo.

Entrambe le app dovrebbero essere aggiornate, e anche il firmware dell'orologio: un'app Connect IQ Store o un firmware vecchi sono una causa frequente.

## Il quadrante non è nell'elenco sull'orologio

Dal quadrante, apri l'elenco dei quadranti (tieni premuto MENU o UP e scegli Quadrante, oppure tieni premuto il quadrante su un orologio touch). Se il nuovo quadrante non c'è, l'installazione non ha raggiunto l'orologio: sincronizza come sopra. Controlla anche che il dispositivo scelto in alto nell'app Connect IQ Store sia l'orologio che porti: con più di un Garmin, un quadrante può finire sull'altro.

## L'orologio è pieno

Un orologio contiene un numero limitato di quadranti, app e widget. Quando è pieno, uno nuovo non può arrivarci. Nell'app Connect IQ Store apri i quadranti installati del tuo orologio ed elimina quelli che non porti più, poi sincronizza. Un quadrante acquistato si può reinstallare in qualsiasi momento, senza pagare due volte.

## Il quadrante non cambia

Il quadrante che selezioni sull'orologio è quello che indossa. Se torna indietro, o l'elenco non si muove, riavvia l'orologio. Su un orologio touch, controlla che lo schermo touch non sia bloccato.

## Impostazioni che non vengono applicate

Le impostazioni di un quadrante vengono salvate sul telefono e passano all'orologio alla sincronizzazione successiva. Salva nell'app Connect IQ Store, tieni l'orologio vicino e sincronizza. Se ancora non si vedono, passa a un altro quadrante e torna indietro, così il quadrante rilegge le sue impostazioni.

## Il quadrante è bloccato, o mostra un simbolo IQ

Un quadrante che si è fermato, o le lettere IQ con un punto esclamativo al posto del quadrante, significa che il quadrante ha incontrato un errore. Prima riavvia l'orologio. Se succede di nuovo, cerca nello store un aggiornamento del quadrante e, se non c'è, scrivi al suo sviluppatore tramite il contatto nella sua pagina dello store, come spiega la [[help#contact|pagina di aiuto]]: correggiamo ciò che ci viene segnalato.

## Un dato mostra --

È il quadrante che è onesto, non rotto: non ha ancora nulla di vero da mostrare. Il meteo compare quando l'orologio ha una previsione dal telefono; alba e tramonto quando sa dove sei. La [[help|pagina di aiuto]] spiega ogni caso, e [[garmin-watch-face-icons-explained|cosa significa ogni icona]] il resto del quadrante.

## Una prova dice «Prova terminata»

Un'edizione di prova gratuita fa funzionare il quadrante completo per due giorni, poi si blocca e mostra un codice QR. Per tenere il quadrante, acquistalo nello store o prendi qui un [[unlock|codice di sblocco]].
""",
    },
    {
        "slug": "garmin-sunrise-sunset-watch-face",
        "date": "2026-12-11",
        "title": "Quadranti Garmin con l'orario di alba e tramonto · Glean",
        "h1": "Quadranti Garmin con alba e tramonto",
        "description": "Quadranti che mostrano alba e tramonto: come orario in qualsiasi spazio, un anello di luce di "
                       "24 ore, un arco di luce, un cielo che segue il sole e l'ora d'oro per i fotografi.",
        "text": """
Il tuo Garmin sa quando sorge e tramonta il sole dove sei, e un quadrante può mostrarlo: come orario della prossima alba o del prossimo tramonto, come la luce dell'intera giornata disegnata attorno al quadrante, o come un cielo del colore dell'ora. Non serve il GPS: il quadrante usa la località del meteo dell'orologio, o quella della tua ultima attività.

## La luce di tutta la giornata

[[dygn]] disegna la tua giornata come un anello di 24 ore con il mezzogiorno in alto, la luce di oggi accesa di toni caldi dall'alba al tramonto e il sole fermo sull'ora attuale, con l'alba e il tramonto di oggi in basso, o la luce che resta. [[blackline]] traccia lungo il bordo inferiore un arco di luce che si riempie dall'alba al tramonto, sotto un nastro della direzione in tempo reale.

[[cards:dygn,blackline]]

## Un cielo che segue il sole

Su questi paesaggi è il cielo stesso a dirti dov'è il sole: alba, giorno, crepuscolo e notte, calcolati dalla tua posizione, mai solo dall'orologio.

- [[fjell]]: una montagna che si riempie di neve man mano che ti muovi.
- [[hav]]: un'insenatura la cui marea è la tua Body Battery, con la luna sull'acqua dopo il tramonto.
- [[eng]], [[blom]] e [[lov]]: un campo di lavanda, un ramo di ciliegio e un ramo d'acero.

[[cards:fjell,hav,eng]]

## La prossima alba o il prossimo tramonto in qualsiasi spazio

Su ogni quadrante Glean con dati, qualsiasi spazio può mostrare la prossima alba o il prossimo tramonto: al mattino il tramonto che verrà, dopo il buio la prossima alba, segnati da un sole sull'orizzonte. Sceglilo nelle impostazioni del quadrante: [[customize-garmin-watch-face|come cambiare ciò che mostra il quadrante]] spiega come. [[siffra]] passa anche le sue cifre a rossi notturni dopo il tramonto, per riposare gli occhi al buio.

## Ora d'oro e ora blu

Per i fotografi, [[ljus]] è un widget dedicato alla luce stessa: un conto alla rovescia per l'ora d'oro e l'ora blu nel suo riepilogo, la luce di oggi attorno al quadrante e una bussola verso il tramonto.

[[cards:ljus,siffra]]

## Quando l'alba mostra --

Un quadrante mostra -- finché non sa dove sei, invece di tirare a indovinare. Lascia che l'orologio riceva il meteo tramite Garmin Connect sul telefono, o registra un'attività all'aperto con il GPS, e gli orari compaiono. La [[help|pagina di aiuto]] lo spiega.
""",
    },
    {
        "slug": "garmin-watch-face-with-seconds",
        "date": "2026-12-11",
        "title": "Quadranti Garmin con i secondi e la lancetta dei secondi · Glean",
        "h1": "Quadranti Garmin con i secondi",
        "description": "Quadranti con i secondi in cifre o una lancetta dei secondi che scorre: perché su alcuni schermi "
                       "si fermano quando abbassi il polso, e quanto costano in batteria.",
        "text": """
Molti quadranti Connect IQ mostrano solo ore e minuti. Ogni quadrante Glean a pagamento può mostrare i secondi, e ha un'impostazione per spegnerli. Se continuino a scorrere con il polso abbassato dipende dallo schermo del tuo orologio.

## Una lancetta dei secondi

Su questi quadranti analogici i secondi hanno una lancetta tutta loro:

- [[visare]]: una sottile lancetta dei secondi con un contrappeso rotondo, a scatti o continua, su un quadrante di dodici grandi numeri.
- [[frost]]: una lancetta dei secondi con un contrappeso a fiocco di neve, a scatti o continua, su un quadrante di ghiaccio.
- [[matare]]: una lancetta dei secondi a scatti o continua attorno a una minuteria, sopra tre indicatori da strumento.
- [[atelier]]: piccoli secondi che scorrono a ore sei, in un contatore tutto loro, come su un orologio elegante.
- [[flyg]]: un indice arancione che percorre il bordo con i secondi, su un altimetro da pilota.

[[cards:visare,frost,matare]]

## I secondi in cifre

I quadranti digitali mettono i secondi accanto o sotto l'ora: [[kol]] accanto a un'enorme ora bianca su carbonio intrecciato, [[knut]] accanto all'ora con il numero della settimana, e [[datum]] con i secondi in tempo reale accanto alla data. [[artefact]] fa pulsare ogni secondo i due punti al neon tra i suoi tubi nixie.

[[cards:kol,knut,artefact]]

## Perché i secondi si fermano con il polso abbassato

- Su uno schermo memory-in-pixel, come quello di un fēnix 7, di un fēnix Solar, di un Forerunner 255 o di un Instinct, i secondi scorrono sempre: Garmin lascia che un quadrante ridisegni una piccola parte dello schermo ogni secondo, entro un budget di energia rigoroso.
- Su uno schermo AMOLED, come quello di un Venu, di un vívoactive 5, di un Forerunner 165 o 970, di un fēnix 8 o di un epix, i secondi si vedono mentre lo schermo è acceso. Il display sempre attivo li lascia fuori, per risparmiare lo schermo e la batteria.

## Quanto costano i secondi

Pochissimo su uno schermo memory-in-pixel, perché il quadrante ridisegna solo la piccola area dei secondi. Se vuoi ogni ultima ora di batteria, spegnili nelle impostazioni del quadrante: [[garmin-watch-face-battery-life|i quadranti e la batteria del tuo Garmin]] elenca le altre impostazioni, che contano di più.

[[customize-garmin-watch-face|Come cambiare ciò che mostra il quadrante]] spiega le impostazioni di un quadrante, e la pagina dei [[analog|quadranti analogici]] mostra tutti i quadranti con le lancette.
""",
    },
    {
        "slug": "garmin-running-watch-face",
        "date": "2026-12-11",
        "title": "I migliori quadranti Garmin per la corsa · Glean",
        "h1": "Quadranti Garmin per chi corre",
        "description": "Quadranti per la corsa: tempo di recupero, VO2 max, frequenza cardiaca, Body Battery e l'attività "
                       "della settimana su un solo schermo, e cifre grandi da leggere in movimento.",
        "text": """
Durante una corsa l'orologio mostra le sue schermate dell'attività, non il quadrante. Il quadrante è ciò che guardi nel resto della giornata: se hai recuperato, come va la settimana, quanta energia ti resta per l'allenamento di stasera. Questi quadranti mettono tutto questo su un solo schermo.

## I dati che contano per chi corre

Su ogni quadrante Glean con dati, ogni spazio può mostrare uno tra fino a venti dati. Per chi corre, quelli utili sono:

- Tempo di recupero: le ore che mancano prima di essere pronto per un allenamento duro.
- VO2 max: la misura di Garmin della tua forma fisica, sugli orologi che la forniscono.
- La frequenza cardiaca di adesso, e Body Battery e stress, per capire quanto sei pronto oggi.
- Punteggio del sonno, per come è andata la notte scorsa.
- Minuti di intensità della settimana, distanza e passi di oggi.

Sugli orologi attuali uno spazio Distanza può mostrare anche la distanza di corsa di questa settimana, contati dal primo giorno della settimana impostato sull'orologio. [[customize-garmin-watch-face|Come cambiare ciò che mostra il quadrante]] spiega come, e [[garmin-watch-face-icons-explained|cosa significa ogni icona]] i disegni accanto ai dati.

## Quadranti costruiti sui tuoi dati

[[lage]] dà un verdetto a ogni dato attorno alla sua ora grande, avanti o indietro rispetto al tuo ritmo, sopra un grafico delle ultime ore. [[kurva]] traccia frequenza cardiaca, Body Battery, stress e pressione nelle ultime ore, ognuno con il suo massimo e minimo. [[vecka]] disegna la tua settimana in sette barre, ogni giorno rispetto al suo obiettivo, con i giorni ancora da venire della settimana scorsa in contorno, così c'è sempre qualcosa da battere.

[[cards:lage,kurva,vecka]]

## Leggibili in movimento

Durante una corsetta di riscaldamento o il rientro a piedi, un quadrante che si legge con un'occhiata vale più di uno fitto. [[tavla]] scrive l'ora in cifre da cartello stradale con quattro dati in caratteri grandi; [[ruta]] mette ogni dato su una piastrella di colore deciso; [[ringar]] mette tre anelli obiettivo attorno a un'ora grande e calma.

[[cards:tavla,ruta,ringar]]

## Ogni passo conta da qualche parte

[[one-more-step]] somma la distanza che l'orologio misura ogni giorno in un viaggio attorno all'equatore, 40.075 km, con lunghezze famose da superare lungo la strada: le tue corse e camminate contano tutte.

Le guide per il [[garmin-forerunner-watch-faces|Forerunner]], il [[garmin-forerunner-165-watch-faces|Forerunner 165]] e il [[garmin-forerunner-970-watch-faces|Forerunner 970]] mostrano cosa si addice a ciascuno schermo.
""",
    },
    {
        "slug": "garmin-analog-watch-face",
        "date": "2026-12-11",
        "title": "I migliori quadranti analogici Garmin: lancette classiche e dati · Glean",
        "h1": "Quadranti analogici per Garmin",
        "description": "Quadranti Connect IQ analogici con vere lancette: un orologio elegante, un quadrante facile da "
                       "leggere, un pannello strumenti, un altimetro da pilota, con i tuoi dati.",
        "text": """
Un quadrante analogico si legge con un'occhiata, dall'angolo delle lancette, prima ancora di aver letto una sola cifra. Questi quadranti sono disegnati come veri quadranti di orologio, ognuno con il suo carattere, e tengono i tuoi dati a portata di mano tutto attorno.

## Classici ed eleganti

[[atelier]] è un orologio elegante per uno smartwatch: un quadrante guilloché soleil, lancette dauphine lucidate, una finestrella giorno-data e tre contatori, con il tuo nome o le tue iniziali sotto le dodici. [[parla]] è un gioiello: un quadrante di madreperla, lancette in oro rosa e una pietra tagliata a ogni ora. [[frost]] è un quadrante invernale di ghiaccio con indici di cristallo e al centro un fiocco di neve che cresce con i tuoi passi.

[[cards:atelier,parla,frost]]

## Facili da leggere

[[visare]] ha dodici grandi numeri e due lancette che non puoi confondere: una lancetta delle ore corta, larga e bianca, e una lunga lancetta dei minuti a colori. È fatto per essere letto senza occhiali.

## Strumenti

[[matare]] è un pannello strumenti: tre indicatori con scale e aghi, quattro dati agli angoli e lancette in contorno per leggerci attraverso. [[flyg]] è un altimetro da pilota, con larghe lancette bianche e la tua quota nelle sue finestrelle; ha un'edizione di prova gratuita. [[dack]] è una ruota da corsa vista di lato, il cui pneumatico si riempie con i tuoi passi.

[[cards:matare,flyg,dack]]

## Con una storia

[[natt]] è un quadrante gotico con la luna nella sua vera fase in una finestrella a ore sei. [[skold]] è uno scudo vichingo rotondo le cui 24 rune si illuminano una a una man mano che i tuoi passi raggiungono l'obiettivo.

[[cards:natt,skold,visare]]

## I secondi, e il quadrante sempre attivo

La maggior parte di questi quadranti ha una lancetta dei secondi, a scatti, continua o spenta: [[garmin-watch-face-with-seconds|quadranti con i secondi]] spiega quando scorre. Su un orologio AMOLED a riposo ognuno tiene un quadrante essenziale, con le lancette in contorno; [[atelier]] accende appena l'1% dello schermo.

La pagina dei [[analog|quadranti analogici]] li mostra tutti insieme.
""",
    },
    {
        "slug": "minimalist-garmin-watch-face",
        "date": "2026-12-11",
        "title": "Quadranti Garmin semplici e minimalisti · Glean",
        "h1": "Quadranti semplici e minimalisti per Garmin",
        "description": "Quadranti Connect IQ essenziali: una griglia svizzera, cifre grandi, l'orizzonte di un pianeta, tre "
                       "anelli calmi, e come semplificare qualsiasi quadrante.",
        "text": """
Un quadrante minimalista mostra prima di tutto l'ora e tiene tutto il resto in sordina. Questi sono disegnati così: un'idea forte ciascuno, tanto nero, e dati solo dove li chiedi.

## L'ora, e poco altro

[[stor]] mette le ore sopra i minuti in cifre alte quanto il tuo orologio consente. [[klar]] impila anche lui l'ora, grande quanto lo schermo consente, con un dato per lato. [[siffra]] fa le cifre grandi quanto lo schermo rotondo le contiene, con un indicatore su ogni lato; ha un'edizione di prova gratuita.

[[cards:stor,klar,siffra]]

## Un design che si nota

[[gitter]] è lo Stile tipografico internazionale al polso: una griglia di sei colonne, ore molto nere sopra i minuti nel tuo colore d'accento, tre dati nelle celle della griglia. [[horisont]] ha un pianeta scuro che sorge sul quadrante, il suo orizzonte una sottile linea di luce che cresce con i tuoi passi, in bianco e nero o in una di quattro tinte. [[ringar]] mette tre calmi anelli obiettivo attorno a un'ora grande.

[[cards:gitter,horisont,ringar]]

## Quieto come la carta

[[vila]], un quadrante gratuito, si legge come un e-reader: una grande ora in un carattere graziato da libro, sopra una clessidra incisa la cui sabbia scorre mentre cammini.

[[cards:vila]]

## Rendere più semplice qualsiasi quadrante

Ogni quadrante Glean ti lascia spegnere i suoi dati, uno per uno, nelle impostazioni, e nascondere i secondi. Meno cose si leggono più in fretta e consumano un po' meno batteria: [[customize-garmin-watch-face|come cambiare ciò che mostra il quadrante]] spiega come. La pagina dei [[simple|quadranti semplici]] li mostra tutti insieme, e [[easy-to-read-garmin-watch-face|i quadranti facili da leggere]] quelli fatti per essere letti senza occhiali.
""",
    },
    {
        "slug": "garmin-christmas-tree-watch-face",
        "date": "2026-12-11",
        "updated": "2026-12-19",
        "title": "Albero di Natale su Garmin: come mettere un albero di Natale sul tuo orologio · Glean",
        "h1": "Come mettere un albero di Natale sul tuo orologio Garmin",
        "description": "Un albero di Natale sul tuo Garmin in due minuti: un quadrante il cui albero decori camminando, "
                       "luce dopo luce, con una stella al tuo obiettivo e il conto alla rovescia fino a Natale.",
        "text": """
Un albero di Natale sul tuo Garmin è un quadrante: lo installi dal telefono e l'orologio lo indossa finché non ne scegli un altro. Questo fa di più che restare lì: l'albero lo addobbi tu, a ogni passo.

## Passo dopo passo

1. Sul telefono, apri l'app Connect IQ Store e controlla che il tuo orologio sia selezionato in alto.
2. Cerca Gran, oppure apri [[gran]] qui e scegli il pulsante dello store.
3. Scegli Installa. Gran si paga una volta, tramite Garmin; tieni l'orologio vicino al telefono mentre si sincronizza.
4. Sull'orologio, tieni premuto il pulsante Menu, scegli Quadrante e seleziona Gran. Su un Venu o un vívoactive touch, tieni invece premuto il quadrante stesso.

[[cards:gran]]

## Addobba l'albero mentre ti muovi

[[gran]] è un abete in una notte di neve con 24 luci tra i rami. Al mattino sono spente e si accendono una alla volta man mano che i passi aumentano; la stella in cima si accende quando raggiungi l'obiettivo del giorno. Cammina di più e l'albero è tutto addobbato; riposati e ti aspetta. Nelle impostazioni le luci possono seguire la Body Battery, i minuti di intensità o i piani invece dei passi.

## I giorni a Natale sotto l'albero

Gran conta sotto l'albero, accanto ai regali, i giorni fino al giorno di Natale. Può contare anche fino alla Vigilia o a San Silvestro, o lasciare spento il conto alla rovescia, e i suoi quattro dati mostrano frequenza cardiaca, meteo, Body Battery e altro.

## Come piace a te

- Cinque temi: Midnight, Snowfall, Nordic, Gold e Candy
- Luci multicolori, bianco caldo, oro o blu
- Neve che cade leggera, fitta o per niente, e neve sui rami o no
- 12 o 24 ore, secondi e data attivi o no

## Un albero gigante, o un albero in una palla di neve

[[julnatt]] mette numeri grandi e leggibili sopra un albero gigante illuminato in una piazza innevata. [[glob]] racchiude una casetta, il suo albero di Natale e la slitta di Babbo Natale in una palla di neve, e ha un'edizione di prova gratuita: installala e il quadrante intero funziona per due giorni prima che tu decida. Per tenerlo, compralo nello store o prendi qui un [[unlock|codice di sblocco]].

[[cards:julnatt,glob]]

## Quando l'albero non compare

Un quadrante che resta in coda, o che non compare mai sull'orologio, non ci è ancora arrivato: [[garmin-watch-face-not-showing|un quadrante che non si installa o non compare]] passa in rassegna le soluzioni, e [[install-garmin-watch-face|come installare un quadrante]] ogni passaggio.

## Altro per le feste

La slitta di Babbo Natale davanti alla luna, Babbo Natale in persona, una famiglia di pupazzi di neve e un maglione natalizio che si lavora da solo mentre cammini: la pagina dei [[christmas|quadranti di Natale]] li mostra tutti.
""",
    },
    {
        "slug": "garmin-new-year-countdown-watch-face",
        "date": "2026-12-19",
        "title": "Quadranti Garmin con conto alla rovescia di Capodanno: fuochi d'artificio, champagne, mezzanotte · Glean",
        "h1": "Quadranti Garmin con conto alla rovescia di Capodanno",
        "description": "Conta fino a Capodanno sul tuo Garmin: fuochi d'artificio che si accendono con i tuoi passi, una "
                       "torre di champagne, un orologio a numeri romani per la mezzanotte e un quadrante per il tuo buon proposito.",
        "text": """
A San Silvestro il tuo orologio conta per te: i giorni a Capodanno per tutto dicembre e, sulla maggior parte di questi quadranti, le ore e i minuti l'ultimo giorno e poi gli ultimi secondi fino a mezzanotte. Funzionano sugli orologi Garmin rotondi, dal fēnix e dal Forerunner al Venu e al vívoactive.

## Fuochi d'artificio che sono i tuoi dati

[[salva]] spara tre fuochi d'artificio sopra una città di notte, e ognuno è un indicatore: i suoi raggi si accendono uno alla volta mentre salgono i passi, la Body Battery o la frequenza cardiaca, e all'obiettivo sboccia con un secondo anello di scintille. Il conto alla rovescia sta sui tetti, sotto un'ora grande e decisa.

[[nyar]] mette numeri grandi e leggibili sotto i fuochi di San Silvestro sopra un borgo antico innevato, con i giorni a Capodanno, un dato a scelta e una barra dell'obiettivo.

[[cards:salva,nyar]]

## Champagne a mezzanotte

[[bubbel]] è art déco in oro su nero: una torre di coppe di champagne che si riempie coppa dopo coppa con i tuoi passi, quattro dati, un'ora elegante e il conto alla rovescia di Capodanno accanto a una bottiglia di bollicine.

## Una torre dell'orologio a mezzanotte

[[tolv]] è un quadrante analogico classico per la mezzanotte: numeri romani con il XII in oro, lancette dorate, un quadrantino con il conto alla rovescia di Capodanno e coriandoli che cadono sul quadrante da mezzanotte meno dieci all'una di notte.

[[cards:bubbel,tolv]]

## Una stellina che brucia con la tua giornata

[[bloss]] piega una stellina scintillante lungo il bordo, che si consuma man mano che passa la giornata, sotto un'ora al neon luminosa, con tre spazi per il conto alla rovescia, la frequenza cardiaca e i passi.

## Mantieni il tuo proposito

[[lofte]] dispone l'anno intero come un orologio: dodici calendari mensili in cui si accende ogni giorno in cui raggiungi l'obiettivo, con la tua serie e i giorni riusciti al centro. Scegli passi, piani o minuti di intensità come proposito. Fino a mezzanotte conta fino a Capodanno; il 1° gennaio inizia un anno nuovo.

[[cards:bloss,lofte]]

## Dopo mezzanotte

A Capodanno Salva, Bubbel, Tolv e Bloss mostrano le cifre del nuovo anno. Se preferisci vedere altro, il posto del conto alla rovescia accoglie tutto l'anno uno qualsiasi dei loro dati. Tra i [[christmas|quadranti di Natale]], anche [[gran]], [[tomte]] e [[snemand]] possono contare fino a San Silvestro.

## Come installarne uno

Apri l'app Connect IQ Store sul telefono con il tuo orologio selezionato, cerca il quadrante per nome o aprilo dalla sua pagina qui, e scegli Installa. [[install-garmin-watch-face|Come installare un quadrante]] spiega ogni passaggio.
""",
    },
    {
        "slug": "chinese-new-year-garmin-watch-face",
        "date": "2026-12-19",
        "title": "Quadrante Capodanno cinese per Garmin: conto alla rovescia al Capodanno lunare 2027 · Glean",
        "h1": "Un quadrante per il Capodanno cinese su Garmin",
        "description": "Conta sul tuo Garmin fino al Capodanno lunare del 6 febbraio 2027, l'anno della Capra, sotto "
                       "lanterne rosse, con numeri grandi, i tuoi dati e una barra dell'obiettivo.",
        "text": """
Il Capodanno lunare 2027 cade sabato 6 febbraio, primo giorno dell'anno della Capra. [[varfest]] lo conta sul tuo Garmin, sotto lanterne rosse appese sopra una vecchia strada di notte.

[[cards:varfest]]

## Il conto alla rovescia

Una piccola lanterna e i giorni rimasti stanno accanto all'ora. Durante la festa, dal giorno di Capodanno alla Festa delle Lanterne, il quindicesimo giorno, la lanterna compare da sola; poi il quadrante conta fino a quello dell'anno dopo, con le date incluse fino al 2038, pronto per ogni Festa di Primavera a venire.

## Un'ora che si legge

L'ora sta su una riga, larga quanto lo schermo rotondo consente: le ore in bianco, i minuti nel colore del tuo tema, ogni cifra contornata perché resti nitida sulle lanterne. La data è nella lingua del tuo orologio, con i secondi accanto all'ora e la batteria in alto.

## I tuoi dati

- Due dati: il conto alla rovescia, la frequenza cardiaca, il meteo, i passi, la Body Battery, il punteggio del sonno e altro, tra venti fonti
- Una barra dell'obiettivo per passi, piani, minuti di intensità, Body Battery, batteria o stress
- Quattro temi, Gold, Red, Jade e Blossom, oppure l'immagine spenta per un quadrante nero e semplice
- 12 o 24 ore, °C o °F

## Come installarlo

Apri l'app Connect IQ Store sul telefono con il tuo orologio selezionato, cerca Varfest o aprilo dalla sua pagina qui, e scegli Installa. [[install-garmin-watch-face|Come installare un quadrante]] spiega ogni passaggio.

## Altri quadranti di festa

I [[christmas|quadranti di Natale]] contano fino a Natale, e [[garmin-new-year-countdown-watch-face|i quadranti con conto alla rovescia di Capodanno]] fino alla mezzanotte del 31 dicembre.
""",
    },
]
