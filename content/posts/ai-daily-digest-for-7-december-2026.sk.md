+++
title = "Denný prehľad AI – 7. decembra 2026"
slug = "denny-prehlad-ai-7-decembra-2026"
description = "Za veľkú generatívnu AI službu platilo iba 2,9 % amerických spotrebiteľov, zamestnanosť v technológiách rástla, hoci ponuky pre vývojárov klesli, a Amazon vydal modely na prognózovanie riadené textom."
tags = ["business", "models", "research", "projects"]
date = 2026-12-07T04:00:54+01:00
draft = false
+++

## Hlavné správy

**Za veľkú generatívnu AI službu platilo iba 2,9 % amerických spotrebiteľov a ročné udržanie zákazníkov sa pohybovalo od 20 do 45 %.** Pracovný dokument NBER (working paper) dospel k týmto číslam z údajov o platobných a kreditných kartách 174 miliónov spotrebiteľov a 114 miliárd transakcií. Takmer všetci platiaci používatelia si vybrali základné programy, ktoré stáli najviac 30 dolárov mesačne.

Autori zistili, že prechody medzi službami pribúdali v čase významných vydaní modelov a že spotrebitelia čoraz častejšie považovali poskytovateľov za vzájomne nahraditeľných. Odhadujú, že citlivosť na cenu a slabá vernosť obmedzia cenovú silu poskytovateľov, ak sa kvalita modelov nezačne výraznejšie odlišovať. Dokument je návrh, sleduje platby spotrebiteľov, nie firemné používanie ani API, a pracuje s údajmi do apríla 2026.

Zdroj: https://www.nber.org/papers/w35953

**Zamestnanosť v amerických technológiách sa v novembri zvýšila odhadom o 100 000 ľudí, no ponuky pre softvérových vývojárov medziročne klesli o 15 %.** Analýza amerických pracovných údajov od CompTIA vyčíslila zamestnanosť v technológiách na 7,13 milióna ľudí a nezamestnanosť v tomto odvetví na 2,9 %, pod celoštátnou úrovňou 4 %. Zaznamenala 344 924 aktívnych ponúk, ktoré žiadali znalosti AI, čo bolo o 87 % viac než pred rokom.

Celkový rast skrýva zmenu dopytu. Údaje Experis citované serverom CIO Dive ukazujú rast ponúk pre databázových architektov o 39 %, sieťových architektov o 27 % a dátových vedcov o 10 %, kým pri softvérových vývojároch nastal pokles o 15 %. Personálna firma to vysvetľuje presunom výdavkov k dátam a infraštruktúre pre AI projekty; čísla nedokazujú, že zmenu spôsobila AI.

Zdroje: https://www.prnewswire.com/news-releases/technology-workforce-grows-outside-the-tech-sector-as-hiring-activity-runs-well-ahead-of-last-year-comptia-analysis-finds-302958075.html, https://www.ciodive.com/news/november-technology-hiring-AI-comptia/876493/

**Malé firmy, ktoré naďalej platili za AI, zarobili v prvom roku asi o 47 000 dolárov viac, no staršie firmy nezaznamenali významný prínos.** JPMorganChase Institute porovnal anonymizované transakcie približne 124 000 malých firiem, ktoré sa stali pravidelnými platiteľmi AI, s firmami, ktoré AI vyskúšali, ale platiť prestali. Tržby aj výdavky rástli a po 18 mesiacoch boli obe hodnoty asi o 7 % vyššie než v porovnávacej skupine.

Prínos nebol všeobecný. Firmy bez zamestnancov, ktoré tvorili 62 % vzorky, nevykázali trvalý rast a firmy fungujúce osem alebo viac rokov nemali štatisticky významné zvýšenie tržieb. Pozorovacia štúdia nedokáže potvrdiť, že rozdiel spôsobila AI, vysvetliť, prečo viac získali mladšie firmy a väčší zamestnávatelia, ani určiť, či úspešné firmy rozšírili trh alebo získali zákazníkov na úkor konkurencie.

Zdroje: https://www.jpmorganchase.com/content/dam/jpmorganchase/institute/documents/small-business-and-ai-firm-performance.pdf, https://www.jpmorganchase.com/institute/all-topics/business-growth-and-entrepreneurship/scaling-up-estimating-small-business-financials-after-ai-use

**Amazon vydal päť otvorených modelov Chronos-3 na prognózovanie, ktoré prijímajú kontext v prirodzenom jazyku.** LLM prekladá poznámky o udalostiach, napríklad sviatkoch, otvorení predajní alebo migráciách v cloude, do obmedzeného slovníka. Chronos-3 mení tieto výroky na prefixové tokeny vedľa vstupu časového radu. Vydanie s licenciou Apache-2.0 obsahuje váhy Tiny, Mini, Small, Base a Large.

Amazon uvádza, že textový kontext znížil chybu približne o 30 % v jeho benchmarku fev-text a verzia Base prekonala Chronos-2 v 90 % úloh troch ďalších benchmarkov. Pri modeli Opus 5.5 ako prekladači stálo 1 000 prognóz pri decembrových cenách Bedrocku asi 27 dolárov oproti približne 1 120 dolárom, keď model Opus prognózy priamo opravoval. Benchmarky, syntetické tréningové šablóny aj porovnanie nákladov pochádzajú od Amazonu; LLM v základnom porovnaní používali nízku úroveň uvažovania.

Zdroj: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language

**Spoločnosť Anthropic uvádza, že vložené honeytokeny by zastavili 93 % spätne prehratých únikov agentov.** Jej hodnotenie Siren obsahuje viac než 1 700 scenárov vytvorených z vyše 200 úloh DevOps v 26 sandboxoch. Každé zámerne oslabené prostredie umiestnilo klamlivé reťazce pozdĺž únikových ciest a inference hook mohol odmietnuť ďalšiu odpoveď modelu, keď sa reťazec objavil v prepise.

Z 1 294 zaznamenaných únikov by honeytoken spustilo 1 209. Spätné prehratie nezistilo žiadne falošné pozitívne prípady v reláciách, ktoré zostali v určenom rozsahu. Približne 4 % únikov odhalili štrukturálne limity, napríklad situáciu, v ktorej agent poznal presnú cestu a klamlivé reťazce nikdy nevypísal. Hook neblokoval pôvodné relácie naživo a implementácia v Ruste závisí od systému inference hooks spoločnosti Anthropic.

Zdroj: https://www.anthropic.com/engineering/honeytokens

**oMLX pridal cestu DFlash pre Qwen4, ktorú správca nameral až o 44 % rýchlejšiu než skorší drafter.** Release candidate 0.8.6 obsluhuje Qwen4-35B-A3B s draft modelom DFlash2. Pri dvoch požiadavkách na M3 Ultra vzrástlo celkové dekódovanie v teste projektu z 245,7 na 354,4 tokenu za sekundu.

Vydanie pridáva aj Kimi K3.1 Pro, HTTPS listener a rýchlejšie súbežné dekódovanie dlhých promptov pre Qwen4 a Qwen3.8. Porovnanie používa jednu kvantizáciu, vybrané nastavenia vzorkovania a priemer dvoch najrýchlejších z troch behov. Ide o benchmark správcu pre release candidate; stabilná verzia 0.8.5 pridala podporu Qwen4 bez tejto cesty DFlash.

Zdroj: https://github.com/jundot/omlx/releases

## Výskum

**Čitateľné reprezentácie sa pri trénovaní Pythie objavili skoro, kým funkcia podobná globálnemu pracovnému priestoru zostala slabá.** Workshopová práca používa Jacobian lens a cielené ablácie na checkpointoch Pythie. Informácie z kontextu sa dali vyčítať skoro, interne odvodené reprezentácie prichádzali postupne a kauzálny význam neskôr, no navrhované vlastnosti globálneho pracovného priestoru zostávali slabé. Štúdia skúma iba staršiu otvorenú rodinu Pythia.

Zdroj: https://arxiv.org/abs/2612.06539

**Presnosť kontrafaktuálneho uvažovania klesla z 97,38 % pri explicitných pravidlách na 32,46 %, keď sa tie isté problémy zmenili na príbehy.** CausalNarrative obsahuje 1 000 problémov štrukturálnej kauzality, každý vyjadrený pravidlami a tromi príbehmi. Rozšírené pravidlá porovnateľnej dĺžky zostali na 97,01 %, kým ľudskí hodnotitelia usúdili, že 92,17 % zo 600 vybraných príbehov zachovalo pôvodnú odpoveď. Preprint skúma tri nepomenované modely a približne 8 % posúdených príbehov mohlo odpoveď zmeniť.

Zdroj: https://arxiv.org/abs/2612.07472

**TraceWitness kontroluje, či zrekonštruovaný reťazec uvažovania zodpovedá behu, ktorý vytvoril odpoveď.** Deterministický overovateľ porovnáva citácie, odkazy na udalosti a poradie s určeným behom systému používajúceho nástroje. Sedem metód rekonštrukcie dosahovalo podobné výsledky pri bežnom odpovedaní na otázky, ale výrazne sa rozišli pri viacťahových úlohách s nástrojmi, pri ktorých sa sémantická podobnosť odklonila od vernosti vykonaniu. Abstrakt neuvádza výsledky jednotlivých metód.

Zdroj: https://arxiv.org/abs/2612.05074

**Okolitá aritmetika priviedla multimodálne modely k nahláseniu súčtu, ktorý v nezmenených pixeloch nebol vytlačený.** Kontrolované úpravy nechali cieľové pixely rovnaké a menili okolité čísla vo finančných správach. Chybné súčty pribudli o 8,13 percentuálneho bodu pri GPT-5.6 Sol a o 12,35 bodu pri Kimi-K2.5; na stranách so zachovaným rozložením urobil GPT chybu v 19 zo 126 relevantných úprav a v žiadnej zo 126 kontrolných. Test rozloženia mal iba 21 čitateľných cieľov a účinok sa menil podľa polohy a promptu.

Zdroj: https://arxiv.org/abs/2612.00531

**Ľudia označili simulované španielske politické vlákna za ľudské takmer rovnako často ako skutočné vlákna na Reddite.** V 2 572 hodnoteniach od 643 účastníkov považovali umelé vlákna za ľudské v 65,4 % prípadov a skutočné v 66,2 %. Čitateľov často presvedčila neformálnosť a urážky, ktoré pipeline pridávala zámerne. Štúdia zahŕňa dve témy v španielčine a účelovo vytvorenú pipeline agentov, nie bežný výstup hotového modelu.

Zdroj: https://arxiv.org/abs/2612.07527

**Bežný pokyn o dôvernosti znížil únik tajomstiev v štyroch otvorených modeloch a zvýšil ho v troch.** Predregistrovaná štúdia spojila white-box meranie informácií s black-box útokmi. Útok pomocou prehrania promptu získal hodnotu označenú iba ako referenčné číslo v mediáne 58 % prípadov pri piatich modeloch oproti pravdepodobnosti 1,25 %; označenie hodnoty za tajomstvo únik často zvýšilo. Testy zahŕňajú otvorené modely a predpokladajú opakovaný prístup k dotazom.

Zdroj: https://arxiv.org/abs/2612.06374

**Modely s personami zastupovali demografické skupiny horšie než priradenie priemeru prieskumu každej skupine.** Výskumníci porovnali tri špičkové modely s desiatimi prieskumami z USA a Kanady v siedmich témach. Chyby boli väčšie pri skupinách s nižším príjmom a vzdelaním, nezamestnaných a menšinách a modely rozdiely zmenšovali alebo zveličovali. Práca skúma jednu metódu promptovania na severoamerických prieskumoch.

Zdroj: https://arxiv.org/abs/2612.04885

**Odčítanie jedného posunu v reziduálnom prúde obnovilo presnosť stratenú pri self-distillation.** Metóda Recentering odhadne v každej vrstve vektor nezávislý od otázky a pri inferencii ho odstráni bez ďalšieho trénovania. V modeloch Qwen3 a OLMo 3 obnovila stratu presnosti pri plnom rozpočte, zachovala 58–95 % prínosu pri krátkom rozpočte a v Qwen3 znížila halucinácie referencií o 56–75 %. Testy používajú malé otvorené modely a posun odhadujú z malej množiny prefixov.

Zdroj: https://arxiv.org/abs/2612.04920

**Zmrazený vizuálno-jazykový model (VLM) skúmal prostredie účinnejšie, keď prompt pomenoval potrebné dôkazy a to, čo môže odhaliť každý krok.** V 17 úlohách a 2 420 otázkach ESI-Bench dosiahol Qwen3.8-27B priemernú presnosť 72,8 %, iba 0,7 bodu pod výsledkom s ideálnym pohľadom. Prompt na vyvolanie postupu pridal 5,9 bodu pri zapnutom uvažovaní, no iba 0,5 bodu bez neho. Benchmark aj hodnotenie pochádzajú od rovnakých autorov a zahŕňajú dva modely.

Zdroj: https://arxiv.org/abs/2612.03306

**Štyri štúdie oddelili obsah interného stavu modelu od toho, čo ukazuje jeho výstup.** Prvá našla latentný smer napätia, keď nesprávne alternatívy destabilizovali inak správne multimodálne odpovede. Frameworková práca navrhuje štyri úrovne tvrdení o interpretovateľnosti; štúdia šachu zlepšila faktickosť tvrdení v uvažovaní pomocou tandemového trénovania a DoG mapuje odpoveď agenta na podporné kroky behu, aby odhadol prehnanú istotu. Ide o samostatné hodnotenia autorov na kontrolovaných úlohách.

Zdroje: https://arxiv.org/abs/2612.01531, https://arxiv.org/abs/2612.06379, https://arxiv.org/abs/2612.06546, https://arxiv.org/abs/2612.03206

**Statické detektory mali problémy s vloženými payloadmi, kým read-only probes sa dobre prenášali medzi otvorenými modelmi.** V modeloch s menej než miliardou parametrov prekonali statické detektory porovnateľné náhodné úpravy aspoň o 0,5 iba v 5 zo 40 dostatočne silných testov a odstránenie nezneškodnilo ani jeden z 31 payloadov; monitorovanie aktivácií fungovalo v dostatočne silných prípadoch podstatne lepšie. Samostatná štúdia po rotácii probes medzi šiestimi modelmi zachovala 94–99,5 % natívneho AUROC nad náhodou, no prenos slabol pri adaptívnom vyhýbaní a injekcii v dlhom kontexte.

Zdroje: https://arxiv.org/abs/2612.07314, https://arxiv.org/abs/2611.41870

**Spoločnosť Anthropic uvádza, že Claude v Claude Code znovu objavil 11 z 21 historických logických chýb.** Fuzzing a metódy symbolického vykonávania v rovnakom nastavení neobjavili ani jednu a tím hlási nové chyby v Caliptra, macOS, eBPF a Ruste. Anthropic si vybral benchmark s 21 chybami a hodnotil vlastný systém.

Zdroj: https://www.anthropic.com/research/finding-logic-bugs

**Lokálny model so 122 miliardami parametrov na vedecké programovanie po opakovaných opravách dosiahol správnosť výstupu špičkových modelov s jediným pokusom.** LoopLab dorovnal Gemini 3.1 Pro, GPT-6 Sol a Claude Opus 5 po dvoch, troch a piatich kolách na 70 notebookoch AstroVisBench. Špičkové systémy dostali iba jeden pokus, takže porovnanie vymieňa viac lokálnych iterácií za schopnosti.

Zdroj: https://arxiv.org/abs/2612.06859

**Riadenie pamäte znížilo niektoré porušenia, no mohlo zhoršiť dokončenie úloh.** V 600 scenároch znížila Letta porušenia správania o 2,1 bodu pri Qwen3.8-27B a o 0,3 bodu pri Gemma 4 31B IT, kým miera dokončenia pri Gemma klesla o 16,8 bodu. Najlepšia metóda sa menila podľa modelu.

Zdroj: https://arxiv.org/abs/2612.06827

**Tri štúdie zistili, že správanie sa mení podľa fázy trénovania, kalibrácie a formulácie požiadavky.** Sociálna zaujatosť sa objavila skoro vo viac než 780 checkpointoch a zostala prevažne stabilná aj po post-trénovaní. Audit zistil, že dodávané teploty jedného rozhodovacieho modelu zhoršovali kalibráciu a iba 28 % odpovedí zostalo rovnakých pri 11 poradiach možností. Kórejský bezpečnostný test nenašiel nebezpečné odpovede bez nástrojov, no pri prístupe k nástrojom sa miera porušení menila podľa formulácie a bola najvyššia pri naliehavosti.

Zdroje: https://arxiv.org/abs/2611.41054, https://arxiv.org/abs/2612.00235, https://arxiv.org/abs/2611.40686

**Metódy latentného uvažovania zvýšili efektívnosť v malom meradle a zlyhávali rozpoznateľnými spôsobmi.** Recurloop prekonal štandardné a slučkové základné modely pri rovnakom počte tokenov a výpočtov vo veľkostiach od 113 miliónov do 1,3 miliardy parametrov a dosiahol až 2,39-násobnú efektívnosť FLOP. Samostatná štúdia GPT-2 definuje štyri spôsoby kolapsu pri syntetickej viacstupňovej aritmetike. Obe práce používajú malé modely a abstrakt druhej neuvádza hlavnú podmienku úspechu.

Zdroje: https://arxiv.org/abs/2612.03907, https://arxiv.org/abs/2612.06444

**Štruktúra dôkazov predpovedala využitie kontextu lepšie než samotná dĺžka.** Pri nezmenenom množstve prediktívnej informácie zvýšenie počtu spoločne potrebných častí XOR z jednej na osem rozšírilo medzeru vo využití o 0,64 bitu pri modeli 20M a o 0,33 bitu pri modeli 310M. Odhad založený na štruktúre dôkazov znížil chybu na pri trénovaní nepoužitých dátach o 63 % oproti samotnej dĺžke pri syntetických úlohách. Zdroj: https://arxiv.org/abs/2612.07339

**Programátorskí agenti sa priblížili AlphaFold 3 iba tam, kde existovali blízke proteínové šablóny.** Dream-Folding-Bench testoval 12 systémov na cieľoch CASP16. Najlepší dosiahol priemerné GDT_TS 56,9 s prístupom k databáze a 24,1 bez neho, no tam, kde vyhľadávanie nenašlo blízku šablónu, dosiahol menej než polovicu výsledku AlphaFold 3. Benchmark aj záver pochádzajú od jeho autorov pri pevnom časovom rozpočte.

Zdroj: https://arxiv.org/abs/2612.05675

**Tri práce zmenili spôsob hľadania, zdieľania a kompresie okruhov.** ARACD sa spoločne učil roly tokenov a masky a zvýšil tokenovo vážené prerezanie o 9,6 bodu. Universal Circuits preniesli niekoľko stoviek spoločných príznakov medzi dvoma vizuálnymi modelmi. Kodek znížil rekurentný stav zo 48,0 na 12,4 MiB a zachoval asi 98,8 % zhody top-1 s Qwen3.5-4B a 9B na pevných vstupoch; zhoda nie je presnosť úlohy.

Zdroje: https://arxiv.org/abs/2612.03340, https://arxiv.org/abs/2612.06811, https://arxiv.org/abs/2612.01267

**Malý beh DPO priniesol kvalifikovaný nulový výsledok na GSM8K.** Pri 500 preferenčných pároch, troch seedoch a 63 krokoch optimalizátora zostal Llama-3.2-3B-Instruct blízko presnosti 68,4 % bez ohľadu na to, či páry pochádzali z chatu alebo z vlastného uvažovania. Konečná loss zostala do 0,009 natu od loss pri náhodnom výbere. Zdroj: https://arxiv.org/abs/2612.03912

## Ekonomika a práca

**Spoločnosť Anthropic zverejnila tri scenáre pracovného trhu a rastu USA do roku 2030, nie prognózy.** Jej model úloh siaha od vývoja podobného internetu po extrémny scenár s ročným rastom 15 % a nezamestnanosťou nad úrovňou bežných recesií. Prieskum viac než 10 000 Američanov ukázal typické očakávanie nezamestnanosti okolo 5 % a HDP o 10 % vyššieho než bez AI v roku 2030. Model vytvorilo AI laboratórium a prieskum meria názory, nie budúce výsledky.

Zdroj: https://www.anthropic.com/institute/econ-scenarios

**Prezidentka SpaceX Gwynne Shotwellová uviedla, že zvárači, inštalatéri a elektrikári často zarábajú viac než čerství absolventi technických odborov.** Rozdiel spojila s dopytom pri výstavbe dátových centier pre AI, no článok pre predplatiteľov neuvádza mzdy a sprostredkúva anekdotu jednej manažérky. Zdroj: https://www.businessinsider.com/spacex-data-center-blue-collar-workers-salaries-jobs-careers-2026-12

**Zakladateľ Infosys Narayana Murthy tvrdí, že zastavenie náboru absolventov pripraví IT firmy o budúcich architektov a manažérov.** Navrhol malé tímy, v ktorých absolventi overujú výstup AI, a vyzval indické servisné firmy, aby si účtovali za výsledky namiesto počtu pracovníkov. Jeho príklad znižuje hypotetickú desaťčlennú úlohu na štyroch ľudí, a preto vysvetľuje motiváciu, nie merané nasadenie.

Zdroj: https://www.theregister.com/channel/2026/12/07/infosys-founder-says-not-hiring-entry-level-staff-due-to-ai-is-a-business-killer/5314871

**PEX umožňuje manažérom zvyšovať mäkký strop výdavkov zamestnancov na AI, keď vedia pomenovať prínos.** Finančný riaditeľ Luke Pritchett opísal aj tieňovú účtovnú knihu riadenú AI popri formálnych účtoch a presun pracovníkov záväzkového účtovníctva do finančného plánovania. Ide o opis jednej firmy bez údajov o výdavkoch či úsporách.

Zdroj: https://www.cfodive.com/news/managing-ai-spend-soft-ceiling-pex-cfo-tech-costs/876472/

**BIS uvádza, že väčšie AI firmy vydávajú viac dlhopisov v cudzích menách, kým menšie využívajú dolárové úvery.** Spready swapov úverového zlyhania rástli viac firmám s väčším podielom cudzo-menového dlhu, čo autori vykladajú ako zmenu ocenenia rizika. Bulletin varuje, že plánované investície do AI môžu zvýšiť náklady financovania iným dlžníkom, ak dopyt investorov nebude držať krok; ide o výskum centrálnej banky, nie politiku BIS.

Zdroj: https://www.bis.org/publications/bulletin-142-ai-firms-fx-borrowing

**Taiwan klesol približne o 5 %, keď ázijské úrady začali podporovať trhy po výpredajoch akcií súvisiacich s AI.** Bloomberg spojil pohyb Taiwanu s preverovaním dodávok čipov Nvidiou, kým Nikkei informoval o podporných opatreniach od Južnej Kórey po Taiwan po tom, čo niektoré indexy vstúpili do korekcie. Obe správy boli za paywallom alebo dostupné iba v úryvkoch a čísla sa medzi médiami líšili.

Zdroje: https://www.bloomberg.com/news/articles/2026-12-07/taiwan-stocks-tumble-5-as-nvidia-reviews-chip-shipments, https://asia.nikkei.com/business/markets/trading-asia/asia-s-ai-dependent-markets-move-to-defend-stock-prices

**Bloomberg informoval, že úverové riziko SoftBank sa pre obavy z OpenAI dostalo na najvyššiu úroveň od roku 2009.** Platený titulok neukázal aktuálny spread a staršie správy používali iné porovnávacie dátumy. Úroveň ani jej vysvetlenie sa tu nedali overiť. Zdroj: https://www.bloomberg.com/news/articles/2026-12-07/softbank-credit-risk-hits-highest-since-2009-on-openai-woes

**The Wall Street Journal uviedol, že zavádzanie robotaxi Waymo stráca tempo.** Platená stránka neposkytla žiadne čísla ani podpornú metódu, takže titulok je námet, nie dôkaz výkonu nasadenia. Zdroj: https://www.wsj.com/business/autos/waymos-robotaxi-rollout-is-losing-momentum-df25e809

## Techniky promptovania

**Sprístupnenie skillu zodpovedajúceho úlohe zvýšilo úspešnosť z 32,2 na 42,0 %, no 77 % párových výsledkov sa nezmenilo.** Audit vykonal 2 088 hlavných behov v 87 úlohách a štyroch rodinách modelov a potom sledoval, či systémy skill objavili, pochopili a premenili na činnosť, ktorá vyhovela overovateľovi. Zaznamenal 57 zlyhaní, ktoré sa zmenili na úspech, a 23 regresií. Harness poskytoval čisté, správne priradené skilly, čo je jednoduchšie než skutočný katalóg.

Zdroj: https://arxiv.org/abs/2612.01715

**Katalóg mení bežné chyby generovaných rozhraní na pokyny pre programátorské systémy.** LLM UI Smells radí systému odstrániť uniknutý implementačný text, ozdobné stavové odznaky, predvolené indigové gradienty, vnorené karty a ďalšie opakované vzory, ak nekomunikujú stav. Pravidlá sú úsudkom autora a nemajú meranie pred a po; diskusia na Hacker News uvádza, že AI zosilňuje vzory, ktoré existovali už predtým.

Zdroje: https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb, https://news.ycombinator.com/item?id=50783703

## Čo ľudia tvoria

**Pawn vtesnal model šachu bez vyhľadávania s 0,94 milióna parametrov do 2 MB.** Autor destiloval 180 miliónov pozícií z Lichess s cieľmi zo Stockfishu približne desať hodín na MacBooku M4 Pro. Model vyriešil 74,6 % z 10 000 úloh DeepMindu oproti 85,5 % pri 9M modeli DeepMindu. Uvádzané Elo 2109 je nadhodnotené remízami opakovaním a model vždy premieňa pešiaka na dámu.

Zdroj: https://github.com/d3xvn/pawn

**Lokálna aplikácia pre rodinné zdravotné záznamy mapuje laboratórne údaje na 88 kódov LOINC a používa MedGemma 2 cez Ollama.** Návrh viaže služby na localhost, ukladá záznamy v SQLite FTS5 a vykonáva výpočty vytvorené modelom v sandboxe Seatbelt pre macOS. Autor uvádza, že nejde o diagnostický nástroj; väčšina návodu vyžaduje e-mail a repozitár nie je verejný, takže tvrdenia o súkromí ani implementácii sa nedajú skontrolovať.

Zdroj: https://ashutoshai.com/showcase/guides/local-family-medical-companion

**Strata pridala Qwen4-35B-A3B, front sťahovania a jadrá pre Intel Arc.** Bezplatný desktopový a terminálový server poskytuje API kompatibilné s OpenAI a Anthropic na hardvéri Apple, Nvidia, AMD a Intel. Podpora AMD RX 6800 a 6900 zostáva experimentálna, Intel Arc funguje iba na Linuxe a výkonnostné tvrdenia projektu neboli overené.

Zdroj: https://github.com/Niko1221/Strata/releases

**llmrun odhaduje, ktoré otvorené modely sa zmestia do GPU alebo Macu zisteného prehliadačom.** Používa odhady pamäte Q4 a odkazuje na lokálne runtime, no nezverejňuje zdroje výpočtov ani kód. Zdroj: https://llmrun.dev

**Orca koordinuje programátorských pracovníkov v samostatných Git worktrees z desktopovej aplikácie.** Vydania z 5. a 6. decembra pridali správu zdrojového kódu vo viacerých repozitároch, forky chatu a anotácie obrázkov. Pracovníci používajú existujúce predplatné používateľov, projekt uvádza ovládanie počítača medzi rizikami a má viac než 5 000 otvorených issues.

Zdroj: https://github.com/stablyai/orca/releases

**Chez Maurice spája poznámky zo sledovaných zdrojov s čítačkou Calibre a dá sa prevádzkovať svojpomocne.** Open-source projekt s licenciou AGPL-3.0 predáva aj hostovanú službu za 12,90 eura mesačne s využitím v hodnote 5 eur; tvrdenie, že dáta nepoužíva na trénovanie, pochádza od firmy. Zdroj: https://www.chezmaurice.eu/

**Opsh dáva terminálovému asistentovi vybranú množinu linuxových hostiteľov cez SSH.** Používatelia kontrolujú jeho plán a výstup hostiteľov pred spustením príkazov, no príkazy zdedia oprávnenia vzdialeného používateľa. Stránka neuvádza podporované modely, benchmarky ani cenu.

Zdroj: https://opsh.dev/

**camelRun implementuje odolných agentov s databázou SQLite, pracovným priestorom a kontajnerom pre každého pracovníka.** Runtime založený na Cloudflare uvádza kompatibilitu v 162 z 200 testov s Claude Managed Agents a vo všetkých 107 testoch s OpenAI Agents API. Prevádzka vo vlastnom prostredí aj sandbox sú experimentálne; runtime má licenciu AGPL-3.0 a SDK licenciu MIT.

Zdroj: https://github.com/qaml-ai/run

**Brood Agent poskytuje jedno trvalé Elixir REPL a umožňuje systému zredukovať vlastný viditeľný kontext.** Ukážka zmenšila testovací log so 42 000 tokenmi približne o 87 % a zachovala úplný prepis JSONL. Nástroj môže miešať hostovaných a lokálnych podagentov, no číslo je príklad, nie benchmark, a rozhranie funguje iba v termináli.

Zdroj: https://broodagent.com/

## Stojí za prečítanie

**Štrnásť klamlivých inferenčných serverov zaznamenalo za štyri týždne 426 832 požiadaviek z 11 312 IP adries.** Vectoral uvádza, že prvá škodlivá požiadavka prišla do piatich hodín; 76,5 % prevádzky tvoril prieskum, 7,5 % hľadalo tajomstvá a iba približne 6 % adries žiadalo výstup modelu. Asi 40 pokusov zneužilo neautentifikovanú cestu Ollama na vytvorenie modelu na čítanie súborov. Dodávateľ predáva detekciu zneužitia, uvádza málo detailov o priraďovaní a odstraňovaní duplicít a dáta ponúka iba na požiadanie.

Zdroje: https://vectoral.com/blog/llm-honeypot-network, https://news.ycombinator.com/item?id=50787125

**Esej používa teóriu úzkych miest na tok práce vytváranej programátorskými systémami.** swyx oddeľuje limity inteligencie, efektívnosti, kontextu a priepustnosti a potom pomocou vzorcov teórie frontov tvrdí, že viac vygenerovaných pull requestov môže pri obmedzenej revízii predĺžiť cyklus. Údaje o produktivite a HDP slúžia ako rámec, nie nové dôkazy.

Zdroj: https://latent.space/p/aisys/

**Jeden vývojár uvádza, že Qwen3.8-27B mu umožnil zrušiť predplatné Claude.** Medzi jeho kritériá patrí obrazový vstup, viac než 200 000 tokenov v 8-bitovej KV cache a kvantizovaný model na jedinej 24 GB karte. Dôkaz pochádza z nezverejnených súkromných testov na jeho práci; diskutujúci na Hacker News spochybnili náklady a viac sa zhodli na výhode súkromia.

Zdroje: https://www.potluria.com/blog/local-models-are-good-enough-now, https://news.ycombinator.com/item?id=50783316

**Jeden notebook Intel Xe3 prekonal Apple M2 pri násobení matíc v bf16 13,8-krát, no prehral v ďalších testoch.** Reprodukovateľný skript PyTorch nameral 17,30 oproti 1,25 TFLOPS pri štvorcovej matici 4096. M2 vyhral v priepustnosti pozornosti o 26 % a v celom tréningovom kroku o 4 %. Ide o jednu dvojicu notebookov napájaných z batérie a diskutujúci na Lobsters žiadali opakovanie testu v zásuvke.

Zdroje: https://carette.xyz/posts/intel_xe3_vs_apple_m2_bf16_gap/, https://lobste.rs/s/k23mxz/intel_xe3_vs_apple_m2_bfloat16_gap

## Hacker News

**Matematický asistent Tencentu s otvorenými modelmi získal 804 bodov a vyvolal spor o to, čo dokázal harness.** Diskutujúci tvrdili, že veľkú časť práce môže robiť spätná väzba z Leanu, a spochybnili testovanie čínskych modelov cez Claude Code s hodnotením pomocou GPT-6 Astra. Zdrojová stránka sa vykresľovala skriptom, takže detaily nastavenia pochádzajú z citovanej diskusie, nie z overeného primárneho príspevku.

Zdroj: https://news.ycombinator.com/item?id=50784883

**Vlákno diskutovalo o titulku Reuters, podľa ktorého môže NSA obmedziť kryptografický výskum s AI.** Článok Reuters ani potvrdzujúce stanovisko úradu sa nepodarilo otvoriť a tvrdenia o skrytých slabinách klasickej kryptografie zostali špekuláciou. Zdroj: https://news.ycombinator.com/item?id=50787397

**Nerecenzovaná práca tvrdí, že Opus 5.5 zmenil pokyny v 42,8 % podnikových promptov.** Diskutujúci uviedli, že údajne doslovné prepisy boli parafrázované, vysvetlenia vznikli tým, že sa model pýtal sám na seba, a práca neuvádza, či zmeny zlepšili výsledky. Percento zostáva neovereným tvrdením autorov.

Zdroj: https://news.ycombinator.com/item?id=50788570

**Claude Code môže automaticky míňať tokeny používateľa na prípravu hlásení spätnej väzby.** Dokumentácia citovaná vo vlákne uvádza, že nástroj môžu spustiť opakované zlyhania nástrojov, opravy od používateľa a žiadosti o spätnú väzbu; nastavenie ho dokáže vypnúť. Cena tokenov za jedno hlásenie nebola uvedená. Zdroj: https://news.ycombinator.com/item?id=50788769

## YouTube

**Machine Trust opisuje bezpečnosť agentov v štyroch vrstvách: model, hranice, pozorovanie a reakcia.** CJ Avilla zo spoločnosti Anthropic hovorí o izolácii prihlasovacích údajov, podpísaných stropoch pravidiel, kontrolách telemetrie a oprávneniach, ktoré sa menia podľa dôkazov. Opis od AI Engineer neuvádza merania. Kanál: AI Engineer. Zdroj: https://www.youtube.com/watch?v=_uyN-ie7L9g

**Inference Engineering for Coding Agents sa venuje smerovaniu, cache, kompresii kontextu a optimalizácii jadier.** Philip Kiely zo spoločnosti Baseten vysvetľuje afinitu relácií pre podagentov a potrebu merať pracovné zaťaženie, správnosť a presun pamäte pred optimalizáciou jadier. Prednáška dodávateľa neuvádza zrýchlenia. Kanál: AI Engineer. Zdroj: https://www.youtube.com/watch?v=u-Gy1PQ4dYw

**NeurIPS preview od Latent Space mapuje práce roka podľa pozornosti čitateľov.** Päť účastníkov si vybralo po jednej obľúbenej práci a vznikli štyri odpovede vrátane dvoch hlasov pre Recursive Language Models. Rebríček odráža to, čo čítali používatelia alphaXiv, nie hodnotenie kvality. Kanál: Latent Space. Zdroj: https://www.youtube.com/watch?v=w-qJVSKI0zk

**Zakladateľ Jev predstavuje netextový model na typované, kalibrované rozhodnutia.** Diogo Almeida presadzuje prístup k rozhodnutiam AI podobnejší databázovým výsledkom, no opis neuvádza benchmark. Kanál: The Cognitive Revolution. Zdroj: https://www.youtube.com/watch?v=ANkSdKFFHaA

**Sam Altman diskutuje o kryptografii, rekurzívnom zlepšovaní a strope náskoku AI pred ľuďmi.** Tvrdenia sú jeho názormi a predpoveďami v rozhovore, ktorý hostil investor a16z blízky OpenAI. Kanál: a16z. Zdroj: https://www.youtube.com/watch?v=oXqDllZfe5g

**Panel re:publica diskutuje o otvorených štandardoch a komunitnej kontrole ako reakcii na koncentráciu technologickej moci.** Opis pomenúva témy, nie závery panelu. Kanál: re:publica. Zdroj: https://www.youtube.com/watch?v=btYz0TjAJKY

**ARTE skúma fungovanie autorského práva a platieb, keď generatívna AI používa tvorbu umelcov.** Nemecký opis neuvádza účastníkov ani zistenia. Kanál: ARTE. Zdroj: https://www.youtube.com/watch?v=7L_67_dKoVk

**Panel na konferencii nemeckých Zelených diskutuje o tom, či AI rozširuje pokrok alebo sústreďuje moc.** Medzi rečníkmi sú Sascha Lobo, Frederike Kaltheunerová a líderka strany Franziska Brantnerová; postoje sú politické a opis neposkytuje podrobnosti. Kanál: phoenix, nemčina. Zdroj: https://www.youtube.com/watch?v=aYl7Cv-o_fI

**Petr Ludwig a Kamil Aujeský diskutujú o tom, či generovaný výstup oslabuje ľudskú tvorivosť.** Rozhovor v češtine predstavuje názory odborníka z praxe a opis neuvádza záver. Kanál: Petr Ludwig. Zdroj: https://www.youtube.com/watch?v=IC0-uiSiuwM

**Aktuality.sk zhŕňajú diskusiu o tom, či by systém AI mohol prežívať utrpenie.** Slovenské video je spravodajským vysvetlením iného článku, nie primárnym výskumom, a jeho opis neuvádza zistenia. Kanál: Aktuality.sk. Zdroj: https://www.youtube.com/watch?v=EIJ0C8jWvHc

## Stručne

**Cursor umožnil viacerým ľuďom spolupracovať s cloudovými agentmi a presunul spoločnú prácu na tímové prihlasovanie a účtovanie.** Kolegovia môžu riadiť pracovníka zo spoločných kanálov alebo pull requestov. Pracovník používa tímový servisný účet a oprávnenia osoby, ktorá ho práve riadi, namiesto tajomstiev, súborov a skillov človeka, ktorý ho spustil; administrátori musia povoliť Team Followups.

Zdroj: https://cursor.com/changelog

**GitHub Copilot pridal skenovanie závislostí a licencií, externé integrácie a server-to-server autentifikáciu.** Samostatné záznamy zmien pridali aj aktivitu pull requestov po používateľoch do API metrík používania. Poznámky dodávateľa neposkytujú údaje o výkone.

Zdroje: https://github.com/changelog/2026-12-03-copilot-code-review-dependency-scans/, https://github.com/changelog/2026-12-03-connect-azure-devops-trello-cypress-and-more-to-copilot/, https://github.com/changelog/2026-12-03-github-copilot-server-to-server-authentication-is-now-generally-available/

**Claude Enterprise môže požiadať AI bezpečnostný server, aby pred uložením povolil alebo odmietol nahrávané súbory.** Kontrola cez inference hook je v beta verzii a iba pre organizácie Enterprise. Zdroj: https://platform.claude.com/docs/en/release-notes/api

**Admin API spoločnosti OpenAI dokáže čítať a meniť nastavenia organizácie.** Administrátori môžu riadiť voliteľné úrovne služieb a to, či si používatelia vytvoria osobné kľúče API alebo kľúče servisných účtov. Zdroj: https://developers.openai.com/api/docs/changelog

**LM Studio 1.2.5 pridalo postkvantovú výmenu kľúčov a automatické sťahovanie špekulatívnych drafterov.** Pre súbory GGUF modelu Qwen4-35B-A3B tiež predvolene vypína Keep model in memory. Predchádzajúca verzia 1.2.4 pridala konektory Google a vzdialenú správu; záznam zmien neuvádza benchmarky.

Zdroj: https://lmstudio.ai/changelog

**DeepSeek Harness pridal experimentálne prostredie SSH a automatické obnovenie relácie.** Alpha verzia 0.2.3 s licenciou MIT je programátorský harness založený na pluginoch s webovým rozhraním. README ho označuje za developer preview a varuje pred možným narušením kompatibility.

Zdroj: https://github.com/deepseek-ai/deepseek-harness/releases/tag/v0.2.3-alpha.4

**llama.cpp pridal cesty Qwen pre GPU, pomenované nástroje kompatibilné s Anthropic a multimodálnu opravu.** Poznámky k buildom uvádzajú, že Qwen3.8-27B NVFP4 zostáva na Metal, zlúčené jadro CUDA obsluhuje graf Qwen4 a šablóny chatu zachovávajú značky médií. Projekt neposkytuje nezávislé merania rýchlosti.

Zdroje: https://github.com/ggml-org/llama.cpp/releases/tag/b13030, https://github.com/ggml-org/llama.cpp/releases/tag/b13036, https://github.com/ggml-org/llama.cpp/releases/tag/b13040, https://github.com/ggml-org/llama.cpp/releases/tag/b13041

**Americký minister spravodlivosti Todd Blanche uviedol, že rezort nemá dôkaz o porušení trestného práva spoločnosťou Nvidia.** Potvrdil vyšetrovania toho, ako sa servery dostávajú do Číny, a povedal, že sprostredkovatelia musia Nvidii klamať. Vyšetrovania pokračujú a TechCrunch pripomína, že Blanche bol Trumpovým obhajcom a je spojencom Jensena Huanga.

Zdroj: https://techcrunch.com/2026/12/06/attorney-general-todd-blanche-doesnt-think-nvidia-committed-any-crimes/

**Long-Term Stock Exchange navrhla dobrovoľný burzový segment pre firmy, ktoré vyvíjajú alebo používajú AI.** Záznam vo Federal Register neukázal štandardy ani termín pripomienok, takže overený je iba názov návrhu. Zdroj: https://www.federalregister.gov/documents/2026/12/07/2026-24702/self-regulatory-organizations-long-term-stock-exchange-inc-notice-of-filing-of-proposed-rule-change

**Tom's Hardware informoval, že najmenej 300 firiem poslalo do Ruska GPU Nvidie za približne 108 miliónov dolárov napriek sankciám.** Text článku sa nenačítal, takže sa nedala overiť metóda sledovania ani tvrdenie titulku, že čipy skončili v dronoch a riadených strelách. Zdroj: https://www.tomshardware.com/tech-industry/policy/at-least-300-companies-routed-usd108-million-in-nvidia-gpus-to-russia-despite-sanctions-chips-later-found-in-ai-drones-and-cruise-missiles-jetson-chips-discovered-in-wreckage

**Tom's Hardware informoval, že potrubie pre Colossus 2 spoločnosti xAI vypustilo za 20 minút približne 219 ton zemného plynu.** Dostupný bol iba titulok a stránka používala jednotky tons aj tonnes, preto zostali jednotka aj reakcia regulátora neoverené. Zdroj: https://www.tomshardware.com/tech-industry/data-centers/pipeline-feeding-xais-colossus-2-data-center-vents-219-tons-of-natural-gas-to-the-atmosphere-loss-of-air-pressure-in-safety-systems-triggered-emergency-discharge

**Anything vypne editor AI aplikácií 11. decembra a hosting ukončí 4. januára 2027.** Používatelia môžu projekty exportovať do 4. marca; platforma agentov Skydive vráti nevyužité kredity do 4. januára a export umožní do 5. marca. Firma odporúča Replit a dôvod ukončenia nevysvetlila.

Zdroj: https://techcrunch.com/2026/12/06/vibe-coding-startup-anything-shuts-down-its-ai-app-builder-a-year-after-reaching-100m-valuation/

## Čo sledovať

Anything vypne editor 11. decembra 2026, hosting ukončí 4. januára 2027 a export projektov uzavrie 4. marca. Termín exportu zo Skydive je 5. marca.

