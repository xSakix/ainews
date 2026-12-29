+++
title = "Un modèle de langage place l'essentiel de sa mémoire dans des tables"
slug = "un-modele-de-langage-place-sa-memoire-dans-des-tables"
description = "Le chercheur indépendant Youngseong Kim a conçu un petit modèle de langage autour de 7,96 Gio de tables de corpus figées, générées par un compilateur écrit par un LLM. Dans les tests de Kim, le modèle surpasse une référence neuronale à nombre de paramètres égal, mais la comparaison laisse l'essentiel du stockage du système hors du décompte des paramètres."
tags = ["research", "models"]
date = 2026-12-01T04:10:19+01:00
draft = false
+++

Un ingénieur en apprentissage automatique observait la fin d'un entraînement sur un seul GPU. Le réseau de neurones contenu dans le point de sauvegarde était assez petit pour être inspecté. À côté se trouvait un ensemble de tables bien plus volumineux : des milliards de comptages issus du corpus, figés avant le début de l'entraînement, prêts à répondre aux requêtes du réseau.

*Les scènes qui ouvrent et concluent cet article sont des illustrations ; les personnes qui y figurent sont inventées.*

Le chercheur indépendant Youngseong Kim a conçu une architecture de modèle de langage qui sépare ces deux types de mémoire. Un réseau de 103 millions de paramètres apprend par descente de gradient, tandis qu'une banque de 7,96 Gio de tables creuses reste figée. Kim indique que le système combiné a atteint une perplexité au niveau des mots de 46,4 sur des documents réservés à l'évaluation, contre 52,1 pour une référence neuronale dotée du même tronc entraîné. La prépublication (preprint) a été mise en ligne le 30 novembre et n'a pas été évaluée par les pairs.

## Un compilateur au lieu d'un entraînement

Le projet part d'une question différente de celle qui guide généralement la montée en échelle des modèles. Plutôt que de se demander combien de paramètres supplémentaires un réseau peut apprendre, Kim cherche à savoir quelle quantité de structure utile peut être compilée directement à partir du texte.

Gemini 4 Neon a conçu un programme qui a compté des motifs dans 31,8 milliards de tokens (jetons) issus de FineWeb-Edu. Ce programme a converti ces statistiques en 18 canaux de tables creuses. Cinq canaux prédisent à partir de séquences ordinaires d'un à cinq tokens. Les autres exploitent des mots séparés par des intervalles, des groupes de synonymes, des associations de concepts, des règles explicites et des motifs présents dans le document en cours.

Chaque canal expose la même interface : un court ensemble de tokens suivants candidats assortis de scores. Le réseau de neurones n'a pas à apprendre tous ces comptages ; il apprend quand leur faire confiance. Un bloc Engram lit les tables après la quatrième couche Transformer, et une autre porte combine leurs candidats avec les logits de sortie du modèle.

Cela change le sens du mot « poids » dans cette expérience. Les tables représentent plus de 97 % des octets stockés, mais aucune étape de gradient ne les produit : elles résultent d'un compilateur. Le réseau entraîné constitue un système de contrôle relativement mince qui interprète leurs suggestions.

## Ce que montrent les tests

Kim a entraîné le réseau sur 10 milliards de tokens et l'a comparé à un modèle utilisant le même tronc sans les tables. Sur 2 000 documents FineWeb-Edu réservés à l'évaluation, avec une longueur de contexte de 1 024 tokens, la perplexité du modèle à tables était de 46,4. La référence a obtenu 52,1, soit une amélioration rapportée de 11 %.

L'article rapporte également un gain moyen de 1,2 point de pourcentage sur dix tâches sans exemple préalable (zero-shot). Les gains ont été les plus importants sur les tâches qui récompensent les associations courantes entre mots et événements, précisément là où une vaste réserve de statistiques de corpus devrait aider. Dans une étude d'ablation, le fait de conserver progressivement davantage d'entrées de table a continué de réduire la perplexité, sans saturation visible dans la plage testée.

Kim rapproche cet écart de perplexité de la loi d'échelle mesurée par Jared Kaplan et ses collègues en 2020. Leur étude a montré que la perte d'un modèle de langage suit une loi de puissance en fonction de la taille du modèle, des données et du calcul d'entraînement. Selon cette relation, Kim estime que les tables apportent un gain comparable à celui d'un réseau de neurones environ 1,5 fois plus grand.

Cette estimation demande une lecture attentive. Elle n'affirme pas que le système complet à tables est plus petit qu'un réseau 1,5 fois plus grand. Les deux systèmes comparés comptent environ 103 millions de paramètres entraînés, mais l'un d'eux embarque aussi 7,96 Gio de données figées. L'expérience isole l'intérêt de sortir les statistiques de corpus des paramètres entraînés par gradient. Elle ne démontre pas que cette information supplémentaire soit gratuite en stockage, en trafic mémoire ou en complexité d'ingénierie.

## Des faits stockés hors du réseau

L'architecture comprend un second type de mémoire externe destiné aux mises à jour effectuées après l'entraînement. Kim l'a testé avec 10 000 modifications séquentielles tirées de WikiBigEdit, un banc d'essai (benchmark) de véritables mises à jour de Wikidata mis au point par Lukas Thede et ses collègues.

Pour chaque modification, la couche d'édition enregistre un sujet, une clé construite à partir de l'état caché du modèle et les tokens de réponse. Elle ne s'active que lorsque le sujet apparaît dans les 64 tokens précédents et que l'état caché correspond étroitement à la clé enregistrée. Lorsque ces conditions sont réunies, elle place le token de réponse suivant au-dessus du logit le plus élevé du modèle. L'enregistrement n'étant qu'une simple donnée, il peut être inspecté, remplacé ou supprimé sans réentraîner le réseau.

Kim rapporte des réponses exactes pour 99,9 % des questions modifiées et 97,4 % de leurs paraphrases après l'ensemble des 10 000 changements. Les réponses à 98,2 % des questions sans rapport sont restées inchangées. Chaque ajout a pris environ 12 millisecondes sur un GPU T4, et la perplexité de validation a varié de 0,003 %.

Dans la même expérience rapportée, les références par affinage (fine-tuning) et LoRA n'ont retenu au maximum que 36,3 % des modifications, tandis que leur perplexité a dépassé 1 000. L'étude originale de Thede sur WikiBigEdit explique pourquoi ce résultat compte : des méthodes efficaces sur des tests d'édition petits ou synthétiques peuvent peiner lorsque les mises à jour s'accumulent à une échelle réaliste.

La couche d'édition limite aussi la portée de l'affirmation. Elle ne réécrit pas une représentation apprise du monde : elle reconnaît un sujet et un état étroitement définis, puis surcharge les scores du token suivant. Son excellent taux de rappel démontre donc l'utilité d'un système d'enregistrements explicites, tout en laissant ouverte la question de savoir dans quelle mesure la méthode gère les implications plus larges d'un fait modifié.

## Une autre frontière pour un modèle

L'expérience s'inscrit dans un débat plus ancien sur l'endroit où doivent résider les connaissances. Les systèmes de recherche documentaire conservent les documents hors du modèle et les récupèrent à l'exécution. Les méthodes d'édition de connaissances modifient les paramètres ou les activations. La conception de Kim place des statistiques linguistiques compilées et des correctifs factuels à côté du réseau de neurones, puis apprend au réseau comment les consulter.

Cette frontière offre des avantages pratiques. Une table peut être régénérée à partir d'un nouveau corpus sans réentraîner le réseau de 103 millions de paramètres. Un enregistrement d'édition peut être supprimé. Un humain peut inspecter la règle qui a modifié une réponse. Ce sont des qualités que des poids appris opaques n'offrent pas naturellement.

Ces choix déplacent toutefois les coûts plutôt qu'ils ne les suppriment. Le corpus de compilation de 31,8 milliards de tokens est distinct du corpus d'entraînement de 10 milliards de tokens. Les tables occupent nettement plus d'espace que le réseau et doivent être consultées pendant l'inférence. Les travaux rapportés reposent sur une seule architecture, une seule échelle et des évaluations menées par l'auteur. Ils n'établissent pas encore comment l'accès aux tables se comporte sous contrainte de latence en production, dans d'autres langues ou lorsque le tronc neuronal devient beaucoup plus grand.

Kim a publié le code et les résultats, ce qui permet de tester ces questions. L'idée utile est modeste et concrète : un modèle de langage n'a pas besoin de demander à un réseau de neurones de mémoriser chaque comptage qu'un programme déterministe peut conserver de manière plus lisible.

L'ingénieur a fermé le tableau de bord d'entraînement et a ouvert à la place l'un des enregistrements stockés. La réponse s'y trouvait sous forme de données : un sujet, une clé et une séquence de tokens. La supprimer prendrait moins de temps qu'une nouvelle étape de gradient.

## Références

- Kaplan, J., et al. (2020). *Scaling Laws for Neural Language Models*. https://arxiv.org/abs/2001.08361
- Kim, Y. (2026). *A Language Model Architecture Whose Initial Weights an LLM Can Write as Code*. https://www.preprints.org/manuscript/202611.3172
- Kim, Y. (2026). *wtable-lm: Code and Results*. https://github.com/Kim-Ai-gpu/wtable-lm
- Thede, L., Roth, K., Bethge, M., Akata, Z., & Hartvigsen, T. (2025). *WikiBigEdit: Understanding the Limits of Lifelong Knowledge Editing in LLMs*. https://proceedings.mlr.press/v267/thede25a.html
