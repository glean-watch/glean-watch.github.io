"""Les mots propres des pages de liste, en français : build.py's guide()
puts each under its page's grid; the keys and the syntax are as in en.py."""

PAGES = {
    "christmas": """
## Comment mettre un sapin de Noël sur votre Garmin

Installez [[gran]] depuis l'appli Connect IQ Store sur votre téléphone, puis choisissez-le sur la montre : un épicéa dont vous allumez les 24 lumières avec vos pas, avec une étoile à votre objectif. [[garmin-christmas-tree-watch-face|Comment mettre un sapin de Noël sur votre Garmin]] le détaille étape par étape, et après Noël [[garmin-new-year-countdown-watch-face|les cadrans avec compte à rebours du Nouvel An]] prennent le relais.

## Le compte à rebours jusqu'à Noël

La plupart de ces cadrans comptent les jours jusqu'à Noël. [[gran]] les affiche sous le sapin, près des cadeaux ; [[tomte]], [[snemand]], [[julnatt]] et [[glob]] donnent au compte à rebours sa propre donnée : un petit paquet et les jours restants. Gran, Tomte et Snemand peuvent aussi compter jusqu'au réveillon de Noël ou jusqu'au Nouvel An, et sur Tomte, Snemand, Julnatt et Glob, une autre donnée peut prendre la place du compte à rebours une fois les fêtes passées.

## Une image, et une heure qu'on lit

[[tomte]] est un Père Noël qui rit à côté d'une heure grande et nette, [[snemand]] une famille de bonhommes de neige en écharpes rouges. [[julnatt]] pose de grands chiffres sur un immense sapin illuminé dans une place enneigée, et [[glob]] enferme dans une boule à neige une maisonnette sous la neige et le traîneau du Père Noël. Chaque chiffre est tracé sur un contour sombre, pour que l'heure reste nette sur les lumières et la neige.

## Des cadrans qui se remplissent quand vous bougez

[[gran]] allume une à une les 24 ampoules de son sapin à mesure que vos pas s'additionnent, et l'étoile à votre objectif. [[kofta]] habille la montre d'un pull de Noël nordique dont la bande de rennes se tricote toute seule, maille après maille, pendant que vous marchez.

## Essayez d'abord

[[glob]] a une édition d'essai gratuite : installez-la depuis le Connect IQ Store et le cadran complet tourne deux jours avant que vous ne décidiez. La [[help#install|page d'aide]] (en anglais) montre comment installer un cadran.
""",

    "big-numbers": """
## Faits pour être lus d'un coup d'œil

Ces cadrans mettent l'heure en premier, en chiffres aussi grands que l'écran rond le permet : en courant, en plein soleil, d'un bout à l'autre d'une pièce ou le matin avant de mettre vos lunettes. Ils diffèrent par ce qu'ils montrent d'autre.

## Les plus grands chiffres

[[siffra]], [[stor]] et [[klar]] empilent les heures au-dessus des minutes, pour que chaque chiffre soit deux fois plus haut qu'une seule ligne ne le permet. [[gitter]] pose la même pile dans une grille suisse. [[rad]] et [[tavla]] gardent l'heure sur une ligne en grands chiffres, avec des données en gros caractères dessous.

## Grands chiffres et vos données

[[knut]], [[kol]] et [[datum]] associent une grande heure à de nombreuses données : fréquence cardiaque, pas, Body Battery, météo et plus. [[ringar]] ajoute trois anneaux d'objectifs, tout en calme.

## Analogique et horloge du jour

[[visare]] est un cadran analogique à douze grands chiffres et deux aiguilles impossibles à confondre. [[dag]] écrit le jour de la semaine en toutes lettres et dit s'il est le matin, l'après-midi, le soir ou la nuit.

## Sur chaque écran

Sur un écran MIP (memory-in-pixel), qui se lit le mieux à la lumière du jour, un chiffre sombre sur fond clair est souvent le plus net : c'est ainsi que [[klar]] le dessine, et [[stor]] a un thème Paper. Sur AMOLED, les chiffres sont blancs ou en couleur sur noir.
""",

    "data": """
## Tout ce que vous consultez, sur un seul cadran

Un cadran de données dispose autour de l'heure les chiffres que vous regardez toute la journée : fréquence cardiaque, pas, Body Battery, stress, la météo avec les températures maximale et minimale du jour, lever et coucher du soleil, calories, étages, altitude et, sur les montres récentes, VO2 max et score de sommeil. Sur la plupart de ces cadrans, chaque emplacement se choisit parmi jusqu'à vingt sources, ou reste vide.

## Combien de données

[[datum]] en affiche douze, [[lage]] quatorze, et chaque chiffre de Lage Pro vous dit aussi s'il est bon : en avance sur votre rythme ou en retard. [[karta]] en pose huit sur une carte topographique sombre, [[logg]] sept lignes avec chacune une barre ou une courbe de deux heures, et [[knut]] six avec deux jauges d'objectif et le numéro de la semaine.

## Lisibles à bout de bras

[[ruta]] donne à chaque donnée une tuile de couleur franche, son chiffre aussi grand que la tuile le permet, et [[tavla]] et [[rad]] écrivent les leurs en gros caractères. [[dygn]] dessine votre journée comme un anneau de 24 heures éclairé du lever au coucher du soleil ; [[prognos]] fait de la température des douze prochaines heures la crête d'une colline.

## Touchez une donnée

Sur la plupart de ces cadrans, sur une montre à écran tactile, maintenez le doigt sur une donnée pour l'ouvrir en entier sur la montre, ou sur la date pour ouvrir votre agenda.
""",

    "instinct": """
## Des cadrans pour l'Instinct noir et blanc

Les Garmin Instinct 3 Solar et Instinct E ont un écran bien à eux : noir et blanc, avec une petite fenêtre ronde en haut à droite. Peu de cadrans sont dessinés pour lui. Ceux-ci le sont, et chacun fonctionne aussi sur les montres rondes en couleur.

## Ce que fait chacun

[[kol]] est un panneau de données tactique sur carbone tissé : une très grande heure, deux jauges en arc, cinq données et une barre d'objectif. [[gitter]] pose de lourdes heures au-dessus des minutes dans une grille suisse à six colonnes, avec trois données dans ses cases. [[flyg]] est un altimètre d'avion aux larges aiguilles, avec l'altitude et la pression dans leurs fenêtres.

## La fenêtre ronde

Aucun n'est un cadran couleur réduit tant bien que mal : chacun est redessiné pour l'écran noir et blanc, et chacun donne un rôle à la fenêtre ronde. Kol y place la fréquence cardiaque sur un anneau, Gitter les secondes, et sur Flyg elle devient le tambour d'altitude de l'altimètre. Choisissez sombre sur clair ou clair sur noir.

## Essayez d'abord

Chacun a une édition d'essai gratuite sur le Connect IQ Store : le cadran complet pendant deux jours, sur votre propre montre, avant d'acheter.

## Comment télécharger un cadran sur une Instinct 3

Ouvrez l'appli Connect IQ Store sur votre téléphone, votre Instinct sélectionnée en haut, cherchez Kol, Gitter ou Flyg et choisissez Installer : chacun a une édition d'essai gratuite à côté de l'édition payante. Sur la montre, maintenez le bouton Menu, choisissez Cadran de montre et sélectionnez-le. [[garmin-instinct-watch-faces|Cadrans pour la Garmin Instinct]] indique sur quelles Instinct chacun fonctionne.
""",

    "halloween": """
## Des citrouilles, un cimetière et la lune

[[lykt]] transforme tout le cadran en citrouille sculptée : l'heure est son sourire, chaque œil porte une donnée et le nez se remplit de votre Body Battery. [[pumpa]] est un champ de citrouilles au crépuscule dont les sept lanternes s'allument une à une à mesure que vos pas s'additionnent. [[dimma]] est un cimetière sous la lune où le brouillard se lève à mesure que votre Body Battery se remplit.

## Choisissez la nuit

Lykt existe en cinq citrouilles : orange classique, une citrouille fantôme blanche à la lueur bleue et froide, rouge braise, vert poison et une citrouille noire de minuit. Le champ de Pumpa peut rester au crépuscule ou passer au givre, à l'or des moissons, à la nuit ou à une lune de sang, ou laisser le ciel suivre le soleil. La nuit de Dimma peut être claire, une lune de sang, l'heure des sorcières, la brume ou l'heure bleue.

## Tous gratuits

Les trois sont gratuits sur le Connect IQ Store. La lune de Pumpa et de Dimma montre sa vraie phase, si bien qu'ils restent justes bien après octobre.
""",

    "digital": """
## L'heure en chiffres, et votre journée autour

Les cadrans numériques écrivent l'heure en chiffres et construisent le reste avec vos données. Certains visent la lecture d'un coup d'œil, d'autres à tout voir à la fois.

## Grands et nets

[[rad]] et [[tavla]] mettent l'heure sur une ligne en grands chiffres, avec des données en gros caractères dessous. [[kol]] est un panneau tactique avec une très grande heure, et il fonctionne aussi sur l'Instinct noir et blanc.

## Beaucoup de données

[[datum]] affiche douze données, [[lage]] quatorze en indiquant si chacune est bonne, [[karta]] huit sur une carte topographique et [[knut]] six avec des jauges d'objectif. [[ruta]] donne à chacune une tuile de couleur franche, [[blackline]] ajoute un ruban de cap de boussole, et [[kurva]] trace les dernières heures de fréquence cardiaque, Body Battery, stress et pression.

## La journée et la météo

[[dygn]] dessine la journée comme un anneau de 24 heures éclairé du lever au coucher du soleil, et [[prognos]] transforme la prévision des douze prochaines heures en paysage.

## Course automobile

[[varv]] est un écran de chronométrage dont les secteurs passent au violet quand les objectifs sont atteints, et [[ratt]] le centre d'un volant de course avec quinze voyants de passage de rapport qui s'allument avec vos pas.
""",

    "fun": """
## Des cadrans qui réagissent quand vous bougez

Les cadrans ludiques font de votre journée une image qui change. Marchez, et il se passe quelque chose : [[raket]] fait voler une fusée de la Terre à la Lune et la pose à votre objectif de pas, et sur [[bana]] une voiture fait le tour du circuit une fois par heure. Sur [[klotter]], une page de carnet griffonnée se colorie à mesure que vos objectifs se remplissent.

## Noël

La plupart des cadrans de Noël vivent ici : le Père Noël sur [[tomte]], une famille de bonhommes de neige sur [[snemand]], une boule à neige sur [[glob]], un sapin illuminé sur une place sur [[julnatt]], un sapin dont les lumières se remplissent avec vos pas sur [[gran]] et un pull de Noël tricoté sur [[kofta]]. Retrouvez-les tous sur la [[christmas|page Noël]].

## Halloween

[[lykt]] est une citrouille sculptée dont chaque trou a une fonction, et [[pumpa]] un champ de citrouilles qui s'illumine pendant que vous marchez. Les deux sont gratuits.
""",

    "nature": """
## Un paysage qui suit votre journée

Dans les cadrans nature, l'image est vos données, et vous la lisez comme le vrai paysage. Sur [[fjell]], les sommets sont de la roche nue au petit-déjeuner, et la limite des neiges descend la montagne à mesure que votre objectif de pas se remplit. Sur [[blom]], dix-huit fleurs de cerisier se ferment depuis le bout des branches à mesure que la journée use votre Body Battery, chacune laissant tomber un pétale dans l'herbe. [[eng]] est un champ de lavande et [[lov]] une branche d'érable en automne, tous deux suivant votre Body Battery, et [[krans]] est une couronne de douze fleurs qui s'ouvrent une à une pendant que vous marchez.

## Un ciel qui suit le soleil

Fjell, Blom, Eng et Löv peignent le ciel de la couleur de l'heure : l'aube après le lever du soleil, le bleu dans la journée, le crépuscule avant le coucher et une nuit étoilée ensuite. Ou gardez un seul ciel toute la journée.

## La lumière

[[gren]], [[ormbunke]] et [[dyning]] sont des fractales de lumière : un arbre de braises, une fougère verte et une vague turquoise, chacun à côté d'une colonne nette avec l'heure, la date et quatre données de votre choix. [[norrsken]] pose de grands chiffres bien lisibles sur des aurores boréales au-dessus de montagnes enneigées, tracés sur un contour sombre pour rester nets sur le rideau de lumière le plus vif.
""",

    "analog": """
## Les aiguilles, et ce qu'il y a entre elles

Les cadrans analogiques gardent les aiguilles et ajoutent ce que sait une montre connectée. [[atelier]] est une montre habillée classique au cadran guilloché soleillé, avec trois compteurs et un guichet jour-date, et [[matare]] un tableau de bord de trois jauges avec échelles et aiguilles, quatre données dans les coins et des aiguilles détourées, lisibles par-dessus tout.

## Facile à lire

[[visare]] est fait pour être lu sans lunettes : douze grands chiffres dans le style des panneaux routiers et deux aiguilles que vous ne confondrez jamais, l'aiguille des heures courte, large et blanche, celle des minutes longue et en couleur.

## Chacun son histoire

[[parla]] est en nacre et or rose, avec des pierres taillées aux heures et une perle qui avance jusqu'à votre objectif de pas. [[natt]] est gothique, avec des aiguilles en os, une écriture gothique et la lune dans sa vraie phase dans un guichet à six heures. [[frost]] a un cadran de glace au bord givré et un flocon de neige qui grandit avec vos pas. [[dack]] est dessiné comme une roue de course dont la bande du pneu se remplit avec vos pas, et [[flyg]] est un altimètre d'avion, avec l'altitude et la pression dans ses fenêtres, qui fonctionne aussi sur l'Instinct noir et blanc.
""",

    "simple": """
## L'heure, et presque rien d'autre

Les cadrans épurés montrent l'heure en grand et écartent tout le reste. [[klar]] empile de lourdes heures au-dessus des minutes, pour des chiffres deux fois plus hauts qu'une seule ligne ne le permet, avec une donnée de chaque côté et rien de plus. Sur les écrans MIP, il est noir sur blanc, ce qui se lit le mieux à la lumière du jour ; un réglage l'inverse.

[[stor]] donne à chaque chiffre près d'un tiers de la hauteur de l'écran, blanc sur noir ou sombre dans le thème blanc Paper, pour le lire d'un bout de la pièce à l'autre avant de mettre vos lunettes. Une fine barre entre les lignes se remplit avec vos pas : la progression se voit sans rien lire.

## Des détails discrets

[[ringar]] entoure une heure grande et calme de trois anneaux d'objectifs, chacun légendé dans sa propre couleur pour qu'on sache lequel est lequel. [[gitter]] pose de lourdes heures au-dessus des minutes dans une grille suisse à six colonnes, trois données dans ses cases, et fonctionne aussi sur l'Instinct noir et blanc.
""",

    "geek": """
## Pour ceux qui lisent du code

[[kod]] affiche l'heure comme un diff : la minute qui vient de passer supprimée sur une ligne rouge, l'actuelle ajoutée sur une ligne verte, et vos données en lignes à puces qui passent au vert quand leur objectif est atteint. [[tanke]] est un terminal qui réfléchit toujours : un spinner tourne à côté d'un nouveau verbe chaque minute, et vos objectifs y sont suspendus comme une liste de tâches qui se coche toute seule.

## Les données, façon terminal

[[logg]] écrit sous l'heure sept lignes de données en police à chasse fixe, chacune avec une barre de dix cases vers son objectif ou les deux dernières heures en courbe, au-dessus d'une invite au curseur fixe. Son curseur ne clignote pas, pas plus que celui de Tanke : un clignotement réveillerait la montre chaque seconde.

## L'ATH d'un jeu

[[stad]] est l'affichage tête haute d'un jeu en monde ouvert sur la carte d'une ville imaginaire : cinq étoiles pour votre stress, vos pas en argent, des barres de santé et d'armure pour la Body Battery et la batterie, et une flèche de joueur qui pointe la minute.
""",

    "stylish": """
## Des cadrans à porter

Les cadrans élégants tiennent autant à leur allure qu'à ce qu'ils montrent. [[glimt]] vous salue, de bonjour à bonne nuit selon l'heure, dans un dégradé du bleu au rose en passant par le violet, vos pas remplissant un arc des mêmes couleurs sur le bord, avec quatre données dans des pastilles arrondies.

[[horisont]] fait se lever une planète sombre sur le cadran. Son horizon est un fin trait de lumière qui s'allume depuis la gauche à mesure que vos pas s'additionnent, avec un éclat à l'avant comme un lever de soleil vu de l'orbite, sous l'heure dans une police large et lourde.

[[stjarna]] dessine votre constellation du zodiaque avec les vraies étoiles, chacune à sa vraie place et à sa vraie luminosité. Les étoiles sont votre Body Battery et s'éteignent une à une à mesure que la journée l'use, et à côté de la date la lune montre sa vraie phase.

## Gratuit

[[vila]] est l'écran qu'une liseuse affiche au repos : une grande heure en police à empattements au-dessus d'un sablier gravé dont le sable s'écoule pendant que vous marchez. Il est gratuit sur le Connect IQ Store.
""",

    "fantasy": """
## Des histoires au poignet

Les cadrans fantaisie racontent une petite histoire au fil de votre journée. Sur [[vik]], une baie du Nord au crépuscule sous les branches de l'arbre du monde, un drakkar à la voile rayée quitte la rive ouest le matin et traverse l'eau à la rame à mesure que vos pas arrivent, pour accoster à votre objectif.

[[skold]] est un bouclier viking rond en planches de chêne cerclé de fer. Les 24 runes du vieux futhark sont gravées sur son bord, et elles rougeoient une à une comme des braises à mesure que vos pas remplissent l'objectif, jusqu'à ce que tout le bord soit embrasé. Choisissez le chêne nu, ou une peinture sang, corbeau, givre ou mousse.

[[dimma]] est un cimetière sur une colline la nuit, où un banc de brouillard couvre chaque pierre quand vous êtes épuisé et se lève à mesure que votre Body Battery se recharge. Sa lune montre sa vraie phase. Dimma est gratuit.
""",

    "retro": """
## Vieille technique, nouvelle montre

[[artefact]] est un instrument d'époque dans un boîtier usiné : quatre tubes Nixie avec leurs cathodes éteintes visibles derrière chaque chiffre, deux-points au néon qui pulsent chaque seconde, un VU-mètre dont l'aiguille suit votre objectif de pas, et des voyants au néon pour le téléphone, les messages, l'alarme et le mode Ne pas déranger. Cinq couleurs de tubes et trois finitions de boîtier.

[[kust]] écrit l'heure en tubes de néon lumineux sur une côte au coucher du soleil, entre deux palmiers, et son soleil s'enfonce dans la mer à mesure que vos pas remplissent l'objectif.

[[hoppa]] est un niveau de jeu en pixel art : un chat roux à l'écharpe rouge court vers le drapeau pendant que vous marchez, en ramassant des pièces, et cinq cœurs au-dessus de lui sont votre Body Battery. Atteignez votre objectif, et le drapeau se lève. Les chiffres sont construits bloc par bloc pour chaque écran, si bien qu'ils restent parfaitement nets.
""",

    "utility": """
## Des cadrans qui font bien une seule chose

[[siffra]] affiche l'heure aussi grande que l'écran rond peut la contenir, les heures au-dessus des minutes, avec une jauge de chaque côté et deux données, et passe en rouge de nuit après le coucher du soleil pour ménager vos yeux dans le noir. Il a une édition d'essai gratuite.

[[dag]] est une horloge du jour. Il écrit le jour de la semaine en toutes lettres et en grand, et dessous s'il est le matin, l'après-midi, le soir ou la nuit, avec l'heure et la date avec l'année. Il est fait pour tous ceux qui perdent le fil des jours, et il écrit les moments de la journée en dix langues.

[[vecka]] montre votre semaine en sept barres, une par jour, à partir du premier jour de la semaine réglé sur votre montre. Les jours où l'objectif est atteint sont éclairés, et les jours à venir montrent en contour ceux de la semaine passée, pour qu'il y ait toujours quelque chose à battre. Dessous, le total de la semaine, la moyenne par jour et le nombre de jours où l'objectif a été atteint.
""",

    "paid": """
## Acheté une fois

Un cadran Glean payant s'achète une seule fois sur le Connect IQ Store, via Garmin : pas d'abonnement, et chaque mise à jour ultérieure du cadran est comprise. Le store affiche le prix avant l'achat, et le cadran s'installe comme n'importe quel autre, depuis l'application Connect IQ sur le téléphone ou depuis le store sur la montre.

## Ce que propose un cadran payant

La plupart des cadrans payants vous laissent choisir chaque donnée parmi jusqu'à vingt sources, de la fréquence cardiaque et la Body Battery à la météo, la VO2 max et le score de sommeil. Ils offrent plusieurs thèmes, suivent l'horloge 12 ou 24 heures de votre montre ou vous laissent la régler, et écrivent la date dans la langue de votre montre. Sur une montre à écran tactile, maintenez le doigt sur une donnée pour l'ouvrir en entier.

## Essayez avant d'acheter

Certains cadrans payants ont aussi une édition d'essai gratuite : le cadran complet pendant deux jours, sur votre propre montre. Retrouvez-les sur la [[trial|page Essai gratuit]].
""",

    "trial": """
## Comment fonctionne l'essai gratuit

Chacun de ces cadrans a une seconde fiche sur le Connect IQ Store, son édition d'essai gratuite. Installez-la et le cadran complet fonctionne deux jours sur votre propre montre, tous réglages compris, pour voir comment il se lit sur votre écran et sous votre lumière avant de payer.

## Après l'essai

Au bout des deux jours, le cadran affiche un écran verrouillé sans l'heure, avec seulement un code QR vers la page de déblocage et son Watch ID. Pour le garder, achetez le cadran sur le Connect IQ Store, ou achetez un [[unlock|code de déblocage]] sur ce site et saisissez-le dans les réglages de l'édition d'essai dans l'application Garmin Connect : il fonctionne dès lors pour de bon, sans rien réinstaller.

## Si le store ne peut pas prendre votre paiement

Garmin ne vend pas d'applications payantes dans tous les pays. Un code de déblocage se paie sur ce site à la place, si bien que l'édition d'essai devient le cadran complet où que vous soyez. Un code est fait pour une montre, à partir du Watch ID qu'affiche le cadran.
""",
}
