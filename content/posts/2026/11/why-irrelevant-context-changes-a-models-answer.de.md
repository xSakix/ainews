+++
title = "Warum irrelevanter Kontext die Antwort eines Modells verändert"
slug = "warum-irrelevanter-kontext-antwort-eines-modells-veraendert"
description = "Eine neue mechanistische Studie verfolgt irrelevanten Prompt-Text durch ein Sprachmodell. Sie zeigt einen eigenständigen Pfad, der eine Antwort selbst dann verzerren kann, wenn der zusätzliche Text keine gegenteiligen Belege liefert."
tags = ["research", "agents"]
date = 2026-11-06T04:12:00+01:00
draft = false
+++

Angenommen, ein Analyst fragt ein Modell nach der Hauptstadt eines Landes, nachdem ein Retrieval-System einen Absatz über einen anderen Ort eingefügt hat. Der Absatz enthält keine konkurrierende Hauptstadt. Er widerspricht der Frage nicht. Er steht schlicht in keinem Zusammenhang damit. Dennoch sinkt die Wahrscheinlichkeit, dass das Modell die Antwort gibt, die es eigentlich schon kannte.

Diese Szene ist nur ein Beispiel, doch das Problem kennt jeder, der schon einmal ein Retrieval-System oder einen Langkontext-Agenten entwickelt hat. Mehr Kontext kann eine Antwort verschlechtern. Ein neuer Preprint (Vorabveröffentlichung) von Dikshant Kukreja, Gautam Gupta, Avni Mittal und ihren Kollegen versucht, diese Ursache auf der Ebene der internen Berechnungen des Modells zu erklären. Ihre Antwort ist ein sogenannter „Intrusion Pathway“ (Eindringpfad): Irrelevanter Text wird angereichert, nach vorn kopiert und anschließend von einer kleinen Gruppe von Attention-Köpfen verstärkt.

Diese Unterscheidung ist wichtig, weil die meisten Schutzmaßnahmen ablenkenden Kontext als Problem besserer Suche, strengerer Anweisungen oder größerer Kontextfenster behandeln. Die Studie stellt eine andere Frage: Sobald irrelevanter Text bereits im Prompt (der Eingabe) steht, welche Teile des Modells lassen zu, dass er die Antwort beeinflusst?

## Ein Störfaktor ohne falsche Antwort

Die Forscher beginnen mit Faktenrelationen, die Modelle mit offenen Gewichten (Open-Weight-Modelle) kennen, etwa einer Person und einem zugehörigen Merkmal. Sie erstellen saubere Prompts und verschiedene Arten von Zusatzkontext: thematisch passende Belege, kontrafaktische Belege, kurzen irrelevanten Text, langen irrelevanten Text und Zufallstext. Ihr kanonischer Datensatz umfasst 250 Fakten, die mindestens drei von vier Basismodellen korrekt beantworten.

Dieser Aufbau trennt Widerspruch von Eindringen. Eine kontrafaktische Passage kann ein Modell zu einer bestimmten falschen Antwort ziehen. Irrelevante Prosa muss das gar nicht leisten. Sie kann die Wahrscheinlichkeit der richtigen Antwort schon dadurch senken, dass sie an den falschen Stellen in die Berechnung gelangt.

Für die Experimente nutzen die Autoren Llama 3.1 8B, Mistral 7B, Qwen 2.5 7B, Pythia 6.9B und GPT-2 XL sowie zusätzliche größere Modelle für einen Mathematiktest. Keines der Modelle wird neu trainiert. Das öffentliche Repository enthält die Skripte, mit denen die Datensätze erstellt, die beteiligten Köpfe ausgewählt und die Eingriffe reproduziert werden.

Das erste wichtige Ergebnis betrifft die Stelle, an der der Schaden entsteht. Feed-Forward-Schichten reichern die Repräsentationen sowohl des Gegenstands der Frage als auch von Token aus der irrelevanten Passage an. Einige Attention-Köpfe kopieren dann Material aus dem Präfix an die letzte Position, an der das Modell die Antwort vorhersagen muss. Die Autoren nennen diese Köpfe „Parroting Heads“ (Nachplapper-Köpfe). Eine zweite, dünn besetzte Gruppe von Köpfen wandelt dieses übernommene Material in Druck auf die Ausgabeverteilung um.

## Abruf und Eindringen laufen nicht über denselben Schaltkreis

Die Autoren unterscheiden Retrieval-Köpfe, die relevante Belege weiterleiten, von Intrusion-Köpfen, die den unerwünschten Effekt tragen. Beide Gruppen überschneiden sich größtenteils nicht. Das macht das Ergebnis nützlicher als die pauschale Behauptung, Aufmerksamkeit sei verrauscht. Ein System braucht unter Umständen die Mechanik, die Belege nach vorn trägt, profitiert aber zugleich davon, den separaten Pfad zu unterdrücken, der Ablenkungen verstärkt.

Die Studie prüft Kausalität, statt sich nur auf Korrelationen zwischen Aufmerksamkeitsmustern und Fehlern zu verlassen. Wenn die Forscher den letzten Residualzustand eines abgelenkten Durchlaufs durch den entsprechenden Zustand eines sauberen Durchlaufs ersetzen, machen sie 97,6 % des Genauigkeitsverlusts rückgängig. Das ist eine Orakel-Intervention: Sie erfordert einen sauberen zweiten Durchlauf und eignet sich daher nicht als praktische Schutzmaßnahme im Produktivbetrieb. Sie zeigt jedoch, dass der maßgebliche Schaden den Zustand am letzten Token erreicht hat.

Außerdem maskieren sie ausgewählte Intrusion-Köpfe. Dieser Eingriff ist grundsätzlich einsetzbar, weil er keinen sauberen Referenzdurchlauf benötigt. Die Autoren bewerten ihn an zurückgehaltenen Relationen und an mehreren nachgelagerten Aufgaben, darunter HotpotQA, PubMedQA und Rechendatensätze mit ablenkenden Aussagen. Zudem prüfen sie, ob sich die ausgewählten Kopfgruppen auf andere Modelle sowie zwischen Basis- und auf Instruktionen feinabgestimmten Versionen übertragen lassen.

Dieser Schutz ist nicht kostenlos. Wer Attention-Köpfe entfernt, kann zugleich nützliche Berechnungen entfernen, und es kommt darauf an, wie viele Köpfe unterdrückt werden. Das Repository enthält daher Parameterläufe über die Anzahl der Köpfe und den Auswahlschwellenwert sowie Stabilitätstests auf zurückgehaltenen Daten. Ein Universalschalter, der Kontext sicher macht, ist das nicht, sondern eine Methode, um einen engeren Zielkonflikt einzugrenzen.

## Warum dies das Context Engineering verändert

Retrieval-Augmented Generation behandelt Relevanz häufig als Suchproblem. Ein Retriever sortiert Textpassagen nach Relevanz, ein Prompt-Builder wählt aus, wie viele davon aufgenommen werden, und vom Modell wird erwartet, den Rest zu ignorieren. Die neue Arbeit zeigt, warum diese letzte Annahme scheitern kann. Text kann eine Antwort beeinflussen, ohne Belege zu liefern und ohne einen direkten Wettstreit gegen die Wahrheit zu gewinnen.

Damit bleibt die Diagnose „Die Antwort stand irgendwo im Kontext“ unvollständig. Ein langer Prompt kann das richtige Dokument enthalten und dennoch die Genauigkeit senken, weil zusammenhanglose Passagen einen separaten Pfad aktivieren. Die nachgelagerten Tests der Autoren verknüpfen die Schaltkreisanalyse mit Aufgaben, bei denen Modelle Fragen beantworten oder anhand zusätzlicher Aussagen schlussfolgern müssen.

Die Studie setzt auch einer verbreiteten Reaktion auf Kontextfehler Grenzen: das Modell anzuweisen, irrelevante Informationen zu ignorieren. Anweisungen wirken über dasselbe Modell, das den Störfaktor bereits verarbeitet. Ein mechanistischer Eingriff kann prüfen, ob der schädliche Pfad selbst dann aktiv bleibt, wenn das Modell der Anweisung scheinbar folgt.

Es gibt wichtige Grenzen. Bei den Modellen handelt es sich um Open-Weight-Systeme, deren interne Aktivierungen eingesehen und verändert werden können. Die klarsten Schaltkreisanalysen konzentrieren sich auf Modelle, die deutlich kleiner sind als die größten heutigen Spitzenmodelle. Die Faktendatensätze sind kontrolliert aufgebaut, und die Orakel-Wiederherstellung lässt sich in dieser Form nicht einsetzen. Die Arbeit ist ein Preprint und wurde noch nicht im Peer-Review geprüft.

Dennoch sind die Belege ungewöhnlich gut nachprüfbar. Das Repository benennt die Modelle, Datensätze, Skripte, das Verfahren zur Kopfauswahl und die Parameterläufe für die Eingriffe. Andere Forscher können prüfen, ob dieselbe Trennung zwischen Abruf und Eindringen auch in anderen Architekturen, größeren Modellen und realen Produktionsdaten auftritt.

Ein Entwicklerteam könnte eine fehlerhafte Antwort nun beispielhaft in zwei Stufen untersuchen. Zunächst würde es prüfen, ob der Abruf die nötigen Belege geliefert hat. Danach würde es fragen, ob irrelevante Passagen den internen Weg zur Antwort verändert haben. Die zweite Frage ersetzt keine bessere Suche. Sie erklärt, warum eine bessere Suche sowie weniger und sauberere Passagen selbst dann wichtig sein können, wenn das Modell scheinbar in der Lage ist, Störungen zu ignorieren.

Die größere Lehre ist einfach: Kontext ist kein passiver Speicher. Jede zusätzliche Passage wird Teil einer Berechnung. Kukreja und seine Kollegen haben eine Karte für einen Pfad geliefert, über den die falsche Passage Wirkung entfalten kann, ohne jemals eine falsche Antwort zu nennen.

## Quellen

- Dikshant Kukreja, Gautam Gupta, Avni Mittal et al., “The Intrusion Pathway: How Non-Evidential Context Degrades Language Model Performance” — https://arxiv.org/abs/2611.07778
- Dikshant Kukreja et al., code and reproduction guide for “The Intrusion Pathway” — https://github.com/dk4248/the-intrusion-pathway
- TransformerLens contributors, “TransformerLens” — https://github.com/TransformerLensOrg/TransformerLens
- Javier Hernandez et al., relations dataset used for factual-recall experiments — https://github.com/evandez/relations
- Freda Shi et al., “GSM-IC: A Benchmark for Understanding the Effects of Irrelevant Context in Mathematical Reasoning” dataset — https://github.com/google-research-datasets/GSM-IC
