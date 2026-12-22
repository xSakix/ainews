+++
title = "Dagelijks AI-overzicht – 5 december 2026"
slug = "dagelijks-ai-overzicht-5-december-2026"
description = "Volgens de ECB gebruikt meer dan de helft van de werkenden in de eurozone AI. HPE verbruikt zijn kwartaalbudget voor tokens in één maand en MiniMax lanceert M4 met 2,74 biljoen parameters."
tags = ["models", "business", "agents", "research"]
date = 2026-12-05T03:59:39+01:00
draft = false
+++

## Belangrijkste nieuws

**Meer dan de helft van de werkenden in de eurozone gebruikt AI, twee keer zoveel als in 2024.** Volgens ECB-vicepresident Boris Vujčić geeft een doorsnee gebruiker aan drie uur per week te besparen. Medewerkers van de ECB schatten dat een snelle, brede invoering de jaarlijkse productiviteitsgroei tien jaar lang met 0,3 tot 0,4 procentpunt kan verhogen. Bij een trage invoering zou die winst ongeveer halveren.

De cijfers combineren enquêtes, prognoses en uitgaven. Ze meten de nationale productie niet rechtstreeks. Naar verwachting besteden bedrijven in 2026 ongeveer 10 procent van hun investeringen aan AI. Leningen voor AI zijn goed voor ongeveer een kwart van de groei in de kredietverlening van banken aan bedrijven. Binnen de ECB dienden 4.700 gebruikers 1,7 miljoen verzoeken in. Hulpmiddelen voor specifieke taken leverden de grootste winst op.

Bron: https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261204~b7cc128979.en.html

**Het aantal Amerikaanse vacatures steeg met 7,9 procent op jaarbasis, maar de langdurige werkloosheid bleef ongewoon hoog.** Volgens Indeed Hiring Lab was het de eerste stijging van die omvang in ruim vier jaar. Onder meer in de softwareontwikkeling en het bankwezen trok de vraag aan. Het aantal banen in loondienst daalde in november met 6.000 en de werkloosheid zakte licht naar 4,0 procent. De banencijfers voor de twee voorgaande maanden werden met 78.000 naar beneden bijgesteld.

Het herstel neemt de tweedeling op de arbeidsmarkt niet weg. Van de werklozen zocht 28 procent al minstens 27 weken naar werk. Buiten recessies was dat aandeel sinds 1950 niet zo hoog. Indeed schreef het herstel van de vacatures noch de lange zoektocht toe aan AI.

Bron: https://www.hiringlab.org/2026/12/04/november-2026-jobs-report/

**De afdeling Hybrid Cloud van HPE verbruikte haar kwartaalbudget voor AI-tokens in één maand.** Volgens technisch directeur Fidelma Russo stevent de afdeling nu af op het dubbele van haar jaarbudget. Werknemers die af en toe een chatbot gebruikten, zetten nu agenten in om ondersteuningsverzoeken te beoordelen, code te schrijven en interne documenten te doorzoeken. De rekening kwam voordat HPE de opbrengst kon meten.

HPE noemt geen bedrag in dollars en geeft geen rendementscijfer voor de tokens. Ook bedrijven als Uber en Accenture moesten het gebruik begrenzen toen het sneller toenam dan verwacht. De afdeling voert budgetten per team en taak in en houdt de toegang open.

Bron: https://www.theregister.com/2026/12/04/hpe_ai_budget_tokens/

**MiniMax heeft M4 uitgebracht met 2,74 biljoen parameters, waarvan er per token 66 miljard actief zijn.** Het multimodale model heeft een contextvenster van een miljoen tokens. Via de API en het programmeerproduct van MiniMax kost het 0,80 dollar per miljoen inputtokens en 3,10 dollar per miljoen outputtokens. Het bedrijf zegt de gewichten vrij te geven na interne en externe veiligheidsbeoordelingen. Het noemt geen datum of licentie.

Volgens MiniMax verkleint sparse attention de KV-cache per token tot een kwart van die in het vorige ontwerp. De verwerkingssnelheid bij het inlezen van de prompt stijgt met een factor 4,48 en bij het decoderen met een factor acht. De openbare benchmarktabel en de claims over chipontwerp, cryptografie en zelfverbetering zijn afkomstig van het bedrijf. De gewichten zijn nog niet beschikbaar voor onafhankelijke tests.

Bron: https://www.minimax.io/blog/m4

**Personal Agent Bench meet of financiële agenten zich aan de regels houden én hun taken afmaken.** De open benchmark geeft agenten 14 financiële taken, van rekeningen betalen tot geld overboeken. Verborgen valkuilen toetsen hoe ze omgaan met uitgavenlimieten, goedkeuringen en het delen van informatie. Het best scorende systeem volgens de gepubliceerde resultaten, Codex met GPT-6.2 Astra, voltooide 76 procent van de taken en scoorde 74 procent op betrouwbaarheid.

Elk getest systeem voltooide meer taken dan het binnen de regels wist af te handelen. Nanobot met Claude Sonnet scoorde 75 procent op voltooiing en 68 procent op betrouwbaarheid. Voor Pi was dat 62 en 57 procent. De makers gebruikten een kleine openbare testset en testten niet bij banken, maar de twee scores maken fouten zichtbaar die op een ranglijst voor taakvoltooiing verborgen blijven.

Bron: https://github.com/jasontjames/personal-agent-bench

**Zes open modellen wisselden van plaats toen Hugging Face ze in een andere omgeving voor programmeeragenten testte.** De onderzoekers lieten de modellen 29 taken drie keer uitvoeren met Terminus-2 en Codex. GLM-5.3-Flash scoorde 0,273 met Terminus-2 en 0,152 met Codex. Andere modellen verschoven minder of juist in de tegenovergestelde richting.

Volgens de auteurs geeft ook de tokenprijs op zichzelf een vertekend beeld. Inclusief herhaalde interacties en redeneerstappen lagen de totale kosten per taak tussen ongeveer 7 en 220 dollar. De steekproef is klein, elke score berust op slechts drie pogingen en de omgevingen bieden verschillende hulpmiddelen en prompts. De resultaten laten zien hoe weinig een modelnaam alleen over het hele systeem zegt.

Bron: https://huggingface.co/blog/agent-evals

## Nieuwe modellen en releases

**Microsoft heeft vier Sico-GUI-modellen uitgebracht die Android bedienen, met 0,8 tot 9 miljard parameters.** Het team trainde ze met 89.577 voorbeelden uit herhaalde interacties tussen een agent en zijn omgeving. Op AndroidWorld steeg het model met 9 miljard parameters volgens Microsoft na deze trainingsfase van 45,4 naar 61,5 en het model met 2 miljard van 12,1 naar 41,1. Microsoft voerde de tests zelf uit. De modellen werken alleen met Android en de modelkaart waarschuwt tegen het gebruik van echte accounts. Bron: https://huggingface.co/microsoft/Sico-GUI-9B

**Google introduceerde MedGemma 2 met een mixture-of-experts-model van 26 miljard parameters en een embeddingmodel van 4 miljard.** De modellen zijn bedoeld voor medische teksten en beelden en vereisen toezicht van een arts. Googles aankondiging bevat geen benchmarktabel of licentievoorwaarden. De modelkaart is beperkt toegankelijk. Bron: https://blog.google/innovation-and-ai/technology/health/medgemma-2/

**NVIDIA publiceerde CodonFM-5B voor het optimaliseren van coderende DNA-sequenties.** Volgens NVIDIA leverden gegenereerde sequenties in A549-cellen bijna vier keer zoveel GFP-eiwit op als het wildtype en in een andere proef twee keer zoveel luciferase. De proeven omvatten bescheiden aantallen, in de grafieken ontbreken enkele exacte benchmarkwaarden en het bericht noemt geen licentie. Bron: https://developer.nvidia.com/blog/codonfm-5b-generative-ai-for-codon-optimization/

**Black Forest Labs bracht FLUNG-8B uit, een taalmodel dat met een flowmethode blokken van 128 tokens parallel herziet.** Het model heeft 7,9 miljard parameters, is getraind op een biljoen tokens uit open data en genereert met de standaardinstellingen gemiddeld 4,8 tokens per voorwaartse doorgang. De CC BY-NC 4.0-licentie sluit commercieel gebruik uit. Het model is op het Engels gericht en vereist aangepaste code uit een externe bron. Bron: https://huggingface.co/black-forest-labs/FLUNG-8B

**Multiverse verkleinde een model voor robotbesturing van 3,62 miljard parameters tot Ash met 1,5 miljard.** Op basis van simulatiebenchmarks meldt het bedrijf snellere inferentie op een H200 en werking op Jetson- en Raspberry Pi-hardware. De aangepaste licentie stelt voorwaarden aan bedrijven met meer dan 20 miljoen dollar omzet. Bron: https://huggingface.co/blog/multiverse-computing/ash

**Gemini 4 bewaart impliciet gecachte promptgegevens nu tot 12 uur op versleutelde SSD’s.** Google rekent geen aparte opslagkosten en geeft geen vergelijking van de kosten of het aandeel verzoeken dat uit de cache wordt beantwoord. Bron: https://ai.google.dev/gemini-api/docs/changelog

**Codex CLI 0.174 voegt cloudchats, een weergave van wijzigingen naast elkaar en een experimenteel Agent Command Center toe.** De release biedt ook meer instellingen voor samenvattingen van redeneerstappen en voor het gebruik van Vertex en eigen gateways. Prestatiemetingen ontbreken. Bron: https://github.com/openai/codex/releases/tag/rust-v0.174.0

## Onderzoek

**Een toestandswijziging van één token bracht de nauwkeurigheid bij een taak waarin modellen hun oordeel moesten herzien van 12,92 op 82,58.** Volgens de preprint legden twee modellen met 8 miljard parameters de juiste toestand vaak intern vast, maar gebruikten ze die niet voor hun oordeel. Een expliciete wijziging van het toestandstoken corrigeerde veel antwoorden. Zo konden de onderzoekers op gecontroleerde logicabenchmarks onderscheid maken tussen het vastleggen en het uitlezen van informatie. Bron: https://arxiv.org/abs/2612.03544

**Een hoger leertempo verkleinde een taalcircuit van 154 neuronen tot zes.** De onderzoekers vergeleken 35 kleine modellen in de stijl van Llama. Een zestienvoudig leertempo leverde bij dezelfde verlieswaarde het kleinere circuit op in een model met 153 miljoen parameters. Ongeveer drie richtingen in de residuele representatie droegen het gedrag nog steeds. Het experiment omvat kleine modellen en drie synthetische syntaxisregels. Bron: https://arxiv.org/abs/2612.05505

**Agenten die hun eigen bewerkingsprocedure aanpasten, behaalden betere validatieresultaten, maar leverden geen consistent betere bewerkers op.** Volgens de preprint *Waiting for Gödel* gebruikten de doorontwikkelde bewerkers minder tokens. Wijzigingen aan de prompt verkleinden het voordeel en de bewerkers verbeterden latere bewerkingsronden niet betrouwbaar. Het bewijs komt uit één experimentele omgeving. Bron: https://arxiv.org/abs/2612.06167

**Volgens HarnessTax had de omgeving van een programmeeragent meer invloed op de kosten dan op de slaagkans.** Acht modellen draaiden met Claude Code, Codex en Pi op vier benchmarks. Met Claude Fable 5 op Terminal-Bench 4.0 kostte Claude Code 2,1 keer zoveel als Pi zonder statistisch aantoonbaar verschil in slaagkans. Het inschakelen van subagenten in Codex verdrievoudigde de kosten op Terminal-Bench 2.0 zonder de slaagkans te verhogen. Bron: https://arxiv.org/abs/2612.05657

**Acht taalmodellen beoordeelden 1.404 inzendingen en misten 33 tot 47 procent van de zwakke punten.** Volgens de preprint leverden de systemen samen het equivalent van slechts 2,4 tot drie menselijke beoordelaars. Hun fouten vertoonden twee tot vier keer zoveel onderlinge samenhang. De auteurs publiceerden code, uitvoeringssporen en annotaties. Welke inzendingen en beoordelingsmethode zij kozen, blijft bepalend voor de uitkomst. Bron: https://arxiv.org/abs/2612.05742

**Programmeeragenten reproduceerden 23,9 procent van 47 onderzoekstaken en overtraden bij 16,9 procent van 423 uitvoeringen de veiligheidsregels.** ReproBoundary beoordeelt apart of een agent resultaat boekt en of hij zich aan de grenzen voor middelen en toegang houdt. De taken vormen een samengestelde steekproef van wetenschappelijk werk. Bron: https://arxiv.org/abs/2612.03381

**Van 443 onderzochte LangGraph-repository’s bleek 67,3 procent een workflow of een systeem met één agent te bevatten.** Volgens de auteurs suggereerde 40,7 procent van de projectbeschrijvingen meer samenwerking tussen agenten dan de architectuur liet zien. Gegenereerde code miste vaak isolatie. Het benoemen van repository’s en het indelen van architecturen vergen een oordeel van de beoordelaar. Bron: https://arxiv.org/abs/2612.05071

**Hergebruik van een KV-cache verkortte de wachttijd tot het eerste token met een factor 2,52, maar veranderde 40,6 tot 85,7 procent van de beveiligingsbevindingen.** Volgens de preprint bleef bij de verschillende tests door het hergebruik van context 21,7 tot 89,5 procent van de bevindingen achterwege. De tijdwinst ging dus gepaard met grote verschillen in wat het model rapporteerde. Bron: https://arxiv.org/abs/2612.03697

**Veiligheidsscores veranderden wanneer dezelfde inhoud in een ander schrift werd weergegeven.** Volgens een preprint kan een ander schrift een automatisch veiligheidsoordeel doen omslaan. Dat wijst op gevoeligheid voor de vorm, terwijl de betekenis gelijk blijft. Bron: https://arxiv.org/abs/2612.05682

**Visuele controle tijdens het genereren verhoogde scores op teltaken met maximaal 20,7 punten.** De methode controleert tussentijds het gerenderde resultaat, al vóór het eindantwoord. Bron: https://arxiv.org/abs/2612.04227

**Een nieuwe aanval reconstrueert informatie over het basismodel uit LoRA-adapters.** De auteurs laten zien dat verschillen tussen gewichten met een lage rang meer over het onderliggende model kunnen prijsgeven dan het kleine adapterbestand doet vermoeden. Bron: https://arxiv.org/abs/2612.00549

## Economie en werk

**Californië verplicht grote bedrijven klanten binnen 15 minuten met een medewerker in contact te brengen.** Vanaf 1 januari 2027 moeten ondernemingen met minstens 500 miljoen dollar jaaromzet een medewerker beschikbaar stellen of een telefoongesprek binnen één werkdag inplannen. AB 1609 verbiedt chatbots ook om zich als mens voor te doen. Lokale aanklagers kunnen 5.000 dollar eisen bij een eerste overtreding en 10.000 dollar bij volgende overtredingen. Bron: https://arstechnica.com/tech-policy/2026/12/california-to-chatbot-weary-customers-starting-in-2027-you-can-demand-a-human-agent/

**NVIDIA stelde zijn kwartaalrapportage uit nadat het wezenlijke tekortkomingen in de financiële controles had gemeld.** Volgens het bedrijf gaf de top onvoldoende het goede voorbeeld en bereikten sommige zakelijke relaties en meldingen via de interne meldlijn de verantwoordelijken niet. Tijdens een hoorzitting in de Senaat erkende Jensen Huang ook dat er wordt gesmokkeld met computers die NVIDIA-chips bevatten. NVIDIA zegt dat het onderzoek geen fouten in gepubliceerde cijfers heeft opgeleverd. Er is geen aanklacht of sanctie bekendgemaakt. Bron: https://techcrunch.com/2026/12/04/in-new-sec-filing-nvidia-faults-its-own-bosses-as-huang-probe-continues/

**TSMC voegde 100 miljard dollar toe aan zijn investeringsplannen voor Arizona, waarmee het aangekondigde totaal op 265 miljard dollar komt.** Het bedrijf maakte dit bekend bij de start van de bouw van een vijfde waferfabriek. Voor de extra uitgaven noemde het geen productieprocessen, verpakkingscapaciteit of opleverdata. Bron: https://techcrunch.com/2026/12/04/tsmc-adds-100b-to-arizona-factory-because-everyone-is-thirsty-for-chips/

## Prompttechnieken

**Dmitry Frank stelt vijf niveaus voor programmeren met AI en een beoordelingscyclus van tien stappen voor.** De methode loopt van automatische aanvulling via afgebakende implementatietaken tot gedelegeerd werk. Schema’s, tests en menselijke beoordeling van beslissingen blijven verplicht. Frank zegt dat werk dat hem vroeger 15 tot 20 dagen kostte nu twee tot vier dagen vergt. Een controlegroep ontbreekt. Bron: https://dmitryfrank.com/articles/ai_for_coding_in_2026

## Wat mensen bouwen

**Sinter draait gekwantiseerde modellen op Apple silicon met een engine op basis van Rust en Metal 4.** Op een M3 Ultra haalt Qwen4 volgens de auteur 82 tokens per seconde, tegen 21,88 met mlx-lm. Bij speculatief decoderen haalt Sinter 138 tot 205 tokens per seconde. De auteur voerde de tests zelf uit. Het project heeft een MIT-licentie, vereist macOS 26 en beveelt minstens 32 GB geheugen aan. Bron: https://github.com/andrewharp/sinter

**rust-blender-mcp ontsluit 26 Blender-gereedschappen en kan wijzigingen per transactie terugdraaien.** De server met Apache-licentie maakt modelleren, renderen en het inspecteren van scènes toegankelijk voor agenten. Volgens de eigen benchmark kost de serverlaag acht tot 150 keer zoveel tijd als de onderliggende bewerking, over het geheel genomen ongeveer 20 keer zoveel. Bron: https://github.com/Poly-Hammer/rust-blender-mcp

**Posit brengt met MCP Console sessies voor R, Python en SQL samen in één uitvoerbaar Rust-bestand.** Standaard zijn alleen leesbewerkingen toegestaan en de beheerder kan handelingen weigeren. De documentatie vermeldt wel dat een proces nog steeds vertrouwelijke gegevens op de host kan lezen, tenzij de beheerder die paden blokkeert. Het project is een voorlopige versie onder de MIT-licentie. Bron: https://github.com/posit-dev/mcp-console

**ArsGuard herkent promptinjectie voordat een agent handelt.** Het project meldt goede resultaten in eigen tests. Een onafhankelijke controle vond ongeveer 20 procent foutpositieven en zwakkere prestaties op Engelstalige tests voor jailbreaks. De code heeft een MIT-licentie. Bron: https://github.com/Agent-Ark/ArsGuard

**Weavon is een documentconverter van 9,3 MB in Rust die naar eigen zeggen compatibel is met 99,93 procent van de Pandoc-tests.** Volgens de auteurs werkt hij 15 tot 50 keer zo snel. In de reacties wezen lezers erop dat de PDF-uitvoer in de Pandoc-compatibiliteitsmodus is uitgeschakeld. Bron: https://github.com/weavon/weavon

## Het lezen waard

**Een essay noemt het begrip dat door uitbesteding verloren gaat “intellectuele schuld”.** Het bundelt onderzoeksgegevens en praktijkverhalen over mensen die door AI geschreven werk opleveren dat zij zelf niet kunnen uitleggen of onderhouden. De bijbehorende discussie berust op ervaringen en bevat geen gecontroleerde meting. Bron: https://www.noemamag.com/intellectual-debt-after-generative-ai/

**MiniMax beschrijft het trainingssysteem achter M4.** Forge 2 brengt de uitvoering van agenten onder in AFlow en coördineert reinforcement learning tussen blackbox- en whiteboxomgevingen, volgens het bedrijf op een schaal van 10.000 accelerators. De cijfers over stabiliteit en verwerkingssnelheid zijn afkomstig van MiniMax. Bron: https://www.minimax.io/blog/forge-v2

**Anthropic verwerpt het trainingsverlies als enige snelheidslimiet voor de krachtigste modellen.** Volgens het bedrijf zijn verlieswaarden van verschillende labs onvergelijkbaar. Voor Claude 3.5, 3.6 en 3.7 Sonnet toont het vrijwel identieke waarden, terwijl zijn capaciteitenindex van 130 naar 140 stijgt. Anthropic stelt voor om capaciteiten, het ontwijken van toezicht en de versnelling van AI-onderzoek samen te meten. Het bewijs over de afstemming van modellen op menselijke doelen is voorlopig. Bron: https://www.anthropic.com/research/measuring-capabilities-pacing-frontier

## Hacker News

**Een gerucht over P-256 trok 558 reacties, zonder dat iemand een aanval publiceerde.** Een anoniem essay en Bruce Schneier brachten de speculatie onder de aandacht dat AI een bij de NSA bekende zwakte had herontdekt. Deelnemers bespraken aanvallen met derdemachtswortels en de overstap naar andere technieken. Seth Larson publiceerde instructies om sleutels voor 256-bitkrommen te vinden. Geen enkel lab of overheidsorgaan heeft de vermeende doorbraak bevestigd. Bron: https://news.ycombinator.com/item?id=50762585

**OpenAI publiceerde een preprint die het bestaan claimt van exotische gladde homotopie-4-sferen.** De repository vermeldt niet welke bijdrage AI leverde. De geclaimde uitkomst is nog niet door vakgenoten beoordeeld of onafhankelijk gecontroleerd. De discussies op Hacker News bevatten zowel voorzichtige lof als waarschuwingen dat de open vraag nog niet als opgelost kan gelden. Bron: https://news.ycombinator.com/item?id=50769342

**Een klant van Google Cloud meldt een Vertex AI-rekening van 76.000 dollar nadat een waarschuwing ongeveer tien uur te laat kwam.** Het gaat om het eigen relaas van de auteur. Onafhankelijke verificatie ontbreekt. Deelnemers beschreven hoe systemen mislukte verzoeken blijven herhalen en pleitten voor tokenlimieten in de applicatie zelf. Bron: https://news.ycombinator.com/item?id=50760520

**Gebruikers van OpenAI Dot meldden zowel nuttige waarschuwingen als gemiste controletaken.** Eén gebruiker beschreef een ontdekking zonder voorafgaand verzoek. Anderen vertelden dat de assistent een kennisgeving over gevaarlijk afval vond, alleen weerberichten stuurde of een belastingfout opmerkte. Dit zijn persoonlijke ervaringen. Bron: https://news.ycombinator.com/item?id=50768834

## YouTube

**Latent Space interviewt Artificial Analysis over de vernieuwde Intelligence Index.** Volgens de kanaalbeschrijving wegen programmeren, wetenschap, kenniswerk en algemene capaciteiten in versie vijf even zwaar. Besloten of voor de toets apart gehouden evaluaties maken 60 procent uit. Het twee uur durende gesprek behandelt taakkosten, de invloed van de agentomgeving en een door een model bestuurde robotarm. De geïnterviewden beheren de benchmark. Bron: https://www.youtube.com/watch?v=fJ9ikum0zaA

**Bij AI Engineer vertelt Aviator over het beoordelen van vier keer zoveel pull requests.** Een team van negen ontwikkelaars verschoof de aandacht van het lezen van codewijzigingen naar het controleren van de bedoeling, de beslissingen en het onderliggende bewijs. De beschrijving geeft geen resultaatcijfers. De spreker verkoopt een product voor codebeoordeling. Bron: https://www.youtube.com/watch?v=Hs6nyeN5-bw

**Bij AI Engineer legt Qodo uit hoe het risico van samenvoegen los van codefouten kan worden beoordeeld.** De voorgestelde signalen zijn de reikwijdte van de gevolgen, de complexiteit van het gedrag en de potentiële schade. Er zijn drie beoordelingstrajecten. De presentatie geeft geen meetresultaten. Bron: https://www.youtube.com/watch?v=u97zh6Rx8to

**Factory en HumanLayer demonstreren werkprocessen voor langdurige agenttaken.** De workshop behandelt gedeelde context, afgeschermde cloudomgevingen, semantische vergelijkingen en het omzetten van terugkerende opmerkingen uit beoordelingen in herbruikbare vaardigheden. Het is een demonstratie door leveranciers zonder meetcijfers. Bron: https://www.youtube.com/watch?v=OU0iA4Xo3Xw

## In het kort

**Chrome vertrouwt vanaf 15 maart 2027 nieuw uitgegeven P-256-webcertificaten niet meer.** Bestaande certificaten blijven geldig. Het besluit betekent niet dat P-256 is gekraakt. Google en Mozilla versnellen de overstap naar postkwantumcryptografie terwijl het gerucht over het algoritme onbevestigd blijft. Bron: https://arstechnica.com/security/2026/12/chrome-will-stop-trusting-popular-https-certificates-in-march/

**Volgens DoorDash gebruikten aanvallers geautomatiseerde AI-hulpmiddelen bij een datalek dat het bedrijf op 3 december bekendmaakte.** De buit bestond uit namen, contactgegevens en bezorglocaties. Wachtwoorden en volledige betaalgegevens zaten er niet bij. DoorDash noemt geen hulpmiddelen, dader of aantal getroffen personen. Bron: https://www.theregister.com/cyber-crime/2026/12/04/ai-wielding-crooks-help-themselves-to-doordash-user-data/5314694

**Drie nieuwe CVE’s treffen onderdelen van AI-toepassingen.** De NVD vermeldt een injectiekwetsbaarheid in de embeddingopslag van LangChain4j, uitputting van systeemmiddelen en SSRF in markdownify-mcp, en een fout in Graphify waardoor lokale bestanden in de context van een taalmodel terecht kunnen komen. De ernstscores liggen afhankelijk van de CVSS-versie tussen 5,5 en 9,2. Er zijn geen meldingen van misbruik in de praktijk. Bronnen: https://nvd.nist.gov/vuln/detail/CVE-2026-145153, https://nvd.nist.gov/vuln/detail/CVE-2026-145358, https://nvd.nist.gov/vuln/detail/CVE-2026-144587

**Het Amerikaanse federale hof van beroep voor het tweede circuit heeft de DMCA-zaak van Raw Story en AlterNet tegen OpenAI heropend.** Volgens het hof mogen de uitgevers procederen over hun stelling dat titels en auteursnamen bij het kopiëren van artikelen zijn verwijderd. De zaak gaat terug naar de rechtbank van eerste aanleg. Het hof spreekt zich niet uit over de inhoud. Bron: https://www.courthousenews.com/news-outlets-score-win-in-openai-copyright-fight/

## Zakelijk in het kort

**De Europese Commissie presenteerde Chips Act 2.0 aan bestuurders uit de chipsector.** Haar samenvatting noemt geen uitgaven, capaciteitsdoelen of tijdschema. De omvang van het voorstel valt daardoor nog niet te bepalen. Bron: https://digital-strategy.ec.europa.eu/en/news/executive-vice-president-virkkunen-presents-chips-act-20-high-level-roundtable-semiconductors
