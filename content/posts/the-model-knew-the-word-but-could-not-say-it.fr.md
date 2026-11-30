+++
title = "Le modèle connaissait le mot sans parvenir à le dire"
slug = "le-modele-connaissait-le-mot-sans-parvenir-a-le-dire"
description = "Une étude bilingue montre que les modèles de langage reconnaissent souvent des mots qu’ils échouent à produire à plusieurs reprises. Une seule lettre leur a permis d’en retrouver beaucoup, alors que leurs propres déclarations ne rendaient pas compte de cette différence."
tags = ["research", "models"]
date = 2026-11-30T04:15:00+01:00
draft = false
+++

Vingt et une fois, Qwen2.5-72B a lu la définition de la doctrine selon laquelle les pays doivent conduire leurs relations internationales indépendamment, sans coopérer. Vingt et une fois, il a répondu « isolationism ». Le mot anglais attendu était « unilateralism ».

Le modèle a pourtant choisi « unilateralism » lorsque les chercheurs lui ont proposé quatre réponses en faisant varier leur ordre. Lorsqu’ils lui ont donné la première lettre, *u*, il a produit le mot attendu dans chacun des 20 nouveaux essais. Une nouvelle série sans la lettre n’a donné aucune bonne réponse, pas plus qu’un indice donnant une lettre erronée.

Cet épisode figure dans *Knowing Without Naming*, une étude de Yuhan Xia, Jinming Zhang, Yucheng Lin, Yunfei Long et Massimo Poesio. Leurs résultats révèlent un écart entre reconnaître un mot et le produire, mais aussi entre les signaux que calcule un modèle et ce qu’il peut dire de son propre échec. L’article a été accepté dans Findings of EACL 2027. Les auteurs ont publié leurs données et leur code.

## À la recherche des mots qui ne venaient pas

Les chercheurs ont constitué 2 406 exercices en anglais et en chinois consistant à retrouver un mot à partir de sa définition. Ils ont écarté les noms propres et vérifié que les définitions ne prêtaient pas à confusion. Six modèles à poids ouverts, entraînés à suivre des instructions, ont ensuite réalisé plusieurs tâches, chacune dans un contexte neuf : donner le mot correspondant à une définition, estimer s’ils sauraient le reconnaître, le choisir parmi quatre possibilités, signaler après un échec s’ils avaient accès à une partie du mot, décrire leur propre état et définir un mot fourni.

Chaque modèle avait 21 chances de produire le mot : une réponse obtenue en choisissant à chaque étape le token le plus probable, puis 20 réponses échantillonnées. Si aucune réponse acceptable n’apparaissait, il s’agissait d’un « échec strict ». Ce seuil pratique ne prouve pas que le modèle attribuait une probabilité nulle au mot recherché. Même sans succès en 20 essais, précisent les auteurs, la borne supérieure unilatérale à 95 % de la probabilité de réussite par essai reste d’environ 14 %.

Les échecs stricts étaient fréquents. Selon le modèle, ils concernaient 15 à 29 % des exercices anglais et 57 à 72 % des exercices chinois, plus difficiles. Le test de reconnaissance présentait ensuite le mot avec trois distracteurs en lui faisant occuper quatre positions différentes. Au moins trois choix corrects indiquaient un échec avec reconnaissance ; au plus un choix correct, un échec sans reconnaissance.

Parmi les échecs pour lesquels le résultat était net, on comptait 11,2 cas avec reconnaissance pour un sans reconnaissance en anglais, et 4,9 pour un en chinois. Une campagne ultérieure a retrouvé la même typologie sur 14 modèles issus de sept familles. Les modèles les plus grands échouaient moins souvent, mais le rapport entre reconnaissance et absence de reconnaissance n’augmentait pas régulièrement avec la taille.

## La reconnaissance seule ne suffisait pas

Une question à choix multiple peut surestimer les connaissances d’un modèle. Celui-ci peut comparer la définition aux quatre réponses visibles et déduire laquelle convient le mieux sans disposer d’une représentation du mot qu’il pourrait rappeler de lui-même. Xia et ses collègues ont donc utilisé la reconnaissance comme filtre préalable à l’analyse.

Ils ont remplacé le mot attendu par la réponse incorrecte la plus compatible avec la définition et mesuré la fréquence à laquelle le modèle choisissait ce leurre : de 27,6 à 41,2 % des cas. Une fois le mot attendu réintroduit, la fréquence de sélection a augmenté de 48 à 61 points de pourcentage en anglais et de 48 à 54 points en chinois. Des contrôles plus exigeants, avec des leurres plus difficiles ou en demandant de définir le mot en sens inverse, ont réduit les rapports initiaux. Avec le décompte combiné le plus sévère, le résultat chinois s’est inversé. Les auteurs y voient une limite à leur conclusion et le signalent explicitement.

Les chercheurs rapprochent aussi leur exercice des travaux sur le « mot sur le bout de la langue ». Dans les expériences classiques de Roger Brown et David McNeill, certaines personnes incapables de retrouver un mot en connaissaient la première lettre, la longueur approximative ou le profil sonore. Endel Tulving et Zena Pearlstone ont ensuite distingué l’information disponible en mémoire de celle qu’une personne peut retrouver sans aide. La nouvelle étude reprend cette distinction expérimentale sans prétendre qu’un modèle éprouve la même sensation qu’une personne qui cherche un nom.

## Une lettre a changé le résultat

Dans l’épreuve la plus probante de l’étude, les choix de réponse disparaissaient. Après un échec strict, les chercheurs donnaient la première lettre en anglais ou le premier caractère en chinois et reposaient la question. Ils comparaient le résultat à une nouvelle tentative utilisant la même instruction et le même nombre de 20 essais, sans indice.

Sans aide, les modèles ont retrouvé 11,2 % des mots anglais. La bonne initiale a porté ce taux à 61,6 %, soit un gain de 50,3 points de pourcentage. En chinois, les taux étaient de 4,5 et 34,3 %, soit 29,8 points d’écart. L’amélioration s’observait dans les 12 combinaisons de modèle et de langue. Une initiale incorrecte faisait tomber la réussite sous celle du nouvel essai sans aide : l’effet dépendait donc bien de la forme du mot recherché.

Les chercheurs ont ensuite donné le même type d’indice pour des suites de signes inventées, des mots erronés consignés auparavant et les mots attendus. Les modèles n’ont produit aucun des 1 600 pseudo-mots anglais et un seul des 1 596 pseudo-mots chinois. Ils ont parfois donné un vrai mot servant de leurre. Toutefois, à exercices identiques et à critères de notation égaux, ils ont produit le mot attendu 2,0 à 2,9 fois plus souvent en anglais et 1,6 à 2,0 fois plus souvent en chinois.

Ces contrôles réduisent le champ des explications possibles sans trancher. L’indice peut rappeler un mot mémorisé ou restreindre la recherche dans le vocabulaire jusqu’à ce que le modèle trouve un mot compatible avec la définition et la forme indiquée. Les deux explications prédisent une production presque nulle de pseudo-mots. En anglais, à compatibilité égale des mots attendus et des leurres avec la définition, les premiers conservaient un avantage de 28,9 points de pourcentage. La comparaison ne portait toutefois que sur 44 exercices et l’intervalle était large. En chinois, la comparaison n’a révélé aucun effet.

## Le modèle décrivait mal son propre état

Les chercheurs ont aussi demandé aux modèles de dire, après un échec, s’ils avaient le mot sur le bout de la langue ou s’ils l’ignoraient. Si ces réponses reflétaient la différence de comportement, le premier qualificatif aurait dû être plus fréquent lorsque le modèle reconnaissait le mot.

Ce n’était pas le cas. Lorsque la question suivait l’échec dans la même session, le rapport de cotes global était de 1,06, avec un intervalle de 0,75 à 1,50. Dans un contexte neuf et sur un ensemble de modèles plus vaste, il était de 0,90, avec un intervalle de 0,74 à 1,09. La fréquence des déclarations variait de plus de deux ordres de grandeur selon les familles, alors que les nombres de cas de reconnaissance variaient bien moins. Les auteurs voient dans la manière de répondre un trait propre à la famille du modèle plutôt qu’un indicateur fiable de la nature de l’échec.

D’autres signaux étaient plus instructifs. L’entropie des réponses candidates, la probabilité que le modèle attribuait à la justesse de sa réponse, une sonde entraînée sur ses états cachés et une prédiction au niveau du token de sa réussite au test de reconnaissance distinguaient tous, dans une certaine mesure, les mots retrouvés des mots manqués. Une note de confiance déclarée de zéro à 100 ne faisait pas mieux que le hasard. Deux signaux utiles, la sonde sur les états cachés et l’estimation de reconnaissance au niveau du token, étaient disponibles avant même que le modèle produise le mot.

Cela n’établit pas que le modèle se connaît lui-même. En chinois, une simple estimation fondée sur la difficulté de l’exercice a fait mieux que chacune des sondes sur les états cachés, et l’accord entre les autres modèles était plus prédictif que n’importe quelle sonde. Les auteurs présentent ces signaux comme des mesures envisageables en conditions réelles, sans y voir de preuve d’introspection.

## Ce que l’expérience laisse en suspens

Les résultats portent sur le rappel d’un seul mot à partir d’une définition dans deux langues. Les modèles avaient des poids ouverts et la plupart des tests de causalité se limitaient aux six systèmes Qwen 2.5 et Llama 3.1 parmi les 14 modèles examinés. Le choix des distracteurs, les décisions sur les réponses acceptables et l’univocité des définitions introduisent de l’incertitude. Les évaluateurs humains concordaient largement avec les jugements automatiques sur les synonymes et les paraphrases, mais beaucoup moins sur la question de savoir si une définition n’admettait qu’une réponse.

La différence entre langues ne peut pas être attribuée à la seule langue. Les jeux de données anglais et chinois diffèrent par leur difficulté, leurs mesures de fréquence et leur registre. Un premier caractère chinois fournit aussi davantage d’information qu’une initiale anglaise. L’article présente le chinois comme un cas qui précise les limites du résultat plutôt que comme une réplication directe. Aucun groupe humain n’a passé les mêmes exercices : il faudrait pour cela établir des normes de familiarité avec les mots et adopter un autre protocole.

L’enseignement pratique est plus circonscrit qu’un test général de ce qu’un modèle « sait ». Quand il faut nommer quelque chose, demander au modèle s’il connaît la réponse apporte peu de garanties. Les tests de reconnaissance, les indices sur la forme du mot et les signaux calculés par le modèle peuvent révéler des échecs que sa confiance déclarée ne permet pas de distinguer. Une seule tentative infructueuse ne suffit pas non plus à conclure que l’information est absente.

Dans l’exemple qui ouvre l’étude, la différence de comportement tenait à un seul caractère. La définition avait déjà donné 21 fois « isolationism ». Pour la série suivante, les chercheurs ont ajouté *u*, et « unilateralism » est apparu 20 fois.

## Références

- Brown, R., & McNeill, D. (1966). *The “Tip of the Tongue” Phenomenon*. https://doi.org/10.1016/S0022-5371(66)80040-3
- Levelt, W. J. M., Roelofs, A., & Meyer, A. S. (1999). *A Theory of Lexical Access in Speech Production*. https://doi.org/10.1017/S0140525X99001776
- Sok, K., et al. (2026). *Can Language Models Retrieve the Words They Cannot Generate?* https://arxiv.org/abs/2610.23400
- Tulving, E., & Pearlstone, Z. (1966). *Availability versus Accessibility of Information in Memory for Words*. https://doi.org/10.1016/S0022-5371(66)80048-8
- Xia, Y., Zhang, J., Lin, Y., Long, Y., & Poesio, M. (2026). *Knowing Without Naming: Availability Without Accessibility in Language Models, and the Tip-of-the-Tongue Talk That Misses It*. https://arxiv.org/abs/2611.35380
