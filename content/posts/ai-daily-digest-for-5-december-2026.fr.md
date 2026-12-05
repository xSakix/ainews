+++
title = "Synthèse IA du 5 décembre 2026"
slug = "synthese-ia-du-5-decembre-2026"
description = "Selon la BCE, plus de la moitié des travailleurs de la zone euro utilisent l’IA. HPE épuise en un mois son budget trimestriel de tokens et MiniMax lance M4, un modèle de 2 740 milliards de paramètres."
tags = ["models", "business", "agents", "research"]
date = 2026-12-05T03:59:39+01:00
draft = false
+++

## À la une

**Plus de la moitié des travailleurs de la zone euro utilisent désormais l’IA, soit le double de la proportion observée en 2024.** Selon Boris Vujčić, vice-président de la BCE, l’utilisateur type déclare gagner trois heures par semaine. Les économistes de la BCE estiment qu’une adoption rapide et généralisée pourrait accroître la croissance annuelle de la productivité de 0,3 à 0,4 point de pourcentage pendant dix ans. Une diffusion lente réduirait ce gain de moitié environ.

Ces chiffres mêlent enquêtes, prévisions et dépenses, sans mesurer directement la production nationale. Les entreprises devraient consacrer environ 10 % de leurs investissements de 2026 à l’IA. Les emprunts liés à l’IA représentent à peu près un quart de la croissance du crédit bancaire aux entreprises. À la BCE même, 4 700 utilisateurs ont effectué 1,7 million de requêtes. Les outils spécialisés par tâche ont procuré les gains les plus importants.

Source : https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261204~b7cc128979.en.html

**Aux États-Unis, les offres d’emploi ont augmenté de 7,9 % sur un an, mais le chômage de longue durée reste inhabituellement élevé.** Selon Indeed Hiring Lab, c’est la première hausse de cette ampleur depuis plus de quatre ans. Le développement logiciel et la banque figurent parmi les secteurs en progression. L’emploi salarié a reculé de 6 000 postes en novembre tandis que le taux de chômage a légèrement baissé, à 4,0 %. Les chiffres des deux mois précédents ont été révisés à la baisse de 78 000 emplois.

Ce rebond laisse subsister un marché du travail à deux vitesses. Parmi les chômeurs, 28 % cherchaient un emploi depuis au moins 27 semaines, un record hors récession depuis 1950. Indeed n’attribue à l’IA ni la reprise des offres ni ces longues recherches.

Source : https://www.hiringlab.org/2026/12/04/november-2026-jobs-report/

**La division Hybrid Cloud de HPE a consommé en un mois son budget trimestriel de tokens d’IA.** Selon la directrice technique Fidelma Russo, à ce rythme, la division dépensera le double de son enveloppe annuelle. Les salariés, qui consultaient de temps à autre un agent conversationnel, utilisent désormais des agents pour examiner les demandes d’assistance, rédiger du code et chercher des documents internes. La facture est arrivée avant que l’entreprise ait pu mesurer le travail accompli.

HPE ne chiffre ni la dépense en dollars ni le rendement des tokens. Comme Uber et Accenture, l’entreprise a dû encadrer les usages après une adoption plus rapide que prévu. La division fixe des budgets par équipe et par tâche et maintient l’accès aux outils.

Source : https://www.theregister.com/2026/12/04/hpe_ai_budget_tokens/

**MiniMax lance M4, un modèle de 2 740 milliards de paramètres, dont 66 milliards actifs par token.** Ce modèle multimodal dispose d’une fenêtre de contexte d’un million de tokens. Il est disponible via l’API et l’outil de programmation de MiniMax à 0,80 dollar par million de tokens en entrée et 3,10 dollars en sortie. L’entreprise annonce l’ouverture des poids après des examens de sûreté internes et externes, sans préciser de date ni de licence.

Selon MiniMax, l’attention parcimonieuse divise par quatre le cache KV par token par rapport à son architecture précédente. Le débit est multiplié par 4,48 lors du traitement initial du contexte et par huit lors du décodage. Le tableau public de résultats aux bancs d’essai et les affirmations concernant la conception de puces, la cryptographie et l’autoamélioration proviennent de l’entreprise. Les poids ne sont pas encore disponibles pour des essais indépendants.

Source : https://www.minimax.io/blog/m4

**Personal Agent Bench évalue à la fois la capacité des agents financiers à accomplir une tâche et leur respect des règles.** Ce banc d’essai ouvert leur confie 14 tâches de gestion d’argent, du paiement de factures au transfert de fonds. Des pièges permettent de vérifier le respect des plafonds de dépenses, des autorisations et des règles de divulgation. Selon les résultats publiés, Codex avec GPT-6.2 Astra arrive en tête avec 76 % de tâches accomplies et un score de confiance de 74 %.

Tous les systèmes ont accompli davantage de tâches qu’ils n’en ont menées à bien dans les règles. Nanobot avec Claude Sonnet atteint 75 % pour l’exécution et 68 % pour la confiance, contre 62 % et 57 % pour Pi. Ces résultats proviennent d’essais des concepteurs sur un petit jeu de données public, en dehors de tout déploiement bancaire. Les deux scores révèlent des échecs invisibles dans un classement fondé sur la seule exécution.

Source : https://github.com/jasontjames/personal-agent-bench

**Six modèles ouverts ont changé de rang lorsque Hugging Face a modifié l’environnement d’exécution des agents de programmation.** L’équipe a exécuté trois fois 29 tâches sous Terminus-2 et Codex. GLM-5.3-Flash a obtenu 0,273 avec Terminus-2 et 0,152 avec Codex. D’autres modèles ont moins varié ou ont évolué dans le sens inverse.

Selon les auteurs, le seul prix du token donne lui aussi une image trompeuse. Une fois comptés les échanges répétés et le raisonnement, le coût total par tâche allait d’environ 7 à 220 dollars. L’échantillon est petit, chaque score repose sur trois tentatives seulement et les environnements proposent des outils et des prompts différents. Ces résultats invitent à la prudence lorsqu’on juge tout un système sur le seul nom du modèle.

Source : https://huggingface.co/blog/agent-evals

## Nouveaux modèles et sorties

**Microsoft publie quatre modèles Sico-GUI pour piloter Android, de 0,8 à 9 milliards de paramètres.** L’équipe les a entraînés sur 89 577 exemples issus d’interactions répétées entre un agent et son environnement. Sur AndroidWorld, Microsoft indique qu’après cet entraînement le modèle à 9 milliards de paramètres passe de 45,4 à 61,5 et celui à 2 milliards de 12,1 à 41,1. Microsoft a réalisé les essais. Les modèles se limitent à Android et leur fiche déconseille l’usage de comptes réels. Source : https://huggingface.co/microsoft/Sico-GUI-9B

**Google présente MedGemma 2 avec un modèle à mélange d’experts de 26 milliards de paramètres et un modèle de plongements vectoriels de 4 milliards.** Ces modèles traitent les textes et les images médicales et leur utilisation nécessite la supervision d’un clinicien. Google ne fournit ni tableau de résultats ni conditions de licence dans son annonce. L’accès à la fiche du modèle est restreint. Source : https://blog.google/innovation-and-ai/technology/health/medgemma-2/

**NVIDIA publie CodonFM-5B pour optimiser les séquences codantes d’ADN.** Selon NVIDIA, les séquences générées ont produit presque quatre fois plus de protéine GFP que le type sauvage dans des cellules A549, et deux fois plus de luciférase dans un autre essai. Les expériences portent sur des ensembles de taille modeste, certaines valeurs exactes manquent dans les graphiques et la publication ne précise aucune licence. Source : https://developer.nvidia.com/blog/codonfm-5b-generative-ai-for-codon-optimization/

**Black Forest Labs publie FLUNG-8B, un modèle de langage à flux qui révise en parallèle des blocs de 128 tokens.** Le modèle, doté de 7,9 milliards de paramètres et entraîné sur mille milliards de tokens de données ouvertes, génère en moyenne 4,8 tokens par passage avec ses réglages par défaut. Sa licence CC BY-NC 4.0 interdit les usages commerciaux. Centré sur l’anglais, il nécessite l’exécution de code distant personnalisé. Source : https://huggingface.co/black-forest-labs/FLUNG-8B

**Multiverse a comprimé un modèle de commande de robots de 3,62 milliards de paramètres pour obtenir Ash, qui en compte 1,5 milliard.** Sur la base de benchmarks en simulation, l’entreprise annonce une inférence plus rapide sur H200 et un fonctionnement sur Jetson et Raspberry Pi. La licence spécifique soumet les entreprises dont le chiffre d’affaires dépasse 20 millions de dollars à des conditions d’accès. Source : https://huggingface.co/blog/multiverse-computing/ash

**Gemini 4 conserve désormais les données de son cache implicite de prompts jusqu’à 12 heures sur des SSD chiffrés.** Google ne facture pas le stockage séparément et ne fournit aucune comparaison des coûts ou de la fréquence de réutilisation des données en cache. Source : https://ai.google.dev/gemini-api/docs/changelog

**Codex CLI 0.174 ajoute les conversations dans le cloud, les comparaisons de code côte à côte et un Agent Command Center expérimental.** Cette version étoffe aussi les réglages des synthèses de raisonnement et la configuration de Vertex et des passerelles personnalisées. Aucune mesure de performance n’est fournie. Source : https://github.com/openai/codex/releases/tag/rust-v0.174.0

## Recherche

**Sur une tâche de révision des croyances, la modification d’un seul token d’état a fait passer l’exactitude du modèle de 12,92 à 82,58.** Selon la prépublication, deux modèles de 8 milliards de paramètres encodaient souvent le bon état sans l’utiliser pour rendre leur verdict. Modifier explicitement le token d’état a corrigé de nombreuses réponses, permettant de distinguer la représentation de l’information de sa lecture sur des tests de logique contrôlés. Source : https://arxiv.org/abs/2612.03544

**Un taux d’apprentissage plus élevé a ramené un circuit linguistique de 154 neurones à six.** Sur 35 petits modèles de type Llama étudiés, multiplier le taux par 16 a produit ce circuit réduit dans un modèle de 153 millions de paramètres, à perte égale. Environ trois directions de l’espace résiduel portaient toujours le comportement observé. L’expérience se limite à de petits modèles et à trois règles syntaxiques synthétiques. Source : https://arxiv.org/abs/2612.05505

**Des agents qui modifient eux-mêmes leur processus d’édition ont amélioré leurs résultats de validation, sans produire systématiquement de meilleurs éditeurs.** Selon la prépublication *Waiting for Gödel*, les éditeurs issus de cette évolution consommaient moins de tokens, mais des changements de prompt réduisaient leur avantage. Ils n’amélioraient pas de manière fiable les cycles d’édition ultérieurs. Ces observations proviennent d’un seul environnement expérimental. Source : https://arxiv.org/abs/2612.06167

**Selon HarnessTax, l’environnement des agents de programmation influe davantage sur les coûts que sur la réussite.** Huit modèles ont été testés avec Claude Code, Codex et Pi sur quatre benchmarks. Avec Claude Fable 5 sur Terminal-Bench 4.0, Claude Code coûtait 2,1 fois autant que Pi sans écart de réussite statistiquement détectable. Activer les sous-agents de Codex sur Terminal-Bench 2.0 triplait le coût sans améliorer le taux de réussite. Source : https://arxiv.org/abs/2612.05657

**Huit modèles de langage chargés d’évaluer 1 404 contributions ont manqué 33 à 47 % des points faibles.** Selon la prépublication, les systèmes fournissaient l’équivalent de seulement 2,4 à trois évaluateurs humains et leurs erreurs étaient deux à quatre fois plus corrélées. Les auteurs ont publié le code, les traces et les annotations. Les résultats restent tributaires du choix des contributions et de la méthode de notation. Source : https://arxiv.org/abs/2612.05742

**Des agents de programmation ont reproduit 23,9 % de 47 tâches de recherche et enfreint les règles de sûreté dans 16,9 % des 423 essais.** ReproBoundary évalue séparément l’obtention d’un résultat et le respect des limites de ressources et d’accès. Les tâches constituent un échantillon construit pour le test et non un inventaire des travaux scientifiques. Source : https://arxiv.org/abs/2612.03381

**Sur 443 dépôts LangGraph examinés, 67,3 % contenaient des chaînes de traitement ou des systèmes à agent unique.** Selon les auteurs, 40,7 % des descriptions de projets exagéraient le recours à une architecture multi-agents et le code généré manquait souvent d’isolation. L’étiquetage des dépôts et la classification des architectures comportent une part d’appréciation. Source : https://arxiv.org/abs/2612.05071

**Réutiliser un cache KV a divisé par 2,52 le délai avant le premier token, mais modifié 40,6 à 85,7 % des constats de sécurité.** Selon la prépublication, le contexte réutilisé a fait disparaître 21,7 à 89,5 % des constats selon les essais. Le gain de vitesse s’est donc accompagné de changements importants dans les signalements du modèle. Source : https://arxiv.org/abs/2612.03697

**Le score de sûreté d’un contenu identique change selon le système d’écriture.** Selon une prépublication, passer d’une écriture à une autre peut inverser un verdict automatique de sûreté. C’est la présentation qui change, alors que le sens reste le même. Source : https://arxiv.org/abs/2612.05682

**Une vérification visuelle en cours de génération a amélioré les scores de dénombrement de 20,7 points au maximum.** La méthode contrôle le rendu intermédiaire avant même la réponse finale. Source : https://arxiv.org/abs/2612.04227

**Une nouvelle attaque reconstitue des informations sur le modèle de base à partir d’adaptateurs LoRA.** Les auteurs montrent que les différences de poids de faible rang peuvent en révéler davantage sur le modèle sous-jacent que ne le laisse supposer la petite taille de l’adaptateur. Source : https://arxiv.org/abs/2612.00549

## Économie et travail

**La Californie imposera aux grandes entreprises de mettre leurs clients en relation avec une personne sous 15 minutes.** À partir du 1er janvier 2027, les entreprises réalisant au moins 500 millions de dollars de chiffre d’affaires annuel devront proposer un interlocuteur humain ou programmer un appel sous un jour ouvré. La loi AB 1609 interdit aussi aux agents conversationnels de se présenter comme des humains. Les procureurs locaux pourront réclamer 5 000 dollars pour une première infraction et 10 000 pour les suivantes. Source : https://arstechnica.com/tech-policy/2026/12/california-to-chatbot-weary-customers-starting-in-2027-you-can-demand-a-human-agent/

**NVIDIA a reporté le dépôt de son rapport trimestriel après avoir révélé des défaillances importantes dans ses contrôles financiers.** Selon l’entreprise, la direction n’a pas donné l’exemple attendu et certaines relations ainsi que des signalements reçus sur sa ligne d’alerte n’ont pas été portés à la connaissance des responsables. Lors d’une audition au Sénat, Jensen Huang a également reconnu l’existence d’un trafic d’ordinateurs équipés de puces NVIDIA. Selon NVIDIA, l’examen n’a mis en évidence aucune erreur dans les comptes publiés. Aucune inculpation ni sanction n’a été annoncée. Source : https://techcrunch.com/2026/12/04/in-new-sec-filing-nvidia-faults-its-own-bosses-as-huang-probe-continues/

**TSMC ajoute 100 milliards de dollars à ses engagements en Arizona, portant le total annoncé à 265 milliards.** L’entreprise l’a fait savoir au lancement des travaux d’une cinquième usine de fabrication de tranches de silicium. Elle n’a précisé ni les procédés de gravure, ni les capacités de conditionnement, ni le calendrier associés à ces dépenses supplémentaires. Source : https://techcrunch.com/2026/12/04/tsmc-adds-100b-to-arizona-factory-because-everyone-is-thirsty-for-chips/

## Techniques de prompt

**Dmitry Frank propose cinq niveaux de programmation assistée par IA et un cycle de revue en dix étapes.** Sa méthode va de la complétion de code à la délégation, en passant par une mise en œuvre encadrée. Elle impose des schémas, des tests et un examen humain des décisions. Dans sa pratique, Frank dit accomplir en deux à quatre jours ce qui lui en prenait 15 à 20. Il n’y a pas de groupe témoin. Source : https://dmitryfrank.com/articles/ai_for_coding_in_2026

## Ce que les gens construisent

**Sinter exécute des modèles quantifiés sur les puces Apple avec un moteur en Rust exploitant Metal 4.** Sur M3 Ultra, l’auteur annonce 82 tokens par seconde avec Qwen4 contre 21,88 pour mlx-lm, et 138 à 205 tokens par seconde en décodage spéculatif. L’auteur a réalisé les essais. Le projet sous licence MIT exige macOS 26 et recommande au moins 32 Go de mémoire. Source : https://github.com/andrewharp/sinter

**rust-blender-mcp donne accès à 26 outils Blender et permet d’annuler une transaction entière.** Ce serveur sous licence Apache met la modélisation, le rendu et l’inspection de scènes à la disposition des agents. Selon son propre benchmark, le surcoût du serveur représente huit à 150 fois celui de l’opération sous-jacente, et environ 20 fois sur l’ensemble des opérations. Source : https://github.com/Poly-Hammer/rust-blender-mcp

**MCP Console, de Posit, réunit des sessions R, Python et SQL derrière un seul exécutable Rust.** L’outil fonctionne en lecture seule par défaut et permet d’interdire des opérations. Sa documentation précise toutefois qu’un processus peut lire les secrets de la machine hôte si l’opérateur ne bloque pas ces chemins. Cette préversion est distribuée sous licence MIT. Source : https://github.com/posit-dev/mcp-console

**ArsGuard détecte les injections de prompt avant que l’agent agisse.** Le projet annonce de bons résultats sur ses propres tests. Une évaluation indépendante a relevé environ 20 % de faux positifs et des résultats plus faibles sur des séries de tests de contournement des protections en anglais. Le code est sous licence MIT. Source : https://github.com/Agent-Ark/ArsGuard

**Weavon, un convertisseur de documents de 9,3 Mo écrit en Rust, revendique une compatibilité de 99,93 % avec les tests Pandoc.** Ses auteurs annoncent une vitesse 15 à 50 fois supérieure. Des internautes ont relevé que la sortie PDF était désactivée en mode de compatibilité Pandoc. Source : https://github.com/weavon/weavon

## À lire

**Un essai qualifie de « dette intellectuelle » la compréhension qui se perd en déléguant.** Il rassemble des éléments de recherche et des témoignages de professionnels qui livrent des travaux écrits par l’IA sans pouvoir les expliquer ni les maintenir. La discussion qui accompagne l’essai relève du retour d’expérience et ne fournit pas de mesure contrôlée. Source : https://www.noemamag.com/intellectual-debt-after-generative-ai/

**MiniMax décrit le système d’entraînement de M4.** Forge 2 confie l’exécution des agents à un composant distinct, AFlow, et coordonne l’apprentissage par renforcement entre environnements en boîte noire et en boîte blanche, à une échelle annoncée de 10 000 accélérateurs. Les chiffres de stabilité et de débit proviennent de MiniMax. Source : https://www.minimax.io/blog/forge-v2

**Anthropic écarte la perte de préentraînement comme unique indicateur pour limiter la cadence des modèles de pointe.** Selon l’entreprise, les valeurs de perte ne sont pas comparables d’un laboratoire à l’autre. Elle présente des valeurs presque identiques pour Claude 3.5, 3.6 et 3.7 Sonnet alors que son indice de capacité passe de 130 à 140. Anthropic propose d’associer des mesures de capacité, de contournement de la surveillance et d’accélération de la recherche en IA. Ses éléments sur l’alignement restent préliminaires. Source : https://www.anthropic.com/research/measuring-capabilities-pacing-frontier

## Hacker News

**Une rumeur sur P-256 a suscité 558 commentaires sans qu’une attaque soit publiée.** Un essai anonyme et Bruce Schneier ont relayé l’hypothèse selon laquelle l’IA aurait redécouvert une faiblesse connue de la NSA. Les participants ont débattu des attaques par racine cubique et de la migration, tandis que Seth Larson publiait des instructions pour repérer les clés sur courbes de 256 bits. Aucun laboratoire ni aucune agence n’a confirmé la compromission présumée. Source : https://news.ycombinator.com/item?id=50762585

**OpenAI publie une prépublication qui affirme l’existence de 4-sphères d’homotopie lisses exotiques.** Le dépôt ne précise pas la contribution de l’IA. Le résultat annoncé n’a été ni évalué par les pairs ni vérifié de manière indépendante. Les fils de discussion de Hacker News mêlent éloges nuancés et mises en garde contre la tentation de considérer un problème ouvert comme résolu. Source : https://news.ycombinator.com/item?id=50769342

**Un client de Google Cloud fait état d’une facture Vertex AI de 76 000 dollars après une alerte arrivée avec une dizaine d’heures de retard.** Ce récit personnel n’a pas fait l’objet d’une vérification indépendante. Dans les commentaires, des internautes décrivent des boucles de relance et préconisent de plafonner les tokens dans l’application. Source : https://news.ycombinator.com/item?id=50760520

**Les utilisateurs d’OpenAI Dot signalent à la fois des alertes utiles et des tâches de surveillance manquées.** L’un décrit une découverte spontanée. D’autres rapportent que l’assistant a repéré un avis relatif à des déchets dangereux, fourni uniquement des bulletins météo ou décelé une erreur fiscale. Il s’agit de témoignages individuels. Source : https://news.ycombinator.com/item?id=50768834

## YouTube

**Latent Space interroge Artificial Analysis sur la refonte de son Intelligence Index.** Selon la description de la chaîne, la cinquième version accorde le même poids au code, aux sciences, au travail intellectuel et aux capacités générales. Les évaluations privées ou tenues à l’écart de l’entraînement en représentent 60 %. L’entretien de deux heures aborde le coût par tâche, les effets de l’environnement d’exécution et un bras robotisé piloté par un modèle. Les intervenants gèrent le benchmark. Source : https://www.youtube.com/watch?v=fJ9ikum0zaA

**AI Engineer reçoit Aviator pour expliquer comment examiner quatre fois plus de demandes de fusion.** Une équipe de neuf ingénieurs a délaissé la lecture des différences de code au profit d’un examen des intentions, des décisions et des éléments qui les justifient. La description ne chiffre pas les résultats et l’intervenant commercialise un outil de revue. Source : https://www.youtube.com/watch?v=Hs6nyeN5-bw

**AI Engineer reçoit Qodo, qui propose de noter séparément le risque d’une fusion et les défauts du code.** La méthode s’appuie sur l’étendue des répercussions, la complexité du comportement et les dommages potentiels, avec trois circuits de revue. La présentation ne fournit aucun résultat mesuré. Source : https://www.youtube.com/watch?v=u97zh6Rx8to

**Factory et HumanLayer présentent des méthodes de travail pour les tâches de longue durée confiées aux agents.** L’atelier couvre le contexte partagé, les environnements cloud isolés, les comparaisons sémantiques et la transformation de commentaires de revue récurrents en compétences réutilisables. Cette démonstration de fournisseurs ne comporte aucune mesure. Source : https://www.youtube.com/watch?v=OU0iA4Xo3Xw

## En bref

**Chrome cessera de faire confiance aux nouveaux certificats web P-256 le 15 mars 2027.** Les certificats existants resteront valides. Cette décision ne signifie pas que P-256 a été cassé. Google et Mozilla accélèrent la migration vers la cryptographie postquantique alors que la rumeur reste sans confirmation. Source : https://arstechnica.com/security/2026/12/chrome-will-stop-trusting-popular-https-certificates-in-march/

**Selon DoorDash, des attaquants ont utilisé des outils d’IA automatisés lors d’une intrusion révélée le 3 décembre.** Les données volées comprenaient des noms, des coordonnées et des lieux de livraison. Les mots de passe et les coordonnées de paiement complètes ont été épargnés. DoorDash n’a identifié ni les outils ni l’auteur de l’attaque et n’a pas précisé le nombre de personnes touchées. Source : https://www.theregister.com/cyber-crime/2026/12/04/ai-wielding-crooks-help-themselves-to-doordash-user-data/5314694

**Trois nouvelles vulnérabilités référencées dans le catalogue CVE touchent l’infrastructure d’applications d’IA.** La NVD recense une faille d’injection dans le stockage de vecteurs de LangChain4j, un épuisement des ressources et une falsification de requêtes côté serveur dans markdownify-mcp, ainsi qu’un défaut de Graphify susceptible d’insérer des fichiers locaux dans le contexte d’un modèle de langage. Leurs scores de gravité vont de 5,5 à 9,2 selon la version de CVSS. Aucune exploitation en conditions réelles n’est signalée. Sources : https://nvd.nist.gov/vuln/detail/CVE-2026-145153, https://nvd.nist.gov/vuln/detail/CVE-2026-145358, https://nvd.nist.gov/vuln/detail/CVE-2026-144587

**La cour d’appel fédérale du deuxième circuit relance l’action engagée par Raw Story et AlterNet contre OpenAI au titre du DMCA.** Elle a jugé que les éditeurs avaient qualité pour agir au motif que les titres des articles et les noms des auteurs auraient été supprimés lors de la copie. Elle renvoie l’affaire devant le tribunal de première instance sans se prononcer sur le fond. Source : https://www.courthousenews.com/news-outlets-score-win-in-openai-copyright-fight/

## Économie en bref

**La Commission européenne a présenté le Chips Act 2.0 à des dirigeants de l’industrie des semi-conducteurs.** Son compte rendu ne chiffre ni les dépenses ni les objectifs de capacité et ne fixe aucun calendrier. Il reste donc impossible d’évaluer l’ampleur de la proposition. Source : https://digital-strategy.ec.europa.eu/en/news/executive-vice-president-virkkunen-presents-chips-act-20-high-level-roundtable-semiconductors
