+++
title = "Ein Sprachmodell verlagert seinen Speicher größtenteils in Tabellen"
slug = "sprachmodell-verlagert-speicher-groesstenteils-in-tabellen"
description = "Der unabhängige Forscher Youngseong Kim hat ein kleines Sprachmodell rund um 7,96 GiB eingefrorener Korpustabellen gebaut, die ein von einem LLM geschriebener Compiler erzeugt hat. Das Modell übertraf in Kims Tests eine neuronale Vergleichsbasis mit gleicher Parameterzahl, doch der Vergleich lässt den Großteil des Systemspeichers außerhalb der Parameterzählung."
tags = ["research", "models"]
date = 2026-12-01T04:10:19+01:00
draft = false
+++

Ein Ingenieur für maschinelles Lernen beobachtete, wie ein Trainingslauf auf einer einzelnen GPU zu Ende ging. Das neuronale Netz im Checkpoint war klein genug, um es zu inspizieren. Daneben lag eine weitaus größere Sammlung von Tabellen: Milliarden von Korpuszählungen, bereits vor Beginn des Trainings festgelegt und bereit, die Anfragen des Netzes zu beantworten.

*Die Szenen am Anfang und am Ende dieses Artikels sind Illustrationen; die Personen darin sind erfunden.*

Der unabhängige Forscher Youngseong Kim hat eine Sprachmodellarchitektur entwickelt, die diese beiden Arten von Speicher trennt. Ein Netz mit 103 Millionen Parametern lernt per Gradientenabstieg, während ein 7,96 GiB großer Bestand dünn besetzter Tabellen eingefroren bleibt. Kim berichtet, das kombinierte System habe bei zurückgehaltenen Dokumenten eine Perplexität auf Wortebene von 46,4 erreicht, verglichen mit 52,1 für ein neuronales Vergleichsmodell mit demselben trainierten Grundgerüst. Der Preprint (Vorabveröffentlichung) wurde am 30. November veröffentlicht und hat kein Peer-Review durchlaufen.

## Ein Compiler statt eines Trainingslaufs

Das Projekt setzt bei einer anderen Frage an als jene, die den Großteil der Modellskalierung antreibt. Statt zu fragen, wie viele weitere Parameter ein Netz lernen kann, fragt Kim, wie viel nützliche Struktur sich direkt aus Text kompilieren lässt.

Gemini 4 Neon entwarf ein Programm, das Muster in 31,8 Milliarden Token aus FineWeb-Edu zählte. Das Programm wandelte diese Statistiken in 18 Kanäle dünn besetzter Tabellen um. Fünf Kanäle treffen Vorhersagen aus gewöhnlichen Folgen von ein bis fünf Token. Andere nutzen Wörter mit Lücken dazwischen, Synonymcluster, Begriffsassoziationen, explizite Regeln und Muster, die im aktuellen Dokument vorkommen.

Jeder Kanal bietet dieselbe Schnittstelle: eine kurze Auswahl möglicher nächster Token mit Bewertungen. Das neuronale Netz muss nicht all diese Zählungen selbst lernen. Es lernt, wann es ihnen vertrauen kann. Ein Engram-Block liest die Tabellen nach der vierten Transformer-Schicht aus, und ein weiteres Gate kombiniert ihre Kandidaten mit den Ausgabe-Logits des Modells.

Das verändert, was das Wort „Gewicht“ in diesem Experiment bedeutet. Die Tabellen machen mehr als 97 % der gespeicherten Bytes aus, doch kein einziger Gradientenschritt erzeugt sie. Sie sind die Ausgabe eines Compilers. Das trainierte Netz ist ein vergleichsweise schlankes Steuerungssystem, das ihre Vorschläge auswertet.

## Was die Tests zeigen

Kim trainierte das Netz mit 10 Milliarden Token und verglich es mit einem Modell, das dasselbe Grundgerüst ohne die Tabellen nutzte. Bei 2.000 zurückgehaltenen FineWeb-Edu-Dokumenten mit einer Kontextlänge von 1.024 Token lag die Perplexität des Tabellenmodells bei 46,4. Das Vergleichsmodell erreichte 52,1, sodass die berichtete Verbesserung 11 % betrug.

Die Arbeit berichtet zudem über einen durchschnittlichen Zuwachs von 1,2 Prozentpunkten bei zehn Zero-Shot-Aufgaben. Die größten Gewinne zeigten sich bei Aufgaben, die gängige Assoziationen zwischen Wörtern und Ereignissen belohnen – genau dort, wo ein großer Speicher aus Korpusstatistiken helfen dürfte. In einer Ablationsstudie verringerte das schrittweise Beibehalten weiterer Tabelleneinträge die Perplexität kontinuierlich, ohne dass im getesteten Bereich eine Sättigung erkennbar war.

Kim setzt den Perplexitätsabstand in Beziehung zu dem Skalierungsgesetz, das Jared Kaplan und Kollegen 2020 gemessen haben. Ihre Studie ergab, dass der Verlust eines Sprachmodells einem Potenzgesetz in Abhängigkeit von Modellgröße, Datenmenge und Rechenleistung für das Training folgt. Auf dieser Grundlage schätzt Kim, dass die Tabellen einen Zugewinn liefern, der vergleichbar damit ist, das neuronale Netz etwa 1,5-mal so groß zu machen.

Diese Schätzung will sorgfältig gelesen werden. Sie behauptet nicht, dass das gesamte Tabellensystem kleiner sei als ein 1,5-mal so großes Netz. Beide Seiten des berichteten Vergleichs haben rund 103 Millionen trainierte Parameter, doch eine Seite bringt zusätzlich 7,96 GiB eingefrorene Daten mit. Das Experiment isoliert den Nutzen davon, Korpusstatistiken aus den per Gradientenabstieg trainierten Parametern auszulagern. Es zeigt nicht, dass die zusätzlichen Informationen hinsichtlich Speicherplatz, Speicherverkehr oder technischer Komplexität kostenlos wären.

## Fakten außerhalb des Netzes

Die Architektur enthält eine zweite Art von externem Speicher für Aktualisierungen nach dem Training. Kim testete sie mit 10.000 aufeinanderfolgenden Änderungen aus WikiBigEdit, einem Vergleichstest (Benchmark) realer Wikidata-Aktualisierungen, den Lukas Thede und Kollegen entwickelt haben.

Für jede Änderung speichert die Bearbeitungsschicht ein Subjekt, einen aus dem verborgenen Zustand des Modells gebildeten Schlüssel sowie die Antwort-Token. Sie wird nur aktiv, wenn das Subjekt in den vorangehenden 64 Token vorkommt und der verborgene Zustand eng mit dem gespeicherten Schlüssel übereinstimmt. Sind diese Bedingungen erfüllt, hebt sie das nächste Antwort-Token über den aktuell höchsten Logit-Wert des Modells. Der Eintrag besteht aus einfachen Daten und lässt sich daher einsehen, ersetzen oder löschen, ohne das Netz neu zu trainieren.

Kim berichtet nach allen 10.000 Änderungen von exakten Antworten bei 99,9 % der bearbeiteten Fragen und 97,4 % ihrer Paraphrasen. Die Antworten auf 98,2 % unabhängiger Fragen blieben unverändert. Jede Hinzufügung dauerte auf einer T4-GPU etwa 12 Millisekunden, und die Validierungsperplexität veränderte sich um 0,003 %.

Vergleichsmodelle mit Feinabstimmung (Fine-Tuning) und LoRA gaben in demselben berichteten Experiment höchstens 36,3 % der Änderungen korrekt wieder, während ihre Perplexität auf über 1.000 anstieg. Thedes ursprüngliche WikiBigEdit-Studie liefert den Grund, warum dieses Ergebnis Beachtung verdient: Verfahren, die bei kleinen oder synthetischen Bearbeitungstests gut abschneiden, können Schwierigkeiten bekommen, wenn sich Aktualisierungen in realistischem Umfang ansammeln.

Die Bearbeitungsschicht schränkt die Aussagekraft zugleich ein. Sie schreibt keine gelernte Repräsentation der Welt um. Sie erkennt ein eng definiertes Subjekt und einen bestimmten Zustand und überschreibt dann die Bewertungen für das nächste Token. Ihre sehr hohe Abrufquote belegt daher den Nutzen eines expliziten Eintragssystems, lässt aber offen, wie gut das Verfahren mit weiterreichenden Folgen einer geänderten Tatsache umgeht.

## Eine andere Grenze für ein Modell

Das Experiment reiht sich in eine längere Debatte darüber ein, wo Wissen liegen sollte. Retrieval-Systeme halten Dokumente außerhalb eines Modells und rufen sie zur Laufzeit ab. Verfahren zur Wissensbearbeitung verändern Parameter oder Aktivierungen. Kims Entwurf platziert kompilierte Sprachstatistiken und Faktenkorrekturen neben dem neuronalen Netz und bringt dem Netz anschließend bei, wie es sie abfragt.

Diese Trennung bringt praktische Vorteile mit sich. Eine Tabelle lässt sich aus einem neuen Korpus neu erzeugen, ohne das Netz mit 103 Millionen Parametern neu zu trainieren. Ein Bearbeitungseintrag kann entfernt werden. Ein Mensch kann die Regel einsehen, die eine Antwort geändert hat. Das sind Eigenschaften, die undurchsichtige gelernte Gewichte von Natur aus nicht bieten.

Sie verlagern jedoch auch Kosten, statt sie zu beseitigen. Das Kompilierungskorpus aus 31,8 Milliarden Token unterscheidet sich vom Trainingskorpus aus 10 Milliarden Token. Die Tabellen beanspruchen wesentlich mehr Speicherplatz als das Netz und müssen während der Inferenz abgefragt werden. Die berichtete Arbeit nutzt eine einzige Architektur, eine einzige Größenordnung und vom Autor selbst durchgeführte Evaluierungen. Sie klärt noch nicht, wie sich der Tabellenzugriff unter Latenzanforderungen im Produktivbetrieb, über verschiedene Sprachen hinweg oder bei einem deutlich größeren neuronalen Grundgerüst verhält.

Kim hat den Code und die Ergebnisartefakte veröffentlicht, wodurch sich diese Fragen überprüfen lassen. Der nützliche Gedanke dahinter ist bescheiden und konkret: Ein Sprachmodell muss einem neuronalen Netz nicht abverlangen, jede Zählung auswendig zu lernen, die ein deterministisches Programm lesbarer aufbewahren kann.

Der Ingenieur schloss das Trainings-Dashboard und öffnete stattdessen einen der gespeicherten Einträge. Die Antwort lag dort als Daten vor: ein Subjekt, ein Schlüssel und eine Folge von Token. Sie zu löschen würde weniger Zeit kosten als ein weiterer Gradientenschritt.

## Quellen

- Kaplan, J., et al. (2020). *Scaling Laws for Neural Language Models*. https://arxiv.org/abs/2001.08361
- Kim, Y. (2026). *A Language Model Architecture Whose Initial Weights an LLM Can Write as Code*. https://www.preprints.org/manuscript/202611.3172
- Kim, Y. (2026). *wtable-lm: Code and Results*. https://github.com/Kim-Ai-gpu/wtable-lm
- Thede, L., Roth, K., Bethge, M., Akata, Z., & Hartvigsen, T. (2025). *WikiBigEdit: Understanding the Limits of Lifelong Knowledge Editing in LLMs*. https://proceedings.mlr.press/v267/thede25a.html
