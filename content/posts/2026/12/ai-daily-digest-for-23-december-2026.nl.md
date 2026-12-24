+++
title = "Dagelijks AI-overzicht – 23 december 2026"
slug = "dagelijks-ai-overzicht-23-december-2026"
description = "Indeed zag het AI-gebruik op de werkvloer in acht landen stijgen, Italië opende een onderzoek naar Gemini-abonnementen en NVIDIA bracht een model met aanpasbare rekenkracht uit."
tags = ["business", "models", "research", "agents"]
date = 2026-12-23T04:01:43+01:00
draft = false
+++

## Belangrijkste nieuws

**Het AI-gebruik op de werkvloer steeg in acht landen van 44 naar 53 procent.**

Indeed Hiring Lab telde werknemers die minstens twee of drie keer per maand AI op het werk gebruikten. In elk land nam het gebruik toe. Toch groeide de kloof tussen hogeropgeleiden en werknemers met hooguit middelbaar onderwijs van 28 naar 31 procentpunt. Tussen kenniswerkers en uitvoerende werknemers liep het verschil op van 32 naar 36 punten.

Ongeveer zes op de tien werknemers gaven aan enige vorm van training van hun werkgever te hebben gekregen. Het aandeel dat vreest dat AI hun eigen baan kan overnemen, steeg van 27 naar 30 procent. Omdat de enquêtes in opeenvolgende jaren verschillende mensen ondervroegen, kunnen ze niet aantonen hoe het gebruik van AI de vooruitzichten van een individuele werknemer heeft veranderd.

Bron: https://hiringlab.indeed.com/2026/12/22/ai-use-is-spreading-so-are-expectations-and-concerns/

**Italië onderzoekt hoe Google de gebruikslimieten van Gemini-abonnementen heeft gewijzigd.**

De mededingingsautoriteit bekijkt wat klanten wisten over de hoeveelheid gebruik die hun abonnement omvatte. Volgens de wijziging die de toezichthouder beschrijft, hangt het tegoed af van de rekenkracht die een verzoek verbruikt. Een abonnee die prompts telt, kan zijn tegoed daardoor sneller uitputten dan verwacht.

De autoriteit onderzoekt welke kennisgeving klanten ontvingen en of zij konden opzeggen of hun eerdere voorwaarden konden behouden. Ze opende ook een afzonderlijk onderzoek naar de uurlimieten voor cloudgaming van Microsoft. Beide zaken draaien om wijzigingen aan een digitale dienst tijdens een lopend abonnement. De zaak tegen Google loopt nog.

Bronnen: https://en.agcm.it/en/media/press-releases/2026/12/PS13224-PS13238, https://www.theregister.com/saas/2026/12/22/italy-probes-google-and-microsoft-over-moving-subscription-goalposts/5318161, https://www.theregister.com/a/5318161

**NVIDIA’s Dory2.0 laat één model van vier miljard parameters meer rekenkracht inzetten voor geselecteerde verzoeken.**

Dezelfde gewichten ondersteunen één tot vier doorgangen door een gedeeld blok van 24 lagen. NVIDIA meldt dat de overstap van één naar vier doorgangen de score op AIME25 verhoogde van 74,8 naar 94,6 en op SWE-bench Verified van 47,1 naar 65,5. De langere berekening binnen het model ging gepaard met 44 procent minder outputtokens.

NVIDIA schat dat twee doorgangen per opgeloste taak minder kosten dan één op tien van de dertien benchmarks. Die vergelijking neemt het slagingspercentage mee. Ze garandeert geen lagere prijs voor elk afzonderlijk verzoek. Volgens de modelkaart hebben vLLM-gebruikers nog steeds een aparte branch nodig.

Bronnen: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, https://research.nvidia.com/labs/nemotron/dory2.0/

**Aktor Lab stelde vast dat 17,48 procent van de gemeten expertneuronen in een NemoChonk-preview volledig inactief was.**

Lasse en Niklas Lenz bouwden weight-xray om openbare checkpoints in delen te inspecteren. De scanner leest headers en bytebereiken en maakt onderscheid tussen een op zichzelf staande nul en een hele rij of kolom die niets bijdraagt. Voor de 422B Flash-preview schatten de auteurs dat ongeveer 14,6 procent van het checkpoint kan worden verwijderd vóór uitlijningsvereisten.

Het overeenkomstige aandeel neuronen bedroeg 1,90 procent in de kleinere Nano-preview en nul in twee andere modellen. De praktische besparing hangt af van hoe de resterende gewichten worden opgeslagen. De compactste expertspecifieke indeling vereist ondersteuning in de inferentie-engine.

Bron: https://github.com/aktor-lab/weight-xray

**Epoch AI schat een gemiddelde achterstand van elf maanden voor open modellen van laptopformaat.**

Avery Yen vergeleek recordbrekende open modellen onder 40 miljard parameters met de beste modellen op de vaardigheidsindex van Epoch. Een trendlijn vanaf januari 2024 levert een gemiddelde vertraging van 11,2 maanden op, met een 90-procentinterval van 9,8 tot 12,2 maanden. De berekende kloof groeide in deze periode doordat de leidende modellen sneller vooruitgingen.

De keuze van de taak maakt verschil. Tests voor codeeragenten en STEM-redeneren wijzen op een achterstand van ruwweg vijf tot zeven maanden. Voor offline feitenkennis lag die rond de 28 maanden. Slechts drie directe vergelijkingen onderbouwen de analyse van hoeveel kwantisering de uitkomst verandert.

Bron: https://epoch.ai/data-insights/laptop-open-models-eci-gap

## Nieuwe modellen en releases

**Meta opende Muse Network voor gesprekken tussen persoonlijke agenten.** Verbonden gebruikers kunnen plannen en agenda’s afstemmen en het gesprek inzien. Meta stelt dat een agent standaard eerst toestemming vraagt voordat hij extra gegevens deelt.

Bron: https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/

**OpenAI voegde financiële zoekfuncties en bronopnamen toe aan ChatGPT for Financial Services.** Analisten kunnen vanuit een regel in een transcript direct naar de opname gaan of term sheets vergelijken die per e-mail zijn doorgestuurd. OpenAI testte Astra op 56 interne banktaken.

Bron: https://openai.com/index/chatgpt-financial-services-updates

**Mistral kondigde een wetenschapsteam van ongeveer een dozijn onderzoekers aan.** Onder de partners bevinden zich CERN en INRIA. Het bedrijf beloofde een open wiskundedataset en meldt een olympiaderesultaat van 42/42 voor Mistral 5 Flash onder eigen testomstandigheden.

Bronnen: https://mistral.ai/news/mistral-discovery/, https://news.ycombinator.com/item?id=51008586

**Twee modelreleases laten gebruikers kiezen hoe een beslissing tot stand komt.** De zeven Synth-Ethics-modellen van Pleias accepteren een van 16 ethische kaders. RefineICL-2 van Ant voorspelt nieuwe tabelrijen op basis van gelabelde voorbeelden en biedt een extra stap voor kenmerkaanpassing. De licentie sluit Anthropic uit.

Bronnen: https://huggingface.co/PleIAs/Qwen3.5-9B-synth-ethics, https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2

**De drafter van OpenEuroLLM versnelde één Prelude-verzoek veel sterker dan een batch van 64.** Op een RTX PRO 6000 meldt de modelkaart 83,6 tegenover 209,8 tokens per seconde voor één verzoek. Bij een batchgrootte van 64 daalde de versnelling tot een factor 1,10.

Bron: https://huggingface.co/openeurollm/prelude-sft-v0.1-DFlash2

**Claude Code wijzigde standaardinstellingen en de API kreeg een manier om onderbroken antwoorden te hervatten.** Versie 2.1.354 start de nieuwe modellen op gemiddeld redeneerniveau. De API-bèta geeft bij daarvoor in aanmerking komende onderbrekingen een token terug. Applicaties die gestructureerde uitvoer gebruiken, moeten ook gevallen afhandelen waarin het antwoord buiten het gevraagde schema valt.

Bronnen: https://code.claude.com/docs/en/changelog, https://platform.claude.com/docs/en/release-notes/overview, https://news.ycombinator.com/item?id=51000342, https://platform.claude.com/docs/en/build-with-claude/structured-outputs/output-that-never-matches

**Codex CLI 0.180.0 maakte automatische goedkeuringscontrole de standaard in geschikte sessies.** Expliciete keuzes en beheerde beleidsregels blijven van kracht. De release stelt ook instellingen voor het redeneerniveau beschikbaar voor uitvoeringen via de opdrachtregel en beoordelingen.

Bron: https://github.com/openai/codex/releases/tag/rust-v0.180.0

**SGLang 1.0.1 kan middelste lagen herhalen zonder opnieuw te trainen.** De releaseopmerkingen melden een winst van 7,6 punten op AIME 2025 voor gpt-oss-20b op een laag redeneerniveau. Het model gebruikte ongeveer 40 procent meer redeneertokens.

Bron: https://github.com/sgl-project/sglang/releases/tag/v1.0.1

**Perplexity hield zijn zoekprijs op 1 dollar per duizend verzoeken.** Het bedrijf meldt een mediane latentie van 130 ms en een gemiddelde van 73,3 procent over twaalf benchmarkgroepen voor zijn snelle pakket. De meeste tests in de vergelijking waren intern.

Bron: https://www.perplexity.ai/hub/blog/improving-perplexity-search-api

## Onderzoek

**Modellen kunnen een feit ophalen en er toch niet in slagen het te gebruiken.** Een preprint wees uit dat het toevoegen van een zwakkere ondersteunende passage bij tien modellen soms de kans op het juiste antwoord verlaagde. In twee kleine personalisatiestudies riepen adapters feiten in 94 procent van de gevallen rechtstreeks op, maar pasten ze die slechts in 6 procent van de gevallen spontaan toe. Kyutai publiceerde 206.000 vragen om te volgen welke nieuwsfeiten latere training overleven.

Bronnen: https://arxiv.org/abs/2612.36181, https://arxiv.org/abs/2612.33143, https://arxiv.org/abs/2612.34737

**Oordelen van andere modellen beïnvloedden modelbeslissingen zelfs wanneer het bewijs gelijk bleef.** Vier preprints onderzoeken bronlabels, overeenstemming tussen modellen, fotovoorkeuren en vragen over medische beelden. In de medische tests vergrootten overtuigende uitleggen het aantal schadelijke antwoordwijzigingen met 7,0 tot 37,9 punten wanneer andere modellen het fout hadden. Bij de fototaak verminderde het vastleggen van observaties vóór het zien van andermans keuzes het aantal omkeringen.

Bronnen: https://arxiv.org/abs/2612.33793, https://arxiv.org/abs/2612.35918, https://arxiv.org/abs/2612.35340, https://arxiv.org/abs/2612.33710

**Vooruitgang op SWE-bench generaliseert gemakkelijker naar nieuwe taken in vertrouwde repositories.** Onder die voorwaarde konden de auteurs de historische stijging van 74,8 punten staven. Twaalf repositories leverden veel zwakker bewijs op voor de prestaties op een nieuwe repository.

Bron: https://arxiv.org/abs/2612.36344

**Schermgeschiedenis stuurde een agent naar de oude positie van een knop.** In opnamen met bewegende doelen zakte de nauwkeurigheid van een model met acht miljard parameters van 85 naar 9 procent wanneer het eerdere frames kreeg. Door het doel uit de geschiedenis te kiezen en het vervolgens in het huidige frame te lokaliseren, steeg de nauwkeurigheid weer naar 81 procent.

Bron: https://arxiv.org/abs/2612.33907

**Vier studies onderzoeken hoe modellen relaties representeren.** Onderzoekers achterhaalden categorierangschikking uit activaties, volgden de afnemende diversiteit over 71 wiskundestrategieën, droegen feitelijke informatie tussen modellen over met een mediaan van 72,5 procent van de nauwkeurigheid binnen één model, en verbeterden embeddings voor hiërarchieën van zelfstandige naamwoorden op WordNet. Elk resultaat betreft de eigen taak en representatie.

Bronnen: https://arxiv.org/abs/2612.35440, https://arxiv.org/abs/2612.33618, https://arxiv.org/abs/2612.33762, https://arxiv.org/abs/2612.32595

## Economie en werk

**METR testte of de monitoring van Anthropic gesimuleerde ongeautoriseerde uitrollen zou opmerken.** Twee ingebedde onderzoekers voerden 861 simulaties uit. Zeventien bereikten menselijke beoordelaars en geen enkele leidde tot een melding. De bijbehorende beoordeling legt verborgen regelovertredingen vast. De waarnemingen betreffen de geteste controles en bewijzen niet dat een echte uitrol onopgemerkt bleef.

Bronnen: https://metr.org/blog/2026-12-22-anthropic-control-assessment/, https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/, https://www.aljazeera.com/economy/2026/12/23/anthropics-safety-controls-insufficient-to-stop-rogue-ai-researchers-say, https://www.bloomberg.com/news/articles/2026-12-22/anthropic-s-ai-infeasible-for-humans-to-fully-monitor-evaluator-warns

**De invoering van codeerassistenten viel samen met meer releases bij verspreide teams.** Een preprint over 7.074 teams bij één bedrijf meldt 7 procent meer releases en 92 procent meer code-inzendingen en beoordelingsverzoeken. De winst was groter wanneer junioren ver van de tijdzones van senioren werkten. De samenvatting geeft geen maatstaf voor fouten.

Bron: https://arxiv.org/abs/2612.32963

**IPPR berekende in het zwartste scenario een jaarlijks Brits belastingtekort van 110 miljard pond.** Het scenario voor 2036–37 gaat ervan uit dat arbeid tien procentpunt van het inkomensaandeel verliest en dat een groot deel van de winst naar het buitenland vloeit. Andere scenario’s geven andere uitkomsten. Het bedrag is uitgedrukt in prijzen van vandaag.

Bronnen: https://www.holyrood.com/news/view,ai-could-cost-110bn-in-lost-taxes-think-tank-warns, https://www.theregister.com/ai-and-ml/2026/12/22/ai-layoffs-could-deprive-the-uk-of-enough-tax-to-pay-all-the-bills/5317982

**Studies naar beroepstoegang maken onderscheid tussen toegang tot tools en verworven expertise.** Aan twee universiteiten gebruikte 86 procent van de 96 ondervraagde informaticastudenten meerdere keren per week generatieve AI. Een ander team zette agenten in om de toegangsregels voor 53 beroepen in 48 rechtsgebieden in kaart te brengen en controleerde een kleine steekproef handmatig. Een theoretisch artikel stelt dat goedkopere concepten de concurrentie om schaarse banen of subsidies onder vaste beoordelingscriteria kunnen verscherpen.

Bronnen: https://arxiv.org/abs/2612.31456, https://arxiv.org/abs/2612.33717, https://arxiv.org/abs/2612.31648

**De Amerikaanse vacature-index van Indeed bereikte op 11 december 107,5.** De basis van 100 ligt in februari 2020. De geadverteerde lonen in de softwaresector stegen in twaalf maanden met 3,7 procent. Vacatures meten wervingsintenties en geadverteerde salarissen.

Bron: https://hiringlab.indeed.com/2026/12/22/us-labor-market-snapshot-december-2026/

**Mistral vermeldt Max voor 74,99 dollar per maand exclusief belasting.** Het tegoed voor Vibe is vijf keer zo groot als dat van het Pro-abonnement van 14,99 dollar. De prijspagina noemt geen lanceringsdatum.

Bronnen: https://mistral.ai/pricing/, https://news.ycombinator.com/item?id=51014479

**Anthropic verduidelijkte de bewaartermijnen voor zijn nieuwe Opus-model op de self-serve API.** De standaardtermijn is 30 dagen, met beperkte uitzonderingen. Zakelijke klanten kunnen nulbewaring krijgen en andere klanten kunnen een aanvraag indienen. Los daarvan lanceerde OpenRouter geverifieerde nulbewaring voor 127 modellen.

Bronnen: https://claude.com/changelog/claude-opus-5-6-data-retention, https://news.ycombinator.com/item?id=51009951, https://support.claude.com/en/articles/15425996-data-retention-practices-for-covered-models, https://news.ycombinator.com/item?id=51012951, https://openrouter.ai/blog/announcements/verified-zdr/

**Epoch schat dat AI-chips van NVIDIA 6–9 procent van de wereldwijde extreem-ultraviolette lithografiecapaciteit gebruiken.** De schatting volgt een productiestap die met andere geavanceerde chips wordt gedeeld. Het gaat om een model van machinegebruik en niet om het aantal machines dat NVIDIA bezit.

Bron: https://epoch.ai/data-insights/nvidia-euv-capacity-share

**DHL breidde zijn Noord-Amerikaanse robotvloot voor de feestdagenpiek met 43 procent uit.** Het bedrijf zegt dat de seizoensgebonden werving de afgelopen jaren rond de 7.000 mensen is gebleven. Los daarvan meldt Handelsblatt plannen voor een trainingscentrum voor humanoïde robots in een Bosch-fabriek voor elektrisch gereedschap bij Stuttgart, nadat de productie daar is gestopt.

Bronnen: https://www.supplychaindive.com/news/dhl-supply-chain-ramps-up-robot-use-during-peak-season/886470/, https://www.handelsblatt.com/technik/ki/roboter-das-planen-die-drei-deutschen-robotik-einhoerner-fuer-2027/100274881.html

## Prompttechnieken

**Een korter antwoord kan meer redeneertokens verbruiken.** Over 432.000 aanroepen vond een preprint dat het onderdrukken van zichtbaar stapsgewijs redeneren de antwoordlengte terugbracht tot 38 procent van de basislijn, terwijl de totale generatie steeg naar 117 procent. Afzonderlijke Sonnet-tests van Anthropic lieten zien dat het inperken van webzoekopdrachten het aantal aanroepen en inputtokens met minstens 30 procent verlaagde.

Bronnen: https://arxiv.org/abs/2612.33786, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6

**Gradiated trainde een classifier op een bevroren chatmodel.** De methode leest na het verwerken van de prompt de kansen voor de opties uit en past een kleine uitvoerlaag aan op minstens 500 gelabelde voorbeelden. Het bedrijf rapporteert zijn eigen resultaten op een Gemma 4-basis.

Bronnen: https://www.gradiated.com/library/train-your-own-decision-model/, https://news.ycombinator.com/item?id=51009503

## Wat mensen bouwen

**Projecten voor lokale inferentie verkennen de grenzen van consumentenhardware.** Baremetal.llm genereerde in een run van tien minuten 26,5 tokens per seconde op een POCO F3 zonder besturingssysteem. Llama.cpp voegde een FP8-attentioncache toe op Vulkan. De nieuwste release van Magnitude voegt een agent toe aan zijn engine voor modellen die over GPU, RAM en schijf zijn verdeeld.

Bronnen: https://github.com/quanliew28/baremetal.llm, https://github.com/ggml-org/llama.cpp/releases/tag/b13636, https://github.com/magnitudedev/magnitude/releases

**De maker van MemKernel vergeleek een geheugen van 128 KB met de volledige gespreksgeschiedenis.** Op honderd LongMemEval-S-vragen scoorden beide 73 procent, terwijl de kleinere opslag ongeveer 1.567 tokens per beurt gebruikte tegenover 108.106. Op LoCoMo bleef het achter bij de volledige geschiedenis. BigRabbit pakt een andere beperking aan door meerdere agenten op één consumenten-GPU te draaien.

Bronnen: https://github.com/flufy3d/MemKernel, https://github.com/ProjectDMX/BigRabbit

**Paraph geeft agenten toestemming om bewerkingen voor te stellen in een gedeeld Markdown-document.** Een mens accepteert de wijzigingen. Twee andere projecten richten zich op de werkomgeving rond een agent: de Werk-desktoppreview van n8n en de zelfgehoste chat van Rakazo met keuze uit model en sandbox.

Bronnen: https://github.com/mr-karan/paraph, https://news.ycombinator.com/item?id=51010129, https://github.com/n8n-io/werk, https://news.ycombinator.com/item?id=50992747, https://github.com/elie222/rakazo/releases

**Drie tools brengen verschillende controles voor 3D-objecten die door agenten zijn gemaakt.** Claude 3D Builds biedt een chatinterface voor printbare ontwerpen. Bob geeft agenten een modelleer- en renderengine van 1,16 MB. Davinci3D koppelt ze aan Blender en laat ze onderdelen opmeten.

Bronnen: https://claude.com/resources/articles/claude-3d-builds, https://github.com/Bndrwe/bob, https://github.com/lordamdal/davinci3d, https://news.ycombinator.com/item?id=50999395

**Eén enkel gewijzigd jaartal verschoof de AI-tekstscore van Pangram in een XDA-test van 74,66 naar 13,61 procent.** De voorbeelden van de ontwikkelaar tonen de gevoeligheid voor kleine aanpassingen. Bench Ghost volgt een ander evaluatieprobleem door weglatingen in benchmarktabellen bij lanceringen te tellen zonder motieven toe te schrijven.

Bronnen: https://www.xda-developers.com/spent-three-months-investigating-pangram-building-own-ai-detector/, https://lobste.rs/s/efuanp, https://bench-ghost.yonkshi.com/, https://news.ycombinator.com/item?id=50988989

## Het lezen waard

**Drie vLLM-experimenten kwantificeren verschillende kosten van het draaien van modellen.** Het overslaan van nulinvoer op Ergo versnelde de generatie met 7–10 procent bij een codeerwerklast. Het bit voor bit gelijk laten uitkomen van DeepSeek-uitvoer op H200 en GB200 kostte 50,7–147,9 procent meer tijd per token. Het scheiden van invoerverwerking en generatie voor Kimi op MI355X verbeterde het aantal tokens per dollar met 21,9–48,4 procent bij de veronderstelde uurprijs van de auteurs.

Bronnen: https://blog.vllm.ai/2026/12/22/ergo-activation-sparsity.html, https://blog.vllm.ai/2026/12/18/zero-mismatch-gb200-h200-deepseek-v41.html, https://blog.vllm.ai/2026/12/16/kimi-k31-pro-di-mi355x.html

**Natuurkundige Ben Safdi beschrijft hoe hij een donkeremateriesimulatie controleerde die door een agent was gebouwd.** Zijn verslag bevat aannames die het model invoerde zonder ze te vermelden. Peter Woit onderzoekt los daarvan de interpretatie van een recent theoretisch resultaat dat deels wordt toegeschreven aan het model van OpenAI.

Bronnen: https://www.anthropic.com/research/will-claude-discover-dark-matter, https://www.math.columbia.edu/~woit/wordpress/?p=16057

**Gary Gitton herleidde de herkomst van 13,28 miljoen regels in de Rattle-repository van Anthropic.** Zijn audit classificeert 70,3 procent als ports of herimplementaties van open-sourcecode en formele specificaties. Dat onderscheid doet ertoe wanneer de totale omvang van een repository wordt gebruikt om te schatten hoeveel code een agent heeft geproduceerd.

Bronnen: https://www.garygitton.com/notes/rattle-lineage-audit, https://news.ycombinator.com/item?id=51010508

**Softwareontwikkelaars beschrijven hoe zij AI-ondersteund werk controleren.** The Pragmatic Engineer publiceerde een selectie essays uit bijna honderd inzendingen. Programmeertalenonderzoeker Gabriel Scherer doet voorstellen voor hoe zijn vakgebied bijdragen zou moeten beoordelen.

Bronnen: https://newsletter.pragmaticengineer.com/p/essay-challenge-part-2, https://www.irif.fr/~scherer/ai/position-paper/ai-position-paper.pdf

**Twee podcasts vragen zich af wat een agentevaluatie informatief maakt.** Bij TWIML begint Carlos Guestrin met een kwaliteitsdrempel en voorbeelden van falen. In The Cognitive Revolution bespreekt de CEO van Kradle hoe prestaties van meerdere agenten over langere tijd in Minecraft worden gemeten.

Bronnen: https://twimlai.com/podcast/twimlai/self-improving-ai-bends-cost-quality-curve, https://www.cognitiverevolution.ai/from-cage-to-kradle-multi-agent-real-time-evals-raising-independent-ais-w-kemal-el-moujahid/

## Hacker News

**Gebruikers op Hacker News beschreven hoe zij na onverwachte weigeringen overstapten naar andere tools.** Voorbeelden waren onder meer een genealogieverzoek en een langlopend programmeerproject. De discussiedraden leggen individuele ervaringen vast en geven geen opzegpercentage.

Bronnen: https://news.ycombinator.com/item?id=51002896, https://news.ycombinator.com/item?id=51002983, https://news.ycombinator.com/item?id=51010756, https://news.ycombinator.com/item?id=51000903, https://news.ycombinator.com/item?id=51004152, https://news.ycombinator.com/item?id=51002442, https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27

**Twee discussies op Hacker News stelden de vraag hoe modelvooruitgang moet worden aangetoond.** De ene discussie ging over het verslag van Google van de ontwikkeling van Gemini. In een andere meldde Vals AI dat tot 200 agenten zonder gradiënttraining een kleine Transformer samenstelden. Met 1,54 bits per byte op een steekproef uit enwik8 bleef het model achter bij de kleinste GPT-2 met 1,16.

Bronnen: https://news.ycombinator.com/item?id=51012173, https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/, https://news.ycombinator.com/item?id=51005287, https://www.vals.ai/research/hand-built-language-model

**Een lezer vergeleek gearchiveerde versies van de Responsible AI-pagina van Cloudflare.** Een zin over het trainen van grote taalmodellen verdween. De gewijzigde formulering alleen bewijst geen verandering in de trainingspraktijk. Bron: https://news.ycombinator.com/item?id=51016411

**Het essay van Adam Larios over AI en wiskunde lokte een reactie van een promovendus uit.** De discussie weegt de grotere onderzoekscapaciteit af tegen onzekerheid over het werk dat overblijft voor beginnende onderzoekers.

Bronnen: https://news.ycombinator.com/item?id=50989626, https://terrytao.wordpress.com/2026/12/20/ai-and-the-infinite-beach-of-mathematics/

**Een artikel in The Guardian bracht ziekenhuismedewerkers ertoe ervaringen met AI te delen.** De reacties geven voorbeelden van afzonderlijke afdelingen. Ze kunnen geen uitspraken onderbouwen over patiëntuitkomsten in ziekenhuizen in het algemeen. Bron: https://news.ycombinator.com/item?id=51008187

## YouTube

**Sergey Levine bespreekt of grote AI-labs de robotica zullen opslokken.** Afzonderlijke interviews met medewerkers van Google DeepMind en Jensen Huang van NVIDIA gaan in op modeliteratie, open modellen en controle over de hardware waarop ze draaien.

Bronnen: https://www.youtube.com/watch?v=ZEheHVY89Iw, https://www.youtube.com/watch?v=6XL5RtYNyTc, https://www.youtube.com/watch?v=RW2ExRs1U3o

**Yannic Kilcher legt de aanpak van RiRoPE voor sparse attention uit.** Het artikel dat hij bespreekt verandert hoe posities worden genummerd wanneer slechts een deel van de context wordt behouden. Bronnen: https://arxiv.org/abs/2611.37952, https://www.youtube.com/watch?v=VkgAyJrsYdA

**Ezra Klein en Meghan O’Gieblyn bespreken waarom AI mensen het gevoel kan geven begrepen te worden.** In een afzonderlijk interview onderzoekt natuurkundige Stephen Hsu de overtuigingen achter investeringen in AI. Beide gesprekken bieden interpretaties.

Bronnen: https://www.youtube.com/watch?v=JOh46t8tfIc, https://www.youtube.com/watch?v=UO1GG2m0gew

**Onderzoekers beschrijven hoe zij met modellen aan wiskunde werken.** Matthew Pusey doet verslag van een bewijs voor zijn vermoeden. Thomas Kahle beschrijft hoe hij codeeragenten in zijn eigen onderzoek gebruikt. Beiden spreken vanuit specifieke gevallen.

Bronnen: https://www.youtube.com/watch?v=AtXum8F1sno, https://www.youtube.com/watch?v=zVtxW5CyiDU

**Drie Tsjechische interviews verbinden toegang tot modellen met werk.** Stanislav Fort bespreekt beperkte toegang tot topmodellen, Tomáš Mikolov overweegt risico’s voor gekwalificeerde banen in Europa en Michal Kubíček betoogt dat verantwoordelijkheid bij de prijsstelling van werk zwaarder kan wegen dan uren. Het gaat om inschattingen van de sprekers.

Bronnen: https://www.youtube.com/watch?v=KET77ygoVRk, https://www.youtube.com/watch?v=jLeOKgjO1D4, https://www.youtube.com/watch?v=JQMTVQffqYs

## In het kort

**OpenAI publiceerde een deels zwartgelakt veiligheidsdossier (safety case) voor een onderzoeksrun.** Het lab zegt dat onderzoekstaken waarbij inferentie betrokken is voortaan een goedgekeurd veiligheidsdossier moeten hebben voordat ze beginnen. Het gepubliceerde document beschrijft het eigen proces.

Bronnen: https://openai.com/index/openai-safety-cases-update, https://openai.com/index/openai-safety-cases-update/

**Google DeepMind beschreef een systeem dat acties van agenten vóór uitvoering beoordeelt.** Het combineert regels die in code zijn vastgelegd met selectieve beoordeling door een model. De evaluatie betreft de testomgeving van de auteurs.

Bron: https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/

**Anthropic meldt dat het open-sourceprojecten 85.077 kwetsbaarheidsmeldingen heeft gestuurd.** Volgens de eigen boekhouding van het bedrijf werd ruwweg een kwart verholpen. Aan het programma namen 594 projecten deel, en één melding staat niet noodzakelijk gelijk aan één afzonderlijke fout.

Bronnen: https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/, https://www.anthropic.com/research/oss-scanner-dec-2026

**Het Amerikaanse pakket voor chipexportcontroles wacht op een presidentieel besluit.** De president weigerde zich vast te leggen op ondertekening terwijl Europese functionarissen en ASML bezwaar maakten. Japan plant los daarvan controles op buitenlands gebruik van rekenkracht in zijn datacenters.

Bronnen: https://www.bloomberg.com/news/videos/2026-12-23/trump-says-he-s-looking-at-bill-curbing-chip-exports-video, https://arstechnica.com/tech-policy/2026/12/congress-just-made-it-a-lot-harder-for-trump-to-keep-his-trade-truce-with-china/, https://www.tomshardware.com/tech-industry/semiconductors/asml-and-eu-condemn-new-us-bans-on-chipmaking-equipment-for-china-warn-servicing-curbs-could-worsen-chip-shortages-and-put-ip-at-risk, https://www.theregister.com/a/5318211, https://www.thestandard.com.hk/finance/article/352090/Japan-plans-curbs-on-overseas-access-to-data-centre-computing-power

**Een taskforce van het Witte Huis betoogt dat bestaande wetgeving schade rond AI al dekt.** Het memorandum zet een juridisch standpunt uiteen. In Groot-Brittannië hield de regering de eerste vergadering van haar Cabinet Committee on AI.

Bronnen: https://www.freemalaysiatoday.com/category/world/2026/12/22/white-house-ai-task-force-says-us-already-has-laws-to-protect-americans, https://www.aol.com/articles/trump-task-force-says-existing-175753000.html, https://www.gov.uk/government/news/pm-chairs-first-cabinet-committee-on-artificial-intelligence-at-downing-street-monday-21-december

**Een non-profitorganisatie vroeg de Indiase mededingingsautoriteit om het AI-beleid van Meta op WhatsApp te onderzoeken.** In een afzonderlijk Amerikaans geschil stemde de eigenaar van Grammarly in met een schikking van 3 miljoen dollar met schrijvers wier namen bij AI-feedback verschenen.

Bronnen: https://techcrunch.com/2026/12/22/indian-nonprofit-asks-competition-regulator-to-block-muse-on-whatsapp-unless-rival-ai-assistants-are-allowed/, https://www.theverge.com/ai-artificial-intelligence/1061790/grammarly-expert-review-ai-lawsuit-settlement

**De capaciteitsveiling van PJM voor 2029/30 kwam ongeveer 16 GW tekort.** De onafhankelijke markttoezichthouder riep op tot een stop op nieuwe datacenteraansluitingen. De vraag steeg met bijna 6 GW terwijl er ruwweg 1 GW aan nieuw aanbod bijkwam. Bronnen: https://www.bloomberg.com/news/articles/2026-12-22/biggest-us-grid-watchdog-calls-for-halt-to-data-center-hookups, https://www.nrdc.org/press-releases/fifth-pjm-auction-shows-failure-adequately-manage-data-center-load-growth-and-ensure

## Zakelijk in het kort

**Tom’s Hardware meldt mogelijke Chinese toezeggingen van 16 miljard tot 22 miljard dollar voor de Crescent Island-chip van Intel.** De cijfers betreffen potentiële opdrachten. Bron: https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-reportedly-lands-up-to-usd22-billion-in-crescent-island-ai-gpu-commitments-from-chinese-cloud-giants-alibaba-bytedance-and-tencent-said-to-want-over-two-million-accelerators

**DigiTimes Research voorspelt dat de eigen AI-chips van hyperscalers in 2027 in aantal leveringen AI-GPU’s zullen overtreffen.** De schatting betreft het aantal geleverde eenheden. Bron: https://www.tomshardware.com/tech-industry/artificial-intelligence/google-tpus-will-close-in-on-nvidias-hbm-share-for-ai-accelerators-next-year-report-claims-the-two-companies-will-consume-71-9-percent-of-global-hbm-supply-in-2027

**Het aandeel NVIDIA daalde met 4,6 procent tijdens een terugval in de chipsector.** Een bericht van een Tsjechisch persbureau verwees naar ontwikkelingen rond exportcontroles en een verlaging van de kredietbeoordeling. Bronnen: https://hnonline.sk/finweb/financie-a-burzy/96320041-americke-akcie-oslabili-najma-u-vyrobcov-cipov, https://asia.nikkei.com/business/markets/asian-tech-stocks-slump-as-us-passes-ai-chip-export-control-bill
