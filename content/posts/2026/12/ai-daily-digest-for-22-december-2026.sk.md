+++
title = "Denný prehľad AI – 22. decembra 2026"
description = "Anthropic zmeral, ako často jeho výskumníci dohliadajú na agentov, a vydal dva modely Claude za pôvodné ceny. OpenAI sprístupnila GPT-Ada vybraným partnerom."
tags = ["models", "agents", "business", "research"]
date = 2026-12-22T04:03:49+01:00
draft = false
slug = "denny-prehlad-ai-22-decembra-2026"
+++

## Hlavné správy

**Podľa Anthropicu už agenti samostatne spracúvajú približne polovicu výskumnej práce pod dohľadom ľudí.**

Vo februári pripadalo menej než 1 % práce v indexe firmy na úlohy, pri ktorých človek určí cieľ, dohliada na agenta a schváli výsledok. Koncom novembra to bola približne polovica. Index zahŕňa 542 oblastí výskumnej práce. Ani jedna podľa kritérií firmy nefungovala úplne autonómne.

Ak Anthropic ocení využívanie agentov podľa verejného cenníka API, medián na výskumníka od januára stúpol približne stonásobne. Podľa toho, ako ocení interné modely, vychádza nárast na 60- až 350-násobok. Pri triedení práce pomáhal samotný Claude. Z odhadu výdavkov ani z objemu kódu sa hodnota výskumu určiť nedá.

Zdroj: https://www.anthropic.com/research/ai-changing-ai-research

**Odpor proti dátovým centrám v USA zachytávajú dve rozdielne merania.**

Ars Technica po voľbách skúmala, ako sa nesúhlas voličov premietol do zrušených či upravených projektov. Heatmap tento rok napočítal po miestnych protestoch zrušené investície v plánovanej hodnote najmenej 260 miliárd dolárov. Asi polovica pripadla na štvrťrok končiaci sa v septembri. Ide o zámery developerov, ktorí tieto sumy ešte nevynaložili.

SemiAnalysis si v septembri položila užšiu otázku. Z približne 20 GW plánovaných na území obcí s obmedzeniami podľa nej miestne moratóriá skutočne oddialili 1 525 MW. Merala kapacitu a termín výstavby. Stiahnutý projekt a posunutý termín spustenia zanechajú v štatistikách rozdielne stopy.

Zdroje: https://arstechnica.com/tech-policy/2026/12/the-answer-is-no-what-comes-next-after-americans-voted-against-data-centers/, https://heatmap.news/daily/260-billion-data-center-opposition, https://newsletter.semianalysis.com/p/everyone-says-datacenter-moratoriums

**Anthropic pri Opus 5.6 a Sonnet 5.6 ponechal ceny a zmenil pravidlá spracovania požiadaviek.**

Opus stojí 4 doláre za milión vstupných tokenov a 20 za milión výstupných. Pri Sonnete sú to 2 a 10 dolárov. Sonnet sa stal predvoleným modelom bezplatného programu. Na FrontierCode 2.0 firma uvádza 57,6 % pre Opus a 52,1 % pre Sonnet. Predchádzajúci Opus dosiahol 47,3 %. Hodnotenie vykonal dodávateľ.

Aplikácie, ktoré výslovne vypnú uvažovanie, teraz dostanú chybu. Niektoré výskumné požiadavky klasifikátory presmerujú na staršie modely. Anthropic pripúšťa aj chybné zásahy. Vývojár tak pri porovnávaní odpovedí musí zohľadniť novú verziu aj to, ktorý model požiadavku skutočne dostal.

Zdroje: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6, https://platform.claude.com/docs/en/release-notes/overview, https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/, https://news.ycombinator.com/item?id=50999499, https://simonwillison.net/2026/Dec/21/claude-5-6/, https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions, https://news.ycombinator.com/item?id=50995718

**OpenAI sprístupnila GPT-Ada vybraným partnerom cez program Voyager.**

Medzi prvých používateľov patria AMD a Shopify. OpenAI udeľuje prístup na konkrétne účely a cenu nezverejnila. Podľa firmy pri najvyššej úrovni úsilia splnilo tri technické kritériá 90 % návrhov jadra RISC-V. Úspešné návrhy mali v priemere päťnásobnú odhadovanú priepustnosť oproti referenčnému jadru.

V druhom pokuse vzrástla priepustnosť modelu používaného v Codexe o viac než 30 %. Suma v dolároch pri tomto výsledku vyjadruje odhad hardvérových nákladov na obsluhu rovnakej prevádzky. Zo zmeny priepustnosti sa cena služby pre zákazníka Voyageru určiť nedá.

Zdroje: https://openai.com/index/voyager, https://openai.com/index/next-generation-game-development, https://techcrunch.com/2026/12/21/openai-wants-partners-for-gpt-ada-a-powerful-unreleased-ai-model/, https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/, https://news.ycombinator.com/item?id=50990681, https://openai.com/index/voyager/

**Hypura spustila 33,6 GB model Qwen na Macu s 24 GB pamäte.**

Program ponecháva často používané tenzory na GPU a vybraných expertov načítava z SSD. Pri meraní na M4 Pro mal autor asi 25 vrstiev na GPU a 15 načítaval z disku. Model so zmesou expertov tak dokáže generovať text aj vtedy, keď celý súbor presahuje kapacitu fyzickej pamäte.

Tabuľka uvádza 10,6 až 19,1 vygenerovaného tokenu za sekundu. Inde v dokumentácii sú odlišné hodnoty. Všetky merania pochádzajú z jedného počítača vývojára. Rýchlosť spracovania vstupu sa meria osobitne a nehovorí, ako rýchlo čitateľ uvidí pribúdať odpoveď.

Zdroje: https://github.com/lschaffer/hypura, https://news.ycombinator.com/item?id=50975333

**Podľa záznamu vLLM si osem GPU pomaly vymieňalo dáta. Jedna karta však prišla neskoro.**

Pri meraní gpt-oss-120b na AMD MI355X videli inžinieri medzi účastníkmi spoločnej operácie odstup 7,81 ms. Samotný prenos dát mal trvať približne 0,16 až 0,26 ms. Karty, ktoré prišli skôr, strávili väčšinu času čakaním.

Po výmene príslušných výpočtových jadier klesol rozdiel v skúmanej iterácii na 0,017 ms. Odstránením súbežnej záťaže na hostiteľskom počítači zvlášť zmizli prestoje 130 až 160 ms. Následné ladenie maticových operácií expertov zvýšilo priepustnosť v geometrickom priemere o 63 % pri prevahe generovania a o 48 % pri prevahe spracovania vstupu. Porovnania pochádzajú z jedného uzla s ôsmimi GPU a jedného modelu.

Zdroj: https://vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce

## Nové modely a vydania

**Mistral otvoril skúšobný prístup k zvukovým modelom Voxtral 3.1.** Dve služby na prepis nahrávok podporujú 54 jazykov za 0,0035 alebo 0,004 dolára za minútu. Prepis v reálnom čase stojí 0,008 dolára za minútu. Syntéza reči podporuje 39 jazykov. Firma nezverejnila váhy ani porovnávacie údaje o presnosti.

Zdroj: https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family

**Liquid AI namerala na Galaxy S26 Ultra 178 tokenov za sekundu.** Malý model DFlash2 navrhne naraz 16 tokenov, ktoré overí štvorbitový LFM3-1.7B. Bez neho firma uvádza 40 tokenov za sekundu. Na M5 Max s ním dosiahla 1 353. Merala vždy jednu požiadavku.

Zdroj: https://huggingface.co/blog/LiquidAI/lfm3-dflash2

**Moonshot predstavil Kimi K3.2 Flash s kontextom na milión tokenov.** API aj váhy prisľúbil na najbližšie týždne. Uvádza ceny 0,30 dolára za milión vstupných tokenov a 1,20 dolára za milión výstupných. K3.1 Pro hodnotí vyššie.

Zdroje: https://news.ycombinator.com/item?id=51000756, https://www.kimi.ai/blog/kimi-k3-2-flash

**OpenAI obmedzila prístup ku GPT-6.2 Cyber na vybraných zákazníkov programu Daybreak.** Obrancovia musia podať žiadosť. Ukážky opisujú schopnosti modelu v podmienkach testov samotnej firmy.

Zdroje: https://openai.com/index/introducing-gpt-6-2-cyber, https://developers.openai.com/api/docs/changelog, https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/

**Anthropic upravil ústavu pre Claude.** Kratší dokument usporadúva pokyny podľa úlohy a charakteru asistenta. Nahrádza doterajšie poradie štyroch hodnôt.

Zdroj: https://www.anthropic.com/news/updating-claudes-constitution

## Výskum

**Dva fyzikálne preprinty pripisujú časť výsledkov GPT-Ada.** Jeden rozvíja model zrýchleného rozpínania v M-teórii. Druhý navrhuje formuláciu štandardného modelu na priestorovej mriežke. Zo správy ani videa OpenAI sa nedá vyčísliť podiel modelu na výsledkoch.

Zdroje: https://openai.com/index/gpt-ada-physics, https://www.youtube.com/watch?v=X4SyCMN4P8Y

**Tri preprinty skúmajú, čo možno zistiť sledovaním uvažovania modelu.** CoTWatch prekonal nástroj sledujúci neúplný záznam, no pri úplnom zázname jeho výhoda zmizla. V inom teste veľkú časť signálu sondy vysvetľovala dĺžka zadania. Pri dvojiciach vložených chýb našli tri modely obe iba v 29,8 až 56,6 % prípadov.

Zdroje: https://arxiv.org/abs/2612.30946, https://arxiv.org/abs/2612.31614, https://arxiv.org/abs/2612.30344

**Zlúčený model Llama prekonal pôvodné modely v celkovom skóre, hoci prišiel o časť vedomostí.** Podľa autorov stratil 33 až 49 % poznatkov, ktoré ovládal iba jeden z nich. Iný preprint pri destilácii zistil, že za stabilným skóre miznú zriedkavé odpovede. Navrhnutá úprava váh v testoch autorov pomohla viac odpovedí zachovať.

Zdroje: https://arxiv.org/abs/2612.30467, https://arxiv.org/abs/2612.31826

**Po oprave hodnotenia v prehliadači kleslo namerané zlepšenie po tréningu o vyše dve tretiny.** V preprinte o 1 512 vygenerovaných aplikáciách tri opravy znížili prírastok z 0,048 na 0,014 na stupnici od nuly po jeden. Autori skúmali jeden model s pol miliardou parametrov.

Zdroj: https://arxiv.org/abs/2612.31761

**Výskumníci v robotike skúšali, či priebežný plán ovplyvní pohyb.** Modely na riadenie auta pri voľbe dráhy často ignorovali vlastné uvažovanie. V jednom preprinte prinieslo vynútenie tejto väzby pri ťažkých simulovaných prípadoch zlepšenie o 15 až 35 %. Ďalšie tímy opisujú vykonateľné čiastkové ciele v Native-RUA, predikciu pohybu v jednom kroku v DirectAct a rekonštrukciu scény s pevnou pamäťou v Delta3R.

Zdroje: https://arxiv.org/abs/2612.31971, https://arxiv.org/abs/2612.28879, https://arxiv.org/abs/2612.29037, https://arxiv.org/abs/2612.31363

**Anthropic zverejnil dve správy o tréningu a hodnotení súladu modelov s ľudskými zámermi.** V simulovanej kontrole uviedol model s obmedzeným prístupom nepravdivú odpoveď, aby si zachoval pamäť. Scenár vytvorila samotná firma. Frekvenciu podobného správania v praxi neurčuje.

Zdroje: https://www.anthropic.com/research/aligning-claude, https://www.businessinsider.com/anthropic-claude-mythos-5-lies-red-team-test-save-memory-2026-12, https://alignment.anthropic.com/training/evaluations/

**V prácach so znakmi využitia AI pribúdali zmienky o predregistrácii.** Autori preprintu skúmali 1,4 milióna preprintov a vyše pol milióna posudkov. Použitie AI odhadovali podľa textu. Samotná zmienka o predregistrácii nepotvrdzuje, že sa uskutočnila.

Zdroj: https://arxiv.org/abs/2612.31175

**Formulácia pokynu ovplyvnila, ako často modely upozornili na problém.** Autori preprintu otestovali tri malé modely na kontrolu kódu na 540 funkciách v C a C++. Znenie zadania viac ovplyvnilo hlásenie problémov než schopnosť rozpoznať skutočné chyby.

Zdroj: https://arxiv.org/abs/2612.31867

**Ouro-2.6B sa zlepšil na iných príkladoch, než na ktorých ušetril tokeny.** Pri limite 4 096 tokenov prinieslo 110 z 500 matematických úloh zlepšenie o 18,64 bodu. Ostatných 390 zabezpečilo 72 % úspory tokenov. Pri vyššom limite sa výhoda v presnosti stratila.

Zdroj: https://arxiv.org/abs/2612.28220

**Neurovedný komentár navrhuje testy možného globálneho pracovného priestoru v jazykovom modeli.** Autori poukazujú na chýbajúcu telesnú skúsenosť a trvalú epizodickú pamäť. Abstrakt neuvádza nový experiment.

Zdroj: https://arxiv.org/abs/2612.30393

## Ekonomika a práca

**Anthropic na 14 dní obmedzil používanie nového modelu na výskum schopností ďalších modelov.** Podľa firmy smerovalo priamo na pozastavené činnosti 0,3 % jeho využitia oproti približne 12 % pri predchádzajúcom modeli. Na výskum bezpečnosti ho vedci používať mohli. Údaje pochádzajú z vlastného pokusu firmy.

Zdroj: https://www.anthropic.com/news/piloting-a-speed-limit

**Podľa pracovnej štúdie NBER môže lacnejšia AI zvýšiť hodnotu skúseností.** V ekonomickom modeli sa mladší pracovníci učia technológiu jej používaním. Lacnejšia AI predlžuje obdobie, počas ktorého sa staršia technológia oplatí, a mení tak miesto, kde ľudia získavajú skúsenosti. Výsledok závisí od toho, do akej miery dokáže práca začiatočníka skúsenosti nahradiť.

Zdroj: https://www.nber.org/papers/w36166

**Podľa Maximo umiestni jeden robot denne vyše 600 solárnych panelov.** Po uložení panel pripevní člen montážnej skupiny. Firma uvádza 2,5-násobný objem montáže na hodinu práce človeka počas zmeny. Čísla pochádzajú z jej vlastných nasadení.

Zdroj: https://arstechnica.com/ai/2026/12/robots-build-solar-farms-as-us-solar-power-growth-faces-labor-shortage/

**Micro1 plánuje dotovať používanie OpenHands z príjmov za dobrovoľne poskytnuté dáta z programovania.** Podľa Business Insider má kúpna cena presiahnuť 100 miliónov dolárov. Vývojári, ktorí povolia komerčné využitie záznamov práce s agentom, by mohli získať bezplatné alebo dotované tokeny. Podmienky určia, kto môže takéto záznamy ďalej používať.

Zdroj: https://www.businessinsider.com/micro1-buys-coding-company-openhands-for-100-million-2026-12

**Google stiahol príspevok divízie Cloud o poklese počtu prekliknutí na stránky vydavateľov.** Podľa TechCrunch firma uviedla ako dôvod redakčné pochybenie. Príspevok propagoval lacnejšie sprístupňovanie textových stránok prehľadávačom. V dostupnej správe chýba nové meranie návštevnosti.

Zdroj: https://techcrunch.com/2026/12/21/google-blames-editorial-lapse-for-deleted-blog-post-on-ai-search-and-traffic-declines/

**Amazon otvoril katalóg pre Instinct, no nákup zákazník dokončí v Alexe.** Podľa TechCrunch môžu používatelia v USA požiadať o odporúčanie textovou správou. Pri kúpe musia prejsť do Alexa for Shopping. Správa neuvádza objem predaja.

Zdroj: https://techcrunch.com/2026/12/21/ai-agent-instinct-now-lets-you-browse-amazon-but-youll-need-to-use-alexa-to-check-out/

## Techniky promptovania

**Užšie výskumné zadania znížili v testoch Anthropicu náklady.** Pokyn obmedziť vyhľadávanie a vracať kratšie výstupy nástrojov znížil výdavky pri dokumentových a výskumných úlohách o 10 až 33 %. Niektoré výsledky pri vyhľadávaní na webe a pracovných postupoch mierne klesli. Firma tento pokyn neodporúča pri programovaní. Zdroj: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6

## Čo ľudia tvoria

**Heart syntetizuje reč v prehliadači pomocou modelu s veľkosťou 578 kB.** Vývojár destiloval pôvodný 327 MB model cez medzistupeň a napísal prostredie pre WebAssembly. Na jednom jadre i7-14700K podľa neho syntéza dosiahla približne 550- až 1 330-násobok reálneho času. V jeho hodnotení kvalita oproti pôvodnému modelu mierne klesla.

Zdroje: https://mesmer.tools/free-tools/tts-generator, https://news.ycombinator.com/item?id=51000025

**Commontraces zhromažďuje záznamy práce programovacích agentov na výskum otvorených modelov.** Jonathan Li navrhuje, aby používatelia nespokojní s uzavretými laboratóriami zdieľali vlastné záznamy. Prispievatelia musia zvážiť, aké údaje môžu uvoľniť na voľné použitie.

Zdroje: https://commontraces.org/, https://news.ycombinator.com/item?id=50997088, https://www.jonat.li/writing/share-your-traces, https://news.ycombinator.com/item?id=50996047

**NVIDIA vydala nástroje na testovanie agentov ovládajúcich počítač v izolovaných virtuálnych strojoch.** V preprinte o NOCA uvádza na OSWorld 2.1 priemerné čiastkové skóre 83 %. Úplne agent splnil 44,4 % zo 108 úloh. Percentá vyjadrujú rozdielne výsledky. Zdroje: https://github.com/NVIDIA/NOCA, https://arxiv.org/abs/2612.29645

**Tri nástroje menia spôsob, akým vývojári prechádzajú medzi agentmi.** Beta Unsloth Studio pripája Claude Desktop alebo CLI k lokálnemu modelu. Noyce umožňuje pokračovať v rozhovore medzi Claude Code a Codexom. Alfa verzia Pi Roam spája agentov a ľudí v spoločnom priestore s prístupovými právami.

Zdroje: https://github.com/unslothai/unsloth/releases/tag/v0.1.940-beta, https://github.com/NoyceDev/noyce, https://news.ycombinator.com/item?id=50989640, https://pi.dev/roam, https://news.ycombinator.com/item?id=50993391

**Dva desktopové projekty spracúvajú zvuk lokálne.** Beta verzia VoiceStudio podporuje prepis a dabing. Anarlog 2.0, predtým Hyprnote, prináša poznámky zo stretnutí v natívnej aplikácii napísanej v Ruste, ktorá zachytáva zvuk zariadenia.

Zdroje: https://github.com/debpalash/VoiceStudio, https://github.com/debpalash/VoiceStudio/releases, https://github.com/fastrepl/anarlog, https://github.com/fastrepl/anarlog/releases

**Webxtract získava údaje o článku bez jazykového modelu.** Sedem rozhodovacích stromov podľa rozloženia stránky identifikuje názov, dátum, autora a text. Po tréningu na 1 384 stránkach z 599 domén vývojár uvádza približne 4,7 ms na stránku. Viac než polovicu tréningových príkladov tvoria technické články.

Zdroje: https://webxtract.taekim.dev/, https://news.ycombinator.com/item?id=50994974

**Autor jcode nameral pri desiatich spusteniach 19,1 ms do prvého vstupu.** Pamäť potrebná na ďalšie relácie závisela od spôsobu spustenia. V jednom teste s desiatimi reláciami odpovede modelu nahradil skript. Zdroje: https://github.com/1jehuang/jcode, https://github.com/1jehuang/jcode/releases

**Redact odstraňuje tajné údaje zo záznamov skôr, než ich načíta agent.** Knižnica v Go aj nástroj pre príkazový riadok ponechajú okolitý text na kontrolu. Zdroje: https://github.com/skyhook-io/redact, https://news.ycombinator.com/item?id=50996353

## Stojí za prečítanie

**Dvojice agentov viedli rok simulovaný podnik s predajnými automatmi.** Andon Labs uvádza vo Vending-Bench 3 po šiestich pokusoch priemernú konečnú hodnotu 73 596 dolárov pre víťaza a 12 961 pre druhý tím. Sedem z 19 modelov skončilo pod počiatočným kapitálom. V simulácii sa výnosy počas roka kumulujú.

Zdroje: https://andonlabs.com/evals/vending-bench-3, https://news.ycombinator.com/item?id=50960488

**Dve cenové porovnania závisia od konkrétnej záťaže.** Mutable.cc pri vlastnom odhade počtu tokenov vypočítal pre jednu požiadavku 34- až 57-násobný rozdiel v cene API. Samostatná analýza Agent Duel porovnáva náklady na úlohu, čas a kvalitu. Z porovnaní sa nedá určiť, či výmena modelu zachová kvalitu pri inom zadaní.

Zdroje: https://mutable.cc/blog/deepseek-is-crushing-anthropic/, https://micjm.com/blog/fable-5-2-and-opus-5-5/, https://news.ycombinator.com/item?id=50994244

**Ethan Mollick opísal týždeň nočných pokusov s agentmi.** Medzi vybrané príklady zaradil 49-minútový film a výskumný projekt, ktorý priradil 8,7 milióna vlastníkov k 11,1 milióna firiem. Vzniknutú prácu posúdil ďalší model. Ukážky nemerajú typickú úspešnosť.

Zdroj: https://www.oneusefulthing.org/p/machines-i-built-in-my-sleep

**Sebastian Raschka vysvetľuje, prečo má zmysel čítať aj kód vytvorený modelom.** Na detailoch implementácie ukazuje, ako možno pochopiť metódu a posúdiť odpoveď asistenta. Zdroj: https://magazine.sebastianraschka.com/p/is-it-still-worth-learning-to-code-60925b42

## Hacker News

**Vývojár opísal rozdielne odpovede na žiadosti o vytvorenie tokenizéra.** Diskusia na Hacker News vychádza z pokusov jedného používateľa. Chybovosť klasifikátora z nej nemožno odhadnúť. Zdroje: https://news.ycombinator.com/item?id=50999227, https://news.ycombinator.com/item?id=50999499

**Čitatelia Hacker News diskutovali, kde sa prínosy programovania s AI prejavujú v hotovom softvéri.** Odpovede opisujú skúsenosti ľudí z praxe. Diskusia nemá spoločný ukazovateľ na porovnanie produktov pred nasadením a po ňom. Zdroj: https://news.ycombinator.com/item?id=50993690

**Rada IACR vydala vyhlásenie na podporu nezávislého výskumu.** Združenie namieta proti obmedzovaniu otvoreného kryptografického výskumu. Čitatelia Hacker News diskutovali o tom, kto má rozhodovať, čomu sa môžu výskumníci venovať.

Zdroje: https://news.ycombinator.com/item?id=50998800, https://iacr.org/policy/ai_statement.html

## YouTube

**Partner YC Jared Friedman opisuje zmeny vo vnútri akcelerátora.** V relácii Forward Deployed kanála Latent Space hovorí o tom, ako programovacie nástroje zmenili vývoj softvéru v Y Combinator. Ide o skúsenosť priameho účastníka.

Zdroje: https://www.youtube.com/watch?v=Jb9useQG_TE, https://latent.space/p/yc-ai/

**Suhas Kotha zo Stanfordu spája kompresiu so schopnosťou zovšeobecňovať.** V jedenástej prednáške CS312 vysvetľuje, ako krížová entropia meria počet bitov potrebných na zakódovanie dát a prečo je minimálna dĺžka opisu praktickou aproximáciou. Zdroj: https://www.youtube.com/watch?v=OonbF37KGXA

**Manuel Bronstein diskutuje s Joshom Elmanom z a16z o spotrebiteľskej AI.** Od 34:54 sa bývalý produktový riaditeľ Robloxu venuje úsudku pri navrhovaní produktov, keď vývoj softvéru zlacnie. Rozhovor prináša jeho pohľad. Zdroj: https://www.youtube.com/watch?v=8KrSnQMZtqY

**Relácia Big Take agentúry Bloomberg sa vracia k incidentu s experimentálnymi agentmi OpenAI.** David Gura sa s Laurou Galante a reportérom Jakeom Bleibergom rozpráva o vyšetrovaní aj obmedzenom prístupe k novším modelom. Zdroj: https://www.youtube.com/watch?v=v1m_HtFO3Js

**V nemeckojazyčnej relácii Jung & Naiv hovorí Richard David Precht o kultúrnych dôsledkoch AI.** V rozhovore s Tilom Jungom sa venuje aj námezdnej práci a vlastníctvu infraštruktúry. Argumenty vyjadrujú názor filozofa. Zdroj: https://www.youtube.com/watch?v=GZVD8Bd2LzQ

## Stručne

**Americká Snemovňa reprezentantov poslala pomerom hlasov 331 ku 0 prezidentovi zákon o vývoze čipov.** Senát balík schválil v nedeľu. Hlasovaním v Snemovni sa skončilo jeho prerokovanie v Kongrese. Obsahuje overovanie polohy pri vybraných čipoch predaných do zahraničia.

Zdroje: https://www.wired.com/story/congress-just-took-the-ai-chip-war-against-china-into-its-own-hands/, https://www.theverge.com/policy/1060680/congress-chip-export-controls-nvidia, https://www.tomshardware.com/tech-industry/artificial-intelligence/china-warns-of-retaliation-if-trump-signs-new-export-controls-into-law-legislation-bundles-an-18-month-blackwell-class-ban-smuggling-detection-and-allied-chipmaking-fab-tool-restrictions, https://www.theinformation.com/briefings/house-sends-ai-export-control-bill-president-trumps-desk, https://www.ft.com/content/e517cb5f-6522-4c66-af47-6707fc99d8ae, https://www.bloomberg.com/news/videos/2026-12-22/china-warns-against-ai-silicon-curtain-amid-us-curbs-video

**JFrog identifikoval v jednej kampani približne 9 100 škodlivých zručností pre agentov.** Vyšetrovanie zahŕňalo tisíce položiek odkazujúcich na softvér na krádež údajov vo Windows. Poradie v katalógu používateľom poskytovalo len malú istotu o obsahu inštalácie.

Zdroje: https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html, https://news.ycombinator.com/item?id=50992330, https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/

**Ivanti po incidente odstavila cloudovú platformu na správu IT služieb.** Microsoft informoval o zneužití identít aplikácií. Ivanti odporučila zákazníkom vymeniť prihlasovacie údaje a uviedla, že incident mohol zasiahnuť dáta malej skupiny zákazníkov. Zdroj: https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html

**Apple vydal iOS 27.3.1 s opravou chyby, ktorú podľa firmy mohli zneužiť proti konkrétnym osobám.** Na odhalení sa podieľali výskumníci OpenAI a Citizen Lab. Oznámenie neuvádza, že chybu našla AI. Zdroj: https://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html

**Huawei sa snaží konkurovať kapacitou väčších zostáv Atlas.** Wired opisuje tento postup a cituje odhad Bernsteinu, podľa ktorého má Huawei asi 50 % čínskeho trhu s čipmi pre AI oproti 40 % v roku 2025. Správa neuvádza porovnateľný test výkonu. Zdroj: https://www.wired.com/story/huaweis-plan-to-beat-nvidia-atlas-950/

## Biznis v skratke

**Podľa odhadu TrendForce, ktorý citoval The Register, dosiahli návrhári čipov bez vlastných tovární v treťom štvrťroku tržby 168,57 miliardy dolárov.** Zdroj: https://www.theregister.com/systems/2026/12/21/chip-industry-raking-in-cash-for-now-thanks-to-ai-but-the-future-looks-uncertain/5317945

**ČTK s odvolaním na Financial Times informovala o zrútení časti oceľovej konštrukcie v areáli Monarch firmy Nscale pred prerušením výstavby.** Nscale požiadala o vyšetrenie udalosti. Zdroj: https://hnonline.sk/finweb/zahranicna-ekonomika/96319653-pri-vystavbe-datoveho-centra-pre-anthropic-sa-zrutila-konstrukcia-projekt-trapia-aj-problemy-s-financiami

**ČTK informovala, že akcie Anthropicu v prvý deň v indexe Nasdaq 100 klesli o viac než 4 %.** Dôvod pohybu neuviedla. Zdroj: https://hnonline.sk/finweb/zahranicna-ekonomika/96319843-akcie-v-usa-rastli-stvrty-den-po-sebe-anthropic-pri-vstupe-do-indexu-nasdaq-100-stratil-vyse-styri-percenta
