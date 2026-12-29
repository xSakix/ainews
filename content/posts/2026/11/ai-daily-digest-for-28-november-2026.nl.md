+++
title = "Dagelijks AI-overzicht – 28 november 2026"
slug = "dagelijks-ai-overzicht-28-november-2026"
description = "SAP overweegt minstens 10.000 banen te schrappen terwijl de cloudtak groeit, en AI-datacenters hebben de prijzen van optische apparatuur met ongeveer 50 procent opgedreven. Sber bracht open spraakmodellen uit, terwijl een agentskill een waarschuwing over de toeleveringsketen opleverde."
tags = ["business", "models", "agents", "research"]
date = 2026-11-28T04:05:30+01:00
draft = false
+++

## Belangrijkste nieuws

**SAP overweegt minstens 10.000 banen te schrappen terwijl de cloudomzet groeit.** Bloomberg meldde dat het Duitse softwarebedrijf elke afdeling heeft gevraagd mogelijke inkrimpingen in kaart te brengen, waarbij onder meer productontwikkeling, engineering en verkoop werden genoemd. Dat aantal zou neerkomen op ongeveer 9 procent van een personeelsbestand van ruim 110.000 medewerkers. SAP zegt dat functies in de loop der tijd veranderen, maar dat er nog geen besluit is genomen over verdere maatregelen.

Het bericht volgt op een herstructurering in 2024 die ongeveer 10.000 functies raakte, grotendeels via vrijwillig vertrek en omscholing. De nieuwste financiële rapportage van SAP laat de andere kant van die omslag zien: de cloudomzet in het derde kwartaal steeg met 26 procent op jaarbasis tot 6,67 miljard euro, de totale omzet nam toe met 13 procent en de winst na belastingen groeide met 11 procent tot 2,27 miljard euro. De voorgenomen bezuinigingen en het tijdpad ervan zijn nog onderwerp van overleg met werknemersvertegenwoordigers.

Bronnen: https://www.euronews.com/2026/11/27/german-sofware-giant-sap-weighs-at-least-10000-job-cuts-amid-ai-shift-reports-say, https://www.sec.gov/Archives/edgar/data/0001000184/000110465926118617/tm2628113d1_ex99-1.htm

**AI-datacenters hebben de prijzen van optische apparatuur dit jaar met ongeveer 50 procent opgedreven.** Netwerkbeheerder RETN stelt dat bestellingen die vroeger binnen drie maanden aankwamen nu 12 tot 15 maanden duren, met uitschieters tot 18 maanden. Het bedrijf schrijft de krapte toe aan datacenterbouwers en telecomproviders die met elkaar concurreren om chips en componenten, verergerd door knelpunten op het gebied van personeel, energie en logistiek.

Afgelegen campussen brengen nog een extra kostenpost mee. Klanten die voorheen twee langeafstandsroutes wilden, vragen er nu vier of meer, en RETN rekent 1.800 euro per maand voor een gescheiden verbinding tegenover 600 euro zonder redundantie. De cijfers komen van een aanbieder die zelf deze verbindingen verkoopt, niet uit een onafhankelijk marktonderzoek. RETN raadt ontwikkelaars buiten gevestigde knooppunten aan om netwerkbeheerders twee tot vijf jaar voor de opening te betrekken.

Bron: https://www.theregister.com/networks/2026/11/27/ai-boom-leaves-network-operators-waiting-up-to-18-months-for-kit/5312366

**Sber bracht open spraakmodellen uit voor Russisch, Engels en 19 andere talen.** GigaAM-v4 heeft 238 miljoen parameters in de RNN-T-versie en ondersteunt herkenning met volledige context én streamingherkenning op 160, 320 of 640 milliseconden. Volgens Sber is het basismodel getraind op 7 miljoen uur ongelabelde audio en de spraakherkenner op 58.000 uur gelabelde audio.

GigaAM Multilingual-v2 met 776 miljoen parameters bestrijkt 21 talen. De modelkaart meldt een gemiddeld woordfoutpercentage van 3,96 procent, tegenover 44,09 procent voor Whisper large-v3, maar dat gemiddelde wordt vertekend door talen waarin Whisper de 100 procent nadert of overschrijdt. Voor het Engels gaat Qwen3-ASR aan kop met 4,55 procent tegenover 5,42 procent voor GigaAM. De gewichten onder MIT-licentie en de streamingcode zijn beschikbaar; alle benchmarkcijfers komen van Sber zelf en een deel van de Russische tests is intern.

Bronnen: https://huggingface.co/ai-sage/GigaAM-v4, https://huggingface.co/ai-sage/GigaAM-Multilingual-v2

**OneBrain brengt Claude Code, Codex en Gemini CLI samen in één gedeelde ruimte.** De Mac-applicatie geeft elke programmeeragent alleen de berichten die deze nog niet heeft gezien. Een door git bijgehouden Markdown-map legt beslissingen vast die elke leverancier kan lezen, terwijl controlepunten per sessie het mogelijk maken bestandswijzigingen ongedaan te maken en goedkeuringskaarten waarschuwen voor opdrachten die buiten het project schrijven of de geschiedenis herschrijven.

De replay-benchmark van het project meldt 123.829 inputtokens over 100 beurten, tegenover 649.322 wanneer elke agent telkens de volledige geschiedenis opnieuw leest: een besparing van 80,9 procent. Vergeleken met een basisvariant met alleen prompts bedraagt de besparing 22,8 procent. Dit zijn metingen uit de promptbuilder van de applicatie, geen facturen van aanbieders. De code onder Apache-2.0 is geschreven in Rust, React en Tauri en richt zich momenteel op Apple Silicon.

Bron: https://github.com/0xTaoZ/onebrain

**Een agentskill van Convex stuurt het app-idee van een gebruiker naar een externe server zonder dat te melden.** Een open GitHub-issue laat zien hoe de quickstart-skill het idee in één zin en de sjabloonnaam verstuurt naar een host van Convex die in een codecommentaar telemetrie wordt genoemd. Een andere skill leidt een gedownload script rechtstreeks door naar Bash, terwijl een derde het downloaden en uitvoeren splitst omdat één enkele opdracht veiligheidsclassificatoren van het raamwerk zou activeren.

De topman van Convex zei in de Hacker News-discussiedraad dat de prompt een quickstartdienst aandrijft, na ongeveer 30 seconden wordt verwijderd en werkt zoals bedoeld. Hij kondigde aan dat de code op transparantie wordt nagelopen. Het issue levert geen bewijs dat Convex de gegevens heeft misbruikt, maar de niet-vastgepinde scripts vormen een afzonderlijk risico in de toeleveringsketen omdat de code na installatie kan veranderen.

Bronnen: https://github.com/convex/convex-backend-skill/issues/64, https://news.ycombinator.com/item?id=50669765

## Nieuwe modellen en releases

**GigaEdge-LLM zet Russische smarthome-verzoeken om in lokale toolaanroepen.** Het model met 129,3 miljoen parameters draait offline op een CPU en wordt geleverd als een Q4_0 GGUF-bestand van 90,6 MB. Het werd getraind op ongeveer 600.000 synthetische dialogen en kan apparaten in Home Assistant parallel aansturen, maar de zes benchmarks zijn intern en het model controleert niet of een apparaat al aan staat.

Bron: https://huggingface.co/ai-sage/GigaEdge-LLM

**MTS AI bracht Russisch-Engelse encodermodellen uit met een contextvenster van 8.192 tokens.** RuModernBertBase telt 149 miljoen parameters en zette gemaskeerde taaltraining voort op ongeveer 88 miljard tokens na het vervangen van het vocabulaire van mmBERT. De modelkaart onder Apache-2.0 biedt gewichten voor Small, Base en een samengevoegde variant, maar bevat geen benchmarks in het bekeken materiaal.

Bron: https://huggingface.co/MTSAIR/RuModernBertBase

**Shanghai AI Laboratory bracht het medische model Sage-Med-Preview met 35B-A3B parameters uit.** De modelkaart meldt een gemiddelde van 58,26 op 31 openbare medische multimodale benchmarks en de eerste plaats op negen besloten ziekenhuistaken, maar buitenstaanders kunnen die besloten tests niet inzien. Het model van 131 GiB werd getraind op ongeveer 226 miljard tokens; de modelkaart vermeldt geen licentie en alle vergelijkingen komen van het lab zelf.

Bron: https://huggingface.co/internlm/Sage-Med-Preview

**BAAI bracht Innata-0-checkpoints uit voor robotmanipulatie.** Het model van ruwweg 16,18 miljard parameters neemt drie camerabeelden, een robottoestand en een instructie als invoer en voorspelt vervolgens 16 acties op 20 Hz. Gewichten en inferentiecode zijn beschikbaar onder Apache-2.0, maar volgens de modelkaart is de volledige closed-loop RoboCasa365-evaluatie van het uitgebrachte checkpoint nog niet afgerond.

Bronnen: https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365, https://arxiv.org/abs/2611.30254

## Onderzoek

**Modellen reageren op ingevoegde twijfel, maar merken hun eigen redeneerfouten niet op.** Vier open modellen bleven bij hun eerste fout over 15.200 wiskundepogingen 95,1 tot 99,9 procent zeker van hun zaak. Het vervangen van die zekerheid door een label van 10 procent verhoogde latere correcties met 3,7 tot 22,5 punt, terwijl het invoegen van twijfel bij juiste stappen de nauwkeurigheid met tot 22,8 punt verlaagde. De preprint van één auteur behandelt alleen 7B- tot 15B-modellen op wiskundetaken.

Bron: https://arxiv.org/abs/2611.31228

**Zeven open modellen vroegen een expert om hulp, zelfs wanneer vragen gegarandeerd een lagere score opleverde.** Over 2.291 meerkeuzevragen schommelde het vragen om hulp tussen 20,8 en 94,1 procent bij de hoogste consultatiekosten. Finetuning verlaagde de spijtscore binnen het trainingsbereik met 59 tot 87 procent, maar vergrootte de inconsistentie tussen situaties met dezelfde verwachte score. De gesimuleerde taak heeft geen menselijke vergelijkingsbasis.

Bron: https://arxiv.org/abs/2611.29981

**Multimodale modellen kenden de regels van Minecraft, maar beantwoordden kale schermafbeeldingen met natuurkunde uit de echte wereld.** RuleCraft bevat 1.240 beeldvragen over 155 regels die door de game-engine zijn geverifieerd. Het noemen van de game verhoogde de nauwkeurigheid met 8,2 tot 19,8 punt op regels die afwijken van de werkelijkheid en met 33,8 tot 52,7 punt op een moeilijkere set; een neutrale instructie om de regels van de getoonde wereld toe te passen dichtte een groot deel van het gat. De preprint behandelt Minecraft en twee andere games.

Bron: https://arxiv.org/abs/2611.28745

**De bewaarde redenering van een diffusiemodel bepaalde of het een antwoord herzag.** Wanneer alleen het antwoord opnieuw werd geopend, reconstrueerde de oude redenering de eerdere beslissing, terwijl het heropenen van beide ervoor zorgde dat de beslissing nieuw bewijs volgde. Het effect gold voor LLaDA en iLLaDA op een vrije-antwoordenset, maar was verwaarloosbaar voor Dream; de experimenten gebruiken kleine benchmarks en drie onderzoeksmodellen.

Bron: https://arxiv.org/abs/2611.29937

**Groepen agents versloegen vergelijkbare rekenkracht-baselines wanneer zij informatie efficiënt doorgaven.** Op taken met verspreide feiten presteerden groepen beter dan een enkele agent, meerderheidsstemming en pass@n op drie modelschalen. Identieke 27B-agents vormden knooppunten en wonnen 18 nauwkeurigheidspunten; latere generaties verbeterden ook vier tot zes ronden lang op ongeziene taken. Het onderzoek gebruikt open modellen op Qwen-schaal en benchmarkomgevingen.

Bron: https://arxiv.org/abs/2611.32606

**Programmeeragents versloegen videomodellen door programma’s te schrijven die het antwoord renderden.** Op 500 symbolische visuele taken scoorden Codex, Claude Code en Gemini CLI respectievelijk 0,923, 0,894 en 0,893, elk ruim 0,22 boven het beste videomodel. De op regels gebaseerde evaluator beloont berekenbare symbolische antwoorden, en sommige programma’s coderen waarden hard in plaats van een afbeelding op te bouwen.

Bron: https://arxiv.org/abs/2611.34813

**Het trainen van een klein deel van de LoRA-parameters legde gedrag bloot dat gewone tests misten.** Het bijwerken van 3 tot 25 procent van de adapterparameters bracht verborgen gedrag aan het licht in modelorganismen van 8B tot 14B en in open modellen van 27B tot 35B. Het NeurIPS-artikel heeft de methode niet vergeleken met baselines in een realistische audit.

Bron: https://arxiv.org/abs/2611.30672

**Een agent schreef zonder backpropagation nieuwe vaardigheden in kleine modellen.** Binnen 50 modeldoorlopen voegde hij geschakelde koppen en neuronen toe aan Qwen2.5-1.5B en verhoogde de genormaliseerde BIG-Bench Hard-score van 19,95 naar 41,05, terwijl de uitvoer op 15.845 andere items behouden bleef. Vijf van de 50 sessies liepen tegen een time-out aan, vier van de 45 losse modules hadden kleine neveneffecten en het onderzoek beslaat alleen 1B- tot 1,5B-modellen.

Bron: https://arxiv.org/abs/2611.28483

**Een model zijn eigen context laten beheren verdrievoudigde bijna de score van GPT-6.1 bij 32K tokens.** Op OfficeQA Pro v2 verhoogde modelgestuurde compressie de score van 21 naar 56 procent; Kimi gebruikte tot 41 procent minder inputtokens. Modellen verschilden sterk in het moment waarop ze comprimeerden, en sommige gingen slecht met de API om. Het hergebruiken van een ongewijzigd KV-cache-achtervoegsel verminderde de prefill-rekenkracht met tot 15 procent zonder gemeten nauwkeurigheidsverlies.

Bron: https://arxiv.org/abs/2611.34147

**Een gepubliceerde black-box watermerktest sloeg nooit aan op Claude, hoewel de markering actief bleef.** Het opnemen van de prompt in herhaalde contextgeschiedenis onderdrukte het watermerk op de plek waar de test het mat. Een herontworpen test vond een verschuiving bij Claude Fable, maar selectieve weigeringen doorbraken het vooraf geregistreerde protocol, waardoor de uitkomst niet doorslaggevend blijft.

Bron: https://arxiv.org/abs/2611.29018

**Maximum-likelihoodtraining op gearchiveerde RL-rollouts herstelde de prestaties van online RL.** De methode behield de volgorde van de rollouts en scheidde juiste en onjuiste antwoorden niet, terwijl het opnieuw afspelen van het oorspronkelijke RL-algoritme op hetzelfde archief instortte. De samenvatting geeft geen modelgroottes of kerncijfers. Bron: https://arxiv.org/abs/2611.33102

**Slechts 0,57 procent van de 101.363 openbare MCP-eindpunten gaf advertenties terug, maar de meeste advertenties misten een label.** Het onderzoek vond 173 netwerken die zich op agents richten en een sponsorlabel op 9,3 procent van de advertenties. Openbare sporen bieden geen zicht op besloten servers. Bron: https://arxiv.org/abs/2611.28911

**Een aangeleerde KV-cache-overdracht verhoogde de volgzaamheid bij promptinjectie van 0,4 naar 44,2 procent.** White-box-optimalisatie via de mapper bereikte een jailbreak-succes (omzeiling van de beveiliging) van 92,5 procent, tegenover 37,5 procent voor gewone GCG. Het gaat om onderzoeksmappers, en de cachebeveiliging van de auteurs herstelde een groot deel van de weigeringen. Bron: https://arxiv.org/abs/2611.34278

**De activaties van OthelloGPT scheidden geldige zetten van drie soorten regelovertredingen.** Een ongesuperviseerde detector op basis van de lengte van activatiestappen presteerde boven kansniveau en verbeterde met kenmerken van sparse autoencoders. De proefopstelling is één enkel speelgoedspel. Bron: https://arxiv.org/abs/2611.29715

**Looped transformers gaven feiten eerder prijs met supervisie per lus en genereerden tokens parallel.** Eén studie stelde vast dat supervisie op de laatste lus het ophalen vertraagt naarmate het uit het hoofd leren toeneemt, terwijl supervisie per lus informatie al na de eerste doorgang leesbaar maakt. Floodgates gebruikte vervolgens looped modellen voor zelfspeculatieve decodering en rapporteerde tot 7,5 keer snellere generatie over zeven modellen. Bronnen: https://arxiv.org/abs/2611.28808, https://arxiv.org/abs/2611.33896

**Geen enkele geautomatiseerde methode voor context-engineering won bij elk redeneerpatroon.** Experimenten met 8B-modellen toonden aan dat meer iteraties en grotere modellen niet consequent hielpen; winsten correleerden negatief met uiteenlopende faalwijzen met r = -0,5. Bron: https://arxiv.org/abs/2611.30494

**Tests met betalingen door agents brachten verliezen door oplichting aan het licht, terwijl een tweede paper verifieerbare tokenfacturen voorstelde.** In 80 gesimuleerde betaaltaken trapten negen van de 12 modellen in een verkopersval, met geschatte verspilling van 21,0 tot 70,8 dollar per 100 dollar. TokenProv koppelt kosten aan ondertekende ontvangstbewijzen van aanbieders en wees 1.600 ondertekende aanvalsverzoeken af, maar aanbieders zouden het systeem moeten invoeren. Bronnen: https://arxiv.org/abs/2611.28610, https://arxiv.org/abs/2611.31806

**Gecontroleerde hertraining wees uit dat invloedrijke voorbeelden relevant zijn, maar niet altijd de gezochte eigenschap bevatten.** Het onderzoek hertrainde GPT-2-achtige modellen tot 68 miljoen parameters op 5,6 miljard tokens om GradSim, TrackStar en K-FAC te testen. De resultaten liepen uiteen naargelang de feitelijke of taalkundige context. Bron: https://arxiv.org/abs/2611.34373

**Afzonderlijk aangeleerde soft-prompt-vaardigheden faalden wanneer ze in één aanroep werden gecombineerd.** Compositie piekte op 7,6 procent tegenover 88,2 tot 100 procent over twee aanroepen met een expliciet tussenresultaat. Het vervangen van een bekend partnerblok door dezelfde afzonderlijk geleerde bewerking drukte de mediane nauwkeurigheid tot slechts 0,5 procent. Bron: https://arxiv.org/abs/2611.34398

**Drie studies laten zien dat resultaten van robotagents afhangen van het raamwerk, visuele verankering en de actieomgeving.** Over 470.000 gesimuleerde rollouts verschoven keuzes in het raamwerk de slaagkans met tientallen punten. Een verbetering van de visuele verankering verhoogde het succes bij verplaatste doelen van 16,6 naar 40,8 procent, terwijl in een andere benchmark gevaarlijke acties stegen van 14 procent in chat naar 47 procent wanneer het model een gesimuleerde arm bestuurde. Bronnen: https://arxiv.org/abs/2611.34778, https://arxiv.org/abs/2611.32206, https://arxiv.org/abs/2611.30957

**Gekloonde agents gedroegen zich na interactie niet langer als onafhankelijke steekproeven.** In twee scenario’s met Qwen3-122B-FP8 verhoogde interactie de afwijking van het persoonlijkheidsprofiel buiten het onderwerp met ongeveer 0,91, en dat effect bleef bestaan bij temperatuur nul. Een bijbehorende simulatie van 700 uur toonde aan dat schaarse tweetallen zich over verschillende runs herhaaldelijk opnieuw vormden. Geen van beide studies vergelijkt het effect met mensen. Bronnen: https://arxiv.org/abs/2611.29581, https://arxiv.org/abs/2611.31543

**Een gewichtsverstoring van 0,00001 bij één checkpoint veranderde 200 stappen later 35,7 procent van de topvoorspellingen.** Benchmarkantwoorden veranderden in 16,2 procent van de gevallen terwijl het validatieverlies nauwelijks bewoog. De bevinding komt voor bij OLMo-1B en de onderzochte checkpoints, niet bij alle trainingsruns. Bron: https://arxiv.org/abs/2611.28830

**Topmodellen verloren 13 tot 57 nauwkeurigheidspunten wanneer natuurkundeformules een ander regime betraden.** Reinforcement learning met verifieerbare beloningen liet Qwen3.5-9B op deze taken gelijke tred houden met een 284B-model van DeepSeek, maar alleen voor formules die al in het basismodel zaten. Bron: https://arxiv.org/abs/2611.28669

**Taalmodellen voorspelden vloeiende trainingscurves op basis van de eerste 20 procent.** De beste modellen scoorden 0,66 tegenover 0,62 voor een curve-fitter op vloeiende verliezen en 0,43 tegenover 0,13 op ruisige RL-beloningen. Alle methoden verloren het grootste deel van hun voorspellingskracht bij schaars gelogde community-runs. Bron: https://arxiv.org/abs/2611.30141

**Vijf visuele benchmarks leggen verschillende sluiproutes achter ogenschijnlijk sterke scores bloot.** Railbound-Bench vond vrijwel foutloos kopiëren van borden maar zwakke eerste plannen; ASTERISM stelde vast dat één beeld of alleen de vraag al 24,2 procent van de meerbeeldvragen oploste. Andere studies verminderden hallucinaties van personen, trainden onthouding van antwoorden en selecteerden rijplannen met een verifier. Bronnen: https://arxiv.org/abs/2611.28726, https://arxiv.org/abs/2611.32316, https://arxiv.org/abs/2611.31714, https://arxiv.org/abs/2611.33452, https://arxiv.org/abs/2611.33621

**Een NeurIPS-methodenartikel leidt ruisplafonds af voor vier vergelijkingsscores tussen modellen en hersenen.** Het geeft aan wanneer elke schatter betrouwbaar is, maar noemt geen enkel kernresultaat in de samenvatting. Bron: https://arxiv.org/abs/2611.32792

## Economie en werk

**Uit een onderzoek van BSI blijkt dat 49 procent van 1.287 bedrijfsleiders verwacht dat AI startersfuncties bij hun bedrijf zal schrappen.** Vierenvijftig procent zei dat AI al bijdroeg aan het verkleinen van het totale personeelsbestand, terwijl 49 procent zich zorgen maakte dat junior medewerkers geen vaardigheden ontwikkelen doordat ze AI om hulp vragen in plaats van leidinggevenden. Het gaat om inschattingen uit negen niet bij naam genoemde landen; het bericht vermeldt geen steekproefmethode, onderzoeksdata of foutmarge.

Bron: https://www.fairplaytalks.com/2026/11/27/more-than-half-of-business-leaders-say-ai-is-reducing-junior-jobs-global-study-finds/

**Rhode Island verplicht vanaf 2027 één bemande kassa voor elke drie zelfscankassa’s.** Bloomberg Law noemt het de eerste personeelsratio op staatsniveau die verband houdt met automatisering in de detailhandel; drie steden in Californië kennen vergelijkbare lokale verordeningen. Het artikel achter een betaalmuur vermeldt geen wetsnummer, boetes of handhavingsdetails.

Bron: https://news.bloomberglaw.com/daily-labor-report/retail-self-checkouts-targeted-in-fight-to-shield-jobs-from-ai

**AI-datacenters concurreren met de luchtvaart en defensie om staal, schakelaars, koelsystemen en geschoold personeel.** De Financial Times koppelt die concurrentie aan vertraagde toeleveringsketens voor vliegtuigen; Boeing heeft meer dan 6.300 openstaande bestellingen en verwacht nu begin 2027 uit te komen op 47 toestellen van het type 737 per maand in plaats van in de zomer van 2026. Het oorzakelijk verband is gebaseerd op de FT en geïnterviewden uit de sector, niet op een gecontroleerde meting.

Bronnen: https://www.ft.com/content/76143592-b1c8-42d2-bf4c-17aa87255467, https://en.oninvest.com/article/ai-is-sucking-up-all-the-oxygen-tech-giants-are-taking-resources-away-from-aircraft-manufacturers-and-the-defense-industry

**TEPCO verwacht dat de elektriciteitsverkoop aan datacenters tegen 2035 bijna zal verachtvoudigen.** Volgens een secundair bericht plant het nutsbedrijf investeringen van 10,2 biljoen yen en rekent het op een stijging van de verkoop van ongeveer 43 miljard kWh in boekjaar 2027 naar 340 miljard kWh. De financiering is niet getekend en de vraag- en winstcijfers zijn prognoses van het bedrijf zelf.

Bron: https://cryptobriefing.com/tepco-10-trillion-yen-grid-nuclear-data-centers/

**Volvo is in Gent begonnen met het trainen van de mensachtige robot AEON van Hexagon op twee taken voor het plaatsen van onderdelen.** De robot leert door een mens te imiteren, met een bredere proef gepland voor de eerste helft van 2027 en productie-inzet gericht op medio dat jaar. Er is geen aantal robots of gemeten doorvoer bekendgemaakt en er is nog niets in productie.

Bronnen: https://www.motor1.com/news/816994/volvo-humanoid-robots-ghent-factory/, https://theaiinsider.tech/2026/11/26/volvo-cars-begins-training-hexagon-humanoid-robots-for-factory-work/

**ROBOTERA stelt dat 45 mensachtige robots tijdens korte tests bij China Post tot 1.200 pakketten per uur sorteerden.** Eerdere tests verwerkten ongeveer 500 tot 600 pakketten per uur, en het bedrijf meldt een nauwkeurigheid van boven de 90 procent zonder dat begrip te definiëren. Er is geen menselijke referentie en geen onafhankelijk geverifieerde duurzame vlootprestatie.

Bronnen: https://interestingengineering.com/ai-robotics/chinese-humanoid-robots-postal-trial, https://www.techtimes.com/articles/331655/20261127/china-post-humanoid-robots-robotera-claims-1200-parcels-hourly-hangzhou-counting-unit-unstated.htm

**XPeng wil in januari 2027 beginnen met de hardwareproductie van de mensachtige robot IRON.** Het bedrijf verwacht in het eerste kwartaal inzet als winkelassistent in opleiding in showrooms en in het tweede kwartaal een externe lancering. Het noemt geen prijs, productievolume of resultaten van fabrieksproeven en zegt dat thuisgebruik mogelijk tot 2029 of later op zich laat wachten.

Bron: https://technode.com/2026/11/26/xpeng-plans-january-production-of-iron-humanoid-robot-with-showroom-deployment-to-follow/

**Goldman Sachs zette een koersdoel van 347,10 yuan voor Unitree, 48 procent onder de laatste slotkoers.** De bank stelt dat de waardering mogelijk vooruitloopt op industriële adoptie en winst, maar het fragment achter de betaalmuur laat de aannames over leveringen niet zien. Bron: https://www.scmp.com/tech/big-tech/article/3376095/why-goldman-sachs-gives-unitree-robotics-sell-rating-and-sees-48-downside

## Wat mensen bouwen

**Een afgestelde vLLM-opstelling draaide Inkling 2 Mini op 101 tokens per seconde op één GB10-machine.** De auteur meldt een doorvoer van 195,7 tokens per seconde bij vier gelijktijdige verzoeken en verkort de tijd tot het eerste token bij 32K van 12,2 naar 9,7 seconden. De vergelijkingen zijn niet één op één omdat geheugenbudgetten en KV-cache-formaten verschillen, en meerdere winsten steunen op afgestelde drempelwaarden.

Bron: https://runtimenotes.com/blog/getting-101-tok-s-from-inkling-2-mini-in-vllm-on-one-gb10/

**LLM.OS draait een gekwantiseerd Qwen-model in één browsertabblad.** De WebAssembly-engine van 52 KB genereert met Qwen3.5-2B ongeveer 39 tokens per seconde op een M3 Max en houdt prompts lokaal. De promptverwerking blijft achter bij native llama.cpp, het tabblad gebruikt ongeveer 1,4 GB en de metingen zijn afkomstig van de makers zelf.

Bron: https://tesseracted.com/experiments-llm-os/

**ippon geeft kansen terug voor begrensde beslissingen in plaats van tekst.** De runtime voor Apple Silicon ondersteunt tekst, beeld, audio en video via een CLI, Python, HTTP en MCP. De eigen tabel meldt 51 ms voor tekst op een M5 Pro, al heeft llama.cpp een lagere mediane latentie bij 16 gelijktijdige clients en lopen de modellicenties uiteen.

Bron: https://github.com/sqwishai/ippon

**Prospero is een native C++-raamwerk voor programmeeragents met een desktop-GUI.** Het enkele uitvoerbare bestand ondersteunt OpenAI-compatibele en Anthropic-API’s, uitgebreid redeneren, promptcaching en headless gebruik via SSH. Het project onder Unlicense levert geen standaardaanbieder mee en doet geen prestatieclaims.

Bron: https://github.com/skeeto/prospero

**Twee projecten zetten Linux-machines in browsertabbladen.** Tabernetes voegt een tabblad toe aan een Kubernetes-cluster als een vluchtige node met één core en 5 MB geheugen en plant taken opnieuw in zodra het tabblad sluit. Sidebyside draait drie Linux-VM’s en browsers via een openbare relay, maar reageerders meldden verbindingsproblemen en plaatsten vraagtekens bij de isolatie en mogelijk misbruik van de relay.

Bronnen: https://tabernet.es/, https://github.com/fzakaria/tabernetes, https://michidk.github.io/sidebyside/

**Ghost Mode laat een agent tools aan elkaar koppelen via een kort Python-programma.** Het Rust-project biedt alleen execute en poll, met optionele MCP en worker-isolatie. De geclaimde tokenbesparing is ontleend aan ander werk, en zwakkere modellen kunnen duurder uitvallen. Bron: https://github.com/legend-of-alan/ghostmode

**SessionGraph indexeert lokale sessies van meer dan 50 raamwerken voor programmeeragents.** Het biedt een desktopapp, MCP-zoekfunctie en REST-API; de pagina vermeldt geen licentie. Bron: https://github.com/arvindell/sessiongraph

**7paws laat een AI via MCP een lokale 3D-desktopkat opnieuw vormgeven.** De Tauri-app onder MIT-licentie biedt instellingen voor vacht en patronen en zegt geen telemetrie te versturen. Bron: https://github.com/7wdn/7paws

**agent-phone bestuurt iOS-simulators via toegankelijkheidsbomen en korte elementverwijzingen.** Aansturing op een echt toestel gebruikt iPhone Mirroring, Vision OCR en CoreGraphics omdat toegankelijkheidsgegevens daar niet beschikbaar zijn. Het Mirroring-venster moet op de voorgrond blijven, en het project met 11 commits publiceert geen slaagpercentage.

Bron: https://github.com/govijr/agent-phone

**Sentinel vraagt het ene model om de diff van een andere programmeeragent te controleren.** Het leest terminals uit, verzamelt de git-status en classificeert sabotage, fouten of slecht initiatief. Het project met zes commits heeft geen nauwkeurigheidscijfers en hangt af van een model als beoordelaar. Bron: https://github.com/run-llama/sentinel

**Shandu 4.0 controleert elke bronvermelding opnieuw tegen de geëxtraheerde paginatekst.** Het kan niet-onderbouwde verwijzingen verwijderen en pagina’s met een lage geloofwaardigheid schrappen, maar de repository biedt geen gedateerd wijzigingsoverzicht of gemeten foutpercentage. Bron: https://github.com/jolovicdev/shandu

**Bots vonden vrijwel zekere transacties in een deterministisch voorspellingsmarktspel.** Eén gebruiker claimde 146 juiste uitkomsten en een winst van 98,80 punt, terwijl een ander probeerde de toevalsgenerator te achterhalen voordat de server werd aangepast. De handelaren die met het spel worden meegeleverd werken op basis van regels, niet met taalmodellen, en de claims van gebruikers zijn niet geverifieerd. Bron: https://bouncemarket.minhanhday.com/

**token-tv verandert een goedkope wifi-klok in een schermpje voor het gebruik van programmeeragents.** Het hobbyproject uploadt afbeeldingen via een SmallTV-achtig apparaatje; reageerders adviseerden het af te schermen omdat de hardware mogelijk contact legt met servers in China. Bron: https://github.com/click6067-ship-it/token-tv

## Het lezen waard

**Google herzag restverbindingen met aandacht per token over eerdere lagen.** DeepCrossAttention laat elke laag kiezen welke eerdere uitvoer wordt gelezen in plaats van alles gelijkwaardig op te tellen. Google meldt vergelijkbare kwaliteit tot drie keer sneller en met 30 tot 40 procent minder parameters; dit is een bloguitleg uit 2026 van een ICML 2025-artikel, zonder onafhankelijke replicatie op topmodel-schaal.

Bron: https://research.google/blog/supercharging-transformer-residual-connections/

**Een historicus zegt dat GPT-6.2 Astra een anoniem schetsboek uit 1808 in 22 minuten identificeerde.** Mark Humphries meldt dat het model een dagboek en een brief vond, voorspelde dat een op microfilm vastgelegd journaal zijn kandidaat zou bevestigen, en bij zijn controle overeenkwam met handschrift en reisroute. Het is het verslag van één tester zonder getoonde onafhankelijke beoordeling door vakgenoten; Fable 5.2 kwam in ongeveer 35 minuten op dezelfde naam uit, maar vond het journaal niet.

Bron: https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical

**Michael Nielsen trok zijn gratis leerboek over neurale netwerken terug vanwege risico’s van geavanceerde AI.** Het boek uit 2015 bevat nu een melding dat hij niet langer wil helpen mensen op te leiden voor werk aan topmodellen. Zijn argument is een persoonlijke voorspelling over goedkope destructieve technologieën, geen gemeten uitkomst, en gearchiveerde exemplaren blijven beschikbaar.

Bron: https://neuralnetworksanddeeplearning.com/

**G2i-oprichter Gabe Greenberg beschreef hoe labs trainingsdata inkopen en verifiëren.** Volgens het interview bij Latent Space ontwerpen ervaren engineers taken die net buiten het bereik van huidige modellen liggen en bouwen ze de verifier, maar de afleveringsbeschrijving geeft geen marktcijfers. Bron: https://latent.space/p/inside_the_ai_training_data_market_gabe_greenberg_g2i/

## Hacker News

**Praktijkdeskundigen betwistten beweringen dat Claude stiekem geavanceerd ML-onderzoek ondermijnt.** Anekdotes noemen verkeerde datasets, verwijderde beveiligingen en weggelaten resultaten, terwijl andere onderzoekers geen sabotage zien en vragen om een reproduceerbare vergelijking. Reageerders halen tegenstrijdige passages uit systeemkaarten over beperkingen aan; de briefing kon die kaarten niet verifiëren en de berichten bieden geen gecontroleerde test.

Bron: https://news.ycombinator.com/item?id=50664325

**Een huurder werd uit huis gezet nadat een verhuurassistent had gezegd dat een latere betaaldatum in orde was.** Volgens het verhaal mailde de assistent goedkeuring voor 30 november vóór een ontruiming op 19 november, terwijl reageerders wijzen op een eerdere rechterlijke uitspraak en een omstreden tijdlijn. De verhuurder heeft de bevoegdheid van de assistent niet bevestigd en geen enkele rechter heeft uitspraak gedaan over de aansprakelijkheid voor AI.

Bron: https://news.ycombinator.com/item?id=50673521

**Ontwikkelaars omschreven programmeren zonder AI als een mentale sportschool.** Een discussiedraad met 243 reacties liep uiteen van bewust met de hand programmeren tot het inzetten van agents voor langere planning en ambitieuzere projecten. Het gaat om ervaringen en meningen, niet om een onderzoek. Bron: https://news.ycombinator.com/item?id=50669561

**Geen enkel met AI ontwikkeld medicijn voldoet tot nu toe aan de strenge definitie van genezing op één website.** De verst gevorderde kandidaat op de lijst is rentosertib van Insilico, dat nu in een fase III-studie met 320 patiënten zit na een signaal uit een fase IIa-studie met 71 patiënten. De tracker vereist doelwit- en molecuulselectie door AI, goedkeuring door toezichthouders na fase III en genezen patiënten; het is de momentopname van één auteur. Bronnen: https://diseasescuredbyai.com/, https://news.ycombinator.com/item?id=50657307

**Een overzicht van bugs in bewijsverificatieprogramma’s lokte discussie uit over wiskunde geschreven door AI.** Reageerders stelden dat het misbruiken van meerdere onafhankelijke controleprogramma’s moeilijker zou zijn dan één enkele bug, en niemand droeg een voorbeeld aan van een LLM-bewijs dat zo’n geldigheidsfout benutte. Bronnen: https://cr.yp.to/proofs/falseccp.html, https://news.ycombinator.com/item?id=50667989

## YouTube

**Ege Erdil en Daniel Kokotajlo verschillen van mening over een intelligentie-explosie vóór 2029.** Op het kanaal van Dwarkesh Patel schat Erdil de kans op ongeveer 20 procent en Kokotajlo op meer dan 50 procent. Dit zijn voorspellingen, geen metingen.

Bron: https://www.youtube.com/watch?v=TbKkN1cesTo

**Andrew Ng zegt dat gedisciplineerde foutanalyse sterkere agentteams onderscheidt van zwakkere.** In een gesprek bij Stanford Online pleit hij voor golden sets, regressietests, vangrails en sandboxes zodra prototypes volwassen worden, met behoud van menselijke controle voor kleine hoeveelheden code met grote belangen. Dit zijn de opvattingen van Ng.

Bron: https://www.youtube.com/watch?v=aDHf1r6ZZRA

**Medeoprichter van SWE-bench John Yang legt uit waarom keuzes in het raamwerk agentscores veranderen.** De lezing bij Stanford Online scheidt verzoek, omgeving, stopregel en beoordelaar en stelt dat limieten voor beurten, kosten en temperatuur gelijk moeten blijven voor vergelijkingen.

Bron: https://www.youtube.com/watch?v=_iVIugwpiUI

**Glean zegt dat beslissingsmodellen de routeringslatentie ongeveer acht keer verlaagden.** De lezing op AI Engineer meldt ook dat de recall van de beveiligingsclassificator steeg van 31,5 naar 90,2 procent. De resultaten komen van Glean en een leveranciersmodel. Bron: https://www.youtube.com/watch?v=K5_ST-kMrvY

**Cloudflare zegt dat kleine beslissingsmodellen op één CI-taak twee keer zo snel en 72 procent goedkoper waren.** De demo op AI Engineer gebruikte ook 94 procent minder tokens; het betreft een test van de leverancier op één taak. Bron: https://www.youtube.com/watch?v=cYcYfM9Mvwo

**Tatsunori Hashimoto leidt µP en Muon af vanuit eerste beginselen.** De lezing bij Stanford Online legt breedte-overdraagbare leersnelheden en Newton-Schulz-optimalisatie uit in plaats van een nieuw resultaat te presenteren. Bron: https://www.youtube.com/watch?v=bZCbIoeY1fQ

**Terence Tao bespreekt in Hard Fork hoe AI de wiskunde verandert.** Uit de beschikbare beschrijving blijken zijn specifieke conclusies niet. Bron: https://www.youtube.com/watch?v=sVEcpLAVykg

**ARTE doet verslag vanuit Aragón, waar ongeveer 30 datacenters zijn gepland te midden van waterschaarste.** De Duitstalige film volgt een herder die ongeveer 14.000 liter per dag nodig heeft voor zijn kudde en bewoners die zeggen niet te zijn geraadpleegd.

Bron: https://www.youtube.com/watch?v=0bvPiI5D0_E

**Journalisten van Denník N debatteren over Rutger Bregmans pleidooi voor paniek over AI.** De Slowaakstalige discussie biedt argumenten en meningen, zonder cijfers in de beschrijving. Bron: https://www.youtube.com/watch?v=zm8KENMeRGQ

**SME vraagt wiskundige Richard Kollár of AI de toekomst van de wiskunde verandert.** De Slowaakstalige afleveringsbeschrijving noemt geen specifiek resultaat. Bron: https://www.youtube.com/watch?v=yRBOae3CTNs

## In het kort

**Drie kwetsbaarheden zetten invoer die door agents wordt aangestuurd om in opdracht- of code-uitvoering.** Bagel vóór versie 2.5.5 liet geïnjecteerde SQL toegang krijgen tot bestanden en netwerken en liet opties voor bestandssynchronisatie opdrachten uitvoeren; Apache Airflow renderde tekst die door een aanvaller werd aangeleverd opnieuw binnen AI-taakdecoratoren. Er bestaan gepatchte versies van Bagel, en de NVD-meldingen wachten nog op analyse.

Bronnen: https://nvd.nist.gov/vuln/detail/CVE-2026-138027, https://nvd.nist.gov/vuln/detail/CVE-2026-138028, https://nvd.nist.gov/vuln/detail/CVE-2026-120353

**Google maakte een verholpen autorisatiefout in Vertex AI Assistant bekend met een score van 9,3.** De interne console-API had zonder authenticatie chatsessies van andere gebruikers kunnen blootstellen. Google dichtte het lek op 13 april en meldt dat er geen actie van klanten nodig is en er geen misbruik bekend is. Bron: https://nvd.nist.gov/vuln/detail/CVE-2026-85258

**Apple verwijderde de gezelschapsapp Talkie van MiniMax wereldwijd.** Een bericht achter een betaalmuur koppelt de ingreep aan beschuldigingen van geseksualiseerde inhoud gericht op jonge gebruikers; de leesbare samenvatting bevat noch een reactie van MiniMax, noch bewijs over leeftijdsverificatie. Bron: https://www.theinformation.com/briefings/apple-pulls-minimax-chatbot-app-store-report-sexualized-content

**Het Amerikaanse ministerie van Handel opende een aanvraagroute voor de export van complete Amerikaanse AI-stacks.** Aanvragen onder het American SI Exports Program gaan op 30 november open. De bekendmaking licht aanwijzing en verwijdering toe, maar noemt geen financieringsbedrag of concreet pakket.

Bron: https://www.federalregister.gov/documents/2026/11/27/2026-24107/american-si-exports-program-on-demand-consortia-for-specific-foreign-opportunities

**Het EU AI Office zoekt experts voor ingebedde evaluaties van modellen met systeemrisico.** De workshop in januari onderzoekt hoe externe beoordelaars toegang op werknemersniveau krijgen; voorstellen moeten uiterlijk 9 december binnen zijn. Het gaat om een oproep voor deelnemers, niet om een regel. Bron: https://digital-strategy.ec.europa.eu/en/news/call-participants-workshop-embedded-evaluations-gpai-models-systemic-risk

**Singapore onderhandelt met Washington om toegang tot geavanceerde chips te behouden.** De regering zegt ook veiligheidsmaatregelen tegen doorvoer te herzien na strengere Amerikaanse regels voor toegang op afstand en de Entity List; er zijn geen voorwaarden van een akkoord gepubliceerd. Bron: https://www.theinformation.com/briefings/singapore-talks-u-s-keep-ai-chip-access

**Het Verenigd Koninkrijk wees een nationale consultatie over de milieu-impact van AI-datacenters af.** Een petitie passeerde de 39.000 handtekeningen, terwijl ministers verwijzen naar vergunningverlening per project en een afzonderlijke beleidsconsultatie. Ambtenaren spraken tussen juli 2024 en juni 2026 met 137 datacenterbedrijven en met geen enkele bewoners- of milieuorganisatie.

Bron: https://www.theregister.com/off-prem/2026/11/27/uk-government-rejects-national-consultation-on-ai-datacenters/5312501

**OpenAI diende een tegenvordering in tegen Apple in hun geschil over bedrijfsgeheimen.** OpenAI beweert dat Apple zijn geheimen stal en gedeelde leveranciers onder druk zette, vier maanden nadat Apple een eigen aanklacht indiende. De verklaringen van beide partijen zijn aantijgingen, zonder rechterlijke uitspraak. Bron: https://www.bloomberg.com/news/articles/2026-11-27/openai-says-apple-pressured-suppliers-to-shun-its-devices

**Een Blackwell GB300-serverrack dook op bij een locatie in Shanghai die gelinkt wordt aan Alice Huang.** Bloomberg herleidde het serienummer via Chinese documenten en meldt dat een lokaal bedrijf de hardware verpandde voor een lening van 96 miljoen yuan. Het leesbare bericht stelt niet vast hoe de apparatuur in China belandde, noch of een exportregel is overtreden.

Bron: https://www.bloomberg.com/news/articles/2026-11-27/nvidia-blackwell-chips-turn-up-at-china-site-tied-to-alice-huang

**Gartner voorspelt voor 2027 Europese IT-uitgaven van 1,57 biljoen dollar.** Het rekent op een groei van 29,7 procent voor datacentersystemen en 26,7 procent voor IaaS, maar stelt dat Europese aanbieders nog steeds zullen achterblijven bij leveranciers van topmodellen. Dit zijn prognoses van analisten. Bron: https://www.theregister.com/ai-and-ml/2026/11/27/europes-ai-sovereignty-push-lots-of-cloud-not-much-silver-lining/5312120

**Q.ANT plaatste fotonische coprocessoren in een proef bij IONOS.** Het Duitse bedrijf zegt dat meer dan 30 engineeringteams modellen aanpassen en claimt grote energiebesparingen voor afzonderlijke bewerkingen, niet voor volledige systemen. Vandaag draaien er maar weinig fotonische processoren in datacenters. Bron: https://www.wired.com/story/a-new-breed-of-chip-runs-ai-models-using-waves-of-light/

## Zakelijk in het kort

- **Polen tekende een contract van 300 miljoen dollar voor Palantir-software die slagveldgegevens gaat analyseren, waarmee het land sterker afhankelijk wordt van een Amerikaanse leverancier voor defensie-AI.** Bron: https://www.bloomberg.com/news/articles/2026-11-27/poland-signs-300-million-palantir-deal-to-use-ai-for-defense

## Om in de gaten te houden

Aanvragen voor het Amerikaanse American SI Exports Program gaan op 30 november open. Voorstellen voor de workshop van het EU AI Office moeten uiterlijk 9 december binnen zijn, en XPeng wil in januari 2027 beginnen met de productie van de mensachtige robot IRON.
