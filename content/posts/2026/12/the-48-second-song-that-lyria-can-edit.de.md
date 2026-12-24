+++
title = "Der 48-Sekunden-Song, den Lyria bearbeiten kann"
slug = "der-48-sekunden-song-den-lyria-bearbeiten-kann"
description = "Googles Lyria 4 gibt einem Musiker die Möglichkeit, einen Teil einer Aufnahme nach dem Anhören zu ändern. Der Plan des Modells für einen kurzen Song zeigt, wie es erkennt, was erhalten bleiben soll."
tags = ["models", "tools"]
date = 2026-12-16T04:28:09+01:00
draft = false
+++

Der Plan für *Cool Right Down* sieht 92 Schläge pro Minute vor. In den 48 Sekunden, die Google für das Stück vorgesehen hat, finden eine Strophe, ein Pre-Chorus und ein Refrain Platz. Jeder Abschnitt hat seinen Platz auf der Zeitachse, einen Gesangstext und eine Reihe musikalischer Hinweise. Google veröffentlichte den Plan zusammen mit der Einführung von Lyria 4 am 15. Dezember. Ein Musiker kann das Arrangement lesen, bevor er eine einzige Note hört.

Diese Reihenfolge ist vor allem beim zweiten Durchgang entscheidend. Ein Zuhörer mag vielleicht die Melodie, wünscht sich aber ein anderes Instrument im Hintergrund. Würde man den gesamten Song erneut beschreiben, müsste das Modell raten, welche Teile seiner ersten Darbietung erhaltenswert waren. Gibt man der Anweisung einen Platz in einem bestehenden Arrangement, wird eine gezieltere Anfrage möglich.

## Zwei Wege, eine Änderung anzugeben

Google beschreibt zwei Arten der Bearbeitung. Die eine wählt einen Zeitabschnitt aus. Ein Musiker kann die Passage mit einer unbefriedigenden Textstelle auswählen und dort neue Worte anfordern. Die andere wählt eine Instrumentalspur aus, üblicherweise als Stem bezeichnet. Diese kann sich über mehrere Abschnitte erstrecken. Der Musiker kann eine andere Begleitung anfordern, während die Gesangslinie erhalten bleibt, und das Ergebnis anschließend aus Flow Music in eine digitale Audio-Workstation exportieren.

Google erklärt, bei einer bestehenden Aufnahme erkenne Lyria zunächst Abschnitte, Instrumente, Übergänge, Text und Tempo. Bei einer neuen Komposition legt das Modell diese Details fest, bevor es den Klang erzeugt. Die Modellkarte beschreibt das zugrunde liegende Audiosystem als ein Diffusionsmodell, das auf komprimierten Darstellungen von Klang im Zeitverlauf arbeitet. Der Plan gibt dem Musiker eine Möglichkeit, sich auf die Strophe oder das Schlagzeug zu beziehen, ohne diese Darstellungen beschreiben zu müssen.

## Was der Zuhörer hörte

Im März konnte Lyria 3 Pro bereits ein bis zu drei Minuten langes Stück erzeugen. Lyria 4 nimmt Anfragen für etwa 45 Sekunden bis fünf Minuten entgegen, wobei die Standardlänge bei bis zu drei Minuten liegt. Die höhere Obergrenze ist für ein vollständiges Arrangement wichtig. Bei dem 48-Sekunden-Beispiel besteht die folgenreichere Neuerung jedoch darin, zu einigen wenigen Sekunden innerhalb des Stücks zurückkehren zu können.

Google verglich das neue Modell in Hörtests mit Lyria 3.5. Die Bewerter des Unternehmens bevorzugten die neue Ausgabe insgesamt und bewerteten sie höher für ihre Klarheit und dafür, wie gut die einzelnen Teile zusammenhielten. Zudem hörten sie weniger Aussprachefehler. Diese Urteile betreffen die entstandene Musik. Sie sagen einem Produzenten nicht, wie oft eine angeforderte Bearbeitung eine bestimmte Darbietung exakt bewahrt.

## Wohin die Aufnahme geht

Zum Start bestimmt die Wahl der Schnittstelle, was der Musiker zuliefern kann. Flow Music bietet Bearbeitungen nach Abschnitten und Stems. Entwickler können über die Gemini-API Instrumentalaufnahmen einreichen, während das Hochladen von Gesang dort erst später folgen soll. Berechtigte Ultra-Abonnenten können in der Gemini-App Musik erzeugen, in der ersten Vorschauversion fehlt die Bearbeitungsfunktion jedoch. Die Modellkarte beschreibt zudem regionale Einschränkungen für das Hochladen menschlicher Stimmen.

Google erklärt, das Unternehmen bette sowohl in erzeugte als auch in bearbeitete Audiodateien ein SynthID-Wasserzeichen ein. Ein Sänger, der die Melodie behält und lediglich eine andere Begleitung anfordert, kann am Ende also ein markiertes Stück erhalten. Die Markierung weist auf die Beteiligung von Googles System hin. Den letzten Refrain von *Cool Right Down* anzuhören, ist eine andere Übung. Um zu sehen, welche musikalischen Entscheidungen der Aufnahme vorausgingen, kann der Zuhörer zu jenem kleinen Diagramm zurückkehren, den Refrain auf der Zeitachse suchen und die dafür notierten Hinweise lesen.

## Quellen

- Google (2026). *Lyria 3 Pro: Create longer tracks in more Google products*. https://blog.google/innovation-and-ai/technology/ai/lyria-3-pro/
- Google DeepMind (2026). *Lyria 4 model card*. https://deepmind.google/models/model-cards/lyria-4/
- The Lyria Team (2026). *Lyria 4: Evolving music generation into co-production*. https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/
