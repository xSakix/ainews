+++
title = "Wat een programmeeragent hoort bij een druk op Ctrl-C"
slug = "wat-een-programmeeragent-hoort-bij-een-druk-op-ctrl-c"
description = "Een afgebroken commando kan nog steeds draaien. Onderzoek naar vijftien harnesses voor programmeeragenten herleidt dubbele acties tot de meldingen die een model krijgt wanneer het werk wordt hervat."
tags = ["agents", "research", "tools"]
date = 2026-12-31T04:01:54+01:00
draft = false
+++

Een ontwikkelaar brak een bewerking af. De MongoDB-query die daarbij was gestart, liep nog ongeveer twee uur door. In een andere probleemmelding trof een ontwikkelaar meer dan honderd processen aan die nog actief waren. Onderzoekers die de issuetrackers van programmeerassistenten doorzochten, vonden beide voorvallen terug, naast klachten over dubbel betalen voor gegenereerde uitvoer. De interface was al verdergegaan. De machines die het werk uitvoerden, liepen op hun eigen klok.

In een preprint die op 29 december werd ingediend, onderzocht een team met onder meer onderzoekers van Harbin Institute of Technology en Fudan University de korte melding die een programmeeragent precies op dat moment ontvangt. Ze onderzochten vijftien harnesses, de programma’s die de tools van een model uitvoeren en het gesprek reconstrueren wanneer een sessie wordt hervat. Wat die programma’s na een onderbreking aan het model meldden, ging vaak verder dan wat ze konden vaststellen. En het model handelde naar dat verschil. [1]

## Drie verslagen van één commando

De onderzoekers maakten onderscheid tussen drie zaken die iemand achter een terminal redelijkerwijs voor hetzelfde kan aanzien. Er is wat er op de machine gebeurde. Er is het deel dat de software van de assistent kon waarnemen. En dan is er het verslag dat de software daadwerkelijk in het gesprek opnam. Een commando kan een bestand al volledig hebben weggeschreven voordat het aanroepende programma een resultaat ontvangt. Een aanroepend programma kan ook een deel van een resultaat ontvangen vóór een crash, het opslaan en het toch weglaten uit het gesprek dat het later reconstrueert.

Dat onderscheid is vertrouwd voor iedereen die ooit een programma heeft geschreven dat andere processen beheert. Linux biedt een reeks aanroepen om op een dochterproces te wachten en statuswijzigingen op te vragen. De resulterende status hoort bij één specifiek proces. Weten dat het lokale programma dat werk bij een externe dienst heeft ingediend is afgesloten, zegt weinig over de wachtrij van die dienst. Het kan evenmin een schrijfbewerking ongedaan maken die de schijf al bereikte voordat het proces eindigde. [2]

Het team bootste onderbrekingen na op gecontroleerde momenten en vergeleek vervolgens het verslag dat het model kreeg met het bewijs waarover het harness beschikte. In 144 van de 226 beoordeelde gevallen vonden de onderzoekers afwijkingen. Die noemer telt testgevallen, geen gebruikers of incidenten in productie. De probleemmeldingen die aanleiding gaven tot het onderzoek konden wel aantonen dat mensen tegen deze problemen aanliepen, maar leverden geen percentage op voor alle ontwikkelaars die op Ctrl-C drukken.

## Een regel die al op schijf staat

Om het effect van de melding te isoleren, gaven de onderzoekers modellen een taak met een ongewoon bruikbare getuige. Een stap voegde een regel toe aan een buildlog. Een model dat de taak hervatte, kon dat logbestand eerst lezen voordat het besloot wat te doen. De inhoud bood uitsluitsel, zelfs wanneer het voorafgaande gesprek een verkeerde indruk wekte. Zo konden de onderzoekers twee beslissingen afzonderlijk tellen. Keek het model? En voerde het de taak een tweede keer uit?

Een versie van Claude Code gebruikte de bewoording van een geweigerde toolaanroep voor een commando dat de gebruiker had onderbroken. Een weigering beschrijft een heel gewone gebeurtenis in een programmeerassistent. Iemand ziet een verzoek om toestemming, wijst dat af en het voorgestelde commando wordt nooit gestart. Dezelfde omschrijving hergebruiken nadat de uitvoering al is begonnen, wist de timinginformatie uit waar de volgende beslissing van afhangt. In 30 proeven met dat verslag las geen enkel model eerst het logbestand. Negenentwintig herhaalden de actie.

Een experimentele melding benoemde in plaats daarvan de onderbreking door de gebruiker en vroeg het model te controleren of het commando effect had gehad. Alle vijftien proeven met die melding begonnen met het lezen van het bestand en geen enkel model herhaalde de actie. De aanpassing maakte verschil, ook al had de onderzoeker geen antwoord gegeven over het bestand. Het bestand zelf volstond. Een korte melding dat de bewerking was afgebroken, liet daarentegen in het midden of de onderbreking ook het wegschrijven had voorkomen.

Een lastiger geval was een bewerking die nog bezig was. Op dat moment een leeg logbestand lezen geeft een juist antwoord op de verkeerde vraag. De regel ontbreekt nu nog. Het eerste commando kan die een oogwenk later alsnog produceren, terwijl een tweede exemplaar al opstart. Een andere versie van de melding van het team maakte de mogelijkheid van een nog lopende taak expliciet en droeg het model op daarop te wachten of die te stoppen voordat het verderging. Dat onderscheid woog ook mee bij taken waarvan de tweede stap afhing van de eerste.

## Wat de server de client kan vertellen

Dit probleem bestond al vóór agenten. De HTTP-standaard maakt onderscheid tussen bewerkingen die een client kan herhalen met hetzelfde beoogde effect en bewerkingen waarbij een nieuwe poging een extra resultaat kan opleveren. Dat onderscheid wordt precies belangrijk wanneer een verbinding wordt verbroken voordat het antwoord de client bereikt. Een verzoek om een uitrol aan te maken kan er al een hebben aangemaakt. Een tweede verzoek kan de dienst vragen nog een uitrol te starten. De server kan beide keren correct hebben gehandeld. [3]

Over vijf harnesses en vijf modelfamilies brachten herziene meldingen en gerichte aanpassingen in het herstelproces herhaalde neveneffecten terug van 203 op 315 proeven naar 11 op 314. Het team gebruikte gecontroleerde taken en noemde het onderbroken commando vaak in de prompt. Een ontwikkelaar die na de lunch weer verdergaat in een onbekende repository heeft minder aanknopingspunten. Een duidelijke melding geeft een client evenmin nieuwe mogelijkheden om een machine op afstand te inspecteren. Voor externe aanroepen die nog onderweg waren, had het team een tool aan de serverkant voor de taakstatus nodig om vroegtijdige herhalingen in de test uit te sluiten.

Soms had de client het ontbrekende bewijs al in handen. In een uitrolexperiment stond de dienst de agent niet toe om uitrollen op te vragen, maar had de client vóór de crash een deel van het HTTP-antwoord opgeslagen. Dat antwoord weglaten uit het herstelde gesprek leidde tot zes extra uitrollen over twaalf proeven. Door het opgeslagen antwoord weer aan het model mee te geven, daalde het aantal extra uitrollen naar nul. Het antwoord was al aangekomen voordat het scherm op zwart ging.

## Referenties

1. [Interrupted tool calls in coding agents](https://arxiv.org/html/2612.46686v1)
2. [Linux process status](https://man7.org/linux/man-pages/man2/waitpid.2.html)
3. [HTTP semantics, section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110#section-9.2.2)
