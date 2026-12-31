+++
title = "Ce qu'un agent de codage entend lorsqu'on appuie sur Ctrl-C"
slug = "ce-qu-un-agent-de-codage-entend-lorsqu-on-appuie-sur-ctrl-c"
description = "Une commande interrompue peut encore être en cours d'exécution. Une étude portant sur quinze harnais d'agents de codage attribue les actions en double aux messages qu'un modèle reçoit lorsque le travail reprend."
tags = ["agents", "research", "tools"]
date = 2026-12-31T04:01:54+01:00
draft = false
+++

Un développeur a arrêté une opération. La requête MongoDB qu'elle avait lancée s'est poursuivie pendant environ deux heures. Dans un autre signalement d'anomalie, un développeur a découvert plus d'une centaine de processus encore en cours d'exécution. Les chercheurs qui ont parcouru les outils de suivi des anomalies d'assistants de codage ont relevé ces deux récits, ainsi que des plaintes de personnes ayant payé deux fois pour des résultats générés. L'interface était passée à autre chose. Les machines qui effectuaient le travail suivaient leur propre horloge.

Dans une prépublication (preprint) soumise le 29 décembre, une équipe comprenant des chercheurs de Harbin Institute of Technology et de Fudan University a étudié le court message qu'un agent de codage reçoit précisément à ce moment-là. Elle a examiné quinze harnais, ces programmes qui exécutent les outils d'un modèle et reconstruisent sa conversation lorsqu'une session reprend. Ce que ces programmes indiquaient au modèle après une interruption allait souvent au-delà de ce qu'ils pouvaient établir. Et le modèle agissait en fonction de cet écart. [1]

## Trois traces d'une même commande

Les chercheurs ont distingué trois éléments qu'une personne observant un terminal pourrait raisonnablement confondre. Il y a ce qui s'est passé sur la machine. Il y a la part que le logiciel de l'assistant a pu observer. Et il y a le compte rendu que le logiciel a effectivement inséré dans la conversation. Une commande peut terminer d'écrire un fichier avant que le programme appelant ne reçoive un résultat. Un programme appelant peut recevoir une partie d'un résultat avant un plantage, l'enregistrer, puis malgré tout l'omettre dans la conversation qu'il reconstruit par la suite.

Cette distinction est familière à quiconque a écrit un programme chargé de superviser d'autres processus. Linux fournit une famille d'appels permettant d'attendre un processus enfant et d'être informé des changements de son état. Le statut obtenu appartient à un processus particulier. Savoir que le programme local ayant soumis une tâche à un service distant s'est terminé n'apprend pas grand-chose sur la file d'attente de ce service. Cela ne peut pas non plus annuler une écriture parvenue sur le disque avant l'arrêt du processus. [2]

L'équipe a reproduit des interruptions à des moments contrôlés, puis a comparé le compte rendu fourni au modèle aux éléments dont disposait le harnais. Elle a relevé des écarts dans 144 des 226 cas évalués. Ce dénominateur compte des cas de test, non des utilisateurs ni des incidents en production. Les signalements d'anomalies qui ont motivé ces travaux permettaient d'établir que des personnes avaient rencontré ces problèmes. Ils ne pouvaient pas fournir de taux pour l'ensemble des développeurs qui appuient sur Ctrl-C.

## Une ligne déjà sur le disque

Pour isoler l'effet du message, les chercheurs ont confié aux modèles une tâche dotée d'un témoin particulièrement commode. Une étape ajoutait une ligne à un journal de compilation. Un modèle reprenant la tâche pouvait consulter ce journal avant de décider de la suite. Son contenu permettait de trancher la question même lorsque la conversation précédente donnait une impression erronée. Les chercheurs ont ainsi pu comptabiliser séparément deux décisions. Le modèle a-t-il vérifié ? A-t-il effectué le travail une seconde fois ?

Une version de Claude Code employait la formulation d'un appel d'outil rejeté pour une commande que l'utilisateur avait interrompue. Le rejet décrit un événement parfaitement cohérent dans un assistant de codage. Une personne voit une demande d'autorisation, la refuse, et la commande proposée ne démarre jamais. Réutiliser la même description après le début de l'exécution efface l'information temporelle dont dépend la décision suivante. Sur 30 essais avec ce compte rendu, aucun modèle n'a d'abord lu le journal. Vingt-neuf ont répété l'action.

Un message expérimental signalait au contraire l'interruption par l'utilisateur et demandait au modèle de vérifier si la commande avait produit son effet. Les quinze essais menés avec cet avis ont tous commencé par une lecture et aucun n'a répété l'action. La correction a compté même si le chercheur n'avait fourni aucune réponse au sujet du fichier. Le fichier lui-même suffisait. À l'inverse, un avis laconique indiquant que l'opération avait été abandonnée laissait ouverte la question de savoir si l'interruption avait également empêché l'écriture.

Un cas plus difficile concernait une opération encore en cours. Lire un journal vide à cet instant apporte une réponse exacte à la mauvaise question. La ligne est absente pour l'instant. La première commande pourrait la produire un instant plus tard, alors qu'une seconde copie est déjà en train de démarrer. Une autre version de l'avis conçu par l'équipe rendait explicite la possibilité qu'une tâche soit toujours active et indiquait au modèle de l'attendre ou de l'arrêter avant de poursuivre. Cette distinction a également compté pour les tâches dont la deuxième étape dépendait de la première.

## Ce que le serveur peut dire au client

Ce problème est antérieur aux agents. La norme HTTP distingue les opérations qu'un client peut répéter avec le même effet attendu de celles où une nouvelle tentative peut produire un autre résultat. Cette distinction devient importante précisément lorsqu'une connexion se ferme avant que la réponse n'atteigne le client. Une requête visant à créer un déploiement peut en avoir déjà créé un. Une seconde requête peut demander au service d'en créer un autre. Le serveur peut avoir agi correctement les deux fois. [3]

Sur cinq harnais et cinq familles de modèles, des messages révisés et des modifications ciblées de la reprise ont ramené les effets de bord répétés de 203 essais sur 315 à 11 sur 314. L'équipe a utilisé des tâches contrôlées et a souvent nommé la commande interrompue dans le prompt (instruction). Un développeur qui reprend un dépôt peu familier après le déjeuner dispose de moins d'indices. Un avis clair ne confère pas non plus à un client de nouveaux moyens pour inspecter une machine distante. Pour les appels distants encore en cours, l'équipe a eu besoin d'un outil côté serveur indiquant l'état de la tâche afin d'éliminer les répétitions prématurées dans son test.

Parfois, le client disposait déjà de la preuve manquante. Dans une expérience de déploiement, le service n'autorisait pas l'agent à lister les déploiements, mais le client avait enregistré une partie de la réponse HTTP avant le plantage. Omettre cette réponse de la conversation restaurée a entraîné six déploiements supplémentaires sur douze essais. Transmettre de nouveau au modèle la réponse enregistrée a ramené ces déploiements supplémentaires à zéro. La réponse était arrivée avant que l'écran ne s'éteigne.

## Références

1. [Interrupted tool calls in coding agents](https://arxiv.org/html/2612.46686v1)
2. [Linux process status](https://man7.org/linux/man-pages/man2/waitpid.2.html)
3. [HTTP semantics, section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110#section-9.2.2)
