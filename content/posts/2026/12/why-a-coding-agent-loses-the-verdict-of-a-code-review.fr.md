+++
title = "Pourquoi un agent de programmation perd le verdict d’une revue de code"
slug = "pourquoi-un-agent-perd-le-verdict-d-une-revue-de-code"
description = "Un banc d’essai consacré à la mémoire distingue deux raisons pour lesquelles un agent de programmation peut passer à côté d’une réponse. Dans un cas, le problème survient avant même que le modèle chargé de classer les résultats ait pu examiner les éléments pertinents."
tags = ["agents", "research", "tools"]
date = 2026-12-10T06:24:48+01:00
draft = false
+++

Le message 341 contient le verdict d’une revue de code. Un test censé vérifier une mise à jour en continu avait créé un appel dont le résultat était déjà complet. La personne chargée de la revue a indiqué les lignes du test concernées et consigné la version du code examinée. Quelques semaines plus tard, on se souviendra peut-être de la fonctionnalité : la demande de fusion 108 avait rendu les traces de raisonnement cliquables. Aucun de ces mots qui permettent de l’identifier ne figure dans le message qui explique le défaut.

David Corvoysier a choisi cet échange pour illustrer un problème de mémoire des agents de programmation. Seize appels d’outils et résultats séparent les mots qui identifient la tâche du constat formulé lors de la revue. Une archive peut conserver chaque octet de la session et donner pourtant la nette impression que la réponse s’est perdue. Le développeur pose une question sur une fonctionnalité. Les mots qui aideraient un moteur de recherche à trouver la réponse décrivent un dispositif de test.

## Une question que l’on pourrait vraiment poser

Corvoysier a conçu recall-eval autour de cet écart entre ce dont une personne se souvient et ce que la machine a enregistré. Les questions portent sur une décision, une enquête ou un verdict. Un contributeur qui cherche à retrouver une décision passée a peu de chances de se rappeler la phrase exacte qui l’annonçait. Celui qui se souvient de cette phrase n’a sans doute guère besoin d’un outil de mémoire.

Les questions nomment le sujet sans dévoiler la réponse. Des règles limitent les formulations que la question peut avoir en commun avec le passage recherché. Un résultat est jugé correct s’il renvoie au message d’origine ou à un passage ultérieur qui reprend le constat. Un message de commit qui restitue fidèlement le verdict peut donc rapporter autant de points que la revue elle-même. Cette souplesse tient utilement compte des pratiques du développement logiciel. La trace d’une décision la plus facile à retrouver est souvent celle qu’on a rédigée après coup.

Le jeu de données comprend 676 questions réparties en six séries. Quatre proviennent de véritables sessions de programmation. Deux séries témoins reprennent les mêmes conversations sur la programmation en anglais et en chinois, sans appels d’outils. Conserver les mêmes échanges dans les deux langues donne un point de repère utile pour la comparaison. Un outil peut très bien se débrouiller dans les discussions sur la programmation et peiner à exploiter les traces que laisse le travail de programmation lui-même.

## Où disparaît la réponse

La méthode de référence repose sur un partage des tâches classique. Une recherche par mots-clés sélectionne trente messages. Un second modèle lit cette présélection, estime la pertinence de chaque message au regard de la question et renvoie les huit meilleurs. Face à un résultat décevant, un développeur pourrait à juste titre envisager un second modèle plus performant. Cette solution peut aider si la réponse s’est classée neuvième. Elle n’a aucune chance de réussir si la première recherche a écarté la réponse des trente messages retenus.

Les séries témoins rendent cette distinction visible. Sur ShareGPT, le système de recherche et de reclassement a placé une réponse dans les huit premiers résultats pour 96 % des questions. Dans les séries tirées de sessions de programmation, la présélection ne contenait aucune réponse pour 19 à 33 % des questions. Deux systèmes peuvent afficher le même score final décevant et exiger des corrections entièrement différentes. Améliorer le classement corrige un type d’échec. Redéfinir les passages qui constituent une unité de recherche en corrige un autre.

L’autre outil testé par Corvoysier, funes, indexe les sessions en local et renvoie les passages avec leur provenance. Il peut joindre à chaque résultat les échanges voisins. Quand le résultat d’un outil emploie un vocabulaire différent de celui de l’instruction qui l’a suscité, retrouver une partie de l’échange qui les réunit peut rétablir le lien. Dans les comparaisons publiées, l’ajout des échanges voisins a fait gagner de 15 à 30 points de pourcentage sur les traces de programmation et tout au plus un point sur les conversations ordinaires. Cet écart plaide davantage pour la conservation des échanges dans leur ensemble que ne le ferait la place de l’outil au classement général.

## Le prix d’une réponse plus longue

Un résultat peut contenir plusieurs messages, ce qui soulève un deuxième problème de mesure. Si le seul objectif était de faire figurer la réponse quelque part, un outil pourrait renvoyer une session entière. Malgré un score de recherche parfait, l’agent suivant se retrouverait avec la tâche initiale : repérer la phrase utile. La session occuperait aussi l’espace dont l’agent a besoin pour lire les fichiers actuels, suivre de nouvelles instructions et expliquer sa décision.

L’outil d’évaluation indique donc la taille de la réponse en regard du nombre de questions résolues. Lors d’un essai public, funes a retrouvé le passage pertinent parmi huit résultats pour 87 questions sur cent, mais seules 38 recherches l’ont placé en tête. La longueur médiane des réponses était de 15 656 caractères. Pour un développeur qui choisit quelle part de l’historique transmettre à un agent, ces trois chiffres décrivent des expériences différentes. Il est utile de retrouver la preuve quelque part dans un dossier volumineux. Placer d’emblée le passage décisif en tête épargne une nouvelle recherche au lecteur.

Corvoysier a réglé funes sur ces questions. Ses scores de 82 à 92 % sur les séries de programmation témoignent donc de ce que cette architecture peut retrouver sur des données familières. Une équipe qui envisage de l’utiliser pour un dépôt privé tirerait un autre enseignement en réservant de vraies questions pour le test avant de régler l’outil. Une compilation en échec, un choix de conception rejeté et une dérogation accordée laissent des traces différentes, même dans les archives d’une seule équipe.

Dans la revue de la demande de fusion 108, un résultat de recherche qui se contente de nommer la fonctionnalité peut orienter un développeur vers la bonne partie de l’archive. L’information dont il a réellement besoin est plus courte et plus précise : le test avait fourni un résultat définitif pour un appel censé être encore en cours. Cette phrase indique à la personne qui prend le relais ce qu’il faut modifier. Un test de mémoire permet désormais de mesurer la distance qui la sépare du nom de la fonctionnalité.

## Références

- Corvoysier, D. (2026). *Can Your Agent’s Memory Find the Answer?* https://huggingface.co/blog/recall-eval
- Corvoysier, D. (2026). *Funes recall evaluation results*. https://huggingface.co/datasets/dacorvo/funes-recall-eval
- Hugging Face (2026). *Funes*. https://github.com/huggingface/funes
- Hugging Face (2026). *Recall-eval*. https://huggingface.co/datasets/huggingface/recall-eval
