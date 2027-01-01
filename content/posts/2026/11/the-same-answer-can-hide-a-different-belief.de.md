+++
title = "Dieselbe Antwort kann eine andere Überzeugung verbergen"
slug = "dieselbe-antwort-kann-eine-andere-ueberzeugung-verbergen"
description = "Eine neue Studie zeigt, dass Sprachmodelle identische Vorhersagen treffen und den nächsten Hinweis dennoch völlig unterschiedlich gewichten können. Für Agenten, Evaluierungssysteme und kritische Anwendungen reichen übereinstimmende Ausgaben nicht aus."
tags = ["research", "models", "agents"]
date = 2026-11-07T04:18:00+01:00
draft = false
+++

Angenommen, zwei Risikomodelle beziffern die Ausfallwahrscheinlichkeit eines Lieferanten beide auf 30 %. Ein Einkaufsteam würde sie normalerweise als austauschbar betrachten. Dann trifft eine Meldung über verspätete Zahlungen ein. Das eine Modell korrigiert seine Einschätzung auf 35 %, das andere springt auf 70 %. Dieses Einstiegsszenario ist nur eine Illustration, doch das darin beschriebene Versagen ist Gegenstand eines neuen Preprints (Vorabveröffentlichung): Dieselbe Antwort heute kann eine andere Antwort auf die nächste Frage verbergen.

*Same Answer, Different Future*, verfasst von Forschenden der UC Berkeley und von Google DeepMind, untersucht, was Sprachmodelle tun, nachdem ihre aktuellen Vorhersagen auf denselben Wert gebracht wurden. Das zentrale Ergebnis ist schlicht und unbequem. Übereinstimmung zu einem bestimmten Zeitpunkt bedeutet nicht, dass Einigkeit darüber besteht, wie neue Hinweise diese Vorhersage verändern sollten. Ein Prüfverfahren, das nur die aktuelle Antwort kontrolliert, kann daher Systeme zertifizieren, deren künftiges Verhalten sich erheblich unterscheidet.

## Gleiche Vorhersage, anderer Weg

Die Autoren nutzen eine kontrollierte Bernoulli-Aufgabe. Ein Modell erhält eine Folge binärer Beobachtungen und sagt die Wahrscheinlichkeit der nächsten vorher. Da die korrekte Aktualisierung mathematisch eindeutig ist, lässt sich im Experiment die vom Modell genannte Antwort von dem Gewicht trennen, das es zusätzlichen Hinweisen beimisst.

Bei drei Modellen mit offenen Gewichten (Open-Weight-Modellen) erzeugen die Forschenden über vier textuelle Wege und zwei Aktivierungseingriffe übereinstimmende Ausgangsvorhersagen. Die textuellen Wege können dazu führen, dass das Modell dieselbe Wahrscheinlichkeit nennt, obwohl es unterschiedliche Beschreibungen der Beobachtungen, Zusammenfassungen oder Annahmen verarbeitet hat. Die internen Eingriffe verändern die Aktivierungen direkt. Sobald die Ausgangswerte übereinstimmen, erhalten die Modelle dieselben neuen Beobachtungen.

Ihre Aktualisierungen laufen auseinander.

Die Studie misst ein „effektives Evidenzgewicht“: also wie stark sich die Vorhersage eines Modells durch neue Daten verschiebt. Modelle mit derselben Ausgangswahrscheinlichkeit können sich verhalten, als hätten sie sehr unterschiedliche Mengen an früheren Belegen gesehen. Ein Modell, das sehr sicher auftritt, bewegt sich kaum; eines, das seine aktuelle Antwort als schwach gestützt behandelt, reagiert deutlich stärker. Die sichtbare Zahl verrät nicht, in welchem Zustand sich das Modell befindet.

Das ist nicht bloß ein Formulierungseffekt. Die Autoren berichten, Zusammenfassungen skalierten nur schwach mit der Zahl der Beobachtungen, die sie angeblich repräsentieren. Einem Modell mitzuteilen, dass eine Kennzahl eine große Stichprobe zusammenfasst, verleiht dieser Zahl nicht verlässlich jene Trägheit, die ein bayesianischer Beobachter ihr beimessen würde. Umgekehrt kann das ausdrückliche Abfragen des Schlussfolgerns (Reasoning) eines Modells dessen effektive Evidenzgewichte um Größenordnungen verändern. Nach einer ausführlicheren Begründung zu fragen, ist nicht immer eine passive Messung; es kann den gemessenen Prozess selbst verändern.

## Warum einmaliges Steuern fragil ist

Die Aktivierungsexperimente machen das Ergebnis für die Modellsteuerung besonders relevant. Ein gezielter Eingriff kann eine unmittelbare Vorhersage auf den gewünschten Wert lenken. Doch sobald das Modell neue Hinweise erhält, verblasst dieser Effekt häufig. Der Eingriff hat den angezeigten Zustand angepasst, ohne notwendigerweise die dahinterliegende Aktualisierungsregel zu verändern.

Diese Unterscheidung ist für jedes System entscheidend, das über längere Zeit hinweg handelt. Ein Kundenservice-Agent stimmt im Test vielleicht einer Erstattungsrichtlinie zu, legt eine mehrdeutige Nachricht im laufenden Betrieb aber anders aus. Ein Handelsmodell teilt möglicherweise eine Risikoeinschätzung mit seinem Nachfolger, reagiert auf das nächste Marktsignal jedoch stärker. Ein medizinischer Assistent erreicht in einem Vergleichstest (Benchmark) vielleicht eine kalibrierte Wahrscheinlichkeit, aktualisiert sie bei einem neuen Symptom aber uneinheitlich.

Keiner dieser Fehlschläge wird durch die Studie selbst nachgewiesen. Ihre Aufgabe ist bewusst eng gefasst, und eine kontrollierte Wahrscheinlichkeitsschätzung ist weit einfacher als Medizin, Finanzmärkte oder Kundenservice. Die Beispiele sind mögliche Folgen, die es zu prüfen gilt, keine bereits bewiesenen Behauptungen der Autoren. Das Experiment belegt jedoch die fehlende Eigenschaft: Identische aktuelle Ausgaben kennzeichnen keine identischen künftigen Verläufe.

## Evaluierungen brauchen Verläufe

Die meisten Modellevaluierungen sind Momentaufnahmen. Sie legen eine Eingabe vor, erfassen eine Ausgabe und bewerten sie anhand einer Referenz oder eines Bewertungsmodells. Kalibrierungstests gehen über die reine Trefferquote hinaus, indem sie prüfen, ob Vorhersagen von 70 % auch in rund 70 % der Fälle zutreffen. Doch selbst eine kalibrierte Momentaufnahme kann die hier aufgedeckte Dynamik verdecken. Zwei Systeme können über eine Verteilung hinweg gleich genau und gleich gut kalibriert sein, aber unterschiedlich reagieren, wenn Hinweise schrittweise eintreffen.

Frühere Arbeiten zur Überzeugungsrevision in Sprachmodellen haben bereits gezeigt, dass Modelle uneinheitlich aktualisieren können, wenn Fakten einander widersprechen oder sich der Kontext ändert. Die Forschung zur probabilistischen Kohärenz untersucht, ob eine Menge geäußerter Überzeugungen grundlegenden mathematischen Gesetzmäßigkeiten folgt. Die neue Studie fügt eine zeitliche Dimension hinzu: Selbst wenn die aktuelle Überzeugung festgehalten wird, beeinflusst der Weg, auf dem sie herbeigeführt wurde, was als Nächstes geschieht.

Eine aussagekräftigere Evaluierung würde daher Aktualisierungskurven prüfen. Sie würde Modellen dieselben Ausgangsbelege in verschiedenen Darstellungen geben, ihre genannten Vorhersagen angleichen und anschließend identische zusätzliche Beobachtungen einspeisen. Die Bewertung würde nicht nur die endgültige Antwort umfassen, sondern auch die Empfindlichkeit gegenüber Stichprobengröße, Reihenfolge, Rahmung und Abfrageart. Bei einem Agenten bestünde der entsprechende Test darin, eine Aufgabe erneut durchzuspielen, bei der derselbe Betriebszustand über unterschiedliche Vorgeschichten erreicht wurde.

Das spricht auch dafür, die Herkunft von Informationen zu bewahren. Speichert eine Anwendung lediglich die jüngste Zusammenfassung eines Modells, verwirft sie unter Umständen Angaben, die für künftige Aktualisierungen nötig sind. Eine strukturierte Aufzeichnung der Beobachtungen, ihrer Quellen und der Umwandlung, aus der die Zusammenfassung hervorging, liefert dem nächsten Inferenzschritt eine belastbarere Grundlage als ein Satz, der Zuversicht behauptet. Speichersysteme sollten nicht bloß Schlussfolgerungen festhalten, sondern genügend Belegstruktur bewahren, damit sich diese Schlussfolgerungen auf vorhersehbare Weise revidieren lassen.

## Was Entwickler jetzt tun können

Die Studie liefert kein universelles Korrekturverfahren, legt aber drei praktische Schutzmechanismen nahe.

Erstens sollten Sequenzen statt einzelner Durchgänge getestet werden. Nach einem bestandenen Ausgangsfall sollten zusätzliche Hinweise folgen, um zu vergleichen, wie stark sich die Antwort über gleichwertige Prompts (Eingaben) hinweg bewegt.

Zweitens sollte nicht vorausgesetzt werden, dass eine sprachliche Sicherheitsangabe eine Stichprobengröße abbildet. Wenn die Zahl der Beobachtungen zählt, sollte sie als strukturierte Daten vorgehalten werden, und einfache Aktualisierungen sollten möglichst außerhalb des Modells berechnet werden.

Drittens sollten Abfragetechniken und Aktivierungseingriffe als Interventionen verstanden werden, nicht als transparente Einblicke. Eine Aufforderung zum schrittweisen Schlussfolgern (Chain-of-Thought), ein Zusammenfassungs-Prompt oder ein interner Eingriff kann das spätere Verhalten verändern. Entscheidend ist nicht nur, ob sich die unmittelbare Antwort verbessert hat, sondern ob die Änderung auch unter neuen Informationen Bestand hat.

Verwandte Arbeiten zum bayesianischen Lehren bieten einen aufschlussreichen Kontrast. Eine gute Lehrkraft wählt Beispiele mit dem Wissen aus, wie Lernende ihre Annahmen aktualisieren. Ein System, dessen Aktualisierungsregel sich mit der Darstellung ändert, erschwert dieses Lehrproblem: Dasselbe Beispiel kann je nach dem verborgenen Weg zur aktuellen Antwort unterschiedlich stark wirken.

## Der nächste Bericht

Zurück zu den beiden Risikomodellen für Lieferanten. Das Einkaufsteam weiß nun, dass 30 % keine vollständige Zustandsbeschreibung sind. Bevor es eines der beiden Modelle freigibt, spielt es die Meldung über verspätete Zahlungen nach mehreren gleichwertigen Vorgeschichten durch und zeichnet die vollständige Aktualisierungskurve auf. Auch diese Schlussszene ist eine Illustration. Die dahinterliegende Disziplin ist es nicht.

Für Systeme, die eine einzige Vorhersage treffen und dann enden, mag Übereinstimmung in der Momentaufnahme genügen. Agenten enden selten. Sie merken sich Informationen, erhalten neue Hinweise, überarbeiten Pläne und handeln erneut. Sobald ein Modell eine Zukunft hat, gehört die Qualität seiner nächsten Aktualisierung zur Bewertung seiner heutigen Antwort.

## Quellen

- *Same Answer, Different Future: Language Models Hide Their Belief Updating* — https://arxiv.org/abs/2611.07913
- *Belief Revision in Large Language Models* — https://aclanthology.org/2024.emnlp-main.586/
- *From Drift to Coherence: Probabilistic Beliefs in Language Models* — https://proceedings.mlr.press/v306/kim26ah.html
- *Bayesian teaching and learning with language models* — https://www.nature.com/articles/s41467-025-67998-6
