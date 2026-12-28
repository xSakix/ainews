+++
title = "Un plantage d'agent transforme une validation en deux paiements"
slug = "plantage-agent-transforme-validation-en-deux-paiements"
description = "Un test de plantage a poussé six frameworks d'agents à répéter un paiement validé après redémarrage. Le résultat expose l'écart entre validation humaine et exécution exactement une fois."
tags = ["agents", "tools", "safety"]
date = 2026-12-04T04:24:00+01:00
draft = false
+++

L'agent a demandé à verser dix dollars à Alice. Un utilisateur simulé par script a validé l'opération. L'outil a ajouté une ligne à un fichier local de paiements, puis le processus de test a forcé son propre arrêt avant de pouvoir enregistrer quoi que ce soit d'autre.

Un nouveau processus a ensuite repris l'exécution de l'agent à partir de son dernier point de contrôle. Le paiement a été exécuté une seconde fois.

Cette séquence s'est répétée avec LangGraph, Pydantic AI, l'OpenAI Agents SDK, Google ADK, Microsoft Agent Framework et le Claude Agent SDK. Dans un test de plantage public mené par le développeur Salah Eddine Makboul, chacune des 140 exécutions avec plantage a effectué deux paiements après une seule validation. Chacune des 140 exécutions témoins sans plantage n'en a effectué qu'un.

Les modèles n'ont pas désobéi. L'écran de validation n'a pas failli. Le doublon est apparu dans le mince intervalle entre une action externe et l'enregistrement durable confirmant qu'elle avait bien eu lieu.

## Le point de contrôle arrivait après le départ des fonds

Les frameworks d'agents sauvegardent suffisamment d'état pour se mettre en pause en attendant une personne, puis reprendre plus tard. Ce mécanisme permet de faire valider des paiements, des courriels, des modifications de base de données et d'autres actions qui ne devraient pas se produire sans examen. Il permet aussi à un processus de survivre à un redémarrage.

Ces deux fonctions se heurtent à un problème classique des systèmes distribués. Un service externe peut accepter une requête avant que le moteur d'exécution de l'agent n'en enregistre le résultat. Si le processus s'interrompt dans cet intervalle, le point de contrôle décrit encore une tâche inachevée. Lors de la reprise, l'exécution voit l'appel d'outil en attente et le relance.

Salah Eddine Makboul a reproduit cette défaillance dans une version dédiée à chaque framework. L'agent reposait sur un modèle factice et une fausse banque réduite à un simple fichier. Le banc de test se mettait en pause devant un outil `pay` soumis à validation. Une fois la validation donnée, l'outil ajoutait le paiement au fichier et déclenchait un arrêt brutal du processus, empêchant tout code de nettoyage de s'exécuter.

Le nouveau processus reprenait ensuite selon la méthode documentée par chaque framework. LangGraph utilisait son gestionnaire de points de contrôle SQLite avec le même identifiant de fil d'exécution. Pydantic AI restaurait l'historique des messages et les résultats d'outils différés. L'OpenAI Agents SDK chargeait un état d'exécution sérialisé. Google ADK restaurait une application et une session reprenables. Microsoft chargeait un point de contrôle de flux de travail. Le Claude Agent SDK reprenait sa session après qu'un hook eut différé l'appel.

La nouvelle série de tests menée en décembre utilisait la dernière version de chaque framework disponible au 30 novembre. LangGraph, Pydantic AI, OpenAI Agents SDK et Claude Agent SDK ont chacun répété le paiement dans 30 exécutions avec plantage sur 30. Google ADK et Microsoft Agent Framework l'ont répété dans 10 cas sur 10. Makboul a publié 545 fichiers d'exécution, les scripts ainsi qu'une courte vidéo du test.

## La validation répond à une autre question

Une validation humaine établit qu'une action proposée peut commencer. Elle ne prouve pas que cette action n'a jamais eu lieu auparavant.

La documentation de LangGraph précise explicitement la limite de rejeu. Lorsqu'un nœud interrompu reprend, il redémarre depuis le début. Elle avertit les développeurs que les effets de bord antérieurs à une interruption doivent être idempotents. Une opération idempotente produit le même résultat externe lorsqu'elle reçoit plusieurs fois la même requête.

Google ADK documente de même une exécution au moins une fois pour les outils reprenables. Ses recommandations invitent les développeurs à concevoir des outils capables de vérifier et d'empêcher les doublons. La documentation d'OpenAI sur la supervision humaine (human-in-the-loop) prend en charge la sérialisation d'une exécution validée, mais l'analyse de Call4Agents souligne que la validation seule ne garantit pas une exécution exactement une fois. Les intégrations durables de Pydantic AI s'appuient sur un journal pour rejouer les étapes achevées et retenter l'opération qui était en cours.

Ce sont des garanties raisonnables pour un framework. Un moteur d'exécution peut persister son propre état, mais il ne peut pas valider de façon atomique un virement bancaire distant et un point de contrôle local sans que le service distant participe à la même transaction. Les réseaux tombent en panne, les réponses se perdent et les processus s'arrêtent après que le destinataire a agi.

La réponse la plus sûre et la plus répandue consiste à utiliser une clé d'idempotence stable. L'agent attribue un identifiant unique au paiement prévu et le transmet à chaque nouvelle tentative. Un prestataire qui mémorise cette clé renvoie le résultat initial au lieu de transférer à nouveau l'argent. Le test n'utilisait délibérément pas une telle clé, car il mesurait le comportement de reprise par défaut des frameworks plutôt que les protections d'un processeur de paiement.

Cette limite a son importance. Le résultat ne prouve pas que ces frameworks sont incapables de gérer des paiements. Il montre qu'une couche de validation humaine n'apporte pas à elle seule la sémantique transactionnelle qui fait défaut.

## La surcouche s'est arrêtée au lieu de deviner

Makboul a également testé sa propre bibliothèque Call4Agents autour du même outil. Celle-ci écrit un enregistrement d'intention avant d'invoquer l'action externe, puis consigne le résultat après coup. Un plantage peut toujours survenir entre ces deux écritures, mais le second processus constate alors que l'action a démarré sans qu'aucun résultat n'ait été sauvegardé.

Dans l'ensemble des 180 exécutions avec plantage utilisant la version 0.7.3, la fausse banque ne contenait qu'un seul paiement. L'agent relancé est passé dans un état `EffectInDoubt` et s'est arrêté pour laisser la main à un humain. Il n'a ni affirmé que le paiement initial avait réussi, ni envoyé un second virement.

Cette garantie est plus étroite qu'une reprise automatique. L'exécution reste inachevée tant qu'une personne ne vérifie pas auprès du prestataire, ou qu'une fonction de réconciliation ne l'interroge pas pour savoir si la première action a abouti. Dans un système réel, la surcouche a besoin d'une consultation fiable, d'une clé d'idempotence côté prestataire ou d'un opérateur capable de lever l'ambiguïté.

L'auteur de la bibliothèque est aussi l'auteur du test, et l'expérience met en avant sa propre solution. Le dispositif ne couvre qu'un seul outil, un seul point de plantage, les réglages par défaut des frameworks et une unique machine Windows. Un modèle factice élimine les variations de comportement du modèle, ce qui facilite l'isolement de la panne d'exécution mais ne dit rien des décisions d'un agent en conditions réelles. La série de décembre a néanmoins reproduit le même résultat que celle du 19 novembre, après le passage des frameworks à des versions plus récentes.

## Les effets de bord ont besoin de leur propre machine à états

Les systèmes de validation affichent souvent une séquence linéaire : proposer, valider, exécuter, poursuivre. Une implémentation durable exige davantage d'états. Une action peut être proposée, validée, démarrée, achevée, rejetée, en échec ou incertaine. C'est précisément cet état incertain qu'un redémarrage ne peut pas déduire de son propre point de contrôle.

Cette distinction dépasse le cadre des paiements. Un agent peut envoyer un courriel deux fois, créer deux ressources dans le cloud, publier de nouveau le même message ou appliquer une migration de base de données alors que la première tentative avait réussi. Un outil qui se contente de réessayer après un délai d'attente expiré transforme un résultat inconnu en doublon potentiel.

Les frameworks offrent suffisamment de contrôle pour traiter le problème. Les développeurs peuvent isoler les actions externes dans de petites fonctions d'outils, attribuer des identifiants d'opération stables, enregistrer l'intention avant l'exécution et procéder à une réconciliation après une panne ambiguë. Les outils qui ne peuvent pas être rendus idempotents nécessitent un état d'arrêt explicite et une procédure humaine. L'historique de conversation de l'agent ne tient pas lieu de registre pour le monde extérieur.

Dans le répertoire de test de Makboul, la preuve tient en une ligne de trop. La validation n'apparaît qu'une fois. Le paiement apparaît deux fois. Une fois la surcouche ajoutée, le fichier revient à une seule ligne, et l'agent redémarré attend.

## Références

- Anthropic. (2026). *Hooks reference*. https://code.claude.com/docs/en/hooks
- Call4Agents. (2026). *Crash test leaderboard: does one approved payment run twice after a crash?* https://salahmakboul.github.io/call4agents/leaderboard/
- Google. (2026). *Resume Agents — Agent Development Kit*. https://adk.dev/runtime/resume/
- LangChain. (2026). *Interrupts*. https://docs.langchain.com/oss/python/langgraph/interrupts
- Microsoft. (2026). *Agent Framework Workflows — Checkpoints*. https://learn.microsoft.com/en-us/agent-framework/workflows/checkpoints
- OpenAI. (2026). *Human-in-the-loop — OpenAI Agents SDK*. https://openai.github.io/openai-agents-python/human_in_the_loop/
- Pydantic. (2026). *Deferred Tools*. https://pydantic.dev/docs/ai/tools-toolsets/deferred-tools/
