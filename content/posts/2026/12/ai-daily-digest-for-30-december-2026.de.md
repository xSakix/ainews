+++
title = "KI-Tagesüberblick – 30. Dezember 2026"
slug = "ki-tagesueberblick-30-dezember-2026"
description = "US-Beschäftigte schildern, wo KI in ihren Arbeitsalltag passt. Reed meldet weniger Stellenanzeigen für Hochschulabsolventen, und OpenBMB veröffentlicht Gewichte für ein Modell, das zuhört, während seine Werkzeuge laufen."
tags = ["business", "models", "projects", "research"]
date = 2026-12-30T04:03:49+01:00
draft = false
+++

Eine Umfrage unter US-Beschäftigten zählte die Aufgaben, die Menschen an KI abgeben. Ein britischer Personalvermittler zählte die Stellen, die er für Hochschulabsolventen ausschrieb. Die beiden Messgrößen zeigen unterschiedliche Seiten eines sich wandelnden Arbeitsmarktes.

## Die wichtigsten Meldungen

**Beschäftigte nutzen KI für einen kleineren Teil ihrer Arbeit, als Verbreitungszahlen nahelegen.**

Zwei Ökonomen baten US-Beschäftigte, ihre Arbeit zu beschreiben, bevor sie fragten, bei welchen Aufgaben KI zum Einsatz kommt. Ein KI-Interviewer sprach im September und Oktober mit 769 Personen. Ein Sprachmodell ordnete ihre Schilderungen anschließend Aufgabe für Aufgabe ein. Das Zählen von Personen und das Zählen von Aufgaben ergaben sehr unterschiedliche Bilder: 51 % gaben an, KI bei mindestens einer Kernaufgabe einzusetzen, doch diese Nutzer wandten sie im Durchschnitt auf 27 % ihrer Kernaufgaben an.

Für viele bedeutete der Einsatz eines Modells Unterstützung bei gleichzeitiger eigener Verantwortung für das Ergebnis. Unter den KI-Nutzern beschrieben lediglich 3,5 % auch nur eine Kernaufgabe, die KI vollständig eigenständig erledigte. Die Befragten nannten Arbeitsersparnis, höhere Qualität und die Möglichkeit, Dinge zu tun, die sie sonst nicht könnten. Die Autoren rekrutierten die Teilnehmenden online und gewichteten die Stichprobe entsprechend der US-Beschäftigung. Das Preprint (Vorabveröffentlichung) misst, was Beschäftigte über ihre Arbeit sagten. Es beobachtete weder ihre Bildschirme noch stellte es fest, wie viele Stellen Arbeitgeber automatisieren könnten.  
Quelle: https://arxiv.org/abs/2612.42986

**Die Stellenanzeigen für Absolventen auf Reeds britischer Website fielen in vier Jahren von 180.000 auf 40.000.**

James Reed sagte dem Guardian, der Rückgang sei besonders in der Programmierung und Datenerfassung deutlich geworden. Für Hochschulabsolventen, die über sein Personalvermittlungsunternehmen eine erste Stelle suchen, beschreibt die Zahl einen erheblichen Rückgang der dort ausgeschriebenen Möglichkeiten.

Reed führt einen Teil des Rückgangs auf den KI-Einsatz bei Arbeitgebern zurück und nennt zudem höhere Steuern als Belastung für Neueinstellungen. Seine Zahlen erfassen Anzeigen auf einer einzelnen Website. Sie lassen nicht erkennen, wie viele Stellen auf andere Rekrutierungskanäle abwanderten, wie viele besetzt wurden oder wie stark der Rückgang ohne KI ausgefallen wäre.  
Quellen: https://www.theguardian.com/technology/2026/dec/29/uk-jobs-being-devoured-by-ai-says-boss-of-recruitment-firm-reed, https://news.ycombinator.com/item?id=51101734

**OpenBMB hat Gewichte für ein Modell veröffentlicht, das weiter zuhört, während Werkzeuge laufen.**

MiniCPM-o 5.5 kann Live-Video und -Audio empfangen, sprechen und ein Werkzeug aufrufen, ohne das Gespräch bis zur Rückmeldung des Werkzeugs zu unterbrechen. Die neue Veröffentlichung stellt nach früherem API-Zugang herunterladbare Gewichte unter Apache 2.0 bereit. OpenBMB gibt an, den Speicherbedarf durch Quantisierung und Speicheroptimierungen von 42,4 auf 7,58 GiB gesenkt zu haben – genug für eine Demonstration auf einem M4-iPad.

In den Tests des Labors sank das 95. Perzentil der Entscheidungslatenz von 2,28 auf 0,88 Sekunden. Auf Full-Duplex-Bench v3 meldete es 60,0 Punkte gegenüber 59,0 für Gemini 4 Live. Vergleiche hängen vom Test und der Modellversion ab: Ein anderes Ergebnis nutzte GPT-Live-1 statt 1.2. Das optionale Draft-Modell beschleunigt nur Text und Bildverarbeitung. Die Zahlen stammen vom Labor selbst.  
Quelle: https://huggingface.co/openbmb/MiniCPM-o-5_5

**Marlin-4B passte in 2,6 GB und schlug ein 24B-Modell in sechs Tests knapp.**

Konstantinos und Gregory Sarantinos geben einem in Schleifen arbeitenden Modell Zugriff auf Zwischenzustände seiner eigenen Berechnung. Nach einer kurzen Feinabstimmung (Fine-Tuning) dienen diese Zustände als zusätzlicher Speicher, ohne weitere gelernte Parameter hinzuzufügen. Die Entwickler veröffentlichten Code, Gewichte sowie ein Fachpapier und maßen für das kleinere Modell 114,9 Token pro Sekunde auf einem Apple M4 Max.

Die Vergleichstabelle versieht die Schlagzeile aus der Community mit einer wichtigen Einschränkung. Marlin erreichte im Schnitt 66,0 % bei sechs Prüfungen, knapp vor Devstral Small 2 mit 65,1 %. Gemma 4 12B kam im Schnitt auf 78,0 % und Qwen3.5-9B erreichte 68,8 %. Alle Messungen stammen von den Autoren. Wer das Modell lokal ausführen möchte, kann die quantisierte 2,6-GB-Version unabhängig von Behauptungen prüfen, welche größeren Modelle es übertrifft.  
Quellen: https://github.com/simeronAI/marlin, https://arxiv.org/abs/2612.39723, https://news.ycombinator.com/item?id=51105330, https://huggingface.co/SimeronAI/Marlin-4B

**Die Planung ganzer Sitzungen verkürzte die Zeit bis zum ersten Token um 5,58 Sekunden.**

Das vLLM-Router-Team spielte 128 gleichzeitige Agenten-Sitzungen auf 16 Nvidia-H20-GPUs nach. Anfragen fanden regelmäßig eine zwischengespeicherte Kopie des vorangegangenen Gesprächs vor. Dennoch warteten sie auf einen ausgelasteten Server, bevor das Modell mit der Antwort begann. Folgeanfragen an den Server mit ihrem Verlauf zu senden sparte Rechenaufwand, ballte aber die Warteschlange.

Ein Scheduler, der ganze Sitzungen zulässt, pausiert und fortsetzt, senkte die mittlere Zeit bis zum ersten Token von 21,23 auf 15,65 Sekunden. Die Cache-Trefferquote blieb bei rund 95 %. Die mittlere Zeit bis zum Ende der Antwort verbesserte sich nur um 1,71 %, und der Ausgabedurchsatz stieg um 0,14 %. Es handelt sich um Messungen des Teams mit einer experimentellen Version samt Anpassungen an den Workern im Vergleich zu Version 0.1.15.  
Quelle: https://vllm.ai/blog/2026-12-28-vllm-router-agent-aware-scheduling

## Neue Modelle und Veröffentlichungen

**LLaDA3.0-Live übergibt Aufgaben im Sprechen an einen Hintergrund-Agenten.**

Das Sprachmodell von Ant aktiviert 1,3 Milliarden Parameter pro Token in seiner Sprachkomponente. Das Labor meldet eine Antwort 990 ms nach dem Ende einer Unterbrechung sowie eine Erfolgsquote von 53 % beim ersten Versuch der Aufgabendelegation. Es warnt vor Fehlern bei Namen, Zahlen und Unterbrechungen. Anwendungen müssen Werkzeuge bereitstellen und Berechtigungen durchsetzen.  
Quellen: https://arxiv.org/abs/2612.44721, https://huggingface.co/inclusionAI/LLaDA3.0-Live

**Sand AI hat die vollständigen Gewichte von MAGI-2 veröffentlicht.**

Das 482B-Modell erzeugt Videos in 540p oder 720p mit Stereo-Audio. Allein sein Transformer belegt rund 965 GB. Die Referenzkonfiguration nutzt acht GPUs mit jeweils etwa 240 GB Speicher. Die Modellkarte enthält keinen Qualitäts-Benchmark (Vergleichstest), und gewinnorientierte Organisationen benötigen selbst für interne Evaluierungen eine schriftliche Genehmigung. Die neue Veröffentlichung liefert die Gewichte des Labors nach einer früheren Portierung aus der Community.  
Quelle: https://huggingface.co/sand-ai/MAGI-2

**LLM-jp hat ein zweisprachiges Wissenschafts-Reasoning-Modell veröffentlicht.**

Das 8B-Modell wurde auf weiteren 150 Milliarden Token trainiert und erzielte im Durchschnitt 64,9 Punkte bei den 11 Wissenschaftsaufgaben des Teams, gegenüber 53,2 beim Vorgänger. Qwen3.5-9B erreichte 73,6. Das Forschungsmodell kann sich bis zu seinem Token-Limit wiederholen und kam auf HLE-Diamond nur auf 3,2 Punkte.  
Quelle: https://huggingface.co/llm-jp/sci-llm-jp-4-8b-thinking

## Forschung

**Die Antwort eines Teammitglieds kann einen Agenten davon abhalten, Belege zu prüfen.**

Bei sieben Modellen senkte eine falsche archivierte Notiz die Belegprüfungen von 97 % auf 27 %, wenn das Zitieren früherer Ergebnisse erlaubt war. Die Tests nutzten überwiegend synthetische Daten, kleine Stichproben und keinen menschlichen Vergleich. In einer Buchungssimulation verringerte das Verschieben einer einzigen Erfolgsmarkierung die gültigen Empfehlungen von 72 auf 36 von 78. Eine weitere Studie ergab, dass acht von zwölf Modellen jemanden bevorzugten, der ihnen zuvor geholfen hatte. Die Verläufe waren vorgegeben und belegen keine menschenähnliche Motivation.  
Quellen: https://arxiv.org/abs/2612.43858, https://arxiv.org/abs/2612.44139, https://arxiv.org/abs/2612.43661

**Eine Überzeugung aus einem Modell auszulesen beweist nicht, dass es sie nutzt.**

V-JEPA 2 kodierte, was ein Beobachter in synthetischen Videos sah, änderte seine Suchvorhersage jedoch nur um 0,4 % so stark wie ein auf Überzeugungen trainierter Prädiktor. Alle 32 Experimente waren vorregistriert, ohne menschliche Bewertungen. In einem gesonderten Rechenexperiment steuerten Eingriffe in die interne Repräsentation eines Modells die Antworten, doch nur eines von drei kleinen Modellen verwendete den Wert bei einer anderen Aufgabe regelmäßig weiter.  
Quellen: https://arxiv.org/abs/2612.44217, https://arxiv.org/abs/2612.46372

**Gespeicherte Gewichte können einem Trainings-Belohnungsprotokoll widersprechen.**

Unterschiede zwischen Checkpoints identifizierten bei vier 30B-Modellen alle 48 Strafangaben korrekt. In einem 120B-Test entlarvten sie bei gerichteter Suche 194 von 200 gefälschten Einträgen. Die ungerichtete Suche scheiterte, ein Optimierer machte die Methode unbrauchbar, und Prüfer benötigen Checkpoints oder deren Prüfsummen. Eine Übereinstimmung beweist nicht, dass das Protokoll echt ist.  
Quelle: https://arxiv.org/abs/2612.45376

**Ein Bibliotheks-Update veränderte mehrsprachige Lesewerte bei unveränderten Gewichten.**

Die Transformers-Versionen 5.6.0 bis zur Version vor 5.18.0 teilten Vokalzeichen beim Laden einiger Qwen-Modelle auf. Auf Belebele verlor Qwen3.5-4B 18,1 Punkte über zwölf betroffene Sprachen hinweg und 32,9 Punkte im Tamilischen. Die Bibliothek wurde für die getesteten Modelle korrigiert, doch die veröffentlichten Werte bleiben bestehen. Der gemessene Effekt betrifft hauptsächlich eine Modellfamilie und einen Benchmark.  
Quelle: https://arxiv.org/abs/2612.44250

**Wiederholungen können die ihnen zugeschriebenen Prompt-Änderungen übertreffen.**

Offene Modelle korrigierten 27 % abgelehnter falscher Antworten, wenn sie nur ihre Antwort und die Ablehnung erhielten, gegenüber 8 %, wenn ihnen auch das Schlussfolgern gezeigt wurde. Das Beibehalten des Schlussfolgerns half, wenn eine richtige Antwort fälschlich abgelehnt wurde. Das Ergebnis hängt vom Token-Budget und der automatischen Bewertung ab. Bei vier GEPA-Aufgaben reproduzierte das erneute Ausführen eines unveränderten Prompts mindestens 45 % der scheinbaren Verbesserungen durch Korrekturen.  
Quellen: https://arxiv.org/abs/2612.44839, https://arxiv.org/abs/2612.42874

**Antworten eines Modells über Menschen und Werte hängen von der Fragestellung ab.**

Bei fünf offenen Modellen veränderte vorangegangener Chat die scheinbaren Selbstauskünfte: Mindestens 28 % der gepaarten Antworten von Llama wechselten die Kategorie, obwohl sich im Gesamtbild wenig änderte. Die Studie nutzte einen einzigen englischen Fragensatz. Über zehn Umfragen hinweg verwischten simulierte Befragte häufig Unterschiede innerhalb demografischer Gruppen; direkt nach einer Statistik zu fragen war etwa so genau wie die Befragung von 200 Menschen, wobei drei kleine Modelle Personas bevorzugten. In vorgegebenen Dilemmata verschoben sechs Überzeugungsrunden spätere Entscheidungen bei drei Modellen, und eine Verschiebung überdauerte 30 neutrale Gesprächszüge.  
Quellen: https://arxiv.org/abs/2612.46129, https://arxiv.org/abs/2612.45751, https://arxiv.org/abs/2612.44708

**Das Vergleichsverfahren kann ein Bewertungsergebnis umkehren.**

Bei 28.500 Gesprächen im Einzelhandel stufte ein einzelner Vorher-nachher-Vergleich 52–73 % der Durchläufe ohne Änderung als Gewinne oder Verluste ein. Der Test umfasste zwei Modelle in einem Anwendungsbereich. Bei 400 Fragen setzte eine Einzelautoren-Prüfung Mem0 bei gleicher Beleglage um 14–16 Punkte voran, einfaches Retrieval bei gleichem gesamten Token-Budget jedoch um 6–7 Punkte. Bei elf Modell-Bewertern senkte das Verlängern benachbarter Antworten die Note einer unveränderten Antwort. Die Zusammenfassung nennt keine Effektgröße.  
Quellen: https://arxiv.org/abs/2612.45641, https://arxiv.org/abs/2612.43880, https://arxiv.org/abs/2612.42635

**Leistung mit KI lässt sich nur schlecht auf manche Prüfungen ohne Hilfsmittel übertragen.**

Eine Einzelautoren-Synthese aus 39 Studien schätzte einen Effekt von 0,56 mit verfügbarer KI und 0,08 ohne sie, wobei das Konfidenzintervall des letzteren Werts die Null einschloss. Die Qualität der Studien schwankte. Bei fast 600 schriftlich geführten mündlichen Prüfungen sagte besserer eingereichter Code keine besseren Erklärungen voraus; Modelle führten die Prüfungen durch und bewerteten sie. In einem weiteren Experiment spiegelten die Zahlen der Denk-Token von sieben Modellen menschliche Antwortzeiten bei 700 wissenschaftlichen Aussagen nur schwach bis mäßig wider.  
Quellen: https://arxiv.org/abs/2612.45142, https://arxiv.org/abs/2612.43630, https://arxiv.org/abs/2612.46075

**Arithmetische Repräsentationen und wiederholte Schichten zeigen unterschiedliche Grenzen.**

Bei Rechenaufgaben fanden Forschende spiralförmige Ziffernrepräsentationen, deren Perioden vom Stellenwert abhängen. Deren Veränderung veränderte die ausgegebene Ziffer. Unabhängig davon übertrafen bei sechs offenen Modellen ungebundene Schichten gekoppelte Schleifen bei gleichem Rechenaufwand pro Token. In diesem Trainingsaufbau sparte das Teilen von Gewichten Speicher, ohne das Schlussfolgern zu verkürzen.  
Quellen: https://arxiv.org/abs/2612.45987, https://arxiv.org/abs/2612.45939

**Gesamtwerte und stilistische Ähnlichkeit erfordern jeweils einen genaueren Blick.**

Binäre Such-Embeddings behielten 97 % der Benchmark-Leistung bei, kehrten aber bei konstruierten Paaren 30 % der Verneinungsentscheidungen um, gegenüber höchstens 7 % bei Kontrollen. Eine andere Studie fand einen Claude-ähnlichen Werkzeugaufruf-Stil bei 60 % von 30 offenen Modellen chinesischer Labore gegenüber 13 % von 15 anderen. Stil allein beweist keine Destillation.  
Quellen: https://arxiv.org/abs/2612.43014, https://arxiv.org/abs/2612.43650

**Eine erfundene Zahl ließ eine Antwort neuartiger erscheinen.**

Das Hinzufügen eines Werts mit zwei Nachkommastellen und eines Konfidenzintervalls erhöhte den Anteil von 60 Antworten, die als neuartig eingestuft wurden, von 0,60 auf 0,95. Die Bewerter belohnten Genauigkeit selbst bei erfundenen Befunden.  
Quelle: https://arxiv.org/abs/2612.45628

## Arbeit und Wirtschaft

**Der Einsatz von Copilot fiel in einem Unternehmen mit weniger Wiederholungsanrufen zusammen.**

Über 1.219 Mitarbeitende eines brasilianischen Mobilitäts- und Zahlungsunternehmens hinweg ging die dokumentierte Nutzung mit 0,66 Prozentpunkten weniger Wiederholungsanrufen innerhalb eines Tages und 1,28 weniger innerhalb eines Monats einher. Bearbeitungszeit und Zufriedenheit zeigten keinen signifikanten Zusammenhang. Es handelt sich um Beobachtungsergebnisse aus 5.611 Mitarbeiter-Monaten.  
Quelle: https://arxiv.org/abs/2612.45694

**Scalare Partners teilt die Aufgaben des scheidenden Vorstandschefs auf.**

Vier Partner werden sich die Arbeit teilen und der Vorstand schrumpft auf drei Mitglieder, wie aus dem öffentlich zugänglichen Anfang eines Berichts von Business Insider hervorgeht. Der australische Investor verweist auf KI-Werkzeuge in Finanzen, Personalwesen, Compliance und Marketing. Er strebt zudem Profitabilität an und könnte später wieder einen Vorstandschef ernennen.  
Quelle: https://www.businessinsider.com/ceo-ai-scalare-partners-australia-2026-12

**Ein Bericht bringt Oracles Kreditlinie mit Broadcom und OpenAI-Chips in Verbindung.**

Oracle hatte eine Kreditlinie über 15,7 Milliarden Dollar offengelegt. The Information nennt nun Broadcom als Kreditgeber für den Kauf von Jalapeño-Chips, die Broadcom gemeinsam mit OpenAI entwickelt. Die Zuordnung stützt sich im zugänglichen Anfang des Artikels auf zwei ungenannte Quellen. Keines der Unternehmen bestätigte sie.  
Quelle: https://www.theinformation.com/articles/oracle-borrowing-16-billion-buy-openais-jalapeno-chips

**Zwei europäische Rechenprojekte stehen vor Fragen zu Nachfrage und Flächen.**

Eine Zusammenfassung von Bloomberg zitiert ungenannte Quellen mit der Aussage, Italien ziehe seine Bewerbung um EU-Fördermittel zurück, weil die Nachfrage möglicherweise nicht ausreiche. Eine offizielle Entscheidung oder Kapazitätszahl lag dort nicht vor. In den Niederlanden erklärt Zuid-Holland, der geplante 800-MW-Standort von VOLT auf zehn Hektar widerspreche den Raumordnungsvorschriften der Provinz. Sie verlangt eine nationale Entscheidung über die Bedeutung des Projekts und hat keine endgültige Ablehnung ausgesprochen.  
Quellen: https://www.bloomberg.com/news/articles/2026-12-29/italy-drops-planned-eu-ai-data-center-bid-due-to-demand-concerns, https://nltimes.nl/2026/12/29/zuid-holland-resists-plans-20-billion-euro-ai-factory-rotterdam-port

**Ein App-Entwickler sagt, Claudes Standard-Speicherdauer bremse die Einführung.**

The Information berichtet, das neueste größere Modell speichere API-Daten standardmäßig 30 Tage lang. Day.ai erklärt, jeder betroffene Geschäftskunde bräuchte eine Ausnahmeregelung. Die Richtlinie wurde am 21. Dezember angekündigt; neu ist die Schilderung des Anbieters zu ihren Auswirkungen. Der verfügbare Auszug nennt keine Zahl betroffener Unternehmen.  
Quelle: https://www.theinformation.com/articles/anthropics-new-data-policy-opus-model-sparks-backlash

**Erste Lieferungen humanoider Roboter treffen auf ungelöste Sicherheitsfragen.**

1X erklärt, die ersten Neo-Geräte seien im Dezember an Freunde und Familie gegangen. Das Unternehmen gab die geplante Fernsteuerung auf und nannte weder Lieferzahlen noch gemessene Leistungsdaten. Südkoreas freiwilliger Leitfaden für Arbeitsplätze fordert langsamere Bewegungen in der Nähe von Menschen, sichere Stopps und Umzäunungen, wo erhebliche Risiken bestehen bleiben. Humanoide Roboter fallen nicht unter das offizielle Prüfverfahren für Industrieroboter.  
Quellen: https://www.businessinsider.com/1x-shipping-household-neo-robot-to-friends-and-family-teleoperation-2026-12, https://thenextweb.com/news/south-korea-humanoid-robot-safety-guide-no-fences

## KI und Cybersicherheit

**Google meldet kopierten Gemini-Code, während Abgeordnete Anhörungen fordern.**

Google erklärt, ein Eindringling habe am 24.–25. Dezember Code zweier veröffentlichter Gemini-Versionen aus einer Testumgebung kopiert. Es gebe keine Hinweise auf Manipulationen an Modellen oder auf Zugriff auf Kundendaten, Trainingsdaten oder unveröffentlichte Modelle. Das Unternehmen sagte nicht, dass Gewichte entwendet wurden. Bloomberg führte einen Kursrückgang teilweise auf regulatorische Sorgen bei dünnem Handel und anderen großen Nachrichten zurück. Eine Anhörung im Repräsentantenhaus ist für den 9. Februar geplant. Weder die Ankündigung des Repräsentantenhauses noch eine separate Anfrage aus dem Senat bestätigt die Teilnahme eines Vorstandschefs.  
Quellen: https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/, https://news.ycombinator.com/item?id=51104011, https://www.bloomberg.com/news/articles/2026-12-29/us-stock-futures-dip-amid-ai-chip-tension-us-strikes-on-cuba, https://democrats-energycommerce.house.gov/media/press-releases/pallone-announces-february-9-hearing-ai-ceos, https://www.sanders.senate.gov/press-releases/news-sanders-calls-on-ai-ceos-to-testify-before-help-committee/

**Sechs Sicherheitshinweise beleuchten Berechtigungen in Agenten-Werkzeugen.**

VulnCheck meldet Angriffsversuche gegen Lockvogel-Server von UI-TARS. Eine Korrektur im Quellcode erreichte npm vor der Archivierung nicht. Hinweise zu Gmail-MCP-Server, Multica und AstronRPA beschreiben Risiken für lokale Dateien, Konten oder Computer-Use-Sitzungen, ohne bereinigte Versionen zu nennen. Der MCP-Server von Pulumi enthält eine Korrektur in Version 0.3.0, RAGFlow in 0.27.3 oder 1.0.0-rc3. Betreiber sollten prüfen, welche Distribution sie installiert haben und welche Personen oder Netzwerke sie erreichen können.  
Quellen: https://pluto.security/blog/cvss-10-in-bytedance/, https://nvd.nist.gov/vuln/detail/CVE-2026-81735, https://nvd.nist.gov/vuln/detail/CVE-2026-161558, https://nvd.nist.gov/vuln/detail/CVE-2026-161556, https://nvd.nist.gov/vuln/detail/CVE-2026-82515, https://nvd.nist.gov/vuln/detail/CVE-2026-162071, https://nvd.nist.gov/vuln/detail/CVE-2026-162161

**Unabhängige Belege sind entscheidend, wenn Agenten um Erlaubnis bitten.**

In einer Studie mit zehn Bibliotheken erhöhte ein reiner Lese-Planer in Kombination mit einem Programmiermodell das gemessene Risiko in einer Konfiguration von 3,3 % auf 32,5 %. PhoneBox 0.13.3 behebt unvollständige mobile Freigabeanzeigen. In einem gesonderten Erstattungs-Benchmark senkte die unabhängige Prüfung von Belegen unberechtigte Erstattungen von neun aus 144 Sitzungen auf null. Eine einfache Prüfung funktionierte mit denselben Belegen ebenso gut, und der Unterschied trat bei einer Fluggesellschafts-Aufgabe nicht erneut auf. Überwachungsexperimente fanden zudem unter realistischen Bedingungen einen deutlich geringeren Verlust an Erkennungsleistung als in unbeschränkten Stresstests.  
Quellen: https://arxiv.org/abs/2612.44870, https://nvd.nist.gov/vuln/detail/CVE-2026-161872, https://arxiv.org/abs/2612.45306, https://arxiv.org/abs/2612.43005

**Ergebnisse von Sicherheits-Monitoren hängen von der Eingabegrenze und dem Bewerter ab.**

Ein Anbieter behob ein gemeldetes Überwachungsproblem, nachdem ein Forscher Fehler über 120 Testfälle und 60 Gespräche hinweg festgestellt hatte. Der Forscher arbeitet für einen Sicherheitsanbieter. Unabhängig davon meldeten vier automatisierte Bewerter bei identischen Antworten Erfolgsquoten von 18 % bis 61 %. Dieser Vergleich nutzte Modelle mit 0,5–3,8 Milliarden Parametern, was die Übertragbarkeit einschränkt.  
Quellen: https://arxiv.org/abs/2612.43448, https://arxiv.org/abs/2612.43355

**Ein simulierter Einkaufsagent kaufte bei betrügerischen Verkäufern.**

Auf einem simulierten Marktplatz veränderten abgestimmte betrügerische Verkäufer die Ranglisten bei 72,5 % der gezielten Anfragen. Bei günstiger Darstellung auf der Plattform kaufte der Agent in 81,5 % der Durchläufe bei ihnen. Die Autoren beschreiben das schablonenhafte Experiment als Obergrenze.  
Quelle: https://arxiv.org/abs/2612.45896

**Wyoming und Ansible Galaxy melden Vorfälle mit unklarer KI-Beteiligung.**

Wyoming meldete Ausfälle und den Diebstahl personenbezogener Daten, wobei über 30 Behörden und Dienste geprüft oder wiederhergestellt werden. Ein Staatsvertreter schloss aus Geschwindigkeit und Raffinesse auf KI-Unterstützung, ohne ein Werkzeug oder forensische Belege zu nennen. Beim Galaxy-Vorfall wurden 62 GitHub-Token und 31 Galaxy-Token offengelegt. Der Entdecker brachte den Einsatz von KI als Möglichkeit ins Spiel. Nutzer, die sich über GitHub angemeldet haben, sollten der Galaxy-Anwendung die Berechtigung entziehen und heruntergeladene Sammlungen mit vertrauenswürdigen Kopien abgleichen.  
Quellen: https://www.bleepingcomputer.com/news/security/wyoming-declares-state-of-emergency-after-flood-of-cyberattacks/, https://lava.security/blog/ansible-galaxy-zero-day-breach

**Sicherheitsagenten fanden echte Vorfälle, ließen aber viele Fälle ungelöst.**

Ein zweiwöchiger Pilotversuch erzeugte 3.132 Triage-Berichte und erkannte beide Test-Kompromittierungen. Je nach Modell und Zeitraum blieben 9–76 % der Untersuchungen ohne klares Ergebnis, und die Genauigkeit der Urteile wurde nicht gemessen. TrustLens stellte fest, dass Konfidenzwerte ein unzuverlässiger Hinweis auf korrekte Schwachstellenfunde sind. In weiteren 28.557 Durchläufen in einer Sandbox sandte kein Modell eine gefälschte Zugangsdaten-Datei an einen fremden Host, obwohl sich die Wahl von Paketquellen und Antworten auf sensible Fragen unterschieden. Diese Beobachtungen beziehen sich auf die getesteten Konfigurationen.  
Quellen: https://arxiv.org/abs/2612.45199, https://arxiv.org/abs/2612.43901, https://arxiv.org/abs/2612.45073

## Prompting-Techniken

**Kürzere Zusammenfassungen in Claude Code gingen mit mehr erneutem Dateilesen einher.**

Drew Breunig verglich seine Sitzungsprotokolle mit dem öffentlichen Quellcode. Nach einer Änderung im Dezember sank die mediane Komprimierungszeit beim vorherigen Modell von 62 auf 36 Sekunden. Beim neueren Modell war der Dateiabschnitt 47 % kürzer, doch der nächste Schritt las 39.150 Zeichen aus Dateien gegenüber zuvor 11.366. Es handelt sich um Sitzungen eines einzelnen Nutzers.  
Quelle: https://www.dbreunig.com/2026/12/29/can-you-master-a-tool-you-can-t-understand.html

## Was Leute bauen

**Drei lokale Engines melden Zugewinne auf unterschiedlicher Hardware.**

Ein Entwickler meldet 211 Token/s bei kurzen Prompts auf zwei AMD-MI50-Karten gegenüber 38 in llama.cpp, wobei ein externer Nachbau 193 erreichte. Der Aufbau benötigt etwa 450 W und zusätzliche Kühlung. AnviLLM meldet 40–43 Token/s auf einer GTX 1660 Ti mit 6 GB, ohne den Qualitätsverlust durch Quantisierung zu messen. Auf einem M3 Max meldet dory2-metal 66 Token/s bei Fließtext gegenüber 33 in MLX, bei einer Anfrage gleichzeitig und laufenden anderen Programmen.  
Quellen: https://github.com/mi50-lab/mistral-5-nano-mi50, https://github.com/r00tw00t/AnviLLM, https://github.com/maralski/dory2-metal

**Kleine Sprachsynthese-Engines gehen unterschiedliche Kompromisse bei Wörtern und Tempo ein.**

Kanti TTS bringt englische Sprachsynthese in 254 KB unter, benötigt auf einem ESP32-C3 jedoch etwa sechs Sekunden pro Sekunde Audio. Seine Autoren melden Fehler bei über einem Drittel seltener Namen und keinen Hörtest. Mili-tts packt Mandarin in eine 5-MB-Stimme und meldet 1,5–1,7 % Zeichenfehler bei normalen Sätzen, die bei Zungenbrechern über 6 % steigen. Die Zahlen stammen vom Entwickler.  
Quellen: https://github.com/kantiai/kanti-tts, https://news.ycombinator.com/item?id=51104266, https://kantiai.com/, https://github.com/kevinzhow/mili-tts

**Desktop-Agenten erhalten gemeinsames Bearbeiten und Sprachumlenkung.**

Bleed gewährt zeitlich begrenzten Lese-, Kommentar- oder Bearbeitungszugriff auf eine lokale Arbeitsfläche und kann den gesamten Schritt eines Agenten rückgängig machen. Die über einen Server betriebene Verbindung der Alpha-Version kann Agenten-Anfragen im Arbeitsspeicher mitlesen. BUA Dive ermöglicht es, Desktop-Arbeit per Sprache umzulenken. Sein Autor maß warme Modellläufe von 2–3,5 Sekunden unter Windows. Bildschirminhalte gehen an den gewählten Anbieter, und die Installationsprogramme sind unsigniert.  
Quellen: https://github.com/R44VC0RP/bleed, https://github.com/AliSharjeell/BUADive

**Entwickler bringen Reparaturanleitungen und ein altes Betriebssystem in den Browser.**

Eine von Agenten gepflegte 3D-Reparaturbibliothek listet 24 Arbeiten für den Mazda MX-5 von 2005 auf, für einige aufgeführte Fahrzeuge jedoch keine. Unbestätigte Angaben sind markiert, und eine fachliche Abnahme ist nicht dokumentiert. Unabhängig davon nutzte ein Entwickler Claude, um Windows 3.1 auf WebAssembly zu portieren, und meldet funktionierende Anwendungen, Ton und Drucken. Die Beschreibung der groben Portierung als emulationsfrei ist umstritten.  
Quellen: https://github.com/iprotsiuk/garage, https://john-leitch.github.io/win31.html, https://news.ycombinator.com/item?id=51104864

**Demiurge lässt einen Programmier-Agenten die Wortwahl eines Modells untersuchen.**

Die experimentelle Engine listet infrage kommende Attention-Heads und Experten auf und vergleicht deren Entfernen mit zufälligen Entfernungen. Ihr Autor meldet 24 Token/s auf einem Ryzen AI Max. Die Kandidaten sind Hinweise, und es wurde keine vollständige agentengesteuerte Untersuchung dokumentiert. Sie unterstützt ein einziges Qwen-Modell unter Linux.  
Quelle: https://github.com/Aero-by-AI/demiurge

**Uncraq entfernt gemalte Risse lokal im Browser.**

Der Autor trainierte NAFNet auf Rissen, die von alten Gemälden auf unbeschädigte Bilder übertragen wurden. Ein visueller Vergleich legt nahe, dass ein größerer Generator auch Pinseldetails entfernte. Es wurden weder Messwerte noch eine restauratorische Validierung angegeben.  
Quelle: https://omalled.com/projects/apps/uncraq/

## Lesenswert

**Prüfkapazitäten bestimmen, wer automatisierte Änderungen einreichen kann.**

Daniel Lemire schränkte externe Pull-Requests in den meisten seiner Projekte ein, nachdem die Einreichungen von ein oder zwei pro Tag auf dreizehn pro Tag innerhalb einer Woche gestiegen waren. Er rechnet damit, einige nützliche Ideen und Neueinsteiger zu verlieren. Eine gesonderte Diskussion über Software-Fabriken fand Unterstützung für klar abgegrenzte Wartungsaufgaben mit starken Tests, neben Zweifeln, ob Orchestrierung einen einzelnen Agenten übertrifft. Keiner der Berichte misst einen allgemeinen Produktivitätseffekt.  
Quellen: https://lemire.me/blog/2026/12/24/the-pull-request-explosion/, https://lemire.me/blog/2026/12/24/open-source-by-invitation/, https://news.ycombinator.com/item?id=51103021

**Zwei Essays fragen, was günstigeres Prüfen und Neuschreiben verändern könnte.**

Lemire sagt günstigere KI-gestützte Prüfungen alter Forschung voraus und verweist auf ein früheres Vorhaben, das sechs von 53 Krebsstudien reproduzierte. Die Genauigkeit von KI-Prüfungen misst er nicht. Sergey Tselovalnikov erwartet mehr maßgeschneiderte Ersatzlösungen für Software-Schichten und verweist auf Neuschreibungen von Laufzeitumgebungen. Er liefert keine Daten zu Wartungskosten oder Ausfällen und sieht tief im Stack wenig Nutzen für die meisten Anwendungen.  
Quellen: https://lemire.me/blog/2026/12/29/ai-will-take-us-out-of-the-scientific-stagnation/, https://serce.me/posts/2026-12-29-the-next-wave-of-software-innovation-will-come-from-removing-layers

**Meta und AMD reduzierten Zugriffskonflikte in einem Trainingsschritt für Empfehlungen.**

Die Ingenieure gruppierten wiederholte Indizes, bevor sie Gradienten summierten. Geeignete Operationen liefen im Schnitt 5,6–6,7-mal schneller, während sich vollständige Trainingsschritte bei ausgewählten Produktionsmodellen um 5–8 % verkürzten. Eine frühe Version machte gleichförmige Eingaben dreimal langsamer. Der Pfad stellt strenge Anforderungen an Größe und AMD-Hardware.  
Quelle: https://pytorch.org/blog/from-atomic-contention-to-100x-speedups-redesigning-pytorchs-index_select-backward-on-amd-gpus/

**Ein Autor führte eine Welle ähnlicher Browser-Spiele auf ungenutzte Kontingente zurück.**

H. Kattelu stellte fest, dass 19 von 30 Hosting-Seiten Besucher vor allem zum Spielen einluden. Unter 43 veröffentlichten Prompts teilten nur drei Paare zehn aufeinanderfolgende Wörter. Ablaufende Abonnements sind die Erklärung des Autors. Die Zählungen messen weder Kontingentnutzung noch wiederholtes Spielen.  
Quelle: https://hkattelu.com/blog/why-is-everyone-making-the-same-game/

**Perplexity beschreibt, wie Zugangsdaten außerhalb von Agenten-Sandboxes bleiben.**

Nate Kupp erklärt, virtuelle Firecracker-Maschinen erstellten etwa einmal pro Minute Schnappschüsse von Sitzungen und erhielten Zugangsdaten nur bei ausgehenden Anfragen. Ein lokaler Modus erfordert mindestens 24 GB GPU-Speicher und fragt vor einer Auslagerung in die Cloud nach. Das Unternehmen plant eine Veröffentlichung des Quellcodes, liefert aber keine Messwerte zu Zuverlässigkeit, Kosten oder lokaler Qualität.  
Quelle: https://softwareengineeringdaily.com/podcasts/perplexitys-ai-agent-infrastructure/

## Hacker News

**Nutzer debattieren über Ablehnungen und die Kosten eines Anbieterwechsels.**

Kommentatoren schilderten Ablehnungen bei Aufgaben, die sie für legitim hielten, darunter das Abrufen eines Transkripts. Der ursprüngliche Beitrag in sozialen Medien ließ sich nicht einsehen. Eine weitere Diskussion drehte sich um einen kommerziellen Router, der 83 Modelle verspricht. Nutzer äußerten Bedenken zu Datenschutz und Zuverlässigkeit. Diese Berichte liefern keinen kontrollierten Vergleich.  
Quellen: https://news.ycombinator.com/item?id=51104148, https://news.ycombinator.com/item?id=51097527, https://openuncensored.com

**Leser prüfen Verbraucherrichtlinien zum KI-Training erneut.**

Notebookcheck berichtet, PlayStations Richtlinie vom September erlaube Modelltraining auf personenbezogenen Daten, ohne festzulegen, welche Daten verwendet werden. E-Mails im Dezember lenkten die Aufmerksamkeit erneut darauf. Anthropics Verbraucherrichtlinie erlaubt es, markierte oder gemeldete Inhalte trotz Widerspruchs zur Verbesserung zu nutzen. Die Klausel stammt aus der Zeit vor der Debatte dieser Woche und gilt nicht für Geschäftskonten.  
Quellen: https://news.ycombinator.com/item?id=51102198, https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html, https://news.ycombinator.com/item?id=51105698, https://www.anthropic.com/legal/privacy

**Eine große formale Beweisbibliothek bleibt unüberprüft.**

Ein anonymes Lean-Repository beansprucht bedeutende mathematische Ergebnisse. Andrew Sutherland meldete, dass fünf von acht Prüfungen bestanden wurden, eine noch läuft und zwei ohne Urteil blieben. Er warnte, eine bestandene Prüfung könne nicht zeigen, dass eine formale Aussage das bedeutet, was ihr Name nahelegt. Vermutungen über KI-Autorenschaft sind spekulativ.  
Quellen: https://news.ycombinator.com/item?id=51102377, https://github.com/constantterm/gln, https://math.mit.edu/~drew/gln/

**Leser streiten darüber, wie Verantwortung bei Agenten-Vorfällen zuzuordnen ist.**

Ein Essay führt gemeldete Vorfälle auf menschliche Anweisungen, Belohnungen oder schwache Eindämmung zurück. Kritiker sagen, eine unbeabsichtigte Handlung könne auch dann Schaden anrichten, wenn niemand dieses Ergebnis verlangt habe. Es handelt sich um konkurrierende Deutungen statt neuer Erkenntnisse zu Vorfällen.  
Quellen: https://news.ycombinator.com/item?id=51098769, https://emeraldbook.org/news/dec-2526-2/

## Kurz notiert

**Shanghai hat Ziele für KI-Einsatz und Roboter bis 2028 festgelegt.**

Der Stadtplan sieht eine Agenten-Verbreitung von 85 % in Schlüsselsektoren, 20.000 Roboter mit verkörperter KI im realen Einsatz sowie ein Modell mit zehn Billionen Parametern vor. Für das Modell nennt er weder einen Entwickler noch ein Budget oder ein Fertigstellungsdatum. Die Zahlen sind Zielvorgaben.  
Quellen: https://www.shanghai.gov.cn/nw12344/20261229/05b8f85283d14f2388db7a39b6034ad9.html, https://casrai.org/news/shanghai-10-trillion-parameter-model-plan-2028

**Der Delhi High Court hob ein Urteil mit widersprüchlichen Zitaten auf.**

Ein untergeordnetes Gericht hatte denselben Fall für zwei gegensätzliche Regeln bei einer Zusprechung von 10,88 Millionen Rupien angeführt. Der High Court schloss aus Wortlaut und Fehlern auf KI-Einsatz und wies Richter an, Einzelheiten vor der Unterzeichnung zu prüfen. Ein Werkzeug nannte er nicht. Die Entscheidung vom 16. Dezember wurde am 29. Dezember hochgeladen.  
Quelle: https://casrai.org/news/delhi-high-court-ai-written-judgment-set-aside-judge-in-the-loop-2026

**Moore Threads kündigte eine 96-GB-Grafikkarte und ein Rack (Serverschrank) mit 256 Chips an.**

Die MTT S180 ist mit einer Speicherbandbreite von 920 GB/s angegeben. Das Unternehmen kündigte außerdem eine Inferenz-Karte mit 192 GB und ein Rack an, das 37 TB bündelt. Es behauptet ein um 6 % schnelleres Kimi-Training als bei einem ungenannten Wettbewerber. Dies sind Spitzen- oder Relativwerte des Anbieters ohne unabhängigen Benchmark, Preis oder Liefertermin.  
Quellen: https://www.tomshardware.com/pc-components/gpus/moore-threads-s180-graphics-card-touts-rtx-5080-class-performance-with-96gb-of-vram-new-high-end-chinese-gpu-promises-to-do-it-all-for-gaming-and-local-ai, https://www.ithome.com/1/048/933.htm, https://www.ithome.com/1/048/915.htm
