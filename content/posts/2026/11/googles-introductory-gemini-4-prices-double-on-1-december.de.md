+++
title = "Googles Einstiegspreise für Gemini 4 verdoppeln sich am 1. Dezember"
slug = "gemini-4-einstiegspreise-verdoppeln-sich-am-1-dezember"
description = "Am 1. Dezember steigen Googles Listenpreise für Gemini 4 Carbon und Argon von 2 und 10 auf 4 und 20 Dollar je Million Token. Damit endet das dreiwöchige Einführungsangebot. In derselben Woche maßen Nutzer von Googles Programmieragenten Antigravity eine unangekündigte Vervierfachung des Kontingentverbrauchs. Beide Änderungen treffen Entwickler, die in Token kalkulieren."
tags = ["business", "tools"]
date = 2026-11-30T03:12:00+01:00
draft = false
+++

Am 26. November führte ein Entwickler, der unter dem Namen mascarenhas schreibt, auf einem Rechner mit Fedora 45 zweimal denselben Auftrag aus: einmal mit Version 1.5.16 von Googles Kommandozeilenagenten Antigravity und einmal mit Version 1.5.17. Er nutzte einen angepassten Agenten auf Gemini 4 Neon und notierte, wie viel von seinem Wochenkontingent jeder Lauf verbrauchte. In Version 1.5.16 entsprach ein Prozentpunkt des Kontingents einer API-Nutzung im Wert von etwa 6,00 Dollar. In Version 1.5.17 waren es 1,50 Dollar. Das Verhältnis betrug 4,001. Die Token-Zahlen waren ähnlich: 740 Eingabe- und 2.441 Ausgabe-Token mit der alten Version gegenüber 737 und 3.066 mit der neuen. Gestiegen war demnach der Preis je Token, nicht die Nutzung.

Er meldete das Verhalten als Regression. Tags darauf schloss ein Projektbetreuer die Meldung mit den Worten: „Das ist beabsichtigt und keine Regression.“ Gespräche mit angepassten Agenten würden „als Anfragen an angepasste Agenten abgerechnet, die das Kontingent schneller verbrauchen als der Standardagent“. Die Antwort erhielt rund 520 Daumen nach unten.

## Das Angebot endet am 30. November

Die Änderung bei Antigravity erfolgte stillschweigend. Auf der Preisseite der Gemini API steht die andere Änderung für alle sichtbar. Gemini 4 Carbon, das leistungsfähigste Schlussfolgerungsmodell des Unternehmens, ist seit dem 10. November allgemein für zahlende Entwickler verfügbar. Der Eintrag im Änderungsprotokoll bezeichnete den Preis damals als „Einführungspreis“: 2,00 Dollar je Million Eingabe-Token und 10,00 Dollar je Million Ausgabe-Token „bis einschließlich 30. November 2026“. Die Preisseite nennt inzwischen den nächsten Schritt für Carbon und Gemini 4 Argon. Ab dem 1. Dezember kostet die Eingabe 4,00 Dollar, die Ausgabe 20,00 Dollar. Der ermäßigte Preis für zwischengespeicherte Eingaben steigt von 0,10 auf 0,20 Dollar. Bei Batch und Flex steigen die Tarife von 1 und 5 auf 2 und 10 Dollar, bei Priority von 3,60 und 18 auf 7,20 und 36 Dollar. Jede Position verdoppelt sich.

Zwei andere Modelle der Familie folgen diesem Zeitplan nicht. Gemini 4 Neon ist mit 3 und 15 Dollar gelistet, Gemini 4 Hydrogen mit 1,50 und 7,50 Dollar, jeweils ohne Enddatum. Ab dem 1. Dezember kosten Carbon und Argon je Token also mehr als Neon. Zuvor war die Reihenfolge umgekehrt.

## Was ein Token kostet und was es bringt

Der Token-Preis allein sagt wenig über die Rechnung aus. Das geht auch aus Googles Dokumentation hervor. Carbon „verbraucht bei komplexen Aufgaben pro Runde mehr Reasoning-Token als Argon“, und diese Token werden als Ausgabe abgerechnet. Der Migrationsleitfaden empfiehlt Entwicklern beim Wechsel von Argon, die voreingestellte mittlere Reasoning-Stufe beizubehalten, sofern die Aufgabe keine höhere erfordert. Als Google Carbon allgemein freigab, bezeichnete das Unternehmen Argon als „ideale Wahl für den Großteil der Softwareentwicklung und Wissensarbeit“. Carbon sei für Aufgaben gebaut, „die an die Grenzen der Intelligenz eines Modells gehen“. Google gibt für die genannten Vergleichstests zudem niedrigere Kosten pro Aufgabe an als beim nächstbesten externen Modell. Die Zahlen stammen vom Unternehmen. Ob sie auf dem Einführungspreis beruhen, steht nirgends auf der Seite.

Für die Kalkulation ist das entscheidend. Ein Team, das im November eine Aufgabe von Argon auf Carbon verlagerte, zahlte denselben Preis je Token und verbrauchte mehr Token pro Runde. Ab Dezember kommt der doppelte Tarif hinzu. Weder die Preisliste noch die Dokumentation beziffern den gemeinsamen Effekt für eine bestimmte Arbeitslast. Genau diese Zahl braucht ein Team für sein Budget. Ermitteln lässt sie sich nur, indem das Team die Aufgabe auf beiden Modellen ausführt und den Verbrauch abliest.

## Der Zähler im Produkt

Die Diskussion über Antigravity zeigt die andere Seite des Problems. Viele Entwickler zahlen gar nicht pro Token. Ihr Abonnement enthält ein Wochenkontingent und ein Fünfstundenkontingent. Wie viele Token einem Prozentpunkt entsprechen, wird nicht veröffentlicht. Eine Änderung des Umrechnungssatzes lässt sich auf keiner Preisseite ablesen. Sie zeigt sich erst daran, dass die Anzeige schneller sinkt.

Genau das schildern spätere Beiträge. Ein Nutzer schrieb, das Fünfstundenkontingent sei nach 45 Minuten statt nach den üblichen vier bis fünf Stunden verbraucht gewesen. Ein anderer berichtete von zehn Minuten. Mehrere schrieben, die Änderung sei in keiner Versionsmitteilung aufgetaucht. Einer verlinkte einen offenen Brief mit der Bitte an Google, Änderungen an Kontingenten im Voraus anzukündigen. Ein Nutzer unter Windows beobachtete etwa das 1,05-Fache des üblichen Verbrauchs statt des Vierfachen. Ein Tester mit einem Enterprise-Plus-Projekt stellte in Version 1.5.20 bei angepassten und Standardagenten denselben Kontingentverbrauch je Token fest. Die Stichproben sind klein. Der Effekt kann von Tarif, Plattform und Version abhängen. Der Projektbetreuer bestätigte den höheren Verbrauch angepasster Agenten, nannte aber keinen Faktor. Der Faktor 4,00 von mascarenhas ist die Messung einer Person mit einem Privatkundentarif.

Der Betreuer empfahl, die Option `--agent` wegzulassen und die Anweisungen in AGENTS.md, GEMINI.md oder in Skills zu hinterlegen. Dieser Ausweg funktioniert nur, weil der Abrechnungssatz für den Standardagenten gleich blieb. Der Preis für die Funktion änderte sich, die Funktion selbst blieb unverändert.

## Zwei Wege zur Preisänderung

Zusammen zeigen die beiden Vorgänge, wie sich die Kosten für Entwickler in diesem Markt ändern. Die eine Änderung wird Wochen im Voraus auf einer Preisseite angekündigt, mit Datum und Produktnamen. Das ist die ehrlichere der beiden Varianten. Dennoch trifft sie ein Team, das seinen Arbeitsablauf beim niedrigen Tarif aufgebaut hat. Die andere Änderung steckt als Faktor in einem Clientprogramm. Jemand mit einer Tabelle entdeckte sie, ein Betreuer bestätigte sie nachträglich, und nach den Beiträgen im Forum fehlte sie in den Versionshinweisen.

Ungewöhnlich ist keiner der beiden Fälle. Einführungspreise sollen zur Nutzung anregen, und ein Anbieter kann sie zum angekündigten Termin auslaufen lassen. Ob eine Rechnung wegen gestiegener Nutzung wächst oder weil der Anbieter den Satz geändert hat, macht einen Unterschied. Ein Abonnent hat aber kein Messinstrument, um die Ursachen auseinanderzuhalten. Ein Nutzer fragte in der Diskussion, wie jemand ein Budget planen solle, wenn sich Token-Preise ohne Vorwarnung ändern könnten. Am 1. Dezember verdoppelt sich der erste Preis zu einem Termin, den Google vorab genannt hat. Der zweite kann sich erneut ändern, ganz ohne Termin.

## Quellen

- Google. (2026). *Gemini Developer API pricing*. https://ai.google.dev/gemini-api/docs/pricing
- Google. (2026). *Gemini API changelog*. https://ai.google.dev/gemini-api/docs/changelog
- Google. (2026). *What's new in Gemini 4 Carbon*. https://ai.google.dev/gemini-api/docs/whats-new-gemini-4-carbon
- Google. (2026). *Gemini 4 Carbon is now available*. https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/
- mascarenhas et al. (2026). *agy acp --agent custom-agent consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16*, issue 1890, google-antigravity/antigravity-cli. https://github.com/google-antigravity/antigravity-cli/issues/1890
