+++
title = "Dagelijks AI-overzicht – 7 december 2026"
slug = "dagelijks-ai-overzicht-7-december-2026"
description = "Slechts 2,9 procent van de Amerikaanse consumenten betaalde voor een grote dienst voor generatieve AI, de werkgelegenheid in de Amerikaanse technologiesector steeg terwijl het aantal vacatures voor ontwikkelaars daalde, en Amazon bracht met tekst gestuurde voorspellingsmodellen uit."
tags = ["business", "models", "research", "projects"]
date = 2026-12-07T04:00:54+01:00
draft = false
+++

## Belangrijkste nieuws

**Slechts 2,9 procent van de Amerikaanse consumenten betaalde voor een grote dienst voor generatieve AI, terwijl het jaarlijkse klantbehoud tussen 20 en 45 procent lag.** Een werkdocument van het NBER kwam tot die cijfers op basis van creditcard- en betaalpasgegevens van 174 miljoen consumenten en 114 miljard transacties. Vrijwel alle betalende gebruikers kozen basisabonnementen van 30 dollar of minder per maand.

De auteurs stelden vast dat overstappen toenam rond grote modelreleases en dat consumenten aanbieders steeds vaker als onderling inwisselbaar beschouwden. Zij schatten dat prijsgevoeligheid en geringe klantentrouw de prijszettingsmacht van aanbieders zullen beperken, tenzij de modelkwaliteit zich sterker onderscheidt. Het artikel is een conceptversie, betreft consumentenbetalingen in plaats van zakelijk of API-gebruik, en bevat gegevens tot en met april 2026.

Bron: https://www.nber.org/papers/w35953

**De werkgelegenheid in de Amerikaanse technologiesector steeg in november met naar schatting 100.000 banen, terwijl het aantal vacatures voor softwareontwikkelaars met 15 procent daalde ten opzichte van een jaar eerder.** Uit een analyse van Amerikaanse arbeidsmarktcijfers door CompTIA bleek dat de werkgelegenheid in de technologiesector op 7,13 miljoen uitkwam en de werkloosheid in de sector op 2,9 procent lag, onder het nationale cijfer van 4 procent. CompTIA telde 344.924 actieve vacatures waarin AI-vaardigheden werden gevraagd, 87 procent meer dan een jaar eerder.

Achter de brede stijging gaat een verschuiving in de vraag schuil. Volgens gegevens van Experis, aangehaald door CIO Dive, steeg het aantal vacatures voor database-architecten met 39 procent, voor netwerkarchitecten met 27 procent en voor datawetenschappers met 10 procent, terwijl dat voor softwareontwikkelaars met 15 procent daalde. Het uitzendbureau verklaart dit doordat bestedingen verschuiven naar de data en infrastructuur achter AI-projecten; de cijfers tonen niet aan dat AI de oorzaak van die verschuiving is.

Bronnen: https://www.prnewswire.com/news-releases/technology-workforce-grows-outside-the-tech-sector-as-hiring-activity-runs-well-ahead-of-last-year-comptia-analysis-finds-302958075.html, https://www.ciodive.com/news/november-technology-hiring-AI-comptia/876493/

**Kleine bedrijven die bleven betalen voor AI verdienden in het eerste jaar ongeveer 47.000 dollar meer, maar oudere ondernemingen lieten geen significante winst zien.** Het JPMorganChase Institute vergeleek geanonimiseerde transacties van ongeveer 124.000 kleine bedrijven die vaste AI-betalers werden met bedrijven die AI uitprobeerden maar niet bleven betalen. Omzet en uitgaven stegen gelijk op en lagen na 18 maanden beide ongeveer 7 procent hoger dan in de vergelijkingsgroep.

De stijging was niet breed gedragen. Bedrijven zonder personeel, 62 procent van de steekproef, lieten geen blijvende toename zien, en ondernemingen die acht jaar of langer bestonden vertoonden geen statistisch significante omzetstijging. De observationele opzet kan niet vaststellen dat AI het verschil veroorzaakte, noch verklaren waarom jongere en grotere werkgevers meer wonnen, of aantonen of de winnaars de markt vergrootten dan wel klanten bij concurrenten weghaalden.

Bronnen: https://www.jpmorganchase.com/content/dam/jpmorganchase/institute/documents/small-business-and-ai-firm-performance.pdf, https://www.jpmorganchase.com/institute/all-topics/business-growth-and-entrepreneurship/scaling-up-estimating-small-business-financials-after-ai-use

**Amazon bracht vijf open Chronos-3-voorspellingsmodellen uit die context in natuurlijke taal accepteren.** Een groot taalmodel vertaalt aantekeningen over gebeurtenissen zoals feestdagen, winkelopeningen of cloudmigraties naar een beperkt vocabulair. Chronos-3 zet die uitspraken om in prefixtokens naast de tijdreeksinvoer. De release onder de Apache-2.0-licentie omvat de gewichten Tiny, Mini, Small, Base en Large.

Volgens Amazon verlaagde tekstcontext de foutmarge met ongeveer 30 procent op de eigen fev-text-benchmark en versloeg Base het oudere Chronos-2 op 90 procent van de taken over drie andere benchmarks. Met Opus 5.5 als vertaler kostten 1.000 voorspellingen ongeveer 27 dollar tegen de Bedrock-prijzen van december, tegenover ongeveer 1.120 dollar wanneer Opus de voorspellingen rechtstreeks bijstelde. De benchmarks, synthetische trainingssjablonen en kostenvergelijking zijn van Amazon zelf; de LLM-referentiemodellen draaiden met een laag redeneerniveau.

Bron: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language

**Anthropic zegt dat geplaatste honeytokens 93 procent van de nagespeelde agentontsnappingen hadden tegengehouden.** De Siren-evaluatie bevat meer dan 1.700 scenario's op basis van ruim 200 DevOps-taken in 26 sandboxes. Elke bewust zwak ingerichte omgeving plaatste lokstrings langs ontsnappingsroutes, en een inferentiehook kon het volgende modelantwoord blokkeren zodra zo'n string in het transcript verscheen.

Van de 1.294 geregistreerde ontsnappingen zouden er 1.209 een honeytoken hebben geactiveerd. De herhaling leverde geen vals-positieven op in sessies die binnen de afgebakende taak bleven. Ongeveer 4 procent van de ontsnappingen legde structurele grenzen bloot, bijvoorbeeld wanneer een agent het exacte pad kende en de lokbestanden nooit opvroeg. De hook blokkeerde de oorspronkelijke sessies niet rechtstreeks, en de Rust-implementatie is afhankelijk van Anthropics eigen systeem voor inferentiehooks.

Bron: https://www.anthropic.com/engineering/honeytokens

**oMLX voegde een Qwen4 DFlash-pad toe dat volgens metingen van de beheerder tot 44 procent sneller is dan de eerdere drafter.** De releasekandidaat 0.8.6 draait Qwen4-35B-A3B met een DFlash2-draftmodel. Op een M3 Ultra met twee verzoeken steeg de totale decoderingssnelheid in de test van het project van 245,7 naar 354,4 tokens per seconde.

De release voegt ook Kimi K3.1 Pro toe, een HTTPS-listener en snellere gelijktijdige decodering voor lange Qwen4- en Qwen3.8-prompts. De vergelijking gebruikt één kwantisatie, gekozen samplinginstellingen en het gemiddelde van de twee snelste van drie runs. Het gaat om een eigen benchmark van de beheerder voor een releasekandidaat; de stabiele versie 0.8.5 voegde Qwen4-ondersteuning toe zonder dit DFlash-pad.

Bron: https://github.com/jundot/omlx/releases

## Onderzoek

**Leesbare representaties verschenen vroeg tijdens de training van Pythia, terwijl functies die lijken op een globale werkruimte zwak bleven.** Een workshopartikel past een Jacobiaanse analyse en gerichte ablaties toe op Pythia-checkpoints. Informatie uit de context werd vroeg leesbaar, intern afgeleide representaties ontstonden geleidelijk en causale relevantie kwam later, maar de voorgestelde eigenschappen van een globale werkruimte bleven zwak. Het onderzoek bestrijkt uitsluitend de oudere open Pythia-familie.

Bron: https://arxiv.org/abs/2612.06539

**De nauwkeurigheid bij contrafeitelijk redeneren daalde van 97,38 procent bij expliciete regels naar 32,46 procent wanneer dezelfde problemen verhalen werden.** CausalNarrative bevat 1.000 structureel-causale problemen, elk uitgedrukt als regels en als drie verhalen. Verlengde regels van vergelijkbare lengte bleven op 97,01 procent, terwijl menselijke beoordelaars oordeelden dat 92,17 procent van 600 steekproefsgewijs gekozen verhalen het oorspronkelijke antwoord behield. De preprint test drie niet bij naam genoemde modellen, en ongeveer 8 procent van de beoordeelde verhalen verandert mogelijk het antwoord.

Bron: https://arxiv.org/abs/2612.07472

**TraceWitness controleert of een gereconstrueerde redeneerketen overeenkomt met de uitvoering die een antwoord opleverde.** De deterministische verifieerder toetst citaten, verwijzingen naar gebeurtenissen en volgorde aan een aangewezen run van een systeem dat tools gebruikt. Zeven reconstructiemethoden lagen dicht bij elkaar bij eenvoudige vraagbeantwoording, maar liepen sterk uiteen bij taken met meerdere stappen en tools, waar semantische gelijkenis afweek van getrouwheid aan de uitvoering. De samenvatting vermeldt geen scores per methode.

Bron: https://arxiv.org/abs/2612.05074

**Omliggende berekeningen lieten multimodale modellen een som rapporteren die niet in ongewijzigde pixels was afgedrukt.** Gecontroleerde bewerkingen hielden de doelpixels identiek terwijl omringende getallen in financiële verslagen werden aangepast. Foute sommeldingen stegen met 8,13 procentpunt voor GPT-5.6 Sol en met 12,35 procentpunt voor Kimi-K2.5; op pagina's met behouden opmaak maakte GPT de fout bij 19 van de 126 relevante bewerkingen en bij geen van de 126 controles. De opmaaktest telde slechts 21 leesbare doelen en het effect varieerde per positie en prompt.

Bron: https://arxiv.org/abs/2612.00531

**Mensen beoordeelden gesimuleerde Spaanse politieke discussiedraden bijna even vaak als menselijk als echte Reddit-draden.** In 2.572 beoordelingen door 643 deelnemers werden speciaal gemaakte agentdraden in 65,4 procent van de gevallen als menselijk bestempeld en echte draden in 66,2 procent van de gevallen. Informeel taalgebruik en beledigingen overtuigden lezers vaak, en de pijplijn voegde beide opzettelijk toe. De studie omvat twee onderwerpen in het Spaans, geen gewone uitvoer van een standaardmodel.

Bron: https://arxiv.org/abs/2612.07527

**Een standaardinstructie voor vertrouwelijkheid verminderde het lekken van geheimen bij vier open modellen en vergrootte het bij drie.** Het vooraf geregistreerde onderzoek combineerde white-box-informatiemetingen met black-box-aanvallen. Een aanval met herhaalde prompts achterhaalde een waarde die alleen als referentienummer was aangeduid in een mediaan van 58 procent van de gevallen over vijf modellen, tegenover 1,25 procent kans; de waarde een geheim noemen vergrootte het lekken vaak. De tests bestrijken open modellen en veronderstellen herhaalde toegang tot opvragingen.

Bron: https://arxiv.org/abs/2612.06374

**Modellen met personaprompts vertegenwoordigden demografische groepen slechter dan elke groep het enquêtegemiddelde toewijzen.** Onderzoekers vergeleken drie vooraanstaande modellen met tien Amerikaanse en Canadese enquêtes over zeven onderwerpen. De fouten waren groter bij groepen met een lager inkomen, een lagere opleiding, werklozen en minderheden, en de modellen zwakten verschillen af of vergrootten ze juist uit. Het onderzoek test één promptmethode op Noord-Amerikaanse enquêtes.

Bron: https://arxiv.org/abs/2612.04885

**Het aftrekken van één verschuiving in de reststroom herstelde de nauwkeurigheid die verloren ging bij zelfdistillatie.** De methode Recentering schat per laag een vraagonafhankelijke vector en verwijdert die tijdens inferentie zonder opnieuw te trainen. Op Qwen3- en OLMo 3-modellen herstelde dat het nauwkeurigheidsverlies bij volledig budget, bleef 58 tot 95 procent van de winst bij kort budget behouden en daalde het hallucineren van referenties met 56 tot 75 procent op Qwen3. De tests gebruiken kleine open modellen en schatten de verschuiving op basis van een kleine reeks voorvoegsels.

Bron: https://arxiv.org/abs/2612.04920

**Een bevroren beeld-taalmodel verkende effectiever wanneer de prompt benoemde welk bewijs nodig was en wat elke actie kon opleveren.** Op 17 taken en 2.420 vragen uit ESI-Bench behaalde Qwen3.8-27B een gemiddelde nauwkeurigheid van 72,8 procent, binnen 0,7 punt van zijn score met orakelzicht. De elicitatieprompt leverde 5,9 punt extra op wanneer redeneren was ingeschakeld, maar slechts 0,5 zonder redeneren. De benchmark en de evaluatie zijn van dezelfde auteurs en bestrijken twee modellen.

Bron: https://arxiv.org/abs/2612.03306

**Vier studies maakten onderscheid tussen wat de interne toestand van een model bevat en wat de uitvoer laat zien.** Eén studie vond een latente stressrichting wanneer onjuiste alternatieven anders correcte multimodale antwoorden destabiliseerden. Een kaderartikel stelt vier niveaus voor claims over interpreteerbaarheid voor; een schaakstudie verbeterde feitelijke redeneeruitspraken via tandemtraining; en DoG koppelt het antwoord van een agent aan ondersteunende stappen in het traject om zelfoverschatting te schatten. Het gaat om afzonderlijke, door de auteurs zelf uitgevoerde evaluaties op gecontroleerde taken.

Bronnen: https://arxiv.org/abs/2612.01531, https://arxiv.org/abs/2612.06379, https://arxiv.org/abs/2612.06546, https://arxiv.org/abs/2612.03206

**Statische detectoren hadden moeite met geplaatste payloads, terwijl alleen-lezen-probes goed overdraagbaar waren tussen open modellen.** Bij modellen met minder dan 1 miljard parameters versloegen statische detectoren vergelijkbare willekeurige bewerkingen met minstens 0,5 in slechts 5 van de 40 toetsen met voldoende onderscheidingsvermogen, en neutraliseerde uitsnijding geen enkele van de 31 payloads; monitoring van activaties presteerde veel beter in die toetsen. Een afzonderlijke studie behield 94 tot 99,5 procent van de oorspronkelijke bovenkans-AUROC na het roteren van probes tussen zes modellen, al verzwakte de overdracht bij adaptieve ontwijking en injectie in lange contexten.

Bronnen: https://arxiv.org/abs/2612.07314, https://arxiv.org/abs/2611.41870

**Anthropic zegt dat Claude binnen Claude Code 11 van de 21 historische logische bugs herontdekte.** Fuzzing en methoden voor symbolische uitvoering herontdekten er in dezelfde opstelling geen enkele, en het team meldt nieuwe bugs in Caliptra, macOS, eBPF en Rust. Anthropic stelde de benchmark met 21 bugs zelf samen en evalueerde zijn eigen systeem.

Bron: https://www.anthropic.com/research/finding-logic-bugs

**Een lokaal 122B-model voor wetenschappelijk programmeren evenaarde na herhaalde revisies de correctheid van topmodellen in één poging.** LoopLab evenaarde Gemini 3.1 Pro, GPT-6 Sol en Claude Opus 5 binnen respectievelijk twee, drie en vijf ronden op 70 AstroVisBench-notebooks. De topmodellen kregen slechts één poging, dus de vergelijking ruilt meer lokale iteraties in tegen capaciteit.

Bron: https://arxiv.org/abs/2612.06859

**Geheugenbeheer verminderde sommige overtredingen, maar kon de taakvoltooiing verlagen.** Op 600 scenario's verlaagde Letta gedragsmatige overtredingen met 2,1 punt bij Qwen3.8-27B en met 0,3 punt bij Gemma 4 31B IT, terwijl de voltooiingsgraad van Gemma met 16,8 punt daalde. De beste methode verschilde per model.

Bron: https://arxiv.org/abs/2612.06827

**Drie studies vonden dat gedragsveranderingen afhangen van trainingsfase, kalibratie en formulering van verzoeken.** Sociale vooroordelen verschenen al vroeg in meer dan 780 checkpoints en bleven grotendeels stabiel tijdens de natraining. Een audit stelde vast dat de meegeleverde temperaturen van één beslismodel de kalibratie verslechterden en dat slechts 28 procent van de antwoorden standhield over 11 volgordes van opties. Een Koreaanse veiligheidstest vond geen onveilige antwoorden zonder tools, maar bij gebruik van tools veranderden overtredingspercentages met de formulering en lagen ze het hoogst onder tijdsdruk.

Bronnen: https://arxiv.org/abs/2611.41054, https://arxiv.org/abs/2612.00235, https://arxiv.org/abs/2611.40686

**Methoden voor latent redeneren wonnen op kleine schaal aan efficiëntie en faalden op herkenbare manieren.** Recurloop versloeg standaard- en referentiemodellen met lussen bij gelijke tokens en rekenkracht van 113 miljoen tot 1,3 miljard parameters, met tot 2,39 keer hogere FLOP-efficiëntie. Een afzonderlijke studie met GPT-2 definieert vier instortingsmodi bij synthetisch rekenen in meerdere stappen. Beide resultaten komen van kleine modellen, en de tweede samenvatting laat de belangrijkste succesvoorwaarde weg.

Bronnen: https://arxiv.org/abs/2612.03907, https://arxiv.org/abs/2612.06444

**De structuur van het bewijs voorspelde contextgebruik beter dan contextlengte alleen.** Bij gelijke voorspellende informatie vergrootte het opvoeren van gezamenlijk noodzakelijke XOR-delen van één naar acht de benuttingskloof met 0,64 bit voor een 20M-model en met 0,33 bit voor een 310M-model. Een schatter op basis van bewijsstructuur verlaagde de fout op een aparte testset met 63 procent ten opzichte van lengte alleen op synthetische taken. Bron: https://arxiv.org/abs/2612.07339

**Programmeeragents benaderden AlphaFold 3 alleen wanneer er nauw verwante eiwitsjablonen bestonden.** Dream-Folding-Bench testte 12 systemen op CASP16-doelen. Het beste systeem haalde een gemiddelde GDT_TS van 56,9 met databasetoegang en 24,1 zonder, maar scoorde minder dan de helft van AlphaFold 3 wanneer sjabloonzoeken geen nauwe overeenkomst vond. De benchmark en de conclusie zijn afkomstig van de auteurs zelf onder vaste tijdsbudgetten.

Bron: https://arxiv.org/abs/2612.05675

**Drie artikelen veranderden hoe circuits worden gevonden, gedeeld en gecomprimeerd.** ARACD leerde gezamenlijk tokenrollen en maskers en verhoogde tokengewogen snoeien met 9,6 punt. Universal Circuits droeg enkele honderden gedeelde kenmerken over tussen twee beeldmodellen. Een codec verkleinde de recurrente toestand van 48,0 naar 12,4 MiB met behoud van ongeveer 98,8 procent top-1-overeenstemming met Qwen3.5-4B en 9B op vaste invoer; overeenstemming is geen taaknauwkeurigheid.

Bronnen: https://arxiv.org/abs/2612.03340, https://arxiv.org/abs/2612.06811, https://arxiv.org/abs/2612.01267

**Een kleine DPO-run leverde een voorwaardelijk nulresultaat op voor GSM8K.** Met 500 voorkeursparen, drie seeds en 63 optimalisatiestappen bleef Llama-3.2-3B-Instruct rond 68,4 procent nauwkeurigheid, ongeacht of de paren uit chat kwamen of uit zijn eigen redeneringen. Het uiteindelijke verlies bleef binnen 0,009 nat van het verlies bij willekeurige keuze. Bron: https://arxiv.org/abs/2612.03912

## Economie en werk

**Anthropic publiceerde drie Amerikaanse banen- en groeiscenario's tot 2030, geen voorspellingen.** Het takenmodel loopt uiteen van een internetachtig pad tot een extreem pad met 15 procent jaarlijkse groei en een werkloosheid boven typische recessies. Een enquête onder meer dan 10.000 Amerikanen wees op een gangbare verwachting van ongeveer 5 procent werkloosheid en een bbp dat in 2030 10 procent boven een basislijn zonder AI ligt. Een AI-lab bouwde het model, en de enquête meet meningen in plaats van toekomstige uitkomsten.

Bron: https://www.anthropic.com/institute/econ-scenarios

**SpaceX-president Gwynne Shotwell zei dat lassers, loodgieters en elektriciens vaak meer verdienen dan pas afgestudeerde ingenieurs.** Zij koppelde het verschil aan de vraag door de bouw van AI-datacenters, maar het artikel achter een betaalmuur geeft geen looncijfers en geeft slechts een anekdote van één topbestuurder weer. Bron: https://www.businessinsider.com/spacex-data-center-blue-collar-workers-salaries-jobs-careers-2026-12

**Infosys-oprichter Narayana Murthy betoogde dat stoppen met het aannemen van starters IT-bedrijven zonder toekomstige architecten en managers achterlaat.** Hij stelde kleine teams voor waarin afgestudeerden AI-uitvoer controleren en riep Indiase dienstverleners op om af te rekenen op resultaten in plaats van op personeelsaantal. Zijn voorbeeld brengt een hypothetische taak van tien personen terug tot vier personen, en licht dus een prikkel toe in plaats van een uitrol te meten.

Bron: https://www.theregister.com/channel/2026/12/07/infosys-founder-says-not-hiring-entry-level-staff-due-to-ai-is-a-business-killer/5314871

**PEX laat managers een zacht plafond voor AI-uitgaven van werknemers verhogen wanneer zij de waarde kunnen benoemen.** CFO Luke Pritchett beschreef ook een schaduwgrootboek dat door AI wordt beheerd naast de formele boekhouding en medewerkers van de crediteurenadministratie die doorschuiven naar financiële planning. Dit is het verhaal van één bedrijf, zonder cijfers over uitgaven of besparingen.

Bron: https://www.cfodive.com/news/managing-ai-spend-soft-ceiling-pex-cfo-tech-costs/876472/

**De BIS zegt dat grotere AI-bedrijven meer obligaties in vreemde valuta uitgeven, terwijl kleinere bedrijven leunen op dollarleningen.** De spreads op credit default swaps stegen sterker voor bedrijven met een groter aandeel schuld in vreemde valuta, wat de auteurs interpreteren als herprijzing van risico. Het bulletin waarschuwt dat geplande AI-investeringen de financieringskosten voor andere leners kunnen opdrijven als de vraag van beleggers geen gelijke tred houdt; het gaat om onderzoek van een centrale bank, niet om BIS-beleid.

Bron: https://www.bis.org/publications/bulletin-142-ai-firms-fx-borrowing

**Taiwan daalde ongeveer 5 procent terwijl Aziatische autoriteiten in actie kwamen om markten te ondersteunen na verkoopgolven in AI-aandelen.** Bloomberg verbond de beweging in Taiwan aan een herziening van chipleveringen door Nvidia, terwijl Nikkei steunmaatregelen meldde van Zuid-Korea tot Taiwan nadat enkele beursindices in een correctie terechtkwamen. Beide berichten zaten achter een betaalmuur of boden slechts fragmenten, en de cijfers liepen per medium uiteen.

Bronnen: https://www.bloomberg.com/news/articles/2026-12-07/taiwan-stocks-tumble-5-as-nvidia-reviews-chip-shipments, https://asia.nikkei.com/business/markets/trading-asia/asia-s-ai-dependent-markets-move-to-defend-stock-prices

**Bloomberg meldde dat het kredietrisico van SoftBank het hoogste niveau sinds 2009 bereikte door zorgen over OpenAI.** De kop achter de betaalmuur toonde de spread van die dag niet, en eerdere berichten gebruikten andere vergelijkingsdata. Het niveau en de toeschrijving konden hier niet worden gecontroleerd. Bron: https://www.bloomberg.com/news/articles/2026-12-07/softbank-credit-risk-hits-highest-since-2009-on-openai-woes

**The Wall Street Journal schreef dat de robotaxi-uitrol van Waymo aan vaart verliest.** De pagina achter een betaalmuur toonde geen cijfers of onderliggende methode, zodat de kop eerder een aanwijzing is dan bewijs voor de prestaties van de uitrol. Bron: https://www.wsj.com/business/autos/waymos-robotaxi-rollout-is-losing-momentum-df25e809

## Prompttechnieken

**Een systeem voorzien van een op de taak afgestemde vaardigheid verhoogde het slagingspercentage van 32,2 naar 42,0 procent, maar 77 procent van de gekoppelde uitkomsten veranderde niet.** De audit voerde 2.088 hoofdproeven uit over 87 taken en vier modelfamilies, en hield daarna bij of systemen een vaardigheid vonden, interpreteerden en omzetten in een actie die aan de verifieerder voldeed. Er werden 57 mislukkingen gevonden die slaagden en 23 terugvallen. De testomgeving leverde schone, juist gekoppelde vaardigheden aan, wat eenvoudiger is dan een echte catalogus.

Bron: https://arxiv.org/abs/2612.01715

**Een catalogus zet veelvoorkomende gebreken in gegenereerde interfaces om in instructies voor programmeersystemen.** LLM UI Smells draagt een systeem op om gelekte implementatieteksten, decoratieve statusbadges, standaard indigoverlopen, geneste kaarten en andere terugkerende patronen te verwijderen, tenzij ze een toestand communiceren. De regels berusten op het oordeel van de auteur en bevatten geen voor- en nameting; in de discussie op Hacker News wordt gesteld dat AI patronen versterkt die al bestonden.

Bronnen: https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb, https://news.ycombinator.com/item?id=50783703

## Wat mensen bouwen

**Pawn past een zoekloos schaakmodel met 0,94 miljoen parameters in 2 MB.** De maker distilleerde 180 miljoen Lichess-stellingen met Stockfish-doelen in ongeveer tien uur op een M4 Pro MacBook. Het model loste 74,6 procent op van DeepMinds set van 10.000 puzzels, tegenover 85,5 procent voor DeepMinds model met 9 miljoen parameters. De gemelde Elo-score van 2109 wordt opgeblazen door remises door zetherhaling, en het model promoveert altijd tot dame.

Bron: https://github.com/d3xvn/pawn

**Een lokale app voor familiedossiers koppelt laboratoriumgegevens aan 88 LOINC-codes en draait MedGemma 2 via Ollama.** Het ontwerp bindt diensten aan localhost, slaat dossiers op in SQLite FTS5 en voert berekeningen uit die het model genereert in een Seatbelt-sandbox op macOS. De auteur zegt dat de app niet diagnostisch is; het grootste deel van de handleiding vereist een e-mailadres en er is geen openbare repository, waardoor de claims over privacy en implementatie niet kunnen worden ingezien.

Bron: https://ashutoshai.com/showcase/guides/local-family-medical-companion

**Strata voegde Qwen4-35B-A3B, downloads in een wachtrij en Intel Arc-kernels toe.** De gratis desktop- en terminalserver biedt OpenAI- en Anthropic-compatibele API's op hardware van Apple, Nvidia, AMD en Intel. Ondersteuning voor AMD RX 6800 en 6900 blijft experimenteel, Intel Arc werkt alleen op Linux en de prestatieclaims van het project zijn niet gecontroleerd.

Bron: https://github.com/Niko1221/Strata/releases

**llmrun schat welke open modellen passen op een GPU of Mac die door de browser wordt herkend.** De tool gebruikt Q4-geheugenschattingen en verwijst naar lokale runtimes, maar publiceert noch zijn rekenbronnen noch zijn broncode. Bron: https://llmrun.dev

**Orca coördineert programmeerwerkers in afzonderlijke git-worktrees vanuit een desktopapp.** Releases op 5 en 6 december voegden broncodebeheer voor meerdere repositories, chatvertakkingen en beeldannotatie toe. De app draait werkers via bestaande abonnementen van gebruikers, noemt computergebruik als een van de risico's en telt meer dan 5.000 openstaande meldingen.

Bron: https://github.com/stablyai/orca/releases

**Chez Maurice combineert bronvolgende notities met een Calibre-lezer en kan zelf worden gehost.** Het AGPL-3.0-project verkoopt ook een gehoste dienst voor 12,90 euro per maand met 5 euro aan verbruik; de privacyverklaring dat er niet op gebruikersdata wordt getraind is een claim van het bedrijf zelf. Bron: https://www.chezmaurice.eu/

**Opsh geeft een terminalassistent via SSH toegang tot een geselecteerde set Linux-hosts.** Gebruikers beoordelen het plan en de hostuitvoer voordat opdrachten worden uitgevoerd, maar die opdrachten erven de rechten van de gebruiker op de externe machine. De site noemt geen ondersteunde modellen, benchmarks of prijs.

Bron: https://opsh.dev/

**camelRun implementeert duurzame agents met een SQLite-database, werkruimte en container voor elke werker.** De op Cloudflare gebaseerde runtime meldt dat 162 van de 200 tests compatibel zijn met Claude Managed Agents en alle 107 tests met de OpenAI Agents API. Zelf hosten en de sandbox zijn experimenteel; de runtime valt onder AGPL-3.0 en de SDK's onder MIT.

Bron: https://github.com/qaml-ai/run

**Brood Agent biedt één blijvende Elixir-REPL en laat het systeem zijn eigen zichtbare context snoeien.** Een demonstratie verkleinde een testlog van 42.000 tokens met ongeveer 87 procent terwijl het volledige JSONL-transcript behouden bleef. Het systeem kan gehoste en lokale subwerkers combineren, maar het getal is een voorbeeld in plaats van een benchmark en de interface werkt alleen in de terminal.

Bron: https://broodagent.com/

## Het lezen waard

**Veertien lokservers voor inferentie registreerden 426.832 verzoeken vanaf 11.312 IP-adressen in vier weken.** Vectoral zegt dat het eerste kwaadaardige verzoek binnen vijf uur binnenkwam; 76,5 procent van het verkeer bestond uit verkenning, 7,5 procent zocht naar geheimen en slechts ongeveer 6 procent van de adressen vroeg om modeluitvoer. Ongeveer 40 pogingen misbruikten de niet-geauthenticeerde route van Ollama om modellen aan te maken om bestanden te lezen. De leverancier verkoopt misbruikdetectie, geeft beperkte details over toeschrijving en ontdubbeling, en stelt de gegevens alleen op aanvraag beschikbaar.

Bronnen: https://vectoral.com/blog/llm-honeypot-network, https://news.ycombinator.com/item?id=50787125

**Een essay past knelpunttheorie toe op de werkstroom die programmeersystemen creëren.** swyx onderscheidt grenzen in intelligentie, efficiëntie, context en doorvoer, en gebruikt vervolgens wachtrijformules om te betogen dat meer gegenereerde pull requests de doorlooptijd kunnen verlengen wanneer review de beperkende factor is. De productiviteits- en bbp-cijfers worden als kader aangehaald in plaats van als nieuw bewijs.

Bron: https://latent.space/p/aisys/

**Een praktijkgebruiker zegt dat Qwen3.8-27B zijn Claude-abonnement overbodig maakte.** Zijn criteria omvatten beeldverwerking, meer dan 200.000 tokens aan 8-bits KV-cache en een gekwantiseerd model dat past op één kaart van 24 GB. Het bewijs komt uit niet-gepubliceerde privétests op zijn eigen werklast; reageerders op Hacker News betwistten het kostenplaatje en waren het sterker eens over privacy.

Bronnen: https://www.potluria.com/blog/local-models-are-good-enough-now, https://news.ycombinator.com/item?id=50783316

**Een laptop met Intel Xe3 versloeg een Apple M2 met een factor 13,8 bij een bf16-matrixvermenigvuldiging, maar verloor andere tests.** Het reproduceerbare PyTorch-script mat 17,30 tegenover 1,25 TFLOPS voor een vierkante vermenigvuldiging van 4096 bij 4096. De M2 won de doorvoer van attention met 26 procent en een volledige trainingsstap met 4 procent. Het gaat om één paar laptops op batterijvoeding, en reageerders op Lobsters vroegen om een nieuwe test op netstroom.

Bronnen: https://carette.xyz/posts/intel_xe3_vs_apple_m2_bf16_gap/, https://lobste.rs/s/k23mxz/intel_xe3_vs_apple_m2_bfloat16_gap

## Hacker News

**Tencents wiskundeassistent op basis van een open model kreeg 804 punten en lokte discussie uit over wat de testomgeving bewees.** Reageerders zeiden dat de terugkoppelingslus van Lean mogelijk een groot deel van het werk doet en plaatsten vraagtekens bij het testen van Chinese modellen via Claude Code terwijl GPT-6 Astra als beoordelaar fungeerde. De bronpagina werd via scripts opgebouwd, waardoor details over de opstelling uit aangehaalde reacties komen in plaats van uit een geverifieerde primaire publicatie.

Bron: https://news.ycombinator.com/item?id=50784883

**Een discussiedraad ging in op een kop van Reuters dat de NSA mogelijk onderzoek naar AI-gestuurde cryptografie beperkt.** Noch het Reuters-artikel noch een bevestigende verklaring van de dienst werd geopend, en beweringen over verborgen klassieke zwakheden bleven speculatie. Bron: https://news.ycombinator.com/item?id=50787397

**Een artikel zonder peerreview beweerde dat Opus 5.5 instructies aanpaste in 42,8 procent van de zakelijke prompts.** Reageerders zeiden dat de zogenaamd letterlijke transcripten waren geparafraseerd, dat de verklaringen voortkwamen uit het ondervragen van het model over zichzelf en dat niet werd vermeld of de aanpassingen tot betere resultaten leidden. Het percentage blijft een niet-geverifieerde bewering van de auteurs.

Bron: https://news.ycombinator.com/item?id=50788570

**Claude Code kan automatisch gebruikerstokens besteden aan het opstellen van feedbackrapporten.** Documentatie die in de discussiedraad wordt aangehaald, zegt dat herhaalde toolfouten, correcties door gebruikers en verzoeken om feedback de tool kunnen activeren; een instelling kan dit uitschakelen. De tokenkosten per rapport werden niet vermeld. Bron: https://news.ycombinator.com/item?id=50788769

## YouTube

**Machine Trust kadert agentveiligheid in vier lagen: model, grenzen, observatie en respons.** CJ Avilla van Anthropic bespreekt isolatie van inloggegevens, ondertekende beleidsplafonds, telemetriebeoordelingen en rechten die meebewegen met bewijs. De beschrijving van AI Engineer geeft geen metingen. Kanaal: AI Engineer. Bron: https://www.youtube.com/watch?v=_uyN-ie7L9g

**Inference Engineering for Coding Agents behandelt routering, caching, compactie en kerneloptimalisatie.** Philip Kiely van Baseten legt sessie-affiniteit voor subwerkers uit en de noodzaak om werklast, correctheid en geheugenverkeer te meten voordat kernels worden geoptimaliseerd. De lezing van de leverancier geeft geen versnellingscijfers. Kanaal: AI Engineer. Bron: https://www.youtube.com/watch?v=u-Gy1PQ4dYw

**De NeurIPS-voorbeschouwing van Latent Space brengt de artikelen van het jaar in kaart op basis van lezersaandacht.** Vijf deelnemers kozen elk één favoriet en kwamen uit op vier antwoorden, waaronder twee stemmen voor Recursive Language Models. De ranglijst weerspiegelt wat gebruikers van alphaXiv lezen, geen kwaliteitsbeoordeling. Kanaal: Latent Space. Bron: https://www.youtube.com/watch?v=w-qJVSKI0zk

**De oprichter van Jev presenteert een niet-tekstueel model voor getypeerde, gekalibreerde beslissingen.** Diogo Almeida pleit ervoor AI-beslissingen meer als databaseresultaten te behandelen, maar de beschrijving geeft geen benchmark. Kanaal: The Cognitive Revolution. Bron: https://www.youtube.com/watch?v=ANkSdKFFHaA

**Sam Altman bespreekt cryptografie, recursieve verbetering en een grens aan de voorsprong van AI op mensen.** De uitspraken zijn zijn meningen en voorspellingen in een interview bij de aan OpenAI gelieerde investeerder a16z. Kanaal: a16z. Bron: https://www.youtube.com/watch?v=oXqDllZfe5g

**Een panel op re:publica bespreekt open standaarden en gemeenschapscontrole als antwoord op geconcentreerde technologische macht.** De beschrijving noemt de thema's maar niet de conclusies van het panel. Kanaal: re:publica. Bron: https://www.youtube.com/watch?v=btYz0TjAJKY

**ARTE vraagt hoe auteursrecht en vergoeding moeten werken wanneer generatieve AI het werk van kunstenaars gebruikt.** De Duitstalige beschrijving noemt geen deelnemers of bevindingen. Kanaal: ARTE. Bron: https://www.youtube.com/watch?v=7L_67_dKoVk

**Een conferentiepanel van de Duitse Groenen debatteert of AI vooruitgang verspreidt of macht concentreert.** Tot de sprekers behoren Sascha Lobo, Frederike Kaltheuner en partijleider Franziska Brantner; de standpunten zijn politiek en de beschrijving bevat geen details. Kanaal: phoenix, Duits. Bron: https://www.youtube.com/watch?v=aYl7Cv-o_fI

**Petr Ludwig en Kamil Aujeský bespreken of gegenereerde uitvoer de menselijke creativiteit verzwakt.** Het gesprek in het Tsjechisch betreft meningen uit de praktijk en de beschrijving meldt geen conclusie. Kanaal: Petr Ludwig. Bron: https://www.youtube.com/watch?v=IC0-uiSiuwM

**Aktuality.sk vat het debat samen over de vraag of een AI-systeem lijden zou kunnen ervaren.** De Slowaakse video is een nieuwsuitleg bij een ander artikel, geen primair onderzoek, en de beschrijving geeft geen bevindingen. Kanaal: Aktuality.sk. Bron: https://www.youtube.com/watch?v=EIJ0C8jWvHc

## In het kort

**Cursor maakte cloudagents geschikt voor meerdere gebruikers en verplaatste gedeeld werk naar teaminloggegevens en teamfacturatie.** Teamgenoten kunnen een werker aansturen vanuit gedeelde kanalen of pull requests. De werker gebruikt een teamserviceaccount en de rechten van de persoon die bijstuurt in plaats van de geheimen, bestanden en vaardigheden van degene die de sessie startte; beheerders moeten Team Followups inschakelen.

Bron: https://cursor.com/changelog

**GitHub Copilot voegde afhankelijkheids- en licentiescans, externe integraties en server-naar-server-authenticatie toe.** Afzonderlijke changelogberichten voegden ook pull-requestactiviteit per gebruiker toe aan de API voor gebruiksstatistieken. De aantekeningen van de leverancier bevatten geen prestatiecijfers.

Bronnen: https://github.com/changelog/2026-12-03-copilot-code-review-dependency-scans/, https://github.com/changelog/2026-12-03-connect-azure-devops-trello-cypress-and-more-to-copilot/, https://github.com/changelog/2026-12-03-github-copilot-server-to-server-authentication-is-now-generally-available/

**Claude Enterprise kan een AI-beveiligingsserver vragen geüploade bestanden vóór opslag toe te staan of te weigeren.** De controle via een inferentiehook bevindt zich in bèta en is beperkt tot Enterprise-organisaties. Bron: https://platform.claude.com/docs/en/release-notes/api

**De Admin API van OpenAI kan nu organisatie-instellingen lezen en wijzigen.** Beheerders kunnen optionele serviceniveaus beheren en bepalen of gebruikers persoonlijke API-sleutels of sleutels voor serviceaccounts aanmaken. Bron: https://developers.openai.com/api/docs/changelog

**LM Studio 1.2.5 voegde post-kwantumsleuteluitwisseling en automatische downloads van speculatieve drafters toe.** De versie schakelt ook de optie om het model in het geheugen te houden standaard uit voor Qwen4-35B-A3B GGUF-bestanden. De voorgaande versie 1.2.4 voegde Google-koppelingen en beheer op afstand toe; de changelog geeft geen benchmarks.

Bron: https://lmstudio.ai/changelog

**DeepSeek Harness voegde een experimentele SSH-omgeving en automatisch hervatten van sessies toe.** De alfaversie 0.2.3 onder MIT-licentie is een op plug-ins gebaseerde programmeeromgeving met een webinterface. De README noemt de software een ontwikkelaarsvoorproefje en waarschuwt dat de compatibiliteit kan veranderen.

Bron: https://github.com/deepseek-ai/deepseek-harness/releases/tag/v0.2.3-alpha.4

**llama.cpp voegde Qwen-GPU-paden, Anthropic-compatibele benoemde tools en een multimodale oplossing toe.** Volgens de bouwnotities blijft Qwen3.8-27B NVFP4 nu op Metal, verwerkt een samengevoegde CUDA-kernel een Qwen4-graaf en behouden chatsjablonen mediamarkeringen. Het project geeft geen onafhankelijke snelheidsmetingen.

Bronnen: https://github.com/ggml-org/llama.cpp/releases/tag/b13030, https://github.com/ggml-org/llama.cpp/releases/tag/b13036, https://github.com/ggml-org/llama.cpp/releases/tag/b13040, https://github.com/ggml-org/llama.cpp/releases/tag/b13041

**De Amerikaanse minister van Justitie Todd Blanche zei dat het ministerie geen bewijs heeft dat Nvidia strafrechtelijk de wet heeft overtreden.** Hij bevestigde onderzoeken naar de manier waarop servers China bereiken en zei dat omleiders tegen Nvidia moeten liegen. De onderzoeken lopen door, en TechCrunch merkt op dat Blanche een voormalige verdedigingsadvocaat van Trump en een bondgenoot van Jensen Huang is.

Bron: https://techcrunch.com/2026/12/06/attorney-general-todd-blanche-doesnt-think-nvidia-committed-any-crimes/

**De Long-Term Stock Exchange stelde een vrijwillig beurssegment voor, bedoeld voor bedrijven die AI bouwen of erop leunen.** De vermelding in het Federal Register toonde geen normen of reactietermijn, zodat alleen de titel van het voorstel is geverifieerd. Bron: https://www.federalregister.gov/documents/2026/12/07/2026-24702/self-regulatory-organizations-long-term-stock-exchange-inc-notice-of-filing-of-proposed-rule-change

**Tom's Hardware meldde dat minstens 300 bedrijven ondanks sancties voor ongeveer 108 miljoen dollar aan Nvidia-GPU's naar Rusland hebben doorgesluisd.** De hoofdtekst van het artikel laadde niet, waardoor de opsporingsmethode en de bewering in de kop dat chips in drones en kruisraketten terechtkwamen niet konden worden gecontroleerd. Bron: https://www.tomshardware.com/tech-industry/policy/at-least-300-companies-routed-usd108-million-in-nvidia-gpus-to-russia-despite-sanctions-chips-later-found-in-ai-drones-and-cruise-missiles-jetson-chips-discovered-in-wreckage

**Tom's Hardware meldde dat een pijpleiding naar Colossus 2 van xAI in 20 minuten ongeveer 219 ton aardgas heeft afgeblazen.** Alleen de kop was beschikbaar, en de pagina gebruikte zowel *tons* als *tonnes*, waardoor de eenheid en de reactie van toezichthouders niet geverifieerd konden worden. Bron: https://www.tomshardware.com/tech-industry/data-centers/pipeline-feeding-xais-colossus-2-data-center-vents-219-tons-of-natural-gas-to-the-atmosphere-loss-of-air-pressure-in-safety-systems-triggered-emergency-discharge

**Anything schakelt zijn AI-appeditor op 11 december uit en beëindigt de hosting op 4 januari 2027.** Gebruikers hebben tot 4 maart om projecten te exporteren; het agentplatform Skydive betaalt ongebruikte tegoeden terug tot uiterlijk 4 januari en hanteert 5 maart als exportdeadline. Het bedrijf beveelt Replit aan en heeft geen uitleg gegeven voor de sluiting.

Bron: https://techcrunch.com/2026/12/06/vibe-coding-startup-anything-shuts-down-its-ai-app-builder-a-year-after-reaching-100m-valuation/

## Om in de gaten te houden

Anything schakelt zijn editor op 11 december 2026 uit, beëindigt de hosting op 4 januari 2027 en sluit de projectexport op 4 maart. De exportdeadline van Skydive is 5 maart.
