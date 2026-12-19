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

## When a face will not install

A face that stays queued, or never appears in the list on the watch, has not reached it yet: [[garmin-watch-face-not-showing|a face that will not install or show]] goes through the fixes.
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
    {
        "slug": "garmin-forerunner-watch-faces",
        "date": "2026-12-07",
        "title": "Watch Faces for the Garmin Forerunner 255, 265, 955 and Every Model · Glean",
        "updated": "2026-12-11",
        "h1": "Watch faces for the Garmin Forerunner",
        "description": "Connect IQ watch faces for every Forerunner: what suits the AMOLED 165, 265, 570, 965 and "
                       "970, the 255 and 955 in bright sun, and which faces run on the older 245 and 945.",
        "text": """
A Forerunner is a watch for training, and its face is what you look at between runs: the time, your recovery, how much energy the day has left. Every Glean face runs on the Forerunner 70, 165, 170, 255, 265, 570, 955, 965 and 970, in every size and Music edition. Which face suits yours depends first on its screen.

## On the AMOLED Forerunners

The Forerunner 70, 165, 170, 265, 570, 965 and 970 have AMOLED screens: deep blacks and the full range of colour, so faces built on a picture look their best on them. [[norrsken]] puts the time over the northern lights, [[gren]] beside a fractal tree of ember light, [[dyning]] beside a breaking wave. When the watch rests, always-on leaves the picture out and keeps a sparse, dim version of the dial.

[[cards:norrsken,gren,dyning]]

## On the 255 and 955

The Forerunner 255 and 955 have a memory-in-pixel screen: always on, best in bright sun, with 64 colours. Faces of large figures and clear contrast suit it: [[klar]] draws a dark time on a bright ground there, [[stor]] has a Paper theme, and [[tavla]] puts four readings in big type under the time. On this screen the seconds keep ticking while the watch rests.

[[cards:klar,stor,tavla]]

## Data for training days

A data face puts what a runner checks on one screen. [[lage]] gives fourteen readings around a big time, each telling you whether you are ahead of your pace or behind it. [[kurva]] charts the last hours of your heart rate, Body Battery and stress. [[ruta]] sets each reading on a bold colour tile, readable at arm's length. On any of them, a slot can show your recovery time, and on newer Forerunners your VO2 max and sleep score.

[[cards:lage,kurva,ruta]]

## What the newer Forerunners add

- Touch: on a Forerunner with a touch screen, hold a reading on a paid Glean face and the watch opens its own glance for it; hold the date for your calendar.
- VO2 max and sleep score, readings that older watches cannot give a face.
- The memory to carry a generated picture behind the dial, which is why our picture faces need a newer watch.

## The Forerunner 245, 645, 745 and 945

Garmin sells no paid faces for these, so our paid faces are not on their store. The free ones are: [[vila]], [[sida]], [[fjaril]] and [[lykt]]. So are the free trial editions of [[siffra]], [[kol]], [[gitter]] and [[flyg]]: install one from the store, and when its two days are over, an [[unlock|unlock code]] from this site keeps it on your watch for good.

[[cards:siffra,kol,vila]]

Every face's page lists the watches it runs on, and [[install-garmin-watch-face|how to install a watch face]] goes through the steps.
""",
    },
    {
        "slug": "garmin-weather-watch-face",
        "date": "2026-12-07",
        "title": "Garmin Watch Faces With the Weather and Forecast · Glean",
        "h1": "Garmin watch faces with the weather",
        "description": "Watch faces that show the weather: the temperature, the day's high and low, a forecast "
                       "drawn as a landscape, sunrise and sunset, and why a face sometimes shows --.",
        "text": """
A Garmin watch gets its weather from your phone: Garmin Connect fetches the forecast for where you are and passes it to the watch when they sync. A watch face can show any of it, from the temperature now to the next twelve hours.

## The forecast as a picture

In [[prognos]] the landscape is the forecast: a hill whose ridge is the temperature for the next twelve hours, the warmest hour highest, with streaks of rain over the hours likely to be wet and the temperature three, six and nine hours ahead under it. [[dygn]] draws your day as a 24-hour ring lit from sunrise to sunset, under a sky the colour of the hour, with the weather and the day's high and low. [[karta]] gives eight readings over a dark topographic map, the weather among them.

[[cards:prognos,dygn,karta]]

## The weather in its own place

Some faces keep a place for the weather beside the time. [[klar]] shows it at the foot of its huge stacked time, beside the date; [[tavla]] starts with it on one of its four big tiles; [[dag]] shows it under the day of the week.

[[cards:klar,tavla,dag]]

## In any slot

On every Glean face with readings, a slot can show:

- The weather: the temperature now, with an icon for the sky
- The day's forecast high and low, as 19°/9°
- The next sunrise or sunset

Choose them in the face's settings; [[customize-garmin-watch-face|changing what your watch face shows]] goes through it. Temperatures follow your watch's unit, and the paid faces let you choose °C or °F for the face alone.

## A sky that follows the sun

On [[fjell]], [[hav]], [[eng]], [[blom]] and [[lov]] the sky itself tells the time of day: it moves from dawn through day and dusk to night with where the sun really is, worked out from your location.

[[cards:fjell,hav,eng]]

## When the weather shows --

A face shows -- where it has nothing true to show, never a guess. The weather appears once the watch has received a forecast: keep the phone connected and Garmin Connect running, and check that the watch's own weather glance shows it. Sunrise and sunset need to know where you are, from the weather's location or your last activity with GPS. The [[help|help page]] explains each case.
""",
    },
    {
        "slug": "garmin-moon-phase-watch-face",
        "date": "2026-12-07",
        "title": "Garmin Watch Faces With the Moon Phase · Glean",
        "h1": "Garmin watch faces with the moon phase",
        "description": "Watch faces that show the moon in tonight's real phase, worked out on the watch: in a "
                       "window at six, beside the date, over a graveyard, a pumpkin patch or the sea.",
        "text": """
Few watch faces show the moon as it really is tonight. These do: each works out the phase on the watch, from the date alone, and draws the moon from a thin sliver through full and back. It needs no phone and no connection, so it is right on the trail and at sea.

## In a window

[[natt]] is a gothic analog dial: bone-white hands over a dark plate, and at six a half-round window onto the night sky, with the moon in its real phase. [[stjarna]] lights your zodiac constellation in real stars with your Body Battery, and puts the moon beside the date; always-on keeps the moon's lit edge.

[[cards:natt,stjarna,raket]]

[[raket]] flies a rocket round the dial from the Earth to the moon as you walk, and lands it beside the moon, in tonight's phase, when your step goal is met.

## In a landscape

- [[hav]]: after dark the sky turns to Måne, the moon over the water in its real phase with its path of light on the sea.
- [[dimma]]: a graveyard on a hill under the moon, its fog lifting as your Body Battery fills. It is free.
- [[pumpa]]: a pumpkin patch under a harvest moon, whose jack-o'-lanterns light as you walk. It is free too.

[[cards:hav,dimma,pumpa]]

## Why the moon

A full moon lights a night run or a late walk home; a new moon makes the darkest sky for the stars. Anglers, photographers and gardeners plan by it, and some people simply like to know. Every face's page lists the watches it runs on, and [[install-garmin-watch-face|how to install a watch face]] goes through the steps.
""",
    },
    {
        "slug": "easy-to-read-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Easy-to-Read Garmin Watch Faces: Big Numbers, No Glasses · Glean",
        "h1": "Easy-to-read Garmin watch faces",
        "description": "Watch faces you can read without your glasses, in bright sun or half asleep: big figures, "
                       "high contrast, light themes, and a day clock that says what day it is.",
        "text": """
A watch screen is small, and many faces fill it with small type. These are made to be read at arm's length, at a glance, without your glasses: big figures, plain shapes and strong contrast, and nothing on the dial that you do not need.

## The biggest figures

[[stor]] sets the hours over the minutes, each nearly a third of the screen's height: you can read it across a room. [[klar]] stacks them too, twice as tall as one line allows, with a reading either side. [[siffra]] makes the figures as big as the round screen holds, with a gauge down each side, and has a free trial edition.

[[cards:stor,klar,siffra]]

## Big figures and your data

[[tavla]] puts the time on one line in road-sign figures and four readings in big type on tiles under it, with your day's goal round the rim. [[rad]] keeps the same figures with two readings in rounded chips. [[ruta]] gives every reading a bold colour tile, each number as large as its tile allows.

[[cards:tavla,rad,ruta]]

## Analog, without glasses

[[visare]] has twelve big numerals round the dial and two hands you cannot mix up: a short, broad white hour hand and a long minute hand in colour. Where a hand crosses a reading it opens to an outline, so nothing is hidden.

## A day clock

[[dag]] tells you what day it is: WEDNESDAY in full across the screen, and under it MORNING, AFTERNOON, EVENING or NIGHT, with the time and the date. It is made for anyone who likes to know the day at a glance, and for anyone setting up a watch for a parent or a grandparent.

[[cards:visare,dag]]

## Light or dark

Tavla, Rad, Stor, Visare and Dag each have a Paper theme: dark figures on a light ground, for anyone who reads better that way. On a memory-in-pixel screen, such as a fēnix Solar, a Forerunner 255 or an Instinct, a light ground reads best in bright sun. On an AMOLED screen, light figures on black read best at night.

## Make any face easier

Fewer things read faster. In any face's settings, switch off the readings you do not need, hide the seconds and choose 12 or 24 hours; [[customize-garmin-watch-face|changing what your watch face shows]] goes through it. The [[big-numbers|big numbers page]] shows every face with big figures.
""",
    },
    {
        "slug": "garmin-watch-face-battery-life",
        "date": "2026-12-07",
        "title": "Do Watch Faces Drain a Garmin's Battery? Always-On and Battery Life · Glean",
        "h1": "Watch faces and your Garmin's battery",
        "description": "What a Connect IQ watch face costs in battery, what always-on display costs on an AMOLED "
                       "Garmin, and the settings that make your watch last longer.",
        "text": """
A face from the Connect IQ Store runs on your watch as Garmin's own faces do: it is drawn once a minute and sleeps in between. What decides your battery is mostly the screen and the sensors, not the face. But on an AMOLED watch one setting matters more than any other, and a face can make it cheaper.

## On an AMOLED watch, always-on is the big one

A Venu, a vívoactive 5 or 6, a Forerunner 165, 265, 570, 965 or 970, a fēnix 8 AMOLED or an epix lights each pixel of its screen itself. With always-on display, it keeps lighting some of them all day and all night, and Garmin's own battery figures for these watches drop sharply with it on. You switch it in the watch's display settings. With it off, the screen wakes when you raise your wrist and goes dark again when you lower it.

## What a face draws while the watch rests

If you keep always-on, the face decides how much of the screen stays lit. Every Glean face draws a separate always-on dial for it, designed rather than dimmed: the picture left out, the time in a light weight, a few marks. Every one lights less than a tenth of the screen's pixels, and many far fewer: [[atelier]] keeps its hands and four indices in outline at 1%, [[artefact]] its numerals as thin wire at 1%, [[fjell]] its skyline and the time at 3%, [[klar]] its stacked time at 4%.

[[cards:atelier,artefact,klar]]

## Dark faces on AMOLED

On an AMOLED screen a black pixel is switched off, so a dark face spends less than a light one even while the screen is awake. Keep the light themes, such as our Paper themes, for memory-in-pixel screens and bright sun, and choose a dark theme on an AMOLED watch.

## On a memory-in-pixel watch

A fēnix Solar, a Forerunner 255 or 955, an Instinct or an Enduro has a screen that is always on and costs almost nothing to show, so always-on is no question there. A face that shows seconds wakes every second to redraw a small box: Garmin gives it a strict power budget for that and stops the seconds if a face goes over it. Turn the seconds off in a face's settings to save even that.

## What else a face reads

Glean faces read what the watch already has: the weather at most once a minute, charts from the watch's own history a little at a time. None of them asks for your position, so none of them turns on GPS.

## The settings that save most

- On AMOLED: always-on off, or kept on with a face whose always-on dial is sparse.
- On AMOLED: a dark theme.
- Seconds off, on any screen.
- A lower screen brightness, in the watch's own settings.
- Pulse Ox all day, in the watch's health settings, costs more than any face: switch it to during sleep, or off.

[[customize-garmin-watch-face|Changing what your watch face shows]] goes through a face's settings.
""",
    },
    {
        "slug": "garmin-watch-face-icons-explained",
        "date": "2026-12-11",
        "title": "Garmin Watch Face Icons and Symbols Explained · Glean",
        "h1": "Garmin watch face icons and symbols explained",
        "description": "What the small pictures on a Garmin watch face mean: heart, footprints, flame, lightning "
                       "bolt, stairs, the phone, bell and moon symbols, and why a reading shows --.",
        "text": """
A watch face has room for a number, not for the word that says what it is. So faces label each reading with a small picture instead: a heart for heart rate, footprints for steps. Most faces, Garmin's own among them, use pictures of the same kind for the same things, though each face draws them its own way. Here is what they mean, as our faces draw them.

## The readings

- A heart: your heart rate now, in beats per minute.
- Footprints: steps today.
- A flame: calories burned today.
- A winding route: distance today, in kilometres or miles as your watch is set.
- Stairs: floors climbed today.
- A stopwatch: intensity minutes this week, the minutes of moderate or vigorous activity Garmin counts toward a weekly goal.
- A lightning bolt: Body Battery, Garmin's estimate of your energy in reserve, from 0 to 100.
- A head with a cog: stress, from 0 to 100; under 25 is rest.
- Mountains: elevation, in metres or feet.
- A dial: barometric pressure.
- Lungs: respiration, your breaths per minute.
- A drop marked O2: Pulse Ox, the oxygen in your blood.
- An hourglass: recovery time, the hours until you are ready for hard training again.
- A heart with bands across it: VO2 max, Garmin's measure of your fitness.
- A crescent moon: sleep score, last night out of 100.

## The weather and the sun

- A sun, clouds, rain, snow, a storm or fog: the weather now, with the temperature beside it.
- A thermometer: the day's forecast high and low, written as 19°/9°.
- A sun on the horizon: the next sunrise, with its rays, or the next sunset, a half sun sinking below the line.

## The symbols at the top

Some symbols are not readings but the watch's state, and a well-made face shows them only when they have something to say:

- A battery: the watch's charge, its fill and often a percentage.
- A crossed-out Bluetooth symbol, or a phone: your phone is not connected, so no notifications or weather are coming in.
- A bell, often with a number: notifications waiting.
- A circle with a bar, or on many faces a crescent moon: do not disturb is on.
- An alarm clock: an alarm is set.

On our faces a moon always means sleep score and do not disturb is always the circle with a bar, so the two are never confused.

## Short words instead of pictures

A few faces label their readings with short words, as a terminal or an instrument would: HR for heart rate, STP steps, CAL calories, FLR floors, BOD Body Battery, STR stress, ELV elevation, PRS pressure, TMP the temperature, SUN sunrise or sunset, REC recovery, SLP sleep score. [[logg]] reads like a terminal; [[blackline]] marks each of its six fields with its icon over a stencil readout.

[[cards:datum,blackline,matare]]

## When a reading shows --

Two dashes mean the face has nothing true to show yet, and will not guess: the weather until the watch has a forecast from your phone, sunrise and sunset until it knows where you are, VO2 max until you have run or walked outdoors enough for Garmin to work it out. The [[help|help page]] explains each case.

## Choose what each place shows

On every Glean face with readings, each place can show any of up to twenty readings, or be left empty, and its picture follows what you choose: [[customize-garmin-watch-face|changing what your watch face shows]] goes through it. Your watch's own manual lists the status icons of Garmin's own faces.
""",
    },
    {
        "slug": "garmin-fenix-9-watch-faces",
        "date": "2026-12-11",
        "title": "Watch Faces for the Garmin fēnix 9, fēnix 9 Pro and Pro Solar · Glean",
        "h1": "Watch faces for the Garmin fēnix 9",
        "description": "Connect IQ watch faces for every fēnix 9: the AMOLED in 43, 47 and 51 mm, the Pro and "
                       "its 51 mm screen, the Pro Solar's memory-in-pixel screen, and how to change the face.",
        "text": """
Every Glean face runs on every fēnix 9: the fēnix 9 in 43, 47 and 51 mm, the fēnix 9 Pro in 43, 47 and 51 mm, and the fēnix 9 Pro Solar in 47 and 51 mm. There are four screens among them, and every face is drawn for each one, its type and its numerals made for that size rather than stretched from another.

## Which screen your fēnix 9 has

- fēnix 9 and fēnix 9 Pro, 43 mm: AMOLED, 416 by 416 pixels.
- fēnix 9 47 and 51 mm, and fēnix 9 Pro 47 mm: AMOLED, 454 by 454.
- fēnix 9 Pro 51 mm: AMOLED, 466 by 466, the largest screen of any watch our faces run on.
- fēnix 9 Pro Solar 47 and 51 mm: memory-in-pixel, 260 and 280 pixels, always on and best in bright sun.

## Change the face on a fēnix 9

1. Install the face from the Connect IQ Store app on your phone, with your fēnix 9 selected at the top: [[install-garmin-watch-face|how to install a watch face]] goes through it.
2. On the watch, from the watch face, hold the MENU button (the middle one on the left) and choose Watch Face.
3. Scroll to the face and select it. Its settings are on the phone, in the Connect IQ Store app.

## On the AMOLED

Faces built on a picture are at their best on the AMOLED's deep blacks: [[norrsken]]'s aurora over snowy mountains, [[gren]]'s fractal tree of ember light, [[dyning]]'s breaking wave. When the watch rests, always-on leaves the picture out and keeps a sparse dial lit, which matters on a watch you wear for days in the hills: [[garmin-watch-face-battery-life|what a face costs in battery]] explains it.

[[cards:norrsken,gren,dyning]]

## On the Pro Solar

The Pro Solar's memory-in-pixel screen shows 64 colours and needs light rather than spends it. Faces of large figures and strong contrast read best on it: [[klar]], [[stor]] with its Paper theme, and [[kol]], a tactical panel on woven carbon. Here the seconds keep ticking with your wrist down.

[[cards:klar,stor,kol]]

## Data for long days out

A fēnix is for days in the mountains, and a data face puts what you check on one screen. [[karta]] lays your readings and a rim gauge over a dark topographic map; [[lage]] gives every reading a verdict, ahead or behind; [[blackline]] runs a live heading tape across the top, a compass on the face itself; and [[flyg]] reads your elevation as a pilot's altimeter.

[[cards:karta,lage,blackline]]

## What the fēnix 9 adds

- Touch: hold a reading on a paid Glean face and the watch opens its own glance for it; hold the date for your calendar.
- VO2 max and sleep score as readings, beside heart rate, Body Battery, stress and the rest: [[garmin-watch-face-icons-explained|what each icon means]].
- The memory to carry a generated picture behind the dial.

Coming from a fēnix 8? [[garmin-fenix-8-watch-faces|Watch faces for the fēnix 8]] shows what suits it; a face you bought runs on your new watch too, without paying twice.
""",
    },
    {
        "slug": "garmin-venu-watch-faces",
        "date": "2026-12-11",
        "title": "Watch Faces for the Garmin Venu 4, Venu 3 and Venu 2 · Glean",
        "h1": "Watch faces for the Garmin Venu",
        "description": "Connect IQ watch faces for the Venu 4, Venu 3, 3S, Venu 2, 2S and 2 Plus: how to change "
                       "the face, which faces suit the AMOLED screen, and what always-on display costs.",
        "text": """
The Venu is Garmin's everyday smartwatch, with a bright AMOLED screen that shows a face at its best. Every Glean face runs on the Venu 4 in 41 and 45 mm, the Venu 3 and 3S, and the Venu 2, 2S and 2 Plus, each drawn for its own screen size.

## Change the face on a Venu

1. Install the face from the Connect IQ Store app on your phone, with your Venu selected at the top: [[install-garmin-watch-face|how to install a watch face]] goes through it.
2. On the watch, touch and hold the watch face, or open the watch's settings and choose Watch Face.
3. Swipe to the face and select it. Its settings are on the phone, in the Connect IQ Store app.

## Faces made for the AMOLED

A Venu's screen shows deep blacks and the full range of colour. [[norrsken]] puts big figures over the northern lights; [[blom]] a cherry branch whose blossoms are your Body Battery, under a sky that follows the sun; [[glimt]] a soft greeting in a blue, violet and rose gradient.

[[cards:norrsken,blom,glimt]]

## Elegant faces for the smaller Venu

On the 41 mm Venu 4, the Venu 3S and the Venu 2S, a face with fine detail reads like jewellery. [[parla]] has a mother-of-pearl dial with rose-gold hands and cut stones at the hours; [[krans]] a wreath of roses that opens a flower for every twelfth of your step goal; [[stjarna]] your zodiac constellation in real stars, with the moon in its real phase.

[[cards:parla,krans,stjarna]]

## Always-on on a Venu

With always-on display, a Venu keeps part of its screen lit while you are not looking, and its battery runs down noticeably faster. Every Glean face draws its own sparse always-on dial, lighting under a tenth of the screen's pixels, and leaves its picture out. Switch always-on off and the face wakes when you raise your wrist. [[garmin-watch-face-battery-life|Watch faces and your Garmin's battery]] goes through it.

## Touch and hold

On a Venu 3 or 4, touch and hold a reading on a paid Glean face and the watch opens its own glance for it, with the full detail; hold the date to open your calendar. The Venu 3 and 4 also give a face your sleep score and VO2 max.

## Which Venus

The original Venu runs only the free faces and the free trial editions, as Garmin sells no paid faces for it. The Venu Sq and the Venu X1 have rectangular screens, and our faces are drawn for round ones.

When something does not show as it should, [[garmin-watch-face-not-showing|a face that will not install or show]] has the fixes.
""",
    },
    {
        "slug": "garmin-vivoactive-watch-faces",
        "date": "2026-12-11",
        "title": "Watch Faces for the Garmin vívoactive 6 and vívoactive 5 · Glean",
        "h1": "Watch faces for the Garmin vívoactive",
        "description": "Connect IQ watch faces for the vívoactive 6 and vívoactive 5: how to change the face, "
                       "faces that suit the bright AMOLED screen, and which work on the vívoactive 4.",
        "text": """
The vívoactive 5 and 6 share one screen: a bright, round AMOLED of 390 by 390 pixels, with touch and two buttons. Every Glean face runs on both, drawn for that screen.

## Change the face on a vívoactive 5 or 6

1. Install the face from the Connect IQ Store app on your phone, with your vívoactive selected at the top: [[install-garmin-watch-face|how to install a watch face]] goes through it.
2. On the watch, touch and hold the watch face, or open the watch's settings and choose Watch Face.
3. Swipe to the face and select it. Its settings are on the phone, in the Connect IQ Store app.

If the face will not change, or the new face is not in the list, the install has usually not reached the watch yet: [[garmin-watch-face-not-showing|a face that will not install or show]] has the fixes.

## Faces for the bright screen

The vívoactive's AMOLED makes colour glow. [[lov]] is a maple bough whose autumn leaves are your Body Battery, falling as the day spends your energy; [[raket]] flies a rocket round the dial to the moon as you walk; [[kompis]] keeps a little pet whose mood follows your Body Battery.

[[cards:lov,raket,kompis]]

## For every day and every workout

A vívoactive is worn for everything, and these faces give you the day at a glance: [[ringar]] puts three goal rings round a large, calm time; [[ruta]] sets your readings on bold colour tiles, readable at arm's length; [[vecka]] draws your week as seven bars against your goal.

[[cards:ringar,ruta,vecka]]

## Touch and hold

Touch and hold a reading on a paid Glean face and the watch opens its own glance for it, with the full detail; hold the date for your calendar.

## Battery

On an AMOLED vívoactive, always-on display is what decides your battery, more than any face. Every Glean face draws its own sparse always-on dial; with always-on off, the face wakes when you raise your wrist. [[garmin-watch-face-battery-life|Watch faces and your Garmin's battery]] explains it.

## The vívoactive 4, 4S and 3 Music

Garmin sells no paid faces for these, so our paid faces are not on their store. The free faces are, [[vila]], [[sida]], [[fjaril]] and [[lykt]], and so are the free trial editions of [[siffra]], [[kol]], [[gitter]] and [[flyg]]: when a trial's two days are over, an [[unlock|unlock code]] from this site keeps it.
""",
    },
    {
        "slug": "garmin-forerunner-165-watch-faces",
        "date": "2026-12-11",
        "title": "Watch Faces for the Garmin Forerunner 165, 170 and 70 · Glean",
        "h1": "Watch faces for the Garmin Forerunner 165",
        "description": "Connect IQ watch faces for the Forerunner 165 and 165 Music, and the 170 and 70 that "
                       "share its screen: how to change the face and which suit a runner's AMOLED watch.",
        "text": """
The Forerunner 165 brought an AMOLED screen to Garmin's most affordable running watch: 390 by 390 pixels, bright and sharp. The Forerunner 170 and 70 have the same screen, and every Glean face runs on all three, Music editions included, drawn for that size.

## Change the face on a Forerunner 165

1. Install the face from the Connect IQ Store app on your phone, with your Forerunner selected at the top: [[install-garmin-watch-face|how to install a watch face]] goes through it.
2. On the watch, from the watch face, hold the UP button (it also says MENU) and choose Watch Face.
3. Scroll to the face and select it. Its settings are on the phone, in the Connect IQ Store app.

## Big and clear between runs

On a watch this size, a face that reads at a glance mid-stride is worth a lot. [[tavla]] puts the time in road-sign figures with four readings in big type under it; [[siffra]] makes the figures as big as the round screen holds, and has a free trial edition; [[klar]] stacks the hours over the minutes.

[[cards:tavla,siffra,klar]]

## Training data on the face

Set a slot to recovery time and you see when you are ready for hard training again; heart rate, Body Battery and stress show how the day is going. [[lage]] gives every reading a verdict, ahead or behind; [[kurva]] charts the last hours of heart rate, Body Battery and stress; [[vecka]] draws your week as seven bars against your goal. [[garmin-running-watch-face|Watch faces for runners]] has more.

[[cards:lage,kurva,vecka]]

## A picture on the AMOLED

The 165's screen does colour justice too: [[norrsken]]'s northern lights, [[gren]]'s fractal tree of ember light, [[kust]]'s neon sunset over the sea.

[[cards:norrsken,gren,kust]]

## Touch and battery

The Forerunner 165 has a touch screen: hold a reading on a paid Glean face and the watch opens its own glance for it, and hold the date for your calendar. With always-on display the battery runs down faster; every Glean face draws its own sparse always-on dial, and [[garmin-watch-face-battery-life|watch faces and your Garmin's battery]] explains the choice.

The [[garmin-forerunner-watch-faces|Forerunner guide]] covers every other Forerunner, and the [[garmin-forerunner-970-watch-faces|Forerunner 970 guide]] the flagship.
""",
    },
    {
        "slug": "garmin-forerunner-970-watch-faces",
        "date": "2026-12-11",
        "title": "Watch Faces for the Garmin Forerunner 970, 965 and 570 · Glean",
        "h1": "Watch faces for the Garmin Forerunner 970",
        "description": "Connect IQ watch faces for the Forerunner 970 and the 965 and 570 47 mm that share its "
                       "screen: how to change the face, data faces for training, and pictures for the AMOLED.",
        "text": """
The Forerunner 970 is Garmin's flagship running watch, with a 454 by 454 pixel AMOLED screen; the Forerunner 965 and the 570 in 47 mm share it, and the 570 in 42 mm has a 390 pixel one. Every Glean face runs on all of them, drawn for each size.

## Change the face on a Forerunner 970

1. Install the face from the Connect IQ Store app on your phone, with your Forerunner selected at the top: [[install-garmin-watch-face|how to install a watch face]] goes through it.
2. On the watch, from the watch face, hold the UP button (it also says MENU) and choose Watch Face; or touch and hold the face itself.
3. Scroll to the face and select it. Its settings are on the phone, in the Connect IQ Store app.

## Data for a training block

A watch for serious training deserves a face that shows where you stand. [[lage]] gives every reading round its big time a verdict: ahead of your pace or behind it, rising or falling. [[knut]] has six readings, two goal gauges and yesterday, today and tomorrow inside a braided cord. [[logg]] shows seven lines of data, each with a bar toward its goal or a two-hour sparkline.

[[cards:lage,knut,logg]]

Any slot can show recovery time, VO2 max or sleep score, the readings the 970 gives a face that older watches cannot: [[garmin-watch-face-icons-explained|what each icon means]]. [[garmin-running-watch-face|Watch faces for runners]] has more.

## A picture on the big AMOLED

The 970's screen is large and sharp enough for a face built on a picture: [[norrsken]]'s aurora, [[dyning]]'s breaking wave of teal light, [[ormbunke]]'s fractal fern.

[[cards:norrsken,dyning,ormbunke]]

## Touch, and the battery

Hold a reading on a paid Glean face and the watch opens its own glance for it; hold the date for your calendar. With always-on display the battery runs down faster, so every Glean face draws its own sparse always-on dial: [[garmin-watch-face-battery-life|watch faces and your Garmin's battery]] explains it.

The [[garmin-forerunner-watch-faces|Forerunner guide]] covers every other Forerunner, and the [[garmin-forerunner-165-watch-faces|Forerunner 165 guide]] the smaller AMOLED.
""",
    },
    {
        "slug": "garmin-fenix-7-epix-watch-faces",
        "date": "2026-12-11",
        "title": "Watch Faces for the Garmin fēnix 7 and epix (Gen 2, Pro) · Glean",
        "h1": "Watch faces for the Garmin fēnix 7 and epix",
        "description": "Connect IQ watch faces for the fēnix 7, 7S, 7X and Pro, and the epix Gen 2 and epix "
                       "Pro: how to change the face, what suits memory-in-pixel and AMOLED, and the data on it.",
        "text": """
The fēnix 7 and the epix (Gen 2) are the same watch with two kinds of screen: the fēnix 7 a memory-in-pixel screen, always on and best in sunlight, the epix an AMOLED. Every Glean face runs on all of them, from the fēnix 7S to the epix Pro 51 mm, drawn for each screen.

## Which screen yours has

- fēnix 7S and 7S Pro: memory-in-pixel, 240 pixels.
- fēnix 7 and 7 Pro: memory-in-pixel, 260 pixels.
- fēnix 7X and 7X Pro, with the Enduro 2 and tactix 7: memory-in-pixel, 280 pixels.
- epix Pro 42 mm: AMOLED, 390 pixels. epix (Gen 2) and epix Pro 47 mm: 416. epix Pro 51 mm: 454.

## Change the face

1. Install the face from the Connect IQ Store app on your phone, with your watch selected at the top: [[install-garmin-watch-face|how to install a watch face]] goes through it.
2. On the watch, from the watch face, hold the MENU button (the middle one on the left) and choose Watch Face.
3. Scroll to the face and select it. Its settings are on the phone, in the Connect IQ Store app.

## On a fēnix 7

Memory-in-pixel shows 64 colours and reads best in bright light, so faces of large figures and strong contrast suit it, and the seconds keep ticking with your wrist down. [[klar]] draws a dark time on a bright ground; [[blackline]] is a tactical instrument with a live heading tape, a compass across the top of the face; [[fjell]] is a mountain that fills with snow as you move, under a sky that follows the sun.

[[cards:klar,blackline,fjell]]

## On an epix

The epix's AMOLED makes a picture glow: [[norrsken]]'s northern lights, [[natt]]'s gothic dial with the moon in its real phase, [[gren]]'s fractal tree of ember light. When it rests, always-on keeps a sparse dial lit and leaves the picture out: [[garmin-watch-face-battery-life|what a face costs in battery]] explains it.

[[cards:norrsken,natt,gren]]

## The data fields

A fēnix shows a lot, and a data face lays it out so you can read it: [[datum]] puts its readings round a large, clear time; [[karta]] lays your readings and a rim gauge over a dark topographic map; [[kol]] gives a very large time, two arc gauges and five readings on woven carbon. Every reading is marked by its icon: [[garmin-watch-face-icons-explained|what each icon means]].

[[cards:datum,karta,kol]]

## Touch on the fēnix 7 and epix

Both have a touch screen: hold a reading on a paid Glean face and the watch opens its own glance for it; hold the date for your calendar. Moving on to a fēnix 8 or 9 later? A face you bought comes with you: see [[garmin-fenix-8-watch-faces|the fēnix 8]] and [[garmin-fenix-9-watch-faces|the fēnix 9]].
""",
    },
    {
        "slug": "garmin-watch-face-not-showing",
        "date": "2026-12-11",
        "title": "Garmin Watch Face Not Showing, Not Installing or Queued: Fixes · Glean",
        "h1": "When a Garmin watch face will not install, show or change",
        "description": "What to do when a Connect IQ watch face is stuck as queued, will not install, is not in "
                       "the list on the watch, will not change, shows --, or shows an IQ symbol.",
        "text": """
Installing a face goes from the Connect IQ Store app, through Garmin Connect and Bluetooth, to the watch. When a face does not appear, one of those steps has not happened yet. These are the usual causes, in the order worth checking.

## Stuck as queued, or not installing

A face that says it is queued is waiting for the watch to sync. It goes over when the watch next syncs with Garmin Connect on your phone.

1. Keep the watch near the phone, with Bluetooth on.
2. Open Garmin Connect on the phone and sync the watch by hand: pull down on the main screen, or use the sync button on your device's page.
3. Leave Garmin Connect open until the sync finishes; a face takes a minute or two.
4. Still queued? Restart the watch and the phone, then sync again.

Both apps should be up to date, and the watch's firmware too: an older Connect IQ Store app or firmware is a common cause.

## The face is not in the list on the watch

From the watch face, open the list of faces (hold MENU or UP and choose Watch Face, or touch and hold the face on a touch-screen watch). If the new face is not there, the install has not reached the watch: sync as above. Also check that the device chosen at the top of the Connect IQ Store app is the watch you are wearing: with more than one Garmin, a face can go to the other one.

## The watch is full

A watch holds a limited number of faces, apps and widgets. When it is full, a new one cannot go over. In the Connect IQ Store app, open your watch's installed watch faces and delete the ones you no longer wear, then sync. A face you paid for can be installed again at any time, without paying twice.

## The face will not change

The face you select on the watch is the one it wears. If it changes back, or the list will not move, restart the watch. On a touch-screen watch, check that the touch screen is not locked.

## Settings that do not take

A face's settings are saved on the phone and go to the watch at its next sync. Save in the Connect IQ Store app, keep the watch near, and sync. If they still do not show, switch to another face and back, which makes the face read its settings again.

## The face is frozen, or shows an IQ symbol

A face that has stopped, or the letters IQ with an exclamation mark where the face should be, means the face met an error. Restart the watch first. If it happens again, check the store for an update to the face, and if there is none, write to its developer through the contact on its store page, as the [[help#contact|help page]] explains: we fix what is reported.

## A reading shows --

That is the face being honest, not broken: it has nothing true to show yet. The weather appears once the watch has a forecast from your phone; sunrise and sunset once it knows where you are. The [[help|help page]] explains each case, and [[garmin-watch-face-icons-explained|what each icon means]] the rest of the face.

## A trial says Trial over

A free trial edition runs the whole face for two days, then locks and shows a QR code. To keep the face, buy it in the store or get an [[unlock|unlock code]] here.
""",
    },
    {
        "slug": "garmin-sunrise-sunset-watch-face",
        "date": "2026-12-11",
        "title": "Garmin Watch Faces With Sunrise and Sunset Times · Glean",
        "h1": "Garmin watch faces with sunrise and sunset",
        "description": "Watch faces that show sunrise and sunset: as a time in any slot, a 24-hour daylight "
                       "ring, a daylight arc, a sky that follows the sun, and golden hour for photographers.",
        "text": """
Your Garmin knows when the sun rises and sets where you are, and a watch face can show it: as the time of the next sunrise or sunset, as the whole day's light drawn round the dial, or as a sky that is the colour of the hour. It needs no GPS: the face uses the place of your watch's weather, or of your last activity.

## The whole day's light

[[dygn]] draws your day as a 24-hour ring with noon at the top, today's daylight lit warm from sunrise to sunset and the sun standing at the time it is now, with today's sunrise and sunset at the foot, or the daylight left. [[blackline]] runs a daylight arc round its lower rim that fills from sunrise to sunset, under a live heading tape.

[[cards:dygn,blackline]]

## A sky that follows the sun

On these landscapes the sky itself tells you where the sun is: dawn, day, dusk and night, worked out from your location, never just from the clock.

- [[fjell]]: a mountain that fills with snow as you move.
- [[hav]]: a cove whose tide is your Body Battery, with the moon over the water after dark.
- [[eng]], [[blom]] and [[lov]]: a lavender field, a cherry branch and a maple bough.

[[cards:fjell,hav,eng]]

## The next sunrise or sunset in any slot

On every Glean face with readings, any slot can show the next sunrise or sunset: in the morning the sunset to come, after dark the next sunrise, marked by a sun on the horizon. Choose it in the face's settings: [[customize-garmin-watch-face|changing what your watch face shows]] goes through it. [[siffra]] also turns its figures to night reds after sunset, to spare your eyes in the dark.

## Golden hour and blue hour

For photographers, [[ljus]] is a widget for the light itself: a countdown to golden hour and blue hour in its glance, today's light round the dial and a compass to the sunset.

[[cards:ljus,siffra]]

## When sunrise shows --

A face shows -- until it knows where you are, rather than guess. Let the watch receive the weather through Garmin Connect on your phone, or record an activity outdoors with GPS, and the times appear. The [[help|help page]] explains it.
""",
    },
    {
        "slug": "garmin-watch-face-with-seconds",
        "date": "2026-12-11",
        "title": "Garmin Watch Faces With Seconds and a Second Hand · Glean",
        "h1": "Garmin watch faces with seconds",
        "description": "Watch faces with seconds in figures or a sweeping second hand: why the seconds stop "
                       "on some screens when you lower your wrist, and what they cost in battery.",
        "text": """
Many Connect IQ faces show only hours and minutes. Every paid Glean face can show the seconds, and has a setting to turn them off. Whether they keep running while your wrist is down depends on your watch's screen.

## A second hand

On these analog faces the seconds have a hand of their own:

- [[visare]]: a slim seconds hand with a round counterweight that ticks or sweeps, on a dial of twelve big numerals.
- [[frost]]: a seconds hand with a snowflake counterweight, ticking or sweeping, over a dial of ice.
- [[matare]]: a seconds hand that ticks or sweeps round a minute track, over three instrument gauges.
- [[atelier]]: small seconds sweeping at six, in a register of their own, as on a dress watch.
- [[flyg]]: an orange bug that walks the rim with the seconds, on a pilot's altimeter.

[[cards:visare,frost,matare]]

## Seconds in figures

Digital faces put the seconds beside or under the time: [[kol]] beside a huge white time on woven carbon, [[knut]] beside the time with the week number, and [[datum]] with live seconds by the date. [[artefact]] pulses the neon colon between its nixie tubes every second.

[[cards:kol,knut,artefact]]

## Why the seconds stop with your wrist down

- On a memory-in-pixel screen, such as a fēnix 7, a fēnix Solar, a Forerunner 255 or an Instinct, the seconds keep running all the time: Garmin lets a face redraw a small part of the screen every second, within a strict power budget.
- On an AMOLED screen, such as a Venu, a vívoactive 5, a Forerunner 165 or 970, a fēnix 8 or an epix, the seconds show while the screen is awake. The always-on screen leaves them out, to spare the display and the battery.

## What seconds cost

Very little on a memory-in-pixel screen, as a face redraws only the seconds' small box. If you want every last hour of battery, turn them off in the face's settings: [[garmin-watch-face-battery-life|watch faces and your Garmin's battery]] has the other settings that matter more.

[[customize-garmin-watch-face|Changing what your watch face shows]] goes through a face's settings, and the [[analog|analog faces]] page shows every face with hands.
""",
    },
    {
        "slug": "garmin-running-watch-face",
        "date": "2026-12-11",
        "title": "The Best Garmin Watch Faces for Runners · Glean",
        "h1": "Garmin watch faces for runners",
        "description": "Watch faces for running: recovery time, VO2 max, heart rate, Body Battery and your week's "
                       "activity on one screen, and big figures you can read on the move.",
        "text": """
During a run your watch shows its activity screens, not the face. The face is what you look at the rest of the day: whether you have recovered, how your week is going, how much energy you have left for tonight's session. These faces put that on one screen.

## The readings that matter to a runner

On every Glean face with readings, each slot can show any of up to twenty readings. For a runner, the useful ones are:

- Recovery time: the hours until you are ready for hard training again.
- VO2 max: Garmin's measure of your fitness, on watches that report it.
- Heart rate now, and Body Battery and stress, for how ready you are today.
- Sleep score, for how last night went.
- Intensity minutes this week, distance and steps today.

On current watches a Distance slot can also show this week's running distance, counted from your watch's first day of the week. [[customize-garmin-watch-face|Changing what your watch face shows]] goes through it, and [[garmin-watch-face-icons-explained|what each icon means]] the pictures beside them.

## Faces built on your data

[[lage]] gives every reading round its big time a verdict, ahead of your pace or behind it, over a chart of the last hours. [[kurva]] charts heart rate, Body Battery, stress and pressure over the last hours, each with its high and low. [[vecka]] draws your week as seven bars, every day against its goal, with last week's days still to come in outline, so there is always something to beat.

[[cards:lage,kurva,vecka]]

## Readable on the move

On a warm-up jog or the walk home, a face you can read at a glance is worth more than a dense one. [[tavla]] puts the time in road-sign figures with four readings in big type; [[ruta]] sets each reading on a bold colour tile; [[ringar]] puts three goal rings round a large, calm time.

[[cards:tavla,ruta,ringar]]

## Every step counts somewhere

[[one-more-step]] adds the distance your watch measures every day into a journey round the equator, 40,075 km, with famous lengths to pass on the way: your runs and walks all count toward it.

The guides for the [[garmin-forerunner-watch-faces|Forerunner]], the [[garmin-forerunner-165-watch-faces|Forerunner 165]] and the [[garmin-forerunner-970-watch-faces|Forerunner 970]] show what suits each screen.
""",
    },
    {
        "slug": "garmin-analog-watch-face",
        "date": "2026-12-11",
        "title": "The Best Analog Watch Faces for Garmin: Classic Hands, Smart Data · Glean",
        "h1": "Analog watch faces for Garmin",
        "description": "Analog Connect IQ watch faces with real hands: a dress watch, an easy-to-read dial, an "
                       "instrument panel, a pilot's altimeter and more, with your readings around them.",
        "text": """
An analog face reads at a glance, from the angle of the hands, before you have read a single figure. These faces are drawn as real watch dials, each with its own character, and keep your readings close at hand around them.

## Classic and dressy

[[atelier]] is a dress watch for a smartwatch: a sunburst guilloche dial, polished dauphine hands, a day-date window and three registers, with your name or initials under twelve. [[parla]] is jewellery: a mother-of-pearl dial, rose-gold hands and a cut stone at each hour. [[frost]] is a winter dial of ice with crystal indices and a snowflake at the centre that grows with your steps.

[[cards:atelier,parla,frost]]

## Easy to read

[[visare]] has twelve big numerals and two hands you cannot mix up: a short, broad white hour hand and a long minute hand in colour. It is made to be read without glasses.

## Instruments

[[matare]] is an instrument panel: three gauges with scales and needles, four corner readings and hands outlined to read over them all. [[flyg]] is a pilot's altimeter, with broad white pointers and your elevation in its windows; it has a free trial edition. [[dack]] is a racing wheel seen from the side, its tyre filling with your steps.

[[cards:matare,flyg,dack]]

## With a story

[[natt]] is a gothic dial with the moon in its real phase in a window at six. [[skold]] is a round Viking shield whose 24 runes glow one by one as your steps fill their goal.

[[cards:natt,skold,visare]]

## Seconds, and the always-on dial

Most of these faces have a seconds hand, ticking or sweeping, or off: [[garmin-watch-face-with-seconds|watch faces with seconds]] explains when it runs. On an AMOLED watch at rest each keeps a sparse dial, its hands in outline; [[atelier]] lights just 1% of the screen.

The [[analog|analog faces]] page shows them all together.
""",
    },
    {
        "slug": "minimalist-garmin-watch-face",
        "date": "2026-12-11",
        "title": "Simple, Minimalist Watch Faces for Garmin · Glean",
        "h1": "Simple, minimalist watch faces for Garmin",
        "description": "Clean Connect IQ watch faces with nothing you do not need: a Swiss grid, big figures, "
                       "a planet's horizon, three calm rings, and how to make any face simpler.",
        "text": """
A minimal face shows the time first and keeps everything else quiet. These are drawn that way: one strong idea each, plenty of black, and readings only where you ask for them.

## The time, and little else

[[stor]] sets the hours over the minutes in figures as tall as your watch allows. [[klar]] stacks the time too, as large as the screen allows, with a reading either side. [[siffra]] makes the figures as big as the round screen holds, with a gauge down each side; it has a free trial edition.

[[cards:stor,klar,siffra]]

## Design you notice

[[gitter]] is International Typographic Style on your wrist: a six-column grid, heavy hours over minutes in your accent colour, three readings in the grid's cells. [[horisont]] has a dark planet rising across the dial, its horizon a thin line of light that grows with your steps, in black and white or one of four tints. [[ringar]] puts three calm goal rings round a large time.

[[cards:gitter,horisont,ringar]]

## Quiet as paper

Two free faces read like an e-reader: [[sida]] writes the time out as a sentence in a book serif, "It is a quarter to noon", and [[vila]] puts a large serif time over an engraved hourglass whose sand runs as you walk.

[[cards:sida,vila]]

## Make any face simpler

Every Glean face lets you switch its readings off, one by one, in its settings, and hide the seconds. Fewer things read faster and spend a little less battery: [[customize-garmin-watch-face|changing what your watch face shows]] goes through it. The [[simple|simple faces]] page shows them all together, and [[easy-to-read-garmin-watch-face|easy-to-read faces]] the ones made for reading without glasses.
""",
    },
    {
        "slug": "garmin-christmas-tree-watch-face",
        "date": "2026-12-11",
        "updated": "2026-12-19",
        "title": "How to Get a Christmas Tree on Your Garmin Watch · Glean",
        "h1": "How to get a Christmas tree on your Garmin watch",
        "description": "Put a Christmas tree on your Garmin in two minutes: a watch face whose tree you decorate "
                       "as you walk, light by light, with a star at your goal and a countdown to Christmas.",
        "text": """
A Christmas tree on your Garmin is a watch face: you install it from your phone, and the watch wears it until you choose another. The one below does more than stand there: you decorate it yourself, with every step you take.

## How to get it, step by step

1. On your phone, open the Connect IQ Store app and check that your watch is selected at the top.
2. Search for Gran, or open [[gran]] here and choose the store button.
3. Choose Install. Gran is paid once, through Garmin; keep the watch near the phone while it syncs.
4. On the watch, hold the Menu button, choose Watch Face and select Gran. On a touch-screen Venu or vívoactive, touch and hold the face instead.

[[cards:gran]]

## Decorate the tree as you move

[[gran]] is a spruce on a snowy night with 24 lights on its branches. They are dark in the morning and light one by one as your steps add up, and the star on top lights when you reach your daily goal. Walk more and the tree is fully decorated; rest and it waits for you. In its settings the lights can follow your Body Battery, intensity minutes or floors instead of steps.

## The days to Christmas under the tree

Gran counts the days to Christmas Day under the tree, beside the parcels. It can count to Christmas Eve or New Year's Eve instead, or leave the countdown off, and its four readings take heart rate, the weather, Body Battery and more.

## Make it yours

- Five themes: Midnight, Snowfall, Nordic, Gold and Candy
- Lights in many colours, warm white, gold or blue
- Falling snow light, heavy or none, and snow on the branches or not
- 12 or 24 hours, the seconds and the date on or off

## A giant tree, or a tree in a snow globe

[[julnatt]] puts big, easy-to-read figures over a giant lit tree in a snowy town square. [[glob]] holds a cottage, its Christmas tree and Santa's sledge in a snow globe, and has a free trial edition: install it and the whole face runs for two days before you decide. To keep it, buy it in the store or get an [[unlock|unlock code]] here.

[[cards:julnatt,glob]]

## When the tree does not show

A face that stays queued, or never appears on the watch, has not reached it yet: [[garmin-watch-face-not-showing|a face that will not install or show]] goes through the fixes, and [[install-garmin-watch-face|how to install a watch face]] covers every step.

## More for the season

Santa's sleigh across the moon, Santa himself, a snowman family and a Christmas sweater that knits itself as you walk: the [[christmas|Christmas faces]] page shows them all.
""",
    },
    {
        "slug": "garmin-new-year-countdown-watch-face",
        "date": "2026-12-19",
        "title": "New Year Countdown Watch Faces for Garmin: Fireworks, Champagne, Midnight · Glean",
        "h1": "New Year countdown watch faces for Garmin",
        "description": "Count down to New Year on your Garmin: fireworks that light with your steps, a champagne "
                       "tower, a Roman-numeral clock at midnight, and a face that keeps your resolution.",
        "text": """
On New Year's Eve your watch can do the counting: the days to New Year all December, then, on most of these faces, the hours and minutes on the last day and the final seconds to midnight. Each runs on round Garmin watches from the fēnix and Forerunner to the Venu and vívoactive.

## Fireworks that are your data

[[salva]] sets three fireworks over a town at night, and each one is a gauge: its rays light one by one as your steps, Body Battery or heart rate climb, and it blooms with a second ring of sparks at your goal. The countdown sits on the roofs, under a big, bold time.

[[nyar]] puts big, easy-to-read numbers under New Year's Eve fireworks over a snowy old town, with the days to New Year, a reading of your choice and a goal bar.

[[cards:salva,nyar]]

## Champagne at midnight

[[bubbel]] is art deco in gold on black: a tower of champagne glasses that fills glass by glass with your steps, four readings, an elegant time and the countdown to New Year beside a bottle of bubbly.

## A clock tower at twelve

[[tolv]] is a classic analog dial for midnight: Roman numerals with XII in gold, gold hands, a sub-dial counting down to New Year, and confetti falling across the dial from ten to midnight until one in the morning.

[[cards:bubbel,tolv]]

## A sparkler that burns with your day

[[bloss]] bends a sparkler round the rim that burns down as your day goes by, under a glowing neon time, with three chips for the countdown, your heart rate and your steps.

## Keep your resolution

[[lofte]] lays the whole year out as a clock: twelve month calendars where every day you meet your goal lights up, with your streak and the days met in the middle. Pick steps, floors or intensity minutes as your resolution. Until midnight it counts down to New Year; on 1 January a fresh year begins.

[[cards:bloss,lofte]]

## After midnight

On New Year's Day Salva, Bubbel, Tolv and Bloss show the new year's figures. Where you would rather see something else, the countdown's place takes any of their readings instead, all year round. From the [[christmas|Christmas faces]], [[gran]], [[tomte]] and [[snemand]] can count to New Year's Eve too.

## How to install one

Open the Connect IQ Store app on your phone with your watch selected, search for the face by name or open it from its page here, and choose Install. [[install-garmin-watch-face|How to install a watch face]] goes through every step.
""",
    },
    {
        "slug": "chinese-new-year-garmin-watch-face",
        "date": "2026-12-19",
        "title": "Chinese New Year Watch Face for Garmin: Lunar New Year 2027 Countdown · Glean",
        "h1": "A Chinese New Year watch face for Garmin",
        "description": "Count down to Lunar New Year on 6 February 2027, the Year of the Goat, under red lanterns "
                       "on your Garmin, with big numbers, your data and a goal bar.",
        "text": """
Lunar New Year 2027 falls on Saturday 6 February, the first day of the Year of the Goat. [[varfest]] counts down to it on your Garmin, under red lanterns strung over an old street at night.

[[cards:varfest]]

## The countdown

A little lantern and the days left sit beside the time. Through the festival, from New Year's Day to the Lantern Festival on its fifteenth day, the lantern shows alone; then the face counts to the next year's, with the dates built in up to 2038, so it is ready for every Spring Festival after this one.

## A time you can read

The time runs on one line, as wide as the round screen allows: the hours in white, the minutes in your theme's colour, every figure outlined so it stays sharp on the lanterns. The date is in your watch's language, with the seconds beside the time and the battery at the top.

## Your data

- Two readings: the countdown, heart rate, the weather, steps, Body Battery, sleep score and more, from twenty sources
- A goal bar for steps, floors, intensity minutes, Body Battery, battery or stress
- Four themes, Gold, Red, Jade and Blossom, or the picture off for a plain black dial
- 12 or 24 hours, °C or °F

## How to install it

Open the Connect IQ Store app on your phone with your watch selected, search for Varfest or open it from its page here, and choose Install. [[install-garmin-watch-face|How to install a watch face]] goes through every step.

## More festive faces

The [[christmas|Christmas faces]] count down to Christmas, and [[garmin-new-year-countdown-watch-face|the New Year countdown faces]] to midnight on 31 December.
""",
    },
]
