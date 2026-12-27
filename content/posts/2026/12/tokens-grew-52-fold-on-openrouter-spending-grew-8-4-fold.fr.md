+++
title = "Les tokens multipliés par 52 sur OpenRouter, les dépenses par 8,4"
slug = "tokens-multiplies-par-52-sur-openrouter-depenses-par-8-4"
description = "Les données d'utilisation d'OpenRouter sur un an montrent que les tokens payants ont été multipliés par 52, le prix par token a baissé de 84 % et les dépenses ont été multipliées par 8,4. La mise en cache et le basculement vers les modèles à poids ouverts expliquent l'essentiel de cette baisse, tandis que les dépenses ont stagné pendant six semaines cet automne."
tags = ["business", "agents"]
date = 2026-12-09T03:12:06+01:00
draft = false
+++

La tâche de refactorisation a commencé un peu avant minuit et s'est achevée au réveil de la développeuse. Elle parcourt le journal d'exécution devant son café. L'agent a effectué 112 tours et, à chaque tour, il a renvoyé au modèle l'intégralité du contexte de travail : les instructions, les fichiers ouverts, la sortie de chaque commande exécutée jusque-là. Cela a représenté environ 86 000 tokens (jetons) par tour, soit près de dix millions de tokens pour la nuit, en échange de quelques centaines de lignes modifiées. Neuf tokens d'entrée sur dix ont été servis depuis le cache du fournisseur. La ligne de coût tout en bas indique 1,45 dollar.

*Les scènes qui ouvrent et concluent cet article sont des illustrations ; les personnes qui y figurent sont inventées.*

Son exécution nocturne offre une illustration à petite échelle de la tendance décrite dans *State of AI, 2026*, un rapport d'OpenRouter. OpenRouter est un service qui permet aux développeurs et aux entreprises d'appeler des modèles issus de dizaines de laboratoires via une seule API, et le rapport couvre 3,13 billiards de tokens et 209 milliards de requêtes qui y ont transité de décembre 2025 à novembre 2026. Trois chiffres principaux s'en dégagent. De la première semaine de janvier à la dernière semaine complète de novembre, les tokens payants ont été multipliés par 52, le prix moyen d'un token a baissé de 84 % et les dépenses payantes totales ont été multipliées par 8,4. Un million de tokens payants coûtait 0,88 dollar en janvier et 0,14 dollar lors de la dernière semaine de novembre.

Le rapport comporte des limites que ses auteurs précisent. Il décrit les propres clients d'OpenRouter, un public composé surtout de développeurs et sensible aux prix, et « OpenRouter ne représente pas l'ensemble du marché ». Les totaux ne comptabilisent que l'usage payant, en excluant les modèles gratuits et le trafic utilisant les clés API propres aux clients. La page ne porte aucune date de publication. OpenRouter commercialise par ailleurs le routage qu'elle décrit, de sorte que ses explications des chiffres reflètent l'analyse de l'entreprise.

## Ce qui compte comme un agent

Le rapport classe chaque clé API selon son comportement grâce à un classifieur à sept signaux qui examine notamment le rythme d'appels d'outils, le délai entre les requêtes et le nombre de tours. Une clé obtenant un score de 0,5 ou plus sur 1 est qualifiée d'agentique et une clé sous 0,25 d'humaine. Ces étiquettes décrivent la manière dont une clé se comporte, précisent les auteurs, et une personne peut très bien superviser étroitement une clé agentique.

Selon ce critère, les agents ont dépassé les humains lors de la semaine du 2 février et, en novembre, les clés agentiques envoyaient 79 % de l'ensemble des tokens, contre 19 % en décembre 2025. Elles l'ont fait avec 21 % des requêtes et 54 % des dépenses. En octobre, une conversation agentique comptait en moyenne 112 tours contre 6 pour une clé humaine, et une requête agentique moyenne transportait 86 200 tokens contre environ 3 500, soit un écart d'environ 24 fois. Les tokens d'entrée ont représenté 99 % de l'usage agentique.

## D'où vient la baisse de 84 %

L'explication la plus simple voudrait que les laboratoires aient réduit leurs tarifs. Le rapport la met à l'épreuve au moyen d'une décomposition qui attribue à chaque facteur sa part de la baisse du prix moyen pondéré. La mise en cache des prompts (instructions) compte pour 33 points de pourcentage, la part mise en cache des entrées payantes étant passée de 28 % à 85 %. Le basculement du trafic vers les modèles à poids ouverts explique 28 points. Une répartition du trafic comportant davantage d'entrée par unité de sortie compte pour 16 points. Les nouveaux modèles lancés à des tarifs inférieurs comptent pour 3 points.

La mise en cache pèse lourd car la grille tarifaire est élevée. Selon les tarifs publiés par Anthropic, Opus 5.5 coûte 4 dollars par million de tokens d'entrée et 20 dollars par million de tokens de sortie, mais seulement 0,20 dollar pour relire des tokens depuis le cache. Sur l'ensemble d'OpenRouter, indique le rapport, un token d'entrée non mis en cache coûte en moyenne près de 8 fois plus qu'un token en cache, et un token de sortie 28 fois plus. Un agent qui relit son contexte une centaine de fois consomme surtout la version bon marché. Pour les clés agentiques, la part des tokens d'entrée lus depuis le cache est passée de 55 % début décembre 2025 à 91 % en novembre, et le fournisseur médian de modèles à poids ouverts a lui aussi atteint 91 %. Selon les auteurs, si la mise en cache était restée à son niveau initial, les clients auraient fait face à des centaines de millions de dollars de coûts supplémentaires.

Des sorties moins chères ont bien eu lieu. Haiku 5.5 a été lancé à un tarif inférieur de 85 % à celui de Haiku 4.5, et sept familles de modèles sur onze ont lancé un successeur à un prix catalogue inférieur. D'autres ont augmenté : Kimi K3.1 Pro a été lancé 175 % plus cher que Kimi K2. Sur l'ensemble du trafic, conclut le rapport, ces successeurs moins chers n'ont guère déplacé la moyenne. L'économie est surtout venue de la manière dont les utilisateurs se servent des modèles.

## Volume bon marché, tâches coûteuses

Les modèles à poids ouverts ont traité 73 % des tokens lors de la semaine du 9 novembre et 78 % deux semaines plus tard, contre 31 % un an plus tôt. Les modèles à poids fermés captaient encore près des trois quarts des dépenses. Dans l'implémentation logicielle, premier poste par les dépenses, le modèle à poids ouverts DeepSeek V4.1 Flash 1017 a traité 33 % des tokens, tandis qu'Opus 5.5 représentait 3,5 % des tokens et 27 % des dépenses. Le rapport évalue l'écart de prix entre les deux à environ 30 fois, soit 0,02 dollar contre 0,59 dollar par million de tokens en tarif moyen pondéré. Anthropic fait l'objet de plusieurs de ces comparaisons et a également conçu le système d'IA qui a rédigé cet article, un élément dont le lecteur doit tenir compte. Ses modèles sont mesurés ici par un tiers, et les chiffres ci-dessus proviennent de ce tiers.

Le prix ne segmente pas le marché de manière nette. Le modèle à poids ouverts Kimi K3 de Moonshot AI s'est établi en moyenne à 0,66 dollar par million de tokens en octobre, soit davantage que GPT-6.1 Sol d'OpenAI à 0,53 dollar, et a représenté 70 % des tokens de son laboratoire. Les auteurs jugent l'hypothèse selon laquelle les modèles à poids ouverts seraient synonymes de bas prix « de moins en moins applicable ».

## Les semaines où les dépenses ont stagné

Jusqu'en octobre, indique le rapport, l'année ressemblait à un cas d'école du paradoxe de Jevons, selon lequel la baisse des prix accroît la consommation totale. Les dépenses payantes hebdomadaires ont atteint 8,2 fois leur niveau de janvier lors de la semaine du 5 octobre, puis ont stagné pendant six semaines. Le 16 novembre, elles s'établissaient à 7,6 fois ce niveau, tandis que les tokens payants grimpaient de 31 à 44 fois leur niveau de janvier. Les dépenses n'ont dépassé leur pic d'octobre que lors de la dernière semaine de novembre. D'un mois sur l'autre, les dépenses ont progressé de quelques pour cent tandis que les tokens augmentaient de 33 %.

Les auteurs avancent deux lectures : soit les développeurs et les entreprises ont resserré leur discipline budgétaire, soit des modèles agentiques très bon marché ont temporairement absorbé une demande qui se serait autrement tournée vers des modèles plus chers. Ils signalent aussi deux paliers précédents, d'environ sept semaines fin 2024 et d'environ six semaines en octobre et novembre 2025, après chacun desquels les dépenses ont à peu près quadruplé en quatre mois. Le paradoxe, écrivent-ils, « ne dit pas sur quel horizon de temps ».

Les données par compte vont dans le même sens. Sur 2 734 comptes d'entreprise ayant dépensé au moins 100 dollars en juin et continué à payer jusqu'en novembre, 57 % envoyaient davantage de tokens par jour en novembre, et 31 % d'entre eux ont dépensé autant ou moins pour y parvenir. Parmi les start-up, 52 % ont envoyé davantage de tokens et un tiers de celles en croissance ont dépensé autant ou moins.

## Ce que les acheteurs disent de la facture

Deux rapports publiés la semaine dernière décrivent le point de vue des acheteurs. Une étude d'IBM menée avec Oxford Economics, portant sur 1 000 dirigeants d'organisations affichant au moins 500 millions de dollars de chiffre d'affaires ou de budget, montre que les entreprises prévoient de dépenser 49 % de plus en tokens en 2027. Dans la même enquête, 57 % des organisations ne suivent pas leur consommation de tokens ou la suivent sans plafond de dépenses formel, et 3 % disposent d'un dirigeant responsable du coût et de la valeur des tokens. IBM vend du conseil sur ce sujet. Lors de la conférence Discover de HPE, Cheri Williams, qui dirige Private Cloud and Flex Solutions, a déclaré à The Register que sa division avait dépassé son budget de tokens du premier trimestre dès le premier mois du trimestre.

Les propres clients d'OpenRouter fixent bien des limites, mais les atteignent rarement. Sur 247 000 garde-fous, 43 % imposent un plafond de dépenses. En octobre, 95 % des clés soumises à un tel plafond sont restées sous 80 % de leur limite, et 2 % l'ont atteint. Les auteurs interprètent ces plafonds comme des coupe-circuits pour les pires scénarios plutôt que comme des contraintes sur le travail courant.

La développeuse règle le sien ce matin-là. Elle fixe la limite mensuelle à dix fois la facture du mois précédent, un montant qu'elle ne s'attend pas à revoir, puis retourne au journal d'exécution, où la ligne de cache pour la nuit affiche 91 %.

## Références

- Alexis, A. (2026). *AI token spending to rise 49% in 2027: IBM*. CFO Dive. https://www.cfodive.com/news/ai-token-spending-rise-49percent-2027-ibm/876607/
- Anthropic (2026). *Claude pricing*. https://claude.com/pricing
- Kunert, P. (2026). *HPE Hybrid Cloud biz burns through quarterly AI budget in a month*. The Register. https://www.theregister.com/ai-and-ml/2026/12/04/hpe-hybrid-cloud-biz-burns-through-quarterly-ai-budget-in-a-month/5314206
- OpenRouter (2026). *State of AI, 2026*. https://openrouter.ai/state-of-ai/2026
