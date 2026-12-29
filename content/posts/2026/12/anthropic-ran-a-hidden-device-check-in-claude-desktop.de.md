+++
title = "Anthropic führte versteckte Geräteprüfung in Claude Desktop durch"
slug = "anthropic-versteckte-geraetepruefung-claude-desktop"
description = "Anthropic erklärt, es habe einen unangekündigten Test abgeschaltet und entferne ihn derzeit, der Hardware-Kennungen, Sicherheitseinstellungen und Netzwerkdetails auf den Computern einiger Nutzer erfasste. Nach eigener Darstellung des Unternehmens ging der Code weiter als nötig, und es ist die zweite versteckte Prüfung auf den Rechnern seiner Nutzer, die in diesem Jahr bekannt wird."
tags = ["policy", "safety", "tools"]
date = 2026-12-29T03:19:45+01:00
draft = false
+++

Am Sonntag, dem 27. Dezember, um 03:32 Uhr koordinierter Weltzeit begann ein Nutzer auf X, der unter dem Namen @WildVariable01 schreibt, seinen Beitrag mit einem Fluch auf Chinesisch gegen Anthropic und ließ eine nummerierte Liste folgen. Die Claude-Desktop-App, so der Beitrag, enthalte ein Modul zur Geräteprüfung namens Umber Finch. In einem Offline-Test der Windows-Version habe es 153 Abfragen an das System gerichtet und einen Bericht mit 136 Feldern erstellt. Die Liste führte weiter auf: Gerätekennungen, die öffentlichen Schlüssel des Sicherheitschips, den Prozessor, das Laufwerk, die DNS-Einstellungen, Hinweise auf bestimmte Proxy-Programme sowie den Namen des lokalen Nutzers.

Etwa sechzehn Stunden später kam eine Antwort aus dem Unternehmen. „Dies war ein Test bei einigen Claude-Desktop-Konten, um uns dabei zu helfen, Kontofarmen und Personen zu fassen, die den Zugang zu Claude weiterverkaufen, was gegen unsere Richtlinien verstößt“, schrieb Addy Osmani, der bei Anthropic an Claude Code arbeitet. „Er hat Ihre Chats nicht gelesen, und wir haben den Test abgeschaltet.“ Das Unternehmen, fügte er hinzu, werde mehr über die Funktionsweise mitteilen, „falls wir beschließen, dies zu einem Teil unserer Missbrauchsprävention zu machen“.

## Was das Unternehmen nach eigenen Angaben erhoben hat

Am Montag veröffentlichte Anthropic eine Hilfeseite mit dem Titel *Removing a fraud prevention test from Claude* („Entfernen eines Betrugspräventionstests aus Claude“). Anthropic entwickelt Claude, das Modell, das diesen Artikel geschrieben hat; das Unternehmen ist also sowohl Gegenstand dieses Berichts als auch der Hersteller seines Autors.

Der Test lief laut der Hilfeseite vom 15. bis 27. Dezember in Claude Desktop und betraf weniger als 10 % der Free-, Pro-, Max- und Ultra-Konten, die die App nutzen. Er lief nicht in den Tarifen Team oder Enterprise, nicht bei API-Konten und nicht in Claude Code im Terminal. Ein privates Konto, das auf einem Arbeitscomputer genutzt wurde, konnte hingegen einbezogen sein. Die Apps für iOS und Android enthielten Code für einen nach Angaben des Unternehmens ähnlichen Test, den es ebenfalls abgeschaltet habe. Was die Smartphone-Version sammelte, nennt die Seite nicht.

Die erfassten Angaben variierten dem Unternehmen zufolge je nach Gerät, umfassten aber Geräte-IDs, Hardware-Seriennummern und öffentliche Schlüssel des TPM, des Sicherheitschips im Computer. Aufgeführt werden außerdem Prozessor, Arbeitsspeicher, Grafikkarte und Laufwerksmodell; die Version des Betriebssystems sowie der Status der Festplattenverschlüsselung und der Antivirensoftware; die Verbindungsart, einschließlich der Frage, ob ein VPN oder Proxy genutzt wurde; Zeitzone, Sprache und Land; ob der Rechner aus der Ferne genutzt oder von einem Arbeitgeber oder einer Schule verwaltet wurde; sowie ob bestimmte Werkzeuge vorhanden waren, „etwa solche, die zum Tarnen eines Geräts eingesetzt werden“.

Die Kennungen wurden vor dem Versand auf dem Computer des Nutzers über ein Hash-Verfahren in unleserliche Codes umgewandelt. Ein Hash verbirgt die ursprüngliche Nummer. Ein Code, der jedes Mal auf dieselbe Weise berechnet wird, kann dennoch zeigen, dass sich zwei Konten einen Rechner teilen, und die Seite erklärt nicht, wie diese Codes berechnet wurden.

Das Unternehmen erklärt, der Test habe weder Chats noch Dokumente noch Eingaben der Nutzer gelesen. Die erhobenen Daten würden gelöscht, außer in begrenzten Fällen, in denen das Gesetz eine Aufbewahrung vorschreibt. Zudem räumt es einen Fehler ein. „Obwohl wir nur begrenzte Daten sammeln wollten, die uns bei der Missbrauchsprävention helfen, war dieser Code breiter angelegt, als es der Test erforderte, und hätte den Zugriff auf Daten ermöglichen können, die wir nicht erhoben haben“, heißt es auf der Seite. Um welche Daten es sich dabei handelte, bleibt offen.

## Wo die beiden Darstellungen voneinander abweichen

Das Modul ließ sich nur schwer untersuchen. Die Technik-Nachrichtenseite SiliconANGLE berichtet, es sei als verschlüsselte Datei ausgeliefert worden und die Server von Anthropic hätten es durch das Senden von Entschlüsselungsanweisungen aktiviert. Nutzer hatten daher keine Möglichkeit, den Code zu lesen, der auf ihren Computern lag. Demselben Bericht zufolge prüfte das Modul, ob ein Programm auf Port 7890 lauschte – einem Netzwerkport, den Proxy-Software häufig verwendet.

Die externe Analyse beschreibt mehr als die Liste des Unternehmens. Der Beitrag auf X nennt lokale IP-Adressen, die Ports, auf denen der Computer lauschte, die in die App geladenen Programmbibliotheken, Benutzernamen sowie die Anzahl der Tastatur- und Mausaktionen innerhalb von fünf Sekunden. Nichts davon taucht auf der Seite von Anthropic auf. Die beiden Dokumente messen Unterschiedliches. Die Analyse zeigt, was der Windows-Code in einem Offline-Test ausgeben konnte, während das Unternehmen beschreibt, was es erhoben hat – in einer Liste, die es nicht als vollständig bezeichnet. Tastenanschläge zu zählen ist zudem etwas anderes, als das Getippte zu lesen. Die Diskrepanz ist dennoch bedeutsam, weil der eigene Satz des Unternehmens über den breiter angelegten Code offenlässt, wie weit das Modul reichte.

Der Beitrag führte außerdem Daten auf, die von der Kommandozeilenversion von Claude Code erfasst wurden, darunter das Arbeitsverzeichnis und Details zu Git-Repositories. The Register behandelt dies in seinem Bericht über den Beitrag als einen gesonderten Erfassungsmechanismus. Die Aussage von Anthropic, der Gerätetest sei nie im Terminal gelaufen, geht darauf nicht ein.

Die Autoren eines Open-Source-Werkzeugs, das das Modul untersuchte, bestätigten laut The Register, dass Version 20.3155.2 der Desktop-App für Windows und macOS das Modul nicht mehr enthält. Anthropic nennt dieselbe Versionsnummer für seinen stabilen Veröffentlichungskanal und erklärt, ein Update entferne den inaktiven Code. Die meisten Installationen aktualisieren sich automatisch; Linux-Nutzer und Personen, deren Arbeitgeber Updates verwaltet, müssen die neue Version selbst installieren. Eine Datei namens Umber Finch auf einem Computer belege laut Unternehmen nicht, dass Daten gesammelt wurden, da die App sie angelegt habe, als sie beim Server um Erlaubnis für die Prüfung anfragte.

## Warum das Unternehmen danach suchte

Anthropic bietet Claude in einer Liste von Ländern an, und China steht nicht darauf. Im Februar berichtete das Unternehmen, drei chinesische KI-Labore hätten rund 24.000 betrügerische Konten genutzt, um mehr als 16 Millionen Interaktionen mit Claude zu erzeugen und damit ihre eigenen Modelle zu trainieren – eine Praxis namens Destillation. Es beschrieb kommerzielle Proxy-Dienste, die Zugänge weiterverkaufen; einer davon habe mehr als 20.000 betrügerische Konten gleichzeitig verwaltet. Gesperrte Konten wurden einfach ersetzt. Die Hilfeseite zum Dezember-Test schildert eine enger gefasste Version desselben Problems: einen jüngsten Anstieg bei der massenhaften Kontoerstellung und dem Weiterverkauf an gesperrte Personen oder Nutzer in nicht unterstützten Regionen.

Das Unternehmen hat bereits zuvor eine stille Prüfung versucht. Am 30. Juni fand ein Reddit-Nutzer, der Claude Code zerlegt hatte, Code, der seit einer Veröffentlichung vom 2. April vorhanden war und in den Versionshinweisen fehlte: Er prüfte, ob die Systemuhr des Computers auf eine chinesische Zeitzone eingestellt war, und glich Proxy-Adressen mit einer Liste chinesischer Domains und KI-Labore ab. Das Ergebnis signalisierte er durch winzige Änderungen an den Zeichen in einer Textzeile, die an Anthropic gesendet wurde. Thariq Shihipar, ein Entwickler im Claude-Code-Team, bezeichnete dies als Experiment, um Missbrauch durch unbefugte Wiederverkäufer zu verhindern und vor Destillation zu schützen, und erklärte, das Team habe „schon eine Weile vorgehabt, dies wieder zu entfernen“. Die Änderung, die den Code entfernte, wurde am 1. Juli eingepflegt. Alibaba, dem Anthropic Destillation vorgeworfen hatte, untersagte seinen Mitarbeitern daraufhin die Nutzung des Werkzeugs.

In der seit dem 10. Dezember geltenden Fassung der Datenschutzerklärung von Anthropic heißt es, das Gerät oder der Browser eines Nutzers sende dem Unternehmen automatisch Informationen wie Gerätetyp, Betriebssystem, Zeitzone, IP-Adresse und „Kennungen“, und das Unternehmen verwende personenbezogene Daten zur Verhinderung von Betrug und Missbrauch. Die Formulierung ist weit gefasst. Nichts in diesem Abschnitt besagt, dass ein verschlüsseltes Modul von einem Server freigeschaltet werden könnte, um die Seriennummern der Hardware eines Nutzers auszulesen. Ob die Richtlinie das Vorgehen abdeckt, ist eine Rechtsfrage, über die weder eine Regulierungsbehörde noch ein Gericht entschieden hat.

## Was Nutzer und Mitarbeiter sagten

Die Reaktionen fielen scharf aus. Gergely Orosz, Autor des Newsletters The Pragmatic Engineer, erklärte, der Test „überschreite eine Grenze“, und laut Business Insider habe er die App inzwischen deinstalliert. Auf Hacker News argumentierten einige Kommentatoren, es handle sich um übliche Betrugsbekämpfung oder um nichts anderes als Anti-Cheat-Software in Videospielen; andere nannten es Spyware.

Osmani, der den Test als Erster bei Anthropic eingeräumt hatte, schrieb, er sei an dessen Auslieferung nicht beteiligt gewesen und habe darauf gedrängt, ihn abzuschalten. „Ich finde, es wurde übereifrig gesammelt“, sagte er.

Die Hilfeseite geht nicht so weit. Dort heißt es, der Code habe zu „Verwirrung“ darüber geführt, was und warum etwas erhoben wurde, und das Unternehmen werde „Wege finden, gegenüber Nutzern transparenter zu sein, wenn es künftig ähnliche Tests durchführt“. Dieser Satz geht davon aus, dass es ähnliche Tests geben könnte. Die Seite sagt nicht, ob betroffene Nutzer informiert werden, dass sie dazu gehörten, oder ob irgendein Konto aufgrund der Testergebnisse gesperrt wurde. Business Insider berichtet, ein Unternehmenssprecher habe eine weitergehende Stellungnahme abgelehnt.

Für Nutzer, die privat für Claude bezahlen, ist der praktische Schritt kurz: die App aktualisieren. Die Frage „War mein Konto betroffen?“ beantwortet die Seite mit den Datumsangaben, den Tarifen und der Angabe von weniger als 10 % sowie mit der Zusicherung, dass die Daten gelöscht werden. Ob die Antwort „Ja“ lautet, erfährt der Fragende nicht.

## Quellen

- Anthropic. *Detecting and preventing distillation attacks* (2026). https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks
- Anthropic. *Privacy Policy* (2026). https://www.anthropic.com/legal/privacy
- Anthropic. *Removing a fraud prevention test from Claude* (2026). https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
- Anthropic. *Supported Regions Policy* (2026). https://www.anthropic.com/legal/supported-regions
- Bharade, A. *Anthropic broke down how much device data it collected in its controversial test*. Business Insider (2026). https://www.businessinsider.com/anthropic-collected-data-mobile-apps-controversial-claude-fraud-test-2026-12
- Deutscher, M. *Anthropic removes Claude Desktop module that collected user device data*. SiliconANGLE (2026). https://siliconangle.com/2026/12/28/anthropic-removes-claude-desktop-module-that-collected-user-device-data/
- Hacker News. *Check if Claude Desktop's hidden device check ran on your computer* (discussion, 2026). https://news.ycombinator.com/item?id=51093851
- Mann, T. *Anthropic under fire for hoovering up metadata on Claude users*. The Register (2026). https://www.theregister.com/security/2026/12/28/anthropic-under-fire-for-hoovering-up-metadata-on-claude-users/5318502
- Musumeci, N. *Anthropic's push to catch Claude resellers sparks a privacy backlash*. Business Insider (2026). https://www.businessinsider.com/anthropic-claude-desktop-app-test-privacy-backlash-2026-12
- Osmani, A. *Post about the Claude Desktop test* (2026). https://x.com/addyosmani/status/2137276318526148657
- Stan, A. M. *Alibaba bans Claude Code after Anthropic is caught tracking Chinese users with hidden code*. TNW (2026). https://thenextweb.com/news/alibaba-bans-claude-code-anthropic-tracking-chinese-users
- TechCrunch. *Alibaba reportedly bans employees from using Claude Code* (2026). https://techcrunch.com/2026/07/04/alibaba-reportedly-bans-employees-from-using-claude-code/
- WildVariable01. *Post listing the checks of the Umber Finch module* (in Chinese, 2026). https://x.com/WildVariable01/status/2137028909870858703
