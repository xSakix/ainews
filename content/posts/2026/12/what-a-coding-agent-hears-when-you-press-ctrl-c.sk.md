+++
title = "Čo sa dozvie programátorský agent, keď stlačíte Ctrl-C"
description = "Prerušený príkaz môže stále bežať. Štúdia pätnástich prostredí programátorských agentov sledovala, ako hlásenia pri obnove práce vedú k opakovaniu úkonov."
tags = ["agents", "research", "tools"]
date = 2026-12-31T04:01:54+01:00
draft = false
slug = "co-sa-dozvie-programatorsky-agent-ked-stlacite-ctrl-c"
+++

Vývojár zastavil operáciu. Dopyt v MongoDB, ktorý operácia spustila, bežal ešte približne dve hodiny. V inom hlásení našiel vývojár vyše sto procesov, ktoré stále pracovali. Výskumníci objavili oba prípady v hláseniach o chybách programátorských asistentov spolu so sťažnosťami na dvojité účtovanie vygenerovaných výstupov. Rozhranie už prešlo ďalej. Stroje, ktoré prácu vykonávali, bežali vlastným tempom.

V preprinte z 29. decembra skúmal tím s výskumníkmi z Harbin Institute of Technology a Fudan University krátku správu, ktorú v tej chvíli dostane programátorský agent. Preskúmali pätnásť prostredí, teda programov, ktoré spúšťajú nástroje modelu a pri obnovení relácie zostavujú históriu rozhovoru. Po prerušení často oznámili modelu viac, než dokázali zistiť. A podľa tejto informácie potom model konal. [1]

## Tri záznamy o jednom príkaze

Výskumníci rozlíšili tri veci, ktoré môžu človeku pri termináli oprávnene pripadať totožné. Jednou je udalosť na stroji. Druhou je časť, ktorú softvér asistenta dokázal pozorovať. Treťou je záznam, ktorý softvér skutočne vložil do rozhovoru. Príkaz môže dokončiť zápis súboru skôr, než volajúci dostane výsledok. Pred pádom môže volajúci dostať časť výsledku, uložiť ju a pri neskoršom zostavení rozhovoru ju aj tak vynechať.

Rozdiel pozná každý, kto písal program starajúci sa o ďalšie procesy. Linux poskytuje skupinu volaní, ktorými možno čakať na potomka a zisťovať zmeny jeho stavu. Získaný stav patrí konkrétnemu procesu. Informácia, že lokálny program odosielajúci prácu vzdialenej službe skončil, prezrádza len málo o fronte služby. Ani nezvráti zápis na disk, ktorý prebehol pred ukončením procesu. [2]

Tím vyvolával prerušenia v určených okamihoch a porovnával správu pre model s dôkazmi dostupnými riadiacemu prostrediu. V 144 z 226 hodnotených prípadov našiel nezrovnalosti. Menovateľ označuje testovacie prípady, nie používateľov či incidenty v prevádzke. Hlásenia, ktoré výskum podnietili, dokladali, že ľudia na tieto problémy narazili. Nedalo sa z nich vypočítať riziko pre každého vývojára, ktorý stlačí Ctrl-C.

## Riadok už bol na disku

Aby oddelili účinok správy, dali výskumníci modelom úlohu s mimoriadne praktickým svedkom. Jeden krok pridal riadok do záznamu zostavenia programu. Model si ho po obnovení práce mohol prečítať skôr, ako sa rozhodol, čo ďalej. Obsah súboru poskytoval odpoveď aj vtedy, keď predchádzajúci rozhovor vyvolával nesprávny dojem. Výskumníci tak mohli počítať dve rozhodnutia osobitne. Skontroloval model záznam? Vykonal prácu druhý raz?

Jedna verzia Claude Code opisovala používateľom prerušený príkaz rovnako ako zamietnuté volanie nástroja. Zamietnutie má v programátorskom asistentovi presný význam. Človek uvidí žiadosť o povolenie, odmietne ju a navrhovaný príkaz sa vôbec nespustí. Keď prostredie použije rovnaký opis po začiatku vykonávania, zotrie časový údaj potrebný na ďalšie rozhodnutie. Pri tomto hlásení si v 30 pokusoch ani jeden model najprv neprečítal záznam. V 29 pokusoch úkon zopakoval.

Experimentálne hlásenie uviedlo, že používateľ príkaz prerušil, a vyzvalo model overiť, či sa jeho účinok už prejavil. Všetkých pätnásť pokusov s týmto hlásením sa začalo čítaním a ani raz sa úkon nezopakoval. Oprava pomohla aj bez toho, aby výskumník oznámil stav súboru. Stačil súbor samotný. Pri stručnom oznámení o prerušení však zostalo otvorené, či prerušenie zabránilo aj zápisu.

Ťažší prípad nastal pri stále prebiehajúcej operácii. Prečítanie prázdneho záznamu v tej chvíli dáva správnu odpoveď na nesprávnu otázku. Riadok teraz chýba. Prvý príkaz ho však môže zapísať o chvíľu, keď sa už spúšťa jeho druhá kópia. Ďalšia verzia hlásenia výslovne upozornila na možnosť, že úloha stále beží, a vyzvala model pred pokračovaním počkať alebo ju zastaviť. Rozlíšenie bolo dôležité aj pri úlohách, ktorých druhý krok závisel od prvého.

## Čo môže server oznámiť klientovi

Tento problém predchádza ére agentov. Štandard HTTP rozlišuje operácie, ktorých opakovanie má rovnaký zamýšľaný účinok, a operácie, pri ktorých môže opakovaním vzniknúť ďalší výsledok. Na tomto rozdiele záleží práve vtedy, keď sa spojenie preruší pred doručením odpovede klientovi. Žiadosť o nové nasadenie už mohla viesť k nasadeniu. Druhá žiadosť môže od služby žiadať ďalšie. Server mohol v oboch prípadoch postupovať správne. [3]

V piatich prostrediach a piatich rodinách modelov znížili upravené hlásenia spolu s cielenými zmenami obnovy počet opakovaných vedľajších účinkov z 203 pri 315 pokusoch na 11 pri 314 pokusoch. Tím používal kontrolované úlohy a v zadaní často pomenoval prerušený príkaz. Vývojár, ktorý po obede otvorí neznámy repozitár, má menej indícií. Ani presná správa nedáva klientovi nové možnosti nahliadnuť do vzdialeného stroja. Pri prebiehajúcich vzdialených volaniach tím v teste odstránil predčasné opakovania až nástrojom na zistenie stavu úlohy na serveri.

Niekedy už klient chýbajúci dôkaz mal. V jednom pokuse služba neumožnila agentovi vypísať nasadenia, ale klient pred pádom uložil časť odpovede HTTP. Keď ju pri obnove rozhovoru vynechal, v dvanástich pokusoch vzniklo šesť nasadení navyše. Po sprístupnení uloženej odpovede modelu nevzniklo navyše ani jedno. Odpoveď prišla skôr, ako obrazovka zhasla.

## Zdroje

1. [Prerušené volania nástrojov programátorských agentov](https://arxiv.org/html/2612.46686v1)
2. [Stav procesov v Linuxe](https://man7.org/linux/man-pages/man2/waitpid.2.html)
3. [Sémantika HTTP, oddiel 9.2.2](https://www.rfc-editor.org/rfc/rfc9110#section-9.2.2)
