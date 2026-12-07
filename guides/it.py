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
]
