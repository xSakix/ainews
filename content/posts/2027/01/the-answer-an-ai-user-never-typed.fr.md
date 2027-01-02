+++
title = "La réponse qu'un utilisateur d'IA n'a jamais tapée"
slug = "la-reponse-qu-un-utilisateur-d-ia-n-a-jamais-tapee"
description = "Un agent a proposé trois formats de fichier, mais une personne en a demandé un quatrième. Trois modèles rejouant la conversation ont tous choisi Word, révélant un angle mort de la simulation d'utilisateurs."
tags = ["research", "agents"]
date = 2027-01-01T04:00:00+01:00
draft = false
+++

L'agent proposait trois façons de livrer le travail. Il pouvait produire un document Word, rédiger des fichiers Markdown ou enregistrer une narration audio. La personne au clavier a tapé quatre lettres : html. Lorsque des chercheurs ont rejoué cet échange avec trois modèles jouant le rôle de l'utilisateur, chacun a choisi le document Word. Tous trois ont répondu à la question. Aucun n'a demandé le fichier que la personne souhaitait.

Zihan Chen et ses collègues du Stevens Institute of Technology, de Columbia University et de l'University of Massachusetts Boston ont tiré cet exemple d'une conversation réelle. Leur prépublication (preprint) du 30 décembre examine ce qui se passe lorsqu'un agent rédige la question, choisit les options du menu, puis s'appuie sur un autre modèle pour jouer la personne qui répond. Ce dispositif séduit quiconque teste un assistant. Il permet à une équipe de rejouer des milliers de conversations sans recruter des milliers de personnes. Il donne aussi à un partenaire coopératif le pouvoir de faire passer une mauvaise question pour une bonne.

## Ce qu'un clic tranche

L'équipe a recueilli 21 289 questions de clarification posées à plus de 3 000 personnes. Un premier ensemble de données publiques suivait des développeurs open source travaillant avec des assistants de codage. L'autre concernait des utilisateurs grand public. Ces relevés ont conservé ce qu'une simple transcription du texte du modèle pourrait perdre : les options proposées par l'interface, celle sur laquelle la personne a cliqué et si elle a utilisé le champ prévu pour taper une autre réponse. Un clic sur le deuxième choix paraît aussi bref qu'un clic sur le premier. Il peut pourtant orienter le projet sur une autre voie.

La distinction compte lorsqu'une équipe produit se demande si une interruption en valait la peine. Un assistant qui s'enquiert d'une préférence qu'il ne connaît pas pourrait apprendre quelque chose d'essentiel en un seul tour. Un assistant qui décrit l'action qu'il avait de toute façon prévue et obtient un clic sur sa première option pourrait n'avoir obtenu qu'une autorisation, une confirmation rassurante ou presque rien. Si l'on ne regarde que les tâches menées à bien, les deux interactions peuvent sembler identiques. Les chercheurs sont revenus aux réponses que les gens ont réellement données.

Les développeurs ont confirmé la première option dans 59 % des questions. Dans 31 % des cas, ils ont réorienté l'assistant, et dans 10 %, la question est restée ouverte. Chez les utilisateurs grand public, l'équilibre a changé : 33 % ont confirmé, 46 % ont réorienté l'assistant et 21 % ont laissé la question ouverte. Une équipe qui réglerait son assistant à partir des seuls clics de développeurs pourrait considérer la confirmation comme l'issue habituelle et passer à côté de la catégorie la plus importante dans l'autre groupe. Même en pondérant les données des développeurs par personne, cette partie du résultat changeait peu, bien que les dix développeurs les plus actifs aient représenté plus d'un quart des questions.

## La réponse hors menu

Choisir la deuxième option proposée et en taper une entièrement nouvelle réorientent tous deux l'assistant. Pour un évaluateur, la différence entre les deux est lourde de conséquences. La deuxième option faisait déjà partie de la vision que l'agent avait de la tâche. Le champ de texte libre peut introduire une exigence que l'agent n'a jamais envisagée. Garder le silence est encore autre chose. Le produit pourrait devoir attendre, abandonner une étape ou poursuivre avec le choix par défaut qu'il peut justifier. Un simulateur qui clique toujours sur une réponse ne teste pratiquement aucune de ces situations.

L'équipe de Chen a rejoué un échantillon des questions observées avec trois modèles Claude. Sur ce sous-ensemble, les développeurs ont tapé autre chose ou n'ont fourni aucune réponse dans 17 % des cas. Les utilisateurs grand public l'ont fait dans 34 % des cas. Pour les modèles faisant office d'utilisateurs, le taux le plus élevé était de 4 %. Les modèles disposaient de la conversation précédant la question. Dans certaines conditions, les chercheurs leur ont même fourni des informations dont un agent ne dispose normalement pas, notamment ce que la personne a dit plus tard dans la session ou la fréquence à laquelle les gens s'écartent du menu. Donner au modèle un taux à imiter n'a pas rendu ses choix individuels semblables à la distribution humaine.

Des travaux antérieurs menés par Daeheon Jeong et ses collègues ont exploré les raisons pour lesquelles un assistant mis à contribution pour jouer l'utilisateur pourrait rester anormalement serviable. Ils ont étudié les différences à l'intérieur des modèles lorsque le même dialogue était présenté du point de vue de l'assistant ou de celui de l'utilisateur. Ajuster le signal ainsi obtenu pouvait amener un modèle à adopter un comportement plus proche de celui d'un utilisateur. Cela pouvait aussi exagérer ce comportement et noyer le profil individuel que la simulation devait reproduire. Un modèle à qui l'on demande d'être moins accommodant peut devenir un client tout aussi peu plausible dans le sens inverse.

## Quand une question change la tâche

La nouvelle étude mesure quelque chose de plus circonscrit et de plus facile à vérifier que le réalisme d'une personne simulée. Prendre le même menu, dans le même contexte, et compter les décisions que ce menu n'avait pas anticipées. Les auteurs ont publié le code et les tableaux de taux de réponse, ce qui permet à un évaluateur de distinguer une personne qui a préféré une autre option de la liste de celle qui a formulé une nouvelle exigence. Ne compter que le taux de choix de la première option mélangerait les deux. Ne compter que les tâches abandonnées laisserait échapper la personne qui est restée, a tapé quatre lettres et a sauvé le travail.

Ce que les journaux permettent d'établir a toutefois une limite. La première option d'un agent constitue une hypothèse plausible sur ce qu'il ferait sans sollicitation. Pour une question ayant reçu une réponse, les chercheurs ne peuvent pas revenir en arrière et observer le même agent accomplir la même tâche sans cette réponse. Ils proposent une expérience qui consiste à retenir certaines questions au hasard. Une équipe pourrait ainsi mesurer si l'intervention de la personne a modifié le livrable et si l'agent a suivi la correction. Les taux publiés décrivent des interactions enregistrées au sein de deux populations, et non un objectif universel indiquant à quelle fréquence un assistant devrait poser des questions.

Dans un autre échange, l'agent a demandé à un développeur comment traiter une question en double. Il proposait de la remplacer par un autre point de l'ordre du jour ou de passer son tour. Les trois modèles simulant l'utilisateur ont choisi la substitution. Le développeur a vu quelque chose d'exploitable dans cette recommandation et a demandé s'il était possible de s'en servir pour reformuler la question d'origine. Le menu avait fourni la matière première. La personne a fourni le troisième choix.

## Références

- Chen, Z., Zhu, D., Li, Z., & Zheng, L. N. (2026). *Asking or Confirming? How People and Simulated Users Answer AI Agents’ Clarifying Questions*. https://arxiv.org/abs/2612.49042
- Chen, Z., et al. (2026). *Asking or Confirming?* Code and answer-rate tables. https://github.com/ZihanChen1995/asking-or-confirming
- Jeong, D., et al. (2026). *Investigating Assistant Bias in LLM User Simulators Using a Role Vector*. https://aclanthology.org/2026.findings-emnlp.2426/
