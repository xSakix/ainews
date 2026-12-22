+++
title = "Der Agent konnte Fehler beheben, die er selbst übersah"
slug = "der-agent-konnte-fehler-beheben-die-er-selbst-uebersah"
description = "Selbstverbessernde Agenten schrieben Programme, die gut abschnitten, nach einer Änderung der Umgebung aber viele Fehler übersahen. Rief ein externes Überwachungssystem dieselben Agenten zurück, konnten sie das Problem meist beheben."
tags = ["agents", "research"]
date = 2026-11-29T04:23:00+01:00
draft = false
+++

Um Mitternacht hatte der Dienst genug Rechner. Am Morgen folgte die Nachfrage einem Muster, das seine Steuerung noch nie gesehen hatte. Das Programm schaltete weiterhin nach den Regeln des Vortags Kapazität zu und wieder ab. Die Leistung sank, doch die Kontrollen blieben stumm.

*Die Szenen am Anfang und am Ende dieses Artikels sind Illustrationen; die Personen darin sind erfunden.*

Teng Cao, Yu Deng und Kristian Kersting bauten solche Brüche in fünf kontrollierte Umgebungen ein. Ihr neuer Preprint stellt eine eng umrissene Frage zu selbstverbessernden Agenten: Erkennt ein Programm, das ein Agent geschrieben und verbessert hat, wenn sich die Welt verändert und es seine Aufgabe nicht mehr erfüllt?

Oft gelang das nicht. In vier von fünf Bereichen übersahen die Prüfungen, die die Agenten auf Anweisung geschrieben hatten, mindestens die Hälfte der Fehlschläge. Bemerkenswert war, was danach geschah. Riefen die Forscher dieselben Agenten zurück, ohne die Veränderung zu nennen, konnten diese die Programme meist reparieren.

Das System konnte sich also erholen. Ihm fehlte ein zuverlässiges Signal dafür, wann das nötig war.

## Die Verbesserung endete bei der Punktzahl

Die Arbeit knüpft an Forschung an, die Sprachmodelle ausführbare Entscheidungsregeln schreiben lässt. Anstatt das Modell bei jeder Handlung zu befragen, schreibt der Agent ein Programm, dessen Regeln eigenständig ablaufen. Die Logik bleibt einsehbar, die Ausführung wird günstiger, und in einer späteren Sitzung kann der Agent die Fehlschläge untersuchen und den Code überarbeiten.

Cao und Deng waren an der Entwicklung eines solchen Frameworks namens Kintsugi beteiligt. Es speichert das Wissen über Entscheidungen in Form typisierter Prädikate, Operatoren, Wiederherstellungsregeln und Überwachungsfunktionen. Eine deterministische Prüfung lässt eine Änderung nur zu, wenn der Code läuft, die Tests besteht und die gemessene Leistung verbessert, ohne geschütztes Verhalten zu beeinträchtigen. Der Agent verbessert das Programm. Das Modell selbst bleibt unverändert.

Andere Systeme verfolgen Selbstverbesserung ohne vorgegebenen Endpunkt. Die Darwin Gödel Machine archiviert Programmieragenten, lässt Modelle deren Code ändern und behält die leistungsfähigeren Versionen. Unter menschlicher Aufsicht in einer abgeschirmten Umgebung sei die Leistung auf SWE-bench von 20,0 auf 50,0 % gestiegen, auf Polyglot von 14,2 auf 30,7 %, berichteten die Autoren.

Beide Ansätze brauchen eine Instanz, die entscheidet, welche Änderung Bestand hat. In der neuen Studie wählte sie Programme nach ihrer Leistung bei der Aufgabe aus. Ob die Laufzeitprüfungen künftige Fehler erkennen konnten, floss nicht in die Bewertung ein. Zwei Programme konnten deshalb ähnlich gut abschneiden, obwohl die Prüfungen des einen nach der Bereitstellung lautlos versagen würden.

## Fünf Welten änderten sich nach der Entwicklung

Die Forscher testeten die Arcade-Spiele Seaquest und Kangaroo, die Überlebenssimulation Craftax, eine simulierte Aufgabe zur automatischen Skalierung eines Dienstes und AppWorld, wo Programmierschnittstellen eine steuerbare Welt bilden. Zunächst verbesserten die Agenten ihre Programme in der ursprünglichen Umgebung. Dann froren die Forscher jedes Programm ein und änderten eine Regelmäßigkeit, auf die es sich möglicherweise stützte.

Eine Änderung konnte die Wirkung einer Handlung beeinflussen, eine Beobachtung verzögern, die Arbeitslast verändern oder einer API-Antwort eine andere Bedeutung geben. Die meisten Eingriffe entstanden in isolierten Sitzungen ohne Einblick in das Programm oder seine Prüfungen. Das Team behielt nur Änderungen bei, unter denen die Aufgabe weiterhin lösbar war.

Jedes eingefrorene Programm durchlief nach der Änderung zehn Episoden. Ein Lauf galt als gescheitert, wenn weniger als die Hälfte der ursprünglichen Punktzahl übrig blieb. Zum selben Fehlschlag stellten die Forscher dann zwei getrennte Fragen. Schlugen die Prüfungen des Programms Alarm? Konnte der ursprüngliche Agent das Programm reparieren, wenn er zurückgerufen wurde, ohne zu erfahren, was sich geändert hatte?

Diese Trennung ist wichtig. Ein Vergleichstest für Reparaturen setzt normalerweise voraus, dass jemand das Problem schon bemerkt hat. Ein autonomes System muss vorher entscheiden, ob die Indizien einen weiteren kostspieligen Modellaufruf rechtfertigen.

Die von Codex geschriebenen Prüfungen übersahen 52 % der Fehlschläge in Seaquest, 55 % in Kangaroo, 64 % bei der automatischen Skalierung und 89 % im ersten AppWorld-Versuch. Die Ausnahme war Craftax: Die Prüfungen erkannten alle acht Fehlschläge, allerdings bei kleiner Stichprobe.

## Auch unbemerkte Fehler ließen sich beheben

Die Forscher erzwangen bei jedem Fehlschlag einen Aufruf, auch ohne vorherigen Alarm. Codex behob 69 von 77 unbemerkten Fehlern in Seaquest, alle 37 bei der Skalierung und alle 55 in AppWorld. Reparierte Seaquest-Programme erreichten in der veränderten Umgebung wieder 81 % ihrer ursprünglichen Leistung. Vor der Reparatur waren es 5 %.

Die Ausführungsprotokolle enthielten genug Hinweise, um einen Großteil der Probleme zu erkennen. Ein allgemeiner Monitor, entwickelt anhand der Protokolle normaler Abläufe, übersah in Seaquest 5 % der Fehlschläge, in Kangaroo 18 % und bei der automatischen Skalierung keinen einzigen. Der Preis dieser Empfindlichkeit waren viele Fehlalarme: In 52 bis 69 % der geänderten Fälle schlug er an, obwohl die Aufgabe weiterhin gelang.

AppWorld zeigte eine weitere Grenze. Ein Programm konnte nicht direkt beobachten, ob sein fertiger Bericht korrekt war. Der allgemeine Monitor übersah 61 % der Fehlschläge. In Craftax schlug er an Tagen ohne Änderungen so oft Alarm, dass er dort unbrauchbar war.

Die Prüfungen der Agenten waren enger gefasst. Sie untersuchten oft die Bedingungen, die in ihren Regeln ausdrücklich vorkamen, und ignorierten statistische Zusammenhänge in den Ausführungsprotokollen. Ergänzten die Forscher Prüfungen für protokollierte Zusammenhänge, verschwanden die meisten Erkennungslücken. Schon 32 zufällig ausgewählte Beziehungen schlossen einen Großteil der Lücke, gezielt ausgewählte wirkten allerdings besser.

## Ein Satz änderte, was Codex schrieb

Das Team änderte nun die Anweisung. Es teilte Codex mit, dass nur eine fehlgeschlagene Prüfung dazu führen würde, dass der Agent zur Reparatur seines Programms zurückgerufen werde.

Mit diesem Ziel geschriebene neue Seaquest-Programme übersahen 6 % der Fehlschläge, gegenüber 69 % bei neuen Programmen unter der Standardanweisung. In AppWorld sank die Quote in der zentralen Punktschätzung von 95 % auf null. Wegen der begrenzten Zahl von Programmen und Eingriffen blieben die Konfidenzintervalle breit.

Offene Modelle reagierten weniger gut. Drei getestete Modelle übersahen mit der ergänzten Anweisung noch immer 84 bis 100 % der Fehlschläge. Die Autoren sehen in dem Prompt keine allgemeingültige Lösung. Er wirkte beim stärksten getesteten Agenten und zeigte, dass die Aufgabenbeschreibung eine wesentliche Anforderung nur implizit enthielt.

Simulierte Einsätze machten den Unterschied greifbar. Über zehn simulierte Tage gewann ein System mit rechtzeitigem Reparaturaufruf einen großen Teil der verlorenen Aufgabenleistung zurück. Bei schwachen Prüfungen brachte selbst ein perfekter Ersatz für den Reparaturagenten wenig. Auch der beste Mechaniker hilft nicht, wenn die Warnleuchte dunkel bleibt.

## Was der Vergleichstest offenlässt

Die Studie umfasst fünf künstliche Bereiche mit kontrollierten Umgebungsänderungen. Die Agenten schrieben Programme nach bestimmten Formvorgaben. Die Forscher wussten, welche Zusammenhänge die Protokolle enthielten. Im praktischen Einsatz überlagern sich Fehler, Aufzeichnungen sind unvollständig, und manche Veränderungen hat niemand vorhergesehen.

Die Studie wertet es als Fehlschlag, wenn weniger als die Hälfte der ursprünglichen Punktzahl verbleibt. Schwellenwerte von 0,3 und 0,7 hätten wenig geändert, berichten die Autoren. Doch jeder Schwellenwert macht aus einer kontinuierlichen Verschlechterung eine Ja-Nein-Entscheidung. Auch der Betrieb von Monitoren erfordert eine Abwägung: Wer jede Veränderung erkennt, kann bei harmlosen Schwankungen Modellaufrufe verschwenden.

Das Ergebnis schließt keineswegs aus, dass Agenten sich selbst überwachen können. Es zeigt, dass gute Punktzahlen und erfolgreiche Reparaturen das noch nicht belegen. Ein System kann lernen, wie es handeln soll, während seine Prüfungen an falschen Annahmen festhalten und schweigen, sobald diese nicht mehr gelten.

Auf der Konsole des Dienstes veränderte sich die Last erneut. Diesmal verglich ein externer Monitor das aktuelle Verhältnis von Nachfrage und Kapazität mit dem protokollierten Normalzustand. Er eröffnete eine Reparatursitzung. Der Agent prüfte dieselben Spuren, die schon den ganzen Morgen vorlagen, korrigierte die Steuerung und stellte die ursprüngliche Punktzahl wieder her. Die Warnung kam von außerhalb des Programms.

## Quellen

- Cao, T., Deng, Y., & Kersting, K. (2026). *Blind to What They Can Fix: A Detection Gap in Self-Improving Agents*. https://arxiv.org/abs/2611.29807
- Cao, T., Deng, Y., Shindo, H., et al. (2026). *Kintsugi: Learning Policies by Repairing Executable Knowledge Bases*. https://arxiv.org/abs/2605.09487
- Zhang, J., Hu, S., Lu, C., Lange, R., & Clune, J. (2026). *Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents*. https://arxiv.org/abs/2505.22954
