"""The list pages' own words, in English: build.py's guide() puts each under
its page's grid. A key is the page's slug (a category, a theme, a price
filter); the syntax is in build.py beside LINK."""

PAGES = {
    "christmas": """
## How to get a Christmas tree on your Garmin

Install [[gran]] from the Connect IQ Store app on your phone, then choose it on the watch: a spruce whose 24 lights you switch on with your steps, with a star at your goal. [[garmin-christmas-tree-watch-face|How to get a Christmas tree on your Garmin]] goes through it step by step, and after Christmas [[garmin-new-year-countdown-watch-face|the New Year countdown faces]] take over.

## Counting down to Christmas

Most of these faces count the days to Christmas. [[gran]] shows them under the tree, beside the parcels; [[tomte]], [[snemand]], [[julnatt]] and [[glob]] give the countdown a reading of its own, a little parcel and the days left. Gran, Tomte and Snemand can count to Christmas Eve or New Year's Eve instead, and on Tomte, Snemand, Julnatt and Glob the countdown's place can take another reading once the holidays are over.

## A picture, and the time you can read

[[tomte]] is Santa Claus laughing beside a large, clear time; [[snemand]] a snowman family in red scarves. [[julnatt]] puts big numbers over a giant lit Christmas tree in a snowy town square, and [[glob]] a snowy cottage and Santa's sledge in a snow globe. Every figure is drawn over a dark outline, so the time stays sharp on the lights and the snow.

## Faces that fill as you move

[[gran]] lights its tree's 24 bulbs one by one as your steps add up, and the star at your goal. [[kofta]] dresses the watch in a Nordic Christmas sweater whose band of reindeer knits itself, stitch by stitch, as you walk.

## Try one first

[[glob]] has a free trial edition: install it from the Connect IQ Store and the whole face runs for two days before you decide. The [[help#install|help page]] shows how to install a face.
""",

    "big-numbers": """
## Made to be read at a glance

These faces put the time first, in figures as large as the round screen allows: on a run, in bright sun, across a room, or first thing in the morning before your glasses are on. They differ in what else they show.

## The biggest figures

[[siffra]], [[stor]] and [[klar]] stack the hours over the minutes, so each figure can be twice as tall as one line allows. [[gitter]] sets the same stack in a Swiss grid. [[rad]] and [[tavla]] keep the time on one line in large figures, with readings in big type under it.

## Big numbers and your data

[[knut]], [[kol]] and [[datum]] pair a large time with many readings: heart rate, steps, Body Battery, the weather and more. [[ringar]] adds three calm goal rings.

## Analog and day clocks

[[visare]] is an analog face with twelve big numerals and two hands you cannot mix up. [[dag]] writes out the day of the week in full and whether it is morning, afternoon, evening or night.

## On every screen

On a memory-in-pixel screen, which reads best in daylight, a dark figure on a bright ground can be the clearest: [[klar]] draws it that way there, and [[stor]] has a Paper theme. On AMOLED the figures are drawn white or in colour on black.
""",

    "data": """
## Everything you check, on one dial

A data face puts the numbers you look at all day around the time: heart rate, steps, Body Battery, stress, the weather and the day's high and low, sunrise and sunset, calories, floors, elevation, and on newer watches VO2 max and sleep score. In most of these faces every slot is yours to choose, from up to twenty sources, or to leave empty.

## How many readings

[[datum]] shows twelve, [[lage]] fourteen, and every number in Lage Pro also tells you whether it is good: ahead of your pace or behind it. [[karta]] lays eight over a dark topographic map, [[logg]] seven lines with a bar or a two-hour sparkline each, and [[knut]] six with two goal gauges and the week number.

## Readable at arm's length

[[ruta]] gives each reading a bold colour tile, its number as large as the tile allows, and [[tavla]] and [[rad]] write theirs in big type. [[dygn]] draws your day as a 24-hour ring lit from sunrise to sunset; [[prognos]] makes the next twelve hours' temperature the ridge of a hill.

## Touch a reading

On most of these faces, on a watch with a touch screen, touch and hold a reading to open it in full on your watch, or the date to open your calendar.
""",

    "instinct": """
## Faces for the black-and-white Instinct

The Garmin Instinct 3 Solar and Instinct E have a screen of their own: black and white, with a small round window at the top right. Few watch faces are drawn for it. These are, and each also runs on the round colour watches.

## What each one does

[[kol]] is a tactical data panel on woven carbon: a very large time, two arc gauges, five readings and a goal bar. [[gitter]] sets heavy hours over minutes in a six-column Swiss grid, with three readings in its cells. [[flyg]] is an aircraft altimeter, with broad pointers and elevation and pressure in their windows.

## The round window

None of them is a colour dial shrunk to fit: each is drawn again for the black-and-white screen, and each gives the round window a job. Kol puts heart rate on a ring in it, Gitter the seconds, and on Flyg it becomes the altimeter's altitude drum. Choose dark on light or light on black.

## Try one first

Each has a free trial edition on the Connect IQ Store: the whole face for two days, on your own watch, before you buy.

## How to download a face to an Instinct 3

Open the Connect IQ Store app on your phone with your Instinct selected at the top, search for Kol, Gitter or Flyg and choose Install: each has a free trial edition beside the paid one. On the watch, hold the Menu button, choose Watch Face and select it. [[garmin-instinct-watch-faces|Watch faces for the Garmin Instinct]] tells which Instincts each one runs on.
""",

    "halloween": """
## Pumpkins, a graveyard and the moon

[[lykt]] turns the whole dial into a carved jack-o'-lantern: the time is its grin, each eye holds a reading and the nose fills with your Body Battery. [[pumpa]] is a pumpkin patch at dusk whose seven jack-o'-lanterns light one by one as your steps add up. [[dimma]] is a moonlit graveyard where the fog lifts as your Body Battery fills.

## Pick the night

Lykt comes as five pumpkins: classic orange, a white ghost pumpkin with a cold blue glow, ember red, poison green and a black midnight pumpkin. Pumpa's patch can stay at dusk or turn to frost, harvest gold, night or a blood moon, or let the sky follow the sun. Dimma's night can be clear, a blood moon, the witching hour, mist or the blue hour.

## Every one is free

All three are free on the Connect IQ Store. Pumpa's and Dimma's moon shows its real phase, so they still look right long after October.
""",

    "digital": """
## The time in figures, and your day around it

The digital faces write the time in figures and build the rest of the dial from your data. Some are about reading at a glance, some about seeing everything at once.

## Large and clear

[[rad]] and [[tavla]] put the time on one line in large figures with readings in big type under it. [[kol]] is a tactical panel with a very large time, and it also runs on the black-and-white Instinct.

## Many readings

[[datum]] shows twelve readings, [[lage]] fourteen with a sense of whether each is good, [[karta]] eight over a topographic map and [[knut]] six with goal gauges. [[ruta]] gives each one a bold colour tile, [[blackline]] adds a compass heading tape, and [[kurva]] charts the last hours of heart rate, Body Battery, stress and pressure.

## The day and the weather

[[dygn]] draws the day as a 24-hour ring lit from sunrise to sunset, and [[prognos]] turns the next twelve hours' forecast into a landscape.

## Racing

[[varv]] is a race timing screen whose sectors turn purple as goals are met, and [[ratt]] the centre of a racing wheel with fifteen shift lights that light with your steps.
""",

    "fun": """
## Faces that do something as you move

The fun faces turn your day into a picture that changes. Walk, and something happens: [[raket]] flies a rocket from the Earth to the moon and lands it at your step goal, and a car laps the circuit of [[bana]] once an hour. On [[klotter]] a doodled notebook page gets coloured in as your goals fill.

## Christmas

Most of the Christmas faces live here: Santa Claus on [[tomte]], a snowman family on [[snemand]], a snow globe on [[glob]], a lit tree over a town square on [[julnatt]], a tree whose lights fill with your steps on [[gran]] and a knitted Christmas sweater on [[kofta]]. See every one on the [[christmas|Christmas page]].

## Halloween

[[lykt]] is a carved jack-o'-lantern whose every hole has a job, and [[pumpa]] a pumpkin patch that lights up as you walk. Both are free.
""",

    "nature": """
## A landscape that follows your day

In the nature faces the picture is your data, and you read it the way you read the real thing. On [[fjell]] the peaks are bare rock at breakfast, and the snowline comes down the mountain as your step goal fills. On [[blom]] eighteen cherry blossoms close from the tips inward as the day spends your Body Battery, each dropping a petal onto the grass. [[eng]] is a lavender field and [[lov]] a maple bough in autumn, both following your Body Battery, and [[krans]] is a wreath of twelve flowers that open one by one as you walk.

## A sky that follows the sun

Fjell, Blom, Eng and Löv paint the sky the colour of the hour: dawn after sunrise, blue through the day, dusk before sunset and a starry night after it. Or keep one sky all day.

## Light

[[gren]], [[ormbunke]] and [[dyning]] are fractals of light: a tree of embers, a green fern and a teal wave, each beside a clean column of the time, the date and four readings you choose. [[norrsken]] puts big, easy-to-read numbers over the northern lights above snowy mountains, drawn over a dark outline so they stay sharp on the brightest curtain of light.
""",

    "analog": """
## Hands, and what sits between them

The analog faces keep the hands and add what a smartwatch knows. [[atelier]] is a classic dress watch with a sunburst guilloche dial, three registers and a day-date window, and [[matare]] an instrument panel of three gauges with scales and needles, four corner readings and hands outlined to read over everything.

## Easy to read

[[visare]] is made to be read without glasses: twelve big numerals in the style of road signs and two hands you will never mix up, the hour hand short, broad and white, the minute hand long and in colour.

## Each with a story

[[parla]] is mother-of-pearl and rose gold, with cut stones at the hours and a pearl that rides to your step goal. [[natt]] is gothic, with bone hands, blackletter and the moon in its real phase in a window at six. [[frost]] has an ice dial with frost on the rim and a snowflake that grows as your steps add up. [[dack]] is drawn as a racing wheel whose tyre band fills with your steps, and [[flyg]] is an aircraft altimeter, with elevation and pressure in their windows, that also runs on the black-and-white Instinct.
""",

    "simple": """
## The time, and little else

The simple faces show the time large and keep everything else out of the way. [[klar]] stacks heavy hours over the minutes, so the figures can be twice as tall as one line allows, with one reading either side and nothing more. On memory-in-pixel screens it is black on white, which reads best in daylight; a setting turns it round.

[[stor]] makes each figure nearly a third of the screen's height, white on black or dark on a white Paper theme, so you can read it across a room before your glasses are on. A thin bar between the lines fills with your steps, so progress needs no reading at all.

## Quiet detail

[[ringar]] frames a large, calm time with three goal rings, each labelled in its own colour so you know which is which. [[gitter]] sets heavy hours over minutes in a Swiss six-column grid, three readings in its cells, and runs on the black-and-white Instinct too.
""",

    "geek": """
## For people who read code

[[kod]] shows the time as a diff: the minute just gone removed on a red line, the current one added on a green one, and your readings as bullet lines that turn green when their goal is met. [[tanke]] is a terminal that is always thinking: a spinner turns beside a new verb every minute, and your goals hang off it as a to-do list that ticks itself off.

## Data, the terminal way

[[logg]] writes seven lines of data under the time in a monospace face, each with a bar of ten cells towards its goal or the last two hours as a sparkline, above a prompt with a steady cursor. Its cursor does not blink, nor does Tanke's: a blink would wake the watch every second.

## A game's HUD

[[stad]] is the heads-up display of an open-world game over an invented city map: five stars for your stress, your steps as cash, health and armour bars for Body Battery and battery, and a player's arrow that points at the minute.
""",

    "stylish": """
## Faces to wear

The stylish faces are about how the dial looks as much as what it shows. [[glimt]] greets you, good morning to good night by the hour, in a gradient from blue through violet to rose, with your steps filling an arc of the same colours round the rim and four readings in rounded chips.

[[horisont]] raises a dark planet across the dial. Its horizon is a thin line of light that brightens from the left as your steps add up, with a flare at its leading edge like a sunrise seen from orbit, under the time in a wide, heavy face.

[[stjarna]] draws your zodiac constellation from the real stars, each at its true place and brightness. The stars are your Body Battery and dim one by one as the day spends it, and beside the date the moon shows its real phase.

## Free

[[vila]] is the screen an e-reader shows while it rests: a large serif time over an engraved hourglass whose sand runs down as you walk. It is free on the Connect IQ Store.
""",

    "fantasy": """
## Stories on your wrist

The fantasy faces tell a small story through your day. On [[vik]], a northern bay at dusk under the branches of the world tree, a longship with a striped sail sets out from the west shore in the morning and rows across the water as your steps come in, making landfall at your goal.

[[skold]] is a round Viking shield of oak boards and an iron rim. The 24 runes of the elder futhark are engraved round its edge, and they glow like embers one by one as your steps fill their goal, until the whole rim is alight. Choose bare oak, or a paint of blood, raven, frost or moss.

[[dimma]] is a graveyard on a hill at night, where a bank of fog covers every stone when you are drained and lifts as your Body Battery recovers. Its moon shows its real phase. Dimma is free.
""",

    "retro": """
## Old technology, new watch

[[artefact]] is a vintage instrument in a machined case: four Nixie tubes with their unlit cathodes visible behind each numeral, a neon colon that pulses every second, a VU meter whose needle tracks your step goal, and neon lamps for your phone, messages, alarm and do-not-disturb. Choose five tube colours and three case finishes.

[[kust]] puts the time in glowing neon tubes over a sunset coast, palms either side, and its sun sinks into the sea as your steps fill their goal.

[[hoppa]] is a level of a pixel-art game: a ginger cat in a red scarf runs to the flag as you walk, collecting coins, and five hearts above it are your Body Battery. Reach your goal and the flag goes up. The figures are built block by block for each screen, so they stay perfectly sharp.
""",

    "utility": """
## Faces that do one job well

[[siffra]] makes the time as big as the round screen holds, hours over minutes, with a gauge down each side and two readings, and turns to night reds after sunset so it is easy on the eyes in the dark. It has a free trial edition.

[[dag]] is a day clock. It writes the day of the week in full and in big letters, and under it whether it is morning, afternoon, evening or night, with the time and the date with the year. It is for anyone who loses track of the days, and the parts of the day are written in ten languages.

[[vecka]] shows your week as seven bars, one a day, from the first day of the week your watch is set to. Days that met their goal are lit, and the days still to come show last week's in outline, so there is always something to beat. Under them, the week's total, the daily average and how many days met their goal.
""",

    "paid": """
## Bought once

A paid Glean face is a one-time purchase on the Connect IQ Store, through Garmin: no subscription, and every later update to the face is included. The store shows the price before you buy, and the face installs like any other from the Connect IQ app on your phone or from the store on your watch.

## What a paid face carries

Most paid faces let you choose every reading from up to twenty sources, from heart rate and Body Battery to the weather, VO2 max and sleep score. They offer several themes, follow your watch's 12 or 24-hour clock or let you set it, and write the date in your watch's own language. On a watch with a touch screen, touch and hold a reading to open it in full.

## Try before you buy

Some paid faces also have a free trial edition: the whole face for two days, on your own watch. See them on the [[trial|Free trial page]].
""",

    "trial": """
## How a free trial works

Each of these faces has a second listing on the Connect IQ Store, its free trial edition. Install it and the whole face runs on your own watch for two days, every setting included, so you can see how it reads on your screen and in your light before you pay.

## After the trial

When the two days are over, the face shows a locked dial with no time, only a QR code for the unlock page and its watch ID. To keep it, buy the face on the Connect IQ Store, or buy an [[unlock|unlock code]] on this site and type it into the trial edition's settings in the Garmin Connect app: from then on it runs for good, with nothing to reinstall.

## If the store cannot take your payment

Garmin does not sell paid apps in every country. An unlock code is paid through this site instead, so the trial edition becomes the full face wherever you are. A code is made for one watch, from the watch ID the face shows.
""",
}
