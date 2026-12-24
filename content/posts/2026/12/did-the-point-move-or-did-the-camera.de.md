+++
title = "Hat sich der Punkt bewegt oder die Kamera?"
slug = "hat-sich-der-punkt-bewegt-oder-die-kamera"
description = "Forscher von Meta und Oxford haben CoWTracker2 veröffentlicht, das Punkte in Videos verfolgt und einschätzt, ob sie sich in der physischen Szene bewegt haben. Sein aufschlussreichster Test nutzt die Punkte, die es weglässt."
tags = ["models", "research"]
date = 2026-12-24T04:10:35+01:00
draft = false
+++

Das mit CoWTracker2 ausgelieferte Beispiel öffnet einen Clip namens dog.mp4. Ein Entwickler kann Punkte auf dem Tier und in dessen Umgebung markieren und anschließend ihre Spuren durch das Video zeichnen lassen. Das Projekt bietet eine zweite Möglichkeit, dieselben Spuren darzustellen. Ein Punkt wechselt seine Farbe je nachdem, ob sich sein Ort in der Welt nach Einschätzung des Modells seit jenem Einzelbild verändert hat, in dem der Nutzer ihn ausgewählt hat. Zwei Markierungen, die gemeinsam über den Bildschirm wandern, müssen dabei nicht dieselbe Farbe erhalten.

Der Unterschied ist jedem vertraut, der schon einmal ein bewegtes Motiv gefilmt hat. Schwenkt man die Kamera, um einem Tier zu folgen, gleitet der Hintergrund durch das Bild. Hält man das Tier in der Bildmitte, verschiebt sich eine Markierung auf seinem Körper auf dem Bildschirm kaum, während das Tier tatsächlich Strecke zurücklegt. Um eine Spur zu zeichnen, genügt es, die Veränderung der Pixelkoordinaten zu messen. Offen bleibt dabei die Frage, die für Kameraleute oder ein Rekonstruktionsprogramm eigentlich zählt: Welcher Teil der Ansicht ist an Ort und Stelle geblieben?

## Beim gewünschten Punkt ansetzen

Im Februar veröffentlichten Zihang Lai und Kollegen CoWTracker, ein System zur Schätzung dichter Bewegungsspuren, das Bildmerkmale über Einzelbilder hinweg verzerrt (Warping). Dichtes Tracking eignet sich gut, wenn ein Programm ein ganzes Feld von Entsprechungen über das Bild benötigt. Wer hingegen eine bestimmte Ecke, ein Gelenk oder eine Markierung untersucht, hat eine weitaus kürzere Wunschliste. Möglicherweise fällt diese Markierung auch erst mitten im Clip auf. Ein Raster, das auf dem ersten Einzelbild gewählt wurde, enthält nicht unbedingt die gemeinte Stelle.

Für die Veröffentlichung vom Dezember ermöglichen es Lai, Tom Monnier und Andrea Vedaldi den Nutzern, sowohl das Einzelbild als auch die horizontalen und vertikalen Koordinaten anzugeben. Der Tracker kann von dort aus rückwärts bis zum Anfang und vorwärts bis zum Ende arbeiten. Seine Positionen können zwischen einzelnen Pixeln liegen. Das beschreibt die Genauigkeit, mit der das Ergebnis dargestellt wird. Ob diese Position tatsächlich mit dem Merkmal übereinstimmt, das ein Mensch im Sinn hatte, ist eine empirische Frage, und die Autoren prüfen sie anhand annotierter Spuren.

Einen einzelnen Punkt zu verfolgen, schafft ein eigenes Problem. Ein kleiner Bildausschnitt auf der einen Seite eines Objekts kann einem Ausschnitt auf der anderen Seite ähneln. Der Tracker erfasst Merkmale dort, wo er den Punkt gerade vermutet, und vergleicht sie mit den Merkmalen an der ursprünglichen Stelle. Über mehrere Durchläufe korrigiert er seine Schätzung. Ist die Schätzung einmal zu einem anderen, ähnlichen Bildausschnitt abgewandert, liefern die Hinweise aus diesem Ausschnitt allein womöglich kaum Anlass, wieder zurückzukehren.

Die Autoren geben dem Tracker Nachbarn an die Seite. Neben den angeforderten Punkten verfolgt er ein Raster aus Stützpunkten, die lokalen Kontext liefern. Deren sich verändernde Anordnung gibt dem Modell Anhaltspunkte, die einer einzelnen Markierung fehlen würden. Wer ein Ziel auswählt, erhält dennoch eine Spur für genau den angefragten Punkt. Man muss kein ganzes Feld von Bewegungsbahnen durchsuchen, um den nächstgelegenen Ersatz zu finden. Im Beispiel mit dem Hund sorgt eine optionale Maske dafür, dass das Abtastraster auf dem Tier feiner und im Hintergrund gröber ist.

## Vier Dinge, die ein Punkt verraten kann

Die Position ist nur eine Ausgabe. Die Software schätzt außerdem Sichtbarkeit, Konfidenz und physische Bewegung relativ zum Referenzbild. Sichtbarkeit ist wichtig, wenn sich ein Objekt im Vordergrund vor eine Markierung schiebt. Für diesen Zeitpunkt lässt sich zwar weiterhin eine Koordinate ausgeben, die Anzeige muss sie jedoch nicht als Beobachtung einzeichnen. Bewegung erhält eine eigene Wahrscheinlichkeit. Im veröffentlichten Prädiktor setzt ein Wert von mindestens 0,5 das Bewegungs-Flag. Der zugrunde liegende Wert steht Anwendungen zur Verfügung, die wissen müssen, wie knapp eine Entscheidung ausfiel.

Die öffentliche Tabelle der Vergleichstests (Benchmarks) beantwortet mehrere verschiedene Fragen. In vier zweidimensionalen Tracking-Tests erreicht CoWTracker2 im Schnitt 73,3 beim Maß Average Jaccard, gegenüber 71,3 bei CoWTracker. Diese Zahlen betreffen das Auffinden und Verfolgen von Punkten in Bildern. Wer nach der Wahrscheinlichkeit sucht, dass ein Bewegungs-Flag zutrifft, kann 73,3 nicht als diese Wahrscheinlichkeit nehmen. Ebenso wenig liefert ein Flag die Tiefe eines Punktes. Es sagt etwas über eine Zustandsänderung aus, ohne dem Nutzer zu verraten, wie viele Zentimeter der Punkt entfernt ist.

Um dreidimensionales Tracking zu testen, speisten die Forscher Tiefeninformationen aus einem separaten Rekonstruktionsmodell ein. Auf den ersten 48 Einzelbildern ihrer TAPVid-3D-Evaluierung veränderte der Austausch einer Tiefenquelle gegen eine andere den durchschnittlichen APD3D-Wert von 37,7 auf 40,6, während der Tracker unverändert blieb. Ein Labor, das dieses Ergebnis reproduzieren will, muss beide Komponenten angeben. Führt man allein den veröffentlichten, 3,9 GB großen Tracking-Checkpoint aus, liefert er Pixelpositionen und Bewegungsinformationen. Dessen Modellkarte schätzt den Bedarf auf rund 20 GB GPU-Speicher für die Verarbeitung von hundert Einzelbildern.

Ein weiteres Experiment dreht die Frage um. Kann ein Programm anhand der Bildspuren schätzen, wo sich die Kamera befand? Ein unbewegter Punkt liefert eine Randbedingung: Seine sich verändernde Position auf dem Bildschirm muss zu den Kamerapositionen passen, die das Programm vorschlägt. Ein Punkt auf einem sich bewegenden Tier kann diese Randbedingung verletzen, selbst wenn seine Bildkoordinaten vollkommen genau sind. Im Kameraposen-Experiment der Autoren ignoriert der Solver Punkte, die als bewegt markiert sind. Über fünf dynamische Datensätze hinweg erreichte das resultierende System im Schnitt 86,8 auf dem berichteten Drei-Grad-AUC-Maß. In diesem Experiment bestand eine der nützlichsten Leistungen des Trackers bei einem gut verfolgten Punkt darin, dem nächsten Programm mitzuteilen, ihn zu verwerfen.

## Quellen

- Lai, Z., Insafutdinov, E., Sucar, E., & Vedaldi, A. (2026). *CoWTracker: Tracking by Warping instead of Correlation*. https://arxiv.org/abs/2602.04877
- Lai, Z., Monnier, T., & Vedaldi, A. (2026). *CoWTracker2: Motion-Aware Sparse Point Tracking by Warping*. https://arxiv.org/abs/2612.37752
- Meta (2026). *CoWTracker2 implementation and evaluation*. https://github.com/facebookresearch/cowtracker2
- Meta (2026). *CoWTracker2 model card*. https://huggingface.co/facebook/cowtracker2
