+++
title = "Eén goedkeuring leidde tot twee betalingen na een agentcrash"
slug = "een-goedkeuring-leidde-tot-twee-betalingen-na-een-agentcrash"
description = "Een crashtest liet zes agentframeworks een goedgekeurde betaling herhalen na een herstart. Het resultaat legt de kloof bloot tussen menselijke goedkeuring en exact eenmalige uitvoering."
tags = ["agents", "tools", "safety"]
date = 2026-12-04T04:24:00+01:00
draft = false
+++

De agent vroeg om tien dollar aan Alice te betalen. Een gescripte persoon keurde dat goed. De tool voegde één regel toe aan een lokaal betalingsbestand en het testproces beëindigde zichzelf voordat het nog iets anders kon opslaan.

Een nieuw proces hervatte de agent vervolgens vanaf het laatste checkpoint. De betaling werd opnieuw uitgevoerd.

Die reeks herhaalde zich bij LangGraph, Pydantic AI, de OpenAI Agents SDK, Google ADK, Microsoft Agent Framework en de Claude Agent SDK. In een openbare crashtest van ontwikkelaar Salah Eddine Makboul leverde elk van de 140 crashruns twee betalingen op na één goedkeuring. Elk van de 140 controleruns zonder crash leverde er één op.

De modellen waren niet ongehoorzaam. Het goedkeuringsscherm faalde niet. De dubbele betaling ontstond in het korte tijdsbestek tussen een externe actie en de duurzame vastlegging dat die actie had plaatsgevonden.

## Het checkpoint kwam nadat het geld al was overgemaakt

Agentframeworks slaan voldoende status op om te pauzeren voor een persoon en later verder te gaan. Dat patroon ondersteunt goedkeuringen voor betalingen, e-mails, databasewijzigingen en andere acties die niet zonder controle mogen plaatsvinden. Het zorgt er ook voor dat een proces een herstart overleeft.

Die twee functies stuiten op een bekend probleem uit gedistribueerde systemen. Een externe dienst kan een verzoek accepteren voordat de agentruntime het resultaat vastlegt. Als het proces in dat tijdsbestek stopt, beschrijft het checkpoint nog steeds werk dat niet is afgerond. Een hervatte run ziet de openstaande toolaanroep en voert die uit.

Makboul bouwde voor elk framework één versie van die fout. De agent gebruikte een stubmodel en een nepbank die slechts uit een bestand bestond. De testopstelling pauzeerde bij een `pay`-tool waarvoor goedkeuring vereist was. Na goedkeuring voegde de tool de betaling toe en forceerde een harde beëindiging van het proces, waardoor opruimcode niet kon draaien.

Het nieuwe proces hervatte de uitvoering via de methode die elk framework documenteert. LangGraph gebruikte zijn SQLite-checkpointer en dezelfde thread-identifier. Pydantic AI herstelde de berichtgeschiedenis en uitgestelde toolresultaten. De OpenAI Agents SDK laadde een geserialiseerde runstatus. Google ADK herstelde een hervatbare applicatie en sessie. Microsoft laadde een workflowcheckpoint. De Claude Agent SDK hervatte zijn sessie nadat een hook de aanroep had uitgesteld.

Bij de herhaling in december werd van elk framework de nieuwste release gebruikt die op 30 november beschikbaar was. LangGraph, Pydantic AI, OpenAI Agents SDK en Claude Agent SDK herhaalden de betaling elk in 30 van de 30 crashruns. Google ADK en Microsoft Agent Framework herhaalden die in 10 van de 10 runs. Makboul publiceerde 545 runbestanden, de scripts en een korte video van de test.

## Goedkeuring beantwoordt een andere vraag

Een menselijke goedkeuring legt vast dat een voorgestelde actie mag beginnen. Ze bewijst niet dat die actie nog nooit eerder heeft plaatsgevonden.

De documentatie van LangGraph maakt de grens voor heruitvoering expliciet. Wanneer een onderbroken node wordt hervat, begint de node opnieuw vanaf het begin. De documentatie wijst ontwikkelaars erop dat neveneffecten vóór een onderbreking idempotent moeten zijn. Een idempotente bewerking levert hetzelfde externe resultaat op wanneer zij hetzelfde verzoek meer dan eens ontvangt.

Google ADK documenteert eveneens minstens eenmalige uitvoering (at-least-once) voor hervatbare tools. De richtlijnen dragen bouwers op om tools te laten controleren op duplicaten en die te voorkomen. De human-in-the-loop-documentatie van OpenAI ondersteunt het serialiseren van een goedgekeurde run, maar het overzicht van Call4Agents merkt op dat goedkeuring alleen geen exact eenmalige uitvoering biedt. De duurzame integraties van Pydantic AI gebruiken een journaal om voltooide stappen opnieuw af te spelen en de lopende bewerking opnieuw te proberen.

Dat zijn redelijke garanties voor een framework. Een runtime kan zijn eigen status opslaan, maar kan niet atomair een externe bankoverschrijving en een lokaal checkpoint vastleggen, tenzij de externe dienst aan dezelfde transactie deelneemt. Netwerken vallen uit, antwoorden verdwijnen en processen stoppen nadat de ontvanger al in actie is gekomen.

Het veiligste gangbare antwoord is een stabiele idempotentiesleutel. De agent kent één identifier toe aan de beoogde betaling en stuurt die bij elke nieuwe poging mee. Een aanbieder die de sleutel onthoudt, geeft het oorspronkelijke resultaat terug in plaats van opnieuw geld over te maken. De test gebruikte bewust niet zo'n sleutel, omdat hij het standaard hervatgedrag van de frameworks mat in plaats van de beveiliging van een betalingsverwerker.

Die beperking is van belang. Het resultaat bewijst niet dat deze frameworks geen betalingen kunnen ondersteunen. Het bewijst dat een menselijke goedkeuringslaag op zichzelf niet de ontbrekende transactiesemantiek levert.

## De wrapper stopte in plaats van te gokken

Makboul testte ook zijn eigen Call4Agents-bibliotheek rond dezelfde tool. De bibliotheek schrijft een intentierecord weg voordat zij de externe actie aanroept en legt daarna het resultaat vast. Een crash kan nog steeds tussen die twee schrijfbewerkingen vallen, maar het tweede proces ziet nu dat de actie is gestart en dat er geen resultaat is opgeslagen.

In alle 180 crashruns met versie 0.7.3 bevatte de nepbank één betaling. De hervatte agent gaf de status `EffectInDoubt` en stopte voor een persoon. Hij beweerde niet dat de oorspronkelijke betaling was geslaagd en verstuurde er ook geen tweede.

Dat is een beperktere garantie dan automatisch herstel. De run blijft onvoltooid totdat een persoon het bij de aanbieder controleert, of totdat een reconciliatiefunctie bij de aanbieder navraagt of de eerste actie is afgerond. In een echt systeem heeft de wrapper een betrouwbare opzoekmogelijkheid, een idempotentiesleutel van de aanbieder of een beheerder nodig die de onduidelijkheid kan oplossen.

De auteur van de bibliotheek is ook de auteur van de test, en het experiment promoot zijn oplossing. De opstelling omvat één tool, één crashpunt, de standaardinstellingen van de frameworks en één Windows-machine. Een nepmodel haalt variatie uit het modelgedrag weg, waardoor de uitvoeringsfout gemakkelijker te isoleren is, maar zegt niets over de beslissingen van een echte agent. De run in december reproduceerde niettemin hetzelfde resultaat als Makbouls run van 19 november, nadat de frameworks naar nieuwere versies waren bijgewerkt.

## Neveneffecten hebben een eigen toestandsmachine nodig

Goedkeuringssystemen tonen vaak een overzichtelijke reeks: voorstellen, goedkeuren, uitvoeren, doorgaan. Een duurzame implementatie heeft meer toestanden nodig. Een actie kan voorgesteld, goedgekeurd, gestart, voltooid, afgewezen, mislukt of onzeker zijn. Die onzekere toestand is de status die een herstart niet uit het eigen checkpoint kan afleiden.

Dat onderscheid reikt verder dan betalingen. Een agent kan een e-mail twee keer versturen, twee cloudresources aanmaken, hetzelfde bericht opnieuw plaatsen of een databasemigratie uitvoeren nadat de eerste poging eigenlijk al was geslaagd. Een tool die bij een time-out simpelweg opnieuw probeert, verandert een onbekend resultaat in een mogelijk duplicaat.

De frameworks bieden voldoende controle om het probleem aan te pakken. Bouwers kunnen externe acties onderbrengen in kleine toolfuncties, stabiele identifiers voor bewerkingen toekennen, de intentie vóór uitvoering opslaan en na onduidelijke fouten reconciliëren. Tools die niet idempotent kunnen worden gemaakt, hebben een expliciete stoptoestand en een menselijke procedure nodig. De gespreksgeschiedenis van de agent is niet het grootboek voor de buitenwereld.

In de testmap van Makboul is het bewijs één regel langer dan zou moeten. De goedkeuring staat er één keer in. De betaling staat er twee keer in. Zodra de wrapper wordt toegevoegd, keert het bestand terug naar één regel en wacht de herstarte agent af.

## Referenties

- Anthropic. (2026). *Hooks reference*. https://code.claude.com/docs/en/hooks
- Call4Agents. (2026). *Crash test leaderboard: does one approved payment run twice after a crash?* https://salahmakboul.github.io/call4agents/leaderboard/
- Google. (2026). *Resume Agents — Agent Development Kit*. https://adk.dev/runtime/resume/
- LangChain. (2026). *Interrupts*. https://docs.langchain.com/oss/python/langgraph/interrupts
- Microsoft. (2026). *Agent Framework Workflows — Checkpoints*. https://learn.microsoft.com/en-us/agent-framework/workflows/checkpoints
- OpenAI. (2026). *Human-in-the-loop — OpenAI Agents SDK*. https://openai.github.io/openai-agents-python/human_in_the_loop/
- Pydantic. (2026). *Deferred Tools*. https://pydantic.dev/docs/ai/tools-toolsets/deferred-tools/
