+++
title = "Pourquoi sept GPU attendaient le huitième"
slug = "pourquoi-sept-gpu-attendaient-le-huitieme"
description = "Des ingénieurs exécutant vLLM sur du matériel AMD ont failli réécrire le code qui échange les données entre GPU. Compter les octets les a amenés à chercher le retard ailleurs."
tags = ["hardware", "tools"]
date = 2026-12-22T04:09:17+01:00
draft = false
+++

Dans les premières traces relevées sur un serveur à huit GPU, les ingénieurs avaient toutes les raisons d'entourer le même bloc à l'écran. L'opération qui combinait les résultats des huit accélérateurs occupait environ la moitié d'une étape de traitement du texte entrant. Un participant y passait à peu près deux fois plus de temps qu'un autre. L'équipe était sur le point de la réécrire lorsque quelqu'un a tenté l'expérience la moins coûteuse : calculer la quantité de données que le matériel devait réellement déplacer.

Cette opération, appelée all-reduce, constitue un point de rendez-vous dans un calcul distribué. Chaque accélérateur a calculé une partie d'un résultat, et tous ont besoin de la valeur combinée avant de pouvoir poursuivre. Un profileur peut enregistrer le moment où chaque accélérateur entre dans cette portion du programme et celui où il en sort. Il peut donc rendre compte fidèlement du temps écoulé même lorsque l'explication la plus évidente de cette durée est fausse. Le premier accélérateur à terminer son propre travail peut passer le plus de temps dans l'opération précisément parce qu'il a été rapide.

## Que pouvaient transporter les liaisons ?

Pour un lot de 4 096 tokens (jetons) d'entrée, l'équipe a estimé le trafic à environ 39 mégaoctets pour un échange en deux passes. Cela accordait une marge généreuse à l'hypothèse d'un problème de communication : l'estimation reposait sur une représentation plus large que la représentation quantifiée observée dans la trace. Lors d'un test isolé sur le même système, l'échange maintenait un débit compris entre 150 et 240 gigaoctets par seconde. En divisant 39 mégaoctets par le chiffre le plus bas, le temps passé à déplacer les octets s'établit à environ un quart de milliseconde.

Ce que les ingénieurs devaient expliquer, c'était un écart de 7,81 millisecondes entre les temps d'arrivée. Le démarrage d'une opération collective prend aussi du temps, et une estimation tirée d'une exécution isolée ne permet pas de préciser à la microseconde près la durée d'une exécution chargée. Mais l'écart était d'un facteur trente environ, même au débit de transfert le plus lent. Réécrire le code de transfert pouvait grappiller une fraction sur le plus petit nombre ; cela n'offrait aucune explication pour le plus grand. La mesure suivante devait intégrer ce qui se passait avant que les accélérateurs n'atteignent l'échange.

L'équipe a lancé deux fois la même commande de serveur. Le temps de calcul GPU par itération concordait à 0,7 % près. Pourtant, le serveur a traité 53,3 requêtes par seconde lors d'une exécution et seulement 42,9 lors de l'autre. Dans l'exécution la plus lente, les huit accélérateurs restaient parfois inactifs pendant 130 à 160 millisecondes. Une liaison lente entre deux GPU occupés aurait relevé d'un certain type de problème d'ingénierie. Huit GPU inactifs alors que le CPU était chargé de leur confier leurs tâches suivantes appelaient un autre test.

## Quand le CPU doit lancer chaque étape

Certaines formes d'entrée suivaient une séquence d'opérations déjà capturée dans un graphe HIP, ce qui permet à l'environnement d'exécution de soumettre la séquence d'un seul bloc. D'autres formes échappaient au graphe. Pour celles-ci, le CPU devait soumettre une série plus longue d'opérations individuelles. Des tâches concurrentes sur la machine hôte pouvaient interrompre cette série. Le retard apparaissait alors sous le nom de l'opération suivante exigeant la présence de tous les participants.

Sur une machine hôte débarrassée de cette charge concurrente, le plus long de ces écarts atteignait 2,7 millisecondes. Les ingénieurs ont également modifié les noyaux GPU utilisés pour certaines opérations. L'écart d'arrivée dans l'itération d'exemple est tombé de 7,81 millisecondes à 0,017. L'élargissement de la capture par graphe a encore réduit la variation restante, même s'il a à peine modifié le temps cumulé sur le participant le plus lent dans cette mesure. Chaque comparaison répondait à une question différente. Additionner les gains reviendrait à compter deux fois une partie du même temps.

Ce n'est qu'à ce moment-là que les ingénieurs ont disposé d'une trace suffisamment stable pour voir où le GPU lui-même passait son temps. Le travail coûteux consistait à multiplier des matrices pour les experts de gpt-oss-120b. Le traitement d'une entrée longue regroupe de nombreux tokens. La génération du token suivant peut laisser moins de lignes de calcul disponibles simultanément. Une disposition mémoire rentable sur une grande multiplication peut imposer suffisamment de remplissage (padding) sur une opération plus petite pour la ralentir.

## Ce qu'il en coûte d'utiliser huit accélérateurs

Les modifications d'implémentation sont visibles à deux endroits. La bibliothèque AITER d'AMD s'est enrichie de configurations ajustées pour les opérations matricielles. Dans vLLM, le choix de la disposition mémoire des valeurs d'échelle dépend désormais du nombre d'accélérateurs entre lesquels le modèle est réparti. Dans 23 des 28 configurations testées utilisant quatre ou huit accélérateurs, la disposition à pas fixe (strided), plus simple, l'a emporté. La disposition plus élaborée conservait son utilité lorsque le calcul était découpé moins finement. Centraliser cette décision en un seul endroit garantissait également la cohérence entre le chargeur de poids et le code qui consomme ces poids.

Une référence publiée couvrait 32 configurations pour ce modèle et ce matériel. Par rapport à ces exécutions comparables, l'ensemble des modifications a augmenté le débit d'une moyenne géométrique de 63 % sur une charge de travail présentant des longueurs d'entrée et de sortie égales, et de 48 % avec une entrée beaucoup plus longue. La comparaison montre ce qui est arrivé aux requêtes à travers l'ensemble du système. Elle ne permet pas d'attribuer une part de l'amélioration à une modification prise isolément, et encore moins de la promettre pour un autre modèle.

Une dernière comparaison concernait tout particulièrement quiconque paierait la machine. À 256 requêtes simultanées avec l'entrée la plus longue, une instance à huit GPU traitait 1,28 fois plus de trafic qu'une instance à quatre GPU. Il fallait deux fois plus de GPU pour y parvenir. En divisant par le nombre d'unités installées, chaque GPU de la plus grande instance délivrait 64 % du débit d'un GPU de la plus petite. Les huit cartes qui semblaient bloquées ensemble dans la première trace pouvaient aussi servir les clients sous forme de deux groupes de quatre.

## Références

- AMD Team (2026). *When the Trace Blamed All-Reduce*. https://vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce
- ROCm contributors (2026). *Tuned configuration and dispatch for MoE matrix multiplication*. https://github.com/ROCm/aiter/pull/3428
- vLLM contributors (2026). *Hybrid CDNA4 swizzle gate for A8W4 MoE*. https://github.com/vllm-project/vllm/pull/44804
