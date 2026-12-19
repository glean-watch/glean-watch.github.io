"""The guides in German: guides/en.py's, translated; the syntax is there."""

GUIDES = [
    {
        "slug": "install-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Garmin-Zifferblatt installieren: so geht's · Glean",
        "h1": "So installieren Sie ein Zifferblatt auf einer Garmin-Uhr",
        "description": "Installieren Sie ein Connect IQ Zifferblatt in einer Minute vom Smartphone, wechseln Sie "
                       "Zifferblätter auf der Uhr, ändern Sie ihre Einstellungen und entfernen Sie alte.",
        "text": """
Jede Garmin-Uhr mit Connect IQ kann ein Zifferblatt tragen, das nicht von Garmin stammt: fēnix, epix, Forerunner, Venu, vívoactive, Instinct, Enduro, MARQ und weitere. Sie installieren es vom Smartphone aus, über Garmins App Connect IQ Store, und die Uhr behält es von da an.

## Ein Zifferblatt vom Smartphone installieren

1. Installieren Sie die App Connect IQ Store aus dem App Store oder von Google Play und melden Sie sich mit Ihrem Garmin-Konto an: demselben, das Garmin Connect nutzt.
2. Prüfen Sie, dass oben in der App Ihre Uhr ausgewählt ist. Haben Sie mehrere Garmin-Geräte, zeigt der Store nur die Zifferblätter, die auf dem ausgewählten laufen.
3. Suchen Sie das Zifferblatt über die Suche im Store oder öffnen Sie es von seiner Seite hier: Jede Zifferblattseite hat eine Schaltfläche, die es im Store öffnet.
4. Wählen Sie Installieren. Ein kostenpflichtiges Zifferblatt bittet zuerst um die Zahlung, einmalig, über Garmin.
5. Halten Sie die Uhr während der Synchronisierung in der Nähe des Smartphones. Das Zifferblatt erscheint auf der Uhr, sobald der Download fertig ist.

## Zifferblätter auf der Uhr wechseln

Halten Sie auf dem Zifferblatt die Menütaste gedrückt und wählen Sie das Zifferblatt-Menü; auf einer Venu oder vívoactive mit Touchscreen können Sie auch das Zifferblatt selbst gedrückt halten. Blättern Sie durch die installierten Zifferblätter und wählen Sie eines aus. Garmins eigene Zifferblätter bleiben in der Liste, Sie können also jederzeit zurück.

## Ändern, was ein Zifferblatt zeigt

Die Einstellungen eines Zifferblatts werden auf dem Smartphone geändert, nicht auf der Uhr. Öffnen Sie in der App Connect IQ Store die installierten Zifferblätter Ihrer Uhr, wählen Sie das Zifferblatt und dann Einstellungen. Speichern Sie, und die Uhr übernimmt die Änderung bei der nächsten Synchronisierung. [[customize-garmin-watch-face|Ändern, was Ihr Zifferblatt zeigt]] erklärt, was Sie wählen können.

## Ein Zifferblatt entfernen

Wählen Sie in derselben Liste der installierten Zifferblätter in der App das Zifferblatt und löschen Sie es. Eine Uhr hat nur für eine begrenzte Zahl von Zifferblättern und Apps Platz, darum lohnt es sich, nicht mehr getragene zu entfernen. Ein gekauftes Zifferblatt können Sie jederzeit wieder installieren, ohne zweimal zu bezahlen.

## Erst testen, dann zahlen

[[siffra]], [[kol]], [[gitter]], [[flyg]] und [[glob]] haben im Store je eine kostenlose Testversion: Installieren Sie sie wie jedes andere Zifferblatt, und das ganze Zifferblatt läuft zwei Tage, bevor Sie sich entscheiden. Um es zu behalten, kaufen Sie das Zifferblatt im Store oder hier einen [[unlock|Freischaltcode]].

[[cards:siffra,kol,glob]]

## Wenn etwas -- zeigt

Ein Zifferblatt zeigt --, wo es noch nichts Wahres zu zeigen hat: das Wetter, bis die Uhr über Garmin Connect auf dem Smartphone eine Vorhersage erhalten hat, Sonnenauf- und -untergang, bis die Uhr weiß, wo Sie sind. Die [[help|Hilfeseite]] (auf Englisch) erklärt jeden Fall.

## Wenn sich ein Zifferblatt nicht installieren lässt

Ein Zifferblatt, das in der Warteschlange hängen bleibt oder nie in der Liste auf der Uhr erscheint, hat die Uhr noch nicht erreicht: [[garmin-watch-face-not-showing|Wenn ein Zifferblatt sich nicht installiert oder nicht erscheint]] geht die Lösungen durch.
""",
    },
    {
        "slug": "customize-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Ändern, was Ihr Garmin-Zifferblatt zeigt · Glean",
        "h1": "So ändern Sie, was Ihr Garmin-Zifferblatt zeigt",
        "description": "Wählen Sie Werte, Farben und Uhrzeitformat eines Connect IQ Zifferblatts: Herzfrequenz, Body "
                       "Battery, Wetter, Sonnenaufgang, 12 oder 24 Stunden und die Einstellungen, die man kennen sollte.",
        "text": """
Die meisten Connect IQ Zifferblätter überlassen Ihnen die Wahl: welche Werte wo stehen, welche Farben, ob die Sekunden zu sehen sind. Garmin bewahrt diese Einstellungen auf dem Smartphone auf, damit das Zifferblatt selbst einfach bleibt.

## Wo die Einstellungen sind

1. Öffnen Sie auf dem Smartphone die App Connect IQ Store, oben mit Ihrer Uhr ausgewählt.
2. Öffnen Sie die installierten Zifferblätter Ihrer Uhr und wählen Sie das Zifferblatt.
3. Wählen Sie Einstellungen, ändern Sie, was Sie möchten, und speichern Sie.
4. Halten Sie die Uhr in der Nähe des Smartphones: Sie übernimmt die Änderung bei der nächsten Synchronisierung.

## Was Sie wählen können

Auf einem Glean-Zifferblatt kann jeder Platz für einen Wert eine von bis zu zwanzig Quellen zeigen oder leer bleiben:

- Herzfrequenz, Schritte, Kalorien, Distanz, Etagen und Intensitätsminuten
- Body Battery, Stress, Atmung und Pulse Ox
- Das Wetter mit Höchst- und Tiefstwert des Tages, Sonnenauf- und -untergang
- Luftdruck und Höhe
- Erholungszeit und auf neueren Uhren VO2max und Schlafwert
- Benachrichtigungen und der Akku der Uhr

Anzeigen, Ringe und Bögen nehmen eine Quelle mit Ziel oder voller Skala: Schritte, Body Battery, Stress, Etagen, Intensitätsminuten oder Akku.

## Farben, Uhrzeit und Sekunden

Die meisten Zifferblätter haben Themen oder Farbvarianten zur Auswahl. Die kostenpflichtigen Zifferblätter, die die Zeit in Ziffern schreiben, folgen der 12- oder 24-Stunden-Einstellung der Uhr oder der, die Sie wählen; die kostenpflichtigen Zifferblätter zeigen Temperaturen in °C oder °F, wie die Uhr eingestellt ist oder wie Sie wählen; und jedes kostenpflichtige Zifferblatt hat eine Einstellung Sekunden, standardmäßig an.

## Einen Wert gedrückt halten, um ihn zu öffnen

Halten Sie auf einer Uhr mit Touchscreen und aktueller Firmware einen Wert auf einem kostenpflichtigen Glean-Zifferblatt gedrückt: Die Uhr öffnet ihren eigenen Glance für diesen Wert, den Sie sonst durch Blättern erreichen, mit allen Details. Halten Sie das Datum gedrückt, um den Kalender zu öffnen.

## Zifferblätter mit der größten Auswahl

[[datum]] hat sechs Werte und zwei Lünettenanzeigen; [[lage]] sechs, von denen jeder sagt, ob Sie im Plan sind, über einem Diagramm der letzten Stunden; [[knut]] sechs mit zwei Zielanzeigen; und [[ruta]] fünf, auf kräftigen Farbkacheln. Alle [[data|unsere Daten-Zifferblätter]] funktionieren genauso.

[[cards:datum,lage,ruta]]
""",
    },
    {
        "slug": "garmin-instinct-watch-faces",
        "date": "2026-12-07",
        "title": "Zifferblätter für Garmin Instinct 3, Instinct E und Instinct 2 · Glean",
        "h1": "Zifferblätter für die Garmin Instinct",
        "description": "Connect IQ Zifferblätter für den Schwarz-Weiß-Bildschirm der Instinct und sein rundes "
                       "Fenster: welche auf Instinct 3 Solar, Instinct E und Instinct 2 laufen und wie Sie sie gratis testen.",
        "text": """
Der Bildschirm der Instinct gleicht keinem anderen von Garmin: schwarz-weiß, als Halbachteck geschnitten, mit einem kleinen runden Fenster oben rechts. Ein Zifferblatt für runde Farbbildschirme passt nicht hinein, deshalb laufen so wenige Connect IQ Zifferblätter überhaupt auf einer Instinct. [[kol]], [[gitter]] und [[flyg]] wurden für sie gezeichnet: Jedes legt sein Zifferblatt um das Fenster herum an und nutzt es, und jedes gibt es hell auf Schwarz und dunkel auf Hell.

[[cards:kol,gitter,flyg]]

## Kol: große Uhrzeit und Ihre Daten

[[kol]] ist ein taktisches Zifferblatt: ein Band aus Carbon-Köper, die Uhrzeit so groß, wie das Feld es zulässt, mit Sekunden, ein Schrittbalken und drei Werte mit Beschriftung. Das runde Fenster zeigt die Herzfrequenz auf einem Ring, daneben das Datum und einen Body-Battery-Balken.

## Gitter: ein Schweizer Raster

[[gitter]] setzt die Stunden über die Minuten in einer sehr fetten Grotesk, die Minuten aus einem schwarzen Block ausgespart, die Sekunden aus dem runden Fenster, dazu drei Werte in den Zellen des Rasters.

## Flyg: der Höhenmesser eines Piloten

[[flyg]] stellt einen Flugzeug-Höhenmesser neben das Fenster, mit breiten Zeigern für Stunden und Minuten, und macht das Fenster zu seiner Höhentrommel: Ihre Höhe, abgelesen wie im Cockpit.

## Welche Instinct-Modelle

- Instinct 3 Solar 45 mm und 50 mm, Instinct E 40 mm und 45 mm: Garmins Store verkauft alle drei Zifferblätter und ihre kostenlosen Testversionen.
- Instinct 2, Instinct 2S, Instinct 2X Solar und Descent G1: Garmin verkauft für diese keine kostenpflichtigen Zifferblätter, also führt der Weg über die kostenlose Testversion. Installieren Sie sie aus dem Store, und wenn ihre zwei Tage um sind, behält ein [[unlock|Freischaltcode]] von dieser Website sie für immer auf Ihrer Uhr.

Die Instinct Crossover, über deren Bildschirm echte Zeiger laufen, und die farbige Instinct 3 AMOLED stehen noch nicht auf der Liste.

## Auch auf runden Uhren

Alle drei Zifferblätter laufen auch auf runden Garmin-Uhren in Farbe, von fēnix und Forerunner bis Venu, das Zifferblatt kann Ihnen also zur nächsten Uhr folgen. Die [[instinct|Instinct-Seite]] zeigt sie zusammen, und [[install-garmin-watch-face|ein Zifferblatt installieren]] führt Schritt für Schritt durch.
""",
    },
    {
        "slug": "garmin-fenix-8-watch-faces",
        "date": "2026-12-07",
        "title": "Zifferblätter für die Garmin fēnix 8: AMOLED, Solar und Pro · Glean",
        "h1": "Zifferblätter für die Garmin fēnix 8",
        "description": "Connect IQ Zifferblätter für jede fēnix 8: was zum AMOLED, zum Memory-in-Pixel-Display der "
                       "Solar und zur Pro passt, und was ein Zifferblatt darauf kann, das ältere Uhren nicht können.",
        "text": """
Jedes Glean-Zifferblatt läuft auf jeder fēnix 8: der AMOLED in 43, 47 und 51 mm, der Solar in 47 und 51 mm und der fēnix 8 Pro, MicroLED eingeschlossen, dazu tactix 8 und quatix 8 mit denselben Bildschirmen. Welches Zifferblatt zu Ihrer passt, hängt zuerst vom Bildschirm ab.

## Auf dem AMOLED

Das AMOLED zeigt tiefes Schwarz und die ganze Farbpalette, darum sehen Zifferblätter mit einem Bild darauf am besten aus: das Polarlicht von [[norrsken]], der glühende Fraktalbaum von [[gren]], der Weihnachtsbaum von [[julnatt]] auf einem verschneiten Platz. Ruht die Uhr, lässt der Always-on-Modus das Bild weg und behält eine sparsame, gedimmte Fassung des Zifferblatts, damit der Bildschirm wenig verbraucht.

[[cards:norrsken,gren,julnatt]]

## Auf der Solar

Das Memory-in-Pixel-Display der Solar ist immer an, liest sich bei hellem Sonnenlicht am besten und hat 64 Farben. Dazu passen Zifferblätter mit großen Ziffern und klarem Kontrast: [[klar]] zeichnet dort eine dunkle Uhrzeit auf hellem Grund, [[stor]] hat ein Paper-Thema, und [[siffra]] stapelt die Stunden über den Minuten so groß, wie der Bildschirm es zulässt. Auf diesem Bildschirm ticken die Sekunden weiter, während die Uhr ruht.

[[cards:klar,stor,siffra]]

## Was die fēnix 8 dazugibt

- Touch: Halten Sie einen Wert auf einem kostenpflichtigen Glean-Zifferblatt gedrückt, und die Uhr öffnet ihren eigenen Glance dafür; halten Sie das Datum für den Kalender.
- VO2max und Schlafwert, Werte, die ältere Uhren einem Zifferblatt nicht geben können.
- Den Speicher für ein generiertes Bild hinter dem Zifferblatt, weshalb unsere Bild-Zifferblätter nur auf neueren Uhren laufen.

## Daten für den Trail

Eine fēnix ist eine Uhr für lange Tage draußen, und ein Daten-Zifferblatt stellt alles, was Sie prüfen, auf einen Bildschirm: [[karta]] legt sieben Werte über eine dunkle topografische Karte, [[knut]] sechs mit zwei Zielanzeigen, und [[lage]] sechs, von denen jeder sagt, ob Sie vor oder hinter dem Plan liegen, mit einem Diagramm der letzten Stunden. [[flyg]] liest Ihre Höhe wie der Höhenmesser eines Piloten.

[[cards:karta,knut,lage]]

Die Seite jedes Zifferblatts nennt die Uhren, auf denen es läuft, und [[install-garmin-watch-face|ein Zifferblatt installieren]] führt Schritt für Schritt durch.
""",
    },
    {
        "slug": "body-battery-watch-face",
        "date": "2026-12-07",
        "title": "Garmin-Zifferblätter, die Body Battery zeigen · Glean",
        "h1": "Garmin-Zifferblätter, die Body Battery zeigen",
        "description": "Zifferblätter, die Ihre Body Battery zeigen: als Zahl, Anzeige, Diagramm der letzten Stunden "
                       "oder als Bild, das sich mit ihr ändert, von fallenden Blättern bis zur Ebbe.",
        "text": """
Body Battery ist Garmins Schätzung Ihrer Energiereserve, von 0 bis 100: Sie lädt sich auf, während Sie schlafen und ruhen, und leert sich durch Aktivität und Stress. Garmins eigene Zifferblätter verstecken sie in einem kleinen Feld, wenn überhaupt. Diese Zifferblätter stellen sie dorthin, wo Sie sie auf einen Blick sehen.

## Ein Bild, das Ihre Body Battery ist

Auf diesen Zifferblättern zeigt das Bild selbst, wie viel Ihnen bleibt:

- [[lov]]: ausgeruht hängen alle achtzehn Blätter am Zweig, in Rot, Orange und Gold; verbraucht der Tag Ihre Energie, fallen sie und treiben auf den Hügel darunter.
- [[blom]]: nach einer guten Nacht ist jede Kirschblüte offen, und sie schließen sich eine nach der anderen.
- [[eng]]: ein Lavendelfeld in Blüte bis zum Horizont, das wieder zu Knospen wird.
- [[hav]]: morgens steht die Flut am Fuß der Düne und zieht sich über den Tag zurück.
- [[fjaril]]: ein Schmetterling aus Buntglas, dessen Scheiben von den Flügelspitzen her dunkel werden. Er ist kostenlos.

[[cards:lov,hav,fjaril]]

## Ein Diagramm der letzten Stunden

[[kurva]] zeichnet Body Battery neben Herzfrequenz, Stress, Luftdruck oder Höhe, bis zu zwölf Stunden zurück, mit Höchst- und Tiefstwert des Zeitraums. [[lage]] zeichnet unter der Uhrzeit ein Diagramm der letzten 4, 12 oder 24 Stunden, und [[logg]] gibt ihr eine eigene Zeile mit einem Balken aus zehn Zellen.

## Eine Anzeige oder ein Ring

[[kol]] beginnt mit Body Battery auf einem seiner zwei Bögen am Rand, [[datum]] kann sie auf eine Lünettenanzeige legen und [[ringar]] auf einen seiner drei Zielringe.

[[cards:kurva,kol,ringar]]

## Jeder Platz, auf jedem Zifferblatt

Auf jedem Glean-Zifferblatt mit Werten kann jeder Platz Body Battery zeigen: Wählen Sie sie in den Einstellungen des Zifferblatts in der App Connect IQ Store. [[customize-garmin-watch-face|Ändern, was Ihr Zifferblatt zeigt]] erklärt, wie. Ein Zifferblatt zeigt sie auf jeder Uhr, die Body Battery misst.
""",
    },
    {
        "slug": "garmin-forerunner-watch-faces",
        "date": "2026-12-07",
        "title": "Zifferblätter für Garmin Forerunner 255, 265, 955 und alle Modelle · Glean",
        "updated": "2026-12-11",
        "h1": "Zifferblätter für die Garmin Forerunner",
        "description": "Connect IQ-Zifferblätter für jede Forerunner: was zum AMOLED der 165, 265, 570, 965 und 970 "
                       "passt, was zur 255 und 955 in praller Sonne und welche auf der älteren 245 und 945 laufen.",
        "text": """
Eine Forerunner ist eine Uhr fürs Training, und ihr Zifferblatt ist das, worauf Sie zwischen den Läufen schauen: die Uhrzeit, Ihre Erholung, wie viel Energie der Tag noch übrig hat. Jedes Glean-Zifferblatt läuft auf der Forerunner 70, 165, 170, 255, 265, 570, 955, 965 und 970, in jeder Größe und Music-Ausgabe. Welches zu Ihrer passt, hängt vor allem vom Display ab.

## Auf den Forerunner mit AMOLED

Die Forerunner 70, 165, 170, 265, 570, 965 und 970 haben AMOLED-Displays: tiefes Schwarz und die volle Farbpalette, daher sehen Zifferblätter mit einem Bild auf ihnen am besten aus. [[norrsken]] stellt die Uhrzeit über das Polarlicht, [[gren]] neben einen fraktalen Baum aus Glutlicht, [[dyning]] neben eine brechende Welle. Wenn die Uhr ruht, lässt Always-on das Bild weg und behält eine sparsame, gedimmte Fassung des Zifferblatts.

[[cards:norrsken,gren,dyning]]

## Auf der 255 und 955

Die Forerunner 255 und 955 haben ein Memory-in-Pixel-Display: immer an, am besten lesbar in praller Sonne, mit 64 Farben. Dazu passen Zifferblätter mit großen Ziffern und klarem Kontrast: [[klar]] zeichnet dort eine dunkle Uhrzeit auf hellem Grund, [[stor]] hat ein Papier-Thema, und [[tavla]] setzt vier Werte in großer Schrift unter die Uhrzeit. Auf diesem Display ticken die Sekunden weiter, während die Uhr ruht.

[[cards:klar,stor,tavla]]

## Daten für Trainingstage

Ein Datenzifferblatt bringt auf einen Bildschirm, was ein Läufer prüft. [[lage]] zeigt vierzehn Werte um eine große Uhrzeit, und jeder sagt Ihnen, ob Sie vor oder hinter Ihrem Tempo liegen. [[kurva]] zeichnet die letzten Stunden Ihrer Herzfrequenz, Body Battery und Ihres Stresses als Kurven. [[ruta]] setzt jeden Wert auf eine kräftige Farbkachel, lesbar auf Armlänge. Auf jedem davon kann ein Platz Ihre Erholungszeit zeigen, und auf neueren Forerunner auch VO2max und Schlafqualität.

[[cards:lage,kurva,ruta]]

## Was die neueren Forerunner mitbringen

- Touch: Halten Sie auf einer Forerunner mit Touchscreen einen Wert auf einem kostenpflichtigen Glean-Zifferblatt gedrückt, und die Uhr öffnet ihren eigenen Glance dafür; halten Sie das Datum für Ihren Kalender.
- VO2max und Schlafqualität, Werte, die ältere Uhren einem Zifferblatt nicht geben.
- Den Speicher für ein generiertes Bild hinter dem Zifferblatt, weshalb unsere Bild-Zifferblätter eine neuere Uhr brauchen.

## Die Forerunner 245, 645, 745 und 945

Garmin verkauft für diese Uhren keine kostenpflichtigen Zifferblätter, daher stehen unsere kostenpflichtigen dort nicht im Store. Die kostenlosen schon: [[vila]], [[fjaril]] und [[lykt]]. Ebenso die kostenlosen Testversionen von [[siffra]], [[kol]], [[gitter]] und [[flyg]]: Installieren Sie eine aus dem Store, und wenn ihre zwei Tage vorbei sind, hält ein [[unlock|Freischaltcode]] von dieser Website sie für immer auf Ihrer Uhr.

[[cards:siffra,kol,vila]]

Die Seite jedes Zifferblatts nennt die Uhren, auf denen es läuft, und [[install-garmin-watch-face|ein Zifferblatt installieren]] führt durch die Schritte.
""",
    },
    {
        "slug": "garmin-weather-watch-face",
        "date": "2026-12-07",
        "title": "Garmin-Zifferblätter mit Wetter und Vorhersage · Glean",
        "h1": "Garmin-Zifferblätter mit dem Wetter",
        "description": "Zifferblätter, die das Wetter zeigen: die Temperatur, das Tageshoch und -tief, eine Vorhersage "
                       "als Landschaft, Sonnenauf- und -untergang, und warum ein Zifferblatt manchmal -- zeigt.",
        "text": """
Eine Garmin-Uhr bekommt ihr Wetter vom Telefon: Garmin Connect holt die Vorhersage für Ihren Ort und gibt sie beim Synchronisieren an die Uhr weiter. Ein Zifferblatt kann alles davon zeigen, von der Temperatur jetzt bis zu den nächsten zwölf Stunden.

## Die Vorhersage als Bild

In [[prognos]] ist die Landschaft die Vorhersage: ein Hügel, dessen Kamm die Temperatur der nächsten zwölf Stunden ist, die wärmste Stunde am höchsten, mit Regenstrichen über den Stunden, in denen es wohl regnet, und darunter der Temperatur in drei, sechs und neun Stunden. [[dygn]] zeichnet Ihren Tag als 24-Stunden-Ring, erleuchtet von Sonnenaufgang bis Sonnenuntergang, unter einem Himmel in der Farbe der Stunde, mit dem Wetter und dem Tageshoch und -tief. [[karta]] zeigt acht Werte über einer dunklen topografischen Karte, das Wetter darunter.

[[cards:prognos,dygn,karta]]

## Das Wetter an seinem eigenen Platz

Manche Zifferblätter haben einen festen Platz für das Wetter neben der Uhrzeit. [[klar]] zeigt es am Fuß seiner riesigen gestapelten Uhrzeit, neben dem Datum; [[tavla]] beginnt damit auf einer seiner vier großen Kacheln; [[dag]] zeigt es unter dem Wochentag.

[[cards:klar,tavla,dag]]

## In jedem Platz

Auf jedem Glean-Zifferblatt mit Werten kann ein Platz zeigen:

- Das Wetter: die Temperatur jetzt, mit einem Symbol für den Himmel
- Das vorhergesagte Tageshoch und -tief, als 19°/9°
- Den nächsten Sonnenauf- oder -untergang

Wählen Sie sie in den Einstellungen des Zifferblatts; [[customize-garmin-watch-face|Ändern, was Ihr Zifferblatt zeigt]] erklärt, wie. Temperaturen folgen der Einheit Ihrer Uhr, und die kostenpflichtigen Zifferblätter lassen Sie °C oder °F nur für das Zifferblatt wählen.

## Ein Himmel, der der Sonne folgt

Auf [[fjell]], [[hav]], [[eng]], [[blom]] und [[lov]] sagt schon der Himmel die Tageszeit: Er geht von der Dämmerung über den Tag und den Abend zur Nacht, je nachdem, wo die Sonne wirklich steht, berechnet aus Ihrem Standort.

[[cards:fjell,hav,eng]]

## Wenn das Wetter -- zeigt

Ein Zifferblatt zeigt --, wo es nichts Wahres zu zeigen hat, nie eine Schätzung. Das Wetter erscheint, sobald die Uhr eine Vorhersage erhalten hat: Halten Sie das Telefon verbunden und Garmin Connect in Betrieb, und prüfen Sie, ob der eigene Wetter-Glance der Uhr es zeigt. Sonnenauf- und -untergang brauchen Ihren Standort, aus dem Ort des Wetters oder Ihrer letzten Aktivität mit GPS. Die [[help|Hilfeseite]] erklärt jeden Fall.
""",
    },
    {
        "slug": "garmin-moon-phase-watch-face",
        "date": "2026-12-07",
        "title": "Garmin-Zifferblätter mit Mondphase · Glean",
        "h1": "Garmin-Zifferblätter mit der Mondphase",
        "description": "Zifferblätter, die den Mond in seiner echten Phase von heute Nacht zeigen, auf der Uhr berechnet: "
                       "in einem Fenster bei sechs, neben dem Datum, über einem Friedhof, einem Kürbisfeld oder dem Meer.",
        "text": """
Wenige Zifferblätter zeigen den Mond so, wie er heute Nacht wirklich steht. Diese schon: Jedes berechnet die Phase auf der Uhr, allein aus dem Datum, und zeichnet den Mond von der schmalen Sichel über den Vollmond und zurück. Es braucht kein Telefon und keine Verbindung, also stimmt es auch auf dem Trail und auf See.

## In einem Fenster

[[natt]] ist ein gotisches Analogzifferblatt: knochenweiße Zeiger über einer dunklen Platte, und bei sechs ein halbrundes Fenster in den Nachthimmel, mit dem Mond in seiner echten Phase. [[stjarna]] lässt Ihr Sternbild in echten Sternen mit Ihrer Body Battery leuchten und setzt den Mond neben das Datum; Always-on behält seinen erleuchteten Rand.

[[cards:natt,stjarna,raket]]

[[raket]] lässt eine Rakete beim Gehen um das Zifferblatt von der Erde zum Mond fliegen und landet sie neben dem Mond, in der Phase von heute Nacht, wenn Ihr Schrittziel erreicht ist.

## In einer Landschaft

- [[hav]]: Nach Einbruch der Dunkelheit wird der Himmel zu Måne, dem Mond über dem Wasser in seiner echten Phase, mit seiner Lichtbahn auf dem Meer.
- [[dimma]]: ein Friedhof auf einem Hügel unter dem Mond, dessen Nebel sich hebt, wenn sich Ihre Body Battery füllt. Es ist kostenlos.
- [[pumpa]]: ein Kürbisfeld unter einem Erntemond, dessen Laternen beim Gehen aufleuchten. Auch es ist kostenlos.

[[cards:hav,dimma,pumpa]]

## Warum der Mond

Ein Vollmond erhellt einen Nachtlauf oder einen späten Heimweg; ein Neumond gibt den dunkelsten Himmel für die Sterne. Angler, Fotografen und Gärtner planen danach, und manche möchten es einfach wissen. Die Seite jedes Zifferblatts nennt die Uhren, auf denen es läuft, und [[install-garmin-watch-face|ein Zifferblatt installieren]] führt durch die Schritte.
""",
    },
    {
        "slug": "easy-to-read-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Gut lesbare Garmin-Zifferblätter: große Ziffern, ohne Brille · Glean",
        "h1": "Gut lesbare Garmin-Zifferblätter",
        "description": "Zifferblätter, die Sie ohne Brille lesen, in praller Sonne oder im Halbschlaf: große Ziffern, "
                       "hoher Kontrast, helle Themen und eine Tagesuhr, die sagt, welcher Tag ist.",
        "text": """
Ein Uhrendisplay ist klein, und viele Zifferblätter füllen es mit kleiner Schrift. Diese sind gemacht, um auf Armlänge gelesen zu werden, auf einen Blick, ohne Brille: große Ziffern, klare Formen und starker Kontrast, und nichts auf dem Zifferblatt, das Sie nicht brauchen.

## Die größten Ziffern

[[stor]] setzt die Stunden über die Minuten, jede Zeile fast ein Drittel der Displayhöhe: Sie lesen es quer durch den Raum. [[klar]] stapelt sie ebenfalls, doppelt so hoch, wie eine Zeile erlaubt, mit einem Wert auf jeder Seite. [[siffra]] macht die Ziffern so groß, wie das runde Display sie fasst, mit einer Anzeige an jeder Seite, und hat eine kostenlose Testversion.

[[cards:stor,klar,siffra]]

## Große Ziffern und Ihre Daten

[[tavla]] setzt die Uhrzeit in eine Zeile in Ziffern wie auf Verkehrsschildern und darunter vier Werte in großer Schrift auf Kacheln, mit Ihrem Tagesziel am Rand. [[rad]] hat dieselben Ziffern mit zwei Werten in abgerundeten Feldern. [[ruta]] gibt jedem Wert eine kräftige Farbkachel, jede Zahl so groß, wie ihre Kachel es erlaubt.

[[cards:tavla,rad,ruta]]

## Analog, ohne Brille

[[visare]] hat zwölf große Ziffern rund um das Zifferblatt und zwei Zeiger, die Sie nicht verwechseln: einen kurzen, breiten weißen Stundenzeiger und einen langen Minutenzeiger in Farbe. Wo ein Zeiger einen Wert kreuzt, öffnet er sich zur Kontur, damit nichts verdeckt wird.

## Eine Tagesuhr

[[dag]] sagt Ihnen, welcher Tag ist: MITTWOCH ausgeschrieben quer über das Display, darunter MORGEN, NACHMITTAG, ABEND oder NACHT, mit Uhrzeit und Datum. Sie ist für alle gemacht, die den Tag auf einen Blick wissen möchten, und für alle, die eine Uhr für die Eltern oder Großeltern einrichten.

[[cards:visare,dag]]

## Hell oder dunkel

Tavla, Rad, Stor, Visare und Dag haben jeweils ein Papier-Thema: dunkle Ziffern auf hellem Grund, für alle, die so besser lesen. Auf einem Memory-in-Pixel-Display, etwa einer fēnix Solar, einer Forerunner 255 oder einer Instinct, liest sich ein heller Grund in praller Sonne am besten. Auf einem AMOLED-Display lesen sich helle Ziffern auf Schwarz nachts am besten.

## Jedes Zifferblatt einfacher machen

Weniger liest sich schneller. Schalten Sie in den Einstellungen jedes Zifferblatts die Werte ab, die Sie nicht brauchen, blenden Sie die Sekunden aus und wählen Sie 12 oder 24 Stunden; [[customize-garmin-watch-face|Ändern, was Ihr Zifferblatt zeigt]] erklärt, wie. Die [[big-numbers|Seite mit großen Ziffern]] zeigt jedes Zifferblatt mit großen Ziffern.
""",
    },
    {
        "slug": "garmin-watch-face-battery-life",
        "date": "2026-12-07",
        "title": "Leeren Zifferblätter den Akku einer Garmin? Always-on und Akkulaufzeit · Glean",
        "h1": "Zifferblätter und der Akku Ihrer Garmin",
        "description": "Was ein Connect IQ-Zifferblatt an Akku kostet, was das Always-on-Display auf einer Garmin mit "
                       "AMOLED kostet, und die Einstellungen, mit denen Ihre Uhr länger durchhält.",
        "text": """
Ein Zifferblatt aus dem Connect IQ Store läuft auf Ihrer Uhr wie die von Garmin: Es wird einmal pro Minute gezeichnet und schläft dazwischen. Über den Akku entscheiden vor allem das Display und die Sensoren, nicht das Zifferblatt. Aber auf einer Uhr mit AMOLED zählt eine Einstellung mehr als alle anderen, und ein Zifferblatt kann sie günstiger machen.

## Auf einer Uhr mit AMOLED zählt vor allem Always-on

Eine Venu, eine vívoactive 5 oder 6, eine Forerunner 165, 265, 570, 965 oder 970, eine fēnix 8 AMOLED oder eine epix lässt jedes Pixel ihres Displays selbst leuchten. Mit dem Always-on-Display leuchtet ein Teil davon den ganzen Tag und die ganze Nacht, und Garmins eigene Akkuangaben für diese Uhren sinken damit deutlich. Sie schalten es in den Displayeinstellungen der Uhr. Ist es aus, wacht das Display auf, wenn Sie das Handgelenk heben, und wird wieder dunkel, wenn Sie es senken.

## Was ein Zifferblatt zeichnet, während die Uhr ruht

Wenn Sie Always-on behalten, entscheidet das Zifferblatt, wie viel vom Display leuchtet. Jedes Glean-Zifferblatt zeichnet dafür ein eigenes Always-on-Zifferblatt, gestaltet statt gedimmt: das Bild weggelassen, die Uhrzeit in einem leichten Schnitt, ein paar Marken. Jedes lässt weniger als ein Zehntel der Pixel leuchten, viele weit weniger: [[atelier]] behält Zeiger und vier Indizes als Kontur bei 1 %, [[artefact]] seine Ziffern als dünnen Draht bei 1 %, [[fjell]] seine Bergkette und die Uhrzeit bei 3 %, [[klar]] seine gestapelte Uhrzeit bei 4 %.

[[cards:atelier,artefact,klar]]

## Dunkle Zifferblätter auf AMOLED

Auf einem AMOLED-Display ist ein schwarzes Pixel ausgeschaltet, daher verbraucht ein dunkles Zifferblatt weniger als ein helles, auch bei wachem Display. Heben Sie helle Themen wie unsere Papier-Themen für Memory-in-Pixel-Displays und pralle Sonne auf, und wählen Sie auf einer Uhr mit AMOLED ein dunkles Thema.

## Auf einer Uhr mit Memory-in-Pixel

Eine fēnix Solar, eine Forerunner 255 oder 955, eine Instinct oder eine Enduro hat ein Display, das immer an ist und fast nichts kostet, daher stellt sich die Always-on-Frage dort nicht. Ein Zifferblatt mit Sekunden wacht jede Sekunde auf, um ein kleines Feld neu zu zeichnen: Garmin gibt ihm dafür ein strenges Energiebudget und stoppt die Sekunden, wenn ein Zifferblatt es überschreitet. Schalten Sie die Sekunden in den Einstellungen des Zifferblatts ab, um auch das zu sparen.

## Was ein Zifferblatt sonst liest

Glean-Zifferblätter lesen, was die Uhr schon hat: das Wetter höchstens einmal pro Minute, Kurven aus dem eigenen Verlauf der Uhr Stück für Stück. Keines fragt nach Ihrem Standort, daher schaltet keines GPS ein.

## Die Einstellungen, die am meisten sparen

- Auf AMOLED: Always-on aus, oder an mit einem Zifferblatt, dessen Always-on-Zifferblatt sparsam ist.
- Auf AMOLED: ein dunkles Thema.
- Sekunden aus, auf jedem Display.
- Eine geringere Displayhelligkeit, in den Einstellungen der Uhr.
- Pulse Ox den ganzen Tag, in den Gesundheitseinstellungen der Uhr, kostet mehr als jedes Zifferblatt: Stellen Sie es auf „Im Schlaf“ oder schalten Sie es ab.

[[customize-garmin-watch-face|Ändern, was Ihr Zifferblatt zeigt]] erklärt die Einstellungen eines Zifferblatts.
""",
    },
    {
        "slug": "garmin-watch-face-icons-explained",
        "date": "2026-12-11",
        "title": "Symbole auf dem Garmin-Zifferblatt und ihre Bedeutung · Glean",
        "h1": "Symbole und Icons auf dem Garmin-Zifferblatt erklärt",
        "description": "Was die kleinen Bilder auf einem Garmin-Zifferblatt bedeuten: Herz, Fußabdrücke, Flamme, Blitz, "
                       "Treppe, Telefon, Glocke und Mond, und warum ein Wert -- zeigt.",
        "text": """
Ein Zifferblatt hat Platz für eine Zahl, nicht für das Wort, das sagt, was sie ist. Darum kennzeichnen Zifferblätter jeden Wert mit einem kleinen Bild: ein Herz für die Herzfrequenz, Fußabdrücke für die Schritte. Die meisten Zifferblätter, Garmins eigene eingeschlossen, nutzen für dieselben Dinge Bilder derselben Art, auch wenn jedes sie auf seine Weise zeichnet. Hier steht, was sie bedeuten, so wie unsere Zifferblätter sie zeichnen.

## Die Werte

- Ein Herz: Ihre aktuelle Herzfrequenz, in Schlägen pro Minute.
- Fußabdrücke: die Schritte heute.
- Eine Flamme: die heute verbrannten Kalorien.
- Eine gewundene Strecke: die Distanz heute, in Kilometern oder Meilen, je nach Einstellung der Uhr.
- Eine Treppe: die heute gestiegenen Etagen.
- Eine Stoppuhr: die Intensitätsminuten dieser Woche, die Minuten mäßiger oder intensiver Aktivität, die Garmin auf ein Wochenziel anrechnet.
- Ein Blitz: Body Battery, Garmins Schätzung Ihrer Energiereserve, von 0 bis 100.
- Ein Kopf mit Zahnrad: Stress, von 0 bis 100; unter 25 ist Ruhe.
- Berge: die Höhe, in Metern oder Fuß.
- Ein Messinstrument: der Luftdruck.
- Eine Lunge: die Atmung, Ihre Atemzüge pro Minute.
- Ein Tropfen mit O2: Pulse Ox, der Sauerstoff in Ihrem Blut.
- Eine Sanduhr: die Erholungszeit, die Stunden, bis Sie wieder bereit für hartes Training sind.
- Ein Herz mit Streifen darüber: VO2max, Garmins Maß für Ihre Fitness.
- Eine Mondsichel: der Schlafwert, die letzte Nacht von 100.

## Das Wetter und die Sonne

- Eine Sonne, Wolken, Regen, Schnee, ein Gewitter oder Nebel: das Wetter jetzt, mit der Temperatur daneben.
- Ein Thermometer: das vorhergesagte Tageshoch und -tief, geschrieben als 19°/9°.
- Eine Sonne am Horizont: der nächste Sonnenaufgang, mit ihren Strahlen, oder der nächste Sonnenuntergang, eine halbe Sonne, die unter die Linie sinkt.

## Die Symbole oben

Manche Symbole sind keine Werte, sondern der Zustand der Uhr, und ein gut gemachtes Zifferblatt zeigt sie nur, wenn sie etwas zu sagen haben:

- Eine Batterie: die Ladung der Uhr, ihr Füllstand und oft ein Prozentwert.
- Ein durchgestrichenes Bluetooth-Symbol oder ein Telefon: Ihr Smartphone ist nicht verbunden, also kommen weder Benachrichtigungen noch Wetter an.
- Eine Glocke, oft mit einer Zahl: wartende Benachrichtigungen.
- Ein Kreis mit Balken oder auf vielen Zifferblättern eine Mondsichel: „Nicht stören“ ist an.
- Ein Wecker: ein Alarm ist gestellt.

Auf unseren Zifferblättern bedeutet ein Mond immer den Schlafwert, und „Nicht stören“ ist immer der Kreis mit Balken, damit die beiden nie verwechselt werden.

## Kurze Wörter statt Bilder

Einige Zifferblätter beschriften ihre Werte mit kurzen Wörtern, wie ein Terminal oder ein Instrument: HR für Herzfrequenz, STP Schritte, CAL Kalorien, FLR Etagen, BOD Body Battery, STR Stress, ELV Höhe, PRS Luftdruck, TMP die Temperatur, SUN Sonnenauf- oder -untergang, REC Erholung, SLP Schlafwert. [[logg]] liest sich wie ein Terminal; [[blackline]] kennzeichnet jedes seiner sechs Felder mit seinem Symbol über einer Anzeige in Schablonenschrift.

[[cards:datum,blackline,matare]]

## Wenn ein Wert -- zeigt

Zwei Striche bedeuten, dass das Zifferblatt noch nichts Wahres zu zeigen hat und nicht raten will: das Wetter, bis die Uhr eine Vorhersage von Ihrem Smartphone hat, Sonnenauf- und -untergang, bis sie weiß, wo Sie sind, VO2max, bis Sie oft genug draußen gelaufen oder gegangen sind, damit Garmin den Wert berechnen kann. Die [[help|Hilfeseite]] erklärt jeden Fall.

## Wählen, was jeder Platz zeigt

Auf jedem Glean-Zifferblatt mit Werten kann jeder Platz einen von bis zu zwanzig Werten zeigen oder leer bleiben, und sein Bild folgt Ihrer Wahl: [[customize-garmin-watch-face|Ändern, was Ihr Zifferblatt zeigt]] erklärt, wie. Das Handbuch Ihrer Uhr listet die Statussymbole von Garmins eigenen Zifferblättern.
""",
    },
    {
        "slug": "garmin-fenix-9-watch-faces",
        "date": "2026-12-11",
        "title": "Zifferblätter für die Garmin fēnix 9, fēnix 9 Pro und Pro Solar · Glean",
        "h1": "Zifferblätter für die Garmin fēnix 9",
        "description": "Connect IQ Zifferblätter für jede fēnix 9: das AMOLED in 43, 47 und 51 mm, die Pro mit ihrem "
                       "51-mm-Display, das Memory-in-Pixel-Display der Pro Solar und wie Sie das Zifferblatt wechseln.",
        "text": """
Jedes Glean-Zifferblatt läuft auf jeder fēnix 9: der fēnix 9 in 43, 47 und 51 mm, der fēnix 9 Pro in 43, 47 und 51 mm und der fēnix 9 Pro Solar in 47 und 51 mm. Darunter sind vier verschiedene Displays, und jedes Zifferblatt ist für jedes davon gezeichnet, Schrift und Ziffern für diese Größe gemacht statt von einer anderen gestreckt.

## Welches Display Ihre fēnix 9 hat

- fēnix 9 und fēnix 9 Pro, 43 mm: AMOLED, 416 mal 416 Pixel.
- fēnix 9 47 und 51 mm und fēnix 9 Pro 47 mm: AMOLED, 454 mal 454.
- fēnix 9 Pro 51 mm: AMOLED, 466 mal 466, das größte Display aller Uhren, auf denen unsere Zifferblätter laufen.
- fēnix 9 Pro Solar 47 und 51 mm: Memory-in-Pixel, 260 und 280 Pixel, immer an und am besten in praller Sonne.

## Das Zifferblatt auf einer fēnix 9 wechseln

1. Installieren Sie das Zifferblatt aus der App Connect IQ Store auf Ihrem Smartphone, oben mit Ihrer fēnix 9 ausgewählt: [[install-garmin-watch-face|Ein Zifferblatt installieren]] erklärt, wie.
2. Halten Sie auf der Uhr, vom Zifferblatt aus, die Taste MENU gedrückt (die mittlere links) und wählen Sie Zifferblatt.
3. Blättern Sie zum Zifferblatt und wählen Sie es aus. Seine Einstellungen finden Sie auf dem Smartphone, in der App Connect IQ Store.

## Auf dem AMOLED

Zifferblätter mit einem Bild kommen auf dem tiefen Schwarz des AMOLED am besten zur Geltung: das Polarlicht von [[norrsken]] über verschneiten Bergen, der fraktale Baum aus Glutlicht von [[gren]], die brechende Welle von [[dyning]]. Ruht die Uhr, lässt Always-on das Bild weg und hält nur ein sparsames Zifferblatt erleuchtet, was auf einer Uhr zählt, die Sie tagelang in den Bergen tragen: [[garmin-watch-face-battery-life|Was ein Zifferblatt an Akku kostet]] erklärt es.

[[cards:norrsken,gren,dyning]]

## Auf der Pro Solar

Das Memory-in-Pixel-Display der Pro Solar zeigt 64 Farben und braucht Licht, statt es zu verbrauchen. Zifferblätter mit großen Ziffern und starkem Kontrast lesen sich darauf am besten: [[klar]], [[stor]] mit seinem Papier-Thema und [[kol]], ein taktisches Panel auf gewebtem Carbon. Hier ticken die Sekunden auch bei gesenktem Handgelenk weiter.

[[cards:klar,stor,kol]]

## Daten für lange Tage draußen

Eine fēnix ist für Tage in den Bergen gemacht, und ein Daten-Zifferblatt stellt alles, was Sie prüfen, auf einen Bildschirm. [[karta]] legt Ihre Werte und eine Randanzeige über eine dunkle topografische Karte; [[lage]] gibt jedem Wert ein Urteil, vor oder hinter dem Plan; [[blackline]] lässt oben ein Live-Kursband laufen, einen Kompass auf dem Zifferblatt selbst; und [[flyg]] liest Ihre Höhe wie der Höhenmesser eines Piloten.

[[cards:karta,lage,blackline]]

## Was die fēnix 9 dazugibt

- Touch: Halten Sie einen Wert auf einem kostenpflichtigen Glean-Zifferblatt gedrückt, und die Uhr öffnet ihren eigenen Glance dafür; halten Sie das Datum für den Kalender.
- VO2max und Schlafwert als Werte, neben Herzfrequenz, Body Battery, Stress und den übrigen: [[garmin-watch-face-icons-explained|was jedes Symbol bedeutet]].
- Den Speicher für ein generiertes Bild hinter dem Zifferblatt.

Sie kommen von einer fēnix 8? [[garmin-fenix-8-watch-faces|Zifferblätter für die fēnix 8]] zeigt, was zu ihr passt; ein gekauftes Zifferblatt läuft auch auf Ihrer neuen Uhr, ohne dass Sie zweimal bezahlen.
""",
    },
    {
        "slug": "garmin-venu-watch-faces",
        "date": "2026-12-11",
        "title": "Zifferblätter für die Garmin Venu 4, Venu 3 und Venu 2 · Glean",
        "h1": "Zifferblätter für die Garmin Venu",
        "description": "Connect IQ Zifferblätter für Venu 4, Venu 3, 3S, Venu 2, 2S und 2 Plus: wie Sie das Zifferblatt "
                       "wechseln, welche zum AMOLED passen und was das Always-on-Display kostet.",
        "text": """
Die Venu ist Garmins Smartwatch für jeden Tag, mit einem hellen AMOLED-Display, das ein Zifferblatt von seiner besten Seite zeigt. Jedes Glean-Zifferblatt läuft auf der Venu 4 in 41 und 45 mm, der Venu 3 und 3S und der Venu 2, 2S und 2 Plus, jeweils für die eigene Displaygröße gezeichnet.

## Das Zifferblatt auf einer Venu wechseln

1. Installieren Sie das Zifferblatt aus der App Connect IQ Store auf Ihrem Smartphone, oben mit Ihrer Venu ausgewählt: [[install-garmin-watch-face|Ein Zifferblatt installieren]] erklärt, wie.
2. Halten Sie auf der Uhr das Zifferblatt gedrückt, oder öffnen Sie die Einstellungen der Uhr und wählen Sie Zifferblatt.
3. Wischen Sie zum Zifferblatt und wählen Sie es aus. Seine Einstellungen finden Sie auf dem Smartphone, in der App Connect IQ Store.

## Zifferblätter für das AMOLED

Das Display einer Venu zeigt tiefes Schwarz und die volle Farbpalette. [[norrsken]] setzt große Ziffern über das Polarlicht; [[blom]] einen Kirschzweig, dessen Blüten Ihre Body Battery sind, unter einem Himmel, der der Sonne folgt; [[glimt]] einen sanften Gruß in einem Verlauf aus Blau, Violett und Rosé.

[[cards:norrsken,blom,glimt]]

## Elegante Zifferblätter für die kleinere Venu

Auf der Venu 4 mit 41 mm, der Venu 3S und der Venu 2S wirkt ein Zifferblatt mit feinen Details wie Schmuck. [[parla]] hat ein Perlmutt-Zifferblatt mit roségoldenen Zeigern und geschliffenen Steinen an den Stunden; [[krans]] einen Kranz aus Rosen, der für jedes Zwölftel Ihres Schrittziels eine Blüte öffnet; [[stjarna]] Ihr Sternbild in echten Sternen, mit dem Mond in seiner echten Phase.

[[cards:parla,krans,stjarna]]

## Always-on auf einer Venu

Mit dem Always-on-Display hält eine Venu einen Teil ihres Displays erleuchtet, während Sie nicht hinsehen, und ihr Akku leert sich spürbar schneller. Jedes Glean-Zifferblatt zeichnet dafür sein eigenes sparsames Always-on-Zifferblatt, das weniger als ein Zehntel der Pixel leuchten lässt, und lässt sein Bild weg. Schalten Sie Always-on aus, und das Zifferblatt wacht auf, wenn Sie das Handgelenk heben. [[garmin-watch-face-battery-life|Zifferblätter und der Akku Ihrer Garmin]] erklärt es.

## Gedrückt halten

Halten Sie auf einer Venu 3 oder 4 einen Wert auf einem kostenpflichtigen Glean-Zifferblatt gedrückt, und die Uhr öffnet ihren eigenen Glance dafür, mit allen Details; halten Sie das Datum gedrückt, um den Kalender zu öffnen. Die Venu 3 und 4 geben einem Zifferblatt außerdem Ihren Schlafwert und VO2max.

## Welche Venu-Modelle

Auf der ersten Venu laufen nur die kostenlosen Zifferblätter und die kostenlosen Testversionen, da Garmin für sie keine kostenpflichtigen Zifferblätter verkauft. Die Venu Sq und die Venu X1 haben rechteckige Displays, und unsere Zifferblätter sind für runde gezeichnet.

Wenn etwas nicht so erscheint, wie es soll, hilft [[garmin-watch-face-not-showing|Wenn ein Zifferblatt sich nicht installiert oder nicht erscheint]] weiter.
""",
    },
    {
        "slug": "garmin-vivoactive-watch-faces",
        "date": "2026-12-11",
        "title": "Zifferblätter für die Garmin vívoactive 6 und vívoactive 5 · Glean",
        "h1": "Zifferblätter für die Garmin vívoactive",
        "description": "Connect IQ Zifferblätter für vívoactive 6 und vívoactive 5: wie Sie das Zifferblatt wechseln, "
                       "welche zum hellen AMOLED passen und welche auf der vívoactive 4 laufen.",
        "text": """
Die vívoactive 5 und 6 teilen sich ein Display: ein helles, rundes AMOLED mit 390 mal 390 Pixeln, mit Touch und zwei Tasten. Jedes Glean-Zifferblatt läuft auf beiden, gezeichnet für dieses Display.

## Das Zifferblatt auf einer vívoactive 5 oder 6 wechseln

1. Installieren Sie das Zifferblatt aus der App Connect IQ Store auf Ihrem Smartphone, oben mit Ihrer vívoactive ausgewählt: [[install-garmin-watch-face|Ein Zifferblatt installieren]] erklärt, wie.
2. Halten Sie auf der Uhr das Zifferblatt gedrückt, oder öffnen Sie die Einstellungen der Uhr und wählen Sie Zifferblatt.
3. Wischen Sie zum Zifferblatt und wählen Sie es aus. Seine Einstellungen finden Sie auf dem Smartphone, in der App Connect IQ Store.

Lässt sich das Zifferblatt nicht wechseln oder steht das neue nicht in der Liste, ist die Installation meist noch nicht auf der Uhr angekommen: [[garmin-watch-face-not-showing|Wenn ein Zifferblatt sich nicht installiert oder nicht erscheint]] hat die Lösungen.

## Zifferblätter für das helle Display

Das AMOLED der vívoactive lässt Farben leuchten. [[lov]] ist ein Ahornzweig, dessen Herbstblätter Ihre Body Battery sind und fallen, während der Tag Ihre Energie verbraucht; [[raket]] lässt beim Gehen eine Rakete um das Zifferblatt zum Mond fliegen; [[kompis]] hält ein kleines Haustier, dessen Laune Ihrer Body Battery folgt.

[[cards:lov,raket,kompis]]

## Für jeden Tag und jedes Training

Eine vívoactive trägt man zu allem, und diese Zifferblätter zeigen Ihnen den Tag auf einen Blick: [[ringar]] legt drei Zielringe um eine große, ruhige Uhrzeit; [[ruta]] setzt Ihre Werte auf kräftige Farbkacheln, lesbar auf Armlänge; [[vecka]] zeichnet Ihre Woche als sieben Balken gegen Ihr Ziel.

[[cards:ringar,ruta,vecka]]

## Gedrückt halten

Halten Sie einen Wert auf einem kostenpflichtigen Glean-Zifferblatt gedrückt, und die Uhr öffnet ihren eigenen Glance dafür, mit allen Details; halten Sie das Datum für den Kalender.

## Akku

Auf einer vívoactive mit AMOLED entscheidet das Always-on-Display über Ihren Akku, mehr als jedes Zifferblatt. Jedes Glean-Zifferblatt zeichnet sein eigenes sparsames Always-on-Zifferblatt; ist Always-on aus, wacht das Zifferblatt auf, wenn Sie das Handgelenk heben. [[garmin-watch-face-battery-life|Zifferblätter und der Akku Ihrer Garmin]] erklärt es.

## Die vívoactive 4, 4S und 3 Music

Garmin verkauft für diese Uhren keine kostenpflichtigen Zifferblätter, daher stehen unsere kostenpflichtigen dort nicht im Store. Die kostenlosen schon, [[vila]], [[fjaril]] und [[lykt]], und ebenso die kostenlosen Testversionen von [[siffra]], [[kol]], [[gitter]] und [[flyg]]: Sind die zwei Tage einer Testversion um, behält ein [[unlock|Freischaltcode]] von dieser Website sie auf Ihrer Uhr.
""",
    },
    {
        "slug": "garmin-forerunner-165-watch-faces",
        "date": "2026-12-11",
        "title": "Zifferblätter für die Garmin Forerunner 165, 170 und 70 · Glean",
        "h1": "Zifferblätter für die Garmin Forerunner 165",
        "description": "Connect IQ Zifferblätter für die Forerunner 165 und 165 Music und die 170 und 70 mit demselben "
                       "Display: wie Sie das Zifferblatt wechseln und welche zu einer Laufuhr mit AMOLED passen.",
        "text": """
Die Forerunner 165 brachte ein AMOLED-Display in Garmins günstigste Laufuhr: 390 mal 390 Pixel, hell und scharf. Die Forerunner 170 und 70 haben dasselbe Display, und jedes Glean-Zifferblatt läuft auf allen dreien, Music-Ausgaben eingeschlossen, gezeichnet für diese Größe.

## Das Zifferblatt auf einer Forerunner 165 wechseln

1. Installieren Sie das Zifferblatt aus der App Connect IQ Store auf Ihrem Smartphone, oben mit Ihrer Forerunner ausgewählt: [[install-garmin-watch-face|Ein Zifferblatt installieren]] erklärt, wie.
2. Halten Sie auf der Uhr, vom Zifferblatt aus, die Taste UP gedrückt (sie trägt auch die Aufschrift MENU) und wählen Sie Zifferblatt.
3. Blättern Sie zum Zifferblatt und wählen Sie es aus. Seine Einstellungen finden Sie auf dem Smartphone, in der App Connect IQ Store.

## Groß und klar zwischen den Läufen

Auf einer Uhr dieser Größe ist ein Zifferblatt, das sich mitten im Lauf auf einen Blick lesen lässt, viel wert. [[tavla]] setzt die Uhrzeit in Ziffern wie auf Verkehrsschildern, mit vier Werten in großer Schrift darunter; [[siffra]] macht die Ziffern so groß, wie das runde Display sie fasst, und hat eine kostenlose Testversion; [[klar]] stapelt die Stunden über den Minuten.

[[cards:tavla,siffra,klar]]

## Trainingsdaten auf dem Zifferblatt

Stellen Sie einen Platz auf die Erholungszeit, und Sie sehen, wann Sie wieder bereit für hartes Training sind; Herzfrequenz, Body Battery und Stress zeigen, wie der Tag läuft. [[lage]] gibt jedem Wert ein Urteil, vor oder hinter dem Plan; [[kurva]] zeichnet die letzten Stunden von Herzfrequenz, Body Battery und Stress; [[vecka]] zeichnet Ihre Woche als sieben Balken gegen Ihr Ziel. [[garmin-running-watch-face|Zifferblätter für Läufer]] zeigt mehr.

[[cards:lage,kurva,vecka]]

## Ein Bild auf dem AMOLED

Auch Farbe bringt das Display der 165 zur Geltung: das Polarlicht von [[norrsken]], der fraktale Baum aus Glutlicht von [[gren]], der Neon-Sonnenuntergang über dem Meer von [[kust]].

[[cards:norrsken,gren,kust]]

## Touch und Akku

Die Forerunner 165 hat einen Touchscreen: Halten Sie einen Wert auf einem kostenpflichtigen Glean-Zifferblatt gedrückt, und die Uhr öffnet ihren eigenen Glance dafür, und halten Sie das Datum für den Kalender. Mit dem Always-on-Display leert sich der Akku schneller; jedes Glean-Zifferblatt zeichnet sein eigenes sparsames Always-on-Zifferblatt, und [[garmin-watch-face-battery-life|Zifferblätter und der Akku Ihrer Garmin]] erklärt die Wahl.

Der [[garmin-forerunner-watch-faces|Forerunner-Ratgeber]] behandelt jede andere Forerunner, und der [[garmin-forerunner-970-watch-faces|Ratgeber zur Forerunner 970]] das Spitzenmodell.
""",
    },
    {
        "slug": "garmin-forerunner-970-watch-faces",
        "date": "2026-12-11",
        "title": "Zifferblätter für die Garmin Forerunner 970, 965 und 570 · Glean",
        "h1": "Zifferblätter für die Garmin Forerunner 970",
        "description": "Connect IQ Zifferblätter für die Forerunner 970 und die 965 und 570 in 47 mm mit demselben "
                       "Display: Zifferblatt wechseln, Daten-Zifferblätter fürs Training und Bilder fürs AMOLED.",
        "text": """
Die Forerunner 970 ist Garmins Spitzenmodell unter den Laufuhren, mit einem AMOLED-Display von 454 mal 454 Pixeln; die Forerunner 965 und die 570 in 47 mm teilen es, und die 570 in 42 mm hat eines mit 390 Pixeln. Jedes Glean-Zifferblatt läuft auf allen, für jede Größe gezeichnet.

## Das Zifferblatt auf einer Forerunner 970 wechseln

1. Installieren Sie das Zifferblatt aus der App Connect IQ Store auf Ihrem Smartphone, oben mit Ihrer Forerunner ausgewählt: [[install-garmin-watch-face|Ein Zifferblatt installieren]] erklärt, wie.
2. Halten Sie auf der Uhr, vom Zifferblatt aus, die Taste UP gedrückt (sie trägt auch die Aufschrift MENU) und wählen Sie Zifferblatt; oder halten Sie das Zifferblatt selbst gedrückt.
3. Blättern Sie zum Zifferblatt und wählen Sie es aus. Seine Einstellungen finden Sie auf dem Smartphone, in der App Connect IQ Store.

## Daten für einen Trainingsblock

Eine Uhr für ernsthaftes Training verdient ein Zifferblatt, das zeigt, wo Sie stehen. [[lage]] gibt jedem Wert rund um seine große Uhrzeit ein Urteil: vor Ihrem Tempo oder dahinter, steigend oder fallend. [[knut]] hat sechs Werte, zwei Zielanzeigen und gestern, heute und morgen in einer geflochtenen Kordel. [[logg]] zeigt sieben Datenzeilen, jede mit einem Balken zu ihrem Ziel oder einer Sparkline der letzten zwei Stunden.

[[cards:lage,knut,logg]]

Jeder Platz kann Erholungszeit, VO2max oder Schlafwert zeigen, Werte, die die 970 einem Zifferblatt gibt und ältere Uhren nicht: [[garmin-watch-face-icons-explained|was jedes Symbol bedeutet]]. [[garmin-running-watch-face|Zifferblätter für Läufer]] zeigt mehr.

## Ein Bild auf dem großen AMOLED

Das Display der 970 ist groß und scharf genug für ein Zifferblatt mit Bild: das Polarlicht von [[norrsken]], die brechende Welle aus türkisem Licht von [[dyning]], der fraktale Farn von [[ormbunke]].

[[cards:norrsken,dyning,ormbunke]]

## Touch und Akku

Halten Sie einen Wert auf einem kostenpflichtigen Glean-Zifferblatt gedrückt, und die Uhr öffnet ihren eigenen Glance dafür; halten Sie das Datum für den Kalender. Mit dem Always-on-Display leert sich der Akku schneller, darum zeichnet jedes Glean-Zifferblatt sein eigenes sparsames Always-on-Zifferblatt: [[garmin-watch-face-battery-life|Zifferblätter und der Akku Ihrer Garmin]] erklärt es.

Der [[garmin-forerunner-watch-faces|Forerunner-Ratgeber]] behandelt jede andere Forerunner, und der [[garmin-forerunner-165-watch-faces|Ratgeber zur Forerunner 165]] das kleinere AMOLED.
""",
    },
    {
        "slug": "garmin-fenix-7-epix-watch-faces",
        "date": "2026-12-11",
        "title": "Zifferblätter für die Garmin fēnix 7 und epix (Gen 2, Pro) · Glean",
        "h1": "Zifferblätter für die Garmin fēnix 7 und epix",
        "description": "Connect IQ Zifferblätter für fēnix 7, 7S, 7X und Pro sowie epix Gen 2 und epix Pro: Zifferblatt "
                       "wechseln, was zu Memory-in-Pixel und AMOLED passt, und die Daten darauf.",
        "text": """
Die fēnix 7 und die epix (Gen 2) sind dieselbe Uhr mit zwei Arten von Display: die fēnix 7 mit Memory-in-Pixel, immer an und am besten im Sonnenlicht, die epix mit AMOLED. Jedes Glean-Zifferblatt läuft auf allen, von der fēnix 7S bis zur epix Pro 51 mm, für jedes Display gezeichnet.

## Welches Display Ihre Uhr hat

- fēnix 7S und 7S Pro: Memory-in-Pixel, 240 Pixel.
- fēnix 7 und 7 Pro: Memory-in-Pixel, 260 Pixel.
- fēnix 7X und 7X Pro, dazu Enduro 2 und tactix 7: Memory-in-Pixel, 280 Pixel.
- epix Pro 42 mm: AMOLED, 390 Pixel. epix (Gen 2) und epix Pro 47 mm: 416. epix Pro 51 mm: 454.

## Das Zifferblatt wechseln

1. Installieren Sie das Zifferblatt aus der App Connect IQ Store auf Ihrem Smartphone, oben mit Ihrer Uhr ausgewählt: [[install-garmin-watch-face|Ein Zifferblatt installieren]] erklärt, wie.
2. Halten Sie auf der Uhr, vom Zifferblatt aus, die Taste MENU gedrückt (die mittlere links) und wählen Sie Zifferblatt.
3. Blättern Sie zum Zifferblatt und wählen Sie es aus. Seine Einstellungen finden Sie auf dem Smartphone, in der App Connect IQ Store.

## Auf einer fēnix 7

Memory-in-Pixel zeigt 64 Farben und liest sich bei hellem Licht am besten, darum passen Zifferblätter mit großen Ziffern und starkem Kontrast, und die Sekunden ticken auch bei gesenktem Handgelenk weiter. [[klar]] zeichnet eine dunkle Uhrzeit auf hellem Grund; [[blackline]] ist ein taktisches Instrument mit einem Live-Kursband, einem Kompass quer über den oberen Rand des Zifferblatts; [[fjell]] ist ein Berg, der sich mit Schnee füllt, während Sie sich bewegen, unter einem Himmel, der der Sonne folgt.

[[cards:klar,blackline,fjell]]

## Auf einer epix

Das AMOLED der epix lässt ein Bild leuchten: das Polarlicht von [[norrsken]], das gotische Zifferblatt von [[natt]] mit dem Mond in seiner echten Phase, der fraktale Baum aus Glutlicht von [[gren]]. Ruht die Uhr, hält Always-on ein sparsames Zifferblatt erleuchtet und lässt das Bild weg: [[garmin-watch-face-battery-life|Was ein Zifferblatt an Akku kostet]] erklärt es.

[[cards:norrsken,natt,gren]]

## Die Datenfelder

Eine fēnix zeigt viel, und ein Daten-Zifferblatt ordnet es so, dass Sie es lesen können: [[datum]] setzt seine Werte um eine große, klare Uhrzeit; [[karta]] legt Ihre Werte und eine Randanzeige über eine dunkle topografische Karte; [[kol]] zeigt eine sehr große Uhrzeit, zwei Bogenanzeigen und fünf Werte auf gewebtem Carbon. Jeder Wert ist mit seinem Symbol gekennzeichnet: [[garmin-watch-face-icons-explained|was jedes Symbol bedeutet]].

[[cards:datum,karta,kol]]

## Touch auf fēnix 7 und epix

Beide haben einen Touchscreen: Halten Sie einen Wert auf einem kostenpflichtigen Glean-Zifferblatt gedrückt, und die Uhr öffnet ihren eigenen Glance dafür; halten Sie das Datum für den Kalender. Wechseln Sie später zu einer fēnix 8 oder 9? Ein gekauftes Zifferblatt kommt mit: siehe [[garmin-fenix-8-watch-faces|die fēnix 8]] und [[garmin-fenix-9-watch-faces|die fēnix 9]].
""",
    },
    {
        "slug": "garmin-watch-face-not-showing",
        "date": "2026-12-11",
        "title": "Garmin-Zifferblatt wird nicht angezeigt oder installiert: Lösungen · Glean",
        "h1": "Wenn sich ein Garmin-Zifferblatt nicht installieren, anzeigen oder wechseln lässt",
        "description": "Was tun, wenn ein Connect IQ Zifferblatt in der Warteschlange hängt, sich nicht installiert, nicht "
                       "in der Liste der Uhr steht, sich nicht wechseln lässt, -- oder ein IQ-Symbol zeigt.",
        "text": """
Die Installation eines Zifferblatts führt von der App Connect IQ Store über Garmin Connect und Bluetooth zur Uhr. Erscheint ein Zifferblatt nicht, ist einer dieser Schritte noch nicht passiert. Das sind die üblichen Ursachen, in der Reihenfolge, in der sich das Prüfen lohnt.

## Hängt in der Warteschlange oder installiert sich nicht

Ein Zifferblatt, das als in der Warteschlange angezeigt wird, wartet darauf, dass die Uhr synchronisiert. Es wird übertragen, sobald die Uhr das nächste Mal mit Garmin Connect auf Ihrem Smartphone synchronisiert.

1. Halten Sie die Uhr in der Nähe des Smartphones, mit eingeschaltetem Bluetooth.
2. Öffnen Sie Garmin Connect auf dem Smartphone und synchronisieren Sie die Uhr von Hand: Ziehen Sie auf dem Hauptbildschirm nach unten, oder nutzen Sie die Schaltfläche zum Synchronisieren auf der Seite Ihres Geräts.
3. Lassen Sie Garmin Connect geöffnet, bis die Synchronisierung fertig ist; ein Zifferblatt braucht ein, zwei Minuten.
4. Immer noch in der Warteschlange? Starten Sie Uhr und Smartphone neu und synchronisieren Sie erneut.

Beide Apps sollten auf dem neuesten Stand sein, die Firmware der Uhr ebenso: Eine ältere App Connect IQ Store oder Firmware ist eine häufige Ursache.

## Das Zifferblatt steht nicht in der Liste auf der Uhr

Öffnen Sie vom Zifferblatt aus die Liste der Zifferblätter (MENU oder UP gedrückt halten und Zifferblatt wählen, oder auf einer Uhr mit Touchscreen das Zifferblatt selbst gedrückt halten). Steht das neue Zifferblatt nicht darin, hat die Installation die Uhr nicht erreicht: Synchronisieren Sie wie oben. Prüfen Sie auch, ob das oben in der App Connect IQ Store ausgewählte Gerät die Uhr ist, die Sie tragen: Mit mehr als einer Garmin kann ein Zifferblatt auf der anderen landen.

## Die Uhr ist voll

Eine Uhr fasst nur eine begrenzte Zahl von Zifferblättern, Apps und Widgets. Ist sie voll, kann kein neues hinzukommen. Öffnen Sie in der App Connect IQ Store die installierten Zifferblätter Ihrer Uhr, löschen Sie die, die Sie nicht mehr tragen, und synchronisieren Sie. Ein gekauftes Zifferblatt können Sie jederzeit wieder installieren, ohne zweimal zu bezahlen.

## Das Zifferblatt lässt sich nicht wechseln

Das Zifferblatt, das Sie auf der Uhr auswählen, ist das, das sie trägt. Springt es zurück oder bewegt sich die Liste nicht, starten Sie die Uhr neu. Prüfen Sie auf einer Uhr mit Touchscreen, ob der Touchscreen gesperrt ist.

## Einstellungen, die nicht ankommen

Die Einstellungen eines Zifferblatts werden auf dem Smartphone gespeichert und gehen bei der nächsten Synchronisierung an die Uhr. Speichern Sie in der App Connect IQ Store, halten Sie die Uhr in der Nähe und synchronisieren Sie. Erscheinen sie immer noch nicht, wechseln Sie zu einem anderen Zifferblatt und zurück; so liest das Zifferblatt seine Einstellungen neu.

## Das Zifferblatt ist eingefroren oder zeigt ein IQ-Symbol

Ein Zifferblatt, das stehen geblieben ist, oder die Buchstaben IQ mit einem Ausrufezeichen, wo das Zifferblatt sein sollte, bedeuten, dass das Zifferblatt auf einen Fehler gestoßen ist. Starten Sie zuerst die Uhr neu. Passiert es wieder, sehen Sie im Store nach einem Update des Zifferblatts, und gibt es keines, schreiben Sie seinem Entwickler über den Kontakt auf seiner Store-Seite, wie die [[help#contact|Hilfeseite]] erklärt: Wir beheben, was gemeldet wird.

## Ein Wert zeigt --

Das Zifferblatt ist dann ehrlich, nicht kaputt: Es hat noch nichts Wahres zu zeigen. Das Wetter erscheint, sobald die Uhr eine Vorhersage von Ihrem Smartphone hat; Sonnenauf- und -untergang, sobald sie weiß, wo Sie sind. Die [[help|Hilfeseite]] erklärt jeden Fall, und [[garmin-watch-face-icons-explained|was jedes Symbol bedeutet]] den Rest des Zifferblatts.

## Eine Testversion zeigt „Testzeit abgelaufen“

Eine kostenlose Testversion lässt das ganze Zifferblatt zwei Tage laufen, sperrt sich dann und zeigt einen QR-Code. Um das Zifferblatt zu behalten, kaufen Sie es im Store oder holen Sie sich hier einen [[unlock|Freischaltcode]].
""",
    },
    {
        "slug": "garmin-sunrise-sunset-watch-face",
        "date": "2026-12-11",
        "title": "Garmin-Zifferblätter mit Sonnenaufgang und Sonnenuntergang · Glean",
        "h1": "Garmin-Zifferblätter mit Sonnenauf- und -untergang",
        "description": "Zifferblätter mit Sonnenauf- und -untergang: als Uhrzeit in jedem Platz, als 24-Stunden-Ring des "
                       "Tageslichts, als Bogen, als Himmel, der der Sonne folgt, und die goldene Stunde für Fotografen.",
        "text": """
Ihre Garmin weiß, wann die Sonne dort, wo Sie sind, auf- und untergeht, und ein Zifferblatt kann es zeigen: als Uhrzeit des nächsten Sonnenauf- oder -untergangs, als das Licht des ganzen Tages rund um das Zifferblatt, oder als Himmel in der Farbe der Stunde. GPS braucht es dafür nicht: Das Zifferblatt nutzt den Ort des Wetters Ihrer Uhr oder Ihrer letzten Aktivität.

## Das Licht des ganzen Tages

[[dygn]] zeichnet Ihren Tag als 24-Stunden-Ring mit Mittag oben, das heutige Tageslicht warm erleuchtet von Sonnenaufgang bis Sonnenuntergang und die Sonne an der Stelle der aktuellen Uhrzeit, unten der heutige Sonnenauf- und -untergang oder das verbleibende Tageslicht. [[blackline]] lässt am unteren Rand einen Tageslichtbogen laufen, der sich von Sonnenaufgang bis Sonnenuntergang füllt, unter einem Live-Kursband.

[[cards:dygn,blackline]]

## Ein Himmel, der der Sonne folgt

Auf diesen Landschaften sagt Ihnen der Himmel selbst, wo die Sonne steht: Morgendämmerung, Tag, Abenddämmerung und Nacht, berechnet aus Ihrem Standort, nie nur aus der Uhrzeit.

- [[fjell]]: ein Berg, der sich mit Schnee füllt, während Sie sich bewegen.
- [[hav]]: eine Bucht, deren Flut Ihre Body Battery ist, mit dem Mond über dem Wasser nach Einbruch der Dunkelheit.
- [[eng]], [[blom]] und [[lov]]: ein Lavendelfeld, ein Kirschzweig und ein Ahornzweig.

[[cards:fjell,hav,eng]]

## Der nächste Sonnenauf- oder -untergang in jedem Platz

Auf jedem Glean-Zifferblatt mit Werten kann jeder Platz den nächsten Sonnenauf- oder -untergang zeigen: morgens den kommenden Sonnenuntergang, nach Einbruch der Dunkelheit den nächsten Sonnenaufgang, gekennzeichnet durch eine Sonne am Horizont. Wählen Sie ihn in den Einstellungen des Zifferblatts: [[customize-garmin-watch-face|Ändern, was Ihr Zifferblatt zeigt]] erklärt, wie. [[siffra]] färbt seine Ziffern nach Sonnenuntergang außerdem in ein nächtliches Rot, um Ihre Augen im Dunkeln zu schonen.

## Goldene Stunde und blaue Stunde

Für Fotografen ist [[ljus]] ein Widget für das Licht selbst: ein Countdown zur goldenen und zur blauen Stunde in seinem Glance, das heutige Licht rund um das Zifferblatt und ein Kompass zum Sonnenuntergang.

[[cards:ljus,siffra]]

## Wenn der Sonnenaufgang -- zeigt

Ein Zifferblatt zeigt --, bis es weiß, wo Sie sind, statt zu raten. Lassen Sie die Uhr das Wetter über Garmin Connect auf Ihrem Smartphone empfangen, oder zeichnen Sie draußen eine Aktivität mit GPS auf, und die Zeiten erscheinen. Die [[help|Hilfeseite]] erklärt es.
""",
    },
    {
        "slug": "garmin-watch-face-with-seconds",
        "date": "2026-12-11",
        "title": "Garmin-Zifferblätter mit Sekunden und Sekundenzeiger · Glean",
        "h1": "Garmin-Zifferblätter mit Sekunden",
        "description": "Zifferblätter mit Sekunden in Ziffern oder einem gleitenden Sekundenzeiger: warum die Sekunden auf "
                       "manchen Displays bei gesenktem Handgelenk stehen bleiben und was sie an Akku kosten.",
        "text": """
Viele Connect IQ Zifferblätter zeigen nur Stunden und Minuten. Jedes kostenpflichtige Glean-Zifferblatt kann die Sekunden zeigen und hat eine Einstellung, um sie abzuschalten. Ob sie bei gesenktem Handgelenk weiterlaufen, hängt vom Display Ihrer Uhr ab.

## Ein Sekundenzeiger

Auf diesen analogen Zifferblättern haben die Sekunden einen eigenen Zeiger:

- [[visare]]: ein schlanker Sekundenzeiger mit rundem Gegengewicht, tickend oder gleitend, auf einem Zifferblatt mit zwölf großen Ziffern.
- [[frost]]: ein Sekundenzeiger mit einer Schneeflocke als Gegengewicht, tickend oder gleitend, über einem Zifferblatt aus Eis.
- [[matare]]: ein Sekundenzeiger, der tickend oder gleitend um eine Minuterie läuft, über drei Instrumentenanzeigen.
- [[atelier]]: eine kleine Sekunde, die bei sechs in einem eigenen Hilfszifferblatt gleitet, wie bei einer eleganten Uhr.
- [[flyg]]: eine orange Marke, die mit den Sekunden am Rand entlangwandert, auf einem Höhenmesser für Piloten.

[[cards:visare,frost,matare]]

## Sekunden in Ziffern

Digitale Zifferblätter setzen die Sekunden neben oder unter die Uhrzeit: [[kol]] neben eine riesige weiße Uhrzeit auf gewebtem Carbon, [[knut]] neben die Uhrzeit mit der Kalenderwoche, und [[datum]] als Live-Sekunden beim Datum. [[artefact]] lässt den Neon-Doppelpunkt zwischen seinen Nixie-Röhren jede Sekunde pulsieren.

[[cards:kol,knut,artefact]]

## Warum die Sekunden bei gesenktem Handgelenk stehen bleiben

- Auf einem Memory-in-Pixel-Display, etwa einer fēnix 7, einer fēnix Solar, einer Forerunner 255 oder einer Instinct, laufen die Sekunden immer: Garmin lässt ein Zifferblatt jede Sekunde einen kleinen Teil des Displays neu zeichnen, innerhalb eines strengen Energiebudgets.
- Auf einem AMOLED-Display, etwa einer Venu, einer vívoactive 5, einer Forerunner 165 oder 970, einer fēnix 8 oder einer epix, sind die Sekunden zu sehen, solange das Display wach ist. Das Always-on-Display lässt sie weg, um Display und Akku zu schonen.

## Was Sekunden kosten

Auf einem Memory-in-Pixel-Display sehr wenig, da ein Zifferblatt nur das kleine Feld der Sekunden neu zeichnet. Wenn Sie jede letzte Stunde Akku herausholen wollen, schalten Sie sie in den Einstellungen des Zifferblatts ab: [[garmin-watch-face-battery-life|Zifferblätter und der Akku Ihrer Garmin]] nennt die anderen Einstellungen, die mehr ausmachen.

[[customize-garmin-watch-face|Ändern, was Ihr Zifferblatt zeigt]] erklärt die Einstellungen eines Zifferblatts, und die Seite [[analog|Analoge Zifferblätter]] zeigt jedes Zifferblatt mit Zeigern.
""",
    },
    {
        "slug": "garmin-running-watch-face",
        "date": "2026-12-11",
        "title": "Die besten Garmin-Zifferblätter für Läufer · Glean",
        "h1": "Garmin-Zifferblätter für Läufer",
        "description": "Zifferblätter fürs Laufen: Erholungszeit, VO2max, Herzfrequenz, Body Battery und die Aktivität "
                       "Ihrer Woche auf einem Bildschirm, und große Ziffern, die Sie auch unterwegs lesen.",
        "text": """
Während eines Laufs zeigt Ihre Uhr ihre Trainingsseiten, nicht das Zifferblatt. Das Zifferblatt sehen Sie den Rest des Tages: ob Sie sich erholt haben, wie Ihre Woche läuft, wie viel Energie Ihnen für die Einheit heute Abend bleibt. Diese Zifferblätter bringen das auf einen Bildschirm.

## Die Werte, die für Läufer zählen

Auf jedem Glean-Zifferblatt mit Werten kann jeder Platz einen von bis zu zwanzig Werten zeigen. Für Läufer sind diese nützlich:

- Erholungszeit: die Stunden, bis Sie wieder bereit für hartes Training sind.
- VO2max: Garmins Maß für Ihre Fitness, auf Uhren, die den Wert liefern.
- Herzfrequenz jetzt, dazu Body Battery und Stress, für Ihre Form heute.
- Schlafwert, für die letzte Nacht.
- Intensitätsminuten dieser Woche, Distanz und Schritte heute.

Auf aktuellen Uhren kann ein Platz für die Distanz auch die Laufdistanz dieser Woche zeigen, gezählt ab dem ersten Wochentag Ihrer Uhr. [[customize-garmin-watch-face|Ändern, was Ihr Zifferblatt zeigt]] erklärt, wie, und [[garmin-watch-face-icons-explained|was jedes Symbol bedeutet]] die Bilder daneben.

## Zifferblätter, die auf Ihren Daten aufbauen

[[lage]] gibt jedem Wert rund um seine große Uhrzeit ein Urteil, vor Ihrem Tempo oder dahinter, über einem Diagramm der letzten Stunden. [[kurva]] zeichnet Herzfrequenz, Body Battery, Stress und Luftdruck über die letzten Stunden, jeweils mit Höchst- und Tiefstwert. [[vecka]] zeichnet Ihre Woche als sieben Balken, jeden Tag gegen sein Ziel, mit den noch kommenden Tagen der Vorwoche als Kontur, damit es immer etwas zu schlagen gibt.

[[cards:lage,kurva,vecka]]

## Unterwegs lesbar

Beim Einlaufen oder auf dem Heimweg ist ein Zifferblatt, das Sie auf einen Blick lesen, mehr wert als ein dicht gefülltes. [[tavla]] setzt die Uhrzeit in Ziffern wie auf Verkehrsschildern, mit vier Werten in großer Schrift; [[ruta]] setzt jeden Wert auf eine kräftige Farbkachel; [[ringar]] legt drei Zielringe um eine große, ruhige Uhrzeit.

[[cards:tavla,ruta,ringar]]

## Jeder Schritt zählt irgendwo

[[one-more-step]] addiert die Distanz, die Ihre Uhr jeden Tag misst, zu einer Reise um den Äquator, 40.075 km, mit berühmten Strecken, die Sie unterwegs hinter sich lassen: Alle Ihre Läufe und Spaziergänge zählen dazu.

Die Ratgeber für die [[garmin-forerunner-watch-faces|Forerunner]], die [[garmin-forerunner-165-watch-faces|Forerunner 165]] und die [[garmin-forerunner-970-watch-faces|Forerunner 970]] zeigen, was zu jedem Display passt.
""",
    },
    {
        "slug": "garmin-analog-watch-face",
        "date": "2026-12-11",
        "title": "Analoge Zifferblätter für Garmin: klassische Zeiger, smarte Daten · Glean",
        "h1": "Analoge Zifferblätter für Garmin",
        "description": "Analoge Connect IQ Zifferblätter mit echten Zeigern: eine elegante Uhr, ein gut lesbares Zifferblatt, "
                       "ein Instrumentenbrett, ein Höhenmesser für Piloten und mehr, mit Ihren Werten drumherum.",
        "text": """
Ein analoges Zifferblatt liest sich auf einen Blick, am Winkel der Zeiger, bevor Sie eine einzige Ziffer gelesen haben. Diese Zifferblätter sind wie echte Uhrenzifferblätter gezeichnet, jedes mit eigenem Charakter, und halten Ihre Werte rundherum griffbereit.

## Klassisch und elegant

[[atelier]] ist eine elegante Armbanduhr für die Smartwatch: ein Guilloché-Zifferblatt mit Sonnenschliff, polierte Dauphine-Zeiger, ein Fenster für Tag und Datum und drei Hilfszifferblätter, mit Ihrem Namen oder Ihren Initialen unter der Zwölf. [[parla]] ist Schmuck: ein Perlmutt-Zifferblatt, roségoldene Zeiger und ein geschliffener Stein an jeder Stunde. [[frost]] ist ein winterliches Zifferblatt aus Eis mit Kristallindizes und einer Schneeflocke in der Mitte, die mit Ihren Schritten wächst.

[[cards:atelier,parla,frost]]

## Gut lesbar

[[visare]] hat zwölf große Ziffern und zwei Zeiger, die Sie nicht verwechseln: einen kurzen, breiten weißen Stundenzeiger und einen langen Minutenzeiger in Farbe. Es ist gemacht, um ohne Brille gelesen zu werden.

## Instrumente

[[matare]] ist ein Instrumentenbrett: drei Anzeigen mit Skalen und Nadeln, vier Werte in den Ecken und Zeiger als Kontur, die sich über allem lesen lassen. [[flyg]] ist ein Höhenmesser für Piloten, mit breiten weißen Zeigern und Ihrer Höhe in seinen Fenstern; es hat eine kostenlose Testversion. [[dack]] ist ein Rennwagenrad von der Seite, dessen Reifen sich mit Ihren Schritten füllt.

[[cards:matare,flyg,dack]]

## Mit Geschichte

[[natt]] ist ein gotisches Zifferblatt mit dem Mond in seiner echten Phase in einem Fenster bei sechs. [[skold]] ist ein runder Wikingerschild, dessen 24 Runen eine nach der anderen leuchten, während Ihre Schritte ihr Ziel füllen.

[[cards:natt,skold,visare]]

## Sekunden und das Always-on-Zifferblatt

Die meisten dieser Zifferblätter haben einen Sekundenzeiger, tickend, gleitend oder ausgeschaltet: [[garmin-watch-face-with-seconds|Zifferblätter mit Sekunden]] erklärt, wann er läuft. Auf einer Uhr mit AMOLED behält jedes in Ruhe ein sparsames Zifferblatt, die Zeiger als Kontur; [[atelier]] lässt nur 1 % des Displays leuchten.

Die Seite [[analog|Analoge Zifferblätter]] zeigt sie alle zusammen.
""",
    },
    {
        "slug": "minimalist-garmin-watch-face",
        "date": "2026-12-11",
        "title": "Schlichte, minimalistische Zifferblätter für Garmin · Glean",
        "h1": "Schlichte, minimalistische Zifferblätter für Garmin",
        "description": "Klare Connect IQ Zifferblätter ohne Überflüssiges: ein Schweizer Raster, große Ziffern, der "
                       "Horizont eines Planeten, drei ruhige Ringe, und wie Sie jedes Zifferblatt schlichter machen.",
        "text": """
Ein minimalistisches Zifferblatt zeigt zuerst die Uhrzeit und hält alles andere ruhig. Diese sind so gezeichnet: je eine starke Idee, viel Schwarz und Werte nur dort, wo Sie sie haben wollen.

## Die Uhrzeit und wenig sonst

[[stor]] setzt die Stunden über die Minuten, in Ziffern so hoch, wie Ihre Uhr es erlaubt. [[klar]] stapelt die Uhrzeit ebenfalls, so groß, wie das Display es erlaubt, mit einem Wert auf jeder Seite. [[siffra]] macht die Ziffern so groß, wie das runde Display sie fasst, mit einer Anzeige an jeder Seite; es hat eine kostenlose Testversion.

[[cards:stor,klar,siffra]]

## Design, das auffällt

[[gitter]] ist Internationaler Typografischer Stil am Handgelenk: ein Raster aus sechs Spalten, fette Stunden über den Minuten in Ihrer Akzentfarbe, drei Werte in den Zellen des Rasters. [[horisont]] lässt einen dunklen Planeten über dem Zifferblatt aufgehen, sein Horizont eine dünne Lichtlinie, die mit Ihren Schritten wächst, in Schwarz-Weiß oder einer von vier Tönungen. [[ringar]] legt drei ruhige Zielringe um eine große Uhrzeit.

[[cards:gitter,horisont,ringar]]

## Still wie Papier

Ein kostenloses Zifferblatt liest sich wie ein E-Reader: [[vila]] setzt eine große Serifen-Uhrzeit über eine gravierte Sanduhr, deren Sand beim Gehen rinnt.

[[cards:vila]]

## Jedes Zifferblatt schlichter machen

Bei jedem Glean-Zifferblatt können Sie die Werte in den Einstellungen einzeln abschalten und die Sekunden ausblenden. Weniger liest sich schneller und verbraucht etwas weniger Akku: [[customize-garmin-watch-face|Ändern, was Ihr Zifferblatt zeigt]] erklärt, wie. Die Seite [[simple|Schlichte Zifferblätter]] zeigt sie alle zusammen, und [[easy-to-read-garmin-watch-face|gut lesbare Zifferblätter]] die, die zum Lesen ohne Brille gemacht sind.
""",
    },
    {
        "slug": "garmin-christmas-tree-watch-face",
        "date": "2026-12-11",
        "updated": "2026-12-19",
        "title": "Garmin Weihnachtsbaum: So kommt ein Weihnachtsbaum auf Ihre Garmin-Uhr · Glean",
        "h1": "So kommt ein Weihnachtsbaum auf Ihre Garmin-Uhr",
        "description": "Ein Weihnachtsbaum auf Ihrer Garmin in zwei Minuten: ein Zifferblatt, dessen Baum Sie beim Gehen "
                       "schmücken, Licht für Licht, mit einem Stern am Ziel und einem Countdown bis Weihnachten.",
        "text": """
Ein Weihnachtsbaum auf Ihrer Garmin ist ein Zifferblatt: Sie installieren es vom Smartphone aus, und die Uhr trägt es, bis Sie ein anderes wählen. Dieses hier tut mehr, als nur dazustehen: Sie schmücken den Baum selbst, mit jedem Schritt.

## Schritt für Schritt

1. Öffnen Sie auf dem Smartphone die App Connect IQ Store und prüfen Sie, dass oben Ihre Uhr ausgewählt ist.
2. Suchen Sie nach Gran, oder öffnen Sie [[gran]] hier und wählen Sie die Store-Schaltfläche.
3. Wählen Sie Installieren. Gran bezahlen Sie einmal, über Garmin; halten Sie die Uhr während der Synchronisierung in der Nähe des Smartphones.
4. Halten Sie auf der Uhr die Menütaste gedrückt, wählen Sie Zifferblatt und dann Gran. Auf einer Venu oder vívoactive mit Touchscreen halten Sie stattdessen das Zifferblatt selbst gedrückt.

[[cards:gran]]

## Den Baum schmücken, während Sie sich bewegen

[[gran]] ist eine Fichte in einer verschneiten Nacht mit 24 Lichtern in den Zweigen. Morgens sind sie dunkel und gehen eins nach dem anderen an, während sich Ihre Schritte summieren; der Stern an der Spitze leuchtet, wenn Sie Ihr Tagesziel erreichen. Gehen Sie mehr, ist der Baum ganz geschmückt; ruhen Sie sich aus, wartet er auf Sie. In den Einstellungen können die Lichter statt der Schritte auch Body Battery, Intensitätsminuten oder Etagen folgen.

## Die Tage bis Weihnachten unter dem Baum

Gran zählt unter dem Baum, neben den Geschenken, die Tage bis zum ersten Weihnachtstag. Es kann auch bis Heiligabend oder Silvester zählen oder den Countdown weglassen, und seine vier Werte zeigen Herzfrequenz, das Wetter, Body Battery und mehr.

## Ganz nach Ihrem Geschmack

- Fünf Themen: Midnight, Snowfall, Nordic, Gold und Candy
- Lichter in vielen Farben, Warmweiß, Gold oder Blau
- Fallender Schnee leicht, dicht oder keiner, Schnee auf den Zweigen oder nicht
- 12 oder 24 Stunden, Sekunden und Datum ein oder aus

## Ein riesiger Baum, oder ein Baum in einer Schneekugel

[[julnatt]] setzt große, gut lesbare Ziffern über einen riesigen beleuchteten Baum auf einem verschneiten Stadtplatz. [[glob]] trägt ein Häuschen, seinen Weihnachtsbaum und den Schlitten des Weihnachtsmanns in einer Schneekugel und hat eine kostenlose Testversion: Installieren Sie sie, und das ganze Zifferblatt läuft zwei Tage, bevor Sie sich entscheiden. Um es zu behalten, kaufen Sie es im Store oder holen sich hier einen [[unlock|Freischaltcode]].

[[cards:julnatt,glob]]

## Wenn der Baum nicht erscheint

Ein Zifferblatt, das in der Warteschlange bleibt oder nie auf der Uhr erscheint, ist dort noch nicht angekommen: [[garmin-watch-face-not-showing|Ein Zifferblatt, das sich nicht installiert oder nicht erscheint]] geht die Lösungen durch, und [[install-garmin-watch-face|Ein Zifferblatt installieren]] jeden Schritt.

## Mehr zur Saison

Der Schlitten des Weihnachtsmanns vor dem Mond, der Weihnachtsmann selbst, eine Schneemannfamilie und ein Weihnachtspullover, der sich beim Gehen selbst strickt: Die Seite [[christmas|Weihnachts-Zifferblätter]] zeigt sie alle.
""",
    },
    {
        "slug": "garmin-new-year-countdown-watch-face",
        "date": "2026-12-19",
        "title": "Silvester-Countdown-Zifferblätter für Garmin: Feuerwerk, Champagner, Mitternacht · Glean",
        "h1": "Zifferblätter für Garmin mit Countdown bis Neujahr",
        "description": "Zählen Sie auf Ihrer Garmin bis Neujahr: Feuerwerk, das mit Ihren Schritten leuchtet, ein "
                       "Champagnerturm, eine Uhr mit römischen Ziffern für Mitternacht und ein Zifferblatt für Ihren Vorsatz.",
        "text": """
An Silvester zählt Ihre Uhr für Sie: den ganzen Dezember die Tage bis Neujahr, und auf den meisten dieser Zifferblätter am letzten Tag die Stunden und Minuten und dann die letzten Sekunden bis Mitternacht. Sie laufen auf runden Garmin-Uhren, von fēnix und Forerunner bis Venu und vívoactive.

## Feuerwerk aus Ihren Daten

[[salva]] setzt drei Feuerwerke über eine nächtliche Stadt, und jedes ist eine Anzeige: Seine Strahlen leuchten eins nach dem anderen auf, während Schritte, Body Battery oder Herzfrequenz steigen, und am Ziel erblüht es mit einem zweiten Funkenring. Der Countdown steht auf den Dächern, unter einer großen, kräftigen Zeit.

[[nyar]] setzt große, gut lesbare Ziffern unter ein Silvesterfeuerwerk über einer verschneiten Altstadt, mit den Tagen bis Neujahr, einem Wert Ihrer Wahl und einem Zielbalken.

[[cards:salva,nyar]]

## Champagner um Mitternacht

[[bubbel]] ist Art déco in Gold auf Schwarz: ein Turm aus Champagnergläsern, der sich mit Ihren Schritten Glas für Glas füllt, vier Werte, eine elegante Zeit und der Countdown bis Neujahr neben einer Flasche Sekt.

## Ein Uhrturm um zwölf

[[tolv]] ist ein klassisches analoges Zifferblatt für Mitternacht: römische Ziffern mit einer goldenen XII, goldene Zeiger, ein Hilfszifferblatt mit dem Countdown bis Neujahr und Konfetti, das von zehn vor zwölf bis ein Uhr nachts über das Zifferblatt fällt.

[[cards:bubbel,tolv]]

## Eine Wunderkerze, die mit Ihrem Tag abbrennt

[[bloss]] biegt eine Wunderkerze um den Rand, die im Lauf des Tages abbrennt, unter einer leuchtenden Neon-Zeit, mit drei Chips für den Countdown, Ihre Herzfrequenz und Ihre Schritte.

## Halten Sie Ihren Vorsatz

[[lofte]] legt das ganze Jahr als Uhr aus: zwölf Monatskalender, in denen jeder Tag aufleuchtet, an dem Sie Ihr Ziel erreichen, mit Ihrer Serie und den erreichten Tagen in der Mitte. Wählen Sie Schritte, Etagen oder Intensitätsminuten als Vorsatz. Bis Mitternacht zählt es bis Neujahr; am 1. Januar beginnt ein neues Jahr.

[[cards:bloss,lofte]]

## Nach Mitternacht

Am Neujahrstag zeigen Salva, Bubbel, Tolv und Bloss die Ziffern des neuen Jahres. Möchten Sie lieber etwas anderes sehen, nimmt der Platz des Countdowns das ganze Jahr über einen ihrer anderen Werte. Von den [[christmas|Weihnachts-Zifferblättern]] können auch [[gran]], [[tomte]] und [[snemand]] bis Silvester zählen.

## So installieren Sie eines

Öffnen Sie auf dem Smartphone die App Connect IQ Store mit Ihrer Uhr ausgewählt, suchen Sie das Zifferblatt nach seinem Namen oder öffnen Sie es von seiner Seite hier, und wählen Sie Installieren. [[install-garmin-watch-face|Ein Zifferblatt installieren]] erklärt jeden Schritt.
""",
    },
    {
        "slug": "chinese-new-year-garmin-watch-face",
        "date": "2026-12-19",
        "title": "Zifferblatt zum chinesischen Neujahr für Garmin: Countdown zum Mondneujahr 2027 · Glean",
        "h1": "Ein Zifferblatt zum chinesischen Neujahr für Garmin",
        "description": "Zählen Sie auf Ihrer Garmin bis zum Mondneujahr am 6. Februar 2027, dem Jahr der Ziege, unter "
                       "roten Laternen, mit großen Ziffern, Ihren Daten und einem Zielbalken.",
        "text": """
Das Mondneujahr 2027 fällt auf Samstag, den 6. Februar, den ersten Tag des Jahres der Ziege. [[varfest]] zählt auf Ihrer Garmin dorthin, unter roten Laternen über einer alten Gasse bei Nacht.

[[cards:varfest]]

## Der Countdown

Eine kleine Laterne und die verbleibenden Tage stehen neben der Zeit. Während des Festes, vom Neujahrstag bis zum Laternenfest am fünfzehnten Tag, steht die Laterne allein; danach zählt das Zifferblatt bis zum nächsten Jahr, mit den Daten bis 2038 eingebaut, und ist so für jedes Frühlingsfest danach bereit.

## Eine Zeit, die man lesen kann

Die Zeit steht auf einer Zeile, so breit, wie es der runde Bildschirm erlaubt: die Stunden in Weiß, die Minuten in der Farbe Ihres Themas, jede Ziffer umrandet, damit sie auf den Laternen scharf bleibt. Das Datum steht in der Sprache Ihrer Uhr, die Sekunden neben der Zeit und die Batterie oben.

## Ihre Daten

- Zwei Werte: der Countdown, Herzfrequenz, das Wetter, Schritte, Body Battery, Schlafwert und mehr, aus zwanzig Quellen
- Ein Zielbalken für Schritte, Etagen, Intensitätsminuten, Body Battery, Batterie oder Stress
- Vier Themen, Gold, Red, Jade und Blossom, oder das Bild aus für ein schlichtes schwarzes Zifferblatt
- 12 oder 24 Stunden, °C oder °F

## So installieren Sie es

Öffnen Sie auf dem Smartphone die App Connect IQ Store mit Ihrer Uhr ausgewählt, suchen Sie nach Varfest oder öffnen Sie es von seiner Seite hier, und wählen Sie Installieren. [[install-garmin-watch-face|Ein Zifferblatt installieren]] erklärt jeden Schritt.

## Mehr festliche Zifferblätter

Die [[christmas|Weihnachts-Zifferblätter]] zählen bis Weihnachten, und [[garmin-new-year-countdown-watch-face|die Zifferblätter mit Countdown bis Neujahr]] bis Mitternacht am 31. Dezember.
""",
    },
]
