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
]
