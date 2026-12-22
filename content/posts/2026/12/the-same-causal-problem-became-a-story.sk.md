+++
title = "Ten istý kauzálny problém sa zmenil na príbeh a modely zlyhali"
slug = "ten-isty-kauzalny-problem-sa-zmenil-na-pribeh"
description = "Tri modely vyriešili explicitné kontrafaktuálne pravidlá s presnosťou 97,38 %, no pri rovnakých mechanizmoch a dôkazoch v príbehoch klesli na 32,46 %. Rozdiel pretrval aj po kontrole dĺžky a ľudskej revízii."
tags = ["research", "models"]
date = 2026-12-07T04:07:33+01:00
draft = false
+++

Recenzent v Kantone prechádza príbeh o simulátore prílivu. Výstavnou halou sa ozvala zrážka, loď sa hojdá pri kotvisku a štyri pásy zo zapisovača ukazujú červenú, zelenú, zelenú, zelenú. Na okraji má recenzent na výber tri označenia: áno, nie alebo neznáme.

*Úvodná a záverečná scéna tohto článku sú ilustračné; osoby v nich sú vymyslené.*

Pravidlá, ktoré spájajú káble, senzory a kalibračné svetlá simulátora, sa všetky nachádzajú v zázname o incidente. Nič nechýba. Recenzent však musí tieto pravidlá zrekonštruovať z udalostí príbehu, oddeliť pozorované podmienky od hypotetickej zmeny a rozhodnúť, či každý stav zlučiteľný s dôkazmi vedie k rovnakému výsledku.

Práve to testuje CausalNarrative, preprint Bowena Denga, Jingyuho Yanga a Daifenga Liho z Univerzity Sunjatsen. Tri jazykové modely dosiahli pri kauzálnych problémoch zapísaných ako explicitné pravidlá priemernú presnosť 97,38 %. Keď boli tie isté problémy vyjadrené prirodzenými príbehmi, presnosť klesla na 32,46 %, teda blízko k 33,33 % očakávaným pri náhodnom hádaní.

## Odpoveď vychádza z každého zlučiteľného sveta

Kontrafaktuálne uvažovanie sa pýta, čo by sa stalo pri zásahu, ktorý v skutočnosti nenastal. Tento problém sa líši od predpovede najpravdepodobnejšieho výsledku. Záver je jednoznačný iba vtedy, keď dôkazy a kauzálny mechanizmus vylúčia každú alternatívu, ktorá by priniesla inú odpoveď.

Výskumníci vytvorili porovnávací test (benchmark) z konečných štrukturálnych kauzálnych modelov. Každý model obsahoval desať skrytých binárnych podmienok, prevádzkový režim, medzistavy a cieľový výsledok. Spájali ich logické pravidlá používajúce AND, OR, XOR a NOT. Keďže desať binárnych podmienok vytvára iba 1 024 možných skrytých stavov, autori mohli prejsť každý stav namiesto toho, aby odpoveď nechali vytvoriť inému modelu.

Systém pri každom probléme najprv nájde všetky skryté stavy, ktoré zodpovedajú pozorovanému prevádzkovému režimu, výsledku a diagnostickým záznamom. Potom zmení iba prevádzkový režim a prepočíta, čo z toho vyplýva. Správna odpoveď je áno, ak každý zlučiteľný stav vytvorí cieľový výsledok, nie, ak ho nevytvorí žiadny, a neznáme, ak množina obsahuje oba prípady.

Neznáme má preto presný význam. Neznamená, že odpovedajúci model pociťuje neistotu. Znamená, že dôkazy ponechávajú najmenej dva zlučiteľné svety s odlišnými kontrafaktuálnymi výsledkami. Pri niektorých úlohách benchmarku podporuje menšinový výsledok najviac 6,25 % zlučiteľných stavov. Model, ktorý vyberie pravdepodobnú väčšinu namiesto hľadania zriedkavého protipríkladu, dá jednoznačnú odpoveď tam, kde ju logika nedovoľuje.

Staršie benchmarky zaviedli formálne testy kauzálneho uvažovania. CLadder vytváral otázky na úrovni asociácie, zásahu a kontrafaktuálneho uvažovania a označenia získaval pomocou uvažovacieho nástroja. CounterBench sa sústredil na kontrafaktuálne otázky a uviedol, že metóda riadeného vyhľadávania dokázala pri viacerých modeloch prekonať bežné promptovanie. CausalNarrative otázku ďalej zužuje: čo sa stane, keď formálna štruktúra zostane rovnaká, ale čitateľ ju musí vyčítať z príbehu?

## Z tisíc problémov vznikli štyritisíc textov

Autori vytvorili 1 000 zdrojových problémov s takmer vyváženým zastúpením označení áno, nie a neznáme. Jadro tvoria trojice, ktoré majú rovnaký kauzálny mechanizmus a pozorovaný výsledok, ale diagnostické dôkazy sa v nich líšia natoľko, aby vytvorili každú z troch odpovedí. Ďalšie varianty odstránia potrebný záznam, záznam duplikujú alebo odstránia faktický výsledok. Tieto zmeny testujú, či si model všimne nedostatočné dôkazy a či ignoruje nadbytočné informácie.

Z každého zdrojového problému vznikol jeden text s explicitnými pravidlami a tri príbehy, spolu 4 000 hlavných hodnotiacich textov. Kimi, DeepSeek a GLM vytvorili po jednom približne 900-slovnom príbehu z rovnakého mechanizmu, pozorovaní a diagnostických záznamov. Otázka a referenčná odpoveď zostali pripojené k formálnemu zdrojovému problému.

Pri vytváraní prirodzeného jazyka vzniká riziko, že príbeh nechtiac zmení dôkazy. Dvaja anotátori preto skontrolovali 600 príbehov a tretí riešil nezhody. Usúdili, že 553, teda 92,17 %, zachovalo odpoveď zo zdroja. Zhoda medzi prvými dvoma recenzentmi bola 93,17 %, hoci ich Cohenovo kappa 0,570 ukázalo, že klasifikácia zostávajúcich prípadov nebola jednoduchá.

Práca netvrdí, že každý vytvorený príbeh bol rovnocenný svojmu textu s pravidlami. Tridsaťpäť skontrolovaných príbehov bolo neplatných a 12 neistých. Namiesto toho uvádza výsledky pre celú množinu aj pre podmnožinu potvrdenú ľudskými recenzentmi. Pri týchto 553 platných príbehoch bola priemerná presnosť stále iba 33,56 %.

## Prepad nevysvetľovala dĺžka

Ako hodnotiace modely poslúžili Kimi K3, DeepSeek V4.1 Flash a GLM-5.3. Každá kombinácia hodnotiaceho modelu a tvorcu príbehu sa spustila trikrát s vysokou mierou úsilia pri uvažovaní. Hlavný experiment vytvoril 36 000 hodnotení. Kontrolný experiment pridal ďalších 9 000.

Explicitné pravidlá mali v priemere približne 674 slov, kým príbehy asi 1 095. Model by mohol jednoducho strácať dôležité fakty v dlhšom vstupe. Túto obavu podporuje staršia práca. *Lost in the Middle* zistila, že modely často využívajú informácie menej efektívne, keď sa nachádzajú medzi začiatkom a koncom dlhého kontextu. LongPiBench neskôr oddelil absolútnu pozíciu od vzdialenosti medzi viacerými relevantnými faktmi a zistil, že rozostupy zostávajú problémom aj vtedy, keď si modely lepšie poradia s absolútnou pozíciou.

CausalNarrative riešil dĺžku priamo. Autori deterministicky rozšírili každý text s pravidlami v priemere na približne 1 089 slov, teda takmer na dĺžku príbehov, bez toho, aby skryli jeho štruktúru. Presnosť pri týchto rozšírených pravidlách zostala 97,01 %. Rozdiel medzi dlhými pravidlami a príbehmi bol 64,56 percentuálneho bodu.

Výsledok izoluje vplyv reprezentácie lepšie než porovnanie nesúvisiacich súborov údajov. Mechanizmus, dôkazy, otázka a správne označenie zostávajú rovnaké. Príbeh pridáva pred začiatok kauzálnej inferencie samostatnú úlohu: nájsť premisy, spojiť tvrdenia naprieč vetami a odlíšiť fakt pozorovaný pred zásahom od podmienky, ktorá po ňom zostáva nemenná.

## Benchmark nevie určiť, kde každý model zlyhal

Autori navrhujú niekoľko možných ciest k chybe. Model môže prehliadnuť jeden diagnostický záznam, čím rozšíri množinu zlučiteľných stavov a môže zmeniť jednoznačnú odpoveď na neznáme. Môže považovať pravdepodobnú skrytú podmienku za pozorovaný fakt, vylúčiť zriedkavý protipríklad a bez odôvodnenia odpovedať áno alebo nie. Rovnako môže faktický výsledok preniesť cez hypotetickú zmenu režimu namiesto toho, aby prepočítal následné stavy.

Súhrnné skóre tieto chyby navzájom nerozlišuje. To si vyžaduje analýzu predpovedí v rámci trojíc aj naprieč variantmi dôkazov. Práca používa aj jedinú kostru závislostí, booleovské mechanizmy a príbehy o prevádzke zariadení. Hodnotí tri rodiny modelov, ktorých názvy a verzie pochádzajú z konca roka 2026, ale netestuje každý špičkový systém ani iný jazyk.

Ďalšiu hranicu predstavuje ľudská revízia. Pokryla vzorku 600 z 3 000 príbehov a pri viac než deviatich z desiatich potvrdila zachovanie odpovede. Neplatné príbehy stále existujú a stredná hodnota kappa naznačuje, že rozhodnúť, či próza zachováva formálnu odpoveď, si môže samo osebe vyžadovať úsudok. Takmer náhodný výsledok na potvrdenej podmnožine znamená, že chybné príbehy nedokážu vysvetliť celý rozdiel, no z benchmarku nerobí prirodzený ľudský rozhovor.

Širšie upozornenie sa týka významu skóre benchmarku. Model dokáže vykonať kontrafaktuálnu operáciu, keď dostane premisy ako zoznam, a zlyhá, keď sú tieto premisy rozložené v udalostiach. Vysoká presnosť pri explicitných mechanizmoch meria druhú polovicu úlohy. Mnohé reálne použitia sa začínajú tou prvou: premenou správ, svedectiev, záznamov alebo prípadových histórií na štruktúru, nad ktorou prebieha uvažovanie.

Recenzent označí príbeh za platný a presunie sa na ďalší riadok. V susednom súbore ten istý mechanizmus tvorí krátky zoznam pravidiel, ktorý tri modely vyriešia takmer zakaždým. Na tejto strane však stále prechádza výstavnou halou, rozptýlený medzi zrážkou, loďou a štyrmi farebnými pásmi.

## Použité zdroje

- Chen, Y., Singh, V. K., Ma, J., et al. (2026). *CounterBench: Evaluating and Improving Counterfactual Reasoning in Large Language Models*. https://arxiv.org/abs/2502.11008
- Deng, B., Yang, J., & Li, D. (2026). *CausalNarrative: Benchmarking Counterfactual Reasoning in Large Language Models with Corresponding Rules and Narratives*. https://arxiv.org/abs/2612.07472
- Jin, Z., Chen, Y., Leeb, F., et al. (2023). *CLadder: Assessing Causal Reasoning in Language Models*. https://arxiv.org/abs/2312.04350
- Liu, N. F., Lin, K., Hewitt, J., et al. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. https://doi.org/10.1162/tacl_a_00638
- Tian, R., Li, Y., Fu, Y., et al. (2025). *Distance between Relevant Information Pieces Causes Bias in Long-Context LLMs*. https://aclanthology.org/2025.findings-acl.28/

