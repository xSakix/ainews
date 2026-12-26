+++
title = "Hoe een neuraal netwerk een beschadigd gewicht opspoort"
slug = "hoe-een-neuraal-netwerk-een-beschadigd-gewicht-opspoort"
description = "Astronomen van Berkeley trainden kleine netwerken om beschadigde getallen te reconstrueren uit omliggende waarden. Bij gesimuleerde fouten verdubbelden ze ruwweg de tijd voordat het geheugen ververst moest worden."
tags = ["research", "hardware"]
date = 2026-12-26T04:04:05+01:00
draft = false
+++

Een deeltje gaat door een geheugenchip heen. Een opgeslagen bit verandert, en de volgende keer dat een neuraal netwerk dat adres uitleest, krijgt het een ander getal terug. Het programma kan zijn berekening afmaken en een volkomen normaal ogende voorspelling geven. Aan boord van een ruimtevaartuig dat een nieuwe meting verricht, heeft niemand het juiste antwoord aangeleverd waarmee de uitkomst kan worden gecontroleerd.

Die opeenvolging is het foutscenario dat Peter Ma en Joshua Bloom van de afdeling astronomie van Berkeley beschrijven in hun verslag uit december over het trainen van netwerken voor gebruik in de ruimte. Ingenieurs beschermen geheugen al lang tegen straling. De twee astronomen vroegen zich af welke aanwijzingen er mogelijk in een beschadigd model zelf overblijven. Zouden de overige getallen in een rij gewichten een processor kunnen vertellen welke waarde hij moet wantrouwen, en hem vervolgens kunnen helpen een bruikbare vervanging te berekenen?

Die vraag is urgenter geworden nu bedrijven computers ontwerpen voor in een baan om de aarde. Ma en Bloom wijzen op de aankondiging van NVIDIA van een ruimtecomputerplatform samen met SpaceX. In hun eigen paper uit oktober testten ze veel kleinere systemen. Het meest informatieve resultaat daarvan is een tijdsinterval. Hoe lang kon een gekwantiseerd netwerk bij de gesimuleerde fouten van de auteurs voorspellingen blijven doen binnen een vastgesteld foutbudget voordat het geheugen aandacht nodig had?

## Een patroon aangeleerd voor de lancering

Een geheugencontroller en een getraind netwerk weten verschillende dingen over dezelfde getallen. Een controller met een gangbare foutcorrigerende code kan één omgeslagen bit in een beveiligd geheugenwoord corrigeren en er twee detecteren. Maar een deeltje kan een cluster van cellen verstoren. Het op elkaar stapelen van geheugenchips, zoals bij high-bandwidth memory, geeft een deeltje een baan door meer dan één laag. Standaardhardware op kleine satellieten heeft mogelijk helemaal geen foutcorrectie.

De methode uit Berkeley begint eerder, terwijl de getallen nog worden aangeleerd. Tijdens de training wordt een netwerk beloond voor het uitvoeren van zijn taak en bestraft voor gewichten en tussenliggende activaties die ver afwijken van een gekozen wiskundige deelruimte. Daardoor ontstaan tussen naburige elementen in een vector verbanden die ook na de uitrol beschikbaar blijven. De processor kan de basis die deze deelruimte definieert reproduceren zonder nog een intacte kopie van het netwerk op te slaan.

Een eenvoudige vergelijking is een kolom met meetwaarden die normaal gesproken een vloeiende curve volgt. Als één meting uitschiet terwijl de rest nog steeds de curve beschrijft, bevatten de omliggende waarden informatie over de ontbrekende waarde. De onderzoekers leggen tijdens de training juist daarom een verband op, zodat de processor een basis heeft om die afleiding te maken. Een vrij getraind netwerk zou met een heel goede reden een ongebruikelijke coördinaat kunnen gebruiken. Die aanpassen louter omdat hij er vreemd uitziet, zou een nieuwe fout introduceren.

## Waarom het herstel twee stappen vergt

In de eerste stap projecteert de processor de vector op de verwachte deelruimte en vergelijkt hij de reconstructie met wat hij heeft uitgelezen. Een grote afwijking die geconcentreerd is in enkele elementen is aanleiding voor nader onderzoek. Een gewone spreiding van kleine verschillen is reden om de rij met rust te laten. De vergelijking kan tijdens het maken van een voorspelling worden uitgevoerd en vereist geen latere waarneming van wat het antwoord had moeten zijn.

Het zou verleidelijk zijn om die eerste reconstructie als de herstelde rij te gebruiken. Maar die reconstructie is berekend uit alles in de rij, inclusief het beschadigde element. Projectie mengt de coördinaten. Eén foutief getal kan daardoor een klein deel van zijn fout overdragen op meerdere goede getallen. De eerste stap heeft het nuttige werk gedaan om een verdachte aan te wijzen, zonder al een betrouwbare vervanging te leveren.

In de tweede stap dragen de gemarkeerde elementen minder of helemaal niet bij aan de schatting. De overgebleven coördinaten leveren de informatie voor de reconstructie, en de processor vervangt alleen de verdachte waarden. Dat verschil is van belang, ook al worden beide bewerkingen omschreven als projecteren op dezelfde deelruimte. In het ene geval bepaalt een foute waarde mede haar eigen vervanging. In het andere geval komt de schatting voort uit de gegevens die de fout hebben overleefd.

## Wat twee keer zo lang betekent

Ma en Bloom testten zes regressiebenchmarks. Hun tolerantie werd uitgedrukt als de toename van de root mean squared error, een maat voor hoever numerieke voorspellingen afwijken van hun doelwaarden. Bij een toegestane toename van 5 procent groeide de mediane tijd tussen geheugenverversingen tot 2,04 keer het onbeschermde interval. Het bijbehorende cijfer voor de conventionele code die ze testten was 1,62. Toen de tolerantie werd verruimd tot 50 procent, waren de twee cijfers 1,96 en 1,07. Deze verhoudingen beschrijven een simulatie onder vastgestelde omstandigheden. Ze kunnen een beheerder niet vertellen hoeveel uur een bepaalde satelliet kan draaien.

In een afzonderlijke vergelijking bleef het getrainde checkpoint gelijk en werd het herstel in- en uitgeschakeld. Dat scheidt twee mogelijke verklaringen voor betere voorspellingen: het netwerk heeft misschien simpelweg geleerd om fouten te verdragen, of het reconstrueren van waarden draagt zelf nog iets extra’s bij. Het inschakelen van het herstel verlaagde de geïntegreerde maat van de auteurs voor extra fouten met ruwweg nog eens 23 procent. Het maakt uit welk getal hier wordt aangehaald. Dat percentage beschrijft opgebouwde extra fouten, terwijl de verhouding in de kop de tijd tot een gekozen drempelwaarde meet.

Een vluchtingenieur zou nog steeds moeten beslissen hoe vaak het geheugen ververst moet worden en of een gereconstrueerde waarde na gebruik moet worden teruggeschreven. De tests beslechten geen van beide vragen en laten open hoe de methode opschaalt naar grotere netwerken. Wat in het experiment in Berkeley veranderde, was het moment direct nadat het geheugen was uitgelezen. Voordat een beschadigd getal onderdeel werd van de volgende voorspelling, kreeg de rest van zijn rij inspraak.

## Referenties

- Ma, P., & Bloom, J. S. (2026). *Hardening Neural Networks for Space*. https://bair.berkeley.edu/blog/2026/12/22/hardening-intelligence/
- Ma, P. X., & Bloom, J. S. (2026). *A Radiation-Hardened, Fault-Aware Quantized Neural Network That Self-Heals*. https://arxiv.org/abs/2610.27621
- NVIDIA (2026). *NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX*. https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex
