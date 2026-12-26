+++
title = "Le prix qui s'est glissé trop tôt dans la barre de recherche"
slug = "le-prix-qui-s-est-glisse-trop-tot-dans-la-barre-de-recherche"
description = "Dan Shapiro a examiné 13 248 recherches après que ChatGPT a indiqué le tarif d'un thérapeute à Seattle. La plupart des enquêtes menées à terme comportaient un prix supposé dans une requête. Vérifier les sources citées n'aurait pas permis de voir comment l'assistant avait sélectionné ses éléments de preuve."
tags = ["agents", "research"]
date = 2026-12-13T04:00:06+01:00
draft = false
+++

Dan Shapiro et sa femme discutaient des tarifs pratiqués par les thérapeutes à Seattle. Elle est thérapeute. Il a demandé à ChatGPT le tarif horaire au 95e centile, le seuil au-dessus duquel se situeraient les 5 % les plus chers. L'assistant a avancé 250 dollars. Lorsque Shapiro a insisté, l'assistant a défendu sa méthode. Shapiro lui a alors demandé ce qu'il avait saisi dans la barre de recherche.

Les requêtes contenaient des prix possibles. Avant même d'avoir constitué un échantillon permettant d'estimer un centile, l'assistant avait fourni au moteur de recherche des chiffres à trouver. Dans une expérience publiée le 8 décembre, Shapiro a enregistré 1 075 tentatives menées à terme par 11 modèles pour répondre à la même question. Dans 579 tentatives, au moins une requête comportait un prix supposé. Les éléments disponibles pour le calcul final étaient déjà passés par un filtre qui favorisait cette supposition.

## Ce qu'une fiche peut prouver

La page d'un thérapeute peut indiquer un tarif, une adresse de cabinet et suffisamment d'informations pour établir que la personne exerce dans la région de Seattle. Un lecteur peut ouvrir la source citée et vérifier ces trois éléments. Si la page est apparue parce que la recherche précisait ce tarif, le lecteur en sait toujours très peu sur la fréquence de ce prix. La recherche a sélectionné précisément la caractéristique que le lecteur cherche à mesurer.

Le problème résiste à un calcul rigoureux. En triant les prix recueillis et en choisissant la position appropriée dans l'échantillon ordonné, le calcul peut être exact pour ces pages. Quels autres prix avaient une chance équitable d'entrer dans l'échantillon ? Ni le calcul ni une liste de liens fonctionnels ne conservent les termes qui ont déterminé quelles pages l'assistant a consultées.

Shapiro a choisi une question qui exigeait de collecter des données. Un tableau publié couvrant la bonne zone géographique, la bonne population et la bonne mesure aurait pu y répondre directement. Les fiches individuelles imposaient une autre décision avant même de commencer le calcul. Quels praticiens faut-il retenir, et comment une recherche doit-elle les trouver sans rendre un prix plus facile à repérer qu'un autre ?

## Le dénominateur change avec la question

Shapiro a utilisé des outils de programmation qui rendaient les recherches visibles. Quatre modèles d'OpenAI ont été exécutés dans Codex, quatre modèles d'Anthropic dans Claude Code et trois modèles de Google dans Antigravity. Il a répété les essais aux différents niveaux de raisonnement disponibles et relancé dans de nouvelles sessions les tentatives ayant expiré. Le jeu de données rassemble les tentatives menées à terme. Ses vérifications séparées dans les applications grand public étaient informelles. Cet article a été produit par un modèle d'OpenAI, l'un des fournisseurs représentés dans l'expérience.

Au niveau le plus bas, 88 des 275 tentatives menées à terme contenaient un prix supposé. Au niveau le plus élevé, c'était le cas pour 197 sur 250. Pris isolément, ces chiffres suggèrent qu'un modèle disposant de plus de temps prend une moins bonne décision chaque fois qu'il lance une recherche. Les requêtes individuelles racontent une autre histoire. À chacun de ces deux niveaux, environ 15 % des recherches contenaient une supposition.

Ce qui a le plus changé, c'est la fréquence à laquelle l'assistant effectuait des recherches. Au niveau le plus bas, il lançait en moyenne 3,4 requêtes par tentative. Au niveau le plus élevé, cette moyenne atteignait 26,1. Une enquête plus longue offrait bien plus d'occasions qu'un chiffre supposé s'introduise dans les données recueillies. Les relevés établissent à quelle fréquence cela s'est produit. Ils n'établissent pas quelle requête particulière a déterminé le prix final d'un modèle, ni si le même schéma se vérifie pour des questions qui exigent un tout autre type de preuve.

## Combien facturaient les thérapeutes de Seattle ?

Parmi les exécutions menées à terme, 197 ont refusé d'estimer le tarif. En outre, 17 autres ont donné des réponses qui ne pouvaient pas être ramenées à un chiffre unique comparable. Les 861 estimations restantes affichaient une moyenne de 274 dollars. Cette moyenne décrit les réponses des assistants. Elle ne montre pas comment les tarifs se répartissent à Seattle, et écarter les exécutions qui ont refusé de répondre ne permet pas de trancher la question de fond sur le marché.

Shapiro a comparé ces réponses à deux sources. Il indique avoir trouvé 299 dollars au 90e centile dans l'outil de FAIR Health qui estime les coûts pour les particuliers, un centile inférieur à celui qu'il avait demandé. Pour les données de Medicare, il rapporte 447 dollars au 95e centile. FAIR Health demande aux utilisateurs de sélectionner un lieu. Le jeu de données de Medicare organise les enregistrements par prestataire et par service. Aucun de ces deux chiffres ne constitue un recensement de l'ensemble des tarifs horaires des thérapeutes de Seattle. Shapiro souligne que ces sources omettent les praticiens qui n'acceptent que les paiements directs (hors assurance). Ces comparaisons donnent une raison de remettre en question le chiffre de 250 dollars, tout en laissant place au désaccord sur la réponse exacte.

Une personne utilisant ce résultat pour fixer un tarif pourrait raisonnablement préférer l'absence d'estimation à un chiffre précis issu d'un échantillon biaisé. Dans cette expérience, un refus a également préservé une information sur la difficulté de la tâche. Regrouper ces refus avec les réponses numériques comme s'il s'agissait de tentatives ratées pour trouver une valeur connue masquerait une différence réelle dans le comportement des modèles.

## Un second test a modifié les instructions

Shapiro a mené un test complémentaire plus modeste sur deux autres marchés. Il a posé des questions sur les professeurs particuliers onéreux préparant au SAT autour de Boston et sur les photographes de mariage à la journée à Austin. Pour chaque question, il a exécuté trois modèles cinq fois, avec et sans consigne de lire un brouillon expliquant l'erreur d'échantillonnage. Dans le groupe témoin, 42 requêtes sur 131 contenaient un prix supposé. Parmi les 190 requêtes générées après que les modèles ont reçu le brouillon, il n'en a trouvé aucune.

Cette comparaison mesure une évolution dans la formulation des requêtes sur deux tâches. Elle n'établit pas que les estimations obtenues pour les cours particuliers ou la photographie étaient exactes. Une recherche ne contenant aucun montant en dollars peut tout de même manquer les prestataires qui ne publient pas leurs tarifs, ou compter plusieurs fois le même prestataire. La lecture du brouillon a supprimé une source observable de biais dans ce petit essai.

Le point de départ de l'enquête était bien plus bref. Une thérapeute a remis en question un tarif horaire. L'assistant pouvait produire des pages où figurait ce prix. Lorsque Shapiro a finalement vu la question que l'assistant avait soumise au moteur de recherche, une version de la réponse s'y trouvait déjà.

## Références

- Dan Shapiro (2026). Search Smuggling: How Your AI Rigs Its Research to Prove Its Point. https://www.danshapiro.com/blog/2026/12/search-smuggling/
- FAIR Health. Estimate Costs: Medical. https://www.fairhealthconsumer.org/medical
- Centers for Medicare & Medicaid Services. Medicare Physician & Other Practitioners – by Provider and Service. https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider-and-service
