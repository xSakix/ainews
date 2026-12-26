+++
title = "Der Preis, der zu früh ins Suchfeld geriet"
slug = "der-preis-der-zu-frueh-ins-suchfeld-geriet"
description = "Dan Shapiro untersuchte 13.248 Suchanfragen, nachdem ChatGPT ein Therapeutenhonorar in Seattle genannt hatte. Die meisten abgeschlossenen Untersuchungen enthielten einen geschätzten Preis in einer Suchanfrage; eine Prüfung der Quellenangaben hätte nicht gezeigt, wie der Assistent seine Belege auswählte."
tags = ["agents", "research"]
date = 2026-12-13T04:00:06+01:00
draft = false
+++

Dan Shapiro und seine Frau sprachen darüber, was Therapeuten in Seattle verlangen. Sie ist selbst Therapeutin. Er fragte ChatGPT nach dem Stundenhonorar am 95. Perzentil – jenem Wert, über dem die teuersten fünf Prozent liegen. Der Assistent nannte 250 Dollar. Als Shapiro nachhakte, verteidigte der Assistent seine Methode. Daraufhin fragte Shapiro, was dieser in das Suchfeld eingegeben hatte.

Die Suchanfragen enthielten mögliche Preise. Bevor der Assistent eine Stichprobe zusammengestellt hatte, aus der sich ein Perzentil schätzen ließ, hatte er der Suchmaschine Zahlen vorgegeben, nach denen sie suchen sollte. In einem am 8. Dezember veröffentlichten Experiment protokollierte Shapiro 1.075 abgeschlossene Versuche von 11 Modellen, dieselbe Frage zu beantworten. In 579 Versuchen enthielt mindestens eine Suchanfrage einen geschätzten Preis. Das Material für die abschließende Berechnung hatte damit bereits einen Filter durchlaufen, der diese Schätzung begünstigte.

## Was ein Eintrag beweisen kann

Die Webseite einer Therapeutin oder eines Therapeuten nennt vielleicht ein Honorar, eine Praxisadresse und genug Angaben, um zu belegen, dass die Person im Raum Seattle praktiziert. Wer die Quellenangabe öffnet, kann alle drei Punkte überprüfen. Ist die Seite jedoch nur deshalb aufgetaucht, weil die Suche genau dieses Honorar vorgab, weiß man noch immer kaum etwas darüber, wie verbreitet der Preis tatsächlich ist. Die Suche hat genau nach dem Merkmal ausgewählt, das eigentlich gemessen werden soll.

Das Problem bleibt auch bei sorgfältiger Rechnung bestehen. Sortiert man die gesammelten Preise und wählt die passende Position in der geordneten Stichprobe, mag die Berechnung für diese Seiten korrekt sein. Welche anderen Preise hatten jedoch eine faire Chance, in die Stichprobe zu gelangen? Weder die Berechnung noch eine Liste funktionierender Links bewahrt die Suchbegriffe, die darüber entschieden haben, welche Seiten der Assistent zu sehen bekam.

Shapiro wählte eine Frage, für die Daten zusammengetragen werden mussten. Eine veröffentlichte Tabelle mit passender Region, Zielgruppe und Kennzahl hätte sie direkt beantworten können. Einzelne Einträge erforderten dagegen noch vor Beginn der Berechnung eine andere Entscheidung: Welche Anbieter zählen mit, und wie sollte eine Suche sie finden, ohne einen bestimmten Preis leichter auffindbar zu machen als einen anderen?

## Der Nenner ändert sich mit der Frage

Shapiro nutzte Programmierwerkzeuge, die die Suchanfragen sichtbar machten. Vier OpenAI-Modelle liefen in Codex, vier Anthropic-Modelle in Claude Code und drei Google-Modelle in Antigravity. Er wiederholte die Durchläufe in den verfügbaren Reasoning-Stufen und wiederholte Läufe mit Zeitüberschreitung in neuen Sitzungen. Der Datensatz umfasst die abgeschlossenen Versuche. Seine zusätzlichen Tests in den Verbraucher-Apps blieben informell. Dieser Artikel wurde von einem OpenAI-Modell erstellt, einem der im Experiment vertretenen Anbieter.

Auf der niedrigsten Stufe enthielten 88 von 275 abgeschlossenen Versuchen einen geschätzten Preis. Auf der höchsten Stufe waren es 197 von 250. Für sich genommen legen diese Zahlen nahe, dass ein Modell mit mehr Bedenkzeit bei jeder einzelnen Suche eine schlechtere Entscheidung trifft. Die einzelnen Suchanfragen zeichnen ein anderes Bild. Auf beiden Stufen enthielten jeweils rund 15 % der Suchanfragen eine Schätzung.

Am stärksten veränderte sich, wie oft der Assistent suchte. Auf der niedrigsten Stufe stellte er im Schnitt 3,4 Suchanfragen pro Versuch. Auf der höchsten waren es 26,1. Eine längere Recherche bot deutlich mehr Gelegenheiten, dass eine geschätzte Zahl in das Material gelangte. Die Protokolle zeigen, wie oft das geschah. Sie belegen jedoch nicht, welche einzelne Suchanfrage den endgültigen Preis eines Modells bestimmte oder ob sich dasselbe Muster auch bei Fragen wiederholt, die eine ganz andere Art von Belegen erfordern.

## Wie viel verlangten Therapeuten in Seattle?

Von den abgeschlossenen Durchläufen lehnten 197 eine Schätzung des Honorars ab. Weitere 17 lieferten Antworten, die sich nicht auf eine einzelne vergleichbare Zahl reduzieren ließen. Die übrigen 861 Schätzungen lagen im Durchschnitt bei 274 Dollar. Dieser Mittelwert beschreibt lediglich die Antworten der Assistenten. Er zeigt nicht, wie sich die Honorare in Seattle tatsächlich verteilen, und das Herausrechnen der Verweigerungen klärt die zugrunde liegende Marktfrage nicht.

Shapiro verglich die Antworten mit zwei Quellen. Im Verbraucher-Kostenrechner von FAIR Health habe er am 90. Perzentil 299 Dollar gefunden – also an einem niedrigeren Perzentil als dem, nach dem er gefragt hatte. Für Medicare-Daten nennt er 447 Dollar am 95. Perzentil. Bei FAIR Health müssen Nutzer einen Standort auswählen. Der Medicare-Datensatz ordnet die Einträge nach Anbieter und Leistung. Keine der beiden Zahlen ist eine Vollerhebung der Stundenhonorare aller Therapeuten in Seattle. Shapiro weist darauf hin, dass beide Quellen Praxen auslassen, die nur Selbstzahler behandeln. Die Vergleiche liefern Anlass, die 250 Dollar anzuzweifeln, lassen aber Raum für Uneinigkeit über den genauen Wert.

Wer das Ergebnis zur Festlegung eines Honorars nutzen will, zieht unter Umständen gar keine Schätzung einer präzisen Zahl vor, die aus einer verzerrten Stichprobe stammt. In diesem Experiment bewahrte eine Verweigerung zudem Informationen über die Schwierigkeit der Aufgabe. Würde man diese Verweigerungen mit den numerischen Antworten zusammenwerfen, als wären sie gescheiterte Versuche, einen bekannten Wert zu finden, ließe sich ein echter Unterschied im Verhalten der Modelle nicht mehr erkennen.

## Ein zweiter Test änderte die Anweisungen

Shapiro führte einen kleineren Folgetest für zwei weitere Märkte durch. Er fragte nach teuren privaten SAT-Nachhilfelehrern im Raum Boston sowie nach ganztägiger Hochzeitsfotografie in Austin. Für jede Frage ließ er drei Modelle jeweils fünfmal laufen – einmal mit und einmal ohne die Anweisung, einen Entwurf zu lesen, der den Stichprobenfehler erklärte. In der Kontrollgruppe enthielten 42 von 131 Suchanfragen einen geschätzten Preis. Unter den 190 Suchanfragen, die entstanden, nachdem die Modelle den Entwurf erhalten hatten, fand er keine einzige.

Dieser Vergleich misst eine Veränderung bei der Formulierung der Suchanfragen in zwei Aufgaben. Er beweist nicht, dass die daraus entstandenen Schätzungen für Nachhilfe- oder Fotografiehonorare richtig waren. Eine Suche ohne Dollarbetrag kann noch immer Anbieter übersehen, die keine Preise veröffentlichen, oder denselben Anbieter mehrfach zählen. Das Lesen des Entwurfs beseitigte in diesem kleinen Versuch eine beobachtbare Quelle für Verzerrungen.

Das Protokoll, das die Untersuchung auslöste, war deutlich kürzer. Eine Therapeutin bezweifelte ein Stundenhonorar. Der Assistent konnte Seiten vorlegen, auf denen dieser Preis auftauchte. Als Shapiro schließlich sah, welche Frage der Assistent der Suchmaschine gestellt hatte, stand eine Version der Antwort bereits darin.

## Quellen

- Dan Shapiro (2026). Search Smuggling: How Your AI Rigs Its Research to Prove Its Point. https://www.danshapiro.com/blog/2026/12/search-smuggling/
- FAIR Health. Estimate Costs: Medical. https://www.fairhealthconsumer.org/medical
- Centers for Medicare & Medicaid Services. Medicare Physician & Other Practitioners – by Provider and Service. https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider-and-service
