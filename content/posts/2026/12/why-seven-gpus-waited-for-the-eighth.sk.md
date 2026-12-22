+++
title = "Prečo sedem GPU čakalo na ôsmu"
description = "Inžinieri pri testovaní vLLM na hardvéri AMD takmer prepísali kód na výmenu dát medzi GPU. Keď spočítali prenášané bajty, začali príčinu oneskorenia hľadať inde."
tags = ["hardware", "tools"]
date = 2026-12-22T04:09:17+01:00
draft = false
slug = "preco-sedem-gpu-cakalo-na-osmu"
+++

V prvých záznamoch zo servera s ôsmimi GPU mali inžinieri dobrý dôvod označiť na obrazovke práve jeden blok. Operácia, ktorá spájala výsledky z ôsmich zariadení, zaberala zhruba polovicu kroku pri spracovaní vstupného textu. Jeden účastník v nej strávil asi dvakrát toľko času ako iný. Tím sa už chystal operáciu prepísať. Najprv však urobil lacnejší pokus. Spočítal, koľko dát vôbec musí hardvér preniesť.

Pri tejto operácii, známej ako all-reduce, sa stretnú čiastkové výpočty. Každé zariadenie vypočítalo časť výsledku. Skôr než môže pokračovať, potrebuje aj príspevky ostatných. Profiler dokáže zaznamenať, kedy každé zariadenie do tejto časti programu vstúpi a kedy ju opustí. Čas teda môže zmerať správne, aj keď prvé vysvetlenie nesedí. Zariadenie, ktoré vlastnú prácu skončilo najrýchlejšie, môže práve preto stráviť v spoločnej operácii najviac času.

## Koľko mali spoje preniesť?

Pre dávku 4 096 vstupných tokenov tím odhadol približne 39 megabajtov dát pri výmene na dva priechody. Bol to odhad priaznivý pre hypotézu o pomalom prenose. Tím totiž počítal so širšou reprezentáciou dát, než akú skutočne používal kvantovaný výpočet v zázname. Pri samostatnom teste na rovnakom systéme dosahovala výmena 150 až 240 gigabajtov za sekundu. Aj pri nižšej rýchlosti vychádza čas na prenos 39 megabajtov asi na štvrť milisekundy.

Inžinieri však potrebovali vysvetliť odstup 7,81 milisekundy medzi príchodmi jednotlivých účastníkov. Aj spustenie spoločnej operácie chvíľu trvá a zo samostatného testu sa čas na vyťaženom serveri nedá predpovedať na mikrosekundu presne. Rozdiel bol napriek tomu približne tridsaťnásobný aj pri nižšej prenosovej rýchlosti. Prepísanie kódu by mohlo skrátiť menší z týchto časov. Väčší však nevysvetľovalo. Ďalšie meranie muselo zachytiť aj to, čo zariadenia robili pred výmenou.

Tím dvakrát spustil rovnaký príkaz na obsluhu požiadaviek. Výpočtový čas GPU na iteráciu sa líšil najviac o 0,7 %. Server však v jednom pokuse obslúžil 53,3 požiadavky za sekundu a v druhom iba 42,9. Pri pomalšom behu všetkých osem zariadení občas stálo 130 až 160 milisekúnd. Pomalý spoj medzi dvoma pracujúcimi GPU by bol jeden druh problému. Osem nečinných GPU odkázaných na to, kedy im procesor zadá ďalšiu prácu, si pýtalo iný test.

## Keď procesor musí spúšťať každý krok

Pri niektorých tvaroch vstupných dát už systém zachytil postupnosť operácií v grafe HIP. Môže ju preto odoslať naraz. Iné tvary dát graf nepokrýval. Pri nich musel procesor osobitne odoslať dlhší sled operácií. Ďalšia práca na hostiteľskom počítači mohla tento sled prerušiť. Oneskorenie sa potom v zázname objavilo pod názvom najbližšej operácie, ktorá potrebovala všetkých účastníkov.

Na hostiteľskom počítači bez konkurenčnej záťaže trvala najdlhšia takáto prestávka 2,7 milisekundy. Inžinieri pri niektorých operáciách vymenili aj výpočtové jadrá GPU. Odstup medzi príchodmi v skúmanej iterácii klesol zo 7,81 na 0,017 milisekundy. Rozšírením grafu ďalej obmedzili kolísanie, hoci celkový čas najpomalšieho účastníka sa pri tomto meraní zmenil len nepatrne. Každé porovnanie odpovedalo na inú otázku. Sčítaním úspor by tím započítal časť toho istého času dvakrát.

Až potom mali inžinieri dosť stabilný záznam na to, aby rozlíšili, čomu sa venuje samotná GPU. Veľa času zaberalo násobenie matíc pre expertov v modeli gpt-oss-120b. Pri spracovaní dlhého vstupu možno zoskupiť veľa tokenov. Pri generovaní ďalšieho tokenu môže byť naraz k dispozícii menej riadkov na výpočet. Usporiadanie dát, ktoré sa oplatí pri veľkom násobení, si pri menšom môže vyžiadať toľko dopĺňania prázdnych miest, že výpočet spomalí.

## Čo stojí zapojenie ôsmich zariadení

Zmeny implementácie sú viditeľné na dvoch miestach. V knižnici AITER od AMD pribudli vyladené nastavenia pre maticové operácie. Vo vLLM teraz výber rozloženia škálovacích hodnôt závisí od počtu zariadení, medzi ktoré sa model delí. V 23 z 28 testovaných konfigurácií so štyrmi alebo ôsmimi zariadeniami zvíťazilo jednoduchšie rozloženie s pravidelným odstupom. Zložitejšie malo naďalej využitie pri menej rozdelenom výpočte. Spoločná voľba tiež zabezpečila, aby kód načítavajúci váhy aj kód, ktorý ich používa, pracovali s rovnakým rozložením.

Zverejnené východiskové merania pokrývali 32 konfigurácií tohto modelu a hardvéru. Oproti porovnateľným behom zvýšil celý súbor zmien priepustnosť v geometrickom priemere o 63 % pri rovnako dlhom vstupe a výstupe a o 48 % pri výrazne dlhšom vstupe. Výsledok opisuje obsluhu požiadaviek celým systémom. Nedá sa z neho priradiť časť zlepšenia konkrétnej zmene ani ho preniesť na iný model.

Jedno zo záverečných porovnaní malo osobitný význam pre toho, kto bude zariadenie platiť. Pri 256 súbežných požiadavkách s dlhším vstupom zvládla jedna inštancia na ôsmich GPU 1,28-násobok prevádzky inštancie na štyroch. Potrebovala však dvakrát viac kariet. Po prepočte na počet zariadení dosiahla každá GPU vo väčšej inštancii 64 % priepustnosti jednej GPU v menšej. Osem kariet, ktoré na prvom zázname čakali jedna na druhú, môže zákazníkov obsluhovať aj v dvoch skupinách po štyroch.

## Zdroje

- AMD Team (2026). *When the Trace Blamed All-Reduce*. https://vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce
- ROCm contributors (2026). *Tuned configuration and dispatch for MoE matrix multiplication*. https://github.com/ROCm/aiter/pull/3428
- vLLM contributors (2026). *Hybrid CDNA4 swizzle gate for A8W4 MoE*. https://github.com/vllm-project/vllm/pull/44804
