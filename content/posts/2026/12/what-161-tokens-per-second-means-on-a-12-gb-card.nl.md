+++
title = "Wat 161 tokens per seconde betekent op een kaart van 12 GB"
slug = "wat-161-tokens-per-seconde-betekent-op-een-kaart-van-12-gb"
description = "Een ontwikkelaar publiceerde zes configuraties van een lokaal Qwen-model op één RTX 3060. De vergelijking verandert zodra het draftmodel gelijk blijft of de kopieertaken worden weggelaten."
tags = ["hardware", "models", "projects"]
date = 2026-12-29T04:08:12+01:00
draft = false
+++

De machine in het benchmarklogboek van KyokoTanaami beschikt over een RTX 3060 met 12 GB geheugen, 24 GB gewoon werkgeheugen en een SATA-SSD. Na een opwarming van acht tokens kreeg het systeem zestien verzoeken. Vier daarvan vroegen het model om tekst te kopiëren. Bij die vier verzoeken genereerde de machine meer dan 388 tokens per seconde. Zonder die vier verzoeken bleef de snelheid net onder de 135.

Beide getallen horen bij dezelfde testrun van hetzelfde model. Als alle verzoeken weer worden samengevoegd, komt het getal uit op 160,83. Dat is het cijfer bovenaan de repository van strata-relic, een Windows-aanpassing van de Strata-inferentie-engine. De auteur publiceerde zowel de samenstelling van de verzoeken als de vergelijkende runs. Samen beantwoorden die een vraag die één enkel aantal tokens per seconde niet kan oplossen: wat moet iemand daadwerkelijk draaien om die snelheid te halen?

Het model is Qwen4-35B-A3B. Door de schaarse architectuur schakelt het voor elk token slechts een deelverzameling van zijn expertnetwerken in, maar de computer moet de onderdelen die mogelijk daarna nodig zijn toch ergens bewaren. Op deze machine strijden die onderdelen om ruimte in het grafisch geheugen, het systeemgeheugen en op de schijf. De patch verandert welke experts dicht bij de GPU blijven, hoe het programma rijen uit een opzoektabel van de SSD leest en wanneer het de volgende leesactie start. De wachttijd voor een rij telt mee, zelfs wanneer het rekenwerk dat erop volgt snel verloopt.

## Waarom kopiëren het resultaat verandert

De engine kan een klein draftmodel (voorstelmodel) gebruiken om meerdere tokens voor te stellen die het grotere model vervolgens controleert. Wanneer het voorstel klopt, kan één verificatiestap meerdere tokens tegelijk goedkeuren. Kopiëren biedt de engine daarbij een bijzonder gunstige kans. Een stuk tekst dat overeenkomt met een eerdere passage levert een mogelijke voortzetting op. De server controleert de overeenkomst en kan een volledig geaccepteerde reeks uitbreiden tot een venster van 64 tokens. Na een mislukte match schakelt het systeem terug.

De patchnotities leggen vast wat er tijdens de vier kopieerverzoeken gebeurde. Hun verificatiestappen duurden gemiddeld ongeveer 56 milliseconden. Dat klinkt misschien traag voor wie de tekst op het scherm ziet verschijnen, totdat duidelijk wordt hoeveel tekst elke stap opleverde. De notities melden gemiddeld meer dan twintig tokens per stap bij uitgebreid kopiëren. Wie wacht op een origineel antwoord, kan er niet van uitgaan dat de volgende zin een lang stuk tekst bevat dat de machine al eerder heeft gezien.

De test omvatte ook prompts voor code, proza en onderzoek onder vier samplingprofielen. De gepubliceerde gecombineerde snelheid deelt het totale aantal gegenereerde tokens door de totale decodeertijd. De tijd die een gebruiker mogelijk kwijt is aan het laden van het model of het wachten op de verwerking van de prompt is daarin niet meegenomen. De build met de patch produceerde 7.168 meegetelde tokens. Een van de standaardvergelijkingen stopte vijf tokens eerder, toen het model een proza-antwoord op natuurlijke wijze beëindigde. Dat kleine verschil is zichtbaar in de tabel omdat de ontwikkelaar de aantallen tokens naast de snelheden heeft laten staan.

## Drie vergelijkingen op één bureau

De opvallendste verbetering van 57,2 procent vergelijkt de engine met de patch met de standaardversie van Strata 0.2.37 in de standaard draftconfiguratie. Die standaardrun haalde 102,34 tokens per seconde. Daarbij werd het draftmodel RadixArk gebruikt, terwijl de aangepaste run met Dari draaide. Voor iemand die beslist of het hele pakket het installeren waard is, kan precies die vergelijking relevant zijn. Wie echter het effect van de wijzigingen aan de engine zelf wil vaststellen, moet rekening houden met nog een andere variabele.

KyokoTanaami draaide de standaardengine ook met Dari. De twee Dari-runs gebruikten dezelfde betrouwbaarheidsinstelling en verschillende identieke geheugeninstellingen. De ongewijzigde engine haalde nu 114,59 tokens per seconde. Tegenover dat uitgangspunt bedroeg de voorsprong van de aangepaste engine 40,4 procent. Eén verschil bleef bewust bestaan: de aangepaste builds hielden bepaalde veelgebruikte opzoekgegevens in het gewone werkgeheugen. Die plaatsing maakt deel uit van de verandering die een gebruiker met de patch krijgt.

Vervolgens schakelde de ontwikkelaar het draftmodel uit en controleerde dat geen van beide kale runs drafttokens voorstelde of accepteerde. Bij de vergelijking voor code, proza en onderzoek haalde de standaardengine 77,10 tokens per seconde en de aangepaste engine 87,52, een verbetering van 13,5 procent. Er blijft dus winst over wanneer het kleine voorstelmodel helemaal geen werk verricht. De test verdeelt de rest van het verschil niet netjes over de afzonderlijke aanpassingen, omdat geheugenplaatsing, verificatie en de keuze van het voorstelmodel elkaar beïnvloeden.

Voor wie schermafbeeldingen vergelijkt, is er nog een extra kanttekening. De openbare benchmarkvermelding en enkele tests met lange context gebruikten een eerdere ontwikkelbuild die 157,96 tokens per seconde haalde op de gecombineerde werklast. De latere patch kwam uit op 160,83. De repository geeft aan welke build elk resultaat heeft opgeleverd. Een rij uit de ene build kan niet aantonen dat de andere dezelfde nauwkeurigheid of dezelfde snelheid behaalde bij een andere contextlengte.

Voor de eigenaar van een andere 3060 staat het meest informatieve resultaat mogelijk een paar kolommen rechts van het kopcijfer. Op deze specifieke machine ziet een gebruiker die vraagt om code, proza en onderzoekstekst met Dari een vergelijking van 106,59 tegenover 127,45 tokens per seconde. Een gebruiker die een lange passage kopieert, kijkt naar een andere kolom. Beiden kunnen nu aanwijzen uit welke verzoeken hun getal afkomstig is.

## Referenties

- KyokoTanaami (2026). *Five configurations on the same 32K workload*. https://github.com/KyokoTanaami/strata-relic/blob/main/benchmarks/stock_vs_custom/SUMMARY.md
- KyokoTanaami (2026). *Patch notes*. https://github.com/KyokoTanaami/strata-relic/blob/main/patches/PATCH_NOTES.md
- KyokoTanaami (2026). *strata-relic*. https://github.com/KyokoTanaami/strata-relic
