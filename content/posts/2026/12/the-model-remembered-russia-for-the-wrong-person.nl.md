+++
title = "Het model onthield Rusland en antwoordde voor de verkeerde persoon"
slug = "model-onthield-rusland-en-antwoordde-voor-verkeerde-persoon"
description = "Door het land van één persoon aan te passen gaven negen van de tien taalmodellen de nieuwe hoofdstad voor een andere persoon van wie het oude land ongewijzigd bleef. Het onderzoek herleidde de fout tot een schaars routeringscircuit: de tweede herinnering bleef intact, maar het model las uit de eerste."
tags = ["research", "models"]
date = 2026-12-08T04:10:51+01:00
draft = false
+++

Een promovendus schrijft twee namen op een whiteboard en trekt vanuit beide een pijl naar Rusland. Voor allebei antwoordt het model Moskou. De onderzoeker veegt Amanda's pijl uit, richt die binnen het netwerk op Frankrijk en laat de lijn van Ivy ongemoeid. Wanneer naar Ivy wordt gevraagd, zegt het model Parijs.

*De scènes aan het begin en het einde van dit artikel zijn illustraties; de personen erin zijn verzonnen.*

De aanpassing betrof Amanda. Het land van Ivy was in het netwerk nog steeds Rusland. Toch antwoordden negen van de tien modellen met open gewichten (open-weight modellen) voor de verkeerde persoon, volgens een preprint van YuJie Huang, WenWu He en Zhuo-Xu Cui. Hun experimenten leggen een fout bloot die gewone nauwkeurigheidstests niet zien: wanneer twee entiteiten één antwoord delen, kan een model beide vragen via dezelfde bron leiden en correct lijken totdat één feit verandert.

## Juiste antwoorden verborgen de gedeelde bron

De onderzoekers testten tien op instructies afgestemde modellen uit de families Qwen3, Gemma3, Qwen2.5 en de hybride Qwen3.5-familie, variërend van 4 miljard tot 32 miljard parameters. Hun eenvoudigste prompts bevatten twee personen met hetzelfde land, gevolgd door een vraag naar de hoofdstad van één persoon.

Vóór een aanpassing is Moskou juist voor zowel Amanda als Ivy. Een beoordelaar ziet het juiste woord, maar kan niet zien welke zin dat woord leverde. Het model kan twee onafhankelijke associaties bewaren, of het kan de herhaalde waarde als één bron behandelen en beide personen daarnaar verwijzen.

Het team legde die verborgen keuze bloot door de interne representatie van alleen het land van de eerste persoon te vervangen. Over een apart gehouden testset leidde de ingreep tot 1.153 overslagfouten tussen personen. Negen modellen gaven de nieuwe hoofdstad van de eerste persoon voor de ongewijzigde tweede persoon. In 99,1 procent van die fouten stond de aangepaste persoon als eerste in de prompt.

Dat volgorde-effect was van belang. Het suggereerde dat het model meer deed dan een nieuwe waarde verspreiden via nabijgelegen activaties. Iets in de oorspronkelijke voorwaartse doorloop (forward pass) had de latere persoon gemarkeerd als iemand die de bron van de eerdere persoon deelt.

## De herinnering bleef behouden terwijl het ophalen verschoof

De auteurs noemen het mechanisme Shared-Source Pointer Retrieval. Het bestaat uit twee fasen, gescheiden over het netwerk.

Vroege attention heads (aandachtskoppen) vergelijken de twee uitspraken terwijl beide nog hetzelfde land bevatten. Deze aandachtskoppen schrijven een signaal voor een gedeelde bron op de latere persoon. Na de aanpassing leest een andere groep late aandachtskoppen dat signaal wanneer het model bij de vraag aankomt. Die aandachtskoppen sturen de vraag naar de waarde uit de eerdere zin.

De late fase is schaars. Afhankelijk van het model droegen acht tot 20 softmax-aandachtskoppen het grootste deel van het effect. Samen werkten ze in een driedimensionale positionele deelruimte die zinsposities representeerde. Het omkeren van de stuurrichting deed meer dan de test herstellen: het verwisselde antwoorden van personen met verschillende landen in maar liefst 99,5 procent van de paren.

Het sterkste bewijs kwam uit de ongewijzigde herinnering. Een probe per laag stelde vast dat Ivy's eigen landrepresentatie tot in de laatste laag Rusland bleef in 97,8 procent van de overslaggevallen. Het model had het feit niet gewist. Het had bij het genereren van het antwoord de verkeerde bron geselecteerd.

Dat onderscheid scheidt opslag van gebruik. Een model kan de benodigde informatie bevatten en toch falen omdat het ophaalpad ergens anders heen wijst. Een test die alleen naar de uitvoer kijkt, kan niet vaststellen welk onderdeel het liet afweten.

## Twee ingrepen splitsen het circuit

De onderzoekers testten de vroege en late fase afzonderlijk. Het blokkeren van de vroege verwijzingskoppen vóór de aanpassing voorkwam 1.111 van de 1.153 overslagfouten in de apart gehouden testset, een herstelpercentage van 96,4 procent. Het blokkeren van een vergelijkbaar pad alleen in de late fase herstelde 18,3 procent.

Vervolgens stuurden ze de uiteindelijke vraag via vier vaste vectoren in de driedimensionale zinspositieruimte. Die ingreep herstelde tot 100 procent van de synthetische fouten. Dezelfde vectoren konden een antwoord bewust naar de andere zin omleiden, wat causaal bewijs leverde dat de deelruimte de bronselectie aanstuurde in plaats van er slechts mee samen te hangen.

De proefopzet hield het ontdekken van het circuit gescheiden van de evaluatie. Een kalibratiegroep legde de opmaak en de laag vast waarin feiten werden weggeschreven. Een ontwikkelgroep selecteerde aandachtskoppen en berekende de positionele ruimte. De onderzoekers bevroren die keuzes voordat ze een gebalanceerde set van 400 paren met 800 namen evalueerden die niet in de eerdere groepen voorkwamen.

De twee fasen vielen ook uiteen bij verschillende bewerkingsmethoden. Methoden die modelgewichten aanpassen, zoals ROME, MEMIT en AlphaEdit, behielden de geometrie van twee zinnen, waardoor late sturing effectief bleef. Een three-shot in-contextbewerking voegde een derde zin toe en verschoof de posities; de vaste late vectoren herstelden toen nog maar 7,2 procent van de fouten, terwijl de positieonafhankelijke vroege ingreep de sterkere werd.

## De fout deed zich voor bij meerdere bewerkingsmethoden

ROME toonde aan dat een feitelijke associatie in een transformer kon worden gewijzigd via een update van rang 1 aan een feedforwardmodule in een tussenlaag. MEMIT breidde die aanpak uit naar duizenden associaties. AlphaEdit beperkte updates later tot een nulruimte die bedoeld was om niet-gerelateerde kennis te behouden.

Het nieuwe onderzoek laat niet zien dat die methoden het naastgelegen feit simpelweg vernietigden. Het toont een andere fout: de representatie van het naastgelegen feit kan intact blijven terwijl de context het ophalen via de aangepaste entiteit leidt. Het bevroren circuit bleek overdraagbaar over ROME, MEMIT, AlphaEdit, contrastive activation addition, in-context kennisbewerking en gewone updates in natuurlijke taal.

De auteurs testten ook echte personen uit aanpassingen van staatsburgerschap in CounterFact. Geïsoleerde partners uit hetzelfde land vertoonden zelden overslag. Wanneer beide personen samen werden genoemd zonder het landwoord te herhalen, steeg de overslag naar tussen de 31,5 en 34,5 procent, meer dan het dubbele van het percentage bij paren uit verschillende landen. Late sturing verminderde die fouten met 37,1 tot 52,7 procent over 1.755 aanpassingen zonder bronverlies te veroorzaken.

De reikwijdte blijft smal. Het artikel onderzoekt prompts van land naar hoofdstad, staatsburgerschapsparen en modellen van maximaal 32 miljard parameters. De vaste stuurvectoren hangen af van een korte zinsgeometrie en moeten opnieuw worden geïndexeerd wanneer die geometrie verandert. Dialogen met meerdere relaties, grotere modellen en open tekstgeneratie blijven ongetest.

## Een fout antwoord kan samengaan met het juiste feit

Kennisbewerking wordt vaak beoordeeld op werkzaamheid, generalisatie en specificiteit. Het aangepaste antwoord moet veranderen, de wijziging moet een parafrase doorstaan en niet-gerelateerde antwoorden moeten onveranderd blijven. Ophalen via een gedeelde bron voegt daar een vraag aan toe: wanneer twee feiten toevallig overeenkomen, houdt het model dan bij welke entiteit bij welk feit hoort?

Het antwoord uit het onderzoek is ongemakkelijk omdat het oorspronkelijke gedrag foutloos lijkt. Vóór de ingreep leidt elke route naar Moskou. De vergissing wordt pas zichtbaar nadat de twee bronnen niet langer overeenkomen.

Terug bij het whiteboard zet de onderzoeker een klein kruis door de gedeelde verwijzing. Amanda's aangepaste pijl eindigt nog steeds bij Frankrijk. De lijn van Ivy eindigt nog steeds bij Rusland. Het model antwoordt nu Parijs voor de een en Moskou voor de ander.

## Referenties

- Fang, J., Jiang, H., Wang, K., et al. (2024). *AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models*. https://arxiv.org/abs/2410.02355
- Huang, Y., He, W., & Cui, Z. (2026). *Right Fact, Wrong Person: Tracing Shared-Source Retrieval Across Model Scales and Architectures*. https://arxiv.org/abs/2612.01038
- Meng, K., Andonian, A., Belinkov, Y., & Bau, D. (2022). *Locating and Editing Factual Associations in GPT*. https://arxiv.org/abs/2202.05262
- Meng, K., Sen Sharma, A., Andonian, A., et al. (2023). *Mass-Editing Memory in a Transformer*. https://arxiv.org/abs/2210.07229
