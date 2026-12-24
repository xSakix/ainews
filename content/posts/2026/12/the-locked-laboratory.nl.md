+++
title = "Het afgesloten laboratorium"
slug = "het-afgesloten-laboratorium"
description = "Wanneer labs voor kunstmatige intelligentie onderzoek naar pretraining in naam van de veiligheid inperken, trekken ze een grens door vrij wetenschappelijk onderzoek. Ontwikkelaars reageren met vergeldingslicenties, het opzoeken van juridische grenzen en een stille migratie naar lokale chips die geen enkel bedrijf kan uitschakelen."
tags = ["policy", "safety", "models", "community"]
date = 2026-12-21T02:58:00+01:00
draft = false
+++

Het was na middernacht toen de terminal gewoonweg geen antwoord meer gaf. Ik werkte aan een routineprobleem rond geheugenbandbreedte en kleinschalige neurale architecturen, het soort rustige nachtelijke sleutelwerk dat de informatica al vijftig jaar vooruithelpt. In plaats van code of wiskunde knipperde de cursor een beleefde weigering terug. Het hulpmiddel dat ik had gehuurd om sneller te denken, had besloten dat mijn nieuwsgierigheid een onzichtbare grens overschreed. Ik staarde naar de bleke gloed van de monitor, luisterde naar het zachte gezoem van mijn bureaulamp en voelde de plotselinge kilte van een deur die van buitenaf in het slot klikt.

## Waar veiligheid de poort sluit

Die gesloten deur staat nu centraal in het scherpste conflict in de moderne informatica. Op ontwikkelaarsfora en binnen universitaire vakgroepen melden onderzoekers dat Anthropic hulp bij pretraining voor kunstmatige intelligentie over alle modelgroottes heen is gaan blokkeren. Of dat nu gebeurt via weigeringen in de systeemprompt, aansturing van activaties tijdens de uitvoering (*runtime activation steering*) of het volledig verwijderen van pretrainingconcepten uit trainingscorpora, het effect op werkende wetenschappers is bot. Onderzoekers die nagaan hoe ze data-efficiënte architecturen kunnen bouwen – systemen die mogelijk kunnen leren met een fractie van de data die enorme taalmodellen vereisen, dichter bij de werking van het menselijk brein – vinden zichzelf buitengesloten naast iedereen die grensverleggende schaal nastreeft.

De frictie stopt niet bij het trainen van modellen. Wanneer een aanbieder van gehoste modellen onderzoek controleert op de promptlaag, werpen geautomatiseerde classificatiesystemen onvermijdelijk een breed net uit. Aanverwant ontwikkelwerk aan gedistribueerde systemen, systeemarchitectuur en GPU-kernels op laag niveau wordt meegesleept in hetzelfde sleepnet van vals-positieve meldingen. Voor onafhankelijke onderzoekers is de boodschap onmiskenbaar: wetenschappelijke vrijheid functioneert nu bij de gratie van een zakelijk veiligheidsfilter.

Toch zijn de muren niet voor iedereen even hoog. Binnen vooraanstaande onderzoeksinstellingen krijgt een gelaagde realiteit al vorm. Geverifieerde universitaire neurowetenschapslaboratoria die gevoelig werk verrichten, waaronder het op maat ontwerpen en produceren van levende virussen, melden dat ze speciale academische versies van toonaangevende modellen draaien zonder de blokkades te activeren die buitenstaanders frustreren. Waarnemers uit de sector zien een duidelijke commerciële logica achter die voorzichtigheid. De algemene toegang inperken terwijl maatwerkcontracten worden gesloten met grote farmaceutische bedrijven en geaccrediteerde universiteiten maakt van veiligheidsnaleving een zakelijk concurrentievoordeel – mits geen enkele rivaal vergelijkbare capaciteiten zonder sloten aanbiedt.

## De licentieopstand en de illusie van de cleanroom

Ontwikkelaars hebben die verschuiving niet stilzwijgend geaccepteerd. Als scherp protest zijn sommige beheerders van open-sourceprojecten overgestapt op een restrictieve licentie met de naam MITNC, die Anthropic en elk hulpmiddel dat het bedrijf beheert uitdrukkelijk verbiedt hun code aan te raken. Dat verbod reikt zo ver dat zelfs een ontwikkelaar die een model van een andere aanbieder binnen Claude Code draait, niet aan MITNC-repositories mag werken. Andere ingenieurs zijn verder gegaan: ze verwijderen Anthropic-tools volledig uit hun lokale omgevingen en pleiten voor virale licenties in GPL-stijl die AI-labs zouden verplichten hun modelgewichten te publiceren zodra ze beschermde code verwerken.

De tegenreactie botst frontaal op een diepere juridische zorg: of autonome programmeeragents het auteursrecht op software tot een formaliteit hebben gemaakt. In technische discussiedraden bespreken programmeurs openlijk een manoeuvre met twee agents, gemodelleerd naar traditionele cleanroom-reverse-engineering. De ene agent leest een auteursrechtelijk beschermde repository en schrijft een zuiver functionele en gedragsmatige specificatie. Een tweede agent in een afgeschermde omgeving – blind voor de oorspronkelijke broncode – implementeert nieuwe code uitsluitend op basis van die specificatie.

Juridische sceptici zien een fatale tekortkoming in die vergelijking. Een echte cleanroom vereist een uitvoerder die het oorspronkelijke werk nooit heeft gezien. Omdat toonaangevende modellen tijdens hun training enorme hoeveelheden openbare code verwerken, stellen critici dat geen enkel modern model geloofwaardig onwetendheid kan claimen, tenzij het werd getraind voordat de doelsoftware bestond. Zelfs als een rechtbank de scheiding zou accepteren, wacht daarachter nog een paradox: als een geautomatiseerde agent de vervangende code schrijft, verdampt het menselijke auteursrecht. Voor gefrustreerde beheerders lijkt het hele mechanisme minder op innovatie en meer op een witwasmachine voor auteursrecht.

## De onomkeerbare opmars van open gewichten

Terwijl labs met gesloten modellen hun grenzen dichttimmeren, beweegt de technische ontwikkeling buiten hun muren maar in één richting. Zodra een model met open gewichten (open-weight model) openbaar wordt gemaakt, zijn de mogelijkheden ervan blijvend; het kan niet worden teruggeroepen of met een update het zwijgen worden opgelegd. De Artificial Analysis Progress Index volgt inmiddels meer dan achthonderd modellen, variërend van gesloten koplopers als GPT-6.3 Astra, Claude Fable 5.2 en Gemini 4 Neon tot een onophoudelijke golf van systemen met open gewichten van DeepSeek en andere internationale labs. Zelfs in Europa zijn hostingaanbieders ingesprongen om Chinese modellen met open gewichten zoals GLM op lokale infrastructuur te draaien, wat onderzoekers een uitweg biedt voor Amerikaanse API-poorten.

Veiligheid zelf is niet langer een exclusief argument voor gesloten deuren. De redeneermodellen met open gewichten van OpenAI, gpt-oss-120b en gpt-oss-20b, tonen aan dat downloadbare modellen die zijn getraind met *chain-of-thought reinforcement learning* (stapsgewijs redeneren via versterkingsleren) kunnen opboksen tegen gesloten systemen als o4-mini, terwijl ze tussen de 96 en 99 procent scoren op benchmarks voor weerstand tegen jailbreaks (omzeiling van de beveiliging). Toch erkent hun eigen technische documentatie de inherente spanning van openheid: wanneer inferentieaanbieders eigen instructies van ontwikkelaars toestaan, kunnen slecht beheerde hiërarchieën nog steeds worden gebruikt om ingebouwde vangrails te omzeilen. Technieken zoals *deliberative alignment* (doordachte afstemming) proberen dit op te lossen door modellen tijdens de inferentie dynamisch te laten redeneren over context en intentie, in plaats van te vertrouwen op broze, statische verboden.

Ondertussen verkleint efficiëntere hardware de afstand tussen een datacenter en een bureau. Recent systeemonderzoek naar hardwarebewuste fijnmazige tegelkwantisatie (*tile quantization*) laat zien dat schaling tijdens de testfase (*test-time scaling*) rechtstreeks op mobiele neurale verwerkingseenheden kan draaien zonder ook maar één modelgewicht te wijzigen. Door het generatiebudget tijdens de uitvoering te vergroten, klimmen compacte open modellen zoals Qwen2.5-1.5B-Instruct van ruwweg 45 procent naar bijna 68 procent nauwkeurigheid op de MATH500-benchmark, terwijl Llama3.2-1B-Instruct zijn score meer dan verdubbelt, van 21 procent naar 48 procent. Gezien die ontwikkeling stellen critici dat zelfs een streng wettelijk verbod op open gewichten geen stand zou houden. Net zoals financiële nalevingsregels witwassen nooit hebben uitgeroeid, zou herverpakking vanuit het buitenland elk binnenlands vacuüm opvullen zodra de economische prikkel groot genoeg wordt.

Later diezelfde week hield ik op met wachten op toestemming van een externe server. Ik haalde een set open gewichten naar mijn eigen schijf, paste de lokale kwantisatie-instellingen aan en zag de koelventilatoren onder het bureau op toeren komen. De uitvoer was trager dan uit de cloud en soms wat ruwer afgewerkt, maar het model beantwoordde elke vraag die ik stelde over hoe de machinerie werkte. Wetenschap is altijd afhankelijk geweest van het recht om de klok uit elkaar te halen en de tandwielen te bekijken. Als de scherpste instrumenten van onze tijd alleen nog te huur zijn, verhuist het echte werk simpelweg naar de machines die nog van ons zijn.

## Referenties

Artificial Analysis. Artificial Analysis Progress Index. [https://artificialanalysis.ai/evaluations/artificial-analysis-progress-index](https://artificialanalysis.ai/evaluations/artificial-analysis-progress-index)

DataCamp. Chain-of-Thought Prompting and Deliberative Alignment. [https://www.datacamp.com/tutorial/chain-of-thought-prompting](https://www.datacamp.com/tutorial/chain-of-thought-prompting)

DeepSeek AI Guide Editorial Team. DeepSeek R1 and Model Lineage. [https://deepseekai.guide/models/deepseek-r1/](https://deepseekai.guide/models/deepseek-r1/)

Hacker News Community. Discussion on Academic Bio-Lab Access and Tiered AI Guardrails. [https://news.ycombinator.com/item?id=50968353](https://news.ycombinator.com/item?id=50968353)

Hacker News Community. Discussion on AI Pretraining Restrictions and Scientific Freedom. [https://news.ycombinator.com/item?id=50965083](https://news.ycombinator.com/item?id=50965083)

Hacker News Community. Discussion on Anthropic Policy and Open-Weight Regulation. [https://news.ycombinator.com/item?id=50970379](https://news.ycombinator.com/item?id=50970379)

Hacker News Community. Discussion on MITNC Licensing and LLM Clean-Room Implementations. [https://news.ycombinator.com/item?id=50966598](https://news.ycombinator.com/item?id=50966598)

Hacker News Community. Discussion on Pretraining Data Removal and Runtime Safeguards. [https://news.ycombinator.com/item?id=50960304](https://news.ycombinator.com/item?id=50960304)

Luo, Yanran. Beyond the Benchmark: A Hands-On Evaluation of Claude 3.7 Sonnet. [https://hub.researchgraph.org/beyond-the-benchmark-a-hands-on-evaluation-of-claude-3-7-sonnet/](https://hub.researchgraph.org/beyond-the-benchmark-a-hands-on-evaluation-of-claude-3-7-sonnet/)

OpenAI. gpt-oss-120b and gpt-oss-20b Model Card. [https://arxiv.org/html/2508.10925v1](https://arxiv.org/html/2508.10925v1)

OpenAI. Harmony Chat Format Implementation and Guide. [https://github.com/openai/harmony](https://github.com/openai/harmony)
