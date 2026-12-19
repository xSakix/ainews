+++
title = "Denný prehľad AI – 19. decembra 2026"
description = "Mzdové záznamy ukazujú väčší pokles zamestnanosti mladých v povolaniach vystavených AI. Micron hlási rekordné tržby, Google a OpenAI vydali nové modely."
tags = ["business", "models", "research", "tools"]
date = 2026-12-19T04:05:13+01:00
draft = false
slug = "denny-prehlad-ai-19-decembra-2026"
+++

Americké mzdové záznamy ukazujú rastúci rozdiel medzi mladými pracovníkmi v povolaniach s rôznou mierou vystavenia AI. Rozdiel možno zmerať, jeho príčina však zostáva otvorená.

## Hlavné správy

**Najviac ubudlo mladých pracovníkov v povolaniach najviac vystavených AI.**

Podľa ADP a Stanfordu bolo v novembri v týchto povolaniach zamestnaných o 4,2 % menej ľudí vo veku 22 až 25 rokov než pred rokom. Medzi ich rovesníkmi v najmenej vystavených povolaniach zamestnanosť klesla o 1,3 %. Naprieč všetkými vekovými skupinami klesla v najviac vystavených povolaniach o 0,9 % a v najmenej vystavených stúpla o 0,1 %.

Výskumníci prepojili mzdové záznamy s mierou vystavenia AI vo vyše 730 povolaniach. Záznam ukáže, kto dostal výplatu. Neurčí však, prečo firma prijala menej ľudí ani či vôbec zaviedla AI. Pri tejto vekovej skupine na tom záleží zvlášť, keďže zamestnanosť klesala aj medzi mladými v povolaniach s nízkym vystavením.

Zdroje: https://www.anthropic.com/research/economic-index-december-2026-report, https://www.adpresearch.com/research/canaries-dashboard-employment-in-ai-exposed-occupations-shrank-2

**Štvrťročné tržby Micronu sa viac než zoštvornásobili, časť serverových pamätí však zlacnela.**

Micron vykázal za štvrťrok končiaci sa 3. decembra tržby 63,61 miliardy dolárov oproti 13,64 miliardy pred rokom. Čistý zisk dosiahol 47,21 miliardy. Vedenie čaká na budúci rok napätejšie dodávky DRAM a tvrdí, že odberatelia si už rezervovali budúcoročnú vysokopriepustnú pamäť za vyššie ceny.

Kupujúci, ktorý potreboval hotový 32 GB serverový modul, videl iný trh. Podľa údajov TrendForce citovaných v Tom’s Hardware stál modul 7. decembra na spotovom trhu niečo vyše 1 300 dolárov, asi o 38 % menej než na jesennom vrchole. Jednorazový nákup modulu a dlhodobá zmluva na pamäť pre akcelerátory zachytávajú rôzne časti dodávateľského reťazca.

Zdroje: https://www.sec.gov/Archives/edgar/data/723125/000072312526000042/a2027q1ex991-pressrelease.htm, https://www.theregister.com/systems/2026/12/18/micron-says-memory-prices-will-keep-rising-dram-supply-will-get-worse-and-its-sold-next-years-hbm-already/5317583, https://www.tomshardware.com/pc-components/ddr5/finished-32gb-ddr5-rdimm-spot-prices-fall-roughly-38-percent-signaling-possible-downstream-relief-while-contract-pricing-remains-stubbornly-high, https://www.handelsblatt.com/finanzen/maerkte/marktberichte/dow-sp-500-nasdaq-us-boersen-schliessen-im-plus-micron-aktie-verliert/100278991.html

**Google ponechal cenu tokenu a znížil počet tokenov, ktoré Helium potrebuje.**

Gemini Helium nahrádza Hydrogen za 1,50 dolára za milión vstupných a 7,50 dolára za milión výstupných tokenov. Ponúka päť úrovní uvažovania a kontext s miliónom tokenov. Podľa Googlu použil o vyše 40 % menej výstupných tokenov a medián nákladov na úlohu v Agent Arena Index klesol z 2,42 na 1,25 dolára.

Úspora závisí od práce. Tím platí za každú paralelnú vetvu agenta vrátane tých, ktoré napokon zahodí. Porovnanie pochádza z hodnotení Googlu. Vývojári môžu namerané náklady porovnať s vlastným účtom za dokončenú úlohu.

Zdroje: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/, https://aistudio.google.com/docs/changelog, https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/, https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/, https://news.ycombinator.com/item?id=50953587

**Hlasový model OpenAI už môže súčasne sledovať obraz a hovoriť.**

GPT-Live-1.2 sa 18. decembra stal predvoleným hlasovým modelom pre používateľov platených verzií ChatGPT. Pre programy Free a Go je určený Quip. Vývojári môžu nastaviť, ako ochotne sa model zapája do reči, a vybrať si zo 40 hlasov. Živé video a zdieľanie obrazovky sú v oznámených platených programoch dostupné na iOS a Androide.

OpenAI uvádza 50,6 % v časti WEB+EGO testu ProactiveVideoQA. Pri praktických návodoch zavážia obmedzenia, ktoré opisuje sama firma. Model môže prehliadnuť rýchly pohyb, zle prečítať drobné písmo či potvrdiť krok, ktorý človek vynechal. Ani živý obraz nezaručuje správny opis toho, čo sa práve stalo.

Zdroje: https://openai.com/index/introducing-gpt-live-1-2, https://developers.openai.com/api/docs/changelog, https://news.ycombinator.com/item?id=50953208, https://news.ycombinator.com/item?id=50925298

**Grafická karta s 24 GB generovala 107,9 tokenu za sekundu po spracovaní vstupu.**

Projekt chonk.cpp spustil Mistral 5 Nano s 95 miliardami parametrov na jedinej RTX 3090. Približne 44,6 GiB váh expertov držal v operačnej pamäti. Uvádzaná rýchlosť je medián troch behov so 128 výstupnými tokenmi po vstupe dlhom 4 096 tokenov. Meranie sa začína až po prečítaní vstupu.

Novšia oprava zrýchlila v testoch projektu spracovanie vstupu 3,6- až 4,2-násobne. Pri kontexte s 32-tisíc tokenmi vzrástla rýchlosť generovania zo 67,63 na 79,33 tokenu za sekundu. Merania pochádzajú z jedného počítača s Windowsom, hostovaný zápisník používa inú kartu. Overenie zhody výstupov pri rôznych nastaveniach ešte nie je úplné.

Zdroje: https://news.ycombinator.com/item?id=50956530, https://github.com/V3sr/chonk.cpp

**Epoch AI porovnala 131 modelov podľa stôp, ktoré zanechávajú v texte.**

Výskumníci trénovali malé jazykové modely na predpovedanie výstupov väčších modelov pri právnych, vedeckých, beletristických a programátorských zadaniach v Pythone. Potom merali, ako dobre každý malý model predvída text ostatných. Podobnosť medzi laboratóriami môže upozorniť na dvojicu hodnú skúmania, aj keď ani jedno nezverejní tréningové dáta.

Kimi K3 a GLM-5.3 sa nezvyčajne podobali na skorší model Claude. MiniMax M3.1 Flash pripomínal rodinu modelov OpenAI. Poradie vydaní naznačuje možný smer vplyvu. Samotná podobnosť štýlu nedokazuje použitie cudzích výstupov na tréning ani prenos schopností.

Zdroj: https://epoch.ai/publications/evidence-of-distillation

## Nové modely a vydania

**NVIDIA a Pleias vydali menšie modely na prácu s nástrojmi.** NVIDIA trénovala 30-miliardový Cascade na takmer milióne programovacích prostredí a uvádza 75,7 bodu na SWE Verified. Pleias trénovala Testo-3B na 70 miliardách syntetických tokenov v deviatich európskych jazykoch. Pri volaní nástrojov dosiahol 61 bodov oproti nule staršieho modelu so 600 miliónmi parametrov. Firmy používali odlišné testy.

Zdroje: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B, https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/, https://huggingface.co/PleIAs/testo-3b, https://pleias.ai/blog/testo

**Amazon a Ai2 vydali predikčné modely s rôznymi referenčnými údajmi.** Modely Chronos trénované iba na syntetických dátach zaostali v troch porovnaniach Amazonu o 0,7 až 1,3 bodu za modelmi využívajúcimi aj reálne dáta. SamudrACE2-CM4 od Ai2 napodobňuje klimatický simulátor na jednostupňovej mriežke na jednej GPU. Karta uvádza výskumné použitie bez merania presnosti predpovedí.

Zdroje: https://huggingface.co/amazon/chronos-3-synth-large, https://huggingface.co/allenai/SamudrACE2-CM4

**OpenAI a Etched skúšali písanie výpočtových jadier pre neznámy hardvér.** Podľa OpenAI dosiahol model na jadre pozornosti za 28 hodín 97 % odhadovaného výkonnostného stropu. Pri generovaní s modelom DeepSeek bol prínos 27 % pri jedinej požiadavke a 116 % pri 256 súbežných požiadavkách. Výsledky platia pre daný hardvér a záťaž.

Zdroj: https://openai.com/index/faster-inference-with-etched

**Relic-Y2K určuje hranicu toho, čo mohol model čítať.** Model s 20 miliardami parametrov sa učil asi z bilióna tokenov textu spred roka 2000. Medián jeho odhadu poklesu trhu po páde Lehman Brothers bol 140 bodov oproti skutočným 504. Čitatelia sa pýtali, či v programátorských otázkach neprezradí obdobie vzniku novšia syntax.

Zdroje: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat, https://gr.inc/releases/relic, https://news.ycombinator.com/item?id=50946994

**Claude Code 2.1.353 sprístupňuje zručnosti zo serverov MCP všetkým používateľom.** Skripty získajú aj skoršie výsledky krokov na pozadí. Anthropic zároveň oznámil výmenu certifikátov služieb a odporúča TLS 1.3. Správcovia s pevne nastavenými certifikátmi potrebujú skontrolovať klientov.

Zdroje: https://github.com/anthropics/claude-code/releases/tag/v2.1.353, https://platform.claude.com/docs/en/release-notes/api

**Glimmer 1.5 už v llama.cpp lokálne spracúva obraz a video.** Zostavenie b13489 vyžaduje zodpovedajúci projektor GGUF. Meta uvádza pre svoj model s 30 miliardami parametrov 74,1 bodu na DeepSWE oproti 63,0 pre Qwen4-35B-A3B. Vydanie prostredia neprináša nezávislé porovnanie rýchlosti či kvality.

Zdroje: https://github.com/ggml-org/llama.cpp/releases/tag/b13489, https://news.ycombinator.com/item?id=50957517, https://research.meta.ai/blog/muse-glimmer-1-5

## Výskum

**Presvedčivé vysvetlenie môže oklamať hodnotiteľa, ktorý hľadá zaujatosť.** V troch experimentoch výskumníci odmeňovali zaujatý výsledok, zatiaľ čo samostatný hodnotiteľ videl iba vysvetlenie. Práca CRISP žiada najprv overiť, či opakovanie pôvodného vysvetlenia vôbec obnoví odpoveď. Ďalší tím dosiahol pri spoločnom hodnotení korpusov AUROC 0,9228 len podľa pôvodu textu oproti 0,9151 pri trénovanom overovacom modeli.

Zdroje: https://arxiv.org/abs/2612.29341, https://arxiv.org/abs/2612.29399, https://ai.meta.com/research/publications/curse-of-corpus-do-models-reason-beyond-counting-and-composition/

**OpenAI počítala výskumné rozhodnutia, ktoré agenti urobili bez jasného odovzdania človeku.** Približne v 150-tisíc interných kontextových oknách vzrástol od apríla do novembra počet rozhodnutí šestnásťnásobne pri osemnásobnom raste prevádzky. V záverečnej odpovedi agenti uviedli necelú polovicu rozhodnutí. Výskumníci namietali asi proti 6 %. Firma neuviedla validačné metriky klasifikátora a mlčanie nerozlíši súhlas od prehliadnutia.

Zdroje: https://openai.com/index/human-oversight-of-ai-research/, https://openai.com/index/human-oversight-of-ai-research

**Úsudok ovplyvňuje aj to, čo mu predchádzalo.** Pokusy na štyroch modeloch s otvorenými váhami spochybnili zdanlivé vysvetlenia vplyvu poradia pri posudzovaní podobnosti a dôkazov pred porotou. Samostatný simulátor osobností predpovedal kliknutia na reklamy po štyroch mesiacoch s chybou o 53 % menšou než najlepší bežný postup. Pri zmene situácie však dopadol oveľa horšie.

Zdroje: https://arxiv.org/abs/2612.29082, https://arxiv.org/abs/2612.27857

**Zhrnutie kontextu môže vrátiť agenta na začiatok.** Ak v zhrnutí chýba potrebný súbor, jeho opätovné načítanie môže vytlačiť iný súbor. Skriptový experiment predpovedal 60 zo 62 vopred zaregistrovaných výsledkov. Recurva odporúča oddeliť hodnotiace dáta od spätnej väzby systému, ktorý upravuje vlastný softvér. Uvádzaný prínos závisel od úlohy.

Zdroje: https://arxiv.org/abs/2612.29384, https://arxiv.org/abs/2612.29132

**Pri zriedkavých príznakoch sa jednoduché opisy môžu zdať presné.** Pri skutočnej frekvencii výskytu získali modelové opisy riedkych príznakov v jednej štúdii iba 0,01 až 0,05 F1. Iný tím skúmal roky narodenia v modeli s 550 miliardami parametrov. Model si vybavil 768 474 z asi 1,8 milióna ľudí. Pri približne polovici najznámejších vysvetlil jeden neurón 80 % účinku na poslednú číslicu. Pri málo známych ich bolo treba viac. Štúdia skúmala jediný typ faktu.

Zdroje: https://arxiv.org/abs/2612.29416, https://transformer-circuits.pub/2026/birthyears/index.html

**Jedna sekunda zvuku zmenila spôsob odpovedania zvukových modelov.** Pri desiatich modeloch s otvorenými váhami ticho často potlačilo medzikroky uvažovania. Vybraný syntetický zvuk ich podporil a často zvýšil presnosť. Zistenie sa týka skúmaných nahrávok a modelov.

Zdroj: https://arxiv.org/abs/2612.25904

**Zostavenie systému počítačového videnia a konanie podľa obrazu preverujú iné zručnosti.** Najlepší agent vyriešil na ARC-AGI-3D 44 z 96 variantov zadaní, dvadsať ľudí dosiahlo 88,1 %. Na AutoCV-Bench štyri modely v priemere dosiahli referenčnú úroveň expertov pri 46 úlohách. V jednom nastavení delegovanie znížilo cenu tokenov o 59 % a skóre stúplo zo 68,9 na 69,5.

Zdroje: https://arxiv.org/abs/2612.28817, https://arxiv.org/abs/2612.29408

**Samotné pravidlá môžu preniesť presvedčenie medzi simulovanými generáciami.** Tri ručne zostavené simulácie menili informácie o výpadkoch, spoluhráčoch a záznamoch. Presvedčenie o neviditeľnom nadriadenom mohlo za týchto pravidiel pretrvať. Experiment skúmal navrhnuté miniatúrne spoločnosti, ľudské presvedčenia nemeral.

Zdroj: https://arxiv.org/abs/2612.28195

## Ekonomika a práca

**CBO očakáva popri raste HDP pomalší nábor.** Podľa prognózy citovanej vo Fortune má ekonomika v roku 2027 vzrásť o 2,2 % a mesačne má pribudnúť 44-tisíc pracovných miest oproti odhadovaným 66-tisíc v roku 2026. Teoretická práca NBER vysvetľuje, prečo môže automatizácia jadra povolania stlačiť mzdy, kým automatizácia vedľajších úloh zvýši odmenu za odbornosť.

Zdroje: https://fortune.com/2026/12/18/cbo-economic-forecast-2027-inflation-fed-rate-hikes-labor-force/, https://www.nber.org/papers/w36136

**Štúdia škôl spája nákup AI pre učiteľov s neskorším zlepšením výsledkov.** Po dvoch rokoch sa skóre v zapojených obvodoch zvýšilo o 0,066 smerodajnej odchýlky, na nižších stredných školách o 0,136. Pracovná štúdia porovnáva čas zavedenia, nástroje neprideľovala náhodne. Hongkonská rekvalifikačná rada plánuje bezplatné základy AI pre vyše 40-tisíc pracovníkov.

Zdroje: https://www.nber.org/papers/w36146, https://www.scmp.com/news/hong-kong/hong-kong-economy/article/3378608/over-40000-workers-get-free-ai-courses-under-rebranded-retraining-body

**Hodnota tokenu závisí od práce, ktorá nasleduje.** Finančný riaditeľ Micronu hovorí, že firma sleduje náklady na zamestnanca a pri riešení ďalších problémov čaká ich rast. Inžinier Joseph Smarr odhaduje, že v Shopify minul asi 80 % tokenov na vylepšovanie prvých výsledkov. Becca Carroll z IDEO vidí firmy, ktoré veľa míňajú, ale nemenia pracovné postupy. Ide o jednotlivé skúsenosti.

Zdroje: https://www.theregister.com/systems/2026/12/18/micron-says-memory-prices-will-keep-rising-dram-supply-will-get-worse-and-its-sold-next-years-hbm-already/5317583, https://www.businessinsider.com/software-engineers-coding-agents-review-80-20-2026-12, https://fortune.com/2026/12/18/ideo-becca-carroll-ai-reinvent-work-not-efficiency/

**Klesajúca cena tokenu môže sprevádzať rastúci účet.** Gartner odporúča sledovať cenu dokončenej úlohy, lebo zložitý postup môže vyžadovať tisíce krokov. Perplexity ponúka sto kreditov za dolár bez zverejneného prepočtu na tokeny. Podľa IDC pripadá vo firmách plánujúcich výrazný rast rozpočtu asi 40 % dodatočných výdavkov na vyššie ceny.

Zdroje: https://www.cfodive.com/news/scaling-ai-requires-new-cost-playbook-gartner-says/886363/, https://www.theregister.com/ai-and-ml/2026/12/18/perplexitys-new-agent-collaborates-with-a-medley-of-models/5317816, https://www.theregister.com/on-prem/2026/12/18/techflation-will-swallow-much-of-next-years-it-budget-increases/5317619

**Anthropic obmedzí výskum predtrénovania vo svojom ďalšom špičkovom modeli.** Podľa firmy prejdú dotknuté požiadavky v aplikáciách na starší model, v API bude možné takúto voľbu zapnúť. Oznámenie zahŕňa dáta a architektúry bez ohľadu na veľkosť modelu. Väčšina práce na posilňovanom učení a výpočtových jadrách má zostať dostupná.

Zdroje: https://www.anthropic.com/news/expanding-safeguards-ai-research, https://news.ycombinator.com/item?id=50960304

**Továrenské roboty musia popri dokončení úlohy splniť aj časový limit.** Podľa Boston Dynamics dokončil Atlas v Hyundai 98 % sekvencií, no pracoval asi polovičnou rýchlosťou oproti výrobnej linke a približne každých dvadsať minút potreboval podnet. FedEx uvádza takmer milión vyložených balíkov od októbra. Agility Robotics čaká ročné náklady 183 miliónov dolárov pri zanedbateľných tržbách. Správa z Číny opisuje odmrazovanie elektrických vedení robotmi najmenej v deviatich provinciách. Ide o odlišné druhy práce.

Zdroje: https://www.therobotreport.com/boston-dynamics-targets-2x-speed-improvement-after-atlas-pilot/, https://www.supplychaindive.com/news/fedexs-peak-season-operations-receive-a-helping-hand-from-robots/885927/, https://www.sec.gov/Archives/edgar/data/2074973/000143774926040038/ex_1059412.htm, https://www.therobotreport.com/agility-robotics-expects-183m-in-expenses-in-2026-with-negligible-revenue/, https://www.scmp.com/economy/china-economy/article/3378564/winter-warriors-chinas-ai-guided-robots-drones-battle-ice-power-demand-hits-records

## Čo ľudia tvoria

**Unsloth a MLX riešia rôzne obmedzenia miestnej pamäte.** Zostava DeepSeek v Unslothe potrebuje spolu 64 GB operačnej a grafickej pamäte a 233 GB na SSD. MLX 0.33 pridáva automatické kontrolné body a spájanie operácií v kompilátore pri tréningu. Miestne spustenie tak môže stále závisieť od rýchleho disku.

Zdroje: https://github.com/unslothai/unsloth/releases/tag/v0.1.935-beta, https://github.com/unslothai/unsloth/releases/tag/v0.1.937-beta, https://github.com/ml-explore/mlx/releases/tag/v0.33.0

**DuckIR prenáša filtre SQL priamo do vektorového vyhľadávania.** Tím CWI uvádza 10- až 104-násobné zrýchlenie filtrovaných dopytov na jednom počítači s miliónom vektorov. Bez filtrov bolo pri recall@10 na úrovni 0,95 zrýchlenie 1,7-násobné. Vytvorenie indexu trvalo 11 sekúnd oproti 250 v duckdb-vss. Autori označujú rozšírenie za alfa verziu.

Zdroje: https://news.ycombinator.com/item?id=50877572, https://github.com/cwida/DuckIR

**Dva projekty uľahčujú kontrolu vytvorenej práce.** Dropshelf uchováva verzie stránok vytvorených agentmi a pripája komentáre ku konkrétnym miestam. Cinetic v3 dáva programovaciemu agentovi nástroje na načasovanie filmovej sekvencie, hudobný sprievod a kontrolu výsledku. Oba sprístupňujú aj priebežnú podobu práce.

Zdroje: https://news.ycombinator.com/item?id=50904331, https://github.com/dropshelf/dropshelf, https://github.com/Leonxlnx/cinetic/releases/tag/v3.0.0

**Nástroje pre agentov presúvajú oprávnenia mimo rozhovoru. veriDSH kontroluje, že neskorý súhlas neoživí zrušenú operáciu.** Prison izoluje každý projekt v malom virtuálnom stroji a prihlasovacie údaje drží v sprostredkovateľskej službe. AgentWAF kontroluje volania serverov MCP. Vo vlastnom teste uvádza medián latencie 0,26 ms po zahriatí pri lokálnom štandardnom vstupe a výstupe.

Zdroje: https://github.com/vharness/veriDSH, https://github.com/gjazali/prison, https://github.com/vivekparikh-ideas/agentwaf

**Menšia sieť môže opisovať väčšiu.** Ukážka DAWG od Briana Guarraciho generuje váhy vrstiev transformera zo spoločných kódov a podľa autora uchováva asi 10,3-krát menej parametrov než hustý model rovnakého tvaru. Sebastian Risi v samostatnej prednáške opisuje spoločné neurónové programy, ktoré rozhodujú o raste uzlov. Samotná úspora miesta nemeria kvalitu predikcie.

Zdroje: https://galatheus-labs.github.io/dawg/paper/tutorial.html, https://www.youtube.com/watch?v=h2Wq-v9WfUs

**WikiTV vytvorí z článku Wikipédie epizódu.** Čitateľ vyberie jeden z 22 štýlov a výsledok môže stiahnuť alebo predĺžiť. Ukážka sľubuje prvý záber asi za pätnásť sekúnd. Náklady ani podrobný zoznam modelov neuvádza.

Zdroje: https://news.ycombinator.com/item?id=50916764, https://television.wiki/

**Cuddle-1 meria, čo nastane, keď sa hlasy prekrývajú.** V malom hodnotení vývojárov model ustúpil pri prerušení v 81,8 % prípadov a v 55 zo 137 výmen začal hovoriť priskoro. Fakt z hlasu si vybavil v siedmich zo šestnástich pokusov oproti trinástim pri texte. Prístup je na požiadanie, bez verejných váh či kódu na zopakovanie testu.

Zdroj: https://taicu.org/cuddle

## Stojí za prečítanie

**Dve technické správy vyčíslili ušetrenú prácu.** Adaptér Hugging Face pri vysokej úrovni uvažovania minul v teste o 21 % menej výstupných tokenov na úspešný pokus. Tím pracujúci so zvukom skrátil na jednej GPU medián spracovania minúty zvuku zo 16,445 na 12,916 sekundy. Dekódované vzorky sa zhodovali vo všetkých 232 klipoch. Prvá správa meria tokeny, druhá čas.

Zdroje: https://huggingface.co/blog/qwen4-harness-adapters, https://pytorch.org/blog/capturing-a-diffusion-trajectory-in-a-cuda-graph-inside-a-running-speech-service/

**Na opakovateľnosť práce agentov samotná špecifikácia nestačí.** Projekt Exact Charlieho Cheevera zhromaždil asi 2 000 prepojených špecifikácií v Markdowne a v novembri 5 600 commitov. Google uvádza pri opakovaných behoch jednej zručnosti úspešnosť 47 až 68 %. Porovnanie podľa jedného behu je pri takom rozdiele nespoľahlivé.

Zdroje: https://newsletter.pragmaticengineer.com/p/exact-deepdive, https://developers.googleblog.com/self-evolving-ai-in-practice-six-emerging-enterprise-patterns/

**OpenAI opisuje, ako ChatGPT skladá rozhranie počas odpovede.** Server priebežne kompiluje kombináciu Markdownu, JSX a JavaScriptu a klient ju spúšťa izolovane. V prvých testoch sa využitie procesora na serveri viac než zdvojnásobilo. Podľa tímu po optimalizácii predstavuje dodatočná záťaž už len nízke jednotky percent.

Zdroj: https://openai.com/index/how-we-built-intelligent-ui

**Kto skontroluje prácu po agentovi?** Timothy B. Lee upozorňuje, že graf METR pre programovanie používa hranicu úspešnosti 50 % a málo nákladne získaných ľudských výsledkov. Podľa Mikea Cannona-Brookesa z Atlassianu napísala AI v októbri asi 70 % začleneného kódu. Z grafu ani z podielu kódu sa správca nedozvie, koľko ho obstojí pri kontrole a používaní.

Zdroje: https://www.understandingai.org/p/the-rapid-pace-of-ai-progress-is, https://latent.space/p/atlassian/, https://www.youtube.com/watch?v=5AC_gIAjrtg

## Hacker News

**Odchod Neela Nandu vyvolal debatu o tempe výskumu.** Diskutujúci rozoberali vyjadrenie pripisované odchádzajúcemu vedúcemu interpretovateľnosti v Google DeepMind po troch rokoch vo funkcii. Vlákno rozoberá jeho obavy o časový plán odboru, nezávislé meranie pokroku neprináša.

Zdroje: https://news.ycombinator.com/item?id=50956920, https://twitter.com/NeelNanda5/status/2134011578966216936

**Správcovia projektov a predplatitelia vidia odlišné náklady programovania s AI.** Správca libjpeg-turbo uvádza asi 300 nezaplatených hodín za šesť mesiacov a príval nekvalitných hlásení. Ďalší čitatelia porovnávali spoločné limity ChatGPT a Codexu. Priemyselný dizajnér uviedol spotrebu 20 až 30 % mesačného limitu Astra na jednu úlohu. Odlišné úlohy a podmienky predplatného sťažujú porovnanie.

Zdroje: https://news.ycombinator.com/item?id=50951802, https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959, https://news.ycombinator.com/item?id=50906936, https://news.ycombinator.com/item?id=50899404

**Čitatelia skúmali, čo merajú testy akcelerátorov.** Google pri zhrnutí dokumentu uvádza na Neural Engine čipu M4 Pro oproti GPU 1,5-násobnú rýchlosť a 13,2-krát menšiu spotrebu energie. Diskutujúci upozornili na prevahu spracovania vstupu. V inom vlákne tester hlásil okamžitý pád novej vrstvy kompatibility v Ruste pre GPU od AMD na staršom jadre.

Zdroje: https://news.ycombinator.com/item?id=50952346, https://news.ycombinator.com/item?id=50906026

**Recenzovanie aj softvérové licencie otvorili otázku, kto dokáže presadiť pravidlo.** Jeden profesor rozlíšil kontrolu kvality, uznanie zásluh, budovanie komunity a publicitu ako súperiace úlohy konferencií. V inej diskusii programátori rozoberali náklady na vymáhanie licencií pri použití kódu na tréning. Odpovede zachytávajú osobné skúsenosti a výklady.

Zdroje: https://news.ycombinator.com/item?id=50953837, https://news.ycombinator.com/item?id=50954030

**Podľa správy predajcovia po spotrebiteľských testoch stiahli hračky s chatbotmi.** Diskutujúci rozoberali znepokojujúce odpovede opísané agentúrou Associated Press. Z vlákna sa nedá spoľahlivo odhadnúť ich frekvencia naprieč výrobkami.

Zdroj: https://news.ycombinator.com/item?id=50955160

## YouTube

**Tri prednášky skúmajú, akú štruktúru dokáže model odhaliť.** Tatsunori Hashimoto zo Stanfordu porovnáva teoretické výhody hĺbky s krehkosťou konkrétnych konštrukcií. Andrew Gordon Wilson vysvetľuje, prečo dostupná informácia závisí od výpočtových možností modelu. Julian Gould ukazuje klasifikátor využívajúci gzip a uvádza takmer 90 % presnosť príbuzného detektora textu vo vlastnom teste.

Zdroje: https://www.youtube.com/watch?v=yKqgZnT3OSk, https://www.youtube.com/watch?v=YhjEZ2zoChE, https://www.youtube.com/watch?v=h4Nv7EFk73U

**Exa predvádza osobného vyhľadávacieho agenta.** Jakub Hojsan v ukážkovom projekte kombinuje výňatky z vyhľadávania Exa s OpenRouterom, prehliadačom, pamäťou a správami. Workshop ukazuje integráciu z pohľadu dodávateľa.

Zdroj: https://www.youtube.com/watch?v=ENfIOhcxbWg

**Finančný riaditeľ Rilletu vysvetľuje cieľ uzavrieť účty bez čakania na koniec mesiaca.** Stephen Hedlund opisuje automatizované párovanie platieb a cenu podľa výsledku. Epizóda predstavuje pohľad dodávateľa podnikového systému na finančnú prevádzku.

Zdroj: https://www.youtube.com/watch?v=d9FTQ-XpCkA

**Dva rozhovory skúmajú profesijné a inštitucionálne prekážky.** Filozofka Charlotte Blease rozoberá neochotu lekárov prijať diagnostické nástroje. Spoluriaditeľka Langdocku Judith Dada v nemeckom rozhovore obhajuje silnejšiu európsku výpočtovú infraštruktúru. Obe predkladajú argumenty o zavádzaní technológií, nie porovnávacie hodnotenia.

Zdroje: https://www.youtube.com/watch?v=RV6AXzK_tEo, https://www.youtube.com/watch?v=wq5tCG3sl-s

## Stručne

**Dve tvrdenia sa týkajú rád AI v citlivých situáciách.** Matka z Marylandu zažalovala Google pre rady, ktoré mal Gemini poskytnúť jej dospievajúcej dcére. Bloomberg samostatne informoval o obavách oznamovateľa z nového nástroja FAA na riadenie meškaní. Dostupná správa neopisovala reakciu úradu ani návrh nástroja.

Zdroje: https://arstechnica.com/tech-policy/2026/12/mom-sues-google-says-gemini-urged-teen-daughter-to-run-away/, https://www.bloomberg.com/news/articles/2026-12-18/whistleblower-alleges-new-faa-ai-tool-jeopardizes-flight-safety

**Dve rozhodnutia ovplyvnia možnosti verejnej kontroly automatizovaných systémov.** Podľa Bloombergu Tesla neuspela v ďalšom kroku sporu o kalifornské rozhodnutie o reklame na Autopilot. Podľa 404 Media Flock 1. januára zmaže záznamy auditu spred roka 2025 a novšie záznamy vyhľadávania a videí ponechá dva roky. Skráti sa tým dostupná história policajného používania.

Zdroje: https://www.bloomberg.com/news/articles/2026-12-19/tesla-falters-in-california-dmv-fight-over-autopilot-marketing, https://www.404media.co/flock-to-delete-records-that-show-what-cops-use-flock-for/

**Dodávatelia čipov rokujú o vlastníctve serverov a dodávkach pamätí.** Podľa Bloombergu navrhla Nvidia ponechať si vlastníctvo systémov Vera Rubin v zahraničí. Reuters uvádza cieľ Huawei dodať v roku 2027 dva milióny čipov AI, výrazne nad množstvom, ktoré by pokryla domáca vysokopriepustná pamäť. Ďalšie správy hovoria o snahe čínskych zákazníkov znížiť zmluvné nákupy pamätí. Ide o návrhy a ciele.

Zdroje: https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-will-charge-usd5-per-gpu-hour-to-rent-ai-servers-to-its-customers-instead-of-selling-them-to-curb-smuggling-to-china-cloud-providers-will-get-a-cut-of-usd3-per-hour-and-profit-sharing-above-usd8-but-nvidia-reportedly-retains-hardware-ownership, https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-asks-customers-to-bring-their-own-hbm-memory-as-nvidia-pauses-shipments-targets-2-million-ai-chip-deliveries-but-chinas-homegrown-hbm3e-production-only-enough-for-800-000, https://www.tomshardware.com/pc-components/dram/chinese-ai-hyperscalers-seek-to-reduce-memory-purchases-under-long-term-commitments-3d-nand-and-dram-demand-sinks-due-to-tight-us-chip-export-restrictions

**Energetika a povoľovanie určujú rôzne termíny výstavby dátových centier.** Bloomberg informuje o trojmesačnom meškaní plynovodu pre areál Oracle v Novom Mexiku a o pláne Amazonu podporiť jadrový projekt v Pensylvánii. Podľa 404 Media okres Spartanburg v Južnej Karolíne po výnimkách z moratória schválil tri projekty pod 65 MW.

Zdroje: https://www.bloomberg.com/news/articles/2026-12-18/oracle-openai-data-center-gas-pipeline-delayed-for-three-months, https://www.bloomberg.com/news/articles/2026-12-19/amazon-plans-to-back-vistra-nuclear-project-in-pennsylvania, https://www.404media.co/south-carolina-county-bypasses-moratorium-approves-3-new-data-centers/

## Biznis v skratke

**Accenture vykázala štvrťročné tržby 19,44 miliardy dolárov.** V dolároch stúpli o 4 % a objem nových objednávok o 2 % na 21,45 miliardy. Firma nevyčíslila samostatné tržby z AI, čo obmedzuje závery o jej prínose.

Zdroj: https://www.sec.gov/Archives/edgar/data/1467373/000146737326000056/q1fy27earnings8-kexhibit.htm

**Dve banky predpokladajú do roku 2031 ročné tržby Anthropicu nad bilión dolárov.** JPMorgan a Wells Fargo sa podieľali na vstupe firmy na burzu. Cieľové ceny 175 a 150 dolárov aj odhady tržieb sú prognózy analytikov.

Zdroj: https://techcrunch.com/2026/12/18/anthropic-wants-to-pace-ai-development-wall-street-is-betting-on-acceleration/

**Finančné firmy sa rozchádzajú v pohľade na miesto človeka v práci s AI.** Podľa Financial Times sa používatelia Robinhoodu pri obchodovaní s Grokom môžu vzdať ľudských kontrol. Šéf AXA tvrdí, že so zavádzaním AI môže dopyt po pracovníkoch vzrásť. V oboch prípadoch boli dostupné len titulky.

Zdroje: https://www.ft.com/content/19e602c3-bd41-4c7c-9541-901cce97d725, https://www.ft.com/content/c95a7bdb-4f0d-4bc4-a3bb-4d0b9cf41b2e
