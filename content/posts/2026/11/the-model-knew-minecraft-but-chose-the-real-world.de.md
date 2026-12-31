+++
title = "Das Modell kannte Minecraft, wählte aber die reale Welt"
slug = "das-modell-kannte-minecraft-waehlte-aber-die-reale-welt"
description = "Sechs multimodale Modelle konnten Minecraft benennen und dessen Regeln wiedergeben, antworteten bei unbeschrifteten Screenshots jedoch mit realer Physik. Ein neuer Vergleichstest trennt das Wissen über eine Welt von der Wahl der dort geltenden Regeln."
tags = ["models", "research"]
date = 2026-11-28T04:05:30+01:00
draft = false
+++

Mara platzierte einen Schneeblock neben Lava und wartete. Der weiße Würfel blieb, wo er war, denn in Minecraft schmilzt dieser Block nicht. Sie schickte dem Modell einen Screenshot, ohne das Spiel zu nennen. Die Antwort klang, als gehörten die Pixel zu einer winterlichen Straße: Der Schnee werde schmelzen.

*Die Szenen am Anfang und am Ende dieses Artikels sind Illustrationen; die Personen darin sind erfunden.*

Ein neuer Preprint (Vorabveröffentlichung) nennt dieses Versagen „World Selection“ (Weltwahl). Jianxin Gao, Bohan Chen, Runze Li und Qi Zhang testeten sechs multimodale Sprachmodelle mit 1.240 Fragen, deren Ergebnisse in Spiel-Engines überprüft wurden. Die Modelle konnten die Regeln nennen, die Spiele erkennen und oft angeben, dass sich eine Frage auf das Spiel bezog. Wenn jedoch nur ein Bild zeigte, welche Welt galt, fielen sie häufig auf die Physik der realen Welt zurück.

Diese Lücke ist weit über Spiele hinaus bedeutsam. Modelle bewerten zunehmend generierte Videos, bedienen Software und steuern Agenten in Umgebungen, die anderen Regeln folgen als der Alltag. Ein Vergleichstest (Benchmark), der die Umgebung benennt, misst möglicherweise nur, ob ein Modell deren Regeln kennt. Er erfasst womöglich nicht, ob das Modell diese Regeln auch auswählt, wenn es lediglich eine unbeschriftete Szene sieht.

## Drei Versionen derselben Regel

Die Forscher bauten RuleCraft rund um 155 Regeln aus Minecraft auf. Jede Regel verknüpft eine Szene und eine Handlung mit dem Ergebnis, das ein unveränderter Spielserver erzeugt. Fünfundneunzig Regeln bilden das Hauptset. Sechzig schwierigere Regeln konzentrieren sich auf Vorgänge, die das Spiel nicht simuliert, etwa darauf, dass Wetter ein Bauwerk im Laufe der Zeit verändert.

Jede Regel erscheint in drei Varianten. Eine Textfrage erkundigt sich danach, was in Minecraft geschieht. Eine Bildfrage mit Hinweis zeigt die Szene und nennt das Spiel. Eine bloße Bildfrage zeigt dieselbe Szene, ohne deren Welt zu nennen. Dieser Aufbau trennt drei Schritte, die herkömmliche visuelle Benchmarks oft vermischen: eine Regel zu kennen, eine Szene wahrzunehmen und das Regelsystem auszuwählen, das für sie gilt.

Der Benchmark trennt außerdem Konfliktregeln von konsistenten Regeln. Bei einer Konfliktregel führen Spiel und Realität zu unterschiedlichen Ergebnissen. Ein Block kann schweben, nachdem seine Stütze verschwunden ist, oder Holzbretter bleiben neben einem Lagerfeuer unverändert. Bei einer konsistenten Regel liefern beide Welten dasselbe Ergebnis. Würde ein Modell einfach jede Frage mit Spiellogik beantworten, würden seine Ergebnisse bei diesen Kontrollfragen diese Abkürzung entlarven.

Die sechs Modelle wussten viel über Minecraft. Auf die Frage, aus welchem Spiel ein Bild stammt, nannten sie bei 93 bis 100 % der Bilder Minecraft. Sie konnten die Regeln in Textform beantworten und lagen meist richtig, wenn der Prompt (die Eingabe) das Spiel nannte. Das Versagen trat auf, wenn das Bild allein die Welt bestimmen musste.

## Die Realität wurde zur Voreinstellung

Bei Konfliktregeln im Hauptset steigerte die Nennung von Minecraft die Genauigkeit über die sechs Modelle hinweg um 8,2 bis 19,8 Prozentpunkte. Im schwierigen Set lag der Zuwachs zwischen 33,8 und 52,7 Punkten. Die größten Lücken zeigten sich in passiven Szenen, in denen das Spiel etwas unverändert lässt, während Zeit, Wetter oder Hitze es in der Realität verändern würden.

Die falschen Antworten waren nicht zufällig. Die Modelle wählten das Ergebnis aus der realen Welt. Ihre Gedankengänge beim Schlussfolgern (Reasoning) konnten die passende Minecraft-Regel nennen und dennoch mit alltäglicher Physik enden. Auch ausdrücklich angefordertes Reasoning beseitigte das Muster nicht. Derselbe grundsätzliche Effekt zeigte sich in kleineren Tests mit Terraria und Stardew Valley.

Dies unterscheidet sich von einem einfacheren Konflikt zwischen visueller Wahrnehmung und auswendig gelerntem Wissen. Eine frühere Arbeit von An Vo und Kollegen veränderte vertraute Bildmotive – etwa indem sie einem Adidas-ähnlichen Logo einen vierten Streifen hinzufügte – und stellte fest, dass Vorwissen die Modelle zum erwarteten Bild hinzog. Ihre Modelle erreichten bei Zählaufgaben über sieben Bereiche hinweg im Schnitt 17,05 %, während das Entfernen von Kontexthintergründen die Genauigkeit um 21,09 Punkte verbesserte. Dort löste ein vertrauter Hinweis die falsche Vorannahme aus.

RuleCraft beseitigt diesen direkten Widerspruch. Der Screenshot zeigt Minecraft originalgetreu. Das Modell erkennt Minecraft und kennt dessen Physik. Kein Satz im Prompt liefert eine falsche Regel. Was fehlt, ist die Verknüpfung zwischen der erkannten Szene und den Regeln, die die Antwort bestimmen sollten.

## Ein Satz veränderte, welche Welt galt

Die Forscher testeten einen kleinen Eingriff. Sie fügten eine neutrale Anweisung hinzu, die Minecraft nicht nannte: die Regeln der gezeigten Welt anzuwenden. Dieser Satz schloss einen großen Teil der Lücke. Die Nennung des Spiels schloss den größten Teil davon.

Das Ergebnis ist nützlich, weil es die Ursache des Fehlers eingrenzt. Mehr schrittweises Denken (Chain-of-Thought) half nicht zuverlässig. Ein Prompt, der die Weltwahl ausdrücklich zum Teil der Aufgabe machte, hingegen schon. Das Modell brauchte keine neue Regeldatenbank; es brauchte einen Hinweis, die bereits vorhandenen Regeln zu nutzen.

Die Studie untersuchte zudem zwei offene Modelle von innen. Die Autoren stellten fest, dass das Erkennen des Spiels und die Entscheidung über die Antwort in unterschiedlichen Phasen entstehen. Eine Richtung im Modell, abgeleitet aus dem Unterschied zwischen den Zuständen bei Bildfragen mit Hinweis und bloßen Bildfragen, konnte ein Modell in Richtung Spielantworten lenken, schadete aber zugleich den konsistenten Regeln, sodass sich die ausgewogene Genauigkeit nicht verbesserte. Der Eingriff wirkte eher wie eine pauschale Bevorzugung von Spiellogik als wie eine gezielte Korrektur.

Diese Unterscheidung begrenzt die Aussagekraft des Ergebnisses. RuleCraft deckt drei Videospiele ab, wobei der Großteil der Daten aus Minecraft stammt. Seine Fragen reduzieren Szenen auf Ergebnisse, die sich in der Spiel-Engine überprüfen lassen. Ein Modell, das diese Fragen bewältigt, kann in einem Simulator mit verborgenem Zustand, langen Verläufen oder Handlungen, die die Umgebung verändern, dennoch scheitern. Die Arbeit misst einen Schritt zwischen Wahrnehmung und Handlung, nicht umfassende Spielkompetenz.

## Benchmarks können die Lösung indirekt mitliefern

Frühere Spiele-Benchmarks teilen einem Modell oft mit, welches Spiel es spielt. PhysGame prüft beispielsweise, ob Videomodelle Verstöße gegen physikalischen Alltagsverstand in 880 Gameplay-Clips aus den Bereichen Mechanik, Kinematik, Optik und Materialien erkennen. Der Test ist darauf ausgelegt, Grafik- und Spielfehler aufzuspüren; das Benennen und Einordnen des Spiels gehört dort zur Aufgabe.

RuleCraft stellt eine andere Frage. Wenn der Prompt Minecraft benennt, liefert er genau den Hinweis, den der Benchmark eigentlich prüfen will. Die Arbeit berichtet von Abständen von 40 bis 63 Punkten bei schwierigen passiven Regeln zwischen einer benannten Welt und einem bloßen Bild. Ein hohes Ergebnis unter der benannten Bedingung kann daher Wissen belegen, ohne zu zeigen, dass das Modell dieses Wissen auch auf unbearbeitetes Bildmaterial anwendet.

Das hat Folgen für Evaluierungssysteme, die Modelle als Prüfer einsetzen. Ein System könnte ein generiertes Video begutachten und einen schwebenden Block als physikalisch unmöglich markieren, obwohl dieses Verhalten im jeweiligen Spiel korrekt ist. Derselbe Fehlertyp kann in jeder Umgebung auftreten, deren Regeln von den Standardannahmen des Modells abweichen: in einem Simulator, einer Software-Oberfläche oder einer fiktionalen Welt.

Die Autoren veröffentlichen die Fragen, Engine-Skripte und Modellantworten. Dadurch wird die Unterscheidung überprüfbar statt rein theoretisch. Ein Entwickler kann Text-, benannte Bild- und bloße Bildbedingungen vergleichen, anschließend die neutrale Anweisung zur Weltwahl hinzufügen und beobachten, welcher Teil der Lücke bestehen bleibt.

Mara schickte den Screenshot noch einmal mit einer zusätzlichen Zeile: die Regeln der gezeigten Welt anwenden. Diesmal ließ das Modell den Schneeblock neben der Lava liegen. Die Pixel hatten sich nicht verändert. Der Satz hatte dem Modell mitgeteilt, welche Realität es anwenden sollte.

## Quellen

- Cao, M., Tang, H., Zhao, H., et al. (2024). *PhysGame: Uncovering Physical Commonsense Violations in Gameplay Videos*. https://arxiv.org/abs/2412.01800
- Gao, J., Chen, B., Li, R., & Zhang, Q. (2026). *Multimodal LLMs Know the Game but Assume the Real World*. https://arxiv.org/abs/2611.28745
- Vo, A., Nguyen, K.-N., Taesiri, M. R., Dang, V. T., Nguyen, A. T., & Kim, D. (2025). *Vision Language Models are Biased*. https://arxiv.org/abs/2505.23941
