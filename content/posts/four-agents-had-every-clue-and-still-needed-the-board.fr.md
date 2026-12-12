+++
title = "Même avec tous les indices, quatre agents gagnent à les partager"
slug = "meme-avec-tous-les-indices-quatre-agents-gagnent-a-partager"
description = "Quatre copies d’un même modèle ont résolu 29 questions sur 60 à l’aide d’un tableau commun, contre 18 en votant séparément. En masquant le tableau, les chercheurs ont montré ce que les agents gagnaient à voir quels faits leurs coéquipiers avaient retenus."
tags = ["agents", "research"]
date = 2026-12-12T04:10:43+01:00
draft = false
+++

Quatre agents devaient choisir un site d’évacuation. Chacun disposait d’éléments à examiner. L’un d’eux a transmis une information sur les aires d’atterrissage : elles avaient été dégagées. Lors de cet essai, les quatre ont choisi la bonne réponse. L’exemple se comprend aisément. La personne chargée de choisir où atterrir voudra connaître l’avis de celle qui sait dans quel état se trouvent les aires d’atterrissage.

Plus loin dans leur rapport du 11 décembre, Ben Burtenshaw et Kashif Rasul présentent un résultat plus difficile à expliquer. Dans une expérience distincte, les chercheurs ont donné d’emblée tous les indices aux quatre agents. Aucun n’avait donc plus rien à apprendre aux autres. Pourtant, en leur permettant d’afficher des indices sur un tableau commun, les chercheurs ont fait passer le nombre de bonnes réponses de l’équipe de 18 à 29 sur 60.

## Quels indices figurent au tableau

Les chercheurs ont utilisé une version sur quatre bits de Qwen3-4B, assez petite pour fonctionner sur un ordinateur portable. Chaque agent correspondait à une conversation distincte avec le même modèle. L’équipe ne comptait ni spécialistes aux entraînements différents ni évaluateur privilégié qui aurait connu la réponse. Aucun nouveau document n’arrivait en cours de route. Le programme qui pilotait l’expérience conservait le corrigé et mélangeait les choix de réponse de la même façon pour toutes les équipes confrontées à une question donnée.

HiddenBench a été conçu autour d’un problème familier à quiconque a déjà assisté à une réunion : les faits connus de tous peuvent orienter le groupe vers une réponse plausible mais fausse. D’autres éléments, moins largement partagés, peuvent indiquer une autre piste. Dans une version de l’expérience, chaque agent disposait des informations communes et des indices attribués à sa place dans l’équipe. Dans l’autre, tous avaient tout dès le départ. Ce second dispositif permet d’étudier ce qu’apporte un message au-delà de la transmission d’une information à qui l’ignore.

Chaque membre pouvait générer jusqu’à quatre tokens pour désigner un indice ou passer son tour. Le programme recopiait le texte d’origine au tableau. Il éliminait les doublons et rejetait les renvois à des indices auxquels l’expéditeur n’avait pas accès. Un agent pouvait attirer l’attention sur un élément de preuve. Il ne pouvait ni embellir le texte, ni y ajouter une longue argumentation, ni se servir du tableau pour afficher une réponse sur un ton assuré.

Le solde du budget servait au raisonnement individuel et au vote final. Ce détail compte, car quatre copies d’un modèle peuvent facilement consommer quatre fois les ressources d’une exécution unique. Pour chacune des soixante questions réservées au test, le plafond total de génération de chaque dispositif était fixé à 64 ou à 128 tokens. Dans les équipes de quatre, les agents se partageaient ce budget. L’agent qui travaillait seul en disposait intégralement.

## L’équipe qui pouvait écrire au tableau sans pouvoir le lire

La comparaison la plus rigoureuse reposait sur une deuxième version du tableau. Le programme conservait exactement les mêmes choix d’indices à transmettre. Il déduisait du budget des agents le coût de ces choix et chaque agent gardait la trace de sa propre proposition. Puis le programme masquait le tableau une fois les messages affichés, avant de demander les réponses finales. Les agents avaient déjà payé le prix de la réunion. Ils perdaient la possibilité de voir ce que les autres avaient souligné.

Lorsque tous les indices étaient disponibles dès le départ, cette modification a fait passer l’équipe de 29 à 17 bonnes réponses. Quatre agents votant indépendamment en ont obtenu 18. Avec le budget le plus élevé, un agent seul disposant de tous les indices et de tous les tokens en a obtenu 24. Avec le tableau visible, le score a atteint 29 pour chacun des deux budgets. Le bénéfice observé dans cette expérience se dessine assez précisément : signaler un fait à un collègue pour qu’il le relise pouvait changer l’issue du vote.

Il existe une autre manière de compter les réussites des agents indépendants. Au lieu de retenir la réponse majoritaire, un correcteur disposant du corrigé peut accorder le point au groupe dès qu’un de ses membres a trouvé la bonne réponse. Avec les mêmes indices pour tous, cette règle généreuse a porté le score du groupe indépendant à 21. L’équipe qui utilisait le tableau a tout de même résolu huit questions de plus. Une procédure qui se serait bornée à sélectionner la bonne réponse parmi les quatre propositions existantes n’aurait pas pu atteindre 29.

Le cas le plus intuitif, celui où les indices étaient répartis entre les membres, a lui aussi donné un résultat moins net que ne le laisse penser l’histoire de l’évacuation. Avec le plafond le plus élevé, le tableau a permis de résoudre quinze questions sur lesquelles les votants avaient échoué. Mais l’équipe a aussi échoué sur cinq questions que les votants avaient résolues. Le gain net est de dix bonnes réponses. Une équipe qui conçoit une procédure de revue a intérêt à garder la trace de ces cinq échecs. Un message qui réoriente l’attention peut la diriger vers le mauvais indice.

## Ce qu’une équipe d’ingénieurs pourrait mesurer

Les auteurs ont publié les scripts et les résultats enregistrés, y compris les indices retenus et les votes finaux. Sur leur M3 Max doté de 64 Go de mémoire, l’ensemble de l’exercice a pris une quarantaine de minutes après le téléchargement du modèle. Pour commencer, un développeur peut examiner deux fois la même question, avec les indices communs puis répartis, et comparer le vote ordinaire aux réponses obtenues après transmission des messages. Les données enregistrées permettent de savoir exactement ce que les agents avaient le droit de lire au moment où leurs réponses ont divergé.

Les essais témoins tiennent compte du coût de la génération de texte. Ils laissent ouverte la question du coût de l’attente. Des agents indépendants peuvent travailler en parallèle, tandis qu’une équipe qui consulte un tableau doit avoir fini de choisir les messages avant que quiconque puisse les lire. Un service tenu de répondre dans un délai donné devrait aussi comptabiliser cette pause et le temps nécessaire pour sélectionner le résultat final. Fixer des budgets de tokens identiques permet de répondre à une question plus circonscrite dans des conditions plus faciles à reproduire.

L’expérience portait sur un seul modèle, une seule série de questions à choix multiple et un tableau qui n’acceptait que des renvois à des faits déjà présents dans l’énoncé. Une équipe de développement qui laisserait ses agents échanger des propositions, des résultats de tests et des objections formulées librement testerait un autre dispositif. Ici, cinq questions étaient réservées au développement. Les soixante restantes ont suffi à faire ressortir un constat plus précis qu’une victoire globale du travail en équipe : pour certains problèmes, il manquait un deuxième regard sur des éléments présents depuis le début.

## Références

- Burtenshaw, B. (2026). *Training swarms: scripts and recorded results*. https://huggingface.co/buckets/burtenshaw/training-swarms
- Burtenshaw, B., & Rasul, K. (2026). *When does it help to let a swarm talk?* https://huggingface.co/blog/training-swarms-part-2
- *HiddenBench: Assessing Collective Reasoning in Multi-Agent LLMs via Hidden Profile Tasks* (2025). https://arxiv.org/abs/2505.11556
