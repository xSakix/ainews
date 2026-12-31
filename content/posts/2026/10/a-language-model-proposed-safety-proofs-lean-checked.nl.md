+++
title = "Een taalmodel stelde veiligheidsbewijzen voor; Lean controleerde ze"
slug = "taalmodel-stelde-veiligheidsbewijzen-voor-lean"
description = "LLM2Cert gebruikt een taalmodel om stabiliteits- en veiligheidscertificaten voor te stellen en laat SMT-solvers en Lean vervolgens elke bewijsverplichting verifiëren. Het systeem accepteerde 81 van de 105 benchmarksystemen zonder de gestelde voorwaarden te versoepelen."
tags = ["research", "agents", "safety"]
date = 2026-10-27T04:12:19+01:00
draft = false
+++

Stel: een ingenieur kijkt toe hoe een klein autonoom vliegtuig na een windvlaag terugkeert naar een horizontale vlucht. Het vliegtuig, de controlekamer en de ingenieur zijn verzonnen voor dit artikel. De vraag op het scherm van de ingenieur is wel echt: kan een wiskundige functie bewijzen dat de regelaar het systeem stabiel houdt, ook in toestanden die geen enkele eindige simulatie toevallig heeft getest?

## Een voorstel is geen garantie

Zhipeng Cao, Peiyang Song en zeven collega's bouwden LLM2Cert om twee taken te scheiden die vaak door elkaar lopen wanneer taalmodellen worden ingezet voor formeel werk. Een model zoekt naar een bruikbaar wiskundig certificaat. Formele hulpmiddelen beslissen of het certificaat aan elke vereiste voorwaarde voldoet.

Hun preprint past de methode toe op dynamische systemen in continue en discrete tijd. Zulke systemen beschrijven hoe een toestand verandert, zoals de beweging van een robot, voertuig of lucht- en ruimtevaartplatform. Een Lyapunov-functie kan stabiliteit certificeren door aan te tonen dat een grootheid langs de banen van het systeem afneemt. Een barrièrefunctie kan veiligheid certificeren door begintoestanden te scheiden van onveilige toestanden en aan te tonen dat het systeem de grens niet kan overschrijden.

Het vinden van zo'n functie is moeilijk. Ook het controleren ervan kan moeilijk zijn wanneer het systeem niet-lineair is of veel dimensies heeft. Numerieke methoden kunnen last hebben van drijvendekommaproblemen. SMT-solvers kunnen sommige formules exact bewijzen. Niet-lineaire transcendente uitdrukkingen kunnen echter leiden tot time-outs of delta-vervulbare resultaten die de oorspronkelijke bewering niet vaststellen. Onderzoekers maken de taak vaak eenvoudiger door een gebied rond de oorsprong uit te sluiten, moeilijke termen te vervangen door benaderingen of benchmarks te kiezen die bij de beschikbare solver passen.

LLM2Cert houdt het oorspronkelijke doel vast. Het taalmodel mag zijn kandidaat aanpassen, maar mag de stelling waaraan de kandidaat moet voldoen niet afzwakken.

## De controleur stuurt de lus

Het proces begint met een getypeerde beschrijving van het systeem, het domein, een eventuele onveilige verzameling en de verificatietaak. Een voorstelagent genereert een symbolisch certificaat. Voor een geregeld systeem genereert die ook een terugkoppelingsbeleid. Software ontleedt de uitvoer in een expressieboom en leidt uit de vaste stelling een lijst met bewijsverplichtingen af.

Een snelle eerste controle test de kandidaat op steekproefsgewijs gekozen toestanden. Een mislukking levert een tegenvoorbeeld op dat teruggaat naar de voorstelagent. Slagen voor deze test bewijst niets, omdat steekproeven een continue toestandsruimte niet kunnen afdekken. Elke verplichting gaat alsnog naar een formele verificateur.

Een router stuurt geschikte verplichtingen naar SMT-solvers, die 30 seconden per poging krijgen. Een onvervulbare zoekopdracht naar een tegenvoorbeeld verifieert een verplichting. Een vervulbare opdracht weerlegt de kandidaat en geeft een tegenvoorbeeld terug. Een time-out of een delta-vervulbaar resultaat blijft onopgelost en gaat door naar Lean.

Lean verandert de aard van de acceptatietest. Het systeem genereert de formulering van de stelling op basis van de vastgelegde kandidaat. Het staat het model alleen toe om de inhoud van het bewijs te schrijven. Lean controleert elke poging in een vastgezette omgeving, en een audit wijst plaatshouders zoals `sorry` en elk axioma buiten de standaardset van Lean af. Als de compilatie mislukt, ontvangt het model het fouttype, de locatie en het resterende bewijsdoel. Het krijgt ook overeenkomstige declaraties wanneer een identifier onbekend is. Het model kan proberen het bewijs te herstellen, maar kan de bewering niet herschrijven.

De lus accepteert een kandidaat pas wanneer elke verplichting ofwel een oordeel van onvervulbaarheid van een SMT-solver heeft, ofwel een bewijs dat de kernel van Lean heeft gecontroleerd. Wanneer een kandidaat wordt weerlegd of onopgelost blijft, stuurt het systeem het bewijsmateriaal terug naar de voorstelagent. De agent mag het dan opnieuw proberen. Het experiment stond maximaal vijf kandidaatronden en zes Lean-herstelronden per verplichting toe, met een totale limiet van 2.400 seconden per systeem.

## De benchmark is ontworpen rond moeilijkere systemen

De onderzoekers bouwden ook DynaCertBench, omdat bestaande testverzamelingen de beperkingen van bestaande solvers weerspiegelden. Ze begonnen met 233 opgaven uit 15 papers en BarrierBench. Na het verwijderen van duplicaten en structureel herhaalde systemen bleven er 80 unieke systemen uit de literatuur over.

Slechts zeven van de 29 nominaal hoogdimensionale opgaven doorstonden die selectie. Het team voegde daarom uitgebreide versies en nieuw opgestelde uitdagingen toe. De definitieve benchmark bevat 105 instanties op het gebied van stabiliteit, aantrekkingsgebieden, voorwaarts invariante verzamelingen en veiligheid. Vijfentwintig instanties hebben minstens vijf toestandsdimensies, tegenover zeven in de kern uit de literatuur.

Deze opzet is van belang bij het lezen van de resultaten. Sommige referentietools ondersteunen slechts delen van de benchmark. Hun gebruikelijke voorwaarden kunnen bovendien benaderingen bevatten die de nieuwe benchmark verwijdert. De auteurs rapporteren de resultaten daarom onder de oorspronkelijke, niet-versoepelde doelen en splitsen ze uit naar de categorieën literatuur, uitgebreid en nieuw.

## Formele feedback veranderde het resultaat

Het volledige LLM2Cert-systeem verifieerde 81 van de 105 instanties, oftewel 77,1 procent. Een eenmalig voorstel verifieerde er 63. De winst door de feedbacklus bedroeg 17,1 procentpunt. Een versie met alleen SMT verifieerde 57 systemen, en een versie met alleen Lean verifieerde er 60. De combinatie haalde 66 van de 80 systemen uit de literatuur, zeven van de 11 uitgebreide systemen en acht van de 14 nieuwe systemen.

De twee verificateurs deden verschillend werk. Toen de onderzoekers de 81 certificaten uit de geslaagde volledige run vastzetten en alleen de verificatiestrategie wijzigden, verifieerde het hybride systeem 22 certificaten die een volledige SMT-strategie onopgelost liet. SMT was sneller bij veel geschikte verplichtingen. Lean kon exacte bewijzen afronden voor sommige beweringen waar de solvers binnen hun limieten niet uit kwamen.

Ook de vorm van de feedback maakte verschil. Een algemene instructie om het opnieuw te proberen herstelde één van de 26 mislukte bewijsverplichtingen en rondde geen enkel volledig systeem af. Ruwe compilerdiagnostiek herstelde 17 verplichtingen. Gestructureerde feedback herstelde er 21 en rondde 15 van de 19 getroffen systemen af, terwijl de gemiddelde hersteltijd daalde tot 407,42 seconden per verplichting.

Deze resultaten komen uit een preprint, en de benchmark is samengesteld in plaats van representatief voor elk regelprobleem. Het huidige raamwerk richt zich op deterministische systemen, verifieert voorgeschreven domeinen in plaats van de omvang ervan te optimaliseren en dekt nog niet het bredere scala aan stochastische, hybride en onzekere dynamiek dat echte techniek kan vereisen. Het geaccepteerde certificaat is geldig onder de exacte aannames die in de stelling zijn gecodeerd; het toont niet aan dat de systeembeschrijving elke fysieke faalwijze omvat.

## Het model zoekt; de kernel beslist

De methode bouwt voort op een bekend patroon waarin een lerend systeem een kandidaat voorstelt en een verificateur die controleert. Eerdere systemen waren onder meer de methode op basis van SMT van Daniele Ahmed, Andrea Peruffo en Alessandro Abate, en FOSSIL 2.0 van Alec Edwards, Peruffo en Abate. Deze systemen wisselden het genereren van kandidaten af met formele tegenvoorbeelden. LLM2Cert gebruikt een taalmodel om de zoektocht naar symbolische uitdrukkingen en bewijsscripts te verbreden. Vervolgens gebruikt het de foutmeldingen van de verificateur als nieuwe invoer.

Lean draagt bij met een kleinere vertrouwde kern. Leonardo de Moura en Sebastian Ullrich ontwierpen Lean 4 als zowel een stellingbewijzer als een programmeertaal. In dit experiment controleert de kernel ervan de expliciete bewijsterm. De vloeiendheid van het taalmodel wordt geen bewijs louter omdat de gegenereerde tekst er wiskundig uitziet.

Terug naar de denkbeeldige controlekamer. De ingenieur accepteert geen groene status omdat het model zegt dat het een bewijs heeft gevonden. De status verandert pas nadat elke vastgelegde verplichting bewijs heeft dat de formele hulpmiddelen accepteren. Het vliegtuig blijft fictief. De taakverdeling is concreet: het ene systeem zoekt, het andere laat zich niet overtuigen.

## Referenties

- Ahmed, D., Peruffo, A., & Abate, A. (2020). *Automated and Sound Synthesis of Lyapunov Functions with SMT Solvers*. https://arxiv.org/abs/2007.10865
- Cao, Z., Song, P., Vertovec, N., Cui, W., Yang, Z., Liu, M., Lin, L., Xue, B., & Abate, A. (2026). *LLM2Cert: LLM Synthesis of Certificates with SMT/Lean Verification*. https://arxiv.org/abs/2610.30524
- de Moura, L., & Ullrich, S. (2021). *The Lean 4 Theorem Prover and Programming Language*. https://doi.org/10.1007/978-3-030-79876-5_37
- Edwards, A., Peruffo, A., & Abate, A. (2024). *FOSSIL 2.0: Formal Certificate Synthesis for the Verification and Control of Dynamical Models*. https://arxiv.org/abs/2311.09793
- FormalCert-AI. (2026). *LLM2Cert code and experiment artifacts*. https://github.com/FormalCert-AI/llm2cert
