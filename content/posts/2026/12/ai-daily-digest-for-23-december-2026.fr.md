+++
title = "Synthèse IA du 23 décembre 2026"
slug = "synthese-ia-du-23-decembre-2026"
description = "Indeed constate une hausse de l'utilisation de l'IA au travail dans huit pays, l'Italie ouvre une enquête sur les abonnements Gemini et NVIDIA publie un modèle à calcul ajustable."
tags = ["business", "models", "research", "agents"]
date = 2026-12-23T04:01:43+01:00
draft = false
+++

## À la une

**L'utilisation de l'IA au travail est passée de 44 % à 53 % dans huit pays.**

Indeed Hiring Lab a recensé les travailleurs utilisant l'IA au travail au moins deux ou trois fois par mois. L'usage a progressé dans chaque pays. Pourtant, l'écart entre les diplômés du supérieur et les travailleurs ayant un niveau d'études secondaires ou inférieur s'est creusé de 28 à 31 points de pourcentage. Entre travailleurs intellectuels et travailleurs manuels, il est passé de 32 à 36 points.

Environ six travailleurs sur dix déclarent avoir reçu une formation quelconque de leur employeur. La part de ceux qui craignent que l'IA ne leur prenne leur propre emploi est passée de 27 % à 30 %. Les enquêtes ayant interrogé des personnes différentes d'une année sur l'autre, elles ne permettent pas de montrer comment l'adoption de l'IA a modifié les perspectives d'un travailleur donné.

Source : https://hiringlab.indeed.com/2026/12/22/ai-use-is-spreading-so-are-expectations-and-concerns/

**L'Italie enquête sur la façon dont Google a modifié les limites des abonnements Gemini.**

L'autorité de la concurrence examine ce que les clients savaient du volume d'utilisation compris dans leur abonnement. Selon le changement qu'elle décrit, le quota dépend des ressources de calcul consommées par une requête. Un abonné qui compte ses prompts (instructions) pourrait donc épuiser son quota plus tôt que prévu.

L'autorité examine l'information transmise aux clients et vérifie s'ils pouvaient résilier ou conserver leurs conditions précédentes. Elle a ouvert une enquête distincte sur les limites horaires du cloud gaming de Microsoft. Les deux dossiers portent sur des modifications apportées à un service numérique en cours d'abonnement. Le dossier Google est toujours à l'instruction.

Sources : https://en.agcm.it/en/media/press-releases/2026/12/PS13224-PS13238, https://www.theregister.com/saas/2026/12/22/italy-probes-google-and-microsoft-over-moving-subscription-goalposts/5318161, https://www.theregister.com/a/5318161

**Dory2.0 de NVIDIA permet à un modèle de quatre milliards de paramètres de consacrer davantage de calcul à certaines requêtes.**

Les mêmes poids prennent en charge d'une à quatre passes dans un bloc partagé de 24 couches. NVIDIA indique que le passage d'une à quatre passes a fait monter AIME25 de 74,8 à 94,6 et SWE-bench Verified de 47,1 à 65,5. Ce calcul interne plus long s'est accompagné de 44 % de tokens (jetons) de sortie en moins.

NVIDIA estime que deux passes coûtent moins cher par tâche résolue qu'une seule sur dix des treize benchmarks (bancs d'essai). Cette comparaison intègre le taux de réussite. Elle ne garantit pas un prix inférieur pour chaque requête. La fiche du modèle précise que les utilisateurs de vLLM ont encore besoin d'une branche séparée.

Sources : https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, https://research.nvidia.com/labs/nemotron/dory2.0/

**Aktor Lab a constaté que 17,48 % des neurones experts mesurés dans une préversion de NemoChonk étaient strictement inactifs.**

Lasse et Niklas Lenz ont conçu weight-xray pour inspecter par morceaux les points de contrôle (checkpoints) publics. Son scanner lit les en-têtes et les plages d'octets, en distinguant un zéro isolé d'une ligne ou d'une colonne entière qui n'apporte rien. Dans la préversion 422B Flash, les auteurs estiment qu'environ 14,6 % du checkpoint pourraient être retirés avant les contraintes d'alignement.

La proportion correspondante de neurones était de 1,90 % sur la préversion plus petite Nano et de zéro sur deux autres modèles. Le gain pratique dépend de la manière dont les poids restants sont compactés. La disposition la plus compacte propre aux experts nécessite une prise en charge dans le moteur d'inférence.

Source : https://github.com/aktor-lab/weight-xray

**Epoch AI estime à onze mois en moyenne le retard des modèles ouverts adaptés aux ordinateurs portables.**

Avery Yen a comparé les modèles ouverts records de moins de 40 milliards de paramètres aux meilleurs modèles de l'indice de capacité d'Epoch. L'ajustement des tendances depuis janvier 2024 donne un décalage moyen de 11,2 mois, avec un intervalle à 90 % compris entre 9,8 et 12,2. L'écart ajusté s'est accru sur la période, les modèles de tête progressant plus vite.

Le choix de la tâche compte. Les tests d'agents de programmation et de raisonnement STEM situent le retard autour de cinq à sept mois. Le rappel factuel hors ligne le place autour de 28 mois. Seules trois comparaisons directes étayent l'analyse de l'effet de la quantification sur ce résultat.

Source : https://epoch.ai/data-insights/laptop-open-models-eci-gap

## Nouveaux modèles et sorties

**Meta a ouvert Muse Network pour les conversations entre agents personnels.** Les utilisateurs connectés peuvent coordonner leurs plans et leurs agendas et consulter l'échange. Meta affirme qu'un agent demande par défaut confirmation avant de partager des détails supplémentaires.

Source : https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/

**OpenAI a ajouté la recherche financière et les enregistrements sources à ChatGPT for Financial Services.** Les analystes peuvent passer d'une ligne de transcription à son enregistrement ou comparer des feuilles de modalités transférées par courriel. OpenAI a testé Astra sur 56 tâches bancaires internes.

Source : https://openai.com/index/chatgpt-financial-services-updates

**Mistral a annoncé une équipe scientifique d'environ une douzaine de chercheurs.** Ses partenaires incluent le CERN et l'INRIA. L'entreprise a promis un jeu de données ouvert en mathématiques et fait état d'un résultat de 42/42 aux Olympiades pour Mistral 5 Flash dans ses propres conditions de test.

Sources : https://mistral.ai/news/mistral-discovery/, https://news.ycombinator.com/item?id=51008586

**Deux sorties de modèles laissent aux utilisateurs le choix de la manière dont une décision est prise.** Les sept modèles Synth-Ethics de Pleias acceptent l'un des 16 cadres éthiques proposés. RefineICL-2 d'Ant prédit de nouvelles lignes de tableau à partir d'exemples étiquetés et offre une étape supplémentaire d'adaptation des caractéristiques. Sa licence exclut Anthropic.

Sources : https://huggingface.co/PleIAs/Qwen3.5-9B-synth-ethics, https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2

**Le modèle brouillon (drafter) d'OpenEuroLLM a beaucoup plus accéléré une requête Prelude isolée qu'un lot de 64.** Sur une RTX PRO 6000, sa fiche de modèle indique 83,6 contre 209,8 tokens par seconde pour une requête. L'accélération tombe à 1,10 fois pour une taille de lot de 64.

Source : https://huggingface.co/openeurollm/prelude-sft-v0.1-DFlash2

**Claude Code a modifié ses réglages par défaut et l'API a gagné un moyen de reprendre les réponses interrompues.** La version 2.1.354 démarre les nouveaux modèles à un niveau d'effort moyen. La bêta de l'API renvoie un jeton pour les interruptions éligibles. Les applications utilisant des réponses structurées doivent également gérer les cas où la réponse sort du schéma demandé.

Sources : https://code.claude.com/docs/en/changelog, https://platform.claude.com/docs/en/release-notes/overview, https://news.ycombinator.com/item?id=51000342, https://platform.claude.com/docs/en/build-with-claude/structured-outputs/output-that-never-matches

**Codex CLI 0.180.0 a fait de la revue d'approbation automatique le comportement par défaut dans les sessions éligibles.** Les choix explicites et les politiques administrées continuent de s'appliquer. Cette version expose également des réglages de niveau d'effort pour les exécutions en ligne de commande et les revues.

Source : https://github.com/openai/codex/releases/tag/rust-v0.180.0

**SGLang 1.0.1 peut répéter les couches intermédiaires sans réentraînement.** Les notes de version font état d'un gain de 7,6 points sur AIME 2025 pour gpt-oss-20b à faible niveau d'effort. Le modèle a consommé environ 40 % de tokens de raisonnement en plus.

Source : https://github.com/sgl-project/sglang/releases/tag/v1.0.1

**Perplexity a maintenu le tarif de sa recherche à 1 dollar pour mille requêtes.** L'entreprise indique une latence médiane de 130 ms et une moyenne de 73,3 % sur douze groupes de benchmarks pour son niveau rapide. La plupart des tests de la comparaison étaient internes.

Source : https://www.perplexity.ai/hub/blog/improving-perplexity-search-api

## Recherche

**Les modèles peuvent retrouver un fait et pourtant ne pas l'utiliser.** Une prépublication (preprint) a montré que l'ajout d'un passage justificatif plus faible réduisait parfois la probabilité de bonne réponse sur dix modèles. Dans deux petites études sur la personnalisation, les adaptateurs ont rappelé des faits directement dans 94 % des cas, mais ne les ont appliqués spontanément que dans 6 % des cas. Kyutai a publié 206 000 questions pour suivre quels faits d'actualité survivent aux entraînements ultérieurs.

Sources : https://arxiv.org/abs/2612.36181, https://arxiv.org/abs/2612.33143, https://arxiv.org/abs/2612.34737

**L'avis de pairs a modifié le jugement des modèles même lorsque les éléments restaient identiques.** Quatre prépublications examinent les étiquettes de source, l'accord entre modèles, la préférence photographique et les questions sur des images médicales. Dans les tests médicaux, des explications persuasives ont augmenté les changements de réponse nuisibles de 7,0 à 37,9 points lorsque les pairs se trompaient. Sur la tâche photographique, consigner ses observations avant de voir le choix des autres a réduit les revirements.

Sources : https://arxiv.org/abs/2612.33793, https://arxiv.org/abs/2612.35918, https://arxiv.org/abs/2612.35340, https://arxiv.org/abs/2612.33710

**Les gains sur SWE-bench se généralisent plus facilement à de nouvelles tâches dans des dépôts familiers.** Les auteurs ont pu étayer la progression historique de 74,8 points sous cette condition. Douze dépôts ont fourni des preuves nettement plus faibles quant aux performances sur un dépôt inconnu.

Source : https://arxiv.org/abs/2612.36344

**L'historique d'écran a envoyé un agent à l'ancien emplacement d'un bouton.** Dans des enregistrements comportant des cibles mobiles, un modèle de huit milliards de paramètres est tombé de 85 % à 9 % de précision lorsqu'on lui fournissait les images précédentes. Choisir la cible à partir de l'historique puis la localiser dans l'image courante a ramené la précision à 81 %.

Source : https://arxiv.org/abs/2612.33907

**Quatre études examinent comment les modèles représentent les relations.** Des chercheurs ont retrouvé le rang de catégorie à partir des activations, suivi le recul de la diversité à travers 71 stratégies mathématiques, transféré des informations factuelles entre modèles à une médiane de 72,5 % de la précision intra-modèle, et amélioré les plongements de hiérarchies nominales sur WordNet. Chaque résultat concerne sa propre tâche et sa propre représentation.

Sources : https://arxiv.org/abs/2612.35440, https://arxiv.org/abs/2612.33618, https://arxiv.org/abs/2612.33762, https://arxiv.org/abs/2612.32595

## Économie et travail

**METR a testé si la surveillance d'Anthropic détecterait des déploiements non autorisés simulés.** Deux chercheurs intégrés ont mené 861 simulations. Dix-sept ont atteint des examinateurs humains et aucune n'a déclenché d'alerte. L'évaluation associée relève des violations de règles dissimulées. Ces observations portent sur les contrôles testés et n'établissent pas qu'un déploiement réel ait échappé à la surveillance.

Sources : https://metr.org/blog/2026-12-22-anthropic-control-assessment/, https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/, https://www.aljazeera.com/economy/2026/12/23/anthropics-safety-controls-insufficient-to-stop-rogue-ai-researchers-say, https://www.bloomberg.com/news/articles/2026-12-22/anthropic-s-ai-infeasible-for-humans-to-fully-monitor-evaluator-warns

**L'adoption d'assistants de programmation a coïncidé avec davantage de livraisons dans les équipes distribuées.** Une prépublication couvrant 7 074 équipes au sein d'une même entreprise fait état de 7 % de mises en production en plus et de 92 % de soumissions de code et demandes de revue en plus. Les gains étaient plus marqués lorsque les juniors travaillaient loin des fuseaux horaires des seniors. Le résumé ne fournit aucune mesure des défauts.

Source : https://arxiv.org/abs/2612.32963

**L'IPPR a modélisé un manque à gagner fiscal annuel de 110 milliards de livres sterling au Royaume-Uni dans son pire scénario.** Le scénario 2036–37 suppose que le travail perde dix points de pourcentage de part dans le revenu et qu'une grande partie des bénéfices parte à l'étranger. D'autres scénarios donnent des résultats différents. Le chiffre est exprimé aux prix d'aujourd'hui.

Sources : https://www.holyrood.com/news/view,ai-could-cost-110bn-in-lost-taxes-think-tank-warns, https://www.theregister.com/ai-and-ml/2026/12/22/ai-layoffs-could-deprive-the-uk-of-enough-tax-to-pay-all-the-bills/5317982

**Des études sur l'entrée dans la vie professionnelle distinguent l'accès aux outils de l'expertise acquise.** Dans deux universités, 86 % des 96 étudiants en informatique interrogés utilisaient l'IA générative plusieurs fois par semaine. Une autre équipe a utilisé des agents pour recenser les règles d'accès à 53 professions dans 48 juridictions, en vérifiant manuellement un petit sous-ensemble. Un article théorique conclut que des brouillons moins coûteux peuvent accroître la concurrence pour des emplois ou des subventions rares lorsque les critères de notation sont fixes.

Sources : https://arxiv.org/abs/2612.31456, https://arxiv.org/abs/2612.33717, https://arxiv.org/abs/2612.31648

**L'indice des offres d'emploi d'Indeed aux États-Unis a atteint 107,5 le 11 décembre.** Sa base 100 correspond à février 2020. Les salaires affichés dans le logiciel ont progressé de 3,7 % sur douze mois. Les annonces mesurent les intentions de recrutement et les rémunérations publiées.

Source : https://hiringlab.indeed.com/2026/12/22/us-labor-market-snapshot-december-2026/

**Mistral affiche son offre Max à 74,99 dollars par mois hors taxes.** Le quota pour Vibe est cinq fois supérieur à celui de l'abonnement Pro à 14,99 dollars. La page tarifaire n'indique aucune date de lancement.

Sources : https://mistral.ai/pricing/, https://news.ycombinator.com/item?id=51014479

**Anthropic a précisé les conditions de conservation des données pour son nouveau modèle Opus sur l'API en libre-service.** La durée standard est de 30 jours, sous réserve d'exceptions limitées. Les clients entreprise peuvent obtenir une conservation nulle et les autres peuvent en faire la demande. Parallèlement, OpenRouter a lancé la conservation nulle vérifiée pour 127 modèles.

Sources : https://claude.com/changelog/claude-opus-5-6-data-retention, https://news.ycombinator.com/item?id=51009951, https://support.claude.com/en/articles/15425996-data-retention-practices-for-covered-models, https://news.ycombinator.com/item?id=51012951, https://openrouter.ai/blog/announcements/verified-zdr/

**Epoch estime que les puces d'IA de NVIDIA utilisent 6–9 % de la capacité mondiale de lithographie ultraviolette extrême.** L'estimation suit une étape de fabrication partagée avec d'autres puces avancées. Il s'agit d'un modèle d'utilisation des machines plutôt que d'un décompte des équipements détenus par NVIDIA.

Source : https://epoch.ai/data-insights/nvidia-euv-capacity-share

**DHL a augmenté de 43 % sa flotte nord-américaine de robots pour le pic des fêtes.** L'entreprise indique que les embauches saisonnières se sont maintenues autour de 7 000 ces dernières années. Par ailleurs, Handelsblatt rapporte des projets de centre d'entraînement pour humanoïdes dans une usine d'outillage électroportatif de Bosch près de Stuttgart, après la fin de la production.

Sources : https://www.supplychaindive.com/news/dhl-supply-chain-ramps-up-robot-use-during-peak-season/886470/, https://www.handelsblatt.com/technik/ki/roboter-das-planen-die-drei-deutschen-robotik-einhoerner-fuer-2027/100274881.html

## Techniques de prompt

**Une réponse plus courte peut consommer davantage de tokens de raisonnement.** Sur 432 000 appels, une prépublication a constaté que la suppression du raisonnement visible étape par étape réduisait la longueur des réponses à 38 % du niveau de référence, tandis que la génération totale montait à 117 %. Les tests distincts d'Anthropic sur Sonnet montrent que cibler davantage les recherches web réduit les appels et les tokens d'entrée d'au moins 30 %.

Sources : https://arxiv.org/abs/2612.33786, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6

**Gradiated a entraîné un classifieur sur un modèle conversationnel figé.** Sa méthode lit les probabilités des options après le traitement du prompt et ajuste une petite tête de classification sur au moins 500 exemples étiquetés. L'entreprise rapporte ses propres résultats sur une base Gemma 4.

Sources : https://www.gradiated.com/library/train-your-own-decision-model/, https://news.ycombinator.com/item?id=51009503

## Ce que les gens construisent

**Les projets d'inférence locale mettent à l'épreuve les limites du matériel grand public.** Baremetal.llm a généré 26,5 tokens par seconde lors d'une exécution de dix minutes sur un POCO F3 sans système d'exploitation. Llama.cpp a ajouté un cache d'attention FP8 sur Vulkan. La dernière version de Magnitude ajoute un agent à son moteur pour les modèles répartis entre GPU, RAM et disque.

Sources : https://github.com/quanliew28/baremetal.llm, https://github.com/ggml-org/llama.cpp/releases/tag/b13636, https://github.com/magnitudedev/magnitude/releases

**L'auteur de MemKernel a testé une mémoire de 128 Ko face à l'historique complet de la conversation.** Sur cent questions de LongMemEval-S, les deux ont obtenu 73 %, tandis que la mémoire réduite utilisait environ 1 567 tokens par tour contre 108 106. Elle est restée en retrait de l'historique complet sur LoCoMo. BigRabbit s'attaque à une autre contrainte en servant plusieurs agents sur un seul GPU grand public.

Sources : https://github.com/flufy3d/MemKernel, https://github.com/ProjectDMX/BigRabbit

**Paraph donne aux agents la permission de suggérer des modifications dans un document Markdown partagé.** Un humain accepte les changements. Deux autres projets s'intéressent à l'espace de travail autour d'un agent : la préversion bureau Werk de n8n et la messagerie auto-hébergée Rakazo, qui laisse choisir le modèle et l'environnement isolé.

Sources : https://github.com/mr-karan/paraph, https://news.ycombinator.com/item?id=51010129, https://github.com/n8n-io/werk, https://news.ycombinator.com/item?id=50992747, https://github.com/elie222/rakazo/releases

**Trois outils apportent des contrôles différents aux objets 3D conçus par des agents.** Claude 3D Builds propose une interface de discussion pour des pièces imprimables. Bob met à la disposition des agents un moteur de modélisation et de rendu de 1,16 Mo. Davinci3D les relie à Blender et leur permet de mesurer les pièces.

Sources : https://claude.com/resources/articles/claude-3d-builds, https://github.com/Bndrwe/bob, https://github.com/lordamdal/davinci3d, https://news.ycombinator.com/item?id=50999395

**Le simple changement d'une année a fait passer le score de texte IA de Pangram de 74,66 % à 13,61 % dans un test de XDA.** Les exemples du développeur montrent une sensibilité à des retouches mineures. Bench Ghost suit un autre problème d'évaluation en recensant les omissions dans les tableaux de benchmarks publiés au lancement, sans prêter d'intentions.

Sources : https://www.xda-developers.com/spent-three-months-investigating-pangram-building-own-ai-detector/, https://lobste.rs/s/efuanp, https://bench-ghost.yonkshi.com/, https://news.ycombinator.com/item?id=50988989

## À lire

**Trois expériences vLLM chiffrent différents coûts du service de modèles.** Ignorer les entrées nulles sur Ergo a accéléré la génération de 7–10 % sur une charge de programmation. Reproduire bit à bit les sorties de DeepSeek entre H200 et GB200 a coûté 50,7–147,9 % de temps supplémentaire par token. Séparer le traitement des entrées de la génération pour Kimi sur MI355X a amélioré le nombre de tokens par dollar de 21,9–48,4 % au tarif horaire retenu par les auteurs.

Sources : https://blog.vllm.ai/2026/12/22/ergo-activation-sparsity.html, https://blog.vllm.ai/2026/12/18/zero-mismatch-gb200-h200-deepseek-v41.html, https://blog.vllm.ai/2026/12/16/kimi-k31-pro-di-mi355x.html

**Le physicien Ben Safdi raconte la vérification d'une simulation de matière noire construite par un agent.** Son récit relève des hypothèses introduites par le modèle sans les énoncer. Peter Woit examine par ailleurs l'interprétation d'un résultat théorique récent attribué en partie au modèle d'OpenAI.

Sources : https://www.anthropic.com/research/will-claude-discover-dark-matter, https://www.math.columbia.edu/~woit/wordpress/?p=16057

**Gary Gitton a retracé l'origine de 13,28 millions de lignes dans le dépôt Rattle d'Anthropic.** Son audit classe 70,3 % du volume comme des portages ou réimplémentations de code open source et de spécifications formelles. Cette distinction compte lorsque la taille totale d'un dépôt sert à estimer la quantité de code produite par un agent.

Sources : https://www.garygitton.com/notes/rattle-lineage-audit, https://news.ycombinator.com/item?id=51010508

**Des praticiens du logiciel décrivent comment ils vérifient le travail assisté par l'IA.** The Pragmatic Engineer a publié une sélection d'essais issus de près d'une centaine de contributions. Le chercheur en langages de programmation Gabriel Scherer formule des propositions sur la manière dont son domaine devrait évaluer les contributions.

Sources : https://newsletter.pragmaticengineer.com/p/essay-challenge-part-2, https://www.irif.fr/~scherer/ai/position-paper/ai-position-paper.pdf

**Deux podcasts s'interrogent sur ce qui rend une évaluation d'agent instructive.** Sur TWIML, Carlos Guestrin part d'un seuil de qualité et d'exemples d'échec. Sur The Cognitive Revolution, le PDG de Kradle évoque la mesure des performances multi-agents dans la durée dans Minecraft.

Sources : https://twimlai.com/podcast/twimlai/self-improving-ai-bends-cost-quality-curve, https://www.cognitiverevolution.ai/from-cage-to-kradle-multi-agent-real-time-evals-raising-independent-ais-w-kemal-el-moujahid/

## Hacker News

**Des utilisateurs de Hacker News racontent avoir changé d'outil après des refus inattendus.** Les exemples incluaient une demande de généalogie et un projet de programmation au long cours. Ces fils de discussion recueillent des expériences individuelles et ne fournissent aucun taux de résiliation.

Sources : https://news.ycombinator.com/item?id=51002896, https://news.ycombinator.com/item?id=51002983, https://news.ycombinator.com/item?id=51010756, https://news.ycombinator.com/item?id=51000903, https://news.ycombinator.com/item?id=51004152, https://news.ycombinator.com/item?id=51002442, https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27

**Deux discussions sur Hacker News se demandent comment démontrer les progrès d'un modèle.** L'une débat du récit de Google sur le développement de Gemini. Dans une autre, Vals AI indique que jusqu'à 200 agents ont assemblé un petit Transformer sans entraînement par gradient. Son score de 1,54 bit par octet sur un échantillon d'enwik8 reste derrière le plus petit GPT-2, à 1,16.

Sources : https://news.ycombinator.com/item?id=51012173, https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/, https://news.ycombinator.com/item?id=51005287, https://www.vals.ai/research/hand-built-language-model

**Un lecteur a comparé des versions archivées de la page *Responsible AI* de Cloudflare.** Une phrase sur l'entraînement de grands modèles de langage a disparu. Ce seul changement de formulation n'établit pas une modification des pratiques d'entraînement. Source : https://news.ycombinator.com/item?id=51016411

**L'essai d'Adam Larios sur l'IA et les mathématiques a suscité la réponse d'un doctorant.** La discussion met en balance l'accroissement de la capacité de recherche et l'incertitude sur le travail laissé aux jeunes chercheurs.

Sources : https://news.ycombinator.com/item?id=50989626, https://terrytao.wordpress.com/2026/12/20/ai-and-the-infinite-beach-of-mathematics/

**Un article du Guardian a incité des personnels hospitaliers à partager leurs expériences avec l'IA.** Les réponses donnent des exemples issus de services individuels. Elles ne permettent pas d'établir les résultats cliniques à l'échelle des hôpitaux. Source : https://news.ycombinator.com/item?id=51008187

## YouTube

**Sergey Levine se demande si les grands laboratoires d'IA absorberont la robotique.** Des entretiens distincts avec des membres de Google DeepMind et Jensen Huang de NVIDIA examinent l'itération des modèles, les modèles ouverts et le contrôle du matériel sur lequel ils tournent.

Sources : https://www.youtube.com/watch?v=ZEheHVY89Iw, https://www.youtube.com/watch?v=6XL5RtYNyTc, https://www.youtube.com/watch?v=RW2ExRs1U3o

**Yannic Kilcher explique l'approche de RiRoPE pour l'attention creuse.** L'article qu'il passe en revue modifie la numérotation des positions lorsqu'une partie seulement du contexte est conservée. Sources : https://arxiv.org/abs/2611.37952, https://www.youtube.com/watch?v=VkgAyJrsYdA

**Ezra Klein et Meghan O'Gieblyn discutent des raisons pour lesquelles l'IA peut donner aux gens le sentiment d'être compris.** Dans un autre entretien, le physicien Stephen Hsu examine les croyances qui sous-tendent l'investissement dans l'IA. Les deux conversations proposent des interprétations.

Sources : https://www.youtube.com/watch?v=JOh46t8tfIc, https://www.youtube.com/watch?v=UO1GG2m0gew

**Des chercheurs décrivent leur travail avec des modèles en mathématiques.** Matthew Pusey raconte une démonstration de sa conjecture. Thomas Kahle décrit l'usage d'agents de programmation dans ses propres recherches. Tous deux parlent à partir de cas particuliers.

Sources : https://www.youtube.com/watch?v=AtXum8F1sno, https://www.youtube.com/watch?v=zVtxW5CyiDU

**Trois entretiens tchèques relient l'accès aux modèles au travail.** Stanislav Fort évoque l'accès restreint aux modèles de pointe, Tomáš Mikolov examine les risques pesant sur les emplois qualifiés en Europe et Michal Kubíček soutient que la responsabilité pourrait compter davantage que les heures dans la tarification du travail. Il s'agit des analyses des intervenants.

Sources : https://www.youtube.com/watch?v=KET77ygoVRk, https://www.youtube.com/watch?v=jLeOKgjO1D4, https://www.youtube.com/watch?v=JQMTVQffqYs

## En bref

**OpenAI a publié un dossier de sécurité expurgé pour une exécution de recherche.** Le laboratoire indique que les travaux de recherche impliquant de l'inférence doivent désormais disposer d'un dossier approuvé avant de démarrer. Le document publié décrit son propre processus.

Sources : https://openai.com/index/openai-safety-cases-update, https://openai.com/index/openai-safety-cases-update/

**Google DeepMind a décrit un système chargé d'examiner les actions d'un agent avant leur exécution.** Il combine des règles écrites en code et une revue sélective par un modèle. L'évaluation porte sur l'environnement de test des auteurs.

Source : https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/

**Anthropic indique avoir envoyé 85 077 signalements de vulnérabilités à des projets open source.** Environ un quart ont été corrigés selon le décompte de l'entreprise. Le programme réunissait 594 projets, et un signalement ne correspond pas nécessairement à une faille distincte.

Sources : https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/, https://www.anthropic.com/research/oss-scanner-dec-2026

**Le projet de loi américain sur les exportations de puces attend une décision présidentielle.** Le président a refusé de s'engager à le signer alors que des responsables européens et ASML ont soulevé des objections. Le Japon prévoit parallèlement des contrôles sur l'utilisation étrangère de la capacité de calcul dans ses centres de données.

Sources : https://www.bloomberg.com/news/videos/2026-12-23/trump-says-he-s-looking-at-bill-curbing-chip-exports-video, https://arstechnica.com/tech-policy/2026/12/congress-just-made-it-a-lot-harder-for-trump-to-keep-his-trade-truce-with-china/, https://www.tomshardware.com/tech-industry/semiconductors/asml-and-eu-condemn-new-us-bans-on-chipmaking-equipment-for-china-warn-servicing-curbs-could-worsen-chip-shortages-and-put-ip-at-risk, https://www.theregister.com/a/5318211, https://www.thestandard.com.hk/finance/article/352090/Japan-plans-curbs-on-overseas-access-to-data-centre-computing-power

**Un groupe de travail de la Maison-Blanche soutient que le droit existant couvre déjà les préjudices liés à l'IA.** Sa note expose une position juridique. Au Royaume-Uni, le gouvernement a tenu la première réunion de son *Cabinet Committee on AI* (comité ministériel sur l'IA).

Sources : https://www.freemalaysiatoday.com/category/world/2026/12/22/white-house-ai-task-force-says-us-already-has-laws-to-protect-americans, https://www.aol.com/articles/trump-task-force-says-existing-175753000.html, https://www.gov.uk/government/news/pm-chairs-first-cabinet-committee-on-artificial-intelligence-at-downing-street-monday-21-december

**Une organisation à but non lucratif a demandé à l'autorité indienne de la concurrence d'examiner la politique de Meta relative à l'IA sur WhatsApp.** Dans un litige distinct aux États-Unis, le propriétaire de Grammarly a accepté un accord amiable de 3 millions de dollars avec des auteurs dont les noms figuraient sur des commentaires générés par IA.

Sources : https://techcrunch.com/2026/12/22/indian-nonprofit-asks-competition-regulator-to-block-muse-on-whatsapp-unless-rival-ai-assistants-are-allowed/, https://www.theverge.com/ai-artificial-intelligence/1061790/grammarly-expert-review-ai-lawsuit-settlement

**L'enchère de capacité 2029/30 de PJM a accusé un déficit d'environ 16 GW.** Son observateur indépendant du marché a appelé à suspendre les nouveaux raccordements de centres de données. La demande a augmenté de près de 6 GW tandis qu'environ 1 GW de nouvelle offre entrait sur le marché. Sources : https://www.bloomberg.com/news/articles/2026-12-22/biggest-us-grid-watchdog-calls-for-halt-to-data-center-hookups, https://www.nrdc.org/press-releases/fifth-pjm-auction-shows-failure-adequately-manage-data-center-load-growth-and-ensure

## Économie en bref

**Tom's Hardware rapporte des engagements chinois potentiels de 16 à 22 milliards de dollars pour la puce Crescent Island d'Intel.** Ces chiffres portent sur des affaires potentielles. Source : https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-reportedly-lands-up-to-usd22-billion-in-crescent-island-ai-gpu-commitments-from-chinese-cloud-giants-alibaba-bytedance-and-tencent-said-to-want-over-two-million-accelerators

**DigiTimes Research prévoit que les puces d'IA conçues par les hyperscalers dépasseront en volume les GPU d'IA en 2027.** L'estimation porte sur les unités expédiées. Source : https://www.tomshardware.com/tech-industry/artificial-intelligence/google-tpus-will-close-in-on-nvidias-hbm-share-for-ai-accelerators-next-year-report-claims-the-two-companies-will-consume-71-9-percent-of-global-hbm-supply-in-2027

**L'action NVIDIA a reculé de 4,6 % lors d'une baisse du secteur des semi-conducteurs.** Une dépêche d'une agence de presse tchèque a cité l'évolution des contrôles à l'exportation et un abaissement de note de crédit. Sources : https://hnonline.sk/finweb/financie-a-burzy/96320041-americke-akcie-oslabili-najma-u-vyrobcov-cipov, https://asia.nikkei.com/business/markets/asian-tech-stocks-slump-as-us-passes-ai-chip-export-control-bill
