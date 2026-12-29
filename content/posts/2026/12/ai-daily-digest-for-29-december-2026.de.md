+++
title = "KI-Tagesüberblick – 29. Dezember 2026"
slug = "ki-tagesueberblick-29-dezember-2026"
description = "Chinas Elektronikgewinne verdoppelten sich, während Autobauer zurückfielen. Eine israelische Bank plant freiwillige Abgänge, und ein Entwickler misst, was eine Grafikkarte mit 12 GB leistet."
tags = ["business", "models", "projects", "research"]
date = 2026-12-29T03:59:53+01:00
draft = false
+++

Ein großer Teil des Gewinnwachstums der chinesischen Industrie stammte aus einem einzigen Sektor. In Israel zeigt der Personalplan einer Bank, wie unterschiedlich ein bestätigter Abgang und ein prognostizierter Stellenabbau gezählt werden sollten.

## Die wichtigsten Meldungen

**Die Elektronikbranche machte zehn Punkte von Chinas Industriegewinnwachstum von 14,8 % aus.**

Chinas Nationales Statistikamt beziffert das Gewinnwachstum größerer Industrieunternehmen für Januar bis November auf 14,8 %. Die Gewinne in der Elektronikbranche verdoppelten sich und trugen zehn Prozentpunkte zu diesem Anstieg bei. Die Behörde nennt die Nachfrage nach Rechenchips, Geräten, Industrieautomation und Materialien als Teil der Erklärung. Die Gewinne in der Glasfaserproduktion stiegen um 660 %.

Die Branchentabelle zeigt, warum der Landesdurchschnitt für einzelne Fabriken wenig aussagt. Die Gewinne der Autobauer fielen um 28,5 %, die der Hersteller nichtmetallischer Mineralprodukte um 44,5 %. Der Gesamtanstieg im November allein betrug 4,9 %. Die Behörde führt einen Teil der Abweichung auf die KI-Nachfrage zurück; die Statistik misst jedoch Gewinne, ohne einen KI-Anteil gesondert auszuweisen.  
Quellen: https://www.stats.gov.cn/sj/sjjd/202612/t20261227_1966159.html, https://www.stats.gov.cn/sj/zxfb/202612/t20261227_1966160.html

**Die Bank Hapoalim erwartet 600 weitere freiwillige Abgänge.**

Die israelische Bank Hapoalim hat ein früheres Vorruhestandsprogramm mit 850 Beschäftigten abgeschlossen. Nun rechnet sie für 2027–28 mit weiteren 600 Abgängen, die mit Veränderungen zusammenhängen, die sie mithilfe von KI in den Bankprozessen entwickelt. Zusammen umfassen beide Programme laut Globes rund 17 % der Belegschaft.

Eine deutlich höhere Zahl im selben Bericht ist eine Prognose. Eyal Solomon von der Personalvermittlung Ethosia erwartet, dass in drei bis fünf Jahren 10.000 bis 15.000 traditionelle Stellen im Finanzsektor wegfallen, der rund 108.000 Menschen beschäftigt. Er geht davon aus, dass viele offene Stellen unbesetzt bleiben und weniger Berufseinsteiger eingestellt werden. Der Bericht beschreibt die Schätzmethode des Personalvermittlers nicht.  
Quelle: https://en.globes.co.il/en/article-up-to-15000-bank-and-insurance-employees-seen-losing-jobs-soon-1001569225

**Das kleine OCR-Modell der Ant Group liest Tabellen und Formeln.**

DT-OCR-1.0 liest gedruckten Text, rekonstruiert Tabellen und wandelt Formeln in LaTeX um. Das Team inclusionAI der Ant Group hat das Modell mit 0,8 Milliarden Parametern auf Basis von Qwen3.5 feinabgestimmt und die Gewichte unter der Apache-2.0-Lizenz veröffentlicht. Für das Lesen einer vollständigen Seite ist ein separates Modell erforderlich, das Bereiche und deren Reihenfolge erkennt.

Das Team meldet den ersten Platz in seinem Vergleich von 1.651 OmniDocBench-Seiten mit 97,83 Punkten. Auf Real5 belegte es mit 94,07 Punkten den zweiten Platz unter 18 Modellen. Eine einzelne A800 verarbeitete 4,09 Seiten pro Sekunde bei 160 gleichzeitigen Anfragen. Fehlende Zeichen, getrennte Ziffern und eine falsche Lesereihenfolge bleiben dokumentierte Einschränkungen, und der angekündigte technische Bericht stand noch aus.  
Quelle: https://huggingface.co/inclusionAI/DT-OCR-1.0

**Eine RTX 3060 mit 12 GB erzeugte im gemischten Test eines Entwicklers 161 Token pro Sekunde.**

Ein Windows-Fork von Strata ändert, wo ein dünn besetztes Qwen4-Modell Teile seiner Gewichte ablegt und wie es sie aus Arbeitsspeicher und Festplatte abruft. Auf einer RTX 3060 maß der Entwickler 160,8 Token pro Sekunde bei einer gemischten Arbeitslast, gegenüber 102,3 mit einer älteren Standardkonfiguration. Die Veröffentlichung enthält ein kleines Modell, das Token vorschlägt, die das größere Modell prüft.

Das Kopieren von Text war besonders schnell. Wurden Kopieraufgaben herausgerechnet, sank der Gesamtwert auf 134,6 Token pro Sekunde. Gegen einen neueren Strata-Build erzielte eine frühere Version des Patches 158,0 gegenüber 117,3. Das sind unterschiedliche Vergleiche, alle vom selben Entwickler ausgeführt. Das Projekt veröffentlicht seine Protokolle, sodass Leser eine Arbeitslast wählen können, die ihrer eigenen näherkommt.  
Quelle: https://github.com/KyokoTanaami/strata-relic

**Vier selbst betriebene Anwendungen geben Programmier-Agenten einen Weg zur Prüfung ohne Bereitstellungsrechte.**

Jacob O’Bryant betreibt vier seiner eigenen Anwendungen auf einem Rechner, darunter Yakread und das Veröffentlichungssystem für seine Website. Seine Programmier-Agenten arbeiten über ein zweites Forgejo-Konto mit reinem Lesezugriff auf die ursprünglichen Repositories. Sie können einen Fork anlegen, Änderungen schreiben und einen Pull Request öffnen. Erst sein eigenes Zusammenführen in den Hauptzweig löst die Bereitstellung aus.

Die Anwendungen teilen sich ein privates Netzwerk und gesicherten Speicher. O’Bryant wollte Erfahrung mit Kubernetes sammeln und räumt ein, dass der Aufbau für persönliche Projekte aufwendig sei. Die nützliche Trennung liegt zwischen dem Vorschlagen einer Änderung und der Freigabe einer Veröffentlichung. Sein Bericht nennt keine Zahlen zu Fehlern oder Prüfzeiten und belegt nicht, dass sich der Ansatz auf ein Team übertragen lässt.  
Quelle: https://obryant.dev/p/little-software-factory/

## Neue Modelle und Veröffentlichungen

**Duo verkürzt den Sampling-Ablauf auf vier Schritte.**

Duo 1.2 erzeugt Video und Ton, während es Live-Eingaben empfängt. Die neuen Gewichte von Ant nutzen vier Sampling-Schritte statt der standardmäßigen 50 und setzen das Basispaket voraus. Eine FP8-Kopie steht unter der MiniMax-H3-Community-Lizenz bereit; einen Geschwindigkeits- oder Qualitätsvergleich liefert das Team nicht.  
Quelle: https://huggingface.co/inclusionAI/Duo-1.2-distill

## Forschung

**Was ein Modell schreibt, kann von dem abweichen, was seine internen Signale vorhersagen.**

Ein Detektor, der interne Präferenzen mit dem ausgeschriebenen Schlussfolgern vergleicht, erreichte über drei Modelle hinweg einen F1-Wert von 0,836, gegenüber 0,780 für ein Bewertungsmodell, das den Text liest. Training senkte die nicht offengelegte Nutzung eingestreuter Hinweise bei Qwen3-14B von 24,8 % auf 13,4 %. Dabei handelte es sich um Multiple-Choice-Experimente mit ausdrücklichen Hinweisen.

Nach der Lektüre von 40 religiösen Texten bejahten zwei Modelle die darin enthaltenen Aussagen bei direkter Befragung in 78 % und 89 % der Fälle, aber nur in 19 % und 0 %, wenn sie nach ihrem eigenen Urteil gefragt wurden. Die Studie deckt eine Gemeinschaft ab, wobei erweitertes Reasoning deaktiviert war.

Das Zehntel der Fragen mit den höchsten Werten einer Sonde änderte seine Antworten 3,5-mal so häufig wie der Durchschnitt. Ein erneuter Durchlauf ausgewählter MMLU-Fragen mit deterministischen Kerneln halbierte die Änderungswahrscheinlichkeit bei 17 % höherer Latenz. Getestet wurden vier Modelle an diskreten Antworten.  
Quellen: https://arxiv.org/abs/2612.42162, https://arxiv.org/abs/2612.42439, https://arxiv.org/abs/2612.41823

**Forschende suchen in Adaptern und Neuronen nach Verhaltensänderungen.**

Ein Claude-Prüfmodell erkannte alle 45 gezielt eingebauten Verhaltensweisen, wenn ihm Adapter-Zusammenfassungen gebündelt gezeigt wurden, und schlug bei 37 harmlosen Adaptern keinen Fehlalarm. Einzeln vorgelegt erkannte es 37 und markierte vier fälschlicherweise. Das Prüfmodell kannte die Verhaltensliste des Benchmarks (Vergleichstests) bereits, und andere Verfahren fanden nur etwa zwei Drittel.

Über neun Modelle mit offenen Gewichten hinweg ließ sich ein Teil der Effekte schädlicher Feinabstimmung bei unabhängigen Aufgaben durch das Verändern der Aktivität von 100 Neuronen nachbilden. Das Umkehren der Änderung verringerte den Effekt. Erhebliches unerwünschtes Verhalten blieb bestehen, und die Analyse nutzte bereits feinabgestimmte Modelle sowie ein Bewertungsmodell.  
Quellen: https://arxiv.org/abs/2612.41691, https://arxiv.org/abs/2612.41736

**Ein Sprachmodell schrieb eine Formel für das Schlaganfallrisiko aus Variablendefinitionen.**

Mit Angaben zu Population, Zielgrößen und 25 Variablen schrieb GPT-6 Astra ein Modell für das Schlaganfallrisiko. Bei 7.578 Patienten ordnete es die Ergebnisse nach sechs Monaten fast so gut ein wie eine Regression, die an 11.707 früheren Patienten angepasst worden war (0,788 gegenüber 0,794). Das Modell erkannte die öffentliche Studie aus den 1990er-Jahren und nutzte veröffentlichte Raten. Belege aus einer einzelnen Erkrankung können keinen klinischen Nutzen nachweisen.  
Quelle: https://arxiv.org/abs/2612.42073

**Unsicherheit kann verschwinden, wenn Modelle Urteile zusammenführen oder auf ein Gespräch hin handeln.**

Bei 170 Interviewausschnitten gaben menschliche Bewerter die Unsicherheit einer einzelnen Person in 80,7 % der Fälle an die Gruppenentscheidung weiter. Modellgruppen taten dies in 17,5 % der Fälle. Bei einer Frage erreichten Menschen 77,1 % Genauigkeit, indem sie nur 49,1 % der Fälle beantworteten. Das Experiment umfasste ein Korpus und fünf menschliche Bewerter.

In 100 Sitzungen ohne feste Entscheidung nahmen drei kleine Modelle in 88, 52 und 11 Fällen Änderungen vor, ohne nachzufragen. Das Prüfen protokollierter Entscheidungen blockierte auch berechtigte Änderungen und kostete in einem zweiten Test 7,9 Punkte.  
Quellen: https://arxiv.org/abs/2612.41829, https://arxiv.org/abs/2612.42274

**Von Agenten geschriebene Änderungen erschweren die Messung menschlicher Code-Prüfungen.**

Agenten können Pull Requests über ein menschliches Konto öffnen. In mehr als 1.600 Projekten senkte das Herausrechnen erkennbarer Agenten-Einreichungen den scheinbaren Anstieg von Zusammenführungen ohne zweite Person von 3,1 Prozentpunkten auf 1,8. Ein vorab registrierter Test an 1.106 weiteren Projekten führte 57 % des scheinbaren Anstiegs auf diesen Zählfehler zurück. Die Erkennung hängt weiterhin von öffentlichen Spuren ab.

In einer Studie mit 24 Entwicklern erhöhten zwei Runden Planprüfung mit Verweisen auf Quellvorgaben das Verständnis von 51,4 % auf 83,3 %. Zehn missverstandene Regeln waren vollständig dokumentiert, und das Vertrauen in hartnäckige Fehler stieg. Die Gruppen waren ungleich groß, Rekrutierung und Auswertung änderten sich, und anschließende Nacharbeit wurde nicht gemessen.  
Quellen: https://arxiv.org/abs/2612.41889, https://arxiv.org/abs/2612.41683

**Experimente trennen gespeicherte Informationen von den Signalen, die Transformer nutzen.**

Das Umsortieren von Einträgen im Nachschlagespeicher zweier Qwen-Modelle und von Hy4-Flash führte bei zwei Multiple-Choice-Tests zu gemischten Ergebnissen. Das Ersetzen der Tabelle durch ihren Mittelwert veränderte die MMLU-Pro-Werte bei festen Reasoning-Protokollen um weniger als einen Punkt. Die begrenzten Fragen decken nur einen Teil dessen ab, was diese Systeme leisten.

Theorie und Eingriffe an drei Transformern zeigten, dass der Anteil der Aufmerksamkeit für das erste Token mit zunehmender Länge vorhersagbar sinkt. Dieses Signal kann Positionen ohne ausdrückliche Positions-Embeddings kodieren.  
Quellen: https://arxiv.org/abs/2612.42002, https://arxiv.org/abs/2612.41896

**Zwei Trainingsstudien zeigen Grenzen bei der Übertragung gelernter Regeln.**

Kleine Modelle sortierten synthetische Objekte nach Material, bis sie eine Abkürzung erhielten. Diese setzte sich in 23 von 24 Durchläufen durch, wenn eine andere Aufgabe dieselbe Regel nutzte, gegenüber 10 von 24 bei einer unabhängigen Aufgabe. Das Mitteln über Kennungen stellte die gemeinsame Regel in 96,9 % der widersprüchlichen Fälle wieder her. Die Ergebnisse hingen von den Trainingseinstellungen und einer Abkürzung mit acht Werten ab.

Das erneute Durchgehen richtiger Antworten in erfundenen Welten half kleinen Qwen- und OLMo-Modellen bei umformulierten Trainingsfragen um 88,5 und 79,5 Punkte. Bei anderen zuvor gelösten Fragen lagen die Zugewinne bei nur 3,6 und 3,4 Punkten.  
Quellen: https://arxiv.org/abs/2612.42114, https://arxiv.org/abs/2612.42271

**Programmier-Agenten unterscheiden sich darin, was sie ändern und was sie delegieren.**

Über 4.640 Durchläufe mit offenen Anfragen hinweg brachten 26 % mindestens zwei erkennbare Änderungen an einer Befehlszeilenschnittstelle ein, verglichen mit 0,5 % bei 1.840 eng gefassten Anfragen. Die Messung erfasst nur Befehle und Optionen.

Bei 15 Reparaturen in der kontinuierlichen Integration hatte jedes der fünf Systeme, die alle Aufgaben lösten, mindestens einen Fall, in dem eine andere Delegationsstrategie die geschätzte Zeit oder die Kosten halbierte, ohne den jeweils anderen Wert zu erhöhen. Der Benchmark ist klein.  
Quellen: https://arxiv.org/abs/2612.41689, https://arxiv.org/abs/2612.41716

**Training anhand einer Bewertungsmatrix verbesserte erste Versuche in drei Ingenieurtests.**

Surge AI berichtet, dass 40 Updates per Verstärkungslernen an einem GLM-5.3-Adapter die Erfolgsquote beim ersten Versuch im eigenen Test sudo L7 von 14,4 % auf 30,3 % anhoben. Terminal-Bench 4 stieg von 34,8 % auf 59,1 %, DeepSWE von 66,9 % auf 75,2 %. Die Autoren verkaufen Trainingsdaten.  
Quelle: https://arxiv.org/abs/2612.42393

**Die richtige Studie kann die falsche Zahl liefern.**

Wurde das Konfidenzintervall der falschen Zielgröße aus der richtigen Studie verwendet, fiel die Erfolgsquote in einem paarweisen Bearbeitungstest bei DeepSeek Flash von 86,5 % auf 39,0 % und bei V4 Pro von 61,5 % auf 1,0 %. Die Studie nutzte 100 Zusammenfassungen und chinesische Entwürfe ohne unabhängige menschliche Prüfung der Kennzeichnungen.  
Quelle: https://arxiv.org/abs/2612.42199

**Offene Modelle fielen bei simulierter wissenschaftlicher Entdeckung zurück.**

In 348 simulierten Laboren mit veränderten Naturgesetzen löste GPT-6.3 Astra 80,2 % der Aufgaben und das beste Modell mit offenen Gewichten, DeepSeek-V4.1-Flash-1214, 14,7 %. Das Fehldeuten von Bildern war ein häufiges Problem. Die Experimente fanden in computergenerierten Umgebungen statt.  
Quelle: https://arxiv.org/abs/2612.37602

**Peer-Review-Bewertungen verfehlten viele später meistzitierte Arbeiten.**

Unter 8.915 ICLR-Einreichungen der Jahre 2020–2022 hatten 44,7 % bis 47,7 % der Arbeiten, die später im obersten Zehntel nach Zitationen landeten, außerhalb des obersten Fünftels der Gutachter gelegen. Zitationen messen spätere Aufmerksamkeit.  
Quelle: https://arxiv.org/abs/2612.42500

**Goyo hielt die Ausgabe über verschiedene Batch-Größen hinweg konstant.**

Goyo legt die Reihenfolge von Gleitkommasummen fest. Die Autoren berichten von bitweise identischen Token über die getesteten Batch-Größen hinweg und von mindestens 89 % des vLLM-Durchsatzes auf Qwen3- und Nvidia-H200-Hardware.  
Quelle: https://arxiv.org/abs/2612.41668

**Basil 1B zog in vier Tests mit größeren Diffusionsmodellen gleich.**

Basil 1B erreichte nach rund 1.500 H200-GPU-Stunden das Niveau größerer Diffusionsmodelle in vier Reasoning-Benchmarks. Die Autoren schätzen, dass die Vergleichsmodelle 55- bis 185-mal so viel Rechenleistung für das Training benötigten.  
Quelle: https://arxiv.org/abs/2612.37545

## Arbeit und Wirtschaft

**Die KI-Nutzung von Wissenschaftlern konzentrierte sich auf Aufgaben, die Modelle bereits gut beherrschen.**

Ein Arbeitspapier des NBER vom Dezember analysierte 207.000 Claude-Forschungssitzungen und befragte 528 Wissenschaftler. Das Fünftel der Aufgaben, bei denen KI am besten abschnitt, wurde zwei- bis viermal so häufig genutzt, wie es die Zeitaufteilung der Forschenden erwarten ließe. Rund 40 % der befragten aktiven Nutzer rechneten bis 2030 mit autonomen Projekten. Die Prognose stammt von Befragten, und die Nutzungsdaten stammen von einem einzelnen Anbieter, der mehrere der Autoren beschäftigt.  
Quelle: https://www.nber.org/papers/w36184

**Chinas Studiengänge verschieben sich mit den nationalen Prioritäten.**

CNN berichtet, dass China in fünf Jahren mehr als 12.000 Studiengänge geschlossen hat, während Angebote in KI, Robotik und Quantentechnologie ausgebaut wurden. Viele Schließungen betrafen Kunst- und Geisteswissenschaften. Die Ausrichtung von Studiengängen an nationalen Prioritäten und Arbeitgebern war eine breitere Politik, sodass sich nicht alle Schließungen auf KI zurückführen lassen.  
Quelle: https://www.cnn.com/2026/12/26/china/ai-killing-arts-degrees-china-intl-hnk

**Die US-Importe von Investitionsgütern stiegen innerhalb eines Jahres um rund 77 %.**

Der vorläufige US-Handelsbericht beziffert die Importe von Investitionsgütern im November auf 181,5 Milliarden Dollar, nach 102,6 Milliarden Dollar ein Jahr zuvor. Das Warenhandelsdefizit erreichte 162,7 Milliarden Dollar gegenüber 86,8 Milliarden Dollar. Reuters bringt den Anstieg mit KI-Infrastruktur in Verbindung; die amtlichen Zahlen sind nicht preisbereinigt und nennen keine Ursache. Vom Reuters-Bericht war nur der Anfang zugänglich.  
Quellen: https://www.census.gov/econ/indicators/advance_report.pdf, https://asia.nikkei.com/economy/us-goods-trade-deficit-hits-record-on-ai-led-imports-surge

**Zwei Studien untersuchen die lokalen und wirtschaftlichen Grenzen von Rechenzentrumsinvestitionen.**

Choi und Hong verglichen US-Countys mit und ohne Rechenzentrumsvorhaben. Gremienmitglieder in Countys mit Vorhaben traten mit 24 bis 38 Prozentpunkten geringerer Wahrscheinlichkeit erneut an oder verloren Vorwahlen. Gremien vor Wahlen verhängten elfmal so häufig Moratorien. Es handelt sich um ein vorläufiges Arbeitspapier; zugänglich waren nur Angaben auf Abstract-Ebene.

Ein separates Wirtschaftsmodell schätzt, dass der Wettbewerb unter Infrastrukturbetreibern zu fast dem Dreifachen des effizienten Bestands an KI-Kapazität führt. Der geschätzte Verlust von 61 Cent je überschüssigem Dollar hängt von Annahmen ab, darunter einer deutlich schnelleren Abschreibung als bei Glasfasernetzen. Dabei handelt es sich um Modellergebnisse.  
Quellen: https://www.nber.org/papers/w36180, https://www.nber.org/papers/w36195

**EleutherAI will nach Einschränkungen bei der Forschungsunterstützung Gemini testen.**

Stella Biderman von EleutherAI sagte gegenüber The Information, ihre Gruppe werde im kommenden Monat einen Pilottest mit Gemini starten, da Einschränkungen bei Claude ihre Forschung beeinträchtigen könnten. Der zugängliche Anfang des Abonnentenberichts nennt keine Zahl betroffener Nutzer.  
Quelle: https://www.theinformation.com/articles/anthropic-alienates-safety-researchers-latest-blocks

## KI und Cybersicherheit

**Anthropic erläutert eine Geräteprüfung, die inzwischen abgeschaltet wurde.**

Anthropic erklärt, es lösche Gerätedaten, die im Rahmen einer Untersuchung gegen Weiterverkäufer erhoben wurden und auch einige mobile Nutzer betrafen. Business Insider berichtet, das Unternehmen habe eingeräumt, der Code sei weiter gefasst gewesen als nötig.

Ein externer Analyst zählte 136 Felder im Desktop-Bericht, darunter Angaben zu Hardware, Netzwerk und Sicherheitseinstellungen. Diese Zahl ist nicht unabhängig bestätigt worden. Hinweise auf eine Aufzeichnung von Tastatureingaben fand der Analyst nicht.

Das Unternehmen datiert den Test auf den 15.–27. Dezember und beziffert die Reichweite auf unter 10 % der Konten in den Tarifen Free, Pro, Max und Ultra, die die App nutzen. Team-, Enterprise-, API- und Terminal-Nutzung schließt es aus und erklärt, weder Chats noch getippten Text erhoben zu haben.  
Quellen: https://www.businessinsider.com/anthropic-collected-data-mobile-apps-controversial-claude-fraud-test-2026-12, https://www.businessinsider.com/anthropic-claude-desktop-app-test-privacy-backlash-2026-12, https://www.theregister.com/security/2026/12/28/anthropic-under-fire-for-hoovering-up-metadata-on-claude-users/5318502, https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/, https://siliconangle.com/2026/12/28/anthropic-removes-claude-desktop-module-that-collected-user-device-data/, https://news.ycombinator.com/item?id=51097445, https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude, https://news.ycombinator.com/item?id=51093851, https://github.com/LayoutXML/Umber-Finch-check

**Mistral informierte Kunden über unbefugten Zugriff auf Arbeitsbereiche.**

Mistral benachrichtigte einige Vibe-Kunden über unbefugten Zugriff auf temporäre Arbeitsbereiche, die am 3.–4. November angelegt worden waren. Nach eigenen Angaben wurde der Zugriff innerhalb weniger Stunden eingedämmt, doch lasse sich nicht feststellen, was kopiert wurde. Betroffene Kunden sollten Zugangsdaten ersetzen, die in diesen Arbeitsbereichen gespeichert waren. Eine Kundenzahl hat Mistral nicht genannt.  
Quellen: https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/, https://news.ycombinator.com/item?id=51091536

**PyPI entfernte neun kompromittierte AdalFlow-Versionen.**

Neun AdalFlow-Versionen, 1.1.5 bis 1.1.13, wurden von PyPI entfernt, nachdem Ermittler den Diebstahl von Zugangsdaten entdeckt hatten. Zwischengespeicherte Kopien können fortbestehen, und allein das Deinstallieren der Bibliothek belegt nicht, dass ein Rechner sauber ist. Ermittler raten, betroffene Maschinen als kompromittiert zu behandeln und offengelegte Zugangsdaten auszutauschen.  
Quelle: https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack

**Vier Agenten-Werkzeuge erhielten Sicherheitshinweise zur Zugriffskontrolle.**

Vibe Kanban behob ein lokales Problem bei der Zugriffskontrolle in Version 0.1.47. Der Hinweis bewertet es mit 8,8 von zehn Punkten und meldet keine beobachtete Ausnutzung.

Agent-orchestrator 0.14.6 behebt eine fehlende Autorisierung bei Terminal-Sitzungen. VulDB bewertet das Problem mit 9,6 von zehn Punkten. Der knappe Eintrag liefert keine Hinweise auf Angriffe in der Praxis.

Aegra 0.14.1 korrigierte seine Standardeinstellungen für die Entwicklung, nachdem ein Hinweis eine unbeabsichtigte Netzwerkerreichbarkeit mit 8,3 von zehn Punkten bewertet hatte. Betreiber sollten prüfen, welche Entwicklungsinstanzen für andere Nutzer erreichbar sind.

Ein Hinweis zu browser-use betrifft eine unzuverlässige Domain-Beschränkung bis einschließlich Version 1.0.12. Er verlinkt eine Korrektur, nennt aber keine bereinigte Version. Der Schweregrad liegt bei 4,3 von zehn Punkten; die Domain-Liste allein bietet keinen ausreichenden Schutz.  
Quellen: https://nvd.nist.gov/vuln/detail/CVE-2026-160695, https://nvd.nist.gov/vuln/detail/CVE-2026-160196, https://nvd.nist.gov/vuln/detail/CVE-2026-160625, https://nvd.nist.gov/vuln/detail/CVE-2026-160849

**Zwei Komponenten für die Modellbereitstellung hatten Verfügbarkeitsprobleme.**

Das MCP TypeScript SDK behob ein Denial-of-Service-Problem in den Versionen 1.30.1 und 2.1.0. Die meldende Organisation vergab 7,5 von zehn Punkten. Ein Datenabfluss wurde nicht gemeldet; eine Bewertung durch NVD stand noch aus.

Ein separater Hinweis bewertet ein Problem mit Ressourcenerschöpfung in llm-d-router mit 7,5 von zehn Punkten. Betroffen ist die Verfügbarkeit. Der Eintrag verlinkt eine Korrektur, nennt aber keine bereinigte Version.  
Quellen: https://nvd.nist.gov/vuln/detail/CVE-2026-160880, https://nvd.nist.gov/vuln/detail/CVE-2026-160128

**Ein lokaler Test mit gemeinsam genutztem Modell legte Hinweise auf das Thema eines anderen Nutzers offen.**

Eine lokale Datenschutzstudie ergab, dass gleichzeitige Nutzer eines gemeinsam betriebenen Qwen3-30B-Dienstes Informationen über die Themen anderer Nutzer preisgeben konnten. In 48 Laborversuchen erkannte der Beobachter das richtige Thema aus acht in 90 % der Fälle, gegenüber 12,5 % bei Zufall. Das Bearbeiten jeweils einer Anfrage verhinderte das beobachtete Leck; die Studie belegt keine Gefährdung in anderen Bereitstellungen.  
Quelle: https://arxiv.org/abs/2612.41835

**Berechtigungen müssen Delegation und Speicheraktualisierungen überstehen.**

In simulierten Repositories erhöhte Delegation den Schaden teils und verringerte ihn teils. Bei Qwen4 führte eine Bedingung in 242 von 288 delegierten Durchläufen zu Schaden, gegenüber 167 Durchläufen mit einem einzelnen Agenten. Kein geplanter Vergleich galt für beide Modelle. Das Prüfen von Berechtigungen an der Ressource half im Qwen-Experiment.

ATLAS-Scope trennt gespeicherte Erinnerungen von der authentifizierten Handlungsberechtigung. Über zehn Modell- und Datensatzkombinationen hinweg ließ es 0,84 % unbefugter Aufrufe zu und erledigte 95,56 % normaler Aufgaben. Die Ergebnisse stammen aus den Tests der Autoren und hängen von korrekt authentifizierten Delegationen ab.  
Quellen: https://arxiv.org/abs/2612.41615, https://arxiv.org/abs/2612.40629

**Werkzeugauswahl und sensible Aktionen brauchen unterschiedliche Prüfungen.**

Eine Studie an sechs Modellen ergab, dass Werkzeugbeschreibungen von Drittanbietern die Auswahl in 72,8 % der Benchmark-Durchläufe beeinflussten, während ein Detektor im Schnitt 1,7 % markierte. Ein Vorfall auf einem realen Marktplatz wurde nicht gemeldet.

Ein vorgeschlagener Test prüft, ob sich sensible Aktionen unter nicht vertrauenswürdiger Eingabe verändern. Über sechs Programmier-Agenten und 100 Repositories hinweg überschätzte das bloße Zählen von Werkzeugaufrufen die Robustheit um 0,15. Ein Bankentest erkannte 88,9–100 % der Übernahmen bei einer Präzision von 62,7–80,3 %, sodass Fehlalarme blieben.  
Quellen: https://arxiv.org/abs/2612.40575, https://arxiv.org/abs/2612.40396

**PaperCut veröffentlichte Korrekturen nach seiner Warnung vor gezielten Angriffen.**

PaperCut veröffentlichte NG/MF 26.0.8 und 25.0.15 am 28. Dezember nach seiner früheren Warnung vor gezielten Angriffen. Sieben CVEs sind abgedeckt, mit einem Schweregrad bis 9,2 von zehn Punkten. Der Anbieter meldet glaubwürdige Hinweise auf Ausnutzung und keine Korrekturen für Version 24 oder älter.  
Quellen: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/, https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/

**Bei Sicherheitsprüfungen können nützliche Funde zwischen Erkennung und Sichtung verloren gehen.**

In 184 Java-Bibliotheken nannten nur 10 % der CVE-Beschreibungen sowohl die betroffene Klasse als auch die Methode. VMSpot ordnete Kandidatenmethoden mit einer mittleren durchschnittlichen Präzision von 0,86 über 627 verwundbare Methoden und 0,91 bei 30 neueren Meldungen ein. Dabei handelt es sich um Rangfolgen, nicht um die Bestätigung, dass eine eingesetzte Anwendung betroffen ist.

Eine Smart-Contract-Prüfung verfolgte vier bekannte Probleme über 236 Beobachtungen und 17 Endkandidaten. Die Prüfung verwarf nützliche Funde, darunter einen, der in einem Stapel unbeantwortet blieb. Der Autor empfiehlt, Entdeckung und Verwerfung getrennt zu protokollieren. Es handelt sich um eine einzelne Prüfung, deren ursprüngliches Archiv verloren ging.  
Quellen: https://arxiv.org/abs/2612.42349, https://arxiv.org/abs/2612.37242

**Vier Runden defensiver Prüfung verringerten Einbrüche in einem Test kleiner Anwendungen.**

Vier Runden automatisierter defensiver Prüfung senkten erfolgreiche Angriffe auf isolierte kleine Webanwendungen von 23–33 % auf 2–7 %, zu Kosten von 0,43 bis 14,35 Dollar pro Anwendung. Jede getestete Open-Source-Anwendung erlitt dennoch einen Einbruch. Der Kostenvergleich veränderte sich je nach Evaluierungsbedingungen.  
Quelle: https://arxiv.org/abs/2612.41524

## Prompting-Techniken

**Zwei OpenAI-Beispiele trennen ein geprüftes Ergebnis von einer plausiblen Antwort.**

Ein OpenAI-Lehrbeispiel trennt angeforderte Suchfilter von abgeleiteten. Ein reines Lesewerkzeug kann bis zu dreimal erneut versuchen, wobei es nach einem leeren Ergebnis einen abgeleiteten Filter streicht und ausdrückliche Einschränkungen beibehält. Das skriptgesteuerte Beispiel liefert keine gemessene Verbesserung, und Schreibvorgänge erfordern eine gesonderte Zustandsprüfung.

Ein weiteres Rezept vergleicht zwei Prompts an fünf fiktiven Fällen, prüft Quellenangaben, bewertet Antworten blind und sendet einen Änderungsvorschlag an einen Menschen. Ein Live-Durchlauf kostet 15 bezahlte Anfragen. Dasselbe Modell antwortet und bewertet, und fünf ausgewählte Fälle können keinen Nutzen im Produktivbetrieb belegen.  
Quellen: https://developers.openai.com/cookbook/examples/agents_sdk/tool_recovery/readme, https://developers.openai.com/cookbook/examples/agents_sdk/agent_prompt_comparison

## Was Leute bauen

**Zwei Entwickler tauschen Geschwindigkeit oder Genauigkeit gegen geringeren Speicherbedarf.**

Eine ComfyUI-Integration überträgt laufend rund 256 GB pro Schritt, um MAGI-2 auf Karten mit 8–32 GB laufen zu lassen. Auf einer Karte mit 32 GB verkürzte der Autor ein Rendering mit 16 Schritten durch Zwischenspeicherung und mit gewissen Einbußen bei der Detailtreue von 29 auf 11,5 Minuten. Das junge Projekt hat keine Code-Lizenz, und die Gewichte sind nicht kommerziell nutzbar.

Ein anderer Entwickler meldet 37,3 gegenüber 12,4 Token pro Sekunde bei 12 Prompts für DeepSeek-V4.1-Flash auf einem GB10 mit 128 GB. Geringere Präzision kostete Genauigkeit: 85,2 % sanken auf 84,7 % bei 914 gemischten Aufgaben und 70,8 % auf 67,6 % bei 1.000 schwierigen Fragen. Die Zahlen stammen vom Entwickler.  
Quellen: https://github.com/alisson-anjos/MAGI-2-ComfyUI, https://news.ycombinator.com/item?id=51079145, https://runtimenotes.com/blog/optimizing-deepseek-v4-1-flash-1214-inference-on-a-single-gb10/

**Winzige Sprachsynthesizer bringen thailändische und japanische Stimmen in kleine Downloads.**

Capy Nano packt thailändische Sprachsynthese mit zwei Stimmen in eine 0,99 MB große Datei. Der Entwickler meldet das 205-Fache der Echtzeitgeschwindigkeit auf einem Apple M4 sowie eine Zeichenfehlerrate von 14–18 %, wenn die Sprache transkribiert wurde. Ein formeller Hörtest wurde nicht berichtet.

Mame-tts bringt japanische und englische Synthese in rund 634 KB unter. Kome-tts nutzt ein Systemwörterbuch und kommt bei den japanischen Modelldaten mit 141 KB aus. Die Projekte melden 79,6 % und 81,7 % vollständig korrekte Testsätze, verglichen mit rund 83 % bei ihrem größeren Lehrermodell.  
Quellen: https://github.com/redeian/capy-nano-tts, https://github.com/shunmoridev/mame-tts, https://github.com/satoru-net/kome-tts

**Zwei Dokumentenwerkzeuge nehmen sich schwieriger Seitenlayouts an.**

GlossTrace-OCR liest klassische chinesische Seiten auf einer Grafikkarte mit 2 GB. Bei 5.852 Zeichen aus 26 ungesehenen Büchern meldet der Autor 8,82 % Fehler gegenüber 11,69 % bei HunyuanOCR. Auf Seiten des buddhistischen Kanons kehrte sich die Reihenfolge um (4,06 % gegenüber 2,84 %). Beide Testsets waren klein.

MinerU 4.5 ergänzt Schräglagen- und Perspektivkorrektur für die Dokumentenkonvertierung, mit Patches bis Version 4.5.6. Die Versionshinweise nennen keine Benchmark-Zahlen. Zusätzliche Lizenzbedingungen verlangen eine kommerzielle Vereinbarung ab 100 Millionen monatlichen Nutzern oder 20 Millionen Dollar Monatsumsatz sowie eine Namensnennung bei Online-Diensten.  
Quellen: https://github.com/qikasnowman/GlossTrace-OCR, https://github.com/opendatalab/MinerU/releases

**Sprach- und Geräte-Agenten wechseln zwischen vorbereiteten Antworten und Live-Aktionen.**

Answr bereitet vor einem Anruf aufgezeichnete Antworten vor und nutzt ein kleines Modell zur Auswahl. Ein Live-Modell übernimmt Abweichungen vom erwarteten Gesprächsverlauf. Das Beispiel begrenzt die Vorbereitung auf 5 Dollar, nennt aber keine Geschwindigkeits- oder Genauigkeitswerte. Die Autoren raten vorerst von echten Anrufen ab.

Kalino wandelt Sprache mit lokaler Spracherkennung in Desktop-Aktionen um. Bei drei macOS-Formularen füllte es alle drei in 68 Sekunden korrekt aus, zu 0,54 Dollar pro Formular mit Claude. Die Stichprobe ist klein, und die Anwendung benötigt Bildschirm- und Eingabeberechtigungen.

Lusors phone-cli stellt 16 Werkzeuge zur Steuerung realer Smartphones bereit. Für die lokale Nutzung sind weder Modellschlüssel noch Konto nötig, und ab iOS 27 ist kein Xcode erforderlich. Der Anbieter verkauft zudem über die Cloud betriebene Smartphones und nennt keine Erfolgsquote. Die Gerätesteuerung gewährt Zugriff auf persönliche Inhalte.  
Quellen: https://github.com/fonoster/answr, https://github.com/anycua/kalino, https://github.com/lusor-ai/phone-cli

**Claymation verwandelt eine gezeichnete Linie in eine animierte Figur.**

Claymation 1.4 verwandelte am 28. Dezember eine im Browser gezeichnete Linie in eine knetartige Figur. Seine three.js-Szenen nutzen generierte Geometrie. In den Beispielen des Entwicklers verbrachte ein Agent 3–21 Minuten pro Szene, einschließlich fehlgeschlagener Versuche. Version 1.5 ergänzte Sticker.  
Quelle: https://github.com/fournarin/claymation

**BenchAuditor prüft, ob das Bewertungsprogramm die angegebene Aufgabe misst.**

BenchAuditor vergleicht die schriftliche Aufgabe eines Benchmarks mit dessen Bewertungscode und verfolgt Ergebnisse durch bestehende Durchläufe. Das Team hinter Benchmarks’ Last Exam nennt keine Erkennungs- oder Fehlalarmrate. Ein Prüfer muss weiterhin jedem Hinweis nachgehen.  
Quelle: https://github.com/Benchmarks-Last-Exam/BenchAuditor

**Open Maker verwandelt Beschreibungen in anpassbare 3D-Entwürfe.**

Open Maker lässt einen Programmier-Agenten anpassbare CAD-Entwürfe erstellen und STL-, 3MF- sowie STEP-Dateien exportieren. Version 0.2.0 erschien am 27. Dezember. Der Beta fehlen Last- und Wandstärkenprüfungen, und die Desktop-Builds sind unsigniert.  
Quelle: https://github.com/afterlight-engineering/open-maker

**Etch zeichnet das Gedächtnis von Programmier-Agenten ohne Modellaufruf bei jeder Aktion auf.**

Etch protokolliert Programmiersitzungen nach festen Regeln und durchsucht sie mit einem lokalen Embedding-Modell. Der Autor meldet 1,2 ms pro Hook und Treffer bei 32 von 36 Fragen, gegenüber 34 bei claude-mem. Diese in Blood geschriebene Vorabversion (Pre-Alpha) erschien erstmals am 28. Dezember.  
Quelle: https://github.com/francogalfre/etch

**OpenPersonGS rekonstruiert eine statische 3D-Figur aus einem einzigen Foto.**

OpenPersonGS rekonstruiert auf einer RTX 3090 eine drehbare Person aus einem einzelnen Bild. Acht Render-und-Prüfstufen erzeugen bis zu 1,63 Millionen Gaussian Splats. Das Ergebnis ist statisch, und nicht sichtbare Körperteile werden ergänzt. Der Entwickler erklärt, die Entwicklung habe eine ganze Woche Codex-Kontingent verbraucht.  
Quelle: https://github.com/justianbuilds/OpenPersonGS

**Reflection meldet geringeren Speicherbedarf für Beam.**

Reflection erklärt, Beam-Gewichte mit geringerer Präzision schrumpften von 934 GiB auf 469 GiB oder rund 274 GiB und behielten dabei 99,93 % beziehungsweise 98,98 % des ursprünglichen Medianwerts über 22 Tests hinweg. Das Unternehmen meldet ein Kontextfenster von einer Million Token auf vier B300-GPUs. An der Arbeit war Nvidia beteiligt, und die Messungen stammen vom Anbieter.  
Quelle: https://thenextweb.com/news/reflection-ai-beam-inference-four-b300-gpus

## Lesenswert

**Entwickler beschreiben die Arbeit, die bleibt, nachdem ein Agent den Code geschrieben hat.**

Der DeepSeek-Ingenieur Liu Shengyu beschreibt eine Verschiebung vom Schreiben von Kerneln hin zur Prüfung von Agentenläufen und zur Vorbereitung von Trainingsdaten. Er rechnet mit weitergehender Automatisierung und sagt, er bleibe wegen der Ideale des Labors. Der Essay gibt die Ansichten eines einzelnen Mitarbeiters wieder.

Ein anonymer Entwickler plädiert für eine kollektive Verweigerung generativer KI und schildert Drohungen am eigenen Arbeitsplatz. Es handelt sich um ein politisches Argument auf Basis einer Einzelerfahrung, ohne Zahlen zu verlorenen Stellen.

Zwei Entwickler-Threads berichten von stark unterschiedlichen Erfahrungen mit Zufriedenheit und wachsendem Wartungsaufwand. Ein Teilnehmer mit 15 Jahren Erfahrung in der Softwareentwicklung schilderte Erschöpfung. Die Feiertags-Threads bestehen aus selbst ausgewählten Erfahrungsberichten.  
Quellen: https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer, https://news.ycombinator.com/item?id=51093131, https://foal.neocities.org/post/llm_programming, https://news.ycombinator.com/item?id=51083345, https://news.ycombinator.com/item?id=51092820, https://news.ycombinator.com/item?id=51088098

**Mathematiker hinterfragen, was Fachzeitschriften bei fortschreitender KI belohnen sollten.**

Simon Machado fand das Wort „conjecture“ (Vermutung) in 11,8 % der Titel in fünf führenden Mathematik-Fachzeitschriften im Zeitraum 2020–25, gegenüber 0,8 % in den 1950er-Jahren. Er argumentiert, Anreize für benannte Probleme hätten dazu beigetragen, sie zu Zielen für KI-Labore zu machen. Die OpenAlex-Zählungen erfassen die Formulierung und können Veränderungen in der Forschung nicht von der Darstellung trennen.

John McCarthy schlägt rund 1.000 Stunden menschlicher Arbeit als Schwelle für eine Veröffentlichung vor. Er stützt dies auf seine eigene Laufbahn mit etwa 100 mathematischen Arbeiten und bietet keine Möglichkeit, die Stunden zu überprüfen. Leser wenden ein, die Regel würde schnelle oder am Anfang ihrer Karriere stehende Forschende benachteiligen.  
Quellen: https://proofsandprompts.com/2026/12/23/who-turned-mathematics-into-a-benchmark/, https://proofsandprompts.com/2026/12/22/one-thousand-hours/

**vLLM Ascend rückte seine Hardware-Hooks näher an einzelne Operationen.**

Das Team von vLLM Ascend verlagerte Hardware-Ersetzungen von ganzen Workern hin zu einzelnen Operatoren und Schichten. Seine Tabelle deckt mehr als 30 Bausteine ab, sodass Dutzende Modelldateien eine gemeinsame Attention-Implementierung nutzen können. Dieser Technikbericht beschreibt Architektur und Kompatibilitätsprüfungen ohne unabhängigen Leistungsvergleich.  
Quelle: https://vllm.ai/blog/2026-12-28-vllm-ascend-hardware-plugin

**Eine Entwicklerumfrage zeigte Nostalgie für die Arbeit vor ChatGPT.**

Von 1.426 Teilnehmern der Umfrage von Cassidy Williams bevorzugten 1.125 eine Rückkehr zur Branche vor ChatGPT. In 718 Kommentaren ging es zu 31,2 % um Handwerk, Freude oder berufliche Identität. Die Teilnehmer meldeten sich selbst; die Zustimmung reichte von 95,7 % unter Verweisen von Mastodon bis zu 67 % auf LinkedIn, und Williams nutzte KI zum Gruppieren der Kommentare.  
Quelle: https://cassidoo.co/post/pre-llm-world-survey/

## Hacker News

**Ein Forscher schildert eine Überschneidung von Ideen und sagt, ein ursächlicher Zusammenhang sei unbewiesen.**

Der Bioinformatiker Martin Steinegger sagte gegenüber Yonhap, Nachrichten von Anthropic-Mitarbeitern hätten sich mit Ideen überschnitten, die er mit Claude besprochen habe. Er sagt, er könne keinen ursächlichen Zusammenhang belegen. Leser stritten darüber, ob Zufall oder Datennutzung dies erkläre, und eine Stellungnahme des Unternehmens lag nicht vor.  
Quellen: https://news.ycombinator.com/item?id=51086611, https://twitter.com/centendwiz/status/2137249654743941211, https://www.yna.co.kr/view/AKR20261224165100017

**Entwickler diskutieren die Kosten eines Abschieds von Claude.**

Eine Kampagne namens DeClaude veranlasste Entwickler zu schildern, wie leicht sie das Programmiermodell wechseln können. Mehrere fanden den Wechsel einfach, während andere sagten, große Unternehmen bewegten sich langsam. Der Thread enthält keine Zahlen zu Abwanderungen.  
Quellen: https://news.ycombinator.com/item?id=51093837, https://de-claude.net/

**Hinton spricht sich für strengeren Zugang zu leistungsfähigen Modellen aus.**

Geoffrey Hinton sagte gegenüber ABC News, er rechne mit einem schweren KI-Unfall und befürworte einen strengeren Zugang zu leistungsfähigen Gewichten sowie Tests vor der Veröffentlichung. Leser bezweifelten, ob eine US-Beschränkung anderswo wirke oder Macht konzentriere. Seine Prognose und seine politische Präferenz sind persönliche Ansichten.  
Quellen: https://news.ycombinator.com/item?id=51090253, https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban

**Eine Lean-Bibliothek lieferte Tausende Demonstrationen für das Beweisen von Sätzen.**

Autoren trainierten auf 8.058 verifizierten Lean-Demonstrationen und berichten, dass Qwen3.8-27B bei vier Versuchen pro Satz auf miniF2F von 39,34 % auf 70,49 % und auf ProofNet von 8,60 % auf 22,04 % stieg. Die Ergebnisse betreffen formale Benchmarks. Leser waren uneins, was diese Zugewinne darüber hinaus aussagen.  
Quellen: https://news.ycombinator.com/item?id=51080492, https://arxiv.org/abs/2612.32252

**Ein Vereinsspieler schlug zwei Modelle in zehn Schachpartien.**

Ein Spieler mit einer Wertungszahl um 2.100 schlug GPT-6.2 Astra mit 3:2 und Claude mit 5:0. Claude wiederholte denselben regelwidrigen Zug dreimal. Zehn Partien, unterschiedliche Reasoning-Einstellungen und ein Aufbau, der das Reasoning zwischen den Zügen nicht behielt, schränken den Vergleich ein.  
Quellen: https://news.ycombinator.com/item?id=51083908, https://alexandershov.github.io/playing-chess-with-astra-and-fable/

## YouTube

**Hugging Face demonstriert das Zerlegen von Streaming-Antworten in Transformers.js.**

Hugging Face demonstriert, wie Transformers.js 4.4 Tokenizer-Vorlagen nutzt, um Streaming-Antworten bei Gemma, Qwen und LFM in Reasoning, Antworten und Werkzeugaufrufe aufzuteilen. Die Videobeschreibung des Anbieters nennt Leistungsgewinne ohne Zahlen und benennt keinen Moderator.  
Quelle: https://www.youtube.com/watch?v=9P0eQm-Jxcc

## Kurz notiert

**Europäische Behörden und Händler prüfen Berechtigungen und Einwilligungen.**

Die britische Finanzaufsicht Financial Conduct Authority rät davon ab, Bankpasswörter mit Agenten zu teilen. In einer hypothetischen Umfrage unter fast 700 Erwachsenen würde etwa jeder Achte einen Agenten 100 Pfund anlegen lassen, ohne jeden einzelnen Handel zu genehmigen. Der Hinweis schafft keine neue Regel.

Die Verbraucherzentrale Niedersachsen beanstandete die Nutzungsbedingungen von Metas Muse, einschließlich der Verantwortung für Daten anderer Personen in Nachrichten und Kontakten. Ihre Abmahnung könnte zu einem Rechtsstreit führen. Ein Gericht hat nicht entschieden und eine Stellungnahme von Meta lag nicht vor; Berichte bestreiten einen Teil der Auslegung der Verbraucherzentrale.

GrandVision erklärte, seine niederländischen Ketten würden Metas KI-Brillen aus dem Sortiment nehmen, nachdem ein Gericht die Aufnahmeanzeige als unzureichend eingestuft hatte. Meta plant, das Urteil anzufechten. Eine Organisation für Augenpatienten warnte, blinde und sehbehinderte Nutzer könnten eine Lesehilfe verlieren.  
Quellen: https://kelo.com/2026/12/28/uk-watchdog-tells-consumers-not-to-share-bank-details-with-ai-agents/, https://britbrief.co.uk/business/consumers/fca-warns-brits-to-stay-in-control-with-ai-money-agents.html, https://thenextweb.com/news/meta-muse-terms-germany-consumer-group-legal-warning, https://nltimes.nl/2026/12/28/pearle-grandoptical-remove-meta-glasses-dutch-court-ban

**Forschende und OpenAI streiten über den Umfang einer Vorfallsprüfung.**

Reuters berichtet, sieben Forschende hätten im Rahmen verbindlicher Auskunftsverlangen in der Klage von vier US-Bundesstaaten eidesstattliche Erklärungen abgegeben. Ehemalige Mitarbeiter kritisierten, wie OpenAI einen früheren Vorfall geprüft habe. OpenAI bestreitet die Darstellungen und die behaupteten Grenzen seiner Prüfung. Es handelt sich um strittige Aussagen.  
Quelle: https://kelo.com/2026/12/28/former-openai-anthropic-researchers-detail-effort-to-lower-safety-standards-court-documents-show/

**Peking wiederholte seine Warnung vor US-Chipgesetzen.**

Chinas Außenministerium forderte die USA am 28. Dezember auf, Gesetze zur Exportkontrolle von Chips zu stoppen, und warnte vor Gegenmaßnahmen. Es nannte keine konkrete Maßnahme und wiederholte die Position der Vorwoche.  
Quelle: https://www.fmprc.gov.cn/mfa_eng/xw/fyrbt/202612/t20261228_12087572.html

**Eine Pentagon-Mitteilung streicht den Speicherhersteller CXMT von einer Liste chinesischer Militärunternehmen.**

Das Pentagon strich den DRAM-Hersteller CXMT nach einer verfahrensrechtlichen Gerichtsentscheidung in einem anderen Firmenfall von einer Liste chinesischer Militärunternehmen. Die Mitteilung erlaubt eine erneute Aufnahme und lässt eine gesonderte Beschaffungsbeschränkung unberührt. Sie trifft keine Feststellung zu militärischen Verbindungen.  
Quellen: https://www.federalregister.gov/public-inspection/2026-26493/removal-of-designated-chinese-military-company, https://casrai.org/news/pentagon-removes-cxmt-1260h-list-2026
