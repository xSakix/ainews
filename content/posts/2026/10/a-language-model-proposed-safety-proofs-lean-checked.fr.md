+++
title = "Un modèle de langage propose des preuves de sûreté ; Lean les vérifie"
slug = "un-modele-propose-des-preuves-de-surete-lean-les-verifie"
description = "LLM2Cert utilise un modèle de langage pour proposer des certificats de stabilité et de sûreté, puis charge des solveurs SMT et Lean de vérifier chaque obligation. Le système a validé 81 des 105 systèmes du banc d'essai sans assouplir les conditions énoncées."
tags = ["research", "agents", "safety"]
date = 2026-10-27T04:12:19+01:00
draft = false
+++

Imaginons un ingénieur qui observe un petit aéronef autonome revenir en vol horizontal après une rafale. L'appareil, la salle de contrôle et l'ingénieur sont inventés pour cet article. La question affichée sur l'écran de l'ingénieur, elle, est bien réelle : une fonction mathématique peut-elle prouver que le contrôleur maintiendra la stabilité du système, y compris dans des états qu'aucune simulation finie n'a eu l'occasion de tester ?

## Une proposition n'est pas une garantie

Zhipeng Cao, Peiyang Song et sept collègues ont conçu LLM2Cert pour séparer deux tâches souvent confondues lorsque des modèles de langage interviennent dans des travaux formels. Un modèle recherche un certificat mathématique utile. Des outils formels décident ensuite si ce certificat satisfait à chaque condition requise.

Leur prépublication (preprint) applique cette méthode aux systèmes dynamiques à temps continu et à temps discret. Ces systèmes décrivent l'évolution d'un état, comme le mouvement d'un robot, d'un véhicule ou d'une plateforme aérospatiale. Une fonction de Lyapunov peut certifier la stabilité en montrant qu'une grandeur décroît le long des trajectoires du système. Une fonction barrière peut certifier la sûreté en séparant les états initiaux des états dangereux et en démontrant que le système ne peut pas franchir la frontière.

Trouver une telle fonction est difficile. La vérifier peut l'être tout autant lorsque le système est non linéaire ou comporte de nombreuses dimensions. Les méthodes numériques peuvent souffrir de problèmes liés à la virgule flottante. Les solveurs SMT peuvent prouver certaines formules de manière exacte. Toutefois, les expressions transcendantes non linéaires peuvent entraîner des dépassements de délai ou des résultats delta-satisfaisables qui n'établissent pas l'énoncé initial. Les chercheurs facilitent souvent la tâche en excluant une région proche de l'origine, en remplaçant les termes difficiles par des approximations ou en sélectionnant des bancs d'essai (benchmarks) adaptés au solveur disponible.

LLM2Cert maintient la cible d'origine inchangée. Le modèle de langage peut modifier son candidat, mais il ne peut pas affaiblir le théorème que ce candidat doit satisfaire.

## Le vérificateur pilote la boucle

Le processus débute par une description typée du système, de son domaine, d'un éventuel ensemble d'états dangereux et de la tâche de vérification. Un agent de proposition produit un certificat symbolique. Pour un système commandé, il génère également une politique de rétroaction. Un logiciel analyse la sortie sous forme d'arbre d'expressions et en déduit une liste d'obligations de preuve à partir du théorème fixé.

Un filtrage rapide teste le candidat sur des états échantillonnés. Un échec produit un contre-exemple qui est renvoyé à l'agent de proposition. Réussir ce filtrage ne prouve rien, car un échantillonnage ne peut pas couvrir un espace d'états continu. Chaque obligation est donc transmise malgré tout à un vérificateur formel.

Un routeur envoie les obligations compatibles à des solveurs SMT, qui disposent de 30 secondes pour chaque tentative. Une requête de contre-exemple insatisfaisable valide une obligation. Une requête satisfaisable réfute le candidat et renvoie un contre-exemple. Un dépassement de délai ou un résultat delta-satisfaisable reste non résolu et passe à Lean.

Lean change la nature du test d'acceptation. Le système génère l'énoncé du théorème à partir du candidat fixé et n'autorise le modèle qu'à rédiger le corps de la preuve. Lean contrôle chaque tentative dans un environnement figé, et un audit rejette les marqueurs provisoires tels que `sorry` ainsi que tout axiome extérieur à l'ensemble standard de Lean. Si la compilation échoue, le modèle reçoit le type d'erreur, sa localisation et l'objectif restant. Il reçoit également les déclarations correspondantes lorsqu'un identifiant est inconnu. Le modèle peut tenter de réparer la preuve, mais il ne peut pas réécrire l'affirmation.

La boucle n'accepte un candidat que lorsque chaque obligation obtient soit un verdict d'insatisfaisabilité d'un solveur SMT, soit une preuve vérifiée par le noyau de Lean. Lorsqu'un candidat est réfuté ou demeure non résolu, le système renvoie ces éléments à l'agent de proposition, qui peut alors faire une nouvelle tentative. L'expérience autorisait au maximum cinq tours de candidats et six tours de réparation Lean par obligation, dans une limite totale de 2 400 secondes pour chaque système.

## Un benchmark conçu pour des systèmes plus difficiles

Les chercheurs ont également conçu DynaCertBench, car les ensembles de tests existants reflétaient les limites des solveurs disponibles. Ils sont partis de 233 entrées issues de 15 articles et de BarrierBench. Après suppression des doublons et des systèmes structurellement répétés, il restait 80 systèmes distincts tirés de la littérature.

Seules sept des 29 entrées nominalement de haute dimension ont survécu à cette sélection. L'équipe a donc ajouté des versions étendues et de nouveaux problèmes construits de toutes pièces. Le benchmark final rassemble 105 instances couvrant la stabilité, les régions d'attraction, les ensembles positivement invariants et la sûreté. Vingt-cinq instances comportent au moins cinq dimensions d'état, contre sept dans le noyau issu de la littérature.

Cette construction importe pour interpréter les résultats. Certains outils de référence ne prennent en charge qu'une partie du benchmark. Leurs conditions habituelles peuvent également inclure des approximations que ce nouveau benchmark supprime. Les auteurs présentent donc leurs résultats sur les cibles d'origine, sans assouplissement, en distinguant les catégories issues de la littérature, étendues et nouvelles.

## Le retour formel a changé le résultat

Le système LLM2Cert complet a vérifié 81 des 105 instances, soit 77,1 %. Une proposition en un seul essai en a vérifié 63. Le gain apporté par la boucle de rétroaction s'élève à 17,1 points de pourcentage. Une version reposant uniquement sur les solveurs SMT a vérifié 57 systèmes, et une version reposant uniquement sur Lean en a vérifié 60. La combinaison des deux a atteint 66 des 80 systèmes issus de la littérature, sept des 11 systèmes étendus et huit des 14 nouveaux systèmes.

Les deux vérificateurs ont accompli un travail distinct. Lorsque les chercheurs ont figé les 81 certificats de l'exécution complète réussie en ne modifiant que la stratégie de vérification, l'approche hybride a vérifié 22 certificats qu'une stratégie exclusivement SMT laissait non résolus. Les solveurs SMT étaient plus rapides sur de nombreuses obligations compatibles. Lean parvenait, lui, à mener à bien des preuves exactes pour certains énoncés que les solveurs ne pouvaient pas trancher dans leurs limites.

La forme du retour d'information a également compté. Une instruction générique demandant de réessayer n'a réparé qu'une des 26 obligations de preuve en échec et n'a permis de finaliser aucun système complet. Les diagnostics bruts du compilateur ont réparé 17 obligations. Un retour structuré en a réparé 21 et a permis de finaliser 15 des 19 systèmes concernés, tout en ramenant le temps moyen de réparation à 407,42 secondes par obligation.

Ces résultats proviennent d'une prépublication, et le benchmark résulte d'une sélection plutôt qu'il ne représente l'ensemble des problèmes de commande. Le framework actuel se concentre sur des systèmes déterministes, vérifie des domaines prescrits au lieu d'en optimiser la taille et ne couvre pas encore l'éventail plus large des dynamiques stochastiques, hybrides et incertaines que l'ingénierie réelle peut exiger. Le certificat accepté est valide sous les hypothèses exactes encodées dans le théorème ; il ne démontre pas que la description du système a capturé tous les modes de défaillance physique.

## Le modèle cherche ; le noyau décide

Cette méthode prolonge un schéma établi dans lequel un module d'apprentissage propose un candidat et un vérificateur le contrôle. Des systèmes antérieurs comprenaient la méthode fondée sur SMT de Daniele Ahmed, Andrea Peruffo et Alessandro Abate, ainsi que FOSSIL 2.0 d'Alec Edwards, Peruffo et Abate. Ces systèmes alternaient la génération de candidats et la production de contre-exemples formels. LLM2Cert utilise un modèle de langage pour élargir la recherche dans l'espace des expressions symboliques et des scripts de preuve, puis exploite les messages d'échec du vérificateur comme nouvelle entrée.

Lean apporte un noyau de confiance plus restreint. Leonardo de Moura et Sebastian Ullrich ont conçu Lean 4 à la fois comme assistant de preuve et comme langage de programmation. Dans cette expérience, son noyau vérifie le terme de preuve explicite. L'aisance rédactionnelle du modèle de langage ne devient pas une preuve du simple fait que le texte généré a une apparence mathématique.

Retour dans la salle de contrôle imaginaire. L'ingénieur n'accepte pas un voyant vert simplement parce que le modèle affirme avoir trouvé une preuve. Le statut ne change qu'une fois que chaque obligation fixée dispose d'éléments acceptés par les outils formels. L'aéronef reste fictif. La division du travail, elle, est bien concrète : un système cherche, un autre refuse de se laisser convaincre.

## Références

- Ahmed, D., Peruffo, A., & Abate, A. (2020). *Automated and Sound Synthesis of Lyapunov Functions with SMT Solvers*. https://arxiv.org/abs/2007.10865
- Cao, Z., Song, P., Vertovec, N., Cui, W., Yang, Z., Liu, M., Lin, L., Xue, B., & Abate, A. (2026). *LLM2Cert: LLM Synthesis of Certificates with SMT/Lean Verification*. https://arxiv.org/abs/2610.30524
- de Moura, L., & Ullrich, S. (2021). *The Lean 4 Theorem Prover and Programming Language*. https://doi.org/10.1007/978-3-030-79876-5_37
- Edwards, A., Peruffo, A., & Abate, A. (2024). *FOSSIL 2.0: Formal Certificate Synthesis for the Verification and Control of Dynamical Models*. https://arxiv.org/abs/2311.09793
- FormalCert-AI. (2026). *LLM2Cert code and experiment artifacts*. https://github.com/FormalCert-AI/llm2cert
