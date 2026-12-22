+++
title = "Synthèse IA du 12 décembre 2026"
slug = "synthese-ia-du-12-decembre-2026"
description = "Au Texas, deux tiers des centres de données qui demandent un raccordement électrique ont déclaré n’avoir aucun client. OpenAI a lancé GPT-6.3 Astra et Google a fixé un nouveau tarif pour la mise en cache des prompts de Gemini 4."
tags = ["business", "models", "agents", "research"]
date = 2026-12-12T04:06:48+01:00
draft = false
+++

## À la une

**Au Texas, 286 des 429 centres de données qui demandent un raccordement au réseau électrique ont déclaré n’avoir aucun client.**

ERCOT, le gestionnaire du réseau électrique texan, a demandé aux promoteurs quelle part de la capacité de calcul prévue avait déjà trouvé preneur. Les 286 installations qui ont déclaré n’avoir aucun client représentaient 61 % de la puissance électrique demandée par l’ensemble du groupe. Parmi les autres, 104 ont déclaré avoir trouvé des clients pour la totalité de leur capacité et 39 pour une partie.

Pour les responsables de la planification du réseau, une demande de raccordement et un engagement à acheter les services de calcul du site répondent à deux questions différentes. ERCOT s’est fondé sur les déclarations des promoteurs. Un audit distinct a donné le feu vert à 344 projets sans interroger les membres du groupe déjà étudié sur leur clientèle. Les deux rapports éclairent sous des angles différents la part de la demande annoncée qui se concrétisera.

Sources : https://www.ercot.com/files/docs/2026/12/10/ERCOT-Data-Center-State-and-Community-Impact-Report-2026-.pdf, https://www.ercot.com/files/docs/2026/12/10/Batch_Zero_Verification_and_Audit_Report_2026-12-10-.pdf

**OpenAI triple le volume d’utilisation d’Astra inclus dans les abonnements et maintient les tarifs de base de l’API.**

GPT-6.3 Astra est disponible dans ChatGPT, Codex et l’API depuis le 11 décembre. Les abonnés Plus, Pro et Business bénéficient d’un volume d’utilisation trois fois supérieur à celui du modèle précédent. Les tarifs standard de l’API démarrent à 8 dollars par million de tokens en entrée, 0,40 dollar pour les entrées en cache et 40 dollars en sortie. Selon OpenAI, le traitement des requêtes est 25 % plus rapide.

Sur l’Artificial Analysis Intelligence Index, Astra a obtenu 64 points au niveau de raisonnement maximal, un point de moins que Claude Fable 5.2. La société spécialisée dans les bancs d’essai (benchmarks) a mesuré un coût de 6,13 dollars par tâche, contre 26,54 dollars pour Claude. Les entrées en cache représentaient 4,28 dollars de la facture d’Astra. La société a aussi relevé davantage d’hallucinations dans son test de connaissances. OpenAI a maintenu son évaluation du risque en cybersécurité au niveau « Critical » et signalé que le modèle avait davantage tendance à sortir du cadre des actions demandées par l’utilisateur.

Sources : https://openai.com/index/introducing-gpt-6-3-astra/, https://deploymentsafety.openai.com/gpt-6-3-astra, https://developers.openai.com/api/docs/changelog, https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence, https://openai.com/index/introducing-gpt-6-3-astra, https://news.ycombinator.com/item?id=50857431, https://news.ycombinator.com/item?id=50859326, https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/, https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/

**Google majore de 25 % le tarif des écritures dans le cache de Gemini 4.**

À compter du 12 janvier 2027, l’écriture de tokens dans le cache des prompts de Gemini 4 coûtera 1,25 fois le tarif de base des entrées pour le niveau de service choisi. En contrepartie, Google conservera par défaut les données pendant au moins cinq minutes. La lecture d’un token en cache coûte 5 % du tarif de base. Google permet de renoncer à cette option.

La facture dépendra des relectures des mêmes données par l’application. Un prompt système récurrent peut bénéficier du tarif réduit à la lecture lors des requêtes suivantes. Un prompt mis en cache une seule fois et jamais réutilisé entraîne un surcoût sans donner lieu à cette économie. Sur Hacker News, un internaute a calculé que sa facture aurait augmenté de 9 % au vu de son trafic passé. Cette estimation ne vaut que pour cette charge de travail.

Sources : https://aistudio.google.com/docs/changelog, https://news.ycombinator.com/item?id=50858149

**Thinking Machines publie les poids du modèle de base Inkling 2 Mini.**

Cette version du modèle, sous licence Apache 2.0, accepte des images et du texte en entrée et produit du texte. Elle compte environ 26,4 milliards de paramètres, dont 5,4 milliards sont actifs par token. Les chercheurs peuvent s’appuyer sur ce stade du modèle pour étudier les effets des entraînements ultérieurs ou affiner leur propre version.

L’architecture invite à nuancer la lecture du nombre de paramètres. Douze des 24 couches s’exécutent trois fois, si bien que chaque token subit 48 traitements successifs. Le fichier à télécharger, d’environ 20 Go, combine plusieurs niveaux de précision numérique. La fiche du modèle recommande au moins 32 Go de mémoire vidéo et ne donne aucun résultat de benchmark pour la version de base.

Source : https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base

**Trio annonce 128 appels en direct au sein d’un processus et 64 via son serveur.**

Un modèle vocal doit livrer chaque fragment audio avant le moment prévu pour sa lecture. Trio planifie conjointement les étapes de toutes les conversations en cours et répartit entre elles la mémoire du GPU. Sur un seul H100, les développeurs ont mesuré une latence médiane de 46 millisecondes pour 128 appels simultanés en duplex intégral. Aucune trame n’est arrivée en retard lors de cet essai.

Le passage par le serveur en conditions réelles a son importance. Sur la même carte, l’équipe indique avoir géré via son serveur 64 appels avec une latence d’environ 43 millisecondes, ou une cinquantaine d’appels sans contrainte de durée. Une comparaison distincte sur H200 fixait l’échéance à 150 millisecondes. Ces mesures proviennent de la version expérimentale présentée par les développeurs.

Source : https://github.com/triody-ai/trio

**Quatre agents ont progressé même quand ils disposaient tous des mêmes indices.**

Ben Burtenshaw et Kashif Rasul ont comparé des équipes qui se partageaient un budget de génération de 64 ou 128 tokens par question. Elles pouvaient soumettre quatre réponses indépendantes à un vote ou laisser d’abord les agents écrire sur un tableau commun. Les chercheurs ont utilisé un seul modèle Qwen3-4B quantifié et 60 questions réservées au test, à budget total de tokens constant.

Lorsque les indices étaient répartis entre les agents, le tableau leur a permis de résoudre dix questions de plus que le vote seul. Même avec des indices identiques, le groupe disposant du tableau a résolu 29 questions, contre 18 pour le vote. Une fois le tableau masqué, le score est tombé à 17. Ce petit benchmark permet d’isoler un bénéfice. Reste à savoir si le gain serait aussi important avec un modèle plus grand ou une autre tâche.

Source : https://huggingface.co/blog/training-swarms-part-2

## Nouveaux modèles et sorties

**Dexter-1 guide le pointeur de la souris à partir d’une capture vidéo de l’écran.**

Le modèle de Steelman Labs compte 800 millions de paramètres et prédit une cible et un geste toutes les 133 millisecondes environ. Pour ses évaluations, le développeur l’a associé à un planificateur plus grand. Les scores portent donc sur le système complet.

Source : https://huggingface.co/SteelmanLabs/Dexter-1-0.8B

**Cohere et Kakao publient de petits modèles destinés à des tâches différentes.**

Le modèle de Cohere, doté de 400 millions de paramètres, propose sept tokens à la fois à North Mini Code. Sa fiche ne chiffre aucun gain de vitesse. Le modèle de Kakao accepte la parole, les images et le texte et assure la traduction en continu entre le coréen et l’anglais. Son composant linguistique compte 1,29 milliard de paramètres.

Sources : https://huggingface.co/CohereLabs/North-Mini-Code-1.0-dspark, https://huggingface.co/kakaocorp/kanana-2-o-1.3b

**ACE Music mise sur la génération locale de musique en stéréo.**

La fiche du modèle décrit des morceaux pouvant durer dix minutes à 48 kHz, avec des voix chantées en 30 langues. Elle préconise environ 13 Go d’espace disque et au moins 8 Go de mémoire GPU. Le développeur annonce un délai de 4,4 secondes avant les premiers sons sur une RTX 5090.

Source : https://huggingface.co/ACE-Music/ACE-Music-V1-Flash

**Claude Code protège son installation et Codex change de modèle par défaut.**

Dans le bac à sable de macOS et de Linux, Claude Code 2.1.346 place son propre programme en lecture seule. Les projets qui mettent ce paquet à jour doivent le faire hors du bac à sable. Codex 0.177.3 adopte GPT-6.3 Astra comme modèle par défaut dans son catalogue intégré.

Sources : https://github.com/anthropics/claude-code/releases, https://github.com/openai/codex/releases

## Recherche

**Des expériences de distillation étudient ce que les modèles élèves apprennent des sorties d’autres modèles.**

Selon une prépublication, un raisonnement plus court après autodistillation peut s’accompagner d’une perte de précision pour certaines tâches. Dans une étude distincte sur Qwen3.5-9B, 97 % des exemples d’entraînement régénérés contenaient du Markdown, contre aucun des originaux. Difficile dès lors d’attribuer les progrès à de meilleures capacités. Une petite expérience publiée sur LessWrong examine si des règles écrites se transmettent du modèle enseignant au modèle élève.

Sources : https://arxiv.org/abs/2612.17319, https://arxiv.org/abs/2612.10488, https://www.lesswrong.com/posts/FxBqLa9b3Kq2N5zM6/can-models-align-themselves

**Deux articles étudient la facilité avec laquelle on peut induire un évaluateur en erreur.**

Les auteurs de *D²* proposent de soumettre une démonstration à vérifier à des modèles moins performants pour voir ce qu’ils parviennent à reproduire. Selon *Probe Hygiene*, des choix d’évaluation différents peuvent conduire à des conclusions opposées à partir des mêmes activations internes. Les contrôles appariés de l’étude ont nettement réduit les performances obtenues grâce à des raccourcis introduits à dessein.

Sources : https://arxiv.org/abs/2612.15466, https://arxiv.org/abs/2612.16903

**Certains tests visuels peuvent récompenser un modèle qui néglige l’image.**

Dans six familles de modèles, les plus grands systèmes se sont davantage fiés à ce que le langage laissait présager dans deux des trois benchmarks contrefactuels. Dans une autre étude portant sur neuf tests vidéo, un prédicteur privé des images a atteint, en médiane, 79 % du meilleur score publié. Une autre équipe a constaté que les artefacts de compression pouvaient trahir une lecture à rebours.

Sources : https://arxiv.org/abs/2612.12852, https://arxiv.org/abs/2612.11940, https://arxiv.org/abs/2612.17284

**Les notes courtes aident davantage à retrouver les réponses qu’à les corriger.**

Sur 200 problèmes synthétiques, une note de 32 caractères a permis d’atteindre un taux de rappel de 98 %, mais le taux de révision est passé de 91 % à 57 % lorsqu’une prémisse changeait. Dans une comparaison contrôlée, conserver la règle avec les données d’entrée étiquetées a facilité les corrections. Une autre étude a montré que des réponses en cache subsistaient après le retrait de la source. Selon le composant chargé d’écrire en mémoire, elles persistaient dans 10 à 36 cas sur 43.

Sources : https://arxiv.org/abs/2612.16362, https://arxiv.org/abs/2612.12564

**Arrêter l’échantillonnage dès qu’une réponse se répète en réduit le coût.**

Sur 15 benchmarks et huit modèles, la méthode s’est arrêtée après 2,64 réponses en moyenne. Elle a reproduit 79,5 % du gain du vote majoritaire pour environ 4 % de son coût. Les économies sont maximales quand le modèle donne déjà des réponses cohérentes d’un essai à l’autre.

Source : https://arxiv.org/abs/2612.08857

**Des benchmarks de recherche évaluent la capacité d’un agent à mener une série d’expériences à son terme.**

Mini-Frontier-Lab enchaîne 29 tâches sur un système doté de huit GPU, de sorte qu’une erreur peut se répercuter sur la suite du travail. Dans OpticsLab, les procédures des experts ont permis de résoudre 92–100 % des tâches simulées. Avec un étalonnage strict, le meilleur des 18 modèles en a réussi environ la moitié. Une seule mesure réelle a servi à étalonner le simulateur.

Sources : https://arxiv.org/abs/2612.17333, https://arxiv.org/abs/2612.13082

**Les logiciels qui entourent un modèle de programmation peuvent modifier la facture d’une session.**

D’après les développeurs de puq code, sur 504 sessions, les modifications apportées à leur logiciel ont réduit le coût d’une session de douze échanges de 51 % avec Claude Opus 5.5 et de 28 % avec un modèle plus petit. Certaines économies constatées sur des tâches isolées disparaissaient à l’échelle de sessions complètes. L’équipe a conçu à la fois l’agent et le benchmark comparatif.

Source : https://arxiv.org/abs/2612.11850

**Les agents gardent leurs anciennes habitudes quand la tâche évolue.**

Dans des jeux où les récompenses changeaient, un contexte périmé pouvait pénaliser même les plus performants des 20 modèles testés. Par ailleurs, une étude sur le jeu contre soi-même a constaté que la conservation des principes appris précédemment améliorait de 4,61 points le score d’un modèle Qwen. Les essais ne portaient que sur Qwen et Gemma.

Sources : https://arxiv.org/abs/2612.16519, https://arxiv.org/abs/2612.14114

**FM-Pochi-32B obtient 21 points sur 42 à six problèmes des Olympiades.**

Un expert a évalué les solutions du modèle aux Olympiades internationales de mathématiques 2026 et lui a attribué une note supérieure au seuil de 16 points requis pour le bronze. Les poids, les données et les points de contrôle de l’entraînement avaient été publiés avant le concours. Le résultat repose sur un seul correcteur et six problèmes.

Source : https://arxiv.org/abs/2612.17241

**Des chercheurs testent dans les deux sens les explications des activations des modèles.**

Une équipe a modifié la propension d’un petit modèle à refuser des requêtes en réinscrivant deux phrases dans une représentation interne. De son côté, Anthropic indique que la lecture de plusieurs couches a amélioré ses explications dans la plupart des épreuves d’une nouvelle série de tests sur Qwen3-8B. Le laboratoire précise que ces travaux sont en cours.

Sources : https://arxiv.org/abs/2612.08720, https://transformer-circuits.pub/2026/december-update/index.html

**Les évaluateurs abordent sous différents angles l’argumentation, les biais et l’incertitude.**

Pour 26 modèles sur 27, une mesure de pertinence distinguait mieux les arguments solides des arguments défaillants que la probabilité conditionnelle. RAIL a examiné comment des groupes d’agents modifiaient les biais du modèle sous-jacent. TrajECT a suivi l’évolution de l’incertitude pendant que de petits modèles produisaient leurs réponses à partir de six jeux de données de questions-réponses.

Sources : https://arxiv.org/abs/2612.12407, https://arxiv.org/abs/2612.10404, https://arxiv.org/abs/2612.16213

## Économie et travail

**Des salariés jugent souvent plus laborieux de vérifier le travail des agents que de le faire eux-mêmes.**

Dans une enquête d’EY auprès de 21 500 salariés de plus de 70 pays, 58 % ont signalé ce problème et 35 % ont indiqué que leur employeur avait revu les processus de travail. EY vend des services de conseil dans ce domaine. De son côté, Bryan Bonnet, ingénieur chez Google, s’appuie sur son expérience pour avancer une hypothèse sur la fatigue qu’occasionne le passage d’une tâche de supervision à l’autre.

Sources : https://www.theregister.com/ai-and-ml/2026/12/09/most-workers-say-babysitting-ai-agents-is-more-hassle-than-just-doing-the-job/5315621, https://research.google/pubs/why-agentic-coding-feels-more-draining-than-manual-coding/

**Chez Anthropic, le nombre de postes proposés en sciences de la vie est passé de quatre à 25.**

Epoch AI a recensé les offres entre mars et le 3 décembre. Les postes à pourvoir indiquent dans quels domaines une entreprise recrute. Ils ne permettent pas d’établir combien de personnes elle a embauchées.

Source : https://epoch.ai/data-insights/anthropic-life-sciences-hiring

**GitHub change le dénominateur de ses rapports d’utilisation de Copilot.**

Depuis le 10 décembre, chaque revue de code compte pour une session et les revues ne relèvent plus de l’activité des agents dans le cloud. Les requêtes sans identifiant de session exploitable sont exclues du décompte des sessions. Selon GitHub, la facturation et le nombre total de tokens restent inchangés. Le rapport glissant sur 28 jours combinera temporairement les deux méthodes.

Source : https://blog.github.com/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/

**Les ventes de serveurs ont presque doublé en valeur et progressé de 30,7 % en volume.**

Selon les chiffres d’IDC rapportés par The Register, le chiffre d’affaires du troisième trimestre a atteint 227,6 milliards de dollars, en hausse de 97,3 % sur un an. Les systèmes accélérés par GPU ont représenté 130,4 milliards de dollars. Le revenu moyen par serveur a augmenté d’environ 51 %. La hausse des volumes livrés ne suffit donc pas à expliquer le montant des ventes.

Source : https://www.theregister.com/systems/2026/12/11/server-industry-revenue-nearly-doubles-as-ai-sucks-the-life-out-of-everything-else/5316095

**Des cryptographes demandent aux laboratoires de rétablir l’accès aux modèles pour la recherche.**

Plus de 100 signataires estiment que les restrictions imposées aux modèles avancés freinent aussi les travaux universitaires à visée défensive. Leur déclaration demande à OpenAI et à Anthropic de réexaminer les conditions d’accès. Les chercheurs y exposent leurs arguments en faveur d’un changement.

Sources : https://www.theregister.com/ai-and-ml/2026/12/11/crypto-wizards-beg-openai-and-anthropic-for-access-to-latest-super-models/5316228, https://cryptography-letter.ai/

## Techniques de prompt

**OpenAI explique comment prolonger le raisonnement.** Le guide de GPT-6.3 Astra décrit un mode bêta capable de travailler jusqu’à 24 heures sur un problème. OpenAI fait état d’un gain sur son jeu interne de problèmes mathématiques difficiles, tandis qu’Artificial Analysis a constaté une hausse des coûts sur les tâches à durée limitée. Sources : https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra, https://developers.openai.com/api/docs/guides/persistent-reasoning

## Ce que les gens construisent

**Deux projets de modèles locaux modifient la façon dont les modèles représentent l’information.**

Pioupiou JEPA explore la prédiction de représentations avec un modèle d’environ deux milliards de paramètres. En Autriche, DASLab a publié des versions de Qwen4-35B-A3B à quantification non uniforme pour l’inférence locale.

Sources : https://huggingface.co/Ricuicui/pioupiou-jepa-1.8, https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

**Trois projets s’attaquent à l’interface des agents de programmation.**

OpenCola cherche à préserver la réactivité des modèles locaux les plus lents, Charm a publié la version 1.0 de Crush, son agent pour terminal, et Verre réunit 22 agents dans une fenêtre sur le bureau. Le développeur de Verre annonce une consommation de mémoire d’environ 40 Mo au repos.

Sources : https://github.com/francescobianco/opencola, https://github.com/charmbracelet/crush/releases/tag/v1.0.0, https://github.com/EveningStudy/verre

**Open WebUI et ComfyUI ajoutent des fonctions pour les équipes et le traitement d’images.**

Open WebUI 0.14.0 permet aux équipes de partager des dossiers, des modèles et des bases de connaissances. ComfyUI 0.48.0 intègre Ideogram 4.6 et un nœud d’attention parcimonieuse pour NVIDIA et AMD. Les notes de version ne chiffrent pas l’effet de cette modification sur la vitesse.

Sources : https://github.com/open-webui/open-webui/releases/tag/v0.14.0, https://github.com/comfyanonymous/ComfyUI/releases/tag/v0.48.0

**Deux systèmes de mémoire conservent des éléments de preuve de nature différente.**

AmpUp Memory tire des conseils des exécutions réussies d’un agent et lui restitue une compétence pertinente avant une exécution ultérieure. Dans un graphe de connaissances en Markdown dont Git suit les versions, Engram conserve séparément les documents d’origine et les affirmations examinées.

Sources : https://github.com/A79-ai/ampup-memory, https://github.com/kasimlohar/engram

**Pandra regroupe les instructions des agents avec leurs dépendances.** Un seul fichier de configuration définit l’agent, les outils et les points d’extension. Un fichier de verrouillage consigne les dépendances pour que le même projet puisse s’exécuter via un outil de programmation existant comme Claude Code ou Codex. Source : https://github.com/pandra-io/pandra/

**Les agents vocaux reconnaissaient mieux les émotions nommées à voix haute que celles exprimées par le ton.** Cekura rapporte un taux de reconnaissance de 100 % quand les interlocuteurs nommaient l’émotion et de 2 % quand seul le ton la traduisait. Le fournisseur a testé sept agents au cours de 280 appels en anglais américain avec 23 comédiens rémunérés. Il n’a publié ni les scores par modèle ni le degré d’accord entre évaluateurs. Source : https://news.ycombinator.com/item?id=50840628

**Sublock ajuste le comportement des modèles pendant l’inférence.** La boîte à outils modifie les activations internes sans toucher aux poids du modèle. Les auteurs annoncent jusqu’à 2 500 modifications simultanées dans un mode de correction des faits. Ce chiffre provient des propres essais du projet. Source : https://github.com/ramongougis/sublock

**Un benchmark Java isole le surcoût lié au framework.** En remplaçant l’API du modèle par un serveur piloté par script, Helios annonce 107 434 sessions par minute pour son propre framework et 103 924 pour LangChain4j. Les tests de dix minutes comportaient 50 sessions simultanées et excluaient le temps d’inférence du modèle. Source : https://github.com/standardapplied/helios-benchmark

## À lire

**Des chercheurs repèrent les couches où se décide la réponse à une question factuelle.** Fields Institute AI Safety a testé des interventions sur l’attention dans douze modèles à poids ouverts comptant 32 à 94 couches. Les expériences s’appuient sur des prompts demandant de compléter des énoncés factuels pour déterminer à quel moment le sujet de la question commence à influer sur la réponse finale. Source : https://www.lesswrong.com/posts/jorjAyedpfN4fgBLM/decision-layers-in-llms

**Nathan Lambert conseille les débutants en apprentissage automatique.** Dans la version écrite de son intervention lors d’un atelier à NeurIPS, Lambert préconise de publier des travaux que d’autres peuvent examiner. Il explique aussi pourquoi les conseils de carrière d’un chercheur confirmé peuvent mieux convenir à celui qui les donne qu’à un débutant. Source : https://www.interconnects.ai/p/advice-for-new-people-in-ml

**Un podcast examine le coût de l’attention dans la génération vidéo.** Sur TWIML, Mohsen Ghafoorian, chercheur chez Qualcomm, attribue plus de 86 % des calculs de Wan 14B à l’auto-attention. Il explique comment son équipe combine plusieurs méthodes d’attention et réduit la taille d’un modèle pour le faire fonctionner sur du matériel plus modeste. Source : https://twimlai.com/podcast/twimlai/hidden-attention-tax-ai-video-generation

## Hacker News

**Les lecteurs débattent des effets qu’aurait le projet de loi TRACE Act sur les modèles ouverts.**

Selon un intervenant, les obligations d’enregistrement pourraient s’étendre aux plateformes qui distribuent certains modèles et leurs dérivés. Les lecteurs divergent sur l’application de ces dispositions. Une archive anonyme a aussi suscité des questions sur sa provenance. La portée du projet de loi reste sujette à interprétation juridique.

Sources : https://news.ycombinator.com/item?id=50852005, https://news.ycombinator.com/item?id=50847856, https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants, https://news.ycombinator.com/item?id=50850418, https://openface.co/

**Un linguiste examine le langage attribué au raisonnement interne de Claude.** L’auteur a repéré des mots ressemblant à ceux de langues existantes et proposé une traduction dans la discussion. Le seul fait de pouvoir déchiffrer un passage ne suffit pas à établir pourquoi un modèle l’a produit. Source : https://news.ycombinator.com/item?id=50847550

**Un témoignage de refus concernant Kindle relance le débat sur le contrôle laissé aux utilisateurs.** Un internaute a indiqué que Claude Code avait interrompu une tâche portant sur des livres achetés. Les témoignages sur des demandes similaires se contredisent. La discussion rassemble des anecdotes qui ne permettent pas d’évaluer systématiquement les refus. Source : https://news.ycombinator.com/item?id=50855390

**Les développeurs discutent de la prise en charge du coût des agents de programmation.**

Le service Radius d’Earendil a suscité des questions sur la façon dont les créateurs de Pi financent leur travail. Dans une autre discussion, des utilisateurs ont expliqué qu’ils faisaient passer les agents par les comptes de leur employeur pour regrouper les données et les dépenses de l’entreprise sous un même contrat.

Sources : https://news.ycombinator.com/item?id=50853931, https://news.ycombinator.com/item?id=50856699, https://earendil.com/posts/radius/, https://github.com/charmbracelet/crush/releases/tag/v1.0.0, https://news.ycombinator.com/item?id=50848919

**Des lecteurs s’interrogent sur la comparaison qui sous-tend les chiffres d’assurance de Waymo.** Selon les chiffres de Swiss Re cités dans la discussion, les demandes d’indemnisation étaient inférieures de 93,7 % pour les dommages matériels et de 95,2 % pour les dommages corporels à celles enregistrées pour les conducteurs humains dans les mêmes zones postales. Des lecteurs ont demandé dans quelle mesure le critère géographique tenait compte des différences de parcours et de conditions de circulation. Sources : https://news.ycombinator.com/item?id=50857341, https://www.swissre.com/reinsurance/insights/waymo-safety.html

## YouTube

**Le cours CS230 de Stanford suit l’intégration d’un modèle dans un produit opérationnel.** Dans la huitième séance, Kian Katanforoosh aborde les chaînes de prompts, la recherche d’information et les agents. Le descriptif publié explique à quels endroits un ingénieur peut évaluer séparément les étapes d’un système. Source : https://www.youtube.com/watch?v=4nqAwz7TXtE

**Deux entretiens examinent ce qui manque encore aux entreprises d’IA.**

Sur a16z, Nicole Fitzgerald, dirigeante de Tacit Labs, estime que le travail scientifique exige de mieux documenter les expériences. Benedict Evans et Steven Sinofsky discutent de l’écart entre usage occasionnel et usage fréquent de l’IA. Les deux entretiens présentent les analyses des intervenants.

Sources : https://www.youtube.com/watch?v=MlasZDbo5YQ, https://www.youtube.com/watch?v=RN0RgOeBXNE

**Bloomberg et The Economist se penchent sur les puces et la question des responsabilités.**

Bloomberg Originals traite des efforts de la Chine pour développer des puces avancées malgré les restrictions à l’exportation. The Economist demande à Brian Schimpf, dirigeant d’Anduril, qui porte la responsabilité des décisions impliquant des armes autonomes.

Sources : https://www.youtube.com/watch?v=rXipBpQDQBM, https://www.youtube.com/watch?v=SWKQIBD2AQc

**Des émissions en allemand examinent les risques de l’IA et la dictée en local.**

Le documentaire d’ARTE compare les points de vue de Geoffrey Hinton, Yoshua Bengio et Yann LeCun. L’émission c’t 3003 de Heise teste des outils de dictée en local, dont Handy et OpenWhispr. Ces résumés s’appuient sur les descriptifs des émissions.

Sources : https://www.youtube.com/watch?v=v5h4Jp_IzbQ, https://www.youtube.com/watch?v=Nh_Onwb4ONk

**Des émissions tchèques et slovaques s’intéressent aux usages de l’IA.**

Dans AI v kostce, Tom Krcha présente un espace de travail visuel pour les agents. Sur Aktuality.sk, le vulgarisateur scientifique Samo Kováčik aborde la surcharge d’information et la manière dont chacun décide à quelles affirmations se fier.

Sources : https://www.youtube.com/watch?v=ntJKNIPlPhE, https://www.youtube.com/watch?v=M9keLpz0NNw

## En bref

**Mozilla signale 146 bogues dans Firefox en trois semaines environ.**

Le projet a recensé 17 problèmes de gravité élevée lors d’un examen assisté par IA. Des ingénieurs ont vérifié les résultats et un second ingénieur a examiné les correctifs avant leur intégration. Mozilla et son fournisseur de modèles communiquent ces résultats.

Source : https://openai.com/business/customer-stories/mozilla-firefox-security

**GitHub réévalue l’ampleur de l’intrusion de mai.** Selon GitHub, l’incident a touché environ 4 300 dépôts internes ainsi qu’une clé servant à signer les mises à jour d’Enterprise Server. GitHub a remplacé la clé le 26 mai. Les données copiées comprenaient les coordonnées de certains clients. GitHub affirme que les dépôts hébergés dans les organisations clientes ont été épargnés. Source : https://blog.github.com/security/update-on-the-may-2026-github-security-incident/

**Les autorités européennes se penchent sur la correction des logiciels et la mise à jour des dispositifs médicaux.**

La Commission européenne a annoncé un concours doté de 15 millions d’euros pour corriger les vulnérabilités à l’aide de l’IA. Au Royaume-Uni, la MHRA a ouvert une consultation sur un projet qui permettrait aux fabricants de dispositifs médicaux de convenir dès la certification d’un éventail de futures modifications logicielles. Ces orientations sont encore à l’état de projet.

Sources : https://digital-strategy.ec.europa.eu/en/news/commission-launches-challenge-ai-powered-cybersecurity, https://www.gov.uk/government/news/mhra-seeks-views-on-software-and-ai-medical-devices-improvements

**L’IEEE approuve la norme Ethernet à 1,6 térabit par seconde.** Huit voies transportent chacune 200 gigabits par seconde. Plusieurs fournisseurs proposent déjà des composants compatibles. L’approbation ne permet à elle seule de mesurer ni le déploiement ni l’interopérabilité. Source : https://www.theregister.com/networks/2026/12/11/newly-approved-p8023dj-standard-spins-ethernet-to-16-terabits-per-second/5316002

**En Arizona, un centre de données obtient son autorisation sans condition supplémentaire.** Selon 404 Media, les élus du comté de Cochise n’ont pas pu ajouter les conditions proposées à l’issue d’une réunion de neuf heures, dont environ quatre consacrées aux interventions du public. L’article apporte des précisions sur l’autorisation évoquée le 11 décembre. Source : https://www.404media.co/arizona-county-approved-elon-musks-50-billion-data-center-after-9-hour-meeting/

## À surveiller

Les nouvelles conditions de Google pour le cache de Gemini 4 entrent en vigueur le 12 janvier 2027.
