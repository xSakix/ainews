+++
title = "Un GPU a vérifié 1,36 milliard d'états TLA+ en 3,65 secondes"
slug = "un-gpu-a-verifie-1-36-milliard-d-etats-tla-en-3-65-secondes"
description = "Praveen Perera a compilé des spécifications TLA+ en machines à états Rust de taille fixe pour les exécuter sur un GPU. Son vérificateur open source Warpspec a reproduit les résultats de TLC tout en ramenant une recherche de 4 heures et 40 minutes à 3,65 secondes."
tags = ["tools", "projects", "hardware"]
date = 2026-12-03T03:58:32+01:00
draft = false
+++

Praveen Perera cherchait une tâche hors IA capable de rentabiliser la place occupée par un GPU de bureau. La vérification de modèles TLA+ semblait tout indiquée. Un protocole distribué peut engendrer des millions, voire des milliards d'états atteignables, dont beaucoup peuvent être examinés en parallèle.

Il a conçu Warpspec pour mettre cette idée à l'épreuve. Dans sa comparaison la plus vaste, un modèle du protocole de validation Paxos a produit 1 357 590 081 états distincts. TLC, le vérificateur de modèles standard pour TLA+, a achevé l'exploration en 4 heures et 40 minutes avec 24 workers. Warpspec a terminé la même recherche en 3,65 secondes sur une RTX 5090.

## Le vérificateur commence son travail avant le GPU

TLA+ est un langage mathématique conçu pour décrire des programmes et des systèmes, en particulier concurrents et distribués. Leslie Lamport l'a créé afin de déceler des erreurs de conception fondamentales avant qu'elles ne deviennent du code coûteux à corriger. Son principal vérificateur de modèles, TLC, explore les états qu'une spécification peut atteindre et s'arrête lorsqu'il rencontre un invariant violé, un interblocage ou la fin du graphe d'états.

Cette généralité a un prix. TLC interprète des ensembles, des enregistrements, des fonctions et des séquences arbitraires. Dans le profilage réalisé par Perera sur le modèle de détection de terminaison EWD998, 76 % du temps de TLC étaient consacrés au calcul des états successeurs et 22 % au hachage ainsi qu'à la vérification de l'ensemble des états déjà visités. La file d'attente elle-même représentait moins de 1 %.

Warpspec sort une grande partie de ce travail de la boucle d'exploration. Un compilateur lit la spécification TLA+ et sa configuration, résout les constantes, infère des types fixes et génère une machine à états en Rust. Les ensembles finis deviennent des champs de bits (bitsets). Les chaînes de caractères et les valeurs de modèle deviennent des énumérations. Les enregistrements et les fonctions à clés fixes sont découpés en champs. Les séquences bornées se réduisent à une longueur et à un ensemble fixe d'emplacements.

Pour PaxosCommit avec deux gestionnaires de ressources, les messages possibles tiennent dans un ensemble de 144 bits. L'état complet occupe trois mots de 64 bits, soit 24 octets. Les programmes CPU et GPU générés n'allouent plus et ne parcourent plus d'arbres de valeurs dynamiques pour chaque état : ils manipulent des tableaux compacts d'entiers.

Cette transformation explique l'essentiel du gain. Lors d'un test monothread de PaxosCommit avec deux gestionnaires de ressources, deux outils Rust qui conservaient des représentations dynamiques des valeurs ont mis environ 26 secondes. Le code CPU généré par Warpspec a pris approximativement une demi-seconde.

## Une même machine à états exécutée à deux endroits

Warpspec envoie la même logique de transition générée à ses pilotes CPU et GPU. Le GPU explore le graphe un niveau de parcours en largeur à la fois. Les threads extraient des états d'une frontière, génèrent les successeurs et insèrent des empreintes dans une table de hachage globale au moyen d'opérations atomiques sur 64 bits. Les nouveaux états forment la frontière suivante.

Cette organisation convient bien à un GPU, car le travail se répète sur un vaste ensemble d'états indépendants. Elle impose aussi des limites strictes. La table des états visités et la frontière la plus large doivent tenir dans la mémoire du GPU. Warpspec ne gère pas le débordement sur disque. Si un niveau dépasse la taille du tampon de frontière, l'exécution s'arrête et demande un tampon plus grand.

Perera rapporte trois comparaisons dans lesquelles TLC et Warpspec sont tous deux allés au bout. EWD998 avec quatre nœuds est passé de 401,5 secondes dans TLC à 0,121 seconde sur le GPU, soit une accélération d'un facteur 3 318. LamportMutex est passé de 1 824 secondes à 0,473 seconde, soit un facteur 3 856. PaxosCommit a produit le rapport le plus élevé, d'un facteur 4 600.

La version CPU a également changé l'ordre de grandeur du problème. Elle a pris 5,93 secondes pour EWD998, 16,55 secondes pour LamportMutex et 74,9 secondes pour PaxosCommit sur 24 threads. Ces résultats isolent deux sources de gain : les représentations d'états fixes rendent des cœurs ordinaires bien plus rapides, et le GPU ajoute un second saut massif grâce au parallélisme.

## La vitesse devait rester fidèle à la référence

Un vérificateur rapide qui omet des états ne sert à rien. Perera a donc pris les décomptes de TLC comme critère de validation. Pour chaque comparaison menée à terme par les deux outils, Warpspec a retrouvé exactement le même nombre d'états distincts, d'états générés et la même profondeur de recherche.

Il a ensuite passé le compilateur sur la collection publique tlaplus/Examples. Warpspec a compilé 152 des 191 configurations de recherche exhaustive et rejeté les 39 autres. Sur CPU, 134 ont reproduit les décomptes et la profondeur exacts de TLC. Quatorze ont abouti au même invariant violé ou à la même propriété d'action violée. Une s'est arrêtée sur un dépassement d'encodage explicite au lieu de laisser une valeur boucler silencieusement. Trois ne disposaient pas de référence CPU, et aucune n'a renvoyé un décompte ou un verdict erroné.

Les 16 traces de contre-exemple concordaient toutes avec TLC. Perera a également recoupé 104 exemples et la suite de benchmarks (bancs d'essai) sur une Nvidia L40S, une seconde architecture GPU. Le projet conserve l'intégralité des décomptes et des notes de vérification dans son dépôt.

La capacité de refus compte ici. Le compilateur exige que chaque variable reçoive un type fixe à partir d'un invariant ou de ses valeurs initiales. Les constructions non prises en charge échouent lors de la génération. Les tables de hachage pleines et les entiers hors limites interrompent l'exécution. L'outil ne prétend pas que toute spécification TLA+ peut entrer dans son modèle de machine plus restreint.

## La sûreté est la cible la plus adaptée au GPU

Le mode GPU vérifie actuellement des propriétés de sûreté : des conditions qui stipulent qu'un mauvais état ne doit jamais survenir. Il ne vérifie pas sur GPU les propriétés de vivacité, d'équité ni d'action. Celles-ci s'exécutent sur le CPU et conservent le graphe d'états en mémoire vive. Certaines formules temporelles, combinaisons de symétrie et vérifications fondées sur des vues sont rejetées.

Warpspec repose aussi sur l'énumération explicite. Il donne le meilleur de lui-même lorsque la spécification possède un espace d'états fini pouvant être compacté et stocké en mémoire. Un modèle doté d'un espace d'états gigantesque ou non borné requiert toujours de l'abstraction, une réduction par symétrie, une preuve ou une autre méthode de vérification. Accélérer le calcul ne supprime pas l'explosion combinatoire à l'origine du problème.

Le logiciel est en version alpha précoce. Son interface en ligne de commande, son code généré et le sous-ensemble de TLA+ pris en charge évoluent encore. L'utilisation du GPU exige une carte Nvidia, un pilote CUDA récent et une chaîne d'outils Rust CUDA distincte. La première exécution compile les noyaux vers PTX et peut prendre plusieurs minutes, même si les exécutions suivantes réutilisent les compilations mises en cache.

Ces contraintes dessinent une frontière utile. Les développeurs peuvent employer TLC pour le langage et les flux de travail qu'il couvre déjà, puis essayer Warpspec lorsqu'une recherche de sûreté est suffisamment vaste, régulière et bornée pour le GPU. Le dépôt, placé sous licence Apache, comprend un outil en ligne de commande, un paquet npm et une compétence (skill) pour les agents de codage.

## Une carte de bureau franchit un autre seuil

Le benchmark le plus révélateur ne tient pas seulement à ce facteur 4 600. Warpspec a vérifié deux modèles que Perera n'a pas fait tourner du tout sur TLC ni sur le vérificateur CPU. L'un comptait 594 616 815 états et s'est achevé en 3,93 secondes. L'autre en comptait 2 127 805 446 et s'est achevé en 3,91 secondes.

Ce second graphe contenait plus d'états que bien des machines ne peuvent en conserver sous forme d'objets ordinaires. Sur le GPU, il est devenu une table d'empreintes compactes et d'enregistrements de largeur fixe. La carte avait terminé avant qu'un humain n'ait le temps de finir de lire le nombre.

## Références

- Lamport, L. (2025). *My TLA+ Home Page*. https://lamport.azurewebsites.net/tla/tla.html
- Perera, P. (2026). *TLA+ Model Checking 4,600× Faster on a GPU: PaxosCommit in 3.65 Seconds*. https://praveenperera.com/blog/tla-model-checking-4600x-faster-on-a-gpu/
- Perera, P. (2026). *Warpspec: Early Alpha GPU and Multi-Core CPU Explicit-State Model Checker for TLA+*. https://github.com/praveenperera/warpspec
