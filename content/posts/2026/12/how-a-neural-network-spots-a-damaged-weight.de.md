+++
title = "Wie ein neuronales Netz ein beschädigtes Gewicht erkennt"
slug = "wie-ein-neuronales-netz-ein-beschaedigtes-gewicht-erkennt"
description = "Astronomen in Berkeley haben kleine Netze darauf trainiert, beschädigte Zahlen aus ihren Nachbarwerten zu rekonstruieren. Bei simulierten Fehlern verdoppelten sie in etwa das Intervall, bis der Speicher aufgefrischt werden musste."
tags = ["research", "hardware"]
date = 2026-12-26T04:04:05+01:00
draft = false
+++

Ein Teilchen durchquert einen Speicherchip. Ein gespeichertes Bit kippt, und wenn ein neuronales Netz das nächste Mal diese Adresse ausliest, erhält es eine andere Zahl. Das Programm kann seine Berechnung abschließen und eine völlig unauffällig wirkende Vorhersage zurückgeben. Auf einem Raumfahrzeug, das eine neue Messung vornimmt, hat niemand die richtige Antwort vorgegeben, anhand derer sich das Ergebnis prüfen ließe.

Genau diesen Ausfall beschreiben Peter Ma und Joshua Bloom vom Fachbereich Astronomie in Berkeley in ihrem im Dezember veröffentlichten Bericht über das Training von Netzen für den Einsatz im Weltraum. Ingenieure schützen Speicher seit Langem gegen Strahlung. Die beiden Astronomen fragten sich, welche Hinweise in einem beschädigten Modell selbst erhalten bleiben könnten. Könnten die übrigen Zahlen in einer Zeile von Gewichten einem Prozessor verraten, welchem Eintrag er misstrauen sollte, und ihm dann helfen, einen brauchbaren Ersatz zu berechnen?

Die Frage ist dringlicher geworden, seit Unternehmen Computer für den Orbit entwickeln. Ma und Bloom verweisen auf die Ankündigung von NVIDIA, gemeinsam mit SpaceX eine Rechenplattform für den Weltraum aufzubauen. Ihre eigene Veröffentlichung vom Oktober untersuchte deutlich kleinere Systeme. Ihr aufschlussreichstes Ergebnis ist ein Zeitintervall: Wie lange konnte ein quantisiertes Netz bei den von den Autoren simulierten Fehlern weiterhin Vorhersagen innerhalb eines festgelegten Fehlerbudgets liefern, bevor sein Speicher einen Eingriff erforderte?

## Ein vor dem Start erlerntes Muster

Ein Speichercontroller und ein trainiertes Netz wissen unterschiedliche Dinge über dieselben Zahlen. Ein Controller mit einem gängigen Fehlerkorrekturcode kann ein gekipptes Bit in einem geschützten Datenwort korrigieren und zwei erkennen. Ein Teilchen kann jedoch eine ganze Gruppe von Speicherzellen stören. Werden Speicherchips wie bei High-Bandwidth Memory übereinandergestapelt, bietet das einem Teilchen einen Pfad durch mehrere Schichten. Standardhardware auf Kleinsatelliten verzichtet unter Umständen ganz auf eine Fehlerkorrektur.

Die Methode aus Berkeley setzt früher an, noch während die Zahlen gelernt werden. Das Training belohnt ein Netz dafür, seine Aufgabe zu erfüllen, und bestraft Gewichte sowie Zwischenaktivierungen, die weit von einem gewählten mathematischen Unterraum abweichen. Dadurch entstehen zwischen benachbarten Einträgen eines Vektors Beziehungen, die auch nach dem Einsatz noch verfügbar sind. Der Prozessor kann die Basis, die diesen Unterraum festlegt, reproduzieren, ohne eine weitere intakte Kopie des Netzes speichern zu müssen.

Ein einfaches Bild dafür ist eine Spalte von Messwerten, die normalerweise einer glatten Kurve folgt. Springt ein einzelner Wert aus der Reihe, während die übrigen weiterhin die Kurve beschreiben, enthalten die umliegenden Werte Informationen über den fehlenden Wert. Die Forscher erzwingen genau deshalb bereits während des Trainings eine solche Beziehung, damit der Prozessor eine Grundlage für diesen Rückschluss hat. Ein frei trainiertes Netz könnte aus gutem Grund eine ungewöhnliche Koordinate verwenden. Sie allein deshalb zu ändern, weil sie merkwürdig wirkt, würde einen neuen Fehler einführen.

## Warum die Reparatur zwei Durchläufe erfordert

Im ersten Durchlauf projiziert der Prozessor den Vektor in den erwarteten Unterraum und vergleicht die Rekonstruktion mit den ausgelesenen Werten. Eine große Abweichung, die sich auf wenige Einträge konzentriert, ist Anlass für eine genauere Prüfung. Eine gewöhnliche Streuung kleiner Unterschiede spricht dafür, die Zeile unverändert zu lassen. Dieser Vergleich lässt sich während der Vorhersage durchführen und erfordert keine spätere Beobachtung, wie die richtige Antwort hätte lauten müssen.

Es wäre verlockend, diese erste Rekonstruktion direkt als reparierte Zeile zu übernehmen. Doch die Rekonstruktion wurde aus allen Werten der Zeile berechnet, einschließlich des beschädigten Eintrags. Durch die Projektion vermischen sich die Koordinaten. Eine einzelne fehlerhafte Zahl kann daher einen kleinen Teil ihres Fehlers auf mehrere intakte Zahlen übertragen. Der erste Durchlauf hat damit die nützliche Aufgabe erfüllt, einen verdächtigen Wert zu identifizieren, liefert aber noch keinen vertrauenswürdigen Ersatz.

Im zweiten Durchlauf fließen die markierten Einträge geringer oder gar nicht in die Schätzung ein. Die unbeschädigten Koordinaten liefern die Informationen für die Rekonstruktion, und der Prozessor ersetzt nur die verdächtigen Werte. Dieser Unterschied zählt, selbst wenn beide Vorgänge als Projektion auf denselben Unterraum beschrieben werden. Im einen Fall bestimmt ein fehlerhafter Wert seinen eigenen Ersatz mit. Im anderen stammt die Schätzung aus den Daten, die den Fehler überstanden haben.

## Was doppelt so lange bedeutet

Ma und Bloom prüften sechs Regressions-Benchmarks (Vergleichstests). Ihre Toleranz drückten sie über den Anstieg der Wurzel des mittleren quadratischen Fehlers (Root Mean Squared Error) aus, einem Maß dafür, wie weit numerische Vorhersagen von ihren Zielwerten abweichen. Bei einem zulässigen Anstieg von 5 % wuchs das Intervall zwischen Speicherauffrischungen im Median auf das 2,04-Fache des ungeschützten Intervalls. Der entsprechende Wert für den von ihnen getesteten herkömmlichen Code lag bei 1,62. Wurde die Toleranz auf 50 % ausgeweitet, lagen die beiden Werte bei 1,96 und 1,07. Diese Verhältnisse beschreiben eine Simulation unter festgelegten Bedingungen. Sie können einem Betreiber nicht sagen, wie viele Stunden ein bestimmter Satellit laufen kann.

In einem gesonderten Vergleich hielten die Forscher den trainierten Modellstand (Checkpoint) konstant und schalteten die Reparatur ein und aus. Das trennt zwei mögliche Erklärungen für bessere Vorhersagen: Entweder hatte das Netz schlicht gelernt, Fehler zu tolerieren, oder das eigentliche Rekonstruieren der Werte trug zusätzlich etwas bei. Das Einschalten der Reparatur verringerte das von den Autoren verwendete integrierte Maß für den zusätzlichen Fehler um etwa weitere 23 %. Welche Zahl hier zitiert wird, macht einen Unterschied: Dieser Prozentsatz beschreibt den aufsummierten zusätzlichen Fehler, während das eingangs genannte Verhältnis die Zeit bis zum Erreichen eines gewählten Schwellenwerts misst.

Ein Flugingenieur müsste dennoch entscheiden, wie oft der Speicher aufgefrischt wird und ob ein rekonstruierter Wert nach seiner Verwendung zurückgeschrieben werden soll. Die Tests klären keine dieser beiden Fragen und lassen offen, wie sich die Methode auf größere Netze skalieren lässt. Was sich im Experiment aus Berkeley änderte, war der Moment unmittelbar nach dem Auslesen des Speichers: Bevor eine beschädigte Zahl Teil der nächsten Vorhersage wurde, hatte der Rest ihrer Zeile ein Mitspracherecht.

## Quellen

- Ma, P., & Bloom, J. S. (2026). *Hardening Neural Networks for Space*. https://bair.berkeley.edu/blog/2026/12/22/hardening-intelligence/
- Ma, P. X., & Bloom, J. S. (2026). *A Radiation-Hardened, Fault-Aware Quantized Neural Network That Self-Heals*. https://arxiv.org/abs/2610.27621
- NVIDIA (2026). *NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX*. https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex
