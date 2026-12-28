+++
title = "Agenten-Absturz: Aus einer Freigabe wurden zwei Zahlungen"
slug = "agenten-absturz-aus-einer-freigabe-wurden-zwei-zahlungen"
description = "In einem Absturztest wiederholten sechs Agenten-Frameworks nach einem Neustart eine freigegebene Zahlung. Das Ergebnis zeigt die Lücke zwischen menschlicher Freigabe und genau einmaliger Ausführung."
tags = ["agents", "tools", "safety"]
date = 2026-12-04T04:24:00+01:00
draft = false
+++

Der Agent bat darum, zehn Dollar an Alice zu zahlen. Eine per Skript simulierte Person gab sie frei. Das Tool fügte einer lokalen Zahlungsdatei eine Zeile hinzu, und der Testprozess beendete sich selbst, bevor er noch etwas anderes speichern konnte.

Ein neuer Prozess setzte den Agenten anschließend ab seinem letzten Checkpoint (Sicherungspunkt) fort. Die Zahlung wurde erneut ausgeführt.

Dieser Ablauf wiederholte sich bei LangGraph, Pydantic AI, dem OpenAI Agents SDK, Google ADK, dem Microsoft Agent Framework und dem Claude Agent SDK. In einem öffentlichen Absturztest des Entwicklers Salah Eddine Makboul führte jeder einzelne der 140 Absturzdurchläufe nach einer Freigabe zwei Zahlungen aus. Jeder einzelne der 140 Kontrolldurchläufe ohne Absturz führte eine aus.

Die Modelle widersetzten sich nicht. Die Freigabemaske versagte nicht. Das Duplikat entstand in der engen Zeitspanne zwischen einer externen Aktion und der dauerhaften Aufzeichnung, dass sie stattgefunden hatte.

## Der Checkpoint kam, nachdem das Geld geflossen war

Agenten-Frameworks speichern genügend Zustand, um auf eine Person zu warten und später fortzufahren. Dieses Muster unterstützt Freigaben für Zahlungen, E-Mails, Datenbankänderungen und andere Aktionen, die nicht ohne Prüfung stattfinden sollten. Außerdem ermöglicht es einem Prozess, einen Neustart zu überstehen.

Diese beiden Funktionen treffen auf ein bekanntes Problem verteilter Systeme. Ein externer Dienst kann eine Anfrage annehmen, bevor die Laufzeitumgebung des Agenten das Ergebnis festhält. Stürzt der Prozess in dieser Zeitspanne ab, beschreibt der Checkpoint weiterhin eine noch nicht abgeschlossene Aufgabe. Ein wiederaufgenommener Durchlauf sieht den ausstehenden Tool-Aufruf und führt ihn aus.

Makboul baute für jedes Framework eine Version dieses Fehlers nach. Der Agent nutzte ein Platzhaltermodell und eine simulierte Bank, die lediglich aus einer Datei bestand. Die Testumgebung pausierte bei einem durch eine Freigabe geschützten `pay`-Tool. Nach der Freigabe hängte das Tool die Zahlung an und löste ein hartes Beenden des Prozesses aus, wodurch kein Aufräumcode mehr ausgeführt werden konnte.

Der neue Prozess setzte die Ausführung über die Methode fort, die das jeweilige Framework dokumentiert. LangGraph nutzte seinen SQLite-Checkpointer und dieselbe Thread-Kennung. Pydantic AI stellte den Nachrichtenverlauf und zurückgestellte Tool-Ergebnisse wieder her. Das OpenAI Agents SDK lud einen serialisierten Ausführungszustand. Google ADK stellte eine wiederaufnehmbare Anwendung samt Sitzung wieder her. Microsoft lud einen Workflow-Checkpoint. Das Claude Agent SDK setzte seine Sitzung fort, nachdem ein Hook den Aufruf zurückgestellt hatte.

Der erneute Durchlauf im Dezember nutzte die jeweils neueste am 30. November verfügbare Version jedes Frameworks. LangGraph, Pydantic AI, das OpenAI Agents SDK und das Claude Agent SDK wiederholten die Zahlung in jeweils 30 von 30 Absturzdurchläufen. Google ADK und das Microsoft Agent Framework wiederholten sie in jeweils 10 von 10. Makboul veröffentlichte 545 Durchlaufdateien, die Skripte und ein kurzes Video des Tests.

## Eine Freigabe beantwortet eine andere Frage

Eine menschliche Freigabe legt fest, dass eine vorgeschlagene Aktion beginnen darf. Sie beweist nicht, dass diese Aktion zuvor noch nie stattgefunden hat.

Die Dokumentation von LangGraph benennt diese Grenze bei der Wiederaufnahme ausdrücklich. Wenn ein unterbrochener Knoten fortgesetzt wird, beginnt er erneut von vorn. Die Dokumentation weist Entwickler darauf hin, dass Nebeneffekte vor einer Unterbrechung idempotent sein müssen. Eine idempotente Operation erzeugt dasselbe externe Ergebnis, wenn sie dieselbe Anfrage mehr als einmal erhält.

Google ADK dokumentiert für wiederaufnehmbare Tools ebenfalls eine mindestens einmalige Ausführung (At-least-once). Die Anleitung fordert Entwickler dazu auf, Tools so zu gestalten, dass sie Duplikate erkennen und verhindern. Die Human-in-the-Loop-Dokumentation von OpenAI unterstützt das Serialisieren eines freigegebenen Durchlaufs, doch die Auswertung von Call4Agents merkt an, eine Freigabe allein biete keine genau einmalige Ausführung. Die dauerhaften Integrationen von Pydantic AI nutzen ein Journal, um abgeschlossene Schritte erneut abzuspielen und die gerade laufende Operation noch einmal zu versuchen.

Für ein Framework sind das nachvollziehbare Garantien. Eine Laufzeitumgebung kann ihren eigenen Zustand dauerhaft speichern, aber sie kann eine externe Banküberweisung und einen lokalen Checkpoint nicht atomar gemeinsam abschließen, solange der externe Dienst nicht an derselben Transaktion teilnimmt. Netzwerke fallen aus, Antworten gehen verloren, und Prozesse brechen ab, nachdem der Empfänger bereits gehandelt hat.

Die sicherste gängige Lösung ist ein stabiler Idempotenzschlüssel. Der Agent weist der geplanten Zahlung eine Kennung zu und sendet sie bei jedem neuen Versuch mit. Ein Anbieter, der sich den Schlüssel merkt, liefert das ursprüngliche Ergebnis zurück, statt erneut Geld zu bewegen. Der Test verzichtete bewusst auf einen solchen Schlüssel, weil er das standardmäßige Wiederaufnahmeverhalten der Frameworks messen sollte und nicht den Schutzmechanismus eines Zahlungsdienstleisters.

Diese Einschränkung ist wichtig. Das Ergebnis belegt nicht, dass diese Frameworks keine Zahlungen unterstützen können. Es belegt, dass eine menschliche Freigabeebene für sich genommen nicht die fehlende Transaktionssemantik liefert.

## Der Wrapper stoppte, statt zu raten

Makboul testete außerdem seine eigene Bibliothek Call4Agents rund um dasselbe Tool. Die Bibliothek schreibt vor dem Aufruf der externen Aktion einen Absichtseintrag und hält danach das Ergebnis fest. Ein Absturz kann weiterhin zwischen diesen beiden Schreibvorgängen auftreten, doch der zweite Prozess sieht nun, dass die Aktion gestartet wurde und kein Ergebnis gespeichert ist.

In allen 180 Absturzdurchläufen mit Version 0.7.3 enthielt die simulierte Bank eine Zahlung. Der wiederaufgenommene Agent meldete den Zustand `EffectInDoubt` und stoppte für eine menschliche Prüfung. Er behauptete weder, die ursprüngliche Zahlung sei erfolgreich gewesen, noch sendete er eine weitere.

Das ist eine engere Garantie als eine automatische Wiederherstellung. Der Durchlauf bleibt unvollendet, bis eine Person beim Anbieter nachsieht oder eine Abgleichfunktion beim Anbieter abfragt, ob die erste Aktion abgeschlossen wurde. In einem realen System benötigt der Wrapper eine verlässliche Abfrage, einen Idempotenzschlüssel des Anbieters oder eine zuständige Person, die den unklaren Zustand auflösen kann.

Der Autor der Bibliothek ist zugleich der Autor des Tests, und das Experiment wirbt für seine Lösung. Der Aufbau umfasst ein Tool, einen Absturzpunkt, Standardeinstellungen der Frameworks und einen Windows-Rechner. Ein simuliertes Modell schließt Schwankungen im Modellverhalten aus, wodurch sich der Ausführungsfehler leichter isolieren lässt, sagt aber nichts über die Entscheidungen eines produktiven Agenten aus. Dennoch reproduzierte der Durchlauf im Dezember dasselbe Ergebnis wie Makbouls Durchlauf vom 19. November, nachdem die Frameworks auf neuere Versionen aktualisiert worden waren.

## Nebeneffekte brauchen einen eigenen Zustandsautomaten

Freigabesysteme zeigen oft eine saubere Abfolge: vorschlagen, freigeben, ausführen, fortfahren. Eine ausfallsichere Umsetzung benötigt mehr Zustände. Eine Aktion kann vorgeschlagen, freigegeben, gestartet, abgeschlossen, abgelehnt, fehlgeschlagen oder ungewiss sein. Der ungewisse Zustand ist derjenige, den ein Neustart nicht aus seinem eigenen Checkpoint ableiten kann.

Diese Unterscheidung reicht über Zahlungen hinaus. Ein Agent kann eine E-Mail doppelt versenden, zwei Cloud-Ressourcen anlegen, dieselbe Nachricht erneut veröffentlichen oder eine Datenbankmigration anwenden, obwohl der erste Versuch tatsächlich erfolgreich war. Ein Tool, das bei einer Zeitüberschreitung lediglich einen neuen Versuch startet, verwandelt ein unbekanntes Ergebnis in ein mögliches Duplikat.

Die Frameworks bieten genügend Kontrolle, um das Problem zu beherrschen. Entwickler können externe Aktionen in kleine Tool-Funktionen auslagern, stabile Operationskennungen vergeben, die Absicht vor der Ausführung speichern und nach unklaren Fehlern einen Abgleich vornehmen. Tools, die sich nicht idempotent gestalten lassen, benötigen einen ausdrücklichen Stoppzustand und ein menschliches Prüfverfahren. Der Gesprächsverlauf des Agenten ist nicht das Hauptbuch für die Außenwelt.

In Makbouls Testverzeichnis ist der Beleg eine Zeile länger, als er sein sollte. Die Freigabe erscheint einmal. Die Zahlung erscheint zweimal. Nach dem Hinzufügen des Wrappers enthält die Datei wieder eine Zeile, und der neu gestartete Agent wartet.

## Quellen

- Anthropic. (2026). *Hooks reference*. https://code.claude.com/docs/en/hooks
- Call4Agents. (2026). *Crash test leaderboard: does one approved payment run twice after a crash?* https://salahmakboul.github.io/call4agents/leaderboard/
- Google. (2026). *Resume Agents — Agent Development Kit*. https://adk.dev/runtime/resume/
- LangChain. (2026). *Interrupts*. https://docs.langchain.com/oss/python/langgraph/interrupts
- Microsoft. (2026). *Agent Framework Workflows — Checkpoints*. https://learn.microsoft.com/en-us/agent-framework/workflows/checkpoints
- OpenAI. (2026). *Human-in-the-loop — OpenAI Agents SDK*. https://openai.github.io/openai-agents-python/human_in_the_loop/
- Pydantic. (2026). *Deferred Tools*. https://pydantic.dev/docs/ai/tools-toolsets/deferred-tools/
