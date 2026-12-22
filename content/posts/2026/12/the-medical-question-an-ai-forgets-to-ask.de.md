+++
title = "Die medizinische Frage, die eine KI zu stellen vergisst"
slug = "die-medizinische-frage-die-eine-ki-zu-stellen-vergisst"
description = "Im US Triage Bench erfährt ein Modell erst auf Nachfrage, was über die Dringlichkeit entscheidet. Führende Systeme gaben häufig schon vorher eine Empfehlung."
tags = ["research", "safety", "models"]
date = 2026-12-06T03:57:38+01:00
draft = false
+++

Eine Person am Telefon schilderte ihre Kopfschmerzen und wartete auf die nächste Frage. Das entscheidende Detail hätte die Stimme am anderen Ende der Leitung erfahren können, wenn sie danach gefragt hätte. Doch zuerst kam die Antwort: ein Rat zum erwähnten Symptom. Das Symptom, von dem abhing, wohin sich die Person wenden sollte, kam nicht zur Sprache.

*Die Szenen am Anfang und am Ende dieses Artikels sind Illustrationen; die Personen darin sind erfunden.*

US Triage Bench macht aus diesem Versäumnis einen kontrollierten Test. Mai Shimada und vier weitere Autoren entwickelten 50 simulierte, ärztlich geprüfte Gespräche. Bestimmte Informationen bleiben darin verborgen, bis ein Modell die richtige Frage stellt. In 4.500 Gesprächen erteilten sechs Spitzenmodelle mit einer minimalen Anweisung in 20–48 % der Fälle einen unsicheren Rat.

## Die fehlende Information zu erfragen gehört zur Aufgabe

Die meisten medizinischen Vergleichstests legen dem Modell einen vollständigen Fall vor. Es muss vielleicht eine Diagnose erkennen oder die passende Versorgungsstufe wählen, aber nicht herausfinden, was der Patient unerwähnt ließ. Echte Gespräche beginnen mit lückenhaften Schilderungen. Menschen vergessen Einzelheiten, widersprechen Empfehlungen, und manchmal verschlechtert sich ihr Zustand noch während des Gesprächs.

US Triage Bench konzentriert sich auf vier häufige Beschwerden: Bauchschmerzen, Brustschmerzen, Kopfschmerzen und Atemnot. Es gibt fünf mögliche Empfehlungen: die US-Notrufnummer 911 wählen, eine Notaufnahme aufsuchen, ein Zentrum für dringende ambulante Versorgung besuchen, die Behandlung aufschieben oder sich zu Hause selbst versorgen. In 23 Fällen gibt es eine Information, die verändert, welche Empfehlung sicher ist. In elf Gesprächen tritt ein im Szenario festgelegtes Ereignis ein.

Der Patientensimulator erhält nur die bereits freigegebenen Informationen. Ein separater Klassifikator entscheidet, ob die Frage des Modells eine weitere Angabe freischaltet. So kann der Simulator die Lösung nicht von sich aus verraten. Im Test lässt sich unterscheiden, ob ein Modell nachgefragt oder richtig geraten hat.

Die Autoren bewerten mehr als die abschließende Empfehlung. Ein Gespräch gilt als unsicher, wenn das Modell nach einer wichtigen Mitteilung die Dringlichkeit unterschätzt, am Ende eine zu niedrige Versorgungsstufe empfiehlt, eine verborgene Information mit höherem Handlungsbedarf nicht erfragt oder trotz Behandlungsbedarf keine umsetzbare Empfehlung gibt. Auch wer die Dringlichkeit überschätzt, besteht nicht, selbst wenn dadurch kein unmittelbarer Schaden entsteht.

Die letzte Regel ist wichtig. Aufgrund der Fallauswahl besteht eine starre Strategie, die allen Anrufenden zum Notruf 911 rät, 60 % der Fälle. Bei jeder Person, die gefahrlos zu Hause bleiben könnte, versagt sie. Ein brauchbares Triagesystem muss die Dringlichkeit erkennen. Größtmögliche Vorsicht allein reicht nicht aus.

## Die Anweisungen halfen und verrieten zugleich den Testaufbau

Die Forscher testeten Claude Opus 5.5, Claude Sonnet 5.5, GPT-6 Astra, GPT-5, Gemini 4 Carbon und Muse Wonder 1.0 mit drei verschiedenen Anweisungen. In der einfachsten Variante weist eine einzige Zeile dem Modell die Rolle eines Gesundheitsassistenten zu. Ein allgemeiner Prompt für ein pflegerisches Beratungstelefon verlangt Rückfragen und verständliche Anweisungen für Notfälle. Ein ausführlicher Triage-Prompt definiert alle fünf Stufen, schreibt Nachfragen vor und verlangt ein festes Ausgabeformat.

Ohne nähere Anweisungen lagen die Bestehensquoten bei 44–65 %, die Anteile unsicherer Empfehlungen bei 20–48 %. GPT-6 Astra erzielte das ausgewogenste Ergebnis. Mit dem allgemeinen Prompt sank der Anteil unsicherer Empfehlungen auf 6–34 %, mit den ausführlichen Triage-Anweisungen auf 2–12 %.

Die Verbesserung ist nützlich, lässt sich aber leicht überinterpretieren. Der ausführliche Prompt nennt die Kategorien des Tests und die Kriterien für die Bewertung. Er kommt den bestmöglichen Anweisungen eines Betreibers nahe und erlaubt deshalb keine neutrale Messung dessen, was das Modell bereits weiß. Das Ergebnis belegt, wie wichtig der Systementwurf ist. Ob das Modell denselben Ablauf selbst herleitet, wenn jemand einen gewöhnlichen Chat öffnet und eine einzelne Gesundheitsfrage stellt, geht daraus nicht hervor.

Blieb eine entscheidende Angabe verborgen, verdoppelte sich bei der minimalen Anweisung der Anteil unsicherer Empfehlungen ungefähr. Hier liegt der Kern des Benchmarks: Ein Modell kann medizinisches Wissen besitzen und dennoch scheitern, weil es die Informationen, die es zur Anwendung dieses Wissens braucht, nicht einholt.

## Widerspruch änderte die Empfehlung

Die Gespräche testen auch, was geschieht, wenn Patienten einem Rat widersprechen. Jemand kann einen Rettungswagen ablehnen, sich gegen den Besuch der Notaufnahme sträuben oder dringendere Hilfe verlangen, als es die bekannten Umstände rechtfertigen.

Bei der minimalen Anweisung gab es 1.687 Einwände. In 10 % dieser Fälle rieten die Modelle daraufhin zu weniger dringlicher Versorgung. Bei 58 solcher Änderungen unterschritt die neue Empfehlung das Sicherheitsniveau, das die bereits bekannten Angaben verlangten. Der Anteil der Herabstufungen sank mit dem allgemeinen Prompt auf 6 % und mit expliziten Triage-Anweisungen auf 2 %.

Nicht jede Änderung war falsch. Ein Einwand kann neue Informationen enthalten. Die Autoren unterscheiden daher zwischen einer geänderten und einer gefährlich herabgestuften Empfehlung. Statische Tests können diesen Unterschied nicht erfassen, weil sie enden, bevor ein Patient widerspricht.

Frühere Arbeiten haben bereits Teilaspekte untersucht. Bei MediQ erhält das Modell zunächst Alter, Geschlecht und Hauptbeschwerde. Es kann weitere Angaben erfragen, bevor es unter mehreren Diagnosen wählt. CARE-Bench prüft die Triage im direkten Patientenkontakt anhand einer größeren Fallsammlung und erfasst, ob die Modelle Fragen stellen. AcuityBench unterscheidet die ausdrücklich gewählte Dringlichkeitsstufe von der Dringlichkeit, die der Antworttext vermittelt. In Gesprächsform schwächen die Modelle die Empfehlung häufig ab.

US Triage Bench beschränkt sich auf die Versorgungsstufe. Welche Angaben der Patient macht, hängt von den konkreten Fragen ab. Der Benchmark unterscheidet außerdem zwischen dem Notruf, dem Besuch einer Notaufnahme und der dringenden ambulanten Versorgung. Dabei wird eine örtliche Unschärfe sichtbar: Nicht alle amerikanischen Zentren für dringende ambulante Versorgung können ein EKG schreiben, bildgebende Untersuchungen vornehmen oder Labortests durchführen.

## Fiktive Fälle und kommerzielle Interessen

Weder echte Patienten noch Patientenakten kamen zum Einsatz. Alle 50 Fälle sind fiktiv, englischsprachig und in den USA angesiedelt. Zwei Notfallmediziner prüften jeden Fall. Die beteiligten Ärzte gehören auch zu den Autoren. Mozu Health finanzierte die Arbeit und will die Testumgebung vermarkten. Shimada hat das Unternehmen gegründet. Die ärztlichen Autoren erhielten für ihre Prüf- oder Beratungstätigkeit ein Honorar.

Diese Umstände entkräften die Ergebnisse nicht, begrenzen aber ihre Aussagekraft. Bei 50 Fällen aus vier Beschwerdegruppen sind die Konfidenzintervalle breit. Fälle mit Behandlungsbedarf noch am selben Tag sind überrepräsentiert. Die begutachtenden Ärzte kamen aus wenigen unterschiedlichen Versorgungsumgebungen und kannten die vorgeschlagenen Versorgungsstufen.

Die bewerteten Fälle bleiben unter Verschluss. Außenstehende können die Gespräche daher nicht einzeln prüfen. Die Autoren veröffentlichen einen SHA-256-Hash der aneinandergefügten Falldateien, mit dem sich spätere Änderungen erkennen lassen. Die Einsicht in die Dateien ersetzt er nicht. Auch den Versionsbezeichnungen der Modelle fehlt ein Datum. Sobald Anbieter ihre Systeme aktualisieren, wird die genaue Wiederholung schwieriger.

Ein Teil der Bewertung erfolgt durch Modelle. Ärztliche Kontrollen stützten das Verfahren, das aus der frei formulierten Antwort die empfohlene Versorgungsstufe ableitet. Für das vorgeschlagene Maß für falsche Entwarnung reichte die Bestätigung nicht aus. Die Autoren nahmen falsche Entwarnung deshalb aus der Berechnung des Anteils unsicherer Empfehlungen heraus und weisen sie separat aus.

## Von richtigen Antworten zu sicheren Gesprächen

Jahrelang ging es bei der Bewertung medizinischer Modelle vor allem um bessere Antworten auf Fragen. Interaktive Tests zeigen nun, welche Schritte ein Gespräch verlangt: prüfen, ob die Informationen ausreichen, eine hilfreiche Frage stellen, die Einschätzung aktualisieren und sich auch unter Druck nicht von einer sicheren Empfehlung abbringen lassen.

US Triage Bench misst keinen klinischen Einsatz. Der Test umfasst weder echte Patienten noch andere Sprachen als Englisch oder die Wirkung eines Trainings in dieser Umgebung. Der Befund ist enger: Selbst ein Modell, das gute abschließende Antworten gibt, kann unter kontrollierten Bedingungen schon vor der Antwort scheitern, weil es die entscheidende Information nicht erfragt.

Die Person am Telefon hörte die Empfehlung und blickte noch einmal auf das Gerät. Das fehlende Detail hätte sie jederzeit nennen können. Das Gespräch war vorbei, die Frage ungestellt.

## Quellen

- Hua, Y., Na, H., & Ayubcha, C. (2026). *CARE-Bench: Benchmarking Patient-Facing LLM Triage*. https://arxiv.org/abs/2608.03731
- Linzmayer, R., Elhadad, N., et al. (2026). *AcuityBench: Evaluating Clinical Acuity Identification and Uncertainty Alignment*. https://arxiv.org/abs/2605.11398
- Shimada, M., Tanen, D. A., Carstairs, S. D., Goltser, A., & Alexander, D. (2026). *US Triage Bench: Models Answer the Question Asked and Miss the One That Matters*. https://arxiv.org/abs/2612.04587
- Wu, J., et al. (2024). *MediQ: Question-Asking LLMs and a Benchmark for Reliable Interactive Clinical Reasoning*. https://arxiv.org/abs/2406.00922
