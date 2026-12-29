+++
title = "Denný prehľad AI – 29. decembra 2026"
description = "Zisky čínskej elektroniky sa zdvojnásobili, kým automobilkám klesli. Izraelská banka plánuje dobrovoľné odchody a vývojár zmeral výkon 12 GB grafickej karty."
tags = ["business", "models", "projects", "research"]
date = 2026-12-29T03:59:53+01:00
draft = false
slug = "denny-prehlad-ai-29-decembra-2026"
+++

Veľká časť rastu priemyselných ziskov v Číne pochádzala z jediného odvetvia. Plán izraelskej banky ukazuje, prečo treba odlišovať potvrdený odchod od odhadu budúceho zániku pracovného miesta.

## Hlavné správy

**Elektronika priniesla desať bodov zo 14,8 % rastu priemyselných ziskov v Číne.**

Čínsky štatistický úrad uvádza, že za január až november vzrástli zisky väčších priemyselných firiem o 14,8 %. Zisky v elektronike sa zdvojnásobili a k rastu prispeli desiatimi percentuálnymi bodmi. Úrad to sčasti vysvetľuje dopytom po výpočtových čipoch, zariadeniach, priemyselnej automatizácii a materiáloch. Zisky vo výrobe optických vlákien vzrástli o 660 %.

Odvetvová tabuľka ukazuje, prečo celoštátny priemer málo vypovedá o jednotlivých továrňach. Automobilkám zisky klesli o 28,5 % a výrobcom nekovových minerálnych výrobkov o 44,5 %. Iba za november dosiahol celkový rast 4,9 %. Časť rozdielu pripisuje úrad dopytu po AI. Štatistika meria zisky bez samostatného vyčíslenia príspevku AI.  
Zdroje: https://www.stats.gov.cn/sj/sjjd/202612/t20261227_1966159.html, https://www.stats.gov.cn/sj/zxfb/202612/t20261227_1966160.html

**Bank Hapoalim očakáva ďalších 600 dobrovoľných odchodov.**

Izraelská Bank Hapoalim ukončila skorší program dobrovoľných odchodov pre 850 zamestnancov. V rokoch 2027 a 2028 očakáva ďalších 600 odchodov v súvislosti so zmenami bankových procesov, ktoré pripravuje s využitím AI. Oba programy sa podľa denníka Globes spolu týkajú približne 17 % zamestnancov.

Oveľa vyššie číslo v tej istej správe je prognóza. Eyal Solomon z personálnej spoločnosti Ethosia očakáva zánik 10 000 až 15 000 tradičných finančných pozícií za tri až päť rokov v odvetví s približne 108 000 pracovníkmi. Predpokladá, že mnohé miesta zostanú po odchode zamestnanca neobsadené a ubudne nábor juniorov. Správa neuvádza, ako agentúra odhad vypočítala.  
Zdroj: https://en.globes.co.il/en/article-up-to-15000-bank-and-insurance-employees-seen-losing-jobs-soon-1001569225

**Malý model Ant Group na rozpoznávanie textu číta tabuľky aj vzorce.**

DT-OCR-1.0 číta tlačený text, rekonštruuje tabuľky a prevádza vzorce do LaTeXu. Tím inclusionAI zo skupiny Ant Group doladil model s 0,8 miliardy parametrov na základe Qwen3.5 a vydal váhy pod licenciou Apache 2.0. Na celú stranu potrebuje samostatný model, ktorý rozpozná oblasti a ich poradie.

Tím vo vlastnom porovnaní na 1 651 stranách OmniDocBench uvádza prvé miesto s 97,83 bodu. Na Real5 skončil druhý z 18 modelov s 94,07 bodu. Jedna karta A800 spracovala 4,09 strany za sekundu pri 160 súbežných požiadavkách. Medzi opísané nedostatky patria vynechané znaky, rozdelené číslice a nesprávne poradie čítania. Avizovaná technická správa ešte nevyšla.  
Zdroj: https://huggingface.co/inclusionAI/DT-OCR-1.0

**RTX 3060 s 12 GB v zmiešanom teste vývojára generovala 161 tokenov za sekundu.**

Odvodená verzia Straty pre Windows mení spôsob, akým riedky model Qwen4 ukladá a načítava časti váh z pamäte a disku. Na jednej RTX 3060 nameral vývojár pri rôznych úlohách spolu 160,8 tokenu za sekundu oproti 102,3 pri staršej pôvodnej konfigurácii. Vydanie obsahuje malý model, ktorý navrhuje tokeny na overenie väčším modelom.

Mimoriadne rýchle bolo kopírovanie textu. Po vylúčení týchto úloh klesla celková rýchlosť na 134,6 tokenu za sekundu. Skoršia verzia úpravy dosiahla oproti novšiemu zostaveniu Straty 158,0 oproti 117,3. Ide o rôzne porovnania od toho istého vývojára. Projekt zverejnil záznamy, takže čitatelia si môžu vybrať úlohu bližšiu vlastnej práci.  
Zdroj: https://github.com/KyokoTanaami/strata-relic

**V štyroch doma hostovaných aplikáciách môžu agenti predložiť zmeny na kontrolu bez práva nasadiť ich.**

Jacob O’Bryant prevádzkuje na jednom stroji štyri vlastné aplikácie vrátane Yakread a publikačného systému svojho webu. Programátorskí agenti používajú druhý účet Forgejo, ktorý môže pôvodné repozitáre iba čítať. Môžu vytvoriť fork, zapísať zmeny a otvoriť pull request. Nasadenie spustí až O’Bryantovo mergovanie do hlavnej vetvy.

Aplikácie zdieľajú súkromnú sieť a zálohované úložisko. O’Bryant chcel získať skúsenosti s Kubernetes a uznáva, že na osobné projekty je zostava zložitá. Dôležitý je rozdiel medzi navrhnutím zmeny a oprávnením vydať ju. Autor neuvádza počet zlyhaní ani čas kontroly a jeho opis nedokazuje použiteľnosť postupu pre celý tím.  
Zdroj: https://obryant.dev/p/little-software-factory/

## Nové modely a vydania

**Duo znižuje počet krokov vzorkovania na štyri.**

Duo 1.2 vytvára video a zvuk počas príjmu živého vstupu. Nové váhy od Ant Group používajú štyri kroky vzorkovania namiesto predvolených 50 a potrebujú základný balík. Dostupná je aj verzia FP8 pod komunitnou licenciou MiniMax H3. Tím neuvádza porovnanie rýchlosti ani kvality.  
Zdroj: https://huggingface.co/inclusionAI/Duo-1.2-distill

## Výskum

**To, čo model napíše, sa môže líšiť od predpovede podľa jeho vnútorných signálov.**

Detektor porovnávajúci vnútorné preferencie s písomným zdôvodnením dosiahol na troch modeloch skóre F1 0,836 oproti 0,780 pri hodnotení samotného zdôvodnenia. Tréning znížil podiel nepriznaného využitia podstrčených nápovied pri Qwen3-14B z 24,8 % na 13,4 %. Išlo o otázky s výberom odpovede a výslovnými nápoveďami.

Po prečítaní 40 náboženských textov dva modely pri priamej otázke potvrdili tvrdenia v 78 % a 89 % prípadov. Pri otázke na vlastný úsudok to bolo len 19 % a 0 %. Štúdia sa týka jednej komunity a režimu bez rozšíreného uvažovania.

Pri desatine otázok s najvyšším skóre sondy sa odpoveď menila 3,5-násobne častejšie než priemerne. Opakovanie vybraných otázok MMLU s deterministickými jadrami znížilo pravdepodobnosť zmeny na polovicu pri zvýšení latencie o 17 %. Test sa týkal štyroch modelov a diskrétnych odpovedí.  
Zdroje: https://arxiv.org/abs/2612.42162, https://arxiv.org/abs/2612.42439, https://arxiv.org/abs/2612.41823

**Výskumníci hľadajú zmeny správania v adaptéroch a neurónoch.**

Model Claude pri spoločnom posudzovaní súhrnov adaptérov určil všetkých 45 vložených prejavov správania a neoznačil žiadny z 37 neškodných adaptérov. Pri samostatnom posudzovaní rozpoznal 37 a nesprávne označil štyri. Zoznam správaní z testu už poznal a iné metódy rozpoznali len približne dve tretiny.

V deviatich modeloch s otvorenými váhami zmena aktivity 100 neurónov čiastočne zopakovala účinky škodlivého doladenia na nesúvisiacich úlohách. Obrátenie zmeny účinok oslabilo. Výrazná časť nežiaduceho správania pretrvala a analýza využila už doladené modely aj modelového hodnotiteľa.  
Zdroje: https://arxiv.org/abs/2612.41691, https://arxiv.org/abs/2612.41736

**Jazykový model zostavil rovnicu rizika po mozgovej príhode z definícií premenných.**

GPT-6 Astra dostal opis populácie, definície výsledkov a 25 premenných a zostavil model rizika po mozgovej príhode. Pri 7 578 pacientoch zoradil šesťmesačné výsledky takmer rovnako dobre ako regresia odhadnutá na 11 707 skorších pacientoch (0,788 oproti 0,794). Rozpoznal verejnú štúdiu z 90. rokov a použil publikované miery výskytu. Jedno ochorenie nestačí na preukázanie klinickej využiteľnosti.  
Zdroj: https://arxiv.org/abs/2612.42073

**Pri spoločnom rozhodovaní modelov alebo konaní podľa rozhovoru sa môže neistota vytratiť.**

Pri 170 úryvkoch rozhovorov sa neistota jednotlivca premietla do rozhodnutia skupiny ľudí v 80,7 % prípadov, pri skupinách modelov v 17,5 %. Pri jednej otázke dosiahli ľudia presnosť 77,1 %, keď odpovedali iba v 49,1 % prípadov. Experiment zahŕňal jeden súbor textov a päť ľudských hodnotiteľov.

V 100 reláciách bez uzavretého rozhodnutia tri malé modely vykonali zmenu bez opýtania v 88, 52 a 11 prípadoch. Kontrola zaznamenaných rozhodnutí zablokovala aj oprávnené zmeny a v druhom teste stála 7,9 bodu.  
Zdroje: https://arxiv.org/abs/2612.41829, https://arxiv.org/abs/2612.42274

**Zmeny napísané agentmi komplikujú meranie ľudskej kontroly kódu.**

Agenti môžu otvárať pull requesty z ľudského účtu. Po vylúčení rozpoznateľných príspevkov agentov vo vyše 1 600 projektoch klesol zdanlivý nárast podielu mergovaní bez druhého človeka z 3,1 percentuálneho bodu na 1,8. Vopred registrovaný test na ďalších 1 106 projektoch pripísal chybe v počítaní 57 % zdanlivého nárastu. Rozpoznávanie stále závisí od verejných záznamov.

V štúdii s 24 vývojármi dve kolá kontroly plánu s odkazmi na pôvodné požiadavky zvýšili presnosť odpovedí z 51,4 % na 83,3 %. Desať nesprávne pochopených pravidiel bolo opísaných v plnom znení a istota pri pretrvávajúcich chybách vzrástla. Skupiny boli nevyrovnané, nábor aj analýza sa menili a neskoršie prepracovanie sa nemeralo.  
Zdroje: https://arxiv.org/abs/2612.41889, https://arxiv.org/abs/2612.41683

**Experimenty odlišujú uložené informácie od signálov, ktoré transformery využívajú.**

Premiešanie položiek pamäťovej tabuľky v dvoch modeloch Qwen a v Hy4-Flash prinieslo v dvoch testoch s výberom odpovede rôzne zmeny. Nahradenie tabuľky priemerom zmenilo pri pevne daných záznamoch uvažovania skóre MMLU-Pro o menej než bod. Obmedzený počet otázok zachytáva iba časť schopností systémov.

Teória aj zásahy do troch transformerov ukázali, že podiel pozornosti venovaný prvému tokenu predvídateľne klesá s dĺžkou textu. Tento signál môže kódovať polohu bez výslovnej reprezentácie pozície.  
Zdroje: https://arxiv.org/abs/2612.42002, https://arxiv.org/abs/2612.41896

**Dve štúdie tréningu ukazujú hranice prenosu naučených pravidiel.**

Malé modely triedili umelé predmety podľa materiálu, kým nedostali jednoduchšiu pomôcku. Pri druhej úlohe s rovnakým pravidlom prevládla v 23 z 24 behov, pri nesúvisiacej úlohe v 10 z 24. Priemerovanie cez identifikátory obnovilo spoločné pravidlo v 96,9 % rozporných prípadov. Výsledok závisel od nastavení tréningu a pomôcky s ôsmimi hodnotami.

Opakovanie správnych odpovedí vo vymyslených svetoch zlepšilo výsledky malých modelov Qwen a OLMo na preformulovaných tréningových otázkach o 88,5 a 79,5 bodu. Pri iných už vyriešených otázkach získali iba 3,6 a 3,4 bodu.  
Zdroje: https://arxiv.org/abs/2612.42114, https://arxiv.org/abs/2612.42271

**Programátorskí agenti sa líšia v rozsahu zmien aj v delegovaní.**

Zo 4 640 behov s otvoreným zadaním prinieslo 26 % aspoň dve zistiteľné zmeny rozhrania príkazového riadka. Pri 1 840 úzko vymedzených zadaniach to bolo 0,5 %. Merali sa len príkazy a voľby.

Pri 15 opravách priebežnej integrácie sa v každom z piatich úplne úspešných systémov našla úloha, pri ktorej iný spôsob delegovania znížil odhad času alebo nákladov na polovicu bez zvýšenia druhej veličiny. Test bol malý.  
Zdroje: https://arxiv.org/abs/2612.41689, https://arxiv.org/abs/2612.41716

**Trénovanie podľa hodnotiacich kritérií zlepšilo prvé pokusy v troch technických testoch.**

Podľa dodávateľa tréningových dát Surge AI zvýšilo 40 aktualizácií adaptéra GLM-5.3 pomocou posilňovaného učenia úspešnosť prvého pokusu na vlastnom teste sudo L7 zo 14,4 % na 30,3 %. Na Terminal-Bench 4 stúpla z 34,8 % na 59,1 % a na DeepSWE zo 66,9 % na 75,2 %.  
Zdroj: https://arxiv.org/abs/2612.42393

**Aj zo správnej štúdie môže pochádzať nesprávne číslo.**

Keď interval spoľahlivosti pochádzal zo správnej štúdie, ale patril k inému výsledku, úspešnosť na párovom teste úprav klesla pri DeepSeek Flash z 86,5 % na 39,0 % a pri V4 Pro zo 61,5 % na 1,0 %. Štúdia použila 100 abstraktov a čínske koncepty bez nezávislého ľudského overenia označení.  
Zdroj: https://arxiv.org/abs/2612.42199

**Otvorené modely zaostali pri simulovanom vedeckom objavovaní.**

V 348 simulovaných laboratóriách so zmenenými prírodnými zákonmi splnil GPT-6.3 Astra 80,2 % úloh a najlepší model s otvorenými váhami DeepSeek-V4.1-Flash-1214 dosiahol 14,7 %. Častou chybou bola nesprávna interpretácia obrazu. Pokusy prebiehali vo vykreslených prostrediach.  
Zdroj: https://arxiv.org/abs/2612.37602

**Recenzné skóre nezachytilo mnohé neskôr najcitovanejšie práce.**

Z 8 915 príspevkov na ICLR v rokoch 2020 až 2022 bolo 44,7 až 47,7 % neskôr najcitovanejšej desatiny mimo najlepšej pätiny podľa recenzentov. Citácie merajú neskoršiu pozornosť.  
Zdroj: https://arxiv.org/abs/2612.42500

**Goyo zachovalo rovnaký výstup pri rôznych veľkostiach dávky.**

Goyo určuje pevné poradie sčítania čísel s pohyblivou desatinnou čiarkou. Autori pri modeloch Qwen3 na Nvidia H200 uvádzajú bitovo zhodné tokeny pri všetkých testovaných veľkostiach dávky a najmenej 89 % priepustnosti vLLM.  
Zdroj: https://arxiv.org/abs/2612.41668

**Basil 1B sa v štyroch testoch vyrovnal väčším difúznym modelom.**

Basil 1B sa po približne 1 500 hodinách na GPU H200 vyrovnal väčším difúznym modelom v štyroch testoch uvažovania. Autori odhadujú, že porovnávané modely pri trénovaní využili 55- až 185-násobok výpočtového výkonu.  
Zdroj: https://arxiv.org/abs/2612.37545

## Ekonomika a práca

**Vedci využívali AI najmä na úlohy, ktoré modely už zvládajú dobre.**

Decembrový pracovný dokument NBER analyzoval 207 000 výskumných relácií s Claude a prieskum medzi 528 vedcami. Na pätinu úloh, ktoré AI zvládala najlepšie, pripadalo dvoj- až štvornásobne viac využitia, než by zodpovedalo času vedcov. Približne 40 % oslovených aktívnych používateľov očakávalo samostatné projekty do roku 2030. Ide o očakávania respondentov. Dáta sú od jediného dodávateľa, ktorý zamestnáva viacerých autorov.  
Zdroj: https://www.nber.org/papers/w36184

**Ponuka študijných programov v Číne sa mení podľa národných priorít.**

Podľa CNN v Číne za päť rokov zrušili viac než 12 000 študijných programov a pribúdali odbory AI, robotiky a kvantových technológií. Veľa zrušených programov patrilo k umeniu a humanitným odborom. Prispôsobovanie ponuky národným prioritám a zamestnávateľom bolo širšou politikou, preto všetky zmeny nemožno pripísať AI.  
Zdroj: https://www.cnn.com/2026/12/26/china/ai-killing-arts-degrees-china-intl-hnk

**Dovoz kapitálových statkov do USA za rok stúpol približne o 77 %.**

Predbežná správa USA uvádza novembrový dovoz kapitálových statkov za 181,5 miliardy dolárov oproti 102,6 miliardy pred rokom. Deficit obchodu s tovarom dosiahol 162,7 miliardy oproti 86,8 miliardy. Reuters spája nárast s infraštruktúrou pre AI. Úradné údaje nezohľadňujú zmeny cien a príčinu neuvádzajú. Dostupný bol len úvod správy Reuters.  
Zdroje: https://www.census.gov/econ/indicators/advance_report.pdf, https://asia.nikkei.com/economy/us-goods-trade-deficit-hits-record-on-ai-led-imports-surge

**Dve štúdie skúmajú miestne a ekonomické hranice investícií do dátových centier.**

Choi a Hong porovnali americké okresy s návrhmi na výstavbu dátových centier a bez nich. Členovia rád v dotknutých okresoch kandidovali znova s pravdepodobnosťou nižšou o 24 až 38 percentuálnych bodov alebo strácali hlasy v primárkach. Rady pred voľbami zavádzali moratóriá jedenásťkrát častejšie. Ide o predbežný pracovný dokument a k dispozícii boli len zistenia z abstraktu.

Samostatný ekonomický model odhaduje, že súťaž medzi investormi vedie k takmer trojnásobku efektívnej kapacity pre AI. Odhad straty 61 centov na každý nadbytočný dolár závisí aj od predpokladu oveľa rýchlejšieho opotrebovania než pri optických sieťach. Ide o výstupy modelu.  
Zdroje: https://www.nber.org/papers/w36180, https://www.nber.org/papers/w36195

**EleutherAI po obmedzeniach pomoci pri výskume plánuje vyskúšať Gemini.**

Stella Bidermanová z EleutherAI pre The Information uviedla, že jej skupina budúci mesiac vyskúša Gemini, pretože obmedzenia Claude by mohli znehodnotiť jej výskum. Dostupný úvod predplatiteľského článku neuvádza počet dotknutých používateľov.  
Zdroj: https://www.theinformation.com/articles/anthropic-alienates-safety-researchers-latest-blocks

## AI a kybernetická bezpečnosť

**Anthropic opísal kontrolu zariadení, ktorú už vypol.**

Anthropic uvádza, že maže údaje o zariadeniach zozbierané pri vyšetrovaní ďalšieho predaja účtov, ktoré zasiahlo aj niektorých mobilných používateľov. Podľa Business Insider firma uznala, že kód mal širšie možnosti, než bolo potrebné.

Externý analytik napočítal v správe počítačovej aplikácie 136 polí vrátane hardvérových, sieťových a bezpečnostných nastavení. Počet nemá nezávislé potvrdenie. Analytik nenašiel dôkaz o zaznamenávaní stlačení klávesov.

Firma datuje test na 15. až 27. decembra a jeho dosah odhaduje na menej ako 10 % účtov Free, Pro, Max a Ultra používajúcich aplikáciu. Vylučuje Team, Enterprise, API a terminál. Podľa firmy sa nezbierali rozhovory ani písaný text.  
Zdroje: https://www.businessinsider.com/anthropic-collected-data-mobile-apps-controversial-claude-fraud-test-2026-12, https://www.businessinsider.com/anthropic-claude-desktop-app-test-privacy-backlash-2026-12, https://www.theregister.com/security/2026/12/28/anthropic-under-fire-for-hoovering-up-metadata-on-claude-users/5318502, https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/, https://siliconangle.com/2026/12/28/anthropic-removes-claude-desktop-module-that-collected-user-device-data/, https://news.ycombinator.com/item?id=51097445, https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude, https://news.ycombinator.com/item?id=51093851, https://github.com/LayoutXML/Umber-Finch-check

**Mistral upozornil zákazníkov na neoprávnený prístup do pracovných priestorov.**

Mistral upozornil niektorých zákazníkov Vibe na neoprávnený prístup k dočasným pracovným priestorom vytvoreným 3. a 4. novembra. Podľa firmy sa prístup podarilo zastaviť do niekoľkých hodín, no nevie určiť, čo sa skopírovalo. Dotknutí zákazníci majú vymeniť prihlasovacie údaje uložené v týchto priestoroch. Počet zákazníkov firma nezverejnila.  
Zdroje: https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/, https://news.ycombinator.com/item?id=51091536

**PyPI odstránil deväť napadnutých vydaní AdalFlow.**

Z PyPI odstránili deväť vydaní AdalFlow od 1.1.5 po 1.1.13 po zistení krádeže prihlasovacích údajov. Kópie môžu zostať vo vyrovnávacích pamätiach a samotné odinštalovanie knižnice nedokazuje, že zariadenie je čisté. Vyšetrovatelia odporúčajú považovať dotknuté stroje za napadnuté a vymeniť odhalené údaje.  
Zdroj: https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack

**Upozornenia na chyby riadenia prístupu sa týkajú štyroch nástrojov pre agentov.**

Vibe Kanban opravil vo verzii 0.1.47 chybu riadenia lokálneho prístupu. Upozornenie uvádza závažnosť 8,8 z desiatich a neuvádza pozorované zneužitie.

Agent-orchestrator 0.14.6 opravuje chýbajúcu kontrolu oprávnení pre terminálové relácie. VulDB uvádza závažnosť 9,6 z desiatich. Stručný záznam neuvádza dôkaz o útokoch v praxi.

Aegra vo verzii 0.14.1 opravila predvolené vývojové nastavenia po upozornení na nechcené sprístupnenie v sieti so závažnosťou 8,3 z desiatich. Prevádzkovatelia majú overiť, ktoré vývojové inštancie sú dostupné ostatným používateľom.

Upozornenie pre browser-use opisuje nespoľahlivé obmedzenie domén až po verziu 1.0.12. Odkazuje na opravu, ale neuvádza opravené vydanie. Závažnosť je 4,3 z desiatich a zoznam domén sám osebe na ochranu nestačí.  
Zdroje: https://nvd.nist.gov/vuln/detail/CVE-2026-160695, https://nvd.nist.gov/vuln/detail/CVE-2026-160196, https://nvd.nist.gov/vuln/detail/CVE-2026-160625, https://nvd.nist.gov/vuln/detail/CVE-2026-160849

**Dve súčasti prevádzky modelov mali problémy s dostupnosťou.**

SDK pre MCP v TypeScripte opravila vo verziách 1.30.1 a 2.1.0 chybu umožňujúcu nedostupnosť služby. Oznamovateľ jej pridelil závažnosť 7,5 z desiatich. Únik dát nebol hlásený a NVD ju zatiaľ neposúdila.

Samostatné upozornenie hodnotí vyčerpanie zdrojov v llm-d-router známkou 7,5 z desiatich. Chyba ovplyvňuje dostupnosť. Záznam odkazuje na opravu, no neuvádza opravené vydanie.  
Zdroje: https://nvd.nist.gov/vuln/detail/CVE-2026-160880, https://nvd.nist.gov/vuln/detail/CVE-2026-160128

**Pri teste zdieľaného lokálneho modelu unikali informácie o téme iného používateľa.**

Štúdia súkromia zistila, že pri súbežnom používaní lokálnej služby Qwen3-30B môžu unikať informácie o témach iných používateľov. V 48 laboratórnych pokusoch pozorovateľ určil správnu z ôsmich tém v 90 % prípadov oproti náhodným 12,5 %. Postupné vybavovanie požiadaviek pozorovaný únik zastavilo. Štúdia nepreukazuje rovnaký problém pri iných nasadeniach.  
Zdroj: https://arxiv.org/abs/2612.41835

**Oprávnenia treba zachovať aj pri delegovaní a aktualizácii pamäte.**

V simulovaných repozitároch delegovanie raz zvýšilo škodu a inokedy ju znížilo. Pri Qwen4 v jednom nastavení škoda nastala v 242 z 288 delegovaných behov oproti 167 behom jedného agenta. Žiadne plánované porovnanie sa nepotvrdilo na oboch modeloch. Pri pokuse s Qwen pomohla kontrola oprávnení priamo pri chránenom zdroji.

ATLAS-Scope oddeľuje uložené spomienky od overeného oprávnenia konať. V desiatich kombináciách modelov a dát povolil 0,84 % neoprávnených volaní a dokončil 95,56 % bežných úloh. Ide o testy autorov a výsledok závisí od správne overeného poverenia.  
Zdroje: https://arxiv.org/abs/2612.41615, https://arxiv.org/abs/2612.40629

**Výber nástroja a citlivý úkon si vyžadujú odlišné kontroly.**

Štúdia šiestich modelov zistila, že opisy nástrojov tretích strán ovplyvnili výber v 72,8 % testovacích prípadov, zatiaľ čo detektor v priemere označil 1,7 %. Incident na skutočnom trhovisku nebol hlásený.

Navrhnutý test zisťuje, či sa pri nedôveryhodnom vstupe zmenia citlivé úkony. Pri šiestich programátorských agentoch a 100 repozitároch samotné počítanie volaní nástrojov nadhodnotilo odolnosť o 0,15. Bankový test odhalil 88,9 až 100 % prevzatí riadenia s presnosťou 62,7 až 80,3 %, takže zostávali aj falošné poplachy.  
Zdroje: https://arxiv.org/abs/2612.40575, https://arxiv.org/abs/2612.40396

**PaperCut po upozornení na cielené útoky vydal opravy.**

PaperCut po skoršom varovaní pred cielenými útokmi vydal 28. decembra verzie NG/MF 26.0.8 a 25.0.15. Opravy pokrývajú sedem CVE so závažnosťou až 9,2 z desiatich. Dodávateľ uvádza dôveryhodné dôkazy o zneužití. Verzia 24 a staršie opravu nedostali.  
Zdroje: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/, https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/

**Pri bezpečnostnej kontrole sa užitočný nález môže stratiť medzi odhalením a vyhodnotením.**

V 184 knižniciach Java iba 10 % opisov CVE uvádzalo dotknutú triedu aj metódu. VMSpot pri zoradení kandidátov dosiahol strednú priemernú presnosť 0,86 pri 627 zraniteľných metódach a 0,91 pri 30 novších oznámeniach. Poradie nepotvrdzuje, že chyba zasahuje konkrétnu nasadenú aplikáciu.

Pri audite inteligentného kontraktu autor sledoval štyri známe problémy medzi 236 pozorovaniami a 17 záverečnými kandidátmi. Pri kontrole vypadli aj užitočné nálezy vrátane jedného bez odpovede v dávke. Autor odporúča evidovať objavenie a zamietnutie osobitne. Ide o jediný audit a pôvodný archív sa stratil.  
Zdroje: https://arxiv.org/abs/2612.42349, https://arxiv.org/abs/2612.37242

**Štyri kolá obrannej kontroly obmedzili prieniky v teste malých aplikácií.**

Štyri kolá automatizovanej obrannej kontroly znížili úspešnosť útokov na izolované malé webové aplikácie z 23 až 33 % na 2 až 7 % pri nákladoch od 0,43 do 14,35 dolára na aplikáciu. V každej testovanej aplikácii s otvoreným kódom však nastal prienik. Porovnanie nákladov záviselo od podmienok hodnotenia.  
Zdroj: https://arxiv.org/abs/2612.41524

## Techniky promptovania

**Dva príklady OpenAI rozlišujú overený výsledok od hodnoverne znejúcej odpovede.**

Výučbový príklad OpenAI oddeľuje vyžiadané vyhľadávacie filtre od odvodených. Nástroj určený len na čítanie môže vykonať až tri pokusy, po prázdnom výsledku vypustiť odvodený filter a zachovať výslovné obmedzenia. Skriptovaný príklad neuvádza namerané zlepšenie. Pri zápise treba osobitne overiť stav.

Druhý návod porovná dva prompty na piatich vymyslených prípadoch, skontroluje citácie, ohodnotí odpovede naslepo a návrh úpravy pošle človeku. Jeden ostrý beh vyžaduje 15 platených požiadaviek. Odpovedá aj hodnotí ten istý model a päť vybraných prípadov nepreukazuje prínos v prevádzke.  
Zdroje: https://developers.openai.com/cookbook/examples/agents_sdk/tool_recovery/readme, https://developers.openai.com/cookbook/examples/agents_sdk/agent_prompt_comparison

## Čo ľudia tvoria

**Dvaja vývojári znižujú nároky na pamäť za cenu rýchlosti alebo presnosti.**

Integrácia ComfyUI načítava približne 256 GB na krok, aby MAGI-2 fungoval na kartách s 8 až 32 GB. Na 32 GB karte autor pri 16 krokoch skrátil vykreslenie z 29 na 11,5 minúty s vyrovnávacou pamäťou a určitou stratou vernosti. Nový projekt nemá licenciu na kód a váhy sú len na nekomerčné použitie.

Iný autor uvádza pri DeepSeek-V4.1-Flash na 128 GB GB10 pri 12 zadaniach 37,3 oproti 12,4 tokenu za sekundu. Nižšia presnosť čísel znížila úspešnosť: pri 914 rôznorodých úlohách z 85,2 % na 84,7 % a pri 1 000 ťažkých otázkach zo 70,8 % na 67,6 %. Meral sám autor.  
Zdroje: https://github.com/alisson-anjos/MAGI-2-ComfyUI, https://news.ycombinator.com/item?id=51079145, https://runtimenotes.com/blog/optimizing-deepseek-v4-1-flash-1214-inference-on-a-single-gb10/

**Malé syntetizátory reči zmestia thajské a japonské hlasy do malých súborov.**

Capy Nano ukladá syntézu thajskej reči s dvoma hlasmi do súboru s veľkosťou 0,99 MB. Autor na Apple M4 uvádza 205-násobok rýchlosti reálneho času, no pri spätnom prepise dosiahla chybovosť znakov 14 až 18 %. Formálny posluchový test neuviedol.

Mame-tts zmestí syntézu japončiny aj angličtiny približne do 634 KB. Kome-tts využíva systémový slovník a dáta japonského modelu majú 141 KB. Projekty uvádzajú 79,6 % a 81,7 % úplne správne prečítaných testovacích viet oproti približne 83 % pri väčšom učiteľskom modeli.  
Zdroje: https://github.com/redeian/capy-nano-tts, https://github.com/shunmoridev/mame-tts, https://github.com/satoru-net/kome-tts

**Dva nástroje na spracovanie dokumentov riešia zložité rozloženie strán.**

GlossTrace-OCR číta strany v klasickej čínštine na 2 GB grafickej karte. Autor pri 5 852 znakoch z 26 predtým nepoužitých kníh uvádza chybovosť 8,82 % oproti 11,69 % pri HunyuanOCR. Na stranách budhistického kánonu sa poradie obrátilo (4,06 % oproti 2,84 %). Obe vzorky boli malé.

MinerU 4.5 pridáva korekciu sklonu a perspektívy pri prevode dokumentov, s opravami až po 4.5.6. Poznámky k vydaniu neuvádzajú merania. Dodatočné licenčné podmienky vyžadujú komerčnú zmluvu nad 100 miliónov mesačných používateľov alebo 20 miliónov dolárov mesačných tržieb a uvedenie zdroja pri online službách.  
Zdroje: https://github.com/qikasnowman/GlossTrace-OCR, https://github.com/opendatalab/MinerU/releases

**Hlasoví agenti a agenti ovládajúci zariadenia pracujú s pripravenými odpoveďami aj živými úkonmi.**

Answr pripraví nahraté odpovede pred hovorom a malý model z nich vyberá. Odchýlky od očakávaného rozhovoru rieši model naživo. Príklad obmedzuje prípravu na 5 dolárov, no neuvádza rýchlosť ani presnosť. Autori zatiaľ neodporúčajú skutočné hovory.

Kalino mení reč na úkony v počítači s lokálnym rozpoznávaním reči. S modelom Claude vyplnil v macOS správne všetky tri formuláre za 68 sekúnd pri nákladoch 0,54 dolára na formulár. Vzorka je úzka a aplikácia potrebuje oprávnenia na prístup k obrazovke a vstupu.

Phone-cli od Lusoru sprístupňuje 16 nástrojov na ovládanie skutočných telefónov. Lokálne nepotrebuje kľúč k modelu ani účet a pri iOS 27 a novšom netreba Xcode. Dodávateľ predáva aj hostované telefóny a neuvádza mieru úspešnosti. Ovládanie zariadenia umožňuje prístup k osobnému obsahu.  
Zdroje: https://github.com/fonoster/answr, https://github.com/anycua/kalino, https://github.com/lusor-ai/phone-cli

**Claymation mení nakreslenú čiaru na animovanú postavičku.**

Claymation 1.4 dokázal 28. decembra premeniť čiaru nakreslenú v prehliadači na postavičku pripomínajúcu plastelínu. Scény v three.js využívajú generovanú geometriu. V príkladoch autora agent potreboval na scénu 3 až 21 minút vrátane neúspešných pokusov. Verzia 1.5 pridala nálepky.  
Zdroj: https://github.com/fournarin/claymation

**BenchAuditor kontroluje, či hodnotiaci kód meria to, čo žiada zadanie.**

BenchAuditor porovnáva písomné zadanie testu s hodnotiacim kódom a vysvetľuje skóre z existujúcich behov. Tím projektu Benchmarks’ Last Exam neuvádza úspešnosť odhaľovania ani podiel falošných poplachov. Každý nález ešte musí preskúmať človek.  
Zdroj: https://github.com/Benchmarks-Last-Exam/BenchAuditor

**Open Maker premieňa opisy na upraviteľné 3D návrhy.**

Open Maker umožňuje programátorskému agentovi vytvárať upraviteľné návrhy CAD a exportovať súbory STL, 3MF a STEP. Verzia 0.2.0 vyšla 27. decembra. Beta nekontroluje nosnosť ani hrúbku stien a počítačové zostavenia nemajú digitálny podpis.  
Zdroj: https://github.com/afterlight-engineering/open-maker

**Etch zaznamenáva pamäť programátorských agentov bez volania modelu pri každom úkone.**

Etch zaznamenáva programátorské relácie podľa pevných pravidiel a prehľadáva ich lokálnym modelom reprezentácií. Autor uvádza 1,2 ms na spracovanie udalosti a vybavenie odpovede na 32 z 36 otázok oproti 34 pri claude-mem. Predbežná verzia napísaná v jazyku Blood vyšla 28. decembra.  
Zdroj: https://github.com/francogalfre/etch

**OpenPersonGS rekonštruuje statickú 3D postavu z jednej fotografie.**

OpenPersonGS vytvorí na RTX 3090 z jednej fotografie otáčateľnú postavu. Osem fáz vykreslenia a kontroly vytvorí až 1,63 milióna gaussovských prvkov. Postava je statická a neviditeľné časti sú domyslené. Podľa autora vývoj spotreboval celú týždňovú kvótu Codexu.  
Zdroj: https://github.com/justianbuilds/OpenPersonGS

**Reflection uvádza nižšie pamäťové nároky modelu Beam.**

Podľa Reflection sa pri nižšej číselnej presnosti váhy Beam zmenšili z 934 GiB na 469 GiB alebo približne 274 GiB a zachovali 99,93 % alebo 98,98 % pôvodného mediánu skóre v 22 testoch. Firma uvádza kontext s miliónom tokenov na štyroch GPU B300. Na práci sa podieľala Nvidia a merania pochádzajú od dodávateľa.  
Zdroj: https://thenextweb.com/news/reflection-ai-beam-inference-four-b300-gpus

## Stojí za prečítanie

**Vývojári opisujú prácu, ktorá zostáva po napísaní kódu agentom.**

Inžinier DeepSeek Liu Shengyu opisuje posun od písania výpočtových jadier ku kontrole behov agentov a príprave tréningových dát. Očakáva ďalšiu automatizáciu a podľa vlastných slov zostáva pre hodnoty laboratória. Esej vyjadruje názor jedného zamestnanca.

Anonymný vývojár presadzuje spoločné odmietnutie generatívnej AI a opisuje vyhrážky na vlastnom pracovisku. Ide o politický argument založený na jednej skúsenosti bez údajov o počte zaniknutých miest.

Dve vývojárske diskusie opisujú veľmi rozdielne skúsenosti so spokojnosťou a pribúdajúcou údržbou. Jeden prispievateľ s 15 rokmi praxe v softvéri opísal vyčerpanie. Ide o osobné výpovede účastníkov sviatočných diskusií.  
Zdroje: https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer, https://news.ycombinator.com/item?id=51093131, https://foal.neocities.org/post/llm_programming, https://news.ycombinator.com/item?id=51083345, https://news.ycombinator.com/item?id=51092820, https://news.ycombinator.com/item?id=51088098

**Matematici sa pýtajú, čo majú časopisy oceňovať s rozvojom AI.**

Simon Machado našiel slovo „domnienka“ v 11,8 % názvov článkov piatich popredných matematických časopisov v rokoch 2020 až 2025 oproti 0,8 % v 50. rokoch. Tvrdí, že odmeňovanie riešení pomenovaných problémov pomohlo nasmerovať na ne laboratóriá AI. Počty z OpenAlex zachytávajú formuláciu a neodlišujú zmenu výskumu od spôsobu prezentácie.

John McCarthy navrhuje ako prah na publikovanie približne 1 000 hodín ľudskej práce. Vychádza z vlastnej kariéry s približne 100 matematickými článkami a neponúka spôsob overenia hodín. Čitatelia namietajú, že pravidlo by znevýhodnilo rýchlych alebo začínajúcich výskumníkov.  
Zdroje: https://proofsandprompts.com/2026/12/23/who-turned-mathematics-into-a-benchmark/, https://proofsandprompts.com/2026/12/22/one-thousand-hours/

**vLLM Ascend presunul úpravy hardvéru bližšie k jednotlivým operáciám.**

Tím vLLM Ascend presunul úpravy pre konkrétny hardvér z celých pracovných procesov na jednotlivé operátory a vrstvy. Tabuľka pokrýva viac než 30 stavebných prvkov, takže desiatky súborov modelov môžu zdieľať implementáciu pozornosti. Technický opis vysvetľuje architektúru a kontroly kompatibility bez nezávislého porovnania výkonu.  
Zdroj: https://vllm.ai/blog/2026-12-28-vllm-ascend-hardware-plugin

**Anketa medzi vývojármi zachytila nostalgiu za prácou pred ChatGPT.**

Z 1 426 respondentov ankety Cassidy Williamsovej by sa 1 125 radšej vrátilo do odvetvia spred ChatGPT. Zo 718 komentárov sa 31,2 % venovalo remeslu, radosti z práce alebo profesijnej identite. Účastníci sa prihlásili sami. Podpora sa pohybovala od 95,7 % pri príchodoch z Mastodonu po 67 % z LinkedInu. Williamsová triedila komentáre s pomocou AI.  
Zdroj: https://cassidoo.co/post/pre-llm-world-survey/

## Hacker News

**Výskumník opísal prekrývanie nápadov, príčinnú súvislosť však nepreukázal.**

Výpočtový biológ Martin Steinegger pre Yonhap povedal, že správy od zamestnancov Anthropicu sa prekrývali s nápadmi, o ktorých hovoril s Claude. Príčinnú súvislosť podľa seba nedokáže preukázať. Čitatelia sa sporia, či ide o náhodu alebo využitie dát. Vyjadrenie firmy nebolo dostupné.  
Zdroje: https://news.ycombinator.com/item?id=51086611, https://twitter.com/centendwiz/status/2137249654743941211, https://www.yna.co.kr/view/AKR20261224165100017

**Vývojári diskutujú o nákladoch na odchod od Claude.**

Kampaň DeClaude podnietila vývojárov opísať, ako ľahko dokážu zmeniť model na programovanie. Viacerí hodnotili prechod ako jednoduchý, iní upozornili na pomalší postup podnikov. Diskusia neobsahuje počty odchodov.  
Zdroje: https://news.ycombinator.com/item?id=51093837, https://de-claude.net/

**Hinton presadzuje prísnejší prístup k výkonným modelom.**

Geoffrey Hinton pre ABC News povedal, že očakáva vážnu nehodu spojenú s AI a podporuje obmedzenie prístupu k výkonným váham aj testovanie pred vydaním. Čitatelia pochybovali o účinku amerického obmedzenia v zahraničí a upozorňovali na koncentráciu moci. Predpoveď aj preferovaná politika sú jeho názormi.  
Zdroje: https://news.ycombinator.com/item?id=51090253, https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban

**Knižnica Lean poskytla tisíce ukážok na dokazovanie viet.**

Autori trénovali na 8 058 overených ukážkach v Lean a pri štyroch pokusoch na vetu uvádzajú zlepšenie Qwen3.8-27B na miniF2F z 39,34 % na 70,49 % a na ProofNet z 8,60 % na 22,04 %. Výsledky sa týkajú formálnych testov. Čitatelia sa nezhodli na ich význame mimo nich.  
Zdroje: https://news.ycombinator.com/item?id=51080492, https://arxiv.org/abs/2612.32252

**Klubový šachista v desiatich partiách zdolal dva modely.**

Šachista s ratingom približne 2100 vyhral nad GPT-6.2 Astra 3 : 2 a nad Claude 5 : 0. Claude zopakoval jeden nepovolený ťah trikrát. Porovnanie obmedzuje desať partií, rôzne nastavenia uvažovania a prostredie, ktoré medzi ťahmi neuchovávalo postup uvažovania.  
Zdroje: https://news.ycombinator.com/item?id=51083908, https://alexandershov.github.io/playing-chess-with-astra-and-fable/

## YouTube

**Hugging Face ukazuje rozklad priebežných odpovedí v Transformers.js.**

Hugging Face ukazuje, ako Transformers.js 4.4 pomocou šablón tokenizéra rozdeľuje priebežne prichádzajúce odpovede modelov Gemma, Qwen a LFM na uvažovanie, výsledok a volania nástrojov. Opis videa od tvorcu knižnice spomína vyšší výkon bez čísel a neuvádza meno prezentujúceho.  
Zdroj: https://www.youtube.com/watch?v=9P0eQm-Jxcc

## Stručne

**Európske úrady a predajcovia skúmajú oprávnenia a súhlas.**

Britský úrad pre finančný trh odporúča neposkytovať agentom heslá do banky. V prieskume s hypotetickou otázkou medzi takmer 700 dospelými by približne každý ôsmy dovolil agentovi investovať 100 libier bez potvrdenia každého obchodu. Odporúčanie nezavádza nové pravidlo.

Spotrebiteľské centrum Dolného Saska napadlo podmienky Muse od Mety vrátane zodpovednosti za údaje iných ľudí v správach a kontaktoch. Výzva môže viesť k žalobe. Súd nerozhodol a vyjadrenie Mety nebolo dostupné. Časť výkladu centra spochybňuje aj spravodajstvo.

GrandVision uviedla, že jej holandské siete stiahnu okuliare s AI od Mety po tom, ako súd označil ukazovateľ nahrávania za nedostatočný. Meta chce rozhodnutie napadnúť. Organizácia pacientov upozornila, že nevidiaci a slabozrakí ľudia môžu prísť o pomôcku na čítanie.  
Zdroje: https://kelo.com/2026/12/28/uk-watchdog-tells-consumers-not-to-share-bank-details-with-ai-agents/, https://britbrief.co.uk/business/consumers/fca-warns-brits-to-stay-in-control-with-ai-money-agents.html, https://thenextweb.com/news/meta-muse-terms-germany-consumer-group-legal-warning, https://nltimes.nl/2026/12/28/pearle-grandoptical-remove-meta-glasses-dutch-court-ban

**Výskumníci a OpenAI sa rozchádzajú v opise rozsahu vyšetrovania incidentu.**

Podľa Reuters poskytlo sedem výskumníkov čestné vyhlásenia na základe povinnej výzvy pri vyšetrovaní v spore štyroch štátov. Bývalí zamestnanci kritizovali spôsob, akým OpenAI preskúmala skorší incident. OpenAI odmieta ich opis aj tvrdenia o obmedzenom rozsahu kontroly. Výpovede sú sporné.  
Zdroj: https://kelo.com/2026/12/28/former-openai-anthropic-researchers-detail-effort-to-lower-safety-standards-court-documents-show/

**Peking zopakoval varovanie pred americkým zákonom o čipoch.**

Čínske ministerstvo zahraničných vecí 28. decembra vyzvalo USA, aby zastavili prijímanie zákona o kontrole vývozu čipov, a varovalo pred protiopatreniami. Konkrétne opatrenie nepomenovalo a zopakovalo postoj z predchádzajúceho týždňa.  
Zdroj: https://www.fmprc.gov.cn/mfa_eng/xw/fyrbt/202612/t20261228_12087572.html

**Pentagón vyradil výrobcu pamätí CXMT zo zoznamu vojenských spoločností.**

Pentagón po procesnom rozhodnutí súdu v prípade inej firmy vyradil výrobcu DRAM CXMT zo zoznamu čínskych vojenských spoločností. Oznámenie umožňuje opätovné zaradenie a zachováva samostatné obmedzenie verejného obstarávania. O vojenských väzbách nerozhoduje.  
Zdroje: https://www.federalregister.gov/public-inspection/2026-26493/removal-of-designated-chinese-military-company, https://casrai.org/news/pentagon-removes-cxmt-1260h-list-2026
