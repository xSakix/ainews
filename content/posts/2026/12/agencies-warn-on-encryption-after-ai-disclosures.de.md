+++
title = "US-Behörden warnen nach KI-Funden vor Risiken für Verschlüsselung"
slug = "us-behoerden-warnen-nach-ki-funden"
description = "US-Cyberbehörden erklärten am 2. Dezember, KI-Unternehmen hätten Entdeckungen gemeldet, die einige gebräuchliche kryptografische Verfahren betreffen. Sie sehen weder eine unmittelbare noch eine weitreichende Bedrohung. Die Details bleiben unveröffentlicht, die Empfehlung zum Umstieg ist dringlich, und Bitcoin fiel auf ein Zweijahrestief."
tags = ["policy", "business", "safety"]
date = 2026-12-04T03:16:59+01:00
draft = false
+++

Am Donnerstagmorgen, dem 3. Dezember, stand Bitcoin bei rund 51.000 Dollar. Am Vortag waren es noch über 59.000 Dollar. CBS News bezifferte den Rückgang auf 14 %, den tiefsten Stand seit zwei Jahren. Bis zum späten Vormittag erholte sich der Kurs wieder auf über 54.000 Dollar. Die Coinbase-Aktie verlor 9,8 %, Strategy gab 14,7 % nach. Das Unternehmen hält nach eigenen Angaben rund 4 % aller Bitcoin. City AM hatte früher am Tag einen Kurs von 53.845 Dollar gemeldet, gut 9 % weniger als zuvor. Die Zahlen hängen von der Uhrzeit ab. Als Auslöser nannten alle Berichte dieselbe kurze Regierungserklärung vom Vortag: KI-Unternehmen hatten Washington etwas mitgeteilt. Was genau, stand dort nicht.

## Was die Behörden mitteilten

Am Mittwoch, dem 2. Dezember, veröffentlichten das Office of the National Cyber Director, die National Security Agency und die Cybersecurity and Infrastructure Security Agency eine gemeinsame Erklärung. Den zentralen Satz zitiert Cybersecurity Dive so: „Vor Kurzem haben amerikanische [KI-]Unternehmen Entdeckungen offengelegt, die die Sicherheit einiger heute eingesetzter kryptografischer Verfahren berühren.“ Die Behörden seien „im Austausch mit diesen Technologieunternehmen“ zu dem Schluss gekommen, dass die jüngsten Fortschritte „keine unmittelbare und weitreichende Bedrohung für diese Verfahren darstellen“. Angesichts des Tempos der Entwicklung müssten Wirtschaft und Staat ihre digitale Infrastruktur „zügig modernisieren“. Unternehmen, Algorithmen oder Ergebnisse nennt die Erklärung nicht.

Die National Security Agency veröffentlichte am selben Tag einen eigenen Hinweis für Eigentümer und Betreiber nationaler Sicherheitssysteme sowie deren Auftragnehmer. Sie sollten den Wechsel zur Post-Quanten-Kryptografie „unverzüglich beschleunigen“, also zu Algorithmen, die Quantenrechnern standhalten sollen. Gegner würden „bereits verschlüsselte Informationen sammeln, um sie zu entschlüsseln, sobald die Fähigkeiten dazu verfügbar sind“. Der Hinweis führt Verfahren auf, die für den Einsatz durch die Regierung nicht zugelassen sind. Einige davon sichern Websites, signieren Software oder bilden die Grundlage von Kryptowährungen. Laut The Record behauptet die Behörde nicht, dass die Verfahren gebrochen seien. Wo eine Umstellung noch nicht möglich sei, könnten größere Varianten bewährter Algorithmen wie RSA mit 3.072 Bit vorübergehend aushelfen.

Kurz darauf folgte eine gemeinsame Erklärung großer Technologiekonzerne in zwei Sätzen. OpenAIs Fassung nennt acht Unterzeichner: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI und Oracle. In Anthropics Fassung steht zusätzlich Meta. Die Unternehmen „unterstützen die Empfehlungen nachdrücklich“ und wollen, dass Organisationen „so schnell wie möglich“ auf die Algorithmen in den Standards des National Institute of Standards and Technology umsteigen. Auch sie nennen keine Einzelheiten zu den Entdeckungen.

## Der einzige öffentliche Anhaltspunkt

Nur eine mögliche Erklärung für die Entdeckungen ist öffentlich. Weder die Behörden noch die Unternehmen bestätigen einen Zusammenhang. Zwei Tage vor der Erklärung, am 30. November, veröffentlichte Anthropic, auch Hersteller der Claude-Modelle, vier theoretische Arbeiten zur Gitterkryptografie. Diese Mathematik liegt ML-KEM und ML-DSA zugrunde, den beiden NIST-Standards für Schlüsselaustausch und digitale Signaturen. Laut National Law Review entstanden die Arbeiten mit unveröffentlichten Modellen. Das wichtigste Ergebnis ist ein Quantenalgorithmus mit quasipolynomieller Laufzeit für bestimmte Modulgitterprobleme. The Hacker News berichtet von maschinell geprüften Beweisen: 132 Hauptaussagen wurden mit dem Beweisassistenten Lean verifiziert.

Die praktische Bedeutung ist gering. Darin stimmen alle bisherigen Bewertungen überein. Die Cryptography Incident Review Group besteht aus 21 Kryptografen aus Wissenschaft und Wirtschaft, die in eigener Sache sprechen. Für die heute eingesetzten Standards erfordere das Verfahren „galaktischen“ Rechenaufwand, so die Gruppe. Selbst 2^1000 Quantenoperationen würden für die kleinsten Parametersätze ML-KEM-512 und ML-DSA-44 bei Weitem nicht reichen. Ein Gruppenmitglied erklärte bei IBM Research, dessen Team beide Standards mitentwickelt hat, den Grund: Die Standards erreichen höhere Sicherheitsstufen durch zusätzliche strukturierte Komponenten, deren Größe jeweils bei 256 bleibt. Unter diesen Bedingungen wächst der Aufwand des neuen Angriffs weiterhin exponentiell. Anthropic meldet keine Verbesserung klassischer Angriffe auf gängige Gittersysteme. Gesunken sei das langfristige Vertrauen des Unternehmens in strukturierte Gitter. Die Prüfgruppe erwartet Verbesserungen des Angriffs und sieht darin die offene Frage.

The Hacker News meldet ein früheres Ergebnis derselben Forschung: Ein mithilfe eines Claude-Modells entwickelter Angriff lieferte einen funktionierenden Signaturschlüssel für HAWK-256, einen Testparametersatz eines Signaturverfahrens im Auswahlprozess des NIST. Das HAWK-Team zog das Verfahren am nächsten Tag zurück.

## Zwei Lesarten derselben Erklärung

Die Formulierung der Regierung lässt eine gelassene wie eine alarmierte Deutung zu. Fachleute vertraten beide. Nicholas Weaver vom International Computer Science Institute sagte Cybersecurity Dive, die Erklärung „klingt eigentlich nicht neu“, denn die NSA dränge seit Langem auf Post-Quanten-Algorithmen. Rob Joyce, früher Direktor für Cybersicherheit bei der NSA, warnte, man lese „zu viel in die Hinweise der Regierung hinein“. Er sprach von einem „strategischen Aufruf zum Handeln. Es ist kein taktischer Notfall.“ Chris Krebs, früherer CISA-Direktor, fasste die Botschaft so zusammen: „Die Uhr tickt.“

Steven Bellovin vom Institute for Technology Law and Policy der Georgetown Law betrachtete die andere Seite. Die Behörden könnten Fortschritte bei der Faktorisierung oder bei elliptischen Kurven erwarten, sagte er. „Was wäre, wenn eine KI einen effizienten Faktorisierungsalgorithmus gefunden hätte oder einen effizienten Weg, RSA ohne Faktorisierung zu knacken?“ Angesichts jüngster Behauptungen von KI-Laboren, große mathematische Probleme gelöst zu haben, wären laut Bellovin nur wenige schockiert. RSA und Kryptografie mit elliptischen Kurven schützen laut Cybersecurity Dive und City AM Banktransaktionen und Krankenakten, elliptische Kurven auch Bitcoin. Öffentlich belegt ist ein solches Ergebnis nicht. Die Behörden sagen lediglich, ein Teil der Kryptografie sei betroffen und die Gefahr nicht unmittelbar.

In diesem Spielraum bewegte sich der Markt. Ben Emons von Fed Watch Advisors schrieb am Donnerstag, Bitcoin sei nicht unmittelbar gefährdet. Anleger könnten jedoch „zunehmend kostspielige Protokolländerungen einpreisen“.

## Ein Zeitplan gerät in Bewegung

Bis zu dieser Woche gab der Präsidialerlass 14412 vom Juni den Zeitplan vor. Bundesbehörden haben bis 2035 Zeit, ihren Wechsel zur Post-Quanten-Kryptografie abzuschließen. Bei besonders wertvollen Ressourcen und Systemen mit weitreichenden Auswirkungen gelten 2030 für Schlüssel und 2031 für digitale Signaturen. Diese Termine gingen davon aus, dass der Druck von Quantenhardware ausgehen würde. Einer Kanzleianalyse in der National Law Review zufolge „ändert sich die Risikolage wesentlich“: Die Bedrohung komme nicht mehr allein von Quantencomputern, und Organisationen sollten ihre Zeitpläne überprüfen, statt sich auf 2030 und 2031 zu verlassen. Die Kanzlei erwartet zudem strengere Beschaffungsvorgaben und sieht die Vorbereitung als Aufgabe der Unternehmensaufsicht. Das ist eine juristische Auslegung. Die Erklärung selbst setzt keine Frist.

Was bleiben wird, ist der Ablauf. Nach Angaben der Behörden meldeten die Unternehmen ihre Ergebnisse der Regierung und wirkten an der Bewertung mit. Die Öffentlichkeit erfuhr aus einer Erklärung, dass es einen Befund gab, aber nicht, worin er bestand. Anthropics Gitterstudien zeigen, dass ein Labor Ergebnisse auch veröffentlichen und extern prüfen lassen kann. Selbst dann kann die Öffentlichkeit die Tragweite überschätzen.

Die daraus folgende Empfehlung ist deutlich. In ihren zwei Sätzen fordern die Unternehmen den Umstieg auf die NIST-Algorithmen. Kryptografen von IBM ergänzen, Systeme sollten einen schnellen Austausch einzelner Algorithmen erlauben. Hybride Verfahren könnten Ansätze mit unterschiedlichen mathematischen Grundlagen kombinieren. Matthew Prince von Cloudflare schrieb laut City AM auf X: „Wir sind nicht verloren“, aber „das ist keine Übung mehr“.

## Quellen

- Anthropic. *Joint statement on post-quantum cryptography*. 2026. https://www.anthropic.com/news/joint-statement-post-quantum-cryptography
- CBS News (Picchi, A.). *Bitcoin is tanking amid rising quantum computing risks. Here's why*. 2026. https://www.cbsnews.com/news/bitcoin-cryptography-ai-nsa-warning/
- City AM. *Bitcoin tumbles to two-year low after encryption bombshell*. 2026. https://www.cityam.com/bitcoin-tumbles-to-two-year-low-after-encryption-bombshell/
- Cybersecurity Dive. *Cybersecurity experts urge calm as government encryption warnings spark confusion*. 2026. https://www.cybersecuritydive.com/news/ai-encryption-quantum-nsa-cisa-oncd-cryptography-warnings/876273/
- IBM Research. *What Anthropic's new research means for PQC*. 2026. https://research.ibm.com/blog/anthropic-pqc-security
- National Law Review. *What the new federal joint statement on AI-driven cryptographic advances means for your organization*. 2026. https://natlawreview.com/article/what-new-federal-joint-statement-ai-driven-cryptographic-advances-means-your
- OpenAI. *Joint statement on transition to post-quantum cryptography*. 2026. https://openai.com/index/joint-statement-post-quantum-cryptography
- Office of the National Cyber Director, NSA and CISA. *Joint statement on recent advances in cryptographic and cybersecurity capabilities*. 2026. https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
- The Hacker News. *Claude AI finds quantum attack on ML-KEM and ML-DSA math, but it is far from practical*. 2026. https://thehackernews.com/2026/12/anthropics-ai-discovers-new-attack-on.html
- The Record (Recorded Future News). *Feds: AI firms disclosed 'recent discoveries' on cryptography; NSA wants quicker switch to quantum resistance*. 2026. https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance
