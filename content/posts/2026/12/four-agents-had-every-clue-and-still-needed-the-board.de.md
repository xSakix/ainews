+++
title = "Vier Agenten kannten alle Hinweise und profitierten doch vom Austausch"
slug = "vier-agenten-kannten-alle-hinweise-und-profitierten-dennoch"
description = "Vier Kopien desselben Modells beantworteten mit einer gemeinsamen Tafel 29 von 60 Fragen richtig, bei unabhängiger Abstimmung waren es 18. Als die Forscher die Tafel verdeckten, zeigte sich, was es den Agenten brachte, die Auswahl ihrer Teamkollegen zu sehen."
tags = ["agents", "research"]
date = 2026-12-12T04:10:43+01:00
draft = false
+++

Vier Agenten sollten einen Ort für eine Evakuierung auswählen. Jeder hatte dazu Informationen abzuwägen. Ein Agent gab einen Hinweis zu den Landeplätzen weiter. Sie waren geräumt worden. In diesem Durchgang wählten alle vier die richtige Antwort. Das Beispiel leuchtet ein. Wer entscheiden muss, wo gelandet wird, möchte von der Person hören, die über die Landeplätze Bescheid weiß.

Weiter unten im Bericht von Ben Burtenshaw und Kashif Rasul vom 11. Dezember findet sich ein Ergebnis, das schwerer zu erklären ist. In einem gesonderten Experiment gaben die Forscher allen vier Agenten von Anfang an sämtliche Hinweise. Kein Agent konnte den anderen noch etwas mitteilen, was diese nicht schon gesehen hatten. Doch als die Agenten Hinweise an eine gemeinsame Tafel schreiben durften, stieg die Zahl der richtigen Antworten ihres Teams von 18 auf 29 von insgesamt 60.

## Was auf die Tafel kommt

Die Forscher nutzten eine auf vier Bit quantisierte Version von Qwen3-4B, klein genug für einen Laptop. Jeder Agent war ein eigener Gesprächsverlauf mit demselben Modell. Es gab weder unterschiedlich ausgebildete Spezialisten noch einen Prüfer mit exklusivem Zugang zur Lösung. Auch kamen während der Bearbeitung keine neuen Dokumente hinzu. Das Versuchsprogramm verwahrte die Lösungen und mischte die Antwortmöglichkeiten für alle Teams, die dieselbe Frage bearbeiteten, auf dieselbe Weise.

HiddenBench greift ein Problem auf, das aus vielen Besprechungen vertraut ist. Die Fakten, die alle kennen, können eine falsche Lösung plausibel erscheinen lassen. Was nur wenige wissen, kann in eine andere Richtung weisen. In einer Versuchsvariante erhielt jeder Agent das gemeinsame Material und die Hinweise, die seinem Platz in der Runde zugeordnet waren. In der anderen hatten alle von Anfang an alles. Mit der zweiten Anordnung lässt sich untersuchen, was eine Nachricht über die Vermittlung fehlender Informationen hinaus bewirkt.

Jedes Teammitglied durfte bis zu vier Token erzeugen, um einen Hinweis auszuwählen oder zu passen. Das Programm übertrug den ursprünglichen Wortlaut auf die Tafel. Es entfernte doppelte Einträge und wies Verweise auf Hinweise zurück, die der Absender selbst nicht sehen konnte. Ein Agent konnte also die Aufmerksamkeit auf einen bestimmten Sachverhalt lenken. Er konnte weder den Text ausschmücken noch eine lange Begründung anhängen oder auf der Tafel mit Nachdruck eine Antwort verkünden.

Das restliche Kontingent stand für die eigenen Überlegungen und die abschließende Abstimmung zur Verfügung. Dieses Detail ist wichtig, weil vier Kopien eines Modells leicht viermal so viele Ressourcen verbrauchen wie ein einzelner Durchlauf. Bei den sechzig für den Test zurückgehaltenen Fragen durfte jede Versuchsanordnung pro Frage insgesamt entweder 64 oder 128 Token erzeugen. In den Viererteams teilten sich die Agenten dieses Budget. Der Einzelagent hatte das gesamte Kontingent für sich.

## Das Team, das senden, aber nicht lesen konnte

Den aussagekräftigsten Vergleich ermöglichte eine zweite Variante der Tafel. Das Programm übernahm exakt dieselbe Auswahl an Hinweisen zur Weitergabe. Die Kosten der Auswahl zog es den Agenten vom Budget ab. Jeder Agent behielt den eigenen vorgesehenen Beitrag. Dann verdeckte das Programm die fertig bestückte Tafel, bevor es die endgültigen Antworten abfragte. Für die Besprechung hatten die Agenten schon bezahlt. Was ihnen entging, war der Blick darauf, was die anderen unterstrichen hatten.

Wenn alle Hinweise von Beginn an vorlagen, sank die Zahl der richtigen Antworten durch diese Änderung von 29 auf 17. Vier unabhängig abstimmende Agenten kamen auf 18. Beim größeren Kontingent schaffte ein einzelner Agent mit allen Hinweisen und allen Token 24. Mit sichtbarer Tafel waren es bei beiden Kontingenten 29. Der Nutzen lässt sich in diesem Versuch also recht genau benennen. Einen Kollegen auf eine Information hinzuweisen, damit er sie noch einmal liest, konnte das Abstimmungsergebnis verändern.

Die unabhängigen Versuche lassen sich auch anders zählen. Ein Prüfer mit Zugang zu den Lösungen kann der Gruppe bereits dann einen Punkt geben, wenn ein einziges Mitglied richtigliegt, unabhängig von der Mehrheit. Mit dieser großzügigen Regel kam die Gruppe der unabhängig arbeitenden Agenten bei identischer Informationslage auf 21 Punkte. Das Team mit der Tafel löste immer noch acht Fragen mehr. Ein Verfahren, das lediglich die richtige Antwort aus den vier vorliegenden Versuchen auswählt, hätte keine 29 Punkte erreichen können.

Auch im anschaulicheren Fall, in dem die Hinweise auf die einzelnen Plätze verteilt waren, fiel das Ergebnis weniger eindeutig aus, als die Evakuierungsgeschichte vermuten lässt. Beim größeren Budget löste das Team mit der Tafel fünfzehn Fragen, an denen die Abstimmungsgruppe gescheitert war. Dafür verfehlte es fünf Antworten, die die andere Gruppe gewusst hatte. Unter dem Strich blieben zehn richtige Antworten mehr. Wer ein Prüfverfahren entwirft, sollte auch die fünf verlorenen Punkte dokumentieren. Eine Nachricht kann die Aufmerksamkeit ebenso gut auf den falschen Hinweis lenken.

## Was ein Entwicklungsteam messen könnte

Die Autoren veröffentlichten die Skripte und die aufgezeichneten Ergebnisse einschließlich der ausgewählten Hinweise und der abschließenden Stimmen. Auf ihrem M3 Max mit 64 GB Arbeitsspeicher dauerte der gesamte Versuch nach dem Herunterladen des Modells rund vierzig Minuten. Für den Einstieg lässt sich eine Frage zweimal untersuchen, einmal mit identischen und einmal mit aufgeteilten Hinweisen. Dabei kann man die gewöhnliche Abstimmung mit den Antworten nach der Zustellung der Nachrichten vergleichen. Aus den Aufzeichnungen geht genau hervor, was die Agenten lesen durften, als ihre Antworten voneinander abwichen.

Die Kontrollversuche berücksichtigen die Kosten der Texterzeugung. Wie teuer die Wartezeit ist, bleibt offen. Unabhängige Agenten können parallel arbeiten. In einem Team mit Tafel müssen erst alle ihre Nachrichten ausgewählt haben, bevor jemand sie lesen kann. Ein Dienst mit fester Antwortfrist müsste auch diese Pause und die Zeit für die Auswahl des endgültigen Ergebnisses einrechnen. Mit gleichen Token-Budgets lässt sich eine enger gefasste Frage unter besser reproduzierbaren Bedingungen beantworten.

Das Experiment beschränkte sich auf ein Modell, einen Satz Multiple-Choice-Aufgaben und eine Tafel, die nur Verweise auf bereits in der Aufgabe enthaltene Fakten zuließ. Ein Softwareteam, das seine Agenten Vorschläge, Testausgaben und frei formulierte Einwände austauschen lässt, würde eine andere Maßnahme erproben. Hier waren fünf Fragen für die Entwicklung reserviert. Die übrigen sechzig reichten für eine präzisere Erkenntnis als die, dass Teamarbeit insgesamt besser abschnitt. Bei manchen Aufgaben fehlte lediglich ein zweiter Blick auf Informationen, die von Anfang an vorlagen.

## Quellen

- Burtenshaw, B. (2026). *Training swarms: scripts and recorded results*. https://huggingface.co/buckets/burtenshaw/training-swarms
- Burtenshaw, B., & Rasul, K. (2026). *When does it help to let a swarm talk?* https://huggingface.co/blog/training-swarms-part-2
- *HiddenBench: Assessing Collective Reasoning in Multi-Agent LLMs via Hidden Profile Tasks* (2025). https://arxiv.org/abs/2505.11556
