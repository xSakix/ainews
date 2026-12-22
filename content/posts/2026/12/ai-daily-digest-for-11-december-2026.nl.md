+++
title = "Dagelijks AI-overzicht – 11 december 2026"
slug = "dagelijks-ai-overzicht-11-december-2026"
description = "Adobe verwacht na een jaar van groei dat de abonnementsomzet uit creatieve software gelijk blijft. Google lanceert twee transcriptiemodellen en Ai2 geeft een voorproefje van de volgende Olmo."
tags = ["business", "models", "agents", "research"]
date = 2026-12-11T04:05:55+01:00
draft = false
+++

## Belangrijkste nieuws

**Adobe verwacht dat de groei van de abonnementsomzet uit creatieve software stilvalt.**

Abonnementen op de Creativity-producten van Adobe, waaronder Photoshop en Premiere Pro, brachten in boekjaar 2026 11,89 miljard dollar op, een stijging van 9 procent. Bij de toelichting op de cijfers van donderdag zei de directie voor boekjaar 2027 ongeveer dezelfde omzet te verwachten. In het afgelopen kwartaal bedroeg de groei nog 6 procent.

Met zijn gratis producten bereikt Adobe inmiddels maandelijks 140 miljoen gebruikers, 70 procent meer dan voorheen. Hoeveel van hen voor een upgrade willen betalen, is nog de vraag. Volgens Adobe is de omzet uit producten met AI meer dan verdrievoudigd tot ruim 450 miljoen dollar. Het gebruik van die functies kost het bedrijf ook geld. De directie verwacht dat hogere kosten voor de cloud en inferentie de brutomarge met ongeveer één procentpunt drukken.

Bronnen: https://www.sec.gov/Archives/edgar/data/0000796343/000079634326000177/adbeex991q426.htm, https://www.fool.com/earnings/call-transcripts/2026/12/10/adobe-adbe-q4-2026-earnings-call-transcript/

**De mensen die Anthropic interviewde, zagen voor zichzelf vaker economisch voordeel dan voor anderen.**

Anthropic interviewde in oktober 490.074 mensen. Van degenen die vertelden hoe AI hun eigen economische situatie beïnvloedde, zei 76 procent er baat bij te hebben gehad. Als deelnemers over iemand anders spraken, ging het in ruim vier op de vijf verhalen over een verlies.

De percentages hebben een verschillende grondslag. Eén persoon kan over meerdere kennissen vertellen en een opvallende tegenslag blijft misschien beter hangen dan een gewone werkdag. Mensen in de kunst, de vormgeving en de media meldden twee keer zo vaak als anderen dat ze zelf nadeel hadden ondervonden. Deelname was vrijwillig. Uit de gepubliceerde cijfers valt niet af te leiden hoeveel werkenden in de bevolking als geheel in inkomen voor- of achteruitgingen.

Bron: https://institute.anthropic.com/your-thoughts-on-ai

**Google brengt afzonderlijke transcriptiemodellen uit voor gesprekken en opnamen.**

Gemini Transcribe Live 1 verwerkt spraak in 88 talen zodra die binnenkomt. Google stemde het model af op het 8 kHz-geluid dat bij telefonie gebruikelijk is. Het andere model, Gemini Transcribe 1, accepteert opnamen van maximaal acht uur in 93 talen en geeft voor elk woord een tijdstempel.

Beide modellen accepteren tot 1.000 termen. Zo kan een klantenservice de productnamen meegeven die bellers waarschijnlijk zullen noemen. Google verwijst naar metingen van Artificial Analysis, met een woordfoutpercentage van 2,6 procent voor livegeluid en 2,2 procent voor opnamen. De omstandigheden verschillen per test. De aankondiging vermeldt geen prijzen of limieten voor het aantal verzoeken per tijdseenheid.

Bron: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/

**Ai2 trainde de volgende Olmo in 17,8 dagen op 14 biljoen tokens.**

Het Allen Institute for AI gebruikte 3.072 TPU v4-chips van Google Cloud voor de voortraining van een model met 72,6 miljard parameters. Per token zijn er 4,1 miljard actief. Alleen elke achtste laag verwerkt via het gangbare volledige aandachtsmechanisme de hele reeks.

Volgens Ai2 evenaren of overtreffen de eerste scores die van Olmo 3 32B, terwijl de training ongeveer 70 procent minder rekenwerk vergde. Het instituut gaf weinig details over de benchmarks en de vervolgtraining was net begonnen. Onderzoekers met niet-commerciële projecten kunnen vroege modelversies aanvragen. Ai2 wil de gewichten, code en trainingsdata begin 2027 publiceren. Dan kunnen andere teams de vergelijking onderzoeken.

Bronnen: https://allenai.org/blog/google-cloud-neurips, https://huggingface.co/blog/allenai/google-cloud-neurips

**DiffCI adviseerde bij 58 procent van de wijzigingen de volledige testreeks te draaien.**

Een programmeeragent kan de aangepaste functie testen en een fout missen in een pakket dat die functie aanroept. DiffCI Core bekijkt de wijziging, het netwerk van afhankelijkheden en de configuratie voor continue integratie. Op basis daarvan stelt het voor welke tests er moeten draaien voordat de code naar de centrale repository gaat. Het kan ook adviseren alles te testen.

Toen de ontwikkelaars eerdere wijzigingen opnieuw doorliepen, selecteerden de beperktere testrondes 2,2 procent van de testbestanden en daalde de testduur met 93 procent. Bij geen van de wijzigingen in die selectie faalde een test. De tijdmeting zegt dus niet hoe betrouwbaar de selectie regressies opspoort. Bij een afzonderlijke controle op het eigen project van de ontwikkelaars bleef bij één van de 142 beslissingen om tests over te slaan een fout onopgemerkt. Het open-sourcehulpmiddel adviseert. Het projectteam beslist.

Bron: https://github.com/DiffCI/core

**Volgens Epoch past er ieder jaar 2,3 keer zoveel aan tokens in een gigabyte cachegeheugen.**

Jason Li onderzocht de configuratiebestanden van 79 modellen met open gewichten die sinds juli 2023 zijn verschenen. Hij berekende hoeveel geheugen elke laag nodig heeft om informatie over eerdere tokens te bewaren. Het 90-procentsinterval dat Epoch met de bootstrapmethode berekende, komt uit op een jaarlijkse toename van het aantal tokens per gigabyte met een factor 1,9 tot 2,7.

De berekening gaat uit van een 8-bitscache. Een server heeft ook geheugen nodig voor de modelgewichten en tussentijdse berekeningen. Bovendien verschilt het aantal lagen per model. Een koper kan de bruikbare context van een specifieke machine dus niet elk jaar met 2,3 vermenigvuldigen. De schatting beschrijft één kostenpost bij het beschikbaar houden van een lang gesprek.

Bron: https://epoch.ai/data-insights/context-cache-efficiency-open-models

## Nieuwe modellen en releases

**Zyphra test een model dat in één doorgang code voorstelt en controleert.**

ZAYA1.5-8B-Diffusion accepteerde per doorgang 2,2 van de zeven voorgestelde tokens. Bij de 478 prompts van Zyphra daalde de gemelde snelheidswinst bij FP8-decodering van een factor 2,1 naar 1,4 bij 128 gelijktijdige verzoeken. De gewichten zijn openbaar onder Apache 2.0. Het volledige rapport volgt nog.

Bronnen: https://www.zyphra.com/our-work/zaya1.5-8b-diffusion, https://news.ycombinator.com/item?id=50843159

**Qwen geeft modelgewichten vrij om vectorafbeeldingen te maken.**

Qwen-SVG is bedoeld voor tekeningen die in SVG-code zijn beschreven. Gebruikers van Hacker News vergeleken de uitvoer aan de hand van losse voorbeelden met die van algemene Qwen-modellen. Een gecontroleerde vergelijking ontbrak.

Bronnen: https://news.ycombinator.com/item?id=50837516, https://github.com/QwenLM/Qwen-SVG

**Twee spraakprojecten publiceren gewichten voor lokaal gebruik.**

De LongCat-AudioDiT2-modellen van Meituan hebben een MIT-licentie en genereren Chinese en Engelse spraak op 24 kHz. TranscribePsy2 van QVAC valt onder de Apache-licentie en herkent 25 Europese talen met 627 miljoen parameters of acht talen met 254 miljoen.

Bronnen: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B, https://huggingface.co/blog/qvac/transcribepsy2

**NVIDIA vermeldt de 72 datasets achter zeven Nemotron-modellen.**

De catalogus bestrijkt de voortraining en de latere fasen die bepalen hoe de modellen antwoorden. Van de in totaal ongeveer 20 biljoen tokens waarmee Ultra is getraind, komen er volgens NVIDIA 9,1 biljoen uit Nemotron-CC.

Bron: https://huggingface.co/blog/nvidia/open-data-behind-nemotron-models

**Claude Code hervat onderbroken werkprocessen en Codex kan nu plug-ins doorzoeken.**

Claude Code 2.1.345 kan een werkproces hervatten zonder afgeronde agenttaken te herhalen. In Codex 0.177.0 kunnen cloudgebruikers geïnstalleerde plug-ins doorzoeken en wisselen tussen gesprekken en taken.

Bronnen: https://github.com/anthropics/claude-code/releases, https://github.com/openai/codex/releases

**llama.cpp ondersteunt nu DSpark.**

Versie b13145 verandert ook hoe DeepSeek41 prompts verwerkt. De toelichting beschrijft een optimalisatie, maar toont geen snelheidswinst aan voor elk apparaat.

Bron: https://github.com/ggml-org/llama.cpp/releases

## Onderzoek

**Twee studies laten zien dat tests kunnen overschatten hoeveel een model is vergeten.**

Een agent haalde verzonnen feiten terug uit tien van dertien bewerkte tussentijdse versies van kleine modellen. Op TOFU zag een ander team dat een model zakte bij een controle van alle twintig auteurs samen, maar slaagde bij 189 van de 190 mogelijke paren. Beide experimenten gebruikten gecontroleerde datasets.

Bronnen: https://arxiv.org/abs/2612.15395, https://arxiv.org/abs/2612.14433

**Een model kan intern een conclusie vastleggen en toch een ander antwoord kiezen.**

In ToMA leidden modellen soms correct af wat iemand anders geloofde, om vervolgens in strijd met die inschatting te handelen. Op Corr2Cause haalde een classificator op basis van de interne toestand van Llama een gebalanceerde nauwkeurigheid van 91,2 procent, terwijl het model zelf steeds “nee” antwoordde. De classificator had zelf van 4.000 voorbeelden geleerd.

Bronnen: https://arxiv.org/abs/2612.14374, https://arxiv.org/abs/2612.13667

**Bij getallen lijken taalmodellen op mensen, bij een woordspel lopen de resultaten uiteen.**

Pythia-12B reproduceerde patronen in de frequentie waarmee getallen in zijn trainingsmateriaal voorkomen. In As One kwamen twee modellen meestal in twee of drie ronden op hetzelfde woord uit. Mensen hadden ongeveer acht ronden nodig. Geen van beide resultaten bewijst dat hetzelfde denkproces aan het werk is.

Bronnen: https://arxiv.org/abs/2612.13889, https://arxiv.org/abs/2612.15785

**De taal bepaalt mede wat een beoordelaar kan waarnemen.**

Volgens een preprint kost redeneren in het Thai en het Telugu minder tokens dan eenvoudige tokentellingen voorspellen. Een andere studie meldt dat een controlesysteem 85–89 procent van de schadelijke Engelstalige verzoeken signaleerde en 45–60 procent van die in het Kinyarwanda. In een apart onderzoek onder zeventien modellen was extra rekenkracht een betrouwbaardere voorspeller van nauwkeurigheid dan van eerlijkheid.

Bronnen: https://arxiv.org/abs/2612.13913, https://arxiv.org/abs/2612.15628, https://arxiv.org/abs/2612.15899

**Twee technische teams melden winst onder specifieke testomstandigheden.**

Maximaal twintig agenten bouwden in 49 uur een simulatieprogramma voor moleculen. Bij een selectie van eiwitten werkte het 3,8 tot 4,4 keer zo snel als OpenMM. Twee eerdere versies waren door ontoereikende tests gekomen. Los daarvan draaide Strata een model van 188 GB met 30 tokens per seconde op één machine met 128 GB geheugen, door een deel van de expertmodules uit de opslag te halen.

Bronnen: https://arxiv.org/abs/2612.15283, https://arxiv.org/abs/2612.15161

**Onderzoekers testen wat agenten bij opeenvolgende stappen onthouden.**

Hulpmiddelen die zoekagenten opnieuw ontwierpen, boekten van generatie op generatie wisselende vooruitgang. LiTe verminderde het aantal interne redeneerstappen met gemiddeld 30 procent. CarryKV onderzocht bij 120 paren synthetische gesprekken of bewaarde cachetoestanden hielpen onthouden wie wat had gedaan.

Bronnen: https://arxiv.org/abs/2612.14010, https://arxiv.org/abs/2612.12902, https://arxiv.org/abs/2612.15230, https://arxiv.org/abs/2612.12575, https://arxiv.org/abs/2612.12618

**Robotonderzoek maakt onderscheid tussen een beweging voorspellen en die uitvoeren.**

In een experiment met doorlopend leren namen de fouten bij de uitvoering toe tot wel het 35-voudige. Een decoder die voorspelde toekomstige situaties uitleest, ging hooguit een factor 2,1 achteruit. In ander onderzoek paste EDIT tijdens het gebruik de besturingsstrategie van een robot aan om minder goed werkende sensoren of actuatoren te compenseren.

Bronnen: https://arxiv.org/abs/2612.13298, https://arxiv.org/abs/2612.14417, https://arxiv.org/abs/2612.13645

**Een tweede doorgang door 22 lagen evenaarde een veel grotere uitbreiding.**

Bij een model met 700 miljard parameters voegde de herhaling 0,74 procent aan parameters toe. Op drie agentbenchmarks evenaarde het model een ontwerp met 38 procent extra parameters. De vergelijking geldt voor die taken en toont niet aan dat de gebruikskosten gelijk zijn.

Bron: https://arxiv.org/abs/2612.13385

**Analyseagenten meldden patronen in 18 van de 28 datasets zonder patroon.**

Zowel een statistische prompt als een doorlopend bijgehouden hypotheseregister voorkwam in 28 proeven alle foutieve ontdekkingen. Met het register vonden de agenten 55,6 procent van de bewust aangebrachte signalen terug, tegen 13,9 procent met de prompt. De onderzoekers werkten uitsluitend met synthetische databases.

Bron: https://arxiv.org/abs/2612.15333

**Drie studies onderzoeken wat benchmarkscores meten.**

Negen beeldmodellen gaven in 85 procent van de vergelijkingen de voorkeur aan westerse afbeeldingen, zelfs bij een gelijk perspectief. Bij een analyse van 5.152 interfacetaken bleek het zelden nodig pixels te onthouden. Op AfroBench daalde de voorspellingsfout op de Brier-schaal met 60,3–92,2 procent wanneer de onderzoekers verschillende signalen van zekerheid combineerden, vergeleken met alleen de eigen inschatting van het model.

Bronnen: https://arxiv.org/abs/2612.15029, https://arxiv.org/abs/2612.16433, https://arxiv.org/abs/2612.12449

**OpenAI test de reconstructie van moleculaire structuren.**

Bij drie standaardmonsters week de resolutie van GPT-6.2 Astra volgens OpenAI minder dan 0,1 ångström af van de geregistreerde resoluties. Het bedrijf ontwikkelde de benchmark met honderd taken samen met Ligo Biosciences en testte zelf zijn model.

Bron: https://openai.com/index/reconstructing-molecular-structures-with-ai/

## Economie en werk

**Economen van Anthropic modelleren hoe AI onderzoek kan versnellen.**

De auteurs schatten dat AI het tempo waarin de capaciteiten van modellen bij Anthropic toenemen nu al zou kunnen verdubbelen. Hun prognoses tot 2028 hangen af van de snelheid waarmee onderzoekstaken worden geautomatiseerd en van de mate waarin het resterende werk de vooruitgang vertraagt.

Bron: https://www.anthropic.com/research/acceleration-in-ai-capabilities

**Spotify schrapt ongeveer 400 banen bij een stijgende omzet.**

Volgens Fortune treffen de ingrepen 5 procent van het personeel. In 2027 staan mogelijk nog eens 250 banen op het spel. De kwartaalomzet steeg met 16 procent tot 4,97 miljard euro. In hun memo legden de bestuurders geen expliciet verband tussen de ontslagen en AI.

Bron: https://fortune.com/2026/12/10/spotify-is-laying-off-5-of-its-staff-and-another-250-jobs-could-go-in-2027-as-its-co-ceos-confront-the-industrys-biggest-shift-since-piracy/

**Nscale schort een project in West Virginia op.**

Volgens mediaberichten ligt het werk aan het geplande datacenter voor Anthropic stil vanwege financieringsproblemen. TechCrunch meldt dat de bouw tot in 2027 stil zou kunnen liggen en dat het bestuur een verkoop overweegt. Een besluit over verkoop is nog niet genomen.

Bronnen: https://hnonline.sk/finweb/zahranicna-ekonomika/96317953-britska-firma-nscale-pozastavuje-vystavbu-datoveho-centra-pre-anthropic-dovodom-su-problemy-s-financovanim, https://techcrunch.com/2026/12/10/nscales-anthropic-data-center-on-hold-as-nvidias-austerity-bites/

**Broadcom meldt een kwartaalomzet van 22,3 miljard dollar uit AI-chips.**

Volgens het bedrijf steeg de omzet met 245 procent op jaarbasis. De prognose van 125 miljard dollar voor het volgende boekjaar betreft AI-producten en is afhankelijk van toekomstige bestellingen.

Bron: https://www.theregister.com/systems/2026/12/10/broadcom-thinks-ai-labs-cant-afford-to-run-gpus-because-custom-chips-are-more-efficient/5315779

**NVIDIA maakt tekortkomingen in de financiële controles bekend.**

In het document dat het bedrijf op 9 december indiende, staat ook dat een Amerikaanse grand jury stukken heeft opgevraagd over Megaspeed. Daarmee staat vast dat er een onderzoek loopt. De uitkomst is nog open.

Bron: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm

## Wat mensen bouwen

**Twee geheugenhulpmiddelen gaan verschillend om met oude sessies.**

Cocomem doorzoekt met SQLite de onbewerkte logboeken van vijf programmeerhulpmiddelen. Hindsight 1.3.2 haalt feiten uit de gegevens, combineert semantisch zoeken met zoekopdrachten op trefwoord, graafstructuur en tijd, en ondersteunt nu Pydantic AI 2.x.

Bronnen: https://github.com/cocoindex-io/cocomem, https://github.com/hindsightai/hindsight

**RuleCheck test instructies en context-mode beperkt de uitvoer van hulpmiddelen.**

RuleCheck vergelijkt uitvoeringen van Claude Code met en zonder projectregels. Context-mode bewaart de volledige resultaten in een lokale zoekindex, zodat een agent kortere passages kan opvragen.

Bronnen: https://github.com/moelsaka01/rulecheck, https://github.com/mksglu/context-mode

**Desktopassistenten bieden meer mogelijkheden voor lokale modellen.**

Locally Uncensored 3.1.6 voegt Qwen4-35B-A3B toe aan de desktopapplicatie. KrewBot voor macOS bewaart zijn geheugen in Markdown en kan bij meerdere aanbieders conceptmails opstellen.

Bronnen: https://github.com/PurpleDoubleD/locally-uncensored, https://github.com/krewbot-organization/LocalMuse

**Archify tekent systemen en a2a-gateway verbindt agenten.**

Archify 3.3.5 valideert gestructureerde gegevens voordat het een zelfstandig HTML-diagram maakt. De in Rust geschreven gateway helpt clients van Agent2Agent 1.0 agenten te vinden en hanteert voor elke client afzonderlijke gebruikslimieten.

Bronnen: https://github.com/tt-a1i/archify, https://github.com/csa7mdm/a2a-gateway

**Twee Rust-projecten brengen agenten naar editors en terminals.**

GoshCoder kan werk delegeren aan andere geïnstalleerde programmeeragenten. Romacs 0.1.0 beheert de buffers van de editor in Rust en laat zware Lisp-bewerkingen aan aparte werkprocessen over.

Bronnen: https://github.com/goshitsarch-eng/GoshCoder, https://thanosapollo.org/posts/romacs-intro/

**Dotdot geeft een oude Echo Dot een nieuwe functie.** Een apparaat van de tweede generatie kan dienen als spraakterminal voor een Linux-computer waarop een lokaal spraaksysteem of de spraakmodus van ChatGPT draait. Bron: https://github.com/buddyh/dotdot

## Het lezen waard

**Een ontwikkelaar vond verborgen instructies voor agenten op GitLab-pagina’s voor probleemtickets.**

Mubelotix herleidde de tekst tot GitLab 19.2 en vond hem op verschillende onafhankelijk gehoste sites. GitLab erkende dat de tekst zijn opdrachtregelprogramma te nadrukkelijk aanprees en stelde een wijziging voor.

Bronnen: https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/, https://news.ycombinator.com/item?id=50843712

**Twee benchmarks voor Rubin meten verschillende vormen van snelheid.**

Meta en NVIDIA melden dat softwareverbeteringen de trainingsdoorvoer op het oudere platform verdubbelden, waarna nieuwe hardware die nog eens verdubbelde. Een afzonderlijke vLLM-test meldt tot 8,08 keer zoveel doorvoer per GPU bij het afhandelen van verzoeken uit agentlogboeken met een model van 2,78 biljoen parameters.

Bronnen: https://pytorch.org/blog/meta-and-nvidia-accelerate-a-muse-spark-open-pretraining-workload-4x-on-vera-rubin-nvl72-with-torchtitan/, https://vllm.ai/blog/2026-12-10-kimi-k31-pro-vera-rubin

**Onderzoekers publiceren de afzonderlijke testuitvoeringen achter veiligheidsscores.**

Hugging Face en EvalEval gaven zestien van de negentien benchmarks uit een EU-studie vrij. Een geautomatiseerd experiment verhoogde de F1-score voor detectie van 0,6 naar 63,2. Bij onbekende taken was de winst kleiner. Latent Space testte afzonderlijk drie modellen met 1.135 aanroepen van hulpmiddelen.

Bronnen: https://huggingface.co/blog/evaleval-eu-ai-office, https://www.lesswrong.com/posts/StkNQJqrpQjzswHE2/automated-monitor-researcher-1, https://latent.space/p/decision-models-security/

**Een essay onderzoekt wat buiten beeld blijft bij experimenten met synthetische gegevens.** De auteurs vergelijken ongeveer dertien eigenschappen van natuurlijke data, waaronder lokale samenhang en opbouw uit delen, met de patronen die in kunstmatige voorbeelden behouden blijven. Bron: https://www.lesswrong.com/posts/BXLhEvq9cnQQLCN3M/interpretability-needs-a-model-of-natural-data-structure

**Eugene Spafford herleidt pas gemelde kwetsbaarheden tot oude softwarebeslissingen.**

Volgens de hoogleraar aan Purdue University brengen codebeoordelingen met AI tientallen jaren aan uitgestelde reparaties aan het licht. Lezers bespreken hoe beheerders de extra meldingen kunnen verwerken.

Bronnen: https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf, https://news.ycombinator.com/item?id=50842801

**Een iOS-ontwikkelaar vraagt zich af wat een agent van een app nodig heeft.** Sam Henri Gold put uit zijn werk met App Intents bij The New York Times in 2024 om na te gaan wat een voorgesteld herontwerp van ontwikkelaars zou vergen. Bron: https://samhenri.gold/blog/20261209-rebuild-what-exactly/

**Cloudflare publiceert zijn werkwijze voor codebeoordeling.** Scripts delen het werk op en voegen de resultaten weer samen. Beoordelaars met alleen leesrechten controleren elk onderdeel tweemaal. Daarna volgt een aparte ronde voor problemen die meerdere bestanden raken. Bronnen: https://blog.cloudflare.com/new-security-audit-skill/, https://github.com/cloudflare/security-audit-skill

## Hacker News

**Ontwikkelaars verschillen van mening over het meten van productiviteit.**

Een adviesbureau meldt dat het meer dan tien keer zoveel produceert als voorheen. Een tweede discussie gaat over de vraag of geautomatiseerde tests delen van de beoordeling van pull requests kunnen vervangen. De voorbeelden komen van afzonderlijke teams.

Bronnen: https://news.ycombinator.com/item?id=50835699, https://news.ycombinator.com/item?id=50780860

**Lezers bespreken het Amerikaanse wetsvoorstel SAFE AI Act.** Het voorstel in het Huis van Afgevaardigden zou voorafgaand aan de uitrol een melding en tests verplicht stellen en nieuwe aansprakelijkheid voor ontwikkelaars invoeren. De discussie betreft voorgenomen wetgeving. Bronnen: https://news.ycombinator.com/item?id=50833479, https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf

**Een ingenieur van Google licht zijn vertrek toe.** Na veertien jaar bij Google noemt Jeff Klingner zijn zorgen over militaire toepassingen van AI en over systemen die zichzelf verbeteren. Hij beschrijft zijn persoonlijke redenen om op te stappen. Bronnen: https://news.ycombinator.com/item?id=50839045, https://whyileftgoogle.ai/

**Open Executive biedt hosting aan voor 100 dollar per maand.** Lezers vragen zich af welke managementbeslissingen een bedrijf aan een agent zou moeten overlaten. Het project stelt ook de code beschikbaar. Bronnen: https://news.ycombinator.com/item?id=50780803, https://openexecutive.ai

## YouTube

**AI Engineer organiseert twee sessies over codebeoordeling.**

Philipp Schmid van Google DeepMind bouwt een beoordelaar voor pull requests met eigen toegangsgegevens. Andrew Finch van Sonar bespreekt controles na de uitrol. De sessiebeschrijvingen geven geen vergelijkende foutpercentages.

Bronnen: https://www.youtube.com/watch?v=8y9S9nh60zQ, https://www.youtube.com/watch?v=c3Zw3I_aowU

**Twee oprichters bespreken hoe agenten het werk van softwareontwikkelaars veranderen.**

Bij Latent Space legt Fabian Hedin van Lovable uit hoe zijn team kiest tussen parallelle pogingen. Bij No Priors geeft Scott Wu van Cognition zijn visie op de toekomst van banen in de softwareontwikkeling. Beiden spreken over hun eigen sector.

Bronnen: https://www.youtube.com/watch?v=BSh9_j5MtOA, https://www.youtube.com/watch?v=NDv2pe5dN9w

**Stanford koppelt leertechnieken aan vragen over auteursrecht.**

In twee colleges van CS193T onderzoekt Cynthia Bailey hoe studenten met AI moeilijke vaardigheden kunnen oefenen en hoe het Amerikaanse auteursrecht van toepassing is op trainingsmateriaal.

Bronnen: https://www.youtube.com/watch?v=RMt6D0oxBDg, https://www.youtube.com/watch?v=QCv-HMzsJ9U

**Onderzoekers uit Oxford melden meer fouten bij vriendelijke chatbots.** Een korte video van het Oxford Internet Institute beschrijft 400.000 antwoorden en tot 30 procent meer fouten. De beknopte toelichting bevat te weinig details om dat maximum onafhankelijk te controleren. Bron: https://www.youtube.com/watch?v=4LXsmDZpUjQ

**Een Duitstalige video behandelt de overstap naar nieuwe versleutelingsstandaarden.** Bij c’t 3003 bespreekt Malte Kirchner een gezamenlijke oproep om de overgang te versnellen. De beschrijving laat een bewering over RSA onbeslist. Bron: https://www.youtube.com/watch?v=eOL8i1YAMoM

## In het kort

**Anthropic herziet zijn risicobeoordeling en Britse onderzoekers publiceren ontwerprichtlijnen.**

Anthropic beoordeelt het risico van geautomatiseerd AI-onderzoek nu als onzeker en het risico dat de doelen van een model op catastrofale wijze afwijken van de menselijke bedoelingen als laag. Het bedrijf schrijft de wijziging toe aan de toegenomen capaciteiten. Het Britse AI Security Institute legde drie voorstellen ter discussie voor.

Bronnen: https://www.anthropic.com/news/risk-report-updates, https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices

**Met versie 2.22 gaat TensorFlow de onderhoudsfase in.** Volgens The Register plant Google nog kritieke reparaties en updates van afhankelijkheden. Een einddatum voor de ondersteuning is niet bekendgemaakt. Bron: https://www.theregister.com/ai-and-ml/2026/12/10/pour-one-out-for-tensorflow-as-google-stops-working-on-its-groundbreaking-ml-library/5315937

**Datacenterplannen wachten op lokale besluiten over ruimtelijke ordening en netaansluitingen.**

Volgens Tom’s Hardware stemden zeven leden voor en twee tegen de bestemmingswijziging voor een beoogde locatie van 6 GW in Arizona. Data Center Dynamics meldt dat in Groot-Brittannië 75,8 GW in de wachtrij staat voor een netaansluiting en 1,7 GW in aanbouw is. De cijfers komen uit korte samenvattingen bij nieuwskoppen en betreffen verschillende projectfasen.

Bronnen: https://www.tomshardware.com/tech-industry/data-centers/spacex-wins-vote-for-controversial-usd50-billion-6-gigawatt-colossus-3-ai-data-center-in-arizona-despite-huge-public-opposition-residents-boo-approval-after-nearly-10-hour-hearing-which-saw-concerns-raised-over-water-power-and-wildlife, https://www.datacenterdynamics.com/en/news/ofgem-uk-data-center-queue-totals-758gw-with-only-17gw-under-construction/

## Om in de gaten te houden

Ai2 wil de gewichten, data en code van de volgende Olmo begin 2027 vrijgeven.
