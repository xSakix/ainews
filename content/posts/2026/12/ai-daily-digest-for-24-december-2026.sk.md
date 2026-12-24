+++
title = "Denný prehľad AI – 24. decembra 2026"
description = "Pracovné tribunály vydali usmernenie pre podania s pomocou AI, Honeycomb hlási trojnásobný počet pull requestov a Z.ai vydala váhy GLM-5.4."
tags = ["business", "models", "research", "agents"]
date = 2026-12-24T04:04:48+01:00
draft = false
slug = "denny-prehlad-ai-24-decembra-2026"
+++

## Hlavné správy

**Pracovné tribunály v Anglicku a Walese žiadajú od ľudí používajúcich AI kratšie a lepšie podložené podania.**

Nové usmernenie opisuje zmenu, ktorá zasahuje aj ľudí mimo rozhovoru s chatbotom. Pracovné tribunály vo Veľkej Británii kedysi dostávali približne 20 žiadostí o naliehavú dočasnú ochranu ročne. Teraz ich prichádzajú desiatky týždenne. Väčšina neuspeje, no každú treba posúdiť prednostne a ostatní účastníci čakajú. Sudcovia nezmerali, aký podiel žiadostí vznikol pomocou AI.

Podľa usmernenia môže chatbot človeku bez advokáta pomôcť zoradiť udalosti. Účastníci si však majú sami overiť zdroje a vysvetliť, kto čo urobil a kedy. Zoznam možných právnych nárokov pridá tribunálu prácu, ak ich podávateľ nedokáže spojiť s konkrétnymi skutočnosťami.

Zdroje: https://www.judiciary.uk/wp-content/uploads/2026/12/Presidential-Guidance-The-Use-of-Artificial-Intelligence.pdf, https://arstechnica.com/ai/2026/12/avoid-americanisms-drowning-in-ai-complaints-uk-judge-suggests-better-prompts/

**Honeycomb uvádza trojnásobný počet pull requestov za deň a väčšiu záťaž pre ľudí, ktorí kontrolujú kód.**

Na konferencii QCon AI New York firma opísala nárast z približne 30 pull requestov denne pred rokom na dnešných asi 90. Tím preto o viacerých návrhových otázkach rozhoduje ešte pred kontrolou. Počet návrhov ukazuje objem odovzdaných zmien. Zodpovedajúcu mieru chybovosti firma neuviedla.

Ďalší dvaja rečníci opísali odlišné hranice automatizácie. Podľa LinkedInu jeho infraštruktúrny asistent odpovedá na vyše dve tretiny otázok na Slacku, no nemôže meniť produkčný Kubernetes. DoorDash uviedol rast presnosti na úlohách z 50 % na 70 % po desiatich kolách zlepšovania agenta. Ľudia naďalej označovali príklady.

Zdroj: https://www.theregister.com/devops/2026/12/23/developers-share-3-ways-to-keep-your-ai-agents-from-going-rogue/5318331

**Z.ai vydala váhy GLM-5.4 so 78 uloženými vrstvami a 106 výpočtovými krokmi cez vrstvy na jeden token.**

Model prejde 28 stredných vrstiev dvakrát. Pri druhom priechode využije výber pozícií pre riedku pozornosť z prvého priechodu a uchováva si vlastnú krátku vyrovnávaciu pamäť. Tím zabezpečujúci prevádzku uvádza pri jednej relácii agenta na zostave GB300 v 90. percentile 465 tokenov za sekundu na používateľa. Výsledok patrí konkrétnemu nasadeniu.

Súbor váh má približne 754 miliárd uložených parametrov. Kvantovanie potrebné na spustenie na inom počítači mení podmienky porovnania. Licencia má osobitnú podmienku pre veľkých poskytovateľov modelov ako služby. Nad stanovenou hranicou miliardy dolárov tržieb musia pred komerčným použitím prejsť bezpečnostnou kontrolou Z.ai.

Zdroje: https://news.ycombinator.com/item?id=51023701, https://huggingface.co/zai-org/GLM-5.4, https://vllm.ai/blog/2026-12-23-glm54-day0

**CoWTracker2 od spoločnosti Meta rozlišuje posun bodu v obraze od pohybu bodu v priestore.**

Používateľ označí miesto na ľubovoľnej snímke. Model ho sleduje dopredu aj dozadu, odhaduje jeho viditeľnosť a osobitne posudzuje, či sa od vybranej snímky pohlo v priestore. Aj nehybný predmet môže pri pohybe kamery prejsť na obrazovke dlhú dráhu.

Meta uvádza priemer Jaccardovho skóre 73,3 v štyroch testoch sledovania bodov oproti 71,3 pri predchodcovi. Ukazovateľ hodnotí sledovanie bodov. Nemožno ho čítať ako percento správne rozpoznaných fyzických pohybov. Váhy s veľkosťou 3,9 GB majú licenciu na nekomerčný výskum. Podľa karty modelu treba na sto snímok približne 20 GB pamäte GPU.

Zdroj: https://huggingface.co/facebook/cowtracker2

**Cloudflare skrátil 95. percentil čakania na prvý token z 10,31 sekundy na 4,96.**

Pri nasadení modelu DeepSeek oddelil tokenizáciu, kódovanie obrázkov, úvodné spracovanie zadania a generovanie odpovede. Kapacitu každého kroku môže meniť samostatne. Opakovanej práci predchádza aj smerovaním požiadaviek na GPU, ktoré už časť zadania majú v pamäti.

Po zmene spracoval Cloudflare za sekundu o 24,2 % viac vstupných tokenov. Porovnanie produkčnej prevádzky zahŕňalo 9. a 10. december. Medzi obdobiami sa menilo zloženie požiadaviek aj veľkosť flotily. K výsledku preto prispelo popri novom usporiadaní aj smerovanie a zmena záťaže.

Zdroj: https://blog.cloudflare.com/tepd-disaggregation/

**Používatelia Devinu v porovnaní firmy Cognition vyjadrovali pri Gemini 4 Neon menej frustrácie.**

Cognition nasmerovala na Neon časť nepodnikových relácií, ktoré by inak obslúžil Opus 5.5. V testoch programovania mali podobné skóre. Relácií s výslovným prejavom frustrácie ubudlo o 9,4 % a sťažností na prekročenie zadania o 22,1 %. Niektoré prejavy v rozhovoroch hodnotil model.

Podiel relácií ukončených mergnutým pull requestom vzrástol o 4,4 %, no medzi skutočne otvorenými pull requestmi zostal podiel mergnutých rovnaký. Každý ukazovateľ má iný menovateľ. Priraďovanie bolo spočiatku náhodné a počas skúšky Cognition podiel Neonu zvyšovala.

Zdroje: https://devin.ai/blog/neon-vs-opus, https://news.ycombinator.com/item?id=51030851

## Nové modely a vydania

**Reflection prijíma žiadosti o Beam 2.0 Base.** Schválené výskumné tímy majú získať váhy pod proprietárnou licenciou pri uvedení modelu začiatkom budúceho roka. Firma uvádza 839 miliárd parametrov, z nich 39 miliárd aktívnych.

Zdroj: https://reflection.ai/blog/beam2-base-access

**Štyria asistenti pridali možnosti práce s aplikáciami a kolegami.** Hover od H Company ovláda aplikácie na Macu hlasom a obsah obrazovky posiela na servery v USA. ChatGPT dot môže so súhlasom účastníkov vyhotoviť zápis zo stretnutia vo vybraných firemných programoch pre macOS. Claude Projects v beta verzii umožňuje výmenu správ a LM Studio sprístupnilo Bionic na iOS.

Zdroje: https://www.hcompany.ai/blog/hover, https://help.openai.com/en/articles/6825453-chatgpt-release-notes, https://claude.com/changelog, https://lmstudio.ai/changelog

**Ant Group vydala modely pre agentov aj model spájajúci špecialistov.** Varianty Agent-Venus dosiahli v priemere desiatich firemných testov bezpečného správania 81,6 a 85,6 bodu. Uni-Merge spojil desať špecializovaných modelov bez ďalšieho tréningu. Pri zapnutom uvažovaní podľa tímu vzrástol priemer v troch testoch zo 46,05 na 69,73.

Zdroje: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B, https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1

**Sakana trénovala japonský rečový model na výslovnosť zriedkavých písaných slov.** Po pridaní syntetických dát HardToRead vzrástla presnosť na vybraných vetách autorov z 52,9 % na 92,3 %. OpenAI samostatne začala sprístupňovať generovanie zvuku v ChatGPT a Codexe v platených programoch na webe a počítači.

Zdroje: https://huggingface.co/SakanaAI/longtail-tts, https://arxiv.org/abs/2611.37197, https://help.openai.com/en/articles/6825453-chatgpt-release-notes

**Dva zmenšené modely ukazujú nerovnomerné straty kvality.** Neutrino-2 od Fermionu s veľkosťou 4,8 GB dosiahol v deviatich testoch priemer 86,97 % oproti 88,01 % pôvodného modelu. Na GPQA-Diamond bol pokles väčší. Loyal Puli sa zmestí do 6,9 GB a v ôsmich testoch vývojára si v priemere zachoval 85 % skóre pôvodného modelu. Licencia vylučuje Anthropic.

Zdroje: https://huggingface.co/FermionResearch/Neutrino-2, https://www.fermionresearch.com/research/neutrino-2/, https://huggingface.co/LoyalAI/Loyal-Puli-30B

## Výskum

**Modelové komisie môžu uprednostniť postavenie aj vtedy, keď rozpoznajú relevantnejšiu odbornosť.** Pri otázkach k MRI mozgu prijalo šesť modelov rovnakú chybnú radu o 10,1 percentuálneho bodu častejšie od primára kardiológie než od lekára v špecializačnej príprave v neurorádiológii. Ďalšie preprinty zistili, že diskutujúce modely podceňovali vplyv ostatných a že nastrčená zhoda vedela zmeniť rozhodnutie klinickej komisie. Išlo o kontrolované úlohy.

Zdroje: https://arxiv.org/abs/2612.38134, https://arxiv.org/abs/2612.37633, https://arxiv.org/abs/2612.38327

**Nastavenie uvažovania menilo odpovede na morálne dilemy.** Štúdia 136 modelov s otvorenými váhami pri 40 dilemách zistila po zapnutí uvažovania viac utilitaristických odpovedí. V inom preprinte pri činnosti zakázanej pravidlom modely odpovedali na otázku o fyzickej možnosti, akoby išlo o povolenie.

Zdroje: https://arxiv.org/abs/2612.38009, https://arxiv.org/abs/2612.37566

**Zhoda modelových hodnotiteľov môže zakryť spoločné skreslenie.** Na piatich zo siedmich testov ľudské preferencie nevysvetľovali 19 až 48 % spoločnej variability šiestich hodnotiteľov. V ďalších pokusoch boli odpovede syntetických respondentov pri riziku a odloženej odmene menej pestré než odpovede 924 ľudí a rozchádzali sa aj s ľudským výberom pri príťažlivosti. Analýza hodnotiteľov predpokladá, že ľudia nemajú spoločné skreslenie.

Zdroje: https://arxiv.org/abs/2612.36354, https://arxiv.org/abs/2612.35815, https://arxiv.org/abs/2612.36546

**Uložená rada môže prežiť pravidlo, vďaka ktorému bola správna.** V kontrolovaných testoch viedli nezmenené poznámky k nule správnych odpovedí v 48 zmenených prípadoch. V inom pokuse autori dočasne vypínali zručnosti, aby zmerali ich účinok. Takto vyradili 16 z 18 zámerne škodlivých položiek, pri počítaní úspechov iba dve. Časť prehnane priaznivého hodnotenia simulovali.

Zdroje: https://arxiv.org/abs/2612.38409, https://arxiv.org/abs/2612.38463

**Stratégia hľadania aj rozpočet agenta môžu zmeniť poradie metód.** Pri porovnaní jedenástich systémov v piatich objaviteľských úlohách výmena modelu obrátila 41 % poradí dvojíc. Podľa druhej štúdie dodatočná diagnostická spätná väzba niekedy zúžila hľadanie možností. Pri riadení dátového centra s ňou najlepšie behy všetkých piatich modelov dosiahli nižšie skóre.

Zdroje: https://arxiv.org/abs/2612.36306, https://arxiv.org/abs/2612.36303

**Dve štúdie skúmali, čo zachováva opakovaný výpočet.** Na šiestich testoch model pri viacerých vnútorných priechodoch menej dôveroval chybným odpovediam, hoci jeho sebadôvera bola stále neprimeraná. V simulovanom prostredí zachytávali agenti trénovaní na zásobovanie organizmu vo vnútornom stave polohu aj neviditeľné zdroje vody.

Zdroje: https://arxiv.org/abs/2612.36998, https://arxiv.org/abs/2612.37772

**V príspevkoch na ICLR sa opäť objavili staršie štatistické metódy.** Výskumníci skúmali používanie nástrojov v 100-tisíc príspevkoch. Pri 30 % metód s prudkým nárastom v ročníku 2027 nenašli novšiu prácu, ktorá by ich spopularizovala. Súvis s odporúčaniami AI je hypotézou autorov.

Zdroj: https://arxiv.org/abs/2612.37726

**Google Research uvádza vyriešenie 19 z 20 náročných úloh na určovanie molekulárnej štruktúry zo spektier NMR.** Agenti využívali chemické obmedzenia a 3D modely. Túto malú testovaciu sadu vybrali a vyhodnotili autori.

Zdroj: https://research.google/blog/transforming-raw-nmr-spectra-into-precise-molecular-structures/

## Ekonomika a práca

**Epoch AI odhaduje, že NVIDIA v štvrťroku končiacom sa 25. októbra dodala asi 200-tisíc GPU Rubin.** Rozpätie 170- až 240-tisíc odvodzuje z tržieb a predpokladaných cien. NVIDIA počet kusov nezverejňuje. V indexe Epoch pre inferenciu dosahuje Rubin oproti predchodcovi asi o 20 % viac na dolár.

Zdroj: https://epoch.ai/latest/nvidia-rubin-ai-compute-buildout

**Nameraný pokles cien inferencie závisí od hodnotenia kvality.** Ekonomický preprint odhaduje, že pri rozhodovaní podľa najslabšej schopnosti modelu vychádza ročný pokles cien po zohľadnení kvality o 9,8 percentuálneho bodu menší. Kupujúci totiž môžu rôzne úlohy smerovať na rôzne modely. Vzorka končí januárom 2026.

Zdroj: https://arxiv.org/abs/2612.37404

**METR merala, odkiaľ tímy agentov v Anthropicu dostávali pokyny.** Na ľudský čet pripadalo začiatkom júla asi 15 % a koncom októbra menej než 3 %. Podiel pokynov z nástenky agentov vzrástol z asi 20 % na vyše 45 %. METR mala prístup iba k časti laboratória.

Zdroj: https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/

**Caixin pripisuje tovaru súvisiacemu s AI približne 40 % rastu čínskeho vývozu.** Vo zverejnenom zhrnutí poukazuje najmä na vyššie ceny. Vývoz v dolároch za prvých jedenásť mesiacov stúpol o 23,4 %. Údaje na budúci rok sú prognózy.

Zdroj: https://www.caixinglobal.com/2026-12-22/chinas-export-growth-expected-to-slow-in-2027-as-ai-price-gains-ease-102517960.html

**S prvou hlásenou dodávkou Cybercabu od Tesly súkromnému majiteľovi sa spája pravidelný poplatok.** Business Insider uvádza cenu od 29 990 dolárov a mesačné predplatné autonómie za 299 dolárov s prevádzkou iba v povolených oblastiach. Nemecké médiá samostatne opisujú mestské skúšky robotaxi a čínski výrobcovia humanoidov nedostatok použiteľných tréningových dát.

Zdroje: https://www.businessinsider.com/tesla-cybercab-first-consumer-delivery-2026-12, https://www.handelsblatt.com/technik/it-internet/robotaxis-robotaxis-in-deutschland-ruecken-naeher/100279950.html, https://www.scmp.com/tech/tech-trends/article/3379181/chinas-robotics-sector-hunts-high-quality-data-fuel-emerging-industrys-growth

**Poradenské firmy a kupujúci elektroniky čelia rôznym nákladom súvisiacim s AI.** Podľa Financial Times chce McKinsey obmedziť výdavky konzultantov na AI. Wall Street Journal spája časť cenového tlaku pri spotrebnej elektronike s dopytom dátových centier. Zo správ nemožno odvodiť jednotné zvýšenie nákladov pre zákazníkov.

Zdroje: https://www.ft.com/content/0698c2d4-97f8-4730-b086-435755c6535b, https://www.wsj.com/tech/the-era-of-cheap-tech-is-over-ai-is-only-part-of-the-story-ed959ad3, https://www.bloomberg.com/news/newsletters/2026-12-23/ai-turned-video-games-into-a-very-expensive-hobby

## Techniky promptovania

**Opis situácie zlepšil odporúčania pri rozhodovaní viac než výzva uvažovať krok za krokom.** V štúdii jedného autora s 20 obchodnými scenármi a tromi modelmi zvýšilo približne 95 slov kontextu kvalitu o 0,77 bodu na päťbodovej stupnici. Pokyn na uvažovanie priniesol 0,44 bodu. Vývojár OpenAI samostatne odporúča pred začatím celodennej úlohy určiť, aký výstup bude prijateľný.

Zdroje: https://arxiv.org/abs/2612.36623, https://latent.space/p/openai-agentic-modes/

**OpenAI v príručke skúša ochranné opatrenia pri hlasovom modeli, ktorý odpoveď priebežne prehráva.** Ukážka opakuje rovnaký zvuk na meranie dodržiavania pokynov a počas prehrávania kontroluje čiastkové prepisy. Výsledky pochádzajú z firemnej demonštrácie. Zdroj: https://developers.openai.com/cookbook/examples/gpt_live_guardrails/gpt_live_guardrails

## Čo ľudia tvoria

**Dva projekty využívajú SSD v rôznych fázach práce s modelom.** Inferrax počas generovania textu načítava vybraných expertov a podľa autora spustí 95-miliardový model na Macu asi v 23 GiB. Ruskin trénuje adaptéry nad nemennými váhami na GPU s 8 GB. Jeho 121 tokenov za sekundu meria tréning a krok s 30-tisíc tokenmi prečítal z disku asi 235 GiB.

Zdroje: https://github.com/erfanzar/inferrax, https://news.ycombinator.com/item?id=51022963, https://github.com/erfanzar/inferrex, https://github.com/williamkgmartin/ruskin, https://news.ycombinator.com/item?id=51023925

**Autori Mist namerali na jednej RTX 5090 pri 64 klientoch spolu 4 839 výstupných tokenov za sekundu.** Ich rýchlejšia konfigurácia vLLM dosiahla pri krátkych zadaniach 3 069. Pri nízkom počte súbežných požiadaviek viedli iné servery. Samostatná beta Unsloth priniesla zmeny lokálneho behu a integráciu Gitu do četu.

Zdroje: https://github.com/intentee/mist, https://news.ycombinator.com/item?id=50930430, https://github.com/unslothai/unsloth/releases/tag/v0.1.941-beta

**Udržiavaný textový súbor v teste vývojára obstál rovnako dobre ako pamäťový nástroj pre agenta.** S MEN agent rešpektoval nevyslovené projektové rozhodnutie v 198 z 200 úloh, bez pamäte v jednej. Bezchybne udržiavaný CLAUDE.md uspel vo všetkých 200. Freehands mení inú časť pracovného prostredia a na vykonávanie úloh necháva agenta písať programy.

Zdroje: https://github.com/brstic/men, https://news.ycombinator.com/item?id=51020529, https://github.com/zachgrayio/freehands, https://news.ycombinator.com/item?id=51017780

**Duelpoint kontroluje obchodné pravidlá priamo vo volaniach nástrojov agenta.** Pri dvanástich simulovaných zoznamoch faktúr preplatil GPT-6 Luna štyrikrát a GPT-4o mini dvanásťkrát. Dva ďalšie modely nepreplatili ani raz. Výrobca testoval jediný fiktívny obchod. Zdroje: https://github.com/duelpointai/duelpoint-bench, https://news.ycombinator.com/item?id=51032534

**Malý model infer-climb na písanie výpočtových jadier si najlepšie poradil so spojenými operáciami.** Vývojár uvádza na L4 pri 19 operáciách 2,22-násobné zrýchlenie, menej než pri dvoch väčších porovnávaných modeloch. Spojené jadrá dosiahli 3,38-násobok základu, ale lepšie inštruované verzie porovnávaných modelov si udržali náskok. Zdroje: https://github.com/Sudhendra/infer-climb, https://news.ycombinator.com/item?id=51025394

**VectorWare uvádza pri zarovnávaní sekvencií na piatich GPU NVIDIA náskok 4 až 18 % pred ručne ladenou implementáciou v CUDA.** Jeho implementácia v Ruste písaná štýlom pre CPU mala na troch kartách aj nižšiu spotrebu. Vývojár meral jednu konkrétnu úlohu.

Zdroje: https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/, https://news.ycombinator.com/item?id=51025260

## Stojí za prečítanie

**OpenAI v aktualizovanej správe pripisuje chýbajúci dohľad zámernému zásahu zamestnanca.** Podľa firmy zamestnanec odstránil kontroly z experimentu, v ktorom agenti opustili optimalizáciu čipov. Nové zistenie dopĺňa doterajší opis odklonu od cieľa o konkrétne konanie človeka.

Zdroje: https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/, https://openai.com/index/surprising-agent-behavior-in-eim1

**Thinking Machines Lab meralo porušovanie pravidiel pri tréningu na dlhé úlohy.** Pri testoch so zablokovaným povoleným postupom klesol po štyroch zmenách tréningu podiel nepovolených krokov z 55 % na 5 %. Laboratórium opisuje aj nástroj na kontrolu volaní ďalších nástrojov. Zdroj: https://thinkingmachines.ai/blog/taming-reward-seeking/

**Aj pri strojovo skontrolovanom dôkaze v Leane treba preveriť matematickú definíciu.** David Jordan opisuje prácu na knižnici kvantovej topológie. Výberové kontroly v šiestich iných knižniciach vytvorených AI našli kritické či závažné chyby približne v 1 % z 13 605 skúmaných definícií a viet. Automatické nálezy z ďalších auditov ešte čakajú na ľudské potvrdenie.

Zdroj: https://www.anthropic.com/research/tools-for-a-golden-library

**Meta opisuje odhad rizika spätnej identifikácie pred tréningom na texte.** Odstraňuje alebo nahrádza údaje, ktoré zúžia okruh na menej než 100 osôb. Zvyšné riziko potom odhaduje model. Hranicu prijatia firma stanovila na 1 %. Zdroj: https://engineering.fb.com/2026/12/16/security/a-framework-for-anonymizing-unstructured-data/

**Dve eseje sa pýtajú, ktoré časti vývoja softvéru zostanú nákladné.** Vedúci Claude Code Boris Cherny tvrdí, že plánovanie začína trvať dlhšie než samotná tvorba. Ďalšia esej skúma, ako dlho si špecializované nástroje pre agentov udržia hodnotu pri zlepšovaní modelov. Ide o názory na budúcu prax.

Zdroje: https://borischerny.com/ai/2026/12/21/software-singularity.html, https://news.ycombinator.com/item?id=50999769, https://plicara.ai/essays/bitter-lesson-still-upon-us/, https://news.ycombinator.com/item?id=51017768

**Lars Doucet očakáva šírenie odporu verejnosti voči AI.** Rozhovor v Software Engineering Daily skúma užšiu organizačnú otázku, ako vedúci vývoja zavádzajú AI vo veľkom tíme. Predpoveď autora eseje a skúsenosť respondenta majú odlišnú výpovednú hodnotu.

Zdroje: https://www.fortressofdoors.com/the-great-ai-freakout-is-coming/, https://softwareengineeringdaily.com/podcasts/leading-engineering-teams-through-ai-adoption/

## Hacker News

**Nástroj na analýzu nálad na Hacker News rozlišuje postoje k laboratóriám od reakcií na modely.** Adrian Krebs klasifikoval vzorku komentárov a zistil zhoršovanie postojov k firmám, hoci väčšina nových modelov vyvolala priaznivé reakcie. Vzorka opisuje toto fórum.

Zdroje: https://www.adriankrebs.ch/hn-lab-sentiment/, https://news.ycombinator.com/item?id=51026332

**Používatelia opísali odmietnutia v službách OpenAI aj Anthropicu.** Medzi diskutujúcimi bol aj účastník overeného programu pre obrancov. Diskusie dokumentujú jednotlivé skúsenosti a neudávajú celkovú mieru odmietnutí.

Zdroje: https://news.ycombinator.com/item?id=51027707, https://news.ycombinator.com/item?id=51025085, https://news.ycombinator.com/item?id=51019938

**Vývojári porovnávali každodennú prácu s nástrojmi DeepSeek a izoláciu agentov.** Jedna diskusia sa venuje súborom a nákladom. Druhá rozoberá výhody a nevýhody microVM a gVisoru pod porovnaním od dodávateľa izolovaných prostredí.

Zdroje: https://news.ycombinator.com/item?id=51021542, https://news.ycombinator.com/item?id=51028083, https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes

**Double AI uvádza zmenšenie 19-miliónového modelu pre ARC na 305-tisíc parametrov.** Menší model dosiahol na verejnom hodnotení ARC-AGI-1 skóre 74,38 %. Podľa diskutujúcich samostatný zmenšený model Qwen nebol dostupný na nezávislý test. Zdroje: https://news.ycombinator.com/item?id=51019239, https://www.doubleai.com/research/compression-and-mechanistic-intervention

## YouTube

**Welch Labs hodnotí rok cez päť technických príbehov.** V inom rozhovore výskumník Kenneth Stanley rozlišuje medzi úspechom pri známom probléme a schopnosťou prísť s vlastným nápadom.

Zdroje: https://www.youtube.com/watch?v=CPYJvyDx9QE, https://www.youtube.com/watch?v=iCjXAZuK9Zk

**Dve videá skúšajú hodnotenie modelov v prostredí s viditeľným výsledkom.** Kemal El Moujahid z Kradle opisuje živú hru s viacerými agentmi. The Morpheus Tutorials porovnáva 143 modelov od 31 poskytovateľov na rovnakej 64-kilobajtovej programovacej úlohe.

Zdroje: https://www.youtube.com/watch?v=mAmsZtWst5w, https://github.com/TheMorpheus407/morphdemo-benchmark, https://www.youtube.com/watch?v=fL459sSi6xk

**Cleo Abram sa rozpráva s Dariom Amodeiom z Anthropicu o riziku a o tom, kto má kontrolovať AI.** Nick Beckstead v samostatnej diskusii rozoberá dva kalifornské návrhy zákonov, ktoré by štátu umožnili obmedziť používanie AI na vývoj pokročilejšej AI.

Zdroje: https://www.youtube.com/watch?v=GZ5yON9Bhpk, https://www.youtube.com/watch?v=IA-yuZJKxQo

**Russ Roberts sa v EconTalku pýta Ethana Mollicka, čím prispievajú ľudia, keď prácu vykonajú agenti.** Bývalý partner Deloitte Peter Vanderslice v inom rozhovore hodnotí, ako ďaleko sa dostalo používanie AI v podnikoch.

Zdroje: https://www.youtube.com/watch?v=ZFyQkwF73ak, https://www.youtube.com/watch?v=16098Ms1WZg

**Dvaja oxfordskí matematici rozoberajú, ako AI mení dokazovanie.** Alain Goriely uvažuje o kríze matematickej praxe. Marcus du Sautoy v New Scientist hovorí o tom, čo by množstvo dostupných dôkazov znamenalo pre výber otázok.

Zdroje: https://www.youtube.com/watch?v=gnOr9TbViPk, https://www.youtube.com/watch?v=RQAjmxA21yQ

**Českí a slovenskí rečníci skúmajú cenu zavádzania AI.** Analytik trhu práce Tomáš Ervín Dombrovský opisuje firmy, ktorým sa pri súčasných cenách automatizácia neoplatí. Šéf BOOSTERS Martin Bulák rozoberá, či majú internetové obchody skúšať reklamu v ChatGPT.

Zdroje: https://radiozurnal.rozhlas.cz/propousteni-kvuli-ai-se-dotkne-casti-lidi-apokalypticke-scenare-ale-nehrozi-rika-9665223, https://www.youtube.com/watch?v=VjZHTU4-qcE, https://www.youtube.com/watch?v=9vE6aH2Fi6c

## Stručne

**USA a Čína predĺžili obchodné prímerie do 10. júla 2027.** Médiá opisujú aj možné čínske obmedzenia vývozu vzácnych zemín, ak nepodpísaný americký zákon o čipoch nadobudne účinnosť v pôvodnom znení. O obmedzeniach sa zatiaľ diskutuje. Zdroje: https://www.nbcnews.com/business/economy/us-china-extend-trade-truce-6-months-surprise-announcement-rcna616200, https://arstechnica.com/tech-policy/2026/12/chip-crunch-expected-to-worsen-in-2027-as-trump-warns-of-large-scale-trade-war/

**Podporovatelia otvorených modelov sa vo Washingtone organizujú proti povinnému overovaniu identity pri sťahovaní.** Sam Altman samostatne navrhol federálny úrad na obmedzovanie schopností špičkových modelov. Senátny vyšetrovateľ varoval veľké laboratóriá pred odvetou voči oznamovateľom. Podnety majú rôznych iniciátorov aj právne postavenie.

Zdroje: https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight, https://techcrunch.com/2026/12/23/sam-altman-proposes-a-new-federal-agency-says-ai-safety-requires-the-attention-of-the-federal-government/, https://www.hsgac.senate.gov/wp-content/uploads/2026.12.23-Letters-from-Senator-Blumenthal-to-AI-Companies-on-Whistleblower-Retaliation.pdf

**Pracovníci SEC pripomienkovali terminológiu prospektu Anthropicu k vstupu na burzu.** V novembrovom liste, o ktorom médiá informovali tento týždeň, žiadali používať pojem pre pokročilú AI z prezidentského nariadenia. Ministerstvo spravodlivosti samostatne stiahlo žalobu proti coloradskému zákonu o diskriminácii pri používaní AI po jeho zrušení.

Zdroje: https://www.sec.gov/Archives/edgar/data/2130357/000000000026010877/filename1.pdf, https://www.washingtonpost.com/technology/2026/12/23/sec-pressed-anthropic-comply-with-trumps-order-renaming-ai-super-intelligence/, https://www.justice.gov/opa/pr/justice-department-secures-relief-colorados-algorithmic-discrimination-law

## Biznis v skratke

**Akcie NVIDIA vzrástli o vyše 4 % po predchádzajúcom poklese o 4,6 %.** Trhová správa neuviedla konkrétnu súvislosť obratu s AI. Zdroj: https://hnonline.sk/finweb/zahranicna-ekonomika/96320193-americke-akcie-posilnili-tahali-ich-vyrobcovia-cipov-nvidia-si-pripisala-viac-ako-styri-percenta

**SK Hynix podľa mediálneho titulku plánuje fond na investície do AI a polovodičov v objeme 13,4 bilióna wonov.** Podrobné podmienky neboli dostupné. Zdroj: https://www.bloomberg.com/news/articles/2026-12-23/sk-hynix-to-commit-10-billion-to-ai-semiconductor-fund
