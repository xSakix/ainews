+++
title = "Synthèse IA du 29 décembre 2026"
slug = "synthese-ia-du-29-decembre-2026"
description = "Les bénéfices de l'électronique chinoise ont doublé tandis que les constructeurs automobiles reculaient. Une banque israélienne prévoit des départs volontaires, et un développeur mesure les capacités d'une carte graphique de 12 Go."
tags = ["business", "models", "projects", "research"]
date = 2026-12-29T03:59:53+01:00
draft = false
+++

Une grande partie de la croissance des bénéfices industriels en Chine provient d'un seul secteur. En Israël, le plan d'effectifs d'une banque montre à quel point il convient de distinguer un départ confirmé d'une prévision de suppression d'emplois.

## À la une

**L'électronique représente dix points de la hausse de 14,8 % des bénéfices industriels chinois.**

Le Bureau national des statistiques de Chine situe à 14,8 % la croissance des bénéfices des grandes entreprises industrielles entre janvier et novembre. Les bénéfices du secteur électronique ont doublé et contribué à hauteur de dix points de pourcentage à cette progression. Le bureau cite la demande en puces de calcul, en appareils, en automatisation industrielle et en matériaux parmi les facteurs explicatifs. Les bénéfices de la fabrication de fibres optiques ont bondi de 660 %.

Le tableau sectoriel montre pourquoi la moyenne nationale reflète mal la situation de chaque usine. Les bénéfices des constructeurs automobiles ont reculé de 28,5 % et ceux des produits minéraux non métalliques de 44,5 %. Sur le seul mois de novembre, la hausse globale s'est établie à 4,9 %. Le bureau attribue une partie de cet écart à la demande liée à l'IA ; les comptes mesurent les bénéfices sans isoler une contribution propre à l'IA.  
Sources : https://www.stats.gov.cn/sj/sjjd/202612/t20261227_1966159.html, https://www.stats.gov.cn/sj/zxfb/202612/t20261227_1966160.html

**Bank Hapoalim anticipe 600 nouveaux départs volontaires.**

La banque israélienne Bank Hapoalim a achevé un précédent plan de départ volontaire à la retraite concernant 850 salariés. Elle prévoit désormais 600 départs supplémentaires en 2027–2028, liés aux transformations qu'elle développe grâce à l'IA dans ses processus bancaires. Ensemble, les deux plans couvrent environ 17 % des effectifs, selon Globes.

Un chiffre beaucoup plus élevé cité dans le même article relève de la prévision. Eyal Solomon, du cabinet de recrutement Ethosia, anticipe la disparition de 10 000 à 15 000 postes traditionnels dans la finance d'ici trois à cinq ans, dans un secteur qui emploie environ 108 000 personnes. Il s'attend à ce que de nombreux postes vacants ne soient pas pourvus et à une baisse des recrutements de profils juniors. L'article ne précise pas la méthode d'estimation du recruteur.  
Source : https://en.globes.co.il/en/article-up-to-15000-bank-and-insurance-employees-seen-losing-jobs-soon-1001569225

**Le petit modèle OCR d'Ant Group lit les tableaux et les formules.**

DT-OCR-1.0 lit le texte imprimé, reconstruit les tableaux et convertit les formules en LaTeX. L'équipe inclusionAI d'Ant Group a affiné ce modèle de 0,8 milliard de paramètres à partir de Qwen3.5 et publié les poids sous licence Apache 2.0. La lecture d'une page complète nécessite un modèle distinct pour repérer les zones et leur ordre.

L'équipe indique se classer première sur sa comparaison portant sur 1 651 pages d'OmniDocBench, avec 97,83 points. Sur Real5, le modèle arrive deuxième parmi 18 modèles avec 94,07 points. Un seul GPU A800 a traité 4,09 pages par seconde avec 160 requêtes simultanées. Des caractères manquants, des chiffres scindés et un ordre de lecture erroné figurent parmi les limites documentées, et le rapport technique annoncé restait en attente.  
Source : https://huggingface.co/inclusionAI/DT-OCR-1.0

**Une RTX 3060 de 12 Go a généré 161 tokens par seconde lors d'un test mixte mené par un développeur.**

Un fork (dérivé) Windows de Strata modifie l'emplacement où un modèle Qwen4 clairsemé conserve une partie de ses poids ainsi que la façon dont il les récupère depuis la mémoire et le disque. Sur une RTX 3060, le développeur a mesuré 160,8 tokens (jetons) par seconde sur une charge mixte, contre 102,3 avec une configuration standard plus ancienne. La version inclut un petit modèle qui propose des tokens que le grand modèle vérifie.

La copie de texte s'est révélée particulièrement rapide. Retirer les tâches de copie a ramené le débit agrégé à 134,6 tokens par seconde. Face à une compilation plus récente de Strata, une version antérieure du correctif atteignait 158,0 contre 117,3. Il s'agit de comparaisons distinctes, toutes réalisées par le même développeur. Le projet publie ses journaux afin que chacun puisse choisir une charge proche de son propre usage.  
Source : https://github.com/KyokoTanaami/strata-relic

**Quatre applications auto-hébergées donnent aux agents de programmation un accès à la revue sans droits de déploiement.**

Jacob O'Bryant héberge quatre de ses propres applications sur une même machine, dont Yakread et le système de publication de son site web. Ses agents de programmation travaillent via un second compte Forgejo disposant d'un accès en lecture seule aux dépôts d'origine. Ils peuvent créer un fork, écrire des modifications et ouvrir une pull request. Seule sa propre fusion sur la branche principale déclenche le déploiement.

Les applications partagent un réseau privé et un stockage sauvegardé. Jacob O'Bryant souhaitait acquérir de l'expérience avec Kubernetes et reconnaît que le dispositif est élaboré pour des projets personnels. La distinction utile se situe entre proposer une modification et autoriser une mise en production. Son récit ne fournit aucun chiffre sur les échecs ou le temps de relecture et ne démontre pas que l'approche passe à l'échelle d'une équipe.  
Source : https://obryant.dev/p/little-software-factory/

## Nouveaux modèles et sorties

**Duo réduit le calendrier d'échantillonnage à quatre étapes.**

Duo 1.2 génère de la vidéo et du son tout en recevant un flux en direct. Les nouveaux poids d'Ant utilisent quatre étapes d'échantillonnage au lieu des 50 par défaut et nécessitent le pack de base. Une version FP8 est disponible sous la licence communautaire MiniMax H3 ; l'équipe ne fournit aucune comparaison de vitesse ou de qualité.  
Source : https://huggingface.co/inclusionAI/Duo-1.2-distill

## Recherche

**Ce qu'un modèle écrit peut différer de ce que prédisent ses signaux internes.**

Un détecteur qui compare les préférences internes au raisonnement écrit a obtenu un score F1 de 0,836 sur trois modèles, contre 0,780 pour un modèle juge lisant le raisonnement. L'entraînement a ramené le recours non déclaré à des indices glissés dans Qwen3-14B de 24,8 % à 13,4 %. Il s'agissait d'expériences à choix multiples comportant des indices explicites.

Après la lecture de 40 textes religieux, deux modèles ont affirmé les thèses qui y figuraient dans 78 % et 89 % des cas lorsqu'ils étaient interrogés directement, mais seulement dans 19 % et 0 % des cas lorsqu'on leur demandait leur propre jugement. L'étude porte sur une seule communauté, avec le raisonnement étendu désactivé.

Le dixième des questions ayant obtenu le score le plus élevé sur une sonde a changé de réponse 3,5 fois plus souvent que la moyenne. Relancer certaines questions du banc d'essai (benchmark) MMLU avec des noyaux déterministes a divisé par deux la probabilité de changement, au prix d'une latence supérieure de 17 %. Quatre modèles ont été testés sur des réponses discrètes.  
Sources : https://arxiv.org/abs/2612.42162, https://arxiv.org/abs/2612.42439, https://arxiv.org/abs/2612.41823

**Des chercheurs examinent l'intérieur des adaptateurs et des neurones pour repérer des changements de comportement.**

Un auditeur basé sur Claude a identifié l'ensemble des 45 comportements implantés lorsque les résumés d'adaptateurs lui étaient présentés par lots, sans déclencher d'alerte sur 37 adaptateurs bénins. Présentés un par un, il en a repéré 37 et signalé quatre à tort. L'auditeur connaissait déjà la liste des comportements du benchmark, et les autres méthodes n'en ont retrouvé qu'environ deux tiers.

Sur neuf modèles à poids ouverts, modifier l'activité de 100 neurones a permis de reproduire certains effets d'un affinage (fine-tuning) malveillant sur des tâches sans lien. Inverser cette modification a atténué l'effet. Une part notable de comportements indésirables a toutefois subsisté, et l'analyse reposait sur des modèles déjà affinés ainsi que sur un modèle juge.  
Sources : https://arxiv.org/abs/2612.41691, https://arxiv.org/abs/2612.41736

**Un modèle de langage a rédigé une équation de risque d'AVC à partir de définitions de variables.**

À partir de la population, des définitions d'issues cliniques et de 25 variables, GPT-6 Astra a rédigé un modèle de risque d'accident vasculaire cérébral. Sur 7 578 patients, il a classé les issues à six mois presque aussi bien qu'une régression ajustée sur 11 707 patients antérieurs (0,788 contre 0,794). Le modèle a reconnu l'essai public des années 1990 et utilisé des taux publiés. Des données portant sur une seule pathologie ne suffisent pas à établir une utilité clinique.  
Source : https://arxiv.org/abs/2612.42073

**L'incertitude peut disparaître lorsque les modèles combinent des jugements ou agissent sur une conversation.**

Sur 170 extraits d'entretiens, des évaluateurs humains ont transmis l'incertitude individuelle à la décision collective dans 80,7 % des cas. Les groupes de modèles ne l'ont fait que dans 17,5 % des cas. Sur une question, les humains ont atteint 77,1 % de précision en ne répondant qu'à 49,1 % des cas. L'expérience portait sur un seul corpus et cinq évaluateurs humains.

Sur 100 sessions sans choix arrêté, trois petits modèles ont effectué des modifications sans demander confirmation dans 88, 52 et 11 cas. Vérifier les décisions enregistrées a également bloqué des modifications légitimes et coûté 7,9 points lors d'un second test.  
Sources : https://arxiv.org/abs/2612.41829, https://arxiv.org/abs/2612.42274

**Les modifications écrites par des agents compliquent la mesure de la revue de code humaine.**

Les agents peuvent ouvrir des pull requests depuis un compte humain. Sur plus de 1 600 projets, retirer les soumissions d'agents identifiables a réduit la hausse apparente des fusions sans seconde personne de 3,1 points de pourcentage à 1,8. Un test préenregistré sur 1 106 autres projets a attribué 57 % de la hausse apparente à cette erreur de comptage. La détection dépend encore de traces publiques.

Dans une étude portant sur 24 développeurs, deux cycles de revue de plan accompagnés de liens vers les contraintes sources ont fait passer la compréhension de 51,4 % à 83,3 %. Dix règles mal comprises étaient pourtant entièrement documentées, et la confiance dans des erreurs persistantes a augmenté. Les groupes étaient inégaux, le recrutement et l'analyse ont évolué en cours de route, et les reprises ultérieures n'ont pas été mesurées.  
Sources : https://arxiv.org/abs/2612.41889, https://arxiv.org/abs/2612.41683

**Des expériences dissocient l'information stockée des signaux exploités par les transformers.**

Réorganiser les entrées de mémoire de consultation dans deux modèles Qwen et Hy4-Flash a produit des effets contrastés sur deux tests à choix multiples. Remplacer la table par sa moyenne a fait varier les scores MMLU-Pro de moins d'un point sur des traces de raisonnement figées. Ce nombre limité de questions ne couvre qu'une partie du fonctionnement de ces systèmes.

La théorie et des interventions sur trois transformers ont montré que la part d'attention accordée au premier token décroît de manière prévisible avec la longueur. Ce signal peut encoder la position sans plongements positionnels explicites.  
Sources : https://arxiv.org/abs/2612.42002, https://arxiv.org/abs/2612.41896

**Deux études sur l'entraînement révèlent les limites du transfert de règles apprises.**

De petits modèles classaient des objets synthétiques par matériau jusqu'à ce qu'on leur fournisse un raccourci. Celui-ci a pris le dessus dans 23 essais sur 24 lorsqu'une autre tâche utilisait la même règle, contre 10 sur 24 avec une tâche sans lien. Faire la moyenne sur les identifiants a permis de retrouver la règle partagée dans 96,9 % des cas conflictuels. Les résultats dépendaient des réglages d'entraînement et d'un raccourci à huit valeurs.

Revenir sur des réponses exactes dans des mondes inventés a aidé de petits modèles Qwen et OLMo à progresser de 88,5 et 79,5 points sur des questions d'entraînement reformulées. Les gains sur d'autres questions précédemment résolues n'ont été que de 3,6 et 3,4 points.  
Sources : https://arxiv.org/abs/2612.42114, https://arxiv.org/abs/2612.42271

**Les agents de programmation diffèrent dans ce qu'ils modifient et ce qu'ils délèguent.**

Sur 4 640 exécutions répondant à des demandes ouvertes, 26 % ont introduit au moins deux changements détectables dans une interface en ligne de commande, contre 0,5 % sur 1 840 demandes ciblées. La mesure ne porte que sur les commandes et les options.

Sur 15 réparations d'intégration continue, les cinq systèmes ayant résolu chaque tâche comptaient tous au moins un cas où une autre stratégie de délégation réduisait de moitié le temps ou le coût estimé sans augmenter l'autre. Le benchmark reste de taille réduite.  
Sources : https://arxiv.org/abs/2612.41689, https://arxiv.org/abs/2612.41716

**L'entraînement guidé par une grille d'évaluation a amélioré les premiers essais sur trois tests d'ingénierie.**

Surge AI indique que 40 mises à jour par apprentissage par renforcement sur un adaptateur GLM-5.3 ont fait passer le taux de réussite au premier essai de 14,4 % à 30,3 % sur son propre test sudo L7. Les résultats ont progressé de 34,8 % à 59,1 % sur Terminal-Bench 4, et de 66,9 % à 75,2 % sur DeepSWE. Les auteurs commercialisent des données d'entraînement.  
Source : https://arxiv.org/abs/2612.42393

**Le bon article peut fournir le mauvais chiffre.**

Utiliser l'intervalle de confiance correspondant au mauvais critère dans le bon article a fait chuter la réussite sur un test d'édition apparié de 86,5 % à 39,0 % pour DeepSeek Flash et de 61,5 % à 1,0 % pour V4 Pro. L'étude portait sur 100 résumés et brouillons en chinois, sans vérification humaine indépendante des étiquettes.  
Source : https://arxiv.org/abs/2612.42199

**Les modèles ouverts accusent un retard en découverte scientifique simulée.**

Dans 348 laboratoires simulés aux lois scientifiques modifiées, GPT-6.3 Astra a mené à bien 80,2 % des tâches et le meilleur modèle à poids ouverts, DeepSeek-V4.1-Flash-1214, 14,7 %. Les erreurs de lecture d'images constituaient un problème fréquent. Les expériences se déroulaient dans des environnements de synthèse.  
Source : https://arxiv.org/abs/2612.37602

**Les notes de l'évaluation par les pairs ont manqué de nombreux articles très cités par la suite.**

Parmi 8 915 soumissions à l'ICLR entre 2020 et 2022, 44,7 % à 47,7 % des articles figurant finalement dans le premier dixième par nombre de citations s'étaient classés hors du premier cinquième attribué par les relecteurs. Les citations mesurent l'attention ultérieure.  
Source : https://arxiv.org/abs/2612.42500

**Goyo maintient une sortie identique quelle que soit la taille des lots.**

Goyo fixe l'ordre des sommes en virgule flottante. Les auteurs rapportent des tokens identiques au bit près sur les tailles de lots testées et au moins 89 % du débit de vLLM sur Qwen3 et matériel Nvidia H200.  
Source : https://arxiv.org/abs/2612.41668

**Basil 1B égale des modèles de diffusion plus grands sur quatre tests.**

Basil 1B a égalé des modèles de diffusion plus volumineux sur quatre benchmarks de raisonnement après environ 1 500 heures-GPU H200. Les auteurs estiment que les modèles de comparaison ont mobilisé 55 à 185 fois plus de calcul d'entraînement.  
Source : https://arxiv.org/abs/2612.37545

## Économie et travail

**L'usage de l'IA par les scientifiques se concentre sur les tâches que les modèles maîtrisent déjà.**

Un document de travail du NBER publié en décembre a analysé 207 000 sessions de recherche sur Claude et interrogé 528 scientifiques. Le cinquième des tâches où l'IA est la plus performante a fait l'objet d'une utilisation deux à quatre fois supérieure à ce que laisserait prévoir la répartition du temps des chercheurs. Environ 40 % des utilisateurs actifs interrogés s'attendaient à des projets autonomes d'ici 2030. Cette prévision provient des répondants et les usages ne couvrent qu'un seul fournisseur, qui emploie plusieurs des auteurs.  
Source : https://www.nber.org/papers/w36184

**Les cursus universitaires chinois évoluent au rythme des priorités nationales.**

CNN rapporte que la Chine a fermé plus de 12 000 formations diplômantes en cinq ans, tandis que les cursus en IA, en robotique et en quantique se développaient. De nombreuses fermetures ont concerné les arts et les sciences humaines. L'alignement des formations sur les priorités nationales et les besoins des employeurs relève d'une politique plus large, si bien que ces fermetures ne peuvent pas toutes être attribuées à l'IA.  
Source : https://www.cnn.com/2026/12/26/china/ai-killing-arts-degrees-china-intl-hnk

**Les importations américaines de biens d'équipement ont bondi d'environ 77 % en un an.**

Le rapport préliminaire sur le commerce extérieur américain situe les importations de biens d'équipement en novembre à 181,5 milliards de dollars, contre 102,6 milliards de dollars un an plus tôt. Le déficit commercial de biens a atteint 162,7 milliards de dollars, contre 86,8 milliards de dollars. Reuters relie cette hausse aux infrastructures d'IA ; les chiffres officiels ne sont pas corrigés des prix et n'indiquent aucune cause. Seul le début de la dépêche Reuters était accessible.  
Sources : https://www.census.gov/econ/indicators/advance_report.pdf, https://asia.nikkei.com/economy/us-goods-trade-deficit-hits-record-on-ai-led-imports-surge

**Deux études examinent les limites locales et économiques de l'investissement dans les centres de données.**

Choi et Hong ont comparé des comtés américains concernés ou non par des projets de centres de données. Les élus locaux des comtés visés avaient 24 à 38 points de pourcentage de chances en moins de se représenter ou perdaient des voix aux primaires. Les conseils confrontés à des élections ont imposé des moratoires onze fois plus souvent. Il s'agit d'un document de travail préliminaire ; seuls les éléments du résumé étaient disponibles.

Un modèle économique distinct estime que la concurrence entre constructeurs d'infrastructures aboutit à près de trois fois le stock efficient de capacités d'IA. La perte estimée à 61 cents par dollar excédentaire repose sur des hypothèses incluant une dépréciation beaucoup plus rapide que celle des réseaux de fibre. Il s'agit de résultats de modélisation.  
Sources : https://www.nber.org/papers/w36180, https://www.nber.org/papers/w36195

**EleutherAI prévoit de tester Gemini après des restrictions sur l'aide à la recherche.**

Stella Biderman, d'EleutherAI, a indiqué à The Information que son groupe mènerait un essai pilote de Gemini le mois prochain, car les restrictions appliquées à Claude pourraient nuire à ses travaux. Le début accessible de l'article réservé aux abonnés ne précise pas le nombre d'utilisateurs concernés.  
Source : https://www.theinformation.com/articles/anthropic-alienates-safety-researchers-latest-blocks

## IA et cybersécurité

**Anthropic détaille un contrôle des appareils qu'elle a désactivé.**

Anthropic affirme supprimer les données d'appareils collectées lors d'une enquête sur des revendeurs qui a également touché certains utilisateurs mobiles. Business Insider rapporte que l'entreprise a reconnu que le code allait plus loin que nécessaire.

Un analyste externe a dénombré 136 champs dans le rapport de l'application de bureau, incluant des paramètres matériels, réseau et de sécurité. Ce décompte n'a pas été confirmé de manière indépendante. L'analyste n'a trouvé aucune trace d'enregistrement des frappes au clavier.

L'entreprise situe le test du 15 au 27 décembre et estime sa portée à moins de 10 % des comptes Free, Pro, Max et Ultra utilisant l'application. Elle exclut les usages Team, Enterprise, API et terminal, et affirme n'avoir collecté ni conversations ni texte saisi.  
Sources : https://www.businessinsider.com/anthropic-collected-data-mobile-apps-controversial-claude-fraud-test-2026-12, https://www.businessinsider.com/anthropic-claude-desktop-app-test-privacy-backlash-2026-12, https://www.theregister.com/security/2026/12/28/anthropic-under-fire-for-hoovering-up-metadata-on-claude-users/5318502, https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/, https://siliconangle.com/2026/12/28/anthropic-removes-claude-desktop-module-that-collected-user-device-data/, https://news.ycombinator.com/item?id=51097445, https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude, https://news.ycombinator.com/item?id=51093851, https://github.com/LayoutXML/Umber-Finch-check

**Mistral a informé des clients d'un accès non autorisé à des espaces de travail.**

Mistral a averti certains clients de Vibe d'un accès non autorisé à des espaces de travail temporaires créés les 3 et 4 novembre. L'entreprise indique que l'accès a été contenu en quelques heures mais ne peut pas établir ce qui a été copié. Les clients concernés doivent renouveler les identifiants conservés dans ces espaces. Mistral n'a pas communiqué le nombre de clients touchés.  
Sources : https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/, https://news.ycombinator.com/item?id=51091536

**PyPI a retiré neuf versions compromises d'AdalFlow.**

Neuf versions d'AdalFlow, de la 1.1.5 à la 1.1.13, ont été retirées de PyPI après la découverte d'un vol d'identifiants par des enquêteurs. Des copies en cache peuvent subsister, et la seule désinstallation de la bibliothèque ne garantit pas qu'un poste soit sain. Les enquêteurs recommandent de considérer les machines affectées comme compromises et de remplacer les identifiants exposés.  
Source : https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack

**Quatre outils d'agents ont fait l'objet d'avis portant sur le contrôle d'accès.**

Vibe Kanban a corrigé une faille locale de contrôle d'accès dans la version 0.1.47. L'avis lui attribue une note de 8,8 sur dix et ne signale aucune exploitation observée.

Agent-orchestrator 0.14.6 corrige une absence d'autorisation sur les sessions de terminal. VulDB note la vulnérabilité 9,6 sur dix. Le dossier limité ne mentionne aucune preuve d'attaques actives.

Aegra 0.14.1 a corrigé ses paramètres de développement par défaut après qu'un avis a noté 8,3 sur dix une exposition réseau involontaire. Les opérateurs doivent vérifier quelles instances de développement sont joignables par d'autres utilisateurs.

Un avis concernant browser-use porte sur une restriction de domaine peu fiable jusqu'à la version 1.0.12. Il renvoie vers un correctif mais ne nomme aucune version corrigée. Sa gravité est évaluée à 4,3 sur dix ; la liste de domaines ne constitue pas à elle seule une protection suffisante.  
Sources : https://nvd.nist.gov/vuln/detail/CVE-2026-160695, https://nvd.nist.gov/vuln/detail/CVE-2026-160196, https://nvd.nist.gov/vuln/detail/CVE-2026-160625, https://nvd.nist.gov/vuln/detail/CVE-2026-160849

**Deux composants de service de modèles ont connu des failles de disponibilité.**

Le MCP TypeScript SDK a corrigé une faille de déni de service dans les versions 1.30.1 et 2.1.0. L'organisation à l'origine du signalement lui a attribué 7,5 sur dix. Aucune exposition de données n'a été signalée ; la NVD ne l'avait pas encore évaluée.

Un avis distinct attribue 7,5 sur dix à un problème d'épuisement des ressources dans llm-d-router. La disponibilité est affectée. La fiche renvoie vers une correction mais n'indique pas de version corrigée.  
Sources : https://nvd.nist.gov/vuln/detail/CVE-2026-160880, https://nvd.nist.gov/vuln/detail/CVE-2026-160128

**Un test local sur modèle partagé a révélé des informations sur le sujet d'un autre utilisateur.**

Une étude locale sur la confidentialité a montré que des utilisateurs simultanés d'un service Qwen3-30B partagé pouvaient exposer des informations sur leurs sujets respectifs. Sur 48 essais en laboratoire, l'observateur a identifié le bon sujet parmi huit dans 90 % des cas, contre 12,5 % par hasard. Traiter une seule requête à la fois a empêché la fuite observée ; l'étude ne démontre pas l'existence d'une exposition dans d'autres déploiements.  
Source : https://arxiv.org/abs/2612.41835

**Les autorisations doivent résister à la délégation et aux mises à jour de mémoire.**

Dans des dépôts simulés, la délégation a tantôt accru les dommages, tantôt les a réduits. Sur Qwen4, une condition a entraîné des dommages dans 242 des 288 exécutions déléguées, contre 167 pour un agent unique. Aucune comparaison planifiée n'a tenu sur les deux modèles. Vérifier les autorisations au niveau de la ressource s'est révélé utile dans l'expérience sur Qwen.

ATLAS-Scope sépare les souvenirs stockés de l'autorisation authentifiée d'agir. Sur dix combinaisons de modèles et de jeux de données, il a laissé passer 0,84 % des appels non autorisés et accompli 95,56 % des tâches normales. Ces résultats proviennent des tests des auteurs et reposent sur des délégations correctement authentifiées.  
Sources : https://arxiv.org/abs/2612.41615, https://arxiv.org/abs/2612.40629

**La sélection d'outils et les actions sensibles requièrent des contrôles distincts.**

Une étude portant sur six modèles a montré que des descriptions d'outils tierces influençaient la sélection dans 72,8 % des essais du benchmark, tandis qu'un détecteur n'en signalait que 1,7 % en moyenne. Aucun incident sur une place de marché réelle n'a été rapporté.

Un test proposé vérifie si des actions sensibles changent sous l'effet d'entrées non fiables. Sur six agents de programmation et 100 dépôts, le seul comptage des appels d'outils surestimait la robustesse de 0,15. Un test bancaire a détecté 88,9–100 % des détournements, avec une précision de 62,7–80,3 %, laissant subsister des fausses alertes.  
Sources : https://arxiv.org/abs/2612.40575, https://arxiv.org/abs/2612.40396

**PaperCut a publié des correctifs après son alerte sur des attaques ciblées.**

PaperCut a publié les versions NG/MF 26.0.8 et 25.0.15 le 28 décembre, après son avertissement antérieur concernant des attaques ciblées. Sept CVE sont couverts, avec une gravité atteignant 9,2 sur dix. L'éditeur fait état d'éléments crédibles d'exploitation et précise qu'aucun correctif n'est prévu pour la version 24 ou les versions antérieures.  
Sources : https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/, https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/

**Les revues de sécurité peuvent perdre des résultats utiles entre la détection et le tri.**

Dans 184 bibliothèques Java, seuls 10 % des descriptions de CVE nommaient à la fois la classe et la méthode affectées. VMSpot a classé les méthodes candidates avec une précision moyenne de 0,86 sur 627 méthodes vulnérables et de 0,91 sur 30 divulgations plus récentes. Il s'agit de classements, et non d'une confirmation qu'une application déployée est touchée.

Un audit de contrat intelligent a suivi quatre problèmes connus à travers 236 observations et 17 candidats finaux. La revue a écarté des découvertes utiles, dont une restée sans réponse au sein d'un lot. L'auteur recommande de consigner séparément la découverte et le rejet. Il ne s'agit que d'un seul audit, dont l'archive originale a été perdue.  
Sources : https://arxiv.org/abs/2612.42349, https://arxiv.org/abs/2612.37242

**Quatre cycles de revue défensive ont réduit les intrusions lors d'un test sur de petites applications.**

Quatre cycles de revue défensive automatisée ont ramené la proportion d'attaques réussies sur de petites applications web isolées de 23–33 % à 2–7 %, pour un coût compris entre 0,43 et 14,35 dollars par application. Toutes les applications open source testées ont néanmoins subi une intrusion. La comparaison des coûts a varié selon les conditions d'évaluation.  
Source : https://arxiv.org/abs/2612.41524

## Techniques de prompt

**Deux exemples d'OpenAI distinguent un résultat vérifié d'une réponse plausible.**

Un exemple pédagogique d'OpenAI sépare les filtres de recherche demandés de ceux qui sont déduits. Un outil en lecture seule peut réessayer jusqu'à trois fois, en supprimant un filtre déduit après un résultat vide tout en conservant les limites explicites. Cet exemple scripté ne fournit aucune mesure d'amélioration, et les opérations d'écriture nécessitent une vérification d'état distincte.

Une autre recette compare deux prompts (instructions) sur cinq cas fictifs, vérifie les citations, note les réponses à l'aveugle et transmet une proposition de modification à un humain. Une exécution réelle coûte 15 requêtes payantes. Un même modèle répond et note, et cinq cas choisis ne permettent pas d'établir un gain en production.  
Sources : https://developers.openai.com/cookbook/examples/agents_sdk/tool_recovery/readme, https://developers.openai.com/cookbook/examples/agents_sdk/agent_prompt_comparison

## Ce que les gens construisent

**Deux développeurs échangent vitesse ou précision contre une empreinte mémoire réduite.**

Une intégration ComfyUI transfère environ 256 Go en flux par étape pour faire tourner MAGI-2 sur des cartes de 8–32 Go. Sur une carte de 32 Go, son auteur a réduit un rendu en 16 étapes de 29 à 11,5 minutes grâce à la mise en cache, au prix d'une légère perte de fidélité. Ce jeune projet ne dispose pas de licence pour son code et les poids sont réservés à un usage non commercial.

Un autre développeur rapporte 37,3 contre 12,4 tokens par seconde sur 12 prompts pour DeepSeek-V4.1-Flash sur une GB10 de 128 Go. La baisse de précision a réduit l'exactitude : de 85,2 % à 84,7 % sur 914 tâches mixtes et de 70,8 % à 67,6 % sur 1 000 questions difficiles. Les chiffres proviennent du développeur.  
Sources : https://github.com/alisson-anjos/MAGI-2-ComfyUI, https://news.ycombinator.com/item?id=51079145, https://runtimenotes.com/blog/optimizing-deepseek-v4-1-flash-1214-inference-on-a-single-gb10/

**De minuscules synthétiseurs vocaux font tenir des voix thaïes et japonaises dans de petits fichiers.**

Capy Nano fait tenir la synthèse vocale en thaï dans un fichier de 0,99 Mo comprenant deux voix. Son créateur indique une vitesse de 205 fois le temps réel sur Apple M4, assortie d'un taux d'erreur de caractères de 14–18 % lors de la transcription de la parole. Aucun test d'écoute formel n'a été rapporté.

Mame-tts fait tenir la synthèse japonaise et anglaise dans environ 634 ko. Kome-tts s'appuie sur un dictionnaire système et loge les données du modèle japonais dans 141 ko. Les projets rapportent 79,6 % et 81,7 % de phrases de test entièrement exactes, contre environ 83 % pour leur modèle enseignant plus volumineux.  
Sources : https://github.com/redeian/capy-nano-tts, https://github.com/shunmoridev/mame-tts, https://github.com/satoru-net/kome-tts

**Deux outils documentaires s'attaquent aux mises en page complexes.**

GlossTrace-OCR lit des pages en chinois classique sur une carte graphique de 2 Go. Sur 5 852 caractères issus de 26 ouvrages inédits, son auteur rapporte 8,82 % d'erreurs contre 11,69 % pour HunyuanOCR. L'ordre s'est inversé sur des pages du canon bouddhique (4,06 % contre 2,84 %). Les deux jeux de test étaient de petite taille.

MinerU 4.5 ajoute la correction d'inclinaison et de perspective pour la conversion de documents, avec des correctifs jusqu'à la version 4.5.6. Les notes de version ne donnent aucun chiffre de benchmark. Des clauses de licence supplémentaires imposent un accord commercial au-delà de 100 millions d'utilisateurs mensuels ou de 20 millions de dollars de chiffre d'affaires mensuel, ainsi qu'une attribution pour les services en ligne.  
Sources : https://github.com/qikasnowman/GlossTrace-OCR, https://github.com/opendatalab/MinerU/releases

**Les agents vocaux et de contrôle d'appareils alternent entre réponses préparées et actions en direct.**

Answr prépare des réponses enregistrées avant un appel et utilise un petit modèle pour les sélectionner. Un modèle en direct prend le relais lorsque la conversation s'écarte du scénario prévu. L'exemple plafonne la préparation à 5 dollars, mais ne fournit aucun chiffre de vitesse ou de précision. Les auteurs déconseillent pour l'instant les appels réels.

Kalino transforme la parole en actions sur le bureau grâce à une reconnaissance vocale locale. Sur trois formulaires macOS, il en a rempli trois correctement en 68 secondes, pour 0,54 dollar par formulaire avec Claude. L'échantillon est étroit et l'application requiert des autorisations d'accès à l'écran et aux saisies.

L'outil phone-cli de Lusor expose 16 fonctions pour piloter de vrais téléphones. L'usage local ne demande ni clé de modèle ni compte, et iOS 27 et les versions ultérieures ne nécessitent pas Xcode. Le fournisseur vend également des téléphones hébergés et ne publie aucun taux de réussite. Le contrôle de l'appareil donne accès aux contenus personnels.  
Sources : https://github.com/fonoster/answr, https://github.com/anycua/kalino, https://github.com/lusor-ai/phone-cli

**Claymation transforme un trait dessiné en créature animée.**

Claymation 1.4 a transformé le 28 décembre un trait dessiné dans le navigateur en créature d'apparence pâte à modeler. Ses scènes three.js reposent sur de la géométrie générée. Dans les exemples du créateur, un agent a consacré 3–21 minutes par scène, tentatives échouées comprises. La version 1.5 a ajouté des autocollants.  
Source : https://github.com/fournarin/claymation

**BenchAuditor vérifie si le correcteur mesure bien la tâche annoncée.**

BenchAuditor compare l'énoncé d'un benchmark à son code de notation et retrace les scores dans des exécutions existantes. L'équipe derrière Benchmarks' Last Exam n'indique aucun taux de détection ni de fausses alertes. Un relecteur doit encore examiner chaque piste.  
Source : https://github.com/Benchmarks-Last-Exam/BenchAuditor

**Open Maker transforme des descriptions en modèles 3D paramétrables.**

Open Maker permet à un agent de programmation de produire des modèles de CAO ajustables et d'exporter des fichiers STL, 3MF et STEP. La version 0.2.0 est parue le 27 décembre. Cette version bêta ne comporte pas de vérifications de charge ni d'épaisseur de paroi, et les compilations de bureau ne sont pas signées.  
Source : https://github.com/afterlight-engineering/open-maker

**Etch enregistre la mémoire des agents de programmation sans appel de modèle à chaque action.**

Etch enregistre les sessions de programmation selon des règles fixes et y effectue des recherches à l'aide d'un modèle de plongement local. Son auteur rapporte 1,2 ms par crochet et un rappel sur 32 des 36 questions, contre 34 pour claude-mem. Cette pré-alpha écrite en Blood est apparue le 28 décembre.  
Source : https://github.com/francogalfre/etch

**OpenPersonGS reconstruit une silhouette 3D statique à partir d'une seule photographie.**

OpenPersonGS reconstruit une personne orientable à partir d'une seule image sur une RTX 3090. Huit étapes de rendu et d'inspection produisent jusqu'à 1,63 million de splats gaussiens. Le résultat est statique et les parties non visibles du corps sont déduites. Son créateur indique que le développement a consommé une semaine entière de quota Codex.  
Source : https://github.com/justianbuilds/OpenPersonGS

**Reflection annonce une empreinte mémoire réduite pour Beam.**

Reflection affirme que des poids Beam en précision réduite passent de 934 Gio à 469 Gio ou environ 274 Gio, tout en conservant 99,93 % ou 98,98 % du score médian d'origine sur 22 tests. L'entreprise fait état d'un contexte d'un million de tokens sur quatre GPU B300. Ces travaux ont associé Nvidia et les mesures émanent du fournisseur.  
Source : https://thenextweb.com/news/reflection-ai-beam-inference-four-b300-gpus

## À lire

**Des développeurs décrivent le travail qui reste une fois que l'agent a écrit le code.**

L'ingénieur de DeepSeek Liu Shengyu décrit un glissement de l'écriture de noyaux vers la revue d'exécutions d'agents et la préparation de données d'entraînement. Il s'attend à une automatisation encore plus poussée et explique rester pour les idéaux du laboratoire. Ce texte reflète le point de vue d'un seul salarié.

Un développeur anonyme plaide pour un refus collectif de l'IA générative et décrit des menaces sur son lieu de travail. Il s'agit d'un argumentaire politique fondé sur une expérience individuelle, sans décompte d'emplois supprimés.

Deux fils de discussion de développeurs rapportent des expériences très contrastées de satisfaction et d'accumulation du travail de maintenance. Un contributeur comptant 15 ans d'expérience dans le logiciel a évoqué son épuisement. Ces fils publiés pendant les fêtes reposent sur des témoignages auto-sélectionnés.  
Sources : https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer, https://news.ycombinator.com/item?id=51093131, https://foal.neocities.org/post/llm_programming, https://news.ycombinator.com/item?id=51083345, https://news.ycombinator.com/item?id=51092820, https://news.ycombinator.com/item?id=51088098

**Des mathématiciens s'interrogent sur ce que les revues devraient valoriser à mesure que l'IA progresse.**

Simon Machado a relevé le mot « conjecture » dans 11,8 % des titres de cinq revues mathématiques majeures entre 2020 et 2025, contre 0,8 % dans les années 1950. Il soutient que la valorisation des problèmes nommés a contribué à en faire des cibles pour les laboratoires d'IA. Les comptages d'OpenAlex suivent la formulation et ne permettent pas de distinguer l'évolution de la recherche de sa présentation.

John McCarthy propose un seuil de publication d'environ 1 000 heures de travail humain. Il s'appuie sur sa propre carrière d'environ 100 articles de mathématiques et ne propose aucun moyen de vérifier les heures. Des lecteurs objectent que cette règle pénaliserait les chercheurs rapides ou en début de carrière.  
Sources : https://proofsandprompts.com/2026/12/23/who-turned-mathematics-into-a-benchmark/, https://proofsandprompts.com/2026/12/22/one-thousand-hours/

**vLLM Ascend a rapproché ses points d'accroche matériels des opérations individuelles.**

L'équipe vLLM Ascend a déplacé les substitutions matérielles de processus entiers vers des opérateurs et des couches individuels. Son tableau couvre plus de 30 briques de base, permettant à des dizaines de fichiers de modèles de partager une même implémentation d'attention. Ce récit d'ingénierie décrit l'architecture et les vérifications de compatibilité sans comparaison de performances indépendante.  
Source : https://vllm.ai/blog/2026-12-28-vllm-ascend-hardware-plugin

**Un sondage auprès de développeurs révèle une nostalgie du travail d'avant ChatGPT.**

Sur 1 426 répondants au sondage de Cassidy Williams, 1 125 préféraient un retour au secteur d'avant ChatGPT. Parmi 718 commentaires, 31,2 % évoquaient le savoir-faire, le plaisir ou l'identité professionnelle. Les participants se sont auto-sélectionnés ; l'adhésion variait de 95,7 % parmi les visiteurs venus de Mastodon à 67 % sur LinkedIn, et Cassidy Williams a utilisé l'IA pour regrouper les commentaires.  
Source : https://cassidoo.co/post/pre-llm-world-survey/

## Hacker News

**Un chercheur décrit un recoupement d'idées et précise que la causalité n'est pas prouvée.**

Le biologiste computationnel Martin Steinegger a indiqué à Yonhap que des messages d'employés d'Anthropic recouvraient des idées dont il avait discuté avec Claude. Il précise ne pas pouvoir établir de lien de causalité. Les lecteurs ont débattu pour savoir si une coïncidence ou une utilisation de données expliquait la situation, et aucune réaction de l'entreprise n'était disponible.  
Sources : https://news.ycombinator.com/item?id=51086611, https://twitter.com/centendwiz/status/2137249654743941211, https://www.yna.co.kr/view/AKR20261224165100017

**Des développeurs débattent du coût d'un départ de Claude.**

Une campagne baptisée DeClaude a amené des développeurs à expliquer avec quelle facilité ils peuvent changer de modèle de programmation. Plusieurs ont jugé la transition aisée, tandis que d'autres ont souligné la lenteur des entreprises. Le fil de discussion ne contient aucun chiffre sur les départs.  
Sources : https://news.ycombinator.com/item?id=51093837, https://de-claude.net/

**Hinton plaide pour un accès plus strict aux modèles puissants.**

Geoffrey Hinton a déclaré à ABC News qu'il s'attendait à un grave accident lié à l'IA et qu'il était favorable à un accès plus restreint aux poids puissants ainsi qu'aux tests préalables à la sortie. Des lecteurs se sont demandé si une restriction américaine fonctionnerait ailleurs ou concentrerait le pouvoir. Sa prévision et ses orientations politiques relèvent d'opinions personnelles.  
Sources : https://news.ycombinator.com/item?id=51090253, https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban

**Une bibliothèque Lean a fourni des milliers de démonstrations pour la preuve de théorèmes.**

Des auteurs ont entraîné un modèle sur 8 058 démonstrations Lean vérifiées et rapportent que Qwen3.8-27B est passé de 39,34 % à 70,49 % sur miniF2F et de 8,60 % à 22,04 % sur ProofNet, avec quatre tentatives par théorème. Ces résultats concernent des benchmarks formels. Les lecteurs ont divergé sur la portée de ces gains au-delà de ce cadre.  
Sources : https://news.ycombinator.com/item?id=51080492, https://arxiv.org/abs/2612.32252

**Un joueur de club a battu deux modèles sur dix parties d'échecs.**

Un joueur classé autour de 2100 a battu GPT-6.2 Astra 3–2 et Claude 5–0. Claude a répété trois fois un même coup illégal. Dix parties, des réglages de raisonnement différents et un dispositif qui ne conservait pas le raisonnement d'un coup à l'autre limitent la comparaison.  
Sources : https://news.ycombinator.com/item?id=51083908, https://alexandershov.github.io/playing-chess-with-astra-and-fable/

## YouTube

**Hugging Face présente l'analyse de réponses en flux dans Transformers.js.**

Hugging Face montre comment Transformers.js 4.4 utilise les modèles de tokeniseur pour scinder les réponses en flux continu en raisonnement, réponses et appels d'outils sur Gemma, Qwen et LFM. La description de la vidéo publiée par l'éditeur évoque des gains de performances sans chiffres et n'identifie pas de présentateur.  
Source : https://www.youtube.com/watch?v=9P0eQm-Jxcc

## En bref

**Les autorités européennes et des distributeurs examinent les autorisations et le consentement.**

La Financial Conduct Authority britannique déconseille de partager des mots de passe bancaires avec des agents. Dans une enquête hypothétique auprès de près de 700 adultes, environ un sur huit laisserait un agent investir 100 livres sterling sans approuver chaque opération. Cette recommandation ne crée aucune règle nouvelle.

Le centre des consommateurs de Basse-Saxe a contesté les conditions d'utilisation de Muse de Meta, notamment la responsabilité relative aux données d'autres personnes figurant dans les messages et les contacts. Sa mise en demeure pourrait conduire à une action en justice. Aucun tribunal n'a statué et aucune réponse de Meta n'était disponible ; certains comptes rendus contestent une partie de la lecture du centre.

GrandVision a annoncé que ses enseignes néerlandaises retireraient les lunettes IA de Meta après qu'un tribunal a jugé le témoin d'enregistrement insuffisant. Meta prévoit de contester cette décision. Une association de patients malvoyants a averti que les personnes aveugles et malvoyantes pourraient perdre une aide à la lecture.  
Sources : https://kelo.com/2026/12/28/uk-watchdog-tells-consumers-not-to-share-bank-details-with-ai-agents/, https://britbrief.co.uk/business/consumers/fca-warns-brits-to-stay-in-control-with-ai-money-agents.html, https://thenextweb.com/news/meta-muse-terms-germany-consumer-group-legal-warning, https://nltimes.nl/2026/12/28/pearle-grandoptical-remove-meta-glasses-dutch-court-ban

**Des chercheurs et OpenAI se disputent la portée d'une enquête sur un incident.**

Reuters rapporte que sept chercheurs ont fourni des déclarations sous serment en réponse à des demandes d'enquête contraignantes dans le cadre du procès mené par quatre États. D'anciens employés ont critiqué la manière dont OpenAI a examiné un incident antérieur. OpenAI conteste ces récits ainsi que les limites prêtées à son examen. Il s'agit de déclarations contestées.  
Source : https://kelo.com/2026/12/28/former-openai-anthropic-researchers-detail-effort-to-lower-safety-standards-court-documents-show/

**Pékin a réitéré son avertissement sur la législation américaine relative aux puces.**

Le ministère chinois des Affaires étrangères a exhorté le 28 décembre les États-Unis à abandonner leur législation sur le contrôle des exportations de puces et a averti de contre-mesures. Il n'a cité aucune mesure précise et a repris sa position de la semaine précédente.  
Source : https://www.fmprc.gov.cn/mfa_eng/xw/fyrbt/202612/t20261228_12087572.html

**Un avis du Pentagone retire le fabricant de mémoire CXMT d'une liste d'entreprises militaires.**

Le Pentagone a retiré le fabricant de DRAM CXMT d'une liste d'entreprises militaires chinoises à la suite d'une décision judiciaire de procédure concernant une autre société. L'avis autorise une réinscription et laisse intacte une restriction distincte en matière de marchés publics. Il ne se prononce pas sur l'existence de liens militaires.  
Sources : https://www.federalregister.gov/public-inspection/2026-26493/removal-of-designated-chinese-military-company, https://casrai.org/news/pentagon-removes-cxmt-1260h-list-2026
