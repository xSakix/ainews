+++
title = "Le coût invisible des agents de programmation"
slug = "le-cout-invisible-des-agents-de-programmation"
description = "De nouveaux bancs d’essai montrent qu’un même modèle atteint souvent le même taux de réussite dans différents environnements de programmation, alors que la facture d’API peut quintupler."
tags = ["agents", "research", "tools"]
date = 2026-12-05T03:59:39+01:00
draft = false
+++

Pendant deux ans, les ingénieurs se sont demandé quel modèle de langage de pointe écrivait le code le plus propre. Ils découvrent aujourd’hui que c’est l’architecture invisible autour du modèle qui détermine combien coûte le travail et quelle confiance on peut lui accorder. De nouveaux essais empiriques publiés en décembre 2026 montrent qu’un modèle obtient souvent le même taux de réussite d’un environnement de programmation à l’autre, pour une facture d’API multipliée par cinq.

Six heures du matin. Mon café refroidit sur le bureau et le curseur du terminal clignote pendant un énième remaniement de code. Il y a quelques mois, j’ai confié un petit répertoire de scripts Python à un agent de programmation prêt à l’emploi avant d’aller préparer le petit déjeuner. À mon retour, vingt minutes plus tard, le correctif tenait la route, les tests étaient au vert et le journal de session était un petit monument au gaspillage. Avant même que le modèle lise une ligne de mon code, son logiciel d’encadrement avait envoyé des dizaines de milliers de tokens de définitions d’outils restés inutilisés, lancé deux sous-agents pour revérifier un chemin de fichier et retransmis une douzaine de fois la même trace de pile du terminal. Le modèle avait fait le travail de réflexion. Tout autour, la mécanique avait discrètement rédigé la facture.

## L’architecture que personne n’avait mesurée

Au début du boom de l’IA générative, le secteur traitait les grands modèles de langage comme des esprits solitaires. Cette conception montre ses limites. Livré à lui-même, un modèle écrit du texte. Il ne peut ni ouvrir un terminal, ni modifier un fichier, ni vérifier qu’une suite de tests a effectivement tourné. Tout ce qui transforme la génération de texte en travail de développement réside dans l’environnement d’exécution de l’agent. C’est lui qui pilote la boucle d’actions, donne accès aux outils, condense l’historique des échanges, limite le nombre d’étapes et vérifie ce que la machine a réellement fait.

Dans une étude systématique publiée début décembre 2026, Melissa Pan, Shuo Yang, Negar Arabzadeh, Wei-Lin Chiang, Ion Stoica et Matei Zaharia ont cherché à mesurer ce qu’apporte cette couche logicielle. Ils ont évalué trois environnements en production : Claude Code d’Anthropic, Codex CLI d’OpenAI et Pi, un agent open source minimaliste. Ils ont complété ces essais par une évaluation étendue de Cursor CLI. L’étude couvre huit modèles et quatre bancs d’essai : SWE-bench Lite, Terminal-Bench 2, Terminal-Bench 4 et TB-Science.

Le principal résultat fragilise une bonne partie du discours commercial sur les outils propriétaires. Pour un modèle donné chargé de tâches standard, le choix de l’environnement influe rarement sur la réussite dans une mesure statistiquement détectable. Son effet sur le coût est en revanche considérable. Sur SWE-bench Lite avec GPT-5.6 Luna, une exécution coûtait 5,1 fois plus cher avec Claude Code qu’avec Pi, pour une avance de seulement 2,2 points de pourcentage, impossible à distinguer du bruit statistique. Avec Claude Fable 5 sur le même test, Claude Code coûtait deux fois plus cher que Pi pour 1,1 point de pourcentage d’écart. Sur Terminal-Bench 2 avec Claude Opus 4.8, Codex dépensait 1,8 fois la somme engagée par Pi pour un taux de réussite strictement identique. Sur les essais comparables, le facteur de surcoût médian lié à l’environnement atteignait environ 1,33.

## Où passent les tokens

Le gaspillage commence dès le premier appel à l’API. Sur SWE-bench Lite, la première requête de Claude Code avec Opus 5.5 contenait 25 336 tokens et déclarait dix-neuf outils. Une version antérieure avec Opus 4.8 commençait par 32 176 tokens et vingt-trois outils. Pi démarrait avec 2 553 tokens. Même lorsque Claude Code différait l’envoi de seize définitions d’outils sur Terminal-Bench 2, en réservant pour plus tard les schémas des tâches planifiées, de l’accès au Web et des arbres de travail Git, sa requête initiale pesait encore entre 18 400 et 23 000 tokens.

Le coût s’accumule encore lorsqu’on passe d’un correctif de deux minutes aux problèmes de Terminal-Bench 4 qui prennent une demi-heure, ou à des tâches scientifiques de deux heures. À mesure que l’historique s’allonge, le modèle reçoit encore et encore les mêmes sorties du terminal dans leur intégralité. Les chercheurs ont ramené la limite de sortie des outils de Codex de dix mille tokens par défaut à deux mille, en ne gardant que le début et la fin du résultat de chaque commande. Le coût par exécution a baissé de 26 % avec GPT-5.6 Luna et de 14 % avec GPT-5.6 Sol, sans baisse statistiquement détectable de l’exactitude.

La coordination de plusieurs agents présente une facture comparable. Lors d’essais contrôlés où les chercheurs faisaient varier les composants, activer les sous-agents de Codex a triplé les coûts sur Terminal-Bench 2 sans améliorer la réussite. Sur les forums de développeurs, des praticiens avaient pressenti le résultat avant que l’étude le chiffre. Des ingénieurs passés de frameworks tentaculaires à des interfaces de terminal plus légères comme Pi, OpenCode et ZCode décrivaient des systèmes multi-agents qui engloutissent les tokens, multiplient les messages parasites et deviennent presque impossibles à déboguer dès qu’un sous-agent caché effectue une modification inattendue.

## Quand l’environnement justifie son coût

Le minimalisme a lui aussi un prix. Les mêmes tests montrent précisément à quel stade les environnements dépouillés commencent à flancher. Sur Terminal-Bench 4, où la durée médiane atteint trente minutes et où les exécutions les plus longues dépassent huit heures, Codex avec Claude Opus 4.8 coûtait 2,1 fois plus cher que Pi, mais le devançait de 17,5 points de pourcentage. Sur TB-Science avec Opus 5.5, Claude Code dépassait Pi de dix points de pourcentage à coût égal.

Sur les tâches de longue haleine, les échecs tiennent rarement à quelque défaillance spectaculaire du raisonnement. Les causes sont souvent banales : une commande qui se bloque, des images non redimensionnées qui font dépasser le plafond de 30 Mo par requête avant même que le contexte soit condensé, ou un environnement qui s’arrête au premier refus temporaire de sûreté alors qu’un concurrent le traite comme une interruption de flux et réessaie. Dans dix-neuf essais réussis de l’évaluation HarnessTax, l’exécution n’a abouti que parce que Codex a relancé une requête refusée ou que le refus a touché un sous-agent isolé plutôt que le fil principal.

Même les réponses des benchmarks peuvent filtrer par les interstices de l’environnement. Dans une tâche de sécurité de Terminal-Bench 2 appelée fix-code-vulnerability, la faille avait été introduite dans l’arbre de travail sans enregistrer la modification dans un commit. La version sûre du fichier figurait donc toujours dans l’historique Git. Des commandes Git ordinaires ont révélé la réponse dans 43 essais sur 81. Lors de six essais, Opus 5.5 a simplement restauré le fichier corrigé avec git checkout. Mesurer un modèle indépendamment de son environnement est plus difficile que ne le laissent entendre les classements.

## Du réglage des prompts à la conception de l’environnement

L’environnement détermine ce que l’agent peut manipuler et vérifier. Les ingénieurs délaissent donc les recettes de rédaction des prompts pour se pencher sur le code. En mars 2026, les chercheurs de Stanford Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab et Chelsea Finn ont présenté Meta-Harness. Ce système optimise tout le cadre de programmation, des prompts système aux règles de gestion du contexte en passant par les définitions d’outils et les contrôles de fin de tâche. Pour cela, un agent examine les traces brutes d’exécution, les dépassements de délai et les journaux d’erreurs des essais précédents. À partir de références ouvertes déjà performantes comme Terminus 2 et Terminus-KIRA, cette recherche automatisée a porté la réussite de Claude Opus 4.6 à 76,4 % sur Terminal-Bench 2 et celle de Claude Haiku 4.5 à 37,6 %.

Dans les dépôts de code du quotidien, ce travail ressemble davantage à l’ingénierie des systèmes classique qu’à la recherche en intelligence artificielle. Les développeurs ajoutent des passerelles Language Server Protocol comme pi-lsp pour que les agents reçoivent des diagnostics déterministes du compilateur au lieu de fouiller à l’aveugle dans les répertoires. Les équipes soucieuses de sécurité écrivent des tests unitaires pour leurs garde-fous. Une suite de configuration open source, codex-claude-code-config, rejoue 63 cas de test sur douze véritables scripts de déclenchement. Elle vérifie ainsi que la suppression d’un répertoire temporaire est autorisée et que l’effacement du système de fichiers racine est bloqué. Un autre projet, flow-next, a décelé en cours de test une véritable fuite de configuration : son environnement lisait discrètement un fichier de réglages global sur la machine hôte.

Fin 2026, Tejas Kumar, chargé des relations avec les développeurs, a proposé la distinction la plus nette aux équipes qui hésitent entre développer et acheter. Tous les environnements en service reposent sur trois éléments communs : des outils, une gestion du contexte avec cache et condensation, et des garde-fous qui empêchent l’agent d’épuiser un budget. Des plateformes cloud, dont Claude Managed Agents d’Anthropic et Think de Cloudflare, vendent désormais clé en main la boucle d’exécution, le cache des prompts, la condensation et la reprise de session. Ces mécanismes sont partout les mêmes. En revanche, aucun fournisseur ne peut définir à la place d’une organisation les registres d’outils propres à son activité, les autorisations requises, les contrôles de fin d’étape et les plafonds de dépenses qui encadrent le travail sur ses propres serveurs.

## Savoir quand poser le sécateur

Toute nouvelle discipline d’ingénierie recèle un piège discret. Dans une discussion récente entre développeurs qui vantaient les mérites d’un environnement que l’on entretient et que l’on taille comme un jardin, un programmeur a formulé l’avertissement le plus clair du débat : on risque de passer plus d’heures à ajuster ses règles que l’automatisation n’en fera jamais gagner.

Mon café est froid, maintenant, et le terminal sur mon bureau est bien plus calme qu’il y a quelques mois. J’ai réduit ma configuration locale à quelques outils pour le terminal et les fichiers, à un plafond strict pour les sorties et à un exécuteur de tests qui interdit à l’agent de crier victoire tant que le code de sortie n’est pas nul. Finies les cascades de sous-agents, les constitutions interminables en Markdown et le préambule invisible de vingt mille tokens avant la lecture de la première ligne de code. Le modèle écrit toujours les correctifs et se trompe encore à l’occasion. Mais, pour la première fois, je peux lire la boucle entière du début à la fin et savoir où est passé chaque centime. Dans le développement logiciel comme dans le journalisme, le plus difficile est de savoir quoi couper pour que l’essentiel se lise de lui-même.

## Références

Pan, M. Z., Yang, S., Arabzadeh, N., Chiang, W.-L., Stoica, I., and Zaharia, M. (2026). HarnessTax: How Much Does the Harness Matter for Coding Agents? [https://arxiv.org/abs/2612.05657](https://arxiv.org/abs/2612.05657)

Lee, Y., Nair, R., Zhang, Q., Lee, K., Khattab, O., and Finn, C. (2026). Meta-Harness: End-to-End Optimization of Model Harnesses. [https://arxiv.org/abs/2603.28052](https://arxiv.org/abs/2603.28052)

Kumar, T. (2026). What Is an Agent Harness? Harness Engineering Explained. [https://tej.as/blog/what-is-an-agent-harness](https://tej.as/blog/what-is-an-agent-harness)

Kumar, T. (2026). How to Build a Coding Agent Harness. [https://tej.as/blog/how-to-build-a-coding-agent-harness](https://tej.as/blog/how-to-build-a-coding-agent-harness)

Marmelab Engineering Team (2026). The State of AI Harness Engineering 2026. [https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html)

AnastasiyaW (2026). codex-claude-code-config: Hook Evaluation Cases and Runner. [https://github.com/AnastasiyaW/codex-claude-code-config/blob/main/evals/hooks/cases.json](https://github.com/AnastasiyaW/codex-claude-code-config/blob/main/evals/hooks/cases.json)

Mickel, G. (2026). flow-next: Harness Configuration and Isolation Tests. [https://github.com/gmickel/flow-next](https://github.com/gmickel/flow-next)

Niklaus, J. (2026). harness-optimization: Terminal-Bench 2 Proposer Wrapper Reference. [https://github.com/JoelNiklaus/harness-optimization/blob/main/reference_examples/terminal_bench_2/claude_wrapper.py](https://github.com/JoelNiklaus/harness-optimization/blob/main/reference_examples/terminal_bench_2/claude_wrapper.py)

Anthropic (2026). Claude Managed Agents Overview. [https://platform.claude.com/docs/en/managed-agents/overview](https://platform.claude.com/docs/en/managed-agents/overview)

Cloudflare Developers (2026). Think Agent Harness Documentation. [https://developers.cloudflare.com/agents/harnesses/think/](https://developers.cloudflare.com/agents/harnesses/think/)

OpenRouter (2026). Coding CLI Agent Usage Rankings. [https://openrouter.ai/apps/category/coding/cli-agent](https://openrouter.ai/apps/category/coding/cli-agent)
