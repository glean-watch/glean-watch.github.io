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
        "title": "Quadranti per Garmin Forerunner 265, 965, 570 e 970 · Glean",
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
]
