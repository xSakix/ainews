+++
title = "Het antwoord dat een AI-gebruiker nooit typte"
slug = "het-antwoord-dat-een-ai-gebruiker-nooit-typte"
description = "Een agent bood drie bestandsformaten aan, maar een mens vroeg om een vierde. Drie modellen die het gesprek naspeelden kozen allemaal voor Word, wat een blinde vlek in gebruikerssimulatie blootlegt."
tags = ["research", "agents"]
date = 2027-01-01T04:00:00+01:00
draft = false
+++

De agent bood drie manieren aan om het werk op te leveren. Hij kon een Word-document maken, Markdown-bestanden schrijven of een ingesproken tekst opnemen. De persoon achter het toetsenbord typte vier letters: html. Toen onderzoekers die uitwisseling naspeelden met drie modellen in de rol van de gebruiker, koos elk model voor het Word-document. Alle drie beantwoordden ze de vraag. Geen van hen vroeg om het bestand dat die persoon wilde.

Zihan Chen en collega’s van het Stevens Institute of Technology, Columbia University en de University of Massachusetts Boston haalden dat voorbeeld uit een echt gesprek. Hun preprint van 30 december onderzoekt wat er gebeurt wanneer een agent de vraag formuleert, bepaalt wat er op het keuzemenu staat en vervolgens op een ander model vertrouwt om de antwoordende persoon te spelen. Die opzet is aantrekkelijk voor iedereen die een assistent test. Zo kan een team duizenden gesprekken naspelen zonder duizenden mensen te werven. Het geeft een meewerkende gesprekspartner ook de mogelijkheid om een slechte vraag er goed uit te laten zien.

## Wat een klik beslist

Het team verzamelde 21.289 verduidelijkingsvragen die aan meer dan 3.000 mensen waren gesteld. De ene reeks openbare gegevens volgde open-sourceontwikkelaars die met programmeerassistenten werkten. De andere legde algemene gebruikers vast. De gegevens bewaarden iets wat in een transcriptie van alleen de tekst van het model verloren kan gaan: welke opties de interface aanbood, op welke optie iemand klikte en of diegene de ruimte gebruikte om een alternatief te typen. Een klik op de tweede keuze oogt even kort als een klik op de eerste, maar kan het project een andere richting op sturen.

Dat onderscheid doet ertoe wanneer een productteam zich afvraagt of een onderbreking de moeite waard was. Een assistent die naar een onbekende voorkeur vraagt, leert in één beurt mogelijk iets essentieels. Een assistent die de actie beschrijft die hij toch al van plan was en een klik krijgt op zijn eerste optie, heeft misschien toestemming of geruststelling gekregen, of heel weinig. Wie alleen naar voltooide taken kijkt, ziet twee interacties die identiek kunnen lijken. De onderzoekers gingen terug naar de antwoorden die mensen daadwerkelijk gaven.

Ontwikkelaars bevestigden de eerste optie bij 59 procent van de vragen. In 31 procent van de gevallen stuurden ze de assistent bij, en in 10 procent bleef de vraag onbeantwoord. Bij algemene gebruikers lag de verhouding anders: 33 procent bevestigde, 46 procent stuurde bij en 21 procent liet de vraag open. Een team dat zijn assistent alleen afstemt op de kliks van ontwikkelaars, zou bevestiging als de gebruikelijke uitkomst kunnen zien en de grootste categorie in de andere groep missen. Zelfs wanneer de ontwikkelaarsgegevens per persoon werden gewogen, veranderde dat weinig aan dat deel van de uitkomst, al waren de tien actiefste ontwikkelaars samen goed voor meer dan een kwart van de vragen.

## Het antwoord buiten het menu

Zowel het kiezen van de tweede aangeboden optie als het typen van een volledig nieuwe optie stuurt de assistent bij. Voor een evaluator is er echter een belangrijk verschil tussen beide. De tweede optie viel al binnen het beeld dat de agent van de taak had. Het vrije tekstveld kan een eis introduceren waar de agent nooit rekening mee heeft gehouden. Zwijgen is weer iets anders. Het product moet dan mogelijk wachten, een stap afbreken of doorgaan met welke standaardkeuze het ook kan verantwoorden. Een simulator die altijd een antwoord aanklikt, test vrijwel geen van die situaties.

Het team van Chen speelde een steekproef van de waargenomen vragen na voor drie Claude-modellen. In die deelverzameling typten ontwikkelaars in 17 procent van de gevallen iets anders of gaven ze geen antwoord. Algemene gebruikers deden dat in 34 procent van de gevallen. Bij de modellen die als gebruiker optraden, was het hoogste aandeel 4 procent. De modellen kregen het gesprek dat aan de vraag voorafging. Onder sommige voorwaarden gaven de onderzoekers zelfs informatie waarover een agent normaal gesproken niet beschikt, waaronder wat de persoon later in de sessie zei of hoe vaak mensen van het menu afwijken. Door het model een percentage te geven om na te bootsen, gingen de individuele keuzes nog niet lijken op de menselijke verdeling.

Eerder onderzoek van Daeheon Jeong en collega’s verkende waarom een assistent die als gebruiker wordt ingezet, ongewoon behulpzaam kan blijven. Zij bestudeerden verschillen binnen modellen wanneer dezelfde dialoog vanuit het perspectief van de assistent en vanuit dat van de gebruiker werd aangeboden. Het bijstellen van het resulterende signaal kon ervoor zorgen dat een model zich meer als een gebruiker ging gedragen. Het kon dat gedrag echter ook overdrijven en het individuele profiel overstemmen dat de simulatie juist moest nabootsen. Een model dat de instructie krijgt minder meegaand te zijn, kan de andere kant op doorslaan en een even ongeloofwaardige klant worden.

## Wanneer een vraag de taak verandert

Het nieuwe onderzoek meet iets smallers en beter controleerbaars dan de vraag of een gesimuleerde persoon echt aanvoelt. Het legt hetzelfde menu in dezelfde context voor en telt de beslissingen waarop het menu niet had gerekend. De auteurs hebben code en tabellen met antwoordpercentages gepubliceerd, zodat een evaluator onderscheid kan maken tussen iemand die de voorkeur gaf aan een andere aangeboden optie en iemand die een nieuwe eis aanleverde. Wie alleen het aandeel eerstekeuzekliks telt, gooit die twee op één hoop. Wie alleen afgebroken taken telt, mist degene die bleef, vier letters typte en de klus redde.

Er zit een grens aan wat de logboeken kunnen aantonen. De eerste optie van een agent is een aannemelijke schatting van wat hij uit zichzelf zou doen. Bij een beantwoorde vraag kunnen de onderzoekers niet teruggaan om dezelfde agent dezelfde taak te zien uitvoeren zonder dat antwoord. Zij stellen een experiment voor waarbij sommige vragen willekeurig worden achtergehouden. Daarmee zou een team kunnen meten of het ingrijpen van de persoon het eindresultaat veranderde en of de agent de correctie opvolgde. De gepubliceerde percentages beschrijven vastgelegde interacties in twee populaties, geen universele richtlijn voor hoe vaak een assistent een vraag moet stellen.

In een ander gesprek vroeg de agent aan een ontwikkelaar hoe om te gaan met een dubbele vraag. Hij bood aan iets van de agenda in de plaats te zetten of de beurt over te slaan. Alle drie de modellen in de gebruikersrol kozen voor vervanging. De ontwikkelaar zag iets bruikbaars in dat voorstel en vroeg of het gebruikt kon worden om de oorspronkelijke vraag te herformuleren. Het menu had de grondstof geleverd. De mens leverde de derde keuze.

## Referenties

- Chen, Z., Zhu, D., Li, Z., & Zheng, L. N. (2026). *Asking or Confirming? How People and Simulated Users Answer AI Agents’ Clarifying Questions*. https://arxiv.org/abs/2612.49042
- Chen, Z., et al. (2026). *Asking or Confirming?* Code and answer-rate tables. https://github.com/ZihanChen1995/asking-or-confirming
- Jeong, D., et al. (2026). *Investigating Assistant Bias in LLM User Simulators Using a Role Vector*. https://aclanthology.org/2026.findings-emnlp.2426/
