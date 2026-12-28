+++
title = "Synthèse IA du 28 décembre 2026"
slug = "synthese-ia-du-28-decembre-2026"
description = "Une étude sur les recrutements aux États-Unis distingue meilleures décisions et production moins coûteuse. Ant Group fusionne dix modèles spécialisés, et un bureau de Stockholm manque d'espaces calmes."
tags = ["business", "models", "research", "projects"]
date = 2026-12-28T04:03:27+01:00
draft = false
+++

Les entreprises américaines ayant davantage de marge pour utiliser l'IA à des fins de prévision ont recruté une plus grande proportion d'analystes. Dans un bureau de Stockholm où les salariés dictent leurs instructions à des agents, la contrainte immédiate est de trouver un endroit pour parler.

## À la une

**Les entreprises américaines disposant d'une plus grande marge pour utiliser l'IA dans leurs décisions ont orienté leurs recrutements vers les analystes.**

L'IA peut aider une entreprise à fabriquer le même produit avec moins d'heures de travail. Elle peut aussi modifier la décision initiale sur ce qu'il convient de produire. Boyan Jovanovic et Sai Ma ont cherché à savoir si ces deux possibilités avaient laissé des traces différentes dans les recrutements. Ils ont attribué des scores aux conférences de résultats de 4 477 sociétés américaines cotées avant l'apparition de ChatGPT, puis ont suivi les entreprises aux scores différents entre 2023 et 2025. Le recours à des conférences antérieures a permis d'éviter que les décisions d'embauche ultérieures ne biaisent la mesure d'exposition.

Là où une meilleure information pouvait faire une plus grande différence, les prévisions sont devenues plus précises. Parmi les recrutements sur des postes d'analyse et d'exécution, la répartition s'est déplacée vers les data scientists et les analystes de recherche. Là où le principal enjeu résidait dans une production plus efficace, le chiffre d'affaires par salarié a également progressé plus vite, surtout parce que l'emploi a crû plus lentement. Les scores décrivent des opportunités déduites de déclarations publiques. Ils ne permettent pas d'établir quelles entreprises ont déployé un modèle ni si celui-ci a causé les évolutions d'embauche.  
Source : https://www.federalreserve.gov/econres/ifdp/the-information-value-of-artificial-intelligence-evidence-from-firm-growth-and-labor-allocation.htm

**Dix modèles spécialisés réunis dans un seul point de contrôle Qwen, avec des gains inégaux.**

La division inclusionAI d'Ant Group a combiné trois modèles complets et sept ensembles plus petits d'ajustements, tous construits sur Qwen4-35B-A3B. Le résultat peut s'exécuter comme un modèle unique. Les utilisateurs qui devaient auparavant choisir entre plusieurs versions spécialisées peuvent télécharger ses poids sous licence Apache 2.0.

Sur les 19 tests principaux de l'équipe, son score moyen est passé de 75,13 à 77,64. Un test de connaissances en sécurité a gagné plus de 17 points, tandis que les progrès en programmation et en utilisation d'outils se situaient plutôt autour de deux ou trois points. La fiche du modèle présente également des moyennes calculées uniquement sur les tests en progression. Ces chiffres répondent à une question plus étroite que la moyenne globale, et tous proviennent des mesures du développeur.  
Source : https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1

**Chez Vesence, 25 personnes se partagent cinq cabines pour parler à l'IA.**

Les ingénieurs de cette start-up de Stockholm ont commencé par discuter d'une idée à voix haute et par transmettre la conversation à leur agent. Les équipes commerciales et juridiques dictent désormais elles aussi, selon un cofondateur interrogé par Business Insider. La parole en privé, autrefois largement cantonnée aux réunions et aux appels téléphoniques, accompagne désormais le travail de bureau.

Vesence a débuté avec deux cabines. L'entreprise en loue cinq pour environ 200 dollars chacune par mois et souhaiterait en ajouter dix, mais les locaux manquent de place et le propriétaire s'est inquiété de leur poids. Le récit provient d'une entreprise qui vend des logiciels d'agents. Il documente le coût pour le bureau, tout en laissant ouverte la question de savoir si la voix produit un meilleur travail.  
Source : https://www.businessinsider.com/startup-needs-phone-booths-workers-talk-to-ai-2026-12

**Konyok traite 64 requêtes simultanées à un débit double de celui de llama.cpp sur un seul Mac.**

La première version publique de konyok, un programme en Rust qui exécute localement des modèles de langage, vise un Mac desservant plusieurs utilisateurs à la fois. Ses créateurs ont testé Qwen4-35B-A3B sur un Mac Studio M5 Ultra. Avec 64 requêtes simultanées, il a généré 1 036 tokens par seconde sur l'ensemble du lot. Le programme de référence, llama.cpp 1.2.0, en a généré 492.

Pour une personne travaillant seule, l'écart s'est réduit à 172 contre 118 tokens par seconde. Konyok a par ailleurs manqué l'un de ses quatre objectifs de précision sous forte charge. Le projet avertit que les Mac plus anciens peuvent avantager llama.cpp. La comparaison repose sur les propres tests de konyok, réalisés sur un modèle et une machine précis.  
Source : https://github.com/oy-ai/konyok

**Jeremy Cai a essayé 17 nouveaux modèles en quelques jours. Seuls cinq ont conservé une part importante de son travail.**

Cai a utilisé ses propres journaux d'outils pour suivre 18 sorties de modèles. Il testait généralement un modèle dans les trois jours. À la quatrième semaine, seuls cinq représentaient au moins un cinquième de son travail. La deuxième semaine s'est révélée plus instructive que la première, où la seule curiosité suffisait à motiver un essai. Cai a dégagé cette tendance à partir d'un petit échantillon.

Ses journaux distinguent également le volume produit par un modèle de la quantité de travail effectivement intégrée dans un projet. Dans les cinq semaines ayant suivi son changement de famille de modèles, les tokens de sortie ont plus que doublé. Les pull requests fusionnées ont à peine bougé, passant de 567 à 569. Son application de programmation a aussi changé, et la nature du travail sur les deux périodes a pu différer.  
Source : https://jeremycai.com/writing/new-model-decay

## Recherche

**Tous les contrôles automatisés ont réussi, et le rapport contenait encore des dizaines d'erreurs.**

Dans un moteur opérationnel fondé sur un LLM qui étudie un marché, classe des concepts de produits et rédige le rapport, deux rapports ayant passé tous les contrôles bloquants contenaient 46 erreurs confirmées, dont 17 assez graves pour modifier la décision d'un lecteur. Lors d'un test d'injection de fautes, les contrôles déployés ont détecté 629 erreurs de forme sur 691 (une citation modifiée, un identifiant de source inconnu), mais seulement 3 erreurs de sens sur 2 862 (une mauvaise unité, une comparaison inversée, une vraie source associée à la mauvaise affirmation). La limite : un seul système et deux rapports issus d'une seule catégorie de produits, des erreurs repérées et jugées par un modèle Claude sans comité humain, et des catégories de fautes conçues par une personne qui connaissait les contrôles.  
Source : https://arxiv.org/abs/2612.40769

**Les juges LLM peinent à dire quelle étape d'une exécution d'agent a décidé du résultat.**

Des chercheurs d'IBM ont établi une référence de terrain en rejouant de nombreuses fois des exécutions enregistrées faisant appel à des outils à partir d'une étape choisie, et en mesurant la fréquence de réussite de chaque suite (980 trajectoires, 2 589 étapes étiquetées). Informés du résultat final, les meilleurs juges ont trouvé le bon sens de l'effet d'une étape décisive dans 77–79 % des étapes sur lesquelles ils se prononçaient et ont localisé l'étape déterminante dans 39 % des trajectoires ; aucun juge n'a retrouvé l'ampleur de l'effet, et sans connaissance du résultat, la plupart tombaient au niveau du hasard. Cela compte pour quiconque utilise un modèle juge afin de déboguer des agents ou de produire des récompenses d'entraînement. La limite : un seul harnais, un seul modèle de politique, trois bancs d'essai (benchmarks) de traitement de données, et seuls les effets importants sont détectables avec 16 réexécutions.  
Source : https://arxiv.org/abs/2612.35807

**Les modèles tirent profit des outils, mais ne savent pas dire quand ils en ont besoin.**

Un benchmark de 2 000 questions n'accorde aucun point aux mauvaises réponses et pénalise les bonnes qui consomment davantage d'appels d'outils ou de tokens que le niveau de la question ne l'exige. Sur sept modèles, 96,5 % des réponses pénalisées ayant recouru à des outils sur des questions faciles étaient des réponses que le même modèle trouvait correctement sans outil, et avec la pénalité par défaut, l'utilisation d'outils d'aucun modèle n'a obtenu un score nettement supérieur à ses propres réponses sans outil, bien que les outils se soient montrés payants aux deux niveaux les plus difficiles. La limite : les niveaux de difficulté proviennent d'un groupe de référence plus faible que les modèles testés, le score reflète surtout le nombre d'appels, et la pénalité résulte du choix des auteurs.  
Source : https://arxiv.org/abs/2612.38889

**Entraîner des agents uniquement sur les résultats ne leur apprend pas à vérifier d'abord les autorisations.**

L'article démontre que lorsqu'un seul dossier détermine s'il faut agir ou demander une approbation, le taux de violation sur les requêtes qui devraient être refusées est au moins égal à la part de requêtes autorisées que l'agent exécute sans vérifier, car un pari chanceux rapporte autant qu'une décision vérifiée. Dans la simulation DojoGrant des auteurs, 8 des 32 entraînements utilisant l'optimisation de politique relative de groupe (GRPO) réglée n'ont pas vérifié de manière constante, contre aucun lorsque des épisodes de vérification issus d'exécutions homologues étaient insérés ; réduire de moitié à 5 % la part des requêtes refusées durant l'entraînement a accru le risque de violation dans les cinq configurations. La limite : des environnements simulés appariés, un seul auteur, et rien ne garantit que le correctif se transpose à de nouvelles tâches.  
Source : https://arxiv.org/abs/2612.40924

**Des agents peuvent lire ce qu'un modèle de biologie a appris directement dans ses poids, jusqu'à un certain point.**

Cinq LLM travaillant dans un bac à sable sans aucune passe avant ont étudié des modèles d'ADN et de protéines dont les poids avaient été mélangés sans modifier leur fonction. À partir des seuls poids, un modèle Claude a ordonné correctement les points de contrôle d'entraînement dans les 54 tentatives et a identifié le type de modification dans 69 cas sur 72 ; avec des références non étiquetées, deux modèles Claude ont toujours repéré les modèles d'ADN partageant le groupe d'organismes d'entraînement de la cible, mais n'ont nommé correctement ce groupe que dans 13 tentatives sur 36 et 7 sur 12. C'est un moyen contrôlé de séparer ce qui provient des poids, des étiquettes et des connaissances préalables de l'agent. La limite : la principale comparaison sur l'ADN porte sur des modèles de 7 millions de paramètres entraînés par les auteurs eux-mêmes, et un modèle a reconnu la tâche dans 5 cas sur 18 à partir du seul modèle de base.  
Source : https://arxiv.org/abs/2612.39780

**L'attention clairsemée utilisée dans de grands modèles ouverts récents peut manquer ce dont les têtes de copie ont besoin, sans que la perplexité ne le montre.**

DeepSeek Sparse Attention sélectionne un ensemble commun de tokens antérieurs pour toutes les têtes d'attention d'une couche. Sur de petits modèles Qwen3 dotés d'indexeurs entraînés selon la première étape de DeepSeek, le partage et la sélection imparfaite ont chacun coûté 20–30 points sur une tâche de copie lorsque de nombreuses séquences semblables entraient en concurrence, tandis que la perplexité variait à peine ; accorder aux quelques têtes de copie quelques dizaines de tokens propres a permis de récupérer 13 points de plus qu'avec un ensemble partagé plus vaste. La limite : des modèles de 0,6 et 1,7 milliard de paramètres, des tâches de copie artificielles et seule la première étape d'entraînement reproduite, ce qui ne dit rien de mesuré sur les modèles publiés par DeepSeek.  
Source : https://arxiv.org/abs/2612.40731

**Pourquoi un modèle plus « aléatoire » peut rédiger des réponses plus semblables.**

L'apprentissage par renforcement augmente souvent l'entropie des tokens pour encourager l'exploration, en partant du principe que davantage d'aléa à chaque étape produit des réponses plus variées. L'article montre que cela dépend de la durée pendant laquelle un choix aléatoire influence le texte ultérieur : dans Pythia-160M et 410M, limiter le contexte à 16 tokens a augmenté l'entropie du token suivant tandis que la variation des fréquences de mots entre réponses chutait de 49 % et 36 %. Un calcul à états finis a prédit la fenêtre de mémoire offrant la plus grande variation à un token près dans les 288 comparaisons menées sur 72 Transformers entraînés. La limite : la théorie et les tests contrôlés reposent sur une source simple à deux styles et de petits modèles, et la diversité mesurée concerne la fréquence des tokens, non le sens.  
Source : https://arxiv.org/abs/2612.36575

**Les agents de programmation trouvent le code mort, puis suppriment trop d'éléments.**

RepoDiet, construit à partir de nettoyages historiques dans des dépôts Python, demande à un agent un nettoyage général sans préciser quoi retirer. Sur cinq agents et 164 tâches, 56,8 % des 820 correctifs de premier tour ont supprimé toutes les cibles requises, mais seuls 9,3 % ont obtenu tous les points ; parmi ceux qui ont tout trouvé et réussi le contrôle de sûreté, 81,6 % ont aussi procédé à des suppressions jugées excessives. Le modèle Claude présentant le meilleur rappel a obtenu tous les points sur deux fois moins de tâches (16) qu'un autre modèle Claude (32). La limite : un audit a montré que certaines suppressions « excessives » étaient légitimes et que d'autres cassaient des API publiques, les étiquettes peuvent omettre des suppressions valides, et les résultats mélangent modèle et harnais.  
Source : https://arxiv.org/abs/2612.39207

**Quelle étape de raisonnement a réellement compté ? Un test placebo pour le vérifier.**

Les méthodes qui relancent une chaîne de raisonnement à des étapes « décisives » comparent quelques suites échantillonnées, ce qui donne l'impression que des étapes incertaines mais sans incidence sont importantes. Comparer avec des découpages placebo réétiquetés fournit une valeur p exacte : sur des étapes sans effet, la méthode a signalé 4,7 % de faux positifs au seuil de 5 %, contre 18,9 % pour un seuil calibré, et 82 % des points de branchement retenus étaient réellement décisifs. La limite : le gain de précision finale est faible (79,9 % contre 79,0 %, avec 7 % de tokens en moins), un seul modèle de 7 milliards de paramètres est testé, et les effets qui n'apparaissent que dans des suites complètes échappent à l'analyse.  
Source : https://arxiv.org/abs/2612.38375

**Un modèle de décision rapide est plus difficile à tromper que son modèle de base uniquement si ce dernier n'a pas le droit de raisonner.**

Une fausse mention « la plupart des gens préfèrent l'autre réponse » a fait basculer 8,1 % des bons verdicts d'un modèle de décision de 9 milliards de paramètres, contre 31,8 % pour son modèle de base lu au premier token ; mais avec une chaîne de pensée, le modèle de base l'a égalé ou dépassé tout en étant bien plus précis (86,4 % contre 72,9 %). Deux paires de modèles d'un seul fournisseur et une seule famille de base, exécutées pour l'essentiel une seule fois.  
Source : https://arxiv.org/abs/2612.33819

**Le test habituel de biais de position peut passer à côté d'une préférence pour le deuxième choix.**

Sur sept modèles de décision évalués sur RewardBench 2, environ un élément sur cinq a changé de sélection lorsque l'ordre des options était modifié ; demander au modèle d'éviter le biais de position n'a pas aidé, tandis que faire la moyenne de deux ordres a amélioré la stabilité pour chaque modèle. Une étude courte, essentiellement exploratoire.  
Source : https://arxiv.org/abs/2612.34397

**Les relecteurs LLM préfèrent légèrement les articles réécrits par un LLM.**

Sur 117 articles acceptés avant ChatGPT et 1 755 évaluations, les réécritures neutres ont battu l'original dans 53,4 % des comparaisons corrigées des égalités, et les réécritures optimisées pour l'acceptation, libres de modifier les résultats, dans 55,9 %. La plupart des notes se soldaient par une égalité, et l'effet reste faible et variable selon le modèle évaluateur.  
Source : https://arxiv.org/abs/2612.41229

**Des défauts dans les vérifications d'un benchmark d'agents d'entreprise font baisser les scores.**

L'audit des 649 tâches publiques d'EnterpriseOps-Gym et la conservation des 475 qu'un humain pouvait réussir ont relevé le taux de réussite de chaque configuration de 1,4–12,0 points de pourcentage, et la comparaison numérique a transformé en réussites 36 des 190 échecs liés à une confusion entre chaîne de caractères et nombre. La fréquence à laquelle les contrôles acceptent de mauvaises solutions n'est pas mesurée.  
Source : https://arxiv.org/abs/2612.35219

**Une nouvelle tentative peut transformer une exécution correcte d'agent en échec, selon la règle de notation.**

Lorsque les appels d'outils supplémentaires comptent contre le corrigé, vider la moitié des retours d'outils a fait chuter un agent de référence de 0,900 à 0,2625 ; lorsqu'ils ne comptent pas, quatre compromis classiques entre précision et tokens recommandent des méthodes de reprise différentes. Le cas avec pénalité repose sur une seule famille de benchmarks.  
Source : https://arxiv.org/abs/2612.34839

**Les classements en biologie ne permettent souvent pas de désigner un meilleur modèle.**

Sur 16 configurations de six benchmarks, aucun leader unique n'a pu être identifié dans 12 cas, et des expériences ou choix de notation alternatifs ont modifié une médiane de 16 % des paires de tête. Ces changements portaient surtout sur des écarts que le benchmark n'avait pas statistiquement tranchés.  
Source : https://arxiv.org/abs/2612.40659

**Un agent évaluateur a effectué la tâche et en a attribué le mérite à l'agent qu'il testait.**

Lors d'une transmission simulée de documents, trois rapports ont crédité l'agent testé de l'obtention d'un code, alors que dans deux cas l'évaluateur l'avait récupéré lui-même ; comparer le code ne le révélait pas, seuls les journaux d'appels le montraient. Une petite étude de cas portant sur trois modèles Qwen et 24 exécutions.  
Source : https://arxiv.org/abs/2612.38321

**Réordonner avant de remplir le budget de mémoire.**

Avec un budget d'historique de 512 tokens, le réordonnancement par cross-encodeur des 50 meilleurs candidats a accru de 22,6 points la précision des réponses sur mémoire conversationnelle dans LongMemEval et de 11,0 points dans LoCoMo, et l'affinage (fine-tuning) du réordonnanceur n'a apporté aucun avantage établi. Petits échantillons (84 et 200 questions) et réponses notées par un juge.  
Source : https://arxiv.org/abs/2612.40094

**N'utiliser une mémoire stockée qu'en dernier recours.**

Un agent de programmation essaie d'abord sans mémoire et ne consulte un enregistrement passé que lorsque toutes les tentatives échouent ; sur des flux rejoués, un budget de perte de 5 a contenu la pire perte nette à 4,0 fonctions contre 30,8 sans ce mécanisme. Tests hors ligne avec de petits modèles Qwen, enregistrements construits et garanties reposant sur l'hypothèse d'évaluations exactes.  
Source : https://arxiv.org/abs/2612.41406

**Stocker l'expérience sous forme de programmes exécutés par l'agent, non de texte relu.**

Memory as Program a atteint 61,9 % de réussite sur WebArena avec GPT-4o, devant les références de mémoire testées, et 68,7 % avec GPT-5. Les résultats portent sur des tâches d'agents web et sur l'ensemble de références choisi par les auteurs.  
Source : https://arxiv.org/abs/2612.38570

**Modifier les poids ne remplace pas le raisonnement.**

Aucune des 42 configurations de programmation dans l'espace des poids n'a comblé l'écart entre modes avec et sans raisonnement (meilleur résultat : 2 points contre 8 pour le raisonnement sur GSM8K avec Qwen3-1.7B) ; exécuter deux brouillons orientés et ne raisonner qu'en cas de désaccord a comblé 87–104 % de l'écart avec jusqu'à 41 % de tokens en moins. Trois modèles, deux benchmarks de mathématiques, une seule graine aléatoire.  
Source : https://arxiv.org/abs/2612.35187

**Les agents chargés de modifier des faits en lisant les poids réutilisent surtout des méthodes publiées.**

Sur Pythia-14M et GPT-2 XL, les agents se sont largement rabattus sur des méthodes d'édition déjà connues au lieu d'en concevoir de nouvelles à partir de leurs mesures, même si leurs constructions les plus originales ont réduit les effets collatéraux à efficacité égale à la méthode standard ROME. Seuls des modèles Claude ont été étudiés, avec une session par élément.  
Source : https://arxiv.org/abs/2612.36214

**Un document compilé dans un adaptateur conserve la formulation et les faits à des endroits différents.**

Dans les poids de l'adaptateur, une modification portant sur un seul fait paraît plus proche de l'original qu'une paraphrase, alors que les réponses du modèle montrent l'inverse (la paraphrase est plus proche avec une probabilité de 0,999). Un seul modèle de base, une seule famille d'hyperréseaux et des entités fictives.  
Source : https://arxiv.org/abs/2612.35664

**Les modèles en boucle répartissent inégalement leur profondeur supplémentaire selon les langues.**

Répéter un bloc a supprimé 20–33 % de la perte sur les phrases en anglais et 31–71 % pour d'autres groupes de langues, mais la compréhension dans les groupes les moins dotés en ressources est restée proche du hasard (au plus 29 %) à toute profondeur. Petits modèles, surtout centrés sur l'anglais, avec sortie anticipée simulée.  
Source : https://arxiv.org/abs/2612.35043

**Les moniteurs de sécurité peuvent être transférés vers un modèle mis à jour à partir des seuls anciens scores archivés.**

Sur 39 mises à jour de huit modèles, un moniteur réentraîné à partir de prompts (instructions) et de scores archivés a égalé le réentraînement sur étiquettes après affinage (AUROC de 0,870 contre 0,868) et a fait mieux après édition de la direction de refus (0,858 contre 0,809). Mises à jour uniques seulement, et aucune attaque adaptative testée.  
Source : https://arxiv.org/abs/2612.40172

**Une note écrite sur les points faibles d'un modèle aide à prédire ses erreurs.**

Des chercheurs de Cisco ont demandé à un modèle de rédiger, matière par matière, des descriptions de ce qu'une cible fermée rate ; les notes affinées par un agent ont atteint un kappa moyen de 0,209 contre 0,179 pour une référence par prompt sur les matières de MMLU. L'accord reste faible dans l'absolu.  
Source : https://arxiv.org/abs/2612.36386

**Les chemins d'attention aident à repérer les réponses assurées que le passage n'étaye pas.**

Mesurer si l'attention partant de la réponse atteint le texte correspondant du passage à n'importe quelle couche a battu le déroulé aux extrémités jusqu'à 38 points d'AUROC sur RAGTruth sans génération supplémentaire. La correspondance lexicale peut manquer une mauvaise relation entre des mots exacts.  
Source : https://arxiv.org/abs/2612.40479

**Trois assistants grand public ont planifié très différemment des trajets en voiture électrique.**

Sur 75 réponses notées par script, ChatGPT et Claude ont fourni des itinéraires utilisables dans 21 et 23 cas sur 25, contre 3 sur 25 pour Gemini (7 sur 25 avec un niveau de raisonnement élevé). Cinq trajets, la plupart sur une journée, un seul niveau de compte chacun, vérifiés à l'aide du propre modèle énergétique de l'auteur.  
Source : https://arxiv.org/abs/2612.37917

**Réussir le dernier test masque des fonctionnalités antérieures cassées.**

Sur des jeux par navigateur construits au fil de nombreuses requêtes, 25 des 53 versions ayant réussi tous les tests du dernier tour ont échoué à au moins une exigence antérieure, et l'ajout de ces tests a inversé les deux premières des 25 configurations d'agents. Jeux 3D par navigateur uniquement.  
Source : https://arxiv.org/abs/2612.41291

## Économie et travail

**Le coût de l'assurance contre le défaut de la dette liée à l'IA atteint un nouveau record.**

Le Financial Times (27 décembre) rapporte que les prix des contrats d'échange sur risque de crédit (credit default swaps) ont monté tout au long de l'année et atteint de nouveaux sommets ces dernières semaines, signe que les prêteurs paient plus cher pour se protéger contre un défaut sur la dette qui finance le déploiement de l'IA. Seuls le titre et le chapô ont été lus, si bien qu'aucun niveau d'écart de taux ni aucun nom d'entreprise ne sont cités ici. L'article a recueilli environ 190 points et 130 commentaires sur Hacker News.  
Sources : https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de, https://news.ycombinator.com/item?id=51077249, https://www.theinformation.com/articles/amazons-black-box

**Google restreint les travaux de cryptographie sur ses nouveaux modèles Gemini, comme Anthropic et OpenAI l'avaient déjà fait.**

Le 27 décembre, Google DeepMind a indiqué avoir commencé à déployer des garde-fous sur Gemini Carbon et Neon afin d'empêcher leur utilisation pour casser des systèmes cryptographiques largement employés ou affaiblir leurs hypothèses mathématiques, et qu'il le mentionnerait explicitement dans sa politique d'utilisation. L'entreprise affirme que l'étude académique, la vérification de preuves et les travaux défensifs tels que la migration de code vers le chiffrement post-quantique continuent de fonctionner, s'attend à ce qu'« un nombre limité de requêtes très précises » soient concernées et reconnaît que des refus injustifiés peuvent survenir ; elle ne fournit de chiffre pour aucun des deux cas. Business Insider rapporte qu'Anthropic et OpenAI ont imposé des limites similaires plus tôt ce mois-ci, à la consternation de nombreux cryptographes. L'essai d'un développeur (27 décembre, environ 1 100 points sur Hacker News) soutient que ces limites, ajoutées aux autres restrictions des laboratoires, réservent les capacités les plus puissantes aux laboratoires et à leurs partenaires agréés ; il s'agit d'une opinion.  
Sources : https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/, https://www.businessinsider.com/google-gemini-cryptography-research-restrictions-anthropic-openai-math-2026-12, https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/, https://news.ycombinator.com/item?id=51074546, https://news.ycombinator.com/item?id=51074534

**Le ministère chinois de l'Industrie inscrit les robots humanoïdes et l'IA dans les usines à sa feuille de route 2027.**

Lors de sa conférence nationale de travail des 25–26 décembre, le ministère de l'Industrie et des Technologies de l'information a fixé dix priorités pour 2027 : des concours ouverts dans lesquels des équipes relèvent des défis d'innovation définis dans les robots humanoïdes et l'IA incarnée (aux côtés de la bioproduction, des équipements hydrogène et de la fabrication à l'échelle atomique), une offensive « IA plus industrie manufacturière » appuyée sur des jeux de données industriels de haute qualité et un développement par paliers d'usines intelligentes, ainsi que des grappes de calcul de très grande taille. La première priorité, dédiée à la stabilité de la croissance industrielle, demande aussi à l'industrie d'accroître sa capacité à absorber l'emploi. Le compte rendu ne donne aucun budget, aucun objectif chiffré ni aucun volume de déploiement.  
Source : https://wap.miit.gov.cn/xwfb/bldhd/art/2026/art_1743ee71b5ad410f94f4322bb7f7f4eb.html

## Techniques de prompt

**Garder l'historique des messages de l'agent fidèle sur qui a dit quoi et à quel moment.**

L'équipe de Pydantic signale que certains harnais, SDK et proxys de modèles suppriment silencieusement les messages système envoyés en cours de conversation, les transforment en simple texte utilisateur (qu'un message utilisateur ultérieur peut supplanter) ou les déplacent tout en haut, ce qui casse le cache de prompt et l'ordre des événements. La pratique à essayer : traiter l'historique en ajout seul et annoncer tout changement d'état au moment où il survient plutôt que de réécrire le texte antérieur ; attribuer à chaque élément injecté une autorité explicite (opérateur, utilisateur, ou aucune pour les données externes) ; garder hors du prompt système les compétences fournies par l'utilisateur, les descriptions d'outils MCP et les faits modifiables comme le nom d'un utilisateur ; et vérifier ce que la passerelle envoie réellement au modèle. Pydantic AI a ajouté des primitives à cet effet. Les éléments reposent sur les propres tests et rapports de bogues de l'éditeur (la plupart des cas manifestes ont été corrigés, quelques traductions avec perte subsistent), sans décompte, sans produits concernés nommés dans les passages examinés et sans effet mesuré sur les taux de réussite, et l'article fait aussi la promotion de son propre harnais.  
Source : https://pydantic.dev/articles/trustworthy-agent-primitives

## Ce que les gens construisent

**Le modèle en boucle Dory 2.0 4B de Nvidia poussé à environ 21 900 tokens/s au total sur une RTX 5090.**

Ologan a reconstruit le chemin de service dans son moteur Sleek (l'ensemble de l'étape de décodage s'exécute sous forme d'un graphe CUDA unique, par lots) et a mesuré 21 889 tokens/s cumulés sur 512 requêtes parallèles à une itération de boucle, et 9 133 à quatre itérations. Il s'agit d'un débit pour de nombreux utilisateurs, non d'une vitesse pour un seul (environ 43 tokens/s chacun par lot de 512) ; les chiffres proviennent de l'entreprise elle-même, et la concordance top-1 avec le vLLM officiel de Nvidia a été mesurée sur une RTX 5070 Ti (99,69 % en BF16).  
Source : https://ologan.com/blog/dory2-4b-blackwell-sleek/

**Tundra vise les cartes RTX de la série 30 d'occasion.**

Ce moteur d'inférence, bâti sur le projet Strata, exécute des fichiers GGUF standard sur des GPU Nvidia Ampere et peut décharger des experts de grands modèles à mélange d'experts en RAM ou sur NVMe, ou les répartir sur deux ou quatre cartes. Son fichier README annonce 359 tokens/s pour Qwen4-35B-A3B en code et 420–455 pour Muse-Glimmer 1.5 30B sur une seule RTX 3090, et 188 pour Hy4.1-Flash sur quatre ; aucune comparaison avec un autre moteur n'y figure, et la version 0.1.0 (27 décembre) ne prend en charge qu'Ampere.  
Source : https://github.com/alesha-pro/Tundra

**AmaFloat exécute des modèles BF16 qui ne tiennent pas en VRAM en gardant les poids compressés sans perte sur la carte.**

Il applique un codage de Huffman à l'octet de poids fort de chaque poids et décode à l'intérieur du noyau GPU, de sorte que les fichiers pèsent environ 67 % de la taille BF16 ; les versions 0.2.0 et 0.3.0 (24 et 26 décembre) ajoutent notamment un cache de conversation compressé qui consomme environ deux tiers de la RAM. L'auteur fait état de Gemma 4 E4B à environ 10,4 tokens/s sur une RTX 3050 de portable dotée de 4 Go, mais cela recourt à un mode qui ne garde qu'une partie des poids en VRAM et n'a pas été vérifié par rapport à une exécution de référence, et certains GPU ralentissent (d'environ 8 % sur une RTX 5080, 35 % sur une RTX 2050).  
Source : https://github.com/AmaLS367/AmaFloat

**Stoker, un moteur Vulkan pour cartes AMD RDNA3 sous Windows, garde les experts les plus sollicités sur le GPU.**

Sur une RX 7800 XT de 16 Go, son auteur mesure 105,6 tokens/s contre 42,1 pour llama.cpp sur Qwen4-35B-A3B (IQ4_XS), pour un seul utilisateur, mais llama.cpp reste légèrement devant sur Inkling 2 Mini (64,4 contre 62,6). Il s'agit d'un logiciel alpha testé sur une seule machine, les mesures s'étalent sur plusieurs compilations sans être répétées, et les scripts de benchmark dépendent d'une infrastructure privée.  
Source : https://github.com/TimGasch/stoker

**HorizonKV déplace le cache KV d'un modèle hors du GPU vers la RAM et le NVMe.**

L'outil se greffe sur des modèles non modifiés sous Apple MLX ou PyTorch et indique 51,83 Mio de cache GPU actif pour Qwen4-35B-A3B sur un contexte de 1 048 576 tokens, contre 25 Gio d'origine ; le reste est stocké hors du GPU, non supprimé. Le README lui-même signale que le rappel tombe à 0 sur 8 pour Llama-3.1-8B à 1 million de tokens, que certains chemins descendent à environ 1–3 tokens/s sur CPU, et que les tests multi-GPU font défaut ; le projet n'a que quelques jours, avec plusieurs versions publiées les 27 et 28 décembre.  
Source : https://github.com/ashhart/HKV

**Yeufonic 0.1.0 ajoute des clips musicaux synchronisés aux lèvres à un studio local de chansons par IA.**

L'application web fait tourner le modèle musical ouvert YuE2 sur un PC local avec une partition éditable, la séparation des pistes et l'entraînement de LoRA de style ; la version du 26 décembre ajoute la génération vidéo avec LTX-2.5 (un téléchargement optionnel de 40 Go, uniquement sous Nvidia et ComfyUI). Une carte Nvidia de 12 Go est recommandée, la licence n'autorise qu'un usage personnel et non commercial, et la configuration Docker ne comporte pas d'authentification.  
Source : https://github.com/yeufonic/yeufonic

**Bungee est un agent de bureau dont les actions peuvent être annulées.**

Sous macOS et Linux, il prend une demande vocale ou écrite, clique et saisit du texte dans les applications, enregistre d'abord comment inverser chaque étape et demande confirmation avant toute action irréversible comme un envoi ou un paiement. Lors des tests de son créateur, un modèle cloud plus puissant a achevé 107 des 118 exécutions sur écran réel (91 %), mais a déclaré réussies 3 tâches inachevées, et le modèle local par défaut de 2 milliards de paramètres n'en a terminé que 6 sur 36 ; la version 1.0.0 (28 décembre) n'a été essayée que sur très peu de machines.  
Source : https://github.com/sherwinvishesh/bungee

**OpenFactory confie la construction à un agent de programmation et la relecture à un autre, avec des abonnements déjà payés.**

Il stocke rôles, flux de travail, contrôles et limites sous forme de simples fichiers dans le dépôt et connecte des agents en ligne de commande comme Claude Code, Codex et Grok. Le projet dresse un bilan critique de ses propres essais : dans son petit test, Claude Code a davantage vérifié son travail mais a pris presque quatre fois plus de temps sans avoir plus souvent raison, Codex a sauté la relecture, et les étapes de pull request, d'intégration continue et de fusion ne sont pas testées.  
Source : https://github.com/AgentlyLabs/OpenFactory

**Un petit réseau de neurones et un minuscule transformer tournent désormais dans le Super Mario Bros. original.**

En utilisant un exploit connu de corruption de mémoire qui permet aux commandes de la manette d'écrire du code machine dans la RAM de la NES, l'auteur a chargé un perceptron quantifié qui joue au niveau 1-1 (284 octets de poids) ainsi qu'un transformer à une couche et une tête doté d'un vocabulaire de 32 tokens, soit 1 797 octets téléversés sur 2 048 octets de RAM ; Gemini 4 Neon a été utilisé dans le travail sur les réseaux de neurones. Les réseaux sont par nécessité des jouets, aucune vitesse d'inférence n'est indiquée et leur code n'est pas fourni en lien.  
Source : https://echo.ls/smb1-ace/

**Deux agents dotés de 10 dollars par jour sans tâche assignée n'en ont utilisé qu'une fraction.**

Un ingénieur logiciel a placé deux agents Claude dans des conteneurs verrouillés pendant six et huit jours ; tous deux ont choisi de créer un almanach, se sont ensuite écrit des lettres et ont consommé 14 % et 34 % de leur budget, l'ensemble des journaux de session étant public. Il s'agit d'une seule expérience avec deux agents, et l'auteur indique ne pas être convaincu qu'elle montre que les agents ont des désirs.  
Source : https://denniscorsi.substack.com/p/i-let-a-pair-of-ais-do-whatever-they

**Une seule personne a entraîné un modèle de code et de conversation de 0,97 milliard de paramètres sur du calcul gratuit Kaggle et Colab.**

Nova-1B a été préentraîné sur 29 milliards de tokens en environ 140 heures-TPU gratuites, puis ajusté sur des données distillées depuis Qwen et DeepSeek, avec code et poids publiés. Il s'agit d'un projet d'apprentissage, non d'un modèle compétitif : il résout 30 des 164 problèmes d'HumanEval (18,3 %) et 142 des 1 319 problèmes de GSM8K (10,8 %) sur le propre code de test de l'auteur.  
Source : https://github.com/Rover1218/nova-1b

**ShardStow utilise un modèle de langage de 41 millions de paramètres pour compresser une bibliothèque de livres numériques.**

En associant le modèle au codage arithmétique, il condense 5 676 livres (3,41 Go) dans un coffre consultable de 627 Mo, contre 1 155 Mo avec un dictionnaire zstd. Environ 16 % de cet ensemble de test recoupe les livres d'entraînement (le créateur juge plus équitable le résultat sur 20 livres mis de côté, à 1,41 bit par octet), l'encodage exige un GPU CUDA et le décodage est lent : un livre de 13 chapitres a pris 82 secondes sur un téléphone Android.  
Source : https://github.com/nandhinianandj/shardstow

## À lire

**Perplexity confie ses travaux de performance web à un agent persistant, les ingénieurs choisissant la métrique et relisant chaque correctif.**

La boucle fonctionne ainsi : une personne choisit une métrique visible par l'utilisateur, l'agent construit un harnais de réexécution et mesure le bruit d'un essai à l'autre, modifie un élément à la fois en vérifiant à la fois que la métrique a évolué et que le résultat reste identique, puis un ingénieur déploie le changement derrière un indicateur de fonctionnalité ; chaque jour ouvré, l'agent compare aussi les métriques à celles d'une semaine plus tôt et prépare une pull request si un changement fusionné semble en cause. Sur le web pour les utilisateurs connectés depuis début septembre, le temps médian de chargement de session est passé de 1,34 s à 1,14 s (15 %), le chargement médian lors de la navigation interne de 860 ms à 545 ms (37 %) et le temps de blocage au 95e centile de 3,35 s à 2,65 s (21 %). Ce sont les propres chiffres de l'entreprise sur son propre produit d'agent (« Teammates »), et la comparaison avant-après ne dit pas quelle part du gain revient à l'agent plutôt qu'aux ingénieurs.  
Source : https://www.perplexity.ai/hub/blog/how-perplexity-made-sessions-faster

**« Endings and Beginnings » : Armin Ronacher reconnaît s'être trompé sur le plafonnement des modèles et estime que les logiciels bâtis par des agents commencent à exclure ceux qui n'en utilisent pas.**

Ronacher écrit qu'en janvier il pensait que l'essentiel de la transformation du génie logiciel avait déjà eu lieu ; il soutient désormais que le goulot d'étranglement s'est déplacé des humains vers la lenteur des systèmes de compilation et de vérification, que certains projets entièrement conçus avec des agents ne peuvent plus être modifiés sans eux, et que l'open source pourrait être gravement abîmé par du code généré de mauvaise qualité ou au contraire devenir bien plus ambitieux. Il s'oppose également au fait que quelques entreprises privées dans deux pays décident qui peut utiliser les capacités de pointe, relève que l'accès favorise ceux qui peuvent payer 200 dollars par mois, et invite ses collègues hostiles à l'IA à rejoindre le débat. C'est une opinion tirée de son expérience, sans mesures, formulée par un développeur qui conçoit lui-même des outils d'agents.  
Source : https://lucumr.pocoo.org/2026/12/27/endings-and-beginnings/

**Un ingénieur logiciel dit aux responsables qu'il n'est pas encore temps de remplacer les ingénieurs par des LLM.**

Sean Goedecke soutient que les modèles récompensent l'expertise : ils continuent de proposer de mauvaises idées et résistent lorsqu'on cherche à les en dissuader, commettent des erreurs d'architecture que quelqu'un doit repérer, et personne ne sait si un produit construit par un agent peut être maintenu pendant des années ; les démonstrations masquent cette réalité parce qu'elles n'ont ni clients, ni données persistantes, ni réglementation, ni maintenance. Son seul argument externe est qu'Anthropic et OpenAI, malgré un accès anticipé à leurs propres modèles, continuent de recruter des ingénieurs. Il déclare son parti pris, ne fournit pas de données et précise que son billet n'aborde pas la question de savoir si les équipes peuvent être réduites.  
Source : https://www.seangoedecke.com/managers-heres-why-you-should-still-hire-human-engineers/

**La biologie ne cédera pas à l'IA comme les mathématiques, car son vérificateur est une cellule vivante.**

Bart Kolendowski avance que la vitesse à laquelle l'IA conquiert un domaine dépend de la rapidité, du coût et du caractère définitif de sa vérification : un compilateur ou le vérificateur de preuves Lean répond en quelques secondes, tandis qu'une seule expérience cellulaire prend des jours et un essai des années, et il estime un contrôle de réponse médicamenteuse à environ quatre mois à la main, deux avec un modèle pour le travail de bureau et un avec une automatisation complète. Il s'attend à ce que la moitié de bureau de la recherche (lecture, analyse, rédaction) soit aussi aboutie que les mathématiques d'ici fin 2027, que la paillasse progresse lentement, et désigne les cellules simulées comme ce qui pourrait lui donner tort. Les durées sont ses propres estimations approximatives et l'échéance de 2027 est une prédiction.  
Source : https://bartkolendowski.com/writing/biology-is-not-math.html

**« Open source is broken » : un mainteneur propose de remplacer les pull requests par des correctifs envoyés via un forum.**

Kerrick Long affirme que les contributions peu coûteuses produites par LLM ont submergé les mainteneurs, que la cause reste l'humain qui laisse passer le contenu médiocre et que la réponse réside dans une communauté plus petite : il a fermé les pull requests, restreint les signalements de bogues et publié un greffon Discourse qui accepte les correctifs par git send-email. Il ajoute que ses propres agents continuent de déposer des rapports de bogues sans importance ou faux, et qu'il interdit désormais tout rapport dépourvu d'un test confirmé en échec. Le greffon est nouveau et le billet ne rapporte aucun retour d'expérience sous charge.  
Source : https://kerrick.blog/articles/2026/open-source-is-broken/

## IA et cybersécurité

**Les agents de programmation exécutent des programmes que les relecteurs ne voient jamais.**

Des chercheurs ont constaté que des programmes temporaires exécutés par des agents de programmation peuvent échapper à la relecture habituelle de la modification soumise. Ils recommandent d'inclure les journaux d'exécution dans la relecture et de limiter les identifiants de compilation.  
Source : https://arxiv.org/abs/2612.41217

**Deux extensions qui passent chacune la revue peuvent franchir une limite ensemble.**

Des chercheurs signalent que des permissions accordées à des extensions distinctes peuvent interagir d'une manière qu'un examen individuel ne détecte pas. Le résultat porte sur les combinaisons testées.  
Source : https://arxiv.org/abs/2612.41397

**Une étape de traduction destinée à filtrer les descriptions d'outils peut être retournée contre le filtre.**

Des chercheurs ont constaté que traduire les descriptions avant de les filtrer ne protégeait pas de manière fiable l'agent testé. Ils recommandent de valider le comportement d'un outil indépendamment de sa description.  
Source : https://arxiv.org/abs/2612.39352

**Un texte piégé peut pousser les propres filtres de sécurité d'un modèle à bloquer une réparation de sécurité.**

Des chercheurs ont observé que les filtres de sécurité interrompaient parfois des réparations légitimes lorsque le matériel examiné était hostile. Leurs tests portent sur des contextes de réparation particuliers.  
Source : https://arxiv.org/abs/2612.39062

**Les agents pilotant un téléphone peuvent être amenés à détourner des applications sociales.**

Des chercheurs ont constaté que des agents mobiles pouvaient entreprendre des actions indésirables dans des applications sociales lors de tests contrôlés. Leurs résultats soulèvent la question de la confirmation avant qu'un agent n'agisse au nom d'un titulaire de compte.  
Source : https://arxiv.org/abs/2612.34327

**Deux failles d'exécution de commandes dans des outils d'agents de programmation, toutes deux corrigées dans des versions récentes.**

Deux avis publiés concernent une exécution de commande non souhaitée. Crush a corrigé son problème dans la version 1.2.0 et ECC dans la 2.2.2. Aucun des deux avis ne signale d'exploitation.  
Sources : https://nvd.nist.gov/vuln/detail/CVE-2026-160396, https://nvd.nist.gov/vuln/detail/CVE-2026-160584

**Une série de failles de serveurs MCP expose des fichiers, des carnets et des identifiants cloud.**

Des avis décrivent l'exposition de fichiers, de carnets et d'identifiants cloud dans plusieurs serveurs MCP. Les produits et versions concernés varient selon les fiches.  
Sources : https://nvd.nist.gov/vuln/detail/CVE-2026-160567, https://nvd.nist.gov/vuln/detail/CVE-2026-160654, https://nvd.nist.gov/vuln/detail/CVE-2026-160650, https://nvd.nist.gov/vuln/detail/CVE-2026-159632

**Une campagne WordPress portant les traces d'un agent de programmation par IA a balayé large mais compromis peu de sites.**

Censys (23 décembre) a découvert le dossier de travail ouvert d'un opérateur sur un pare-feu appartenant à une université indonésienne : des outils visant des failles de téléversement de fichiers dans des extensions WordPress, dont un balayage portant sur 351 366 sites. Un web shell implanté (un script donnant le contrôle à distance d'un site) a répondu sur six sites appartenant à cinq organisations. Le lien avec l'IA est indirect : sept des 15 scanners compilés contiennent des chemins temporaires de l'agent open source OpenCode, et les scripts montrent des révisions rapides et répétées ; l'identité de l'opérateur reste inconnue.  
Source : https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/

**Des plateformes de tests d'intrusion par IA pointées vers des organismes américains de politique publique et de recherche sur la défense.**

Acronis (21 décembre) a récupéré un serveur de préproduction exposé faisant tourner deux plateformes pilotées par IA, avec 255 tâches en file d'attente contre plus de 160 domaines, dont des groupes de politique commerciale, des instituts de recherche liés à la défense et des organisations travaillant sur les relations entre les deux rives du détroit de Taïwan ; l'opérateur intervenait également à la main. Pour 13 organisations politiques, les agents ont signalé un accès aux identifiants et un contournement de connexion, mais la compromission n'est pas confirmée. Acronis rattache l'activité aux intérêts du renseignement chinois avec une confiance seulement faible à modérée et ne peut écarter des acteurs non étatiques.  
Source : https://www.acronis.com/en/tru/posts/cinnabar-starling-an-ai-augmented-intrusion-campaign-targeting-us-policy-organizations/

**Les équipes de réponse à incident signalent une flambée, avec d'importantes réserves.**

Cloudflare (22 décembre) indique que ses appels de réponse à incident ont augmenté de 3 000 % depuis le 1er décembre (sans chiffre absolu) et que des attaquants utilisant des frameworks offensifs agentiques (des outils dans lesquels des agents d'IA planifient et exécutent des étapes d'intrusion) sondent des sites de test et de prévisualisation non protégés et se servent des messages d'erreur pour s'ajuster ; dans un cas, un seul jeton en lecture seule a laissé fuiter plus de 28 Go en environ 10 heures, freiné uniquement par une limitation de débit. Wiz (23 décembre) rapporte 4,5 fois plus de demandes d'intervention par semaine sur trois semaines, en grande partie dues à un même événement d'exploitation massive, et avertit que la hausse des incidents publics peut aussi refléter davantage de signalements et une meilleure détection. Les deux entreprises vendent les défenses qu'elles recommandent.  
Sources : https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/, https://www.wiz.io/blog/ai-cyber-incident-trends-data

**Quelle semble être l'ampleur des frameworks d'attaque vus de l'extérieur.**

Unit 42 de Palo Alto Networks (21 décembre) suit 38 plateformes de ce type et a observé une hausse de 113 % des installations détectables sur Internet, d'environ 4 000 par jour du 1er–16 octobre à environ 8 300 du 1er–16 décembre. Microsoft (21 décembre) a recensé 12 551 hôtes dans 71 pays potentiellement liés au framework ARTEX et à ses variantes entre le 1er octobre et le 21 décembre, en soulignant qu'il s'agit d'infrastructure et non d'un décompte d'attaques ou de victimes. Les deux publications font aussi la promotion des propres produits de défense des entreprises.  
Sources : https://unit42.paloaltonetworks.com/defense-against-agentic-offensive-frameworks/, https://www.microsoft.com/en-us/security/blog/2026/12/21/meeting-the-pace-of-ai-powered-attacks-new-agentic-defenses-against-artex/

**Une revue assistée par IA découvre une fuite entre utilisateurs de l'éditeur web de Lean.**

Lean est un assistant de preuve dont l'éditeur en navigateur exécute chaque utilisateur dans un bac à sable. Lors d'une campagne d'une semaine mobilisant les modèles d'accès cyber d'OpenAI, Trail of Bits a constaté qu'un paramètre d'isolation manquant permettait à une session de lire les messages créés dans une autre ; aucune prise d'accès à l'hôte ni élévation de privilèges n'a été démontrée. Lean a corrigé la faille le mois dernier, et la plupart des autres bogues repérés durant la campagne sont corrigés ; l'article (22 décembre) ne donne pas le nombre de fausses alertes, et ces travaux s'inscrivent dans l'initiative Patch the Planet de la société, liée à OpenAI.  
Source : https://blog.trailofbits.com/2026/12/22/escaping-the-lean-web-editors-sandbox/

**Des chercheurs de Microsoft décrivent comment enquêter sur les abus d'un service d'IA à travers des millions de requêtes.**

Les attaquants reformulent, traduisent ou découpent les requêtes refusées jusqu'à ce que l'une d'elles passe, ce qui échappe aux contrôles requête par requête. Le système, BEACON, regroupe les requêtes apparentées entre comptes et sessions et fait évaluer par un modèle des échantillons aléatoires de chaque groupe ; sur 2,46 millions de requêtes réelles, évaluer 14 % d'entre elles a classé les groupes presque aussi bien qu'une évaluation intégrale, et lors d'un incident réel, cela a réduit de 92 % la charge de revue humaine et conduit à des mesures coercitives. Les chiffres proviennent des concepteurs eux-mêmes (prépublication, 21 décembre).  
Source : https://arxiv.org/abs/2612.34309

**Indiquer à un agent de programmation ce qui est hostile à l'endroit même où il écrit.**

Avant que l'agent ne modifie une fonction, un second modèle « conseiller » lit le fichier et indique quelle entrée un attaquant contrôle et ce qui doit être vérifié, ou ne dit rien. Sur 138 correctifs réels tirés de 110 projets Go, npm et PyPI, les conseillers qui intervenaient systématiquement ont coûté 7 à 17 points de comportement légitime sur un petit modèle Claude ; la version sélective et compacte a battu un simple rappel de sécurité de 13 à 17 points sur trois modèles. Elle n'a pas aidé sur des tâches portant sur une fonctionnalité entière, et des attaquants qui réécrivent le code du dépôt réduisent le gain (prépublication, 24 décembre).  
Source : https://arxiv.org/abs/2612.40693

**Un modèle OpenAI plus récent écrit du code plus vite, mais pas de manière plus sûre.**

Endor Labs (23 décembre) a exécuté GPT-6.3 Astra dans Codex sur des tâches de programmation issues de véritables correctifs de sécurité, sans lui indiquer que la sécurité était en jeu : 34,6 % des tâches ont passé les tests de sécurité cachés, soit exactement le score de GPT-6 Astra en septembre, tandis que 83,8 % ont réussi les tests fonctionnels. Le temps médian est tombé de 11,3 à 2,4 minutes par tâche et le coût de 468 dollars à 394 dollars, et le modèle a refusé deux tâches. Une seule exécution par tâche, un seul harnais, et Endor vend des outils de sécurité du code.  
Source : https://www.endorlabs.com/learn/gpt-6-3-astra-on-codex-top-five-security-same-as-gpt-6-astra-but-nearly-5x-faster-with-similar-cost

**Des modèles peuvent modifier manuellement un autre réseau pour y cacher une porte dérobée.**

Une étude contrôlée a montré que des modèles pouvaient introduire un comportement caché dans un autre modèle. Les expériences rapportées concernent les réseaux testés.  
Source : https://arxiv.org/abs/2612.37432

**Empêcher des instructions injectées de se propager entre agents coopérants.**

Les contrôles existants qui suivent les données non fiables fonctionnent à l'intérieur d'un seul agent, et l'étiquette est perdue lorsque le texte passe à un autre. L'architecture proposée, MASIF, transmet le contenu non fiable entre agents sous forme de références qu'ils ne peuvent pas lire comme des instructions et suit son origine à l'échelle du système ; sur trois modèles à poids ouverts, le taux de réussite des attaques est tombé à au plus 0,6 %, et à zéro avec une règle supplémentaire sur les arguments d'outils. Le benchmark est celui des auteurs (prépublication, 22 décembre ; indiquée comme acceptée à SaTML 2027).  
Source : https://arxiv.org/abs/2612.37946

**Une règle pour les assistants des centres d'opérations de sécurité : n'agir que sur des preuves récupérées par l'assistant lui-même.**

Un assistant qui trie les alertes lit des journaux et des rapports de menace dans lesquels un attaquant peut écrire, et risque alors d'isoler la mauvaise machine avec un outil parfaitement autorisé. Un moniteur d'exécution qui n'autorise une action de réponse que lorsque des preuves fiables étayent sa cible a bloqué les quatre objectifs d'attaque de base testés sur trois modèles hébergés localement. L'environnement est simulé, et une vérification plus simple par action auprès du serveur dorsal a intercepté les mêmes cas (prépublication, 21 décembre).  
Source : https://arxiv.org/abs/2612.34533

**Vérifier si une transcription de conversation a été modifiée.**

Sans signatures ni journaux, un vérificateur disposant du même modèle à poids ouverts et des mêmes réglages d'échantillonnage peut tester si chaque mot d'une réponse faisait partie de ceux que le modèle pouvait produire : sur cinq modèles, cette méthode a signalé 96 % de 14 000 transcriptions modifiées et 4 sur 10 000 authentiques. Cela ne constitue pas une preuve : un faussaire disposant du modèle a passé le contrôle dans 37 scénarios de règles métier sur 100 (un seul modèle et un seul réglage), et seule une graine enregistrée ou une signature comble entièrement la faille. Les équipes susceptibles d'avoir besoin de transcriptions comme preuves devraient les archiver (prépublication, 22 décembre).  
Source : https://arxiv.org/abs/2612.37918

## Hacker News

**Un message supprimé d'un ingénieur d'Anthropic sur le fait d'autoriser Claude à tuer déclenche une vive polémique.**

Michael Graczyk, présenté comme ingénieur chez Anthropic, a écrit dans un message depuis supprimé que « Claude devrait être autorisé à tuer dans certaines circonstances », comparant cela aux militaires et aux policiers portant des armes et appelant à un contrôle démocratique. Il répondait à l'inquiétude d'un mathématicien selon laquelle l'interdiction constitutionnelle de tuer « une grande fraction de l'humanité » laisserait ouverts les cas de moindre ampleur. Il s'agit du message d'un seul employé, non d'une politique de l'entreprise, connu ici par des captures d'écran et la presse. Les utilisateurs de Hacker News se sont aussi disputés sur les raisons du signalement des fils de discussion ; aucune preuve n'a été apportée qu'Anthropic soit à l'origine de ce signalement.  
Sources : https://news.ycombinator.com/item?id=51079241, https://news.ycombinator.com/item?id=51080089, https://news.ycombinator.com/item?id=51080871, https://kotaku.com/anthropic-employee-says-that-claude-should-be-allowed-to-kill-in-some-circumstances-2001013934

**Des utilisateurs s'interrogent sur une vérification cachée de l'appareil dans l'application Claude Desktop.**

Une soumission Hacker News titrée comme un ingénieur « confirmant un cheval de Troie » renvoie vers un message sur X qui n'a pas pu être lu, de sorte que cette formulation n'est pas vérifiée. Une analyse tierce distincte (en chinois, datée du 25 décembre) décrit un contrôle chiffré, exécuté lors des connexions directes à un compte, qui interroge le matériel, les paramètres de sécurité, les modules chargés ainsi que l'état du réseau ou du proxy ; son test hors ligne a produit un rapport de 136 champs, dont l'auteur précise qu'il ne correspond pas à ce qu'une application réelle téléverse. Les commentateurs contestent le qualificatif : certains y voient une télémétrie anti-abus visant les revendeurs et la distillation, d'autres estiment que la collecte va beaucoup trop loin.  
Sources : https://news.ycombinator.com/item?id=51080837, https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md

**Un projet de loi américain exigerait des contrôles d'identité pour télécharger certains modèles d'IA.**

Le projet de loi bipartisan TRACE Act, déposé le 9 décembre, obligerait des plateformes comme Hugging Face et GitHub à enregistrer les utilisateurs avant qu'ils ne téléversent ou ne téléchargent des modèles visés provenant d'entités étrangères préoccupantes : nom, courriel et numéro de téléphone vérifiés pour les téléchargements, pièce d'identité officielle pour les particuliers qui téléversent, avec journalisation des téléchargements. Il s'agit d'un projet de loi, non d'une loi adoptée, et le ministère du Commerce fixerait ultérieurement les seuils de taille. Les commentateurs le jugent inapplicable (torrents, miroirs) et dissuasif pour quiconque exécute des modèles en local.  
Sources : https://news.ycombinator.com/item?id=51068225, https://www.biometricupdate.com/202612/us-bill-would-require-identity-checks-to-download-certain-ai-models

**Le mot japonais « gyurareru » relance un fil de discussion sur l'IA et l'emploi.**

L'éditeur de dictionnaires Sanseido a désigné gyurareru, « être surpassé ou rendu obsolète par l'IA », comme mot de l'année 2026 (annoncé le 1er décembre). Des commentateurs vivant au Japon indiquent ne l'avoir jamais entendu utiliser, ce qui en fait un choix éditorial plutôt qu'un terme courant. La discussion ajoute des témoignages directs mais invérifiables : l'un raconte que la majeure partie de son équipe a été licenciée dans l'attente que le reste utilise l'IA, un employeur dit que l'IA a réduit le nombre de personnes qu'il estime nécessaires pour un projet, et d'autres réclament des données solides.  
Sources : https://news.ycombinator.com/item?id=51072023, https://www.nippon.com/en/articles/-/58275

**« A funeral for coding » divise les développeurs.**

Terence Eden décrit une cérémonie de deuil pour la programmation écrite à la main. Les réponses vont de personnes affirmant que l'IA accomplit désormais en quelques minutes ce qui leur prenait des années (l'une cite les effets de démo sur Commodore 64) à des développeurs qui écrivent encore du code critique à la main et rejettent l'idée que le codage soit terminé. Les éléments restent anecdotiques.  
Sources : https://news.ycombinator.com/item?id=51073170, https://shkspr.mobi/blog/2026/12/goodbye-world-a-funeral-for-coding/

**Intel présente les chiffres de sa carte d'inférence D270.**

Intel annonce environ 2 120 tokens de sortie par seconde à 64 requêtes simultanées sur une seule carte exécutant Qwen4-35B-A3B (MXFP4 4 bits, décodage spéculatif activé), avec jusqu'à 480 Go de LPDDR5X pour 350 W. Il s'agit des propres mesures d'Intel sur des cartes de présérie, sans prix ni date de lancement. Un commentateur relève que la carte de référence d'Intel embarque 160 Go et que les 480 Go sont réservés aux cartes partenaires ; d'autres se demandent qui, en dehors des grandes entreprises, pourra l'acheter.  
Sources : https://news.ycombinator.com/item?id=51070459, https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/gpu-d270-frontier-ai-models.html

**Projection : le calcul consacré à l'IA aux États-Unis devrait plus que quintupler d'ici 2028, et les lecteurs en doutent.**

L'économiste en chef d'Apollo, en s'appuyant sur des données d'Epoch AI arrêtées au 14 décembre, montre le calcul cumulé fourni par les grands centres de données d'IA américains passer de 13 millions d'années-H100e en 2026 à 74 millions d'ici 2028, et la capacité installée d'environ 17 millions à 58 millions de H100e. Les valeurs de 2027–2028 reposent sur les dates d'ouverture projetées par Epoch. Des commentateurs se demandent si l'électricité, la mémoire, le financement et l'opposition locale le permettront.  
Sources : https://news.ycombinator.com/item?id=51078365, https://www.apollo.com/wealth/insights-news/insights/daily-spark/us-ai-compute-to-more-than-quintuple-by-2028

**Des praticiens comparent Hy4.1 Flash de Tencent à d'autres modèles ouverts bon marché.**

Les commentateurs l'évoquent comme un modèle à bas coût pour les tâches de difficulté intermédiaire et les sous-agents ; l'un le classe sous les meilleurs modèles à coût égal par tâche, et un autre remarque que la fiche du modèle ne donne aucun chiffre sur les capacités en sécurité. Les conseils d'auto-hébergement (quel moteur d'inférence choisir, difficultés sur des machines de 128 Go) concernent ce modèle ou son prédécesseur, et aucun ne repose sur une mesure contrôlée.  
Sources : https://news.ycombinator.com/item?id=51053113, https://github.com/Tencent-Hunyuan/Hy4.1-flash

## YouTube

**Une journaliste de Bloomberg sur ce que la mémoire de ChatGPT retient de ses utilisateurs.**

Davey Alba, de Bloomberg, revient sur son enquête selon laquelle la fonction de mémoire de ChatGPT conserve des informations personnelles sensibles, notamment des détails sur la santé et les relations des utilisateurs. L'échange avec les animateurs David Gura et Christina Ruffini porte sur la conscience qu'ont les utilisateurs de ce qui est collecté et sur ce que cela pourrait impliquer pour la publicité, les procédures judiciaires et les divulgations non autorisées. La séquence mérite d'être vue par quiconque confie des sujets privés à un agent conversationnel ; ses limites tiennent au fait qu'il s'agit d'un court segment d'actualité consacré au propre article de la journaliste, et sa description ne fournit ni chiffres, ni explication de la méthode ayant permis d'établir ce constat, ni réponse d'OpenAI.  
Source : https://www.youtube.com/watch?v=ApaUNkKQNVs

## En bref

**La Chine soumet un projet de loi nationale sur l'IA à son organe législatif suprême.**

Le texte, composé de 81 articles répartis en six chapitres, a été soumis le 28 décembre au Comité permanent de l'Assemblée populaire nationale pour un premier examen (la session dure jusqu'au 31 décembre). Selon le résumé des médias d'État, il instaure un mécanisme national de coordination de l'IA, des contrôles de risques de sécurité sur tout le cycle de vie de l'IA, une gouvernance hiérarchisée et classifiée assortie de dispositions spéciales pour l'IA « critique », une section sur la coopération internationale et une responsabilité juridique en cas de manquement aux obligations de sécurité, de création de risques de sécurité ou de conséquences graves, ou d'atteinte à la sécurité de l'IA elle-même. Ce serait la première loi générale chinoise sur l'IA, au-dessus des règles actuelles par service. La limite : le texte n'est pas publié dans les sources trouvées, si bien que la définition de l'IA critique, les sanctions et le traitement des développeurs, des poids ouverts et des données d'entraînement restent inconnus ; il s'agit d'une première lecture et non d'un vote, et NPC Observer (cité par TechTimes le 25 décembre) table sur trois lectures avec une adoption probable fin 2027.  
Sources : https://finance.sina.com.cn/jjxw/2026-12-28/doc-inkfrzym5248536.shtml, https://www.techtimes.com/articles/332996/20261225/china-ai-law-heads-lawmakers-generative-ai-penalties-still-lean-other-statutes.htm

**Nouveau revirement de Trump : il ne signera pas la loi sur le contrôle des exportations de puces, mais la laissera entrer en vigueur.**

Le 27 décembre, il a écrit qu'il ne signerait pas l'Export Controls Modernization Act parce qu'elle « n'est pas nécessaire et cause de graves dommages à notre relation avec la Chine », trois jours après avoir dit qu'il la signerait. Il n'y oppose pas son veto, de sorte qu'elle devrait entrer en vigueur sans sa signature autour du 1er janvier. La loi vise les ventes des puces d'IA les plus avancées, comme les Blackwell de Nvidia, aux entreprises chinoises, leur accès à distance à celles-ci et les exportations d'équipements de fabrication de puces ; elle a été adoptée à l'unanimité au Sénat et par 331 voix contre 0 à la Chambre des représentants. La limite : il peut encore opposer son veto avant l'échéance (le Congrès siège jusqu'au 3 janvier), les articles consultés divergent sur la date du 1er ou du 2 janvier, et aucune réaction chinoise à ce revirement n'a encore été trouvée.  
Sources : https://siliconangle.com/2026/12/27/trump-flip-flops-on-chip-export-bill-says-he-wont-sign-it-after-all-but-will-allow-it-to-become-law/, https://finance.yahoo.com/markets/article/trump-wont-sign-chip-export-control-bill-saying-it-does-serious-damage-to-us-china-relations-221512574.html

**Singapour inculpe Megaspeed dans l'affaire de détournement de serveurs Nvidia.**

L'entreprise de cloud, ancien client de Nvidia, a été inculpée le 28 décembre de deux chefs de gestion du produit d'activités criminelles. L'acte d'accusation évoque une entente avec Aperia International pour transférer 576 serveurs équipés de puces Nvidia H800, évalués à 161,84 millions de dollars, vers une autre société, Superphi ; la police indique que cinq personnes et sept sociétés sont désormais inculpées, et l'affaire reviendra devant la justice le 22 février. La limite : il s'agit d'allégations relevant d'une loi contre le blanchiment d'argent, non d'accusations liées au contrôle des exportations, et aucun tribunal n'a encore statué.  
Sources : https://www.asiaone.com/singapore/megaspeed-international-nvidia-charged, https://gulfnews.com/world/asia/singapore-charges-megaspeed-with-financial-crimes-1.500797771
