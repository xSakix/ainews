+++
title = "Le même problème causal mis en récit fait échouer les modèles"
slug = "meme-probleme-causal-mis-en-recit-fait-echouer-modeles"
description = "Trois modèles ont résolu des règles contrefactuelles explicites avec une précision de 97,38 %, avant de chuter à 32,46 % lorsque les mêmes mécanismes et indices étaient formulés en récits. L'écart a persisté après un contrôle de longueur et une relecture humaine."
tags = ["research", "models"]
date = 2026-12-07T04:07:33+01:00
draft = false
+++

À Guangzhou, un relecteur fait défiler un récit sur un simulateur de marée. Un fracas a retenti dans un hall d'exposition ; un bateau tangue à son amarre ; quatre bandes d'enregistrement affichent rouge, vert, vert, vert. Dans la marge, le relecteur a le choix entre trois étiquettes : oui, non ou inconnu.

*Les scènes qui ouvrent et concluent cet article sont des illustrations ; les personnes qui y figurent sont inventées.*

Les règles qui relient les câbles, les capteurs et les voyants d'étalonnage du simulateur figurent toutes dans le rapport d'incident. Rien ne manque. Pourtant, le relecteur doit extraire ces règles des événements d'un récit, distinguer les conditions observées du changement hypothétique et déterminer si chaque état compatible avec les indices mène au même résultat.

C'est le principe du test proposé par CausalNarrative, une prépublication (preprint) de Bowen Deng, Jingyu Yang et Daifeng Li, de l'université Sun Yat-sen. Trois modèles de langage ont atteint une précision moyenne de 97,38 % lorsque les problèmes causaux étaient rédigés sous forme de règles explicites. Leur précision est tombée à 32,46 % lorsque les mêmes problèmes étaient formulés en récits naturels, soit un niveau proche des 33,33 % attendus d'une réponse au hasard.

## La réponse provient de tous les mondes compatibles

Le raisonnement contrefactuel consiste à déterminer ce qui se serait produit à la suite d'une intervention qui n'a pas eu lieu. Le problème diffère de la prédiction du résultat le plus probable. Une conclusion n'est définitive que lorsque les indices et le mécanisme causal écartent toute autre possibilité qui produirait une réponse différente.

Les chercheurs ont construit leur banc d'essai (benchmark) à partir de modèles causaux structurels finis. Chaque modèle comprenait dix conditions binaires cachées, un mode de fonctionnement, des états intermédiaires et un résultat cible. Des règles logiques utilisant ET, OU, XOR et NON les reliaient. Comme dix conditions binaires ne produisent que 1 024 états cachés possibles, les auteurs ont pu énumérer chaque état plutôt que de demander à un autre modèle de fournir la réponse.

Pour chaque problème, le système recense d'abord tous les états cachés qui correspondent au mode de fonctionnement observé, au résultat et aux relevés de diagnostic. Il modifie ensuite uniquement le mode de fonctionnement et recalcule ce qui en découle. La bonne réponse est oui si tous les états compatibles produisent le résultat cible, non si aucun ne le produit et inconnu si l'ensemble comporte les deux cas.

L'étiquette « inconnu » a donc un sens précis. Elle ne signifie pas que le modèle qui répond éprouve de l'incertitude. Elle indique que les indices laissent subsister au moins deux mondes compatibles aux résultats contrefactuels différents. Dans certains problèmes du benchmark, pas plus de 6,25 % des états compatibles soutiennent le résultat minoritaire. Un modèle qui choisit la majorité vraisemblable au lieu de rechercher le contre-exemple rare donne une réponse définitive là où la logique n'en autorise aucune.

Des benchmarks antérieurs avaient déjà établi des tests formels pour le raisonnement causal. CLadder générait des questions couvrant les niveaux d'association, d'intervention et de contrefactuel, et s'appuyait sur un moteur de raisonnement pour obtenir les étiquettes. CounterBench s'est concentré sur les questions contrefactuelles et a indiqué qu'une méthode de recherche guidée pouvait porter plusieurs modèles au-delà d'un prompt (instruction) ordinaire. CausalNarrative resserre encore la question : que se passe-t-il lorsque la structure formelle reste fixe, mais que le lecteur doit l'extraire d'un récit ?

## Mille problèmes devenus quatre mille textes

Les auteurs ont créé 1 000 problèmes sources présentant une répartition presque équilibrée entre les étiquettes oui, non et inconnu. Le cœur du jeu de données contient des triplets qui partagent le même mécanisme causal et le même résultat observé, mais font varier les indices de diagnostic suffisamment pour produire chacune des trois réponses. D'autres variantes suppriment un relevé nécessaire, dupliquent un relevé ou retirent le résultat factuel. Ces modifications permettent de vérifier si un modèle remarque que les indices deviennent insuffisants et s'il ignore les informations redondantes.

Chaque problème source a donné naissance à un texte de règles explicites et à trois récits, soit 4 000 textes d'évaluation principaux. Kimi, DeepSeek et GLM ont chacun généré un récit d'environ 900 mots à partir du même mécanisme, des mêmes observations et des mêmes relevés de diagnostic. La question et la réponse de référence restaient rattachées au problème source formel.

La génération en langage naturel comporte un risque : un récit peut modifier les indices par inadvertance. Deux annotateurs ont donc relu 600 récits, et un troisième a tranché les désaccords. Ils ont jugé que 553 d'entre eux, soit 92,17 %, conservaient la réponse d'origine. L'accord entre les deux premiers relecteurs atteignait 93,17 %, même si leur kappa de Cohen de 0,570 montrait que les cas restants n'étaient pas simples à classer.

L'étude ne prétend pas que chaque récit généré équivalait à son texte de règles. Trente-cinq récits relus étaient invalides et 12 incertains. À la place, elle présente les résultats à la fois pour l'ensemble complet et pour le sous-ensemble confirmé par les relecteurs humains. Sur ces 553 récits valides, la précision moyenne ne dépassait toujours pas 33,56 %.

## La longueur n'a pas expliqué l'effondrement

Kimi K3, DeepSeek V4.1 Flash et GLM-5.3 ont servi d'évaluateurs. Chaque combinaison d'évaluateur et de générateur de récits a été exécutée trois fois avec un niveau de raisonnement élevé. L'expérience principale a produit 36 000 évaluations. Un contrôle en a ajouté 9 000 autres.

Les règles explicites comptaient en moyenne environ 674 mots, contre environ 1 095 pour les récits. Un modèle pourrait simplement perdre des faits pertinents au sein d'une entrée plus longue. Des travaux antérieurs étayent cette crainte. *Lost in the Middle* a montré que les modèles exploitent souvent moins efficacement une information lorsqu'elle se situe entre le début et la fin d'un long contexte. LongPiBench a ensuite séparé la position absolue de la distance entre plusieurs faits pertinents, et constaté que cet espacement restait un problème même lorsque les modèles géraient mieux la position absolue.

CausalNarrative a traité la question de la longueur directement. Les auteurs ont allongé chaque texte de règles de manière déterministe jusqu'à une moyenne d'environ 1 089 mots, presque autant que les récits, sans en masquer la structure. La précision sur ces règles allongées est restée à 97,01 %. L'écart entre les règles longues et les récits atteignait 64,56 points de pourcentage.

Ce résultat isole mieux l'effet de la représentation que ne le ferait une comparaison entre jeux de données sans lien entre eux. Le mécanisme, les indices, la question et l'étiquette correcte restent constants. Le récit ajoute une tâche distincte avant que l'inférence causale ne commence : repérer les prémisses, relier les énoncés d'une phrase à l'autre et distinguer un fait observé avant l'intervention d'une condition qui demeure inchangée après.

## Le benchmark ne permet pas de dire où chaque modèle a échoué

Les auteurs avancent plusieurs pistes d'échec. Un modèle pourrait négliger un relevé de diagnostic, ce qui élargit l'ensemble des états compatibles et peut transformer une réponse définitive en « inconnu ». Il pourrait traiter une condition cachée vraisemblable comme un fait observé, écarter le contre-exemple rare et répondre oui ou non sans justification. Il peut aussi reporter un résultat factuel au-delà du changement de mode hypothétique au lieu de recalculer les états en aval.

Les scores agrégés ne permettent pas de distinguer ces erreurs. Cela nécessite d'analyser les prédictions au sein des triplets et à travers les variantes d'indices. L'étude utilise également un seul squelette de dépendances, des mécanismes booléens et des récits portant sur le fonctionnement d'équipements. Elle évalue trois familles de modèles dont les noms et versions datent de fin 2026, mais elle ne teste ni l'ensemble des systèmes de pointe ni une autre langue.

La relecture humaine laisse une autre limite. Elle a porté sur un échantillon de 600 récits sur 3 000 et confirmé la préservation de la réponse dans plus de neuf cas sur dix. Des récits invalides subsistent, et le kappa modéré indique que déterminer si un texte en prose conserve une réponse formelle exige lui-même du discernement. Le résultat proche du hasard sur le sous-ensemble confirmé empêche d'expliquer l'ensemble de l'écart par ces récits défectueux, mais il ne transforme pas le benchmark en conversation humaine naturelle.

La mise en garde plus large porte sur la signification d'un score de benchmark. Un modèle peut effectuer une opération contrefactuelle lorsque les prémisses arrivent sous forme de liste, et échouer lorsqu'elles sont disséminées au fil des événements. Une précision élevée sur des mécanismes explicites mesure la seconde moitié de la tâche. Or de nombreux usages réels commencent par la première : transformer des rapports, des témoignages, des journaux d'activité ou des dossiers en la structure dont dépend le raisonnement.

Le relecteur marque le récit comme valide et passe à la ligne suivante. Dans le fichier voisin, le même mécanisme tient dans une courte liste de règles que trois modèles résolvent presque à chaque fois. Sur cette page, il traverse encore un hall d'exposition, dispersé entre le fracas, le bateau et quatre bandes colorées.

## Références

- Chen, Y., Singh, V. K., Ma, J., et al. (2026). *CounterBench: Evaluating and Improving Counterfactual Reasoning in Large Language Models*. https://arxiv.org/abs/2502.11008
- Deng, B., Yang, J., & Li, D. (2026). *CausalNarrative: Benchmarking Counterfactual Reasoning in Large Language Models with Corresponding Rules and Narratives*. https://arxiv.org/abs/2612.07472
- Jin, Z., Chen, Y., Leeb, F., et al. (2023). *CLadder: Assessing Causal Reasoning in Language Models*. https://arxiv.org/abs/2312.04350
- Liu, N. F., Lin, K., Hewitt, J., et al. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. https://doi.org/10.1162/tacl_a_00638
- Tian, R., Li, Y., Fu, Y., et al. (2025). *Distance between Relevant Information Pieces Causes Bias in Long-Context LLMs*. https://aclanthology.org/2025.findings-acl.28/
