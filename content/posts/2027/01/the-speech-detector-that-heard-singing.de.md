+++
title = "Der Sprachdetektor, der Gesang hörte"
slug = "der-sprachdetektor-der-gesang-hoerte"
description = "Ein 18 KiB großer Detektor schlug ein neuronales Modell in einem Sprachtest und verlor bei echten Aufnahmen. Eine saubere Stimme, die für Gesang gehalten wurde, zeigte seinen Autoren genau, was zu ändern war."
tags = ["research", "projects"]
date = 2027-01-02T04:05:09+01:00
draft = false
+++

Eine saubere Sprachaufnahme bereitete dem Detektor mehr Schwierigkeiten als eine verrauschte Fassung desselben Materials. Bei der sauberen Probe markierte das Programm nur in 15,3 % der Zeit Sprache. Seine stärkste konkurrierende Erklärung war Gesang. Die Forscher konnten die Zahlen sehen, die dazu geführt hatten, und wagten daher ein Experiment, das bei einem abgeschotteten Sprachdienst schwierig wäre. Sie behielten das saubere Beispiel bei und tauschten ausgewählte Messwerte gegen Messwerte aus der verrauschten Aufnahme aus.

Jiasheng Zhuang, Yuan-Hang Zhang und Xinghan Chen beschreiben das Experiment in einem Preprint (Vorabveröffentlichung) vom Dezember über code-vad, einen Detektor für Sprachaktivität im laufenden Datenstrom. Seine Aufgabe gehört zu den unauffälligsten in einer Sprachschnittstelle. Bevor eine Spracherkennung einen Satz in Wörter umwandeln kann, muss etwas entscheiden, in welchen Abschnitten des eingehenden Datenstroms jemand sprechen könnte. Code-vad trifft diese Entscheidung in Abschnitten von zehn Millisekunden mithilfe einer C-Bibliothek, die nach dem Stripping 17,9 KiB belegt. Ein System kann sie ausführen, ohne eine Laufzeitumgebung für neuronale Netze zu laden.

## Jeweils zehn Millisekunden

Das Tor kann auf zwei Arten versagen. Öffnet es sich für Hintergrundgeräusche, muss der nächste Teil des Systems Geräusche verarbeiten, die niemand als Anweisung gemeint hat. Schließt es sich, während jemand spricht, erhält die Spracherkennung die fehlende Silbe möglicherweise nie. Ein Team kann den einen Fehler einfach dadurch verringern, dass es mehr vom anderen in Kauf nimmt. Deshalb lässt sich eine bloße Angabe zur Genauigkeit schwer einordnen. Entscheidend ist, wo das Team den Schwellenwert gesetzt hat und welche Geräusche während der Messung liefen.

Ein einfacher Lautstärkeschwellenwert hätte es mit einem Flüstern und einem lauten Lüfter besonders schwer. Die Autoren beschreiben einen Klang stattdessen über Muster, die sich unterschiedlich schnell verändern. Sie messen Aspekte der Tonhöhe, der harmonischen Struktur und der Bewegung im Signal und kombinieren diese Messwerte anschließend, bevor sie sie mit akustischen Klassen vergleichen. Die Klassen geben dem Programm mehr als nur ein einziges Bild davon, wie Sprechen klingen sollte. Leise Sprache, hallige Sprache und ein Dialog können auf unterschiedlichen Wegen zur selben Endentscheidung gelangen.

In der angepassten Stufe gibt es dreizehn Klassen, sechs für das Sprechen und sieben für andere Geräusche. Zu Letzteren gehören Gesang, Lachen, Musik und Brummen. Das ist eine Entscheidung darüber, was die Anwendung hören soll. Wer singt und wer spricht, nutzt jeweils eine menschliche Stimme. Ein System, das auf den Beginn eines gesprochenen Beitrags wartet, hat Grund, beides unterschiedlich zu behandeln. Bei der sauberen Aufnahme, mit der das Experiment begann, lag der Klassifikator genau bei dieser Unterscheidung falsch.

Die Implementierung ist klein genug, um bei ihrer Beschreibung zu einer irreführenden Abkürzung zu verleiten. Hier findet durchaus Lernen statt. Das Programm enthält 857 angepasste Parameter, auch wenn seine Signalverarbeitung in lesbarem C geschrieben ist und kein neuronales Netz ausgeführt werden muss. Die praktisch relevante technische Unterscheidung besteht darin, was zusammen mit der Anwendung ausgeliefert werden muss. Im Größenvergleich der Arbeit ist die bereinigte Bibliothek weniger als ein Hundertstel so groß wie allein die Gewichte von Silero v5. Vergleicht man gesamte Installationen, ergibt sich ein anderes Verhältnis, weil eine Laufzeitumgebung für neuronale Netze mit anderen Teilen einer Anwendung geteilt werden kann.

## Die Rangfolge ändert sich mit der Aufnahme

Die Autoren verglichen ihren Detektor mit Silero v5 und TEN VAD, zwei verfügbaren Systemen für dieselbe Aufgabe. Auf ihrem Entwicklungsdatensatz legten sie den Vergleich auf eine gemeinsame Auslassungsrate von 5 % fest. An diesem Punkt lag die Fehlalarmrate von code-vad bei 7,8 %, die von Silero bei rund 8,9 % und die von TEN bei rund 25 %. Ein Entwickler, dem es darauf ankommt, wie viel unerwünschtes Audiomaterial weitergereicht wird, kann diese Messung verstehen, ohne das Innenleben eines der drei Programme zu kennen. Sie beantwortet eine konkrete Frage an einem konkreten Betriebspunkt.

Der Entwicklungsdatensatz hatte den Autoren außerdem geholfen, das System abzustimmen. Eine abgeschottete Evaluierung auf zurückgehaltenen Testdaten stand noch aus. Bei realen Aufnahmen lag Silero nach einer anderen Kennzahl, der Fläche unter der ROC-Kurve (Receiver Operating Characteristic), mit 0,902 vor code-vad mit 0,850. Diese Kennzahl betrachtet alle Schwellenwerte gemeinsam. Sie fragt, wie zuverlässig ein Wert ein Sprachbeispiel über ein Nicht-Sprachbeispiel einordnen kann. Ein gut gewählter Schwellenwert auf vertrauten Daten und eine gute Trennung über eine andere Sammlung von Klängen hinweg sind zwei unterschiedliche Leistungen.

Ein Flüstern bot eine weitere Möglichkeit zu sehen, was die Verbesserung einer prominenten Kennzahl kostet. In einem Experiment gaben die Forscher allen dreizehn Klassen gleiche Ausgangsgewichte, statt ihre Anteile aus dem Training zu verwenden. Die Erkennungsrate (Recall) bei Flüstern stieg von 0,336 auf 0,819. Zugleich verwechselte der Detektor häufiger Lachen mit Sprechen und öffnete sich öfter während der Pausen in einem Flüstern. Alle dreizehn Ausgangsgewichte gemeinsam zu verändern, zeigt nicht, welches einzelne Gewicht dafür verantwortlich war. Es zeigt jedoch, wie ein scheinbar willkommener Gewinn an anderer Stelle hörbar werden kann.

## Zwei Hinweise zusammen

Bei der problematischen sauberen Stimme konnte das Team gezielter vorgehen. Es teilte die Messwerte in Gruppen auf und ersetzte jeweils eine Gruppe nach der anderen. Wurden nur die Bewegungsmesswerte aus der stärker verrauschten Fassung übernommen, stieg der als Sprache markierte Anteil auf 58 %. Die alleinige Übernahme der Tonhöhen- und Harmonikmesswerte drückte ihn dagegen sogar auf 10,7 %. Wer nach dem einen fehlerhaften Merkmal sucht, hätte dort möglicherweise aufgehört und die Tonhöhe als vielversprechenden Ansatzpunkt ausgeschlossen.

Dann ersetzten sie Bewegungs- und tonhöhenbezogene Messwerte gemeinsam. Der als Sprache markierte Anteil erreichte in diesem Beispiel 100 %. Der Eingriff machte aus der verrauschten Aufnahme weder ein besseres Mikrofon noch aus dem kleinen Detektor den Sieger bei realen Aufnahmen. Er machte jedoch das Zusammenspiel ausfindig, das bei einem reproduzierbaren Fehler den Ausschlag gegeben hatte. Bei der Originalaufnahme war das stärkste Votum des Programms an Gesang gegangen. Nach dem Austausch der beiden Gruppen ging das stärkste Votum an Sprache mit Hall.

## Quellen

- Silero Team. *Silero VAD*. https://github.com/snakers4/silero-vad
- TEN Framework. *TEN VAD*. https://github.com/TEN-framework/ten-vad
- Zhuang, J., Zhang, Y.-H., & Chen, X. (2026). *code-vad: Explainable Pure-Code Streaming Voice Activity Detection in 18 KiB of C99*. https://arxiv.org/abs/2612.49265
- Zhuang, J., et al. (2026). *code-vad*. https://github.com/cnbeining/code-vad
