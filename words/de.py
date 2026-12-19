"""Die eigenen Worte der Listenseiten, auf Deutsch: build.py's guide() puts
each under its page's grid; the keys and the syntax are as in en.py."""

PAGES = {
    "christmas": """
## So kommt ein Weihnachtsbaum auf Ihre Garmin

Installieren Sie [[gran]] aus der App Connect IQ Store auf dem Smartphone und wählen Sie es dann auf der Uhr: eine Fichte, deren 24 Lichter Sie mit Ihren Schritten anschalten, mit einem Stern am Ziel. [[garmin-christmas-tree-watch-face|So kommt ein Weihnachtsbaum auf Ihre Garmin]] erklärt es Schritt für Schritt, und nach Weihnachten übernehmen [[garmin-new-year-countdown-watch-face|die Zifferblätter mit Countdown bis Neujahr]].

## Countdown bis Weihnachten

Die meisten dieser Zifferblätter zählen die Tage bis Weihnachten. [[gran]] zeigt sie unter dem Baum, neben den Geschenken; [[tomte]], [[snemand]], [[julnatt]] und [[glob]] geben dem Countdown einen eigenen Wert: ein kleines Paket und die verbleibenden Tage. Gran, Tomte und Snemand zählen auf Wunsch auch bis Heiligabend oder Silvester, und bei Tomte, Snemand, Julnatt und Glob kann nach den Feiertagen ein anderer Wert den Platz des Countdowns übernehmen.

## Ein Bild und eine Uhrzeit, die man lesen kann

[[tomte]] ist ein lachender Weihnachtsmann neben einer großen, klaren Uhrzeit, [[snemand]] eine Schneemannfamilie mit roten Schals. [[julnatt]] setzt große Ziffern über einen riesigen, leuchtenden Weihnachtsbaum auf einem verschneiten Marktplatz, und [[glob]] zeigt ein verschneites Häuschen und den Schlitten des Weihnachtsmanns in einer Schneekugel. Jede Ziffer hat eine dunkle Kontur, damit die Uhrzeit auf den Lichtern und dem Schnee scharf bleibt.

## Zifferblätter, die sich mit jeder Bewegung füllen

[[gran]] zündet die 24 Lichter seines Baums eines nach dem anderen an, während Ihre Schritte zusammenkommen, und den Stern, wenn Sie Ihr Ziel erreichen. [[kofta]] kleidet die Uhr in einen nordischen Weihnachtspullover, dessen Rentierband sich Masche für Masche selbst strickt, während Sie gehen.

## Erst testen

[[glob]] hat eine kostenlose Testversion: Installieren Sie sie aus dem Connect IQ Store, und das ganze Zifferblatt läuft zwei Tage, bevor Sie sich entscheiden. Wie man ein Zifferblatt installiert, zeigt die [[help#install|Hilfeseite]] (auf Englisch).
""",

    "big-numbers": """
## Mit einem Blick zu lesen

Diese Zifferblätter stellen die Uhrzeit an erste Stelle, in Ziffern so groß, wie es der runde Bildschirm zulässt: beim Laufen, in praller Sonne, quer durch den Raum oder morgens, bevor die Brille auf der Nase sitzt. Sie unterscheiden sich darin, was sie sonst noch zeigen.

## Die größten Ziffern

[[siffra]], [[stor]] und [[klar]] stellen die Stunden über die Minuten, damit jede Ziffer doppelt so hoch sein kann, wie eine Zeile es erlaubt. [[gitter]] setzt denselben Stapel in ein Schweizer Raster. [[rad]] und [[tavla]] halten die Uhrzeit in einer Zeile mit großen Ziffern, darunter Werte in großer Schrift.

## Große Ziffern und Ihre Daten

[[knut]], [[kol]] und [[datum]] verbinden eine große Uhrzeit mit vielen Werten: Herzfrequenz, Schritte, Body Battery, Wetter und mehr. [[ringar]] fügt drei ruhige Zielringe hinzu.

## Analog und Tagesuhr

[[visare]] ist ein analoges Zifferblatt mit zwölf großen Ziffern und zwei Zeigern, die man nicht verwechseln kann. [[dag]] schreibt den Wochentag aus und sagt, ob Morgen, Nachmittag, Abend oder Nacht ist.

## Auf jedem Bildschirm

Auf einem MIP-Bildschirm (memory-in-pixel), der sich bei Tageslicht am besten liest, ist eine dunkle Ziffer auf hellem Grund oft am klarsten: [[klar]] zeichnet sie dort so, und [[stor]] hat ein Paper-Theme. Auf AMOLED sind die Ziffern weiß oder farbig auf Schwarz.
""",

    "data": """
## Alles, was Sie prüfen, auf einem Zifferblatt

Ein Daten-Zifferblatt legt die Zahlen, auf die Sie den ganzen Tag schauen, um die Uhrzeit: Herzfrequenz, Schritte, Body Battery, Stress, das Wetter mit Höchst- und Tiefstwert des Tages, Sonnenauf- und -untergang, Kalorien, Etagen, Höhe und auf neueren Uhren VO2max und Schlafwert. Bei den meisten dieser Zifferblätter wählen Sie jedes Feld selbst, aus bis zu zwanzig Quellen, oder lassen es leer.

## Wie viele Werte

[[datum]] zeigt zwölf, [[lage]] vierzehn, und jede Zahl in Lage Pro sagt Ihnen auch, ob sie gut ist: vor Ihrem Tempo oder dahinter. [[karta]] legt acht über eine dunkle topografische Karte, [[logg]] sieben Zeilen mit je einem Balken oder einer Zwei-Stunden-Kurve, und [[knut]] sechs mit zwei Zielanzeigen und der Kalenderwoche.

## Auf Armlänge lesbar

[[ruta]] gibt jedem Wert eine kräftige Farbkachel, die Zahl so groß, wie die Kachel es erlaubt, und [[tavla]] und [[rad]] schreiben ihre Werte in großer Schrift. [[dygn]] zeichnet Ihren Tag als 24-Stunden-Ring, der von Sonnenaufgang bis Sonnenuntergang leuchtet; [[prognos]] macht die Temperatur der nächsten zwölf Stunden zum Kamm eines Hügels.

## Einen Wert berühren

Bei den meisten dieser Zifferblätter halten Sie auf einer Uhr mit Touchscreen einen Wert gedrückt, um ihn auf der Uhr ganz zu öffnen, oder das Datum, um Ihren Kalender zu öffnen.
""",

    "instinct": """
## Zifferblätter für die schwarz-weiße Instinct

Die Garmin Instinct 3 Solar und Instinct E haben einen ganz eigenen Bildschirm: schwarz-weiß, mit einem kleinen runden Fenster oben rechts. Nur wenige Zifferblätter sind dafür gezeichnet. Diese schon, und jedes läuft auch auf den runden Farbuhren.

## Was jedes kann

[[kol]] ist ein taktisches Datenpanel auf gewebtem Carbon: eine sehr große Uhrzeit, zwei Bogenanzeigen, fünf Werte und ein Zielbalken. [[gitter]] setzt schwere Stunden über die Minuten in ein sechsspaltiges Schweizer Raster, mit drei Werten in seinen Zellen. [[flyg]] ist ein Flugzeug-Höhenmesser mit breiten Zeigern, Höhe und Luftdruck in ihren Fenstern.

## Das runde Fenster

Keines davon ist ein verkleinertes Farbzifferblatt: Jedes ist für den schwarz-weißen Bildschirm neu gezeichnet, und jedes gibt dem runden Fenster eine Aufgabe. Kol zeigt darin die Herzfrequenz auf einem Ring, Gitter die Sekunden, und bei Flyg wird es zur Höhentrommel des Höhenmessers. Wählen Sie dunkel auf hell oder hell auf schwarz.

## Erst testen

Jedes hat eine kostenlose Testversion im Connect IQ Store: das ganze Zifferblatt zwei Tage lang, auf Ihrer eigenen Uhr, bevor Sie kaufen.

## So laden Sie ein Zifferblatt auf eine Instinct 3

Öffnen Sie auf dem Smartphone die App Connect IQ Store, oben mit Ihrer Instinct ausgewählt, suchen Sie nach Kol, Gitter oder Flyg und wählen Sie Installieren: Jedes hat neben der Kaufversion eine kostenlose Testversion. Halten Sie auf der Uhr die Menütaste gedrückt, wählen Sie Zifferblatt und dann das neue. [[garmin-instinct-watch-faces|Zifferblätter für die Garmin Instinct]] sagt, auf welchen Instincts jedes läuft.
""",

    "halloween": """
## Kürbisse, ein Friedhof und der Mond

[[lykt]] macht das ganze Zifferblatt zu einem geschnitzten Kürbis: Die Uhrzeit ist sein Grinsen, jedes Auge zeigt einen Wert, und die Nase füllt sich mit Ihrer Body Battery. [[pumpa]] ist ein Kürbisfeld in der Dämmerung, auf dem sieben Kürbislaternen eine nach der anderen aufleuchten, während Ihre Schritte zusammenkommen. [[dimma]] ist ein mondbeschienener Friedhof, über dem sich der Nebel hebt, während sich Ihre Body Battery füllt.

## Wählen Sie die Nacht

Lykt gibt es als fünf Kürbisse: klassisch orange, ein weißer Geisterkürbis mit kaltem blauem Schein, glutrot, giftgrün und ein schwarzer Mitternachtskürbis. Das Feld von Pumpa bleibt in der Dämmerung oder wechselt zu Frost, Erntegold, Nacht oder Blutmond, oder der Himmel folgt der Sonne. Die Nacht von Dimma ist klar, ein Blutmond, die Geisterstunde, Nebel oder die blaue Stunde.

## Alle kostenlos

Alle drei sind kostenlos im Connect IQ Store. Der Mond von Pumpa und Dimma zeigt seine echte Phase, deshalb sehen sie auch lange nach Oktober noch stimmig aus.
""",

    "digital": """
## Die Uhrzeit in Ziffern, Ihr Tag drumherum

Die digitalen Zifferblätter schreiben die Uhrzeit in Ziffern und bauen den Rest aus Ihren Daten. Bei manchen geht es um den schnellen Blick, bei anderen darum, alles auf einmal zu sehen.

## Groß und klar

[[rad]] und [[tavla]] stellen die Uhrzeit in einer Zeile mit großen Ziffern dar, darunter Werte in großer Schrift. [[kol]] ist ein taktisches Panel mit einer sehr großen Uhrzeit und läuft auch auf der schwarz-weißen Instinct.

## Viele Werte

[[datum]] zeigt zwölf Werte, [[lage]] vierzehn mit einem Gespür dafür, ob jeder gut ist, [[karta]] acht über einer topografischen Karte und [[knut]] sechs mit Zielanzeigen. [[ruta]] gibt jedem eine kräftige Farbkachel, [[blackline]] fügt ein Kompass-Kursband hinzu, und [[kurva]] zeichnet die letzten Stunden von Herzfrequenz, Body Battery, Stress und Luftdruck als Kurven.

## Der Tag und das Wetter

[[dygn]] zeichnet den Tag als 24-Stunden-Ring, der von Sonnenaufgang bis Sonnenuntergang leuchtet, und [[prognos]] verwandelt die Vorhersage der nächsten zwölf Stunden in eine Landschaft.

## Rennsport

[[varv]] ist ein Zeitnahme-Bildschirm aus dem Rennsport, dessen Sektoren lila werden, wenn Ziele erreicht sind, und [[ratt]] die Mitte eines Rennlenkrads mit fünfzehn Schaltlichtern, die mit Ihren Schritten aufleuchten.
""",

    "fun": """
## Zifferblätter, die etwas tun, wenn Sie sich bewegen

Die lustigen Zifferblätter machen aus Ihrem Tag ein Bild, das sich verändert. Gehen Sie, und es passiert etwas: [[raket]] fliegt eine Rakete von der Erde zum Mond und landet sie bei Ihrem Schrittziel, und auf [[bana]] umrundet ein Auto einmal pro Stunde die Rennstrecke. Bei [[klotter]] wird eine gekritzelte Notizbuchseite ausgemalt, während sich Ihre Ziele füllen.

## Weihnachten

Hier wohnen die meisten Weihnachts-Zifferblätter: der Weihnachtsmann auf [[tomte]], eine Schneemannfamilie auf [[snemand]], eine Schneekugel auf [[glob]], ein leuchtender Baum über einem Marktplatz auf [[julnatt]], ein Baum, dessen Lichter sich mit Ihren Schritten füllen, auf [[gran]] und ein gestrickter Weihnachtspullover auf [[kofta]]. Alle finden Sie auf der [[christmas|Weihnachtsseite]].

## Halloween

[[lykt]] ist ein geschnitzter Kürbis, bei dem jedes Loch eine Aufgabe hat, und [[pumpa]] ein Kürbisfeld, das aufleuchtet, während Sie gehen. Beide sind kostenlos.
""",

    "nature": """
## Eine Landschaft, die Ihrem Tag folgt

Bei den Natur-Zifferblättern ist das Bild Ihre Daten, und Sie lesen es wie die echte Landschaft. Auf [[fjell]] sind die Gipfel beim Frühstück nackter Fels, und die Schneegrenze wandert den Berg hinab, während sich Ihr Schrittziel füllt. Auf [[blom]] schließen sich achtzehn Kirschblüten von den Spitzen her, während der Tag Ihre Body Battery verbraucht, und jede lässt ein Blütenblatt ins Gras fallen. [[eng]] ist ein Lavendelfeld und [[lov]] ein Ahornzweig im Herbst, beide folgen Ihrer Body Battery, und [[krans]] ist ein Kranz aus zwölf Blüten, die sich eine nach der anderen öffnen, während Sie gehen.

## Ein Himmel, der der Sonne folgt

Fjell, Blom, Eng und Löv malen den Himmel in der Farbe der Stunde: Morgenrot nach Sonnenaufgang, Blau über den Tag, Dämmerung vor Sonnenuntergang und danach eine Sternennacht. Oder Sie behalten einen Himmel den ganzen Tag.

## Licht

[[gren]], [[ormbunke]] und [[dyning]] sind Fraktale aus Licht: ein Baum aus Glut, ein grüner Farn und eine türkisfarbene Welle, jeweils neben einer klaren Spalte mit Uhrzeit, Datum und vier Werten Ihrer Wahl. [[norrsken]] setzt große, gut lesbare Ziffern über Polarlichter über verschneiten Bergen, mit dunkler Kontur, damit sie auch auf dem hellsten Lichtvorhang scharf bleiben.
""",

    "analog": """
## Zeiger und was dazwischen liegt

Die analogen Zifferblätter behalten die Zeiger und ergänzen, was eine Smartwatch weiß. [[atelier]] ist eine klassische elegante Uhr mit sonnengeschliffenem Guilloché-Zifferblatt, drei Hilfszifferblättern und einem Tag-Datum-Fenster, und [[matare]] eine Instrumententafel mit drei Anzeigen mit Skalen und Nadeln, vier Eckwerten und konturierten Zeigern, die über allem lesbar bleiben.

## Gut zu lesen

[[visare]] ist zum Lesen ohne Brille gemacht: zwölf große Ziffern im Stil von Verkehrsschildern und zwei Zeiger, die Sie nie verwechseln, der Stundenzeiger kurz, breit und weiß, der Minutenzeiger lang und farbig.

## Jedes mit einer Geschichte

[[parla]] ist Perlmutt und Roségold, mit geschliffenen Steinen an den Stunden und einer Perle, die zu Ihrem Schrittziel wandert. [[natt]] ist gotisch, mit Knochenzeigern, Frakturschrift und dem Mond in seiner echten Phase in einem Fenster bei sechs. [[frost]] hat ein Eiszifferblatt mit Raureif am Rand und eine Schneeflocke, die mit Ihren Schritten wächst. [[dack]] ist als Rennreifen gezeichnet, dessen Reifenband sich mit Ihren Schritten füllt, und [[flyg]] ist ein Flugzeug-Höhenmesser mit Höhe und Luftdruck in seinen Fenstern, der auch auf der schwarz-weißen Instinct läuft.
""",

    "simple": """
## Die Uhrzeit, und wenig mehr

Die schlichten Zifferblätter zeigen die Uhrzeit groß und halten alles andere aus dem Weg. [[klar]] stapelt schwere Stunden über die Minuten, damit die Ziffern doppelt so hoch sein können, wie eine Zeile es erlaubt, mit einem Wert auf jeder Seite und sonst nichts. Auf MIP-Bildschirmen ist es schwarz auf weiß, was bei Tageslicht am besten lesbar ist; eine Einstellung kehrt es um.

[[stor]] macht jede Ziffer fast ein Drittel so hoch wie den Bildschirm, weiß auf schwarz oder dunkel im weißen Paper-Theme, damit Sie sie quer durch den Raum lesen, bevor die Brille auf der Nase sitzt. Ein dünner Balken zwischen den Zeilen füllt sich mit Ihren Schritten, sodass der Fortschritt ohne Lesen erkennbar ist.

## Ruhige Details

[[ringar]] umgibt eine große, ruhige Uhrzeit mit drei Zielringen, jeder in seiner eigenen Farbe beschriftet, damit klar ist, welcher welcher ist. [[gitter]] setzt schwere Stunden über die Minuten in ein Schweizer Raster mit sechs Spalten, drei Werte in seinen Zellen, und läuft auch auf der schwarz-weißen Instinct.
""",

    "geek": """
## Für alle, die Code lesen

[[kod]] zeigt die Uhrzeit als Diff: die gerade vergangene Minute in einer roten Zeile entfernt, die aktuelle in einer grünen hinzugefügt, und Ihre Werte als Aufzählungszeilen, die grün werden, wenn ihr Ziel erreicht ist. [[tanke]] ist ein Terminal, das immer nachdenkt: Neben einem Spinner steht jede Minute ein neues Verb, und darunter hängen Ihre Ziele als To-do-Liste, die sich selbst abhakt.

## Daten wie im Terminal

[[logg]] schreibt unter die Uhrzeit sieben Datenzeilen in einer Monospace-Schrift, jede mit einem Balken aus zehn Zellen bis zum Ziel oder den letzten zwei Stunden als Kurve, über einem Prompt mit ruhigem Cursor. Sein Cursor blinkt nicht, so wenig wie der von Tanke: Ein Blinken würde die Uhr jede Sekunde wecken.

## Das HUD eines Spiels

[[stad]] ist das Head-up-Display eines Open-World-Spiels über der Karte einer erfundenen Stadt: fünf Sterne für Ihren Stress, Ihre Schritte als Geld, Gesundheits- und Rüstungsbalken für Body Battery und Akku und ein Spielerpfeil, der auf die Minute zeigt.
""",

    "stylish": """
## Zifferblätter zum Tragen

Bei den stilvollen Zifferblättern zählt, wie das Zifferblatt aussieht, so sehr wie das, was es zeigt. [[glimt]] begrüßt Sie, je nach Stunde von Guten Morgen bis Gute Nacht, in einem Verlauf von Blau über Violett zu Rosé, Ihre Schritte füllen einen Bogen in denselben Farben am Rand, und vier Werte stehen in abgerundeten Chips.

[[horisont]] lässt einen dunklen Planeten über dem Zifferblatt aufsteigen. Sein Horizont ist eine dünne Lichtlinie, die von links heller wird, während Ihre Schritte zusammenkommen, mit einem Aufleuchten an der Spitze wie ein Sonnenaufgang aus der Umlaufbahn, unter der Uhrzeit in einer breiten, schweren Schrift.

[[stjarna]] zeichnet Ihr Sternbild aus den echten Sternen, jeden an seinem wahren Ort und in seiner wahren Helligkeit. Die Sterne sind Ihre Body Battery und verblassen einer nach dem anderen, während der Tag sie verbraucht, und neben dem Datum zeigt der Mond seine echte Phase.

## Kostenlos

[[vila]] ist der Bildschirm, den ein E-Reader im Ruhezustand zeigt: eine große Uhrzeit in Serifenschrift über einer gravierten Sanduhr, deren Sand rinnt, während Sie gehen. Sie ist kostenlos im Connect IQ Store.
""",

    "fantasy": """
## Geschichten am Handgelenk

Die Fantasy-Zifferblätter erzählen eine kleine Geschichte durch Ihren Tag. Auf [[vik]], einer nordischen Bucht in der Abenddämmerung unter den Ästen des Weltenbaums, legt am Morgen ein Langschiff mit gestreiftem Segel vom Westufer ab und rudert über das Wasser, während Ihre Schritte kommen, bis es bei Ihrem Ziel anlandet.

[[skold]] ist ein runder Wikingerschild aus Eichenbrettern mit eisernem Rand. Die 24 Runen des älteren Futhark sind in seinen Rand graviert und glühen eine nach der anderen wie Glut, während Ihre Schritte das Ziel füllen, bis der ganze Rand leuchtet. Wählen Sie blanke Eiche oder einen Anstrich in Blut, Rabe, Frost oder Moos.

[[dimma]] ist ein Friedhof auf einem Hügel bei Nacht, wo eine Nebelbank jeden Stein verdeckt, wenn Sie erschöpft sind, und sich hebt, während sich Ihre Body Battery erholt. Ihr Mond zeigt seine echte Phase. Dimma ist kostenlos.
""",

    "retro": """
## Alte Technik, neue Uhr

[[artefact]] ist ein Vintage-Instrument in einem gedrehten Gehäuse: vier Nixie-Röhren, hinter jeder Ziffer die unbeleuchteten Kathoden, ein Neon-Doppelpunkt, der jede Sekunde pulsiert, ein VU-Meter, dessen Nadel Ihrem Schrittziel folgt, und Neonlampen für Telefon, Nachrichten, Wecker und Nicht stören. Wählen Sie aus fünf Röhrenfarben und drei Gehäuse-Finishes.

[[kust]] schreibt die Uhrzeit in leuchtenden Neonröhren über eine Küste im Sonnenuntergang, Palmen zu beiden Seiten, und ihre Sonne versinkt im Meer, während Ihre Schritte das Ziel füllen.

[[hoppa]] ist ein Level eines Pixel-Art-Spiels: Eine rot getigerte Katze mit rotem Halstuch läuft zur Fahne, während Sie gehen, und sammelt Münzen, und fünf Herzen über ihr sind Ihre Body Battery. Erreichen Sie Ihr Ziel, geht die Fahne hoch. Die Ziffern werden für jeden Bildschirm Block für Block aufgebaut und bleiben deshalb gestochen scharf.
""",

    "utility": """
## Zifferblätter, die eine Aufgabe gut erledigen

[[siffra]] zeigt die Uhrzeit so groß, wie der runde Bildschirm sie fasst, Stunden über Minuten, mit einer Anzeige an jeder Seite und zwei Werten, und wechselt nach Sonnenuntergang in ein Nachtrot, das im Dunkeln die Augen schont. Es hat eine kostenlose Testversion.

[[dag]] ist eine Tagesuhr. Sie schreibt den Wochentag aus, in großen Buchstaben, darunter, ob Morgen, Nachmittag, Abend oder Nacht ist, dazu die Uhrzeit und das Datum mit Jahr. Sie ist für alle, die den Überblick über die Tage verlieren, und die Tageszeiten schreibt sie in zehn Sprachen.

[[vecka]] zeigt Ihre Woche als sieben Balken, einen pro Tag, ab dem ersten Wochentag, den Ihre Uhr eingestellt hat. Tage, an denen das Ziel erreicht wurde, leuchten, und die noch kommenden Tage zeigen die der Vorwoche als Umriss, damit es immer etwas zu schlagen gibt. Darunter die Wochensumme, der Tagesdurchschnitt und wie viele Tage ihr Ziel erreicht haben.
""",

    "paid": """
## Einmal gekauft

Ein kostenpflichtiges Glean-Zifferblatt ist ein einmaliger Kauf im Connect IQ Store, über Garmin: kein Abo, und jedes spätere Update des Zifferblatts ist inbegriffen. Der Store zeigt den Preis vor dem Kauf, und das Zifferblatt installiert sich wie jedes andere, aus der Connect IQ App auf dem Telefon oder aus dem Store auf der Uhr.

## Was ein kostenpflichtiges Zifferblatt bietet

Bei den meisten kostenpflichtigen Zifferblättern wählen Sie jeden Wert aus bis zu zwanzig Quellen, von Herzfrequenz und Body Battery bis zu Wetter, VO2max und Schlafwert. Sie bieten mehrere Themes, folgen der 12- oder 24-Stunden-Anzeige Ihrer Uhr oder lassen sie einstellen und schreiben das Datum in der Sprache Ihrer Uhr. Auf einer Uhr mit Touchscreen halten Sie einen Wert gedrückt, um ihn ganz zu öffnen.

## Vor dem Kauf testen

Manche kostenpflichtigen Zifferblätter haben auch eine kostenlose Testversion: das ganze Zifferblatt zwei Tage lang, auf Ihrer eigenen Uhr. Sie finden sie auf der [[trial|Seite Gratis testen]].
""",

    "trial": """
## So funktioniert die kostenlose Testversion

Jedes dieser Zifferblätter hat im Connect IQ Store einen zweiten Eintrag, seine kostenlose Testversion. Installieren Sie sie, und das ganze Zifferblatt läuft zwei Tage lang auf Ihrer eigenen Uhr, mit allen Einstellungen, damit Sie sehen, wie es sich auf Ihrem Bildschirm und in Ihrem Licht liest, bevor Sie bezahlen.

## Nach dem Test

Nach den zwei Tagen zeigt das Zifferblatt eine gesperrte Anzeige ohne Uhrzeit, nur mit einem QR-Code zur Freischaltseite und seiner Watch ID. Um es zu behalten, kaufen Sie das Zifferblatt im Connect IQ Store oder einen [[unlock|Freischaltcode]] auf dieser Website und tragen ihn in den Einstellungen der Testversion in der Garmin Connect App ein: Von da an läuft es dauerhaft, ohne Neuinstallation.

## Wenn der Store Ihre Zahlung nicht annimmt

Garmin verkauft kostenpflichtige Apps nicht in jedem Land. Ein Freischaltcode wird stattdessen über diese Website bezahlt, sodass die Testversion überall zum vollen Zifferblatt wird. Ein Code gilt für eine Uhr und wird aus der Watch ID erstellt, die das Zifferblatt zeigt.
""",
}
