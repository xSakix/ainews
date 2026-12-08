+++
title = "Model si pamätal Rusko, no odpovedal za nesprávnu osobu"
slug = "model-si-pamatal-rusko-no-odpovedal-za-nespravnu-osobu"
description = "Úprava krajiny jednej osoby spôsobila, že deväť z desiatich jazykových modelov uviedlo nové hlavné mesto pri inej osobe, ktorej pôvodná krajina sa nezmenila. Štúdia vystopovala chybu k riedkemu smerovaciemu okruhu: druhá spomienka zostala zachovaná, no model čítal z prvej."
tags = ["research", "models"]
date = 2026-12-08T04:10:51+01:00
draft = false
+++

Doktorand napíše na tabuľu dve mená a od každého nakreslí šípku k Rusku. Model pri oboch osobách odpovie Moskva. Výskumník zmaže šípku Amandy, vnútri siete ju nasmeruje k Francúzsku a čiaru Ivy nechá bez zmeny. Keď sa modelu spýta na Ivy, odpovie Paríž.

*Úvodná a záverečná scéna tohto článku sú ilustračné; osoby v nich sú vymyslené.*

Úprava sa týkala Amandy. Krajina Ivy bola v sieti stále Rusko. Napriek tomu deväť z desiatich modelov s otvorenými váhami odpovedalo za nesprávnu osobu, uvádza preprint autorov YuJieho Huanga, WenWua Heho a Zhuo-Xu Cuia. Ich experimenty odhaľujú zlyhanie, ktoré bežné testy presnosti nedokážu zachytiť: keď majú dve entity rovnakú odpoveď, model môže smerovať obe otázky cez rovnaký zdroj a pôsobiť správne, kým sa jeden fakt nezmení.

## Správne odpovede skrývali spoločný zdroj

Výskumníci testovali desať modelov doladených na pokyny z rodín Qwen3, Gemma3, Qwen2.5 a hybridnej Qwen3.5 s veľkosťou od 4 do 32 miliárd parametrov. Ich najjednoduchšie prompty obsahovali dve osoby z rovnakej krajiny a následnú otázku o hlavnom meste jednej z nich.

Pred úpravou je Moskva správna pri Amande aj Ivy. Hodnotiteľ vidí správne slovo, no nevie určiť, ktorá veta ho poskytla. Model si môže zachovať dve nezávislé asociácie alebo môže opakovanú hodnotu považovať za jeden zdroj a nasmerovať k nemu obe osoby.

Tím túto skrytú voľbu odhalil nahradením internej reprezentácie krajiny iba pri prvej osobe. V pri trénovaní nepoužitej (held-out) testovacej množine zásah vytvoril 1 153 presahov medzi osobami. Deväť modelov uviedlo pri nezmenenej druhej osobe nové hlavné mesto prvej osoby. V 99,1 % týchto zlyhaní sa upravená osoba v prompte nachádzala ako prvá.

Účinok poradia bol dôležitý. Naznačil, že model nerozšíril iba novú hodnotu do okolitých aktivácií. Niečo v pôvodnom priebehu modelu označilo neskoršiu osobu ako entitu, ktorá zdieľa zdroj so skoršou osobou.

## Spomienka zostala, no vyhľadávanie sa presunulo

Autori mechanizmus nazývajú Shared-Source Pointer Retrieval. Má dve fázy oddelené v rôznych častiach siete.

Skoré hlavy pozornosti (attention heads) porovnávajú dve tvrdenia, kým obe ešte obsahujú rovnakú krajinu. Na neskoršiu osobu zapíšu signál spoločného zdroja. Po úprave tento signál pri otázke prečíta iná skupina neskorých hláv pozornosti. Tieto hlavy nasmerujú otázku k hodnote zo skoršej vety.

Neskorá fáza je riedka. Podľa modelu nieslo väčšinu účinku osem až 20 softmaxových hláv pozornosti. Spoločne pracovali v trojrozmernom pozičnom podpriestore, ktorý reprezentoval pozície viet. Obrátenie smeru usmerňovania nielen opravilo test, ale vymenilo odpovede pri odlišných krajinách až v 99,5 % dvojíc.

Najsilnejší dôkaz poskytla nezmenená spomienka. Sonda v jednotlivých vrstvách zistila, že vlastná reprezentácia krajiny Ivy zostala Ruskom až po poslednú vrstvu v 97,8 % prípadov presahu. Model fakt nevymazal. Pri tvorbe odpovede vybral nesprávny zdroj.

Toto rozlíšenie oddeľuje uloženie od použitia. Model môže obsahovať potrebnú informáciu a napriek tomu zlyhať, pretože jeho cesta vyhľadávania smeruje inam. Test, ktorý sleduje iba výstup, nedokáže určiť, ktorá časť zlyhala.

## Dva zásahy oddelili časti okruhu

Výskumníci testovali skorú a neskorú fázu samostatne. Blokovanie skorých ukazovacích hláv pred úpravou zabránilo 1 111 z 1 153 presahov v testovacej množine, teda opravilo 96,4 % prípadov. Blokovanie porovnateľnej cesty až v neskorej fáze opravilo 18,3 %.

Potom usmerňovali záverečnú otázku štyrmi fixnými vektormi v trojrozmernom priestore pozícií viet. Tento zásah opravil až 100 % syntetických zlyhaní. Tie isté vektory dokázali zámerne presmerovať odpoveď k druhej vete, čo poskytlo kauzálny dôkaz, že podpriestor ovládal výber zdroja a nielen s ním koreloval.

Experimentálny dizajn oddeľoval objavenie okruhu od hodnotenia. Kalibračná skupina fixovala formátovanie a vrstvu, do ktorej sa zapisovali fakty. Vývojová skupina vybrala hlavy a odhadla pozičný priestor z dát. Výskumníci tieto voľby zmrazili pred hodnotením vyváženej množiny 400 dvojíc s 800 menami, ktoré sa v skorších skupinách nevyskytovali.

Obe fázy sa rozdelili aj pri rôznych metódach úpravy. Metódy úpravy váh ako ROME, MEMIT a AlphaEdit zachovali geometriu dvoch viet, preto zostalo neskoré usmerňovanie účinné. Úprava v kontexte s tromi príkladmi vložila tretiu vetu a posunula pozície; fixné neskoré vektory potom opravili iba 7,2 % zlyhaní, kým silnejším sa stal skorý zásah nezávislý od pozície.

## Chyba sa preniesla medzi metódami úpravy

ROME ukázal, že faktickú asociáciu v transformeri možno zmeniť úpravou jednej matice v module feed-forward v strednej vrstve. MEMIT rozšíril tento prístup na tisíce asociácií. AlphaEdit neskôr obmedzil aktualizácie na nulový priestor, ktorý mal zachovať nesúvisiace znalosti.

Nová štúdia neukazuje, že tieto metódy jednoducho zničili susedný fakt. Ukazuje iné zlyhanie: reprezentácia suseda môže prežiť, kým kontext nasmeruje vyhľadávanie cez upravenú entitu. Zmrazený okruh sa preniesol medzi ROME, MEMIT, AlphaEdit, kontrastívnym pridaním aktivácie, úpravou znalostí v kontexte aj bežnými aktualizáciami v prirodzenom jazyku.

Autori testovali aj skutočných ľudí z úprav občianstva CounterFact. Izolovaní partneri s rovnakou krajinou vykazovali presah zriedka. Keď sa obe osoby spomenuli spoločne bez opakovania názvov krajín, presah vzrástol na 31,5–34,5 %, teda na viac než dvojnásobok oproti dvojiciam z rôznych krajín. Neskoré usmerňovanie znížilo tieto zlyhania o 37,1–52,7 % v 1 755 úpravách bez vzniku strát zdroja.

Hranice výsledku zostávajú úzke. Štúdia skúma prompty s krajinou a hlavným mestom, dvojice podľa občianstva a modely najviac s 32 miliardami parametrov. Jej fixné vektory usmerňovania závisia od geometrie krátkych viet a po jej zmene sa musia znova indexovať. Dialóg s viacerými vzťahmi, väčšie modely a otvorené generovanie zostávajú netestované.

## Nesprávna odpoveď môže existovať spolu so správnym faktom

Úprava znalostí sa často hodnotí podľa účinnosti, zovšeobecnenia a špecifickosti. Upravená odpoveď sa má zmeniť, zmena má prežiť parafrázu a nesúvisiace odpovede majú zostať bez zmeny. Vyhľadávanie cez spoločný zdroj pridáva ďalšiu otázku: keď sa dva fakty náhodou zhodujú, sleduje model, ktorej entite patrí každý z nich?

Odpoveď štúdie je znepokojivá, pretože pôvodné správanie vyzerá dokonale. Pred zásahom vedie každá cesta k Moskve. Chyba sa ukáže až vtedy, keď sa oba zdroje prestanú zhodovať.

Výskumník sa vráti k tabuli a cez spoločný ukazovateľ nakreslí malý kríž. Upravená šípka Amandy stále končí vo Francúzsku. Čiara Ivy stále končí v Rusku. Model teraz odpovie pri jednej Paríž a pri druhej Moskva.

## Použité zdroje

- Fang, J., Jiang, H., Wang, K., et al. (2024). *AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models*. https://arxiv.org/abs/2410.02355
- Huang, Y., He, W., & Cui, Z. (2026). *Right Fact, Wrong Person: Tracing Shared-Source Retrieval Across Model Scales and Architectures*. https://arxiv.org/abs/2612.01038
- Meng, K., Andonian, A., Belinkov, Y., & Bau, D. (2022). *Locating and Editing Factual Associations in GPT*. https://arxiv.org/abs/2202.05262
- Meng, K., Sen Sharma, A., Andonian, A., et al. (2023). *Mass-Editing Memory in a Transformer*. https://arxiv.org/abs/2210.07229


