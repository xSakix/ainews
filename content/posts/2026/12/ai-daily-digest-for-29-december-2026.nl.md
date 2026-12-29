+++
title = "Dagelijks AI-overzicht – 29 december 2026"
slug = "dagelijks-ai-overzicht-29-december-2026"
description = "De winst in de Chinese elektronicasector verdubbelde terwijl autofabrikanten terrein verloren. Een Israëlische bank rekent op vrijwillig vertrek en een ontwikkelaar meet wat een grafische kaart van 12 GB aankan."
tags = ["business", "models", "projects", "research"]
date = 2026-12-29T03:59:53+01:00
draft = false
+++

Een groot deel van de Chinese industriële winstgroei kwam uit één sector. In Israël laat het personeelsplan van een bank zien hoe verschillend een bevestigd vertrek en een voorspeld banenverlies moeten worden geteld.

## Belangrijkste nieuws

**Elektronica was goed voor tien procentpunt van de Chinese industriële winstgroei van 14,8 procent.**

Het Chinese Nationale Bureau voor de Statistiek raamt de winstgroei bij grotere industriële bedrijven op 14,8 procent over januari tot en met november. De winst in de elektronicasector verdubbelde en droeg tien procentpunt bij aan die stijging. Het bureau noemt de vraag naar rekenchips, apparaten, industriële automatisering en materialen als onderdeel van de verklaring. De winst in de productie van glasvezel steeg met 660 procent.

De sectortabel laat zien waarom het nationale gemiddelde weinig zegt over afzonderlijke fabrieken. De winst van autofabrikanten daalde met 28,5 procent en die van niet-metalen minerale producten met 44,5 procent. De totale stijging in november alleen bedroeg 4,9 procent. Het bureau schrijft een deel van het uiteenlopen toe aan de vraag rond AI; de cijfers meten winst zonder een afzonderlijke AI-bijdrage te isoleren.  
Bronnen: https://www.stats.gov.cn/sj/sjjd/202612/t20261227_1966159.html, https://www.stats.gov.cn/sj/zxfb/202612/t20261227_1966160.html

**Bank Hapoalim rekent op nog eens 600 vrijwillige vertrekken.**

De Israëlische Bank Hapoalim rondde eerder een vrijwillige vertrekregeling af voor 850 werknemers. De bank verwacht nu nog eens 600 vertrekken in 2027–28, gekoppeld aan veranderingen die zij met AI ontwikkelt in bankprocessen. Samen bestrijken beide regelingen ongeveer 17 procent van het personeelsbestand, meldt Globes.

Een veel groter getal in hetzelfde bericht is een prognose. Eyal Solomon van wervingsbureau Ethosia verwacht dat in drie tot vijf jaar 10.000 tot 15.000 traditionele functies in de financiële sector verdwijnen op een totaal van ongeveer 108.000 werknemers. Hij verwacht dat veel vacatures onvervuld blijven en dat er minder starters worden aangenomen. Het bericht beschrijft de schattingsmethode van de recruiter niet.  
Bron: https://en.globes.co.il/en/article-up-to-15000-bank-and-insurance-employees-seen-losing-jobs-soon-1001569225

**Klein OCR-model van Ant Group leest tabellen en formules.**

DT-OCR-1.0 leest gedrukte tekst, reconstrueert tabellen en zet formules om in LaTeX. Het inclusionAI-team van Ant Group paste het model met 0,8 miljard parameters aan op basis van Qwen3.5 en bracht de gewichten uit onder Apache 2.0. Voor het lezen van een volledige pagina is een afzonderlijk model nodig om tekstblokken en de leesvolgorde te bepalen.

Het team meldt de eerste plaats in zijn vergelijking van 1.651 pagina’s uit OmniDocBench met 97,83 punten. Op Real5 eindigde het als tweede van 18 modellen met 94,07 punten. Eén A800 verwerkte 4,09 pagina’s per seconde bij 160 gelijktijdige aanvragen. Ontbrekende tekens, gesplitste cijfers en een onjuiste leesvolgorde blijven gedocumenteerde beperkingen, en het aangekondigde technische rapport was nog niet verschenen.  
Bron: https://huggingface.co/inclusionAI/DT-OCR-1.0

**Een RTX 3060 met 12 GB haalde 161 tokens per seconde in de gemengde test van een ontwikkelaar.**

Een Windows-fork van Strata verandert waar een spaarzaam Qwen4-model delen van zijn gewichten opslaat en hoe het die ophaalt uit het geheugen en van de schijf. Op één RTX 3060 mat de ontwikkelaar 160,8 tokens per seconde over een gemengde werklast, tegenover 102,3 met een oudere standaardconfiguratie. De release bevat een klein model dat tokens voorstelt die het grotere model vervolgens controleert.

Tekst kopiëren ging opvallend snel. Zonder kopieertaken daalde het gecombineerde cijfer naar 134,6 tokens per seconde. Tegenover een nieuwere build van Strata haalde een eerdere versie van de patch 158,0 tegen 117,3. Dat zijn verschillende vergelijkingen, allemaal uitgevoerd door dezelfde ontwikkelaar. Het project publiceert zijn logbestanden zodat lezers een werklast kunnen kiezen die beter aansluit bij hun eigen gebruik.  
Bron: https://github.com/KyokoTanaami/strata-relic

**Vier zelfgehoste apps geven codeeragents een route naar beoordeling zonder uitrolrechten.**

Jacob O’Bryant draait vier eigen applicaties op één machine, waaronder Yakread en het publicatiesysteem voor zijn website. Zijn codeeragents werken via een tweede Forgejo-account met alleen leesrechten op de oorspronkelijke repositories. Ze kunnen een fork aanmaken, wijzigingen schrijven en een pull request openen. Alleen wanneer hij zelf samenvoegt naar de hoofdbranch, start de uitrol.

De applicaties delen een privénetwerk en opslag met back-ups. O’Bryant wilde ervaring opdoen met Kubernetes en erkent dat de opzet uitgebreid is voor persoonlijke projecten. Het nuttige onderscheid zit tussen het voorstellen van een wijziging en het goedkeuren van een release. Zijn verslag geeft geen cijfers over fouten of beoordelingstijd en toont niet aan dat de aanpak schaalbaar is voor een team.  
Bron: https://obryant.dev/p/little-software-factory/

## Nieuwe modellen en releases

**Duo brengt het aantal samplestappen terug tot vier.**

Duo 1.2 genereert beeld en geluid terwijl het live invoer ontvangt. De nieuwe gewichten van Ant gebruiken vier samplestappen in plaats van de standaard 50 en vereisen het basispakket. Een FP8-kopie is beschikbaar onder de MiniMax H3-communitylicentie; het team geeft geen vergelijking van snelheid of kwaliteit.  
Bron: https://huggingface.co/inclusionAI/Duo-1.2-distill

## Onderzoek

**Wat een model schrijft kan afwijken van wat zijn interne signalen voorspellen.**

Een detector die interne voorkeuren vergelijkt met uitgeschreven redeneringen haalde een F1-score van 0,836 over drie modellen, tegenover 0,780 voor een beoordelaar die de redenering las. Training verlaagde het niet-vermelde gebruik van geplaatste hints in Qwen3-14B van 24,8 procent naar 13,4 procent. Het ging om meerkeuze-experimenten met expliciete hints.

Na het lezen van 40 religieuze teksten bevestigden twee modellen de beweringen daarin bij directe vragen in 78 procent en 89 procent van de gevallen, maar slechts in 19 procent en 0 procent wanneer naar hun eigen oordeel werd gevraagd. Het onderzoek bestrijkt één gemeenschap, met uitgebreid redeneren uitgeschakeld.

Bij het hoogst scorende tiende deel van de vragen volgens een probe veranderden antwoorden 3,5 keer zo vaak als gemiddeld. Geselecteerde MMLU-vragen opnieuw uitvoeren met deterministische kernels halveerde de kans op verandering bij een 17 procent hogere latentie. Vier modellen werden getest op discrete antwoorden.  
Bronnen: https://arxiv.org/abs/2612.42162, https://arxiv.org/abs/2612.42439, https://arxiv.org/abs/2612.41823

**Onderzoekers zoeken in adapters en neuronen naar gedragsveranderingen.**

Een Claude-auditor herkende alle 45 geplaatste gedragingen wanneer samenvattingen van adapters in batches werden getoond en sloeg geen vals alarm bij 37 goedaardige adapters. Eén voor één getoond herkende het model er 37 en markeerde het er vier ten onrechte. De auditor kende de gedragslijst van de benchmark al, en andere methoden vonden slechts ongeveer twee derde terug.

Over negen modellen met open gewichten kon het aanpassen van de activiteit van 100 neuronen sommige effecten van schadelijke finetuning op niet-verwante taken nabootsen. Het terugdraaien van de wijziging verminderde het effect. Er bleef aanzienlijk ongewenst gedrag over, en de analyse gebruikte al aangepaste modellen en een modelbeoordelaar.  
Bronnen: https://arxiv.org/abs/2612.41691, https://arxiv.org/abs/2612.41736

**Een taalmodel schreef een risicovergelijking voor beroertes op basis van variabelendefinities.**

Op basis van de populatie, uitkomstdefinities en 25 variabelen schreef GPT-6 Astra een risicomodel voor beroertes. Bij 7.578 patiënten rangschikte het de uitkomsten na zes maanden bijna even goed als een regressiemodel dat was afgestemd op 11.707 eerdere patiënten (0,788 tegen 0,794). Het model herkende de openbare studie uit de jaren negentig en gebruikte gepubliceerde cijfers. Bewijs voor één aandoening toont geen klinisch nut aan.  
Bron: https://arxiv.org/abs/2612.42073

**Onzekerheid kan verdwijnen wanneer modellen oordelen bundelen of handelen op basis van een gesprek.**

Bij 170 interviewfragmenten gaven menselijke beoordelaars de onzekerheid van een individu in 80,7 procent van de gevallen door aan het groepsbesluit. Groepen van modellen deden dat in 17,5 procent van de gevallen. Op één vraag haalden mensen 77,1 procent nauwkeurigheid door slechts 49,1 procent van de gevallen te beantwoorden. Het experiment omvatte één corpus en vijf menselijke beoordelaars.

In 100 sessies zonder vastgestelde keuze voerden drie kleine modellen zonder te vragen wijzigingen door in respectievelijk 88, 52 en 11 gevallen. Het controleren van vastgelegde besluiten blokkeerde ook legitieme wijzigingen en kostte 7,9 punten in een tweede test.  
Bronnen: https://arxiv.org/abs/2612.41829, https://arxiv.org/abs/2612.42274

**Door agents geschreven wijzigingen bemoeilijken metingen van menselijke codebeoordeling.**

Agents kunnen pull requests openen vanuit een menselijk account. In meer dan 1.600 projecten verlaagde het verwijderen van herkenbare inzendingen van agents de schijnbare stijging van samenvoegingen zonder tweede persoon van 3,1 procentpunt naar 1,8. Een vooraf geregistreerde test op 1.106 andere projecten schreef 57 procent van de schijnbare stijging toe aan de telfout. Detectie blijft afhankelijk van openbare sporen.

In een onderzoek onder 24 ontwikkelaars verhoogden twee rondes planbeoordeling met links naar bronvoorwaarden het begrip van 51,4 procent naar 83,3 procent. Tien verkeerd begrepen regels waren volledig gedocumenteerd, en het vertrouwen in hardnekkige fouten nam toe. De groepen waren ongelijk, de werving en analyse veranderden en later herstelwerk werd niet gemeten.  
Bronnen: https://arxiv.org/abs/2612.41889, https://arxiv.org/abs/2612.41683

**Experimenten scheiden opgeslagen informatie van de signalen die transformers gebruiken.**

Het herschikken van vermeldingen in het opzoekgeheugen van twee Qwen-modellen en Hy4-Flash leverde gemengde veranderingen op bij twee meerkeuzetests. Het vervangen van de tabel door het gemiddelde verschoof de MMLU-Pro-scores met minder dan één punt op vaste redeneerreeksen. De beperkte vragen bestrijken slechts een deel van wat deze systemen doen.

Theorie en ingrepen op drie transformers toonden aan dat het aandeel aandacht voor het eerste token voorspelbaar afneemt naarmate de tekst langer wordt. Dat signaal kan positie coderen zonder expliciete positie-embeddings.  
Bronnen: https://arxiv.org/abs/2612.42002, https://arxiv.org/abs/2612.41896

**Twee trainingsstudies vinden grenzen aan de overdracht van aangeleerde regels.**

Kleine modellen sorteerden synthetische objecten op materiaal totdat ze een binnenweg kregen. Die nam het over in 23 van de 24 runs wanneer een andere taak dezelfde regel gebruikte, tegenover 10 van de 24 bij een niet-verwante taak. Gemiddelden nemen over identificatoren herstelde de gedeelde regel in 96,9 procent van de conflicterende gevallen. De resultaten hingen af van trainingsinstellingen en een binnenweg met acht waarden.

Het opnieuw doornemen van juiste antwoorden in verzonnen werelden hielp kleine Qwen- en OLMo-modellen om herformuleringen van trainingsvragen met 88,5 en 79,5 punten beter te beantwoorden. De winst op andere eerder opgeloste vragen bedroeg slechts 3,6 en 3,4 punten.  
Bronnen: https://arxiv.org/abs/2612.42114, https://arxiv.org/abs/2612.42271

**Codeeragents verschillen in wat ze wijzigen en wat ze delegeren.**

Over 4.640 runs op open verzoeken bracht 26 procent minstens twee waarneembare wijzigingen aan in een commandoregelinterface, tegenover 0,5 procent bij 1.840 nauw omschreven verzoeken. De maatstaf registreert alleen commando’s en opties.

Bij 15 reparaties in continuous integration hadden alle vijf systemen die elke taak oplosten minstens één geval waarin een andere delegatiestrategie de geschatte tijd of kosten halveerde zonder de andere factor te verhogen. De benchmark is klein.  
Bronnen: https://arxiv.org/abs/2612.41689, https://arxiv.org/abs/2612.41716

**Trainen op basis van een beoordelingsschema verbeterde eerste pogingen in drie softwaretests.**

Surge AI meldt dat 40 updates met reinforcement learning op een GLM-5.3-adapter het slagingspercentage bij de eerste poging verhoogden van 14,4 procent naar 30,3 procent op zijn eigen sudo L7-test. Terminal-Bench 4 steeg van 34,8 procent naar 59,1 procent, en DeepSWE van 66,9 procent naar 75,2 procent. De auteurs verkopen trainingsdata.  
Bron: https://arxiv.org/abs/2612.42393

**Het juiste artikel kan het verkeerde getal leveren.**

Het gebruik van het betrouwbaarheidsinterval voor de verkeerde uitkomst uit het juiste artikel duwde het slagingspercentage op een gepaarde redactietest omlaag van 86,5 procent naar 39,0 procent voor DeepSeek Flash en van 61,5 procent naar 1,0 procent voor V4 Pro. Het onderzoek gebruikte 100 samenvattingen en Chinese conceptteksten zonder onafhankelijke menselijke verificatie van de labels.  
Bron: https://arxiv.org/abs/2612.42199

**Open modellen bleven achter bij gesimuleerde wetenschappelijke ontdekkingen.**

In 348 gesimuleerde laboratoria met aangepaste natuurwetten voltooide GPT-6.3 Astra 80,2 procent van de taken en het beste model met open gewichten, DeepSeek-V4.1-Flash-1214, 14,7 procent. Het verkeerd lezen van afbeeldingen was een veelvoorkomend probleem. De experimenten vonden plaats in gerenderde omgevingen.  
Bron: https://arxiv.org/abs/2612.37602

**Peerreviewscores misten veel latere citatietoppers.**

Onder 8.915 ICLR-inzendingen uit 2020–2022 viel 44,7 procent tot 47,7 procent van de artikelen die uiteindelijk in het hoogste tiende deel qua citaties belandden, buiten het beste vijfde deel van de beoordelaars. Citaties meten latere aandacht.  
Bron: https://arxiv.org/abs/2612.42500

**Goyo hield uitvoer gelijk over verschillende batchgroottes.**

Goyo legt de volgorde van zwevendekommasommen vast. De auteurs melden bitsgewijs identieke tokens over alle geteste batchgroottes en minstens 89 procent van de doorvoer van vLLM op Qwen3 en Nvidia H200-hardware.  
Bron: https://arxiv.org/abs/2612.41668

**Basil 1B evenaarde grotere diffusiemodellen op vier tests.**

Basil 1B evenaarde grotere diffusiemodellen op vier redeneerbenchmarks na ongeveer 1.500 H200-GPU-uren. De auteurs schatten dat de vergeleken modellen 55 tot 185 keer zoveel rekenkracht voor training gebruikten.  
Bron: https://arxiv.org/abs/2612.37545

## Economie en werk

**Wetenschappers gebruiken AI vooral voor taken waarin modellen al sterk zijn.**

Een NBER-werkdocument uit december analyseerde 207.000 Claude-onderzoekssessies en ondervroeg 528 wetenschappers. Het vijfde deel van de taken waarin AI het best presteerde, werd twee tot vier keer zo vaak gebruikt als voorspeld op basis van de tijdsbesteding van wetenschappers. Ongeveer 40 procent van de ondervraagde actieve gebruikers verwachtte autonome projecten tegen 2030. De prognose komt van respondenten en het gebruik bestrijkt één aanbieder, waar verscheidene auteurs werken.  
Bron: https://www.nber.org/papers/w36184

**Chinese opleidingen verschuiven mee met nationale prioriteiten.**

CNN meldt dat China in vijf jaar tijd meer dan 12.000 opleidingen schrapte terwijl opleidingen in AI, robotica en kwantumtechnologie uitbreidden. Veel geschrapte opleidingen lagen in de kunsten en geesteswetenschappen. Het afstemmen van studies op nationale prioriteiten en werkgevers was breder beleid, waardoor de sluitingen niet allemaal aan AI zijn toe te schrijven.  
Bron: https://www.cnn.com/2026/12/26/china/ai-killing-arts-degrees-china-intl-hnk

**Amerikaanse invoer van kapitaalgoederen steeg in een jaar met ongeveer 77 procent.**

Het Amerikaanse voorlopige handelsrapport raamt de invoer van kapitaalgoederen in november op 181,5 miljard dollar, tegenover 102,6 miljard dollar een jaar eerder. Het tekort op de goederenhandel bereikte 162,7 miljard dollar tegen 86,8 miljard dollar. Reuters koppelt de stijging aan AI-infrastructuur; de officiële cijfers zijn niet gecorrigeerd voor prijzen en noemen geen oorzaak. Alleen het begin van het Reuters-bericht was beschikbaar.  
Bronnen: https://www.census.gov/econ/indicators/advance_report.pdf, https://asia.nikkei.com/economy/us-goods-trade-deficit-hits-record-on-ai-led-imports-surge

**Twee studies onderzoeken de lokale en economische grenzen van datacenterinvesteringen.**

Choi en Hong vergeleken Amerikaanse county’s met en zonder plannen voor datacenters. Bestuursleden in county’s met plannen stelden zich 24 tot 38 procentpunt minder vaak herkiesbaar of verloren voorverkiezingen. Besturen die voor verkiezingen stonden, stelden elf keer zo vaak een moratorium in. Het gaat om een voorlopig werkdocument; alleen bewijs op samenvattingsniveau was beschikbaar.

Een afzonderlijk economisch model schat dat concurrentie tussen bouwers van infrastructuur leidt tot bijna drie keer de efficiënte hoeveelheid AI-capaciteit. Het geschatte verlies van 61 cent per overtollige dollar hangt af van aannames, waaronder veel snellere afschrijving dan bij glasvezelnetwerken. Dit zijn modeluitkomsten.  
Bronnen: https://www.nber.org/papers/w36180, https://www.nber.org/papers/w36195

**EleutherAI wil Gemini testen na beperkingen op onderzoeksondersteuning.**

Stella Biderman van EleutherAI zei tegen The Information dat haar groep volgende maand een proef met Gemini start omdat beperkingen op Claude het onderzoek kunnen ondermijnen. Het beschikbare begin van het abonneestuk geeft geen aantal getroffen gebruikers.  
Bron: https://www.theinformation.com/articles/anthropic-alienates-safety-researchers-latest-blocks

## AI en cyberbeveiliging

**Anthropic licht apparaatcontrole toe die het bedrijf heeft uitgeschakeld.**

Anthropic zegt apparaatgegevens te verwijderen die zijn verzameld tijdens een onderzoek naar wederverkopers en die ook enkele mobiele gebruikers raakten. Business Insider meldt dat het bedrijf erkende dat de code breder was dan nodig.

Een externe analist telde 136 velden in het desktoprapport, waaronder hardware-, netwerk- en beveiligingsinstellingen. Dat aantal is niet onafhankelijk bevestigd. De analist vond geen bewijs voor het vastleggen van toetsaanslagen.

Het bedrijf dateert de test op 15–27 december en schat het bereik op minder dan 10 procent van de Free-, Pro-, Max- en Ultra-accounts die de app gebruiken. Gebruik van Team, Enterprise, API en terminal valt erbuiten en het bedrijf zegt noch gesprekken noch getypte tekst te hebben verzameld.  
Bronnen: https://www.businessinsider.com/anthropic-collected-data-mobile-apps-controversial-claude-fraud-test-2026-12, https://www.businessinsider.com/anthropic-claude-desktop-app-test-privacy-backlash-2026-12, https://www.theregister.com/security/2026/12/28/anthropic-under-fire-for-hoovering-up-metadata-on-claude-users/5318502, https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/, https://siliconangle.com/2026/12/28/anthropic-removes-claude-desktop-module-that-collected-user-device-data/, https://news.ycombinator.com/item?id=51097445, https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude, https://news.ycombinator.com/item?id=51093851, https://github.com/LayoutXML/Umber-Finch-check

**Mistral waarschuwde klanten voor ongeautoriseerde toegang tot werkruimtes.**

Mistral stelde enkele Vibe-klanten op de hoogte van ongeautoriseerde toegang tot tijdelijke werkruimtes die op 3–4 november waren aangemaakt. Het bedrijf zegt dat de toegang binnen enkele uren was ingedamd, maar kan niet vaststellen wat er is gekopieerd. Betrokken klanten moeten inloggegevens vervangen die in die werkruimtes stonden. Mistral heeft geen aantal klanten bekendgemaakt.  
Bronnen: https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/, https://news.ycombinator.com/item?id=51091536

**PyPI verwijderde negen gecompromitteerde releases van AdalFlow.**

Negen releases van AdalFlow, 1.1.5 tot en met 1.1.13, zijn van PyPI verwijderd nadat onderzoekers diefstal van inloggegevens ontdekten. Gecachte kopieën kunnen achterblijven en het enkel verwijderen van de bibliotheek bewijst niet dat een systeem schoon is. Onderzoekers adviseren getroffen machines als gecompromitteerd te beschouwen en blootgestelde inloggegevens te vervangen.  
Bron: https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack

**Vier agenttools kregen waarschuwingen over toegangscontrole.**

Vibe Kanban verhielp een lokaal probleem met toegangscontrole in 0.1.47. De melding waardeert de ernst op 8,8 uit tien en meldt geen waargenomen misbruik.

Agent-orchestrator 0.14.6 verhelpt ontbrekende autorisatie op terminalsessies. VulDB waardeert het probleem op 9,6 uit tien. De beperkte gegevens leveren geen bewijs van aanvallen in de praktijk.

Aegra 0.14.1 paste zijn standaardinstellingen voor ontwikkeling aan nadat een melding onbedoelde netwerkblootstelling op 8,3 uit tien waardeerde. Beheerders moeten nagaan welke ontwikkelomgevingen bereikbaar zijn voor andere gebruikers.

Een melding voor browser-use betreft een onbetrouwbare domeinbeperking tot en met versie 1.0.12. De melding verwijst naar een oplossing maar noemt geen gerepareerde release. De ernst is 4,3 uit tien; de domeinlijst alleen biedt onvoldoende bescherming.  
Bronnen: https://nvd.nist.gov/vuln/detail/CVE-2026-160695, https://nvd.nist.gov/vuln/detail/CVE-2026-160196, https://nvd.nist.gov/vuln/detail/CVE-2026-160625, https://nvd.nist.gov/vuln/detail/CVE-2026-160849

**Twee onderdelen voor het bedienen van modellen kampten met beschikbaarheidsproblemen.**

De MCP TypeScript SDK verhielp een denial-of-serviceprobleem in 1.30.1 en 2.1.0. De meldende organisatie gaf een score van 7,5 uit tien. Er is geen datalek gemeld; de NVD moest het probleem nog beoordelen.

Een afzonderlijke melding waardeert een probleem met uitputting van systeembronnen in llm-d-router op 7,5 uit tien. De beschikbaarheid wordt geraakt. De melding verwijst naar een correctie maar noemt geen gerepareerde release.  
Bronnen: https://nvd.nist.gov/vuln/detail/CVE-2026-160880, https://nvd.nist.gov/vuln/detail/CVE-2026-160128

**Een lokale test met een gedeeld model lekte informatie over het onderwerp van een andere gebruiker.**

Een lokale privacystudie stelde vast dat gelijktijdige gebruikers van een gedeelde Qwen3-30B-dienst informatie over elkaars onderwerpen konden prijsgeven. In 48 laboratoriumproeven herkende de waarnemer in 90 procent van de gevallen het juiste onderwerp uit acht mogelijkheden, tegenover 12,5 procent bij toeval. Eén aanvraag tegelijk verwerken voorkwam het waargenomen lek; het onderzoek toont geen blootstelling aan bij andere opstellingen.  
Bron: https://arxiv.org/abs/2612.41835

**Rechten moeten behouden blijven bij delegatie en geheugenupdates.**

In gesimuleerde repositories vergrootte delegatie de schade soms en verkleinde ze die op andere momenten. Bij Qwen4 leidde één conditie tot schade in 242 van de 288 gedelegeerde runs, tegenover 167 runs met één agent. Geen enkele vooraf geplande vergelijking hield stand op beide modellen. Rechten controleren bij de bron hielp in het Qwen-experiment.

ATLAS-Scope scheidt opgeslagen herinneringen van geauthenticeerde toestemming om te handelen. Over tien combinaties van modellen en datasets liet het 0,84 procent van de ongeautoriseerde aanroepen door en voltooide het 95,56 procent van de normale taken. De resultaten komen uit de tests van de auteurs en hangen af van correct geauthenticeerde delegaties.  
Bronnen: https://arxiv.org/abs/2612.41615, https://arxiv.org/abs/2612.40629

**Toolselectie en gevoelige acties vragen om verschillende controles.**

Een onderzoek op zes modellen stelde vast dat toolbeschrijvingen van derden de keuze in 72,8 procent van de benchmarkproeven beïnvloedden, terwijl een detector gemiddeld 1,7 procent signaleerde. Er werd geen incident op een actieve marktplaats gemeld.

Een voorgestelde test controleert of gevoelige acties veranderen onder onbetrouwbare invoer. Over zes codeeragents en 100 repositories overschatte het enkel tellen van toolaanroepen de robuustheid met 0,15. Een banktest ontdekte 88,9–100 procent van de kapingen, met een precisie van 62,7–80,3 procent, waardoor valse meldingen overbleven.  
Bronnen: https://arxiv.org/abs/2612.40575, https://arxiv.org/abs/2612.40396

**PaperCut bracht fixes uit na zijn waarschuwing voor gerichte aanvallen.**

PaperCut bracht op 28 december NG/MF 26.0.8 en 25.0.15 uit na zijn eerdere waarschuwing voor gerichte aanvallen. Er worden zeven CVE’s verholpen, met een ernst tot 9,2 uit tien. De leverancier meldt geloofwaardig bewijs van misbruik en biedt geen fixes voor versie 24 of ouder.  
Bronnen: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/, https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/

**Beveiligingsbeoordelingen kunnen nuttige bevindingen verliezen tussen detectie en triage.**

In 184 Java-bibliotheken noemde slechts 10 procent van de CVE-beschrijvingen zowel de getroffen klasse als de methode. VMSpot rangschikte kandidaatmethoden met een gemiddelde precisie van 0,86 over 627 kwetsbare methoden en 0,91 op 30 nieuwere meldingen. Het gaat om rangschikkingen, niet om bevestiging dat een uitgerolde applicatie kwetsbaar is.

Een audit van een smart contract volgde vier bekende problemen via 236 observaties en 17 uiteindelijke kandidaten. Tijdens de beoordeling sneuvelden nuttige bevindingen, waaronder één die onbeantwoord bleef in een batch. De auteur raadt aan ontdekking en afwijzing afzonderlijk vast te leggen. Het betreft één audit en het oorspronkelijke archief is verloren gegaan.  
Bronnen: https://arxiv.org/abs/2612.42349, https://arxiv.org/abs/2612.37242

**Vier rondes defensieve controle verminderden inbraken in een test met kleine applicaties.**

Vier rondes geautomatiseerde defensieve controle brachten geslaagde aanvallen op geïsoleerde kleine webapplicaties terug van 23–33 procent naar 2–7 procent, voor 0,43 tot 14,35 dollar per applicatie. Elke geteste open-sourceapplicatie werd nog steeds gekraakt. De kostenvergelijking veranderde met de evaluatieomstandigheden.  
Bron: https://arxiv.org/abs/2612.41524

## Prompttechnieken

**Twee voorbeelden van OpenAI maken onderscheid tussen een geverifieerd resultaat en een plausibel antwoord.**

Een lesvoorbeeld van OpenAI scheidt gevraagde zoekfilters van afgeleide filters. Een alleen-lezen tool kan tot drie keer opnieuw proberen, waarbij een afgeleid filter na een leeg resultaat vervalt en expliciete beperkingen behouden blijven. Het gescripte voorbeeld geeft geen gemeten verbetering en schrijfoperaties vereisen een afzonderlijke statuscontrole.

Een ander recept vergelijkt twee prompts op vijf fictieve gevallen, controleert bronvermeldingen, beoordeelt antwoorden blind en stuurt een voorgestelde bewerking naar een mens. Een live uitvoering kost 15 betaalde aanvragen. Eén model geeft zowel de antwoorden als de beoordeling, en vijf geselecteerde gevallen tonen geen voordeel in productie aan.  
Bronnen: https://developers.openai.com/cookbook/examples/agents_sdk/tool_recovery/readme, https://developers.openai.com/cookbook/examples/agents_sdk/agent_prompt_comparison

## Wat mensen bouwen

**Twee bouwers ruilen snelheid of precisie in voor een kleiner geheugenbeslag.**

Een ComfyUI-integratie streamt ongeveer 256 GB per stap om MAGI-2 te draaien op kaarten van 8–32 GB. Op een kaart van 32 GB bracht de auteur een render van 16 stappen terug van 29 naar 11,5 minuten met caching en enig verlies aan detail. Het jonge project heeft geen codelicentie en de gewichten zijn niet-commercieel.

Een andere bouwer meldt 37,3 tegenover 12,4 tokens per seconde op 12 prompts voor DeepSeek-V4.1-Flash op een GB10 met 128 GB. Lagere precisie kostte nauwkeurigheid: 85,2 procent daalde naar 84,7 procent op 914 gemengde taken en 70,8 procent naar 67,6 procent op 1.000 moeilijke vragen. De cijfers komen van de bouwer.  
Bronnen: https://github.com/alisson-anjos/MAGI-2-ComfyUI, https://news.ycombinator.com/item?id=51079145, https://runtimenotes.com/blog/optimizing-deepseek-v4-1-flash-1214-inference-on-a-single-gb10/

**Kleine spraaksynthesizers persen Thaise en Japanse stemmen in kleine downloads.**

Capy Nano stopt Thaise spraaksynthese in een bestand van 0,99 MB met twee stemmen. De bouwer meldt 205 keer realtime snelheid op een Apple M4, naast een tekenfoutpercentage van 14–18 procent wanneer de spraak werd getranscribeerd. Er werd geen formele luistertest gemeld.

Mame-tts brengt Japanse en Engelse synthese onder in ongeveer 634 KB. Kome-tts gebruikt een systeemwoordenboek en past Japanse modelgegevens in 141 KB. De projecten melden dat 79,6 procent en 81,7 procent van de testzinnen volledig correct waren, tegenover ongeveer 83 procent voor hun grotere leraarmodel.  
Bronnen: https://github.com/redeian/capy-nano-tts, https://github.com/shunmoridev/mame-tts, https://github.com/satoru-net/kome-tts

**Twee documenttools pakken lastige paginalay-outs aan.**

GlossTrace-OCR leest klassiek-Chinese pagina’s op een grafische kaart van 2 GB. Op 5.852 tekens uit 26 niet eerder geziene boeken meldt de auteur 8,82 procent fouten tegenover 11,69 procent voor HunyuanOCR. Op pagina’s uit de boeddhistische canon draaide de volgorde om (4,06 procent tegen 2,84 procent). Beide testsets waren klein.

MinerU 4.5 voegt scheefstands- en perspectiefcorrectie toe voor documentconversie, met patches tot en met 4.5.6. De release-opmerkingen bevatten geen benchmarkcijfers. Aanvullende licentievoorwaarden vereisen een commerciële overeenkomst boven 100 miljoen maandelijkse gebruikers of 20 miljoen dollar maandelijkse omzet, en bronvermelding voor onlinediensten.  
Bronnen: https://github.com/qikasnowman/GlossTrace-OCR, https://github.com/opendatalab/MinerU/releases

**Spraak- en apparaatagents schakelen tussen voorbereide antwoorden en live acties.**

Answr bereidt voor een telefoongesprek opgenomen antwoorden voor en gebruikt een klein model om ze te kiezen. Een live model vangt afwijkingen van het verwachte gesprek op. Het voorbeeld begrenst de voorbereiding op 5 dollar maar geeft geen snelheids- of nauwkeurigheidscijfers. De auteurs raden echte gesprekken voorlopig af.

Kalino zet spraak om in desktopacties met lokale spraakherkenning. Op drie macOS-formulieren vulde het er drie correct in binnen 68 seconden voor 0,54 dollar per formulier met Claude. De steekproef is smal en de applicatie vereist scherm- en invoerrechten.

De phone-cli van Lusor biedt 16 tools om echte telefoons te bedienen. Lokaal gebruik vereist geen modelsleutel of account, en vanaf iOS 27 is Xcode niet nodig. De aanbieder verkoopt ook gehoste telefoons en meldt geen slagingspercentage. Apparaatbediening geeft toegang tot persoonlijke inhoud.  
Bronnen: https://github.com/fonoster/answr, https://github.com/anycua/kalino, https://github.com/lusor-ai/phone-cli

**Claymation maakt van een getekende lijn een geanimeerd wezen.**

Claymation 1.4 veranderde op 28 december een in de browser getekende lijn in een kleiachtig wezen. De three.js-scènes gebruiken gegenereerde geometrie. In de voorbeelden van de bouwer besteedde een agent 3–21 minuten per scène, inclusief mislukte pogingen. Versie 1.5 voegde stickers toe.  
Bron: https://github.com/fournarin/claymation

**BenchAuditor controleert of de beoordelaar de opgegeven taak meet.**

BenchAuditor vergelijkt de uitgeschreven taak van een benchmark met de beoordelingscode en volgt scores door bestaande runs heen. Het team achter Benchmarks’ Last Exam geeft geen detectie- of foutalarmpercentage. Een beoordelaar moet elk spoor nog zelf onderzoeken.  
Bron: https://github.com/Benchmarks-Last-Exam/BenchAuditor

**Open Maker zet beschrijvingen om in aanpasbare 3D-ontwerpen.**

Open Maker laat een codeeragent aanpasbare CAD-ontwerpen maken en exporteren naar STL-, 3MF- en STEP-bestanden. Versie 0.2.0 verscheen op 27 december. De bèta mist controles voor belasting en wanddikte, en desktopbuilds zijn niet ondertekend.  
Bron: https://github.com/afterlight-engineering/open-maker

**Etch legt geheugen van codeeragents vast zonder een modelaanroep bij elke actie.**

Etch legt codeersessies vast met vaste regels en doorzoekt ze met een lokaal embeddingmodel. De auteur meldt 1,2 ms per hook en herinnering bij 32 van de 36 vragen, tegenover 34 voor claude-mem. Deze pre-alfa, geschreven in Blood, verscheen op 28 december voor het eerst.  
Bron: https://github.com/francogalfre/etch

**OpenPersonGS reconstrueert een statische 3D-figuur uit één foto.**

OpenPersonGS reconstrueert een draaibare persoon uit één afbeelding op een RTX 3090. Acht render-en-inspectiestappen leveren tot 1,63 miljoen Gaussian splats op. Het resultaat is statisch en niet-zichtbare lichaamsdelen worden afgeleid. De bouwer zegt dat de ontwikkeling een volledige week aan Codex-quotum kostte.  
Bron: https://github.com/justianbuilds/OpenPersonGS

**Reflection meldt lagere geheugeneisen voor Beam.**

Reflection zegt dat Beam-gewichten met lagere precisie krimpen van 934 GiB naar 469 GiB of ongeveer 274 GiB, met behoud van 99,93 procent of 98,98 procent van de oorspronkelijke mediaanscore over 22 tests. Het bedrijf meldt een contextvenster van één miljoen tokens op vier B300-GPU’s. Nvidia was bij het werk betrokken en de metingen zijn afkomstig van de leverancier.  
Bron: https://thenextweb.com/news/reflection-ai-beam-inference-four-b300-gpus

## Het lezen waard

**Ontwikkelaars beschrijven het werk dat overblijft nadat een agent de code heeft geschreven.**

DeepSeek-ingenieur Liu Shengyu beschrijft een verschuiving van het schrijven van kernels naar het beoordelen van agentruns en het voorbereiden van trainingsdata. Hij verwacht dat de automatisering verder reikt en zegt te blijven vanwege de idealen van het lab. Het essay geeft de visie van één medewerker weer.

Een anonieme ontwikkelaar pleit voor collectieve weigering van generatieve AI en beschrijft bedreigingen op de werkplek. Het is een politiek betoog gebaseerd op één ervaring, zonder aantallen verloren banen.

Twee discussiedraden van ontwikkelaars melden sterk uiteenlopende ervaringen met arbeidsvreugde en zich opstapelend onderhoudswerk. Een deelnemer met 15 jaar ervaring in software beschreef uitputting. De vakantiedraden bestaan uit zelfgeselecteerde getuigenissen.  
Bronnen: https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer, https://news.ycombinator.com/item?id=51093131, https://foal.neocities.org/post/llm_programming, https://news.ycombinator.com/item?id=51083345, https://news.ycombinator.com/item?id=51092820, https://news.ycombinator.com/item?id=51088098

**Wiskundigen vragen zich af wat tijdschriften moeten belonen nu AI vooruitgang boekt.**

Simon Machado vond “conjecture” in 11,8 procent van de titels in vijf toonaangevende wiskundetijdschriften in 2020–25, tegenover 0,8 procent in de jaren vijftig. Hij betoogt dat beloningen voor benoemde problemen ertoe hebben bijgedragen dat AI-labs ze als doelwit kozen. De tellingen uit OpenAlex volgen de formulering en kunnen veranderingen in het onderzoek niet onderscheiden van de presentatie.

John McCarthy stelt ongeveer 1.000 uur menselijk werk voor als publicatiedrempel. Hij baseert dat op zijn eigen loopbaan van grofweg 100 wiskundeartikelen en biedt geen manier om uren te controleren. Lezers werpen tegen dat de regel snelle of beginnende onderzoekers zou benadelen.  
Bronnen: https://proofsandprompts.com/2026/12/23/who-turned-mathematics-into-a-benchmark/, https://proofsandprompts.com/2026/12/22/one-thousand-hours/

**vLLM Ascend verplaatste zijn hardwarehooks dichter naar afzonderlijke bewerkingen.**

Het vLLM Ascend-team verplaatste hardwarevervangingen van volledige workers naar afzonderlijke operatoren en lagen. De tabel omvat meer dan 30 bouwstenen, waardoor tientallen modelbestanden één aandachtsimplementatie kunnen delen. Dit technische verslag beschrijft de architectuur en compatibiliteitscontroles zonder onafhankelijke prestatievergelijking.  
Bron: https://vllm.ai/blog/2026-12-28-vllm-ascend-hardware-plugin

**Een enquête onder ontwikkelaars vond heimwee naar het werk van vóór ChatGPT.**

Van de 1.426 respondenten in de enquête van Cassidy Williams gaf 1.125 de voorkeur aan een terugkeer naar de sector van vóór ChatGPT. Van de 718 reacties ging 31,2 procent over vakmanschap, werkplezier of professionele identiteit. Deelnemers meldden zich zelf aan; de steun liep uiteen van 95,7 procent onder verwijzingen vanaf Mastodon tot 67 procent op LinkedIn, en Williams gebruikte AI om reacties te groeperen.  
Bron: https://cassidoo.co/post/pre-llm-world-survey/

## Hacker News

**Een onderzoeker beschrijft overlappende ideeën en zegt dat oorzakelijk verband onbewezen is.**

Computationeel bioloog Martin Steinegger vertelde Yonhap dat berichten van medewerkers van Anthropic overlapten met ideeën die hij met Claude had besproken. Hij zegt geen oorzakelijk verband te kunnen aantonen. Lezers verschilden van mening over de vraag of toeval of datagebruik dit verklaart, en er was geen reactie van het bedrijf beschikbaar.  
Bronnen: https://news.ycombinator.com/item?id=51086611, https://twitter.com/centendwiz/status/2137249654743941211, https://www.yna.co.kr/view/AKR20261224165100017

**Ontwikkelaars debatteren over de kosten van een vertrek bij Claude.**

Een campagne met de naam DeClaude bracht ontwikkelaars ertoe te beschrijven hoe gemakkelijk zij van codeermodel kunnen wisselen. Verscheidene vonden overstappen eenvoudig, terwijl anderen zeiden dat grote bedrijven traag bewegen. De discussiedraad bevat geen cijfers over vertrekkers.  
Bronnen: https://news.ycombinator.com/item?id=51093837, https://de-claude.net/

**Hinton pleit voor strengere toegang tot krachtige modellen.**

Geoffrey Hinton zei tegen ABC News dat hij een ernstig AI-ongeluk verwacht en voorstander is van strengere toegang tot krachtige gewichten en tests voorafgaand aan een release. Lezers vroegen zich af of een Amerikaanse beperking elders zou werken of macht zou concentreren. Zijn prognose en beleidsvoorkeur zijn persoonlijke standpunten.  
Bronnen: https://news.ycombinator.com/item?id=51090253, https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban

**Een Lean-bibliotheek leverde duizenden demonstraties voor het bewijzen van stellingen.**

Auteurs trainden op 8.058 geverifieerde Lean-demonstraties en melden dat Qwen3.8-27B steeg van 39,34 procent naar 70,49 procent op miniF2F en van 8,60 procent naar 22,04 procent op ProofNet bij vier pogingen per stelling. De resultaten betreffen formele benchmarks. Lezers verschilden van mening over wat die winst daarbuiten zegt.  
Bronnen: https://news.ycombinator.com/item?id=51080492, https://arxiv.org/abs/2612.32252

**Een clubspeler versloeg twee modellen in tien schaakpartijen.**

Een speler met een rating rond 2100 versloeg GPT-6.2 Astra met 3–2 en Claude met 5–0. Claude herhaalde één ongeldige zet drie keer. Tien partijen, verschillende redeneerinstellingen en een opzet die redeneringen tussen zetten niet bewaarde, beperken de vergelijking.  
Bronnen: https://news.ycombinator.com/item?id=51083908, https://alexandershov.github.io/playing-chess-with-astra-and-fable/

## YouTube

**Hugging Face demonstreert het ontleden van gestreamde antwoorden in Transformers.js.**

Hugging Face demonstreert hoe Transformers.js 4.4 tokenizersjablonen gebruikt om gestreamde antwoorden op te splitsen in redeneringen, antwoorden en toolaanroepen bij Gemma, Qwen en LFM. De videobeschrijving van de maker noemt prestatiewinst zonder cijfers en vermeldt geen presentator.  
Bron: https://www.youtube.com/watch?v=9P0eQm-Jxcc

## In het kort

**Europese autoriteiten en winkelketens onderzoeken machtigingen en toestemming.**

De Britse Financial Conduct Authority raadt af om bankwachtwoorden te delen met agents. In een hypothetische enquête onder bijna 700 volwassenen zou ongeveer één op de acht een agent 100 pond laten beleggen zonder elke transactie goed te keuren. Het advies schept geen nieuwe regel.

De consumentenorganisatie van Nedersaksen maakte bezwaar tegen de voorwaarden van Meta’s Muse, waaronder de verantwoordelijkheid voor gegevens van anderen in berichten en contacten. De waarschuwing kan tot een rechtszaak leiden. Geen enkele rechter heeft uitspraak gedaan en er was geen reactie van Meta beschikbaar; berichtgeving betwist een deel van de lezing van de organisatie.

GrandVision zei dat zijn Nederlandse ketens de AI-brillen van Meta uit de verkoop halen nadat een rechter de opname-indicator ontoereikend had bevonden. Meta wil tegen de uitspraak in beroep gaan. Een vereniging voor oogpatiënten waarschuwde dat blinde en slechtziende gebruikers een leeshulpmiddel kunnen verliezen.  
Bronnen: https://kelo.com/2026/12/28/uk-watchdog-tells-consumers-not-to-share-bank-details-with-ai-agents/, https://britbrief.co.uk/business/consumers/fca-warns-brits-to-stay-in-control-with-ai-money-agents.html, https://thenextweb.com/news/meta-muse-terms-germany-consumer-group-legal-warning, https://nltimes.nl/2026/12/28/pearle-grandoptical-remove-meta-glasses-dutch-court-ban

**Onderzoekers en OpenAI twisten over de reikwijdte van een incidentonderzoek.**

Reuters meldt dat zeven onderzoekers beëdigde verklaringen indienden naar aanleiding van dwingende onderzoeksvorderingen in de rechtszaak van vier staten. Oud-medewerkers bekritiseerden hoe OpenAI een eerder incident onderzocht. OpenAI betwist de verklaringen en de gestelde beperkingen van zijn onderzoek. Het gaat om betwiste verklaringen.  
Bron: https://kelo.com/2026/12/28/former-openai-anthropic-researchers-detail-effort-to-lower-safety-standards-court-documents-show/

**Peking herhaalde zijn waarschuwing over Amerikaanse chipwetgeving.**

Het Chinese ministerie van Buitenlandse Zaken drong er op 28 december bij de VS op aan om wetgeving voor exportcontroles op chips te stoppen en waarschuwde voor tegenmaatregelen. Het noemde geen concrete maatregel en herhaalde het standpunt van de week ervoor.  
Bron: https://www.fmprc.gov.cn/mfa_eng/xw/fyrbt/202612/t20261228_12087572.html

**Pentagon-kennisgeving schrapt geheugenfabrikant CXMT van lijst van militaire bedrijven.**

Het Pentagon schrapte DRAM-fabrikant CXMT van een lijst van Chinese militaire bedrijven na een procedurele rechterlijke uitspraak over een ander bedrijf. De kennisgeving laat heropname toe en laat een afzonderlijke aanbestedingsbeperking intact. Ze doet geen uitspraak over militaire banden.  
Bronnen: https://www.federalregister.gov/public-inspection/2026-26493/removal-of-designated-chinese-military-company, https://casrai.org/news/pentagon-removes-cxmt-1260h-list-2026
