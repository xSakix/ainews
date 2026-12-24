+++
title = "Warum eine Vogelerkennung einen Hund für eine Eule hielt"
slug = "warum-eine-vogelerkennung-einen-hund-fuer-eine-eule-hielt"
description = "Das kleine Modell von WingDex übertraf sein Lehrermodell bei Vogelfotos knapp. Zwölf Hundefotos legten eine andere Entscheidung offen, und der Entwickler dokumentierte, welche Fehler er in Kauf zu nehmen bereit war."
tags = ["research", "projects"]
date = 2026-12-20T03:57:43+01:00
draft = false
+++

Ein schärferes Foto hätte eigentlich helfen sollen. Die erste Aufnahme war unscharf, und WingDex hatte den Hund mit einem angezeigten Wert von 82 % als Amerikanische Schleiereule bestimmt. Auf einer klareren Frontalaufnahme desselben Hundes fiel der Wert auf 34 %. Die Eule behauptete dennoch den ersten Platz. Sie blieb das einzige Tier, das die App dem Tester anzeigte.

Die beiden Bilder stammen aus einem Fehlerbericht vom September zu John Lians App zur Vogelbestimmung. Im Dezember veröffentlichte Lian den Bericht darüber, wie er den lokal auf dem Gerät laufenden Klassifikator entwickelte. Sein kleines Modell schlug in seinem Vergleich auf Cornells NABirds-Sammlung knapp ein deutlich größeres Lehrermodell. Der Fehlerbericht dokumentiert ein Versagen, das im Cornell-Test gar nicht auffallen konnte. Alle, die jene Sammlung zusammengestellt hatten, hatten die erste Entscheidung bereits für den Computer getroffen: Auf dem Foto war ein Vogel zu sehen.

## Was der Vogeltest prüft

Cornell beschreibt NABirds als eine Sammlung von rund 48.000 annotierten Freilandfotos. Eine Art kann dabei mehr als eine visuelle Kategorie umfassen. Männchen, Weibchen und Jungvögel derselben Art können sich so stark unterscheiden, dass sie eigene Annotationen rechtfertigen. Das ist ein anspruchsvoller und nützlicher Test. Ein System, das ihn besteht, hat gelernt, aussagekräftige Unterschiede zwischen Tieren zu erkennen, die selbst ein Gelegenheitsfotograf kaum auseinanderhalten könnte.

Lian erschwerte die Aufgabe auf eine besondere Weise. Obwohl seine Evaluierung 401 nordamerikanische Arten umfasste, ließ er beide Modelle aus 11.167 Namen einer weltweiten Liste auswählen. Hätte er die Auswahl auf die nordamerikanischen Arten im Test beschränkt, hätten die Modelle eine Information erhalten, die der App im normalen Einsatz fehlt. Bei dieser größeren Auswahl setzte WingCLIP-0.3 in 86,8 % der Fälle den richtigen Vogel auf Platz eins. BioCLIP-2 erreichte 86,3 %. Keines der beiden Ergebnisse misst die ursprüngliche kostenpflichtige API, die Lian ersetzen wollte.

Eine Auswahlliste zu verlängern ist eine Möglichkeit, eine Frage schwieriger zu machen. Jemandem zu erlauben, die gesamte Liste abzulehnen, ist eine andere. Fügt man zehntausend weitere Vogelnamen hinzu, bleibt bei den beiden Hundefotos genau dasselbe Problem bestehen. Es gibt immer einen höchstplatzierten Vogel. Eine Rangfolge sagt der Anwendung, welche Bezeichnung am nächsten kam. Sie kann der Person mit dem Smartphone aber nicht von sich aus sagen, ob überhaupt eine der Bezeichnungen zu dem Foto passt.

## Ein kleineres Modell für eine engere Aufgabe

Das Lehrermodell BioCLIP-2 deckt viele Arten von Lebewesen ab. Lian brauchte ein Schülermodell, das auf einem Smartphone läuft und einen Teil dieser Aufgabe gut erfüllt. Bei der Wissensdestillation (Knowledge Distillation) erhält ein kleineres Modell Beispiele dafür, was ein größeres ausgibt. Frühere Arbeiten zu diesem Verfahren zeigten, dass ein großer Größenunterschied zwischen den Modellen die Übertragung erschweren kann. Die Forscher testeten daher ein Zwischenmodell – einen Assistenten, der groß genug war, um vom Lehrermodell zu lernen, und klein genug, damit ein noch kleineres Schülermodell ihn nachahmen konnte.

Auch WingDex nutzte ein solches Zwischenmodell und gab ihm zusätzlich zu den Antworten des Lehrermodells etwas Weiteres mit: annotierte Vogelfotos. Das endgültige Schülermodell umfasste 38,7 Millionen Parameter gegenüber 304 Millionen beim Lehrermodell. Der Zahlenvergleich klingt wie ein Urteil darüber, welches Modell besser ist – bis man sich daran erinnert, was aus der Prüfung verschwunden ist. Ein Naturkundler, der Hilfe beim Bestimmen eines Fisches oder einer Pflanze sucht, kann aus dem Vorsprung eines Vogelspezialisten von einem halben Punkt wenig ableiten.

Noch eine weitere Entscheidung ist wichtig für jeden, der das Ergebnis einordnen will. Fotografen machen oft mehrere Aufnahmen derselben Sichtung. Landet eine davon im Training und ihre nahezu identische Nachbaraufnahme in der Validierung, kann ein Modell so wirken, als erkenne es ein neues Tier gut, obwohl es lediglich ein vertrautes Bild wiedererkennt. Lian hielt bei der Aufteilung seiner iNaturalist-Bilder ganze Sichtungen zusammen. Für den veröffentlichten Endvergleich nutzte er Cornells getrennt kuratierte Fotos. Diese Maßnahmen schützen vor einer zu leichten Version der Vogelfrage. Die Hundefrage lassen sie offen.

## Zwölf Fotos außerhalb des Tests

Der Tester probierte zwölf Hundefotos in der Beta-App aus. Vier davon lehnte sie ab, für acht meldete sie Vögel. Alle acht falschen Antworten waren Eulen, verteilt auf vier Arten. Einige Werte waren so niedrig, dass die Oberfläche sie rot einfärbte. Die Warnung änderte die Farbe der Antwort, nicht aber das, was die Person in der Ergebnisliste sah. Im Bericht wurde gefragt, ob ein einzelner schwacher Kandidat überhaupt angezeigt werden sollte. Aus zwölf Fotos lässt sich keine Fehlerrate für die Fotomediatheken aller Nutzer schätzen, aber sie machen diese Produktfrage greifbar.

Lian beschreibt, wie er einen kleinen zusätzlichen Klassifikator trainierte, um Eingaben ohne Vogel zu erkennen. Dieser nutzt Bildrepräsentationen, welche die App ohnehin berechnet. Die verbleibende Entscheidung lautet, wo der Schwellenwert liegen soll. Eine strengere Regel könnte mehr Hundebesitzern eine überraschende Bestimmung ersparen, aber auch einen echten Vogel aussortieren, der aus einem ungünstigen Winkel fotografiert wurde. Diese Fehler wiegen für verschiedene Menschen unterschiedlich schwer. Wer Hunderte von Sichtungen durchsieht, korrigiert vielleicht lieber den gelegentlichen Hund, als das einzige Foto einer Art zu verlieren, die an diesem Tag gesehen wurde.

Der Entwickler antwortete dem Tester am 13. September. Er habe den Filter so eingestellt, dass er etwa ein Fünftel der Bilder ohne Vogel durchlasse, aber weniger als ein halbes Prozent echter Vogelfotos ablehne. Damals rechnete er nicht damit, ihn anzupassen. Die Zahlen beschreiben den von ihm angestrebten Arbeitspunkt, keine Zusicherung für jede Hunderasse. Der Fehlerbericht ist geschlossen. Angehängt sind die beiden Versionen desselben Tiers: unscharf, 82 %; scharf, 34 %; beide Male eine Amerikanische Schleiereule.

## Quellen

- https://github.com/jlian/wingdex/issues/387
- https://johnlian.net/posts/wingdex/
- https://dl.allaboutbirds.org/nabirds
- https://arxiv.org/abs/1902.03393
- https://github.com/inaturalist/inaturalist-open-data
