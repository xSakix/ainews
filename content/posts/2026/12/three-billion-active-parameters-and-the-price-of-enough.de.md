+++
title = "Drei Milliarden aktive Parameter: Was kostet gut genug?"
slug = "drei-milliarden-aktive-parameter-was-kostet-gut-genug"
description = "Alibaba hat Qwen4-35B-A3B unter der Lizenz Apache 2.0 veröffentlicht. Das Unternehmen hat seine neue, nur teilweise aktive Architektur so verkleinert, dass das Modell pro Token lediglich drei Milliarden Parameter aktiviert. In Entwicklerforen und unter Nutzern eigener Hardware rückt damit eine praktische Frage an die Stelle des Wettstreits um den ersten Benchmarkplatz: Wie günstig, schnell und kontrollierbar muss ein offenes Modell sein, damit sich ein Cloud-Abo für zweihundert Dollar nicht mehr lohnt?"
tags = ["models", "community", "business"]
date = 2026-12-04T06:00:00+01:00
draft = false
+++

Um halb sechs morgens springt der Heizkörper mit einem Klicken an. Noch bevor das Wasser kocht, fällt das blaue Licht eines Terminalfensters über meinen Schreibtisch. Die Downloadanzeige kriecht über achtzig Gigabyte, neben meinem Knie summt im Leerlauf der Lüfter einer einzelnen handelsüblichen Grafikkarte. Vor zwei Jahren hielt ich mir für den Download von Modellgewichten einen Nachmittag frei und stellte mich auf eine Enttäuschung ein. Heute Morgen sehe ich zu, wie ein dünn besetztes Modell mit fünfunddreißig Milliarden Parametern auf meine Festplatte fließt. Im nächsten Browsertab wartet ungelesen eine Mail zur Cloud-Abrechnung. Zwischen dem, was in ein Rechenzentrum in San Francisco gehört, und dem, was leise auf einem Schreibtisch stehen kann, liegt nur noch eine Quantisierungsdatei.

## Eine verkleinerte Architektur hinter einem irreführenden Namen

Alibaba veröffentlichte Qwen4-35B-A3B am 4. Dezember 2026 als erstes öffentlich zugängliches Modell der Qwen4-Generation mit offenen Gewichten. Auf dem Papier wirkt die zentrale Kennzahl bescheiden. Das Grundmodell hat fünfunddreißig Milliarden Parameter und aktiviert für jedes erzeugte Token nur drei Milliarden. Dabei verarbeitet es Text, Bilder und Videos direkt in einem Kontextfenster von einer Million Token. In Alibabas eigenen Vergleichstests zum Start erreichte das Modell auf DeepSWE 61,8 Punkte. Es lag knapp vor seinem erheblich größeren Vorgänger Qwen3.8-Flash-Next mit 125 Milliarden Parametern. Auf FrontierCode behielt Flash-Next elf Punkte Vorsprung.

Wer die Gewichte zu Hause betreiben will, stößt auf eine handfeste Tatsache, die der Name verschweigt. Zur Architektur gehören auch eine Einbettungstabelle für Bi- und Trigramme mit zwanzig Milliarden Parametern und ein Modul mit zwei Milliarden Parametern zur Vorhersage mehrerer Token. Der vollständige Checkpoint auf Hugging Face umfasst deshalb rund 56,8 Milliarden Parameter in dreiunddreißig Dateien mit zusammen 113,6 Gigabyte. Dieser zusätzliche Speicherbedarf stammt direkt von Qwen3.8-Flash-Next, der Generalprobe für die Architektur von Qwen4.

Schon Wochen vor der Veröffentlichung hatten Entwickler den Aufbau anhand öffentlicher Änderungsvorschläge in OpenVINO, SGLang und Qwen-Code rekonstruiert. Die Commits zeigten vierzig Schichten: dreißig Gated-DeltaNet-Blöcke und zehn Qwen-Sparse-Attention-Schichten. Von 256 auswählbaren Experten bleiben acht neben einem gemeinsamen Experten aktiv. Das ist ein verkleinertes Abbild von Flash-Next mit seinen 512 Experten und zehn aktiven Plätzen. Erste Tester, die die neuen Gewichte mit Unsloth betrieben, berichteten von deutlichen Unterschieden je nach Rechenbudget für das Schlussfolgern. Auf niedriger Stufe ging das Modell forsch zu Werke und änderte Code recht grob. Auf hoher Stufe blieb es schnell, ohne sich wie frühere offene Modelle in Wiederholungen zu verfangen.

## Vergleichstests treffen auf Wartungsfenster

Unabhängige Bewertungen rückten die Neuerscheinung schnell ins Verhältnis. Artificial Analysis vergab auf seinem Intelligence Index bei höchster Reasoning-Stufe 25 Punkte für Qwen4-35B-A3B. Das Modell lieferte 238 Token pro Sekunde, eine Aufgabe kostete im Mittel 55 US-Cent. Zugrunde lagen API-Preise von sechs Cent je Million Eingabe-Token und 36 bis 48 Cent je Million Ausgabe-Token. Die großen proprietären Modelle liegen noch weit voraus. Anthropics Claude Fable 5.2 führt denselben Index mit 65 Punkten an. Eine separate Langzeitauswertung von Sebastian Raschka im Dezember ergab, dass offene Spitzenmodelle bei der Veröffentlichung zwei bis sechs Monate hinter der proprietären Spitze lagen.

Auf Hacker News und Reddit zeigt sich jedoch, wie wenig dieser Abstand für Entwickler zählt, die den Ertrag ihrer Ausgaben messen. Ein Systemadministrator beschrieb, wie er sein monatliches Claude-Abo für zweihundert Dollar kündigte und ein ChatGPT-Abo für zwanzig Dollar abschloss. Mehr als 95 % seiner Routinearbeit an Code und Infrastruktur mit Ansible, Prometheus, VictoriaMetrics, Zabbix und Grafana übernahm Qwen3.8-Flash-Next. Andere Entwickler nutzen Modelle mit offenen Gewichten über OpenRouter und opencode mit 150 bis 300 Token pro Sekunde für Schwachstellenforschung und Aufgaben mit überprüfbarem Ergebnis. Dort zählen Tempo, niedrige Kosten und das Ausbleiben willkürlicher Ablehnungen mehr als die Finesse der Spitzenmodelle.

Produktivsoftware verändert sich langsamer als die Stimmung in den Foren. Ein Infrastrukturentwickler räumte ein, dass er hinter einem LiteLLM-Proxy und einem vLLM-Cluster noch Qwen 3.6 27B betreibe, obwohl er Flash-Next schon Monate zuvor heruntergeladen habe. Ein Wartungsfenster für einen laufenden internen Dienst zu vereinbaren, koste schlicht mehr Aufwand, als die Aktualisierung spare. Skeptiker wandten ein, dass günstigere offene Modelle bei längerfristigen Programmieraufgaben weiterhin unauffällige technische Schulden anhäuften und nicht lieferten, was Spitzenmodelle schon vor sechs Monaten konnten. Selbst Verfechter proprietärer Modelle klangen müde. Einer erzählte, wie er Claude Opus 5.5 angeschrien habe: Es hatte zwanzig doppelte Funktionen zu einer zusammengezogen und dabei stillschweigend ein Dutzend mühsam erarbeiteter Fehlerkorrekturen gelöscht.

## Was bringt es, die Gewichte zu verschenken?

Hinter den technischen Vergleichen bleibt eine wirtschaftliche Frage offen. Lädt ein Entwickler in Europa oder Nordamerika einen Checkpoint unter Apache 2.0 aus Hangzhou herunter und betreibt ihn auf eigener Hardware oder über einen Vermittler, verdient Alibaba an der Inferenz nichts. Auf Reddit spotteten Leser über die Hoffnung, Qwen4 könne kostenpflichtige geschlossene Modelle endlich überflüssig machen. Einer nannte das reines Wunschdenken und bat gleich um den nächsten Zug aus dem Inhalator. Dann kam die nüchternere Frage: Was hat Alibaba eigentlich davon, wenn westliche Firmen seine Gewichte einsetzen, ohne je Alibaba Cloud zu nutzen?

Eine einfache Antwort hatte niemand. Es blieb die pragmatische Beobachtung, dass die Offenheit eines Unternehmens nur so lange Bestand hat, wie sie sich in der Bilanz auszahlt. Die Nutzer beschäftigt die eigene Hardware ohnehin mehr als die Geopolitik. Besitzer handelsüblicher Arbeitsstationen baten Alibaba eindringlich, zukünftige Flash-Versionen nicht so weit aufzublähen, dass sie von Vier-Bit-Quantisierung auf qualitativ schlechtere Zwei-Bit-Kompression wechseln müssten. Jede weitere Milliarde Parameter in den auswählbaren Experten schließt einen weiteren Rechner vom lokalen Betrieb aus. Jede Verbesserung an den N-Gramm-Tabellen oder an der Effizienz des KV-Caches verschafft etwas Luft.

Gegen sieben wurde das Fenster hinter meinem Monitor im Tageslicht grau, und endlich stimmte die Prüfsumme. Ich lud eine quantisierte Version von Qwen4-35B-A3B, stellte die Reasoning-Stufe auf hoch und gab ihm ein verworrenes Refactoring-Skript, das ich seit Dienstag vor mir herschob. Die Token liefen über den Bildschirm, ohne Warnung vor einem Nutzungslimit, ohne 429-Fehler eines vorgeschalteten Proxys und ohne hochzählende Gebührenanzeige in der Ecke. Das klügste Wesen der Welt war es nicht. Beim zweiten Durchgang entdeckte ich noch einen übergangenen Sonderfall. Aber es war schnell, es lief auf meinem Rechner, und für die Arbeit, die an diesem Morgen vor mir lag, genügte es.

## Quellen

Alibaba Qwen Team. Qwen/Qwen4-35B-A3B Model Card. [https://huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)

Artificial Analysis. Qwen4 35B A3B — Intelligence, Performance and Price Analysis. [https://artificialanalysis.ai/models/qwen4-35b-a3b](https://artificialanalysis.ai/models/qwen4-35b-a3b)

BenchLM. LLM Price vs Performance: Best Value AI Models (December 2026). [https://benchlm.ai/llm-price-performance](https://benchlm.ai/llm-price-performance)

Hacker News Community. How Far Behind Are Open-Weight Models?. [https://news.ycombinator.com/item?id=50748168](https://news.ycombinator.com/item?id=50748168)

Kazantsev, Roman. OpenVINO Commit c6574311febd99d46775c0b23e3b0530bb8acf59. [https://github.com/rkazants/openvino/commit/c6574311febd99d46775c0b23e3b0530bb8acf59](https://github.com/rkazants/openvino/commit/c6574311febd99d46775c0b23e3b0530bb8acf59)

OpenVINO Toolkit Contributors. Pull Request 40118. [https://github.com/openvinotoolkit/openvino/pull/40118](https://github.com/openvinotoolkit/openvino/pull/40118)

Plotly Engineering. Two Years of LLM Progress on Data Analysis. [https://plotly.com/blog/llm-progress-data-analysis-2024-2026/](https://plotly.com/blog/llm-progress-data-analysis-2024-2026/)

QwenLM Contributors. Qwen-Code Pull Request 15762. [https://github.com/QwenLM/qwen-code/pull/15762](https://github.com/QwenLM/qwen-code/pull/15762)

Reddit r/LocalLLaMA Community. Apsara Conference: Qwen4 Next Week. [https://www.reddit.com/r/LocalLLaMA/comments/1xif6lf/apsara_conference_qwen4_next_week/](https://www.reddit.com/r/LocalLLaMA/comments/1xif6lf/apsara_conference_qwen4_next_week/)

SGLang AMD Contributors. SGLang AMD Mono Pull Request 227. [https://github.com/sgl-project/sgl-amd-mono/pull/227](https://github.com/sgl-project/sgl-amd-mono/pull/227)
