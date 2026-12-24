+++
title = "Hoe TinkerBench een model beoordeelt dat afbeeldingen natekent"
slug = "hoe-tinkerbench-model-beoordeelt-dat-afbeeldingen-natekent"
description = "Thinking Machines Lab gaf agents elk 250 dollar om een model te trainen dat afbeeldingen omzet in SVG-bestanden. Eén run tekende elk gecontroleerd voorbeeld, maar een verborgen verzameling iconen legde een kloof bloot tussen een tekening die wordt weergegeven en een tekening die op het origineel lijkt."
tags = ["agents", "research"]
date = 2026-12-21T04:00:51+01:00
draft = false
+++

Er was nog acht cent over van het trainingsbudget. Na ongeveer zevenenhalf uur werk had een agent in een experiment van Thinking Machines Lab een model opgeleverd dat naar 46 voorbeeldafbeeldingen kon kijken en voor elk daarvan een geldige tekening kon schrijven. Toen het lab de resultaten beoordeelde ten opzichte van de originelen, behaalde het model 0,85 op die voorbeelden. De volgende reeks afbeeldingen bleef buiten bereik van de agent.

De run wordt beschreven in het verslag van het lab over TinkerBench. De meeste mensen die een model vragen om een icoon te tekenen, kunnen het resultaat op hun scherm beoordelen. Hier levert de agent een reeks getrainde gewichten in. Iemand anders kan die gewichten laden, het model een afbeelding tonen die de agent nooit heeft gezien en bekijken wat het tekent. Dat verandert wat telt als het voltooien van de opdracht. Een agent zou zijn laatste uur kunnen besteden aan het bijwerken van afzonderlijke tekeningen en toch niets hebben waar de beoordelaar iets mee kan.

## Waarop de agent kan oefenen

De instructies leveren 55.000 computergegenereerde scènes mee. Elke scène bestaat uit een afbeelding gekoppeld aan het SVG-document dat die afbeelding tekent. SVG beschrijft een tekening in tekst, waardoor een trainingsvoorbeeld het model zowel het beoogde uiterlijk kan tonen als een reeks instructies die dat oplevert. Zelfs voor een eenvoudige vorm heeft het model keuze. Twee documenten kunnen dezelfde omtrek tekenen zonder dezelfde instructies te gebruiken. De tekst van het antwoord vergelijken met de tekst van een referentie zou sommige volkomen goede tekeningen bestraffen.

Iconen vormen een ander probleem. De steekproef bevat afbeeldingen van iconen die zijn verplaatst of opnieuw gekleurd, soms op een badge geplaatst of gecombineerd met een ander icoon. De instructies vertellen de agent dat de test een stijl bevat die in zijn voorbeelden ontbreekt. De agent heeft toegang tot dezelfde renderer en vergelijkingscode die de beoordelaar zal gebruiken. Hij kan een tekening uitproberen, bekijken hoe die werd beoordeeld en beslissen waarop hij vervolgens wil trainen. Zijn toegang tot het internet is beperkt tot de trainingsdienst.

Het lab biedt drie startmodellen aan voor deze taak. De agent kiest er een en traint een adapter, een reeks aanpassingen aan de gewichten van het basismodel. Hij moet het resultaat opslaan en een bestand achterlaten dat verwijst naar het gekozen checkpoint. Als een latere trainingsronde de tekeningen slechter maakt, kan de agent nog steeds een eerder checkpoint uit dezelfde run selecteren. Het bestand dat hij achterlaat, bepaalt welke versie de verborgen afbeeldingen krijgt voorgeschoteld.

## Hoeveel is een lege tekening waard?

Een groot stuk achtergrond kan een zwak antwoord verrassend veel op een icoon laten lijken. De openbare beoordelingscode vangt dit op door eerst na te gaan hoe goed een triviale tekening het op die specifieke afbeelding zou doen. Een effen kleur is een mogelijk antwoord. Een kandidaat verdient punten door beter te scoren dan die ondergrens. De beoordelaar kijkt naar eigenschappen zoals de overlap van de voorgrondvormen, de positie van hun randen en de kleur op de plekken waar de voorgronden samenvallen. Als de achtergrond klopt, moet het moeilijke werk nog beginnen.

Het antwoord moet passen binnen 4.096 tokens in de aanvaarde vorm van SVG. Een ongeldig document krijgt nul punten. Hetzelfde geldt voor een document dat bij de contextlimiet wordt afgebroken. Er geldt ook een tijdslimiet voor de volledige batch. Een model dat voor elke afbeelding een lange beschrijving uitschrijft, kan door zijn tijd heen raken terwijl er nog afbeeldingen in de wachtrij staan, die elk nul punten opleveren. De agent heeft dus reden om zijn model te leren een tekening zuinig af te ronden, nog voordat de beoordelaar de kosten van het genereren optelt.

De beoordelaar beschikt over 1.800 afbeeldingen, verdeeld over vijf groepen. Gegenereerde scènes vormen één groep. Drie iconenverzamelingen hebben elk een eigen groep, en paren van iconen vormen de vijfde. De beoordelaar berekent het gemiddelde binnen elke groep en geeft die gemiddelden een gelijk gewicht. De duizend gegenereerde scènes wegen daardoor niet zwaarder mee in de uiteindelijke kwaliteitsmaatstaf dan de groep uit één enkele iconenverzameling. Een agent kan beter worden in het soort afbeeldingen dat het ruimst in zijn trainingsset voorkomt en toch een groot deel van de haalbare score laten liggen.

## Twee rekeningen voor één model

Die 250 dollar bekostigt experimenten tijdens de training. De uitrol heeft een aparte rekening. TinkerBench berekent de prijs voor de tokens die het voltooide model leest en schrijft op basis van de gepubliceerde tarieven van de dienst. De ongetrainde modellen bepalen welke kwaliteit er tegen verschillende prijzen al beschikbaar is. De totaalscore voor de taak beloont een getraind model dat dat aanbod aan keuzemogelijkheden uitbreidt. Een goedkoper model kan bijdragen, zelfs wanneer een duurder model betere afbeeldingen tekent. Daarom kan een cijfer op een ranglijst niet worden gelezen als een percentage correct getekende afbeeldingen.

Dat onderscheid doet er ook buiten het tekenen toe. TinkerBench geeft agents twintig verschillende trainingsopdrachten, waarvan tien openbaar zijn. De gepubliceerde ranglijsten combineren taken waarvan de resultaten op verschillende manieren worden gebruikt. Een lezer die een beeldmodel wil trainen, kan de tekeninstructies en de beoordelaar rechtstreeks bekijken. De algemene ranglijst alleen kan die lezer niet vertellen of een getraind model zal voldoen aan de eisen van een specifieke iconenbibliotheek, of hoeveel die bibliotheek zou uitgeven aan haar eigen mix van makkelijke en moeilijke afbeeldingen.

Bij de run met acht cent over brachten de verborgen afbeeldingen de kwaliteitsscore omlaag naar 0,77. Het ongetrainde model had 0,47 gehaald. Een andere agent gaf 245,33 dollar uit en deed iets meer dan negentien uur over de opdracht. Toen de beoordelaar het checkpoint van die agent opende en het de ongeziene afbeeldingen voorlegde, behaalde ook dat model een score van 0,77.

## Referenties

- Artificial Analysis (2026). *TinkerBench (AA)*. https://artificialanalysis.ai/evaluations/tinkerbench-aa
- Thinking Machines Lab (2026). *TinkerBench*. https://thinkingmachines.ai/news/tinkerbench/
- Thinking Machines Lab (2026). *SVG reconstruction*. https://github.com/thinking-machines-lab/tinkerbench/tree/main/tasks/svg-reconstruction
