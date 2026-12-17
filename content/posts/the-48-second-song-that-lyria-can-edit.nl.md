+++
title = "Het nummer van 48 seconden dat Lyria kan bewerken"
slug = "het-nummer-van-48-seconden-dat-lyria-kan-bewerken"
description = "Met Lyria 4 van Google kan een muzikant na het beluisteren van een opname één onderdeel aanpassen. Het plan dat het model voor een kort nummer maakt, laat zien hoe het bepaalt wat er moet blijven."
tags = ["models", "tools"]
date = 2026-12-16T04:28:09+01:00
draft = false
+++

Het plan voor *Cool Right Down* schrijft 92 tellen per minuut voor. In de 48 seconden die Google voor het nummer heeft uitgetrokken, is plaats voor een couplet, een aanloop naar het refrein en het refrein zelf. Elk onderdeel heeft een eigen plek op de tijdlijn, een zangtekst en een reeks muzikale aanwijzingen. Google publiceerde het plan op 15 december bij de introductie van Lyria 4. Een muzikant kan het arrangement lezen voordat er ook maar één noot klinkt.

Vooral bij de tweede opname doet die volgorde ertoe. Iemand die het nummer beluistert, vindt de melodie misschien mooi maar hoort er liever een ander instrument bij. Bij een nieuwe beschrijving van het hele nummer zou het model moeten raden welke delen van de eerste uitvoering het behouden waard waren. Door de aanwijzing een plek te geven in een bestaand arrangement kan de muzikant veel gerichter om een wijziging vragen.

## Twee manieren om aan te geven wat er moet veranderen

Google beschrijft twee soorten bewerkingen. Bij de eerste kiest de muzikant een tijdsinterval. Wie ontevreden is over een stuk tekst, kan de passage selecteren en voor dat deel om nieuwe woorden vragen. Bij de tweede kiest de muzikant een instrumentale laag, doorgaans een *stem* genoemd. Zo’n laag kan door verschillende delen van het nummer heen lopen. De muzikant kan een andere begeleiding vragen met behoud van de zanglijn en het resultaat vervolgens uit Flow Music exporteren naar een digitaal audiowerkstation.

Bij een bestaande opname brengt Lyria volgens Google eerst de onderdelen, instrumenten, overgangen, tekst en het tempo in kaart. Bij een nieuwe compositie legt het die gegevens vast voordat het de klank genereert. Volgens de modelkaart is het onderliggende audiosysteem een diffusiemodel dat werkt met gecomprimeerde weergaven van het verloop van geluid in de tijd. Dankzij het plan kan de muzikant naar het couplet of de drums verwijzen zonder die weergaven te hoeven beschrijven.

## Wat de luisteraar hoorde

In maart kon Lyria 3 Pro al een nummer van maximaal drie minuten genereren. Lyria 4 accepteert verzoeken voor een speelduur van ongeveer 45 seconden tot vijf minuten, met standaard een maximum van drie minuten. Voor een volledig arrangement is die hogere bovengrens van belang. Bij het voorbeeld van 48 seconden weegt zwaarder dat de muzikant een paar seconden uit het nummer opnieuw onder handen kan nemen.

Google vergeleek het nieuwe model in luistertests met Lyria 3.5. De beoordelaars gaven over het geheel genomen de voorkeur aan de nieuwe versies en waardeerden de helderheid en de samenhang tussen de partijen hoger. Ook hoorden ze minder uitspraakfouten. Die oordelen gaan over de muziek die eruit komt. Ze vertellen een producent niet hoe vaak een specifieke uitvoering bij een gevraagde bewerking exact behouden blijft.

## Waar de opname terechtkomt

Bij de introductie bepaalt de keuze van de interface wat een muzikant kan aanleveren. In Flow Music zijn zowel passages als afzonderlijke partijen te bewerken. Ontwikkelaars kunnen via de Gemini API instrumentale opnamen insturen. De mogelijkheid om zang te uploaden volgt daar later. Ultra-abonnees die ervoor in aanmerking komen, kunnen in de Gemini-app muziek genereren, maar in de eerste preview nog niets bewerken. De modelkaart vermeldt ook regionale beperkingen op het uploaden van menselijke stemmen.

Google zegt zowel gegenereerde als bewerkte audio van een SynthID-watermerk te voorzien. Een zanger die de melodie behoudt en alleen om een ander arrangement voor de begeleiding vraagt, kan dus een nummer met een watermerk meekrijgen. Het merk geeft aan dat het systeem van Google eraan te pas is gekomen. Luisteren naar het laatste refrein van *Cool Right Down* is een andere ervaring. Wie wil weten welke muzikale keuzes aan de opname voorafgingen, kan terug naar dat kleine schema, het refrein op de tijdlijn opzoeken en de bijbehorende aanwijzingen lezen.

## Referenties

- Google (2026). *Lyria 3 Pro: Create longer tracks in more Google products*. https://blog.google/innovation-and-ai/technology/ai/lyria-3-pro/
- Google DeepMind (2026). *Lyria 4 model card*. https://deepmind.google/models/model-cards/lyria-4/
- The Lyria Team (2026). *Lyria 4: Evolving music generation into co-production*. https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/
