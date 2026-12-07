"""The guides in French: guides/en.py's, translated; the syntax is there."""

GUIDES = [
    {
        "slug": "install-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Comment installer un cadran sur une montre Garmin · Glean",
        "h1": "Comment installer un cadran sur une montre Garmin",
        "description": "Installez un cadran Connect IQ depuis votre téléphone en une minute, changez de cadran sur la "
                       "montre, modifiez ses réglages et supprimez ceux que vous ne portez plus.",
        "text": """
Toute montre Garmin qui fait tourner Connect IQ peut porter un cadran créé par quelqu'un d'autre que Garmin : fēnix, epix, Forerunner, Venu, vívoactive, Instinct, Enduro, MARQ et d'autres. Vous l'installez depuis votre téléphone, avec l'appli Connect IQ Store de Garmin, et la montre le garde ensuite.

## Installer un cadran depuis le téléphone

1. Installez l'appli Connect IQ Store depuis l'App Store ou Google Play et connectez-vous avec votre compte Garmin : le même que celui de Garmin Connect.
2. Vérifiez que votre montre est l'appareil sélectionné en haut de l'appli. Si vous avez plusieurs Garmin, le store ne montre que les cadrans compatibles avec celle qui est sélectionnée.
3. Trouvez le cadran par son nom dans la recherche du store, ou depuis sa page ici : chaque page de cadran a un bouton qui l'ouvre dans le store.
4. Choisissez Installer. Un cadran payant vous demande d'abord de payer, une seule fois, via Garmin.
5. Gardez la montre près du téléphone pendant la synchronisation. Le cadran apparaît sur la montre quand le téléchargement est terminé.

## Changer de cadran sur la montre

Depuis le cadran, maintenez le bouton Menu et choisissez le menu du cadran de montre ; sur une Venu ou une vívoactive tactile, vous pouvez aussi maintenir le doigt sur le cadran. Faites défiler les cadrans installés et sélectionnez-en un pour le porter. Les cadrans de Garmin restent dans la liste, vous pouvez donc toujours revenir en arrière.

## Changer ce qu'affiche un cadran

Les réglages d'un cadran se changent sur le téléphone, pas sur la montre. Dans l'appli Connect IQ Store, ouvrez les cadrans installés de votre montre, choisissez le cadran, puis Paramètres. Enregistrez, et la montre applique le changement à la synchronisation suivante. [[customize-garmin-watch-face|Changer ce qu'affiche votre cadran]] passe en revue ce que vous pouvez choisir.

## Supprimer un cadran

Dans la même liste des cadrans installés de l'appli, choisissez le cadran et supprimez-le. Une montre n'a de place que pour un nombre limité de cadrans et d'applis, il vaut donc la peine de retirer ceux que vous ne portez plus. Un cadran acheté peut être réinstallé à tout moment, sans payer deux fois.

## Essayer avant de payer

[[siffra]], [[kol]], [[gitter]], [[flyg]] et [[glob]] ont chacun une édition d'essai gratuite sur le store : installez-la comme n'importe quel cadran et le cadran complet tourne deux jours avant que vous ne décidiez. Pour le garder, achetez le cadran dans le store, ou un [[unlock|code de déblocage]] ici.

[[cards:siffra,kol,glob]]

## Quand quelque chose affiche --

Un cadran affiche -- là où il n'a encore rien de vrai à montrer : la météo tant que la montre n'a pas reçu de prévision via Garmin Connect sur votre téléphone, le lever et le coucher du soleil tant que la montre ne sait pas où vous êtes. La [[help|page d'aide]] (en anglais) explique chaque cas.
""",
    },
    {
        "slug": "customize-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Changer ce qu'affiche votre cadran Garmin · Glean",
        "h1": "Comment changer ce qu'affiche votre cadran Garmin",
        "description": "Choisissez les données, les couleurs et l'horloge d'un cadran Connect IQ : fréquence cardiaque, "
                       "Body Battery, météo, lever du soleil, 12 ou 24 heures et les réglages utiles à connaître.",
        "text": """
La plupart des cadrans Connect IQ vous laissent choisir : quelles données à quel endroit, quelles couleurs, si les secondes s'affichent. Garmin garde ces choix sur votre téléphone, pour que le cadran lui-même reste simple.

## Où sont les réglages

1. Ouvrez l'appli Connect IQ Store sur votre téléphone, votre montre sélectionnée en haut.
2. Ouvrez les cadrans installés de votre montre et choisissez le cadran.
3. Choisissez Paramètres, changez ce que vous voulez et enregistrez.
4. Gardez la montre près du téléphone : elle applique le changement à la synchronisation suivante.

## Ce que vous pouvez choisir

Sur un cadran Glean, chaque emplacement de donnée peut afficher l'une de jusqu'à vingt sources, ou rester vide :

- Fréquence cardiaque, pas, calories, distance, étages et minutes intensives
- Body Battery, stress, respiration et Pulse Ox
- La météo et les températures haute et basse du jour, le lever et le coucher du soleil
- Pression barométrique et altitude
- Temps de récupération, et sur les montres récentes VO2 max et score de sommeil
- Les notifications et la batterie de la montre

Les jauges, anneaux et arcs prennent une source qui a un objectif ou une échelle complète : pas, Body Battery, stress, étages, minutes intensives ou batterie.

## Couleurs, horloge et secondes

La plupart des cadrans proposent des thèmes ou des coloris. Les cadrans payants qui écrivent l'heure en chiffres suivent le réglage 12 ou 24 heures de la montre, ou celui que vous choisissez ; les cadrans payants affichent les températures en °C ou °F selon la montre, ou selon votre choix ; et chaque cadran payant a un réglage Secondes, activé par défaut.

## Maintenir une donnée pour l'ouvrir

Sur une montre tactile au firmware à jour, maintenez le doigt sur une donnée d'un cadran Glean payant : la montre ouvre son propre aperçu pour cette donnée, celui que vous atteindriez en faisant défiler, avec tous les détails. Maintenez la date pour ouvrir votre calendrier.

## Les cadrans qui offrent le plus de choix

[[datum]] a six données et deux jauges sur la lunette ; [[lage]] six qui vous disent chacune si vous êtes dans les temps, au-dessus d'un graphique des dernières heures ; [[knut]] six avec deux jauges d'objectif ; et [[ruta]] cinq, sur de grandes tuiles de couleur. Tous [[data|nos cadrans de données]] fonctionnent de la même façon.

[[cards:datum,lage,ruta]]
""",
    },
    {
        "slug": "garmin-instinct-watch-faces",
        "date": "2026-12-07",
        "title": "Cadrans pour Garmin Instinct 3, Instinct E et Instinct 2 · Glean",
        "h1": "Cadrans pour la Garmin Instinct",
        "description": "Des cadrans Connect IQ faits pour l'écran noir et blanc de l'Instinct et sa fenêtre ronde : "
                       "lesquels tournent sur Instinct 3 Solar, Instinct E et Instinct 2, et comment les essayer gratuitement.",
        "text": """
L'écran de l'Instinct ne ressemble à aucun autre chez Garmin : noir et blanc, découpé en demi-octogone, avec une petite fenêtre ronde en haut à droite. Un cadran fait pour les écrans ronds en couleur n'y entre pas, c'est pourquoi si peu de cadrans Connect IQ tournent sur une Instinct. [[kol]], [[gitter]] et [[flyg]] ont été dessinés pour elle : chacun dispose son cadran autour de la fenêtre et s'en sert, et chacun existe en clair sur noir et en sombre sur clair.

[[cards:kol,gitter,flyg]]

## Kol : une grande heure et vos données

[[kol]] est un cadran tactique : une bande de sergé de carbone, l'heure aussi grande que le panneau le permet avec ses secondes, une barre de pas et trois données avec leur légende. La fenêtre ronde porte votre fréquence cardiaque sur un anneau, avec la date et une barre de Body Battery à côté.

## Gitter : une grille suisse

[[gitter]] pose les heures sur les minutes dans une linéale très grasse, les minutes en réserve dans un bloc noir et les secondes dans la fenêtre ronde, avec trois données dans les cellules de la grille.

## Flyg : l'altimètre d'un pilote

[[flyg]] place un altimètre d'avion à côté de la fenêtre, avec de larges aiguilles pour les heures et les minutes, et fait de la fenêtre son tambour d'altitude : votre altitude, lue comme un pilote la lit.

## Quelles Instinct

- Instinct 3 Solar 45 mm et 50 mm, Instinct E 40 mm et 45 mm : le store de Garmin vend les trois cadrans, et leurs éditions d'essai gratuites.
- Instinct 2, Instinct 2S, Instinct 2X Solar et Descent G1 : Garmin n'y vend aucun cadran payant, l'édition d'essai gratuite est donc la porte d'entrée. Installez-la depuis le store, et quand ses deux jours sont passés, un [[unlock|code de déblocage]] de ce site la garde sur votre montre pour de bon.

L'Instinct Crossover, dont de vraies aiguilles balaient l'écran, et l'Instinct 3 AMOLED en couleur ne sont pas encore sur la liste.

## Aussi sur les montres rondes

Les trois cadrans tournent aussi sur les montres Garmin rondes en couleur, de la fēnix et de la Forerunner à la Venu, le cadran peut donc vous suivre sur votre prochaine montre. La [[instinct|page Instinct]] les montre ensemble, et [[install-garmin-watch-face|comment installer un cadran]] détaille les étapes.
""",
    },
    {
        "slug": "garmin-fenix-8-watch-faces",
        "date": "2026-12-07",
        "title": "Cadrans pour Garmin fēnix 8 : AMOLED, Solar et Pro · Glean",
        "h1": "Cadrans pour la Garmin fēnix 8",
        "description": "Des cadrans Connect IQ pour chaque fēnix 8 : ce qui convient à l'AMOLED, à l'écran "
                       "memory-in-pixel de la Solar et à la Pro, et ce qu'un cadran y fait que les montres plus anciennes ne font pas.",
        "text": """
Chaque cadran Glean tourne sur chaque fēnix 8 : l'AMOLED en 43, 47 et 51 mm, la Solar en 47 et 51 mm et la fēnix 8 Pro, MicroLED comprise, avec les tactix 8 et quatix 8 qui partagent leurs écrans. Le cadran qui convient à la vôtre dépend d'abord de l'écran.

## Sur l'AMOLED

L'AMOLED affiche des noirs profonds et toute la gamme des couleurs, si bien que les cadrans construits sur une image y sont à leur meilleur : l'aurore de [[norrsken]], l'arbre fractal incandescent de [[gren]], le sapin de [[julnatt]] sur une place enneigée. Quand la montre se repose, le mode toujours allumé laisse l'image de côté et garde une version sobre et atténuée du cadran, pour que l'écran consomme peu.

[[cards:norrsken,gren,julnatt]]

## Sur la Solar

L'écran memory-in-pixel de la Solar est toujours allumé, se lit le mieux en plein soleil et compte 64 couleurs. Les cadrans aux grands chiffres et au contraste net lui vont bien : [[klar]] y dessine une heure sombre sur fond clair, [[stor]] a un thème Paper, et [[siffra]] empile les heures sur les minutes aussi grandes que l'écran le permet. Sur cet écran, les secondes continuent de battre pendant que la montre se repose.

[[cards:klar,stor,siffra]]

## Ce que la fēnix 8 ajoute

- Le tactile : maintenez une donnée sur un cadran Glean payant et la montre ouvre son propre aperçu ; maintenez la date pour votre calendrier.
- La VO2 max et le score de sommeil, des données que les montres plus anciennes ne peuvent pas donner à un cadran.
- La mémoire pour porter une image générée derrière le cadran, c'est pourquoi nos cadrans à image ne tournent que sur les montres récentes.

## Des données pour le sentier

Une fēnix est une montre pour les longues journées dehors, et un cadran de données met tout ce que vous vérifiez sur un seul écran : [[karta]] pose sept données sur une carte topographique sombre, [[knut]] six avec deux jauges d'objectif, et [[lage]] six qui vous disent chacune si vous êtes en avance ou en retard, avec un graphique des dernières heures. [[flyg]] lit votre altitude comme l'altimètre d'un pilote.

[[cards:karta,knut,lage]]

La page de chaque cadran liste les montres sur lesquelles il tourne, et [[install-garmin-watch-face|comment installer un cadran]] détaille les étapes.
""",
    },
    {
        "slug": "body-battery-watch-face",
        "date": "2026-12-07",
        "title": "Cadrans Garmin qui affichent la Body Battery · Glean",
        "h1": "Cadrans Garmin qui affichent la Body Battery",
        "description": "Des cadrans qui affichent votre Body Battery : en nombre, en jauge, en graphique des dernières "
                       "heures, ou en image qui change avec elle, des feuilles qui tombent à la marée qui descend.",
        "text": """
La Body Battery est l'estimation par Garmin de l'énergie que vous avez en réserve, de 0 à 100 : elle se recharge pendant le sommeil et le repos, et se vide avec l'activité et le stress. Les cadrans de Garmin la glissent dans un petit emplacement, quand ils la montrent. Ces cadrans la placent là où vous la voyez d'un coup d'œil.

## Une image qui est votre Body Battery

Sur ces cadrans, l'image elle-même vous dit ce qu'il vous reste :

- [[lov]] : reposé, vous avez les dix-huit feuilles sur la branche, en rouge, orange et or ; à mesure que la journée dépense votre énergie, elles tombent et dérivent vers la colline en contrebas.
- [[blom]] : après une bonne nuit, chaque fleur de cerisier est ouverte, puis elles se ferment une à une.
- [[eng]] : un champ de lavande en fleur jusqu'à l'horizon, qui redevient bouton.
- [[hav]] : le matin, la marée monte au pied de la dune, et elle se retire au fil de la journée.
- [[fjaril]] : un papillon en vitrail dont les vitres s'éteignent depuis le bout des ailes. Il est gratuit.

[[cards:lov,hav,fjaril]]

## Un graphique des dernières heures

[[kurva]] trace la Body Battery à côté de la fréquence cardiaque, du stress, de la pression ou de l'altitude, jusqu'à douze heures en arrière, avec le haut et le bas de la période. [[lage]] trace sous l'heure un graphique des 4, 12 ou 24 dernières heures, et [[logg]] lui donne une ligne à elle avec une barre de dix cases.

## Une jauge ou un anneau

[[kol]] commence avec la Body Battery sur l'un de ses deux arcs du pourtour, [[datum]] peut la mettre sur une jauge de lunette et [[ringar]] sur l'un de ses trois anneaux d'objectif.

[[cards:kurva,kol,ringar]]

## N'importe quel emplacement, sur chaque cadran

Sur chaque cadran Glean qui affiche des données, n'importe quel emplacement peut montrer la Body Battery : choisissez-la dans les réglages du cadran, dans l'appli Connect IQ Store. [[customize-garmin-watch-face|Changer ce qu'affiche votre cadran]] explique comment. Un cadran l'affiche sur toute montre qui mesure la Body Battery.
""",
    },
]
