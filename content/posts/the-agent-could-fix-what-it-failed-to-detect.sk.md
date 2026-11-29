+++
title = "Agent dokázal opraviť zlyhanie, ktoré neodhalil"
slug = "agent-dokazal-opravit-zlyhanie-ktore-neodhalil"
description = "Agenti s vlastným zdokonaľovaním písali úspešné programy, no po zmene prostredia neodhalili mnohé zlyhania. Keď ich privolal externý monitor, rovnakí agenti problém zvyčajne opravili."
tags = ["agents", "research"]
date = 2026-11-29T04:23:00+01:00
draft = false
+++

Služba mala o polnoci dosť serverov. Do rána sa však dopyt začal správať spôsobom, s ktorým riadiaci systém nepočítal. Program ďalej pridával a odoberal kapacitu podľa pravidiel, ktoré fungovali deň predtým. Jeho kontroly mlčali, zatiaľ čo skóre klesalo.

*Úvodná a záverečná scéna tohto článku sú ilustračné; osoby v nich sú vymyslené.*

Teng Cao, Yu Deng a Kristian Kersting podobnú poruchu nasimulovali v piatich kontrolovaných prostrediach. Ich nový preprint kladie úzku otázku o agentoch, ktorí zdokonaľujú vlastné programy: všimne si program po zmene sveta, že začal zlyhávať?

Často si to nevšimol. V štyroch z piatich oblastí kontroly, ktoré mali agenti napísať, neodhalili aspoň polovicu zlyhaní. Potom prišla podstatná časť experimentu. Keď výskumníci znovu privolali rovnakých agentov bez toho, aby im prezradili, čo sa zmenilo, agenti programy väčšinou opravili.

Systém sa dokázal zotaviť. Nemal však spoľahlivý spôsob, ako zistiť, kedy opravu potrebuje.

## Zdokonaľovanie sa skončilo pri skóre úlohy

Práca nadväzuje na výskum, ktorý z jazykových modelov robí autorov spustiteľných riadiacich stratégií (policy). Namiesto toho, aby model rozhodoval o každom kroku, agent napíše program, ktorého pravidlá fungujú samostatne. Logiku možno kontrolovať, vykonávanie je lacnejšie a neskôr môže agent po preskúmaní zlyhaní kód upraviť.

Cao a Deng pomáhali vytvoriť jeden z takýchto systémov, Kintsugi. Znalosti o riadiacej stratégii ukladá ako typované predikáty, operátory, pravidlá obnovy a monitory. Deterministická brána prijme úpravu iba vtedy, ak sa dá spustiť, prejde kontrolami a zlepší nameraný výkon bez porušenia chráneného správania. Agent zdokonaľuje tento artefakt; samotný model sa nemení.

Iné systémy skúmajú otvorené zdokonaľovanie bez pevného konca. Darwin Gödel Machine udržiava archív programátorských agentov, umožňuje modelom meniť ich kód a ponecháva si verzie s lepším výkonom. Autori uviedli, že úspešnosť v SWE-bench vzrástla z 20,0 na 50,0 % a v Polyglot zo 14,2 na 30,7 %. Experimenty pritom prebiehali v sandboxe a pod ľudským dohľadom.

Oba prístupy potrebujú hodnotiteľa, ktorý rozhodne, ktorá zmena zostane. V novej štúdii si hodnotiteľ vyberal programy podľa výsledku úlohy. Kontroly za schopnosť odhaliť budúce zlyhanie žiadnu odmenu nedostali. Dva programy tak mohli získať podobné skóre, hoci jeden z nich obsahoval kontroly, ktoré po nasadení mlčky zlyhali.

## Päť svetov sa po vývoji zmenilo

Výskumníci testovali arkádové hry Seaquest a Kangaroo, prostredie na prežitie Craftax, simulovanú úlohu automatického škálovania služby a AppWorld, ktorý predstavuje rozhrania aplikácií ako ovládateľný svet. Agenti najprv zlepšovali programy v pôvodnom prostredí. Výskumníci potom každý program zmrazili a zmenili pravidelnosť, od ktorej mohol závisieť.

Zmena mohla upraviť účinok akcie, oneskoriť pozorovanie, zmeniť pracovnú záťaž alebo význam odpovede API. Väčšinu zásahov napísali izolované relácie, ktoré nepoznali testovaný program ani jeho kontroly. Tím ponechal iba zmeny, pri ktorých sa úloha stále dala splniť.

Každý zmrazený program po zmene absolvoval desať epizód. Za zlyhanie sa považoval beh, pri ktorom si program zachoval menej než polovicu pôvodného skóre. Výskumníci sa potom pri tom istom zlyhaní pýtali dve samostatné otázky. Spustili kontroly programu poplach? A dokázal autor programu chybu opraviť bez informácie o tom, čo sa zmenilo?

Toto oddelenie je dôležité. Benchmark opravy zvyčajne začína až vtedy, keď si niekto problém všimne. Autonómny systém musí najprv rozhodnúť, že dôkazy odôvodňujú ďalšie nákladné volanie modelu.

Kontroly napísané Codexom neodhalili 52 % zlyhaní v Seaqueste, 55 % v Kangaroo, 64 % pri automatickom škálovaní služby a 89 % v prvej štúdii AppWorldu. Výnimkou bol Craftax: kontroly zachytili všetkých osem zlyhaní, vzorka však bola malá.

## Neodhalené zlyhania sa stále dali opraviť

Výskumníci vynútili privolanie agenta pri každom zlyhaní vrátane prípadov bez poplachu. Codex opravil 69 zo 77 tichých zlyhaní v Seaqueste, všetkých 37 pri automatickom škálovaní a všetkých 55 v AppWorlde. Opravené programy v Seaqueste si po zmene prostredia zachovali 81 % pôvodného výkonu, kým pred opravou to bolo 5 %.

Záznamy o behu obsahovali dosť informácií na odhalenie veľkej časti problému. Všeobecný monitor vytvorený zo záznamov bežných behov neodhalil 5 % zlyhaní v Seaqueste a 18 % v Kangaroo; pri automatickom škálovaní nevynechal žiadne. Za túto citlivosť sa platilo množstvom zbytočných poplachov: monitor reagoval pri 52–69 % zmenených jednotiek, v ktorých úloha stále fungovala.

AppWorld ukázal ďalší limit. Program nemohol priamo pozorovať, či je jeho hotová správa správna, a všeobecný monitor neodhalil 61 % zlyhaní. V Craftaxe zasa vyvolal toľko poplachov počas nezmenených dní, že nebol použiteľný.

Vlastné kontroly agentov mali užší záber. Často skúmali podmienky, ktoré ich pravidlá výslovne pomenovali, no ignorovali štatistické vzťahy v záznamoch o behu. Keď výskumníci pridali kontroly zaznamenaných vzťahov, väčšina neodhalených prípadov zmizla. Veľkú časť rozdielu odstránilo aj 32 náhodne vybraných vzťahov, hoci cielený výber fungoval lepšie.

## Jedna veta zmenila to, čo Codex napísal

Tím potom upravil zadanie. Codexu povedal, že porušenie kontroly je jediná udalosť, ktorá agenta privolá späť na opravu programu.

Nové programy pre Seaquest napísané s týmto vedomím neodhalili 6 % zlyhaní, kým pri nových programoch so štandardným zadaním to bolo 69 %. V AppWorlde klesol bodový odhad z 95 % na nulu. Intervaly spoľahlivosti zostali široké, pretože počet programov a zásahov bol obmedzený.

Modely s otvorenými váhami nereagovali rovnako dobre. Tri testované modely aj po upravenom zadaní neodhalili 84–100 % zlyhaní. Autori netvrdia, že jedna veta predstavuje všeobecné riešenie. Pomohla najsilnejšiemu testovanému agentovi a ukázala, že pôvodný opis úlohy ponechal dôležitú požiadavku nevyslovenú.

Rozdiel sa prejavil aj pri prehrávaní nasadení. Počas desiatich simulovaných dní obnovil spúšťač, ktorý včas privolal agenta, veľkú časť stratenej hodnoty úlohy. Nahradenie opravujúceho agenta dokonalým opravárom pri zachovaní slabých kontrol takmer nepomohlo. Ani výborný mechanik nič nezmení, ak sa nerozsvieti kontrolka.

## Čo benchmark nezodpovedal

Štúdia pokrýva päť umelých oblastí a kontrolované zmeny prostredia. Agenti písali programy v konkrétnych formátoch a výskumníci vedeli, ktoré vzťahy sa nachádzajú v záznamoch. Skutočné nasadenia obsahujú prekrývajúce sa poruchy, neúplné záznamy aj zmeny, ktoré nikto nepredvídal.

Štúdia zároveň definuje zlyhanie ako zachovanie menej než polovice pôvodného skóre. Autori uvádzajú, že prahové hodnoty 0,3 a 0,7 výsledok výrazne nezmenili, každá hranica však premieňa plynulé zhoršovanie na rozhodnutie. Monitory riešia aj praktický kompromis: detektor, ktorý zachytí každú zmenu, môže vyvolávať drahé volania aj pri neškodných posunoch.

Výsledok nehovorí, že agenti nedokážu sledovať vlastné fungovanie. Ukazuje, že vysoké skóre a úspešná oprava ešte nedokazujú, že to budú robiť. Systém sa môže naučiť konať, zachovať si v kontrolách nesprávne predpoklady a mlčať, keď tieto predpoklady prestanú platiť.

Na konzole služby sa pracovná záťaž znovu zmenila. Externý monitor tentoraz porovnal aktuálny vzťah medzi dopytom a kapacitou s bežnými záznamami. Otvoril jednu reláciu na opravu. Agent preskúmal tie isté údaje, ktoré mal k dispozícii celé ráno, zmenil riadiaci program a obnovil skóre. Varovanie prišlo zvonka.

## Použité zdroje

- Cao, T., Deng, Y., & Kersting, K. (2026). *Blind to What They Can Fix: A Detection Gap in Self-Improving Agents*. https://arxiv.org/abs/2611.29807
- Cao, T., Deng, Y., Shindo, H., et al. (2026). *Kintsugi: Learning Policies by Repairing Executable Knowledge Bases*. https://arxiv.org/abs/2605.09487
- Zhang, J., Hu, S., Lu, C., Lange, R., & Clune, J. (2026). *Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents*. https://arxiv.org/abs/2505.22954

