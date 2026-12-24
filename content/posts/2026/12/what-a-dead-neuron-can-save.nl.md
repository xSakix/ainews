+++
title = "Wat een dood neuron kan besparen"
slug = "wat-een-dood-neuron-kan-besparen"
description = "Aktor Lab telde inactieve neuronen in een modelcheckpoint van 240,53 GiB. Hoeveel ruimte een gebruiker kan terugwinnen, hangt af van één lastige vraag: moet elke expert even breed zijn?"
tags = ["hardware", "tools"]
date = 2026-12-23T04:07:18+01:00
draft = false
+++

Laag 16 viel op in de audit. In dat deel van de NemoChonk-Flash-preview van Mistral stelde Aktor Lab vast dat 75,46 procent van de expertneuronen exact inactief was. Over alle 36 onderzochte lagen was dat cijfer 17,48 procent. Wie wil bepalen of het model op een machine past, heeft nu twee heel verschillende percentages en mist nog steeds het getal dat telt: hoeveel bytes de software op die machine kan weglaten.

Lasse en Niklas Lenz publiceerden de audit met weight-xray, een Python-tool die een publiek model kan inspecteren zonder eerst honderden gigabytes op schijf op te slaan. Een checkpoint is de verzameling numerieke gewichten die een programma laadt om een getraind model te draaien. Grote checkpoints zijn verdeeld over meerdere bestanden. De header vertelt de scanner waar een tensor begint, welke vorm deze heeft en wat voor getallen erin staan. Bij een server die verzoeken voor bytebereiken accepteert, kan de scanner dat deel van het bestand opvragen.

## Welke nullen tellen mee?

Eén nul in een kolom bespaart meestal niets. Neem een kolom met gewichten die de uitvoer van één tussenliggend neuron doorgeeft aan de volgende berekening. Als elk element in de kolom nul is, levert elke mogelijke waarde van dat neuron verderop dezelfde bijdrage: nul. Door die bijdrage te verwijderen, kan de berekening behouden blijven. Als er ook maar één element overblijft, gaat hetzelfde argument niet langer op. Een bestand kan heel veel nullen bevatten, verspreid over zijn kolommen, zonder dat er op deze manier ook maar één volledige kolom kan worden verwijderd.

Zelfs in het woord nul schuilt een valkuil. Sommige formaten maken in de opgeslagen bits onderscheid tussen een positieve nul en een negatieve nul. Beide leveren een bijdrage van nul op wanneer ze worden vermenigvuldigd met een gewone, eindige activatie. Een scanner die alleen zoekt naar een bitpatroon met louter nullen, mist de negatieve exemplaren. Voor formaten die beide tekens toestaan, houdt weight-xray rekening met die codering voordat het bepaalt of een kolom leeg is. Het markeert ook schattingen die uit steekproeven zijn verkregen. Een steekproef kan een audit betaalbaar maken, maar verandert het deel dat nooit is gelezen niet in een waarneming.

De auteurs geven een controlevoorbeeld dat het verschil concreet maakt. Hun audit van een DeepSeek-checkpoint telde 11,66 procent gewone vierbitswaarden die nul waren en nul dode neuronen onder de 368.640 onderzochte exemplaren. In de kleinere NemoChonk-Nano-preview wees de snelle steekproef intussen op ongeveer 3,39 procent dode neuronen. De volledige telling over 28 lagen kwam uit op 1,90 procent. Een ontwikkelaar die de bestandsgrootte met het eerste percentage zou vermenigvuldigen, zou al van de verkeerde schatting uitgaan, nog voordat de bestandsindeling wordt meegenomen.

## De breedste expert bepaalt de omvang

Stel dat twee experts elk met acht kolommen beginnen. De ene kan vier kolommen missen en de andere slechts één. Als ze afzonderlijk worden ingepakt, blijven er vier kolommen over bij de eerste en zeven bij de tweede, elf in totaal. Een lader die voor beide dezelfde breedte verwacht, heeft twee keer ruimte voor zeven kolommen nodig. Zo kunnen twee van de zestien kolommen worden teruggewonnen, ook al bedroeg het aantal afzonderlijk verwijderbare kolommen vijf. Dat rekenwerk verklaart waarom het getal in het rapport van de scanner kan kloppen en toch kan overschatten wat een bestaande installatie kan besparen.

In echte implementaties worden breedtes bovendien naar boven afgerond op een veelvoud waar hun kernels efficiënt mee kunnen werken. Voor de Flash-preview schatten de auteurs de besparing op 35,10 GiB als elke expert afzonderlijk kan krimpen en breedtes niet hoeven te worden afgerond. De eis van veelvouden van 128 verlaagt die schatting tot 34,27 GiB. Als die uitlijning behouden blijft en bovendien een uniforme breedte vereist is, blijft er 17,63 GiB over. Voor wie een standaard inferentie-engine gebruikt, komt dat laatste getal het dichtst in de buurt van de beschikbare optie. Alle drie zijn indelingsberekeningen voor hetzelfde checkpoint.

Het alternatief is om vast te leggen waar elke expert begint en hoe breed deze is. Weight-xray kan dat overzicht naast de samengepakte gewichten wegschrijven. Om het te kunnen lezen is een engine nodig die deze indeling begrijpt. Een kleiner bestand op schijf zorgt er op zichzelf niet voor dat een standaardinstallatie het accepteert. Evenmin bepaalt de bestandsgrootte hoeveel geheugen een lang gesprek verbruikt. De gegevens die een draaiend model over eerdere tokens bewaart, nemen naast de gewichten ook geheugen in beslag.

## Wat het kleinere bestand doorstond

Het project bevat nog een veelzeggende test op een NVIDIA-model met acht miljard parameters. Dit keer lieten de auteurs ook gewichten meetellen die heel dicht bij nul lagen. Dat verandert de bewering. Een bijdrage die exact op nul uitkomt, kan op basis van de berekening zelf worden verwijderd. Een piepkleine bijdrage blijft echter een bijdrage, en het belang ervan hangt af van de invoer. De verificatietool van het project vergelijkt steekproefsgewijs gekozen blokken op synthetische invoer. Die haalt niet het hele model door een taalbenchmark van begin tot eind.

In de vastgelegde test leverde het toestaan van verschillende breedtes per laag een besparing op van ongeveer 0,145 GiB. Overal dezelfde breedte aanhouden bespaarde niets, omdat sommige latere lagen al hun oorspronkelijke kolommen nodig hadden. De blokvergelijkingen doorstonden de numerieke controles van het project. De uiteindelijke hardwareschatting in het rapport is gemakkelijk over het hoofd te zien: vóór pruning had de aanbevolen kaart voor de opgegeven 128K-context 24 GB geheugen. Na pruning was dat nog steeds 24 GB.

## Referenties

- Aktor Lab (2026). *Weight-xray audit and pruning results*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/README.md
- Aktor Lab (2026). *Checkpoint pruner*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/weight_xray/pruner.py
- Aktor Lab (2026). *Pruner and structural verification tests*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/tests/test_pruner_v040.py
