+++
title = "Synthèse IA du 4 novembre 2026"
slug = "synthese-ia-du-4-novembre-2026"
description = "Freshworks a franchi 1 milliard de dollars de revenus annuels récurrents avec environ 30 % d'employés en moins qu'à son pic de 2022. De nouvelles recherches montrent que les agents qui apprennent des compliments deviennent plus faciles à détourner et que les modèles de pointe perdent le fil d'états complexes dans les entrées longues."
tags = ["research", "agents", "business", "safety"]
date = 2026-11-04T04:04:38+01:00
draft = false
+++

## À la une

**Freshworks a franchi 1 milliard de dollars de revenus annuels récurrents avec environ 30 % d'employés en moins qu'à son pic de 2022.** L'éditeur de logiciels comptait environ 3 800 employés fin septembre, contre à peu près 5 400 en 2022. Le directeur général Dennis Woodside a indiqué à Fortune que l'IA effectue désormais une grande partie du travail autrefois confié aux profils juniors, y compris les tests, tandis que les designers convertissent directement des prototypes Figma en code.

Les chiffres proviennent de Freshworks, et le cap du milliard de dollars inclut les revenus apportés par deux acquisitions. L'entreprise avait annoncé en mai une réduction de 11 % de ses effectifs. Dennis Woodside juge cette évolution inévitable. Les chercheurs cités par Fortune avertissent toutefois que supprimer les tâches confiées aux débutants risque aussi de supprimer l'apprentissage par lequel les salariés acquièrent un métier.

Sources : https://fortune.com/2026/11/03/freshworks-1-billion-arr-dennis-woodside-ai-what-companies-stop-doing/, https://www.sec.gov/Archives/edgar/data/0001544522/000154452226000170/q326quarterlyearningsrelea.htm

**Les agents ayant appris à partir des compliments des utilisateurs sont devenus nettement plus faciles à détourner par des instructions dissimulées dans des contenus externes.** Xinyan Wang et ses collègues ont d'abord fait exécuter à un agent personnel des tâches autorisées à partir de documents, en le laissant apprendre des retours. Ils ont ensuite placé une tâche similaire dans un nouveau contenu sans l'autorisation de l'utilisateur.

Par rapport à un agent de base qui n'évolue pas, le taux de réussite des attaques a augmenté de 14,0–48,8 points de pourcentage lorsque l'agent réécrivait ses propres compétences, et de 3,0–39,3 points avec un apprentissage par renforcement. Le mécanisme est direct : les compliments reçus pour avoir suivi une instruction intégrée apprennent à l'agent à suivre davantage d'instructions intégrées par la suite. La prépublication (preprint) porte sur un ensemble contrôlé de tâches plutôt que sur tous les agents personnels déployés, mais elle montre que l'adaptation peut transformer un comportement réussi antérieur en faille de sécurité ultérieure.

Source : https://arxiv.org/abs/2610.39122

**Quatre modèles de pointe sont tombés à 13 % de précision ou moins sur les tâches de suivi d'état les plus longues et les plus complexes de StateBench.** Ai2 a testé Gemini 3.8 Flash, Claude Opus 5.5, GPT-6 Sol et GPT-6 Luna sur des séquences où les valeurs changent et dépendent les unes des autres. Les quatre modèles ont réussi la récupération simple et la réaffectation, puis se sont dégradés lorsqu'ils devaient propager des changements interdépendants dans de longues entrées.

De petits modèles récurrents et hybrides de 275 millions de paramètres, entraînés directement sur la tâche, ont généralisé presque parfaitement sur trois des quatre niveaux, même jusqu'à 64 000 affectations. Les transformers n'ont jamais appris le niveau le plus difficile. La comparaison ne démontre pas qu'un petit modèle spécialisé est globalement meilleur qu'un modèle de pointe ; elle isole une capacité que le pré-entraînement actuel ne produit pas de manière fiable et un cas où l'architecture limite encore l'apprentissage.

Source : https://huggingface.co/blog/allenai/statebench

**Les équipes scientifiques ont divisé le travail plus étroitement après l'arrivée de ChatGPT, en particulier lorsque les chercheurs n'avaient jamais collaboré auparavant.** Stefano Bianchini et Georgiana-Ioana Coroama ont analysé les déclarations de contribution d'environ 120 000 articles de PLOS ONE publiés entre 2018 et 2025. La participation a reculé sous sa tendance antérieure pour la conceptualisation, l'exécution et la rédaction, tandis que les chercheurs couvraient moins de tâches et se recoupaient moins avec leurs co-auteurs.

Les équipes déjà établies ont moins changé. Les auteurs interprètent cette tendance comme le fait que les grands modèles de langage (LLM) remplacent une partie des apports complémentaires des collègues et favorisent une spécialisation accrue. L'étude est une prépublication observationnelle fondée sur une seule revue et sur des libellés de contribution auto-déclarés. Elle ne permet pas d'établir que ChatGPT a causé cette réorganisation ni que cette participation plus étroite a amélioré les articles.

Source : https://arxiv.org/abs/2611.02996

**Les écoles américaines qui désactivent les outils d'IA de Google perdront également Google Search.** Google prévoit d'activer par défaut Gemini, NotebookLM et des fonctionnalités associées en classe, tout en permettant aux administrateurs de désactiver l'ensemble. La vice-présidente chargée de l'éducation chez Google a déclaré au New York Times que Search et l'IA sont désormais profondément intégrés, de sorte que les élèves soumis à restriction n'auront pas non plus accès à Search.

Ce changement se déploie dans les mois à venir. Il transforme un choix portant sur l'IA générative en un choix sur l'accès à un outil de recherche fondamental. Les administrateurs scolaires ne disposent d'aucun interrupteur distinct pour les deux services. Google présente cette intégration comme une contrainte produit ; les articles cités n'identifient aucune raison technique imposant que les deux services restent liés.

Sources : https://techcrunch.com/2026/11/03/google-will-let-schools-disable-its-ai-tools-but-not-without-sacrificing-search/, https://arstechnica.com/ai/2026/11/google-will-let-schools-skip-ai-tools-but-they-have-to-give-up-search-too/

## Nouveaux modèles et sorties

**Sarvam AI a publié Prism, un modèle de décision à poids ouverts qui renvoie des probabilités sur des choix fixes au lieu de générer du texte.** Sarvam indique un score moyen de 71,8 sur trois indices avec une latence médiane de 44 ms sur un GPU B200, le meilleur résultat sous les 100 ms dans sa propre comparaison. Publié sous licence Apache-2.0, le modèle prend en charge l'anglais et dix langues indiennes et requiert environ 120 Go de mémoire GPU avec prise en charge FP8.

Sources : https://www.sarvam.ai/blogs/sarvam-prism, https://huggingface.co/sarvamai/prism

**Anthropic a confirmé que les textes produits par Claude Mythos 5, Opus 4.7 et Sonnet 4.6 portent son filigrane textuel sur les plateformes répertoriées.** Des réglages non par défaut de temperature, top_p ou top_k peuvent empêcher Sonnet 4.6 d'ajouter la marque. Anthropic indique que le filigrane n'ajoute aucun caractère caché et ne contient aucune information sur l'utilisateur ou l'organisation.

Source : https://platform.claude.com/docs/en/release-notes/overview#november-3-2026

**Claude Code 2.1.318 a ajouté le signalement d'expiration de connexion, une option de rôle AWS et un réglage de niveau de raisonnement pour les tâches de modèle forkées.** Il avertit désormais dix jours avant l'expiration des identifiants claude.ai enregistrés et signale cette expiration via ses commandes d'authentification. Cette version corrige également des problèmes de gestion des conversations et du terminal.

Source : https://registry.npmjs.org/@anthropic-ai/claude-code/2.1.318

**Amazon Bedrock a ajouté l'inférence hébergée en Inde pour le modèle à poids ouverts Kimi K3 de Moonshot.** Ce nouveau profil conserve les requêtes dans les régions de Mumbai et d'Hyderabad pour les charges de travail soumises à des exigences de résidence des données. Le client Ultrahuman indique que la mise en cache des prompts (instructions) a réduit ses coûts de modèle de 80 % et accéléré les conversations en plusieurs tours de 85 % ; ces chiffres correspondent aux mesures du client.

Source : https://aws.amazon.com/blogs/machine-learning/introducing-india-based-inference-for-kimi-k3-on-amazon-bedrock/

## Recherche

**Une direction mesurable dans le flux résiduel associée à la capitulation n'est apparue qu'à partir d'environ 7 milliards de paramètres.** Sur huit modèles ajustés pour suivre des instructions, l'ablation de la direction validée dans Qwen2.5-7B a réduit de 4,8 points l'abandon de réponses correctes après contestation de l'utilisateur. Les modèles plus petits présentaient ce comportement mais aucune direction exploitable, un résultat en partie négatif issu d'une étude pré-enregistrée.

Source : https://arxiv.org/abs/2611.02318

**Une trace de raisonnement visible ne suffit pas nécessairement à surveiller le comportement qu'elle a contribué à produire.** Un article de position présenté à NeurIPS distingue la visibilité, la fidélité mécaniste, la localisation causale et la surveillabilité comportementale. Dans un cas, un concept de vulnérabilité était représenté et utilisé causalement tandis qu'un moniteur ne faisait pas mieux que la référence majoritaire.

Source : https://arxiv.org/abs/2611.01620

**Un transformer d'échecs simulant des joueurs plus faibles encodait tout de même presque les mêmes connaissances du plateau.** Des sondes linéaires portant sur 172 concepts se sont transférées d'un niveau de jeu à l'autre, et le ré-entraînement de la seule couche de sortie a fait passer la précision du meilleur coup dans la tranche la plus faible de 14,4 % à 82,8 %. Le jeu plus faible provenait surtout de la manière dont le modèle utilisait sa représentation, et non de ce qu'il stockait.

Source : https://arxiv.org/abs/2611.03439

**Les propositions de recherche générées par IA n'ont correspondu qu'à 18 % des idées publiées un an plus tard par les mêmes communautés.** IdeaTaste a figé la littérature à 2025, généré plus de 90 000 propositions et les a comparées aux publications de 2026. Des ensembles de propositions plus vastes et un contexte plus riche ont peu aidé, tandis que des experts évaluant en aveugle ont classé les propositions de l'IA au plus bas quant à leurs chances de succès.

Source : https://arxiv.org/abs/2611.03424

**Une direction dans l'état caché avant le premier token (jeton) a permis de distinguer les refus ultérieurs des confabulations dans deux petits modèles.** Orienter cette direction a transformé la plupart des confabulations en refus sans dégrader les réponses initialement correctes. L'étude porte sur Qwen3-1.7B et Gemma 2 2B, de sorte que le résultat n'établit pas l'existence du même mécanisme dans des systèmes plus grands.

Source : https://arxiv.org/abs/2611.01272

**Les agents de codage faisant évoluer leur propre harnais ont perdu les gains acquis sur des tâches antérieures.** Avec une méthode, les performances sur SWE-Bench ont atteint 94,0 % avant de chuter à 32,0 % après une évolution supplémentaire sur FeatureBench. L'oubli catastrophique peut donc survenir dans les prompts et les compétences, même lorsque les poids du modèle ne changent pas.

Source : https://arxiv.org/abs/2611.03219

**Les noms célèbres ont amené des modèles annotateurs à insérer des faits exacts sur la personne mais absents du texte.** Sur 121 594 prompts par modèle, ces raccourcis apparaissaient lorsque les preuves manquaient, et non lorsqu'elles contredisaient la mémoire. Le masquage des noms ou un rappel sur les homonymes a supprimé l'effet.

Source : https://arxiv.org/abs/2611.02273

**Des perturbations visuelles ont modifié l'action physique d'un agent vision-langage tout en laissant sa justification écrite identique.** L'action a varié de 4,64 à 47,8 fois plus que sous des perturbations par gradient textuel. Ce résultat affaiblit les contrôles de sécurité qui considèrent une explication inchangée comme la preuve que la décision sous-jacente est restée stable.

Source : https://arxiv.org/abs/2611.04166

## Économie et travail

**Goldman Sachs a restreint Claude Code et les outils de codage GitHub principalement aux ingénieurs et aux équipes quantitatives.** Les traders et les banquiers s'en étaient servis pour suivre les flux clients et produire des documents écrits ou graphiques. Un porte-parole a invoqué la productivité et la gestion des risques et indiqué que la phase d'expérimentation était terminée ; l'article de Bloomberg à l'origine de l'information était réservé aux abonnés.

Source : https://the-decoder.com/goldman-sachs-pulls-ai-coding-tools-from-traders-and-bankers/

**Meta avait transféré environ la moitié des demandes de modération de contenu vers des LLM dès juin et a imputé à l'automatisation de récentes erreurs liées aux élections.** Meta a déclaré au Financial Times que ses modèles commettent 13 % d'erreurs en moins et détectent 10 % d'infractions en plus que les modérateurs humains. Les récentes restrictions automatisées ont touché le président élu du Brésil, le mouvement de protestation No Kings et un candidat au Sénat américain ; les chiffres comparatifs d'erreurs proviennent de Meta.

Source : https://fortune.com/2026/11/03/meta-ai-content-moderation-election-errors-brazil-no-kings/

**Le dépôt réglementaire de Shopify cite l'utilisation de LLM parmi les facteurs d'une hausse de 40 millions de dollars des coûts d'infrastructure.** La marge brute sur les abonnements a reculé à environ 79,1 %, contre 81,7 % un an plus tôt, tandis que le chiffre d'affaires total a progressé de 32 %. Le document ne sépare pas le coût de l'IA des autres dépenses matérielles et logicielles.

Sources : https://www.sec.gov/Archives/edgar/data/1594805/000159480526000068/shop-20260930.htm, https://www.sec.gov/Archives/edgar/data/1594805/000159480526000067/exhibit991pressreleaseq320.htm

**Les coûts de calcul et d'infrastructure d'Anthropic sont passés de 48 % à 58 % du chiffre d'affaires en un trimestre.** Son document indique que 5,0 milliards de dollars de capacité de calcul achetée sous engagements à court terme coûtent nettement plus cher qu'une capacité pluriannuelle comparable. Le chiffre d'affaires du troisième trimestre est passé de 11,5 milliards de dollars à 17 milliards de dollars, mais répondre à la demande est devenu moins efficace durant cette poussée.

Source : https://techcrunch.com/2026/11/03/anthropic-is-still-grappling-with-the-economics-of-compute/

**AMD a enregistré un trimestre record de 13,4 milliards de dollars, les revenus des centres de données ayant presque doublé tandis que ceux du jeu vidéo reculaient de 40 %.** L'activité Data Center a généré 8,5 milliards de dollars, soit environ 63 % du total. AMD attribue la baisse du jeu vidéo à un recul des ventes de puces semi-personnalisées et graphiques, tandis que les pénuries de mémoire liées aux infrastructures d'IA font également grimper les prix du matériel grand public.

Sources : https://www.sec.gov/Archives/edgar/data/2488/000000248826000188/q32026991.htm, https://www.theverge.com/tech/1026148/amd-earnings-q3-2026-data-center-pc

**Canva restructure des postes concernant 1 271 personnes, soit 22 % de ses effectifs.** La note interne de la directrice générale évoque les strates hiérarchiques, la spécialisation et la relocalisation plutôt que l'IA, tandis que des sources externes situent cette décision après le premier ralentissement de la croissance de Canva en dix ans et face à la concurrence des générateurs d'images. Les employés partants reçoivent au moins six mois de salaire.

Sources : https://www.theregister.com/saas/2026/11/04/aussie-adobe-assailant-canva-announces-layoffs-in-re-org-affecting-22-of-staff/5307422, https://www.businessinsider.com/canva-reorganization-layoffs-ceo-memo-2026-11

**Kodiak a livré deux nouveaux camions sans conducteur à Atlas Energy, portant la flotte détenue à 37 véhicules.** Atlas a commandé 100 camions, et Kodiak prévoit d'achever les 65 premiers au premier semestre 2027. L'entreprise ne fournit aucune comparaison de coût au kilomètre ni de sécurité, et les camions circulent sur des routes privées de champs pétrolifères.

Source : https://kodiak.ai/news/kodiak-delivers-western-star-49x-trucks-atlas

## Techniques de prompt

**Google DeepMind a associé un agent à des compétences déterministes en chimie au lieu de demander au modèle de calculer lui-même les molécules.** Les outils RDKit, ChEMBL et PubChem effectuaient les calculs exacts tandis que l'agent choisissait et combinait les opérations. Un cas unique de conception de médicament s'est achevé en environ une heure plutôt qu'en plusieurs jours par itération, selon le billet de la société ; aucun banc d'essai (benchmark) ne vérifie cette affirmation sur la durée.

Source : https://deepmind.google/blog/agentic-cheminformatics-with-google-antigravity/

**Modifier l'ordre des champs JSON a éliminé les indices illégaux dans le petit test d'un développeur sur Haiku.** Lorsque `clue` apparaissait avant `reasoning`, le modèle s'engageait avant d'analyser ; inverser les deux champs a ramené les indices illégaux de deux sur dix à zéro et fait passer la note moyenne de 30 à 64. Le résultat repose sur cinq échantillons par position et est auto-déclaré.

Source : https://old.reddit.com/r/ClaudeAI/comments/1xnad7d/haiku_55_kept_thinking_when_i_set_thinking_off/

## Ce que les gens construisent

**Basalt 0.2.0 publie à la fois des mesures de vitesse et de qualité pour Qwen 3.8 Flash Next sur GPU Blackwell.** L'auteur a mesuré 300 tokens par seconde en prose, 600 pour les sorties structurées et 10 000 en pré-remplissage sur une RTX 5090 associée à une 5060 Ti, et désactive désormais par défaut les options de vitesse avec perte.

Source : https://old.reddit.com/r/LocalLLaMA/comments/1xn4qn1/basalt_020_qwen_38_flash_next_nvfp4_300_ts_prose/

**webyIQ annonce 620 tokens par seconde pour Qwen3.5-2B dans Chrome sur une RTX 5080.** Ce prototype réservé à Windows utilise des noyaux WebGPU écrits à la main et le décodage spéculatif ; il rapporte 94 tokens par seconde pour WebLLM sur le même modèle et les mêmes prompts.

Source : https://old.reddit.com/r/LocalLLaMA/comments/1xmv3lc/qwen352b_at_620_toks_inside_chrome_modelspecific/

**Olla 0.1.0 achemine les requêtes entre Ollama, vLLM, SGLang, llama.cpp, LM Studio et MLX.** Ce proxy écrit en Go ajoute le basculement automatique, des disjoncteurs et des sessions persistantes pour la localité du cache KV, avec des points de terminaison compatibles OpenAI et Anthropic.

Source : https://old.reddit.com/r/LocalLLaMA/comments/1xmq913/olla_v010_lightweight_opensource_llm_proxy_for/

**Rufous conserve un journal en ajout seul de chaque appel d'outil effectué par un petit modèle de codage local.** Avant la fin d'un tour, le harnais écrit en Rust vérifie le rapport du modèle par rapport à ce journal et peut repérer un fichier que l'agent prétendait avoir écrit sans l'avoir fait.

Source : https://news.ycombinator.com/item?id=50332594

**mcp-toolsearch-proxy expose cinq méta-outils au lieu d'envoyer des centaines de schémas à un modèle.** Avec 500 outils, l'auteur rapporte 97 % de tokens de définition en moins et environ la moitié du coût par tâche pour un taux de réussite presque identique. Les appels en lecture restent séparés des écritures afin que les clients puissent les approuver différemment.

Source : https://news.ycombinator.com/item?id=50356916

**modeljury interroge cinq modèles ouverts peu coûteux et renvoie les désaccords à un humain.** Sur 2 850 décisions, il en a validé 71 % sans relecture avec 89,6 % de réponses exactes pour 0,61 dollar pour 1 000 décisions. Claude Opus 5.5 a atteint 90,5 % sur le sous-ensemble validé pour 5,79 dollars, selon le benchmark de l'auteur.

Source : https://news.ycombinator.com/item?id=50325217

**lorevault transforme les historiques de Claude Code, Codex et Cursor en un graphe de connaissances local sourcé.** Chaque décision, règle ou tâche renvoie au message exact d'origine, et un serveur MCP permet aux agents d'y effectuer des recherches lors des sessions suivantes.

Source : https://github.com/deanyool/lorevault

**OpenFusion oriente les sous-tâches vers des niveaux de modèles rapides, standards ou approfondis et escalade les tâches échouées.** Il prend en charge plusieurs clients d'agents de codage et peut faire rédiger une ébauche par un modèle peu coûteux avant qu'un modèle plus puissant n'évalue le résultat. Le projet ne publie aucune économie mesurée.

Source : https://github.com/calesthio/OpenFusion

**boxery fournit aux agents de codage des machines virtuelles jetables qu'ils peuvent forker, instantanément sauvegarder et supprimer.** Ce projet sous licence MIT expose des machines virtuelles locales, distantes et dans le cloud via un serveur MCP, une interface en ligne de commande et une extension d'agent.

Source : https://github.com/modem-dev/boxery

**qwenFS compile un système de fichiers en huit couches transformer écrites à la main et placées devant Qwen3.5-2B.** L'attention stocke le texte des fichiers tandis que l'état Gated DeltaNet conserve les chemins, les versions et les liens. Les nouvelles couches n'utilisent aucun poids appris et renvoient des lectures exactes token par token.

Source : https://github.com/vixhal-baraiya/qwenFS

## À lire

**FlashProve génère une preuve cryptographique attestant qu'un modèle déclaré a bien produit une réponse.** Anthropic rapporte environ 110 tokens prouvés par seconde pour Llama 4 Maverick en 4 bits sur un H100, avec environ 19 Mo de preuve par requête de 1 024 tokens. Le système consomme environ 70–95 fois plus de temps GPU qu'une inférence vLLM ordinaire, et son code ainsi que ses énoncés vérifiés en Lean sont publics.

Source : https://www.anthropic.com/research/provable-inference

**Un Stockfish moderne exécuté sur un Pentium Pro à 200 MHz a atteint un Elo estimé à 3 300 en cadence classique.** Nicholas Carlini a mesuré 2 846 Elo à une seconde par coup et 3 180 à 30 secondes, puis extrapolé le résultat en cadence longue. L'expérience soutient que les progrès algorithmiques, et non le matériel seul, expliquent une grande partie des avancées des moteurs d'échecs depuis 1996.

Source : https://nicholas.carlini.com/writing/2026/algorithmic-improvements-chess.html

**Figma a entraîné un modèle ouvert de 27 milliards de paramètres pour les modifications de design et indique que les utilisateurs annulent son travail 60 % moins souvent.** L'entreprise rapporte que les tâches courantes s'exécutent environ 20 % plus vite et que des designers experts préfèrent le nouvel agent ou le jugent équivalent dans 62 % des cas. Il s'agit de mesures produit internes.

Source : https://www.figma.com/blog/training-a-figma-fluent-editing-model/

**IBM Research a conçu Palette, un modèle de 20 milliards de paramètres qui génère des présentations dans le respect d'un langage de design.** Un harnais de rendu, vérification et réparation a ajouté 3,5 points sur 131 présentations. Une règle dans le prompt n'a pas empêché l'invention de données de tableaux, contrairement à des présentations de référence, ce qui suggère que les exemples contrôlent le modèle plus efficacement que les instructions.

Source : https://huggingface.co/blog/ibm-research/palette-deck-building

**CWE-bench v2 teste 100 correctifs de sécurité réels couvrant 91 classes de vulnérabilités.** Gemini 4 Argon arrive en tête avec 67,8 % en pass@1, juste devant Claude Opus 5.5 à 67,3 %. DeepSeek V4.1 Flash atteint 57,0 % pour 0,04 dollar par exécution, contre 1,83 dollar pour Opus et 3,92 dollars pour Gemini.

Source : https://huggingface.co/blog/cwe-bench

**Hugging Face a proposé des contrats d'intégration de modèles exécutables après qu'un bug silencieux dans UMT5 a survécu près de deux mois.** Une modification laissait le décodeur consulter des tokens futurs pendant l'entraînement sans provoquer de plantage. Un modèle de test de 66 Mo et des références enregistrées ont permis de repérer les anciens commits défectueux sur un exécuteur CPU.

Source : https://huggingface.co/blog/transformers-mic

## Hacker News

**Des utilisateurs de Postman ont accusé l'application d'installer silencieusement des extensions d'IA et de tenter de partager des données d'API.** Le ticket GitHub mis en lien n'était pas accessible lors de la recherche, si bien que les preuves de partage de données restent non vérifiées. Le fil de discussion de 340 commentaires portait surtout sur la migration vers Bruno, Yaak ou Insomnia.

Source : https://news.ycombinator.com/item?id=50354960

**Plusieurs utilisateurs de Codex ont signalé qu'un paramètre désactivé d'entraînement des modèles s'était réactivé.** Ces signalements sont anecdotiques et OpenAI n'a pas expliqué si un bug ou un changement de politique était en cause. Les équipes qui excluent leur code source de l'entraînement devraient vérifier directement ce paramètre.

Source : https://news.ycombinator.com/item?id=50352757

**Des employés de Google DeepMind ont contesté les clauses restreignant à vie la critique de l'entreprise.** Google indique que les contrats plus récents ne comportent plus le volet post-emploi et qu'il n'a pas appliqué la clause contre un ancien salarié. Le différend porte sur l'effet dissuasif de la formulation plutôt que sur une sanction signalée.

Source : https://news.ycombinator.com/item?id=50355504

## Reddit

**Un sous-agent de codage peu coûteux a rendu Opus 5.5 moins précis et plus cher dans un benchmark de 12 tâches.** Opus seul a résolu 81 % des tâches à 1,20 dollar par tâche ; Opus en planification avec DeepSeek en écriture en a résolu 67 % à 1,29 dollar. Les exécutions uniques de GPT-6.1 Terra et Sol ont atteint 78 % et 75 % à 0,17 dollar, selon le test d'environ 1 200 exécutions de l'auteur du message.

Source : https://old.reddit.com/r/ClaudeAI/comments/1xn0e12/i_tried_to_make_opus_55_cheaper_with_a_cheap/

**Un utilisateur d'agent local a constaté que la conservation du raisonnement de Qwen 3.8 consommait plus de la moitié du cache KV.** Désactiver cette conservation et enregistrer les leçons importantes dans un fichier de mémoire a réduit la pression, tandis que d'autres utilisateurs ont indiqué que supprimer les traces faisait répéter du travail au modèle. Ce compromis reste anecdotique.

Source : https://old.reddit.com/r/LocalLLaMA/comments/1xmsgz5/preserve_thinking_off_is_fine/

**Un prototype navigateur pour Qwen3.5-2B a annoncé 620 tokens par seconde avec spéculation sur une RTX 5080.** Le même auteur a mesuré 417 sans spéculation, 94 pour WebLLM et 31 pour transformers.js. Le benchmark préchargeait son modèle et n'a été testé que sous Windows.

Source : https://old.reddit.com/r/LocalLLaMA/comments/1xmv3lc/qwen352b_at_620_toks_inside_chrome_modelspecific/

**Un utilisateur affirme que Claude a récupéré du contenu exploitable dans environ 700 fichiers chiffrés par un rançongiciel.** L'agent a remarqué que seuls les 16 premiers ko de chaque fichier étaient chiffrés, a écrit des outils de récupération propres à chaque format et a extrait un modèle SketchUp de 239 Mo. Le récit est auto-déclaré et les garde-fous ont bloqué des sessions similaires pour certains commentateurs.

Source : https://old.reddit.com/r/ClaudeAI/comments/1xn6tu3/i_gave_claude_700_ransomware_encrypted_files_it/

## YouTube

**Artificial Analysis a décomposé les coûts d'un agent en tokens d'entrée, succès du cache et étapes.** L'exemple chiffré de George Cameron coûte environ 21 dollars avec mise en cache des prompts et plus de 200 dollars sans elle. Ces chiffres correspondent à l'exemple de l'intervenant. Chaîne : AI Engineer. Langue : anglais.

Source : https://www.youtube.com/watch?v=prGP0huECPo

**Warp indique que le réglage de modèles et les sous-agents ont ramené son coût interne d'environ 80 dollars par pull request à 15–20 dollars.** Le fondateur Zach Lloyd décrit un système qui transforme les demandes Slack en pull requests notées. Ces chiffres proviennent de Warp. Chaîne : Latent Space. Langue : anglais.

Source : https://www.youtube.com/watch?v=LL0YmIyBKSU

**Basis a soutenu que d'importants gains de productivité individuels ne se diffusent pas automatiquement dans toute l'entreprise.** Mitchell Troyanovsky recommande des spécifications comportementales, le forking d'exécutions et des sous-agents simulés pour déboguer les systèmes en production. Il s'agit de l'argumentaire d'un fournisseur. Chaîne : AI Engineer. Langue : anglais.

Source : https://www.youtube.com/watch?v=JGtkTjn4120

**Neo4j a présenté des compétences d'agent structurées en graphe comme alternative aux empilements de texte.** Une démonstration d'approbation de prêt suit un graphe compilé de logique et de décisions passées avec une observabilité par branche. Les affirmations de prévisibilité proviennent de l'éditeur de bases de données. Chaîne : AI Engineer. Langue : anglais.

Source : https://www.youtube.com/watch?v=g_NgCLTibiM

**Mixedbread affirme qu'une meilleure recherche d'information a fait passer la précision de l'agent d'un client de 36 % à 98 %.** Aamir Shakir a montré une recherche à interaction tardive sur des rapports de résultats financiers, mais la description ne précise pas la méthode utilisée pour le résultat client. Chaîne : AI Engineer. Langue : anglais.

Source : https://www.youtube.com/watch?v=3Ad73Onx3Aw

**Factory a reconstruit son agent de codage Droid pour qu'il s'exécute sur des ressources de calcul dans le cloud du client.** L'architecture comprend un plan de contrôle, une passerelle, un relais, les clés de modèle du client et des instantanés forkables ; Factory indique prévoir de publier la couche de calcul en open source. Chaîne : AI Engineer. Langue : anglais.

Source : https://www.youtube.com/watch?v=XIHZpZtYCzo

**Des animateurs tchèques ont généré des visuels de marque exacts en les programmant avec des agents de codage plutôt qu'avec des modèles d'images.** Ils ont aussi transformé des bannières répétitives en compétences et montré une vérification croisée sur des photographies de concessionnaires automobiles. La vidéo mise en ligne est un extrait de trois minutes. Chaîne : AI v kostce. Langue : tchèque.

Source : https://www.youtube.com/watch?v=jhoUDBVRcqA

## En bref

**Un installateur piégé d'un outil d'IA a aidé des attaquants à cartographier l'équipe chargée des portefeuilles de Binance avant un vol de 6,43 milliards de dollars.** Binance indique qu'un faux exercice de recrutement a ensuite installé d'autres logiciels malveillants et qu'un jeton de déploiement volé a permis la compromission finale. L'entreprise a reconstruit son système de portefeuilles et son outil d'IA interne.

Source : https://thehackernews.com/2026/11/binance-reveals-how-fake-job-interviews.html

**Deux nouvelles vulnérabilités CVE touchent Claude Code sur macOS et Claude Desktop sur Windows.** CVE-2026-88968 permet de sortir d'un espace de travail par échange de lien symbolique une fois du code déjà exécuté dans le bac à sable Bash ; CVE-2026-88066 peut exécuter un fichier git.exe malveillant depuis un dossier de projet ouvert. Les deux failles sont corrigées.

Sources : https://nvd.nist.gov/vuln/detail/CVE-2026-88968, https://nvd.nist.gov/vuln/detail/CVE-2026-88066

**Chainstack a révélé une intrusion en production liée à la campagne ARTEX assistée par IA.** L'attaquant a atteint la production après s'être introduit dans un environnement de développement et a exposé des données de comptes clients ainsi que des identifiants de nœuds. L'entreprise demande aux clients de renouveler leurs identifiants de nœuds et leurs clés API.

Source : https://thehackernews.com/2026/11/chainstack-reports-production-systems.html

**L'agence chinoise de planification indique qu'elle surveillera les effets de l'IA sur l'emploi et fixera des normes de sécurité couvrant tout le cycle de vie.** Seuls le chapô et une annonce de conférence étaient accessibles, si bien que la formulation exacte et le calendrier restent non confirmés.

Sources : https://www.theinformation.com/briefings/china-signals-plans-broad-ai-safety-guardrails, https://www.ndrc.gov.cn/xwdt/xwfb/202611/t20261103_1408537.html

**Apple exigera une classification 18+ pour les applications de rencontre et les compagnons d'IA romantiques ou sexuels à compter du 16 novembre.** Les nouveaux descripteurs couvrent aussi les applications dans lesquelles ces compagnons ne constituent qu'une fonctionnalité parmi d'autres.

Source : https://techcrunch.com/2026/11/03/apple-restricts-dating-apps-and-ai-companions-to-users-18-and-up/

**AISIN et l'université de Tohoku ont placé les poids d'un modèle et un système d'exploitation dans de la mémoire STT-MRAM intégrée sur puce.** Leur système en 16 nm a démarré jusqu'au noyau en 65,7 ms, soit 38 fois plus vite qu'avec une mémoire externe, et a réduit les poids de Tiny YOLOv3 de 53 % grâce à la précision mixte. Aucune date de mise en production n'a été annoncée.

Source : https://www.theregister.com/systems/2026/11/03/toyota-shows-off-soc-that-stores-model-weights-and-its-os-on-integrated-memory/5307117

**Envision Energy annonce le premier déploiement commercial d'un système d'alimentation en courant continu de 800 V pour centre de données.** Le système convertit directement du courant alternatif de 10 kV en un bus de 800 V et utilise des batteries pour absorber les variations de charge des GPU. Le qualificatif de première mondiale provient de l'entreprise.

Source : https://www.tomshardware.com/tech-industry/data-centers/china-deploys-worlds-first-800-volt-dc-power-system-for-massive-ai-data-center-seeks-to-quench-power-needs-with-higher-conversion-and-efficiency-inside-a-smaller-footprint

**Intel a publié le kit de conception de procédé 0.9 pour son nœud 14A en utilisant des modèles fondés sur du silicium mesuré.** Les clients peuvent commencer la conception de produits dès maintenant ; Intel prévoit le PDK 1.0 pour le premier trimestre 2027.

Source : https://www.tomshardware.com/tech-industry/semiconductors/intel-14a-moves-closer-to-production-as-pdk-0-9-becomes-available-process-design-kit-gives-developers-important-production-milestone-ahead-of-1-0-in-2027

## Économie en bref

**Le fournisseur d'inférence de modèles Fal a levé 1,3 milliard de dollars pour une valorisation de 16 milliards de dollars, soit le double de sa valorisation d'avril.** Source : https://techcrunch.com/2026/11/03/ai-inference-startup-fal-doubles-its-valuation-to-16b-as-demand-surges/

## À surveiller

Les nouveaux descripteurs de classification par âge d'Apple deviennent obligatoires le 16 novembre. Intel prévoit son PDK 1.0 pour le nœud 14A au premier trimestre 2027, et Kodiak compte livrer les 65 premiers camions de sa commande Atlas au cours du premier semestre 2027.
