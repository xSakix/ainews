+++
title = "Das Modell merkte sich Russland und antwortete für die falsche Person"
slug = "modell-merkte-sich-russland-antwortete-fuer-falsche-person"
description = "Wurde das Land einer Person geändert, nannten neun von zehn Sprachmodellen die neue Hauptstadt auch für eine zweite Person, deren altes Land unverändert blieb. Die Studie führte den Fehler auf einen dünn besetzten Routing-Schaltkreis zurück: Die zweite Erinnerung blieb intakt, doch das Modell las aus der ersten."
tags = ["research", "models"]
date = 2026-12-08T04:10:51+01:00
draft = false
+++

Ein Nachwuchsforscher schreibt zwei Namen auf ein Whiteboard und zieht von jedem einen Pfeil zu Russland. Für beide Personen antwortet das Modell Moskau. Der Forscher wischt Amandas Pfeil weg, richtet ihn im Netzwerk auf Frankreich und lässt Ivys Linie unberührt. Nach Ivy gefragt, antwortet das Modell Paris.

*Die Szenen am Anfang und am Ende dieses Artikels sind Illustrationen; die Personen darin sind erfunden.*

Die Änderung betraf Amanda. Ivys Land war im Netzwerk weiterhin Russland. Dennoch antworteten neun von zehn Modellen mit offenen Gewichten (Open-Weight-Modellen) für die falsche Person, wie aus einem Preprint (Vorabveröffentlichung) von YuJie Huang, WenWu He und Zhuo-Xu Cui hervorgeht. Ihre Experimente legen einen Fehler offen, den gewöhnliche Genauigkeitstests nicht erkennen können: Teilen sich zwei Entitäten eine Antwort, kann ein Modell beide Fragen über dieselbe Quelle leiten und korrekt erscheinen, bis sich eine Tatsache ändert.

## Korrekte Antworten verdeckten die gemeinsame Quelle

Die Forscher testeten zehn auf Anweisungen abgestimmte Modelle aus den Familien Qwen3, Gemma3, Qwen2.5 sowie der hybriden Familie Qwen3.5 mit 4 bis 32 Milliarden Parametern. Ihre einfachsten Prompts (Eingaben) enthielten zwei Personen mit demselben Land, gefolgt von einer Frage nach der Hauptstadt einer dieser Personen.

Vor einer Änderung ist Moskau sowohl für Amanda als auch für Ivy richtig. Ein Prüfer sieht das richtige Wort, kann aber nicht erkennen, welcher Satz es geliefert hat. Das Modell bewahrt möglicherweise zwei unabhängige Verknüpfungen, oder es behandelt den wiederholten Wert als eine einzige Quelle und verweist beide Personen darauf.

Das Team machte diese verborgene Wahl sichtbar, indem es die interne Repräsentation nur für das Land der ersten Person ersetzte. Über einen zurückgehaltenen Testsatz hinweg erzeugte der Eingriff 1.153 personenübergreifende Übertragungsfehler. Neun Modelle gaben für die unveränderte zweite Person die neue Hauptstadt der ersten Person aus. In 99,1 % dieser Fehlerfälle stand die geänderte Person im Prompt an erster Stelle.

Dieser Reihenfolgeeffekt war entscheidend. Er deutete darauf hin, dass das Modell nicht bloß einen neuen Wert über benachbarte Aktivierungen verbreitete. Etwas im ursprünglichen Vorwärtsdurchlauf hatte die später genannte Person so markiert, dass sie sich die Quelle der früher genannten Person teilt.

## Die Erinnerung blieb erhalten, doch der Abruf verschob sich

Die Autoren nennen diesen Mechanismus Shared-Source Pointer Retrieval. Er besteht aus zwei Stufen, die im Netzwerk voneinander getrennt sind.

Frühe Aufmerksamkeitsköpfe (Attention Heads) vergleichen die beiden Aussagen, solange beide noch dasselbe Land tragen. Diese Köpfe schreiben ein Signal für die gemeinsame Quelle auf die später genannte Person. Nach der Änderung liest eine andere Gruppe später Aufmerksamkeitsköpfe dieses Signal aus, sobald das Modell die Frage erreicht. Diese Köpfe lenken die Abfrage auf den Wert des früheren Satzes.

Die späte Stufe ist dünn besetzt. Je nach Modell trugen acht bis 20 Softmax-Aufmerksamkeitsköpfe den Großteil des Effekts. Gemeinsam arbeiteten sie in einem dreidimensionalen Positions-Unterraum, der Satzpositionen abbildete. Die Umkehrung der Steuerungsrichtung reparierte nicht nur den Test: Sie vertauschte Antworten für Paare mit unterschiedlichen Ländern in bis zu 99,5 % der Fälle.

Der stärkste Beleg stammte aus der unveränderten Erinnerung. Eine schichtweise Untersuchung ergab, dass Ivys eigene Länderrepräsentation in 97,8 % der Übertragungsfälle bis in die letzte Schicht Russland blieb. Das Modell hatte die Tatsache nicht gelöscht. Es hatte beim Erzeugen der Antwort die falsche Quelle gewählt.

Diese Unterscheidung trennt Speicherung von Nutzung. Ein Modell kann die benötigte Information enthalten und dennoch scheitern, weil sein Abrufpfad woandershin zeigt. Ein Test, der nur die Ausgabe prüft, kann nicht feststellen, welcher Teil versagt hat.

## Zwei Eingriffe trennten den Schaltkreis

Die Forscher testeten die frühe und die späte Stufe getrennt voneinander. Das Blockieren der frühen Zeigerköpfe vor der Änderung verhinderte 1.111 von 1.153 zurückgehaltenen Übertragungsfehlern, was einer Rettungsquote von 96,4 % entspricht. Wurde ein vergleichbarer Pfad erst in der späten Stufe blockiert, behob das 18,3 % der Fehler.

Anschließend lenkten sie die abschließende Abfrage über vier feste Vektoren im dreidimensionalen Satzpositionsraum. Dieser Eingriff behob bis zu 100 % der synthetischen Fehler. Dieselben Vektoren ließen sich nutzen, um eine Antwort gezielt auf den anderen Satz umzulenken – ein kausaler Beleg dafür, dass der Unterraum die Quellenauswahl steuerte und nicht bloß mit ihr korrelierte.

Das Versuchsdesign trennte die Entdeckung des Schaltkreises von der Evaluierung. Eine Kalibrierungsgruppe legte das Format und die Schicht fest, in die Fakten geschrieben wurden. Eine Entwicklungsgruppe wählte die Köpfe aus und passte den Positionsraum an. Die Forscher froren diese Festlegungen ein, bevor sie einen ausgewogenen Satz aus 400 Paaren mit 800 Namen auswerteten, die in den früheren Gruppen nicht vorkamen.

Die beiden Stufen ließen sich auch über verschiedene Bearbeitungsmethoden voneinander abgrenzen. Methoden zur Bearbeitung der Modellgewichte wie ROME, MEMIT und AlphaEdit erhielten die Geometrie aus zwei Sätzen, sodass die späte Steuerung wirksam blieb. Eine In-Context-Bearbeitung mit drei Beispielen (Three-Shot) fügte einen dritten Satz ein und verschob die Positionen; die festen späten Vektoren behoben dann nur noch 7,2 % der Fehler, während der positionsunabhängige frühe Eingriff der stärkere wurde.

## Der Fehler trat bei verschiedenen Bearbeitungsmethoden auf

ROME zeigte, dass sich eine Faktenverknüpfung in einem Transformer durch eine Rang-1-Aktualisierung in einem Feed-Forward-Modul einer mittleren Schicht ändern lässt. MEMIT erweiterte diesen Ansatz auf Tausende von Verknüpfungen. AlphaEdit beschränkte Aktualisierungen später auf einen Nullraum, der unzusammenhängendes Wissen bewahren sollte.

Die neue Studie zeigt nicht, dass diese Methoden die benachbarte Tatsache einfach zerstörten. Sie zeigt einen anderen Fehler: Die Repräsentation des Nachbarn kann erhalten bleiben, während der Kontext den Abruf über die bearbeitete Entität leitet. Der eingefrorene Schaltkreis übertrug sich auf ROME, MEMIT, AlphaEdit, kontrastive Aktivierungsaddition (Contrastive Activation Addition), In-Context-Wissensbearbeitung und einfache Aktualisierungen in natürlicher Sprache.

Die Autoren testeten zudem reale Personen aus Staatsbürgerschaftsänderungen des Datensatzes CounterFact. Isolierte Partner mit demselben Land zeigten selten Übertragungsfehler. Wurden beide Personen gemeinsam genannt, ohne ihre Ländernamen zu wiederholen, stiegen die Übertragungsfehler auf 31,5 % bis 34,5 % – mehr als doppelt so hoch wie die Rate bei Paaren mit unterschiedlichen Ländern. Die späte Steuerung verringerte diese Fehler über 1.755 Bearbeitungen hinweg um 37,1 % bis 52,7 %, ohne Quellenverluste zu verursachen.

Die Grenzen der Untersuchung bleiben eng. Die Arbeit untersucht Land-zu-Hauptstadt-Prompts, Staatsbürgerschaftspaare und Modelle mit höchstens 32 Milliarden Parametern. Ihre festen Steuerungsvektoren hängen von einer kurzen Satzgeometrie ab und müssen neu indexiert werden, wenn sich diese Geometrie ändert. Dialoge mit mehreren Beziehungen, größere Modelle und offene Textgenerierung bleiben ungetestet.

## Eine falsche Antwort kann neben der richtigen Tatsache bestehen

Wissensbearbeitung wird oft nach Wirksamkeit, Verallgemeinerung und Spezifität beurteilt. Die bearbeitete Antwort soll sich ändern, die Änderung soll Umformulierungen überstehen, und unzusammenhängende Antworten sollen unverändert bleiben. Der Abruf über eine gemeinsame Quelle wirft eine weitere Frage auf: Wenn zwei Fakten zufällig übereinstimmen, behält das Modell dann den Überblick darüber, zu welcher Entität jeder einzelne gehört?

Die Antwort der Studie ist unbequem, weil das ursprüngliche Verhalten tadellos wirkt. Vor dem Eingriff führt jeder Weg nach Moskau. Der Fehler wird erst sichtbar, wenn die beiden Quellen nicht mehr übereinstimmen.

Zurück am Whiteboard streicht der Forscher den gemeinsamen Zeiger mit einem kleinen Kreuz durch. Amandas geänderter Pfeil endet weiterhin bei Frankreich. Ivys Linie endet weiterhin bei Russland. Das Modell antwortet nun Paris für die eine und Moskau für die andere.

## Quellen

- Fang, J., Jiang, H., Wang, K., et al. (2024). *AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models*. https://arxiv.org/abs/2410.02355
- Huang, Y., He, W., & Cui, Z. (2026). *Right Fact, Wrong Person: Tracing Shared-Source Retrieval Across Model Scales and Architectures*. https://arxiv.org/abs/2612.01038
- Meng, K., Andonian, A., Belinkov, Y., & Bau, D. (2022). *Locating and Editing Factual Associations in GPT*. https://arxiv.org/abs/2202.05262
- Meng, K., Sen Sharma, A., Andonian, A., et al. (2023). *Mass-Editing Memory in a Transformer*. https://arxiv.org/abs/2210.07229
