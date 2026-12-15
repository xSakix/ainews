+++
title = "Prázdna tabuľka, ktorú odhalil model IBM"
description = "IBM naučila malý model napísať si pred riešením úlohy vlastné kontroly. Na chýbajúcom riadku vidno, čo dokáže takýto postup opraviť. Dva spôsoby hodnotenia tej istej tabuľky zase ukazujú hranice jeho spoľahlivosti."
tags = ["research", "tools", "models"]
date = 2026-12-15T04:05:00+01:00
draft = false
slug = "prazdna-tabulka-ktoru-odhalil-model-ibm"
+++

Mesiac niekedy vidno aj cez deň. V príklade, ktorý IBM Research zverejnila 14. decembra, mal model vysvetliť prečo a odpoveď usporiadať do tabuľky. V jednom stĺpci mal pomenovať dôvody a v druhom ich vysvetliť. V každej bunke mohlo byť najviac 20 slov. Prvá odpoveď mala hlavičku. Pod ňou nebolo nič.

V bežnom rozhovore by sa tým výmena mohla skončiť. Na nedostatok by musel upozorniť človek, ktorý otázku položil. V ukážke IBM už krátky program v Pythone obsahoval podmienky prijatia odpovede. Jedna kontrola zistila, že tabuľka má primálo riadkov. Ďalšia hľadala vysvetlenie o Mesiaci a žiadne nenašla. Systém to skúsil znova. V ďalšej odpovedi už boli tri riadky s dôvodmi a vysvetleniami.

## Kto píše test?

Výskumníci natrénovali generátor založený na jazykovom modeli Granite. Mal si prečítať zadanie a napísať program, ktorý ho splní. Časť práce mohol program vykonať v Pythone a ďalšiu zveriť modelu. Ku konkrétnemu volaniu mohol pripojiť aj kontrolu. IBM použila otvorenú knižnicu Mellea, ktorá spája bežnú programovú logiku s volaniami modelov. Vývojár si v príklade s Mesiacom môže pozrieť, ktoré podmienky musia byť splnené, aby program výsledok prijal.

Pri čítaní hotovej tabuľky možno ľahko prehliadnuť rozdiel medzi dvoma z týchto podmienok. Počítať slová vie Python. Kontrola môže označiť bunku, ktorá prekročila limit, a pri ďalšom pokuse uviesť konkrétny dôvod na jej skrátenie. Posúdiť, či krátka veta skutočne vysvetľuje viditeľnosť Mesiaca cez deň, je iná úloha. V ukážke ju program zverí modelu. Obe kontroly vrátia verdikt, ale iba pri jednej stačí počítať.

Obom verdiktom predchádza rozhodnutie, čo vlastne zadanie vyžaduje. Tu zaň zodpovedá generátor. Ak si zapamätá názvy oboch stĺpcov, ale zabudne na slovný limit, odpoveď môže prejsť všetkými kontrolami programu a pritom porušiť zadanie. Človek si môže v zázname porovnať kontroly s pôvodnou formuláciou. Samotný úspešný výsledok nezachytí požiadavku, ktorú nikto nepreložil do testu.

## Ako naučiť model písať program

Shanmukha Guttula a jeho kolegovia opísali metódu v preprinte zo 4. decembra. Tím trénoval adaptéry, zatiaľ čo základné váhy modelov Granite zostali pevné. Na úvodnú fázu väčší model vytvoril dvojice pokynov a programov. Tím ponechal programy, ktoré sa dali spustiť a prešli kontrolami kvality. Pre generátor s tromi miliardami parametrov použil približne 34 000 dvojíc, pre model s ôsmimi miliardami 24 000. V nasledujúcej fáze pre každý pokyn vybral a spustil viacero navrhnutých programov.

Programátor zvyčajne vopred vie, ku ktorej funkcii test patrí. Tu generátor rozhoduje aj o tom, koľko volaní modelu si práca vyžaduje, kam umiestniť kontrolu a ktoré volanie zopakovať, ak výsledok nevyhovel. Pri opätovnom spustení celého programu by sa zahodila aj práca, ktorá už kontrolou prešla. Ak by sa znova generoval samotný program, systém by dokonca dostal príležitosť zmeniť podmienky úspechu. Pri pevnom programe pozorovateľ rozozná opravenú odpoveď od ľahšieho testu.

Autori vyskúšali aj jednoduchšie možnosti. Základný model požiadali, aby písal programy bez špecializovaného tréningu. V ďalších pokusoch ho dolaďovali len na odpovediach alebo mu zadali, aby svoje odpovede posúdil a upravil. Ani jeden postup nepriniesol rovnaké zlepšenie v plnení pokynov. Samostatný agent, ktorý požiadavku rozdelil na úlohy a skontroloval spojený výsledok, dopadol pri menšom modeli horšie ako priama odpoveď. Pri väčšom jej približne zodpovedal. Samotné rozdelenie práce na kroky v týchto porovnaniach nestačilo.

## Čo priniesol ďalší pokus

Pri opakovaní má zmysel porovnať, na čo iné mohol systém výpočtovú kapacitu navyše využiť. V jednom experimente IBM ponechala vygenerované programy bez zmeny a spustila ich s lokálnou opravou aj bez nej. V siedmich testoch plnenia pokynov menší model prekonal priamu odpoveď o 2,0 bodu ešte pred opravou. Oprava pridala ďalších 2,3 bodu. Pri väčšom modeli dosiahli príslušné zlepšenia 1,9 a 1,7 bodu.

Výskumníci tiež nechali model vytvoriť viacero úplných odpovedí a vybrali najlepšiu. Pri menšom modeli si lokálna oprava vyžiadala približne 188 dodatočne vygenerovaných tokenov na úlohu, výber najlepšej odpovede asi 495. Druhý postup priniesol o niečo väčší prínos pri plnení pokynov. Počty tokenov zahŕňajú aj kontrolu vykonanú modelom. Ide o priemery z desiatich testov, ktoré merajú vygenerovaný text. Z nich sa nedá určiť, ako dlho by používateľ čakal. Metódy sa líšili aj nastavením výberu výstupov.

V hlavnom hodnotení na desiatich testoch dosiahol menší model s vygenerovanými programami priemer 47,2 bodu. Priblížil sa tak k 48,4 bodu väčšieho modelu pri priamej odpovedi. Pri použití rovnakej metódy sa zlepšil aj väčší model. Oprava pomáhala najmä pri požiadavkách s podmienkami, ktoré sa dajú spočítať. Je rozdiel povedať modelu, že odpoveď pôsobí slabo, a označiť konkrétnu bunku, ktorá porušila uvedený limit.

## Dvaja hodnotitelia čítajú rovnaké odpovede

V tabuľkovom teste TreB sa presná zhoda a hodnotenie modelom pohli opačným smerom. Pri modeli s ôsmimi miliardami parametrov stúplo skóre presnej zhody z 0,1 na 19,0. Skóre pridelené hodnotiacim modelom kleslo zo 60,8 na 58,4. Rovnaký smer rozporu sa ukázal aj pri menšom modeli. Hodnotenie založené iba na presnej zhode by tento rozpor prehliadlo. Pri zverejnení samotného skóre hodnotiaceho modelu by zase zanikla zmena v tom, ako často výstup zodpovedal očakávanej odpovedi.

V online ukážke IBM si čitateľ môže prezrieť vygenerovaný program aj záznam opakovaných pokusov. Pri ďalšom behu môžu vzniknúť iné kontroly a po vyčerpaní povoleného počtu pokusov môže zostať odpoveď neuspokojivá. V zaznamenanom príklade s Mesiacom vie čitateľ overiť prvé zlyhanie aj bez znalosti astronómie. Pred sebou má dva názvy stĺpcov a žiadne riadky. Až pri druhom pokuse sa pod hlavičkou objaví obsah, ktorý môže posúdiť.

## Použité zdroje

- Guttula, S., et al. (2026). *Programmatic Inference: Compiling Language-Model Requests into Self-Verifying Programs*. https://arxiv.org/abs/2612.08326
- IBM Research (2026). *Programmatic Inference: Compiling Requests into Self-Verifying Programs*. https://huggingface.co/blog/ibm-research/programmatic-inference
- Mellea contributors. *Mellea: a library for writing generative programs*. https://github.com/generative-computing/mellea
