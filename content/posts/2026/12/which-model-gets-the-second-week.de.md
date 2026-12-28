+++
title = "Welches Modell bekommt die zweite Woche?"
slug = "welches-modell-bekommt-die-zweite-woche"
description = "Jeremy Cai verfolgte, welche neuen Modelle nach ihrer Veröffentlichung seine Programmierarbeit behielten. Seine Protokolle zeigen auch, was mit fertigen Änderungen geschah, als sich seine KI-Ausgabe verdoppelte."
tags = ["tools", "models", "essays"]
date = 2026-12-28T04:06:13+01:00
draft = false
+++

Am 12. November erzeugte ein Modell 87 % der KI-Ausgabe in Jeremy Cais Protokollen. Einen Tag später lag sein Anteil bei 9 %. Opus 5.5 holte in den folgenden Tagen wieder etwas auf. Den größten Anteil seiner Arbeit übernahm es jedoch nie wieder. In einem Wochendiagramm wirkt der Übergang recht allmählich.

Cai verfügte über genügend Aufzeichnungen aus seinen Programmierwerkzeugen, um diesen Übergang Tag für Tag nachzuvollziehen. Er konnte sehen, welches Modell welchen Teil des Textes erzeugte, den seine Werkzeuge aufzeichneten. Zudem konnte er prüfen, welche Änderungen es in seine Projekte schafften. Beide Aufzeichnungen erzählen unterschiedliche Geschichten über einen Entwickler, der gern die neueste Veröffentlichung ausprobiert.

Er begann mit 18 großen Modellen, die zwischen Ende April und Ende November erschienen. Fast jeder Anbieter konnte auf seine Aufmerksamkeit zählen. 17 der 18 Modelle probierte er innerhalb von drei Tagen aus. Ein Entwickler, der einem Neuzugang den Großteil eines Arbeitstages überlässt, könnte ein besseres Werkzeug gefunden haben. Er könnte den Tag aber auch damit verbringen, herauszufinden, was es kann. Nach den ersten paar Sitzungen hat selbst die Person, die die Arbeit erledigt, Mühe, diese beiden Erklärungen auseinanderzuhalten.

## Zurückkehren

Der Unterschied wurde in der zweiten Woche sichtbar. Vier Modelle erledigten in ihrer zweiten Woche mindestens die Hälfte von Cais Arbeit, gemessen an ihrem Anteil an den Ausgabe-Token. Alle vier kamen auch in der vierten Woche noch auf mehr als die Hälfte. Keines der anderen Modelle schaffte das. Eine niedrigere Schwelle erweiterte diese Gruppe nur geringfügig. Gerade einmal fünf Modelle erledigten in ihrer vierten Woche noch mindestens ein Fünftel seiner Arbeit.

Für Cai gab es einen einfachen Unterschied zwischen den beiden Entscheidungen. Etwas Neues auszuprobieren geschah fast automatisch. Zurückzukehren bedeutete, es erneut einem Werkzeug vorzuziehen, das bereits funktionierte. Über alle 18 Modelle hinweg lag die Korrelation zwischen den Anteilen der ersten und der vierten Woche bei 0,45. Wurde stattdessen die zweite Woche herangezogen, stieg sie auf 0,90. Er entdeckte das Muster erst nach dem Blick in die Daten. Eine kleine Stichprobe eines einzelnen begeisterten Nutzers bietet keine Gewähr dafür, dass sie seine nächste Wahl vorhersagt, geschweige denn die eines anderen Entwicklers.

Manche Loyalitätswechsel verschwinden ganz, wenn der Anbieter die Analyseeinheit ist. Neon übernahm in seiner zweiten Woche 18 % seiner Arbeit und in der vierten 42 %. Es musste Hydrogen verdrängen, das sechs Tage zuvor erschienen war. Beide stammten von Google. Für einen Entwickler war das ein Werkzeugwechsel. Für jemanden, der Kunden nach Unternehmen zählt, kam dieselbe Person immer wieder zurück.

Eine deutlich größere Studie verdeutlicht den Unterschied zwischen der Frage, ob jemand überhaupt zurückkehrt, und der, ob ein Modell den Großteil der Arbeit erhält. Malika Aubakirova und ihre Kollegen analysierten eine Nutzung von mehr als 100 Billionen Token über OpenRouter. Einige frühe Nutzergruppen von Gemini 2.5 Pro und Claude 4 Sonnet erwiesen sich als ungewöhnlich beständig. Etwa vier von zehn nutzten diese Modelle fünf Monate später noch immer. Wer einmal zurückkehrte, konnte bereits zur Nutzerbindung zählen, selbst wenn fast jede Aufgabe woandershin ging. Cais Messgröße würde den Verlust dieser Arbeit erfassen.

## Was sich mit dem Modell änderte

In acht der zehn Wochen, in denen sich Cais meistgenutztes Modell änderte, wechselte auch seine meistgenutzte Programmieranwendung. Hydrogen und Neon nutzte er fast ausschließlich über Antigravity. Der Großteil seiner Ausgabe mit Opus 5.5 entstand über Claude Code. Die Anwendung bestimmt, auf welche Agenten, Voreinstellungen und Grenzen der Entwickler stößt. Die Protokolle zeigen, welche Kombination er wählte. Sie können jedoch nicht sagen, wie viel seiner Vorliebe dem zugrunde liegenden Modell galt.

Die Entwicklerumfrage 2026 von Stack Overflow liefert einen Grund, diese Unterscheidung ernst zu nehmen. Programmierassistenten und Agenten waren der am häufigsten genannte Einsatzzweck für KI, noch vor allgemeinen Chatbots. Für einen Entwickler, der Stunden in einer Programmieranwendung verbringt, betrifft ein Wechsel die Umgebung, in der eine Aufgabe vergeben und überprüft wird. Cai beschreibt den Aufwand damit, dass man von vorn lernen müsse, wo ein Modell zu Abkürzungen neigt und wie viel Erklärung eine Aufgabe erfordert.

Ein Vergleich erlaubte es ihm, einen Wechsel über den Punkt hinaus zu verfolgen, an dem das Modell mit dem Schreiben fertig war. Er zählte die fünf Wochen vor seinem Wechsel zu Gemini 4 und die fünf Wochen danach. Die Zahl der Ausgabe-Token stieg um 102 %. Die Zahl der Commits sank um 12 %. Die Zahl der von ihm zusammengeführten Pull-Requests stieg von 567 auf 569.

Diese Gesamtzahlen belegen nicht, dass die Modelle gleich produktiv waren. Zwei zusammengeführte Änderungen können für sehr unterschiedliche Arbeitsmengen stehen. In einer Woche führte Cai 413 Pull-Requests zusammen, in einer anderen zwei. Die Arbeit selbst könnte schwieriger geworden sein, und die Werkzeuge zählen Token möglicherweise unterschiedlich. Was ihn überraschte, war, dass er den Anstieg der Aktivität gesehen hatte, ohne zu bemerken, wie wenig sich die Zahl der angenommenen Änderungen bewegt hatte.

Seine frühen Aufzeichnungen weisen zudem Lücken auf. Mai und Juni zusammen trugen weniger protokollierte Aktivität bei als sein arbeitsreichster Tag im November. Einige frühere Sitzungen in Claude Code und in der Cloud fehlen. Lässt man GPT-5.5 weg, dessen Anteil dadurch überzeichnet sein könnte, schwächt sich die Korrelation leicht ab. Die zweite Woche bildet die vierte jedoch weiterhin deutlich genauer ab als die erste.

Am Ende seiner Auswertung hatte Cai ein weiteres vielversprechendes neues Modell vor sich. Opus 5.6 hatte in seinen ersten fünf Tagen bereits 70 % seiner Ausgabe erzeugt. Wenige Wochen zuvor hatte DeepSeek V4.1 Flash in seiner ersten Woche 61 % erreicht. In der dritten Woche nutzte er es nicht mehr. Die Protokolle für Opus hatten den Teil der Geschichte, der die beiden unterschied, noch nicht erreicht.

## Quellen

- Aubakirova, M., Atallah, A., Clark, C., Summerville, J., & Midha, A. (2026). *State of AI: An Empirical 100 Trillion Token Study with OpenRouter*. https://arxiv.org/abs/2601.10088
- Cai, J. (2026). *New Model Decay*. https://jeremycai.com/writing/new-model-decay
- Stack Overflow (2026). *Developer Survey: AI*. https://survey.stackoverflow.co/2026/ai
