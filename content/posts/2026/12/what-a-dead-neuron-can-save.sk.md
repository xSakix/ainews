+++
title = "Koľko miesta ušetrí neaktívny neurón"
description = "Aktor Lab spočítalo neaktívne neuróny v súbore váh s veľkosťou 240,53 GiB. Koľko miesta používateľ ušetrí, závisí aj od toho, či musia mať všetci experti rovnakú šírku."
tags = ["hardware", "tools"]
date = 2026-12-23T04:07:18+01:00
draft = false
slug = "kolko-miesta-usetri-neaktivny-neuron"
+++

V audite vyčnievala šestnásta vrstva. V tejto časti predbežného modelu NemoChonk-Flash od Mistralu nameralo Aktor Lab 75,46 % úplne neaktívnych neurónov v expertných sieťach. Za všetkých 36 skúmaných vrstiev to bolo 17,48 %. Človek, ktorý zisťuje, či sa mu model zmestí do počítača, má pred sebou dve odlišné percentá. Stále však nevie, koľko bajtov môže vynechať softvér na jeho konkrétnom stroji.

Lasse a Niklas Lenz zverejnili audit spolu s nástrojom weight-xray napísaným v Pythone. Dokáže preskúmať verejný model bez toho, aby najprv ukladal na disk stovky gigabajtov. Model sa spúšťa načítaním súboru číselných váh získaných pri tréningu. Pri veľkých modeloch sú váhy rozdelené do viacerých súborov. Z hlavičky sa dá zistiť, kde sa tenzor začína, aký má tvar a v akom formáte sú uložené jeho čísla. Ak server umožňuje vyžiadať si rozsah bajtov, nástroj si načíta príslušnú časť súboru.

## Ktoré nuly sa počítajú?

Jedna nula v stĺpci spravidla neušetrí nič. Predstavme si stĺpec váh, cez ktorý výstup jedného vnútorného neurónu vstupuje do ďalšieho výpočtu. Ak sú všetky položky stĺpca nulové, každá možná hodnota neurónu prispeje k ďalšiemu výsledku nulou. Jeho odstránenie teda môže zachovať výpočet. Ak zostane čo len jedna nenulová položka, tento argument prestáva platiť. V súbore môže byť množstvo núl roztrúsených po rozličných stĺpcoch bez toho, aby sa takto dal odstrániť čo len jeden celý stĺpec.

Aj slovo nula má svoje úskalie. Niektoré formáty ukladajú kladnú a zápornú nulu s rozdielnymi bitmi. Po vynásobení bežnou konečnou hodnotou aktivácie prispejú obe nulou. Nástroj, ktorý hľadá iba samé nulové bity, záporné nuly prehliadne. Weight-xray preto pri príslušných formátoch zohľadňuje aj znamienko. Osobitne označuje odhady získané zo vzorky. Vzorka môže zlacniť audit, no o neprečítanej časti súboru stále poskytuje iba odhad.

Autori uvádzajú aj kontrolný príklad. Pri skúmaní jedného modelu DeepSeek napočítali 11,66 % bežných nulových štvorbitových hodnôt, ale ani jeden neaktívny neurón z 368 640 preskúmaných. Pri menšom predbežnom modeli NemoChonk-Nano rýchla vzorka naznačovala približne 3,39 % neaktívnych neurónov. Úplná kontrola 28 vrstiev priniesla 1,90 %. Vývojár, ktorý by vynásobil veľkosť súboru prvým percentom, by teda vychádzal z nesprávneho odhadu ešte pred posúdením spôsobu uloženia.

## O veľkosti rozhoduje najširší expert

Predstavme si dvoch expertov, ktorí majú na začiatku po osem stĺpcov. Prvý môže prísť o štyri stĺpce, druhý iba o jeden. Pri samostatnom uložení by zostali štyri stĺpce v prvom a sedem v druhom, spolu jedenásť. Program, ktorý pre oboch očakáva rovnakú šírku, potrebuje miesto na dvakrát sedem stĺpcov. Zo šestnástich teda ušetrí dva, hoci jednotlivo by sa dalo odstrániť päť. Počet v správe nástroja tak môže byť správny, aj keď používateľ so súčasným softvérom ušetrí menej.

Skutočné implementácie navyše zaokrúhľujú šírku nahor na násobok, s ktorým dokážu efektívne pracovať výpočtové jadrá. Pri predbežnom modeli Flash autori odhadujú úsporu 35,10 GiB, ak sa môže každý expert zmenšiť samostatne a šírku netreba zaokrúhľovať. Pri násobkoch čísla 128 sa odhad zníži na 34,27 GiB. Ak má byť popri tom šírka jednotná, zostane 17,63 GiB. Používateľovi s bežným softvérom na spúšťanie modelov je najbližší posledný údaj. Všetky tri vychádzajú z rovnakého súboru váh.

Iná možnosť je zaznamenať, kde sa každý expert začína a akú má šírku. Weight-xray dokáže takýto záznam uložiť vedľa zmenšených váh. Na jeho načítanie treba softvér, ktorý danému usporiadaniu rozumie. Samotné zmenšenie súboru teda nezaistí, že ho bežná inštalácia otvorí. Jeho veľkosť neurčuje ani to, koľko pamäte zaberie dlhý rozhovor. Model počas behu uchováva okrem váh aj údaje o predošlých tokenoch.

## Čím prešiel menší súbor

Projekt obsahuje aj výrečný pokus na osemmiliardovom modeli NVIDIA. Autori tentoraz povolili odstrániť aj váhy veľmi blízke nule. Tým sa mení aj význam výsledku. Presne nulový príspevok možno vylúčiť na základe samotného výpočtu. Malý príspevok zostáva nenulový a jeho význam závisí od vstupov. Overovací program porovnáva vzorky blokov na syntetických vstupoch. Nespúšťa celý model v jazykovom teste od vstupu až po odpoveď.

Pri zaznamenanom pokuse ušetrili rôzne šírky podľa vrstvy približne 0,145 GiB. Pri jednotnej šírke sa neušetrilo nič, pretože niektoré neskoršie vrstvy potrebovali všetky pôvodné stĺpce. Porovnania blokov prešli numerickými kontrolami projektu. V závere správy sa dá ľahko prehliadnuť odhad hardvéru. Pred odstránením váh mala odporúčaná karta pre uvedený kontext 128K pamäť 24 GB. Po ich odstránení mala stále 24 GB.

## Zdroje

- Aktor Lab (2026). *Weight-xray audit and pruning results*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/README.md
- Aktor Lab (2026). *Checkpoint pruner*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/weight_xray/pruner.py
- Aktor Lab (2026). *Pruner and structural verification tests*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/tests/test_pruner_v040.py
