+++
title = "Waarom een programmeeragent het oordeel van een codereview kwijtraakt"
slug = "waarom-programmeeragent-oordeel-codereview-kwijtraakt"
description = "Een geheugenbenchmark onderscheidt twee redenen waarom een programmeeragent een antwoord kan missen. De eerste treedt al op voordat het model dat zoekresultaten rangschikt het bewijs ooit te zien krijgt."
tags = ["agents", "research", "tools"]
date = 2026-12-10T06:24:48+01:00
draft = false
+++

Bericht 341 bevat het oordeel over een codereview. Een test die bedoeld was om een streamingupdate te controleren, had een aanroep gemaakt waarvan het resultaat al voltooid was. De reviewer wees op de regels in de test en noteerde welke revisie werd beoordeeld. Wie weken later terugkeert, herinnert zich misschien de functie: redeneersporen waren klikbaar geworden in pullrequest 108. Geen van die herkenbare woorden komt voor in het bericht dat de fout uitlegt.

David Corvoysier koos die uitwisseling om een probleem met het geheugen van programmeeragenten uit te leggen. De woorden die de taak aanduiden, staan zestien toolaanroepen en -resultaten verwijderd van de bevinding van de reviewer. Een archief kan elke byte van de sessie bevatten en toch overtuigend de indruk wekken dat het antwoord verloren is gegaan. De ontwikkelaar vraagt naar een functie. De woorden die een zoekmachine zouden helpen om het antwoord te vinden, beschrijven een testopstelling.

## Een vraag die iemand werkelijk zou kunnen stellen

Corvoysier bouwde recall-eval rond deze afstand tussen wat een mens zich herinnert en wat de machine heeft vastgelegd. De vragen gaan over een beslissing, een onderzoek of een oordeel. Een bijdrager die op zoek is naar een eerdere beslissing, zal zich waarschijnlijk niet de precieze zin herinneren waarin die werd aangekondigd. Wie die zin nog kent, heeft mogelijk überhaupt weinig behoefte aan een geheugentool.

De vragen benoemen het onderwerp, maar houden het antwoord achter. Regels beperken hoeveel bewoordingen de vraag mag delen met het bewijs. Een juist resultaat kan verwijzen naar het oorspronkelijke bericht of naar een latere passage die de bevinding herhaalt. Een commitbericht dat het oordeel nauwkeurig herhaalt, kan daardoor dezelfde score opleveren als de review. Dat is een nuttige tegemoetkoming aan hoe softwarewerk verloopt. Het toegankelijkste verslag van een beslissing is vaak het verslag dat na het besluit is geschreven.

De dataset bevat 676 vragen verdeeld over zes sets. Vier daarvan putten uit echte programmeersessies. Twee controlesets gebruiken dezelfde programmeerchats in het Engels en het Chinees, zonder toolaanroepen. Door de gesprekken in beide talen gelijk te houden, krijgt de vergelijking een bruikbaar anker. Een tool kan goed presteren op discussies over programmeren, maar moeite hebben met de vastleggingen die bij het programmeren zelf ontstaan.

## Waar het antwoord verdwijnt

De uitgangsopstelling hanteert een bekende taakverdeling. Een zoekopdracht op trefwoorden selecteert dertig berichten. Een tweede model leest die voorselectie, schat in hoe goed elk bericht bij de vraag past en geeft de beste acht terug. Een ontwikkelaar die een teleurstellend resultaat onderzoekt, zou redelijkerwijs een sterker tweede model kunnen proberen. Dat maakt kans om te helpen wanneer het antwoord als negende eindigde. Die kans is nul wanneer de eerste zoekopdracht het antwoord buiten alle dertig berichten liet.

De controlesets maken dat onderscheid zichtbaar. Op ShareGPT plaatste het zoek- en herrangschikkingssysteem bij 96 procent van de vragen een antwoord in de top acht. In de sets met programmeersessies ontbrak bij 19 tot 33 procent van de vragen een antwoord in de eerste voorselectie. Twee systemen kunnen dezelfde teleurstellende eindscore melden en toch totaal verschillende aanpassingen vereisen. Het verbeteren van de volgorde pakt de ene fout aan. Veranderen wat als doorzoekbare passage geldt, pakt de andere aan.

Het alternatief dat Corvoysier testte, funes, indexeert sessies lokaal en geeft passages terug met hun herkomst. Het kan aangrenzende beurten bij een treffer meesturen. Als een toolresultaat een andere woordenschat gebruikt dan de instructie die eraan voorafging, kan het ophalen van een deel van hun gezamenlijke uitwisseling het verband herstellen. In de gepubliceerde vergelijkingen leverde het meenemen van nabijgelegen beurten 15 tot 30 procentpunt winst op bij programmeerverslagen en hooguit één punt bij gewone chats. Dat verschil pleit sterker voor het bij elkaar houden van de uitwisseling dan de algemene positie van de tool op een ranglijst zou doen.

## De prijs van meer tekst teruggeven

Een resultaat kan meerdere berichten bevatten, wat een tweede meetprobleem oplevert. Als het enige doel was om het antwoord ergens op te nemen, zou een tool een volledige sessie kunnen teruggeven. Een perfecte terugvindscore zou de volgende agent laten zitten met de oorspronkelijke taak om de nuttige zin te vinden. Bovendien zou dat de ruimte opslokken die de agent nodig heeft om actuele bestanden te lezen, nieuwe instructies te volgen en zijn beslissing uit te leggen.

Het beoordelingsprogramma rapporteert daarom de omvang van het antwoord naast het aantal beantwoorde vragen. In een openbare testronde vond funes bij 87 van de honderd vragen bewijs onder acht treffers, maar slechts 38 zoekopdrachten zetten dat bewijs op de eerste plaats. Het mediane antwoord bevatte 15.656 tekens. Voor een ontwikkelaar die moet kiezen hoeveel geschiedenis aan een agent wordt meegegeven, beschrijven die drie cijfers verschillende ervaringen. Bewijs ergens in een omvangrijke bundel vinden is nuttig. De doorslaggevende passage bovenaan zetten bespaart de lezer een nieuwe zoekopdracht.

Corvoysier stemde funes af op deze vragen. De scores van 82 tot 92 procent op de programmeersets laten daarom zien wat het ontwerp kan terughalen uit bekend materiaal. Een ontwikkelteam dat de tool voor een eigen repository overweegt, zou iets anders leren door echte vragen apart te zetten voordat het de tool aanpast. Een mislukte build, een afgewezen ontwerp en een uitzondering waarmee iemand instemde, laten allemaal verschillende sporen achter, zelfs in het archief van één enkel team.

Terug naar de review van pullrequest 108: een zoekresultaat dat simpelweg de functie noemt, kan een ontwikkelaar in de juiste buurt brengen. Het bewijs dat de ontwikkelaar werkelijk nodig heeft, is kleiner en preciezer: de test had een voltooid resultaat aangeleverd bij een aanroep die nog bezig had moeten zijn. Die zin vertelt de volgende persoon wat er moet worden veranderd. De afstand tussen die zin en de naam van de functie is iets wat een geheugentest nu kan meten.

## Referenties

- Corvoysier, D. (2026). *Can Your Agent’s Memory Find the Answer?* https://huggingface.co/blog/recall-eval
- Corvoysier, D. (2026). *Funes recall evaluation results*. https://huggingface.co/datasets/dacorvo/funes-recall-eval
- Hugging Face (2026). *Funes*. https://github.com/huggingface/funes
- Hugging Face (2026). *Recall-eval*. https://huggingface.co/datasets/huggingface/recall-eval
