"""The guides, in English: build.py's guide_page() makes each its own page,
/guides/<slug>/, and guides_index() lists them at /guides/. Each answers a
question people put to a search engine, and shows the faces that answer it.

A guide is {"slug", "date", "title", "h1", "description", "text"} and may
have "updated": the slug is the same in every language; the title is the
page's <title>, the words a search matches first; the description its
meta description and the line under the heading. The text's syntax is
build.py's blocks(): "## " a heading, lines all "- " a list, all "1. " a
numbered one, [[cards:a,b,c]] a row of cards, [[slug]] or [[slug|words]]
a link."""

GUIDES = [
    {
        "slug": "install-garmin-watch-face",
        "date": "2026-12-07",
        "title": "How to Install a Watch Face on a Garmin Watch · Glean",
        "h1": "How to install a watch face on a Garmin watch",
        "description": "Install a Connect IQ watch face from your phone in a minute, switch between faces on the "
                       "watch, change a face's settings and remove one you no longer use.",
        "text": """
Every Garmin watch that runs Connect IQ can wear a face made by someone other than Garmin: fēnix, epix, Forerunner, Venu, vívoactive, Instinct, Enduro, MARQ and more. You install one from your phone, through Garmin's Connect IQ Store app, and the watch keeps it from then on.

## Install a face from your phone

1. Install the Connect IQ Store app on your phone, from the App Store or Google Play, and sign in with your Garmin account: the same one Garmin Connect uses.
2. Check that your watch is the device selected at the top of the app. If you have more than one Garmin, the store shows only the faces that run on the one selected.
3. Find the face, by its name in the store's search or from its page here: every face's page has a button that opens it in the store.
4. Choose Install. A paid face asks you to pay first, once, through Garmin.
5. Keep the watch near the phone while it syncs. The face appears on the watch when the download finishes.

## Switch faces on the watch

From the watch face, hold the Menu button and choose Watch Face; on a touch-screen Venu or vívoactive you can also touch and hold the face itself. Scroll through the faces you have installed and select one to wear it. Garmin's own faces stay in the list, so you can always go back.

## Change what a face shows

A face's settings are changed on the phone, not on the watch. In the Connect IQ Store app, open your watch's installed watch faces, choose the face, then Settings. Save, and the watch takes the change at its next sync. [[customize-garmin-watch-face|Changing what your watch face shows]] goes through what you can choose.

## Remove a face

In the same list of installed watch faces in the app, choose the face and delete it. A watch has room for a limited number of faces and apps, so it is worth removing the ones you no longer wear. A face you paid for can be installed again at any time, without paying twice.

## Try before you pay

[[siffra]], [[kol]], [[gitter]], [[flyg]] and [[glob]] each have a free trial edition on the store: install it as any other face and the whole face runs for two days before you decide. To keep it, buy the face in the store, or an [[unlock|unlock code]] here.

[[cards:siffra,kol,glob]]

## When something shows --

A face shows -- where it has nothing true to show yet: the weather until the watch has received a forecast through Garmin Connect on your phone, sunrise and sunset until the watch knows where you are. The [[help|help page]] explains each case.
""",
    },
    {
        "slug": "customize-garmin-watch-face",
        "date": "2026-12-07",
        "title": "How to Change What Your Garmin Watch Face Shows · Glean",
        "h1": "How to change what your Garmin watch face shows",
        "description": "Choose the readings, colours and clock of a Connect IQ watch face: heart rate, Body "
                       "Battery, the weather, sunrise, 12 or 24 hours, and the settings worth knowing.",
        "text": """
Most Connect IQ watch faces leave the choices to you: which readings sit where, which colours, whether the seconds show. Garmin keeps those choices on your phone, so the watch face itself stays simple.

## Where the settings are

1. Open the Connect IQ Store app on your phone, with your watch selected at the top.
2. Open your watch's installed watch faces and choose the face.
3. Choose Settings, change what you like and save.
4. Keep the watch near the phone: it takes the change at its next sync.

## What you can choose

On a Glean face, every slot that shows a reading can take any of up to twenty sources, or be left empty:

- Heart rate, steps, calories, distance, floors and intensity minutes
- Body Battery, stress, respiration and Pulse Ox
- The weather and the day's high and low, sunrise and sunset
- Barometric pressure and elevation
- Recovery time, and on newer watches VO2 max and sleep score
- Notifications and the watch's battery

Gauges, rings and arcs take a source that has a goal or a full scale: steps, Body Battery, stress, floors, intensity minutes or battery.

## Colours, the clock and the seconds

Most faces have themes or colourways to choose from. The paid faces that write the time in figures follow your watch's 12 or 24-hour setting, or keep the one you choose; the paid faces show temperatures in °C or °F as the watch is set, or as you choose; and every paid face has a Seconds setting, on by default.

## Hold a reading to open it

On a touch-screen watch with current firmware, touch and hold a reading on a paid Glean face: the watch opens its own glance for that reading, the one you would reach by scrolling, with the full detail. Hold the date to open your calendar.

## Faces with the most to choose

[[datum]] has six readings and two bezel gauges; [[lage]] six that each tell you whether you are on track, over a chart of the last hours; [[knut]] six with two goal gauges; and [[ruta]] five, on bold colour tiles. All of [[data|our data faces]] work the same way.

[[cards:datum,lage,ruta]]
""",
    },
    {
        "slug": "garmin-instinct-watch-faces",
        "date": "2026-12-07",
        "title": "Watch Faces for the Garmin Instinct 3, Instinct E and Instinct 2 · Glean",
        "h1": "Watch faces for the Garmin Instinct",
        "description": "Connect IQ watch faces made for the black-and-white Instinct screen and its round "
                       "window: which run on the Instinct 3 Solar, Instinct E and Instinct 2, and how to try them free.",
        "text": """
The Instinct's screen is like no other Garmin's: black and white, cut into a semi-octagon, with a small round window at the top right. A face made for round colour screens does not fit it, which is why so few Connect IQ faces run on an Instinct at all. [[kol]], [[gitter]] and [[flyg]] were drawn for it: each lays its dial out around the window and uses it, and each has a light-on-black and a dark-on-light version.

[[cards:kol,gitter,flyg]]

## Kol: a big time and your data

[[kol]] is a tactical face: a band of carbon twill, the time as large as the panel allows with its seconds, a steps bar and three readings with their captions. The round window holds your heart rate on a ring, with the date and a Body Battery bar beside it.

## Gitter: a Swiss grid

[[gitter]] sets the hours over the minutes in a very heavy grotesque, the minutes reversed out of a black block and the seconds out of the round window, with three readings in the grid's cells.

## Flyg: a pilot's altimeter

[[flyg]] puts an aircraft altimeter beside the window, with broad pointers for the hours and minutes, and makes the window its altitude drum: your elevation, read as a pilot would.

## Which Instincts

- Instinct 3 Solar 45 mm and 50 mm, Instinct E 40 mm and 45 mm: Garmin's store sells all three faces, and their free trial editions.
- Instinct 2, Instinct 2S, Instinct 2X Solar and the Descent G1: Garmin sells no paid faces for these, so the free trial edition is the way in. Install it from the store, and when its two days are over, an [[unlock|unlock code]] from this site keeps it on your watch for good.

The Instinct Crossover, whose real hands sweep across the screen, and the colour Instinct 3 AMOLED are not on the list yet.

## Every round watch too

All three faces also run on round Garmin watches in colour, from the fēnix and Forerunner to the Venu, so the face can follow you to your next watch. The [[instinct|Instinct page]] shows them together, and [[install-garmin-watch-face|how to install a watch face]] goes through the steps.
""",
    },
    {
        "slug": "garmin-fenix-8-watch-faces",
        "date": "2026-12-07",
        "title": "Watch Faces for the Garmin fēnix 8: AMOLED, Solar and Pro · Glean",
        "h1": "Watch faces for the Garmin fēnix 8",
        "description": "Connect IQ watch faces for every fēnix 8: what suits the AMOLED, the Solar's "
                       "memory-in-pixel screen and the Pro, and what a face can do on it that older watches cannot.",
        "text": """
Every Glean face runs on every fēnix 8: the AMOLED in 43, 47 and 51 mm, the Solar in 47 and 51 mm, and the fēnix 8 Pro, MicroLED included, with the tactix 8 and quatix 8 that share their screens. Which face suits yours depends first on the screen.

## On the AMOLED

The AMOLED shows deep blacks and the full range of colour, so faces built on a picture look their best on it: [[norrsken]]'s aurora, [[gren]]'s glowing fractal tree, [[julnatt]]'s Christmas tree in a snowy square. When the watch rests, always-on leaves the picture out and keeps a sparse, dim version of the dial, so the screen spends little.

[[cards:norrsken,gren,julnatt]]

## On the Solar

The Solar's memory-in-pixel screen is always on and reads best in bright sun, with 64 colours. Faces of large figures and clear contrast suit it: [[klar]] draws a dark time on a bright ground there, [[stor]] has a Paper theme, and [[siffra]] stacks the hours over the minutes as large as the screen allows. On this screen the seconds keep ticking while the watch rests.

[[cards:klar,stor,siffra]]

## What the fēnix 8 adds

- Touch: hold a reading on a paid Glean face and the watch opens its own glance for it; hold the date for your calendar.
- VO2 max and sleep score, readings that older watches cannot give a face.
- The memory to carry a generated picture behind the dial, which is why our picture faces run on newer watches only.

## Data for the trail

A fēnix is a watch for long days out, and a data face puts what you check on one screen: [[karta]] lays seven readings over a dark topographic map, [[knut]] six with two goal gauges, and [[lage]] six that each tell you whether you are ahead or behind, with a chart of the last hours. [[flyg]] reads your elevation as a pilot's altimeter.

[[cards:karta,knut,lage]]

Every face's page lists the watches it runs on, and [[install-garmin-watch-face|how to install a watch face]] goes through the steps.
""",
    },
    {
        "slug": "body-battery-watch-face",
        "date": "2026-12-07",
        "title": "Garmin Watch Faces That Show Body Battery · Glean",
        "h1": "Garmin watch faces that show Body Battery",
        "description": "Watch faces that show your Body Battery: as a number, a gauge, a chart of the last hours, "
                       "or a picture that changes with it, from falling leaves to an ebbing tide.",
        "text": """
Body Battery is Garmin's estimate of the energy you have in reserve, from 0 to 100: it charges while you sleep and rest, and drains with activity and stress. Garmin's own faces tuck it into a small slot, if at all. These faces put it where you see it at a glance.

## A picture that is your Body Battery

On these faces the picture itself tells you how much you have left:

- [[lov]]: rested, all eighteen leaves are on the bough in red, orange and gold; as the day spends your energy they fall and drift to the hill below.
- [[blom]]: every cherry blossom is open after a good night, and they close one by one.
- [[eng]]: a lavender field in flower to the horizon, going back to bud.
- [[hav]]: the tide is up at the foot of the dune in the morning and draws back through the day.
- [[fjaril]]: a stained-glass butterfly whose panes go dark from the wing tips down. It is free.

[[cards:lov,hav,fjaril]]

## A chart of the last hours

[[kurva]] charts Body Battery beside heart rate, stress, pressure or elevation, up to twelve hours back, with the high and the low of the span. [[lage]] draws a chart of the last 4, 12 or 24 hours under the time, and [[logg]] gives it a line of its own with a ten-cell bar.

## A gauge or a ring

[[kol]] starts with Body Battery on one of its two arcs round the rim, [[datum]] can put it on a bezel gauge, and [[ringar]] on one of its three goal rings.

[[cards:kurva,kol,ringar]]

## Any slot, on any face

On every Glean face with readings, any slot can show Body Battery: choose it in the face's settings in the Connect IQ Store app. [[customize-garmin-watch-face|Changing what your watch face shows]] goes through it. A face shows it on any watch that measures Body Battery.
""",
    },
]
