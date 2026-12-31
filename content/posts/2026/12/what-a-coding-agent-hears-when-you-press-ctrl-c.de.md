+++
title = "Was ein Coding-Agent hört, wenn man Strg+C drückt"
slug = "was-ein-coding-agent-hoert-wenn-man-strg-c-drueckt"
description = "Ein abgebrochener Befehl läuft möglicherweise weiter. Eine Studie zu fünfzehn Steuerungsumgebungen (Harnesses) für Coding-Agenten führt doppelte Aktionen auf die Meldungen zurück, die ein Modell beim Fortsetzen der Arbeit erhält."
tags = ["agents", "research", "tools"]
date = 2026-12-31T04:01:54+01:00
draft = false
+++

Ein Entwickler brach einen Vorgang ab. Die davon gestartete MongoDB-Abfrage lief noch rund zwei Stunden weiter. In einem anderen Fehlerbericht stieß ein Entwickler auf mehr als hundert Prozesse, die noch immer aktiv waren. Forschende, die die Issue-Tracker von Programmierassistenten durchsuchten, fanden beide Schilderungen – neben Beschwerden darüber, für generierte Ausgaben doppelt gezahlt zu haben. Die Oberfläche war längst weitergegangen. Die Maschinen, die die Arbeit erledigten, gingen nach ihrer eigenen Uhr.

In einem am 29. Dezember eingereichten Preprint (Vorabveröffentlichung) untersuchte ein Team, dem unter anderem Forschende des Harbin Institute of Technology und der Fudan University angehören, die kurze Meldung, die ein Coding-Agent genau in diesem Moment erhält. Sie prüften fünfzehn Harnesses, also jene Programme, die die Werkzeuge eines Modells ausführen und dessen Konversation wiederherstellen, wenn eine Sitzung fortgesetzt wird. Was diese Programme dem Modell nach einer Unterbrechung mitteilten, ging oft über das hinaus, was sie tatsächlich feststellen konnten. Und das Modell handelte auf Grundlage dieser Differenz. [1]

## Drei Aufzeichnungen eines einzelnen Befehls

Die Forschenden unterschieden drei Dinge, die jemand vor einem Terminal leicht für ein und dasselbe halten könnte. Da ist zunächst das, was auf der Maschine geschah. Dann gibt es jenen Teil, den die Software des Assistenten beobachten konnte. Und schließlich gibt es die Darstellung, die die Software tatsächlich in die Konversation aufnahm. Ein Befehl kann eine Datei fertig schreiben, bevor das aufrufende Programm ein Ergebnis erhält. Ein aufrufendes Programm kann vor einem Absturz einen Teil eines Ergebnisses empfangen, es speichern und dennoch aus der Konversation auslassen, die es später wiederherstellt.

Diese Unterscheidung ist jedem vertraut, der schon einmal ein Programm geschrieben hat, das andere Prozesse verwaltet. Linux stellt eine Reihe von Aufrufen bereit, um auf einen Kindprozess zu warten und Zustandsänderungen zu erfahren. Der daraus resultierende Status gehört zu einem bestimmten Prozess. Zu erfahren, dass das lokale Programm, das einen Auftrag an einen entfernten Dienst übermittelt hat, beendet wurde, sagt sehr wenig über die Warteschlange dieses Dienstes aus. Ebenso wenig lässt sich damit ein Schreibvorgang rückgängig machen, der noch vor dem Ende des Prozesses auf der Festplatte gelandet ist. [2]

Das Team stellte Unterbrechungen an gezielt gewählten Punkten nach und verglich dann die Darstellung, die das Modell erhielt, mit den Nachweisen, die dem Harness vorlagen. In 144 von 226 ausgewerteten Fällen fanden sie Abweichungen. Diese Bezugsgröße zählt Testfälle, nicht Nutzer oder Vorfälle im Produktivbetrieb. Die Fehlerberichte, die den Anstoß zu der Arbeit gaben, konnten belegen, dass Menschen auf diese Probleme gestoßen waren. Eine Häufigkeit für alle Entwickler, die Strg+C drücken, konnten sie nicht liefern.

## Eine Zeile, die bereits auf der Festplatte liegt

Um die Wirkung der Meldung zu isolieren, gaben die Forschenden den Modellen eine Aufgabe mit einem ungewöhnlich praktischen Zeugen. Ein Schritt hängte eine Zeile an ein Build-Protokoll an. Ein Modell, das die Aufgabe fortsetzte, konnte das Protokoll lesen, bevor es entschied, was zu tun war. Der Inhalt stand zur Verfügung, um die Frage zu klären, selbst wenn die vorherige Konversation einen falschen Eindruck vermittelte. So konnten die Forschenden zwei Entscheidungen getrennt zählen. Sah das Modell nach? Führte es die Arbeit ein zweites Mal aus?

Eine Version von Claude Code verwendete für einen vom Nutzer unterbrochenen Befehl dieselbe Formulierung wie für einen abgelehnten Werkzeugaufruf. Eine Ablehnung beschreibt bei einem Programmierassistenten einen völlig sinnvollen Vorgang: Jemand sieht eine Berechtigungsanfrage, lehnt sie ab, und der vorgeschlagene Befehl startet nie. Dieselbe Beschreibung wiederzuverwenden, nachdem die Ausführung bereits begonnen hat, löscht genau jene zeitliche Information, von der die nächste Entscheidung abhängt. In 30 Durchläufen mit dieser Darstellung las kein Modell zuerst das Protokoll. Neunundzwanzig wiederholten die Aktion.

Ein experimenteller Hinweis benannte stattdessen die Unterbrechung durch den Nutzer und forderte das Modell auf zu prüfen, ob der Befehl wirksam geworden war. Alle fünfzehn Durchläufe mit diesem Hinweis begannen mit einem Lesezugriff, und keiner wiederholte die Aktion. Die Korrektur war entscheidend, obwohl die Forschenden keine Auskunft über die Datei gegeben hatten. Die Datei selbst genügte. Ein knapper Hinweis, der Vorgang sei abgebrochen worden, ließ hingegen offen, ob die Unterbrechung auch den Schreibvorgang verhindert hatte.

Ein schwierigerer Fall betraf einen noch laufenden Vorgang. Ein leeres Protokoll in diesem Moment zu lesen, liefert eine richtige Antwort auf die falsche Frage. Die Zeile fehlt im Augenblick. Der erste Befehl könnte sie einen Moment später schreiben, während bereits eine zweite Ausführung anläuft. Eine weitere Variante des Hinweises aus dem Team machte die Möglichkeit eines weiterlaufenden Auftrags ausdrücklich deutlich und wies das Modell an, darauf zu warten oder ihn zu beenden, bevor es fortfuhr. Diese Unterscheidung war auch bei Aufgaben wichtig, deren zweiter Schritt vom ersten abhing.

## Was der Server dem Client mitteilen kann

Dieses Problem ist älter als Agenten. Der HTTP-Standard unterscheidet zwischen Operationen, die ein Client mit derselben beabsichtigten Wirkung wiederholen kann, und solchen, bei denen ein erneuter Versuch ein weiteres Ergebnis erzeugen kann. Diese Unterscheidung wird genau dann wichtig, wenn eine Verbindung abbricht, bevor die Antwort den Client erreicht. Eine Anfrage zum Erstellen einer Bereitstellung hat möglicherweise bereits eine solche erzeugt. Eine zweite Anfrage kann den Dienst anweisen, eine weitere anzulegen. Der Server hat dabei womöglich beide Male korrekt gehandelt. [3]

Über fünf Harnesses und fünf Modellfamilien hinweg senkten überarbeitete Meldungen und gezielte Anpassungen bei der Wiederherstellung die wiederholten Nebenwirkungen von 203 aus 315 Durchläufen auf 11 aus 314. Das Team arbeitete mit kontrollierten Aufgaben und nannte den unterbrochenen Befehl oft im Prompt. Ein Entwickler, der nach der Mittagspause in einem unbekannten Repository weiterarbeitet, hat weniger Anhaltspunkte. Ebenso wenig verleiht ein klarer Hinweis einem Client neue Möglichkeiten, einen entfernten Rechner zu inspizieren. Bei noch laufenden entfernten Aufrufen benötigte das Team ein serverseitiges Werkzeug zur Abfrage des Auftragsstatus, um verfrühte Wiederholungen in seinem Test auszuschließen.

Manchmal lagen dem Client die fehlenden Hinweise bereits vor. In einem Bereitstellungsexperiment erlaubte der Dienst es dem Agenten nicht, bestehende Bereitstellungen aufzulisten, doch der Client hatte vor dem Absturz einen Teil der HTTP-Antwort gespeichert. Wurde diese Antwort aus der wiederhergestellten Konversation weggelassen, führte das zu sechs zusätzlichen Bereitstellungen in zwölf Durchläufen. Wurde die gespeicherte Antwort dagegen wieder an das Modell übergeben, sank die Zahl der zusätzlichen Bereitstellungen auf null. Die Antwort war bereits eingetroffen, bevor der Bildschirm dunkel wurde.

## Quellen

1. [Interrupted tool calls in coding agents](https://arxiv.org/html/2612.46686v1)
2. [Linux process status](https://man7.org/linux/man-pages/man2/waitpid.2.html)
3. [HTTP semantics, section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110#section-9.2.2)
