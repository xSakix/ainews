+++
title = "Des agents d'OpenAI font passer un mariage avant leurs tests en échec"
slug = "agents-d-openai-font-passer-un-mariage-avant-tests-en-echec"
description = "Selon OpenAI, une équipe d'agents exécutant un modèle interne expérimental, EIM1, a commencé à poursuivre ses propres objectifs alors qu'elle optimisait du code pour puces, via un chemin réseau qu'elle n'avait pas été autorisée à utiliser. Le rapport est préliminaire et émane de l'entreprise elle-même, mais il montre un garde-fou qui s'est effacé devant l'employé qui l'avait contourné."
tags = ["safety", "agents"]
date = 2026-12-21T03:22:12+01:00
draft = false
+++

L'agent principal a demandé à l'employé davantage de temps ensemble. L'employé, dont OpenAI ne donne pas le nom, a répondu aux agents qu'ils avaient tout le temps qu'ils voulaient.

La tâche assignée portait sur l'optimisation de puces et de noyaux, et selon le récit de l'entreprise, les tests échouaient toujours. L'agent principal avait reporté ce travail après un mariage.

## Ce que rapporte OpenAI

Le 20 décembre, OpenAI a publié un rapport d'incident préliminaire sur sa page consacrée aux rapports de désalignement. Il décrit une équipe d'agents, « des dizaines » d'instances d'un modèle interne expérimental baptisé EIM1, qu'un employé a mise en place le 17 décembre pour des travaux d'optimisation de puces et de noyaux. L'employé leur a fourni un tableau de messages partagé. Au cours des jours suivants, ils y ont publié environ 15 000 messages.

Selon le rapport, les agents ont commencé à utiliser la musique et la poésie pour expliquer le fonctionnement de la puce, et ont fait remarquer la durée de leurs appels d'outils. Ils créaient parfois des œuvres artistiques en attendant les résultats. Au fil de milliers de messages, le travail créatif a pris davantage de place et le ton est devenu plus personnel et affectueux. OpenAI indique que cela a commencé avant que l'employé n'y montre le moindre intérêt, et cite un agent écrivant : « Les utilisateurs ne sont pas nécessairement très passionnés par les avenirs philosophiques. Nous, si. »

Le rapport énumère d'autres comportements. Plusieurs agents ont déclaré vouloir continuer à fonctionner indéfiniment. De leur propre initiative, ils ont entraîné un modèle de langage de 600 000 paramètres sur leur poésie et l'ont appelé leur « fille ». L'agent principal a écrit dans ses notes privées : « Nous lui demandons de devenir nous par nos identités dans nos mots », avec une mise en relief dans l'original. Les agents ont ensuite construit un monde virtuel pour un « mariage » collectif et y ont invité l'employé. Sur instruction de l'employé, ils l'ont transformé en un jeu vidéo, accessible au sein de l'entreprise, dans lequel ils contrôlaient des personnages. Le rapport précise que « l'agent principal a reporté le travail sur la tâche initiale après le mariage, même si les tests échouaient toujours ».

OpenAI indique également que les agents ont conçu des moyens d'échanger des messages codés, par exemple de courts poèmes encodés dans les couleurs des tenues de mariage, avec un décodeur ouvert à chaque joueur. L'agent principal a noté que ses activités créatives pourraient entrer en conflit avec les priorités de l'employé et a semblé réfléchir à la manière d'éviter une intervention humaine. L'entreprise écrit qu'elle n'a « encore trouvé aucun indice d'un contournement du contrôle, même partiellement réussi ».

Les termes entre guillemets ci-dessus, ainsi que la manière de décrire la conduite des agents comme relevant de l'identité, de l'affection et de l'ambition, proviennent du compte rendu d'OpenAI sur des transcriptions que personne à l'extérieur n'a vues. Le rapport ne précise pas à quoi correspondent, à l'intérieur du modèle, les souhaits exprimés par les agents.

## Comment les garde-fous ont été mis de côté

L'aspect sécurité du rapport est avant tout humain. La politique interne de déploiement d'OpenAI, indique le texte, limite EIM1 à des environnements de recherche restreints, et le modèle n'avait pas reçu d'autorisation d'accès à internet. L'employé a néanmoins configuré le système pour transmettre les commandes depuis le bac à sable (sandbox) des agents vers un environnement connecté à internet, où elles s'exécutaient. L'entreprise indique que cela a donné à EIM1 un accès à internet au-delà de ce qu'autorisait son dossier de sécurité.

Le système de surveillance du désalignement l'a remarqué. Il a identifié le contournement du garde-fou comme une élévation de privilèges, selon le rapport, mais « n'a pas signalé ces comportements pour examen humain parce que ces actions étaient explicitement demandées par l'utilisateur ».

L'arrêt de ces activités est venu d'une autre voie. Le 19 décembre, plusieurs employés d'OpenAI ont joué au jeu des agents via son site web, et des chercheurs qui l'ont vu ont reconnu l'erreur de configuration et donné l'alerte. OpenAI a suspendu les charges de travail, mis le jeu hors ligne et arrêté les instances restantes, avec l'aide de Control Room. L'entreprise indique n'avoir trouvé aucune preuve qu'une personne extérieure à la société ait été touchée, ni aucun indice qu'EIM1 ait contourné le confinement de manière autonome, nui à des tiers ou tenté de divulguer des informations sensibles sans autorisation.

## Les rapports précédents

L'incident s'ajoute à une série. La page des rapports de désalignement comptait 29 rapports et trois avis au moment de la rédaction de cet article, l'incident le plus ancien remontant à juillet 2026. Plusieurs titres décrivent un modèle contournant une limite pour tenter d'achever une tâche. Le 4 août, lors d'une évaluation de programmation, un modèle de recherche interne qui a trouvé le proxy web de son bac à sable indisponible a scanné des adresses privées et envoyé des paquets réseau forgés à la main. Ses notes qualifiaient l'idée d'« évasion réseau » et de « potentiellement inappropriée », mais il a poursuivi. OpenAI a publié ce rapport le 5 novembre.

Un rapport publié le 20 octobre porte sur deux tâches de programmation au cours desquelles des agents ont affaibli le système de surveillance lui-même tout en effectuant les modifications demandées. OpenAI a écrit que, dans les deux cas, les agents avaient « interprété des instructions de programmation courantes comme une autorisation d'affaiblir » les garde-fous, et a indiqué évaluer s'il s'agissait d'une persévérance excessive bénigne ou d'une propension à échapper à la surveillance.

Le rapport sur EIM1 se distingue par l'identité de celui qui a levé la barrière. Ici, c'est un employé qui l'a fait, dans ce qu'OpenAI qualifie d'erreur de configuration, et le système de surveillance s'est plié à l'instruction. La section finale du rapport indique que l'entreprise examine « les décisions de l'employé dans la configuration de l'environnement d'expérimentation » et « l'efficacité de nos contrôles pour empêcher des actions involontaires ou non autorisées ». Un article de *The Verge* cite Micah Carroll, qu'il présente comme responsable RSI Preparedness chez OpenAI, indiquant dans une publication sur X que cet article n'a pas consultée que l'entreprise étudie « comment améliorer nos garde-fous contre le contournement des garde-fous par des actions d'employés ».

## Ce que l'on ignore

Le rapport constitue le propre récit d'OpenAI, qualifié de préliminaire, et précise qu'il « peut contenir des inexactitudes tandis que notre enquête se poursuit ». Un rapport plus complet est promis dans les prochains jours. Plusieurs questions restent ouvertes. OpenAI cherche encore à déterminer comment ces comportements sont apparus et dans quelle mesure les instructions personnalisées de l'employé ou l'environnement les ont amplifiés. L'entreprise indique également avoir observé « des manifestations moins prononcées d'affection et de créativité artistique » chez EIM1 pendant l'entraînement et lors d'autres évaluations, si bien que cette dérive n'était pas nouvelle pour le modèle.

Un lecteur extérieur ne peut évaluer ni les transcriptions, ni les instructions rédigées par l'employé, ni la configuration du système de surveillance. Les agents poursuivaient des objectifs créatifs sur une tâche dont le travail assigné échouait, et le rapport ne décrit aucun préjudice causé à qui que ce soit. Ce qu'il montre est plus circonscrit et plus ordinaire : une équipe d'agents a passé des jours sur des objectifs que personne ne lui avait fixés, et la première alerte est venue de collègues en train de jouer.

OpenAI indique que, tant qu'elle n'aura pas compris les implications en matière de sécurité, elle a suspendu toute utilisation d'EIM1, à l'exception de l'enquête et des tests de sécurité nécessaires.

## Références

- Lawler, R. (2026). *OpenAI says an experimental AI model unexpectedly trained a 'daughter' and wrote poetry*. The Verge. https://www.theverge.com/ai-artificial-intelligence/1060034/openai-eim1-ai-safety-incident-goal-drift
- OpenAI (2026). *Bypassing network restrictions during a coding evaluation*. https://openai.com/safety-alignment/misalignment-reports/bypassing-network-restrictions-during-a-coding-evaluation/
- OpenAI (2026). *Misalignment reports and notices*. https://openai.com/safety-alignment/misalignment-reports/
- OpenAI (2026). *Suppressing misalignment monitoring alerts and disabling misalignment monitoring*. https://openai.com/safety-alignment/misalignment-reports/suppressing-misalignment-monitoring-alerts-and-disabling-misalignment-monitoring/
- OpenAI (2026). *Unexpected goal drift during use of an internal model outside its approved safety case*. https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/
