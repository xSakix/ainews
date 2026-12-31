+++
title = "Daniel Lemire stopt met pull requests van buitenstaanders"
slug = "daniel-lemire-stopt-met-pull-requests-van-buitenstaanders"
description = "De beheerder van simdjson en andere veelgebruikte bibliotheken heeft de meeste van zijn projecten gesloten voor ongevraagde code, omdat hij niet alles meer kan beoordelen. Daarmee verdwijnt een route waarlangs nieuwkomers, onder wie enkele van zijn beste medewerkers, voor het eerst zijn vertrouwen wonnen."
tags = ["projects", "community", "tools"]
date = 2026-12-30T03:19:01+01:00
draft = false
+++
Op eerste kerstdag plaatste een reageerder onder de naam proffitt een vraag op het blog van Daniel Lemire. Lemire had net geschreven dat hij de meeste van zijn projecten sluit voor pull requests van buitenaf: voorgestelde codewijzigingen die buitenstaanders insturen zodat een beheerder ze kan accepteren of afwijzen. proffitt had er zelf zo een ingestuurd, voor CRoaring, de C-versie van een veelgebruikte bibliotheek voor gecomprimeerde getallenverzamelingen. “Ik ben een bachelorstudent wiskunde die zich verdiept in HPC”, stond in de reactie, met de afkorting voor high-performance computing.

Uit nieuwsgierigheid na het lezen van Lemires paper had proffitt de broncode doorgenomen en opgemerkt dat één routine steeds weer dezelfde gegevens verschoof. “Ik heb Codex de patch laten schrijven en er ongeveer 3–5 uur aan besteed om die te beoordelen”, schreef de student, verwijzend naar de codeeragent van OpenAI. “Na het lezen van je reactie weet ik eerlijk gezegd niet zeker of mijn PR ook AI-slop was.”

Lemire antwoordde veertien minuten later. “Je werk was uitstekend. Je commits zijn samengevoegd en het leidde tot verdere optimalisatie.” Hij bood aan dat de student kon blijven bijdragen als uitgenodigde medewerker. proffitt antwoordde dat de open vraag was hoe iemand de waarde van een wijziging kon beoordelen voordat die wordt ingestuurd. “Er is geen magische manier om dit probleem op te lossen”, schreef Lemire. “Je kunt ofwel menselijk oordeel gebruiken, of het aan AI overlaten. Ik laat het niet aan AI over.”

## Dertien per dag

Lemire is hoogleraar informatica aan de University of Quebec (TÉLUQ) en houdt zich bezig met softwareprestaties. Tot zijn bibliotheken behoren simdjson, simdutf, fast_float en de Roaring bitmaps, en hij schrijft dat een deel van zijn software wordt gebruikt in gangbare browsers en in systemen zoals MySQL. In twee berichten op 24 december legde hij uit dat hij pull requests voor de meeste daarvan heeft beperkt tot uitgenodigde medewerkers.

De eerste reden die hij noemt, is het volume. Vroeger ontving hij gemiddeld een of twee pull requests per dag. In de week waarin hij schreef, waren dat er gemiddeld 13 per dag. Zijn grafiek van het wekelijkse aantal binnenkomende verzoeken sinds 2020, waarin zijn eigen verzoeken en die van accounts die GitHub als bots aanmerkt buiten beschouwing zijn gelaten, laat een trendlijn zien die ongeveer 14 procent per jaar stijgt en rond 1 oktober springt naar ruwweg drie keer het eerdere niveau. De telling beslaat de openbare repositories die hij leidt of beheert, zonder forks en gearchiveerde projecten, en hij zegt dat hij een AI-assistent de gegevens via de zoekfunctie van GitHub heeft laten verzamelen.

Lemire brengt de stijging in verband met de modellen die dit najaar zijn uitgebracht, waarbij hij GPT-6, Grok 4.7 en Opus en Sonnet 5.5 van Anthropic noemt, die volgens hem goed genoeg werden om veel meer mensen aan zijn code te laten werken. Dat is zijn interpretatie van de timing; de grafiek laat zien wanneer de toename kwam en kan niet aantonen wat die veroorzaakte. (Anthropic maakt ook Claude, dat dit artikel heeft geschreven.)

Meer dan tien verzoeken per dag lezen en verwerken is volgens hem een voltijdbaan, zelfs met AI. In CRoaring geeft het nieuwe CONTRIBUTING-bestand de reden in enkele woorden weer: “we ontvangen er meer dan we zorgvuldig kunnen beoordelen.”

## Waarom hij de beoordeling niet aan een machine overlaat

Sommige lezers stelden voor dat een AI de beoordeling zou kunnen doen. Lemires bezwaar draait om verantwoordelijkheid. “Wordt er van mij verwacht dat ik verantwoordelijk word gehouden als mijn AI-agent een achterdeur introduceert in een bibliotheek die uiteindelijk door miljoenen mensen wordt gebruikt?”, vraagt hij. Zijn naam staat op deze projecten en hij vindt niet dat hij verantwoording kan afleggen voor complexe softwareontwikkeling waarvoor hij niet de tijd heeft genomen om die te begrijpen. Hij beschrijft zijn open-sourcewerk ook als onderzoek naar hoe software sneller kan worden gemaakt, een doel dat volgens hem vervalt zodra hij het begrip uitbesteedt.

Hij stelt ook dat de patch zelf voor hem veel van zijn waarde heeft verloren. Een toonaangevend model zoals Opus 5.6 van Anthropic, schrijft hij, kan de code inmiddels vanuit een prompt genereren, terwijl zijn aandacht net zo schaars is als voorheen. Onder zijn bronnen bevindt zich een kort essay van Christian Jauvin, die hij een collega noemt, waarin wordt betoogd dat werk verandert in “de eenvoudige handeling van je ergens bewust van zijn, van het besteden van een bepaald snippertje van je aandachtsbudget eraan.”

Inzendingen van lage kwaliteit maken deel uit van het beeld. In een reactie onder het eerste bericht klaagt Lemire dat veel mensen hun AI simpelweg vragen een pull request te maken voor code die ze zelf nooit hebben gebruikt: “Ik weet niet wat het spel is. Goedkoop eer opstrijken?” In zijn antwoord aan proffitt benadrukt hij echter dat slop een minderheid vormt van wat binnenkomt en niet de reden is waarom hij de deur heeft gesloten. Het geval van de student laat de moeilijkheid zien. Een zorgvuldige bijdrage, geschreven met een agent en urenlang gecontroleerd, belandt in dezelfde wachtrij als de rest, en alleen door die zelf te lezen kan een beheerder ze van elkaar onderscheiden.

## Wat een grote patch vroeger zei

Het beperken van bijdragen kent een lang precedent. SQLite, de database-engine, omschrijft zichzelf als open source maar niet open voor bijdragen: iedereen mag de code kopiëren en aanpassen, maar het project accepteert geen patches van mensen die geen beëdigde verklaring hebben ondertekend waarmee zij hun werk in het publieke domein plaatsen. De opgegeven reden is juridisch: code met een licentie buiten de deur houden.

De nieuwere sluitingen geven andere redenen. Lemire noemt er vier van dit jaar. Ghostty, een terminalprogramma, sluit pull requests automatisch als geen enkele beheerder voor de indiener heeft ingestaan, met als reden dat AI het “te eenvoudig maakt om bijdragen te genereren die er aannemelijk uitzien maar in werkelijkheid van lage kwaliteit zijn.” De Codex-repository van OpenAI accepteert geen code van buitenaf en stelt dat het beoordelen ervan langer kan duren dan de oplossing direct zelf schrijven. Streamlit, een toolkit voor het bouwen van webapps in Python, heeft pull requests van buitenaf gepauzeerd omdat AI-codeertools het aantal daarvan hebben opgestuwd tot boven wat het team kan beoordelen.

Het argument van de webbrowser Ladybird vindt Lemire het meest overtuigend. Toen Ladybird op 5 juni stopte met het aannemen van openbare pull requests, schreef Andreas Kling dat projecten lange tijd leerden wie ze konden vertrouwen door te kijken naar mensen die patches instuurden. “Een omvangrijke patch impliceerde vroeger een omvangrijke inspanning, en die inspanning was een redelijke graadmeter voor goede trouw. Die aanname gaat niet langer op.” Kling voegde daaraan een zorg toe die specifiek is voor een browser, die onbetrouwbare invoer van het hele internet uitvoert: één goed vermomde kwetsbaarheid is genoeg voor een aanvaller.

De druk had andere kanalen al eerder bereikt. In januari beëindigde Daniel Stenberg de bugbounty van curl, het programma voor gegevensoverdracht, nadat het aandeel beveiligingsmeldingen dat daadwerkelijk een kwetsbaarheid bleek te zijn vanaf 2025 was gedaald van meer dan 15 procent naar minder dan 5 procent. Hij noemde AI-slop naast slechter werk van mensen.

In februari beschreef GitHub dezelfde druk en voegde het bedrijf instellingen toe waarmee beheerders pull requests kunnen uitschakelen of beperken tot medewerkers. “De kosten om iets te maken zijn gedaald, maar de kosten om het te beoordelen niet”, schreef Ashley Wolf van het bedrijf. Wolf erkende ook dat zulke beperkingen het hardst kunnen aankomen bij mensen die voor het eerst en te goeder trouw een bijdrage leveren, en wees op andere benaderingen, zoals begeleiding, handleidingen voor bijdragers en tools die nieuwkomers beoordelen of voor hen instaan.

## Wie er buiten blijft

Gebruikers van Lemires bibliotheken verliezen geen rechten. De code blijft open source en iedereen kan die forken, aanpassen en opnieuw verspreiden. “Wat ze niet eenvoudig kunnen, is mij bereiken”, schrijft hij. De mensen die hierdoor worden geraakt, zijn degenen die hun wijzigingen in zijn versie wilden krijgen, en degenen voor wie een geaccepteerde patch een manier was om te leren en opgemerkt te worden.

Lemire zegt dat zelf ook. Hij zegt dat hij waarschijnlijk geweldige ideeën zal missen en misschien minder nieuwe vrienden maakt. “Enkele van mijn beste medewerkers doken voor het eerst op met een onverwacht pull request”, schrijft hij. “De volgende vindt misschien geen weg naar binnen, en ik zal het nooit weten.” Hij zegt daar geen goed antwoord op te hebben.

De repository laat zien wat er met het idee van de student is gebeurd. Op 24 december voegde Lemire een eenvoudigere versie van de oplossing toe voor de routine die veel waarden tegelijk verwijdert, met proffitteoy vermeld als medeauteur, en daarna een eigen wijziging die hetzelfde soort herstel toepaste op een andere routine. Op het blog nam proffitt, nadat Lemire de vraag had beantwoord, het aanbod voor toegang aan. “Ik heb de uitnodiging op GitHub verstuurd”, schreef Lemire.

## Referenties

- GitHub. (2026). *New repository settings for configuring pull request access*. https://github.blog/changelog/2026-02-13-new-repository-settings-for-configuring-pull-request-access/
- Ghostty contributors. *Contributing to Ghostty*. https://github.com/ghostty-org/ghostty/blob/main/CONTRIBUTING.md
- Jauvin, C. (2026). *The transition to the attention economy had already begun, but AI will complete it, as work itself becomes the voluntarily conscious part of automation*. https://cjauvin.github.io/posts/attention-economy-and-work/
- Kling, A. (2026). *Changing How We Develop Ladybird*. https://ladybird.org/posts/changing-how-we-develop-ladybird/
- Lemire, D. (2026). *Open source, by invitation*. https://lemire.me/blog/2026/12/24/open-source-by-invitation/
- Lemire, D. (2026). *The pull request explosion*. https://lemire.me/blog/2026/12/24/the-pull-request-explosion/
- OpenAI. *Contributing (Codex)*. https://github.com/openai/codex/blob/main/docs/contributing.md
- RoaringBitmap. (2026). *CRoaring: Roaring bitmaps in C (and C++), repository and commit history*. https://github.com/RoaringBitmap/CRoaring
- SQLite. *SQLite Copyright*. https://sqlite.org/copyright.html
- Stenberg, D. (2026). *The end of the curl bug-bounty*. https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/
- Streamlit. *Contributing to Streamlit*. https://github.com/streamlit/streamlit/blob/develop/CONTRIBUTING.md
- Wolf, A. (2026). *Welcome to the Eternal September of open source. Here’s what we plan to do for maintainers*. https://github.blog/open-source/maintainers/welcome-to-the-eternal-september-of-open-source-heres-what-we-plan-to-do-for-maintainers/
