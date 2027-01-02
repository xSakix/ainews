+++
title = "Die Antwort, die ein KI-Nutzer nie tippte"
slug = "die-antwort-die-ein-ki-nutzer-nie-tippte"
description = "Ein Agent bot drei Dateiformate an, ein Mensch fragte nach einem vierten. Drei Modelle, die das Gespräch nachspielten, wählten alle Word und legten damit einen blinden Fleck der Nutzersimulation offen."
tags = ["research", "agents"]
date = 2027-01-01T04:00:00+01:00
draft = false
+++

Der Agent bot drei Wege an, die Arbeit zu liefern. Er konnte ein Word-Dokument erstellen, Markdown-Dateien schreiben oder eine gesprochene Audiofassung aufnehmen. Die Person an der Tastatur tippte vier Buchstaben ein: html. Als Forscher diesen Wortwechsel für drei Modelle in der Rolle des Nutzers nachspielten, wählte jedes das Word-Dokument. Alle drei beantworteten die Frage. Keines fragte nach der Datei, die die Person wollte.

Zihan Chen und Kollegen am Stevens Institute of Technology, an der Columbia University und an der University of Massachusetts Boston entnahmen dieses Beispiel einem echten Gespräch. Ihr Preprint (Vorabveröffentlichung) vom 30. Dezember geht der Frage nach, was passiert, wenn ein Agent die Frage formuliert, festlegt, was im Auswahlmenü steht, und sich anschließend darauf verlässt, dass ein anderes Modell die antwortende Person spielt. Dieser Aufbau ist für alle attraktiv, die einen Assistenten testen. Ein Team kann damit Tausende Gespräche nachspielen, ohne Tausende Menschen rekrutieren zu müssen. Zugleich gibt er einem kooperativen Gegenüber die Macht, eine schlechte Frage gut aussehen zu lassen.

## Was ein Klick entscheidet

Das Team sammelte 21.289 Rückfragen, die mehr als 3.000 Menschen gestellt wurden. Ein Teil der öffentlichen Aufzeichnungen verfolgte Open-Source-Entwickler bei der Arbeit mit Programmierassistenten. Der andere erfasste allgemeine Nutzer. Die Aufzeichnungen bewahrten etwas, das ein reines Transkript des Modelltexts verlieren könnte: welche Optionen die Oberfläche anbot, welche eine Person anklickte und ob sie das Feld nutzte, um eine Alternative einzutippen. Ein Klick auf die zweite Option wirkt genauso knapp wie ein Klick auf die erste. Er kann das Projekt auf einen anderen Kurs bringen.

Dieser Unterschied zählt, wenn ein Produktteam fragt, ob sich eine Unterbrechung gelohnt hat. Ein Assistent, der nach einer unbekannten Präferenz fragt, erfährt in einem einzigen Schritt möglicherweise etwas Wesentliches. Ein Assistent, der die ohnehin geplante Aktion beschreibt und einen Klick auf seine erste Option erhält, hat sich vielleicht eine Erlaubnis, eine Rückversicherung oder auch nur sehr wenig verschafft. Betrachtet man nur abgeschlossene Aufgaben, können beide Interaktionen identisch wirken. Die Forscher gingen zurück zu den Antworten, die Menschen tatsächlich gaben.

Entwickler bestätigten die erste Option bei 59 % der Fragen. In 31 % der Fälle lenkten sie den Assistenten um, und in 10 % blieb die Frage offen. Bei allgemeinen Nutzern verschob sich das Verhältnis: 33 % bestätigten, 46 % lenkten um, und 21 % ließen die Frage offen. Ein Team, das seinen Assistenten allein anhand der Klicks von Entwicklern abstimmt, könnte Bestätigung für den Regelfall halten und die größte Kategorie in der anderen Gruppe übersehen. Selbst eine Gewichtung der Entwicklerdaten pro Person änderte an diesem Teil des Ergebnisses wenig, obwohl die zehn aktivsten Entwickler für mehr als ein Viertel der Fragen verantwortlich waren.

## Die Antwort außerhalb des Menüs

Sowohl die Wahl der zweiten angebotenen Option als auch das Eintippen einer völlig neuen lenken den Assistenten um. Für Prüfer besteht zwischen beidem ein folgenreicher Unterschied. Die zweite Option lag bereits im Blickfeld des Agenten für die Aufgabe. Das Freitextfeld kann eine Anforderung einbringen, die der Agent nie in Betracht gezogen hat. Schweigen ist wiederum etwas anderes. Das Produkt muss dann möglicherweise warten, einen Schritt abbrechen oder mit einer vertretbaren Standardeinstellung fortfahren. Ein Simulator, der immer eine Antwort anklickt, prüft kaum eine dieser Situationen.

Chens Team spielte eine Stichprobe der beobachteten Fragen für drei Claude-Modelle nach. In dieser Teilmenge tippten Entwickler in 17 % der Fälle etwas anderes ein oder gaben keine Antwort. Allgemeine Nutzer taten dies in 34 % der Fälle. Bei den Modell-Stellvertretern lag die höchste Quote bei 4 %. Den Modellen lag der Gesprächsverlauf bis zur Frage vor. Unter einigen Versuchsbedingungen stellten die Forscher sogar Informationen bereit, die einem Agenten normalerweise fehlen, darunter spätere Aussagen der Person in derselben Sitzung oder die Häufigkeit, mit der Menschen vom Menü abweichen. Dem Modell eine Zielquote zur Nachahmung vorzugeben, ließ seine einzelnen Entscheidungen nicht der menschlichen Verteilung ähneln.

Frühere Forschung von Daeheon Jeong und Kollegen untersuchte, warum ein als Nutzer eingesetzter Assistent ungewöhnlich hilfsbereit bleiben kann. Sie analysierten Unterschiede im Inneren von Modellen, wenn derselbe Dialog aus der Perspektive des Assistenten und aus der des Nutzers präsentiert wurde. Das daraus gewonnene Signal anzupassen, konnte ein Modell zu nutzerähnlicherem Verhalten bewegen. Es konnte dieses Verhalten aber auch übersteigern und das individuelle Profil überlagern, das die Simulation eigentlich nachbilden sollte. Ein Modell, das angewiesen wird, weniger entgegenkommend zu sein, kann in die entgegengesetzte Richtung zu einem ebenso unplausiblen Kunden werden.

## Wenn eine Frage die Aufgabe verändert

Die neue Studie misst etwas Engeres und leichter Prüfbares als die Frage, ob eine simulierte Person echt wirkt. Man nimmt dasselbe Menü im selben Kontext und zählt die Entscheidungen, die das Menü nicht vorhergesehen hat. Die Autoren haben Code und Tabellen mit Antwortquoten veröffentlicht, sodass Prüfer zwischen einer Person, die eine andere angebotene Option bevorzugte, und einer Person, die eine neue Anforderung einbrachte, unterscheiden können. Nur die Quote der ersten Option zu zählen, würde beides vermischen. Nur abgebrochene Aufgaben zu zählen, würde den Menschen übersehen, der blieb, vier Buchstaben eintippte und die Aufgabe rettete.

Was die Protokolle belegen können, hat jedoch Grenzen. Die erste Option eines Agenten ist eine plausible Schätzung dafür, was er ohne Rückfrage tun würde. Bei einer beantworteten Frage können die Forscher nicht zurückgehen und denselben Agenten bei derselben Aufgabe ohne diese Antwort beobachten. Sie schlagen ein Experiment vor, das einige Fragen nach dem Zufallsprinzip zurückhält. Damit könnte ein Team messen, ob der Eingriff der Person das Ergebnis veränderte und ob der Agent der Korrektur folgte. Die veröffentlichten Quoten beschreiben aufgezeichnete Interaktionen in zwei Gruppen, nicht eine universelle Zielgröße dafür, wie oft ein Assistent fragen sollte.

In einem anderen Wortwechsel fragte der Agent einen Entwickler, wie mit einer doppelten Frage umzugehen sei. Er bot an, etwas von der Agenda als Ersatz zu nehmen oder den Schritt zu überspringen. Alle drei Stellvertreter wählten den Ersatz. Der Entwickler sah etwas Brauchbares in diesem Vorschlag und fragte, ob er sich nutzen lasse, um die ursprüngliche Frage umzuformulieren. Das Menü hatte das Rohmaterial geliefert. Der Mensch lieferte die dritte Wahl.

## Quellen

- Chen, Z., Zhu, D., Li, Z., & Zheng, L. N. (2026). *Asking or Confirming? How People and Simulated Users Answer AI Agents’ Clarifying Questions*. https://arxiv.org/abs/2612.49042
- Chen, Z., et al. (2026). *Asking or Confirming?* Code and answer-rate tables. https://github.com/ZihanChen1995/asking-or-confirming
- Jeong, D., et al. (2026). *Investigating Assistant Bias in LLM User Simulators Using a Role Vector*. https://aclanthology.org/2026.findings-emnlp.2426/
