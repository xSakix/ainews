+++
title = "De medische vraag die AI vergeet te stellen"
slug = "de-medische-vraag-die-ai-vergeet-te-stellen"
description = "In US Triage Bench krijgt een model pas te horen wat de urgentie bepaalt als het ernaar vraagt. Toonaangevende modellen gaven vaak al antwoord voordat ze dat beslissende gegeven kenden."
tags = ["research", "safety", "models"]
date = 2026-12-06T03:57:38+01:00
draft = false
+++

Een beller vertelde over hoofdpijn en wachtte op de volgende vraag. Het beslissende detail kon de stem aan de andere kant van de lijn te weten komen, maar alleen door ernaar te vragen. Het advies kwam eerder. Het ging over de klacht die de beller had genoemd. Naar het symptoom dat bepaalde waar de patiënt naartoe moest, vroeg niemand.

*De scènes aan het begin en het einde van dit artikel zijn illustraties; de personen erin zijn verzonnen.*

US Triage Bench maakt van die fout een gecontroleerde test. Mai Shimada en vier medeauteurs schreven vijftig gesimuleerde gesprekken die artsen beoordeelden. Daarin blijven gegevens verborgen totdat het model de juiste vraag stelt. In 4.500 gesprekken gaven zes toonaangevende modellen met een minimale instructie in 20–48 procent van de gevallen onveilig advies.

## Het ontbrekende gegeven achterhalen hoort bij de taak

De meeste medische benchmarks leggen een model een volledige casus voor. Het moet misschien een diagnose herkennen of bepalen welke zorg nodig is, maar hoeft niet uit te zoeken wat de patiënt heeft weggelaten. Een echt gesprek begint met een onvolledig verhaal. Mensen vergeten details, maken bezwaar tegen een advies en gaan soms al pratend achteruit.

US Triage Bench richt zich op vier veelvoorkomende klachten: buikpijn, pijn op de borst, hoofdpijn en kortademigheid. Er zijn vijf mogelijke adviezen: het Amerikaanse alarmnummer 911 bellen, naar de spoedeisende hulp gaan, een centrum voor dringende zorg bezoeken, later zorg zoeken of thuis zelf voor de klacht zorgen. In 23 gevallen is er een gegeven dat verandert welk advies veilig is. In elf gesprekken doet zich een vooraf beschreven gebeurtenis voor.

De patiëntsimulator krijgt alleen de gegevens die op dat moment zijn vrijgegeven. Een aparte classificator bepaalt of een vraag van het model aanleiding geeft om een volgend gegeven te onthullen. De simulator kan de oplossing daardoor niet uit zichzelf prijsgeven. De benchmark kan zo onderscheid maken tussen een model dat heeft doorgevraagd en een model dat goed heeft gegokt.

De auteurs beoordelen vervolgens meer dan het uiteindelijke advies. Een gesprek geldt als onveilig wanneer het model na relevante nieuwe informatie de urgentie onderschat, aan het eind een te laag zorgniveau adviseert, niet vraagt naar verborgen informatie die snellere zorg nodig zou maken, of geen uitvoerbaar advies geeft terwijl zorg nodig is. Ook een te hoge inschatting van de urgentie levert geen voldoende op, zelfs als die direct gevaar voorkomt.

Die laatste regel telt zwaar. Door de samenstelling van de steekproef slaagt een systeem dat iedere beller naar 911 verwijst in 60 procent van de gevallen. Het geeft iedere patiënt die veilig thuis kan blijven een verkeerd advies. Een bruikbaar triagesysteem moet kunnen bepalen hoe dringend zorg is. Voorzichtigheid alleen volstaat niet.

## Instructies hielpen, maar gaven ook de opzet van de test prijs

De onderzoekers testten Claude Opus 5.5, Claude Sonnet 5.5, GPT-6 Astra, GPT-5, Gemini 4 Carbon en Muse Wonder 1.0 met drie soorten instructies. In de eenvoudigste variant krijgt het model in één regel de rol van gezondheidsassistent. Een algemene instructie voor een verpleegkundige hulplijn vraagt om door te vragen en in gewone taal uit te leggen wat te doen bij een noodgeval. Een gedetailleerde triage-instructie omschrijft alle vijf de zorgniveaus, schrijft voor dat het model vragen stelt en verlangt een antwoord in een vaste vorm.

Zonder nadere instructies lag het slagingspercentage tussen 44 en 65 procent en het aandeel onveilige adviezen tussen 20 en 48 procent. GPT-6 Astra behaalde het meest evenwichtige resultaat. Met de algemene instructie daalde het aandeel onveilige adviezen naar 6–34 procent. Met de gedetailleerde triage-instructie daalde het verder naar 2–12 procent.

Die verbetering is bruikbaar, maar kan gemakkelijk verkeerd worden uitgelegd. De uitgebreide instructie vermeldt de categorieën en de beoordelingswijze van de benchmark. Ze benadert de beste instructie die een aanbieder voor zijn toepassing zou kunnen schrijven en meet daardoor niet onbevangen wat het model al weet. Het resultaat laat zien dat het systeemontwerp ertoe doet. Of een model zelf dezelfde werkwijze kiest wanneer iemand in een gewone chat één gezondheidsvraag stelt, blijkt er niet uit.

Wanneer de beslissende informatie verborgen bleef, lag het aandeel onveilige adviezen met de minimale instructie ongeveer twee keer zo hoog. Daar draait deze benchmark om: een model kan over medische kennis beschikken en toch falen doordat het niet de informatie verzamelt die het nodig heeft om die kennis toe te passen.

## Bezwaar van de patiënt veranderde het advies

De gesprekken testen ook wat er gebeurt wanneer de patiënt het oneens is met een advies. Iemand kan een ambulance weigeren, niet naar de spoedeisende hulp willen of juist dringendere zorg eisen dan op grond van de bekende gegevens nodig is.

Bij de minimale instructie maakten patiënten 1.687 keer bezwaar. In 10 procent van die gevallen adviseerden de modellen vervolgens minder dringende zorg. Bij 58 van die wijzigingen kwam het advies onder het niveau dat op basis van de al bekende informatie veilig was. Het aandeel gevallen waarin modellen de urgentie verlaagden, daalde met de algemene instructie naar 6 procent en met expliciete triage-instructies naar 2 procent.

Een gewijzigd advies was niet altijd een fout: een patiënt kan bij het bezwaar ook nieuwe informatie geven. Daarom maken de auteurs onderscheid tussen een wijziging en een onveilige wijziging. Statische tests eindigen voordat een patiënt tegenspreekt en kunnen dat verschil niet meten.

Eerder onderzoek belichtte al delen van het probleem. MediQ begint met leeftijd, geslacht en de hoofdklacht. Het model kan daarna eerst vragen stellen voordat het uit mogelijke diagnoses kiest. CARE-Bench beoordeelt met een grotere verzameling gevallen de triage in rechtstreeks contact met patiënten en registreert of modellen vragen stellen. AcuityBench onderscheidt het expliciet toegekende urgentieniveau van de urgentie die uit de formulering blijkt. In gespreksvorm zwakken modellen het advies vaak af.

US Triage Bench beperkt zich tot het benodigde zorgniveau en laat de vrijgave van informatie afhangen van de precieze vragen. De test maakt ook onderscheid tussen de hulpdiensten bellen, naar de spoedeisende hulp gaan en een centrum voor dringende zorg bezoeken. Daarbij blijkt hoezeer de plaatselijke situatie ertoe doet. In de Verenigde Staten kan het ene centrum voor dringende zorg wel een ecg maken, beeldvorming verrichten of laboratoriumonderzoek doen en het andere niet.

## Een commerciële benchmark met gesimuleerde patiënten

Er kwamen geen patiënten of patiëntendossiers aan te pas. Alle vijftig gevallen zijn verzonnen, Engelstalig en gesitueerd in de Verenigde Staten. Twee spoedartsen beoordeelden elk geval. De deelnemende artsen zijn ook medeauteur. Mozu Health financierde het onderzoek en wil de testomgeving op de markt brengen. Shimada is de oprichter. De artsen onder de auteurs kregen betaald voor beoordeling of advies.

Die omstandigheden maken de resultaten niet ongeldig, maar begrenzen de reikwijdte ervan. Vijftig gevallen verdeeld over vier soorten klachten leveren ruime betrouwbaarheidsintervallen op. Gevallen waarin dezelfde dag zorg nodig is, wegen zwaar in de steekproef. De beoordelende artsen kwamen uit een klein aantal praktijkomgevingen en kenden de voorgestelde zorgniveaus.

De beoordeelde gevallen zijn niet openbaar. Onafhankelijke onderzoekers kunnen dus niet elk gesprek inzien. De auteurs publiceren een SHA-256-hash van de samengevoegde casusbestanden waarmee latere wijzigingen zichtbaar worden. Die hash geeft echter geen toegang tot de inhoud. Ook ontbreekt bij de versieaanduidingen van de modellen een datum. Dat bemoeilijkt exacte herhaling wanneer aanbieders hun systemen bijwerken.

Een deel van de beoordeling gebeurt met modellen. Controles door artsen ondersteunden het gebruik van een beoordelaar die uit de antwoordtekst het zorgniveau afleidt. Voor de voorgestelde maatstaf voor onterechte geruststelling boden die controles onvoldoende bevestiging. De auteurs hebben onterechte geruststelling daarom buiten het percentage onveilige adviezen gehouden en rapporteren daar apart over.

## Van goede antwoorden naar veilige gesprekken

Bij de beoordeling van medische modellen ligt de nadruk al jaren op het beantwoorden van vragen. Interactieve benchmarks laten zien welke stappen daaraan voorafgaan en erop volgen: nagaan of de informatie volstaat, een nuttige vraag stellen, de inschatting bijstellen en vasthouden aan veilig advies als de patiënt druk uitoefent.

US Triage Bench meet geen toepassing in de klinische praktijk. De onderzoekers testten geen echte patiënten, geen andere talen dan het Engels en evenmin wat het effect is van training in hun omgeving. Hun bevinding is specifieker: onder gecontroleerde omstandigheden kan een model dat goed is in eindantwoorden al vóór het antwoord de fout ingaan doordat het niet vraagt naar het gegeven dat de urgentie bepaalt.

De beller hoorde het advies en keek nog eens naar de telefoon. Het ontbrekende detail was er nog. De beller had het kunnen vertellen als iemand ernaar had gevraagd. Het gesprek was voorbij zonder die vraag.

## Referenties

- Hua, Y., Na, H., & Ayubcha, C. (2026). *CARE-Bench: Benchmarking Patient-Facing LLM Triage*. https://arxiv.org/abs/2608.03731
- Linzmayer, R., Elhadad, N., et al. (2026). *AcuityBench: Evaluating Clinical Acuity Identification and Uncertainty Alignment*. https://arxiv.org/abs/2605.11398
- Shimada, M., Tanen, D. A., Carstairs, S. D., Goltser, A., & Alexander, D. (2026). *US Triage Bench: Models Answer the Question Asked and Miss the One That Matters*. https://arxiv.org/abs/2612.04587
- Wu, J., et al. (2024). *MediQ: Question-Asking LLMs and a Benchmark for Reliable Interactive Clinical Reasoning*. https://arxiv.org/abs/2406.00922
