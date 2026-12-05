+++
title = "HPE a épuisé son budget trimestriel d’IA en un mois"
slug = "hpe-a-epuise-son-budget-trimestriel-d-ia-en-un-mois"
description = "La division Hybrid Cloud de HPE dit avoir consommé en un mois son budget de tokens du premier trimestre et s’attend à dépenser deux fois son enveloppe annuelle. Comme chez Uber, Accenture et d’autres, la facture arrive avant que l’entreprise puisse dire ce qu’elle a obtenu en échange."
tags = ["business", "agents"]
date = 2026-12-05T03:13:28+01:00
draft = false
+++

« Nous sommes déjà si loin des prévisions que, dès le premier mois du premier trimestre, nous avons dépassé le budget de tout le trimestre. » Cheri Williams s’exprimait cette semaine à Barcelone, devant un journaliste de The Register, lors de la conférence HPE Discover. Elle dirige chez HPE une division de 5 000 personnes, Private Cloud and Flex Solutions. Elle décrivait ce que devient un budget établi pour tout un exercice lorsque les salariés concernés se mettent à utiliser des agents d’IA. Le premier trimestre de l’exercice 2027 de HPE a commencé en novembre. D’après elle, sa division aura dépensé au moins le double de son budget de tokens (jetons) à la fin de l’exercice.

Williams a refusé d’en révéler le montant pour des raisons de confidentialité. Impossible, donc, de chiffrer le dépassement en dollars. L’entretien permet toutefois d’en comprendre l’origine. Dans cette division, tous les salariés utilisent l’IA. HPE veut que sa recherche et développement donne « la priorité aux agents » : ceux-ci coordonneraient le travail des équipes produit, ingénierie et tests, tandis que les personnes fixeraient les objectifs et répondraient des résultats. « Nous consommons donc beaucoup de tokens, explique Williams, mais tout cela se fait sans véritable coordination ni direction commune. »

## Des précédents depuis le printemps

HPE vient allonger une liste qui s’étoffe depuis le printemps. En avril, le directeur technique d’Uber confiait à The Information que l’entreprise avait déjà épuisé son budget Claude Code pour 2026. Un mois plus tard, Andrew Macdonald, directeur des opérations d’Uber, déclarait dans un entretien qu’il ne pouvait pas relier la dépense supplémentaire aux produits effectivement livrés. « Ce lien, on ne le voit pas encore, si ? », disait-il. Impossible, ajoutait-il, d’affirmer que l’entreprise produisait « 25 % de fonctionnalités utiles en plus pour les consommateurs ». Selon Business Insider, le directeur général d’Uber avait indiqué ce même mois, lors de la présentation des résultats, que l’entreprise ralentissait ses embauches pour compenser ses investissements dans l’IA.

En octobre, 404 Media rapportait qu’Accenture avait annoncé à de nombreux salariés que l’entreprise ne consacrerait plus que 29 dollars par mois et par personne à Claude, alors que certains en dépensaient jusqu’à 1 000. Dans son article sur HPE, The Register cite deux autres cas tirés de publications antérieures que nous n’avons pas consultées pour cet article : Walmart a remplacé l’usage illimité des agents par des quotas de tokens et Booking.com a instauré des contrôles de dépenses par paliers. The Register précise aussi qu’Accenture exige désormais que toute consommation supplémentaire soit imputée au budget d’un projet.

Entre-temps, des chercheurs ont mis des chiffres sur la question de Macdonald. Le 10 novembre, une équipe de JetBrains, de Carnegie Mellon University et de l’University of California, Irvine a publié une prépublication qui rapproche cinq semaines de consommation de tokens par des agents de programmation des commits de 404 ingénieurs de JetBrains. Les écarts de dépenses s’expliquaient surtout par les différences entre individus, et les plus gros consommateurs restaient les mêmes. En comparant des semaines où le nombre de commits était similaire, la dépense au 90ᵉ percentile représentait 39 à 240 fois celle du 10ᵉ percentile. Pour un même ingénieur, un doublement de la dépense était associé à environ 10 % de commits supplémentaires. Les auteurs, dont les travaux n’ont pas encore été évalués par les pairs, recommandent de réserver cet indicateur à la comptabilité des ressources, ou presque.

Ensemble, ces constats décrivent autant un problème de mesure qu’un problème de budget. Un service sait combien il a payé. Il lui est bien plus difficile de dire ce que cette dépense lui a apporté.

## Où vont les tokens

Williams apporte un début de réponse à partir de son expérience chez HPE. Selon elle, mener des expériences coûte souvent moins cher dans le cloud public, mais le passage en production confronte l’entreprise à ce qu’elle appelle « le défi de l’économie des tokens ». De nombreux utilisateurs, explique-t-elle, « posent davantage de questions, saisissent plus de prompts, essaient d’améliorer un courriel, une présentation ou autre chose ». Le travail d’ingénierie réalisé avec l’IA alourdit encore la note. Elle se compte elle-même parmi ces utilisateurs.

Elle a aussi précisé ce qu’il faudrait mesurer. Un modèle peut produire un résultat erroné, dit-elle. Ensuite, « plusieurs personnes interviennent pour le vérifier et relancer le traitement, encore et encore ». L’indicateur qu’elle souhaiterait suivre est donc « le coût du résultat », qui englobe toute la chaîne de travail, au-delà des seuls tokens. HPE dit mesurer la valeur produite par le raccourcissement des cycles de développement et de test et par la résolution plus rapide des défauts. L’article ne chiffre ni l’un ni l’autre. Les gains avancés par l’entreprise restent donc déclaratifs.

## La réponse de HPE prend la forme d’un routeur

L’entreprise a choisi d’aiguiller le travail. Selon Williams, HPE a construit un routeur à partir de sa fonction Intelligent Model Routing dans Private Cloud AI. Il envoie chaque requête à l’endroit le plus avantageux sur le plan économique. Le même outil permet aux administrateurs d’imputer les dépenses à un utilisateur, à un groupe ou à une organisation. HPE repère les gros consommateurs, examine quelles tâches absorbent le plus de tokens et prévoit de confier davantage de travail à des modèles ouverts dans son propre cloud privé. L’entreprise n’a pas nommé ses fournisseurs de modèles actuels.

HPE commercialise aussi cette fonction. Le 1er décembre, avant la conférence de Barcelone, l’entreprise a annoncé pour le premier trimestre 2027 un mécanisme de routage hybride des modèles dans Private Cloud AI, fondé sur la bibliothèque NeMo Switchyard de Nvidia. Selon HPE, le système estime le coût en tokens au regard des budgets et des limites de débit avant d’orienter la requête. Il ventile ensuite la consommation par charge de travail, équipe, application ou agent. L’annonce portait également sur le comptage des tokens et la refacturation interne à l’usage. HPE vend l’infrastructure qu’elle invite ses clients à exploiter. Sa façon de décrire le problème sert donc aussi sa gamme de produits, un conflit d’intérêts à garder à l’esprit.

## Pas de solution miracle

Il existe un moyen de mettre immédiatement fin au dépassement. Williams l’a évoqué avant même qu’on l’interroge : « Il n’y a pas de solution miracle, sauf à couper l’accès aux gens, et ce n’est pas ce que nous voulons faire. » Selon elle, l’enjeu des 12 à 18 prochains mois sera de faire fonctionner l’IA au quotidien : les usages passent en production alors que beaucoup d’expérimentations se poursuivent. Elle tenait ces propos environ un mois après le début d’un exercice qui en compte douze.

## Références

- 404 Media (2026). *Accenture Tells Employees They Can Now Spend Only $29 on Claude Per Month*. https://www.404media.co/accenture-tells-employees-they-can-now-spend-only-29-on-claude-per-month/
- Agarwal, S., Lvova, O., Sergeyuk, A., Serova, A., Bryksin, T., Zimmermann, T., & Vasilescu, B. (2026). *The AI Era's Lines of Code? A Case Study on What an Engineer's Token Spend Measures*. https://arxiv.org/abs/2611.13396
- Bharade, A. (2026). *Uber's COO says it's getting harder to justify the money spent on AI tokenmaxxing*. Business Insider, via Yahoo Finance. https://finance.yahoo.com/sectors/technology/articles/ubers-coo-says-getting-harder-050841491.html
- Kunert, P. (2026). *HPE Hybrid Cloud biz burns through quarterly AI budget in a month*. The Register. https://www.theregister.com/ai-and-ml/2026/12/04/hpe-hybrid-cloud-biz-burns-through-quarterly-ai-budget-in-a-month/5314206
- Robinson, D. (2026). *HPE gives private AI agents tighter reins and a spending limit*. The Register. https://www.theregister.com/on-prem/2026/12/01/hpe-gives-private-ai-agents-tighter-reins-and-a-spending-limit/5313652
