+++
title = "Was ein totes Neuron sparen kann"
slug = "was-ein-totes-neuron-sparen-kann"
description = "Aktor Lab hat inaktive Neuronen in einem 240,53 GiB großen Modell-Checkpoint gezählt. Wie viel Speicherplatz sich zurückgewinnen lässt, hängt von einer heiklen Frage ab: Muss jeder Experte dieselbe Breite haben?"
tags = ["hardware", "tools"]
date = 2026-12-23T04:07:18+01:00
draft = false
+++

Schicht 16 stach bei der Prüfung hervor. In diesem Teil der Vorschauversion von Mistrals NemoChonk-Flash maß Aktor Lab 75,46 % der Experten-Neuronen als exakt inaktiv. Über alle 36 untersuchten Schichten hinweg lag der Wert bei 17,48 %. Wer entscheidet, ob das Modell auf einen Rechner passt, hat nun zwei recht unterschiedliche Prozentwerte vor sich, doch es fehlt weiterhin die entscheidende Zahl: wie viele Bytes die Software auf diesem Rechner weglassen kann.

Lasse und Niklas Lenz veröffentlichten die Prüfung zusammen mit weight-xray, einem Python-Werkzeug, das ein öffentlich zugängliches Modell untersuchen kann, ohne zuvor Hunderte Gigabyte auf der Festplatte zu speichern. Ein Checkpoint ist die Sammlung numerischer Gewichte, die ein Programm lädt, um ein trainiertes Modell auszuführen. Große Checkpoints sind auf mehrere Dateien verteilt. Der Header gibt dem Scanner an, wo ein Tensor beginnt, welche Form er hat und welche Art von Zahlen er enthält. Bei einem Server, der Anfragen für Byte-Bereiche akzeptiert, kann der Scanner diesen Teil der Datei anfordern.

## Welche Nullen zählen?

Eine einzelne Null in einer Spalte spart in der Regel nichts. Eine Spalte von Gewichten leitet die Ausgabe eines Zwischenneurons in die nächste Berechnung weiter. Ist jeder Eintrag in der Spalte null, leistet jeder mögliche Wert dieses Neurons im weiteren Verlauf denselben Beitrag: null. Diesen Beitrag zu entfernen, kann die Berechnung unverändert erhalten. Bleibt auch nur ein einziger Eintrag bestehen, greift dasselbe Argument nicht mehr. Eine Datei kann sehr viele über ihre Spalten verstreute Nullen enthalten, ohne eine einzige vollständige Spalte zu bieten, die sich auf diese Weise entfernen ließe.

Selbst im Wort Null steckt eine Falle. Manche Formate unterscheiden in den gespeicherten Bits zwischen positiver und negativer Null. Beide tragen null bei, wenn sie mit einer gewöhnlichen endlichen Aktivierung multipliziert werden. Ein Scanner, der nur nach einem reinen Null-Bitmuster sucht, übersieht die negativen Nullen. Bei Formaten, die beide Vorzeichen zulassen, berücksichtigt weight-xray diese Kodierung, bevor es entscheidet, ob eine Spalte leer ist. Zudem kennzeichnet es Schätzungen, die aus Stichproben stammen. Eine Stichprobe kann eine Prüfung erschwinglich machen, verwandelt aber den nie gelesenen Teil nicht in eine Beobachtung.

Die Autoren liefern eine Kontrollmessung, die den Unterschied greifbar macht. Ihre Prüfung eines DeepSeek-Checkpoints ergab 11,66 % gewöhnliche Vier-Bit-Nullwerte und null tote Neuronen unter den 368.640 untersuchten. In der kleineren Vorschauversion NemoChonk-Nano deutete die schnelle Stichprobe indes auf etwa 3,39 % tote Neuronen hin. Die vollständige Zählung über 28 Schichten kam auf 1,90 %. Ein Entwickler, der die Dateigröße mit dem ersten Prozentwert multiplizierte, würde bereits mit der falschen Schätzung arbeiten, noch bevor das Dateilayout überhaupt berücksichtigt ist.

## Der breiteste Experte bestimmt die Größe

Angenommen, zwei Experten beginnen mit jeweils acht Spalten. Der eine kann vier Spalten abgeben, der andere nur eine. Würde man beide getrennt packen, blieben beim ersten vier Spalten und beim zweiten sieben, insgesamt elf. Ein Loader, der für beide dieselbe Breite erwartet, benötigt zweimal Platz für sieben Spalten. Er kann zwei von sechzehn Spalten zurückgewinnen, obwohl einzeln betrachtet fünf Spalten entfernbar waren. Diese Rechnung erklärt, warum die Zahl im Bericht des Scanners stimmen und dennoch zu hoch ansetzen kann, wie viel eine bestehende Installation sparen kann.

Reale Implementierungen runden Breiten zudem auf ein Vielfaches auf, das ihre Kernel effizient verarbeiten können. Für die Flash-Vorschau schätzen die Autoren eine Einsparung von 35,10 GiB, wenn jeder Experte unabhängig schrumpfen kann und Breiten nicht gerundet werden müssen. Verlangt man Vielfache von 128, sinkt die Schätzung auf 34,27 GiB. Behält man diese Ausrichtung bei und verlangt zusätzlich eine einheitliche Breite, bleiben 17,63 GiB. Wer eine Standard-Inferenz-Engine nutzt, für den kommt dieser letzte Wert der verfügbaren Option am nächsten. Alle drei sind Layout-Berechnungen für denselben Checkpoint.

Die Alternative besteht darin, festzuhalten, wo jeder Experte beginnt und wie breit er ist. Weight-xray kann dieses Verzeichnis zusammen mit den verdichteten Gewichten speichern. Um es zu lesen, ist eine Engine erforderlich, die diese Anordnung versteht. Eine kleinere Datei auf der Festplatte sorgt allein noch nicht dafür, dass eine Standardinstallation sie akzeptiert. Ebenso wenig bestimmt ihre Größe, wie viel Speicher ein langes Gespräch verbraucht. Die Daten, die ein laufendes Modell über frühere Token vorhält, belegen zusätzlich zu den Gewichten Speicher.

## Welche Prüfungen die kleinere Datei bestand

Das Projekt enthält einen weiteren aufschlussreichen Test an einem NVIDIA-Modell mit acht Milliarden Parametern. Diesmal ließen die Autoren auch Gewichte gelten, die sehr nahe bei null liegen. Das verändert die Aussage. Ein exakt verschwindender Beitrag lässt sich durch Analyse der Berechnung entfernen. Ein winziger Beitrag bleibt jedoch ein Beitrag, und seine Bedeutung hängt von den Eingaben ab. Das Prüfprogramm des Projekts vergleicht stichprobenartig ausgewählte Blöcke anhand synthetischer Eingaben. Es lässt nicht das gesamte Modell einen durchgängigen Sprach-Vergleichstest (Benchmark) durchlaufen.

Im protokollierten Test sparte die Zulassung unterschiedlicher Breiten pro Schicht rund 0,145 GiB. Eine durchgehend einheitliche Breite sparte nichts, weil einige spätere Schichten alle ihre ursprünglichen Spalten benötigten. Die Blockvergleiche bestanden die numerischen Prüfungen des Projekts. Die abschließende Hardware-Schätzung im Bericht lässt sich leicht übersehen: Vor dem Ausdünnen (Pruning) hatte die empfohlene Grafikkarte für den angegebenen 128K-Kontext 24 GB Speicher. Nach dem Pruning hatte sie immer noch 24 GB.

## Quellen

- Aktor Lab (2026). *Weight-xray audit and pruning results*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/README.md
- Aktor Lab (2026). *Checkpoint pruner*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/weight_xray/pruner.py
- Aktor Lab (2026). *Pruner and structural verification tests*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/tests/test_pruner_v040.py
