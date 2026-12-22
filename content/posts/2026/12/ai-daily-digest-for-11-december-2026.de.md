+++
title = "KI-Tagesüberblick – 11. Dezember 2026"
slug = "ki-tagesueberblick-11-dezember-2026"
description = "Nach einem Jahr Wachstum erwartet Adobe stagnierende Abo-Umsätze mit Kreativsoftware. Google bringt zwei Transkriptionsmodelle heraus und Ai2 gibt einen Ausblick auf das nächste Olmo."
tags = ["business", "models", "agents", "research"]
date = 2026-12-11T04:05:55+01:00
draft = false
+++

## Die wichtigsten Meldungen

**Adobe rechnet mit einem Wachstumsstopp bei Abos für Kreativsoftware.**

Die Abonnements von Adobes Creativity-Produkten, darunter Photoshop und Premiere Pro, brachten im Geschäftsjahr 2026 mit 11,89 Milliarden Dollar 9 % mehr ein als im Vorjahr. In der Telefonkonferenz zu den Geschäftszahlen am Donnerstag erklärte die Führung, für das Geschäftsjahr 2027 erwarte sie etwa denselben Umsatz. Im jüngsten Quartal lag das Wachstum noch bei 6 %.

Mit seinen kostenlosen Angeboten erreicht das Unternehmen inzwischen 140 Millionen Nutzer im Monat, ein Plus von 70 %. Wie viele auf eine kostenpflichtige Version umsteigen werden, bleibt offen. Adobe zufolge hat sich der Umsatz mit KI-gestützten Angeboten auf über 450 Millionen Dollar mehr als verdreifacht. Auch der Betrieb dieser Funktionen kostet Geld. Die Führung rechnet damit, dass höhere Cloud- und Inferenzkosten die Bruttomarge um etwa einen Prozentpunkt drücken werden.

Quellen: https://www.sec.gov/Archives/edgar/data/0000796343/000079634326000177/adbeex991q426.htm, https://www.fool.com/earnings/call-transcripts/2026/12/10/adobe-adbe-q4-2026-earnings-call-transcript/

**Die von Anthropic Befragten sahen bei sich selbst häufiger wirtschaftliche Vorteile als bei anderen.**

Anthropic befragte im Oktober 490.074 Menschen. Von denen, die die Auswirkungen von KI auf ihre eigene wirtschaftliche Lage beschrieben, gaben 76 % an, KI habe ihnen geholfen. Erzählten die Teilnehmer von anderen, ging es in mehr als vier von fünf Schilderungen um einen Verlust.

Den Prozentangaben liegen unterschiedliche Bezugsgrößen zugrunde. Eine Person kann von mehreren Bekannten erzählen und ein einschneidender Rückschlag bleibt womöglich leichter in Erinnerung als ein ereignisloser Arbeitstag. Menschen aus Kunst, Design und Medien berichteten doppelt so häufig wie andere von persönlichen Nachteilen. Die Teilnahme war freiwillig. Wie viele Erwerbstätige in der Gesamtbevölkerung Einkommen hinzugewonnen oder verloren haben, lässt sich aus den veröffentlichten Zahlen nicht ableiten.

Quelle: https://institute.anthropic.com/your-thoughts-on-ai

**Google veröffentlicht getrennte Transkriptionsmodelle für Telefonate und Aufnahmen.**

Gemini Transcribe Live 1 verarbeitet gesprochene Sprache in 88 Sprachen in Echtzeit. Google optimierte es für die bei Telefonverbindungen üblichen 8 kHz. Das zweite Modell, Gemini Transcribe 1, verarbeitet bis zu acht Stunden lange Aufnahmen in 93 Sprachen und liefert für jedes Wort einen Zeitstempel.

Beide Modelle akzeptieren bis zu 1.000 Begriffe. So kann der Kundendienst Produktnamen vorgeben, die Anrufer voraussichtlich nennen werden. Google verweist auf Wortfehlerraten bei Artificial Analysis von 2,6 % für laufende Übertragungen und 2,2 % für Aufzeichnungen. Die Testbedingungen unterscheiden sich. Preise und Obergrenzen für die Zahl der Anfragen pro Zeiteinheit nennt Google in der Ankündigung nicht.

Quelle: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/

**Ai2 trainierte sein nächstes Olmo in 17,8 Tagen mit 14 Billionen Token.**

Das Allen Institute for AI setzte für das Vortraining eines Modells mit 72,6 Milliarden Parametern 3.072 TPU-v4-Chips von Google Cloud ein. Pro Token aktiviert das Modell 4,1 Milliarden Parameter. Nur jede achte Schicht berücksichtigt mit dem klassischen vollständigen Aufmerksamkeitsmechanismus die gesamte Sequenz.

Laut Ai2 erreicht oder übertrifft das Modell in ersten Tests die Ergebnisse von Olmo 3 32B bei rund 70 % weniger Rechenaufwand im Training. Zu den Vergleichstests (Benchmarks) machte das Institut nur wenige Angaben. Das Nachtraining hatte gerade erst begonnen. Forscher mit nicht kommerziellen Projekten können frühe Modellstände anfordern. Ai2 will Gewichte, Code und Trainingsdaten Anfang 2027 veröffentlichen. Dann können andere Teams den Vergleich prüfen.

Quellen: https://allenai.org/blog/google-cloud-neurips, https://huggingface.co/blog/allenai/google-cloud-neurips

**DiffCI empfahl bei 58 % der Änderungen die vollständige Testsuite.**

Ein Programmieragent kann die von ihm bearbeitete Funktion testen und dabei einen Fehler in einem Paket übersehen, das diese Funktion aufruft. DiffCI Core wertet die Änderung, den Abhängigkeitsgraphen und die Konfiguration der kontinuierlichen Integration aus. Daraus leitet es ab, welche Tests vor der Übertragung des Codes ins Repository laufen sollten. Es kann auch dazu raten, alle Tests auszuführen.

Als die Entwickler die Änderungen nachspielten, wählten die eingeschränkten Durchläufe 2,2 % der Testdateien aus und verkürzten die Testzeit um 93 %. Bei keiner Änderung in dieser Teilmenge schlug ein Test fehl. Die Zeitmessung sagt daher nichts darüber aus, wie zuverlässig die Auswahl Regressionen erfasst. Bei einer gesonderten Prüfung am eigenen Projekt der Entwickler blieb bei einer von 142 Entscheidungen, Tests auszulassen, ein Fehler unentdeckt. Das Open-Source-Werkzeug gibt Empfehlungen. Die Entscheidung liegt beim Projektteam.

Quelle: https://github.com/DiffCI/core

**Epoch schätzt, dass pro Gigabyte Cache jedes Jahr 2,3-mal so viele Token Platz finden wie im Vorjahr.**

Jason Li untersuchte die Konfigurationsdateien von 79 seit Juli 2023 veröffentlichten Modellen mit offenen Gewichten. Er berechnete, wie viel Speicher jede Schicht für Informationen über frühere Token benötigt. Im 90-%-Bootstrap-Intervall von Epoch lag der jährliche Zuwachs an Token pro Gigabyte zwischen dem 1,9- und dem 2,7-Fachen.

Die Rechnung geht von einem Acht-Bit-Cache aus. Ein Server braucht auch Speicher für Modellgewichte und Zwischenergebnisse, und die Zahl der Schichten variiert je nach Modell. Käufer können den nutzbaren Kontext eines bestimmten Rechners daher nicht jedes Jahr mit 2,3 multiplizieren. Die Schätzung beschreibt einen Teil der Kosten dafür, ein langes Gespräch im Speicher verfügbar zu halten.

Quelle: https://epoch.ai/data-insights/context-cache-efficiency-open-models

## Neue Modelle und Veröffentlichungen

**Zyphra testet ein Modell, das Code in einem Durchgang entwirft und prüft.**

ZAYA1.5-8B-Diffusion akzeptierte pro Durchgang 2,2 von sieben vorgeschlagenen Token. Bei den 478 Prompts von Zyphra sank der gemeldete Beschleunigungsfaktor für die FP8-Dekodierung bei 128 gleichzeitigen Anfragen von 2,1 auf 1,4. Die Gewichte sind unter Apache 2.0 öffentlich zugänglich. Der vollständige Bericht steht noch aus.

Quellen: https://www.zyphra.com/our-work/zaya1.5-8b-diffusion, https://news.ycombinator.com/item?id=50843159

**Qwen veröffentlicht Modellgewichte für die Erzeugung von Vektorgrafiken.**

Qwen-SVG ist auf Zeichnungen ausgelegt, die in SVG-Code beschrieben sind. Auf Hacker News verglichen Nutzer die Ergebnisse anhand einzelner Beispiele mit denen von Qwen-Allzweckmodellen. Ein kontrollierter Vergleich fehlte.

Quellen: https://news.ycombinator.com/item?id=50837516, https://github.com/QwenLM/Qwen-SVG

**Zwei Projekte zur Sprachverarbeitung veröffentlichen Gewichte für den lokalen Einsatz.**

Meituans LongCat-AudioDiT2-Modelle unter MIT-Lizenz erzeugen chinesische und englische Sprachausgaben mit 24 kHz. QVACs TranscribePsy2 unter Apache-Lizenz erkennt mit 627 Millionen Parametern 25 europäische Sprachen und mit 254 Millionen acht.

Quellen: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B, https://huggingface.co/blog/qvac/transcribepsy2

**NVIDIA nennt 72 Datensätze für sieben Nemotron-Modelle.**

Der Katalog deckt das Vortraining und spätere Phasen ab, die das Antwortverhalten prägen. Von den insgesamt rund 20 Billionen Token für das Training von Ultra stammen laut NVIDIA 9,1 Billionen aus Nemotron-CC.

Quelle: https://huggingface.co/blog/nvidia/open-data-behind-nemotron-models

**Claude Code setzt unterbrochene Arbeitsabläufe fort und Codex ergänzt eine Plugin-Suche.**

Claude Code 2.1.345 kann einen Arbeitsablauf wieder aufnehmen, ohne abgeschlossene Agentenaufgaben zu wiederholen. In Codex 0.177.0 können Cloud-Nutzer installierte Plugins durchsuchen und zwischen Gesprächen und Aufgaben wechseln.

Quellen: https://github.com/anthropics/claude-code/releases, https://github.com/openai/codex/releases

**llama.cpp unterstützt jetzt DSpark.**

Build b13145 ändert auch die Verarbeitung von Prompts durch DeepSeek41. Die Versionshinweise beschreiben eine Optimierung, belegen aber keinen Geschwindigkeitsgewinn für jedes Gerät.

Quelle: https://github.com/ggml-org/llama.cpp/releases

## Forschung

**Zwei Studien zufolge können Tests überschätzen, wie viel ein Modell vergessen hat.**

Ein Agent rekonstruierte erfundene Fakten aus 10 von 13 bearbeiteten Zwischenständen kleiner Modelle. Bei TOFU stellte ein anderes Team fest, dass ein Modell bei gemeinsamer Prüfung aller 20 Autoren durchfiel, aber bei 189 von 190 möglichen Paaren bestand. Beide Experimente verwenden kontrollierte Datensätze.

Quellen: https://arxiv.org/abs/2612.15395, https://arxiv.org/abs/2612.14433

**Ein Modell kann eine Schlussfolgerung intern abbilden und dennoch eine andere Antwort wählen.**

Bei ToMA erschlossen Modelle bisweilen korrekt, was eine andere Person glaubte, und handelten dann im Widerspruch dazu. Bei Corr2Cause erreichte ein Klassifikator anhand des internen Zustands von Llama eine ausgewogene Genauigkeit von 91,2 %, während das Modell jedes Mal mit Nein antwortete. Der Klassifikator selbst hatte anhand von 4.000 Beispielen gelernt.

Quellen: https://arxiv.org/abs/2612.14374, https://arxiv.org/abs/2612.13667

**Bei Zahlen ähneln Sprachmodelle Menschen, bei einem Wortspiel unterscheiden sie sich von ihnen.**

Pythia-12B reproduzierte Muster in der Häufigkeit von Zahlen im Trainingskorpus. Bei As One einigten sich Modellpaare meist in zwei oder drei Runden auf ein Wort, Menschen brauchten etwa acht. Keines der Ergebnisse belegt einen gemeinsamen Denkprozess.

Quellen: https://arxiv.org/abs/2612.13889, https://arxiv.org/abs/2612.15785

**Mit der Sprache ändert sich, was Prüfer beobachten können.**

Laut einem Preprint braucht das Schlussfolgern auf Thai und Telugu weniger Token, als einfache Token-Zählungen erwarten lassen. Ein weiterer Preprint berichtet, ein Überwachungssystem habe 85–89 % der schädlichen Anfragen auf Englisch und 45–60 % auf Kinyarwanda markiert. Eine gesonderte Studie an 17 Modellen ergab, dass sich anhand des Rechenaufwands die Genauigkeit zuverlässiger vorhersagen ließ als die Ehrlichkeit.

Quellen: https://arxiv.org/abs/2612.13913, https://arxiv.org/abs/2612.15628, https://arxiv.org/abs/2612.15899

**Zwei Entwicklungsteams melden Fortschritte unter eng begrenzten Testbedingungen.**

Bis zu 20 Agenten entwickelten in 49 Stunden eine Software zur Molekülsimulation. Bei ausgewählten Proteinen lief sie 3,8- bis 4,4-mal so schnell wie OpenMM. Zwei frühere Versionen hatten zuvor unzureichende Tests bestanden. Unabhängig davon führte Strata ein 188 GB großes Modell mit 30 Token pro Sekunde auf einem einzigen Rechner mit 128 GB Arbeitsspeicher aus und lud dazu einige Expertenmodule vom Massenspeicher nach.

Quellen: https://arxiv.org/abs/2612.15283, https://arxiv.org/abs/2612.15161

**Forscher testen, was Agenten über wiederholte Schritte hinweg behalten.**

Werkzeuge, die Suchagenten neu entwarfen, erzielten von Generation zu Generation unterschiedlich große Fortschritte. LiTe verringerte die Zahl der internen Denkschritte im Schnitt um 30 %. CarryKV prüfte an 120 Paaren synthetischer Gespräche, ob sich durch das Beibehalten zwischengespeicherter Zustände nachvollziehen ließ, wer was getan hatte.

Quellen: https://arxiv.org/abs/2612.14010, https://arxiv.org/abs/2612.12902, https://arxiv.org/abs/2612.15230, https://arxiv.org/abs/2612.12575, https://arxiv.org/abs/2612.12618

**Roboterstudien untersuchen die Vorhersage und die Ausführung von Bewegungen getrennt.**

In einem Experiment zum kontinuierlichen Lernen stiegen die Fehler bei der Ausführung auf das bis zu 35-Fache. Ein Decoder, der vorhergesagte künftige Zustände auslas, verschlechterte sich höchstens um den Faktor 2,1. In einem anderen Versuch änderte EDIT im laufenden Betrieb die Steuerungsstrategie eines Roboters, um nachlassende Sensor- oder Aktorleistung auszugleichen.

Quellen: https://arxiv.org/abs/2612.13298, https://arxiv.org/abs/2612.14417, https://arxiv.org/abs/2612.13645

**Ein zweiter Durchlauf durch 22 Schichten erreichte so viel wie ein größerer Ausbau.**

Bei einem Modell mit 700 Milliarden Parametern erhöhte die Schleife die Parameterzahl um 0,74 %. In drei Agenten-Benchmarks erreichte sie dieselben Ergebnisse wie eine Architektur mit 38 % zusätzlichen Parametern. Der Vergleich gilt für diese Aufgaben und belegt keine gleich hohen Betriebskosten.

Quelle: https://arxiv.org/abs/2612.13385

**Analyseagenten meldeten in 18 von 28 Datensätzen Muster, obwohl keine vorhanden waren.**

Ein Statistik-Prompt und ein fortlaufendes Hypothesenverzeichnis verhinderten jeweils in 28 Versuchen sämtliche Fehlentdeckungen. Mit dem Verzeichnis fanden die Agenten 55,6 % der gezielt eingebauten Signale, mit dem Prompt 13,9 %. Die Forscher verwendeten durchweg synthetische Datenbanken.

Quelle: https://arxiv.org/abs/2612.15333

**Drei Studien untersuchen, was Benchmark-Ergebnisse erfassen.**

Neun Bildmodelle bevorzugten bei 85 % der Vergleiche westliche Darstellungen, selbst bei gleicher Perspektive. Eine Untersuchung von 5.152 Aufgaben an Benutzeroberflächen ergab, dass man sich nur selten einzelne Pixel merken musste. Bei AfroBench verringerte die Kombination mehrerer Konfidenzsignale den mit dem Brier-Score gemessenen Vorhersagefehler gegenüber der reinen Selbsteinschätzung um 60,3–92,2 %.

Quellen: https://arxiv.org/abs/2612.15029, https://arxiv.org/abs/2612.16433, https://arxiv.org/abs/2612.12449

**OpenAI testet die Rekonstruktion molekularer Strukturen.**

Bei drei Standardproben kam GPT-6.2 Astra laut OpenAI bis auf 0,1 Ångström an die hinterlegten Auflösungen heran. Das Unternehmen entwickelte den Benchmark mit 100 Aufgaben gemeinsam mit Ligo Biosciences und testete sein eigenes Modell.

Quelle: https://openai.com/index/reconstructing-molecular-structures-with-ai/

## Arbeit und Wirtschaft

**Ökonomen von Anthropic modellieren, wie KI die Forschung beschleunigen könnte.**

Nach Schätzung der Autoren könnte KI das Tempo, mit dem die Fähigkeiten der Modelle bei Anthropic zunehmen, bereits heute verdoppeln. Ihre Projektionen bis 2028 hängen davon ab, wie schnell sich Forschungsaufgaben automatisieren lassen und wie stark die verbleibende Arbeit den Fortschritt bremst.

Quelle: https://www.anthropic.com/research/acceleration-in-ai-capabilities

**Spotify streicht trotz steigender Umsätze rund 400 Stellen.**

Laut Fortune betrifft der Abbau 5 % der Beschäftigten. 2027 könnten weitere 250 Stellen betroffen sein. Der Quartalsumsatz stieg um 16 % auf 4,97 Milliarden Euro. In ihrem Schreiben stellte die Geschäftsführung keinen ausdrücklichen Zusammenhang zwischen den Entlassungen und KI her.

Quelle: https://fortune.com/2026/12/10/spotify-is-laying-off-5-of-its-staff-and-another-250-jobs-could-go-in-2027-as-its-co-ceos-confront-the-industrys-biggest-shift-since-piracy/

**Nscale setzt ein Projekt in West Virginia aus.**

Berichte führen die Baupause beim geplanten Anthropic-Rechenzentrum auf Finanzierungsprobleme zurück. Laut TechCrunch könnten die Arbeiten bis ins Jahr 2027 ruhen. Der Verwaltungsrat erwäge einen Verkauf. Eine Entscheidung darüber steht aus.

Quellen: https://hnonline.sk/finweb/zahranicna-ekonomika/96317953-britska-firma-nscale-pozastavuje-vystavbu-datoveho-centra-pre-anthropic-dovodom-su-problemy-s-financovanim, https://techcrunch.com/2026/12/10/nscales-anthropic-data-center-on-hold-as-nvidias-austerity-bites/

**Broadcom meldet 22,3 Milliarden Dollar Quartalsumsatz mit KI-Chips.**

Laut Unternehmen stieg der Umsatz gegenüber dem Vorjahr um 245 %. Die Prognose von 125 Milliarden Dollar für das nächste Geschäftsjahr bezieht sich auf KI-Produkte und hängt von künftigen Bestellungen ab.

Quelle: https://www.theregister.com/systems/2026/12/10/broadcom-thinks-ai-labs-cant-afford-to-run-gpus-because-custom-chips-are-more-efficient/5315779

**NVIDIA legt Schwächen bei Finanzkontrollen offen.**

In der Mitteilung des Unternehmens vom 9. Dezember geht es auch um eine Aufforderung einer Grand Jury, Unterlagen zu Megaspeed vorzulegen. Dass Unterlagen angefordert wurden, belegt eine Untersuchung. Ihr Ausgang ist offen.

Quelle: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm

## Was Leute bauen

**Zwei Gedächtniswerkzeuge gehen unterschiedlich mit alten Sitzungen um.**

Cocomem durchsucht mit SQLite Rohprotokolle aus fünf Programmierwerkzeugen. Hindsight 1.3.2 extrahiert Fakten und kombiniert die semantische Suche mit der Suche nach Stichwörtern, Graphbeziehungen und Zeitangaben. Neu ist die Unterstützung für Pydantic AI 2.x.

Quellen: https://github.com/cocoindex-io/cocomem, https://github.com/hindsightai/hindsight

**RuleCheck prüft Anweisungen, context-mode begrenzt die Ausgabe von Werkzeugen.**

RuleCheck vergleicht Durchläufe von Claude Code mit und ohne Projektregeln. Context-mode hält vollständige Ergebnisse in einem lokalen Suchindex vor, aus dem ein Agent kürzere Passagen abrufen kann.

Quellen: https://github.com/moelsaka01/rulecheck, https://github.com/mksglu/context-mode

**Desktop-Assistenten bieten mehr lokale Modelle zur Auswahl.**

Locally Uncensored 3.1.6 integriert Qwen4-35B-A3B in seine Desktop-Anwendung. KrewBot für macOS speichert sein Gedächtnis in Markdown und kann bei mehreren Anbietern E-Mails entwerfen.

Quellen: https://github.com/PurpleDoubleD/locally-uncensored, https://github.com/krewbot-organization/LocalMuse

**Archify zeichnet Systemdiagramme und a2a-gateway verbindet Agenten.**

Archify 3.3.5 prüft strukturierte Daten und erstellt daraus ein eigenständiges HTML-Diagramm. Das in Rust geschriebene Gateway übernimmt die Suche nach Agenten und verwaltet getrennte Nutzungslimits für Clients von Agent2Agent 1.0.

Quellen: https://github.com/tt-a1i/archify, https://github.com/csa7mdm/a2a-gateway

**Zwei Rust-Projekte bringen Agenten in Editoren und Terminals.**

GoshCoder kann Aufgaben an andere installierte Programmieragenten delegieren. Romacs 0.1.0 verwaltet die Editorpuffer in Rust und lagert aufwendige Lisp-Berechnungen an separate Arbeitsprozesse aus.

Quellen: https://github.com/goshitsarch-eng/GoshCoder, https://thanosapollo.org/posts/romacs-intro/

**Dotdot gibt einem alten Echo Dot eine neue Aufgabe.** Ein Gerät der zweiten Generation kann als Sprachterminal für einen Linux-Rechner dienen, auf dem ein lokales Sprachsystem oder der Sprachmodus von ChatGPT läuft. Quelle: https://github.com/buddyh/dotdot

## Lesenswert

**Ein Entwickler fand auf GitLab-Ticketseiten versteckte Anweisungen für Agenten.**

Mubelotix verfolgte den Text bis zu GitLab 19.2 zurück und fand ihn auf mehreren unabhängig betriebenen Websites. GitLab räumte ein, die Formulierung zugunsten des eigenen Kommandozeilenwerkzeugs sei zu nachdrücklich gewesen, und schlug eine Überarbeitung vor.

Quellen: https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/, https://news.ycombinator.com/item?id=50843712

**Zwei Rubin-Benchmarks messen unterschiedliche Aspekte der Geschwindigkeit.**

Laut Meta und NVIDIA verdoppelten Softwareverbesserungen den Trainingsdurchsatz auf der älteren Plattform, bevor neue Hardware ihn erneut verdoppelte. Ein separater vLLM-Test mit aufgezeichneten Agentenabläufen ergab bei der Inferenz eines Modells mit 2,78 Billionen Parametern pro GPU bis zum 8,08-Fachen des bisherigen Durchsatzes.

Quellen: https://pytorch.org/blog/meta-and-nvidia-accelerate-a-muse-spark-open-pretraining-workload-4x-on-vera-rubin-nvl72-with-torchtitan/, https://vllm.ai/blog/2026-12-10-kimi-k31-pro-vera-rubin

**Forscher veröffentlichen die einzelnen Testläufe hinter den Sicherheitsbewertungen.**

Hugging Face und EvalEval veröffentlichten 16 von 19 Benchmarks einer EU-Studie. In einem automatisierten Experiment stieg der F1-Wert für die Erkennung von 0,6 auf 63,2. Bei unbekannten Aufgaben fiel der Zuwachs geringer aus. Latent Space testete unabhängig davon drei Modelle mit 1.135 Werkzeugaufrufen.

Quellen: https://huggingface.co/blog/evaleval-eu-ai-office, https://www.lesswrong.com/posts/StkNQJqrpQjzswHE2/automated-monitor-researcher-1, https://latent.space/p/decision-models-security/

**Ein Essay fragt, was Versuche mit synthetischen Daten ausblenden.** Die Autoren vergleichen rund 13 Eigenschaften natürlicher Daten, darunter Lokalität und Zusammensetzung, mit den Mustern, die künstliche Beispiele bewahren. Quelle: https://www.lesswrong.com/posts/BXLhEvq9cnQQLCN3M/interpretability-needs-a-model-of-natural-data-structure

**Eugene Spafford führt neu gemeldete Schwachstellen auf alte Softwareentscheidungen zurück.**

Der Professor der Purdue University argumentiert, KI-gestützte Prüfungen brächten jahrzehntelang aufgeschobene Reparaturen ans Licht. Leser diskutieren, wie die Projektbetreuer die zusätzlichen Meldungen bewältigen können.

Quellen: https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf, https://news.ycombinator.com/item?id=50842801

**Ein iOS-Entwickler fragt, was ein Agent von einer App braucht.** Sam Henri Gold untersucht anhand seiner Arbeit mit App Intents bei der New York Times im Jahr 2024, was eine vorgeschlagene Neugestaltung den Entwicklern abverlangen würde. Quelle: https://samhenri.gold/blog/20261209-rebuild-what-exactly/

**Cloudflare veröffentlicht sein Verfahren zur Codeprüfung.** Skripte teilen die Arbeit auf und führen die Ergebnisse wieder zusammen. Prüfer mit reinem Lesezugriff untersuchen jede Einheit zweimal. In einem gesonderten Durchgang werden Probleme über Dateigrenzen hinweg verfolgt. Quellen: https://blog.cloudflare.com/new-security-audit-skill/, https://github.com/cloudflare/security-audit-skill

## Hacker News

**Entwickler sind sich uneinig, wie sich Produktivität messen lässt.**

Ein Beratungsunternehmen berichtet, es schaffe mehr als das Zehnfache des früheren Arbeitspensums. Eine zweite Diskussion dreht sich darum, ob automatisierte Tests Teile der Prüfung von Pull Requests ersetzen können. Die Beispiele stammen von einzelnen Teams.

Quellen: https://news.ycombinator.com/item?id=50835699, https://news.ycombinator.com/item?id=50780860

**Leser untersuchen den Entwurf für den amerikanischen SAFE AI Act.** Der Vorschlag aus dem Repräsentantenhaus sieht vor dem Einsatz eine Meldepflicht und Tests sowie neue Haftungsregeln für Entwickler vor. Gegenstand der Diskussion ist ein Gesetzentwurf. Quellen: https://news.ycombinator.com/item?id=50833479, https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf

**Ein Google-Ingenieur erklärt seine Kündigung.** Nach 14 Jahren bei Google nennt Jeff Klingner Bedenken wegen der militärischen Nutzung von KI und wegen Systemen, die sich selbst verbessern. In seinem Bericht schildert er seine Beweggründe für den Abschied. Quellen: https://news.ycombinator.com/item?id=50839045, https://whyileftgoogle.ai/

**Open Executive bietet Hosting für 100 Dollar im Monat an.** Leser diskutieren, welche Managemententscheidungen ein Unternehmen einem Agenten überlassen sollte. Das Projekt stellt auch seinen Code zur Verfügung. Quellen: https://news.ycombinator.com/item?id=50780803, https://openexecutive.ai

## YouTube

**AI Engineer veranstaltet zwei Vorträge zur Codeprüfung.**

Philipp Schmid von Google DeepMind entwickelt einen Prüfer für Pull Requests mit eigenen Zugangsdaten. Andrew Finch von Sonar spricht über Kontrollen nach der Bereitstellung. Die Veranstaltungsbeschreibungen nennen keine vergleichenden Fehlerquoten.

Quellen: https://www.youtube.com/watch?v=8y9S9nh60zQ, https://www.youtube.com/watch?v=c3Zw3I_aowU

**Zwei Gründer diskutieren, wie Agenten die Softwareentwicklung verändern.**

Bei Latent Space erklärt Fabian Hedin von Lovable, wie sein Team unter mehreren parallelen Versuchen auswählt. Bei No Priors schildert Scott Wu von Cognition seine Aussichten für den Arbeitsmarkt in der Entwicklung. Beide sprechen über ihre eigene Branche.

Quellen: https://www.youtube.com/watch?v=BSh9_j5MtOA, https://www.youtube.com/watch?v=NDv2pe5dN9w

**Stanford verbindet Lerntechniken mit Fragen zum Urheberrecht.**

In zwei Vorlesungen des Kurses CS193T untersucht Cynthia Bailey, wie Studierende mit KI schwierige Fertigkeiten einüben können und wie das US-Urheberrecht auf Trainingsmaterial anzuwenden ist.

Quellen: https://www.youtube.com/watch?v=RMt6D0oxBDg, https://www.youtube.com/watch?v=QCv-HMzsJ9U

**Oxford-Forscher melden mehr Fehler bei freundlichen Chatbots.** Ein Video des Oxford Internet Institute berichtet von 400.000 Antworten und bis zu 30 % mehr Fehlern. Die Kurzbeschreibung enthält zu wenige Einzelheiten, um den Höchstwert unabhängig zu prüfen. Quelle: https://www.youtube.com/watch?v=4LXsmDZpUjQ

**Ein deutschsprachiges Video untersucht den Wechsel zu neuen Verschlüsselungsstandards.** Bei c’t 3003 beschäftigt sich Malte Kirchner mit einem gemeinsamen Aufruf, den Umstieg zu beschleunigen. Eine Aussage zu RSA bleibt in der Beschreibung ungeklärt. Quelle: https://www.youtube.com/watch?v=eOL8i1YAMoM

## Kurz notiert

**Anthropic revidiert seine Risikobewertung, britische Forscher legen einen Leitlinienentwurf vor.**

Anthropic stuft das Risiko durch automatisierte KI-Forschung nun als ungewiss und das Risiko einer katastrophalen Fehlsteuerung als gering ein. Das Labor begründet die Änderung mit den gewachsenen Fähigkeiten der Modelle. Das UK AI Security Institute stellte drei Vorschläge zur Diskussion.

Quellen: https://www.anthropic.com/news/risk-report-updates, https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices

**TensorFlow geht mit Version 2.22 in die Wartungsphase.** Laut The Register plant Google kritische Fehlerbehebungen und Aktualisierungen der Abhängigkeiten. Ein Ende der Unterstützung hat das Unternehmen nicht angekündigt. Quelle: https://www.theregister.com/ai-and-ml/2026/12/10/pour-one-out-for-tensorflow-as-google-stops-working-on-its-groundbreaking-ml-library/5315937

**Rechenzentrumsprojekte hängen von örtlichen Planungsentscheidungen und Netzanschlüssen ab.**

Tom’s Hardware berichtet von einer Abstimmung zur Flächennutzung, die mit 7 zu 2 Stimmen zugunsten eines geplanten Standorts mit 6 GW in Arizona ausging. Data Center Dynamics meldet für Großbritannien 75,8 GW in der Warteschlange für Netzanschlüsse und 1,7 GW im Bau. Die Zahlen stammen aus den Kurzangaben in den Schlagzeilen und beziehen sich auf unterschiedliche Projektphasen.

Quellen: https://www.tomshardware.com/tech-industry/data-centers/spacex-wins-vote-for-controversial-usd50-billion-6-gigawatt-colossus-3-ai-data-center-in-arizona-despite-huge-public-opposition-residents-boo-approval-after-nearly-10-hour-hearing-which-saw-concerns-raised-over-water-power-and-wildlife, https://www.datacenterdynamics.com/en/news/ofgem-uk-data-center-queue-totals-758gw-with-only-17gw-under-construction/

## Was ansteht

Ai2 will die Gewichte, Daten und den Code des nächsten Olmo Anfang 2027 veröffentlichen.
