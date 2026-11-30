+++
title = "Das Modell kannte das Wort, konnte es aber nicht nennen"
slug = "das-modell-kannte-das-wort-konnte-es-aber-nicht-nennen"
description = "In einer zweisprachigen Studie erkannten Sprachmodelle häufig Wörter, die sie auch nach mehreren Versuchen nicht selbst nennen konnten. Ein Anfangsbuchstabe half ihnen bei vielen dieser Wörter auf die Sprünge. Ihre eigenen Aussagen ließen diesen Unterschied nicht erkennen."
tags = ["research", "models"]
date = 2026-11-30T04:15:00+01:00
draft = false
+++

Einundzwanzigmal las Qwen2.5-72B die Definition der Auffassung, Staaten sollten ihre internationalen Beziehungen eigenständig und ohne Zusammenarbeit gestalten. Einundzwanzigmal antwortete es mit „isolationism“. Gesucht war das englische Wort „unilateralism“.

Dennoch wählte das Modell „unilateralism“, als die Forscher ihm vier Antworten vorlegten und deren Reihenfolge wechselten. Gaben sie den ersten Buchstaben *u* vor, nannte das Modell das Zielwort in 20 von 20 neuen Versuchen. Eine neue Reihe ohne den Buchstaben brachte keinen einzigen Treffer. Mit einem falschen Anfangsbuchstaben blieb der Erfolg ebenfalls aus.

Das Beispiel stammt aus *Knowing Without Naming*, einer Studie von Yuhan Xia, Jinming Zhang, Yucheng Lin, Yunfei Long und Massimo Poesio. Die Ergebnisse zeigen eine Lücke zwischen Wiedererkennen und selbstständigem Benennen bei Sprachmodellen. Eine weitere Lücke liegt zwischen den Signalen, die das Modell berechnet, und dem, was es über sein eigenes Scheitern sagen kann. Die Arbeit wurde für die Findings of EACL 2027 angenommen. Daten und Code sind veröffentlicht.

## Ein Test für Wörter, die nicht einfallen wollten

Die Forscher erstellten 2.406 englische und chinesische Aufgaben, in denen zu einer Definition das passende Wort zu nennen war. Sie entfernten Eigennamen und prüften die Definitionen auf Mehrdeutigkeit. Sechs auf Anweisungen trainierte Modelle mit offenen Gewichten bearbeiteten anschließend jeweils in frischem Kontext mehrere Aufgaben: das Wort zur Definition nennen, die eigene Fähigkeit zum Wiedererkennen einschätzen, das Wort aus vier Möglichkeiten wählen, nach einer falschen Antwort angeben, ob Teile des Wortes zugänglich waren, den eigenen Zustand beschreiben und ein vorgegebenes Wort definieren.

Jedes Modell hatte 21 Versuche, das Wort selbst zu nennen: eine Antwort mit jeweils wahrscheinlichstem nächsten Token und 20 per Zufallsziehung erzeugte Antworten. Ein „strikter Fehlschlag“ lag vor, wenn keine akzeptable Antwort erschien. Das ist eine praktische Schwelle und kein Nachweis, dass das Modell dem Zielwort die Wahrscheinlichkeit null zuwies. Selbst bei null Treffern in 20 Stichproben liegt die einseitige obere 95-%-Konfidenzgrenze für die Trefferwahrscheinlichkeit pro Versuch laut Studie noch bei rund 14 %.

Strikte Fehlschläge waren häufig. Je nach Modell betrafen sie 15 bis 29 % der englischen Aufgaben und 57 bis 72 % der schwierigeren chinesischen Aufgaben. Im anschließenden Erkennungstest erschien das Zielwort neben drei Ablenkern an vier verschiedenen Positionen. Mindestens drei richtige Entscheidungen zählten als Fehlschlag mit Wiedererkennung, höchstens eine als Fehlschlag ohne Wiedererkennung.

Bei den Fehlschlägen mit eindeutigem Erkennungsergebnis kamen im Englischen auf einen Fall ohne Wiedererkennung 11,2 Fälle mit Wiedererkennung, im Chinesischen 4,9. Eine spätere Untersuchung bestätigte diese Einteilung bei 14 Modellen aus sieben Familien. Größere Modelle scheiterten seltener. Das Verhältnis von Wiedererkennen zu Nichterkennen stieg mit der Größe allerdings nicht stetig an.

## Wiedererkennen allein genügte nicht

Eine Auswahlaufgabe kann das Wissen eines Modells größer erscheinen lassen, als es ist. Das Modell kann die Definition mit vier sichtbaren Optionen vergleichen und die beste erschließen, ohne das gesuchte Wort selbst abrufen zu können. Xia und seine Kollegen nutzten das Wiedererkennen deshalb als Filter, aus dem allein noch keine Diagnose folgt.

Sie ersetzten das Zielwort durch die plausibelste falsche Antwort, die noch zur Definition passte. In 27,6 bis 41,2 % der Fälle entschieden sich die Modelle für diesen Ablenker. Kam das Zielwort zurück, stieg der Anteil der entsprechenden Auswahlentscheidungen im Englischen um 48 bis 61 Prozentpunkte und im Chinesischen um 48 bis 54 Punkte. Schwierigere Gegenbeispiele und Kontrollen mit umgekehrter Definitionsaufgabe verkleinerten die ursprünglichen Verhältnisse. Unter den strengsten kombinierten Kriterien kehrte sich das chinesische Ergebnis um. Die Autoren weisen das ausdrücklich als Grenze des Befunds aus.

Die Studie zieht auch einen Vergleich mit der Forschung zu Wörtern, die Menschen auf der Zunge liegen. In klassischen Experimenten von Roger Brown und David McNeill kannten Menschen, denen ein Wort nicht einfiel, manchmal seinen Anfangsbuchstaben, seine ungefähre Länge oder sein Klangmuster. Endel Tulving und Zena Pearlstone unterschieden später zwischen Informationen, die im Gedächtnis verfügbar sind, und solchen, die ein Mensch ohne Hilfe abrufen kann. Die neue Studie übernimmt diese experimentelle Unterscheidung. Sie behauptet nicht, dass ein Modell dasselbe erlebt wie ein Mensch, der nach einem Namen sucht.

## Ein Buchstabe änderte das Ergebnis

Im aussagekräftigsten Test entfielen die Antwortmöglichkeiten. Nach einem strikten Fehlschlag gaben die Forscher im Englischen den Anfangsbuchstaben, im Chinesischen das erste Schriftzeichen vor und fragten erneut. Zum Vergleich wiederholten sie die Aufgabe mit demselben Prompt und ebenfalls 20 Stichproben, diesmal ohne Hinweis.

Bei der Wiederholung ohne Hilfe fanden die Modelle 11,2 % der englischen Zielwörter. Der richtige Anfangsbuchstabe erhöhte die Quote auf 61,6 %, einen Gewinn von 50,3 Prozentpunkten. Im Chinesischen stieg sie von 4,5 auf 34,3 %, also um 29,8 Punkte. Der Anstieg zeigte sich in allen zwölf Kombinationen aus Modell und Sprache. Ein falscher Anfang drückte die Trefferquote unter die der Wiederholung ohne Hilfe. Die Wirkung hing also von der Form des Zielworts ab.

Danach gaben die Forscher solche Hinweise für erfundene Zeichenfolgen, zuvor festgehaltene falsche Wörter und die Zielwörter. Die Modelle erzeugten keines der 1.600 englischen und eines der 1.596 chinesischen Pseudowörter. Gelegentlich nannten sie einen Ablenker, der ein echtes Wort war. Bei denselben Ausgangsaufgaben und gleicher Bewertung beider Antworten nannten sie das Zielwort im Englischen jedoch 2,0- bis 2,9-mal so oft, im Chinesischen 1,6- bis 2,0-mal so oft.

Die Kontrollen engen die möglichen Erklärungen ein, entscheiden die Frage aber nicht. Der Hinweis könnte ein gespeichertes Wort aufrufen oder die Suche im gespeicherten Wortschatz so eingrenzen, dass das Modell ein Wort findet, das zu Definition und vorgegebener Form passt. Beide Erklärungen lassen kaum Pseudowörter erwarten. In einem englischen Vergleich, in dem Zielwort und Ablenker ähnlich gut zur Definition passten, hatte das Zielwort noch einen Vorsprung von 28,9 Prozentpunkten. Der Vergleich beruhte jedoch auf 44 Aufgaben und hatte ein breites Intervall. Im Chinesischen zeigte sich kein Effekt.

## Die Selbstauskunft verfehlte den Unterschied

Die Forscher fragten die Modelle nach einem Fehlschlag auch, ob ihnen das Wort auf der Zunge liege oder ob sie es nicht wüssten. Wenn die Antworten den Verhaltensunterschied abbildeten, müsste die erste Aussage häufiger vorkommen, wenn das Modell das Wort später wiedererkannte.

Das war nicht der Fall. Bei der Befragung im Kontext des gescheiterten Versuchs betrug das zusammengefasste Chancenverhältnis 1,06, mit einem Intervall von 0,75 bis 1,50. Eine Auswertung in frischem Kontext über eine größere Modellauswahl ergab ein Chancenverhältnis von 0,90 und ein Intervall von 0,74 bis 1,09. Die Häufigkeit der Selbstauskünfte unterschied sich zwischen Modellfamilien um mehr als zwei Größenordnungen. Die tatsächlichen Fallzahlen mit Wiedererkennung streuten weit weniger. Die Autoren sehen im Antwortstil ein Familienmerkmal, das den Zustand bei einem Fehlschlag nicht zuverlässig anzeigt.

Andere Signale lieferten mehr Information. Die Entropie möglicher Antworten, die vom Modell geschätzte Wahrscheinlichkeit für die Richtigkeit seiner Antwort, ein auf verborgenen Zuständen trainiertes Messverfahren und eine Vorhersage der späteren Wiedererkennung auf Token-Ebene unterschieden alle bis zu einem gewissen Grad zwischen erfolgreichem und gescheitertem Benennen. Eine in Worten angegebene Sicherheit auf einer Skala von null bis 100 blieb auf Zufallsniveau. Zwei der brauchbaren Signale, die Messung der verborgenen Zustände und die Schätzung auf Token-Ebene, lagen schon vor der Ausgabe des Zielworts vor.

Das belegt keine Selbsterkenntnis. Im Chinesischen schlug ein einfacher Vergleichswert auf Basis der Aufgabenschwierigkeit alle Messverfahren für verborgene Zustände. Die Übereinstimmung der anderen Modelle sagte den Ausgang besser voraus als jede einzelne Messsonde. Die Studie stellt diese Signale als mögliche Messgrößen für den Einsatz vor, ohne daraus auf Introspektion zu schließen.

## Was das Experiment offenlässt

Die Befunde betreffen das Abrufen einzelner Wörter anhand von Definitionen in zwei Sprachen. Die Modelle hatten offene Gewichte. Die meisten kausalen Tests nutzten die sechs Systeme aus den Reihen Qwen 2.5 und Llama 3.1, während die breitere Untersuchung 14 Modelle umfasste. Die Auswahl der Ablenker, die Entscheidung über zulässige Antworten und die Eindeutigkeit der Definitionen schaffen Unsicherheit. Menschliche Prüfer stimmten mit den maschinellen Urteilen zu Synonymen und Umschreibungen weitgehend überein, deutlich seltener aber darin, ob eine Definition nur eine Antwort zuließ.

Der Unterschied zwischen den Sprachen lässt sich nicht allein auf die Sprache zurückführen. Die englischen und chinesischen Datensätze unterscheiden sich in Schwierigkeit, Häufigkeitsmaßen und Sprachregister. Ein chinesisches Anfangszeichen trägt zudem mehr Information als ein englischer Anfangsbuchstabe. Die Autoren sehen den chinesischen Versuch als Grenzfall und nicht als direkte Replikation. Eine menschliche Vergleichsgruppe hat dieselben Aufgaben nicht bearbeitet. Dafür wären Normwerte zur Vertrautheit mit den Wörtern und ein anderes Versuchsprotokoll nötig.

Die praktische Folgerung ist enger als ein allgemeiner Test, ob ein Modell etwas „weiß“. Wenn das genaue Wort zählt, hat die Aussage des Modells, es kenne die Antwort, wenig Beweiskraft. Erkennungstests, Hinweise auf die Wortform und vom Modell berechnete Signale können Fehler sichtbar machen, die seiner Selbsteinschätzung entgehen. Auch sollte man aus einer einzigen erfolglosen Ausgabe nicht schließen, die Information fehle.

Beim Eingangsbeispiel passte der Verhaltensunterschied in ein einziges Zeichen. Die Definition hatte bereits 21-mal „isolationism“ ergeben. Bei der nächsten Versuchsreihe ergänzten die Forscher ein *u*, und 20-mal erschien „unilateralism“.

## Quellen

- Brown, R., & McNeill, D. (1966). *The “Tip of the Tongue” Phenomenon*. https://doi.org/10.1016/S0022-5371(66)80040-3
- Levelt, W. J. M., Roelofs, A., & Meyer, A. S. (1999). *A Theory of Lexical Access in Speech Production*. https://doi.org/10.1017/S0140525X99001776
- Sok, K., et al. (2026). *Can Language Models Retrieve the Words They Cannot Generate?* https://arxiv.org/abs/2610.23400
- Tulving, E., & Pearlstone, Z. (1966). *Availability versus Accessibility of Information in Memory for Words*. https://doi.org/10.1016/S0022-5371(66)80048-8
- Xia, Y., Zhang, J., Lin, Y., Long, Y., & Poesio, M. (2026). *Knowing Without Naming: Availability Without Accessibility in Language Models, and the Tip-of-the-Tongue Talk That Misses It*. https://arxiv.org/abs/2611.35380
