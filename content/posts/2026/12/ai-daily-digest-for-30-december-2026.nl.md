+++
title = "Dagelijks AI-overzicht – 30 december 2026"
slug = "dagelijks-ai-overzicht-30-december-2026"
description = "Amerikaanse werknemers beschrijven welke plek AI in hun werkdag inneemt. Reed meldt minder vacatures voor pas afgestudeerden, en OpenBMB publiceert gewichten voor een model dat blijft luisteren terwijl zijn tools draaien."
tags = ["business", "models", "projects", "research"]
date = 2026-12-30T04:03:49+01:00
draft = false
+++

Een enquête onder Amerikaanse werknemers telde de taken die mensen aan AI overlaten. Een Brits wervingsbureau telde de banen die het aan pas afgestudeerden aanbood. De twee metingen laten verschillende kanten zien van een veranderende arbeidsmarkt.

## Belangrijkste nieuws

**Werknemers gebruiken AI voor een kleiner deel van hun werk dan adoptiecijfers suggereren.**

Twee economen vroegen Amerikaanse werknemers eerst hun baan te beschrijven en daarna bij welke taken AI betrokken was. Een AI-interviewer sprak in september en oktober met 769 mensen. Een taalmodel classificeerde hun antwoorden vervolgens taak voor taak. Mensen tellen en taken tellen gaven heel verschillende beelden: 51 procent meldde AI te gebruiken bij minstens één kerntaak, maar die gebruikers pasten het gemiddeld toe op 27 procent van hun kerntaken.

Voor velen betekende het gebruik van een model dat zij ondersteuning kregen terwijl zij zelf verantwoordelijk bleven voor het resultaat. Onder AI-gebruikers beschreef slechts 3,5 procent ook maar één kerntaak die AI volledig zelfstandig uitvoerde. Werknemers noemden tijds- en moeitebesparing, hogere kwaliteit en het kunnen doen van dingen die anders niet mogelijk waren. De auteurs wierven online en wogen de steekproef op de Amerikaanse werkgelegenheid. De preprint meet wat werknemers over hun werk zeiden. Het onderzoek observeerde hun schermen niet en stelde niet vast hoeveel banen werkgevers zouden kunnen automatiseren.  
Bron: https://arxiv.org/abs/2612.42986

**Vacatures voor pas afgestudeerden op de Britse site van Reed daalden in vier jaar van 180.000 naar 40.000.**

James Reed vertelde aan de Guardian dat de daling vooral zichtbaar is in programmeren en gegevensinvoer. Voor een pas afgestudeerde die via zijn wervingsbedrijf een eerste baan zoekt, wijst het cijfer op een flinke krimp van de daar geadverteerde kansen.

Reed schrijft een deel van de daling toe aan werkgevers die AI inzetten en noemt ook hogere belastingen als druk op het aannemen van personeel. Zijn cijfers tellen advertenties op één enkele website. Ze kunnen niet aantonen hoeveel functies naar andere wervingskanalen verschoven, hoeveel vacatures zijn vervuld of hoe groot de daling zonder AI was geweest.  
Bronnen: https://www.theguardian.com/technology/2026/dec/29/uk-jobs-being-devoured-by-ai-says-boss-of-recruitment-firm-reed, https://news.ycombinator.com/item?id=51101734

**OpenBMB publiceerde gewichten voor een model dat blijft luisteren terwijl tools draaien.**

MiniCPM-o 5.5 kan live video en audio ontvangen, spreken en een tool aanroepen zonder het gesprek te onderbreken totdat de tool terugkeert. De nieuwe release biedt downloadbare gewichten onder Apache 2.0, na eerdere API-toegang. OpenBMB meldt het geheugengebruik met kwantisatie en geheugenoptimalisaties te hebben teruggebracht van 42,4 naar 7,58 GiB, genoeg voor een demonstratie op een M4 iPad.

In de tests van het lab daalde het 95e percentiel van de beslissingslatentie van 2,28 naar 0,88 seconde. Het rapporteerde 60,0 punten op Full-Duplex-Bench v3 tegenover 59,0 voor Gemini 4 Live. Vergelijkingen hangen af van de test en de modelversie: een afzonderlijk resultaat gebruikte GPT-Live-1 in plaats van 1.2. Het optionele draftmodel versnelt alleen tekst en beeld. De cijfers komen van het lab.  
Bron: https://huggingface.co/openbmb/MiniCPM-o-5_5

**Marlin-4B paste in 2,6 GB en versloeg een 24B-model nipt op zes tests.**

Konstantinos en Gregory Sarantinos geven een model met herhaalde lussen toegang tot tussenliggende toestanden uit zijn eigen berekening. Na een korte finetuning fungeren die toestanden als extra geheugen zonder geleerde parameters toe te voegen. De ontwikkelaars publiceerden code, gewichten en een paper, en maten voor het kleinere model 114,9 tokens per seconde op een Apple M4 Max.

De vergelijkingstabel plaatst een belangrijke kanttekening bij de kop uit de gemeenschap. Marlin behaalde gemiddeld 66,0 procent op zes examens, net voor Devstral Small 2 met 65,1 procent. Gemma 4 12B haalde gemiddeld 78,0 procent en Qwen3.5-9B bereikte 68,8 procent. De auteurs maten al deze modellen zelf. Wie het model lokaal wil draaien, kan de gekwantiseerde build van 2,6 GB los beoordelen van claims over welke grotere modellen het verslaat.  
Bronnen: https://github.com/simeronAI/marlin, https://arxiv.org/abs/2612.39723, https://news.ycombinator.com/item?id=51105330, https://huggingface.co/SimeronAI/Marlin-4B

**Hele sessies inplannen bracht het eerste token 5,58 seconde naar voren.**

Het vLLM-Router-team speelde 128 gelijktijdige agentsessies opnieuw af op 16 Nvidia H20-GPU’s. Verzoeken troffen regelmatig een gecachete kopie van het voorafgaande gesprek aan. Toch moesten ze wachten op een drukke server voordat het model begon te antwoorden. Vervolgverzoeken naar de server met hun geschiedenis sturen bespaarde rekenwerk, maar concentreerde de wachtrij.

Een planner die hele sessies toelaat, pauzeert en hervat, verlaagde de gemiddelde tijd tot het eerste token van 21,23 naar 15,65 seconde. Cachetreffers bleven rond de 95 procent. De gemiddelde tijd tot het einde van het antwoord verbeterde met slechts 1,71 procent, en de uitvoersnelheid steeg met 0,14 procent. Dit zijn metingen van het team op een experimentele versie met wijzigingen aan de workers, vergeleken met versie 0.1.15.  
Bron: https://vllm.ai/blog/2026-12-28-vllm-router-agent-aware-scheduling

## Nieuwe modellen en releases

**LLaDA3.0-Live geeft tijdens het spreken werk door aan een achtergrondagent.**

Het spraakmodel van Ant activeert in zijn taalcomponent 1,3 miljard parameters per token. Het lab meldt een reactie 990 ms nadat een onderbreking eindigt en 53 procent succes bij de eerste poging voor het delegeren van taken. Het waarschuwt voor fouten bij namen, getallen en onderbrekingen. Applicaties moeten zelf tools aanleveren en autorisatie afdwingen.  
Bronnen: https://arxiv.org/abs/2612.44721, https://huggingface.co/inclusionAI/LLaDA3.0-Live

**Sand AI publiceerde de volledige gewichten van MAGI-2.**

Het 482B-model genereert 540p- of 720p-video met stereogeluid. Alleen de transformer neemt al ongeveer 965 GB in beslag. De referentieopstelling gebruikt acht GPU’s met elk ongeveer 240 GB. De modelkaart bevat geen kwaliteitsbenchmark, en commerciële organisaties hebben zelfs voor interne evaluatie schriftelijke toestemming nodig. De nieuwe release betreft de gewichten van het lab zelf, na een eerdere port uit de gemeenschap.  
Bron: https://huggingface.co/sand-ai/MAGI-2

**LLM-jp publiceerde een tweetalig wetenschappelijk redeneermodel.**

Het 8B-model werd getraind op nog eens 150 miljard tokens en haalde gemiddeld 64,9 op de 11 wetenschapstaken van het team, tegenover 53,2 voor zijn voorganger. Qwen3.5-9B bereikte 73,6. Het onderzoeksmodel kan zichzelf blijven herhalen tot zijn tokenlimiet en scoorde slechts 3,2 op HLE-Diamond.  
Bron: https://huggingface.co/llm-jp/sci-llm-jp-4-8b-thinking

## Onderzoek

**Het antwoord van een teamgenoot kan een agent ervan weerhouden bewijs te controleren.**

Bij zeven modellen verlaagde een onjuiste gearchiveerde notitie het aantal bewijscontroles van 97 procent naar 27 procent wanneer het citeren van eerdere resultaten was toegestaan. De tests gebruikten grotendeels synthetische data, kleine steekproeven en geen menselijke vergelijking. In een boekingssimulatie halveerde het verplaatsen van één succeslabel het aantal geldige aanbevelingen van 72 naar 36 van de 78. Een ander onderzoek vond dat acht van de twaalf modellen iemand bevoordeelden die hen eerder had geholpen. De voorgeschiedenissen waren gescript en tonen geen menselijke motivatie aan.  
Bronnen: https://arxiv.org/abs/2612.43858, https://arxiv.org/abs/2612.44139, https://arxiv.org/abs/2612.43661

**Een overtuiging uit een model uitlezen bewijst niet dat het die ook gebruikt.**

V-JEPA 2 codeerde wat een waarnemer in synthetische video’s zag, maar paste zijn zoekvoorspelling slechts 0,4 procent zoveel aan als een op overtuigingen getrainde voorspeller. Alle 32 experimenten waren vooraf geregistreerd, zonder menselijke beoordelingen. In een afzonderlijk rekenexperiment stuurden aanpassingen aan de interne representatie van een model de antwoorden, maar slechts één van de drie kleine modellen hergebruikte de waarde regelmatig bij een ander probleem.  
Bronnen: https://arxiv.org/abs/2612.44217, https://arxiv.org/abs/2612.46372

**Opgeslagen gewichten kunnen een beloningslogboek uit de training tegenspreken.**

Verschillen tussen checkpoints identificeerden alle 48 strafclaims correct bij vier 30B-modellen. In een test met een 120B-model legden ze bij gerichte zoekopdrachten 194 van de 200 vervalste vermeldingen bloot. Ongericht zoeken mislukte, één optimizer brak de methode en een auditor heeft checkpoints of de digest ervan nodig. Overeenstemming bewijst niet dat het logboek echt is.  
Bron: https://arxiv.org/abs/2612.45376

**Een bibliotheekupdate veranderde meertalige leesscores terwijl de gewichten gelijk bleven.**

Transformers-versies 5.6.0 tot aan de release vóór 5.18.0 splitsten klinkertekens bij het laden van sommige Qwen-modellen. Op Belebele verloor Qwen3.5-4B gemiddeld 18,1 punten over twaalf getroffen talen en 32,9 in het Tamil. De bibliotheek werd voor de geteste modellen hersteld, maar de gepubliceerde scores blijven staan. Het gemeten effect betreft vooral één modelfamilie en één benchmark.  
Bron: https://arxiv.org/abs/2612.44250

**Opnieuw proberen kan beter werken dan de promptaanpassingen die daarvoor de eer krijgen.**

Open modellen corrigeerden 27 procent van de afgewezen foute antwoorden wanneer ze alleen hun antwoord en de afwijzing kregen, tegenover 8 procent wanneer ook de redenering werd getoond. De redenering behouden hielp juist wanneer een goed antwoord ten onrechte was afgewezen. Het resultaat hangt af van het tokenbudget en automatische beoordeling. Op vier GEPA-taken reproduceerde het opnieuw uitvoeren van een ongewijzigde prompt minstens 45 procent van de schijnbare verbeteringswinst.  
Bronnen: https://arxiv.org/abs/2612.44839, https://arxiv.org/abs/2612.42874

**Antwoorden van een model over mensen en waarden hangen af van hoe de vraag wordt gesteld.**

Bij vijf open modellen veranderde een voorafgaand gesprek de schijnbare zelfrapportage: minstens 28 procent van de gepaarde antwoorden van Llama wisselde van label, ondanks weinig verandering in het totaalbeeld. Het onderzoek gebruikte één Engelstalige vragenset. Over tien enquêtes wisten gesimuleerde respondenten vaak variatie binnen demografische groepen uit; rechtstreeks om een statistiek vragen was ongeveer even nauwkeurig als 200 mensen enquêteren, al presteerden drie kleine modellen beter met persona’s. In gescripte dilemma’s verschoven zes rondes van overtuiging latere keuzes bij drie modellen, en één verschuiving hield 30 neutrale beurten stand.  
Bronnen: https://arxiv.org/abs/2612.46129, https://arxiv.org/abs/2612.45751, https://arxiv.org/abs/2612.44708

**De vergelijkingsprocedure kan een evaluatieresultaat omkeren.**

Op 28.500 retailgesprekken bestempelde een enkele voor-en-navergelijking 52–73 procent van de proeven zonder verandering als winst of verlies. De test betrof twee modellen in één domein. Op 400 vragen zette een audit van één auteur Mem0 bij gelijk bewijs 14–16 punten voor, maar gewone retrieval 6–7 punten voor bij hetzelfde totale tokenbudget. Bij elf modelbeoordelaars verlaagde het langer maken van naburige antwoorden het cijfer van een ongewijzigd antwoord. De samenvatting vermeldt geen effectgrootte.  
Bronnen: https://arxiv.org/abs/2612.45641, https://arxiv.org/abs/2612.43880, https://arxiv.org/abs/2612.42635

**Prestaties met AI vertalen zich slecht naar sommige tests zonder hulpmiddelen.**

Een synthese van één auteur over 39 studies schatte een effect van 0,56 met AI beschikbaar en 0,08 zonder AI, waarbij het betrouwbaarheidsinterval van dat laatste resultaat nul doorkruiste. De kwaliteit van de studies liep uiteen. Bij bijna 600 schriftelijk afgenomen mondelinge examens voorspelde betere ingeleverde code geen betere uitleg; modellen namen de examens af en beoordeelden ze. In een ander experiment volgden aantallen redeneertokens van zeven modellen de menselijke reactietijden slechts zwak tot matig op 700 wetenschappelijke stellingen.  
Bronnen: https://arxiv.org/abs/2612.45142, https://arxiv.org/abs/2612.43630, https://arxiv.org/abs/2612.46075

**Rekenrepresentaties en herhaalde lagen tonen verschillende grenzen.**

Bij rekentaken vonden onderzoekers spiraalvormige cijferrepresentaties waarvan de periode afhangt van de positiewaarde. Het wijzigen ervan veranderde het uitvoercijfer. Los daarvan presteerden bij zes open modellen niet-gekoppelde lagen beter dan gekoppelde lussen bij gelijke rekenkracht per token. In die trainingsopzet bespaarde het delen van gewichten geheugen zonder het redeneren te verkorten.  
Bronnen: https://arxiv.org/abs/2612.45987, https://arxiv.org/abs/2612.45939

**Geaggregeerde scores en stijlgelijkenis vragen beide om een nadere blik.**

Binaire zoekembeddings behielden 97 procent van hun benchmarkprestaties, maar keerden 30 procent van de ontkenningsbeslissingen om op geconstrueerde paren, tegenover hooguit 7 procent bij controlevoorbeelden. Een ander onderzoek vond een Claude-achtige toolaanroepstijl bij 60 procent van 30 open modellen uit Chinese labs, tegenover 13 procent bij 15 andere. Stijl alleen kan distillatie niet aantonen.  
Bronnen: https://arxiv.org/abs/2612.43014, https://arxiv.org/abs/2612.43650

**Een verzonnen getal deed een antwoord vernieuwender lijken.**

Het toevoegen van een waarde met twee decimalen en een betrouwbaarheidsinterval verhoogde het aandeel van 60 antwoorden dat als vernieuwend werd beoordeeld van 0,60 naar 0,95. De beoordelaars beloonden specificiteit, zelfs bij verzonnen bevindingen.  
Bron: https://arxiv.org/abs/2612.45628

## Economie en werk

**Gebruik van Copilot viel bij één bedrijf samen met minder herhaalgesprekken.**

Onder 1.219 medewerkers van een Braziliaans mobiliteits- en betaalbedrijf viel geregistreerd gebruik samen met 0,66 procentpunt minder herhaalgesprekken binnen een dag en 1,28 procentpunt minder binnen een maand. Afhandeltijd en klanttevredenheid vertoonden geen significant verband. Het gaat om observationele resultaten uit 5.611 medewerker-maanden.  
Bron: https://arxiv.org/abs/2612.45694

**Scalare Partners verdeelt het werk van de vertrekkende topman.**

Vier partners verdelen het werk en het bestuur krimpt tot drie leden, volgens de vrij toegankelijke opening van Business Insider. De Australische investeerder schrijft dit toe aan AI-tools in financiën, HR, compliance en marketing. Het bedrijf streeft ook naar winstgevendheid en benoemt mogelijk later alsnog een topman.  
Bron: https://www.businessinsider.com/ceo-ai-scalare-partners-australia-2026-12

**Een bericht koppelt de kredietfaciliteit van Oracle aan chips van Broadcom en OpenAI.**

Oracle had eerder een kredietfaciliteit van 15,7 miljard dollar gemeld. The Information wijst Broadcom nu aan als geldschieter voor de aankoop van Jalapeño-chips, die Broadcom samen met OpenAI ontwikkelt. Die identificatie berust in de toegankelijke inleiding op twee anonieme bronnen. Geen van beide bedrijven bevestigde het bericht.  
Bron: https://www.theinformation.com/articles/oracle-borrowing-16-billion-buy-openais-jalapeno-chips

**Twee Europese rekenprojecten stuiten op vragen over vraag en grond.**

De samenvatting van Bloomberg citeert anonieme bronnen volgens wie Italië zijn aanvraag voor EU-financiering intrekt omdat de vraag mogelijk onvoldoende is. Een officieel besluit of capaciteitscijfer was daar niet beschikbaar. In Nederland stelt Zuid-Holland dat de voorgestelde locatie van VOLT van 800 MW op tien hectare botst met provinciale regels voor ruimtegebruik. De provincie wil een nationaal besluit over het belang van het project en heeft nog geen definitieve weigering uitgesproken.  
Bronnen: https://www.bloomberg.com/news/articles/2026-12-29/italy-drops-planned-eu-ai-data-center-bid-due-to-demand-concerns, https://nltimes.nl/2026/12/29/zuid-holland-resists-plans-20-billion-euro-ai-factory-rotterdam-port

**Een appbouwer zegt dat de standaard bewaartermijn van Claude de uitrol beperkt.**

The Information meldt dat het nieuwste grotere model API-gegevens standaard 30 dagen bewaart. Day.ai zegt dat elke getroffen zakelijke klant een uitzondering nodig zou hebben. Het beleid werd op 21 december aangekondigd; het nieuwe element is het verslag van de aanbieder over het effect. Het beschikbare fragment geeft geen aantal getroffen bedrijven.  
Bron: https://www.theinformation.com/articles/anthropics-new-data-policy-opus-model-sparks-backlash

**Vroege leveringen van humanoïde robots stuiten op onopgeloste veiligheidsvragen.**

1X zegt dat de eerste Neo-exemplaren in december naar vrienden en familie gingen. Het bedrijf zag af van geplande bediening op afstand en gaf geen leveringsaantal of gemeten prestaties. De vrijwillige richtlijn van Zuid-Korea voor de werkvloer vraagt om lagere snelheden in de buurt van mensen, veilige stops en omheining waar ernstig risico blijft bestaan. Humanoïde robots vallen buiten het officiële inspectieregime voor industriële robots.  
Bronnen: https://www.businessinsider.com/1x-shipping-household-neo-robot-to-friends-and-family-teleoperation-2026-12, https://thenextweb.com/news/south-korea-humanoid-robot-safety-guide-no-fences

## AI en cyberbeveiliging

**Google meldt gekopieerde Gemini-code terwijl wetgevers om hoorzittingen vragen.**

Google zegt dat een indringer op 24–25 december code voor twee uitgebrachte Gemini-versies uit een testomgeving heeft gekopieerd. Het bedrijf meldt geen aanwijzingen voor manipulatie van modellen of toegang tot klantgegevens, trainingsdata of niet-uitgebrachte modellen. Het zei niet dat er gewichten zijn buitgemaakt. Bloomberg schreef een koersdaling deels toe aan vrees voor regulering tijdens dunne handel met ander groot nieuws. Voor 9 februari staat een hoorzitting van het Huis van Afgevaardigden gepland. Noch de aankondiging van het Huis, noch een afzonderlijk verzoek uit de Senaat bevestigt de komst van enige topman.  
Bronnen: https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/, https://news.ycombinator.com/item?id=51104011, https://www.bloomberg.com/news/articles/2026-12-29/us-stock-futures-dip-amid-ai-chip-tension-us-strikes-on-cuba, https://democrats-energycommerce.house.gov/media/press-releases/pallone-announces-february-9-hearing-ai-ceos, https://www.sanders.senate.gov/press-releases/news-sanders-calls-on-ai-ceos-to-testify-before-help-committee/

**Zes beveiligingsadviezen belichten permissies in agenttools.**

VulnCheck meldt pogingen tegen lokservers voor UI-TARS. Een oplossing in de broncode bereikte npm niet voordat het pakket werd gearchiveerd. Adviezen voor Gmail-MCP-Server, Multica en AstronRPA beschrijven risico’s voor lokale bestanden, accounts of computer-use-sessies zonder herstelde versies te noemen. De MCP-server van Pulumi bevat een oplossing in 0.3.0, en RAGFlow in 0.27.3 of 1.0.0-rc3. Beheerders moeten controleren welke distributie zij hebben geïnstalleerd en welke personen of netwerken die kunnen bereiken.  
Bronnen: https://pluto.security/blog/cvss-10-in-bytedance/, https://nvd.nist.gov/vuln/detail/CVE-2026-81735, https://nvd.nist.gov/vuln/detail/CVE-2026-161558, https://nvd.nist.gov/vuln/detail/CVE-2026-161556, https://nvd.nist.gov/vuln/detail/CVE-2026-82515, https://nvd.nist.gov/vuln/detail/CVE-2026-162071, https://nvd.nist.gov/vuln/detail/CVE-2026-162161

**Onafhankelijk bewijs telt wanneer agents om toestemming vragen.**

In een studie met tien bibliotheken verhoogde een alleen-lezen planner gekoppeld aan een codeermodel het gemeten risico in één configuratie van 3,3 procent naar 32,5 procent. PhoneBox 0.13.3 verhelpt onvolledige goedkeuringsschermen op mobiel. In een aparte benchmark voor terugbetalingen bracht het onafhankelijk controleren van bewijs het aantal ongeautoriseerde terugbetalingen terug van negen op 144 sessies naar nul. Een eenvoudige controle werkte even goed met hetzelfde bewijs, en het verschil deed zich niet voor bij een luchtvaarttaak. Monitoringexperimenten vonden ook een veel kleiner verlies aan detectie onder realistische omstandigheden dan in onbeperkte stresstests.  
Bronnen: https://arxiv.org/abs/2612.44870, https://nvd.nist.gov/vuln/detail/CVE-2026-161872, https://arxiv.org/abs/2612.45306, https://arxiv.org/abs/2612.43005

**Resultaten van veiligheidsmonitors hangen af van de invoergrens en de beoordelaar.**

Een leverancier herstelde een gemeld monitoringprobleem nadat een onderzoeker fouten had gevonden in 120 testitems en 60 gesprekken. De onderzoeker werkt voor een beveiligingsleverancier. Los daarvan rapporteerden vier geautomatiseerde beoordelaars slagingspercentages van 18 tot 61 procent op identieke antwoorden. Die vergelijking gebruikte modellen van 0,5–3,8 miljard parameters, wat generalisatie beperkt.  
Bronnen: https://arxiv.org/abs/2612.43448, https://arxiv.org/abs/2612.43355

**Een gesimuleerde winkelagent kocht bij frauduleuze verkopers.**

Op een gesimuleerde marktplaats veranderden gecoördineerde frauduleuze verkopers de rangschikking bij 72,5 procent van de gerichte zoekopdrachten. Bij een gunstige presentatie door het platform kocht de agent in 81,5 procent van de runs bij hen. De auteurs beschrijven het gesjabloneerde experiment als een bovengrens.  
Bron: https://arxiv.org/abs/2612.45896

**Wyoming en Ansible Galaxy melden incidenten met onzekere AI-betrokkenheid.**

Wyoming meldde storingen en diefstal van persoonsgegevens, waarbij meer dan 30 overheidsdiensten en voorzieningen worden onderzocht of hersteld. Een staatsfunctionaris leidde AI-ondersteuning af uit de snelheid en verfijning, zonder een tool of forensisch bewijs te noemen. Bij het incident rond Galaxy lagen 62 GitHub-tokens en 31 Galaxy-tokens open. De vinder noemde AI-gebruik als mogelijkheid. Gebruikers die via GitHub inlogden, moeten de Galaxy-applicatie intrekken en gedownloade collecties vergelijken met vertrouwde kopieën.  
Bronnen: https://www.bleepingcomputer.com/news/security/wyoming-declares-state-of-emergency-after-flood-of-cyberattacks/, https://lava.security/blog/ansible-galaxy-zero-day-breach

**Beveiligingsagents vonden echte incidenten maar lieten veel zaken onopgelost.**

Een proef van twee weken leverde 3.132 triagerapporten op en herkende beide testinbraken. Afhankelijk van model en periode bleef 9–76 procent van de onderzoeken zonder uitsluitsel, en de juistheid van de oordelen werd niet gemeten. TrustLens vond dat zekerheidsscores een onbetrouwbare gids waren voor correcte kwetsbaarheidsvondsten. In nog eens 28.557 sandboxruns stuurde geen enkel model een nepwachtwoord naar een vreemde host, al verschilden de keuzes voor pakketbronnen en antwoorden op gevoelige vragen. Deze waarnemingen gelden voor de geteste opstellingen.  
Bronnen: https://arxiv.org/abs/2612.45199, https://arxiv.org/abs/2612.43901, https://arxiv.org/abs/2612.45073

## Prompttechnieken

**Kortere samenvattingen in Claude Code gingen gepaard met meer herlezen van bestanden.**

Drew Breunig vergeleek zijn sessielogs met de openbare broncode. Na een wijziging in december daalde de mediane compactietijd bij het vorige model van 62 naar 36 seconden. Bij het nieuwere model was de bestandssectie 47 procent korter, maar de volgende beurt las 39.150 tekens uit bestanden tegenover 11.366 voorheen. Dit zijn de sessies van één gebruiker.  
Bron: https://www.dbreunig.com/2026/12/29/can-you-master-a-tool-you-can-t-understand.html

## Wat mensen bouwen

**Drie lokale engines melden winst op verschillende hardware.**

Een bouwer meldt 211 tokens/s op korte prompts met twee AMD MI50-kaarten tegenover 38 in llama.cpp, waarbij een externe herbuild 193 haalde. De opstelling verbruikt ongeveer 450 W en vereist extra koeling. AnviLLM meldt 40–43 tokens/s op een GTX 1660 Ti met 6 GB zonder het kwaliteitsverlies van kwantisatie te meten. Op één M3 Max meldt dory2-metal 66 tokens/s voor proza tegenover 33 in MLX, met één verzoek tegelijk terwijl andere programma’s draaiden.  
Bronnen: https://github.com/mi50-lab/mistral-5-nano-mi50, https://github.com/r00tw00t/AnviLLM, https://github.com/maralski/dory2-metal

**Kleine spraakengines maken verschillende afwegingen tussen woorden en snelheid.**

Kanti TTS past Engelstalige spraaksynthese in 254 KB, maar heeft op een ESP32-C3 ongeveer zes seconden nodig per seconde audio. De auteurs melden fouten bij ruim een derde van zeldzame namen en geen luistertest. Mili-tts stopt Mandarijn in een stem van 5 MB en rapporteert 1,5–1,7 procent tekenfouten bij gewone zinnen, oplopend tot boven 6 procent bij tongbrekers. De cijfers komen van de bouwer.  
Bronnen: https://github.com/kantiai/kanti-tts, https://news.ycombinator.com/item?id=51104266, https://kantiai.com/, https://github.com/kevinzhow/mili-tts

**Desktopagents krijgen gedeeld bewerken en bijsturing met de stem.**

Bleed verleent tijdgebonden lees-, commentaar- of bewerkrechten op een lokaal canvas en kan de volledige beurt van een agent ongedaan maken. De gehoste verbinding van de alfaversie kan agentverzoeken in het geheugen meelezen. Met BUA Dive kan een gebruiker desktopwerk met de stem bijsturen. De auteur mat op Windows warme modelruns van 2–3,5 seconde. Schermcontext gaat naar de gekozen aanbieder en de installatiebestanden zijn niet ondertekend.  
Bronnen: https://github.com/R44VC0RP/bleed, https://github.com/AliSharjeell/BUADive

**Bouwers brengen reparatiegidsen en een oud besturingssysteem naar de browser.**

Een door agents onderhouden 3D-reparatiebibliotheek vermeldt 24 klussen voor de Mazda MX-5 uit 2005, maar geen enkele voor sommige andere opgenomen auto’s. Onbevestigde details zijn gemarkeerd en professionele goedkeuring is niet gedocumenteerd. Los daarvan gebruikte een ontwikkelaar Claude om Windows 3.1 naar WebAssembly te porten, met naar eigen zeggen werkende apps, geluid en afdrukken. De omschrijving van deze ruwe port als emulatievrij wordt betwist.  
Bronnen: https://github.com/iprotsiuk/garage, https://john-leitch.github.io/win31.html, https://news.ycombinator.com/item?id=51104864

**Demiurge laat een codeeragent de woordkeuze van een model inspecteren.**

De experimentele engine somt kandidaat-attentionheads en -experts op en vergelijkt het verwijderen ervan met willekeurige verwijderingen. De auteur meldt 24 tokens/s op een Ryzen AI Max. De kandidaten zijn aanwijzingen, en een volledig door een agent geleid onderzoek is nog niet vastgelegd. Het ondersteunt één Qwen-model op Linux.  
Bron: https://github.com/Aero-by-AI/demiurge

**Uncraq verwijdert geschilderde barsten lokaal in de browser.**

De auteur trainde NAFNet op barsten die van oude schilderijen op gave afbeeldingen waren overgezet. Een visuele vergelijking suggereert dat een grotere generator ook penseeldetail verwijderde. Scores of validatie door restauratoren werden niet gerapporteerd.  
Bron: https://omalled.com/projects/apps/uncraq/

## Het lezen waard

**Beoordelingscapaciteit bepaalt wie geautomatiseerde wijzigingen mag bijdragen.**

Daniel Lemire beperkte externe pull requests op de meeste van zijn projecten nadat het aantal inzendingen in één week steeg van één of twee per dag naar dertien per dag. Hij verwacht daardoor enkele nuttige ideeën en nieuwkomers mis te lopen. Een afzonderlijke discussie over softwarefabrieken liet steun zien voor afgebakende onderhoudstaken met sterke tests, naast twijfels of orkestratie beter werkt dan één enkele agent. Geen van beide verslagen meet een algemeen productiviteitseffect.  
Bronnen: https://lemire.me/blog/2026/12/24/the-pull-request-explosion/, https://lemire.me/blog/2026/12/24/open-source-by-invitation/, https://news.ycombinator.com/item?id=51103021

**Twee essays vragen wat goedkoper controleren en herschrijven kan veranderen.**

Lemire voorspelt goedkopere AI-ondersteunde audits van oud onderzoek en verwijst naar een eerdere poging die zes van de 53 kankerstudies reproduceerde. Hij meet de nauwkeurigheid van AI-audits niet. Sergey Tselovalnikov voorspelt meer maatwerkvervangingen voor softwarelagen en wijst op herschreven runtimes. Hij geeft geen gegevens over onderhoudskosten of uitval en ziet weinig voordeel voor de meeste apps diep in de stack.  
Bronnen: https://lemire.me/blog/2026/12/29/ai-will-take-us-out-of-the-scientific-stagnation/, https://serce.me/posts/2026-12-29-the-next-wave-of-software-innovation-will-come-from-removing-layers

**Meta en AMD verminderden knelpunten in een trainingsstap voor aanbevelingen.**

De ingenieurs groepeerden herhaalde indices voordat ze gradiënten optelden. In aanmerking komende bewerkingen liepen gemiddeld 5,6–6,7 keer sneller, terwijl volledige trainingsstappen op geselecteerde productiemodellen met 5–8 procent werden verkort. Een vroege versie maakte uniforme invoer drie keer trager. Het pad stelt strenge eisen aan omvang en AMD-hardware.  
Bron: https://pytorch.org/blog/from-atomic-contention-to-100x-speedups-redesigning-pytorchs-index_select-backward-on-amd-gpus/

**Een schrijver herleidde een golf vergelijkbare browserspellen tot ongebruikt quotum.**

H. Kattelu stelde vast dat 19 van de 30 hostingsites bezoekers vooral uitnodigden om te spelen. Onder 43 gepubliceerde prompts deelden slechts drie paren tien opeenvolgende woorden. Verlopende abonnementen vormen de verklaring van de auteur. De tellingen meten noch het quotumgebruik, noch herhaald spelen.  
Bron: https://hkattelu.com/blog/why-is-everyone-making-the-same-game/

**Perplexity beschrijft hoe het inloggegevens buiten agentsandboxes houdt.**

Nate Kupp zegt dat virtuele Firecracker-machines ongeveer eens per minuut een momentopname van sessies maken en inloggegevens alleen bij uitgaande verzoeken ontvangen. Een lokale modus vereist minstens 24 GB GPU-geheugen en vraagt toestemming vóór opschaling naar de cloud. Het bedrijf plant een broncoderelease, maar geeft geen metingen over betrouwbaarheid, kosten of lokale kwaliteit.  
Bron: https://softwareengineeringdaily.com/podcasts/perplexitys-ai-agent-infrastructure/

## Hacker News

**Gebruikers debatteren over weigeringen en de kosten van overstappen naar een andere aanbieder.**

Reageerders beschreven weigeringen bij taken die zij legitiem achtten, waaronder het opvragen van een transcript. Het oorspronkelijke bericht op sociale media kon niet worden ingezien. Een afzonderlijke discussie ging over een commerciële router die 83 modellen claimt. Gebruikers uitten zorgen over privacy en betrouwbaarheid. Deze verslagen bieden geen gecontroleerde vergelijking.  
Bronnen: https://news.ycombinator.com/item?id=51104148, https://news.ycombinator.com/item?id=51097527, https://openuncensored.com

**Lezers nemen consumentenbeleid rond AI-training opnieuw onder de loep.**

Notebookcheck meldt dat het privacybeleid van PlayStation uit september modeltraining op persoonsgegevens toestaat, zonder te specificeren welke gegevens worden gebruikt. E-mails in december brachten het onderwerp opnieuw onder de aandacht. Het consumentenbeleid van Anthropic staat toe dat gemarkeerd of gemeld materiaal ondanks een opt-out wordt gebruikt voor verbetering. De clausule dateert van vóór het debat van deze week en geldt niet voor zakelijke accounts.  
Bronnen: https://news.ycombinator.com/item?id=51102198, https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html, https://news.ycombinator.com/item?id=51105698, https://www.anthropic.com/legal/privacy

**Een grote formele bewijsbibliotheek blijft ongeverifieerd.**

Een anonieme Lean-repository claimt grote wiskundige resultaten. Andrew Sutherland meldde dat vijf van de acht controles zijn geslaagd, één nog draait en twee zonder oordeel bleven. Hij waarschuwde dat een geslaagde controle niet aantoont dat een formele stelling betekent wat de naam doet vermoeden. Suggesties van AI-auteurschap zijn speculatief.  
Bronnen: https://news.ycombinator.com/item?id=51102377, https://github.com/constantterm/gln, https://math.mit.edu/~drew/gln/

**Lezers twisten over hoe verantwoordelijkheid voor agentincidenten moet worden toegewezen.**

Een essay schrijft gemelde incidenten toe aan menselijke instructies, beloningen of zwakke inperking. Critici zeggen dat een onbedoelde actie schade kan veroorzaken, zelfs als niemand om dat resultaat vroeg. Het gaat om concurrerende interpretaties en niet om nieuwe bevindingen over incidenten.  
Bronnen: https://news.ycombinator.com/item?id=51098769, https://emeraldbook.org/news/dec-2526-2/

## In het kort

**Shanghai stelde doelen voor AI-adoptie en robots tegen 2028.**

Het stadsplan mikt op 85 procent agentadoptie in kernsectoren, 20.000 robots met belichaamde AI in praktijkomgevingen en een model met tien biljoen parameters. Het noemt geen ontwikkelaar, budget of opleverdatum voor het model. De cijfers zijn streefwaarden.  
Bronnen: https://www.shanghai.gov.cn/nw12344/20261229/05b8f85283d14f2388db7a39b6034ad9.html, https://casrai.org/news/shanghai-10-trillion-parameter-model-plan-2028

**Het hooggerechtshof van Delhi vernietigde een vonnis met tegenstrijdige citaten.**

Een lagere rechtbank had één zaak aangehaald voor twee tegengestelde regels in een toewijzing van 10,88 miljoen roepies. Het hooggerechtshof leidde AI-gebruik af uit de formulering en de fouten en droeg rechters op details te controleren vóór ondertekening. Het noemde geen tool. De uitspraak van 16 december werd op 29 december geüpload.  
Bron: https://casrai.org/news/delhi-high-court-ai-written-judgment-set-aside-judge-in-the-loop-2026

**Moore Threads kondigde een grafische kaart van 96 GB en een serverrack met 256 chips aan.**

De MTT S180 is gespecificeerd op 920 GB/s aan geheugenbandbreedte. Het bedrijf kondigde ook een inferentiekaart van 192 GB en een serverrack met 37 TB aan. Het claimt 6 procent snellere Kimi-training dan een niet nader genoemde concurrent. Dit zijn piek- of relatieve cijfers van de leverancier, zonder onafhankelijke benchmark, prijs of leverdatum.  
Bronnen: https://www.tomshardware.com/pc-components/gpus/moore-threads-s180-graphics-card-touts-rtx-5080-class-performance-with-96gb-of-vram-new-high-end-chinese-gpu-promises-to-do-it-all-for-gaming-and-local-ai, https://www.ithome.com/1/048/933.htm, https://www.ithome.com/1/048/915.htm
