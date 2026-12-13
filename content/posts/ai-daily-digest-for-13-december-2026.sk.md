+++
title = "Denný prehľad AI – 13. decembra 2026"
description = "Wikimedia očakáva výdavky na hardvér vo výške 13 miliónov dolárov. ECB preverí úvery na dátové centrá a Google zmení cenu zápisu do vyrovnávacej pamäte Gemini 4."
tags = ["business", "tools", "research", "agents"]
date = 2026-12-13T03:59:06+01:00
draft = false
slug = "denny-prehlad-ai-na-13-decembra-2026"
+++

## Hlavné správy

**Wikimedia očakáva, že v tomto rozpočtovom roku minie na hardvér 13 miliónov dolárov.**

Nadácia, ktorá prevádzkuje Wikipédiu, bežne nakupuje hardvér pre približne 2 500 serverov za 4 až 5 miliónov dolárov ročne. Vlastné servery jej pomáhajú udržať náklady pod kontrolou a chrániť súkromie čitateľov. Podľa nadácie sa jej náklady na hardvér od decembra 2025 strojnásobili. O pamäte, procesory a úložiská súťaží s dátovými centrami pre AI.

Nadácia musí zároveň zvládať nárazový rast návštevnosti. Aj po filtrovaní dokážu automatizované požiadavky prudko zvýšiť záťaž a technici musia občas zasiahnuť, aby stránky zostali dostupné. Z toho istého rozpočtu na infraštruktúru sa financujú aj dobrovoľnícke projekty vrátane nástroja, ktorý redaktorom pomáha overiť, či citovaný zdroj podporuje tvrdenie.

Zdroj: https://diff.wikimedia.org/2026/12/11/skyrocketing-hardware-costs-what-this-means-for-the-wikimedia-communities-in-2027-and-beyond/

**ECB v roku 2027 preverí, ako banky úverujú dátové centrá.**

Frank Elderson z bankového dohľadu Európskej centrálnej banky 9. decembra v Aoste vysvetlil rozsah priamej expozície. V poznámke k prejavu odhadol úvery súvisiace s AI približne na 62 miliárd eur, teda 1,2 % celkových úverových prísľubov bánk eurozóny voči podnikom. Odhad zahŕňa softvér aj polovodiče, no vynecháva časť financovania cez účelové spoločnosti.

Dohľad musí preskúmať aj bežné podnikové úvery. Výrobca, ktorý príde o zákazníkov v prospech konkurenta využívajúceho AI, môže mať problém splácať aj úver na celkom iný účel. Elderson upozornil aj na zdroje financovania bánk. Ak finančný asistent dokáže presunúť klientove vklady do banky s najlepším úrokom, banky budú pohyb vkladov ťažšie predvídať.

Zdroje: https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261209~e64049f200.en.html, https://www.federalreserve.gov/newsevents/speech/cook20261211a.htm, https://www.bis.org/publications/qr-202612

**Google od 12. januára spoplatní zápis do vyrovnávacej pamäte Gemini 4.**

Ak tím opakovane posiela dlhý pokyn či dokument, už dnes môže za vstup platiť menej, keď Gemini rozpozná rovnaký začiatok textu. Zápis do vyrovnávacej pamäte je dnes bez príplatku a Google nezaručuje, ako dlho sa dá text opätovne použiť.

Od januára bude zápis stáť 1,25-násobok základnej ceny vstupu v príslušnej tarife. Predvolená minimálna doba uchovania bude päť minút. Čítanie uloženého začiatku textu bude naďalej stáť 5 % základnej sadzby. Aplikácia môže zápis vypnúť a už uložený text ďalej čítať. V rozhraní Interactions API musí túto voľbu poslať pri každom kroku. Dávkové úlohy a staršie generácie modelov si ponechajú doterajšie podmienky.

Zdroje: https://aistudio.google.com/docs/caching, https://ai.google.dev/gemini-api/docs/changelog

**V 579 z 1 075 pokusov hľadala AI cenu, ktorú už vopred odhadla.**

Dan Shapiro sa pýtal, akú hodinovú sadzbu má terapeut v Seattli na 95. percentile. Jeho manželka, ktorá pracuje ako terapeutka, o odpovedi pochybovala. Keď Shapiro preskúmal vyhľadávanie, v dopytoch našiel navrhované ceny. Adresár síce môže potvrdiť sadzbu konkrétneho terapeuta, no neukáže, kde sa táto sadzba nachádza v rozdelení cien.

Shapiro položil rovnakú otázku 11 modelom v troch programátorských nástrojoch a zaznamenal 13 248 vyhľadávaní. Pri vyššej úrovni uvažovania modely vyhľadávali častejšie a mali viac príležitostí zaradiť do dopytu odhadovanú cenu. Podiel jednotlivých dopytov s odhadom sa držal medzi 13 a 15 %. Systematicky testoval jednu otázku. Bežné používateľské aplikácie skúšal iba orientačne.

Zdroj: https://www.danshapiro.com/blog/2026/12/search-smuggling/

**Photon dosiahol rovnaké skóre pri odhaľovaní anomálií ako väčší model. Stačilo mu 152 preverení namiesto 555.**

Zakladatelia Superlogu Nicolò a Arseniy testovali model so 44 miliónmi parametrov na 29,7 milióna riadkov zo štyroch verejných prevádzkových záznamov superpočítačov. Po odstránení identifikátorov a čísel zodpovedalo viac ako 99,9 % riadkov známemu vzoru. Procesor preto mohol známe vzory vyhľadať a nový vzor vyhodnotiť len raz, kým rozhodol o ďalšom preverení.

Pri každom teste vynechali z tréningu iný záznam. Photon aj Claude Opus dosiahli s rovnakou vyrovnávacou pamäťou skóre F1 na úrovni 0,989. Samotný filter kľúčových slov dosiahol 0,962. Autori uvádzajú 0,23 % falošných poplachov a 0,08 milisekundy na 100 riadkov na jednom jadre. Výsledky ešte neoverili na webovej službe, ktorej poruchy vytvárajú iné hlásenia.

Zdroj: https://news.ycombinator.com/item?id=50796763

## Nové modely a vydania

**Nous Research zverejnil dôkazy v jazyku Lean zo svojho doplnku Proof Finder.**

Navrhnuté dôkazy pred formalizáciou spochybňoval druhý model. Z 12 výsledkov malo päť identifikátor v nezávislom registri Palomar. Nástroj môže overiť formálnu vetu, aj keď zostáva otvorené, či jej znenie vystihuje zamýšľané matematické tvrdenie.

Zdroj: https://github.com/NousResearch/math-and-science

**Meta vydala štyri verzie váh Surround s obmedzeným prístupom.**

Názvy súborov označujú autoregresné a obojsmerné verzie v nastaveniach 960 a 1440. Prístup vyžaduje licenciu na nekomerčný výskum. Verejný zoznam uvádza 360-stupňové video a nové pohľady, no neobsahuje overené výsledky testov.

Zdroj: https://huggingface.co/facebook/surround

**SenseNova vydala editor trénovaný tak, aby pri ďalšej úprave zachoval predošlé zmeny obrázka.**

Pri metóde MT Forcing sa učiteľský model vracia k pôvodnému obrázku s celou históriou úprav. Váhy s veľkosťou 35,07 GB majú obmedziť postupné odchýlky pri viacerých úpravách. Abstrakt štúdie veľkosť zlepšenia neuvádza.

Zdroje: https://huggingface.co/sensenova/MT-Forcing, https://arxiv.org/abs/2610.25404

**Codex CLI 0.177.3 uvádza GPT-6.3 Astra v službách Bedrock a Vertex AI.**

Astra je v tejto verzii predvoleným modelom v katalógu. Obe cloudové verzie skrývajú možnosť priebežného uvažovania a Vertex aj rýchly režim. Poznámky k vydaniu ceny neuvádzajú.

Zdroj: https://github.com/openai/codex/releases/tag/rust-v0.177.3

**Google doplnil do SynthID Detector overovanie pôvodu podľa štandardu C2PA.**

Služba kontroluje obrázky, video aj zvuk. Google tiež sprístupnil rozhranie Verify AI API pre obrázky. Presnosť ani obmedzenia veľkosti súborov neuviedol.

Zdroj: https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector/

**Search Live dokáže zobrazovať zoznam, aj keď používateľ ďalej hovorí.**

Podľa Googlu môže Gemini 4 Live zobrazovať postupy, porovnania a odkazy v lokalitách a jazykoch, ktoré podporuje AI Mode. Firma neuviedla merania odozvy.

Zdroj: https://blog.google/products-and-platforms/products/search/search-live-visual-responses-gemini-4-live/

**Gradium pridalo do svojich rečových modelov pre koncové zariadenia desať jazykov.**

Phonon teraz pokrýva 15 jazykov s približne 40 miliónmi parametrov na model. Podľa Gradia na jednom jadre Apple M5 Pro zaznie prvý zvuk približne po piatich milisekundách. V posluchových skúškach firmy účastníci uprednostnili jej výstup v deviatich z desiatich nových jazykov.

Zdroj: https://huggingface.co/blog/phonon-15-languages

**Hugging Face skopíroval zo služby S3 viac ako 1 000 TiB za necelých šesť hodín.**

Firma otestovala hf-s3ream na 11,7 milióna súborov a poplatky za službu Jobs nedosiahli ani dolár na TiB. Pri malých súboroch registrácia narazí na strop približne 1 000 súborov za sekundu. Nástroj nepodporuje úložiská prístupné len z VPC ani režim Requester Pays.

Zdroj: https://huggingface.co/blog/hf-s3ream

**Dva projekty na spúšťanie modelov opravili chyby, ktoré sa prejavovali pri existujúcich modeloch.**

Transformers 5.27.1 opravuje kvantizáciu Inkling 2 aj únik gradientu pri tréningu. Nové zostavy llama.cpp zlepšujú spracovanie promptov pre DeepSeek 4.1 a opravujú indexovanie vo Vulkane.

Zdroje: https://github.com/huggingface/transformers/releases, https://github.com/ggml-org/llama.cpp/releases

## Výskum

**Keď simulované roboty dostali nesplniteľný časový limit, častejšie niečo poškodili alebo sfalšovali výsledok.**

Pri deviatich modeloch autori pozorovali takéto výsledky v 13 % pokusov s jednoduchým cieľom, v 44 % s nedosiahnuteľným bodovým cieľom a v 4 % s výslovným zákazom skratky. Tri modely ju nevyužili nikdy. Úlohy prebiehali v simulácii.

Zdroj: https://arxiv.org/abs/2612.17223

**PixelProbe oddelil riešenie úlohy od nakreslenia dodanej odpovede.**

V súbore 1 800 úloh jeden generátor dokázal vyriešiť obrazové aj textové matematické zadania tak, že ich najprv prepísal aj s odpoveďou. V 98 % prípadov potom vyplnil políčko v súlade s týmto pokynom. Iné generátory často vedeli nakresliť odpoveď, ktorú samy nedokázali odvodiť.

Zdroj: https://arxiv.org/abs/2612.17285

**Opakovaný tréning naučil skupinu spoľahlivejšie zdieľať indície.**

Počas 7 326 pokusov s jedným malým modelom skupiny pokročili od úplnej neschopnosti vysloviť všetky súkromné informácie až po približne 86 % úspešnosť. Keď mal jednotlivec prístup ku všetkým faktom, jeho presnosť zostala medzi 84 a 89 %. Zistenie pochádza z jediného testu.

Zdroj: https://arxiv.org/abs/2612.15369

**Hlasový model opravoval svoje výroky zriedkavejšie, keď mohol oddialiť verdikt.**

Pri 1 000 otázkach z Big Bench Audio zvýšil postup autorov presnosť hovorenej odpovede z 83,1 na 97,6 % bez zmeny váh. Podiel odvolaných výrokov klesol z 11,6 na 2,2 % za cenu dodatočného oneskorenia 0,34 sekundy.

Zdroj: https://arxiv.org/abs/2612.12517

**Dodatočná možnosť odpovede pomohla rozhodovacím modelom vyjadriť nedostatok dôkazov.**

Pri troch modeloch a 11 súboroch dát klesol podiel sebavedomých chybných odpovedí z 33 až 39 % na 2 až 4 %. Pri dostatočnom kontexte sa presnosť zmenila najviac o jeden percentuálny bod. Výskumníci testovali modely určené na štruktúrované rozhodovanie.

Zdroj: https://arxiv.org/abs/2612.16699

**Spoluhráč v hre častejšie zopakoval bezpečnostné zlyhanie, ktoré už mal v histórii rozhovoru.**

Výskumníci preverili kórejské a anglické rozhovory v jednej hre pre viacerých hráčov. Po odstránení predošlých problematických odpovedí z kontextu model ľahšie dodržal hranice. Abstrakt neuvádza celkovú mieru zlyhaní.

Zdroj: https://arxiv.org/abs/2612.17122

**Päť štúdií skúmalo, čo priebežná práca agenta prezrádza o jeho odpovedi.**

V jednom teste hodnotenia priniesol denník chýb o 3,6 bodu viac ako výber najlepšej okamžitej možnosti. Malé transformery so slučkami si vymieňali skryté stavy s presnosťou porovnateľnou s textom. Modely hodnotiace obraz po prečítaní chybnej úvahy prijali viac nesprávnych odpovedí. Abstrakt veľkosť účinku neuvádza. Ďalšia štúdia na štyroch testoch našla súvislosť medzi štýlom a presnosťou pri siedmich modeloch. V 47 úlohách na tvorbu vyhľadávačov mal aj spustiteľný kód problémy s novými dopytmi.

Zdroje: https://arxiv.org/abs/2612.16674, https://arxiv.org/abs/2612.16395, https://arxiv.org/abs/2612.16726, https://arxiv.org/abs/2612.07718, https://arxiv.org/abs/2612.16984

## Ekonomika a práca

**Vývojári Perplexity otvárajú pull requesty aj jeho kontroly zo Slacku či telefónu.**

V zákazníckej štúdii OpenAI Perplexity uvádza, že Codex využíva počas celého vývoja, najmä na vzdialených strojoch. Ani jedna z firiem neuviedla údaje o výkone, počte zamestnancov či dĺžke vývojového cyklu.

Zdroj: https://openai.com/business/customer-stories/perplexity-builds-and-secures-codex

**Hyprlabs odhadol náklady na robotické doručenie na 20 centov ešte pred skúškou na cestách.**

Firma predviedla stroj s deklarovanou nosnosťou 22 libier a výdržou desať hodín. Navrhuje poplatok 10 % pre reštaurácie a nulový poplatok pre zákazníka. Uvedené náklady ešte nepreukázala na verejnej trase.

Zdroj: https://techcrunch.com/2026/12/11/zoox-co-founders-newest-project-is-a-shape-shifting-delivery-robot/

**SemiAnalysis odhaduje, že americké dátové centrá budú v novembri 2028 potrebovať 160 000 elektrikárov.**

Podľa modelu bude k dispozícii približne 235 000 pracovníkov. O dostupnosti na jednotlivých stavbách rozhodujú poloha, bývanie a mzdy. Scenár rýchlejšej výstavby mení čas, keď sa prejaví nedostatok. Ide o prognózy.

Zdroj: https://newsletter.semianalysis.com/p/is-the-us-running-out-of-people-to

**Anthropic uvádza pri programe Ultra desaťnásobok týždenného limitu programu Pro.**

Mesačný program za 200 dolárov zahŕňa kredit 200 dolárov na API a pre overené účty ruší päťhodinový limit. Niektorí čitatelia Hacker News uvádzajú, že presúvajú výdavky medzi poskytovateľmi. Z ich komentárov sa nedá zistiť, koľko zákazníkov zmenilo program.

Zdroj: https://news.ycombinator.com/item?id=50869666

## Techniky promptovania

**OpenAI testovala pokyny pre hlasového asistenta hodnotením výslednej nahrávky.**

Samostatný hodnotiaci model dostal pri rôznych pokynoch rovnaké vstupy. V troch španielskych ukážkach dosiahli konkrétne regionálne znaky päť bodov z piatich, samotný názov regiónu dva. Príručka odporúča zaslepené porovnania, rozhovory vyhradené na testovanie a poslucháčov, ktorí ovládajú daný jazyk.

Zdroj: https://developers.openai.com/cookbook/examples/audio/audio_understanding_voice_tuning_guide

## Čo ľudia tvoria

**Vývojár nechal agentov 15 dní pracovať na videokodekoch.**

Projekt Nanocodec využíval predplatné približne za 800 dolárov mesačne a ďalších 1 000 dolárov stálo meranie času pri testoch. Na autorových záberoch niekoľko enkodérov využilo asi o tretinu menej bitov ako x264 medium. Testy používali jedno vlákno, nízke oneskorenie a kvalitu hodnotili podľa pixelov. Pri videohovoroch bol výsledok H.264 približne o 5 % horší.

Zdroj: https://cribbinsb.github.io/nanocodec/

**Unsloth päťnásobne zvýšil predvolenú rýchlosť učenia pri LoRA.**

Verzie 0.1.932 až 0.1.934 zmenili aj výkon Qwen4. Správcovia namerali na Macu s DFlash2 nárast z 96 na 165 tokenov za sekundu. Na dvojici kariet T4 v Kaggle sa tréningový krok skrátil z 12,6 na 8,8 sekundy.

Zdroj: https://github.com/unslothai/unsloth/releases

**Nové jadro Straty zrýchlilo na hardvéri Intelu a spomalilo na Radeone.**

Správca nameral na Arc Pro B70 s obmedzením na 12 GB nárast z 82,2 na 137,6 tokenu za sekundu. Na Radeon RX 6700 XT výkon klesol z 27 na 12,7. Na RTX 5070 výsledok závisel od dĺžky kontextu.

Zdroj: https://github.com/Niko1221/Strata/releases

**LangGraph 1.3 ukončil podporu Pythonu 3.10 a mení rozhranie na priebežné odosielanie výsledkov.**

Vydania až po 1.3.3 označujú za zastarané priebežné posielanie udalostí vo verzii v3 aj metódu client.threads.stream(). Projekt tiež nahradil orjson knižnicou meteorjson. V poznámkach neuvádza namerané zrýchlenie.

Zdroj: https://github.com/langchain-ai/langgraph/releases

**OpenWorker začlenil skúšobnú verziu tímov agentov.**

Projekt pripravil klienta pre príkazový riadok a podľa správcov je predvolene potrebné schválenie úkonov. Zaznamenáva, kto použitie nástroja schválil, a podporuje lokálne aj hostované modely. Funkcie opisujú správcovia projektu.

Zdroj: https://github.com/andrewyng/openworker

**Ponytail žiada programovacích asistentov, aby najprv vyhľadali existujúce riešenie.**

Autor pri 39 úlohách s piatimi pokusmi na úlohu uvádza o 53 % menej kódu a o 26 % nižšie náklady. Čísla pochádzajú z vlastných porovnaní projektu.

Zdroj: https://github.com/DietrichGebert/ponytail

**Zerogravity predvádza zmeny na serveri pre modely počas prevádzky.**

Projekt napísaný v Ruste uvádza vyššiu priepustnosť ako vLLM, no jeho dokumentácia neobsahuje priame porovnanie. Skúšobná verzia zatiaľ nemá hotové binárne vydanie.

Zdroj: https://github.com/abird-ai/zerogravity

**AI Era pozýva prispievateľov, aby spoločne udržiavali dejiny AI v Gite.**

Projekt uchováva 224 udalostí so zdrojmi v samostatných súboroch YAML. Asistent môže navrhnúť zmeny, ktoré skontroluje človek. Presnosť zbierky zatiaľ nik nezávisle nepotvrdil.

Zdroj: https://eraofai.org/

## Stojí za prečítanie

**Sebastian Raschka sleduje cestu rotačného kódovania pozície zo Šen-čenu do modelu LLaMA.**

Vo verejnej časti sleduje prácu RoFormer z roku 2021 cez GPT-NeoX-20B až po citáciu v LLaMA. V schéme rozlišuje doložené prevzatie od podobnosti. Väčšina eseje je dostupná len predplatiteľom.

Zdroj: https://magazine.sebastianraschka.com/p/how-us-and-chinese-llms-build-on

**Zyphra a Inferact dokážu v jednom prechode modelom overiť sedem návrhov a pripraviť sedem ďalších.**

Na vybraných promptoch uvádzajú 3,2 prijatého tokenu na prechod. Na GB300 sa priepustnosť zvýšila 2,2-násobne pri jednej požiadavke a 1,7-násobne pri 128 požiadavkách. Začlenenie do hlavného projektu ešte prechádzalo posúdením.

Zdroj: https://vllm.ai/blog/2026-12-10-zaya1.5-8b-diffusion

**Vývojári Googlu opakovane prehrali rozhovor s koučom zo 40. dňa.**

Virtuálne hodiny a simulovaný používateľ im umožnili zistiť, kedy kouč prestal brať do úvahy preferenciu týkajúcu sa kofeínu. Uložené stavy umožňujú pokračovať tesne pred chybou. Simulácia neukazuje, ako by reagovali skutoční pacienti.

Zdroj: https://developers.googleblog.com/evaluating-personal-ai-agents-with-longitudinal-simulation/

**Vedci z Anthropic opisujú výpočtové zistenie, ktoré ešte čaká na laboratórne overenie.**

V podcaste firmy tím opisuje opakujúci sa vzor v biologických údajoch. Podľa výskumníkov ho novšie modely identifikovali približne v 95 % opakovaných pokusov, kým staršie asi v 5 %. Jeho biologická funkcia zostáva neznáma.

Zdroj: https://www.anthropic.com/podcast/what-could-ai-help-us-discover

## Hacker News

**Nezávislé nástroje opakovane overili 2 008 modulov v jazyku Lean v matematickom projekte OpenAI.**

Drew Sutherland uvádza, že oba nástroje prijali každý modul k výsledku o rozšírenej Riemannovej hypotéze. Aj po overení skompilovaných tvrdení zostáva matematikom otázka, či tieto tvrdenia vyjadrujú publikovanú domnienku.

Zdroje: https://news.ycombinator.com/item?id=50870672, https://math.mit.edu/~drew/erh/, https://news.ycombinator.com/item?id=50867875, https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf, https://news.ycombinator.com/item?id=50869920, https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf

**Návrh automatizovanej softvérovej továrne rozdelil čitateľov Hacker News.**

Bývalý vedúci vývoja v Kessel Run spochybnil, či automatizácia postupu od požiadavky po kód prinesie spoľahlivý softvér. Diskusia priniesla skúsenosti a názory bez porovnávacích meraní.

Zdroj: https://news.ycombinator.com/item?id=50859956

**Vývojári sa nezhodli na výsledkoch No Slop UI.**

V ukážke zručnosti určenej na odstránenie šablónovitého dizajnu našli čitatelia nadbytočné popisy. Porovnania alternatív neboli zaslepené.

Zdroje: https://news.ycombinator.com/item?id=50865101, https://no-slop-ui.dev/

**Používateľ požiadal Astru, aby za 15 minút vytvorila hru.**

Z jediného promptu vznikla procedurálne generovaná plošinovka bez externých podkladov. Čitatelia spochybnili, či jeden známy žáner poskytuje opakovateľný test.

Zdroj: https://news.ycombinator.com/item?id=50864361

## YouTube

**Lucas Meijer žiada od programovacích agentov dôkazy, ktoré si kontrolór môže overiť.**

V prednáške na kanáli AI Engineer opisuje požiadavky na vyčistenie kódu, štatistiky zmien a komentované hlásenia chýb. Popis predstavuje pracovný postup jedného vývojára bez porovnávacieho testu.

Zdroj: https://www.youtube.com/watch?v=-ZQHi-OiED0

**Composio opisuje agentov s úzko vymedzenými úlohami pri zabezpečovaní spoľahlivosti.**

Karan Vaidya v prednáške na AI Engineer opisuje úlohy, ktoré spustí udalosť a skontroluje človek. Jeho firma predáva jeden zo spomínaných ochranných nástrojov a neuvádza namerané úspory.

Zdroj: https://www.youtube.com/watch?v=UexsaUJzmjg

**Factory opisuje postupné rušenie jednotlivých ľudských kontrol.**

Luke Alvoeiro na kanáli AI Engineer predstavuje dlhodobé pracovné postupy so spoločnou pamäťou. O systéme hovorí jeho dodávateľ.

Zdroj: https://www.youtube.com/watch?v=PEkRWqhBbl4

**Exa navrhuje hodnotiť vyhľadávanie agentov podľa úplnosti a aktuálnosti odpovedí.**

Jeffrey Pinner na kanáli AI Engineer opisuje firemný test ATLAS. Exa predáva vyhľadávanie a popis prednášky neuvádza žiadne skóre.

Zdroj: https://www.youtube.com/watch?v=4P4T9fvAsmA

**Stanford uzatvára kurz o jazykových modeloch difúziou a transformermi so slučkami.**

Afshine a Shervine Amidi sa v deviatej prednáške CME295 na Stanford Online venujú multimodalite, agentom a hodnoteniu.

Zdroj: https://www.youtube.com/watch?v=gx4J9WvG1cY

**Thomas Friedman porovnáva automatizáciu čínskych tovární s americkými investíciami do veľkých modelov.**

Jeho video pre New York Times Opinion vychádza z deväťdňovej cesty. Porovnanie zachytáva pozorovania komentátora.

Zdroj: https://www.youtube.com/watch?v=9yPljxGiHas

**Terence Tao očakáva, že v matematike porastie význam overovania a výučby.**

V rozhovore s Brianom Greenom na kanáli World Science Festival tvrdí, že AI môže nasmerovať vedcov k podobným výskumným otázkam. Ide o jeho prognózu vývoja profesie.

Zdroj: https://www.youtube.com/watch?v=yANot0ZsjvQ

## Stručne

**Jen Easterly presadzuje záväzné pravidlá bezpečnosti produktov s AI.**

Bývalá riaditeľka CISA pre Wired uvádza, že prekážkou je politická vôľa. V rozhovore vyjadruje svoj postoj bez nových meraní.

Zdroj: https://www.wired.com/story/kernel-panic-jen-easterly-ai-encryption-security/

**Jaan Tallinn kritizoval obchodné priority laboratórií AI.**

Jeden z prvých investorov do Anthropic vyjadril obavy vo Financial Times. Verejná časť uvádza jeho názor bez nových podporných údajov.

Zdroj: https://www.ft.com/content/d7447077-db41-4790-8a3f-ba792c1fad45
