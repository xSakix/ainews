+++
title = "Les modèles de pointe perdent le fil d'états mouvants en contexte long"
slug = "modeles-de-pointe-perdent-fil-etats-mouvants-contexte-long"
description = "StateBench teste si les modèles peuvent préserver un état du monde évolutif au fil de dizaines de milliers de mises à jour. Les systèmes de pointe ont cédé face aux changements interdépendants, tandis que de petits modèles récurrents et hybrides ont appris directement trois niveaux plus simples."
tags = ["research", "models"]
date = 2026-11-04T05:12:00+01:00
draft = false
+++

La scène est hypothétique. À 2 h 14, un ingénieur d'astreinte demande à un modèle de reconstituer un service à partir d'un long journal de déploiement. Le modèle indique que le service de paiement pointe toujours vers la base de données bleue. Quatre-vingt-dix pages plus tôt, pourtant, la bleue a hérité du point de terminaison de la verte ; plus loin, la verte a hérité de celui de la rouge ; puis la rouge a encore changé. L'intégralité du journal tient dans la fenêtre de contexte, et la réponse semble assurée. Elle n'en est pas moins fausse.

Cette défaillance fictive illustre la distinction au cœur de StateBench, un banc d'essai (benchmark) publié par des chercheurs de l'Allen Institute for AI. Un modèle peut parvenir à retrouver une ligne dans une longue entrée sans pour autant maintenir l'état produit par chaque mise à jour qu'elle contient. Un contexte long indique la quantité de matière qu'un système peut accepter. Il ne garantit pas que ce système sache maintenir la cohérence d'un ensemble de relations qui évolue.

## Quatre niveaux d'état évolutif

StateBench transforme cette différence en tâches contrôlées. Chaque exemple est une séquence d'affectations impliquant des variables et des valeurs. Les chercheurs génèrent une séquence canonique, la restituent sous différentes formes de surface et demandent l'état final. Comme les affectations sous-jacentes peuvent rester identiques tandis que la formulation change, le benchmark est conçu pour mesurer le calcul plutôt que la familiarité avec une tournure particulière.

La hiérarchie comporte quatre niveaux. Le plus simple, l'affectation immuable, attribue une valeur à une variable une seule fois. La réaffectation apériodique modifie la valeur détenue par une variable, mais chaque mise à jour nomme encore cette valeur directement. L'autoréférence résoluble fait dépendre une mise à jour de la valeur actuelle de la variable. L'affectation finie générale est plus difficile, car les variables peuvent recevoir des références vers d'autres variables, si bien qu'un seul changement peut se propager tout au long d'une chaîne de relations.

Ces niveaux séparent la recherche d'information du maintien d'état. Retrouver la dernière affectation directe peut suffire pour les deux premiers. Les tâches suivantes exigent que le système applique les mises à jour dans l'ordre et en conserve le résultat. Le niveau le plus difficile ressemble au journal de déploiement fictif. Savoir ce que désigne un nom peut nécessiter de résoudre ce que plusieurs autres noms désignaient au moment de changements antérieurs.

## Les modèles de pointe chutent nettement sur les séquences les plus difficiles

L'équipe de StateBench a évalué des systèmes fermés de pointe, parmi lesquels Gemini 3.8 Flash, Claude Opus 5.5, GPT-6 Sol et GPT-6 Luna. Selon l'article de recherche et le billet technique publié par Ai2, les modèles ont obtenu de bons résultats sur les tâches d'affectation immuable et de réaffectation directe. Les performances se sont dégradées à mesure que les mises à jour devenaient interdépendantes et que les séquences s'allongeaient.

Sur les exemples les plus longs d'affectation finie générale, chaque modèle de pointe testé a obtenu un score inférieur ou égal à 13 %. Cela ne prouve pas que ces systèmes oublient tout document long. Cela montre qu'au regard des exigences précises de suivi d'état de ce benchmark, accepter une longue séquence ne revient pas à en calculer l'état final de manière fiable.

Le dépôt public rend le test particulièrement vérifiable. Il inclut des générateurs, du code d'évaluation et des configurations pour des longueurs de séquence à espacement logarithmique atteignant 64 000 affectations. Les mêmes traces canoniques peuvent être restituées dans plusieurs formats. Ce point compte, car un modèle pourrait autrement exploiter un schéma de phrase récurrent plutôt qu'apprendre la règle de mise à jour.

## De petits modèles récurrents apprennent un autre comportement

Le résultat le plus surprenant provient de modèles entraînés directement sur la tâche. Les chercheurs ont entraîné des systèmes de 275 millions de paramètres sur des exemples contenant au plus 256 affectations, puis les ont testés sur des séquences allant jusqu'à 64 000 affectations, soit 250 fois la longueur d'entraînement.

De petits modèles récurrents Gated DeltaNet ainsi que des modèles hybrides combinant couches récurrentes et couches d'attention sont restés presque parfaits sur les trois premiers niveaux à la plus grande longueur testée. Des transformers comparables se sont dégradés sur les séquences plus longues. Aucune des architectures entraînées directement n'a maîtrisé l'affectation finie générale sans restriction sur toute la plage testée, même si une variante plus souple de Gated DeltaNet est restée quasi parfaite sur la tâche la plus difficile jusqu'à environ dix fois sa longueur d'entraînement.

Cela ne signifie pas que la récurrence l'emporte simplement sur l'attention. William Merrill, Jackson Petty et Ashish Sabharwal avaient déjà montré dans leur article de 2024, *The Illusion of State in State-Space Models*, que les modèles courants à espace d'états partagent d'importantes limites théoriques de suivi d'état avec les transformers. StateBench affine la question. Certains mécanismes récurrents peuvent apprendre certaines procédures de mise à jour et les étendre bien au-delà des longueurs vues lors de l'entraînement. Les transformers ordinaires n'y sont pas parvenus dans cette expérience. La forme la plus difficile reste sans solution.

L'architecture influence donc le type de calcul qu'un modèle peut apprendre, et pas seulement sa moyenne sur un benchmark ou sa limite de contexte. Un composant beaucoup plus petit, entraîné à cette fin, peut préserver un état précis de manière plus fiable qu'un modèle de langage de pointe à qui l'on demande de déduire la procédure à partir d'un prompt (instruction). Ce résultat soutient une option de conception système : conserver l'état critique dans un logiciel explicite ou un module récurrent spécialisé, et laisser un modèle de langage l'interpréter ou l'expliquer.

## Ce que le benchmark n'établit pas

StateBench est synthétique par conception. Ses affectations contrôlées rendent l'échec mesurable, mais les journaux de production, les bases de code et les dossiers contiennent des ambiguïtés, des éléments hors sujet et de nouvelles entités. Le benchmark actuel fixe le nombre de variables ; il ne teste pas un système devant créer un ensemble d'entités qui s'étend au fil de la lecture. Les chercheurs laissent également ouvertes les questions de l'emplacement des couches récurrentes dans des modèles hybrides plus vastes et de l'effet de la précision numérique sur de très longues séries de mises à jour.

La comparaison des modèles de pointe constitue un instantané de modèles, de prompts et de longueurs donnés. Un score faible n'indique pas si des outils, une mémoire externe, un autre prompt ou un entraînement supervisé suffiraient à corriger un déploiement. Réussir le benchmark ne prouverait pas non plus qu'un système sait gérer un état opérationnel réel. Le test isole un mode de défaillance assez nettement pour le rendre reproductible.

Pour les équipes qui conçoivent des agents, cet enseignement est déjà utile. Une longue fenêtre de contexte doit être traitée comme une capacité d'entrée, non comme une garantie équivalente à une base de données. Les tests devraient inclure des chaînes dans lesquelles des faits ultérieurs dépendent de changements antérieurs, et pas seulement des questions dont la réponse figure mot pour mot dans l'entrée. Lorsqu'une erreur risque de déclencher un paiement, une modification d'autorisation ou une action en production, l'état faisant foi doit rester explicite et vérifiable.

Revenons à l'ingénieur fictif à 2 h 14. Le système le plus sûr ne demande pas à un modèle unique de se souvenir de la couleur de base de données qui pointe finalement vers telle destination. Il calcule la correspondance actuelle, enregistre chaque transition et demande au modèle d'expliquer le résultat. Le bip d'astreinte peut toujours sonner, mais la réponse ne dépend plus de savoir si un contexte long contient simplement la vérité ou s'il l'a réellement tenue à jour.

## Références

- Allen Institute for AI. [StateBench repository](https://github.com/allenai/state-bench). 2026.
- Allen Institute for AI. [StateBench: Evaluating State Tracking in Long Contexts](https://huggingface.co/blog/allenai/statebench). 2026.
- Merrill, William, Jackson Petty and Ashish Sabharwal. [The Illusion of State in State-Space Models](https://arxiv.org/abs/2404.08819). 2024, revised 2025.
- Petty, Jackson, William Merrill and Ashish Sabharwal. [StateBench: Evaluating State Tracking in Long Contexts](https://arxiv.org/abs/2611.03094). 2026.
