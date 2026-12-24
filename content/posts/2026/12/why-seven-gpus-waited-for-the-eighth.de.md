+++
title = "Warum sieben GPUs auf die achte warteten"
slug = "warum-sieben-gpus-auf-die-achte-warteten"
description = "Ingenieure, die vLLM auf AMD-Hardware betrieben, hätten beinahe den Code für den Datenaustausch zwischen GPUs neu geschrieben. Das Nachrechnen der Bytes lenkte die Suche nach der Verzögerung an eine andere Stelle."
tags = ["hardware", "tools"]
date = 2026-12-22T04:09:17+01:00
draft = false
+++

In den ersten Ablaufprotokollen (Traces) eines Acht-GPU-Servers hatten die Ingenieure allen Grund, denselben Block auf dem Bildschirm einzukreisen. Die Operation, die Ergebnisse der acht Geräte zusammenführte, beanspruchte rund die Hälfte eines Schritts zur Verarbeitung eingehenden Texts. Ein Teilnehmer verbrachte etwa doppelt so viel Zeit in dieser Operation wie ein anderer. Das Team war kurz davor, sie neu zu schreiben, als jemand das günstigere Experiment durchführte. Man rechnete aus, wie viele Daten die Hardware tatsächlich bewegen musste.

Diese Operation, All-Reduce genannt, ist ein Treffpunkt in einer verteilten Berechnung. Jedes Gerät hat einen Teil eines Ergebnisses berechnet. Alle benötigen den zusammengeführten Wert, bevor sie fortfahren können. Ein Profiler kann aufzeichnen, wann jedes Gerät diesen Programmteil betritt und wieder verlässt. Er kann daher die Wahrheit über die verstrichene Zeit wiedergeben, selbst wenn die naheliegendste Erklärung für diese Zeit falsch ist. Das Gerät, das seine eigene Arbeit als erstes beendet, verbringt womöglich gerade deshalb am längsten in der Operation, weil es schnell war.

## Was konnten die Verbindungen übertragen?

Für einen Batch von 4.096 Eingabe-Token schätzte das Team ein Datenaufkommen von rund 39 Megabyte für einen zweistufigen Austausch. Damit räumte es der Kommunikationshypothese großzügig Spielraum ein. Die Schätzung ging von einer breiteren Darstellung aus als der quantisierten Darstellung im Trace. In einem sauberen Test auf demselben System erreichte der Austausch dauerhaft zwischen 150 und 240 Gigabyte pro Sekunde. Teilt man 39 Megabyte durch den niedrigeren Wert, ergibt sich für das Verschieben der Bytes etwa eine Viertelmillisekunde.

Zu erklären hatten die Ingenieure jedoch einen Unterschied von 7,81 Millisekunden bei den Ankunftszeiten. Zwar kostet auch das Starten einer kollektiven Operation Zeit, und eine Schätzung aus einem ungestörten Lauf kann die Dauer unter Last nicht auf die Mikrosekunde genau bestimmen. Doch selbst bei der niedrigeren Übertragungsrate lag die Abweichung etwa beim Dreißigfachen. Den Übertragungscode neu zu schreiben, hätte von dem kleineren Wert höchstens einen Bruchteil einsparen können. Für den größeren lieferte er keine Erklärung. Die nächste Messung musste erfassen, was geschah, bevor die Geräte überhaupt beim Austausch ankamen.

Das Team führte denselben Serving-Befehl zweimal aus. Die GPU-Rechenzeit pro Iteration stimmte bis auf 0,7 % überein. Dennoch verarbeitete der Server in einem Durchlauf 53,3 Anfragen pro Sekunde und im anderen nur 42,9. Im langsameren Durchlauf lagen alle acht Geräte zeitweise 130 bis 160 Millisekunden lang brach. Eine langsame Verbindung zwischen zwei ausgelasteten GPUs wäre eine bestimmte Art von technischem Problem gewesen. Acht untätige GPUs, während die CPU dafür zuständig war, ihnen die nächsten Aufgaben zuzuweisen, erforderten einen anderen Test.

## Wenn die CPU jeden Schritt einzeln starten muss

Manche Eingabeformen folgten einer Abfolge von Operationen, die bereits in einem HIP-Graphen erfasst war. Dadurch kann die Laufzeitumgebung die gesamte Abfolge gesammelt übergeben. Andere Formen fielen außerhalb des Graphen. Für diese musste die CPU eine längere Reihe einzelner Operationen anstoßen. Konkurrierende Prozesse auf dem Host konnten diese Reihe unterbrechen. Die Verzögerung tauchte dann unter dem Namen der nächsten Operation auf, bei der alle Teilnehmer anwesend sein mussten.

Auf einem Host ohne konkurrierende Last betrug die längste solche Lücke 2,7 Millisekunden. Zudem tauschten die Ingenieure die für einige Operationen verwendeten GPU-Kernel aus. Der Abstand bei den Ankunftszeiten in der Beispieliteration sank von 7,81 Millisekunden auf 0,017 Millisekunden. Eine breitere Graphen-Erfassung verringerte die verbleibende Schwankung weiter, änderte aber die Gesamtzeit des langsamsten Teilnehmers in dieser Messung kaum. Jeder Vergleich beantwortete eine andere Frage. Würde man die Einsparungen einfach addieren, zählte man Teile derselben Zeit doppelt.

Erst dann hatten die Ingenieure einen ausreichend stabilen Trace, um zu erkennen, womit die GPU selbst ihre Zeit verbrachte. Der aufwendige Teil war die Matrizenmultiplikation für die Experten in gpt-oss-120b. Bei der Verarbeitung einer langen Eingabe kommen viele Token zusammen. Beim Erzeugen des nächsten Tokens stehen dagegen oft weniger Arbeitszeilen gleichzeitig bereit. Ein Speicherlayout, das sich bei einer großen Multiplikation auszahlt, kann bei einer kleineren so viel Padding (Auffüllen mit Leerdaten) erzwingen, dass sie langsamer wird.

## Der Preis für acht Geräte

Die Änderungen an der Implementierung zeigen sich an zwei Stellen. AMDs AITER-Bibliothek erhielt abgestimmte Konfigurationen für die Matrizenoperationen. In vLLM hängt die Wahl des Layouts für die Skalierungswerte nun davon ab, auf wie viele Geräte das Modell aufgeteilt ist. In 23 von 28 getesteten Konfigurationen mit vier oder acht Geräten setzte sich das einfachere Strided-Layout (mit festen Schrittweiten) durch. Das aufwendigere Layout blieb sinnvoll, wenn die Berechnung weniger fein aufgeteilt war. Da die Entscheidung an einer zentralen Stelle getroffen wird, bleiben zudem das Laden der Gewichte und der Code, der diese Gewichte verarbeitet, im Einklang.

Eine veröffentlichte Ausgangsmessung umfasste 32 Konfigurationen für dieses Modell und diese Hardware. Im Vergleich zu diesen entsprechenden Läufen steigerte das gesamte Änderungspaket den Durchsatz im geometrischen Mittel um 63 % bei einer Last mit gleicher Eingabe- und Ausgabelänge sowie um 48 % bei einer deutlich längeren Eingabe. Der Vergleich zeigt, wie sich Anfragen im Gesamtsystem verhielten. Er kann keinen Anteil der Verbesserung einer einzelnen Änderung zuordnen – und erst recht nicht denselben Gewinn für ein anderes Modell versprechen.

Ein letzter Vergleich war vor allem für diejenigen relevant, die für die Maschine bezahlen müssen. Bei 256 gleichzeitigen Anfragen mit der längeren Eingabe bewältigte eine Acht-GPU-Instanz das 1,28-Fache des Datenverkehrs einer Vier-GPU-Instanz. Dafür waren doppelt so viele GPUs nötig. Teilt man durch die Anzahl der verbauten Karten, lieferte jede GPU in der größeren Instanz 64 % des Durchsatzes einer GPU in der kleineren Instanz. Die acht Karten, die im ersten Trace wie untrennbar miteinander verkettet gewirkt hatten, ließen sich Kunden ebenso gut als zwei Vierergruppen bereitstellen.

## Quellen

- AMD Team (2026). *When the Trace Blamed All-Reduce*. https://vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce
- ROCm contributors (2026). *Tuned configuration and dispatch for MoE matrix multiplication*. https://github.com/ROCm/aiter/pull/3428
- vLLM contributors (2026). *Hybrid CDNA4 swizzle gate for A8W4 MoE*. https://github.com/vllm-project/vllm/pull/44804
