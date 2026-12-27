+++
title = "Le modèle a retenu la Russie et répondu pour la mauvaise personne"
slug = "modele-a-retenu-la-russie-repondu-pour-la-mauvaise-personne"
description = "La modification du pays d'une personne a conduit neuf modèles de langage sur dix à attribuer la nouvelle capitale à une autre personne dont l'ancien pays n'avait pas changé. L'étude relie cette erreur à un circuit de routage parcimonieux : le second souvenir restait intact, mais le modèle puisait dans le premier."
tags = ["research", "models"]
date = 2026-12-08T04:10:51+01:00
draft = false
+++

Un doctorant écrit deux prénoms sur un tableau blanc et trace une flèche reliant chacun d'eux à la Russie. Le modèle répond Moscou pour l'une comme pour l'autre. Le chercheur efface la flèche d'Amanda, la réoriente vers la France dans le réseau et laisse intacte la ligne d'Ivy. Interrogé sur Ivy, le modèle répond Paris.

*Les scènes qui ouvrent et concluent cet article sont des illustrations ; les personnes qui y figurent sont inventées.*

La modification portait sur Amanda. Dans le réseau, le pays d'Ivy restait la Russie. Pourtant, neuf modèles à poids ouverts sur dix ont répondu pour la mauvaise personne, selon une prépublication (preprint) de YuJie Huang, WenWu He et Zhuo-Xu Cui. Leurs expériences révèlent une défaillance invisible aux tests de précision ordinaires : lorsque deux entités partagent une même réponse, un modèle peut acheminer les deux questions par la même source et sembler exact jusqu'à ce qu'un fait change.

## Des réponses justes masquaient la source partagée

Les chercheurs ont testé dix modèles affinés pour suivre des instructions issus des familles Qwen3, Gemma3, Qwen2.5 et hybride Qwen3.5, comptant de 4 milliards à 32 milliards de paramètres. Leurs prompts (instructions) les plus simples présentaient deux personnes associées au même pays, suivies d'une question sur la capitale de l'une d'elles.

Avant toute modification, Moscou est exact aussi bien pour Amanda que pour Ivy. Un évaluateur observe le bon mot, mais ne peut pas savoir quelle phrase l'a fourni. Le modèle peut conserver deux associations indépendantes, ou traiter la valeur répétée comme une source unique vers laquelle il fait pointer les deux personnes.

L'équipe a mis au jour ce choix caché en remplaçant la représentation interne du pays de la première personne uniquement. Sur un jeu de test réservé, l'intervention a provoqué 1 153 contaminations d'une personne à l'autre. Neuf modèles ont renvoyé la nouvelle capitale de la première personne pour la seconde, pourtant inchangée. Dans 99,1 % de ces erreurs, la personne modifiée apparaissait en premier dans le prompt.

L'effet d'ordre était déterminant. Il suggérait que le modèle ne se contentait pas de diffuser une nouvelle valeur à travers des activations voisines. Un mécanisme lors de la passe avant initiale avait marqué la seconde personne comme partageant la source de la première.

## Le souvenir a survécu tandis que la récupération se déplaçait

Les auteurs appellent ce mécanisme *Shared-Source Pointer Retrieval* (récupération par pointeur vers une source partagée). Il comporte deux étapes, distinctes au sein du réseau.

Des têtes d'attention précoces comparent les deux énoncés alors que tous deux portent encore le même pays. Elles inscrivent un indice de source partagée sur la seconde personne. Après la modification, un autre ensemble de têtes d'attention tardives lit cet indice lorsque le modèle parvient à la question. Ces têtes orientent alors la requête vers la valeur de la première phrase.

L'étape tardive est parcimonieuse. Selon le modèle, de huit à 20 têtes d'attention softmax portaient l'essentiel de l'effet. Ensemble, elles opéraient dans un sous-espace positionnel en trois dimensions représentant les emplacements des phrases. Inverser le sens du guidage a fait davantage que réparer le test : cela a échangé les réponses de pays distincts dans jusqu'à 99,5 % des paires.

La preuve la plus solide est venue du souvenir inchangé. Une sonde couche par couche a montré que la représentation propre du pays d'Ivy restait la Russie jusqu'à la dernière couche dans 97,8 % des cas de contamination. Le modèle n'avait pas effacé le fait. Il avait sélectionné la mauvaise source au moment de produire la réponse.

Cette distinction sépare le stockage de l'utilisation. Un modèle peut contenir l'information nécessaire et néanmoins échouer parce que son chemin de récupération pointe ailleurs. Un test fondé uniquement sur la sortie ne peut pas déterminer quel maillon a cédé.

## Deux interventions dissocient le circuit

Les chercheurs ont testé séparément les étapes précoce et tardive. Bloquer les têtes de pointage précoces avant la modification a empêché 1 111 des 1 153 contaminations sur le jeu de test réservé, soit un taux de correction de 96,4 %. Bloquer un chemin comparable uniquement à l'étape tardive en a réparé 18,3 %.

Ils ont ensuite orienté la requête finale à l'aide de quatre vecteurs fixes dans l'espace tridimensionnel des positions de phrases. Cette intervention a réparé jusqu'à 100 % des erreurs synthétiques. Les mêmes vecteurs pouvaient délibérément rediriger une réponse vers l'autre phrase, fournissant une preuve causale que le sous-espace contrôlait la sélection de la source plutôt que de simplement lui être corrélé.

Le protocole expérimental a séparé la découverte du circuit de son évaluation. Un groupe de calibration a fixé le formatage et la couche où les faits étaient inscrits. Un groupe de développement a sélectionné les têtes et ajusté l'espace positionnel. Les chercheurs ont figé ces choix avant d'évaluer un ensemble équilibré de 400 paires comprenant 800 noms absents des groupes précédents.

Les deux étapes se sont également dissociées selon les méthodes d'édition. Les méthodes de modification des poids telles que ROME, MEMIT et AlphaEdit ont préservé la géométrie à deux phrases, de sorte que le guidage tardif est resté efficace. Une édition en contexte à trois exemples a inséré une troisième phrase et décalé les positions ; les vecteurs tardifs fixes n'ont alors réparé que 7,2 % des erreurs, tandis que l'intervention précoce, indépendante de la position, devenait la plus efficace.

## L'erreur traverse les méthodes d'édition

ROME a établi qu'une association factuelle dans un modèle Transformer pouvait être modifiée par une mise à jour de rang un appliquée à un module *feed-forward* d'une couche intermédiaire. MEMIT a étendu cette approche à des milliers d'associations. AlphaEdit a ensuite contraint les mises à jour dans un espace nul destiné à préserver les connaissances sans lien.

La nouvelle étude ne montre pas que ces méthodes ont simplement détruit le fait voisin. Elle met en évidence une autre défaillance : la représentation du voisin peut survivre tandis que le contexte achemine la récupération par l'entité modifiée. Le circuit figé s'est transféré à travers ROME, MEMIT, AlphaEdit, l'addition contrastive d'activations, l'édition de connaissances en contexte et de simples mises à jour en langage naturel.

Les auteurs ont également testé des personnes réelles issues d'éditions de nationalité du jeu CounterFact. Les binômes partageant le même pays présentaient rarement de contamination lorsqu'ils étaient isolés. Lorsque les deux personnes étaient mentionnées ensemble sans répéter le nom de leur pays, la contamination grimpait entre 31,5 % et 34,5 %, soit plus du double du taux observé pour les paires de pays différents. Le guidage tardif a réduit ces erreurs de 37,1 % à 52,7 % sur 1 755 éditions sans provoquer de pertes sur la source.

Le périmètre reste étroit. L'article étudie des prompts pays-capitale, des paires de nationalités et des modèles ne dépassant pas 32 milliards de paramètres. Ses vecteurs de guidage fixes dépendent d'une géométrie de phrases courtes et doivent être réindexés dès que cette géométrie change. Le dialogue multi-relations, les modèles plus grands et la génération ouverte restent à tester.

## Une mauvaise réponse peut coexister avec le bon fait

L'édition de connaissances est souvent jugée selon son efficacité, sa généralisation et sa spécificité. La réponse modifiée doit changer, le changement doit résister à la paraphrase et les réponses sans lien doivent rester inchangées. La récupération à source partagée pose une autre question : lorsque deux faits concordent, le modèle garde-t-il trace de l'entité à laquelle chacun appartient ?

La réponse de l'article est dérangeante, car le comportement initial paraît parfait. Avant l'intervention, tous les chemins mènent à Moscou. L'erreur ne devient visible qu'une fois que les deux sources cessent de concorder.

De retour au tableau blanc, le chercheur trace une petite croix sur le pointeur partagé. La flèche modifiée d'Amanda aboutit toujours à la France. La ligne d'Ivy aboutit toujours à la Russie. Le modèle répond désormais Paris pour l'une et Moscou pour l'autre.

## Références

- Fang, J., Jiang, H., Wang, K., et al. (2024). *AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models*. https://arxiv.org/abs/2410.02355
- Huang, Y., He, W., & Cui, Z. (2026). *Right Fact, Wrong Person: Tracing Shared-Source Retrieval Across Model Scales and Architectures*. https://arxiv.org/abs/2612.01038
- Meng, K., Andonian, A., Belinkov, Y., & Bau, D. (2022). *Locating and Editing Factual Associations in GPT*. https://arxiv.org/abs/2202.05262
- Meng, K., Sen Sharma, A., Andonian, A., et al. (2023). *Mass-Editing Memory in a Transformer*. https://arxiv.org/abs/2210.07229
