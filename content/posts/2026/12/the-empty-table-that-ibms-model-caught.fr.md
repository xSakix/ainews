+++
title = "Le tableau vide que le modèle d'IBM a détecté"
slug = "le-tableau-vide-que-le-modele-d-ibm-a-detecte"
description = "IBM a entraîné un petit modèle à écrire des vérifications pour une requête avant d'essayer d'y répondre. Une ligne manquante montre ce que cette approche peut corriger, tandis que deux façons de noter le même tableau montrent où s'arrête son autorité."
tags = ["research", "tools", "models"]
date = 2026-12-15T04:05:00+01:00
draft = false
+++

La Lune peut être visible en plein jour. Dans un exemple publié par IBM Research le 14 décembre, la requête demandait d'expliquer pourquoi dans un tableau. Une colonne devait nommer chaque raison et une autre l'expliquer. Chaque cellule pouvait contenir au maximum 20 mots. La première réponse comportait un en-tête. En dessous, il n'y avait rien.

Une discussion ordinaire aurait pu s'arrêter là, laissant à la personne ayant posé la question le soin de signaler l'omission. Dans la démonstration d'IBM, un court programme Python avait déjà fixé les conditions pour accepter une réponse. Une vérification a constaté qu'il y avait trop peu de lignes pour constituer un tableau. Une autre a cherché une explication au sujet de la Lune et n'en a trouvé aucune. Le système a fait une nouvelle tentative. La réponse suivante contenait trois lignes de raisons et d'explications.

## Qui écrit le test ?

Les chercheurs avaient entraîné un générateur au-dessus d'un modèle de langage Granite. Son rôle consistait à lire une requête et à écrire un programme pour y répondre. Le programme pouvait effectuer une partie du travail en Python et confier le reste à un modèle. Il pouvait également associer une vérification à un appel particulier. IBM a utilisé Mellea, une bibliothèque open source permettant de combiner une logique de programme ordinaire avec des appels de modèle. Un développeur qui examine l'exemple de la Lune peut voir quelles conditions doivent être remplies avant que le programme n'accepte le résultat.

La distinction entre deux de ces conditions peut facilement passer inaperçue à la lecture d'un tableau terminé. Compter des mots est une opération que Python peut exécuter. La vérification peut repérer une cellule qui dépasse sa limite et fournir à la tentative suivante une raison précise de la raccourcir. Déterminer si une courte phrase explique réellement la visibilité en plein jour est une tout autre tâche. Dans l'exemple, le programme confie ce jugement à un modèle. Les deux vérifications rendent un verdict. Une seule d'entre elles peut être tranchée en comptant.

Une décision intervient avant l'un ou l'autre verdict. Quelqu'un doit identifier ce qu'exige la requête. Ici, cette responsabilité incombe au générateur. S'il retient les deux noms de colonnes mais oublie la limite de mots, une réponse peut réussir tous les tests exécutés par le programme tout en enfreignant la requête. Une personne qui examine la trace peut comparer les vérifications avec la formulation initiale. Un résultat au vert, à lui seul, ne comporte aucune mention d'une exigence qui n'est jamais devenue un test.

## Apprendre à un modèle à écrire un programme

Shanmukha Guttula et ses collègues ont décrit la méthode dans une prépublication (preprint) du 4 décembre. L'équipe a entraîné des adaptateurs tout en maintenant fixes les poids sous-jacents de Granite. Lors de l'étape initiale, un modèle plus grand a généré des exemples associant des instructions à des programmes. L'équipe a conservé les programmes qui s'exécutaient et réussissaient des contrôles de qualité. Elle a utilisé environ 34 000 paires pour le générateur de trois milliards de paramètres et 24 000 pour celui de huit milliards de paramètres. Lors d'une étape ultérieure, elle a échantillonné et exécuté plusieurs programmes proposés pour chaque instruction.

Un programmeur sait généralement à l'avance à quelle fonction appartient un test. Ici, le générateur décide également du nombre d'appels de modèle nécessaires à la tâche, de l'endroit où placer la vérification et de l'appel à répéter en cas d'échec d'un résultat. Relancer l'ensemble du programme écarterait un travail déjà validé. Régénérer le programme lui-même offrirait même au système une nouvelle occasion de modifier les conditions de réussite. Maintenir le programme fixe permet à un observateur de distinguer une réponse corrigée d'un test plus facile.

Les auteurs ont essayé des solutions plus simples. Demander au modèle de base d'écrire des programmes sans cet entraînement, l'affiner (fine-tuning) uniquement sur des réponses ou lui demander de critiquer et de réviser ses propres réponses n'a pas permis de reproduire leurs gains en suivi d'instructions. Un agent distinct qui découpait une requête en tâches et vérifiait le résultat combiné a obtenu des scores inférieurs à la réponse directe pour le plus petit modèle et l'a approximativement égalée pour le plus grand. Découper le travail en étapes ne suffisait pas dans ces comparaisons.

## Ce qu'a apporté une nouvelle tentative

Pour évaluer une nouvelle tentative, la comparaison utile consiste à se demander ce que le système aurait pu faire d'autre avec ce calcul supplémentaire. Dans une expérience, IBM a maintenu fixes les programmes générés et les a exécutés avec et sans correction locale. Sur sept bancs d'essai (benchmarks) de suivi d'instructions, le plus petit modèle a gagné 2,0 points par rapport à la réponse directe avant même toute correction. La correction a ensuite ajouté 2,3 points. Pour le plus grand modèle, les gains correspondants étaient de 1,9 et 1,7 point.

Les chercheurs ont également échantillonné plusieurs réponses complètes et sélectionné la meilleure. Dans leur comparaison, la correction locale a utilisé environ 188 tokens (jetons) générés supplémentaires par tâche pour le plus petit modèle, contre environ 495 pour la sélection de la meilleure réponse parmi plusieurs. Cette dernière méthode a légèrement davantage progressé en suivi d'instructions. Ces décomptes de tokens incluent la validation effectuée par le modèle. Il s'agit de moyennes sur dix benchmarks qui mesurent le texte généré, de sorte qu'ils ne permettent pas de déterminer combien de temps un utilisateur devrait attendre. Les paramètres d'échantillonnage différaient également d'une méthode à l'autre.

Sur les dix benchmarks de l'évaluation principale, le plus petit modèle équipé de programmes générés a obtenu une moyenne de 47,2 points, proche des 48,4 points du plus grand modèle lorsqu'il répondait directement. Le plus grand modèle a également progressé avec la même méthode. Les requêtes comportant des conditions dénombrables se prêtaient particulièrement bien à la correction. Il existe une différence concrète entre indiquer à un modèle qu'une réponse semble faible et désigner la cellule précise qui a enfreint une limite énoncée.

## Deux évaluateurs lisent les mêmes réponses

Sur le benchmark de tableaux TreB, la correspondance exacte et la notation par modèle ont évolué en sens opposés. Pour le modèle de huit milliards de paramètres, le score de correspondance exacte est passé de 0,1 à 19,0. Le score attribué par le modèle juge a reculé de 60,8 à 58,4. Le plus petit modèle a présenté la même divergence de direction. Une évaluation ne rapportant que la correspondance exacte l'aurait manquée. Ne rapporter que le score du juge aurait masqué une évolution de la fréquence à laquelle la sortie correspondait à la réponse attendue.

La démonstration hébergée par IBM permet au lecteur d'examiner le programme généré et la trace des tentatives. Une autre exécution peut produire des vérifications différentes, et épuiser le nombre de tentatives autorisées peut tout de même laisser une réponse insatisfaisante. Dans l'exemple enregistré de la Lune, le premier échec peut être vérifié par le lecteur sans aucune connaissance en astronomie. Il y a deux noms de colonnes et aucune ligne. À la deuxième tentative, il y a enfin quelque chose sous les en-têtes que le lecteur peut juger.

## Références

- Guttula, S., et al. (2026). *Programmatic Inference: Compiling Language-Model Requests into Self-Verifying Programs*. https://arxiv.org/abs/2612.08326
- IBM Research (2026). *Programmatic Inference: Compiling Requests into Self-Verifying Programs*. https://huggingface.co/blog/ibm-research/programmatic-inference
- Mellea contributors. *Mellea: a library for writing generative programs*. https://github.com/generative-computing/mellea
