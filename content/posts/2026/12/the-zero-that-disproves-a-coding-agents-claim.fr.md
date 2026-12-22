+++
title = "Le zéro qui réfute l’affirmation d’un agent de programmation"
slug = "le-zero-qui-refute-l-affirmation-d-un-agent-de-programmation"
description = "Un outil baptisé formal demande à un agent de programmation de préciser ce que son programme doit faire. Deux exemples simples montrent comment distinguer une affirmation fausse d’une tentative infructueuse de démontrer une affirmation vraie."
tags = ["agents", "tools", "projects"]
date = 2026-12-17T04:13:35+01:00
draft = false
+++

Dans l’exemple du projet, la réponse est zéro. Un agent de programmation reçoit une fonction qui double un entier naturel, accompagnée de l’affirmation que le résultat est toujours impair. L’outil renvoie la valeur d’entrée qui réfute cette affirmation. Le double de zéro vaut zéro. Si on le divise par deux, le reste vaut encore zéro, alors que la propriété proposée exige qu’il soit égal à un.

Un développeur peut trancher sans lire une ligne du raisonnement de l’agent. La valeur d’entrée, le calcul et le résultat attendu tiennent sur un écran. À première vue, un deuxième exemple du même projet ressemble beaucoup au premier. Là encore, l’outil signale un problème dans une démonstration. Cette fois, modifier l’énoncé serait une erreur.

## Quand l’énoncé résiste à l’échec de la démonstration

Le projet open source s’appelle formal. Il permet à un agent de programmation de décrire une fonction et le comportement attendu en Lean, un langage dans lequel un ordinateur peut vérifier des démonstrations mathématiques. Le deuxième exemple concerne une structure circulaire où un indice qui dépasse la fin revient au début. Si la taille de l’anneau est strictement positive, l’indice ainsi recalculé doit toujours être compris entre zéro et la taille de l’anneau, borne supérieure exclue. Une implémentation qui renverrait la taille elle-même risquerait de pointer une case au-delà du dernier élément.

La première démonstration demande au mécanisme de calcul arithmétique automatique de Lean d’établir les deux bornes d’un seul coup. La réponse consignée par le projet signale un échec à la quatrième ligne. La différence avec l’exemple du double est décisive. La procédure arithmétique décrit des contraintes sous lesquelles un reste négatif serait envisageable. Elle n’a trouvé aucun couple concret formé d’un indice et d’une taille d’anneau strictement positive qui donne un tel reste.

La démonstration suivante conserve l’énoncé mot pour mot. Elle s’appuie sur deux résultats de la bibliothèque de Lean concernant cette opération précise de calcul du reste. L’un établit que le résultat est supérieur ou égal à zéro lorsque le diviseur est strictement positif. L’autre établit qu’il est inférieur au diviseur. Réunis, ces résultats donnent exactement les deux bornes nécessaires au programme. Le compte rendu indique désormais que la propriété relative à l’intervalle est vérifiée.

## Qui apporte les éléments de preuve

L’outil formal lui-même ne nécessite ni modèle de langage ni clé d’API. L’agent qui travaille sur le logiciel choisit une propriété et écrit une version mathématique de la fonction. L’outil peut alors chercher des valeurs qui contredisent la propriété, essayer des procédures de démonstration ou chercher dans une bibliothèque des résultats utiles. Une valeur d’entrée précise qui met la fonction en défaut peut épargner à l’agent une longue et vaine tentative de démontrer un énoncé faux.

La recherche d’un contre-exemple passe par Plausible, un framework de test de propriétés pour Lean. Sa documentation donne un exemple simple. L’affirmation à tester est que deux tableaux de même longueur sont égaux. Plausible renvoie deux tableaux d’un élément chacun. L’un contient zéro, l’autre un. Leur longueur est identique, leur contenu diffère et il suffit de les examiner pour constater l’échec sans avoir à savoir comment les exemples ont été produits. Si la recherche ne donne aucune paire de ce genre, il reste du travail pour établir une affirmation universelle.

Lorsque l’agent réussit sa démonstration, formal présente d’autres éléments à la personne chargée de la revue. Lean vérifie la preuve. Un second processus Lean lit séparément la spécification et vérifie les déclarations sans exécuter le code de l’auteur de la démonstration. L’outil soumet ensuite le résultat exporté à con-ron, un noyau de vérification écrit indépendamment en Rust. S’en tenir à répéter la vérification dans un autre processus Lean laisserait les deux contrôles tributaires de la même implémentation du noyau.

## Ce qui reste à vérifier après la démonstration

Le vérificateur peut accomplir tout ce travail fidèlement même si la spécification omet un élément essentiel. Dans l’exemple de l’anneau, la condition de taille strictement positive permet d’appliquer les deux résultats de la bibliothèque. Elle exclut aussi l’anneau vide du champ de l’énoncé. Si le code appelant peut transmettre une taille nulle, la personne chargée de la revue doit encore savoir ce que fait alors le programme réel.

Le passage à une formulation mathématique peut modifier le traitement d’un cas limite. Lean définit des valeurs pour la division par zéro et pour le reste d’une telle division. La soustraction des entiers naturels s’arrête à zéro. Le langage source pourrait, selon le cas, lever une exception ou produire un résultat négatif. L’outil formal signale certaines de ces différences, notamment l’absence de contrôle d’un diviseur potentiellement nul. Il peut aussi modifier délibérément une fonction mathématique et chercher de nouveau une entrée qui la mette en défaut. Si la propriété reste vraie pour une version dont le comportement diffère, l’auteur a peut-être défini trop peu d’exigences.

Dans les deux exemples de départ, les éléments qui restent à l’écran diffèrent. Pour l’anneau, la personne chargée de la revue peut lire l’hypothèse de taille strictement positive et les deux résultats qui établissent les bornes. Pour le double, elle peut mettre le doigt sur la seule valeur qui tranche la question. Aucun effort consacré à une nouvelle démonstration ne rendra impair le double de zéro.

## Références

- Lean community. *Plausible: a property testing framework for Lean 4*. https://github.com/leanprover-community/plausible
- Lean Language Reference. *Elaboration and Compilation*. https://lean-lang.org/doc/reference/latest/Elaboration-and-Compilation/
- Yamafaktory. *formal: Lean 4 specs for any code*. https://github.com/yamafaktory/formal
