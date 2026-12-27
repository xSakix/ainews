+++
title = "Modelle scheitern, wenn dasselbe Kausalproblem zur Geschichte wird"
slug = "modelle-scheitern-wenn-kausalproblem-zur-geschichte-wird"
description = "Drei Modelle lösten explizite kontrafaktische Regeln mit 97,38 % Genauigkeit, fielen jedoch auf 32,46 % zurück, sobald dieselben Mechanismen und Belege als Erzählungen vorlagen. Die Lücke blieb auch nach einer Längenkontrolle und menschlicher Prüfung bestehen."
tags = ["research", "models"]
date = 2026-12-07T04:07:33+01:00
draft = false
+++

Ein Prüfer in Guangzhou scrollt durch eine Geschichte über einen Gezeitensimulator. Ein Krachen ist durch eine Ausstellungshalle gehallt; ein Boot schaukelt an seinem Liegeplatz; vier Messstreifen zeigen Rot, Grün, Grün, Grün. Am Rand hat der Prüfer drei Kategorien zur Auswahl: Ja, Nein oder Unbekannt.

*Die Szenen am Anfang und am Ende dieses Artikels sind Illustrationen; die Personen darin sind erfunden.*

Die Regeln, die Kabel, Sensoren und Kalibrierungsleuchten des Simulators miteinander verbinden, stehen vollständig im Vorfallbericht. Nichts fehlt. Dennoch muss der Prüfer diese Regeln aus den Ereignissen einer Geschichte herausfiltern, die beobachteten Bedingungen von der hypothetischen Änderung trennen und entscheiden, ob jeder Zustand, der zu den Belegen passt, zum selben Ergebnis führt.

Das ist der Test hinter CausalNarrative, einem Preprint (Vorabveröffentlichung) von Bowen Deng, Jingyu Yang und Daifeng Li an der Sun Yat-sen University. Drei Sprachmodelle erreichten im Durchschnitt eine Genauigkeit von 97,38 %, wenn die Kausalprobleme als explizite Regeln formuliert waren. Ihre Genauigkeit fiel auf 32,46 %, sobald dieselben Probleme als natürliche Erzählungen vorlagen – nahe an den 33,33 %, die bei zufälligem Raten zu erwarten wären.

## Die Antwort ergibt sich aus allen kompatiblen Welten

Kontrafaktisches Schlussfolgern fragt danach, was unter einem Eingriff geschehen wäre, der tatsächlich nicht stattgefunden hat. Diese Aufgabe unterscheidet sich davon, das wahrscheinlichste Ergebnis vorherzusagen. Eine Schlussfolgerung ist nur dann eindeutig, wenn die Belege und der Kausalmechanismus jede Alternative ausschließen, die zu einer anderen Antwort führen würde.

Die Forschenden bauten ihren Vergleichstest (Benchmark) aus endlichen strukturellen Kausalmodellen auf. Jedes Modell umfasste zehn verborgene binäre Bedingungen, einen Betriebsmodus, Zwischenzustände und ein Zielergebnis. Logische Regeln mit AND, OR, XOR und NOT verknüpften diese Elemente. Da zehn binäre Bedingungen lediglich 1.024 mögliche verborgene Zustände ergeben, konnten die Autoren jeden einzelnen Zustand vollständig aufzählen, anstatt ein weiteres Modell die Antwort liefern zu lassen.

Für jedes Problem ermittelt das System zunächst alle verborgenen Zustände, die mit dem beobachteten Betriebsmodus, dem Ergebnis und den Diagnoseprotokollen übereinstimmen. Anschließend ändert es ausschließlich den Betriebsmodus und berechnet neu, was daraus folgt. Die korrekte Antwort lautet Ja, wenn jeder kompatible Zustand das Zielergebnis hervorbringt, Nein, wenn keiner es tut, und Unbekannt, wenn die Menge beide Fälle enthält.

„Unbekannt“ hat daher eine präzise Bedeutung. Es heißt nicht, dass das antwortende Modell unsicher ist. Es bedeutet vielmehr, dass die Belege mindestens zwei kompatible Welten mit unterschiedlichen kontrafaktischen Ergebnissen zulassen. In einigen Benchmark-Aufgaben stützen höchstens 6,25 % der kompatiblen Zustände das Minderheitenergebnis. Ein Modell, das sich für die plausible Mehrheit entscheidet, statt nach dem seltenen Gegenbeispiel zu suchen, gibt eine eindeutige Antwort, wo die Logik keine zulässt.

Frühere Benchmarks etablierten formale Tests für kausales Schlussfolgern. CLadder erzeugte Fragen auf den Ebenen Assoziation, Intervention und Kontrafaktizität und nutzte eine Inferenzmaschine, um die korrekten Antworten zu bestimmen. CounterBench konzentrierte sich auf kontrafaktische Fragen und berichtete, dass eine geführte Suchmethode mehrere Modelle über gewöhnliches Prompting hinaus verbessern könne. CausalNarrative spitzt die Frage weiter zu: Was geschieht, wenn die formale Struktur unverändert bleibt, der Leser sie aber aus einer Geschichte herauslesen muss?

## Aus eintausend Problemen wurden viertausend Texte

Die Autoren erstellten 1.000 Ausgangsprobleme mit einer nahezu ausgeglichenen Verteilung der Kategorien Ja, Nein und Unbekannt. Der Kern besteht aus Dreiergruppen, die denselben Kausalmechanismus und dasselbe beobachtete Ergebnis teilen, die Diagnosebelege jedoch so variieren, dass jede der drei Antworten entsteht. Weitere Varianten entfernen ein notwendiges Protokoll, verdoppeln einen Eintrag oder lassen das faktische Ergebnis weg. Diese Änderungen testen, ob ein Modell bemerkt, wenn die Beleglage unzureichend wird, und ob es redundante Informationen ignoriert.

Aus jedem Ausgangsproblem entstanden ein expliziter Regeltext und drei Erzählungen, insgesamt also 4.000 Texte für die Hauptevaluierung. Kimi, DeepSeek und GLM erzeugten jeweils eine rund 900 Wörter lange Geschichte aus demselben Mechanismus, denselben Beobachtungen und denselben Diagnoseprotokollen. Die Frage und die Referenzantwort blieben an das formale Ausgangsproblem gekoppelt.

Die Erzeugung natürlicher Sprache birgt ein Risiko: Eine Geschichte kann die Beleglage unbeabsichtigt verändern. Zwei Annotatoren prüften daher 600 Erzählungen, und ein dritter klärte Meinungsverschiedenheiten. Sie urteilten, dass 553 davon – also 92,17 % – die ursprüngliche Antwort bewahrten. Die Übereinstimmung zwischen den ersten beiden Prüfern lag bei 93,17 %, auch wenn ihr Cohens Kappa von 0,570 zeigte, dass die übrigen Fälle nicht trivial einzuordnen waren.

Die Arbeit behauptet nicht, dass jede erzeugte Geschichte ihrem Regeltext entsprach. Fünfunddreißig geprüfte Erzählungen waren ungültig und 12 unklar. Stattdessen weist die Studie Ergebnisse sowohl für den gesamten Datensatz als auch für die von menschlichen Prüfern bestätigte Teilmenge aus. Auf diesen 553 gültigen Erzählungen lag die durchschnittliche Genauigkeit weiterhin bei nur 33,56 %.

## Die Textlänge erklärte den Einbruch nicht

Kimi K3, DeepSeek V4.1 Flash und GLM-5.3 dienten als auswertende Modelle. Jede Kombination aus auswertendem Modell und Geschichtengenerator lief dreimal mit hoher Reasoning-Stufe. Das Hauptexperiment umfasste 36.000 Evaluierungen. Eine Kontrollstudie fügte weitere 9.000 hinzu.

Die expliziten Regeln umfassten im Durchschnitt rund 674 Wörter, die Geschichten dagegen rund 1.095. Ein Modell könnte relevante Fakten in der längeren Eingabe schlicht aus den Augen verlieren. Frühere Arbeiten stützen diese Vermutung. *Lost in the Middle* ergab, dass Modelle Informationen oft weniger effektiv nutzen, wenn sie zwischen Anfang und Ende eines langen Kontexts stehen. LongPiBench trennte später die absolute Position vom Abstand zwischen mehreren relevanten Fakten und stellte fest, dass dieser Abstand selbst dann ein Problem blieb, wenn Modelle mit der absoluten Position besser zurechtkamen.

CausalNarrative ging die Textlänge direkt an. Die Autoren verlängerten jeden Regeltext deterministisch auf durchschnittlich rund 1.089 Wörter – nahezu so lang wie die Geschichten –, ohne dessen Struktur zu verbergen. Die Genauigkeit bei diesen erweiterten Regeln blieb bei 97,01 %. Der Abstand zwischen den langen Regeln und den Erzählungen betrug 64,56 Prozentpunkte.

Das Ergebnis isoliert die Darstellungsform besser, als es ein Vergleich zwischen voneinander unabhängigen Datensätzen könnte. Mechanismus, Belege, Fragestellung und korrekte Antwort bleiben konstant. Die Erzählung fügt eine eigene Aufgabe hinzu, noch bevor das kausale Schließen beginnt: Prämissen finden, Aussagen über Satzgrenzen hinweg verknüpfen und einen vor dem Eingriff beobachteten Fakt von einer Bedingung unterscheiden, die danach unverändert bleibt.

## Der Benchmark kann nicht sagen, wo jedes Modell scheiterte

Die Autoren schlagen mehrere Fehlerpfade vor. Ein Modell könnte ein einzelnes Diagnoseprotokoll übersehen, was die Menge der kompatiblen Zustände vergrößert und aus einer eindeutigen Antwort ein Unbekannt machen kann. Es könnte eine plausible verborgene Bedingung wie einen beobachteten Fakt behandeln, das seltene Gegenbeispiel ausschließen und ohne Grundlage mit Ja oder Nein antworten. Zudem kann es ein faktisches Ergebnis über den hypothetischen Moduswechsel hinweg übernehmen, statt die nachgelagerten Zustände neu zu berechnen.

Die Gesamtergebnisse unterscheiden nicht zwischen diesen Fehlern. Dafür bräuchte es eine Analyse der Vorhersagen innerhalb der Dreiergruppen und über die Belegvarianten hinweg. Die Arbeit verwendet zudem ein einziges Abhängigkeitsgerüst, boolesche Mechanismen und Geschichten über den Betrieb technischer Anlagen. Sie bewertet drei Modellfamilien, deren Namen und Versionen dem späten Jahr 2026 angehören, testet jedoch weder jedes Spitzenmodell noch eine andere Sprache.

Auch die menschliche Prüfung zieht eine Grenze. Sie untersuchte eine Stichprobe von 600 aus 3.000 Erzählungen und bestätigte in mehr als neun von zehn Fällen, dass die Antwort erhalten blieb. Ungültige Geschichten gibt es dennoch, und das moderate Kappa deutet darauf hin, dass schon die Entscheidung, ob Fließtext eine formale Antwort unverändert erhält, Ermessensspielraum erfordert. Das nahezu zufällige Ergebnis auf der bestätigten Teilmenge zeigt, dass diese fehlerhaften Geschichten die gesamte Lücke nicht erklären können; dennoch macht dies den Benchmark noch nicht zu natürlicher menschlicher Konversation.

Der größere Vorbehalt betrifft die Aussagekraft eines Benchmark-Werts. Ein Modell kann eine kontrafaktische Operation ausführen, wenn die Prämissen als Liste vorliegen, und scheitern, sobald diese Prämissen über Ereignisse verteilt sind. Hohe Genauigkeit bei expliziten Mechanismen misst nur die zweite Hälfte der Aufgabe. Viele reale Anwendungen beginnen jedoch mit der ersten Hälfte: Berichte, Zeugenaussagen, Protokolle oder Fallgeschichten in jene Struktur zu überführen, auf der das Schlussfolgern aufbaut.

Der Prüfer markiert die Geschichte als gültig und rückt zur nächsten Zeile weiter. In der benachbarten Datei nimmt derselbe Mechanismus eine kurze Liste von Regeln ein, die drei Modelle fast jedes Mal lösen. Auf dieser Seite zieht er sich noch immer durch eine Ausstellungshalle, verstreut zwischen dem Krachen, dem Boot und vier farbigen Streifen.

## Quellen

- Chen, Y., Singh, V. K., Ma, J., et al. (2026). *CounterBench: Evaluating and Improving Counterfactual Reasoning in Large Language Models*. https://arxiv.org/abs/2502.11008
- Deng, B., Yang, J., & Li, D. (2026). *CausalNarrative: Benchmarking Counterfactual Reasoning in Large Language Models with Corresponding Rules and Narratives*. https://arxiv.org/abs/2612.07472
- Jin, Z., Chen, Y., Leeb, F., et al. (2023). *CLadder: Assessing Causal Reasoning in Language Models*. https://arxiv.org/abs/2312.04350
- Liu, N. F., Lin, K., Hewitt, J., et al. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. https://doi.org/10.1162/tacl_a_00638
- Tian, R., Li, Y., Fu, Y., et al. (2025). *Distance between Relevant Information Pieces Causes Bias in Long-Context LLMs*. https://aclanthology.org/2025.findings-acl.28/
