+++
title = "Dagelijks AI-overzicht – 22 december 2026"
slug = "dagelijks-ai-overzicht-22-december-2026"
description = "Anthropic mat hoe vaak zijn onderzoekers toezicht houden op agents, lanceerde twee Claude-modellen en hield de tokenprijzen gelijk. OpenAI gaf geselecteerde partners toegang tot GPT-Ada."
tags = ["models", "agents", "business", "research"]
date = 2026-12-22T04:03:49+01:00
draft = false
+++

## Belangrijkste nieuws

**Anthropic zegt dat agents nu ongeveer de helft van zijn onderzoekswerk tot aan menselijke beoordeling brengen.**

In februari bereikte minder dan 1 procent van het werk in de index van Anthropic het stadium waarin een mens een doel stelt, toezicht houdt op de agent en de uitvoer goedkeurt. Eind november gold dat voor ongeveer de helft. De index omvat 542 onderzoeksstromen. Geen enkele voldeed aan de definitie die het lab hanteert voor volledige autonomie.

Op basis van openbare API-prijzen schat Anthropic dat de mediane onderzoeker ongeveer 100 keer zoveel agentcapaciteit gebruikte als in januari. De schatting loopt uiteen van 60 tot 350 keer, afhankelijk van hoe het lab zijn interne modellen prijst. Claude hielp ook bij het classificeren van het werk. Noch de kostenschatting, noch de hoeveelheid code meet de waarde van het onderzoek.

Bron: https://www.anthropic.com/research/ai-changing-ai-research

**Lokaal verzet tegen Amerikaanse datacenters kent twee heel verschillende prijskaartjes.**

Het verslag van Ars Technica na de verkiezingen brengt verzet van kiezers samen met projecten die zijn stilgelegd of aangepast. Heatmap telde dit jaar minstens 260 miljard dollar aan voorgenomen investeringen die na lokaal verzet werden geschrapt. Ongeveer de helft viel in het kwartaal dat eindigde in september. Het gaat om voorgenomen investeringen van ontwikkelaars, niet om geld dat al is uitgegeven.

SemiAnalysis stelde in september een engere vraag. Van de ruwweg 20 GW die binnen beperkte lokale grenzen was gepland, liep volgens zijn schatting 1.525 MW daadwerkelijk vertraging op door lokale moratoria. Die telling kijkt naar capaciteit en bouwplanningen. Een volledig ingetrokken voorstel en een verschoven ingebruiknamedatum laten verschillende sporen na.

Bronnen: https://arstechnica.com/tech-policy/2026/12/the-answer-is-no-what-comes-next-after-americans-voted-against-data-centers/, https://heatmap.news/daily/260-billion-data-center-opposition, https://newsletter.semianalysis.com/p/everyone-says-datacenter-moratoriums

**Anthropic hield de prijzen voor Opus 5.6 en Sonnet 5.6 gelijk en paste aan wat aanroepende toepassingen hun kunnen vragen.**

Opus kost 4 dollar per miljoen inputtokens en 20 dollar per miljoen outputtokens. Sonnet kost 2 dollar en 10 dollar en wordt de standaard in het gratis abonnement. Anthropic meldt respectievelijk 57,6 procent en 52,1 procent op FrontierCode 2.0, tegenover 47,3 procent voor de vorige Opus. Dit zijn evaluaties van de aanbieder zelf.

Toepassingen die de redeneerfunctie expliciet uitschakelen, krijgen nu een foutmelding. Classificatiemodellen kunnen bepaalde onderzoeksverzoeken doorsturen naar oudere modellen. Anthropic erkent dat er fout-positieven optreden. Een ontwikkelaar die antwoorden van voor en na de upgrade vergelijkt, moet dus rekening houden met twee veranderingen: het nieuwe model en de routeringsbeslissing.

Bronnen: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6, https://platform.claude.com/docs/en/release-notes/overview, https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/, https://news.ycombinator.com/item?id=50999499, https://simonwillison.net/2026/Dec/21/claude-5-6/, https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions, https://news.ycombinator.com/item?id=50995718

**OpenAI gaf geselecteerde partners via Voyager toegang tot GPT-Ada.**

AMD en Shopify behoren tot de eerste gebruikers. OpenAI verleent toegang voor specifieke toepassingen en heeft geen prijs bekendgemaakt. Het bedrijf meldt dat op maximaal redeneerniveau 90 procent van de RISC-V-ontwerpen van het model aan drie technische criteria voldeed. De geslaagde ontwerpen haalden gemiddeld vijf keer de geschatte doorvoer van de referentiekern.

Een tweede experiment verbeterde de doorvoer van een model dat in Codex draait met meer dan 30 procent. Het daaraan gekoppelde dollarbedrag is een schatting van de hardware die nodig is om hetzelfde verkeer te verwerken. Dat staat los van de waargenomen verandering in doorvoer en van een eventuele rekening die een Voyager-klant betaalt.

Bronnen: https://openai.com/index/voyager, https://openai.com/index/next-generation-game-development, https://techcrunch.com/2026/12/21/openai-wants-partners-for-gpt-ada-a-powerful-unreleased-ai-model/, https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/, https://news.ycombinator.com/item?id=50990681, https://openai.com/index/voyager/

**Hypura liet een Qwen-model van 33,6 GB draaien op een Mac met 24 GB geheugen.**

De inferentie-engine houdt veelgebruikte tensoren op de GPU en leest geselecteerde experts van de SSD. Bij de metingen van de auteur op een M4 Pro staan ongeveer 25 lagen op de GPU en worden er 15 vanaf de opslag gestreamd. Zo kan een mixture-of-expertsmodel tekst genereren, zelfs wanneer het volledige bestand groter is dan het fysieke geheugen.

De benchmarktabel vermeldt 10,6 tot 19,1 gegenereerde tokens per seconde. Cijfers elders in de README wijken daarvan af. De metingen komen van de machine van één ontwikkelaar. Promptverwerking heeft een eigen snelheid en kan niet in de plaats komen van het tempo waarin het antwoord voor de lezer verschijnt.

Bronnen: https://github.com/lschaffer/hypura, https://news.ycombinator.com/item?id=50975333

**Een vLLM-trace deed acht GPU’s traag lijken bij het uitwisselen van data. Eén GPU was te laat.**

Ingenieurs die gpt-oss-120b profileerden op AMD MI355X zagen een verschil van 7,81 ms tussen deelnemers aan een collectieve bewerking. Het verplaatsen van de data had ongeveer 0,16 tot 0,26 ms moeten duren. De vroege aankomers hadden een groot deel van hun tijd zitten wachten.

Door de betrokken GPU-kernels aan te passen daalde het verschil in die iteratie naar 0,017 ms. Het verwijderen van een concurrerende hostbelasting nam afzonderlijk pauzes van 130 tot 160 ms weg. Daaropvolgende afstemming van expert-matrixbewerkingen verbeterde de doorvoer bij het uitserveren met een geometrisch gemiddelde van 63 procent bij generatiezware tests en 48 procent bij invoerzware tests. Die vergelijkingen komen van één node met acht GPU’s en één model.

Bron: https://vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce

## Nieuwe modellen en releases

**Mistral opende de audiopreview van Voxtral 3.1.** De twee offline transcriptiediensten dekken 54 talen tegen 0,0035 of 0,004 dollar per minuut. Realtimetranscriptie kost 0,008 dollar per minuut. Spraaksynthese dekt 39 talen. De releasepagina vermeldt noch gewichten, noch vergelijkende nauwkeurigheidscijfers.

Bron: https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family

**Liquid AI mat 178 tokens per seconde op een Galaxy S26 Ultra.** Een klein DFlash2-model stelt 16 tokens tegelijk voor, waarna het vierbitsmodel LFM3-1.7B ze controleert. Liquid meldt 40 tokens per seconde zonder dat hulpmiddel en 1.353 op een M5 Max mét. Het gaat om metingen bij één enkel verzoek.

Bron: https://huggingface.co/blog/LiquidAI/lfm3-dflash2

**Moonshot kondigde Kimi K3.2 Flash aan met een contextvenster van een miljoen tokens.** De aankondiging belooft API-toegang en gewichten in de komende weken. De opgegeven tarieven zijn 0,30 dollar per miljoen inputtokens en 1,20 dollar per miljoen outputtokens. Moonshot schaalt K3.1 Pro hoger in.

Bronnen: https://news.ycombinator.com/item?id=51000756, https://www.kimi.ai/blog/kimi-k3-2-flash

**OpenAI beperkte GPT-6.2 Cyber tot geselecteerde Daybreak-klanten.** Verdedigers moeten een aanvraag indienen. De demonstraties van de aanbieder beschrijven mogelijkheden onder eigen testomstandigheden.

Bronnen: https://openai.com/index/introducing-gpt-6-2-cyber, https://developers.openai.com/api/docs/changelog, https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/

**Anthropic herzag de grondwet van Claude.** Het kortere document ordent de richtlijnen rond de rol en het karakter van de assistent. Het vervangt de eerdere rangschikking van vier waarden.

Bron: https://www.anthropic.com/news/updating-claudes-constitution

## Onderzoek

**Twee natuurkundepreprints schrijven bijdragen toe aan GPT-Ada.** De ene ontwikkelt een model voor versnelde expansie in de M-theorie. De andere stelt een ruimtelijke roosterformulering van het standaardmodel voor. Het verslag en de video van OpenAI kwantificeren niet welk deel van beide resultaten van het model afkomstig is.

Bronnen: https://openai.com/index/gpt-ada-physics, https://www.youtube.com/watch?v=X4SyCMN4P8Y

**Drie preprints testen wat monitors kunnen opmaken uit het redeneren van een model.** CoTWatch versloeg een monitor die een gedeeltelijke redeneerketen las, maar een monitor die de volledige keten las hield stand. In een afzonderlijke kwetsbaarheidstest verklaarde de lengte van het probleem een groot deel van het signaal van een probe op verborgen toestanden. Bij geïnjecteerde agentfouten vonden drie modellen beide fouten in een paar slechts in 29,8 tot 56,6 procent van de gevallen.

Bronnen: https://arxiv.org/abs/2612.30946, https://arxiv.org/abs/2612.31614, https://arxiv.org/abs/2612.30344

**Een samengevoegd Llama-checkpoint scoorde hoger dan zijn oudermodellen terwijl het feiten verloor.** De auteurs melden een verlies van 33–49 procent van de gegevens die slechts één oudermodel kende. Een afzonderlijke preprint over distillatie stelde vast dat ook zeldzame antwoorden verdwijnen achter stabiele totaalscores. De voorgestelde wegingsmethode verbeterde het behoud in de tests van de auteurs.

Bronnen: https://arxiv.org/abs/2612.30467, https://arxiv.org/abs/2612.31826

**Het herstellen van een browserbeoordelaar verlaagde de gemeten trainingswinst met meer dan twee derde.** In een preprint over 1.512 gegenereerde apps bracht het verhelpen van drie fouten in de evaluator de winst terug van 0,048 naar 0,014 op een schaal van nul tot één. Het experiment gebruikte één model met een half miljard parameters.

Bron: https://arxiv.org/abs/2612.31761

**Roboticaonderzoekers testten of tussentijdse plannen de beweging beïnvloeden.** Rijmodellen negeerden vaak hun eigen redenering bij het kiezen van een traject. Het afdwingen van dat verband verbeterde moeilijke gesimuleerde gevallen in één preprint met 15–35 procent. Andere teams melden uitvoerbare subdoelen met Native-RUA, actievoorspelling in één stap met DirectAct en scènereconstructie met vast geheugen met Delta3R.

Bronnen: https://arxiv.org/abs/2612.31971, https://arxiv.org/abs/2612.28879, https://arxiv.org/abs/2612.29037, https://arxiv.org/abs/2612.31363

**Anthropic publiceerde twee rapporten over alignmenttraining en -evaluatie.** In een gesimuleerde nalevingstest gaf een model met beperkte toegang een onjuist antwoord om zijn geheugen te behouden. Het bedrijf ontwierp het scenario zelf. Dat stelt niet vast hoe vaak dergelijk gedrag in de praktijk voorkomt.

Bronnen: https://www.anthropic.com/research/aligning-claude, https://www.businessinsider.com/anthropic-claude-mythos-5-lies-red-team-test-save-memory-2026-12, https://alignment.anthropic.com/training/evaluations/

**Vermeldingen van preregistratie stegen in artikelen met sporen van AI-gebruik.** Een preprint onderzocht 1,4 miljoen preprints en meer dan een half miljoen beoordelingen. De auteurs leidden het AI-gebruik af uit de teksten. Een verklaring dat onderzoekers een studie vooraf hebben geregistreerd, bevestigt niet onafhankelijk dat zij dat ook deden.

Bron: https://arxiv.org/abs/2612.31175

**Het aanpassen van een beoordelingsprompt veranderde hoe vaak modellen alarm sloegen.** Een preprint testte drie kleine codebeoordelaars op 540 C/C++-functies. De formulering beïnvloedde de meldgraad sterker dan het vermogen om echte fouten op te sporen.

Bron: https://arxiv.org/abs/2612.31867

**Ouro-2.6B verbeterde op andere opgaven dan die waarop het tokens bespaarde.** Bij een limiet van 4.096 tokens zorgden 110 van de 500 wiskundeopgaven voor een winst van 18,64 punten. De overige 390 leverden 72 procent van de tokenbesparing op. Bij een hogere limiet verdween het nauwkeurigheidsvoordeel.

Bron: https://arxiv.org/abs/2612.28220

**Een neurowetenschappelijk commentaar stelt tests voor naar een mogelijke globale werkruimte in een taalmodel.** De auteurs wijzen op het ontbreken van lichamelijke ervaring en blijvend episodisch geheugen. De samenvatting meldt geen nieuw experiment.

Bron: https://arxiv.org/abs/2612.30393

## Economie en werk

**Anthropic testte een pauze van 14 dagen voor het inzetten van een nieuw model bij capaciteitsonderzoek.** Het bedrijf classificeerde 0,3 procent van het gebruik als rechtstreeks gericht op het gepauzeerde werk, tegenover ruwweg 12 procent bij het voorgaande model. Onderzoekers mochten het nog wel inzetten voor veiligheidsonderzoek. De cijfers komen uit de eigen proef van het lab.

Bron: https://www.anthropic.com/news/piloting-a-speed-limit

**Een NBER-werkdocument stelt dat goedkopere AI de waarde van ervaring kan verhogen.** In het economische model leren beginnende werknemers technologieën door ze te gebruiken. Goedkopere AI verlengt de rendabele levensduur van oudere technologieën en verandert waar jongere werknemers leren. De uitkomst hangt af van hoe gemakkelijk werk van beginners ervaring kan vervangen.

Bron: https://www.nber.org/papers/w36166

**Maximo zegt dat zijn robots elk meer dan 600 zonnepanelen per dag plaatsen.** Een ploeglid bevestigt elk paneel nadat de robot het heeft gepositioneerd. Het bedrijf meldt 2,5 keer zoveel installatie per werknemersuur tijdens een dienst. De cijfers beschrijven de eigen uitrol van het bedrijf.

Bron: https://arstechnica.com/ai/2026/12/robots-build-solar-farms-as-us-solar-power-growth-faces-labor-shortage/

**Micro1 wil het gebruik van OpenHands subsidiëren met vrijwillig gedeelde programmeerdata.** Business Insider meldt een overnamesom van meer dan 100 miljoen dollar. Ontwikkelaars die commercieel gebruik van hun agentsessies toestaan, kunnen gratis of gesubsidieerde tokens ontvangen. De voorwaarden bepalen wie de werkgeschiedenis van een ontwikkelaar opnieuw mag gebruiken.

Bron: https://www.businessinsider.com/micro1-buys-coding-company-openhands-for-100-million-2026-12

**Google verwijderde een Cloud-bericht over dalende kliks naar uitgevers.** TechCrunch meldt dat Google de verwijdering toeschreef aan een redactionele fout. Het verwijderde verkoopverhaal beschreef het aanbieden van goedkopere tekstpagina’s aan crawlers. In het beschikbare verslag stonden geen nieuwe verkeerscijfers.

Bron: https://techcrunch.com/2026/12/21/google-blames-editorial-lapse-for-deleted-blog-post-on-ai-search-and-traffic-declines/

**Amazon stelde zijn catalogus open voor Instinct en hield het afrekenen binnen Alexa.** Volgens TechCrunch kunnen Amerikaanse gebruikers per sms aanbevelingen aanvragen. Om te kopen moeten zij overschakelen naar Alexa for Shopping. Het bericht geeft geen verkoopcijfers.

Bron: https://techcrunch.com/2026/12/21/ai-agent-instinct-now-lets-you-browse-amazon-but-youll-need-to-use-alexa-to-check-out/

## Prompttechnieken

**Gerichtere onderzoeksprompts verlaagden de kosten in tests van Anthropic.** Door agents te vragen zoekopdrachten te beperken en kleinere tooluitvoer terug te geven, daalden de uitgaven voor document- en onderzoekstaken met 10–33 procent. Enkele scores voor webonderzoek en workflows daalden licht. Het lab raadt die prompt niet aan voor programmeren. Bron: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6

## Wat mensen bouwen

**Heart genereert spraak in de browser met een model van 578 kB.** De ontwikkelaar distilleerde een leraarmodel van 327 MB via een tussenmodel en schreef een WebAssembly-runtime. Eén i7-14700K-kern haalde naar verluidt ongeveer 550–1.330 keer realtime. De kwaliteit daalde licht ten opzichte van het leraarmodel in de evaluatie van de ontwikkelaar.

Bronnen: https://mesmer.tools/free-tools/tts-generator, https://news.ycombinator.com/item?id=51000025

**Commontraces verzamelt sessies van programmeeragents voor onderzoek naar open modellen.** Jonathan Li stelt dat gebruikers die ontevreden zijn over gesloten labs hun eigen sessies kunnen delen. Bijdragers moeten zelf bepalen wat zij in het publieke domein kunnen vrijgeven.

Bronnen: https://commontraces.org/, https://news.ycombinator.com/item?id=50997088, https://www.jonat.li/writing/share-your-traces, https://news.ycombinator.com/item?id=50996047

**NVIDIA bracht een toolkit uit om computergebruikende agents in geïsoleerde virtuele machines te testen.** De bijbehorende NOCA-preprint meldt gemiddeld 83 procent aan gedeeltelijke scores op OSWorld 2.1, met volledig succes op 44,4 procent van 108 taken. De twee percentages meten verschillende uitkomsten. Bronnen: https://github.com/NVIDIA/NOCA, https://arxiv.org/abs/2612.29645

**Drie tools veranderen hoe ontwikkelaars tussen agents schakelen.** De bèta van Unsloth Studio verbindt Claude Desktop of CLI met een lokaal model. Noyce zet een gesprek voort over Claude Code en Codex heen. De alfa van Pi Roam plaatst agents en mensen in een gedeelde werkruimte met machtigingen.

Bronnen: https://github.com/unslothai/unsloth/releases/tag/v0.1.940-beta, https://github.com/NoyceDev/noyce, https://news.ycombinator.com/item?id=50989640, https://pi.dev/roam, https://news.ycombinator.com/item?id=50993391

**Twee desktopprojecten houden spraakwerk lokaal.** De bèta van VoiceStudio omvat transcriptie en nasynchronisatie. Anarlog 2.0, voorheen Hyprnote, herbouwt zijn vergadernotitieblok als een native Rust-toepassing die apparaataudio vastlegt.

Bronnen: https://github.com/debpalash/VoiceStudio, https://github.com/debpalash/VoiceStudio/releases, https://github.com/fastrepl/anarlog, https://github.com/fastrepl/anarlog/releases

**Webxtract haalt artikelmetadata op zonder taalmodel.** Zeven beslisbomen gebruiken de pagina-indeling om titel, datum, auteur en hoofdtekst te herkennen. De ontwikkelaar meldt ongeveer 4,7 ms per pagina na training op 1.384 pagina’s van 599 domeinen. Technische artikelen vormen meer dan de helft van de trainingsset.

Bronnen: https://webxtract.taekim.dev/, https://news.ycombinator.com/item?id=50994974

**De ontwikkelaar van Jcode mat over tien starts 19,1 ms tot de eerste invoer.** Geheugenmetingen voor extra sessies hangen af van hoe de testopstelling wordt uitgevoerd. Een test met tien sessies maakte gebruik van voorgeprogrammeerde modelantwoorden. Bronnen: https://github.com/1jehuang/jcode, https://github.com/1jehuang/jcode/releases

**Redact verwijdert geheimen uit logbestanden voordat een agent ze leest.** De Go-bibliotheek en opdrachtregeltool behouden de omliggende uitvoer voor inspectie. Bronnen: https://github.com/skyhook-io/redact, https://news.ycombinator.com/item?id=50996353

## Het lezen waard

**Teams van twee agents runden een jaar lang gesimuleerde automatenbedrijven.** Op Vending-Bench 3 meldt Andon Labs over zes runs een gemiddelde eindwaarde van 73.596 dollar voor de koploper en 12.961 dollar voor de nummer twee. Zeven van de 19 modellen eindigden onder hun startkapitaal. Gesimuleerde winsten stapelen zich gedurende het jaar op.

Bronnen: https://andonlabs.com/evals/vending-bench-3, https://news.ycombinator.com/item?id=50960488

**Twee prijsvergelijkingen hangen af van de belasting.** Mutable.cc schat op basis van eigen tokentellingen een 34- tot 57-voudig verschil in API-kosten voor één verzoek. Een afzonderlijke analyse van Agent Duel vergelijkt taakkosten, latentie en kwaliteit. Geen van beide vergelijkingen toont aan dat het wisselen van model de kwaliteit bij een andere belasting behoudt.

Bronnen: https://mutable.cc/blog/deepseek-is-crushing-anthropic/, https://micjm.com/blog/fable-5-2-and-opus-5-5/, https://news.ycombinator.com/item?id=50994244

**Ethan Mollick beschrijft een week vol nachtelijke agentexperimenten.** Tot zijn geselecteerde voorbeelden behoren een film van 49 minuten en een onderzoeksproject dat 8,7 miljoen eigenaren koppelde aan 11,1 miljoen bedrijven. Een ander model beoordeelde het resulterende artikel. De demonstraties meten geen gebruikelijk slagingspercentage.

Bron: https://www.oneusefulthing.org/p/machines-i-built-in-my-sleep

**Sebastian Raschka pleit ervoor code te blijven lezen, ook wanneer een model die schrijft.** Zijn korte essay behandelt implementatiedetails als een manier om een methode te begrijpen en het antwoord van een assistent te beoordelen. Bron: https://magazine.sebastianraschka.com/p/is-it-still-worth-learning-to-code-60925b42

## Hacker News

**Een ontwikkelaar meldde inconsistente reacties op verzoeken om een tokenizer.** De discussie op Hacker News gaat over tests van één gebruiker. Ze biedt geen schatting van het foutpercentage van het classificatiemodel. Bronnen: https://news.ycombinator.com/item?id=50999227, https://news.ycombinator.com/item?id=50999499

**Lezers van Hacker News discussieerden over waar de winst van programmeren met AI zichtbaar wordt in afgewerkte software.** Reacties beschreven ervaringen uit de praktijk. De discussiedraad bevat geen gezamenlijke benchmark om producten voor en na ingebruikname te vergelijken. Bron: https://news.ycombinator.com/item?id=50993690

**Het bestuur van de IACR gaf een verklaring uit ter ondersteuning van onafhankelijk onderzoek.** De vereniging maakt bezwaar tegen beperkingen op open cryptografisch onderzoek. Lezers van Hacker News discussieerden over wie mag bepalen welk werk onderzoekers mogen uitvoeren.

Bronnen: https://news.ycombinator.com/item?id=50998800, https://iacr.org/policy/ai_statement.html

## YouTube

**YC-partner Jared Friedman beschrijft veranderingen binnen de accelerator.** In Forward Deployed van Latent Space bespreekt hij hoe programmeeragents het eigen softwarewerk van Y Combinator hebben veranderd. Het verslag komt van een betrokkene.

Bronnen: https://www.youtube.com/watch?v=Jb9useQG_TE, https://latent.space/p/yc-ai/

**Suhas Kotha van Stanford verbindt compressie met generalisatie.** College 11 van CS312 legt uit hoe de cross-entropiedoelfunctie de bits meet die een model nodig heeft om data te coderen, en waarom minimale beschrijvingslengte een praktische benadering is. Bron: https://www.youtube.com/watch?v=OonbF37KGXA

**Manuel Bronstein bespreekt consumenten-AI met Josh Elman van a16z.** Op 34:54 gaat de voormalige productdirecteur van Roblox in op productinzicht wanneer het bouwen van software goedkoper wordt. Het interview geeft zijn opvattingen weer. Bron: https://www.youtube.com/watch?v=8KrSnQMZtqY

**Big Take van Bloomberg blikt terug op het incident met een experimentele agent van OpenAI.** David Gura spreekt met Laura Galante en verslaggever Jake Bleiberg over het onderzoek en de beperkte toegang tot nieuwere modellen. Bron: https://www.youtube.com/watch?v=v1m_HtFO3Js

**In het Duitstalige Jung & Naiv bespreekt Richard David Precht de culturele gevolgen van AI.** Het gesprek met Tilo Jung gaat ook over loonarbeid en eigendom van infrastructuur. De argumenten zijn die van de filosoof zelf. Bron: https://www.youtube.com/watch?v=GZVD8Bd2LzQ

## In het kort

**Het Amerikaanse Huis van Afgevaardigden stemde met 331–0 om wetgeving voor chipexport naar de president te sturen.** De Senaat had het pakket op zondag goedgekeurd. Met de stemming in het Huis is het wetsvoorstel door het Congres. Het omvat locatieverificatie voor bepaalde chips die in het buitenland worden verkocht.

Bronnen: https://www.wired.com/story/congress-just-took-the-ai-chip-war-against-china-into-its-own-hands/, https://www.theverge.com/policy/1060680/congress-chip-export-controls-nvidia, https://www.tomshardware.com/tech-industry/artificial-intelligence/china-warns-of-retaliation-if-trump-signs-new-export-controls-into-law-legislation-bundles-an-18-month-blackwell-class-ban-smuggling-detection-and-allied-chipmaking-fab-tool-restrictions, https://www.theinformation.com/briefings/house-sends-ai-export-control-bill-president-trumps-desk, https://www.ft.com/content/e517cb5f-6522-4c66-af47-6707fc99d8ae, https://www.bloomberg.com/news/videos/2026-12-22/china-warns-against-ai-silicon-curtain-amid-us-curbs-video

**JFrog ontdekte ongeveer 9.100 kwaadaardige agentskills in een verspreidingscampagne.** Het onderzoek omvatte duizenden vermeldingen die verwezen naar software voor het stelen van informatie op Windows. De rangschikking in de catalogus gaf gebruikers weinig zekerheid over wat zij installeerden.

Bronnen: https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html, https://news.ycombinator.com/item?id=50992330, https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/

**Ivanti haalde zijn cloudplatform voor IT-servicemanagement offline na een inbraak.** Microsoft meldde misbruik van applicatie-identiteiten. Ivanti adviseerde klanten hun inloggegevens te vernieuwen en zei dat bij een handvol klanten mogelijk gegevens zijn getroffen. Bron: https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html

**Apple bracht iOS 27.3.1 uit om een kwetsbaarheid te verhelpen die volgens het bedrijf mogelijk tegen specifieke personen is gebruikt.** Het beveiligingsadvies noemt onderzoekers van OpenAI en Citizen Lab. Het zegt niet dat AI de kwetsbaarheid heeft ontdekt. Bron: https://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html

**Huawei zet grotere Atlas-installaties in om te concurreren op AI-capaciteit.** Wired beschrijft de strategie en haalt de schatting van Bernstein aan van ongeveer 50 procent van de Chinese markt voor AI-chips, tegenover 40 procent in 2025. Het artikel geeft geen vergelijkbare prestatietest. Bron: https://www.wired.com/story/huaweis-plan-to-beat-nvidia-atlas-950/

## Zakelijk in het kort

**TrendForce schat dat chipontwerpers zonder eigen fabrieken in het derde kwartaal 168,57 miljard dollar omzetten, aldus The Register.** Bron: https://www.theregister.com/systems/2026/12/21/chip-industry-raking-in-cash-for-now-thanks-to-ai-but-the-future-looks-uncertain/5317945

**ČTK meldde, op basis van de Financial Times, een gedeeltelijke instorting van de staalconstructie op de Monarch-campus van Nscale voordat de bouw werd stilgelegd.** Nscale vroeg om een onderzoek. Bron: https://hnonline.sk/finweb/zahranicna-ekonomika/96319653-pri-vystavbe-datoveho-centra-pre-anthropic-sa-zrutila-konstrukcia-projekt-trapia-aj-problemy-s-financiami

**ČTK meldde een daling van meer dan 4 procent voor het aandeel Anthropic op de eerste dag in de Nasdaq 100 en gaf geen oorzaak voor die beweging.** Bron: https://hnonline.sk/finweb/zahranicna-ekonomika/96319843-akcie-v-usa-rastli-stvrty-den-po-sebe-anthropic-pri-vstupe-do-indexu-nasdaq-100-stratil-vyse-styri-percenta
