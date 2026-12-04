+++
title = "Trois milliards de paramètres actifs : le prix du juste nécessaire"
slug = "trois-milliards-de-parametres-actifs-le-prix-du-necessaire"
description = "Alibaba publie Qwen4-35B-A3B sous licence Apache 2.0 et réduit son architecture parcimonieuse de nouvelle génération à un modèle qui n’active que trois milliards de paramètres par token. Sur les forums d’ingénieurs et chez les adeptes du matériel local, le lancement déplace le débat : à quel prix, à quelle vitesse et avec quelle maîtrise de son fonctionnement un modèle ouvert devient-il assez bon pour rendre superflu un abonnement cloud à deux cents dollars ?"
tags = ["models", "community", "business"]
date = 2026-12-04T06:00:00+01:00
draft = false
+++

Le radiateur se met en marche à cinq heures et demie. La lumière bleue du terminal traverse mon bureau avant que l’eau de la bouilloire se mette à frémir. Le compteur du téléchargement dépasse lentement les quatre-vingts gigaoctets. À côté de mon genou, le ventilateur d’une unique carte graphique grand public tourne au ralenti. Il y a deux ans, attendre les poids d’un modèle signifiait libérer son après-midi et se préparer à une déception. Ce matin, je regarde un modèle parcimonieux de trente-cinq milliards de paramètres se déverser sur mon disque tandis qu’un courriel de facturation cloud attend dans l’onglet voisin. Entre ce qui relevait d’un centre de données à San Francisco et ce qui peut tenir discrètement sur un bureau, il ne reste que l’épaisseur d’un fichier de quantification.

## Une architecture miniaturisée sous un nom trompeur

Alibaba a lancé Qwen4-35B-A3B le 4 décembre 2026. C’est le premier modèle à poids ouverts de la génération Qwen4 accessible au public. Sur le papier, le chiffre mis en avant paraît modeste. L’architecture principale compte trente-cinq milliards de paramètres et n’en active que trois milliards pour chaque token généré. Elle accepte pourtant nativement texte, images et vidéo dans une fenêtre de contexte d’un million de tokens. Dans les tests publiés par Alibaba au lancement, le modèle a obtenu 61,8 sur DeepSWE, devançant de peu son prédécesseur bien plus imposant, Qwen3.8-Flash-Next et ses 125 milliards de paramètres. Flash-Next conserve toutefois onze points d’avance sur FrontierCode.

Pour qui veut faire tourner ces poids chez soi, le nom masque une réalité matérielle. L’architecture comprend également une table de représentations de bigrammes et de trigrammes à vingt milliards de paramètres, ainsi qu’un module de prédiction de plusieurs tokens à deux milliards de paramètres. Au total, le point de contrôle complet sur Hugging Face contient environ 56,8 milliards de paramètres répartis dans trente-trois fichiers pesant 113,6 Go. Cette empreinte supplémentaire vient directement de Qwen3.8-Flash-Next, qui a servi de répétition générale à l’architecture de Qwen4.

Plusieurs semaines avant le lancement, des ingénieurs en avaient déjà reconstitué l’ossature en examinant les propositions de modification publiques d’OpenVINO, de SGLang et de Qwen-Code. Les modifications révélaient quarante couches, soit trente blocs Gated DeltaNet et dix couches Qwen Sparse Attention. Sur 256 experts sélectionnables, huit restent actifs aux côtés d’un expert partagé. C’est une version resserrée de Flash-Next, qui comptait 512 experts et dix emplacements actifs. Les premiers utilisateurs des nouveaux poids avec Unsloth ont rapporté une nette différence selon le budget de raisonnement. Au niveau faible, le modèle semblait brusque et modifiait le code sans grand soin. Au niveau élevé, il restait rapide et cessait de tourner en boucle comme certaines versions ouvertes antérieures.

## Les bancs d’essai face aux créneaux de maintenance

Les évaluations indépendantes ont vite remis ces performances en perspective. Au niveau de raisonnement maximal, Artificial Analysis attribue à Qwen4-35B-A3B un score de 25 sur son Intelligence Index et mesure un débit de 238 tokens par seconde. Le coût moyen atteint cinquante-cinq cents par tâche, sur la base de tarifs d’API de six cents par million de tokens en entrée et de trente-six à quarante-huit cents en sortie. Les grands modèles propriétaires restent loin devant. Claude Fable 5.2 d’Anthropic arrive en tête du même indice avec 65 points. Dans une étude longitudinale distincte publiée en décembre, Sebastian Raschka observe que les meilleurs modèles à poids ouverts sortent avec deux à six mois de retard sur les modèles propriétaires de pointe.

Or, à lire les discussions sur Hacker News et Reddit, cet écart importe peu aux ingénieurs qui mesurent le rendement de leur investissement plutôt que la première place au classement. Un administrateur système raconte avoir résilié son abonnement mensuel à Claude à deux cents dollars pour prendre ChatGPT à vingt dollars. Il confie à Qwen3.8-Flash-Next plus de 95 % de son travail courant de programmation et d’infrastructure sur Ansible, Prometheus, VictoriaMetrics, Zabbix et Grafana. D’autres développeurs passent par OpenRouter et opencode pour utiliser des modèles ouverts à 150 à 300 tokens par seconde. Pour la recherche de vulnérabilités et les tâches dont le résultat est vérifiable, ils privilégient la vitesse, le faible coût et l’absence de refus arbitraires à la finesse des meilleurs modèles.

En production, les logiciels évoluent moins vite que l’enthousiasme. Un ingénieur d’infrastructure reconnaît qu’il utilise encore Qwen 3.6 27B derrière un proxy LiteLLM et une grappe vLLM, alors même qu’il a téléchargé Flash-Next il y a plusieurs mois. Négocier un créneau de maintenance pour un service interne en activité lui coûte plus d’efforts que la mise à niveau ne lui en épargnerait. Sur les mêmes fils, des sceptiques objectent que les modèles ouverts moins chers introduisent encore une dette technique discrète dans les travaux de programmation de longue haleine et ne parviennent pas à livrer ce que les meilleurs systèmes produisaient il y a six mois. Même les défenseurs des modèles propriétaires semblent las. L’un raconte avoir crié après Claude Opus 5.5 : en regroupant vingt fonctions redondantes en une seule, le modèle avait effacé sans bruit une douzaine de correctifs chèrement acquis.

## Que rapporte la distribution gratuite des poids ?

Une question commerciale reste en suspens derrière les comparaisons techniques. Lorsqu’un développeur européen ou nord-américain télécharge depuis Hangzhou des poids sous licence Apache 2.0 et les exploite sur son propre matériel ou par l’intermédiaire d’un tiers, Alibaba ne touche rien sur l’inférence. Sur Reddit, les lecteurs ironisaient sur l’espoir que Qwen4 rende enfin obsolètes les modèles fermés payants. L’un y voyait une pure consolation tout en réclamant une nouvelle bouffée de son inhalateur. Puis est venue une question économique plus directe : que gagne Alibaba si des entreprises occidentales adoptent ses poids sans jamais utiliser Alibaba Cloud ?

Personne n’a donné de réponse simple, hormis ce constat pragmatique : l’ouverture d’une entreprise ne dure que tant que ses comptes y trouvent leur intérêt. En attendant, les limites du matériel inquiètent davantage la communauté que la géopolitique. Des utilisateurs de stations de travail grand public suppliaient Alibaba de ne pas alourdir les prochaines versions Flash au point de les contraindre à abandonner la quantification sur quatre bits pour une compression sur deux bits qui dégrade les résultats. Chaque milliard de paramètres ajouté aux experts sélectionnables prive une autre machine de l’inférence locale. Chaque gain dans les tables de n-grammes ou dans l’efficacité du cache KV accorde un répit.

À sept heures, le jour grisait la fenêtre derrière mon écran et la somme de contrôle était enfin validée. J’ai chargé une version quantifiée de Qwen4-35B-A3B, réglé le raisonnement au niveau élevé et soumis un script de refactorisation enchevêtré que je repoussais depuis mardi. Les tokens ont défilé sans avertissement de limitation du débit, sans erreur 429 d’un proxy en amont et sans compteur qui grimpe dans un coin de l’écran. Ce n’était pas l’esprit le plus brillant du monde. À la deuxième lecture, j’ai encore repéré un cas limite qu’il avait négligé. Mais il était rapide, il tournait chez moi et, pour le travail qui m’attendait ce matin-là, cela suffisait.

## Références

Alibaba Qwen Team. Qwen/Qwen4-35B-A3B Model Card. [https://huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)

Artificial Analysis. Qwen4 35B A3B — Intelligence, Performance and Price Analysis. [https://artificialanalysis.ai/models/qwen4-35b-a3b](https://artificialanalysis.ai/models/qwen4-35b-a3b)

BenchLM. LLM Price vs Performance: Best Value AI Models (December 2026). [https://benchlm.ai/llm-price-performance](https://benchlm.ai/llm-price-performance)

Hacker News Community. How Far Behind Are Open-Weight Models?. [https://news.ycombinator.com/item?id=50748168](https://news.ycombinator.com/item?id=50748168)

Kazantsev, Roman. OpenVINO Commit c6574311febd99d46775c0b23e3b0530bb8acf59. [https://github.com/rkazants/openvino/commit/c6574311febd99d46775c0b23e3b0530bb8acf59](https://github.com/rkazants/openvino/commit/c6574311febd99d46775c0b23e3b0530bb8acf59)

OpenVINO Toolkit Contributors. Pull Request 40118. [https://github.com/openvinotoolkit/openvino/pull/40118](https://github.com/openvinotoolkit/openvino/pull/40118)

Plotly Engineering. Two Years of LLM Progress on Data Analysis. [https://plotly.com/blog/llm-progress-data-analysis-2024-2026/](https://plotly.com/blog/llm-progress-data-analysis-2024-2026/)

QwenLM Contributors. Qwen-Code Pull Request 15762. [https://github.com/QwenLM/qwen-code/pull/15762](https://github.com/QwenLM/qwen-code/pull/15762)

Reddit r/LocalLLaMA Community. Apsara Conference: Qwen4 Next Week. [https://www.reddit.com/r/LocalLLaMA/comments/1xif6lf/apsara_conference_qwen4_next_week/](https://www.reddit.com/r/LocalLLaMA/comments/1xif6lf/apsara_conference_qwen4_next_week/)

SGLang AMD Contributors. SGLang AMD Mono Pull Request 227. [https://github.com/sgl-project/sgl-amd-mono/pull/227](https://github.com/sgl-project/sgl-amd-mono/pull/227)
