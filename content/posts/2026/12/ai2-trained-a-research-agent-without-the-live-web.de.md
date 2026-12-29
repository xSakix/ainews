+++
title = "Ai2 trainiert einen Forschungsagenten ohne das Live-Web"
slug = "ai2-trainiert-einen-forschungsagenten-ohne-das-live-web"
description = "Ai2 trainierte seinen 4B-Agenten DR Tulu 2 in lokal simulierten Suchumgebungen und senkte die angegebenen Suchkosten von 4.548 auf 17,52 Dollar. Die offene Veröffentlichung zeigt, wie kontrolliertes Üben den Zugriff auf das Live-Web während des Trainings ersetzen kann, stützt die Aussage zur Übertragbarkeit bislang jedoch auf Vergleichstests der Autoren."
tags = ["research", "agents", "models"]
date = 2026-12-02T03:58:34+01:00
draft = false
+++

Ein Forschungsagent begann mit einer Frage über Wasserschweine. Er durchsuchte 35-mal eine Sammlung wissenschaftlicher Arbeiten, las 17 Seiten und trug 75 Fakten aus 50 Dokumenten zusammen. Anschließend verfasste er eine neue Forschungsfrage, ein Bewertungsschema mit 20 Punkten sowie den Suchpfad, dem ein weiterer Agent folgen müsste.

Dieses Beispiel stammt aus dem neuen Framework DR-Anything von Ai2, das Übungsumgebungen für Deep-Research-Agenten erzeugt. Ai2 nutzte diese Umgebungen, um DR Tulu 2 zu trainieren, ein Modell mit 4 Milliarden Parametern, das sucht, liest und Berichte verfasst. Das Institut veröffentlichte die Gewichte, den Code, die Trainingsdaten und die Umgebungen am 1. Dezember.

## Die Suche wurde zum Engpass im Training

Deep-Research-Agenten lernen durch wiederholte Versuche. Sie stellen Suchanfragen, öffnen Seiten, sammeln Belege und erhalten eine Belohnung für die endgültige Antwort. Laut Ai2 kann dieser Prozess mehr als 100 Suchvorgänge für einen einzelnen Versuch und rund zehn Millionen Anfragen über einen Trainingslauf hinweg erfordern.

Das ursprüngliche DR Tulu durchsuchte das Live-Web über kommerzielle APIs. Ai2 erklärt, die Suchkosten hätten sich auf rund 5.000 Dollar pro Lauf belaufen. Zudem ließen Ratenbegrenzungen die Trainingshardware warten: In dem Vergleich, auf dem DR Tulu 2 beruht, wartete ein Durchlauf im Live-Web im Durchschnitt 186 Sekunden auf Suchergebnisse.

DR-Anything verlagert diese Aktivität in eine lokale Umgebung. Es beginnt mit einer Dokumentensammlung und einer kleinen Menge an Ausgangspunkten, etwa Namen, Fakten oder von Nutzern geöffneten Dokumenten. Ein vortrainierter Forschungsagent durchsucht die Sammlung, trägt Belege zusammen und erstellt Fragen. Kurze Fragen erhalten Referenzantworten; längere Berichte erhalten Bewertungsschemata.

Das Framework überlässt dem Agenten keinen bereinigten Ordner mit stützenden Dokumenten. Für jede erzeugte Frage schlägt es wahrscheinliche Suchanfragen vor, ruft die zehn besten Ergebnisse ab und fügt diese Seiten der Sammlung hinzu. Ablenkendes und irrelevantes Material bleibt in der Umgebung. Die lokale Suchmaschine nutzt BM25, ein etabliertes Verfahren zum Begriffsabgleich, das schwächer ist als moderne semantische Suche, aber günstig genug für den Betrieb im großen Maßstab.

## Eine schwächere Suchmaschine machte das Üben schwerer

Ai2 hielt die Suchkomponente bewusst einfach. Wenn Belege leicht zu finden sind, kann ein Modell erfolgreich sein, ohne zu lernen, wie man eine Anfrage umformuliert oder einer längeren Spur folgt. Eine schwächere Suchkomponente zwingt die Strategie dazu, mehr Suchen auszuprobieren, mehr Seiten zu lesen und zu entscheiden, wann die Belege ausreichen.

Das Team baute drei Umgebungen auf. General Web trainierte den Agenten darin, Belege über verschiedene Quellen hinweg zu verknüpfen. Finance nutzte lange Finanzdokumente. Science verlangte die Zusammenführung von Forschungsergebnissen. DR Tulu 2 basierte auf Qwen3.5-4B und wurde per bestärkendem Lernen (Reinforcement Learning) nacheinander in diesen Umgebungen trainiert.

Anders als bei mehreren offenen Forschungsagenten verzichtete das Verfahren auf überwachte Feinabstimmung (Supervised Fine-Tuning) anhand von Lehrerantworten sowie auf Destillation aus einem größeren Modell. Jede Umgebung stellte zwei Werkzeuge bereit. Search lieferte Textausschnitte aus zehn Ergebnissen. Webterminal rief vollständige Seiten ab und ließ den Agenten diese mit gewöhnlichen Kommandozeilen-Werkzeugen wie `grep` und `head` untersuchen.

Der Aufbau unterstützte ein Kontextfenster von 128.000 Token und bis zu 150 Werkzeugaufrufe pro Versuch. Frühere offene Agenten wurden dem Vergleich von Ai2 zufolge meist mit Kontextfenstern von 16.000 bis 64.000 Token trainiert und erlaubten mitunter nur zehn Werkzeugaufrufe.

## Die Kosten verlagerten sich von den Anfragen zur Vorbereitung

Ai2 berichtet, dass der Aufbau und die Nutzung der simulierten Umgebungen 17,52 Dollar an Gebühren für Such-APIs gekostet hätten, verglichen mit 4.548 Dollar für ein entsprechendes Training im Live-Web. Die Suchanfragen während des Trainings liefen anschließend lokal. Die durchschnittliche Wartezeit auf Suchergebnisse sank von 186 Sekunden auf 0,8 Sekunden.

Die Ersparnis macht die Umgebung nicht kostenlos. Dokumente müssen gesammelt, indexiert und gespeichert werden. Ein leistungsfähiges Modell erzeugt die Fragen und Bewertungsschemata. Das Training beansprucht weiterhin Beschleunigerzeit. Der Vergleich isoliert die laufenden Suchkosten und die Verzögerung, die sie bei langen Agentendurchläufen verursachen.

Lokale Umgebungen verändern zudem, was Forscher kontrollieren können. Sie können die Dokumente prüfen, die eine Belohnung ausgelöst haben, die Suchergebnisse eines Agenten reproduzieren und spezialisierte Sammlungen zusammenstellen. Ai2 berichtet, dass bereits 100 erzeugte Fragen die Leistung in einem neuen Forschungsgebiet verbessert hätten.

Kontrolle schafft ein weiteres Risiko. Ein Agent könnte die Eigenheiten des Simulators statt einer allgemeinen Forschungsstrategie erlernen. Der zentrale Test war daher, ob eine mit lokaler BM25-Suche trainierte Strategie auch im Live-Web funktionieren würde.

## In den Tests von Ai2 gelang die Übertragung

Ai2 trainierte vergleichbare Agenten mit denselben Fragen sowohl mit simulierter als auch mit Live-Suche. Nach 200 Aktualisierungen erzielte der simulierte Agent bei BrowseComp 37,3 Punkte gegenüber 34,4 Punkten beim Training im Live-Web. Bei FinSearchComp erreichte er 53,5 gegenüber 49,1 und bei FrontierScience-Research 23,7 gegenüber 22,7 Punkten. Im Durchschnitt über alle drei Tests kam die simulierte Strategie bei der Bewertung im Live-Web auf 38,2 Punkte, verglichen mit 35,4 Punkten für den im Live-Web trainierten Agenten.

Die Autoren beschreiben dieses Ergebnis so, dass keine Lücke zwischen Simulation und realer Umgebung beobachtet worden sei. Das ist enger gefasst als die allgemeine Behauptung, synthetisches Üben lasse sich stets übertragen. Dasselbe Team wählte die Umgebungen aus, führte das Training durch und wertete drei Vergleichstests (Benchmarks) aus. Das Ergebnis wurde bislang nicht unabhängig repliziert.

Über eine breitere Auswahl von zehn Benchmarks hinweg meldet Ai2 für DR Tulu 2 einen Durchschnittswert von 49,3. Das Ausgangsmodell erreichte 30,8. Tongyi DeepResearch mit einem separaten Seitenzusammenfasser kam auf 39,6, womit das neue Modell 9,7 Punkte vorne lag. Bei BrowseComp-Plus blieb Tongyi mit 53,6 zu 53,1 knapp vorn.

Die Größe macht den Vergleich interessant. DR Tulu 2 hat 4 Milliarden Parameter. In derselben Tabelle nennt Ai2 49,3 für das 397 Milliarden Parameter große Qwen3.5-397B-A17B, ein Unterschied von 0,9 Punkten. Ein proprietäres System liegt weiterhin vorn: GPT-6.1 Sol erzielte über neun Such-Benchmarks hinweg 65,7 gegenüber 48,8 für DR Tulu 2.

Das sind die Messungen von Ai2. Einige Vergleichsmodelle nutzen einen Seitenzusammenfasser mit 30 Milliarden Parametern, der zwischen 2,0 und 11,7 Punkte hinzufügen kann. Preisvergleiche gehen von zwischengespeicherten Prompts aus und setzen für nachtrainierte Agenten die Preise ihrer Basismodelle an. Die veröffentlichten Artefakte machen die Angaben überprüfbar, doch erst eine Reproduktion wird zeigen, welcher Anteil auf das Modell, die Umgebungen und die Evaluierungsumgebung entfällt.

## Eine Trainingsumgebung wird zum Produkt

Die Veröffentlichung behandelt die Umgebung als Teil des Modells. DR-Anything enthält die Werkzeuge, die Seiten sammeln, Aufgaben erstellen, Bewertungskriterien aufbauen und die Suche bereitstellen. Entwickler können die Sammlungen von Ai2 durch eigene Finanz-, Wissenschafts- oder interne Dokumente ersetzen und anschließend einen Agenten auf Fragen trainieren, die sich aus dieser Sammlung beantworten lassen.

Dieser Ansatz ähnelt Simulationen in der Robotik und generierten Repositories für Programmieragenten. Das Modell lernt in einer Welt, die Forscher zurücksetzen, untersuchen und reproduzieren können, bevor es in die weniger kontrollierte Welt eintritt, in der es eingesetzt werden soll. Das wertvolle Artefakt ist daher mehr als ein einzelner 4B-Checkpoint. Es ist eine Methode, um Übungssituationen herzustellen, ohne für jede Live-Interaktion zu bezahlen.

Die Frage nach den Wasserschweinen endete als eigene kleine Umgebung: 73 zusätzliche Webseiten, elf simulierte Suchanfragen und ein aus den Belegen zusammengestelltes Bewertungsschema. Als der nächste Agent daraus zu lernen begann, fiel keine Rechnung für die Live-Suche an.

## Quellen

- Ai2. (2026). *Introducing DR Tulu 2: An Open Deep Research Agent Trained in Diverse Simulated Environments*. https://allenai.org/blog/dr-tulu2

- Ai2. (2026). *DR Tulu 2 Code and Training Infrastructure*. https://github.com/allenai/dr-tulu

- Ai2. (2026). *DR-Tulu2-4B Model Card*. https://huggingface.co/allenai/DR-Tulu2-4B

- Robertson, S., & Zaragoza, H. (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*. https://doi.org/10.1561/1500000019
