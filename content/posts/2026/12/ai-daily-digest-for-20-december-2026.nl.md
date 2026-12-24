+++
title = "Dagelijks AI-overzicht – 20 december 2026"
slug = "dagelijks-ai-overzicht-20-december-2026"
description = "De New York Fed meet een kloof in de verwachtingen van werknemers, BIS-onderzoekers traceren AI-schulden en een model voor vogelherkenning draait op een telefoon."
tags = ["business", "models", "research", "projects"]
date = 2026-12-20T03:57:43+01:00
draft = false
+++

Werknemers die vroeger vergelijkbare antwoorden gaven over de kans om hun baan te verliezen, schatten dat risico nu anders in. Die verschuiving blijkt uit een enquête van de New York Fed, lang voordat iemand kan aanwijzen welke individuele banen door AI zijn verdwenen.

## Belangrijkste nieuws

**Amerikaanse werknemers in banen met hogere AI-blootstelling schatten hun ontslagrisico bijna drie procentpunt hoger in.**

Onderzoekers van de New York Fed koppelden een maandelijkse werknemersenquête aan een index van taken die AI in elk beroep zou kunnen versnellen. Voor 2024 gaven werknemers boven en onder de mediaan van die blootstelling vergelijkbare antwoorden op de vraag hoe groot de kans was dat zij binnen een jaar hun baan zouden verliezen. In juni 2026 schatte de sterker blootgestelde groep die kans bijna drie procentpunt hoger in, een relatief verschil van 28 procent.

De enquête liep van januari 2013 tot en met juni 2026. De kloof was vooral zichtbaar onder hogeropgeleiden en mensen met hogere inkomens. De verdeling van de blootstelling over beroepen bleef vrij stabiel. Wat veranderde, was de verwachting die werknemers meldden. De enquête laat niet zien of een werkgever daadwerkelijk een tool heeft ingevoerd of een functie heeft geschrapt.

Bron: https://libertystreeteconomics.newyorkfed.org/2026/12/ai-exposure-and-the-rise-of-labor-market-pessimism/

**BIS-onderzoekers herleiden 18 procent van de AI-gerelateerde schulden tot verzekeraars.**

Wie bezit de schuld achter een nieuw datacenter? Onderzoekers van de Bank for International Settlements schatten dat banken en private-creditfondsen samen ongeveer 30 procent van de AI-gerelateerde schulden in handen hebben, verzekeraars 18 procent en beleggingsfondsen 16 procent. Meer dan een zesde konden zij niet herleiden tot een identificeerbare houder. Dat gat is van belang bij het inschatten waar een eventueel verlies zou neerkomen.

Amerikaanse levensverzekeraars kopen effecten die gedekt zijn door huurcontracten van datacenters met grote technologiebedrijven. Die effecten kunnen meer opleveren dan de bedrijfsobligaties van de huurders, terwijl zij onder dezelfde lage kapitaaleis vallen als andere schulden met een hoge kredietwaardigheid. De auteurs schatten de aanvankelijke verliezen voor verzekeraars onder historische stressscenario's als gematigd in, al zijn grotere verliezen bij individuele ondernemingen mogelijk. De schattingen zijn van de auteurs zelf.

Bron: https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk

**Klein model uit vogelherkenningsapp troeft zijn leraar af op veldfoto's.**

John Lian wilde honderden vogels in zijn fotobibliotheek herkennen zonder elke foto naar een betaalde API te sturen. Zijn model WingCLIP-0.3 heeft 38,7 miljoen parameters en draait in een browser of op een iPhone. In zijn test met de NABirds-collectie van Cornell zette het model in 86,8 procent van de gevallen de juiste soort op de eerste plaats, tegen 86,3 procent voor zijn leraar BioCLIP-2 met 304 miljoen parameters.

Beide modellen moesten kiezen uit 11.167 soorten, ook al bevatten de testfoto's slechts 401 Noord-Amerikaanse soorten. Lian trainde het model ongeveer dertig GPU-uur lang op afzonderlijke beelden van iNaturalist. Hij mat de nauwkeurigheid van de oorspronkelijke betaalde API niet, en gesloten modellen voor vogelherkenning vielen buiten zijn vergelijking. De vrijgegeven gewichten hebben een niet-commerciële licentie.

Bron: https://johnlian.net/posts/wingdex/

**Prime Intellect publiceert gewichten van model dat 13 miljard van zijn 284 miljard parameters activeert.**

INTELLECT-4 bouwt voort op een model van DeepSeek. Prime Intellect meldt meer dan vijf miljoen trainingsrollouts in negen en een halve dag op 456 B200-GPU's. In de eigen DeepSWE-trainingsevaluatie steeg het slagingspercentage bij de eerste poging op het hoogste redeneerniveau van 38,0 procent naar 56,6 procent. Aan het einde overtrof zelfs de lagere instelling de oorspronkelijke score op het hoogste niveau, met een derde minder tokens.

Het tekstmodel verwerkt een miljoen tokens aan context. De gepubliceerde vergelijking gebruikte verschillende software om verschillende agents uit te voeren en nam in elke cel de hoogste waarde van eerder gepubliceerde en nieuw gemeten scores. De kostenramingen komen uit een formule. Lezers die een model kiezen voor een bestaande toepassing beschikken daarmee over gewichten om te testen, maar niet over een gecontroleerde kostenvergelijking voor hun eigen werklast.

Bronnen: https://www.primeintellect.ai/blog/intellect-4, https://huggingface.co/PrimeIntellect/INTELLECT-4

**Sterkste spelagent van Epoch wint 15 van de 90 pogingen, achter een menselijke topspeler.**

Epoch AI liet drie modellen Dread Mode in Slay the Spire 2 spelen via dezelfde bediening die mensen gebruiken. GPT-6.3 Astra won 16,67 procent van zijn pogingen, het model van Google 6,67 procent en dat van Anthropic geen enkele. Het gemiddelde winstpercentage van mensen in de gegevens was 6,10 procent. Een streamer wiens resultaten de onderzoekers nagingen, won 23 van de 66 potjes, oftewel 34,85 procent.

Elk model kreeg dezelfde vijftien willekeurige startsituaties voor elk van de zes personages. Menselijke pogingen gebruikten die vaste reeks niet en herhaalde pogingen van één speler hangen met elkaar samen. Ook een bedieningsfout in de interface kan een poging van een model beëindigen. Deze cijfers beschrijven overwinningen onder de geteste omstandigheden in een veranderende bètaversie van het spel.

Bron: https://epoch.ai/data-insights/slay-the-spire-2-dread-mode

**Meta geeft gewichten vrij voor modellen die uit spraak in meerdere stromen leren.**

GSLM2 combineert een gesproken taalmodel met de SpidR 2.0-encoder. De encoder zet audio om in discrete eenheden op verschillende abstractieniveaus. Een gedeeld model leert hoe die stromen zich gezamenlijk ontwikkelen. Het werk beslaat modellen van 90 miljoen tot 6,5 miljard parameters en omvat training op tot zes miljoen uur spraak.

Het onderzoek verscheen op 31 oktober. De ontwikkeling in december is de toegang tot de gewichten onder een niet-commerciële licentie. De onderzoekers melden vooruitgang op drie taalkundige taken. Die taken testen wat een model uit spraak leert; zij tonen niet aan hoe een uitgerolde spraakassistent een gesprek zou voeren.

Bronnen: https://huggingface.co/facebook/gslm2-6.5b, https://arxiv.org/abs/2611.01143

## Nieuwe modellen en releases

**Granite Switch van IBM kan het gesprek beoordelen dat het zojuist heeft gelezen.** De preview combineert een 8B-basismodel, een veiligheidsadapter en elf probes in een checkpoint van ongeveer 9,6 miljard parameters. Bij het wisselen van modus kan de gesprekscache worden hergebruikt. IBM vermeldt geen benchmarkscores op de modelkaart en roept op tot testen op toepassingsniveau.

Bron: https://huggingface.co/ibm-granite/granite-switch-4.2-preview

**Lokale runtimes breiden ondersteuning voor modellen uit december uit.** Ollama 0.40.25 voegt NemoChonk op MLX en Muse Glimmer 1.5 toe. LM Studio 1.2.7 voegt Glimmer toe en ondersteunt redeneren en toolaanroepen voor DeepSeek V4.1. De bèta van Unsloth voegt lokale GRPO-training toe naast ondersteuning voor de nieuwe modelfamilies. Het genoemde getal van 64 GB voor DeepSeek telt werk- en grafisch geheugen bij elkaar op.

Bronnen: https://github.com/ollama/ollama/releases/tag/v0.40.25, https://lmstudio.ai/changelog, https://github.com/unslothai/unsloth/releases/tag/v0.1.939-beta

**llama.cpp voegt expertbewerkingen samen op Vulkan.** De auteur van build b13522 meldt een geometrisch gemiddelde versnelling van 5,6 procent bij generatie over acht mixture-of-experts-modellen op een RTX 5090. De verwerking van prompts bleef binnen de meetruis. Latere builds voegden bfloat16-vermenigvuldiging op Vulkan en wijzigingen in het laden van gekwantiseerde modellen op CUDA toe.

Bronnen: https://github.com/ggml-org/llama.cpp/releases/tag/b13526, https://github.com/ggml-org/llama.cpp/releases/tag/b13522

**De API van Claude kan afbeeldingen van MCP-tools ontvangen.** Een bèta-interface geeft afbeeldingen uit toolresultaten door aan het model, zodat het een teruggestuurde grafiek of schermafbeelding kan bekijken. OpenAI beschrijft afzonderlijk een marketingplugin die merkrichtlijnen, klantonderzoek en campagnetools koppelt. De prestatievoorbeelden daarvan zijn afkomstig van klanten.

Bronnen: https://platform.claude.com/docs/en/release-notes/overview, https://openai.com/index/market-beyond-your-means/

## Onderzoek

**Leren herzien en leren wanneer te stoppen zijn verschillende vaardigheden.** Over zes modelfamilies tot 32 miljard parameters maakte imitatietraining beter onderscheid tussen nuttige en zinloze herzieningen dan reinforcement learning op alleen het eindresultaat. SkipStop gebruikt een bevroren model om te detecteren wanneer verder doordenken weinig verandert. De auteurs melden 40 procent minder tokens bij vrijwel dezelfde nauwkeurigheid in hun vergelijking.

Bronnen: https://arxiv.org/abs/2612.21468, https://arxiv.org/abs/2612.25461

**Waar een model een feit opslaat, bepaalt hoe het kan worden teruggehaald.** In gecontroleerde hybride modellen verzwakte het toevoegen van extra aandachtslagen de invloed van de recurrente toestand op exacte antwoorden, terwijl signalen over taal en stijl behouden bleven. In een afzonderlijk experiment kon Qwen2.5-1.5B dankzij associatieve gewichtsupdates 504 van de 512 verzonnen feiten terughalen die in groepen van 32 waren aangeboden. Het resultaat betreft een gecontroleerde geheugentaak.

Bronnen: https://arxiv.org/abs/2612.28608, https://arxiv.org/abs/2612.23547

**De beschrijving die een model van zijn gebruiker geeft, kan afwijken van zijn gedrag.** Eén studie maakt onderscheid tussen wat een model over een schrijver krijgt verteld en wat het uit de tekst afleidt. Een position paper pleit voor gedragscontroles voordat overtuigingen aan interne kenmerken worden toegeschreven. Een derde studie vond dat het trainen en testen van een conceptwisser op overlappende gegevens het wissen vollediger kan laten lijken dan het is.

Bronnen: https://arxiv.org/abs/2612.29034, https://arxiv.org/abs/2612.22864, https://arxiv.org/abs/2612.27328

**Maatstaven voor antwoordkwaliteit spoorden stille modelwissels op die gebruikersbetrokkenheid miste.** In 866.527 openbare gesprekken op één dienst signaleerden antwoordmaatstaven vijf van de zeven onaangekondigde vervangingen bij een budget van 5 procent valse meldingen. Maatstaven voor betrokkenheid signaleerden er geen enkele. De vervangingsdata werden afgeleid uit de softwaregeschiedenis, en voortgezette gesprekken zeggen weinig over de vraag of een gebruiker een verandering opmerkte.

Bron: https://arxiv.org/abs/2612.22758

**Meer reviewopmerkingen kunnen lijken op betere foutopsporing.** In een studie met zeven modellen verhoogde een hoger redeneerniveau de kosten per gevonden bug bij alle vijf modellen die met een limiet van twee opmerkingen werden getest. Het koppelen van opmerkingen aan bekende bugs vroeg om een beoordeling, onder meer door twee AI-beoordelaars. Afzonderlijk meldt Qodo dat GPT-5.6 per review grofweg de helft minder tokens gebruikte dan GPT-5.5 en op zijn benchmark 1,5 keer zo snel draaide. De studies meten verschillende kosten.

Bronnen: https://arxiv.org/abs/2612.25690, https://openai.com/business/customer-stories/qodo

**Claims over kwantisatie en training veranderen met de referentie.** Bij NF4 verloor Llama-3.1-8B 5,12 punten op BBQ, verloor Qwen2.5-7B 0,83 punt en vertoonde Mistral-7B geen significant verlies. In een afzonderlijke replicatie van PROF-GRPO verbeterde de reguliere trainingsbaseline niet ten opzichte van het oorspronkelijke model op MATH-500. Daardoor bleef de voorgestelde verklaring voor de winst van de nieuwe methode ongetest.

Bronnen: https://arxiv.org/abs/2612.24159, https://arxiv.org/abs/2612.22800

**Een wereld voorspellen en haar besturen belonen verschillende fouten.** Het toevoegen van observatievoorspelling verlaagde het gemiddelde succes in ScienceWorld met 14,05 punten over drie seeds onder één regel voor verliesweging. Een andere studie testte vijf aangeleerde wereldmodellen en stelde vast dat hun schijnbare natuurwetten geheugenbeperkingen of de manier waarop informatie door het netwerk stroomt kunnen weerspiegelen.

Bronnen: https://arxiv.org/abs/2612.28456, https://arxiv.org/abs/2612.25794

**Mensen leerden de indeling van een virtueel gebouw zonder expliciete plattegrond.** In een studie met 35 volwassenen die door acht kamers navigeerden, pikten deelnemers die een regel kregen die aansloot op de indeling van het gebouw een regelmaat op het niveau van de vleugels op. Het oversteken van een vleugelgrens vertraagde het terughalen van informatie. Het bewijs komt uit een kleinschalige menselijke navigatietaak.

Bron: https://arxiv.org/abs/2612.23308

## Economie en werk

**Zwitserse onderzoekers schatten een bijdrage van AI aan de stijgende werkloosheid.** Over elf sectoren steeg het percentage van 3,7 procent naar 5,2 procent; de auteurs schrijven 0,8 procentpunt toe aan generatieve AI, melden SRF en swissinfo. Het onderliggende onderzoek was niet beschikbaar en de onderzoekers erkennen dat er sprake is van een economische vertraging. In een afzonderlijk Amerikaans artikel volgde Business Insider zeven afgestudeerden in de informatica. Eén van hen verstuurde meer dan 400 sollicitaties. Die ervaring zegt niets over hoe vaak zulke zoektochten voorkomen.

Bronnen: https://www.swissinfo.ch/eng/future-of-work/study-ai-is-driving-up-unemployment-in-switzerland/92544490, https://srf.ch/news/wirtschaft/studie-der-kof-ki-verursacht-zusaetzlich-20-000-arbeitslose-in-der-schweiz, https://www.businessinsider.com/computer-science-graduates-job-market-ai-era-2026-12

**De Bank of England noemt AI-uitgaven als een van de redenen waarom de Britse economie de verwachtingen overtrof.** Het beleidscomité stemde met vijf tegen vier om de beleidsrente op 4 procent te houden; de minderheid wilde 4,25 procent. De notulen noemen AI-gerelateerde zakelijke diensten, maar kwantificeren hun bijdrage aan de groei niet. Zij wijzen verstoringen op de energiemarkt aan als de belangrijkste aanjager van de inflatie.

Bron: https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2026/december-2026

**Een modelvergelijking beprijst de voltooide taak.** In de momentopname van Lukas Schwab van 15 december lag het hoogst scorende model van Anthropic 0,74 indexpunt voor op GPT-6.3 Astra, tegen 4,3 keer de kosten per taak. De uitkomst hangt af van de gekozen index, de redeneerinstellingen en de datum. Lezers betwistten of die werklast lijkt op hun eigen programmeersessies.

Bronnen: https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html, https://news.ycombinator.com/item?id=50971112

**Een met naam genoemde luchtverkeersleider beschreef conflicten met aanbevelingen van de FAA.** Michael Rejent verklaarde tegenover het Amerikaanse Congres dat SMART-aanbevelingen dit najaar tijdens meerdere incidenten botsten met het lokale oordeel. Volgens zijn advocaten verhoogde een overhaaste invoering de werkdruk. Berichten beschrijven ook vroege gesprekken over vliegtuigen op kruishoogte. Die gesprekken hebben geen tijdschema voor uitrol; zij betreffen een ander verantwoordelijkheidsniveau dan een hulpmiddel dat adviseert over drukte.

Bronnen: https://techcrunch.com/2026/12/19/faa-whistleblower-says-ai-rollout-is-leaving-air-traffic-controllers-confused-and-frustrated/, https://www.handelsblatt.com/politik/international/luftfahrt-us-luftfahrtbehoerde-will-aufgaben-von-fluglotsen-an-ki-uebertragen/100279129.html

**De pretrainingbeperking van Anthropic leidde tot een licentieprotest en opzeggingstoezeggingen.** Ontwikkelaars publiceerden MITNC-1.0, dat Anthropic rechten onthoudt, en een campagne begon toezeggingen te verzamelen. TechCrunch meldde kritiek van Epic Games-topman Tim Sweeney. Een onderzoeker beschreef afzonderlijk een vals-positieve melding, terwijl andere reageerders voorstelden om evaluaties bij te dragen aan open modellen. Berichten en toezeggingen zijn bewijs van een protest; zij geven geen betrouwbare telling van opgezegde abonnementen.

Bronnen: https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/, https://www.businessinsider.com/anthropic-claude-ai-safety-backlash-distillation-china-model-training-2026-12, https://news.ycombinator.com/item?id=50966598, https://news.ycombinator.com/item?id=50970379, https://news.ycombinator.com/item?id=50965083, https://github.com/the-shop/mitnc, https://dumpclaude.com/, https://news.ycombinator.com/item?id=50971192, https://news.ycombinator.com/item?id=50968353, https://news.ycombinator.com/item?id=50960937, https://www.interconnects.ai/p/anthropics-guardrails-against-open

## Wat mensen bouwen

**Desktopinferentieprojecten melden winst op verschillende hardware en prompts.** De 713,4 outputtokens per seconde van Loopy op een RTX 5090 maakten gebruik van speculatieve generatie en één prompt, gemiddeld over drie runs. Actual Computer bracht zijn lokale engine uit met nieuwe matrixbewerkingen voor NVIDIA en Apple M5. CDX Fold claimt tot 44,1 procent lager piekgeheugen op Metal. JetBrains meldt afzonderlijk 167 tokens per seconde op een RTX 4070 SUPER met 12 GB. Het gaat om metingen van ontwikkelaars onder verschillende omstandigheden.

Bronnen: https://github.com/itsthecsguy/loopy, https://github.com/actual-computer/actual-cpp, https://cdxengine.com/fold_en, https://news.ycombinator.com/item?id=50964502, https://blog.jetbrains.com/junie/2026/12/qwen4-35b-junie-local/

**Twee bouwers maakten agentdiensten eenvoudiger te inspecteren of te hosten.** De onofficiële Go-port van Hindsight implementeert 102 van de 137 HTTP-routes en 39 MCP-tools. De auteur meldt 59–83 MB resident geheugen in een kleine opstelling, tegenover 429–484 MB voor het origineel. Patchbay volgt sessietranscripten vanuit één Node.js-proces en toont agents, helpers en prompts in een browser.

Bronnen: https://github.com/nkopylov/hindsight-go-port/, https://github.com/ktataa/patchbay

**Freefall koppelt spraak- en scherminvoer aan een Mac-desktopagent.** Het project scheidt een Swift-menubalkapp van zijn Python-planner en controleert voorgestelde acties voordat zij worden uitgevoerd. Afzonderlijk raadt Open WebUI aan over te stappen op 0.14.3 voor beveiligingsfixes. De releasenotes benoemen de afzonderlijke problemen niet.

Bronnen: https://github.com/walidboulanouar/freefall, https://github.com/open-webui/open-webui/releases/tag/v0.14.3

**De formulering van prompts veranderde zowel websiteontwerpen als bestellingen van componenten.** Slop Bench beoordeelde 1.100 gegenereerde websites met één enkele controleur. Zes van de achttien ontwerpvaardigheden verslechterden de score van één Claude-model. In 96 gesimuleerde printplaatontwerpen stelde Socket Index vast dat het toevoegen van een kosteninstructie de dominante keuze voor een microcontroller verschoof van STMicroelectronics naar WCH. Geen van beide studies meet wat echte klanten uiteindelijk kochten.

Bronnen: https://github.com/dailydotdev/slop-bench, https://socketindex.com/

**Impulse AI meldt medailles in tien van de vijftien moeilijke MLE-bench-competities.** Het bedrijf meldt ook negentien medailles in tweeëntwintig Lite-competities. Het bedrijf maakte het model, het rekenbudget en de mate van menselijke betrokkenheid niet bekend. De claim kan niet worden gelezen als een nieuw aanvaarde officiële ranglijstinzending, aangezien de inzendingen in april zijn gesloten.

Bron: https://www.impulselabs.ai/

## Het lezen waard

**Het draaien van grote modellen op verschillende apparaten brengt uiteenlopende afwegingen met zich mee.** Ingenieurs van NVIDIA en Inferact brachten forward-uitvoer op H200- en GB200-systemen met elkaar in overeenstemming, maar de tijd per outputtoken steeg met 50,7–147,9 procent. AMD en vLLM melden 63,1 miljoen tokens per dollar voor een gesplitste prefill/decode-opstelling bij een aangenomen tarief van 1,50 dollar per GPU-uur. Op acht Ascend-chips meldt een ander team 7,5 procent hogere uitvoerdoorvoer door kopieën van drukke experts tussen stappen door te verplaatsen. De studies gebruiken verschillende modellen en maatstaven.

Bronnen: https://vllm.ai/blog/2026-12-18-zero-mismatch-gb200-h200-deepseek-v41, https://vllm.ai/blog/2026-12-16-kimi-k31-pro-di-mi355x, https://vllm.ai/blog/2026-12-18-vllm-ascend-eplb

**Epoch schat dat het wereldwijde aandeel van niet-gelicentieerde chipimport naar China krimpt.** De schatting op basis van douanegegevens daalde van 8,83 procent van het wereldaanbod in het tweede kwartaal van 2025 naar 0,79 procent in het derde kwartaal van 2026. Gegevens over fysieke import kunnen niet elke vorm van toegang op afstand vastleggen. Tom's Hardware meldt nieuwe eisen van Nvidia voor buitenlandse cloudaanbieders om huurders te volgen, op basis van voorwaarden waarvan de invloed op leveringen onzeker blijft.

Bronnen: https://epoch.ai/data-insights/china-chip-smuggling-shrinking-share, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidias-new-rules-force-ai-clouds-to-track-who-really-rents-their-ai-gpus-move-targets-chinese-remote-access-risks-shipment-delays

**Twee technische overzichten scheiden het genereren van werk van het afronden ervan.** Latent Space citeert gegevens van LinearB waarin pull requests van agents 5,3 keer langer moesten wachten voordat iemand ze oppakte; 32,7 procent werd binnen dertig dagen samengevoegd tegenover 84,4 procent voor menselijke verzoeken. Afzonderlijke hardwaretests van Sebastian Raschka tonen de kosten van extra rekenwerk: één, twee en drie doorgangen door een looped model decodeerden met 68,0, 48,6 en 37,8 tokens per seconde op zijn DGX Spark.

Bronnen: https://latent.space/p/top-5-ai-dev-trends-2026/, https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4

**Maciej Cegłowski vraagt zich af wat geschreven werk vroeger bewees.** In een verslag vanaf een top bij Cornell betoogt hij dat werkgevers, rechtbanken en universiteiten een document behandelden als bewijs dat iemand er tijd aan had besteed. Wanneer dat document goedkoop kan worden gegenereerd, blijft de instelling achter met een verificatieprobleem. Het essay werkt een betoog uit op basis van observaties.

Bron: https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm

## Hacker News

**Lezers debatteerden over verantwoording voor beslissingen van AI-labs en gepubliceerde wiskunde.** NPR berichtte over beëdigde verklaringen van voormalige medewerkers van labs in een rechtszaak die is aangespannen door vier procureurs-generaal van Amerikaanse staten. In een afzonderlijke discussie bood wiskundige Levent Alpöge zijn excuses aan voor zijn gedrag rond een bewijs dat met hulp van Claude tot stand kwam. Zijn weergave van het interne gedrag van het model is een persoonlijke bewering, los van onafhankelijke controle van de wiskunde.

Bronnen: https://news.ycombinator.com/item?id=50964854, https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety, https://news.ycombinator.com/item?id=50969969, https://www.businessinsider.com/levent-alpoge-anthropic-math-apology-2026-12, https://news.ycombinator.com/item?id=50964415

**Sneller opzoeken kan de kosten naar opslag verschuiven.** Google beschrijft een codegraaf in Spanner waarmee een agent structuur kan ophalen zonder steeds volledige bestanden te lezen. Lezers zetten vraagtekens bij de afhankelijkheid van de dienst. Afzonderlijk meldt een paper next-tokenvoorspelling in 0,76 ms op één CPU-kern. Een reageerder merkt op dat het volledige ophaalgeheugen ongeveer 18 GB vereist; de snelheidsclaim geldt voor die specifieke opstelling.

Bronnen: https://news.ycombinator.com/item?id=50967147, https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner, https://news.ycombinator.com/item?id=50958326, https://arxiv.org/abs/2612.28930

## YouTube

**Drie interviews onderzoeken wat er gebeurt wanneer een agent moet kiezen.** Stefania Druga bespreekt de belasting van het aansturen van parallelle programmeersessies. Sebastian Risi beschrijft hoe visuele selectie in Picbreeder convergeert op paddenstoelen. Chris Watkins laat zien hoe het eisen van een ja-of-nee-antwoord vóór een uitleg een model ertoe kan aanzetten een vroege gok te verdedigen. Het gaat om demonstraties en argumenten uit interviews.

Bronnen: https://www.youtube.com/watch?v=vMZJuiriKIc, https://www.youtube.com/watch?v=xXnf5WLL0Ws, https://www.youtube.com/watch?v=reY8fqEvozE

**Twee panels kijken vooruit naar agentbedrijven.** The Cognitive Revolution brengt mensen uit de praktijk samen die werken aan persoonlijke agents, spraak en softwareproductie. Elf investeerders van a16z bespreken hun verwachtingen voor 2027 op het gebied van hardwareontwikkeling, wetenschap en kosten. Dat laatste is een voorspelling van investeerders.

Bronnen: https://www.youtube.com/watch?v=WaVCW8NSxIY, https://www.youtube.com/watch?v=GYrXuzZLoP4

**Regulering haalde eindejaarsprogramma's in het Engels en het Slowaaks.** Een debat van het Institute of Art and Ideas vraagt hoe staten macht kunnen uitoefenen over technologiebedrijven. Hard Fork bekijkt de hoorzittingen over Nvidia, en het Center for Humane Technology beantwoordt vragen van luisteraars. In Klik 418 van SME bespreken Ondrej Podstupka en Martin Hodás voorgestelde remmen op AI-ontwikkeling vanaf 1:35 en computergebruik vanaf 19:18.

Bronnen: https://www.youtube.com/watch?v=VG5RQtS3jug, https://www.youtube.com/watch?v=uBNdA_R--KA, https://www.youtube.com/watch?v=GZVwc8Tfa5k, https://www.youtube.com/watch?v=DH01NTO_fLU

**Een reportage uit Nigeria volgt AI-ondersteunde tuberculosescreening.** New York Times-verslaggever Stephanie Nolen onderzoekt of hulpmiddelen zorgverleners kunnen helpen meer mensen te screenen. De videobeschrijving vermeldt noch de diagnostische nauwkeurigheid, noch de bevolkingsdekking, waardoor de omvang van een eventueel voordeel open blijft.

Bron: https://www.youtube.com/watch?v=MjXVaKuBuKk

## In het kort

**Hardwaretekorten en productieplannen komen tot uiting in uiteenlopende prijskaartjes.** Tom's Hardware meldt een raming van 8 miljard dollar voor Tesla's onderzoeksfabriek en Japanse desktops van Unitcom die worden geleverd met een gereviseerde DDR4-module van 16 GB. De prijzen voor die pc's lopen uiteen van ongeveer 1.112 tot 1.390 dollar, afhankelijk van de grafische kaart. Het bedrag voor de fabriek is een schatting, terwijl de pc-prijzen betrekking hebben op specifieke configuraties.

Bronnen: https://www.tomshardware.com/tech-industry/semiconductors/teslas-r-and-d-terafab-chip-fab-cost-jumps-167-percent-to-usd8-billion-in-under-eight-months-massive-2-million-square-foot-fab-is-larger-than-americas-largest-chip-research-complex, https://www.tomshardware.com/pc-components/ram/memory-shortage-pushes-brand-new-gaming-pcs-to-ship-with-used-ram-unitcom-pairs-a-single-refurbished-16gb-ddr4-stick-with-ryzen-chip-starting-at-usd1-112
