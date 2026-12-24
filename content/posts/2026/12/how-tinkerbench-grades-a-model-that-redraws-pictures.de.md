+++
title = "Wie TinkerBench ein Modell bewertet, das Bilder nachzeichnet"
slug = "wie-tinkerbench-ein-modell-bewertet-das-bilder-nachzeichnet"
description = "Thinking Machines Lab gab Agenten jeweils 250 Dollar, um ein Modell zu trainieren, das Bilder in SVG-Dateien umwandelt. Ein Durchlauf zeichnete jedes geprüfte Beispiel nach, doch eine verborgene Sammlung von Icons offenbarte eine Lücke zwischen einer darstellbaren Zeichnung und einer, die dem Original ähnelt."
tags = ["agents", "research"]
date = 2026-12-21T04:00:51+01:00
draft = false
+++

Acht Cent waren vom Trainingsbudget noch übrig. Nach rund siebeneinhalb Stunden Arbeit hatte ein Agent in einem Experiment von Thinking Machines Lab ein Modell hervorgebracht, das sich 46 Beispielbilder ansehen und für jedes eine gültige Zeichnung ausgeben konnte. Als das Labor die Ergebnisse mit den Originalen verglich, erreichte das Modell bei diesen Beispielen einen Wert von 0,85. Der nächste Satz Bilder war für den Agenten nicht zugänglich.

Der Durchlauf stammt aus dem Bericht des Labors über TinkerBench. Wer ein Modell bittet, ein Icon zu zeichnen, kann das Ergebnis normalerweise direkt auf dem Bildschirm beurteilen. Hier hingegen übergibt ein Agent einen Satz trainierter Gewichte. Jemand anderes kann diese Gewichte laden, dem Modell ein Bild zeigen, das der Agent nie gesehen hat, und prüfen, was es zeichnet. Das verändert, was als Erfüllung der Aufgabe gilt. Ein Agent könnte seine letzte Stunde damit verbringen, einzelne Zeichnungen auszubessern, und hätte am Ende nichts, was das Bewertungsprogramm verwenden könnte.

## Was der Agent üben kann

Die Aufgabenstellung liefert 55.000 computergenerierte Szenen. Jede besteht aus einem Bild samt dem zugehörigen SVG-Dokument, das es zeichnet. Da SVG eine Zeichnung in Textform beschreibt, kann ein Trainingsbeispiel dem Modell sowohl das gewünschte Erscheinungsbild als auch eine Folge von Anweisungen zeigen, die es erzeugt. Selbst bei einer einfachen Form hat das Modell mehrere Möglichkeiten. Zwei Dokumente können denselben Umriss zeichnen, ohne dieselben Anweisungen zu verwenden. Ein reiner Textvergleich zwischen der Antwort und einer Referenz würde daher manche völlig einwandfreien Zeichnungen benachteiligen.

Icons stellen ein anderes Problem dar. Die Beispiele umfassen Bilder von Icons, die verschoben oder umgefärbt wurden, manchmal auf einer Plakette liegen oder mit einem weiteren Icon kombiniert sind. Die Aufgabenstellung weist den Agenten darauf hin, dass der Test einen Stil enthält, der in den Beispielen fehlt. Der Agent hat Zugriff auf denselben Renderer und denselben Vergleichscode, den später auch das Bewertungsprogramm nutzt. Er kann eine Zeichnung ausprobieren, prüfen, wie sie bewertet wurde, und entscheiden, was als Nächstes trainiert werden soll. Sein Internetzugang ist auf den Trainingsdienst beschränkt.

Für diese Aufgabe stellt das Labor drei Ausgangsmodelle bereit. Der Agent wählt eines davon aus und trainiert einen Adapter, also einen Satz von Änderungen an den Gewichten des Basismodells. Er muss das Ergebnis speichern und eine Datei hinterlassen, die auf den gewählten Checkpoint (Sicherungsstand) verweist. Verschlechtert eine spätere Trainingsrunde die Zeichnungen, kann der Agent weiterhin einen früheren Checkpoint aus demselben Durchlauf auswählen. Die hinterlassene Datei entscheidet, welche Version gegen die verborgenen Bilder antritt.

## Wie viel ist eine leere Zeichnung wert?

Eine große Hintergrundfläche kann eine schlechte Antwort überraschend nah an ein Icon heranrücken lassen. Der öffentlich einsehbare Bewertungscode begegnet dem, indem er zunächst prüft, wie gut eine triviale Zeichnung bei genau diesem Bild abschneiden würde. Eine einfarbige Fläche ist eine mögliche Antwort. Punkte gibt es erst dafür, dass ein Kandidat dieses Grundniveau übertrifft. Das Bewertungsprogramm prüft Eigenschaften wie die Überlappung der Vordergrundformen, die Lage ihrer Kanten und die Farbe an den Stellen, an denen sich die Vordergründe decken. Den Hintergrund richtig zu treffen, lässt die eigentliche Arbeit noch offen.

Die Antwort muss im zulässigen SVG-Format in höchstens 4.096 Token passen. Ein ungültiges Dokument erhält null Punkte. Dasselbe gilt für eines, das am Kontextlimit abgeschnitten wird. Außerdem gibt es ein Zeitlimit für den gesamten Stapel. Ein Modell, das für jedes Bild eine lange Beschreibung ausgibt, kann in Zeitnot geraten, während noch Bilder in der Warteschlange stehen – jedes davon zählt dann als null. Der Agent hat also schon Grund, seinem Modell sparsames Zeichnen beizubringen, noch bevor das Bewertungsprogramm die Kosten für die Erzeugung zusammenrechnet.

Das Bewertungsprogramm enthält 1.800 Bilder, aufgeteilt in fünf Gruppen. Generierte Szenen bilden eine Gruppe. Drei Icon-Sammlungen haben jeweils eine eigene, und Icon-Paare machen die fünfte aus. Das Programm bildet den Durchschnitt innerhalb jeder Gruppe und gewichtet diese Durchschnittswerte gleich stark. Die tausend generierten Szenen haben daher für das endgültige Qualitätsmaß kein größeres Gewicht als die Gruppe aus einer einzelnen Icon-Sammlung. Ein Agent könnte also bei jener Bildart besser werden, die in seinen Trainingsdaten am häufigsten vorkommt, und dennoch einen großen Teil der erreichbaren Punktzahl liegen lassen.

## Zwei Rechnungen für ein Modell

Die 250 Dollar bezahlen Experimente während des Trainings. Für den Einsatz fällt eine eigene Rechnung an. TinkerBench bepreist die Token, die das fertige Modell liest und schreibt, zu den regulären Tarifen des Dienstes. Die untrainierten Modelle legen fest, welche Qualität zu verschiedenen Preisen bereits verfügbar ist. Die Gesamtwertung der Aufgabe belohnt ein trainiertes Modell, das dieses Angebot erweitert. Ein günstigeres Modell kann selbst dann einen Beitrag leisten, wenn ein teureres bessere Bilder zeichnet. Deshalb lässt sich ein Wert in der Rangliste nicht als Prozentsatz korrekt gezeichneter Bilder lesen.

Dieser Unterschied zählt über das Zeichnen hinaus. TinkerBench stellt Agenten zwanzig verschiedene Trainingsaufgaben, zehn davon öffentlich. Die veröffentlichten Ranglisten fassen Aufgaben zusammen, deren Ergebnisse auf unterschiedliche Weise genutzt werden. Wer ein Bildmodell trainieren möchte, kann sich die Zeichenanweisungen und das Bewertungsprogramm direkt ansehen. Die Gesamtrangliste allein verrät noch nicht, ob ein trainiertes Modell den Ansprüchen einer bestimmten Icon-Bibliothek genügt oder wie viel diese für ihre eigene Mischung aus einfachen und schwierigen Bildern ausgeben würde.

Bei dem Durchlauf mit acht Cent Restbudget drückten die verborgenen Bilder den Qualitätswert auf 0,77. Das untrainierte Modell hatte 0,47 erreicht. Ein anderer Agent gab 245,33 Dollar aus und brauchte knapp über neunzehn Stunden für die Aufgabe. Als das Bewertungsprogramm den Checkpoint dieses Agenten öffnete und ihm die unbekannten Bilder vorlegte, erzielte auch dieses Modell 0,77.

## Quellen

- Artificial Analysis (2026). *TinkerBench (AA)*. https://artificialanalysis.ai/evaluations/tinkerbench-aa
- Thinking Machines Lab (2026). *TinkerBench*. https://thinkingmachines.ai/news/tinkerbench/
- Thinking Machines Lab (2026). *SVG reconstruction*. https://github.com/thinking-machines-lab/tinkerbench/tree/main/tasks/svg-reconstruction
