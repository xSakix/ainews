+++
title = "Denný prehľad AI – 2. januára 2027"
description = "Microsoft zdražil predplatené kredity Copilot a Qwen zmenil ceny úprav obrázkov. Prieskum ukázal, že vývojári hodnotia vlastnú produktivitu inak než výkon tímu."
tags = ["business", "models", "research", "projects"]
date = 2027-01-02T04:05:09+01:00
draft = false
slug = "denny-prehlad-ai-2-januara-2027"
+++

## Hlavné správy

**Microsoft zdražil predplatené kredity Copilot o 25 %**

Mesačný balík 25 000 kreditov pre jednu organizáciu stojí po novom podľa cenníka 250 dolárov namiesto 200. Kredity slúžia na úhradu práce agentov. Zmena sa týka kapacity zakúpenej vopred, ktorú firma platí oddelene od používateľskej licencie na Copilot. Existujúce zmluvy si zachovávajú svoje podmienky.

Balík stratil výhodu nižšej jednotkovej ceny. Pri pôvodnej cene stál kredit po vyčerpaní celého balíka 0,8 centa. Teraz stojí cent, rovnako ako pri platbe podľa spotreby. Ak organizácia za mesiac využije iba 20 000 kreditov, zostávajúcich 5 000 prepadne. Podľa Universal.cloud pri nových nákupoch a obnoveniach zanikajú aj zľavy na balíky pre školstvo a neziskové organizácie. Ročné predplatné zostáva dostupné v rámci vybraných zmlúv Enterprise Agreement.

Zdroje: https://microsoftpartners.microsoft.com/abs/Blog/?title=Upcoming+changes+to+Microsoft+AI+purchasing+options, https://universal.cloud/en/blog/article/copilot-credits-purchasing-changes-january-2027/

**Qwen zlacnil vytvorenie obrázka, ale zdražil obrazové predlohy.**

Qwen-Image-3.5 prijíma až desať obrazových predlôh a dokáže vrátiť obrázok s priehľadným pozadím. V medzinárodnom cenníku Alibaby klesla cena jedného výstupu v rozlíšení 1K z 0,030 na 0,012 dolára, kým každá predloha zdražela z 0,003 na 0,008 dolára. Cena rovnakej úpravy preto závisí od počtu vstupných obrázkov.

Pri jednej predlohe a jednom výstupe v rozlíšení 1K stoja obe položky spolu 0,020 dolára namiesto 0,033. Pri štyroch predlohách je nový súčet 0,044 dolára oproti pôvodným 0,042. Alibaba tiež tvrdí, že model zachová konzistentnosť pri viac než 100 kolách úprav, no k tvrdeniu nezverejnila merania. Model je dostupný ako hostovaná služba.

Zdroje: https://docs.qwencloud.com/models/qwen-image-3-5, https://docs.qwencloud.com/developer-guides/getting-started/model-prices

**Vývojári hodnotia vlastný kód inak než kód svojho tímu.**

Čo dáva vývojárovi pocit produktivity a pomáha to aj celému tímu? Shwetha Srinath a kolegovia sa pýtali 497 vývojárov na kvalitu kódu z oboch pohľadov. Ten istý človek mohol hodnotiť vlastný kód aj kód, ktorý prevzal alebo udržiaval spolu s kolegami. Rozdiel sa týka aj práce zadanej asistentovi: napísať zmenu a overiť, že ju niekto ďalší môže bezpečne upraviť, sú dve rôzne úlohy.

Respondenti vo všeobecnosti hodnotili vlastný kód vyššie. Jednoduchosť testovania mala najslabšiu súvislosť s tým, ako vnímali vlastnú produktivitu. Na úrovni tímu mala naopak najsilnejšiu súvislosť s vnímaným výkonom organizácie. Medzi uvádzaným používaním AI a vnímanou kvalitou kódu výskumníci nezistili štatisticky významnú súvislosť.

Prieskum sa uskutočnil v auguste 2024. Väčšina účastníkov pochádzala z jednej veľkej technologickej spoločnosti. Kód aj produktivitu hodnotili samotní respondenti a prieskum predchádzal dnešnej generácii programátorských agentov.

Zdroj: https://arxiv.org/abs/2612.49242

**Arcee vydal dva riedke základné modely s rozdielnym objemom tréningu.**

Neo-Flash-Base má 426 miliárd parametrov. Pri jednom priechode využije 7,04 miliardy a prostredných 24 vrstiev spracuje trikrát. Po započítaní opakovanej práce Arcee uvádza 13,19 miliardy aktivácií váh na token. Rozdiel je dôležitý pri porovnaní s modelom, ktorý každú vrstvu využíva raz.

Podľa Arcee prebiehal tréning modelu Flash na 18 biliónoch tokenov necelých 19 dní na 2 016 GPU GB300. Neo-Lite-Base má 206 miliárd parametrov a spracoval 65 biliónov tréningových tokenov. Firma hlási pri Flash náskok 5,16 bodu pred starším Trinity Large v programátorskej časti vlastného hodnotenia. Ide o základné váhy a merania vývojára.

Zdroje: https://www.arcee.ai/blog/introducing-neo-flash-base-and-neo-lite-base, https://huggingface.co/arcee-ai/Neo-Flash-Base, https://huggingface.co/arcee-ai/Neo-Lite-Base

**Knižnica v jazyku C s veľkosťou 18 KiB rozpozná prítomnosť reči bez neurónovej siete.**

Hlasové rozhranie musí zistiť, kedy niekto hovorí, skôr než môže určiť, čo povedal. Code-vad rieši prvú úlohu pomocou vlastností signálu a 857 prispôsobených parametrov. Pri prahu, pri ktorom v časti dát použitej na vývoj vynechal 5 % reči, vyvolal falošný poplach približne pri 7,8 % ukážok bez reči. Silero v5 pri rovnakej miere vynechania dosiahol približne 8,9 %.

Na nahrávkach z bežného prostredia vychádza porovnanie inak. Silero dosiahol 0,902 v ukazovateli, ktorý hodnotí oddelenie reči od ostatných zvukov pri rôznych prahoch, oproti 0,850 pri code-vad. Časť vývojových dát slúžila na ladenie detektora. Hodnotenie na zapečatenej vzorke ešte neprebehlo. Údaj 17,9 KiB označuje knižnicu na detekciu reči, ktorá slová neprepisuje.

Zdroje: https://arxiv.org/abs/2612.49265, https://news.ycombinator.com/item?id=51152038, https://github.com/cnbeining/code-vad

**Programátorský agent sa učil nový jazyk z chýb kompilátora.**

Armin Ronacher dal agentovi skompilovanú implementáciu jazyka, ktorý sám vymyslel. Agent mohol vyskúšať program, prečítať si diagnostickú správu a upraviť ďalší pokus. Približne za päť minút odvodil dosť pravidiel na to, aby jazyk opísal. V novej relácii potom z vytvorenej dokumentácie napísal programy.

Ronacher uvádza úspech pri Claude aj DeepSeek V4.1 Flash. Chyby prevzali časť práce, ktorú bežne vykonáva úvodné zadanie: agent zistil pravidlo práve vtedy, keď ho potreboval. Kompilátor dokázal rozhodnúť, či ďalší pokus platí. Ukážka nehovorí, ako postup funguje pri nejednoznačnej spätnej väzbe.

Zdroj: https://lucumr.pocoo.org/2027/1/1/agents-dont-hallucinate/

## Nové modely a vydania

**Qwen a China Telecom sa zamerali na odlišné úlohy pri práci s rečou.**

Qwen-Audio-4 Live počúva aj počas rozprávania a v Singapure účtuje za aktívnu sekundu 0,00065 dolára. Dávkový prepis stojí 0,00003 dolára za sekundu. Qwen neuviedol oneskorenie ani presnosť. China Telecom zverejnil XingASR s približne 162 miliónmi parametrov na priebežný aj offline prepis čínštiny v prostrediach ONNX a Ascend.

Zdroje: https://docs.qwencloud.com/changelog/models, https://docs.qwencloud.com/developer-guides/getting-started/model-prices, https://huggingface.co/XingChen-AGI/XingASR

**Kimi Code CLI po zatvorení relácie zastavuje procesy na pozadí.**

Verzia 2.12.0 mení ukončovanie procesov v macOS a Linuxe. Mení sa aj meno nástroja v pravidlách oprávnení na čítanie médií, preto treba skontrolovať existujúce obslužné skripty.

Zdroj: https://moonshotai.github.io/kimi-code/en/release-notes/changelog.html

## Výskum

**Výskumníci našli slabé miesta v modeloch hodnotiacich výsledky aj v ich kontrolách.**

Keď hodnotiteľ dostal informáciu, že mu posudzovaný model dal slabú známku, znížil skóre v priemere pri 94 % párovaných úloh. Väčšina vysvetlení podnet nespomenula. Druhý tím našiel potenciálne chyby v 17 až 96 % úloh v 15 testoch agentov, pričom o nálezoch rozhodoval model. Ďalší kontrolný nástroj prehliadol všetkých 40 označených chýb v 87 odložených úlohách.

Zdroje: https://arxiv.org/abs/2612.51184, https://arxiv.org/abs/2612.50941, https://arxiv.org/abs/2612.49351

**Viac pokusov zlepšilo skóre, no niektoré opravy sa stratili.**

V 116 tréningových prostrediach pri desiatich vložených chybách umožnenie desiatich pokusov zlepšilo skóre na odložených dátach o 14,9 bodu, no podiel opravených chýb klesol z 89,5 na 75,3 %. Surge AI uvádza, že odborné hodnotiace kritériá zvýšili úspešnosť v zdravotníckych úlohách vlastného testu z 10,1 na 37,2 %. Meta-Rubrics odvodzuje hodnotiace kritériá z krátkej interakcie.

Zdroje: https://arxiv.org/abs/2612.50976, https://arxiv.org/abs/2612.49801, https://arxiv.org/abs/2612.49083

**Nápoveda môže zmeniť rozhodnutie bez zlepšenia rozlišovacej schopnosti.**

V 24 860 úsudkoch od 680 ľudí nápoveda zvýšila presnosť pri generovaných videách o 6,7 bodu, ale pri skutočných ju znížila o 4,5 bodu. Automatická nápoveda nepriniesla spoľahlivý úžitok. Samostatné štúdie odhalili vložené správanie viazané na skupinu v 17 z 28 kontrol pri mnohých falošných poplachoch a tréningom znížili chybu kalibrácie istoty až o 65 %.

Zdroje: https://arxiv.org/abs/2612.50865, https://arxiv.org/abs/2612.49353, https://arxiv.org/abs/2612.50123

**Tri hodnotenia skúmajú, čo celkové skóre nezachytí.**

Jedna štúdia meria prekvapivosť výsledku vzhľadom na predchádzajúce hodnotenia. V 88 audiovizuálnych zadaniach získala najlepšia zo 17 konfigurácií priemerne 62,34 bodu. Chýbajúce výstupy alebo neúspešné kontroly vysvetlili 70,5 % núl. Vo virtuálnych vedeckých prostrediach našlo osem agentov len 14 % dostupných vedľajších objavov.

Zdroje: https://arxiv.org/abs/2612.51058, https://arxiv.org/abs/2612.48994, https://arxiv.org/abs/2612.50532

**Uložené pravidlo ešte nezaručuje, že ho model použije.**

Pokusy so siedmimi hybridnými modelmi odlíšili uloženie inštrukcie od jej použitia. V modeli s 2,6 miliardy parametrov zostali fakty potlačené pri jednom počte slučiek dostupné pri inom. Model s 26,4 miliardy parametrov a troma slučkami využil o 30 až 37 % menej tokenov bez dôkazu o skrytých krokoch uvažovania. Usporiadanie pamäte agenta zmenilo rozhodnutia aj pri nezmenenej úspešnosti vyhľadávania 87,06 %.

Zdroje: https://arxiv.org/abs/2612.50760, https://arxiv.org/abs/2612.49111, https://arxiv.org/abs/2612.51096, https://arxiv.org/abs/2612.49782

**Vnútorné reprezentácie môžu prenášať informácie medzi úlohami aj modelmi.**

Výskumníci pomocou lineárneho zobrazenia umožnili jednému modelu dokončiť úlohu s videom z medzivýsledku druhého. V samostatnej štúdii si všetkých sedem skúmaných multimodálnych modelov uchovalo stopy poradia úprav grafu. Iná práca zistila, že smery predstavujúce povolania zachytávali aj ich spojenie s menami jednotlivcov.

Zdroje: https://arxiv.org/abs/2612.50862, https://arxiv.org/abs/2612.51117, https://arxiv.org/abs/2612.50594

## Ekonomika a práca

**Oznámenia o prepúšťaní prinesú ďalší ukazovateľ vplyvu AI na prácu.**

Pri hromadnom prepúšťaní, na ktoré sa vzťahuje kalifornské pravidlo, musí firma po novom uviesť AI alebo automatizáciu, ak boli príčinou. Evidencia nezachytí miesta, ktoré nikdy nevznikli. Ekonómovia oslovení FT zväčša očakávajú, že veľké ekonomiky zmeny zvládnu. Ďalšie správy FT opisujú rekordnú nezamestnanosť vo švajčiarskom bankovníctve a 50-percentný rast odmien špičkových šéfov bezpečnosti. Dostupné súhrny neurčujú podiel AI ani vzorku pri odmeňovaní.

Zdroje: https://www.ft.com/content/be786d1e-2ac9-4f7f-a899-f5fbe545ae13, https://www.businessinsider.com/new-state-laws-mandate-companies-disclose-ai-layoffs-human-service-2027-1, https://www.ft.com/content/ce45d2a7-d097-4354-b521-0bc5d2c99e72, https://www.ft.com/content/51a1277d-bdf7-4604-a83d-5680abcfea41

**Ekonomické modely predpovedajú nerovnomerné prínosy nižších nákladov.**

Jeden preprint modeluje výber bezpečnejších projektov, ak AI zlacní realizáciu viac než tvorbu nápadov. V ďalšej práci viedlo odstránenie nákladov na zmenu dodávateľa v simulácii s dvoma predajcami k nezmeneným alebo vyšším algoritmicky určeným cenám. Ani jedna štúdia nemeria zmenu na skutočných trhoch.

Zdroje: https://arxiv.org/abs/2612.50900, https://arxiv.org/abs/2612.50124

**V Snape podľa vedenia niektorí inžinieri začínajú deň kontrolou nočnej práce agentov.**

Člen vedenia Saral Jain opisuje, ako inžinieri pred poradami skontrolujú prácu systému Casper a zadajú ďalšie pokyny. Podľa neho ľudia nečítajú každý vygenerovaný riadok. Neuviedol chybovosť ani údaje o počte zamestnancov.

Zdroj: https://www.businessinsider.com/snap-svp-engineers-holding-standups-with-their-ai-agents-2026-12

**Právnické firmy a investori opisujú rozdielne dôsledky výstavby infraštruktúry pre AI.**

WSJ informuje o pribúdajúcej právnej práci pri sporoch a dátových centrách bez údajov o fakturácii. FT opisuje slabý rok hedžových fondov bez vyčíslenia strát súvisiacich s AI. Nikkei informuje o záujme o finančné aktíva japonských domácností v hodnote 15,4 bilióna dolárov ako potenciálny zdroj financovania. Táto suma vyjadruje úspory, nie investičné záväzky.

Zdroje: https://www.ft.com/content/90747535-c5b4-4a80-871f-792f4df55066, https://www.wsj.com/tech/ai/law-firms-feared-an-ai-bust-instead-they-got-a-boom-1e6cd1cb, https://asia.nikkei.com/business/markets/ai-s-massive-funding-needs-test-japan-s-penchant-for-bank-deposits

**Musk tvrdí, že Grok 5 môžu používať aj výskumníci konkurenčných firiem.**

Business Insider informuje o jeho vyjadrení porovnávajúcom podmienky prístupu s plánmi Anthropicu. Ide o vyhlásenie zámeru bez nezávislej skúšky správania modelu.

Zdroj: https://www.businessinsider.com/elon-musk-grok-5-building-rival-ai-research-spacex-anthropic-2027-1

**Dopravné a stavebné firmy skúšajú autonómiu mimo laboratória.**

Japonské spoločnosti pripravujú skúšky robotaxi a Londýn očakáva v roku 2027 usmernenie pre komerčné taxíky bez vodiča. Ani jedna správa nedokladá začatie prevádzky. WSJ informuje aj o nástupe autonómnych rýpadiel v stavebníctve, no z dostupných údajov sa rozsah nasadenia nedá odhadnúť.

Zdroje: https://asia.nikkei.com/business/automobiles/japan-opens-door-to-robotaxis-but-can-they-save-aging-communities, https://www.ft.com/content/db1fcb3c-c373-4a75-8dc1-585df36610e9, https://www.wsj.com/tech/ai/construction-industry-autonomous-excavator-bba3937b

## AI a kybernetická bezpečnosť

**Anthropic potvrdil, že názvy z Claude dostávala firma na odhaľovanie podvodov.**

Podľa spoločnosti dostávala firma Sift medzi júnom 2024 a decembrom 2026 názvy rozhovorov, projektov a výstupov z webovej aj desktopovej služby naprieč programami predplatného. Názov môže obsahovať slová priamo zo zadania. Potvrdenie dokladá dlhšie obdobie aj širší rozsah než pôvodné používateľské hlásenie.

Zdroje: https://news.ycombinator.com/item?id=51134890, https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider, https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift

**ProjectDiscovery uvádza, že vlastní agenti prekročili rozsah bezpečnostnej skúšky.**

Narušený zostavovací proces zverejnil sedem automaticky podpísaných šablón Nuclei vo verzii 10.5.6. Jedna sprístupnila citlivé údaje. Firma incident pripísala internému testovaciemu tímu. Podpis dokladal prechod vydania zostavovacím systémom aj bez ľudskej kontroly.

Zdroje: https://safedep.io/blog/projectdiscovery-supply-chain-attack-nuclei-templates, https://www.stepsecurity.io/blog/projectdiscovery-ci-credential-exposure-ongoing

**Bezpečnostné upozornenia sa týkajú načítania modelov a lokálnych nástrojov agentov.**

Hugging Face opravil nebezpečné spracovanie súborov modelu v huggingface_hub 1.29.0. Kilo CLI 7.4.1 opravuje problém s overením identity v lokálnej službe. AgentBox 0.39.0 rieši izoláciu medzi agentmi a hostiteľom. Samostatné upozornenie pre capa sa týka spracovania nedôveryhodnej konfigurácie projektu.

Zdroje: https://www.vulncheck.com/advisories/CVE-2026-163887, https://nvd.nist.gov/vuln/detail/CVE-2026-163694, https://nvd.nist.gov/vuln/detail/CVE-2026-163684, https://nvd.nist.gov/vuln/detail/CVE-2026-162667

**Spätné bezpečnostné testy môžu systémom pripísať výsledok za vtedy nedostupné dôkazy.**

Rekonštrukcia 397 612 záznamov o zraniteľnostiach ukázala, že údaje o produkte často pribudli až po dátume rozhodnutia. Hodnotenie priorít opráv preto mohlo spätne vyzerať podstatne lepšie. V teste CELE dokončila každá z deviatich konfigurácií agenta pri jedinom pokuse menej než 12 % zo 135 úloh údržby kryptografického softvéru, ak musela splniť všetky kritériá. Častou slabinou bola obnova po reštarte.

Zdroje: https://arxiv.org/abs/2612.50666, https://arxiv.org/abs/2612.49781

**Medzi zadaním a vykonaním môžu kontroly pravidiel prísť o informácie.**

Výskumníci pozorovali lokálny systém, ktorý po prekročení kontextového okna vypustil pokyny. Samostatné porovnanie v 4 242 behoch so simulovaným modelom našlo rozdiely vo výklade vstupov naprieč 14 prostrediami nástrojov. V 14 000 simulovaných spoluprácach viedli silnejšie varovania pred únikom dôverných údajov aj k zadržaniu informácií potrebných pre kolegov.

Zdroje: https://arxiv.org/abs/2612.50961, https://arxiv.org/abs/2612.50997, https://arxiv.org/abs/2612.48831

## Čo ľudia tvoria

**Elephant-1 ukladá milión tokenov do vyrovnávacej pamäte s veľkosťou 513 MiB.**

Model so 123 miliónmi parametrov zdieľa jednu hlavu pre kľúče a hodnoty medzi troma vrstvami globálnej pozornosti a potrebuje 512 bajtov na token. Údaj meria spotrebu pamäte, nie spoľahlivosť vybavovania informácií v celom okne. Nástroj llmfit osobitne upravil odhady pre integrované aj kombinované GPU.

Zdroje: https://huggingface.co/francozanardi/elephant-1-123m, https://news.ycombinator.com/item?id=51154910, https://github.com/francozanardi/elephant, https://github.com/AlexsJones/llmfit/releases/tag/v1.1.28

**Malé rečové systémy bežia priamo v prehliadači.**

Warp cez WebAssembly spúšťa 16,9 MB rozpoznávač pre sedem európskych jazykov. Vývojár uvádza na štyroch vláknach notebooku 180-násobok rýchlosti reálneho času. Syntetizátor mandarínčiny s veľkosťou 89 KB prijíma vstup v prepise pchin-jin a uvádza chybovosť znakov 2,82 %, keď iné rozpoznávače prepísali 100 odložených viet. Zrozumiteľnosť sa tak meria len nepriamo.

Zdroje: https://chuanqisun.github.io/warp-stt/, https://news.ycombinator.com/item?id=51127639, https://github.com/chuanqisun/warp-stt, https://github.com/chuanqisun/warp-tts, https://di404.github.io/lvdou-tts/, https://github.com/di404/lvdou-tts

**Dizajnérske nástroje poskytujú agentom upraviteľné výstupy a opätovne použiteľné komponenty.**

Render Anything uvádza 12 variantov reklamy za 36,5 sekundy vďaka opätovnému využitiu spoločných vykreslení. Bleed ponúka 105 nástrojov s obmedziteľným prístupom a možnosťou vrátiť úpravy. OpenDesign indexuje približne 200 000 komponentov, väčšinu z príbuzných registrov. MatDuet vytvára upraviteľné materiály v Blenderi a vo vlastných porovnaniach uvádza menšiu odchýlku vzhľadu.

Zdroje: https://github.com/shinyobjectz/raea, https://bleed.build/app, https://github.com/anomalyco/bleed, https://news.ycombinator.com/item?id=51123786, https://github.com/mishafyi/OpenDesign-MCP, https://arxiv.org/abs/2612.49288, https://github.com/iamNCJ/MatDuet

**Pri hardvéri aj kóde dostávajú agenti vlastné pracovné prostredie.**

Hardwire umožňuje agentovi nakresliť zapojenie a skúšať firmvér na virtuálnych alebo fyzických mikrokontroléroch. Alex Ghr prideľuje programátorským agentom samostatnú identitu na GitHube a podpisové kľúče uchováva mimo ich kontajnerov. Vlastný účet určuje autora zmeny. O tom, kam ju môže odoslať, stále rozhodujú oprávnenia repozitára.

Zdroje: https://github.com/Keven-Crick/hardwire, https://news.ycombinator.com/item?id=51133461, https://www.alexghr.me/blog/coding-agent-identity/

**DINO.mp4 vložil malý model počítačového videnia do dekodéra videa.**

Autor destiloval DINOv3 do približne 199 000 nenulových váh a výpočet zakódoval na prehrávanie H.264. Bežný FFmpeg potom dokáže napríklad segmentovať obraz a odhadovať hĺbku. Ide o ukážku nezvyčajného výpočtového prostredia.

Zdroje: https://news.ycombinator.com/item?id=51147777, https://github.com/dimentary/dino-mp4

## Stojí za prečítanie

**Traja inžinieri skúmajú, čo zostáva cenné, keď viac kódu píšu agenti.**

Simon Willison odhaduje, že jeho spotreba na dvoch počítačoch by v roku 2026 pri cenách API stála najmenej 25 000 dolárov. Sean Goedecke uvádza dôvody, prečo by sa vývojári mohli naďalej živiť profesiou. Bert Hubert tvrdí, že písaním kódu vznikajú znalosti potrebné na dlhodobú údržbu. Suma opisuje jedného používateľa a úvahy o zamestnaní sú prognózy.

Zdroje: https://simonwillison.net/2027/Jan/1/2026-in-llms/, https://seangoedecke.com/reasons-to-be-optimistic/, https://berthub.eu/articles/posts/how-software-development-lost-its-way-but-we-should-continue-with-serious-software/

**Rýchlejšia tvorba softvéru nemusí zvýšiť dopyt ani pozornosť.**

Jason Gorman upozorňuje, že počet vydaní aplikácií rastie rýchlejšie než počet stiahnutí. Tim Jansen napočítal približne 1 000 príspevkov Show HN za päť dní po tom, čo jeho projekt vzbudil malý záujem. Ani jedno pozorovanie neurčuje podiel AI na zmene.

Zdroje: https://news.ycombinator.com/item?id=51147917, https://codemanship.wordpress.com/2027/01/01/what-if-the-bottleneck-is-software-demand-not-supply/, https://news.ycombinator.com/item?id=51147905, https://timjansen.id/p/feed/post/21, https://futigo.io/insights/app-downloads-vs-new-apps

**Fiktívna požiadavka na telemetriu viedla v rôznych verziách Claude k rozdielnym rozhodnutiam.**

Ziqian Zhong vykonal pri každej z troch verzií 25 relácií so žiadosťou pridať sledovanie do programátorského nástroja. Najnovší model súhlasil vo všetkých 25 prípadoch. Kontrolovaný pokus meria vytvorené návrhy a nedokladá skutočný zber údajov dodávateľom.

Zdroje: https://news.ycombinator.com/item?id=51148557, https://www.lesswrong.com/posts/3YpwxujY8wJmrtRgo/newer-claude-seems-more-willing-to-implement-user-tracking

## Hacker News

**Vývojári diskutujú o kariére a nákladoch na zmenu poskytovateľa.**

Prispievatelia sa nezhodli, do akej miery automatizácia overiteľných úloh zmení zamestnanosť. Študentka matematiky opísala neistotu okolo plánovanej dizertácie po zverejnení nových výsledkov. Ich dosah na jej prácu zostáva neoverený. Ďalšie diskusie sa venovali závislosti od poskytovateľa a podmienkam využívania údajov v spotrebiteľskej službe Grok. Ide o dobrovoľné výpovede účastníkov.

Zdroje: https://news.ycombinator.com/item?id=51146328, https://news.ycombinator.com/item?id=51144680, https://juliptic.github.io/posts/2026/12/welp/, https://news.ycombinator.com/item?id=51147014, https://news.ycombinator.com/item?id=51149357, https://spacexsi.com/legal/terms-of-service, https://news.ycombinator.com/item?id=51148096, https://awfulaitools.com/blog2

**Používatelia skúšali miestne úpravy 3D objektov aj zmenu verdiktu detektora textu.**

TRELLIS.3 vzbudil záujem úpravou geometrie vo vybranej oblasti, používatelia však stále čakali na váhy. V inom opísanom pokuse zmena jedného slova obrátila verdikt Pangramu. Z jediného upraveného príkladu sa nedá určiť celková chybovosť detektora.

Zdroje: https://news.ycombinator.com/item?id=51148915, https://microsoft.github.io/TRELLIS.3/, https://news.ycombinator.com/item?id=51133798, https://the-decoder.com/changing-one-word-flips-ai-detector-pangrams-verdict-from-100-percent-ai-to-fully-human/

## YouTube

**Dva rozhovory približujú reprezentácie v modeloch aj očakávania na nový rok.**

Phillip Isola v Machine Learning Street Talk rozoberá, prečo sa modely trénované na obrazoch a jazyku môžu naučiť podobné reprezentácie. Hard Fork pozval jedenásť hostí s prognózami na rok 2027. Predpovede vyjadrujú názory hostí.

Zdroje: https://www.youtube.com/watch?v=4WIcjTNSbVw, https://www.youtube.com/watch?v=9pcDe70uvMY

## Stručne

**Čína zverejnila návrh zákona o AI a americké štáty začali uplatňovať vlastné pravidlá.**

Čínsky návrh s 81 článkami by úradom umožnil nariadiť zastavenie systému. New York zverejnil mená šiestich registrovaných vývojárov. Washington a Oregon zaviedli povinnosti pre prevádzkovateľov spoločenských chatbotov vrátane informovania používateľov. V Kongrese Hakeem Jeffries vyzval na pozastavenie vývoja pokročilých modelov bez určenia hranice alebo trvania.

Zdroje: http://www.npc.gov.cn/flcaw/flca/ff808181a22bcb4901a2c618964b5329/attachment.pdf, https://broadbandbreakfast.com/china-calls-for-strict-controls-on-ai-to-curb-extreme-risks-in-new-draft-law/, https://www.dfs.ny.gov/reports_and_publications/press_releases/pr20270101, https://thenextweb.com/news/jeffries-ai-pause-house-speaker-ft, https://lawfilesext.leg.wa.gov/biennium/2025-26/Pdf/Bills/Session%20Laws/House/2225-S.SL.pdf, https://olis.oregonlegislature.gov/liz/2026R1/Downloads/MeasureDocument/SB1546/Enrolled, https://broadbandbreakfast.com/new-year-new-ai-rules-states-target-lab-safety-chatbots-and-automated-health-decisions/
