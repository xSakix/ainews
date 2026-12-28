+++
title = "Welk model haalt de tweede week?"
slug = "welk-model-haalt-de-tweede-week"
description = "Jeremy Cai hield bij welke nieuwe modellen na hun lancering zijn programmeerwerk bleven doen. Zijn logboeken laten ook zien wat er gebeurde met afgeronde wijzigingen toen zijn AI-output verdubbelde."
tags = ["tools", "models", "essays"]
date = 2026-12-28T04:06:13+01:00
draft = false
+++

Op 12 november produceerde één model 87 procent van de AI-output in de logboeken van Jeremy Cai. Een dag later bedroeg het aandeel 9 procent. Opus 5.5 zou de dagen daarna nog wat terrein terugwinnen. Het zou nooit meer het grootste deel van zijn werk doen. Op een weekgrafiek oogt die overdracht behoorlijk geleidelijk.

Cai had genoeg gegevens van zijn programmeertools om die overdracht van dag tot dag te reconstrueren. Hij kon zien welk model elk deel van de tekst had geproduceerd die zijn tools vastlegden. Daarnaast kon hij nagaan welke wijzigingen daadwerkelijk in zijn projecten belandden. Beide overzichten vertellen een verschillend verhaal over een ontwikkelaar die graag de nieuwste release uitprobeert.

Hij begon met 18 grote modellen die tussen eind april en eind november uitkwamen. Vrijwel elke maker kon op zijn aandacht rekenen. Van de 18 probeerde hij er 17 binnen drie dagen uit. Een ontwikkelaar die een nieuwkomer het grootste deel van een werkdag geeft, heeft mogelijk een betere tool gevonden. Het kan ook zijn dat hij de dag besteedt aan het ontdekken van wat het model kan. Op basis van de eerste paar sessies kan zelfs degene die het werk doet die twee verklaringen moeilijk uit elkaar houden.

## Terugkomen

Het onderscheid werd zichtbaar in de tweede week. Vier modellen deden in hun tweede week minstens de helft van het werk van Cai, gemeten naar hun aandeel in de outputtokens. Alle vier hadden in week vier nog steeds meer dan de helft. Geen enkel ander model haalde dat. Een lagere drempel maakte die groep maar iets groter. Slechts vijf modellen deden in hun vierde week nog minstens een vijfde van zijn werk.

Voor Cai bestond er een eenvoudig verschil tussen die twee beslissingen. Iets nieuws uitproberen ging bijna automatisch. Terugkomen betekende er opnieuw voor kiezen boven een tool die al werkte. Over de 18 modellen heen bedroeg de correlatie tussen het aandeel in de eerste en de vierde week 0,45. Met de tweede week als uitgangspunt steeg die naar 0,90. Hij ontdekte dat patroon nadat hij de gegevens had bekeken. Een kleine steekproef van één enthousiaste gebruiker biedt geen garantie dat het zijn volgende keuze voorspelt, laat staan die van een andere ontwikkelaar.

Sommige overstappen verdwijnen helemaal uit beeld zodra de aanbieder als eenheid van analyse wordt genomen. Neon deed 18 procent van zijn werk in de tweede week en 42 procent in de vierde. Daarvoor moest het Hydrogen verdringen, dat zes dagen eerder was verschenen. Beide modellen kwamen van Google. Voor een ontwikkelaar was dat een overstap naar een andere tool. Voor wie klanten per bedrijf telt, bleef dezelfde persoon gewoon terugkomen.

Een veel groter onderzoek illustreert het verschil tussen überhaupt terugkomen en een model het grootste deel van het werk geven. Malika Aubakirova en collega’s analyseerden meer dan 100 biljoen tokens aan gebruik via OpenRouter. Sommige vroege groepen gebruikers van Gemini 2.5 Pro en Claude 4 Sonnet waren opvallend trouw. Ongeveer vier op de tien gebruikten die modellen vijf maanden later nog steeds. Iemand die één keer terugkwam, kon al meetellen voor retentie, zelfs als bijna elke taak elders werd uitgevoerd. De maatstaf van Cai zou het verlies van dat werk wel registreren.

## Wat er meeveranderde met het model

In acht van de tien weken waarin het belangrijkste model van Cai wisselde, veranderde ook zijn voornaamste programmeerapplicatie. Hydrogen en Neon gebruikte hij bijna volledig via Antigravity. Het grootste deel van zijn output met Opus 5.5 liep via Claude Code. De applicatie bepaalt welke agents, standaardinstellingen en limieten een ontwikkelaar tegenkomt. De logboeken laten zien welke combinatie hij koos. Ze kunnen niet aangeven welk deel van zijn voorkeur aan het onderliggende model toebehoorde.

Het ontwikkelaarsonderzoek van Stack Overflow uit 2026 geeft reden om dat onderscheid serieus te nemen. Programmeerassistenten en agents waren de meest gemelde toepassing van AI, vóór algemene chatbots. Voor een ontwikkelaar die uren in een programmeerapplicatie doorbrengt, raakt overstappen de omgeving waarin een taak wordt opgedragen en gecontroleerd. Cai omschrijft de kosten ervan als opnieuw moeten leren waar een model geneigd is de kantjes ervan af te lopen en hoeveel uitleg een taak nodig heeft.

Met één vergelijking kon hij een overstap volgen tot voorbij het moment waarop het model klaar was met schrijven. Hij telde de vijf weken vóór zijn overstap naar Gemini 4 en de vijf weken erna. Het aantal outputtokens steeg met 102 procent. Het aantal commits daalde met 12 procent. Het aantal pull requests dat hij samenvoegde, ging van 567 naar 569.

Die totalen bewijzen niet dat de modellen even productief waren. Twee samengevoegde wijzigingen kunnen voor heel verschillende hoeveelheden werk staan. In de ene week voegde Cai 413 verzoeken samen en in een andere week twee. Het werk zelf kan moeilijker zijn geworden en de tools tellen tokens mogelijk anders. Wat hem verbaasde, was dat hij de toename in activiteit wel had gezien, zonder op te merken hoe weinig het aantal geaccepteerde wijzigingen was bewogen.

Zijn vroege logboeken vertonen ook lacunes. Mei en juni leverden samen minder vastgelegde activiteit op dan zijn drukste dag in november. Enkele eerdere sessies in Claude Code en cloudsessies ontbreken. Het weglaten van GPT-5.5, waarvan het aandeel daardoor mogelijk is overschat, verzwakt de correlatie licht. De tweede week blijft de vierde nog altijd veel nauwer volgen dan de eerste week.

Aan het einde van zijn inventarisatie had Cai opnieuw een veelbelovend nieuw model in handen. Opus 5.6 had in zijn eerste vijf dagen al 70 procent van zijn output geproduceerd. Enkele weken eerder had DeepSeek V4.1 Flash in de eerste week 61 procent gehaald. In week drie was hij ermee gestopt. De logboeken voor Opus waren nog niet toe aan het deel van het verhaal dat die twee van elkaar onderscheidde.

## Referenties

- Aubakirova, M., Atallah, A., Clark, C., Summerville, J., & Midha, A. (2026). *State of AI: An Empirical 100 Trillion Token Study with OpenRouter*. https://arxiv.org/abs/2601.10088
- Cai, J. (2026). *New Model Decay*. https://jeremycai.com/writing/new-model-decay
- Stack Overflow (2026). *Developer Survey: AI*. https://survey.stackoverflow.co/2026/ai
