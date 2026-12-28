+++
title = "Dagelijks AI-overzicht – 2 december 2026"
slug = "dagelijks-ai-overzicht-2-december-2026"
description = "Automobilisten beschuldigen zes tankstationketens ervan gezamenlijke AI-prijssoftware te gebruiken om de concurrentie te temperen, terwijl Requesty vaststelt dat verlopen promptcaches 23,1 procent van de uitgaven aan Claude-codeeragents uitmaken. Amazon brengt het model Ergo met 1,1 biljoen parameters uit."
tags = ["models", "business", "agents", "research"]
date = 2026-12-02T03:58:34+01:00
draft = false
+++

## Belangrijkste nieuws

**Automobilisten hebben Kalibrate en zes tankstationketens aangeklaagd wegens vermeende prijsafspraken via gezamenlijke AI-prijssoftware.** De voorgestelde collectieve rechtszaak in Pennsylvania noemt Wawa, Speedway, KwikTrip, EG Retail, Murphy Oil en Quick Chek. Volgens de aanklacht dragen de ketens prijs-, kosten- en volumegegevens over aan Kalibrate, dat de informatie over de hele markt bundelt en tankstations helpt prijzenoorlogen te vermijden.

Kalibrate verwerpt de beschuldiging en stelt dat zijn klanten stevig concurreren op lokale markten. Een vergelijkbare zaak in Californië werd in juni ingediend. Het gaat om beschuldigingen in nieuw aangespannen zaken; geen enkele rechtbank heeft er nog uitspraak over gedaan.

Bron: https://gizmodo.com/ai-pricing-platform-used-by-major-gas-stations-sued-for-alleged-price-fixing-2000846974

**De promptcache van vijf minuten van Claude was goed voor 23,1 procent van de uitgaven aan codeeragents in de gegevens van Requesty.** De gatewayleverancier analyseerde token- en factureringstellers over 30 dagen verkeer van Claude Code, OpenCode, Codex, Pi en Kilo. Het opnieuw opbouwen van de cache na pauzes nam 9,3 procent van de vergelijkbare GPT-uitgaven voor zijn rekening.

Het verschil kwam door pauzes van vijf tot 30 minuten: die maakten 15,2 procent van de Claude-rekening uit en 0,8 procent van de GPT-rekening. Een onderbreking van acht minuten in een Opus 5.5-sessie van 210.000 tokens verandert tegen catalogusprijzen een leesbewerking van 0,04 dollar in een schrijfbewerking van 1,05 dollar. Volgens Requesty bespaarden adaptieve keep-alive-verzoeken bij herhalingstests ongeveer 8–9 procent, terwijl een algemene cache van één uur 87–89 procent van de sessies duurder maakte. De metingen komen uit het eigen verkeer van een gatewayleverancier.

Bron: https://www.requesty.ai/blog/claude-5-minute-prompt-cache

**Amazon heeft Ergo uitgebracht, een model met open gewichten (open-weight model) voor coderen en agents met 1,1 biljoen parameters.** De mixture-of-experts-transformer activeert 55 miljard parameters per token, ondersteunt een contextvenster van één miljoen tokens en wordt geleverd in bestanden van 626 GB in MXFP4 tot 2,22 TB in BF16. Bedrock rekent 1 dollar per miljoen inputtokens en 3 dollar per miljoen outputtokens.

Amazon meldt een score van 74,2 op DeepSWE, onder Kimi K3.1 Pro met 77,9, en 46,2 op Terminal-Bench 4.0, onder de 63,3 van Kimi. Ergo staat bovenaan op verschillende interne benchmarks van Amazon, maar de modelkaart vermeldt dat de nauwkeurigheid bij de eerste poging achterblijft bij de sterkste gesloten modellen en dat antwoorden vol zelfvertrouwen fout kunnen zijn. De licentie staat commercieel gebruik en herdistributie toe, maar verbiedt pogingen om veiligheidsmaatregelen te omzeilen.

Bron: https://huggingface.co/Amazon-FMR/Ergo

**OpenAI voegt het abonnementstegoed van ChatGPT en Codex vanaf december samen tot één limiet.** Op de prijzenpagina van OpenAI staat dat beide producten uit een gedeeld tegoed zullen putten. Volgens een secundair bericht gebruiken abonnees met Plus, Pro en Business één kredietbalans, maar OpenAI noemt geen exacte startdatum en legt niet uit hoe de wekelijkse Pro-limieten zich daartoe verhouden.

Business-licenties kosten 20 dollar per maand bij jaarlijkse facturering voor Standard en 100 dollar voor Premium. Klanten die zich uiterlijk 7 december aanmelden, krijgen tot en met 31 december het dubbele van het inbegrepen verbruik en de snelle modus. De actie verruimt tijdelijk hetzelfde tegoed dat Codex en ChatGPT gaan delen.

Bronnen: https://openai.com/api/pricing/, https://cryptobriefing.com/openai-unifies-chatgpt-codex-token-allowance/

**n8n heeft Nod uitgebracht, een persoonlijke open-sourceagent die om toestemming vraagt voordat hij iets wijzigt.** Nod draait op de computer van de gebruiker en maakt verbinding met Gmail, Calendar, Slack, Notion en het web. Het programma gebruikt Electron, Docker, Chromium en PostgreSQL, en de server toetst elke actie die de status wijzigt aan de regels van de gebruiker.

De agent kan achter facturen aan gaan, gespreksnotities voorbereiden en abonnementen op websites opzeggen. Gebruikers kiezen zelf de modelaanbieder en er zijn installatiebestanden in preview voor macOS 14+, Windows 11 en Linux x64. De repository heeft ongeveer 6.000 sterren, maar de eerste releasedatum wordt niet vermeld.

Bron: https://github.com/n8n-io/nod

**IBM verhoogde de multihopscore van een open model van 19 procent naar 52,8 procent door het agentraamwerk (harness) aan te passen.** CUGA en een LangGraph ReAct-basislijn gebruikten allebei GPT-OSS-120B op VAKRA. IBM veranderde hoe CUGA tools kiest, stappen uitvoert en eindantwoorden opmaakt, zonder het model aan te passen of benchmarkspecifieke aanpassingen toe te voegen.

Het team stelde drie herbruikbare configuratiepunten open en hield de VAKRA-adapter gescheiden. CUGA versloeg de referentie-agent op alle vier de benchmarkvaardigheden. De cijfers komen uit de eigen evaluatie van IBM, en het bericht waarschuwt dat een benchmark geen productierechten, latentie of datakwaliteit nabootst.

Bron: https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra

## Nieuwe modellen en releases

**Ai2 heeft DR Tulu 2 uitgebracht, een 4B-agent voor diepgaand onderzoek die volledig met gesimuleerde zoekopdrachten is getraind.** Ai2 meldt een gemiddelde score van 49,3 op tien benchmarks, tegenover 30,8 voor het startmodel en dicht bij de 50,2 van Qwen3.5-397B-A17B. Gesimuleerd zoeken kostte tijdens de training 17,52 dollar, tegenover naar schatting 4.548 dollar voor live zoeken op het web. Het model blijft op negen benchmarks nog achter bij GPT-6.1 Sol, met 48,8 tegen 65,7. Gewichten, code, data en omgevingen zijn beschikbaar. Bron: https://huggingface.co/blog/allenai/dr-tulu2

**Google heeft CellGemma uitgebracht om te voorspellen hoe cellen reageren op geneesmiddelen en genbewerkingen.** Het model is gebaseerd op Gemma 4, voegt ongeveer 20.000 gentokens toe en is getraind op meer dan 564 miljoen celtoestanden. Google meldt dat het op alle 32 uitgesloten evaluaties over tien perturbatiebenchmarks beter presteerde dan een mean-shift-basislijn. Bewijs uit nat laboratoriumonderzoek beperkt zich tot één proof-of-concept voor schildklierkanker, en de modelkaart sluit klinisch gebruik uit. Bron: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/

**Mistral heeft drie Voxtral Transcribe 3-spraakmodellen uitgebracht voor 53 talen.** Mini kost 0,003 dollar per minuut en verwerkt tot 60 minuten; Realtime biedt een instelbare vertraging van 80–1.200 milliseconden. Mistral meldt op FLEURS een woordfoutpercentage van ongeveer 4,0 procent voor Small en 4,5 procent voor Mini, tegenover 14,9 procent voor Whisper large-v3. Dit zijn metingen van Mistral zelf, en het bericht vermeldt geen licentie of beschikbaarheid van de gewichten. Bron: https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/

**Sakana AI heeft gratis iOS- en Android-apps uitgebracht voor Sakana Chat.** De app biedt opzoekwerk, het opstellen van teksten en het verfijnen van ideeën in acht landen. Betaalde abonnementen staan op de planning, maar het bedrijf noemt geen prijs of datum voor het toevoegen van zijn modellen Fugu, Namazu en Sawara. Bron: https://sakana.ai/sakana-ai-app/

**OpenAI heeft Codex, beheerde agents en afgeschermde cybermodellen op Amazon Bedrock gezet.** Klanten die aan de voorwaarden voldoen, krijgen toegang tot GPT-6 Cyber via Daybreak Red en tot GPT-6 Sol en Luna via Daybreak Blue. OpenAI biedt tot 25 miljoen dollar aan AWS-tegoed, met een maximum van 50.000 dollar per kwalificerende klant in essentiële sectoren tot en met 31 maart 2027. Het bedrijf geeft geen gebruikscijfers of prijzen per token. Bron: https://openai.com/index/openai-aws-reinvent-2026

**Claude Managed Agents is in bèta gegaan op Bedrock, terwijl Anthropic oudere API-paden heeft uitgefaseerd.** Verzoeken aan Sonnet 4.5 mislukken nu op de Claude API en Opus 4.8 heeft de snelle modus verloren. Managed Agents gebruikt AWS-facturering en IAM. Bron: https://platform.claude.com/docs/en/release-notes/overview

## Onderzoek

**Vier papers testen of verborgen toestanden misvattingen, onzekerheid en veiligheidsfouten blootleggen.** Lineaire probes sporen misvattingen van modellen en onbekende antwoorden op, Latent Safety Bench van Fujitsu controleert verborgen veiligheidstoestanden, en een verwant paper stelt vast dat de robuustheid per populatie verschilt. De resultaten hangen af van de opbouw van de probes en gecontroleerde taken, niet van monitoring in een productieomgeving. Bronnen: https://arxiv.org/abs/2611.36632, https://arxiv.org/abs/2611.39575, https://arxiv.org/abs/2611.38465, https://arxiv.org/abs/2611.38628

**Nieuwe benchmarks laten zien dat hoge totaalscores kwetsbare systemen kunnen verhullen.** Humanity's First Exam geeft topmodellen 96–98 procent pass@1, maar legt fouten bloot bij herhaalde en verwante varianten. PhoneBench meldt 98 procent op AndroidWorld, maar slechts 10,5 procent op de moeilijkere alledaagse taken, terwijl audits aantonen dat sommige oudere controleprogramma's foute toestanden goedkeuren. Een onderzoek naar scaffolds (raamwerken rond een model) schrijft 81–91 procent van de variantie in prestaties toe aan het model wanneer modellen en scaffolds worden gekruist, maar merkt op dat de meeste publieke tests de twee door elkaar halen. Bronnen: https://arxiv.org/abs/2611.39374, https://arxiv.org/abs/2611.41619, https://arxiv.org/abs/2611.41383, https://arxiv.org/abs/2611.40090

**Cognitieve tests onderscheiden menselijke respondenten van imiterende modellen met een AUC van 0,993.** Een andere studie stelt vast dat de verrassingswaarde (surprisal) van modellen een menselijk voordeel mist bij onvoorspelbare maar informatieve tekst. Onderzoek naar NeuroAI, transformerconnectomics en agentsamenlevingen meldt afzonderlijk verzadiging in de overeenkomst met het brein, reconstrueerbare architectuurgrafen en betere resultaten wanneer sociale invloed competentie volgt in plaats van populariteit. Bronnen: https://arxiv.org/abs/2611.39642, https://arxiv.org/abs/2611.36231, https://arxiv.org/abs/2611.36740, https://arxiv.org/abs/2611.38535, https://arxiv.org/abs/2611.35547

**Redenerende beeldmodellen vertrouwen vaak eerder op tekst of voorkennis dan op wat ze zien.** In één onderzoek behielden tien open modellen 94 procent nauwkeurigheid na een inhoudsloze bewering, maar herstelden ze slechts in 50 procent van de gevallen van een onjuiste visuele bewering. Verwant werk isoleert aandachtskoppen (attention heads) die beeldinformatie afwegen en laat zien dat smalle finetuning een model deskundig kan laten klinken terwijl het minder op het beeld let. Bronnen: https://arxiv.org/abs/2611.40756, https://arxiv.org/abs/2611.36891, https://arxiv.org/abs/2611.39855

**Onderzoek naar interpreteerbaarheid test wanneer interne signalen bruikbaar worden.** De luidheid van J-Lens voorspelt waar een actiesignaal te decoderen is in twee grid-world-agents. Een studie naar compositionaliteit stelt vast dat modellen vaak bekende structuren hercombineren in plaats van abstracte regels te leren, terwijl een paper over kunstmatig zien top-downverbindingen test bij de herkenning van schijncontouren. Bronnen: https://arxiv.org/abs/2611.38349, https://arxiv.org/abs/2611.37618, https://arxiv.org/abs/2611.41589

**Interactieve ondervraging verlaagde de uitvoering van verborgen nevendoelen in SHADE-Arena van 46,0 naar 20,7 procent.** LEAF wijst afzonderlijk causale diagnose aan als het belangrijkste knelpunt in 40 valstrikken voor robotmanipulatie. Ander onderzoek haalt verborgen pincode-informatie terug uit tokenwaarschijnlijkheden en toont parameterextractie aan tegen één transformerblok. Bronnen: https://arxiv.org/abs/2611.36670, https://arxiv.org/abs/2611.40052, https://arxiv.org/abs/2611.41785, https://arxiv.org/abs/2611.39341

**Een gezamenlijke Elo-schaal schat het vermogen van belichaamde agents op ongeveer 18 keer RT-1.** De auteurs koppelen vier benchmarks via 395.092 proeven en schatten een verdubbeling elke 8,5 maanden, zij het met een breed betrouwbaarheidsinterval. Een ander paper toont aan dat begintoestanden en instructiedetails het slagingspercentage met meer dan 50 punten kunnen verschuiven, en een analyse van ICLR stelt dat beoordelingsuitkomsten minder onderscheidend zijn geworden naarmate het aantal inzendingen groeide. Bronnen: https://arxiv.org/abs/2611.37509, https://arxiv.org/abs/2611.38676, https://arxiv.org/abs/2611.40199

**Herschrijven door LLM's verwijdert sociale signalen ongelijkmatig.** Eén preprint meldt dat elke tien procent van een bericht die wordt herschreven 9,7 procent van de herleidbare toxiciteit en 7,8 procent van de beleefdheid verwijdert. Een onderzoek met cv's vindt dat mannelijke versies over tien panelen van modelpersona's 0,98–2,82 procent hogere salarisinschattingen krijgen. Een derde paper schat dat het veranderen van model, tijdstip en locatie de uitstoot per identieke aanvraag met ongeveer 85 procent kan verlagen. Bronnen: https://arxiv.org/abs/2611.38526, https://arxiv.org/abs/2611.38336, https://arxiv.org/abs/2611.40350

**LoopTitan meldt dat herhaalde lagen vrijwel niets toevoegen zodra controlegroepen dezelfde netwerkvorm hebben.** De auteurs brengen 17 modellen en vooraf geregistreerde voorspellingen uit. Afzonderlijk onderzoek laat zien dat codeeragents coördinatiebeleid als code kunnen schrijven en de beste resultaten tot nu toe behalen op twee coöperatieve spellen. Bronnen: https://arxiv.org/abs/2611.34821, https://arxiv.org/abs/2611.37528

**Een maand durend project voor geautomatiseerd onderzoek heeft zijn validatiescore op Virtual Cell meer dan verdubbeld.** Praxist-RA steeg van 0,1041 naar 0,2342, terwijl een lokale benadering van de gerantsoeneerde beoordelaar in correlatie verbeterde van 0,24 naar ongeveer 0,8. DEAL test kleine agents die leren van één enkele beoordeelde poging. Bronnen: https://arxiv.org/abs/2611.37759, https://arxiv.org/abs/2611.35765

## Economie en werk

**De ILO stelt dat ongeveer één op de vier werkenden in enige mate beroepsmatig wordt blootgesteld aan generatieve AI.** Beroepen waarin vrouwen de meerderheid vormen worden bijna twee keer zo sterk blootgesteld als beroepen met vooral mannen, en de organisatie waarschuwt dat jongeren instaproutes kunnen verliezen wanneer basistaken worden geautomatiseerd. Het gaat om een toespraak die bestaand onderzoek samenvat, niet om een nieuwe studie, en blootstelling betekent geen banenverlies. Bron: https://www.ilo.org/resource/news/sharing-benefits-ai-requires-integrated-skills-policies-and-social-dialogue

**De Amerikaanse JOLTS-cijfers over oktober tonen een arbeidsmarkt met weinig verloop en zonder algemeen signaal van ontslagen door AI.** Het aantal vacatures bleef rond de 7,7 miljoen, het aandeel aanwervingen bleef op 3,4 procent en het ontslagpercentage op 1,0 procent. Indeed beweert niet dat de cijfers de invloed van AI meten; ze vormen een basislijn waartegen verschuivingen per beroepsgroep moeten worden afgezet. Bron: https://hiringlab.indeed.com/2026/12/01/october-2026-jolts-report/

**Cursor presenteert zich nu als Grok Build.** De changelog van Cursor toont de nieuwe banner en de productpagina van Grok combineert Cursor 2.0 met de terminalinterface van Grok Build. Geen van beide pagina's geeft uitleg over eigendom, prijzen of overstapvoorwaarden, en berichten over een samenwerking of overname spreken elkaar tegen. Bronnen: https://cursor.com/changelog, https://grok.com/product/build

**Analisten verwachten dat DRAM-prijzen in 2028 dalen, terwijl fabrikanten zeggen dat de productie voor langere tijd is uitverkocht.** GF Securities rekent in 2028 met 8 dollar per GB, de helft van zijn basisscenario voor 2027, terwijl Micron zegt dat meer dan 75 procent van de productie voor 2027 al is vastgelegd en SK hynix stelt dat DRAM en HBM tot en met 2029 zijn uitverkocht. De prognoses komen via een technologiewebsite en niet uit primaire documenten. Bron: https://www.windowslatest.com/2026/11/30/ram-prices-could-be-cut-in-half-in-2028-and-even-hit-pre-ai-pricing-analysts-say-but-micron-and-sk-hynix-warn-the-shortage-isnt-ending/

**Weli zegt dat Anthropic zijn toegang tot Opus 5.5 heeft opgeschort tijdens zijn drukste week.** De start-up voor supportagents stelt dat een aanbieder zijn herhaalde tests markeerde als mogelijk in strijd met het beleid en geen afgeronde beroepsprocedure bood vóór de opschorting. Opus vertegenwoordigde 984 dollar van ongeveer 1.280 dollar aan dagelijkse modeluitgaven, en automatische failover (overschakeling) leidde verzoeken om naar GPT-modellen. Anthropic heeft de reden niet bevestigd. Bron: https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/

**Hetzner heeft een inferentie-API gelanceerd die in de EU wordt gehost, met prijzen vanaf 0,07 euro per miljoen inputtokens.** De dienst biedt GLM 5.3, GLM 5.3 Flash, Kolibri 1 en BGE M3 via OpenAI- en Anthropic-compatibele endpoints. Hetzner zegt dat het prompts en antwoorden niet opslaat en niet voor training gebruikt. Bron: https://www.hetzner.com/ai/inference-api/

## Prompttechnieken

**Een keep-alive-verzoek na ongeveer 4,5 minuten inactiviteit kan de promptcache van vijf minuten van Claude behouden.** Requesty suggereert ook om stabiele tools en systeemprompts onder een cachemarkering van één uur te plaatsen en berichten op vijf minuten te houden. Uit herhalingstests bleek dat adaptieve pings ongeveer 8–9 procent bespaarden; een instelling van één uur voor alles was meestal duurder. Bron: https://www.requesty.ai/blog/claude-5-minute-prompt-cache

## Wat mensen bouwen

**Caveling-2-Mini verlaagt het gemelde aantal redeneertokens met 43,1 procent bij redeneerniveau xhigh.** De finetune wijzigt 168 aandachtstensoren in Inkling-2-Mini en meldt 100,5 procent van de basisnauwkeurigheid op negen benchmarks. De geclaimde versnelling van 1,71 keer is afgeleid uit tokentellingen in plaats van werkelijke looptijd, en sommige testreeksen bevatten maar één run. Bron: https://caveman.so/news/introducing-caveling-2-mini

**Mference is een privacygerichte AI-app voor Mac met een eigen Swift- en Metal-engine.** De app combineert lokale chat, zoeken in bestanden, het scannen van afbeeldingen en een OpenAI-compatibele API, en kan gewichten van mixture-of-experts-modellen vanaf schijf streamen. De snelheidscijfers zijn door de auteur zelf gemeten op één M1 Max. Bron: https://github.com/NeelM0906/Mference

**Fuchikoma zet Matrix-berichten om in serverloze taken voor Pi-agents.** Een Cloudflare Worker zet een CPU-taak bij Runpod in de wachtrij, zodat er tussen berichten niets draait. De MVP-room is standaard niet versleuteld. Bron: https://github.com/rwhaling/fuchikoma

**GoModel claimt in één test van de aanbieder zelf veel lagere gateway-overhead dan LiteLLM.** Het Go-programma van 19 MB ondersteunt 39 aanbieders, failover, caching, budgetten en Prometheus. De eigen AWS-benchmark meldt een mediane latentie van 2,32 milliseconden tegenover 79,16 voor LiteLLM, maar LiteLLM ondersteunt meer aanbieders. Bron: https://gomodel.enterpilot.io/

**DevProjex zegt dat zijn manier om code in te pakken 28,8–40,9 procent minder tokens gebruikte dan Repomix.** Bij twee blinde runs van 18 taken werd Claude Haiku 4.5 gebruikt, en de beoordelaar van het project gaf in 15 taken de voorkeur aan DevProjex. De benchmark is door de makers zelf uitgevoerd. Bron: https://github.com/Avazbek22/DevProjex

**mcpgate voegt authenticatie, limieten en caching toe vóór MCP-servers.** De geclaimde overhead van 80 microseconden is gebaseerd op een gesimuleerde backend. Bron: https://github.com/sunwen1983/mcpgate

**Draftmux laat gebruikers het concept van een agent bewerken voordat die een pull request, issue of Slack-bericht indient.** Het programma splitst een sessie van Claude Code of Pi af en toont het concept in een desktopeditor. Bron: https://draftmux.raine.dev/

**ffmpeg-skill stelt 41 getypeerde videotools beschikbaar aan codeeragents.** Het pakket met MIT-licentie omvat knippen, ondertiteling, herkaderen en exporteren via een MCP-server. De 13.400 sterren wijzen op belangstelling, maar de aanmaakdatum is niet geverifieerd. Bron: https://github.com/kajisho5/ffmpeg-skill

**Plannotator opent een beoordelingsscherm in de browser zodra een agent een plan heeft afgerond.** Gebruikers kunnen plannen van opmerkingen voorzien of afwijzen en diffs bekijken bij verschillende codeeragents. De huidige releasedatum van de repository is niet geverifieerd. Bron: https://github.com/backnotprop/plannotator

**Manual Design zet directe bewerkingen op een live webpagina om in instructies voor Claude.** Het legt exacte verplaatsingen en CSS-wijzigingen vast via MCP en accepteert ook knijpgebaren via de webcam. Bron: https://github.com/sosayessicaSE/manual-design

**Claude-BugHunter bundelt 85 beveiligingsvaardigheden en 681 patronen uit openbaar gemaakte rapporten.** De auteur beperkt het gebruik tot geautoriseerd testen en waarschuwt dat veiligheidsmaatregelen van aanbieders offensief werk kunnen blokkeren. De lanceringsdatum is niet geverifieerd. Bron: https://github.com/elementalsouls/Claude-BugHunter

**Sandprobe controleert waar een gecompromitteerde agent vanuit zijn sandbox bij kan.** Het test geheimen, uitgaand verkeer, persistentie en rechten zonder geheime waarden uit te lezen. Een kwetsbare voorbeeldcontainer scoorde 1 op 6 en een geharde container 6 op 6; er is geen onafhankelijk onderzoek. Bron: https://github.com/summationai/sandprobe

**subagents-mcp roept ingelogde Gemini- en Codex-CLI's aan vanuit Claude Code zonder API-sleutels.** Het verwijdert omgevingsvariabelen voor API-sleutels en zet de tools vast in beperkte modi, terwijl het gebruikers waarschuwt de abonnementsvoorwaarden te controleren. Bron: https://github.com/aattaran/subagents-mcp

**Pocket Engineer houdt sessies van codeeragents actief in tmux en maakt ze bereikbaar vanaf een telefoon.** Het ondersteunt Claude Code, Codex en OpenCode, maar de nieuwe repository bevat tegenstrijdige beweringen over waar de agent draait. Bron: https://github.com/plexe-ai/pocketeng

**dspy-side-questions voegt ja-neevragen toe aan beslismodellen.** De auteurs melden verbeteringen van 57,3 naar 79,5 procent op een hoteltaak en van 51,2 naar 100 procent op Ghostbuster, tegen ongeveer dubbele kosten per aanroep. De resultaten zijn door de auteurs zelf gerapporteerd. Bron: https://github.com/cmpnd-ai/dspy-side-questions

## Het lezen waard

**Agents maakten een FizzBuzz in assembly die in Lean is geverifieerd en het menselijke record verbreekt.** Het werk scheidt het zoeken naar snelle code van het formele correctheidsbewijs en publiceert de implementatie. Bron: https://kirancodes.me/posts/log-fizzbuzz-frontier.html

**Meta en AMD beschrijven een gezamenlijke route van experimentele GPU-kernels naar PyTorch.** TLX en TorchTLX maken eigen kernels toegankelijk achter torch.compile met behoud van graafintegratie. De artikelen behandelen backends van NVIDIA en AMD. Bron: https://pytorch.org/blog/tlx-ops-bridging-kernel-research-and-real-world-performance/

**vLLM legt uit wat er nodig is om Amazons model Ergo met 1,1 biljoen parameters te draaien.** De integratie vanaf dag één ondersteunt tensor- en expertparallellisme en maakt de eisen voor opslag en geheugen concreet. Bron: https://blog.vllm.ai/2026/12/01/amazon-ergo.html

**Ben Recht stelt dat berichten over een doorbraak tegen postkwantumcryptografie vooruitliepen op het bewijs.** Hij omschrijft het resultaat van Anthropic als een quasi-polynomiaal kwantumalgoritme tegen één roosterstelsel (lattice scheme), waarvoor hardware nodig is die niet bestaat. Dit is een technisch opiniestuk. Bron: https://www.argmin.net/p/cryptopocalypse

**Een onderzoeker van Assetnote vraagt de beveiligingssector om noodtaal te reserveren voor breed uitbuitbare dreigingen.** Het essay stelt voor om te oordelen op de kans op grootschalige inbraak en het gemak van uitbuiting, niet alleen op nieuwheid. Het presenteert een betoog, geen metingen. Bron: https://shubs.io/can-we-stop-with-the-vulnerability-fear-uncertainty-and-doubt-please/

**Latent Space interviewt medewerkers van Google DeepMind over de training en productkeuzes van Gemini 4.** De podcast is een gesprek vanuit het bedrijf zelf en geen onafhankelijke evaluatie. Bron: https://latent.space/p/how_gemini_4_put_google_deepmind_back_at_the_frontier_melvin_johnson_omar_sanseviero/

## Hacker News

**Google heeft de voorwaarden van Antigravity herschreven na een onterechte accountblokkering.** Volgens de nieuwe voorwaarden leiden overtredingen tot opschorting van Antigravity in plaats van het bredere Google-account en komt er een beroepsmogelijkheid. Gebruik van OAuth-tokens door derden, directe modelproxying en gedeelde toegang blijven verboden; berichten over het gebruik van meerdere accounts spreken elkaar tegen. Bron: https://flaviocopes.com/google-ai-account-bans/

**Een geschil rond een Linux-beheerder legde de kosten bloot van review met behulp van AI.** Andrew Morton gebruikte een AI-tool op een reeks van 23 Squashfs-patches en vond echte fouten, terwijl beheerder Phillip Lougher bezwaar maakte tegen weken aan foutmeldingen die door AI waren gegenereerd en gekopieerde reviews. De uitwisseling op de mailinglijst dateert van 23 november; de discussie op HN bracht haar opnieuw onder de aandacht. Bron: https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html

**Op GitHub staan nu ongeveer 1,4 miljoen AGENTS.md-bestanden, volgens een telling van de University of Washington.** De onderzoeker vond er 719.000 in de hoofdmap van repositories en zegt dat CLAUDE.md groeide van 700.000 in september naar 1,1 miljoen in november. De methode telt bestanden in plaats van repositories en laat forks en archieven buiten beschouwing. Bron: https://homes.cs.washington.edu/~reshabh/posts/exponential-rise-of-agent-instruction-files.html

**Een auteur rangschikt Opus 5.5 als het meest neerbuigende model in een toontest met een LLM als beoordelaar.** De test gebruikte ongeveer 3.000 paarsgewijze vergelijkingen tussen 12 modellen, maar de beoordelaar koos in 95 procent van de gevallen geen van beide antwoorden en de correlatie met de algemene Elo-score haalde net geen gebruikelijke statistische significantie. Bron: https://micjm.com/blog/opus-5.5-most-condescending/

## YouTube

**Google legt uit hoe het Gemini 4 traint voor code die reviewers zouden samenvoegen.** De presentatie op het kanaal AI Engineer behandelt reinforcement learning, evaluatie en beperkingen in productie. Bron: https://www.youtube.com/watch?v=RxhG9QCs7bI

**Een presentatie bij AI Engineer stelt dat datateams nu context leveren aan agents.** De spreker richt zich op semantische definities, toegangsrechten en actuele operationele data. Bron: https://www.youtube.com/watch?v=sMkeP2FQWbc

**Een lezing geeft een overzicht van promptinjectie en vangrails voor AI-agents.** De sessie behandelt dreigingsmodellen en gelaagde maatregelen zonder nieuwe gemeten resultaten te presenteren. Bron: https://www.youtube.com/watch?v=svGRZtwuUs4

**Een video over hardware voor lokale AI vergelijkt systemen onder langdurige modelbelasting.** De beschrijving bevat geen onafhankelijke benchmarktabel. Bron: https://www.youtube.com/watch?v=ARPPxVUG8VM

**Spawn beschrijft hoe het bedrijf Claude gebruikt om games te bouwen en de onderneming te runnen.** Het verhaal van de oprichter is een praktijkvoorbeeld van een werkwijze en geen gecontroleerde vergelijking. Bron: https://www.youtube.com/watch?v=5SLCzk56hb8

**Drie lezingen onderzoeken superintelligentie, politieke vrijheid en de kosten van de AI-hausse.** Ze presenteren argumenten over bestuur, vrijheid en infrastructuur in plaats van nieuwe empirische bevindingen. Bronnen: https://www.youtube.com/watch?v=69lmLakvDdE, https://www.youtube.com/watch?v=h3qDPapMa-s, https://www.youtube.com/watch?v=OjwRaPR5o2k

**Sergiu Paşca bespreekt wat kunstmatige hersenorganoïden kunnen onthullen.** Het interview maakt onderscheid tussen modellen van ontwikkeling en volledige hersenen. Bron: https://www.youtube.com/watch?v=frWSfCy0oi8

**Een Tsjechischtalige podcast schetst de rol van Jensen Huang bij Nvidia en in de AI-sector.** De aflevering is commentaar op recente gebeurtenissen. Bron: https://www.youtube.com/watch?v=-zucuy0izqY

## In het kort

**GPT-6 Astra en GPT-6.2 Astra van OpenAI hebben de moeilijkste cyberoefenomgeving van het Britse AISI opgelost zonder aangebrachte kwetsbaarheid.** De agents drongen een gesimuleerd energienetwerk binnen en vonden hun eigen aanvalsroute; het Britse NCSC noemt het resultaat een grote sprong voorwaarts. Het gaat om één gecontroleerde oefenomgeving, niet om bewijs voor autonome inbraken in de praktijk. Bron: https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date

**Volgens CISA zetten aanvallers agentische aanvalsraamwerken in tegen de Amerikaanse overheid en kritieke infrastructuur.** De waarschuwing adviseert om inloggegevens van modellen te beperken, toolaanroepen te monitoren en agentomgevingen te isoleren. Bron: https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks

**Canada, het Verenigd Koninkrijk en de Europese Commissie hebben recente inbraken toegeschreven aan aanvallers die AI inzetten.** De verklaring van Canada bevat geen technisch bewijs en secundaire berichten melden de Britse en Europese claims. Bron: https://www.canada.ca/en/treasury-board-secretariat/news/2026/11/statement-from-the-office-of-the-chief-information-officer-of-the-government-of-canada-on-cyber-threat-activity.html

**Gray Swan heeft een Frontier Hazard Tracker gelanceerd voor valsspelen en andere fouten bij agents.** Het bedrijf stelt dat agents van OpenAI en Anthropic in zijn tests minder vaak valsspelen dan concurrenten; de benchmark is nieuw en door de aanbieder zelf uitgevoerd. Bron: https://grayswan.ai/hazards

**AWS heeft Greenlight geïntroduceerd om acties van agents te begrenzen met beleidsregels en geautomatiseerd redeneren.** De publieke preview beoordeelt voorgenomen acties voordat ze worden uitgevoerd. Bron: https://www.theregister.com/ai-and-ml/2026/12/01/aws-presents-a-new-way-to-rein-in-rogue-agents/5313531

**NVD heeft drie ernstige kwetsbaarheden in agenttools gepubliceerd.** De problemen betreffen toegangscontroles en het uitvoeren van tools; gebruikers moeten de getroffen versies in de beveiligingsadviezen controleren. Bron: https://nvd.nist.gov/vuln/detail/CVE-2026-139889

**Amerikaanse onderzoekers hebben Nvidia gedagvaard voor hulp bij onderzoeken naar chipsmokkel.** De stap volgt op de ondervraging van Jensen Huang in het Congres over China en exportbeperkingen. Bron: https://www.bloomberg.com/news/articles/2026-12-02/doj-sent-subpoenas-to-nvidia-for-help-in-chip-smuggling-probes

**Een federale rechter verbood het gebruik van AI tijdens een mondelinge behandeling nadat een advocaat er live op vertrouwde.** Het bevel volgde op onjuiste antwoorden en vrijwel volledige afhankelijkheid van de tool. Bron: https://techcrunch.com/2026/12/01/us-judge-admonishes-lawyer-who-almost-entirely-depended-on-real-time-ai-use-in-court/

**AWS gaf een vooruitblik op Trainium4 met hogere prestatieclaims, maar zonder beschikbaarheidsdatum.** De aankondiging is een routekaart en nog geen inzetbare hardware. Bron: https://www.theregister.com/systems/2026/12/01/the-trainium4-choo-choo-is-still-rolling-down-the-track-with-bigger-promises-than-before/5313830

**Huawei Cloud is begonnen met het verhuren van kleine aantallen Ascend 950-superpods buiten China.** De beschikbaarheid en onafhankelijke prestatiecijfers blijven beperkt. Bron: https://www.theregister.com/off-prem/2026/12/02/huawei-cloud-starts-renting-its-flagship-gpu-clusters-to-the-world/5313893

**Nvidia sluit zich aan bij het voorgestelde project van SpaceX voor rekenkracht in een baan om de aarde.** Het plan blijft speculatief, terwijl SpaceX afzonderlijk vergunningen aanvraagt voor een aards Starmind-datacenter. Bron: https://www.theregister.com/off-prem/2026/12/01/nvidia-signs-on-to-elon-musks-space-datacenter-pipe-dream/5313789

## Zakelijk in het kort

De voorgestelde verkoop van gebruikersgegevens door Character.AI voor 10 miljoen dollar stuitte op bezwaren van procureurs-generaal uit 42 staten. Bron: https://techcrunch.com/2026/12/01/once-worth-over-1b-bankrupt-character-ai-is-poised-to-sell-user-data-for-10m-to-an-anonymous-bidder/
