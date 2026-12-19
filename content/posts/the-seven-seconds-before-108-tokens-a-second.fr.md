+++
title = "Sept secondes d’attente avant les 108 tokens par seconde"
slug = "sept-secondes-d-attente-avant-les-108-tokens-par-seconde"
description = "Un développeur a fait tourner le modèle à 95 milliards de paramètres de Mistral sur une seule RTX 3090. Les relevés du banc d’essai montrent pourquoi le délai avant le premier mot donne une impression différente de la vitesse de génération des 128 tokens suivants."
tags = ["models", "projects"]
date = 2026-12-19T04:05:13+01:00
draft = false
+++

Dans le test qui a fait la une de Hacker News, l’ordinateur devait lire un passage avant de pouvoir écrire un mot. Le texte avait été répété jusqu’à atteindre 4 096 tokens (jetons). La machine était un ordinateur de bureau sous Windows, équipé d’une seule RTX 3090. Son concepteur, qui publie sous le pseudonyme V3sr, a annoncé un débit de 107,92 tokens par seconde pour la réponse. Le temps de lecture de la question était exclu de la mesure.

Le tableau des résultats du banc d’essai (benchmark) du projet précise cette exclusion. Un deuxième chiffre figure plus bas sur la même page. Dans la première version, la configuration la plus rapide en génération lisait les entrées à 576 tokens par seconde. En divisant la longueur du passage par ce débit, on obtient un temps de lecture d’un peu plus de sept secondes. Au rythme annoncé, il faudrait ensuite environ 1,2 seconde pour générer 128 tokens. Ces calculs illustrent les deux temps d’attente. Aucune exécution complète n’a été chronométrée indépendamment pour les obtenir.

## Où sont stockés les autres poids

Mistral 5 Nano compte 95 milliards de paramètres. La version utilisée pour une bonne partie des tests occupe 49,72 Gio. La carte graphique dispose de 24 Go de mémoire. À lire ces chiffres, on pourrait légitimement se demander si le développeur n’a pas oublié une deuxième carte graphique dans la liste du matériel. Ce qui rend l’expérience possible se trouve de l’autre côté du connecteur. La machine dispose de 64 Go de mémoire centrale ordinaire, dont environ 44,6 Gio accueillent les poids des experts du modèle.

Un modèle à mélange d’experts choisit les experts à mobiliser lorsqu’il traite un token. L’ensemble doit rester disponible quelque part. Seuls les experts sélectionnés doivent participer à un calcul donné. Le projet réserve un cache sur le GPU et laisse le reste dans la mémoire centrale, où il peut aller le chercher. Au-delà de la quantité totale de mémoire graphique, une question plus immédiate se pose. Les bons poids seront-ils sur la carte au moment où le calcul en aura besoin ?

Le routeur sait quels experts il a sélectionnés avant qu’une autre partie du calcul ne soit terminée. Le correctif profite de cet intervalle pour lancer un transfert par PCIe. Dans la comparaison du développeur, le taux de succès du cache est resté de 85,24 % dans les deux cas. Avec le préchargement, le débit de génération est passé de 62,95 à 69,64 tokens par seconde. Le gain est instructif précisément parce que le cache ne visait pas plus juste. La machine a pu passer une plus grande partie du temps d’attente à faire autre chose.

## Trois débits pour trois usages

Le chiffre mis en avant est la médiane de trois générations courtes. Le projet annonce aussi 158,34 tokens par seconde pour une modification de code avec un cache déjà alimenté et 209,08 avec huit requêtes simultanées. Ces trois mesures répondent à trois questions différentes. Un programmeur qui modifie du code familier peut tirer parti des séquences répétées et d’un cache déjà rempli. Pour qui dessert huit personnes, c’est la quantité totale de travail que la machine peut fournir qui compte. Le dernier chiffre additionne les sorties des huit utilisateurs avant de diviser le total par le temps écoulé.

Même sur le même ordinateur, il suffit de changer de document pour modifier le résultat. Avec un contexte de 32 000 tokens, le correctif le plus récent a porté le débit de génération de 67,63 à 79,33 tokens par seconde. Le gain le plus important concerne la lecture. Selon les longueurs testées, le traitement du prompt (instruction) a été 3,6 à 4,2 fois plus rapide. Un développeur qui colle un long fichier pour obtenir une réponse courte remarquera peut-être davantage cette amélioration qu’un gain de dix tokens par seconde une fois que la réponse commence à défiler.

Certains raccourcis ont un coût. Un modèle auxiliaire peut proposer plusieurs tokens que le modèle cible vérifie. En cas de rejet d’une proposition, le programme doit rétablir l’état correspondant au début de la séquence déjà accepté. Le projet restaure cet état sur place. Les relevés documentent aussi des modifications qui n’ont pas porté leurs fruits. À 32K, une configuration du modèle auxiliaire a ramené le taux d’acceptation de 69,48 % à 58,55 %. Même une proposition que le modèle cible finit par rejeter a pris du temps à produire et à vérifier.

## Ce que les contrôles des sorties permettent d’établir

Il est plus difficile de rendre compte des performances d’un modèle rapide qui modifie une réponse sans le signaler que de celles d’un modèle lent. Le développeur a mesuré l’écart entre les probabilités attribuées au prochain token par le modèle et une référence sur 32 extraits de WikiText-2 de 512 tokens chacun. Il indique une divergence moyenne de 0,00211 pour Q8_0 et de 0,00475 pour Q6_K. Ces chiffres décrivent la concordance sur un corpus particulier. Aucun des deux ne permet de savoir si le modèle saura modifier un programme complexe ou suivre des consignes au fil d’une longue conversation.

Le projet précise aussi les contrôles qu’il n’a pas effectués. Dans un tableau de douze configurations, onze n’ont pas d’empreinte de sortie enregistrée. Toutes les douze ont retrouvé une chaîne de caractères précise placée au milieu du contexte. Le seul extrait conservé dans les relevés contient du texte supplémentaire. Retrouver l’élément recherché montre qu’il était accessible. En comparant les sorties intégrales, on pourrait répondre à une autre question, celle de savoir si l’optimisation a aussi laissé tout le reste intact.

Le carnet de calcul public invite à reproduire la mesure, avec une réserve. Il vise une RTX PRO 6000 Blackwell de 96 Go. Le benchmark a été exécuté sur la 3090 avec une révision précise de llama.cpp et un correctif distinct. Exécuter le carnet permet de montrer le logiciel à l’œuvre, mais une carte de bien plus grande capacité modifie précisément la contrainte de mémoire qui faisait l’intérêt du résultat sur l’ordinateur de bureau. Pour revenir à la machine d’origine, il reste deux lignes à consulter dans le tableau du benchmark, celle qui donne la vitesse d’apparition de la réponse et celle qui permet de calculer le temps de lecture du passage.

## Sources

- https://github.com/V3sr/chonk.cpp
- https://github.com/V3sr/chonk.cpp/blob/main/docs/receipts/rtx3090_arm_e_100tps_finisher_receipt.json
- https://github.com/ggml-org/llama.cpp/pull/35028
