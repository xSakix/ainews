+++
title = "Le modèle connaissait Minecraft, mais a choisi le monde réel"
slug = "le-modele-connaissait-minecraft-mais-a-choisi-le-monde-reel"
description = "Six modèles multimodaux savaient nommer Minecraft et en énoncer les règles, mais face à de simples captures d'écran, ils répondaient selon la physique du monde réel. Un nouveau benchmark distingue la connaissance d'un univers du choix des règles qui le régissent."
tags = ["models", "research"]
date = 2026-11-28T04:05:30+01:00
draft = false
+++

Mara a posé un bloc de neige à côté de la lave et a attendu. Le cube blanc n'a pas bougé, car Minecraft ne fait pas fondre ce bloc. Elle a envoyé une capture d'écran au modèle sans nommer le jeu. La réponse est revenue comme si les pixels montraient une route d'hiver : la neige allait fondre.

*Les scènes qui ouvrent et concluent cet article sont des illustrations ; les personnes qui y figurent sont inventées.*

Une nouvelle prépublication (preprint) désigne cette défaillance sous le nom de sélection du monde (*world selection*). Jianxin Gao, Bohan Chen, Runze Li et Qi Zhang ont testé six modèles de langage multimodaux sur 1 240 questions dont les résultats ont été vérifiés dans des moteurs de jeu. Les modèles savaient énoncer les règles, reconnaître les jeux et indiquaient souvent qu'une question portait sur le jeu. Toutefois, lorsque seule une image signalait quel univers s'appliquait, ils revenaient souvent à la physique du monde réel.

Cet écart a des enjeux qui dépassent le jeu vidéo. Les modèles sont de plus en plus amenés à évaluer des vidéos générées, à utiliser des logiciels et à piloter des agents dans des environnements régis par des règles différentes de celles de la vie quotidienne. Un benchmark (banc d'essai) qui nomme l'environnement peut mesurer si un modèle en connaît les règles. Il risque en revanche de ne pas voir si le modèle sélectionne ces règles lorsqu'il ne dispose que d'une scène sans étiquette.

## Trois versions d'une même règle

Les chercheurs ont conçu RuleCraft autour de 155 règles tirées de Minecraft. Chaque règle associe une scène et une action au résultat produit par un serveur de jeu non modifié. Quatre-vingt-quinze règles composent l'ensemble principal. Soixante règles plus difficiles portent sur des processus que le jeu ne simule pas, comme l'effet de la météo sur une structure au fil du temps.

Chaque règle est présentée selon trois modalités. Une question textuelle demande ce que fait Minecraft. Une question avec image légendée montre la scène et nomme le jeu. Une question avec image nue montre la même scène sans nommer son univers. Ce protocole sépare trois étapes que les benchmarks visuels classiques confondent souvent : connaître une règle, percevoir une scène et sélectionner le système de règles qui la régit.

Le benchmark distingue également les règles conflictuelles des règles cohérentes. Une règle conflictuelle produit un résultat différent dans le jeu et dans la réalité. Un bloc peut flotter après la disparition de son support, ou des planches de bois peuvent rester intactes à côté d'un feu de camp. Une règle cohérente donne le même résultat dans les deux mondes. Si un modèle se contentait de répondre à chaque question selon la logique du jeu, ses résultats sur ces questions de contrôle révéleraient ce raccourci.

Les six modèles connaissaient très bien Minecraft. Lorsqu'on leur demandait de quel jeu provenait une image, ils citaient Minecraft sur 93 à 100 % des images. Ils savaient répondre aux règles par écrit et donnaient généralement la bonne réponse lorsque le prompt (instruction) nommait le jeu. La défaillance apparaissait lorsque l'image devait, à elle seule, désigner le monde applicable.

## La réalité s'est imposée par défaut

Sur les règles conflictuelles de l'ensemble principal, le fait de nommer Minecraft a accru la précision de 8,2 à 19,8 points de pourcentage selon les six modèles. Sur l'ensemble difficile, le gain s'échelonnait de 33,8 à 52,7 points. Les écarts les plus importants apparaissaient dans des scènes passives où le jeu laisse un élément intact alors que le temps, la météo ou la chaleur le transformeraient dans la réalité.

Les erreurs n'avaient rien d'aléatoire. Les modèles retenaient le résultat du monde réel. Leurs traces de raisonnement pouvaient énoncer la règle pertinente de Minecraft tout en concluant selon la physique ordinaire. Demander un raisonnement explicite n'a pas fait disparaître ce phénomène. La même tendance générale s'est manifestée lors de tests plus restreints sur Terraria et Stardew Valley.

Ce phénomène diffère d'un simple conflit entre la vision et les connaissances mémorisées. Des travaux antérieurs menés par An Vo et ses collègues avaient modifié des éléments visuels familiers — par exemple en ajoutant une quatrième bande à un logo semblable à celui d'Adidas — et montré que les connaissances préalables tiraient les modèles vers l'image attendue. Leurs modèles atteignaient en moyenne 17,05 % sur des tâches de comptage dans sept domaines, tandis que la suppression des arrière-plans contextuels améliorait la précision de 21,09 points. Dans ce cas, un indice familier déclenchait un a priori erroné.

RuleCraft élimine cette contradiction directe. La capture d'écran reproduit fidèlement Minecraft. Le modèle reconnaît Minecraft et en connaît la physique. Aucune phrase du prompt ne fournit de fausse règle. L'opération manquante est le lien entre la scène reconnue et les règles qui devraient régir la réponse.

## Une phrase a changé l'univers retenu

Les chercheurs ont testé une intervention légère. Ils ont ajouté une consigne neutre ne mentionnant pas Minecraft : appliquer les règles du monde représenté. Cette phrase a permis de combler une grande partie de l'écart. Nommer le jeu en a comblé l'essentiel.

Ce résultat est utile car il circonscrit la défaillance. Davantage de chaîne de pensée (*chain-of-thought*) n'a pas aidé de manière fiable. Un prompt intégrant explicitement la sélection du monde dans la tâche, en revanche, a fonctionné. Le modèle n'avait pas besoin d'une nouvelle base de règles ; il lui manquait un signal pour mobiliser celles qu'il détenait déjà.

L'article a également examiné le fonctionnement interne de deux modèles ouverts. Les auteurs ont constaté que l'identification du jeu et la décision de la réponse émergent à des étapes différentes. Une direction construite à partir de l'écart entre les états avec image légendée et avec image nue pouvait orienter un modèle vers des réponses propres au jeu, mais elle dégradait aussi les règles cohérentes, si bien que la précision équilibrée ne s'améliorait pas. L'intervention agissait comme une préférence générale pour la logique du jeu plutôt que comme une correction précise.

Cette distinction limite la portée des résultats. RuleCraft couvre trois jeux vidéo, l'essentiel des données provenant de Minecraft. Ses questions réduisent les scènes à des résultats vérifiables par le moteur de jeu. Un modèle qui réussit ces questions peut encore échouer dans un simulateur comportant un état caché, un long historique ou des actions qui modifient l'environnement. L'article mesure une étape entre la perception et l'action, et non une maîtrise complète du jeu.

## Les benchmarks peuvent souffler indirectement la réponse

Les benchmarks de jeu précédents indiquent souvent au modèle à quel jeu il joue. PhysGame, par exemple, évalue si les modèles vidéo repèrent des violations du bon sens physique dans 880 extraits de jeu couvrant la mécanique, la cinématique, l'optique et les matériaux. Comme il vise à détecter des anomalies, nommer et cadrer le jeu fait partie de la tâche.

RuleCraft pose une autre question. Si le prompt identifie Minecraft, il fournit précisément l'indice que le benchmark cherche à tester. L'article rapporte des écarts de 40 à 63 points sur les règles passives difficiles entre un univers nommé et une image nue. Un score élevé lorsque le jeu est nommé peut donc attester d'une connaissance sans démontrer que le modèle l'appliquera à des images brutes.

Cela a des conséquences pour les systèmes d'évaluation qui utilisent des modèles comme juges. Un système peut inspecter une vidéo générée et signaler un bloc flottant comme physiquement impossible alors même que ce comportement est normal dans le jeu ciblé. Le même type d'erreur pourrait survenir dans tout environnement dont les règles diffèrent des hypothèses par défaut du modèle : un simulateur, une interface logicielle ou un univers de fiction.

Les auteurs publient les questions, les scripts du moteur et les réponses des modèles. La distinction devient ainsi testable plutôt que théorique. Un développeur peut comparer les conditions textuelle, avec image nommée et avec image nue, puis ajouter la consigne neutre de sélection du monde afin de voir quelle part de l'écart subsiste.

Mara a renvoyé la capture d'écran avec une ligne supplémentaire : utiliser les règles du monde représenté. Cette fois, le modèle a laissé le bloc de neige à côté de la lave. Les pixels n'avaient pas changé. La phrase avait indiqué au modèle quelle réalité utiliser.

## Références

- Cao, M., Tang, H., Zhao, H., et al. (2024). *PhysGame: Uncovering Physical Commonsense Violations in Gameplay Videos*. https://arxiv.org/abs/2412.01800
- Gao, J., Chen, B., Li, R., & Zhang, Q. (2026). *Multimodal LLMs Know the Game but Assume the Real World*. https://arxiv.org/abs/2611.28745
- Vo, A., Nguyen, K.-N., Taesiri, M. R., Dang, V. T., Nguyen, A. T., & Kim, D. (2025). *Vision Language Models are Biased*. https://arxiv.org/abs/2505.23941
