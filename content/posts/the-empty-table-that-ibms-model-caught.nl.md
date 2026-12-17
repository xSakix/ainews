+++
title = "De lege tabel die het model van IBM opmerkte"
slug = "de-lege-tabel-die-het-model-van-ibm-opmerkte"
description = "IBM leerde een klein model om voor een verzoek controles te schrijven voordat het een antwoord probeert te geven. Een ontbrekende rij laat zien wat de methode kan herstellen, en twee beoordelingen van dezelfde tabel maken duidelijk waar de grenzen liggen."
tags = ["research", "tools", "models"]
date = 2026-12-15T04:05:00+01:00
draft = false
+++

De maan is soms ook bij daglicht te zien. In een voorbeeld dat IBM Research op 14 december publiceerde, luidde het verzoek om in een tabel uit te leggen waarom. In de ene kolom moest telkens een reden staan, in de andere de uitleg. Elke cel mocht hoogstens 20 woorden bevatten. Het eerste antwoord had een kopregel. Daaronder stond niets.

In een gewone chat had het daarbij kunnen blijven. Dan had de vraagsteller zelf op de ontbrekende uitleg moeten wijzen. In de demonstratie van IBM had een kort Python-programma al vastgelegd aan welke voorwaarden een antwoord moest voldoen. Bij de ene controle bleek dat er voor een tabel te weinig regels waren. Een andere controle zocht tevergeefs naar uitleg over de maan. Het systeem probeerde het opnieuw. Het volgende antwoord telde drie rijen met redenen en uitleg.

## Wie schrijft de test?

De onderzoekers hadden op basis van een taalmodel uit de Granite-reeks een generator getraind. Die moest een verzoek lezen en een programma schrijven om het uit te voeren. Het programma kon een deel van het werk in Python doen en andere taken aan een model toewijzen. Het kon ook een controle koppelen aan een specifieke aanroep. IBM gebruikte Mellea, een open-sourcebibliotheek die gewone programmalogica combineert met modelaanroepen. Een ontwikkelaar die het voorbeeld over de maan bekijkt, kan zien aan welke voorwaarden het resultaat moet voldoen voordat het programma het accepteert.

Bij het lezen van een ingevulde tabel valt het verschil tussen twee van die voorwaarden niet meteen op. Woorden tellen kan Python zelf. De controle kan aanwijzen in welke cel te veel woorden staan en zo bij de volgende poging een concrete reden geven om de tekst in te korten. Beoordelen of een korte zin echt verklaart waarom de maan overdag te zien is, vergt iets anders. In het voorbeeld laat het programma dat oordeel aan een model over. Beide controles leveren een uitslag op. Slechts bij één ervan volstaat tellen.

Aan beide oordelen gaat een beslissing vooraf. Iemand moet uit het verzoek afleiden wat de eisen zijn. Hier is dat de taak van de generator. Als die wel aan beide kolomnamen denkt maar de woordlimiet vergeet, kan een antwoord alle tests van het programma doorstaan en toch in strijd zijn met het verzoek. Wie het uitvoeringsverslag bekijkt, kan de controles naast de oorspronkelijke formulering leggen. Aan een groen vinkje alleen valt niet te zien welke eis nooit in een test is omgezet.

## Een model leren programmeren

Shanmukha Guttula en collega’s beschreven de methode in een preprint van 4 december. Het team trainde adapters en liet de onderliggende gewichten van Granite ongemoeid. Voor de eerste fase genereerde een groter model voorbeelden waarin telkens een instructie aan een programma was gekoppeld. Het team behield de programma’s die draaiden en de kwaliteitscontroles doorstonden. Voor de generator met drie miljard parameters gebruikte het ongeveer 34.000 paren en voor die met acht miljard parameters 24.000. In een volgende fase trok het team per instructie een steekproef uit de voorgestelde programma’s en voerde die uit.

Een programmeur weet meestal vooraf bij welke functie een test hoort. Hier bepaalt de generator ook hoeveel modelaanroepen de opdracht vergt, waar de controle moet komen en welke aanroep opnieuw moet als een resultaat niet voldoet. Het hele programma opnieuw uitvoeren zou werk tenietdoen dat al was goedgekeurd. Het programma zelf opnieuw genereren zou het systeem zelfs een nieuwe gelegenheid geven om de voorwaarden voor succes te veranderen. Door het programma gelijk te houden, kan een waarnemer een verbeterd antwoord onderscheiden van een makkelijkere test.

De auteurs probeerden eenvoudigere alternatieven. Ze lieten het basismodel zonder die training programma’s schrijven, pasten finetuning toe op alleen antwoorden en vroegen het model zijn eigen antwoorden te bekritiseren en te herzien. Geen van die methoden leverde dezelfde vooruitgang op bij het opvolgen van instructies. Een aparte agent die een verzoek in taken opdeelde en het gecombineerde resultaat controleerde, scoorde bij het kleinere model lager dan rechtstreeks antwoorden en bij het grotere ongeveer even hoog. In deze vergelijkingen was het dus onvoldoende om het werk in stappen te verdelen.

## Wat een nieuwe poging opleverde

Om het nut van een nieuwe poging te beoordelen, is het zinvol te kijken wat het systeem met die extra rekenkracht nog meer had kunnen doen. In één experiment hield IBM de gegenereerde programma’s gelijk en voerde het ze uit met en zonder gericht herstel van afzonderlijke stappen. Op zeven benchmarks voor het opvolgen van instructies won het kleinere model al vóór het herstel 2,0 punten ten opzichte van rechtstreeks antwoorden. Het herstel leverde nog eens 2,3 punten op. Voor het grotere model bedroeg de winst respectievelijk 1,9 en 1,7 punt.

De onderzoekers lieten het model ook verschillende volledige antwoorden genereren en kozen daaruit het beste. In hun vergelijking genereerde het kleinere model bij gericht herstel per taak ongeveer 188 extra tokens, tegen circa 495 bij de selectie van het beste antwoord. Die laatste methode leverde iets meer winst op bij het opvolgen van instructies. De tellingen omvatten ook de validatie door een model. Het zijn gemiddelden over tien benchmarks die de hoeveelheid gegenereerde tekst meten. Hoe lang een gebruiker moet wachten, valt er dus niet uit af te leiden. Ook de instellingen voor het trekken van steekproeven verschilden per methode.

In de hoofdevaluatie over tien benchmarks haalde het kleinere model met gegenereerde programma’s gemiddeld 47,2 punten. Dat ligt dicht bij de 48,4 punten die het grotere model haalde als het meteen antwoordde. Ook het grotere model ging vooruit met dezelfde methode. Vooral verzoeken met voorwaarden die door tellen te controleren waren, leenden zich goed voor herstel. Een model te horen geven dat een antwoord zwak lijkt, biedt veel minder houvast dan precies aanwijzen in welke cel een opgegeven limiet is overschreden.

## Twee beoordelaars lezen dezelfde antwoorden

Op de tabelbenchmark TreB gingen de scores voor exacte overeenkomst en de beoordeling door een model elk een andere kant op. Bij het model met acht miljard parameters steeg de score voor exacte overeenkomst van 0,1 naar 19,0. De score van het beoordelende model daalde van 60,8 naar 58,4. Bij het kleinere model liepen de scores in dezelfde richtingen uiteen. Een evaluatie die alleen exacte overeenkomsten rapporteerde, zou dat verschil hebben gemist. Alleen de score van de beoordelaar vermelden zou verhullen dat de uitvoer vaker overeenkwam met het verwachte antwoord.

In de online demonstratie van IBM zijn het gegenereerde programma en het verloop van de herkansingen te bekijken. Een volgende uitvoering kan andere controles opleveren. Ook als alle pogingen zijn opgebruikt, kan het antwoord nog tekortschieten. In het vastgelegde voorbeeld over de maan is de eerste fout zonder enige kennis van sterrenkunde vast te stellen. Er staan twee kolomnamen en geen rijen. Bij de tweede poging staat er eindelijk iets onder de kopjes waarover de lezer zich een oordeel kan vormen.

## Referenties

- Guttula, S., et al. (2026). *Programmatic Inference: Compiling Language-Model Requests into Self-Verifying Programs*. https://arxiv.org/abs/2612.08326
- IBM Research (2026). *Programmatic Inference: Compiling Requests into Self-Verifying Programs*. https://huggingface.co/blog/ibm-research/programmatic-inference
- Mellea contributors. *Mellea: a library for writing generative programs*. https://github.com/generative-computing/mellea
