+++
title = "Waarom een programmeeragent wachtte bij 95 procent cachetreffers"
slug = "waarom-programmeeragent-wachtte-95-procent-cachetreffers"
description = "Bij het naspelen van 128 sessies leverde de router van vLLM het eerste token 5,58 seconden sneller. De verbetering kwam voort uit de beslissing wanneer een terugkerende agent een drukke server mocht gebruiken."
tags = ["agents", "tools", "hardware"]
date = 2026-12-30T04:10:29+01:00
draft = false
+++

In de veertigste beurt van een programmeersessie ontving de server 131.264 tokens. Daarvan had hij er 129.408 al in de vorige beurt gezien. Bijna het hele gesprek was al aanwezig: de instructies, het werk dat de agent had verzet en de resultaten die hij had verzameld. Alleen het einde was veranderd. Voor de volgende persoon of het volgende proces dat op een antwoord wacht, klinkt dat als goed nieuws. Het hangt ervan af welke server tijd heeft om te antwoorden.

Het team van vLLM-Router spoorde de vertraging op door het werk van programmeeragenten na te spelen. Een programmeeragent stuurt een reeks verzoeken naar een taalmodel. Tussendoor zoekt hij mogelijk een bestand op of wacht hij op tests. Wanneer hij terugkeert, stuurt hij doorgaans het gesprek opnieuw, met het toolresultaat eraan toegevoegd. Een server die de tussenberekeningen van het lezen van de eerdere tekst heeft bewaard, kan die hergebruiken. De router heeft een reden om de terugkerende agent terug te sturen naar die specifieke kopie van het model.

Voor één verzoek tegelijk is die beslissing goed te verdedigen. Wanneer meerdere agenten na afloop van hun tests naar dezelfde server terugkeren, komt die keuze in een ander daglicht te staan. Elk vindt de berekening die nodig is. Elk sluit toch aan in de wachtrij. Een andere server heeft mogelijk capaciteit over, maar werk daarnaartoe sturen betekent dat een deel van het oude gesprek opnieuw moet worden verwerkt.

## Wat er gebeurt tussen verzoeken

Het team telde 28.051 pauzes tussen beurten in een AgentX-werklast met lange contexten. Bijna vier op de vijf pauzes duurden hooguit tien seconden. Iets meer dan een op de acht duurde langer dan een minuut, maar die lange tussenpozen waren goed voor bijna negen tiende van alle tijd tussen beurten. Een plek vrijhouden voor elke agent die verdwijnt, zou de meeste snelle terugkomsten opvangen. Het zou tijdens de langste wachttijden ook capaciteit onbenut laten.

Elk terugkerend verzoek naar de kortste wachtrij verplaatsen heeft ook een prijs. In een simulatie bleef 3,1 procent van de invoer buiten de lokaal overeenkomende prefix wanneer een sessie op één replica bleef. Door de sessie over vier replica’s te rouleren steeg dat aandeel naar 11,2 procent. De berekeningen stonden nog steeds in het cluster. Ze bevonden zich simpelweg op een andere machine dan die het verzoek ging afhandelen.

De router introduceert een werkeenheid die het einde van een afzonderlijk verzoek kan overleven. Een applicatie markeert verwante verzoeken als behorend tot één programma. De scheduler (taakplanner) kan dat programma toelaten, zijn plek tijdens een toolaanroep kort vasthouden, het pauzeren en het later opnieuw voor toelating in overweging nemen. De handleiding maakt dit optioneel. Verzoeken zonder de relevante metadata volgen het gewone routeringsbeleid.

Een nieuw programma kan in een gedeelde wachtrij wachten voordat het aan een machine wordt toegewezen. Daardoor blijft de router vrij om zijn beslissing aan te passen zodra de belasting verandert. Nadat een actief programma een tool aanroept, gebruikt de scheduler de geschiedenis ervan om in te schatten hoe lang een reservering de moeite waard blijft. Standaard ligt de bovengrens op tien seconden. Bij te weinig geschiedenis kan de scheduler het programma direct pauzeren. Het vrijgeven van de logische plek geeft de engine op zichzelf geen opdracht om het in de cache opgeslagen gesprek te wissen. De engine beheert die fysieke geheugenblokken afzonderlijk.

## Wat er voor de client verbeterde

Voor de vergelijking waarmee het rapport van het team opende, deelden 128 gelijktijdige sessies 16 Nvidia H20-3e-GPU’s. Zowel het lezen van de prompt als het genereren van het antwoord vond samen plaats op de uitvoerende replica’s. Met routerversie 0.1.15 wachtte het gemiddelde verzoek 19,58 seconden in de wachtrij van de engine. Met de experimentele versie schat het team de wachttijd op 14,14 seconden voor de wachtrijen van de gateway en de engine samen. Beide meetellen is van belang, omdat een scheduler de wachttijd eerder in de keten kan leggen zonder die te laten verdwijnen.

De client leverde een meting die niet afhing van waar de grens van de wachtrij werd getrokken. De gemiddelde tijd tot het eerste token daalde van 21,23 seconden naar 15,65. Het aandeel treffers in de prefixcache bleef in beide runs rond de 95 procent. Een dashboard dat alleen dat percentage rapporteert, zou de meest zichtbare verandering hebben gemist voor degene die wacht tot er tekst verschijnt.

De wachttijd voor het volledige antwoord vertelde een ander deel van het verhaal. Het gemiddelde ging van 70,68 seconden naar 69,47. De doorvoersnelheid van de uitvoer veranderde met 0,14 procent. Deze resultaten komen uit een eigen naspeeltest van het project op specifieke hardware en experimentele software, inclusief aanpassingen aan de workers. Ze bieden geen algemene omrekening tussen cachetreffers en bespaarde seconden. Voor de agent in die veertigste beurt beantwoordde de cache één vraag: hoeveel werk kon de server hergebruiken? Het eerste token mat wanneer de server daadwerkelijk kon beginnen met het leveren van het antwoord.

## Referenties

- SemiAnalysis (2026). *AgentX Harness*. https://github.com/SemiAnalysisAI/agentx-harness/tree/agentx-v1.0.14
- vLLM Project (2026). *Program scheduling*. https://github.com/vllm-project/router/blob/main/docs/program_scheduling/program-scheduling.md
- vLLM-Router team (2026). *Agent-aware scheduling*. https://vllm.ai/blog/2026-12-28-vllm-router-agent-aware-scheduling
