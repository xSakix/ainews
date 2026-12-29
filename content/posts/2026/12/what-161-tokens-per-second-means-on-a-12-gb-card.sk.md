+++
title = "Čo znamená 161 tokenov za sekundu na karte s 12 GB"
description = "Vývojár zverejnil šesť konfigurácií lokálneho modelu Qwen na jednej RTX 3060. Výsledok porovnania sa mení pri rovnakom návrhovom modeli aj po vylúčení kopírovania."
tags = ["hardware", "models", "projects"]
date = 2026-12-29T04:08:12+01:00
draft = false
slug = "co-znamena-161-tokenov-za-sekundu-na-karte-s-12-gb"
+++

Počítač v zázname merania vývojára KyokoTanaami má RTX 3060 s 12 GB, 24 GB operačnej pamäte a disk SSD s rozhraním SATA. Po zahriatí na ôsmich tokenoch dostal šestnásť požiadaviek. Štyri od modelu žiadali kopírovanie. Pri nich počítač vygeneroval viac než 388 tokenov za sekundu. Po ich vylúčení dosiahol rýchlosť tesne pod 135.

Obe čísla pochádzajú z rovnakého behu toho istého modelu. Po spojení všetkých požiadaviek vyjde 160,83. Práve táto hodnota stojí v úvode repozitára strata-relic, úpravy nástroja Strata na inferenciu vo Windows. Autor zverejnil skladbu požiadaviek aj porovnávacie behy. Spolu odpovedajú na otázku, ktorú samotný počet tokenov za sekundu nevyrieši: čo by človek musel spustiť, aby takú rýchlosť uvidel?

Model Qwen4-35B-A3B vďaka riedkej architektúre pri každom tokene zapája len časť expertných sietí. Počítač však stále potrebuje miesto aj na časti, ktoré možno použije pri ďalšom tokene. Na tomto stroji sú rozdelené medzi pamäť grafickej karty, operačnú pamäť a disk. Úprava mení, ktoré expertné časti zostanú blízko GPU, ako program číta riadky vyhľadávacej tabuľky z SSD a kedy začne ďalšie čítanie. Čas čakania na riadok zaváži aj pri rýchlom následnom výpočte.

## Prečo kopírovanie mení výsledok

Nástroj môže použiť malý návrhový model, ktorý navrhne niekoľko tokenov väčšiemu modelu na overenie. Ak je návrh dobrý, jediný overovací krok môže prijať viac tokenov. Kopírovanie ponúka zvlášť priaznivú príležitosť. Úsek textu zhodný so skoršou pasážou naznačuje možné pokračovanie. Server zhodu overí a pri úplnom prijatí ju môže rozšíriť až na okno so 64 tokenmi. Po neúspešnej zhode ďalší široký návrh odloží.

Poznámky k úprave zachytávajú priebeh všetkých štyroch požiadaviek na kopírovanie. Overovací krok trval v priemere približne 56 milisekúnd. Pri sledovaní pribúdajúceho textu to môže vyzerať pomaly, kým sa nezohľadní množstvo textu z jediného kroku. Pri kopírovaní so širokým oknom pripadlo na krok v priemere viac než dvadsať tokenov. Človek čakajúci na pôvodnú odpoveď nemôže predpokladať, že ďalšia veta bude obsahovať dlhý úsek, ktorý už počítač videl.

Test zahŕňal aj zadania na programovanie, písanie a výskum pri štyroch nastaveniach vzorkovania. Celková rýchlosť je podiel počtu vygenerovaných tokenov a času dekódovania. Nezahŕňa čas, ktorý používateľ môže stráviť načítaním modelu alebo čakaním na spracovanie zadania. Upravené zostavenie vytvorilo 7 168 hodnotených tokenov. Jeden porovnávací beh pôvodného nástroja sa skončil o päť tokenov skôr, keď model prirodzene ukončil odpoveď v próze. Malý rozdiel v tabuľke vidieť, pretože vývojár vedľa rýchlostí ponechal aj počty tokenov.

## Tri porovnania na jednom stole

Uvádzané zlepšenie o 57,2 % porovnáva upravený nástroj s pôvodnou Stratou 0.2.37 pri predvolenom nastavení návrhového modelu. Pôvodný beh dosiahol 102,34 tokenu za sekundu. Používal návrhový model RadixArk, zatiaľ čo upravený beh používal Dari. Pre človeka zvažujúceho inštaláciu celého balíka môže byť dôležité práve toto porovnanie. Kto chce určiť účinok zmien samotného nástroja, musí zohľadniť ďalšiu premennú.

KyokoTanaami spustil s Dari aj pôvodný nástroj. Oba behy mali rovnaké nastavenie istoty a viacero zhodných pamäťových nastavení. Neupravený nástroj teraz dosiahol 114,59 tokenu za sekundu. Oproti tomuto základu mala upravená verzia náskok 40,4 %. Jeden rozdiel zostal zámerný: upravené zostavenia uchovávali niektoré často používané dáta vyhľadávacej tabuľky v operačnej pamäti. Aj toto umiestnenie patrí k zmenám, ktoré používateľ s úpravou získava.

Vývojár potom návrhový model vypol a overil, že ani jeden beh nenavrhol ani neprijal žiadny návrhový token. Pri porovnaní programovania, prózy a výskumu dosiahol pôvodný nástroj 77,10 tokenu za sekundu a upravený 87,52, čo predstavuje zlepšenie o 13,5 %. Prínos pretrváva aj vtedy, keď malý model vôbec nepracuje. Zvyšok rozdielu sa z testu nedá presne rozdeliť medzi jednotlivé úpravy, pretože umiestnenie dát, overovanie a výber návrhového modelu sa navzájom ovplyvňujú.

Pri porovnávaní snímok výsledkov záleží aj na verzii. Verejný záznam v teste a časť skúšok s dlhým kontextom používali skoršie vývojové zostavenie, ktoré v súhrne dosiahlo 157,96 tokenu za sekundu. Neskoršia úprava dosiahla 160,83. Repozitár pri výsledkoch uvádza príslušné zostavenie. Riadok jedného z nich nedokazuje, že druhé dosiahlo rovnakú presnosť alebo rýchlosť pri inej dĺžke kontextu.

Pre majiteľa ďalšej karty 3060 môže byť najvýpovednejší výsledok o niekoľko stĺpcov napravo od hlavného čísla. Pri zadaniach na programovanie, prózu a výskumný text sa na tomto konkrétnom stroji s Dari porovnáva 106,59 a 127,45 tokenu za sekundu. Pre človeka kopírujúceho dlhú pasáž je určený iný stĺpec. V oboch prípadoch sa dá presne ukázať, z ktorých požiadaviek číslo pochádza.

## Použité zdroje

- KyokoTanaami (2026). *Five configurations on the same 32K workload*. https://github.com/KyokoTanaami/strata-relic/blob/main/benchmarks/stock_vs_custom/SUMMARY.md
- KyokoTanaami (2026). *Patch notes*. https://github.com/KyokoTanaami/strata-relic/blob/main/patches/PATCH_NOTES.md
- KyokoTanaami (2026). *strata-relic*. https://github.com/KyokoTanaami/strata-relic
