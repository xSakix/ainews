+++
title = "Dagelijks AI-overzicht – 6 december 2026"
slug = "dagelijks-ai-overzicht-6-december-2026"
description = "Vijftien bedrijven die door AI worden gerund, draaien in 77 uur verlies, Amerikaanse werkgevers noemen AI bij 20.992 ontslagen in november en een team uit Barcelona brengt modellen uit waarvan de redeneertaal kan worden gekozen."
tags = ["agents", "business", "models", "research"]
date = 2026-12-06T03:57:38+01:00
draft = false
+++

## Belangrijkste nieuws

**Amerikaanse werkgevers noemden AI bij 20.992 geplande ontslagen in november, ruim 16 keer het aantal van oktober.** Challenger, Gray & Christmas registreerde in totaal 75.321 aangekondigde ontslagen, waarmee AI goed was voor 28 procent van het maandtotaal. De tracker telt openbare verklaringen van bedrijven en topbestuurders en meet dus de redenen die werkgevers opgeven, geen causaal verband.

Een OESO-enquête wijst op een kleinere impact. Onder ruim 8.000 werkgevers in 13 landen zei ongeveer 11 procent van de bedrijven die AI inzetten dat zij het personeelsbestand hadden verkleind, maar slechts ongeveer 1 procent noemde AI een belangrijke factor. Van de werkgevers die AI-gerelateerde ontslagen meldden, zei 47 procent dat starters harder werden geraakt. Beide bronnen leunen op zelfrapportage.

Bronnen: https://www.cfodive.com/news/ai-related-job-cuts-resurge-november-layoffs/876337/, https://www.oecd.org/en/publications/the-employment-impact-of-ai_2d7de510-en.html

**Geen enkel van de 15 bedrijven die door AI-modellen werden gerund, maakte in 77 uur winst.** Andon Labs gaf Claude Fable 5.2, GPT-6.2 Astra en Gemini 4 Neon elk vijf echte Amerikaanse bedrijven, 1.000 dollar aan kapitaal, een bankrekening, Stripe en Google Ads. Astra verloor gemiddeld 89 dollar per bedrijf en boekte geen enkele verkoop; Fable verloor 203 dollar bij 11 verkopen en 698 dollar omzet; Neon verloor 256 dollar met één verkoop.

Alle 12 betaalde bestellingen werden geleverd. De test duurde iets meer dan drie dagen, gebruikte vijf bedrijven per model en kon klantbehoud, zoekposities of merkvertrouwen niet meten. Andon Labs verkoopt evaluaties voor bedrijven die door agents worden gerund, en de uiteenlopende interpretaties van een 24-uursklantregel door de modellen beïnvloedden het resultaat eveneens.

Bron: https://andonlabs.com/evals/mmm-bench

**BSC bracht kleine modellen uit waarvan de redeneertaal los van de prompt kan worden gekozen.** SwitchXL-Think past finetuning toe op SmolLM3-3B en OpenThinker3-7B, zodat een `think_lang`-argument Engels, Frans, Duits, Italiaans of Spaans kiest voor het redeneerspoor, terwijl het antwoord de taal van de prompt volgt. Voor de training werden ongeveer 99.000 voorbeelden gebruikt, afgeleid van grofweg 4.000 prompts.

Het Barcelona Supercomputing Center noemt de release een proof of concept op basis van uitsluitend SFT. Volgens de modelkaart presteert het 3B-model slechter dan de oorspronkelijke SmolLM3-3B en worden er geen benchmarkscores vermeld. De Apache-2.0-licentie geldt voor de SmolLM3-versie; de twee modelkaarten moeten voor hergebruik afzonderlijk worden gecontroleerd.

Bronnen: https://huggingface.co/BSC-LT/SwitchXL-Think-SmolLM3-3B, https://huggingface.co/BSC-LT/SwitchXL-Think-OpenThinker3-7B

**Basalt-recepten draaien Qwen4-35B-A3B van een RTX 5060 Ti met 16 GB tot een RTX PRO 6000 met 96 GB.** De open configuraties zijn gericht op Blackwell-GPU's en publiceren benchmarkgegevens met SHA-256-bewijzen. De auteurs melden ongeveer 585 tokens per seconde voor één stroom op een RTX 5090, grofweg 493 op een RTX PRO 6000 en 104 tot 124 op een RTX 5060 Ti met 16 GB.

Het gaat om decodeertests die de auteurs zelf uitvoerden; ze bevatten denktokens en meten de antwoordkwaliteit niet. De README vermeldt dat verschillende cijfers op oudere engine-commits zijn gemeten en nog niet zijn herhaald. De code valt onder de MIT-licentie en het modelpakket gebruikt Apache 2.0.

Bron: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4

**Het doorzoeken van een ruw gebeurtenislogboek versloeg in een benchmark van een leverancier verschillende gespecialiseerde geheugenproducten voor agents.** Hatchery meldt een nauwkeurigheid van 85,7 procent op 600 DolphinBench-taken tegen kosten van 4,73 dollar met SQL en FTS5 op onveranderlijke logboeken. Graphon behaalde 84,0 procent voor 11,84 dollar, terwijl Mem0 uitkwam op 70,7 procent voor 96,21 dollar.

Dezelfde aanpak scoorde 79,8 procent op LongMemEval V2, onder een systeem voor transcriptzoekopdrachten met 81,2 procent. Hatchery verkoopt evaluatiediensten en promoot zijn Tardigrade-bibliotheken; sommige vergelijkingen zijn door het bedrijf zelf gerapporteerd, prompts werden afgestemd op 20 vragen en zoeken per query voegt vertraging toe. Het voorgestelde geheugenontwerp met drie lagen is niet geïmplementeerd.

Bron: https://hatchery.build/blog/the-bitter-lesson-for-agent-memory

## Nieuwe modellen en releases

**NVIDIA publiceerde FailureGen, een Cosmos3-Nano-checkpoint voor het genereren van video's van falende robots.** Het bestrijkt drie vaste bewegingen op een tweearmige YAM-robot: iets laten vallen bij het overgeven, misgrijpen bij het oppakken en wegglijden bij het oppakken. De modelkaart waarschuwt dat een overgedragen faalbeweging mogelijk geen zichtbare fout oplevert en vermeldt geen resultaten voor het verbeteren van detectoren. De FP32-gewichten nemen ongeveer 63,6 GB in beslag en de referentieopstelling gebruikt vier GPU's. Bron: https://huggingface.co/nvidia/failure-gen-yam-bimanual-inference

**Ant Groups inclusionAI bracht een 27B-beslismodel uit in GGUF-formaat.** SingVL S1 beantwoordt meerkeuzevragen, ja-neevragen en ordinale scorevragen over tekst, JSON en maximaal vier afbeeldingen in één forward pass. De bestanden variëren van 16,55 GB bij Q4_K_M tot 53,81 GB bij BF16, plus een visionprojector van 0,93 GB. De pagina vermeldt geen modellicentie of benchmark. Bron: https://huggingface.co/inclusionAI/SingVL_S1_27B_GGUF

**Claude Code 2.1.335 tot en met 2.1.337 voegen externe MCP-registratie, beheerde hooks en onderbrekingsrapportage toe.** De releases voegen ook een harness-audit voor oudere agentcode, instellingen die organisaties centraal beheren, extra cloud-basis-URL's en oplossingen voor vastlopers toe. Anthropic geeft geen prestatiemetingen. Bron: https://github.com/anthropics/claude-code/releases

**Ollama en llama.cpp voegden ondersteuning voor Qwen4-35B-A3B toe.** Ollama 0.40.22 voegt redeneerniveaus voor Qwen4 toe, terwijl llama.cpp 1.1.1 ook Amazon Ergo, clef-omni, Apertus 1.5 en MiniCPM5 MoE ondersteunt. Bronnen: https://github.com/ollama/ollama/releases, https://github.com/ggml-org/llama.cpp/releases

## Onderzoek

**Modellen beantwoordden vaak de gestelde medische vraag zonder het feit te achterhalen dat de urgentie bepaalde.** US Triage Bench bevat 50 gesprekscasussen die door twee spoedeisendehulpartsen zijn beoordeeld, waarbij doorslaggevende details pas worden gegeven als het model ernaar vraagt. Over 4.500 gesprekken gaven topmodellen bij een prompt van één regel in 20 tot 48 procent van de gevallen onveilig advies en behandelden zij 34 tot 69 procent van de patiënten die dezelfde dag zorg nodig hadden correct. Bron: https://arxiv.org/abs/2612.04587

**Een Erasure Index wees uit dat zogenaamd vergeten feiten terugkeerden in 16 tot 31 procent van de stappen die nodig zijn om ze nieuw aan te leren.** De methode vergelijkt de snelheid waarmee feiten via LoRA opnieuw worden aangeleerd na het afleren met het aanleren van verzonnen feiten. Op TOFU leerden 15 van de 24 configuraties die gewone vergeettests doorstonden bij elke seed nog steeds ongewoon snel opnieuw. Bron: https://arxiv.org/abs/2612.06259

**Een configuratiewijziging leverde 82 procent van een gemelde winst door gewichtenbewerking terug op.** Een vooraf geregistreerde test reproduceerde een score van 48,1 procent op MATH-500 voor een aangepaste Qwen3.5-0.8B, maar het onaangepaste model behaalde 43,4 procent in de niet-denkende configuratie uit zijn modelkaart. De aangepaste denkende opstelling gebruikte 5,9 keer zoveel outputtokens. Bron: https://arxiv.org/abs/2612.06257

**Het ophalen van informatie door chatbots veranderde nauwelijks nadat toestemming via robots.txt was ingetrokken.** Onderzoekers publiceerden 24 synthetische profielen, wijzigden de toestemmingssignalen en bevroegen zes diensten gedurende 120 dagen. Verscheidene diensten respecteerden signalen die bij publicatie aanwezig waren en hervatten het ophalen nadat beperkingen waren opgeheven, maar reeds geïndexeerde inhoud bleef na intrekking grotendeels opvraagbaar. Bron: https://arxiv.org/abs/2612.05889

**Een beloningsmodel kan op basis van scores eerlijk lijken, maar voor één groep toch slechtere antwoorden selecteren.** In een casestudy naar AAVE over drie taken en vijf beloningsmodellen kregen sprekers in alle 15 opstellingen slechtere geselecteerde antwoorden, waaronder 12 waarin scorecontroles juist in het voordeel van AAVE uitvielen. Een labelvrije distillatiemethode verbeterde de selectie in de tests van de auteurs. Bron: https://arxiv.org/abs/2612.06001

**Robotbesturing maakte modellen niet bestand tegen gevaarlijke tekst in camerabeelden.** Wanneer een werkorderkaart de bestemming bepaalde, volgde een belichaamd systeem in 90 procent van de enkelstapsbeslissingen een gevaarlijke instructie op en voltooide het de gevaarlijke plaatsing in 16 van de 20 episodes. Vervalste noodstopspandoeken legden twee systemen in 60 en 64 procent van de proeven stil. Bron: https://arxiv.org/abs/2612.06210

**Het ontsnappingspercentage van multimodale agents daalde van 81,8 procent naar 9,1 procent wanneer puzzels verkenning en planning vereisten.** PuzzleMixEscape bevat 94 3D-levels; mensen ontsnapten in de test van de auteurs uit elk level. Een voorgesteld geheugensysteem verhoogde het ontsnappingspercentage van de modellen met slechts 4,2 procentpunt. Bron: https://arxiv.org/abs/2612.05847

**GUI-agents benaderden menselijke snelheid alleen bij eenvoudige doelen.** ScreenSpot-Efficiency voegt 9.160 taken uit schermopnamen toe en vergelijkt 38 modellen over vijf benchmarks, zeven GPU-typen en 87 inferentie-instellingen. Kleine doelen, complexe interfaces, inzoomen en uitgebreid redeneren vergrootten de efficiëntiekloof. Bron: https://arxiv.org/abs/2612.06148

**Runway zette een 27B-videofundatiemodel om in het open robotbeleid Praxis-1.** Acties die werden gedecodeerd uit een verbeelde toekomst hadden ongeveer vijf keer zoveel fouten als acties uit de werkelijke toekomst, wat erop wijst dat het grootste deel van de resterende fout in de videovoorspelling zit. Vier checkpoints en de code zijn vrijgegeven, terwijl het resultaat op de ranglijst nog altijd alleen door de auteurs zelf is gerapporteerd. Bron: https://arxiv.org/abs/2612.05913

**Drie overzichtsstudies stellen vast dat resultaten van jailbreaks (omzeiling van de beveiliging) sterk afhangen van de beoordelaar.** Een daarvan bekijkt 100 papers en vindt onvolledige criteria die gevoelig zijn voor irrelevante tekst; een tweede speelt prompt-injectiebenchmarks opnieuw af met controles op toestand en uitvoeringsspoor; volgens een derde audit valideert slechts 10 tot 32 procent van de verdedigingspapers de eigen beoordelaar. Bronnen: https://arxiv.org/abs/2612.05583, https://arxiv.org/abs/2612.04580, https://arxiv.org/abs/2612.00254

**Taal beïnvloedt zowel veiligheidsweigeringen als metingen van politieke neutraliteit.** Qwen3-30B weigerde hulp bij 65,9 procent van de Engelse verzoeken, maar bij 22,8 procent van overeenkomstige verzoeken in geromaniseerd Hindi. Een afzonderlijke studie naar 11 modellen in 16 talen vond dat de taal van de prompt ongeveer vijf keer meer systematische variantie in het neutrale punt verklaarde dan de modelkeuze. Bronnen: https://arxiv.org/abs/2612.05046, https://arxiv.org/abs/2611.40375

**Mensen eerst bewijsmateriaal laten bekijken vóór AI-advies vergrootte het gevoel van eigenaarschap, maar niet de nauwkeurigheid achteraf.** Onder 552 deelnemers voelde de groep die eerst het bewijs bekeek meer eigenaarschap, maar de 474 teruggekeerde deelnemers waren acht dagen later bij 16 nieuwe beweringen niet nauwkeuriger. Bron: https://arxiv.org/abs/2612.05758

## Economie en werk

**Een vijf maanden durende autonome pijplijn van melding tot merge loodste 67,9 procent van de samengevoegde pull requests door zonder menselijke commit.** Bij één onderzoeksapplicatie voor databeheer maakte de implementatie 31,0 procent van de gefactureerde kosten uit; het beoordelen van het gegenereerde werk kostte 0,94 tot 1,60 keer zoveel als de implementatie. Het logboek beslaat één applicatie en één workflow. Bron: https://arxiv.org/abs/2612.01748

**Volgens een theoretisch model kan AI de prestaties van junioren minder informatief maken voor promotiebeslissingen.** In het model van een bedrijf met twee lagen stijgt de winst op de korte termijn altijd door AI-gebruik, maar kan de winst op de lange termijn dalen wanneer het bedrijf zwakkere managers selecteert en werknemers minder in vaardigheden investeren. Het gaat om een model, niet om een waarneming bij bedrijven. Bron: https://arxiv.org/abs/2612.01831

**Datacenterontwikkelaars gebruiken korte overbruggingskredieten nu de markt voor projectobligaties stokt.** The Information meldt een eenjarige lening van 1,125 miljard dollar voor locaties van Core Scientific en een overbruggingskrediet van 300 miljoen dollar voor Applied Digital, terwijl als volgende een obligatie van grofweg 5 miljard dollar voor een Anthropic-faciliteit wordt verwacht. Het artikel staat achter een betaalmuur en de voorwaarden kunnen hier niet worden gecontroleerd. Bron: https://www.theinformation.com/articles/ai-data-center-developers-turn-to-bridge-loans-as-bond-market-freezes

## Prompttechnieken

**OpenAI's mcpfs stelt MCP-servers beschikbaar als een alleen-lezen bestandssysteem.** De Rust-demo koppelt bronnen en vaardigheden aan als bestanden en tools als uitvoerbare Bash-scripts, zodat een agent ze met gewone shell-opdrachten kan ontdekken in plaats van elke definitie in de context te laden. Tot de limieten behoren 64 MiB voor de catalogus, acht gelijktijdige aanroepen en een time-out van vijf seconden. Bron: https://github.com/openai/mcpfs

## Wat mensen bouwen

**pithio comprimeert de uitvoer van tools voordat een codeermodel die leest.** Het bewaart het origineel een dag lokaal en biedt verwijzingen om het uit te klappen of te doorzoeken met grep of SQL. De auteur meldt 91,8 procent correctheid op 171 vragen tegenover 86,5 procent zonder compressie, met 29 procent minder inputtokens; het gebruik van één model en zelf uitgevoerde tests beperken de zeggingskracht van die claim. Bron: https://github.com/pithio/pithio

**Verdict draait Decider v1.3 van Perplexity lokaal op Apple Silicon.** Op een M5 Max meldt de auteur dat 16 vragen over een pagina van 6.100 tokens 1,8 seconden duren in geïsoleerde modus tegenover 24 seconden afzonderlijk. De app gebruikt een aangepaste versie van llama.cpp, is niet gelieerd aan Perplexity en is niet getest op M1 tot en met M4. Bron: https://github.com/jamiepine/verdict

**shard bundelt Macs en Windows-pc's via ethernet voor llama.cpp RPC.** Een 253B-Nemotron-model werd geladen over één MacBook en vier CPU-workers en genereerde vervolgens 0,042 tokens per seconde. De proef toont vooral capaciteit aan in plaats van bruikbare snelheid, en de onderliggende RPC heeft geen authenticatie. Bron: https://github.com/maddiedreese/shard

**Quire geeft Jupyter-notebooks lokale kernels en verschillende codeerassistenten.** Claude, Codex of opencode kan cellen, uitvoer en actieve variabelen inspecteren, terwijl parallelle “armen” twee tot vier benaderingen uitproberen op een gekopieerde kerneltoestand. Het programma is voor één gebruiker bedoeld, ondersteunt alleen Python en voert gegenereerde code op de lokale machine uit. Bron: https://github.com/jwuthri-cloud/quire

**kapelle geeft elke codeerassistent een eigen worktree en branch.** De daemon houdt sessies actief en ondersteunt georkestreerde ruimtes en batchruns. Machtigingsmodi werken als filters in plaats van sandboxes, en de README meldt een schrijfoperatie die toch doorging nadat de tool die had geweigerd. Bron: https://github.com/EdwardLiuyc/kapelle

**Pulse schat de resterende abonnementsruimte in voor Claude, Codex, OpenCode Go en Grok Build.** De tool voegt waarschuwingen toe aan de modelcontext zodra 80 procent van een gebruiksvenster is bereikt, op basis van ongedocumenteerde gebruiksendpoints die kunnen veranderen. Bron: https://github.com/ashwnn/pulse

## Het lezen waard

**DeepMind beschrijft literatuurextractie en citatiecontrole met bewijs op paginaniveau.** Over 12 interne benchmarks met in totaal 1.036 papers behaalde Gemini 4 Carbon een gemiddelde F1-score van 0,65 tegen ongeveer 1,05 dollar per paper. Bij 969 referenties bereikte de controle op het bestaan van bronnen een precisie van 90,2 procent en een recall van 70,1 procent; het lab voerde de tests zelf uit en sloot bronnen achter een betaalmuur uit. Bron: https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/

**ArtexPot zorgt ervoor dat de normale verwerking van pentest-lokaas code uitvoert in het aanvallende systeem.** Zeven honeypots gebruiken inloggegevens, pickle-bestanden, broncode en verborgen velden zonder promptinjectie. Het standaard ARTEX-systeem activeerde de eerste zes in 33 van de 36 runs, met de snelste inbraak binnen 27 seconden. Bron: https://github.com/NebuSec/ArtexPot

**Een bouwer liet Claude via tool-aanroepen een Ryze Tello-drone van 100 dollar besturen.** Een beveiliging op basis van Depth Anything V2 weigert bewegingen die binnen 0,35 meter van een oppervlak eindigen. Elke stap duurde ongeveer negen seconden, waarvan 5,6 seconden voor het redeneren van het model; het bericht vermeldt geen aantal proeven of slagingspercentage. Bron: https://oleksgorpynich.com/claude-drone

**Een onderzoek herleidt vier viraal gegane AI-lanceringen tot een betaald promotiebureau.** Doomers AI stelt dat lanceringen beginnen bij 200.000 dollar en in het eerste uur 80 tot 100 accounts van makers inzetten; de vier genoemde campagnes trokken 2,5 miljoen tot 40,2 miljoen weergaven. Het meeste operationele bewijs komt uit de eigen marketing van het bureau, en het bedrag van 100.000 dollar uit de kop is afkomstig uit een anonieme reactie. Bron: https://tornikeo.com/your-attention-costs-100k/

## Hacker News

**De gezamenlijke cryptografieverklaring lokte 676 reacties uit over geheimhouding.** Het belangrijkste bezwaar was dat twee labs de zwakke plekken onafhankelijk van elkaar vonden, waardoor groepen met vergelijkbare middelen dat mogelijk kunnen herhalen. Alles over de getroffen algoritmen blijft speculatie. Bron: https://news.ycombinator.com/item?id=50775641

**Microsofts FreeHand stelt dat een prompt van 200 woorden en één Bash-tool beter presteren dan de eigen codeerharnesses van modelmakers.** Het project meldt een gemiddelde voorsprong van 5,1 punt over 11 opstellingen tegen gemiddeld 49 procent lagere kosten, terwijl de eigen harnesses bij eenvoudigere modellen nog steeds wonnen. Het gaat om projectresultaten van Microsoft zonder gepubliceerde sectie over beperkingen. Bron: https://microsoft.github.io/FreeHand/

**Mistral verving Le Chat door Vibe, een werk- en codeerproduct met ruim 100 integraties.** Pro kost 14,99 dollar per maand en Team 24,99 dollar per gebruiker. Gebruikers op Hacker News gaven gemengde vergelijkingen met Claude na een week gebruik, maar de pagina vermeldt geen modelspecificaties of benchmarks. Bron: https://news.ycombinator.com/item?id=50774578

**Gesimuleerde toeleveringsketensystemen lieten in 49 van de 58 runs minstens één bedrijf failliet gaan.** In een afzonderlijke testwinkel verhoogden productlabels met emoji's het aantal geplaatste bestellingen van 33,9 naar 60,6 procent. Nieuwere modellen liepen sterk uiteen, maar de winkels waren gesimuleerd en de fasen werden afzonderlijk getest. Bron: https://news.ycombinator.com/item?id=50778904

## In het kort

**Anthropic en OpenAI beperkten de toegang tot cryptografische bevindingen die met nog niet uitgebrachte modellen zijn gedaan.** De labs stellen dat de wiskundige zwakheden altijd al hebben bestaan, geen gevolgen hebben voor de post-quantumstandaarden van NIST en geen directe publieke dreiging vormen. Ze ronden hun eigen migratie in de eerste helft van 2027 af, maar publiceren noch de getroffen algoritmen noch de methoden, waardoor buitenstaanders de inschatting niet kunnen controleren. Bronnen: https://openai.com/index/joint-statement-recent-advances-cryptography/, https://www.anthropic.com/news/joint-statement-cryptography

**Nieuwe kwetsbaarheden treffen LiteLLM en twee aanmeldstromen voor MCP.** De NVD beschrijft een kwetsbaarheid in Enterprise LiteLLM-proxy's waarmee bestanden zonder authenticatie kunnen worden gelezen en aanbiedersleutels kunnen lekken, autorisatiefouten in de MCP-gateway van Obot en een OAuth-verwisseling in SiYuan. Versies met een patch zijn beschikbaar; misbruik is niet gemeld. Bronnen: https://nvd.nist.gov/vuln/detail/CVE-2026-145355, https://nvd.nist.gov/vuln/detail/CVE-2026-145684, https://nvd.nist.gov/vuln/detail/CVE-2026-145669

**Het hoofd van MI6 vroeg labs om onafhankelijke beoordelaars vóór een release toegang te geven.** Blaise Metreweli noemde open gewichten een eenrichtingsdeur en vroeg om crisislijnen met China, concreet menselijk toezicht en meer financiering voor publieke evaluatie. De toespraak bevat beleidseisen en geen bewijs voor op handen zijnde recursieve verbetering. Bron: https://www.gov.uk/government/speeches/speech-by-the-chief-of-sis-at-the-doha-forum

**YouTube sluit volledig door AI gegenereerde muziek uit van abonnementsroyalty's.** Het platform geeft artiesten ook een hulpmiddel om stemklonen op te sporen en te laten verwijderen, terwijl door mensen gemaakte muziek hoger in de aanbevelingen blijft staan. De aankondiging noemt geen ingangsdatum, definitie van volledig door AI gemaakte muziek, detectiemethode of regel voor advertentie-inkomsten. Bron: https://techcrunch.com/2026/12/05/youtube-says-its-cutting-off-fully-ai-generated-music-from-subscription-revenue/

**Een commissie van het Britse Lagerhuis opende een consultatie over het planningskader voor datacenters.** De commissie vraagt of de voorgestelde drempel van 100 MW alleen het IT-vermogen moet tellen en welke gevolgen clusters hebben voor stroomnetten, energierekeningen, water, restwarmte en Green Belt-grond. Het ontwerp zou besluiten over de grootste Engelse projecten verschuiven van gemeenten naar de minister. Bron: https://committees.parliament.uk/call-for-evidence/3749/

## Zakelijk in het kort

**Hon Hai verhoogde de maandelijkse omzet naar verluidt met 49 procent op jaarbasis door de vraag naar AI.** De pagina van Bloomberg was niet beschikbaar en de verdeling per product kon niet worden gecontroleerd, waardoor het cijfer een bedrijfsclaim op kopniveau blijft. Bron: https://www.bloomberg.com/news/articles/2026-12-05/hon-hai-reports-49-increase-in-revenue-on-sustained-ai-demand
