+++
title = "Denný prehľad AI – 14. decembra 2026"
description = "Kalifornia bude od zamestnávateľov vyžadovať údaje o pracovných miestach zrušených automatizáciou. GitHub opravil počítanie aktivity v Copilote a DeepMind testoval riadenie elektrickej siete."
tags = ["business", "tools", "research", "agents"]
date = 2026-12-14T04:04:30+01:00
draft = false
slug = "denny-prehlad-ai-14-decembra-2026"
+++

## Hlavné správy

**Kalifornia bude od zamestnávateľov vyžadovať údaje o pracovných miestach zrušených automatizáciou.**

Od 1. januára 2027 musí zamestnávateľ, na ktorého sa vzťahuje kalifornský zákon WARN, v oznámení označiť hromadné prepúšťanie, presun či ukončenie prevádzky ako dôsledok technologickej zmeny, ak ho úplne alebo do značnej miery spôsobila automatizácia. Podľa advokátskej kancelárie Littler musí uviesť počet zrušených miest, pracoviská, náplň práce aj druh systému, ktorý úlohy prevzal.

Na tomto rozlíšení záleží ľuďom, ktorým zrušia celé oddelenie, hoci jednotlivé miesta zanikajú z rôznych dôvodov. Čo je podstatný podiel automatizácie, majú podľa zákona posúdiť zamestnávatelia. Štátny úrad práce zverejní štvrťročné súhrny. Zachytia to, čo firmy uviedli, a podrobnejšie, než je bežné v tlačových správach.

Zdroje: https://apcp.assembly.ca.gov/media/1199, https://www.littler.com/news-analysis/asap/california-amends-its-warn-act-again

**GitHub opravil dva ukazovatele, podľa ktorých zamestnávatelia sledujú používanie Copilota.**

Vývojár, ktorý použil Copilot na kontrolu kódu, sa predtým mohol dostať aj medzi používateľov cloudového agenta, hoci ho samostatne nepoužil. Jedna kontrola navyše mohla na pozadí spustiť viacero relácií a každá sa započítala ako ďalšia kontrola. GitHub opravil oba ukazovatele od výkazov za 10. december. Tím tak môže v ten deň vykázať pokles aktivity, aj keď jeho vývojári pracujú rovnako ako predtým.

Na skoršie dni sa naďalej vzťahujú staré definície. Kĺzavé súčty preto môžu 28 dní obsahovať údaje vypočítané oboma spôsobmi. Podľa GitHubu sa počty tokenov a požiadaviek, kredity na AI ani fakturácia nemenia. GitHub tiež uvádza, že oprávnení predplatitelia platia za GPT-6.3 Astra pri účtovaní podľa spotreby cenníkovú cenu poskytovateľa. Cenu za token v oznámení nespresnil.

Zdroje: https://github.blog/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/, https://github.blog/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/

**DeepMind v simulácii elektrickej siete znížil preťaženie vedení o 31 %.**

Prevádzkovateľ prenosovej sústavy môže presmerovať tok elektriny aj bez výstavby nového vedenia. Môže zmeniť nastavenie transformátora s posunom fázy alebo rozpojiť či zopnúť spínač. DeepMind pre každé rozhodnutie vyvinul samostatný model a jeho predpovede prepojil s výpočtom, ktorý overuje tok elektriny v sieti.

V simulácii s viac ako 1 000 rozvodňami a 29 nastaviteľnými transformátormi dosiahol CANOS-PST rovnaké zníženie preťaženia ako bežný optimalizačný program, no pracoval približne 100- až 1 000-krát rýchlejšie. CANOS-Switch znížil preťaženie o 21 %, rýchla približná metóda o 10 % a pomalší výpočet asi o 20 %. DeepMind meral na syntetických sieťach. Ani jeden výsledok nepochádza z prevádzky v skutočnom dispečingu.

Zdroje: https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/, https://arxiv.org/abs/2612.08029

**Vývojár vytvoril hrateľnú mapu svojho poľského rodného mesta s rozlohou 144 km².**

Bartosz Kotrys chcel návštevníkom ukázať centrum mesta Kudowa-Zdrój. Jeho dcéry sa chceli pešo dostať k starým rodičom. Počas troch týždňov voľného času cez hlasového asistenta na starom Echo Dot zadával úlohy programovaciemu agentovi, ktorý hru pre prehliadač tvoril aj testoval. Mapa dnes siaha cez českú hranicu až na letisko.

Kotrys uvádza približne 1 000 hráčov za prvý týždeň. Vo výpise spotreby našiel 7,54 miliardy tokenov v 370 vláknach, z toho 7,41 miliardy vstupných tokenov z vyrovnávacej pamäte. Za predplatné zaplatil necelých 100 dolárov. Pri sadzbách API za krátky kontext by podľa jeho odhadu práca zachytená vo výpise stála 2 791 dolárov. Porovnanie ovplyvnilo viacero obnovení limitu a chyba v meraní spotreby.

Zdroj: https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/

**Podľa Modalu prináša vyššia priepustnosť čipu Rubin menší prírastok výkonu na joule.**

V porovnaní s Blackwell Ultra uvádzajú vývojári Modalu približne 2,3-násobnú priepustnosť pri hustých výpočtoch FP4 a 2,4-násobnú priepustnosť medzi vysokopriepustnou pamäťou a výpočtovými jednotkami. Príkon pri menovitom limite je však približne 2,1-násobný. Autori odhadujú, že počet operácií na joule stúpol asi o 10 %.

Záleží aj na tom, odkiaľ výpočtové jadro číta dáta. Modal nameral pri lokálnom čítaní 8,6 TB/s a pri prenose z druhej časti čipu 3,6 TB/s. V jednom overovacom kroku skrátila zmena umiestnenia dát čas výpočtu o 4 až 5 % a znížila spotrebu energie o 2 až 4 %. Modal predáva služby na spúšťanie modelov a meral na vlastných úlohách. Najväčšie zlepšenia dosiahol len pri určitých jadrách a veľkostiach dávky.

Zdroj: https://modal.com/blog/reprogramming-rubin

## Nové modely a vydania

**GitHub pridal rozhodovacie modely do nástrojov Copilot CLI a SDK.**

V jednom volaní možno k spoločnému podkladu položiť až 32 otázok s výberom možností či bodovým hodnotením a ku každej odpovedi dostať pravdepodobnosť. Skúšobná verzia je programovo dostupná vo všetkých programoch predplatného. GitHub neuvádza výsledky testov, cenu ani veľkosť modelov.

Zdroj: https://github.blog/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/

**Claude Code 2.1.346 mení signál pre automatizáciu pri zlyhaní prípravy promptu.**

Pri takejto chybe teraz beh s textovým výstupom aj s výstupom vo formáte JSON končí stavovým kódom 1. Vydanie tiež chráni nainštalovaný program pred zápisom zo sandboxu a opravuje predčasné ukončovanie príkazov s časovým limitom dlhším ako desať minút.

Zdroj: https://github.com/anthropics/claude-code/releases

**Nvidia sprístupnila váhy EgoHand-v2-EA s licenciou na hodnotenie.**

V zozname ide o doladenú verziu Cosmos3-Nano nahranú 11. decembra. Verejné metadáta neuvádzajú opis úlohy, veľkosť ani výsledky testov.

Zdroj: https://huggingface.co/nvidia/EgoHand-v2-EA

## Výskum

**Aj krátky anglický člen „an“ môže niesť zdanlivý plán modelu.**

V úlohách, kde mal Qwen3 doplniť povolanie, samotné zopakovanie predchádzajúceho člena reprodukovalo 82 až 94 % nameranej zmeny pravdepodobnosti prvého tokenu podstatného mena. Zásahy ukázali aj vnútorný účinok, keď člen zostal pevne daný. Výsledok sa týka tejto konkrétnej jazykovej úlohy.

Zdroj: https://arxiv.org/abs/2612.17960

**Ďalšie prechody slučkou pomáhali modelom vybaviť si fakty, no zriedka prepojiť dva dovtedy nespojené fakty.**

Pri 52 827 faktických otázkach mali testované modely so slučkami problém najmä vtedy, keď sa oba fakty nikdy nevyskytli spoločne. V súvisiacom preprinte výskumníci počas tréningu zachovali čitateľnosť zatiaľ nevykonaných operácií. Po tréningu na najviac dvoch krokoch dosiahli presnosť 99,92 % pri 2 048 krokoch. Išlo o syntetické úlohy s presne určenými pravidlami.

Zdroje: https://arxiv.org/abs/2612.17704, https://arxiv.org/abs/2612.15632

**Vizuálno-jazykové modely (VLM) sa pri niektorých plochých farebných vzorkách vyrovnali citlivosti človeka, pri trojrozmerných predmetoch zaostali.**

Ľudia aj 22 konfigurácií modelov hľadali odlišnú vzorku v rovnakom teste s rovnakým prahom rozlíšenia. Väčším modelom spravidla stačili menšie farebné rozdiely. Pri vykreslených predmetoch sa celkovej citlivosti človeka nevyrovnal žiadny model. Z úlohy nemožno určiť vnútorný mechanizmus vnímania.

Zdroj: https://arxiv.org/abs/2612.18387

**Malá zmena formulácie narušila výsledok tréningu na rozlišovanie toho, čo hovoriaci mohol vedieť.**

Keď opis spomenul druhú skupinu predmetov, priemerná selektivita klesla pri štyroch otvorených modeloch pod 30 %. Pri jednom nastavení modelu so štyrmi miliardami parametrov viedol tréning na dvojiciach k 100 % selektivite, keď model videl celú dvojicu. Pri samostatných položkách bol priemer 30 % s odchýlkou 25 bodov. Testy sa týkali jedného jazykového javu.

Zdroj: https://arxiv.org/abs/2612.14399

**Malý model sa učil z neúspešných pokusov aj bez odstupňovanej odmeny.**

Podľa výskumníkov Qwen3-4B pri ťažkých matematických úlohách vyriešil počas 4 096 pokusov viac zadaní ako model s nemennými váhami. Pri úlohách, ktoré zvládli oba, dospel k prvému riešeniu skôr. Abstrakt neuvádza percentuálne zlepšenie ani porovnanie so silnejšími tréningovými metódami.

Zdroj: https://arxiv.org/abs/2612.15433

**Kvantizované vydania sa môžu v testoch zabudnutých znalostí líšiť od originálu.**

Podľa preprintu na malých modeloch a teste TOFU získali niektoré komprimované verzie späť 18 až 46 % predchádzajúceho poklesu pravdepodobnosti odpovede. Pri bežnej kvantizácii to bolo 0,4 %. Iba jedna z troch metód obnovila jasné uprednostnenie správnych odpovedí. Overenie distribuovaného modelu vyžaduje prístup k verzii s plnou presnosťou.

Zdroj: https://arxiv.org/abs/2612.13071

**Sonda predpovedala zlyhanie optimalizačného kódu ešte pred spustením.**

Autori uvádzajú hodnotu AUROC 0,85 a prenos výsledku na nový problém. Testovali generované optimalizačné heuristiky. Zdroj: https://arxiv.org/abs/2612.16837

**Výskumníci naučili modely prepracovať len tú časť úvahy, ktorú nový pokyn zneplatnil.**

Na súboroch dát mimo pôvodnej oblasti autori uvádzajú zlepšenie o 4,1 až 8,6 percentuálneho bodu oproti netrénovanému modelu. Na hodnotenie použili synteticky vytvorené údaje. Zdroj: https://arxiv.org/abs/2612.17973

**Optimalizátor využil uložené štatistiky gradientov na obmedzenie zabúdania.**

Autori uvádzajú zlepšenia na viacerých architektúrach vrátane predtrénovaného GPT-2 bez opätovného predkladania starších príkladov. Uchovávanie histórie zaberá pamäť a abstrakt neuvádza veľkosť účinku. Zdroj: https://arxiv.org/abs/2612.16785

**Výskumníci počas predtrénovania menili početnosť spojení ako „day to day“.**

Na zovšeobecnenie vplývala pestrosť príkladov aj rozdelenie ich početnosti. Štúdia sa venuje jednej anglickej konštrukcii. Zdroj: https://arxiv.org/abs/2612.17869

**V teste EEG porovnali 15 predtrénovaných enkodérov s ich náhodne inicializovanými verziami.**

Autori uvádzajú koreláciu 0,95 medzi samostatnými skupinami pacientov. Po korekcii na viacnásobné porovnania sa potvrdilo šesť z ôsmich vopred registrovaných predpovedí. Ukazovateľ testovali na modeloch pre EEG. Zdroj: https://arxiv.org/abs/2612.16910

## Ekonomika a práca

**Mzdový model vysvetľuje, prečo samotný plat neukáže, či pracovníci podceňujú AI.**

Joshua Gans a jeho spoluautor modelujú voľbu medzi povolaniami, ktoré automatizácia zasahuje v rôznej miere. Ak sa ľudia rozchádzajú v odhade rizika, najoptimistickejší si môžu vybrať najviac ohrozené povolania. Pracovná štúdia NBER ponúka teoretické vysvetlenie bez nových mzdových údajov či odhadu veľkosti účinku.

Zdroj: https://www.nber.org/papers/w36094

**Podľa nemeckého mobilného operátora vybudovalo jeho službu 25 ľudí so stovkami agentov.**

Zakladateľ Simsalasimu Lars Hinrichs pre Handelsblatt uviedol, že jeho tím vytvoril fakturačný softvér aj softvér zákazníckej podpory pre plánovaný program s neobmedzenými dátami za 10 eur mesačne. Za vlastné systémy však operátor nesie aj zodpovednosť a musí ich udržiavať. Službu ešte nespustil a zakladateľ nezverejnil údaje o dostupnosti, nákladoch ani chybovosti.

Zdroj: https://www.handelsblatt.com/technik/it-internet/simsalasim-xing-gruender-baut-mobilfunkanbieter-mit-ki-agenten/100273730.html

**Čínske robotické firmy platia účinkujúcim za opakovanie tancov pre tréningové dáta.**

South China Morning Post opisuje tanečníkov, ktorí pred senzormi opakujú zostavy sedemkrát, osemkrát, niekedy aj desiatky ráz. Reportáž porovnáva vycibrené baletné pohyby s ťažkosťami pri manipulácii so šálkami či bielizňou. Dostupná časť neuvádza odmeny ani mieru úspešnosti.

Zdroj: https://www.scmp.com/tech/tech-trends/article/3377814/how-chinese-firms-breathed-life-dancing-robots-will-they-ever-outperform-humans

## Techniky promptovania

**Programátorský doplnok pomohol najslabšiemu modelu, no najsilnejšiemu predražil riešenie úloh.**

Ajay Chavda cituje test Randala Olsona na 42 úlohách. S doplnkom klesla úspešnosť najsilnejšieho modelu zo 65,5 na 54,8 % a medián nákladov na úlohu vzrástol z 0,75 na 2,19 dolára. Najslabší model sa zlepšil z 27,4 na 34,5 %. Chavda osobitne uvádza, že kontroly mimo modelu v jeho systéme zablokovali 3 787 volaní nástrojov. Vlastné pokyny na Olsonovom teste zatiaľ nevyskúšal.

Zdroje: https://ajaychavda.com/blog/turn-off-superpowers-frontier-models, https://news.ycombinator.com/item?id=50872677

**Mopan premieňa zadanie pre pixelovú grafiku na kontroly, ktoré asistent vykoná na snímkach obrazovky.**

Tím určuje jedno plátno, zväčšovanie v celých násobkoch a paletu 32 až 48 farieb. Na cyklus chôdze navrhuje šesť až osem snímok. Príručka propaguje vlastný nástroj a neuvádza namerané zlepšenie.

Zdroj: https://mopan.ai/blog/how-to-make-real-pixel-art-games-with-ai

## Čo ľudia tvoria

**Carillon rozdelil model s 35 miliardami parametrov medzi 16 prenajatých počítačov s CPU.**

Luca Persichini uvádza 55 až 80 tokenov za sekundu pre jedného používateľa a po 18,2 pre ôsmich používateľov na emulovanej gigabitovej linke. V porovnaní pre jedného používateľa bol jediný 64-jadrový počítač rýchlejší. Prototyp bežal na Linuxe a na fyzických kancelárskych počítačoch ho ešte nevyskúšali.

Zdroj: https://github.com/lucapersichini/carillon

**Rozvetvené výstupné hlavy odpovedali na päť otázok po jedinom prečítaní kontextu.**

Pri 150 otázkach SQuAD dosiahol upravený Qwen3 0.6B presnú zhodu v 56,0 % prípadov za 1,99 sekundy. Samostatné volania dosiahli 56,7 % za 10,27 sekundy. Intervaly spoľahlivosti presnosti siahajú podľa autorov približne o osem bodov na obe strany. Na jednom notebooku testovali nezávislé krátke odpovede.

Zdroj: https://rev0.codes/research/subagents-are-inefficient

**Optimalizácia pre Vulkan zrýchlila jeden Radeon, no na druhom zrýchlenie nepriniesla.**

Správca vk-evolve uvádza pri prompte s 8 192 tokenmi a RX 6800 XT zrýchlenie výpočtu pozornosti o 18 až 19 %. Nezávislé testy RX 9070 nezistili opakovateľné zrýchlenie celého behu pri piatich úpravách, ktoré prešli kontrolami správnosti. RDNA 3 zatiaľ netestovali.

Zdroj: https://accursedgalaxy.github.io/vk-evolve/

**OXIL zrýchlil spracovanie dlhých promptov na jednom Apple M1 Max.**

Autor uvádza 717 tokenov za sekundu pri prvom spracovaní promptu s dĺžkou 16-tisíc tokenov, kým oMLX dosiahol 376. Pri dlhšom generovaní výkon so zahrievaním stroja klesal. Prvé vydanie podporuje iba architektúru Qwen4-35B-A3B vo formáte MLX.

Zdroj: https://github.com/zach0028/oxil

**KennelBench sleduje programovacieho agenta pri 18 revíziách API pre psí stacionár.**

Skryté testy zahŕňajú obnovu po vynútenom zastavení a záťaž 50 požiadaviek za sekundu. Projekt uvádza 29 dokončených behov. Tri behy na jazyk ponechávajú značnú neistotu a náklady na nevyskúšané kombinácie sú odhady.

Zdroj: https://www.kennelbench.pet/

**Na 26-ročnej karte GeForce 2 MX bežal malý jazykový model.**

Mike Ayles uvádza 8,4 až 8,6 tokenu za sekundu pri vlastnom modeli s 27,8 milióna parametrov a 27 správnych odpovedí na 30 pevných otázok. Ukážka potrebuje aj ďalší hardvér a verejné zariadenie je dostupné len vtedy, keď je zapnuté.

Zdroj: https://www.mikeayles.com/geforce2llm/

**Pirate Face šíri súbory modelov cez BitTorrent.**

Podľa projektu klient kontroluje súbory podľa kontrolných súčtov Hugging Face a dokáže nájsť zdieľané kópie aj po odstránení záznamu. Ďalšia dostupnosť závisí od ľudí, ktorí súbory poskytujú. Zdroj: https://github.com/pirateface/pirateface_cli

**Turbo.cpp v teste vývojára načítal kvantizovaný model s tromi miliardami parametrov za 140 milisekúnd.**

Nový nástroj pre x86-64 vytvoril pri výbere vždy najpravdepodobnejšieho tokenu zhodný výstup približne počas prvých 20 tokenov. Dokumentácia neporovnáva rýchlosť generovania s llama.cpp. Zdroj: https://github.com/rithvik-708/turbo.cpp

## Stojí za prečítanie

**Eugene Yan ukazuje, ako môže rovnaké hodnotenie viesť k rôznym skóre.**

Pri 23 behoch jedného nastavenia LiveMCPBench sa výsledky pohybovali od 57,9 do 76,8 %. Yan pracuje v Anthropicu. Na meraniach iných tímov zdôvodňuje potrebu preverovať hodnotiteľov a sledovať čas, ktorý ľudia trávia kontrolou a opravami.

Zdroj: https://eugeneyan.com/speaking/neurips-2026

**Joan Cabezas modeluje podmienky ďalšieho skokového rastu tržieb z AI.**

V jeho scenároch dosahujú tržby prepočítané na celý rok v decembri 2027 približne 500 miliárd dolárov bez ďalšieho skoku a bilión dolárov pri výraznejšom skoku. Druhý scenár si vyžaduje asi 5,7-násobok výpočtovej kapacity alebo vyššie tržby na jej jednotku. Špekulatívny model vychádza z dvoch skokov, oba potiahlo to isté laboratórium, a sčasti z odhadovaných tržieb.

Zdroj: https://epochai.substack.com/p/what-happens-if-ai-revenue-growth

**Simon Willison zostavil s Astrou a šiestimi vygenerovanými obrázkami 30-sekundové video.**

Zvuk aj animáciu vytvoril kód bez videomodelu. Pri samostatnom pokuse v Blenderi sa tvár papagája pohybovala mimo rytmu tela. Pokusy vychádzajú zo skúsenosti jedného človeka s predplatným za 200 dolárov a neponúkajú kontrolované porovnanie.

Zdroj: https://simonwillison.net/2026/Dec/13/astra-is-a-beast/

**Apify podľa vlastných údajov vyplatilo v októbri vývojárom nástrojov viac ako dva milióny dolárov.**

Generálny riaditeľ Jan Curn v podcaste Latent Space uviedol približne štvornásobok oproti predošlému roku. Číslo od prevádzkovateľa trhoviska neprešlo auditom.

Zdroj: https://latent.space/p/apify/

**Shot-scraper už dokáže zaznamenať prácu v prehliadači podľa zoznamu úkonov.**

Príkaz Simona Willisona prijíma zápis vo formáte YAML, ktorý dokáže pripraviť agent. Autor pri vydaní neuvádza, koľko času záznam ušetrí pri kontrole. Zdroj: https://simonwillison.net/2026/Dec/13/shot-scraper-video/

## Hacker News

**Spor o množstvo textu z AI sa týka toho, ktoré slová započítať.**

SID Research odhaduje, že do decembra modely vygenerujú asi 1,7-násobok objemu všetkého digitálneho textu od ľudí. Odhad vychádza z údajov z roku 2024 a zahŕňa aj výstup, ktorý nikto nečíta ani neuloží. Čitatelia Hacker News spochybnili porovnateľnosť týchto množstiev. Zdroje: https://news.ycombinator.com/item?id=50879862, https://www.sid.ai/research/llm-output-vs-human-text

**Armin Ronacher sa pýta, kto bude čítať jazyky, ktoré si agenti navrhnú navzájom.**

Podľa neho Rust poskytuje agentovi užitočnú spätnú väzbu pred spustením, no čas kompilácie a nároky na disk zaťažujú súbežnú prácu. Ide o technickú úvahu. Opis prechodu inej firmy na nový jazyk má autor z druhej ruky. Zdroje: https://news.ycombinator.com/item?id=50878383, https://lucumr.pocoo.org/2026/12/13/a-language-for-nobody/

**Model na tvorbu hudby s otvorenými váhami podnietil záujem o nástroje, ktoré môžu riadiť hudobníci.**

V diskusii o Ace Music V1 Flash na Hacker News niektorí účastníci uprednostnili prevod zvuku do MIDI a ovládateľné nástroje pred generovaním celej skladby. Diskusia neobsahuje porovnávacie merania. Zdroje: https://news.ycombinator.com/item?id=50874344, https://github.com/ACE-Music/ACE-Music-V1-Flash

**Modely Grafany na sledovanie prevádzky vyvolali otázky o tom, čo vidí človek pri vyšetrovaní incidentu.**

Jeden čitateľ spochybnil umiestnenie modelov vo vlastnom rebríčku Grafany. Ďalší upozornil, že pri vyšetrovaní treba poznať aj kód a históriu hlásení. Ide o výhrady diskutujúcich k novinke dodávateľa. Zdroje: https://news.ycombinator.com/item?id=50843120, https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/

## YouTube

**Baseten ukazuje, ako ponechať programovacieho klienta a vymeniť poskytovateľa výpočtu.**

Francisco Javier Arceo na kanáli AI Engineer sleduje požiadavku od klienta po server vLLM, ktorý obsluhuje nástroje a stav rozhovoru. Prednáška obsahuje ukážku Codexu. Zdroj: https://www.youtube.com/watch?v=8qaJcrhTraA

**Ivan Leo opisuje, ako presunul opakované zadávanie kontextu do opakovane použiteľných nástrojov.**

Vývojár z Google DeepMind na AI Engineer ukazuje postup v Antigravity. Určenie cieľa a overenie výsledku ponecháva ľuďom. Zdroj: https://www.youtube.com/watch?v=GURwzKssTnk

**Vývojári Databricks ukazujú kontrolu kódu, ktorá môže viesť k otestovanej oprave.**

Elise Gonzales a Bradford Chang na AI Engineer predstavujú Omnigent s GitHub Actions, nastaviteľnými pravidlami kontroly a schvaľovaním človekom. Zdroj: https://www.youtube.com/watch?v=TqWEJhxcWzk

**Šéf Microsoft AI žiada, aby USA v budúcom roku prijali zákony o AI.**

Mustafa Suleyman na Bloomberg Tech vyjadruje obavy z klamania a opisuje stratégiu lacnejších špecializovaných modelov. Ide o názory a plány účastníka trhu. Zdroj: https://www.youtube.com/watch?v=JQBUv2zvEIU

**Podľa Bloombergu Goldman Sachs zvažuje obmedzenie náboru na juniorské pozície.**

Bloomberg Tech uvádza zvažované zníženie najmenej o 10 % bez východiskového počtu zamestnancov. Goldman takúto politiku neoznámil. Zdroj: https://www.youtube.com/watch?v=rPQfWxO8dNY

**Podľa Bloombergu medián nájomného v San Franciscu medziročne vzrástol o 22 %.**

Sarah Holder v relácii Bloomberg This Weekend pripisuje časť nárastu bohatstvu z AI. Príčinu interpretuje reportérka. Zdroj: https://www.youtube.com/watch?v=jbcH7crKutI

**The Cognitive Revolution skúma agentov hospodáriacich so skutočným kapitálom.**

V epizóde zaznie aj experiment Andon Labs, v ktorom autonómne modely nedosiahli zisk. Širšia predpoveď, podľa ktorej si AI prisvojí časť ekonomickej hodnoty, patrí analytikom, o ktorých argumente moderátori diskutujú. Zdroj: https://www.youtube.com/watch?v=11fgc9bbytM

**Yanis Varoufakis presadzuje zmenu vlastníckych práv k strojom a dátam.**

V prednáške pre Institute of Art and Ideas predkladá politický argument o odporúčacích algoritmoch a reklame. Zdroj: https://www.youtube.com/watch?v=tjHAQEyXVF4

**Aktuality.sk sa pýtajú, ktoré obchodné rozhodnutia by slovenskí manažéri mali delegovať.**

Slovenský príspevok Živé rozlišuje medzi spracovaním faktúry a radou pre vedenie firmy. Popis neuvádza údaje o využívaní AI. Zdroj: https://www.youtube.com/watch?v=ViFwfEhuyJw

**Jack Clark predstavuje príhovor, ktorý si vypočujú noví zamestnanci Anthropicu.**

Firemná epizóda Inside Anthropic prináša pohľad spoluzakladateľa na organizáciu. Verejný popis uvádza len málo podrobností o obsahu príhovoru. Zdroj: https://www.youtube.com/watch?v=RgXOg5SzkWM

## Stručne

**Podľa AIR Research Lab zasiahla kampaň viac ako 400 repozitárov.**

Bezpečnostná firma do 10. decembra napočítala približne 50 dotknutých účtov. Upozorňuje, že verejne vyhľadateľné záznamy sú neúplné. Nezistila, aké informácie sa dostali k prevádzkovateľovi kampane. Zistenia zachytávajú stav k uvedenému dátumu. Zdroj: https://www.air.security/blog-posts/ai-hulud
