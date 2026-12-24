+++
title = "Pourquoi un identificateur d'oiseaux a pris un chien pour une chouette"
slug = "pourquoi-identificateur-oiseaux-a-pris-chien-pour-chouette"
description = "Le petit modèle de WingDex a légèrement devancé son modèle enseignant sur des photographies d'oiseaux. Douze photos de chiens ont révélé un autre choix, et le développeur a documenté les erreurs qu'il était prêt à accepter."
tags = ["research", "projects"]
date = 2026-12-20T03:57:43+01:00
draft = false
+++

Une photographie plus nette aurait dû aider. Le premier cliché était flou, et WingDex avait identifié le chien comme une chouette effraie d'Amérique avec un score affiché de 82 %. Sur un cliché plus net, de face, du même chien, le score est tombé à 34 %. La chouette a conservé la première place. Elle restait le seul animal que l'application présentait au testeur.

Les deux images figurent dans un rapport de bogue de septembre concernant l'application d'identification d'oiseaux de John Lian. En décembre, Lian a publié le récit de la conception de son classificateur embarqué sur l'appareil. Son petit modèle a battu de justesse un modèle enseignant beaucoup plus grand lors de sa comparaison sur la collection NABirds de Cornell. Le rapport de bogue consigne un échec que le test de Cornell n'avait aucune raison de détecter. Tous ceux qui ont constitué cette collection avaient déjà pris la première décision à la place de l'ordinateur : la photographie contenait un oiseau.

## Ce que demande le test sur les oiseaux

Cornell décrit NABirds comme une collection d'environ 48 000 photographies de terrain annotées. Une même espèce peut comporter plusieurs catégories visuelles. Les mâles, les femelles et les juvéniles d'une même espèce peuvent être suffisamment différents pour justifier des annotations distinctes. C'est un test difficile et utile. Un système qui le réussit a appris à reconnaître des différences pertinentes entre des animaux qu'un photographe occasionnel aurait même du mal à distinguer.

Lian a rendu la tâche plus ardue d'une manière particulière. Bien que son évaluation ait porté sur 401 espèces d'Amérique du Nord, il a laissé les deux modèles choisir parmi 11 167 noms issus d'une liste mondiale. Restreindre le choix aux espèces nord-américaines du test aurait fourni aux modèles une information dont l'application ne disposerait pas en usage normal. Sur cette liste élargie, WingCLIP-0.3 a placé le bon oiseau en première position dans 86,8 % des cas. BioCLIP-2 a obtenu 86,3 %. Aucun de ces deux résultats n'évalue l'API payante d'origine que Lian souhaitait remplacer.

Allonger une liste de choix est une manière de rendre une question plus difficile. Permettre de rejeter l'ensemble de la liste en est une autre. Même en ajoutant dix mille noms d'oiseaux, les deux photographies du chien posent toujours exactement le même problème. Il y aura toujours un oiseau en tête du classement. Un classement indique à l'application quelle étiquette s'approche le plus. Il ne peut pas, à lui seul, dire à la personne qui tient le téléphone si l'une de ces étiquettes convient véritablement à la photographie.

## Un modèle plus petit pour une tâche plus restreinte

Le modèle enseignant, BioCLIP-2, représente de nombreuses formes de vie. Lian avait besoin d'un modèle élève capable de fonctionner sur un téléphone et de bien accomplir une seule partie de cette tâche. La distillation de connaissances fournit à un modèle plus petit des exemples de ce que produit un modèle plus grand. Des travaux antérieurs sur cette méthode ont montré qu'un écart important de taille entre les modèles peut rendre le transfert difficile. Les chercheurs ont testé un modèle intermédiaire, un assistant suffisamment grand pour apprendre de l'enseignant et suffisamment petit pour qu'un élève encore plus réduit puisse l'imiter.

WingDex a également utilisé un élève intermédiaire, auquel il a fourni autre chose en plus des réponses de l'enseignant : des photos d'oiseaux étiquetées. L'élève final comptait 38,7 millions de paramètres contre 304 millions pour l'enseignant. La comparaison chiffrée ressemble à un verdict sur le meilleur modèle, jusqu'à ce que l'on se souvienne de ce qui a disparu de l'examen. Un naturaliste qui cherche à identifier un poisson ou une plante ne peut pas tirer grand-chose d'une avance d'un demi-point obtenue par un spécialiste des oiseaux.

Un autre choix importe pour quiconque tente d'interpréter ce score. Les photographes prennent souvent plusieurs clichés d'une même observation. Si l'un se retrouve dans l'ensemble d'entraînement et son voisin quasi identique dans l'ensemble de validation, un modèle peut donner l'impression de reconnaître un nouvel animal alors qu'il reconnaît simplement une image familière. Lian a conservé ensemble toutes les photos d'une même observation lorsqu'il a réparti ses images issues d'iNaturalist. Pour la comparaison finale publiée, il a utilisé les photographies constituées séparément par Cornell. Ces précautions protègent contre une version trop facile de la question sur les oiseaux. Elles laissent ouverte la question du chien.

## Douze photographies hors du test

Le testeur a soumis douze photos de chiens à la version bêta de l'application. Celle-ci en a rejeté quatre et a renvoyé des oiseaux pour huit d'entre elles. Les huit réponses erronées étaient toutes des chouettes ou des hiboux, répartis sur quatre espèces. Certains scores étaient suffisamment bas pour que l'interface les affiche en rouge. Cet avertissement modifiait la couleur de la réponse sans changer ce que l'utilisateur voyait dans la liste des résultats. Le rapport demandait s'il fallait même afficher un unique candidat peu convaincant. Douze photos ne permettent pas d'estimer un taux d'erreur sur l'ensemble des galeries photo des utilisateurs, mais elles rendent cette question de produit concrète.

Lian explique avoir entraîné un petit classificateur supplémentaire pour reconnaître les images qui ne contiennent pas d'oiseau. Celui-ci s'appuie sur des représentations d'images que l'application calcule déjà. Le choix restant consiste à fixer le seuil. Une règle plus stricte épargnerait à davantage de propriétaires de chiens une identification surprenante, mais écarterait aussi un véritable oiseau photographié sous un mauvais angle. Ces erreurs n'ont pas le même coût selon les personnes. Quelqu'un qui passe en revue des centaines d'observations peut préférer corriger un chien de temps à autre plutôt que de perdre la seule photographie d'une espèce aperçue ce jour-là.

Le développeur a répondu au testeur le 13 septembre. Il avait réglé le filtre pour laisser passer environ un cinquième des images sans oiseau tout en rejetant moins d'un demi-pourcent des photographies légitimes d'oiseaux. Il ne prévoyait pas de le modifier à ce moment-là. Ces chiffres décrivent le point de fonctionnement qu'il visait, et non une garantie pour chaque race de chien. Le ticket est fermé. Y sont jointes les deux versions du même animal : floue, 82 % ; nette, 34 % ; une chouette effraie d'Amérique dans les deux cas.

## Sources

- https://github.com/jlian/wingdex/issues/387
- https://johnlian.net/posts/wingdex/
- https://dl.allaboutbirds.org/nabirds
- https://arxiv.org/abs/1902.03393
- https://github.com/inaturalist/inaturalist-open-data
