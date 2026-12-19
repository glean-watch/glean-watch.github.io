"""The guides in Spanish: guides/en.py's, translated; the syntax is there."""

GUIDES = [
    {
        "slug": "install-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Cómo instalar una esfera en un reloj Garmin · Glean",
        "h1": "Cómo instalar una esfera en un reloj Garmin",
        "description": "Instala una esfera de Connect IQ desde el móvil en un minuto, cambia de esfera en el reloj, "
                       "modifica sus ajustes y elimina las que ya no usas.",
        "text": """
Cualquier reloj Garmin con Connect IQ puede llevar una esfera hecha por alguien que no es Garmin: fēnix, epix, Forerunner, Venu, vívoactive, Instinct, Enduro, MARQ y más. Se instala desde el móvil, con la app Connect IQ Store de Garmin, y el reloj la conserva desde entonces.

## Instalar una esfera desde el móvil

1. Instala la app Connect IQ Store desde App Store o Google Play e inicia sesión con tu cuenta de Garmin: la misma que usa Garmin Connect.
2. Comprueba que tu reloj es el dispositivo seleccionado arriba en la app. Si tienes más de un Garmin, la tienda solo muestra las esferas que funcionan en el seleccionado.
3. Busca la esfera por su nombre en la tienda, o desde su página aquí: la página de cada esfera tiene un botón que la abre en la tienda.
4. Elige Instalar. Una esfera de pago te pide pagar primero, una sola vez, a través de Garmin.
5. Mantén el reloj cerca del móvil mientras sincroniza. La esfera aparece en el reloj cuando termina la descarga.

## Cambiar de esfera en el reloj

Desde la esfera, mantén pulsado el botón Menú y elige el menú de la esfera del reloj; en un Venu o vívoactive táctil también puedes mantener pulsada la propia esfera. Recorre las esferas instaladas y selecciona una para llevarla. Las esferas de Garmin siguen en la lista, así que siempre puedes volver.

## Cambiar lo que muestra una esfera

Los ajustes de una esfera se cambian en el móvil, no en el reloj. En la app Connect IQ Store, abre las esferas instaladas de tu reloj, elige la esfera y luego Ajustes. Guarda, y el reloj aplica el cambio en la siguiente sincronización. [[customize-garmin-watch-face|Cómo cambiar lo que muestra tu esfera]] repasa lo que puedes elegir.

## Eliminar una esfera

En la misma lista de esferas instaladas de la app, elige la esfera y elimínala. Un reloj tiene sitio para un número limitado de esferas y apps, así que conviene quitar las que ya no llevas. Una esfera que compraste se puede volver a instalar cuando quieras, sin pagar dos veces.

## Prueba antes de pagar

[[siffra]], [[kol]], [[gitter]], [[flyg]] y [[glob]] tienen cada una una edición de prueba gratuita en la tienda: instálala como cualquier otra esfera y la esfera completa funciona dos días antes de que decidas. Para quedártela, compra la esfera en la tienda o un [[unlock|código de desbloqueo]] aquí.

[[cards:siffra,kol,glob]]

## Cuando algo muestra --

Una esfera muestra -- donde aún no tiene nada cierto que mostrar: el tiempo, hasta que el reloj recibe una previsión a través de Garmin Connect en el móvil; el amanecer y el atardecer, hasta que el reloj sabe dónde estás. La [[help|página de ayuda]] (en inglés) explica cada caso.

## Cuando una esfera no se instala

Una esfera que se queda en cola, o que nunca aparece en la lista del reloj, aún no ha llegado a él: [[garmin-watch-face-not-showing|una esfera que no se instala o no aparece]] repasa las soluciones.
""",
    },
    {
        "slug": "customize-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Cómo cambiar lo que muestra tu esfera Garmin · Glean",
        "h1": "Cómo cambiar lo que muestra tu esfera Garmin",
        "description": "Elige los datos, los colores y el reloj de una esfera de Connect IQ: frecuencia cardiaca, "
                       "Body Battery, el tiempo, el amanecer, 12 o 24 horas y los ajustes que conviene conocer.",
        "text": """
La mayoría de las esferas de Connect IQ dejan las decisiones en tus manos: qué datos van dónde, qué colores, si se ven los segundos. Garmin guarda esas decisiones en el móvil, para que la esfera siga siendo sencilla.

## Dónde están los ajustes

1. Abre la app Connect IQ Store en el móvil, con tu reloj seleccionado arriba.
2. Abre las esferas instaladas de tu reloj y elige la esfera.
3. Elige Ajustes, cambia lo que quieras y guarda.
4. Mantén el reloj cerca del móvil: aplica el cambio en la siguiente sincronización.

## Lo que puedes elegir

En una esfera de Glean, cada hueco que muestra un dato puede llevar cualquiera de hasta veinte fuentes, o quedar vacío:

- Frecuencia cardiaca, pasos, calorías, distancia, pisos y minutos de intensidad
- Body Battery, estrés, respiración y Pulse Ox
- El tiempo y la máxima y mínima del día, el amanecer y el atardecer
- Presión barométrica y altitud
- Tiempo de recuperación y, en relojes más nuevos, VO2 máx. y puntuación de sueño
- Las notificaciones y la batería del reloj

Los indicadores, anillos y arcos toman una fuente con objetivo o escala completa: pasos, Body Battery, estrés, pisos, minutos de intensidad o batería.

## Colores, el reloj y los segundos

La mayoría de las esferas tienen temas o combinaciones de color para elegir. Las esferas de pago que escriben la hora en cifras siguen el ajuste de 12 o 24 horas del reloj, o el que elijas; las esferas de pago muestran la temperatura en °C o °F según el reloj, o según elijas; y cada esfera de pago tiene un ajuste Segundos, activado por defecto.

## Mantén pulsado un dato para abrirlo

En un reloj táctil con el firmware al día, mantén pulsado un dato en una esfera de pago de Glean: el reloj abre su propio vistazo de ese dato, el que encontrarías desplazándote, con todo el detalle. Mantén pulsada la fecha para abrir tu calendario.

## Las esferas con más donde elegir

[[datum]] tiene seis datos y dos indicadores en el bisel; [[lage]] seis que te dicen cada uno si vas bien, sobre un gráfico de las últimas horas; [[knut]] seis con dos indicadores de objetivo; y [[ruta]] cinco, en llamativas casillas de color. Todas [[data|nuestras esferas de datos]] funcionan igual.

[[cards:datum,lage,ruta]]
""",
    },
    {
        "slug": "garmin-instinct-watch-faces",
        "date": "2026-12-07",
        "title": "Esferas para Garmin Instinct 3, Instinct E e Instinct 2 · Glean",
        "h1": "Esferas para el Garmin Instinct",
        "description": "Esferas de Connect IQ hechas para la pantalla en blanco y negro del Instinct y su ventana "
                       "redonda: cuáles funcionan en Instinct 3 Solar, Instinct E e Instinct 2, y cómo probarlas gratis.",
        "text": """
La pantalla del Instinct no se parece a la de ningún otro Garmin: en blanco y negro, cortada en semioctágono, con una pequeña ventana redonda arriba a la derecha. Una esfera pensada para pantallas redondas a color no encaja en ella, y por eso tan pocas esferas de Connect IQ funcionan en un Instinct. [[kol]], [[gitter]] y [[flyg]] se dibujaron para él: cada una organiza su esfera alrededor de la ventana y la aprovecha, y cada una tiene versión clara sobre negro y oscura sobre claro.

[[cards:kol,gitter,flyg]]

## Kol: una hora grande y tus datos

[[kol]] es una esfera táctica: una banda de sarga de carbono, la hora tan grande como permite el panel con sus segundos, una barra de pasos y tres datos con su rótulo. La ventana redonda lleva tu frecuencia cardiaca en un anillo, con la fecha y una barra de Body Battery al lado.

## Gitter: una retícula suiza

[[gitter]] coloca las horas sobre los minutos en una palo seco muy gruesa, los minutos calados en un bloque negro y los segundos en la ventana redonda, con tres datos en las celdas de la retícula.

## Flyg: el altímetro de un piloto

[[flyg]] pone un altímetro de avión junto a la ventana, con agujas anchas para las horas y los minutos, y convierte la ventana en su tambor de altitud: tu altitud, leída como la lee un piloto.

## Qué Instinct

- Instinct 3 Solar de 45 mm y 50 mm, Instinct E de 40 mm y 45 mm: la tienda de Garmin vende las tres esferas y sus ediciones de prueba gratuitas.
- Instinct 2, Instinct 2S, Instinct 2X Solar y Descent G1: Garmin no vende esferas de pago para ellos, así que la edición de prueba gratuita es la entrada. Instálala desde la tienda y, cuando pasen sus dos días, un [[unlock|código de desbloqueo]] de este sitio la mantiene en tu reloj para siempre.

El Instinct Crossover, con agujas reales que barren la pantalla, y el Instinct 3 AMOLED a color aún no están en la lista.

## También en relojes redondos

Las tres esferas funcionan también en relojes Garmin redondos a color, del fēnix y el Forerunner al Venu, así que la esfera puede seguirte a tu próximo reloj. La [[instinct|página Instinct]] las muestra juntas, y [[install-garmin-watch-face|cómo instalar una esfera]] explica los pasos.
""",
    },
    {
        "slug": "garmin-fenix-8-watch-faces",
        "date": "2026-12-07",
        "title": "Esferas para Garmin fēnix 8: AMOLED, Solar y Pro · Glean",
        "h1": "Esferas para el Garmin fēnix 8",
        "description": "Esferas de Connect IQ para cada fēnix 8: qué le va al AMOLED, a la pantalla memory-in-pixel "
                       "del Solar y al Pro, y qué puede hacer una esfera en él que los relojes más antiguos no pueden.",
        "text": """
Todas las esferas de Glean funcionan en todos los fēnix 8: el AMOLED de 43, 47 y 51 mm, el Solar de 47 y 51 mm y el fēnix 8 Pro, MicroLED incluido, con los tactix 8 y quatix 8 que comparten sus pantallas. Qué esfera le va al tuyo depende, ante todo, de la pantalla.

## En el AMOLED

El AMOLED muestra negros profundos y toda la gama de color, así que las esferas construidas sobre una imagen lucen en él como en ningún otro: la aurora de [[norrsken]], el árbol fractal incandescente de [[gren]], el árbol de Navidad de [[julnatt]] en una plaza nevada. Cuando el reloj reposa, el modo siempre activo deja fuera la imagen y conserva una versión austera y atenuada de la esfera, para que la pantalla gaste poco.

[[cards:norrsken,gren,julnatt]]

## En el Solar

La pantalla memory-in-pixel del Solar está siempre encendida, se lee mejor a pleno sol y tiene 64 colores. Le van las esferas de cifras grandes y contraste claro: [[klar]] dibuja allí una hora oscura sobre fondo claro, [[stor]] tiene un tema Paper y [[siffra]] apila las horas sobre los minutos tan grandes como permite la pantalla. En esta pantalla los segundos siguen corriendo mientras el reloj reposa.

[[cards:klar,stor,siffra]]

## Lo que añade el fēnix 8

- Pantalla táctil: mantén pulsado un dato en una esfera de pago de Glean y el reloj abre su propio vistazo; mantén pulsada la fecha para tu calendario.
- VO2 máx. y puntuación de sueño, datos que los relojes más antiguos no pueden dar a una esfera.
- La memoria para llevar una imagen generada detrás de la esfera, por eso nuestras esferas con imagen solo funcionan en relojes más nuevos.

## Datos para la montaña

Un fēnix es un reloj para jornadas largas al aire libre, y una esfera de datos pone todo lo que consultas en una sola pantalla: [[karta]] coloca siete datos sobre un mapa topográfico oscuro, [[knut]] seis con dos indicadores de objetivo y [[lage]] seis que te dicen cada uno si vas por delante o por detrás, con un gráfico de las últimas horas. [[flyg]] lee tu altitud como el altímetro de un piloto.

[[cards:karta,knut,lage]]

La página de cada esfera indica los relojes en los que funciona, y [[install-garmin-watch-face|cómo instalar una esfera]] explica los pasos.
""",
    },
    {
        "slug": "body-battery-watch-face",
        "date": "2026-12-07",
        "title": "Esferas Garmin que muestran Body Battery · Glean",
        "h1": "Esferas Garmin que muestran Body Battery",
        "description": "Esferas que muestran tu Body Battery: como número, indicador, gráfico de las últimas horas o "
                       "una imagen que cambia con ella, de hojas que caen a una marea que baja.",
        "text": """
Body Battery es la estimación de Garmin de la energía que tienes en reserva, de 0 a 100: se carga mientras duermes y descansas, y se vacía con la actividad y el estrés. Las esferas de Garmin la meten en un hueco pequeño, si es que la muestran. Estas esferas la ponen donde la ves de un vistazo.

## Una imagen que es tu Body Battery

En estas esferas, la propia imagen te dice cuánto te queda:

- [[lov]]: descansado, tienes las dieciocho hojas en la rama, en rojo, naranja y oro; a medida que el día gasta tu energía, caen y van a parar a la colina de abajo.
- [[blom]]: tras una buena noche, cada flor del cerezo está abierta, y se cierran una a una.
- [[eng]]: un campo de lavanda en flor hasta el horizonte, que vuelve a ser capullo.
- [[hav]]: por la mañana la marea llega al pie de la duna y se retira a lo largo del día.
- [[fjaril]]: una mariposa de vidriera cuyos cristales se apagan desde la punta de las alas. Es gratuita.

[[cards:lov,hav,fjaril]]

## Un gráfico de las últimas horas

[[kurva]] traza Body Battery junto a la frecuencia cardiaca, el estrés, la presión o la altitud, hasta doce horas atrás, con el máximo y el mínimo del periodo. [[lage]] dibuja bajo la hora un gráfico de las últimas 4, 12 o 24 horas, y [[logg]] le da una línea propia con una barra de diez casillas.

## Un indicador o un anillo

[[kol]] empieza con Body Battery en uno de sus dos arcos del borde, [[datum]] puede ponerla en un indicador del bisel y [[ringar]] en uno de sus tres anillos de objetivo.

[[cards:kurva,kol,ringar]]

## Cualquier hueco, en cualquier esfera

En cada esfera de Glean con datos, cualquier hueco puede mostrar Body Battery: elígela en los ajustes de la esfera, en la app Connect IQ Store. [[customize-garmin-watch-face|Cómo cambiar lo que muestra tu esfera]] lo explica. Una esfera la muestra en cualquier reloj que mida Body Battery.
""",
    },
    {
        "slug": "garmin-forerunner-watch-faces",
        "date": "2026-12-07",
        "updated": "2026-12-11",
        "title": "Esferas para Garmin Forerunner 255, 265, 955 y todos los modelos · Glean",
        "h1": "Esferas para el Garmin Forerunner",
        "description": "Esferas Connect IQ para cada Forerunner: qué va con el AMOLED de los 165, 265, 570, 965 y 970, "
                       "con los 255 y 955 a pleno sol, y cuáles funcionan en los antiguos 245 y 945.",
        "text": """
Un Forerunner es un reloj para entrenar, y su esfera es lo que miras entre carrera y carrera: la hora, tu recuperación, cuánta energía le queda al día. Cada esfera de Glean funciona en los Forerunner 70, 165, 170, 255, 265, 570, 955, 965 y 970, en todos los tamaños y ediciones Music. Cuál le va al tuyo depende ante todo de su pantalla.

## En los Forerunner con AMOLED

Los Forerunner 70, 165, 170, 265, 570, 965 y 970 tienen pantalla AMOLED: negros profundos y toda la gama de color, así que las esferas construidas sobre una imagen lucen en ellos como en ningún otro. [[norrsken]] pone la hora sobre una aurora boreal, [[gren]] junto a un árbol fractal de luz de brasa, [[dyning]] junto a una ola que rompe. Cuando el reloj descansa, la pantalla siempre encendida deja fuera la imagen y conserva una versión sobria y atenuada de la esfera.

[[cards:norrsken,gren,dyning]]

## En los 255 y 955

Los Forerunner 255 y 955 tienen pantalla memory-in-pixel: siempre encendida, muy legible a pleno sol, con 64 colores. Le van las esferas de cifras grandes y contraste claro: [[klar]] dibuja allí una hora oscura sobre fondo claro, [[stor]] tiene un tema Papel y [[tavla]] pone cuatro datos en letra grande bajo la hora. En esta pantalla los segundos siguen corriendo mientras el reloj descansa.

[[cards:klar,stor,tavla]]

## Datos para los días de entrenamiento

Una esfera de datos reúne en una pantalla lo que consulta un corredor. [[lage]] da catorce datos alrededor de una hora grande, y cada uno te dice si vas por delante o por detrás de tu ritmo. [[kurva]] traza las últimas horas de tu frecuencia cardiaca, tu Body Battery y tu estrés. [[ruta]] pone cada dato en una baldosa de color intenso, legible con el brazo extendido. En cualquiera de ellas, un hueco puede mostrar tu tiempo de recuperación, y en los Forerunner más nuevos tu VO2 máx. y tu puntuación de sueño.

[[cards:lage,kurva,ruta]]

## Lo que añaden los Forerunner más nuevos

- Pantalla táctil: en un Forerunner táctil, mantén pulsado un dato en una esfera de pago de Glean y el reloj abre su propio resumen para él; mantén pulsada la fecha para tu calendario.
- VO2 máx. y puntuación de sueño, datos que los relojes antiguos no pueden dar a una esfera.
- La memoria para llevar una imagen generada tras la esfera, por eso nuestras esferas con imagen necesitan un reloj más nuevo.

## Los Forerunner 245, 645, 745 y 945

Garmin no vende esferas de pago para estos relojes, así que nuestras esferas de pago no están en su tienda. Las gratuitas sí: [[vila]], [[fjaril]] y [[lykt]]. También las ediciones de prueba gratuitas de [[siffra]], [[kol]], [[gitter]] y [[flyg]]: instala una desde la tienda y, cuando acaben sus dos días, un [[unlock|código de desbloqueo]] de esta web la deja en tu reloj para siempre.

[[cards:siffra,kol,vila]]

La página de cada esfera indica los relojes en los que funciona, y [[install-garmin-watch-face|cómo instalar una esfera]] explica los pasos.
""",
    },
    {
        "slug": "garmin-weather-watch-face",
        "date": "2026-12-07",
        "title": "Esferas Garmin con el tiempo y la previsión · Glean",
        "h1": "Esferas Garmin con el tiempo",
        "description": "Esferas que muestran el tiempo: la temperatura, la máxima y la mínima del día, una previsión "
                       "dibujada como paisaje, la salida y la puesta del sol, y por qué una esfera a veces muestra --.",
        "text": """
Un reloj Garmin recibe el tiempo de tu teléfono: Garmin Connect obtiene la previsión para donde estás y se la pasa al reloj al sincronizar. Una esfera puede mostrar todo eso, desde la temperatura de ahora hasta las próximas doce horas.

## La previsión como imagen

En [[prognos]] el paisaje es la previsión: una colina cuya cresta es la temperatura de las próximas doce horas, la hora más cálida en lo más alto, con trazos de lluvia sobre las horas que probablemente estén mojadas y, debajo, la temperatura dentro de tres, seis y nueve horas. [[dygn]] dibuja tu día como un anillo de 24 horas iluminado de la salida a la puesta del sol, bajo un cielo del color de la hora, con el tiempo y la máxima y la mínima del día. [[karta]] da ocho datos sobre un mapa topográfico oscuro, el tiempo entre ellos.

[[cards:prognos,dygn,karta]]

## El tiempo en su sitio

Algunas esferas guardan un sitio para el tiempo junto a la hora. [[klar]] lo muestra al pie de su enorme hora apilada, junto a la fecha; [[tavla]] empieza con él en una de sus cuatro baldosas grandes; [[dag]] lo muestra bajo el día de la semana.

[[cards:klar,tavla,dag]]

## En cualquier hueco

En cada esfera de Glean con datos, un hueco puede mostrar:

- El tiempo: la temperatura de ahora, con un icono del cielo
- La máxima y la mínima previstas del día, como 19°/9°
- La próxima salida o puesta del sol

Elígelos en los ajustes de la esfera; [[customize-garmin-watch-face|Cómo cambiar lo que muestra tu esfera]] lo explica. Las temperaturas siguen la unidad de tu reloj, y las esferas de pago te dejan elegir °C o °F solo para la esfera.

## Un cielo que sigue al sol

En [[fjell]], [[hav]], [[eng]], [[blom]] y [[lov]] el propio cielo dice el momento del día: pasa del alba al día, al atardecer y a la noche según dónde está de verdad el sol, calculado a partir de tu ubicación.

[[cards:fjell,hav,eng]]

## Cuando el tiempo muestra --

Una esfera muestra -- donde no tiene nada cierto que mostrar, nunca una suposición. El tiempo aparece en cuanto el reloj recibe una previsión: mantén el teléfono conectado y Garmin Connect abierto, y comprueba que el resumen del tiempo del propio reloj lo muestra. La salida y la puesta del sol necesitan saber dónde estás, por la ubicación del tiempo o tu última actividad con GPS. La [[help|página de ayuda]] explica cada caso.
""",
    },
    {
        "slug": "garmin-moon-phase-watch-face",
        "date": "2026-12-07",
        "title": "Esferas Garmin con la fase lunar · Glean",
        "h1": "Esferas Garmin con la fase lunar",
        "description": "Esferas que muestran la luna en su fase real de esta noche, calculada en el reloj: en una ventana "
                       "a las seis, junto a la fecha, sobre un cementerio, un campo de calabazas o el mar.",
        "text": """
Pocas esferas muestran la luna como está de verdad esta noche. Estas sí: cada una calcula la fase en el reloj, solo a partir de la fecha, y dibuja la luna desde un fino creciente hasta la llena y de vuelta. No necesita teléfono ni conexión, así que acierta en el sendero y en el mar.

## En una ventana

[[natt]] es una esfera analógica gótica: agujas color hueso sobre una placa oscura y, a las seis, una ventana semicircular al cielo nocturno, con la luna en su fase real. [[stjarna]] ilumina tu constelación del zodiaco en estrellas reales con tu Body Battery y pone la luna junto a la fecha; la pantalla siempre encendida conserva su borde iluminado.

[[cards:natt,stjarna,raket]]

[[raket]] hace volar un cohete alrededor de la esfera de la Tierra a la Luna mientras caminas, y lo posa junto a la luna, en la fase de esta noche, cuando cumples tu objetivo de pasos.

## En un paisaje

- [[hav]]: al anochecer el cielo pasa a Måne, la luna sobre el agua en su fase real, con su camino de luz en el mar.
- [[dimma]]: un cementerio en una colina bajo la luna, cuya niebla se levanta a medida que se llena tu Body Battery. Es gratuita.
- [[pumpa]]: un campo de calabazas bajo una luna de cosecha, cuyos farolillos se encienden mientras caminas. También es gratuita.

[[cards:hav,dimma,pumpa]]

## Por qué la luna

La luna llena ilumina una carrera nocturna o una vuelta tardía a casa; la luna nueva da el cielo más oscuro para las estrellas. Pescadores, fotógrafos y jardineros se organizan según ella, y a algunos simplemente les gusta saberlo. La página de cada esfera indica los relojes en los que funciona, y [[install-garmin-watch-face|cómo instalar una esfera]] explica los pasos.
""",
    },
    {
        "slug": "easy-to-read-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Esferas Garmin fáciles de leer: números grandes, sin gafas · Glean",
        "h1": "Esferas Garmin fáciles de leer",
        "description": "Esferas que lees sin gafas, a pleno sol o medio dormido: cifras grandes, mucho contraste, temas "
                       "claros y un reloj del día que dice qué día es.",
        "text": """
La pantalla de un reloj es pequeña, y muchas esferas la llenan de letra pequeña. Estas están hechas para leerse con el brazo extendido, de un vistazo, sin gafas: cifras grandes, formas sencillas y mucho contraste, y nada en la esfera que no necesites.

## Las cifras más grandes

[[stor]] pone las horas sobre los minutos, cada línea casi un tercio de la altura de la pantalla: la lees desde el otro lado de la habitación. [[klar]] también las apila, el doble de altas de lo que permite una sola línea, con un dato a cada lado. [[siffra]] hace las cifras tan grandes como caben en la pantalla redonda, con un indicador a cada lado, y tiene una edición de prueba gratuita.

[[cards:stor,klar,siffra]]

## Cifras grandes y tus datos

[[tavla]] pone la hora en una línea con cifras de señal de tráfico y, debajo, cuatro datos en letra grande sobre baldosas, con tu objetivo del día en el borde. [[rad]] mantiene las mismas cifras con dos datos en pastillas redondeadas. [[ruta]] da a cada dato una baldosa de color intenso, cada número tan grande como su baldosa permite.

[[cards:tavla,rad,ruta]]

## Analógica, sin gafas

[[visare]] tiene doce números grandes alrededor de la esfera y dos agujas que no puedes confundir: una aguja horaria corta, ancha y blanca, y una minutera larga en color. Donde una aguja cruza un dato, se abre en contorno, para que nada quede oculto.

## Un reloj del día

[[dag]] te dice qué día es: MIÉRCOLES con todas sus letras a lo ancho de la pantalla y, debajo, MAÑANA, TARDE, ATARDECER o NOCHE, con la hora y la fecha. Está hecha para quien quiere saber el día de un vistazo, y para quien prepara un reloj para su padre, su madre o sus abuelos.

[[cards:visare,dag]]

## Clara u oscura

Tavla, Rad, Stor, Visare y Dag tienen un tema Papel: cifras oscuras sobre fondo claro, para quien lee mejor así. En una pantalla memory-in-pixel, como la de un fēnix Solar, un Forerunner 255 o un Instinct, un fondo claro se lee mejor a pleno sol. En una pantalla AMOLED, las cifras claras sobre negro se leen mejor de noche.

## Haz cualquier esfera más sencilla

Menos se lee más rápido. En los ajustes de cualquier esfera, desactiva los datos que no necesitas, oculta los segundos y elige 12 o 24 horas; [[customize-garmin-watch-face|Cómo cambiar lo que muestra tu esfera]] lo explica. La [[big-numbers|página de números grandes]] muestra todas las esferas de cifras grandes.
""",
    },
    {
        "slug": "garmin-watch-face-battery-life",
        "date": "2026-12-07",
        "title": "¿Gastan batería las esferas de Garmin? Pantalla siempre encendida y autonomía · Glean",
        "h1": "Las esferas y la batería de tu Garmin",
        "description": "Lo que cuesta en batería una esfera Connect IQ, lo que cuesta la pantalla siempre encendida en un "
                       "Garmin AMOLED y los ajustes que hacen durar más tu reloj.",
        "text": """
Una esfera de la Connect IQ Store funciona en tu reloj como las de Garmin: se dibuja una vez por minuto y duerme entre medias. Lo que decide tu batería es sobre todo la pantalla y los sensores, no la esfera. Pero en un reloj AMOLED un ajuste pesa más que todos los demás, y una esfera puede abaratarlo.

## En un reloj AMOLED, lo que más pesa es la pantalla siempre encendida

Un Venu, un vívoactive 5 o 6, un Forerunner 165, 265, 570, 965 o 970, un fēnix 8 AMOLED o un epix enciende él mismo cada píxel de su pantalla. Con la pantalla siempre encendida, mantiene parte de ellos encendidos todo el día y toda la noche, y las propias cifras de batería de Garmin para estos relojes bajan claramente con ella activada. Se cambia en los ajustes de pantalla del reloj. Desactivada, la pantalla se enciende cuando levantas la muñeca y se apaga cuando la bajas.

## Lo que dibuja una esfera mientras el reloj descansa

Si mantienes la pantalla siempre encendida, la esfera decide cuánto de la pantalla queda iluminado. Cada esfera de Glean dibuja para ello una esfera aparte, diseñada y no solo atenuada: sin la imagen, la hora en un trazo fino, unas pocas marcas. Cada una enciende menos de una décima parte de los píxeles, y muchas mucho menos: [[atelier]] mantiene sus agujas y cuatro índices en contorno al 1 %, [[artefact]] sus cifras como alambre fino al 1 %, [[fjell]] su silueta de montañas y la hora al 3 %, [[klar]] su hora apilada al 4 %.

[[cards:atelier,artefact,klar]]

## Esferas oscuras en AMOLED

En una pantalla AMOLED un píxel negro está apagado, así que una esfera oscura gasta menos que una clara incluso con la pantalla encendida. Guarda los temas claros, como nuestros temas Papel, para las pantallas memory-in-pixel y el sol fuerte, y elige un tema oscuro en un reloj AMOLED.

## En un reloj memory-in-pixel

Un fēnix Solar, un Forerunner 255 o 955, un Instinct o un Enduro tienen una pantalla siempre encendida que casi no cuesta nada mostrar, así que allí no hay dilema. Una esfera con segundos se despierta cada segundo para redibujar una zona pequeña: Garmin le da para ello un presupuesto de energía estricto y detiene los segundos si una esfera lo supera. Desactiva los segundos en los ajustes de la esfera para ahorrar incluso eso.

## Qué más lee una esfera

Las esferas de Glean leen lo que el reloj ya tiene: el tiempo como mucho una vez por minuto, las gráficas del propio historial del reloj poco a poco. Ninguna pide tu ubicación, así que ninguna enciende el GPS.

## Los ajustes que más ahorran

- En AMOLED: la pantalla siempre encendida desactivada, o activada con una esfera cuya versión en reposo sea sobria.
- En AMOLED: un tema oscuro.
- Los segundos desactivados, en cualquier pantalla.
- Menos brillo de pantalla, en los ajustes del reloj.
- Pulse Ox todo el día, en los ajustes de salud del reloj, gasta más que cualquier esfera: cámbialo a durante el sueño o desactívalo.

[[customize-garmin-watch-face|Cómo cambiar lo que muestra tu esfera]] explica los ajustes de una esfera.
""",
    },
    {
        "slug": "garmin-watch-face-icons-explained",
        "date": "2026-12-11",
        "title": "Iconos y símbolos de las esferas Garmin: qué significan · Glean",
        "h1": "Iconos y símbolos de las esferas Garmin, explicados",
        "description": "Qué significan los pequeños dibujos de una esfera Garmin: corazón, huellas, llama, rayo, "
                       "escaleras, el móvil, la campana y la luna, y por qué un dato muestra --.",
        "text": """
Una esfera tiene sitio para un número, no para la palabra que dice qué es. Por eso las esferas rotulan cada dato con un pequeño dibujo: un corazón para la frecuencia cardiaca, unas huellas para los pasos. La mayoría de las esferas, entre ellas las de Garmin, usan dibujos del mismo tipo para las mismas cosas, aunque cada una los dibuja a su manera. Esto es lo que significan, tal como los dibujan nuestras esferas.

## Los datos

- Un corazón: tu frecuencia cardiaca ahora, en pulsaciones por minuto.
- Unas huellas: los pasos de hoy.
- Una llama: las calorías quemadas hoy.
- Un camino sinuoso: la distancia de hoy, en kilómetros o millas según esté configurado tu reloj.
- Unas escaleras: los pisos subidos hoy.
- Un cronómetro: los minutos de intensidad de esta semana, los minutos de actividad moderada o intensa que Garmin cuenta para un objetivo semanal.
- Un rayo: Body Battery, la estimación de Garmin de la energía que tienes en reserva, de 0 a 100.
- Una cabeza con un engranaje: el estrés, de 0 a 100; por debajo de 25 es reposo.
- Unas montañas: la altitud, en metros o pies.
- Un dial: la presión barométrica.
- Unos pulmones: la respiración, tus respiraciones por minuto.
- Una gota con O2: Pulse Ox, el oxígeno en tu sangre.
- Un reloj de arena: el tiempo de recuperación, las horas que faltan para que estés listo para volver a entrenar duro.
- Un corazón con franjas: VO2 máx., la medida de Garmin de tu forma física.
- Una luna creciente: la puntuación de sueño de anoche, sobre 100.

## El tiempo y el sol

- Un sol, nubes, lluvia, nieve, tormenta o niebla: el tiempo ahora, con la temperatura al lado.
- Un termómetro: la máxima y la mínima previstas del día, escritas como 19°/9°.
- Un sol en el horizonte: la próxima salida del sol, con sus rayos, o la próxima puesta, un medio sol que se hunde bajo la línea.

## Los símbolos de arriba

Algunos símbolos no son datos sino el estado del reloj, y una esfera bien hecha solo los muestra cuando tienen algo que decir:

- Una batería: la carga del reloj, su nivel y a menudo un porcentaje.
- Un símbolo de Bluetooth tachado, o un móvil: tu móvil no está conectado, así que no llegan notificaciones ni el tiempo.
- Una campana, a menudo con un número: notificaciones pendientes.
- Un círculo con una barra o, en muchas esferas, una luna creciente: el modo no molestar está activado.
- Un despertador: hay una alarma puesta.

En nuestras esferas una luna siempre significa puntuación de sueño, y el modo no molestar es siempre el círculo con una barra, así que nunca se confunden.

## Palabras cortas en lugar de dibujos

Algunas esferas rotulan sus datos con palabras cortas, como lo haría un terminal o un instrumento: HR para la frecuencia cardiaca, STP los pasos, CAL las calorías, FLR los pisos, BOD Body Battery, STR el estrés, ELV la altitud, PRS la presión, TMP la temperatura, SUN la salida o la puesta del sol, REC la recuperación, SLP la puntuación de sueño. [[logg]] se lee como un terminal; [[blackline]] marca cada uno de sus seis campos con su icono sobre una lectura en letra de plantilla.

[[cards:datum,blackline,matare]]

## Cuando un dato muestra --

Dos guiones significan que la esfera aún no tiene nada cierto que mostrar, y no va a adivinarlo: el tiempo, hasta que el reloj recibe una previsión del móvil; la salida y la puesta del sol, hasta que sabe dónde estás; el VO2 máx., hasta que hayas corrido o caminado al aire libre lo suficiente para que Garmin lo calcule. La [[help|página de ayuda]] explica cada caso.

## Elige qué muestra cada sitio

En cada esfera de Glean con datos, cada sitio puede mostrar cualquiera de hasta veinte datos, o quedar vacío, y su dibujo sigue lo que elijas: [[customize-garmin-watch-face|cómo cambiar lo que muestra tu esfera]] lo explica. El manual de tu reloj enumera los iconos de estado de las esferas de Garmin.
""",
    },
    {
        "slug": "garmin-fenix-9-watch-faces",
        "date": "2026-12-11",
        "title": "Esferas para Garmin fēnix 9, fēnix 9 Pro y Pro Solar · Glean",
        "h1": "Esferas para el Garmin fēnix 9",
        "description": "Esferas de Connect IQ para cada fēnix 9: el AMOLED de 43, 47 y 51 mm, el Pro y su pantalla "
                       "de 51 mm, la pantalla memory-in-pixel del Pro Solar y cómo cambiar la esfera.",
        "text": """
Todas las esferas de Glean funcionan en todos los fēnix 9: el fēnix 9 de 43, 47 y 51 mm, el fēnix 9 Pro de 43, 47 y 51 mm y el fēnix 9 Pro Solar de 47 y 51 mm. Entre ellos hay cuatro pantallas, y cada esfera está dibujada para cada una, con su tipografía y sus cifras hechas para ese tamaño en lugar de estiradas desde otro.

## Qué pantalla tiene tu fēnix 9

- fēnix 9 y fēnix 9 Pro, 43 mm: AMOLED, 416 por 416 píxeles.
- fēnix 9 de 47 y 51 mm, y fēnix 9 Pro de 47 mm: AMOLED, 454 por 454.
- fēnix 9 Pro de 51 mm: AMOLED, 466 por 466, la pantalla más grande de todos los relojes en los que funcionan nuestras esferas.
- fēnix 9 Pro Solar de 47 y 51 mm: memory-in-pixel, 260 y 280 píxeles, siempre encendida y muy legible a pleno sol.

## Cambiar la esfera en un fēnix 9

1. Instala la esfera desde la app Connect IQ Store en el móvil, con tu fēnix 9 seleccionado arriba: [[install-garmin-watch-face|cómo instalar una esfera]] lo explica.
2. En el reloj, desde la esfera, mantén pulsado el botón MENU (el del centro a la izquierda) y elige el menú de la esfera del reloj.
3. Desplázate hasta la esfera y selecciónala. Sus ajustes están en el móvil, en la app Connect IQ Store.

## En el AMOLED

Las esferas construidas sobre una imagen lucen al máximo sobre los negros profundos del AMOLED: la aurora de [[norrsken]] sobre montañas nevadas, el árbol fractal de luz de brasa de [[gren]], la ola que rompe de [[dyning]]. Cuando el reloj reposa, la pantalla siempre encendida deja fuera la imagen y mantiene iluminada una esfera austera, algo que importa en un reloj que llevas días seguidos en la montaña: [[garmin-watch-face-battery-life|lo que cuesta una esfera en batería]] lo explica.

[[cards:norrsken,gren,dyning]]

## En el Pro Solar

La pantalla memory-in-pixel del Pro Solar muestra 64 colores y necesita luz en lugar de gastarla. En ella se leen mejor las esferas de cifras grandes y mucho contraste: [[klar]], [[stor]] con su tema Papel y [[kol]], un panel táctico sobre carbono tejido. Aquí los segundos siguen corriendo con la muñeca bajada.

[[cards:klar,stor,kol]]

## Datos para jornadas largas

Un fēnix es para días en la montaña, y una esfera de datos reúne en una pantalla lo que consultas. [[karta]] coloca tus datos y un indicador en el borde sobre un mapa topográfico oscuro; [[lage]] da a cada dato un veredicto, por delante o por detrás; [[blackline]] lleva una cinta de rumbo en directo en la parte de arriba, una brújula en la propia esfera; y [[flyg]] lee tu altitud como el altímetro de un piloto.

[[cards:karta,lage,blackline]]

## Lo que añade el fēnix 9

- Pantalla táctil: mantén pulsado un dato en una esfera de pago de Glean y el reloj abre su propio vistazo; mantén pulsada la fecha para tu calendario.
- VO2 máx. y puntuación de sueño como datos, junto a la frecuencia cardiaca, Body Battery, el estrés y el resto: [[garmin-watch-face-icons-explained|qué significa cada icono]].
- La memoria para llevar una imagen generada detrás de la esfera.

¿Vienes de un fēnix 8? [[garmin-fenix-8-watch-faces|Esferas para el fēnix 8]] muestra lo que le va; una esfera que compraste funciona también en tu reloj nuevo, sin pagar dos veces.
""",
    },
    {
        "slug": "garmin-venu-watch-faces",
        "date": "2026-12-11",
        "title": "Esferas para Garmin Venu 4, Venu 3 y Venu 2 · Glean",
        "h1": "Esferas para el Garmin Venu",
        "description": "Esferas de Connect IQ para Venu 4, Venu 3, 3S, Venu 2, 2S y 2 Plus: cómo cambiar la esfera, "
                       "qué esferas le van a la pantalla AMOLED y lo que cuesta la pantalla siempre encendida.",
        "text": """
El Venu es el smartwatch de diario de Garmin, con una pantalla AMOLED luminosa que muestra una esfera en su mejor versión. Todas las esferas de Glean funcionan en el Venu 4 de 41 y 45 mm, el Venu 3 y 3S, y el Venu 2, 2S y 2 Plus, cada una dibujada para el tamaño de su pantalla.

## Cambiar la esfera en un Venu

1. Instala la esfera desde la app Connect IQ Store en el móvil, con tu Venu seleccionado arriba: [[install-garmin-watch-face|cómo instalar una esfera]] lo explica.
2. En el reloj, mantén pulsada la esfera, o abre los ajustes del reloj y elige el menú de la esfera del reloj.
3. Desliza hasta la esfera y selecciónala. Sus ajustes están en el móvil, en la app Connect IQ Store.

## Esferas hechas para el AMOLED

La pantalla de un Venu muestra negros profundos y toda la gama de color. [[norrsken]] pone cifras grandes sobre la aurora boreal; [[blom]], una rama de cerezo cuyas flores son tu Body Battery, bajo un cielo que sigue al sol; [[glimt]], un saludo suave sobre un degradado azul, violeta y rosa.

[[cards:norrsken,blom,glimt]]

## Esferas elegantes para el Venu más pequeño

En el Venu 4 de 41 mm, el Venu 3S y el Venu 2S, una esfera de detalle fino se lee como una joya. [[parla]] tiene una esfera de nácar con agujas de oro rosa y piedras talladas en las horas; [[krans]], una corona de rosas que abre una flor por cada doceava parte de tu objetivo de pasos; [[stjarna]], tu constelación del zodiaco en estrellas reales, con la luna en su fase real.

[[cards:parla,krans,stjarna]]

## La pantalla siempre encendida en un Venu

Con la pantalla siempre encendida, un Venu mantiene iluminada parte de la pantalla mientras no la miras, y su batería se agota claramente más rápido. Cada esfera de Glean dibuja su propia versión austera para ese modo, que enciende menos de una décima parte de los píxeles, y deja fuera su imagen. Desactiva la pantalla siempre encendida y la esfera se enciende cuando levantas la muñeca. [[garmin-watch-face-battery-life|Las esferas y la batería de tu Garmin]] lo explica.

## Mantener pulsado

En un Venu 3 o 4, mantén pulsado un dato en una esfera de pago de Glean y el reloj abre su propio vistazo, con todo el detalle; mantén pulsada la fecha para abrir tu calendario. El Venu 3 y el 4 también dan a una esfera tu puntuación de sueño y tu VO2 máx.

## Qué Venu

El Venu original solo admite las esferas gratuitas y las ediciones de prueba gratuitas, porque Garmin no vende esferas de pago para él. El Venu Sq y el Venu X1 tienen pantallas rectangulares, y nuestras esferas están dibujadas para pantallas redondas.

Cuando algo no se ve como debería, [[garmin-watch-face-not-showing|una esfera que no se instala o no aparece]] tiene las soluciones.
""",
    },
    {
        "slug": "garmin-vivoactive-watch-faces",
        "date": "2026-12-11",
        "title": "Esferas para Garmin vívoactive 6 y vívoactive 5 · Glean",
        "h1": "Esferas para el Garmin vívoactive",
        "description": "Esferas de Connect IQ para vívoactive 6 y vívoactive 5: cómo cambiar la esfera, esferas que "
                       "le van a la luminosa pantalla AMOLED y cuáles funcionan en el vívoactive 4.",
        "text": """
El vívoactive 5 y el 6 comparten pantalla: un AMOLED redondo y luminoso de 390 por 390 píxeles, táctil y con dos botones. Todas las esferas de Glean funcionan en ambos, dibujadas para esa pantalla.

## Cambiar la esfera en un vívoactive 5 o 6

1. Instala la esfera desde la app Connect IQ Store en el móvil, con tu vívoactive seleccionado arriba: [[install-garmin-watch-face|cómo instalar una esfera]] lo explica.
2. En el reloj, mantén pulsada la esfera, o abre los ajustes del reloj y elige el menú de la esfera del reloj.
3. Desliza hasta la esfera y selecciónala. Sus ajustes están en el móvil, en la app Connect IQ Store.

Si la esfera no cambia, o la nueva no está en la lista, normalmente la instalación aún no ha llegado al reloj: [[garmin-watch-face-not-showing|una esfera que no se instala o no aparece]] tiene las soluciones.

## Esferas para una pantalla luminosa

El AMOLED del vívoactive hace brillar el color. [[lov]] es una rama de arce cuyas hojas de otoño son tu Body Battery, que caen a medida que el día gasta tu energía; [[raket]] hace volar un cohete alrededor de la esfera hacia la luna mientras caminas; [[kompis]] cuida de una pequeña mascota cuyo humor sigue tu Body Battery.

[[cards:lov,raket,kompis]]

## Para cada día y cada entrenamiento

Un vívoactive se lleva para todo, y estas esferas te dan el día de un vistazo: [[ringar]] pone tres anillos de objetivo alrededor de una hora grande y tranquila; [[ruta]] coloca tus datos en llamativas baldosas de color, legibles con el brazo extendido; [[vecka]] dibuja tu semana como siete barras frente a tu objetivo.

[[cards:ringar,ruta,vecka]]

## Mantener pulsado

Mantén pulsado un dato en una esfera de pago de Glean y el reloj abre su propio vistazo, con todo el detalle; mantén pulsada la fecha para tu calendario.

## Batería

En un vívoactive AMOLED, lo que decide tu batería es la pantalla siempre encendida, más que cualquier esfera. Cada esfera de Glean dibuja su propia versión austera para ese modo; con él desactivado, la esfera se enciende cuando levantas la muñeca. [[garmin-watch-face-battery-life|Las esferas y la batería de tu Garmin]] lo explica.

## El vívoactive 4, 4S y 3 Music

Garmin no vende esferas de pago para estos relojes, así que nuestras esferas de pago no están en su tienda. Las gratuitas sí, [[vila]], [[fjaril]] y [[lykt]], y también las ediciones de prueba gratuitas de [[siffra]], [[kol]], [[gitter]] y [[flyg]]: cuando acaban los dos días de una prueba, un [[unlock|código de desbloqueo]] de este sitio te la deja.
""",
    },
    {
        "slug": "garmin-forerunner-165-watch-faces",
        "date": "2026-12-11",
        "title": "Esferas para Garmin Forerunner 165, 170 y 70 · Glean",
        "h1": "Esferas para el Garmin Forerunner 165",
        "description": "Esferas de Connect IQ para el Forerunner 165 y 165 Music, y el 170 y el 70 que comparten su "
                       "pantalla: cómo cambiar la esfera y cuáles le van a un reloj de running AMOLED.",
        "text": """
El Forerunner 165 llevó una pantalla AMOLED al reloj de running más asequible de Garmin: 390 por 390 píxeles, luminosa y nítida. El Forerunner 170 y el 70 tienen la misma pantalla, y todas las esferas de Glean funcionan en los tres, ediciones Music incluidas, dibujadas para ese tamaño.

## Cambiar la esfera en un Forerunner 165

1. Instala la esfera desde la app Connect IQ Store en el móvil, con tu Forerunner seleccionado arriba: [[install-garmin-watch-face|cómo instalar una esfera]] lo explica.
2. En el reloj, desde la esfera, mantén pulsado el botón UP (también pone MENU) y elige el menú de la esfera del reloj.
3. Desplázate hasta la esfera y selecciónala. Sus ajustes están en el móvil, en la app Connect IQ Store.

## Grande y clara entre carrera y carrera

En un reloj de este tamaño, una esfera que se lee de un vistazo en plena zancada vale mucho. [[tavla]] pone la hora en cifras de señal de tráfico con cuatro datos en letra grande debajo; [[siffra]] hace las cifras tan grandes como caben en la pantalla redonda, y tiene una edición de prueba gratuita; [[klar]] apila las horas sobre los minutos.

[[cards:tavla,siffra,klar]]

## Datos de entrenamiento en la esfera

Pon un hueco en tiempo de recuperación y verás cuándo estás listo para volver a entrenar duro; la frecuencia cardiaca, Body Battery y el estrés muestran cómo va el día. [[lage]] da a cada dato un veredicto, por delante o por detrás; [[kurva]] traza las últimas horas de frecuencia cardiaca, Body Battery y estrés; [[vecka]] dibuja tu semana como siete barras frente a tu objetivo. [[garmin-running-watch-face|Esferas para corredores]] tiene más.

[[cards:lage,kurva,vecka]]

## Una imagen en el AMOLED

La pantalla del 165 también hace justicia al color: la aurora boreal de [[norrsken]], el árbol fractal de luz de brasa de [[gren]], el atardecer de neón sobre el mar de [[kust]].

[[cards:norrsken,gren,kust]]

## Pantalla táctil y batería

El Forerunner 165 tiene pantalla táctil: mantén pulsado un dato en una esfera de pago de Glean y el reloj abre su propio vistazo, y mantén pulsada la fecha para tu calendario. Con la pantalla siempre encendida la batería se agota más rápido; cada esfera de Glean dibuja su propia versión austera para ese modo, y [[garmin-watch-face-battery-life|las esferas y la batería de tu Garmin]] explica la elección.

La [[garmin-forerunner-watch-faces|guía del Forerunner]] cubre todos los demás Forerunner, y la [[garmin-forerunner-970-watch-faces|guía del Forerunner 970]], el buque insignia.
""",
    },
    {
        "slug": "garmin-forerunner-970-watch-faces",
        "date": "2026-12-11",
        "title": "Esferas para Garmin Forerunner 970, 965 y 570 · Glean",
        "h1": "Esferas para el Garmin Forerunner 970",
        "description": "Esferas de Connect IQ para el Forerunner 970 y los 965 y 570 de 47 mm que comparten su "
                       "pantalla: cómo cambiar la esfera, esferas de datos para entrenar e imágenes para el AMOLED.",
        "text": """
El Forerunner 970 es el reloj de running insignia de Garmin, con una pantalla AMOLED de 454 por 454 píxeles; el Forerunner 965 y el 570 de 47 mm la comparten, y el 570 de 42 mm tiene una de 390 píxeles. Todas las esferas de Glean funcionan en todos ellos, dibujadas para cada tamaño.

## Cambiar la esfera en un Forerunner 970

1. Instala la esfera desde la app Connect IQ Store en el móvil, con tu Forerunner seleccionado arriba: [[install-garmin-watch-face|cómo instalar una esfera]] lo explica.
2. En el reloj, desde la esfera, mantén pulsado el botón UP (también pone MENU) y elige el menú de la esfera del reloj; o mantén pulsada la propia esfera.
3. Desplázate hasta la esfera y selecciónala. Sus ajustes están en el móvil, en la app Connect IQ Store.

## Datos para un bloque de entrenamiento

Un reloj para entrenar en serio merece una esfera que muestre dónde estás. [[lage]] da un veredicto a cada dato alrededor de su hora grande: por delante o por detrás de tu ritmo, subiendo o bajando. [[knut]] tiene seis datos, dos indicadores de objetivo y ayer, hoy y mañana dentro de un cordón trenzado. [[logg]] muestra siete líneas de datos, cada una con una barra hacia su objetivo o una minigráfica de dos horas.

[[cards:lage,knut,logg]]

Cualquier hueco puede mostrar el tiempo de recuperación, el VO2 máx. o la puntuación de sueño, los datos que el 970 da a una esfera y los relojes más antiguos no pueden: [[garmin-watch-face-icons-explained|qué significa cada icono]]. [[garmin-running-watch-face|Esferas para corredores]] tiene más.

## Una imagen en el gran AMOLED

La pantalla del 970 es lo bastante grande y nítida para una esfera construida sobre una imagen: la aurora de [[norrsken]], la ola de luz turquesa de [[dyning]], el helecho fractal de [[ormbunke]].

[[cards:norrsken,dyning,ormbunke]]

## Pantalla táctil y batería

Mantén pulsado un dato en una esfera de pago de Glean y el reloj abre su propio vistazo; mantén pulsada la fecha para tu calendario. Con la pantalla siempre encendida la batería se agota más rápido, por eso cada esfera de Glean dibuja su propia versión austera para ese modo: [[garmin-watch-face-battery-life|las esferas y la batería de tu Garmin]] lo explica.

La [[garmin-forerunner-watch-faces|guía del Forerunner]] cubre todos los demás Forerunner, y la [[garmin-forerunner-165-watch-faces|guía del Forerunner 165]], el AMOLED más pequeño.
""",
    },
    {
        "slug": "garmin-fenix-7-epix-watch-faces",
        "date": "2026-12-11",
        "title": "Esferas para Garmin fēnix 7 y epix (Gen 2, Pro) · Glean",
        "h1": "Esferas para el Garmin fēnix 7 y el epix",
        "description": "Esferas de Connect IQ para fēnix 7, 7S, 7X y Pro, y epix Gen 2 y epix Pro: cómo cambiar la "
                       "esfera, qué le va a memory-in-pixel y a AMOLED, y los datos que muestra.",
        "text": """
El fēnix 7 y el epix (Gen 2) son el mismo reloj con dos tipos de pantalla: el fēnix 7, una memory-in-pixel, siempre encendida y muy legible al sol; el epix, una AMOLED. Todas las esferas de Glean funcionan en todos ellos, del fēnix 7S al epix Pro de 51 mm, dibujadas para cada pantalla.

## Qué pantalla tiene el tuyo

- fēnix 7S y 7S Pro: memory-in-pixel, 240 píxeles.
- fēnix 7 y 7 Pro: memory-in-pixel, 260 píxeles.
- fēnix 7X y 7X Pro, con el Enduro 2 y el tactix 7: memory-in-pixel, 280 píxeles.
- epix Pro de 42 mm: AMOLED, 390 píxeles. epix (Gen 2) y epix Pro de 47 mm: 416. epix Pro de 51 mm: 454.

## Cambiar la esfera

1. Instala la esfera desde la app Connect IQ Store en el móvil, con tu reloj seleccionado arriba: [[install-garmin-watch-face|cómo instalar una esfera]] lo explica.
2. En el reloj, desde la esfera, mantén pulsado el botón MENU (el del centro a la izquierda) y elige el menú de la esfera del reloj.
3. Desplázate hasta la esfera y selecciónala. Sus ajustes están en el móvil, en la app Connect IQ Store.

## En un fēnix 7

La memory-in-pixel muestra 64 colores y se lee mejor con mucha luz, así que le van las esferas de cifras grandes y mucho contraste, y los segundos siguen corriendo con la muñeca bajada. [[klar]] dibuja una hora oscura sobre fondo claro; [[blackline]] es un instrumento táctico con una cinta de rumbo en directo, una brújula en la parte de arriba de la esfera; [[fjell]] es una montaña que se llena de nieve a medida que te mueves, bajo un cielo que sigue al sol.

[[cards:klar,blackline,fjell]]

## En un epix

El AMOLED del epix hace brillar una imagen: la aurora boreal de [[norrsken]], la esfera gótica de [[natt]] con la luna en su fase real, el árbol fractal de luz de brasa de [[gren]]. En reposo, la pantalla siempre encendida mantiene iluminada una esfera austera y deja fuera la imagen: [[garmin-watch-face-battery-life|lo que cuesta una esfera en batería]] lo explica.

[[cards:norrsken,natt,gren]]

## Los campos de datos

Un fēnix muestra mucho, y una esfera de datos lo ordena para que puedas leerlo: [[datum]] pone sus datos alrededor de una hora grande y clara; [[karta]] coloca tus datos y un indicador en el borde sobre un mapa topográfico oscuro; [[kol]] da una hora enorme, dos indicadores en arco y cinco datos sobre carbono tejido. Cada dato lleva su icono: [[garmin-watch-face-icons-explained|qué significa cada icono]].

[[cards:datum,karta,kol]]

## Pantalla táctil en el fēnix 7 y el epix

Los dos tienen pantalla táctil: mantén pulsado un dato en una esfera de pago de Glean y el reloj abre su propio vistazo; mantén pulsada la fecha para tu calendario. ¿Pasarás más adelante a un fēnix 8 o 9? Una esfera que compraste se viene contigo: mira [[garmin-fenix-8-watch-faces|el fēnix 8]] y [[garmin-fenix-9-watch-faces|el fēnix 9]].
""",
    },
    {
        "slug": "garmin-watch-face-not-showing",
        "date": "2026-12-11",
        "title": "Esfera Garmin que no aparece, no se instala o se queda en cola · Glean",
        "h1": "Cuando una esfera Garmin no se instala, no aparece o no cambia",
        "description": "Qué hacer cuando una esfera de Connect IQ se queda en cola, no se instala, no está en la lista "
                       "del reloj, no cambia, muestra -- o muestra un símbolo IQ.",
        "text": """
Instalar una esfera pasa por la app Connect IQ Store, Garmin Connect y Bluetooth hasta llegar al reloj. Cuando una esfera no aparece, uno de esos pasos aún no se ha completado. Estas son las causas habituales, en el orden en que conviene comprobarlas.

## Se queda en cola o no se instala

Una esfera que dice que está en cola espera a que el reloj sincronice. Pasa al reloj en cuanto este sincroniza con Garmin Connect en tu móvil.

1. Mantén el reloj cerca del móvil, con el Bluetooth activado.
2. Abre Garmin Connect en el móvil y sincroniza el reloj a mano: desliza hacia abajo en la pantalla principal, o usa el botón de sincronizar en la página de tu dispositivo.
3. Deja Garmin Connect abierto hasta que termine la sincronización; una esfera tarda un minuto o dos.
4. ¿Sigue en cola? Reinicia el reloj y el móvil, y vuelve a sincronizar.

Las dos apps deberían estar actualizadas, y el firmware del reloj también: una versión antigua de la app Connect IQ Store o del firmware es una causa frecuente.

## La esfera no está en la lista del reloj

Desde la esfera, abre la lista de esferas (mantén pulsado MENU o UP y elige el menú de la esfera del reloj, o mantén pulsada la esfera en un reloj táctil). Si la nueva esfera no está, la instalación no ha llegado al reloj: sincroniza como arriba. Comprueba también que el dispositivo elegido arriba en la app Connect IQ Store es el reloj que llevas puesto: si tienes más de un Garmin, una esfera puede ir al otro.

## El reloj está lleno

Un reloj admite un número limitado de esferas, apps y widgets. Cuando está lleno, no cabe uno nuevo. En la app Connect IQ Store, abre las esferas instaladas de tu reloj y elimina las que ya no llevas, y luego sincroniza. Una esfera que compraste se puede volver a instalar cuando quieras, sin pagar dos veces.

## La esfera no cambia

La esfera que seleccionas en el reloj es la que lleva. Si vuelve a la anterior, o la lista no se mueve, reinicia el reloj. En un reloj táctil, comprueba que la pantalla táctil no está bloqueada.

## Ajustes que no se aplican

Los ajustes de una esfera se guardan en el móvil y llegan al reloj en la siguiente sincronización. Guarda en la app Connect IQ Store, mantén el reloj cerca y sincroniza. Si siguen sin verse, cambia a otra esfera y vuelve, lo que hace que la esfera lea de nuevo sus ajustes.

## La esfera se congela o muestra un símbolo IQ

Una esfera que se ha detenido, o las letras IQ con un signo de exclamación donde debería estar la esfera, significa que la esfera ha encontrado un error. Reinicia primero el reloj. Si vuelve a pasar, busca en la tienda una actualización de la esfera y, si no la hay, escribe a su desarrollador por el contacto de su página en la tienda, como explica la [[help#contact|página de ayuda]]: arreglamos lo que se nos comunica.

## Un dato muestra --

Es la esfera siendo honesta, no rota: aún no tiene nada cierto que mostrar. El tiempo aparece en cuanto el reloj recibe una previsión del móvil; la salida y la puesta del sol, en cuanto sabe dónde estás. La [[help|página de ayuda]] explica cada caso, y [[garmin-watch-face-icons-explained|qué significa cada icono]], el resto de la esfera.

## Una prueba dice «Prueba terminada»

Una edición de prueba gratuita hace funcionar la esfera completa durante dos días; después se bloquea y muestra un código QR. Para quedarte la esfera, cómprala en la tienda o consigue aquí un [[unlock|código de desbloqueo]].
""",
    },
    {
        "slug": "garmin-sunrise-sunset-watch-face",
        "date": "2026-12-11",
        "title": "Esferas Garmin con la hora de salida y puesta del sol · Glean",
        "h1": "Esferas Garmin con la salida y la puesta del sol",
        "description": "Esferas que muestran la salida y la puesta del sol: como hora en cualquier hueco, un anillo de "
                       "luz de 24 horas, un arco de luz, un cielo que sigue al sol y la hora dorada.",
        "text": """
Tu Garmin sabe cuándo sale y se pone el sol donde estás, y una esfera puede mostrarlo: como la hora de la próxima salida o puesta del sol, como toda la luz del día dibujada alrededor de la esfera, o como un cielo del color de la hora. No necesita GPS: la esfera usa el lugar del tiempo de tu reloj, o el de tu última actividad.

## Toda la luz del día

[[dygn]] dibuja tu día como un anillo de 24 horas con el mediodía arriba, la luz de hoy iluminada en tonos cálidos de la salida a la puesta del sol y el sol en la hora que es ahora, con la salida y la puesta de hoy al pie, o la luz que queda. [[blackline]] lleva un arco de luz en la parte baja del borde que se llena de la salida a la puesta del sol, bajo una cinta de rumbo en directo.

[[cards:dygn,blackline]]

## Un cielo que sigue al sol

En estos paisajes el propio cielo te dice dónde está el sol: alba, día, atardecer y noche, calculados a partir de tu ubicación, nunca solo a partir del reloj.

- [[fjell]]: una montaña que se llena de nieve a medida que te mueves.
- [[hav]]: una cala cuya marea es tu Body Battery, con la luna sobre el agua al anochecer.
- [[eng]], [[blom]] y [[lov]]: un campo de lavanda, una rama de cerezo y una rama de arce.

[[cards:fjell,hav,eng]]

## La próxima salida o puesta del sol en cualquier hueco

En cada esfera de Glean con datos, cualquier hueco puede mostrar la próxima salida o puesta del sol: por la mañana, la puesta que viene; al anochecer, la próxima salida, marcadas con un sol en el horizonte. Elígelo en los ajustes de la esfera: [[customize-garmin-watch-face|cómo cambiar lo que muestra tu esfera]] lo explica. [[siffra]] además pasa sus cifras a rojos nocturnos tras la puesta del sol, para cuidar tu vista en la oscuridad.

## Hora dorada y hora azul

Para los fotógrafos, [[ljus]] es un widget para la luz misma: una cuenta atrás hasta la hora dorada y la hora azul en su vistazo, la luz de hoy alrededor de la esfera y una brújula hacia la puesta del sol.

[[cards:ljus,siffra]]

## Cuando la salida del sol muestra --

Una esfera muestra -- hasta que sabe dónde estás, en lugar de adivinarlo. Deja que el reloj reciba el tiempo a través de Garmin Connect en el móvil, o graba una actividad al aire libre con GPS, y aparecerán las horas. La [[help|página de ayuda]] lo explica.
""",
    },
    {
        "slug": "garmin-watch-face-with-seconds",
        "date": "2026-12-11",
        "title": "Esferas Garmin con segundos y segundero · Glean",
        "h1": "Esferas Garmin con segundos",
        "description": "Esferas con los segundos en cifras o un segundero de barrido: por qué en algunas pantallas los "
                       "segundos se detienen al bajar la muñeca y lo que cuestan en batería.",
        "text": """
Muchas esferas de Connect IQ solo muestran horas y minutos. Cada esfera de pago de Glean puede mostrar los segundos, y tiene un ajuste para desactivarlos. Que sigan corriendo con la muñeca bajada depende de la pantalla de tu reloj.

## Un segundero

En estas esferas analógicas los segundos tienen aguja propia:

- [[visare]]: un segundero fino con un contrapeso redondo que avanza a saltos o barre, sobre una esfera de doce números grandes.
- [[frost]]: un segundero con un copo de nieve como contrapeso, a saltos o de barrido, sobre una esfera de hielo.
- [[matare]]: un segundero que avanza a saltos o barre alrededor de una minutería, sobre tres indicadores de instrumento.
- [[atelier]]: un pequeño segundero que barre a las seis, en un contador propio, como en un reloj de vestir.
- [[flyg]]: una marca naranja que recorre el borde con los segundos, sobre el altímetro de un piloto.

[[cards:visare,frost,matare]]

## Segundos en cifras

Las esferas digitales ponen los segundos junto a la hora o debajo: [[kol]], junto a una enorme hora blanca sobre carbono tejido; [[knut]], junto a la hora con el número de semana; y [[datum]], con segundos en directo junto a la fecha. [[artefact]] hace latir cada segundo los dos puntos de neón entre sus tubos nixie.

[[cards:kol,knut,artefact]]

## Por qué los segundos se detienen con la muñeca bajada

- En una pantalla memory-in-pixel, como la de un fēnix 7, un fēnix Solar, un Forerunner 255 o un Instinct, los segundos corren todo el tiempo: Garmin deja que una esfera redibuje una pequeña parte de la pantalla cada segundo, dentro de un presupuesto de energía estricto.
- En una pantalla AMOLED, como la de un Venu, un vívoactive 5, un Forerunner 165 o 970, un fēnix 8 o un epix, los segundos se ven mientras la pantalla está encendida. La pantalla siempre encendida los deja fuera, para cuidar la pantalla y la batería.

## Lo que cuestan los segundos

Muy poco en una pantalla memory-in-pixel, porque la esfera solo redibuja la pequeña zona de los segundos. Si quieres hasta la última hora de batería, desactívalos en los ajustes de la esfera: [[garmin-watch-face-battery-life|las esferas y la batería de tu Garmin]] tiene los demás ajustes, que pesan más.

[[customize-garmin-watch-face|Cómo cambiar lo que muestra tu esfera]] explica los ajustes de una esfera, y la página de [[analog|esferas analógicas]] muestra todas las esferas con agujas.
""",
    },
    {
        "slug": "garmin-running-watch-face",
        "date": "2026-12-11",
        "title": "Las mejores esferas Garmin para corredores · Glean",
        "h1": "Esferas Garmin para corredores",
        "description": "Esferas para correr: tiempo de recuperación, VO2 máx., frecuencia cardiaca, Body Battery y la "
                       "actividad de tu semana en una pantalla, y cifras grandes que se leen en marcha.",
        "text": """
Durante una carrera tu reloj muestra sus pantallas de actividad, no la esfera. La esfera es lo que miras el resto del día: si te has recuperado, cómo va tu semana, cuánta energía te queda para el entrenamiento de esta noche. Estas esferas lo reúnen en una pantalla.

## Los datos que importan a un corredor

En cada esfera de Glean con datos, cada hueco puede mostrar cualquiera de hasta veinte datos. Para un corredor, los útiles son:

- Tiempo de recuperación: las horas que faltan para que estés listo para volver a entrenar duro.
- VO2 máx.: la medida de Garmin de tu forma física, en los relojes que lo dan.
- La frecuencia cardiaca ahora, y Body Battery y el estrés, para saber cómo estás hoy.
- Puntuación de sueño, para saber cómo fue anoche.
- Minutos de intensidad de esta semana, distancia y pasos de hoy.

En los relojes actuales, un hueco de Distancia también puede mostrar la distancia corrida esta semana, contada desde el primer día de la semana de tu reloj. [[customize-garmin-watch-face|Cómo cambiar lo que muestra tu esfera]] lo explica, y [[garmin-watch-face-icons-explained|qué significa cada icono]], los dibujos que los acompañan.

## Esferas construidas sobre tus datos

[[lage]] da un veredicto a cada dato alrededor de su hora grande, por delante o por detrás de tu ritmo, sobre un gráfico de las últimas horas. [[kurva]] traza la frecuencia cardiaca, Body Battery, el estrés y la presión de las últimas horas, cada uno con su máximo y su mínimo. [[vecka]] dibuja tu semana como siete barras, cada día frente a su objetivo, con los días aún por venir de la semana pasada en contorno, para que siempre haya algo que batir.

[[cards:lage,kurva,vecka]]

## Legibles en marcha

En un trote de calentamiento o en la vuelta a casa, una esfera que se lee de un vistazo vale más que una abarrotada. [[tavla]] pone la hora en cifras de señal de tráfico con cuatro datos en letra grande; [[ruta]] coloca cada dato en una llamativa baldosa de color; [[ringar]] pone tres anillos de objetivo alrededor de una hora grande y tranquila.

[[cards:tavla,ruta,ringar]]

## Cada paso cuenta para algo

[[one-more-step]] suma la distancia que mide tu reloj cada día a un viaje alrededor del ecuador, 40.075 km, con longitudes famosas que superar por el camino: todas tus carreras y paseos cuentan.

Las guías del [[garmin-forerunner-watch-faces|Forerunner]], del [[garmin-forerunner-165-watch-faces|Forerunner 165]] y del [[garmin-forerunner-970-watch-faces|Forerunner 970]] muestran lo que le va a cada pantalla.
""",
    },
    {
        "slug": "garmin-analog-watch-face",
        "date": "2026-12-11",
        "title": "Las mejores esferas analógicas para Garmin: agujas clásicas, datos · Glean",
        "h1": "Esferas analógicas para Garmin",
        "description": "Esferas analógicas de Connect IQ con agujas de verdad: un reloj de vestir, una esfera fácil de "
                       "leer, un panel de instrumentos, el altímetro de un piloto y más, con tus datos alrededor.",
        "text": """
Una esfera analógica se lee de un vistazo, por el ángulo de las agujas, antes de haber leído una sola cifra. Estas esferas están dibujadas como esferas de reloj de verdad, cada una con su propio carácter, y tienen tus datos a mano a su alrededor.

## Clásicas y elegantes

[[atelier]] es un reloj de vestir para un smartwatch: una esfera guilloché rayos de sol, agujas dauphine pulidas, una ventana de día y fecha y tres contadores, con tu nombre o tus iniciales bajo las doce. [[parla]] es una joya: una esfera de nácar, agujas de oro rosa y una piedra tallada en cada hora. [[frost]] es una esfera de invierno de hielo con índices de cristal y un copo de nieve en el centro que crece con tus pasos.

[[cards:atelier,parla,frost]]

## Fáciles de leer

[[visare]] tiene doce números grandes y dos agujas que no puedes confundir: una aguja horaria corta, ancha y blanca, y una minutera larga en color. Está hecha para leerse sin gafas.

## Instrumentos

[[matare]] es un panel de instrumentos: tres indicadores con escalas y agujas, cuatro datos en las esquinas y agujas perfiladas para leerse sobre todo ello. [[flyg]] es el altímetro de un piloto, con anchas agujas blancas y tu altitud en sus ventanas; tiene una edición de prueba gratuita. [[dack]] es una rueda de carreras vista de lado, cuyo neumático se llena con tus pasos.

[[cards:matare,flyg,dack]]

## Con una historia

[[natt]] es una esfera gótica con la luna en su fase real en una ventana a las seis. [[skold]] es un escudo vikingo redondo cuyas 24 runas se encienden una a una a medida que tus pasos llenan su objetivo.

[[cards:natt,skold,visare]]

## Los segundos y la esfera en reposo

La mayoría de estas esferas tienen segundero, a saltos o de barrido, o desactivado: [[garmin-watch-face-with-seconds|esferas con segundos]] explica cuándo corre. En un reloj AMOLED en reposo, cada una mantiene una esfera austera, con sus agujas en contorno; [[atelier]] enciende solo el 1 % de la pantalla.

La página de [[analog|esferas analógicas]] las muestra todas juntas.
""",
    },
    {
        "slug": "minimalist-garmin-watch-face",
        "date": "2026-12-11",
        "title": "Esferas sencillas y minimalistas para Garmin · Glean",
        "h1": "Esferas sencillas y minimalistas para Garmin",
        "description": "Esferas de Connect IQ limpias, sin nada que no necesites: una retícula suiza, cifras grandes, "
                       "el horizonte de un planeta, tres anillos tranquilos y cómo simplificar cualquier esfera.",
        "text": """
Una esfera minimalista muestra primero la hora y mantiene todo lo demás en calma. Estas están dibujadas así: una idea fuerte cada una, mucho negro y datos solo donde tú los pidas.

## La hora, y poco más

[[stor]] pone las horas sobre los minutos en cifras tan altas como permite tu reloj. [[klar]] también apila la hora, tan grande como permite la pantalla, con un dato a cada lado. [[siffra]] hace las cifras tan grandes como caben en la pantalla redonda, con un indicador a cada lado; tiene una edición de prueba gratuita.

[[cards:stor,klar,siffra]]

## Diseño que se nota

[[gitter]] es el Estilo Tipográfico Internacional en tu muñeca: una retícula de seis columnas, horas gruesas sobre los minutos en tu color de acento, tres datos en las celdas de la retícula. [[horisont]] tiene un planeta oscuro que se alza sobre la esfera, su horizonte una fina línea de luz que crece con tus pasos, en blanco y negro o en uno de cuatro tonos. [[ringar]] pone tres anillos de objetivo tranquilos alrededor de una hora grande.

[[cards:gitter,horisont,ringar]]

## Tranquilas como el papel

Una esfera gratuita se lee como un libro electrónico: [[vila]] pone una hora grande con serifa sobre un reloj de arena grabado cuya arena cae mientras caminas.

[[cards:vila]]

## Haz cualquier esfera más sencilla

Cada esfera de Glean te deja desactivar sus datos, uno a uno, en sus ajustes, y ocultar los segundos. Menos se lee más rápido y gasta un poco menos de batería: [[customize-garmin-watch-face|cómo cambiar lo que muestra tu esfera]] lo explica. La página de [[simple|esferas sencillas]] las muestra todas juntas, y [[easy-to-read-garmin-watch-face|esferas fáciles de leer]], las hechas para leerse sin gafas.
""",
    },
    {
        "slug": "garmin-christmas-tree-watch-face",
        "date": "2026-12-11",
        "updated": "2026-12-19",
        "title": "Árbol de Navidad en Garmin: cómo poner un árbol de Navidad en tu reloj · Glean",
        "h1": "Cómo poner un árbol de Navidad en tu reloj Garmin",
        "description": "Un árbol de Navidad en tu Garmin en dos minutos: una esfera cuyo árbol decoras mientras caminas, "
                       "luz a luz, con una estrella al llegar a tu objetivo y la cuenta atrás hasta Navidad.",
        "text": """
Un árbol de Navidad en tu Garmin es una esfera: la instalas desde el móvil y el reloj la lleva hasta que eliges otra. Esta hace algo más que estar ahí: el árbol lo decoras tú, con cada paso que das.

## Paso a paso

1. En el móvil, abre la app Connect IQ Store y comprueba que tu reloj está seleccionado arriba.
2. Busca Gran, o abre [[gran]] aquí y elige el botón de la tienda.
3. Elige Instalar. Gran se paga una vez, a través de Garmin; mantén el reloj cerca del móvil mientras se sincroniza.
4. En el reloj, mantén pulsado el botón Menu, elige Esfera de reloj y selecciona Gran. En un Venu o vívoactive táctil, mantén pulsada la propia esfera.

[[cards:gran]]

## Decora el árbol mientras te mueves

[[gran]] es un abeto en una noche de nieve con 24 luces en sus ramas. Por la mañana están apagadas y se encienden una a una a medida que suman tus pasos; la estrella de la punta se enciende cuando alcanzas tu objetivo del día. Camina más y el árbol queda decorado del todo; descansa y te espera. En sus ajustes, las luces pueden seguir tu Body Battery, tus minutos de intensidad o tus pisos en lugar de tus pasos.

## Los días hasta Navidad bajo el árbol

Gran cuenta bajo el árbol, junto a los regalos, los días hasta el día de Navidad. También puede contar hasta Nochebuena o Nochevieja, o dejar la cuenta atrás apagada, y sus cuatro datos muestran la frecuencia cardiaca, el tiempo, la Body Battery y más.

## A tu gusto

- Cinco temas: Midnight, Snowfall, Nordic, Gold y Candy
- Luces de colores, blanco cálido, oro o azul
- Nieve que cae suave, intensa o nada, y nieve en las ramas o no
- 12 o 24 horas, segundos y fecha activados o no

## Un árbol gigante, o un árbol en una bola de nieve

[[julnatt]] pone números grandes y fáciles de leer sobre un árbol gigante iluminado en una plaza nevada. [[glob]] guarda una casita, su árbol de Navidad y el trineo de Papá Noel en una bola de nieve, y tiene una edición de prueba gratuita: instálala y la esfera entera funciona dos días antes de que decidas. Para quedártela, cómprala en la tienda o consigue aquí un [[unlock|código de desbloqueo]].

[[cards:julnatt,glob]]

## Cuando el árbol no aparece

Una esfera que se queda en cola, o que nunca aparece en el reloj, aún no ha llegado a él: [[garmin-watch-face-not-showing|una esfera que no se instala o no aparece]] repasa las soluciones, y [[install-garmin-watch-face|cómo instalar una esfera]] cada paso.

## Más para estas fiestas

El trineo de Papá Noel cruzando la luna, el propio Papá Noel, una familia de muñecos de nieve y un jersey navideño que se teje solo mientras caminas: la página de [[christmas|esferas de Navidad]] las muestra todas.
""",
    },
    {
        "slug": "garmin-new-year-countdown-watch-face",
        "date": "2026-12-19",
        "title": "Esferas Garmin con cuenta atrás de Año Nuevo: fuegos artificiales, champán, medianoche · Glean",
        "h1": "Esferas Garmin con cuenta atrás de Año Nuevo",
        "description": "Cuenta hasta Año Nuevo en tu Garmin: fuegos artificiales que se encienden con tus pasos, una torre "
                       "de champán, un reloj con números romanos para la medianoche y una esfera para tu propósito.",
        "text": """
En Nochevieja tu reloj cuenta por ti: los días hasta Año Nuevo durante todo diciembre y, en la mayoría de estas esferas, las horas y los minutos el último día y luego los últimos segundos hasta la medianoche. Funcionan en relojes Garmin redondos, del fēnix y el Forerunner al Venu y el vívoactive.

## Fuegos artificiales que son tus datos

[[salva]] lanza tres fuegos artificiales sobre una ciudad de noche, y cada uno es un indicador: sus rayos se encienden uno a uno a medida que suben tus pasos, tu Body Battery o tu frecuencia cardiaca, y al llegar al objetivo florece con un segundo anillo de chispas. La cuenta atrás está en los tejados, bajo una hora grande y rotunda.

[[nyar]] pone números grandes y fáciles de leer bajo los fuegos de Nochevieja sobre un casco antiguo nevado, con los días hasta Año Nuevo, un dato a tu elección y una barra de objetivo.

[[cards:salva,nyar]]

## Champán a medianoche

[[bubbel]] es art déco en oro sobre negro: una torre de copas de champán que se llena copa a copa con tus pasos, cuatro datos, una hora elegante y la cuenta atrás de Año Nuevo junto a una botella de cava.

## Una torre del reloj a las doce

[[tolv]] es una esfera analógica clásica para la medianoche: números romanos con el XII en oro, agujas doradas, una subesfera con la cuenta atrás de Año Nuevo y confeti cayendo sobre la esfera de las doce menos diez a la una de la madrugada.

[[cards:bubbel,tolv]]

## Una bengala que arde con tu día

[[bloss]] curva una bengala a lo largo del borde que se consume según avanza el día, bajo una hora de neón brillante, con tres fichas para la cuenta atrás, tu frecuencia cardiaca y tus pasos.

## Cumple tu propósito

[[lofte]] despliega el año entero como un reloj: doce calendarios mensuales en los que se ilumina cada día que alcanzas tu objetivo, con tu racha y los días cumplidos en el centro. Elige pasos, pisos o minutos de intensidad como propósito. Hasta la medianoche cuenta hasta Año Nuevo; el 1 de enero empieza un año nuevo.

[[cards:bloss,lofte]]

## Después de medianoche

El día de Año Nuevo, Salva, Bubbel, Tolv y Bloss muestran las cifras del año nuevo. Si prefieres ver otra cosa, el lugar de la cuenta atrás acepta cualquier otro de sus datos todo el año. De las [[christmas|esferas de Navidad]], [[gran]], [[tomte]] y [[snemand]] también pueden contar hasta Nochevieja.

## Cómo instalar una

Abre la app Connect IQ Store en el móvil con tu reloj seleccionado, busca la esfera por su nombre o ábrela desde su página aquí, y elige Instalar. [[install-garmin-watch-face|Cómo instalar una esfera]] explica cada paso.
""",
    },
    {
        "slug": "chinese-new-year-garmin-watch-face",
        "date": "2026-12-19",
        "title": "Esfera de Año Nuevo chino para Garmin: cuenta atrás del Año Nuevo lunar 2027 · Glean",
        "h1": "Una esfera de Año Nuevo chino para Garmin",
        "description": "Cuenta en tu Garmin hasta el Año Nuevo lunar del 6 de febrero de 2027, el año de la Cabra, bajo "
                       "farolillos rojos, con números grandes, tus datos y una barra de objetivo.",
        "text": """
El Año Nuevo lunar de 2027 cae el sábado 6 de febrero, primer día del año de la Cabra. [[varfest]] cuenta hasta él en tu Garmin, bajo farolillos rojos colgados sobre una calle antigua de noche.

[[cards:varfest]]

## La cuenta atrás

Un farolillo y los días que faltan están junto a la hora. Durante la fiesta, del día de Año Nuevo a la Fiesta de los Faroles, el decimoquinto día, el farolillo aparece solo; después la esfera cuenta hasta el del año siguiente, con las fechas incluidas hasta 2038, así que está lista para cada Fiesta de la Primavera.

## Una hora que se lee

La hora ocupa una línea, tan ancha como permite la pantalla redonda: las horas en blanco, los minutos en el color de tu tema, cada cifra perfilada para que se vea nítida sobre los farolillos. La fecha aparece en el idioma de tu reloj, con los segundos junto a la hora y la batería arriba.

## Tus datos

- Dos datos: la cuenta atrás, la frecuencia cardiaca, el tiempo, los pasos, la Body Battery, la puntuación de sueño y más, entre veinte fuentes
- Una barra de objetivo para pasos, pisos, minutos de intensidad, Body Battery, batería o estrés
- Cuatro temas, Gold, Red, Jade y Blossom, o la imagen apagada para una esfera negra y sobria
- 12 o 24 horas, °C o °F

## Cómo instalarla

Abre la app Connect IQ Store en el móvil con tu reloj seleccionado, busca Varfest o ábrela desde su página aquí, y elige Instalar. [[install-garmin-watch-face|Cómo instalar una esfera]] explica cada paso.

## Más esferas de fiesta

Las [[christmas|esferas de Navidad]] cuentan hasta Navidad, y [[garmin-new-year-countdown-watch-face|las esferas con cuenta atrás de Año Nuevo]] hasta la medianoche del 31 de diciembre.
""",
    },
]
