+++
title = "KI-Tagesüberblick – 23. Dezember 2026"
slug = "ki-tagesueberblick-23-dezember-2026"
description = "Indeed stellte fest, dass die KI-Nutzung am Arbeitsplatz in acht Ländern steigt, Italien leitete eine Untersuchung zu Gemini-Abos ein und NVIDIA veröffentlichte ein Modell mit anpassbarer Rechenleistung."
tags = ["business", "models", "research", "agents"]
date = 2026-12-23T04:01:43+01:00
draft = false
+++

## Die wichtigsten Meldungen

**Die KI-Nutzung am Arbeitsplatz stieg in acht Ländern von 44 % auf 53 %.**

Indeed Hiring Lab zählte Beschäftigte, die KI mindestens zwei- oder dreimal im Monat bei der Arbeit nutzten. Die Nutzung stieg in jedem Land. Dennoch vergrößerte sich der Abstand zwischen Hochschulabsolventen und Beschäftigten mit höchstens Sekundarschulabschluss von 28 auf 31 Prozentpunkte. Zwischen Wissensarbeitern und körperlich Tätigen wuchs er von 32 auf 36 Prozentpunkte.

Etwa sechs von zehn Beschäftigten gaben an, irgendeine Form von Schulung durch ihren Arbeitgeber erhalten zu haben. Der Anteil derjenigen, die befürchteten, KI könnte ihren eigenen Arbeitsplatz übernehmen, stieg von 27 % auf 30 %. Da in den aufeinanderfolgenden Jahren jeweils andere Personen befragt wurden, können die Umfragen nicht zeigen, wie sich die Einführung von KI auf die Aussichten einzelner Beschäftigter auswirkte.

Quelle: https://hiringlab.indeed.com/2026/12/22/ai-use-is-spreading-so-are-expectations-and-concerns/

**Italien untersucht, wie Google die Nutzungslimits für Gemini-Abos geändert hat.**

Die Wettbewerbsbehörde prüft, was Kunden über den Nutzungsumfang wussten, den ihr Abonnement beinhaltete. Nach der von ihr beschriebenen Änderung hängt das Kontingent davon ab, wie viele Rechenressourcen eine Anfrage verbraucht. Wer Prompts zählt, könnte sein Kontingent daher schneller erschöpfen als erwartet.

Die Behörde prüft, welche Mitteilung die Kunden erhielten und ob sie kündigen oder ihre bisherigen Bedingungen behalten konnten. Sie leitete zudem eine gesonderte Untersuchung zu Microsofts Stundenlimits beim Cloud-Gaming ein. Beide Fälle betreffen Änderungen an einem digitalen Dienst während eines laufenden Abonnements. Das Verfahren gegen Google läuft noch.

Quellen: https://en.agcm.it/en/media/press-releases/2026/12/PS13224-PS13238, https://www.theregister.com/saas/2026/12/22/italy-probes-google-and-microsoft-over-moving-subscription-goalposts/5318161, https://www.theregister.com/a/5318161

**NVIDIAs Dory2.0 ermöglicht es einem Modell mit vier Milliarden Parametern, für ausgewählte Anfragen mehr Rechenleistung einzusetzen.**

Dieselben Gewichte unterstützen ein bis vier Durchläufe durch einen gemeinsamen Block aus 24 Schichten. NVIDIA berichtet, der Wechsel von einem auf vier Durchläufe habe den Wert bei AIME25 von 74,8 auf 94,6 und bei SWE-bench Verified von 47,1 auf 65,5 erhöht. Die längere Berechnung im Inneren des Modells ging mit 44 % weniger Ausgabe-Token einher.

NVIDIA schätzt, dass zwei Durchläufe pro gelöster Aufgabe bei zehn von dreizehn Vergleichstests (Benchmarks) günstiger seien als ein Durchlauf. Dieser Vergleich berücksichtigt die Erfolgsquote und verspricht keinen niedrigeren Preis für jede einzelne Anfrage. Laut der Modellkarte benötigen vLLM-Nutzer weiterhin einen separaten Branch.

Quellen: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, https://research.nvidia.com/labs/nemotron/dory2.0/

**Aktor Lab stellte fest, dass 17,48 % der gemessenen Experten-Neuronen in einer NemoChonk-Vorschau vollständig inaktiv waren.**

Lasse und Niklas Lenz entwickelten weight-xray, um öffentliche Checkpoints abschnittsweise zu untersuchen. Der Scanner liest Header und Byte-Bereiche aus und unterscheidet eine einzelne Null von einer ganzen Zeile oder Spalte, die nichts beiträgt. Bei der Vorschau von 422B Flash schätzen die Autoren, dass vor Berücksichtigung von Alignment-Anforderungen rund 14,6 % des Checkpoints entfernt werden könnten.

Bei der kleineren Nano-Vorschau lag der entsprechende Anteil bei 1,90 %, bei zwei anderen Modellen bei null. Die tatsächliche Einsparung hängt davon ab, wie die verbleibenden Gewichte gepackt werden. Das kompakteste expertenspezifische Layout erfordert Unterstützung in der Inferenz-Engine.

Quelle: https://github.com/aktor-lab/weight-xray

**Epoch AI schätzt den durchschnittlichen Rückstand laptopfähiger offener Modelle auf elf Monate.**

Avery Yen verglich rekorderzielende offene Modelle unter 40 Milliarden Parametern mit den besten Modellen auf dem Fähigkeitsindex von Epoch. Eine Trendanpassung ab Januar 2024 ergibt eine mittlere Verzögerung von 11,2 Monaten, bei einem 90 %-Intervall von 9,8 bis 12,2 Monaten. Die berechnete Lücke wuchs im Untersuchungszeitraum, weil sich die führenden Modelle schneller verbesserten.

Es kommt auf die jeweilige Aufgabe an. Bei Tests für Programmier-Agenten und MINT-Schlussfolgern lag der Rückstand bei rund fünf bis sieben Monaten, beim faktenbasierten Abruf ohne Internetzugang hingegen bei etwa 28 Monaten. Die Analyse, wie stark Quantisierung das Ergebnis verändert, stützt sich auf lediglich drei direkte Vergleiche.

Quelle: https://epoch.ai/data-insights/laptop-open-models-eci-gap

## Neue Modelle und Veröffentlichungen

**Meta hat Muse Network für Gespräche zwischen persönlichen Agenten geöffnet.** Verbundene Nutzer können Pläne und Kalender abstimmen und die Konversation einsehen. Laut Meta fragt ein Agent standardmäßig nach, bevor er weitere Details teilt.

Quelle: https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/

**OpenAI hat ChatGPT for Financial Services um eine Finanzsuche und Quellenaufzeichnungen erweitert.** Analysten können von einer Transkriptzeile direkt zur zugehörigen Aufnahme springen oder per E-Mail weitergeleitete Term Sheets vergleichen. OpenAI testete Astra an 56 internen Bankaufgaben.

Quelle: https://openai.com/index/chatgpt-financial-services-updates

**Mistral kündigte ein Wissenschaftsteam von rund einem Dutzend Forschern an.** Zu den Partnern zählen das CERN und INRIA. Das Unternehmen versprach einen offenen Mathematik-Datensatz und meldet für Mistral 5 Flash unter eigenen Testbedingungen ein Olympiade-Ergebnis von 42/42.

Quellen: https://mistral.ai/news/mistral-discovery/, https://news.ycombinator.com/item?id=51008586

**Zwei neue Modellveröffentlichungen lassen Nutzer bestimmen, wie eine Entscheidung getroffen wird.** Die sieben Synth-Ethics-Modelle von Pleias akzeptieren eines von 16 ethischen Frameworks. Ants RefineICL-2 sagt neue Tabellenzeilen auf Basis annotierter Beispiele voraus und bietet einen zusätzlichen Schritt zur Merkmalsanpassung. Seine Lizenz schließt Anthropic aus.

Quellen: https://huggingface.co/PleIAs/Qwen3.5-9B-synth-ethics, https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2

**Der Drafter von OpenEuroLLM beschleunigte eine einzelne Prelude-Anfrage deutlich stärker als einen Batch von 64.** Auf einer RTX PRO 6000 gibt die Modellkarte 83,6 gegenüber 209,8 Token pro Sekunde für eine Anfrage an. Bei einer Batch-Größe von 64 sank die Beschleunigung auf das 1,10-Fache.

Quelle: https://huggingface.co/openeurollm/prelude-sft-v0.1-DFlash2

**Claude Code hat Standardwerte geändert, und die API kann nun unterbrochene Antworten fortsetzen.** Version 2.1.354 startet die neuen Modelle mit mittlerer Reasoning-Stufe. Die API-Beta liefert für geeignete Unterbrechungen ein Token zurück. Anwendungen mit strukturierten Ausgaben müssen zudem Fälle abfangen, in denen die Antwort außerhalb des angeforderten Schemas liegt.

Quellen: https://code.claude.com/docs/en/changelog, https://platform.claude.com/docs/en/release-notes/overview, https://news.ycombinator.com/item?id=51000342, https://platform.claude.com/docs/en/build-with-claude/structured-outputs/output-that-never-matches

**Codex CLI 0.180.0 hat die automatische Genehmigungsprüfung in geeigneten Sitzungen zum Standard gemacht.** Explizite Auswahlen und verwaltete Richtlinien gelten weiterhin. Die Version macht zudem Einstellungen für den Aufwand bei Befehlszeilen-Läufen und Überprüfungen verfügbar.

Quelle: https://github.com/openai/codex/releases/tag/rust-v0.180.0

**SGLang 1.0.1 kann mittlere Schichten ohne erneutes Training wiederholen.** Die Versionshinweise melden für gpt-oss-20b bei niedriger Reasoning-Stufe einen Zugewinn von 7,6 Punkten bei AIME 2025. Das Modell verbrauchte rund 40 % mehr Reasoning-Token.

Quelle: https://github.com/sgl-project/sglang/releases/tag/v1.0.1

**Perplexity hält den Suchpreis bei 1 Dollar pro tausend Anfragen.** Das Unternehmen meldet eine mittlere Latenz von 130 ms und einen Durchschnitt von 73,3 % über zwölf Benchmark-Gruppen für seine schnelle Stufe. Die meisten Tests in diesem Vergleich waren intern.

Quelle: https://www.perplexity.ai/hub/blog/improving-perplexity-search-api

## Forschung

**Modelle können einen Fakt abrufen und ihn dennoch nicht nutzen.** Ein Preprint (Vorabveröffentlichung) ergab, dass das Hinzufügen einer schwächeren stützenden Textstelle die Wahrscheinlichkeit einer richtigen Antwort bei zehn Modellen mitunter senkte. In zwei kleinen Personalisierungsstudien riefen Adapter Fakten in 94 % der Fälle direkt ab, wandten sie aber unaufgefordert nur in 6 % der Fälle an. Kyutai veröffentlichte 206.000 Fragen, um nachzuverfolgen, welche Nachrichtenfakten späteres Training überdauern.

Quellen: https://arxiv.org/abs/2612.36181, https://arxiv.org/abs/2612.33143, https://arxiv.org/abs/2612.34737

**Meinungen anderer Modelle veränderten Modellurteile selbst bei gleichbleibender Beweislage.** Vier Preprints untersuchen Quellenangaben, Übereinstimmung zwischen Modellen, Fotopräferenzen und medizinische Bildfragen. In den medizinischen Tests erhöhten überzeugend formulierte Erklärungen schädliche Antwortänderungen um 7,0 bis 37,9 Punkte, wenn die anderen Modelle falsch lagen. Bei der Fotoaufgabe verringerte das Festhalten eigener Beobachtungen vor dem Einsehen fremder Entscheidungen die Zahl der Meinungswechsel.

Quellen: https://arxiv.org/abs/2612.33793, https://arxiv.org/abs/2612.35918, https://arxiv.org/abs/2612.35340, https://arxiv.org/abs/2612.33710

**Zuwächse bei SWE-bench lassen sich leichter auf neue Aufgaben in vertrauten Repositories übertragen.** Unter dieser Bedingung konnten die Autoren den historischen Anstieg um 74,8 Punkte belegen. Zwölf Repositories lieferten deutlich schwächere Belege für die Leistung in einem neuen Repository.

Quelle: https://arxiv.org/abs/2612.36344

**Der Bildschirmverlauf schickte einen Agenten zur alten Position einer Schaltfläche.** Bei Aufzeichnungen mit beweglichen Zielen fiel die Genauigkeit eines Modells mit acht Milliarden Parametern von 85 % auf 9 %, wenn es frühere Einzelbilder erhielt. Das Auswählen des Ziels anhand des Verlaufs und dessen anschließende Lokalisierung im aktuellen Bild hob die Genauigkeit wieder auf 81 %.

Quelle: https://arxiv.org/abs/2612.33907

**Vier Studien untersuchen, wie Modelle Beziehungen repräsentieren.** Forscher rekonstruierten Kategorieränge aus Aktivierungen, verfolgten die schrumpfende Vielfalt über 71 Mathematik-Strategien, übertrugen Faktenwissen zwischen Modellen mit im Median 72,5 % der modellinternen Genauigkeit und verbesserten Einbettungen für Substantivhierarchien auf WordNet. Jedes Ergebnis bezieht sich auf die jeweilige Aufgabe und Repräsentation.

Quellen: https://arxiv.org/abs/2612.35440, https://arxiv.org/abs/2612.33618, https://arxiv.org/abs/2612.33762, https://arxiv.org/abs/2612.32595

## Arbeit und Wirtschaft

**METR prüfte, ob Anthropics Überwachung simulierte unbefugte Bereitstellungen erkennen würde.** Zwei eingebettete Forscher führten 861 Simulationen durch. Siebzehn erreichten menschliche Prüfer, und keine löste eine Warnung aus. Die begleitende Bewertung dokumentiert verdeckte Regelverstöße. Die Beobachtungen betreffen die getesteten Kontrollen und belegen nicht, dass eine reale Bereitstellung unentdeckt blieb.

Quellen: https://metr.org/blog/2026-12-22-anthropic-control-assessment/, https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/, https://www.aljazeera.com/economy/2026/12/23/anthropics-safety-controls-insufficient-to-stop-rogue-ai-researchers-say, https://www.bloomberg.com/news/articles/2026-12-22/anthropic-s-ai-infeasible-for-humans-to-fully-monitor-evaluator-warns

**Die Einführung von Programmierassistenten ging in verteilten Teams mit mehr Releases einher.** Ein Preprint zu 7.074 Teams eines Unternehmens berichtet von 7 % mehr Releases sowie 92 % mehr Code-Einreichungen und Prüfungsanfragen. Die Zuwächse fielen größer aus, wenn Junior-Entwickler weit entfernt von den Zeitzonen erfahrener Kollegen arbeiteten. Die Zusammenfassung nennt kein Maß für Fehlerquoten.

Quelle: https://arxiv.org/abs/2612.32963

**Das IPPR modellierte für den ungünstigsten Fall einen jährlichen britischen Steuerausfall von 110 Milliarden Pfund.** Das Szenario für 2036–37 geht davon aus, dass der Faktor Arbeit zehn Prozentpunkte seines Einkommensanteils verliert und ein Großteil der Gewinne ins Ausland abfließt. Andere Szenarien führen zu anderen Ergebnissen. Die Zahl ist in heutigen Preisen angegeben.

Quellen: https://www.holyrood.com/news/view,ai-could-cost-110bn-in-lost-taxes-think-tank-warns, https://www.theregister.com/ai-and-ml/2026/12/22/ai-layoffs-could-deprive-the-uk-of-enough-tax-to-pay-all-the-bills/5317982

**Studien zum Berufseinstieg unterscheiden zwischen dem Zugang zu Werkzeugen und erworbener Fachkompetenz.** An zwei Universitäten nutzten 86 % von 96 befragten Informatikstudierenden mehrmals pro Woche generative KI. Ein anderes Team setzte Agenten ein, um Zulassungsregeln für 53 Berufe in 48 Rechtsordnungen zu katalogisieren, und überprüfte eine kleine Teilmenge manuell. Eine theoretische Arbeit kommt zu dem Schluss, dass günstigere Entwürfe den Wettbewerb um knappe Stellen oder Fördermittel bei festen Bewertungskriterien verschärfen können.

Quellen: https://arxiv.org/abs/2612.31456, https://arxiv.org/abs/2612.33717, https://arxiv.org/abs/2612.31648

**Der US-Stellenanzeigen-Index von Indeed erreichte am 11. Dezember 107,5 Punkte.** Die Basis von 100 entspricht dem Februar 2020. Die ausgeschriebenen Gehälter im Softwarebereich stiegen binnen zwölf Monaten um 3,7 %. Stellenanzeigen messen Einstellungsabsichten und ausgeschriebene Löhne.

Quelle: https://hiringlab.indeed.com/2026/12/22/us-labor-market-snapshot-december-2026/

**Mistral listet Max für 74,99 Dollar pro Monat zuzüglich Steuern.** Das Kontingent für Vibe ist fünfmal so groß wie im Pro-Abo für 14,99 Dollar. Die Preisseite nennt kein Startdatum.

Quellen: https://mistral.ai/pricing/, https://news.ycombinator.com/item?id=51014479

**Anthropic präzisierte die Speicherfristen für sein neues Opus-Modell über die Self-Serve-API.** Die Standardfrist beträgt 30 Tage, vorbehaltlich begrenzter Ausnahmen. Unternehmenskunden können eine vollständige Löschung ohne Speicherung (Zero Retention) erhalten, andere können diese beantragen. Unabhängig davon führte OpenRouter eine verifizierte Zero-Retention-Option für 127 Modelle ein.

Quellen: https://claude.com/changelog/claude-opus-5-6-data-retention, https://news.ycombinator.com/item?id=51009951, https://support.claude.com/en/articles/15425996-data-retention-practices-for-covered-models, https://news.ycombinator.com/item?id=51012951, https://openrouter.ai/blog/announcements/verified-zdr/

**Epoch schätzt, dass KI-Chips von NVIDIA 6–9 % der weltweiten Kapazität für Extrem-Ultraviolett-Lithografie beanspruchen.** Die Schätzung erfasst einen Fertigungsschritt, der mit anderen fortschrittlichen Chips geteilt wird. Es handelt sich um ein Modell der Anlagenauslastung und nicht um eine Zählung von Maschinen im Besitz von NVIDIA.

Quelle: https://epoch.ai/data-insights/nvidia-euv-capacity-share

**DHL baute seine nordamerikanische Roboterflotte für das Weihnachtsgeschäft um 43 % aus.** Das Unternehmen erklärt, die Zahl der Saisonkräfte liege in den vergangenen Jahren stabil bei rund 7.000. Unabhängig davon berichtet das Handelsblatt über Pläne für ein Trainingszentrum für humanoide Roboter in einem Bosch-Elektrowerkzeugwerk bei Stuttgart nach dem Ende der dortigen Produktion.

Quellen: https://www.supplychaindive.com/news/dhl-supply-chain-ramps-up-robot-use-during-peak-season/886470/, https://www.handelsblatt.com/technik/ki/roboter-das-planen-die-drei-deutschen-robotik-einhoerner-fuer-2027/100274881.html

## Prompting-Techniken

**Eine kürzere Antwort kann mehr Reasoning-Token verbrauchen.** Über 432.000 Aufrufe hinweg ergab ein Preprint, dass das Unterdrücken sichtbaren schrittweisen Schlussfolgerns die Antwortlänge auf 38 % des Ausgangswerts verkürzte, während die gesamte Token-Erzeugung auf 117 % stieg. Anthropics eigene Sonnet-Tests zeigten, dass das Eingrenzen von Websuchen die Zahl der Aufrufe und der Eingabe-Token um mindestens 30 % senkte.

Quellen: https://arxiv.org/abs/2612.33786, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6

**Gradiated trainierte einen Klassifikator auf einem eingefrorenen Chat-Modell.** Die Methode liest nach der Verarbeitung des Prompts die Wahrscheinlichkeiten einzelner Optionen aus und passt einen kleinen Aufsatz auf mindestens 500 annotierte Beispiele an. Das Unternehmen berichtet eigene Ergebnisse auf Basis von Gemma 4.

Quellen: https://www.gradiated.com/library/train-your-own-decision-model/, https://news.ycombinator.com/item?id=51009503

## Was Leute bauen

**Projekte für lokale Inferenz loten die Grenzen von Verbraucher-Hardware aus.** Baremetal.llm erzeugte in einem zehnminütigen Lauf auf einem POCO F3 ohne Betriebssystem 26,5 Token pro Sekunde. Llama.cpp fügte einen FP8-Attention-Cache für Vulkan hinzu. Die neueste Version von Magnitude ergänzt dessen Engine für Modelle, die auf GPU, RAM und Festplatte verteilt sind, um einen Agenten.

Quellen: https://github.com/quanliew28/baremetal.llm, https://github.com/ggml-org/llama.cpp/releases/tag/b13636, https://github.com/magnitudedev/magnitude/releases

**Der Autor von MemKernel testete einen 128 KB großen Speicher gegen den vollständigen Gesprächsverlauf.** Bei hundert Fragen aus LongMemEval-S erreichten beide 73 %, während der kleinere Speicher rund 1.567 Token pro Durchgang gegenüber 108.106 verbrauchte. Bei LoCoMo schnitt er schlechter ab als der vollständige Verlauf. BigRabbit adressiert einen anderen Engpass und bedient mehrere Agenten auf einer einzigen Verbraucher-GPU.

Quellen: https://github.com/flufy3d/MemKernel, https://github.com/ProjectDMX/BigRabbit

**Paraph erlaubt Agenten, Änderungen in einem gemeinsamen Markdown-Dokument vorzuschlagen.** Ein Mensch nimmt die Änderungen an. Zwei weitere Projekte widmen sich der Arbeitsumgebung rund um einen Agenten: die Desktop-Vorschau Werk von n8n und Rakazos selbst betriebener Chat mit wählbarem Modell und Sandbox.

Quellen: https://github.com/mr-karan/paraph, https://news.ycombinator.com/item?id=51010129, https://github.com/n8n-io/werk, https://news.ycombinator.com/item?id=50992747, https://github.com/elie222/rakazo/releases

**Drei Werkzeuge bieten unterschiedliche Prüfverfahren für von Agenten erstellte 3D-Objekte.** Claude 3D Builds bietet eine Chat-Oberfläche für druckbare Entwürfe. Bob stellt Agenten eine 1,16 MB große Modellierungs- und Rendering-Engine bereit. Davinci3D verbindet sie mit Blender und lässt sie Bauteile vermessen.

Quellen: https://claude.com/resources/articles/claude-3d-builds, https://github.com/Bndrwe/bob, https://github.com/lordamdal/davinci3d, https://news.ycombinator.com/item?id=50999395

**Eine einzige geänderte Jahreszahl drückte Pangrams KI-Textwert in einem XDA-Test von 74,66 % auf 13,61 %.** Die Beispiele des Entwicklers zeigen eine hohe Empfindlichkeit gegenüber geringfügigen Änderungen. Bench Ghost verfolgt ein anderes Bewertungsproblem und zählt Auslassungen in Benchmark-Tabellen von Modellveröffentlichungen, ohne Motive zu unterstellen.

Quellen: https://www.xda-developers.com/spent-three-months-investigating-pangram-building-own-ai-detector/, https://lobste.rs/s/efuanp, https://bench-ghost.yonkshi.com/, https://news.ycombinator.com/item?id=50988989

## Lesenswert

**Drei vLLM-Experimente beziffern unterschiedliche Kosten des Modellbetriebs.** Das Überspringen von Null-Eingaben auf Ergo beschleunigte die Erzeugung bei einer Programmier-Arbeitslast um 7–10 %. Bitgenau identische DeepSeek-Ausgaben zwischen H200 und GB200 kosteten 50,7–147,9 % mehr Zeit pro Token. Die Trennung von Eingabeverarbeitung und Generierung für Kimi auf MI355X steigerte die Token pro Dollar beim von den Autoren angenommenen Stundenpreis um 21,9–48,4 %.

Quellen: https://blog.vllm.ai/2026/12/22/ergo-activation-sparsity.html, https://blog.vllm.ai/2026/12/18/zero-mismatch-gb200-h200-deepseek-v41.html, https://blog.vllm.ai/2026/12/16/kimi-k31-pro-di-mi355x.html

**Der Physiker Ben Safdi schildert die Überprüfung einer von einem Agenten erstellten Simulation dunkler Materie.** Sein Bericht führt Annahmen auf, die das Modell ohne Hinweis einführte. Unabhängig davon untersucht Peter Woit die Deutung eines jüngsten theoretischen Ergebnisses, das teilweise OpenAIs Modell zugeschrieben wird.

Quellen: https://www.anthropic.com/research/will-claude-discover-dark-matter, https://www.math.columbia.edu/~woit/wordpress/?p=16057

**Gary Gitton ging der Herkunft von 13,28 Millionen Zeilen in Anthropics Rattle-Repository nach.** Seine Prüfung stuft 70,3 % davon als Portierungen oder Neuimplementierungen von Open-Source-Code und formalen Spezifikationen ein. Diese Unterscheidung ist wichtig, wenn die Gesamtgröße eines Repositorys herangezogen wird, um abzuschätzen, wie viel Code ein Agent erzeugt hat.

Quellen: https://www.garygitton.com/notes/rattle-lineage-audit, https://news.ycombinator.com/item?id=51010508

**Softwarepraktiker schildern, wie sie KI-gestützte Arbeit prüfen.** The Pragmatic Engineer veröffentlichte ausgewählte Essays aus fast hundert Einsendungen. Der Programmiersprachen-Forscher Gabriel Scherer legt Vorschläge vor, wie sein Fachgebiet Beiträge bewerten sollte.

Quellen: https://newsletter.pragmaticengineer.com/p/essay-challenge-part-2, https://www.irif.fr/~scherer/ai/position-paper/ai-position-paper.pdf

**Zwei Podcasts gehen der Frage nach, was eine Agenten-Evaluierung aussagekräftig macht.** Bei TWIML beginnt Carlos Guestrin mit einer Qualitätsschwelle und Fehlerbeispielen. Bei The Cognitive Revolution erörtert der CEO von Kradle, wie sich die Leistung mehrerer Agenten über die Zeit in Minecraft messen lässt.

Quellen: https://twimlai.com/podcast/twimlai/self-improving-ai-bends-cost-quality-curve, https://www.cognitiverevolution.ai/from-cage-to-kradle-multi-agent-real-time-evals-raising-independent-ais-w-kemal-el-moujahid/

## Hacker News

**Nutzer auf Hacker News berichteten von Werkzeugwechseln nach unerwarteten Ablehnungen.** Zu den Beispielen zählten eine Anfrage zur Ahnenforschung und ein länger laufendes Programmierprojekt. Die Threads dokumentieren Einzelerfahrungen und liefern keine Kündigungsquote.

Quellen: https://news.ycombinator.com/item?id=51002896, https://news.ycombinator.com/item?id=51002983, https://news.ycombinator.com/item?id=51010756, https://news.ycombinator.com/item?id=51000903, https://news.ycombinator.com/item?id=51004152, https://news.ycombinator.com/item?id=51002442, https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27

**Zwei Diskussionen auf Hacker News hinterfragten, wie sich Modellfortschritte belegen lassen.** Eine debattierte Googles Darstellung der Entwicklung von Gemini. In einer anderen berichtete Vals AI, bis zu 200 Agenten hätten einen kleinen Transformer ohne Gradiententraining zusammengesetzt. Seine 1,54 Bit pro Byte auf einer Stichprobe von enwik8 lagen hinter dem kleinsten GPT-2 mit 1,16.

Quellen: https://news.ycombinator.com/item?id=51012173, https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/, https://news.ycombinator.com/item?id=51005287, https://www.vals.ai/research/hand-built-language-model

**Ein Leser verglich archivierte Fassungen von Cloudflares Seite zu Responsible AI.** Ein Satz zum Training großer Sprachmodelle war verschwunden. Die geänderte Formulierung allein belegt keine Änderung der Trainingspraxis. Quelle: https://news.ycombinator.com/item?id=51016411

**Adam Larios’ Essay über KI und Mathematik rief die Antwort eines Doktoranden hervor.** Die Diskussion wägt erweiterte Forschungskapazitäten gegen die Unsicherheit darüber ab, welche Arbeit für Nachwuchsforschende bleibt.

Quellen: https://news.ycombinator.com/item?id=50989626, https://terrytao.wordpress.com/2026/12/20/ai-and-the-infinite-beach-of-mathematics/

**Ein Bericht des Guardian veranlasste Klinikbeschäftigte, Erfahrungen mit KI zu teilen.** Die Antworten liefern Beispiele aus einzelnen Stationen. Über Behandlungsergebnisse in Krankenhäusern insgesamt lassen sich daraus keine Schlüsse ziehen. Quelle: https://news.ycombinator.com/item?id=51008187

## YouTube

**Sergey Levine erörtert, ob große KI-Labore die Robotik schlucken werden.** In gesonderten Interviews sprechen Mitarbeitende von Google DeepMind und NVIDIA-Chef Jensen Huang über Modelliterationen, offene Modelle und die Kontrolle über die Hardware, auf der sie laufen.

Quellen: https://www.youtube.com/watch?v=ZEheHVY89Iw, https://www.youtube.com/watch?v=6XL5RtYNyTc, https://www.youtube.com/watch?v=RW2ExRs1U3o

**Yannic Kilcher erklärt RiRoPEs Ansatz für dünnbesetzte Attention.** Der von ihm besprochene Fachartikel ändert, wie Positionen nummeriert werden, wenn nur ein Teil des Kontexts behalten wird. Quellen: https://arxiv.org/abs/2611.37952, https://www.youtube.com/watch?v=VkgAyJrsYdA

**Ezra Klein und Meghan O’Gieblyn diskutieren, warum KI Menschen das Gefühl geben kann, verstanden zu werden.** In einem gesonderten Interview untersucht der Physiker Stephen Hsu die Überzeugungen hinter Investitionen in KI. Beide Gespräche bieten Interpretationen.

Quellen: https://www.youtube.com/watch?v=JOh46t8tfIc, https://www.youtube.com/watch?v=UO1GG2m0gew

**Forschende schildern, wie sie bei der Mathematik mit Modellen arbeiten.** Matthew Pusey berichtet vom Beweis seiner Vermutung. Thomas Kahle beschreibt den Einsatz von Programmier-Agenten in seiner eigenen Forschung. Beide sprechen auf Grundlage einzelner Fälle.

Quellen: https://www.youtube.com/watch?v=AtXum8F1sno, https://www.youtube.com/watch?v=zVtxW5CyiDU

**Drei tschechische Interviews verknüpfen den Zugang zu Modellen mit der Arbeitswelt.** Stanislav Fort spricht über eingeschränkten Zugang zu Spitzenmodellen, Tomáš Mikolov betrachtet Risiken für qualifizierte Arbeitsplätze in Europa, und Michal Kubíček argumentiert, dass bei der Preisgestaltung von Arbeit Verantwortung wichtiger werden könnte als Arbeitsstunden. Es handelt sich um Einschätzungen der Gesprächspartner.

Quellen: https://www.youtube.com/watch?v=KET77ygoVRk, https://www.youtube.com/watch?v=jLeOKgjO1D4, https://www.youtube.com/watch?v=JQMTVQffqYs

## Kurz notiert

**OpenAI veröffentlichte einen geschwärzten Sicherheitsnachweis für einen Forschungslauf.** Das Labor erklärt, Forschungsaufträge mit Inferenz müssten künftig vor Beginn über einen genehmigten Nachweis verfügen. Das veröffentlichte Dokument beschreibt das eigene Verfahren.

Quellen: https://openai.com/index/openai-safety-cases-update, https://openai.com/index/openai-safety-cases-update/

**Google DeepMind beschrieb ein System zur Prüfung von Agentenaktionen vor der Ausführung.** Es kombiniert im Code festgelegte Regeln mit einer selektiven Prüfung durch ein Modell. Die Evaluierung bezieht sich auf die Testumgebung der Autoren.

Quelle: https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/

**Anthropic meldet, 85.077 Schwachstellenberichte an Open-Source-Projekte geschickt zu haben.** Rund ein Viertel wurde nach der Zählung des Unternehmens behoben. Das Programm umfasste 594 Projekte, und ein Bericht entspricht nicht zwingend einer einzelnen, eigenständigen Sicherheitslücke.

Quellen: https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/, https://www.anthropic.com/research/oss-scanner-dec-2026

**Das US-Paket für Chip-Exportkontrollen wartet auf die Entscheidung des Präsidenten.** Der Präsident wollte sich nicht auf eine Unterschrift festlegen, während europäische Vertreter und ASML Einwände erhoben. Japan plant unabhängig davon Beschränkungen für die ausländische Nutzung von Rechenkapazität in seinen Rechenzentren.

Quellen: https://www.bloomberg.com/news/videos/2026-12-23/trump-says-he-s-looking-at-bill-curbing-chip-exports-video, https://arstechnica.com/tech-policy/2026/12/congress-just-made-it-a-lot-harder-for-trump-to-keep-his-trade-truce-with-china/, https://www.tomshardware.com/tech-industry/semiconductors/asml-and-eu-condemn-new-us-bans-on-chipmaking-equipment-for-china-warn-servicing-curbs-could-worsen-chip-shortages-and-put-ip-at-risk, https://www.theregister.com/a/5318211, https://www.thestandard.com.hk/finance/article/352090/Japan-plans-curbs-on-overseas-access-to-data-centre-computing-power

**Eine Arbeitsgruppe des Weißen Hauses argumentiert, bestehende Gesetze deckten Schäden im Zusammenhang mit KI bereits ab.** Ihr Memorandum legt eine Rechtsauffassung dar. In Großbritannien hielt die Regierung die erste Sitzung ihres Cabinet Committee on AI ab.

Quellen: https://www.freemalaysiatoday.com/category/world/2026/12/22/white-house-ai-task-force-says-us-already-has-laws-to-protect-americans, https://www.aol.com/articles/trump-task-force-says-existing-175753000.html, https://www.gov.uk/government/news/pm-chairs-first-cabinet-committee-on-artificial-intelligence-at-downing-street-monday-21-december

**Eine gemeinnützige Organisation bat Indiens Wettbewerbsbehörde, Metas WhatsApp-KI-Richtlinie zu prüfen.** In einem gesonderten US-Rechtsstreit stimmte der Eigentümer von Grammarly einem Vergleich über 3 Millionen Dollar mit Autoren zu, deren Namen in KI-Feedback erschienen waren.

Quellen: https://techcrunch.com/2026/12/22/indian-nonprofit-asks-competition-regulator-to-block-muse-on-whatsapp-unless-rival-ai-assistants-are-allowed/, https://www.theverge.com/ai-artificial-intelligence/1061790/grammarly-expert-review-ai-lawsuit-settlement

**PJMs Kapazitätsauktion für 2029/30 blieb rund 16 GW hinter dem Bedarf zurück.** Der unabhängige Marktbeobachter forderte einen Stopp neuer Anschlüsse für Rechenzentren. Die Nachfrage stieg um fast 6 GW, während rund 1 GW an neuer Kapazität hinzukam. Quellen: https://www.bloomberg.com/news/articles/2026-12-22/biggest-us-grid-watchdog-calls-for-halt-to-data-center-hookups, https://www.nrdc.org/press-releases/fifth-pjm-auction-shows-failure-adequately-manage-data-center-load-growth-and-ensure

## Wirtschaft in Kürze

**Tom’s Hardware berichtet von möglichen chinesischen Zusagen über 16 bis 22 Milliarden Dollar für Intels Chip Crescent Island.** Die Zahlen betreffen potenzielles Geschäft. Quelle: https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-reportedly-lands-up-to-usd22-billion-in-crescent-island-ai-gpu-commitments-from-chinese-cloud-giants-alibaba-bytedance-and-tencent-said-to-want-over-two-million-accelerators

**DigiTimes Research prognostiziert, dass eigene KI-Chips der Hyperscaler im Jahr 2027 häufiger ausgeliefert werden als KI-GPUs.** Die Schätzung bezieht sich auf ausgelieferte Stückzahlen. Quelle: https://www.tomshardware.com/tech-industry/artificial-intelligence/google-tpus-will-close-in-on-nvidias-hbm-share-for-ai-accelerators-next-year-report-claims-the-two-companies-will-consume-71-9-percent-of-global-hbm-supply-in-2027

**NVIDIA-Aktien fielen im Zuge eines Rückgangs im Chipsektor um 4,6 %.** Eine tschechische Nachrichtenagentur verwies auf Entwicklungen bei Exportkontrollen und eine Herabstufung der Kreditwürdigkeit. Quellen: https://hnonline.sk/finweb/financie-a-burzy/96320041-americke-akcie-oslabili-najma-u-vyrobcov-cipov, https://asia.nikkei.com/business/markets/asian-tech-stocks-slump-as-us-passes-ai-chip-export-control-bill
