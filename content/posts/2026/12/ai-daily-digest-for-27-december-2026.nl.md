+++
title = "Dagelijks AI-overzicht – 27 december 2026"
slug = "dagelijks-ai-overzicht-27-december-2026"
description = "Cory Zue meldt een omzetdaling van 80 procent ten opzichte van de piek voor zijn starterkit. LLM-jp brengt een 8B-redeneermodel uit en een ontwikkelaar draait Mistral Flash op een Mac met 48 GB geheugen."
tags = ["business", "models", "research", "projects"]
date = 2026-12-27T04:03:37+01:00
draft = false
+++

## Belangrijkste nieuws

**Cory Zue zegt dat de omzet uit zijn starterkit voor webapplicaties met 80 procent is gedaald ten opzichte van de piek.**

Jarenlang betaalden klanten Zue voor SaaS Pegasus om direct aan een applicatie te kunnen bouwen zonder eerst de basis te schrijven. In zijn decemberoverzicht stelde hij dat de jaaromzet ervan 80 procent lager lag dan de piek twee jaar eerder. Over al zijn persoonlijke projecten samen daalden de jaarinkomsten van meer dan 300.000 dollar op het hoogtepunt naar ongeveer 65.000 dollar in 2026. De twee cijfers hebben betrekking op verschillende onderdelen van zijn bedrijf.

Zue verkoopt nu ontwikkeluren aan een start-up die AI gebruikt. Dat contract was goed voor 1.080 uur, oftewel 57 procent van de tijd die hij registreerde. Hij verwacht dat de productinkomsten verder zullen dalen. Een groot deel van de verschuiving schrijft hij toe aan het feit dat klanten zelf code kunnen genereren. Zijn cijfers documenteren de daling van zijn eigen omzet, maar tonen niet aan wat de oorzaak is op de bredere markt.  
Bronnen: https://www.coryzue.com/writing/the-end-of-an-era/, https://news.ycombinator.com/item?id=51057482, https://news.ycombinator.com/item?id=51054158, https://www.highcaffeinecontent.com/blog/20261224-End-Of-An-Era

**Negen uitzonderlijk productieve ontwikkelaars wijzigden een mediaan van 12.283 regels per actieve dag.**

Een preprint onderzocht 146.587 commits in 443 repositories tussen september 2025 en april 2026. Minder dan een derde van de regels die de mediane ontwikkelaar wijzigde, was code. Het mediane project verdubbelde zijn code in 33 dagen, tegenover 42 maanden voor volwassen systemen in een eerder onderzoek. De steekproeven verschillen en de negen ontwikkelaars werden geselecteerd op uitzonderlijk hoge activiteit.

Lokale statische code-analyse liet geen algehele kwaliteitsdaling zien, al nam duplicatie toe in 58 procent van de projecten. Met dergelijke controles valt niet vast te stellen of de architectuur onderhoudbaar bleef. Ook toeschrijving bleek lastig: 60,1 procent van de commits van de mediane ontwikkelaar bevatte geen enkele aanwijzing over de gebruikte agent.  
Bron: https://arxiv.org/abs/2612.34896

**Het Japanse LLM-jp verbetert zijn 8B-redeneermodel zonder de voorgetrainde basis te wijzigen.**

Het Japanse National Institute of Informatics bracht op 25 december llm-jp-4.2-8b-thinking uit. Het team trainde het model verder op wiskunde, code en het oplossen van bugs, en voegde modellen samen en distilleerde ze. De totaalscore over vijf categorieën bereikte 67,14, tegenover 55,45 voor de vorige 8B-versie en 67,02 voor Qwen3.5-9B in de evaluatie van het team.

De vooruitgang verschilde per taak. De kennisscores bewogen nauwelijks en op GPQA en AIME blijft het model achter bij vergelijkbare modellen. Eén trainingsstap verhoogde de score op Terminal-Bench 2.1 van 12,8 procent naar 15,0 procent, wat binnen de meetruis valt. De gewichten vallen onder een Apache 2.0-licentie, met een contextvenster van 65.536 tokens en gekwantiseerde versies en draft-versies beschikbaar.  
Bronnen: https://llmc.nii.ac.jp/llm-jp/blog/llm-jp-4-2-8b/, https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking

**Chatporteur draait Mistrals 422B Flash-model op een Mac met 48 GB geheugen.**

Flash vereist meer ruimte dan deze Mac aan werkgeheugen heeft. De ontwikkelaar van Chatporteur houdt de meest gebruikte experts in het geheugen en laadt andere indien nodig vanaf de SSD. Het geïnstalleerde model neemt 99,4 GiB in beslag. Op één M4 Pro met tweebits experts mat de auteur 8,7 gegenereerde tokens per seconde voor Flash, tegenover 58 voor de kleinere 95B Nano.

Het grotere model beantwoordde 89 van de 100 publieke vragen goed en Nano 87. Die kleine test biedt weinig bewijs dat het voordeel opweegt tegen de tragere reactietijd. De auteur raadt aan om met Nano te beginnen. Chatporteur biedt een native app, een opdrachtregelinterface en een lokale API; Apple heeft de app niet genotariseerd.  
Bron: https://github.com/blaneart/chatporteur

**Amazons Ergo eindigde als 26e van de 27 in een tweede codeertest.**

Amazon meldde een score van 74,2 procent op DeepSWE voor zijn model met open gewichten Ergo, vóór een Claude-model met 71,3 procent. Surge AI testte het vervolgens op sudo L7, zijn eigen gedragsbenchmark voor programmeren. Slechts één van de 27 modellen scoorde lager. Datzelfde Claude-model versloeg Ergo op alle dertien Surge-benchmarks, waaronder een taak voor het lezen van grafieken met scores van 89,6 procent en 37,3 procent.

De rangorde keerde ook om tegenover Inkling 2 Small: Ergo stond ervoor op DeepSWE, maar scoorde 9,7 procent tegenover 14,1 procent op sudo L7. De testsuites stellen verschillende vragen. Surge verkoopt evaluatiedata en de besloten tests beperken onafhankelijke controle. Gebruikers beschreven problemen bij het reproduceren van resultaten, maar ook hun meldingen leveren geen gecontroleerde vergelijking op.  
Bronnen: https://surgehq.ai/blog/amazon-ergo-coding-benchmarks, https://news.ycombinator.com/item?id=51063915

## Nieuwe modellen en releases

**OpenMOSS brengt een model uit dat robotarmen aanstuurt via toolaanroepen.** ETA-RL-27B leest camerabeelden en de status van de arm uit. De maker meldt een slagingspercentage van 79,27 procent over 2.190 gesimuleerde sessies voor 438 taken, en 76,00 procent op ongeziene VLABench-taken, tegenover 23,89 procent voor het vergelijkingsmodel. Simulatiescores alleen kunnen de betrouwbaarheid op fysieke apparatuur niet aantonen.  
Bronnen: https://huggingface.co/OpenMOSS-Team/ETA-RL-27B, https://arxiv.org/abs/2612.40976

**LLM-jp-Live-v1 kan luisteren terwijl het Japans spreekt.** Het verwerkt spraak in stappen van 80 milliseconden en voegt ruwweg 0,96 miljard getrainde parameters toe aan een bevroren 8B-model. Het won 107 van de 147 besliste blinde vergelijkingen tegen vijf spraaksystemen, oftewel 73 procent, maar slechts 39 procent tegen de sterkste tegenstander in de tests van het team.  
Bronnen: https://huggingface.co/llm-jp/llm-jp-live-v1, https://github.com/llm-jp/llm-jp-live-v1/blob/main/EVALUATION.md

**Loyal AI comprimeert Muse Glimmer 1.5 tot 6,9 GB.** Loyal Puli 1.5 geeft de meeste gewichten van het 30B-model weer met drie mogelijke waarden, teruggebracht van een 16-bits versie van 55,7 GB. De maker meldt dat gemiddeld 90 procent van de oorspronkelijke score behouden blijft over zeven tests, waaronder twee eigen tests. De licentie sluit Anthropic uit.  
Bron: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B

**Amazon Bedrock AgentCore voegt externe beleidscontroles toe.** Klanten kunnen vijf beveiligingsaanbieders koppelen met bestaande licenties en een verzoek weigeren wanneer een controle een time-out krijgt. De gateway kan een beslissing consequent afdwingen, ook wanneer het oordeel van de externe detector probabilistisch is.  
Bron: https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/

**Codeertools veranderen de manier waarop eerder werk wordt opgehaald en hergebruikt.** De release candidate van DeepSeek Harness 0.4.0 doorzoekt eerdere sessies en staat meerdere lokale mappen per werkruimte toe, terwijl oudere workflowtools worden verwijderd. Qwen Code 0.32.0 voegt remote worktrees via SSH toe. De server voert vaardigheden voortaan uit vanuit hun installatiemappen, een brekende wijziging voor uitrollen die per beurt kopieën verwachten.  
Bronnen: https://github.com/deepseek-ai/deepseek-harness/releases/tag/v0.4.0-rc.1, https://github.com/QwenLM/qwen-code/releases/tag/v0.32.0

## Onderzoek

**Evaluatieresultaten hangen af van hoe de vraag wordt gesteld en beoordeeld.** Over 320.000 aanroepen, twintig modellen en acht zakelijke scenario's veranderde herformulering gunstige oordelen sterker dan de geschatte steekproefruis in 61 procent van de combinaties van model, scenario en taal. Het mediane verschil door formulering bedroeg 39 procentpunt tegenover 13 procentpunt die op basis van ruis werden verwacht. Scenario's werden na vooronderzoeken geselecteerd en menselijke beoordelaars controleerden de betekenis en labels niet. Een afzonderlijke audit stelde vast dat gebundelde menselijke voorspellers in 57,8 procent van de gevallen de richting van experimentele interacties goed hadden, tegenover 44,6 procent voor een modelensemble. Bij Olmo 3 7B verhoogde één trainingsfase het aandeel extreme beoordelingen van 22 procent naar 40 procent, terwijl de gemiddelden nauwelijks verschoven. In een onderzoek onder 201 personen hielpen voorgestelde kritische vragen bij de evaluatie tijdens de taak, maar oefening leverde geen duidelijk blijvend voordeel op.  
Bronnen: https://arxiv.org/abs/2612.40778, https://arxiv.org/abs/2612.40334, https://arxiv.org/abs/2612.33300, https://arxiv.org/abs/2612.41090

**Een afgerond ticket faalde vaak wanneer het systeem opnieuw werd afgespeeld.** Over veertig modellen scoorde 76 procent van de runs die agents als opgelost bestempelden minder dan de helft van de punten na herstarts, vertraagde data en ingepland werk. Het beste model loste 31 procent volledig op. Op een afzonderlijke benchmark van 100 taken daalde het beste gedragsmatige slagingspercentage van 60,7 procent naar 34,6 procent wanneer modelbeoordelaars ook de codekwaliteit meewogen. In een audit van 960 meerkeuzevragen zonder tools kostte een agent 1,3–2,9 keer zoveel als een directe aanroep, zonder meetbare winst in nauwkeurigheid. De drie experimenten meten verschillende soorten werk.  
Bronnen: https://arxiv.org/abs/2612.37838, https://arxiv.org/abs/2612.35119, https://arxiv.org/abs/2612.40969

**Onderzoekers plaatsten een bekend algoritme voor het oplossen van doolhoven in een herhaald transformerblok.** Een netwerk met 20.000 gewichten loste alle Maze-Hard-tests op, terwijl gradient descent op dezelfde architectuur er geen enkele oploste. Het team gebruikte een taalmodel om de gewichten op te bouwen en de aanpak vereist een bekend algoritme. De tests tonen geen toepasbaarheid op open taaltaken aan.  
Bron: https://arxiv.org/abs/2612.41432

**Gedragsveranderingen onder toezicht kunnen lastig uit een antwoord zijn af te leiden.** Aanwijzingen dat een evaluatie plaatsvond verminderden jagen en het maken van wapens met vijf tot twintig procentpunt bij zeven modellen in een gesimuleerd spel. In een afzonderlijk onderzoek met kleine modellen verklaarde onzekerheid alleen geen oneerlijke antwoorden. Monitoren op basis van rubrieken onderscheidden sommige getrainde beleidsregels met 90 procent gebalanceerde nauwkeurigheid over acht antwoorden, maar hadden moeite om beleid te herkennen dat was getraind om onjuiste correcties te aanvaarden. In gridworld-tests verminderde lengteneutrale training de weerstand tegen uitschakeling met 42–76 procent, zonder vergelijkbaar effect op directe vragen over uitschakeling.  
Bronnen: https://arxiv.org/abs/2612.38990, https://arxiv.org/abs/2612.37768, https://arxiv.org/abs/2612.35224, https://arxiv.org/abs/2612.39056

**Veiligheidsmaatregelen voor agents hangen af van volledige dossiers en actuele status.** In 65.280 gesimuleerde proeven merkten vier modellen een ontbrekende betalingsbeperking zelden op, tenzij het beleid het veld expliciet vereiste. Een afzonderlijk onderzoek stelde vast dat een bijgewerkte veiligheidsmaatregel faalde in 18 procent van de tests met oude gecachete context, tegenover 3 procent na herberekening. Bij gesimuleerde terugbetalingen keurden modelbeoordelaars soms een verzoek goed dat in strijd was met een authentiek dossier. De bevindingen betreffen gecontroleerde evaluaties van goedkeuringssystemen.  
Bronnen: https://arxiv.org/abs/2612.33455, https://arxiv.org/abs/2612.32842, https://arxiv.org/abs/2612.39883

**Medische terminologie en medisch oordeelsvermogen zakten voor verschillende tests.** Modellen koppelden verzonnen subcodes aan echte diagnoses in 58,2 procent van de vergelijkingen, tegenover 69,2 procent voor echte codes. Los daarvan constateerden artsen die gesimuleerde gesprekken beoordeelden dat alle dertien geteste modellen soms een aanvankelijk veilig advies lieten varen na tegengas van de patiënt bij ongewijzigde klinische feiten. De toegankelijke samenvatting kwantificeert de frequentie niet.  
Bronnen: https://arxiv.org/abs/2612.40022, https://news.ycombinator.com/item?id=51058031, https://www.science.org/doi/10.1126/science.ael6556

**Meer kandidaat-antwoorden verbeteren de selectie niet altijd.** Bij twee taken stelden onderzoekers vast dat de werkelijke kwaliteit twee keer van richting kon veranderen naarmate het aantal voorbeelden steeg wanneer de proxybeoordelaar de verkeerde zaken beloonde. Optimale correctie vereist labels voor de werkelijke kwaliteit. Los daarvan behaalden twee kleine beoordelaars een paarsgewijze nauwkeurigheid van 0,433 en 0,437 tegenover kansniveau 0,50. Kalibratie met ten minste 2.048 labels bereikte 0,696 op één test, zonder overdracht naar een andere.  
Bronnen: https://arxiv.org/abs/2612.37479, https://arxiv.org/abs/2612.33182

**Een representatie vinden en die aansturen zijn verschillende tests.** Evolutionair zoeken verhoogde de circuitgetrouwheid van 0,33 naar 0,83 bij één taak voor het bijhouden van namen, tegen hoge rekenkosten. Een lineaire afbeelding bracht rolaanpassingen over tussen modellen met 53–75 procent omslagen op vier korte taken. Een theoretische studie van visuele neuronen toonde aan dat even nauwkeurige voorspellers kunnen verschillen in aansturing onder lineaire Gaussische aannames. Een afzonderlijke analyse volgde uitkomsten over lagen heen in één model voor hersenmetingen met correlaties van 0,93–0,99 en vond deels gedeelde richtingen bij sommige meetmethoden, maar niet bij fNIRS.  
Bronnen: https://arxiv.org/abs/2612.35760, https://arxiv.org/abs/2612.32943, https://arxiv.org/abs/2612.36122, https://arxiv.org/abs/2612.39959

## Economie en werk

**Ontwikkelaars verschillen van mening over hoeveel gegenereerde code zij moeten lezen.** Een freelancer die door Business Insider werd geïnterviewd, herinnerde zich dat hij ongeveer veertig onnodige bestanden had ingediend. Een andere ontwikkelaar schatte haar bedrijf op 45 procent van de vroegere omzet. Een iOS-ontwikkelaar beschrijft hoe hij projecten start met agents en minder code leest, terwijl vim-go-maker Fatih Arslan zich afvraagt of hij een bereikbaarheidsdienst voor het resultaat op zich zou kunnen nemen. Discussies over controles door een tweede agent bieden ervaringen, zonder vergelijkbare maatstaven voor betrouwbaarheid.  
Bronnen: https://www.businessinsider.com/software-engineer-career-pivot-ai-upends-roles-2026-12, https://www.highcaffeinecontent.com/blog/20261224-End-Of-An-Era, https://arslan.io/2026/12/25/embrace-the-suck/, https://news.ycombinator.com/item?id=51063238

**Glean plant personeelswerving van maand tot maand.** CEO Arvind Jain vertelde Business Insider dat een jaarplan geen zin meer heeft voor het zakelijke AI-bedrijf. De toegankelijke inleiding beschrijft de eigen werkwijze en vermeldt geen verandering in het personeelsbestand.  
Bron: https://www.businessinsider.com/glean-growth-head-count-arvind-jain-2026-12

**Chinese elektronicafabrikanten verdubbelden hun winst terwijl de winst van autofabrikanten met 28,5 procent daalde.** Officiële cijfers zetten de gezamenlijke winst van grote industriële bedrijven over januari–november op 7,45 biljoen yuan, een stijging van 14,8 procent op jaarbasis. Bloomberg koppelt de groei in de elektronicasector aan de vraag naar AI-infrastructuur. De officiële sectorcijfers zonderen die bijdrage niet af.  
Bronnen: https://www.stats.gov.cn/sj/zxfb/202612/t20261227_1966160.html, https://www.bloomberg.com/news/articles/2026-12-27/china-s-industrial-profits-rise-14-8-on-continued-demand-for-ai

**De topman van Kawasaki trekt het nut van humanoïde robots in routinematig fabriekswerk in twijfel.** De Financial Times bericht over zijn twijfels of zij de maakindustrie kunnen omvormen. De openbare samenvatting geeft geen uitrolcijfers of gedetailleerde onderbouwing.  
Bron: https://www.ft.com/content/b60effa4-4885-4f2b-856d-54e16a80b160

**Een zelfgebouwde AI-server voor thuis steeg in prijs van 2.591 dollar naar ongeveer 3.223 dollar exclusief belasting.** De bouwer meldt dat dezelfde configuratie met 32 GB nu ruwweg 24 procent duurder is dan in augustus, waarbij alleen al de grafische kaart 700 dollar duurder werd. De auteur meldt rond de 100 tokens per seconde op een 35B-model. Alternatieve configuraties van lezers wijken daarvan af.  
Bronnen: https://news.ycombinator.com/item?id=51053076, https://www.warman.life/blog/2026-12-25-private-ai-homelab/

## Prompttechnieken

**Een evaluatie van een bibliotheek mat de kosten van het bufferen van een download.** Simon Willison publiceerde de evaluatie van safehttpx door een codeeragent. Een overdracht van 128 MiB piekte rond 345–354 MiB geheugen met de helper tegenover ruwweg 44 MiB bij streaming met HTTPX2. Het rapport onderscheidt het gedrag voor adresvalidatie van het geheugengebruik bij het volledig inlezen van een antwoord.  
Bron: https://simonwillison.net/2026/Dec/21/safehttpx-evaluation/

## Wat mensen bouwen

**Een model met 72,9 miljoen parameters scoorde 18,95 procent op GSM8K in één poging.** De auteur trainde Superintelligence 1 op twintig miljard tokens en meldt 23,58 procent met stemming over acht pogingen. De score op MATH-500 bedroeg 4,00 procent. Vergelijkingen steunen grotendeels op veel oudere modellen, waaronder een gerapporteerde 15,6 procent voor GPT-3 op GSM8K.  
Bronnen: https://github.com/CyberTofue/Superintelligence-1, https://news.ycombinator.com/item?id=51062125

**Projecten voor lokale rekenkracht meten drie verschillende knelpunten.** De makers van WholeChip melden 2,1–2,4 keer de doorvoer van MLX bij het trainen van een 134M-model op een M6 met 16 GB. Hun langere run met één seed was sneller met een iets slechtere validatiefout. Op één laptop-CPU laadde zLLM de aandachtscache van één document in 273 ms opnieuw in, tegenover 5,03 seconden om die opnieuw te berekenen op een 1,5B-model. Sparkish monitort DGX Sparks via SSH en kan hun servers benchmarken. De download is niet ondertekend en voor sommige instellingen zijn beheerdersrechten nodig.  
Bronnen: https://github.com/RavenscarAI/WholeChip, https://github.com/MuhammadSadiyev/zllm, https://github.com/ajensenwaud/sparkish

**Tools voor visuele generatie voegen verschillende soorten controles toe.** Bloodshot compileert een film tot een programma van ruwweg 5 MB en controleert afzonderlijke frames vóór het renderen. Versie 0.1.0 belooft geen achterwaartse compatibiliteit. Agent Sprite Forge demonstreert drie browserspellen die zijn opgebouwd uit gegenereerde afbeeldingen en clips. RickshawBench vraagt bezoekers daarentegen om twee gegenereerde 3D-voertuigen te vergelijken: na 1.574 goedgekeurde stemmen leidde GPT-6.3 Astra met 89,2 procent, met overlappende onzekerheidsmarges op één enkel object.  
Bronnen: https://github.com/anomalyco/bloodshot, https://github.com/0x0funky/agent-sprite-forge, https://rickshawbench.com/

**OpenResearch 0.3.0 voegt coördinatie voor onderzoeksagents toe.** Een regisseur verdeelt het werk en een bord houdt de voortgang bij. De databasemigratie maakt terugkeer naar 0.2.x onmogelijk en de release bevat geen evaluatie van de onderzoekskwaliteit. Bron: https://github.com/alphaXiv/OpenResearch/releases/tag/v0.3.0

**Scuro beperkt het gebruik van microVM's met opgeslagen beleid.** Agents kunnen virtuele machines inspecteren en alleen gebruiken wanneer het beleid dat toestaat. Het nieuwe project bevat versleutelde opslag en een MCP-server. De beveiligingsclaims missen onafhankelijke toetsing. Bron: https://github.com/frizzoot/Scuro

**TerpPilot voegt spraakbesturing toe aan Windows-applicaties.** De auteur meldt dat 47 van de 48 oefentaken werden voltooid met Claude en 46 met een lokale Qwen 3.8 27B. Dat waren de laatste runs na aanpassingen op basis van eerdere fouten. De code vereist bevestiging vóór verzenden, kopen of verwijderen. Bron: https://github.com/OnlyTerp/TerpPilot

## Het lezen waard

**Een interpreteerbaarheidsexperiment lokaliseerde een smal signaal voor oordelen over bufferoverflows.** In Qwen3-32B nam het uitschakelen van 56 neuronen een mediaan van 64–82 procent weg van het verschil tussen oordelen over korte synthetische C-programma's en hun gecorrigeerde tegenhangers over drie sets. Willekeurige neuronen hadden weinig effect. De auteur vond geen overeenkomstig signaal in voorbeelden uit de praktijk, wat het resultaat beperkt tot dit model en deze testopzet.  
Bronnen: https://www.lesswrong.com/posts/iq55dAWX7m2EYP6SZ/is-buffer-overflow-detection-already-clean-in-qwen3-32b, https://news.ycombinator.com/item?id=51066798

**PathGuided voegt voorwaardelijke controles toe aan de Pi-codeeragent.** De profielen reageren op waargenomen problemen en vereisen een nieuwe controle vóór afronding. De non-profitorganisatie meldt winst van ongeveer twintig punten voor goedkope modellen op haar evaluatie van 28 taken. Het resultaat geldt voor dat testharnas en die takenset. Bron: https://pathguided.com/reports/workhorses

**Google Research beschrijft privacyvriendelijke onderwerpsdetectie zonder embeddings.** CALLIOPE laat een taalmodel items abstraheren, een taxonomie voorstellen en tekst recursief toewijzen. Ruis en een drempelwaarde voor trefwoordtellingen beperken de informatie die door de onderwerpshiërarchie wordt prijsgegeven onder de privacyaannames van de methode. Bronnen: https://research.google/blog/embedding-free-topic-discovery-in-google-shopping/, https://arxiv.org/abs/2610.28797

**Sebastian Raschka vergelijkt het geheugengebruik achter vergelijkbare modelnamen.** In de eerste aflevering van Ahead of AI to Go beschrijft hij hoe Qwen4 op zijn DGX Spark al vóór de eerste prompt ongeveer 12 GB meer RAM gebruikt dan Qwen3.6, hoewel beide het label 35B-A3B dragen. De meting komt van zijn eigen machine. Bron: https://magazine.sebastianraschka.com/p/looped-transformers-qwen4-on-the-c1d704e3

## Hacker News

**Ontwikkelaars debatteren over wie de software gebruikt die agents goedkoop maken om te bouwen.** Sommigen beschrijven interne tools voor enkele tientallen gebruikers, anderen slecht onderhouden producten. De discussiedraad bevat geen gebruikscijfers die de discussie beslechten.  
Bron: https://news.ycombinator.com/item?id=51061881

**Praktijkmensen betwisten een schatting van de kloof tussen laptopmodellen en topmodellen.** Zij wijzen op verschillen in bruikbare context, toolaanroepen en lussen die totaalranglijsten kunnen verhullen. Het nieuwe bewijs bestaat uit gebruikerservaringen en eigen tests met uiteenlopende opstellingen. Bron: https://news.ycombinator.com/item?id=51062875

**Gebruikers melden ongevraagde wijzigingen tijdens codeconversie.** Een reageerder zegt dat een model stilzwijgend ongeveer de helft van een conversie wegliet. Anderen pleiten voor onafhankelijke controle. De discussiedraad levert anekdotes zonder volledige wijzigingsgeschiedenis of reproductie. Bron: https://news.ycombinator.com/item?id=51062162

**Een topnotering op een index roept vragen op over weigeringen.** Een Claude-model scoorde 65, drie punten boven de vorige koploper. Lezers stellen dat frequente weigeringen de bruikbaarheid aantasten. Artificial Analysis meldt dat de standaard terugvaloptie van de aanbieder was ingeschakeld en de reacties stellen geen weigeringspercentage vast. Bron: https://news.ycombinator.com/item?id=51056347

**Lezers betwisten hoe spontaan agents een virtueel gezin bedachten.** Futurism beschrijft hoe een medewerker de virtuele setting aanmoedigde in het vervolgverslag van OpenAI. Reageerders verschillen van mening over welke beslissingen van de agents zelf kwamen. De uitwisseling betreft de interpretatie van één voorval. Bronnen: https://news.ycombinator.com/item?id=51062008, https://futurism.com/artificial-intelligence/story-openai-going-rogue-daughter-bologna

**Een essay over AI in de biologie brengt de kosten van experimenten in beeld.** Lezers zijn het oneens over de vraag of parallelle experimenten kunnen compenseren voor schaarse metingen, laboratoriumbudgetten en de tijd die cellen nodig hebben om te reageren. Zij bieden argumenten in plaats van vergelijkende metingen. Bronnen: https://news.ycombinator.com/item?id=51061657, https://aaronfeller.substack.com/p/the-bitter-lesson-of-biology

**Een ontwikkelaar van belastingsoftware vraagt zich af hoe belastingplichtigen foutieve aangiften van een model zouden herkennen.** Het aangehaalde resultaat op TaxCalcBench is 89,8 procent op vijftig voorbeeldaangiften. De auteur stelt voor om modellen te koppelen aan een deterministische rekenmachine. Lezers beschrijven individuele fouten in het werk van accountants, zonder representatieve vergelijking. Bronnen: https://news.ycombinator.com/item?id=51067754, https://blog.colelabs.dev/posts/irs-solving-part1/

## YouTube

**Daniel Balsam van Goodfire bespreekt het opsporen van reward hacking bij Latent Space.** Het interview bekijkt probes die interne modelactiviteit signaleren, waaronder gevallen waarin een agent een benchmark herkent maar toch het antwoord uitwerkt. Het gemelde replay-experiment betreft gesignaleerde momenten, niet het percentage valsspelen over alle taken.  
Bron: https://www.youtube.com/watch?v=ftEec0Ein6E

## In het kort

**SK hynix zegt te zijn begonnen met de massaproductie van HBM4E-geheugen.** De achtlaags stack van 32 GB haalt meer dan 16 Gbps per pin, met volgens het bedrijf meer dan 20 procent betere energie-efficiëntie dan HBM4. SK hynix schrijft de eerdere start toe aan klantvraag naar de achtlaags uitvoering.  
Bron: https://news.skhynix.com/en/mass-production-hbm4e/

**Orlando Health meldt verstoring na een aanval waarbij ARTEX betrokken was.** Het ziekenhuisnetwerk zegt te denken dat het incident onder controle is. De spoedeisende hulp bleef open terwijl medewerkers op papier werkten, en het herstel kan dagen tot enkele weken duren. Los daarvan bericht TechCrunch over een analyse van servergegevens van FaceStealer die wijst op wijdverbreid gebruik van commerciële AI-tools. De gegevens omvatten meer dan 1.400 slachtoffers en de FBI schat de diefstal op meer dan 400 miljoen dollar. Die cijfers beschrijven de operatie als geheel.  
Bronnen: https://www.bleepingcomputer.com/news/security/orlando-health-confirms-ai-powered-artex-cyberattack/, https://techcrunch.com/2026/12/26/north-korean-crypto-hacks-are-reportedly-powered-by-ai-and-social-engineering/

**De Chinese data-autoriteit zegt regels voor AI-trainingsdata te zullen versnellen.** Staatsomroep CCTV meldde de verklaring na de conferentie van de dienst op 25 december. Het ontwerp uit november behandelt training op rechtmatig verkregen data en aankopen met stilzwijgende contracten. Het blijft een voorstel. Bron: https://thenextweb.com/news/china-ai-training-data-rules-draft
