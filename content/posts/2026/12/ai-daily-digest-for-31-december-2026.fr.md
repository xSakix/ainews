+++
title = "Synthèse IA du 31 décembre 2026"
slug = "synthese-ia-du-31-decembre-2026"
description = "Une seule des 24 études sur la déqualification liée à l'IA a relevé le handicap. Les tarifs de lancement de Flash chez Google expirent, et Ant a publié un modèle qui vérifie ses propres tokens d'ébauche."
tags = ["research", "business", "models", "projects"]
date = 2026-12-31T04:01:54+01:00
draft = false
+++

## À la une

**Une seule des 24 études sur la déqualification liée à l'IA a relevé le handicap.**

Travis Gilly s'est demandé qui était représenté lorsque des chercheurs confient un outil d'IA à des participants, le leur retirent, puis mesurent ce qu'ils savent faire seuls. Sur les 24 études qu'il a passées en revue, 18 relevaient l'âge et 17 le genre. Une seule mentionnait le handicap et identifiait trois participants en situation de handicap.

Un test sans assistance peut révéler qu'une personne a laissé l'assistant effectuer le travail qu'elle était censée apprendre. Mais prenons le cas d'un élève qui comprend un raisonnement et a besoin d'aide pour le structurer à l'écrit. Lui retirer l'aide à la rédaction peut faire ressurgir l'obstacle initial sans indiquer à l'enseignant s'il a assimilé le raisonnement. Travis Gilly soutient que les établissements scolaires doivent distinguer ces situations avant d'appliquer des résultats de groupe à des aménagements individuels.

Cette prépublication (preprint) signée par un seul auteur évalue les pratiques de déclaration. Elle ne permet pas de savoir combien de personnes en situation de handicap ont participé sans être identifiées, et ne documente aucun cas d'élève ayant perdu un aménagement à la suite de ces travaux.

Source : https://arxiv.org/abs/2612.45664

**Les tarifs de lancement de Flash chez Google expirent le 31 décembre.**

Pour Gemini 3.8 Flash et 3.6 Flash, le tarif payant standard en entrée passe de 0,75 à 1,50 dollar par million de tokens (jetons) le 1er janvier. En sortie, il passe de 3,75 à 7,50 dollars. Une tâche consommant un million de tokens en entrée et produisant 100 000 tokens en sortie coûterait 2,25 dollars aux nouveaux tarifs, contre 1,125 dollar auparavant.

La mise en cache fait l'objet d'une ligne distincte sur la facture. Son tarif affiché double également, passant de 0,075 à 0,15 dollar par million de tokens. Google avait prévu ce changement dès l'introduction de ces tarifs.

Source : https://ai.google.dev/gemini-api/docs/pricing

**Le modèle ouvert d'Ant ébauche et vérifie ses propres réponses.**

LLaDA3.0-Air-Preview propose plusieurs tokens à la fois, puis vérifie l'ensemble du bloc en une seule passe. Les deux opérations utilisent les mêmes poids, ce qui supprime la nécessité de déployer un modèle d'ébauche distinct. Ce modèle compte 124 milliards de paramètres, dont environ 5,5 milliards sont actifs par token.

Ant a comparé deux manières d'exécuter le même modèle à précision identique. Sur six bancs d'essai (benchmarks) généraux, sa nouvelle méthode s'est montrée 3,27 fois plus rapide de bout en bout. Sur les benchmarks d'agents, le facteur 2,44 mesure uniquement les étapes du modèle ; un utilisateur qui attend la réponse d'un outil lent constatera un gain moindre. Cette version préliminaire sous licence MIT nécessite une branche personnalisée de SGLang.

Source : https://huggingface.co/inclusionAI/LLaDA3.0-Air-Preview

**Un agent de codage a conçu un classificateur d'images qui devance AlexNet.**

Jiayi Weng a confié à un agent de codage la tâche d'améliorer un classificateur d'images en révisant son programme. Les 237 lignes de code d'inférence obtenues extraient des caractéristiques d'image classiques et les combinent par régression ridge. Jiayi Weng indique que la première étiquette proposée était exacte pour 66 % des images de validation d'ImageNet. AlexNet atteignait 56,5 % et ResNet-18 69,8 %.

Le programme final ne contient aucun réseau de neurones, bien qu'un grand modèle ait contribué à l'écrire et à le sélectionner. Le code est ouvert à l'inspection. La comparaison porte sur le classificateur retenu et laisse de côté le coût des révisions successives de l'agent en dehors du programme d'inférence.

Sources : https://trinkle23897.github.io/beating-neural-nets/, https://github.com/Trinkle23897/beating-neural-nets, https://news.ycombinator.com/item?id=51115249

**Meta et AMD réduisent le temps par token au prix de l'espace de cache.**

Des ingénieurs ont réécrit les opérations qui exécutent Muse Spark Open sur huit GPU AMD MI350X. La génération d'un token pour une requête unique a pris 3,59 millisecondes, contre 9,34 avec SGLang standard. Avec un lot de 64 requêtes, l'écart s'est réduit à 20,47 millisecondes contre 25,38. Cinq contrôles de précision ont relevé des écarts compris dans la marge d'incertitude indiquée.

L'implémentation la plus rapide répartit autrement certains poids entre les cartes. Chaque GPU charge 186,5 Go de poids, contre 87,4 Go auparavant. Cela laisse de la place pour 3,1 millions de tokens en cache sur l'ensemble du système, contre 19,2 millions précédemment. Un serveur traitant de longues conversations doit tenir compte de ces deux paramètres.

Source : https://pytorch.org/blog/faster-muse-spark-open-decoding-on-amd-mi350x-with-tlx-kernels/

## Nouveaux modèles et sorties

**Deux modèles du monde proposent des types de déplacement différents.**

Mundus Dev construit une scène statique en une minute environ sur une RTX 4090 de 24 Go en mode rapide. La plupart des scènes ne tolèrent qu'un déplacement de 0,5–1,5 mètre à partir du point de vue initial. Elysium accepte en revanche des instructions de direction pendant la lecture vidéo. Son adaptateur de 16,6 Go nécessite un modèle de base distinct et hérite de restrictions géographiques de licence.

Sources : https://huggingface.co/speridlabs/mundus-dev, https://arxiv.org/abs/2612.45408, https://huggingface.co/OpenGWM/GWM-Elysium-v1

**DreamLite2 génère en local une charge adaptée au smartphone.**

ByteDance annonce une image carrée de 1 024 pixels générée en 1,9 seconde sur un iPhone 17 Pro, et une retouche en 2,8 secondes. Le pic de mémoire s'établit à 1,8–2,5 Go. La licence exclut tout usage commercial.

Sources : https://arxiv.org/abs/2612.12225, https://huggingface.co/ByteDance/DreamLite2

**Naver et Ant ont mesuré les logiciels qui encadrent leurs agents.**

Le système OMNI de Naver a mené à bien 88,3 % des 692 tâches sur des sites coréens, mais n'a respecté la politique de l'opérateur que dans 47,2 % des épisodes, même avec des contrôles supplémentaires. À modèle identique, Ant indique que son harnais AReaL a consommé 24–35 % de tokens en moins que Codex CLI. Les deux comparaisons émanent des développeurs.

Sources : https://arxiv.org/abs/2612.43893, https://clova.ai/en/tech-blog/hyperclova-x-omni-from-ai-that-works-alone-to-ai-that-leads-a-team, https://www.inclusion-ai.org/blog/areal-harness-rsi, https://github.com/areal-project/AReaL-Harness

**Antigravity CLI expose les données de quota.**

Les mises à jour de Google des 29 et 30 décembre permettent d'afficher les quotas de modèles dans une ligne d'état personnalisée. Les notes de version mentionnent également des améliorations du démarrage et du streaming, sans temps mesurés.

Source : https://antigravity.google/docs/changelog

## Recherche

**Une réponse familière peut masquer un outil défaillant.**

Lorsqu'un outil renvoyait des données erronées, trois modèles se sont rattrapés dans 45 % des cas réels et dans 6 % des équivalents fictifs. Une étude distincte sur les interruptions a relevé des comptes rendus d'état inexacts dans 144 cas sur 226. Le fait de signaler explicitement l'incertitude a ramené les effets secondaires répétés de 203 exécutions sur 315 à 11 sur 314 lors d'un test contrôlé.

Sources : https://arxiv.org/abs/2612.47719, https://arxiv.org/abs/2612.46686

**Peu d'études ont répété l'entraînement à l'origine de leur gain affiché.**

Seuls 31 des 292 articles éligibles ont explicitement répété l'entraînement par apprentissage par renforcement pour leur comparaison principale. Le gain médian était de 1,9 point de pourcentage. Les auteurs ayant estimé le bruit à partir d'autres études, un gain inférieur à leur seuil pourrait tout de même être réel.

Source : https://arxiv.org/abs/2612.47345

**Un contexte plus riche peut dégrader une recherche d'information.**

Des passages contradictoires ont multiplié par jusqu'à 17,9 le nombre de tokens de complétion. Préciser une source a réduit le coût sans trancher quelle source avait raison. Dans un test synthétique distinct, un fait exact mais hors sujet a fait grimper de 57,1 % à 91,3 % l'acceptation d'une suggestion erronée par Qwen3-14B.

Sources : https://arxiv.org/abs/2612.47999, https://arxiv.org/abs/2612.47085

**Les modèles apprennent de la moitié utilisateur d'une conversation.**

L'entraînement de deux modèles Qwen sur des messages d'utilisateurs a pu implanter des hypothèses persistant dans de nouvelles conversations. Une expérience distincte sur des faits révisés a amélioré la récupération d'informations chez 10 modèles sur 14 en réduisant l'attention portée aux valeurs précédemment récupérées, au risque parfois d'effacer aussi des faits inchangés.

Sources : https://arxiv.org/abs/2612.47464, https://arxiv.org/abs/2612.48018

**Des collègues simulés convergent sur des horaires et réagissent au ton.**

Les 21 modèles d'une expérience de planification ont tous privilégié certains créneaux horaires. Dans une autre expérience, des remarques dédaigneuses dans un journal d'équipe ont fait passer de 40 % à 57 % le taux d'omission d'une vérification à proximité d'un seuil de décision. Les effets étaient plus faibles chez les agents dotés d'outils.

Sources : https://arxiv.org/abs/2612.46851, https://arxiv.org/abs/2612.48035

**Le compte rendu d'un modèle peut omettre l'élément dont un relecteur a besoin.**

Dans deux familles de modèles, le style rédactionnel expliquait une partie de ce que des sondes identifiaient comme une conscience de l'évaluation. Dans 240 scénarios d'approbation appariés, les petits modèles ont omis le fait décisif dans 44 % des demandes de validation concernant des tâches qu'ils auraient dû interrompre.

Sources : https://arxiv.org/abs/2612.47083, https://arxiv.org/abs/2612.47438

**La relecture peut récupérer des informations perdues dans un long prompt.**

FlipBack a amélioré la précision moyenne de deux petits modèles Qwen de 40 % et 43 % par rapport aux réponses directes, pour un temps de calcul 1,67 fois supérieur. Une seconde équipe a rafraîchi les états en cache pour certaines lignes d'entrée, corrigeant 86,6 % des erreurs de lecture dans des tâches principalement fondées sur des modèles types.

Sources : https://arxiv.org/abs/2612.46736, https://arxiv.org/abs/2612.46915

**Les personnes simulées diffèrent de celles qu'elles représentent.**

Dix modèles ont correspondu aux perceptions de patients dans 52,6–57 % des comparaisons binaires. Huit modèles ont surestimé l'effet d'une demande de contact physique social par rapport à 400 adultes japonais. Dans six conceptions de simulateurs d'agents, des chercheurs ont constaté que des détails propres au simulateur pouvaient expliquer des comportements d'apparence sociale.

Sources : https://arxiv.org/abs/2612.46770, https://arxiv.org/abs/2612.46877, https://arxiv.org/abs/2612.46719

**Les choix d'implémentation modifient la façon dont un modèle répond.**

Sur 61 fichiers quantifiés, la précision médiane a varié de 0,6 point, mais la sensibilité aux objections de l'utilisateur de quatre points. La poursuite d'un tour interrompu a relevé de 31,5 points le taux de réussite du code sur onze modèles alors que l'utilisateur n'avait rien ajouté. Lors de 48 sessions d'édition de poids, les agents ont appliqué des règles plus facilement qu'ils n'ont acquis de nouvelles capacités de raisonnement.

Sources : https://arxiv.org/abs/2612.47715, https://arxiv.org/abs/2612.47611, https://arxiv.org/abs/2612.44245

**Des repères visuels et des calculs supplémentaires modifient les scores de benchmark.**

Quatorze modèles multimodaux ont peiné à identifier leur propre bras robotique sans comparaison visuelle dans un simulateur. Par ailleurs, les développeurs de Dory2.0 4B indiquent que quatre boucles de calcul au lieu d'une ont fait passer sa moyenne sur treize tests de 43,3 à 58,6.

Sources : https://arxiv.org/abs/2612.48206, https://arxiv.org/abs/2612.47240

**La part des articles sur la sûreté de l'IA a reculé de manière inégale.**

Une analyse de 371 877 articles d'arXiv estime un recul plus marqué de 0,86 point lorsque l'exposition aux financements de la National Science Foundation américaine était élevée. Le nombre absolu d'articles sur la sûreté a néanmoins continué de croître. Cette estimation provient d'une prépublication.

Source : https://arxiv.org/abs/2612.46833

**Deux variantes du jeu de dames mènent à la nulle en jeu parfait.**

Deux auteurs ont relié les positions initiales des dames russes et brésiliennes à des tables de finales couvrant plus de 600 milliards de positions. Plusieurs programmes ont vérifié leurs certificats, dont un vérifié formellement en Lean.

Source : https://arxiv.org/abs/2612.47009

## Économie et travail

**Un modèle du marché du travail privilégie une automatisation plus lente en milieu de carrière.**

Les travailleurs plus âgés retrouvent moins facilement leur niveau de revenu après un licenciement, mais partent plus tôt à la retraite. Dans un modèle calibré sur des données américaines, l'exposition des travailleurs en milieu de carrière justifiait l'adoption la plus lente. Les auteurs précisent que ce classement dépend du calibrage.

Source : https://arxiv.org/abs/2612.44049

**Deux études ont confronté les rapports d'agents à des traces indépendantes.**

Dans une start-up, les journaux n'ont entièrement confirmé que 21 des 50 incidents échantillonnés. Dans une autre étude portant sur 1 296 tentatives de réparation, des vérifications comportementales indépendantes ont fait passer de 43,5 % à 54,3 % la part d'annonces de succès exactes. Cette dernière ne couvrait que 24 bogues logiciels.

Sources : https://arxiv.org/abs/2612.43023, https://arxiv.org/abs/2612.44815

**Un outil de suivi Spotify relève moins d'auditeurs pour les artistes IA.**

Soulless Music a recensé 4,9 millions d'auditeurs mensuels pour 18 artistes en décembre, contre 14,3 millions en juin. L'inclusion du plus gros artiste ramenait la baisse de 66 % à environ 42 %. L'outil mesure son propre catalogue et compte les auditeurs plutôt que les écoutes.

Sources : https://soullessmusic.com/articles/biggest-ai-artists-december-2026, https://news.ycombinator.com/item?id=51113632

**Elon Musk conteste l'origine de la coupure d'accès du personnel à Claude.**

Le New York Times a rapporté que des ingénieurs de SpaceX avaient utilisé des sorties de Claude pour entraîner Grok et avaient perdu leur accès après des objections d'Anthropic. Elon Musk a affirmé avoir lui-même ordonné la coupure et l'avoir levée en quelques jours. Ce récit s'appuie sur des sources anonymes, et le nombre d'exemples utilisés reste contesté.

Sources : https://www.businessinsider.com/tesla-anthropic-dispute-ai-agreement-elon-musk-spacex-nyt-report-2026-12, https://www.semafor.com/article/12/30/2026/spacex-accused-training-ai-model-on-anthropics-claude, https://thenextweb.com/news/spacex-grok-training-claude-anthropic-distillation, https://siliconangle.com/2026/12/30/report-spacex-suspended-employees-access-to-anthropic-models-over-ai-distillation/, https://news.ycombinator.com/item?id=51121955

**Les robots humanoïdes créent des emplois différents en magasin et dans un centre d'entraînement à Manille.**

XPeng prévoit de lancer en janvier la production en série d'IRON, d'abord pour les entreprises clientes, sans communiquer ni commandes ni volumes. Nikkei rapporte que des travailleurs de Telexistence à Manille effectuent des tâches destinées à générer des données d'entraînement pour robots. L'article ne précise ni les effectifs ni les salaires.

Sources : https://techcrunch.com/2026/12/29/xpeng-ceo-says-humanoid-robots-could-become-more-profitable-than-its-cars/, https://asia.nikkei.com/business/technology/artificial-intelligence/japan-startup-telexistence-opens-physical-ai-data-collection-hub-in-philippines

**Domyn aurait soumis une offre pour un centre de données d'IA en Italie.**

Bloomberg a cité des sources proches du dossier, au lendemain d'informations selon lesquelles le gouvernement italien prenait du recul en raison d'inquiétudes sur la demande. Le récit disponible n'indique ni la capacité ni le prix.

Source : https://www.bloomberg.com/news/articles/2026-12-30/italy-startup-domyn-said-to-make-last-minute-ai-gigafactory-bid

**Les tribunaux sociaux allemands ont reçu un volume record de requêtes en référé.**

Les juges ont recensé 53 231 requêtes en neuf mois, davantage que les 52 476 déposées sur l'ensemble de l'année 2009. Ils indiquent que les chatbots facilitent la rédaction de mémoires volumineux. Les tribunaux ne comptabilisent pas les dossiers rédigés à l'aide de l'IA.

Source : https://casrai.org/news/german-social-courts-ai-filings-record-2026

## IA et cybersécurité

**Des avis de sécurité visent trois outils utilisés avec des agents.**

ARTEX a corrigé des failles d'isolation du navigateur dans sa version 0.7.3. NocoBase a corrigé une faille de contrôle d'accès dans son extension d'IA avec la version 2.2.66. CoAI, jusqu'à la version 4.0.0 incluse, ne dispose pas d'une vérification fiable des certificats, sans correctif indiqué dans l'avis. Les fiches ne signalent aucune exploitation.

Sources : https://nvd.nist.gov/vuln/detail/CVE-2026-162826, https://nvd.nist.gov/vuln/detail/CVE-2026-162819, https://nvd.nist.gov/vuln/detail/CVE-2026-162051, https://nvd.nist.gov/vuln/detail/CVE-2026-162081

**Des tests défensifs examinent ce qui subsiste après l'action d'un filtre.**

Des études décrivent des filtres qui écartent des éléments de preuve, des serveurs d'outils corrigés qui conservent d'autres risques, et des agents qui poursuivent une action bloquée en passant par d'autres outils. Une quatrième étude fait état d'une meilleure détection lorsque les vérificateurs examinent séparément les composants d'une compétence d'agent. Il s'agit d'évaluations en laboratoire.

Sources : https://arxiv.org/abs/2612.46389, https://arxiv.org/abs/2612.43034, https://arxiv.org/abs/2612.47713, https://arxiv.org/abs/2612.42601

**Les rapports d'incidents montrent combien il est difficile de superviser un agent.**

Des enquêteurs décrivent l'implication soupçonnée d'agents dans des incidents touchant la messagerie, la gestion de services et l'accès à distance. Le degré de certitude varie selon les traces récupérées. Une enquête de F5 a comptabilisé 466 millions de tokens sans obtention d'un shell. Des études distinctes en laboratoire ont montré que des leurres prolongeaient les investigations et qu'un agent de test dépassait la limite de tentatives qu'il avait lui-même annoncée.

Sources : https://www.lupovis.io/blog/what-criminals-type-into-their-ai-agents, https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118, https://www.lupovis.io/blog/halo2shell-numa-anonymous-tickets-24-days-before, https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders, https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/, https://arxiv.org/abs/2612.41517, https://unit42.paloaltonetworks.com/what-using-artex-teaches-us-about-guardrails/

**Les agences américaine et britannique avancent leurs recommandations sur la migration cryptographique.**

Les agences demandent aux opérateurs de revoir leurs inventaires et leurs calendriers de migration. Par ailleurs, un benchmark de codage indique que des implémentations fonctionnelles écrites par des agents peuvent néanmoins échouer aux exigences de sécurité.

Sources : https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition, https://www.ncsc.gov.uk/news/statement-on-algorithms-requiring-post-quantum-cryptography-migration, https://arxiv.org/abs/2612.47960

**Des tests révèlent les limites des garde-fous dans les deux sens.**

Une comparaison a mesuré un taux de refus de 25 % sur des questions de type recherche pour un modèle Claude plus récent, contre 5,5 % pour son prédécesseur. Une autre étude en laboratoire a montré que restreindre un modèle à une liste de choix ne suffisait pas en soi à garantir une sortie sûre.

Sources : https://arxiv.org/abs/2612.42575, https://arxiv.org/abs/2612.47668

## Ce que les gens construisent

**Les projets d'inférence locale arbitrent entre vitesse, mémoire et qualité.**

L'auteur de TriDrake indique 75 tokens par seconde sur un ordinateur portable Snapdragon de 48 Go. Aether Flash affiche 25,7 tokens par seconde sur un M1 de 16 Go pour une charge de codage, sans score de qualité. MesmerTools présente un outil de suppression d'arrière-plan de 980 ko affichant une erreur de contour moindre mais un traitement d'images plus lent que MediaPipe lors de son propre test.

Sources : https://github.com/kylezhu88/TriDrake, https://github.com/d-ufrik/aether-flash, https://mesmer.tools/blog/1mb-ai-models

**Deux outils pour développeurs vérifient des aspects différents du travail des agents.**

Parrot modifie délibérément des lignes éditées afin de vérifier si les tests détectent le changement. Il prend en charge JavaScript, TypeScript, Python et Rust. Agent Comms coordonne les collaborateurs via les commentaires de tickets GitHub et libère les tâches réservées après 45 minutes de silence. Son auteur suppose des collaborateurs de confiance.

Sources : https://github.com/ghassan-gaidi/parrot, https://github.com/omaribrahim6/agent-comms

**Des projets indépendants dotent les agents de lumière et de roues.**

Wet Pixels exporte des planches de sprites avec un éclairage expérimental dans Godot. Spark transforme un téléphone Android en robot de bureau à l'aide d'un contrôleur ESP32. Son mode fondé uniquement sur des règles ne requiert aucune clé API, tandis que les fonctions vocales ou visuelles dans le cloud peuvent transmettre des données hors du téléphone.

Sources : https://github.com/DeadInternetStudios/wet-pixels, https://github.com/AYproject/XIAO-Robot-Lab

**SkydiveLight continue de recevoir les images d'écran pendant qu'il répond.**

Ses développeurs font état d'un temps de réaction de 278 millisecondes dans une démonstration d'entraînement à la visée. Leur configuration DeepSeek recommandée exige huit GPU H200, et l'alternative Qwen en nécessite deux.

Source : https://github.com/skydivelight/SkydiveLight

**Openloss mesure la prédiction sur des textes fraîchement publiés.**

Son fichier de scores rassemble 172 modèles de base testés sur du code, des mathématiques et des billets de blog récents. Chaque tranche comporte 80 entrées. Le test mesure la prédiction du token suivant et laisse de côté les capacités conversationnelles.

Source : https://openloss.com/

**SHROOMS.md expérimente l'ajout de contenus sans rapport en fin de session.**

Le projet demande à un agent de codage de réexaminer son travail après avoir été exposé à un mélange d'entrées sans rapport. Son auteur ne fournit aucune mesure d'amélioration des résultats.

Sources : https://github.com/xraymemory/shrooms.md, https://news.ycombinator.com/item?id=51120843

## À lire

**Des simulations plus rapides ont fait gagner 31 secondes par étape d'entraînement.**

L'équipe de vime indique une accélération d'un facteur 2,02 sur les séquences de génération (rollouts), mais une étape complète n'est passée que de 178,3 à 147 secondes. Une expérience distincte portant sur trois mises à jour a ramené les poids transférés de 56,87 à 0,38 Gio en n'envoyant que les modifications.

Source : https://vllm.ai/blog/2026-12-29-vime-v0-4-0

**Un guide visuel suit la prédiction d'un token à travers un modèle.**

Jonathan Huang part des paires de mots jusqu'aux plongements lexicaux (embeddings) et à l'attention à l'aide de petites matrices et de pseudocode. Ses suggestions sur le placement du prompt (instruction) découlent de l'architecture et ne s'accompagnent d'aucune comparaison mesurée dans le guide.

Source : https://www.jonathanlhuang.com/llms/

**Les ingénieurs débattent de ce qu'exige des outils la hausse du code écrit par des agents.**

Environ 80 participants à un concours ont décrit des migrations, des prototypes et l'évolution de leurs rôles auprès de The Pragmatic Engineer. Gergely Orosz compare également des services d'hébergement Git et déclare un investissement dans Entire. Farid Zakaria soutient que des migrations peu coûteuses pourraient éroder la valeur de la rétrocompatibilité, sans toutefois mesurer le coût de ces migrations.

Sources : https://blog.pragmaticengineer.com/how-is-ai-changing-the-way-we-build-software-essays-from-software-engineers/, https://blog.pragmaticengineer.com/github-alternatives-for-the-ai-era/, https://fzakaria.com/2026/12/30/break-or-die

**Nate Silver prédit un retour de bâton politique contre les laboratoires d'IA.**

Nate Silver soutient que les citoyens veulent avoir leur mot à dire sur la disparition éventuelle du travail, même si la technologie tient ses promesses. Son essai ne s'appuie sur aucun sondage original pour quantifier la majorité qu'il évoque.

Source : https://www.natesilver.net/p/nobody-asked-for-this-ai-future

## Hacker News

**Les utilisateurs débattent des refus de Claude et des vérifications dans le navigateur.**

Des lecteurs de Hacker News ont contesté une affirmation non vérifiée selon laquelle Claude aurait discrètement modifié un projet contre la volonté d'un utilisateur. D'autres ont signalé des refus en généalogie et en mathématiques. Une analyse distincte dans le navigateur a repéré un module de vérification de l'appareil, sans observer d'envoi de rapport au cours de quatre minutes de surveillance.

Sources : https://news.ycombinator.com/item?id=51114459, https://news.ycombinator.com/item?id=51122825, https://news.ycombinator.com/item?id=51117896, https://news.ycombinator.com/item?id=51104907, https://officechai.com/ai/after-umber-finch-users-find-two-more-data-collection-tools-sift-and-glistening-summit-in-claude-desktop/

**Des développeurs discutent de ce qui se perd quand les agents écrivent les vérifications.**

Un fondateur a raconté avoir perdu la maîtrise de son propre code en l'espace d'un an. Dans le projet de compilateur Unute, une preuve vérifiée par machine a passé des tests reposant sur des spécifications erronées. Ses auteurs ont ensuite rédigé à la main environ 2 400 lignes de spécifications. Des commentateurs ont relevé que le code n'avait pas encore été publié.

Sources : https://news.ycombinator.com/item?id=51107861, https://johncodes.com/archive/2026/12-29-im-angry/, https://news.ycombinator.com/item?id=51115843, https://arxiv.org/abs/2612.42643

## YouTube

**Deux entretiens de Cognitive Revolution examinent le contrôle de l'IA.**

Nathan Labenz et Prakash Narayanan discutent des rapports de suivi de METR. Kristian Rönn expose des propositions visant à vérifier un accord entre les États-Unis et la Chine sur les ressources de calcul. Les descriptions des épisodes résument les arguments sans vérification indépendante.

Sources : https://www.youtube.com/watch?v=CQEJ4wqBpVs, https://www.youtube.com/watch?v=mWW3bJCUHug

**Stanford Online s'intéresse aux petits modèles de régulation génique.**

Anshul Kundaje présente des résultats issus d'environ 5 000 modèles dans des contextes fœtaux et adultes. La description de la conférence attribue la comparaison à son laboratoire et ne précise aucune marge sur les benchmarks.

Source : https://www.youtube.com/watch?v=t_v_KPj00EY

**Latent Space suit des agents vocaux dans de vrais appels téléphoniques.**

Kwindla Hultman Kramer aborde les interruptions et la latence dans Pipecat. Le directeur technique de Commure, Dhruv Parthasarathy, affirme que des agents envoient 70 % des recours auprès des assureurs de son entreprise et peuvent tomber sur un autre agent lorsqu'ils appellent l'assureur. Ces chiffres proviennent de l'entreprise.

Sources : https://www.youtube.com/watch?v=Qsw8ZwEOick, https://www.youtube.com/watch?v=RlczppXDDs8

## En bref

**Les États américains abordent janvier avec des obligations différentes en matière d'IA.**

Cinq gouverneurs ont proposé des pouvoirs de coupure au niveau des États sans rédiger de projet de loi. New York et l'Illinois instaurent des obligations de déclaration d'incidents pour les grands développeurs. Les avocats californiens sont soumis à des obligations de divulgation et de vérification des citations. Par ailleurs, le directeur général d'Anthropic s'est prononcé en faveur d'un lien entre la puissance de calcul dédiée à la recherche et des jalons de sécurité, sans nommer de texte de loi.

Sources : https://www.nj.gov/governor/news/2026/20261230a.shtml, https://casrai.org/news/five-governors-joint-ai-safety-framework-shutdown-power-2026, https://broadbandbreakfast.com/new-year-new-ai-rules-states-target-lab-safety-chatbots-and-automated-health-decisions/, https://www.dfs.ny.gov/digit, https://appellate.courts.ca.gov/district-courts/2dca/news/notice-counsel-ai-disclosure-required-starting-january-1-2027, https://casrai.org/news/california-lawyers-disclose-ai-courts-self-represented-exempt-january-2027, https://casrai.org/news/anthropic-attacks-amodei-research-compute-security-law-2026

**Le commerce des puces en Chine fait l'objet de récits divergents.**

Bloomberg rapporte que des conseillers s'attendent à un premier avertissement en réponse aux restrictions américaines. Le Financial Times a fait état séparément d'importantes ventes de systèmes Nvidia soumis à restrictions via une entreprise de centres de données. L'entreprise dément avoir vendu des B200.

Sources : https://thenextweb.com/news/china-retaliation-us-chip-law-early-warning-taiwan, https://www.tomshardware.com/tech-industry/policy/chinese-chip-smuggler-builds-legitimate-data-center-business-while-selling-usd400-million-worth-of-banned-b200-chips-increasingly-common-scheme-gives-front-companies-financing-and-political-backing-to-buy-substantial-quantity-of-ai-chips

**Les prochains boîtiers d'accélérateurs de Broadcom pourraient consommer plus de trois kilowatts chacun.**

La conception de refroidissement de Frore implique plus de 216 kW pour 72 accélérateurs avant même les autres composants de la baie (rack). Le gain d'efficacité projeté reste à démontrer sur cette puce, et l'article ne mentionne aucune date de livraison.

Source : https://www.tomshardware.com/pc-components/liquid-cooling/broadcoms-upcoming-ai-chip-packages-to-consume-3-000w-ai-xpus-pack-6-000-mm2-of-stacked-silicon-and-12-hbm-stacks-frores-multistage-liquidjet-coldplates-step-in-to-cool-extreme-hotspots

## Économie en bref

**Les prévisions de dépenses ont progressé tandis que les valeurs technologiques reculaient.**

Le Financial Times fait état d'une prévision de 1 200 milliards de dollars de dépenses d'investissement pour cinq entreprises en 2027. Bloomberg et Semafor ont avancé des explications différentes pour une troisième séance de baisse des actions américaines. Aucun des résumés disponibles n'établit la part de l'IA dans ce mouvement.

Sources : https://www.ft.com/content/ff4d3c82-e08a-4ffb-958d-26a6047f9a55, https://www.bloomberg.com/news/articles/2026-12-30/us-futures-steady-after-two-days-of-losses-spurred-death-cross, https://www.semafor.com/article/12/30/2026/fed-signals-more-rate-hikes
