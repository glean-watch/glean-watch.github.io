"""Le parole proprie delle pagine di elenco, in italiano: build.py's guide()
puts each under its page's grid; the keys and the syntax are as in en.py."""

PAGES = {
    "christmas": """
## Come mettere un albero di Natale sul tuo Garmin

Installa [[gran]] dall'app Connect IQ Store sul telefono e sceglilo sull'orologio: un abete di cui accendi le 24 luci con i tuoi passi, con una stella al tuo obiettivo. [[garmin-christmas-tree-watch-face|Come mettere un albero di Natale sul tuo Garmin]] lo spiega passo dopo passo, e dopo Natale passano il testimone [[garmin-new-year-countdown-watch-face|i quadranti con conto alla rovescia di Capodanno]].

## Il conto alla rovescia per Natale

La maggior parte di questi quadranti conta i giorni che mancano a Natale. [[gran]] li mostra sotto l'albero, accanto ai regali; [[tomte]], [[snemand]], [[julnatt]] e [[glob]] danno al conto alla rovescia un dato tutto suo: un pacchettino e i giorni che restano. Gran, Tomte e Snemand possono contare anche fino alla Vigilia o a Capodanno, e su Tomte, Snemand, Julnatt e Glob un altro dato può prendere il posto del conto alla rovescia quando le feste sono passate.

## Un'immagine, e un'ora che si legge

[[tomte]] è un Babbo Natale che ride accanto a un'ora grande e chiara; [[snemand]] una famiglia di pupazzi di neve con sciarpe rosse. [[julnatt]] mette numeri grandi su un enorme albero di Natale illuminato in una piazza innevata, e [[glob]] racchiude in una palla di neve una casetta innevata e la slitta di Babbo Natale. Ogni cifra è tracciata su un contorno scuro, così l'ora resta nitida su luci e neve.

## Quadranti che si riempiono mentre ti muovi

[[gran]] accende una dopo l'altra le 24 lampadine del suo albero man mano che i passi si sommano, e la stella quando raggiungi l'obiettivo. [[kofta]] veste l'orologio con un maglione natalizio nordico la cui fascia di renne si lavora da sola, punto dopo punto, mentre cammini.

## Provalo prima

[[glob]] ha un'edizione di prova gratuita: installala dal Connect IQ Store e il quadrante completo funziona per due giorni prima che tu decida. La [[help#install|pagina di aiuto]] (in inglese) spiega come installare un quadrante.
""",

    "big-numbers": """
## Fatti per essere letti con un'occhiata

Questi quadranti mettono l'ora al primo posto, con cifre grandi quanto lo schermo rotondo consente: di corsa, in pieno sole, dall'altra parte della stanza o al mattino prima di mettere gli occhiali. Si distinguono per ciò che mostrano oltre all'ora.

## Le cifre più grandi

[[siffra]], [[stor]] e [[klar]] impilano le ore sopra i minuti, così ogni cifra può essere alta il doppio di quanto consenta una sola riga. [[gitter]] dispone la stessa pila in una griglia svizzera. [[rad]] e [[tavla]] tengono l'ora su una riga in cifre grandi, con i dati in caratteri grandi sotto.

## Numeri grandi e i tuoi dati

[[knut]], [[kol]] e [[datum]] uniscono un'ora grande a tanti dati: frequenza cardiaca, passi, Body Battery, meteo e altro. [[ringar]] aggiunge tre tranquilli anelli degli obiettivi.

## Analogico e orologio del giorno

[[visare]] è un quadrante analogico con dodici numeri grandi e due lancette impossibili da confondere. [[dag]] scrive il giorno della settimana per intero e dice se è mattina, pomeriggio, sera o notte.

## Su ogni schermo

Su uno schermo MIP (memory-in-pixel), che si legge meglio alla luce del giorno, una cifra scura su fondo chiaro è spesso la più nitida: così la disegna [[klar]], e [[stor]] ha un tema Paper. Su AMOLED le cifre sono bianche o colorate sul nero.
""",

    "data": """
## Tutto ciò che controlli, su un solo quadrante

Un quadrante di dati mette attorno all'ora i numeri che guardi tutto il giorno: frequenza cardiaca, passi, Body Battery, stress, il meteo con massima e minima del giorno, alba e tramonto, calorie, piani, altitudine e, sugli orologi più recenti, VO2 max e punteggio del sonno. Sulla maggior parte di questi quadranti ogni spazio si sceglie tra fino a venti fonti, oppure resta vuoto.

## Quanti dati

[[datum]] ne mostra dodici, [[lage]] quattordici, e ogni numero di Lage Pro ti dice anche se va bene: avanti rispetto al tuo ritmo o indietro. [[karta]] ne mette otto su una mappa topografica scura, [[logg]] sette righe, ognuna con una barra o una curva delle ultime due ore, e [[knut]] sei con due indicatori degli obiettivi e il numero della settimana.

## Leggibili a braccio teso

[[ruta]] dà a ogni dato una tessera di colore deciso, con il numero grande quanto la tessera consente, e [[tavla]] e [[rad]] scrivono i loro in caratteri grandi. [[dygn]] disegna la tua giornata come un anello di 24 ore illuminato dall'alba al tramonto; [[prognos]] fa della temperatura delle prossime dodici ore il crinale di una collina.

## Tocca un dato

Sulla maggior parte di questi quadranti, su un orologio con touchscreen, tieni premuto un dato per aprirlo per intero sull'orologio, o la data per aprire il calendario.
""",

    "instinct": """
## Quadranti per l'Instinct in bianco e nero

Garmin Instinct 3 Solar e Instinct E hanno uno schermo tutto loro: in bianco e nero, con una piccola finestra rotonda in alto a destra. Pochi quadranti sono disegnati per esso. Questi sì, e ognuno funziona anche sugli orologi rotondi a colori.

## Cosa fa ciascuno

[[kol]] è un pannello dati tattico su carbonio intrecciato: un'ora molto grande, due indicatori ad arco, cinque dati e una barra dell'obiettivo. [[gitter]] dispone ore pesanti sopra i minuti in una griglia svizzera a sei colonne, con tre dati nelle sue celle. [[flyg]] è un altimetro d'aereo dalle lancette larghe, con altitudine e pressione nelle sue finestre.

## La finestra rotonda

Nessuno è un quadrante a colori rimpicciolito alla meglio: ognuno è ridisegnato per lo schermo in bianco e nero, e ognuno dà un compito alla finestra rotonda. Kol vi mette la frequenza cardiaca su un anello, Gitter i secondi, e su Flyg diventa il tamburo dell'altitudine. Scegli scuro su chiaro o chiaro su nero.

## Provalo prima

Ognuno ha un'edizione di prova gratuita sul Connect IQ Store: il quadrante completo per due giorni, sul tuo orologio, prima di acquistarlo.

## Come scaricare un quadrante su un Instinct 3

Apri l'app Connect IQ Store sul telefono con il tuo Instinct selezionato in alto, cerca Kol, Gitter o Flyg e scegli Installa: ognuno ha un'edizione di prova gratuita accanto a quella a pagamento. Sull'orologio, tieni premuto il pulsante Menu, scegli Quadrante e selezionalo. [[garmin-instinct-watch-faces|Quadranti per il Garmin Instinct]] dice su quali Instinct funziona ciascuno.
""",

    "halloween": """
## Zucche, un cimitero e la luna

[[lykt]] trasforma l'intero quadrante in una zucca intagliata: l'ora è il suo ghigno, ogni occhio porta un dato e il naso si riempie con la tua Body Battery. [[pumpa]] è un campo di zucche al tramonto le cui sette lanterne si accendono una alla volta man mano che i passi si sommano. [[dimma]] è un cimitero al chiaro di luna dove la nebbia si alza mentre la tua Body Battery si riempie.

## Scegli la notte

Lykt è disponibile in cinque zucche: arancione classico, una zucca fantasma bianca con un bagliore blu e freddo, rosso brace, verde veleno e una zucca nera di mezzanotte. Il campo di Pumpa può restare al tramonto o passare a brina, oro del raccolto, notte o luna di sangue, oppure lasciare che il cielo segua il sole. La notte di Dimma può essere serena, con la luna di sangue, all'ora delle streghe, nella nebbia o all'ora blu.

## Tutti gratuiti

Tutti e tre sono gratuiti sul Connect IQ Store. La luna di Pumpa e Dimma mostra la sua fase reale, così restano giusti anche molto dopo ottobre.
""",

    "digital": """
## L'ora in cifre, e la tua giornata intorno

I quadranti digitali scrivono l'ora in cifre e costruiscono il resto con i tuoi dati. Alcuni puntano alla lettura con un'occhiata, altri a vedere tutto insieme.

## Grandi e chiari

[[rad]] e [[tavla]] mettono l'ora su una riga in cifre grandi, con i dati in caratteri grandi sotto. [[kol]] è un pannello tattico con un'ora molto grande, e funziona anche sull'Instinct in bianco e nero.

## Tanti dati

[[datum]] mostra dodici dati, [[lage]] quattordici indicando se ognuno va bene, [[karta]] otto su una mappa topografica e [[knut]] sei con indicatori degli obiettivi. [[ruta]] dà a ciascuno una tessera di colore deciso, [[blackline]] aggiunge un nastro della rotta della bussola, e [[kurva]] traccia le ultime ore di frequenza cardiaca, Body Battery, stress e pressione.

## La giornata e il meteo

[[dygn]] disegna la giornata come un anello di 24 ore illuminato dall'alba al tramonto, e [[prognos]] trasforma la previsione delle prossime dodici ore in un paesaggio.

## Corse

[[varv]] è uno schermo di cronometraggio da gara i cui settori diventano viola quando gli obiettivi sono raggiunti, e [[ratt]] il centro di un volante da corsa con quindici luci del cambio che si accendono con i tuoi passi.
""",

    "fun": """
## Quadranti che fanno qualcosa mentre ti muovi

I quadranti divertenti trasformano la tua giornata in un'immagine che cambia. Cammina, e succede qualcosa: [[raket]] porta un razzo dalla Terra alla Luna e lo fa atterrare al tuo obiettivo di passi, e su [[bana]] un'auto fa il giro del circuito una volta all'ora. Su [[klotter]] una pagina di quaderno scarabocchiata si colora man mano che gli obiettivi si riempiono.

## Natale

Qui vive la maggior parte dei quadranti natalizi: Babbo Natale su [[tomte]], una famiglia di pupazzi di neve su [[snemand]], una palla di neve su [[glob]], un albero illuminato su una piazza su [[julnatt]], un albero le cui luci si riempiono con i tuoi passi su [[gran]] e un maglione natalizio lavorato a maglia su [[kofta]]. Li trovi tutti nella [[christmas|pagina di Natale]].

## Halloween

[[lykt]] è una zucca intagliata in cui ogni foro ha un compito, e [[pumpa]] un campo di zucche che si illumina mentre cammini. Entrambi sono gratuiti.
""",

    "nature": """
## Un paesaggio che segue la tua giornata

Nei quadranti natura l'immagine sono i tuoi dati, e la leggi come il paesaggio vero. Su [[fjell]] le vette sono roccia nuda a colazione, e la linea della neve scende lungo la montagna man mano che l'obiettivo di passi si riempie. Su [[blom]] diciotto fiori di ciliegio si chiudono dalle punte man mano che la giornata consuma la tua Body Battery, e ognuno lascia cadere un petalo sull'erba. [[eng]] è un campo di lavanda e [[lov]] un ramo d'acero in autunno, entrambi seguono la tua Body Battery, e [[krans]] è una ghirlanda di dodici fiori che si aprono uno alla volta mentre cammini.

## Un cielo che segue il sole

Fjell, Blom, Eng e Löv dipingono il cielo del colore dell'ora: l'alba dopo il sorgere del sole, l'azzurro durante il giorno, il crepuscolo prima del tramonto e una notte stellata dopo. Oppure tieni un solo cielo tutto il giorno.

## Luce

[[gren]], [[ormbunke]] e [[dyning]] sono frattali di luce: un albero di braci, una felce verde e un'onda turchese, ognuno accanto a una colonna pulita con l'ora, la data e quattro dati a tua scelta. [[norrsken]] mette numeri grandi e facili da leggere sopra l'aurora boreale su montagne innevate, con un contorno scuro perché restino nitidi anche sulla tenda di luce più intensa.
""",

    "analog": """
## Le lancette, e ciò che sta tra loro

I quadranti analogici tengono le lancette e aggiungono ciò che sa uno smartwatch. [[atelier]] è un classico orologio elegante con quadrante guilloché soleil, tre contatori e una finestrella giorno-data, e [[matare]] un pannello strumenti con tre indicatori con scale e aghi, quattro dati negli angoli e lancette profilate, leggibili sopra ogni cosa.

## Facile da leggere

[[visare]] è fatto per essere letto senza occhiali: dodici numeri grandi in stile segnaletica stradale e due lancette che non confonderai mai, quella delle ore corta, larga e bianca, quella dei minuti lunga e colorata.

## Ognuno con la sua storia

[[parla]] è madreperla e oro rosa, con pietre tagliate alle ore e una perla che avanza fino al tuo obiettivo di passi. [[natt]] è gotico, con lancette d'osso, caratteri gotici e la luna nella sua fase reale in una finestrella alle sei. [[frost]] ha un quadrante di ghiaccio con la brina sul bordo e un fiocco di neve che cresce con i tuoi passi. [[dack]] è disegnato come una ruota da corsa la cui fascia dello pneumatico si riempie con i tuoi passi, e [[flyg]] è un altimetro d'aereo, con altitudine e pressione nelle sue finestre, che funziona anche sull'Instinct in bianco e nero.
""",

    "simple": """
## L'ora, e poco altro

I quadranti semplici mostrano l'ora in grande e tengono tutto il resto fuori dai piedi. [[klar]] impila ore pesanti sopra i minuti, così le cifre possono essere alte il doppio di quanto consenta una sola riga, con un dato per lato e nient'altro. Sugli schermi MIP è nero su bianco, che alla luce del giorno si legge meglio; un'impostazione lo inverte.

[[stor]] rende ogni cifra alta quasi un terzo dello schermo, bianca su nero o scura nel tema bianco Paper, per leggerla dall'altra parte della stanza prima di mettere gli occhiali. Una barra sottile tra le righe si riempie con i tuoi passi, così il progresso si vede senza leggere nulla.

## Dettagli tranquilli

[[ringar]] circonda un'ora grande e calma con tre anelli degli obiettivi, ognuno indicato nel proprio colore, così è chiaro quale sia quale. [[gitter]] dispone ore pesanti sopra i minuti in una griglia svizzera a sei colonne, con tre dati nelle celle, e funziona anche sull'Instinct in bianco e nero.
""",

    "geek": """
## Per chi legge il codice

[[kod]] mostra l'ora come un diff: il minuto appena trascorso rimosso su una riga rossa, quello attuale aggiunto su una verde, e i tuoi dati come righe puntate che diventano verdi quando l'obiettivo è raggiunto. [[tanke]] è un terminale che pensa sempre: accanto a uno spinner compare un verbo nuovo ogni minuto, e sotto pendono i tuoi obiettivi come una lista di cose da fare che si spunta da sola.

## I dati, in stile terminale

[[logg]] scrive sotto l'ora sette righe di dati in un carattere monospaziato, ognuna con una barra di dieci celle verso l'obiettivo o le ultime due ore come curva, sopra un prompt con un cursore fermo. Il suo cursore non lampeggia, come quello di Tanke: un lampeggio sveglierebbe l'orologio ogni secondo.

## L'HUD di un videogioco

[[stad]] è l'HUD di un videogioco open world sulla mappa di una città inventata: cinque stelle per il tuo stress, i passi come denaro, barre di salute e armatura per Body Battery e batteria, e la freccia del giocatore che punta al minuto.
""",

    "stylish": """
## Quadranti da indossare

Nei quadranti eleganti conta l'aspetto tanto quanto ciò che mostrano. [[glimt]] ti saluta, da buongiorno a buonanotte a seconda dell'ora, in una sfumatura dal blu al rosa passando per il viola, con i passi che riempiono un arco degli stessi colori sul bordo e quattro dati in etichette arrotondate.

[[horisont]] fa sorgere un pianeta scuro sul quadrante. Il suo orizzonte è una sottile linea di luce che si accende da sinistra man mano che i passi si sommano, con un bagliore in testa come un'alba vista dall'orbita, sotto l'ora in un carattere largo e pesante.

[[stjarna]] disegna la tua costellazione dello zodiaco con le stelle vere, ognuna al suo posto e con la sua luminosità reali. Le stelle sono la tua Body Battery e si spengono una a una man mano che la giornata la consuma, e accanto alla data la luna mostra la sua fase reale.

## Gratis

[[vila]] è la schermata che un e-reader mostra a riposo: un'ora grande in carattere con grazie sopra una clessidra incisa la cui sabbia scende mentre cammini. È gratuito sul Connect IQ Store.
""",

    "fantasy": """
## Storie al polso

I quadranti fantasy raccontano una piccola storia lungo la tua giornata. Su [[vik]], una baia del nord al crepuscolo sotto i rami dell'albero del mondo, una nave vichinga dalla vela a righe salpa al mattino dalla riva ovest e attraversa l'acqua a remi man mano che arrivano i passi, fino ad approdare al tuo obiettivo.

[[skold]] è uno scudo vichingo rotondo di assi di quercia con il bordo di ferro. Le 24 rune del futhark antico sono incise sul bordo e si accendono una a una come braci man mano che i passi riempiono l'obiettivo, finché tutto il bordo arde. Scegli la quercia nuda o una vernice sangue, corvo, gelo o muschio.

[[dimma]] è un cimitero su una collina di notte, dove un banco di nebbia copre ogni lapide quando sei sfinito e si alza mentre la tua Body Battery si ricarica. La sua luna mostra la fase reale. Dimma è gratuito.
""",

    "retro": """
## Vecchia tecnologia, nuovo orologio

[[artefact]] è uno strumento d'epoca in una cassa tornita: quattro tubi Nixie con i catodi spenti visibili dietro ogni cifra, i due punti al neon che pulsano ogni secondo, un VU meter il cui ago segue l'obiettivo di passi e spie al neon per telefono, messaggi, sveglia e Non disturbare. Cinque colori dei tubi e tre finiture della cassa.

[[kust]] scrive l'ora in tubi al neon luminosi su una costa al tramonto, con palme ai lati, e il suo sole affonda nel mare man mano che i passi riempiono l'obiettivo.

[[hoppa]] è un livello di un videogioco in pixel art: un gatto rosso con la sciarpa rossa corre verso la bandiera mentre cammini, raccogliendo monete, e cinque cuori sopra di lui sono la tua Body Battery. Raggiungi l'obiettivo e la bandiera si alza. Le cifre sono costruite blocco per blocco per ogni schermo, così restano perfettamente nitide.
""",

    "utility": """
## Quadranti che fanno bene una cosa sola

[[siffra]] mostra l'ora grande quanto lo schermo rotondo la contiene, le ore sopra i minuti, con un indicatore su ogni lato e due dati, e dopo il tramonto passa ai rossi notturni che non affaticano gli occhi al buio. Ha un'edizione di prova gratuita.

[[dag]] è un orologio del giorno. Scrive il giorno della settimana per intero e a lettere grandi, e sotto se è mattina, pomeriggio, sera o notte, con l'ora e la data con l'anno. È per chi perde il conto dei giorni, e scrive le parti del giorno in dieci lingue.

[[vecka]] mostra la tua settimana come sette barre, una al giorno, dal primo giorno della settimana impostato sull'orologio. I giorni che hanno raggiunto l'obiettivo sono illuminati, e quelli ancora da venire mostrano in contorno quelli della settimana scorsa, così c'è sempre qualcosa da battere. Sotto, il totale della settimana, la media giornaliera e quanti giorni hanno raggiunto l'obiettivo.
""",

    "paid": """
## Si compra una volta

Un quadrante Glean a pagamento è un acquisto unico sul Connect IQ Store, tramite Garmin: nessun abbonamento, e ogni aggiornamento successivo del quadrante è incluso. Lo store mostra il prezzo prima dell'acquisto, e il quadrante si installa come qualsiasi altro, dall'app Connect IQ sul telefono o dallo store sull'orologio.

## Cosa offre un quadrante a pagamento

La maggior parte dei quadranti a pagamento ti fa scegliere ogni dato tra fino a venti fonti, dalla frequenza cardiaca e la Body Battery al meteo, al VO2 max e al punteggio del sonno. Offrono diversi temi, seguono il formato 12 o 24 ore dell'orologio o ti lasciano impostarlo, e scrivono la data nella lingua dell'orologio. Su un orologio con touchscreen, tieni premuto un dato per aprirlo per intero.

## Prova prima di comprare

Alcuni quadranti a pagamento hanno anche un'edizione di prova gratuita: il quadrante completo per due giorni, sul tuo orologio. Li trovi nella [[trial|pagina Prova gratuita]].
""",

    "trial": """
## Come funziona la prova gratuita

Ognuno di questi quadranti ha una seconda scheda sul Connect IQ Store, la sua edizione di prova gratuita. Installala e il quadrante completo funziona per due giorni sul tuo orologio, con tutte le impostazioni, così vedi come si legge sul tuo schermo e con la tua luce prima di pagare.

## Dopo la prova

Passati i due giorni, il quadrante mostra una schermata bloccata senza l'ora, solo con un codice QR per la pagina di sblocco e il suo Watch ID. Per tenerlo, acquista il quadrante sul Connect IQ Store, oppure acquista un [[unlock|codice di sblocco]] su questo sito e inseriscilo nelle impostazioni dell'edizione di prova nell'app Garmin Connect: da quel momento funziona per sempre, senza reinstallare nulla.

## Se lo store non accetta il tuo pagamento

Garmin non vende app a pagamento in tutti i paesi. Il codice di sblocco si paga invece su questo sito, così l'edizione di prova diventa il quadrante completo ovunque tu sia. Ogni codice vale per un orologio e nasce dal Watch ID che il quadrante mostra.
""",
}
