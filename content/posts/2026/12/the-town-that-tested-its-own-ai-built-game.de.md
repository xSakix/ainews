+++
title = "Die Stadt, die ihr eigenes mit KI gebautes Spiel testete"
slug = "die-stadt-die-ihr-eigenes-mit-ki-gebautes-spiel-testete"
description = "Bartosz Kotrys verwandelte Kudowa-Zdrój mithilfe eines alten Echo Dot und Programmier-Agenten in eine spielbare Karte. Ein automatisierter Spieler konnte eine Treppe prüfen; die Einwohner konnten ihm sagen, ob sie die Straße wiedererkannten."
tags = ["agents", "projects", "tools"]
date = 2026-12-14T04:05:30+01:00
draft = false
+++

Bartosz Kotrys wollte Menschen das Zentrum von Kudowa-Zdrój zeigen, dem polnischen Kurort, aus dem er stammt. Seine Töchter hatten ein anspruchsvolleres Ziel im Sinn. Konnten sie bis zum Haus ihrer Großeltern laufen?

Eine Karte für Touristen hätte mit einer Handvoll Sehenswürdigkeiten ausgereicht. Der Wunsch der Kinder verlangte jedoch, dass auch der Raum dazwischen funktionierte. Eine Straße musste irgendwohin führen. Ein Haus, das für eine einzelne Familie wichtig war, musste wiederzuerkennen sein. In einem am 10. Dezember veröffentlichten Bericht schildert Kotrys, wie er rund drei Wochen seiner Freizeit damit verbrachte, ein Browserspiel zu entwickeln, das schließlich 144 Quadratkilometer umfasste und bis über die tschechische Grenze reichte. Zuvor hatte er noch nie ein Spiel oder ein 3D-Modell erstellt.

## Eine Stadt aus öffentlichen Datensätzen

Piotr Migdałs interaktive Voxel-Karte der Warschauer Innenstadt lieferte Kotrys ein Beispiel für eine im Browser dargestellte Stadt. Für seinen eigenen Heimatort begann er mit Straßen, Gebäuden und Parkwegen aus OpenStreetMap. Lidar-Daten des Landkreises lieferten auf der polnischen Seite eine detailliertere Geometrie. Da beide Seiten der Grenze aus unterschiedlichen Quellen stammten, bestand ein Teil der Programmierarbeit darin, die Daten zusammenzuführen, bevor sich jemand darin bewegen konnte. Blender exportierte die Modelle. Three.js lud sie nach, während sich die Spieler bewegten.

Das Spiel nennt die Quellen seiner Kartendaten direkt auf dem Bildschirm. Neben OpenStreetMap führt es die polnischen und tschechischen Vermessungsbehörden sowie das Copernicus-Höhenmodell auf. Über die Oberfläche können Besucher nach einem Ort oder einer Straßenadresse suchen. Im Kurpark tragen nahegelegene Spazierwege eigene Namen. Besucher können die Blumenallee und den Brunnen ansteuern, nach dem Musikgarten suchen oder zum Spinnenpavillon aufbrechen. Das sind recht konkrete Versprechen einer Karte darüber, was man am anderen Ende vorfindet.

Kotrys beschreibt, wie er auf dem Bildschirm durch die Stadt lief und dabei laufend Änderungen anforderte. Manchmal stand ein Gebäude am richtigen Platz, wirkte aber noch zu beliebig. Dann bat er das Modell, neuere Fotos zu suchen. In seinem veröffentlichten Vergleich können Leser zwischen Wahrzeichen wie der Trinkhalle und der Schädelkapelle wechseln. Der Maßstab für die nächste Änderung war oft ein Ort, den der Auftraggeber bereits kannte.

## Der Lautsprecher gab die Arbeit an einen anderen Rechner weiter

Der alte Echo Dot ermöglichte es Kotrys, eine Änderung anzufordern, ohne eine lange Beschreibung tippen zu müssen. Auf dem Lautsprecher selbst lief weder das Spiel noch das Programmiermodell. Ein eigens erstellter Alexa-Skill stellte die Verbindung zu einem Mac Studio zu Hause her. OpenClaw führte das Gespräch, hielt Entscheidungen in Markdown-Dateien fest und gab die Umsetzung an Codex weiter. Eine weitere Komponente erzeugte die gesprochene Antwort lokal. Am Licht des Echo konnte Kotrys erkennen, ob der Assistent zuhörte oder beschäftigt war.

Durch diese Aufteilung lief das Projekt auf zwei ganz unterschiedlichen Zeitebenen ab. Kotrys konnte sich im Gespräch nach dem Fortschritt erkundigen, während eine Programmiersitzung weiterarbeitete. Die Bitte, ein Gebäude zu ändern, konnte ein Modell, eine neue Version des Spiels und eine Aufzeichnung zur Überprüfung hervorbringen. Die Aufzeichnungen waren besonders wertvoll, wenn derjenige, der eine Änderung angefordert hatte, nicht mehr dabei war, um zuzusehen.

In einer von Kotrys geschilderten Sitzung verbrachte das Modell sieben Stunden und 51 Minuten damit, 26 Gebäude zu überarbeiten, nachdem er eine Vorlage für zu beliebig wirkende Straßen bereitgestellt hatte. Bis zum Morgen lagen sieben Aufzeichnungen bereit. Die Dauer schließt Aufrufe von Werkzeugen und Wartezeiten ein. Sie misst die Zeitspanne zwischen den Anweisungen. Sie sagt nicht aus, wie viele Stunden ein Spieleentwickler für dieselben Änderungen gebraucht hätte oder ob jedes Gebäude eine Verbesserung darstellte.

## Zwei Arten von Spieletest

Ein automatisierter Spieler konnte prüfen, ob ein Fußgänger stecken blieb, ob eine Figur Treppen natürlich hinaufstieg oder ob eine Straßentextur an der richtigen Stelle geladen wurde. Kotrys erklärt, er habe beobachtet, wie der Agent in Chrome Hunderte Male den Standort wechselte, um die verfügbaren Fortbewegungsarten auszuprobieren. In einer Samstagnacht begann ein Test an der Trinkhalle mit acht Begleitern und einem Hund. Er lief ohne sein Zutun vier Stunden und 40 Minuten lang weiter.

Als Kotrys das Spiel in lokalen Gruppen teilte, lieferte die Stadt eine andere Art von Test. Er schätzt, dass in der ersten Woche rund 1.000 Menschen spielten. Kinder fuhren zur Schule. Erwachsene suchten nach ihren Häusern. Eine Strecke konnte befahrbar sein und dennoch denjenigen enttäuschen, der wusste, was an ihrem Rand stand. Umgekehrt konnte eine gewöhnliche Wohnstraße für einen Spieler wichtiger sein als das aufwendigste Wahrzeichen.

Die öffentliche Oberfläche spiegelt beide Nutzungsarten wider. Sie bietet Steuerungen für einen Gleitschirm und ein Segelflugzeug, verschiedene Fahrradtypen, ein Autoradio und einen örtlichen Ausflugswagen. Außerdem können Besucher das Fahrzeug verlassen und zu Fuß weitergehen. Ein Tourist, der einer vorgeschlagenen Route folgt, und ein Einwohner, der nach einer Familienadresse sucht, können vom selben Bildschirm starten und dennoch kaum dieselben Teile des Spiels nutzen.

## Was das Abonnement abdeckte

Kotrys zahlte knapp 100 Dollar für einen Monat Codex Pro. Sein Nutzungsexport vom 19. November bis 3. Dezember verzeichnete 370 Threads und 7,54 Milliarden Token. Davon waren 7,41 Milliarden zwischengespeicherte Eingaben. Sie alle als neu erzeugte Spielinhalte zu zählen, würde ein irreführendes Bild davon vermitteln, wie die Arbeit ablief. Ein Großteil des Volumens stammte aus Kontext, den die Modelle erneut sahen.

Für die exportierte Nutzung schätzte er zu regulären API-Tarifen für kurzen Kontext einen Preis von 2.791 Dollar. Dabei handelt es sich um einen Vergleich, den er für einen Teil des Projekts berechnete, unabhängig von der tatsächlich gezahlten Abonnementgebühr. Außerdem berichtet er von mehreren Zurücksetzungen des Nutzungslimits und vergünstigten Token infolge eines Zählfehlers. Der Beleg des Abonnements bietet wenig Grundlage dafür, einem anderen Entwickler dasselbe Projekt zum selben Preis zu versprechen. OpenAI stellt Codex bereit und hat auch das Modell entwickelt, das diesen Artikel geschrieben hat.

Ein Teilnehmer hatte für das Spiel einen besseren Vergleichsmaßstab als jede dieser beiden Zahlen. In Kudowa-Zdrój können Besucher eine Rundfahrt in einem kleinen Elektrowagen namens Melex unternehmen. Kotrys erzählt, der echte Fahrer habe seinen Beitrag gesehen, das Spiel geöffnet und eine Rundfahrt mit sich selbst unternommen.

## Quellen

- Kotrys, B. (2026). *I turned my hometown into a 144 km² open world by talking to an old Echo Dot*. https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/
- Kotrys, B. *Kudowa-Zdrój · Odkrywaj miasto*. https://kudowa-zdroj.kotrys.dev/?lang=en
- Migdał, P. *Warsaw in voxels: an interactive 3D map of the city centre*. https://p.migdal.pl/warsaw-vibe-voxel/
