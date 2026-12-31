+++
title = "Denný prehľad AI – 31. decembra 2026"
description = "Len jedna z 24 štúdií o strate zručností zisťovala zdravotné znevýhodnenie. Končia sa úvodné ceny modelov Flash a Ant vydal model, ktorý kontroluje vlastné návrhy."
tags = ["research", "business", "models", "projects"]
date = 2026-12-31T04:01:54+01:00
draft = false
slug = "denny-prehlad-ai-31-decembra-2026"
+++

## Hlavné správy

**Len jedna z 24 štúdií o strate zručností pri používaní AI zisťovala zdravotné znevýhodnenie.**

Travis Gilly skúmal, koho vedci zahrnuli do pokusov, pri ktorých ľuďom poskytli nástroj AI, potom im ho odobrali a merali ich samostatný výkon. Z 24 skúmaných štúdií uviedlo 18 vek a 17 rod účastníkov. Jediná zaznamenávala zdravotné znevýhodnenie a uviedla troch takýchto účastníkov.

Samostatná skúška môže odhaliť, že študent prenechal asistentovi práve tú prácu, ktorú sa mal naučiť. Čo však so študentom, ktorý argumentu rozumie a potrebuje pomoc pri jeho písomnom usporiadaní? Odobratie pomôcky môže znovu odhaliť pôvodnú prekážku bez toho, aby učiteľ zistil, či študent argument pochopil. Podľa Gillyho musia školy tieto prípady rozlíšiť, keď rozhodujú o podpore jednotlivca.

Autor preprintu skúmal vykazovanie údajov. Nevypočítal, koľko ďalších účastníkov malo znevýhodnenie, a nedoložil prípad, keď by študent v dôsledku takéhoto výskumu prišiel o podporu.

Zdroj: https://arxiv.org/abs/2612.45664

**Úvodné ceny modelov Flash od Googlu sa končia 31. decembra.**

Pri modeloch Gemini 3.8 Flash a 3.6 Flash stúpne 1. januára štandardná cena vstupu z 0,75 na 1,50 dolára za milión tokenov. Výstup zdražie z 3,75 na 7,50 dolára. Úloha s miliónom vstupných a 100 000 výstupnými tokenmi by po novom stála 2,25 namiesto 1,125 dolára.

Samostatnú položku tvorí opakované použitie uloženého kontextu. Aj jeho sadzba sa zdvojnásobí, z 0,075 na 0,15 dolára za milión tokenov. Google termín zverejnil už pri zavedení úvodných cien.

Zdroj: https://ai.google.dev/gemini-api/docs/pricing

**Otvorený model spoločnosti Ant navrhuje a kontroluje vlastné odpovede.**

LLaDA3.0-Air-Preview navrhne niekoľko tokenov naraz a celý blok skontroluje v jednom priechode. Obe úlohy využívajú tie isté váhy. Prevádzkovateľ tak nepotrebuje ďalší model na návrhy. Z celkových 124 miliárd parametrov sa pri jednom tokene aktivuje približne 5,5 miliardy.

Ant porovnal dva spôsoby prevádzky toho istého modelu pri rovnakej číselnej presnosti. V šiestich všeobecných testoch bola nová metóda celkovo 3,27-krát rýchlejšia. Pri úlohách agentov sa údaj o 2,44-násobnom zrýchlení vzťahuje na kroky modelu. Používateľ čakajúci na pomalý nástroj pocíti menší rozdiel. Predbežná verzia s licenciou MIT vyžaduje upravenú vetvu SGLang.

Zdroj: https://huggingface.co/inclusionAI/LLaDA3.0-Air-Preview

**Programátorský agent vytvoril klasifikátor obrázkov, ktorý prekonal AlexNet.**

Jiayi Weng poveril programátorského agenta úpravami programu na rozpoznávanie obrázkov. Výsledných 237 riadkov kódu pri klasifikácii extrahuje príznaky obrazu a kombinuje ich pomocou hrebeňovej regresie. Podľa Wenga prvá predpoveď správne označila 66 % validačných obrázkov ImageNet. AlexNet dosiahol 56,5 % a ResNet-18 dosiahol 69,8 %.

Výsledný program neobsahuje neurónovú sieť, hoci ho pomohol napísať a vybrať veľký model. Kód je verejný. Porovnanie hodnotí vybraný klasifikátor a nezahŕňa náklady na predchádzajúce úpravy agenta.

Zdroje: https://trinkle23897.github.io/beating-neural-nets/, https://github.com/Trinkle23897/beating-neural-nets, https://news.ycombinator.com/item?id=51115249

**Meta a AMD skrátili čas na token za cenu menšej pamäte na kontext.**

Inžinieri prepísali operácie modelu Muse Spark Open pre osem kariet AMD MI350X. Pri jedinej požiadavke vytvorili token za 3,59 milisekundy oproti 9,34 v pôvodnom SGLang. Pri dávke 64 požiadaviek sa rozdiel zmenšil na 20,47 oproti 25,38 milisekundy. V piatich skúškach presnosti sa rozdiely zmestili do uvádzanej neistoty.

Rýchlejšia verzia rozmiestňuje časť váh medzi zariadenia inak. Po načítaní zaberajú na každej karte 186,5 GB oproti pôvodným 87,4 GB. V celom systéme tak zostalo miesto na 3,1 milióna tokenov kontextu namiesto 19,2 milióna. Pri dlhých rozhovoroch záleží prevádzkovateľovi na oboch údajoch.

Zdroj: https://pytorch.org/blog/faster-muse-spark-open-decoding-on-amd-mi350x-with-tlx-kernels/

## Nové modely a vydania

**Dva modely prostredia ponúkajú rôzne možnosti pohybu.**

Mundus Dev v rýchlom režime vytvorí statickú scénu asi za minútu na 24 GB karte RTX 4090. Väčšina scén znesie posun len o 0,5 až 1,5 metra od pôvodného pohľadu. Elysium prijíma pokyny počas prehrávania videa. Jeho 16,6 GB adaptér potrebuje základný model a podlieha územným obmedzeniam jeho licencie.

Zdroje: https://huggingface.co/speridlabs/mundus-dev, https://arxiv.org/abs/2612.45408, https://huggingface.co/OpenGWM/GWM-Elysium-v1

**DreamLite2 vytvára obrázky priamo v telefóne.**

ByteDance na iPhone 17 Pro uvádza 1,9 sekundy na štvorcový obrázok so stranou 1 024 pixelov a 2,8 sekundy na úpravu. Maximálna spotreba pamäte dosiahla 1,8 až 2,5 GB. Licencia vylučuje komerčné použitie.

Zdroje: https://arxiv.org/abs/2612.12225, https://huggingface.co/ByteDance/DreamLite2

**Naver a Ant merali vplyv softvéru, ktorý riadi ich agentov.**

Model OMNI od Naveru dokončil 88,3 % zo 692 úloh na kórejských weboch. Aj s dodatočnou kontrolou však dodržal pravidlá prevádzkovateľa len v 47,2 % prípadov. Ant pri rovnakom modeli uvádza o 24 až 35 % nižšiu spotrebu tokenov s prostredím AReaL oproti Codex CLI. Obe merania pochádzajú od vývojárov.

Zdroje: https://arxiv.org/abs/2612.43893, https://clova.ai/en/tech-blog/hyperclova-x-omni-from-ai-that-works-alone-to-ai-that-leads-a-team, https://www.inclusion-ai.org/blog/areal-harness-rsi, https://github.com/areal-project/AReaL-Harness

**Antigravity CLI sprístupnil údaje o kvótach.**

Aktualizácie Googlu z 29. a 30. decembra umožňujú zobraziť kvótu modelu vo vlastnom stavovom riadku. Poznámky k vydaniu uvádzajú tiež zmeny pri spustení a priebežnom prenose odpovede bez nameraných časov.

Zdroj: https://antigravity.google/docs/changelog

## Výskum

**Známa odpoveď môže zakryť chybu nástroja.**

Po chybnom výsledku nástroja uspeli tri modely v 45 % úloh z reálneho sveta a v 6 % ich fiktívnych obdôb. Iná štúdia po prerušení príkazu našla nepresné hlásenie v 144 z 226 prípadov. Výslovné uvedenie neistoty v kontrolovanom teste znížilo opakovanie vedľajších účinkov z 203 prípadov pri 315 behoch na 11 pri 314.

Zdroje: https://arxiv.org/abs/2612.47719, https://arxiv.org/abs/2612.46686

**Málo štúdií zopakovalo tréning, z ktorého vychádzal ich hlavný výsledok.**

Len 31 z 292 posudzovaných prác výslovne zopakovalo tréning posilňovaním pre hlavné porovnanie. Medián zlepšenia dosiahol 1,9 percentuálneho bodu. Autori odhadovali kolísanie z iných prác, preto aj menší rozdiel môže byť skutočný.

Zdroj: https://arxiv.org/abs/2612.47345

**Ďalší kontext môže zhoršiť vyhľadanie odpovede.**

Pri protichodných pasážach narástla spotreba tokenov odpovede až 17,9-násobne. Určenie zdroja znížilo náklady, ale nerozhodlo, ktorý zdroj má pravdu. V samostatnom umelom teste zvýšil pravdivý nesúvisiaci fakt podiel nesprávnych návrhov, ktoré Qwen3-14B prijal, z 57,1 na 91,3 %.

Zdroje: https://arxiv.org/abs/2612.47999, https://arxiv.org/abs/2612.47085

**Modely sa učia aj z používateľovej časti rozhovoru.**

Pri tréningu dvoch modelov Qwen na správach používateľov prechádzali naučené predpoklady aj do ďalších rozhovorov. V inom pokuse zníženie pozornosti venovanej predtým vybaveným hodnotám zlepšilo vyhľadanie aktualizovaných faktov pri 10 zo 14 modelov. Niekedy však potlačilo aj nezmenené údaje.

Zdroje: https://arxiv.org/abs/2612.47464, https://arxiv.org/abs/2612.48018

**Simulovaní kolegovia si vyberajú podobné časy a reagujú na tón poznámok.**

Všetkých 21 modelov v pokuse s plánovaním uprednostňovalo určité hodiny. V inom pokuse zvýšili znevažujúce poznámky v denníku tímu pri tesnom rozhodovaní podiel vynechaných kontrol zo 40 na 57 %. Pri agentoch s nástrojmi bol účinok menší.

Zdroje: https://arxiv.org/abs/2612.46851, https://arxiv.org/abs/2612.48035

**V hlásení modelu môže chýbať dôkaz, ktorý potrebuje človek pri kontrole.**

V dvoch rodinách modelov štýl písania vysvetlil časť signálu, ktorý sondy pripisovali vedomiu, že model prechádza hodnotením. Pri 240 párových scenároch malé modely vynechali rozhodujúci fakt v 44 % žiadostí o schválenie úloh, ktoré mali zastaviť.

Zdroje: https://arxiv.org/abs/2612.47083, https://arxiv.org/abs/2612.47438

**Opätovné čítanie pomáha nájsť informácie stratené v dlhom zadaní.**

FlipBack zlepšil priemernú presnosť dvoch malých modelov Qwen oproti priamej odpovedi relatívne o 40 a 43 %, pričom výpočet trval 1,67-krát dlhšie. Druhý tím obnovil uložené stavy vybraných riadkov vstupu a opravil 86,6 % chybných čítaní najmä v úlohách podľa šablóny.

Zdroje: https://arxiv.org/abs/2612.46736, https://arxiv.org/abs/2612.46915

**Simulované osoby sa líšia od ľudí, ktorých majú zastupovať.**

Desať modelov sa zhodlo s vnímaním pacientov v 52,6 až 57 % porovnaní s dvoma možnosťami. Osem modelov oproti 400 japonským dospelým precenilo vplyv žiadosti o spoločenský dotyk. Pri šiestich simulátoroch agentov výskumníci zistili, že zdanlivo spoločenské vzorce môžu vysvetľovať vlastnosti simulátora.

Zdroje: https://arxiv.org/abs/2612.46770, https://arxiv.org/abs/2612.46877, https://arxiv.org/abs/2612.46719

**Spôsob prevádzky mení odpovede modelu.**

V 61 kvantovaných súboroch sa presnosť posunula v mediáne o 0,6 bodu, ale náchylnosť ustúpiť používateľovi o štyri body. Pokračovanie v prerušenej odpovedi bez ďalšej správy používateľa zvýšilo úspešnosť kódu pri jedenástich modeloch o 31,5 bodu. V 48 pokusoch s úpravami váh agenti ľahšie presadili pravidlá než získali nové schopnosti uvažovania.

Zdroje: https://arxiv.org/abs/2612.47715, https://arxiv.org/abs/2612.47611, https://arxiv.org/abs/2612.44245

**Výsledky testov sa menia s obrazovými pomôckami aj dodatočným výpočtom.**

Štrnásť multimodálnych modelov malo v simulátore ťažkosti rozpoznať vlastné robotické rameno bez obrazového porovnania. V inom pokuse vývojári Dory2.0 4B uvádzajú, že štyri výpočtové slučky namiesto jednej zvýšili priemer v trinástich testoch zo 43,3 na 58,6.

Zdroje: https://arxiv.org/abs/2612.48206, https://arxiv.org/abs/2612.47240

**Podiel prác o bezpečnosti AI klesal nerovnomerne.**

Analýza 371 877 prác na arXive odhaduje o 0,86 bodu väčší pokles tam, kde bolo významnejšie financovanie od americkej Národnej vedeckej nadácie. Počet bezpečnostných prác pritom rástol. Odhad pochádza z preprintu.

Zdroj: https://arxiv.org/abs/2612.46833

**Pri bezchybnej hre sa dva varianty dámy končia remízou.**

Dvaja autori prepojili počiatočné pozície ruskej a brazílskej dámy s tabuľkami koncoviek pre vyše 600 miliárd pozícií. Ich certifikáty skontrolovalo viacero programov vrátane jedného formálne overeného v jazyku Lean.

Zdroj: https://arxiv.org/abs/2612.47009

## Ekonomika a práca

**Model trhu práce uprednostňuje pomalšiu automatizáciu pri ľuďoch uprostred kariéry.**

Starší pracovníci po strate miesta ťažšie obnovia pôvodný príjem, skôr však odídu do dôchodku. V modeli nastavenom podľa údajov z USA vychádzalo najpomalšie zavádzanie pri pracovníkoch uprostred kariéry. Poradie podľa autorov závisí od nastavenia modelu.

Zdroj: https://arxiv.org/abs/2612.44049

**Dve štúdie porovnali hlásenia agentov s nezávislými záznamami.**

V jednom startupe záznamy úplne potvrdili len 21 z 50 preverovaných incidentov. V inej štúdii s 1 296 pokusmi o opravu nezávislé skúšky správania zvýšili podiel správnych hlásení o úspechu zo 43,5 na 54,3 %. Druhá štúdia zahŕňala len 24 softvérových chýb.

Zdroje: https://arxiv.org/abs/2612.43023, https://arxiv.org/abs/2612.44815

**Sledované hudobné projekty využívajúce AI prišli na Spotify o poslucháčov.**

Soulless Music v decembri napočítal 18 projektom 4,9 milióna mesačných poslucháčov oproti júnovým 14,3 milióna. Po zarátaní najväčšieho projektu pokles klesol zo 66 % na približne 42 %. Prehľad zahŕňa vlastný katalóg a meria poslucháčov, nie prehratia.

Zdroje: https://soullessmusic.com/articles/biggest-ai-artists-december-2026, https://news.ycombinator.com/item?id=51113632

**Musk spochybnil vysvetlenie, kto zamestnancom odobral prístup ku Claude.**

Podľa denníka New York Times využívali inžinieri SpaceX výstupy Claude na tréning modelu Grok a po námietkach Anthropicu prišli o prístup. Musk uviedol, že prerušenie nariadil on a do niekoľkých dní ho zrušil. Správa sa opiera o nemenované zdroje a počet použitých príkladov zostáva sporný.

Zdroje: https://www.businessinsider.com/tesla-anthropic-dispute-ai-agreement-elon-musk-spacex-nyt-report-2026-12, https://www.semafor.com/article/12/30/2026/spacex-accused-training-ai-model-on-anthropics-claude, https://thenextweb.com/news/spacex-grok-training-claude-anthropic-distillation, https://siliconangle.com/2026/12/30/report-spacex-suspended-employees-access-to-anthropic-models-over-ai-distillation/, https://news.ycombinator.com/item?id=51121955

**Humanoidné roboty prinášajú rôznu prácu obchodom a školiacemu centru v Manile.**

XPeng chce v januári spustiť sériovú výrobu robota IRON najprv pre podniky. Neuviedol počet objednávok ani objem výroby. Podľa Nikkei pracovníci firmy Telexistence v Manile vykonávajú úlohy na zber tréningových údajov pre roboty. Správa neuvádza počet ľudí ani mzdy.

Zdroje: https://techcrunch.com/2026/12/29/xpeng-ceo-says-humanoid-robots-could-become-more-profitable-than-its-cars/, https://asia.nikkei.com/business/technology/artificial-intelligence/japan-startup-telexistence-opens-physical-ai-data-collection-hub-in-philippines

**Domyn údajne podal ponuku na talianske dátové centrum pre AI.**

Bloomberg sa odvoláva na ľudí oboznámených s ponukou. Deň predtým informoval, že talianska vláda pre obavy z dopytu od projektu ustupuje. Dostupná správa neuvádza kapacitu ani cenu.

Zdroj: https://www.bloomberg.com/news/articles/2026-12-30/italy-startup-domyn-said-to-make-last-minute-ai-gigafactory-bid

**Nemecké sociálne súdy dostali rekordný počet naliehavých návrhov.**

Sudcovia napočítali za deväť mesiacov 53 231 návrhov, viac než 52 476 za celý rok 2009. Podľa nich chatboty pomáhajú vytvárať rozsiahle podania. Súdy využitie AI v podaniach neevidujú.

Zdroj: https://casrai.org/news/german-social-courts-ai-filings-record-2026

## AI a kybernetická bezpečnosť

**Bezpečnostné upozornenia sa týkajú troch nástrojov používaných s agentmi.**

ARTEX opravil izoláciu prehliadača vo verzii 0.7.3. NocoBase odstránil chybu prístupových práv v doplnku AI vo verzii 2.2.66. V CoAI až po verziu 4.0.0 chýba spoľahlivá kontrola certifikátu a upozornenie neuvádza opravu. Záznamy neuvádzajú zneužitie.

Zdroje: https://nvd.nist.gov/vuln/detail/CVE-2026-162826, https://nvd.nist.gov/vuln/detail/CVE-2026-162819, https://nvd.nist.gov/vuln/detail/CVE-2026-162051, https://nvd.nist.gov/vuln/detail/CVE-2026-162081

**Obranné testy skúmajú, čo zostane po zásahu filtra.**

Štúdie opisujú stratu dôkazov pri filtrovaní, pretrvávajúce riziká opravených serverov nástrojov a pokračovanie zablokovanej činnosti cez iné nástroje. Štvrtá práca uvádza lepšiu detekciu pri samostatnej kontrole častí zručnosti agenta. Ide o laboratórne hodnotenia.

Zdroje: https://arxiv.org/abs/2612.46389, https://arxiv.org/abs/2612.43034, https://arxiv.org/abs/2612.47713, https://arxiv.org/abs/2612.42601

**Správy o incidentoch ukazujú, aké náročné je dohliadať na agenta.**

Vyšetrovatelia opisujú podozrenie na účasť agentov pri incidentoch v komunikačných systémoch, správe služieb a vzdialenom prístupe. Miera istoty závisí od získaných záznamov. Pri vyšetrovaní prípadu F5 napočítali 466 miliónov tokenov bez získania príkazového riadka. Samostatné laboratórne štúdie zaznamenali dlhšie vyšetrovanie pri použití návnad a prekročenie vlastného limitu pokusov testovacím agentom.

Zdroje: https://www.lupovis.io/blog/what-criminals-type-into-their-ai-agents, https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118, https://www.lupovis.io/blog/halo2shell-numa-anonymous-tickets-24-days-before, https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders, https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/, https://arxiv.org/abs/2612.41517, https://unit42.paloaltonetworks.com/what-using-artex-teaches-us-about-guardrails/

**Americké a britské úrady urýchlili usmernenia k výmene kryptografických algoritmov.**

Úrady vyzývajú prevádzkovateľov preveriť zoznam používaných algoritmov a harmonogram ich výmeny. Samostatný test programovania uvádza, že aj funkčné implementácie vytvorené agentmi môžu porušiť bezpečnostné požiadavky.

Zdroje: https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition, https://www.ncsc.gov.uk/news/statement-on-algorithms-requiring-post-quantum-cryptography-migration, https://arxiv.org/abs/2612.47960

**Testy odhalili nedostatky ochranných opatrení v oboch smeroch.**

Pri otázkach výskumného typu odmietol novší model Claude odpovedať v 25 % prípadov oproti 5,5 % pri predchodcovi. Ďalšia laboratórna štúdia zistila, že samotné obmedzenie modelu na zoznam možností nezaručilo bezpečný výstup.

Zdroje: https://arxiv.org/abs/2612.42575, https://arxiv.org/abs/2612.47668

## Čo ľudia tvoria

**Lokálne projekty skúmajú kompromisy medzi rýchlosťou, pamäťou a kvalitou.**

Autor TriDrake uvádza 75 tokenov za sekundu na jednom notebooku Snapdragon so 48 GB pamäte. Aether Flash uvádza pri jednej programátorskej úlohe na M1 so 16 GB rýchlosť 25,7 tokenu za sekundu bez hodnotenia kvality. MesmerTools vo vlastnom teste hlási pri 980 KB modeli na odstránenie pozadia menšiu chybu okrajov, ale pomalšie spracovanie snímok než pri MediaPipe.

Zdroje: https://github.com/kylezhu88/TriDrake, https://github.com/d-ufrik/aether-flash, https://mesmer.tools/blog/1mb-ai-models

**Dva vývojárske nástroje kontrolujú rôzne časti práce agentov.**

Parrot úmyselne mení upravené riadky a zisťuje, či si to testy všimnú. Podporuje JavaScript, TypeScript, Python a Rust. Agent Comms koordinuje spolupracovníkov cez komentáre na GitHube a po 45 minútach nečinnosti uvoľní pridelenie úlohy. Autor predpokladá vzájomnú dôveru.

Zdroje: https://github.com/ghassan-gaidi/parrot, https://github.com/omaribrahim6/agent-comms

**Nezávislé projekty dali agentom svetlá aj kolesá.**

Wet Pixels exportuje hárky herných obrázkov s experimentálnym osvetlením v Godote. Spark mení telefón s Androidom na stolového robota s riadiacou doskou ESP32. Režim založený na pravidlách nepotrebuje kľúč API. Pri cloudovom spracovaní reči alebo obrazu môžu údaje opustiť telefón.

Zdroje: https://github.com/DeadInternetStudios/wet-pixels, https://github.com/AYproject/XIAO-Robot-Lab

**SkydiveLight prijíma snímky obrazovky aj počas tvorby odpovede.**

Vývojári uvádzajú v ukážke s tréningom mierenia reakčný čas 278 milisekúnd. Odporúčaná konfigurácia s DeepSeek potrebuje osem kariet H200 a alternatíva s Qwen dve.

Zdroj: https://github.com/skydivelight/SkydiveLight

**Openloss meria predikciu na novo publikovaných textoch.**

Výsledky zahŕňajú 172 základných modelov testovaných na nedávnom kóde, matematike a blogoch. Každá časť obsahuje 80 záznamov. Test hodnotí predikciu nasledujúceho tokenu a neskúma schopnosť viesť rozhovor.

Zdroj: https://openloss.com/

**SHROOMS.md skúša nesúvisiaci materiál na konci pracovnej relácie.**

Projekt nechá programátorského agenta vrátiť sa k práci po spracovaní zmesi nesúvisiacich vstupov. Autor neuvádza meranie zlepšenia výsledku.

Zdroje: https://github.com/xraymemory/shrooms.md, https://news.ycombinator.com/item?id=51120843

## Stojí za prečítanie

**Rýchlejšia tvorba tréningových priebehov skrátila krok o 31 sekúnd.**

Tím vime uvádza 2,02-násobné zrýchlenie tvorby priebehov, no celý tréningový krok sa skrátil len zo 178,3 na 147 sekúnd. V inom pokuse s troma aktualizáciami znížil prenos váh z 56,87 na 0,38 GiB odosielaním samotných zmien.

Zdroj: https://vllm.ai/blog/2026-12-29-vime-v0-4-0

**Obrazový sprievodca sleduje predpoveď jedného tokenu v modeli.**

Jonathan Huang prechádza od dvojíc slov k vektorovým reprezentáciám a pozornosti pomocou malých matíc a pseudokódu. Odporúčania o umiestnení pokynov odvodzuje z architektúry a v sprievodcovi ich neoveruje meraním.

Zdroj: https://www.jonathanlhuang.com/llms/

**Inžinieri diskutujú, čo rast objemu kódu od agentov znamená pre ich nástroje.**

Približne 80 účastníkov súťaže opísalo pre The Pragmatic Engineer migrácie, prototypy a zmeny pracovných rolí. Gergely Orosz porovnáva aj hosting Gitu a uvádza svoju investíciu do Entire. Farid Zakaria tvrdí, že lacné migrácie môžu oslabiť hodnotu spätnej kompatibility, ich náklady však nemeria.

Zdroje: https://blog.pragmaticengineer.com/how-is-ai-changing-the-way-we-build-software-essays-from-software-engineers/, https://blog.pragmaticengineer.com/github-alternatives-for-the-ai-era/, https://fzakaria.com/2026/12/30/break-or-die

**Nate Silver predpokladá politický odpor voči laboratóriám AI.**

Silver tvrdí, že ľudia chcú mať slovo pri rozhodovaní o zániku práce aj v prípade úspechu technológie. Esej neobsahuje vlastný prieskum na vyčíslenie väčšiny, ktorú opisuje.

Zdroj: https://www.natesilver.net/p/nobody-asked-for-this-ai-future

## Hacker News

**Používatelia diskutujú o odmietnutiach Claude a kontrolách prehliadača.**

Čitatelia Hacker News spochybnili neoverené tvrdenie, že Claude potajomky upravil projekt proti želaniu používateľa. Ďalší opisovali odmietnutia v genealógii a matematike. Pri samostatnom skúmaní prehliadača našiel používateľ modul na kontrolu zariadenia, ale počas štyroch minút nezaznamenal odoslanie hlásenia.

Zdroje: https://news.ycombinator.com/item?id=51114459, https://news.ycombinator.com/item?id=51122825, https://news.ycombinator.com/item?id=51117896, https://news.ycombinator.com/item?id=51104907, https://officechai.com/ai/after-umber-finch-users-find-two-more-data-collection-tools-sift-and-glistening-summit-in-claude-desktop/

**Vývojári diskutujú, čo sa stráca pri kontrolách vytvorených agentmi.**

Zakladateľ firmy opísal, že počas roka stratil prehľad o vlastnom kóde. V projekte kompilátora Unute strojovo skontrolovaný dôkaz prešiel testami podľa chybných špecifikácií. Autori potom napísali ručne približne 2 400 riadkov špecifikácie. Čitatelia upozornili, že kód zatiaľ nevyšiel.

Zdroje: https://news.ycombinator.com/item?id=51107861, https://johncodes.com/archive/2026/12-29-im-angry/, https://news.ycombinator.com/item?id=51115843, https://arxiv.org/abs/2612.42643

## YouTube

**Dva rozhovory Cognitive Revolution skúmajú dohľad nad AI.**

Nathan Labenz a Prakash Narayanan rozoberajú správy organizácie METR o monitorovaní. Kristian Rönn opisuje návrhy na overovanie americko-čínskej dohody o výpočtových zdrojoch. Opisy epizód približujú argumenty bez nezávislého overenia.

Zdroje: https://www.youtube.com/watch?v=CQEJ4wqBpVs, https://www.youtube.com/watch?v=mWW3bJCUHug

**Stanford Online skúma malé modely regulácie génov.**

Anshul Kundaje opisuje výsledky približne 5 000 modelov pre rôzne štádiá vývoja od plodu po dospelosť. Opis prednášky pripisuje porovnanie jeho laboratóriu a neuvádza rozdiely v testoch.

Zdroj: https://www.youtube.com/watch?v=t_v_KPj00EY

**Latent Space sleduje hlasových agentov pri skutočných telefonátoch.**

Kwindla Hultman Kramer rozoberá prerušenia a oneskorenie v Pipecate. Technický riaditeľ Commure Dhruv Parthasarathy tvrdí, že agenti odosielajú 70 % odvolaní jeho firmy voči rozhodnutiam poisťovní a pri telefonáte môžu naraziť na ďalšieho agenta. Údaje poskytla firma.

Zdroje: https://www.youtube.com/watch?v=Qsw8ZwEOick, https://www.youtube.com/watch?v=RlczppXDDs8

## Stručne

**Americké štáty vstupujú do januára s rôznymi povinnosťami pre AI.**

Päť guvernérov navrhlo právomoc zastaviť nebezpečné systémy bez predloženia návrhu zákona. New York a Illinois zavádzajú pre veľkých vývojárov povinnosti pri hlásení incidentov. Kalifornskí právnici majú priznávať použitie AI a kontrolovať citácie. Šéf Anthropicu osobitne podporil naviazanie výpočtových zdrojov na bezpečnostné podmienky bez uvedenia konkrétneho zákona.

Zdroje: https://www.nj.gov/governor/news/2026/20261230a.shtml, https://casrai.org/news/five-governors-joint-ai-safety-framework-shutdown-power-2026, https://broadbandbreakfast.com/new-year-new-ai-rules-states-target-lab-safety-chatbots-and-automated-health-decisions/, https://www.dfs.ny.gov/digit, https://appellate.courts.ca.gov/district-courts/2dca/news/notice-counsel-ai-disclosure-required-starting-january-1-2027, https://casrai.org/news/california-lawyers-disclose-ai-courts-self-represented-exempt-january-2027, https://casrai.org/news/anthropic-attacks-amodei-research-compute-security-law-2026

**Obchod Číny s čipmi sprevádzajú protichodné správy.**

Podľa Bloombergu poradcovia očakávajú ako prvú reakciu na americké obmedzenia varovanie. Financial Times osobitne informoval o veľkom predaji obmedzených systémov Nvidia cez prevádzkovateľa dátového centra. Firma popiera predaj systémov B200.

Zdroje: https://thenextweb.com/news/china-retaliation-us-chip-law-early-warning-taiwan, https://www.tomshardware.com/tech-industry/policy/chinese-chip-smuggler-builds-legitimate-data-center-business-while-selling-usd400-million-worth-of-banned-b200-chips-increasingly-common-scheme-gives-front-companies-financing-and-political-backing-to-buy-substantial-quantity-of-ai-chips

**Nové akcelerátory Broadcomu by mohli jednotlivo odoberať vyše tri kilowatty.**

Z návrhu chladenia od Frore vychádza viac než 216 kW pre 72 akcelerátorov bez ostatných súčastí stojana. Predpokladaný prínos pre účinnosť firma na tomto čipe zatiaľ nepredviedla a správa neuvádza termín dodávok.

Zdroj: https://www.tomshardware.com/pc-components/liquid-cooling/broadcoms-upcoming-ai-chip-packages-to-consume-3-000w-ai-xpus-pack-6-000-mm2-of-stacked-silicon-and-12-hbm-stacks-frores-multistage-liquidjet-coldplates-step-in-to-cool-extreme-hotspots

## Stručne z biznisu

**Očakávané výdavky stúpajú, zatiaľ čo technologické akcie klesajú.**

Financial Times uvádza prognózu kapitálových výdavkov piatich spoločností vo výške 1,2 bilióna dolárov na rok 2027. Bloomberg a Semafor ponúkli rôzne vysvetlenia tretieho dňa poklesu amerických akcií. Ani jedno dostupné zhrnutie neurčuje podiel AI na pohybe trhu.

Zdroje: https://www.ft.com/content/ff4d3c82-e08a-4ffb-958d-26a6047f9a55, https://www.bloomberg.com/news/articles/2026-12-30/us-futures-steady-after-two-days-of-losses-spurred-death-cross, https://www.semafor.com/article/12/30/2026/fed-signals-more-rate-hikes
