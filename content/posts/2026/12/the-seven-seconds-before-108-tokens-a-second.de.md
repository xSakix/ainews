+++
title = "Sieben Sekunden warten, dann 108 Token pro Sekunde"
slug = "sieben-sekunden-warten-dann-108-token-pro-sekunde"
description = "Ein Entwickler brachte Mistrals Modell mit 95 Milliarden Parametern auf einer einzigen RTX 3090 zum Laufen. Die Testprotokolle zeigen, warum die Wartezeit bis zum ersten Wort einen anderen Eindruck vermittelt als das Tempo der nächsten 128 Token."
tags = ["models", "projects"]
date = 2026-12-19T04:05:13+01:00
draft = false
+++

Bei dem Test, der es auf die Startseite von Hacker News schaffte, musste der Rechner erst einen Text lesen, bevor er ein Wort schreiben konnte. Jemand hatte die Passage so oft wiederholt, bis sie 4.096 Token füllte. Der Windows-Desktoprechner war mit einer einzigen RTX 3090 ausgestattet. Der Entwickler, der unter dem Namen V3sr veröffentlicht, meldete für die Antwort 107,92 Token pro Sekunde. Die Zeit zum Lesen der Frage ging nicht in die Messung ein.

Das steht in der Tabelle mit den Ergebnissen des Vergleichstests (Benchmark) des Projekts. Weiter unten auf derselben Seite findet sich eine zweite Zahl. Die Konfiguration, die in der ersten Version am schnellsten Text erzeugte, las 576 Token pro Sekunde ein. Teilt man die Länge der Passage durch diesen Wert, kommt man auf etwas mehr als sieben Sekunden Lesezeit. Bei der angegebenen Ausgabegeschwindigkeit würden die anschließenden 128 Token rund 1,2 Sekunden dauern. Diese Rechnungen veranschaulichen die beiden Wartezeiten. Eine unabhängige Zeitmessung des gesamten Ablaufs liegt ihnen nicht zugrunde.

## Wo die übrigen Gewichte liegen

Mistral 5 Nano hat 95 Milliarden Parameter. Die für einen Großteil der Tests verwendete Version belegt 49,72 GiB. Die Grafikkarte hat 24 GB Speicher. Angesichts dieser Zahlen liegt die Frage nahe, ob der Entwickler in der Geräteliste eine zweite Grafikkarte vergessen hat. Was den Versuch ermöglicht, liegt auf der anderen Seite des Steckplatzes. Von 64 GB gewöhnlichem Arbeitsspeicher nehmen die Gewichte der Experten des Modells rund 44,6 GiB ein.

Ein Mixture-of-Experts-Modell wählt bei der Verarbeitung eines Tokens aus, welche Experten es einsetzt. Irgendwo müssen alle verfügbar sein. An einer einzelnen Berechnung muss aber nur die ausgewählte Teilmenge mitwirken. Das Projekt hält einen Cache auf der GPU vor und lässt den Rest zum Abruf im Arbeitsspeicher. Damit rückt an die Stelle der Frage nach der gesamten Grafikspeicherkapazität eine unmittelbarere Frage. Liegen die richtigen Gewichte auf der Karte, wenn die Berechnung sie braucht?

Der Router weiß bereits, welche Experten er ausgewählt hat, bevor ein anderer Teil der Berechnung abgeschlossen ist. Der Patch nutzt diese Zeitspanne, um eine Übertragung über PCIe zu starten. Im Vergleich des Entwicklers lag die Cache-Trefferquote in beiden Fällen bei 85,24 %. Mit aktiviertem Vorabladen stieg die Ausgabegeschwindigkeit von 62,95 auf 69,64 Token pro Sekunde. Der Zuwachs ist gerade deshalb aufschlussreich, weil der Cache nicht treffsicherer wurde. Der Rechner konnte einen größeren Teil der Wartezeit mit anderen Arbeiten überbrücken.

## Drei Geschwindigkeiten für drei Nutzergruppen

Die Zahl in der Überschrift ist der Median aus drei kurzen Textausgaben. Das Projekt meldet außerdem 158,34 Token pro Sekunde beim Bearbeiten von Code mit bereits gefülltem Cache und 209,08 bei acht gleichzeitigen Anfragen. Die drei Werte beantworten unterschiedliche Fragen. Wer vertrauten Code bearbeitet, kann von wiederkehrenden Sequenzen und einem gefüllten Cache profitieren. Wer acht Personen versorgt, möchte wissen, wie viel Arbeit der Rechner insgesamt bewältigen kann. Für den letzten Wert werden die Ausgaben aller acht Nutzer addiert und durch die verstrichene Zeit geteilt.

Schon ein anderes Dokument verändert das Ergebnis auf demselben Rechner. Bei einer Kontextlänge von 32.000 Token erhöhte der neuere Patch die Ausgabegeschwindigkeit von 67,63 auf 79,33 Token pro Sekunde. Noch stärker beschleunigte er das Lesen. Je nach getesteter Länge verarbeitete der Rechner den Prompt, also die Eingabe, 3,6- bis 4,2-mal so schnell. Wer eine lange Datei einfügt und um eine kurze Antwort bittet, dürfte diesen Unterschied eher bemerken als zehn zusätzliche Token pro Sekunde, sobald der Text über den Bildschirm läuft.

Manche Abkürzungen kosten Zeit. Ein Entwurfsmodell kann mehrere Token vorschlagen, die das Zielmodell prüft. Verwirft es einen Vorschlag, muss das Programm den Zustand wiederherstellen, der zum bereits akzeptierten Anfang der Sequenz gehörte. Das Projekt setzt diesen Zustand direkt am Speicherort zurück. Die Protokolle enthalten auch Änderungen, die sich nicht ausgezahlt haben. Bei 32K sank die Annahmequote mit einer Konfiguration des Entwurfsmodells von 69,48 auf 58,55 %. Auch ein Vorschlag, den das Zielmodell anschließend verwirft, hat Zeit für die Erzeugung und Prüfung gekostet.

## Was die Ausgabekontrollen belegen

Über ein schnelles Modell, das unbemerkt eine Antwort verändert, lässt sich schwerer berichten als über ein langsames. Der Entwickler prüfte an 32 Abschnitten aus WikiText-2 mit jeweils 512 Token, wie stark die Wahrscheinlichkeiten für das nächste Token von einer Referenz abwichen. Die gemeldete mittlere Divergenz betrug 0,00211 für Q8_0 und 0,00475 für Q6_K. Die Werte beschreiben die Übereinstimmung bei einem bestimmten Textkorpus. Keiner verrät, wie gut das Modell ein schwieriges Programm bearbeiten oder in einem langen Gespräch Anweisungen befolgen wird.

Das Projekt dokumentiert auch, was ungeprüft blieb. In einer Testmatrix fehlen bei elf von zwölf Konfigurationen gespeicherte Hashwerte der Ausgaben. Alle zwölf fanden eine bestimmte Zeichenfolge wieder, die in der Mitte des Kontexts platziert worden war. Der einzige im Protokoll erhaltene Auszug enthält zusätzlichen Text. Die gesuchte Stelle wiederzufinden zeigt, dass sie zugänglich war. Ein Vergleich der vollständigen Ausgaben würde eine andere Frage beantworten, nämlich ob die Optimierung auch alles Übrige unverändert gelassen hat.

Das öffentlich verfügbare Notebook lädt dazu ein, die Messung zu wiederholen, allerdings mit einer Einschränkung. Es ist auf eine RTX PRO 6000 Blackwell mit 96 GB ausgelegt. Der Benchmark lief auf der 3090 mit einem bestimmten Entwicklungsstand von llama.cpp und einem separaten Patch. Das Notebook kann die Software vorführen. Eine Karte mit wesentlich mehr Speicher verändert aber genau den Engpass, der das Ergebnis auf dem Desktoprechner interessant machte. Für die ursprüngliche Maschine bleiben in der Benchmark-Tabelle zwei Zeilen entscheidend. Eine zeigt, wie schnell die Antwort erschien, die andere, wie lange das Lesen der Passage dauerte.

## Quellen

- https://github.com/V3sr/chonk.cpp
- https://github.com/V3sr/chonk.cpp/blob/main/docs/receipts/rtx3090_arm_e_100tps_finisher_receipt.json
- https://github.com/ggml-org/llama.cpp/pull/35028
