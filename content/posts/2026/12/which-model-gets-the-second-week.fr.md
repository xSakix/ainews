+++
title = "Quel modèle décroche la deuxième semaine ?"
slug = "quel-modele-decroche-la-deuxieme-semaine"
description = "Jeremy Cai a suivi quels nouveaux modèles conservaient son travail de programmation après leur lancement. Ses journaux montrent aussi ce qu'il est advenu des modifications finalisées lorsque sa production générée par l'IA a doublé."
tags = ["tools", "models", "essays"]
date = 2026-12-28T04:06:13+01:00
draft = false
+++

Le 12 novembre, un seul modèle a produit 87 % du volume généré par l'IA dans les journaux de Jeremy Cai. Le lendemain, sa part tombait à 9 %. Opus 5.5 allait regagner un peu de terrain au cours des jours suivants, mais il ne réaliserait plus jamais la plus grande part de son travail. Sur un graphique hebdomadaire, le passage de relais paraît assez progressif.

Cai disposait d'assez de relevés issus de ses outils de programmation pour reconstituer ce passage de relais jour par jour. Il pouvait voir quel modèle avait produit chaque portion du texte enregistré par ses outils. Il pouvait également examiner quelles modifications avaient été intégrées à ses projets. Ces deux ensembles de données racontent des histoires différentes à propos d'un développeur qui aime essayer chaque nouvelle sortie.

Il est parti de 18 grands modèles sortis entre la fin avril et la fin novembre. Presque chaque éditeur pouvait compter sur son attention : il en a essayé 17 sur 18 dans les trois jours. Un développeur qui confie l'essentiel d'une journée de travail à un nouvel arrivant a peut-être trouvé un meilleur outil. Il passe peut-être aussi la journée à découvrir ce dont ce modèle est capable. Lors des premières sessions, même la personne qui travaille peut avoir du mal à démêler ces deux explications.

## Revenir

La distinction devenait visible à la deuxième semaine. Quatre modèles ont effectué au moins la moitié du travail de Cai pendant leur deuxième semaine, mesurée d'après leur part de tokens (jetons) de sortie. Tous les quatre en assuraient encore plus de la moitié à la quatrième semaine. Aucun des autres modèles n'y est parvenu. Abaisser le seuil n'a élargi ce groupe que marginalement : seuls cinq modèles réalisaient encore au moins un cinquième de son travail à leur quatrième semaine.

Pour Cai, la différence entre les deux décisions était simple. Essayer une nouveauté tenait presque du réflexe. Revenir signifiait choisir à nouveau ce modèle plutôt qu'un outil qui fonctionnait déjà. Sur l'ensemble des 18 modèles, la corrélation entre les parts de la première et de la quatrième semaine était de 0,45. En prenant plutôt la deuxième semaine, elle montait à 0,90. Il a repéré ce schéma après avoir examiné les données. Un petit échantillon issu d'un seul utilisateur enthousiaste n'offre aucune garantie qu'il permettra de prédire son prochain choix, et encore moins celui d'un autre développeur.

Certains changements d'allégeance disparaissent complètement si l'unité d'analyse est le fournisseur. Neon a réalisé 18 % de son travail au cours de sa deuxième semaine et 42 % à la quatrième. Il lui a fallu supplanter Hydrogen, paru six jours plus tôt. Tous deux venaient de Google. Pour un développeur, il s'agissait d'un changement d'outil. Pour quelqu'un qui compte les clients par entreprise, la même personne continuait simplement de revenir.

Une étude beaucoup plus vaste illustre la différence entre revenir ponctuellement et confier à un modèle l'essentiel du travail. Malika Aubakirova et ses collègues ont analysé plus de 100 000 milliards de tokens utilisés via OpenRouter. Certains premiers groupes d'utilisateurs de Gemini 2.5 Pro et de Claude 4 Sonnet se sont montrés inhabituellement fidèles : environ quatre sur dix utilisaient encore ces modèles cinq mois plus tard. Une personne qui revenait une seule fois pouvait compter dans la rétention, tout en confiant presque chaque tâche ailleurs. La mesure de Cai enregistrerait au contraire la perte de ce travail.

## Ce qui a changé avec le modèle

Dans huit des dix semaines où le modèle principal de Cai a changé, son application de programmation principale a également changé. Il a utilisé Hydrogen et Neon presque exclusivement via Antigravity. La majeure partie de sa production avec Opus 5.5 est passée par Claude Code. L'application détermine quels agents, réglages par défaut et limites rencontre le développeur. Les journaux montrent quelle combinaison il a choisie, mais ils ne peuvent pas dire quelle part de sa préférence revenait au modèle sous-jacent.

L'enquête 2026 de Stack Overflow auprès des développeurs donne une raison de prendre cette distinction au sérieux. Les assistants de programmation et les agents constituaient l'usage le plus fréquemment déclaré de l'IA, devant les chatbots généralistes. Pour un développeur qui passe des heures dans une application de programmation, changer implique l'environnement même dans lequel une tâche est assignée et vérifiée. Cai décrit ce coût comme le fait de devoir réapprendre à quels endroits un modèle a tendance à prendre des raccourcis et quel degré d'explication exige une tâche.

Une comparaison lui a permis de suivre un changement au-delà du moment où le modèle finissait d'écrire. Il a comptabilisé les cinq semaines précédant son passage à Gemini 4 et les cinq semaines suivantes. Le nombre de tokens de sortie a augmenté de 102 %. Le nombre de commits a baissé de 12 %. Le nombre de pull requests (demandes de fusion) qu'il a fusionnées est passé de 567 à 569.

Ces totaux n'établissent pas que les modèles étaient aussi productifs l'un que l'autre. Deux modifications fusionnées peuvent représenter des quantités de travail très différentes. Au cours d'une semaine, Cai a fusionné 413 demandes et, une autre semaine, il en a fusionné deux. Le travail lui-même est peut-être devenu plus difficile, et les outils peuvent compter les tokens différemment. Ce qui l'a surpris, c'est d'avoir constaté la hausse d'activité sans remarquer à quel point le nombre de modifications acceptées avait peu bougé.

Ses premiers relevés comportent également des lacunes. Mai et juin réunis ont représenté moins d'activité enregistrée que sa journée la plus chargée de novembre. Certaines sessions antérieures sur Claude Code et dans le cloud manquent. Exclure GPT-5.5, dont la part pourrait donc être surestimée, affaiblit légèrement la corrélation. La deuxième semaine suit néanmoins toujours la quatrième de beaucoup plus près que ne le fait la première.

Au terme de son décompte, Cai avait entre les mains un autre nouveau modèle prometteur. Opus 5.6 avait déjà produit 70 % de son volume au cours de ses cinq premiers jours. Quelques semaines plus tôt, DeepSeek V4.1 Flash en avait produit 61 % durant sa première semaine. À la troisième semaine, il avait cessé de l'utiliser. Les journaux consacrés à Opus n'avaient pas encore atteint le moment de l'histoire qui distinguait les deux cas.

## Références

- Aubakirova, M., Atallah, A., Clark, C., Summerville, J., & Midha, A. (2026). *State of AI: An Empirical 100 Trillion Token Study with OpenRouter*. https://arxiv.org/abs/2601.10088
- Cai, J. (2026). *New Model Decay*. https://jeremycai.com/writing/new-model-decay
- Stack Overflow (2026). *Developer Survey: AI*. https://survey.stackoverflow.co/2026/ai
