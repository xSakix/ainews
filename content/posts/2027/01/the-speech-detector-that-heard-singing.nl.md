+++
title = "De spraakdetector die gezang hoorde"
slug = "de-spraakdetector-die-gezang-hoorde"
description = "Een detector van 18 KiB versloeg een neuraal model op één spraaktest en verloor op echte opnames. Een zuivere stem die voor gezang werd aangezien, liet de auteurs precies zien wat er moest veranderen."
tags = ["research", "projects"]
date = 2027-01-02T04:05:09+01:00
draft = false
+++

Een zuivere stemopname leverde de detector meer problemen op dan een versie van hetzelfde materiaal met ruis. Bij het zuivere fragment markeerde het programma slechts 15,3 procent van de tijd spraak. De sterkste concurrerende verklaring was gezang. De onderzoekers konden de cijfers zien die tot die uitkomst hadden geleid, en probeerden daarom een experiment dat bij een gesloten spraakdienst lastig zou zijn. Ze behielden het zuivere voorbeeld en vervingen geselecteerde metingen door metingen uit de opname met ruis.

Jiasheng Zhuang, Yuan-Hang Zhang en Xinghan Chen beschrijven het experiment in een preprint uit december over code-vad, een streaming spraakactiviteitsdetector. De taak ervan is een van de minst zichtbare in een spraakinterface. Voordat een spraakherkenner een zin kan omzetten in woorden, moet iets bepalen in welke delen van de binnenkomende geluidsstroom mogelijk iemand praat. Code-vad neemt die beslissing in frames van tien milliseconden met een C-bibliotheek die na het strippen 17,9 KiB in beslag neemt. Een systeem kan het programma draaien zonder een runtime voor neurale netwerken te laden.

## Tien milliseconden per keer

Die poort kan op twee manieren fout gaan. Gaat de poort open voor achtergrondgeluid, dan moet het volgende onderdeel van het systeem geluid verwerken dat niemand als opdracht bedoelde. Gaat de poort dicht terwijl iemand spreekt, dan ontvangt de herkenner de ontbrekende lettergreep mogelijk nooit. Een team kan de ene fout eenvoudig verkleinen door meer van de andere te accepteren. Dat maakt een kale bewering over nauwkeurigheid lastig te interpreteren. Het maakt uit waar het team de drempelwaarde heeft gelegd en welke geluiden er klonken toen het resultaat werd gemeten.

Een eenvoudige volumedrempel zou het bijzonder moeilijk hebben met gefluister en een luide ventilator. De auteurs beschrijven een geluid in plaats daarvan via patronen die in verschillend tempo veranderen. Ze meten aspecten van toonhoogte, harmonische structuur en beweging in het signaal, en combineren die metingen voordat ze die vergelijken met akoestische klassen. Die klassen geven het programma meer dan één beeld van hoe praten zou moeten klinken. Zachte spraak, spraak met galm en een dialoog kunnen via verschillende routes tot dezelfde eindbeslissing leiden.

In de getrainde fase zijn er dertien klassen: zes voor praten en zeven voor andere geluiden. Onder die laatste vallen gezang, gelach, muziek en gebrom. Dat is een keuze over wat de applicatie wil horen. Een zanger en een spreker gebruiken allebei een menselijke stem. Een systeem dat wacht op het begin van een gesproken uiting heeft een reden om ze verschillend te behandelen. Bij de zuivere opname waarmee het experiment begon, was het precies dit onderscheid dat de classificator verkeerd inschatte.

De implementatie is klein genoeg om te verleiden tot een misleidende vereenvoudiging bij de beschrijving ervan. Er wordt hier wel degelijk geleerd. Het programma bevat 857 getrainde parameters, ook al bestaat de signaalverwerking uit leesbare C-code en hoeft er geen neuraal netwerk te draaien. Het nuttige technische onderscheid betreft wat er naast de applicatie moet worden meegeleverd. In de vergelijking van de omvang in het artikel is de gestripte bibliotheek minder dan een honderdste zo groot als alleen de gewichten van Silero v5. Een vergelijking van volledige installaties geeft een andere verhouding, omdat een neurale runtime kan worden gedeeld met andere onderdelen van een applicatie.

## De rangorde verandert met de opname

De auteurs vergeleken hun detector met Silero v5 en TEN VAD, twee beschikbare systemen voor dezelfde taak. Op hun ontwikkelingsset stelden ze de vergelijking in op een gezamenlijk percentage gemiste spraak van 5 procent. Op dat punt had code-vad een percentage valse meldingen van 7,8 procent, Silero ongeveer 8,9 procent en TEN ongeveer 25 procent. Een ontwikkelaar die geeft om de hoeveelheid ongewenste audio die verderop in de keten terechtkomt, kan die meting begrijpen zonder de interne werking van een van de drie programma’s te kennen. De meting beantwoordt een specifieke vraag op een specifiek werkpunt.

De ontwikkelingsset had de auteurs ook geholpen om het systeem af te stellen. Een evaluatie op een afgeschermde testset moest nog plaatsvinden. Op echte opnames zette een andere maatstaf, het oppervlak onder de ROC-curve (receiver operating characteristic), Silero op kop met 0,902 tegenover 0,850 voor code-vad. Deze maatstaf kijkt over verschillende drempelwaarden heen. De vraag daarbij is hoe betrouwbaar een score een spraakfragment hoger kan rangschikken dan een fragment zonder spraak. Een goed gekozen drempelwaarde op bekende data en een goed onderscheid binnen een andere verzameling geluiden zijn twee verschillende prestaties.

Gefluister bood een andere manier om de prijs te zien van het verbeteren van een kerncijfer. In één experiment gaven de onderzoekers alle dertien klassen gelijke a-priorigewichten in plaats van hun aandeel in de trainingsdata te gebruiken. De herkenning (recall) van gefluister steeg van 0,336 naar 0,819. Tegelijkertijd zag de detector gelach vaker aan voor praten en ging hij vaker open tijdens de pauzes in gefluister. Door alle dertien startgewichten tegelijk te wijzigen, valt niet vast te stellen welk afzonderlijk gewicht verantwoordelijk was. Het laat wel zien hoe een schijnbaar welkome winst elders hoorbaar kan worden.

## Twee aanwijzingen samen

Voor de lastige zuivere stem kon het team gerichter te werk gaan. De onderzoekers verdeelden de metingen in groepen en vervingen die groep voor groep. Alleen de bewegingsmetingen overnemen uit de versie met meer ruis verhoogde het aandeel dat als spraak werd gemarkeerd tot 58 procent. Alleen de metingen voor toonhoogte en harmonische structuur overnemen duwde dat aandeel juist omlaag naar 10,7 procent. Iemand die op zoek was naar dat ene gebrekkige kenmerk, had daar kunnen stoppen en toonhoogte als kansrijk spoor kunnen afschrijven.

Vervolgens vervingen ze de bewegingsmetingen en de metingen rond toonhoogte samen. Het aandeel dat als spraak werd gemarkeerd, bereikte in dat voorbeeld 100 procent. Die ingreep maakte van de opname met ruis geen betere microfoon en van de kleine detector geen winnaar op echte audio. De ingreep wees wel de wisselwerking aan die in één reproduceerbare fout de doorslag had gegeven. Bij de oorspronkelijke opname had het programma het sterkst voor gezang gestemd. Na het uitwisselen van de twee groepen ging die voorkeur naar spraak met galm.

## Referenties

- Silero Team. *Silero VAD*. https://github.com/snakers4/silero-vad
- TEN Framework. *TEN VAD*. https://github.com/TEN-framework/ten-vad
- Zhuang, J., Zhang, Y.-H., & Chen, X. (2026). *code-vad: Explainable Pure-Code Streaming Voice Activity Detection in 18 KiB of C99*. https://arxiv.org/abs/2612.49265
- Zhuang, J., et al. (2026). *code-vad*. https://github.com/cnbeining/code-vad
