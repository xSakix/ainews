+++
title = "Die Null, die die Behauptung eines Coding-Agenten widerlegt"
slug = "die-null-die-die-behauptung-eines-coding-agenten-widerlegt"
description = "Ein Werkzeug namens formal fordert einen Coding-Agenten auf, genau anzugeben, was sein Programm tun soll. Zwei kleine Beispiele zeigen, wie ein Prüfer eine falsche Behauptung von einem gescheiterten Versuch unterscheiden kann, eine wahre zu beweisen."
tags = ["agents", "tools", "projects"]
date = 2026-12-17T04:13:35+01:00
draft = false
+++

Die Antwort im Beispiel des Projekts lautet null. Ein Coding-Agent hat eine Funktion erhalten, die eine natürliche Zahl verdoppelt, sowie die Behauptung, das Ergebnis sei immer ungerade. Das Werkzeug liefert die Eingabe zurück, die diese Behauptung widerlegt. Verdoppelt man null, ist das Ergebnis null. Teilt man dies durch zwei, bleibt der Rest weiterhin null, während die vorgeschlagene Eigenschaft eins verlangt.

Ein Entwickler kann diesen Widerspruch klären, ohne eine Zeile der Begründung des Agenten zu lesen. Die Eingabe, die Berechnung und das erwartete Ergebnis passen auf einen Bildschirm. Ein zweites Beispiel im selben Projekt wirkt zunächst ganz ähnlich. Das Werkzeug meldet erneut Probleme bei einem Beweis. Diesmal wäre es ein Fehler, die Behauptung zu ändern.

## Wenn die Behauptung den gescheiterten Beweis übersteht

Das Open-Source-Projekt heißt formal. Es ermöglicht es einem Coding-Agenten, eine Funktion und ihr gewünschtes Verhalten in Lean zu beschreiben, einer Sprache, in der ein Computer mathematische Beweise überprüfen kann. Im zweiten Beispiel geht es um einen Ring, bei dem ein Index, der das Ende überschreitet, wieder am Anfang beginnt. Bei einem Ring positiver Größe sollte der zurückgeführte Index immer zwischen null und der Größe des Rings liegen, wobei die Obergrenze ausgeschlossen ist. Eine Implementierung, die die Größe selbst zurückgibt, könnte eine Stelle hinter den letzten Eintrag zeigen.

Der erste Beweis weist die Arithmetik-Automatisierung von Lean an, den gesamten Wertebereich auf einmal nachzuweisen. Die protokollierte Antwort des Projekts zeigt einen Fehler in der vierten Zeile. Es gibt einen entscheidenden Unterschied zum Verdopplungsbeispiel. Das arithmetische Verfahren beschreibt Bedingungen, unter denen ein negativer Rest möglich sein könnte. Es hat keinen tatsächlichen Index und keine positive Ringgröße geliefert, die einen solchen Rest ergeben.

Der nächste Beweis behält die Behauptung genau so bei, wie sie geschrieben steht. Er nutzt zwei Sätze aus der Lean-Bibliothek zu dieser bestimmten Restoperation. Der eine zeigt, dass das Ergebnis mindestens null ist, wenn der Divisor positiv ist. Der andere zeigt, dass es kleiner als der Divisor ist. Zusammengenommen sind dies genau die beiden Grenzen, die das Programm braucht. Das protokollierte Ergebnis führt die Bereichseigenschaft nun als verifiziert auf.

## Wer die Belege liefert

Formal selbst benötigt weder ein Sprachmodell noch einen API-Schlüssel. Der Agent, der an der Software arbeitet, wählt eine Eigenschaft aus und formuliert eine mathematische Version der Funktion. Formal kann anschließend nach Werten suchen, die der Eigenschaft widersprechen, Beweisverfahren ausprobieren oder eine Bibliothek nach Sätzen durchsuchen, die weiterhelfen könnten. Eine konkrete Eingabe, an der die Eigenschaft scheitert, kann dem Agenten einen langen und fruchtlosen Versuch ersparen, eine falsche Aussage zu beweisen.

Für die Suche nach einem Gegenbeispiel nutzt das Werkzeug Plausible, ein Framework für eigenschaftsbasiertes Testen (Property-Testing) in Lean. Dessen eigene Dokumentation nennt ein einfaches Beispiel. Von zwei Arrays gleicher Länge wird behauptet, sie seien gleich. Plausible liefert zwei Arrays mit jeweils einem Eintrag zurück. Das eine enthält null, das andere eins. Ihre Längen stimmen überein, ihre Inhalte unterscheiden sich, und das Scheitern hält einer Prüfung stand, unabhängig davon, wie die Beispiele erzeugt wurden. Findet eine Suche kein solches Paar, ist mehr Arbeit nötig, um eine allgemeingültige Behauptung nachzuweisen.

Liefert ein Agent einen erfolgreichen Beweis, legt formal dem Prüfer eine andere Art von Beleg vor. Lean überprüft den Beweis. Ein zweiter Lean-Prozess liest die Spezifikation gesondert ein und prüft die Deklarationen, ohne den Code des Beweisautors auszuführen. Anschließend schickt formal das exportierte Ergebnis durch con-ron, einen unabhängig in Rust geschriebenen Prüfkern. Würde man die Prüfung lediglich in einem weiteren Lean-Prozess wiederholen, blieben beide Prüfungen dennoch von derselben Kern-Implementierung abhängig.

## Was der Beweis dem Prüfer überlässt

Das Prüfprogramm kann all diese Arbeit zuverlässig erledigen, selbst wenn die Spezifikation etwas Wichtiges auslässt. Man betrachte die Bedingung einer positiven Größe im Ring-Beispiel. Sie macht beide Sätze aus der Bibliothek anwendbar. Gleichzeitig schließt sie einen leeren Ring von der Behauptung aus. Wenn ein Aufrufer die Größe null übergeben kann, muss der Prüfer dennoch wissen, was das eigentliche Programm in diesem Fall tut.

Die Übersetzung in die Mathematik kann einen Grenzfall verändern. Lean weist der Division und der Restbildung durch null Werte zu, und die Subtraktion natürlicher Zahlen stoppt bei null. Eine Quellsprache kann stattdessen eine Ausnahme auslösen oder ein negatives Ergebnis liefern. Formal warnt vor einigen dieser Unterschiede, darunter vor einem ungeschützten Divisor null. Es kann eine mathematische Funktion auch absichtlich verändern und erneut nach einer Eingabe suchen, bei der die Eigenschaft scheitert. Gilt die Eigenschaft weiterhin für eine Version mit anderem Verhalten, könnte der Autor zu wenig spezifiziert haben.

Die beiden ursprünglichen Beispiele hinterlassen unterschiedliche Belege auf dem Bildschirm. Beim Ring kann der Prüfer die Annahme lesen, dass die Größe positiv ist, sowie die beiden Sätze, die die Grenzen nachweisen. Beim Verdoppeln kann der Prüfer auf den einzelnen Wert zeigen, der die Frage klärt. Kein noch so großer Aufwand für einen neuen Beweis wird das Doppelte von null ungerade machen.

## Quellen

- Lean community. *Plausible: a property testing framework for Lean 4*. https://github.com/leanprover-community/plausible
- Lean Language Reference. *Elaboration and Compilation*. https://lean-lang.org/doc/reference/latest/Elaboration-and-Compilation/
- Yamafaktory. *formal: Lean 4 specs for any code*. https://github.com/yamafaktory/formal
