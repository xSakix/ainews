+++
title = "GPU skontrolovala 1,36 miliardy stavov TLA+ za 3,65 sekundy"
slug = "gpu-skontrolovala-1-36-miliardy-stavov-tla-za-3-65-sekundy"
description = "Praveen Perera skompiloval špecifikácie TLA+ do stavových automatov v jazyku Rust a spustil ich na GPU. Jeho open-source nástroj Warpspec dosiahol rovnaké výsledky ako TLC a skrátil jeden výpočet zo 4 hodín a 40 minút na 3,65 sekundy."
tags = ["tools", "projects", "hardware"]
date = 2026-12-03T03:58:32+01:00
draft = false
+++

Praveen Perera hľadal výpočtovo náročnú úlohu mimo AI, pri ktorej by mohol využiť stolovú GPU. Kontrola modelov TLA+ sa ukázala ako vhodný kandidát. Distribuovaný protokol môže vytvoriť milióny či miliardy dosiahnuteľných stavov a mnohé z nich možno skúmať paralelne.

Na overenie tejto myšlienky vytvoril Warpspec. V najväčšom porovnaní vytvoril model protokolu Paxos Commit 1 357 590 081 odlišných stavov. TLC, štandardný nástroj na kontrolu modelov TLA+, skončil za 4 hodiny a 40 minút s 24 pracovnými vláknami. Warpspec dokončil rovnaké prehľadávanie za 3,65 sekundy na RTX 5090.

## Kontrola sa začína ešte pred GPU

TLA+ je matematický jazyk pre opis programov a systémov, najmä súbežných a distribuovaných. Leslie Lamport ju vytvorila, aby odhalila základné chyby v dizajne predtým, než sa stanú drahým kódom.  Jeho hlavný model Checker, TLC, skúma, že špecifikácia môže dosiahnuť a zastaviť, keď zistí porušenie invariant, slepá ulička alebo koniec štátneho grafu.

 Táto zovšeobecnosť má svoju cenu. TLC interpretuje ľubovoľné sady, záznamy, funkcie a sekvencie. V Perera profil EWD998 termination-detection model, 76 percent času TLC šiel do výpočtových nástupcov štátov a 22 percent šiel do hashingu a kontrolu súbor štátov, ktoré už videl.  Samotný rad používal menej ako jedno percento.

Warpspec ťahy pracovať z tej slučky. Kompilátor číta špecifikáciu TLA+ a jej konfiguráciu, rieši konštanty, infers pevné typy a generuje rust state stroj.  Finitové sady sa stávajú bitovými sadami. Sláčiky a hodnoty modelu sa stávajú enumeráciami.  Záznamy a funkcie pevného kľúča sa delia na polia. Uzavreté sekvencie sa stávajú dĺžkou a pevnou sadou slotov.

Pre PaxosCommit s dvoma správcami zdrojov, možné správy zapadajú do 144-bitovej sady.  Celý štát zaberá tri 64-bitové slová, alebo 24 bajtov.  Vygenerované CPU a GPU programy už neprideľujú a neprechádzajú dynamickými hodnotami stromov pre každý štát. Premiestňujú kompaktné polia celých čísel.

Premena vysvetľuje väčšinu výsledku. V jednoväzbovom PaxosCommit teste s dvoma správcami zdrojov, dva nástroje Rust, ktoré si udržali dynamickú hodnotu reprezentácie trvalo asi 26 sekúnd. Warpspec vygenerovaný CPU kód zabral zhruba pol sekundy.

## Jeden stavový automat beží na dvoch miestach

Warpspec posiela rovnakú generovanú logiku prechodu do svojich CPU a GPU ovládačov. GPU skúma graf o jednu šírku-prvú úroveň naraz. Vlákna ťahajú štáty z hranice, generujú nástupcov a vkladajú odtlačky prstov do globálneho hash stola cez 64-bitové atómové operácie.  Nové štáty tvoria ďalšiu hranicu.

 Táto dohoda vyhovuje GPU, pretože práca sa opakuje vo veľkom súbore nezávislých štátov. Tiež vytvára tvrdé hranice.  Tabuľka navštívených štátov a najširšia hranica sa musia zmestiť do pamäte GPU. Warpspec nemá žiadny rozliaty disk. Ak je úroveň väčšia ako jej pohraničný nárazník, beh sa zastaví a požiada o väčšiu.

Perera uvádza tri porovnania, v ktorých TLC a Warpspec skončili obaja. EWD998 so štyrmi uzlami klesla zo 401,5 sekundy v TLC na 0,121 sekúnd na GPU, 3,318-násobné zrýchlenie. LamportMutex klesol z 1 824 sekúnd na 0,473 sekúnd, čiže 3 856 krát. PaxosCommit vyprodukoval najväčší pomer 4600 krát.

Verzia CPU tiež zmenila rozsah problému.  Trvalo 5,93 sekundy pre EWD998, 16,55 sekundy pre LamportMutex a 74,9 sekúnd pre PaxosCommit na 24 vláknach.  Tieto výsledky izolujú dva zisky: pevné reprezentácie štátu robia bežné jadrá oveľa rýchlejšie a GPU pridáva ďalší veľký paralelný krok.

## Rýchlosť sa musela zhodovať s referenčným nástrojom

 Rýchla kontrola, ktorá skáče, je zbytočná. Perera preto zaobchádzal s TLC ako s testom. Pre každé porovnanie, ktoré oba nástroje dokončené, Warpspec zodpovedal počtu rôznych stavov, generované stavy a hĺbku vyhľadávania.

 Potom spustil kompilátor po verejných tlaplus / Examples zbierku. Warpspec zostavil 152 zo 191 úplných konfigurácií vyhľadávania a zamietol ďalších 39. Na procesore, 134 uzavreté TLC je presný počet a hĺbka. Štrnásť dosiahlo to isté porušilo rôzne alebo akcie majetku.  Jeden zastavil s explicitným kódovanie pretok namiesto tichej zabalenie hodnoty. Tri chýbali CPU referencie, a nikto nevrátil zlý počet alebo verdikt.

 Všetkých 16 stôp protipríkladu sa zhoduje s TLC. Perera tiež preveril 104 príkladov a referenčný apartmán na Nvidia L40S, druhú GPU architektúru.  Projekt udržuje v úložisku celý počet a verifikačné poznámky.

Tu ide o odmietnutie. Kompilátor vyžaduje, aby každá premenná dostala pevný typ z invariantných alebo svojich počiatočných hodnôt. Nepodporované konštrukty zlyhajú počas generácie.  Plné hash tabuľky a out-of-range celé čísla zastaviť beh.  Nástroj nepredstiera, že každá špecifikácia TLA+ sa zmestí do užšieho modelu stroja.

## Bezpečnostné vlastnosti sú pre GPU najčistejším cieľom

 Režim GPU v súčasnosti kontroluje bezpečnostné vlastnosti: podmienky, ktoré hovoria, že zlý stav nesmie nikdy nastať. Nekontroluje živosť, spravodlivosť ani akčné vlastnosti na GPU.  Tie bežia na CPU a udržujú stavový graf v RAM.  Niektoré časové vzorce, kombinácie symetrie a kontroly na základe zobrazenia sa zamietajú.

Warpspec tiež závisí od explicitného sčítania. Je najsilnejší, ak má špecifikácia konečný stav priestoru, ktorý môže byť pevne zabalený a uložený v pamäti. Model s obrovským alebo neobmedzeným priestorom v stave stále potrebuje abstrakciu, redukciu symetrie, dôkaz alebo inú metódu kontroly. Zrýchlenie neodstráni kombinovaný rast, ktorý spôsobil problém.

Softvér je skorá alfa.  Jeho príkazový riadok, generovaný kód a podporovaná podskupina TLA+ sa menia.  Použitie GPU potrebuje Nvidia kartu, najnovší ovládač CUDA a samostatný rust CUDA toolchain.  Prvý beh kompiluje jadrá na PTX a môže trvať minúty, aj keď neskôr beží opätovné cacheed stavia.

Tieto obmedzenia vymedzujú užitočnú hranicu. Vývojári môžu používať TLC pre jazykové prvky a pracovné postupy, ktoré už pokrýva, a vyskúšať Warpspec, keď je prehľadávanie bezpečnostných vlastností veľké, pravidelné a dostatočne ohraničené pre GPU. Úložisko s licenciou Apache obsahuje nástroj príkazového riadku, balík npm a skill pre programátorských agentov.

## Stolová karta prekročila inú hranicu

 Najprezrádzajúcejšou referenčnou hodnotou nie je len 4 600-násobný pomer. Warpspec skontroloval dva modely, ktoré Perera nebeží cez TLC alebo CPU checker vôbec.  Jeden držal 594 616 815 štátov a skončil za 3,93 sekundy.  Druhý držal 2 127 805 446 a skončil za 3,91 sekundy.

 Tento druhý graf mal viac štátov, než mnohé stroje dokážu udržať ako bežné objekty. Na GPU sa stala tabuľkou kompaktných odtlačkov prstov a záznamov s pevnou šírkou. Karta bola dokončená skôr, než človek mohol dokončiť čítanie čísla.

## Použité zdroje

- Lamport, L. (2025). *My TLA+ Home Page*. https://lamport.azurewebsites.net/tla/tla.html
- Perera, P. (2026). *TLA+ Model Checking 4,600× Faster on a GPU: PaxosCommit in 3.65 Seconds*. https://praveenperera.com/blog/tla-model-checking-4600x-faster-on-a-gpu/
- Perera, P. (2026). *Warpspec: Early Alpha GPU and Multi-Core CPU Explicit-State Model Checker for TLA+*. https://github.com/praveenperera/warpspec
