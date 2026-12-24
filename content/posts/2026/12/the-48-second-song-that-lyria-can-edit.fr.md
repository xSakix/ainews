+++
title = "La chanson de 48 secondes que Lyria peut modifier"
slug = "la-chanson-de-48-secondes-que-lyria-peut-modifier"
description = "Lyria 4 de Google permet à un musicien de modifier une partie d'un enregistrement après l'avoir écouté. Le plan du modèle pour une courte chanson montre comment il repère ce qu'il faut conserver."
tags = ["models", "tools"]
date = 2026-12-16T04:28:09+01:00
draft = false
+++

Le plan de *Cool Right Down* prévoit 92 battements par minute. Dans les 48 secondes que Google a allouées au morceau, il y a de la place pour un couplet, un pré-refrain et un refrain. Chacun a sa place dans le minutage, des paroles à chanter et un ensemble d'indications musicales. Google a publié ce plan à l'occasion du lancement de Lyria 4, le 15 décembre. Un musicien peut lire l'arrangement avant d'entendre une note.

Cet enchaînement compte surtout lors de la deuxième prise. Un auditeur pourrait apprécier la mélodie et souhaiter un autre instrument en accompagnement. Décrire à nouveau toute la chanson laisserait le modèle deviner quelles parties de sa première interprétation valaient la peine d'être conservées. Donner à l'instruction une place dans un arrangement existant permet de formuler une demande plus ciblée.

## Deux façons de cibler une modification

Google décrit deux types de modification. L'un porte sur le temps. Un musicien peut choisir le passage contenant des paroles insatisfaisantes et demander un nouveau texte à cet endroit. L'autre sélectionne une couche instrumentale, couramment appelée stem. Elle peut s'étendre sur plusieurs sections. Le musicien peut demander un accompagnement différent tout en conservant la ligne vocale, puis exporter le résultat depuis Flow Music vers une station de travail audio numérique.

Pour un enregistrement existant, Google indique que Lyria identifie d'abord les sections, les instruments, les transitions, les paroles et le tempo. Pour une nouvelle composition, il établit ces éléments avant de générer le son. La fiche du modèle décrit le système audio sous-jacent comme un modèle de diffusion opérant sur des représentations compressées du son dans le temps. Le plan offre au musicien un moyen de désigner le couplet ou la batterie sans avoir à décrire ces représentations.

## Ce que l'auditeur a entendu

En mars, Lyria 3 Pro pouvait déjà générer un morceau d'une durée maximale de trois minutes. Lyria 4 accepte des demandes allant d'environ 45 secondes à cinq minutes, avec une durée par défaut pouvant atteindre trois minutes. Ce plafond plus élevé compte pour un arrangement complet. Pour l'exemple de 48 secondes, le changement le plus déterminant est de pouvoir revenir sur quelques secondes à l'intérieur du morceau.

Google a comparé le nouveau modèle à Lyria 3.5 lors de tests d'écoute. Ses évaluateurs ont préféré le nouveau rendu dans l'ensemble et lui ont attribué de meilleures notes pour la clarté et la cohésion entre les différentes parties. Ils ont également relevé moins d'erreurs de prononciation. Ces appréciations portent sur la musique produite. Elles n'indiquent pas à un producteur à quelle fréquence une modification demandée préservera exactement une interprétation donnée.

## Où va l'enregistrement

Au lancement, le choix de l'interface détermine ce que le musicien peut fournir. Flow Music propose la modification par section et par stem. Les développeurs peuvent envoyer des enregistrements instrumentaux via l'API Gemini, tandis que le téléversement de pistes vocales y est prévu ultérieurement. Les abonnés Ultra éligibles peuvent générer de la musique dans l'application Gemini, mais son aperçu initial ne comprend pas la modification. La fiche du modèle décrit également des restrictions régionales concernant le téléversement de voix humaines.

Google indique intégrer un filigrane SynthID dans l'audio généré comme dans l'audio modifié. Un chanteur qui conserve la mélodie et demande seulement un autre arrangement d'accompagnement peut donc repartir avec un morceau marqué. Cette marque signale l'intervention du système de Google. Écouter le refrain final de *Cool Right Down* relève d'un autre exercice. Pour voir quelles décisions musicales ont précédé l'enregistrement, l'auditeur peut revenir à ce petit schéma, retrouver le refrain dans le minutage et lire les indications écrites pour celui-ci.

## Références

- Google (2026). *Lyria 3 Pro: Create longer tracks in more Google products*. https://blog.google/innovation-and-ai/technology/ai/lyria-3-pro/
- Google DeepMind (2026). *Lyria 4 model card*. https://deepmind.google/models/model-cards/lyria-4/
- The Lyria Team (2026). *Lyria 4: Evolving music generation into co-production*. https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/
