+++
title = "Le point a-t-il bougé ou est-ce la caméra ?"
slug = "le-point-a-t-il-bouge-ou-est-ce-la-camera"
description = "Des chercheurs de Meta et d'Oxford ont publié CoWTracker2, un modèle qui suit des points dans une vidéo et estime s'ils se sont déplacés dans la scène physique. Son test le plus révélateur repose sur les points qu'il choisit d'écarter."
tags = ["models", "research"]
date = 2026-12-24T04:10:35+01:00
draft = false
+++

L'exemple fourni avec CoWTracker2 ouvre un extrait vidéo nommé dog.mp4. Un développeur peut marquer des points sur l'animal et sur son environnement, puis dessiner leurs tracés au fil de la vidéo. Le projet inclut une seconde façon d'afficher ces mêmes trajectoires. Un point change de couleur selon que le modèle estime que sa position dans le monde a changé ou non depuis l'image sur laquelle l'utilisateur l'a sélectionné. Deux repères se déplaçant ensemble à travers l'écran n'obtiennent pas nécessairement la même couleur.

Cette distinction est familière à quiconque a déjà essayé de filmer un sujet en mouvement. En pivotant une caméra pour suivre un animal, l'arrière-plan défile à travers l'image. Si l'animal reste centré, un repère placé sur son corps peut à peine bouger à l'écran alors même que l'animal parcourt du terrain. Mesurer la variation des coordonnées en pixels suffit pour dessiner un tracé. Cela laisse ouverte la question qui intéresse réellement un cadreur ou un programme de reconstruction : quelle partie de la vue est restée immobile ?

## Partir du point recherché

En février, Zihang Lai et ses collègues ont publié CoWTracker, un système destiné à estimer des trajectoires denses en déformant les caractéristiques d'image d'une vue à l'autre. Le suivi dense convient bien lorsqu'un programme a besoin d'un champ de correspondances sur l'ensemble de l'image. Une personne qui étudie un angle, une articulation ou un repère précis peut avoir une liste de besoins bien plus restreinte. Elle peut aussi remarquer ce repère seulement au milieu d'un extrait. Une grille choisie sur la première image ne contient pas nécessairement l'emplacement visé.

Pour l'article de décembre, Lai, Tom Monnier et Andrea Vedaldi permettent à l'utilisateur de spécifier l'image ainsi que les coordonnées horizontales et verticales. L'outil de suivi peut remonter vers le début et avancer vers la fin. Ses positions peuvent tomber entre deux pixels. Il s'agit là d'un degré de précision dans la représentation du résultat. Savoir si cette position coïncide avec l'élément visé par une personne relève d'une question empirique, que les auteurs testent sur des trajectoires annotées.

Suivre un seul point pose un problème particulier. Une petite zone d'un côté d'un objet peut ressembler à une zone de l'autre côté. L'outil de suivi échantillonne les caractéristiques à l'endroit où il estime actuellement que le point se trouve et les compare à celles de l'emplacement d'origine. Il révise son estimation au fil de plusieurs itérations. Si l'estimation a dérivé vers une autre zone similaire, les indices tirés de cette seule zone peuvent ne guère lui donner de raison de revenir en arrière.

Les auteurs donnent des voisins à l'outil de suivi. En parallèle des points demandés, il suit une grille de points d'appui qui fournissent un contexte local. L'évolution de leur disposition apporte au modèle des indices qu'un repère isolé ne lui offrirait pas. La personne qui sélectionne une cible obtient tout de même une trajectoire pour le point exact demandé. Elle n'a pas à examiner tout un champ de trajectoires pour trouver le substitut le plus proche. Dans l'exemple du chien, un masque optionnel rend la grille d'échantillonnage plus fine sur l'animal et plus grossière sur l'arrière-plan.

## Quatre informations qu'un point peut fournir

La position n'est qu'une des sorties produites. Le logiciel estime également la visibilité, le niveau de confiance et le mouvement physique par rapport à l'image de référence. La visibilité importe lorsqu'un objet au premier plan passe devant un repère. Une coordonnée peut encore être renvoyée à cet instant, mais l'affichage n'a pas à la tracer comme une observation. Le mouvement dispose de sa propre probabilité. Dans le prédicteur publié, une valeur d'au moins 0,5 active l'indicateur de mouvement. Le score sous-jacent reste accessible à toute application qui a besoin de savoir à quel point la décision était serrée.

Le tableau public des bancs d'essai (benchmarks) répond à plusieurs questions distinctes. Sur quatre tests de suivi bidimensionnel, CoWTracker2 obtient une moyenne de 73,3 sur la métrique Average Jaccard, contre 71,3 pour CoWTracker. Ces chiffres concernent la localisation et le suivi des points à travers les images. Un lecteur qui cherche la probabilité qu'un indicateur de mouvement soit correct ne peut pas prendre 73,3 pour cette probabilité. Un indicateur ne fournit pas non plus la profondeur d'un point. Il renseigne sur un changement d'état sans indiquer à l'utilisateur à combien de centimètres se trouve le point.

Pour tester le suivi tridimensionnel, les chercheurs ont fourni des données de profondeur issues d'un modèle de reconstruction distinct. Sur les 48 premières images de leur évaluation TAPVid-3D, remplacer une source de profondeur par une autre a fait passer le score moyen APD3D de 37,7 à 40,6 tout en conservant le même outil de suivi. Un laboratoire qui cherche à reproduire ce résultat doit préciser les deux composants. Exécuter seul le point de contrôle (checkpoint) de suivi publié, qui pèse 3,9 Go, renvoie les positions en pixels et les informations de mouvement. Sa fiche de modèle estime qu'environ 20 Go de mémoire GPU sont nécessaires pour traiter une centaine d'images.

Une autre expérience renverse la question. À partir des trajectoires dans l'image, un programme peut-il estimer où se trouvait la caméra ? Un point immobile offre une contrainte : l'évolution de sa position à l'écran doit rester cohérente avec les positions de caméra proposées par le programme. Un point attaché à un animal en mouvement peut enfreindre cette contrainte, même lorsque ses coordonnées dans l'image sont parfaitement exactes. Dans l'expérience d'estimation de pose de caméra menée par les auteurs, le solveur ignore les points marqués comme mobiles. Sur cinq jeux de données dynamiques, le système ainsi obtenu atteint une moyenne de 86,8 sur la mesure AUC à trois degrés rapportée. Dans cette expérience, l'une des choses les plus utiles que l'outil de suivi pouvait faire d'un point bien suivi consistait à indiquer au programme suivant de l'écarter.

## Références

- Lai, Z., Insafutdinov, E., Sucar, E., & Vedaldi, A. (2026). *CoWTracker: Tracking by Warping instead of Correlation*. https://arxiv.org/abs/2602.04877
- Lai, Z., Monnier, T., & Vedaldi, A. (2026). *CoWTracker2: Motion-Aware Sparse Point Tracking by Warping*. https://arxiv.org/abs/2612.37752
- Meta (2026). *CoWTracker2 implementation and evaluation*. https://github.com/facebookresearch/cowtracker2
- Meta (2026). *CoWTracker2 model card*. https://huggingface.co/facebook/cowtracker2
