+++
title = "Synthèse IA du 20 décembre 2026"
slug = "synthese-ia-du-20-decembre-2026"
description = "La Fed de New York mesure un écart dans les attentes des travailleurs, des chercheurs de la BRI retracent la dette liée à l'IA et un modèle d'identification d'oiseaux fonctionne sur un téléphone."
tags = ["business", "models", "research", "projects"]
date = 2026-12-20T03:57:43+01:00
draft = false
+++

Les travailleurs qui donnaient autrefois des réponses similaires sur le risque de perdre leur emploi évaluent désormais leurs probabilités différemment. Ce changement apparaît dans une enquête de la Fed de New York bien avant que quiconque puisse dire quels emplois précis l'IA a remplacés.

## À la une

**Les travailleurs américains occupant des emplois plus exposés à l'IA estiment leur risque de licenciement supérieur de près de trois points de pourcentage.**

Des chercheurs de la Fed de New York ont croisé une enquête mensuelle auprès des travailleurs avec un indice des tâches que l'IA pourrait accélérer dans chaque profession. Avant 2024, les travailleurs situés au-dessus et en dessous de la médiane d'exposition donnaient des réponses similaires lorsqu'on les interrogeait sur le risque de perdre leur emploi au cours de l'année suivante. En juin 2026, le groupe le plus exposé évaluait ce risque à près de trois points de pourcentage de plus, soit un écart relatif de 28 %.

L'enquête s'est déroulée de janvier 2013 à juin 2026. L'écart était particulièrement marqué chez les diplômés de l'enseignement supérieur et les revenus les plus élevés. La répartition de l'exposition selon les professions est restée relativement stable ; ce qui a évolué, ce sont les anticipations déclarées par les travailleurs. L'enquête ne montre pas si un employeur a déployé un outil ou supprimé un poste.

Source : https://libertystreeteconomics.newyorkfed.org/2026/12/ai-exposure-and-the-rise-of-labor-market-pessimism/

**Des chercheurs de la BRI ont rattaché 18 % de la dette liée à l'IA aux assureurs.**

Qui détient la dette derrière un nouveau centre de données ? Des chercheurs de la Banque des règlements internationaux (BRI) estiment que les banques et les fonds de dette privée détiennent ensemble environ 30 % de la dette liée à l'IA, les assureurs 18 % et les fonds d'investissement 16 %. Ils n'ont pas pu attribuer plus d'un sixième à un détenteur identifiable. Cette zone d'ombre compte lorsqu'il s'agit d'estimer qui absorberait une éventuelle perte.

Les assureurs-vie américains achètent des titres adossés à des baux de centres de données conclus avec de grandes entreprises technologiques. Ces titres peuvent offrir un rendement supérieur aux obligations d'entreprise des locataires tout en bénéficiant de la même faible exigence en capital que d'autres dettes bien notées. Les auteurs estiment des pertes initiales modérées pour l'ensemble des assureurs selon des scénarios de crise historiques, avec des pertes potentiellement plus importantes dans certains établissements. Ces estimations n'engagent que leurs auteurs.

Source : https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk

**Le petit modèle d'une application d'identification d'oiseaux a devancé son modèle enseignant sur des photographies de terrain.**

John Lian voulait identifier des centaines d'oiseaux dans sa photothèque sans envoyer chaque image à une API payante. Son modèle WingCLIP-0.3 compte 38,7 millions de paramètres et fonctionne dans un navigateur ou sur un iPhone. Lors de son test sur la collection NABirds de Cornell, il a classé la bonne espèce en première position dans 86,8 % des cas, contre 86,3 % pour son modèle enseignant de 304 millions de paramètres, BioCLIP-2.

Les deux modèles devaient choisir parmi 11 167 espèces, alors même que les images de test ne couvraient que 401 espèces nord-américaines. John Lian a entraîné le modèle sur des images distinctes d'iNaturalist pendant environ trente heures de GPU. Il n'a pas mesuré la précision de l'API payante d'origine, et les modèles propriétaires d'ornithologie sont restés en dehors de sa comparaison. Les poids publiés sont soumis à une licence non commerciale.

Source : https://johnlian.net/posts/wingdex/

**Prime Intellect a publié les poids d'un modèle qui active 13 milliards de ses 284 milliards de paramètres.**

INTELLECT-4 s'appuie sur un modèle DeepSeek. Prime Intellect indique avoir effectué plus de cinq millions de séquences d'entraînement (rollouts) en neuf jours et demi sur 456 GPU B200. Dans son évaluation d'entraînement DeepSWE, le taux de réussite dès la première tentative au niveau de raisonnement maximal est passé de 38,0 % à 56,6 %. À la fin, même le niveau de raisonnement inférieur dépassait le score initial du niveau maximal tout en consommant un tiers de tokens (jetons) en moins.

Ce modèle textuel accepte un million de tokens de contexte. Sa comparaison publiée utilisait des logiciels différents pour exécuter différents agents et retenait, dans chaque case, le score le plus élevé entre les résultats précédemment publiés et ceux nouvellement mesurés. Les estimations de coût proviennent d'une formule. Les lecteurs qui choisissent un modèle pour une application existante disposent donc de poids à tester, mais pas d'une comparaison contrôlée des coûts pour leur propre charge de travail.

Sources : https://www.primeintellect.ai/blog/intellect-4, https://huggingface.co/PrimeIntellect/INTELLECT-4

**Le meilleur agent de jeu testé par Epoch a remporté 15 parties sur 90, derrière un joueur humain de haut niveau.**

Epoch AI a fait jouer trois modèles au mode Dread de Slay the Spire 2 avec les mêmes commandes que celles disponibles pour les humains. GPT-6.3 Astra a remporté 16,67 % de ses parties, le modèle de Google 6,67 % et celui d'Anthropic aucune. Le taux de victoire humain moyen dans les données était de 6,10 %. Un streamer dont les chercheurs ont vérifié les performances a remporté 23 parties sur 66, soit 34,85 %.

Chaque modèle a affronté les mêmes quinze conditions de départ aléatoires pour chacun des six personnages. Les parties humaines ne reposaient pas sur cet ensemble fixe, et les tentatives répétées d'un même joueur sont liées entre elles. Une erreur d'interface peut également mettre fin à la partie d'un modèle. Ces chiffres décrivent des victoires dans les conditions testées, sur une version bêta évolutive du jeu.

Source : https://epoch.ai/data-insights/slay-the-spire-2-dread-mode

**Meta a publié les poids de modèles qui apprennent à partir de la parole sur plusieurs flux.**

GSLM2 associe un modèle de langage parlé à l'encodeur SpidR 2.0. L'encodeur convertit l'audio en unités discrètes à différents niveaux d'abstraction. Un modèle commun apprend comment ces flux évoluent ensemble. Les travaux couvrent des modèles de 90 millions à 6,5 milliards de paramètres et incluent un entraînement sur jusqu'à six millions d'heures de parole.

L'article est paru le 31 octobre. La nouveauté de décembre est l'accès aux poids sous licence non commerciale. Les chercheurs rapportent des gains sur trois tâches linguistiques. Ces tâches mesurent ce qu'un modèle apprend de la parole ; elles n'établissent pas comment un assistant vocal déployé gérerait une conversation.

Sources : https://huggingface.co/facebook/gslm2-6.5b, https://arxiv.org/abs/2611.01143

## Nouveaux modèles et sorties

**Granite Switch d'IBM peut juger la conversation qu'il vient de lire.** L'aperçu combine une base de 8 milliards de paramètres, un adaptateur de sécurité et onze sondes dans un point de contrôle d'environ 9,6 milliards de paramètres. Le changement de mode peut réutiliser le cache de la conversation. IBM ne fournit aucun score de banc d'essai (benchmark) sur la fiche du modèle et appelle à des tests au niveau applicatif.

Source : https://huggingface.co/ibm-granite/granite-switch-4.2-preview

**Les moteurs d'exécution locaux élargissent la prise en charge des modèles de décembre.** Ollama 0.40.25 ajoute NemoChonk sur MLX et Muse Glimmer 1.5. LM Studio 1.2.7 ajoute Glimmer ainsi que la prise en charge du raisonnement et des appels d'outils de DeepSeek V4.1. La version bêta d'Unsloth ajoute l'entraînement GRPO local ainsi que la prise en charge des nouvelles familles de modèles. Son chiffre de 64 Go pour DeepSeek additionne la mémoire principale et la mémoire graphique.

Sources : https://github.com/ollama/ollama/releases/tag/v0.40.25, https://lmstudio.ai/changelog, https://github.com/unslothai/unsloth/releases/tag/v0.1.939-beta

**llama.cpp a fusionné les opérations d'experts sur Vulkan.** L'auteur de la version b13522 rapporte un gain moyen géométrique de 5,6 % en génération sur huit modèles à mélange d'experts avec une RTX 5090. Le traitement du prompt (instruction) est resté dans la marge de bruit de mesure. Les versions suivantes ont ajouté la multiplication bfloat16 sur Vulkan et des modifications au chargement des modèles quantifiés sur CUDA.

Sources : https://github.com/ggml-org/llama.cpp/releases/tag/b13526, https://github.com/ggml-org/llama.cpp/releases/tag/b13522

**L'API de Claude peut recevoir des images provenant d'outils MCP.** Une interface bêta transmet au modèle les images issues des résultats d'outils, ce qui lui permet d'examiner un graphique ou une capture d'écran renvoyé. OpenAI présente séparément une extension marketing qui relie les chartes de marque, les études clients et les outils de campagne. Ses exemples de performances proviennent de clients.

Sources : https://platform.claude.com/docs/en/release-notes/overview, https://openai.com/index/market-beyond-your-means/

## Recherche

**Apprendre à réviser et apprendre quand s'arrêter relèvent de compétences distinctes.** Sur six familles de modèles allant jusqu'à 32 milliards de paramètres, l'entraînement par imitation a mieux distingué les révisions utiles des révisions superflues que l'apprentissage par renforcement fondé uniquement sur le résultat. SkipStop utilise un modèle figé pour détecter le moment où poursuivre la réflexion change peu de chose. Ses auteurs rapportent 40 % de tokens en moins pour une précision presque identique dans leur comparaison.

Sources : https://arxiv.org/abs/2612.21468, https://arxiv.org/abs/2612.25461

**L'endroit où un modèle conserve un fait modifie la manière dont il peut être récupéré.** Dans des modèles hybrides contrôlés, augmenter le nombre de couches d'attention a affaibli l'influence de l'état récurrent sur les réponses exactes tout en préservant les signaux liés à la langue et au style. Dans une autre expérience, des mises à jour associatives des poids ont permis à Qwen2.5-1.5B de retrouver 504 des 512 faits inventés présentés par groupes de 32. Ce résultat porte sur une tâche de rappel contrôlée.

Sources : https://arxiv.org/abs/2612.28608, https://arxiv.org/abs/2612.23547

**La description qu'un modèle fait de son utilisateur peut diverger de son comportement.** Une étude distingue ce que l'on dit à un modèle au sujet d'un auteur de ce qu'il déduit du texte. Un article de position plaide pour des vérifications comportementales avant d'attribuer des croyances à des caractéristiques internes. Une troisième étude a montré qu'ajuster et tester un outil d'effacement de concepts sur des données qui se chevauchent peut faire paraître l'effacement plus complet qu'il ne l'est.

Sources : https://arxiv.org/abs/2612.29034, https://arxiv.org/abs/2612.22864, https://arxiv.org/abs/2612.27328

**Des mesures de qualité des réponses ont détecté des remplacements silencieux de modèles que l'engagement n'a pas repérés.** Sur 866 527 conversations publiques d'un même service, les mesures de réponses ont signalé cinq des sept remplacements non annoncés pour un budget de 5 % de fausses alertes. Les mesures d'engagement n'en ont signalé aucun. Les dates de remplacement ont été déduites de l'historique logiciel, et la poursuite d'une conversation en dit peu sur le fait qu'une personne ait remarqué un changement.

Source : https://arxiv.org/abs/2612.22758

**Des commentaires de revue plus nombreux peuvent donner l'illusion d'une meilleure détection de bugs.** Dans une étude portant sur sept modèles, un niveau de raisonnement plus élevé a augmenté le coût par bug identifié pour les cinq modèles testés avec une limite de deux commentaires. Associer des commentaires à des bugs connus exigeait un jugement, incluant deux juges IA. Séparément, Qodo indique que GPT-5.6 a utilisé environ moitié moins de tokens par revue que GPT-5.5 et a fonctionné 1,5 fois plus vite sur son benchmark. Les études mesurent des coûts différents.

Sources : https://arxiv.org/abs/2612.25690, https://openai.com/business/customer-stories/qodo

**Les résultats sur la quantification et l'entraînement varient selon la référence retenue.** En NF4, Llama-3.1-8B a perdu 5,12 points sur BBQ, Qwen2.5-7B en a perdu 0,83, et Mistral-7B n'a montré aucune perte significative. Dans une réplication distincte de PROF-GRPO, la référence d'entraînement ordinaire n'a pas amélioré le modèle initial sur MATH-500. L'explication avancée pour le gain de la nouvelle méthode est donc restée sans vérification.

Sources : https://arxiv.org/abs/2612.24159, https://arxiv.org/abs/2612.22800

**Prédire un monde et le contrôler pénalisent des erreurs différentes.** L'ajout de la prédiction d'observations a réduit la réussite moyenne dans ScienceWorld de 14,05 points sur trois graines aléatoires selon une règle de pondération de perte. Une autre étude a testé cinq modèles du monde appris et constaté que leurs lois physiques apparentes pouvaient refléter des limites de mémoire ou la manière dont l'information circule dans le réseau.

Sources : https://arxiv.org/abs/2612.28456, https://arxiv.org/abs/2612.25794

**Des participants ont appris la structure d'un bâtiment virtuel sans carte explicite.** Dans une étude portant sur 35 adultes se déplaçant dans huit pièces, ceux à qui l'on avait donné une règle alignée sur le plan du bâtiment ont assimilé une régularité au niveau de ses ailes. Franchir la limite d'une aile ralentissait la récupération en mémoire. Ces données proviennent d'une tâche humaine de navigation de petite taille.

Source : https://arxiv.org/abs/2612.23308

## Économie et travail

**Des chercheurs suisses estiment une contribution de l'IA à la hausse du chômage.** Sur onze secteurs, le taux est passé de 3,7 % à 5,2 % ; les auteurs attribuent 0,8 point de pourcentage à l'IA générative, selon la SRF et swissinfo. L'étude sous-jacente n'était pas disponible et les chercheurs reconnaissent l'existence d'un ralentissement économique. Dans un reportage américain distinct, Business Insider a suivi sept diplômés en informatique. L'un d'eux a envoyé plus de 400 candidatures. Cette expérience ne permet pas d'établir la fréquence de telles recherches.

Sources : https://www.swissinfo.ch/eng/future-of-work/study-ai-is-driving-up-unemployment-in-switzerland/92544490, https://srf.ch/news/wirtschaft/studie-der-kof-ki-verursacht-zusaetzlich-20-000-arbeitslose-in-der-schweiz, https://www.businessinsider.com/computer-science-graduates-job-market-ai-era-2026-12

**La Banque d'Angleterre cite les dépenses en IA parmi les raisons pour lesquelles l'activité britannique a dépassé les attentes.** Son comité a voté par cinq voix contre quatre le maintien du taux directeur à 4 % ; la minorité souhaitait 4,25 %. Le procès-verbal mentionne les services aux entreprises liés à l'IA mais ne chiffre pas leur contribution à la croissance. Il identifie les perturbations énergétiques comme principal moteur de l'inflation.

Source : https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2026/december-2026

**Une comparaison de modèles chiffre le coût de la tâche achevée.** Le relevé du 15 décembre de Lukas Schwab plaçait le modèle le mieux noté d'Anthropic à 0,74 point d'indice devant GPT-6.3 Astra, pour un coût par tâche 4,3 fois plus élevé. Le résultat dépend de l'indice choisi, des réglages de raisonnement et de la date. Des lecteurs ont contesté que cette charge de travail ressemble à leurs propres sessions de programmation.

Sources : https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html, https://news.ycombinator.com/item?id=50971112

**Un contrôleur aérien identifié a décrit des conflits avec des recommandations de la FAA.** Michael Rejent a déclaré devant le Congrès que les recommandations de SMART avaient contredit le jugement local lors de plusieurs incidents cet automne. Ses avocats affirment qu'un déploiement précipité a accru la charge de travail. Des articles font également état de discussions préliminaires sur les avions en altitude. Ces discussions n'ont pas de calendrier de déploiement ; elles relèvent d'un autre niveau de responsabilité qu'un outil de conseil sur la congestion.

Sources : https://techcrunch.com/2026/12/19/faa-whistleblower-says-ai-rollout-is-leaving-air-traffic-controllers-confused-and-frustrated/, https://www.handelsblatt.com/politik/international/luftfahrt-us-luftfahrtbehoerde-will-aufgaben-von-fluglotsen-an-ki-uebertragen/100279129.html

**La restriction de pré-entraînement d'Anthropic a suscité une licence de protestation et des promesses de résiliation.** Des développeurs ont publié MITNC-1.0, qui refuse les autorisations à Anthropic, et une campagne a commencé à recueillir des engagements. TechCrunch a rapporté les critiques de Tim Sweeney, directeur général d'Epic Games. Un chercheur a décrit séparément un faux positif, tandis que d'autres intervenants proposaient de contribuer des évaluations aux modèles ouverts. Les publications et engagements témoignent d'une protestation ; ils ne fournissent aucun décompte fiable des abonnements résiliés.

Sources : https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/, https://www.businessinsider.com/anthropic-claude-ai-safety-backlash-distillation-china-model-training-2026-12, https://news.ycombinator.com/item?id=50966598, https://news.ycombinator.com/item?id=50970379, https://news.ycombinator.com/item?id=50965083, https://github.com/the-shop/mitnc, https://dumpclaude.com/, https://news.ycombinator.com/item?id=50971192, https://news.ycombinator.com/item?id=50968353, https://news.ycombinator.com/item?id=50960937, https://www.interconnects.ai/p/anthropics-guardrails-against-open

## Ce que les gens construisent

**Les projets d'inférence sur ordinateur de bureau rapportent des gains sur des matériels et des prompts différents.** Les 713,4 tokens de sortie par seconde de Loopy sur une RTX 5090 reposaient sur la génération spéculative et un seul prompt moyenné sur trois exécutions. Actual Computer a publié son moteur local doté de nouvelles opérations matricielles pour NVIDIA et Apple M5. CDX Fold revendique jusqu'à 44,1 % de mémoire Metal maximale en moins. JetBrains indique séparément 167 tokens par seconde sur une RTX 4070 SUPER de 12 Go. Il s'agit de mesures réalisées par les développeurs dans des conditions différentes.

Sources : https://github.com/itsthecsguy/loopy, https://github.com/actual-computer/actual-cpp, https://cdxengine.com/fold_en, https://news.ycombinator.com/item?id=50964502, https://blog.jetbrains.com/junie/2026/12/qwen4-35b-junie-local/

**Deux créateurs ont rendu les services d'agents plus faciles à inspecter ou à héberger.** Le portage non officiel en Go de Hindsight implémente 102 des 137 routes HTTP et 39 outils MCP. Son auteur indique une mémoire résidente de 59–83 Mo dans un petit déploiement, contre 429–484 Mo pour la version originale. Patchbay observe les transcriptions de sessions depuis un seul processus Node.js et affiche les agents, les assistants et les prompts dans un navigateur.

Sources : https://github.com/nkopylov/hindsight-go-port/, https://github.com/ktataa/patchbay

**Freefall relie la voix et l'écran à un agent de bureau sur Mac.** Le projet sépare une application Swift de barre de menus de son planificateur Python et vérifie les actions proposées avant leur exécution. Séparément, Open WebUI recommande de passer à la version 0.14.3 pour bénéficier de correctifs de sécurité. Ses notes de version ne précisent pas les failles individuelles.

Sources : https://github.com/walidboulanouar/freefall, https://github.com/open-webui/open-webui/releases/tag/v0.14.3

**La formulation du prompt a modifié aussi bien des designs de sites web que des commandes de composants.** Slop Bench a noté 1 100 sites web générés à l'aide d'un seul vérificateur. Six des dix-huit compétences de design ont dégradé le score d'un modèle Claude. Sur 96 conceptions simulées de cartes électroniques, Socket Index a constaté que l'ajout d'une consigne de coût déplaçait le choix dominant de microcontrôleur de STMicroelectronics vers WCH. Aucune de ces deux études ne mesure ce que de vrais clients ont finalement acheté.

Sources : https://github.com/dailydotdev/slop-bench, https://socketindex.com/

**Impulse AI déclare des médailles dans dix des quinze compétitions difficiles de MLE-bench.** L'entreprise fait également état de dix-neuf médailles dans vingt-deux compétitions Lite. Elle n'a communiqué ni le modèle, ni le budget de calcul, ni le degré d'intervention humaine. Sa déclaration ne peut pas être considérée comme une nouvelle entrée officielle acceptée au classement, les soumissions étant closes depuis avril.

Source : https://www.impulselabs.ai/

## À lire

**Servir de grands modèles sur différents équipements implique des compromis distincts.** Des ingénieurs de NVIDIA et d'Inferact ont aligné les sorties avant (forward) sur des systèmes H200 et GB200, mais le temps par token de sortie a augmenté de 50,7–147,9 %. AMD et vLLM rapportent 63,1 millions de tokens par dollar pour une configuration séparant pré-remplissage et décodage, sur la base d'une hypothèse de 1,50 dollar par heure de GPU. Sur huit puces Ascend, une autre équipe rapporte un débit de sortie supérieur de 7,5 % en déplaçant des copies des experts très sollicités entre les étapes. Les études utilisent des modèles et des métriques différents.

Sources : https://vllm.ai/blog/2026-12-18-zero-mismatch-gb200-h200-deepseek-v41, https://vllm.ai/blog/2026-12-16-kimi-k31-pro-di-mi355x, https://vllm.ai/blog/2026-12-18-vllm-ascend-eplb

**Epoch estime que la part mondiale des importations de puces sans licence vers la Chine diminue.** Son estimation fondée sur les données douanières est passée de 8,83 % de l'offre mondiale au deuxième trimestre 2025 à 0,79 % au troisième trimestre 2026. Les données sur les importations physiques ne peuvent pas capter toutes les formes d'accès à distance. Tom's Hardware rapporte de nouvelles exigences de Nvidia imposant aux fournisseurs de cloud étrangers de suivre leurs locataires, à partir de conditions dont l'effet sur les livraisons reste incertain.

Sources : https://epoch.ai/data-insights/china-chip-smuggling-shrinking-share, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidias-new-rules-force-ai-clouds-to-track-who-really-rents-their-ai-gpus-move-targets-chinese-remote-access-risks-shipment-delays

**Deux analyses d'ingénierie distinguent la génération de travail de son achèvement.** Latent Space cite des données de LinearB selon lesquelles les pull requests générées par des agents attendaient 5,3 fois plus longtemps avant d'être prises en charge ; 32,7 % étaient fusionnées sous trente jours, contre 84,4 % pour les demandes humaines. Les tests matériels distincts de Sebastian Raschka montrent le coût du calcul supplémentaire : une, deux et trois passes dans un modèle en boucle ont décodé à 68,0, 48,6 et 37,8 tokens par seconde sur son DGX Spark.

Sources : https://latent.space/p/top-5-ai-dev-trends-2026/, https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4

**Maciej Cegłowski s'interroge sur ce que le travail écrit servait autrefois à prouver.** Rendant compte d'un sommet à Cornell, il soutient que les employeurs, les tribunaux et les universités traitaient un document comme la preuve que quelqu'un y avait consacré du temps. Produire ce document à faible coût place l'institution face à un problème de vérification. L'essai développe un argumentaire fondé sur l'observation.

Source : https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm

## Hacker News

**Les lecteurs ont débattu de la responsabilité des décisions de laboratoires et des mathématiques publiées.** NPR a rapporté des déclarations sous serment d'anciens employés de laboratoires dans le cadre d'une action en justice intentée par quatre procureurs généraux d'États américains. Dans une discussion distincte, le mathématicien Levent Alpöge a présenté ses excuses pour son comportement autour d'une démonstration assistée par Claude. Son récit du comportement interne du modèle est une affirmation personnelle, distincte d'une vérification indépendante des mathématiques.

Sources : https://news.ycombinator.com/item?id=50964854, https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety, https://news.ycombinator.com/item?id=50969969, https://www.businessinsider.com/levent-alpoge-anthropic-math-apology-2026-12, https://news.ycombinator.com/item?id=50964415

**Une recherche plus rapide peut déplacer le coût vers le stockage.** Google décrit un graphe de code dans Spanner qui permet à un agent de récupérer la structure sans relire sans cesse des fichiers entiers. Des lecteurs se sont interrogés sur la dépendance au service. Séparément, un article rapporte une prédiction du token suivant en 0,76 ms sur un seul cœur de processeur. Un intervenant note que la mémoire complète de récupération nécessite environ 18 Go ; la vitesse annoncée concerne cette configuration précise.

Sources : https://news.ycombinator.com/item?id=50967147, https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner, https://news.ycombinator.com/item?id=50958326, https://arxiv.org/abs/2612.28930

## YouTube

**Trois entretiens examinent ce qui se passe lorsqu'un agent doit choisir.** Stefania Druga aborde la charge que représente la supervision de sessions de programmation en parallèle. Sebastian Risi décrit comment la sélection visuelle converge vers des champignons dans Picbreeder. Chris Watkins illustre comment exiger une réponse par oui ou non avant toute explication peut inciter un modèle à défendre une première intuition. Il s'agit de démonstrations et d'arguments présentés en entretien.

Sources : https://www.youtube.com/watch?v=vMZJuiriKIc, https://www.youtube.com/watch?v=xXnf5WLL0Ws, https://www.youtube.com/watch?v=reY8fqEvozE

**Deux tables rondes se projettent dans les entreprises d'agents.** The Cognitive Revolution réunit des praticiens travaillant sur les agents personnels, la voix et la production logicielle. Onze investisseurs d'a16z discutent de leurs attentes pour 2027 concernant l'ingénierie matérielle, la science et les coûts. Ce dernier échange relève de prévisions d'investisseurs.

Sources : https://www.youtube.com/watch?v=WaVCW8NSxIY, https://www.youtube.com/watch?v=GYrXuzZLoP4

**La régulation s'est invitée dans des émissions de fin d'année en anglais et en slovaque.** Un débat de l'Institute of Art and Ideas examine comment les États peuvent exercer leur pouvoir sur les entreprises technologiques. Hard Fork revient sur les auditions de Nvidia, et le Center for Humane Technology répond aux questions des auditeurs. Dans l'épisode Klik 418 de SME, Ondrej Podstupka et Martin Hodás évoquent les freins proposés au développement de l'IA à partir de 1 min 35 et l'utilisation de l'ordinateur à partir de 19 min 18.

Sources : https://www.youtube.com/watch?v=VG5RQtS3jug, https://www.youtube.com/watch?v=uBNdA_R--KA, https://www.youtube.com/watch?v=GZVwc8Tfa5k, https://www.youtube.com/watch?v=DH01NTO_fLU

**Un reportage au Nigeria suit le dépistage de la tuberculose assisté par IA.** La journaliste du New York Times Stephanie Nolen examine si ces outils peuvent aider les agents de santé à dépister davantage de personnes. La description de la vidéo n'indique ni la précision diagnostique ni la couverture de la population, ce qui laisse ouverte l'ampleur d'un éventuel bénéfice.

Source : https://www.youtube.com/watch?v=MjXVaKuBuKk

## En bref

**Les pénuries de matériel et les plans de production se reflètent dans différents tarifs.** Tom's Hardware rapporte une estimation de 8 milliards de dollars pour l'usine de recherche de Tesla ainsi que des ordinateurs de bureau japonais Unitcom livrés avec une barrette de 16 Go de DDR4 reconditionnée. Les prix de ces PC vont d'environ 1 112 à 1 390 dollars selon la carte graphique. Le chiffre de l'usine est une estimation, tandis que les prix des PC se rapportent à des configurations précises.

Sources : https://www.tomshardware.com/tech-industry/semiconductors/teslas-r-and-d-terafab-chip-fab-cost-jumps-167-percent-to-usd8-billion-in-under-eight-months-massive-2-million-square-foot-fab-is-larger-than-americas-largest-chip-research-complex, https://www.tomshardware.com/pc-components/ram/memory-shortage-pushes-brand-new-gaming-pcs-to-ship-with-used-ram-unitcom-pairs-a-single-refurbished-16gb-ddr4-stick-with-ryzen-chip-starting-at-usd1-112
