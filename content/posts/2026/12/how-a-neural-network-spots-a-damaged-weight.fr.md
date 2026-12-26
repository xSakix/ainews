+++
title = "Comment un réseau de neurones repère un poids endommagé"
slug = "comment-un-reseau-de-neurones-repere-un-poids-endommage"
description = "Des astronomes de Berkeley ont entraîné de petits réseaux à reconstruire des nombres endommagés à partir de leurs voisins. Lors de pannes simulées, ils ont à peu près doublé l'intervalle avant de devoir rafraîchir la mémoire."
tags = ["research", "hardware"]
date = 2026-12-26T04:04:05+01:00
draft = false
+++

Une particule traverse une puce mémoire. Un bit stocké change et, la fois suivante où un réseau de neurones lit cette adresse, il obtient un nombre différent. Le programme peut achever son calcul et renvoyer une prédiction d'apparence tout à fait ordinaire. À bord d'un engin spatial qui effectue une nouvelle mesure, personne n'a fourni la bonne réponse à laquelle la comparer.

Cet enchaînement est la défaillance que décrivent Peter Ma et Joshua Bloom, du département d'astronomie de Berkeley, dans leur compte rendu de décembre sur l'entraînement de réseaux destinés à l'espace. Les ingénieurs protègent depuis longtemps la mémoire contre les radiations. Les deux astronomes se sont demandé quels indices pouvaient subsister à l'intérieur même d'un modèle endommagé. Les autres nombres d'une ligne de poids pourraient-ils indiquer à un processeur de quelle entrée se méfier, puis l'aider à calculer une valeur de remplacement utilisable ?

La question est devenue plus pressante à mesure que des entreprises conçoivent des ordinateurs pour l'orbite. Ma et Bloom citent l'annonce par NVIDIA d'une plateforme de calcul spatial avec SpaceX. Leur propre article d'octobre portait sur des systèmes bien plus petits. Son résultat le plus instructif est un intervalle de temps. Dans les pannes simulées par les auteurs, combien de temps un réseau quantifié pouvait-il continuer à produire des prédictions dans les limites d'un budget d'erreur donné avant que sa mémoire ne nécessite une intervention ?

## Un motif appris avant le lancement

Un contrôleur mémoire et un réseau entraîné savent des choses différentes sur les mêmes nombres. Un contrôleur doté d'un code correcteur d'erreurs courant peut corriger un bit inversé dans un mot protégé et en détecter deux. Mais une particule peut perturber tout un groupe de cellules. Empiler les puces mémoire les unes au-dessus des autres, comme dans la mémoire à large bande passante, offre à une particule une trajectoire traversant plusieurs couches. Le matériel standard embarqué sur de petits satellites peut même être totalement dépourvu de correction d'erreurs.

La méthode de Berkeley intervient plus tôt, alors que les nombres sont encore en cours d'apprentissage. L'entraînement récompense un réseau lorsqu'il accomplit sa tâche et pénalise les poids et les activations intermédiaires qui s'écartent fortement d'un sous-espace mathématique choisi. Les entrées voisines d'un vecteur acquièrent ainsi des relations qui resteront disponibles après le déploiement. Le processeur peut reproduire la base qui définit ce sous-espace sans stocker une autre copie intacte du réseau.

Une analogie simple consiste à imaginer une colonne de relevés qui suit normalement une courbe régulière. Si un relevé fait un bond alors que les autres décrivent toujours la courbe, les relevés environnants contiennent de l'information sur la valeur manquante. Les chercheurs imposent une relation pendant l'entraînement précisément pour que le processeur dispose d'une base lui permettant d'effectuer cette déduction. Un réseau entraîné librement pourrait utiliser une coordonnée inhabituelle pour une très bonne raison. La modifier uniquement parce qu'elle paraît étrange introduirait une nouvelle erreur.

## Pourquoi la réparation demande deux passes

Lors de la première passe, le processeur projette le vecteur dans le sous-espace attendu et compare la reconstruction à ce qu'il a lu. Un écart important concentré sur quelques entrées justifie un examen plus approfondi. Une dispersion ordinaire de petites différences justifie au contraire de laisser la ligne intacte. La comparaison peut s'effectuer pendant le calcul d'une prédiction et n'exige aucune observation ultérieure de ce qu'aurait dû être la réponse.

Il serait tentant d'utiliser cette première reconstruction comme ligne réparée. Mais la reconstruction a été calculée à partir de tout ce que contient la ligne, y compris l'entrée endommagée. La projection mélange les coordonnées. Un seul mauvais nombre peut donc transmettre un peu de son erreur à plusieurs bons nombres. La première passe a rempli la tâche utile de repérer un suspect, sans encore fournir de remplacement fiable.

Lors de la seconde passe, les entrées signalées contribuent moins, voire plus du tout, à l'estimation. Les coordonnées épargnées fournissent l'information nécessaire à la reconstruction, et le processeur ne remplace que les valeurs suspectes. La différence compte même si les deux opérations sont décrites comme une projection sur le même sous-espace. Dans un cas, une mauvaise lecture participe au choix de son propre remplacement. Dans l'autre, l'estimation provient des éléments qui ont survécu à la panne.

## Ce que signifie « deux fois plus longtemps »

Ma et Bloom ont testé six bancs d'essai (benchmarks) de régression. Leur tolérance était exprimée en hausse de la racine de l'erreur quadratique moyenne, une mesure de l'écart entre les prédictions numériques et leurs cibles. Pour une augmentation autorisée de 5 %, l'intervalle médian entre deux rafraîchissements de la mémoire a atteint 2,04 fois l'intervalle sans protection. Le chiffre correspondant pour le code conventionnel qu'ils ont testé était de 1,62. Lorsque la tolérance a été élargie à 50 %, les deux chiffres s'établissaient à 1,96 et 1,07. Ces ratios décrivent une simulation menée dans des conditions précises. Ils ne permettent pas à un opérateur de savoir combien d'heures un satellite donné peut fonctionner.

Une comparaison distincte a maintenu fixe le point de contrôle entraîné en activant puis en désactivant la réparation. Cela permet de départager deux explications possibles à de meilleures prédictions : le réseau pourrait simplement avoir appris à tolérer les pannes, ou le fait de reconstruire des valeurs pourrait apporter un gain supplémentaire. L'activation de la réparation a réduit la mesure intégrée de l'erreur excédentaire utilisée par les auteurs d'environ 23 % supplémentaires. Le choix du chiffre cité importe ici. Ce pourcentage décrit une erreur excédentaire cumulée, tandis que le ratio mis en avant mesure le temps écoulé avant d'atteindre un seuil choisi.

Un ingénieur de vol devrait encore décider à quelle fréquence rafraîchir la mémoire et s'il convient de réécrire une valeur reconstruite après l'avoir utilisée. Les essais ne tranchent aucune de ces deux questions et ne disent pas comment la méthode passe à l'échelle sur des réseaux plus vastes. Ce qui a changé dans l'expérience de Berkeley, c'est l'instant qui suit immédiatement la lecture en mémoire. Avant qu'un nombre endommagé n'entre dans la prédiction suivante, le reste de sa ligne a eu son mot à dire.

## Références

- Ma, P., & Bloom, J. S. (2026). *Hardening Neural Networks for Space*. https://bair.berkeley.edu/blog/2026/12/22/hardening-intelligence/
- Ma, P. X., & Bloom, J. S. (2026). *A Radiation-Hardened, Fault-Aware Quantized Neural Network That Self-Heals*. https://arxiv.org/abs/2610.27621
- NVIDIA (2026). *NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX*. https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex
