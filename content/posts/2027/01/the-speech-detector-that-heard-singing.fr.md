+++
title = "Le détecteur de parole qui entendait du chant"
slug = "le-detecteur-de-parole-qui-entendait-du-chant"
description = "Un détecteur de 18 Kio a battu un modèle neuronal sur un test de parole et a perdu sur des enregistrements réels. Une voix claire prise pour du chant a montré à ses auteurs exactement ce qu'il fallait modifier."
tags = ["research", "projects"]
date = 2027-01-02T04:05:09+01:00
draft = false
+++

Un enregistrement de voix claire a donné plus de fil à retordre au détecteur qu'une version bruitée du même extrait. Sur l'échantillon clair, le programme n'a signalé de la parole que 15,3 % du temps. Sa principale hypothèse concurrente était le chant. Les chercheurs pouvaient voir les chiffres qui avaient conduit à ce résultat ; ils ont donc tenté une expérience qui serait difficile à mener avec un service vocal fermé. Ils ont conservé l'exemple clair et remplacé certaines mesures par celles issues de la version bruitée.

Jiasheng Zhuang, Yuan-Hang Zhang et Xinghan Chen décrivent cette expérience dans une prépublication (preprint) de décembre consacrée à code-vad, un détecteur d'activité vocale en flux continu. Son rôle compte parmi les moins visibles d'une interface vocale. Avant qu'un système de reconnaissance puisse transformer une phrase en mots, un composant doit déterminer quelles portions du flux entrant sont susceptibles de contenir quelqu'un en train de parler. Code-vad prend cette décision par trames de dix millisecondes à l'aide d'une bibliothèque en C qui occupe 17,9 Kio après suppression des symboles. Un système peut l'exécuter sans charger d'environnement d'exécution pour réseau neuronal.

## Dix millisecondes à la fois

Ce filtre peut se tromper de deux façons. S'il s'ouvre sur un bruit de fond, la suite du système doit traiter un son que personne n'a prononcé comme instruction. S'il se ferme pendant que quelqu'un parle, le moteur de reconnaissance risque de ne jamais recevoir la syllabe manquante. Une équipe peut réduire l'une des deux erreurs simplement en tolérant davantage l'autre. Une affirmation brute sur la précision devient donc difficile à interpréter : ce qui compte, c'est l'endroit où l'équipe a placé le seuil et la nature des sons présents lors de la mesure.

Un simple seuil de volume aurait particulièrement du mal face à un chuchotement et à un ventilateur bruyant. Les auteurs décrivent plutôt un son à travers des motifs qui évoluent à différents rythmes. Ils mesurent des caractéristiques de hauteur tonale, de structure harmonique et de mouvement dans le signal, puis combinent ces mesures avant de les comparer à des classes acoustiques. Ces classes offrent au programme plus d'une seule représentation de ce à quoi devrait ressembler la parole. Une voix basse, une voix réverbérée et un dialogue peuvent aboutir à la même décision finale par des chemins différents.

L'étape ajustée compte treize classes, six pour la parole et sept pour les autres sons. Ces dernières incluent le chant, le rire, la musique et les bourdonnements. Il s'agit d'un choix portant sur ce que l'application souhaite entendre. Un chanteur et un locuteur utilisent tous deux une voix humaine, mais un système qui attend le début d'une prise de parole a une bonne raison de les traiter différemment. Dans l'enregistrement clair qui a ouvert l'expérience, c'est précisément sur cette distinction que le classifieur s'est trompé.

L'implémentation est suffisamment compacte pour inciter à un raccourci trompeur lorsqu'on la décrit. Il y a bien de l'apprentissage ici : le programme embarque 857 paramètres ajustés, même si son traitement du signal est écrit en C lisible et qu'aucun réseau neuronal n'est exécuté. La distinction utile en ingénierie concerne ce qu'il faut livrer avec l'application. Dans la comparaison de taille présentée par l'article, la bibliothèque allégée représente moins d'un centième de la taille des seuls poids de Silero v5. Comparer des installations complètes donne un rapport différent, car un environnement d'exécution neuronal peut être partagé avec d'autres composants d'une application.

## Le classement change selon l'enregistrement

Les auteurs ont comparé leur détecteur à Silero v5 et TEN VAD, deux systèmes existants conçus pour la même tâche. Sur leur jeu de développement, ils ont fixé la comparaison à un taux de détections manquées commun de 5 %. À ce point, code-vad affichait un taux de fausses alarmes de 7,8 %, Silero environ 8,9 % et TEN environ 25 %. Un développeur soucieux du volume d'audio indésirable transmis en aval peut comprendre cette mesure sans connaître le fonctionnement interne d'aucun des trois programmes. Elle répond à une question précise à un point de fonctionnement précis.

Le jeu de développement avait aussi servi aux auteurs à régler le système. Une évaluation sur un jeu de test réservé et scellé restait à mener. Sur des enregistrements réels, une autre mesure, l'aire sous la courbe caractéristique de fonctionnement du récepteur (ROC), a placé Silero en tête avec 0,902 contre 0,850 pour code-vad. Cette mesure examine l'ensemble des seuils : elle évalue avec quelle fiabilité un score classe un exemple de parole au-dessus d'un exemple sans parole. Un seuil bien choisi sur des données familières et une bonne séparation sur une autre collection de sons constituent deux résultats distincts.

Un chuchotement a offert une autre manière d'observer le coût d'une amélioration d'un chiffre mis en avant. Dans une expérience, les chercheurs ont attribué des poids a priori égaux aux treize classes au lieu d'utiliser leurs proportions issues de l'entraînement. Le rappel sur les chuchotements est passé de 0,336 à 0,819. Dans le même temps, le détecteur a plus souvent pris le rire pour de la parole et s'est ouvert plus fréquemment pendant les pauses d'un chuchotement. Modifier ensemble les treize poids initiaux ne permet pas d'identifier lequel était responsable, mais montre comment un gain en apparence bienvenu peut se faire entendre ailleurs.

## Deux indices combinés

Pour la voix claire problématique, l'équipe a pu procéder de manière plus sélective. Elle a réparti les mesures en groupes et les a substitués un groupe à la fois. Emprunter uniquement les mesures de mouvement à la version bruitée a fait monter la proportion classée comme parole à 58 %. Emprunter seulement les mesures de hauteur tonale et d'harmoniques l'a au contraire fait baisser à 10,7 %. Quelqu'un cherchant l'unique caractéristique fautive aurait pu s'arrêter là et écarter la hauteur tonale comme piste prometteuse.

Les chercheurs ont ensuite substitué ensemble les mesures de mouvement et celles liées à la hauteur tonale. La proportion classée comme parole a atteint 100 % sur cet exemple. Cette intervention n'a transformé ni l'enregistrement bruité en meilleur microphone, ni le petit détecteur en vainqueur sur des enregistrements réels. Elle a localisé l'interaction qui avait compté dans une erreur reproductible. Sur l'enregistrement d'origine, le vote le plus fort du programme était allé au chant. Une fois les deux groupes échangés, il est allé à la parole avec réverbération.

## Références

- Silero Team. *Silero VAD*. https://github.com/snakers4/silero-vad
- TEN Framework. *TEN VAD*. https://github.com/TEN-framework/ten-vad
- Zhuang, J., Zhang, Y.-H., & Chen, X. (2026). *code-vad: Explainable Pure-Code Streaming Voice Activity Detection in 18 KiB of C99*. https://arxiv.org/abs/2612.49265
- Zhuang, J., et al. (2026). *code-vad*. https://github.com/cnbeining/code-vad
