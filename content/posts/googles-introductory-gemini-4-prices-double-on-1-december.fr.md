+++
title = "Les tarifs de lancement de Gemini 4 doublent le 1er décembre"
slug = "les-tarifs-de-lancement-de-gemini-4-doublent-le-1er-decembre"
description = "Le 1er décembre, Google fera passer les tarifs catalogue de Gemini 4 Carbon et Argon de 2 et 10 dollars à 4 et 20 dollars par million de tokens, après trois semaines de prix de lancement. La même semaine, des utilisateurs de son agent de programmation Antigravity ont mesuré un quadruplement non annoncé du quota consommé. Ces deux changements touchent les développeurs qui établissent leur budget en tokens."
tags = ["business", "tools"]
date = 2026-11-30T03:12:00+01:00
draft = false
+++

Le 26 novembre, un développeur qui publie sous le nom de mascarenhas a exécuté deux fois la même tâche sur une machine sous Fedora 45, une fois avec la version 1.5.16 d’Antigravity, l’agent en ligne de commande de Google, puis avec la 1.5.17. Il a utilisé un agent personnalisé sur Gemini 4 Neon et relevé la part de quota hebdomadaire consommée à chaque exécution. Avec la 1.5.16, un point de pourcentage de son quota couvrait l’équivalent d’environ 6,00 dollars d’utilisation de l’API. Avec la 1.5.17, il couvrait 1,50 dollar. Le rapport était de 4,001. Les volumes étaient proches : 740 tokens en entrée et 2 441 en sortie avec l’ancienne version, contre 737 et 3 066 avec la nouvelle. La hausse venait donc du prix par token, pas d’une augmentation de l’usage.

Le développeur a signalé une régression. Le lendemain, un responsable de la maintenance a clos le signalement en écrivant : « C’est voulu, ce n’est pas une régression. » Il a expliqué que les conversations avec un agent personnalisé « sont facturées comme des requêtes d’agent personnalisé, qui entament le quota plus rapidement que l’agent par défaut ». La réponse a recueilli environ 520 pouces vers le bas.

## Le tarif qui prend fin le 30 novembre

Le changement dans Antigravity est passé sous silence. Celui qui figure sur la page des tarifs de l’API Gemini est annoncé en toutes lettres. Gemini 4 Carbon, le modèle de raisonnement le plus performant de Google, est accessible à tous les développeurs payants depuis le 10 novembre. Ce jour-là, le journal des modifications parlait d’un « tarif de lancement » de 2,00 dollars par million de tokens en entrée et 10,00 dollars en sortie « jusqu’au 30 novembre 2026 inclus ». La page tarifaire précise désormais la suite pour Carbon comme pour Gemini 4 Argon. À partir du 1er décembre, l’entrée coûte 4,00 dollars et la sortie 20,00 dollars ; le tarif réduit de l’entrée mise en cache passe de 0,10 à 0,20 dollar. Les formules Batch et Flex passent de 1 et 5 dollars à 2 et 10 dollars, et la formule Priority de 3,60 et 18 dollars à 7,20 et 36 dollars. Chaque ligne double.

Deux autres modèles de la famille échappent à ce calendrier. Gemini 4 Neon reste affiché à 3 et 15 dollars et Gemini 4 Hydrogen à 1,50 et 7,50 dollars, sans date de fin dans les deux cas. Dès le 1er décembre, Carbon et Argon coûteront donc plus cher par token que Neon, alors que l’ordre était jusque-là inverse.

## Ce qu’achète un token

Le prix par token renseigne peu sur la facture, comme l’indique la documentation de Google. Carbon « consomme plus de tokens de raisonnement par tour qu’Argon pour les tâches complexes », et ces tokens sont facturés en sortie. Le guide de migration conseille aux développeurs qui passent d’Argon à Carbon de conserver le niveau de raisonnement moyen, choisi par défaut, sauf si leur tâche exige davantage. En annonçant la disponibilité générale de Carbon, Google présentait Argon comme « le choix idéal pour la majorité des travaux d’ingénierie logicielle et des métiers de la connaissance » et disait avoir conçu Carbon pour les tâches « qui mettent à l’épreuve les limites de l’intelligence d’un modèle ». Google revendique aussi un coût par tâche inférieur à celui du meilleur modèle concurrent derrière le sien sur les bancs d’essai cités. Ces chiffres proviennent de l’entreprise et la page ne précise pas s’ils reposent sur le tarif de lancement.

Le calcul en dépend. Une équipe qui a transféré une tâche d’Argon à Carbon en novembre payait le même tarif par token, mais consommait davantage de tokens par tour. En décembre s’y ajoute le doublement du tarif. Ni la grille ni la documentation ne chiffrent l’effet cumulé pour une charge donnée, alors que c’est précisément le montant nécessaire pour établir un budget. Pour le connaître, il faut exécuter la tâche sur les deux modèles et relever le compteur.

## Le compteur à l’intérieur du produit

Le fil de discussion sur Antigravity illustre l’autre moitié du problème. Beaucoup de développeurs ne paient pas au token. Leur abonnement donne droit à un quota hebdomadaire et à un quota par tranche de cinq heures, sans que le nombre de tokens correspondant à un point de pourcentage soit publié. Une variation de ce taux de conversion ne se voit pas sur une grille tarifaire. Elle se manifeste par une jauge qui descend plus vite.

C’est ce que décrivent les messages suivants. Un utilisateur écrit avoir épuisé son quota de cinq heures en 45 minutes au lieu des quatre à cinq heures habituelles. Un autre parle de dix minutes. Plusieurs affirment qu’aucune note de version ne mentionnait le changement. L’un d’eux renvoie à une lettre ouverte demandant à Google d’annoncer les modifications de quotas avant leur entrée en vigueur. Sur une machine Windows, un utilisateur a observé une consommation d’environ 1,05 fois la normale plutôt que quatre fois supérieure. Sur un projet Enterprise Plus avec la version 1.5.20, un testeur a vu les agents personnalisés et l’agent par défaut consommer le même quota par token. Les échantillons sont petits et l’effet peut dépendre de l’offre, de la plateforme et de la version. Le responsable confirme que les agents personnalisés consomment le quota plus vite, sans en préciser le taux. Le facteur de 4,00 relevé par mascarenhas est la mesure d’une seule personne sur une offre grand public.

Le responsable a conseillé d’exécuter l’outil sans l’option `--agent` et de placer les instructions dans AGENTS.md, GEMINI.md ou dans des compétences. Cette solution de remplacement n’est possible que parce que le tarif de l’agent par défaut est resté stable. La fonctionnalité est restée identique, mais son prix a changé.

## Deux manières de changer un prix

Ensemble, ces événements montrent comment évoluent les coûts des développeurs sur ce marché. Le premier changement est annoncé plusieurs semaines à l’avance sur une page tarifaire, avec une date et le nom du produit concerné. C’est le plus honnête des deux, mais il touche quand même les équipes qui ont construit leur flux de travail quand le tarif était bas. L’autre changement est un multiplicateur interne à un outil client, découvert par un utilisateur muni d’un tableur, confirmé après coup par un responsable et, à en juger par le fil de discussion, absent des notes de version.

Ni l’un ni l’autre n’a rien d’exceptionnel. Un prix de lancement vise à encourager l’usage et le fournisseur est libre d’y mettre fin à la date indiquée. Une facture qui monte parce que l’usage augmente et une facture qui monte parce que le fournisseur modifie son tarif ont deux causes différentes, que l’abonné n’a aucun instrument pour distinguer. Dans le fil, un utilisateur demande comment établir un budget si le prix des tokens peut changer sans préavis. Le 1er décembre, le premier de ces tarifs double à une date annoncée par Google. Le second peut encore changer sans la moindre échéance annoncée.

## Références

- Google. (2026). *Gemini Developer API pricing*. https://ai.google.dev/gemini-api/docs/pricing
- Google. (2026). *Gemini API changelog*. https://ai.google.dev/gemini-api/docs/changelog
- Google. (2026). *What's new in Gemini 4 Carbon*. https://ai.google.dev/gemini-api/docs/whats-new-gemini-4-carbon
- Google. (2026). *Gemini 4 Carbon is now available*. https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/
- mascarenhas et al. (2026). *agy acp --agent custom-agent consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16*, issue 1890, google-antigravity/antigravity-cli. https://github.com/google-antigravity/antigravity-cli/issues/1890
