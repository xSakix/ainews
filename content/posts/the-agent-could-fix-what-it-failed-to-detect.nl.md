+++
title = "De agent kon fouten herstellen die hij zelf niet opmerkte"
slug = "de-agent-kon-fouten-herstellen-die-hij-zelf-niet-opmerkte"
description = "Zelfverbeterende agenten schreven programma’s die goed scoorden, maar veel fouten niet opmerkten zodra hun omgeving veranderde. Dezelfde agenten konden het probleem meestal herstellen zodra een externe monitor ze terugriep."
tags = ["agents", "research"]
date = 2026-11-29T04:23:00+01:00
draft = false
+++

Om middernacht had de dienst genoeg machines. Tegen de ochtend volgde de vraag een patroon dat de regelaar nog nooit had gezien. Het programma bleef capaciteit toevoegen en weghalen volgens regels die een dag eerder nog hadden gewerkt. De score zakte, maar de controles sloegen geen alarm.

*De scènes aan het begin en het einde van dit artikel zijn illustraties; de personen erin zijn verzonnen.*

Teng Cao, Yu Deng en Kristian Kersting bouwden zo’n omslag in vijf gecontroleerde omgevingen in. In hun nieuwe preprint stellen ze een afgebakende vraag over zelfverbeterende agenten: als een agent een programma heeft geschreven en verbeterd, merkt dat programma het dan wanneer de wereld verandert en het zijn werk niet meer goed doet?

Vaak gebeurde dat niet. In vier van de vijf domeinen misten de controles die de agenten in opdracht hadden geschreven minstens de helft van de mislukkingen. Wat daarna gebeurde, viel op. Wanneer de onderzoekers dezelfde agenten terugriepen zonder te vertellen wat er was veranderd, konden die de programma’s meestal herstellen.

Het systeem kon zich dus herstellen. Het kon alleen niet betrouwbaar vaststellen wanneer dat nodig was.

## De verbetering hield op bij de taakscore

Het werk bouwt voort op onderzoek waarin taalmodellen uitvoerbare beslisregels schrijven. In plaats van het model bij elke handeling te raadplegen, laat de agent een programma achter dat de regels zelfstandig uitvoert. De logica blijft zichtbaar, de uitvoering wordt goedkoper en in een latere sessie kan de agent de code aanpassen nadat hij heeft onderzocht wat er misging.

Cao en Deng werkten mee aan zo’n raamwerk, Kintsugi. Het legt kennis over beslisregels vast in getypeerde predicaten, operatoren, herstelregels en monitors. Een deterministische toets laat een wijziging alleen door als de code draait, de controles doorstaat en meetbaar beter presteert zonder beschermd gedrag te verstoren. De agent verbetert het programma; het model zelf verandert niet.

Andere systemen streven naar zelfverbetering zonder vooraf bepaald eindpunt. De Darwin Gödel Machine bewaart een archief met programmeeragenten, laat modellen hun code wijzigen en behoudt de versies die beter presteren. De auteurs meldden dat de score op SWE-bench van 20,0 naar 50,0 procent steeg en op Polyglot van 14,2 naar 30,7 procent, in een afgeschermde omgeving en onder menselijk toezicht.

Beide benaderingen hebben een beoordelaar nodig die bepaalt welke verandering behouden blijft. In het nieuwe onderzoek selecteerde die beoordelaar programma’s op hun taakprestaties. Controles die tijdens de uitvoering toekomstige fouten konden signaleren, leverden geen extra punten op. Twee programma’s konden dus ongeveer even hoog scoren, ook als de controles van het ene na ingebruikname ongemerkt zouden falen.

## Vijf werelden veranderden na de ontwikkelfase

De onderzoekers testten de arcadespellen Seaquest en Kangaroo, de overlevingsomgeving Craftax, een simulatie waarin een dienst automatisch capaciteit moest aanpassen, en AppWorld, waarin programmeerinterfaces samen een bestuurbare wereld vormen. Eerst verbeterden de agenten hun programma’s in de oorspronkelijke omgeving. Vervolgens zetten de onderzoekers elke programmaversie vast en veranderden ze een regelmaat waarvan het programma afhankelijk kon zijn.

Zo kon een handeling een ander effect krijgen, een waarneming later binnenkomen, de werklast veranderen of een API-antwoord iets anders gaan betekenen. De meeste ingrepen werden ontworpen in afzonderlijke sessies, zonder inzage in het programma of de controles. Het team behield alleen wijzigingen waarbij de taak uitvoerbaar bleef.

Na de wijziging doorliep elk vastgezet programma tien speelronden. Een uitvoering gold als mislukt als minder dan de helft van de oorspronkelijke score overbleef. Over elke mislukking stelden de onderzoekers vervolgens twee vragen. Sloegen de controles van het programma alarm? En kon de agent die het had geschreven het herstellen als hij werd teruggeroepen zonder te horen wat er veranderd was?

Dat onderscheid is belangrijk. Een benchmark voor herstel begint meestal pas nadat iemand een probleem heeft opgemerkt. Een autonoom systeem moet al eerder beslissen of de aanwijzingen een nieuwe, kostbare modelaanroep rechtvaardigen.

De door Codex geschreven controles misten 52 procent van de mislukkingen in Seaquest, 55 procent in Kangaroo, 64 procent bij het automatisch schalen van de dienst en 89 procent in de eerste AppWorld-proef. Craftax vormde de uitzondering: de controles ontdekten alle acht de mislukkingen, al was de steekproef klein.

## Ook onopgemerkte fouten bleken te herstellen

De onderzoekers riepen de agent bij elke mislukking terug, ook als er geen alarm was afgegaan. Codex herstelde 69 van de 77 onopgemerkte fouten in Seaquest, alle 37 bij het automatisch schalen en alle 55 in AppWorld. Na herstel haalden de Seaquest-programma’s in de veranderde omgeving weer 81 procent van hun oorspronkelijke prestaties, tegen 5 procent vóór herstel.

De uitvoeringslogboeken bevatten genoeg aanwijzingen om veel van de problemen op te merken. Een algemene monitor op basis van logboeken van normaal verlopen uitvoeringen miste 5 procent van de mislukkingen in Seaquest, 18 procent in Kangaroo en geen enkele bij het automatisch schalen. Die gevoeligheid kostte wel veel loos alarm: bij 52 tot 69 procent van de gewijzigde gevallen waarin de taak nog goed verliep, sloeg de monitor toch aan.

AppWorld liet nog een grens zien. Een programma kon niet rechtstreeks waarnemen of het opgeleverde rapport correct was. De algemene monitor miste 61 procent van de mislukkingen. In Craftax gaf de monitor op dagen waarop niets veranderde zo vaak alarm dat hij daar onbruikbaar was.

De controles van de agenten zelf waren beperkter. Ze keken vaak alleen naar voorwaarden die expliciet in hun regels stonden en gingen voorbij aan statistische verbanden in de uitvoeringslogboeken. Toen de onderzoekers controles op die vastgelegde verbanden toevoegden, verdwenen de meeste gemiste meldingen. Zelfs met 32 willekeurig gekozen verbanden werd het verschil al veel kleiner, al werkte gericht kiezen beter.

## Eén zin veranderde wat Codex schreef

Het team paste vervolgens de instructie aan. Het vertelde Codex dat de agent alleen zou worden teruggeroepen om zijn programma te herstellen wanneer een controle alarm sloeg.

Nieuwe Seaquest-programma’s die met dat doel waren geschreven misten 6 procent van de mislukkingen, tegen 69 procent bij nieuwe programma’s die de standaardinstructie hadden gekregen. In AppWorld daalde het aandeel gemiste mislukkingen in de belangrijkste puntschatting van 95 procent naar nul. De betrouwbaarheidsintervallen bleven breed door het beperkte aantal programma’s en ingrepen.

Open modellen reageerden minder goed. Drie geteste modellen misten ondanks de aanvullende instructie nog steeds 84 tot 100 procent van de mislukkingen. De auteurs presenteren de prompt niet als algemene oplossing. Hij werkte bij de sterkste geteste agent en liet zien dat in de taakomschrijving een belangrijke eis impliciet was gebleven.

Simulaties van de ingebruikname maakten het verschil concreet. Over tien gesimuleerde dagen maakte een signaal dat de herstelagent op tijd terugriep een groot deel van het prestatieverlies goed. Bij zwakke controles leverde zelfs een perfecte vervanger voor de herstelagent weinig extra op. Ook de beste monteur kan weinig uitrichten als het waarschuwingslampje niet brandt.

## Welke vragen de benchmark openlaat

Het onderzoek bestrijkt vijf kunstmatige domeinen met gecontroleerde veranderingen in de omgeving. De agenten schreven programma’s volgens voorgeschreven formaten en de onderzoekers wisten welke verbanden in de logboeken te vinden waren. In de praktijk komen fouten tegelijk voor, ontbreken er gegevens en doen zich veranderingen voor die niemand had voorzien.

De onderzoekers spreken bovendien van een mislukking wanneer minder dan de helft van de oorspronkelijke score overblijft. Volgens de auteurs maakten drempels van 0,3 en 0,7 weinig verschil, maar elke drempel vertaalt een geleidelijke achteruitgang in een ja-neebeslissing. Voor monitors speelt ook een praktische afweging: een detector die elke verandering oppikt, kan dure modelaanroepen verspillen aan onschuldige verschuivingen.

De resultaten sluiten niet uit dat agenten zichzelf kunnen bewaken. Ze laten zien dat hoge taakscores en geslaagde reparaties daarvoor geen bewijs zijn. Een systeem kan leren hoe het moet handelen, ondertussen de verkeerde aannames in zijn controles vastleggen en zwijgen zodra die aannames niet meer kloppen.

Op het bedieningsscherm van de dienst veranderde de werklast opnieuw. Ditmaal vergeleek een externe monitor de actuele verhouding tussen vraag en capaciteit met het normale patroon. Hij startte één herstelsessie. De agent bekeek dezelfde uitvoeringsgegevens die de hele ochtend al klaarlagen, wijzigde de regelaar en bracht de score weer op peil. De waarschuwing kwam van buiten het programma.

## Referenties

- Cao, T., Deng, Y., & Kersting, K. (2026). *Blind to What They Can Fix: A Detection Gap in Self-Improving Agents*. https://arxiv.org/abs/2611.29807
- Cao, T., Deng, Y., Shindo, H., et al. (2026). *Kintsugi: Learning Policies by Repairing Executable Knowledge Bases*. https://arxiv.org/abs/2605.09487
- Zhang, J., Hu, S., Lu, C., Lange, R., & Clune, J. (2026). *Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents*. https://arxiv.org/abs/2505.22954
