+++
title = "Googles introductieprijzen voor Gemini 4 verdubbelen op 1 december"
slug = "gemini-4-introductieprijzen-verdubbelen-op-1-december"
description = "Op 1 december verhoogt Google de catalogusprijzen voor Gemini 4 Carbon en Argon van 2 en 10 naar 4 en 20 dollar per miljoen tokens. Daarmee eindigt het introductietarief na drie weken. Diezelfde week maten gebruikers van Googles programmeeragent Antigravity een onaangekondigde verviervoudiging van het quotaverbruik. Beide veranderingen raken ontwikkelaars die in tokens begroten."
tags = ["business", "tools"]
date = 2026-11-30T03:12:00+01:00
draft = false
+++

Op 26 november voerde een ontwikkelaar die onder de naam mascarenhas publiceert op een machine met Fedora 45 twee keer dezelfde taak uit: één keer met versie 1.5.16 van Googles opdrachtregelagent Antigravity en één keer met versie 1.5.17. Hij gebruikte een aangepaste agent op Gemini 4 Neon en noteerde hoeveel elke uitvoering van zijn weekquotum kostte. In 1.5.16 kwam één procentpunt van het weekquotum overeen met ongeveer 6,00 dollar aan API-gebruik. In 1.5.17 was dat 1,50 dollar. De verhouding was 4,001. Het aantal tokens was vrijwel gelijk: 740 invoer- en 2.441 uitvoertokens in de oude versie, tegenover 737 en 3.066 in de nieuwe. Het gebruik was dus niet toegenomen. De prijs per token wel.

Hij meldde het als een regressie. De volgende dag sloot een beheerder de melding met de woorden: “Dit is de bedoeling, het is geen regressie.” Gesprekken met aangepaste agenten “worden afgerekend als verzoeken aan een aangepaste agent, waarvoor het quotum sneller wordt aangesproken dan bij de standaardagent”, lichtte de beheerder toe. De reactie kreeg ongeveer 520 duimpjes omlaag.

## Het tarief dat op 30 november afloopt

De wijziging in Antigravity gebeurde in stilte. Die op de prijspagina van de Gemini API staat er duidelijk vermeld. Gemini 4 Carbon, Googles krachtigste redeneermodel, kwam op 10 november algemeen beschikbaar voor betalende ontwikkelaars. In het wijzigingsoverzicht van die dag heette de prijs een “introductietarief”: 2,00 dollar per miljoen invoertokens en 10,00 dollar per miljoen uitvoertokens “tot en met 30 november 2026”. De prijspagina vermeldt inmiddels voor Carbon en Gemini 4 Argon wat er daarna gebeurt. Vanaf 1 december kost invoer 4,00 dollar en uitvoer 20,00 dollar. Het kortingstarief voor invoer uit de cache gaat van 0,10 naar 0,20 dollar. Bij Batch en Flex gaan de tarieven van 1 en 5 naar 2 en 10 dollar, bij Priority van 3,60 en 18 naar 7,20 en 36 dollar. Elk tarief verdubbelt.

Twee andere modellen in de familie vallen buiten dat schema. Voor Gemini 4 Neon staat 3 en 15 dollar vermeld en voor Gemini 4 Hydrogen 1,50 en 7,50 dollar, beide zonder einddatum. Vanaf 1 december kosten Carbon en Argon per token dus meer dan Neon. Tot dan toe is de volgorde omgekeerd.

## Wat een token oplevert

Een prijs per token zegt weinig over de uiteindelijke rekening, zoals uit Googles eigen documentatie blijkt. Carbon “verbruikt bij complexe taken per beurt meer denktokens dan Argon”, staat er, en denktokens tellen als uitvoer. De migratiehandleiding adviseert ontwikkelaars die van Argon overstappen het redeneerniveau op de standaardwaarde ‘gemiddeld’ te laten, tenzij de taak om meer vraagt. Toen Google Carbon algemeen beschikbaar maakte, noemde het Argon de “ideale keuze voor het merendeel van de softwareontwikkeling en het kenniswerk”. Carbon zou bedoeld zijn voor taken “die de grenzen van de intelligentie van een model opzoeken”. Google stelt ook dat de kosten per taak op de genoemde benchmarks lager liggen dan bij het op één na best presterende model, van een andere aanbieder. De cijfers komen van Google zelf. Nergens op de pagina staat of ze uitgaan van de introductieprijs.

Voor de berekening maakt dat verschil. Een team dat in november een werklast van Argon naar Carbon verplaatste, betaalde hetzelfde tarief per token, maar verbruikte meer tokens per beurt. Vanaf december komt daar een verdubbeling van het tarief bovenop. Wat beide effecten samen voor een specifieke werklast betekenen, staat noch in de prijslijst noch in de documentatie. Juist dat bedrag heeft een team voor de begroting nodig. Het kan dat alleen achterhalen door de werklast op beide modellen uit te voeren en de meter af te lezen.

## De meter in het product

De discussiedraad over Antigravity laat de andere helft van het probleem zien. Veel ontwikkelaars betalen helemaal niet per token. Ze hebben een abonnement met een weekquotum en een quotum per vijf uur. Hoeveel tokens overeenkomen met één procentpunt wordt niet gepubliceerd. Een verandering in die omrekenfactor is op geen enkele prijspagina af te lezen. Ze valt pas op doordat de meter sneller terugloopt.

Dat beschrijven latere reacties. Eén gebruiker schreef dat het vijfuurquotum in 45 minuten op was in plaats van de gebruikelijke vier à vijf uur. Een ander meldde tien minuten. Verscheidene gebruikers schreven dat de wijziging nergens in de versienotities stond. Een van hen verwees naar een open brief die Google vraagt quotawijzigingen vooraf aan te kondigen. Op een Windows-machine zag een gebruiker een verbruik van ongeveer 1,05 keer het gebruikelijke in plaats van vier keer. Een tester met een Enterprise Plus-project zag op versie 1.5.20 bij aangepaste en standaardagenten hetzelfde quotaverbruik per token. De steekproeven zijn klein. Het effect kan afhangen van abonnement, platform en versie. De beheerder bevestigt dat aangepaste agenten sneller quotum verbruiken, maar noemt geen factor. De 4,00 van mascarenhas is de meting van één persoon met een consumentenabonnement.

De beheerder adviseerde de optie `--agent` weg te laten en de instructies in AGENTS.md, GEMINI.md of in skills te zetten. Die uitwijkmogelijkheid bestaat alleen doordat het tarief van de standaardagent gelijk bleef. De functie veranderde niet, de prijs ervan wel.

## Twee manieren waarop een prijs verandert

Samen laten beide gebeurtenissen zien hoe de kosten van ontwikkelaars in deze markt kunnen veranderen. De ene wijziging staat weken vooraf op een prijspagina, met een datum en de naam van het product. Het is de eerlijkste van de twee, maar ze treft wel een team dat bij het lage tarief een werkproces heeft ingericht. De andere wijziging zit als vermenigvuldigingsfactor in een programma. Iemand met een spreadsheet ontdekte haar, een beheerder bevestigde haar achteraf en volgens de discussiedraad ontbrak ze in de versienotities.

Geen van beide is ongebruikelijk. Introductieprijzen dienen om gebruik aan te trekken en het staat een aanbieder vrij ze op de aangekondigde datum te beëindigen. Een rekening die stijgt door hoger verbruik is iets anders dan een rekening die stijgt doordat de aanbieder het tarief wijzigt. Een abonnee heeft geen instrument om die oorzaken uit elkaar te houden. Een gebruiker vroeg in de discussie hoe iemand een begroting moet maken als de tokenprijs zonder waarschuwing kan veranderen. De eerste prijs verdubbelt op 1 december, een datum die Google vooraf heeft vastgelegd. De tweede kan opnieuw veranderen zonder dat er ook maar een datum bij staat.

## Referenties

- Google. (2026). *Gemini Developer API pricing*. https://ai.google.dev/gemini-api/docs/pricing
- Google. (2026). *Gemini API changelog*. https://ai.google.dev/gemini-api/docs/changelog
- Google. (2026). *What's new in Gemini 4 Carbon*. https://ai.google.dev/gemini-api/docs/whats-new-gemini-4-carbon
- Google. (2026). *Gemini 4 Carbon is now available*. https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/
- mascarenhas et al. (2026). *agy acp --agent custom-agent consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16*, issue 1890, google-antigravity/antigravity-cli. https://github.com/google-antigravity/antigravity-cli/issues/1890
