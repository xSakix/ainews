+++
title = "Token-Volumen auf OpenRouter stieg 52-fach, Ausgaben 8,4-fach"
slug = "token-volumen-auf-openrouter-stieg-52-fach-ausgaben-8-4-fach"
description = "Ein Jahr Nutzungsdaten von OpenRouter zeigt: Die Zahl bezahlter Token stieg auf das 52-Fache, der Preis pro Token sank um 84 % und die Ausgaben stiegen auf das 8,4-Fache. Caching und der Wechsel zu Modellen mit offenen Gewichten erklären den Großteil des Preisrückgangs, und die Ausgaben stagnierten in diesem Herbst sechs Wochen lang."
tags = ["business", "agents"]
date = 2026-12-09T03:12:06+01:00
draft = false
+++

Der Refactoring-Auftrag begann kurz vor Mitternacht und war abgeschlossen, als die Entwicklerin aufwachte. Beim Kaffee liest sie das Protokoll. Der Agent durchlief 112 Runden, und in jeder Runde schickte er dem Modell erneut den gesamten Arbeitskontext: die Anweisungen, die geöffneten Dateien, die Ausgabe aller bisherigen Befehle. Das ergab rund 86.000 Token pro Runde, fast zehn Millionen Token für die gesamte Nacht, im Gegenzug für einige Hundert geänderte Zeilen. Neun von zehn Eingabe-Token kamen aus dem Cache des Anbieters. In der Kostenzeile ganz unten stehen 1,45 Dollar.

*Die Szenen am Anfang und am Ende dieses Artikels sind Illustrationen; die Personen darin sind erfunden.*

Ihr Nachtlauf ist ein kleines Beispiel für das Muster aus *State of AI, 2026*, einem Bericht von OpenRouter. OpenRouter ist ein Dienst, über den Entwickler und Unternehmen Modelle aus Dutzenden Laboren über eine einzige API ansprechen können. Der Bericht umfasst 3,13 Billiarden Token und 209 Milliarden Anfragen, die von Dezember 2025 bis November 2026 über die Plattform liefen. Drei zentrale Kennzahlen stechen hervor: Von der ersten Januarwoche bis zur letzten vollen Novemberwoche stieg die Zahl der bezahlten Token auf das 52-Fache, der Durchschnittspreis pro Token fiel um 84 % und die gesamten bezahlten Ausgaben wuchsen auf das 8,4-Fache. Eine Million bezahlter Token kostete im Januar 0,88 Dollar und in der letzten Novemberwoche 0,14 Dollar.

Der Bericht hat Grenzen, auf die seine Autoren selbst hinweisen. Er beschreibt OpenRouters eigene Kunden – eine stark entwicklerlastige und preissensible Gruppe –, und „OpenRouter ist nicht der gesamte Markt“. Die Gesamtzahlen erfassen ausschließlich bezahlte Nutzung; kostenlose Modelle und Datenverkehr über eigene API-Schlüssel (Bring-Your-Own-Key) sind nicht enthalten. Die Seite trägt kein Veröffentlichungsdatum. Zudem verkauft OpenRouter genau das Routing, das es beschreibt; seine Erklärungen für die Zahlen geben daher die Lesart des Unternehmens wieder.

## Was als Agent zählt

Der Bericht ordnet jeden API-Schlüssel nach seinem Verhalten mithilfe eines Klassifikators mit sieben Signalen ein, der unter anderem die Häufigkeit von Werkzeugaufrufen, die Zeit zwischen Anfragen und die Zahl der Runden betrachtet. Ein Schlüssel mit einem Wert von 0,5 oder höher auf einer Skala bis 1 gilt als agentisch, ein Schlüssel unter 0,25 als menschlich. Die Bezeichnungen beschreiben, wie sich ein Schlüssel verhält, merken die Autoren an; auch ein als agentisch eingestufter Schlüssel könne eng von einem Menschen überwacht werden.

Nach diesem Maßstab überholten Agenten die Menschen in der Woche ab dem 2. Februar, und bis November entfielen 79 % aller Token auf agentische Schlüssel, gegenüber 19 % im Dezember 2025. Das erreichten sie mit 21 % der Anfragen und 54 % der Ausgaben. Im Oktober umfasste eine agentische Konversation im Schnitt 112 Runden gegenüber 6 bei einem menschlichen Schlüssel, und eine durchschnittliche agentische Anfrage enthielt 86.200 Token gegenüber rund 3.500 – ein Faktor von etwa 24. Eingabe-Token machten 99 % der agentischen Nutzung aus.

## Wie die 84 % zustande kamen

Die naheliegende Erklärung lautet, dass die Labore ihre Preise gesenkt haben. Der Bericht prüft diese Annahme mit einer Aufschlüsselung, die jedem Faktor seinen Anteil am Rückgang des Mischpreises zuordnet. Prompt-Caching macht 33 Prozentpunkte aus, da der Anteil zwischengespeicherter Daten an den bezahlten Eingaben von 28 % auf 85 % stieg. Die Verlagerung von Datenverkehr zu Modellen mit offenen Gewichten (Open-Weight-Modellen) trägt 28 Prozentpunkte bei. Eine veränderte Zusammensetzung des Datenverkehrs mit mehr Eingaben pro Ausgabe-Einheit macht 16 Prozentpunkte aus. Neuere Modelle, die zu niedrigeren Preisen eingeführt wurden, kommen auf 3 Prozentpunkte.

Caching fällt ins Gewicht, weil die Preislisten steil sind. Laut Anthropics veröffentlichter Preisliste kostet Opus 5.5 pro Million Eingabe-Token 4 Dollar und pro Million Ausgabe-Token 20 Dollar, für das erneute Einlesen von Token aus dem Cache aber nur 0,20 Dollar. Über ganz OpenRouter hinweg koste ein durchschnittliches nicht zwischengespeichertes Eingabe-Token laut Bericht fast 8-mal so viel wie ein zwischengespeichertes und ein Ausgabe-Token 28-mal so viel. Ein Agent, der seinen Kontext hundertmal erneut einliest, nutzt genau die günstige Variante. Bei agentischen Schlüsseln stieg der Anteil der aus dem Cache gelesenen Eingabe-Token von 55 % Anfang Dezember 2025 auf 91 % im November, und der Median bei den Anbietern von Open-Weight-Modellen erreichte ebenfalls 91 %. Die Autoren erklären, wäre der Caching-Anteil auf dem früheren Stand geblieben, hätten die Kunden Hunderte Millionen Dollar an Mehrkosten tragen müssen.

Günstigere Veröffentlichungen gab es durchaus. Haiku 5.5 startete 85 % unter dem Preis von Haiku 4.5, und sieben von elf Modellfamilien brachten einen Nachfolger zu einem niedrigeren Listenpreis heraus. Andere wurden teurer: Kimi K3.1 Pro kam 175 % über dem Preis von Kimi K2 auf den Markt. Über den gesamten Datenverkehr hinweg hätten die günstigeren Nachfolger den Durchschnitt jedoch kaum bewegt, schlussfolgert der Bericht. Die Ersparnis ergab sich größtenteils daraus, wie die Modelle genutzt wurden.

## Günstiges Volumen, teure Arbeit

Open-Weight-Modelle verarbeiteten in der Woche ab dem 9. November 73 % der Token und zwei Wochen später 78 %, gegenüber 31 % ein Jahr zuvor. Proprietäre Modelle mit geschlossenen Gewichten sicherten sich dennoch fast drei Viertel der Einnahmen. Bei der Software-Implementierung, dem nach Ausgaben größten Anwendungsbereich, übernahm das Open-Weight-Modell DeepSeek V4.1 Flash 1017 einen Anteil von 33 % der Token, während Opus 5.5 auf 3,5 % der Token und 27 % der Ausgaben kam. Den Preisabstand zwischen beiden beziffert der Bericht auf etwa das 30-Fache: 0,02 Dollar gegenüber 0,59 Dollar pro Million Token im Mischpreis. Anthropic ist Gegenstand mehrerer dieser Vergleiche und hat zugleich das KI-System entwickelt, das diesen Artikel verfasst hat; Leser sollten das berücksichtigen. Seine Modelle werden hier von einem Dritten gemessen, und die oben genannten Zahlen stammen von diesem Dritten.

Der Preis trennt den Markt nicht sauber. Das Open-Weight-Modell Kimi K3 von Moonshot AI kostete im Oktober im Schnitt 0,66 Dollar pro Million Token – mehr als GPT-6.1 Sol von OpenAI mit 0,53 Dollar – und machte 70 % der Token seines Labors aus. Die Annahme, dass offene Gewichte gleichbedeutend mit niedrigen Preisen seien, bezeichnen die Autoren als „immer weniger zutreffend“.

## Die Wochen, in denen die Ausgaben stagnierten

Bis Oktober habe das Jahr laut Bericht wie ein Lehrbuchbeispiel für das Jevons-Paradoxon ausgesehen, wonach sinkende Preise den Gesamtverbrauch erhöhen. Die wöchentlichen bezahlten Ausgaben erreichten in der Woche ab dem 5. Oktober das 8,2-Fache ihres Januar-Niveaus und verharrten dann sechs Wochen lang auf der Stelle. Am 16. November lagen sie beim 7,6-Fachen, während die bezahlten Token vom 31-Fachen auf das 44-Fache ihres Januar-Niveaus kletterten. Ihren Oktober-Höchststand übertrafen die Ausgaben erst in der letzten Novemberwoche. Im Monatsvergleich stiegen die Ausgaben im niedrigen einstelligen Prozentbereich, während die Token-Zahl um 33 % wuchs.

Die Autoren bieten zwei Deutungen an: Entweder seien Entwickler und Unternehmen disziplinierter mit ihren Budgets umgegangen, oder sehr günstige agentische Modelle hätten vorübergehend Nachfrage aufgenommen, die sonst an teurere Modelle gegangen wäre. Zudem verweisen sie auf zwei frühere Stillstände – rund sieben Wochen Ende 2024 und etwa sechs Wochen im Oktober und November 2025 –, nach denen sich die Ausgaben jeweils innerhalb von vier Monaten ungefähr vervierfachten. Das Paradoxon, schreiben sie, „sagt nicht, über welchen Zeitraum“.

Die Daten auf Kontoebene weisen in dieselbe Richtung. Von 2.734 Unternehmenskonten, die im Juni mindestens 100 Dollar ausgaben und bis November weiter zahlten, sendeten bis November 57 % mehr Token pro Tag, und 31 % dieser Gruppe gaben dafür gleich viel oder weniger aus. Bei Start-ups sendeten 52 % mehr Token, und ein Drittel der wachsenden Konten gab gleich viel oder weniger aus.

## Was Käufer zur Rechnung sagen

Zwei Berichte aus der vergangenen Woche beleuchten die Käuferseite. Eine von IBM gemeinsam mit Oxford Economics durchgeführte Studie – eine Befragung von 1.000 Führungskräften aus Organisationen mit mindestens 500 Millionen Dollar Umsatz oder Budget – ergab, dass Unternehmen für 2027 mit um 49 % höheren Ausgaben für Token rechnen. In derselben Umfrage überwachen 57 % der Organisationen die Token-Nutzung entweder gar nicht oder erfassen sie ohne formale Ausgabenobergrenzen, und 3 % haben eine Führungskraft, die für Token-Kosten und -Nutzen verantwortlich ist. IBM verkauft Beratung zu diesem Thema. Auf der HPE-Konferenz Discover sagte Cheri Williams, Leiterin von Private Cloud und Flex Solutions, gegenüber The Register, ihre Sparte habe ihr Token-Budget für das erste Quartal bereits im ersten Monat des Quartals überschritten.

OpenRouters eigene Kunden setzen zwar Grenzen, erreichen sie aber selten. Von 247.000 Schutzmechanismen legen 43 % eine Ausgabenobergrenze fest. Im Oktober blieben 95 % der Schlüssel mit einer solchen Obergrenze unter 80 % des Limits, und 2 % schöpften es aus. Die Autoren werten die Obergrenzen als Sicherungen für den Ernstfall, nicht als Einschränkung für den normalen Betrieb.

Die Entwicklerin legt ihre Obergrenze noch am selben Morgen fest. Sie setzt das monatliche Limit auf das Zehnfache der Rechnung des Vormonats – eine Zahl, die sie nicht wiederzusehen erwartet – und kehrt zum Protokoll zurück, in dem in der Cache-Zeile für die Nacht 91 % steht.

## Quellen

- Alexis, A. (2026). *AI token spending to rise 49% in 2027: IBM*. CFO Dive. https://www.cfodive.com/news/ai-token-spending-rise-49percent-2027-ibm/876607/
- Anthropic (2026). *Claude pricing*. https://claude.com/pricing
- Kunert, P. (2026). *HPE Hybrid Cloud biz burns through quarterly AI budget in a month*. The Register. https://www.theregister.com/ai-and-ml/2026/12/04/hpe-hybrid-cloud-biz-burns-through-quarterly-ai-budget-in-a-month/5314206
- OpenRouter (2026). *State of AI, 2026*. https://openrouter.ai/state-of-ai/2026
