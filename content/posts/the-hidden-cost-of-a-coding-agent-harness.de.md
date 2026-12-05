+++
title = "Die unsichtbaren Kosten jedes Programmieragenten"
slug = "die-unsichtbaren-kosten-jedes-programmieragenten"
description = "Neue Vergleichstests zeigen, dass dieselben Modelle in unterschiedlichen Programmierumgebungen oft gleich viele Aufgaben lösen, während die API-Rechnung bis auf das Fünffache steigt."
tags = ["agents", "research", "tools"]
date = 2026-12-05T03:59:39+01:00
draft = false
+++

Zwei Jahre lang stritten Softwareentwickler darüber, welches der führenden Sprachmodelle den saubersten Code schreibt. Nun stellt sich heraus, dass die unsichtbare Software um das Modell entscheidet, was die Arbeit kostet und wie verlässlich sie ist. Neue empirische Vergleichstests vom Dezember 2026 zeigen, dass identische Modelle in unterschiedlichen Laufzeitumgebungen oft dieselben Erfolgsquoten erzielen, obwohl die API-Rechnung auf das Fünffache steigt.

Es ist sechs Uhr morgens. Auf meinem Schreibtisch kühlt der Kaffee ab, während im Terminal der Cursor blinkt und wieder einmal Code umgebaut wird. Vor ein paar Monaten setzte ich einen handelsüblichen Programmieragenten auf ein kleines Verzeichnis mit Python-Skripten an und ging Frühstück machen. Als ich zwanzig Minuten später zurückkam, war der Patch ordentlich, die Tests waren grün, und das Sitzungsprotokoll war ein kleines Denkmal der Verschwendung. Noch bevor das Modell eine einzige Zeile meines Codes gelesen hatte, hatte seine Laufzeitumgebung Zehntausende Token für ungenutzte Werkzeugdefinitionen übertragen, zwei Unteragenten zur Gegenprüfung eines Dateipfads gestartet und denselben Stacktrace aus dem Terminal ein Dutzend Mal übermittelt. Das Modell hatte die Denkarbeit geleistet. Die Rechnung schrieb unbemerkt die Maschinerie drumherum.

## Die Architektur, die niemand getestet hatte

Als der Boom der generativen KI begann, behandelte die Branche große Sprachmodelle wie eigenständig denkende Köpfe. Dieses Bild bekommt Risse. Ein Modell allein schreibt Text. Es kann keine Shell öffnen, keine Datei bearbeiten und nicht feststellen, ob eine Testsuite tatsächlich gelaufen ist. Was aus Texterzeugung Softwareentwicklung macht, steckt in der Laufzeitumgebung des Agenten. Sie steuert die Abfolge der Aktionen, stellt Werkzeuge bereit, verdichtet den Gesprächsverlauf, begrenzt die Zahl der Schritte und prüft, was die Maschine tatsächlich getan hat.

In einer Anfang Dezember 2026 veröffentlichten systematischen Studie untersuchten Melissa Pan, Shuo Yang, Negar Arabzadeh, Wei-Lin Chiang, Ion Stoica und Matei Zaharia, was diese Schicht leistet. Sie verglichen drei produktiv eingesetzte Umgebungen: Claude Code von Anthropic, Codex CLI von OpenAI und den bewusst schlicht gehaltenen Open-Source-Agenten Pi. Hinzu kam eine erweiterte Testreihe mit Cursor CLI. Insgesamt untersuchten sie acht Modelle auf vier Benchmarks: SWE-bench Lite, Terminal-Bench 2, Terminal-Bench 4 und TB-Science.

Der zentrale Befund stellt viele Werbeversprechen proprietärer Programmierwerkzeuge infrage. Löst ein bestimmtes Modell Standardaufgaben, verändert die Wahl der Umgebung seine Erfolgsquote selten in statistisch nachweisbarem Maß. Bei den Kosten dagegen sind die Unterschiede erheblich. Auf SWE-bench Lite kostete ein Durchlauf mit GPT-5.6 Luna unter Claude Code das 5,1-Fache eines Durchlaufs unter Pi. Der Vorsprung von nur 2,2 Prozentpunkten ließ sich nicht vom statistischen Rauschen unterscheiden. Mit Claude Fable 5 kostete Claude Code auf demselben Benchmark doppelt so viel wie Pi, bei einem Unterschied von 1,1 Prozentpunkten. Auf Terminal-Bench 2 gab Codex mit Claude Opus 4.8 das 1,8-Fache von Pi aus und erzielte exakt dieselbe Erfolgsquote. Über vergleichbare Durchläufe hinweg lag der Kostenfaktor für die Wahl der Umgebung im Median bei etwa 1,33.

## Wo die Token unbemerkt verschwinden

Die Verschwendung beginnt beim ersten API-Aufruf. Auf SWE-bench Lite enthielt die erste Anfrage von Claude Code mit Opus 5.5 bereits 25.336 Token und deklarierte 19 Werkzeuge. Eine frühere Version mit Opus 4.8 begann mit 32.176 Token und 23 Werkzeugen. Pi startete mit 2.553 Token. Auf Terminal-Bench 2 stellte Claude Code 16 Werkzeugdefinitionen zurück, darunter die Schemata für zeitgesteuerte Aufträge, Webzugriffe und Git-Arbeitsbäume. Selbst dann umfasste die erste Anfrage noch 18.400 bis 23.000 Token.

Dauert eine Fehlerkorrektur zwei Minuten, fällt der Aufwand anders ins Gewicht als bei einer halbstündigen Aufgabe auf Terminal-Bench 4 oder einer zweistündigen wissenschaftlichen Aufgabe. Mit wachsendem Gesprächsverlauf werden ungekürzte Terminalausgaben immer wieder an das Modell geschickt. Die Forscher senkten die Obergrenze für Werkzeugausgaben in Codex von den voreingestellten 10.000 auf 2.000 Token. Von jedem Befehlsergebnis blieben nur Anfang und Ende erhalten. Die Kosten pro Lauf sanken mit GPT-5.6 Luna um 26 % und mit GPT-5.6 Sol um 14 %, ohne statistisch nachweisbare Einbußen bei der Genauigkeit.

Die Koordination mehrerer Agenten schlägt ähnlich zu Buche. In kontrollierten Versuchen, bei denen einzelne Komponenten ein- und ausgeschaltet wurden, verdreifachten Unteragenten in Codex auf Terminal-Bench 2 die Kosten, ohne die Erfolgsquote zu erhöhen. Entwickler in Fachforen hatten das bereits vermutet, bevor die Studie Zahlen lieferte. Wer von ausufernden Frameworks zu schlankeren Terminalwerkzeugen wie Pi, OpenCode oder ZCode wechselte, beschrieb Multi-Agenten-Systeme als laute Token-Verbraucher. Sobald ein im Hintergrund arbeitender Unteragent eine eigenwillige Änderung vornimmt, wird die Fehlersuche beinahe unmöglich.

## Wann sich die Laufzeitumgebung bezahlt macht

Minimalismus hat allerdings seinen Preis. Dieselben Benchmarks zeigen, wo abgespeckte Umgebungen an ihre Grenzen stoßen. Auf Terminal-Bench 4 dauern die Durchläufe im Median 30 Minuten, die längsten mehr als acht Stunden. Dort kostete Codex mit Claude Opus 4.8 das 2,1-Fache von Pi, lag aber 17,5 Prozentpunkte vorn. Auf TB-Science mit Opus 5.5 übertraf Claude Code Pi bei gleichen Kosten um zehn Prozentpunkte.

Wenn lang laufende Aufgaben scheitern, liegt es selten an einem spektakulären Denkfehler. Meist hakt es an alltäglichen technischen Details. Shell-Befehle bleiben hängen. Bilder werden nicht verkleinert und sprengen die API-Grenze von 30 MB pro Anfrage, bevor die Kontextverdichtung einsetzt. Oder eine Umgebung bricht bei einer vorübergehenden sicherheitsbedingten Ablehnung sofort ab, während ein Konkurrenzprodukt sie wie einen unterbrochenen Datenstrom behandelt und den Versuch wiederholt. Bei 19 erfolgreichen Durchläufen der HarnessTax-Evaluierung ging es nur deshalb weiter, weil Codex eine abgelehnte Anfrage wiederholte oder weil die Ablehnung einen isolierten Unteragenten traf und nicht den Hauptthread.

Selbst die Lösungen der Benchmarks können durch die Laufzeitumgebung durchsickern. Bei der Sicherheitsaufgabe fix-code-vulnerability auf Terminal-Bench 2 war die Schwachstelle als nicht eingecheckte Änderung im Arbeitsbaum angelegt. Die ursprüngliche sichere Datei stand also weiterhin in der Git-Historie. Gewöhnliche Git-Befehle brachten die Lösung in 43 von 81 Durchläufen zum Vorschein. In sechs Durchläufen mit Opus 5.5 wurde die korrigierte Datei schlicht mit git checkout wiederhergestellt. Ein Modell unabhängig von seiner Umgebung zu messen ist schwieriger, als Ranglisten erkennen lassen.

## Vom Feilen an Prompts zur Entwicklung der Umgebung

Die Laufzeitumgebung bestimmt, worauf ein Agent zugreifen und was er überprüfen kann. Entsprechend verlagert sich das Interesse der Entwickler von überlieferten Prompt-Rezepten zum Code. Im März 2026 stellten die Stanford-Forscher Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab und Chelsea Finn Meta-Harness vor. Das System optimiert das gesamte Programmiergerüst: System-Prompts, Werkzeugdefinitionen, Abschlussprüfungen und Regeln für den Kontext. Dazu untersucht ein Agent unbearbeitete Ausführungsspuren, Zeitüberschreitungen und Fehlerprotokolle früherer Durchläufe. Ausgehend von leistungsfähigen offenen Referenzsystemen wie Terminus 2 und Terminus-KIRA brachte die automatisierte Suche Claude Opus 4.6 auf Terminal-Bench 2 auf eine Erfolgsquote von 76,4 % und Claude Haiku 4.5 auf 37,6 %.

In den Code-Repositories des Entwickleralltags ähnelt dieses Handwerk eher der klassischen Systementwicklung als der KI-Forschung. Entwickler binden über Brücken wie pi-lsp das Language Server Protocol an. So erhalten die Agenten deterministische Compilerdiagnosen, statt blind Verzeichnisse zu durchsuchen. Sicherheitsbewusste Teams schreiben Unit-Tests für ihre Schutzmechanismen. Ein offenes Konfigurationspaket namens codex-claude-code-config spielt 63 Testfälle gegen zwölf echte Hook-Skripte durch. Es prüft, ob das Löschen eines temporären Verzeichnisses erlaubt, das Löschen des gesamten Root-Dateisystems aber gesperrt ist. Ein anderes Projekt, flow-next, entdeckte beim Testen ein tatsächliches Konfigurationsleck: Seine Umgebung las unbemerkt eine globale Einstellungsdatei des Hostrechners.

Entwicklerberater Tejas Kumar zog Ende 2026 die deutlichste Grenze zwischen dem, was Teams selbst bauen, und dem, was sie einkaufen können. Jede gängige Laufzeitumgebung beruht auf drei Komponenten: Werkzeugen, einer Kontextverwaltung mit Zwischenspeicherung und Verdichtung sowie Schutzmechanismen gegen ausufernde Ausgaben. Cloud-Plattformen wie Claude Managed Agents von Anthropic und Think von Cloudflare verkaufen die zentrale Ausführungsschleife, den Prompt-Cache, die Kontextverdichtung und wiederaufnehmbare Sitzungen inzwischen als Standardfunktionen. Diese Mechanismen sind überall gleich. Was kein Anbieter einer Organisation abnehmen kann, sind die fachspezifischen Werkzeugverzeichnisse, Freigaben, Prüfpunkte zwischen Projektphasen und Kostenobergrenzen, die sicheres Arbeiten auf den eigenen Servern ausmachen.

## Wann es Zeit ist, die Schere wegzulegen

Jede neue technische Disziplin birgt eine unscheinbare Gefahr. In einem Entwicklerforum lobten Teilnehmer kürzlich die regelmäßige Pflege und den Rückschnitt ihrer Agentenumgebung. Ein Programmierer formulierte die deutlichste Warnung der ganzen Debatte: Die Falle besteht darin, mehr Stunden mit dem Verfeinern von Regeln zu verbringen, als die Automatisierung jemals einspart.

Mein Kaffee ist inzwischen kalt, auf dem Terminal vor mir ist es deutlich ruhiger als vor ein paar Monaten. Meine lokale Umgebung besteht nur noch aus wenigen Shell- und Dateiwerkzeugen, einer strikten Ausgabegrenze und einem Testprogramm, das den Agenten erst bei Exit-Code null Erfolg melden lässt. Keine Kaskaden von Unteragenten, keine ausufernden Grundgesetze in Markdown, kein unsichtbares Vorwort von 20.000 Token vor der ersten gelesenen Codezeile. Das Modell schreibt weiterhin die Patches und macht gelegentlich Fehler. Doch erstmals kann ich den ganzen Ablauf von Anfang bis Ende lesen und nachvollziehen, wohin jeder Cent geflossen ist. Bei Software ist es wie im Journalismus: Das Schwierigste ist zu wissen, was man streichen muss, damit das Wesentliche für sich stehen kann.

## Quellen

Pan, M. Z., Yang, S., Arabzadeh, N., Chiang, W.-L., Stoica, I., and Zaharia, M. (2026). HarnessTax: How Much Does the Harness Matter for Coding Agents? [https://arxiv.org/abs/2612.05657](https://arxiv.org/abs/2612.05657)

Lee, Y., Nair, R., Zhang, Q., Lee, K., Khattab, O., and Finn, C. (2026). Meta-Harness: End-to-End Optimization of Model Harnesses. [https://arxiv.org/abs/2603.28052](https://arxiv.org/abs/2603.28052)

Kumar, T. (2026). What Is an Agent Harness? Harness Engineering Explained. [https://tej.as/blog/what-is-an-agent-harness](https://tej.as/blog/what-is-an-agent-harness)

Kumar, T. (2026). How to Build a Coding Agent Harness. [https://tej.as/blog/how-to-build-a-coding-agent-harness](https://tej.as/blog/how-to-build-a-coding-agent-harness)

Marmelab Engineering Team (2026). The State of AI Harness Engineering 2026. [https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html)

AnastasiyaW (2026). codex-claude-code-config: Hook Evaluation Cases and Runner. [https://github.com/AnastasiyaW/codex-claude-code-config/blob/main/evals/hooks/cases.json](https://github.com/AnastasiyaW/codex-claude-code-config/blob/main/evals/hooks/cases.json)

Mickel, G. (2026). flow-next: Harness Configuration and Isolation Tests. [https://github.com/gmickel/flow-next](https://github.com/gmickel/flow-next)

Niklaus, J. (2026). harness-optimization: Terminal-Bench 2 Proposer Wrapper Reference. [https://github.com/JoelNiklaus/harness-optimization/blob/main/reference_examples/terminal_bench_2/claude_wrapper.py](https://github.com/JoelNiklaus/harness-optimization/blob/main/reference_examples/terminal_bench_2/claude_wrapper.py)

Anthropic (2026). Claude Managed Agents Overview. [https://platform.claude.com/docs/en/managed-agents/overview](https://platform.claude.com/docs/en/managed-agents/overview)

Cloudflare Developers (2026). Think Agent Harness Documentation. [https://developers.cloudflare.com/agents/harnesses/think/](https://developers.cloudflare.com/agents/harnesses/think/)

OpenRouter (2026). Coding CLI Agent Usage Rankings. [https://openrouter.ai/apps/category/coding/cli-agent](https://openrouter.ai/apps/category/coding/cli-agent)
