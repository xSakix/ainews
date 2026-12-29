+++
title = "Eine GPU prüfte 1,36 Milliarden TLA+-Zustände in 3,65 Sekunden"
slug = "gpu-pruefte-1-36-milliarden-tla-zustaende-in-3-65-sekunden"
description = "Praveen Perera kompilierte TLA+-Spezifikationen in Rust-Zustandsmaschinen fester Größe und führte sie auf einer GPU aus. Sein Open-Source-Prüfprogramm Warpspec erreichte dieselben Ergebnisse wie TLC und verkürzte eine Suche von 4 Stunden und 40 Minuten auf 3,65 Sekunden."
tags = ["tools", "projects", "hardware"]
date = 2026-12-03T03:58:32+01:00
draft = false
+++

Praveen Perera suchte nach einer Aufgabe abseits von KI, mit der sich eine Desktop-GPU ihren Platz verdienen könnte. Die Modellprüfung mit TLA+ schien dafür geeignet zu sein. Ein verteiltes Protokoll kann Millionen oder Milliarden erreichbarer Zustände erzeugen, und viele dieser Zustände lassen sich parallel untersuchen.

Um diese Idee zu testen, entwickelte er Warpspec. In seinem größten Vergleich erzeugte ein Modell des Paxos-Commit-Protokolls 1.357.590.081 unterschiedliche Zustände. TLC, der Standard-Modellprüfer für TLA+, benötigte mit 24 Workern 4 Stunden und 40 Minuten. Warpspec schloss dieselbe Suche auf einer RTX 5090 in 3,65 Sekunden ab.

## Das Prüfprogramm setzt schon vor der GPU an

TLA+ ist eine mathematische Sprache zur Beschreibung von Programmen und Systemen, insbesondere nebenläufiger und verteilter Systeme. Leslie Lamport schuf sie, um grundlegende Entwurfsfehler aufzudecken, bevor daraus kostspieliger Code entsteht. Ihr wichtigster Modellprüfer, TLC, durchsucht die Zustände, die eine Spezifikation erreichen kann, und stoppt, sobald er eine verletzte Invariante, einen Deadlock oder das Ende des Zustandsgraphen findet.

Diese Allgemeinheit hat ihren Preis. TLC interpretiert beliebige Mengen, Datensätze, Funktionen und Sequenzen. In Pereras Profil des Terminierungserkennungsmodells EWD998 entfielen 76 % der Laufzeit von TLC auf das Berechnen von Folgezuständen und 22 % auf das Hashen und Prüfen der Menge bereits gesehener Zustände. Die Warteschlange selbst beanspruchte weniger als ein Prozent.

Warpspec verlagert Arbeit aus dieser Schleife heraus. Ein Compiler liest die TLA+-Spezifikation samt Konfiguration ein, löst Konstanten auf, leitet feste Typen ab und erzeugt eine Rust-Zustandsmaschine. Endliche Mengen werden zu Bitsets. Zeichenketten und Modellwerte werden zu Aufzählungstypen. Datensätze und Funktionen mit festen Schlüsseln werden in einzelne Felder aufgeteilt. Begrenzte Sequenzen werden zu einer Längenangabe und einer festen Anzahl von Plätzen.

Bei PaxosCommit mit zwei Ressourcenmanagern passen die möglichen Nachrichten in eine 144-Bit-Menge. Der gesamte Zustand belegt drei 64-Bit-Wörter beziehungsweise 24 Byte. Die erzeugten CPU- und GPU-Programme allozieren und durchlaufen für jeden Zustand keine dynamischen Wertebäume mehr. Sie bewegen kompakte Arrays aus Ganzzahlen.

Diese Umwandlung erklärt einen großen Teil des Ergebnisses. In einem Single-Thread-Test von PaxosCommit mit zwei Ressourcenmanagern benötigten zwei Rust-Werkzeuge, die dynamische Wertdarstellungen beibehielten, rund 26 Sekunden. Der von Warpspec erzeugte CPU-Code brauchte ungefähr eine halbe Sekunde.

## Eine Zustandsmaschine läuft an zwei Orten

Warpspec übergibt dieselbe erzeugte Übergangslogik an seinen CPU- und seinen GPU-Treiber. Die GPU durchsucht den Graphen Ebene für Ebene in der Breitensuche. Threads entnehmen Zustände aus einer Suchfront, erzeugen Folgezustände und fügen Fingerabdrücke über atomare 64-Bit-Operationen in eine globale Hashtabelle ein. Neue Zustände bilden die nächste Suchfront.

Dieser Aufbau passt zu einer GPU, weil sich die Arbeit über eine große Menge unabhängiger Zustände hinweg wiederholt. Zugleich schafft er harte Grenzen. Die Tabelle der besuchten Zustände und die breiteste Suchfront müssen in den GPU-Speicher passen. Warpspec lagert nichts auf die Festplatte aus. Ist eine Ebene breiter als der Puffer für die Suchfront, bricht der Lauf ab und verlangt einen größeren Puffer.

Perera berichtet von drei Vergleichen, die sowohl TLC als auch Warpspec abgeschlossen haben. Bei EWD998 mit vier Knoten sank die Laufzeit von 401,5 Sekunden in TLC auf 0,121 Sekunden auf der GPU, eine 3.318-fache Beschleunigung. Bei LamportMutex fiel sie von 1.824 Sekunden auf 0,473 Sekunden, also um den Faktor 3.856. PaxosCommit ergab das größte Verhältnis, den Faktor 4.600.

Auch die CPU-Version veränderte die Größenordnung des Problems. Auf 24 Threads benötigte sie 5,93 Sekunden für EWD998, 16,55 Sekunden für LamportMutex und 74,9 Sekunden für PaxosCommit. Diese Ergebnisse trennen zwei Gewinne voneinander: Feste Zustandsdarstellungen machen gewöhnliche Rechenkerne deutlich schneller, und die GPU fügt einen weiteren großen Schritt bei der Parallelisierung hinzu.

## Das Tempo musste mit der Referenz übereinstimmen

Ein schnelles Prüfprogramm, das Zustände überspringt, ist nutzlos. Perera nutzte daher die Zählwerte von TLC als Maßstab. Bei jedem Vergleich, den beide Werkzeuge abschlossen, stimmte Warpspec bei der Anzahl unterschiedlicher Zustände, der erzeugten Zustände und der Suchtiefe überein.

Anschließend ließ er den Compiler über die öffentliche Sammlung tlaplus/Examples laufen. Warpspec kompilierte 152 von 191 Konfigurationen für vollständige Suchen und wies die übrigen 39 zurück. Auf der CPU stimmten 134 exakt mit den Zählwerten und der Suchtiefe von TLC überein. Vierzehn erreichten dieselbe verletzte Invariante oder Aktionseigenschaft. Eine brach mit einem expliziten Kodierungsüberlauf ab, statt einen Wert stillschweigend überlaufen zu lassen. Für drei fehlte eine CPU-Referenz, und keine lieferte eine falsche Anzahl oder ein falsches Ergebnis.

Alle 16 Gegenbeispiel-Spuren stimmten mit TLC überein. Zudem überprüfte Perera 104 Beispiele sowie die Benchmark-Suite (Vergleichstests) auf einer Nvidia L40S, einer zweiten GPU-Architektur. Das Projekt dokumentiert die vollständigen Zählwerte und Prüfhinweise in seinem Repository.

Die Ablehnung ist hier entscheidend. Der Compiler verlangt, dass jede Variable über eine Invariante oder ihre Anfangswerte einen festen Typ erhält. Nicht unterstützte Konstrukte scheitern bereits bei der Codeerzeugung. Volle Hashtabellen und Ganzzahlen außerhalb des Wertebereichs brechen den Lauf ab. Das Werkzeug gibt nicht vor, dass jede TLA+-Spezifikation in sein engeres Maschinenmodell passt.

## Sicherheitseigenschaften sind das sauberste Ziel für die GPU

Der GPU-Modus prüft derzeit Sicherheitseigenschaften: Bedingungen, die besagen, dass ein fehlerhafter Zustand niemals eintreten darf. Lebendigkeits-, Fairness- oder Aktionseigenschaften prüft er nicht auf der GPU. Diese laufen auf der CPU und halten den Zustandsgraphen im Arbeitsspeicher. Einige temporale Formeln, Symmetriekombinationen und sichtbasierte Prüfungen werden zurückgewiesen.

Warpspec ist zudem auf explizite Aufzählung angewiesen. Seine Stärke liegt bei Spezifikationen mit einem endlichen Zustandsraum, der sich dicht packen und im Speicher ablegen lässt. Ein Modell mit einem riesigen oder unbegrenzten Zustandsraum benötigt weiterhin Abstraktion, Symmetriereduktion, einen Beweis oder ein anderes Prüfverfahren. Eine Beschleunigung beseitigt nicht das kombinatorische Wachstum, das das Problem überhaupt erst erzeugt hat.

Die Software befindet sich in einer frühen Alpha-Phase. Ihre Kommandozeile, der erzeugte Code und die unterstützte Teilmenge von TLA+ ändern sich noch. Für den GPU-Betrieb sind eine Nvidia-Karte, ein aktueller CUDA-Treiber und eine separate Rust-CUDA-Toolchain erforderlich. Der erste Lauf kompiliert die Kernel nach PTX und kann mehrere Minuten dauern; spätere Läufe greifen jedoch auf zwischengespeicherte Builds zurück.

Diese Einschränkungen ziehen eine nützliche Grenze. Entwickler können TLC für die Sprache und die Arbeitsabläufe nutzen, die es bereits abdeckt, und Warpspec ausprobieren, wenn eine Suche nach Sicherheitseigenschaften groß, regelmäßig und begrenzt genug für die GPU ist. Das unter der Apache-Lizenz stehende Repository enthält ein Kommandozeilenwerkzeug, ein npm-Paket und einen Skill für Programmier-Agenten.

## Eine Desktop-Karte überschreitet eine andere Schwelle

Der aufschlussreichste Benchmark ist nicht allein das 4.600-fache Verhältnis. Warpspec prüfte zwei Modelle, die Perera überhaupt nicht mit TLC oder dem CPU-Prüfprogramm durchlaufen ließ. Eines umfasste 594.616.815 Zustände und war in 3,93 Sekunden fertig. Das andere umfasste 2.127.805.446 Zustände und war in 3,91 Sekunden abgeschlossen.

Dieser zweite Graph enthielt mehr Zustände, als viele Rechner als gewöhnliche Objekte im Speicher halten können. Auf der GPU wurde er zu einer Tabelle aus kompakten Fingerabdrücken und Datensätzen fester Breite. Die Karte war fertig, bevor ein Mensch die Zahl zu Ende lesen konnte.

## Quellen

- Lamport, L. (2025). *My TLA+ Home Page*. https://lamport.azurewebsites.net/tla/tla.html
- Perera, P. (2026). *TLA+ Model Checking 4,600× Faster on a GPU: PaxosCommit in 3.65 Seconds*. https://praveenperera.com/blog/tla-model-checking-4600x-faster-on-a-gpu/
- Perera, P. (2026). *Warpspec: Early Alpha GPU and Multi-Core CPU Explicit-State Model Checker for TLA+*. https://github.com/praveenperera/warpspec
