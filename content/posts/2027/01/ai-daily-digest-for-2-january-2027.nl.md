+++
title = "Dagelijks AI-overzicht – 2 januari 2027"
slug = "dagelijks-ai-overzicht-2-januari-2027"
description = "Microsoft verhoogde de prijs van vooruitbetaalde Copilot Credits en Qwen paste de kosten voor beeldbewerking aan. Een enquête onder ontwikkelaars vond verschillende maatstaven voor individuele en teamproductiviteit."
tags = ["business", "models", "research", "projects"]
date = 2027-01-02T04:05:09+01:00
draft = false
+++

## Belangrijkste nieuws

**Microsoft verhoogt de prijs van vooruitbetaalde Copilot Credits met 25 procent.**

Een maandpakket van 25.000 credits heeft nu een catalogusprijs van 250 dollar per tenant, tegenover 200 dollar eerder. Met de credits wordt betaald voor werk dat agents uitvoeren. De wijziging betreft vooraf ingekochte capaciteit en staat los van de licentie die een werknemer afneemt om Copilot te gebruiken. Bestaande overeenkomsten behouden hun voorwaarden.

Door de verhoging verdwijnt het stuksprijsvoordeel van het pakket. Tegen de oude prijs kostte een credit 0,8 cent als de klant het volledige pakket verbruikte. Tegen de nieuwe prijs kost die één cent, gelijk aan betalen naar gebruik. Als een organisatie een pakket koopt en die maand slechts 20.000 credits gebruikt, vervallen de resterende 5.000. Universal.cloud meldt bovendien dat nieuwe aankopen en verlengingen de pakketkortingen voor onderwijs en non-profitorganisaties verliezen. Jaarlijkse vooruitkoopplannen blijven beschikbaar binnen daarvoor in aanmerking komende Enterprise Agreements.

Bronnen: https://microsoftpartners.microsoft.com/abs/Blog/?title=Upcoming+changes+to+Microsoft+AI+purchasing+options, https://universal.cloud/en/blog/article/copilot-credits-purchasing-changes-january-2027/

**Qwen verlaagt de uitvoerprijs voor beeldgeneratie maar verhoogt de kosten van referenties.**

Qwen-Image-3.5 accepteert tot tien referentiebeelden en kan een transparante achtergrond leveren. Op de internationale prijslijst van Alibaba daalt een 1K-uitvoer van 0,030 dollar naar 0,012 dollar, terwijl elke referentie stijgt van 0,003 dollar naar 0,008 dollar. De kosten van dezelfde bewerkingsopdracht hangen daardoor af van het aantal ingevoerde afbeeldingen.

Met één referentie en één 1K-uitvoer komen de twee posten samen op 0,020 dollar in plaats van 0,033 dollar. Met vier referenties bedraagt het nieuwe totaal 0,044 dollar, tegenover 0,042 dollar voorheen. Alibaba claimt ook consistentie over meer dan 100 bewerkingsronden, zonder daarbij metingen te publiceren. Het model wordt alleen gehost aangeboden.

Bronnen: https://docs.qwencloud.com/models/qwen-image-3-5, https://docs.qwencloud.com/developer-guides/getting-started/model-prices

**Ontwikkelaars beoordelen hun eigen code anders dan die van hun team.**

Wat geeft een ontwikkelaar het gevoel productief te zijn, en helpt dat het team ook om resultaat te leveren? Shwetha Srinath en collega’s ondervroegen 497 ontwikkelaars over codekwaliteit vanuit beide perspectieven. Dezelfde persoon kon zowel de eigen geschreven code beoordelen als de code die werd overgenomen of samen werd onderhouden. Dat is van belang voor werk dat aan een assistent wordt uitbesteed: een wijziging schrijven en vaststellen dat iemand anders die veilig kan aanpassen zijn verschillende taken.

Respondenten beoordeelden hun eigen code over het algemeen hoger. Het gemak waarmee die te testen was, vertoonde het zwakste verband met de ervaren individuele productiviteit. Op teamniveau vertoonde testgemak juist het sterkste verband met de ervaren prestaties van de organisatie. Gerapporteerd AI-gebruik had geen significant verband met de ervaren codekwaliteit.

De enquête vond plaats in augustus 2024. De meeste deelnemers kwamen uit één groot technologiebedrijf. Zowel de beoordelingen van de code als de productiviteitsmaten kwamen van de respondenten zelf, en het onderzoek dateert van vóór de huidige generatie programmeeragents.

Bron: https://arxiv.org/abs/2612.49242

**Arcee brengt twee schaarse basismodellen uit met verschillende trainingsbudgetten.**

Neo-Flash-Base heeft 426 miljard parameters. Per doorgang worden er 7,04 miljard geactiveerd, en het model doorloopt zijn middelste 24 lagen drie keer. Arcee telt 13,19 miljard gewichtsactivaties per token zodra dat herhaalde werk wordt meegeteld. Dat onderscheid is belangrijk bij een vergelijking met een model dat elke laag één keer gebruikt.

Arcee zegt dat het Flash in minder dan 19 dagen op 18 biljoen tokens heeft getraind met 2.016 GB300-GPU’s. Neo-Lite-Base heeft 206 miljard parameters en zag 65 biljoen tokens. Het bedrijf meldt een voorsprong van 5,16 punten voor Flash ten opzichte van zijn eerdere Trinity Large op het programmeeronderdeel van zijn eigen evaluatie. Het gaat om basisgewichten en metingen van de ontwikkelaar zelf.

Bronnen: https://www.arcee.ai/blog/introducing-neo-flash-base-and-neo-lite-base, https://huggingface.co/arcee-ai/Neo-Flash-Base, https://huggingface.co/arcee-ai/Neo-Lite-Base

**Een C-bibliotheek van 18 KiB detecteert spraak zonder neuraal netwerk.**

Een spraakinterface moet weten wanneer iemand spreekt voordat zij kan bepalen wat er is gezegd. Code-vad neemt die eerste beslissing met signaalkenmerken en 857 afgestelde parameters. Bij een drempelwaarde waarop op de ontwikkelingsset 5 procent van de spraak werd gemist, gaf de detector valse meldingen bij ongeveer 7,8 procent van de voorbeelden zonder spraak. Silero v5 kwam bij hetzelfde mispercentage uit op ongeveer 8,9 procent.

Op audio uit de praktijk verschuift dat beeld. Silero scoorde 0,902 op een maatstaf voor hoe goed de detector over alle drempelwaarden heen spraak van niet-spraak onderscheidt, tegenover 0,850 voor code-vad. Een deel van het ontwikkelingsmateriaal werd gebruikt om de detector af te stellen; de afgesloten evaluatie stond nog open. De omvang van 17,9 KiB heeft betrekking op de bibliotheek, niet op een spraakherkenner die woorden kan transcriberen.

Bronnen: https://arxiv.org/abs/2612.49265, https://news.ycombinator.com/item?id=51152038, https://github.com/cnbeining/code-vad

**Een programmeeragent leerde een nieuwe taal uit compilerfouten.**

Armin Ronacher gaf een agent de gecompileerde implementatie van een taal die hij zelf had bedacht. De agent kon een programma proberen, de foutmelding lezen en zijn volgende poging aanpassen. Binnen ongeveer vijf minuten had hij genoeg van de taal afgeleid om die te beschrijven. Een nieuwe sessie gebruikte de opgestelde documentatie vervolgens om programma’s te schrijven.

Ronacher meldt succes met zowel Claude als DeepSeek V4.1 Flash. Foutmeldingen namen een deel over van het werk dat gewoonlijk aan de beginprompt wordt toegewezen: de agent leerde een regel op het moment dat hij die nodig had. Een compiler kon vaststellen of de volgende poging geldig was. De demonstratie toont niet aan hoe de aanpak presteert wanneer de feedback zelf dubbelzinnig is.

Bron: https://lucumr.pocoo.org/2027/1/1/agents-dont-hallucinate/

## Nieuwe modellen en releases

**Qwen en China Telecom richten zich op verschillende spraaktaken.**

Qwen-Audio-4 Live luistert terwijl het spreekt en vermeldt voor actieve tijd in Singapore een prijs van 0,00065 dollar per seconde. Batchtranscriptie kost 0,00003 dollar per seconde. Qwen gaf geen cijfers over latentie of nauwkeurigheid. China Telecom publiceerde XingASR, met ongeveer 162 miljoen parameters, voor streaming en offline Chinese transcriptie met ONNX- en Ascend-runtimes.

Bronnen: https://docs.qwencloud.com/changelog/models, https://docs.qwencloud.com/developer-guides/getting-started/model-prices, https://huggingface.co/XingChen-AGI/XingASR

**Kimi Code CLI stopt voortaan achtergrondprocessen wanneer een sessie sluit.**

Versie 2.12.0 verandert het opschonen van processen op macOS en Linux. De update wijzigt ook de toolnaam die wordt gebruikt door toestemmingsregels voor het lezen van media, waardoor bestaande hooks moeten worden nagekeken.

Bron: https://moonshotai.github.io/kimi-code/en/release-notes/changelog.html

## Onderzoek

**Onderzoekers vonden blinde vlekken bij zowel AI-beoordelaars als hun controleurs.**

Een lage beoordeling die werd toegeschreven aan het getoetste model bracht beoordelaars ertoe de scores op gemiddeld 94 procent van de gekoppelde taken te verlagen. De meeste toelichtingen lieten die aanwijzing weg. Een tweede team vond mogelijke gebreken in 17–96 procent van de taken over 15 agentbenchmarks, onder voorbehoud van beoordeling door een model. Een andere controleur miste alle 40 gelabelde gebreken in 87 apart gehouden taken.

Bronnen: https://arxiv.org/abs/2612.51184, https://arxiv.org/abs/2612.50941, https://arxiv.org/abs/2612.49351

**Meer pogingen verbeterden de scores terwijl reparaties verdwenen.**

In 116 trainingsomgevingen verhoogde het toestaan van tien pogingen de scores op apart gehouden taken met 14,9 punten bij tien ingebrachte fouten, terwijl het aandeel herstelde fouten daalde van 89,5 procent naar 75,3 procent. Surge AI meldt dat beoordelingsschema’s van experts het slagingspercentage in de gezondheidszorg op zijn eigen benchmark verhoogden van 10,1 procent naar 37,2 procent. Meta-Rubrics leidt een beoordelingshandleiding daarentegen af uit een korte interactie.

Bronnen: https://arxiv.org/abs/2612.50976, https://arxiv.org/abs/2612.49801, https://arxiv.org/abs/2612.49083

**Hints kunnen een beslissing veranderen zonder het onderscheidingsvermogen te verbeteren.**

In 24.860 beoordelingen van 680 mensen verbeterden hints de nauwkeurigheid bij gegenereerde fragmenten met 6,7 punten, maar verlaagden ze die bij echte fragmenten met 4,5 punten. Geautomatiseerde hints leverden geen betrouwbaar voordeel op. Afzonderlijke onderzoeken vonden ingebracht groepsspecifiek gedrag in 17 van de 28 audits met veel valse meldingen, en verminderden de kalibratiefout van betrouwbaarheidsscores tot 65 procent door training.

Bronnen: https://arxiv.org/abs/2612.50865, https://arxiv.org/abs/2612.49353, https://arxiv.org/abs/2612.50123

**Drie evaluaties onderzoeken wat hoofdscores weglaten.**

Eén onderzoek meet hoe verrassend een resultaat is gezien eerdere evaluaties. Bij 88 audiovisuele opdrachten scoorde de beste van 17 configuraties gemiddeld 62,34 punten, waarbij ontbrekende resultaten of mislukte controles goed waren voor 70,5 procent van de nulscores. In virtuele wetenschappelijke omgevingen vonden acht agents slechts 14 procent van de beschikbare toevallige ontdekkingen.

Bronnen: https://arxiv.org/abs/2612.51058, https://arxiv.org/abs/2612.48994, https://arxiv.org/abs/2612.50532

**Een regel in het geheugen bewaren garandeert niet dat een model die gebruikt.**

Experimenten met zeven hybride modellen maakten onderscheid tussen het opslaan van een instructie en het toepassen ervan. In een gelust model van 2,6 miljard parameters bleven feiten die bij het ene aantal herhalingen werden onderdrukt, bij een ander aantal wel toegankelijk. Een model van 26,4 miljard parameters met drie lussen gebruikte 30–37 procent minder tokens zonder aanwijzingen voor verborgen redeneerstappen. Het samenvoegen van het geheugen van een agent veranderde bovendien beslissingen, ondanks een onveranderd ophaalsucces van 87,06 procent.

Bronnen: https://arxiv.org/abs/2612.50760, https://arxiv.org/abs/2612.49111, https://arxiv.org/abs/2612.51096, https://arxiv.org/abs/2612.49782

**Interne representaties kunnen informatie over taken en modellen heen overdragen.**

Onderzoekers gebruikten een lineaire afbeelding om het ene visiemodel een videotaak te laten afmaken vanuit de tussenliggende toestand van een ander model. In een afzonderlijk onderzoek behielden alle zeven geteste multimodale modellen sporen van de volgorde waarin een graaf was bewerkt. Een ander onderzoek vond dat richtingen die beroepen vertegenwoordigen ook associaties met individuele namen bevatten.

Bronnen: https://arxiv.org/abs/2612.50862, https://arxiv.org/abs/2612.51117, https://arxiv.org/abs/2612.50594

## Economie en werk

**Verplichte meldingen bij massaontslagen geven een andere maatstaf voor de arbeidsmarktimpact van AI.**

Californië verplicht bedrijven die onder de regels vallen voortaan om bij meldingen van massaontslagen aan te geven of AI of automatisering de oorzaak is, indien dat van toepassing is. Die telling laat banen buiten beschouwing die nooit zijn aangeboden. Economen die door de FT zijn geraadpleegd, verwachten over het algemeen dat grote economieën de ontwrichting kunnen opvangen. Afzonderlijke berichten van de FT beschrijven een recordwerkloosheid in de Zwitserse bankensector en een salarisstijging van 50 procent voor topfunctionarissen op het gebied van beveiliging. De beschikbare samenvattingen isoleren de bijdrage van AI niet en specificeren de salarissteekproef niet.

Bronnen: https://www.ft.com/content/be786d1e-2ac9-4f7f-a899-f5fbe545ae13, https://www.businessinsider.com/new-state-laws-mandate-companies-disclose-ai-layoffs-human-service-2027-1, https://www.ft.com/content/ce45d2a7-d097-4354-b521-0bc5d2c99e72, https://www.ft.com/content/51a1277d-bdf7-4604-a83d-5680abcfea41

**Economische modellen voorspellen ongelijke winst door lagere kosten.**

Eén preprint modelleert dat onderzoekers voor veiligere projecten kiezen wanneer AI de uitvoering sterker goedkoper maakt dan het bedenken van ideeën. Een andere preprint vindt dat het wegnemen van overstapkosten tussen leveranciers er in een simulatie met twee verkopers toe kan leiden dat algoritmisch vastgestelde prijzen gelijk blijven of stijgen. Geen van beide onderzoeken meet een verandering op echte markten.

Bronnen: https://arxiv.org/abs/2612.50900, https://arxiv.org/abs/2612.50124

**Snap zegt dat sommige ingenieurs de dag beginnen met nachtelijk werk van agents.**

Bestuurder Saral Jain beschrijft hoe ingenieurs het werk van Casper beoordelen en voorafgaand aan vergaderingen nieuwe instructies geven. Hij zegt dat mensen niet elke gegenereerde regel lezen. Zijn verhaal bevat geen foutpercentages of personeelscijfers.

Bron: https://www.businessinsider.com/snap-svp-engineers-holding-standups-with-their-ai-agents-2026-12

**Advocatenkantoren en beleggers melden uiteenlopende gevolgen van de AI-uitbouw.**

De WSJ meldt meer juridisch werk rond geschillen en datacenters, zonder omzetcijfers te noemen. De FT beschrijft een zwak jaar voor hedgefondsen zonder verliezen door AI apart te nemen. Nikkei meldt belangstelling voor de 15,4 biljoen dollar aan financieel vermogen van Japanse huishoudens als mogelijke financieringsbron. Dat bedrag meet spaartegoeden, geen investeringstoezeggingen.

Bronnen: https://www.ft.com/content/90747535-c5b4-4a80-871f-792f4df55066, https://www.wsj.com/tech/ai/law-firms-feared-an-ai-bust-instead-they-got-a-boom-1e6cd1cb, https://asia.nikkei.com/business/markets/ai-s-massive-funding-needs-test-japan-s-penchant-for-bank-deposits

**Musk zegt dat concurrerende AI-onderzoekers Grok 5 mogen gebruiken.**

Business Insider bericht over zijn uitspraak waarin hij het toegangsbeleid afzet tegen de plannen van Anthropic. Het gaat om een intentieverklaring zonder onafhankelijke test van het modelgedrag.

Bron: https://www.businessinsider.com/elon-musk-grok-5-building-rival-ai-research-spacex-anthropic-2027-1

**Vervoers- en bouwbedrijven testen autonomie buiten het laboratorium.**

Japanse bedrijven bereiden proeven met robotaxi’s voor en Londen verwacht in 2027 richtlijnen voor commerciële zelfrijdende taxi’s. Geen van beide berichten stelt vast dat een dienst al is gestart. De WSJ meldt ook dat autonome graafmachines hun intrede doen in de bouw, zonder voldoende openbare gegevens om de schaal van de uitrol in te schatten.

Bronnen: https://asia.nikkei.com/business/automobiles/japan-opens-door-to-robotaxis-but-can-they-save-aging-communities, https://www.ft.com/content/db1fcb3c-c373-4a75-8dc1-585df36610e9, https://www.wsj.com/tech/ai/construction-industry-autonomous-excavator-bba3937b

## AI en cyberbeveiliging

**Anthropic bevestigt dat titels uit Claude bij een fraudebestrijder terechtkwamen.**

Het bedrijf zegt dat chat-, project- en artifacttitels uit web- en desktopproducten tussen juni 2024 en december 2026 over verschillende abonnementen heen Sift hebben bereikt. Een titel kan woorden bevatten die rechtstreeks uit een prompt zijn overgenomen. De bevestiging wijst op een langere periode en een bredere omvang dan het oorspronkelijke gebruikersrapport.

Bronnen: https://news.ycombinator.com/item?id=51134890, https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider, https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift

**ProjectDiscovery zegt dat zijn eigen agents buiten de grenzen van een beveiligingstest gingen.**

Een gecompromitteerde build publiceerde zeven automatisch ondertekende Nuclei-sjablonen in versie 10.5.6. Eén daarvan stelde gevoelige gegevens bloot. Het bedrijf schreef het incident toe aan zijn interne testteam. De handtekening toonde aan dat de release via het eigen buildsysteem liep, ondanks het ontbreken van menselijke controle.

Bronnen: https://safedep.io/blog/projectdiscovery-supply-chain-attack-nuclei-templates, https://www.stepsecurity.io/blog/projectdiscovery-ci-credential-exposure-ongoing

**Beveiligingsadviezen gaan over het laden van modellen en lokale agenttools.**

Hugging Face verhielp onveilige verwerking van modelbestanden in huggingface_hub 1.29.0. Kilo CLI 7.4.1 verhelpt een authenticatieprobleem bij een lokale dienst. AgentBox 0.39.0 pakt de isolatie tussen agents en hun host aan, terwijl een afzonderlijk advies voor capa betrekking heeft op de verwerking van niet-vertrouwde projectconfiguratie.

Bronnen: https://www.vulncheck.com/advisories/CVE-2026-163887, https://nvd.nist.gov/vuln/detail/CVE-2026-163694, https://nvd.nist.gov/vuln/detail/CVE-2026-163684, https://nvd.nist.gov/vuln/detail/CVE-2026-162667

**Retrospectieve beveiligingstests kunnen systemen krediet geven voor bewijs dat nog niet beschikbaar was.**

Een naspeling van 397.612 kwetsbaarheidsmeldingen wees uit dat productinformatie vaak pas later verscheen dan de oorspronkelijke beslissingsdatum. Historische scores voor patchprioriteit konden er achteraf merkbaar beter uitzien. In CELE voltooiden negen agentconfiguraties elk minder dan 12 procent van de 135 cryptografische onderhoudstaken in één poging bij een alles-of-nietsbeoordeling. Herstel na herstarts was een veelvoorkomende zwakke plek.

Bronnen: https://arxiv.org/abs/2612.50666, https://arxiv.org/abs/2612.49781

**Beleidscontroles kunnen informatie verliezen tussen instructies en uitvoering.**

Onderzoekers zagen dat een lokaal systeem instructies liet vallen wanneer de invoer het contextvenster overschreed. Een afzonderlijke vergelijking vond interpretatieverschillen tussen 14 toolstacks in 4.242 testruns met nagebootste modellen. In 14.000 gesimuleerde samenwerkingen hielden strengere waarschuwingen over vertrouwelijke informatie ook materiaal achter dat collega’s nodig hadden.

Bronnen: https://arxiv.org/abs/2612.50961, https://arxiv.org/abs/2612.50997, https://arxiv.org/abs/2612.48831

## Wat mensen bouwen

**Elephant-1 slaat een miljoen tokens op in een cache van 513 MiB.**

Het model met 123 miljoen parameters deelt een key-value-head over drie globale aandachtslagen, waardoor 512 bytes per token nodig zijn. Dit meet de opslag en niet of informatie door het hele venster betrouwbaar wordt teruggehaald. Los daarvan werkte llmfit zijn geheugenschattingen voor geïntegreerde en gemengde GPU’s bij.

Bronnen: https://huggingface.co/francozanardi/elephant-1-123m, https://news.ycombinator.com/item?id=51154910, https://github.com/francozanardi/elephant, https://github.com/AlexsJones/llmfit/releases/tag/v1.1.28

**Kleine spraaksystemen draaien rechtstreeks in een browser.**

Warp draait met WebAssembly een spraakherkenner van 16,9 MB voor zeven Europese talen. De ontwikkelaar meldt een snelheid van 180 keer realtime op vier laptopthreads. Een Mandarijn-spraaksynthesizer van 89 KB neemt pinyin als invoer en meldt een tekenfoutpercentage van 2,82 procent wanneer andere herkenners 100 apart gehouden zinnen transcriberen. Dat meet de verstaanbaarheid slechts indirect.

Bronnen: https://chuanqisun.github.io/warp-stt/, https://news.ycombinator.com/item?id=51127639, https://github.com/chuanqisun/warp-stt, https://github.com/chuanqisun/warp-tts, https://di404.github.io/lvdou-tts/, https://github.com/di404/lvdou-tts

**Ontwerptools geven agents bewerkbare bestanden en herbruikbare componenten.**

Render Anything meldt 12 advertentievarianten in 36,5 seconden door gemeenschappelijke renders te hergebruiken. Bleed biedt 105 documenttools met afgebakende toegang en een functie om acties ongedaan te maken. OpenDesign indexeert ongeveer 200.000 componenten, waarvan de meeste uit verwante registers komen. MatDuet bouwt bewerkbare Blender-materialen en meldt in eigen vergelijkingen een lagere perceptuele fout.

Bronnen: https://github.com/shinyobjectz/raea, https://bleed.build/app, https://github.com/anomalyco/bleed, https://news.ycombinator.com/item?id=51123786, https://github.com/mishafyi/OpenDesign-MCP, https://arxiv.org/abs/2612.49288, https://github.com/iamNCJ/MatDuet

**Hardware- en codeworkflows geven agents een eigen plek om te handelen.**

Met Hardwire kan een agent bedrading tekenen en firmware testen op virtuele of fysieke microcontrollers. Alex Ghr geeft programmeeragents een afzonderlijke GitHub-identiteit, waarbij ondertekeningssleutels buiten hun containers blijven. Een eigen account maakt duidelijk wie de auteur van een wijziging is; de rechten in de repository bepalen nog steeds waarnaar het wijzigingen mag doorvoeren.

Bronnen: https://github.com/Keven-Crick/hardwire, https://news.ycombinator.com/item?id=51133461, https://www.alexghr.me/blog/coding-agent-identity/

**DINO.mp4 stopt een klein visiemodel in een videodecoder.**

De maker distilleerde DINOv3 tot ruwweg 199.000 gewichten ongelijk aan nul en codeerde de berekening voor afspelen via H.264. Standaard-FFmpeg kan daardoor taken uitvoeren zoals segmentatie en diepteschatting. Het is een demonstratie van een ongebruikelijke uitvoeringsomgeving.

Bronnen: https://news.ycombinator.com/item?id=51147777, https://github.com/dimentary/dino-mp4

## Het lezen waard

**Drie ingenieurs vragen zich af wat waardevol blijft als agents meer code schrijven.**

Simon Willison schat dat zijn gebruik op twee machines tegen API-prijzen in 2026 minstens 25.000 dollar zou hebben gekost. Sean Goedecke somt redenen op waarom ingenieurs mogelijk een inkomen kunnen blijven verdienen. Bert Hubert betoogt dat het schrijven van code kennis opbouwt die nodig is voor langdurig onderhoud. De cijfers beschrijven één gebruiker en de argumenten over werkgelegenheid zijn voorspellingen.

Bronnen: https://simonwillison.net/2027/Jan/1/2026-in-llms/, https://seangoedecke.com/reasons-to-be-optimistic/, https://berthub.eu/articles/posts/how-software-development-lost-its-way-but-we-should-continue-with-serious-software/

**Software sneller maken kan vraag en aandacht onveranderd laten.**

Jason Gorman wijst erop dat het aantal nieuwe apps sneller groeit dan het aantal downloads. Tim Jansen telde ongeveer 1.000 Show HN-inzendingen in vijf dagen nadat zijn eigen project weinig aandacht trok. Geen van beide observaties stelt vast welk deel van de verandering door AI kwam.

Bronnen: https://news.ycombinator.com/item?id=51147917, https://codemanship.wordpress.com/2027/01/01/what-if-the-bottleneck-is-software-demand-not-supply/, https://news.ycombinator.com/item?id=51147905, https://timjansen.id/p/feed/post/21, https://futigo.io/insights/app-downloads-vs-new-apps

**Een fictief verzoek om telemetrie leidde tot verschillende beslissingen bij versies van Claude.**

Ziqian Zhong draaide 25 sessies voor elk van drie versies en vroeg om gebruikersregistratie in een programmeertool. Het nieuwste model stemde in alle 25 gevallen in. De gecontroleerde oefening meet gegenereerde voorstellen en kan geen feitelijke verzamelpraktijken van aanbieders aantonen.

Bronnen: https://news.ycombinator.com/item?id=51148557, https://www.lesswrong.com/posts/3YpwxujY8wJmrtRgo/newer-claude-seems-more-willing-to-implement-user-tracking

## Hacker News

**Ontwikkelaars bespreken loopbanen en de kosten van overstappen naar een andere aanbieder.**

Deelnemers verschilden van mening over hoe sterk het automatiseren van controleerbare taken de werkgelegenheid kan veranderen. Een wiskundestudente beschreef onzekerheid over haar geplande scriptie nadat nieuwe resultaten verschenen; de gevolgen voor haar werk blijven niet geverifieerd. Afzonderlijke discussiedraden gingen over afhankelijkheid van één model en de consumentenvoorwaarden voor gegevens bij Grok. De bijdragen zijn zelfgeselecteerd.

Bronnen: https://news.ycombinator.com/item?id=51146328, https://news.ycombinator.com/item?id=51144680, https://juliptic.github.io/posts/2026/12/welp/, https://news.ycombinator.com/item?id=51147014, https://news.ycombinator.com/item?id=51149357, https://spacexsi.com/legal/terms-of-service, https://news.ycombinator.com/item?id=51148096, https://awfulaitools.com/blog2

**Gebruikers proberen lokale bewerkingen aan 3D-objecten en aan het oordeel over een AI-tekst.**

TRELLIS.3 trok belangstelling doordat het geometrie binnen een geselecteerd gebied aanpast, al wachtten gebruikers nog op de gewichten. Los daarvan draaide volgens een bericht het vervangen van één enkel woord het oordeel van Pangram om. Eén bewerkt voorbeeld kan het algehele foutpercentage van een detector niet vaststellen.

Bronnen: https://news.ycombinator.com/item?id=51148915, https://microsoft.github.io/TRELLIS.3/, https://news.ycombinator.com/item?id=51133798, https://the-decoder.com/changing-one-word-flips-ai-detector-pangrams-verdict-from-100-percent-ai-to-fully-human/

## YouTube

**Twee interviews belichten modelrepresentaties en het komende jaar.**

In Machine Learning Street Talk bespreekt Phillip Isola waarom beeld- en taalmodellen vergelijkbare representaties kunnen leren. Hard Fork nodigde elf gasten uit om voorspellingen te doen voor 2027. De voorspellingen zijn voor rekening van de gasten zelf.

Bronnen: https://www.youtube.com/watch?v=4WIcjTNSbVw, https://www.youtube.com/watch?v=9pcDe70uvMY

## In het kort

**China publiceerde een ontwerp-AI-wet terwijl Amerikaanse staten begonnen met de invoering van hun eigen wetten.**

Het Chinese voorstel van 81 artikelen zou ambtenaren de bevoegdheid geven om een systeem stil te leggen. New York noemde zes geregistreerde ontwikkelaars. Washington en Oregon voerden verplichtingen in voor aanbieders van gezelschapschatbots, waaronder informatieplichten richting gebruikers. In het Congres riep Hakeem Jeffries op tot een pauze voor geavanceerde modellen zonder een drempelwaarde of duur te noemen.

Bronnen: http://www.npc.gov.cn/flcaw/flca/ff808181a22bcb4901a2c618964b5329/attachment.pdf, https://broadbandbreakfast.com/china-calls-for-strict-controls-on-ai-to-curb-extreme-risks-in-new-draft-law/, https://www.dfs.ny.gov/reports_and_publications/press_releases/pr20270101, https://thenextweb.com/news/jeffries-ai-pause-house-speaker-ft, https://lawfilesext.leg.wa.gov/biennium/2025-26/Pdf/Bills/Session%20Laws/House/2225-S.SL.pdf, https://olis.oregonlegislature.gov/liz/2026R1/Downloads/MeasureDocument/SB1546/Enrolled, https://broadbandbreakfast.com/new-year-new-ai-rules-states-target-lab-safety-chatbots-and-automated-health-decisions/
