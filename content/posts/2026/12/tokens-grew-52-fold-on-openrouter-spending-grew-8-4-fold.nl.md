+++
title = "Tokens op OpenRouter groeiden met een factor 52, uitgaven met 8,4"
slug = "tokens-op-openrouter-groeiden-met-factor-52-uitgaven-8-4"
description = "Een jaar aan gebruiksgegevens van OpenRouter laat zien dat het aantal betaalde tokens met een factor 52 groeide, de prijs per token met 84 procent daalde en de uitgaven met een factor 8,4 toenamen. Caching en een verschuiving naar modellen met open gewichten verklaren het grootste deel van de daling, en de uitgaven lagen dit najaar zes weken stil."
tags = ["business", "agents"]
date = 2026-12-09T03:12:06+01:00
draft = false
+++

De refactoringtaak begon iets voor middernacht en was klaar toen de ontwikkelaar wakker werd. Bij haar koffie leest ze het logboek door. De agent had 112 beurten nodig en stuurde bij elke beurt de volledige werkcontext opnieuw naar het model: de instructies, de geopende bestanden en de uitvoer van elk commando tot dan toe. Dat kwam neer op ongeveer 86.000 tokens per beurt, bijna tien miljoen tokens voor de hele nacht, in ruil voor een paar honderd gewijzigde regels. Negen op de tien inputtokens kwamen uit de cache van de aanbieder. Op de kostenregel onderaan staat 1,45 dollar.

*De scènes aan het begin en het einde van dit artikel zijn illustraties; de personen erin zijn verzonnen.*

Haar nachtelijke sessie is een klein voorbeeld van het patroon uit *State of AI, 2026*, een rapport van OpenRouter. OpenRouter is een dienst waarmee ontwikkelaars en bedrijven via één API modellen van tientallen labs kunnen aanroepen, en het rapport bestrijkt 3,13 biljard tokens en 209 miljard verzoeken die er tussen december 2025 en november 2026 doorheen gingen. De kerncijfers bestaan uit drie getallen. Van de eerste week van januari tot de laatste volledige week van november groeide het aantal betaalde tokens met een factor 52, daalde de gemiddelde prijs per token met 84 procent en namen de totale betaalde uitgaven met een factor 8,4 toe. Een miljoen betaalde tokens kostte 0,88 dollar in januari en 0,14 dollar in de laatste week van november.

Het rapport kent beperkingen die de auteurs zelf benoemen. Het beschrijft de eigen klanten van OpenRouter, een prijsgevoelige groep met veel ontwikkelaars, en “OpenRouter is niet de hele markt.” De totalen tellen alleen betaald gebruik mee; gratis modellen en verkeer met eigen API-sleutels (bring-your-own-key) blijven buiten beschouwing. De pagina vermeldt geen publicatiedatum. Bovendien verkoopt OpenRouter zelf de routering die het beschrijft, waardoor de verklaringen voor de cijfers de lezing van het bedrijf zijn.

## Wat geldt als een agent

Het rapport deelt elke API-sleutel in op basis van gedrag met een classificatiemodel dat zeven signalen meeweegt, waaronder het aandeel toolaanroepen, de tijd tussen verzoeken en het aantal beurten. Een sleutel met een score van 0,5 of hoger op 1 geldt als agentisch, en een sleutel onder 0,25 als menselijk. De labels beschrijven hoe een sleutel zich gedraagt, merken de auteurs op, en bij een agentische sleutel kan een mens nauwlettend meekijken.

Volgens die maatstaf haalden agents mensen in tijdens de week van 2 februari, en in november verstuurden agentische sleutels 79 procent van alle tokens, tegenover 19 procent in december 2025. Ze deden dat met 21 procent van de verzoeken en 54 procent van de uitgaven. In oktober telde een agentisch gesprek gemiddeld 112 beurten tegenover 6 voor een menselijke sleutel, en bevatte een gemiddeld agentisch verzoek 86.200 tokens tegenover ongeveer 3.500, een verschil van ruwweg een factor 24. Inputtokens maakten 99 procent uit van het agentische gebruik.

## Waar de 84 procent vandaan kwam

De voor de hand liggende verklaring is dat labs hun prijzen hebben verlaagd. Het rapport toetst die verklaring met een opsplitsing die elke factor zijn aandeel in de daling van de gemiddelde prijs toekent. Promptcaching is goed voor 33 procentpunt, doordat het aandeel van de betaalde input dat uit de cache kwam steeg van 28 procent naar 85 procent. Verkeer dat verschoof naar modellen met open gewichten (open-weight models) verklaart 28 procentpunt. Een verkeersmix met meer input per eenheid output is goed voor 16 procentpunt. Nieuwere modellen die tegen lagere prijzen werden gelanceerd, nemen 3 procentpunt voor hun rekening.

Caching telt zwaar omdat de prijsverschillen groot zijn. Volgens de gepubliceerde tarieven rekent Anthropic voor Opus 5.5 een tarief van 4 dollar per miljoen inputtokens en 20 dollar per miljoen outputtokens, maar slechts 0,20 dollar om tokens terug te lezen uit de cache. Over heel OpenRouter kost een gemiddelde inputtoken buiten de cache volgens het rapport bijna 8 keer zoveel als een token uit de cache, en een outputtoken 28 keer zoveel. Een agent die zijn context honderd keer opnieuw leest, is een klant voor de goedkope variant. Bij agentische sleutels steeg het aandeel inputtokens dat uit de cache werd gelezen van 55 procent begin december 2025 naar 91 procent in november, en de mediaan onder aanbieders van modellen met open gewichten kwam eveneens op 91 procent uit. Volgens de auteurs hadden klanten honderden miljoenen dollar aan extra kosten moeten betalen als caching op het oude niveau was gebleven.

Goedkopere releases waren er wel degelijk. Haiku 5.5 kwam 85 procent onder de prijs van Haiku 4.5 op de markt, en zeven van de elf modelfamilies kregen een opvolger met een lagere catalogusprijs. Andere werden duurder: Kimi K3.1 Pro werd 175 procent boven de prijs van Kimi K2 gelanceerd. Over al het verkeer gezien brachten de goedkopere opvolgers het gemiddelde nauwelijks omlaag, concludeert het rapport. De besparing kwam vooral voort uit de manier waarop mensen de modellen gebruikten.

## Goedkoop volume, duur werk

Modellen met open gewichten verwerkten 73 procent van de tokens in de week van 9 november en 78 procent twee weken later, tegenover 31 procent een jaar eerder. Gesloten modellen streken nog altijd bijna driekwart van het geld op. Bij software-implementatie, de grootste taak naar uitgaven, nam het open-weight model DeepSeek V4.1 Flash 1017 een aandeel van 33 procent van de tokens voor zijn rekening, terwijl Opus 5.5 goed was voor 3,5 procent van de tokens en 27 procent van de uitgaven. Het rapport schat het prijsverschil tussen die twee op ongeveer een factor 30: 0,02 dollar tegenover 0,59 dollar per miljoen tokens tegen gemiddelde tarieven. Anthropic is onderwerp van meerdere van deze vergelijkingen en bouwde ook het AI-systeem dat dit artikel schreef, iets wat de lezer moet meewegen. De modellen van het bedrijf worden hier gemeten door een derde partij, en de bovenstaande cijfers zijn van die derde partij.

Prijs deelt de markt niet scherp op. Kimi K3 van Moonshot AI, een model met open gewichten, kostte in oktober gemiddeld 0,66 dollar per miljoen tokens — meer dan GPT-6.1 Sol van OpenAI op 0,53 dollar — en was goed voor 70 procent van de tokens van het lab. De auteurs noemen de aanname dat open gewichten gelijkstaan aan goedkoop “steeds minder van toepassing”.

## De weken waarin de uitgaven stilvielen

Tot oktober leek het jaar volgens het rapport een schoolvoorbeeld van de Jevons-paradox, waarbij dalende prijzen het totale verbruik doen stijgen. De wekelijkse betaalde uitgaven bereikten in de week van 5 oktober 8,2 keer het niveau van januari en bleven daarna zes weken vlak. Op 16 november stonden ze op 7,6 keer, terwijl het aantal betaalde tokens klom van 31 naar 44 keer het niveau van januari. Pas in de laatste week van november gingen de uitgaven voorbij de piek van oktober. Op maandbasis groeiden de uitgaven met enkele procenten, terwijl het aantal tokens met 33 procent toenam.

De auteurs geven twee verklaringen: ontwikkelaars en bedrijven gingen gedisciplineerder met budgetten om, of zeer goedkope agentische modellen vingen tijdelijk vraag op die anders naar duurdere modellen was gegaan. Ze wijzen ook op twee eerdere pauzes — ongeveer zeven weken eind 2024 en ongeveer zes weken in oktober en november 2025 — waarna de uitgaven telkens binnen vier maanden ruwweg verviervoudigden. De paradox, schrijven ze, “zegt niet over welke termijn”.

De gegevens op accountniveau wijzen in dezelfde richting. Van de 2.734 zakelijke accounts die in juni minstens 100 dollar uitgaven en tot en met november bleven betalen, verstuurde 57 procent in november meer tokens per dag, en 31 procent van die groep gaf daarvoor evenveel of minder uit. Onder start-ups verstuurde 52 procent meer tokens, en een derde van de groeiers gaf evenveel of minder uit.

## Wat afnemers zeggen over de rekening

Twee rapporten uit de afgelopen week schetsen de kant van de afnemers. Een onderzoek van IBM en Oxford Economics, gebaseerd op een enquête onder 1.000 topbestuurders bij organisaties met minstens 500 miljoen dollar aan omzet of budget, laat zien dat bedrijven voor 2027 rekenen op 49 procent hogere uitgaven aan tokens. In dezelfde enquête geeft 57 procent van de organisaties aan het tokengebruik niet te monitoren of wel bij te houden zonder formele bestedingslimieten, en heeft 3 procent een topbestuurder die verantwoordelijk is voor de kosten en waarde van tokens. IBM verkoopt adviesdiensten op dit gebied. Op de Discover-conferentie van HPE vertelde Cheri Williams, hoofd van Private Cloud en Flex Solutions, aan The Register dat haar divisie het tokenbudget voor het eerste kwartaal al binnen de eerste maand had overschreden.

De eigen klanten van OpenRouter stellen wel degelijk limieten in, maar raken die zelden. Van de 247.000 vangrails legt 43 procent een bestedingsplafond op. In oktober bleef 95 procent van de sleutels met zo'n plafond onder 80 procent ervan, en 2 procent bereikte de grens. De auteurs zien de plafonds als noodremmen voor het ergste geval, niet als beperkingen voor normaal werk.

De ontwikkelaar stelt die ochtend haar eigen limiet in. Ze zet de maandgrens op tien keer de rekening van de vorige maand, een bedrag dat ze niet verwacht terug te zien, en keert terug naar het logboek, waar op de cacheregel voor die nacht 91 procent staat.

## Referenties

- Alexis, A. (2026). *AI token spending to rise 49% in 2027: IBM*. CFO Dive. https://www.cfodive.com/news/ai-token-spending-rise-49percent-2027-ibm/876607/
- Anthropic (2026). *Claude pricing*. https://claude.com/pricing
- Kunert, P. (2026). *HPE Hybrid Cloud biz burns through quarterly AI budget in a month*. The Register. https://www.theregister.com/ai-and-ml/2026/12/04/hpe-hybrid-cloud-biz-burns-through-quarterly-ai-budget-in-a-month/5314206
- OpenRouter (2026). *State of AI, 2026*. https://openrouter.ai/state-of-ai/2026
