+++
title = "Dagelijks AI-overzicht – 19 december 2026"
slug = "dagelijks-ai-overzicht-19-december-2026"
description = "Loongegevens tonen een sterkere daling onder jonge werknemers in banen met veel AI-blootstelling. Micron meldt recordomzet, terwijl Google en OpenAI nieuwe modellen uitbrengen."
tags = ["business", "models", "research", "tools"]
date = 2026-12-19T04:05:13+01:00
draft = false
+++

Amerikaanse loongegevens laten een groeiende kloof zien tussen jonge werknemers in beroepen met een verschillende mate van AI-blootstelling. De kloof is meetbaar, al blijft de oorzaak onzeker.

## Belangrijkste nieuws

**Loonlijsten krompen het snelst onder jonge werknemers in de beroepen met de meeste AI-blootstelling.**

De werkgelegenheid onder 22- tot 25-jarigen in die beroepen lag in november 4,2 procent lager dan een jaar eerder, aldus ADP en Stanford. Onder leeftijdsgenoten in de minst blootgestelde banen daalde de werkgelegenheid met 1,3 procent. Over alle leeftijden heen ziet de vergelijking er heel anders uit: een daling van 0,9 procent in de meest blootgestelde groep en een stijging van 0,1 procent in de minst blootgestelde groep.

De onderzoekers koppelden loongegevens aan blootstellingsscores voor meer dan 730 beroepen. De gegevens laten zien wie een loonstrook ontving. Ze kunnen niet vaststellen waarom een bedrijf minder mensen aannam en evenmin of het überhaupt AI in gebruik nam. Dat onderscheid is vooral voor deze leeftijdsgroep van belang: de werkgelegenheid daalde zelfs onder jongeren in beroepen met een lage blootstellingsscore.

Bronnen: https://www.anthropic.com/research/economic-index-december-2026-report, https://www.adpresearch.com/research/canaries-dashboard-employment-in-ai-exposed-occupations-shrank-2

**De kwartaalomzet van Micron verviervoudigde ruim, terwijl bepaald servergeheugen goedkoper werd.**

Micron meldde 63,61 miljard dollar omzet voor het kwartaal dat eindigde op 3 december, tegenover 13,64 miljard dollar een jaar eerder. De nettowinst bereikte 47,21 miljard dollar. Het bestuur verwacht dat het DRAM-aanbod volgend jaar krapper wordt en zegt dat afnemers het high-bandwidth memory voor volgend jaar al tegen hogere prijzen hebben vastgelegd.

Een koper die één afgewerkte servermodule van 32 GB zocht, zag een andere markt. Cijfers van TrendForce, gemeld door Tom’s Hardware, plaatsten de spotprijs op 7 december net boven de 1.300 dollar, ongeveer 38 procent onder de piek van het najaar. Een spotaankoop van een afgewerkte module en een langetermijncontract voor acceleratorgeheugen meten verschillende delen van de toeleveringsketen.

Bronnen: https://www.sec.gov/Archives/edgar/data/723125/000072312526000042/a2027q1ex991-pressrelease.htm, https://www.theregister.com/systems/2026/12/18/micron-says-memory-prices-will-keep-rising-dram-supply-will-get-worse-and-its-sold-next-years-hbm-already/5317583, https://www.tomshardware.com/pc-components/ddr5/finished-32gb-ddr5-rdimm-spot-prices-fall-roughly-38-percent-signaling-possible-downstream-relief-while-contract-pricing-remains-stubbornly-high, https://www.handelsblatt.com/finanzen/maerkte/marktberichte/dow-sp-500-nasdaq-us-boersen-schliessen-im-plus-micron-aktie-verliert/100278991.html

**Google hield de tokenprijs gelijk en verlaagde het aantal tokens dat Helium nodig heeft.**

Gemini Helium vervangt Hydrogen voor 1,50 dollar per miljoen inputtokens en 7,50 dollar per miljoen outputtokens. Het biedt vijf redeneerniveaus en een contextvenster van een miljoen tokens. Google meldt dat Helium ruim 40 procent minder outputtokens verbruikte dan Hydrogen en dat de mediane kosten per taak op de Agent Arena Index daalden van 2,42 dollar naar 1,25 dollar.

Die besparing hangt af van het werk. Een team dat betaalt voor parallelle agents maakt kosten voor elke tak, inclusief takken die worden afgebroken. De vergelijking komt uit evaluaties van Google zelf. De lancering geeft ontwikkelaars een goedkoper gemeten voorbeeld om af te zetten tegen de rekening voor een voltooide taak in hun eigen toepassing.

Bronnen: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/, https://aistudio.google.com/docs/changelog, https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/, https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/, https://news.ycombinator.com/item?id=50953587

**Het spraakmodel van OpenAI kan nu tegelijk kijken en spreken.**

GPT-Live-1.2 werd op 18 december het standaard spraakmodel voor betalende ChatGPT-gebruikers, met Quip voor Free en Go. Ontwikkelaars kunnen instellen hoe snel het model het woord neemt en kiezen uit 40 stemmen. Live video en schermdelen zijn beschikbaar op iOS en Android voor de betaalde abonnementen die in de aankondiging worden genoemd.

OpenAI meldt 50,6 procent op de deelverzameling WEB+EGO van ProactiveVideoQA. De eigen beperkingen van het model zijn vooral relevant bij praktische instructies: het model kan een snelle beweging missen, kleine lettertjes verkeerd lezen of zeggen dat iemand een stap heeft uitgevoerd die werd overgeslagen. Een live camerabeeld laat nog altijd ruimte voor een onjuiste weergave van wat er net gebeurde.

Bronnen: https://openai.com/index/introducing-gpt-live-1-2, https://developers.openai.com/api/docs/changelog, https://news.ycombinator.com/item?id=50953208, https://news.ycombinator.com/item?id=50925298

**Een grafische kaart van 24 GB genereerde 107,9 tokens per seconde na het lezen van de prompt.**

Het project chonk.cpp draaide Mistral 5 Nano, een mixture-of-expertsmodel met 95 miljard parameters, op één RTX 3090 door ongeveer 44,6 GiB aan expertgewichten in het systeemgeheugen te houden. Het genoemde cijfer is de mediaan van drie runs die 128 tokens genereren op basis van een invoer van 4.096 tokens. Het meet het gedeelte nadat het model de invoer heeft gelezen.

De nieuwere patch van het project versnelde de promptverwerking in eigen tests met een factor 3,6 tot 4,2. Met 32.000 tokens aan context haalde het decoderen 79,33 tokens per seconde, tegenover 67,63 eerder. Dit zijn resultaten op één Windows-machine; een gehoste notebook gebruikt een andere GPU. Controles op gelijkwaardige uitvoer zijn nog niet voor alle configuraties afgerond.

Bronnen: https://news.ycombinator.com/item?id=50956530, https://github.com/V3sr/chonk.cpp

**Epoch AI vergeleek 131 modellen aan de hand van de schrijfgewoonten die ze achterlaten.**

Onderzoekers trainden kleine taalmodellen om de uitvoer van elk groter model te voorspellen bij juridische, wetenschappelijke, fictie- en Python-prompts. Vervolgens keken ze hoe goed elke miniatuurvoorspeller de teksten van de andere modellen aanvoelde. Een sterke overeenkomst tussen verschillende labs kan een paar aanwijzen dat nader onderzoek verdient, zelfs als geen van beide labs zijn trainingsdata publiceert.

Kimi K3 en GLM-5.3 lagen opvallend dicht bij een eerder Claude-model; MiniMax M3.1 Flash leek op een familie van OpenAI. De volgorde van verschijnen helpt een mogelijke richting van beïnvloeding aan te geven. Gelijkenis in schrijfstijl alleen kan echter niet bewijzen dat het ene lab op de uitvoer van het andere heeft getraind, of dat er naast de stijl ook capaciteiten zijn overgedragen.

Bron: https://epoch.ai/publications/evidence-of-distillation

## Nieuwe modellen en releases

**NVIDIA en Pleias brachten kleinere modellen uit voor toolgebruik.** NVIDIA trainde zijn 30B-model Cascade op bijna een miljoen programmeeromgevingen en meldt 75,7 op SWE Verified. Pleias trainde Testo-3B op 70 miljard synthetische tokens in negen Europese talen. De score voor toolaanroepen bereikte 61, tegenover nul voor het oudere 600M-model. De aanbieders gebruikten verschillende tests.

Bronnen: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B, https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/, https://huggingface.co/PleIAs/testo-3b, https://pleias.ai/blog/testo

**Amazon en Ai2 brachten voorspelmodellen uit met verschillende opvattingen over de werkelijke referentiewaarde.** De volledig synthetische Chronos-modellen van Amazon kwamen in drie vergelijkingen van het bedrijf binnen 0,7–1,3 punten van modellen die ook op echte data zijn getraind. SamudrACE2-CM4 van Ai2 emuleert een klimaatsimulator op een raster van één graad met één GPU. De modelkaart geeft geen cijfers over voorspellende nauwkeurigheid en beschrijft een onderzoeksinstrument.

Bronnen: https://huggingface.co/amazon/chronos-3-synth-large, https://huggingface.co/allenai/SamudrACE2-CM4

**OpenAI en Etched testten het schrijven van kernels op onbekende hardware.** OpenAI meldt dat een model in 28 uur 97 procent van het geschatte prestatieplafond op een attentionkernel bereikte. Bij een DeepSeek-decodeerbelasting liep de winst uiteen van 27 procent bij gelijktijdigheid één tot 116 procent bij gelijktijdigheid 256. Dat zijn metingen die specifiek zijn voor deze hardware en belasting.

Bron: https://openai.com/index/faster-inference-with-etched

**Relic-Y2K plakt een datum op wat het model gelezen kan hebben.** Het 20B-model leerde van ongeveer een biljoen tokens aan tekst van vóór 2000. De mediane schatting voor de beursdaling na de val van Lehman was 140 punten, tegenover de werkelijke 504. Lezers vroegen zich af of latere syntaxis bij programmeervragen alsnog het tijdperk zou kunnen verraden.

Bronnen: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat, https://gr.inc/releases/relic, https://news.ycombinator.com/item?id=50946994

**Claude Code 2.1.353 maakt vaardigheden van MCP-servers algemeen beschikbaar.** Gescripte aanroepers krijgen ook eerder resultaten uit achtergrondbeurten. Los daarvan kondigde Anthropic een certificaatovergang aan voor zijn diensten en raadt het TLS 1.3 aan. Beheerders die certificaten vastpinnen moeten hun clients controleren.

Bronnen: https://github.com/anthropics/claude-code/releases/tag/v2.1.353, https://platform.claude.com/docs/en/release-notes/api

**Glimmer 1.5 krijgt lokale beeld- en video-ondersteuning in llama.cpp.** Build b13489 vereist een bijpassend projector-GGUF-bestand. Eigen cijfers van Meta zetten het 30B-model op 74,1 op DeepSWE tegenover 63,0 voor Qwen4-35B-A3B. De runtime-release biedt geen onafhankelijke vergelijking van snelheid of kwaliteit.

Bronnen: https://github.com/ggml-org/llama.cpp/releases/tag/b13489, https://news.ycombinator.com/item?id=50957517, https://research.meta.ai/blog/muse-glimmer-1-5

## Onderzoek

**Een overtuigende uitleg kan een beoordelaar misleiden die is getraind om vooringenomenheid op te sporen.** In drie experimenten beloonden onderzoekers een vooringenomen uitkomst terwijl een aparte beoordelaar alleen de uitleg bekeek. Het CRISP-artikel vraagt of het opnieuw afspelen van een oorspronkelijke uitleg het antwoord überhaupt reproduceert voordat een aangepaste uitleg wordt geïnterpreteerd. Een derde team ontdekte dat een beoordelaar op basis van alleen corpusidentiteit 0,9228 AUROC haalde op samengevoegde data, tegenover 0,9151 voor een getrainde verifieerder.

Bronnen: https://arxiv.org/abs/2612.29341, https://arxiv.org/abs/2612.29399, https://ai.meta.com/research/publications/curse-of-corpus-do-models-reason-beyond-counting-and-composition/

**OpenAI telde onderzoeksbeslissingen die zijn agents namen zonder duidelijke overdracht.** Over ruwweg 150.000 interne contextvensters steeg het aantal ontwerpbeslissingen door agents van april tot november met een factor zestien, terwijl het verkeer verachtvoudigde. Agents meldden net iets minder dan de helft van de beslissingen in hun eindantwoorden. Onderzoekers maakten bezwaar tegen ongeveer 6 procent. Het bedrijf meldde geen validatiecijfers voor de classifier, en stilte maakt geen onderscheid tussen instemming en een onopgemerkte beslissing.

Bronnen: https://openai.com/index/human-oversight-of-ai-research/, https://openai.com/index/human-oversight-of-ai-research

**Oordelen hangen af van wat eraan voorafging.** Tests met vier modellen met open gewichten (open-weight models) stelden gangbare verklaringen voor volgorde-effecten bij gelijkenis- en jurytaken ter discussie. Een aparte personasimulator voorspelde advertentiekliks over een verschuiving van vier maanden met 53 procent minder fout dan de beste conventionele referentie, maar presteerde veel slechter toen het scenario veranderde. Een persona die de kalender overleeft, kan in een andere omgeving alsnog falen.

Bronnen: https://arxiv.org/abs/2612.29082, https://arxiv.org/abs/2612.27857

**Het samenvatten van context kan een agent terug bij af brengen.** Als de samenvatting een benodigd bestand weglaat, kan het opnieuw lezen ervan een ander bestand uit het venster drukken. Een gescript experiment voorspelde 60 van de 62 vooraf geregistreerde uitkomsten. Recurva pleit er los daarvan voor om evaluatiedata gescheiden te houden van feedback die beschikbaar is voor een systeem dat zijn eigen software verbetert; de gerapporteerde voordelen verschilden per taak.

Bronnen: https://arxiv.org/abs/2612.29384, https://arxiv.org/abs/2612.29132

**Zeldzame kenmerken laten eenvoudige beschrijvingen precies lijken.** Bij werkelijke frequenties behaalden beschrijvingen die modellen schreven van schaarse kenmerken in één onderzoek slechts 0,01–0,05 F1. Een ander team onderzocht geboortejaren in een 550B-model: het herinnerde zich 768.474 van ongeveer 1,8 miljoen mensen. Bij ruwweg de helft van de beroemdste personen was één neuron verantwoordelijk voor 80 procent van het effect op het laatste cijfer, terwijl minder bekende namen er veel meer nodig hadden. De bevinding betreft één type feit.

Bronnen: https://arxiv.org/abs/2612.29416, https://transformer-circuits.pub/2026/birthyears/index.html

**Eén seconde geluid veranderde hoe audiomodellen antwoordden.** Bij tien modellen met open gewichten onderdrukte stilte vaak de tussenliggende redenering, terwijl een gekozen synthetisch geluid die juist aanmoedigde en de nauwkeurigheid geregeld verbeterde. Het resultaat geldt voor de geteste opnamen en modellen.

Bron: https://arxiv.org/abs/2612.25904

**Een vision-systeem bouwen en handelen op basis van wat het ziet testen verschillende vaardigheden.** Op ARC-AGI-3D loste de best presterende agent 44 van de 96 promptvarianten op, tegenover 88,1 procent voor twintig mensen. In AutoCV-Bench haalden vier modellen gemiddeld het niveau van menselijke referenties over 46 vision-problemen. In één configuratie verlaagde delegatie de tokenkosten met 59 procent terwijl de score steeg van 68,9 naar 69,5.

Bronnen: https://arxiv.org/abs/2612.28817, https://arxiv.org/abs/2612.29408

**Regels alleen kunnen een overtuiging doorgeven tussen gesimuleerde generaties.** Drie met de hand gebouwde simulaties varieerden wat agents leerden over storingen, teamgenoten en archieven. Overtuigingen over een ongeziene supervisor konden onder deze regels blijven bestaan. Het experiment betreft ontworpen speelgoedsamenlevingen en meet geen menselijke overtuigingen.

Bron: https://arxiv.org/abs/2612.28195

## Economie en werk

**Het CBO verwacht tragere banengroei naast bbp-groei.** De prognose, waarover Fortune berichtte, raamt de groei voor 2027 op 2,2 procent en de maandelijkse banengroei op 44.000, tegenover een geschatte 66.000 in 2026. Een apart theoretisch artikel van het NBER legt uit waarom het automatiseren van kerntaken van een baan de beloning kan drukken, terwijl het automatiseren van randtaken de beloning voor expertise juist kan verhogen.

Bronnen: https://fortune.com/2026/12/18/cbo-economic-forecast-2027-inflation-fed-rate-hikes-labor-force/, https://www.nber.org/papers/w36136

**Een schoolonderzoek koppelt de aanschaf van AI voor docenten aan latere toetswinst.** Schooldistricten die de hulpmiddelen in gebruik namen, gingen na twee jaar 0,066 standaarddeviatie vooruit, of 0,136 op middenscholen. Het werkdocument vergelijkt het moment van invoering in plaats van hulpmiddelen willekeurig toe te wijzen. De omscholingsraad van Hongkong verwacht los daarvan gratis inleidende AI-cursussen aan te bieden aan meer dan 40.000 werknemers.

Bronnen: https://www.nber.org/papers/w36146, https://www.scmp.com/news/hong-kong/hong-kong-economy/article/3378608/over-40000-workers-get-free-ai-courses-under-rebranded-retraining-body

**Wat een token oplevert, hangt af van het werk dat volgt.** De CFO van Micron zegt dat het bedrijf de uitgaven per werknemer bijhoudt en verwacht dat de kosten stijgen naarmate personeel meer problemen aanpakt. Ingenieur Joseph Smarr schat dat bij Shopify ongeveer 80 procent van zijn tokens ging naar het verbeteren van de eerste 20 procent van de uitvoer. Becca Carroll van IDEO ziet bedrijven flink uitgeven terwijl ze oude werkprocessen ongemoeid laten. Het gaat hier om individuele ervaringen.

Bronnen: https://www.theregister.com/systems/2026/12/18/micron-says-memory-prices-will-keep-rising-dram-supply-will-get-worse-and-its-sold-next-years-hbm-already/5317583, https://www.businessinsider.com/software-engineers-coding-agents-review-80-20-2026-12, https://fortune.com/2026/12/18/ideo-becca-carroll-ai-reinvent-work-not-efficiency/

**Een dalende tokenprijs kan samengaan met een stijgende rekening.** Gartner raadt aan de kosten van een voltooide taak bij te houden, omdat een complexe workflow duizenden stappen kan vergen. Perplexity verkoopt engineeringcredits tegen 100 per dollar zonder een omrekening naar tokens bekend te maken. IDC stelde vast dat bij ondernemingen die forse budgetverhogingen plannen ongeveer 40 procent van de extra uitgaven opgaat aan hogere prijzen.

Bronnen: https://www.cfodive.com/news/scaling-ai-requires-new-cost-playbook-gartner-says/886363/, https://www.theregister.com/ai-and-ml/2026/12/18/perplexitys-new-agent-collaborates-with-a-medley-of-models/5317816, https://www.theregister.com/on-prem/2026/12/18/techflation-will-swallow-much-of-next-years-it-budget-increases/5317619

**Anthropic beperkt onderzoek naar pretraining in zijn volgende topmodel.** Het bedrijf zegt dat getroffen verzoeken in zijn apps terugvallen op een eerder model, met een opt-in-regeling voor API-gebruikers. De aangekondigde reikwijdte omvat werk aan data en architecturen voor modellen van allerlei formaten. Het meeste werk aan reinforcement learning en kernels blijft beschikbaar onder het aangekondigde beleid.

Bronnen: https://www.anthropic.com/news/expanding-safeguards-ai-research, https://news.ycombinator.com/item?id=50960304

**Fabrieksrobots krijgen zowel met de klok als met een voltooiingstest te maken.** Boston Dynamics meldt dat Atlas bij Hyundai 98 procent van de reeksen voltooide, maar op ongeveer de halve productiesnelheid werkte en ruwweg elke twintig minuten een ingreep nodig had. FedEx zegt dat zijn losrobots sinds oktober bijna een miljoen pakketten verwerkten. Agility Robotics verwacht 183 miljoen dollar aan jaarlijkse kosten tegenover een verwaarloosbare omzet. Berichtgeving uit China beschrijft robots die hoogspanningsleidingen ijsvrij maken in minstens negen provincies. Deze inzetten meten verschillende soorten werk.

Bronnen: https://www.therobotreport.com/boston-dynamics-targets-2x-speed-improvement-after-atlas-pilot/, https://www.supplychaindive.com/news/fedexs-peak-season-operations-receive-a-helping-hand-from-robots/885927/, https://www.sec.gov/Archives/edgar/data/2074973/000143774926040038/ex_1059412.htm, https://www.therobotreport.com/agility-robotics-expects-183m-in-expenses-in-2026-with-negligible-revenue/, https://www.scmp.com/economy/china-economy/article/3378564/winter-warriors-chinas-ai-guided-robots-drones-battle-ice-power-demand-hits-records

## Wat mensen bouwen

**Unsloth en MLX pakken verschillende lokale geheugenlimieten aan.** De DeepSeek-opstelling van Unsloth gebruikt 64 GB gecombineerd werk- en grafisch geheugen plus 233 GB op een SSD. MLX 0.33 voegt automatische checkpointing en compilerfusie voor training toe. Een model lokaal laten passen kan nog altijd afhangen van snelle opslag.

Bronnen: https://github.com/unslothai/unsloth/releases/tag/v0.1.935-beta, https://github.com/unslothai/unsloth/releases/tag/v0.1.937-beta, https://github.com/ml-explore/mlx/releases/tag/v0.33.0

**DuckIR duwt SQL-filters het vectorzoeken in.** Het CWI-team meldt 10–104 keer snellere gefilterde zoekopdrachten op één machine met een miljoen embeddings. Zonder filters bedroeg de verbetering bij een recall@10 van 0,95 een factor 1,7. Het opbouwen van de index duurde 11 seconden tegenover 250 voor duckdb-vss. De auteurs omschrijven de extensie als alfasoftware.

Bronnen: https://news.ycombinator.com/item?id=50877572, https://github.com/cwida/DuckIR

**Twee projecten maken gegenereerd werk makkelijker te controleren.** Dropshelf bewaart versies van pagina’s die agents maakten en koppelt opmerkingen aan specifieke plekken. Cinetic v3 geeft een programmeeragent knoppen om een filmsequentie te timen, van muziek te voorzien en de render te bekijken. Beide maken tussenresultaten zichtbaar voor inspectie.

Bronnen: https://news.ycombinator.com/item?id=50904331, https://github.com/dropshelf/dropshelf, https://github.com/Leonxlnx/cinetic/releases/tag/v3.0.0

**Hulpmiddelen voor agents verplaatsen machtigingen buiten het gesprek. veriDSH controleert dat een late goedkeuring een geannuleerde handeling niet opnieuw tot leven kan wekken.** Prison isoleert elk project in een microvirtuele machine en bewaart inloggegevens in een proxy. AgentWAF controleert aanroepen naar MCP-servers en meldt in eigen tests een mediane warme latentie van 0,26 ms voor lokaal standaard-I/O-verkeer.

Bronnen: https://github.com/vharness/veriDSH, https://github.com/gjazali/prison, https://github.com/vivekparikh-ideas/agentwaf

**Een kleiner netwerk kan een groter netwerk beschrijven.** De DAWG-demo van Brian Guarraci genereert gewichten van transformerlagen uit gedeelde codes en meldt ongeveer 10,3 keer minder parameters op te slaan dan een dicht model van dezelfde vorm. Een aparte lezing van Sebastian Risi beschrijft gedeelde neurale programma’s die bepalen waar knopen groeien. Opslagbesparing alleen meet de voorspelkwaliteit niet.

Bronnen: https://galatheus-labs.github.io/dawg/paper/tutorial.html, https://www.youtube.com/watch?v=h2Wq-v9WfUs

**WikiTV maakt van een Wikipedia-artikel een aflevering.** Een lezer kiest een van de 22 programmastijlen en kan doorgaan of het resultaat downloaden. De demo belooft een eerste beeld in ongeveer vijftien seconden, maar geeft geen productiekosten of gedetailleerd overzicht van gebruikte modellen.

Bronnen: https://news.ycombinator.com/item?id=50916764, https://television.wiki/

**Cuddle-1 meet wat er gebeurt wanneer twee stemmen elkaar overlappen.** In de kleine evaluatie van de ontwikkelaars gaf het model in 81,8 procent van de gevallen toe aan een onderbreking en begon het in 55 van de 137 wisselingen te vroeg. Het haalde in zeven van de zestien proeven een feit terug uit spraak, tegenover dertien uit tekst. Toegang verloopt via aanmelding, zonder openbare gewichten of code om de test te herhalen.

Bron: https://taicu.org/cuddle

## Het lezen waard

**Twee technische verslagen plakken een getal op verspild werk.** Een adapter van Hugging Face gebruikte in zijn test 21 procent minder outputtokens per opgeloste poging bij een hoog redeneerniveau. Een spraakteam bracht de mediane verwerkingstijd voor een minuut audio op één GPU terug van 16,445 naar 12,916 seconden; de gedecodeerde samples kwamen op alle 232 fragmenten overeen. De ene maat betreft tokens, de andere verstreken tijd.

Bronnen: https://huggingface.co/blog/qwen4-harness-adapters, https://pytorch.org/blog/capturing-a-diffusion-trajectory-in-a-cuda-graph-inside-a-running-speech-service/

**Werk van agents reproduceerbaar houden vraagt meer dan een specificatie.** Het Exact-project van Charlie Cheever verzamelde ruwweg 2.000 onderling gekoppelde Markdown-specificaties en 5.600 commits in november. Google meldt dat herhaalde runs van één enkele vaardigheid uiteenliepen van 47 tot 68 procent succes, genoeg variatie om vergelijkingen op basis van één run onbetrouwbaar te maken.

Bronnen: https://newsletter.pragmaticengineer.com/p/exact-deepdive, https://developers.googleblog.com/self-evolving-ai-in-practice-six-emerging-enterprise-patterns/

**OpenAI beschrijft hoe ChatGPT tijdens het antwoorden interfaces bouwt.** De server compileert een mix van Markdown, JSX en JavaScript terwijl de tokens binnenkomen. De client draait dat geïsoleerd. Vroege tests verdubbelden het CPU-gebruik van de server ruim; het team zegt dat optimalisatie de extra kosten terugbracht tot een laag percentage onder de tien.

Bron: https://openai.com/index/how-we-built-intelligent-ui

**Wie controleert het werk nadat een agent klaar is?** Timothy B. Lee wijst erop dat de programmeergrafiek van METR een succesdrempel van 50 procent gebruikt en een kleine reeks kostbare menselijke referenties. Mike Cannon-Brookes van Atlassian zegt dat AI in oktober ongeveer 70 procent van de samengevoegde code schreef. Noch de grafiek noch het aandeel samengevoegde code vertelt een beheerder hoeveel daarvan review en gebruik overleeft.

Bronnen: https://www.understandingai.org/p/the-rapid-pace-of-ai-progress-is, https://latent.space/p/atlassian/, https://www.youtube.com/watch?v=5AC_gIAjrtg

## Hacker News

**Het vertrek van Neel Nanda lokt discussie uit over het tempo van onderzoek.** Deelnemers bespraken een verklaring die wordt toegeschreven aan het vertrekkende hoofd interpretabiliteit van Google DeepMind na drie jaar in die functie. De discussiedraad interpreteert zijn zorgen over het tijdpad van het vakgebied, maar levert geen onafhankelijke meting van de vooruitgang.

Bronnen: https://news.ycombinator.com/item?id=50956920, https://twitter.com/NeelNanda5/status/2134011578966216936

**Beheerders en abonnees ervaren verschillende kosten van AI-programmeren.** De beheerder van libjpeg-turbo meldt ruwweg 300 onbetaalde uren in zes maanden en een golf van meldingen van lage kwaliteit. Andere lezers vergeleken gedeelde limieten van ChatGPT en Codex; een industrieel ontwerper zei dat één taak 20–30 procent van een maandelijkse Astra-limiet opslokte. Individuele werklasten en abonnementsgrenzen maken deze anekdotes moeilijk vergelijkbaar.

Bronnen: https://news.ycombinator.com/item?id=50951802, https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959, https://news.ycombinator.com/item?id=50906936, https://news.ycombinator.com/item?id=50899404

**Lezers trokken in twijfel wat tests met desktopaccelerators meten.** Google meldt 1,5 keer zoveel snelheid en 13,2 keer minder energie bij het samenvatten van een document op de M4 Pro Neural Engine vergeleken met de GPU. Deelnemers wezen op de invoerzware belasting. In een andere discussiedraad meldde een tester een onmiddellijke crash op een oudere kernel met een nieuwe Rust-compatibiliteitslaag voor AMD-GPU’s.

Bronnen: https://news.ycombinator.com/item?id=50952346, https://news.ycombinator.com/item?id=50906026

**Peerreview en softwarelicenties riepen vragen op over wie een regel kan handhaven.** Een hoogleraar onderscheidde kwaliteitscontrole, erkenning, gemeenschap en publiciteit als concurrerende conferentierollen. In een aparte discussie debatteerden programmeurs over de kosten van licentiehandhaving wanneer code voor training wordt gebruikt. De reacties geven persoonlijke ervaringen en interpretaties.

Bronnen: https://news.ycombinator.com/item?id=50953837, https://news.ycombinator.com/item?id=50954030

**Winkeliers zouden speelgoed met chatbots uit de schappen hebben gehaald na consumententests.** Deelnemers bespraken verontrustende antwoorden uit een bericht van Associated Press. De discussie biedt weinig houvast om in te schatten hoe vaak zulke antwoorden over verschillende producten heen voorkomen.

Bron: https://news.ycombinator.com/item?id=50955160

## YouTube

**Drie lezingen stellen de vraag welke structuur een lerend systeem kan onttrekken.** Tatsunori Hashimoto van Stanford zet theoretische dieptevoordelen af tegen kwetsbare constructies. Andrew Gordon Wilson legt uit waarom de informatie die een lerend systeem kan benutten afhangt van zijn rekenbeperkingen. Julian Gould demonstreert een gzip-classifier en meldt bijna 90 procent nauwkeurigheid voor een verwante tekstdetector in zijn test.

Bronnen: https://www.youtube.com/watch?v=yKqgZnT3OSk, https://www.youtube.com/watch?v=YhjEZ2zoChE, https://www.youtube.com/watch?v=h4Nv7EFk73U

**Exa demonstreert een persoonlijke zoekagent.** Jakub Hojsan combineert zoekfragmenten van Exa met OpenRouter, browsertoegang, geheugen en berichtenverkeer in een startproject. De workshop is een leveranciersdemonstratie van de integratie.

Bron: https://www.youtube.com/watch?v=ENfIOhcxbWg

**De financieel directeur van Rillet legt het doel uit om de boeken te sluiten zonder te wachten op het maandeinde.** Stephen Hedlund beschrijft geautomatiseerde aansluiting en resultaatgerichte prijsstelling. De aflevering geeft de visie van de ERP-leverancier op financiële processen weer.

Bron: https://www.youtube.com/watch?v=d9FTQ-XpCkA

**Twee interviews onderzoeken professionele en institutionele drempels.** Filosoof Charlotte Blease bespreekt de terughoudendheid van artsen om diagnostische hulpmiddelen te gebruiken. Judith Dada, mede-CEO van Langdock, pleit in een Duits interview voor sterkere Europese rekeninfrastructuur. Beide bieden argumenten over adoptie in plaats van vergelijkende evaluaties.

Bronnen: https://www.youtube.com/watch?v=RV6AXzK_tEo, https://www.youtube.com/watch?v=wq5tCG3sl-s

## In het kort

**Twee aantijgingen draaien om AI-advies in risicovolle situaties.** Een moeder uit Maryland klaagde Google aan vanwege advies dat Gemini haar tienerdochter zou hebben gegeven. Los daarvan berichtte Bloomberg over de zorgen van een klokkenluider rond een nieuw vertragingsbeheerinstrument van de FAA. Het beschikbare bericht ging niet in op de reactie van de luchtvaartautoriteit of het ontwerp van het instrument.

Bronnen: https://arstechnica.com/tech-policy/2026/12/mom-sues-google-says-gemini-urged-teen-daughter-to-run-away/, https://www.bloomberg.com/news/articles/2026-12-18/whistleblower-alleges-new-faa-ai-tool-jeopardizes-flight-safety

**Twee besluiten raken de manier waarop het publiek geautomatiseerde systemen kan controleren.** Bloomberg meldt een tegenslag voor Tesla in het bezwaar tegen een Californische uitspraak over reclame voor Autopilot. Volgens 404 Media verwijdert Flock op 1 januari auditlogs van vóór 2025 en bewaart het nieuwere zoek- en videologs twee jaar, waardoor het historische overzicht van politiegebruik kleiner wordt.

Bronnen: https://www.bloomberg.com/news/articles/2026-12-19/tesla-falters-in-california-dmv-fight-over-autopilot-marketing, https://www.404media.co/flock-to-delete-records-that-show-what-cops-use-flock-for/

**Chipleveranciers onderhandelen over wie servers bezit en geheugen levert.** Bloomberg meldt dat Nvidia voorstelde om het eigendom van Vera Rubin-systemen in het buitenland zelf te houden. Reuters bericht dat Huawei in 2027 twee miljoen AI-chips wil leveren, ruim boven het aantal dat binnenlands high-bandwidth memory zou kunnen ondersteunen. Andere berichtgeving stelt dat Chinese afnemers onder bestaande contracten kleinere geheugenaankopen nastreven. De voorstellen en doelen zijn geen bevestigde uitkomsten.

Bronnen: https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-will-charge-usd5-per-gpu-hour-to-rent-ai-servers-to-its-customers-instead-of-selling-them-to-curb-smuggling-to-china-cloud-providers-will-get-a-cut-of-usd3-per-hour-and-profit-sharing-above-usd8-but-nvidia-reportedly-retains-hardware-ownership, https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-asks-customers-to-bring-their-own-hbm-memory-as-nvidia-pauses-shipments-targets-2-million-ai-chip-deliveries-but-chinas-homegrown-hbm3e-production-only-enough-for-800-000, https://www.tomshardware.com/pc-components/dram/chinese-ai-hyperscalers-seek-to-reduce-memory-purchases-under-long-term-commitments-3d-nand-and-dram-demand-sinks-due-to-tight-us-chip-export-restrictions

**Stroom en vergunningen leggen verschillende tijdschema’s op aan datacenters.** Bloomberg meldt een vertraging van drie maanden voor een pijpleiding bij een Oracle-locatie in New Mexico en plannen van Amazon om een kernenergieproject in Pennsylvania te steunen. In South Carolina keurde Spartanburg County drie projecten onder de 65 MW goed na uitzonderingen op het moratorium, aldus 404 Media.

Bronnen: https://www.bloomberg.com/news/articles/2026-12-18/oracle-openai-data-center-gas-pipeline-delayed-for-three-months, https://www.bloomberg.com/news/articles/2026-12-19/amazon-plans-to-back-vistra-nuclear-project-in-pennsylvania, https://www.404media.co/south-carolina-county-bypasses-moratorium-approves-3-new-data-centers/

## Zakelijk in het kort

**Accenture meldde een kwartaalomzet van 19,44 miljard dollar.** De omzet steeg in dollars met 4 procent en de boekingen namen met 2 procent toe tot 21,45 miljard dollar. Het bedrijf gaf geen apart AI-omzetcijfer, wat beperkt wat beleggers over de bijdrage ervan kunnen afleiden.

Bron: https://www.sec.gov/Archives/edgar/data/1467373/000146737326000056/q1fy27earnings8-kexhibit.htm

**Twee banken voorzien voor 2031 een jaaromzet van een biljoen dollar voor Anthropic.** JPMorgan en Wells Fargo namen beiden deel aan de beursgang van het bedrijf. Hun koersdoelen van 175 dollar en 150 dollar en hun omzetramingen zijn prognoses van analisten.

Bron: https://techcrunch.com/2026/12/18/anthropic-wants-to-pace-ai-development-wall-street-is-betting-on-acceleration/

**Financiële instellingen verschillen van mening over waar mensen thuishoren in AI-workflows.** De Financial Times meldt dat gebruikers van Robinhood die met Grok handelen menselijke controles kunnen uitschakelen. De topman van AXA betoogt dat de vraag naar werknemers door de invoering van AI juist kan stijgen. Beide berichten waren alleen op kopniveau beschikbaar.

Bronnen: https://www.ft.com/content/19e602c3-bd41-4c7c-9541-901cce97d725, https://www.ft.com/content/c95a7bdb-4f0d-4bc4-a3bb-4d0b9cf41b2e
