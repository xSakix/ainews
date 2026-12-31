+++
title = "Warum ein Coding-Agent mit 95 % Cache-Trefferquote warten musste"
slug = "warum-coding-agent-mit-95-cache-trefferquote-warten-musste"
description = "Beim Nachspielen von 128 Sitzungen lieferte der Router von vLLM das erste Token 5,58 Sekunden früher. Die Verbesserung beruhte auf der Entscheidung, wann ein zurückkehrender Agent einen ausgelasteten Server nutzen darf."
tags = ["agents", "tools", "hardware"]
date = 2026-12-30T04:10:29+01:00
draft = false
+++

Im vierzigsten Schritt einer Coding-Sitzung erhielt der Server 131.264 Token. Davon hatte er 129.408 bereits im vorherigen Schritt gesehen. Fast die gesamte Unterhaltung war schon vorhanden: die Anweisungen, die bisherige Arbeit des Agenten und die gesammelten Ergebnisse. Nur das Ende hatte sich geändert. Für die nächste Person oder den nächsten Prozess, der auf eine Antwort wartet, klingt das nach einer guten Nachricht. Es hängt davon ab, welcher Server Zeit zum Antworten hat.

Das Team von vLLM-Router ging der Verzögerung nach, indem es die Arbeit von Coding-Agenten nachspielte. Ein Coding-Agent sendet eine Reihe von Anfragen an ein Sprachmodell. Dazwischen schaut er möglicherweise in einer Datei nach oder wartet auf Tests. Wenn er zurückkehrt, schickt er die Unterhaltung meist erneut, mit dem angehängten Tool-Ergebnis. Ein Server, der die Zwischenberechnungen vom Einlesen des früheren Textes behalten hat, kann sie wiederverwenden. Der Router hat einen Grund, den zurückkehrenden Agenten wieder an genau diese Kopie des Modells zu schicken.

Betrachtet man eine einzelne Anfrage, lässt sich diese Entscheidung leicht begründen. Kehren jedoch mehrere Agenten nach Abschluss ihrer Tests auf denselben Server zurück, stellt sich die Lage anders dar. Jeder findet die benötigte Berechnung vor. Dennoch landet jeder in der Warteschlange. Ein anderer Server hat möglicherweise freie Kapazitäten, doch wenn die Arbeit dorthin geschickt wird, muss ein Teil der alten Unterhaltung erneut verarbeitet werden.

## Was zwischen den Anfragen geschieht

Das Team zählte 28.051 Pausen zwischen den Schritten in einer AgentX-Arbeitslast mit langen Kontexten. Fast vier von fünf Pausen dauerten höchstens zehn Sekunden. Etwas mehr als jede achte dauerte länger als eine Minute, doch diese langen Abstände machten fast neun Zehntel der gesamten Zeit zwischen den Schritten aus. Für jeden Agenten, der verschwindet, einen Platz freizuhalten, käme den meisten schnellen Rückkehrern entgegen. Gleichzeitig bliebe Kapazität während der längsten Wartezeiten ungenutzt.

Auch jede zurückkehrende Anfrage an die kürzeste Warteschlange zu leiten, hat seinen Preis. In einer Simulation blieben 3,1 % der Eingabe außerhalb des lokal gefundenen Präfixes, wenn eine Sitzung auf einer einzigen Replik verblieb. Wurde sie über vier Repliken rotiert, stieg dieser Anteil auf 11,2 %. Die Berechnungen befanden sich weiterhin im Cluster. Sie lagen lediglich auf einem anderen Rechner als dem, der die Anfrage als Nächstes bearbeiten sollte.

Der Router führt eine Arbeitseinheit ein, die das Ende einer einzelnen Anfrage überdauern kann. Eine Anwendung kennzeichnet zusammengehörige Anfragen als Teil eines Programms. Der Scheduler kann dieses Programm zulassen, seinen Platz während eines Tool-Aufrufs kurz freihalten, es pausieren und später erneut für eine Zulassung berücksichtigen. Die Anleitung sieht dies als optional vor. Anfragen ohne entsprechende Metadaten folgen der üblichen Routing-Regel.

Ein neues Programm kann in einer gemeinsamen Warteschlange warten, bevor es einem Rechner zugewiesen wird. So bleibt der Router frei, seine Entscheidung bei veränderter Auslastung anzupassen. Nachdem ein aktives Programm ein Tool aufgerufen hat, schätzt der Scheduler anhand seines Verlaufs, wie lange sich eine Reservierung lohnt. Standardmäßig liegt die Obergrenze bei zehn Sekunden. Bei zu wenig Verlaufsdaten kann es sofort pausiert werden. Das Freigeben des logischen Platzes weist die Engine selbst nicht an, die zwischengespeicherte Unterhaltung zu löschen. Die Engine verwaltet diese physischen Speicherblöcke getrennt.

## Was sich für den Client verbesserte

Für den Vergleich zu Beginn des Berichts teilten sich 128 gleichzeitige Sitzungen 16 GPUs des Typs Nvidia H20-3e. Sowohl das Einlesen des Prompts als auch das Erzeugen der Antwort fanden gemeinsam auf den ausliefernden Repliken statt. Mit der Router-Version 0.1.15 wartete eine Anfrage im Durchschnitt 19,58 Sekunden in der Engine-Warteschlange. Mit dem experimentellen Build schätzt das Team 14,14 Sekunden für die Gateway- und Engine-Warteschlangen zusammen. Beide mitzuzählen ist wichtig, weil ein Scheduler Wartezeiten nach vorn verlagern kann, ohne sie zu beseitigen.

Der Client lieferte einen Messwert, der nicht davon abhing, wo die Warteschlange abgegrenzt wurde. Die durchschnittliche Zeit bis zum ersten Token sank von 21,23 auf 15,65 Sekunden. Die Trefferquote im Präfix-Cache blieb in beiden Durchläufen bei rund 95 %. Ein Dashboard, das nur diesen Prozentsatz anzeigt, hätte die sichtbarste Veränderung für die Person übersehen, die darauf wartet, dass Text erscheint.

Die Wartezeit auf die vollständige Antwort zeigte einen anderen Teil des Bildes. Ihr Mittelwert sank von 70,68 auf 69,47 Sekunden. Der Ausgabedurchsatz änderte sich um 0,14 %. Diese Ergebnisse stammen aus dem eigenen Replay des Projekts auf bestimmter Hardware und experimenteller Software, einschließlich Änderungen an den Workern. Sie liefern keine allgemeine Umrechnung zwischen Cache-Treffern und eingesparten Sekunden. Für den Agenten in jenem vierzigsten Schritt beantwortete der Cache eine Frage: Wie viel Arbeit konnte der Server wiederverwenden? Das erste Token maß, wann der Server tatsächlich damit beginnen konnte, die Antwort auszuliefern.

## Quellen

- SemiAnalysis (2026). *AgentX Harness*. https://github.com/SemiAnalysisAI/agentx-harness/tree/agentx-v1.0.14
- vLLM Project (2026). *Program scheduling*. https://github.com/vllm-project/router/blob/main/docs/program_scheduling/program-scheduling.md
- vLLM-Router team (2026). *Agent-aware scheduling*. https://vllm.ai/blog/2026-12-28-vllm-router-agent-aware-scheduling
