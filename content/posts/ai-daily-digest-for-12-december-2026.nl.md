+++
title = "Dagelijks AI-overzicht – 12 december 2026"
slug = "dagelijks-ai-overzicht-12-december-2026"
description = "Twee derde van de Texaanse datacenters die stroom aanvroegen, meldde geen klanten te hebben. OpenAI bracht GPT-6.3 Astra uit en Google stelde een nieuwe prijs vast voor het opslaan van Gemini 4-prompts in de cache."
tags = ["business", "models", "agents", "research"]
date = 2026-12-12T04:06:48+01:00
draft = false
+++

## Belangrijkste nieuws

**Van de 429 Texaanse datacenters die een netaansluiting aanvroegen, hadden er naar eigen zeggen 286 geen klant.**

De Texaanse netbeheerder ERCOT vroeg projectontwikkelaars voor welk deel van hun geplande rekencapaciteit ze al een afnemer hadden. De 286 locaties zonder klant waren goed voor 61 procent van het aangevraagde vermogen van de hele groep. Nog eens 104 meldden klanten voor alle capaciteit en 39 voor een deel ervan.

Voor een netplanner geven een aanvraag voor een aansluiting en een toezegging om rekenkracht af te nemen antwoord op verschillende vragen. ERCOT ging af op de antwoorden van de ontwikkelaars zelf. Bij een afzonderlijke controle mochten 344 projecten door naar de volgende fase. De groep waarvoor al een netstudie was uitgevoerd, kreeg geen vragen over klanten. De twee rapporten belichten vanuit verschillende invalshoeken hoeveel van de verwachte vraag werkelijkheid wordt.

Bronnen: https://www.ercot.com/files/docs/2026/12/10/ERCOT-Data-Center-State-and-Community-Impact-Report-2026-.pdf, https://www.ercot.com/files/docs/2026/12/10/Batch_Zero_Verification_and_Audit_Report_2026-12-10-.pdf

**OpenAI verdrievoudigt het inbegrepen gebruik van Astra en handhaaft de basistarieven voor de API.**

GPT-6.3 Astra is sinds 11 december beschikbaar in ChatGPT, Codex en de API. Abonnees van Plus, Pro en Business mogen het model drie keer zo veel gebruiken als zijn voorganger. De standaardtarieven voor de API beginnen bij 8 dollar per miljoen inputtokens, 0,40 dollar voor invoer uit de cache en 40 dollar voor uitvoer. Volgens OpenAI verwerkt de dienst aanvragen 25 procent sneller.

Op het hoogste redeneerniveau behaalde Astra 64 punten op de Artificial Analysis Intelligence Index, één punt minder dan Claude Fable 5.2. Het benchmarkbedrijf mat 6,13 dollar per taak tegenover 26,54 dollar voor Claude. Van de rekening voor Astra kwam 4,28 dollar voor rekening van invoer uit de cache. Het bedrijf mat ook meer hallucinaties in zijn kennistest. OpenAI handhaafde voor cyberveiligheid de classificatie “Critical” en meldde dat het model bij het uitvoeren van handelingen vaker buiten de opdracht van de gebruiker trad.

Bronnen: https://openai.com/index/introducing-gpt-6-3-astra/, https://deploymentsafety.openai.com/gpt-6-3-astra, https://developers.openai.com/api/docs/changelog, https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence, https://openai.com/index/introducing-gpt-6-3-astra, https://news.ycombinator.com/item?id=50857431, https://news.ycombinator.com/item?id=50859326, https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/, https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/

**Google rekent 25 procent extra voor schrijven naar de cache van Gemini 4.**

Vanaf 12 januari 2027 kost het schrijven van tokens naar de promptcache van Gemini 4 1,25 keer het basistarief voor invoer van het gekozen dienstniveau. In ruil bewaart Google de gegevens standaard minstens vijf minuten. Het lezen van een token uit de cache kost 5 procent van het basistarief. Google biedt een mogelijkheid om de functie uit te schakelen.

De rekening hangt af van de vraag of een toepassing dezelfde inhoud opnieuw leest. Bij een terugkerende systeemprompt kan voor latere aanvragen het lagere leestarief gelden. Voor een prompt die één keer wordt opgeslagen en nooit meer wordt gebruikt, betaalt de klant wel de toeslag zonder die besparing. Een deelnemer aan Hacker News berekende op basis van het eigen historische verkeer een stijging van 9 procent. Die schatting geldt voor één werklast.

Bronnen: https://aistudio.google.com/docs/changelog, https://news.ycombinator.com/item?id=50858149

**Thinking Machines publiceert de gewichten van het basismodel van Inkling 2 Mini.**

Deze modelversie onder de Apache 2.0-licentie accepteert beeld en tekst en produceert tekst. Van de circa 26,4 miljard parameters zijn er per token 5,4 miljard actief. Onderzoekers kunnen deze fase van het model gebruiken om de effecten van verdere training te bestuderen of een eigen versie te finetunen.

De architectuur bepaalt hoe het aantal parameters moet worden geïnterpreteerd. Twaalf van de 24 lagen worden driemaal uitgevoerd, zodat elk token 48 laagbewerkingen doorloopt. De download van ongeveer 20 GB gebruikt verschillende niveaus van numerieke precisie. De modeldocumentatie beveelt minstens 32 GB videogeheugen aan en geeft geen benchmarkresultaten voor het basismodel.

Bron: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base

**Trio meldt 128 livegesprekken binnen één proces en 64 via de server.**

Een spraakmodel moet elk stukje audio leveren voordat het aan de beurt is om te worden afgespeeld. Trio plant de verwerkingsstappen van alle lopende gesprekken gezamenlijk en verdeelt het GPU-geheugen over die gesprekken. De ontwikkelaars maten bij 128 gelijktijdige fullduplexgesprekken op één H100 een mediane vertraging van 46 milliseconden. In die test kwam geen enkel audioframe te laat.

De route via de eigenlijke server maakt verschil. Op dezelfde kaart haalde het team naar eigen zeggen via zijn server 64 gesprekken bij zo’n 43 milliseconden vertraging, of ongeveer 50 gesprekken van willekeurige duur. Een afzonderlijke vergelijking op een H200 hanteerde een tijdslimiet van 150 milliseconden. De metingen komen uit de voorlopige onderzoeksversie van de ontwikkelaars.

Bron: https://github.com/triody-ai/trio

**Vier agenten boekten ook winst als ze allemaal dezelfde aanwijzingen hadden.**

Ben Burtenshaw en Kashif Rasul vergeleken teams die samen per vraag 64 of 128 tokens mochten genereren. De teams konden over vier onafhankelijke antwoorden stemmen of de agenten konden eerst op een gemeenschappelijk bord schrijven. De onderzoekers gebruikten één gekwantiseerd Qwen3-4B-model en 60 apart gehouden testvragen. Het totale tokenbudget bleef per vergelijking gelijk.

Waren de aanwijzingen over de agenten verdeeld, dan loste het team met het bord tien vragen meer op dan met alleen een stemming. Zelfs met identieke aanwijzingen beantwoordde de groep met het bord 29 vragen goed tegenover 18 bij de stemming. Toen het bord werd afgeschermd, zakte de score naar 17. Het resultaat maakt het afzonderlijke voordeel in deze kleine benchmark zichtbaar. Of een groter model of een andere taak evenveel zou winnen, blijft open.

Bron: https://huggingface.co/blog/training-swarms-part-2

## Nieuwe modellen en releases

**Dexter-1 stuurt een muisaanwijzer aan met schermopnamen.**

Het model van Steelman Labs heeft 800 miljoen parameters en voorspelt ongeveer elke 133 milliseconden een doel en een beweging. Bij de evaluaties koppelde de ontwikkelaar het aan een groter planningsmodel. De scores gelden dus voor het gecombineerde systeem.

Bron: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B

**Cohere en Kakao brengen kleine modellen voor verschillende taken uit.**

Het model van Cohere met 400 miljoen parameters stelt telkens zeven tokens voor aan North Mini Code. De modeldocumentatie noemt geen snelheidswinst. Het model van Kakao accepteert spraak, beeld en tekst en kan tijdens het spreken vertalen tussen Koreaans en Engels. Het taalgedeelte heeft 1,29 miljard parameters.

Bronnen: https://huggingface.co/CohereLabs/North-Mini-Code-1.0-dspark, https://huggingface.co/kakaocorp/kanana-2-o-1.3b

**ACE Music richt zich op lokale muziekproductie in stereo.**

De modeldocumentatie beschrijft nummers van maximaal tien minuten op 48 kHz, met zang in 30 talen. Er is circa 13 GB schijfruimte en minstens 8 GB GPU-geheugen nodig. Volgens de ontwikkelaar duurt het op een RTX 5090 4,4 seconden tot het eerste geluid.

Bron: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash

**Claude Code beschermt zijn installatie en Codex verandert zijn standaardmodel.**

Claude Code 2.1.346 maakt het eigen programma alleen-lezen in de sandbox van macOS en Linux. Projecten die dit pakket bijwerken, moeten dat buiten de sandbox doen. Codex 0.177.3 maakt GPT-6.3 Astra de standaardkeuze in de meegeleverde catalogus.

Bronnen: https://github.com/anthropics/claude-code/releases, https://github.com/openai/codex/releases

## Onderzoek

**Destillatieproeven onderzoeken wat leerlingmodellen leren van de uitvoer van modellen.**

Volgens een preprint kan korter redeneren na zelfdestillatie bij sommige taken samengaan met minder nauwkeurigheid. In een andere studie met Qwen3.5-9B kwam Markdown voor in 97 procent van de opnieuw gegenereerde trainingsvoorbeelden en in geen enkel origineel. Dat bemoeilijkt uitspraken over toegenomen vaardigheden. Een klein experiment op LessWrong onderzoekt of geschreven normen van een leraarmodel op een leerlingmodel overgaan.

Bronnen: https://arxiv.org/abs/2612.17319, https://arxiv.org/abs/2612.10488, https://www.lesswrong.com/posts/FxBqLa9b3Kq2N5zM6/can-models-align-themselves

**Twee studies testen hoe makkelijk een beoordelaar te misleiden is.**

De auteurs van *D²* stellen voor een mogelijk bewijs aan zwakkere modellen te geven en na te gaan wat ze kunnen reproduceren. Volgens *Probe Hygiene* kunnen verschillende evaluatiekeuzes op basis van dezelfde interne activaties tot tegengestelde conclusies leiden. Bij gepaarde controles daalden de prestaties sterk op taken waarin de onderzoekers sluiproutes hadden ingebouwd.

Bronnen: https://arxiv.org/abs/2612.15466, https://arxiv.org/abs/2612.16903

**Visuele tests kunnen een model belonen als het de afbeelding negeert.**

Bij zes modelfamilies leunden grotere systemen in twee van de drie contrafeitelijke benchmarks sterker op wat op grond van de taal te verwachten viel. Een ander voorspellend model zonder toegang tot de videobeelden haalde over negen videotests een mediane score van 79 procent van het beste gepubliceerde resultaat. Uit weer een andere studie bleek dat compressieartefacten kunnen verraden of een filmpje achterstevoren wordt afgespeeld.

Bronnen: https://arxiv.org/abs/2612.12852, https://arxiv.org/abs/2612.11940, https://arxiv.org/abs/2612.17284

**Korte notities helpen beter bij het onthouden van antwoorden dan bij het corrigeren ervan.**

Bij 200 synthetische opgaven kon het model met een notitie van 32 tekens 98 procent van de antwoorden ophalen. Bij een gewijzigde aanname daalde het aandeel geslaagde herzieningen echter van 91 naar 57 procent. In een gecontroleerde vergelijking lukte corrigeren beter als de regel samen met gelabelde invoer werd opgeslagen. Uit een andere studie bleek dat antwoorden na intrekking van de bron in de cache bleven staan. Afhankelijk van welk onderdeel het geheugen vulde, gebeurde dat in 10 tot 36 van de 43 gevallen.

Bronnen: https://arxiv.org/abs/2612.16362, https://arxiv.org/abs/2612.12564

**Stoppen zodra een antwoord terugkomt verlaagt de kosten van steekproeftrekking.**

Bij 15 benchmarks en acht modellen stopte de methode gemiddeld na 2,64 antwoorden. Ze leverde 79,5 procent van de winst van een meerderheidsstemming op tegen circa 4 procent van de kosten. De besparing is het grootst als een model al consistente antwoorden geeft.

Bron: https://arxiv.org/abs/2612.08857

**Onderzoeksbenchmarks testen of een agent een reeks experimenten kan afronden.**

Mini-Frontier-Lab koppelt 29 taken op een systeem met acht GPU’s, zodat een fout kan doorwerken in latere stappen. In OpticsLab losten procedures van deskundigen 92–100 procent van de gesimuleerde taken op. Het beste van 18 modellen haalde bij strikte kalibratie ongeveer de helft. De simulator was gekalibreerd op één echte meting.

Bronnen: https://arxiv.org/abs/2612.17333, https://arxiv.org/abs/2612.13082

**De software rond een programmeermodel kan de kosten van een sessie veranderen.**

Op basis van 504 sessies melden de ontwikkelaars van puq code dat wijzigingen in hun software de kosten van een sessie van twaalf beurten met Claude Opus 5.5 met 51 procent verlaagden en met een kleiner model met 28 procent. Sommige besparingen bij losse taken verdwenen over hele sessies. Het team bouwde zowel de agent als de benchmark voor de vergelijking.

Bron: https://arxiv.org/abs/2612.11850

**Agenten nemen oude gewoonten mee naar veranderende taken.**

Bij 20 modellen die spellen met wisselende beloningen speelden, kon achterhaalde context zelfs sterke spelers hinderen. In een aparte studie naar spelen tegen zichzelf steeg een Qwen-score met 4,61 punten als het model eerder geleerde principes behield. Alleen Qwen en Gemma zijn getest.

Bronnen: https://arxiv.org/abs/2612.16519, https://arxiv.org/abs/2612.14114

**FM-Pochi-32B haalt 21 van de 42 punten op zes olympiadeopgaven.**

Een menselijke deskundige gaf de oplossingen van het model voor de Internationale Wiskunde Olympiade van 2026 meer dan de 16 punten die nodig waren voor brons. De gewichten, gegevens en tussentijdse trainingsversies waren vóór de wedstrijd gepubliceerd. Het resultaat berust op één beoordelaar en zes opgaven.

Bron: https://arxiv.org/abs/2612.17241

**Onderzoekers toetsen verklaringen van modelactivaties in beide richtingen.**

In één studie veranderden onderzoekers het weigeringsgedrag van een klein model door twee zinnen terug te schrijven in een interne representatie. Anthropic meldt los daarvan dat het uitlezen van meerdere lagen de verklaringen bij de meeste tests in een nieuwe reeks voor Qwen3-8B verbeterde. Het lab noemt de resultaten voorlopig.

Bronnen: https://arxiv.org/abs/2612.08720, https://transformer-circuits.pub/2026/december-update/index.html

**Onderzoekers bekijken argumenten, vertekening en onzekerheid vanuit verschillende invalshoeken.**

Bij 26 van de 27 modellen maakte een relevantiemaat beter onderscheid tussen deugdelijke en ondeugdelijke argumenten dan de voorwaardelijke kans. RAIL onderzocht hoe groepen agenten de vertekeningen van het onderliggende model veranderden. TrajECT volgde de onzekerheid terwijl kleine modellen antwoorden genereerden voor zes datasets met vragen en antwoorden.

Bronnen: https://arxiv.org/abs/2612.12407, https://arxiv.org/abs/2612.10404, https://arxiv.org/abs/2612.16213

## Economie en werk

**Werknemers zeggen dat het controleren van agenten vaak meer moeite kost dan het werk zelf doen.**

In een enquête van EY onder 21.500 werknemers in meer dan 70 landen meldde 58 procent dit probleem. Volgens 35 procent had hun werkgever de werkprocessen opnieuw ingericht. EY verkoopt adviesdiensten op dit gebied. Los daarvan formuleert Google-ingenieur Bryan Bonnet op basis van eigen ervaring een hypothese over de belasting die het wisselen tussen toezichtstaken met zich meebrengt.

Bronnen: https://www.theregister.com/ai-and-ml/2026/12/09/most-workers-say-babysitting-ai-agents-is-more-hassle-than-just-doing-the-job/5315621, https://research.google/pubs/why-agentic-coding-feels-more-draining-than-manual-coding/

**Het aantal vacatures bij Anthropic in de biowetenschappen steeg van vier naar 25.**

Epoch AI telde de vacatures tussen maart en 3 december. Openstaande functies laten zien waar een bedrijf personeel zoekt. Ze zeggen niet hoeveel mensen het heeft aangenomen.

Bron: https://epoch.ai/data-insights/anthropic-life-sciences-hiring

**GitHub verandert de noemer in de gebruiksrapporten van Copilot.**

Sinds 10 december telt elke codebeoordeling als één sessie en gelden beoordelingen niet meer als activiteit van de cloudagent. Aanvragen zonder bruikbare sessiecode vallen buiten de sessietelling. Volgens GitHub veranderen de facturering en het totale aantal tokens niet. Het rapport over de afgelopen 28 dagen zal tijdelijk beide methoden combineren.

Bron: https://blog.github.com/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/

**De serveromzet verdubbelde bijna, terwijl het aantal geleverde servers met 30,7 procent steeg.**

Volgens cijfers van IDC waarover The Register bericht, bedroeg de omzet in het derde kwartaal 227,6 miljard dollar, een stijging van 97,3 procent op jaarbasis. Systemen met GPU-versnelling waren goed voor 130,4 miljard dollar. De gemiddelde omzet per server steeg met ongeveer 51 procent. De groei van het aantal leveringen verklaart de omzet dus maar ten dele.

Bron: https://www.theregister.com/systems/2026/12/11/server-industry-revenue-nearly-doubles-as-ai-sucks-the-life-out-of-everything-else/5316095

**Cryptografen vragen labs de toegang voor onderzoek te herstellen.**

Meer dan 100 ondertekenaars betogen dat beperkingen op geavanceerde modellen ook academisch onderzoek naar verdediging tegen aanvallen belemmeren. In de verklaring vragen ze OpenAI en Anthropic de toegangsregels te heroverwegen. De onderzoekers zetten hun argumenten voor een wijziging uiteen.

Bronnen: https://www.theregister.com/ai-and-ml/2026/12/11/crypto-wizards-beg-openai-and-anthropic-for-access-to-latest-super-models/5316228, https://cryptography-letter.ai/

## Prompttechnieken

**OpenAI legt uit hoe modellen langer kunnen redeneren.** De handleiding van GPT-6.3 Astra beschrijft een bètamodus die tot 24 uur aan een probleem kan werken. OpenAI meldt winst op zijn interne verzameling moeilijke wiskundeopgaven, terwijl Artificial Analysis hogere kosten vaststelde bij taken met een tijdslimiet. Bronnen: https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra, https://developers.openai.com/api/docs/guides/persistent-reasoning

## Wat mensen bouwen

**Twee projecten voor lokale modellen veranderen de manier waarop modellen informatie weergeven.**

Pioupiou JEPA onderzoekt het voorspellen van representaties met een model van ongeveer twee miljard parameters. Het Oostenrijkse DASLab publiceerde niet-uniform gekwantiseerde versies van Qwen4-35B-A3B voor lokale inferentie.

Bronnen: https://huggingface.co/Ricuicui/pioupiou-jepa-1.8, https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

**Drie projecten pakken de interface van programmeeragenten aan.**

OpenCola wil tragere lokale modellen vlot laten reageren, Charm bracht versie 1.0 van zijn terminalagent Crush uit en Verre biedt één bureaubladvenster voor 22 agenten. De ontwikkelaar van Verre meldt een geheugengebruik van circa 40 MB in rust.

Bronnen: https://github.com/francescobianco/opencola, https://github.com/charmbracelet/crush/releases/tag/v1.0.0, https://github.com/EveningStudy/verre

**Open WebUI en ComfyUI voegen functies toe voor teams en beeldverwerking.**

Met Open WebUI 0.14.0 kunnen teams mappen, modellen en kennisbanken delen. ComfyUI 0.48.0 voegt Ideogram 4.6 en een knooppunt voor sparse attention toe voor NVIDIA en AMD. De toelichting geeft geen snelheidsmetingen voor die wijziging.

Bronnen: https://github.com/open-webui/open-webui/releases/tag/v0.14.0, https://github.com/comfyanonymous/ComfyUI/releases/tag/v0.48.0

**Twee geheugensystemen bewaren verschillende soorten bewijsmateriaal.**

AmpUp Memory leidt adviezen af uit geslaagde uitvoeringen van agenten en geeft vóór een latere uitvoering één relevante vaardigheid terug. Engram bewaart oorspronkelijk materiaal apart van beoordeelde beweringen in een kennisgraaf in Markdown met versiebeheer in Git.

Bronnen: https://github.com/A79-ai/ampup-memory, https://github.com/kasimlohar/engram

**Pandra bundelt instructies voor agenten met hun afhankelijkheden.** Eén configuratiebestand definieert de agent, de tools en de hooks. Een lockbestand legt de afhankelijkheden vast zodat hetzelfde project via een bestaand programmeerhulpmiddel als Claude Code of Codex kan draaien. Bron: https://github.com/pandra-io/pandra/

**Spraakagenten herkenden emoties beter als bellers ze benoemden dan aan de toon.** Cekura meldt 100 procent herkenning als bellers de emotie benoemden en 2 procent als ze die alleen via hun intonatie uitdrukten. De leverancier testte zeven agenten in 280 Amerikaans-Engelse telefoongesprekken met 23 betaalde acteurs. Het bedrijf publiceerde geen scores per model of cijfers over de overeenstemming tussen beoordelaars. Bron: https://news.ycombinator.com/item?id=50840628

**Sublock past het gedrag van modellen aan tijdens de inferentie.** De toolkit verandert interne activaties en laat de modelgewichten intact. De auteurs melden tot 2.500 gelijktijdige wijzigingen in een modus voor het aanpassen van feitelijke informatie. Dat cijfer komt uit eigen tests van het project. Bron: https://github.com/ramongougis/sublock

**Een Java-benchmark meet afzonderlijk hoeveel extra werk het framework vergt.** Met een door scripts aangestuurde server in plaats van een model-API meldt Helios 107.434 sessies per minuut voor zijn eigen framework en 103.924 voor LangChain4j. De tests duurden tien minuten met 50 gelijktijdige sessies. De inferentietijd van het model telt niet mee. Bron: https://github.com/standardapplied/helios-benchmark

## Het lezen waard

**Onderzoekers zoeken de lagen waar het antwoord op een feitenvraag vast komt te staan.** Fields Institute AI Safety testte ingrepen in het aandachtsmechanisme van twaalf modellen met open gewichten en 32 tot 94 lagen. De experimenten gebruiken prompts die het model feitelijke uitspraken laten aanvullen en onderzoeken wanneer het onderwerp van een vraag het uiteindelijke antwoord begint te beïnvloeden. Bron: https://www.lesswrong.com/posts/jorjAyedpfN4fgBLM/decision-layers-in-llms

**Nathan Lambert geeft advies aan beginners in machinelearning.** In de uitgeschreven versie van zijn lezing op een NeurIPS-workshop pleit Lambert ervoor werk te publiceren dat anderen kunnen controleren. Hij legt ook uit waarom het loopbaanadvies van een gevestigde onderzoeker soms beter past bij de adviseur zelf dan bij een nieuwkomer. Bron: https://www.interconnects.ai/p/advice-for-new-people-in-ml

**Een podcast onderzoekt de rekenkosten van aandachtsmechanismen bij videogeneratie.** In TWIML schrijft Qualcomm-onderzoeker Mohsen Ghafoorian meer dan 86 procent van het rekenwerk in Wan 14B toe aan zelfaandacht. Hij legt uit hoe zijn team aandachtsmethoden combineert en een model verkleint voor minder krachtige hardware. Bron: https://twimlai.com/podcast/twimlai/hidden-attention-tax-ai-video-generation

## Hacker News

**Lezers bespreken wat de voorgestelde TRACE Act zou betekenen voor open modellen.**

Een deelnemer betoogt dat de registratieplicht ook kan gelden voor platforms die bepaalde modellen en afgeleiden verspreiden. Over de handhaving verschillen de lezers van mening. Ook de herkomst van een anoniem archief riep vragen op. Hoe ver het voorstel reikt, hangt nog af van de uitleg van de wettekst.

Bronnen: https://news.ycombinator.com/item?id=50852005, https://news.ycombinator.com/item?id=50847856, https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants, https://news.ycombinator.com/item?id=50850418, https://openface.co/

**Een taalkundige onderzoekt taal die aan de interne redenering van Claude wordt toegeschreven.** De auteur herkende woorden die op bestaande talen leken en stelde in de discussie een vertaling voor. Dat een passage te ontcijferen is, verklaart op zichzelf niet waarom een model haar heeft geproduceerd. Bron: https://news.ycombinator.com/item?id=50847550

**Een gemelde weigering rond Kindle leidt tot discussie over de zeggenschap van gebruikers.** Een gebruiker schreef dat Claude Code een taak met gekochte boeken had afgebroken. Anderen vertelden tegenstrijdige verhalen over vergelijkbare verzoeken. De discussie biedt anekdotes en geen systematische test van het weigeringsgedrag. Bron: https://news.ycombinator.com/item?id=50855390

**Ontwikkelaars bespreken wie voor programmeeragenten moet betalen.**

De dienst Radius van Earendil riep vragen op over de financiering van het werk van de makers van Pi. In een aparte discussie beschreven gebruikers hoe ze agenten via accounts van hun werkgever laten werken om bedrijfsgegevens en kosten onder één contract te houden.

Bronnen: https://news.ycombinator.com/item?id=50853931, https://news.ycombinator.com/item?id=50856699, https://earendil.com/posts/radius/, https://github.com/charmbracelet/crush/releases/tag/v1.0.0, https://news.ycombinator.com/item?id=50848919

**Lezers stellen vragen bij de vergelijking achter de verzekeringscijfers van Waymo.** Volgens cijfers van Swiss Re die in de discussie werden aangehaald, waren er 93,7 procent minder claims voor materiële schade en 95,2 procent minder voor letselschade dan bij menselijke bestuurders in dezelfde postcodegebieden. Lezers vroegen in hoeverre de geografische vergelijking rekening houdt met verschillen in routes en rijomstandigheden. Bronnen: https://news.ycombinator.com/item?id=50857341, https://www.swissre.com/reinsurance/insights/waymo-safety.html

## YouTube

**In Stanfords cursus CS230 is te zien hoe een model in een werkend product terechtkomt.** Kian Katanforoosh behandelt in het achtste college promptketens, het ophalen van informatie en agenten. De gepubliceerde beschrijving legt uit waar een ontwikkelaar afzonderlijke fasen van een systeem kan evalueren. Bron: https://www.youtube.com/watch?v=4nqAwz7TXtE

**Twee interviews onderzoeken wat AI-bedrijven nog missen.**

Bij a16z betoogt Nicole Fitzgerald, topvrouw van Tacit Labs, dat voor wetenschappelijk werk betere verslaglegging van experimenten nodig is. Benedict Evans en Steven Sinofsky bespreken de kloof tussen incidenteel en veelvuldig AI-gebruik. Beide interviews geven de inschattingen van de sprekers weer.

Bronnen: https://www.youtube.com/watch?v=MlasZDbo5YQ, https://www.youtube.com/watch?v=RN0RgOeBXNE

**Bloomberg en The Economist onderzoeken chips en verantwoordelijkheid.**

Bloomberg Originals behandelt de pogingen van China om ondanks exportbeperkingen geavanceerde chips te ontwikkelen. The Economist vraagt Anduril-topman Brian Schimpf wie verantwoordelijk is voor beslissingen waarbij autonome wapens betrokken zijn.

Bronnen: https://www.youtube.com/watch?v=rXipBpQDQBM, https://www.youtube.com/watch?v=SWKQIBD2AQc

**Duitstalige programma’s onderzoeken AI-risico’s en lokaal dicteren.**

De documentaire van ARTE vergelijkt de standpunten van Geoffrey Hinton, Yoshua Bengio en Yann LeCun. Het programma c’t 3003 van Heise test lokale dicteerhulpmiddelen zoals Handy en OpenWhispr. Deze samenvattingen zijn gebaseerd op de programmabeschrijvingen.

Bronnen: https://www.youtube.com/watch?v=v5h4Jp_IzbQ, https://www.youtube.com/watch?v=Nh_Onwb4ONk

**Tsjechische en Slowaakse programma’s bespreken hoe mensen AI gebruiken.**

In AI v kostce demonstreert Tom Krcha een visuele werkomgeving voor agenten. Op Aktuality.sk bespreekt wetenschapscommunicator Samo Kováčik de overvloed aan informatie en hoe mensen bepalen welke beweringen ze geloven.

Bronnen: https://www.youtube.com/watch?v=ntJKNIPlPhE, https://www.youtube.com/watch?v=M9keLpz0NNw

## In het kort

**Mozilla meldt 146 fouten in Firefox in ongeveer drie weken.**

Bij een controle met AI-ondersteuning vond het project 17 ernstige problemen. Ontwikkelaars controleerden de bevindingen en een tweede ontwikkelaar beoordeelde de patches voordat ze werden opgenomen. De resultaten zijn gemeld door Mozilla en zijn modelleverancier.

Bron: https://openai.com/business/customer-stories/mozilla-firefox-security

**GitHub herziet de omvang van het beveiligingsincident in mei.** Volgens GitHub trof het incident ongeveer 4.300 interne repository’s en ook een sleutel waarmee updates van Enterprise Server werden ondertekend. GitHub verving de sleutel op 26 mei. Onder de gekopieerde gegevens waren contactgegevens van enkele klanten. Volgens GitHub bleven repository’s binnen organisaties van klanten buiten schot. Bron: https://blog.github.com/security/update-on-the-may-2026-github-security-incident/

**Europese instanties buigen zich over softwareherstel en updates voor medische hulpmiddelen.**

De Europese Commissie kondigde een wedstrijd van 15 miljoen euro aan voor het verhelpen van kwetsbaarheden met AI. De Britse MHRA startte daarnaast een raadpleging over plannen waarmee fabrikanten van medische hulpmiddelen al tijdens de certificering afspraken kunnen maken over een reeks toekomstige softwarewijzigingen. De richtlijnen zijn nog een ontwerp.

Bronnen: https://digital-strategy.ec.europa.eu/en/news/commission-launches-challenge-ai-powered-cybersecurity, https://www.gov.uk/government/news/mhra-seeks-views-on-software-and-ai-medical-devices-improvements

**IEEE keurt de standaard voor ethernet met 1,6 terabit per seconde goed.** Acht kanalen dragen elk 200 gigabit per seconde over. Verschillende leveranciers bieden al compatibele onderdelen aan. De goedkeuring op zichzelf zegt niets over het gebruik of de onderlinge compatibiliteit in de praktijk. Bron: https://www.theregister.com/networks/2026/12/11/newly-approved-p8023dj-standard-spins-ethernet-to-16-terabits-per-second/5316002

**Een datacenter in Arizona kreeg een vergunning zonder extra voorwaarden.** Volgens 404 Media konden de bestuurders van Cochise County na een vergadering van negen uur, waarvan ongeveer vier uur voor inspraak, de voorgestelde voorwaarden niet toevoegen. Het bericht geeft meer details over de goedkeuring waarover deze site op 11 december schreef. Bron: https://www.404media.co/arizona-county-approved-elon-musks-50-billion-data-center-after-9-hour-meeting/

## Om in de gaten te houden

De nieuwe cachevoorwaarden van Google voor Gemini 4 gaan op 12 januari 2027 in.
