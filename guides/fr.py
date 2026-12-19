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

## Quand un cadran ne s'installe pas

Un cadran qui reste en attente, ou qui n'apparaît jamais dans la liste de la montre, ne l'a pas encore atteinte : [[garmin-watch-face-not-showing|un cadran qui ne s'installe pas ou ne s'affiche pas]] passe en revue les solutions.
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
    {
        "slug": "garmin-forerunner-watch-faces",
        "date": "2026-12-07",
        "title": "Cadrans pour Garmin Forerunner 255, 265, 955 et tous les modèles · Glean",
        "updated": "2026-12-11",
        "h1": "Cadrans pour la Garmin Forerunner",
        "description": "Des cadrans Connect IQ pour chaque Forerunner : ce qui va à l'AMOLED des 165, 265, 570, 965 et "
                       "970, aux 255 et 955 en plein soleil, et lesquels tournent sur les anciennes 245 et 945.",
        "text": """
Une Forerunner est une montre d'entraînement, et son cadran est ce que vous regardez entre deux sorties : l'heure, votre récupération, l'énergie qu'il reste à la journée. Chaque cadran Glean tourne sur les Forerunner 70, 165, 170, 255, 265, 570, 955, 965 et 970, dans toutes les tailles et éditions Music. Celui qui convient à la vôtre dépend d'abord de son écran.

## Sur les Forerunner AMOLED

Les Forerunner 70, 165, 170, 265, 570, 965 et 970 ont un écran AMOLED : des noirs profonds et toute la gamme des couleurs, si bien que les cadrans construits sur une image y sont à leur meilleur. [[norrsken]] place l'heure au-dessus d'une aurore boréale, [[gren]] à côté d'un arbre fractal de lumière de braise, [[dyning]] à côté d'une vague qui déferle. Quand la montre se repose, l'affichage permanent laisse l'image de côté et garde une version sobre et tamisée du cadran.

[[cards:norrsken,gren,dyning]]

## Sur les 255 et 955

Les Forerunner 255 et 955 ont un écran memory-in-pixel : toujours allumé, très lisible en plein soleil, avec 64 couleurs. Les cadrans aux grands chiffres et au contraste net lui vont bien : [[klar]] y dessine une heure sombre sur fond clair, [[stor]] a un thème Papier, et [[tavla]] place quatre données en gros caractères sous l'heure. Sur cet écran, les secondes continuent de défiler pendant que la montre se repose.

[[cards:klar,stor,tavla]]

## Des données pour les jours d'entraînement

Un cadran de données réunit sur un seul écran ce que vérifie un coureur. [[lage]] donne quatorze données autour d'une grande heure, chacune vous disant si vous êtes en avance ou en retard sur votre rythme. [[kurva]] trace les dernières heures de votre fréquence cardiaque, de votre Body Battery et de votre stress. [[ruta]] pose chaque donnée sur une tuile de couleur franche, lisible à bout de bras. Sur chacun d'eux, un emplacement peut afficher votre temps de récupération, et sur les Forerunner récentes votre VO2 max et votre score de sommeil.

[[cards:lage,kurva,ruta]]

## Ce qu'apportent les Forerunner récentes

- Le tactile : sur une Forerunner à écran tactile, maintenez le doigt sur une donnée d'un cadran Glean payant et la montre ouvre son propre widget pour elle ; maintenez la date pour votre agenda.
- La VO2 max et le score de sommeil, des données que les montres plus anciennes ne donnent pas à un cadran.
- La mémoire pour porter une image générée derrière le cadran, c'est pourquoi nos cadrans à image demandent une montre récente.

## Les Forerunner 245, 645, 745 et 945

Garmin ne vend pas de cadrans payants pour ces montres, nos cadrans payants n'y sont donc pas dans la boutique. Les gratuits, si : [[vila]], [[fjaril]] et [[lykt]]. Tout comme les éditions d'essai gratuites de [[siffra]], [[kol]], [[gitter]] et [[flyg]] : installez-en une depuis la boutique, et à la fin de ses deux jours, un [[unlock|code de déblocage]] de ce site la garde sur votre montre pour de bon.

[[cards:siffra,kol,vila]]

La page de chaque cadran liste les montres sur lesquelles il tourne, et [[install-garmin-watch-face|comment installer un cadran]] détaille les étapes.
""",
    },
    {
        "slug": "garmin-weather-watch-face",
        "date": "2026-12-07",
        "title": "Cadrans Garmin avec la météo et les prévisions · Glean",
        "h1": "Cadrans Garmin avec la météo",
        "description": "Des cadrans qui affichent la météo : la température, les maximales et minimales du jour, une "
                       "prévision dessinée en paysage, lever et coucher du soleil, et pourquoi un cadran affiche parfois --.",
        "text": """
Une montre Garmin reçoit sa météo de votre téléphone : Garmin Connect récupère la prévision pour l'endroit où vous êtes et la transmet à la montre lors de la synchronisation. Un cadran peut en afficher tout, de la température actuelle aux douze prochaines heures.

## La prévision en image

Dans [[prognos]], le paysage est la prévision : une colline dont la crête est la température des douze prochaines heures, l'heure la plus chaude au plus haut, avec des traits de pluie au-dessus des heures sans doute humides et, dessous, la température dans trois, six et neuf heures. [[dygn]] dessine votre journée en anneau de 24 heures éclairé du lever au coucher du soleil, sous un ciel de la couleur de l'heure, avec la météo et les maximales et minimales du jour. [[karta]] donne huit données sur une carte topographique sombre, la météo parmi elles.

[[cards:prognos,dygn,karta]]

## La météo à sa place

Certains cadrans gardent une place pour la météo à côté de l'heure. [[klar]] l'affiche au pied de son heure géante en deux lignes, à côté de la date ; [[tavla]] commence avec elle sur l'une de ses quatre grandes tuiles ; [[dag]] l'affiche sous le jour de la semaine.

[[cards:klar,tavla,dag]]

## Dans n'importe quel emplacement

Sur chaque cadran Glean qui affiche des données, un emplacement peut montrer :

- La météo : la température actuelle, avec une icône pour le ciel
- Les maximales et minimales prévues du jour, sous la forme 19°/9°
- Le prochain lever ou coucher du soleil

Choisissez-les dans les réglages du cadran ; [[customize-garmin-watch-face|Changer ce qu'affiche votre cadran]] explique comment. Les températures suivent l'unité de votre montre, et les cadrans payants vous laissent choisir °C ou °F pour le cadran seul.

## Un ciel qui suit le soleil

Sur [[fjell]], [[hav]], [[eng]], [[blom]] et [[lov]], le ciel lui-même dit le moment de la journée : il passe de l'aube au jour, au crépuscule et à la nuit selon la vraie position du soleil, calculée à partir de votre position.

[[cards:fjell,hav,eng]]

## Quand la météo affiche --

Un cadran affiche -- là où il n'a rien de vrai à montrer, jamais une supposition. La météo apparaît dès que la montre a reçu une prévision : gardez le téléphone connecté et Garmin Connect ouvert, et vérifiez que le widget météo de la montre l'affiche. Le lever et le coucher du soleil ont besoin de savoir où vous êtes, par le lieu de la météo ou votre dernière activité avec GPS. La [[help|page d'aide]] explique chaque cas.
""",
    },
    {
        "slug": "garmin-moon-phase-watch-face",
        "date": "2026-12-07",
        "title": "Cadrans Garmin avec la phase de lune · Glean",
        "h1": "Cadrans Garmin avec la phase de lune",
        "description": "Des cadrans qui montrent la lune dans sa vraie phase de ce soir, calculée sur la montre : dans un "
                       "guichet à six heures, près de la date, au-dessus d'un cimetière, d'un champ de citrouilles ou de la mer.",
        "text": """
Peu de cadrans montrent la lune telle qu'elle est vraiment ce soir. Ceux-ci, oui : chacun calcule la phase sur la montre, à partir de la seule date, et dessine la lune du mince croissant à la pleine lune, puis retour. Sans téléphone ni connexion, elle est juste sur le sentier comme en mer.

## Dans un guichet

[[natt]] est un cadran analogique gothique : des aiguilles couleur d'os sur un fond sombre et, à six heures, un guichet en demi-cercle ouvert sur le ciel nocturne, avec la lune dans sa vraie phase. [[stjarna]] allume votre constellation du zodiaque en vraies étoiles avec votre Body Battery et place la lune près de la date ; l'affichage permanent garde son bord éclairé.

[[cards:natt,stjarna,raket]]

[[raket]] fait voler une fusée autour du cadran, de la Terre à la Lune, à mesure que vous marchez, et la pose à côté de la lune, dans la phase de ce soir, quand votre objectif de pas est atteint.

## Dans un paysage

- [[hav]] : à la nuit tombée, le ciel devient Måne, la lune au-dessus de l'eau dans sa vraie phase, avec son chemin de lumière sur la mer.
- [[dimma]] : un cimetière sur une colline sous la lune, dont le brouillard se lève à mesure que votre Body Battery se remplit. Il est gratuit.
- [[pumpa]] : un champ de citrouilles sous une lune des moissons, dont les lanternes s'allument à mesure que vous marchez. Il est gratuit aussi.

[[cards:hav,dimma,pumpa]]

## Pourquoi la lune

Une pleine lune éclaire une course de nuit ou un retour tardif ; une nouvelle lune donne le ciel le plus noir pour les étoiles. Pêcheurs, photographes et jardiniers s'organisent selon elle, et certains aiment simplement savoir. La page de chaque cadran liste les montres sur lesquelles il tourne, et [[install-garmin-watch-face|comment installer un cadran]] détaille les étapes.
""",
    },
    {
        "slug": "easy-to-read-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Cadrans Garmin faciles à lire : grands chiffres, sans lunettes · Glean",
        "h1": "Cadrans Garmin faciles à lire",
        "description": "Des cadrans que vous lisez sans lunettes, en plein soleil ou à moitié endormi : grands chiffres, "
                       "fort contraste, thèmes clairs et une horloge du jour qui dit quel jour on est.",
        "text": """
L'écran d'une montre est petit, et beaucoup de cadrans le remplissent de petits caractères. Ceux-ci sont faits pour être lus à bout de bras, d'un coup d'œil, sans lunettes : de grands chiffres, des formes simples, un contraste fort, et rien sur le cadran dont vous n'avez pas besoin.

## Les plus grands chiffres

[[stor]] place les heures au-dessus des minutes, chaque ligne faisant presque un tiers de la hauteur de l'écran : on le lit d'un bout à l'autre d'une pièce. [[klar]] les superpose aussi, deux fois plus hauts qu'une seule ligne ne le permet, avec une donnée de chaque côté. [[siffra]] fait les chiffres aussi grands que l'écran rond peut les contenir, avec une jauge de chaque côté, et a une édition d'essai gratuite.

[[cards:stor,klar,siffra]]

## De grands chiffres et vos données

[[tavla]] écrit l'heure sur une ligne en chiffres de panneaux routiers et, dessous, quatre données en gros caractères sur des tuiles, avec votre objectif du jour sur le pourtour. [[rad]] garde les mêmes chiffres avec deux données dans des pastilles arrondies. [[ruta]] donne à chaque donnée une tuile de couleur franche, chaque nombre aussi grand que sa tuile le permet.

[[cards:tavla,rad,ruta]]

## En analogique, sans lunettes

[[visare]] a douze grands chiffres autour du cadran et deux aiguilles impossibles à confondre : une aiguille des heures courte, large et blanche, et une longue aiguille des minutes en couleur. Là où une aiguille croise une donnée, elle s'ouvre en contour, pour ne rien cacher.

## Une horloge du jour

[[dag]] vous dit quel jour on est : MERCREDI en toutes lettres sur tout l'écran et, dessous, MATIN, APRÈS-MIDI, SOIR ou NUIT, avec l'heure et la date. Il est fait pour qui aime connaître le jour d'un coup d'œil, et pour qui prépare une montre pour un parent ou un grand-parent.

[[cards:visare,dag]]

## Clair ou sombre

Tavla, Rad, Stor, Visare et Dag ont chacun un thème Papier : des chiffres sombres sur fond clair, pour qui lit mieux ainsi. Sur un écran memory-in-pixel, comme celui d'une fēnix Solar, d'une Forerunner 255 ou d'une Instinct, un fond clair se lit le mieux en plein soleil. Sur un écran AMOLED, des chiffres clairs sur noir se lisent le mieux la nuit.

## Rendre n'importe quel cadran plus simple

Moins, c'est plus vite lu. Dans les réglages de n'importe quel cadran, désactivez les données dont vous n'avez pas besoin, masquez les secondes et choisissez 12 ou 24 heures ; [[customize-garmin-watch-face|Changer ce qu'affiche votre cadran]] explique comment. La [[big-numbers|page des grands chiffres]] montre tous les cadrans à grands chiffres.
""",
    },
    {
        "slug": "garmin-watch-face-battery-life",
        "date": "2026-12-07",
        "title": "Un cadran vide-t-il la batterie d'une Garmin ? Affichage permanent · Glean",
        "h1": "Les cadrans et la batterie de votre Garmin",
        "description": "Ce qu'un cadran Connect IQ coûte en batterie, ce que coûte l'affichage permanent sur une Garmin "
                       "AMOLED, et les réglages qui font durer votre montre plus longtemps.",
        "text": """
Un cadran du Connect IQ Store tourne sur votre montre comme ceux de Garmin : il est dessiné une fois par minute et dort entre-temps. Ce qui décide de votre autonomie, c'est surtout l'écran et les capteurs, pas le cadran. Mais sur une montre AMOLED, un réglage compte plus que tous les autres, et un cadran peut le rendre moins coûteux.

## Sur une montre AMOLED, l'affichage permanent est l'essentiel

Une Venu, une vívoactive 5 ou 6, une Forerunner 165, 265, 570, 965 ou 970, une fēnix 8 AMOLED ou une epix allume elle-même chaque pixel de son écran. Avec l'affichage permanent, elle en garde une partie allumée jour et nuit, et les propres chiffres d'autonomie de Garmin pour ces montres baissent nettement quand il est activé. Vous le réglez dans les paramètres d'affichage de la montre. Désactivé, l'écran s'allume quand vous levez le poignet et s'éteint quand vous le baissez.

## Ce qu'un cadran dessine pendant que la montre se repose

Si vous gardez l'affichage permanent, c'est le cadran qui décide de la part d'écran allumée. Chaque cadran Glean dessine pour cela un cadran permanent à part, conçu et non simplement tamisé : l'image retirée, l'heure dans une graisse légère, quelques repères. Chacun allume moins d'un dixième des pixels de l'écran, et beaucoup bien moins : [[atelier]] garde ses aiguilles et quatre index en contour à 1 %, [[artefact]] ses chiffres en fil fin à 1 %, [[fjell]] sa ligne de crêtes et l'heure à 3 %, [[klar]] son heure en deux lignes à 4 %.

[[cards:atelier,artefact,klar]]

## Des cadrans sombres sur AMOLED

Sur un écran AMOLED, un pixel noir est éteint : un cadran sombre consomme donc moins qu'un cadran clair, même écran allumé. Gardez les thèmes clairs, comme nos thèmes Papier, pour les écrans memory-in-pixel et le plein soleil, et choisissez un thème sombre sur une montre AMOLED.

## Sur une montre memory-in-pixel

Une fēnix Solar, une Forerunner 255 ou 955, une Instinct ou une Enduro a un écran toujours allumé qui ne coûte presque rien à afficher : la question de l'affichage permanent ne s'y pose pas. Un cadran qui montre les secondes se réveille chaque seconde pour redessiner une petite zone : Garmin lui donne pour cela un budget d'énergie strict et arrête les secondes si un cadran le dépasse. Désactivez les secondes dans les réglages du cadran pour économiser même cela.

## Ce qu'un cadran lit d'autre

Les cadrans Glean lisent ce que la montre a déjà : la météo au plus une fois par minute, les courbes dans l'historique de la montre, un peu à la fois. Aucun ne demande votre position, donc aucun n'allume le GPS.

## Les réglages qui économisent le plus

- Sur AMOLED : l'affichage permanent désactivé, ou activé avec un cadran dont l'affichage permanent est sobre.
- Sur AMOLED : un thème sombre.
- Les secondes désactivées, sur tout écran.
- Une luminosité plus basse, dans les réglages de la montre.
- L'oxymètre de pouls toute la journée, dans les réglages santé de la montre, coûte plus que n'importe quel cadran : réglez-le sur le sommeil, ou désactivez-le.

[[customize-garmin-watch-face|Changer ce qu'affiche votre cadran]] détaille les réglages d'un cadran.
""",
    },
    {
        "slug": "garmin-watch-face-icons-explained",
        "date": "2026-12-11",
        "title": "Icônes et symboles des cadrans Garmin expliqués · Glean",
        "h1": "Les icônes et symboles des cadrans Garmin expliqués",
        "description": "Ce que veulent dire les petits dessins d'un cadran Garmin : cœur, empreintes, flamme, éclair, "
                       "escalier, téléphone, cloche et lune, et pourquoi une donnée affiche --.",
        "text": """
Un cadran a la place pour un nombre, pas pour le mot qui dit ce qu'il est. Les cadrans marquent donc chaque donnée d'un petit dessin : un cœur pour la fréquence cardiaque, des empreintes pour les pas. La plupart des cadrans, ceux de Garmin compris, utilisent le même genre de dessin pour les mêmes choses, même si chacun les dessine à sa façon. Voici ce qu'ils veulent dire, tels que nos cadrans les dessinent.

## Les données

- Un cœur : votre fréquence cardiaque actuelle, en battements par minute.
- Des empreintes de pas : les pas du jour.
- Une flamme : les calories brûlées aujourd'hui.
- Un itinéraire sinueux : la distance du jour, en kilomètres ou en miles selon le réglage de votre montre.
- Un escalier : les étages montés aujourd'hui.
- Un chronomètre : les minutes intensives de la semaine, les minutes d'activité modérée ou soutenue que Garmin compte pour un objectif hebdomadaire.
- Un éclair : la Body Battery, l'estimation par Garmin de votre énergie en réserve, de 0 à 100.
- Une tête avec un engrenage : le stress, de 0 à 100 ; en dessous de 25, c'est le repos.
- Des montagnes : l'altitude, en mètres ou en pieds.
- Un cadran à aiguille : la pression barométrique.
- Des poumons : la respiration, vos respirations par minute.
- Une goutte marquée O2 : Pulse Ox, l'oxygène dans votre sang.
- Un sablier : le temps de récupération, les heures qui restent avant d'être prêt pour un entraînement intense.
- Un cœur barré de bandes : la VO2 max, la mesure de votre forme selon Garmin.
- Un croissant de lune : le score de sommeil, la nuit dernière notée sur 100.

## La météo et le soleil

- Un soleil, des nuages, la pluie, la neige, un orage ou le brouillard : la météo actuelle, avec la température à côté.
- Un thermomètre : les maximales et minimales prévues du jour, écrites 19°/9°.
- Un soleil sur l'horizon : le prochain lever, avec ses rayons, ou le prochain coucher, un demi-soleil qui descend sous la ligne.

## Les symboles du haut

Certains symboles ne sont pas des données mais l'état de la montre, et un cadran bien fait ne les montre que lorsqu'ils ont quelque chose à dire :

- Une batterie : la charge de la montre, son niveau et souvent un pourcentage.
- Un symbole Bluetooth barré, ou un téléphone : votre téléphone n'est pas connecté, donc ni notifications ni météo n'arrivent.
- Une cloche, souvent avec un nombre : des notifications en attente.
- Un cercle traversé d'une barre, ou sur beaucoup de cadrans un croissant de lune : le mode Ne pas déranger est activé.
- Un réveil : une alarme est réglée.

Sur nos cadrans, une lune veut toujours dire score de sommeil et Ne pas déranger est toujours le cercle traversé d'une barre : les deux ne se confondent jamais.

## Des mots courts au lieu de dessins

Quelques cadrans marquent leurs données de mots courts, comme un terminal ou un instrument : HR pour la fréquence cardiaque, STP les pas, CAL les calories, FLR les étages, BOD la Body Battery, STR le stress, ELV l'altitude, PRS la pression, TMP la température, SUN le lever ou le coucher du soleil, REC la récupération, SLP le score de sommeil. [[logg]] se lit comme un terminal ; [[blackline]] marque chacun de ses six champs de son icône, au-dessus d'un affichage au pochoir.

[[cards:datum,blackline,matare]]

## Quand une donnée affiche --

Deux tirets veulent dire que le cadran n'a encore rien de vrai à montrer, et qu'il ne devinera pas : la météo tant que la montre n'a pas de prévision de votre téléphone, le lever et le coucher du soleil tant qu'elle ne sait pas où vous êtes, la VO2 max tant que vous n'avez pas assez couru ou marché dehors pour que Garmin la calcule. La [[help|page d'aide]] (en anglais) explique chaque cas.

## Choisir ce qu'affiche chaque emplacement

Sur chaque cadran Glean qui affiche des données, chaque emplacement peut montrer l'une de jusqu'à vingt données, ou rester vide, et son dessin suit votre choix : [[customize-garmin-watch-face|Changer ce qu'affiche votre cadran]] explique comment. Le manuel de votre montre liste les icônes d'état des cadrans de Garmin.
""",
    },
    {
        "slug": "garmin-fenix-9-watch-faces",
        "date": "2026-12-11",
        "title": "Cadrans pour Garmin fēnix 9, fēnix 9 Pro et Pro Solar · Glean",
        "h1": "Cadrans pour la Garmin fēnix 9",
        "description": "Des cadrans Connect IQ pour chaque fēnix 9 : l'AMOLED en 43, 47 et 51 mm, la Pro et son écran "
                       "de 51 mm, l'écran memory-in-pixel de la Pro Solar, et comment changer de cadran.",
        "text": """
Chaque cadran Glean tourne sur chaque fēnix 9 : la fēnix 9 en 43, 47 et 51 mm, la fēnix 9 Pro en 43, 47 et 51 mm, et la fēnix 9 Pro Solar en 47 et 51 mm. Elles comptent quatre écrans, et chaque cadran est dessiné pour chacun d'eux, ses caractères et ses chiffres faits pour cette taille plutôt qu'étirés depuis une autre.

## Quel écran a votre fēnix 9

- fēnix 9 et fēnix 9 Pro, 43 mm : AMOLED, 416 sur 416 pixels.
- fēnix 9 47 et 51 mm, et fēnix 9 Pro 47 mm : AMOLED, 454 sur 454.
- fēnix 9 Pro 51 mm : AMOLED, 466 sur 466, le plus grand écran de toutes les montres sur lesquelles tournent nos cadrans.
- fēnix 9 Pro Solar 47 et 51 mm : memory-in-pixel, 260 et 280 pixels, toujours allumé et à son meilleur en plein soleil.

## Changer de cadran sur une fēnix 9

1. Installez le cadran depuis l'appli Connect IQ Store sur votre téléphone, votre fēnix 9 sélectionnée en haut : [[install-garmin-watch-face|comment installer un cadran]] détaille les étapes.
2. Sur la montre, depuis le cadran, maintenez le bouton MENU (celui du milieu à gauche) et choisissez Cadran de montre.
3. Faites défiler jusqu'au cadran et sélectionnez-le. Ses réglages sont sur le téléphone, dans l'appli Connect IQ Store.

## Sur l'AMOLED

Les cadrans construits sur une image sont à leur meilleur sur les noirs profonds de l'AMOLED : l'aurore de [[norrsken]] au-dessus de montagnes enneigées, l'arbre fractal de lumière de braise de [[gren]], la vague qui déferle de [[dyning]]. Quand la montre se repose, l'affichage permanent laisse l'image de côté et garde un cadran sobre allumé, ce qui compte sur une montre portée des jours entiers en montagne : [[garmin-watch-face-battery-life|ce qu'un cadran coûte en batterie]] l'explique.

[[cards:norrsken,gren,dyning]]

## Sur la Pro Solar

L'écran memory-in-pixel de la Pro Solar affiche 64 couleurs et a besoin de lumière plutôt qu'il n'en dépense. Les cadrans aux grands chiffres et au contraste fort s'y lisent le mieux : [[klar]], [[stor]] avec son thème Papier, et [[kol]], un panneau tactique sur carbone tissé. Ici, les secondes continuent de battre poignet baissé.

[[cards:klar,stor,kol]]

## Des données pour les longues journées dehors

Une fēnix est faite pour les journées en montagne, et un cadran de données met ce que vous vérifiez sur un seul écran. [[karta]] pose vos données et une jauge de pourtour sur une carte topographique sombre ; [[lage]] donne à chaque donnée un verdict, en avance ou en retard ; [[blackline]] fait défiler en haut une bande de cap en direct, une boussole sur le cadran lui-même ; et [[flyg]] lit votre altitude comme l'altimètre d'un pilote.

[[cards:karta,lage,blackline]]

## Ce que la fēnix 9 ajoute

- Le tactile : maintenez une donnée sur un cadran Glean payant et la montre ouvre son propre aperçu ; maintenez la date pour votre calendrier.
- La VO2 max et le score de sommeil comme données, à côté de la fréquence cardiaque, de la Body Battery, du stress et du reste : [[garmin-watch-face-icons-explained|ce que veut dire chaque icône]].
- La mémoire pour porter une image générée derrière le cadran.

Vous venez d'une fēnix 8 ? [[garmin-fenix-8-watch-faces|Les cadrans pour la fēnix 8]] montre ce qui lui va ; un cadran acheté tourne aussi sur votre nouvelle montre, sans payer deux fois.
""",
    },
    {
        "slug": "garmin-venu-watch-faces",
        "date": "2026-12-11",
        "title": "Cadrans pour Garmin Venu 4, Venu 3 et Venu 2 · Glean",
        "h1": "Cadrans pour la Garmin Venu",
        "description": "Des cadrans Connect IQ pour Venu 4, Venu 3, 3S, Venu 2, 2S et 2 Plus : comment changer de "
                       "cadran, lesquels vont à l'écran AMOLED, et ce que coûte l'affichage permanent.",
        "text": """
La Venu est la montre connectée de tous les jours de Garmin, avec un écran AMOLED lumineux qui met un cadran en valeur. Chaque cadran Glean tourne sur la Venu 4 en 41 et 45 mm, les Venu 3 et 3S, et les Venu 2, 2S et 2 Plus, chacun dessiné pour la taille de son écran.

## Changer de cadran sur une Venu

1. Installez le cadran depuis l'appli Connect IQ Store sur votre téléphone, votre Venu sélectionnée en haut : [[install-garmin-watch-face|comment installer un cadran]] détaille les étapes.
2. Sur la montre, maintenez le doigt sur le cadran, ou ouvrez les paramètres de la montre et choisissez Cadran de montre.
3. Balayez jusqu'au cadran et sélectionnez-le. Ses réglages sont sur le téléphone, dans l'appli Connect IQ Store.

## Des cadrans faits pour l'AMOLED

L'écran d'une Venu affiche des noirs profonds et toute la gamme des couleurs. [[norrsken]] pose de grands chiffres sur une aurore boréale ; [[blom]] une branche de cerisier dont les fleurs sont votre Body Battery, sous un ciel qui suit le soleil ; [[glimt]] un salut tout en douceur sur un dégradé bleu, violet et rose.

[[cards:norrsken,blom,glimt]]

## Des cadrans élégants pour les petites Venu

Sur la Venu 4 de 41 mm, la Venu 3S et la Venu 2S, un cadran aux détails fins se porte comme un bijou. [[parla]] a un cadran en nacre, des aiguilles en or rose et des pierres taillées aux heures ; [[krans]] une couronne de roses qui ouvre une fleur à chaque douzième de votre objectif de pas ; [[stjarna]] votre constellation du zodiaque en vraies étoiles, avec la lune dans sa vraie phase.

[[cards:parla,krans,stjarna]]

## L'affichage permanent sur une Venu

Avec l'affichage permanent, une Venu garde une partie de son écran allumée quand vous ne la regardez pas, et sa batterie se vide nettement plus vite. Chaque cadran Glean dessine son propre cadran permanent sobre, qui allume moins d'un dixième des pixels de l'écran, et laisse son image de côté. Désactivez l'affichage permanent et le cadran s'allume quand vous levez le poignet. [[garmin-watch-face-battery-life|Les cadrans et la batterie de votre Garmin]] détaille tout cela.

## Maintenir le doigt

Sur une Venu 3 ou 4, maintenez le doigt sur une donnée d'un cadran Glean payant et la montre ouvre son propre aperçu pour elle, avec tous les détails ; maintenez la date pour ouvrir votre calendrier. Les Venu 3 et 4 donnent aussi à un cadran votre score de sommeil et votre VO2 max.

## Quelles Venu

La Venu d'origine ne fait tourner que les cadrans gratuits et les éditions d'essai gratuites, car Garmin n'y vend aucun cadran payant. La Venu Sq et la Venu X1 ont un écran rectangulaire, et nos cadrans sont dessinés pour les écrans ronds.

Quand quelque chose ne s'affiche pas comme il faut, [[garmin-watch-face-not-showing|un cadran qui ne s'installe pas ou ne s'affiche pas]] donne les solutions.
""",
    },
    {
        "slug": "garmin-vivoactive-watch-faces",
        "date": "2026-12-11",
        "title": "Cadrans pour Garmin vívoactive 6 et vívoactive 5 · Glean",
        "h1": "Cadrans pour la Garmin vívoactive",
        "description": "Des cadrans Connect IQ pour vívoactive 6 et vívoactive 5 : comment changer de cadran, des "
                       "cadrans pour l'écran AMOLED lumineux, et lesquels vont sur la vívoactive 4.",
        "text": """
Les vívoactive 5 et 6 partagent un même écran : un AMOLED rond et lumineux de 390 sur 390 pixels, avec le tactile et deux boutons. Chaque cadran Glean tourne sur les deux, dessiné pour cet écran.

## Changer de cadran sur une vívoactive 5 ou 6

1. Installez le cadran depuis l'appli Connect IQ Store sur votre téléphone, votre vívoactive sélectionnée en haut : [[install-garmin-watch-face|comment installer un cadran]] détaille les étapes.
2. Sur la montre, maintenez le doigt sur le cadran, ou ouvrez les paramètres de la montre et choisissez Cadran de montre.
3. Balayez jusqu'au cadran et sélectionnez-le. Ses réglages sont sur le téléphone, dans l'appli Connect IQ Store.

Si le cadran ne change pas, ou si le nouveau n'est pas dans la liste, c'est en général que l'installation n'a pas encore atteint la montre : [[garmin-watch-face-not-showing|un cadran qui ne s'installe pas ou ne s'affiche pas]] donne les solutions.

## Des cadrans pour l'écran lumineux

L'AMOLED de la vívoactive fait briller les couleurs. [[lov]] est une branche d'érable dont les feuilles d'automne sont votre Body Battery, et tombent à mesure que la journée dépense votre énergie ; [[raket]] fait voler une fusée autour du cadran jusqu'à la lune à mesure que vous marchez ; [[kompis]] garde un petit animal dont l'humeur suit votre Body Battery.

[[cards:lov,raket,kompis]]

## Pour tous les jours et chaque séance

Une vívoactive se porte pour tout, et ces cadrans vous donnent la journée d'un coup d'œil : [[ringar]] place trois anneaux d'objectif autour d'une grande heure calme ; [[ruta]] pose vos données sur de grandes tuiles de couleur, lisibles à bout de bras ; [[vecka]] dessine votre semaine en sept barres face à votre objectif.

[[cards:ringar,ruta,vecka]]

## Maintenir le doigt

Maintenez le doigt sur une donnée d'un cadran Glean payant et la montre ouvre son propre aperçu pour elle, avec tous les détails ; maintenez la date pour votre calendrier.

## La batterie

Sur une vívoactive AMOLED, c'est l'affichage permanent qui décide de votre autonomie, plus que n'importe quel cadran. Chaque cadran Glean dessine son propre cadran permanent sobre ; affichage permanent désactivé, le cadran s'allume quand vous levez le poignet. [[garmin-watch-face-battery-life|Les cadrans et la batterie de votre Garmin]] l'explique.

## Les vívoactive 4, 4S et 3 Music

Garmin ne vend pas de cadrans payants pour ces montres, nos cadrans payants ne sont donc pas dans leur store. Les cadrans gratuits, si : [[vila]], [[fjaril]] et [[lykt]], tout comme les éditions d'essai gratuites de [[siffra]], [[kol]], [[gitter]] et [[flyg]] : quand les deux jours d'un essai sont passés, un [[unlock|code de déblocage]] de ce site le garde.
""",
    },
    {
        "slug": "garmin-forerunner-165-watch-faces",
        "date": "2026-12-11",
        "title": "Cadrans pour Garmin Forerunner 165, 170 et 70 · Glean",
        "h1": "Cadrans pour la Garmin Forerunner 165",
        "description": "Des cadrans Connect IQ pour la Forerunner 165 et 165 Music, et les 170 et 70 qui partagent son "
                       "écran : changer de cadran, et lesquels vont à une montre de course AMOLED.",
        "text": """
La Forerunner 165 a apporté un écran AMOLED à la montre de course la plus abordable de Garmin : 390 sur 390 pixels, lumineux et net. Les Forerunner 170 et 70 ont le même écran, et chaque cadran Glean tourne sur les trois, éditions Music comprises, dessiné pour cette taille.

## Changer de cadran sur une Forerunner 165

1. Installez le cadran depuis l'appli Connect IQ Store sur votre téléphone, votre Forerunner sélectionnée en haut : [[install-garmin-watch-face|comment installer un cadran]] détaille les étapes.
2. Sur la montre, depuis le cadran, maintenez le bouton UP (marqué aussi MENU) et choisissez Cadran de montre.
3. Faites défiler jusqu'au cadran et sélectionnez-le. Ses réglages sont sur le téléphone, dans l'appli Connect IQ Store.

## Grand et net entre deux sorties

Sur une montre de cette taille, un cadran qui se lit d'un coup d'œil en pleine foulée vaut beaucoup. [[tavla]] écrit l'heure en chiffres de panneaux routiers avec quatre données en gros caractères dessous ; [[siffra]] fait les chiffres aussi grands que l'écran rond peut les contenir, et a une édition d'essai gratuite ; [[klar]] superpose les heures et les minutes.

[[cards:tavla,siffra,klar]]

## Des données d'entraînement sur le cadran

Réglez un emplacement sur le temps de récupération et vous voyez quand vous serez prêt pour un entraînement intense ; la fréquence cardiaque, la Body Battery et le stress montrent comment se passe la journée. [[lage]] donne à chaque donnée un verdict, en avance ou en retard ; [[kurva]] trace les dernières heures de fréquence cardiaque, de Body Battery et de stress ; [[vecka]] dessine votre semaine en sept barres face à votre objectif. [[garmin-running-watch-face|Les cadrans pour coureurs]] en propose d'autres.

[[cards:lage,kurva,vecka]]

## Une image sur l'AMOLED

L'écran de la 165 rend aussi justice aux couleurs : l'aurore boréale de [[norrsken]], l'arbre fractal de lumière de braise de [[gren]], le coucher de soleil néon sur la mer de [[kust]].

[[cards:norrsken,gren,kust]]

## Le tactile et la batterie

La Forerunner 165 a un écran tactile : maintenez le doigt sur une donnée d'un cadran Glean payant et la montre ouvre son propre aperçu pour elle, et maintenez la date pour votre calendrier. Avec l'affichage permanent, la batterie se vide plus vite ; chaque cadran Glean dessine son propre cadran permanent sobre, et [[garmin-watch-face-battery-life|les cadrans et la batterie de votre Garmin]] explique le choix.

Le [[garmin-forerunner-watch-faces|guide Forerunner]] couvre toutes les autres Forerunner, et le [[garmin-forerunner-970-watch-faces|guide Forerunner 970]] le modèle phare.
""",
    },
    {
        "slug": "garmin-forerunner-970-watch-faces",
        "date": "2026-12-11",
        "title": "Cadrans pour Garmin Forerunner 970, 965 et 570 · Glean",
        "h1": "Cadrans pour la Garmin Forerunner 970",
        "description": "Des cadrans Connect IQ pour la Forerunner 970 et les 965 et 570 47 mm qui partagent son écran : "
                       "changer de cadran, cadrans de données pour l'entraînement et images pour l'AMOLED.",
        "text": """
La Forerunner 970 est la montre de course phare de Garmin, avec un écran AMOLED de 454 sur 454 pixels ; la Forerunner 965 et la 570 en 47 mm le partagent, et la 570 en 42 mm en a un de 390 pixels. Chaque cadran Glean tourne sur toutes, dessiné pour chaque taille.

## Changer de cadran sur une Forerunner 970

1. Installez le cadran depuis l'appli Connect IQ Store sur votre téléphone, votre Forerunner sélectionnée en haut : [[install-garmin-watch-face|comment installer un cadran]] détaille les étapes.
2. Sur la montre, depuis le cadran, maintenez le bouton UP (marqué aussi MENU) et choisissez Cadran de montre ; ou maintenez le doigt sur le cadran lui-même.
3. Faites défiler jusqu'au cadran et sélectionnez-le. Ses réglages sont sur le téléphone, dans l'appli Connect IQ Store.

## Des données pour un bloc d'entraînement

Une montre d'entraînement sérieux mérite un cadran qui montre où vous en êtes. [[lage]] donne un verdict à chaque donnée autour de sa grande heure : en avance ou en retard sur votre rythme, en hausse ou en baisse. [[knut]] a six données, deux jauges d'objectif, et hier, aujourd'hui et demain dans une cordelette tressée. [[logg]] affiche sept lignes de données, chacune avec une barre vers son objectif ou une mini-courbe de deux heures.

[[cards:lage,knut,logg]]

N'importe quel emplacement peut afficher le temps de récupération, la VO2 max ou le score de sommeil, des données que la 970 donne à un cadran et que les montres plus anciennes ne peuvent pas donner : [[garmin-watch-face-icons-explained|ce que veut dire chaque icône]]. [[garmin-running-watch-face|Les cadrans pour coureurs]] en propose d'autres.

## Une image sur le grand AMOLED

L'écran de la 970 est assez grand et net pour un cadran construit sur une image : l'aurore de [[norrsken]], la vague de lumière turquoise qui déferle de [[dyning]], la fougère fractale de [[ormbunke]].

[[cards:norrsken,dyning,ormbunke]]

## Le tactile et la batterie

Maintenez le doigt sur une donnée d'un cadran Glean payant et la montre ouvre son propre aperçu pour elle ; maintenez la date pour votre calendrier. Avec l'affichage permanent, la batterie se vide plus vite, c'est pourquoi chaque cadran Glean dessine son propre cadran permanent sobre : [[garmin-watch-face-battery-life|les cadrans et la batterie de votre Garmin]] l'explique.

Le [[garmin-forerunner-watch-faces|guide Forerunner]] couvre toutes les autres Forerunner, et le [[garmin-forerunner-165-watch-faces|guide Forerunner 165]] le plus petit AMOLED.
""",
    },
    {
        "slug": "garmin-fenix-7-epix-watch-faces",
        "date": "2026-12-11",
        "title": "Cadrans pour Garmin fēnix 7 et epix (Gen 2, Pro) · Glean",
        "h1": "Cadrans pour les Garmin fēnix 7 et epix",
        "description": "Des cadrans Connect IQ pour fēnix 7, 7S, 7X et Pro, et epix Gen 2 et epix Pro : changer de "
                       "cadran, ce qui va au memory-in-pixel et à l'AMOLED, et les données affichées.",
        "text": """
La fēnix 7 et l'epix (Gen 2) sont la même montre avec deux types d'écran : la fēnix 7 un écran memory-in-pixel, toujours allumé et à son meilleur au soleil, l'epix un AMOLED. Chaque cadran Glean tourne sur toutes, de la fēnix 7S à l'epix Pro 51 mm, dessiné pour chaque écran.

## Quel écran a la vôtre

- fēnix 7S et 7S Pro : memory-in-pixel, 240 pixels.
- fēnix 7 et 7 Pro : memory-in-pixel, 260 pixels.
- fēnix 7X et 7X Pro, avec l'Enduro 2 et la tactix 7 : memory-in-pixel, 280 pixels.
- epix Pro 42 mm : AMOLED, 390 pixels. epix (Gen 2) et epix Pro 47 mm : 416. epix Pro 51 mm : 454.

## Changer de cadran

1. Installez le cadran depuis l'appli Connect IQ Store sur votre téléphone, votre montre sélectionnée en haut : [[install-garmin-watch-face|comment installer un cadran]] détaille les étapes.
2. Sur la montre, depuis le cadran, maintenez le bouton MENU (celui du milieu à gauche) et choisissez Cadran de montre.
3. Faites défiler jusqu'au cadran et sélectionnez-le. Ses réglages sont sur le téléphone, dans l'appli Connect IQ Store.

## Sur une fēnix 7

Le memory-in-pixel affiche 64 couleurs et se lit le mieux en pleine lumière : les cadrans aux grands chiffres et au contraste fort lui vont bien, et les secondes continuent de battre poignet baissé. [[klar]] dessine une heure sombre sur fond clair ; [[blackline]] est un instrument tactique avec une bande de cap en direct, une boussole en haut du cadran ; [[fjell]] est une montagne qui se couvre de neige à mesure que vous bougez, sous un ciel qui suit le soleil.

[[cards:klar,blackline,fjell]]

## Sur une epix

L'AMOLED de l'epix fait briller une image : l'aurore boréale de [[norrsken]], le cadran gothique de [[natt]] avec la lune dans sa vraie phase, l'arbre fractal de lumière de braise de [[gren]]. Au repos, l'affichage permanent garde un cadran sobre allumé et laisse l'image de côté : [[garmin-watch-face-battery-life|ce qu'un cadran coûte en batterie]] l'explique.

[[cards:norrsken,natt,gren]]

## Les données

Une fēnix affiche beaucoup, et un cadran de données l'organise pour que vous puissiez le lire : [[datum]] place ses données autour d'une grande heure nette ; [[karta]] pose vos données et une jauge de pourtour sur une carte topographique sombre ; [[kol]] donne une très grande heure, deux jauges en arc et cinq données sur carbone tissé. Chaque donnée est marquée de son icône : [[garmin-watch-face-icons-explained|ce que veut dire chaque icône]].

[[cards:datum,karta,kol]]

## Le tactile sur la fēnix 7 et l'epix

Les deux ont un écran tactile : maintenez une donnée sur un cadran Glean payant et la montre ouvre son propre aperçu ; maintenez la date pour votre calendrier. Vous passerez plus tard à une fēnix 8 ou 9 ? Un cadran acheté vous suit : voyez [[garmin-fenix-8-watch-faces|la fēnix 8]] et [[garmin-fenix-9-watch-faces|la fēnix 9]].
""",
    },
    {
        "slug": "garmin-watch-face-not-showing",
        "date": "2026-12-11",
        "title": "Cadran Garmin qui ne s'installe pas ou ne s'affiche pas : solutions · Glean",
        "h1": "Quand un cadran Garmin ne s'installe pas, ne s'affiche pas ou ne change pas",
        "description": "Que faire quand un cadran Connect IQ reste en attente, ne s'installe pas, n'est pas dans la "
                       "liste de la montre, ne change pas, affiche -- ou un symbole IQ.",
        "text": """
L'installation d'un cadran passe de l'appli Connect IQ Store, par Garmin Connect et le Bluetooth, jusqu'à la montre. Quand un cadran n'apparaît pas, l'une de ces étapes n'a pas encore eu lieu. Voici les causes habituelles, dans l'ordre où il vaut la peine de les vérifier.

## Bloqué en attente, ou qui ne s'installe pas

Un cadran indiqué en attente attend que la montre se synchronise. Il passe à la prochaine synchronisation de la montre avec Garmin Connect sur votre téléphone.

1. Gardez la montre près du téléphone, Bluetooth activé.
2. Ouvrez Garmin Connect sur le téléphone et synchronisez la montre à la main : tirez vers le bas sur l'écran principal, ou utilisez le bouton de synchronisation sur la page de votre appareil.
3. Laissez Garmin Connect ouvert jusqu'à la fin de la synchronisation ; un cadran prend une minute ou deux.
4. Toujours en attente ? Redémarrez la montre et le téléphone, puis synchronisez de nouveau.

Les deux applis doivent être à jour, et le firmware de la montre aussi : une ancienne version de l'appli Connect IQ Store ou du firmware est une cause fréquente.

## Le cadran n'est pas dans la liste de la montre

Depuis le cadran, ouvrez la liste des cadrans (maintenez MENU ou UP et choisissez Cadran de montre, ou maintenez le doigt sur le cadran sur une montre tactile). Si le nouveau cadran n'y est pas, l'installation n'a pas atteint la montre : synchronisez comme ci-dessus. Vérifiez aussi que l'appareil choisi en haut de l'appli Connect IQ Store est bien la montre que vous portez : avec plusieurs Garmin, un cadran peut partir vers l'autre.

## La montre est pleine

Une montre contient un nombre limité de cadrans, d'applis et de widgets. Quand elle est pleine, un nouveau ne peut plus y passer. Dans l'appli Connect IQ Store, ouvrez les cadrans installés de votre montre et supprimez ceux que vous ne portez plus, puis synchronisez. Un cadran acheté peut être réinstallé à tout moment, sans payer deux fois.

## Le cadran ne change pas

Le cadran que vous sélectionnez sur la montre est celui qu'elle porte. S'il revient à l'ancien, ou si la liste ne bouge pas, redémarrez la montre. Sur une montre tactile, vérifiez que l'écran tactile n'est pas verrouillé.

## Des réglages qui ne s'appliquent pas

Les réglages d'un cadran sont enregistrés sur le téléphone et passent à la montre à sa synchronisation suivante. Enregistrez dans l'appli Connect IQ Store, gardez la montre près de vous et synchronisez. S'ils ne s'affichent toujours pas, passez à un autre cadran puis revenez, ce qui oblige le cadran à relire ses réglages.

## Le cadran est figé, ou affiche un symbole IQ

Un cadran qui s'est arrêté, ou les lettres IQ avec un point d'exclamation à la place du cadran, veut dire que le cadran a rencontré une erreur. Redémarrez d'abord la montre. Si cela se reproduit, cherchez une mise à jour du cadran dans le store, et s'il n'y en a pas, écrivez à son développeur via le contact de sa page sur le store, comme l'explique la [[help#contact|page d'aide]] : nous corrigeons ce qui nous est signalé.

## Une donnée affiche --

Le cadran n'est pas en panne, il est honnête : il n'a encore rien de vrai à montrer. La météo apparaît dès que la montre a une prévision de votre téléphone ; le lever et le coucher du soleil dès qu'elle sait où vous êtes. La [[help|page d'aide]] explique chaque cas, et [[garmin-watch-face-icons-explained|ce que veut dire chaque icône]] le reste du cadran.

## Un essai affiche « Essai terminé »

Une édition d'essai gratuite fait tourner le cadran complet pendant deux jours, puis se verrouille et affiche un code QR. Pour garder le cadran, achetez-le dans le store ou obtenez un [[unlock|code de déblocage]] ici.
""",
    },
    {
        "slug": "garmin-sunrise-sunset-watch-face",
        "date": "2026-12-11",
        "title": "Cadrans Garmin avec l'heure du lever et du coucher du soleil · Glean",
        "h1": "Cadrans Garmin avec le lever et le coucher du soleil",
        "description": "Des cadrans qui affichent le lever et le coucher du soleil : en heure dans un emplacement, en "
                       "anneau de 24 heures, en arc de lumière, en ciel qui suit le soleil, et l'heure dorée.",
        "text": """
Votre Garmin sait quand le soleil se lève et se couche là où vous êtes, et un cadran peut l'afficher : en heure du prochain lever ou coucher, en lumière de toute la journée dessinée autour du cadran, ou en ciel de la couleur de l'heure. Pas besoin de GPS : le cadran utilise le lieu de la météo de votre montre, ou celui de votre dernière activité.

## La lumière de toute la journée

[[dygn]] dessine votre journée en anneau de 24 heures, midi en haut, la lumière du jour éclairée en tons chauds du lever au coucher du soleil et le soleil placé à l'heure qu'il est, avec le lever et le coucher du jour en bas, ou la lumière qui reste. [[blackline]] trace le long de son bord inférieur un arc de lumière du jour qui se remplit du lever au coucher, sous une bande de cap en direct.

[[cards:dygn,blackline]]

## Un ciel qui suit le soleil

Sur ces paysages, le ciel lui-même vous dit où est le soleil : aube, jour, crépuscule et nuit, calculés à partir de votre position, jamais à partir de l'heure seule.

- [[fjell]] : une montagne qui se couvre de neige à mesure que vous bougez.
- [[hav]] : une crique dont la marée est votre Body Battery, avec la lune sur l'eau à la nuit tombée.
- [[eng]], [[blom]] et [[lov]] : un champ de lavande, une branche de cerisier et une branche d'érable.

[[cards:fjell,hav,eng]]

## Le prochain lever ou coucher dans n'importe quel emplacement

Sur chaque cadran Glean qui affiche des données, n'importe quel emplacement peut montrer le prochain lever ou coucher du soleil : le matin le coucher à venir, à la nuit tombée le prochain lever, marqué d'un soleil sur l'horizon. Choisissez-le dans les réglages du cadran : [[customize-garmin-watch-face|Changer ce qu'affiche votre cadran]] explique comment. [[siffra]] passe aussi ses chiffres en rouges de nuit après le coucher du soleil, pour ménager vos yeux dans le noir.

## L'heure dorée et l'heure bleue

Pour les photographes, [[ljus]] est un widget consacré à la lumière elle-même : un compte à rebours jusqu'à l'heure dorée et l'heure bleue dans son aperçu, la lumière du jour autour du cadran et une boussole vers le coucher du soleil.

[[cards:ljus,siffra]]

## Quand le lever affiche --

Un cadran affiche -- tant qu'il ne sait pas où vous êtes, plutôt que de deviner. Laissez la montre recevoir la météo via Garmin Connect sur votre téléphone, ou enregistrez une activité dehors avec GPS, et les heures apparaissent. La [[help|page d'aide]] l'explique.
""",
    },
    {
        "slug": "garmin-watch-face-with-seconds",
        "date": "2026-12-11",
        "title": "Cadrans Garmin avec les secondes et une trotteuse · Glean",
        "h1": "Cadrans Garmin avec les secondes",
        "description": "Des cadrans avec les secondes en chiffres ou une trotteuse qui balaie : pourquoi les secondes "
                       "s'arrêtent sur certains écrans poignet baissé, et ce qu'elles coûtent en batterie.",
        "text": """
Beaucoup de cadrans Connect IQ n'affichent que les heures et les minutes. Chaque cadran Glean payant peut afficher les secondes, et a un réglage pour les désactiver. Qu'elles continuent de tourner poignet baissé dépend de l'écran de votre montre.

## Une trotteuse

Sur ces cadrans analogiques, les secondes ont leur propre aiguille :

- [[visare]] : une fine trotteuse à contrepoids rond, qui saute ou balaie, sur un cadran à douze grands chiffres.
- [[frost]] : une trotteuse à contrepoids en flocon de neige, qui saute ou balaie, sur un cadran de glace.
- [[matare]] : une trotteuse qui saute ou balaie autour d'une minuterie, au-dessus de trois jauges d'instrument.
- [[atelier]] : une petite seconde qui balaie à six heures, dans un compteur à elle, comme sur une montre habillée.
- [[flyg]] : un index orange qui parcourt le pourtour avec les secondes, sur un altimètre de pilote.

[[cards:visare,frost,matare]]

## Les secondes en chiffres

Les cadrans numériques placent les secondes à côté ou sous l'heure : [[kol]] à côté d'une énorme heure blanche sur carbone tissé, [[knut]] à côté de l'heure avec le numéro de semaine, et [[datum]] avec des secondes en direct près de la date. [[artefact]] fait battre chaque seconde les deux-points au néon entre ses tubes nixie.

[[cards:kol,knut,artefact]]

## Pourquoi les secondes s'arrêtent poignet baissé

- Sur un écran memory-in-pixel, comme celui d'une fēnix 7, d'une fēnix Solar, d'une Forerunner 255 ou d'une Instinct, les secondes tournent en permanence : Garmin laisse un cadran redessiner une petite partie de l'écran chaque seconde, dans un budget d'énergie strict.
- Sur un écran AMOLED, comme celui d'une Venu, d'une vívoactive 5, d'une Forerunner 165 ou 970, d'une fēnix 8 ou d'une epix, les secondes s'affichent tant que l'écran est allumé. L'affichage permanent les laisse de côté, pour ménager l'écran et la batterie.

## Ce que coûtent les secondes

Très peu sur un écran memory-in-pixel, car un cadran ne redessine que la petite zone des secondes. Si vous voulez gagner jusqu'à la dernière heure d'autonomie, désactivez-les dans les réglages du cadran : [[garmin-watch-face-battery-life|les cadrans et la batterie de votre Garmin]] donne les autres réglages, qui comptent davantage.

[[customize-garmin-watch-face|Changer ce qu'affiche votre cadran]] détaille les réglages d'un cadran, et la page des [[analog|cadrans analogiques]] montre tous les cadrans à aiguilles.
""",
    },
    {
        "slug": "garmin-running-watch-face",
        "date": "2026-12-11",
        "title": "Les meilleurs cadrans Garmin pour la course à pied · Glean",
        "h1": "Cadrans Garmin pour coureurs",
        "description": "Des cadrans pour la course : récupération, VO2 max, fréquence cardiaque, Body Battery et votre "
                       "semaine sur un écran, et de grands chiffres lisibles en mouvement.",
        "text": """
Pendant une course, votre montre affiche ses écrans d'activité, pas le cadran. Le cadran, c'est ce que vous regardez le reste de la journée : si vous avez récupéré, comment se passe votre semaine, l'énergie qu'il vous reste pour la séance de ce soir. Ces cadrans mettent tout cela sur un seul écran.

## Les données qui comptent pour un coureur

Sur chaque cadran Glean qui affiche des données, chaque emplacement peut montrer l'une de jusqu'à vingt données. Pour un coureur, les plus utiles sont :

- Le temps de récupération : les heures qui restent avant d'être prêt pour un entraînement intense.
- La VO2 max : la mesure de votre forme selon Garmin, sur les montres qui la donnent.
- La fréquence cardiaque actuelle, la Body Battery et le stress, pour savoir dans quelle forme vous êtes aujourd'hui.
- Le score de sommeil, pour savoir comment s'est passée la nuit.
- Les minutes intensives de la semaine, la distance et les pas du jour.

Sur les montres actuelles, un emplacement Distance peut aussi afficher la distance courue cette semaine, comptée depuis le premier jour de la semaine de votre montre. [[customize-garmin-watch-face|Changer ce qu'affiche votre cadran]] explique comment, et [[garmin-watch-face-icons-explained|ce que veut dire chaque icône]] présente les dessins à côté de chaque donnée.

## Des cadrans construits sur vos données

[[lage]] donne un verdict à chaque donnée autour de sa grande heure, en avance ou en retard sur votre rythme, au-dessus d'un graphique des dernières heures. [[kurva]] trace la fréquence cardiaque, la Body Battery, le stress et la pression sur les dernières heures, chacun avec son haut et son bas. [[vecka]] dessine votre semaine en sept barres, chaque jour face à son objectif, avec en contour les jours de la semaine dernière encore à venir, pour qu'il y ait toujours quelque chose à battre.

[[cards:lage,kurva,vecka]]

## Lisibles en mouvement

Pendant un footing d'échauffement ou le retour à pied, un cadran lisible d'un coup d'œil vaut plus qu'un cadran chargé. [[tavla]] écrit l'heure en chiffres de panneaux routiers avec quatre données en gros caractères ; [[ruta]] pose chaque donnée sur une grande tuile de couleur ; [[ringar]] place trois anneaux d'objectif autour d'une grande heure calme.

[[cards:tavla,ruta,ringar]]

## Chaque pas compte quelque part

[[one-more-step]] additionne la distance que votre montre mesure chaque jour en un voyage autour de l'équateur, 40 075 km, avec des longueurs célèbres à dépasser en chemin : vos courses et vos marches comptent toutes.

Les guides pour la [[garmin-forerunner-watch-faces|Forerunner]], la [[garmin-forerunner-165-watch-faces|Forerunner 165]] et la [[garmin-forerunner-970-watch-faces|Forerunner 970]] montrent ce qui va à chaque écran.
""",
    },
    {
        "slug": "garmin-analog-watch-face",
        "date": "2026-12-11",
        "title": "Les meilleurs cadrans analogiques Garmin : aiguilles et données · Glean",
        "h1": "Cadrans analogiques pour Garmin",
        "description": "Des cadrans Connect IQ analogiques à vraies aiguilles : une montre habillée, un cadran facile à "
                       "lire, un tableau de bord, un altimètre de pilote et plus, avec vos données autour.",
        "text": """
Un cadran analogique se lit d'un coup d'œil, à l'angle des aiguilles, avant même d'avoir lu un seul chiffre. Ces cadrans sont dessinés comme de vrais cadrans de montre, chacun avec son caractère, et gardent vos données à portée de main autour d'eux.

## Classiques et habillés

[[atelier]] est une montre habillée pour montre connectée : un cadran guilloché soleillé, des aiguilles dauphine polies, un guichet jour-date et trois compteurs, avec votre nom ou vos initiales sous midi. [[parla]] est un bijou : un cadran en nacre, des aiguilles en or rose et une pierre taillée à chaque heure. [[frost]] est un cadran d'hiver en glace, avec des index de cristal et, au centre, un flocon qui grandit avec vos pas.

[[cards:atelier,parla,frost]]

## Faciles à lire

[[visare]] a douze grands chiffres et deux aiguilles impossibles à confondre : une aiguille des heures courte, large et blanche, et une longue aiguille des minutes en couleur. Il est fait pour être lu sans lunettes.

## Des instruments

[[matare]] est un tableau de bord : trois jauges avec échelles et aiguilles, quatre données dans les coins et des aiguilles en contour pour se lire par-dessus le tout. [[flyg]] est un altimètre de pilote, avec de larges aiguilles blanches et votre altitude dans ses guichets ; il a une édition d'essai gratuite. [[dack]] est une roue de course vue de profil, dont le pneu se remplit avec vos pas.

[[cards:matare,flyg,dack]]

## Avec une histoire

[[natt]] est un cadran gothique avec la lune dans sa vraie phase dans un guichet à six heures. [[skold]] est un bouclier viking rond dont les 24 runes s'allument une à une à mesure que vos pas remplissent leur objectif.

[[cards:natt,skold,visare]]

## Les secondes, et le cadran permanent

La plupart de ces cadrans ont une trotteuse, qui saute ou balaie, ou qui reste désactivée : [[garmin-watch-face-with-seconds|les cadrans avec les secondes]] explique quand elle tourne. Sur une montre AMOLED au repos, chacun garde un cadran sobre, ses aiguilles en contour ; [[atelier]] n'allume que 1 % de l'écran.

La page des [[analog|cadrans analogiques]] les montre tous ensemble.
""",
    },
    {
        "slug": "minimalist-garmin-watch-face",
        "date": "2026-12-11",
        "title": "Cadrans Garmin simples et minimalistes · Glean",
        "h1": "Cadrans simples et minimalistes pour Garmin",
        "description": "Des cadrans Connect IQ épurés : une grille suisse, de grands chiffres, l'horizon d'une planète, "
                       "trois anneaux calmes, et comment simplifier n'importe quel cadran.",
        "text": """
Un cadran minimaliste montre d'abord l'heure et garde tout le reste discret. Ceux-ci sont dessinés ainsi : une idée forte chacun, beaucoup de noir, et des données seulement là où vous les demandez.

## L'heure, et presque rien d'autre

[[stor]] pose les heures sur les minutes en chiffres aussi hauts que votre montre le permet. [[klar]] superpose aussi l'heure, aussi grande que l'écran le permet, avec une donnée de chaque côté. [[siffra]] fait les chiffres aussi grands que l'écran rond peut les contenir, avec une jauge de chaque côté ; il a une édition d'essai gratuite.

[[cards:stor,klar,siffra]]

## Un design qui se remarque

[[gitter]], c'est le style typographique international au poignet : une grille de six colonnes, des heures très grasses sur les minutes dans votre couleur d'accent, trois données dans les cellules de la grille. [[horisont]] fait se lever une planète sombre sur le cadran, son horizon un mince filet de lumière qui grandit avec vos pas, en noir et blanc ou dans l'une de quatre teintes. [[ringar]] place trois anneaux d'objectif calmes autour d'une grande heure.

[[cards:gitter,horisont,ringar]]

## Calme comme le papier

[[vila]], un cadran gratuit, se lit comme une liseuse : une grande heure dans un caractère de livre à empattements, posée sur un sablier gravé dont le sable s'écoule à mesure que vous marchez.

[[cards:vila]]

## Simplifier n'importe quel cadran

Chaque cadran Glean vous permet de désactiver ses données une à une dans ses réglages, et de masquer les secondes. Moins d'éléments, c'est une lecture plus rapide et un peu moins de batterie : [[customize-garmin-watch-face|Changer ce qu'affiche votre cadran]] explique comment. La page des [[simple|cadrans simples]] les montre tous ensemble, et [[easy-to-read-garmin-watch-face|les cadrans faciles à lire]] ceux qui sont faits pour être lus sans lunettes.
""",
    },
    {
        "slug": "garmin-christmas-tree-watch-face",
        "date": "2026-12-11",
        "updated": "2026-12-19",
        "title": "Sapin de Noël Garmin : comment mettre un sapin sur votre montre Garmin · Glean",
        "h1": "Comment mettre un sapin de Noël sur votre montre Garmin",
        "description": "Un sapin de Noël sur votre Garmin en deux minutes : un cadran dont vous décorez le sapin en "
                       "marchant, lumière après lumière, avec une étoile à votre objectif et le compte à rebours jusqu'à Noël.",
        "text": """
Un sapin de Noël sur votre Garmin, c'est un cadran : vous l'installez depuis votre téléphone, et la montre le porte jusqu'à ce que vous en choisissiez un autre. Celui-ci fait plus que rester là : c'est vous qui le décorez, à chaque pas.

## Étape par étape

1. Sur votre téléphone, ouvrez l'appli Connect IQ Store et vérifiez que votre montre est sélectionnée en haut.
2. Cherchez Gran, ou ouvrez [[gran]] ici et choisissez le bouton du store.
3. Choisissez Installer. Gran se paie une fois, via Garmin ; gardez la montre près du téléphone pendant la synchronisation.
4. Sur la montre, maintenez le bouton Menu, choisissez Cadran de montre et sélectionnez Gran. Sur une Venu ou une vívoactive tactile, maintenez plutôt le doigt sur le cadran lui-même.

[[cards:gran]]

## Décorez le sapin en bougeant

[[gran]] est un épicéa par une nuit de neige, avec 24 lumières dans ses branches. Éteintes le matin, elles s'allument une à une à mesure que vos pas s'additionnent, et l'étoile au sommet s'allume quand vous atteignez votre objectif du jour. Marchez davantage et le sapin est entièrement décoré ; reposez-vous et il vous attend. Dans ses réglages, les lumières peuvent suivre votre Body Battery, vos minutes intensives ou vos étages au lieu de vos pas.

## Les jours jusqu'à Noël sous le sapin

Gran compte les jours jusqu'au jour de Noël sous le sapin, à côté des cadeaux. Il peut aussi compter jusqu'au réveillon de Noël ou à la Saint-Sylvestre, ou se passer du compte à rebours, et ses quatre valeurs affichent la fréquence cardiaque, la météo, la Body Battery et plus encore.

## À votre goût

- Cinq thèmes : Midnight, Snowfall, Nordic, Gold et Candy
- Des lumières multicolores, blanc chaud, or ou bleu
- Une neige qui tombe légère, dense ou pas du tout, et de la neige sur les branches ou non
- 12 ou 24 heures, les secondes et la date affichées ou non

## Un sapin géant, ou un sapin dans une boule à neige

[[julnatt]] place de grands chiffres bien lisibles au-dessus d'un sapin géant illuminé sur une place enneigée. [[glob]] enferme une maisonnette, son sapin et le traîneau du père Noël dans une boule à neige, et a une édition d'essai gratuite : installez-la et le cadran entier fonctionne deux jours avant que vous décidiez. Pour le garder, achetez-le dans le store ou obtenez ici un [[unlock|code de déverrouillage]].

[[cards:julnatt,glob]]

## Quand le sapin n'apparaît pas

Un cadran qui reste en file d'attente, ou n'apparaît jamais sur la montre, ne l'a pas encore atteinte : [[garmin-watch-face-not-showing|un cadran qui ne s'installe pas ou ne s'affiche pas]] passe en revue les solutions, et [[install-garmin-watch-face|comment installer un cadran]] chaque étape.

## Plus pour les fêtes

Le traîneau du père Noël devant la lune, le père Noël lui-même, une famille de bonshommes de neige et un pull de Noël qui se tricote pendant que vous marchez : la page des [[christmas|cadrans de Noël]] les montre tous.
""",
    },
    {
        "slug": "garmin-new-year-countdown-watch-face",
        "date": "2026-12-19",
        "title": "Cadrans Garmin avec compte à rebours du Nouvel An : feux d'artifice, champagne, minuit · Glean",
        "h1": "Cadrans Garmin avec compte à rebours du Nouvel An",
        "description": "Comptez jusqu'au Nouvel An sur votre Garmin : des feux d'artifice qui s'allument avec vos pas, une "
                       "tour de champagne, une horloge en chiffres romains pour minuit et un cadran pour vos bonnes résolutions.",
        "text": """
À la Saint-Sylvestre, votre montre compte pour vous : les jours jusqu'au Nouvel An tout le mois de décembre, puis, sur la plupart de ces cadrans, les heures et les minutes le dernier jour et les dernières secondes avant minuit. Ils fonctionnent sur les montres Garmin rondes, de la fēnix et la Forerunner à la Venu et la vívoactive.

## Des feux d'artifice qui sont vos données

[[salva]] tire trois feux d'artifice au-dessus d'une ville la nuit, et chacun est une jauge : ses rayons s'allument un à un à mesure que vos pas, votre Body Battery ou votre fréquence cardiaque montent, et il s'épanouit d'un second anneau d'étincelles à votre objectif. Le compte à rebours se tient sur les toits, sous une grande heure bien affirmée.

[[nyar]] place de grands chiffres bien lisibles sous les feux d'artifice de la Saint-Sylvestre au-dessus d'une vieille ville enneigée, avec les jours jusqu'au Nouvel An, une valeur de votre choix et une barre d'objectif.

[[cards:salva,nyar]]

## Du champagne à minuit

[[bubbel]] est un cadran Art déco, or sur noir : une tour de coupes de champagne qui se remplit coupe après coupe avec vos pas, quatre valeurs, une heure élégante et le compte à rebours du Nouvel An à côté d'une bouteille de bulles.

## Un clocher à minuit

[[tolv]] est un cadran analogique classique pour minuit : des chiffres romains avec un XII doré, des aiguilles dorées, un sous-cadran qui compte jusqu'au Nouvel An, et des confettis qui tombent sur le cadran de minuit moins dix à une heure du matin.

[[cards:bubbel,tolv]]

## Un cierge magique qui brûle avec votre journée

[[bloss]] courbe un cierge magique le long du bord, qui se consume au fil de la journée, sous une heure au néon lumineux, avec trois pastilles pour le compte à rebours, votre fréquence cardiaque et vos pas.

## Tenez votre résolution

[[lofte]] déroule toute l'année comme une horloge : douze calendriers mensuels où chaque jour où vous atteignez votre objectif s'allume, avec votre série et les jours réussis au centre. Choisissez les pas, les étages ou les minutes intensives comme résolution. Jusqu'à minuit, il compte jusqu'au Nouvel An ; le 1er janvier, une nouvelle année commence.

[[cards:bloss,lofte]]

## Après minuit

Le jour de l'An, Salva, Bubbel, Tolv et Bloss affichent les chiffres de la nouvelle année. Si vous préférez voir autre chose, la place du compte à rebours accueille toute l'année une autre de leurs valeurs. Parmi les [[christmas|cadrans de Noël]], [[gran]], [[tomte]] et [[snemand]] peuvent aussi compter jusqu'à la Saint-Sylvestre.

## Comment en installer un

Ouvrez l'appli Connect IQ Store sur votre téléphone, votre montre sélectionnée, cherchez le cadran par son nom ou ouvrez-le depuis sa page ici, et choisissez Installer. [[install-garmin-watch-face|Comment installer un cadran]] détaille chaque étape.
""",
    },
    {
        "slug": "chinese-new-year-garmin-watch-face",
        "date": "2026-12-19",
        "title": "Cadran Nouvel An chinois pour Garmin : compte à rebours du Nouvel An lunaire 2027 · Glean",
        "h1": "Un cadran du Nouvel An chinois pour Garmin",
        "description": "Comptez sur votre Garmin jusqu'au Nouvel An lunaire du 6 février 2027, l'année de la Chèvre, "
                       "sous des lanternes rouges, avec de grands chiffres, vos données et une barre d'objectif.",
        "text": """
Le Nouvel An lunaire 2027 tombe le samedi 6 février, premier jour de l'année de la Chèvre. [[varfest]] compte jusqu'à lui sur votre Garmin, sous des lanternes rouges tendues au-dessus d'une vieille rue, la nuit.

[[cards:varfest]]

## Le compte à rebours

Une petite lanterne et les jours restants se tiennent à côté de l'heure. Pendant la fête, du jour de l'An jusqu'à la fête des Lanternes, le quinzième jour, la lanterne s'affiche seule ; ensuite le cadran compte jusqu'à celui de l'année suivante, avec les dates intégrées jusqu'en 2038 : il est prêt pour chaque fête du Printemps à venir.

## Une heure qui se lit

L'heure tient sur une ligne, aussi large que l'écran rond le permet : les heures en blanc, les minutes dans la couleur de votre thème, chaque chiffre cerné pour rester net sur les lanternes. La date est dans la langue de votre montre, les secondes à côté de l'heure et la batterie en haut.

## Vos données

- Deux valeurs : le compte à rebours, la fréquence cardiaque, la météo, les pas, la Body Battery, le score de sommeil et plus, parmi vingt sources
- Une barre d'objectif pour les pas, les étages, les minutes intensives, la Body Battery, la batterie ou le stress
- Quatre thèmes, Gold, Red, Jade et Blossom, ou l'image désactivée pour un cadran noir et sobre
- 12 ou 24 heures, °C ou °F

## Comment l'installer

Ouvrez l'appli Connect IQ Store sur votre téléphone, votre montre sélectionnée, cherchez Varfest ou ouvrez-le depuis sa page ici, et choisissez Installer. [[install-garmin-watch-face|Comment installer un cadran]] détaille chaque étape.

## Plus de cadrans de fête

Les [[christmas|cadrans de Noël]] comptent jusqu'à Noël, et [[garmin-new-year-countdown-watch-face|les cadrans avec compte à rebours du Nouvel An]] jusqu'à minuit le 31 décembre.
""",
    },
]
