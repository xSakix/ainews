+++
title = "L'écriture par IA a mieux fonctionné quand elle semblait moins bonne"
slug = "ecriture-par-ia-mieux-fonctionne-quand-semblait-moins-bonne"
description = "Une expérience randomisée montre que des travailleurs ont rédigé de meilleures notes de synthèse après qu'une interface d'IA les a obligés à définir leur objectif et à découper la tâche. Ils ont pourtant jugé l'outil moins utile, révélant une faille dans la manière dont les équipes évaluent les produits d'IA."
tags = ["research", "tools"]
date = 2026-10-23T04:10:11+02:00
draft = false
+++

Une analyste des politiques publiques arrive à la fin d'un long après-midi. Elle doit rédiger une note de synthèse et dispose d'une fenêtre de discussion capable d'en produire un brouillon en quelques secondes. Puis le logiciel la ralentit. Avant d'écrire, il lui demande qui doit lire la note, ce que ce lecteur doit faire, quel niveau de détail convient à la réponse et quelles parties du travail doivent être traitées séparément. L'analyste de cette scène est inventée. Le délai, lui, ne l'est pas : c'est le mécanisme central d'une nouvelle expérience portant sur ce qui se passe lorsqu'un outil de rédaction par IA refuse de faire disparaître la réflexion.

## Un outil de rédaction qui questionne d'abord

La prépublication (preprint), mise en ligne le 22 octobre par Viktor Kewenig, Lev Tankelevitch, Sean Rintel, Advait Sarkar et Abigail Sellen de Microsoft Research, rend compte d'une expérience randomisée menée auprès de 297 travailleurs anglophones de langue maternelle basés aux États-Unis et recrutés sur Prolific. Ensemble, ils ont rédigé 594 notes professionnelles. Un premier groupe utilisait une interface classique associant discussion et canevas, reliée à GPT-5.3. L'autre voyait apparaître des commandes générées dynamiquement qui l'obligeaient à préciser son objectif et à décomposer la tâche avant que le modèle ne rédige un brouillon.

Ce cadre d'accompagnement demandait notamment le message visé, le lecteur cible, le résultat attendu, le périmètre et le niveau de détail. Il générait ensuite des paramètres propres à la tâche pour l'analyse, la structure et les points critiques à examiner. Les participants pouvaient modifier ces paramètres en langage naturel. L'interface ne remplaçait pas la discussion ; elle insérait une couche de planification avant le geste familier consistant à demander à un modèle de rédiger.

Cette couche supplémentaire a amélioré le travail. Lors de la première tâche, lorsque le cadre était actif, le juge automatisé des chercheurs a relevé un avantage statistiquement fiable sur le score composite en sept volets. Des évaluateurs humains examinant un banc d'essai (benchmark) de 107 textes ont également constaté un avantage composite plus marqué. Les gains ne se limitaient pas à une mise en forme plus soignée : la notation automatisée supprimait les titres, les mises en relief et les marqueurs de liste avant l'évaluation, et ses effets les plus nets portaient sur la qualité de l'argumentation, la crédibilité des preuves et l'attention portée à l'impact.

Le résultat le plus surprenant est apparu lors de la deuxième tâche. Les deux groupes utilisaient alors l'interface ordinaire. Les personnes qui avaient auparavant rencontré le cadre ont continué à rédiger de meilleures notes. Leurs prompts (instructions) formulaient aussi plus clairement les objectifs et décomposaient le travail de façon plus délibérée, selon un codage en aveugle de l'ensemble des séquences de prompts. Une brève intervention a semblé modifier ce que les participants demandaient à l'IA, même après sa disparition.

## Un signal inconfortable

Les participants n'ont pas récompensé l'interface pour cette amélioration. Ceux qui ont utilisé le cadre ont jugé l'IA moins utile et se sont sentis moins maîtres de la situation. Leur score moyen de charge de travail pendant l'activation du cadre s'établissait à 4,71, contre 3,96 pour le groupe témoin. Lorsque les deux groupes sont passés à la deuxième tâche sans cadre, cet écart de charge de travail est devenu faible et statistiquement non fiable.

Cet inconfort compte, car la facilité d'usage figure parmi les signaux les plus visibles dont dispose une équipe produit. Une fonctionnalité qui ajoute des clics, des questions ou des décisions peut ressembler à une régression lors d'un test d'utilisabilité. L'expérience suggère que ce signal peut orienter dans la mauvaise direction. Une expérience plus fluide risque de supprimer le travail mental qui aide une personne à cadrer le problème, à définir ce que signifie réussir et à repérer ce que le modèle a omis.

Des recherches antérieures avaient déjà mis au jour certains aspects de cette tension. Shakked Noy et Whitney Zhang ont montré que ChatGPT pouvait réduire le temps d'exécution et améliorer la qualité de tâches de rédaction professionnelle. Zana Buçinca et ses collègues ont constaté que des mécanismes de forçage cognitif pouvaient réduire la dépendance excessive aux conseils de l'IA, même si les utilisateurs ne préféraient pas toujours l'intervention la plus efficace. En salle de classe, Louis Deslauriers et ses collègues ont montré que les étudiants participant à des séances d'apprentissage actif apprenaient davantage tout en ayant l'impression d'avoir moins appris que leurs pairs assistant à des cours magistraux fluides.

L'IA peut accentuer cette contradiction, car elle propose à la fois assistance et délestage cognitif dans la même fenêtre. Un travailleur peut ressentir la disparition de l'effort comme la preuve que l'outil l'a aidé. Pourtant, l'effort est aussi le moyen par lequel on fixe des objectifs, on met des arguments à l'épreuve et on mémorise le contenu. Hamsa Bastani et ses collègues ont illustré ce risque dans une étude randomisée portant sur les mathématiques au lycée : l'accès à un tuteur généraliste fondé sur GPT-4 a amélioré les résultats pendant les exercices assistés, mais les élèves ont ensuite obtenu de moins bons résultats lors d'un examen sans aide. Un tuteur encadré a évité l'essentiel de ce recul, sans toutefois procurer d'avantage à l'examen par rapport au groupe témoin sans IA.

## Un meilleur travail, des preuves limitées

Kewenig et ses collègues ont également testé la mémorisation. Trois jours après la séance de rédaction, 159 participants sont revenus pour un suivi volontaire. Parmi ces répondants, 64,6 % des membres du groupe ayant utilisé le cadre se souvenaient du sujet de la première tâche, contre 45,6 % dans le groupe témoin. Pour la deuxième tâche, réalisée sans cadre, ces proportions atteignaient 54,4 % et 38,0 %. Une analyse imputant les résultats manquants a maintenu une association positive.

Ces chiffres appellent la prudence. Près de la moitié de la cohorte n'a fourni aucune réponse de rappel notée, les intervalles de confiance étaient larges et le test validait toute identification correcte du sujet. Il n'établissait pas une compréhension approfondie. L'expérience n'avait pas fait l'objet d'un préenregistrement, reposait sur des tâches ponctuelles de rédaction en ligne et ne mesurait le transfert que sur la tâche suivante. Elle ne permet pas de montrer qu'une semaine de prompts se transformera en compétence professionnelle durable.

La mesure de la qualité mérite également d'être interprétée avec précaution. Le juge principal était GPT-5.4, calibré sur des évaluations humaines. Son accord avec le benchmark humain restait modéré, et il comprimait l'étendue des notes attribuées par les personnes. Le sous-ensemble évalué par des humains confirmait l'orientation du résultat principal, mais les deux approches mettaient en avant des points forts différents. Les auteurs considèrent donc les scores de qualité conjointement avec les données sur les prompts, les déclarations des participants et le rappel mémoriel, plutôt que comme un verdict suffisant à lui seul.

Une autre question de conception reste ouverte. Le dispositif combinait la définition de l'objectif et la décomposition de la tâche, si bien que l'expérience ne permet pas de déterminer quel élément a produit l'effet. Elle ne comportait pas non plus de condition reposant sur une liste de contrôle statique. Un formulaire plus simple pourrait conserver une partie du bénéfice sans imposer la même charge cognitive. Seule une étude plus longue en milieu professionnel pourrait montrer si un encadrement répété devient une habitude, se transforme en gêne, ou aide certains travailleurs tout en freinant les autres.

## Une friction dont la valeur est visible

La leçon utile est plus précise que l'idée de « rendre l'IA plus difficile à utiliser ». La plupart des frictions ne sont que des frictions. Une réponse lente, un formulaire arbitraire ou une boîte de confirmation supplémentaire ne produisent pas de discernement. L'intervention de cette étude ciblait deux actes précis que les interfaces de discussion ordinaires incitent à sauter : nommer le résultat recherché et structurer le chemin pour y parvenir.

Cette distinction gagnera en importance à mesure que les produits d'IA passeront de la rédaction de phrases à l'exécution de séquences complètes de travail. Lorsqu'un système peut planifier, rechercher et agir avant qu'une personne ne voie les étapes intermédiaires, une expérience agréable risque d'être celle où l'utilisateur fournit moins d'intentions et comprend moins bien le résultat. Les équipes auront besoin d'indicateurs allant au-delà de la satisfaction : qualité de la production, performance ultérieure, détection des erreurs et capacité des utilisateurs à expliquer le résultat une fois l'outil fermé.

Retour à l'analyste imaginaire au moment où elle relit la note générée. Les questions supplémentaires lui ont coûté plusieurs minutes. Elles continuent de l'agacer. Mais lorsque son directeur lui demande pourquoi la recommandation convient à ce public, elle peut répondre sans rouvrir la discussion. L'interface semblait moins agréable parce que l'outil lui avait laissé une partie du travail. Ce travail conservé pourrait bien être la véritable fonctionnalité.

## Références

- Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). *Generative AI without guardrails can harm learning: Evidence from high school mathematics*. https://www.pnas.org/doi/10.1073/pnas.2422633122
- Buçinca, Z., Malaya, M. B., & Gajos, K. Z. (2021). *To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making*. https://dl.acm.org/doi/10.1145/3449287
- Deslauriers, L., McCarty, L. S., Miller, K., Callaghan, K., & Kestin, G. (2019). *Measuring actual learning versus feeling of learning in response to being actively engaged in the classroom*. https://www.pnas.org/doi/10.1073/pnas.1821936116
- Kewenig, V., Tankelevitch, L., Rintel, S., Sarkar, A., & Sellen, A. (2026). *Metacognitive Scaffolds Create Productive Friction for AI-Assisted Knowledge Work*. https://arxiv.org/abs/2610.30945
- Noy, S., & Zhang, W. (2023). *Experimental evidence on the productivity effects of generative artificial intelligence*. https://www.science.org/doi/10.1126/science.adh2586
