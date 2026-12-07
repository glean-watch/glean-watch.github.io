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
    {
        "slug": "garmin-forerunner-watch-faces",
        "date": "2026-12-07",
        "title": "Zifferblätter für die Garmin Forerunner 265, 965, 570 und 970 · Glean",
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
]
