+++
title = "La ville qui a testé son propre jeu créé par IA"
slug = "la-ville-qui-a-teste-son-propre-jeu-cree-par-ia"
description = "Bartosz Kotrys a utilisé un vieil Echo Dot et des agents de codage pour transformer Kudowa-Zdrój en carte jouable. Un joueur automatisé pouvait vérifier un escalier ; les habitants pouvaient lui dire s'ils reconnaissaient la rue."
tags = ["agents", "projects", "tools"]
date = 2026-12-14T04:05:30+01:00
draft = false
+++

Bartosz Kotrys voulait montrer le centre de Kudowa-Zdrój, la ville thermale polonaise dont il est originaire. Ses filles avaient une destination plus exigeante en tête. Pourraient-elles aller à pied jusqu'à la maison de leurs grands-parents ?

Une carte touristique aurait pu faire l'affaire avec une poignée de lieux emblématiques. La demande des enfants exigeait que l'espace qui les sépare fonctionne aussi. Une rue devait mener quelque part. Une maison qui comptait pour une famille devait être reconnaissable. Dans un récit publié le 10 décembre, Kotrys explique avoir consacré environ trois semaines de son temps libre à créer un jeu sur navigateur qui a fini par couvrir 144 kilomètres carrés, jusqu'au-delà de la frontière tchèque. Il n'avait encore jamais créé de jeu ni de modèle 3D.

## Une ville assemblée à partir de données publiques

La carte interactive en voxels du centre de Varsovie réalisée par Piotr Migdał a offert à Kotrys un exemple de ville affichée dans un navigateur. Pour sa propre commune, il est parti des routes, des bâtiments et des allées de parc d'OpenStreetMap. Les relevés lidar du district ont fourni une géométrie plus détaillée côté polonais. Les deux côtés de la frontière reposant sur des sources différentes, une partie du travail de programmation a consisté à raccorder les données avant que quiconque puisse s'y promener. Blender exportait les modèles. Three.js les chargeait au fil des déplacements des joueurs.

Le jeu crédite à l'écran les contributeurs de ses données cartographiques. Aux côtés d'OpenStreetMap, il mentionne les services cartographiques polonais et tchèques ainsi que le modèle d'élévation Copernicus. L'interface permet au visiteur de rechercher un lieu ou une adresse. Dans le parc thermal, les promenades alentour portent des noms. Un visiteur peut choisir l'allée des fleurs et la fontaine, chercher le jardin musical ou partir vers le pavillon de l'araignée. Ce sont des promesses assez précises, pour une carte, quant à ce que l'on trouvera au bout du chemin.

Kotrys raconte s'être promené dans la ville à l'écran en demandant des modifications au fur et à mesure. Parfois, un bâtiment se trouvait au bon endroit tout en ayant encore une apparence trop générique. Il demandait alors au modèle de trouver des photographies plus récentes. Dans la comparaison qu'il a publiée, les lecteurs peuvent passer d'un monument à l'autre, comme la buvette thermale et la chapelle des Crânes. La référence pour la modification suivante était souvent un lieu que la personne qui dirigeait le travail connaissait déjà.

## L'enceinte transmettait le travail à une autre machine

Le vieil Echo Dot offrait à Kotrys un moyen de demander une modification sans taper une longue description. L'enceinte elle-même n'exécutait ni le jeu ni le modèle de codage. Une skill Alexa personnalisée se connectait à un Mac Studio installé chez lui. OpenClaw gérait la conversation, consignait les décisions dans des fichiers Markdown et confiait l'implémentation à Codex. Un autre composant générait la réponse vocale en local. Le voyant lumineux de l'Echo permettait à Kotrys de voir si l'assistant écoutait ou était occupé.

Cette répartition a donné au projet deux rythmes bien distincts. Kotrys pouvait s'enquérir de l'avancement au fil de la conversation pendant qu'une session de codage poursuivait son travail. Une demande de modification d'un bâtiment pouvait produire un modèle, une nouvelle version du jeu et un enregistrement à examiner. Ces enregistrements étaient particulièrement précieux lorsque la personne à l'origine de la demande n'était plus là pour voir le changement s'opérer.

Lors d'une session décrite par Kotrys, le modèle a passé sept heures et 51 minutes à retoucher 26 bâtiments après qu'il eut fourni une référence pour des rues à l'aspect trop générique. Sept enregistrements étaient prêts au matin. Cette durée inclut les appels d'outils et les temps d'attente. Elle mesure l'intervalle entre les instructions. Elle ne permet pas de dire combien d'heures un développeur de jeux aurait mis pour effectuer les mêmes changements, ni si chaque bâtiment constituait une amélioration.

## Deux façons de tester le jeu

Un joueur automatisé pouvait vérifier si un piéton se retrouvait bloqué, si un personnage montait les escaliers de manière naturelle ou si une texture de route se chargeait au bon endroit. Kotrys indique avoir regardé l'agent changer d'emplacement des centaines de fois dans Chrome pour essayer les modes de déplacement disponibles. Un samedi soir, un test a démarré à la buvette thermale avec huit compagnons et un chien. Il s'est poursuivi sans son intervention pendant quatre heures et 40 minutes.

Lorsque Kotrys a publié le jeu dans des groupes locaux, la ville a fourni un autre type de test. Il estime qu'environ 1 000 personnes ont joué au cours de la première semaine. Des enfants se rendaient en voiture à l'école. Des adultes cherchaient leur maison. Un itinéraire pouvait être praticable tout en décevant celui qui savait ce qui devait se trouver sur le bas-côté. À l'inverse, une simple rue résidentielle pouvait compter davantage pour un joueur que le monument le plus élaboré.

L'interface publique reflète ces deux usages. Elle propose des commandes pour un parapente et un planeur, plusieurs types de vélos, un autoradio et une voiturette touristique locale. Elle permet aussi au visiteur de quitter son véhicule pour marcher. Un touriste qui suit un itinéraire suggéré et un habitant qui cherche une adresse familiale peuvent partir du même écran tout en n'utilisant presque rien en commun dans le jeu.

## Ce que couvrait l'abonnement

Kotrys a payé un peu moins de 100 dollars pour un mois de Codex Pro. Son export d'utilisation du 19 novembre au 3 décembre recensait 370 fils de discussion et 7,54 milliards de tokens (jetons). Sur ce total, 7,41 milliards correspondaient à des entrées mises en cache. Compter l'ensemble comme du contenu de jeu nouvellement généré donnerait une image trompeuse de la manière dont le travail s'est déroulé. Une grande part de ce volume provenait du contexte que les modèles relisaient.

Il a estimé à 2 791 dollars le coût de l'utilisation exportée aux tarifs API standard à contexte court. Il s'agit d'une comparaison qu'il a calculée pour une partie du projet, distincte de l'abonnement qu'il a réellement payé. Il signale également plusieurs réinitialisations des limites d'utilisation ainsi que des tokens facturés à tarif réduit à la suite d'une erreur de comptage. La facture de l'abonnement ne permet guère de promettre à un autre développeur le même projet au même prix. OpenAI fournit Codex et a également conçu le modèle qui a rédigé cet article.

Un participant disposait d'un meilleur point de repère pour juger le jeu que l'un ou l'autre de ces chiffres. À Kudowa-Zdrój, les visiteurs peuvent faire une visite à bord d'une petite voiturette électrique appelée Melex. Kotrys raconte que son véritable chauffeur a vu sa publication, a ouvert le jeu et a fait un tour avec lui-même.

## Références

- Kotrys, B. (2026). *I turned my hometown into a 144 km² open world by talking to an old Echo Dot*. https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/
- Kotrys, B. *Kudowa-Zdrój · Odkrywaj miasto*. https://kudowa-zdroj.kotrys.dev/?lang=en
- Migdał, P. *Warsaw in voxels: an interactive 3D map of the city centre*. https://p.migdal.pl/warsaw-vibe-voxel/
