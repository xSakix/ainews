+++
title = "L’agent savait réparer les pannes qui lui échappaient"
slug = "l-agent-savait-reparer-les-pannes-qui-lui-echappaient"
description = "Des agents capables d’améliorer leurs propres programmes ont obtenu de bons scores, mais beaucoup de défaillances leur ont échappé lorsque leur environnement a changé. Ces mêmes agents ont généralement su réparer le programme dès qu’un dispositif de surveillance extérieur les a rappelés."
tags = ["agents", "research"]
date = 2026-11-29T04:23:00+01:00
draft = false
+++

À minuit, le service disposait d’assez de machines. Au matin, la demande suivait une courbe inconnue du régulateur. Le programme continuait d’ajouter ou de retirer de la capacité selon des règles qui fonctionnaient la veille. Le score chutait sans qu’aucun contrôle donne l’alerte.

*Les scènes qui ouvrent et concluent cet article sont des illustrations ; les personnes qui y figurent sont inventées.*

Teng Cao, Yu Deng et Kristian Kersting ont introduit ce type de rupture dans cinq environnements contrôlés. Leur nouvelle prépublication pose une question précise au sujet des agents capables de s’améliorer : une fois qu’un agent a écrit puis amélioré un programme, ce programme saura-t-il reconnaître qu’un changement dans le monde qui l’entoure le met en échec ?

Souvent, la réponse était négative. Dans quatre domaines sur cinq, les contrôles que les agents avaient reçu pour consigne d’écrire ont manqué au moins la moitié des échecs. La suite est plus surprenante. Lorsque les chercheurs rappelaient les mêmes agents sans leur dire ce qui avait changé, ils parvenaient généralement à réparer les programmes.

Le système savait se rétablir. Il lui manquait un moyen fiable de savoir quand il devait intervenir.

## L’amélioration s’arrêtait au score obtenu

Ces travaux s’inscrivent dans un courant de recherche qui confie à des modèles de langage l’écriture de règles de décision exécutables. Au lieu de solliciter un modèle pour chaque action, l’agent écrit un programme dont les règles peuvent ensuite s’exécuter seules. La logique reste lisible, l’exécution coûte moins cher et, lors d’une session ultérieure, l’agent peut étudier les échecs avant de réviser le code.

Cao et Deng ont contribué à mettre au point un tel outil, Kintsugi. Celui-ci consigne les connaissances qui guident les décisions sous forme de prédicats typés, d’opérateurs, de règles de récupération et de dispositifs de surveillance. Un filtre déterministe n’accepte une modification que si le code s’exécute, passe les contrôles et améliore les performances mesurées sans compromettre les comportements protégés. L’agent améliore le programme ; le modèle lui-même ne change pas.

D’autres systèmes visent une amélioration continue sans point d’arrivée prédéfini. La Darwin Gödel Machine conserve une archive d’agents de programmation, laisse les modèles modifier leur code et retient les versions les plus performantes. Selon ses auteurs, dans un environnement isolé et sous supervision humaine, le score sur SWE-bench est passé de 20,0 à 50,0 % et celui sur Polyglot de 14,2 à 30,7 %.

Les deux approches nécessitent un arbitre pour décider des modifications à conserver. Dans la nouvelle étude, il sélectionnait les programmes selon leur réussite à la tâche. Les contrôles effectués pendant l’exécution ne recevaient aucune récompense pour leur aptitude à détecter de futurs échecs. Deux programmes pouvaient donc obtenir des scores proches même si, après le déploiement, les contrôles de l’un d’eux devaient rester silencieux en cas de panne.

## Cinq mondes ont changé après le développement

Les chercheurs ont testé les jeux d’arcade Seaquest et Kangaroo, l’environnement de survie Craftax, une simulation d’ajustement automatique de la capacité d’un service et AppWorld, où des interfaces de programmation composent un monde contrôlable. Les agents ont d’abord amélioré leurs programmes dans l’environnement initial. Puis les chercheurs ont figé chaque programme et modifié une régularité sur laquelle il pouvait s’appuyer.

La modification pouvait changer l’effet d’une action, retarder une observation, modifier la charge de travail ou donner un autre sens à une réponse d’API. La plupart des interventions ont été conçues dans des sessions isolées, sans accès au programme ni à ses contrôles. L’équipe n’a retenu que les changements après lesquels la tâche restait réalisable.

Chaque programme figé a ensuite été exécuté pendant dix épisodes. Une exécution comptait comme un échec si le programme conservait moins de la moitié de son score initial. Les chercheurs posaient alors deux questions distinctes au sujet du même échec. Les contrôles du programme avaient-ils donné l’alerte ? Rappelé sans indication sur ce qui avait changé, l’agent qui avait écrit le programme pouvait-il le réparer ?

La distinction compte. Un banc d’essai consacré à la réparation commence généralement après la découverte du problème. Un système autonome doit d’abord décider si les indices justifient le coût d’un nouvel appel au modèle.

Les contrôles écrits par Codex ont manqué 52 % des échecs dans Seaquest, 55 % dans Kangaroo, 64 % lors de l’ajustement automatique de capacité et 89 % dans la première étude sur AppWorld. Craftax faisait exception : les contrôles y ont détecté les huit échecs, sur un petit échantillon toutefois.

## Les défaillances passées inaperçues restaient réparables

Les chercheurs ont imposé un rappel après chaque échec, y compris en l’absence d’alerte. Codex a réparé 69 des 77 défaillances silencieuses dans Seaquest, les 37 survenues lors de l’ajustement de capacité et les 55 dans AppWorld. Dans l’environnement modifié, les programmes Seaquest réparés ont retrouvé 81 % de leur performance initiale, contre 5 % avant réparation.

Les traces d’exécution contenaient suffisamment d’indices pour détecter une bonne partie du problème. Un dispositif général de surveillance construit à partir d’exécutions normales n’a manqué que 5 % des échecs dans Seaquest, 18 % dans Kangaroo et aucun pour l’ajustement de capacité. Cette sensibilité s’est payée de nombreuses fausses alertes : il s’est déclenché dans 52 à 69 % des cas modifiés où la tâche continuait de fonctionner.

AppWorld a révélé une autre limite. Le programme ne pouvait pas observer directement si le rapport qu’il venait de produire était correct. Le dispositif général a manqué 61 % des échecs. Dans Craftax, les alertes étaient si nombreuses les jours sans changement que le dispositif n’y était pas utile.

Les contrôles écrits par les agents avaient une portée plus étroite. Ils vérifiaient souvent les conditions explicitement nommées dans leurs règles, en négligeant les relations statistiques présentes dans les traces. Lorsque les chercheurs ont ajouté des contrôles sur ces relations, la plupart des échecs ont cessé de passer inaperçus. Même 32 relations choisies au hasard comblaient une bonne partie de l’écart, bien qu’une sélection ciblée ait donné de meilleurs résultats.

## Une phrase a changé le code écrit par Codex

L’équipe a ensuite modifié la consigne. Elle a dit à Codex que seul l’échec d’un contrôle provoquerait le rappel de l’agent pour réparer son programme.

Les nouveaux programmes Seaquest écrits avec cet objectif ont manqué 6 % des échecs, contre 69 % pour les nouveaux programmes produits avec la consigne habituelle. Dans AppWorld, le taux d’échecs manqués est passé de 95 % à zéro selon l’estimation ponctuelle principale. Les intervalles de confiance restaient larges en raison du petit nombre de programmes et d’interventions.

Les modèles ouverts ont moins bien réagi. Avec la nouvelle consigne, trois modèles testés ont encore manqué 84 à 100 % des échecs. Les auteurs ne présentent pas cette instruction comme une solution générale. Elle a fonctionné pour le meilleur agent testé et révélé que la description de la tâche laissait implicite une exigence importante.

Des simulations de déploiement ont concrétisé la distinction. Sur dix jours simulés, un déclencheur qui rappelait le réparateur à temps permettait de récupérer une grande partie de la valeur perdue. Remplacer le réparateur par un réparateur parfait en conservant des contrôles peu sensibles n’apportait presque rien. Même le meilleur mécanicien ne peut rien faire si le voyant reste éteint.

## Les questions que le banc d’essai laisse ouvertes

L’étude porte sur cinq domaines artificiels soumis à des changements contrôlés. Les agents écrivaient leurs programmes selon des formats précis et les chercheurs savaient quelles relations figuraient dans les journaux. Dans les déploiements réels, les pannes se superposent, les traces sont incomplètes et certains changements n’ont été anticipés par personne.

L’étude définit aussi l’échec par la conservation de moins de la moitié du score initial. Selon les auteurs, des seuils de 0,3 et 0,7 ont peu modifié les résultats, mais tout seuil ramène une dégradation progressive à une décision binaire. Les dispositifs de surveillance doivent aussi composer avec une contrainte pratique : détecter chaque changement peut multiplier les appels inutiles pour des variations sans conséquence.

Ces résultats n’excluent pas que les agents puissent se surveiller eux-mêmes. Ils montrent qu’un bon score et une réparation réussie ne suffisent pas à établir qu’ils le feront. Un système peut apprendre à agir tout en conservant dans ses contrôles des hypothèses erronées, puis se taire lorsque ces hypothèses cessent d’être valables.

Sur la console du service, la charge a de nouveau changé. Cette fois, un dispositif extérieur a comparé le rapport entre demande et capacité à celui observé en temps normal. Il a ouvert une session de réparation. L’agent a examiné les traces qui étaient là depuis le matin, modifié le régulateur et rétabli le score. L’alerte était venue de l’extérieur du programme.

## Références

- Cao, T., Deng, Y., & Kersting, K. (2026). *Blind to What They Can Fix: A Detection Gap in Self-Improving Agents*. https://arxiv.org/abs/2611.29807
- Cao, T., Deng, Y., Shindo, H., et al. (2026). *Kintsugi: Learning Policies by Repairing Executable Knowledge Bases*. https://arxiv.org/abs/2605.09487
- Zhang, J., Hu, S., Lu, C., Lange, R., & Clune, J. (2026). *Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents*. https://arxiv.org/abs/2505.22954
