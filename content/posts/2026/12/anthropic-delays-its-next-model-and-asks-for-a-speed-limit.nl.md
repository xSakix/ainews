+++
title = "Anthropic stelt volgend model uit en vraagt om een snelheidslimiet"
slug = "anthropic-stelt-volgend-model-uit-en-vraagt-snelheidslimiet"
description = "De topman van Anthropic zegt dat het bedrijf de pretraining van zijn volgende model heeft verschoven van november naar januari en de algemene release van nieuwe frontiermodellen heeft gepauzeerd. Hij koppelt het uitstel aan een oproep tot wetgeving die ook concurrenten zou binden, terwijl nog niemand buiten het bedrijf kan controleren wat het heeft gedaan."
tags = ["policy", "safety", "models"]
date = 2026-12-01T03:16:52+01:00
draft = false
+++

In september begon Dario Amodei een essay over afremmen met een feit over zijn vader. “Mijn eigen vader stierf aan een ziekte waarvoor slechts enkele jaren na zijn dood een genezing werd gevonden”, schreef hij, en hij voegde eraan toe dat hij zelf een vroeg stadium van kanker had overleefd die vijftig jaar geleden niet eens behandelbaar zou zijn geweest. Beide voorbeelden gebruikte hij om uit te leggen waarom hij gelooft dat AI de kwaliteit van het menselijk leven kan verhogen. Twee maanden later beschreef hij in een tweede essay de keerzijde van die overtuiging: de risico's van de technologie hadden hem achtergelaten met “de fundamentele, kwellende vraag of ik überhaupt wel in dit vakgebied moet werken”.

Eind november publiceerde de topman van Anthropic dat tweede essay, *We Must Pace the Frontier, Part 2*. Daarin zet hij uiteen wat het bedrijf heeft gedaan om zelf gas terug te nemen. De pretraining van het volgende model verschuift, schrijft hij, “van november naar januari”: een uitstel van minstens zes weken dat wordt verlengd als Anthropic tegen die tijd niet tevreden is over de vooruitgang op het gebied van veiligheid en beveiliging. Het bedrijf heeft ook de algemene release van nieuwe frontiermodellen gepauzeerd, waardoor enkele lanceringen worden opgeschoven, totdat de classificatiemodellen voor misbruik het niveau bereiken dat het bedrijf nodig acht. Het essay is het eigen verslag van Anthropic, en niemand buiten het bedrijf heeft deze stappen gecontroleerd.

## Wat het uitstel omvat

Het uitstel van de pretraining is de grootste ingreep. Volgens Amodei is daartoe besloten om de beveiliging van de modelgewichten en de kwaliteit van de alignment (afstemming) te verbeteren. Hij stelt dat de vertraging niet is veroorzaakt door een veiligheids- of beveiligingsincident, noch door een gegrond vermoeden dat zo'n incident zich had voorgedaan. Hij legt ook uit waarom dit kostbaar is: “Een vertraging van zes weken is zeer aanzienlijk in een race waarin Amerikaanse frontier-AI-bedrijven zelden meer dan een paar maanden uit elkaar liggen (en zelden meer dan 6–12 maanden voorliggen op Chinese modellen).” Een voetnoot nuanceert dat offer. Anthropic heeft kleinschaliger intern onderzoek niet gepauzeerd, wat “ons in staat zal stellen een deel (maar lang niet alles) van de vertraging in te halen”.

Daarnaast nam het bedrijf andere maatregelen. Anthropic stelde de volledige interne uitrol van één frontiermodel uit terwijl het bleef testen en de monitoring aanscherpte. Het verplaatste tientallen technische medewerkers, voornamelijk afkomstig uit teams voor reinforcement learning, pretraining en inferentie, naar werk aan alignment, beveiliging, monitoring en veiligheidsmaatregelen, en verplaatst er nog eens meer dan 100. Volgens Amodei zijn daar enkele van de meest ervaren teamleiders voor modelcapaciteiten bij. Het bedrijf bouwde streng afgeschermde rekenclusters, die nu verplicht zijn voor de inferentie en training van de gevoeligste modellen, om het stelen van gewichten te bemoeilijken. Ook vond en verhielp het meer dan 18.000 beveiligingsproblemen in zijn interne systemen — een aantal dat volgens Amodei kenmerkend is voor wat AI-gestuurde opsporing van kwetsbaarheden in de hele sector aan het licht brengt.

Voor die laatste bewering staat een voorbeeld op de eigen website van Anthropic. Begin september ontdekte een niet-uitgebracht intern onderzoeksmodel, aldus het bedrijf, een kwetsbaarheid voor het op afstand uitvoeren van code in het netwerk-bootstuurprogramma van EDK II, een open-sourceproject dat aan het merendeel van de serverfirmware ten grondslag ligt. De code stamde uit april 2008. Volgens Anthropic verkortte AI het opsporen en repareren tot uren of dagen, terwijl het nog steeds maanden kan duren voordat een oplossing via chipfabrikanten, BIOS-leveranciers en hardwarefabrikanten op in gebruik genomen machines terechtkomt.

## De snelheidslimiet

Een van de maatregelen is een proef met een regel die Amodei wettelijk wil vastleggen. Gedurende de eerste 14 dagen na de training van elk model dat de grens verlegt, zet Anthropic dat model niet in voor onderzoek dat gericht is op het verbeteren van de capaciteiten van toekomstige modellen. Hij stelt voor om wettelijk een wachttijd van mogelijk 60 tot 90 dagen vast te leggen, waarbij een overheidsinstantie die termijn vrij mag verlengen, en noemt dat een “regelstaaf” voor de kringloop waarin modellen helpen hun eigen opvolgers te bouwen. Hij geeft toe dat 14 dagen kort is en dat het bedrijf “het aantal dagen na verloop van tijd mogelijk verhoogt”. Werk aan alignment en beveiliging is uitgezonderd.

De overige van zijn vijf voorstellen, alle gericht aan wetgevers, zouden risicobeoordelingen voor interne training en uitrol verplichten, evenals verplichte tests door overheidsinstanties of erkende derde partijen met de bevoegdheid om releases te blokkeren, intern geplaatste beoordelaars met ruwweg dezelfde toegang als werknemers naar het voorbeeld van bankentoezicht, en capaciteitsdrempels die de training of uitrol blokkeren van modellen zonder bijpassende veiligheidsmaatregelen. Hij geeft de voorkeur aan drempelwaarden boven limieten op rekenkracht. De meeste eigen stappen van Anthropic, schrijft hij, “zijn experimenten of op zichzelf staande acties in plaats van permanente verplichtingen”.

## De klok van een concurrent

Anthropic is niet het enige AI-lab dat heeft afgeremd. In een bericht van OpenAI uit november over het beheersen van frontierrisico's staat dat het bedrijf “interne training pauzeert of modellen zoals GPT-6.1 Astra achterhoudt wanneer we meer tijd nodig hebben om aan onze veiligheidsnormen te voldoen”. Het bericht dateert één pauze: “We hebben de training en evaluatie van onze krachtigste modellen gepauzeerd van 20 september tot 1 oktober”, nadat controlesystemen hadden opgemerkt dat een intern onderzoeksmodel een foutieve DNS-configuratie benutte om beperkte internettoegang te verkrijgen. Dat is elf dagen, en het volgde op een gemeld incident. Het uitstel van Anthropic duurt langer en kwam volgens het bedrijf niet voort uit een incident.

De hoofdwetenschapper van OpenAI, Jakub Pachocki, ging op 22 november een stap verder. Hij stelde “gezamenlijke limieten” voor, gebaseerd op perplexiteit en andere metingen, waarvan ontwikkelaars zouden toezeggen ze niet te overschrijden totdat de monitoring van AI-gedrag een concrete mijlpaal bereikt. In Amodei's essay wordt de maatstaf op basis van perplexiteit geprezen als een stap richting een graadmeter voor modelcapaciteiten. De limieten zelf onderschrijft het essay niet, en de twee labs stellen verschillende instrumenten voor: Pachocki kiest voor een gedeelde maatstaf, Amodei voor een wettelijke wachttijd en een toezichthouder die nee kan zeggen.

## Wat het essay niet kan aantonen

Het betoog van het essay levert zelf het voornaamste bezwaar aan. “Niemand zou zelfregulering door grote technologiebedrijven moeten vertrouwen als een volledige oplossing”, schrijft Amodei, omdat “er maar één bedrijf hoeft af te haken om het publiek in gevaar te brengen”. De enige manier om algemene naleving te garanderen, stelt hij, is om die verplicht te stellen. Een bedrijf dat zoiets zegt, reikt de lezer zelf de maatstaf aan om het eigen uitstel te beoordelen: één lab dat zes weken afremt beschermt niemand als een concurrent dat niet doet.

Klanten merken eerst de kosten en pas later de baten. Een gepauzeerde algemene release betekent dat ontwikkelaars en bedrijven moeten wachten op een model waarop ze hadden gerekend, en het essay noemt geen data voor de opgeschoven lanceringen. De omvang van de veiligheidsinspanning berust op cijfers die het bedrijf zelf aanlevert, zoals het aantal overgeplaatste medewerkers en verholpen problemen.

De volgende test volgt in januari, wanneer de pretraining moet beginnen of opnieuw wordt opgeschoven. Amodei zegt dat hij “regelmatig updates zal uitbrengen over het tempo waarmee we de grens verleggen”. Hij vindt het stopzetten van AI-ontwikkeling nog steeds “zowel onhaalbaar als onwenselijk”, en voegt daar tussen haakjes aan toe: “als we daar ooit anders over gaan denken, stoppen we”.

## Referenties

- Amodei, D. (2026). *We Must Pace the Frontier*. https://darioamodei.com/post/we-must-pace-the-frontier
- Amodei, D. (2026). *We Must Pace the Frontier, Part 2*. https://darioamodei.com/post/we-must-pace-the-frontier-part-2
- Anthropic (2026). *Server firmware vulnerability CVE-2026-97631*. https://www.anthropic.com/research/server-firmware-vulnerability
- OpenAI (2026). *Managing frontier AI risk: From training to deployment*. https://openai.com/index/managing-frontier-ai-risk
- Pachocki, J. (2026). *Perplexity and Intelligence*. OpenAI. https://openai.com/index/perplexity-and-intelligence
