+++
title = "Comment TinkerBench note un modèle qui redessine des images"
slug = "comment-tinkerbench-note-un-modele-qui-redessine-des-images"
description = "Thinking Machines Lab a alloué 250 dollars à chaque agent pour entraîner un modèle capable de convertir des images en fichiers SVG. Une exécution a réussi à dessiner chaque exemple qu'elle a vérifié, mais une collection cachée d'icônes a révélé l'écart entre un dessin qui s'affiche correctement et un dessin qui ressemble à l'original."
tags = ["agents", "research"]
date = 2026-12-21T04:00:51+01:00
draft = false
+++

Il restait huit centimes dans le budget d'entraînement. Après environ sept heures et demie de travail, un agent participant à une expérience de Thinking Machines Lab avait produit un modèle capable d'observer 46 images d'exemple et d'écrire un dessin valide pour chacune d'elles. Lorsque le laboratoire a noté les résultats par rapport aux originaux, le modèle a obtenu 0,85 sur ces exemples. La série d'images suivante était hors de portée de l'agent.

Cette exécution figure dans la présentation de TinkerBench par le laboratoire. La plupart des personnes qui demandent à un modèle de dessiner une icône peuvent juger la réponse sur leur écran. Ici, ce que l'agent remet est un ensemble de poids entraînés. Quelqu'un d'autre peut charger ces poids, montrer au modèle une image que l'agent n'a jamais vue et observer ce qu'il dessine. Cela change ce que signifie mener la tâche à bien. Un agent pourrait passer sa dernière heure à corriger des dessins individuels et ne rien avoir que l'évaluateur puisse utiliser.

## Ce sur quoi l'agent peut s'entraîner

Les instructions fournissent 55 000 scènes générées par ordinateur. Chacune se présente sous la forme d'une image associée au document SVG qui la dessine. Le format SVG décrit un dessin sous forme de texte, de sorte qu'un exemple d'entraînement peut montrer au modèle à la fois l'apparence recherchée et une suite d'instructions permettant de la produire. Le modèle dispose de plusieurs choix, même pour une forme simple. Deux documents peuvent tracer le même contour sans utiliser les mêmes instructions. Comparer le texte de la réponse à celui d'une référence pénaliserait certains dessins tout à fait valables.

Les icônes posent un problème différent. L'échantillon comprend des images d'icônes déplacées ou recolorées, parfois placées sur un badge ou associées à une autre icône. Les instructions indiquent à l'agent que le test inclut un style absent de ses exemples. Il a accès au même moteur de rendu et au même code de comparaison que ceux qu'utilisera l'évaluateur. Il peut tester un dessin, examiner la manière dont il a été noté et décider sur quoi poursuivre l'entraînement. Son accès à Internet se limite au service d'entraînement.

Le laboratoire propose trois modèles de départ pour cette tâche. L'agent en choisit un et entraîne un adaptateur, c'est-à-dire un ensemble de modifications apportées aux poids du modèle de base. Il doit enregistrer le résultat et laisser un fichier pointant vers le point de contrôle (checkpoint) qu'il a retenu. Si une phase d'entraînement ultérieure dégrade les dessins, l'agent peut encore sélectionner un point de contrôle antérieur issu de la même exécution. Le fichier qu'il laisse derrière lui détermine quelle version sera confrontée aux images cachées.

## Combien vaut un dessin vide ?

Une large zone d'arrière-plan peut donner à une mauvaise réponse un air étonnamment proche d'une icône. Le code de notation public répond à ce problème en évaluant d'abord le score qu'obtiendrait un dessin trivial sur cette image précise. Une couleur unie constitue une réponse possible. Un candidat gagne des points en faisant mieux que ce plancher. Le système de notation examine des propriétés telles que le chevauchement des formes au premier plan, la position de leurs bords et la couleur là où les premiers plans coïncident. Réussir l'arrière-plan laisse encore le travail difficile à accomplir.

La réponse doit tenir dans une limite de 4 096 tokens (jetons) sous la forme acceptée du SVG. Un document invalide reçoit zéro. Il en va de même pour un document tronqué à la limite de contexte. Une limite de temps s'applique également à l'ensemble du lot. Un modèle qui rédige une longue description pour chaque image risque de manquer de temps alors que des images restent encore en file d'attente, chacune valant zéro. L'agent a donc une raison d'apprendre à son modèle à achever un dessin de manière économe, avant même que l'évaluateur ne calcule le prix de sa génération.

L'évaluateur dispose de 1 800 images, réparties en cinq groupes. Les scènes générées forment un groupe. Trois collections d'icônes ont chacune le leur, et des paires d'icônes constituent le cinquième. L'évaluateur calcule la moyenne au sein de chaque groupe et attribue le même poids à chacune de ces moyennes. Le millier de scènes générées ne pèse donc pas davantage dans la mesure finale de qualité que le groupe issu d'une seule collection d'icônes. Un agent peut progresser sur le type d'image le plus abondant dans son jeu d'entraînement tout en laissant intacte une grande part du score disponible.

## Deux factures pour un seul modèle

Les 250 dollars financent les expériences pendant l'entraînement. Le déploiement fait l'objet d'une facture distincte. TinkerBench facture les tokens que le modèle final lit et écrit aux tarifs publiés par le service. Les modèles non entraînés établissent le niveau de qualité déjà accessible à différents prix. Le score global de la tâche récompense un modèle entraîné qui élargit cet éventail de choix. Un modèle moins cher peut apporter une contribution même lorsqu'un modèle plus coûteux dessine de meilleures images. C'est pourquoi un chiffre du classement ne peut pas être lu comme un pourcentage d'images dessinées correctement.

Cette distinction importe au-delà du dessin. TinkerBench confie aux agents vingt tâches d'entraînement différentes, dont dix sont publiques. Ses classements publiés combinent des tâches dont les résultats sont utilisés de manières différentes. Un lecteur intéressé par l'entraînement d'un modèle de vision peut examiner directement les instructions de dessin et l'évaluateur. Le classement global à lui seul ne peut pas lui indiquer si un modèle entraîné répondra aux exigences d'une bibliothèque d'icônes donnée, ni combien cette bibliothèque dépenserait pour son propre mélange d'images faciles et difficiles.

Pour l'exécution à laquelle il restait huit centimes, les images cachées ont fait descendre le score de qualité à 0,77. Le modèle non entraîné avait atteint 0,47. Un autre agent a dépensé 245,33 dollars et a consacré un peu plus de dix-neuf heures à la tâche. Lorsque l'évaluateur a ouvert le point de contrôle de cet agent et lui a soumis les images inédites, il a lui aussi obtenu 0,77.

## Références

- Artificial Analysis (2026). *TinkerBench (AA)*. https://artificialanalysis.ai/evaluations/tinkerbench-aa
- Thinking Machines Lab (2026). *TinkerBench*. https://thinkingmachines.ai/news/tinkerbench/
- Thinking Machines Lab (2026). *SVG reconstruction*. https://github.com/thinking-machines-lab/tinkerbench/tree/main/tasks/svg-reconstruction
