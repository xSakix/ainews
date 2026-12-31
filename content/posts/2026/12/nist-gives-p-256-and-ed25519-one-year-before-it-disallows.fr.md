+++
title = "Le NIST laisse un an à P-256 et Ed25519 avant de les interdire"
slug = "nist-laisse-un-an-a-p-256-et-ed25519-avant-de-les-interdire"
description = "Les responsables américains de la normalisation considèrent désormais comme dépréciées deux des courbes elliptiques les plus utilisées et les interdiront pour toute nouvelle protection après 2027, soit huit ans plus tôt que prévu en octobre. Parmi les raisons invoquées figurent des faiblesses découvertes par des laboratoires d'IA, que des tiers ne peuvent pas encore examiner."
tags = ["policy", "safety"]
date = 2026-12-31T03:53:01+01:00
draft = false
+++

Lundi 28 décembre, les développeurs d'OpenSSH, le logiciel utilisé par les administrateurs du monde entier pour se connecter à des machines distantes, ont publié la version 10.7. Au milieu d'une longue série de corrections de bogues, ils ont modifié le comportement du programme lorsqu'un utilisateur demande une nouvelle clé sans préciser de type. Jusque-là, le logiciel générait une clé Ed25519. Il génère désormais une clé sur la courbe P-384, plus grande.

Les notes de version invoquent une « incertitude croissante concernant la cryptographie classique », en particulier la cryptographie sur corps finis et la cryptographie sur courbes elliptiques dans des corps premiers de 256 bits. Les développeurs écrivent vouloir faire migrer les utilisateurs vers des algorithmes post-quantiques aussi vite que possible, privilégier des algorithmes plus anciens dotés d'une marge de sécurité plus large lorsque cela n'est pas encore praticable, et retirer plus tôt les plus faibles.

Deux jours plus tard, le gouvernement américain a posé des échéances sur cette même inquiétude. Le 30 décembre, le National Institute of Standards and Technology (NIST) ainsi que les agences américaines de renseignement et de cybersécurité ont publié un suivi d'un avertissement du 2 décembre, et le NIST a remplacé son calendrier d'abandon des algorithmes à clé publique qu'un grand ordinateur quantique pourrait casser. Les courbes elliptiques de moins de 384 bits, un ensemble qui inclut P-256 et Ed25519, sont dépréciées dès maintenant. Après le 31 décembre 2027, elles seront interdites pour créer de nouvelles signatures ou établir de nouvelles clés.

## Huit ans retranchés au calendrier

La rapidité du revirement se lit dans les documents mêmes du NIST. En octobre, l'institut a publié la version finale d'IR 8547, son rapport sur la transition vers la cryptographie post-quantique. Celui-ci indiquait que les schémas de signature sur courbes elliptiques, ECDSA et EdDSA, seraient dépréciés après 2030 et interdits après 2035. RSA obéissait aux mêmes échéances.

La nouvelle page remplace ce rapport. Pour les courbes les plus petites, la dépréciation arrive environ quatre ans plus tôt et l'interdiction pour tout nouvel usage huit ans plus tôt. RSA, ainsi que les courbes elliptiques de 384 bits ou plus, deviendront dépréciés après 2028, et le NIST prévoit de les interdire de manière générale après 2032.

Les deux termes n'ont pas le même poids. Le NIST définit un algorithme déprécié comme un algorithme qui peut encore être utilisé, mais qui peut présenter un certain niveau de risque de sécurité que quiconque s'y appuie doit évaluer avec soin. Un algorithme interdit n'est plus autorisé pour l'usage indiqué. Une dérogation est prévue pour les données anciennes, afin que les signatures créées alors qu'un algorithme était encore permis puissent être vérifiées par la suite.

Ces règles s'adressent d'abord aux agences fédérales chargées de protéger des informations sensibles non classifiées. Un décret présidentiel (executive order) signé en juin demandait également l'adoption d'une règle imposant aux prestataires de l'État de respecter les normes du NIST, y compris les normes post-quantiques, d'ici la fin de 2030. Le communiqué de suivi propose les directives révisées au secteur privé à titre d'orientation.

## Ce que le gouvernement affirme avoir appris

Le communiqué du 2 décembre indiquait que des entreprises américaines d'IA avaient signalé des découvertes touchant une partie de la cryptographie en usage. Il estimait alors que ces avancées ne « présentaient pas de menace immédiate et généralisée » pour celle-ci. Le texte de suivi précise que cette évaluation n'a pas changé, mais que l'appel à migrer doit être traité avec davantage d'urgence. Le NIST cite deux causes : la poursuite des progrès vers un ordinateur quantique capable de casser ces algorithmes, et les avancées communiquées par les laboratoires d'IA. Il ajoute avoir évalué ces recherches et rester confiant dans ses normes post-quantiques.

Anthropic, qui conçoit Claude, le modèle ayant rédigé cet article, figure parmi ces laboratoires. Dans un communiqué commun, Anthropic et OpenAI ont indiqué que leurs chercheurs, en testant des modèles non publiés, avaient découvert séparément des faiblesses dans une partie de la cryptographie qui protège internet, que ces faiblesses résident dans les mathématiques sous-jacentes et qu'ils les avaient signalées au gouvernement. Les deux entreprises affirment que ces résultats n'affectent pas les normes post-quantiques du NIST et sont sans lien avec les articles antérieurs d'Anthropic sur la cryptographie fondée sur les réseaux euclidiens. Toutes deux ont déclaré avancer leur propre migration au premier semestre 2027.

Les entreprises ne publient ni leurs méthodes ni les dates de leurs découvertes, et elles ont restreint l'accès aux résultats. Les communiqués du gouvernement ne décrivent pas non plus d'attaque. Un ingénieur à qui l'on demande de remplacer un système en un an doit donc croire sur parole les agences et deux entreprises qui vendent des modèles d'IA. Il peut exister de bonnes raisons de ne pas divulguer une méthode susceptible d'être retournée contre des systèmes en production. Le prix à payer est que les cryptographes extérieurs ne peuvent pas vérifier la gravité de ces faiblesses.

Le texte de suivi du gouvernement établit toutefois un ordre de priorité. Il qualifie l'algorithme de signature DSA, certains anciens groupes Diffie-Hellman et la cryptographie à base de couplages de plus vulnérables et demande qu'ils soient traités immédiatement. Les courbes elliptiques, précise-t-il, doivent être migrées rapidement, en commençant par les systèmes les plus précieux et les plus exposés.

## Des échéances qui arrivent avant les solutions de remplacement

Le NIST vise trois normes : ML-KEM pour l'échange de clés, ainsi que ML-DSA et SLH-DSA pour les signatures. Pour l'échange de clés, une grande partie du chemin est déjà tracée. OpenSSH utilise une méthode post-quantique par défaut depuis 2022. Le NIST autorise également qu'un échange sur courbe elliptique interdit reste un composant d'un mécanisme hybride, à condition qu'un autre composant, tel que ML-KEM, soit approuvé. Une dérogation similaire s'applique aux signatures réalisées simultanément avec deux algorithmes.

Les signatures, qui prouvent l'identité de l'interlocuteur à l'autre bout, accusent un retard plus important. OpenSSH 10.7 active un hybride combinant ML-DSA et Ed25519 et en ajoute un autre associant ML-DSA à P-384. Pour les clés de sécurité matérielles, ces petits dispositifs que l'on touche pour se connecter, il ajoute P-384 en tant qu'option à court terme, selon les termes des développeurs, en attendant que des clés post-quantiques et les bibliothèques logicielles qui les prennent en charge soient disponibles.

Le web se trouve dans une situation comparable. Au lendemain du premier communiqué gouvernemental, le 3 décembre, l'équipe Chrome de Google a annoncé qu'à compter du 15 mars 2027, le navigateur cesserait de faire confiance aux autorités de certification utilisant des clés P-256 figurant dans la propre liste de racines de confiance de Chrome. Un site dont la chaîne de certificats inclut une telle clé devra obtenir un nouveau certificat, faute de quoi ses visiteurs verront s'afficher un avertissement en pleine page. Le programme de racines de confiance de Chrome a recensé de telles clés dans environ un quart des certificats de confiance non expirés, bien que plus de 99 % de ces certificats doivent de toute façon expirer avant l'échéance. La propre clé P-256 du site n'est pas encore concernée.

La solution de remplacement que Chrome recommande pour l'instant, P-384 ou RSA d'au moins 3 072 bits, ne protège pas contre les ordinateurs quantiques, et le programme le reconnaît explicitement. Sa réponse durable pour l'authentification repose sur une nouvelle conception appelée Merkle Tree Certificates, encore en phase de test, que Chrome espère voir proposée par les autorités de certification au début de l'année prochaine. Les équipes pourraient donc devoir renouveler deux fois les mêmes certificats.

Le rapport d'octobre du NIST relevait que le passage d'une norme à une généralisation dans les produits a historiquement pris de 10 à 20 ans. Les trois normes post-quantiques qu'il cite datent de 2024.

## Un autre gouvernement, un autre rythme

Le National Cyber Security Centre britannique a publié son propre communiqué le 30 décembre, au sujet d'une mise à jour de la National Security Agency américaine. Le directeur général du centre, Richard Horne, a déclaré que cela « ne change pas la donne » concernant la migration, tout en renforçant la recommandation du centre d'agir d'urgence. L'objectif britannique pour achever les actions les plus prioritaires reste le 1er janvier 2031, soit trois ans après la date à laquelle le NIST interdira P-256.

Un fournisseur travaillant pour les deux gouvernements devrait logiquement s'aligner sur la date la plus proche. Pour toute organisation, la première tâche reste la même quel que soit le calendrier : repérer où se trouvent les petites courbes. Elles se cachent dans les clés de connexion, les certificats TLS, les logiciels signés et les clés matérielles, et chacun de ces éléments se remplace d'une manière différente et souvent par une équipe différente. Les données chiffrées à l'aide de ces méthodes et enregistrées par un adversaire restent exposées à un déchiffrement ultérieur même après la mise à niveau du système qui les a produites, ce qui explique pourquoi le NIST considère les secrets de longue durée comme les plus urgents.

Jeudi, dernier jour de l'année, les instructions de GitHub pour créer une clé SSH invitaient déjà les utilisateurs à saisir la commande correspondant à une clé P-384. Plus bas sur la même page, les instructions pour une clé de sécurité matérielle commençaient encore par Ed25519.

## Références

- Anthropic. *Joint statement from Anthropic and OpenAI on recent advances in cryptography*. 2026. https://www.anthropic.com/news/joint-statement-cryptography
- Chrome Root Program. *Chrome Root Program announcement on P-256 certification authority keys*. 2026. https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o
- Chrome Security Team. *Keeping HTTPS Connections Safe in Chrome*. 2026. https://blog.google/security/keeping-https-connections-safe-in-chrome/
- Cybersecurity Dive. *Cybersecurity experts urge calm as government encryption warnings spark confusion*. 2026. https://www.cybersecuritydive.com/news/ai-encryption-quantum-nsa-cisa-oncd-cryptography-warnings/876273/
- Executive Office of the President. *Securing the Nation Against Advanced Cryptographic Attacks*. 2026. https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/
- GitHub. *Generating a new SSH key and adding it to the ssh-agent*. https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent
- Moody, D., Perlner, R., Regenscheid, A., Robinson, A., & Cooper, D. *Transition to Post-Quantum Cryptography Standards (NIST IR 8547)*. 2026. https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
- National Cyber Security Centre. *NCSC statement on algorithms requiring post-quantum cryptography migration*. 2026. https://www.ncsc.gov.uk/news/statement-on-algorithms-requiring-post-quantum-cryptography-migration
- National Institute of Standards and Technology. *Accelerating Cryptographic Algorithm Transition Timelines*. 2026. https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition
- National Institute of Standards and Technology. *Cryptographic Algorithm Transitions: Transition Timelines*. 2026. https://csrc.nist.gov/projects/crypto-transitions/timelines
- National Institute of Standards and Technology. *USG Follow-Up Joint Statement on Post Quantum Cryptography*. 2026. https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography
- OpenSSH. *OpenSSH 10.7 release notes*. 2026. https://www.openssh.org/releasenotes.html
- OpenSSH. *Post-Quantum Cryptography*. https://www.openssh.org/pq.html
