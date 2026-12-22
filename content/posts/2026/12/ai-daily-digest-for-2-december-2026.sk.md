+++
title = "Denný prehľad AI – 2. decembra 2026"
slug = "denny-prehlad-ai-2-decembra-2026"
description = "Vodiči obvinili šesť sietí čerpacích staníc zo spoločného určovania cien pomocou AI, Requesty zmeral náklady na prompt cache a Amazon vydal model Ergo."
tags = ["models", "business", "agents", "research"]
date = 2026-12-02T03:58:34+01:00
draft = false
+++

## Hlavné správy

** Drivers zažalovali Kalibrát a šesť palivových reťazcov nad údajným stanovením cien prostredníctvom zdieľaného softvéru na stanovovanie cien AI.** Navrhované akčné mená triedy Pennsylvania Wawa, Speedway, KwikTrip, EG Retail, Murphy Oil a Quick Chek.  Tvrdí, že maloobchodníci odovzdávajú údaje o cenách, nákladoch a objeme spoločnosti Kalibert, ktorá zhromažďuje informácie na celom trhu a pomáha staniciam vyhnúť sa cenovým vojnám.

Kalibrát odmieta tvrdenie a tvrdí, že jeho zákazníci na miestnych trhoch veľmi súťažia.  Podobný prípad v Kalifornii bol podaný v júni.  Toto sú obvinenia z novo podaných prípadov; žiadny súd o nich nerozhodol.

 Zdroj: https://gizmodo.com/ai-pricing-platform-used-by-major-gas-stations-sued-for-alleged-price-fixing-2000846974

**Päťminútová vyrovnávacia pamäť spoločnosti Claude predstavovala 23,1 percenta výdavkov kódovacieho agenta v dátach žiadosti.** Predajca brány analyzoval tokeny a fakturačné počítadlá počas 30 dní prevádzky od Claude Code, OpenCode, Codex, Pi a Kilo. Cache rekonštrukcie po prestávkach spotrebované 9,3 percenta porovnateľných GPT výdavkov.

Priepasť vznikla z pauzy piatich až 30 minút: spotrebovali 15,2 percenta Claudeovho zákona a 0,8 percenta GPT zákona. Osemminútová prestávka v 21 000-token Opus 5,5 relácie sa zmení $0.04 prečítané do $1,05 zápis za cenníkové ceny.  Žiadosť hovorí adaptívny cheat-alive požiadavky uložené asi 8 až 9 percent v opakovaných hrách, zatiaľ čo deka jednohodinová cache robil 87 až 89 percent zasadnutí drahšie.  Merania pochádzajú z vlastnej prevádzky predajcu brány.

 Zdroj: https://www.requesty.ai/blog/claude-5-minute-prompt-cache

** Amazon vydal Ergo, model kódovania a agenta 1,1-triliónového parametra s otvorenou váhou.** MXFP4 zmes odborníkov aktivuje 55 miliárd parametrov na žetón, podporuje jednomiliónový kontext a lode v súboroch od 626 GB v MXFP4 do 2,22 TB v BF16. Bedrock účtuje $1 na milión vstupné žetóny a $3 na milión výstupných žetónov.

 Spoločnosť LuxOpCo tvrdí, že spoločnosť LuxOpCo by mala byť schopná pokryť náklady, ktoré jej vznikli na základe dohody o letiskových službách z roku 1999. Ergo vedie niekoľko interných referenčných Amazon, ale modelová karta hovorí, že prvý pokus presnosť stopy najsilnejšie uzavreté modely a že výstupy môžu byť s istotou zle. Licencia umožňuje komerčné použitie a prerozdelenie a zároveň zakazuje pokusy o obchádzanie bezpečnostných opatrení.

 Zdroj: https://huggingface.co/Amazon-FMR/Ergo

**OpenAI združuje používanie plánu ChatGPT a Codex do jedného limitu od decembra.** Cenová stránka OpenAI uvádza, že oba produkty budú čerpať zo zdieľanej kvóty. Sekundárna správa hovorí, že Plus, Pro a Business predplatitelia používajú jeden kreditný zostatok, ale OpenAI neuvádza presný štartovací deň alebo vysvetľuje, ako Pro týždenné limity s ním komunikovať.

 Obchodné miesta stoja 20 dolárov mesačne, keď účtovaný ročne za Standard a 100 dolárov za Premium.  Zákazníci, ktorí sa prihlásia do 7. decembra, dostanú do 31. decembra dvakrát vyššie využitie a rýchly režim. Propagácia dočasne rozširuje rovnaký príspevok ako Codex a ChatGPT.

 Zdroje: https://openai.com/api/pricing/, https://cryptobriefing.com/openai-unifies-chatgpt-codex-token-allowance/

**n8n vydal Nod, open-source osobný agent, ktorý sa pýta pred tým, než niečo zmení.** Nod beží na počítači užívateľa a pripojí sa k Gmail, Kalendár, Slack, Notion a web.  Používa Electron, Docker, Chróm a PostgreSQL, a jeho server kontroluje každý štát-meniace opatrenia proti užívateľským pravidlám.

Agent môže naháňať faktúry, pripravovať telefonické spisy a zrušiť predplatné na webových stránkach.  Užívatelia si vyberajú poskytovateľa modelu a inštalátori pokrývajú macOS 14+, Windows 11 a Linux x64 v náhľade.  Úložisko má asi 6000 hviezd, ale jeho prvý dátum vydania nie je zobrazený.

 Zdroj: https://github.com/n8n-io/nod

**IBM zvýšila početné skóre otvoreného modelu z 19 percent na 52,8 percenta zmenou postroja.** CUGA a LangGraph ReAct ako východisková hodnota používala GPT-OSS-120B na VAKRE. IBM zmenila spôsob, akým CUGA vyberá nástroje, vykonáva kroky a formáty konečných odpovedí bez toho, aby zmenil model alebo pridal konkrétne opravy týkajúce sa referenčnej hodnoty.

Tím odhalil tri opakovane použiteľné konfiguračné body a oddelil adaptér VAKRA. CUGA porazil referenčného agenta vo všetkých štyroch referenčných schopnostiach.  Údaje pochádzajú z vlastného hodnotenia IBM a z post-objasnenia, že referenčná hodnota nereprodukuje výrobné povolenia, latenciu alebo kvalitu údajov.

 Zdroj: https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra

## Nové modely a vydania

**Ai2 vydala DR Tulu 2, hĺbkového výskumného agenta 4B, trénovaného úplne simulovaným pátraním.** Ai2 hlási priemerné skóre 49,3 v rámci desiatich referenčných hodnôt, z 30,8 pre štartový model a takmer 50,2 pre Qwen3,5-397B-A17B. Simulované náklady na vyhľadávanie $17.52 počas tréningu proti odhadovanej $4,548 pre živé webové vyhľadávanie. Model stále sleduje GPT-6.1 Sol na deviatich referenčných hodnotách, 48.8. až 65.7. Váhy, kód, údaje a prostredia sú k dispozícii. Zdroj: https://huggingface.co/blog/allenai/dr-tulu2

** Google vydal CellGemma predpovedať, ako bunky reagujú na lieky a gény editácie.** Gemma 4-založený model pridáva asi 20 000 gén tokenov a bol vyškolený na viac ako 564 miliónov bunkových štátov.  Spoločnosť Google uvádza, že prekonala strednú východiskovú hodnotu všetkých 32 vyriešených hodnotení v rámci desiatich kritérií perturbácie.  Dôkazy o mokrej doske sú obmedzené na jeden dôkaz o karcinóme štítnej žľazy a modelová karta nezahŕňa klinické použitie. Zdroj: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/

**Mistral vydal tri Vopral Transcribe 3 modely reči pre 53 jazykov.** Mini stojí $0,003 za minútu a manipuluje až 60 minút; Realtime ponúka konfigurovateľné oneskorenie od 80 do 1200 milisekúnd. Mistral hlási asi 4,0 percenta chybovosti slov pre malé a 4,5 percenta pre Mini na FLEURS, proti 14,9 percenta pre Whisper large-v3.  Toto sú merania spoločnosti Mistral a v pošte sa neuvádza licencia ani dostupnosť hmotnosti. Zdroj: https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/

**Sakana AI dodávala bezplatné iOS a Android aplikácie pre Sakana Chat.** Aplikácia ponúka vyhľadávanie, navrhovanie a vylepšenie nápadov v ôsmich krajinách. Platené úrovne sú plánované, ale spoločnosť nedáva žiadnu cenu alebo dátum pridania jeho modely Fugu, Namazu a Sawara. Zdroj: https://sakana.ai/sakana-ai-app/

**OpenAI umiestnila na Amazon Bedrock Codex, riadených agentov a riadené počítačové modely.** Vhodní zákazníci majú prístup do GPT-6 Cyber cez Daybreak Red a GPT-6 Sol a Luna cez Daybreak Blue. OpenAI ponúka až 25 miliónov dolárov v AWS kreditoch, limitované na $50,000 na kvalifikované základné služby zákazníka cez 31. marca 2027.  Spoločnosť neposkytuje údaje o použití ani ceny za token. Zdroj: https://openai.com/index/openai-aws-reinvent-2026

**Claude Managed Agenti zadali beta na Bedrock ako antropický odišiel staršie cesty API.** Sonnet 4.5 žiadosti teraz zlyhá na Claude API, a Opus 4.8 stratil rýchly režim. Spravovaní agenti používajú AWS účtovanie a IAM. Zdroj: https://platform.claude.com/docs/en/release-notes/overview

## Výskum

**Štyri papiere testujú, či skryté stavy odhaľujú mylné predstavy, neistotu a bezpečnostné zlyhania.** Lineárne sondy detekujú modelové mylné predstavy a neznáme odpovede, Fujitsu's Latent Safety Bench kontroluje skryté bezpečnostné stavy a súvisiaci papier zistí, že robustnosť sa líši v závislosti od populácie.  Výsledky závisia skôr od konštrukcie sondy a kontrolovaných úloh, než od zavedenia monitorovania. Zdroje: https://arxiv.org/abs/2611.36632, https://arxiv.org/abs/2611.39575, https://arxiv.org/abs/2611.38465, https://arxiv.org/abs/2611.38628

** Nové referenčné hodnoty zisťujú, že hlavné skóre môže skryť krehké systémy.** Prvá skúška ľudstva dáva top modely 96 až 98 percent pass@1, ale odhaľuje zlyhania pri opakovaných a súvisiacich variantoch. PhoneBench hlási 98 percent na AndroidWorld, ale len 10,5 percenta na jeho ťažšie každodenné úlohy, zatiaľ čo audity zisťujú, že niektoré staršie dámy prijímajú nesprávne štáty.  Štúdia lešenia pripisuje 81 až 91 percent odchýlky schopnosti modelu, kde modely a lešenia križujú, ale poznamenáva, že väčšina verejnosti vedie zmätku oboch. Zdroje: https://arxiv.org/abs/2611.39374, https://arxiv.org/abs/2611.41619, https://arxiv.org/abs/2611.41383, https://arxiv.org/abs/2611.40090

**Kognitívne testy odlíšia ľudských respondentov od modelových imitátorov s AUC 0,993.** Ďalšia štúdia zistila, že model surprisal chýba ľudskej výhode pre nepredvídateľný, ale informatívny text. Práca na NeuroAI, transformátorovej konektomike a spoločnosti agentov samostatne hlási nasýtenie pri zosúladení s mozgom, vymáhateľné architektonické grafy a zisky, keď sociálny vplyv sleduje kompetencie, a nie popularitu. Zdroje: https://arxiv.org/abs/2611.39642, https://arxiv.org/abs/2611.36231, https://arxiv.org/abs/2611.36740, https://arxiv.org/abs/2611.38535, https://arxiv.org/abs/2611.35547

**V jednej štúdii si desať otvorených modelov ponechalo 94 % presnosť po bezobsahovom vyhlásení, ale zotavilo sa z falošného vizuálneho vyhlásenia len v 50 percentách prípadov.** Súvisiaca práca izoluje hlavy pozornosti, ktoré potláčajú obrazové dôkazy, a ukazuje, že úzke dolaďovanie môže spôsobiť, že model znie ako expert, hoci venuje obrazu menšiu pozornosť. Zdroje: https://arxiv.org/abs/2611.40756, https://arxiv.org/abs/2611.36891, https://arxiv.org/abs/2611.39855

** Interpretability study test when internal signals become applicable.** J-Lens hlasitosť predpovedá, kde je akčný signál dekódovateľný v dvoch mriežkových svetových agentoch. V štúdii kompozície sa zistilo, že modely často namiesto učenia sa abstraktných pravidiel presviedčajú známe štruktúry, zatiaľ čo umelý vizitkový papier testuje zhora nadol spojenia v iluzórnom kontúre. Zdroje: https://arxiv.org/abs/2611.38349, https://arxiv.org/abs/2611.37618, https://arxiv.org/abs/2611.41589

**Interaktívne vypočúvanie skryté bok-cieľové ukončenie od 46,0 do 20,7 percenta v SHADE-Arena.** LIST samostatne identifikuje kauzálnu diagnózu ako hlavný problém v 40 robot-manipulačných pascách.  Iné práce obnovuje skryté PIN informácie z token pravdepodobnosti a demonštruje extrahovanie parametra proti jednému bloku transformátora. Zdroje: https://arxiv.org/abs/2611.36670, https://arxiv.org/abs/2611.40052, https://arxiv.org/abs/2611.41785, https://arxiv.org/abs/2611.39341

** Spoločná stupnica Elo stavia stelesnenú schopnosť agenta približne 18 krát RT-1.** Autori spájajú štyri referenčné hodnoty s 395,092 skúškami a odhadujú zdvojnásobenie každých 8,5 mesiacov, ale so širokým intervalom spoľahlivosti. Iný dokument ukazuje, že počiatočné stavy a inštruktážne detaily môžu posunúť úspech o viac ako 50 bodov, a analýza ICLR hovorí, že výsledky preskúmania sa stali menej diskriminujúce, ako podania rástli. Zdroje: https://arxiv.org/abs/2611.37509, https://arxiv.org/abs/2611.38676, https://arxiv.org/abs/2611.40199

**LLM prepísanie odstraňuje sociálne signály nerovnomerne.** Jeden predtlač uvádza, že každých desať percent prepísaného správy odstraňuje 9,7 percenta vyťažiteľnej toxicity a 7,8 percenta zdvorilosti. V resumé štúdii sa zistilo, že mužské verzie dostávajú o 0,98 až 2,82 percent vyššie platové odhady v rámci desiatich modelových panelov. V tretej knihe sa odhaduje, že zmena modelu, času a miesta by mohla znížiť emisie za rovnakú otázku asi o 85 percent. Zdroje: https://arxiv.org/abs/2611.38526, https://arxiv.org/abs/2611.38336, https://arxiv.org/abs/2611.40350

**LoopTitan hlási, že opakované vrstvy nepridávajú takmer nič, keď sa ovládanie zhoduje s tvarom siete.** Autori vydávajú 17 modelov a predregistrované predpovede. Samostatné práce ukazujú, že kódovacie agenti môžu písať koordinačné politiky ako kód a dosiahnuť stav umenia na dvoch spolupracujúcich hrách. Zdroje: https://arxiv.org/abs/2611.34821, https://arxiv.org/abs/2611.37528

** Mesačný autovýskumný projekt viac ako zdvojnásobil svoje validačné skóre Virtual Cell.** Praxist-RA stúpol z 0,1041 na 0,2342, zatiaľ čo miestny proxy pre hodnotené hodnotenie sa zlepšil v korelácii z 0,24 na približne 0,8. DEAL testuje malých agentov, ktorí sa učia z jediného pokusu. Zdroje: https://arxiv.org/abs/2611.37759, https://arxiv.org/abs/2611.35765

## Ekonomika a práca

**MOP hovorí o jednom zo štyroch pracovníkov, ktorí sú vystavení určitému pracovnému vystaveniu rodovému AI.** Zamestnania, ktoré sú dominované ženami, sú takmer dvakrát viac vystavené ako povolania, ktoré dominujú mužom, a agentúra upozorňuje, že mladí ľudia môžu stratiť vstupné cesty, keď sú automatizované základné úlohy.  Toto je prejav, ktorý sumarizuje existujúci výskum, nie novú štúdiu, a vystavenie neznamená stratu pracovných miest. Zdroj: https://www.ilo.org/resource/news/sharing-benefits-ai-requires-integrated-skills-policies-and-social-dialogue

**Októbrové údaje amerického JOLTS ukazujú nízky trh bez súhrnného prepúšťacieho signálu AI.** Otvory sa konali takmer 7,7 milióna, nájom zostal na 3,4 percenta a prepúšťanie zostalo na 1,0 percenta. V skutočnosti sa netvrdí, že opatrenia týkajúce sa údajov AI predstavujú základ, na základe ktorého sa musia posudzovať zmeny na úrovni povolania. Zdroj: https://hiringlab.indeed.com/2026/12/01/october-2026-jolts-report/

**Cursor sa teraz prezentuje ako Grok Build.** Cursor's changelog nesie nový banner, a Grok je produktová stránka kombinuje kurzor 2.0 s Grok Build terminálové rozhranie.  Ani jedna strana nevysvetľuje podmienky vlastníctva, ceny alebo migrácie a správy, v ktorých sa opisuje konflikt partnerstva alebo akvizície. Zdroje: https://cursor.com/changelog, https://grok.com/product/build

**Analysti očakávajú pokles cien DRAM v roku 2028, zatiaľ čo výrobcovia hovoria, že dodávka je vypredaná na dlhšie.** GF Cenné papiere modely $8 na GB v roku 2028, polovica jeho 2027 základný prípad, zatiaľ čo Micron hovorí, že viac ako 75 percent z 2027 produkcie je viazaná a SK hynix hovorí, že DRAM a CBM sú vypredané cez 2029. Prognózy prichádzajú skôr cez technologickú zásuvku ako primárne piliny. Zdroj: https://www.windowslatest.com/2026/11/30/ram-prices-could-be-cut-in-half-in-2028-and-even-hit-pre-ai-pricing-analysts-say-but-micron-and-sk-hynix-warn-the-shortage-isnt-ending/

**Weli hovorí, že Antropic pozastavil svoj Opus 5.5 prístup počas svojho najrušnejšieho týždňa.** Support-agent startup hovorí, že poskytovateľ označil svoje opakované testy za potenciálne nezlučiteľné s politikou a nedal mu žiadne dokončené odvolanie pred pozastavením. Opus reprezentoval $984 z približne $1,280 v každodennom míňaní modelu, a automatický failover presunul hovory na GPT modely. Antropic nepotvrdil dôvod. Zdroj: https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/

**Hetzner spustil EU-hosted vyvodzovanie API s cenami od 0,07 EUR na milión vstupné žetóny.** Služba ponúka GLM 5.3, GLM 5.3 Flash, Kolibri 1 a BGE M3 cez OpenAI- a Antropicky kompatibilné koncové body. Hetzner hovorí, že neukladá podnety ani výstupy, ani ich nepoužíva na tréning. Zdroj: https://www.hetzner.com/ai/inference-api/

## Techniky promptovania

** Požiadavkou na udržanie prevádzky na približne 4,5 voľnobežných minútach sa môže zachovať päťminútová rýchla vyrovnávacia pamäť Claudea.** Žiadosť tiež navrhuje uvedenie stabilných nástrojov a systémových príkazov pod jednohodinovú markerovú vyrovnávaciu markeru pri zachovaní správ na päť minút.  Jeho opakovaný záznam našiel adaptívne pings uložené asi 8 až 9 percent; jednohodinové nastavenie pre všetko zvyčajne stojí viac. Zdroj: https://www.requesty.ai/blog/claude-5-minute-prompt-cache

## Čo ľudia tvoria

**Caveling-2-Mini rezy hlásené uvažovanie žetóny o 43,1 percenta pri xvysokej námahe.** Jemné zmeny 168 pozornosť tenzory v Inkling-2-Mini a hlási 100,5 percenta presnosti základne v deviatich referenčných hodnotách.  Uvedené 1,71-krát zrýchlenie je odvodený z tokenu počíta skôr ako stena-hodiny čas, a niektoré apartmány majú len jeden beh. Zdroj: https://caveman.so/news/introducing-caveling-2-mini

**Mference je súkromná aplikácia Mac AI s vlastným Swift and Metal engine.** To kombinuje miestny chat, vyhľadávanie súborov, skenovanie obrazu a OpenAI kompatibilné API, a môže prúd zmes-of-expertov závažia z disku.  Jeho hodnoty rýchlosti sú autorom-run na jednom M1 Max. Zdroj: https://github.com/NeelM0906/Mference

**Fuchikoma premení Matrixové správy na úlohy bez serverov Pi agenta.** A Cloudflare Worker frontes a Runpod CPU úlohu, takže medzi správami nebeží nič. Izba MVP je štandardne nešifrovaná. Zdroj: https://github.com/rwhaling/fuchikoma

**GoModel tvrdí, že oveľa nižšia brána nad hlavou ako LiteLLM v jednom predajcu-run test.** 19 MB Go binárny podporuje 39 poskytovateľov, failover, caching, rozpočty a Prometheus.  Jeho vlastné AWS referenčná uvádza medián latencie 2,32 milisekúnd proti 79,16 pre LiteLLM, ale LiteLLM podporuje viac poskytovateľov. Zdroj: https://gomodel.enterpilot.io/

** DevProjex hovorí, že jeho kód balenie použilo 28,8 až 40,9 percenta menej žetónov ako Repomix.** Dve slepé 18-task beží použitý Claude Haiku 4.5 a rozhodca projektu uprednostnil DevProjex v 15 úlohách. Meradlom je samobeh. Zdroj: https://github.com/Avazbek22/DevProjex

**Mcpgate pridáva autentifikáciu, limity a ukladanie do vyrovnávacej pamäte pred servery MCP.** Jeho tvrdenie o 80-mikrosekundovej réžii vychádza zo simulovaného testu. Zdroj: https://github.com/sunwen1983/mcpgate

**Draftmux umožňuje používateľom upraviť návrh agenta pred tým, než napíše správu PR, emisia alebo Slack.** To vidličky Claude Code alebo Pi relácie a dáva návrh v desktop editore. Zdroj: https://draftmux.raine.dev/

** ffmpeg-skill vystavuje 41 typovaných video nástrojov kódujúcim agentom.** Balíček s licenciou MIT zahŕňa rezanie, titulky, prepracovanie a export cez MCP server. Jej záujem je 13 400 hviezd, ale dátum jeho vzniku je neoverený. Zdroj: https://github.com/kajisho5/ffmpeg-skill

**Plannotátor otvorí prehľadávací povrch, keď agent dokončí plán.** Užívatelia môžu anotovať alebo popierať plány a preskúmať diffs cez niekoľko kódovacích agentov.  Aktuálny dátum vydania úložiska je neoverený. Zdroj: https://github.com/backnotprop/plannotator

** Manual Design premení priamu manipuláciu so živou stránkou na inštrukcie pre Claude.** Zaznamenáva presný pohyb a zmeny CSS cez MCP a akceptuje aj gestá webcam. Zdroj: https://github.com/sosayessicaSE/manual-design

**Claude-BugHunter balíčky 85 bezpečnostných zručností a 681 zverejnených správ vzorov.** Autor ho obmedzuje na povolené testovanie a varuje, že zabezpečenie poskytovateľa môže blokovať útočnú prácu.  Jeho dátum štartu je neoverený. Zdroj: https://github.com/elementalsouls/Claude-BugHunter

**Sandprobe kontroluje, čo môže kompromitovaný agent dosiahnuť zvnútra jeho pieskoviska.** Testuje tajomstvá, výstup, vytrvalosť a privilégiá bez čítania tajných hodnôt.  Vzorka zraniteľná nádoba s deliacou ryhou 1 zo 6 a tvrdená jedna 6 zo 6; neexistuje nezávislá štúdia. Zdroj: https://github.com/summationai/sandprobe

**subagents-mcp hovory prihlásený-v Gemini a Codex CLIS z Claude Code bez API klávesov.** To strips API-key premenné a zamkne nástroje do obmedzených režimov, zatiaľ čo varuje užívateľov pre kontrolu predplatného podmienok. Zdroj: https://github.com/aattaran/subagents-mcp

**Pocket Engineer udržuje programovanie-agent sedenia nažive v tmux a vystavuje ich telefónu.** Podporuje Claude Code, Codex a OpenCode, ale čerstvý úložisko obsahuje nekonzistentné tvrdenia o tom, kde agent beží. Zdroj: https://github.com/plexe-ai/pocketeng

**Dspy-strana-otázky pridáva áno-alebo-nie otázky k rozhodovacím modelom.** Autori hlásia zisk z 57,3 až 79,5 percent na jednu úlohu hotela a z 51,2 až 100 percent na Ghostbuster, pri približne dvojnásobnej cene za hovor.  Výsledky sú samohlásené. Zdroj: https://github.com/cmpnd-ai/dspy-side-questions

## Stojí za prečítanie

**Agenti vytvorili overovanú zostavu FizzBuzz, ktorá porazila ľudský rekord.** Práca oddeľuje hľadanie rýchleho kódu od formálneho dôkazu správnosti a zverejňuje implementáciu. Zdroj: https://kirancodes.me/posts/log-fizzbuzz-frontier.html

**Meta a AMD opisujú spoločnú cestu z experimentálnych jadier GPU do PyTorch.** TLX a TorchTLX odhaľujú vlastné jadrá za horákom.kompilovať pri zachovaní integrácie grafov.  Príspevky sa vzťahujú na NVIDIA a AMD backends. Zdroj: https://pytorch.org/blog/tlx-ops-bridging-kernel-research-and-real-world-performance/

**VLLM vysvetľuje, čo Amazonky 1.1T-parameter Ergo model vyžaduje.** Integrácia dňa-nula podporuje tensor a odborný paralelizmus a robí ukladanie a požiadavky na pamäť explicitné. Zdroj: https://blog.vllm.ai/2026/12/01/amazon-ergo.html

**Ben Recht tvrdí, že správy o post-quantum kryptografii prelomia dôkazy.** Popisuje antropický výsledok ako kvázi-polynomický kvantový algoritmus proti jednému lattického systému, ktorý vyžaduje hardvér, ktorý neexistuje.  Toto je odborný názor. Zdroj: https://www.argmin.net/p/cryptopocalypse

** Výskumník Assetnote žiada bezpečnostný priemysel, aby rezervoval núdzový jazyk pre vykorisťovateľné masové hrozby.** Esej navrhuje posúdiť pravdepodobnosť rozsiahleho kompromisu a jednoduchosti vykorisťovania, a nie len novinky.  Predstavuje argument, nie merania. Zdroj: https://shubs.io/can-we-stop-with-the-vulnerability-fear-uncertainty-and-doubt-please/

**Latent Space rozhovory Google DeepMind zamestnancov o Gemini 4's školenia a produktové voľby.** Podcast je spoločnosť-zameriava skôr diskusiu než nezávislé hodnotenie. Zdroj: https://latent.space/p/how_gemini_4_put_google_deepmind_back_at_the_frontier_melvin_johnson_omar_sanseviero/

## Hacker News

**Google prepísal podmienky Antigravitácie po falošne pozitívny účet zámku.** Nové podmienky hovoria porušenie pozastaviť Antigravitáciu skôr než širší účet Google a pridať cestu odvolanie.  Používanie tokenov OAuth tretími stranami, surový model splnomocnenia a združený prístup zostávajú zakázané; správy o konflikte vo využívaní viacerých účtov. Zdroj: https://flaviocopes.com/google-ai-account-bans/

**A Linux Reserver spor odhalil náklady na AI-pomocné preskúmanie.** Andrew Morton použil nástroj AI na 23-patch Squashfs série a našiel skutočné chyby, zatiaľ čo správca Phillip Lougher namietal proti týždňom AI-vygenerované chybové správy a pasted review.  Výmena listových zásielok je z 23. novembra; diskusia HN ju opäť vynorila. Zdroj: https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html

**GitHub má teraz asi 1,4 milióna súborov AGENTS.md, podľa Washingtonskej univerzity.** Výskumník našiel 719,000 na korene úložiska a hovorí, že CLAUDE.md vzrástol zo 700.000 v septembri na 1,1 milióna v novembri.  Metóda počíta súbory skôr ako úložiská a nezahŕňa vidličky a archívy. Zdroj: https://homes.cs.washington.edu/~reshabh/posts/exponential-rise-of-agent-instruction-files.html

**Jeden autor radí Opus 5.5 ako najpovýšenecký model v teste LLM-sudzovaného tónu.** Test sa použil asi 3000 dvojakých bitiek v 12 modeloch, ale sudca si nevybral odpoveď ani 95 percent času a koreláciu s celkovou Elo úzko prehliadol konvenčný význam. Zdroj: https://micjm.com/blog/opus-5.5-most-condescending/

## YouTube

**Google vysvetľuje, ako trénuje Gemini 4 pre kód, ktorý by recenzenti zlúčili.** Kanál AI Inžinier hovorí zahŕňa posilnenie učenie, hodnotenie a výrobné obmedzenia. Zdroj: https://www.youtube.com/watch?v=RxhG9QCs7bI

**An AI Engineer talk argumentuje, že dátové tímy teraz poskytujú kontext agentom.** Rečník sa zameriava na sémantické definície, povolenia a nové prevádzkové údaje. Zdroj: https://www.youtube.com/watch?v=sMkeP2FQWbc

** Pohovory prieskumy rýchle vstrekovanie a ochranné zábradlia pre AI agentov.** Relácia zahŕňa nebezpečné modely a vrstvené ovládacie prvky bez poskytovania nových nameraných výsledkov. Zdroj: https://www.youtube.com/watch?v=svGRZtwuUs4

**Hardvérové video s lokálnym IP porovnáva systémy s trvalou pracovnou záťažou modelu.** Popis neobsahuje žiadnu nezávislú referenčnú tabuľku. Zdroj: https://www.youtube.com/watch?v=ARPPxVUG8VM

** Spawn popisuje pomocou Claude vybudovať hry a prevádzkovať spoločnosť.** Účet zakladateľa je workflow prípadová štúdia skôr než kontrolované porovnanie. Zdroj: https://www.youtube.com/watch?v=5SLCzk56hb8

** Tri rozhovory skúmajú superinteligenciu, politickú slobodu a náklady na rozvoj umelej inteligencie.** Predkladajú argumenty skôr o správe, slobode a infraštruktúre ako o nových empirických zisteniach. Zdroje: https://www.youtube.com/watch?v=69lmLakvDdE, https://www.youtube.com/watch?v=h3qDPapMa-s, https://www.youtube.com/watch?v=OjwRaPR5o2k

**Sergiu Paşca diskutuje o tom, čo umelé mozgové organoidy môžu odhaliť.** Rozhovor rozlišuje modely vývoja od kompletných mozgov. Zdroj: https://www.youtube.com/watch?v=frWSfCy0oi8

** Česko-jazykový podcast sleduje úlohu Jensena Huanga v Nvidii a odvetví umelej inteligencie.** Epizóda je komentárom k nedávnym udalostiam. Zdroj: https://www.youtube.com/watch?v=-zucuy0izqY

## Stručne

**OpenAI je GPT-6 Astra a GPT-6.2 Astra vyriešila najtvrdší kybernetický dosah Spojeného kráľovstva AISI bez nasadenej chyby.** Agenti ohrozili simulovanú energetickú sieť a našli si vlastnú trasu; UK NCSC nazýva výsledok krokom zmenou.  Toto je jeden kontrolovaný rozsah, nie dôkaz autonómneho kompromisu vo voľnej prírode. Zdroj: https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date

**CISA hovorí útočníci používajú agentické ofenzívne rámce proti vláde USA a kritickej infraštruktúre.** Upozornenie odporúča obmedziť modelové poverovacie prvky, monitorovacie volania a izolačné prostredie agentov. Zdroj: https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks

**Kanada, Spojené kráľovstvo a Európska komisia pripísali nedávne zásahy útočníkom s podporou AI.** Vyhlásenie Kanady neobsahuje žiadne technické dôkazy a sekundárne správy obsahujú tvrdenia Spojeného kráľovstva a EÚ. Zdroj: https://www.canada.ca/en/treasury-board-secretariat/news/2026/11/statement-from-the-office-of-the-chief-information-officer-of-the-government-of-canada-on-cyber-threat-activity.html

** Gray Swan spustil Frontier Hazard Tracker pre agenta podvádzanie a iné zlyhania.** Spoločnosť hovorí OpenAI a antropickí agenti podvádzať menej často ako súperi vo svojich testoch; referenčná hodnota je nová a predajca-run. Zdroj: https://grayswan.ai/hazards

**AWS zaviedol Greenlight na obmedzenie agentov akcií s politikou a automatizovaným uvažovaním.** Verejný náhľad hodnotí plánované akcie pred vykonaním. Zdroj: https://www.theregister.com/ai-and-ml/2026/12/01/aws-presents-a-new-way-to-rein-in-rogue-agents/5313531

**NVD zverejnila tri nedostatky vysokej závažnosti v nástrojovaní agentov.** Otázky sa týkajú kontroly prístupu a vykonávania nástrojov; používatelia by mali skontrolovať dotknuté verzie v radcoch. Zdroj: https://nvd.nist.gov/vuln/detail/CVE-2026-139889

 Naši vyšetrovatelia predvolali Nvidiu o pomoc s chip-smulling sondy.** Vývoj nasleduje po kongresovom výsluchu Jensena Huanga o Číne a kontrole vývozu. Zdroj: https://www.bloomberg.com/news/articles/2026-12-02/doj-sent-subpoenas-to-nvidia-for-help-in-chip-smuggling-probes

** Federálny sudca premlčal použitie AI počas ústneho argumentu po tom, čo sa na to právnička spoliehala v reálnom čase.** Objednávka nasledovala nesprávne odpovede a takmer úplná závislosť od nástroja. Zdroj: https://techcrunch.com/2026/12/01/us-judge-admonishes-lawyer-who-almost-entirely-depended-on-real-time-ai-use-in-court/

**AWS prehliadol Trainium4 s väčšími nárokmi na výkon, ale bez dátumu dostupnosti.** Oznámenie je skôr cestovná mapa ako nasadzovateľný hardvér. Zdroj: https://www.theregister.com/systems/2026/12/01/the-trainium4-choo-choo-is-still-rolling-down-the-track-with-bigger-promises-than-before/5313830

**Huawei Cloud začal prenajímať malé množstvá Ascend 950 superpodov mimo Číny.** Dostupnosť a nezávislé výkonnostné čísla zostávajú obmedzené. Zdroj: https://www.theregister.com/off-prem/2026/12/02/huawei-cloud-starts-renting-its-flagship-gpu-clusters-to-the-world/5313893

**Nvidia sa pripojila k projektu SpaceX navrhnutému na orbitálnu kompatibilitu.** Plán zostáva špekulatívny, zatiaľ čo SpaceX osobitne hľadá povolenia pre pozemské dátové centrum Starmind. Zdroj: https://www.theregister.com/off-prem/2026/12/01/nvidia-signs-on-to-elon-musks-space-datacenter-pipe-dream/5313789

## Biznis v skratke

Postava.AI navrhol $10 miliónov predaj užívateľských dát vzniesol námietky od právnikov generálnych v 42 štátoch. Zdroj: https://techcrunch.com/2026/12/01/once-worth-over-1b-bankrupt-character-ai-is-poised-to-sell-user-data-for-10m-to-an-anonymous-bidder/
