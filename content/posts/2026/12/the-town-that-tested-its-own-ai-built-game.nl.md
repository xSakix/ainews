+++
title = "De stad die haar eigen met AI gebouwde spel testte"
slug = "de-stad-die-haar-eigen-met-ai-gebouwde-spel-testte"
description = "Bartosz Kotrys maakte van Kudowa-Zdrój een speelbare kaart met een oude Echo Dot en programmeeragenten. Een geautomatiseerde speler kon een trap testen, maar van bewoners hoorde hij of ze de straat herkenden."
tags = ["agents", "projects", "tools"]
date = 2026-12-14T04:05:30+01:00
draft = false
+++

Bartosz Kotrys wilde mensen het centrum laten zien van Kudowa-Zdrój, het Poolse kuuroord waar hij vandaan komt. Zijn dochters hadden een bestemming in gedachten die meer van de kaart vergde. Konden ze naar het huis van hun grootouders lopen?

Voor een toeristische kaart hadden een paar bezienswaardigheden misschien volstaan. Voor de kinderen moest ook alles daartussen kloppen. Een straat moest ergens naartoe leiden. Een huis dat voor één familie belangrijk was, moest herkenbaar zijn. In een verslag van 10 december beschrijft Kotrys hoe hij in ongeveer drie weken vrije tijd een browserspel maakte dat uiteindelijk 144 vierkante kilometer besloeg, tot over de Tsjechische grens. Hij had nog nooit een spel of een 3D-model gemaakt.

## Een stad opgebouwd uit openbare gegevens

Op de interactieve voxelkaart van het centrum van Warschau van Piotr Migdał zag Kotrys hoe een stad in een browser kon worden weergegeven. Voor zijn eigen stad begon hij met wegen, gebouwen en parkpaden uit OpenStreetMap. Lidargegevens van het districtsbestuur leverden gedetailleerdere vormen op voor het Poolse deel. Aan weerszijden van de grens waren de gegevens afkomstig uit verschillende bronnen. Een deel van het programmeerwerk bestond er dus in die gegevens samen te voegen voordat iemand door de stad kon lopen. Blender exporteerde de modellen. Three.js laadde ze in naarmate spelers zich verplaatsten.

Op het scherm vermeldt het spel wie aan de kaart heeft bijgedragen. Naast OpenStreetMap staan er de Poolse en Tsjechische kartografische diensten en het hoogtemodel van Copernicus. Bezoekers kunnen in de interface een plek of een adres opzoeken. Bij het kuurpark hebben de wandelingen in de buurt elk een naam. Bezoekers kunnen kiezen voor de bloemenlaan en de fontein, op zoek gaan naar de muziektuin of op weg gaan naar het spinnenpaviljoen. Daarmee belooft de kaart heel concreet wat er aan het eind van een route te vinden is.

Kotrys beschrijft hoe hij op het scherm door de stad liep en onderweg om aanpassingen vroeg. Soms stond een gebouw op de juiste plek maar had het nog te weinig eigens. Dan vroeg hij het model om recentere foto’s te zoeken. In de vergelijking die hij publiceerde, kunnen lezers wisselen tussen bezienswaardigheden zoals de drinkhal en de Schedelkapel. Als voorbeeld voor de volgende aanpassing diende vaak een plek die de opdrachtgever al kende.

## De luidspreker gaf het werk door aan een andere computer

Met de oude Echo Dot kon Kotrys om een wijziging vragen zonder een lange beschrijving te hoeven typen. Op de luidspreker zelf draaiden het spel en het programmeermodel geen van beide. Een speciaal ontwikkelde Alexa-skill maakte verbinding met een Mac Studio bij hem thuis. OpenClaw voerde het gesprek, legde beslissingen vast in Markdown-bestanden en liet de uitvoering over aan Codex. Een ander onderdeel genereerde lokaal het gesproken antwoord. Aan het lampje op de Echo zag Kotrys of de assistent luisterde of bezig was.

Door die taakverdeling verliep het project in twee heel verschillende tempo’s. Kotrys kon in een gesprek naar de voortgang vragen terwijl een programmeersessie doorliep. Een verzoek om een gebouw aan te passen kon een model, een nieuwe spelversie en een opname ter beoordeling opleveren. Die opnamen kwamen vooral van pas als degene die om een wijziging had gevraagd niet meer aanwezig was om toe te kijken.

Kotrys beschrijft een sessie waarin het model zeven uur en 51 minuten lang 26 gebouwen aanpaste nadat hij een voorbeeld had aangeleverd voor straten die te veel op elkaar leken. De volgende ochtend lagen er zeven opnamen klaar. De tijdsduur omvat ook de aanroepen van tools en de wachttijd. Het is de tijd tussen twee instructies. Daaruit valt niet af te leiden hoeveel uur een spelontwikkelaar voor dezelfde wijzigingen nodig zou hebben gehad en evenmin of elk gebouw erop vooruit was gegaan.

## Twee manieren om een spel te testen

Een geautomatiseerde speler kon controleren of een voetganger vastliep, of een personage op een natuurlijke manier een trap opliep en of de textuur van een weg op de juiste plek verscheen. Kotrys zegt dat hij de agent in Chrome honderden keren van locatie zag wisselen om de beschikbare vervoerswijzen uit te proberen. Op een zaterdagavond begon een test bij de drinkhal met acht reisgenoten en een hond. Zonder zijn hulp ging de test vier uur en 40 minuten door.

Toen Kotrys het spel in lokale groepen deelde, leverden de inwoners een ander soort test. Hij schat dat in de eerste week zo’n 1.000 mensen speelden. Kinderen reden naar school. Volwassenen zochten hun huis op. Een route kon prima begaanbaar zijn en toch iemand teleurstellen die wist wat erlangs hoorde te staan. Omgekeerd kon een gewone woonstraat voor een speler belangrijker zijn dan de meest gedetailleerd uitgewerkte bezienswaardigheid.

Beide manieren van spelen zijn terug te zien in de openbare interface. Er zijn bedieningselementen voor een parapente en een zweefvliegtuig, verschillende soorten fietsen, een autoradio en een plaatselijk toeristenwagentje. Bezoekers kunnen ook uitstappen en verder lopen. Een toerist die een voorgestelde route volgt en een inwoner die een familieadres zoekt, kunnen op hetzelfde scherm beginnen en toch vrijwel geheel verschillende delen van het spel gebruiken.

## Wat het abonnement dekte

Kotrys betaalde net geen 100 dollar voor een maand Codex Pro. Zijn geëxporteerde gebruiksgegevens van 19 november tot 3 december vermeldden 370 gesprekken en 7,54 miljard tokens. Daarvan waren 7,41 miljard inputtokens uit de cache. Wie die allemaal als nieuw gegenereerde spelinhoud telt, krijgt een vertekend beeld van het werk. Een groot deel van het volume kwam van context die de modellen opnieuw te zien kregen.

Tegen de standaardtarieven van de API voor korte contexten schatte hij de kosten van het geregistreerde gebruik op 2.791 dollar. Dat bedrag berekende hij ter vergelijking voor een deel van het project. Het staat los van wat hij daadwerkelijk voor het abonnement betaalde. Hij meldt ook dat zijn gebruikslimiet meermaals werd teruggezet en dat hij door een meetfout korting kreeg op tokens. De factuur van het abonnement biedt weinig grond om een andere ontwikkelaar hetzelfde project voor dezelfde prijs te beloven. OpenAI levert Codex en maakte ook het model dat dit artikel schreef.

Voor één deelnemer was er een beter ijkpunt voor het spel dan die twee bedragen. In Kudowa-Zdrój kunnen bezoekers een rondrit maken in een elektrisch wagentje dat een Melex heet. Volgens Kotrys zag de echte chauffeur zijn bericht, opende hij het spel en maakte hij een rondrit met zichzelf.

## Referenties

- Kotrys, B. (2026). *I turned my hometown into a 144 km² open world by talking to an old Echo Dot*. https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/
- Kotrys, B. *Kudowa-Zdrój · Odkrywaj miasto*. https://kudowa-zdroj.kotrys.dev/?lang=en
- Migdał, P. *Warsaw in voxels: an interactive 3D map of the city centre*. https://p.migdal.pl/warsaw-vibe-voxel/
