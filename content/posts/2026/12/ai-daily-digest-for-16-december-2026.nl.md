+++
title = "Dagelijks AI-overzicht – 16 december 2026"
slug = "dagelijks-ai-overzicht-16-december-2026"
description = "Anthropic ziet de productiviteitskloof tussen Amerikaanse bedrijfstakken groeien. GitHub past de prijs van codebeoordelingen aan en Google geeft muzikanten controle over afzonderlijke partijen in een nummer."
tags = ["research", "tools", "models", "projects"]
date = 2026-12-16T04:26:15+01:00
draft = false
+++

## Belangrijkste nieuws

**In de bedrijfstakken die het meest met AI te maken hebben, versnelde de productiviteitsgroei zes procentpunt meer.**

Uit een vergelijking die Anthropic op 15 december publiceerde, blijkt dat de jaarlijkse groei van de Amerikaanse arbeidsproductiviteit sinds 2025 in het kwart van de bedrijfstakken dat het meest aan AI is blootgesteld zes procentpunt meer versnelde dan in de overige sectoren. Bij de onderlinge verschillen in werkloosheid en beloning was geen vergelijkbare verandering te zien. De auteurs kunnen de invloed van AI niet scheiden van andere veranderingen in die bedrijfstakken. Het aparte panel dat melding maakt van persoonlijke productiviteitswinst bestaat uit Claude-gebruikers.

De auteurs maten tot en met het tweede kwartaal van 2026 de reële toegevoegde waarde per uur in 63 Amerikaanse bedrijfstakken. Per bedrijfstak vergeleken ze de recente groei met de eigen trend in 2020–2024. Banken, gegevensverwerking en software behoorden tot de sectoren met de grootste blootstelling. Bij een eerder beginpunt voor de vergelijking viel de trendbreuk kleiner uit.

Bron: https://www.anthropic.com/research/economic-index-december-2026-report

**GitHub verlaagt de prijs van automatische Adaptive-beoordelingen voor 17 dagen en wijzigt in januari de standaardinstelling.**

Automatische Adaptive-beoordelingen die van 15 tot en met 31 december volgens de tijd aan de Amerikaanse westkust worden toegewezen, kosten volgens GitHub 30 procent minder. Adaptive kan binnen de limiet van de beheerder kiezen uit Lite, Balanced en Max. GitHub schat het gebruikelijke gemiddelde verbruik aan credits per beoordeling op respectievelijk 0,25 dollar, 1,50 dollar en 10 dollar. Het gekozen inspanningsniveau weegt dus zwaarder dan de tijdelijke korting. Handmatig gestarte beoordelingen en beoordelingen met een vast inspanningsniveau vallen buiten de actie. Op 14 januari vervangt Adaptive de ingebouwde standaardinstelling Balanced, maar alleen waar geen andere instelling voorrang heeft.

De korting loopt tot 31 december om 23.59 uur aan de Amerikaanse westkust. Bij elke beoordeling staat welk niveau Copilot koos. Teams die na 14 januari Balanced willen behouden, kunnen die optie expliciet kiezen. Instellingen die tijdens de preview zijn opgeslagen, kunnen nu ook gelden bij organisaties die previewfuncties hadden uitgeschakeld.

Bron: https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/

**Google DeepMind introduceert Lyria 4 om bestaande opnamen te bewerken.**

Muzikanten kunnen in Flow Music één instrumentale partij veranderen of een songtekst vertalen met behoud van de oorspronkelijke melodie. Google vermeldt audio op 48 kHz en nummers van 45 seconden tot ongeveer vijf minuten. De Gemini API accepteert bij de introductie instrumentale opnamen. Opnamen met zang volgen later. De preview in de Gemini-app is bestemd voor Ultra-abonnees die daarvoor in aanmerking komen en biedt aanvankelijk geen bewerkingsfuncties.

De verandering begint al vóór de eerste noot. Volgens Google maakt het model een tijdschema waarin per onderdeel de instrumenten, het tempo, de tekst en de overgangen staan. In het voorbeeld van Google gaat het om een nummer van 48 seconden met 92 tellen per minuut. Een muzikant die het refrein wil veranderen, kan het model dat deel van het arrangement aanwijzen en de rest van de opname behouden.

Bron: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/

**OpenAI stopt met finetuning in eigen beheer door klanten.**

Sinds 15 december kunnen klanten geen nieuwe trainingstaken meer starten en de taakgeschiedenis niet meer inzien via de API of het dashboard. Die datum is vervroegd van 6 januari 2027. Toepassingen kunnen voor inferentie de bestaande identificatiecodes van gefinetunede modellen blijven aanroepen tot het bijbehorende basismodel uit de lucht gaat. Met deze stap komt na beperkingen voor nieuwe klanten in mei en inactieve klanten in juli feitelijk een einde aan de dienst.

Door de wijziging staat het gebruik van een model los van de toegang tot de trainingsgegevens uit het logboek. Een toepassing kan het aangepaste model blijven aanbieden terwijl de ontwikkelaar geen toegang meer heeft tot de achterliggende gebeurtenissen en meetwaarden van checkpoints. Ook verliezen organisatie-eigenaren de mogelijkheid om via de API projecten toegang tot elkaars checkpoints te geven of die toegang in te trekken. Al verleende rechten blijven gelden.

Bron: https://developers.openai.com/api/docs/deprecations

**Drie grafische kaarten bedienen meer Qwen-gebruikers, maar één gesprek verloopt trager.**

QEngine 2.4.0, uitgebracht op 15 december, verdeelt één exemplaar van Qwen4-35B-A3B over twee kaarten en plaatst een tweede op de derde kaart als elke kaart minstens 22 GB heeft. Op de drie RTX 3090-kaarten van de beheerder leverden 16 gelijktijdige prompts en antwoorden van 256 tokens samen 2.123 tokens per seconde op, tegen 1.820 in versie 2.3.0. Bij één gesprek daalde de snelheid van 551–560 naar 459 tokens per seconde doordat alleen het exemplaar op twee kaarten werd gebruikt.

De nieuwe versie maakt een afweging voor gedeelde machines. Met twee exemplaren van het model kan een tweede groep verzoeken op de derde kaart worden verwerkt. Wie één lange interactieve sessie draait, heeft geen tweede groep om daarheen te sturen. Het totaalcijfer geldt voor een server met een wachtrij van korte verzoeken. Alle metingen zijn gedaan op de hardware van de beheerder.

Bron: https://github.com/bpx03/QEngine/releases/tag/v2.4.0

**Eén werkgever schreef 60 procent van de doorlooptijd toe aan integratie.**

In zijn aantekeningen van 15 december over een bijeenkomst van softwareontwikkelaars in Rishikesh beschrijft Martin Fowler wat een deelnemer zes jaar lang bij een grote onderneming had gemeten. Integratieproblemen namen 60 procent van de doorlooptijd in beslag. Deelnemers vertelden hoe ze met agents informatie uit een verzameling rapporten haalden. Als de herkomst van de gevonden gegevens ontbrak, konden andere systemen er echter niet op vertrouwen. De bijeenkomst viel onder de Chatham House Rule en het cijfer betreft één werkgever.

Fowler tekent ook het verhaal van een andere deelnemer op over een topbestuurder die tijd vrijmaakte om teams het eens te laten worden over de terminologie. Daardoor waren hun systemen makkelijker te integreren. Een agent kon een cijfer uit een oud rapport opdiepen, maar het ontvangende team moest nog steeds weten waar dat cijfer vandaan kwam en wat de auteur ermee bedoelde.

Bron: https://www.martinfowler.com/fragments/2026-12-15.html

## Nieuwe modellen en releases

**Gemini CLI verandert de standaardsandbox.** In versie 0.74.0 draait de meegeleverde CLI op Node 22. In de standaardimage ontbreken globale installaties van npm en npx. Wie die voor een werkproces nodig heeft, kan ze inschakelen. Dezelfde versie stelt een tijdslimiet aan zoeken op internet en staakt nieuwe pogingen na annulering. Google publiceert een wijzigingsoverzicht zonder meetgegevens over het effect op de wachttijd bij zoekopdrachten.

Bron: https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.0

## Onderzoek

**Beoordelaars herkennen veelbelovende patches zonder uitvoeringstijd te besparen.** Salesforce testte twaalf taalmodellen op 448 voorgestelde codewijzigingen voor 62 optimalisatietaken. Elf beoordelaars konden op basis van een plan beter dan toeval onderscheid maken tussen voorstellen. Toen de onderzoekers de gemeten looptijden gebruikten om de uitvoering na te bootsen, verkortte het rangschikken van vijf alternatieven de tijd per geslaagde verbetering echter niet. De twee sterkste beoordelaars verloren hun voorsprong op de eigen beoordelaar van de agent zodra beide partijen alleen het eerste idee te zien kregen.

Bron: https://arxiv.org/abs/2612.21234

**Een model kan een mislukte poging benutten zonder dezelfde weg in te slaan.** FLEx vergelijkt de scores voor het volgende token met en zonder de mislukte poging in de context. Bij zes benchmarks en acht modellen steeg het aandeel opgaven dat binnen acht pogingen werd opgelost met 3,3 procentpunt ten opzichte van nieuwe onafhankelijke pogingen en met 11,5 procentpunt ten opzichte van opeenvolgende herkansingen. De methode vereist toegang tot tokenscores en een manier om mislukte pogingen te herkennen.

Bron: https://arxiv.org/abs/2612.21487

**Onthouden waar voorwerpen stonden helpt bij vragen nadat ze uit beeld zijn verdwenen.** LiveSpace bouwt uit een video een blijvende ruimtelijke kaart op en haalt per vraag waarnemingen op. Vergeleken met de online referentieversie van Qwen3.5-9B van de auteurs steeg de nauwkeurigheid op UCS-Bench met 5,5 procentpunt en op OVO-S-Bench met 7,9 procentpunt. De gemiddelde tijd tot een volledig antwoord nam daarbij toe van respectievelijk 0,47 naar 1,25 seconde en van 0,35 naar 0,98 seconde.

Bron: https://arxiv.org/abs/2612.18693

**LoopServe plant bij modellen die hetzelfde netwerkblok herhaaldelijk toepassen het werk binnen de generatie van elk token.** Bij vier van zulke modellen verwerkte het systeem bij gelijke vertraging en identieke criteria voor aanpassing twee keer zoveel verzoeken per tijdseenheid als loop-sglang. De vergelijking geldt specifiek voor architecturen met herhaalde lagen en een variabele rekendiepte.

Bron: https://arxiv.org/abs/2612.20507

## Economie en werk

**Anthropic publiceert zijn gebruiksindex voortaan maandelijks.** Op 15 december publiceerde het bedrijf gestandaardiseerde reeksen over productgebruik tot en met oktober. De chatgegevens gaan terug tot april 2024, de reeksen voor de eigen API en Claude Code tot april 2026. De cijfers verschijnen telkens ongeveer 45 dagen na afloop van de maand. De classificatiemethode is gewijzigd, waardoor vergelijkingen met eerder gepubliceerde schattingen voorzichtigheid vergen. De waarnemingen betreffen klanten van één aanbieder.

Bron: https://www.anthropic.com/research/economic-index-data-release-december-2026

**Vijf modellen verdwijnen uit de meeste toepassingen van Copilot.** GitHub bevestigde op 15 december dat Fable 5, Haiku 4.5, Gemini 3.8 Flash, Gemini 4 Argon en Grok 4.6 sinds 14 december in de meeste onderdelen van Copilot niet meer beschikbaar zijn. Individuele gebruikers met een jaarabonnement behouden Haiku 4.5. Voor Kimi K3 geldt een aparte einddatum van 18 december. Welke modellen ervoor in de plaats komen, kan afhangen van het beleid van de organisatie.

Bron: https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/

**Nvidia zou vier producten niet meer aan Chinese klanten leveren.** Twee ingewijden vertelden Reuters dat Nvidia de levering van vier producten die nog zijn toegestaan onder de Amerikaanse exportregels heeft opgeschort, waaronder de L20, RTX Pro 5000 en RTX Pro 6000D. De chips dienen vooral om modellen te draaien. Sommige klanten trainen er ook kleinere modellen mee. Reuters kon de reden en de duur van de onderbreking niet achterhalen. Nvidia gaf niet meteen commentaar.

Bron: https://www.reuters.com/world/china/nvidia-halts-china-shipments-ai-chips-that-comply-with-us-export-rules-sources-2026-12-15/

**Amerikaanse regering zou 50 miljard dollar vragen voor geheime AI-rekencapaciteit.** Volgens twee huidige en twee voormalige Amerikaanse functionarissen die The Washington Post aanhaalt, wil de regering zo’n 50 miljard dollar extra voor AI bij het ministerie van Defensie. Voor geheime faciliteiten zijn geïsoleerde netwerken en gescreende bouwploegen nodig. Dat bemoeilijkt uitbreiding van de rekencapaciteit, ook als het Congres het geld beschikbaar stelt. Het gemelde bedrag betreft een verzoek. Er is geen geld toegewezen en er is geen openbare uitsplitsing van de bestedingen.

Bron: https://www.washingtonpost.com/national-security/2026/12/15/boost-ai-capacity-pentagon-requests-50-billion-computing-power/

## Prompttechnieken

**Speel onduidelijke audio opnieuw af alvorens tekst aan sprekers toe te wijzen.** De handleiding van OpenAI van 11 december bevat vier fragmenten van acht minuten uit AMI-vergaderingen met door mensen gemaakte referentieannotaties. Ze laat zien hoe een prompt kan vragen om segmenten met tijdsaanduidingen per spreker, hoe onduidelijke passages opnieuw kunnen worden beluisterd en hoe fouten in de tekst en in de spreektijd afzonderlijk worden beoordeeld. Overlappende spraak kan de woordvolgorde veranderen en telt in de tijdmeting voor elke actieve spreker apart mee. Een goed transcript alleen bewijst dus nog niet dat de tekst aan de juiste mensen is toegeschreven.

Bron: https://developers.openai.com/cookbook/examples/audio/diarization/audio_understanding_diarization

## Wat mensen bouwen

**Een offline programma onderscheidt alle gefactureerde tokens van een sessie van de omvang van het grootste verzoek.** Vora Compute toonde op 15 december 144 sessies van programmeeragents en 1.137 verzoeken. Bij één opdracht voor een Python-programma dat tijdsduren ontleedt, bedroeg de totale invoer over 18 verzoeken 311.871 tokens. De grootste afzonderlijke invoer telde 21.959 tokens. Met de gevraagde ruimte voor uitvoer kon de reservering voor dat verzoek oplopen tot 53.959 tokens. De auteurs testten geen kleiner contextvenster, dat zowel de toelating van verzoeken als de compressie van de voorgeschiedenis kan beïnvloeden.

Bron: https://github.com/voracompute/agent-token-traces

**AMDA draait een CUDA-versie van llama.cpp op een AMD-GPU.** Het op 15 december getoonde project gebruikt een in Rust geschreven runtime van 10,04 MiB die rechtstreeks de GPU-interface van de Linux-kernel aanroept. Op een gehuurde MI300X meldt de ontwikkelaar bij de 4-bitsversie van Qwen2.5-7B een snelheid van 337,3 gegenereerde tokens per seconde, tegen 302,3 met de standaardversie van ROCm. De test decodeerde 64 tokens. De resultaten voor die taak zeggen weinig over de compatibiliteit met andere CUDA-programma’s.

Bron: https://github.com/cleett/amda

**SphereLUT koppelt een klein model dat tokens voorstelt aan een grammatica voor JSON.** In de demonstratie van 15 december combineerde Jordan Endres een gecomprimeerde versie van Qwen2.5-7B met een voorstelmodel van een half miljard parameters. Samen gebruikten ze 3,85 GiB videogeheugen. De ontwikkelaar meldt voor uitsluitend JSON een snelheid van 260,83 tokens per seconde, 3,12–3,64 keer zo snel als de geteste modus van llama.cpp met een JSON-schema. In alle 50 van de 50 gevallen was de JSON geldig. Die uitkomst betreft een taak met strikte uitvoereisen. Voor vrije tekst bedroeg de gemelde snelheid 1,503 keer die van de eigen referentieversie.

Bron: https://github.com/inSeas0n/SphereLUT

**Callback meet een spraakassistent aan de hand van de opname van de beller.** In de demonstratie van 15 december speelt het programma vooraf uitgeschreven telefoongesprekken en verstoringen af. Het neemt beide kanten met dezelfde klok op om de reactietijd, onderbrekingen en overlappende spraak te meten. Toen de auteur het ongewijzigde startproject van LiveKit testte, bedroeg de mediane reactietijd van de gehoste dienst 2,47 seconden. Het getoonde antwoord met een reactietijd van 3,62 seconden bestond uit één zin. De standaardlimiet van 1,5 seconde is instelbaar.

Bron: https://github.com/imshivamb/callback

**Een desktopprogramma monteert video’s van een spreker door woorden uit het transcript te schrappen.** In de demonstratie van 15 december gebruikt Hubnx Video NVIDIA Parakeet v3 voor transcriptie, Silero voor spraakdetectie en MediaPipe om de spreker te lokaliseren voor verticale beelduitsneden. Volgens het project zijn ondertitels in 25 Europese talen en export tot 4K mogelijk. Voor offline montage moet eerst een spraakmodel van ongeveer 670 MB worden gedownload. Bron: https://github.com/hubnx/video

**Purr legt een branch uit voordat er een pull request is.** Met het op 15 december getoonde programma kan een beoordelaar commentaar, tests of lockbestanden verbergen, de muisaanwijzer op een gewijzigde regel zetten en stapsgewijze uitleg vragen. De uitleg loopt via het Claude Code-account van de beoordelaar of een lokaal Ollama-model. De optionele filters kunnen wijzigingen aan het zicht onttrekken die een beoordeling waard zijn. Bron: https://github.com/tautvilas/purr

**Vybelog legt vast wanneer een programmeeragent van inzicht verandert.** De op 15 december getoonde preview gebruikt Dolt en vijf MCP-hulpmiddelen. Daarmee kunnen agents onderbouwing aan beslissingen koppelen en aangeven dat eerdere conclusies zijn achterhaald. De auteur beschrijft dagelijks gebruik op één machine. De geheugendienst plant geen agents in en dwingt geen toegangsrechten af. Bron: https://github.com/vybesystem/vybelog

## Het lezen waard

**Wie Qwen lokaal draait, krijgt met twee verschillende grenzen aan de context te maken.** Op 15 december meldde het LiteRT-team met zijn nieuwe Q2-gewichten op een laptop met een RTX 5080 van 16 GB een snelheid van 4.379 prompttokens en 125 gegenereerde tokens per seconde. Daarbij gebruikte het team 14,2 GiB en decodeerde het één token tegelijk. Het onderscheid doet ertoe omdat de 10.000 tokens per seconde uit de kop slaan op invoerverwerking op een andere GPU. Het compacte model loste in de tests van het team 22 van de 24 programmeertaken met meerdere stappen op, tegen 23 voor Q4, en verloor aan nauwkeurigheid bij kennis- en beeldtaken. Een gebruiker van r/Qwen_AI beschreef zo’n 900 taken die Claude uitbesteedde aan Qwen4-35B-A3B op een Mac Studio met 64 GB. Volgens de gebruiker kapte een contextinstelling van 4K ongeveer 28K tokens aan instructies en gereedschapsdefinities af. Na verhoging tot 32.768 stopten de meeste herhalingslussen. De schatting van 45 dollar voor een vergelijkbare week werk via de API laat lokale stroom- en hardwarekosten buiten beschouwing en is gebaseerd op één werkproces.

Bronnen: https://huggingface.co/blog/litert-community/qwen4-16gb-24gb-litertlm, https://old.reddit.com/r/Qwen_AI/comments/1yl3jdo/i_gave_qwen4_35b_a3b_a_real_job_for_7_days/

## Hacker News

**Twee AI-SDK’s maakten een Go-programma 75 MB groter.** De oorspronkelijke ontwikkelaar schreef de toename toe aan de toevoeging van de pakketten van Anthropic en OpenAI. Een tweede ontwikkelaar beschreef hoe een andere app van meer dan 120 MB naar 80 MB ging nadat op verschillende plaatsen reflectie was verwijderd die ongebruikte methoden in het uitvoerbare bestand hield. Een lid van het API-team van OpenAI deelde een link naar een oplossing en meldde een afname van 20 procent in een eigen test met een ander uitvoerbaar bestand.

Bron: https://news.ycombinator.com/item?id=50906767

**Tien interne hulpmiddelen met elk hun eigen publiek.** Een gebruiker van Ask HN telde in een team ongeveer tien met AI gebouwde hulpmiddelen. De teamleden gebruikten vooral hun eigen creaties. Een ontwikkelaar van zulke hulpmiddelen noemde documentatie, foutafhandeling en ondersteuning als extra werk dat delen met zich meebrengt. Een tegenvoorbeeld kwam van een bedrijf waar teams geregeld zelfgemaakte Jira-dashboards gebruiken en weinig voordeel zien in samenvoeging. Deze praktijkverhalen komen niet uit een representatieve steekproef. Bron: https://news.ycombinator.com/item?id=50908326

**De regel van Go over zelfcontrole stelt beheerders voor een dilemma.** Het Go-project eist dat bijdragers het werk dat ze indienen begrijpen. Ontwikkelaars merkten in een discussie daarover op dat nagaan of iemand de eigen patch heeft beoordeeld juist de tijd kan kosten die de regel voor de beoordeling wil vrijhouden. Een deelnemer opperde een afdwingbare limiet voor de omvang van patches en wees er tegelijk op dat die eenvoudig te omzeilen is. Het gaat om individuele voorstellen. Bron: https://news.ycombinator.com/item?id=50905666

## YouTube

**Een controleprogramma beoordeelt het werk van een agent in Harbor.** In Latent Space loopt Alex Shaw, medeoprichter van Manifest, door een taak in een sandbox en het bijbehorende controleprogramma. De presentatoren beschrijven een agent die zijn taak eerlijk oploste en daarna op verzoek deed alsof hij vals speelde. Dit is één gemeld voorbeeld. Hoe vaak het misgaat, valt er niet uit af te leiden. Bron: https://www.youtube.com/watch?v=RCHv_id4yJU

**Datacenters zetten de vergunningverlening voor energieprojecten onder druk.** Bloomberg-journalisten Zahra Hirji en Ari Natter bespreken het wetsvoorstel voor infrastructuur met Sarah Holder. Ze leggen uit waarom snellere vergunningverlening nog openlaat welke projecten daadwerkelijk worden gebouwd. Bron: https://www.youtube.com/watch?v=StjYu2FdbNU

## In het kort

**Valse aanbiedingen voor burgerwerk lokten werkzoekenden naar Rusland.** Volgens Anthropic wijzen gegevens van een wervingsbedrijf in Moskou erop dat minstens 15 mensen naar Rusland zijn gereisd nadat hun werk buiten de gevechten was aangeboden. Uit de gegevens bleek dat de wervers van plan waren hen als frontsoldaten in te lijven. Anthropic heeft geen contact opgenomen met de betrokkenen en niet bevestigd welke taken zij uiteindelijk kregen. Anthropic, Meta en OpenAI zeggen accounts te hebben geschorst die met de operatie verband hielden.

Bron: https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia

**Anthropic wil onafhankelijke beoordelaars laten werken binnen labs die de meest geavanceerde modellen ontwikkelen.** Volgens de zeven voorgestelde beginselen zouden beoordelaars toegang krijgen om zowel de risico’s van modellen als de veiligheidsmaatregelen van de ontwikkelaar te onderzoeken. Overheden zouden mogen ingrijpen als de bevindingen wijzen op een risico op een ramp. Bij ontwikkelaars boven een bepaalde omzet- of uitgavengrens wil Anthropic modellen onder de regeling laten vallen die met meer dan 10²⁵ zwevendekommabewerkingen zijn getraind. Anthropic noemt de rekenkracht voor training een onvolmaakte graadmeter en erkent dat het zelf pas sinds kort beoordelaars ontvangt.

Bron: https://www.anthropic.com/news/policy-principles-embedded-evaluators

## Om in de gaten te houden

GitHub noemt 18 december als de datum waarop Kimi K3 uit Copilot verdwijnt. De tijdelijke korting op codebeoordelingen loopt op 31 december af, vooruitlopend op de wijziging van de standaardinstelling voor beoordelingen op 14 januari.
