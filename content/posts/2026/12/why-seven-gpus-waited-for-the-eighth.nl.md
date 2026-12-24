+++
title = "Waarom zeven GPU's op de achtste wachtten"
slug = "waarom-zeven-gpus-op-de-achtste-wachtten"
description = "Ingenieurs die vLLM op AMD-hardware draaiden, herschreven bijna de code die gegevens tussen GPU's uitwisselt. Door de bytes te tellen gingen ze de vertraging ergens anders zoeken."
tags = ["hardware", "tools"]
date = 2026-12-22T04:09:17+01:00
draft = false
+++

In de eerste traces (tijdmetingen van de uitvoering) van een server met acht GPU's hadden de ingenieurs alle reden om hetzelfde blok op het scherm te omcirkelen. De bewerking die de resultaten van de acht apparaten samenvoegde, nam ongeveer de helft in beslag van een stap waarin binnenkomende tekst werd verwerkt. Eén deelnemer bracht ongeveer twee keer zoveel tijd in die bewerking door als een andere. Het team stond op het punt die bewerking te herschrijven toen iemand het goedkopere experiment deed. Ze rekenden uit hoeveel gegevens de hardware daadwerkelijk moest verplaatsen.

Die bewerking, all-reduce genoemd, is een verzamelpunt in een gedistribueerde berekening. Elk apparaat heeft een deel van een resultaat berekend. Ze hebben allemaal de gecombineerde waarde nodig voordat ze verder kunnen. Een profiler kan vastleggen wanneer elk apparaat dat deel van het programma binnengaat en weer verlaat. Daarmee kan hij de waarheid vertellen over de verstreken tijd, zelfs wanneer de meest voor de hand liggende verklaring voor die tijd niet klopt. Het apparaat dat als eerste klaar is met zijn eigen werk, brengt mogelijk juist de langste tijd in de bewerking door omdat het snel was.

## Wat konden de verbindingen aan?

Voor een batch van 4.096 inputtokens schatte het team het dataverkeer voor een uitwisseling in twee rondes op ongeveer 39 megabyte. Dat gaf de communicatiehypothese ruime speling. De schatting ging uit van een bredere representatie dan de gekwantiseerde representatie in de trace. In een schone test op hetzelfde systeem haalde de uitwisseling een constante doorvoer tussen 150 en 240 gigabyte per seconde. Wie uitgaat van het laagste getal en 39 megabyte daardoor deelt, komt voor het verplaatsen van de bytes uit op ongeveer een kwart milliseconde.

Wat de ingenieurs moesten verklaren, was een verschil van 7,81 milliseconde in aankomsttijden. Het starten van een collectieve bewerking kost ook tijd, en een schatting op basis van een schone test kan de duur onder belasting niet op de microseconde nauwkeurig vaststellen. Toch was het verschil zelfs bij de lagere overdrachtssnelheid ongeveer een factor dertig. Het herschrijven van de overdrachtscode kon hooguit een fractie van het kleinere getal afhalen, maar bood geen verklaring voor het grotere getal. De volgende meting moest daarom ook in beeld brengen wat er gebeurde voordat de apparaten bij de uitwisseling aankwamen.

Het team voerde tweemaal hetzelfde servercommando uit. De GPU-rekentijd per iteratie kwam tot op 0,7 procent overeen. Toch verwerkte de server in de ene run 53,3 verzoeken per seconde en in de andere slechts 42,9. In de tragere run stonden alle acht apparaten soms 130 tot 160 milliseconde stil. Een trage verbinding tussen twee drukke GPU's was één soort technisch probleem geweest. Acht nietsdoende GPU's waarbij de CPU verantwoordelijk was voor het aanleveren van hun volgende taken, vroegen om een andere test.

## Wanneer de CPU elke stap zelf moet starten

Sommige invoervormen volgden een reeks bewerkingen die al was vastgelegd in een HIP-graaf. Daardoor kan de runtime die hele reeks in één keer indienen. Andere vormen vielen buiten de graaf. Daarvoor moest de CPU een langere reeks afzonderlijke bewerkingen indienen. Concurrerende taken op de host konden die reeks onderbreken. De vertraging dook vervolgens op onder de naam van de eerstvolgende bewerking waarvoor elke deelnemer aanwezig moest zijn.

Op een host zonder de concurrerende belasting bedroeg het langste gat van die aard 2,7 milliseconde. De ingenieurs pasten voor sommige bewerkingen ook de gebruikte GPU-kernels aan. Het verschil in aankomsttijd in de voorbeelditeratie daalde van 7,81 milliseconde naar 0,017. Het verruimen van de graafvastlegging bracht de resterende variatie verder terug, al veranderde dat in die meting nauwelijks iets aan de cumulatieve tijd van de traagste deelnemer. Elke vergelijking beantwoordde een andere vraag. Wie de besparingen bij elkaar zou optellen, zou een deel van dezelfde tijd dubbel tellen.

Pas toen beschikten de ingenieurs over een voldoende stabiele trace om te zien waaraan de GPU zelf tijd besteedde. Het kostbare werk zat in het vermenigvuldigen van matrices voor de experts in gpt-oss-120b. Bij het verwerken van een lange invoer komen veel tokens samen. Bij het genereren van het volgende token blijven er soms minder rijen werk tegelijk over. Een indeling die zich terugverdient bij een grote vermenigvuldiging, kan bij een kleinere zoveel padding (opvulling) opleggen dat die er juist trager van wordt.

## De prijs van werken met acht apparaten

De wijzigingen in de implementatie zijn op twee plekken terug te zien. De AITER-bibliotheek van AMD kreeg afgestemde configuraties voor de matrixbewerkingen. In vLLM hangt de keuze voor de indeling van de schaalwaarden nu af van het aantal apparaten waarover het model wordt verdeeld. In 23 van de 28 geteste configuraties met vier of acht apparaten won de eenvoudigere strided-indeling. De uitgebreidere indeling bleef nuttig wanneer de berekening minder fijnmazig werd opgesplitst. Door die beslissing op één plek te houden, bleven ook de code die de gewichten laadt en de code die die gewichten gebruikt op één lijn.

Een gepubliceerde referentiemeting omvatte 32 configuraties voor dit model en deze hardware. Vergeleken met die overeenkomstige runs verhoogde de volledige reeks wijzigingen de doorvoer met een geometrisch gemiddelde van 63 procent bij een werklast met gelijke invoer- en uitvoerlengtes, en met 48 procent bij een veel langere invoer. Die vergelijking laat zien wat er met verzoeken door het hele systeem heen gebeurde. Ze kan geen deel van de verbetering aan een afzonderlijke wijziging toeschrijven, laat staan dezelfde winst beloven voor een ander model.

Een laatste vergelijking was vooral relevant voor degene die de machine moet betalen. Bij 256 gelijktijdige verzoeken met de langere invoer verwerkte één instantie met acht GPU's 1,28 keer zoveel verkeer als één instantie met vier GPU's. Daar waren twee keer zoveel GPU's voor nodig. Gedeeld door het aantal geïnstalleerde kaarten leverde elke GPU in de grotere instantie 64 procent van de doorvoer van een GPU in de kleinere instantie. De acht kaarten die in de eerste trace aan elkaar vast leken te zitten, konden klanten dus ook bedienen als twee groepen van vier.

## Referenties

- AMD Team (2026). *When the Trace Blamed All-Reduce*. https://vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce
- ROCm contributors (2026). *Tuned configuration and dispatch for MoE matrix multiplication*. https://github.com/ROCm/aiter/pull/3428
- vLLM contributors (2026). *Hybrid CDNA4 swizzle gate for A8W4 MoE*. https://github.com/vllm-project/vllm/pull/44804
