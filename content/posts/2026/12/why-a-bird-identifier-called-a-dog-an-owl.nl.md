+++
title = "Waarom een vogelherkenner een hond een uil noemde"
slug = "waarom-een-vogelherkenner-een-hond-een-uil-noemde"
description = "Het kleine model van WingDex versloeg zijn leraar nipt op vogelfoto’s. Twaalf foto’s van honden legden een andere beslissing bloot, en de ontwikkelaar documenteerde welke fouten hij bereid was te aanvaarden."
tags = ["research", "projects"]
date = 2026-12-20T03:57:43+01:00
draft = false
+++

Een scherpere foto had moeten helpen. De eerste opname was onscherp en WingDex had de hond geïdentificeerd als een Amerikaanse kerkuil, met een weergegeven score van 82 procent. Op een duidelijkere foto recht van voren van dezelfde hond zakte de score naar 34 procent. De uil behield de eerste plaats. Het bleef het enige dier dat de app aan de tester toonde.

De twee foto’s staan in een bugrapport uit september over de vogelherkenningsapp van John Lian. In december publiceerde Lian het verhaal over het bouwen van het classificatiemodel dat op het toestel zelf draait. Zijn kleine model versloeg een veel grotere leraar nipt in zijn vergelijking op de NABirds-collectie van Cornell. Het bugrapport legt een fout vast die de test van Cornell geen reden had om op te sporen. Iedereen die de collectie samenstelde, had de eerste beslissing al voor de computer genomen: op de foto stond een vogel.

## Wat de vogeltest vraagt

Cornell omschrijft NABirds als een verzameling van ongeveer 48.000 geannoteerde veldfoto’s. Een soort kan meer dan één visuele categorie hebben. Mannetjes, vrouwtjes en jonge dieren van dezelfde soort kunnen voldoende van elkaar verschillen om afzonderlijke annotaties te rechtvaardigen. Dat is een moeilijke en nuttige test. Een systeem dat daarin slaagt, heeft geleerd betekenisvolle verschillen te herkennen tussen dieren die een gelegenheidsfotograaf mogelijk zelfs moeilijk uit elkaar kan houden.

Lian maakte de taak op een specifieke manier moeilijker. Hoewel zijn evaluatie 401 Noord-Amerikaanse soorten omvatte, liet hij beide modellen kiezen uit 11.167 namen op een wereldwijde lijst. Het beperken van de keuzelijst tot de Noord-Amerikaanse soorten uit de test zou de modellen informatie hebben gegeven waarover de app bij normaal gebruik niet beschikt. Op die grotere lijst zette WingCLIP-0.3 in 86,8 procent van de gevallen de juiste vogel op de eerste plaats. BioCLIP-2 scoorde 86,3 procent. Geen van beide resultaten meet de oorspronkelijke betaalde API die Lian wilde vervangen.

Een keuzelijst langer maken is één manier om een vraag moeilijker te maken. Iemand de hele lijst laten afwijzen is een andere. Voeg tienduizend vogelnamen toe en de twee foto’s van de hond hebben nog steeds precies hetzelfde probleem. Er zal altijd een hoogst gerangschikte vogel zijn. Een rangschikking vertelt de applicatie welk label het dichtst in de buurt kwam. Ze kan degene die de telefoon vasthoudt op zichzelf niet vertellen of ook maar een van de labels bij de foto past.

## Een kleiner model voor een beperktere taak

De leraar, BioCLIP-2, representeert veel vormen van leven. Lian had een leerling nodig die op een telefoon kon draaien en één deel van dat werk goed deed. Kennisdistillatie geeft een kleiner model voorbeelden van wat een groter model voortbrengt. Eerder onderzoek naar deze methode wees uit dat een groot verschil in modelgrootte de overdracht moeilijk kan maken. De onderzoekers testten een tussenmodel, een assistent die groot genoeg was om van de leraar te leren en klein genoeg voor een nog kleinere leerling om te imiteren.

Ook WingDex gebruikte een tussenliggende leerling en gaf die naast de antwoorden van de leraar nog iets mee: gelabelde vogelfoto’s. De uiteindelijke leerling bevatte 38,7 miljoen parameters tegenover 304 miljoen voor de leraar. De cijfermatige vergelijking klinkt als een oordeel over welk model beter is, tot men bedenkt wat er uit het examen is verdwenen. Een natuurliefhebber die hulp zoekt bij het determineren van een vis of een plant kan weinig afleiden uit de voorsprong van een half punt van een vogelspecialist.

Nog een andere keuze is van belang voor wie de score wil duiden. Fotografen maken vaak meerdere opnamen van dezelfde waarneming. Als de ene foto in de training belandt en de vrijwel identieke buurfoto in de validatie, kan een model goed lijken in het herkennen van een nieuw dier terwijl het eigenlijk een bekende afbeelding herkent. Lian hield volledige waarnemingen bij elkaar toen hij zijn iNaturalist-afbeeldingen opsplitste. Voor de gerapporteerde eindvergelijking gebruikte hij de afzonderlijk samengestelde foto’s van Cornell. Die maatregelen beschermen tegen een makkelijke versie van de vogelvraag. De hondenvraag laten ze open.

## Twaalf foto’s buiten de test

De tester probeerde twaalf hondenfoto’s uit op de bèta-app. Die wees er vier af en meldde bij acht foto’s vogels. Alle acht foute antwoorden waren uilen, verdeeld over vier soorten. Sommige scores waren laag genoeg om in de interface rood te worden gekleurd. De waarschuwing veranderde de kleur van het antwoord zonder te veranderen wat de gebruiker in de resultatenlijst zag. In het rapport werd gevraagd of één zwakke kandidaat überhaupt getoond zou moeten worden. Twaalf foto’s kunnen geen foutpercentage schatten over ieders fotobibliotheek, maar ze maken die productvraag concreet.

Lian beschrijft hoe hij een klein extra classificatiemodel trainde om invoer zonder vogel te herkennen. Dat maakt gebruik van beeldrepresentaties die de app al berekent. De overblijvende keuze is waar de drempelwaarde moet liggen. Een strengere regel kan meer hondenbezitters een verrassende identificatie besparen, maar ook een echte vogel weggooien die vanuit een ongunstige hoek is gefotografeerd. Die fouten kosten verschillende mensen verschillende dingen. Iemand die honderden waarnemingen doorneemt, corrigeert mogelijk liever een enkele hond dan de enige foto te verliezen van een soort die op die dag is gezien.

De ontwikkelaar antwoordde de tester op 13 september. Hij had het filter zo afgesteld dat ongeveer een vijfde van de foto’s zonder vogel wordt doorgelaten, terwijl minder dan een half procent van de echte vogelfoto’s wordt afgewezen. Hij verwachtte dat op dat moment niet aan te passen. De cijfers beschrijven zijn beoogde werkpunt, geen garantie voor elk hondenras. De melding is gesloten. Bijgevoegd zijn de twee versies van hetzelfde dier: onscherp, 82 procent; scherp, 34 procent; beide keren een Amerikaanse kerkuil.

## Bronnen

- https://github.com/jlian/wingdex/issues/387
- https://johnlian.net/posts/wingdex/
- https://dl.allaboutbirds.org/nabirds
- https://arxiv.org/abs/1902.03393
- https://github.com/inaturalist/inaturalist-open-data
