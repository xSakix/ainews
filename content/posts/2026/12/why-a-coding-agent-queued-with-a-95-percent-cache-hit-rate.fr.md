+++
title = "Pourquoi un agent de codage attend malgré 95 % de succès du cache"
slug = "pourquoi-un-agent-de-codage-attend-malgre-95-succes-cache"
description = "Lors d'un rejeu de 128 sessions, le routeur de vLLM a livré le premier token 5,58 secondes plus tôt. Ce gain tient au choix du moment où un agent de retour peut utiliser un serveur occupé."
tags = ["agents", "tools", "hardware"]
date = 2026-12-30T04:10:29+01:00
draft = false
+++

Au quarantième tour d'une session de codage, le serveur a reçu 131 264 tokens (jetons). Il en avait déjà vu 129 408 au tour précédent. La quasi-totalité de la conversation était déjà présente : les instructions, le travail accompli par l'agent et les résultats qu'il avait recueillis. Seule la fin avait changé. Pour la personne ou le processus qui attend une réponse, cela ressemble à une bonne nouvelle. Tout dépend du serveur qui a le temps de répondre.

L'équipe de vLLM-Router a retracé ce délai en rejouant le travail d'agents de codage. Un agent de codage envoie une série de requêtes à un modèle de langage. Entre deux requêtes, il peut consulter un fichier ou attendre le résultat de tests. Lorsqu'il revient, il renvoie généralement la conversation augmentée du résultat de l'outil. Un serveur qui a conservé les calculs intermédiaires issus de la lecture du texte précédent peut les réutiliser. Le routeur a donc une raison de renvoyer l'agent vers cette copie précise du modèle.

Pour une requête isolée, cette décision se défend aisément. Lorsque plusieurs agents reviennent vers le même serveur une fois leurs tests terminés, le choix apparaît sous un autre jour. Chacun retrouve le calcul dont il a besoin, mais chacun rejoint tout de même la file d'attente. Un autre serveur dispose peut-être de capacité libre, mais lui confier le travail oblige à retraiter une partie de l'ancienne conversation.

## Ce qui se passe entre les requêtes

L'équipe a recensé 28 051 intervalles entre tours dans une charge de travail AgentX à contextes longs. Près de quatre intervalles sur cinq n'ont pas dépassé dix secondes. Un peu plus d'un sur huit a duré plus d'une minute, mais ces longs intervalles représentaient près des neuf dixièmes du temps total écoulé entre les tours. Garder une place libre pour chaque agent qui s'absente conviendrait à la plupart des retours rapides. Cela laisserait aussi de la capacité inutilisée pendant les attentes les plus longues.

Diriger chaque requête de retour vers la file d'attente la plus courte a également un coût. Dans une simulation, maintenir une session sur une seule réplique laissait 3,1 % de ses données d'entrée en dehors du préfixe reconnu localement. La faire tourner entre quatre répliques portait cette part à 11,2 %. Les calculs se trouvaient toujours dans le cluster. Ils étaient simplement stockés sur une autre machine que celle qui allait traiter la requête.

Le routeur introduit une unité de travail capable de survivre à la fin d'une requête individuelle. Une application marque les requêtes liées comme appartenant à un même programme. L'ordonnanceur peut admettre ce programme, lui réserver brièvement sa place pendant un appel d'outil, le mettre en pause, puis envisager de nouveau son admission plus tard. Le guide présente ce mécanisme comme facultatif. Les requêtes dépourvues des métadonnées correspondantes suivent la politique de routage habituelle.

Un nouveau programme peut patienter dans une file partagée avant d'être affecté à une machine. Le routeur reste ainsi libre de modifier sa décision à mesure que la charge évolue. Lorsqu'un programme actif appelle un outil, l'ordonnanceur s'appuie sur son historique pour estimer combien de temps il vaut la peine de maintenir une réservation. Par défaut, la limite supérieure est fixée à dix secondes. Si l'historique est insuffisant, il peut le mettre en pause immédiatement. Libérer la place logique n'ordonne pas pour autant au moteur d'effacer la conversation mise en cache. Le moteur gère ces blocs de mémoire physique séparément.

## Ce qui s'est amélioré côté client

Pour la comparaison qui ouvrait le rapport de l'équipe, 128 sessions simultanées se partageaient 16 GPU Nvidia H20-3e. La lecture du prompt (instruction) et la génération de la réponse s'effectuaient toutes deux sur les répliques de service. Avec la version 0.1.15 du routeur, une requête attendait en moyenne 19,58 secondes dans la file du moteur. Avec la version expérimentale, l'équipe estime ce délai à 14,14 secondes en cumulant les files de la passerelle et du moteur. Compter les deux importe, car un ordonnanceur peut déplacer l'attente en amont sans la faire disparaître.

Le client a fourni une mesure indépendante de l'endroit où se forme la file d'attente. Le délai moyen avant le premier token est passé de 21,23 à 15,65 secondes. Le taux de succès du cache de préfixe est resté autour de 95 % lors des deux essais. Un tableau de bord n'affichant que ce pourcentage serait passé à côté du changement le plus visible pour la personne qui attend l'apparition du texte.

L'attente de la réponse complète racontait une autre partie de l'histoire. Sa moyenne est passée de 70,68 à 69,47 secondes. Le débit en sortie a varié de 0,14 %. Ces résultats proviennent du propre rejeu du projet sur du matériel précis et un logiciel expérimental, incluant des modifications des processus de travail (workers). Ils n'offrent aucune règle générale reliant le taux de succès du cache aux secondes gagnées. Pour l'agent à ce quarantième tour, le cache répondait à une question : quelle quantité de travail le serveur pouvait-il réutiliser ? Le premier token mesurait à quel moment le serveur pouvait réellement commencer à livrer la réponse.

## Références

- SemiAnalysis (2026). *AgentX Harness*. https://github.com/SemiAnalysisAI/agentx-harness/tree/agentx-v1.0.14
- vLLM Project (2026). *Program scheduling*. https://github.com/vllm-project/router/blob/main/docs/program_scheduling/program-scheduling.md
- vLLM-Router team (2026). *Agent-aware scheduling*. https://vllm.ai/blog/2026-12-28-vllm-router-agent-aware-scheduling
