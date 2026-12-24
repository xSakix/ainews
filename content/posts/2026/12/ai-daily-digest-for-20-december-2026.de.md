+++
title = "KI-Tagesüberblick – 20. Dezember 2026"
slug = "ki-tagesueberblick-20-dezember-2026"
description = "Die New York Fed misst eine Kluft bei den Erwartungen von Beschäftigten, Forscher der BIZ verfolgen KI-Schulden zurück, und ein Modell zur Vogelbestimmung läuft auf dem Smartphone."
tags = ["business", "models", "research", "projects"]
date = 2026-12-20T03:57:43+01:00
draft = false
+++

Beschäftigte, die früher ähnlich einschätzten, wie wahrscheinlich ein Jobverlust ist, sehen heute unterschiedliche Risiken. Dieser Wandel zeigt sich in einer Umfrage der New York Fed, lange bevor sich sagen lässt, welche einzelnen Arbeitsplätze KI tatsächlich verdrängt hat.

## Die wichtigsten Meldungen

**US-Beschäftigte in stärker von KI betroffenen Berufen schätzen ihr Entlassungsrisiko fast drei Prozentpunkte höher ein.**

Forscher der New York Fed verknüpften eine monatliche Befragung von Beschäftigten mit einem Index der Aufgaben, die KI im jeweiligen Beruf beschleunigen könnte. Vor 2024 gaben Beschäftigte über und unter dem Median der Betroffenheit ähnliche Antworten auf die Frage, ob sie im kommenden Jahr ihren Arbeitsplatz verlieren könnten. Bis Juni 2026 schätzte die stärker betroffene Gruppe diese Wahrscheinlichkeit fast drei Prozentpunkte höher ein – ein relativer Unterschied von 28 %.

Die Umfrage lief von Januar 2013 bis Juni 2026. Die Kluft zeigte sich besonders deutlich bei Hochschulabsolventen und Besserverdienenden. Die Verteilung der Betroffenheit auf die Berufe blieb weitgehend stabil. Verändert hat sich die Erwartung, welche die Beschäftigten angaben. Die Umfrage zeigt nicht, ob ein Arbeitgeber ein Werkzeug eingeführt oder eine Stelle gestrichen hat.

Quelle: https://libertystreeteconomics.newyorkfed.org/2026/12/ai-exposure-and-the-rise-of-labor-market-pessimism/

**BIZ-Forscher ordnen 18 % der KI-bezogenen Schulden Versicherern zu.**

Wer hält die Schulden hinter einem neuen Rechenzentrum? Forscher der Bank für Internationalen Zahlungsausgleich (BIZ) schätzen, dass Banken und Private-Credit-Fonds zusammen rund 30 % der KI-bezogenen Schulden halten, Versicherer 18 % und Investmentfonds 16 %. Mehr als ein Sechstel ließ sich keinem identifizierbaren Halter zuordnen. Diese Lücke ist wichtig, wenn man abschätzen will, wo ein Verlust anfallen würde.

US-Lebensversicherer kaufen Wertpapiere, die durch Mietverträge großer Technologieunternehmen für Rechenzentren besichert sind. Diese Papiere können höhere Renditen abwerfen als die Unternehmensanleihen der Mieter, unterliegen dabei aber derselben niedrigen Eigenkapitalanforderung wie andere hoch bewertete Schuldtitel. Die Autoren schätzen für historische Stressszenarien zunächst moderate Verluste in der Versicherungsbranche, wobei bei einzelnen Unternehmen größere Verluste möglich seien. Die Schätzungen stammen von den Autoren selbst.

Quelle: https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk

**Ein kleines Modell aus einer Vogelbestimmungs-App übertraf sein Lehrermodell bei Naturfotos.**

John Lian wollte Hunderte Vögel in seiner Fotobibliothek bestimmen, ohne jedes Bild an eine kostenpflichtige API zu schicken. Sein Modell WingCLIP-0.3 hat 38,7 Millionen Parameter und läuft im Browser oder auf einem iPhone. In seinem Test mit der NABirds-Sammlung der Cornell University setzte es die richtige Art in 86,8 % der Fälle auf Platz eins, verglichen mit 86,3 % bei seinem Lehrermodell BioCLIP-2 mit 304 Millionen Parametern.

Beide Modelle mussten unter 11.167 Arten wählen, obwohl die Testbilder nur 401 nordamerikanische Arten zeigten. Lian trainierte rund dreißig GPU-Stunden lang auf separaten Bildern von iNaturalist. Die Genauigkeit der ursprünglichen kostenpflichtigen API maß er nicht, und proprietäre Modelle zur Vogelbestimmung waren nicht Teil seines Vergleichs. Die veröffentlichten Gewichte stehen unter einer nichtkommerziellen Lizenz.

Quelle: https://johnlian.net/posts/wingdex/

**Prime Intellect veröffentlicht Gewichte für ein Modell, das 13 Milliarden seiner 284 Milliarden Parameter aktiviert.**

INTELLECT-4 baut auf einem DeepSeek-Modell auf. Prime Intellect meldet mehr als fünf Millionen Trainingsdurchläufe in neuneinhalb Tagen auf 456 B200-GPUs. In der eigenen DeepSWE-Trainingsbewertung stieg die Erfolgsquote beim ersten Versuch auf maximaler Reasoning-Stufe von 38,0 % auf 56,6 %. Am Ende übertraf selbst die niedrigere Reasoning-Stufe den anfänglichen Wert der höchsten Stufe und verbrauchte dabei ein Drittel weniger Token.

Das Textmodell verarbeitet eine Million Token Kontext. Für den veröffentlichten Vergleich kam je nach Agent unterschiedliche Software zum Einsatz, und pro Tabellenzelle wurde jeweils der höhere Wert aus früher veröffentlichten und neu gemessenen Ergebnissen übernommen. Die Kostenschätzungen stammen aus einer Formel. Wer ein Modell für eine bestehende Anwendung auswählt, erhält damit zwar Gewichte zum Testen, aber keinen kontrollierten Kostenvergleich für die eigene Arbeitslast.

Quellen: https://www.primeintellect.ai/blog/intellect-4, https://huggingface.co/PrimeIntellect/INTELLECT-4

**Der stärkste Spiele-Agent von Epoch gewann 15 von 90 Durchläufen und blieb hinter einem menschlichen Spitzenspieler zurück.**

Epoch AI ließ drei Modelle den Dread Mode in Slay the Spire 2 über dieselbe Steuerung spielen, die auch Menschen nutzen. GPT-6.3 Astra gewann 16,67 % seiner Durchläufe, das Modell von Google 6,67 % und das von Anthropic keinen einzigen. Die durchschnittliche menschliche Gewinnquote in den Daten lag bei 6,10 %. Ein Streamer, dessen Partien die Forscher auswerteten, gewann 23 von 66 Spielen, also 34,85 %.

Jedes Modell trat für jeden von sechs Charakteren unter denselben fünfzehn zufälligen Startbedingungen an. Menschliche Durchläufe nutzten diesen festen Satz nicht, und wiederholte Versuche desselben Spielers sind nicht unabhängig voneinander. Ein Bedienfehler an der Oberfläche kann den Durchlauf eines Modells ebenfalls beenden. Die Zahlen beschreiben Siege unter den getesteten Bedingungen in einer sich verändernden Beta-Version des Spiels.

Quelle: https://epoch.ai/data-insights/slay-the-spire-2-dread-mode

**Meta veröffentlicht Gewichte für Modelle, die aus Sprache in mehreren Strömen lernen.**

GSLM2 kombiniert ein gesprochenes Sprachmodell mit dem Encoder SpidR 2.0. Der Encoder wandelt Audio in diskrete Einheiten auf verschiedenen Abstraktionsebenen um. Ein gemeinsames Modell lernt, wie sich diese Ströme zusammen entwickeln. Die Arbeit umfasst Modelle von 90 Millionen bis 6,5 Milliarden Parametern und beinhaltet Training mit bis zu sechs Millionen Stunden Sprache.

Die Studie erschien am 31. Oktober. Neu im Dezember ist der Zugang zu den Gewichten unter einer nichtkommerziellen Lizenz. Die Forscher berichten von Fortschritten bei drei sprachwissenschaftlichen Aufgaben. Diese prüfen, was ein Modell aus Sprache lernt; sie zeigen nicht, wie ein im Einsatz befindlicher Sprachassistent ein Gespräch führen würde.

Quellen: https://huggingface.co/facebook/gslm2-6.5b, https://arxiv.org/abs/2611.01143

## Neue Modelle und Veröffentlichungen

**IBMs Granite Switch kann das Gespräch bewerten, das es gerade gelesen hat.** Die Vorschauversion vereint ein Basismodell mit 8 Milliarden Parametern, einen Sicherheitsadapter und elf Sonden (Probes) in einem Checkpoint mit rund 9,6 Milliarden Parametern. Beim Moduswechsel lässt sich der Gesprächs-Cache weiterverwenden. IBM nennt auf der Modellkarte keine Benchmark-Werte (Vergleichstests) und empfiehlt Tests auf Anwendungsebene.

Quelle: https://huggingface.co/ibm-granite/granite-switch-4.2-preview

**Lokale Laufzeitumgebungen erweitern die Unterstützung für die Dezember-Modelle.** Ollama 0.40.25 ergänzt NemoChonk auf MLX sowie Muse Glimmer 1.5. LM Studio 1.2.7 unterstützt nun Glimmer sowie Reasoning und Werkzeugaufrufe für DeepSeek V4.1. Die Beta-Version von Unsloth bietet neben der Unterstützung für die neuen Modellfamilien auch lokales GRPO-Training. Die Angabe von 64 GB für DeepSeek zählt Arbeits- und Grafikspeicher zusammen.

Quellen: https://github.com/ollama/ollama/releases/tag/v0.40.25, https://lmstudio.ai/changelog, https://github.com/unslothai/unsloth/releases/tag/v0.1.939-beta

**llama.cpp fasst Experten-Operationen auf Vulkan zusammen.** Der Autor von Build b13522 meldet auf einer RTX 5090 im geometrischen Mittel einen Geschwindigkeitsgewinn von 5,6 % bei der Ausgabe über acht Mixture-of-Experts-Modelle hinweg. Die Prompt-Verarbeitung blieb innerhalb des Messrauschens. Nachfolgende Builds fügten bfloat16-Multiplikation auf Vulkan sowie Änderungen beim Laden quantisierter Modelle auf CUDA hinzu.

Quellen: https://github.com/ggml-org/llama.cpp/releases/tag/b13526, https://github.com/ggml-org/llama.cpp/releases/tag/b13522

**Die Claude-API kann Bilder aus MCP-Werkzeugen entgegennehmen.** Eine Beta-Schnittstelle reicht Bilder aus Werkzeugergebnissen an das Modell weiter, sodass es zurückgegebene Diagramme oder Screenshots prüfen kann. Unabhängig davon beschreibt OpenAI ein Marketing-Plugin, das Markenrichtlinien, Kundenforschung und Kampagnen-Werkzeuge verknüpft. Die genannten Leistungsbeispiele stammen von Kunden.

Quellen: https://platform.claude.com/docs/en/release-notes/overview, https://openai.com/index/market-beyond-your-means/

## Forschung

**Zu lernen, wie man überarbeitet, und wann man aufhört, sind verschiedene Fähigkeiten.** Über sechs Modellfamilien mit bis zu 32 Milliarden Parametern hinweg unterschied Imitationstraining sinnvolle Überarbeitungen besser von nutzlosen als bestärkendes Lernen allein anhand des Endergebnisses. SkipStop nutzt ein eingefrorenes Modell, um zu erkennen, wann weiteres Nachdenken kaum noch etwas ändert. Die Autoren berichten in ihrem Vergleich von 40 % weniger Token bei nahezu gleicher Genauigkeit.

Quellen: https://arxiv.org/abs/2612.21468, https://arxiv.org/abs/2612.25461

**Wo ein Modell einen Fakt speichert, verändert, wie es ihn abrufen kann.** In kontrollierten Hybridmodellen schwächte eine höhere Zahl an Attention-Schichten den Einfluss des rekurrenten Zustands auf exakte Antworten ab, während Signale zu Sprache und Stil erhalten blieben. In einem separaten Experiment ermöglichten assoziative Gewichtsanpassungen es Qwen2.5-1.5B, 504 von 512 erfundenen Fakten abzurufen, die in Gruppen von 32 präsentiert wurden. Das Ergebnis bezieht sich auf eine kontrollierte Abrufaufgabe.

Quellen: https://arxiv.org/abs/2612.28608, https://arxiv.org/abs/2612.23547

**Die Beschreibung eines Nutzers durch ein Modell kann von dessen Verhalten abweichen.** Eine Studie trennt, was einem Modell über einen Verfasser mitgeteilt wird, von dem, was es aus dem Text ableitet. Ein Positionspapier plädiert für Verhaltensprüfungen, bevor man internen Merkmalen Überzeugungen zuschreibt. Eine dritte Studie ergab, dass das Anpassen und Testen eines Verfahrens zum Löschen von Konzepten auf überlappenden Daten die Löschung vollständiger erscheinen lassen kann, als sie ist.

Quellen: https://arxiv.org/abs/2612.29034, https://arxiv.org/abs/2612.22864, https://arxiv.org/abs/2612.27328

**Kennzahlen zur Antwortqualität erkannten stille Modellwechsel, die Nutzungsmetriken übersahen.** In 866.527 öffentlichen Gesprächen eines Dienstes schlugen Antwortmetriken bei einem Fehlalarm-Budget von 5 % bei fünf von sieben unangekündigten Wechseln an. Kennzahlen zur Nutzerbindung erkannten keinen einzigen. Die Wechseldaten wurden aus der Software-Historie abgeleitet, und ein fortgesetztes Gespräch sagt wenig darüber aus, ob eine Person eine Änderung bemerkt hat.

Quelle: https://arxiv.org/abs/2612.22758

**Mehr Review-Kommentare können wie bessere Fehlererkennung wirken.** In einer Studie mit sieben Modellen ließ eine höhere Reasoning-Stufe die Kosten pro zugeordnetem Fehler bei allen fünf Modellen steigen, die mit einer Obergrenze von zwei Kommentaren getestet wurden. Die Zuordnung von Kommentaren zu bekannten Fehlern erforderte Urteilsvermögen, einschließlich zweier KI-Bewerter. Unabhängig davon berichtet Qodo, dass GPT-5.6 pro Review etwa halb so viele Token verbrauchte wie GPT-5.5 und im eigenen Benchmark 1,5-mal so schnell lief. Die Studien messen unterschiedliche Kosten.

Quellen: https://arxiv.org/abs/2612.25690, https://openai.com/business/customer-stories/qodo

**Aussagen zu Quantisierung und Training ändern sich mit der Vergleichsbasis.** Bei NF4 verlor Llama-3.1-8B 5,12 Punkte auf BBQ, Qwen2.5-7B verlor 0,83 Punkte, und Mistral-7B zeigte keinen signifikanten Verlust. In einer separaten Replikation von PROF-GRPO schnitt die reguläre Trainings-Baseline auf MATH-500 nicht besser ab als das Ausgangsmodell. Damit blieb die vorgeschlagene Erklärung für den Zugewinn der neuen Methode ungeprüft.

Quellen: https://arxiv.org/abs/2612.24159, https://arxiv.org/abs/2612.22800

**Eine Welt vorherzusagen und sie zu steuern, belohnt unterschiedliche Fehler.** Die zusätzliche Vorhersage von Beobachtungen senkte den durchschnittlichen Erfolg in ScienceWorld unter einer bestimmten Gewichtungsregel für die Verlustfunktion über drei Startwerte hinweg um 14,05 Punkte. Eine weitere Studie prüfte fünf gelernte Weltmodelle und kam zu dem Ergebnis, dass deren scheinbare physikalische Gesetze Speichergrenzen oder die Art widerspiegeln könnten, wie Informationen durch das Netzwerk fließen.

Quellen: https://arxiv.org/abs/2612.28456, https://arxiv.org/abs/2612.25794

**Menschen lernten die Struktur eines virtuellen Gebäudes ohne explizite Karte.** In einer Studie mit 35 Erwachsenen, die sich durch acht Räume bewegten, erfassten Teilnehmende mit einer am Grundriss ausgerichteten Regel eine Regelmäßigkeit auf Ebene der Gebäudeflügel. Das Überschreiten einer Flügelgrenze verlangsamte den Abruf. Die Befunde stammen aus einer kleinen Navigationsaufgabe mit Menschen.

Quelle: https://arxiv.org/abs/2612.23308

## Arbeit und Wirtschaft

**Schweizer Forscher schätzen den Anteil von KI an steigender Arbeitslosigkeit.** Über elf Branchen hinweg stieg die Quote von 3,7 % auf 5,2 %; laut SRF und swissinfo schreiben die Autoren 0,8 Prozentpunkte der generativen KI zu. Die zugrunde liegende Studie war nicht zugänglich, und die Forscher räumen eine konjunkturelle Abschwächung ein. In einem separaten US-Bericht begleitete Business Insider sieben Informatikabsolventen. Einer verschickte mehr als 400 Bewerbungen. Diese Einzelerfahrung lässt keinen Schluss darauf zu, wie häufig solche Bewerbungsphasen vorkommen.

Quellen: https://www.swissinfo.ch/eng/future-of-work/study-ai-is-driving-up-unemployment-in-switzerland/92544490, https://srf.ch/news/wirtschaft/studie-der-kof-ki-verursacht-zusaetzlich-20-000-arbeitslose-in-der-schweiz, https://www.businessinsider.com/computer-science-graduates-job-market-ai-era-2026-12

**Die Bank of England nennt KI-Ausgaben als einen der Gründe für die stärker als erwartet ausgefallene Konjunktur im Vereinigten Königreich.** Ihr Ausschuss stimmte mit fünf zu vier Stimmen dafür, den Leitzins bei 4 % zu belassen; die Minderheit wollte 4,25 %. Das Protokoll führt KI-bezogene Unternehmensdienstleistungen an, beziffert ihren Wachstumsbeitrag jedoch nicht. Als Haupttreiber der Inflation nennt es Störungen am Energiemarkt.

Quelle: https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2026/december-2026

**Ein Modellvergleich rechnet die Kosten pro abgeschlossener Aufgabe ab.** In Lukas Schwabs Momentaufnahme vom 15. Dezember lag Anthropics bestbewertetes Modell 0,74 Indexpunkte vor GPT-6.3 Astra, kostete pro Aufgabe aber das 4,3-Fache. Das Ergebnis hängt vom gewählten Index, den Reasoning-Einstellungen und dem Datum ab. Leser bezweifelten, ob diese Arbeitslast ihren eigenen Programmiersitzungen ähnelt.

Quellen: https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html, https://news.ycombinator.com/item?id=50971112

**Ein namentlich genannter Fluglotse schilderte Konflikte mit Empfehlungen der FAA.** Michael Rejent sagte vor dem US-Kongress aus, Empfehlungen von SMART hätten bei mehreren Vorfällen in diesem Herbst dem Urteil vor Ort widersprochen. Seine Anwälte erklärten, eine überstürzte Einführung habe die Arbeitsbelastung erhöht. Berichte schildern zudem frühe Gespräche über Flugzeuge in Reiseflughöhe. Für diese Gespräche gibt es keinen Zeitplan für eine Einführung; sie betreffen eine andere Verantwortungsebene als ein Werkzeug, das bei Verkehrsengpässen berät.

Quellen: https://techcrunch.com/2026/12/19/faa-whistleblower-says-ai-rollout-is-leaving-air-traffic-controllers-confused-and-frustrated/, https://www.handelsblatt.com/politik/international/luftfahrt-us-luftfahrtbehoerde-will-aufgaben-von-fluglotsen-an-ki-uebertragen/100279129.html

**Anthropics Beschränkung beim Vortraining löste einen Lizenzprotest und Kündigungszusagen aus.** Entwickler veröffentlichten MITNC-1.0, eine Lizenz, die Anthropic Nutzungsrechte vorenthält, und eine Kampagne begann, Zusagen zu sammeln. TechCrunch berichtete über Kritik von Epic-Games-Chef Tim Sweeney. Ein Forscher schilderte unabhängig davon einen Fehlalarm, während andere Kommentatoren vorschlugen, Evaluierungen zu offenen Modellen beizutragen. Beiträge und Zusagen belegen einen Protest; sie liefern keine verlässliche Zahl tatsächlich gekündigter Abonnements.

Quellen: https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/, https://www.businessinsider.com/anthropic-claude-ai-safety-backlash-distillation-china-model-training-2026-12, https://news.ycombinator.com/item?id=50966598, https://news.ycombinator.com/item?id=50970379, https://news.ycombinator.com/item?id=50965083, https://github.com/the-shop/mitnc, https://dumpclaude.com/, https://news.ycombinator.com/item?id=50971192, https://news.ycombinator.com/item?id=50968353, https://news.ycombinator.com/item?id=50960937, https://www.interconnects.ai/p/anthropics-guardrails-against-open

## Was Leute bauen

**Projekte für lokale Inferenz melden Zuwächse auf unterschiedlicher Hardware und mit verschiedenen Prompts.** Loopys 713,4 Ausgabe-Token pro Sekunde auf einer RTX 5090 basierten auf spekulativer Generierung und einem einzigen Prompt, gemittelt über drei Durchläufe. Actual Computer veröffentlichte seine lokale Engine mit neuen Matrixoperationen für NVIDIA und Apple M5. CDX Fold gibt bis zu 44,1 % geringeren Spitzen-Speicherbedarf unter Metal an. JetBrains meldet unabhängig davon 167 Token pro Sekunde auf einer RTX 4070 SUPER mit 12 GB. Es handelt sich um Messungen der Entwickler unter unterschiedlichen Bedingungen.

Quellen: https://github.com/itsthecsguy/loopy, https://github.com/actual-computer/actual-cpp, https://cdxengine.com/fold_en, https://news.ycombinator.com/item?id=50964502, https://blog.jetbrains.com/junie/2026/12/qwen4-35b-junie-local/

**Zwei Entwickler erleichtern das Prüfen oder Betreiben von Agenten-Diensten.** Die inoffizielle Go-Portierung von Hindsight setzt 102 von 137 HTTP-Routen und 39 MCP-Werkzeuge um. Ihr Autor meldet in einer kleinen Installation 59–83 MB belegten Arbeitsspeicher gegenüber 429–484 MB beim Original. Patchbay beobachtet Sitzungsprotokolle aus einem einzelnen Node.js-Prozess heraus und zeigt Agenten, Helfer und Prompts im Browser an.

Quellen: https://github.com/nkopylov/hindsight-go-port/, https://github.com/ktataa/patchbay

**Freefall verbindet Sprach- und Bildschirmeingaben mit einem Desktop-Agenten für den Mac.** Das Projekt trennt eine Swift-Menüleisten-App von seinem Python-Planer und prüft vorgeschlagene Aktionen vor der Ausführung. Unabhängig davon empfiehlt Open WebUI den Umstieg auf Version 0.14.3 wegen Sicherheitskorrekturen. Die Versionshinweise benennen die einzelnen Sicherheitslücken nicht.

Quellen: https://github.com/walidboulanouar/freefall, https://github.com/open-webui/open-webui/releases/tag/v0.14.3

**Die Formulierung von Prompts veränderte sowohl Website-Entwürfe als auch Bauteilbestellungen.** Slop Bench bewertete 1.100 generierte Websites mit einem einzigen Prüfprogramm. Sechs von achtzehn Design-Skills verschlechterten die Punktzahl eines Claude-Modells. In 96 simulierten Leiterplatten-Entwürfen stellte Socket Index fest, dass eine zusätzliche Kostenanweisung die häufigste Wahl bei Mikrocontrollern von STMicroelectronics zu WCH verschob. Keine der beiden Untersuchungen misst, was reale Kunden am Ende kauften.

Quellen: https://github.com/dailydotdev/slop-bench, https://socketindex.com/

**Impulse AI meldet Medaillen in zehn von fünfzehn schweren MLE-bench-Wettbewerben.** Außerdem meldet das Unternehmen neunzehn Medaillen in zweiundzwanzig Lite-Wettbewerben. Das Modell, das Rechenbudget und den Umfang menschlicher Beteiligung legte das Unternehmen nicht offen. Die Angabe lässt sich nicht als neu angenommener offizieller Ranglisteneintrag lesen, da Einreichungen im April geschlossen wurden.

Quelle: https://www.impulselabs.ai/

## Lesenswert

**Der Betrieb großer Modelle über verschiedene Geräte hinweg erfordert unterschiedliche Abwägungen.** Ingenieure von NVIDIA und Inferact glichen die Vorwärtsausgaben auf H200- und GB200-Systemen an, doch die Zeit pro Ausgabe-Token stieg um 50,7–147,9 %. AMD und vLLM melden 63,1 Millionen Token pro Dollar für ein aufgeteiltes Prefill-Decode-Setup bei angenommenen 1,50 Dollar pro GPU-Stunde. Auf acht Ascend-Chips berichtet ein weiteres Team von 7,5 % höherem Ausgabedurchsatz, indem Kopien stark ausgelasteter Experten zwischen den Schritten verschoben werden. Die Untersuchungen nutzen unterschiedliche Modelle und Kennzahlen.

Quellen: https://vllm.ai/blog/2026-12-18-zero-mismatch-gb200-h200-deepseek-v41, https://vllm.ai/blog/2026-12-16-kimi-k31-pro-di-mi355x, https://vllm.ai/blog/2026-12-18-vllm-ascend-eplb

**Epoch schätzt einen schrumpfenden weltweiten Anteil nicht lizenzierter Chip-Importe nach China.** Die auf Zolldaten basierende Schätzung sank von 8,83 % des weltweiten Angebots im zweiten Quartal 2025 auf 0,79 % im dritten Quartal 2026. Daten zu physischen Importen können nicht jede Form des Fernzugriffs erfassen. Tom’s Hardware berichtet über neue Auflagen von Nvidia, wonach Cloud-Anbieter im Ausland ihre Mieter nachverfolgen müssen; wie sich diese Bedingungen auf Lieferungen auswirken, bleibt ungewiss.

Quellen: https://epoch.ai/data-insights/china-chip-smuggling-shrinking-share, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidias-new-rules-force-ai-clouds-to-track-who-really-rents-their-ai-gpus-move-targets-chinese-remote-access-risks-shipment-delays

**Zwei technische Analysen trennen das Erzeugen von Arbeit von deren Fertigstellung.** Latent Space zitiert Daten von LinearB, wonach Pull-Requests von Agenten 5,3-mal so lange warteten, bis sie jemand aufgriff; 32,7 % wurden innerhalb von dreißig Tagen zusammengeführt, gegenüber 84,4 % bei menschlichen Anfragen. Sebastian Raschkas separate Hardware-Tests zeigen den Aufwand zusätzlicher Rechenschritte: Ein, zwei und drei Durchläufe durch ein geschleiftes Modell dekodierten auf seinem DGX Spark mit 68,0, 48,6 und 37,8 Token pro Sekunde.

Quellen: https://latent.space/p/top-5-ai-dev-trends-2026/, https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4

**Maciej Cegłowski fragt, was schriftliche Arbeit früher belegte.** In einem Bericht von einem Gipfel an der Cornell University argumentiert er, Arbeitgeber, Gerichte und Universitäten hätten ein Dokument als Nachweis dafür behandelt, dass jemand Zeit darin investiert habe. Lässt sich ein solches Dokument billig erzeugen, steht die Institution vor einem Prüfproblem. Der Essay entwickelt ein Argument aus Beobachtungen.

Quelle: https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm

## Hacker News

**Leser diskutierten über die Verantwortung für Entscheidungen von KI-Laboren und veröffentlichte Mathematik.** NPR berichtete über eidesstattliche Aussagen ehemaliger Labormitarbeiter in einer Klage von vier Generalstaatsanwälten von US-Bundesstaaten. In einer separaten Diskussion entschuldigte sich der Mathematiker Levent Alpöge für sein Verhalten rund um einen mit Claude erstellten Beweis. Seine Darstellung des internen Modellverhaltens ist eine persönliche Aussage und von einer unabhängigen Prüfung der Mathematik zu trennen.

Quellen: https://news.ycombinator.com/item?id=50964854, https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety, https://news.ycombinator.com/item?id=50969969, https://www.businessinsider.com/levent-alpoge-anthropic-math-apology-2026-12, https://news.ycombinator.com/item?id=50964415

**Schnelleres Nachschlagen kann die Kosten in den Speicher verlagern.** Google beschreibt einen Code-Graphen in Spanner, mit dem ein Agent Strukturen abrufen kann, ohne immer wieder ganze Dateien zu lesen. Leser stellten die Abhängigkeit vom Dienst infrage. Unabhängig davon meldet eine Studie die Vorhersage des nächsten Tokens in 0,76 ms auf einem einzelnen CPU-Kern. Ein Kommentator weist darauf hin, dass der vollständige Abrufspeicher rund 18 GB benötigt; die Geschwindigkeitsangabe gilt für genau diese Konfiguration.

Quellen: https://news.ycombinator.com/item?id=50967147, https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner, https://news.ycombinator.com/item?id=50958326, https://arxiv.org/abs/2612.28930

## YouTube

**Drei Interviews untersuchen, was passiert, wenn ein Agent Entscheidungen treffen muss.** Stefania Druga spricht über die Belastung, parallele Programmiersitzungen zu überwachen. Sebastian Risi beschreibt, wie visuelle Selektion in Picbreeder auf Pilzformen zuläuft. Chris Watkins veranschaulicht, wie die Forderung nach einer Ja-oder-Nein-Antwort vor einer Begründung ein Modell dazu verleiten kann, eine frühe Vermutung zu verteidigen. Es handelt sich um Demonstrationen und Argumente aus Interviews.

Quellen: https://www.youtube.com/watch?v=vMZJuiriKIc, https://www.youtube.com/watch?v=xXnf5WLL0Ws, https://www.youtube.com/watch?v=reY8fqEvozE

**Zwei Diskussionsrunden blicken auf Geschäftsmodelle rund um Agenten voraus.** The Cognitive Revolution bringt Praktiker zusammen, die an persönlichen Agenten, Sprache und Softwareproduktion arbeiten. Elf Investoren von a16z diskutieren ihre Erwartungen für 2027 in den Bereichen Hardware-Entwicklung, Wissenschaft und Kosten. Letzteres ist eine Investorenprognose.

Quellen: https://www.youtube.com/watch?v=WaVCW8NSxIY, https://www.youtube.com/watch?v=GYrXuzZLoP4

**Regulierung schaffte es in Jahresend-Sendungen auf Englisch und Slowakisch.** Eine Debatte des Institute of Art and Ideas fragt, wie Staaten Macht über Technologieunternehmen ausüben können. Hard Fork beleuchtet die Nvidia-Anhörungen, und das Center for Humane Technology beantwortet Hörerfragen. In Klik 418 von SME diskutieren Ondrej Podstupka und Martin Hodás ab 1:35 über vorgeschlagene Bremsen für die KI-Entwicklung und ab 19:18 über Computernutzung.

Quellen: https://www.youtube.com/watch?v=VG5RQtS3jug, https://www.youtube.com/watch?v=uBNdA_R--KA, https://www.youtube.com/watch?v=GZVwc8Tfa5k, https://www.youtube.com/watch?v=DH01NTO_fLU

**Ein Bericht aus Nigeria begleitet KI-gestützte Tuberkulose-Untersuchungen.** Die New-York-Times-Reporterin Stephanie Nolen geht der Frage nach, ob Werkzeuge medizinischem Personal helfen können, mehr Menschen zu untersuchen. Die Videobeschreibung nennt weder diagnostische Genauigkeit noch Bevölkerungsabdeckung und lässt damit offen, wie groß ein möglicher Nutzen ausfällt.

Quelle: https://www.youtube.com/watch?v=MjXVaKuBuKk

## Kurz notiert

**Hardware-Engpässe und Produktionspläne schlagen sich in unterschiedlichen Preisen nieder.** Tom’s Hardware berichtet von einer Schätzung über 8 Milliarden Dollar für Teslas Forschungsfabrik sowie von Desktop-PCs des japanischen Herstellers Unitcom, die mit einem generalüberholten DDR4-Modul mit 16 GB ausgeliefert werden. Die Preise dieser PCs reichen je nach Grafikkarte von rund 1.112 bis 1.390 Dollar. Die Zahl für die Fabrik ist eine Schätzung, während sich die PC-Preise auf bestimmte Konfigurationen beziehen.

Quellen: https://www.tomshardware.com/tech-industry/semiconductors/teslas-r-and-d-terafab-chip-fab-cost-jumps-167-percent-to-usd8-billion-in-under-eight-months-massive-2-million-square-foot-fab-is-larger-than-americas-largest-chip-research-complex, https://www.tomshardware.com/pc-components/ram/memory-shortage-pushes-brand-new-gaming-pcs-to-ship-with-used-ram-unitcom-pairs-a-single-refurbished-16gb-ddr4-stick-with-ryzen-chip-starting-at-usd1-112
