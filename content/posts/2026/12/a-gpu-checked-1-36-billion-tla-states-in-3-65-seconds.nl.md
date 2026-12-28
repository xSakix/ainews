+++
title = "Een GPU controleerde 1,36 miljard TLA+-toestanden in 3,65 seconden"
slug = "gpu-controleerde-1-36-miljard-tla-toestanden-3-65-seconden"
description = "Praveen Perera compileerde TLA+-specificaties tot Rust-toestandsmachines van vaste grootte en draaide ze op een GPU. Zijn open-sourcechecker Warpspec kwam overeen met de resultaten van TLC en bracht één zoekopdracht terug van 4 uur en 40 minuten naar 3,65 seconden."
tags = ["tools", "projects", "hardware"]
date = 2026-12-03T03:58:32+01:00
draft = false
+++

Praveen Perera zocht een taak buiten de AI waarmee een desktop-GPU zijn plek kon rechtvaardigen. Modelchecking voor TLA+ leek daarvoor geschikt. Een gedistribueerd protocol kan miljoenen of miljarden bereikbare toestanden opleveren, en veel van die toestanden kunnen parallel worden onderzocht.

Hij bouwde Warpspec om dat idee te testen. In zijn grootste vergelijking leverde een model van het Paxos-commitprotocol 1.357.590.081 unieke toestanden op. TLC, de standaard modelchecker voor TLA+, rondde dit met 24 workers af in 4 uur en 40 minuten. Warpspec voltooide dezelfde zoekopdracht in 3,65 seconden op een RTX 5090.

## De checker begint vóór de GPU

TLA+ is een wiskundige taal voor het beschrijven van programma's en systemen, met name gelijktijdige en gedistribueerde systemen. Leslie Lamport ontwierp de taal om fundamentele ontwerpfouten aan het licht te brengen voordat ze dure code worden. De belangrijkste modelchecker, TLC, verkent de toestanden die een specificatie kan bereiken en stopt zodra hij een geschonden invariant, een deadlock of het einde van de toestandsgraaf vindt.

Die algemeenheid heeft een prijs. TLC interpreteert willekeurige verzamelingen, records, functies en reeksen. In Perera's profiel van het EWD998-model voor terminatiedetectie ging 76 procent van TLC's tijd naar het berekenen van opvolgertoestanden en 22 procent naar het hashen en controleren van de verzameling al geziene toestanden. De wachtrij zelf nam minder dan één procent in beslag.

Warpspec haalt werk uit die lus weg. Een compiler leest de TLA+-specificatie en de bijbehorende configuratie, vult constanten in, leidt vaste typen af en genereert een Rust-toestandsmachine. Eindige verzamelingen worden bitsets. Strings en modelwaarden worden enumeraties. Records en functies met vaste sleutels worden opgesplitst in velden. Begrensde reeksen worden een lengte en een vast aantal plaatsen.

Voor PaxosCommit met twee resource managers passen de mogelijke berichten in een 144-bits verzameling. De volledige toestand neemt drie 64-bits woorden in beslag, oftewel 24 bytes. De gegenereerde CPU- en GPU-programma's hoeven niet langer per toestand dynamische waardenbomen te alloceren en te doorlopen. Ze verplaatsen compacte arrays van gehele getallen.

Die transformatie verklaart een groot deel van het resultaat. In een single-threaded PaxosCommit-test met twee resource managers deden twee Rust-tools die dynamische waardenrepresentaties behielden er ongeveer 26 seconden over. De gegenereerde CPU-code van Warpspec deed er ruwweg een halve seconde over.

## Eén toestandsmachine draait op twee plekken

Warpspec stuurt dezelfde gegenereerde transitielogica naar zowel zijn CPU- als zijn GPU-driver. De GPU verkent de graaf per breedte-eerstniveau. Threads halen toestanden uit een frontier, genereren opvolgers en voegen vingerafdrukken via 64-bits atomaire operaties toe aan een globale hashtabel. Nieuwe toestanden vormen de volgende frontier.

Die opzet past bij een GPU omdat het werk zich herhaalt over een grote verzameling onafhankelijke toestanden. Het brengt ook harde grenzen met zich mee. De tabel met bezochte toestanden en de breedste frontier moeten in het GPU-geheugen passen. Warpspec schrijft niet over naar schijf. Als een niveau breder is dan de frontierbuffer, stopt de uitvoering en vraagt het programma om een grotere buffer.

Perera rapporteert drie vergelijkingen waarin zowel TLC als Warpspec de zoektocht voltooide. EWD998 met vier knooppunten daalde van 401,5 seconden in TLC naar 0,121 seconden op de GPU, een versnelling met een factor 3.318. LamportMutex daalde van 1.824 seconden naar 0,473 seconden, oftewel 3.856 keer sneller. PaxosCommit leverde de grootste verhouding op, een factor 4.600.

De CPU-versie veranderde de schaal van het probleem eveneens. Op 24 threads had die 5,93 seconden nodig voor EWD998, 16,55 seconden voor LamportMutex en 74,9 seconden voor PaxosCommit. Die resultaten maken twee winstpunten zichtbaar: vaste toestandsrepresentaties maken gewone processorkernen veel sneller, en de GPU voegt daar nog een grote parallelle stap aan toe.

## Snelheid moest overeenkomen met de referentie

Een snelle checker die toestanden overslaat, is waardeloos. Perera gebruikte daarom de tellingen van TLC als toetssteen. Bij elke vergelijking die beide tools voltooiden, kwamen het aantal unieke toestanden, het aantal gegenereerde toestanden en de zoekdiepte van Warpspec overeen met TLC.

Vervolgens draaide hij de compiler op de openbare tlaplus/Examples-verzameling. Warpspec compileerde 152 van de 191 configuraties voor uitputtend zoeken en wees de overige 39 af. Op de CPU kwamen er 134 exact overeen met de tellingen en zoekdiepte van TLC. Veertien bereikten dezelfde geschonden invariant of actie-eigenschap. Eén stopte met een expliciete coderings-overflow in plaats van een waarde stilzwijgend te laten omlopen. Drie misten een CPU-referentie, en geen enkele gaf een onjuiste telling of uitkomst terug.

Alle 16 tegenvoorbeeldsporen kwamen overeen met TLC. Perera controleerde daarnaast 104 voorbeelden en de benchmarksuite op een Nvidia L40S, een tweede GPU-architectuur. Het project bewaart de volledige tellingen en verificatienotities in zijn repository.

Weigeren is hier van belang. De compiler vereist dat elke variabele een vast type krijgt uit een invariant of uit zijn beginwaarden. Niet-ondersteunde constructies falen tijdens de generatie. Volle hashtabellen en gehele getallen buiten bereik stoppen de uitvoering. De tool doet niet alsof elke TLA+-specificatie in zijn engere machinemodel past.

## Veiligheid is het zuiverste GPU-doel

De GPU-modus controleert momenteel veiligheidseigenschappen: voorwaarden die stellen dat een ongewenste toestand nooit mag optreden. Liveness-, eerlijkheids- of actie-eigenschappen worden niet op de GPU gecontroleerd. Die draaien op de CPU en houden de toestandsgraaf in het werkgeheugen. Sommige temporele formules, symmetriecombinaties en op views gebaseerde controles worden geweigerd.

Warpspec is ook afhankelijk van expliciete opsomming. Het is op zijn sterkst wanneer de specificatie een eindige toestandsruimte heeft die compact kan worden verpakt en in het geheugen past. Een model met een enorme of onbegrensde toestandsruimte vereist nog steeds abstractie, symmetriereductie, een bewijs of een andere controlemethode. Een versnelling neemt de combinatorische groei die het probleem veroorzaakte niet weg.

De software bevindt zich in een vroege alfafase. De commandoregel, de gegenereerde code en de ondersteunde deelverzameling van TLA+ zijn nog in beweging. Voor GPU-gebruik zijn een Nvidia-kaart, een recente CUDA-driver en een aparte Rust CUDA-toolchain nodig. De eerste uitvoering compileert kernels naar PTX en kan minuten duren, al hergebruiken latere uitvoeringen gecachete builds.

Die beperkingen trekken een bruikbare grens. Ontwikkelaars kunnen TLC gebruiken voor de taal en workflows die het al ondersteunt, en vervolgens Warpspec proberen wanneer een veiligheidscontrole groot, regelmatig en begrensd genoeg is voor de GPU. De repository onder de Apache-licentie bevat een commandoregeltool, een npm-pakket en een skill voor programmeeragents.

## Een desktopkaart overschrijdt een andere drempel

De meest veelzeggende benchmark is niet alleen de versnelling met een factor 4.600. Warpspec controleerde twee modellen die Perera helemaal niet door TLC of de CPU-checker liet lopen. Het ene bevatte 594.616.815 toestanden en was klaar in 3,93 seconden. Het andere bevatte 2.127.805.446 toestanden en was klaar in 3,91 seconden.

Die tweede graaf had meer toestanden dan veel machines als gewone objecten kunnen opslaan. Op de GPU werd het een tabel van compacte vingerafdrukken en records van vaste breedte. De kaart was klaar voordat een mens het getal had kunnen uitlezen.

## Referenties

- Lamport, L. (2025). *My TLA+ Home Page*. https://lamport.azurewebsites.net/tla/tla.html
- Perera, P. (2026). *TLA+ Model Checking 4,600× Faster on a GPU: PaxosCommit in 3.65 Seconds*. https://praveenperera.com/blog/tla-model-checking-4600x-faster-on-a-gpu/
- Perera, P. (2026). *Warpspec: Early Alpha GPU and Multi-Core CPU Explicit-State Model Checker for TLA+*. https://github.com/praveenperera/warpspec
