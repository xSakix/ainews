+++
title = "Warum ein Programmieragent das Urteil der Codeprüfung verliert"
slug = "warum-ein-agent-das-urteil-der-codepruefung-verliert"
description = "Ein Gedächtnistest unterscheidet zwei Gründe, aus denen ein Programmieragent eine Antwort übersehen kann. Einer davon zeigt sich, bevor das Modell, das die Suchergebnisse sortiert, den entscheidenden Beleg überhaupt zu sehen bekommt."
tags = ["agents", "research", "tools"]
date = 2026-12-10T06:24:48+01:00
draft = false
+++

In Nachricht 341 steht das Urteil einer Codeprüfung. Ein Test sollte eine laufende Aktualisierung per Streaming prüfen, hatte dafür aber einen Aufruf erzeugt, dessen Ergebnis bereits vollständig vorlag. Der Prüfer verwies auf die betreffenden Testzeilen und hielt den geprüften Versionsstand fest. Wer Wochen später darauf zurückkommt, erinnert sich vielleicht an die neue Funktion: Seit Pull Request 108 ließen sich aufgezeichnete Gedankengänge anklicken. Keines dieser Erkennungsmerkmale taucht im Wortlaut der Nachricht auf, die den Fehler erklärt.

David Corvoysier wählte diesen Austausch, um ein Gedächtnisproblem von Programmieragenten zu erklären. Zwischen den Begriffen, die den Auftrag kennzeichnen, und dem Befund des Prüfers liegen sechzehn Werkzeugaufrufe und Ergebnisse. Ein Archiv kann jedes Byte der Sitzung enthalten und trotzdem den überzeugenden Eindruck erwecken, die Antwort sei verloren gegangen. Der Entwickler fragt nach einer Funktion. Die Wörter, mit denen eine Suchmaschine die Antwort fände, beschreiben einen Testaufbau.

## Eine Frage, die tatsächlich jemand stellen könnte

Corvoysier entwickelte recall-eval ausgehend von dieser Distanz zwischen dem, woran sich ein Mensch erinnert, und dem, was die Maschine aufgezeichnet hat. Die Fragen zielen auf eine Entscheidung, eine Untersuchung oder ein Urteil ab. Wer im Projekt nach einer früheren Entscheidung sucht, weiß meist nicht mehr genau, mit welchem Satz sie verkündet wurde. Wer sich an diesen Satz erinnert, braucht womöglich gar keine Gedächtnisstütze.

Die Fragen benennen das Thema, ohne die Antwort vorwegzunehmen. Regeln begrenzen, wie stark sich der Wortlaut von Frage und Beleg überschneiden darf. Als richtiger Treffer gilt sowohl die ursprüngliche Nachricht als auch eine spätere Passage, die den Befund wiederholt. Eine Commit-Nachricht, die das Urteil korrekt wiedergibt, kann also genauso viele Punkte einbringen wie die Codeprüfung selbst. Das trägt dem Alltag in der Softwareentwicklung Rechnung. Am leichtesten findet man eine Entscheidung oft in einem Vermerk wieder, der erst im Nachhinein entstand.

Der Datensatz umfasst 676 Fragen in sechs Gruppen. Vier beruhen auf echten Programmiersitzungen. Als zwei Kontrollgruppen dienen dieselben Chats übers Programmieren auf Englisch und Chinesisch, ohne Werkzeugaufrufe. Dass die Gespräche in beiden Sprachen inhaltlich gleich bleiben, liefert einen nützlichen Bezugspunkt für den Vergleich. Ein Werkzeug kann Diskussionen übers Programmieren gut durchsuchen und sich mit den Aufzeichnungen schwertun, die beim Programmieren selbst entstehen.

## Wo die Antwort verschwindet

Das Referenzverfahren arbeitet mit einer vertrauten Aufgabenteilung. Eine Stichwortsuche wählt dreißig Nachrichten aus. Ein zweites Modell liest die Vorauswahl, schätzt für jede Nachricht, wie gut sie zur Frage passt, und gibt die besten acht zurück. Bei einem enttäuschenden Ergebnis liegt es für Entwickler nahe, ein leistungsfähigeres zweites Modell auszuprobieren. Das kann helfen, wenn die Antwort auf Platz neun gelandet ist. Fehlt sie schon unter den dreißig Treffern der ersten Suche, ist die Erfolgschance gleich null.

Die Kontrollgruppen machen diesen Unterschied sichtbar. Bei ShareGPT platzierte das System aus Suche und Neusortierung bei 96 % der Fragen eine Antwort unter den ersten acht Treffern. Bei den Programmiersitzungen fehlte für 19–33 % der Fragen bereits in der Vorauswahl eine Antwort. Zwei Systeme können gleich enttäuschende Endergebnisse liefern und völlig unterschiedliche Korrekturen erfordern. In einem Fall hilft eine bessere Sortierung. Im anderen gilt es neu festzulegen, welche Textpassagen die Suche jeweils als Einheit behandelt.

Die von Corvoysier getestete Alternative funes indexiert Sitzungen lokal und liefert Textpassagen samt Herkunft. Zu einem Treffer kann das Werkzeug benachbarte Gesprächsbeiträge mitliefern. Verwendet die Ausgabe eines Werkzeugs andere Begriffe als die Anweisung, die den Aufruf ausgelöst hat, kann ein Ausschnitt aus dem gemeinsamen Gespräch den Zusammenhang wiederherstellen. In den veröffentlichten Vergleichen brachten benachbarte Beiträge bei Programmierprotokollen 15 bis 30 Prozentpunkte hinzu, bei gewöhnlichen Chats höchstens einen Punkt. Dieser Unterschied spricht deutlicher dafür, Gesprächsbeiträge zusammenzuhalten, als es der Gesamtplatz des Werkzeugs in einer Rangliste könnte.

## Was es kostet, mehr Text zurückzugeben

Ein Treffer kann mehrere Nachrichten enthalten. Daraus ergibt sich ein zweites Messproblem. Ginge es allein darum, dass die Antwort irgendwo vorkommt, könnte ein Werkzeug die gesamte Sitzung zurückgeben. Trotz perfekter Trefferquote bliebe dem nächsten Agenten die ursprüngliche Aufgabe, den nützlichen Satz zu finden. Außerdem würde die Sitzung den Platz belegen, den der Agent braucht, um aktuelle Dateien zu lesen, neue Anweisungen zu befolgen und seine Entscheidung zu erklären.

Das Bewertungsprogramm gibt deshalb neben der Zahl der beantworteten Fragen auch den Umfang der Rückgabe an. In einem veröffentlichten Durchlauf fand funes bei 87 von hundert Fragen einen Beleg unter acht Treffern. Nur bei 38 Suchen stand er an erster Stelle. Der Median der Antwortlänge betrug 15.656 Zeichen. Für Entwickler, die entscheiden, wie viel Vorgeschichte ein Agent erhalten soll, beschreiben diese drei Zahlen unterschiedliche Erfahrungen. Es hilft, den Beleg irgendwo in einem umfangreichen Textpaket zu finden. Steht die entscheidende Passage gleich am Anfang, erspart das dem Leser eine weitere Suche.

Corvoysier hat funes anhand dieser Fragen abgestimmt. Die Werte von 82–92 % in den Gruppen mit Programmiersitzungen zeigen daher, was das Verfahren in vertrautem Material wiederfindet. Ein Entwicklungsteam, das funes für ein privates Repository erwägt, könnte eine andere Erkenntnis gewinnen, wenn es vor der Anpassung des Werkzeugs echte Fragen für den Test zurücklegt. Ein fehlgeschlagener Build, ein verworfener Entwurf und eine ausdrücklich zugestandene Ausnahme hinterlassen selbst im Archiv eines einzigen Teams unterschiedliche Spuren.

Bei der Prüfung von Pull Request 108 kann schon ein Treffer, der die Funktion nennt, einen Entwickler in die richtige Gegend führen. Der tatsächlich benötigte Beleg ist kürzer und genauer: Der Test hatte für einen Aufruf, der noch laufen sollte, ein fertiges Ergebnis geliefert. Dieser Satz verrät der nächsten Person, was sie ändern muss. Wie weit er vom Namen der Funktion entfernt steht, lässt sich jetzt mit einem Gedächtnistest messen.

## Quellen

- Corvoysier, D. (2026). *Can Your Agent’s Memory Find the Answer?* https://huggingface.co/blog/recall-eval
- Corvoysier, D. (2026). *Funes recall evaluation results*. https://huggingface.co/datasets/dacorvo/funes-recall-eval
- Hugging Face (2026). *Funes*. https://github.com/huggingface/funes
- Hugging Face (2026). *Recall-eval*. https://huggingface.co/datasets/huggingface/recall-eval
