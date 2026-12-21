+++
title = "Ako TinkerBench hodnotí model, ktorý prekresľuje obrázky"
description = "Thinking Machines Lab dalo každému agentovi 250 dolárov na tréning modelu, ktorý prevádza obrázky do formátu SVG. V jednom pokuse sa podarilo vykresliť všetky skúšané príklady. Až skrytý test ukázal, ako verne model prekreslí predlohy, ktoré pri vývoji nevidel."
tags = ["agents", "research"]
date = 2026-12-21T04:00:51+01:00
draft = false
slug = "ako-tinkerbench-hodnoti-model-ktory-prekresluje-obrazky"
+++

Z rozpočtu na tréning zostalo osem centov. Po približne siedmich a pol hodinách práce vytvoril agent v experimente Thinking Machines Lab model, ktorý dokázal pre každý zo 46 ukážkových obrázkov napísať platný zápis kresby. Za podobnosť kresieb s predlohami dostal na týchto príkladoch skóre 0,85. K ďalšej sade obrázkov agent nemal prístup.

Pokus opísalo laboratórium pri predstavení testu TinkerBench. Keď človek požiada model o nakreslenie ikony, výsledok si môže prezrieť na obrazovke. Tu agent odovzdáva natrénované váhy. Niekto iný ich načíta, ukáže modelu obrázok, ktorý agent ešte nevidel, a pozrie sa na kresbu. Od toho závisí aj to, čo sa oplatí robiť v poslednej hodine. Ak by ju agent strávil ručnými opravami jednotlivých kresieb, hodnotiteľ by z nich nemal úžitok.

## Na čom môže agent trénovať

Agent dostane 55-tisíc počítačom vytvorených scén. Ku každému obrázku patrí dokument SVG, podľa ktorého sa dá nakresliť. SVG opisuje kresbu textom, takže tréningový príklad ukazuje modelu súčasne požadovaný vzhľad aj postup, ktorým sa dá dosiahnuť. Aj pri jednoduchom tvare má model na výber. Dva dokumenty môžu vykresliť rovnaký obrys rôznymi príkazmi. Keby hodnotiteľ porovnával iba text odpovede s textom predlohy, niektoré bezchybné kresby by stratili body.

Ikony predstavujú iný problém. V ukážkach sú ikony posunuté alebo prefarbené, niektoré sú na odznaku či vedľa druhej ikony. Agent z pokynov vie, že súčasťou testu bude aj štýl, ktorý v ukážkach chýba. Má k dispozícii rovnaký program na vykresľovanie a porovnávanie ako hodnotiteľ. Môže si kresbu vyskúšať, zistiť, za čo získala body, a podľa toho upraviť ďalší tréning. Cez internet má prístup iba k tréningovej službe.

Laboratórium ponúka na túto úlohu tri východiskové modely. Agent si zvolí jeden a natrénuje adaptér, súbor úprav váh základného modelu. Výsledok musí uložiť a v súbore uviesť odkaz na vybranú verziu. Ak sa po ďalšom kole tréningu kresby zhoršia, agent môže vybrať staršiu verziu z toho istého pokusu. O tom, ktorá dostane skryté obrázky, rozhoduje odovzdaný odkaz.

## Koľko bodov dostane prázdna kresba?

Veľká jednofarebná plocha môže aj nepresnú kresbu na pohľad priblížiť k predlohe. Verejný hodnotiaci program preto najprv zisťuje, ako by pri konkrétnom obrázku obstála celkom jednoduchá kresba, napríklad plocha vyplnená jedinou farbou. Model získa body za zlepšenie oproti tomuto základu. Program sleduje okrem iného prekrytie tvarov v popredí, polohu ich hrán a farbu tam, kde sa popredia prekrývajú. Kto trafí iba pozadie, má ťažšiu časť ešte pred sebou.

Odpoveď v povolenej podobe SVG sa musí zmestiť do 4 096 tokenov. Neplatný dokument dostane nulu. To platí aj pre odpoveď prerušenú po vyčerpaní kontextu. Časový limit má aj celá sada. Ak model každý obrázok opisuje pridlho, k niektorým sa už nedostane a za každý z nich dostane nulu. Agent má teda dôvod naučiť model kresliť úsporne ešte skôr, než hodnotiteľ spočíta cenu vygenerovaných odpovedí.

Hodnotiteľ má 1 800 obrázkov rozdelených do piatich skupín. Jednu tvoria generované scény. Tri zbierky ikon majú každá vlastnú skupinu a piatu tvoria dvojice ikon. Hodnotiteľ vypočíta priemer v každej skupine a všetkým piatim priemerom dá rovnakú váhu. Tisíc generovaných scén teda pri určovaní výslednej kvality nezaváži viac než jediná zbierka ikon. Aj keby sa model zlepšil pri obrázkoch, ktorých má v tréningových dátach najviac, veľkú časť dostupných bodov môže stále stratiť.

## Dva účty za jeden model

Za 250 dolárov môže agent počas tréningu skúšať rôzne postupy. Používanie hotového modelu má vlastný účet. TinkerBench ocení prečítané aj vygenerované tokeny podľa cenníka služby. Nenatrénované východiskové modely ukazujú, akú kvalitu už možno dosiahnuť pri rôznych cenách. V celkovom skóre úlohy sa odmeňuje model, ktorý tieto možnosti rozšíri. Lacnejší model môže byť prínosom, aj keď drahší kreslí lepšie. Číslo v rebríčku preto nemožno čítať ako percento správne prekreslených obrázkov.

Tento rozdiel má význam aj mimo kreslenia. V TinkerBench dostávajú agenti dvadsať tréningových úloh, z ktorých desať je verejných. Zverejnené poradie spája úlohy, ktorých výsledky majú rôzne využitie. Kto chce trénovať obrazový model, môže si priamo prezrieť pokyny na kreslenie aj hodnotiaci program. Zo samotného poradia nezistí, či model splní požiadavky konkrétnej knižnice ikon ani koľko by knižnica zaplatila pri vlastnom pomere jednoduchých a zložitých obrázkov.

V pokuse, po ktorom zostalo osem centov, kleslo skóre kvality na skrytých obrázkoch na 0,77. Východiskový model dosiahol 0,47. Iný agent minul 245,33 dolára a úlohe venoval vyše devätnásť hodín. Keď hodnotiteľ načítal ním vybranú verziu a predložil jej skryté obrázky, aj tá získala 0,77.

## Zdroje

- Artificial Analysis (2026). *TinkerBench (AA)*. https://artificialanalysis.ai/evaluations/tinkerbench-aa
- Thinking Machines Lab (2026). *TinkerBench*. https://thinkingmachines.ai/news/tinkerbench/
- Thinking Machines Lab (2026). *SVG reconstruction*. https://github.com/thinking-machines-lab/tinkerbench/tree/main/tasks/svg-reconstruction
