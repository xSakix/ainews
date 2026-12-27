+++
title = "Le verdict d'entreprise qui change selon la question"
slug = "le-verdict-d-entreprise-qui-change-selon-la-question"
description = "Deux chercheurs ont demandé à vingt modèles de juger les mêmes cas d'entreprise en variant les formulations. Même une recommandation ayant résisté à cent appels répétés pouvait changer de sens."
tags = ["research", "business"]
date = 2026-12-27T04:03:37+01:00
draft = false
+++

Un abonnement coûte 49 euros. Quelqu'un doit décider s'il convient de le porter à 55 euros. Ces deux montants sont restés inchangés tandis que des chercheurs soumettaient la décision à des modèles de langage à maintes reprises. L'équipe pouvait varier la manière de poser la question, ou envoyer exactement les mêmes mots et observer ce qui revenait. Un responsable qui demande un second avis à un chatbot en appuyant sur « réessayer » ne fait que la seconde chose.

Michele Grazioli et Giovanni Cugliari, de Vedrai, ont fait de cette distinction l'objet d'une expérience préenregistrée. Ils ont choisi huit décisions du genre de celles qu'une entreprise pourrait soumettre à un conseiller. L'une portait sur le recrutement d'un deuxième directeur commercial pour 85 000 euros. Une autre demandait s'il était pertinent de sous-traiter une pièce à 16,50 euros lorsque l'alternative coûtait 18 euros par unité. Une troisième fournissait au modèle une année de chiffres de ventes et l'interrogeait sur le trimestre suivant. Chacune appelait un jugement qui pouvait raisonnablement pencher d'un côté ou de l'autre. Les chercheurs pouvaient ainsi compter les recommandations sans prétendre savoir ce que seraient réellement les ventes du trimestre suivant.

## Cent réponses à une même question

Prenons ce que cent appels peuvent établir. Si un modèle approuve la hausse de prix à presque chaque appel, l'équipe a appris quelque chose d'utile sur la reproductibilité de cet échange. Elle peut estimer à quelle fréquence un collègue soumettant exactement la même requête obtiendra un verdict favorable. Pourtant, un collègue qui rédige une nouvelle requête dispose d'une autre liberté. Il peut mentionner le prix actuel en premier, présenter d'abord la hausse envisagée ou conclure par une autre invitation à trancher. Toutes les données comptables peuvent rester identiques.

Cinq systèmes extérieurs au panel évalué ont rédigé différentes versions des requêtes. Chacun en a produit deux, séparément, en anglais et en italien. Un script a vérifié la conformité des chiffres par rapport aux originaux. Un modèle juge a évalué si chaque reformulation présentait toujours les mêmes informations et posait la même question. Les versions insuffisantes pouvaient être générées à nouveau avant l'enregistrement. L'exercice a demandé un réel travail : sur les 160 versions utilisées pour les décisions d'entreprise, 41 ont nécessité un nouvel essai.

Vingt modèles ont ensuite répondu cent fois à chaque version. La requête arrivait comme unique message utilisateur, si bien qu'une réponse ne pouvait pas s'expliquer par un propos tenu plus tôt par le modèle dans une conversation. Sur huit scénarios et deux langues, le protocole a généré 320 000 appels. Les auteurs ont comptabilisé les verdicts favorables séparément pour chaque combinaison de modèle, de scénario et de langue. Pour la question du recrutement, un avis favorable signifiait embaucher. Pour une prévision, cela pouvait signifier anticiper une hausse des ventes. Aucune de ces deux étiquettes ne certifiait une bonne réponse.

## La variation qui échappe à une simple relance

Même si les mots n'avaient aucune influence, retenir les versions la plus favorable et la moins favorable après avoir observé dix séries de réponses produirait un écart. Dans une course soumise au bruit statistique, il y a forcément un premier et un dernier. Les auteurs ont estimé que le bruit d'échantillonnage produirait à lui seul un écart médian de treize points de pourcentage. La médiane observée était de trente-neuf. Dans 61 % des combinaisons de modèle, de scénario et de langue, la variation entre les formulations dépassait ce que le bruit estimé pouvait expliquer.

La comparaison la plus révélatrice partait de réponses qui semblaient particulièrement fiables. Les auteurs ont sélectionné les cas dans lesquels au moins 90 % des cent appels s'accordaient sur le verdict pour une formulation donnée. Ils ont ensuite observé ce qui se passait ailleurs dans le même ensemble de paraphrases. Dans 8 % des cas, une autre version inversait la majorité. L'original stable restait tout aussi reproductible qu'auparavant. Sa fiabilité apparente avait répondu à une question plus étroite que celle que son utilisateur pensait peut-être poser.

Changer de fournisseur ne supprimait pas nécessairement cet effet. Dans une analyse exploratoire, les chercheurs ont sélectionné la formulation ayant produit les décisions les plus favorables pour un modèle, puis l'ont testée sur les dix-neuf autres. En moyenne, elle a fait augmenter leur taux d'avis favorables de huit points de pourcentage. L'intervalle estimé s'étendait de cinq à onze points. Deux systèmes n'avaient pas besoin d'avoir des goûts identiques en matière de prose pour qu'une formulation particulièrement efficace sur l'un exerce une certaine influence sur les autres.

## Ce que l'expérience laisse en suspens

La langue offrait une autre occasion de tirer une conclusion erronée. Une équipe comparant un prompt (instruction) en anglais à un prompt en italien pourrait attribuer un écart à la langue. Or chaque prompt constitue aussi une manière particulière de poser la question dans cette langue. Lorsque les chercheurs ont simulé des études ne retenant qu'une seule formulation par langue, 70 % d'entre elles ont relevé des effets de langue apparents chez la plupart des modèles dans au moins deux scénarios. En utilisant l'ensemble des formulations, un seul scénario répondait à cette description. L'expérience complète n'a mis en évidence aucun avantage systématique pour une langue.

De bonnes raisons incitent à ne pas transformer ce chiffre de 61 % en prévision pour le prochain conseil d'administration. Les chercheurs ont choisi des questions ouvertes après des tests pilotes mesurant la sensibilité à la formulation. D'autres modèles ont évalué l'équivalence des paraphrases et étiqueté les réponses. Aucune personne n'a certifié que les versions portaient exactement le même sens. Un changement d'accent peut également être informatif pour un conseiller humain. L'expérience mesure la sensibilité aux types de variations autorisés par l'équipe. Elle ne montre pas que chaque différence était irrationnelle ni que la recommandation la plus prudente était meilleure.

Pour la décision relative à l'abonnement, il en ressort une distinction concrète. Une pile de recommandations identiques peut indiquer à la personne qui fixe le prix ce qu'un conseiller tend à répondre lorsqu'on s'adresse à lui dans ces termes exacts. Pour voir la part qui revient aux mots eux-mêmes, le prix peut rester à 49 euros, la proposition à 55 euros, et quelqu'un d'autre peut rédiger la question.

## Références

- Grazioli, M., & Cugliari, G. (2026). *Ask It Differently, Get a Different Verdict*. https://arxiv.org/abs/2612.40778
- Grazioli, M., & Cugliari, G. (2026). *BizVerdicts-320k*. https://doi.org/10.5281/zenodo.25518565
- Grazioli, M., & Cugliari, G. (2026). *Preregistration*. https://osf.io/n42gb/
