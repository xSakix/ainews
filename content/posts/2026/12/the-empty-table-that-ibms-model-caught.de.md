+++
title = "Die leere Tabelle, die IBMs Modell abfing"
slug = "die-leere-tabelle-die-ibms-modell-abfing"
description = "IBM hat ein kleines Modell darauf trainiert, Prüfungen für eine Anfrage zu schreiben, bevor es sie zu beantworten versucht. Eine fehlende Zeile zeigt, was der Ansatz beheben kann. Zwei Arten, dieselbe Tabelle zu bewerten, zeigen, wo seine Verlässlichkeit endet."
tags = ["research", "tools", "models"]
date = 2026-12-15T04:05:00+01:00
draft = false
+++

Der Mond kann am Tag sichtbar sein. In einem Beispiel, das IBM Research am 14. Dezember veröffentlichte, lautete die Aufgabe, das in einer Tabelle zu erklären. Eine Spalte sollte jeweils den Grund nennen und eine andere ihn erläutern. Jede Zelle durfte höchstens 20 Wörter enthalten. Die erste Antwort hatte eine Überschrift. Darunter stand nichts.

Ein gewöhnlicher Chat hätte an dieser Stelle enden können, sodass die fragende Person auf die Auslassung hätte hinweisen müssen. In der Demonstration von IBM hatte ein kurzes Python-Programm bereits die Bedingungen festgelegt, unter denen eine Antwort akzeptiert wird. Eine Prüfung stellte fest, dass es zu wenige Zeilen für eine Tabelle gab. Eine weitere suchte nach einer Erklärung zum Mond und fand keine. Das System versuchte es erneut. Die nächste Antwort enthielt drei Zeilen mit Gründen und Erläuterungen.

## Wer schreibt den Test?

Die Forschenden hatten einen Generator auf Basis eines Granite-Sprachmodells trainiert. Seine Aufgabe bestand darin, eine Anfrage zu lesen und ein Programm zu schreiben, das sie erfüllt. Das Programm konnte einen Teil der Arbeit in Python erledigen und andere Aufgaben an ein Modell übergeben. Außerdem konnte es einen bestimmten Aufruf mit einer Prüfung verknüpfen. IBM nutzte dafür Mellea, eine Open-Source-Bibliothek zur Verbindung gewöhnlicher Programmlogik mit Modellaufrufen. Ein Entwickler, der das Mond-Beispiel untersucht, kann sehen, welche Bedingungen erfüllt sein müssen, bevor das Programm das Ergebnis akzeptiert.

Der Unterschied zwischen zwei dieser Bedingungen lässt sich beim Lesen einer fertigen Tabelle leicht übersehen. Wörter zu zählen ist eine Aufgabe, die Python selbst erledigen kann. Die Prüfung kann eine Zelle erkennen, die ihr Limit überschreitet, und dem nächsten Versuch einen konkreten Grund nennen, sie zu kürzen. Zu entscheiden, ob ein kurzer Satz die Sichtbarkeit am Tag tatsächlich erklärt, ist eine andere Aufgabe. In dem Beispiel überträgt das Programm dieses Urteil einem Modell. Beide Prüfungen liefern ein Ergebnis. Nur eine davon lässt sich durch Zählen klären.

Vor beiden Urteilen steht jedoch eine Entscheidung. Jemand muss erkennen, was die Anfrage verlangt. Hier liegt diese Verantwortung beim Generator. Merkt er sich beide Spaltennamen, vergisst aber die Wortbegrenzung, kann eine Antwort jeden Test des Programms bestehen und dennoch gegen die Anfrage verstoßen. Wer das Ablaufprotokoll prüft, kann die Prüfungen mit dem ursprünglichen Wortlaut vergleichen. Ein grünes Ergebnis allein enthält keinen Hinweis auf eine Anforderung, aus der nie ein Test geworden ist.

## Wie ein Modell lernt, ein Programm zu schreiben

Shanmukha Guttula und Kollegen beschrieben die Methode in einem Preprint (Vorabveröffentlichung) vom 4. Dezember. Das Team trainierte Adapter, während die zugrunde liegenden Granite-Gewichte unverändert blieben. In der ersten Phase erzeugte ein größeres Modell Beispiele, die Anweisungen mit Programmen kombinierten. Das Team behielt Programme bei, die liefen und Qualitätsprüfungen bestanden. Es verwendete rund 34.000 Paare für den Generator mit drei Milliarden Parametern und 24.000 für den mit acht Milliarden Parametern. In einer weiteren Phase erzeugte und führte es für jede Anweisung mehrere vorgeschlagene Programme aus.

Ein Programmierer weiß normalerweise im Voraus, zu welcher Funktion ein Test gehört. Hier entscheidet der Generator auch, wie viele Modellaufrufe die Aufgabe erfordert, wo die Prüfung steht und welcher Aufruf wiederholt wird, wenn ein Ergebnis durchfällt. Das gesamte Programm erneut laufen zu lassen, würde Arbeit verwerfen, die bereits bestanden hat. Das Programm selbst neu zu erzeugen, würde dem System sogar eine neue Gelegenheit geben, die Erfolgsbedingungen zu ändern. Bleibt das Programm unverändert, kann ein Beobachter eine reparierte Antwort von einem leichteren Test unterscheiden.

Die Autoren probierten einfachere Alternativen aus. Das Basismodell ohne dieses Training Programme schreiben zu lassen, eine Feinabstimmung (Fine-Tuning) allein auf Antworten sowie die Aufforderung, eigene Antworten zu kritisieren und zu überarbeiten, erreichten nicht die gleichen Fortschritte beim Befolgen von Anweisungen. Ein separater Agent, der eine Anfrage in Teilaufgaben zerlegte und das Gesamtergebnis prüfte, schnitt bei der kleineren Modellgröße schlechter ab als direkte Antworten und erreichte bei der größeren in etwa deren Niveau. Arbeit in Schritte aufzuteilen, reichte in diesen Vergleichen nicht aus.

## Was ein weiterer Versuch brachte

Der sinnvolle Vergleich für einen weiteren Versuch ist, was das System mit der zusätzlichen Rechenleistung sonst hätte tun können. In einem Experiment ließ IBM die erzeugten Programme unverändert und führte sie mit und ohne lokale Reparatur aus. Auf sieben Vergleichstests (Benchmarks) zum Befolgen von Anweisungen gewann das kleinere Modell gegenüber direkten Antworten bereits vor der Reparatur 2,0 Punkte hinzu. Die Reparatur brachte weitere 2,3 Punkte. Beim größeren Modell lagen die entsprechenden Zuwächse bei 1,9 und 1,7 Punkten.

Die Forschenden erzeugten außerdem mehrere vollständige Antworten und wählten die beste aus. In ihrem Vergleich verbrauchte die lokale Reparatur bei der kleineren Modellgröße rund 188 zusätzliche erzeugte Token pro Aufgabe, gegenüber rund 495 bei der Auswahl der besten aus mehreren Antworten. Letztere erzielte beim Befolgen von Anweisungen etwas höhere Gewinne. Diese Token-Zahlen schließen die modellbasierte Überprüfung ein. Sie sind Durchschnittswerte über zehn Benchmarks und messen erzeugten Text, sodass sie nicht klären können, wie lange Nutzer warten müssten. Auch die Sampling-Einstellungen unterschieden sich zwischen den Methoden.

Über zehn Benchmarks in der Hauptbewertung erreichte das kleinere Modell mit erzeugten Programmen im Schnitt 47,2 Punkte und kam damit nah an die 48,4 Punkte heran, die das größere Modell bei direkten Antworten erzielte. Auch das größere Modell verbesserte sich mit derselben Methode. Anfragen mit zählbaren Bedingungen ließen sich besonders gut reparieren. Es macht einen konkreten Unterschied, einem Modell zu sagen, eine Antwort wirke schwach, oder genau die Zelle zu benennen, die ein vorgegebenes Limit überschritten hat.

## Zwei Bewerter lesen dieselben Antworten

Beim Tabellen-Benchmark TreB entwickelten sich der exakte Abgleich und die modellbasierte Bewertung in entgegengesetzte Richtungen. Beim Modell mit acht Milliarden Parametern stieg der Wert für den exakten Abgleich von 0,1 auf 19,0. Der Wert des Bewertungsmodells fiel von 60,8 auf 58,4. Das kleinere Modell zeigte dieselbe Gegenläufigkeit. Eine Evaluierung, die nur den exakten Abgleich ausgewiesen hätte, hätte das übersehen. Nur den Wert des Bewertungsmodells anzugeben, hätte wiederum verdeckt, dass sich verändert hat, wie oft die Ausgabe der erwarteten Antwort entsprach.

In der online bereitgestellten Demonstration von IBM lassen sich das erzeugte Programm und das Protokoll der Wiederholungen einsehen. Ein weiterer Durchlauf kann andere Prüfungen hervorbringen, und selbst wenn alle erlaubten Wiederholungen ausgeschöpft sind, kann noch eine unbefriedigende Antwort zurückbleiben. In dem aufgezeichneten Mond-Beispiel lässt sich der erste Fehler ohne jedes Astronomiewissen überprüfen. Es gibt zwei Spaltennamen und keine Zeilen. Beim zweiten Versuch steht endlich etwas unter den Überschriften, das sich beurteilen lässt.

## Quellen

- Guttula, S., et al. (2026). *Programmatic Inference: Compiling Language-Model Requests into Self-Verifying Programs*. https://arxiv.org/abs/2612.08326
- IBM Research (2026). *Programmatic Inference: Compiling Requests into Self-Verifying Programs*. https://huggingface.co/blog/ibm-research/programmatic-inference
- Mellea contributors. *Mellea: a library for writing generative programs*. https://github.com/generative-computing/mellea
