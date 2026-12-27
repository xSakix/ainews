+++
title = "Das Geschäftsurteil, das sich mit der Frage änderte"
slug = "das-geschaeftsurteil-das-sich-mit-der-frage-aenderte"
description = "Zwei Forscher ließen zwanzig Modelle dieselben Geschäftsfälle in unterschiedlichen Worten beurteilen. Selbst eine Empfehlung, die hundert Wiederholungen standhielt, konnte die Richtung wechseln."
tags = ["research", "business"]
date = 2026-12-27T04:03:37+01:00
draft = false
+++

Ein Abonnement kostet 49 Euro. Jemand muss entscheiden, ob der Preis auf 55 Euro steigen soll. Diese beiden Preise blieben fest, als Forscher die Entscheidung immer wieder an Sprachmodelle schickten. Das Team konnte variieren, wie es die Frage stellte, oder es konnte exakt dieselben Worte absenden und prüfen, was zurückkam. Ein Manager, der einen Chatbot per Klick auf Wiederholen um eine zweite Meinung bittet, tut nur Letzteres.

Michele Grazioli und Giovanni Cugliari von Vedrai machten diese Unterscheidung zum Gegenstand eines vorab registrierten Experiments. Sie wählten acht Entscheidungen aus, wie sie ein Unternehmen einem Berater vorlegen könnte. Eine betraf die Einstellung eines zweiten Vertriebsleiters für 85.000 Euro. Eine andere fragte, ob die Auslagerung eines Bauteils zu 16,50 Euro sinnvoll sei, wenn die Alternative 18 Euro pro Stück koste. Eine dritte legte dem Modell die Umsatzzahlen eines Jahres vor und fragte nach dem folgenden Quartal. Jede verlangte ein Urteil, das mit guten Gründen so oder so ausfallen konnte. So konnten die Forscher Empfehlungen zählen, ohne so tun zu müssen, als wüssten sie, wie hoch der Umsatz im nächsten Quartal tatsächlich ausfallen würde.

## Hundert Antworten auf eine Frage

Zunächst stellt sich die Frage, was hundert Aufrufe überhaupt belegen können. Befürwortet ein Modell die Preiserhöhung bei fast jedem Aufruf, hat das Team etwas Nützliches über die Reproduzierbarkeit dieses Austauschs erfahren. Es kann abschätzen, wie oft ein Kollege mit exakt derselben Anfrage ein zustimmendes Urteil erhält. Wer jedoch eine neue Anfrage formuliert, hat einen weiteren Spielraum. Man kann zuerst den aktuellen Preis nennen, zunächst die geplante Erhöhung beschreiben oder mit einer anderen Aufforderung zur Entscheidung schließen. Alle Zahlen der Kalkulation können dabei unverändert bleiben.

Fünf Systeme außerhalb des Testfelds verfassten unterschiedliche Fassungen der Anfragen. Jedes schrieb zweimal getrennt auf Englisch und auf Italienisch. Ein Skript glich die Zahlen mit den Originalen ab. Ein Bewertungsmodell prüfte, ob eine Umformulierung noch dieselben Informationen enthielt und dasselbe erfragte. Fassungen, die nicht genügten, ließen sich vor der Registrierung neu erzeugen. Das war echter Aufwand: Von den 160 Fassungen für die Geschäftsentscheidungen brauchten 41 einen weiteren Anlauf.

Zwanzig Modelle beantworteten anschließend jede Fassung hundertmal. Die Anfrage traf als einzige Nutzernachricht ein, sodass sich eine Antwort nicht durch frühere Aussagen des Modells im Gesprächsverlauf erklären ließ. Über acht Szenarien und zwei Sprachen ergab das Versuchsdesign 320.000 Aufrufe. Die Autoren zählten zustimmende Urteile getrennt für jede Kombination aus Modell, Szenario und Sprache. Bei der Personalfrage bedeutete Zustimmung eine Einstellung. Bei einer Prognose konnte sie bedeuten, steigende Umsätze zu erwarten. Keine der beiden Einstufungen verbürgte eine richtige Antwort.

## Die Schwankung, die eine Wiederholung übersieht

Selbst wenn die Wortwahl keinen Einfluss hätte, würde die Auswahl der günstigsten und der ungünstigsten Fassung nach dem Blick auf zehn Antwortreihen eine Spanne erzeugen. In einem verrauschten Rennen muss jemand Erster und jemand Letzter werden. Die Autoren schätzten, dass allein das Stichprobenrauschen im Median eine Spanne von dreizehn Prozentpunkten ergeben würde. Der beobachtete Median lag bei neununddreißig. Bei 61 % der Kombinationen aus Modell, Szenario und Sprache überstieg die Schwankung zwischen den Formulierungen das, was das geschätzte Rauschen erklären konnte.

Der aufschlussreichste Vergleich setzte bei Antworten an, die besonders verlässlich wirkten. Die Autoren wählten Fälle aus, in denen bei einer bestimmten Formulierung mindestens 90 % von hundert Aufrufen dasselbe Urteil fällten. Dann prüften sie, was bei den übrigen Umschreibungen desselben Satzes geschah. In 8 % der Fälle kehrte eine andere Fassung die Mehrheit um. Das stabile Original blieb genauso reproduzierbar wie zuvor. Seine scheinbare Verlässlichkeit hatte eine engere Frage beantwortet, als die nutzende Person vielleicht beabsichtigt hatte.

Ein Anbieterwechsel beseitigte den Effekt nicht zwangsläufig. In einer explorativen Analyse wählten die Forscher jene Formulierung aus, die bei einem Modell die meisten zustimmenden Entscheidungen geliefert hatte, und testeten diese Auswahl an den übrigen neunzehn. Im Durchschnitt hob sie deren Zustimmungsrate um acht Prozentpunkte an. Das geschätzte Intervall reichte von fünf bis elf Punkten. Zwei Systeme mussten keinen identischen sprachlichen Geschmack haben, damit eine Formulierung, die bei einem besonders gut wirkte, auch die anderen beeinflusste.

## Was das Experiment offenlässt

Auch die Sprache bot Gelegenheit für einen Fehlschluss. Ein Team, das einen englischen mit einem italienischen Prompt (Eingabe) vergleicht, könnte einen Unterschied der Sprache zuschreiben. Doch jeder Prompt ist zugleich eine ganz bestimmte Art, die Frage in dieser Sprache zu stellen. Als die Forscher Studien simulierten, die nur eine Formulierung pro Sprache auswählten, fanden 70 % scheinbare Spracheffekte bei den meisten Modellen in mindestens zwei Szenarien. Wurden alle Formulierungen einbezogen, traf diese Beschreibung nur auf ein Szenario zu. Das breiter angelegte Experiment ergab keinen systematischen Vorteil für eine Sprache.

Es gibt gute Gründe, die 61 % nicht als Prognose für die nächste Vorstandssitzung zu lesen. Die Forscher wählten offene Fragen aus, nachdem Vorversuche eine Empfindlichkeit gegenüber der Formulierung gezeigt hatten. Andere Modelle beurteilten, ob die Umschreibungen gleichwertig waren, und klassifizierten die Antworten. Kein Mensch bestätigte, dass die Fassungen exakt dieselbe Bedeutung trugen. Eine veränderte Schwerpunktsetzung kann auch für einen menschlichen Berater aufschlussreich sein. Das Experiment misst die Empfindlichkeit gegenüber jenen Varianten, die das Team zuließ. Es zeigt nicht, dass jeder Unterschied irrational oder die vorsichtigere Empfehlung besser war.

Für die Entscheidung über das Abonnement bleibt daraus eine konkrete Unterscheidung. Ein Stapel identischer Empfehlungen zeigt der für den Preis zuständigen Person, wozu ein Berater neigt, wenn er genau mit diesen Worten angesprochen wird. Um zu sehen, wie viel die Worte selbst bewirken, kann der Preis bei 49 Euro bleiben, der Vorschlag bei 55 Euro – und jemand anderes formuliert die Frage.

## Quellen

- Grazioli, M., & Cugliari, G. (2026). *Ask It Differently, Get a Different Verdict*. https://arxiv.org/abs/2612.40778
- Grazioli, M., & Cugliari, G. (2026). *BizVerdicts-320k*. https://doi.org/10.5281/zenodo.25518565
- Grazioli, M., & Cugliari, G. (2026). *Preregistration*. https://osf.io/n42gb/
