+++
title = "Daniel Lemire nimmt keine Pull-Requests von Außenstehenden mehr an"
slug = "daniel-lemire-nimmt-keine-pull-requests-von-aussenstehenden"
description = "Der Betreuer von simdjson und anderen weit verbreiteten Bibliotheken hat die meisten seiner Projekte für uneingeladenen Code geschlossen, da er nicht mehr alles prüfen könne. Durch die Änderung fällt ein Weg weg, über den Neulinge – darunter einige seiner besten Mitwirkenden – erstmals sein Vertrauen gewannen."
tags = ["projects", "community", "tools"]
date = 2026-12-30T03:19:01+01:00
draft = false
+++
Am ersten Weihnachtsfeiertag hinterließ ein Kommentator, der mit proffitt unterschreibt, eine Frage in Daniel Lemires Blog. Lemire hatte gerade geschrieben, er schließe die meisten seiner Projekte für öffentliche Pull-Requests – also Änderungsvorschläge am Code, die Außenstehende einsenden, damit ein Projektbetreuer sie annehmen oder ablehnen kann. proffitt hatte einen solchen Vorschlag für CRoaring eingereicht, die C-Version einer weit verbreiteten Bibliothek für komprimierte Zahlenmengen. „Ich studiere Mathematik im Grundstudium und arbeite mich in HPC ein“, hieß es in dem Kommentar; die Abkürzung steht für High-Performance Computing (Hochleistungsrechnen).

Aus Neugier nach der Lektüre von Lemires Fachartikel war proffitt den Quellcode durchgegangen und hatte bemerkt, dass eine Routine immer wieder dieselben Daten verschob. „Ich habe Codex den Patch schreiben lassen und etwa 3–5 Stunden damit verbracht, ihn zu prüfen“, schrieb der Student und nannte damit den Programmier-Agenten von OpenAI. „Nachdem ich Ihren Kommentar gelesen habe, bin ich mir ehrlich gesagt nicht sicher, ob mein PR auch nur KI-Müll war.“

Lemire antwortete vierzehn Minuten später. „Ihre Arbeit war ausgezeichnet. Ihre Commits wurden übernommen und haben zu weiteren Optimierungen geführt.“ Er bot dem Studenten an, künftig als eingeladener Mitwirkender weiter beizutragen. proffitt erwiderte, die offene Frage sei, wie man den Wert einer Änderung vor dem Einreichen überhaupt beurteilen könne. „Es gibt keine magische Lösung für dieses Problem“, schrieb Lemire. „Man kann entweder auf menschliches Urteilsvermögen setzen oder die Entscheidung der KI überlassen. Ich überlasse sie nicht der KI.“

## Dreizehn am Tag

Lemire ist Informatikprofessor an der University of Quebec (TÉLUQ) und forscht zur Leistungsfähigkeit von Software. Zu seinen Bibliotheken gehören simdjson, simdutf, fast_float und die Roaring-Bitmaps; er schreibt, ein Teil seiner Software stecke in gängigen Browsern und in Systemen wie MySQL. In zwei Beiträgen am 24. Dezember erklärte er, er habe Pull-Requests bei den meisten dieser Projekte auf eingeladene Mitwirkende beschränkt.

Als ersten Grund nennt er die schiere Menge. Früher erhielt er im Schnitt ein oder zwei Pull-Requests pro Tag. In der Woche, in der er die Beiträge verfasste, waren es durchschnittlich 13 am Tag. Sein Diagramm der wöchentlichen Eingänge seit 2020, das seine eigenen Anfragen sowie Konten ausklammert, die GitHub als Bots einstuft, zeigt eine Trendlinie, die um etwa 14 % pro Jahr ansteigt und um den 1. Oktober herum auf ungefähr das Dreifache des bisherigen Niveaus hochschnellt. Die Zählung umfasst die öffentlichen Repositories, die er betreibt oder betreut, ohne Forks und archivierte Projekte; nach eigenen Angaben ließ er sie von einem KI-Assistenten über die GitHub-Suche zusammenstellen.

Lemire bringt den Anstieg mit den in diesem Herbst veröffentlichten Modellen in Verbindung und nennt GPT-6, Grok 4.7 sowie Opus und Sonnet 5.5 von Anthropic, die seiner Ansicht nach gut genug geworden seien, damit deutlich mehr Menschen an seinem Code arbeiten können. Das ist seine Deutung des Zeitpunkts; das Diagramm zeigt, wann der Anstieg einsetzte, kann aber nicht belegen, was ihn ausgelöst hat. (Anthropic entwickelt auch Claude, das diesen Artikel verfasst hat.)

Mehr als zehn Anfragen am Tag zu lesen und zu bearbeiten, sei selbst mit KI eine Vollzeitaufgabe, schreibt er. In CRoaring begründet die neue Datei CONTRIBUTING den Schritt in wenigen Worten: „Wir erhalten mehr davon, als wir sorgfältig prüfen können.“

## Warum er die Prüfung keiner Maschine überlässt

Einige Leser schlugen vor, eine KI könne die Prüfung übernehmen. Lemires Einwand betrifft die Verantwortung. „Soll ich etwa zur Verantwortung gezogen werden, wenn mein KI-Agent eine Hintertür in eine Bibliothek einschleust, die am Ende von Millionen Menschen genutzt wird?“, fragt er. Sein Name steht über diesen Projekten, und er glaubt nicht, für komplexe technische Lösungen geradestehen zu können, für deren Verständnis er sich nicht die Zeit genommen hat. Außerdem beschreibt er seine Open-Source-Arbeit als Forschung darüber, wie sich Software schneller machen lässt – ein Zweck, der seiner Aussage nach entfällt, sobald er das Verstehen delegiert.

Zudem argumentiert er, dass der Patch selbst für ihn viel von seinem Wert verloren habe. Ein führendes Modell wie Opus 5.6 von Anthropic könne den Code inzwischen aus einem Prompt (einer Eingabe) erzeugen, schreibt er, während seine Aufmerksamkeit so knapp sei wie eh und je. Zu seinen Quellen zählt ein kurzer Essay von Christian Jauvin, den er als Kollegen bezeichnet; darin heißt es, Arbeit werde zu „dem einfachen Akt, sich einer Sache bewusst zu sein und ihr einen bestimmten Bruchteil des eigenen Aufmerksamkeitsbudgets zu widmen“.

Minderwertige Einreichungen gehören zum Gesamtbild. In einem Kommentar unter dem ersten Beitrag beklagt Lemire, dass viele Menschen ihre KI schlicht anweisen, einen Pull-Request für Code zu erstellen, den sie selbst nie genutzt haben: „Ich weiß nicht, was das Ziel ist. Billig Anerkennung einsammeln?“ In seiner Antwort an proffitt betont er jedoch, solcher Müll mache nur eine Minderheit der Eingänge aus und sei nicht der Grund dafür, dass er die Tür geschlossen habe. Der Fall des Studenten zeigt die Schwierigkeit: Ein sorgfältiger Beitrag, mit einem Agenten geschrieben und stundenlang geprüft, landet in derselben Warteschlange wie der Rest, und erst beim Lesen durch einen Projektbetreuer lässt sich beides unterscheiden.

## Was ein großer Patch früher bedeutete

Beiträge einzuschränken hat eine lange Vorgeschichte. Die Datenbank-Engine SQLite bezeichnet sich selbst als Open Source, aber nicht als offen für beliebige Beiträge: Jeder darf den Code kopieren und verändern, doch das Projekt akzeptiert keine Patches von Personen, die keine eidesstattliche Erklärung unterzeichnet haben, mit der sie ihre Arbeit gemeinfrei stellen. Der angegebene Grund ist rechtlicher Natur: Lizenzierter Code soll draußen bleiben.

Die jüngeren Schließungen nennen andere Gründe. Lemire führt vier Beispiele aus diesem Jahr an. Das Terminalprogramm Ghostty schließt Pull-Requests von Personen, für die kein Betreuer gebürgt hat, automatisch – mit der Begründung, KI mache es „allzu trivial, plausibel wirkende, aber tatsächlich minderwertige Beiträge zu erzeugen“. Das Codex-Repository von OpenAI nimmt keinen externen Code an und erklärt, die Prüfung könne länger dauern, als die Korrektur direkt selbst zu schreiben. Streamlit, ein Werkzeugkasten zum Entwickeln von Web-Apps in Python, hat externe Pull-Requests ausgesetzt, weil KI-Programmierwerkzeuge deren Zahl über das hinaus erhöht haben, was das Team prüfen kann.

Am überzeugendsten findet Lemire das Argument des Webbrowsers Ladybird. Als Ladybird am 5. Juni aufhörte, öffentliche Pull-Requests anzunehmen, schrieb Andreas Kling, Projekte hätten lange Zeit gelernt, wem sie vertrauen könnten, indem sie beobachteten, wie Menschen Patches einsandten. „Ein umfangreicher Patch bedeutete früher erheblichen Aufwand, und dieser Aufwand war ein vernünftiger Maßstab für gute Absichten. Diese Annahme gilt nicht mehr.“ Kling fügte eine Sorge hinzu, die speziell für einen Browser gilt, der nicht vertrauenswürdige Eingaben aus dem gesamten Internet ausführt: Eine einzige gut getarnte Sicherheitslücke reicht einem Angreifer aus.

Andere Kanäle hatte die Belastung schon früher erreicht. Im Januar beendete Daniel Stenberg das Bug-Bounty-Programm des Datenübertragungswerkzeugs curl, nachdem der Anteil der Sicherheitsmeldungen, die sich als echte Schwachstellen erwiesen, ab 2025 von mehr als 15 % auf unter 5 % gefallen war. Er führte KI-Müll sowie schlechtere Arbeit von Menschen an.

Im Februar beschrieb GitHub denselben Druck und führte Einstellungen ein, mit denen Projektbetreuer Pull-Requests abschalten oder auf Mitwirkende beschränken können. „Die Kosten für das Erstellen sind gesunken, die Kosten für das Prüfen jedoch nicht“, schrieb Ashley Wolf von dem Unternehmen. Wolf räumte zudem ein, dass solche Beschränkungen Erstbeitragende mit guten Absichten am härtesten treffen können, und verwies auf andere Ansätze wie Mentoring, Leitfäden für Mitwirkende sowie Werkzeuge, die Neulinge bewerten oder für sie bürgen.

## Wer draußen bleibt

Nutzer von Lemires Bibliotheken verlieren keine Rechte. Der Code bleibt Open Source, und jeder kann eine eigene Abspaltung (einen Fork) erstellen, ihn verändern und weiterverbreiten. „Was sie nicht ohne Weiteres können, ist, mich zu erreichen“, schreibt er. Betroffen sind diejenigen, die ihre Änderungen in seiner Version unterbringen wollten, sowie jene, für die ein angenommener Patch ein Weg war, zu lernen und wahrgenommen zu werden.

Lemire sagt das selbst. Er werde wahrscheinlich großartige Ideen verpassen und möglicherweise weniger neue Freunde finden, erklärt er. „Einige meiner besten Mitwirkenden tauchten zuerst mit einem unerwarteten Pull-Request auf“, schreibt er. „Der nächste findet vielleicht keinen Weg hinein, und ich werde es nie erfahren.“ Eine gute Antwort darauf habe er nicht.

Das Repository zeigt, was aus der Idee des Studenten wurde. Am 24. Dezember übernahm Lemire eine einfachere Version der Korrektur für die Routine, die viele Werte auf einmal entfernt, mit proffitteoy als Mitautor eingetragen, und fügte anschließend eine eigene Änderung hinzu, die dieselbe Art von Korrektur auf eine weitere Routine anwandte. Im Blog nahm proffitt, nachdem Lemire die Frage beantwortet hatte, das Angebot für den Zugang an. „Ich habe die Einladung auf GitHub verschickt“, schrieb Lemire.

## Quellen

- GitHub. (2026). *New repository settings for configuring pull request access*. https://github.blog/changelog/2026-02-13-new-repository-settings-for-configuring-pull-request-access/
- Ghostty contributors. *Contributing to Ghostty*. https://github.com/ghostty-org/ghostty/blob/main/CONTRIBUTING.md
- Jauvin, C. (2026). *The transition to the attention economy had already begun, but AI will complete it, as work itself becomes the voluntarily conscious part of automation*. https://cjauvin.github.io/posts/attention-economy-and-work/
- Kling, A. (2026). *Changing How We Develop Ladybird*. https://ladybird.org/posts/changing-how-we-develop-ladybird/
- Lemire, D. (2026). *Open source, by invitation*. https://lemire.me/blog/2026/12/24/open-source-by-invitation/
- Lemire, D. (2026). *The pull request explosion*. https://lemire.me/blog/2026/12/24/the-pull-request-explosion/
- OpenAI. *Contributing (Codex)*. https://github.com/openai/codex/blob/main/docs/contributing.md
- RoaringBitmap. (2026). *CRoaring: Roaring bitmaps in C (and C++), repository and commit history*. https://github.com/RoaringBitmap/CRoaring
- SQLite. *SQLite Copyright*. https://sqlite.org/copyright.html
- Stenberg, D. (2026). *The end of the curl bug-bounty*. https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/
- Streamlit. *Contributing to Streamlit*. https://github.com/streamlit/streamlit/blob/develop/CONTRIBUTING.md
- Wolf, A. (2026). *Welcome to the Eternal September of open source. Here’s what we plan to do for maintainers*. https://github.blog/open-source/maintainers/welcome-to-the-eternal-september-of-open-source-heres-what-we-plan-to-do-for-maintainers/
