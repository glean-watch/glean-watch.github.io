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
    {
        "slug": "garmin-forerunner-watch-faces",
        "date": "2026-12-07",
        "title": "Cadrans pour Garmin Forerunner 265, 965, 570 et 970 · Glean",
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
]
