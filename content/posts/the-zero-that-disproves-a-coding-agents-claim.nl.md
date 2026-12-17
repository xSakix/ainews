+++
title = "De nul die een bewering van een programmeeragent weerlegt"
slug = "de-nul-die-een-bewering-van-een-programmeeragent-weerlegt"
description = "Het programma formal vraagt een programmeeragent precies te formuleren wat zijn code moet doen. Twee kleine voorbeelden laten zien hoe een beoordelaar een onjuiste bewering kan onderscheiden van een mislukte poging om een juiste bewering te bewijzen."
tags = ["agents", "tools", "projects"]
date = 2026-12-17T04:13:35+01:00
draft = false
+++

Het antwoord in het voorbeeld van het project is nul. Een programmeeragent krijgt een functie die een natuurlijk getal verdubbelt, met de bewering dat de uitkomst altijd oneven is. Het programma geeft de invoer terug die de bewering weerlegt. Twee keer nul is nul. Bij deling door twee is de rest ook nul, terwijl de voorgestelde eigenschap een rest van één vereist.

Een ontwikkelaar kan dit geschil beslechten zonder ook maar één regel van de redenering van de agent te lezen. De invoer, de berekening en de verwachte uitkomst passen op één scherm. Een tweede voorbeeld uit hetzelfde project lijkt er op het eerste gezicht sterk op. Opnieuw meldt het programma een probleem met een bewijs. Ditmaal zou het een vergissing zijn om de bewering aan te passen.

## Als de bewering standhoudt na een mislukte bewijspoging

Het open-sourceproject heet formal. Een programmeeragent kan er een functie en het gewenste gedrag van die functie mee beschrijven in Lean, een taal waarin een computer wiskundige bewijzen kan controleren. Het tweede voorbeeld draait om een ring waarin een index die voorbij het einde komt weer vooraan begint. Als de ring een positieve grootte heeft, moet de zo berekende index altijd minstens nul en kleiner dan de grootte van de ring zijn. Een implementatie die de grootte zelf teruggeeft, zou één positie voorbij het laatste element kunnen wijzen.

Bij de eerste bewijspoging krijgt de automatische rekenprocedure van Lean de opdracht om beide grenzen in één keer te bewijzen. In het antwoord dat het project heeft vastgelegd, gaat het op de vierde regel mis. Er is een wezenlijk verschil met het voorbeeld van de verdubbeling. De rekenprocedure beschrijft voorwaarden waaronder een negatieve rest mogelijk zou zijn. Ze heeft geen concrete index en positieve ringgrootte gevonden die zo’n rest opleveren.

Bij de volgende bewijspoging blijft de bewering woordelijk gelijk. Het bewijs steunt op twee stellingen uit de bibliotheek van Lean over deze specifieke restbewerking. De ene stelling toont aan dat de uitkomst minstens nul is als de deler positief is. De andere toont aan dat de uitkomst kleiner is dan de deler. Samen geven ze precies de twee grenzen die het programma nodig heeft. In het vastgelegde resultaat staat nu dat het bereik van de index is geverifieerd.

## Wie het bewijs levert

Voor formal zelf is geen taalmodel of API-sleutel nodig. De agent die aan de software werkt, kiest een eigenschap en schrijft een wiskundige versie van de functie uit. Vervolgens kan formal waarden zoeken die de eigenschap weerleggen, bewijsprocedures uitproberen of in een bibliotheek naar bruikbare stellingen zoeken. Eén concreet invoergeval waarin het misgaat, kan de agent een lange, vruchteloze poging besparen om een onjuiste uitspraak te bewijzen.

Voor het zoeken naar een tegenvoorbeeld gebruikt formal Plausible, een raamwerk om eigenschappen te testen in Lean. De documentatie van Plausible geeft een eenvoudig voorbeeld. De bewering luidt dat twee arrays van dezelfde lengte gelijk zijn. Plausible geeft twee arrays terug met elk één element. In de ene staat een nul en in de andere een één. De lengte is gelijk, de inhoud verschilt en iedereen kan de fout vaststellen zonder te weten hoe de voorbeelden tot stand kwamen. Levert een zoekactie geen dergelijk paar op, dan is er meer werk nodig om te bewijzen dat de uitspraak altijd geldt.

Als het een agent lukt een bewijs te leveren, krijgt de beoordelaar via formal een ander soort onderbouwing te zien. Lean controleert het bewijs. Een tweede Lean-proces leest de specificatie afzonderlijk in en controleert de declaraties zonder de code van de opsteller van het bewijs uit te voeren. Vervolgens laat formal het geëxporteerde resultaat controleren door con-ron, een onafhankelijk in Rust geschreven verificatiekernel. Als de controle alleen in een ander Lean-proces werd herhaald, zouden beide controles nog steeds van dezelfde implementatie van de kernel afhangen.

## Wat de beoordelaar zelf nog moet nagaan

Het controleprogramma kan al die stappen correct uitvoeren terwijl er toch iets belangrijks ontbreekt in de specificatie. Neem de voorwaarde dat de grootte van de ring positief is. Dankzij die voorwaarde zijn beide stellingen uit de bibliotheek van toepassing. Tegelijk valt een lege ring buiten de bewering. Als de aanroepende code een grootte van nul kan doorgeven, moet de beoordelaar nog steeds nagaan wat het programma dan in de praktijk doet.

Bij de vertaling naar wiskunde kan een grensgeval anders uitpakken. Lean kent waarden toe aan de uitkomst en de rest bij deling door nul. Bij het aftrekken van natuurlijke getallen gaat de uitkomst niet onder nul. In de oorspronkelijke programmeertaal kan dezelfde bewerking een uitzondering opleveren of een negatieve uitkomst geven. Voor sommige verschillen waarschuwt formal, onder meer als een controle ontbreekt op een deler die nul kan zijn. Het programma kan ook opzettelijk een wiskundige functie veranderen en opnieuw zoeken naar invoer waarbij het misgaat. Als de eigenschap ook geldt voor een versie die zich anders gedraagt, heeft de auteur mogelijk te weinig vastgelegd.

Bij de twee oorspronkelijke voorbeelden blijft er op het scherm verschillend bewijsmateriaal achter. Bij de ring kan de beoordelaar de aanname lezen dat de grootte positief is, plus de twee stellingen die de grenzen aantonen. Bij de verdubbeling kan de beoordelaar de vinger leggen op die ene waarde die de zaak beslist. Hoeveel werk er ook in een nieuw bewijs gaat zitten, twee keer nul wordt nooit oneven.

## Referenties

- Lean community. *Plausible: a property testing framework for Lean 4*. https://github.com/leanprover-community/plausible
- Lean Language Reference. *Elaboration and Compilation*. https://lean-lang.org/doc/reference/latest/Elaboration-and-Compilation/
- Yamafaktory. *formal: Lean 4 specs for any code*. https://github.com/yamafaktory/formal
