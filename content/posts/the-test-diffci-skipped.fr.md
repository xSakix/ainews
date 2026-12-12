+++
title = "Le test écarté par DiffCI et la défaillance passée inaperçue"
slug = "le-test-ecarte-par-diffci-et-la-defaillance-passee-inapercue"
description = "DiffCI a laissé passer une défaillance parce qu’un test lisait un fichier sans l’importer. Trois études publiques montrent que l’intérêt de réduire le nombre de tests exécutés dépend de ce qu’on choisit de compter."
tags = ["agents", "tools", "projects"]
date = 2026-12-11T04:09:48+01:00
draft = false
+++

Le 26 novembre, une modification de DentalPresence a changé la manière dont la page d’un cabinet dentaire lisait le profil du cabinet. Un test couvrait précisément ce type de modification. Il ouvrait le fichier source de la page, le lisait comme du texte et y cherchait un motif. Lorsque DiffCI a dressé la liste des tests à exécuter, il a écarté celui-là.

La suite complète de tests a détecté la défaillance. Deux commits plus tard, le correctif était en place. Entre-temps, une autre compilation avait échoué pour la même raison. Qui comptait les compilations en échec voyait deux voyants rouges. Qui cherchait à comprendre ce qui avait échappé au sélecteur de tests trouvait une seule erreur nouvelle et un récit assez précis des circonstances.

Aditya Kale, principal responsable de la maintenance de DiffCI, a publié ce récit en parallèle d’un relevé des performances de l’outil qu’il tient à jour. Pour un développeur qui envisage d’accélérer les tests, il en ressort une piste particulièrement utile à explorer dans le code. Parmi les tests se trouve peut-être un fichier qui dépend d’un autre sans jamais l’importer.

## Un lien invisible dans le graphe

Un import laisse une trace visible. Une page appelle une fonction d’un module, un autre module importe cette page et un test importe le second module. À partir d’une fonction modifiée, un programme peut remonter ces liens pour dresser la liste des tests susceptibles de solliciter le code modifié. Le principe vaut aussi d’un paquet à l’autre quand la configuration de compilation décrit les liens entre eux.

Un test qui traite le code source comme un document entretient un autre rapport avec le programme. Il peut vérifier la présence d’une expression précise sans exécuter une seule ligne du fichier. Pour qui lit le test et y voit le chemin d’accès, la dépendance saute aux yeux. Pour un outil qui suit les imports, la piste s’arrête avant d’atteindre cet indice.

Kale a proposé de suivre les chemins d’accès inscrits en toutes lettres dans les tests pour lire des fichiers. Le sélecteur disposerait ainsi d’un lien concret à suivre dans des cas comme celui de la page du cabinet. On comprend aussi pourquoi l’outil recommande souvent de tout exécuter dès qu’une modification touche à la configuration. Une petite retouche du manifeste d’un paquet peut affecter une grande partie du projet sans que le graphe permette d’en délimiter le périmètre de façon fiable.

## Quelles modifications ont réellement provoqué une défaillance ?

Le chiffre le plus séduisant du relevé est celui d’une défaillance manquée sur 142 décisions vérifiées d’écarter des tests. Or seules trois de ces 142 modifications ont donné lieu à une exécution en échec. Les nombreuses compilations réussies montrent que le sélecteur avait souvent de la marge pour gagner du temps. Elles renseignent peu sur sa capacité à repérer le test précis qui passera au rouge.

Même l’exécution complète avait ses limites. Une série de tests de routage de DentalPresence utilisait un environnement distinct et ne figurait pas dans la comparaison. Une défaillance passée inaperçue à cet endroit ne pouvait donc jamais entrer dans le décompte. Le relevé distingue cette lacune d’un contrôle réussi, un détail important pour les équipes qui exécutent leurs tests d’intégration et leurs tests unitaires dans des tâches distinctes.

Dans une autre étude, Kale est parti des compilations en échec de deux dépôts développés avec des agents de programmation. Il a rejoué chaque modification dans un conteneur distinct. Quand une étape échouait, il la relançait sur la version précédant la modification. Si cette version passait le test, la nouvelle modification avait introduit une défaillance. Si elle échouait aussi, il fallait remonter plus loin dans l’historique pour en trouver l’origine.

Environ sept commits en échec sur dix avaient hérité d’un problème antérieur. Sur les 38 qui avaient introduit une défaillance, les contrôles locaux en auraient détecté 32 avant l’envoi au dépôt. Les six cas restants témoignent d’un risque différent de celui du seul test manqué dans le premier relevé. En rejouant les modifications, Kale cherchait ici à mesurer à quelle fréquence l’ensemble du processus, tous contrôles confondus, aurait averti un développeur à temps.

L’équipe a aussi introduit délibérément 393 petites erreurs, en modifiant notamment des comparaisons et des conditions aux limites. La suite complète en a détecté 186. Les tests sélectionnés en ont repéré 185 sur ces 186. À ne retenir que ces deux derniers chiffres, on risque de passer à côté de la lacune la plus importante. Plus de la moitié des défauts artificiels ont échappé à la détection même quand tous les tests ont été exécutés. Élargir la sélection d’un test ne permet pas de détecter un défaut qu’aucun test ne sait reconnaître.

## Où passent les minutes

Pour comparer les temps d’exécution, Kale a retenu six fusions dans l’historique du dépôt public de Cal.com. Les chercheurs ont exécuté les tests dans leur propre environnement. Cal.com n’a pas participé à l’essai. Une règle fixée à l’avance a servi à choisir cinq des six fusions, ce qui limitait la possibilité de retenir les exemples les plus flatteurs une fois les durées connues.

Le sélecteur a choisi entre un et cinq fichiers sur environ 250. Temps d’analyse compris, la durée de l’étape de test a diminué de 86 % à 91,6 % selon les cas. Pour un développeur attendant la fin de toute la procédure, la différence aurait été moindre. Dans les deux cas, il fallait encore installer les dépendances et préparer l’environnement. Une fois ces étapes prises en compte, le gain tombait à 44,2 %.

La distinction compte lorsqu’un agent de programmation répète plusieurs fois un contrôle sur la même machine. Les dépendances peuvent déjà y être installées. Une nouvelle instance de travail d’un service d’intégration continue peut devoir les télécharger à chaque exécution. Une même sélection peut réduire fortement l’attente dans un cas et modestement dans l’autre, même si les tests eux-mêmes prennent exactement le même temps.

Depuis le 28 novembre, les deux dépôts suivis par Kale dans son propre relevé laissent DiffCI choisir les tests à exécuter lors des compilations habituelles. Chaque nuit, ils exécutent toujours la suite complète et consignent les défaillances qui ont échappé aux tests ciblés. Le 26 novembre, il avait fallu ce second regard sur le code pour révéler le lien entre la page d’un cabinet dentaire et un test qui l’ouvrait comme un simple texte.

## Références

- DiffCI (2026). *DiffCI Core*. https://github.com/DiffCI/core
- Kale, A. (2026). *Change-aware test selection on cal.com*. https://diffci.com/case-studies/calcom
- Kale, A. (2026). *Two months of DiffCI on its own repositories*. https://diffci.com/case-studies/dogfood-record
- Kale, A. (2026). *Would DiffCI have caught agent-introduced CI breakage before the push?* https://diffci.com/case-studies/agent-breakage-replay
