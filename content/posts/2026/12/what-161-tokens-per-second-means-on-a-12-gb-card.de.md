+++
title = "Was 161 Token pro Sekunde auf einer 12-GB-Karte bedeuten"
slug = "was-161-token-pro-sekunde-auf-einer-12-gb-karte-bedeuten"
description = "Ein Entwickler hat sechs Konfigurationen eines lokalen Qwen-Modells auf einer RTX 3060 veröffentlicht. Der Vergleich fällt anders aus, wenn das Entwurfsmodell gleich bleibt oder die Kopieraufgaben entfallen."
tags = ["hardware", "models", "projects"]
date = 2026-12-29T04:08:12+01:00
draft = false
+++

Der Rechner in KyokoTanaamis Protokoll zum Vergleichstest (Benchmark) verfügt über eine RTX 3060 mit 12 GB, 24 GB gewöhnlichen Arbeitsspeicher und eine SATA-SSD. Nach einer Aufwärmphase von acht Token erhielt er sechzehn Anfragen. Vier davon forderten das Modell zum Kopieren auf. Bei diesen vier Anfragen erzeugte der Rechner mehr als 388 Token pro Sekunde. Nimmt man sie aus dem Durchlauf heraus, lag die Rate knapp unter 135.

Beide Zahlen stammen aus demselben Durchlauf desselben Modells. Fügt man die Anfragen wieder zusammen, ergibt sich ein Wert von 160,83. Diese Zahl steht ganz oben im Repository von strata-relic, einer Windows-Anpassung der Strata-Inferenz-Engine. Der Autor hat die Zusammensetzung der Anfragen und die Vergleichsläufe veröffentlicht. Zusammen beantworten sie eine Frage, die eine einzelne Angabe zu Token pro Sekunde nicht klären kann: Was müsste man tatsächlich ausführen, um diese Geschwindigkeit zu erreichen?

Bei dem Modell handelt es sich um Qwen4-35B-A3B. Seine dünn besetzte Architektur ruft für jedes Token nur eine Teilmenge seiner Expertennetzwerke auf, doch der Computer braucht dennoch Platz, um die Teile vorzuhalten, die er als Nächstes benötigen könnte. Auf diesem Rechner konkurrieren diese Teile um Speicherplatz im Grafikspeicher, im Arbeitsspeicher und auf dem Laufwerk. Der Patch ändert, welche Experten nah an der GPU bleiben, wie das Programm Zeilen einer Nachschlagetabelle von der SSD liest und wann es den nächsten Lesevorgang startet. Die Wartezeit auf eine Zeile fällt selbst dann ins Gewicht, wenn die anschließende Berechnung schnell ist.

## Warum Kopieren das Ergebnis verändert

Die Engine kann ein kleines Entwurfsmodell (Draft-Modell) einsetzen, um mehrere Token vorzuschlagen, die das größere Modell anschließend prüft. Ist der Vorschlag gut, lassen sich in einem einzigen Prüfschritt mehrere Token übernehmen. Kopieraufgaben bieten der Engine dabei besonders günstige Bedingungen. Ein Textabschnitt, der mit einer früheren Passage übereinstimmt, liefert eine mögliche Fortsetzung. Der Server prüft die Übereinstimmung und kann einen vollständig akzeptierten Treffer auf ein Fenster von 64 Token ausweiten. Nach einer fehlgeschlagenen Übereinstimmung fährt er das Verfahren zurück.

Die Patch-Hinweise dokumentieren, was bei den vier Kopieranfragen geschah. Ihre Prüfschritte dauerten im Durchschnitt rund 56 Millisekunden. Für jemanden, der dem entstehenden Text zusieht, mag das langsam klingen – bis man sieht, wie viel Text jeder Schritt zurücklieferte. Den Hinweisen zufolge fielen bei umfangreichem Kopieren im Schnitt mehr als zwanzig Token pro Schritt an. Wer auf eine eigenständige Antwort wartet, kann nicht davon ausgehen, dass der nächste Satz eine lange Passage enthält, die der Rechner bereits gesehen hat.

Der Test umfasste außerdem Prompts (Eingaben) aus den Bereichen Code, Prosa und Recherche unter vier Sampling-Profilen. Die veröffentlichte Gesamtrate teilt die Gesamtzahl der erzeugten Token durch die gesamte Dekodierzeit. Nicht enthalten ist die Zeit, die ein Nutzer mit dem Laden des Modells oder dem Warten auf die Verarbeitung des Prompts verbringt. Der mit dem Patch versehene Build erzeugte 7.168 gewertete Token. Ein Vergleichslauf der Standardversion endete fünf Token früher, als das Modell eine Prosaantwort von sich aus abschloss. Diese kleine Abweichung ist in der Tabelle erkennbar, weil der Entwickler die Token-Zahlen neben den Raten stehen ließ.

## Drei Vergleiche auf einem Schreibtisch

Die prominent genannte Steigerung um 57,2 % vergleicht die modifizierte Engine mit der Standardversion von Strata 0.2.37 in ihrer voreingestellten Entwurfskonfiguration. Dieser Standardlauf erreichte 102,34 Token pro Sekunde. Dabei kam das Entwurfsmodell RadixArk zum Einsatz, während der modifizierte Lauf Dari nutzte. Für jemanden, der entscheidet, ob er das gesamte Paket installieren soll, kann genau dieser Vergleich maßgeblich sein. Wer hingegen die Wirkung der Änderungen an der Engine selbst herausarbeiten will, muss eine weitere Variable berücksichtigen.

KyokoTanaami ließ die Standard-Engine ebenfalls mit Dari laufen. Beide Dari-Läufe nutzten dieselbe Konfidenzeinstellung sowie mehrere übereinstimmende Speichereinstellungen. Die unveränderte Engine erreichte nun 114,59 Token pro Sekunde. Gegenüber dieser Ausgangsbasis lag der Vorsprung der modifizierten Engine bei 40,4 %. Ein Unterschied blieb bewusst bestehen: Die angepassten Builds hielten einige häufig genutzte Nachschlagedaten im gewöhnlichen Arbeitsspeicher. Diese Platzierung gehört zu den Änderungen, die ein Nutzer mit dem Patch erhält.

Anschließend schaltete der Entwickler das Drafting ab und überprüfte, dass keiner der beiden reinen Läufe Entwurfs-Token vorschlug oder akzeptierte. Im Vergleich bei Code-, Prosa- und Rechercheaufgaben kam die Standard-Engine auf 77,10 Token pro Sekunde und die angepasste Engine auf 87,52 – eine Steigerung um 13,5 %. Ein Zuwachs bleibt also auch dann bestehen, wenn das kleine Vorschlagsmodell überhaupt keine Arbeit leistet. Der Test schlüsselt den Rest des Unterschieds nicht sauber nach einzelnen Änderungen auf, weil Speicherplatzierung, Prüfung und Wahl des Vorschlagsmodells zusammenwirken.

Für alle, die Screenshots vergleichen, gibt es noch eine weitere Besonderheit. Der öffentliche Benchmark-Eintrag und einige der Tests mit langem Kontext nutzten einen früheren Entwicklungs-Build, der bei der gesamten Aufgabenmischung 157,96 Token pro Sekunde erreichte. Der spätere Patch kam auf 160,83. Das Repository weist aus, welcher Build welches Ergebnis geliefert hat. Eine Zeile des einen kann nicht belegen, dass der andere bei einer anderen Kontextlänge dieselbe Genauigkeit oder dieselbe Geschwindigkeit erzielt hat.

Für den Besitzer einer anderen 3060 steht das aussagekräftigste Ergebnis womöglich ein paar Spalten rechts von der Schlagzeile. Auf genau diesem Rechner sähe ein Nutzer, der Code, Prosa und Recherchetexte abfragt, mit Dari einen Vergleich von 106,59 gegenüber 127,45 Token pro Sekunde. Für einen Nutzer, der eine lange Passage kopiert, gilt eine andere Spalte. Beide können nun genau die Anfragen benennen, aus denen ihre Zahl stammt.

## Quellen

- KyokoTanaami (2026). *Five configurations on the same 32K workload*. https://github.com/KyokoTanaami/strata-relic/blob/main/benchmarks/stock_vs_custom/SUMMARY.md
- KyokoTanaami (2026). *Patch notes*. https://github.com/KyokoTanaami/strata-relic/blob/main/patches/PATCH_NOTES.md
- KyokoTanaami (2026). *strata-relic*. https://github.com/KyokoTanaami/strata-relic
