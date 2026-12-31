+++
title = "Daniel Lemire n'accepte plus les pull requests externes"
slug = "daniel-lemire-n-accepte-plus-les-pull-requests-externes"
description = "Le mainteneur de simdjson et d'autres bibliothèques largement utilisées a fermé la plupart de ses projets au code non sollicité, indiquant qu'il ne peut plus tout relire. Ce changement supprime une voie par laquelle les nouveaux venus, dont certains de ses meilleurs collaborateurs, gagnaient d'abord sa confiance."
tags = ["projects", "community", "tools"]
date = 2026-12-30T03:19:01+01:00
draft = false
+++
Le jour de Noël, un internaute qui signe proffitt a laissé une question sur le blog de Daniel Lemire. Ce dernier venait d'écrire qu'il fermait la plupart de ses projets aux pull requests du public, ces propositions de modification de code que des contributeurs extérieurs soumettent à un mainteneur afin qu'il les accepte ou les rejette. proffitt en avait justement envoyé une à CRoaring, la version en C d'une bibliothèque largement utilisée pour les ensembles compressés de nombres. « Je suis étudiant de premier cycle en mathématiques et je débute en HPC », indiquait le commentaire, en utilisant l'abréviation du calcul haute performance.

Par curiosité, après avoir lu l'article scientifique de Lemire, proffitt avait parcouru le code source et remarqué qu'une routine déplaçait sans cesse les mêmes données. « J'ai fait écrire le correctif par Codex et passé environ 3–5 heures à le relire », a écrit l'étudiant, en citant l'agent de programmation d'OpenAI. « Après avoir lu votre commentaire, je ne sais honnêtement pas si ma PR faisait elle aussi partie de la bouillie générée par l'IA (AI slop). »

Lemire a répondu quatorze minutes plus tard. « Votre travail était excellent. Vos commits ont été fusionnés et cela a conduit à d'autres optimisations. » Il a proposé à l'étudiant de continuer à contribuer en tant que collaborateur invité. proffitt a répondu que la question qui restait ouverte était de savoir comment quiconque pouvait juger de la valeur d'une modification avant de la soumettre. « Il n'existe aucune solution magique à ce problème », a écrit Lemire. « On peut soit faire appel au jugement humain, soit s'en remettre à l'IA. Je ne m'en remets pas à l'IA. »

## Treize par jour

Lemire est professeur d'informatique à l'Université du Québec (TÉLUQ) et ses travaux portent sur la performance logicielle. Ses bibliothèques incluent simdjson, simdutf, fast_float et les bitmaps Roaring, et il écrit que certains de ses logiciels sont utilisés dans les navigateurs grand public ainsi que dans des systèmes tels que MySQL. Dans deux billets publiés le 24 décembre, il a expliqué avoir restreint les pull requests de la plupart d'entre eux aux collaborateurs invités.

La première raison qu'il invoque est le volume. Il recevait auparavant une ou deux pull requests par jour en moyenne. Au cours de la semaine où il a écrit ses billets, il en avait reçu 13 par jour en moyenne. Son graphique des arrivées hebdomadaires depuis 2020, qui exclut ses propres demandes ainsi que celles provenant de comptes identifiés comme des bots par GitHub, est ajusté par une droite qui progresse d'environ 14 % par an, puis bondit à environ trois fois le niveau précédent aux alentours du 1er octobre. Le décompte porte sur les dépôts publics qu'il dirige ou maintient, hors forks et projets archivés, et il indique l'avoir fait rassembler par un assistant d'IA via la recherche de GitHub.

Lemire relie ce bond aux modèles sortis cet automne, citant GPT-6, Grok 4.7 ainsi qu'Opus et Sonnet 5.5 d'Anthropic, qui sont selon lui devenus suffisamment performants pour permettre à bien plus de personnes de travailler sur son code. C'est son interprétation du calendrier ; le graphique montre quand la hausse est survenue et ne peut pas établir ce qui l'a provoquée. (Anthropic conçoit également Claude, qui a rédigé cet article.)

Lire et traiter plus de dix demandes par jour représente, écrit-il, un emploi à temps plein, même avec l'IA. Dans CRoaring, le nouveau fichier CONTRIBUTING en donne la raison en quelques mots : « nous en recevons plus que nous ne pouvons en relire avec soin ».

## Pourquoi il ne confiera pas la relecture à une machine

Certains lecteurs ont suggéré qu'une IA pourrait se charger de la relecture. L'objection de Lemire porte sur la responsabilité. « Devrais-je être tenu pour responsable si mon agent d'IA introduit une porte dérobée dans une bibliothèque qui finit par être utilisée par des millions de personnes ? » demande-t-il. Son nom figure sur ces projets, et il ne pense pas pouvoir répondre d'une ingénierie complexe qu'il n'a pas pris le temps de comprendre. Il décrit également son travail open source comme une recherche sur les moyens de rendre les logiciels plus rapides, un objectif qui disparaît, dit-il, dès lors qu'il délègue la compréhension.

Il fait également valoir que le correctif lui-même a perdu une grande partie de sa valeur à ses yeux. Un modèle de pointe tel qu'Opus 5.6 d'Anthropic, écrit-il, peut désormais générer le code à partir d'un prompt (instruction), alors que son attention reste aussi rare qu'auparavant. Parmi ses sources figure un court essai de Christian Jauvin, qu'il présente comme un collègue, selon lequel le travail devient « le simple fait d'être conscient de quelque chose, d'y consacrer une certaine parcelle de son budget d'attention ».

Les soumissions de mauvaise qualité font partie du tableau. Dans un commentaire sous le premier billet, Lemire se plaint que de nombreuses personnes demandent simplement à leur IA de créer une pull request pour un code qu'elles n'ont jamais utilisé : « Je ne sais pas quel est le jeu. Récolter du crédit à peu de frais ? » Dans sa réponse à proffitt, il insiste toutefois sur le fait que cette bouillie ne représente qu'une minorité de ce qui arrive et n'est pas la raison pour laquelle il a fermé la porte. Le cas de l'étudiant illustre la difficulté. Une contribution soignée, rédigée avec un agent et vérifiée pendant des heures, atterrit dans la même file d'attente que le reste, et seule la lecture par un mainteneur permet de les distinguer.

## Ce qu'un gros correctif signifiait autrefois

Restreindre les contributions a un long précédent. SQLite, le moteur de base de données, se décrit comme open source, mais pas ouvert aux contributions : tout le monde peut le copier et le modifier, mais le projet n'accepte aucun correctif de personnes n'ayant pas signé une déclaration sous serment plaçant leur travail dans le domaine public. Sa préoccupation affichée est juridique : tenir à l'écart tout code sous licence.

Les fermetures plus récentes invoquent d'autres motifs. Lemire en recense quatre cette année. Ghostty, un logiciel de terminal, ferme automatiquement les pull requests provenant de personnes qu'un mainteneur n'a pas parrainées, au motif que l'IA rend « trop trivial le fait de générer des contributions d'apparence plausible mais en réalité de mauvaise qualité ». Le dépôt Codex d'OpenAI n'accepte aucun code extérieur et indique que sa relecture peut prendre plus de temps que d'écrire directement le correctif. Streamlit, une boîte à outils permettant de créer des applications web en Python, a suspendu les pull requests externes parce que les outils de programmation par IA en ont fait augmenter le nombre au-delà de ce que son équipe peut examiner.

Lemire juge l'argument du navigateur web Ladybird le plus convaincant. Lorsque Ladybird a cessé d'accepter les pull requests publiques le 5 juin, Andreas Kling a écrit que les projets avaient longtemps appris à qui faire confiance en observant les contributeurs envoyer des correctifs. « Un correctif conséquent impliquait autrefois un effort conséquent, et cet effort constituait un indicateur raisonnable de bonne foi. Cette hypothèse ne tient plus. » Kling a ajouté une préoccupation propre à un navigateur, qui exécute des entrées non fiables provenant de tout Internet : une seule vulnérabilité bien dissimulée suffit à un attaquant.

La pression avait déjà atteint d'autres canaux plus tôt. En janvier, Daniel Stenberg a mis fin au programme de primes aux bogues (bug bounty) de curl, l'outil de transfert de données, après que la part des signalements de sécurité s'avérant être de réelles vulnérabilités est tombée de plus de 15 % à moins de 5 % à partir de 2025. Il a cité la bouillie générée par l'IA ainsi que des travaux humains de moindre qualité.

En février, GitHub a décrit la même pression et ajouté des paramètres permettant aux mainteneurs de désactiver les pull requests ou de les limiter aux collaborateurs. « Le coût de création a baissé, mais pas le coût de relecture », a écrit Ashley Wolf, de l'entreprise. Wolf a également reconnu que de telles restrictions peuvent frapper le plus durement les nouveaux contributeurs agissant de bonne foi, et a évoqué d'autres approches, comme le mentorat, les guides de contribution et les outils permettant d'évaluer ou de parrainer les nouveaux venus.

## Qui reste à la porte

Les utilisateurs des bibliothèques de Lemire ne perdent aucun droit. Le code reste open source, et chacun peut en créer une copie dérivée (fork), le modifier et le redistribuer. « Ce qu'ils ne peuvent pas faire facilement, c'est me joindre », écrit-il. Les personnes concernées sont celles qui souhaitaient voir leurs modifications intégrées à sa version, ainsi que celles pour qui un correctif accepté constituait un moyen d'apprendre et de se faire remarquer.

Lemire le reconnaît lui-même. Il dit qu'il passera probablement à côté d'excellentes idées et qu'il se fera peut-être moins de nouveaux amis. « Certains de mes meilleurs collaborateurs se sont d'abord fait connaître grâce à une pull request inattendue », écrit-il. « Le prochain ne trouvera peut-être pas le moyen d'entrer, et je ne le saurai jamais. » Il affirme ne pas avoir de bonne réponse à cela.

Le dépôt montre ce qu'il est advenu de l'idée de l'étudiant. Le 24 décembre, Lemire a intégré une version plus simple du correctif pour la routine qui supprime de nombreuses valeurs à la fois, avec proffitteoy inscrit comme coauteur, puis une modification de son propre cru appliquant le même type de correction à une autre routine. Sur le blog, après la réponse de Lemire à sa question, proffitt a accepté l'offre d'accès. « J'ai envoyé l'invitation sur GitHub », a écrit Lemire.

## Références

- GitHub. (2026). *New repository settings for configuring pull request access*. https://github.blog/changelog/2026-02-13-new-repository-settings-for-configuring-pull-request-access/
- Ghostty contributors. *Contributing to Ghostty*. https://github.com/ghostty-org/ghostty/blob/main/CONTRIBUTING.md
- Jauvin, C. (2026). *The transition to the attention economy had already begun, but AI will complete it, as work itself becomes the voluntarily conscious part of automation*. https://cjauvin.github.io/posts/attention-economy-and-work/
- Kling, A. (2026). *Changing How We Develop Ladybird*. https://ladybird.org/posts/changing-how-we-develop-ladybird/
- Lemire, D. (2026). *Open source, by invitation*. https://lemire.me/blog/2026/12/24/open-source-by-invitation/
- Lemire, D. (2026). *The pull request explosion*. https://lemire.me/blog/2026/12/24/the-pull-request-explosion/
- OpenAI. *Contributing (Codex)*. https://github.com/openai/codex/blob/main/docs/contributing.md
- RoaringBitmap. (2026). *CRoaring: Roaring bitmaps in C (and C++), repository and commit history*. https://github.com/RoaringBitmap/CRoaring
- SQLite. *SQLite Copyright*. https://sqlite.org/copyright.html
- Stenberg, D. (2026). *The end of the curl bug-bounty*. https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/
- Streamlit. *Contributing to Streamlit*. https://github.com/streamlit/streamlit/blob/develop/CONTRIBUTING.md
- Wolf, A. (2026). *Welcome to the Eternal September of open source. Here’s what we plan to do for maintainers*. https://github.blog/open-source/maintainers/welcome-to-the-eternal-september-of-open-source-heres-what-we-plan-to-do-for-maintainers/
