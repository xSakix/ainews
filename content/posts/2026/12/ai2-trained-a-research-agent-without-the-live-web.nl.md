+++
title = "Ai2 trainde een onderzoeksagent zonder het live web"
slug = "ai2-trainde-een-onderzoeksagent-zonder-het-live-web"
description = "Ai2 trainde zijn 4B-agent DR Tulu 2 in lokaal gesimuleerde zoekomgevingen en verlaagde de gerapporteerde zoekkosten daarmee van 4.548 dollar naar 17,52 dollar. De open release laat zien hoe gecontroleerd oefenen toegang tot het live web tijdens de training kan vervangen, terwijl de claim over de overdracht vooralsnog steunt op benchmarks van de auteurs zelf."
tags = ["research", "agents", "models"]
date = 2026-12-02T03:58:34+01:00
draft = false
+++

Een onderzoeksagent begon met een vraag over capibara's. Hij doorzocht een verzameling wetenschappelijke artikelen 35 keer, las 17 pagina's en verzamelde 75 feiten uit 50 documenten. Daarna schreef hij een nieuwe onderzoeksvraag, een beoordelingsschema met 20 onderdelen en het zoekspoor dat een andere agent zou moeten volgen.

Dat voorbeeld komt uit het nieuwe raamwerk DR-Anything van Ai2, dat oefenomgevingen genereert voor deep-researchagents. Ai2 gebruikte die omgevingen om DR Tulu 2 te trainen, een model met 4 miljard parameters dat zoekt, leest en rapporten schrijft. Het instituut bracht de gewichten, code, trainingsdata en omgevingen op 1 december uit.

## Zoeken werd het knelpunt tijdens de training

Deep-researchagents leren door herhaalde pogingen. Ze voeren zoekopdrachten uit, openen pagina's, verzamelen bewijs en ontvangen een beloning voor het eindantwoord. Dat proces kan volgens Ai2 meer dan 100 zoekopdrachten per poging vergen en grofweg tien miljoen zoekopdrachten over een volledige trainingsrun.

De oorspronkelijke DR Tulu doorzocht het live web via commerciële API's. Ai2 stelt dat de rekening voor het zoeken opliep tot ongeveer 5.000 dollar voor één run. Gebruikslimieten lieten de trainingshardware bovendien wachten: in de vergelijking achter DR Tulu 2 wachtte een uitvoering op het live web gemiddeld 186 seconden op zoekresultaten.

DR-Anything verplaatst die activiteit naar een lokale omgeving. Het begint met een verzameling documenten en een kleine set startpunten, zoals namen, feiten of documenten die gebruikers hebben geopend. Een vooraf getrainde onderzoeksagent doorzoekt de verzameling, verzamelt bewijs en genereert vragen. Korte vragen krijgen referentieantwoorden; langere rapporten krijgen beoordelingsschema's.

Het raamwerk laat de agent niet achter met een keurige map vol ondersteunende documenten. Voor elke gegenereerde vraag stelt het waarschijnlijke zoekopdrachten voor, haalt het de tien beste resultaten op en voegt het die pagina's toe aan de verzameling. Afleidend en irrelevant materiaal blijft in de omgeving staan. De lokale zoekmachine gebruikt BM25, een gevestigde methode op basis van woordovereenkomst die zwakker is dan modern semantisch zoeken, maar goedkoop genoeg om op grote schaal te draaien.

## Een zwakkere zoekmachine zorgde voor zwaardere oefening

Ai2 hield het zoeksysteem bewust eenvoudig. Wanneer bewijs gemakkelijk te vinden is, kan een model slagen zonder te leren hoe het een zoekopdracht moet herformuleren of een langer spoor moet volgen. Een zwakker zoeksysteem dwingt het model om meer zoekopdrachten te proberen, meer pagina's te lezen en te bepalen wanneer het bewijs toereikend is.

Het team bouwde drie omgevingen. General Web trainde de agent om bewijs uit verschillende bronnen met elkaar te verbinden. Finance maakte gebruik van lange financiële documenten. Science vroeg om het samenbrengen van onderzoeksresultaten. DR Tulu 2 begon vanaf Qwen3.5-4B en werd via reinforcement learning achtereenvolgens in deze omgevingen getraind.

Anders dan bij verschillende open onderzoeksagents maakte het proces geen gebruik van supervised finetuning op antwoorden van een leraarmodel en evenmin van distillatie vanuit een groter model. Elke omgeving bood twee hulpmiddelen. Search gaf fragmenten terug uit tien resultaten. Webterminal haalde volledige pagina's op en liet de agent die onderzoeken met gewone opdrachtregelprogramma's zoals `grep` en `head`.

De opzet ondersteunde een contextvenster van 128.000 tokens en tot wel 150 toolaanroepen per poging. Eerdere open agents trainden doorgaans met contexten van 16.000 tot 64.000 tokens en stonden volgens de vergelijking van Ai2 soms maar tien toolaanroepen toe.

## De kosten verschoven van zoekopdrachten naar voorbereiding

Ai2 meldt dat het bouwen en gebruiken van de gesimuleerde omgevingen 17,52 dollar aan kosten voor zoek-API's vergde, tegenover 4.548 dollar voor een vergelijkbare training op het live web. De zoekopdrachten tijdens de training draaiden daarna lokaal. De gemiddelde wachttijd voor zoekopdrachten daalde van 186 seconden naar 0,8 seconden.

Die besparing maakt de omgeving niet gratis. Documenten moeten worden verzameld, geïndexeerd en opgeslagen. Een krachtig model genereert de vragen en beoordelingsschema's. De training vraagt nog steeds rekentijd op accelerators. De vergelijking isoleert de terugkerende rekening voor zoekopdrachten en de vertraging die deze veroorzaakt bij lange agentuitvoeringen.

Lokale omgevingen veranderen ook waar onderzoekers grip op hebben. Ze kunnen de documenten inspecteren die een beloning opleverden, de zoekresultaten van een agent reproduceren en gespecialiseerde verzamelingen samenstellen. Ai2 meldt dat al 100 gegenereerde vragen de prestaties in een nieuw onderzoeksdomein verbeterden.

Controle brengt een ander risico met zich mee. Een agent kan de eigenaardigheden van de simulator aanleren in plaats van een algemene onderzoeksstrategie. De centrale test was daarom of een model dat getraind is op lokaal zoeken met BM25 ook op het live web uit de voeten kan.

## Het model maakte de overstap in de tests van Ai2

Ai2 trainde vergelijkbare agents op dezelfde vragen met gesimuleerd en live zoeken. Na 200 updates scoorde de gesimuleerde agent 37,3 op BrowseComp, tegenover 34,4 bij training op het live web. Op FinSearchComp scoorde hij 53,5 tegenover 49,1, en op FrontierScience-Research 23,7 tegenover 22,7. Gemiddeld over de drie tests behaalde het gesimuleerde model 38,2 bij evaluatie op het live web, vergeleken met 35,4 voor de agent die op het live web was getraind.

De auteurs omschrijven dat resultaat als geen waargenomen kloof tussen de simulatie en de echte omgeving. Dat is smaller dan een algemene claim dat synthetische oefening altijd overdraagbaar is. Hetzelfde team koos de omgevingen, voerde de training uit en evalueerde drie benchmarks. Het resultaat is niet onafhankelijk gerepliceerd.

Over een bredere set van tien benchmarks meldt Ai2 een gemiddelde score van 49,3 voor DR Tulu 2. Het startmodel scoorde 30,8. Tongyi DeepResearch met een aparte paginasamenvatter scoorde 39,6, waarmee het nieuwe model 9,7 punten voorlag. Op BrowseComp-Plus bleef Tongyi nipt voor, met 53,6 tegenover 53,1.

De omvang maakt de vergelijking interessant. DR Tulu 2 heeft 4 miljard parameters. Ai2 meldt 49,3 voor Qwen3.5-397B-A17B met 397 miljard parameters in dezelfde tabel, een verschil van 0,9 punten. Een gesloten systeem blijft aan kop: GPT-6.1 Sol scoorde 65,7 over negen zoekbenchmarks, tegenover 48,8 voor DR Tulu 2.

Dat zijn de metingen van Ai2. Sommige referentiemodellen gebruiken een paginasamenvatter met 30 miljard parameters die 2,0 tot 11,7 punten kan toevoegen. Prijsvergelijkingen gaan uit van prompts uit de cache en rekenen voor nagetrainde agents dezelfde prijs als voor hun basismodellen. De vrijgegeven bestanden maken de claims controleerbaar, maar reproductie zal moeten uitwijzen hoeveel ervan te danken is aan het model, de omgevingen en de evaluatieopzet.

## Een trainingsomgeving wordt een product

De release behandelt de omgeving als onderdeel van het model. DR-Anything bevat de infrastructuur die pagina's verzamelt, taken aanmaakt, beoordelingscriteria opstelt en zoekopdrachten afhandelt. Ontwikkelaars kunnen de verzamelingen van Ai2 vervangen door hun eigen financiële, wetenschappelijke of interne documenten en vervolgens een agent trainen op vragen die die verzameling kan ondersteunen.

Die aanpak lijkt op simulatie in de robotica en gegenereerde repositories voor programmeeragents. Het model leert in een wereld die onderzoekers kunnen terugzetten, inspecteren en reproduceren voordat het de minder gecontroleerde wereld betreedt waarin het moet werken. Het waardevolle resultaat is daarom meer dan één 4B-checkpoint. Het is een methode om oefenmateriaal te vervaardigen zonder voor elke live interactie te betalen.

De vraag over capibara's eindigde als een eigen kleine omgeving: 73 extra webpagina's, elf gesimuleerde zoekopdrachten en een beoordelingsschema opgebouwd uit het bewijs. Toen de volgende agent daarvan begon te leren, volgde er geen rekening voor live zoekopdrachten.

## Referenties

- Ai2. (2026). *Introducing DR Tulu 2: An Open Deep Research Agent Trained in Diverse Simulated Environments*. https://allenai.org/blog/dr-tulu2

- Ai2. (2026). *DR Tulu 2 Code and Training Infrastructure*. https://github.com/allenai/dr-tulu

- Ai2. (2026). *DR-Tulu2-4B Model Card*. https://huggingface.co/allenai/DR-Tulu2-4B

- Robertson, S., & Zaragoza, H. (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*. https://doi.org/10.1561/1500000019
