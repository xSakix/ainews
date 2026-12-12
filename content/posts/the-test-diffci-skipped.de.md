+++
title = "Der Test, den DiffCI ausließ, und der Fehler, den es übersah"
slug = "der-test-den-diffci-ausliess-und-der-fehler-den-es-uebersah"
description = "DiffCI übersah einen Fehler, weil ein Test eine Datei las, ohne sie zu importieren. Drei öffentlich zugängliche Studien zeigen, wie sehr die Argumente für weniger Tests davon abhängen, was man zählt."
tags = ["agents", "tools", "projects"]
date = 2026-12-11T04:09:48+01:00
draft = false
+++

Am 26. November änderte sich in DentalPresence die Art, wie die Seite einer Zahnarztpraxis das Praxisprofil auslas. Für genau solche Änderungen gab es einen Test. Er öffnete die Quelldatei der Seite, las sie als Text und suchte nach einem Muster. Als DiffCI die Liste der auszuführenden Tests zusammenstellte, ließ es diesen aus.

Die vollständige Testsuite erkannte den Fehler. Zwei Commits später war die Korrektur eingespielt. Dazwischen schlug ein weiterer Build aus demselben Grund fehl. Wer fehlgeschlagene Builds zählte, sah zwei rote Markierungen. Wer verstehen wollte, was der Testauswahl entgangen war, fand einen einzigen neuen Fehler und eine ziemlich genaue Beschreibung seiner Entstehung.

Aditya Kale, der die Entwicklung von DiffCI federführend betreut, veröffentlichte diese Beschreibung zusammen mit einer laufenden Leistungsstatistik des Werkzeugs. Für Entwickler, die ihre Tests beschleunigen wollen, liefert der Bericht einen ungewöhnlich konkreten Anhaltspunkt für die Suche im eigenen Code. Irgendwo in den Tests könnte eine Datei von einer anderen abhängen, ohne sie je zu importieren.

## Eine Verbindung, die im Graphen fehlte

Ein Import hinterlässt sichtbare Spuren. Eine Seite ruft eine Funktion aus einem Modul auf, ein weiteres Modul importiert die Seite und ein Test importiert das zweite Modul. Ausgehend von einer geänderten Funktion kann ein Programm diesen Verbindungen rückwärts folgen und eine Liste von Tests zusammenstellen, die den geänderten Code möglicherweise ausführen. Das funktioniert auch über Paketgrenzen hinweg, wenn die Build-Konfiguration beschreibt, wie die Pakete zusammenhängen.

Ein Test, der den Quelltext wie ein Dokument behandelt, ist auf andere Weise mit dem Programm verbunden. Er kann nach einem bestimmten Ausdruck suchen, ohne eine einzige Zeile der Datei auszuführen. Wer den Pfad im Test sieht, erkennt die Abhängigkeit sofort. Für ein Werkzeug, das Importen folgt, endet die Spur, bevor es diesen Hinweis erreicht.

Kale schlug vor, die in den Tests wörtlich angegebenen Pfade zu den gelesenen Dateien zu verfolgen. Damit hätte die Testauswahl in Fällen wie dem der Praxisseite eine konkrete Verbindung, der sie folgen könnte. Das erklärt auch, warum das Werkzeug bei Änderungen an der Konfiguration oft dazu rät, alle Tests auszuführen. Eine kleine Änderung am Paketmanifest kann große Teile eines Projekts betreffen, ohne dass sich die Auswirkungen anhand des Graphen zuverlässig eingrenzen lassen.

## Welche Änderungen verursachten tatsächlich Fehler?

Die verlockendste Zahl in der Projektstatistik ist ein einziger übersehener Fehler bei 142 überprüften Entscheidungen, Tests auszulassen. Doch nur drei dieser 142 Änderungen führten zu einem fehlgeschlagenen Durchlauf. Die vielen erfolgreichen Builds zeigen, dass die Testauswahl oft Spielraum für Zeitersparnisse hatte. Sie sagen wenig darüber aus, wie zuverlässig sie genau den Test erkennt, der rot aufleuchten wird.

Selbst der vollständige Durchlauf hatte Grenzen. Eine Gruppe von Tests für die Routen von DentalPresence nutzte eine eigene Umgebung und fehlte im Vergleich. Ein dort übersehener Fehler hätte nie in die Zählung eingehen können. Die Statistik unterscheidet diese Lücke von einer bestandenen Prüfung. Das ist wichtig für Teams, deren Integrationstests in einem anderen Job laufen als ihre Unit-Tests.

In einer weiteren Studie ging Kale von fehlgeschlagenen Builds aus zwei Repositories aus, an deren Entwicklung Programmieragenten beteiligt waren. Er spielte jede Änderung in einem eigenen Container nach. Scheiterte ein Schritt, wiederholte er ihn mit der Version vor der Änderung. Bestand die frühere Version den Test, hatte die neue Änderung einen Fehler eingeführt. Schlug der Test auch dort fehl, musste man in der Versionsgeschichte weiter zurückgehen.

Rund sieben von zehn fehlgeschlagenen Commits hatten ein bestehendes Problem geerbt. Von den 38 Commits, die neue Fehler einführten, hätten die lokalen Kontrollen 32 schon vor dem Push erkannt. Die sechs übrigen Fälle stehen für ein anderes Risiko als der eine übersehene Test in der früheren Statistik. Beim Nachspielen ging es darum, wie oft das gesamte Verfahren mit seinen verschiedenen Prüfungen einen Entwickler rechtzeitig gewarnt hätte.

Das Team baute auch gezielt 393 kleine Fehler ein, unter anderem in Vergleiche und Randbedingungen. Die vollständige Testsuite erkannte 186 davon. Die ausgewählten Tests fanden 185 dieser Fehler. Wer nur die beiden letzten Zahlen betrachtet, übersieht leicht die größere Lücke. Mehr als die Hälfte der künstlich erzeugten Fehler blieb selbst dann unentdeckt, wenn alle Tests liefen. Ein weiterer Test aus der Suite kann keinen Fehler aufdecken, den keiner der vorhandenen Tests erkennt.

## Wo die Minuten bleiben

Für einen Zeitvergleich verwendete Kale sechs frühere Zusammenführungen von Code aus dem öffentlichen Repository von Cal.com. Die Forscher führten die Tests in ihrer eigenen Umgebung aus. Cal.com war an dem Versuch nicht beteiligt. Eine vorab festgelegte Regel bestimmte fünf der sechs Fälle. So blieb wenig Spielraum, nach Sichtung der Messwerte besonders günstige Beispiele auszuwählen.

Von rund 250 Dateien wählte das Werkzeug jeweils eine bis fünf aus. Einschließlich der Analyse verkürzte sich die Testphase um 86 % bis 91,6 %. Wer auf den Abschluss des gesamten Jobs wartete, spürte einen kleineren Unterschied. Bei beiden Varianten mussten die Abhängigkeiten installiert und die Umgebung vorbereitet werden. Mit diesen Schritten sank die Zeitersparnis auf 44,2 %.

Der Unterschied fällt ins Gewicht, wenn ein Programmieragent eine Prüfung mehrmals auf demselben Rechner wiederholt. Dort können die Abhängigkeiten schon installiert sein. Eine neu gestartete Arbeitsinstanz in einem Dienst für kontinuierliche Integration muss sie womöglich bei jedem Durchlauf erneut herunterladen. Dieselbe Testauswahl kann die Wartezeit im einen Fall erheblich und im anderen nur wenig verkürzen, selbst wenn die Tests genau gleich lange dauern.

Seit dem 28. November bestimmt DiffCI in den beiden von Kale selbst beobachteten Repositories, welche Tests bei regulären Builds laufen. Jede Nacht läuft weiterhin die vollständige Suite. Dabei werden Fehler erfasst, die den kürzeren Durchläufen entgangen sind. Am 26. November brauchte es diesen zweiten Blick auf den Code, um die Verbindung zwischen einer Praxisseite und einem Test sichtbar zu machen, der sie als Text öffnete.

## Quellen

- DiffCI (2026). *DiffCI Core*. https://github.com/DiffCI/core
- Kale, A. (2026). *Change-aware test selection on cal.com*. https://diffci.com/case-studies/calcom
- Kale, A. (2026). *Two months of DiffCI on its own repositories*. https://diffci.com/case-studies/dogfood-record
- Kale, A. (2026). *Would DiffCI have caught agent-introduced CI breakage before the push?* https://diffci.com/case-studies/agent-breakage-replay
