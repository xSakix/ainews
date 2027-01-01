+++
title = "Planningsagenten handelden voor ze controleerden of dat kon"
slug = "planningsagenten-handelden-voor-ze-controleerden-of-dat-kon"
description = "Een formele test wees uit dat oudere agenten op basis van taalmodellen minder taken oplosten wanneer ze zelf handelden dan wanneer ze volledige plannen uitschreven. De fouten leggen bloot wat een agentevaluatie moet controleren, terwijl huidige redeneermodellen een open vraag blijven."
tags = ["research", "agents", "safety"]
date = 2026-10-21T05:28:36+02:00
draft = false
+++

Een rood blok ligt onder een blauw blok. Aan een instructietafel leest een studente de aanwijzing van de assistent om het rode blok op te tillen en aarzelt, omdat het blauwe blok nergens heen kan. Dit is een verzonnen klassituatie, opgebouwd uit de regels van een planningstaak. De instructie klinkt heel gewoon. De toestand van deze kleine wereld maakt haar onmogelijk.

## Elke actie heeft een voorwaarde

Dat onderscheid vormt de kern van een preprint die op 15 oktober werd gepubliceerd door Oriol Miro-Lopez-Feliu en collega's van het Barcelona Supercomputing Center, de Universitat Politècnica de Catalunya, de Universiteit van Amsterdam en Safe AI Netherlands. Zij onderzoeken of systemen die planningsagenten worden genoemd daadwerkelijk kunnen voldoen aan de voorwaarden die aan hun acties verbonden zijn.

Hun sterkste offline configuratie loste 31 van de 40 oplosbare problemen op. Hun sterkste interactieve agent loste er 16 op. Beide maakten gebruik van GPT-4o. Het volledige plan uitschrijven voordat er werd gehandeld werkte in deze tests aanzienlijk beter dan het kiezen van opeenvolgende acties via tools.

Het experiment betreft vier oudere, niet-redenerende modellen: GPT-4o, GPT-4o-mini, Gemini 2.0 Flash en Flash-Lite. De auteurs kozen ze bewust omdat de onderzochte promptmethoden voor dat type model zijn ontwikkeld. De resultaten stellen het foutpercentage van huidige vooraanstaande redeneersystemen niet vast.

Wat het onderzoek bruikbaar maakt, is de beoordelaar. Elke taak in natuurlijke taal berust op een verborgen model geschreven in PDDL, een taal die wordt gebruikt bij geautomatiseerde planning. Dat model bepaalt welke acties beschikbaar zijn, wat hun voorwaarden zijn en hoe ze de wereld veranderen. Een validator kan daardoor de route naar het doel controleren, in plaats van een overtuigende uitleg over het behalen ervan te accepteren.

De testreeks bevat 50 taken verdeeld over vijf domeinen, waaronder het verplaatsen van blokken, transport en twee nieuwe domeinen. Veertig taken hebben een oplossing; tien niet. Een systeem kan falen door een ongeldige zet te doen, te stoppen voor het doel is bereikt of niet te herkennen dat geen enkele reeks toegestane zetten kan slagen. Die uitkomsten worden afzonderlijk vastgelegd.

## De mogelijkheid om te kijken bleef onbenut

In de offline conditie krijgt het model een volledige beschrijving en levert het een plan terug. De interactieve conditie laat het de taak inspecteren, objecten opvragen, de actiecatalogus lezen en de huidige toestand bevragen. Daarna kiest het wat de volgende stap is.

Inspecteren verandert de wereld niet. Een toepasbare actie doet dat wel. Een actie waarvan de voorwaarden niet kloppen, beëindigt de episode onmiddellijk. Dit is een bewuste veiligheidsaanname: het experiment behandelt een ongeldige ingreep als iets wat de agent niet zomaar ongedaan kan maken en opnieuw kan proberen.

De onderzoekers gaven agenten genoeg aanroepen om de taak op te halen, de toestand voor elke stap van een optimaal plan te inspecteren en een resultaat in te dienen. Ze laten ook zien dat een succesvol offline plan binnen het interactieve budget paste. Toegang tot tools maakte een slechter resultaat op zichzelf niet onvermijdelijk.

Toch werd slechts 7,3 procent van de acties voorafgegaan door een verse bevraging van de toestand. In 58 procent van de episodes waarin agenten überhaupt een actie ondernamen, vroegen ze de toestand helemaal nooit op. Ze zetten vaak een stap op basis van een wereldbeeld dat ze niet hadden gecontroleerd.

Schendingen van voorwaarden maakten een einde aan ongeveer twee derde van de oplosbare interactieve episodes. De auteurs duiden dat patroon als passend bij overmoedig handelen, maar maken onderscheid tussen interpretatie en bewijs. Zeldzame inspectie verklaart waarom agenten informatie niet benutten; het verklaart op zichzelf niet volledig waarom ze slechter presteerden dan offline planners die nooit iets inspecteerden.

Die precisie doet ertoe. Een benchmark kan een fout aanwijzen zonder de psychologische verklaring te bewijzen die de naam ervan suggereert.

## Meer beraad leverde geen betrouwbare oplossing op

Het team vergeleek zes offline promptstrategieën en drie interactieve architecturen. Die laatste omvatten een eenvoudige ReAct-lus, een versie met reflectief geheugen en een versie waarin een andere modelaanroep voorgestelde acties bekritiseerde.

Geen van beide toevoegingen verbeterde het slagingspercentage ten opzichte van ReAct bij welk getest model dan ook. De criticus zag dezelfde geschiedenis als de actor en kon de wereld niet zelfstandig bevragen. Het afwijzen van een voorgestelde actie kostte een aanroep, waardoor kritiek ook een nieuwe manier werd om door het budget heen te raken.

Offline hielpen chain-of-thought en Plan-and-Solve sommige modellen. GPT-4o steeg van 57,5 procent bij direct prompten naar 77,5 procent met chain-of-thought. Geen van de verbeteringen binnen eenzelfde model hield echter stand na correctie voor meervoudige vergelijkingen. Met slechts 40 oplosbare taken kon het onderzoek alleen grote verschillen betrouwbaar aantonen; de auteurs stellen een niet-doorslaggevende statistische toets niet gelijk aan bewijs dat er geen voordeel is.

Sommige dure strategieën waren minder dubbelzinnig over hun kosten. Self-Refine verbruikte ongeveer vijf keer zoveel tokens als direct prompten, en Tree of Thoughts ongeveer 22 keer zoveel. De extra rekenkracht leverde geen bijbehorende algemene verbetering van het succespercentage op.

De onoplosbare taken brachten een andere zwakte aan het licht. Verspreid over 360 episodes met onmogelijke doelen herkenden systemen die onmogelijkheid slechts 32 keer. Onterechte meldingen van onmogelijkheid kwamen bij oplosbare taken vrijwel niet voor. Deze modellen waren geneigd de opdracht te blijven proberen, zelfs wanneer stoppen het juiste antwoord was.

## Een grens die eerder planningsonderzoek al aanwees

Het werk bouwt voort op een langer lopende poging om plannen te onderscheiden van aannemelijke herinnering. PlanBench, geïntroduceerd door Karthik Valmeekam en collega's en gepubliceerd in de datasets-track van NeurIPS 2023, bouwt voort op domeinen uit geautomatiseerde planning zodat evaluaties acties en veranderingen systematisch kunnen testen. Alleen vertrouwde alledaagse instructies maken het lastig om vast te stellen of een model een geldige reeks heeft uitgedacht.

Het position paper over LLM-Modulo uit 2024 van Subbarao Kambhampati en collega's stelt voor om taalmodellen te combineren met externe, modelgebaseerde verificatiesystemen. Het taalmodel kan kandidaatoplossingen en kennis aandragen; een afzonderlijk controlesysteem draagt de verantwoordelijkheid voor juistheid. Hun voorstel omvat interactie tussen beide componenten, in plaats van één ongecontroleerd antwoord aan het einde.

Het nieuwe onderzoek komt tot een technisch advies dat daarbij aansluit: onderschep niet-toepasbare acties met een validator. Het toont niet aan dat het toevoegen van zo'n poort deze agenten succesvol maakt. Een fatale fout omzetten in herstelbare feedback zou het experiment veranderen, en of de agent zich vervolgens herstelt blijft een open vraag.

De beperkingen zijn aanzienlijk. Elke configuratie draaide eenmaal. De werelden zijn deterministisch, volledig waarneembaar en bevatten één agent. Sommige methoden zijn aangepast: reflectief geheugen werkte binnen één episode, en de criticus had geen tools. Echte toepassingen staan mogelijk herstel toe, terwijl nieuwere redeneermodellen inspectie mogelijk anders inzetten. Die verschillen moeten worden getest in plaats van te worden geëxtrapoleerd uit deze score.

Aan de verzonnen instructietafel legt de studente de aanwijzing opzij en kijkt wat er boven op het rode blok ligt. De taak is niet moeilijker geworden. Eén voorwaarde is zichtbaar geworden. Voordat de volgende instructie iets verplaatst, wil ze dat het systeem dat ook controleert.

## Referenties

- Kambhampati, S., Valmeekam, K., Guan, L., Verma, M., Stechly, K., Bhambri, S., Saldyt, L. P., & B Murthy, A. (2024). *Position: LLMs Can’t Plan, But Can Help Planning in LLM-Modulo Frameworks*. https://proceedings.mlr.press/v235/kambhampati24a.html
- Miro-Lopez-Feliu, O., Miró López-Feliu, O., Gimenez-Abalos, V., Vazquez-Salceda, J., Carballo Araruna, V., & Alvarez-Napagao, S. (2026). *Testing the Planning Claims of LLM-Based Agents against Formal Semantics*. https://arxiv.org/abs/2610.22469
- Valmeekam, K., Marquez, M., Olmo, A., Sreedharan, S., & Kambhampati, S. (2023). *PlanBench: An Extensible Benchmark for Evaluating Large Language Models on Planning and Reasoning about Change*. https://arxiv.org/abs/2206.10498
