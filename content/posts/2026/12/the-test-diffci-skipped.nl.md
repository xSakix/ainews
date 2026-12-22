+++
title = "De test die DiffCI oversloeg en de fout die daardoor onopgemerkt bleef"
slug = "de-test-die-diffci-oversloeg-en-de-fout-die-het-miste"
description = "DiffCI miste een fout doordat een test een bestand las zonder het te importeren. Drie openbare studies laten zien hoe de keuze van wat er wordt geteld de argumenten voor minder testen beïnvloedt."
tags = ["agents", "tools", "projects"]
date = 2026-12-11T04:09:48+01:00
draft = false
+++

Op 26 november veranderde in DentalPresence de manier waarop de pagina van een tandartspraktijk de profielgegevens van de praktijk inlas. Voor precies zo’n wijziging bestond een test. Die opende het bronbestand van de pagina, las het als tekst en zocht naar een patroon. Toen DiffCI de lijst van uit te voeren tests opstelde, liet het die test weg.

De volledige testreeks bracht de fout aan het licht. Twee commits later was de fout verholpen. Intussen was om dezelfde reden nog een build mislukt. Wie mislukte builds telde, zag twee rode markeringen. Wie wilde weten wat de testselectie over het hoofd had gezien, vond één nieuwe fout en een vrij nauwkeurige beschrijving van de oorzaak.

Aditya Kale, de hoofdbeheerder van DiffCI, publiceerde die beschrijving naast een doorlopend overzicht van de prestaties van het hulpmiddel. Daarin staat een opvallend concrete aanwijzing voor ontwikkelaars die hun tests sneller willen laten verlopen. Ergens tussen de tests kan een bestand zitten dat afhankelijk is van een ander bestand zonder het ooit te importeren.

## Een verband dat in de graaf ontbrak

Een import laat een zichtbaar spoor achter. Een pagina roept een functie in een module aan, een andere module importeert die pagina en een test importeert de tweede module. Een programma kan vanaf een gewijzigde functie die verbindingen in omgekeerde richting volgen en zo een lijst maken van tests die de wijziging mogelijk aan het werk zetten. Dat kan ook over de grenzen van pakketten heen als de buildconfiguratie beschrijft hoe ze samenhangen.

Een test die de broncode als document leest, heeft een andere relatie tot het programma. Zo’n test kan nagaan of een bepaalde expressie voorkomt zonder ook maar één regel uit het bestand uit te voeren. Wie het bestandspad in de test ziet staan, herkent de afhankelijkheid meteen. Voor een hulpmiddel dat imports volgt, loopt het spoor al dood voordat het bij dat bewijs uitkomt.

Kale stelde voor ook de letterlijk in de test vermelde paden te volgen waarlangs bestanden worden ingelezen. Bij een geval als de praktijkpagina zou de testselectie dan een concrete verbinding hebben om te volgen. Dit verklaart ook waarom DiffCI vaak adviseert alles te draaien zodra er iets aan de configuratie verandert. Een kleine wijziging in het manifest van een pakket kan grote delen van een project raken. Uit de graaf valt dan soms niet betrouwbaar af te leiden waar de gevolgen ophouden.

## Welke wijzigingen veroorzaakten daadwerkelijk een fout?

Het verleidelijkste cijfer in het projectoverzicht is die ene gemiste fout bij 142 gecontroleerde beslissingen om tests over te slaan. Slechts drie van die 142 wijzigingen lieten een testronde mislukken. De vele geslaagde builds laten zien dat er vaak tijd te besparen viel. Ze zeggen weinig over het vermogen van het selectiemechanisme om precies de test te herkennen die rood zal kleuren.

Zelfs de volledige testronde had beperkingen. Een reeks tests voor de routes van DentalPresence draaide in een aparte omgeving en bleef buiten de vergelijking. Een gemiste fout in die tests had nooit in de telling kunnen belanden. Het overzicht onderscheidt die leemte van een geslaagde controle. Dat is een belangrijk detail voor teams die integratietests en unittests in afzonderlijke taken uitvoeren.

In een andere studie begon Kale met mislukte builds uit twee repository’s die met behulp van programmeeragenten waren ontwikkeld. Hij speelde elke wijziging in een afzonderlijke container opnieuw af. Als een stap mislukte, herhaalde hij die op de versie van vóór de wijziging. Slaagde de eerdere versie wel, dan had de wijziging een fout geïntroduceerd. Mislukte de stap ook daar, dan moest een ontwikkelaar verder terugzoeken in de geschiedenis.

Bij ongeveer zeven op de tien commits die een mislukte build opleverden, bestond het probleem al. Van de 38 commits die wel een nieuwe fout veroorzaakten, zouden de lokale controles er 32 hebben onderschept voordat de ontwikkelaar de code naar de repository stuurde. De zes resterende gevallen wijzen op een ander risico dan die ene gemiste test uit het eerdere overzicht. Hier was de vraag hoe vaak het hele proces, met verschillende soorten controles, een ontwikkelaar op tijd zou waarschuwen.

Het team bracht ook bewust 393 kleine fouten aan, onder meer in vergelijkingen en grensvoorwaarden. De volledige testreeks spoorde er 186 op. De geselecteerde tests vonden er daarvan 185. Wie alleen naar die laatste twee cijfers kijkt, kan gemakkelijk de grotere leemte missen. Meer dan de helft van de kunstmatig aangebrachte fouten bleef onopgemerkt, zelfs toen alle tests draaiden. Een extra test uit die reeks aan de selectie toevoegen helpt niet als geen enkele test de fout kan herkennen.

## Waar de minuten in gaan zitten

Om de tijdsduur te vergelijken gebruikte Kale zes eerdere samenvoegingen van code uit de openbare repository van Cal.com. De onderzoekers draaiden de tests in hun eigen omgeving. Cal.com was niet bij de proef betrokken. Een vooraf vastgelegde regel selecteerde vijf van de zes samenvoegingen. Daardoor was er weinig ruimte om na de tijdmetingen vooral gunstige voorbeelden uit te kiezen.

Het selectiemechanisme koos één tot vijf bestanden uit ongeveer 250. Inclusief de tijd voor de analyse duurde de testfase 86 tot 91,6 procent korter. Een ontwikkelaar die op de hele taak wachtte, zou minder verschil hebben gemerkt. In beide gevallen moesten de afhankelijkheden worden geïnstalleerd en de omgeving voorbereid. Met die stappen erbij daalde de besparing naar 44,2 procent.

Dat verschil telt wanneer een programmeeragent dezelfde controle meermaals op één machine uitvoert. De benodigde software kan daar al geïnstalleerd zijn. Een nieuwe werkmachine bij een dienst voor continue integratie moet die afhankelijkheden mogelijk voor elke uitvoering opnieuw ophalen. Dezelfde selectie kan daardoor in het ene geval een groot deel van de wachttijd besparen en in het andere maar een klein deel, ook als de tests zelf precies even lang duren.

Sinds 28 november bepaalt DiffCI in de twee repository’s uit Kales eigen overzicht welke tests de reguliere builds uitvoeren. Elke nacht draait nog steeds de volledige reeks en worden de fouten geregistreerd die de kortere testrondes hebben gemist. Op 26 november was die tweede blik op de code nodig om het verband te ontdekken tussen de pagina van een tandartspraktijk en een test die de pagina als tekst opende.

## Referenties

- DiffCI (2026). *DiffCI Core*. https://github.com/DiffCI/core
- Kale, A. (2026). *Change-aware test selection on cal.com*. https://diffci.com/case-studies/calcom
- Kale, A. (2026). *Two months of DiffCI on its own repositories*. https://diffci.com/case-studies/dogfood-record
- Kale, A. (2026). *Would DiffCI have caught agent-introduced CI breakage before the push?* https://diffci.com/case-studies/agent-breakage-replay
