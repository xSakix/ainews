+++
title = "Bewoog het punt of bewoog de camera?"
slug = "bewoog-het-punt-of-bewoog-de-camera"
description = "Onderzoekers van Meta en Oxford hebben CoWTracker2 uitgebracht: het volgt punten in video en schat in of ze in de fysieke scène hebben bewogen. De meest veelzeggende test gebruikt de punten die het besluit weg te laten."
tags = ["models", "research"]
date = 2026-12-24T04:10:35+01:00
draft = false
+++

Het voorbeeld dat met CoWTracker2 wordt meegeleverd, opent een clip met de naam dog.mp4. Een ontwikkelaar kan punten op het dier en op de omgeving markeren en vervolgens hun sporen door de video tekenen. Het project biedt een tweede manier om dezelfde trajecten weer te geven. Een punt verandert van kleur naargelang het model denkt dat zijn plek in de wereld is veranderd sinds het frame waarin de gebruiker het koos. Twee markeringen die samen over het scherm bewegen, hoeven niet dezelfde kleur te krijgen.

Dat onderscheid is bekend bij iedereen die ooit een bewegend onderwerp heeft geprobeerd te filmen. Wie de camera meedraait om een dier te volgen, ziet de achtergrond door het beeld schuiven. Blijft het dier in het midden van het beeld, dan verschuift een markering op zijn lichaam mogelijk nauwelijks op het scherm, terwijl het dier wel afstand aflegt. De verandering in pixelcoördinaten meten is voldoende om een spoor te tekenen. Het laat de vraag open waar het een cameraman of een reconstructieprogramma mogelijk werkelijk om gaat: welk deel van het beeld bleef op zijn plaats?

## Begin bij het gewenste punt

In februari publiceerden Zihang Lai en collega's CoWTracker, een systeem om dichte trajecten te schatten door beeldkenmerken over frames heen te vervormen. Dichte tracking past goed wanneer een programma een veld van overeenkomsten over het beeld nodig heeft. Wie een specifieke hoek, een gewricht of een markering bestudeert, heeft mogelijk een veel korter wensenlijstje. Diegene merkt die markering mogelijk ook pas halverwege een clip voor het eerst op. Een raster dat op het eerste frame is gekozen, hoeft de bedoelde locatie niet te bevatten.

Voor het artikel uit december laten Lai, Tom Monnier en Andrea Vedaldi een gebruiker zowel het frame als de horizontale en verticale coördinaten opgeven. De tracker kan terugwerken naar het begin en vooruit naar het einde. Zijn posities kunnen tussen pixels vallen. Dat is een mate van precisie in de manier waarop het resultaat wordt weergegeven. Of die positie samenvalt met het kenmerk dat iemand bedoelde, is een empirische vraag, en de auteurs testen die aan de hand van gelabelde trajecten.

Slechts één punt volgen levert een eigen probleem op. Een klein vlakje aan de ene kant van een object kan lijken op een vlakje aan de andere kant. De tracker bemonstert kenmerken op de plek waar hij het punt op dat moment schat en vergelijkt die met kenmerken op de oorspronkelijke locatie. Over meerdere iteraties stelt hij zijn schatting bij. Als de schatting is afgedwaald naar een ander, vergelijkbaar vlakje, geeft bewijs uit alleen dat vlakje hem mogelijk weinig reden om terug te keren.

De auteurs geven de tracker buren. Naast de gevraagde punten volgt hij een raster van ondersteunende punten die lokale context bieden. Hun veranderende opstelling geeft het model bewijs dat een enkele markering zou missen. Degene die een doel selecteert, krijgt nog steeds een traject voor precies het gevraagde punt. Het is niet nodig om een heel veld van trajecten door te nemen om het dichtstbijzijnde alternatief te vinden. In het voorbeeld met de hond maakt een optioneel masker het bemonsteringsraster fijner op het dier en grover op de achtergrond.

## Vier dingen die een stip kan vertellen

Positie is maar één uitvoerwaarde. De software schat ook zichtbaarheid, betrouwbaarheid en fysieke beweging ten opzichte van het referentieframe. Zichtbaarheid is van belang wanneer een object op de voorgrond langs een markering beweegt. Voor dat tijdstip kan nog steeds een coördinaat worden teruggegeven, maar de weergave hoeft die niet als waarneming te tekenen. Beweging heeft een eigen waarschijnlijkheid. In de uitgebrachte voorspeller zet een waarde van minstens 0,5 de bewegingsvlag aan. De onderliggende score is beschikbaar voor een toepassing die moet weten hoe nipt een beslissing was.

De openbare benchmarktabel beantwoordt verschillende uiteenlopende vragen. Op vier tweedimensionale trackingtests haalt CoWTracker2 gemiddeld 73,3 op Average Jaccard, tegenover 71,3 voor CoWTracker. Die cijfers hebben betrekking op het lokaliseren en volgen van punten door beelden heen. Een lezer die zoekt naar de kans dat een bewegingsvlag juist is, kan 73,3 niet als die kans opvatten. Evenmin levert zo'n vlag de diepte van een punt. Hij zegt iets over een verandering van toestand, zonder een gebruiker te vertellen hoeveel centimeter het punt verwijderd is.

Om driedimensionale tracking te testen, leverden de onderzoekers diepte aan vanuit een afzonderlijk reconstructiemodel. Op de eerste 48 frames van hun TAPVid-3D-evaluatie veranderde het vervangen van de ene dieptebron door een andere de gemiddelde APD3D van 37,7 naar 40,6, terwijl de tracker ongewijzigd bleef. Een lab dat dit resultaat wil reproduceren, moet beide onderdelen specificeren. Het draaien van alleen het uitgebrachte trackingcheckpoint van 3,9 GB levert pixelposities en bewegingsinformatie op. De bijbehorende modelkaart schat ongeveer 20 GB aan GPU-geheugen om honderd frames te verwerken.

Een ander experiment draait de vraag om. Kan een programma op basis van de beeldtrajecten schatten waar de camera zich bevond? Een stilstaand punt biedt een randvoorwaarde: de veranderende positie op het scherm moet kloppen met de cameraposities die het programma voorstelt. Een punt op een bewegend dier kan die randvoorwaarde schenden, zelfs wanneer de beeldcoördinaten volledig nauwkeurig zijn. In het camerapositie-experiment van de auteurs negeert de oplosser punten die als bewegend zijn gemarkeerd. Over vijf dynamische datasets haalde het resulterende systeem gemiddeld 86,8 op de gerapporteerde AUC-maat bij drie graden. In dat experiment was een van de nuttigste dingen die de tracker met een goed gevolgd punt kon doen, het volgende programma laten weten dat punt te verwerpen.

## Referenties

- Lai, Z., Insafutdinov, E., Sucar, E., & Vedaldi, A. (2026). *CoWTracker: Tracking by Warping instead of Correlation*. https://arxiv.org/abs/2602.04877
- Lai, Z., Monnier, T., & Vedaldi, A. (2026). *CoWTracker2: Motion-Aware Sparse Point Tracking by Warping*. https://arxiv.org/abs/2612.37752
- Meta (2026). *CoWTracker2 implementation and evaluation*. https://github.com/facebookresearch/cowtracker2
- Meta (2026). *CoWTracker2 model card*. https://huggingface.co/facebook/cowtracker2
