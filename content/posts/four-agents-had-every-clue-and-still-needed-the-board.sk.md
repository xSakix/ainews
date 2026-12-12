+++
title = "Štyria agenti mali všetky indície a spoločná tabuľa im aj tak pomohla"
description = "Štyri kópie jedného modelu vyriešili so spoločnou tabuľou 29 zo 60 otázok, pri nezávislom hlasovaní 18. Keď výskumníci tabuľu skryli, ukázalo sa, čo agentom priniesol výber indícií od ostatných."
tags = ["agents", "research"]
date = 2026-12-12T04:10:43+01:00
draft = false
slug = "ako-spolocna-tabula-pomohla-styrom-agentom"
+++

Štyria agenti mali vybrať miesto na evakuáciu. Každý dostal podklady, ktoré mal zvážiť. Jeden z nich posunul ostatným informáciu o pristávacích plochách. Boli už voľné. V tomto pokuse potom všetci štyria vybrali správnu odpoveď. Tento príklad sa dá ľahko pochopiť. Človek, ktorý rozhoduje, kde pristáť, by tiež chcel počuť kolegu, ktorý vie, v akom stave sú pristávacie plochy.

V správe, ktorú 11. decembra zverejnili Ben Burtenshaw a Kashif Rasul, však nájdeme aj ťažšie vysvetliteľný výsledok. V samostatnom pokuse dostali všetci štyria agenti hneď na začiatku všetky indície. Ani jeden už nemohol ostatným povedať nič, čo by predtým nevideli. Keď však smeli pred hlasovaním zapisovať indície na spoločnú tabuľu, zo 60 otázok zodpovedali správne 29. Pri nezávislom hlasovaní ich zvládli 18.

## Čo sa dostane na tabuľu

Výskumníci použili štvorbitovú verziu Qwen3-4B, ktorá sa zmestí aj na prenosný počítač. Každého agenta predstavoval samostatný rozhovor s tým istým modelom. V tíme neboli odborníci s odlišným tréningom ani posudzovateľ, ktorý by poznal odpoveď. Počas riešenia nepribúdali ani nové dokumenty. Kľúč so správnymi odpoveďami mal program, ktorý pokus riadil. Pri každej otázke premiešal možnosti rovnako pre všetky tímy.

HiddenBench vychádza zo skúsenosti, ktorú možno poznáte z porád. To, čo vedia všetci, môže zvádzať k vierohodnému omylu. Menej rozšírená informácia môže ukazovať iným smerom. V jednom variante dostal každý agent spoločné podklady a niekoľko indícií určených len jemu. V druhom mali všetci od začiatku všetko. Práve druhé usporiadanie umožňuje skúmať, čo správa zmení aj vtedy, keď neprináša novú informáciu.

Každý člen tímu mohol vygenerovať najviac štyri tokeny, ktorými označil indíciu alebo sa zdržal. Program skopíroval pôvodné znenie na tabuľu. Odstránil duplicity a odmietol odkazy na indície, ku ktorým odosielateľ nemal prístup. Agent tak mohol upriamiť pozornosť na určitý podklad. Nemohol ho prikrášliť, pripojiť dlhé zdôvodnenie ani na tabuľu napísať sebavedomý záver.

Zvyšok limitu zostal na samostatné uvažovanie a záverečné hlasovanie. Na tomto detaile záleží. Štyri kópie modelu môžu ľahko spotrebovať štvornásobok zdrojov oproti jedinému behu. Pri šesťdesiatich otázkach odložených na skúšku bol celkový limit pre každé usporiadanie 64 alebo 128 vygenerovaných tokenov. Štvorica si ich delila, samostatný agent mal celý limit pre seba.

## Tím, ktorý mohol prispievať, no nemohol čítať

Najpresnejšie porovnanie priniesol ďalší variant tabule. Program zachoval presne tie isté rozhodnutia o tom, ktoré indície poslať. Odpočítal za ne tokeny a každý agent si pamätal, čím sa pokúsil prispieť. Pred konečnou odpoveďou však program doručenú tabuľu skryl. Agenti už za poradu zaplatili. Prišli iba o možnosť vidieť, čo ostatní podčiarkli.

Keď mal každý od začiatku k dispozícii všetky indície, po tejto zmene klesol počet správnych odpovedí z 29 na 17. Štyria nezávislí hlasujúci dosiahli 18. Pri vyššom limite vyriešil samostatný agent so všetkými indíciami a celým rozpočtom 24 otázok. Tím s viditeľnou tabuľou dosiahol pri oboch limitoch 29. Prínos v tomto pokuse teda možno opísať pomerne presne. Výsledok hlasovania sa mohol zmeniť už preto, že niekto vybral pre kolegu fakt, ktorý si má prečítať znova.

Nezávislé pokusy sa dajú vyhodnotiť aj inak. Hodnotiteľ s kľúčom môže skupine prideliť bod vždy, keď správne odpovedal aspoň jeden člen, bez ohľadu na väčšinu. Podľa tohto priaznivého pravidla by pri spoločných podkladoch získala nezávislá skupina 21 bodov. Tím s tabuľou aj tak vyriešil o osem otázok viac. Na 29 by sa nedostal ani postup, ktorý by zo štyroch pôvodných pokusov vždy vybral správnu odpoveď, pokiaľ tam bola.

Aj intuitívnejší prípad s rozdelenými indíciami dopadol menej jednoznačne, než naznačuje príbeh o evakuácii. Pri vyššom limite tabuľa pomohla vyriešiť pätnásť otázok, v ktorých sa hlasujúci pomýlili. Zároveň však tím pokazil päť odpovedí, ktoré pri nezávislom hlasovaní trafil. Desať správnych odpovedí navyše je výsledný rozdiel. Pri návrhu kontrolného postupu sa oplatí zachovať si záznam aj o tých piatich stratách. Správa, ktorá presmeruje pozornosť, ju môže upriamiť aj na nevhodnú indíciu.

## Čo by mohol merať vývojársky tím

Autori zverejnili skripty aj záznamy výsledkov vrátane vybraných indícií a konečných hlasov. Na ich počítači M3 Max so 64 GB pamäte trvalo celé cvičenie po stiahnutí modelu približne štyridsať minút. Vývojár si môže najprv prezrieť jedinú otázku dvakrát, so spoločnými aj rozdelenými podkladmi. Potom môže porovnať bežné hlasovanie s odpoveďami po doručení správ. Zo záznamu vie presne zistiť, čo agenti smeli čítať v okamihu, keď sa ich odpovede rozišli.

Kontrolné pokusy zohľadňujú náklady na generovanie slov. Samostatnou otázkou zostáva čas čakania. Nezávislí agenti môžu pracovať súbežne, no tím so spoločnou tabuľou musí dokončiť výber správ skôr, než ich niekto bude čítať. Pri službe s pevnou lehotou na odpoveď by bolo treba započítať aj toto čakanie a čas potrebný na výber konečného výsledku. Rovnaké limity tokenov dávajú odpoveď na užšiu otázku, ktorú možno ľahšie opäť preskúšať.

V pokuse bol jediný model, jeden súbor otázok s výberom odpovede a tabuľa, na ktorú smeli iba odkazy na fakty zo zadania. Vývojári, ktorí agentom umožnia vymieňať si návrhy, výsledky testov či voľne formulované námietky, by skúšali iný zásah. Päť otázok si autori vyhradili na vývoj. Zostávajúcich šesťdesiat odhalilo viac než len celkové víťazstvo tímu. Pri časti úloh pomohlo znova sa pozrieť na podklad, ktorý mali všetci od začiatku.

## Zdroje


- Burtenshaw, B. (2026). *Training swarms: scripts and recorded results*. https://huggingface.co/buckets/burtenshaw/training-swarms
- Burtenshaw, B., & Rasul, K. (2026). *When does it help to let a swarm talk?* https://huggingface.co/blog/training-swarms-part-2
- *HiddenBench: Assessing Collective Reasoning in Multi-Agent LLMs via Hidden Profile Tasks* (2025). https://arxiv.org/abs/2505.11556
