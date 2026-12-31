+++
title = "Forscher finden übertragbaren Zielcode in einem LLM"
slug = "forscher-finden-uebertragbaren-zielcode-in-einem-llm"
description = "Ein neuer Preprint führt das nächste Programmierziel eines großen Sprachmodells auf eine kleine Gruppe von Attention-Heads zurück, liest es in verständlicher Sprache aus und überträgt es zwischen Programmiersprachen. Das Ergebnis liefert kausale Belege aus einer kontrollierten Umgebung, beweist aber nicht, dass jeder Agent eine stabile innere Absicht hat."
tags = ["research", "models", "agents"]
date = 2026-11-14T04:08:30+01:00
draft = false
+++

Als Beispiel dient eine fiktive Entwicklerin namens Mara an dem Punkt, an dem eine generierte Funktion gerade das Zählen großgeschriebener Wörter abgeschlossen hat und gleich auf Palindrome prüfen soll. Der Cursor steht hinter einem Gleichheitszeichen. Noch ist kein Vergleich erschienen, keine Zeichenkette wurde umgekehrt und kein Ausgabe-Token verrät, was als Nächstes kommt. Mara würde das Modell an dieser Stelle gern anhalten und ihm eine einfache Frage stellen: „Was versuchst du gerade zu tun?“ Die Szene dient der Veranschaulichung. Ein neues Experiment macht aus dieser Frage etwas, das Forscher im Inneren eines Modells überprüfen können.

## Ein Ziel vor dem Code

Arnab Sen Sharma und neun Kollegen von der Northeastern University, Parallax, der University of Copenhagen und der University of Oxford berichten, das nächste Teilziel eines Programmiermodells lasse sich auf eine kleine Gruppe von Attention-Heads (Aufmerksamkeitsköpfen) eingrenzen. Ihr am 12. November veröffentlichter Preprint (Vorabveröffentlichung) geht über den Nachweis einer bloßen Korrelation hinaus. Die Forscher entschlüsseln die interne Repräsentation in natürliche Sprache, übertragen sie in eine andere Programmiersprache und greifen gezielt in sie ein, um zu verändern, was das Modell schreibt.

Die Arbeit stellt eine eng gefasste Version einer großen und aufgeladenen Frage: Haben Sprachmodelle Ziele? Die Autoren vermeiden es, flüssiges Verhalten als Beleg für eine Absicht zu werten. Sie definieren ein Ziel als einen internen Zustand, der vor einer Handlung auftritt, sich auf unterschiedlichen Wegen umsetzen lässt und während der Ausführung bestehen bleibt. Aus dieser operationalen Definition ergeben sich drei Tests: Vorabfestlegung, Plastizität und Beständigkeit.

Die kontrollierte Aufgabe macht diese Tests möglich. Über Prompts (Eingaben) wurde ein Modell angewiesen, zwei bis vier unabhängige Operationen auf ganzen Zahlen, Zeichenketten oder Listen auszuführen. Eine Operation konnte etwa großgeschriebene Wörter zählen, eine Spannweite bestimmen oder prüfen, ob ein Wort ein Palindrom ist. Die Forscher nutzten 253 Spezifikationen und untersuchten jeweils vier Positionen vor Beginn der nächsten Operation, was 1.012 Beobachtungen pro Evaluierungskonfiguration ergab.

Die meisten Hauptergebnisse der Studie stammen von Qwen-2.5-Coder-32B-Instruct, einem Modell mit 64 Schichten. Ein Verfahren zur gezielten Auswahl identifizierte 122 Attention-Heads, die sich auf die Schichten 28 bis 55 konzentrieren. Das Verfahren bevorzugte Heads, deren Ausgabe sich von einem Quell-Prompt in einer Programmiersprache in einen Ziel-Prompt in einer anderen übertragen ließ und dort die ursprüngliche Operation auslöste. Die Wahl unterschiedlicher Sprachen war entscheidend: Eine Repräsentation der Palindromprüfung musste Änderungen bei Syntax, Variablennamen und konkreten Token überstehen.

## Die verborgene Anweisung auslesen

Um die Repräsentation lesbar zu machen, entwickelte das Team aus den Ausgaben dieser ausgewählten Heads eine Sonde namens GoalScope. Sie summiert, was die Heads an einem gewählten Token in den Residual-Stream des Modells schreiben, und speist diesen Vektor in einen separaten Durchlauf desselben Modells ein. Dieser zweite Durchlauf erhält eine feste Aufforderung, die Operation zu beschreiben. Sein Text-Prompt enthält keinerlei Informationen aus der ursprünglichen Programmieraufgabe, sodass die eingespeiste Aktivierung der einzige Weg ist, über den der ursprüngliche Kontext die Antwort beeinflussen kann.

Diese Methode erweitert Patchscopes, ein von Asma Ghandeharioun und Kollegen eingeführtes Framework, mit dem sich eine verborgene Repräsentation in einen Prompt einfügen lässt, damit ein Sprachmodell sie erklären kann. Sie knüpft zudem an frühere Arbeiten mehrerer derselben Forscher an. Function Vectors zeigte, dass eine kompakte Summe von Attention-Head-Ausgaben eine Eingabe-Ausgabe-Funktion tragen und diese Funktion in einem neuen Kontext auslösen kann. General Filter Heads isolierte später eine übertragbare Repräsentation von Prädikaten zum Filtern von Listen. Die neue Arbeit geht von einer einzelnen Operation hin zum wechselnden nächsten Schritt einer mehrteiligen Aufgabe.

Das Auslesen des Ziels wurde bereits brauchbar, bevor das Modell die Umsetzung ausgab. Am Ende der vorhergehenden Zeile stimmten die Beschreibungen von GoalScope in rund 60 % der Fälle mit einem nicht trivialen Teil des bevorstehenden Verhaltens überein. Am Einrückungspunkt, drei Token vor der Umsetzung, lag der berichtete Wert bei über 90 %. In einen C++-Kontext übertragen, löste die Kodierung an einer Schlüsselposition in 96 % der Fälle die entsprechende Operation aus; im Mittel über alle Schlüsselpositionen lag der Wert bei rund 87 %.

Diese Ergebnisse stützen Vorabfestlegung und Plastizität. Sie zeigen, dass die ausgewählte Aktivität Informationen über den nächsten Schritt trägt, bevor der entsprechende Code erscheint, und dass diese Information nicht bloß eine zwischengespeicherte Folge von Python-Token ist. Das Zielmodell findet einen Lösungsweg, der zu seinem neuen Kontext passt.

Die kausalen Tests schärfen diese Aussage. Als die Forscher den ausgewählten Heads den Zugriff auf die nächste Aufgabe beließen, zugleich aber rund 93 % der späteren Attention-Heads für diesen Abschnitt blockierten, behielt das Modell weitgehend die Fähigkeit, die Operation umzusetzen. Wurden nur die 122 ausgewählten Heads ausgeblendet, ließ das Raum für Ausgleich über redundante Pfade; das Ausblenden einer breiteren Gruppe von 250 Heads ließ die Leistung hingegen stark einbrechen. Die Autoren beschreiben dies als einen kausalen Engpass mit Redundanz und nicht als einen einzelnen unverzichtbaren Schalter.

## Ein Ziel, das bei jedem Schritt neu entsteht

Die Beständigkeit wirft ein mechanisches Rätsel auf. Ein autoregressiver Transformer besitzt keinen rekurrenten Zustand, der sich einfach endlos von einem generierten Token zum nächsten weiterreichen ließe. Der Aufmerksamkeitsmechanismus kann eine frühere Position auslesen, doch das Weitertragen eines neu berechneten Zustands verbraucht Schichten. In diesem Modell ließ sich das Ziel erst etwa ab Schicht 40 in Sprache fassen – zu wenig verbleibende Tiefe, um denselben Zustand durch Operationen von mehr als 30 Token Länge zu tragen.

Die Autoren schlagen einen anderen Mechanismus vor. Das Modell liest die Aufgabenspezifikation immer wieder neu, prüft den bereits fertigen Code in seinem Kontext und rekonstruiert daraus die noch ausstehende Operation. Sie nennen dies nicht-rekurrentes Zielverfolgen (*non-recurrent goal-seeking*). Die scheinbare Kontinuität entsteht durch wiederholte Berechnung, nicht durch ein einzelnes internes Objekt, das unverändert durch die Sequenz wandert.

Gezielte Übertragungen stützten diese Erklärung. Die Forscher veränderten die Key-Value-Zustände, welche die Ziel-Heads aus dem Aufgabenabschnitt lasen, während die übrigen Heads beim Ziel-Prompt blieben. Daraufhin setzte das Modell in rund 94 % der Fälle die nächste Operation des Quell-Prompts in der Ziel-Programmiersprache um, und die Beschreibung von GoalScope änderte sich in rund 90 % der Fälle entsprechend mit. In einem separaten Eingriff übertrug das Ersetzen der Query-Zustände dieser Heads Informationen über bereits erledigte Arbeit und änderte, welche verbleibende Teilaufgabe das Modell auswählte.

Dieser Unterschied ist für die Aufsicht bedeutsam. Ein Überwachungssystem könnte eine ausstehende Operation möglicherweise auslesen, bevor sie in der Ausgabe erscheint, und ein Eingriff könnte sie umlenken. Die Repräsentation wird jedoch aus der Spezifikation und dem sichtbaren Fortschritt zusammengesetzt. Ändert sich eine der beiden Quellen, kann sich auch das scheinbare Ziel ändern.

## Die Grenzen eines lesbaren Ziels

Die Studie weist kein universelles Zielzentrum nach. Ihr zentraler Datensatz besteht aus aufgezählten Programmieroperationen, die meisten Messungen im Haupttext stammen von einem einzigen auf Code spezialisierten Modell, und ein bewertendes LLM prüft, ob generierte Beschreibungen und Umsetzungen übereinstimmen. In den Anhängen testen die Autoren zwar weitere Modellfamilien sowie einige Aufgaben in natürlicher Sprache, führen die begrenzte Abdeckung von Modellen und Aufgaben aber selbst als Einschränkung an.

Die deutlichste Einschränkung zeigt sich, sobald der Ablauf gestört wird. Bei normaler Ausführung behielt das Modell eine erkennbare Kodierung bei, doch von einem absichtlich gesetzten Fehlstart erholte es sich oft nicht. Qwen-2.5-Coder-32B-Instruct passte sich in rund 97 % der konsistenten Fälle an, in 63 % der leichten Störungen und in nur 15 % der schweren. Andere getestete Modelle zeigten denselben Rückgang. Ein lesbares Ziel garantierte keine erfolgreiche Ausführung.

Zurück zu Mara am wartenden Cursor. In dieser erfundenen Schlussszene zeigt ihr Debugger einen vorläufigen Hinweis an: Prüfung, ob ein Wort ein Palindrom ist. Sie behandelt ihn als eine Prognose, die an diesen Prompt und diese Stelle im Code gebunden ist, nicht als Geständnis einer Maschine. Dann fügt sie ein irreführendes Präfix ein. Der Hinweis nennt noch immer die Aufgabe, während der generierte Code vom Kurs abkommt. Die neue Forschung eröffnet ihr einen Einblick in die nächste Operation des Modells. Sie zeigt aber auch, warum es zwei verschiedene Aufgaben bleiben, ein Ziel zu erkennen und seiner Ausführung zu vertrauen.

## Quellen

- Ghandeharioun, A., Caciularu, A., Pearce, A., Dixon, L., & Geva, M. (2024). *Patchscopes: A Unifying Framework for Inspecting Hidden Representations of Language Models*. https://arxiv.org/abs/2401.06102
- Sen Sharma, A., Rogers, G., Shapira, N., & Bau, D. (2026). *LLMs Process Lists With General Filter Heads*. https://arxiv.org/abs/2510.26784
- Sen Sharma, A., Todd, E., Feucht, S., Arditi, A., Gandikota, R., Shapira, N., Sarti, G., Fierro, C., Schut, L., & Bau, D. (2026). *Goal Encoding in LLMs*. https://arxiv.org/abs/2611.17297
- Todd, E., Li, M. L., Sen Sharma, A., Mueller, A., Wallace, B. C., & Bau, D. (2024). *Function Vectors in Large Language Models*. https://arxiv.org/abs/2310.15213
