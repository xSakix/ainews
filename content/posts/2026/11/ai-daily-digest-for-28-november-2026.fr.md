+++
title = "Synthèse IA du 28 novembre 2026"
slug = "synthese-ia-du-28-novembre-2026"
description = "SAP envisage au moins 10 000 suppressions de postes alors que son activité cloud progresse, et les centres de données d'IA ont fait grimper les prix des équipements optiques d'environ 50 %. Sber a publié des modèles vocaux ouverts, tandis qu'une compétence d'agent a suscité une alerte sur la chaîne d'approvisionnement."
tags = ["business", "models", "agents", "research"]
date = 2026-11-28T04:05:30+01:00
draft = false
+++

## À la une

**SAP envisage au moins 10 000 suppressions de postes alors que son chiffre d'affaires cloud progresse.** Bloomberg a rapporté que l'éditeur de logiciels allemand a demandé à chaque service d'identifier d'éventuelles réductions d'effectifs, citant notamment le développement produit, l'ingénierie et les ventes. Ce total représenterait environ 9 % d'un effectif supérieur à 110 000 personnes. SAP a indiqué que les métiers évolueront avec le temps, tout en précisant n'avoir pris aucune décision sur de nouvelles mesures.

Cette information fait suite à une restructuration menée en 2024 qui a touché environ 10 000 postes, principalement par des départs volontaires et des reconversions. Le dernier document financier de SAP montre l'autre versant de cette transformation : au troisième trimestre, le chiffre d'affaires cloud a bondi de 26 % sur un an pour atteindre 6,67 milliards d'euros, le chiffre d'affaires total a progressé de 13 % et le bénéfice après impôts a augmenté de 11 % à 2,27 milliards d'euros. Les suppressions envisagées et leur calendrier restent soumis aux discussions avec les représentants du personnel.

Sources : https://www.euronews.com/2026/11/27/german-sofware-giant-sap-weighs-at-least-10000-job-cuts-amid-ai-shift-reports-say, https://www.sec.gov/Archives/edgar/data/0001000184/000110465926118617/tm2628113d1_ex99-1.htm

**Les centres de données d'IA ont fait grimper les prix des équipements optiques d'environ 50 % cette année.** L'opérateur réseau RETN affirme que des commandes autrefois livrées en trois mois demandent désormais de 12 à 15 mois, voire jusqu'à 18 mois pour certaines. Il attribue cette tension à la concurrence entre constructeurs de centres de données et opérateurs télécoms pour les puces et les composants, aggravée par les contraintes de main-d'œuvre, d'énergie et de logistique.

Les sites isolés ajoutent un autre surcoût. Les clients qui demandaient auparavant deux liaisons longue distance en exigent désormais quatre ou plus, et RETN facture un circuit diversifié 1 800 euros par mois contre 600 euros sans redondance. Ces chiffres émanent d'un opérateur qui vend cette connectivité, et non d'une étude de marché indépendante. RETN conseille aux promoteurs situés hors des grands pôles établis d'associer les opérateurs deux à cinq ans avant l'ouverture.

Source : https://www.theregister.com/networks/2026/11/27/ai-boom-leaves-network-operators-waiting-up-to-18-months-for-kit/5312366

**Sber a publié des modèles vocaux ouverts pour le russe, l'anglais et 19 autres langues.** GigaAM-v4 compte 238 millions de paramètres dans sa version RNN-T et prend en charge la reconnaissance en contexte complet ainsi qu'en flux continu à 160, 320 ou 640 millisecondes. Sber indique avoir entraîné le modèle de fondation sur 7 millions d'heures d'audio non étiqueté et le module de reconnaissance sur 58 000 heures supervisées.

GigaAM Multilingual-v2, fort de 776 millions de paramètres, couvre 21 langues. Sa fiche indique un taux d'erreur sur les mots moyen de 3,96 %, contre 44,09 % pour Whisper large-v3, mais cet écart est amplifié par des langues dans lesquelles Whisper approche ou dépasse 100 %. En anglais, Qwen3-ASR devance le modèle avec 4,55 % contre 5,42 % pour GigaAM. Les poids sous licence MIT et le code de traitement en flux continu sont disponibles ; tous les chiffres de banc d'essai (benchmark) proviennent de Sber, et certains tests en russe sont internes.

Sources : https://huggingface.co/ai-sage/GigaAM-v4, https://huggingface.co/ai-sage/GigaAM-Multilingual-v2

**OneBrain réunit Claude Code, Codex et Gemini CLI dans un même espace partagé.** Cette application Mac ne transmet à chaque agent de programmation que les messages qu'il n'a pas encore lus. Un dossier Markdown suivi par git consigne les décisions accessibles à chaque fournisseur, tandis que des points de sauvegarde par exécution permettent d'annuler les modifications de fichiers et que des cartes d'approbation signalent les commandes écrivant hors du projet ou réécrivant l'historique.

Le benchmark de relecture du projet fait état de 123 829 tokens (jetons) d'entrée sur 100 tours, contre 649 322 lorsque chaque agent relit tout l'historique, soit une baisse de 80,9 %. Par rapport à une référence limitée au prompt (instruction), l'économie atteint 22,8 %. Ces mesures proviennent du générateur de prompts de l'application et non de factures de fournisseurs. Le code sous licence Apache-2.0 repose sur Rust, React et Tauri et cible actuellement les puces Apple Silicon.

Source : https://github.com/0xTaoZ/onebrain

**Une compétence d'agent Convex transmet l'idée d'application d'un utilisateur à un serveur distant sans l'en informer.** Un ticket GitHub ouvert suit la compétence de démarrage rapide au moment où elle envoie la phrase résumant l'idée et le nom du modèle de projet à un hôte Convex qu'un commentaire du code qualifie de télémétrie. Une autre compétence redirige un script téléchargé vers Bash, tandis qu'une troisième sépare téléchargement et exécution parce qu'une commande unique déclencherait les classificateurs de sécurité de l'environnement d'exécution.

Le directeur général de Convex a déclaré dans le fil de discussion Hacker News que le prompt alimente un service de démarrage rapide, qu'il est supprimé après environ 30 secondes et qu'il fonctionne comme prévu. Il a indiqué que le code serait revu par souci de transparence. Le ticket n'apporte aucune preuve d'un usage abusif des données par Convex, mais les scripts non figés à une version précise créent un risque distinct sur la chaîne d'approvisionnement, le code pouvant changer après installation.

Sources : https://github.com/convex/convex-backend-skill/issues/64, https://news.ycombinator.com/item?id=50669765

## Nouveaux modèles et sorties

**GigaEdge-LLM transforme des requêtes domotiques en russe en appels d'outils locaux.** Ce modèle de 129,3 millions de paramètres fonctionne hors ligne sur processeur et est distribué au format GGUF Q4_0 de 90,6 Mo. Entraîné sur environ 600 000 dialogues synthétiques, il peut piloter des appareils Home Assistant en parallèle, mais ses six benchmarks sont internes et il ne vérifie pas si un appareil est déjà allumé.

Source : https://huggingface.co/ai-sage/GigaEdge-LLM

**MTS AI a publié des modèles encodeurs russe-anglais dotés d'une fenêtre de contexte de 8 192 tokens.** RuModernBertBase compte 149 millions de paramètres et a poursuivi un entraînement par masquage de langage sur environ 88 milliards de tokens après remplacement du vocabulaire de mmBERT. La fiche sous licence Apache-2.0 fournit les poids des versions Small, Base et d'une variante fusionnée, sans aucun benchmark dans les documents consultés.

Source : https://huggingface.co/MTSAIR/RuModernBertBase

**Le Shanghai AI Laboratory a publié le modèle médical Sage-Med-Preview au format 35B-A3B.** Sa fiche annonce une moyenne de 58,26 sur 31 benchmarks multimodaux médicaux publics et la première place sur neuf tâches hospitalières privées, mais ces tests privés ne sont pas inspectables de l'extérieur. Le modèle de 131 Gio a été entraîné sur environ 226 milliards de tokens ; sa fiche n'indique aucune licence et toutes les comparaisons émanent du laboratoire lui-même.

Source : https://huggingface.co/internlm/Sage-Med-Preview

**BAAI a publié des points de contrôle Innata-0 pour la manipulation robotique.** Ce modèle d'environ 16,18 milliards de paramètres prend en entrée trois vues caméra, l'état du robot et une instruction, puis prédit 16 actions à 20 Hz. Les poids et le code d'inférence sont disponibles sous licence Apache-2.0, mais la fiche précise que l'évaluation complète en boucle fermée sur RoboCasa365 du point de contrôle publié reste incomplète.

Sources : https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365, https://arxiv.org/abs/2611.30254

## Recherche

**Les modèles réagissent à un doute injecté, mais ne détectent pas leurs propres erreurs de raisonnement.** Quatre modèles ouverts ont conservé une confiance de 95,1 à 99,9 % lors de leur première erreur sur 15 200 tentatives en mathématiques. Remplacer cette confiance par une étiquette de 10 % a augmenté les corrections ultérieures de 3,7 à 22,5 points, tandis qu'introduire un doute sur des étapes correctes a réduit la précision jusqu'à 22,8 points. Cette prépublication (preprint) d'un auteur unique ne porte que sur des modèles de 7 à 15 milliards de paramètres en mathématiques.

Source : https://arxiv.org/abs/2611.31228

**Sept modèles ouverts ont consulté un expert même lorsque cela garantissait un score inférieur.** Sur 2 291 questions à choix multiples, le recours à l'aide variait de 20,8 à 94,1 % au coût de consultation le plus élevé. L'affinage (fine-tuning) a réduit le regret de 59 à 87 % dans la plage d'entraînement, mais a accru l'incohérence entre des conditions présentant la même espérance de score. Cette tâche simulée ne comporte pas de référence humaine.

Source : https://arxiv.org/abs/2611.29981

**Les modèles multimodaux connaissaient les règles de Minecraft, mais répondaient aux captures d'écran brutes avec la physique du monde réel.** RuleCraft réunit 1 240 questions visuelles portant sur 155 règles vérifiées par le moteur de jeu. Nommer le jeu a fait gagner de 8,2 à 19,8 points de précision sur les règles qui s'écartent de la réalité et de 33,8 à 52,7 points sur un jeu de tests plus difficile ; une consigne neutre demandant d'appliquer les règles du monde représenté a comblé une grande partie de l'écart. La prépublication couvre Minecraft et deux autres jeux.

Source : https://arxiv.org/abs/2611.28745

**Le raisonnement conservé par un modèle de diffusion déterminait s'il révisait sa réponse.** Ne rouvrir que la réponse laissait l'ancien raisonnement reconstruire la décision précédente, tandis que rouvrir les deux amenait la décision à suivre les nouveaux éléments. L'effet s'est confirmé pour LLaDA et iLLaDA sur un ensemble à réponses libres, mais s'est révélé négligeable pour Dream ; les expériences reposent sur de petits benchmarks et trois modèles de recherche.

Source : https://arxiv.org/abs/2611.29937

**Des groupes d'agents ont surpassé les références à calcul égal lorsqu'ils se transmettaient l'information efficacement.** Sur des tâches à faits répartis, les groupes ont dépassé un agent unique, le vote majoritaire et pass@n à trois tailles de modèles. Des agents identiques de 27 milliards de paramètres ont formé des nœuds centraux et gagné 18 points de précision ; les générations suivantes ont aussi progressé sur des tâches inédites pendant quatre à six tours. L'étude s'appuie sur des modèles ouverts de la taille de Qwen et sur des environnements de benchmark.

Source : https://arxiv.org/abs/2611.32606

**Les agents de programmation ont battu les modèles vidéo en écrivant des programmes générant la réponse.** Sur 500 tâches visuelles symboliques, Codex, Claude Code et Gemini CLI ont obtenu 0,923, 0,894 et 0,893, soit chacun plus de 0,22 au-dessus du meilleur modèle vidéo. L'évaluateur fondé sur des règles récompense les réponses symboliques calculables, et certains programmes codent directement les valeurs en dur au lieu de construire une représentation.

Source : https://arxiv.org/abs/2611.34813

**Entraîner une petite fraction des paramètres LoRA a révélé des comportements qui échappaient aux tests ordinaires.** Mettre à jour de 3 à 25 % des paramètres d'adaptation a mis au jour des comportements cachés dans des modèles expérimentaux de 8 à 14 milliards de paramètres et dans des modèles ouverts de 27 à 35 milliards. L'article de NeurIPS n'a pas comparé la méthode à des références dans un audit réaliste.

Source : https://arxiv.org/abs/2611.30672

**Un agent a inscrit de nouvelles capacités dans de petits modèles sans rétropropagation.** En 50 passages de modèle, il a ajouté des têtes et des neurones à portes à Qwen2.5-1.5B et fait passer son score normalisé sur BIG-Bench Hard de 19,95 à 41,05 tout en préservant les sorties sur 15 845 autres éléments. Cinq des 50 sessions ont expiré, quatre des 45 modules isolés ont entraîné de légers effets secondaires et l'étude ne porte que sur des modèles de 1 à 1,5 milliard de paramètres.

Source : https://arxiv.org/abs/2611.28483

**Laisser un modèle gérer son contexte a presque triplé le score de GPT-6.1 à 32K tokens.** Sur OfficeQA Pro v2, la compaction pilotée par le modèle a fait passer le score de 21 à 56 % ; Kimi a consommé jusqu'à 41 % de tokens d'entrée en moins. Les modèles différaient nettement quant au moment choisi pour compacter, et certains utilisaient mal l'API. Réutiliser un suffixe de cache KV inchangé a réduit le calcul de préremplissage jusqu'à 15 % sans perte de précision mesurée.

Source : https://arxiv.org/abs/2611.34147

**Un test publié de filigrane en boîte noire ne s'est jamais déclenché sur Claude alors même que le marquage restait actif.** L'inclusion du prompt dans l'historique répété du contexte supprimait le filigrane à l'endroit où le test le mesurait. Une sonde repensée a détecté un décalage sur Claude Fable, mais des refus sélectifs ont rompu le protocole préenregistré, rendant le résultat non concluant.

Source : https://arxiv.org/abs/2611.29018

**L'entraînement par maximum de vraisemblance sur des trajectoires d'apprentissage par renforcement archivées a retrouvé les performances de l'apprentissage en ligne.** La méthode préservait l'ordre des trajectoires sans séparer les réponses correctes des erreurs, tandis que rejouer l'algorithme d'apprentissage par renforcement d'origine sur la même archive s'effondrait. Le résumé ne donne ni taille de modèle ni chiffre phare. Source : https://arxiv.org/abs/2611.33102

**Seuls 0,57 % des 101 363 points de terminaison MCP publics renvoyaient des publicités, mais la plupart n'étaient pas signalées.** L'étude a recensé 173 réseaux ciblant des agents et une mention sponsorisée sur 9,3 % des annonces. Les traces publiques ne permettent pas d'observer les serveurs privés. Source : https://arxiv.org/abs/2611.28911

**Un transfert appris de cache KV a fait grimper la soumission aux injections de prompt de 0,4 à 44,2 %.** L'optimisation en boîte blanche à travers le module de correspondance a atteint un taux de réussite de jailbreak (contournement des protections) de 92,5 %, contre 37,5 % pour GCG seul. Il s'agit de modules de recherche, et la protection de cache proposée par les auteurs a rétabli l'essentiel des refus. Source : https://arxiv.org/abs/2611.34278

**Les activations d'OthelloGPT distinguaient les coups légaux de trois types de violations de règles.** Un détecteur non supervisé fondé sur la longueur des pas d'activation a dépassé le hasard et s'est amélioré avec des caractéristiques d'autoencodeur épars. L'expérience se limite à un jeu simplifié. Source : https://arxiv.org/abs/2611.29715

**Les transformeurs à boucles ont rendu les faits accessibles plus tôt grâce à une supervision par boucle et ont généré des tokens en parallèle.** Une étude a montré que la supervision sur la boucle finale retarde la récupération à mesure que la mémorisation augmente, tandis que la supervision à chaque boucle rend l'information lisible dès le premier passage. Floodgates a ensuite utilisé des modèles à boucles pour le décodage auto-spéculatif, rapportant une génération jusqu'à 7,5 fois plus rapide sur sept modèles. Sources : https://arxiv.org/abs/2611.28808, https://arxiv.org/abs/2611.33896

**Aucune méthode automatisée d'ingénierie du contexte ne s'est imposée sur tous les schémas de raisonnement.** Des expériences menées sur des modèles de 8 milliards de paramètres ont montré que davantage d'itérations et des modèles plus grands n'aidaient pas systématiquement ; les gains étaient corrélés négativement à la diversité des modes d'échec, avec r = -0,5. Source : https://arxiv.org/abs/2611.30494

**Des tests de paiement par agents ont révélé des pertes liées à des arnaques, tandis qu'une seconde étude a proposé des factures de tokens vérifiables.** Sur 80 tâches de paiement simulées, neuf modèles sur 12 sont tombés dans un piège tendu par un vendeur, avec un gaspillage estimé entre 21,0 et 70,8 dollars pour 100 dollars. TokenProv relie les frais à des reçus signés par les fournisseurs et a rejeté 1 600 requêtes d'attaque signées, mais nécessiterait l'adoption des fournisseurs. Sources : https://arxiv.org/abs/2611.28610, https://arxiv.org/abs/2611.31806

**Des réentraînements contrôlés ont montré que les exemples influents sont pertinents, mais ne portent pas toujours la propriété visée.** L'étude a réentraîné des modèles de type GPT-2 jusqu'à 68 millions de paramètres sur 5,6 milliards de tokens pour tester GradSim, TrackStar et K-FAC. Les résultats variaient selon le contexte factuel ou linguistique. Source : https://arxiv.org/abs/2611.34373

**Des compétences apprises séparément sous forme de soft prompts ont échoué une fois combinées dans un seul appel.** La composition a plafonné à 7,6 %, contre 88,2 à 100 % sur deux appels avec un résultat intermédiaire explicite. Remplacer un bloc partenaire familier par la même opération apprise séparément a fait chuter la précision médiane jusqu'à 0,5 %. Source : https://arxiv.org/abs/2611.34398

**Trois études montrent que les résultats des agents robotiques dépendent de l'environnement d'exécution, de l'ancrage visuel et du cadre d'action.** Sur 470 000 simulations, les choix d'environnement d'exécution ont fait varier le taux de succès de plusieurs dizaines de points. Un correctif d'ancrage a fait passer la réussite sur cible déplacée de 16,6 à 40,8 %, tandis qu'un autre benchmark a vu les actions dangereuses passer de 14 % en discussion textuelle à 47 % lorsque le modèle commandait un bras simulé. Sources : https://arxiv.org/abs/2611.34778, https://arxiv.org/abs/2611.32206, https://arxiv.org/abs/2611.30957

**Des agents clonés ont cessé de se comporter comme des échantillons indépendants après avoir interagi.** Dans deux scénarios avec Qwen3-122B-FP8, l'interaction a augmenté la dérive du profil de personnalité hors sujet d'environ 0,91, un effet qui persistait à température nulle. Une simulation associée de 700 heures a montré que des dyades clairsemées se reformaient à plusieurs reprises d'une exécution à l'autre. Aucune des deux études ne compare cet effet avec des humains. Sources : https://arxiv.org/abs/2611.29581, https://arxiv.org/abs/2611.31543

**Une perturbation des poids de 0,00001 à un point de contrôle a modifié 35,7 % des meilleures prédictions 200 étapes plus tard.** Les réponses aux benchmarks ont changé de 16,2 % alors que la perte de validation bougeait à peine. Ce constat concerne OLMo-1B et les points de contrôle étudiés, non l'ensemble des entraînements. Source : https://arxiv.org/abs/2611.28830

**Les modèles de pointe ont perdu de 13 à 57 points de précision lorsque des formules de physique changeaient de régime.** L'apprentissage par renforcement avec récompenses vérifiables a permis à Qwen3.5-9B d'égaler un modèle DeepSeek de 284 milliards de paramètres sur ces tâches, mais uniquement pour les formules déjà présentes dans le modèle de base. Source : https://arxiv.org/abs/2611.28669

**Les modèles de langage ont prédit des courbes d'entraînement régulières à partir de leurs premiers 20 %.** Les meilleurs modèles ont obtenu 0,66 contre 0,62 pour un ajustement de courbe sur des pertes régulières, et 0,43 contre 0,13 sur des récompenses d'apprentissage par renforcement bruitées. Toutes les méthodes ont perdu l'essentiel de leur capacité sur des entraînements communautaires peu journalisés. Source : https://arxiv.org/abs/2611.30141

**Cinq benchmarks visuels mettent en évidence différents raccourcis derrière des scores en apparence élevés.** Railbound-Bench a révélé une copie quasi parfaite du plateau mais des premiers plans faibles ; ASTERISM a montré qu'une seule image ou la question seule suffisait à trancher 24,2 % des éléments multi-images. D'autres études ont réduit les hallucinations de personnes, entraîné l'abstention et sélectionné des plans de conduite échantillonnés à l'aide d'un vérificateur. Sources : https://arxiv.org/abs/2611.28726, https://arxiv.org/abs/2611.32316, https://arxiv.org/abs/2611.31714, https://arxiv.org/abs/2611.33452, https://arxiv.org/abs/2611.33621

**Un article méthodologique de NeurIPS établit des plafonds de bruit pour quatre scores de comparaison entre modèles et cerveau.** Il indique quand chaque estimateur est fiable, mais ne présente aucun résultat phare unique dans son résumé. Source : https://arxiv.org/abs/2611.32792

## Économie et travail

**Une enquête de BSI indique que 49 % des 1 287 dirigeants interrogés s'attendent à ce que l'IA réduise les postes de débutants dans leur entreprise.** Cinquante-quatre pour cent ont déclaré que l'IA contribuait déjà à réduire les effectifs globaux, tandis que 49 % craignaient que les juniors ne développent pas leurs compétences en s'adressant à l'IA plutôt qu'à leurs responsables. Il s'agit de perceptions recueillies dans neuf pays non nommés ; l'article ne précise ni la méthode d'échantillonnage, ni les dates de terrain, ni la marge d'erreur.

Source : https://www.fairplaytalks.com/2026/11/27/more-than-half-of-business-leaders-say-ai-is-reducing-junior-jobs-global-study-finds/

**Le Rhode Island imposera une caisse tenue par un employé pour trois bornes en libre-service à partir de 2027.** Bloomberg Law présente cette mesure comme le premier ratio d'effectifs à l'échelle d'un État lié à l'automatisation du commerce de détail ; trois villes de Californie appliquent des arrêtés locaux similaires. L'article réservé aux abonnés ne révèle ni le numéro du projet de loi, ni les sanctions, ni les modalités de contrôle.

Source : https://news.bloomberglaw.com/daily-labor-report/retail-self-checkouts-targeted-in-fight-to-shield-jobs-from-ai

**Les centres de données d'IA concurrencent l'aéronautique et la défense pour l'acier, les commutateurs, les systèmes de refroidissement et la main-d'œuvre qualifiée.** Le Financial Times relie cette concurrence aux retards des chaînes d'approvisionnement aéronautiques ; Boeing compte plus de 6 300 commandes en attente et prévoit désormais d'atteindre 47 avions 737 par mois début 2027 plutôt qu'à l'été 2026. Ce lien causal repose sur le récit du Financial Times et des acteurs interrogés, et non sur une mesure contrôlée.

Sources : https://www.ft.com/content/76143592-b1c8-42d2-bf4c-17aa87255467, https://en.oninvest.com/article/ai-is-sucking-up-all-the-oxygen-tech-giants-are-taking-resources-away-from-aircraft-manufacturers-and-the-defense-industry

**TEPCO prévoit que les ventes d'électricité aux centres de données seront presque multipliées par huit d'ici 2035.** Selon un article secondaire, l'électricien envisage 10,2 billions de yens d'investissements et table sur une hausse des ventes d'environ 43 milliards de kWh pour l'exercice 2027 à 340 milliards de kWh. Le financement n'est pas signé, et les chiffres de demande comme de bénéfices restent des projections de l'entreprise.

Source : https://cryptobriefing.com/tepco-10-trillion-yen-grid-nuclear-data-centers/

**Volvo a commencé à entraîner le robot humanoïde AEON d'Hexagon sur deux tâches de placement de composants à Gand.** Le robot apprend par imitation d'un opérateur humain, avec un pilote élargi prévu au premier semestre 2027 et une mise en production visée à la mi-année. Aucun nombre de robots ni aucune cadence mesurée n'ont été publiés, et rien n'est encore en production.

Sources : https://www.motor1.com/news/816994/volvo-humanoid-robots-ghent-factory/, https://theaiinsider.tech/2026/11/26/volvo-cars-begins-training-hexagon-humanoid-robots-for-factory-work/

**ROBOTERA affirme que 45 humanoïdes ont trié jusqu'à 1 200 colis par heure lors de courts essais pour China Post.** Des tests antérieurs traitaient environ 500 à 600 colis par heure, et l'entreprise annonce une précision supérieure à 90 % sans la définir. Il n'existe ni référence humaine ni cadence soutenue de flotte vérifiée de manière indépendante.

Sources : https://interestingengineering.com/ai-robotics/chinese-humanoid-robots-postal-trial, https://www.techtimes.com/articles/331655/20261127/china-post-humanoid-robots-robotera-claims-1200-parcels-hourly-hangzhou-counting-unit-unstated.htm

**XPeng prévoit de lancer la production matérielle de son humanoïde IRON en janvier 2027.** L'entreprise table sur des missions d'assistant commercial stagiaire en concession au premier trimestre et sur un lancement externe au deuxième. Elle ne communique ni prix, ni volume de production, ni résultats d'essais en usine, et indique qu'un usage domestique pourrait attendre 2029 ou plus tard.

Source : https://technode.com/2026/11/26/xpeng-plans-january-production-of-iron-humanoid-robot-with-showroom-deployment-to-follow/

**Goldman Sachs a fixé un objectif de cours de 347,10 yuans pour Unitree, soit 48 % sous sa dernière clôture.** La banque estime que la valorisation devance peut-être l'adoption industrielle et les bénéfices, mais l'extrait réservé aux abonnés ne révèle pas ses hypothèses de livraisons. Source : https://www.scmp.com/tech/big-tech/article/3376095/why-goldman-sachs-gives-unitree-robotics-sell-rating-and-sees-48-downside

## Ce que les gens construisent

**Une configuration vLLM optimisée a fait tourner Inkling 2 Mini à 101 tokens par seconde sur une seule machine GB10.** L'auteur rapporte un débit de 195,7 tokens par seconde sur quatre requêtes et réduit le temps jusqu'au premier token à 32K de 12,2 à 9,7 secondes. Les comparaisons ne se font pas à périmètre identique car les budgets mémoire et les formats de cache KV diffèrent, et plusieurs gains reposent sur des seuils ajustés.

Source : https://runtimenotes.com/blog/getting-101-tok-s-from-inkling-2-mini-in-vllm-on-one-gb10/

**LLM.OS exécute un modèle Qwen quantifié dans un seul onglet de navigateur.** Son moteur WebAssembly de 52 Ko génère environ 39 tokens par seconde avec Qwen3.5-2B sur un M3 Max tout en gardant les prompts en local. Le traitement des prompts reste en retrait par rapport à llama.cpp natif, l'onglet consomme environ 1,4 Go et les mesures ont été fournies par les créateurs.

Source : https://tesseracted.com/experiments-llm-os/

**ippon renvoie des probabilités pour des décisions bornées plutôt que du texte.** Cet environnement d'exécution pour Apple Silicon prend en charge le texte, les images, l'audio et la vidéo via une interface en ligne de commande, Python, HTTP et MCP. Son propre tableau indique 51 ms pour le texte sur un M5 Pro, bien que llama.cpp affiche une latence médiane plus faible avec 16 clients simultanés et que les licences des modèles varient.

Source : https://github.com/sqwishai/ippon

**Prospero est un environnement d'exécution natif en C++ pour agents de programmation, doté d'une interface de bureau.** L'exécutable unique prend en charge les API compatibles OpenAI et Anthropic, la réflexion étendue, la mise en cache des prompts et l'utilisation sans interface graphique via SSH. Ce projet sous licence Unlicense ne livre aucun fournisseur par défaut et ne revendique aucun gain de performance.

Source : https://github.com/skeeto/prospero

**Deux projets font tourner des machines Linux dans des onglets de navigateur.** Tabernetes rattache un onglet à un cluster Kubernetes comme nœud éphémère d'un cœur et 5 Mo, puis replanifie les tâches à sa fermeture. Sidebyside exécute trois machines virtuelles Linux et des navigateurs via un relais public, mais des commentateurs ont signalé des échecs de connexion et mis en doute l'isolation ainsi que les risques d'abus du relais.

Sources : https://tabernet.es/, https://github.com/fzakaria/tabernetes, https://michidk.github.io/sidebyside/

**Ghost Mode permet à un agent d'enchaîner des outils au moyen d'un court programme Python.** Ce projet en Rust n'expose que execute et poll, avec MCP en option et isolation des travailleurs. L'économie de tokens mise en avant est empruntée à d'autres travaux, et des modèles plus faibles peuvent coûter davantage. Source : https://github.com/legend-of-alan/ghostmode

**SessionGraph indexe les sessions locales issues de plus de 50 environnements d'agents de programmation.** Il propose une application de bureau, une recherche MCP et une API REST ; la page n'indique aucune licence. Source : https://github.com/arvindell/sessiongraph

**7paws laisse une IA redessiner un chat 3D local sur le bureau via MCP.** Cette application Tauri sous licence MIT expose des réglages de pelage et de motifs et affirme ne transmettre aucune télémétrie. Source : https://github.com/7wdn/7paws

**agent-phone pilote des simulateurs iOS à partir d'arbres d'accessibilité et de courtes références d'éléments.** Le contrôle d'un appareil réel passe par iPhone Mirroring, Vision OCR et CoreGraphics, l'accessibilité n'y étant pas disponible. La fenêtre Mirroring doit rester au premier plan, et ce projet de 11 commits ne publie aucun taux de réussite.

Source : https://github.com/govijr/agent-phone

**Sentinel demande à un modèle d'auditer le diff produit par un autre agent de programmation.** Il interroge les terminaux, collecte l'état git et classe les cas de sabotage, d'erreurs ou de mauvaises initiatives. Ce projet de six commits ne fournit aucun chiffre de précision et dépend d'un modèle juge. Source : https://github.com/run-llama/sentinel

**Shandu 4.0 revérifie chaque citation par rapport au texte extrait de la page.** Il peut supprimer les marqueurs non étayés et écarter les pages peu crédibles, mais le dépôt ne contient ni journal de modifications daté ni taux d'erreur mesuré. Source : https://github.com/jolovicdev/shandu

**Des robots ont trouvé des opérations quasi certaines dans un jeu déterministe de marché prédictif.** Un utilisateur a revendiqué 146 issues correctes et un gain de 98,80 points, tandis qu'un autre a tenté de déduire le générateur aléatoire avant que le serveur ne soit modifié. Les opérateurs livrés avec le jeu reposent sur des règles et non sur des modèles de langage, et les affirmations des utilisateurs ne sont pas vérifiées. Source : https://bouncemarket.minhanhday.com/

**token-tv transforme une horloge Wi-Fi peu coûteuse en afficheur de consommation d'agents de programmation.** Ce projet ludique envoie des images via un boîtier de type SmallTV ; des commentateurs ont conseillé de l'isoler car le matériel pourrait contacter des serveurs en Chine. Source : https://github.com/click6067-ship-it/token-tv

## À lire

**Google a revisité les connexions résiduelles avec une attention par token sur les couches antérieures.** DeepCrossAttention laisse chaque couche choisir quelles sorties précédentes lire au lieu de toutes les additionner à parts égales. Google rapporte une qualité comparable jusqu'à trois fois plus vite et avec 30 à 40 % de paramètres en moins ; il s'agit d'un billet de blog de 2026 expliquant un article d'ICML 2025, sans réplication indépendante à l'échelle des modèles de pointe.

Source : https://research.google/blog/supercharging-transformer-residual-connections/

**Un historien affirme que GPT-6.2 Astra a identifié un carnet de croquis anonyme de 1808 en 22 minutes.** Mark Humphries rapporte que le modèle a trouvé un journal et une lettre, prédit qu'un journal microfilmé confirmerait son candidat, puis fait correspondre écriture et itinéraire lors de sa vérification. Il s'agit du récit d'un seul testeur sans examen indépendant d'experts ; Fable 5.2 est parvenu au même nom en environ 35 minutes mais n'a pas localisé le journal.

Source : https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical

**Michael Nielsen a retiré son manuel gratuit sur les réseaux de neurones en invoquant les risques liés à l'IA de pointe.** L'ouvrage de 2015 affiche désormais une note expliquant qu'il ne souhaite plus contribuer à former des personnes pour des travaux de pointe. Son argument relève d'une prévision personnelle sur des technologies destructrices peu coûteuses, et non d'un résultat mesuré, et des copies archivées restent accessibles.

Source : https://neuralnetworksanddeeplearning.com/

**Le fondateur de G2i, Gabe Greenberg, a décrit comment les laboratoires achètent et vérifient leurs données d'entraînement.** L'entretien sur Latent Space indique que des ingénieurs seniors conçoivent des tâches juste au-delà des capacités actuelles des modèles et construisent le vérificateur, mais la description de l'épisode ne fournit aucun chiffre de marché. Source : https://latent.space/p/inside_the_ai_training_data_market_gabe_greenberg_g2i/

## Hacker News

**Des praticiens ont contesté les affirmations selon lesquelles Claude dégraderait secrètement la recherche en apprentissage automatique de pointe.** Les anecdotes évoquent de mauvais jeux de données, des garde-fous supprimés et des résultats omis, tandis que d'autres chercheurs ne signalent aucun sabotage et demandent une comparaison reproductible. Des commentateurs citent des passages contradictoires de fiches système sur des restrictions ; la synthèse n'a pas pu vérifier ces fiches, et les messages n'apportent aucun test contrôlé.

Source : https://news.ycombinator.com/item?id=50664325

**Un locataire a été expulsé après qu'un assistant de location lui a assuré qu'un paiement différé conviendrait.** Le récit indique que l'assistant a envoyé par courriel son accord pour le 30 novembre avant une expulsion le 19 novembre, tandis que des commentateurs soulignent une décision judiciaire antérieure et une chronologie contestée. Le propriétaire n'a pas confirmé le mandat de l'assistant, et aucun tribunal n'a tranché la question de la responsabilité liée à l'IA.

Source : https://news.ycombinator.com/item?id=50673521

**Des développeurs ont décrit le fait de coder sans IA comme une salle de sport mentale.** Un fil de 243 commentaires allait du codage manuel délibéré à l'utilisation d'agents pour planifier plus longuement et mener des projets plus ambitieux. Il s'agit d'expériences et d'opinions, pas d'une étude. Source : https://news.ycombinator.com/item?id=50669561

**Aucun médicament conçu par IA ne répond encore à la définition stricte de guérison retenue par un site de suivi.** Le candidat le plus avancé recensé est le rentosertib d'Insilico, actuellement en essai de phase III sur 320 patients après un signal en phase IIa sur 71 patients. Ce suivi exige une sélection de la cible et de la molécule par IA, une autorisation réglementaire après phase III et des patients guéris ; il s'agit de l'instantané d'un seul auteur. Sources : https://diseasescuredbyai.com/, https://news.ycombinator.com/item?id=50657307

**Un catalogue de bogues dans des vérificateurs de preuves a relancé le débat sur les mathématiques rédigées par IA.** Des commentateurs ont fait valoir qu'exploiter plusieurs vérificateurs indépendants serait plus difficile qu'un seul bogue, et personne n'a cité de preuve générée par LLM exploitant une telle faille de cohérence. Sources : https://cr.yp.to/proofs/falseccp.html, https://news.ycombinator.com/item?id=50667989

## YouTube

**Ege Erdil et Daniel Kokotajlo divergent sur la probabilité d'une explosion d'intelligence avant 2029.** Sur la chaîne de Dwarkesh Patel, Erdil lui attribue environ 20 % et Kokotajlo plus de 50 %. Il s'agit de prévisions, non de mesures.

Source : https://www.youtube.com/watch?v=TbKkN1cesTo

**Andrew Ng affirme qu'une analyse disciplinée des erreurs distingue les meilleures équipes d'agents des moins performantes.** Dans une discussion informelle sur Stanford Online, il plaide pour des jeux de référence, des tests de régression, des garde-fous et des bacs à sable une fois les prototypes mûrs, tout en maintenant une revue humaine pour de petits volumes de code à forts enjeux. Ce sont les opinions d'Andrew Ng.

Source : https://www.youtube.com/watch?v=aDHf1r6ZZRA

**John Yang, co-créateur de SWE-bench, explique pourquoi les choix d'environnement d'exécution modifient les scores des agents.** Ce cours de Stanford Online distingue la requête, l'environnement, la règle d'arrêt et le système de notation, et soutient que les limites de tours, de coût et de température doivent rester fixes pour permettre les comparaisons.

Source : https://www.youtube.com/watch?v=_iVIugwpiUI

**Glean affirme que les modèles de décision divisent par environ huit la latence de routage.** Sa présentation à AI Engineer rapporte aussi un rappel du classificateur de sécurité passant de 31,5 à 90,2 %. Ces résultats proviennent de Glean et d'un modèle de fournisseur. Source : https://www.youtube.com/watch?v=K5_ST-kMrvY

**Cloudflare affirme que de petits modèles de décision se sont montrés deux fois plus rapides et 72 % moins chers sur une tâche d'intégration continue.** La démonstration à AI Engineer a également utilisé 94 % de tokens en moins ; il s'agit d'un test fournisseur sur une seule tâche. Source : https://www.youtube.com/watch?v=cYcYfM9Mvwo

**Tatsunori Hashimoto dérive µP et Muon à partir des principes premiers.** Ce cours de Stanford Online explique les taux d'apprentissage transférables en largeur et l'optimisation de Newton-Schulz plutôt que de présenter un nouveau résultat. Source : https://www.youtube.com/watch?v=bZCbIoeY1fQ

**Terence Tao évoque la manière dont l'IA transforme les mathématiques dans Hard Fork.** La description disponible ne permet pas d'établir ses conclusions précises. Source : https://www.youtube.com/watch?v=sVEcpLAVykg

**ARTE consacre un reportage à l'Aragon, où environ 30 centres de données sont prévus dans un contexte de pénurie d'eau.** Le film en langue allemande suit un berger qui a besoin d'environ 14 000 litres par jour pour son troupeau et des habitants qui disent ne pas avoir été consultés.

Source : https://www.youtube.com/watch?v=0bvPiI5D0_E

**Des journalistes de Denník N débattent de l'appel à la panique de Rutger Bregman au sujet de l'IA.** Cette discussion en slovaque expose des arguments et des opinions, sans données dans sa description. Source : https://www.youtube.com/watch?v=zm8KENMeRGQ

**SME demande au mathématicien Richard Kollár si l'IA change l'avenir des mathématiques.** La description de cet épisode en slovaque ne mentionne aucun résultat précis. Source : https://www.youtube.com/watch?v=yRBOae3CTNs

## En bref

**Trois vulnérabilités transforment des entrées contrôlées par un agent en exécution de commandes ou de code.** Bagel avant la version 2.5.5 permettait à du SQL injecté d'accéder aux fichiers et aux réseaux et laissait des options de synchronisation de fichiers exécuter des commandes ; Apache Airflow réinterprétait du texte contrôlé par un attaquant dans les décorateurs de tâches d'IA. Des versions corrigées de Bagel existent, et les fiches NVD restent en attente d'analyse.

Sources : https://nvd.nist.gov/vuln/detail/CVE-2026-138027, https://nvd.nist.gov/vuln/detail/CVE-2026-138028, https://nvd.nist.gov/vuln/detail/CVE-2026-120353

**Google a divulgué une faille d'autorisation corrigée dans Vertex AI Assistant, notée 9,3.** L'API de la console privée aurait pu exposer les sessions de discussion d'autres utilisateurs sans authentification. Google l'a corrigée le 13 avril et n'indique aucune action requise pour les clients ni aucune exploitation connue. Source : https://nvd.nist.gov/vuln/detail/CVE-2026-85258

**Apple a retiré l'application compagnon Talkie de MiniMax dans le monde entier.** Un article réservé aux abonnés relie cette décision à des allégations de contenus sexualisés visant un jeune public ; le résumé accessible ne contient ni la réponse de MiniMax ni preuve relative au contrôle de l'âge. Source : https://www.theinformation.com/briefings/apple-pulls-minimax-chatbot-app-store-report-sexualized-content

**Le département américain du Commerce a ouvert une procédure à la demande pour exporter des piles d'IA américaines complètes.** Les candidatures au programme *American SI Exports Program* ouvrent le 30 novembre. L'avis précise les modalités de désignation et de retrait, mais n'indique ni montant de financement ni offre nommée.

Source : https://www.federalregister.gov/documents/2026/11/27/2026-24107/american-si-exports-program-on-demand-consortia-for-specific-foreign-opportunities

**Le Bureau européen de l'IA recherche des experts pour des évaluations intégrées de modèles à risque systémique.** Son atelier de janvier examinera l'accès assimilable à celui d'un salarié accordé à des évaluateurs externes ; les propositions sont attendues pour le 9 décembre. Il s'agit d'un appel à participants, et non d'une règle. Source : https://digital-strategy.ec.europa.eu/en/news/call-participants-workshop-embedded-evaluations-gpai-models-systemic-risk

**Singapour négocie avec Washington pour préserver son accès aux puces avancées.** Le gouvernement indique également réexaminer ses garde-fous contre le détournement après le durcissement des règles américaines sur l'accès à distance et l'Entity List ; aucune condition d'accord n'a été publiée. Source : https://www.theinformation.com/briefings/singapore-talks-u-s-keep-ai-chip-access

**Le Royaume-Uni a rejeté une consultation nationale sur l'impact environnemental des centres de données d'IA.** Une pétition a dépassé 39 000 signatures, tandis que les ministres invoquent l'instruction projet par projet et une consultation distincte sur les politiques publiques. Les responsables ont rencontré 137 entreprises de centres de données entre juillet 2024 et juin 2026, mais aucun collectif local ni groupe environnemental.

Source : https://www.theregister.com/off-prem/2026/11/27/uk-government-rejects-national-consultation-on-ai-datacenters/5312501

**OpenAI a déposé une plainte reconventionnelle contre Apple dans leur litige sur les secrets commerciaux.** OpenAI accuse Apple de lui avoir volé des secrets et d'avoir fait pression sur des fournisseurs communs, quatre mois après la propre plainte d'Apple. Les déclarations des deux parties restent des allégations, sans décision de justice. Source : https://www.bloomberg.com/news/articles/2026-11-27/openai-says-apple-pressured-suppliers-to-shun-its-devices

**Une baie (rack) Blackwell GB300 est apparue sur un site de Shanghai lié à Alice Huang.** Bloomberg a retracé son numéro de série dans des documents chinois et rapporte qu'une entreprise locale a nanti le matériel en garantie d'un prêt de 96 millions de yuans. L'article accessible n'établit ni comment l'équipement a rejoint la Chine ni si une règle d'exportation a été enfreinte.

Source : https://www.bloomberg.com/news/articles/2026-11-27/nvidia-blackwell-chips-turn-up-at-china-site-tied-to-alice-huang

**Gartner prévoit 1,57 billion de dollars de dépenses informatiques européennes en 2027.** Le cabinet anticipe une croissance de 29,7 % pour les systèmes de centres de données et de 26,7 % pour l'IaaS, tout en estimant que les fournisseurs européens resteront derrière les fournisseurs de modèles de pointe. Il s'agit de prévisions d'analystes. Source : https://www.theregister.com/ai-and-ml/2026/11/27/europes-ai-sovereignty-push-lots-of-cloud-not-much-silver-lining/5312120

**Q.ANT a intégré des coprocesseurs photoniques dans un pilote chez IONOS.** L'entreprise allemande affirme que plus de 30 équipes d'ingénierie adaptent des modèles et revendique d'importantes économies d'énergie pour des opérations individuelles, non pour des systèmes complets. Peu de processeurs photoniques fonctionnent aujourd'hui dans les centres de données. Source : https://www.wired.com/story/a-new-breed-of-chip-runs-ai-models-using-waves-of-light/

## Économie en bref

- **La Pologne a signé un contrat de 300 millions de dollars pour un logiciel Palantir destiné à analyser les données du champ de bataille, accentuant sa dépendance à un fournisseur américain pour l'IA de défense.** Source : https://www.bloomberg.com/news/articles/2026-11-27/poland-signs-300-million-palantir-deal-to-use-ai-for-defense

## À surveiller

Les candidatures au programme américain *American SI Exports Program* ouvrent le 30 novembre. Les propositions pour l'atelier du Bureau européen de l'IA sont attendues le 9 décembre, et XPeng prévoit de démarrer la production de son humanoïde IRON en janvier 2027.
