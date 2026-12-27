+++
title = "Hetzelfde causale probleem werd een verhaal en modellen faalden"
slug = "hetzelfde-causale-probleem-werd-verhaal-modellen-faalden"
description = "Drie modellen losten expliciete contrafactische regels op met 97,38 procent nauwkeurigheid, maar zakten naar 32,46 procent toen dezelfde mechanismen en bewijzen verhalen werden. Het verschil bleef bestaan na een lengtecontrole en menselijke beoordeling."
tags = ["research", "models"]
date = 2026-12-07T04:07:33+01:00
draft = false
+++

Een beoordelaar in Guangzhou scrolt door een verhaal over een getijdensimulator. Door een tentoonstellingshal heeft een klap geklonken; een boot schommelt aan zijn aanlegplaats; vier registratiestroken tonen rood, groen, groen, groen. In de kantlijn kan de beoordelaar kiezen uit drie labels: ja, nee of onbekend.

*De scènes aan het begin en het einde van dit artikel zijn illustraties; de personen erin zijn verzonnen.*

De regels die de draden, sensoren en kalibratielampjes van de simulator met elkaar verbinden, staan allemaal in het incidentverslag. Er ontbreekt niets. Toch moet de beoordelaar die regels uit de gebeurtenissen van een verhaal destilleren, de waargenomen omstandigheden gescheiden houden van de hypothetische verandering en beslissen of elke toestand die bij het bewijs past tot hetzelfde resultaat leidt.

Dat is de test achter CausalNarrative, een preprint van Bowen Deng, Jingyu Yang en Daifeng Li van Sun Yat-sen University. Drie taalmodellen haalden gemiddeld 97,38 procent nauwkeurigheid wanneer de causale problemen als expliciete regels waren opgeschreven. Hun nauwkeurigheid zakte naar 32,46 procent wanneer dezelfde problemen als natuurlijke verhalen werden geformuleerd, dicht bij de 33,33 procent die bij willekeurig gokken te verwachten valt.

## Het antwoord komt uit elke verenigbare wereld

Contrafactisch redeneren vraagt wat er zou zijn gebeurd bij een ingreep die niet heeft plaatsgevonden. Dat probleem verschilt van het voorspellen van de meest waarschijnlijke uitkomst. Een conclusie is pas definitief wanneer het bewijs en het causale mechanisme elk alternatief uitsluiten dat een ander antwoord zou opleveren.

De onderzoekers bouwden hun benchmark op uit eindige structurele causale modellen. Elk model bevatte tien verborgen binaire voorwaarden, een bedrijfsmodus, tussentoestanden en een doeluitkomst. Logische regels met AND, OR, XOR en NOT verbonden die met elkaar. Omdat tien binaire voorwaarden slechts 1.024 mogelijke verborgen toestanden opleveren, konden de auteurs elke toestand opsommen in plaats van een ander model om het antwoord te vragen.

Voor elk probleem zoekt het systeem eerst alle verborgen toestanden die overeenkomen met de waargenomen bedrijfsmodus, uitkomst en diagnoseregistraties. Vervolgens verandert het alleen de bedrijfsmodus en berekent opnieuw wat daaruit volgt. Het juiste antwoord is ja als elke verenigbare toestand de doeluitkomst oplevert, nee als geen enkele dat doet, en onbekend als de verzameling beide bevat.

Onbekend heeft dus een precieze betekenis. Het betekent niet dat het antwoordende model zich onzeker voelt. Het betekent dat het bewijs minstens twee verenigbare werelden overlaat met verschillende contrafactische uitkomsten. In sommige benchmarkproblemen ondersteunt niet meer dan 6,25 procent van de verenigbare toestanden de minderheidsuitkomst. Een model dat voor de plausibele meerderheid kiest in plaats van te controleren op het zeldzame tegenvoorbeeld, geeft een definitief antwoord waar de logica dat niet toelaat.

Eerdere benchmarks legden formele tests voor causaal redeneren vast. CLadder genereerde vragen op het niveau van associatie, interventie en contrafactisch redeneren en gebruikte een redeneerengine om labels te verkrijgen. CounterBench richtte zich op contrafactische vragen en meldde dat een geleide zoekmethode verschillende modellen boven het niveau van gewone prompts kon tillen. CausalNarrative spitst de vraag verder toe: wat gebeurt er als de formele structuur gelijk blijft, maar de lezer die uit een verhaal moet halen?

## Duizend problemen werden vierduizend teksten

De auteurs maakten 1.000 bronproblemen met een vrijwel evenwichtige verdeling van de labels ja, nee en onbekend. De kern bestaat uit drietallen die het causale mechanisme en de waargenomen uitkomst delen, maar het diagnostisch bewijs genoeg variëren om elk van de drie antwoorden op te leveren. Andere varianten verwijderen een noodzakelijke registratie, dupliceren een registratie of laten de feitelijke uitkomst weg. Die aanpassingen testen of een model opmerkt wanneer het bewijs ontoereikend wordt en of het overbodige informatie negeert.

Elk bronprobleem werd omgezet in één expliciete regeltekst en drie verhalen, goed voor 4.000 teksten in de hoofdevaluatie. Kimi, DeepSeek en GLM genereerden elk één verhaal van ongeveer 900 woorden op basis van hetzelfde mechanisme, dezelfde waarnemingen en dezelfde diagnoseregistraties. De vraag en het referentieantwoord bleven gekoppeld aan het formele bronprobleem.

Het genereren van natuurlijke taal brengt een risico met zich mee: een verhaal kan per ongeluk het bewijs veranderen. Twee annotatoren beoordeelden daarom 600 verhalen en een derde besliste bij onenigheid. Zij oordeelden dat 553 verhalen, oftewel 92,17 procent, het oorspronkelijke antwoord behielden. De overeenstemming tussen de eerste twee beoordelaars bedroeg 93,17 procent, al liet hun Cohens kappa van 0,570 zien dat de resterende gevallen niet eenvoudig te classificeren waren.

Het artikel beweert niet dat elk gegenereerd verhaal gelijkwaardig was aan zijn regeltekst. Vijfendertig beoordeelde verhalen waren ongeldig en 12 onzeker. In plaats daarvan rapporteert het zowel de resultaten voor de volledige set als voor de deelverzameling die menselijke beoordelaars bevestigden. Op die 553 geldige verhalen was de gemiddelde nauwkeurigheid nog steeds slechts 33,56 procent.

## Lengte verklaarde de instorting niet

Kimi K3, DeepSeek V4.1 Flash en GLM-5.3 fungeerden als beoordelende modellen. Elke combinatie van beoordelaar en verhaalgenerator werd drie keer uitgevoerd op hoog redeneerniveau. Het hoofdexperiment leverde 36.000 evaluaties op. Een controle voegde daar nog eens 9.000 aan toe.

De expliciete regels telden gemiddeld ongeveer 674 woorden, terwijl de verhalen gemiddeld ongeveer 1.095 woorden lang waren. Een model zou relevante feiten simpelweg kunnen kwijtraken in de langere invoer. Eerder onderzoek ondersteunt die zorg. *Lost in the Middle* stelde vast dat modellen informatie vaak minder effectief gebruiken wanneer die tussen het begin en het einde van een lange context staat. LongPiBench maakte later onderscheid tussen de absolute positie en de afstand tussen meerdere relevante feiten, en constateerde dat die tussenruimte een probleem bleef, zelfs wanneer modellen beter met de absolute positie omgingen.

CausalNarrative pakte de lengte rechtstreeks aan. De auteurs breidden elke regeltekst deterministisch uit tot gemiddeld ongeveer 1.089 woorden, bijna even lang als de verhalen, zonder de structuur te verbergen. De nauwkeurigheid op deze verlengde regels bleef 97,01 procent. Het verschil tussen de lange regels en de verhalen bedroeg 64,56 procentpunt.

Dat resultaat isoleert de representatie beter dan een vergelijking tussen niet-gerelateerde datasets zou doen. Het mechanisme, het bewijs, de vraag en het juiste label blijven gelijk. Het verhaal voegt een afzonderlijke taak toe voordat de causale inferentie begint: de premissen vinden, beweringen over zinnen heen met elkaar verbinden en een feit dat vóór de ingreep is waargenomen onderscheiden van een voorwaarde die daarna onveranderd blijft.

## De benchmark kan niet zeggen waar elk model faalde

De auteurs opperen verschillende manieren waarop het fout kan gaan. Een model kan één diagnoseregistratie over het hoofd zien, wat de verzameling verenigbare toestanden vergroot en een definitief antwoord in onbekend kan veranderen. Het kan een plausibele verborgen voorwaarde als een waargenomen feit behandelen, het zeldzame tegenvoorbeeld uitsluiten en zonder rechtvaardiging ja of nee antwoorden. Ook kan het een feitelijke uitkomst meenemen over de hypothetische moduswijziging heen, in plaats van de daaropvolgende toestanden opnieuw te berekenen.

De totaalscores maken geen onderscheid tussen die fouten. Daarvoor is een analyse nodig van de voorspellingen binnen drietallen en tussen bewijsvarianten. Het artikel gebruikt bovendien één afhankelijkheidsstructuur, booleaanse mechanismen en verhalen over het bedienen van apparatuur. Het evalueert drie modelfamilies waarvan de namen en versies uit eind 2026 stammen, maar test niet elk toonaangevend systeem en evenmin een andere taal.

Ook de menselijke beoordeling kent een grens. Er werd een steekproef genomen van 600 van de 3.000 verhalen, waarbij in meer dan negen op de tien gevallen werd bevestigd dat het antwoord behouden bleef. Ongeldige verhalen komen nog steeds voor, en de matige kappa wijst erop dat het bepalen of proza een formeel antwoord behoudt op zichzelf al een oordeel vraagt. Het vrijwel willekeurige resultaat op de bevestigde deelverzameling maakt die gebrekkige verhalen tot een ontoereikende verklaring voor het volledige verschil, maar maakt van de benchmark nog geen natuurlijk menselijk gesprek.

De bredere waarschuwing betreft wat een benchmarkscore betekent. Een model kan een contrafactische bewerking uitvoeren wanneer de premissen als een lijst worden aangeleverd, en falen wanneer die premissen over gebeurtenissen verspreid liggen. Een hoge nauwkeurigheid op expliciete mechanismen meet de tweede helft van de taak. Veel praktijksituaties beginnen bij de eerste helft: rapporten, getuigenissen, logboeken of casusbeschrijvingen omzetten in de structuur waarop het redeneren steunt.

De beoordelaar markeert het verhaal als geldig en gaat door naar de volgende rij. In het bestand ernaast beslaat hetzelfde mechanisme een korte lijst regels die drie modellen bijna elke keer oplossen. Op deze pagina loopt het nog altijd door een tentoonstellingshal, verspreid over de klap, de boot en vier gekleurde stroken.

## Referenties

- Chen, Y., Singh, V. K., Ma, J., et al. (2026). *CounterBench: Evaluating and Improving Counterfactual Reasoning in Large Language Models*. https://arxiv.org/abs/2502.11008
- Deng, B., Yang, J., & Li, D. (2026). *CausalNarrative: Benchmarking Counterfactual Reasoning in Large Language Models with Corresponding Rules and Narratives*. https://arxiv.org/abs/2612.07472
- Jin, Z., Chen, Y., Leeb, F., et al. (2023). *CLadder: Assessing Causal Reasoning in Language Models*. https://arxiv.org/abs/2312.04350
- Liu, N. F., Lin, K., Hewitt, J., et al. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. https://doi.org/10.1162/tacl_a_00638
- Tian, R., Li, Y., Fu, Y., et al. (2025). *Distance between Relevant Information Pieces Causes Bias in Long-Context LLMs*. https://aclanthology.org/2025.findings-acl.28/
