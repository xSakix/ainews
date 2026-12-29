+++
title = "Ai2 a entraîné un agent de recherche sans accès au web en direct"
slug = "ai2-a-entraine-un-agent-de-recherche-sans-web-en-direct"
description = "Ai2 a entraîné son agent DR Tulu 2 de 4 milliards de paramètres dans des environnements de recherche simulés localement, ramenant les coûts de recherche annoncés de 4 548 dollars à 17,52 dollars. Cette publication ouverte montre comment une pratique contrôlée peut remplacer l'accès au web en direct pendant l'entraînement, tout en laissant l'affirmation de transfert reposer sur des benchmarks menés par les auteurs."
tags = ["research", "agents", "models"]
date = 2026-12-02T03:58:34+01:00
draft = false
+++

Un agent de recherche a commencé par une question sur les capybaras. Il a interrogé une collection d'articles scientifiques 35 fois, lu 17 pages et rassemblé 75 faits tirés de 50 documents. Il a ensuite rédigé une nouvelle question de recherche, une grille d'évaluation de 20 critères et le parcours de recherche qu'un autre agent devrait suivre.

Cet exemple provient du nouveau framework DR-Anything d'Ai2, qui génère des environnements d'entraînement pour les agents de recherche approfondie. Ai2 a utilisé ces environnements pour entraîner DR Tulu 2, un modèle de 4 milliards de paramètres qui cherche, lit et rédige des rapports. L'institut a publié les poids, le code, les données d'entraînement et les environnements le 1er décembre.

## La recherche est devenue le goulot d'étranglement de l'entraînement

Les agents de recherche approfondie apprennent par essais répétés. Ils lancent des requêtes, ouvrent des pages, recueillent des éléments de preuve et reçoivent une récompense pour la réponse finale. Ce processus peut nécessiter plus de 100 recherches pour une seule tentative et environ dix millions de requêtes sur l'ensemble d'un cycle d'entraînement, selon Ai2.

La première version de DR Tulu interrogeait le web en direct via des API commerciales. Ai2 indique que la facture de recherche atteignait environ 5 000 dollars par cycle d'entraînement. Les limites de débit laissaient aussi le matériel d'entraînement en attente : dans la comparaison à l'origine de DR Tulu 2, une exécution sur le web en direct attendait en moyenne 186 secondes pour ses recherches.

DR-Anything déplace cette activité dans un environnement local. Le système part d'une collection de documents et d'un petit ensemble d'amorces, qui peuvent être des noms, des faits ou des documents ouverts par des utilisateurs. Un agent de recherche préentraîné explore la collection, rassemble des éléments et génère des questions. Les questions courtes reçoivent des réponses de référence ; les rapports plus longs reçoivent des grilles d'évaluation.

Le framework ne laisse pas à l'agent un dossier propre ne contenant que des documents utiles. Pour chaque question générée, il propose des recherches probables, récupère les dix premiers résultats et ajoute ces pages à la collection. Les contenus parasites et non pertinents restent dans l'environnement. Le moteur de recherche local utilise BM25, une méthode éprouvée de correspondance de termes, moins performante que la recherche sémantique moderne mais suffisamment peu coûteuse pour fonctionner à grande échelle.

## Un moteur de recherche plus faible pour un entraînement plus exigeant

Ai2 a délibérément maintenu le moteur de recherche simple. Lorsque les informations sont faciles à trouver, un modèle peut réussir sans apprendre à reformuler une requête ni à suivre une piste plus longue. Un moteur plus faible oblige l'agent à tenter davantage de recherches, à lire plus de pages et à décider quand les éléments recueillis suffisent.

L'équipe a construit trois environnements. General Web entraînait l'agent à relier des informations provenant de plusieurs sources. Finance s'appuyait sur de longs documents financiers. Science exigeait de synthétiser des résultats de recherche. DR Tulu 2 est parti de Qwen3.5-4B et a été entraîné par apprentissage par renforcement sur ces environnements successivement.

Contrairement à plusieurs agents de recherche ouverts, le procédé n'a eu recours ni à l'affinage supervisé (fine-tuning) sur des réponses rédigées par un modèle enseignant, ni à la distillation depuis un modèle plus grand. Chaque environnement exposait deux outils. Search renvoyait des extraits de dix résultats. Webterminal récupérait les pages complètes et permettait à l'agent de les inspecter avec des outils en ligne de commande courants tels que `grep` et `head`.

Le dispositif prenait en charge une fenêtre de contexte de 128 000 tokens et jusqu'à 150 appels d'outils par tentative. Les agents ouverts précédents s'entraînaient généralement avec des contextes de 16 000 à 64 000 tokens et n'autorisaient parfois que dix appels d'outils, selon la comparaison d'Ai2.

## Le coût s'est déplacé des requêtes vers la préparation

Ai2 indique que la construction et l'utilisation des environnements simulés ont coûté 17,52 dollars en frais d'API de recherche, contre 4 548 dollars pour un entraînement équivalent sur le web en direct. Les recherches pendant l'entraînement se déroulaient ensuite localement. Le temps d'attente moyen par recherche est tombé de 186 secondes à 0,8 seconde.

Cette économie ne rend pas l'environnement gratuit. Il faut collecter, indexer et stocker les documents. Un modèle performant génère les questions et les grilles d'évaluation. L'entraînement consomme toujours du temps sur les accélérateurs. La comparaison isole la facture récurrente de recherche et le délai qu'elle impose aux longues exécutions d'agents.

Les environnements locaux modifient également ce que les chercheurs peuvent contrôler. Ils peuvent inspecter les documents à l'origine d'une récompense, reproduire les résultats de recherche d'un agent et constituer des collections spécialisées. Ai2 rapporte que seulement 100 questions générées ont suffi à améliorer les performances dans un nouveau domaine de recherche.

Ce contrôle crée un autre risque. Un agent pourrait apprendre les particularités du simulateur plutôt qu'une stratégie de recherche générale. Le test central consistait donc à vérifier si un modèle entraîné avec une recherche locale BM25 pouvait fonctionner sur le web en direct.

## Le transfert s'est confirmé dans les tests d'Ai2

Ai2 a entraîné des agents comparables sur les mêmes questions, l'un avec une recherche simulée et l'autre avec une recherche en direct. Après 200 mises à jour, l'agent simulé a obtenu un score de 37,3 sur BrowseComp, contre 34,4 pour l'entraînement sur le web en direct. Il a atteint 53,5 contre 49,1 sur FinSearchComp, et 23,7 contre 22,7 sur FrontierScience-Research. En moyenne sur ces trois tests, l'agent entraîné en simulation a atteint 38,2 lors de l'évaluation sur le web en direct, contre 35,4 pour celui entraîné sur le web en direct.

Les auteurs décrivent ce résultat comme l'absence d'écart observé entre la simulation et l'environnement réel. C'est une conclusion plus étroite qu'une affirmation générale selon laquelle l'entraînement synthétique se transfère toujours. La même équipe a sélectionné les environnements, mené l'entraînement et évalué trois bancs d'essai (benchmarks). Le résultat n'a pas fait l'objet d'une réplication indépendante.

Sur un ensemble plus large de dix benchmarks, Ai2 rapporte un score moyen de 49,3 pour DR Tulu 2. Le modèle de départ a obtenu 30,8. Tongyi DeepResearch, équipé d'un module séparé de résumé de pages, a atteint 39,6, laissant le nouveau modèle 9,7 points devant. Sur BrowseComp-Plus, Tongyi est resté légèrement en tête, avec 53,6 contre 53,1.

La taille rend la comparaison intéressante. DR Tulu 2 compte 4 milliards de paramètres. Ai2 indique 49,3 pour le modèle Qwen3.5-397B-A17B de 397 milliards de paramètres dans le même tableau, soit une différence de 0,9 point. Un système propriétaire reste en tête : GPT-6.1 Sol a obtenu 65,7 sur neuf benchmarks de recherche, contre 48,8 pour DR Tulu 2.

Il s'agit des mesures d'Ai2. Certains modèles de référence utilisent un module de résumé de pages de 30 milliards de paramètres susceptible d'ajouter entre 2,0 et 11,7 points. Les comparaisons tarifaires supposent l'utilisation de prompts mis en cache et appliquent aux agents post-entraînés le tarif de leurs modèles de base. Les éléments publiés permettent de vérifier ces affirmations, mais la reproduction déterminera quelle part revient au modèle, aux environnements et au protocole d'évaluation.

## Un environnement d'entraînement devient un produit

Cette publication traite l'environnement comme une partie intégrante du modèle. DR-Anything contient le dispositif qui collecte les pages, crée les tâches, élabore les critères d'évaluation et assure la recherche. Les développeurs peuvent remplacer les collections d'Ai2 par leurs propres documents financiers, scientifiques ou internes, puis entraîner un agent sur des questions auxquelles cette collection permet de répondre.

Cette approche rappelle la simulation en robotique et les dépôts générés pour les agents de programmation. Le modèle apprend dans un monde que les chercheurs peuvent réinitialiser, inspecter et reproduire avant d'entrer dans le monde moins contrôlé où il devra opérer. L'élément précieux ne se limite donc pas à un seul point de contrôle de 4 milliards de paramètres. C'est une méthode permettant de fabriquer de la pratique sans payer pour chaque interaction en direct.

La question sur les capybaras s'est achevée sous la forme d'un petit environnement à part entière : 73 pages web supplémentaires, onze requêtes simulées et une grille d'évaluation constituée à partir des preuves recueillies. Aucune facture de recherche en direct n'est arrivée lorsque l'agent suivant a commencé à apprendre dessus.

## Références

- Ai2. (2026). *Introducing DR Tulu 2: An Open Deep Research Agent Trained in Diverse Simulated Environments*. https://allenai.org/blog/dr-tulu2

- Ai2. (2026). *DR Tulu 2 Code and Training Infrastructure*. https://github.com/allenai/dr-tulu

- Ai2. (2026). *DR-Tulu2-4B Model Card*. https://huggingface.co/allenai/DR-Tulu2-4B

- Robertson, S., & Zaragoza, H. (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*. https://doi.org/10.1561/1500000019
