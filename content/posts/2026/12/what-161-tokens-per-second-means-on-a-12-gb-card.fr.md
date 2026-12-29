+++
title = "Ce que signifient 161 tokens par seconde sur une carte de 12 Go"
slug = "ce-que-signifient-161-tokens-par-seconde-carte-12-go"
description = "Un développeur a publié six configurations d'un modèle Qwen local sur une seule RTX 3060. La comparaison change lorsque le modèle brouillon reste identique ou que les tâches de copie sont retirées."
tags = ["hardware", "models", "projects"]
date = 2026-12-29T04:08:12+01:00
draft = false
+++

La machine figurant dans le journal de banc d'essai (benchmark) de KyokoTanaami est équipée d'une RTX 3060 de 12 Go, de 24 Go de mémoire ordinaire et d'un SSD SATA. Après une mise en chauffe de huit tokens (jetons), elle a reçu seize requêtes. Quatre demandaient au modèle de copier du texte. Sur ces quatre requêtes, la machine a généré plus de 388 tokens par seconde. Une fois ces requêtes retirées de l'exécution, son débit était tout juste inférieur à 135.

Ces deux chiffres proviennent de la même exécution du même modèle. En réunissant l'ensemble des requêtes, on obtient 160,83. C'est le nombre affiché en tête du dépôt strata-relic, une adaptation pour Windows du moteur d'inférence Strata. L'auteur a publié la répartition des requêtes ainsi que les exécutions comparatives. Ensemble, ces données répondent à une question qu'un seul chiffre en tokens par seconde ne peut trancher : que faudrait-il réellement exécuter pour observer une telle vitesse ?

Le modèle est Qwen4-35B-A3B. Son architecture éparse fait appel à un sous-ensemble de ses réseaux d'experts pour chaque token, mais l'ordinateur a tout de même besoin d'un espace où conserver les parties qu'il pourrait utiliser ensuite. Sur cette machine, ces éléments se disputent la place entre la mémoire graphique, la mémoire système et le disque. Le correctif modifie quels experts restent proches du GPU, la manière dont le programme lit les lignes d'une table de correspondance depuis le SSD et le moment où il lance la lecture suivante. Le temps passé à attendre une ligne compte, même si les calculs qui suivent sont rapides.

## Pourquoi la copie modifie le résultat

Le moteur peut recourir à un petit modèle brouillon pour proposer plusieurs tokens que le grand modèle se charge de vérifier. Lorsque la proposition est bonne, une seule étape de vérification peut accepter plusieurs tokens. La copie offre au moteur une occasion particulièrement favorable. Un segment de texte qui correspond à un passage antérieur fournit une suite candidate. Le serveur vérifie la correspondance et peut étendre une proposition entièrement acceptée jusqu'à une fenêtre de 64 tokens. Il se replie après un échec de correspondance.

Les notes de correctif détaillent ce qui s'est passé au sein des quatre requêtes de copie. Leurs étapes de vérification ont pris en moyenne environ 56 millisecondes. Cela peut sembler lent pour quelqu'un qui regarde le texte s'afficher, jusqu'à ce que l'on voie la quantité de texte renvoyée par chaque étape. Les notes font état de plus de vingt tokens par étape en moyenne pour les copies étendues. Une personne qui attend une réponse originale ne peut pas supposer que la phrase suivante contiendra un long passage déjà vu par la machine.

Le test comprenait également des prompts (instructions) de code, de prose et de recherche selon quatre profils d'échantillonnage. Le débit global publié divise le nombre total de tokens générés par le temps total de décodage. Il n'inclut pas le temps qu'un utilisateur pourrait passer à charger le modèle ou à attendre le traitement du prompt. La version modifiée a produit 7 168 tokens comptabilisés. Une exécution comparative de la version d'origine s'est arrêtée cinq tokens plus tôt lorsque le modèle a naturellement terminé une réponse en prose. Ce léger écart est visible dans le tableau car le développeur a laissé le nombre de tokens à côté des débits.

## Trois comparaisons sur un même bureau

Le gain mis en avant de 57,2 % compare le moteur modifié à la version d'origine de Strata 0.2.37 dans sa configuration de brouillon par défaut. Cette exécution d'origine a atteint 102,34 tokens par seconde. Elle utilisait le modèle brouillon RadixArk, tandis que l'exécution modifiée utilisait Dari. Une personne qui décide d'installer ou non l'ensemble du paquet peut s'intéresser précisément à cette comparaison. Celle qui cherche à isoler l'effet des modifications apportées au moteur doit tenir compte d'une autre variable.

KyokoTanaami a également exécuté le moteur d'origine avec Dari. Les deux exécutions avec Dari utilisaient le même paramètre de confiance ainsi que plusieurs paramètres mémoire identiques. Le moteur non modifié a alors atteint 114,59 tokens par seconde. Par rapport à cette référence, l'avantage du moteur modifié était de 40,4 %. Une différence est restée volontaire : les versions personnalisées conservaient certaines données de correspondance fréquemment utilisées en mémoire ordinaire. Ce placement fait partie du changement qu'un utilisateur obtient avec le correctif.

Le développeur a ensuite désactivé la génération de brouillons et vérifié qu'aucune des deux exécutions simples ne proposait ni n'acceptait de tokens brouillons. Sur la comparaison portant sur le code, la prose et la recherche, le moteur d'origine a atteint 77,10 tokens par seconde et le moteur personnalisé 87,52, soit une amélioration de 13,5 %. Un gain subsiste donc lorsque le petit modèle proposeur ne fait aucun travail. Le test ne répartit pas nettement le reste de l'écart entre les différentes modifications, car le placement en mémoire, la vérification et le choix du proposeur interagissent.

Une autre subtilité attend quiconque compare des captures d'écran. L'entrée publique du benchmark et certains tests à contexte long reposaient sur une version de développement antérieure qui a obtenu 157,96 tokens par seconde sur la charge de travail globale. Le correctif ultérieur a atteint 160,83. Le dépôt indique quelle version a produit chaque résultat. Une ligne issue de l'une ne permet pas d'établir que l'autre a obtenu la même précision ou la même vitesse pour une longueur de contexte différente.

Pour le propriétaire d'une autre 3060, le résultat le plus instructif se trouve peut-être quelques colonnes à droite du chiffre mis en avant. Sur cette machine précise, un utilisateur demandant du code, de la prose et des textes de recherche observerait une comparaison de 106,59 contre 127,45 tokens par seconde avec Dari. Un utilisateur qui copie un long passage dispose d'une autre colonne. Tous deux peuvent désormais désigner les requêtes dont provient leur chiffre.

## Références

- KyokoTanaami (2026). *Five configurations on the same 32K workload*. https://github.com/KyokoTanaami/strata-relic/blob/main/benchmarks/stock_vs_custom/SUMMARY.md
- KyokoTanaami (2026). *Patch notes*. https://github.com/KyokoTanaami/strata-relic/blob/main/patches/PATCH_NOTES.md
- KyokoTanaami (2026). *strata-relic*. https://github.com/KyokoTanaami/strata-relic
