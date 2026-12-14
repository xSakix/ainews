+++
title = "Vier agents kenden alle feiten en hadden toch baat bij het bord"
slug = "vier-agents-kenden-alle-feiten-en-hadden-baat-bij-een-bord"
description = "Met een gedeeld bord beantwoordden vier exemplaren van hetzelfde model 29 van de 60 vragen goed. Bij onafhankelijk stemmen waren dat er 18. Door het bord af te schermen lieten de onderzoekers zien wat het de agents opleverde om te zien welke feiten hun teamgenoten uitkozen."
tags = ["agents", "research"]
date = 2026-12-12T04:10:43+01:00
draft = false
+++

Vier agents moesten een locatie voor een evacuatie kiezen. Elk had gegevens om af te wegen. Een van de agents gaf een feit over de landingsplaatsen door. Die waren vrijgemaakt. Bij die poging kozen ze alle vier het juiste antwoord. Dat is goed te begrijpen. Wie moet kiezen waar te landen, hoort graag van degene die weet hoe het met de landingsplaatsen staat.

Verderop in een verslag van Ben Burtenshaw en Kashif Rasul van 11 december staat een uitkomst die lastiger te verklaren is. In een afzonderlijk experiment gaven de onderzoekers alle vier de agents meteen alle aanwijzingen. Geen van de agents kon de andere nog iets vertellen wat ze niet al hadden gezien. Toch steeg het aantal vragen dat het team goed beantwoordde van 18 naar 29 van de 60 toen de agents aanwijzingen op een gedeeld bord mochten zetten.

## Wat komt er op het bord?

De onderzoekers gebruikten een 4-bitsversie van Qwen3-4B, klein genoeg om op een laptop te draaien. Elke agent was een afzonderlijk gesprek met hetzelfde model. Er waren geen specialisten die elk een andere training hadden gehad, er was geen beoordelaar met voorkennis van het antwoord en halverwege de opdracht kwamen er geen nieuwe documenten bij. Het programma dat het experiment uitvoerde, hield de juiste antwoorden voor zich en schudde de antwoordopties bij elke vraag voor alle teams op dezelfde manier.

HiddenBench draait om een probleem dat iedereen die weleens een vergadering heeft uitgezeten zal herkennen. De feiten die iedereen kent, kunnen een verkeerd antwoord aannemelijk maken. Gegevens waarover minder mensen beschikken, kunnen in een andere richting wijzen. In de ene opzet kreeg elke agent de gemeenschappelijke informatie en de aanwijzingen die bij zijn plek aan tafel hoorden. In de andere kreeg iedereen meteen alles. Met die tweede opzet valt te onderzoeken wat een bericht nog meer doet dan iemand iets nieuws vertellen.

Elk teamlid mocht van de onderzoekers maximaal vier tokens genereren om een aanwijzing te kiezen of te passen. Het programma zette de oorspronkelijke tekst op het bord, verwijderde dubbele vermeldingen en weigerde verwijzingen naar aanwijzingen die de afzender niet kon zien. Een agent kon dus de aandacht op een gegeven vestigen. De tekst aandikken, een lang betoog toevoegen of op het bord stellig een antwoord verkondigen kon niet.

Wat er van het tokenbudget overbleef, was bestemd voor de eigen redenering en de eindstemming. Dat doet ertoe omdat vier exemplaren van een model al snel vier keer zoveel middelen verbruiken als één exemplaar. Bij de zestig vragen die de onderzoekers voor de test apart hadden gehouden, mocht elke opstelling in totaal 64 of 128 tokens genereren. De teams van vier moesten dat aantal verdelen. De agent die alleen werkte, had het hele budget voor zichzelf.

## Het team dat wel kon schrijven maar niet kon lezen

De zuiverste vergelijking leverde een tweede versie van het bord op. Het programma nam de keuzes van de agents voor de te versturen aanwijzingen exact over. Het bracht die keuzes in mindering op hun tokenbudget en elke agent behield de eigen beoogde bijdrage. Vervolgens schermde het programma het ingevulde bord af voordat het om de definitieve antwoorden vroeg. De agents hadden de vergadering al betaald. Alleen konden ze nu niet meer zien wat de anderen hadden onderstreept.

Toen alle aanwijzingen vanaf het begin beschikbaar waren, zakte het team door die ingreep van 29 naar 17 goede antwoorden. Vier agents die onafhankelijk stemden, haalden er 18. Bij het ruimere budget kwam één agent met alle aanwijzingen en alle tokens op 24. Met het bord in zicht haalde het team bij beide budgetten 29. Dat maakt het voordeel in dit experiment vrij concreet. Een collega op een feit wijzen om het nog eens te lezen kon de uitslag van de stemming veranderen.

De uitkomsten van de onafhankelijke pogingen zijn ook anders te tellen. Een beoordelaar die de juiste antwoorden kent, kan de groep een punt geven zodra ook maar één lid het goed heeft, ongeacht wat de meerderheid kiest. Met die gulle telling kwam de groep die onafhankelijk met dezelfde informatie werkte op 21 punten. Het team met het bord loste nog altijd acht vragen meer op. Een procedure die enkel het juiste antwoord uit de vier bestaande pogingen koos, had nooit op 29 kunnen uitkomen.

Ook in de beter te begrijpen situatie waarin de informatie over de teamleden was verdeeld, was de uitkomst minder eenduidig dan het evacuatievoorbeeld doet vermoeden. Bij de ruimere limiet leverde het bord vijftien goede antwoorden op bij vragen die de onafhankelijke stemmers fout hadden. Maar het team met het bord had ook vijf vragen fout die de stemmers goed hadden. Per saldo zijn dat tien goede antwoorden extra. Voor een team dat een beoordelingsprocedure ontwerpt, is het zinvol ook die vijf missers vast te leggen. Een bericht dat de aandacht verlegt, kan die ook naar de verkeerde aanwijzing sturen.

## Wat een ontwikkelteam zou kunnen meten

De auteurs hebben de scripts en de vastgelegde resultaten vrijgegeven, inclusief de gekozen aanwijzingen en de uitgebrachte stemmen. Op hun M3 Max met 64 GB geheugen duurde het hele experiment na het downloaden van het model ongeveer veertig minuten. Een ontwikkelaar kan om te beginnen één vraag twee keer bekijken, met gedeelde en met verdeelde informatie, en de gewone stemming vergelijken met de antwoorden na ontvangst van de berichten. Als de antwoorden uiteenlopen, valt precies na te gaan wat de agents op dat moment mochten lezen.

De onderzoekers hielden de kosten van het genereren van tekst onder controle. Wat de wachttijd kost, blijft een open vraag. Onafhankelijke agents kunnen tegelijk werken. Bij een team dat een bord raadpleegt, moet iedereen eerst de berichten hebben gekozen voordat iemand ze kan lezen. Een dienst die binnen een vaste termijn moet antwoorden, zou ook die pauze moeten meetellen en de tijd die nodig is om het eindresultaat te kiezen. Met gelijke tokenbudgetten valt een beperktere vraag te beantwoorden op een manier die anderen makkelijker kunnen herhalen.

In het experiment gebruikten de onderzoekers één model, één reeks meerkeuzevragen en een bord waarop alleen verwijzingen mochten staan naar feiten die al in de opgave voorkwamen. Een softwareteam dat agents voorstellen, testresultaten en vrij geformuleerde bezwaren laat uitwisselen, zou daarmee een andere ingreep beproeven. Hier hielden de onderzoekers vijf vragen apart voor de ontwikkeling van de proef. De overige zestig volstonden voor een preciezere conclusie dan dat samenwerken over het geheel genomen loont. Bij sommige opgaven hoefden de agents alleen nog eens te kijken naar informatie die er al die tijd was.

## Referenties

- Burtenshaw, B. (2026). *Training swarms: scripts and recorded results*. https://huggingface.co/buckets/burtenshaw/training-swarms
- Burtenshaw, B., & Rasul, K. (2026). *When does it help to let a swarm talk?* https://huggingface.co/blog/training-swarms-part-2
- *HiddenBench: Assessing Collective Reasoning in Multi-Agent LLMs via Hidden Profile Tasks* (2025). https://arxiv.org/abs/2505.11556
