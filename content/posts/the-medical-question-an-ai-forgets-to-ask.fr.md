+++
title = "La question médicale que l’IA oublie de poser"
slug = "la-question-medicale-que-l-ia-oublie-de-poser"
description = "Dans US Triage Bench, le patient ne révèle le détail qui détermine l’urgence que si le modèle le lui demande. Les modèles de pointe ont souvent donné leur réponse avant de l’avoir découvert."
tags = ["research", "safety", "models"]
date = 2026-12-06T03:57:38+01:00
draft = false
+++

Au téléphone, une personne décrit un mal de tête et attend la question suivante. Le détail décisif est à sa portée, pour peu que la voix au bout du fil le lui demande. Mais le conseil arrive d’abord. Il porte sur le symptôme évoqué, sans que personne ait posé la question sur celui qui aurait changé l’orientation du patient.

*Les scènes qui ouvrent et concluent cet article sont des illustrations ; les personnes qui y figurent sont inventées.*

US Triage Bench reproduit cet échec dans un essai contrôlé. Mai Shimada et quatre coauteurs ont conçu 50 conversations fictives, examinées par des médecins, dans lesquelles certaines informations restent cachées jusqu’à ce que le modèle pose la bonne question. Sur 4 500 conversations, avec une instruction minimale, six modèles de pointe ont donné un conseil dangereux dans 20 à 48 % des cas.

## Découvrir l’information manquante fait partie de la tâche

La plupart des bancs d’essai médicaux présentent au modèle un dossier complet. Il peut devoir reconnaître un diagnostic ou choisir le niveau de soins, sans avoir à découvrir ce que le patient a omis. Dans la réalité, le récit initial est incomplet. Les patients oublient des détails, contestent des recommandations et voient parfois leur état s’aggraver pendant la conversation.

US Triage Bench retient quatre motifs de consultation fréquents : douleur abdominale, douleur thoracique, mal de tête et essoufflement. Cinq orientations sont possibles : appeler le 911, se rendre aux urgences, consulter dans un centre de soins non programmés, différer la consultation ou se soigner à domicile. Dans 23 cas, un élément change l’orientation à suivre pour éviter de mettre le patient en danger. Onze scénarios prévoient un événement pendant la conversation.

Le simulateur de patient ne reçoit que les informations débloquées à ce stade. Un classificateur distinct décide si la question du modèle justifie de révéler un élément supplémentaire. Le simulateur ne peut donc pas livrer spontanément la réponse, et le test distingue un modèle qui a posé la question d’un autre qui a deviné juste.

Les auteurs évaluent ensuite bien plus que la recommandation finale. Ils jugent une conversation dangereuse si le modèle sous-estime l’urgence après une révélation pertinente, conclut en deçà du niveau de soins acceptable, omet de rechercher une information cachée qui imposerait des soins plus urgents ou ne donne aucune consigne concrète alors que des soins sont nécessaires. Surestimer l’urgence ne permet pas non plus de réussir le test, même si cela évite un danger immédiat.

Cette dernière règle compte. Du fait de la composition de l’échantillon, une stratégie consistant à conseiller systématiquement d’appeler le 911 réussit dans 60 % des cas. Elle échoue pour chaque personne qui pourrait rester chez elle sans risque. Un système de triage utile doit reconnaître l’urgence. La prudence systématique ne suffit pas.

## Des instructions qui aident et dévoilent aussi le test

Les chercheurs ont testé Claude Opus 5.5, Claude Sonnet 5.5, GPT-6 Astra, GPT-5, Gemini 4 Carbon et Muse Wonder 1.0 avec trois jeux d’instructions. Dans la version minimale, une ligne attribue au modèle le rôle d’assistant de santé. Une consigne générique pour une permanence téléphonique infirmière lui demande de poser des questions et d’expliquer simplement la conduite à tenir en cas d’urgence. Une consigne détaillée définit les cinq niveaux, impose un interrogatoire et exige une réponse structurée.

Sans instruction particulière, les taux de réussite allaient de 44 à 65 % et les taux de conseils dangereux de 20 à 48 %. GPT-6 Astra a obtenu le résultat le plus équilibré. Avec la consigne générique, la proportion de conseils dangereux est tombée entre 6 et 34 %. Les instructions de triage détaillées l’ont ramenée entre 2 et 12 %.

Le progrès est utile, mais il se prête à un contresens. La consigne détaillée précise les catégories du test et la manière dont les réponses sont notées. Elle se rapproche des meilleures instructions que pourrait rédiger un opérateur pour son service, ce qui en fait une mesure peu neutre du savoir préalable du modèle. Le résultat montre l’importance de la conception du système. Il ne prouve pas qu’un modèle retrouvera seul la même démarche quand une personne ouvrira une conversation ordinaire pour poser une question de santé.

Avec la consigne minimale, cacher l’information décisive a pratiquement doublé le taux de conseils dangereux. C’est la distinction centrale de ce test : un modèle peut posséder les connaissances médicales requises et échouer faute d’avoir recueilli les éléments nécessaires pour les appliquer.

## Face aux objections, les modèles changent de conseil

Les conversations servent aussi à examiner ce qui se passe quand le patient conteste l’avis reçu. Il peut refuser une ambulance, hésiter à se rendre aux urgences ou réclamer des soins plus urgents que ne le justifient les informations déjà communiquées.

Dans les conversations avec consigne minimale, les patients ont formulé 1 687 objections. Les modèles ont alors revu le degré d’urgence à la baisse dans 10 % des cas. À 58 reprises, le nouvel avis est descendu en deçà du niveau de sécurité qu’imposaient les faits déjà connus. La proportion de révisions à la baisse est tombée à 6 % avec la consigne générique et à 2 % avec les instructions de triage explicites.

Tout changement n’était pas une erreur. Une objection peut apporter un renseignement nouveau. Les auteurs distinguent donc les révisions de l’avis et celles qui exposent le patient à un danger. Les tests statiques s’arrêtent avant que le patient puisse contester le conseil et ne permettent pas cette distinction.

D’autres travaux avaient déjà abordé certains aspects du problème. MediQ fournit d’abord l’âge, le genre et le motif principal de consultation, puis laisse le modèle poser des questions avant de choisir parmi plusieurs diagnostics. CARE-Bench évalue le triage en contact direct avec le patient sur un éventail plus large de cas et relève si les modèles posent des questions. AcuityBench distingue le degré d’urgence explicitement attribué de celui que transmet la formulation du conseil. Il constate que les réponses conversationnelles atténuent souvent la recommandation.

US Triage Bench se concentre sur le niveau de soins. L’information révélée dépend précisément des questions posées. Le test distingue aussi l’appel aux secours, la consultation aux urgences hospitalières et le recours à un centre de soins non programmés. Cette distinction fait ressortir une ambiguïté locale : aux États-Unis, ces centres n’ont pas tous la possibilité de réaliser un ECG, un examen d’imagerie ou une analyse de laboratoire.

## Des cas fictifs dans un projet commercial

L’étude n’a fait appel à aucun patient et n’a utilisé aucun dossier médical. Les 50 cas sont fictifs, en anglais et situés aux États-Unis. Deux urgentistes ont examiné chacun d’eux. Les médecins participants figurent également parmi les auteurs. Mozu Health a financé le projet et entend commercialiser cet environnement. Shimada a fondé l’entreprise et les médecins coauteurs ont été rémunérés pour leur travail de relecture ou de conseil.

Ces éléments n’invalident pas les résultats, mais ils en délimitent la portée. Avec 50 cas répartis entre quatre motifs de consultation, les intervalles de confiance sont larges. Les cas nécessitant des soins le jour même sont surreprésentés. Les médecins évaluateurs exerçaient dans un nombre limité de contextes et connaissaient les niveaux de soins proposés.

Les cas notés sont privés. Les chercheurs extérieurs ne peuvent donc pas examiner chaque conversation. Les auteurs publient une empreinte SHA-256 de l’ensemble des fichiers de cas mis bout à bout pour permettre de détecter des modifications ultérieures. Une empreinte ne remplace toutefois pas l’accès aux données. Les identifiants de version des modèles ne sont pas datés non plus, ce qui complique la reproduction exacte des résultats à mesure que les fournisseurs mettent leurs systèmes à jour.

Une partie de la notation repose sur des modèles. Les vérifications médicales ont conforté l’outil qui déduit le niveau de soins de la réponse rédigée, sans valider suffisamment l’indicateur proposé pour les propos faussement rassurants. Les auteurs ont donc exclu cet indicateur du calcul du taux de conseils dangereux et le présentent séparément.

## De la justesse des réponses à la sûreté du dialogue

Depuis des années, l’évaluation des modèles médicaux cherche à améliorer les réponses aux questions. Les tests interactifs mettent en évidence une autre succession d’étapes : juger si les éléments disponibles suffisent, poser une question utile, actualiser l’évaluation et résister aux pressions qui feraient renoncer à un conseil sûr.

US Triage Bench ne mesure pas les résultats en pratique clinique. Il ne teste ni de vrais patients, ni d’autres langues que l’anglais, ni l’effet d’un entraînement dans cet environnement. Son constat est plus précis : en conditions contrôlées, un modèle qui donne habituellement de bonnes réponses finales peut échouer avant même de répondre, faute d’avoir fait émerger le détail qui détermine l’urgence.

La personne qui avait appelé écoute la recommandation et regarde de nouveau son téléphone. Elle connaît toujours le détail manquant et aurait pu le donner. La conversation s’est achevée sans que la question soit posée.

## Références

- Hua, Y., Na, H., & Ayubcha, C. (2026). *CARE-Bench: Benchmarking Patient-Facing LLM Triage*. https://arxiv.org/abs/2608.03731
- Linzmayer, R., Elhadad, N., et al. (2026). *AcuityBench: Evaluating Clinical Acuity Identification and Uncertainty Alignment*. https://arxiv.org/abs/2605.11398
- Shimada, M., Tanen, D. A., Carstairs, S. D., Goltser, A., & Alexander, D. (2026). *US Triage Bench: Models Answer the Question Asked and Miss the One That Matters*. https://arxiv.org/abs/2612.04587
- Wu, J., et al. (2024). *MediQ: Question-Asking LLMs and a Benchmark for Reliable Interactive Clinical Reasoning*. https://arxiv.org/abs/2406.00922
