+++
title = "De zeven seconden vóór 108 tokens per seconde"
slug = "de-zeven-seconden-voor-108-tokens-per-seconde"
description = "Een ontwikkelaar draaide het 95B-model van Mistral op één RTX 3090. De benchmarkgegevens laten zien waarom het wachten op het eerste woord een ander verhaal vertelt dan de snelheid van de volgende 128 tokens."
tags = ["models", "projects"]
date = 2026-12-19T04:05:13+01:00
draft = false
+++

In de test die de voorpagina van Hacker News haalde, moest de computer eerst een tekstpassage lezen voordat hij een woord kon schrijven. Iemand had de passage herhaald tot die 4.096 tokens vulde. De machine was een Windows-desktop met een enkele RTX 3090. De bouwer, die publiceert onder de naam V3sr, meldde 107,92 tokens per seconde voor het antwoord. De tijd die nodig was om de vraag te lezen, viel buiten de meting.

Die uitsluiting is gedocumenteerd in de benchmarktabel van het project. Dat geldt ook voor een tweede cijfer, verderop op dezelfde pagina. De snelste generatie-opstelling in de eerste versie las invoer met 576 tokens per seconde. Wie de passage deelt door die snelheid, ziet dat de machine iets meer dan zeven seconden bezig is met lezen. Het genereren van 128 tokens op de geadverteerde snelheid zou daarna ongeveer 1,2 seconden duren. Die berekeningen illustreren de twee soorten wachttijd; het gaat niet om een onafhankelijk geklokte meting van begin tot eind.

## Waar de andere gewichten staan

Mistral 5 Nano telt 95 miljard parameters. De versie die voor een groot deel van de tests is gebruikt, neemt 49,72 GiB in beslag. De grafische kaart beschikt over 24 GB geheugen. Een lezer die naar die cijfers kijkt, kan zich terecht afvragen of de bouwer een tweede grafische kaart uit de hardwarelijst heeft weggelaten. Het onderdeel dat het experiment mogelijk maakt, zit aan de andere kant van de aansluiting: 64 GB gewoon systeemgeheugen, waarvan ongeveer 44,6 GiB de expertgewichten van het model bevat.

Een mixture-of-expertsmodel kiest tijdens het verwerken van een token welke experts het inzet. De volledige verzameling moet ergens beschikbaar zijn. Alleen de gekozen deelverzameling hoeft aan een bepaalde berekening deel te nemen. Het project houdt een cache op de GPU en laat de rest in het systeemgeheugen staan, waar die kan worden opgehaald. Daarmee verschuift de vraag van het totale grafische geheugen naar een directere kwestie: staan de juiste gewichten op de kaart op het moment dat de berekening eraan toe is?

De router weet welke experts hij heeft gekozen nog voordat een ander deel van de berekening is afgerond. De patch benut dat tussenmoment om alvast een overdracht via PCIe te starten. In de vergelijking van de ontwikkelaar bleef het trefpercentage van de cache aan beide kanten op 85,24 procent. Met prefetch ingeschakeld steeg de generatiesnelheid van 62,95 naar 69,64 tokens per seconde. Die verbetering is juist informatief omdat de cache niet nauwkeuriger werd. De machine werkte een groter deel van de wachttijd weg terwijl hij met iets anders bezig was.

## Drie snelheden voor drie gebruikers

Het hoofdcijfer is de mediaan van drie korte generaties. Het project meldt daarnaast 158,34 tokens per seconde bij een warme codebewerking en 209,08 bij acht gelijktijdige verzoeken. Dat zijn antwoorden op drie verschillende vragen. Een programmeur die bekende code bewerkt, kan profiteren van herhaalde reeksen en een warme cache. Wie acht mensen tegelijk bedient, wil weten hoeveel werk de machine in totaal kan verzetten. Het laatste cijfer telt de uitvoer van alle acht gebruikers bij elkaar op voordat het door de verstreken tijd wordt gedeeld.

Zelfs op dezelfde desktop verandert een ander document de uitkomst. Bij een contextlengte van 32.000 tokens verhoogde de nieuwere patch de generatiesnelheid van 67,63 naar 79,33 tokens per seconde. De grootste winst zat echter in het lezen: de verwerking van prompts verliep over de geteste lengtes 3,6 tot 4,2 keer zo snel. Een ontwikkelaar die een lang bestand plakt om een kort antwoord te vragen, zal die verbetering mogelijk sterker merken dan tien tokens per seconde extra zodra het antwoord over het scherm begint te lopen.

Aan sommige binnenwegen hangt een prijskaartje. Een draft (voorstelmechanisme) kan meerdere tokens voorstellen die het doelmodel vervolgens controleert. Wanneer het een voorstel afwijst, moet het programma de toestand herstellen die bij het geaccepteerde voorvoegsel hoorde. Het project draait die toestand ter plekke terug. De logboeken bevatten ook wijzigingen die niet loonden: één draftconfiguratie bij 32K verlaagde de acceptatiegraad van 69,48 procent naar 58,55 procent. Een voorstel dat het doelmodel daarna verwerpt, heeft toch tijd gekost om op te stellen en te controleren.

## Wat de uitvoercontroles aantonen

Een snel model dat ongemerkt een antwoord verandert, vormt een lastiger verslaggevingsprobleem dan een traag model. De ontwikkelaar testte hoe nauwkeurig de kansverdeling voor het volgende token van het model een referentie volgde op 32 fragmenten van WikiText-2, elk 512 tokens lang. De gemelde gemiddelde afwijking bedroeg 0,00211 voor Q8_0 en 0,00475 voor Q6_K. Die cijfers beschrijven de overeenkomst op één specifieke tekstverzameling. Geen van beide waarden vertelt een lezer hoe goed het model een lastig programma zal bewerken of instructies zal opvolgen in een lang gesprek.

Het project legt ook vast wat het niet heeft gecontroleerd. Bij elf van de twaalf configuraties in één matrix ontbreken opgeslagen uitvoerhashes. Alle twaalf vonden een vooraf bepaalde tekenreeks terug die halverwege een context was geplaatst. Het ene fragment dat in het overzicht bewaard is gebleven, bevat extra tekst. Het terugvinden van een speld in een hooiberg laat zien dat die bereikbaar was. Het vergelijken van volledige uitvoer zou de andere vraag beantwoorden of een optimalisatie ook al het overige intact heeft gelaten.

Voor wie de meting wil herhalen, is het openbare notebook een uitnodiging met een voorbehoud. Het is gericht op een RTX PRO 6000 Blackwell met 96 GB geheugen. De benchmark werd uitgevoerd op de 3090 met een specifieke revisie van llama.cpp en een afzonderlijke patch. Een run in het notebook kan de software demonstreren, maar een veel grotere kaart verandert precies de geheugenbeperking die het resultaat op de desktop interessant maakte. Terug op de oorspronkelijke machine biedt de benchmarktabel nog altijd twee plekken om naar te kijken: de regel voor hoe snel het antwoord verscheen en de regel voor hoe lang het duurde om de passage te lezen.

## Bronnen

- https://github.com/V3sr/chonk.cpp
- https://github.com/V3sr/chonk.cpp/blob/main/docs/receipts/rtx3090_arm_e_100tps_finisher_receipt.json
- https://github.com/ggml-org/llama.cpp/pull/35028
