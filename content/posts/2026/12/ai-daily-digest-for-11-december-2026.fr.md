+++
title = "Synthèse IA du 11 décembre 2026"
slug = "synthese-ia-du-11-decembre-2026"
description = "Après un an de croissance, Adobe prévoit une stagnation des recettes des abonnements à ses logiciels de création. Google lance deux modèles de transcription et Ai2 dévoile un aperçu du prochain Olmo."
tags = ["business", "models", "agents", "research"]
date = 2026-12-11T04:05:55+01:00
draft = false
+++

## À la une

**Adobe s’attend à un coup d’arrêt de la croissance des abonnements à ses produits de création.**

Les abonnements aux produits de la gamme Creativity d’Adobe, dont Photoshop et Premiere Pro, ont rapporté 11,89 milliards de dollars au cours de l’exercice 2026, en hausse de 9 %. Jeudi, lors de la conférence de présentation des résultats, la direction a indiqué qu’elle prévoyait des recettes à peu près identiques pour l’exercice 2027. Au dernier trimestre, la croissance atteignait encore 6 %.

Les offres gratuites de l’entreprise réunissent désormais 140 millions d’utilisateurs par mois, soit une hausse de 70 %. Reste à savoir combien passeront à une formule payante. Selon Adobe, les recettes des offres intégrant l’IA ont plus que triplé pour dépasser 450 millions de dollars. Faire fonctionner ces services a aussi un coût. La direction prévoit que la hausse des dépenses de cloud et d’inférence amputera la marge brute d’environ un point de pourcentage.

Sources : https://www.sec.gov/Archives/edgar/data/0000796343/000079634326000177/adbeex991q426.htm, https://www.fool.com/earnings/call-transcripts/2026/12/10/adobe-adbe-q4-2026-earnings-call-transcript/

**Les personnes interrogées par Anthropic voient davantage de bénéfices économiques pour elles-mêmes que pour les autres.**

Anthropic a interrogé 490 074 personnes en octobre. Parmi celles qui ont décrit l’effet de l’IA sur leur propre situation économique, 76 % ont déclaré qu’elle leur avait été utile. Lorsque les participants parlaient d’un tiers, plus de quatre récits sur cinq faisaient état d’une perte.

Ces pourcentages ne mesurent pas la même chose. Une personne peut évoquer plusieurs connaissances et un revers marquant peut revenir plus facilement en mémoire qu’une journée de travail sans histoire. Les personnes travaillant dans les arts, le design et les médias étaient deux fois plus nombreuses, en proportion, à déclarer avoir personnellement subi un préjudice. La participation était volontaire. Les chiffres publiés ne permettent pas d’établir combien de travailleurs dans l’ensemble de la population ont vu leurs revenus augmenter ou diminuer.

Source : https://institute.anthropic.com/your-thoughts-on-ai

**Google lance deux modèles de transcription distincts pour les appels et les enregistrements.**

Gemini Transcribe Live 1 traite la parole en temps réel dans 88 langues. Google l’a optimisé pour le son à 8 kHz courant sur les lignes téléphoniques. L’autre modèle, Gemini Transcribe 1, accepte des enregistrements allant jusqu’à huit heures dans 93 langues et fournit un repère temporel pour chaque mot.

Les deux modèles acceptent jusqu’à 1 000 termes, ce qui permet par exemple à un service client de fournir les noms des produits que les appelants sont susceptibles de citer. Google avance des taux d’erreur par mot de 2,6 % en continu et de 2,2 % sur les enregistrements dans les tests d’Artificial Analysis. Les conditions diffèrent entre les deux tests. L’annonce ne précise ni les prix ni les limites de débit.

Source : https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/

**Ai2 a entraîné son prochain Olmo sur 14 000 milliards de tokens en 17,8 jours.**

L’Allen Institute for AI a utilisé 3 072 puces TPU v4 de Google Cloud pour préentraîner un modèle de 72,6 milliards de paramètres. Pour chaque token, le modèle en active 4,1 milliards. Seule une couche sur huit recourt au mécanisme classique d’attention complète sur l’ensemble de la séquence.

Selon Ai2, les scores préliminaires égalent ou dépassent ceux d’Olmo 3 32B avec environ 70 % de calculs en moins à l’entraînement. L’institut a donné peu de détails sur les bancs d’essai (benchmarks) et le post-entraînement venait de commencer. Les chercheurs qui travaillent sur des projets non commerciaux peuvent demander les premiers points de contrôle. Ai2 prévoit de publier les poids, le code et les données d’entraînement début 2027. D’autres équipes pourront alors examiner la comparaison.

Sources : https://allenai.org/blog/google-cloud-neurips, https://huggingface.co/blog/allenai/google-cloud-neurips

**DiffCI a préconisé la suite complète de tests pour 58 % des modifications.**

Un agent de programmation peut tester la fonction qu’il vient de modifier sans détecter une défaillance dans un paquet qui l’appelle. DiffCI Core examine la modification, le graphe des dépendances et la configuration de l’intégration continue pour suggérer les tests à exécuter avant d’envoyer le code au dépôt. Il peut aussi recommander de tout exécuter.

Lorsque les développeurs ont rejoué les modifications, les exécutions ciblées ont retenu 2,2 % des fichiers de test et réduit de 93 % la durée des tests. Aucune modification de ce sous-ensemble ne comportait de test en échec. Le chronométrage ne permet donc pas d’établir avec quelle fiabilité la sélection détecte les régressions. Lors d’un contrôle distinct sur le projet des développeurs eux-mêmes, une des 142 décisions d’omettre des tests a laissé passer une défaillance. L’outil open source émet un avis et laisse aux responsables du projet la décision finale.

Source : https://github.com/DiffCI/core

**Selon Epoch, chaque gigaoctet de cache contient 2,3 fois plus de tokens d’une année à l’autre.**

Jason Li a étudié les fichiers de configuration de 79 modèles à poids ouverts publiés depuis juillet 2023. Il a calculé la mémoire nécessaire à chaque couche pour conserver des informations sur les tokens précédents. Selon l’intervalle à 90 % obtenu par rééchantillonnage statistique chez Epoch, le nombre de tokens par gigaoctet est multiplié chaque année par un facteur compris entre 1,9 et 2,7.

Le calcul suppose un cache sur huit bits. Un serveur a aussi besoin de mémoire pour les poids du modèle et les calculs temporaires, et le nombre de couches varie selon le modèle. Un acheteur ne peut donc pas compter sur une multiplication par 2,3 chaque année de la taille du contexte exploitable sur une machine donnée. L’estimation porte sur une composante du coût du maintien en mémoire d’une longue conversation.

Source : https://epoch.ai/data-insights/context-cache-efficiency-open-models

## Nouveaux modèles et sorties

**Zyphra teste un modèle qui propose et vérifie du code en une seule passe.**

ZAYA1.5-8B-Diffusion a accepté 2,2 des sept tokens proposés par passe. Sur les 478 prompts de Zyphra, le facteur d’accélération annoncé pour le décodage en FP8 est passé de 2,1 à 1,4 avec 128 requêtes simultanées. Les poids sous licence Apache 2.0 sont publics et le rapport complet reste à paraître.

Sources : https://www.zyphra.com/our-work/zaya1.5-8b-diffusion, https://news.ycombinator.com/item?id=50843159

**Qwen publie les poids d’un modèle de génération de dessins vectoriels.**

Qwen-SVG cible les dessins décrits en code SVG. Sur Hacker News, des internautes ont comparé ses productions à celles des modèles généralistes de Qwen à partir de cas isolés, sans comparaison contrôlée.

Sources : https://news.ycombinator.com/item?id=50837516, https://github.com/QwenLM/Qwen-SVG

**Deux projets consacrés à la parole publient des poids pour un usage local.**

Les modèles LongCat-AudioDiT2 de Meituan, sous licence MIT, synthétisent la parole en chinois et en anglais à 24 kHz. TranscribePsy2 de QVAC, sous licence Apache, reconnaît 25 langues européennes avec 627 millions de paramètres ou huit avec 254 millions.

Sources : https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B, https://huggingface.co/blog/qvac/transcribepsy2

**NVIDIA recense 72 jeux de données utilisés pour sept modèles Nemotron.**

Le catalogue couvre le préentraînement et les étapes ultérieures qui façonnent les réponses. Sur les quelque 20 000 milliards de tokens utilisés pour entraîner Ultra, NVIDIA en attribue 9 100 milliards à Nemotron-CC.

Source : https://huggingface.co/blog/nvidia/open-data-behind-nemotron-models

**Claude Code reprend les processus interrompus et Codex ajoute la recherche d’extensions.**

Claude Code 2.1.345 peut relancer un processus sans répéter les tâches déjà terminées par les agents. Codex 0.177.0 permet aux utilisateurs du cloud de rechercher les extensions installées et de passer des conversations aux tâches et inversement.

Sources : https://github.com/anthropics/claude-code/releases, https://github.com/openai/codex/releases

**llama.cpp prend désormais en charge DSpark.**

La version b13145 modifie aussi le traitement des prompts par DeepSeek41. Les notes de version décrivent une optimisation sans établir de gain de vitesse pour tous les appareils.

Source : https://github.com/ggml-org/llama.cpp/releases

## Recherche

**Selon deux études, les tests peuvent surestimer ce qu’un modèle a oublié.**

Un agent a retrouvé des faits inventés dans 10 des 13 points de contrôle modifiés de petits modèles. Sur TOFU, une autre équipe a constaté qu’un modèle échouait lorsque la vérification portait sur les 20 auteurs à la fois, mais réussissait pour 189 des 190 paires possibles. Les deux expériences portent sur des jeux de données contrôlés.

Sources : https://arxiv.org/abs/2612.15395, https://arxiv.org/abs/2612.14433

**Un modèle peut encoder une conclusion et choisir malgré tout une autre réponse.**

Dans ToMA, les modèles déduisaient parfois correctement les croyances d’un tiers avant d’agir en contradiction avec cette déduction. Sur Corr2Cause, un classifieur a atteint une exactitude équilibrée de 91,2 % à partir de l’état interne de Llama, alors que le modèle répondait systématiquement non. Le classifieur lui-même avait appris à partir de 4 000 exemples.

Sources : https://arxiv.org/abs/2612.14374, https://arxiv.org/abs/2612.13667

**Les modèles de langage ressemblent aux humains face aux nombres, mais s’en distinguent dans un jeu de mots.**

Pythia-12B a reproduit les régularités observées dans la fréquence des nombres de son corpus d’entraînement. Dans As One, les paires de modèles s’accordaient généralement sur un mot en deux ou trois tours, contre environ huit chez les humains. Aucun des deux résultats n’établit l’existence d’un processus mental commun.

Sources : https://arxiv.org/abs/2612.13889, https://arxiv.org/abs/2612.15785

**Ce qu’un évaluateur peut observer varie selon la langue.**

Selon une prépublication, le raisonnement en thaï et en télougou consomme moins de tokens que ne le laissent prévoir de simples comptages. Une autre rapporte qu’un système de surveillance a signalé 85–89 % des requêtes nuisibles en anglais et 45–60 % en kinyarwanda. Sur 17 modèles, une étude distincte a montré que l’augmentation des ressources de calcul prédisait mieux l’exactitude que l’honnêteté.

Sources : https://arxiv.org/abs/2612.13913, https://arxiv.org/abs/2612.15628, https://arxiv.org/abs/2612.15899

**Deux équipes d’ingénieurs annoncent des gains dans des conditions de test très précises.**

Jusqu’à 20 agents ont construit un moteur de simulation moléculaire en 49 heures. Sur une sélection de protéines, il s’est révélé 3,8 à 4,4 fois plus rapide qu’OpenMM, après que deux versions antérieures ont réussi des tests insuffisants. De son côté, Strata a fait tourner un modèle de 188 Go à 30 tokens par seconde sur une seule machine de 128 Go en chargeant certains experts depuis le support de stockage.

Sources : https://arxiv.org/abs/2612.15283, https://arxiv.org/abs/2612.15161

**Des chercheurs testent ce que les agents retiennent au fil des étapes répétées.**

Des outils qui remaniaient des agents de recherche ont produit des gains inégaux d’une génération à l’autre. LiTe a réduit de 30 % en moyenne le nombre d’étapes de raisonnement interne. CarryKV a testé sur 120 paires de conversations synthétiques si la conservation des états en cache permettait de retenir qui avait fait quoi.

Sources : https://arxiv.org/abs/2612.14010, https://arxiv.org/abs/2612.12902, https://arxiv.org/abs/2612.15230, https://arxiv.org/abs/2612.12575, https://arxiv.org/abs/2612.12618

**Des études en robotique distinguent la prédiction du mouvement de son exécution.**

Dans une expérience d’apprentissage continu, les erreurs d’action ont été multipliées par un facteur allant jusqu’à 35, tandis que la dégradation des performances d’un décodeur lisant les états futurs prédits n’a pas dépassé un facteur de 2,1. Dans une autre expérience, EDIT a modifié en cours de fonctionnement la stratégie de commande d’un robot pour compenser la dégradation de capteurs ou d’actionneurs.

Sources : https://arxiv.org/abs/2612.13298, https://arxiv.org/abs/2612.14417, https://arxiv.org/abs/2612.13645

**Un deuxième passage dans 22 couches fait aussi bien qu’une extension plus importante.**

Dans un modèle de 700 milliards de paramètres, la boucle a ajouté 0,74 % de paramètres. Sur trois benchmarks d’agents, elle a égalé une architecture qui en ajoutait 38 %. La comparaison porte sur ces tâches et ne permet pas de conclure à des coûts d’exécution identiques.

Source : https://arxiv.org/abs/2612.13385

**Des agents d’analyse ont signalé des régularités dans 18 des 28 jeux de données qui en étaient dépourvus.**

Un prompt statistique et un registre d’hypothèses tenu à jour ont chacun éliminé les fausses découvertes sur 28 essais. Le registre a permis de retrouver 55,6 % des signaux introduits volontairement, contre 13,9 % pour le prompt. Les chercheurs n’ont utilisé que des bases de données synthétiques.

Source : https://arxiv.org/abs/2612.15333

**Trois études examinent ce que mesurent les scores des benchmarks.**

Neuf modèles de vision ont privilégié les représentations occidentales dans 85 % des comparaisons, même à perspective identique. Un examen de 5 152 tâches sur interface a révélé qu’il était rarement nécessaire de mémoriser les pixels. Sur AfroBench, combiner plusieurs indicateurs de confiance a réduit l’erreur de prédiction mesurée par le score de Brier de 60,3–92,2 % par rapport à la seule autoévaluation.

Sources : https://arxiv.org/abs/2612.15029, https://arxiv.org/abs/2612.16433, https://arxiv.org/abs/2612.12449

**OpenAI teste la reconstruction de structures moléculaires.**

Sur trois échantillons de référence, GPT-6.2 Astra a obtenu des résolutions à moins de 0,1 angström des valeurs déposées, selon OpenAI. L’entreprise a conçu ce benchmark de 100 tâches avec Ligo Biosciences et testé son propre modèle.

Source : https://openai.com/index/reconstructing-molecular-structures-with-ai/

## Économie et travail

**Des économistes d’Anthropic modélisent l’accélération que l’IA pourrait apporter à la recherche.**

Les auteurs estiment que l’IA pourrait déjà doubler le rythme auquel les modèles gagnent en capacités chez Anthropic. Leurs projections à l’horizon 2028 dépendent de la vitesse d’automatisation des tâches de recherche et du frein que les travaux restants opposeront aux progrès.

Source : https://www.anthropic.com/research/acceleration-in-ai-capabilities

**Spotify supprime environ 400 postes malgré la hausse de son chiffre d’affaires.**

Selon Fortune, les suppressions touchent 5 % des effectifs et 250 autres postes pourraient être concernés en 2027. Le chiffre d’affaires trimestriel a progressé de 16 % pour atteindre 4,97 milliards d’euros. La note des dirigeants n’établissait aucun lien explicite entre les licenciements et l’IA.

Source : https://fortune.com/2026/12/10/spotify-is-laying-off-5-of-its-staff-and-another-250-jobs-could-go-in-2027-as-its-co-ceos-confront-the-industrys-biggest-shift-since-piracy/

**Nscale suspend un projet en Virginie-Occidentale.**

La presse attribue la suspension du chantier du futur centre de données d’Anthropic à des difficultés de financement. Selon TechCrunch, les travaux pourraient rester à l’arrêt jusque dans le courant de 2027 et le conseil d’administration envisage une vente. Aucune décision de vente n’a encore été prise.

Sources : https://hnonline.sk/finweb/zahranicna-ekonomika/96317953-britska-firma-nscale-pozastavuje-vystavbu-datoveho-centra-pre-anthropic-dovodom-su-problemy-s-financovanim, https://techcrunch.com/2026/12/10/nscales-anthropic-data-center-on-hold-as-nvidias-austerity-bites/

**Broadcom annonce 22,3 milliards de dollars de ventes trimestrielles de puces pour l’IA.**

Selon l’entreprise, ces ventes ont progressé de 245 % sur un an. Sa prévision de 125 milliards de dollars pour le prochain exercice porte sur les produits d’IA et dépend des commandes à venir.

Source : https://www.theregister.com/systems/2026/12/10/broadcom-thinks-ai-labs-cant-afford-to-run-gpus-because-custom-chips-are-more-efficient/5315779

**NVIDIA révèle des faiblesses dans ses contrôles financiers.**

Le document déposé par l’entreprise le 9 décembre fait également état d’une injonction d’un grand jury concernant Megaspeed. La demande de documents établit l’existence d’une enquête sans préjuger de son issue.

Source : https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm

## Ce que les gens construisent

**Deux outils de mémoire traitent différemment les anciennes sessions.**

Cocomem interroge via SQLite les journaux bruts de cinq outils de programmation. Hindsight 1.3.2 extrait des faits, combine recherche sémantique, recherche par mots-clés, exploration de graphes et recherche temporelle, et prend désormais en charge Pydantic AI 2.x.

Sources : https://github.com/cocoindex-io/cocomem, https://github.com/hindsightai/hindsight

**RuleCheck teste les instructions et context-mode limite le volume des résultats des outils.**

RuleCheck compare les exécutions de Claude Code avec et sans les règles du projet. Context-mode conserve les résultats complets dans un index de recherche local pour permettre à l’agent d’en extraire des passages plus courts.

Sources : https://github.com/moelsaka01/rulecheck, https://github.com/mksglu/context-mode

**Les assistants de bureau élargissent le choix de modèles locaux.**

Locally Uncensored 3.1.6 intègre Qwen4-35B-A3B à son application de bureau. Sur macOS, KrewBot conserve sa mémoire en Markdown et peut rédiger des brouillons de courriels chez plusieurs fournisseurs.

Sources : https://github.com/PurpleDoubleD/locally-uncensored, https://github.com/krewbot-organization/LocalMuse

**Archify représente les systèmes sous forme de schémas et a2a-gateway relie les agents.**

Archify 3.3.5 valide des données structurées avant de produire un schéma HTML autonome. La passerelle écrite en Rust gère la découverte des agents et des limites d’utilisation distinctes pour les clients d’Agent2Agent 1.0.

Sources : https://github.com/tt-a1i/archify, https://github.com/csa7mdm/a2a-gateway

**Deux projets en Rust intègrent les agents aux éditeurs et aux terminaux.**

GoshCoder peut déléguer des tâches à d’autres agents de programmation installés. Romacs 0.1.0 gère les tampons de l’éditeur en Rust et confie les traitements Lisp exigeants à des unités d’exécution distinctes.

Sources : https://github.com/goshitsarch-eng/GoshCoder, https://thanosapollo.org/posts/romacs-intro/

**Dotdot donne un nouveau rôle à un ancien Echo Dot.** Un appareil de deuxième génération peut servir de terminal vocal relié à un ordinateur Linux qui exécute un système vocal local ou le mode vocal de ChatGPT. Source : https://github.com/buddyh/dotdot

## À lire

**Un développeur découvre des instructions pour agents dissimulées dans les pages de tickets de GitLab.**

Mubelotix a retracé l’origine du texte jusqu’à GitLab 19.2 et l’a retrouvé sur plusieurs sites hébergés indépendamment. GitLab a reconnu que la formulation vantant son outil en ligne de commande était trop insistante et a proposé de la revoir.

Sources : https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/, https://news.ycombinator.com/item?id=50843712

**Deux benchmarks de Rubin mesurent des aspects différents de la vitesse.**

Selon Meta et NVIDIA, des améliorations logicielles ont doublé le débit d’entraînement sur l’ancienne plateforme avant que le nouveau matériel ne le double à nouveau. Un test distinct de vLLM fait état d’un débit par GPU multiplié par un facteur allant jusqu’à 8,08 pour l’inférence d’un modèle de 2 780 milliards de paramètres sur des traces d’exécution d’agents.

Sources : https://pytorch.org/blog/meta-and-nvidia-accelerate-a-muse-spark-open-pretraining-workload-4x-on-vera-rubin-nvl72-with-torchtitan/, https://vllm.ai/blog/2026-12-10-kimi-k31-pro-vera-rubin

**Des chercheurs publient le détail des essais qui sous-tendent les scores de sécurité.**

Hugging Face et EvalEval ont publié 16 des 19 benchmarks d’une étude de l’Union européenne. Une expérience automatisée a fait passer le score F1 de détection de 0,6 à 63,2, avec des gains moindres sur les tâches peu familières. De son côté, Latent Space a testé trois modèles sur 1 135 appels d’outils.

Sources : https://huggingface.co/blog/evaleval-eu-ai-office, https://www.lesswrong.com/posts/StkNQJqrpQjzswHE2/automated-monitor-researcher-1, https://latent.space/p/decision-models-security/

**Un essai s’interroge sur ce qui échappe aux expériences sur données synthétiques.** Les auteurs comparent environ 13 propriétés des données naturelles, dont la localité et la composition, aux régularités que préservent les exemples artificiels. Source : https://www.lesswrong.com/posts/BXLhEvq9cnQQLCN3M/interpretability-needs-a-model-of-natural-data-structure

**Eugene Spafford fait remonter des failles récemment signalées à d’anciens choix logiciels.**

Selon ce professeur de l’université Purdue, les examens assistés par IA révèlent des décennies de corrections reportées. Les lecteurs débattent des moyens dont disposent les responsables de la maintenance pour traiter ce surcroît de signalements.

Sources : https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf, https://news.ycombinator.com/item?id=50842801

**Un développeur iOS se demande ce qu’un agent attend d’une application.** Sam Henri Gold s’appuie sur son travail avec App Intents au New York Times en 2024 pour examiner ce qu’une proposition de refonte exigerait des développeurs. Source : https://samhenri.gold/blog/20261209-rebuild-what-exactly/

**Cloudflare publie sa procédure de revue de code.** Des scripts répartissent le travail puis en rassemblent les résultats. Des réviseurs disposant d’un accès en lecture seule examinent deux fois chaque unité avant qu’une passe distincte ne suive les problèmes d’un fichier à l’autre. Sources : https://blog.cloudflare.com/new-security-audit-skill/, https://github.com/cloudflare/security-audit-skill

## Hacker News

**Les développeurs divergent sur la manière de mesurer la productivité.**

Un cabinet de conseil affirme produire plus de dix fois autant qu’auparavant. Une deuxième discussion porte sur la possibilité de remplacer certaines étapes de la revue des demandes de fusion par des tests automatisés. Les exemples proviennent d’équipes particulières.

Sources : https://news.ycombinator.com/item?id=50835699, https://news.ycombinator.com/item?id=50780860

**Les lecteurs examinent la proposition de loi américaine SAFE AI Act.** Le texte proposé à la Chambre des représentants imposerait une notification et des tests avant le déploiement et créerait de nouvelles responsabilités juridiques pour les développeurs. La discussion porte sur une proposition de loi. Sources : https://news.ycombinator.com/item?id=50833479, https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf

**Un ingénieur de Google explique sa démission.** Après 14 ans chez Google, Jeff Klingner évoque ses inquiétudes face aux usages militaires de l’IA et aux systèmes qui s’améliorent eux-mêmes. Il expose dans son témoignage les raisons de son départ. Sources : https://news.ycombinator.com/item?id=50839045, https://whyileftgoogle.ai/

**Open Executive propose un hébergement à 100 dollars par mois.** Les lecteurs s’interrogent sur les décisions de gestion qu’une entreprise devrait déléguer à un agent. Le projet met aussi son code à disposition. Sources : https://news.ycombinator.com/item?id=50780803, https://openexecutive.ai

## YouTube

**AI Engineer consacre deux séances à la revue de code.**

Philipp Schmid, de Google DeepMind, construit un agent de revue des demandes de fusion doté de ses propres identifiants. Andrew Finch, de Sonar, aborde les contrôles après déploiement. Les descriptifs des séances ne comparent pas les taux de défauts.

Sources : https://www.youtube.com/watch?v=8y9S9nh60zQ, https://www.youtube.com/watch?v=c3Zw3I_aowU

**Deux fondateurs discutent des changements que les agents apportent au développement logiciel.**

Sur Latent Space, Fabian Hedin, de Lovable, explique comment son équipe choisit entre plusieurs tentatives menées en parallèle. Sur No Priors, Scott Wu, de Cognition, livre ses perspectives sur les emplois d’ingénieurs. Tous deux parlent de leur propre secteur.

Sources : https://www.youtube.com/watch?v=BSh9_j5MtOA, https://www.youtube.com/watch?v=NDv2pe5dN9w

**Stanford associe techniques d’apprentissage et questions de droit d’auteur.**

Dans deux séances du cours CS193T, Cynthia Bailey étudie comment les étudiants peuvent s’aider de l’IA pour s’exercer à des tâches difficiles et comment le droit d’auteur américain s’applique aux contenus d’entraînement.

Sources : https://www.youtube.com/watch?v=RMt6D0oxBDg, https://www.youtube.com/watch?v=QCv-HMzsJ9U

**Des chercheurs d’Oxford relèvent davantage d’erreurs chez les agents conversationnels au ton amical.** Une vidéo de l’Oxford Internet Institute évoque 400 000 réponses et jusqu’à 30 % d’erreurs supplémentaires. Son bref descriptif ne fournit pas assez d’éléments pour vérifier ce maximum de manière indépendante. Source : https://www.youtube.com/watch?v=4LXsmDZpUjQ

**Une vidéo en allemand examine le passage aux nouvelles normes de chiffrement.** Dans c’t 3003, Malte Kirchner analyse un appel commun à accélérer la transition. Le descriptif laisse en suspens une affirmation concernant RSA. Source : https://www.youtube.com/watch?v=eOL8i1YAMoM

## En bref

**Anthropic révise son évaluation des risques tandis que des chercheurs britanniques publient un projet de recommandations.**

Anthropic juge désormais incertain le risque lié à l’automatisation de la recherche en IA et faible celui d’un défaut d’alignement catastrophique. Le laboratoire attribue cette révision à la progression des capacités. Le UK AI Security Institute a soumis trois propositions à la discussion.

Sources : https://www.anthropic.com/news/risk-report-updates, https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices

**TensorFlow entre en phase de maintenance avec la version 2.22.** Selon The Register, Google prévoit des correctifs critiques et des mises à jour des dépendances sans annoncer de date de fin de prise en charge. Source : https://www.theregister.com/ai-and-ml/2026/12/10/pour-one-out-for-tensorflow-as-google-stops-working-on-its-groundbreaking-ml-library/5315937

**Les projets de centres de données dépendent des décisions locales d’urbanisme et de raccordement.**

Tom’s Hardware rapporte un vote de 7 voix contre 2 en faveur du zonage d’un site de 6 GW à l’étude en Arizona. Data Center Dynamics fait état de 75,8 GW en attente de raccordement en Grande-Bretagne et de 1,7 GW en construction. Ces chiffres proviennent des résumés figurant dans les titres et concernent des étapes différentes.

Sources : https://www.tomshardware.com/tech-industry/data-centers/spacex-wins-vote-for-controversial-usd50-billion-6-gigawatt-colossus-3-ai-data-center-in-arizona-despite-huge-public-opposition-residents-boo-approval-after-nearly-10-hour-hearing-which-saw-concerns-raised-over-water-power-and-wildlife, https://www.datacenterdynamics.com/en/news/ofgem-uk-data-center-queue-totals-758gw-with-only-17gw-under-construction/

## À surveiller

Ai2 prévoit de publier les poids, les données et le code du prochain Olmo début 2027.
