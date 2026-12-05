+++
title = "Skryté náklady programátorského prostredia AI"
description = "Kontrolovaná štúdia spustila rovnaké modely v troch programátorských prostrediach. Úspešnosť často zostala rovnaká, kým náklady sa zdvojnásobili, strojnásobili alebo vzrástli ešte viac."
tags = ["agents", "research", "tools"]
date = 2026-12-05T03:59:39+01:00
draft = false
slug = "skryte-naklady-programatorskeho-prostredia-ai"
+++

Vedúci vývoja sledoval, ako dva terminálové systémy riešia rovnaký issue. Oba skončili s úspešnými testami. Jeden sa k odpovedi dostal cez štyri jednoduché nástroje; druhý niesol v každom kroku dlhší prompt, viac definícií nástrojov a priebežný záznam. Pull requesty vyzerali podobne. Účty nie.

*Scény na začiatku a konci tohto článku sú ilustrácie; ľudia v nich sú vymyslení.*

Nový preprint výskumníkov z UC Berkeley a Databricks nazýva tento rozdiel daňou za prostredie. Melissa Pan a spoluautori spustili osem jazykových modelov v Claude Code, Codexe a Pi na štyroch programátorských benchmarkoch. Zistili, že obal okolo modelu často zmenil náklady oveľa viac než pravdepodobnosť úspechu.

## Model je iba časťou systému

Programátorský systém tvorí model a všetko okolo neho. Prostredie píše systémové inštrukcie, sprístupňuje nástroje, zaznamenáva výsledky, spravuje kontext a rozhoduje, kedy skončiť. Môže pridať plánovanie, prácu s obrazom, skrátenú históriu alebo podriadené systémy. Tieto funkcie môžu zmeniť, čo model vidí pri každom volaní a koľko volaní vykoná.

Rebríčky často zobrazujú model a prostredie v jednom riadku. Terminal-Bench napríklad hodnotí systémy v terminálových prostrediach a zaznamenáva mieru vyriešenia, tokeny a náklady. Takéto usporiadanie meria produkt tak, ako ho ľudia používajú, ale neukazuje, či výsledok pochádza z modelu, prostredia alebo ich interakcie.

HarnessTax tieto časti oddeľuje. Výskumníci vložili rovnaký model do každého z troch produkčných prostredí a spustili ho na SWE-bench Lite, Terminal-Bench 2.0, Terminal-Bench 4.0 a Terminal-Bench Science 0.1. Úplná matica zahŕňala osem modelov, hoci dostupnosť a kompatibilita znamenali, že nie každý model bežal v každej podmienke.

Prostredia sa výrazne líšia. Pi začína so štyrmi nástrojmi: čítanie, zápis, úprava a bash. Jeho dokumentácia opisuje malé jadro, ktoré si používatelia môžu rozšíriť. Claude Code a Codex poskytujú širšie sady inštrukcií a systémových funkcií. Štúdia považuje tieto rozdiely za experimentálne premenné, nie za nepodstatné pozadie.

## Podobné odpovede, odlišné účty

V 72 párových porovnaniach zostalo 36 rozdielov v úspešnosti v rozmedzí piatich percentuálnych bodov. Medián pomeru nákladov bol 1,33 a najvyšší 5,1. Štatistická neistota je dôležitá, pretože každý benchmark obsahuje konečný počet úloh, ale rozdiely v nákladoch sa objavili aj tam, kde autori nezistili rozdiel v úspešnosti.

Jeden príklad prevádza výsledok na bežný rozpočet. Claude Fable 5 pri Terminal-Bench 4.0 v Claude Code stál 2,1-násobok rovnakého modelu v Pi. Claude Code použil 1,3-násobok krokov. Zmeraný rozdiel v úspešnosti nebol štatisticky zistiteľný.

Pi sa dostal na Paretovu hranicu nákladov a úspešnosti v každom benchmarku štúdie. Systém leží na tejto hranici, keď žiadna iná testovaná možnosť nie je zároveň lacnejšia aj úspešnejšia. Výsledok neznamená, že štyri nástroje vždy stačia. Znamená, že bohatšie prostredia si pri týchto úlohách stabilne neobhájili dodatočné náklady.

Veľká časť účtu pochádzala z materiálu posielaného znova pri každom volaní modelu. Systémové prompty, definície nástrojov a nahromadený kontext spotrebúvajú tokeny. Definície nástrojov, ktoré model nikdy nepoužil, stále cestovali s požiadavkou. Ako relácia rástla, fixné inštrukcie sa pripájali k dlhšej histórii.

Tento mechanizmus vysvetľuje, prečo môže malý rozdiel v počte krokov vytvoriť väčší rozdiel v dolároch. Neskorší krok stojí viac než skorý, pretože požiadavka obsahuje viac kontextu. Prostredie, ktoré pridáva text a podporuje ďalšie kolo, platí za obe voľby opakovane.

## Prepojenie výrobcu nebolo nevyhnutné

Výskumníci testovali aj to, či model potrebuje prostredie od rovnakej firmy. Často nepotreboval. Modely opakovane dosahovali podobnú úspešnosť v prostredí iného dodávateľa pri nižších nákladoch.

Tento výsledok narúša bežnú nákupnú skratku. Tímy môžu porovnávať Claude Code, Codex alebo iný systém ako celé značky a výsledok potom pripísať základnému modelu. HarnessTax ukazuje, že porovnanie spája najmenej dve rozhodnutia: ktorý model vytvorí ďalší krok a ktorý systém mu pripraví problém.

Niektoré vplyvy prostredia boli skutočné. Článok opisuje prípady, keď systémové spracovanie veľkých obrazov zmenilo, či sa úloha dala dokončiť. Chýbajúcu schopnosť nemožno nahradiť úsporou tokenov promptu. Tvrdenie štúdie je užšie: mnoho všeobecných doplnkov vytvorilo merateľné náklady bez spoľahlivého prínosu v testovanom benchmarku.

Hranicu tvrdenia určujú aj benchmarky. SWE-bench Lite žiada opravy softvérových issues. Rodiny Terminal-Bench vkladajú systémy do kontajnerov s overovačmi. Tieto prostredia dokážu čisto zmerať dokončenie a náklady, ale nezachytia každý dôvod, pre ktorý môže firma platiť za prostredie, napríklad auditné záznamy, riadenie prístupu, používateľské rozhranie alebo integráciu s existujúcim vývojom.

## Podriadené systémy znásobili náklady

Najvýraznejší zásah sa týkal delegovania. Výskumníci zapli v Codexe podriadené systémy pridaním inštrukcií, ktoré nabádali hlavný systém spúšťať nezávislých pracovníkov. Na Terminal-Bench 2.0 pri vysokej úrovni uvažovania variant spustil približne tri podriadené systémy na jeden beh a stál trojnásobok bežného Codexu. Jeho úspešnosť bola 60,0 percenta oproti 63,3 percenta pri nezmenenom systéme. Rozdiel nebol štatisticky zistiteľný.

Pri maximálnej úrovni na Terminal-Bench Science sa vzorec vyhrotil. Systém spustil priemerne 60,8 podriadeného systému a stál 14,2-násobok. Úspešnosť vzrástla z 26,7 na 31,1 percenta, ale rovnaký počet úloh sa zlepšil aj zhoršil, takže nevznikol štatisticky zistiteľný prínos. Po zaradení behov, ktoré získali materiály benchmarku, medzi zlyhania klesol výsledok variantu na 24,4 percenta.

Podriadené systémy môžu stále pomôcť, keď sa práca delí na nezávislé otázky. Vlastné odporúčania OpenAI ich navrhujú na samostatné kontroly alebo vyšetrovania a krátke, závislé kroky ponechávajú hlavnému systému. Experiment testoval široké inštrukcie na delegovanie pri benchmarkových úlohách, nie každé starostlivo navrhnuté rozdelenie práce.

Toto rozlíšenie je dôležité v praxi. Článok nežiada odstrániť delegovanie. Dodáva základnú mierku: zapnutie funkcie môže znásobiť spotrebu, preto by funkcia mala mať vlastnú metriku výsledku. Tím môže zisťovať, či podriadené systémy zvýšili mieru vyriešenia, skrátili čas, zlepšili kontrolu alebo iba vytvorili viac aktivity.

## Prostredie sa stáva rozpočtovým rozhodnutím

Štúdia mení niekoľko návrhových rozhodnutí na veličiny, ktoré sa dajú kontrolovať. Definície nástrojov stoja tokeny. Pravidlá kontextu stoja tokeny. Ďalšie kroky znásobujú oboje. Funkcia, ktorá pomáha pri jednom type úloh, môže byť zbytočnou záťažou pri inom.

Autori menili päť súčastí prostredia jednotlivo, čo ukazuje cestu za porovnania produktov. Interný platformový tím môže ponechať rovnaký model aj sadu úloh, odstrániť jednu súčasť a zaznamenať úspešnosť, tokeny, kroky a doláre. Takýto test by sa týkal kódu a kontrol firmy namiesto prevzatia verejného rebríčka.

HarnessTax zostáva preprintom a jeho modely aj produkty sa budú meniť. Benchmarky uprednostňujú terminálovú prácu s vykonateľným overením. Štatistické testy môžu ukázať, že rozdiel nebol zistený; nemôžu dokázať totožnosť dvoch systémov. Náklady však možno pozorovať pri každom behu.

Na konci týždňa vedúci vývoja pridal ku každej konfigurácii dve čísla: prijaté úlohy a celkové náklady. Bohatšie prostredie si ponechalo niekoľko funkcií potrebných pre riadenie. Nepoužívané nástroje zo systémového promptu zmizli. Delegovanie sa stalo výslovným nastavením pre prácu, ktorú bolo možné rozdeliť, namiesto predvoleného režimu, ktorý zapĺňal terminál aktivitou.

## Zdroje

- Laude Institute. (2026). *Terminal-Bench Experiments*. https://github.com/laude-institute/terminal-bench-leaderboard
- OpenAI. (2026). *Multi-agent*. https://developers.openai.com/api/docs/guides/agents-api/multi-agent
- Pan, M. Z., Yang, S., Arabzadeh, N., Chiang, W.-L., Stoica, I., & Zaharia, M. (2026). *HarnessTax: How Much Does the Harness Matter for Coding Agents?* https://arxiv.org/abs/2612.05657
- Zechner, M. (2026). *Pi Coding Agent*. https://github.com/badlogic/pi-mono/tree/main/packages/coding-agent
