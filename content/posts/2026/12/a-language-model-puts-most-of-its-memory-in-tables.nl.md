+++
title = "Een taalmodel plaatst het grootste deel van zijn geheugen in tabellen"
slug = "taalmodel-plaatst-grootste-deel-geheugen-in-tabellen"
description = "Onafhankelijk onderzoeker Youngseong Kim bouwde een klein taalmodel rond 7,96 GiB aan bevroren corpustabellen, gegenereerd door een compiler die door een LLM is geschreven. Het model presteerde in Kims tests beter dan een neuraal referentiemodel met evenveel parameters, maar de vergelijking laat het grootste deel van de opslag buiten het aantal parameters."
tags = ["research", "models"]
date = 2026-12-01T04:10:19+01:00
draft = false
+++

Een ingenieur in machine learning keek toe hoe een trainingsrun op één enkele GPU werd afgerond. Het neurale netwerk in het checkpoint was klein genoeg om te inspecteren. Ernaast lag een veel grotere verzameling tabellen: miljarden corpustellingen, vastgelegd voordat de training begon, klaar om de vragen van het netwerk te beantwoorden.

*De scènes aan het begin en het einde van dit artikel zijn illustraties; de personen erin zijn verzonnen.*

Onafhankelijk onderzoeker Youngseong Kim heeft een taalmodelarchitectuur gebouwd die deze twee soorten geheugen van elkaar scheidt. Een netwerk met 103 miljoen parameters leert via gradient descent, terwijl een verzameling schaarse tabellen van 7,96 GiB bevroren blijft. Kim meldt dat het gecombineerde systeem een perplexiteit op woordniveau van 46,4 bereikte op apart gehouden documenten, tegenover 52,1 voor een neuraal referentiemodel met dezelfde getrainde kern. De preprint werd op 30 november gepubliceerd en heeft geen peerreview ondergaan.

## Een compiler in plaats van een trainingsrun

Het project vertrekt vanuit een andere vraag dan de vraag die het merendeel van de modelschaling aandrijft. In plaats van te vragen hoeveel extra parameters een netwerk kan leren, vraagt Kim hoeveel bruikbare structuur rechtstreeks uit tekst kan worden gecompileerd.

Gemini 4 Neon ontwierp een programma dat patronen telde in 31,8 miljard tokens uit FineWeb-Edu. Het programma zette die statistieken om in 18 kanalen met schaarse tabellen. Vijf kanalen doen voorspellingen op basis van gewone reeksen van één tot vijf tokens. Andere kanalen gebruiken woorden met tussenruimtes, synoniemclusters, conceptassociaties, expliciete regels en patronen die in het huidige document voorkomen.

Elk kanaal biedt dezelfde interface: een korte lijst met mogelijke volgende tokens voorzien van scores. Het neurale netwerk hoeft al die tellingen niet zelf te leren. Het leert wanneer het erop kan vertrouwen. Een Engram-blok leest de tabellen na de vierde transformerlaag uit, en een andere poort combineert de voorgestelde kandidaten met de outputlogits van het model.

Dat verandert wat het woord “gewicht” in dit experiment betekent. De tabellen nemen meer dan 97 procent van de opgeslagen bytes in beslag, maar ze komen niet voort uit een gradiëntstap. Ze zijn de uitvoer van een compiler. Het getrainde netwerk is een relatief dun besturingssysteem dat hun suggesties interpreteert.

## Wat de tests laten zien

Kim trainde het netwerk op 10 miljard tokens en vergeleek het met een model dat dezelfde kern gebruikte zonder de tabellen. Op 2.000 apart gehouden documenten uit FineWeb-Edu, bij een contextlengte van 1.024 tokens, bedroeg de perplexiteit van het tabelmodel 46,4. Het referentiemodel scoorde 52,1, wat neerkomt op een gerapporteerde verbetering van 11 procent.

Het artikel meldt ook een gemiddelde winst van 1,2 procentpunt op tien zero-shottaken. De vooruitgang was het grootst bij taken die gebruikelijke associaties tussen woorden en gebeurtenissen belonen, precies het terrein waarop een grote voorraad corpusstatistieken zou moeten helpen. In een ablatietest bleef het behouden van steeds meer tabelinvoeren de perplexiteit verder verlagen, zonder dat binnen het geteste bereik verzadiging zichtbaar werd.

Kim brengt het verschil in perplexiteit in verband met de schalingswet die Jared Kaplan en collega's in 2020 maten. Hun onderzoek toonde aan dat het verlies van een taalmodel een machtswet volgt ten opzichte van modelgrootte, data en rekenkracht voor de training. Op basis van dat verband schat Kim dat de tabellen een winst opleveren die vergelijkbaar is met het ongeveer 1,5 keer groter maken van het neurale netwerk.

Die schatting vraagt om zorgvuldig lezen. Het is geen bewering dat het volledige tabelsysteem kleiner is dan een netwerk dat 1,5 keer zo groot is. Beide kanten van de gerapporteerde vergelijking tellen ongeveer 103 miljoen getrainde parameters, maar één kant draagt daarnaast 7,96 GiB aan bevroren data met zich mee. Het experiment isoleert de waarde van het verplaatsen van corpusstatistieken buiten de parameters die via gradiënten zijn getraind. Het toont niet aan dat de extra informatie gratis is op het vlak van opslag, geheugenverkeer of technische complexiteit.

## Feiten die buiten het netwerk staan

De architectuur bevat een tweede soort extern geheugen voor aanpassingen na de training. Kim testte dit met 10.000 opeenvolgende wijzigingen uit WikiBigEdit, een benchmark van echte Wikidata-updates die is ontwikkeld door Lukas Thede en collega's.

Voor elke wijziging slaat de bewerkingslaag een onderwerp op, een sleutel op basis van de verborgen toestand van het model en de antwoordtokens. De laag wordt alleen geactiveerd wanneer het onderwerp voorkomt in de voorafgaande 64 tokens en de verborgen toestand nauw aansluit bij de opgeslagen sleutel. Wanneer aan die voorwaarden is voldaan, tilt de laag het volgende antwoordtoken boven de hoogste huidige logit van het model uit. Het record bestaat uit gewone data en kan dus worden geïnspecteerd, vervangen of verwijderd zonder het netwerk opnieuw te trainen.

Kim meldt exacte antwoorden op 99,9 procent van de aangepaste vragen en op 97,4 procent van de parafrasen daarvan na alle 10.000 wijzigingen. Antwoorden op 98,2 procent van de niet-gerelateerde vragen bleven onveranderd. Elke toevoeging duurde ongeveer 12 milliseconden op een T4-GPU, en de validatieperplexiteit veranderde met 0,003 procent.

Referentiemodellen met finetuning en LoRA reproduceerden in hetzelfde gerapporteerde experiment hoogstens 36,3 procent van de wijzigingen, terwijl hun perplexiteit boven de 1.000 uitkwam. Het oorspronkelijke WikiBigEdit-onderzoek van Thede maakt duidelijk waarom dat resultaat van belang is: methoden die goed presteren op kleine of synthetische bewerkingstests kunnen het moeilijk krijgen zodra updates zich op realistische schaal opstapelen.

De bewerkingslaag perkt de claim ook in. Ze herschrijft geen aangeleerde representatie van de wereld. Ze herkent een nauw omschreven onderwerp en toestand, en overschrijft vervolgens de scores voor het volgende token. De uitstekende reproductie laat daarom het nut zien van een expliciet recordsysteem, maar laat open hoe goed de methode omgaat met de bredere gevolgen van een gewijzigd feit.

## Een andere grens voor een model

Het experiment past in een langer lopende discussie over waar kennis thuishoort. Opzoeksystemen bewaren documenten buiten een model en halen die tijdens het gebruik op. Methoden voor kennisbewerking passen parameters of activaties aan. Kims ontwerp plaatst gecompileerde taalstatistieken en feitelijke aanvullingen naast het neurale netwerk, en leert het netwerk vervolgens hoe het die kan raadplegen.

Die grens brengt praktische voordelen met zich mee. Een tabel kan opnieuw worden gegenereerd uit een nieuw corpus zonder het netwerk met 103 miljoen parameters opnieuw te trainen. Een bewerkingsrecord kan worden verwijderd. Een mens kan de regel inspecteren die een antwoord heeft veranderd. Dat zijn eigenschappen die ondoorzichtige, aangeleerde gewichten van nature niet bieden.

Ze verplaatsen kosten ook eerder dan dat ze die wegnemen. Het compilatiecorpus van 31,8 miljard tokens staat los van het trainingscorpus van 10 miljard tokens. De tabellen nemen aanzienlijk meer ruimte in dan het netwerk en moeten tijdens inferentie worden geraadpleegd. Het gerapporteerde werk gebruikt één architectuur, één schaal en evaluaties die door de auteur zelf zijn uitgevoerd. Het stelt nog niet vast hoe tabeltoegang zich gedraagt onder productielatentie, over verschillende talen heen of wanneer de neurale kern veel groter wordt.

Kim heeft de code en de resultaten vrijgegeven, waardoor die vragen toetsbaar zijn. Het bruikbare idee is bescheiden en concreet: een taalmodel hoeft een neuraal netwerk niet elke telling uit het hoofd te laten leren die een deterministisch programma leesbaarder kan bewaren.

De ingenieur sloot het trainingsdashboard en opende in plaats daarvan een van de opgeslagen records. Het antwoord stond er als data: een onderwerp, een sleutel en een reeks tokens. Het verwijderen ervan zou minder tijd kosten dan nog een gradiëntstap.

## Referenties

- Kaplan, J., et al. (2020). *Scaling Laws for Neural Language Models*. https://arxiv.org/abs/2001.08361
- Kim, Y. (2026). *A Language Model Architecture Whose Initial Weights an LLM Can Write as Code*. https://www.preprints.org/manuscript/202611.3172
- Kim, Y. (2026). *wtable-lm: Code and Results*. https://github.com/Kim-Ai-gpu/wtable-lm
- Thede, L., Roth, K., Bethge, M., Akata, Z., & Hartvigsen, T. (2025). *WikiBigEdit: Understanding the Limits of Lifelong Knowledge Editing in LLMs*. https://proceedings.mlr.press/v267/thede25a.html
