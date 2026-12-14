+++
title = "Dagelijks AI-overzicht – 14 december 2026"
slug = "dagelijks-ai-overzicht-14-december-2026"
description = "Californië verplicht werkgevers straks te melden welke banen door automatisering verdwijnen. GitHub corrigeerde de gebruikscijfers van Copilot en DeepMind testte twee manieren om overbelasting van het stroomnet te verminderen."
tags = ["business", "tools", "research", "agents"]
date = 2026-12-14T04:04:30+01:00
draft = false
+++

## Belangrijkste nieuws

**Californië verplicht werkgevers straks te melden welke banen door automatisering verdwijnen.**

Vanaf 1 januari 2027 moet een werkgever die onder de Californische WARN-regeling valt en een collectief ontslag, verhuizing of bedrijfssluiting geheel of voor een belangrijk deel aan automatisering toeschrijft, in de WARN-melding aangeven dat technologie arbeid verdringt. Volgens arbeidsrechtkantoor Littler moet de melding vermelden hoeveel banen door de technologie zijn verdwenen, waar de betrokkenen werkten, wat ze deden en welk type systeem hun werk overnam.

Dat onderscheid is van belang voor werknemers van wie de hele afdeling sluit, maar van wie de banen om verschillende redenen verdwijnen. De wet laat het aan werkgevers over om te beoordelen wanneer de bijdrage van automatisering aanzienlijk is. De arbeidsdienst van de staat zal elk kwartaal een overzicht publiceren. Daarin is te lezen wat werkgevers hebben gemeld, met een mate van detail die persberichten zelden bieden.

Bronnen: https://apcp.assembly.ca.gov/media/1199, https://www.littler.com/news-analysis/asap/california-amends-its-warn-act-again

**GitHub corrigeerde twee cijfers waarmee werkgevers volgen in hoeverre hun personeel Copilot gebruikt.**

Een ontwikkelaar die Copilot gebruikte om code te beoordelen, kon voorheen meetellen als gebruiker van de cloudagent, ook zonder die agent apart te gebruiken. Eén codebeoordeling kon achter de schermen ook meerdere sessies starten die elk als afzonderlijke beoordeling meetelden. GitHub corrigeerde beide tellingen met ingang van de rapportage over 10 december. Daardoor kan een team op die datum een daling in de activiteit zien terwijl de ontwikkelaars precies zo werken als voorheen.

Voor eerdere dagen blijven de oude definities gelden. Daardoor kunnen de voortschrijdende totalen 28 dagen lang cijfers bevatten die op beide manieren zijn berekend. Volgens GitHub verandert er niets aan de aantallen tokens, aanvragen en AI-tegoeden of aan de facturering. Los daarvan meldt GitHub dat abonnees die daarvoor in aanmerking komen bij betaling naar gebruik voor GPT-6.3 Astra de catalogusprijs van de aanbieder betalen. Het wijzigingsoverzicht noemt geen prijs per token.

Bronnen: https://github.blog/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/, https://github.blog/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/

**DeepMind verminderde de overbelasting van leidingen in een gesimuleerd stroomnet met 31 procent.**

Een netbeheerder kan de stroom anders over het net verdelen zonder een nieuwe leiding aan te leggen. Dat kan door een dwarsregeltransformator anders in te stellen of door een schakelaar te openen of te sluiten. DeepMind bouwde voor elk van die beslissingen een apart model en combineerde de voorspellingen met een rekenprogramma dat controleert hoe de stroom door het net loopt.

In een simulatie met meer dan 1.000 onderstations en 29 regelbare transformatoren verminderde CANOS-PST de overbelasting even sterk als een conventioneel optimalisatieprogramma en werkte het zo’n 100 tot 1.000 keer zo snel. CANOS-Switch verminderde de overbelasting met 21 procent, tegenover 10 procent voor een snelle benaderingsmethode en circa 20 procent voor een trager rekenprogramma. DeepMind deed deze metingen op kunstmatige netwerken. Geen van beide resultaten zegt hoe de modellen in een echte controlekamer presteren.

Bronnen: https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/, https://arxiv.org/abs/2612.08029

**Een ontwikkelaar maakte een speelbare kaart van 144 km² van zijn Poolse woonplaats.**

Bartosz Kotrys wilde bezoekers het centrum van Kudowa-Zdrój laten zien. Zijn dochters wilden naar het huis van hun grootouders kunnen lopen. Drie weken lang stuurde hij in zijn vrije tijd via een spraakassistent op een oude Echo Dot een programmeeragent aan, die een browserspel bouwde en testte. De kaart reikt inmiddels tot een vliegveld over de Tsjechische grens.

Kotrys meldt dat het spel in de eerste week zo’n 1.000 spelers trok. Zijn geëxporteerde gebruiksgegevens vermelden 7,54 miljard tokens in 370 gesprekken, waaronder 7,41 miljard inputtokens uit de cache. Hij betaalde net geen 100 dollar voor zijn abonnement en schat dat het geregistreerde werk tegen de API-tarieven voor korte contexten 2.791 dollar zou kosten. Verschillende tussentijdse resets van de gebruikslimiet en een meetfout beïnvloedden de vergelijking.

Bron: https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/

**Volgens Modal levert de hogere verwerkingssnelheid van Rubin per joule een bescheidener winst op.**

Volgens de ingenieurs van Modal verwerkt Rubin bij dichte FP4-berekeningen ongeveer 2,3 keer zoveel bewerkingen per seconde als Blackwell Ultra. De bandbreedte tussen het snelle HBM-geheugen en de rekeneenheden is 2,4 keer zo groot. Bij de opgegeven vermogenslimiet ligt ook het opgenomen vermogen ongeveer 2,1 keer zo hoog. De auteurs schatten dat het aantal bewerkingen per joule met circa 10 procent stijgt.

Het maakt uit waar een kernel zijn gegevens leest. Modal mat 8,6 TB/s bij lokaal uitlezen, tegenover 3,6 TB/s als de gegevens naar de andere chip (die) moesten. Bij één verificatiestap daalde de uitvoeringstijd door de plaatsing te veranderen met 4–5 procent en het energieverbruik met 2–4 procent. Modal verkoopt inferentiediensten en testte zijn eigen werklasten. De grootste winst trad alleen op bij specifieke kernels en batchgroottes.

Bron: https://modal.com/blog/reprogramming-rubin

## Nieuwe modellen en releases

**GitHub voegde beslismodellen toe aan de CLI en SDK van Copilot.**

Met één aanroep zijn maximaal 32 meerkeuze- of beoordelingsvragen over hetzelfde materiaal te stellen. Elk antwoord krijgt een waarschijnlijkheid mee. De proefversie is bij alle abonnementen via code aan te roepen. GitHub vermeldt geen benchmark, prijs of modelgrootte.

Bron: https://github.blog/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/

**Claude Code 2.1.346 geeft automatiseringssoftware een ander signaal als het samenstellen van een prompt mislukt.**

Uitvoeringen in tekst- en JSON-modus eindigen bij die fout voortaan met statuscode 1. De versie beschermt het geïnstalleerde programma ook tegen schrijfacties vanuit de sandbox en verhelpt het voortijdig afbreken van opdrachten met een time-out van meer dan tien minuten.

Bron: https://github.com/anthropics/claude-code/releases

**Nvidia publiceerde de gewichten van EgoHand-v2-EA onder een evaluatielicentie.**

Volgens de vermelding gaat het om een op 11 december geüploade versie van Cosmos3-Nano die finetuning heeft ondergaan. De openbare metadata bevatten geen taakomschrijving, modelgrootte of benchmark.

Bron: https://huggingface.co/nvidia/EgoHand-v2-EA

## Onderzoek

**Zelfs een kort lidwoord als “an” kan het schijnbare plan van een model overbrengen.**

Bij tests waarin Qwen3 een beroepsnaam moest aanvullen, reproduceerde het opnieuw invoeren van het tussenliggende lidwoord 82–94 procent van de gemeten verandering in de waarschijnlijkheid van het eerste token van het zelfstandig naamwoord. Ingrepen brachten ook bij een vaststaand lidwoord een intern effect aan het licht. De uitkomst geldt voor deze specifieke taaltaak.

Bron: https://arxiv.org/abs/2612.17960

**Extra lussen hielpen modellen feiten op te halen, maar zelden om twee nooit samen getoonde feiten te verbinden.**

Bij 52.827 feitelijke vragen hadden de geteste modellen met lussen moeite met feiten die nooit samen waren voorgekomen. In een bijbehorende preprint bleven nog uit te voeren bewerkingen tijdens de training uitleesbaar. Na training op hooguit twee stappen bedroeg de nauwkeurigheid bij 2.048 stappen 99,92 procent. Dat resultaat kwam uit synthetische taken met gecontroleerde regels.

Bronnen: https://arxiv.org/abs/2612.17704, https://arxiv.org/abs/2612.15632

**Beeldmodellen zagen bij sommige egale kleurvlakken even kleine verschillen als mensen, maar bleven achter bij 3D-objecten.**

Onderzoekers lieten mensen en 22 modelconfiguraties met dezelfde test en drempelwaarden de afwijkende afbeelding aanwijzen. Grotere modellen hadden doorgaans genoeg aan kleinere kleurverschillen. Geen enkel model evenaarde over de hele linie de menselijke gevoeligheid bij digitaal weergegeven objecten. De taak laat niet zien welk intern mechanisme daarvoor verantwoordelijk is.

Bron: https://arxiv.org/abs/2612.18387

**Een kleine wijziging in de formulering deed het effect teniet van training op wat een spreker kon weten.**

Bij vier open modellen zakte de gemiddelde selectiviteit onder de 30 procent toen de beschrijving een tweede groep voorwerpen introduceerde. Na training met gepaarde voorbeelden bedroeg de selectiviteit in één configuratie met 4 miljard parameters 100 procent als het paar zichtbaar was. Bij afzonderlijke weergave was dat gemiddeld 30 procent met een spreiding van 25 punten. De tests betroffen één taalverschijnsel.

Bron: https://arxiv.org/abs/2612.14399

**Een klein model leerde van mislukte pogingen, ook zonder een beloning op een schaal.**

Volgens onderzoekers loste Qwen3-4B bij moeilijke wiskundeopgaven binnen 4.096 pogingen meer taken op dan het model waarvan de gewichten vaststonden. Bij opgaven die beide modellen aankonden, vond het ook eerder een eerste oplossing. De samenvatting noemt geen procentuele winst en bevat geen vergelijking met krachtigere trainingsmethoden.

Bron: https://arxiv.org/abs/2612.15433

**Gekwantiseerde versies kunnen bij tests op vergeten informatie afwijken van het origineel.**

Volgens een preprint over kleine modellen en de TOFU-benchmark maakten sommige gecomprimeerde versies 18–46 procent van de eerdere daling in de waarschijnlijkheid van een antwoord ongedaan, tegenover 0,4 procent bij gewone kwantisering. Slechts één van de drie methoden herstelde een duidelijke voorkeur voor juiste antwoorden. Om de verspreide modelversie te controleren is toegang tot de versie met volledige precisie nodig.

Bron: https://arxiv.org/abs/2612.13071

**Een meetmodel voorspelde vóór uitvoering of optimalisatiecode zou vastlopen.**

De auteurs melden een AUROC van 0,85 en zagen dat de voorspelling ook werkte bij een onbekend probleem. De test betrof gegenereerde optimalisatieheuristieken. Bron: https://arxiv.org/abs/2612.16837

**Onderzoekers leerden modellen alleen de redeneerstappen te herzien die door een nieuwe instructie ongeldig werden.**

Op datasets buiten het trainingsdomein melden de auteurs een winst van 4,1 tot 8,6 procentpunt ten opzichte van het ongetrainde model. Voor de evaluatie gebruikten ze een verwerkingsketen voor synthetische data. Bron: https://arxiv.org/abs/2612.17973

**Een optimalisatiealgoritme gebruikte opgeslagen gradiëntstatistieken om minder te vergeten.**

De auteurs melden verbeteringen bij verschillende architecturen, waaronder het voorgetrainde GPT-2, zonder oude voorbeelden opnieuw aan te bieden. Het bewaren van de voorgeschiedenis kost geheugen. De samenvatting vermeldt niet hoe groot het effect was. Bron: https://arxiv.org/abs/2612.16785

**Onderzoekers veranderden tijdens de voortraining hoe vaak uitdrukkingen als “day to day” voorkwamen.**

Zowel de verscheidenheid aan voorbeelden als hun frequentieverdeling beïnvloedde het vermogen om te generaliseren. Het onderzoek beperkte zich tot één Engelse constructie. Bron: https://arxiv.org/abs/2612.17869

**Een EEG-test vergeleek 15 voorgetrainde encoders met identieke varianten met willekeurige beginwaarden.**

De auteurs melden een correlatie van 0,95 tussen afzonderlijke patiëntengroepen. Zes van de acht vooraf geregistreerde voorspellingen hielden stand na correctie voor meervoudige vergelijkingen. De onderzoekers testten de index op EEG-modellen. Bron: https://arxiv.org/abs/2612.16910

## Economie en werk

**Een loonmodel verklaart waarom lonen alleen niet uitwijzen of werknemers AI onderschatten.**

Joshua Gans en zijn medeauteur modelleren hoe werknemers kiezen tussen beroepen die in uiteenlopende mate aan automatisering blootstaan. Als mensen het risico verschillend inschatten, kunnen de grootste optimisten juist de meest blootgestelde banen kiezen. Het werkdocument van het NBER biedt een theoretische verklaring, zonder nieuwe loongegevens of schatting van de omvang van het effect.

Bron: https://www.nber.org/papers/w36094

**Een Duitse mobiele aanbieder zegt dat 25 mensen met honderden agenten zijn dienst hebben gebouwd.**

Simsalasim-oprichter Lars Hinrichs vertelde Handelsblatt dat zijn team software voor facturering en klantenservice bouwde voor een gepland abonnement met onbeperkte data voor 10 euro per maand. Door die systemen zelf te bouwen houdt de aanbieder ook het onderhoud en de aansprakelijkheid in eigen handen. De dienst was nog niet gelanceerd en de oprichter gaf geen meetgegevens over beschikbaarheid, kosten of fouten.

Bron: https://www.handelsblatt.com/technik/it-internet/simsalasim-xing-gruender-baut-mobilfunkanbieter-mit-ki-agenten/100273730.html

**Chinese roboticabedrijven betalen artiesten om dansen te herhalen voor trainingsdata.**

De South China Morning Post beschrijft hoe artiesten voor sensoren dezelfde passen zeven, acht of soms tientallen keren herhalen. De krant zet de verfijnde balletbewegingen af tegen de moeite die robots hebben met kopjes of wasgoed. Het toegankelijke deel van het verslag vermeldt geen vergoedingen of slagingspercentages.

Bron: https://www.scmp.com/tech/tech-trends/article/3377814/how-chinese-firms-breathed-life-dancing-robots-will-they-ever-outperform-humans

## Prompttechnieken

**Een programmeerplug-in hielp het zwakste model en maakte het sterkste per taak duurder.**

Ajay Chavda verwijst naar een test van Randal Olson met 42 probleemtickets. Met de plug-in daalde het aandeel opgeloste problemen bij het sterkste model van 65,5 naar 54,8 procent en stegen de mediane kosten van 0,75 naar 2,19 dollar. Het zwakste model ging van 27,4 naar 34,5 procent. Chavda meldt daarnaast dat controles buiten het model in zijn eigen systeem 3.787 gereedschapsaanroepen tegenhielden. Hij heeft zijn eigen instructies nog niet op Olsons benchmark getest.

Bronnen: https://ajaychavda.com/blog/turn-off-superpowers-frontier-models, https://news.ycombinator.com/item?id=50872677

**Mopan zet een opdracht voor pixelart om in controles die een assistent op schermafbeeldingen kan uitvoeren.**

Het team schrijft één tekenvlak, schaling met gehele getallen en een palet van 32 tot 48 kleuren voor. De voorgestelde loopcyclus telt zes tot acht beelden. De gids promoot het eigen gereedschap en geeft geen gemeten verbetering.

Bron: https://mopan.ai/blog/how-to-make-real-pixel-art-games-with-ai

## Wat mensen bouwen

**Carillon verdeelde een model met 35 miljard parameters over 16 gehuurde CPU-machines.**

Luca Persichini meldt 55–80 tokens per seconde voor één gebruiker en 18,2 per persoon voor acht gebruikers op een nagebootste gigabitverbinding. Bij één gebruiker was een enkele machine met 64 kernen sneller. Het prototype draaide op Linux en is nog niet op fysieke kantoor-pc’s getest.

Bron: https://github.com/lucapersichini/carillon

**Vertakkende uitvoerkoppen beantwoordden vijf vragen na één keer de context te hebben gelezen.**

Bij 150 SQuAD-vragen kwam een aangepaste Qwen3 0.6B in 1,99 seconden op 56,0 procent exact overeenkomende antwoorden, tegenover 56,7 procent in 10,27 seconden bij afzonderlijke aanroepen. De nauwkeurigheidsintervallen van de auteurs lopen aan weerszijden van de uitkomst ongeveer acht punten door. Ze testten onafhankelijke korte antwoorden op één laptop.

Bron: https://rev0.codes/research/subagents-are-inefficient

**Een optimalisatie voor Vulkan werkte op de ene Radeon, maar maakte de andere niet sneller.**

De beheerder van vk-evolve meldt dat het aandachtsmechanisme op een RX 6800 XT bij een prompt van 8.192 tokens 18–19 procent sneller werkte. In onafhankelijke tests op een RX 9070 leverden vijf patches die de correctheidscontroles doorstonden geen reproduceerbare tijdwinst over het hele proces op. RDNA 3 is nog niet getest.

Bron: https://accursedgalaxy.github.io/vk-evolve/

**OXIL versnelde de verwerking van lange prompts op één Apple M1 Max.**

De auteur meldt bij een koude start met een prompt van 16K tokens 717 tokens per seconde, tegenover 376 voor oMLX. Bij langdurig decoderen nam de snelheid af naarmate de machine warmer werd. De eerste versie ondersteunt alleen de architectuur van Qwen4-35B-A3B in MLX-formaat.

Bron: https://github.com/zach0028/oxil

**KennelBench volgt een programmeeragent door 18 herzieningen van een API voor een hondendagopvang.**

De verborgen tests omvatten herstel na een gedwongen stop en een belasting van 50 aanvragen per seconde. Het project vermeldt 29 voltooide testreeksen. Met drie reeksen per taal blijft de onzekerheid aanzienlijk. De genoemde kosten voor ongeteste combinaties zijn schattingen.

Bron: https://www.kennelbench.pet/

**Op een 26 jaar oude GeForce 2 MX draaide een klein taalmodel.**

Mike Ayles meldt 8,4–8,6 tokens per seconde voor zijn model met 27,8 miljoen parameters en 27 juiste antwoorden op 30 vaste vragen. Voor de demonstratie is extra hardware nodig. De openbare opstelling is alleen bereikbaar als die aanstaat.

Bron: https://www.mikeayles.com/geforce2llm/

**Pirate Face verspreidt modelbestanden via BitTorrent.**

Volgens het project controleert de client bestanden aan de hand van hashwaarden van Hugging Face en kan hij gedeelde kopieën terugvinden nadat een vermelding is verdwenen. De beschikbaarheid blijft afhankelijk van gebruikers die de bestanden delen. Bron: https://github.com/pirateface/pirateface_cli

**Turbo.cpp laadt in een test van de ontwikkelaar een gekwantiseerd model met 3 miljard parameters in 140 milliseconden.**

De vroege versie van de x86-64-engine gaf voor ongeveer de eerste 20 tokens dezelfde uitvoer als de methode die steeds het waarschijnlijkste token kiest. De README vergelijkt de generatiesnelheid niet met die van llama.cpp. Bron: https://github.com/rithvik-708/turbo.cpp

## Het lezen waard

**Eugene Yan laat zien hoe dezelfde evaluatie verschillende scores kan opleveren.**

Bij 23 uitvoeringen van één LiveMCPBench-configuratie varieerden de resultaten van 57,9 tot 76,8 procent. Yan werkt bij Anthropic en pleit op basis van metingen van andere teams voor controle van de beoordelaars en registratie van menselijke controles en herstelwerk.

Bron: https://eugeneyan.com/speaking/neurips-2026

**Joan Cabezas berekent wat er nodig zou zijn voor een nieuwe sprong in de AI-omzet.**

In zijn scenario’s komt de omzet van december 2027 op jaarbasis uit op bijna 500 miljard dollar zonder nieuwe groeispurt en op 1 biljoen dollar bij een krachtigere spurt. Voor dat laatste is ongeveer 5,7 keer zoveel rekenkracht of meer omzet per eenheid nodig. Het speculatieve model steunt op twee waargenomen groeispurten die beide door één lab werden aangejaagd, en op deels geschatte omzetcijfers.

Bron: https://epochai.substack.com/p/what-happens-if-ai-revenue-growth

**Simon Willison maakte met Astra en zes gegenereerde afbeeldingen een video van 30 seconden.**

Code zorgde voor geluid en animatie zonder videomodel. Bij een apart experiment in Blender raakte het gezicht van een papegaai uit de pas met zijn lichaam. De experimenten zijn uitgevoerd met het abonnement van 200 dollar van één persoon en bieden geen gecontroleerde vergelijking.

Bron: https://simonwillison.net/2026/Dec/13/astra-is-a-beast/

**Apify zegt in oktober meer dan 2 miljoen dollar aan ontwikkelaars van tools te hebben uitbetaald.**

In Latent Space zei topman Jan Curn dat het bedrag ongeveer viermaal zo hoog lag als een jaar eerder. Het cijfer is afkomstig van de beheerder van de marktplaats en is niet door een accountant gecontroleerd.

Bron: https://latent.space/p/apify/

**Shot-scraper kan nu een browsersessie opnemen aan de hand van een lijst met handelingen.**

De opdracht van Simon Willison accepteert YAML die een agent kan schrijven. Bij de release is niet gemeten hoeveel tijd een opname een beoordelaar bespaart. Bron: https://simonwillison.net/2026/Dec/13/shot-scraper-video/

## Hacker News

**In een debat over de hoeveelheid AI-tekst draait het om de vraag welke woorden meetellen.**

SID Research schat dat modellen tegen december ongeveer 1,7 keer zoveel tekst zullen hebben gegenereerd als alle digitale tekst van menselijke hand bij elkaar. De schatting trekt cijfers uit 2024 door en telt ook gegenereerde tekst mee die niemand leest of bewaart. Lezers van Hacker News betwijfelden of de twee hoeveelheden vergelijkbaar zijn. Bronnen: https://news.ycombinator.com/item?id=50879862, https://www.sid.ai/research/llm-output-vs-human-text

**Armin Ronacher vraagt zich af wie de talen zal lezen die agenten voor elkaar ontwerpen.**

Volgens hem geeft Rust een agent nuttige feedback vóór uitvoering, terwijl de compileertijden en het schijfgebruik gelijktijdige werkzaamheden bemoeilijken. Het stuk is een technisch betoog. De beschrijving van de migratie bij een ander bedrijf komt uit de tweede hand. Bronnen: https://news.ycombinator.com/item?id=50878383, https://lucumr.pocoo.org/2026/12/13/a-language-for-nobody/

**Een muziekmodel met open gewichten leidde tot verzoeken om tools die muzikanten zelf kunnen aansturen.**

In de discussie over Ace Music V1 Flash op Hacker News gaven sommige deelnemers de voorkeur aan omzetting van audio naar MIDI en aanstuurbare instrumenten boven het genereren van hele nummers. De discussie bevat geen vergelijkende metingen. Bronnen: https://news.ycombinator.com/item?id=50874344, https://github.com/ACE-Music/ACE-Music-V1-Flash

**De observatiemodellen van Grafana riepen vragen op over wat onderzoekers bij incidenten te zien krijgen.**

Een lezer trok de positie van de modellen op Grafana’s eigen ranglijst in twijfel. Een ander wees op de code- en ticketgeschiedenis die nodig is om incidenten te onderzoeken. Het zijn kanttekeningen van reageerders bij de release van de leverancier. Bronnen: https://news.ycombinator.com/item?id=50843120, https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/

## YouTube

**Baseten laat zien hoe een programmeerclient behouden kan blijven bij een overstap naar een andere inferentieaanbieder.**

Bij AI Engineer volgt Francisco Javier Arceo een aanvraag via een client en een vLLM-server die de tools en de gespreksstatus beheert. De lezing bevat een demonstratie van Codex. Bron: https://www.youtube.com/watch?v=8qaJcrhTraA

**Ivan Leo beschrijft hoe hij het telkens opnieuw instellen van de context onderbrengt in herbruikbare tools.**

In zijn lezing bij AI Engineer laat de ingenieur van Google DeepMind zijn werkwijze in Antigravity zien. Het bepalen van doelen en de verificatie laat hij aan mensen over. Bron: https://www.youtube.com/watch?v=GURwzKssTnk

**Ingenieurs van Databricks demonstreren een codebeoordeling die kan uitmonden in een geteste reparatie.**

Bij AI Engineer laten Elise Gonzales en Bradford Chang zien hoe Omnigent werkt met GitHub Actions, instelbare beoordelingsregels en menselijke goedkeuring. Bron: https://www.youtube.com/watch?v=TqWEJhxcWzk

**De topman van Microsoft AI pleit voor Amerikaanse wetgeving volgend jaar.**

Bij Bloomberg Tech uit Mustafa Suleyman zijn zorgen over misleiding en beschrijft hij een strategie met goedkopere, gespecialiseerde modellen. Dit zijn de opvattingen en plannen van een marktpartij. Bron: https://www.youtube.com/watch?v=JQBUv2zvEIU

**Volgens Bloomberg overweegt Goldman Sachs minder beginnende medewerkers aan te nemen.**

Volgens het fragment van Bloomberg Tech zou het om een daling van minstens 10 procent gaan. Het uitgangsaantal ontbreekt. Goldman heeft geen dergelijk beleid aangekondigd. Bron: https://www.youtube.com/watch?v=rPQfWxO8dNY

**Bloomberg meldt dat de mediane huur in San Francisco in een jaar met 22 procent is gestegen.**

Sarah Holder schrijft bij Bloomberg This Weekend een deel van de stijging toe aan het vermogen dat met AI is vergaard. Het fragment geeft de interpretatie van de verslaggever over de oorzaak. Bron: https://www.youtube.com/watch?v=jbcH7crKutI

**The Cognitive Revolution onderzoekt agenten die met echt kapitaal werken.**

De aflevering bespreekt een experiment van Andon Labs waarin autonome modellen geen winst wisten te maken. Een bredere voorspelling over de economische waarde die AI naar zich toe zou trekken, komt van de analisten van wie de presentatoren het betoog bespreken. Bron: https://www.youtube.com/watch?v=11fgc9bbytM

**Yanis Varoufakis pleit voor andere eigendomsrechten op machines en gegevens.**

In zijn lezing voor het Institute of Art and Ideas houdt hij een politiek betoog over aanbevelingsalgoritmen en reclame. Bron: https://www.youtube.com/watch?v=tjHAQEyXVF4

**Aktuality.sk vraagt welke zakelijke beslissingen Slowaakse managers zouden moeten delegeren.**

Het Slowaakstalige fragment van Živé maakt onderscheid tussen een factuur verwerken en de directie adviseren. De beschrijving geeft geen cijfers over het gebruik. Bron: https://www.youtube.com/watch?v=ViFwfEhuyJw

**Jack Clark geeft de lezing die Anthropic voor nieuwe medewerkers houdt.**

In deze aflevering van Inside Anthropic beschrijft een medeoprichter hoe de organisatie in elkaar zit. De openbare beschrijving geeft weinig details over de lezing. Bron: https://www.youtube.com/watch?v=RgXOg5SzkWM

## In het kort

**AIR Research Lab meldt dat een campagne meer dan 400 repository’s bereikte.**

Het beveiligingsbedrijf telde op 10 december ongeveer 50 getroffen accounts en zegt dat het openbare zoekoverzicht onvolledig is. Het kon niet vaststellen welke informatie bij de uitvoerder van de campagne terechtkwam. De bevindingen zijn een momentopname. Bron: https://www.air.security/blog-posts/ai-hulud
