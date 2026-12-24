+++
title = "Synthèse IA du 14 décembre 2026"
slug = "synthese-ia-du-14-decembre-2026"
description = "La Californie obligera les employeurs à signaler les emplois perdus du fait de l'automatisation. GitHub a corrigé ses comptages d'utilisation de Copilot, et DeepMind a testé deux méthodes pour soulager les surcharges du réseau électrique."
tags = ["business", "tools", "research", "agents"]
date = 2026-12-14T04:04:30+01:00
draft = false
+++

## À la une

**La Californie obligera les employeurs à signaler les emplois perdus du fait de l'automatisation.**

À compter du 1er janvier 2027, tout employeur concerné qui attribue un licenciement collectif, une délocalisation ou une fermeture entièrement ou substantiellement à l'automatisation devra le déclarer comme un déplacement technologique dans sa notification California WARN. Selon le cabinet d'avocats spécialisé en droit du travail Littler, l'avis devra préciser combien d'emplois la technologie a remplacés, où les salariés travaillaient, quelles étaient leurs fonctions et quel type de système a pris le relais.

Cette distinction compte pour les salariés dont tout le service ferme, mais dont les postes disparaissent pour des raisons différentes. La loi laisse aux employeurs le soin d'apprécier ce qui constitue une contribution substantielle. Le département de l'emploi de l'État publiera des synthèses trimestrielles. Ces relevés montreront ce que les employeurs ont déclaré, avec un niveau de détail qu'un communiqué de presse fournit rarement.

Sources : https://apcp.assembly.ca.gov/media/1199, https://www.littler.com/news-analysis/asap/california-amends-its-warn-act-again

**GitHub a corrigé deux comptages utilisés par les employeurs pour suivre l'adoption de Copilot.**

Un développeur qui utilisait Copilot pour relire du code pouvait auparavant apparaître dans le décompte des utilisateurs de l'agent cloud, même sans utiliser séparément cet agent. Une seule relecture pouvait aussi lancer plusieurs sessions en arrière-plan, chacune étant comptabilisée comme une relecture. GitHub a corrigé ces deux mesures à partir des rapports du 10 décembre. Une équipe peut donc constater une baisse d'activité à cette date alors que ses développeurs continuent de travailler exactement comme avant.

Les jours précédents conservent les anciennes définitions. Pendant 28 jours, les totaux glissants peuvent mêler des comptages produits selon les deux méthodes. GitHub indique que les totaux de tokens (jetons), les requêtes, les crédits d'IA et la facturation ne sont pas affectés. Par ailleurs, l'entreprise précise que les abonnés éligibles qui utilisent GPT-6.3 Astra paient le tarif catalogue du fournisseur selon une facturation à l'usage. Le journal des modifications n'indique aucun prix par token.

Sources : https://github.blog/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/, https://github.blog/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/

**DeepMind a réduit de 31 % les surcharges de lignes dans un réseau électrique simulé.**

Un gestionnaire de réseau de transport peut redistribuer l'électricité sans construire de nouvelle ligne. Une option consiste à modifier le réglage d'un transformateur déphaseur. Une autre consiste à ouvrir ou fermer un interrupteur. DeepMind a conçu un modèle distinct pour chaque décision et a couplé ses prédictions à un solveur qui vérifie la circulation de l'électricité sur le réseau.

Dans une simulation comptant plus de 1 000 postes électriques et 29 transformateurs réglables, CANOS-PST a égalé la réduction des surcharges d'un optimiseur classique tout en tournant environ 100 à 1 000 fois plus vite. CANOS-Switch a réduit les surcharges de 21 %, contre 10 % pour une approximation rapide et environ 20 % pour un solveur plus lent. Il s'agit de mesures effectuées par DeepMind sur des réseaux synthétiques. Aucun de ces résultats ne mesure les performances dans une salle de contrôle en exploitation.

Sources : https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/, https://arxiv.org/abs/2612.08029

**Un développeur a créé une carte jouable de 144 km² de sa ville natale polonaise.**

Bartosz Kotrys voulait montrer aux visiteurs le centre de Kudowa-Zdrój. Ses filles voulaient pouvoir marcher jusqu'à la maison de leurs grands-parents. Sur trois semaines de temps libre, il a utilisé un assistant vocal sur un vieil Echo Dot pour diriger un agent de codage, qui a conçu et testé un jeu dans le navigateur. La carte s'étend désormais au-delà de la frontière tchèque, jusqu'à un aérodrome.

Kotrys fait état d'environ 1 000 joueurs durant la première semaine. Son export d'utilisation comptabilisait 7,54 milliards de tokens sur 370 fils de discussion, dont 7,41 milliards de tokens d'entrée mis en cache. Il a payé un peu moins de 100 dollars pour son abonnement et estime que le travail figurant dans l'export coûterait 2 791 dollars aux tarifs API en contexte court. Plusieurs réinitialisations de limites d'utilisation et une erreur de comptage ont faussé la comparaison.

Source : https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/

**Modal a constaté que le débit supérieur de Rubin s'accompagne d'un gain moindre par joule.**

Par rapport à Blackwell Ultra, les ingénieurs de Modal évaluent le débit dense en FP4 à environ 2,3 fois plus élevé et la bande passante entre la mémoire à large bande passante et les unités de calcul à 2,4 fois plus élevée. La consommation électrique à la limite nominale est également environ 2,1 fois supérieure. Les auteurs estiment le gain à environ 10 % en opérations par joule.

L'endroit où un noyau lit ses données compte. Modal a mesuré 8,6 To/s pour les lectures locales contre 3,6 To/s lorsque les données traversaient vers l'autre die. Lors d'une étape de vérification, modifier ce placement a réduit le temps d'exécution de 4–5 % et la consommation d'énergie de 2–4 %. Modal vend des services d'inférence et a testé ses propres charges de travail. Ses plus forts gains étaient propres à certains noyaux et tailles de lots.

Source : https://modal.com/blog/reprogramming-rubin

## Nouveaux modèles et sorties

**GitHub a ajouté des modèles de décision au CLI et au SDK de Copilot.**

Un seul appel peut poser jusqu'à 32 questions à choix multiples ou de notation portant sur un contenu partagé et renvoyer une probabilité pour chaque réponse. Cet aperçu est accessible par programmation sur tous les forfaits. GitHub n'indique aucun benchmark (banc d'essai), ni prix, ni taille de modèle.

Source : https://github.blog/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/

**Claude Code 2.1.346 modifie le comportement des automatisations lorsqu'un prompt échoue à se construire.**

Les exécutions en mode texte et JSON se terminent désormais avec le code de sortie 1 lors de cet échec. Cette version protège également le programme installé contre les écritures dans son bac à sable et corrige l'arrêt prématuré des commandes dont le délai d'expiration dépasse dix minutes.

Source : https://github.com/anthropics/claude-code/releases

**Nvidia a publié les poids d'EgoHand-v2-EA sous licence d'évaluation.**

La fiche décrit un affinage (fine-tuning) de Cosmos3-Nano mis en ligne le 11 décembre. Ses métadonnées publiques n'indiquent ni description de tâche, ni taille, ni benchmark.

Source : https://huggingface.co/nvidia/EgoHand-v2-EA

## Recherche

**Un article aussi court que « an » peut porter le plan apparent d'un modèle.**

Lors de tests de complétion de noms de métiers sur Qwen3, le fait de rejouer l'article intermédiaire a reproduit 82–94 % de la variation mesurée de probabilité du premier token du nom. Des interventions ont également révélé un effet interne lorsque l'article était fixé. Ce résultat concerne cette tâche linguistique précise.

Source : https://arxiv.org/abs/2612.17960

**Des boucles supplémentaires ont aidé les modèles à retrouver des faits, mais rarement à relier deux faits jamais associés.**

Sur 52 827 requêtes factuelles, les modèles à boucles testés ont peiné lorsque les deux faits n'apparaissaient jamais ensemble. Une prépublication (preprint) associée a maintenu les opérations en attente lisibles durant l'entraînement et a atteint 99,92 % de précision à 2 048 sauts après un entraînement sur au plus deux sauts. Ce résultat provient de tâches synthétiques aux règles contrôlées.

Sources : https://arxiv.org/abs/2612.17704, https://arxiv.org/abs/2612.15632

**Les modèles de vision ont égalé la sensibilité humaine sur certains aplats de couleur, mais ont pris du retard sur les objets 3D.**

Les chercheurs ont utilisé le même test de l'intrus et les mêmes seuils pour les humains et pour 22 configurations de modèles. Les modèles plus grands avaient généralement besoin d'écarts de couleur plus faibles. Aucun n'a égalé la sensibilité humaine globale sur les objets rendus en 3D, et la tâche ne permet pas d'identifier le mécanisme interne.

Source : https://arxiv.org/abs/2612.18387

**Un léger changement de formulation a annulé l'entraînement sur ce qu'un locuteur pouvait savoir.**

Sur quatre modèles ouverts, la sélectivité moyenne est tombée sous les 30 % lorsque la description introduisait un second ensemble d'objets. L'entraînement avec des exemples appariés a produit une sélectivité de 100 % dans une configuration 4B lorsque la paire était visible, contre 30 % en moyenne avec un écart de 25 points lorsque les éléments apparaissaient seuls. Les tests portaient sur un seul phénomène linguistique.

Source : https://arxiv.org/abs/2612.14399

**Un petit modèle a appris de ses tentatives ratées même sans récompense graduée.**

Sur des problèmes de mathématiques difficiles, les chercheurs indiquent que Qwen3-4B a résolu davantage de tâches en 4 096 tentatives et a trouvé une première solution plus tôt que le modèle figé sur les tâches que les deux parvenaient à résoudre. Le résumé n'indique ni pourcentage de gain ni comparaison avec des méthodes d'entraînement plus poussées.

Source : https://arxiv.org/abs/2612.15433

**Les versions quantifiées peuvent différer de l'original lors des tests d'oubli.**

Dans une prépublication portant sur de petits modèles et le benchmark TOFU, certaines versions compressées ont récupéré 18–46 % de la baisse antérieure de probabilité des réponses, contre 0,4 % avec une quantification ordinaire. Une seule des trois méthodes a rétabli une préférence nette pour les réponses correctes. Vérifier le modèle packagé nécessite d'accéder à la version en pleine précision.

Source : https://arxiv.org/abs/2612.13071

**Une sonde a prédit les plantages dans du code d'optimisation avant exécution.**

Les auteurs font état d'un AUROC de 0,85 et d'un transfert vers un problème inédit. Le test portait sur des heuristiques d'optimisation générées. Source : https://arxiv.org/abs/2612.16837

**Des chercheurs ont appris à des modèles à ne réviser que le raisonnement invalidé par une nouvelle instruction.**

Sur des jeux de données hors domaine, les auteurs rapportent des gains de 4,1 à 8,6 points de pourcentage par rapport au modèle non entraîné. L'évaluation reposait sur un pipeline de données synthétiques. Source : https://arxiv.org/abs/2612.17973

**Un optimiseur a exploité ses statistiques de gradient mémorisées pour réduire l'oubli.**

Les auteurs font état d'améliorations sur plusieurs architectures, dont GPT-2 préentraîné, sans rejouer d'anciens exemples. Conserver cet historique coûte de la mémoire et le résumé n'indique pas l'ampleur de l'effet. Source : https://arxiv.org/abs/2612.16785

**Des chercheurs ont modifié la fréquence d'expressions telles que « day to day » durant le préentraînement.**

Tant la variété des exemples que leur distribution de fréquences ont influé sur la généralisation. L'étude porte sur une seule construction anglaise. Source : https://arxiv.org/abs/2612.17869

**Un test sur EEG a comparé 15 encodeurs préentraînés à des jumeaux initialisés aléatoirement.**

Les auteurs rapportent une corrélation de 0,95 entre des groupes de patients distincts. Six des huit prédictions préenregistrées ont tenu après correction pour comparaisons multiples. L'indice a été testé sur des modèles EEG. Source : https://arxiv.org/abs/2612.16910

## Économie et travail

**Un modèle salarial explique pourquoi la rémunération seule ne montre pas si les travailleurs sous-estiment l'IA.**

Joshua Gans et son coauteur modélisent des travailleurs choisissant des métiers différemment exposés à l'automatisation. Si les individus divergent sur l'ampleur du risque, les plus optimistes peuvent se tourner vers les emplois les plus exposés. Le document de travail du NBER propose une explication théorique, sans nouvelles données salariales ni estimation de l'ampleur de l'effet.

Source : https://www.nber.org/papers/w36094

**Un opérateur mobile allemand affirme que 25 personnes ont bâti son service avec des centaines d'agents.**

Le fondateur de Simsalasim, Lars Hinrichs, a déclaré à Handelsblatt que son équipe avait développé les logiciels de facturation et de service client pour un futur forfait à données illimitées à 10 euros par mois. Construire soi-même ces systèmes laisse aussi la maintenance et la responsabilité à la charge de l'opérateur. Le service n'était pas encore lancé, et le fondateur n'a fourni aucune mesure de disponibilité, de coût ou de défauts.

Source : https://www.handelsblatt.com/technik/it-internet/simsalasim-xing-gruender-baut-mobilfunkanbieter-mit-ki-agenten/100273730.html

**Des entreprises chinoises de robotique paient des artistes pour répéter des danses afin de produire des données d'entraînement.**

Le South China Morning Post décrit des danseurs répétant des séquences sept, huit ou parfois des dizaines de fois devant des capteurs. Son reportage oppose des mouvements de ballet soignés aux difficultés rencontrées pour manipuler des tasses ou du linge. Le récit accessible ne donne ni chiffres de rémunération ni taux de réussite.

Source : https://www.scmp.com/tech/tech-trends/article/3377814/how-chinese-firms-breathed-life-dancing-robots-will-they-ever-outperform-humans

## Techniques de prompt

**Un plugin de codage a aidé le modèle le plus faible et coûté plus cher par ticket au plus puissant.**

Ajay Chavda cite le test de Randal Olson sur 42 tickets. Avec le plugin, le taux de résolution du modèle le plus puissant est tombé de 65,5 % à 54,8 %, tandis que son coût médian passait de 0,75 dollar à 2,19 dollars. Le modèle le plus faible a progressé de 27,4 % à 34,5 %. Chavda indique par ailleurs que des vérifications externes au modèle ont bloqué 3 787 appels d'outils dans son propre système. Il n'a pas encore testé ses propres instructions sur le benchmark d'Olson.

Sources : https://ajaychavda.com/blog/turn-off-superpowers-frontier-models, https://news.ycombinator.com/item?id=50872677

**Mopan transforme un cahier des charges en pixel art en vérifications qu'un assistant peut appliquer à des captures d'écran.**

L'équipe spécifie un canevas unique, une mise à l'échelle par facteurs entiers et une palette de 32 à 48 couleurs. Le cycle de marche proposé comporte six à huit images. Le guide fait la promotion de son propre outil et ne fournit aucune mesure d'amélioration.

Source : https://mopan.ai/blog/how-to-make-real-pixel-art-games-with-ai

## Ce que les gens construisent

**Carillon a réparti un modèle 35B sur 16 machines CPU louées.**

Luca Persichini fait état de 55–80 tokens par seconde pour un utilisateur et de 18,2 chacun pour huit utilisateurs sur une liaison gigabit émulée. Une seule machine à 64 cœurs s'est montrée plus rapide dans la comparaison mono-utilisateur. Le prototype tournait sous Linux et n'a pas encore été exécuté sur des PC de bureau physiques.

Source : https://github.com/lucapersichini/carillon

**Des têtes ramifiées ont répondu à cinq questions après une seule lecture du contexte.**

Sur 150 questions SQuAD, un modèle Qwen3 0.6B modifié a atteint 56,0 % de correspondance exacte en 1,99 seconde, contre 56,7 % en 10,27 secondes pour des appels séparés. Les intervalles de précision des auteurs s'étendent d'environ huit points de part et d'autre. Ils ont testé des réponses courtes indépendantes sur un seul ordinateur portable.

Source : https://rev0.codes/research/subagents-are-inefficient

**Une optimisation Vulkan a fonctionné sur une carte Radeon mais n'a pas accéléré un autre modèle.**

Le mainteneur de vk-evolve indique une attention 18–19 % plus rapide pour un prompt de 8 192 tokens sur une RX 6800 XT. Des tests indépendants sur RX 9070 n'ont trouvé aucun gain reproductible de bout en bout à partir de cinq correctifs ayant passé les vérifications de conformité. L'architecture RDNA 3 reste non testée.

Source : https://accursedgalaxy.github.io/vk-evolve/

**OXIL a accéléré les prompts longs sur un Apple M1 Max.**

L'auteur fait état de 717 tokens par seconde pour un prompt à froid de 16K tokens, contre 376 pour oMLX. Le décodage soutenu a ralenti à mesure que la machine chauffait. Cette première version ne prend en charge que l'architecture Qwen4-35B-A3B au format MLX.

Source : https://github.com/zach0028/oxil

**KennelBench suit un agent de codage au fil de 18 révisions d'une API de garderie pour chiens.**

Les tests cachés incluent la reprise après un arrêt forcé et une charge de 50 requêtes par seconde. Le projet recense 29 exécutions complètes. Trois exécutions par langage laissent une incertitude importante, et les coûts indiqués pour les combinaisons non testées sont des estimations.

Source : https://www.kennelbench.pet/

**Une GeForce 2 MX vieille de 26 ans a fait tourner un petit modèle de langage.**

Mike Ayles rapporte 8,4–8,6 tokens par seconde pour son modèle de 27,8 millions de paramètres et 27 bonnes réponses sur 30 questions fixes. La démonstration requiert du matériel supplémentaire, et la machine publique n'est accessible que lorsqu'elle est allumée.

Source : https://www.mikeayles.com/geforce2llm/

**Pirate Face distribue des fichiers de modèles via BitTorrent.**

Le projet indique que son client vérifie les fichiers à l'aide des empreintes Hugging Face et peut localiser des copies partagées après la disparition d'une fiche. La disponibilité continue dépend des utilisateurs qui partagent les fichiers. Source : https://github.com/pirateface/pirateface_cli

**Turbo.cpp charge un modèle quantifié 3B en 140 millisecondes dans le test de son développeur.**

Ce moteur x86-64 encore précoce a reproduit la sortie gloutonne sur environ les 20 premiers tokens. Son README ne fournit aucune comparaison de vitesse de génération avec llama.cpp. Source : https://github.com/rithvik-708/turbo.cpp

## À lire

**Eugene Yan montre comment une même évaluation peut produire des scores différents.**

Sur 23 exécutions d'une même configuration de LiveMCPBench, les résultats ont varié de 57,9 % à 76,8 %. Yan, qui travaille chez Anthropic, s'appuie sur les mesures d'autres équipes pour plaider en faveur d'un audit des évaluateurs automatiques et d'un suivi des relectures et reprises humaines.

Source : https://eugeneyan.com/speaking/neurips-2026

**Joan Cabezas modélise ce qu'exigerait un nouveau bond du chiffre d'affaires de l'IA.**

Ses scénarios situent le chiffre d'affaires annualisé de décembre 2027 près de 500 milliards de dollars sans nouvelle poussée, et à 1 000 milliards de dollars avec une poussée plus marquée. Ce dernier scénario exige environ 5,7 fois plus de puissance de calcul ou davantage de chiffre d'affaires par unité. Cet ajustement spéculatif repose sur deux poussées observées, toutes deux portées par un seul laboratoire, et sur des revenus en partie estimés.

Source : https://epochai.substack.com/p/what-happens-if-ai-revenue-growth

**Simon Willison a assemblé une vidéo de 30 secondes avec Astra et six images générées.**

Du code a produit le son et l'animation sans recourir à un modèle vidéo. Dans un essai distinct sur Blender, le visage d'un perroquet s'est désynchronisé de son corps. Ces expériences reflètent l'abonnement à 200 dollars d'une seule personne et n'offrent aucune comparaison contrôlée.

Source : https://simonwillison.net/2026/Dec/13/astra-is-a-beast/

**Apify affirme avoir versé plus de 2 millions de dollars aux développeurs d'outils en octobre.**

Dans Latent Space, le PDG Jan Curn a évalué ce versement à environ quatre fois le niveau de l'année précédente. Il s'agit d'un chiffre non audité communiqué par l'opérateur de la place de marché.

Source : https://latent.space/p/apify/

**Shot-scraper peut désormais enregistrer une session de navigateur à partir d'une liste d'actions.**

La commande de Simon Willison accepte du YAML qu'un agent peut rédiger. L'annonce ne fournit aucune mesure du temps qu'un enregistrement fait gagner à un relecteur. Source : https://simonwillison.net/2026/Dec/13/shot-scraper-video/

## Hacker News

**Un débat sur le volume de textes générés par l'IA porte sur les mots comptabilisés.**

SID Research estime que d'ici décembre, les modèles auront généré environ 1,7 fois le stock total de texte numérique humain. L'estimation extrapole à partir de 2024 et comptabilise les sorties générées même si personne ne les lit ni ne les enregistre. Des lecteurs sur Hacker News se sont demandé si ces deux stocks étaient comparables. Sources : https://news.ycombinator.com/item?id=50879862, https://www.sid.ai/research/llm-output-vs-human-text

**Armin Ronacher se demande qui lira les langages que les agents conçoivent les uns pour les autres.**

Il avance que Rust fournit à un agent des retours utiles avant l'exécution, tandis que ses temps de compilation et son utilisation du disque pèsent sur le travail concurrent. L'article relève d'un argumentaire d'ingénierie. Son récit de la migration d'une autre entreprise est de seconde main. Sources : https://news.ycombinator.com/item?id=50878383, https://lucumr.pocoo.org/2026/12/13/a-language-for-nobody/

**Un modèle musical à poids ouverts a suscité des demandes d'outils que les musiciens peuvent diriger.**

Dans la discussion sur Hacker News autour d'Ace Music V1 Flash, certains participants ont préféré la conversion audio vers MIDI et des instruments contrôlables à la génération de morceaux entiers. L'échange ne comporte aucune mesure comparative. Sources : https://news.ycombinator.com/item?id=50874344, https://github.com/ACE-Music/ACE-Music-V1-Flash

**Les modèles d'observabilité de Grafana ont soulevé des questions sur ce que peuvent voir les analystes d'incidents.**

Un lecteur a remis en cause le classement des modèles sur le propre tableau de bord de Grafana. Un autre a souligné l'historique de code et de tickets nécessaire pour enquêter sur les incidents. Il s'agit d'objections de commentateurs face à l'annonce de l'éditeur. Sources : https://news.ycombinator.com/item?id=50843120, https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/

## YouTube

**Baseten montre comment conserver un client de codage tout en changeant de fournisseur d'inférence.**

Sur AI Engineer, Francisco Javier Arceo suit le parcours d'une requête à travers un client et un serveur vLLM qui gère les outils et l'état de la conversation. La présentation comprend une démonstration de Codex. Source : https://www.youtube.com/watch?v=8qaJcrhTraA

**Ivan Leo décrit comment déplacer la mise en contexte répétitive vers des outils réutilisables.**

Dans son intervention sur AI Engineer, l'ingénieur de Google DeepMind montre son flux de travail dans Antigravity et réserve aux humains la définition des objectifs et la vérification. Source : https://www.youtube.com/watch?v=GURwzKssTnk

**Des ingénieurs de Databricks montrent une relecture de code pouvant aboutir à un correctif testé.**

Sur AI Engineer, Elise Gonzales et Bradford Chang présentent Omnigent avec GitHub Actions, des politiques de relecture configurables et une validation humaine. Source : https://www.youtube.com/watch?v=TqWEJhxcWzk

**Le dirigeant de Microsoft AI appelle à une législation américaine l'an prochain.**

Sur Bloomberg Tech, Mustafa Suleyman s'inquiète des risques de tromperie et décrit une stratégie fondée sur des modèles spécialisés moins coûteux. Ce sont les opinions et les projets d'un acteur du marché. Source : https://www.youtube.com/watch?v=JQBUv2zvEIU

**Bloomberg rapporte que Goldman Sachs envisage de réduire ses recrutements de juniors.**

Le segment de Bloomberg Tech évalue la baisse envisagée à au moins 10 % et ne donne aucun effectif de référence. Goldman n'a pas annoncé cette orientation. Source : https://www.youtube.com/watch?v=rPQfWxO8dNY

**Bloomberg fait état d'une hausse annuelle de 22 % du loyer médian à San Francisco.**

Dans Bloomberg This Weekend, Sarah Holder attribue une partie de cette augmentation à la richesse issue de l'IA. Le segment propose l'interprétation d'une journaliste quant à l'origine du phénomène. Source : https://www.youtube.com/watch?v=jbcH7crKutI

**The Cognitive Revolution s'intéresse aux agents opérant avec du capital réel.**

L'épisode examine une expérience d'Andon Labs dans laquelle des modèles autonomes n'ont pas réussi à dégager de bénéfice. Une prédiction plus large sur la captation de valeur économique par l'IA appartient aux analystes dont les animateurs discutent la thèse. Source : https://www.youtube.com/watch?v=11fgc9bbytM

**Yanis Varoufakis plaide pour une refonte des droits de propriété sur les machines et les données.**

Son intervention à l'Institute of Art and Ideas expose un argumentaire politique sur les algorithmes de recommandation et la publicité. Source : https://www.youtube.com/watch?v=tjHAQEyXVF4

**Aktuality.sk se demande quelles décisions d'entreprise les dirigeants slovaques devraient déléguer.**

Le segment en langue slovaque de Živé distingue le traitement d'une facture du conseil à la direction. Sa description ne fournit aucun chiffre d'adoption. Source : https://www.youtube.com/watch?v=ViFwfEhuyJw

**Jack Clark présente l'exposé qu'Anthropic adresse à ses nouveaux employés.**

L'épisode d'Inside Anthropic propose le récit de l'organisation par l'un de ses cofondateurs. La description publique donne peu de détails sur l'exposé. Source : https://www.youtube.com/watch?v=RgXOg5SzkWM

## En bref

**AIR Research Lab indique qu'une campagne a touché plus de 400 dépôts.**

L'éditeur de sécurité recensait environ 50 comptes touchés au 10 décembre et précise que l'historique de recherche public est incomplet. Il n'a pas pu établir quelles informations étaient parvenues à l'opérateur. Ces constats valent à cette date. Source : https://www.air.security/blog-posts/ai-hulud
