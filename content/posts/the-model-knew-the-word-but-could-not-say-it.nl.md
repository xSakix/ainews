+++
title = "Het model kende het woord, maar kwam er niet op"
slug = "het-model-kende-het-woord-maar-kwam-er-niet-op"
description = "In een tweetalig onderzoek herkenden taalmodellen vaak woorden die ze na herhaalde pogingen niet zelf konden noemen. Eén beginletter hielp ze op veel van die woorden, maar uit hun eigen beschrijving van het probleem viel het onderscheid niet op te maken."
tags = ["research", "models"]
date = 2026-11-30T04:15:00+01:00
draft = false
+++

Eenentwintig keer las Qwen2.5-72B de definitie van de opvatting dat landen hun internationale betrekkingen zelfstandig moeten regelen, zonder samen te werken. Eenentwintig keer antwoordde het “isolationism”. Het gezochte Engelse woord was “unilateralism”.

Toch koos het model voor “unilateralism” toen onderzoekers het woord tussen vier opties zetten en de volgorde wisselden. Gaven ze de eerste letter, *u*, dan noemde het model het gezochte woord in alle 20 nieuwe pogingen. Bij nieuwe pogingen zonder letter lukte het geen enkele keer. Met een verkeerde beginletter evenmin.

Het voorbeeld komt uit *Knowing Without Naming*, een studie van Yuhan Xia, Jinming Zhang, Yucheng Lin, Yunfei Long en Massimo Poesio. Hun resultaten laten twee verschillen zien: tussen woorden herkennen en ze zelf noemen, en tussen de signalen die een model berekent en wat het over zijn eigen falen kan zeggen. Het artikel is geaccepteerd voor Findings of EACL 2027. De auteurs hebben hun gegevens en code gepubliceerd.

## Een test met woorden waarop het model niet kwam

De onderzoekers maakten 2.406 Engelstalige en Chinese opgaven waarin een definitie naar een woord verwees. Ze verwijderden eigennamen en controleerden de definities op dubbelzinnigheid. Zes modellen met open gewichten die op instructies waren getraind, kregen vervolgens telkens in een nieuwe context een reeks taken: het woord bij een definitie noemen, inschatten of ze het zouden herkennen, het uit vier opties kiezen, na een mislukte poging aangeven of ze een deel van het woord konden achterhalen, hun eigen toestand beschrijven en een gegeven woord definiëren.

Bij het benoemen kreeg elk model 21 kansen: één antwoord waarbij het telkens de waarschijnlijkste volgende token koos en 20 antwoorden via steekproeftrekking. Van een “strikte mislukking” was sprake als er geen enkel aanvaardbaar antwoord verscheen. Dat is een praktische grens en bewijst niet dat het model het doelwoord een kans van nul toekende. Ook zonder treffer bij 20 steekproeven ligt de eenzijdige bovengrens van het 95-procentbetrouwbaarheidsinterval voor de trefkans per poging nog rond 14 procent, merken de auteurs op.

Strikte mislukkingen kwamen vaak voor. Afhankelijk van het model ging het om 15 tot 29 procent van de Engelse opgaven en 57 tot 72 procent van de moeilijkere Chinese reeks. Bij de herkenningstest verscheen het doelwoord naast drie afleiders, steeds op een van vier verschillende posities. Koos het model minstens drie keer goed, dan telde de mislukking als een geval met herkenning. Bij hooguit één juist antwoord telde ze als een geval zonder herkenning.

Bij de mislukkingen met een duidelijke herkenningsuitslag waren er in het Engels 11,2 gevallen met herkenning tegenover één zonder. In het Chinees was die verhouding 4,9 tegen één. Een latere proef met 14 modellen uit zeven families leverde dezelfde indeling op. Grotere modellen faalden minder vaak, maar de verhouding tussen wel en niet herkennen nam niet stelselmatig toe met de modelgrootte.

## Herkenning alleen zei niet genoeg

Een meerkeuzetoets kan de kennis van een model overschatten. Het kan de definitie naast de vier zichtbare opties leggen en de beste kiezen, ook zonder een voorstelling van het doelwoord die het zelfstandig kan oproepen. Xia en collega’s gebruikten herkenning daarom als eerste selectie, zonder er al een diagnose aan te verbinden.

Ze vervingen het doelwoord door het onjuiste alternatief dat het beste bij de definitie paste en maten hoe vaak het model daarvoor koos. Dat gebeurde in 27,6 tot 41,2 procent van de gevallen. Toen het doelwoord terugkeerde, steeg het aandeel dat dit koos met 48 tot 61 procentpunt in het Engels en 48 tot 54 procentpunt in het Chinees. Moeilijker tegenvoorbeelden en controles waarbij het model omgekeerd een woord moest definiëren, verkleinden de oorspronkelijke verhoudingen. Bij de strengste combinatie sloeg de uitkomst voor het Chinees zelfs om. De auteurs vermelden dit uitdrukkelijk als grens aan hun bevinding.

De studie trekt ook een vergelijking met onderzoek naar het verschijnsel dat een woord op het puntje van de tong ligt. In de klassieke experimenten van Roger Brown en David McNeill wisten mensen die niet op een woord konden komen soms wel de beginletter, de lengte bij benadering of het klankpatroon. Endel Tulving en Zena Pearlstone maakten later onderscheid tussen wat in het geheugen beschikbaar is en wat iemand zonder hulp kan oproepen. De nieuwe studie neemt dat meetbare onderscheid over. Ze beweert niet dat een model hetzelfde ervaart als iemand die naar een naam zoekt.

## Eén letter veranderde de uitkomst

Bij de overtuigendste test verdwenen de antwoordopties. Na een strikte mislukking gaven de onderzoekers de eerste letter van het Engelse woord of het eerste Chinese teken en stelden ze de vraag opnieuw. Ze vergeleken dat met een herhaling met dezelfde prompt en hetzelfde aantal van 20 steekproeven, maar zonder aanwijzing.

Bij de herhaling zonder hulp verscheen 11,2 procent van de Engelse doelwoorden alsnog. Met de juiste beginletter werd dat 61,6 procent, een winst van 50,3 procentpunt. In het Chinees ging het van 4,5 naar 34,3 procent, een winst van 29,8 procentpunt. De stijging was te zien bij alle 12 combinaties van model en taal. Met een verkeerde beginletter of een verkeerd beginteken presteerden de modellen slechter dan zonder hulp. Het effect hing dus af van de vorm van het gezochte woord.

Vervolgens gebruikten de onderzoekers hetzelfde soort aanwijzing voor verzonnen tekenreeksen, eerder vastgelegde verkeerde woorden en het doelwoord zelf. De modellen produceerden geen van de 1.600 Engelse pseudowoorden en één van de 1.596 Chinese. Soms noemden ze wel een bestaand woord dat als afleider diende. Als beide antwoorden op dezelfde manier werden beoordeeld bij dezelfde opgaven, produceerden ze het doelwoord in het Engels echter 2,0 tot 2,9 keer zo vaak en in het Chinees 1,6 tot 2,0 keer zo vaak.

De controles beperken het aantal mogelijke verklaringen, maar geven geen uitsluitsel. De aanwijzing kan een opgeslagen woord oproepen of het zoeken in de opgeslagen woordenschat beperken totdat het model een woord vindt dat zowel bij de definitie als bij de gegeven vorm past. Beide verklaringen voorspellen dat er vrijwel geen pseudowoorden verschijnen. In een Engelse vergelijking waarin doelwoord en afleider even goed bij de definitie pasten, had het doelwoord nog steeds een voorsprong van 28,9 procentpunt. Die vergelijking berustte echter op 44 opgaven en had een breed interval. De Chinese vergelijking leverde geen verschil op.

## Het model beschreef zijn toestand niet betrouwbaar

De onderzoekers vroegen de modellen ook of het woord op het puntje van hun tong lag of dat ze het niet kenden. Als die antwoorden het gedragsverschil zichtbaar maakten, zou het eerste antwoord vaker moeten voorkomen bij mislukkingen waarbij het model het woord wel herkende.

Dat gebeurde niet. Werd de vraag binnen dezelfde mislukte poging gesteld, dan bedroeg de gezamenlijke oddsratio 1,06, met een interval van 0,75 tot 1,50. Een analyse in een nieuwe context met meer modellen gaf een oddsratio van 0,90, met een interval van 0,74 tot 1,09. Hoe vaak modellen zo’n toestand rapporteerden verschilde tussen families met meer dan een factor honderd, terwijl het aantal gevallen van herkenning veel minder uiteenliep. Volgens de auteurs zegt de manier van rapporteren vooral iets over de modelfamilie en weinig over de aard van de mislukking.

Andere signalen bevatten meer informatie. De entropie van kandidaat-antwoorden, de geschatte kans die een model aan de juistheid van zijn eigen antwoord toekende, een meetinstrument dat op verborgen toestanden was getraind en een voorspelling op tokenniveau van latere herkenning maakten allemaal tot op zekere hoogte onderscheid tussen het al dan niet kunnen noemen van een woord. Een mondelinge zekerheidsscore van nul tot 100 presteerde op kansniveau. Twee bruikbare signalen, de meting van verborgen toestanden en de herkenningsschatting op tokenniveau, waren al beschikbaar voordat het model het doelwoord produceerde.

Dit bewijst geen zelfkennis. In het Chinees werkte een eenvoudige voorspelling op basis van de moeilijkheid van de opgave beter dan elk meetinstrument voor verborgen toestanden. Overeenstemming tussen de andere modellen voorspelde bovendien meer dan welk meetinstrument ook. De auteurs zien hier mogelijke metingen voor gebruik in de praktijk, geen bewijs van introspectie.

## Wat het experiment openlaat

De resultaten gelden voor het oproepen van afzonderlijke woorden bij definities in twee talen. De modellen hadden open gewichten. De meeste causale proeven gebruikten de zes systemen uit de reeksen Qwen 2.5 en Llama 3.1, terwijl de bredere inventarisatie 14 modellen omvatte. De keuze van afleiders, de beoordeling van aanvaardbare antwoorden en de vraag of een definitie uniek is, brengen onzekerheid mee. Menselijke beoordelaars waren het in hoge mate met de automatische beoordeling eens over synoniemen en parafrases, maar veel minder over de vraag of een definitie slechts één antwoord toeliet.

Het verschil tussen de talen kan niet alleen aan de taal worden toegeschreven. De Engelse en Chinese gegevens verschillen in moeilijkheid, frequentiematen en taalregister. Een eerste Chinees teken geeft bovendien meer informatie dan een eerste Engelse letter. De auteurs zien het Chinees als een grensgeval en niet als een zuivere herhaling van de Engelse proef. Ook ontbreekt een groep mensen die dezelfde opgaven maakte. Zo’n vergelijking zou normen voor de bekendheid van de woorden en een andere proefopzet vereisen.

De praktische les is beperkter dan een algemene toets of een model iets “weet”. Als het precieze woord ertoe doet, zegt een model dat zelf beweert het antwoord te kennen weinig. Herkenningstoetsen, aanwijzingen over de woordvorm en signalen die het model berekent, kunnen fouten blootleggen die een uitgesproken zekerheidsoordeel mist. Ook waarschuwt de uitkomst ervoor één mislukte poging als bewijs te zien dat de informatie ontbreekt.

In het openingsvoorbeeld paste het gedragsverschil in één teken. De definitie had al 21 keer “isolationism” opgeleverd. Bij de volgende reeks voegden de onderzoekers een *u* toe en verscheen “unilateralism” 20 keer.

## Referenties

- Brown, R., & McNeill, D. (1966). *The “Tip of the Tongue” Phenomenon*. https://doi.org/10.1016/S0022-5371(66)80040-3
- Levelt, W. J. M., Roelofs, A., & Meyer, A. S. (1999). *A Theory of Lexical Access in Speech Production*. https://doi.org/10.1017/S0140525X99001776
- Sok, K., et al. (2026). *Can Language Models Retrieve the Words They Cannot Generate?* https://arxiv.org/abs/2610.23400
- Tulving, E., & Pearlstone, Z. (1966). *Availability versus Accessibility of Information in Memory for Words*. https://doi.org/10.1016/S0022-5371(66)80048-8
- Xia, Y., Zhang, J., Lin, Y., Long, Y., & Poesio, M. (2026). *Knowing Without Naming: Availability Without Accessibility in Language Models, and the Tip-of-the-Tongue Talk That Misses It*. https://arxiv.org/abs/2611.35380
