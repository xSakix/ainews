+++
title = "Ai2 natrénoval výskumného agenta bez živého webu"
slug = "ai2-natrenoval-vyskumneho-agenta-bez-ziveho-webu"
description = "Ai2 natrénoval 4B agenta DR Tulu 2 v lokálne simulovaných vyhľadávacích prostrediach. Uvádzané náklady na vyhľadávanie klesli zo 4 548 na 17,52 dolára."
tags = ["research", "agents", "models"]
date = 2026-12-02T03:58:34+01:00
draft = false
+++

 Výskumný agent začal otázkou o capybaras.  Vyhľadávala zbierku vedeckých prác 35-krát, prečítala 17 strán a zhromaždila 75 faktov z 50 dokumentov.  Potom napísala novú otázku o výskume, rubriku s 20 predmetmi a stopu, ktorú by musel nasledovať iný agent.

 Tento príklad pochádza z nového rámca DR-A všetko, čo vytvára praktické prostredie pre vysoko-výskumných agentov. Ai2 používal tieto prostredia na výcvik DR Tulu 2, 4-miliardový parameterový model, ktorý prehľadáva, číta a píše správy.  Inštitút vydal 1. decembra údaje o hmotnostiach, kódoch, školeniach a prostrediach.

## Vyhľadávanie sa stalo úzkym miestom trénovania

Hlboko-výskumní agenti sa učia pomocou opakovaných pokusov.  Vydávajú otázky, otvorené stránky, zbierajú dôkazy a dostávajú odmenu za konečnú odpoveď. Podľa Ai2 si tento proces môže vyžadovať viac ako 100 pátraní po jednom pokuse a zhruba desať miliónov dotazov počas tréningu.

 Pôvodná DR Tulu prehľadávala živý web prostredníctvom komerčných API. Ai2 hovorí, že účet za vyhľadávanie dosiahol 5 000 dolárov za jeden pokus. Rate limits tiež nechal tréningové hardvér čakanie: v porovnaní s DR Tulu 2, live-web rollout čakal v priemere 186 sekúnd na vyhľadávanie.

DR-Anything posúva túto aktivitu do miestneho prostredia.  Začína zbierkou dokumentov a malým súborom semien, ktoré môžu byť mená, fakty alebo dokumenty, ktoré používatelia otvorili.  Vycvičený výskumný agent prehľadá zbierku, zhromažďuje dôkazy a vyvoláva otázky.  Krátke otázky dostávajú odpovede na otázky; dlhšie správy dostávajú hodnotenie rubriky.

 Rámec neopúšťa agenta s čistým súborom podporných dokumentov. Pre každú vygenerovanú otázku navrhuje pravdepodobné vyhľadávanie, získa prvých desať výsledkov a pridá tieto stránky do zbierky. Rozptyľovanie a irelevantné materiály zostávajú v prostredí. Miestny vyhľadávač používa BM25, zavedenú metódu zladenia termínov, ktorá je slabšia ako moderné sémantické vyhľadávanie, ale dostatočne lacná na to, aby fungovala na stupnici.

## Slabší vyhľadávač vytvoril náročnejší tréning

Ai2 zámerne držal retriever jednoduchý. Ak sa dôkazy dajú ľahko získať, model môže uspieť bez toho, aby sa naučil preformulovať otázku alebo sledovať dlhšiu stopu.  Slabší retriever núti politiku vyskúšať viac vyhľadávania, čítať viac stránok a rozhodnúť, kedy dôkazy sú dostatočné.

Tím postavil tri prostredia. General Web trénoval agenta, aby prepojil dôkazy cez zdroje.  Financie používali dlhé finančné dokumenty.  Veda si vyžadovala syntézu výsledkov výskumu. DR Tulu 2 začal od Qwen3,5-4B a trénoval prostredníctvom posilnenia učenia sa o týchto prostrediach v poradí.

Na rozdiel od niekoľkých otvorených výskumných agentov tento proces nepoužíval žiadne dolaďovanie písaných učiteľov pod dohľadom a žiadnu destiláciu z väčšieho modelu.  Každé prostredie bolo vystavené dvom nástrojom.  Vyhľadávanie vrátené útržky z desiatich výsledkov. Webterminál priniesol plné stránky a nechať agenta skontrolovať pomocou bežných nástrojov príkazového riadku, ako sú `grep` a `head`.

 Nastavenie podporilo 128 000-taken kontext a až 150 nástrojov volá na pokus.  Skoršie otvorené agenti bežne vyškolení s kontextmi od 16 000 do 64 000 žetónov a niekedy povolené len desať nástrojov hovory, podľa Ai2 je porovnanie.

## Náklady sa presunuli z dopytov do prípravy

Ai2 uvádza, že stavba a používanie simulovaných prostredí stojí $17.52 pri vyhľadávaní API poplatky, v porovnaní so $4,548 pre ekvivalentné live-web školenia. Školiace prehliadky potom prebiehali lokálne.  Priemerné hľadanie čakanie spadlo zo 186 sekúnd na 0,8 sekundy.

Šetrenie nezbavuje životné prostredie.  Dokumenty sa musia zbierať, indexovať a uchovávať. Schopný model vytvára otázky a rubriky.  Tréning stále čerpá čas urýchľovania. Porovnaním sa izoluje opakujúci sa vyhľadávací účet a oneskorenie, ktoré sa v ňom uvádza na dlhých nástupoch agentov.

 Miestne prostredie tiež mení to, čo výskumníci môžu kontrolovať.  Môžu skontrolovať dokumenty, ktoré priniesli odmenu, reprodukovať výsledky vyhľadávania agenta a vytvoriť špecializované zbierky. Ai2 uvádza, že až 100 ľudí vyvolalo otázky o zlepšení výkonnosti v novej oblasti výskumu.

 Kontrola vytvára ďalšie riziko. Agent by sa mohol naučiť vtipy simulátora skôr než všeobecnú výskumnú stratégiu.  Ústredným testom preto bolo, či by stratégia vyškolená proti miestnemu vyhľadávaniu BM25 mohla fungovať proti živému webu.

## Model uspel v testoch Ai2 na živom webe

Ai2 trénovaných rovnocenných agentov na tie isté otázky so simulovaným a živým hľadaním. Po 200 aktualizáciách si simulovaný agent skóroval 37.3 v BrowseCompe proti 34.4 pre live-webový tréning. To skóroval 53,5 proti 49,1 na FinSearchComp a 23,7 proti 22,7 na FrontierScience-Výskum. V priemere v rámci troch testov si simulovaná stratégia dosiahla 38,2 live-web hodnotenie, v porovnaní s 35,4 pre agenta vyškoleného na živom webe.

 Autori opisujú tento výsledok ako žiadny pozorovaný rozdiel medzi simuláciou a skutočným prostredím. Je užšie ako všeobecné tvrdenie, že syntetický postup sa vždy prenáša. Ten istý tím vybral prostredie, viedol školenie a vyhodnotil tri kritériá.  Výsledkom nie je nezávislá replikácia.

V širšom súbore desiatich referenčných hodnôt Ai2 uvádza priemerné skóre 49,3 pre DR Tulu 2.  Štartovací model skóroval 30.8. Tongyi DeepVýskum so samostatnou stránkou zhrnul 39,6, takže nový model 9,7 bodov dopredu. Na BrowseComp-Plus, Tongyi zostal mierne vpredu, 53,6 až 53.1.

 Veľkosť robí porovnanie zaujímavým. DR Tulu 2 má 4 miliardy parametrov. Ai2 hlási 49,3 pre 397-miliardový parameter Qwen3,5-397B-A17B v rovnakej tabuľke, rozdiel 0,9 bodu.  Vlastný systém stále vedie: GPT-6.1 Sol zaznamenal 65,7 v porovnaní s 48,8 v prípade DR Tulu 2.

To sú Ai2 merania.  Niektoré základné hodnoty používajú zhrňovač stránky s priemerom 30 miliárd, ktorý môže pridať medzi 2,0 a 11,7 bodov. Porovnávania cien predpokladajú, že ich základné modely sú cachered promps a cenovo potrénovaných agentov.  Vydané artefakty robia tvrdenia kontrolovateľnými, ale reprodukcia určí, koľko pochádza z modelu, prostredia a hodnotiaceho postroja.

## Tréningové prostredie sa stáva produktom

Uvoľňovanie zaobchádza s prostredím ako s súčasťou modelu. DR-Anything obsahuje stroje, ktoré zhromažďujú stránky, vytvára úlohy, vytvára triediace kritériá a slúži na vyhľadávanie.  Vývojári môžu nahradiť zbierky Ai2 vlastnými financiami, vedou alebo internými dokumentmi, potom vyškoliť agenta na otázky, ktoré môže zbierka podporiť.

 Tento prístup sa podobá simulácii v robotike a generované úložiská pre kódovacie agentov. Model sa učí zo sveta, ktorý výskumníci môžu resetovať, skontrolovať a reprodukovať predtým, než vstúpi do menej riadeného sveta, kde bude fungovať. Vzácny artefakt je preto viac ako jeden checkpoint 4B. Je to metóda pre výrobnú prax bez platenia za každú živú interakciu.

 Otázka capybara sa skončila ako malé prostredie svojho vlastného: 73 ďalších webových stránok, jedenásť simulovaných otázok a rubriku zostavenú z dôkazov.  Žiadny živý vyhľadávací účet neprišiel, keď sa z neho ďalší agent začal učiť.

## Použité zdroje

- Ai2. (2026). *Introducing DR Tulu 2: An Open Deep Research Agent Trained in Diverse Simulated Environments*. https://allenai.org/blog/dr-tulu2

- Ai2. (2026). *DR Tulu 2 Code and Training Infrastructure*. https://github.com/allenai/dr-tulu

- Ai2. (2026). *DR-Tulu2-4B Model Card*. https://huggingface.co/allenai/DR-Tulu2-4B

- Robertson, S., & Zaragoza, H. (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*. https://doi.org/10.1561/1500000019
