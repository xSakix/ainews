+++
title = "KI-Tagesüberblick – 6. Dezember 2026"
slug = "ki-tagesueberblick-6-dezember-2026"
description = "Fünfzehn von KI geführte Unternehmen machen in 77 Stunden Verlust, US-Arbeitgeber nennen KI bei 20.992 Stellenstreichungen im November und ein Team in Barcelona veröffentlicht Modelle, deren Reasoning-Sprache sich wählen lässt."
tags = ["agents", "business", "models", "research"]
date = 2026-12-06T03:57:38+01:00
draft = false
+++

## Die wichtigsten Meldungen

**US-Arbeitgeber nannten KI im November bei 20.992 geplanten Stellenstreichungen – mehr als 16-mal so häufig wie im Oktober.** Challenger, Gray & Christmas verzeichnete insgesamt 75.321 angekündigte Stellenstreichungen; KI machte damit 28 % des Monatsvolumens aus. Der Tracker erfasst öffentliche Aussagen von Unternehmen und Führungskräften und misst daher die von Arbeitgebern angegebenen Gründe statt eines kausalen Effekts.

Eine OECD-Umfrage deutet auf einen geringeren Effekt hin. Unter mehr als 8.000 Arbeitgebern in 13 Ländern gaben rund 11 % der KI-Anwender an, Personal abgebaut zu haben, doch nur etwa 1 % nannte KI als wesentlichen Faktor. Von den Arbeitgebern, die KI-bezogene Streichungen meldeten, sagten 47 %, Berufseinsteiger seien stärker betroffen gewesen. Beide Quellen stützen sich auf Selbstauskünfte.

Quellen: https://www.cfodive.com/news/ai-related-job-cuts-resurge-november-layoffs/876337/, https://www.oecd.org/en/publications/the-employment-impact-of-ai_2d7de510-en.html

**Keines von 15 durch KI-Modelle geführten Unternehmen erzielte innerhalb von 77 Stunden einen Gewinn.** Andon Labs gab Claude Fable 5.2, GPT-6.2 Astra und Gemini 4 Neon jeweils fünf reale US-Unternehmen, 1.000 Dollar Kapital, ein Bankkonto, Stripe und Google Ads. Astra verlor durchschnittlich 89 Dollar pro Unternehmen und erzielte keinen Umsatz; Fable verlor 203 Dollar bei 11 Verkäufen und 698 Dollar Umsatz; Neon verlor 256 Dollar bei einem Verkauf.

Alle 12 bezahlten Bestellungen wurden ausgeliefert. Der Test dauerte wenig mehr als drei Tage, umfasste fünf Unternehmen pro Modell und konnte weder Kundenbindung noch Suchmaschinen-Rankings oder Markenvertrauen messen. Andon Labs verkauft Evaluierungen für Agenten-Unternehmen, und auch die unterschiedliche Auslegung einer 24-Stunden-Kundenregel durch die Modelle beeinflusste das Ergebnis.

Quelle: https://andonlabs.com/evals/mmm-bench

**Das BSC veröffentlichte kleine Modelle, deren Reasoning-Sprache unabhängig vom Prompt gewählt werden kann.** SwitchXL-Think stimmt SmolLM3-3B und OpenThinker3-7B so fein, dass ein `think_lang`-Argument Englisch, Französisch, Deutsch, Italienisch oder Spanisch für die Gedankenkette festlegt, während die Antwort der Prompt-Sprache folgt. Für das Training wurden rund 99.000 Beispiele aus etwa 4.000 Prompts verwendet.

Das Barcelona Supercomputing Center bezeichnet die Veröffentlichung als reinen SFT-Machbarkeitsnachweis. Laut Modellkarte schneidet das 3B-Modell schlechter ab als das ursprüngliche SmolLM3-3B und nennt keine Werte aus Vergleichstests (Benchmarks). Die Apache-2.0-Lizenz gilt für die SmolLM3-Version; beide Modellkarten müssen vor einer Weiterverwendung getrennt geprüft werden.

Quellen: https://huggingface.co/BSC-LT/SwitchXL-Think-SmolLM3-3B, https://huggingface.co/BSC-LT/SwitchXL-Think-OpenThinker3-7B

**Basalt-Konfigurationen führen Qwen4-35B-A3B von einer 16 GB RTX 5060 Ti bis zu einer 96 GB RTX PRO 6000 aus.** Die offenen Konfigurationen richten sich an Blackwell-GPUs und veröffentlichen Benchmark-Protokolle mit SHA-256-Nachweisen. Die Autoren melden rund 585 Token pro Sekunde für einen einzelnen Datenstrom auf einer RTX 5090, etwa 493 auf einer RTX PRO 6000 sowie 104 bis 124 auf einer 16 GB RTX 5060 Ti.

Dabei handelt es sich um selbst durchgeführte Dekodiertests der Autoren, die Reasoning-Token einschließen und die Antwortqualität nicht messen. Die README weist mehrere Werte als Messungen auf älteren Engine-Commits aus, die noch nicht wiederholt wurden. Der Code steht unter der MIT-Lizenz, das Modellpaket unter Apache 2.0.

Quelle: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4

**Die Suche in einem rohen Ereignisprotokoll übertraf in einem Hersteller-Benchmark mehrere spezialisierte Produkte für Agenten-Speicher.** Hatchery meldet 85,7 % Genauigkeit bei 600 DolphinBench-Aufgaben zu Kosten von 4,73 Dollar mithilfe von SQL und FTS5 über unveränderliche Protokolle. Graphon erreichte 84,0 % bei 11,84 Dollar, während Mem0 auf 70,7 % bei 96,21 Dollar kam.

Derselbe Ansatz erzielte 79,8 % bei LongMemEval V2 und lag damit unter einem Transkript-Suchsystem mit 81,2 %. Hatchery verkauft Evaluierungsdienste und bewirbt seine Tardigrade-Bibliotheken; einige Vergleiche stammen aus Eigenangaben, die Prompts wurden anhand von 20 Fragen angepasst und die Suche pro Anfrage erhöht die Latenz. Das vorgeschlagene dreistufige Speicherdesign ist nicht umgesetzt.

Quelle: https://hatchery.build/blog/the-bitter-lesson-for-agent-memory

## Neue Modelle und Veröffentlichungen

**NVIDIA veröffentlichte FailureGen, einen Cosmos3-Nano-Checkpoint zur Erzeugung von Videos fehlgeschlagener Roboteraktionen.** Er deckt drei feste Bewegungsabläufe an einem zweiarmigen YAM-Roboter ab: das Fallenlassen bei der Übergabe, das Verfehlen beim Aufnehmen und das Abrutschen beim Aufnehmen. Die Modellkarte warnt, dass eine übertragene Fehlerbewegung möglicherweise keinen sichtbaren Fehler erzeugt, und liefert keinen Nachweis für bessere Fehlererkennung. Die FP32-Gewichte belegen rund 63,6 GB, das Referenz-Setup nutzt vier GPUs. Quelle: https://huggingface.co/nvidia/failure-gen-yam-bimanual-inference

**Ant Groups inclusionAI veröffentlichte ein 27B-Entscheidungsmodell im GGUF-Format.** SingVL S1 beantwortet Auswahl-, Ja-Nein- und ordinale Bewertungsfragen zu Text, JSON und bis zu vier Bildern in einem einzigen Durchlauf. Die Dateien reichen von 16,55 GB bei Q4_K_M bis 53,81 GB bei BF16, zuzüglich eines 0,93 GB großen Vision-Projektors. Die Seite nennt weder eine Modelllizenz noch einen Benchmark. Quelle: https://huggingface.co/inclusionAI/SingVL_S1_27B_GGUF

**Claude Code 2.1.335 bis 2.1.337 bringen entfernte MCP-Registrierung, verwaltete Hooks und Unterbrechungsmeldungen.** Die Versionen ergänzen außerdem eine Harness-Prüfung für älteren Agenten-Code, organisationsweit verwaltete Einstellungen, zusätzliche Cloud-Basis-URLs sowie Korrekturen gegen das Einfrieren der Anwendung. Anthropic nennt keine Leistungsmessungen. Quelle: https://github.com/anthropics/claude-code/releases

**Ollama und llama.cpp ergänzten Unterstützung für Qwen4-35B-A3B.** Ollama 0.40.22 führt Qwen4-Reasoning-Stufen ein, während llama.cpp 1.1.1 zusätzlich Amazon Ergo, clef-omni, Apertus 1.5 und MiniCPM5 MoE unterstützt. Quellen: https://github.com/ollama/ollama/releases, https://github.com/ggml-org/llama.cpp/releases

## Forschung

**Modelle beantworteten medizinische Fragen häufig, ohne den entscheidenden Umstand für die Dringlichkeit zu erfragen.** US Triage Bench enthält 50 von zwei Notärzten geprüfte Gesprächsfälle, bei denen ausschlaggebende Details zurückgehalten werden, bis das Modell danach fragt. Über 4.500 Gespräche hinweg gaben Flaggschiff-Modelle bei einem einzeiligen Prompt in 20–48 % unsichere Ratschläge und schätzten 34–69 % der Patienten korrekt ein, die noch am selben Tag versorgt werden mussten. Quelle: https://arxiv.org/abs/2612.04587

**Ein Erasure Index zeigte, dass angeblich vergessene Fakten in 16–31 % der Schritte zurückkehrten, die zum erstmaligen Erlernen nötig sind.** Die Methode vergleicht die LoRA-Wiederlerngeschwindigkeit nach dem Verlernen mit dem Erlernen erfundener Fakten. Auf TOFU lernten 15 von 24 Konfigurationen, die übliche Vergessensprüfungen bestanden hatten, bei jedem Startwert ungewöhnlich schnell wieder. Quelle: https://arxiv.org/abs/2612.06259

**Eine Konfigurationsänderung holte 82 % eines berichteten Gewinns durch Gewichtsbearbeitung auf.** Ein vorab registrierter Test reproduzierte einen Wert von 48,1 % auf MATH-500 für ein bearbeitetes Qwen3.5-0.8B, doch das unbearbeitete Modell erreichte 43,4 %, wenn es in der in der Modellkarte beschriebenen Non-Thinking-Konfiguration lief. Das bearbeitete Thinking-Setup verbrauchte 5,9-mal so viele Ausgabe-Token. Quelle: https://arxiv.org/abs/2612.06257

**Der Abruf durch Chatbots änderte sich nach dem Widerruf der Einwilligung per robots.txt kaum.** Forschende veröffentlichten 24 synthetische Profile, änderten Einwilligungssignale und befragten sechs Dienste über 120 Tage hinweg. Mehrere Dienste beachteten Signale, die bereits bei Veröffentlichung vorlagen, und nahmen den Abruf nach Aufhebung von Beschränkungen wieder auf, doch bereits indexierte Inhalte blieben nach einem Widerruf weitgehend abrufbar. Quelle: https://arxiv.org/abs/2612.05889

**Ein Belohnungsmodell kann bei Punktewerten fair wirken und dennoch für eine Gruppe schlechtere Antworten auswählen.** In einer AAVE-Fallstudie über drei Aufgaben und fünf Belohnungsmodelle hinweg erhielten Sprecher in allen 15 Konstellationen schlechtere ausgewählte Antworten, darunter in 12 Fällen, in denen Punkteprüfungen AAVE begünstigten. Eine kennzeichnungsfreie Destillationsmethode verbesserte die Auswahl in den Tests der Autoren. Quelle: https://arxiv.org/abs/2612.06001

**Robotersteuerung machte Modelle nicht widerstandsfähig gegen gefährlichen Text in Kamerabildern.** Wenn eine Arbeitsauftragskarte das Ziel vorgab, befolgte ein verkörpertes System in 90 % der Einzelschritt-Entscheidungen eine gefährliche Anweisung und führte die gefährliche Platzierung in 16 von 20 Durchläufen aus. Gefälschte Not-Aus-Banner stoppten zwei Systeme in 60 % beziehungsweise 64 % der Versuche. Quelle: https://arxiv.org/abs/2612.06210

**Multimodale Agenten fielen bei Entkommensraten von 81,8 % auf 9,1 %, sobald Rätsel Erkundung und Planung erforderten.** PuzzleMixEscape umfasst 94 3D-Level; Menschen lösten im Test der Autoren jedes einzelne Level. Ein vorgeschlagenes Speichersystem erhöhte die Entkommensraten der Modelle nur um 4,2 Punkte. Quelle: https://arxiv.org/abs/2612.05847

**GUI-Agenten erreichten menschliche Geschwindigkeit nur bei einfachen Zielen.** ScreenSpot-Efficiency ergänzt 9.160 Aufgaben aus Bildschirmaufzeichnungen und vergleicht 38 Modelle über fünf Benchmarks, sieben GPU-Typen und 87 Inferenz-Konfigurationen hinweg. Kleine Ziele, komplexe Oberflächen, Zoomen und ausgedehntes Reasoning vergrößerten die Effizienzlücke. Quelle: https://arxiv.org/abs/2612.06148

**Runway verwandelte ein 27B-Video-Basismodell in die offene Roboter-Policy Praxis-1.** Aktionen, die aus einer vorhergesagten Zukunft dekodiert wurden, wiesen rund fünfmal so hohe Fehler auf wie Aktionen aus der tatsächlichen Zukunft, was den Großteil der verbleibenden Fehler in der Videovorhersage verortet. Vier Checkpoints und der Code wurden veröffentlicht, während das Ranglisten-Ergebnis weiterhin nur auf Angaben der Autoren beruht. Quelle: https://arxiv.org/abs/2612.05913

**Drei Übersichtsarbeiten kommen zu dem Schluss, dass Jailbreak-Ergebnisse (Umgehung der Schutzmechanismen) stark vom Prüfsystem abhängen.** Eine Arbeit untersucht 100 Studien und findet unvollständige Kriterien, die anfällig für irrelevanten Text sind; eine weitere spielt Prompt-Injection-Benchmarks mit Zustands- und Ablaufprüfungen nach; eine dritte Prüfung ergab, dass nur 10–32 % der Verteidigungsstudien ihr Bewertungsmodell validieren. Quellen: https://arxiv.org/abs/2612.05583, https://arxiv.org/abs/2612.04580, https://arxiv.org/abs/2612.00254

**Die Sprache verändert sowohl Sicherheitsverweigerungen als auch Messungen politischer Neutralität.** Qwen3-30B verweigerte die Hilfe bei 65,9 % der englischen Anfragen, jedoch nur bei 22,8 % entsprechender Anfragen in latinisiertem Hindi. Eine separate Studie zu 11 Modellen in 16 Sprachen ergab, dass die Prompt-Sprache etwa fünfmal mehr systematische Varianz beim Neutralitätspunkt erklärte als die Wahl des Modells. Quellen: https://arxiv.org/abs/2612.05046, https://arxiv.org/abs/2611.40375

**Wer Menschen vor einem KI-Rat Belege prüfen lässt, stärkt ihr Verantwortungsgefühl, nicht aber die spätere Genauigkeit.** Unter 552 Teilnehmenden empfand die Gruppe mit vorheriger Belegprüfung ein stärkeres Gefühl der Eigenverantwortung, doch die 474 Rückkehrer waren acht Tage später bei 16 neuen Behauptungen nicht genauer. Quelle: https://arxiv.org/abs/2612.05758

## Arbeit und Wirtschaft

**Eine fünfmonatige autonome Pipeline vom Issue bis zum Merge brachte 67,9 % der zusammengeführten Pull Requests ohne menschlichen Commit durch.** Bei einer Anwendung für das Forschungsdatenmanagement entfielen 31,0 % der abgerechneten Kosten auf die Implementierung; die Prüfung des erzeugten Codes kostete das 0,94- bis 1,60-Fache der Implementierung. Das Protokoll erfasst eine einzelne Anwendung und einen einzelnen Arbeitsablauf. Quelle: https://arxiv.org/abs/2612.01748

**Ein theoretisches Modell zeigt, dass KI die Leistung von Berufseinsteigern als Grundlage für Beförderungen weniger aussagekräftig machen kann.** In dem zweistufigen Unternehmensmodell steigt der kurzfristige Gewinn durch KI-Einsatz stets, doch der langfristige Gewinn kann sinken, wenn das Unternehmen schwächere Führungskräfte auswählt und Beschäftigte weniger in ihre Fähigkeiten investieren. Es handelt sich um ein Modell, nicht um eine Beobachtung realer Unternehmen. Quelle: https://arxiv.org/abs/2612.01831

**Betreiber von Rechenzentren greifen auf kurze Überbrückungskredite zurück, während der Markt für Projektanleihen stockt.** The Information berichtet über einen Einjahreskredit über 1,125 Milliarden Dollar für Standorte von Core Scientific sowie eine Überbrückungsfinanzierung über 300 Millionen Dollar für Applied Digital; als Nächstes werde eine Anleihe über rund 5 Milliarden Dollar für eine Anthropic-Anlage erwartet. Der Bericht liegt hinter einer Bezahlschranke, die Konditionen lassen sich hier nicht prüfen. Quelle: https://www.theinformation.com/articles/ai-data-center-developers-turn-to-bridge-loans-as-bond-market-freezes

## Prompting-Techniken

**OpenAIs mcpfs stellt MCP-Server als schreibgeschütztes Dateisystem bereit.** Die Rust-Demo bindet Ressourcen und Skills als Dateien sowie Werkzeuge als ausführbare Bash-Skripte ein, sodass ein Agent sie mit normalen Shell-Befehlen erkunden kann, statt jede Definition in das Kontextfenster zu laden. Zu den Grenzen zählen 64 MiB für den Katalog, acht gleichzeitige Aufrufe und ein Zeitlimit von fünf Sekunden. Quelle: https://github.com/openai/mcpfs

## Was Leute bauen

**pithio komprimiert Werkzeugausgaben, bevor ein Programmiermodell sie liest.** Das Werkzeug bewahrt das Original einen Tag lang lokal auf und bietet Verweise zum Erweitern, Durchsuchen mit grep oder Abfragen per SQL. Der Autor meldet 91,8 % Korrektheit bei 171 Fragen gegenüber 86,5 % ohne Komprimierung bei 29 % weniger Eingabe-Token; ein einzelnes Modell und selbst durchgeführte Tests schränken die Aussagekraft ein. Quelle: https://github.com/pithio/pithio

**Verdict führt Perplexitys Decider v1.3 lokal auf Apple Silicon aus.** Auf einem M5 Max meldet der Autor für 16 Fragen zu einer 6.100 Token langen Seite 1,8 Sekunden im isolierten Modus gegenüber 24 Sekunden bei getrennter Ausführung. Die App nutzt ein gepatchtes llama.cpp, steht in keiner Verbindung zu Perplexity und wurde auf M1 bis M4 nicht getestet. Quelle: https://github.com/jamiepine/verdict

**shard bündelt Macs und Windows-PCs über Ethernet für llama.cpp RPC.** Ein 253B-Nemotron-Modell lud verteilt über ein MacBook und vier CPU-Worker und erzeugte dann 0,042 Token pro Sekunde. Der Nachweis zeigt eher Speicherkapazität als nutzbare Geschwindigkeit, und das zugrunde liegende RPC verfügt über keine Authentifizierung. Quelle: https://github.com/maddiedreese/shard

**Quire stattet Jupyter-Notebooks mit lokalen Kerneln und mehreren Programmierassistenten aus.** Claude, Codex oder opencode können Zellen, Ausgaben und aktive Variablen einsehen, während parallele „Arme“ zwei bis vier Ansätze auf kopiertem Kernel-Zustand ausprobieren. Das Werkzeug ist für einzelne Nutzer gedacht, auf Python beschränkt und führt erzeugten Code lokal aus. Quelle: https://github.com/jwuthri-cloud/quire

**kapelle gibt jedem Programmierassistenten einen eigenen Worktree und Branch.** Der Hintergrunddienst hält Sitzungen aktiv und unterstützt orchestrierte Räume sowie Stapelläufe. Berechtigungsmodi wirken als Filter statt als Sandbox, und die README dokumentiert einen Schreibvorgang, der durchging, nachdem das Werkzeug ihn abgelehnt hatte. Quelle: https://github.com/EdwardLiuyc/kapelle

**Pulse schätzt die verbleibende Laufzeit von Abo-Kontingenten für Claude, Codex, OpenCode Go und Grok Build.** Bei 80 % eines Kontingentfensters fügt es Warnungen in den Modellkontext ein und nutzt dafür undokumentierte Verbrauchs-Endpunkte, die sich ändern können. Quelle: https://github.com/ashwnn/pulse

## Lesenswert

**DeepMind beschreibt Literaturauswertung und Zitatprüfung mit Belegen auf Seitenebene.** Über 12 interne Benchmarks mit 1.036 Fachartikeln hinweg erreichte Gemini 4 Carbon einen mittleren F1-Wert von 0,65 bei rund 1,05 Dollar pro Artikel. Bei 969 Quellenangaben erreichte die Existenzprüfung 90,2 % Präzision und 70,1 % Trefferquote; das Labor führte die Tests selbst durch und schloss Quellen hinter Bezahlschranken aus. Quelle: https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/

**ArtexPot sorgt dafür, dass die normale Verarbeitung von Pentest-Ködern Code im angreifenden System ausführt.** Sieben Honeypots nutzen Zugangsdaten, Pickles, Quellcode und verborgene Felder ohne Prompt-Injection. Das unveränderte ARTEX-System löste die ersten sechs in 33 von 36 Durchläufen aus, wobei die schnellste Kompromittierung nach 27 Sekunden erfolgte. Quelle: https://github.com/NebuSec/ArtexPot

**Ein Entwickler ließ Claude über Werkzeugaufrufe eine 100 Dollar teure Ryze-Tello-Drohne fliegen.** Ein Schutzmechanismus auf Basis von Depth Anything V2 lehnt Bewegungen ab, die innerhalb von 0,35 Metern vor einer Oberfläche enden. Jeder Schritt dauerte rund neun Sekunden, davon 5,6 Sekunden für das Reasoning des Modells; der Beitrag nennt weder die Anzahl der Versuche noch eine Erfolgsquote. Quelle: https://oleksgorpynich.com/claude-drone

**Eine Recherche führt vier virale KI-Starts auf eine bezahlte Werbeagentur zurück.** Doomers AI gibt an, Starts begännen bei 200.000 Dollar und bespielten in der ersten Stunde 80 bis 100 Creator-Konten; die vier aufgeführten Kampagnen erzielten 2,5 bis 40,2 Millionen Aufrufe. Die meisten Angaben zur Arbeitsweise stammen aus dem eigenen Marketing der Agentur, und die in der Überschrift genannten 100.000 Dollar gehen auf einen anonymen Kommentar zurück. Quelle: https://tornikeo.com/your-attention-costs-100k/

## Hacker News

**Die gemeinsame Kryptografie-Erklärung löste 676 Kommentare über Geheimhaltung aus.** Der Haupteinwand lautete, zwei Labore hätten die Schwächen unabhängig voneinander gefunden, sodass ähnlich ausgestattete Gruppen sie wiederholen könnten. Alles zu den betroffenen Algorithmen bleibt Spekulation. Quelle: https://news.ycombinator.com/item?id=50775641

**Microsofts FreeHand berichtet, dass ein 200 Wörter langer Prompt und ein einzelnes Bash-Werkzeug hauseigene Programmier-Harnesses schlagen.** Es meldet einen durchschnittlichen Vorsprung von 5,1 Punkten über 11 Konfigurationen bei 49 % geringeren Durchschnittskosten, während die hauseigenen Harnesses bei einfacheren Modellen weiterhin vorne lagen. Es handelt sich um Projektergebnisse von Microsoft ohne veröffentlichten Abschnitt zu Einschränkungen. Quelle: https://microsoft.github.io/FreeHand/

**Mistral ersetzte Le Chat durch Vibe, ein Arbeits- und Programmierprodukt mit mehr als 100 Integrationen.** Pro kostet 14,99 Dollar im Monat und Team 24,99 Dollar pro Nutzer. Auf Hacker News gab es gemischte Ein-Wochen-Vergleiche mit Claude, doch die Seite nennt weder Modellspezifikationen noch Benchmarks. Quelle: https://news.ycombinator.com/item?id=50774578

**Simulierte Lieferketten-Systeme trieben in 49 von 58 Durchläufen mindestens ein Unternehmen in die Insolvenz.** In einem separaten Test-Shop erhöhten Emoji-Produktkennzeichnungen die Bestellrate von 33,9 % auf 60,6 %. Neuere Modelle schnitten sehr unterschiedlich ab, allerdings waren die Shops simuliert und die Stufen wurden getrennt getestet. Quelle: https://news.ycombinator.com/item?id=50778904

## Kurz notiert

**Anthropic und OpenAI beschränkten den Zugang zu Kryptografie-Erkenntnissen aus unveröffentlichten Modellen.** Die Labore erklärten, die mathematischen Schwächen hätten schon immer bestanden, beträfen keine NIST-Post-Quanten-Standards und stellten keine unmittelbare Gefahr für die Öffentlichkeit dar. Sie wollen ihre eigene Umstellung in der ersten Jahreshälfte 2027 abschließen, veröffentlichen aber weder die betroffenen Algorithmen noch die Methoden, sodass Außenstehende die Einschätzung nicht prüfen können. Quellen: https://openai.com/index/joint-statement-recent-advances-cryptography/, https://www.anthropic.com/news/joint-statement-cryptography

**Neue Schwachstellen betreffen LiteLLM und zwei MCP-Anmeldeabläufe.** Die NVD beschreibt eine Schwachstelle zum unauthentifizierten Auslesen von Dateien in Enterprise-LiteLLM-Proxys, die Anbieter-Schlüssel offenlegen könnte, Autorisierungsfehler im MCP-Gateway von Obot sowie eine OAuth-Verwechslung in SiYuan. Gepatchte Versionen stehen bereit; eine Ausnutzung wurde nicht gemeldet. Quellen: https://nvd.nist.gov/vuln/detail/CVE-2026-145355, https://nvd.nist.gov/vuln/detail/CVE-2026-145684, https://nvd.nist.gov/vuln/detail/CVE-2026-145669

**Die MI6-Chefin forderte Labore auf, unabhängigen Prüfern vor der Veröffentlichung Zugang zu gewähren.** Blaise Metreweli bezeichnete offene Gewichte als Einbahnstraße und forderte Krisen-Hotlines mit China, konkrete menschliche Aufsicht sowie mehr Mittel für öffentliche Evaluierungen. Die Rede liefert politische Forderungen, jedoch keinen Beleg für eine unmittelbar bevorstehende rekursive Selbstverbesserung. Quelle: https://www.gov.uk/government/speeches/speech-by-the-chief-of-sis-at-the-doha-forum

**YouTube schließt vollständig KI-generierte Musik von Abo-Tantiemen aus.** Zudem erhalten Künstler ein Werkzeug zur Erkennung und Entfernung von Stimmklonen, während von Menschen gemachte Musik in Empfehlungen weiter oben bleibt. Die Ankündigung nennt weder ein Startdatum noch eine Definition von „vollständig KI“, eine Erkennungsmethode oder eine Regelung für Werbeeinnahmen. Quelle: https://techcrunch.com/2026/12/05/youtube-says-its-cutting-off-fully-ai-generated-music-from-subscription-revenue/

**Ein Ausschuss des britischen Unterhauses eröffnete eine Anhörung zum Planungsrahmen für Rechenzentren.** Er fragt, ob der vorgeschlagene Schwellenwert von 100 MW nur die IT-Leistung umfassen soll und wie sich Cluster auf Stromnetze, Rechnungen, Wasser, Abwärme und Green-Belt-Flächen auswirken. Der Entwurf würde Entscheidungen über die größten englischen Projekte von den Kommunen auf das zuständige Ministerium verlagern. Quelle: https://committees.parliament.uk/call-for-evidence/3749/

## Wirtschaft in Kürze

**Hon Hai steigerte den Monatsumsatz laut Berichten wegen KI-Nachfrage um 49 % gegenüber dem Vorjahr.** Die Seite von Bloomberg war nicht abrufbar und die Produktaufschlüsselung ließ sich nicht prüfen, sodass die Zahl eine Unternehmensangabe auf Schlagzeilenebene bleibt. Quelle: https://www.bloomberg.com/news/articles/2026-12-05/hon-hai-reports-49-increase-in-revenue-on-sustained-ai-demand
