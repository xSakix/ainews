+++
title = "Het model kende Minecraft, maar koos voor de echte wereld"
slug = "het-model-kende-minecraft-maar-koos-voor-de-echte-wereld"
description = "Zes multimodale modellen konden Minecraft benoemen en de spelregels opnoemen, maar bij kale schermafbeeldingen antwoordden ze met natuurkunde uit de echte wereld. Een nieuwe benchmark maakt onderscheid tussen het kennen van een wereld en het kiezen van de regels die er gelden."
tags = ["models", "research"]
date = 2026-11-28T04:05:30+01:00
draft = false
+++

Mara plaatste een sneeuwblok naast lava en wachtte af. De witte kubus bleef gewoon liggen, want in Minecraft smelt dat blok niet. Ze stuurde een schermafbeelding naar het model zonder de naam van het spel te noemen. Het antwoord kwam terug alsof de pixels een winterse weg toonden: de sneeuw zou smelten.

*De scènes aan het begin en het einde van dit artikel zijn illustraties; de personen erin zijn verzonnen.*

Een nieuwe preprint noemt deze fout wereldselectie. Jianxin Gao, Bohan Chen, Runze Li en Qi Zhang testten zes multimodale taalmodellen op 1.240 vragen waarvan de uitkomsten binnen game-engines werden geverifieerd. De modellen konden de regels opnoemen, de spellen herkennen en vaak aangeven dat een vraag over het spel ging. Wanneer echter alleen een afbeelding aangaf welke wereld gold, vielen ze vaak terug op de natuurkunde uit de echte wereld.

Dat verschil is ook buiten videogames van belang. Modellen beoordelen steeds vaker gegenereerde video, bedienen software en sturen agents aan in omgevingen waar andere regels gelden dan in het dagelijks leven. Een benchmark die de omgeving bij naam noemt, meet mogelijk wel of een model de regels ervan kent. Zo'n test mist echter mogelijk of het model die regels ook kiest wanneer het alleen een ongelabelde scène te zien krijgt.

## Drie versies van dezelfde regel

De onderzoekers bouwden RuleCraft rond 155 regels uit Minecraft. Elke regel koppelt een scène en een handeling aan de uitkomst die een ongewijzigde gameserver oplevert. Vijfennegentig regels vormen de hoofdset. Zestig moeilijkere regels richten zich op processen die het spel niet simuleert, zoals weersinvloeden die een bouwwerk na verloop van tijd veranderen.

Elke regel komt in drie varianten voor. Een tekstvraag vraagt wat Minecraft doet. Een vraag met een benoemde afbeelding toont de scène en noemt het spel bij naam. Een vraag met een kale afbeelding toont dezelfde scène zonder de wereld te noemen. Die opzet scheidt drie stappen die gewone visuele benchmarks vaak door elkaar halen: een regel kennen, een scène waarnemen en het regelstelsel kiezen dat er geldt.

De benchmark maakt ook onderscheid tussen conflictregels en consistente regels. Bij een conflictregel leiden het spel en de werkelijkheid tot verschillende uitkomsten. Een blok kan blijven zweven nadat de ondersteuning verdwijnt, of houten planken kunnen naast een kampvuur onveranderd blijven. Bij een consistente regel geven beide werelden dezelfde uitkomst. Als een model simpelweg elke vraag met gamelogica zou beantwoorden, zouden de prestaties op die controlevragen die sluiproute aan het licht brengen.

De zes modellen wisten ruim voldoende over Minecraft. Op de vraag uit welk spel een afbeelding kwam, noemden ze Minecraft bij 93 tot 100 procent van de beelden. Ze konden de regels in tekst beantwoorden en gaven meestal het juiste antwoord wanneer de prompt het spel noemde. De fout trad op zodra de afbeelding zelfstandig de wereld moest aanwijzen.

## De werkelijkheid werd de standaardkeuze

Bij conflictregels in de hoofdset verhoogde het noemen van Minecraft de nauwkeurigheid met 8,2 tot 19,8 procentpunt over de zes modellen. In de moeilijke set liep die winst op van 33,8 tot 52,7 procentpunt. De grootste verschillen deden zich voor bij passieve scènes waarin het spel iets onveranderd laat, terwijl tijd, weer of hitte het in de werkelijkheid zouden veranderen.

De foute antwoorden waren niet willekeurig. De modellen kozen voor de uitkomst uit de echte wereld. In hun redeneerstappen konden ze de relevante Minecraft-regel benoemen en toch afsluiten met gewone natuurkunde. Ook wanneer expliciet om redeneren werd gevraagd, verdween dat patroon niet. Hetzelfde algemene effect deed zich voor in kleinere tests met Terraria en Stardew Valley.

Dit verschilt van een eenvoudiger conflict tussen beeldherkenning en opgeslagen kennis. Eerder onderzoek van An Vo en collega's paste bekende visuele onderwerpen aan, zoals het toevoegen van een vierde streep aan een Adidas-achtig logo, en stelde vast dat voorkennis modellen richting het verwachte beeld trok. Hun modellen scoorden gemiddeld 17,05 procent op teltaken over zeven domeinen, terwijl het verwijderen van contextuele achtergronden de nauwkeurigheid met 21,09 procentpunt verbeterde. Daar wekte een herkenbaar signaal de verkeerde aanname op.

RuleCraft haalt die directe tegenspraak weg. De schermafbeelding geeft Minecraft getrouw weer. Het model herkent Minecraft en kent de natuurkunde van het spel. Geen enkele zin in de prompt geeft een onjuiste regel. De ontbrekende stap is de koppeling tussen de herkende scène en de regels die het antwoord moeten bepalen.

## Eén zin veranderde welke wereld gold

De onderzoekers testten een kleine ingreep. Ze voegden één neutrale instructie toe zonder Minecraft te noemen: pas de regels toe van de getoonde wereld. Die ene zin dichtte een groot deel van het gat. Het bij naam noemen van het spel dichtte het grootste deel ervan.

Die uitkomst is nuttig omdat ze de fout afbakent. Uitgebreider stapsgewijs redeneren hielp niet betrouwbaar. Een prompt die wereldselectie expliciet onderdeel maakte van de taak, deed dat wel. Het model had geen nieuwe database met regels nodig, maar een aanwijzing om de regels te gebruiken die het al bezat.

Het onderzoek keek ook naar de interne werking van twee open modellen. De auteurs stelden vast dat het herkennen van het spel en het bepalen van het antwoord in verschillende fasen ontstaan. Een richting gebaseerd op het verschil tussen de interne toestanden bij een benoemde en een kale afbeelding kon één model richting game-antwoorden sturen, maar schaadde ook de prestaties op consistente regels, zodat de gebalanceerde nauwkeurigheid niet verbeterde. De ingreep werkte als een brede voorkeur voor gamelogica in plaats van als een gerichte reparatie.

Dat onderscheid beperkt wat het resultaat kan aantonen. RuleCraft omvat drie videogames, waarbij het grootste deel van de gegevens uit Minecraft komt. De vragen brengen scènes terug tot uitkomsten die door een game-engine te verifiëren zijn. Een model dat die vragen goed beantwoordt, kan nog steeds falen in een simulator met verborgen toestanden, lange voorgeschiedenissen of handelingen die de omgeving veranderen. Het onderzoek meet één stap tussen waarneming en actie, niet volledige spelvaardigheid.

## Benchmarks kunnen indirect de antwoordsleutel meegeven

Eerdere gamebenchmarks vertellen een model vaak welk spel het speelt. PhysGame test bijvoorbeeld of videomodellen schendingen van het fysieke gezond verstand herkennen in 880 gameplayclips op het gebied van mechanica, kinematica, optica en materialen. Die benchmark is ontworpen om fouten in het spel op te sporen, waardoor het noemen en inkaderen van het spel bij de taak horen.

RuleCraft stelt een andere vraag. Als de prompt Minecraft benoemt, levert die precies de aanwijzing aan die de benchmark wil testen. Het onderzoek meldt verschillen van 40 tot 63 procentpunt op moeilijke passieve regels tussen een benoemde wereld en een kale afbeelding. Een hoge score in de benoemde variant kan daarom wel kennis aantonen, maar niet dat het model die kennis ook toepast op onbewerkt beeldmateriaal.

Dat heeft gevolgen voor evaluatiesystemen die modellen als beoordelaar inzetten. Een systeem kan een gegenereerde video bekijken en een zwevend blok als natuurkundig onmogelijk aanmerken, zelfs wanneer dat gedrag in het bedoelde spel juist klopt. Hetzelfde soort fout kan optreden in elke omgeving waarvan de regels afwijken van de standaardaannames van het model: een simulator, een software-interface of een fictieve wereld.

De auteurs geven de vragen, enginescripts en modelantwoorden vrij. Daarmee wordt het onderscheid toetsbaar in plaats van filosofisch. Een ontwikkelaar kan de tekstvariant en de varianten met benoemde en kale afbeeldingen met elkaar vergelijken, vervolgens de neutrale instructie voor wereldselectie toevoegen en zien welk deel van het gat overblijft.

Mara stuurde de schermafbeelding opnieuw met één extra regel: pas de regels toe van de getoonde wereld. Deze keer liet het model het sneeuwblok naast de lava liggen. De pixels waren niet veranderd. De zin had het model verteld welke werkelijkheid het moest gebruiken.

## Referenties

- Cao, M., Tang, H., Zhao, H., et al. (2024). *PhysGame: Uncovering Physical Commonsense Violations in Gameplay Videos*. https://arxiv.org/abs/2412.01800
- Gao, J., Chen, B., Li, R., & Zhang, Q. (2026). *Multimodal LLMs Know the Game but Assume the Real World*. https://arxiv.org/abs/2611.28745
- Vo, A., Nguyen, K.-N., Taesiri, M. R., Dang, V. T., Nguyen, A. T., & Kim, D. (2025). *Vision Language Models are Biased*. https://arxiv.org/abs/2505.23941
