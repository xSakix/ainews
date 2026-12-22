+++
title = "Synthèse IA du 17 décembre 2026"
slug = "synthese-ia-du-17-decembre-2026"
description = "La Fed de New York constate que l’expansion des infrastructures d’IA exerce une pression durable sur les prix. LinkedIn fait état d’un bond des embauches d’ingénieurs en IA et Google restreint l’accès à Gemini Titanium."
tags = ["business", "models", "research", "tools"]
date = 2026-12-17T04:06:19+01:00
draft = false
+++

## À la une

**Selon Williams, les investissements dans les infrastructures d’IA entretiennent l’inflation aux États-Unis.**

Dans son discours du 15 décembre, John Williams, président de la Fed de New York, a décrit une économie à deux vitesses. Les investissements dans l’IA et les dépenses des ménages dont les actions ont pris de la valeur soutiennent la demande. L’immobilier résidentiel et la construction hors IA restent à la peine. La productivité progresse d’environ 2,75 %, contre quelque 2,25 % depuis 2019. Le chômage est passé d’environ 4,5 % à 4 % cette année.

Alors que l’inflation atteint 3,75 %, Williams estime qu’il faudra du temps pour que l’offre rattrape la demande dans le secteur de l’IA. Il juge la hausse des salaires compatible avec l’objectif d’inflation de 2 % de la Fed et s’attend à ce que le chômage recule à 3,75 % d’ici à 2028. La Fed a relevé la semaine dernière la fourchette cible de son taux directeur d’un quart de point, à 4–4,25 %. Ce discours livre l’interprétation d’un membre de la Fed, sans isoler la contribution de l’IA à l’évolution des prix ou de l’emploi.

Source : https://www.newyorkfed.org/newsevents/speeches/2026/wil261215

**LinkedIn signale une accélération de 71 % du rythme des embauches d’ingénieurs en IA aux États-Unis.**

Au troisième trimestre, les employeurs américains ont recruté des ingénieurs en IA sur LinkedIn à un rythme supérieur de 71 % à celui observé un an plus tôt. Toutes professions confondues, le rythme des embauches américaines sur la plateforme est resté inférieur de 20–25 % à son niveau d’avant la pandémie pendant la majeure partie de 2026. Selon LinkedIn, le nombre d’annonces exigeant des connaissances de base en IA a augmenté d’environ 65 % en un an. Cette exigence figure dans des offres de postes de responsables marketing, de designers et d’assistants administratifs.

En fin d’année, le rythme des embauches américaines sur LinkedIn a enfin progressé sur un an, une première depuis juillet 2022. Le nombre d’offres par candidat a lui aussi augmenté jusqu’à la mi-novembre. L’économiste en chef de LinkedIn estime qu’il est trop tôt pour parler de reprise. Les deux indicateurs reflètent l’activité de la plateforme, dont la population diffère de celle d’un échantillon représentatif des travailleurs américains.

Source : https://pulse.linkedin.com/research-and-trends/articles/look-back-at-2026

**Google réserve Gemini Titanium aux équipes de sécurité agréées.**

La nouvelle offre Fairwind Beacon accueille, après un examen complémentaire, les exploitants d’infrastructures critiques, les gouvernements alliés et les chercheurs en sécurité habilités. L’offre Fairwind classique reste destinée aux équipes de défense des entreprises. Google indique que Titanium a découvert 140 vulnérabilités inconnues dans Chrome. Cinq groupes de recherche ayant bénéficié d’un accès anticipé disent avoir trouvé plus de 100 failles inédites en 48 heures. Aucun des deux décomptes ne précise la répartition par degré de gravité.

Google affiche un tarif de 6 dollars par million de tokens (jetons) en entrée et de 30 dollars par million en sortie. Ses propres tests révèlent aussi une faiblesse des garde-fous. Les tentatives de détournement du modèle au moyen d’instructions de sources non fiables ont abouti dans 65,3 % de ses tests d’injection de prompt (instruction). Les chiffres de performance et de sécurité proviennent de Google et de ses partenaires. Sur Hacker News, de petites équipes se sont demandé si elles pourraient remplir les conditions d’accès.

Sources : https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/, https://news.ycombinator.com/item?id=50921547

**Gemini Live Duplex continue d’écouter en parlant.**

Google a lancé deux modèles vocaux et vidéo le 16 décembre. Live 1 prend en charge plus de 70 langues et 2 000 voix dans les offres gratuites et payantes de l’API. Lors des tests de Google, il a mené à bien 88 % des tâches du banc d’essai (benchmark) Tau-Bench 3.0 Voice, contre 79,2 % pour son prédécesseur. Duplex peut suivre les images d’une caméra ou d’un écran à raison d’une image par seconde tout en parlant. Dans la démonstration de Google, il révise ses hypothèses à mesure qu’un dessin prend forme.

Duplex a obtenu une moyenne de 88,4 % sur quatre tâches de Full-Duplex-Bench portant sur les interruptions, les signes d’écoute et les voix concurrentes. La bêta, surtout optimisée pour l’anglais, est réservée aux adultes et limite les utilisations simultanées. Google prévient qu’un signe d’écoute peut donner l’impression que le modèle approuve des propos dangereux. L’annonce mentionne une remise de 95 % sur les entrées en cache, sans préciser la latence mesurée ni le tarif de base.

Sources : https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/, https://aistudio.google.com/docs/changelog

**Un outil pour Lean fournit aux agents de programmation un contre-exemple avant toute tentative de démonstration.**

Le projet open source formal demande à un agent de programmation de décrire en Lean 4 une propriété d’une fonction pure. Dans l’exemple du projet, le double de tout entier naturel serait impair. Le vérificateur renvoie zéro, la valeur qui réfute cette affirmation. Le développeur peut examiner cet échec avant de payer une nouvelle tentative de démonstration. L’outil lui-même n’utilise ni modèle ni clé d’API.

Si la démonstration aboutit, l’outil la vérifie de nouveau avec un noyau distinct. Le résultat établit un fait précis sur la spécification rédigée par l’agent. Une exigence oubliée, un écart entre le code source et sa représentation mathématique ou un calcul en virgule flottante représenté par des nombres rationnels peuvent encore avoir des conséquences à l’exécution. L’installation de la bibliothèque Mathlib nécessite aussi plusieurs gigaoctets.

Source : https://github.com/yamafaktory/formal

**Epoch a consacré environ 4,5 millions de dollars à l’étude de la résolution de problèmes mathématiques ouverts par les modèles.**

Epoch AI a accordé à deux modèles d’OpenAI jusqu’à 9 600 dollars par problème d’Erdős, soit 32 fois le budget habituel de 300 dollars. Sur 68 problèmes, les nouvelles tentatives indépendantes ont peu apporté au-delà d’environ 1 500–2 500 dollars par problème. Un agent travaillant seul plus longtemps a continué de progresser, tout comme les équipes qui partageaient leurs travaux. Chaque multiplication des dépenses par dix a permis de trouver à peu près le même nombre de solutions supplémentaires.

Avec GPT-6.2 Astra, 32 agents ont résolu un quart des problèmes, autant qu’un agent travaillant seul pendant trois semaines. Six problèmes n’avaient encore fait l’objet d’aucune solution publiée. Leurs démonstrations ont été vérifiées en Lean. Un essai à 300 dollars avec le modèle récent a aussi dépassé le meilleur résultat de l’ancien à 9 600 dollars. Cette comparaison ne porte que sur deux modèles sortis à 75 jours d’intervalle. Le coût des tentatives successives sur un même problème a varié d’un facteur deux à dix.

Source : https://epoch.ai/publications/inference-scaling-research-mathematics

## Nouveaux modèles et sorties

**Trois laboratoires proposent des modèles qui attribuent un score à une décision.** Google facture Gemini Decision 2 à 0,10 dollar par million de tokens en entrée et ne facture pas la sortie. Il annonce 120–170 ms par requête et une progression de 13 points à 79 sur le Decision Index. La migration exige un nouvel étalonnage. NVIDIA annonce 18 ms par décision pour son modèle ouvert à 8 milliards de paramètres sur une seule RTX PRO 6000. Ses partenaires ont utilisé des tests différents. Shanghai AI Lab annonce 73,76 sur son propre indice textuel pour son modèle à 27 milliards de paramètres. Ollama prend désormais en charge le modèle de NVIDIA, Clef 2 sur les puces Apple et D3.1 Nano.

Sources : https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/, https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/, https://huggingface.co/internlm/Sage-Decision-1.5-27B, https://github.com/ollama/ollama/releases/tag/v0.40.23

**NVIDIA ramène le point de contrôle de Qwen4 à 46,88 Go.** La version BF16 occupe 113,65 Go. Avec les poids des experts sur quatre bits de NVIDIA, le score sur GPQA Diamond a atteint 86,70 contre 86,53 à une température de 1,0. La comparaison repose sur la configuration du fournisseur pour les GPU Blackwell avec vLLM.

Source : https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4

**Tencent lance la traduction en continu dans dix directions.** LIVoice produit du texte et de la parole à 24 kHz en chinois, anglais, japonais et coréen. Sur huit directions de traduction, Tencent a mesuré un délai médian de 4,808 secondes avant le premier son. Les conditions de test variaient selon les systèmes. L’accès aux quelque 14 Go de poids exige une autorisation et la fiche du modèle exclut l’Union européenne du périmètre d’utilisation prévu.

Source : https://huggingface.co/tencent/LIVoice-Simul-4B

**Google intègre des agents à Gemini et à Flow.** Dans quatre pays, l’onglet Gemini gère les courriels, les agendas et des tâches sur le Web. Envoyer un message ou faire un achat nécessite une confirmation. Le paiement par Google Pay est réservé aux États-Unis. Dans Flow, les abonnés Ultra admissibles peuvent monter sur ordinateur des vidéos de 60 secondes au maximum. Pendant la phase de prévisualisation, la planification est gratuite et la génération de contenus multimédias consomme des crédits.

Sources : https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/, https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-agent-preview/

**Anthropic généralise l’export des données de télémétrie et relève la limite d’exécution en parallèle de Claude Code.** L’export OpenTelemetry sort de la phase bêta. Le SDK Rust et le suivi des coûts par étiquette pour les entreprises restent en bêta. Claude Code 2.1.349 fait passer la limite par défaut de 20 sous-agents simultanés à 64, ou à 32 sur les machines disposant au maximum de 4 Go de mémoire. La reprise d’une réponse interrompue ne répète plus une commande à l’insu de l’utilisateur.

Sources : https://platform.claude.com/docs/en/release-notes/overview, https://github.com/anthropics/claude-code/releases/tag/v2.1.349

**Codex affiche les dépenses mensuelles et l’API Agents peut demander une révision.** Codex 0.178.0 émet une alerte à 70 % et à 85 % du plafond de dépenses et utilise par défaut GPT-6.3 Astra pour les nouvelles sessions admissibles. La fonction outcomes, en bêta dans l’API, permet à un évaluateur distinct de vérifier un résultat au regard des critères de l’utilisateur. La limite de deux itérations autorise une révision.

Sources : https://github.com/openai/codex/releases/tag/rust-v0.178.0, https://developers.openai.com/api/docs/changelog

**Google ferme l’API Live Music.** Les appels au point d’accès expérimental en temps réel échouent sans redirection. Google oriente les développeurs vers Lyria 4, qui ne fonctionne pas en temps réel, à 0,10 dollar par requête. Par ailleurs, à partir du 12 janvier, l’écriture dans le cache de Gemini 4 coûtera 1,25 fois le tarif de base en entrée. Les lectures à tarif réduit seront soumises par défaut à une durée minimale de conservation de cinq minutes, avec possibilité de désactivation.

Source : https://aistudio.google.com/docs/changelog

**Une norme de pilotage des appareils s’étend aux flottes.** Anthropic et Arm décrivent une interface unique pour que les agents pilotent des réseaux de capteurs et de robots, avec des limites de sécurité propres à chaque appareil. Infineon et Universal Robots présentent leurs travaux de compatibilité. La spécification reste une version préliminaire de recherche. Aucune mesure de la taille des flottes ni de la sécurité n’a été publiée.

Source : https://www.anthropic.com/news/model-hardware-standard-arm

## Recherche

**La mémoire de ce que chacun a appris modifie les réponses et les négociations.** Selon une prépublication (preprint), avec le même modèle, une mémoire externe structurée a fait passer la précision du suivi des croyances de 69,4 % à 98,6 % et réduit de 72 % le nombre de tokens par question. Des notes ont aussi aidé les participants à une petite étude pilote chez l’humain. Dans un jeu de négociation distinct, Gemini a trouvé l’échange le plus rémunérateur dans 84 des 94 parties valides, contre 35 pour Claude. Cette seule concordance des comportements ne permet pas de savoir comment les deux modèles se représentent les croyances.

Sources : https://arxiv.org/abs/2612.22006, https://github.com/petervdbempt/Theory-of-Mind-in-LLMs, https://arxiv.org/abs/2612.24649

**La confiance qu’exprime un modèle néglige des signaux déjà présents en interne.** Dans plus de dix domaines, des chercheurs ont pu prédire la justesse des réponses à partir des états cachés avant que le modèle ne livre son autoévaluation. En notant les prédictions et en présentant les questions par lots, une deuxième équipe a amélioré l’estimation de la confiance exprimée par cinq modèles sur quatre benchmarks. Les gains variaient selon les capacités du modèle et la difficulté de la tâche.

Sources : https://arxiv.org/abs/2612.22939, https://arxiv.org/abs/2612.23649

**Deux expériences de planification distinguent préparation et décision.** Dans une tâche en deux étapes menée avec quatre modèles, la planification a modifié moins de 5 % des décisions en cas de conflit entre stratégies, même quand les signaux internes se renforçaient. Dans un test distinct sur Sokoban avec un seul modèle, conserver les notes a rapporté 10–14 points de plus que les supprimer. Demander d’emblée un conseil concis a ramené un écart de 23 points à 1,9 point. Ces résultats portent sur des tâches très circonscrites.

Sources : https://arxiv.org/abs/2612.24075, https://arxiv.org/abs/2612.21278

**Les groupes passent à côté de choix rentables quand les informations sont inégalement réparties.** Dans un jeu de coordination où les probabilités restaient secrètes, quatre des cinq familles de modèles ont renoncé dans 75,83–99,17 % des essais. Une modification du degré de prudence a été testée sur un seul modèle à 30 milliards de paramètres. Dans une autre tâche, les agents répétaient les informations communes et négligeaient les faits dont ils étaient seuls à disposer. Le partage d’empreintes de huit octets pour repérer les faits manquants a porté la précision de Gemma de 30 % à 93,8 % et celle de Qwen de 20,7 % à 96,6 %. La plupart des tests reposaient sur des problèmes conçus pour l’occasion.

Sources : https://arxiv.org/abs/2612.20286, https://github.com/EonHao/AgentEcho, https://arxiv.org/abs/2612.24280

**Des agents spécialisés en physique améliorent les résultats de référence pour 30 des 41 problèmes ouverts.** OpenPhysics-Bench a testé 20 configurations de modèles et de logiciels en 1 200 sessions de six heures. Les auteurs font état de 35 résultats nouveaux vérifiés de manière indépendante et de meilleures performances sur les calculs et démonstrations certifiés que sur les constructions inédites. La nouveauté s’apprécie au regard des publications consultées.

Source : https://arxiv.org/abs/2612.18501

**Un retour sur les résultats peut améliorer la note sans changer la justesse des réponses.** Une prépublication montre que les mêmes tests unitaires résistent au détournement du système de récompense sur les problèmes à la portée du modèle, mais acceptent des raccourcis sur d’autres. Le dispositif de contrôle nécessite quelques exemples annotés. Avec un bit de retour par tour, une autre équipe a fait passer la précision de 48,93 % à 57,13 % en huit tours sur un benchmark fixe aux étiquettes aléatoires. Sur un test indépendant, elle est restée proche du hasard.

Sources : https://arxiv.org/abs/2612.20932, https://arxiv.org/abs/2612.18423

**Des modèles acceptent sans les signaler des valeurs invraisemblables dans les tableaux.** Dans trois tâches de prédiction clinique, huit modèles n’ont parfois signalé les entrées inhabituelles que dans 1 % des cas. Leurs prédictions changeaient sans explication. Les instructions explicites de recherche d’anomalies ont donné des résultats inégaux.

Source : https://arxiv.org/abs/2612.17152

**Les boucles supplémentaires confortent généralement le premier choix de token du modèle.** Dans la famille Ouro, une boucle de plus a accru la probabilité du token favori pour 42–68 % des tokens, mais n’a changé le favori que dans 3–22 % des cas. À puissance de calcul égale, prolonger le raisonnement a davantage amélioré la précision. Une deuxième équipe a constaté que les boucles pouvaient continuer à pousser le modèle vers une réponse après qu’il avait reconnu l’absence d’une prémisse. Un entraînement sur le refus d’un modèle enseignant l’a aidé à s’abstenir. Les deux études portent uniquement sur Ouro.

Sources : https://arxiv.org/abs/2612.25599, https://arxiv.org/abs/2612.20316

**La forme du contraste modifie la manière de guider un modèle.** Des prompts qui différaient par une seule variable décrivant un événement ont permis de mieux orienter le modèle, avec moins de perturbations ailleurs, que des questions à choix multiples ou des prompts de jeu du pendu. Le résultat porte sur trois tâches lexicales. Les chercheurs ont constaté que les vecteurs encodaient à la fois le concept et certains éléments de la forme du prompt.

Source : https://arxiv.org/abs/2612.20485

**Deux articles interrogent ce que mesurent réellement les benchmarks cognitifs.** Un article de réflexion propose de combiner expériences d’interprétabilité et de psychologie pour distinguer les mécanismes derrière des scores égaux. Il n’apporte pas de mesures nouvelles. Un autre test à trois niveaux dans des environnements 2D et 3D a révélé des écarts entre les performances multimodales et la capacité à reconnaître les conséquences de ses propres actions. Sa définition de la conscience de soi est propre au protocole des auteurs.

Sources : https://arxiv.org/abs/2612.19611, https://arxiv.org/abs/2612.24503

**Un entraînement court adapte les encodeurs d’images aux panoramas.** 360-JEPA a utilisé 85 000 panoramas et 1,5 heure-GPU. La segmentation après rotation s’est améliorée pour 15 des 16 encodeurs et DINOv3-L a gagné plus de dix points de précision sur l’estimation de la profondeur dans le benchmark des auteurs.

Source : https://arxiv.org/abs/2612.22573

## Économie et travail

**OpenAI et Anthropic chiffrent la part du travail qui passe par les agents.** Selon OpenAI, les produits intégrant des agents ont généré en novembre 76 % des tokens de sortie destinés à sa clientèle d’entreprises, contre 38 % six mois plus tôt. Les 10 % d’entreprises les plus consommatrices ont utilisé 8,1 fois plus de tokens de sortie par utilisateur actif que l’entreprise médiane, contre 4,9 fois en mai. Anthropic indique que sa plateforme interne faisait fonctionner simultanément 43 000 agents en octobre, aux côtés de 5 300 salariés. Les agents ont rédigé plus de 90 % des modifications intégrées au code. Ces chiffres viennent des laboratoires eux-mêmes. Ni les tokens ni les processus simultanés ne mesurent un équivalent en heures de travail humain.

Sources : https://openai.com/index/enterprise-ai-in-2027, https://www.anthropic.com/institute/scaling-agents

**Meesho filtre les résultats des revues automatiques avant de les montrer aux développeurs.** Des agents distincts signalent les défauts potentiels de fonctionnement, de sécurité et de performance. Un vérificateur suit chaque signalement dans le code appelant et les services dépendants, puis une dernière passe élimine les doublons. Le témoignage du client décrit le suivi de la proportion de commentaires traités par les développeurs, sans chiffrer le taux de détection ni le temps gagné.

Source : https://openai.com/business/customer-stories/meesho-code-review-codex

**SpaceX prévoit 500 emplois permanents dans son centre de données de 24 milliards de dollars à Starbase.** Selon un projet de procès-verbal municipal cité par Business Insider, le chantier emploierait environ 5 500 personnes au plus fort des travaux. Parmi les emplois permanents, 85 relèveraient de l’ingénierie et de la direction de projet. Le salaire horaire prévu est de 25–38 dollars. SpaceX a fourni ces estimations pour obtenir un allègement de la taxe foncière. Les conditions peuvent évoluer.

Source : https://www.businessinsider.com/spacex-pay-workers-ai-data-center-starbase-texas-hourly-salary-2026-12

**Les courtiers en assurance étendent leurs essais d’IA aux devis et aux sinistres.** Un associé de BCG cité par Fortune fait état de délais réduits jusqu’à 40 % pour les devis et de temps de traitement raccourcis de 50 % pour certains sinistres. Ces estimations viennent de consultants. Les systèmes anciens, le prix élevé des modèles et la multiplication des essais simultanés peuvent réduire la rentabilité.

Source : https://fortune.com/2026/12/16/insurers-are-betting-big-on-ai-heres-where-they-are-seeing-gains-and-changing-workflows-from-underwriting-to-claims-processing/

**La plupart des directeurs financiers interrogés aux États-Unis prévoient de dépenser davantage pour l’IA.** Parmi les 227 directeurs financiers interrogés par Grant Thornton, 84 % tablaient sur une hausse des dépenses en 2027 et 48 % prévoyaient une augmentation importante. Quelque 52 % s’attendaient à une hausse des coûts de formation et de développement des compétences. Ces intentions déclarées proviennent d’un petit échantillon constitué par un cabinet de conseil.

Sources : https://www.cfodive.com/news/cfos-expect-ai-boost-2027-profits-grant-thornton-tech-roi/886088/, https://www.cfodive.com/news/cfos-eye-ai-margin-ahead-2027-zuora-cofo-tech-roi/885949/

**Backblaze concentre ses achats sur les disques de grande capacité.** Les disques d’au moins 20 To ont représenté 96 % des déploiements du troisième trimestre. Selon les articles consacrés aux chiffres trimestriels du parc, les nouveaux modèles manquaient à l’appel faute de disponibilité. Nikkei a rapporté séparément que la demande de mémoire à haute bande passante exerçait une pression sur la DRAM classique. Le titre et l’introduction de l’article ne permettaient pas de chiffrer l’écart de prix.

Sources : https://asia.nikkei.com/business/tech/semiconductors/conventional-dram-price-tops-advanced-memory-chips-on-ai-boom, https://www.theregister.com/storage/2026/12/15/backblaze-says-ai-hard-disk-shortage-limits-its-choice-of-drives/5316684

**Citi met les titulaires de cartes en garde contre la transmission de leurs identifiants à des agents.** Selon Business Insider, la banque distingue la saisie des coordonnées de carte dans certains outils de l’autorisation donnée à un tiers d’accéder au compte. Le courriel aux clients donne des conseils sans chiffrer les pertes.

Source : https://www.businessinsider.com/citi-credit-cards-ai-agents-2026-12

**La Corée du Sud présente son projet d’agents d’IA gratuits pour le grand public.** Selon Fortune, le service s’adresserait à environ 52 millions de citoyens et permettrait de réserver des billets de train ou des équipements publics par téléphone, SMS, application ou télévision. Les modèles nationaux sont prioritaires. L’annonce ne chiffre ni l’utilisation ni les coûts.

Source : https://fortune.com/2026/12/16/south-korea-free-ai-agents-homegrown-models/

## Techniques de prompt

**Les nouvelles tentatives réduisent l’écart entre instructions polies et grossières.** Sur cinq modèles et 250 problèmes de programmation dans quatre langues d’Asie du Sud, les demandes polies avaient en moyenne 1,14 point d’avance à la dixième tentative. La formulation la plus grossière a remporté quatre des cinq comparaisons en hindi. Les effets étaient faibles et dépendaient de la langue et du modèle. Source : https://arxiv.org/abs/2612.24854

## Ce que les gens construisent

**Trois moteurs d’inférence décrivent ce qui se passe quand les poids dépassent la mémoire du GPU.** Avec un prompt de 4K et le décodage spéculatif, Magnitude annonce pour Qwen4 un débit médian de décodage de 710 tokens/s sur une RTX 5090 et de 77 sur une 3060. La vitesse du SSD compte dès que les poids dépassent la mémoire disponible. Basalt indique 215 tokens d’entrée par seconde à 16 384 tokens sur une 5090 couplée à une 5060 Ti. Son moteur exige Blackwell. Unsloth dit charger progressivement une table de 110 Go à partir d’une installation de 233 Go avec 64 Go de mémoire cumulée. Il ne précise pas la vitesse de décodage. Les charges de travail diffèrent entre les projets.

Sources : https://github.com/magnitudedev/magnitude, https://github.com/jesdga95/basalt/releases, https://github.com/unslothai/unsloth/releases

**llama.cpp permet d’exécuter le serveur comme un service et de décharger explicitement les modèles.** La version 1.2.0 étend le cache des experts et prend en charge Clef 2, Cohere Transcribe 2.0 et Nemotron Decision. Une compilation Android ultérieure fait état d’un traitement des prompts 1,6–2,3 fois plus rapide sur un seul appareil équipé d’un Adreno 840. Source : https://github.com/ggml-org/llama.cpp/releases

**Un compilateur regroupe TinyLlama et ses poids dans un exécutable de 642 Mo.** Le développeur d’aot-llm annonce 113–128 tokens/s sur huit fils d’exécution du processeur M1 Pro, contre 86–117 pour Ollama ou llama.cpp. Le démarrage à chaud prenait environ 0,2 ms. La version utilisant Metal était plus lente qu’Ollama. Le compilateur Unix traite un seul élément par lot, gère un nombre limité de formats et ne prend pas en charge les modèles à mélange d’experts.

Source : https://github.com/p10node/aot-llm

**Le gain de PolyAct au benchmark de programmation en parallèle se paie plus cher.** Sur dix tâches lancées ensemble, le projet annonce 206 points sur 240 contre 78 pour la référence à un seul agent, pour un coût multiplié par 6,57 et une durée multipliée par 2,38. Sur les tâches exécutées individuellement, les scores étaient de 206 contre 196, pour un coût multiplié par 2,07 et une durée multipliée par 0,21. L’auteur ne définit pas ces multiplicateurs et ne documente pas l’isolation des tâches parallèles.

Source : https://github.com/ringlochid/polyact-cli

**Un détecteur intégré au navigateur peine surtout à reconnaître les brouillons humains retravaillés par l’IA.** À 1 % de faux positifs, Authentic dit repérer 95,2 % des documents professionnels et 87 % des publications LinkedIn rédigés par l’IA, mais seulement 42,5–53,8 % des brouillons humains retouchés. Il a signalé 0,70 % des 50 000 documents humains antérieurs à ChatGPT. L’auteur présente le verdict local comme un signal invitant à vérifier. Les textes de moins de 75 mots n’obtiennent aucun verdict. La licence des poids exclut l’usage commercial.

Source : https://github.com/mrgeorge/authentic

**Deux agents de bureau publient des chronométrages portant sur des étapes différentes d’une commande.** Sur Mac, l’auteur d’Opensky a mesuré 266 ms pour une commande de défilement prononcée par une voix de synthèse. Des lecteurs de Hacker News ont demandé comment le temps de transcription se rapportait à une interaction complète. Sous Linux avec une RTX 4090, DeskDive annonce 5,74 ms pour une capture d’écran en 1080p et 49,32 ms pour une étape de commande. Ces mesures ne permettent pas de savoir quel système termine plus vite la tâche de l’utilisateur.

Sources : https://github.com/saadkamal/opensky, https://news.ycombinator.com/item?id=50920909, https://github.com/lymvista/DeskDive

**Deux applications mobiles abordent différemment l’IA locale.** LocalGPT relie un téléphone à un serveur de modèles existant. Ses auteurs recommandent de chiffrer les communications. Les services externes facultatifs reçoivent les données qui leur sont envoyées. Media Search indexe les fichiers à partir d’Android 12 avec un modèle de plongement vectoriel d’environ 462 Mo. Seules les dix premières pages de chaque PDF sont indexées et les pistes audio des vidéos sont exclues. La vitesse de recherche n’est pas précisée.

Sources : https://github.com/yazinsai/localgpt, https://github.com/sohamw03/media-search

**Deux clients légers conservent localement des composants différents d’un agent.** Selon les mesures de l’auteur, le programme d’installation de nxa pour macOS pèse 1 396 401 octets. Le modèle fonctionne séparément. Arden conserve la mémoire en Markdown et l’état dans SQLite, avec une synchronisation chiffrée sur iPhone. Aucune démonstration publiée ne vient étayer ses affirmations sur la persistance après redémarrage et la validation des paiements par Touch ID.

Sources : https://github.com/immane/nxa, https://github.com/arden-hq/arden

**Gremlins vérifie si les tests détectent les modifications délibérées du code Go.** L’outil indique quelles versions modifiées passent encore les tests afin qu’un développeur ou un agent puisse ajouter des tests et les relancer. Le guide distingue les modifications équivalentes qu’aucun test ne devrait détecter. Il ne chiffre pas le gain de qualité des tests. Source : https://gremlins.dev/0.9/usage/agents/

**CADground transforme un relevé numérisé en géométrie de CAO modifiable.** Dans une démonstration de 40 secondes, un agent parcourt un relevé 3D, mesure un toit et compare la géométrie obtenue au relevé. Cette première version ne fournit aucun benchmark de précision. Source : https://github.com/flatlogic/cadground

## À lire

**Un vérificateur contrôle 60 énoncés mathématiques supplémentaires à l’aide de Mathlib.** Andrew Sutherland indique que les 480 contrôles ont réussi pour 60 des 62 énoncés supplémentaires associés aux démonstrations d’Alpöge. Trois exécutions ont dû être relancées sur un seul fil après un débordement de pile. Des lecteurs de Hacker News ont eu du mal à interpréter les identifiants. Lean vérifie l’énoncé fourni. Il appartient encore à un mathématicien de s’assurer qu’il exprime le résultat visé.

Sources : https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html, https://news.ycombinator.com/item?id=50899093, https://math.mit.edu/~drew/alpoge-anon-claude/index.html

**Deux enquêtes sur vLLM distinguent les effets du matériel du comportement du logiciel.** Sur huit GPU AMD MI355X, une trace suggérait des communications lentes. Or un transfert censé durer 0,16–0,26 ms s’inscrivait dans un intervalle de 7,81 ms. Après correction des blocages de l’hôte et d’un noyau de calcul matriciel, le débit sur ce nœud a augmenté jusqu’à 63 % dans les tests dominés par le décodage et jusqu’à 48 % dans ceux dominés par le préremplissage. Une autre équipe a obtenu des logarithmes de probabilités identiques au bit près pour les tokens échantillonnés sur quatre GPU NVIDIA et huit NPU Atlas. Sa garantie se limite à la passe avant d’un modèle avant la mise à jour des poids lors de l’entraînement. Les gradients sont recalculés séparément.

Sources : https://blog.vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce, https://blog.vllm.ai/blog/2026-12-15-zero-mismatch-gpu-atlas950-deepseek-v41

**Un changement de décompte des téléchargements complique les comparaisons sur Hugging Face.** Nathan Lambert a suivi quelque 1 900 modèles et observé des baisses de 40–50 % sur des périodes successives à mesure que les bibliothèques cessaient de compter les chargements depuis le cache. Il mentionne aussi un plafonnement du trafic. La partie gratuite de son analyse étaye un changement de méthode de mesure. La poursuite de la croissance des usages relève de son interprétation.

Source : https://www.interconnects.ai/p/can-you-trust-hugging-face-downloads

**Deux chercheurs d’OpenAI se penchent sur le coût d’une demande de conseil.** Hemanth Asirvatham et Elliott Mokski estiment qu’expliquer une situation peut prendre plus de temps que le conseil d’un expert n’en fait gagner, notamment au tribunal ou en classe. Ils s’attendent à un effet différent pour le travail asynchrone. Leur essai développe une argumentation sans mesures. Source : https://openai.com/index/the-judgement-bubble

**Les défenseurs des modèles ouverts contestent les propositions de restriction d’accès.** Hugging Face fait valoir que des systèmes propriétaires ont aussi été impliqués dans des incidents de sécurité et que les tiers ne peuvent pas examiner tous les garde-fous. Une lettre ouverte débattue sur Hacker News s’oppose aux contrôles d’identité et aux interdictions de publication. Les deux interventions défendent des positions de politique publique sans fournir de nouvelle mesure comparative des risques.

Sources : https://huggingface.co/blog/huggingface/hugging-face-memo-series-security, https://news.ycombinator.com/item?id=50913048, https://openintelligence.foundation/protect-open-models/

**Un essai compare les couleurs que l’on voit et celles que l’on nomme.** Le programmeur Tris rapproche les quelque dix millions de couleurs que l’on pourrait distinguer des 2 369 noms de couleurs Pantone pour soutenir que l’écrit ne saisit qu’une partie de l’expérience humaine. La comparaison illustre un point de vue sur les données d’entraînement sans en mesurer le volume. Source : https://www.namtao.com/it-s-not-wasted-data

## Hacker News

**Des salariés racontent ce que leur coûte la vérification des réponses des chatbots de leurs collègues.** Un participant à Hacker News décrit comment des assistants reliés à Slack remplacent les échanges directs. D’autres se demandent à qui revient la vérification d’un signalement de bogue plausible avant sa transmission. Ce sont des témoignages individuels en milieu professionnel. Source : https://news.ycombinator.com/item?id=50927814

**Des radiologues s’interrogent sur les critères d’échec d’un benchmark de comptes rendus de scanner.** Le responsable du benchmark annonce un taux d’échec de 81–93 % sur les comptes rendus complets des modèles généralistes. Un radiologue rappelle que les cliniciens ont souvent accès aux images et comptes rendus antérieurs. Le fil n’a pas permis de clarifier les critères de notation et personne n’a cité de réplication indépendante. Sources : https://news.ycombinator.com/item?id=50917761, https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/

**Les développeurs divergent sur le prix futur des outils d’IA.** Un groupe s’attend à ce que la baisse du coût par token rapproche les prix du coût du matériel et de l’électricité. D’autres prévoient la fin des subventions et une baisse de la valeur marchande des travaux faciles à reproduire. Le débat n’apporte aucune nouvelle série de prix. Sources : https://news.ycombinator.com/item?id=50911359, https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/

**Des lecteurs contestent un benchmark privé de programmation pour DeepSeek Flash.** Les commentaires mettent en doute les classements et les taux de succès du cache proches de 100 % pour des modèles concurrents. Un autre indice a enregistré un gain de 12 points en programmation avec le logiciel de DeepSeek. Les expériences individuelles divergent et le test privé ne permet pas de trancher. Sources : https://news.ycombinator.com/item?id=50922254, https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark

**Selon un journaliste spécialisé en sécurité, les retards accumulés dans l’application des correctifs coûtent plus cher.** Brian Krebs estime que l’automatisation modifie la rentabilité des attaques contre les systèmes négligés. Des lecteurs se demandent si les petites équipes de défense peuvent obtenir des outils comparables. Leurs prévisions sur les attaques à venir relèvent de l’opinion. Sources : https://news.ycombinator.com/item?id=50914441, https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/

**Un essai demande qui choisit le problème quand l’IA apporte les réponses.** Selon l’auteur de fast.ai, apprendre à repérer un problème qui mérite d’être traité demande une pratique différente de celle qui consiste à résoudre un exercice imposé. Des lecteurs rétorquent qu’échanger des idées avec un modèle peut aussi aider à choisir le problème. La discussion n’apporte aucune nouvelle expérience. Sources : https://news.ycombinator.com/item?id=50921804, https://www.fast.ai/posts/2026-12-09-problem-finding/

**ReverseBench soulève la question des réponses mémorisées.** Le responsable du projet indique qu’un modèle Claude de premier plan citait parfois les réponses du benchmark alors que les outils et l’accès au Web étaient désactivés. Des lecteurs demandent comment des évaluateurs indépendants pourraient établir ce qui se passe à l’intérieur d’un service fermé. Le constat émane d’un seul responsable. Sources : https://news.ycombinator.com/item?id=50888823, https://github.com/nagisanzenin/ReverseBench

**Des lecteurs débattent des éléments à comptabiliser dans un test de compression neuronale.** Voyage AI utilise les probabilités du prochain token pour comprimer du texte sans perte. Selon des intervenants, il faut tenir compte d’un éventuel recoupement avec les données d’entraînement issues de Wikipédia et de la taille du décodeur pour comparer les taux de compression. L’évaluation vient du fournisseur. Sources : https://news.ycombinator.com/item?id=50913660, https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/

**Des recruteurs réexaminent les tests de programmation à domicile.** Des participants à Hacker News suggèrent de discuter de projets antérieurs ou de demander au candidat d’examiner du code comportant des défauts connus. Ce bref échange recense des préférences sans comparer les résultats des recrutements. Source : https://news.ycombinator.com/item?id=50903238

## YouTube

**Deux conférences d’AI Engineer suivent les modifications rédigées par des agents au fil de leur revue.** Alex Lebedev, de PostHog, explique comment transformer les erreurs du produit en propositions de correctifs et les vérifier après intégration. Le titre attribue aux agents 6 000 demandes de fusion mises en production, sans décompte indépendant. Stephen et Cassandra Chin présentent des outils qui relient une modification aux commandes et aux tests de la session réelle. Leur démonstration ne donne aucun chiffre comparatif.

Sources : https://www.youtube.com/watch?v=bQp756z71R0, https://www.youtube.com/watch?v=8DEN90VhnRo

**DeepMind relate six semaines de travail sur une démonstration concernant la mémoire quantique.** Le physicien de Stanford Patrick Hayden a utilisé Gemini et Lean pour achever une démonstration de stabilité concernant une mémoire quantique passive tridimensionnelle. Le laboratoire reconnaît les avancées antérieures de la communauté. Son récit ne quantifie pas la part produite ou vérifiée par le modèle. Source : https://www.youtube.com/watch?v=gDcIGyv1BKI

**Une banque tchèque garde le déploiement en production sous contrôle humain.** Dans le podcast en tchèque AI v kostce, Jaroslav Rychna, directeur de l’ingénierie de Česká spořitelna, aborde les budgets de tokens, les contrôles automatisés et la formation de plus de 1 000 personnes. Il fait état d’un ralentissement du recrutement de débutants. Il s’agit de l’expérience de la banque. Source : https://www.youtube.com/watch?v=M4amh2ua1VI

**Une table ronde à Harvard examine le devenir des conversations spirituelles privées.** Les intervenants du Berkman Klein Center évoquent l’usage des chatbots pour la prière et la confession et citent l’estimation d’OpenAI de plus de 70 millions de requêtes par semaine liées à la religion. Ils s’interrogent sur le contrôle de ces contenus et sur la manière dont un assistant acquiert une autorité. Source : https://www.youtube.com/watch?v=Mj4VuZTrYnE

**Des fondateurs d’une entreprise de biotechnologie jugent une prédiction à l’expérience qu’elle permet d’éviter.** Dans Latent Space, Adrian Veres et Sam Sinai, fondateurs de Dyno Therapeutics, distinguent la prédiction d’un résultat de laboratoire de celle de l’évolution de l’état des patients. Leur argument sur la valeur des expériences infructueuses reflète le vécu de leur entreprise. Source : https://www.youtube.com/watch?v=2AP6Cdi0Csk

**Un économiste suisse parle d’IA et de chômage sur SRF.** Dans l’émission germanophone News Plus, Michael Siegenthaler, chercheur à l’ETH Zurich, attribue à l’IA environ la moitié de la hausse du chômage depuis 2022. La présentation de l’épisode ne précise ni l’indicateur de chômage ni la méthode d’identification, deux éléments indispensables à l’interprétation de l’estimation. Source : https://www.youtube.com/watch?v=fsqcoZWAj-c

**Un podcast slovaque examine ce que les compagnons d’IA enseignent sur les relations.** Dans Srdečne, de SME, la pédagogue Veronika Valkovičová estime qu’un service conçu pour répondre sans cesse peut susciter des attentes irréalistes à l’égard d’un partenaire. Elle reconnaît son attrait pour les personnes isolées et aborde les intérêts commerciaux en jeu. C’est son interprétation. Source : https://www.youtube.com/watch?v=8CdG_AVTsvw

## En bref

**Quatre États américains demandent à la justice d’imposer des contrôles indépendants avant toute poursuite du développement d’IA à haut risque.** Le Rhode Island, le Kentucky, le Nouveau-Mexique et le New Hampshire ont déposé plainte le 16 décembre. Les plaignants réclament un contrôle indépendant et la divulgation des incidents. Quatre anciens chercheurs de laboratoires ont déposé des déclarations alléguant un assouplissement des normes de sécurité avant des lancements. Les pièces déposées contiennent des allégations. La justice ne s’est pas encore prononcée sur la suspension demandée.

Sources : https://riag.ri.gov/press-releases/attorney-general-neronha-bipartisan-coalition-sue-ai-companies-seeking-independent, https://techcrunch.com/2026/12/16/former-ai-researchers-allege-openai-and-anthropic-bent-safety-standards-to-stay-competitive/

**La FTC propose un accord d’un milliard de dollars sur l’accès des enfants à Gemini.** La FTC reproche à Google d’avoir activé des fonctions de dialogue et de recherche pour les moins de 13 ans sans information suffisante ni consentement parental. Le projet d’ordonnance impose un contrôle parental, une option de recherche sans dialogue avec Gemini et la suppression des données en l’absence de consentement. La commission a voté à deux voix contre zéro. L’ordonnance doit être approuvée par la justice.

Sources : https://www.ftc.gov/news-events/news/press-releases/2026/12/ftc-will-require-google-pay-record-1-billion-settle-charges-it-violated-childrens-privacy-law, https://news.ycombinator.com/item?id=50921426

**Les équipes de sécurité disent avoir de moins en moins de temps pour réagir aux failles rendues publiques.** Un dirigeant d’Airbus a dénombré jusqu’à fin août 65 vulnérabilités de priorité maximale, contre dix sur toute l’année 2025, sans ventilation par méthode de découverte. Des rapports d’incidents concernant VMware vCenter et FortiWeb décrivent une exploitation après la mise à disposition de correctifs. Dans le cas de FortiWeb, les chercheurs ont observé une activité six jours après l’avis de sécurité. Le rôle de l’IA dans chaque incident reste incertain.

Sources : https://www.theregister.com/cyber-crime/2026/12/16/airbuss-all-hands-bug-alarms-go-off-65-times-as-ai-flaw-finding-goes-into-overdrive/5316379, https://www.bleepingcomputer.com/news/security/cisa-vmware-auth-bypass-flaw-now-exploited-in-ransomware-attacks/, https://www.theregister.com/security/2026/12/15/critical-vmware-vcenter-auth-bypass-bug-exploited-to-hijack-sso-directory-and-steal-secrets/5316858, https://www.theregister.com/security/2026/12/16/critical-fortinet-authentication-bypass-flaw-under-attack/5317115

**Des parlementaires américains proposent de taxer l’électricité des grands centres de données d’IA.** Le texte prévoit dix cents par kWh pour les centres dont la demande de pointe atteint 20–500 MW et vingt cents au-delà de 500 MW, avec des exemptions pour les installations publiques et celles réservées aux universités. Les auteurs du texte, qui vient d’être déposé, estiment les recettes à plus de 440 milliards de dollars en dix ans. Source : https://www.theregister.com/on-prem/2026/12/16/democrats-want-ai-datacenters-to-pay-for-their-power-habit/5317077

**Des fournisseurs de matériel publient deux mesures différentes de la capacité d’inférence.** Hygon annonce 288 Go de HBM3E et 7,2 To/s de bande passante pour son S4000 à refroidissement liquide. Ses comparaisons de baies supposent des conditions idéales. Gimlet Labs annonce plus de 1 600 tokens/s sur un modèle à 816 milliards de paramètres en répartissant le traitement des entrées et le décodage entre NVIDIA et Cerebras. Cette présentation privée ne précise ni les performances de référence sur GPU seuls, ni le prix, ni la latence.

Sources : https://www.tomshardware.com/tech-industry/artificial-intelligence/hygon-unveils-290-billion-transistor-ai-accelerator-claims-up-to-70-percent-of-the-performance-of-gb300-at-the-cost-of-efficiency-nvidia-retains-6-49x-performance-per-watt-lead-in-fp4-operations, https://www.theregister.com/systems/2026/12/16/gimlet-labs-serves-up-nvidia-gpus-on-cerebras-dinner-plate-sized-chips-for-super-fast-inference/5316845

**Des fabricants de puces prennent de nouveaux engagements industriels aux États-Unis.** Le projet texan de TSMC est estimé à environ 22,6 milliards de dollars, avec 2 099 emplois en première phase et aucune date de production. Le plan de Samsung à Taylor passe de 37 milliards de dollars à un maximum de 133 milliards. Apple s’engage à consacrer 8,5 milliards de dollars à des mémoires Micron fabriquées aux États-Unis à partir de 2028. Ces chiffres portent sur des engagements et ne mesurent pas la capacité en service. Source : https://www.theregister.com/public-sector/2026/12/16/merry-chipmas-tsmc-samsung-micron-cap-off-banner-year-with-massive-us-investments/5317155

**Le patron de NVIDIA est entendu à huis clos par la Chambre des représentants.** Selon la presse, Jensen Huang a rencontré les parlementaires le 16 décembre après l’inculpation de trois hommes par les procureurs fédéraux pour le détournement présumé d’environ 2,5 milliards de dollars de matériel pour serveurs. NVIDIA dit coopérer. Les accusations restent à prouver et aucun témoignage public ne ressort de cette séance à huis clos. Source : https://techcrunch.com/2026/12/16/nvidia-ceo-jensen-huangs-affair-with-alleged-chinese-spy-a-timeline/

## Économie en bref

**Cyera a levé un milliard de dollars pour une valorisation estimée à 20 milliards de dollars.** L’entreprise vend des outils qui surveillent et autorisent les actions des agents. Sa valorisation s’élevait à 12 milliards de dollars en juin. Aucun chiffre d’affaires ni nombre de clients n’accompagnait ces données. Sources : https://techcrunch.com/2026/12/16/cyera-a-cybersecurity-startup-focused-on-agent-safety-raises-1b/, https://techcrunch.com/2026/12/16/cognition-acquires-zellic-its-second-cyber-acquisition-in-as-many-months/
