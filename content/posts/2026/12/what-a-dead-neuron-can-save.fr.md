+++
title = "Ce qu'un neurone mort peut économiser"
slug = "ce-qu-un-neurone-mort-peut-economiser"
description = "Aktor Lab a recensé les neurones inactifs dans un point de contrôle de modèle de 240,53 Gio. L'espace qu'un utilisateur peut récupérer dépend d'une question délicate : chaque expert doit-il avoir la même largeur ?"
tags = ["hardware", "tools"]
date = 2026-12-23T04:07:18+01:00
draft = false
+++

La couche 16 s'est distinguée lors de l'audit. Dans cette partie de la préversion de NemoChonk-Flash de Mistral, Aktor Lab a mesuré que 75,46 % des neurones experts étaient exactement inactifs. Sur l'ensemble des 36 couches examinées, ce chiffre s'élevait à 17,48 %. Quiconque cherche à savoir si le modèle tiendra sur une machine dispose désormais de deux pourcentages bien différents, sans avoir encore le nombre qui compte : combien d'octets le logiciel de cette machine peut omettre.

Lasse et Niklas Lenz ont publié cet audit avec weight-xray, un outil Python capable d'inspecter un modèle public sans stocker au préalable des centaines de gigaoctets sur disque. Un point de contrôle (checkpoint) est l'ensemble des poids numériques qu'un programme charge pour exécuter un modèle entraîné. Les plus volumineux sont répartis sur plusieurs fichiers. L'en-tête indique à l'analyseur où commence un tenseur, quelle forme il a et quel type de nombres il contient. Face à un serveur qui accepte les requêtes par plages d'octets, l'analyseur peut demander uniquement cette partie du fichier.

## Quels zéros comptent ?

Un seul zéro dans une colonne ne fait généralement rien gagner. Prenons une colonne de poids qui transmet la sortie d'un neurone intermédiaire au calcul suivant. Si chaque valeur de la colonne est nulle, toute valeur possible de ce neurone apporte la même contribution en aval : zéro. Supprimer cette contribution peut préserver le calcul. Si ne serait-ce qu'une valeur subsiste, le même raisonnement ne tient plus. Un fichier peut renfermer un très grand nombre de zéros dispersés dans ses colonnes sans offrir une seule colonne complète à retirer de cette manière.

Le mot zéro comporte même un piège. Certains formats distinguent le zéro positif du zéro négatif dans les bits stockés. Tous deux donnent une contribution nulle lorsqu'ils sont multipliés par une activation finie ordinaire. Un analyseur qui ne cherche qu'une suite de bits tous à zéro passe à côté des zéros négatifs. Pour les formats autorisant les deux signes, weight-xray tient compte de cet encodage avant de décider si une colonne est vide. Il signale aussi les estimations obtenues à partir d'échantillons. Un échantillon peut rendre un audit abordable, mais il ne transforme pas la partie qui n'a jamais été lue en une observation.

Les auteurs fournissent un cas témoin qui rend cette distinction concrète. Leur audit d'un point de contrôle DeepSeek a recensé 11,66 % de valeurs nulles ordinaires sur quatre bits et zéro neurone mort parmi les 368 640 examinés. Dans la préversion plus compacte NemoChonk-Nano, par ailleurs, l'échantillon rapide suggérait environ 3,39 % de neurones morts. Le décompte exhaustif sur 28 couches s'est établi à 1,90 %. Un développeur qui multiplierait la taille du fichier par le premier pourcentage travaillerait déjà avec une estimation erronée, avant même de prendre en compte l'agencement du fichier.

## L'expert le plus large dicte la taille

Imaginons deux experts qui comptent huit colonnes chacun au départ. L'un peut céder quatre colonnes et l'autre une seule. En les compactant séparément, il resterait quatre colonnes dans le premier et sept dans le second, soit onze au total. Un chargeur qui attend la même largeur pour les deux a besoin d'espace pour deux fois sept colonnes. Il ne peut récupérer que deux colonnes sur seize, même si le nombre de colonnes supprimables individuellement était de cinq. Ce calcul explique pourquoi le chiffre du rapport de l'analyseur peut être exact tout en surestimant ce qu'une installation existante peut économiser.

Les implémentations réelles arrondissent en outre les largeurs au multiple supérieur que leurs noyaux de calcul peuvent traiter efficacement. Pour la préversion Flash, les auteurs estiment le gain à 35,10 Gio si chaque expert peut rétrécir indépendamment et sans arrondi des largeurs. Imposer des multiples de 128 ramène l'estimation à 34,27 Gio. Conserver cet alignement tout en exigeant une largeur uniforme laisse 17,63 Gio. Pour quelqu'un qui utilise un moteur d'inférence standard, c'est ce dernier chiffre qui se rapproche le plus de l'option disponible. Les trois correspondent à des calculs d'agencement pour le même point de contrôle.

L'alternative consiste à consigner l'emplacement où commence chaque expert ainsi que sa largeur. Weight-xray peut écrire cet index à côté des poids compactés. Le lire nécessite un moteur capable de comprendre cette organisation. Un fichier plus petit sur disque ne suffit pas à le faire accepter par une installation standard. Sa taille ne détermine pas non plus la quantité de mémoire qu'une longue conversation consommera. Les données qu'un modèle en cours d'exécution conserve au sujet des tokens (jetons) précédents occupent de la mémoire en plus des poids.

## Ce que le fichier réduit a validé

Le projet comprend un autre test révélateur sur un modèle NVIDIA de huit milliards de paramètres. Cette fois, les auteurs ont autorisé la prise en compte de poids très proches de zéro. Cela modifie la portée de l'affirmation. Une contribution exactement nulle peut être retirée par un simple raisonnement sur le calcul. Une contribution infime reste une contribution, et son importance dépend des entrées. Le vérificateur du projet compare des blocs échantillonnés sur des entrées synthétiques. Il ne fait pas passer l'ensemble du modèle sur un banc d'essai (benchmark) linguistique de bout en bout.

Dans le test enregistré, autoriser des largeurs différentes selon les couches a permis d'économiser environ 0,145 Gio. Conserver la même largeur partout n'a rien fait gagner, car certaines couches ultérieures avaient besoin de toutes leurs colonnes d'origine. Les comparaisons de blocs ont passé les vérifications numériques du projet. L'estimation matérielle finale du rapport passe facilement inaperçue : avant l'élagage, la carte suggérée pour le contexte spécifié de 128 K disposait de 24 Go de mémoire. Après l'élagage, elle disposait toujours de 24 Go.

## Références

- Aktor Lab (2026). *Weight-xray audit and pruning results*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/README.md
- Aktor Lab (2026). *Checkpoint pruner*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/weight_xray/pruner.py
- Aktor Lab (2026). *Pruner and structural verification tests*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/tests/test_pruner_v040.py
