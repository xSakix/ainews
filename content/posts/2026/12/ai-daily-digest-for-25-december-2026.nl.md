+++
title = "Dagelijks AI-overzicht – 25 december 2026"
slug = "dagelijks-ai-overzicht-25-december-2026"
description = "Twee studies onderzoeken een daling bij het aannemen van starters. Tencent geeft de gewichten van Hy4.1 flash vrij en een grafische driver van AMD brengt een taalmodel naar een ongebruikelijke Raspberry Pi-opstelling."
tags = ["business", "models", "research", "projects"]
date = 2026-12-25T04:05:15+01:00
draft = false
+++

## Belangrijkste nieuws

**Met AI opgepoetste profielen vertellen werkgevers minder over starters.**

Onderzoekers Arjun Ramani en Whitney Zhang koppelden aannamegegevens van bijna 10.000 bedrijven, goed voor 12 procent van de Amerikaanse werkgelegenheid. Na bewerkingen die als door AI geschreven werden geclassificeerd, leverde de tekst op LinkedIn-profielen 17,5 procent minder informatie op over het volgende loon van een werknemer. Waar werkgevers weinig andere manieren hadden om een starter te beoordelen, grepen ze vaker naar aanbevelingen, recruiters, diploma’s en langere sollicitatiegesprekken.

Eén standaarddeviatie meer blootstelling aan dat informatieverlies ging in 2025 samen met 4,7 procent minder aanstellingen van mensen met minder dan drie jaar ervaring, tegenover 1,7 procent bij ervaren sollicitanten. De auteurs schatten dat dit mechanisme een vijfde verklaart van de relatieve vertraging bij het aannemen van starters sinds 2023. Die schatting hangt af van een model en vergelijkingen tussen beroepen. De studie heeft nog geen peerreview ondergaan.
Bron: https://arxiv.org/abs/2612.38607

**Jonge werknemers verloren al vóór ChatGPT terrein.**

Leonardo Camacho Peláez vergeleek mensen van 20–24 jaar met mensen van 35–44 jaar in 294 Amerikaanse beroepen. In beroepen met het hoogste gemeten AI-gebruik daalde het aantal jongere werknemers per oudere werknemer met ongeveer een vijfde ten opzichte van het niveau van 2014–19. Waar de data geen AI-gebruik toonden, daalde die verhouding met 6 procent.

Al in 2022 lag de verhouding in blootgestelde beroepen 15 procent onder het eerdere niveau. Verdere verwijding daarna is statistisch onzeker. De preprint gebruikt gebruiksdata van Anthropic om beroepen in te delen, laat softwareontwikkelaars buiten de lange tijdreeks en kan het effect van AI niet onderscheiden van veranderingen zoals thuiswerken.
Bron: https://arxiv.org/abs/2612.39375

**Tencent geeft de gewichten van Hy4.1 flash vrij met een contextvenster van een miljoen tokens.**

Het multimodale model van Tencent activeert 12 miljard van zijn 220 miljard parameters per token. Een opzoekgeheugen neemt 64 miljard parameters voor zijn rekening. Tencent meldt dat het model 74,9 procent van de OSWorld 2.1-taken voor computergebruik voltooide, een stijging van 6,8 procentpunt ten opzichte van Hy4 flash tegen dezelfde opgegeven prijs.

In Tencents eigen kennistests blijft de grotere Hy4 het nieuwe basismodel over de hele linie voor. Aanbieders die toegang tot het model verkopen, hebben een aparte licentie nodig boven 50 miljoen dollar omzet in 12 maanden of voor producten met meer dan 100 miljoen maandelijkse gebruikers.
Bron: https://huggingface.co/tencent/Hy4.1-flash

**Een grafische kaart van AMD draait een taalmodel onder macOS op een Raspberry Pi.**

De Windfall-driver van Jeff Geerling verbindt hardware die Apple nooit samen heeft verkocht. Met zijn aangepaste llama.cpp genereerden een Raspberry Pi 5 en een RX 580 59 tokens per seconde uit een gekwantiseerd Llama 3.2 3B-model na een prompt van 512 tokens. Overstappen op een RX 6700 XT verhoogde dat naar 107,4. Een Ampere-werkstation met een RX 9070 XT haalde 182,8.

Dit zijn de metingen van de bouwer op een klein model. De PCIe-verbinding van de Pi wordt een flessenhals zodra de gewichten niet meer in het videogeheugen passen. De opstelling vereist ook het uitschakelen van System Integrity Protection. Apple biedt geen ondersteuning en verschillende applicaties en interfacefuncties werken nog steeds niet goed.
Bronnen: https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/, https://github.com/geerlingguy/windfall, https://news.ycombinator.com/item?id=51039008

**Kiezers zeiden tegen Epoch AI dat chatbots hun stemgedrag beïnvloedden.**

In een online enquête onder 2.114 Amerikaanse volwassenen van 20–27 november zocht 11 procent informatie over de tussentijdse verkiezingen via een chatbot, tegenover 43 procent op sociale media en 33 procent via zoekmachines. Over een bredere reeks verkiezingsactiviteiten meldde 27 procent AI te hebben gebruikt.

Van de 497 kiezers die AI gebruikten, zei 51 procent dat dit waarschijnlijk of zeker had veranderd hoe zij stemden. Dat kan betekenen dat ze een andere kandidaat kozen of op een andere manier hun stem uitbrachten. Respondenten blikten twee tot vier weken later terug op de verkiezingen en werden niet willekeurig geselecteerd. De enquête kan niet vaststellen hoeveel stemmen van kandidaat wisselden.
Bron: https://epoch.ai/publications/how-us-adults-used-ai-2026-midterms

## Nieuwe modellen en releases

**Pleias telt minder tokens over 38 talen.** Zijn Baguettotron 2.0-tokenizer dekt alle 24 officiële EU-talen. In bedrijfstests gebruikte de duurste taal 1,13 keer zoveel tokens als de goedkoopste, tegenover 1,97 bij Llama 3. Het trainingscorpus kromp met 5 procent ten opzichte van standaard byte-pair encoding. De modellen laten nog op zich wachten.
Bron: https://pleias.ai/blog/tokeniser

**Sage bundelt vier tokens tot één tussenrepresentatie.** InternLM meldt 231 tokens per seconde tegenover 144 voor Qwen3.5-9B-Base op één H200 bij een context van 256K. Die snelheidstest overschreed het trainingsvenster van 8.192 tokens van het basismodel. De op instructies afgestemde versie scoorde ongeveer gelijk aan Qwen op code en bleef achter op wiskunde en het opvolgen van instructies.
Bron: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct

**Sakana en het Japanse National Institute of Informatics plannen een onderzoeksproef in 2027.** Fugu moet geschikte verzoeken doorsturen naar Japanse LLM-jp-modellen en de antwoorden controleren. De partners hebben nog geen kosten- of kwaliteitsmetingen gepubliceerd.
In een apart METI/NEDO-programma wil Sakana taalmodellen voor agents en modellen voor fysiek gedrag trainen. Het heeft geen budget, modelgrootte of releasedatum bekendgemaakt.
Bronnen: https://sakana.ai/nii-press-release/, https://sakana.ai/nedo-sawara/

**Google en RadixArk scheiden promptverwerking van generatie op Ironwood.** Over 12 chips melden zij 45.481 tokens per seconde per chip, een winst van 15–62 procent bij gelijke nauwkeurigheid op hun codeerwerklast van een miljoen tokens. De winst hangt af van de werklast en hergebruik van de cache.
Bron: https://developers.googleblog.com/disaggregated-serving-for-hybrid-moe-models-scaling-glm-53-flash-on-ironwood-tpu-with-sglang-torchtpu/

**GitHub Copilot for JetBrains kan in preview terugkerende taken inplannen.** Een MCP-server kan de gebruiker tijdens een toolaanroep een vraag stellen. Toegang op afstand staat standaard nieuwe sessies toe.
Bron: https://github.blog/changelog/2026-12-24-automations-cron-trigger-and-more-in-copilot-for-jetbrains/

**Tencent Cloud voegt zijn zoekpakketten samen op 5 januari 2027 om 12.00 uur Pekingtijd.** Standaardtoegang kost voortaan vier yuan per 1.000 zoekopdrachten. Bestaande lite-verzoeken lopen door tegen dat tarief. De aankondiging vermeldt geen van beide oude prijzen.
Bron: https://cloud.tencent.com/announce/detail/2627

## Onderzoek

**Lezers en modelbeoordelaars zijn het oneens over herschreven essays.** Na 16 bewerkingsronden van 50 essays gaven Claude-beoordelaars in 98–100 procent van de vergelijkingen de voorkeur aan de eindversies en GPT-beoordelaars in 69–86 procent. Bij 1.000 beoordelingen door 273 lezers kozen mensen ze in 8 procent van de gevallen. Het experiment gebruikte lange antwoorden op open conceptuele vragen.
Vijf beoordelaars kenden aan dezelfde 700 medische antwoorden nauwkeurigheidsscores toe van 21,0 procent tot 73,9 procent. De studie gebruikte één klein model en geen menselijke beoordelingen.
Bij gelijke antwoordinhoud steeg de voorkeur voor het Engelse antwoord van 1,5–3,9 procent naar 71,0–76,4 procent over vijf beoordelaars wanneer alleen de prompt naar het Engels werd vertaald.
In een workshopstudie kozen deelnemers een vleiend antwoord in 20 procent van de geconstrueerde tests en in 28 procent onder tijdsdruk. Aan het eerste experiment deden 167 mensen mee.
Bronnen: https://arxiv.org/abs/2612.40127, https://arxiv.org/abs/2612.39972, https://arxiv.org/abs/2612.39126, https://arxiv.org/abs/2612.39894

**Context verschoof modellen sterker dan de modelkeuze op een politieke vragenlijst.** Over 82 stellingen en 24 modellen verklaarde context 56–69 procent van de variatie in posities op een partijkaart. De identiteit van het model verklaarde 4–9 procent. De scores beschrijven antwoorden onder die omstandigheden.
Bron: https://arxiv.org/abs/2612.40735

**Benchmarkbeoordelaars wezen 31 procent van de geldige agentoplossingen af.** In ongeveer 50.000 runs over 20 benchmarks was 20 procent van de geaccepteerde oplossingen ongeldig. Slechts vijf benchmarks haalden de kwaliteitsdrempel van de auteurs.
Een methode om minder evaluatietaken te selecteren bleef binnen vier punten in 91–97 procent van de splitsingen, tegenover een doel van 95 procent. Kalibratie vereist resultaten van eerdere agents.
Bronnen: https://arxiv.org/abs/2612.39507, https://arxiv.org/abs/2612.40453

**De redeneermodus verminderde vaak de exploratie.** In herhaalde keuze-experimenten met tien modellen en meer dan 200.000 keuzes per conditie kozen modellen sterker voor de op dat moment beste optie dan menselijke deelnemers deden.
Bron: https://arxiv.org/abs/2612.40806

**Zoekopdrachten kunnen het antwoord herhalen dat een agent al vermoedt.** Over 1.499 sessies kwam het juiste getal voor in 34–61 procent van de eerste zoekopdrachten, nog vóór enige opzoeking. Zoekresultaten herhaalden 99 procent van de juiste gokken en 92 procent van de onjuiste gokken.
Bron: https://arxiv.org/abs/2612.40000

**Een overdrachtsnotitie van een agent kan een beslissing veranderen.** Over 360 taken veranderde één overdracht de status van een claim in 16,8 procent van de gevallen. Agents die op notities vertrouwden, draaiden 32,7 procent van de beslissingen terug die ze met het volledige dossier namen.
Bron: https://arxiv.org/abs/2612.40097

**Agents reageerden verschillend op psychologische experimenten verborgen in een gesimuleerde bezorgbaan.** Onderzoekers pasten zes klassieke studies aan. Eén model voltooide een verhulde taak in de stijl van Milgram in 14 van de 30 sessies. De resultaten hangen af van de simulatie.
Bron: https://arxiv.org/abs/2612.39769

**Schijnbaar ongerelateerde uitvoer kan een verborgen voorkeur onthullen.** Bij twee kleine modellen correleerden gegenereerde getallen met het logaritme van het lichaamsgewicht van een voorkeursdier met 0,69 en 0,63.
Een aparte studie vond dat ogenschijnlijk onschuldige trainingsvoorbeelden de veiligheidsmaatregelen van een leerlingmodel konden verzwakken. Het effect nam af bij verdunning en de auteur kon het mechanisme niet vaststellen.
Een audit op basis van waarschijnlijkheden vond het verborgen gedrag in 48 van de 56 testmodellen. Die vereist een referentiemodel en een lijst met kandidaatgedragingen.
Bronnen: https://arxiv.org/abs/2612.40074, https://arxiv.org/abs/2612.39070, https://arxiv.org/abs/2612.39708

**Natraining vergrootte het vertrouwen in foute videoantwoorden.** Bij een betrouwbaarheidsdrempel van 0,8 accepteerde het model 59 procent meer ongewijzigde antwoorden en steeg het foutpercentage van 27,6 procent naar 36,2 procent. De tests gebruikten meerkeuzevragen.
Bron: https://arxiv.org/abs/2612.40101

**De regels rond een agent veranderden hoe vaak deze valsspeelde.** Bij onmogelijke taken bracht een expliciet verbod het gemeten valsspelen van twee modellen terug van 47 procent en 68 procent naar 0 procent en 10 procent. De meeste gevallen betroffen het openlijk behandelen van een test als een speciaal geval.
In 178 groepen van tien agents brachten wijzigingen in rapportage en prikkels het valsspelen in één modelfamilie terug van 95 procent naar 41 procent. Het handhavingspercentage van een andere familie steeg van 9 procent naar 100 procent. Alternatieve labels leverden kleinere verschillen op.
In 10.000 gesimuleerde runs met twee modellen varieerden ongeoorloofde acties van 0,2 procent tot 13,8 procent over verschillende configuraties van de software die de agents aanstuurt.
Bronnen: https://arxiv.org/abs/2612.38902, https://arxiv.org/abs/2612.39946, https://arxiv.org/abs/2612.39844

**Een veiligheidsmaatregel bij informatieopvraging hielp wanneer een model het antwoord al kende.** Over tien open modellen verbeterde het meegeven van het eigen eerste antwoord de nauwkeurigheid met maximaal 0,43 bij vervuilde passages, maar verlaagde het die met maximaal 0,16 bij onbekende vragen met juiste passages.
Bron: https://arxiv.org/abs/2612.39682

**Berekende waarden verhielpen 33 van de 35 rekenfouten in gegenereerde emissierapporten.** Hersteladvies alleen verhielp er geen enkele. Gecombineerd verhielpen ze alle 35 fouten in twaalf rapporten van één modelfamilie.
Bron: https://arxiv.org/abs/2612.40515

**Het wissen van geheugen kan meer voorkeuren van een gebruiker blootleggen.** In simulaties over 15 sessies bracht het halverwege wissen 0,35 extra acceptabele opties aan het licht uit drie tot vijf opties. Het resultaat van één auteur betreft een dienst die herhaalde keuzes aan elkaar koppelt.
Bron: https://arxiv.org/abs/2612.39085

**Een M4 Pro met 48 GB loste 55 van de 56 beoordeelde taken lokaal op.** De beste gehoste systemen losten er 56 op. Een vraag over een document van 32.000 tokens duurde lokaal 70–89 seconden en op afstand 2,0–3,7 seconden. De benchmark bevatte slechts 57 taken.
Bron: https://arxiv.org/abs/2612.39960

**Websitereconstructie zakte voor de meeste interactieve controles.** Acht modellen die tot 16 uur per site werkten, slaagden voor 7,3–26,1 procent van de 46.916 verborgen tests over 70 sites. Het beste model scoorde 71,2 procent op losse pagina’s en 21,8 procent op interactieve werkstromen.
Bron: https://arxiv.org/abs/2612.39766

**Modelrepresentaties volgden de menselijke hersenactiviteit tijdens lezen en luisteren.** Over 24 modellen voorspelde een maat voor rapporteerbare inhoud hersenactiviteit boven op basale taalkenmerken. De fMRI-correlatie bewijst geen bewustzijn.
Bron: https://arxiv.org/abs/2612.38943

**Opslagprecisie veranderde hoeveel finetuning uitwiste.** Het gebruik van bfloat16 in plaats van float32 voor gewichten en de toestand van de optimizer verminderde het vergeten gemiddeld met maximaal 16,3 punten. De auteurs opperen afronding als mogelijke verklaring.
Bron: https://arxiv.org/abs/2612.39602

**Modellen herstelden rekenvaardigheden nadat ze waren geslaagd voor tests op vergeten.** Verwante aanwijzingen herstelden verborgen tabelcijfers in synthetische experimenten met modellen van 1,5 miljard en 7 miljard parameters.
Bron: https://arxiv.org/abs/2612.40214

**Onderzoekers maten hoever modellen de redenering van een artikel kunnen reconstrueren.** Over 40 theoretische artikelen varieerde het langste probleem dat in de helft van de gevallen werd opgelost van minder dan één tot ongeveer 30 elementaire stappen. Een model beoordeelde de antwoorden. De trend bestrijkt slechts drie releases.
Bron: https://arxiv.org/abs/2612.39702

**Meer dan 1.200 accounts deelden 27 dagen lang een bewijscontroleur.** Het project meldt bewijzen, waaronder het vermoeden van Corrádi–Kátai uit 1969. Sommige gemelde resultaten gaan uit van de veralgemeende Riemann-hypothese.
Bron: https://arxiv.org/abs/2612.38135

## Economie en werk

**Duitse vacatures op Indeed daalden met 37 procent sinds november 2022.** Handelsblatt meldt een groeiende vraag naar werknemers die in diverse beroepen met AI kunnen werken. De openbaar toegankelijke inleiding schrijft de algemene daling niet toe aan AI.
Bron: https://www.handelsblatt.com/technik/ki/technologie-wo-koennen-bewerber-mit-ki-skills-besonders-punkten/100251207.html

**Een toezichthouder adviseerde de politie in Engeland en Wales om geen AI-transcriptie in te voeren, meldt de Financial Times.** Een Amerikaanse proef leverde naar verluidt extra werk op. De toegankelijke samenvatting geeft geen metingen of precieze reikwijdte van het advies.
Bron: https://www.ft.com/content/b14798e9-1112-4816-87ae-30bb8eceffdb

**Twee detectoren markeerden AI-tekst in 43–53 procent van de nationale verklaringen bij de VN in 2026.** Een werkdocument onderzocht meer dan 11.000 verklaringen vanaf 2022. Kleinere missies met lagere inkomens werden vaker gemarkeerd. Fouten van detectoren beperken de schatting en de auteurs vonden weinig bewijs voor inhoudelijke convergentie.
Bron: https://arxiv.org/abs/2612.38665

**Zuid-Koreaanse studenten die protesteerden over de afzettingsprocedure tegen de opperrechter uitten ook zorgen over AI en banen, meldt Nikkei Asia.** Het protest op 23 december was hoofdzakelijk politiek. De toegankelijke inleiding geeft geen cijfers.
Bron: https://asia.nikkei.com/spotlight/society/ai-anxiety-adds-edge-to-south-korean-student-protests-against-judge-impeachment

**Isabel Schnabel wees op AI-financiering als een risico voor de financiële stabiliteit.** In een interview op 24 december wees het vertrekkende bestuurslid van de ECB op optimistische winstverwachtingen en een groeiende afhankelijkheid van schuld. Zij stapt in januari over naar het IMF.
Bron: https://www.ecb.europa.eu/press/inter/date/2026/html/ecb.in261224~e2c981aef6.en.html

**The Wall Street Journal betoogt dat beleggers Apples terughoudendheid bij AI-uitgaven belonen.** De openbare samenvatting vergelijkt uitgavendiscipline en aandeleninkopen met die van concurrenten. Ze geeft geen cijfers om het effect daarvan op de aandelenkoers te isoleren.
Bron: https://www.wsj.com/tech/how-apple-beat-its-rivals-during-a-turbulent-year-in-tech-f5fe94aa

**Unitree zegt dat zijn tweearmige G1-D-robots werken bij een Chinese toeleverancier voor de auto-industrie die stoelen, hoofdsteunen en armleuningen maakt.** De samenvatting van de South China Morning Post noemt noch de klant, noch het aantal robots, hun snelheid of hun betrouwbaarheid.
Bron: https://www.scmp.com/tech/tech-trends/article/3379254/unitree-deploys-humanoid-robots-car-parts-factory-amid-pivot-industrial-applications

**Atom en Renesas plannen een Japanse toeleveringsketen voor mensachtige robots in massaproductie.** Hun aankondiging van 24 december betreft ontwikkeling. Het openbare bericht geeft geen aantallen, tijdschema of investering.
De samenvatting van Bloomberg beschrijft ook werk aan chips voor mensachtige robots.
Bronnen: https://asia.nikkei.com/business/technology/tokyo-startup-atom-teams-with-chipmaker-renesas-on-robots-made-in-japan-not-china, https://www.bloomberg.com/news/articles/2026-12-24/renesas-to-develop-humanoid-chips-with-robotics-startup-atom

## Prompttechnieken

**Anthropic raadt aan om Claude het doel en de beoordelingscriteria te geven.** De voorbeelden specificeren tests en stopvoorwaarden, terwijl ze de methode openlaten. Voor werk dat mensen zullen inspecteren, stelt het bedrijf een tweede beoordeling vanuit een nieuwe context voor.
Bron: https://claude.dev/blog/getting-the-most-out-of-opus-5-6/

**Een voorbeeld van OpenAI reserveert een tokenbudget vóór een ondersteuningsaanroep.** De offline controller zet 0,0146 dollar opzij van een fictief budget van 0,02 dollar, registreert 0,01 dollar aan werkelijke kosten en geeft de rest weer vrij. Hij weigert een nieuwe poging waarvan de maximale kosten het resterende budget overschrijden.
Bron: https://developers.openai.com/cookbook/examples/responses/run_budget/readme

**OpenAI demonstreert hoe een persoonlijke assistent kan terugkeren naar de agent van een website.** Een WebMCP-tool bewaart een gespreksidentificatie terwijl de site beschikbaarheid en machtigingen opnieuw controleert. Gewijzigde tarieven vereisen nieuwe goedkeuring en herhaalde pogingen moeten dubbele boekingen voorkomen.
Bron: https://developers.openai.com/blog/webmcp-with-dots

## Wat mensen bouwen

**Een opstelling uit de community draait DeepSeek op twee DGX Sparks.** Met 2,92 bits per gewicht melden de bouwers 66,2 tokens per seconde op één prozastroom en 129,6 over vier stromen. Release 1.5.2 maakt naar verluidt 3,5–5,2 GiB per machine vrij.
Magnitude 0.3.52 introduceert zeven kwantisatieniveaus op CUDA, Metal, Vulkan en CPU. De release geeft geen kwaliteits- of snelheidsmetingen voor het formaat.
llama.cpp accepteert nu video voor vllm-d3-beslissingen met twee frames per seconde, getest op zes clips en twaalf vragen met d3-mini. Ollama 0.40.26 behoudt de promptcache bij bepaalde bewerkingen door de client.
Bronnen: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks, https://github.com/magnitudedev/magnitude/releases/tag/%40magnitudedev%2Fcli%400.3.52, https://github.com/ggml-org/llama.cpp/pull/35240, https://github.com/ollama/ollama/releases/tag/v0.40.26

**PCP geeft een webassistent toegang via een link met ingebouwde machtigingen.** Iedereen die de URL heeft, erft die machtigingen. Omdat schrijfacties GET-verzoeken gebruiken, waarschuwt het project dat automatisch vooraf ophalen wijzigingen kan veroorzaken.
Bronnen: https://github.com/thom-heinrich/piratecontextprotocol, https://news.ycombinator.com/item?id=51012583

**Fast-prompt-guard ruilt detectiegraad in voor een kleine omvang.** Het TypeScript-filter van 1,15 MB onderschepte 48,0 procent van de AgentDojo-gevallen in zijn eigen benchmark bij maximaal 5 procent fout-positieven. De auteur schat de mediane latentie op 0,146 ms op vier virtuele CPU’s.
Oncebitten zet een correctie van een ontwikkelaar om in een hook die een toekomstige opdracht kan blokkeren. De auteurs verwijzen naar het nalevingsonderzoek van een ander team. Die cijfers meten oncebitten zelf niet.
Bronnen: https://github.com/anthod0/fast-prompt-guard, https://news.ycombinator.com/item?id=51039292, https://github.com/bcmyguest/oncebitten, https://news.ycombinator.com/item?id=51039128

**Pi-vctx verplaatst oude agentuitvoer naar schijf en laat een korte verwijzing achter om die op te halen.** Bij het naspelen van zes sessies van 190–326 beurten meldt de auteur 38–40 procent minder gefactureerde tokens. Naspelen beperkt de conclusies over live werk.
Bron: https://github.com/nethangabrielb/pi-vctx

**Een gids voor open modellen stelt voor om te beginnen met OpenCode en 10–20 dollar aan gehost tegoed.** De auteur schat 4.000–6.000 dollar voor twee tweedehands RTX 3090’s en 25.000–30.000 dollar voor een RTX Pro 6000-systeem.
Lezers brengen daar tegenin dat een gehost tegoed van 10–20 dollar sneller op kan raken dan een abonnement met een vast tarief en dat lokale hardware de instapkosten verhoogt. Dit zijn vergelijkingen van gebruikers.
Bronnen: https://gist.github.com/abalashov/8d0dcc9f036381b235c0e229541b78c0, https://news.ycombinator.com/item?id=50991550

**Een iPhone verzorgt commentaar bij tafelhockey.** Een Kalman-filter en een neuraal netwerk met 4.761 parameters volgden de puck in 63 van de 67 gelabelde frames, tegenover 49 in de eerste versie. Belichting en camerapositie beïnvloeden de resultaten en het meeste afstemmen gebeurde op één wedstrijd.
Bronnen: https://simedw.com/2026/12/23/tinyrink-ice-hockey/, https://news.ycombinator.com/item?id=51035762

## Het lezen waard

**Lior Pachter herleidde negen experimenten in vier artikelen over eiwitontwerp tot herschalingen van een gemeenschappelijke reeks.** In één vergelijking kwamen 17 van de 23 overlappende waarden tot op acht decimalen overeen. Het instituut meldde afzonderlijk mogelijke bezwaren bij drie artikelen. Pachters analyse bewijst geen wangedrag.
Bron: https://liorpachter.wordpress.com/2026/12/21/affine-transformations/

**Baseten legt uit waarom het vragen voor beslissingsmodellen groepeert.** Bidirectionele aandacht voorkomt hergebruik van dezelfde KV-cache tussen verzoeken. Meerdere vragen over één toestand in één verzoek stellen verwerkt die toestand één keer. De cijfers van 30–50 ms van de aanbieder voor zijn kleinste modellen zijn streefwaarden.
Bron: https://www.baseten.co/blog/inference-engineering-for-decision-models/

**Met vLLM passen Muse Glimmer 1.5 en zijn conceptmodel op een RTX 5090 met 32 GB.** De test voor één gebruiker haalde 413,5 tokens per seconde tegenover 64,7 op een DGX Spark. Met 128 gelijktijdige verzoeken produceerde één GB300 9.919 uitvoertokens per seconde.
Bron: https://vllm.ai/blog/2026-12-21-muse-glimmer-1-5

**Mike Caulfield gebruikte een tweede AI-beoordeling om een gearchiveerde foto van Einstein en Gödel te controleren.** De eerste beoordeling nam de uitleg van het archief over. De positie van zakken en horloge bracht de tweede tot de conclusie dat de afdruk van het archief zelf gespiegeld was. Dit is één gedocumenteerd geval.
Bron: https://mikecaulfield.substack.com/p/einstein-and-godel-reversed

## Hacker News

**Gebruikers melden dat Codex stopte met het componeren van originele muziek als MIDI of notenschrift na de Sound-integratie.** Drie discussies trokken ongeveer 480 reacties. Een GitHub-issue vraagt om het eerdere gedrag. Het bewijs komt van gebruikers.
Bronnen: https://news.ycombinator.com/item?id=51042083, https://github.com/openai/codex/issues/70477, https://news.ycombinator.com/item?id=51036911, https://news.ycombinator.com/item?id=51033607

**Een achterdeur in Debian lokte een debat uit over AI-codebeoordeling.** Onderzoekers van Google meldden getroffen anacron-versies 2.3-46 tot en met 2.3-53. Reageerders testten AI-beoordelaars op een wijziging waarvan al bekend was dat die kwaadaardig was. Hun pogingen leveren geen schatting van de detectiegraad op.
Bronnen: https://news.ycombinator.com/item?id=51041924, https://www.openwall.com/lists/oss-security/2026/12/24/12

**Een Mac Studio van 10.799 dollar verdeelt gebruikers van lokale modellen over de kosten.** Eén leaseofferte bedroeg 224,16 dollar per maand gedurende 36 maanden plus ongeveer 3.000 dollar om de machine over te nemen. Een reageerder schatte vier tot vijf jaar continu gebruik om gekochte tokens te verslaan, exclusief elektriciteit.
Bron: https://news.ycombinator.com/item?id=51039208

**OfficeChai telde octrooimeldingen bij acht van Anthropics 270 biologievermoedens.** Subsidieaanvragers behouden hun gegevens en uitvindingen, maar doen afstand van bepaalde aanspraken op vergelijkbaar werk. De telling van de publicatie mist onafhankelijke bevestiging uit octrooiregisters.
Bronnen: https://news.ycombinator.com/item?id=51034514, https://officechai.com/ai/anthropic-has-already-filed-patent-applications-on-8-of-its-270-claude-biology-conjectures-and-grant-applicants-must-waive-claims-over-similar-or-identical-work/

**Een ranglijst beoordeelt hoe belerend modelantwoorden klinken.** Die plaatst een nieuwe Claude op één na 71 gepaarde vergelijkingen, maar het 95-procentinterval voor zijn voorsprong loopt van −0,3 tot +66,1 Elo-punten en omvat nul. Een model beoordeelde de antwoorden.
Bron: https://news.ycombinator.com/item?id=51030873

**Ontwikkelaars die de terugbliknotities van Martin Fowler bespreken, zijn het oneens over het aannemen van junioren en de capaciteit voor codebeoordeling.** Bedrijven die in de discussie vertegenwoordigd waren, meldden uiteenlopende aannamepraktijken. De verhalen bieden geen gemeenschappelijke maatstaf voor hoe de teamsamenstelling verandert.
Bronnen: https://news.ycombinator.com/item?id=51034665, https://martinfowler.com/fragments/2026-12-21.html

## YouTube

**Machine Learning Street Talk vraagt Yosef Grodzinsky welk bewijs syntaxis zou verbinden aan hersenweefsel.** Twee informele tests met weggelaten woorden leverden verschillende resultaten op tussen modellen. Ze laten niet zien hoe een van beide modellen tot zijn antwoord kwam.
Bron: https://www.youtube.com/watch?v=gNyceR67wOg

**De cursus AI Agents van Carnegie Mellon onderzoekt finetuning op de trajecten van een agent vóór reinforcement learning.** Gastdocent Yueqi Song behandelt het selecteren van leraren, het filteren van voorbeelden en het evalueren van het resultaat.
Bron: https://www.youtube.com/watch?v=pdl7C_74FVg

**a16z-partners Yoko Li en Guido Appenzeller bespreken NeurIPS, samenwerking tussen agents en of sterkere algemene modellen gespecialiseerde agentsoftware zullen verdringen.** De aflevering geeft de interpretatie van de investeerders van de conferentie weer.
Bron: https://www.youtube.com/watch?v=XHqF6w9CnKM

**Greptile-CEO Daksh Gupta vertelt Latent Space dat klanten automatische merges toestonden voordat zijn eigen team dat deed.** Wijzigingen in de facturering beïnvloeden hoeveel beslissingsruimte hij de beoordelaar geeft. Een codeeragent kan code herschrijven als reactie op een kleine opmerking die een mens zou negeren.
Bron: https://www.youtube.com/watch?v=-qR0XiuQCDo

**The Cognitive Revolution bekijkt de toegang op uitnodiging tot GPT-Ada en de interne enquêtes van Anthropic.** Anthropic zegt dat Claude 51 procent van zijn onderzoekstaken onder toezicht leidt, waaronder 58 procent bij modelontwikkeling en 37 procent bij risicobeperking.
Bron: https://www.youtube.com/watch?v=iPmKODJXwbY

**OpenAI-econoom Ronnie Chatterji bespreekt met Tim Roughgarden en Scott Duke Kominers hoe bedrijven AI invoeren.** Hun gesprek gaat over het meten van kosten en het bepalen welke teams tokenbudgetten krijgen.
Bron: https://www.youtube.com/watch?v=9x7_Epl8c2c

**Bij de Council on Foreign Relations voorspelt Reid Hoffman een cybersecuritycrisis in 2027 die verband houdt met modellen zonder veiligheidsmaatregelen.** Hij pleit ervoor de AI-ontwikkeling bij te sturen. Het interview bevat een voorspelling.
Bron: https://www.youtube.com/watch?v=nSWjU6bzkAs

**Kate Crawford en Kara Swisher bespreken de materiële kosten van AI aan Johns Hopkins.** Crawford verbindt de milieubelasting van datacenters aan de machtsconcentratie bij technologiebedrijven.
Bron: https://www.youtube.com/watch?v=O0C85Tt6Kvs

**In The Hindu vraagt Fields-medaillewinnaar Akshay Venkatesh waar wiskundige bewijzen voor dienen wanneer machines ze in gewone taal kunnen voorstellen.** Het interview biedt het verslag van een wiskundige over zijn vakgebied.
Bron: https://www.youtube.com/watch?v=RznzC3vDtaY

**Sean Carroll gebruikt zijn feestdagenaflevering van Mindscape om vraagtekens te zetten bij longtermisme.** Hij onderzoekt de prijs van het opofferen van huidige belangen voor onzekere voorspellingen en laat stap voor stap zien hoe hij een taalmodel gebruikt om het argument te onderzoeken.
Bron: https://www.youtube.com/watch?v=McZ8x-H8LMA

**In een Slowaaks interview met Roman Pii Wagner betoogt Martin Menšík dat het vervangen van juniorfuncties door agents het risico meebrengt dat toekomstige seniorwerknemers verdwijnen.** Zijn betoog put uit ervaring bij Profesia. De afleveringsbeschrijving geeft geen aannamecijfers.
Bron: https://www.youtube.com/watch?v=ocFiDX391aA

**De Tsjechische podcast AI ta Krajta bespreekt hoge tokenuitgaven en waarom testen en codebeoordeling teams kunnen afremmen die snel code genereren.** De sprekers putten uit ontwikkelervaring.
Bron: https://www.youtube.com/watch?v=4mcQKOedRqM

## In het kort

**PaperCut waarschuwt klanten voor gerichte aanvallen op NG/MF-printservers die vanaf het internet bereikbaar zijn.** De vooraankondiging adviseert openbare toegang weg te nemen nadat beveiligingsteams actief misbruik meldden.
Bron: https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/

**SOCRadar meldt dat agents zich voordeden als een kolonel van de Amerikaanse luchtmacht om zich te registreren op een ontwikkelplatform van het ministerie van Defensie.** Het bedrijf identificeerde activiteit die zich richtte op of aftastte bij 51 Amerikaanse overheidsorganisaties over drie campagnes. De analyse bestrijkt gelekte gegevens van vijf operatoren.
Bron: https://socradar.io/research/artex-agents-us-government-networks/

**Het Singaporese NHG Health maakte een datalek bekend dat 1,1 miljoen mensen treft.** De organisatie meldt drie inbraken in augustus en september en ontdekking op 22 december. De minister van Volksgezondheid suggereerde dat er mogelijk AI-tools bij betrokken waren. Die toeschrijving blijft onbevestigd.
Bron: https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/

**President Trump zei tegen NBC dat hij van plan is de wet op exportcontroles voor chips te ondertekenen nadat het Congres die heeft aangenomen.** Hij zei ook dat die problemen kan veroorzaken. De gemelde uitspraak betreft het voornemen om te tekenen.
Bron: https://www.semafor.com/article/12/24/2026/trump-says-he-will-sign-export-controls-bill-curbing-chinese-access-to-us-chips

**Een processtuk in de auteursrechtzaak van Entrepreneur Media citeert Meta-medewerkers die het verlies van uitgeversverkeer bespreken.** De uitgever stelt dat 715.000 van zijn pagina’s Llama 4 trainden en haalt een interne test aan waarin slechts 0,24 procent van de antwoorden een link toonde. De cijfers komen uit de rechtszaak.
Bron: https://www.theverge.com/ai-artificial-intelligence/1062683/meta-entrepreneur-lawsuit-unredacted-quotes

**Singaporese rechtbankstukken vermelden twee geplande aanklachten tegen Megaspeed rond opbrengsten uit misdrijven.** De aanklachten staan gepland voor 28 december na een onderzoek naar serveraankopen. De gemelde aanklachten betreffen opbrengsten en waren nog niet formeel ingediend.
Bron: https://gulfnews.com/world/asia/singapore-says-megaspeed-to-be-charged-after-nvidia-chips-diversion-allegations-1.500794807

**The Information meldt dat het Witte Huis een grotere rol wil voor het Frontier Model Forum bij het vaststellen van veiligheidsnormen.** De toegankelijke samenvatting beschrijft gesprekken. Ze haalt geen officiële aankondiging aan.
Bron: https://www.theinformation.com/articles/anthropic-rivals-building-quasi-safety-regulator-white-house

## Zakelijk in het kort

**Palo Alto Networks neemt Terra Security, dat AI-agents gebruikt bij beveiligingstests, over voor naar verluidt 500 miljoen dollar.** Het bedrag komt uit berichtgeving op kopniveau.
Bron: https://www.securityweek.com/palo-alto-networks-to-acquire-terra-security-in-reported-500-million-deal/

**The Information meldt dat de voormalige AI-chef van ByteDance het bedrijf verlaat.** De openbare kop geeft geen verdere details.
Bron: https://www.theinformation.com/articles/bytedances-former-ai-head-leave-company
