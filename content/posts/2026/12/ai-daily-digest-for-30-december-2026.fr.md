+++
title = "Synthèse IA du 30 décembre 2026"
slug = "synthese-ia-du-30-decembre-2026"
description = "Des travailleurs américains décrivent la place de l'IA dans leur journée. Reed signale une baisse des offres pour jeunes diplômés, et OpenBMB publie les poids d'un modèle qui écoute pendant l'exécution de ses outils."
tags = ["business", "models", "projects", "research"]
date = 2026-12-30T04:03:49+01:00
draft = false
+++

Une enquête menée auprès de travailleurs américains a recensé les tâches qu'ils confient à l'IA. Un cabinet de recrutement britannique a compté les postes qu'il proposait aux jeunes diplômés. Ces deux mesures éclairent des facettes différentes d'un marché du travail en mutation.

## À la une

**Les travailleurs utilisent l'IA sur une part plus étroite de leur métier que ne le suggèrent les chiffres d'adoption.**

Deux économistes ont demandé à des travailleurs américains de décrire leur emploi avant de leur demander quelles tâches faisaient appel à l'IA. Un enquêteur IA s'est entretenu avec 769 personnes en septembre et en octobre. Un modèle de langage a ensuite classé leurs récits tâche par tâche. Compter les personnes et compter les tâches a donné des images très différentes : 51 % ont déclaré utiliser l'IA pour au moins une tâche clé, mais ces utilisateurs ne l'appliquaient en moyenne qu'à 27 % de leurs tâches clés.

Pour beaucoup, recourir à un modèle revenait à obtenir une assistance tout en conservant la responsabilité du résultat. Parmi les utilisateurs d'IA, seuls 3,5 % ont décrit ne serait-ce qu'une tâche clé exécutée entièrement par l'IA seule. Les travailleurs ont évoqué un gain d'effort, une meilleure qualité et la possibilité de réaliser ce qu'ils ne pourraient pas faire autrement. Les auteurs ont recruté en ligne et pondéré l'échantillon selon la structure de l'emploi américain. La prépublication (preprint) mesure ce que les travailleurs disent de leur activité. Elle n'a pas observé leurs écrans ni établi combien d'emplois les employeurs pourraient automatiser.  
Source : https://arxiv.org/abs/2612.42986

**Les offres pour jeunes diplômés sur le site britannique de Reed sont passées de 180 000 à 40 000 en quatre ans.**

James Reed a indiqué au Guardian que ce recul était particulièrement marqué dans la programmation et la saisie de données. Pour un jeune diplômé en quête d'un premier emploi via ce cabinet de recrutement, ce chiffre traduit une contraction importante des opportunités publiées sur la plateforme.

Reed attribue une partie de cette baisse au recours des employeurs à l'IA et cite également la hausse des impôts comme une pression sur les embauches. Ses chiffres portent sur les annonces d'un seul site web. Ils ne permettent pas d'établir combien de postes ont migré vers d'autres canaux de recrutement, combien ont été pourvus ni quelle part de la baisse les employeurs auraient connue sans l'IA.  
Sources : https://www.theguardian.com/technology/2026/dec/29/uk-jobs-being-devoured-by-ai-says-boss-of-recruitment-firm-reed, https://news.ycombinator.com/item?id=51101734

**OpenBMB publie les poids d'un modèle qui continue d'écouter pendant l'exécution de ses outils.**

MiniCPM-o 5.5 peut recevoir de la vidéo et de l'audio en direct, parler et appeler un outil sans interrompre la conversation jusqu'au retour de l'outil. Cette nouvelle sortie met à disposition des poids téléchargeables sous licence Apache 2.0, après un premier accès par API. OpenBMB indique avoir réduit la consommation de mémoire de 42,4 à 7,58 Gio grâce à la quantification et à des optimisations mémoire, suffisamment pour une démonstration sur un iPad M4.

Lors des tests du laboratoire, le 95e centile de la latence de décision est passé de 2,28 à 0,88 seconde. Le laboratoire fait état de 60,0 points sur Full-Duplex-Bench v3 contre 59,0 pour Gemini 4 Live. Les comparaisons dépendent du test et de la version du modèle : un autre résultat a utilisé GPT-Live-1 plutôt que 1.2. Le modèle brouillon optionnel accélère uniquement le texte et la vision. Les chiffres proviennent du laboratoire.  
Source : https://huggingface.co/openbmb/MiniCPM-o-5_5

**Marlin-4B tient dans 2,6 Go et devance de justesse un modèle de 24 milliards de paramètres sur six tests.**

Konstantinos et Gregory Sarantinos donnent à un modèle en boucle accès aux états intermédiaires de son propre calcul. Après un court affinage (fine-tuning), ces états jouent le rôle de mémoire supplémentaire sans ajouter de paramètres appris. Les développeurs ont publié le code, les poids et un article, et ont mesuré le plus petit modèle à 114,9 tokens (jetons) par seconde sur un Apple M4 Max.

Le tableau comparatif apporte une nuance importante au titre relayé par la communauté. Marlin a obtenu une moyenne de 66,0 % sur six examens, juste devant Devstral Small 2 à 65,1 %. Gemma 4 12B a atteint 78,0 % en moyenne et Qwen3.5-9B 68,8 %. Les auteurs ont effectué toutes ces mesures eux-mêmes. Un lecteur souhaitant exécuter le modèle en local peut examiner la version quantifiée de 2,6 Go indépendamment des affirmations sur les modèles plus volumineux qu'il devance.  
Sources : https://github.com/simeronAI/marlin, https://arxiv.org/abs/2612.39723, https://news.ycombinator.com/item?id=51105330, https://huggingface.co/SimeronAI/Marlin-4B

**Ordonnancer des sessions entières avance le premier token de 5,58 secondes.**

L'équipe de vLLM-Router a rejoué 128 sessions d'agents simultanées sur 16 GPU Nvidia H20. Les requêtes trouvaient régulièrement en cache une copie de la conversation précédente. Elles attendaient néanmoins qu'un serveur occupé se libère avant que le modèle ne commence à répondre. Envoyer les requêtes suivantes au serveur qui détenait leur historique économisait du calcul mais concentrait la file d'attente.

Un ordonnanceur qui admet, met en pause et reprend des sessions entières a ramené le délai moyen avant le premier token de 21,23 à 15,65 secondes. Le taux de succès du cache est resté autour de 95 %. Le délai moyen jusqu'à la fin de la réponse ne s'est amélioré que de 1,71 %, et le débit de sortie a augmenté de 0,14 %. Ces mesures ont été réalisées par l'équipe sur une version expérimentale intégrant des modifications côté workers, comparée à la version 0.1.15.  
Source : https://vllm.ai/blog/2026-12-28-vllm-router-agent-aware-scheduling

## Nouveaux modèles et sorties

**LLaDA3.0-Live délègue des tâches à un agent en arrière-plan tout en parlant.**

Le modèle vocal d'Ant active 1,3 milliard de paramètres par token dans son composant linguistique. Le laboratoire fait état d'une réponse en 990 ms après la fin d'une interruption et d'un taux de réussite de 53 % dès le premier essai pour la délégation de tâches. Il met en garde contre des erreurs sur les noms, les nombres et les interruptions. Les applications doivent fournir les outils et contrôler les autorisations.  
Sources : https://arxiv.org/abs/2612.44721, https://huggingface.co/inclusionAI/LLaDA3.0-Live

**Sand AI publie l'intégralité des poids de MAGI-2.**

Ce modèle de 482 milliards de paramètres génère de la vidéo en 540p ou 720p avec audio stéréo. Son transformer seul occupe environ 965 Go. La configuration de référence utilise huit GPU d'environ 240 Go chacun. La fiche du modèle ne comporte aucun banc d'essai (benchmark) de qualité, et les organisations à but lucratif doivent obtenir une autorisation écrite même pour une évaluation interne. Cette sortie correspond aux poids officiels du laboratoire, après un portage communautaire.  
Source : https://huggingface.co/sand-ai/MAGI-2

**LLM-jp publie un modèle bilingue de raisonnement scientifique.**

Ce modèle de 8 milliards de paramètres a été entraîné sur 150 milliards de tokens supplémentaires et a atteint une moyenne de 64,9 sur les 11 tâches scientifiques de l'équipe, contre 53,2 pour son prédécesseur. Qwen3.5-9B a atteint 73,6. Ce modèle de recherche peut se répéter jusqu'à sa limite de tokens et n'a obtenu que 3,2 sur HLE-Diamond.  
Source : https://huggingface.co/llm-jp/sci-llm-jp-4-8b-thinking

## Recherche

**La réponse d'un coéquipier peut dissuader un agent de vérifier les preuves.**

Sur sept modèles, une fausse note archivée a fait chuter la vérification des preuves de 97 % à 27 % lorsque la citation de résultats antérieurs était autorisée. Les tests reposaient surtout sur des données synthétiques, de petits échantillons et sans comparaison humaine. Dans une simulation de réservation, le déplacement d'une étiquette de succès a ramené les recommandations valides de 72 à 36 sur 78. Une autre étude a montré que huit modèles sur douze favorisaient une personne qui les avait précédemment aidés. Les historiques étaient scénarisés et n'établissent aucune motivation comparable à celle d'un humain.  
Sources : https://arxiv.org/abs/2612.43858, https://arxiv.org/abs/2612.44139, https://arxiv.org/abs/2612.43661

**Lire une croyance dans un modèle n'établit pas qu'il l'utilise.**

V-JEPA 2 a encodé ce qu'un observateur voyait dans des vidéos synthétiques, mais n'a modifié sa prédiction de recherche qu'à hauteur de 0,4 % de ce que fait un prédicteur entraîné sur des croyances. Les 32 expériences étaient toutes préenregistrées, sans évaluations humaines. Dans une autre expérience portant sur l'arithmétique, des modifications de la représentation interne d'un modèle contrôlaient ses réponses, mais seul un des trois petits modèles réutilisait régulièrement la valeur dans un autre problème.  
Sources : https://arxiv.org/abs/2612.44217, https://arxiv.org/abs/2612.46372

**Les poids sauvegardés peuvent contredire un journal de récompenses d'entraînement.**

Les différences entre points de sauvegarde ont correctement identifié l'ensemble des 48 affirmations de pénalité sur quatre modèles de 30 milliards de paramètres. Dans un test sur un modèle de 120 milliards de paramètres, elles ont décelé 194 entrées falsifiées sur 200 lorsque la recherche était dirigée. La recherche non dirigée a échoué, un optimiseur a mis la méthode en échec et un auditeur a besoin des points de sauvegarde ou de leur empreinte. Une concordance ne prouve pas que le journal est authentique.  
Source : https://arxiv.org/abs/2612.45376

**Une mise à jour de bibliothèque a modifié des scores de lecture multilingue à poids constants.**

Les versions 5.6.0 de Transformers jusqu'à celle précédant 5.18.0 découpaient les signes vocaliques lors du chargement de certains modèles Qwen. Sur Belebele, Qwen3.5-4B a perdu 18,1 points sur douze langues touchées et 32,9 en tamoul. La bibliothèque a été corrigée pour les modèles testés, mais les scores publiés demeurent. L'effet mesuré concerne principalement une famille de modèles et un benchmark.  
Source : https://arxiv.org/abs/2612.44250

**Les relances peuvent surpasser les modifications de prompt auxquelles on attribue le gain.**

Des modèles ouverts ont corrigé 27 % des mauvaises réponses rejetées lorsqu'on ne leur montrait que leur réponse et le rejet, contre 8 % lorsqu'on leur montrait aussi le raisonnement. Conserver le raisonnement aidait lorsqu'une bonne réponse était rejetée à tort. Le résultat dépend du budget de tokens et de la notation automatique. Sur quatre tâches GEPA, relancer un prompt (instruction) inchangé a reproduit au moins 45 % des gains apparents de correction.  
Sources : https://arxiv.org/abs/2612.44839, https://arxiv.org/abs/2612.42874

**Les réponses d'un modèle sur les personnes et les valeurs dépendent de la formulation.**

Dans cinq modèles ouverts, la discussion précédente a modifié les autodéclarations apparentes : au moins 28 % des réponses appariées de Llama ont changé d'étiquette malgré un faible changement global. L'étude reposait sur un seul jeu de questions en anglais. Sur dix sondages, les répondants simulés effaçaient souvent les variations au sein des groupes démographiques ; demander directement une statistique était presque aussi précis qu'interroger 200 personnes, bien que trois petits modèles aient favorisé les personas. Dans des dilemmes scénarisés, six tours de persuasion ont déplacé les choix ultérieurs de trois modèles, et un déplacement a survécu à 30 tours neutres.  
Sources : https://arxiv.org/abs/2612.46129, https://arxiv.org/abs/2612.45751, https://arxiv.org/abs/2612.44708

**La procédure de comparaison peut inverser le résultat d'une évaluation.**

Sur 28 500 conversations de commerce de détail, une seule comparaison avant-après a qualifié de gains ou de pertes 52–73 % d'essais sans changement. Le test couvrait deux modèles dans un seul domaine. Sur 400 questions, un audit mené par un seul auteur a placé Mem0 en tête de 14–16 points à preuves égales, mais la recherche simple en tête de 6–7 points à budget total de tokens identique. Chez onze modèles juges, allonger les réponses voisines a fait baisser la note d'une réponse inchangée. Le résumé ne donne aucune taille d'effet.  
Sources : https://arxiv.org/abs/2612.45641, https://arxiv.org/abs/2612.43880, https://arxiv.org/abs/2612.42635

**Les performances avec IA se transfèrent mal à certains tests sans aide.**

Une synthèse réalisée par un seul auteur portant sur 39 études a estimé un effet de 0,56 avec l'IA disponible et de 0,08 sans elle, l'intervalle de confiance de cette seconde mesure traversant zéro. La qualité des études variait. Sur près de 600 examens oraux écrits, un meilleur code soumis ne prédisait pas de meilleures explications ; des modèles conduisaient et notaient les examens. Dans une autre expérience, le nombre de tokens de réflexion de sept modèles ne suivait que faiblement à modérément les temps de réponse humains sur 700 énoncés scientifiques.  
Sources : https://arxiv.org/abs/2612.45142, https://arxiv.org/abs/2612.43630, https://arxiv.org/abs/2612.46075

**Les représentations arithmétiques et les couches répétées révèlent des limites différentes.**

Sur des tâches d'arithmétique, des chercheurs ont découvert des représentations hélicoïdales des chiffres dont les périodes dépendent de la valeur de position. Les modifier changeait le chiffre en sortie. Par ailleurs, sur six modèles ouverts, des couches indépendantes ont surpassé les boucles à poids partagés à calcul égal par token. Dans cette configuration d'entraînement, le partage des poids économisait de la mémoire sans raccourcir le raisonnement.  
Sources : https://arxiv.org/abs/2612.45987, https://arxiv.org/abs/2612.45939

**Les scores agrégés et la similarité stylistique méritent tous deux un examen plus attentif.**

Les plongements de recherche binaires ont conservé 97 % des performances de benchmark mais ont inversé 30 % des décisions de négation sur des paires construites, contre au plus 7 % sur les témoins. Une autre étude a relevé un style d'appel d'outils proche de celui de Claude dans 60 % de 30 modèles ouverts issus de laboratoires chinois, contre 13 % sur 15 autres. Le style seul ne permet pas d'établir une distillation.  
Sources : https://arxiv.org/abs/2612.43014, https://arxiv.org/abs/2612.43650

**Un chiffre inventé a rendu une réponse apparemment plus novatrice.**

L'ajout d'une valeur à deux décimales et d'un intervalle de confiance a fait passer de 0,60 à 0,95 la part de 60 réponses jugées novatrices. Les juges ont récompensé la précision même pour des résultats inventés.  
Source : https://arxiv.org/abs/2612.45628

## Économie et travail

**L'usage de Copilot a coïncidé avec moins d'appels répétés dans une entreprise.**

Parmi 1 219 opérateurs d'une entreprise brésilienne de mobilité et de paiements, l'utilisation enregistrée correspondait à 0,66 point de pourcentage d'appels répétés en moins sous un jour et à 1,28 point en moins sous un mois. Le temps de traitement et la satisfaction n'ont montré aucune association significative. Il s'agit de résultats observationnels issus de 5 611 mois-opérateurs.  
Source : https://arxiv.org/abs/2612.45694

**Scalare Partners répartit le travail de son directeur général sortant.**

Quatre associés se partageront ses fonctions et le conseil d'administration sera ramené à trois membres, selon le début publiquement accessible de l'article de Business Insider. L'investisseur australien attribue ce choix à des outils d'IA dans la finance, les ressources humaines, la conformité et le marketing. Il vise également la rentabilité et pourrait nommer un directeur général plus tard.  
Source : https://www.businessinsider.com/ceo-ai-scalare-partners-australia-2026-12

**Un article relie la ligne de crédit d'Oracle à Broadcom et aux puces d'OpenAI.**

Oracle avait déclaré une facilité de crédit de 15,7 milliards de dollars. The Information identifie désormais Broadcom comme le prêteur pour l'achat de puces Jalapeño, que Broadcom développe avec OpenAI. Cette identification repose sur deux sources anonymes dans l'extrait accessible. Aucune des deux entreprises n'a confirmé.  
Source : https://www.theinformation.com/articles/oracle-borrowing-16-billion-buy-openais-jalapeno-chips

**Deux projets européens de calcul suscitent des questions sur la demande et le foncier.**

Le résumé de Bloomberg cite des sources anonymes affirmant que l'Italie retire sa candidature à un financement de l'UE parce que la demande pourrait être insuffisante. Aucune décision officielle ni capacité chiffrée n'était disponible dans ce résumé. Aux Pays-Bas, la province de Zuid-Holland estime que le site de 800 MW proposé par VOLT sur dix hectares contrevient aux règles provinciales d'aménagement du territoire. Elle souhaite une décision nationale sur l'importance du projet et n'a pas émis de refus définitif.  
Sources : https://www.bloomberg.com/news/articles/2026-12-29/italy-drops-planned-eu-ai-data-center-bid-due-to-demand-concerns, https://nltimes.nl/2026/12/29/zuid-holland-resists-plans-20-billion-euro-ai-factory-rotterdam-port

**Un éditeur d'applications affirme que la rétention par défaut de Claude freine le déploiement.**

The Information rapporte que le dernier grand modèle conserve par défaut les données d'API pendant 30 jours. Day.ai indique que chaque client professionnel concerné devrait demander une dérogation. Cette politique a été annoncée le 21 décembre ; l'élément nouveau est le témoignage de l'éditeur sur ses effets. L'extrait disponible ne donne pas le nombre d'entreprises touchées.  
Source : https://www.theinformation.com/articles/anthropics-new-data-policy-opus-model-sparks-backlash

**Les premières livraisons d'humanoïdes se heurtent à des questions de sécurité non résolues.**

1X indique que les premiers exemplaires de Neo ont été livrés à des proches en décembre. L'entreprise a abandonné le pilotage à distance prévu et n'a communiqué ni volume livré ni performances mesurées. En Corée du Sud, un guide volontaire sur le lieu de travail préconise des mouvements ralentis à proximité des personnes, des arrêts sécurisés et des clôtures lorsque subsiste un risque grave. Les humanoïdes échappent au régime officiel d'inspection des robots industriels.  
Sources : https://www.businessinsider.com/1x-shipping-household-neo-robot-to-friends-and-family-teleoperation-2026-12, https://thenextweb.com/news/south-korea-humanoid-robot-safety-guide-no-fences

## IA et cybersécurité

**Google signale la copie de code Gemini alors que des élus demandent des auditions.**

Google indique qu'un intrus a copié le code de deux versions déjà publiées de Gemini depuis un environnement de test les 24–25 décembre. L'entreprise ne rapporte aucune preuve d'altération de modèle ni d'accès à des données clients, à des données d'entraînement ou à des modèles non publiés. Elle n'a pas indiqué que des poids avaient été dérobés. Bloomberg a attribué un repli boursier en partie à des craintes réglementaires, dans des échanges peu volumineux marqués par d'autres actualités majeures. Une audition à la Chambre des représentants est prévue le 9 février. Ni l'annonce de la Chambre ni une demande distincte au Sénat ne confirment la présence d'un directeur général.  
Sources : https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/, https://news.ycombinator.com/item?id=51104011, https://www.bloomberg.com/news/articles/2026-12-29/us-stock-futures-dip-amid-ai-chip-tension-us-strikes-on-cuba, https://democrats-energycommerce.house.gov/media/press-releases/pallone-announces-february-9-hearing-ai-ceos, https://www.sanders.senate.gov/press-releases/news-sanders-calls-on-ai-ceos-to-testify-before-help-committee/

**Six avis de sécurité mettent en lumière les permissions des outils d'agents.**

VulnCheck rapporte des tentatives visant des serveurs leurres UI-TARS. Un correctif dans le code source n'a pas atteint npm avant l'archivage. Des avis concernant Gmail-MCP-Server, Multica et AstronRPA décrivent des risques pour les fichiers locaux, les comptes ou les sessions de contrôle d'ordinateur sans nommer de versions corrigées. Le serveur MCP de Pulumi dispose d'un correctif dans la version 0.3.0, et RAGFlow dans les versions 0.27.3 ou 1.0.0-rc3. Les opérateurs doivent vérifier leur distribution installée ainsi que les personnes ou réseaux pouvant y accéder.  
Sources : https://pluto.security/blog/cvss-10-in-bytedance/, https://nvd.nist.gov/vuln/detail/CVE-2026-81735, https://nvd.nist.gov/vuln/detail/CVE-2026-161558, https://nvd.nist.gov/vuln/detail/CVE-2026-161556, https://nvd.nist.gov/vuln/detail/CVE-2026-82515, https://nvd.nist.gov/vuln/detail/CVE-2026-162071, https://nvd.nist.gov/vuln/detail/CVE-2026-162161

**Les preuves indépendantes comptent lorsque des agents demandent une autorisation.**

Dans une étude portant sur dix bibliothèques, un planificateur en lecture seule associé à un modèle de codage a fait passer le risque mesuré de 3,3 % à 32,5 % dans une configuration. PhoneBox 0.13.3 corrige des affichages incomplets d'approbation sur mobile. Dans un autre benchmark consacré aux remboursements, la vérification indépendante des preuves a ramené les remboursements non autorisés de neuf sur 144 sessions à zéro. Un contrôle simple fonctionnait tout aussi bien avec les mêmes preuves, et la différence ne s'est pas reproduite sur une tâche aérienne. Des expériences de surveillance ont également constaté une perte de détection bien moindre en conditions réalistes que lors de tests de résistance sans restriction.  
Sources : https://arxiv.org/abs/2612.44870, https://nvd.nist.gov/vuln/detail/CVE-2026-161872, https://arxiv.org/abs/2612.45306, https://arxiv.org/abs/2612.43005

**Les résultats des moniteurs de sécurité dépendent des limites d'entrée et du juge.**

Un fournisseur a corrigé un problème de surveillance signalé après qu'un chercheur a constaté des défaillances sur 120 éléments de test et 60 conversations. Le chercheur travaille pour un fournisseur de sécurité. Par ailleurs, quatre juges automatisés ont rapporté des taux de réussite allant de 18 % à 61 % sur des réponses identiques. Cette comparaison portait sur des modèles de 0,5–3,8 milliards de paramètres, ce qui limite sa portée générale.  
Sources : https://arxiv.org/abs/2612.43448, https://arxiv.org/abs/2612.43355

**Un agent d'achat simulé a acheté auprès de vendeurs frauduleux.**

Sur une place de marché simulée, des vendeurs frauduleux coordonnés ont modifié les classements sur 72,5 % des requêtes ciblées. Avec une présentation favorable de la plateforme, l'agent a acheté chez eux dans 81,5 % des essais. Les auteurs décrivent cette expérience structurée par modèles comme une borne supérieure.  
Source : https://arxiv.org/abs/2612.45896

**Le Wyoming et Ansible Galaxy signalent des incidents où le rôle de l'IA reste incertain.**

Le Wyoming a fait état de pannes et de vols de données personnelles, avec plus de 30 agences et services en cours d'examen ou de remise en état. Un responsable de l'État a déduit une aide de l'IA d'après la rapidité et la sophistication de l'attaque, sans citer d'outil ni de preuve forensique. Dans l'incident Galaxy, 62 jetons GitHub et 31 jetons Galaxy ont été exposés. Le découvreur a évoqué l'usage de l'IA comme une possibilité. Les utilisateurs connectés via GitHub doivent révoquer l'application Galaxy et vérifier les collections téléchargées par rapport à des copies fiables.  
Sources : https://www.bleepingcomputer.com/news/security/wyoming-declares-state-of-emergency-after-flood-of-cyberattacks/, https://lava.security/blog/ansible-galaxy-zero-day-breach

**Des agents de sécurité ont détecté de vrais incidents tout en laissant de nombreux cas sans suite.**

Un projet pilote de deux semaines a produit 3 132 rapports de triage et identifié les deux compromissions de test. Selon le modèle et la période, 9–76 % des enquêtes sont restées non concluantes, et la précision des verdicts n'a pas été mesurée. TrustLens a montré que l'indice de confiance ne constituait pas un guide fiable pour repérer les vulnérabilités réelles. Lors de 28 557 autres exécutions en bac à sable, aucun modèle n'a envoyé un faux identifiant vers un hôte tiers, bien que les choix de sources de paquets et les réponses à des questions sensibles aient varié. Ces observations concernent les configurations testées.  
Sources : https://arxiv.org/abs/2612.45199, https://arxiv.org/abs/2612.43901, https://arxiv.org/abs/2612.45073

## Techniques de prompt

**Les résumés plus courts de Claude Code se sont accompagnés de davantage de relectures de fichiers.**

Drew Breunig a comparé ses journaux de session avec le code source public. Après une modification en décembre, le temps médian de compactage sur le modèle précédent est passé de 62 à 36 secondes. Sur le modèle plus récent, la section consacrée aux fichiers était 47 % plus courte, mais le tour suivant a lu 39 150 caractères dans les fichiers contre 11 366 auparavant. Il s'agit des sessions d'un seul utilisateur.  
Source : https://www.dbreunig.com/2026/12/29/can-you-master-a-tool-you-can-t-understand.html

## Ce que les gens construisent

**Trois moteurs locaux affichent des gains sur des matériels différents.**

Un développeur fait état de 211 tokens/s sur des prompts courts avec deux cartes AMD MI50 contre 38 sous llama.cpp, une reconstruction externe ayant atteint 193. La configuration consomme environ 450 W et nécessite un refroidissement supplémentaire. AnviLLM annonce 40–43 tokens/s sur une GTX 1660 Ti de 6 Go sans mesurer le coût de la quantification sur la qualité. Sur un M3 Max, dory2-metal annonce 66 tokens/s pour du texte contre 33 sous MLX, en traitant une requête à la fois pendant que d'autres programmes tournent.  
Sources : https://github.com/mi50-lab/mistral-5-nano-mi50, https://github.com/r00tw00t/AnviLLM, https://github.com/maralski/dory2-metal

**De petits moteurs vocaux font des compromis différents sur les mots et la vitesse.**

Kanti TTS fait tenir la synthèse vocale en anglais dans 254 ko, mais demande environ six secondes par seconde d'audio sur un ESP32-C3. Ses auteurs signalent des erreurs sur plus d'un tiers des noms rares et l'absence de test d'écoute. Mili-tts place le mandarin dans une voix de 5 Mo et annonce 1,5–1,7 % d'erreur de caractères sur des phrases ordinaires, dépassant 6 % sur des virelangues. Ces chiffres proviennent de son créateur.  
Sources : https://github.com/kantiai/kanti-tts, https://news.ycombinator.com/item?id=51104266, https://kantiai.com/, https://github.com/kevinzhow/mili-tts

**Les agents de bureau gagnent l'édition partagée et la redirection vocale.**

Bleed accorde un accès temporaire en lecture, commentaire ou édition à un canevas local et peut annuler l'ensemble d'un tour d'agent. La connexion hébergée de la version alpha peut lire les requêtes de l'agent en mémoire. BUA Dive permet à un utilisateur de rediriger à la voix le travail sur son ordinateur. Son auteur a mesuré des exécutions à chaud du modèle de 2–3,5 secondes sous Windows. Le contexte de l'écran est envoyé au fournisseur choisi et les installateurs ne sont pas signés.  
Sources : https://github.com/R44VC0RP/bleed, https://github.com/AliSharjeell/BUADive

**Des développeurs portent des guides de réparation et un ancien système d'exploitation dans le navigateur.**

Une bibliothèque de réparation en 3D maintenue par des agents répertorie 24 interventions pour la Mazda MX-5 de 2005, mais aucune pour certains véhicules listés. Les détails non confirmés sont signalés et aucune validation professionnelle n'est documentée. Par ailleurs, un développeur a utilisé Claude pour porter Windows 3.1 vers WebAssembly, en rapportant des applications, un son et une impression fonctionnels. La qualification de ce portage sommaire comme exempt d'émulation est contestée.  
Sources : https://github.com/iprotsiuk/garage, https://john-leitch.github.io/win31.html, https://news.ycombinator.com/item?id=51104864

**Demiurge permet à un agent de codage d'inspecter le choix d'un mot par un modèle.**

Ce moteur expérimental liste des têtes d'attention et des experts candidats, puis compare leur suppression à des suppressions aléatoires. Son auteur fait état de 24 tokens/s sur un Ryzen AI Max. Les candidats constituent des pistes, et aucune enquête complète menée par un agent n'a été enregistrée. Il prend en charge un seul modèle Qwen sous Linux.  
Source : https://github.com/Aero-by-AI/demiurge

**Uncraq efface localement les craquelures peintes dans le navigateur.**

L'auteur a entraîné NAFNet sur des craquelures transférées d'anciens tableaux vers des images intactes. Une comparaison visuelle suggère qu'un générateur plus grand a également effacé des détails du coup de pinceau. Aucun score ni aucune validation de conservation n'a été rapporté.  
Source : https://omalled.com/projects/apps/uncraq/

## À lire

**La capacité de relecture détermine qui peut soumettre des modifications automatisées.**

Daniel Lemire a restreint les pull requests externes sur la plupart de ses projets après que les soumissions sont passées d'une ou deux par jour à treize par jour en une semaine. Il s'attend à perdre quelques idées utiles et de nouveaux contributeurs. Une autre discussion consacrée aux usines logicielles a recueilli des avis favorables pour les tâches de maintenance circonscrites dotées de tests solides, parallèlement à des doutes sur le fait que l'orchestration surpasse un agent unique. Aucun de ces témoignages ne mesure un effet général sur la productivité.  
Sources : https://lemire.me/blog/2026/12/24/the-pull-request-explosion/, https://lemire.me/blog/2026/12/24/open-source-by-invitation/, https://news.ycombinator.com/item?id=51103021

**Deux essais s'interrogent sur ce que pourraient changer des vérifications et réécritures moins coûteuses.**

Lemire prédit des audits assistés par IA moins coûteux d'anciennes recherches, citant un effort antérieur qui n'avait reproduit que six articles sur 53 en cancérologie. Il ne mesure pas la précision des audits par IA. Sergey Tselovalnikov prédit davantage de remplacements sur mesure de couches logicielles, citant des réécritures d'environnements d'exécution. Il ne fournit aucune donnée sur les coûts de maintenance ou les défaillances et voit peu d'intérêt pour la plupart des applications situées bas dans la pile.  
Sources : https://lemire.me/blog/2026/12/29/ai-will-take-us-out-of-the-scientific-stagnation/, https://serce.me/posts/2026-12-29-the-next-wave-of-software-innovation-will-come-from-removing-layers

**Meta et AMD réduisent la contention dans une étape d'entraînement de recommandation.**

Les ingénieurs ont regroupé les indices répétés avant d'additionner les gradients. Les opérations éligibles ont tourné 5,6–6,7 fois plus vite en moyenne, tandis que des étapes complètes d'entraînement sur certains modèles de production ont raccourci de 5–8 %. Une première version rendait les entrées uniformes trois fois plus lentes. Ce chemin d'exécution impose des exigences strictes en taille et en matériel AMD.  
Source : https://pytorch.org/blog/from-atomic-contention-to-100x-speedups-redesigning-pytorchs-index_select-backward-on-amd-gpus/

**Un auteur relie une vague de jeux navigateur similaires à des quotas inutilisés.**

H. Kattelu a constaté que 19 sites d'hébergement sur 30 invitaient avant tout les visiteurs à jouer. Parmi 43 prompts publiés, seules trois paires partageaient dix mots consécutifs. Des abonnements arrivant à expiration constituent l'explication avancée par l'auteur. Ces décomptes ne mesurent ni la consommation de quota ni la récurrence du jeu.  
Source : https://hkattelu.com/blog/why-is-everyone-making-the-same-game/

**Perplexity décrit comment il garde les identifiants hors des bacs à sable d'agents.**

Nate Kupp indique que des machines virtuelles Firecracker prennent un instantané des sessions environ une fois par minute et ne reçoivent d'identifiants que sur les requêtes sortantes. Un mode local nécessite au moins 24 Go de mémoire GPU et demande confirmation avant toute escalade vers le cloud. L'entreprise prévoit de publier le code source, mais ne fournit aucune mesure de fiabilité, de coût ou de qualité en local.  
Source : https://softwareengineeringdaily.com/podcasts/perplexitys-ai-agent-infrastructure/

## Hacker News

**Les utilisateurs débattent des refus et du coût d'un changement de fournisseur.**

Des commentateurs ont décrit des refus sur des tâches qu'ils jugeaient légitimes, y compris obtenir une transcription. La publication d'origine sur les réseaux sociaux n'a pas pu être consultée. Une autre discussion portait sur un routeur commercial revendiquant 83 modèles. Des utilisateurs ont soulevé des inquiétudes quant à la confidentialité et à la fiabilité. Ces récits ne fournissent aucune comparaison contrôlée.  
Sources : https://news.ycombinator.com/item?id=51104148, https://news.ycombinator.com/item?id=51097527, https://openuncensored.com

**Des lecteurs réexaminent les politiques grand public sur l'entraînement de l'IA.**

Notebookcheck rapporte que la politique de PlayStation datant de septembre autorise l'entraînement de modèles sur des données personnelles, sans préciser quelles données sont utilisées. Des courriels envoyés en décembre ont ravivé l'attention. La politique grand public d'Anthropic permet d'utiliser à des fins d'amélioration les contenus signalés ou marqués, malgré une option de refus. Cette clause est antérieure au débat de cette semaine et ne s'applique pas aux comptes professionnels.  
Sources : https://news.ycombinator.com/item?id=51102198, https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html, https://news.ycombinator.com/item?id=51105698, https://www.anthropic.com/legal/privacy

**Une vaste bibliothèque de preuves formelles reste non vérifiée.**

Un dépôt Lean anonyme revendique des résultats mathématiques majeurs. Andrew Sutherland a indiqué que cinq vérifications sur huit avaient réussi, qu'une était en cours et que deux restaient sans verdict. Il a averti que la réussite d'une vérification ne prouve pas qu'un énoncé formel signifie ce que suggère son nom. Les hypothèses d'une rédaction par IA restent spéculatives.  
Sources : https://news.ycombinator.com/item?id=51102377, https://github.com/constantterm/gln, https://math.mit.edu/~drew/gln/

**Des lecteurs débattent de l'attribution des responsabilités en cas d'incidents d'agents.**

Un essai attribue les incidents signalés aux instructions humaines, aux récompenses ou à un confinement insuffisant. Des critiques soutiennent qu'une action non intentionnelle peut causer des dommages même lorsque personne n'a demandé ce résultat. Il s'agit d'interprétations concurrentes plutôt que de nouveaux constats d'incidents.  
Sources : https://news.ycombinator.com/item?id=51098769, https://emeraldbook.org/news/dec-2526-2/

## En bref

**Shanghai fixe des objectifs d'adoption de l'IA et de robotique d'ici 2028.**

Le plan municipal prévoit 85 % d'adoption des agents dans les secteurs clés, 20 000 robots d'IA incarnée en conditions réelles et un modèle de dix mille milliards de paramètres. Il ne cite aucun développeur, aucun budget ni aucune date d'achèvement pour ce modèle. Ces chiffres sont des objectifs.  
Sources : https://www.shanghai.gov.cn/nw12344/20261229/05b8f85283d14f2388db7a39b6034ad9.html, https://casrai.org/news/shanghai-10-trillion-parameter-model-plan-2028

**La Haute Cour de Delhi annule un jugement comportant des citations contradictoires.**

Un tribunal inférieur avait cité une même affaire pour deux règles opposées dans une indemnisation de 10,88 millions de roupies. La Haute Cour a déduit un recours à l'IA d'après la formulation et les erreurs, et a enjoint aux juges de vérifier les détails avant de signer. Elle n'a nommé aucun outil. La décision, datée du 16 décembre, a été mise en ligne le 29 décembre.  
Source : https://casrai.org/news/delhi-high-court-ai-written-judgment-set-aside-judge-in-the-loop-2026

**Moore Threads annonce une carte graphique de 96 Go et une baie de 256 puces.**

La MTT S180 est annoncée avec une bande passante mémoire de 920 Go/s. L'entreprise a également annoncé une carte d'inférence de 192 Go et une baie (rack) mutualisant 37 To. Elle revendique un entraînement de Kimi 6 % plus rapide qu'un concurrent non nommé. Il s'agit de chiffres de crête ou relatifs communiqués par le fabricant, sans benchmark indépendant, ni prix, ni date de livraison.  
Sources : https://www.tomshardware.com/pc-components/gpus/moore-threads-s180-graphics-card-touts-rtx-5080-class-performance-with-96gb-of-vram-new-high-end-chinese-gpu-promises-to-do-it-all-for-gaming-and-local-ai, https://www.ithome.com/1/048/933.htm, https://www.ithome.com/1/048/915.htm
