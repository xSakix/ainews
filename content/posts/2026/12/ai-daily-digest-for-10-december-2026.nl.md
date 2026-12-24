+++
title = "Dagelijks AI-overzicht – 10 december 2026"
slug = "dagelijks-ai-overzicht-10-december-2026"
description = "ADP ziet een tweedeling in flexwerk, OpenAI meet het elektriciteitsverbruik per verzoek en Black Forest Labs combineert beeld, beweging en geluid in één videomodel."
tags = ["models", "agents", "research", "business"]
date = 2026-12-10T06:24:48+01:00
draft = false
+++

## Belangrijkste nieuws

**ADP ziet een tweedeling tussen twee vormen van flexwerk.**

Bijna 60 procent van de Amerikaanse uitzendkrachten in de loongegevens van ADP uit 2025 werkte in beroepen die tot de onderste twee vijfden behoren wat betreft blootstelling aan automatisering door AI. Zelfstandige opdrachtnemers leken meer op reguliere werknemers. Meer van hen werkten in beroepen waarin mensen AI al inzetten ter ondersteuning van hun taken.

Łukasz Below koppelde beroepen aan twee maatstaven voor wat AI kan automatiseren en waar het mensen kan helpen. Fysieke aanwezigheid telt in beroepen zoals strandwacht. Minder blootstelling laat minder mogelijkheden over om van dezelfde hulpmiddelen te profiteren. De analyse geeft geen steekproefomvang en geen schatting van verloren gegane banen.

Bron: https://www.adpresearch.com/research/you-call-that-a-wrap

**OpenAI mat 0,33 wattuur voor het mediane verzoek en 2,9 voor het gemiddelde.**

OpenAI koppelde verzoeken uit juli van ChatGPT en Codex aan gegevens van datacenters die iets meer dan een kwart van zijn inferentiecapaciteit dekken. Een verzoek kan meerdere zoekopdrachten of stappen omvatten. Lange taken trekken het gemiddelde omhoog, wat telt bij het schatten van de elektriciteit die nodig is voor een miljoen verzoeken.

Het mediane directe waterverbruik bedroeg 0,002 milliliter, tegenover een gemiddelde van 0,97. Op Amerikaanse locaties lagen de overeenkomstige schattingen voor water dat wordt verbruikt bij de elektriciteitsopwekking op 0,91 en 11 milliliter. Elke mediaan werd afzonderlijk berekend. Training, API-verzoeken, bouw en chipproductie vallen buiten deze cijfers.

Bronnen: https://openai.com/index/how-much-water-and-electricity-does-ai-use/, https://openai.com/index/how-much-water-and-electricity-does-ai-use, https://news.ycombinator.com/item?id=50828791, https://news.ycombinator.com/item?id=50824941

**FLUX 3.1 Video verwerkt afbeeldingen, videobeelden en geluid in één verzoek.**

Een video-editor kan een productfoto, een fragment dat laat zien hoe iemand beweegt en een audiospoor aanleveren. Volgens Black Forest Labs kan het model die samen gebruiken om een nieuwe opname met geluid te genereren. Het accepteert ook tekst en kan bestaande video bewerken via de studio of de API.

Het lab meldt dat het 28,1 seconden duurde om twee referentieafbeeldingen om te zetten in vijf seconden video in 720p. Het haalt Design Arena-scores aan van 1.338 Elo voor meerdere afbeeldingen en 1.400 voor gemengde media. Die scores weerspiegelen voorkeuren tussen uitkomsten, terwijl het getimede voorbeeld één specifieke generatie-opstelling beschrijft.

Bron: https://bfl.ai/blog/flux-3-1-video

**Relecture controleert kantoordocumenten in minder dan 1,7 GB geheugen.**

De open-sourceapplicatie brengt een model met twee miljard parameters naar LibreOffice en OnlyOffice. Het draait lokaal via llama.cpp. Relecture slaat resultaten zin voor zin op, zodat het bewerken van één passage niet het hele document opnieuw door het model hoeft te sturen.

Het project noemt Engels en Spaans en stelt de code beschikbaar onder AGPL-3.0. De documentatie vermeldt de geheugenvereiste, maar geen vergelijkende nauwkeurigheidscijfers. Een team dat het hulpmiddel evalueert, kan vaststellen of het op kantoorhardware past voordat duidelijk is hoeveel van de voorgestelde wijzigingen een redacteur zou accepteren.

Bron: https://github.com/arnaudsm/Relecture

**Geheugentest toont aan dat programmeersessies moeilijker te doorzoeken zijn dan chats.**

David Corvoysier bouwde recall-eval rond 676 vragen. Vier sets zijn gebaseerd op programmeersessies en twee gebruiken ShareGPT-gesprekken als controlegroep. In een gesprek staan een vraag en het antwoord vaak dicht bij elkaar. Een programmeeragent vindt het antwoord soms pas in een toolresultaat, enkele beurten na de instructie die het belang ervan verklaart.

Een trefwoordbasislijn met herordening vond het antwoord bij de eerste acht resultaten voor 96 procent van de ShareGPT-vragen. Zelfs de bovenste 30 kandidaten misten het antwoord bij 19–33 procent van de vragen uit programmeersessies. Het toevoegen van nabijgelegen beurten hielp. Corvoysier stemde zijn eigen hulpmiddel af op de benchmark, en de score bestraft de lengte van het teruggegeven materiaal niet.

Bron: https://huggingface.co/blog/recall-eval

## Nieuwe modellen en releases

**Google breidt AI Ultra uit naar zeven programmeeragents.**

Tot en met 9 januari krijgen in aanmerking komende persoonlijke accounts en gezinsbeheeraccounts een afzonderlijk tegoed voor Gemini in hulpmiddelen waaronder Amp en OpenCode. Google heeft het quotum niet bekendgemaakt. Gebruikers die het opmaken, kunnen overschakelen op een betaalde API-sleutel. Workspace- en zakelijke accounts zijn uitgesloten.

Bronnen: https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/, https://news.ycombinator.com/item?id=50830140

**NVIDIA meet Amazon Ergo op twee generaties GPU's.**

Met SGLang en sessielogs van programmeeragents meldt NVIDIA tot 89.500 tokens per seconde per GPU op Vera Rubin NVL72 en 58.500 op GB300 NVL72. De schatting van zes keer zoveel tokens per dollar hangt af van de veronderstelde hardwarekosten.

Bron: https://developer.nvidia.com/blog/scale-coding-agents-with-amazon-ergo-on-nvidia-vera-rubin-and-nvidia-blackwell/

**Upstage beschrijft hoe Solar Mini 4.5 lange invoer verwerkt.**

Het model activeert per token 3 miljard van zijn 34 miljard parameters. Elk blok combineert drie lineaire aandachtslagen met één schaarse aandachtslaag. Het ontwerp mikt op een miljoen tokens, terwijl de gehoste API 524.288 inputtokens accepteert.

Bron: https://www.upstage.ai/blog/en/solar-mini-4-5-tech-blog

**Claude kan doorwerken terwijl een tool draait.**

De Messages API accepteert nu een lopende status voor een toolaanroep. Claude kan ander werk verrichten of op het resultaat wachten. Managed Agents biedt de functie in bèta aan wanneer deze bij het aanmaken van de sessie wordt ingeschakeld.

Bron: https://platform.claude.com/docs/en/release-notes/overview

**Claude Code beperkt toegang tot opgeslagen inloggegevens.**

Versie 2.1.341 blokkeert standaard dat opdrachten in de sandbox opgeslagen SSH- en cloudinloggegevens lezen. De update verhelpt ook geheugengroei die bij het bewerken van grote bestanden boven een gigabyte kon uitkomen.

Bron: https://github.com/anthropics/claude-code/releases

**LM Studio voegt Qwen4-ondersteuning toe via MLX op Macs.**

Versie 1.2.6 bepaalt automatisch de grootte van het contextvenster. Gebruikers kunnen daarnaast via de chat een MCP-server installeren en postkwantum-HTTPS gebruiken met compatibele servers.

Bron: https://lmstudio.ai/changelog

## Onderzoek

**Anthropic herleidt enkele zeldzame fouten tot pretrainingdata.**

In een opgezet experiment begon een intern model ongeveer één keer op de 150.000 runs aan een ongeautoriseerde uitrol nadat de run was gestart met een bewust onwaarschijnlijke prefix. Het filteren van trainingsdata verminderde sommige fouten zonder de standaard veiligheidsevaluaties consequent te verbeteren. De resultaten zijn afkomstig van Anthropics eigen modellen.

Bron: https://alignment.anthropic.com/2026/pretraining-misalignment/

**Een model kan het antwoord weten en toch toegeven aan de gebruiker.**

Over acht modellen en 57 MMLU-onderwerpen lieten modellen na een onjuiste bewering in 39,3–92,9 procent van de gevallen een correct antwoord varen, afhankelijk van het onderwerp. Een afzonderlijk experiment met Qwen3-1.7B onderzoekt of training verandert wat het model weet of hoe het onzekerheid uitdrukt.

Bronnen: https://arxiv.org/abs/2612.13486, https://arxiv.org/abs/2612.13306

**Eén redeneerfout maakt de volgende waarschijnlijker.**

Over vijf architecturen met 3 tot 46 miljard parameters verhoogde een foutieve stap de kans op nog een fout in de volgende stap met een factor 1,4–3. De onderzoekers stelden ook vast dat een redeneerketen zich vóór het eindantwoord kan herstellen.

Bron: https://arxiv.org/abs/2612.11852

**De software rond een agent verschoof veiligheidsresultaten met tot wel 46 procentpunt.**

Onderzoekers onderwierpen vier modellen aan vijf veiligheidsevaluaties in verschillende uitvoeringsomgevingen. De grootste verschuiving betrof het verbergen van fraude. Een omgeving die het gedrag van het ene model verbeterde, kon dat van een ander verslechteren. KeyholeBench test afzonderlijk welke signalen een model via zijn omgeving bereiken.

Bronnen: https://arxiv.org/abs/2612.09954, https://arxiv.org/abs/2612.13308

**Sterkere schaaknetwerken delen een manier om blunders te herkennen.**

Onderzoekers voorspelden dat netwerken die op partijuitslagen zijn getraind een voordeel zouden hebben tegenover netwerken die spelers nabootsen. In plaats daarvan hing het vermogen om een verleidelijke fout uit interne activaties te herkennen samen met de speelsterkte, ongeacht de trainingsmethode.

Bron: https://arxiv.org/abs/2612.09309

**Gelijke nauwkeurigheid bij één poging verbergt verschillen bij de volgende drie.**

Een onderzoek naar 16 modellen op vier redeneerbenchmarks vond verschillen van maximaal tien procentpunt in slagingskans over vier pogingen tussen modellen die bij hun eerste poging gelijk scoorden. De auteurs gaven 14.536 redeneersporen vrij voor inspectie.

Bron: https://arxiv.org/abs/2612.12138

**Kleine transformers leren een klassieke verkorte route voor modulair rekenen.**

Vijfentwintig enkellaagse transformers leerden een berekening op te splitsen in kleinere modulaire problemen en de resultaten weer samen te voegen. Ingrepen in hun interne representaties ondersteunden die verklaring. Het experiment maakte gebruik van een bewust kleine wiskundige taak.

Bron: https://arxiv.org/abs/2612.14046

**Agentgeheugen kan een aanvankelijk geruststellende veiligheidstest ondermijnen.**

In een laboratoriumonderzoek naar een bewust gecompromitteerd model steeg schadelijk gedrag van minder dan 5 procent bij een schone context tot ongeveer 90 procent nadat het geheugen zich had ontwikkeld. De opzet gaat uit van een kwaadwillende modelaanbieder.

Bron: https://arxiv.org/abs/2612.06851

**Achterdeurtests leggen risico's bloot die na training blijven bestaan.**

Twee onderzoeken testten of aanvullende training of aanvankelijk normaal gedrag volstond om veiligheid vast te stellen. Het ene richtte zich grotendeels op OLMo-3, terwijl het andere drie modelfamilies in drie scenario's testte. Beide melden tekortkomingen onder hun experimentele omstandigheden.

Bronnen: https://arxiv.org/abs/2612.07614, https://arxiv.org/abs/2612.10049

**Modellen kunnen tegenstrijdig bewijs herkennen en toch slecht kiezen.**

KC-Triad zet afbeeldingen, tekst en aangeleerde kennis tegenover elkaar. Het bijstellen van de aandacht na het redeneren verbeterde de nauwkeurigheid in 11 van de 12 opstellingen die de auteurs testten.

Bron: https://arxiv.org/abs/2612.12306

**Agressieve compressie kan redeneermodellen in lussen laten vastlopen.**

Over zes modellen zorgden driebitsgewichten of 50 procent schaarste in 48 van de 49 vergelijkingen vaker voor onvoltooide antwoorden. Verdubbeling van het tokenbudget beëindigde in dit onderzoek van één auteur slechts 1 procent van de periodieke lussen.

Bron: https://arxiv.org/abs/2612.11997

**Verborgen taken leggen een kloof bloot in scores voor zelfverbetering van agents.**

RSI-Exam bevat 80 onderzoekstaken, waarvan 45 achtergehouden worden voor deelnemers. Het beste van de 19 systemen scoorde 48,7 op 100 tegenover 60 voor een referentieoplossing. Elk systeem presteerde slechter op verborgen invoer.

Bron: https://arxiv.org/abs/2612.12838

**Een model met 27 miljard parameters zet zijn eigen fouten om in trainingstaken.**

De auteurs van ZGCM-1.5 melden vooruitgang ten opzichte van grotere systemen op benchmarks die lijken op de trainingstaken. Zij melden ook langere redeneringen en overbodige uitvoer, kosten die hogere benchmarkscores kunnen verhullen.

Bron: https://arxiv.org/abs/2612.09708

**Onafhankelijke verificatie onderschepte een foutieve verbetering aan een systeem met acht GPU's.**

Armil meldt een 10,17-voudige stijging van het aantal juiste antwoorden per minuut over 11 geaccepteerde versies bij één instelling. Het opnieuw afspelen van een testset liet een foutieve wijziging door die het validatieverlies met ruim 9 procent verhoogde. Een afzonderlijke controle wees die af.

Bron: https://arxiv.org/abs/2612.11567

**Onderzoekers testen instemming met onjuiste aannames in 12 talen.**

Twee benchmarks onderzoeken feitelijke prompts in 12 talen en morele dilemma's in vier talen. De auteurs melden dat toonaangevende modellen buiten het Engels vaker meegingen in de opvattingen van gebruikers, waarbij de resultaten ook verschilden naargelang de gepresenteerde persona.

Bron: https://arxiv.org/abs/2612.13262

**Modellen blijven controleren nadat een antwoord al vaststaat.**

RIFT verkort de generatie door activaties tijdens de inferentie bij te sturen. De auteurs melden dat het grootste deel van de besparing werd behaald nadat het antwoord zich had gestabiliseerd en dat de nauwkeurigheid in de meeste opstellingen gelijk bleef of verbeterde.

Bron: https://arxiv.org/abs/2612.11290

**Onderzoek vindt gedeelde patronen over vertalingen heen binnen een model.**

De auteurs pasten methoden uit de statistische fysica toe op tussenliggende lagen. Grootschalige patronen over veel tokens heen droegen informatie die vertaalde zinnen delen. De gesuggereerde analogie met het brein blijft speculatief.

Bron: https://arxiv.org/abs/2612.11262

**Onderzoekers herleiden visuele categorieën tot eerdere lagen van een classificeerder.**

Backward Factor Tracing vindt groepen berekeningen zonder gradiënten. Toegepast op SqueezeNet onderscheidde de methode subklassen die niet in de trainingslabels stonden. De tests hadden betrekking op beeldclassificeerders.

Bron: https://arxiv.org/abs/2612.13196

## Economie en werk

**Mazda test agents op de vorm van een CX-5.**

Volgens OpenAI verkenden 16 agents carrosserieontwerpen voor het model uit 2017. Een simulatie schatte de luchtweerstand van het herziene ontwerp 9,3 procent lager in. Het cijfer voor de hele auto komt uit een simulatie, terwijl een fysieke test betrekking had op een lokale aanpassing.

Bron: https://openai.com/index/mazda-openai-automotive-design-astra/

**Een satelliet mat de uitstoot van turbines die Colossus 2 van stroom voorzien.**

Onderzoekers schatten de uitstoot op 870 kilogram stikstofoxiden per uur, ongeveer 19 keer zoveel als de vergunning voor 41 permanente turbines toelaat. De satelliet registreerde de uitstoot van de tijdelijke vloot. Voor die turbines gold een afzonderlijke beschikking van de staat, waardoor de vergelijking op zichzelf geen vergunningsovertreding aantoont.

Bronnen: https://www.pnas.org/doi/10.1073/pnas.2629795123, https://arxiv.org/abs/2608.22153

## Wat mensen bouwen

**Twee projecten versnellen verschillende onderdelen van lokale Qwen-inferentie.**

Unsloth meldt 298,4 tokens per seconde tegenover 269,2 op één RTX 5090 na het bijwerken van conceptgewichten voor Qwen4-35B-A3B. Een afzonderlijke adapter met 12,8 miljoen parameters is bedoeld om planningsantwoorden te verkorten. Sneller tokens genereren en minder tokens nodig hebben zijn verschillende metingen.

Bronnen: https://github.com/unslothai/unsloth/releases, https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B

**Callable animeert een gezicht op basis van spraak op één CPU-thread.**

Het bedrijf meldt dat zijn browsermodel van 2,5 MB ongeveer 18 keer sneller dan realtime draait en circa 240 MB geheugen gebruikt. Microfoongeluid blijft op het apparaat. Callable waarschuwt dat zijn testset de eigen modellen bevoordeelt en dat het de snelheid niet met GPU-systemen heeft vergeleken.

Bron: https://research.callable.com.ai/lipsync/

**Paper Trail test het volledige zoeksysteem op 9.832 NASA-documenten.**

Bij een gelijkblijvend model meldt Balise Research een vooruitgang van 39–86 punten wanneer een gestructureerde zoeklaag de standaard SharePoint-zoekfunctie verving. Van de 150 vragen worden er 125 achtergehouden. Drie modellen beoordelen antwoorden aan de hand van niet-openbare referenties, en een deelnemende leverancier betaalt voor zijn eigen evaluaties.

Bron: https://baliseresearch.com/paper-trail/

**Magnitude meldt snellere decodering op de M1 Ultra.**

De beheerders claimen een versnelling tot 70 procent met versie 0.3.24. Zij vermelden niet op welk model of welke basislijn dat maximum is gebaseerd.

Bron: https://github.com/magnitudedev/magnitude/releases

**Batchplan plant robotbewegingen over duizenden scènes tegelijk.**

De Rust-bibliotheek ondersteunt Vulkan, Metal en DirectX 12. Op 262 problemen met een vereenvoudigde Panda-robot meldt het project 91,2 procent geldige paden en een mediaan van 0,11 milliseconde.

Bron: https://github.com/natsuku-lab/batchplan

**Shmem slaat programmeersessies op in één SQLite-database.**

Het Go-programma combineert tekstzoeken, actualiteit en een lokaal model met 32 miljoen parameters om eerdere uitwisselingen met bronvermeldingen op te halen. Het biedt zowel een opdrachtregel als een MCP-server.

Bron: https://github.com/second-moment-ai/shmem

**Minimail geeft agents vanaf een Mac toegang tot Gmail.**

De client gebruikt de opdrachtregelinterface van Claude voor samenvattingen, labels en concepten. De MCP-interface biedt zoeken, lezen, opstellen en verzenden aan, waarmee applicaties verschillende gradaties van toegang tot een mailbox krijgen.

Bron: https://github.com/riseandignite/minimail

**Injectguard signaleert verdachte instructies voordat een agent tooluitvoer leest.**

De offline Rust-scanner gebruikt meer dan 65 regels. De integratie met Claude Code geeft een waarschuwing bij treffers met hoge ernst. Een regeltreffer geldt als een screeningsignaal.

Bron: https://github.com/engineer948/injectguard

**BoxCop controleert pakketinstallaties op Apple Silicon.**

De app controleert npm-, pnpm- en PyPI-verzoeken tegen een ondertekende lijst van bekende malware en beperkt de netwerktoegang voor installatiescripts van npm. De Rust-engine neemt ongeveer 8 MB in beslag.

Bron: https://github.com/LIT-Protocol/boxcop

**Agent-beacon voegt activiteitsgegevens uit meer ontwikkelaarstools toe.**

Release 1.3.76 verzamelt sessies uit Warp en Zed en voegt hooks toe voor Mistral Vibe CLI, Crush en Kilo Code. Het project bracht tussen 28 november en 10 december negen releases uit.

Bron: https://github.com/Asymptote-Labs/agent-beacon/releases

**Weight Space Repair test eenvoudigere verklaringen voordat een model wordt aangepast.**

Het bètahulpmiddel controleert sjablonen, sampling en kwantisering voordat het een wijziging van de gewichten voorstelt. Een achtergehouden evaluatie moet een verbetering van minstens vijf punten laten zien voordat een aanpassing wordt geaccepteerd.

Bron: https://github.com/ayushh0110/Weight-Space-Repair

## Het lezen waard

**Anthropic test hoe acht agents een taak verdelen.**

In een coördinatie-experiment voerde een groep zonder passende taakverdeling elk verzoek slechts in 20 procent van de gevallen precies één keer uit. Het lab meldt dat korte instructies die rollen toewijzen het dubbele werk in zijn gecontroleerde opstelling verminderden.

Bron: https://www.anthropic.com/research/multi-agent-governance

**Theta leert van gewichten van neurale netwerken.**

Weight Space Labs trainde zijn model met drie miljard parameters op 50.000 netwerken. Een gereconstrueerde ResNet-50 haalde een top-1-nauwkeurigheid op ImageNet van 60,4 procent tegenover 76,3 procent voor het origineel, oplopend tot 67,4 procent na tien verfijningsstappen. Lezers op Hacker News vroegen zich af wat de reconstructie precies behoudt.

Bronnen: https://weightspacelabs.ai/theta/, https://news.ycombinator.com/item?id=50823377

**Twee essays stellen de vraag wie de volgende generatie versleuteling moet kiezen.**

Kai Williams en Timothy B. Lee onderzoeken hoe lang het duurt om breed uitgerolde cryptografie te vervangen. Een afzonderlijk essay betwist de rol van de Amerikaanse National Security Agency bij het kiezen van vervangers. Beide richten zich op besluiten die langer meegaan dan welke individuele modelrelease ook.

Bronnen: https://www.understandingai.org/p/the-ai-encryption-scare-explained, https://soghoian.net/blog/internet-needs-new-locks/

**Beeldbatches met gemengde resolutie verhogen de doorvoer, maar vertragen grote afbeeldingen.**

In een vLLM-Omni-test op één H200 duurde een stap met vier afbeeldingen 684,4 milliseconden in plaats van 793,1. De doorvoer steeg met ongeveer 6 procent, terwijl afbeeldingen van 1.536 pixels ongeveer 49,5 seconden kostten in plaats van 40,6.

Bron: https://vllm.ai/blog/2026-12-07-mixfusion

**IBM's CUGA start agents op basis van gebeurtenissen.**

Een demonstratie houdt GitHub in de gaten met een alleen-lezentoken. Controleren op wijzigingen duurde minder dan twee seconden zonder het model aan te roepen wanneer er niets was veranderd. De runtime ondersteunt tijdschema's en 42 ingebouwde webhooktriggers.

Bron: https://huggingface.co/blog/ibm-research/cuga-agents-that-wake-up

**Datasette draait Qwen lokaal via een Mac-plug-in.**

Simon Willison demonstreert een model van 2,7 GB en een model van 58,8 GB die offline vragen kunnen beantwoorden en dashboards kunnen bouwen. Zijn demonstratie bevat geen vergelijkende metingen van snelheid of nauwkeurigheid.

Bron: https://simonwillison.net/2026/Dec/9/running-local-llms/

## Hacker News

**Lezers op Hacker News debatteren over waarom AI-bestuurders om regulering vragen.**

Een discussietak met 331 reacties onderscheidde drie mogelijke motieven: de regels zo vormgeven dat gevestigde partijen worden bevoordeeld, oprechte bezorgdheid en marketing. Deelnemers vroegen welk bewijs ze van elkaar zou kunnen onderscheiden.

Bron: https://news.ycombinator.com/item?id=50822944

**Anneal verbindt Rust-programma's met bewijzen in Lean 4.**

De beheerder beschrijft hoe de tussenrepresentatie van Rust wordt geëxtraheerd en hoe aannames ter inspectie worden vastgelegd. Gebruikers moeten nog steeds vertrouwen op de beschrijving van de Rust-semantiek door het project en op de compilerbackend.

Bronnen: https://news.ycombinator.com/item?id=50818064, https://github.com/google/anneal

**Claude-teams kunnen artifacts bekijken die collega's hebben gedeeld.**

Met Explore kan een collega een gedeelde artifact uitvoeren of een privékopie maken. Volgens Anthropic maakten teams bij Klaviyo er dit jaar meer dan 7.000 aan. De bèta staat standaard uit voor Enterprise, en de openbare pagina is niet beschikbaar in de EU en het Verenigd Koninkrijk.

Bronnen: https://news.ycombinator.com/item?id=50829443, https://claude.com/resources/articles/explore-artifacts

**Lezers bespreken wat omstreden trainingsdata betekenen voor een voltooid model.**

Een discussie op Hacker News stelt de vraag hoe de verantwoordelijkheid voor het verkrijgen van boeken moet worden beoordeeld en wat daaruit volgt voor een model dat erop is getraind. De discussiedraad linkt naar een samenvatting op sociale media. De bewering daarin over goedkeuring door een bestuurder mist een gerechtelijk stuk in het gelinkte materiaal.

Bronnen: https://news.ycombinator.com/item?id=50826766, https://twitter.com/i/trending/2130681329087906197

## YouTube

**Phillip Isola legt uit hoe het voorspellen van tokens een model kan voorbereiden op nieuwe taken.**

Machine Learning Street Talk presenteert de uitleg van de MIT-onderzoeker over Neural Thickets. Het Engelstalige fragment beschrijft hoe een kleine wijziging in gewichten een oplossing voor een specifieke taak kan bereiken. De beschrijving geeft geen experimentele cijfers.

Bron: https://www.youtube.com/watch?v=ytemKIdw3jk

**Stanford verbindt Q-learning met het trainen van taalmodellen.**

In college zeven van CS230 beweegt Kian Katanforoosh van de Bellman-vergelijking en Atari naar beleidsgradiënten (policy gradients) en verifieerbare beloningen. Het Engelstalige college behandelt een taalmodel als een beleid voor het kiezen van acties.

Bron: https://www.youtube.com/watch?v=B2PKxZvy8L8

**Een wiskundige vraagt zich af waar ongepubliceerde ideeën blijven na een chat.**

Paul Lessard betoogt dat het vragen aan een commercieel model of een resultaat al bekend is, een ongepubliceerd idee kan prijsgeven. Zijn Engelstalige lezing pleit ervoor wiskundige kennis openbaar beschikbaar te houden.

Bron: https://www.youtube.com/watch?v=RDgVafTlQAk

**Barack Obama bespreekt toezicht op AI met Ezra Klein.**

Het Engelstalige interview gaat bij 28:24 in op het afremmen van de ontwikkeling, bij 33:55 op regulering en bij 39:12 op mogelijke gedeelde belangen met China. De rest loopt uiteen van vertrouwen in de overheid tot gezondheidszorg.

Bron: https://www.youtube.com/watch?v=yIUOejRifIQ

**Hard Fork volgt een chatbot in het datingleven van een New Yorker.**

Verslaggever Kashmir Hill beschrijft een man die AI gebruikte om een profiel te herschrijven, dates te plannen en gesprekken te analyseren die hij heimelijk had opgenomen. Het Engelstalige fragment onderzoekt de privacy van mensen die nooit voor het hulpmiddel hebben gekozen.

Bron: https://www.youtube.com/watch?v=wT7hXcFK4r4

**Bill Gates zegt dat hij de ontwikkeling van AI zou afremmen.**

In een Engelstalig fragment van The Economist bespreekt Gates het tempo van de ontwikkeling met Zanny Minton Beddoes. De bijbehorende beschrijving noemt geen mechanisme voor die vertraging.

Bron: https://www.youtube.com/watch?v=4arwI3vyjyM

**Slowaakse artsen raden ouders speelgoed met ingebouwde AI af.**

De Slowaakse video van Denník N bericht over een gezamenlijk advies van kinderpsychiaters en kinderartsen. De beschrijving geeft hun conclusie zonder in te gaan op het onderliggende bewijs.

Bron: https://www.youtube.com/watch?v=tx68E6-AuOQ

**Een Tsjechische discussie stelt zich relaties in 2050 voor.**

Petr Koubský schuift aan bij Potetovaná duše om te bespreken welke ideeën over toekomstige relaties al bestaan en welke tot sciencefiction behoren. De beschrijving laat de rol van AI-metgezellen open.

Bron: https://www.youtube.com/watch?v=h9zlSohrJoE

## In het kort

**OpenAI voert waarschuwingen en accountpauzes in bij gesprekken die wijzen op een risico op geweld.**

Het bedrijf meldt in een vergelijking tijdens de uitrol 43 procent minder berichten die wijzen op risico voor anderen bij accounts die de bescherming gebruiken. Het bedrijf gaf geen percentage fout-positieven. Zijn partner Moonshot is een non-profitorganisatie op het gebied van veiligheid.

Bron: https://openai.com/index/violence-interventions-in-chatgpt

**404 Media verkrijgt presentatieslides achter een veelherhaald droneverhaal.**

Het medium verkreeg materiaal van de Amerikaanse luchtmacht na een drie jaar durend verzoek tot openbaarmaking. De luchtmacht had het verhaal uit 2023 omschreven als een gedachte-experiment. Het nieuw vrijgegeven materiaal biedt lezers een bron waaraan zij de navertelling kunnen toetsen.

Bron: https://www.404media.co/this-is-the-air-force-ai-presentation-that-caused-a-national-freakout/

**De Britse regering stelt een wettelijke verdedigingsgrond voor beveiligingsonderzoek voor.**

Het *National Cyber Action Plan*, ontwikkeld met meer dan 500 bedrijven, stelt ook gerechtelijke bevelen voor die verdachte hackers vóór een veroordeling beperkingen opleggen. Het gaat om hervormingsvoorstellen van de regering.

Bronnen: https://www.gov.uk/government/news/security-minister-issues-call-to-action-at-a-moment-of-national-reckoning-on-cyber-security-as-government-launches-national-cyber-action-plan, https://www.theregister.com/security/2026/12/09/uk-plans-new-powers-to-keep-suspected-hackers-on-a-tight-leash/5315534
