+++
title = "Bij Intuit waren de agents eenvoudig, maar het organigram lastig"
slug = "bij-intuit-waren-agents-eenvoudig-maar-organigram-lastig"
description = "De technisch directeur van Intuit zegt dat de overstap van ongeveer 10.000 ontwikkelaars op agentgestuurde ontwikkeling leidde tot een “opstand” onder zijn beste engineers, en dat de oplossingen in het organigram terechtkwamen. De winstcijfers komen van Intuit zelf, en een ontslagronde van 17 procent in hetzelfde jaar maakt de kosten moeilijker te beoordelen."
tags = ["business", "agents"]
date = 2026-12-08T03:11:03+01:00
draft = false
+++

Begin dit jaar stuurden enkele van de beste software-engineers van Intuit hun baas hetzelfde bericht. “Luister, mijn hele identiteit is verbonden aan het schrijven van code”, schreef een van hen, zoals Alex Balazs, de technisch directeur van het bedrijf, het zich herinnert. “Dus als ik op deze manier ga werken, verlies ik mijn identiteit.”

Balazs werkt sinds 1999 bij Intuit. Hij klom op tot senior vice president als engineer, niet als manager, en haalt nog steeds zelf fouten van de sprintbacklog. De berichten kwamen binnen nadat hij de mensen die TurboTax en QuickBooks bouwen had opgedragen om vanaf de eerste commit met codeeragents te werken. Zijn relaas, dat hij aan Fortune deed en dat op 3 december werd gepubliceerd, is een van de openhartigste beschrijvingen tot nu toe vanuit een groot bedrijf van wat die verandering met de medewerkers deed.

## Wat Intuit veranderde

Fortune dateert de omslag op eind februari of begin maart, nadat Anthropic in november 2025 en februari nieuwe codeermodellen uitbracht. Intuit noemt het resultaat agentgestuurde ontwikkeling. Balazs verwoordde de verandering rechtuit: “In plaats van dat codeeragents mensen helpen code te schrijven, ging het erom dat mensen codeeragents helpen code te schrijven.” Volgens Chris Kasten, destijds hoofdarchitect bij Intuit, werden in de eerste week ongeveer 5.000 van de circa 10.000 ontwikkelaars getraind op de codeeragent van Anthropic.

De eerste wrijving ontstond bij de codereview. Kasten vertelde Fortune in oktober dat de eerste AI-reviewagent van Intuit elk onderdeel van elke wijziging markeerde, wat bij een grote gegenereerde wijziging uren leeswerk kon betekenen. De principal engineers van wie code goedkeuring nodig heeft voordat die live gaat, “kwamen bij wijze van spreken in opstand”, zei hij, en hij citeerde hun klacht: “Het enige wat ik doe is PR-reviews beoordelen. Ik kom er niet meer aan toe om echt te bouwen.”

De oplossing van Intuit was om engineers hun eigen reviewskills te laten schrijven, kleine plug-ins voor de reviewtools, en de beste daarvan als één geheel voor het hele bedrijf te publiceren. De reviewagents wijzen een beoordelaar nu op de paar punten die een mens vereisen. Ook marketeers boden weerstand, omdat zij de keuze van klantcohorten en het opzetten van A/B-campagnes aan agents moesten overlaten. “Dit is wat ik doe”, herinnert Balazs zich dat ze zeiden. “Dit is mijn werk. Wat doe ik dan nog?”

Volgens Balazs duurde de impasse kort. “In een kwestie van waarschijnlijk twee maanden kozen de meeste mensen er in feite voor om mee te doen en zeiden ze: ‘Ja, ik begrijp het, en dit is de manier waarop ik moet werken.’ Of ze haakten af.” Wie afhaakte vertrok, en hij noemt het aantal “opmerkelijk klein”, minder dan hij had gevreesd, al noemt hij geen getal. Ook Kasten vertrok, volgens Balazs vrijwillig, en Balazs splitste de functie van hoofdarchitect op in plaats van die opnieuw in te vullen. De platformteams die Kasten leidde rapporteren nu aan Balazs, en een nieuwe hoofdarchitect, Kumar Sricharan, heeft meer een achtergrond in AI dan in software. Balazs zegt dat het bedrijf behoefte heeft aan “bredere spanwijdtes en plattere organisaties”.

## De cijfers die Intuit presenteert

Intuit heeft cijfers gepubliceerd, die Fortune doorgeeft als eigen opgave van het bedrijf. In de 90 dagen na de omslag ging code 40 procent sneller van eerste commit naar merge, en het aandeel wijzigingen dat iets kapotmaakte daalde met 31 procent. Intuit gaf die cijfers aan beleggers tijdens zijn beleggersdag in september. Op hetzelfde evenement stelde het bedrijf dat zijn AI-investeringen op de technologieplatforms zich “met een factor 4 terugbetaalden”, waaronder 85.000 bespaarde ontwikkelaarsdagen.

De methode achter de tweede bewering verdient een nauwkeurige blik. Fortune meldt dat Intuit tot dat cijfer komt door tijdwinst, zoals snellere merges van pull requests, om te rekenen naar equivalente ontwikkelaarsdagen, gemeten tegen een nulmeting die elk jaar op 1 augustus opnieuw wordt vastgesteld. Het is een schatting op basis van een model, geen telling van dagen. Intuit heeft ook een zogenoemde Builder Productivity Index ontwikkeld om te beantwoorden of het bedrijf “daadwerkelijk meer oplevert van de Jira-backlog of alleen sneller meer code produceert”. Resultaten van die index zijn niet gepubliceerd.

Naast de winstcijfers staan twee andere feiten. In mei schrapte Intuit ongeveer 17 procent van zijn personeelsbestand, circa 3.000 mensen, in wat topman Sasan Goodarzi in een interne memo omschreef als een stap om de bedrijfsstructuur te vereenvoudigen en te focussen op AI, aldus Reuters zoals geciteerd door Fortune. Fortune meldt niet hoeveel van die banen engineeringfuncties waren, en geen enkele openbare bron koppelt de ontslagen aan de productiviteitscijfers. Bovendien is Anthropic, het bedrijf waarvan Intuit de agent gebruikt en waarvan medewerkers naast de teams van Intuit werkten, ook de bron van het onderzoek dat Fortune aanhaalt om het patroon te verklaren.

## Aandacht als knelpunt

Dat onderzoek is de studie van Anthropic naar zijn eigen personeelsbestand, op 16 oktober gepubliceerd door Nathan Wilmers, Regina Catipon, Maxim Massenkoff en Peter McCrory. De studie leunt op interne gegevens over werkgelegenheid, gebruik en enquêtes, en op 17 interviews met medewerkers. De conclusie is dezelfde als waar Balazs vanaf de andere kant op uitkwam: naarmate agents sneller worden, beperkt menselijke aandacht de opbrengst. Ongeveer 80 procent van de tijd in interactieve agentsessies ging op aan wachten op een mens. Alles lezen wat de agents schreven zou zelfs niet-technische medewerkers meer dan een halve werkweek kosten. Het aandeel medewerkerssessies dat werd besteed aan wat de auteurs metawerk noemen — het bouwen van skills, reviews en monitors voor andere agents — steeg van 10 procent in het najaar van 2025 naar 22 procent in het voorjaar van 2026. In de enquête van april omschreef 20 procent van de respondenten hoe hun rol verschoof van het werk zelf uitvoeren naar het aansturen van agents.

De auteurs onderzoeken hun eigen werkgever, wat zowel de kracht van de gegevens als de beperking van de conclusie is. Anthropic is geen doorsnee werkplek, en de studie vermeldt dat het bedrijf tegelijkertijd minder junior technisch personeel aannam.

Balazs paste dezelfde logica op zichzelf toe. Hij laat zijn leidinggevenden AI-notities bijhouden van hun vergaderingen en gebruikt AI om te bepalen waar in zijn organisatie hij moet kijken. “Menselijke aandacht is eindig en AI-aandacht is bijna oneindig, toch?” zei hij. Zijn managers vroegen eerst of dit geen overmatige controle was. Zijn antwoord was dat het aantal zaken dat hij controleert juist is gedaald.

## Een kleinere inzet bij Lyft

Fortune publiceerde op dezelfde dag een tweede verhaal, dit keer over Lyft, waar topman David Risher de grens stelde voordat het werk begon. Hij wilde een nieuw product in het tweede kwartaal van volgend jaar lanceren in plaats van in de tweede helft. De engineers kwamen terug met een plan waar 30 of 40 mensen op stonden. Risher stuurde het terug. “Jullie krijgen zes engineers”, zei hij. “Dat is de nieuwe randvoorwaarde.” Lyft heeft niet gezegd om wat voor product het gaat, de lanceringsdatum is opgeschoven naar mei en het project loopt nog. Risher zegt dat het doel een app is die in de helft van de tijd met een tiende van de mensen wordt gebouwd, en hij schrijft de ommekeer van Lyft toe aan prijsstelling, beloning van chauffeurs en wachttijden, niet aan AI.

Wat hij het team over het risico vertelde, is het detail dat aan Intuit doet denken. De technisch directeur, Senthil Padmanabhan, kwam bij het team vandaan met een vraag die Risher parafraseert, met de kanttekening dat hij een beetje overdrijft: als ze het niet voor elkaar krijgen, kan hij hun dan verzekeren dat ze niet worden ontslagen? “Ze worden absoluut niet ontslagen”, antwoordde Risher naar eigen zeggen. Het project wordt beoordeeld op wat het team leert, zei hij, niet op opleveren of sneuvelen.

Beide verhalen komen van bestuurders die met een verslaggever spreken over experimenten van enkele maanden oud. Bij Intuit heeft niemand gezegd hoeveel mensen zijn afgehaakt. Bij Lyft hebben de zes engineers nog niet geleverd. Wat beide gemeen hebben, is het enige wat geen van beide bedrijven heeft gemeten: waar de engineers die bleven nu hun dagen mee vullen.

## Referenties

- Lichtenberg, N. (2026). *How Fortune 500 software giant Intuit rebuilt jobs around AI agents, and moved past a standoff*. Fortune. https://fortune.com/2026/12/03/intuit-ai-agents-riot-jobs-fortune-500-cto-alex-balazs/
- Lichtenberg, N. (2026). *'You get 6 engineers': Lyft's CEO sent back a plan with up to 40 people, told his team to use AI, and promised nobody would be fired*. Fortune. https://fortune.com/2026/12/03/lyft-ceo-david-risher-six-engineers-ai-nobody-fired/
- Wilmers, N., Catipon, R., Massenkoff, M., & McCrory, P. (2026). *How employment is changing at Anthropic*. Anthropic. https://www.anthropic.com/research/employment-at-anthropic
