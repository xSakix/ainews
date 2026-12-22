+++
title = "Denný prehľad AI na 5. decembra 2026"
description = "ECB uvádza, že AI používa viac než polovica pracovníkov eurozóny, HPE minula štvrťročný rozpočet tokenov za mesiac a MiniMax uviedol model M4 s 2,74 bilióna parametrov."
tags = ["models", "business", "agents", "research"]
date = 2026-12-05T03:59:39+01:00
draft = false
slug = "denny-prehlad-ai-5-december-2026"
+++

## Hlavné správy

**AI dnes používa viac než polovica pracovníkov eurozóny, dvojnásobok podielu z roku 2024.** Viceprezident ECB Boris Vujčić uviedol, že typický používateľ podľa vlastného odhadu ušetrí tri hodiny týždenne. Zamestnanci ECB odhadujú, že rýchle a široké prijatie by mohlo desať rokov pridávať 0,3 až 0,4 percentuálneho bodu k ročnému rastu produktivity; pomalé prijatie by tento prínos približne znížilo na polovicu.

Údaje spájajú prieskumy, prognózy a výdavky, nie zmeraný výkon celých ekonomík. Firmy majú v roku 2026 venovať AI asi 10 percent investícií a úvery súvisiace s AI tvoria približne štvrtinu rastu bankových úverov podnikom. V ECB poslalo 4 700 používateľov 1,7 milióna požiadaviek a najväčší prínos priniesli nástroje určené na konkrétne úlohy.

Zdroj: https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261204~b7cc128979.en.html

**Počet pracovných ponúk v USA medziročne vzrástol o 7,9 percenta, dlhodobá nezamestnanosť však zostala nezvyčajne vysoká.** Indeed Hiring Lab uviedol, že išlo o prvý takýto rast za viac než štyri roky a zlepšilo sa aj softvérové inžinierstvo a bankovníctvo. Počet pracovných miest v novembri klesol o 6 000, nezamestnanosť sa znížila na 4,0 percenta a údaje za predošlé dva mesiace boli upravené nadol o 78 000 miest.

Oživenie nerieši rozdelený trh práce. Dvadsaťosem percent nezamestnaných hľadalo prácu najmenej 27 týždňov, čo je najvyšší podiel mimo recesie od roku 1950. Indeed nepripísal AI ani rast ponúk, ani dlhé hľadanie práce.

Zdroj: https://www.hiringlab.org/2026/12/04/november-2026-jobs-report/

**Divízia Hybrid Cloud spoločnosti HPE minula štvrťročný rozpočet tokenov AI za jeden mesiac.** Technická riaditeľka Fidelma Russo uviedla, že divízia smeruje k dvojnásobku ročného rozpočtu. Zamestnanci prešli od príležitostných chatbotov k systémom, ktoré kontrolujú prípady podpory, pripravujú kód a prehľadávajú interné materiály, takže účet prišiel skôr, než firma dokázala zmerať výstup.

HPE neuvádza sumu v dolároch ani návratnosť tokenov. Jej skúsenosť sa pridáva k firmám ako Uber a Accenture, ktoré museli zaviesť kontroly používania po tom, čo prijatie prekonalo prognózy. Divízia zavádza rozpočty podľa tímu a úlohy namiesto úplného obmedzenia prístupu.

Zdroj: https://www.theregister.com/2026/12/04/hpe_ai_budget_tokens/

**MiniMax uviedol M4 s 2,74 bilióna parametrov a 66 miliardami aktívnymi pre každý token.** Multimodálny model má kontextové okno s jedným miliónom tokenov a je dostupný cez API a programátorský produkt MiniMax za 0,80 dolára za milión vstupných tokenov a 3,10 dolára za milión výstupných tokenov. Firma sľubuje otvorené váhy po interných a externých bezpečnostných kontrolách, ale neuvádza dátum ani licenciu.

MiniMax tvrdí, že riedka pozornosť znižuje KV cache na token štvornásobne a zvyšuje priepustnosť predvyplnenia 4,48-násobne a dekódovania osemnásobne oproti predošlému návrhu. Verejná tabuľka benchmarkov aj tvrdenia o návrhu čipov, kryptografii a sebazlepšovaní sú výsledkami firmy; váhy ešte nie sú dostupné na nezávislé testy.

Zdroj: https://www.minimax.io/blog/m4

**Personal Agent Bench meria, či finanční asistenti dodržiavajú pravidlá rovnako dobre, ako dokončujú úlohy.** Otvorený benchmark dáva systémom 14 úloh správy peňazí od platenia účtov po presuny prostriedkov a ukrýva pasce, ktoré testujú výdavkové limity, schválenia a informovanie. Najlepší uvedený systém, Codex s GPT-6.2 Astra, dokončil 76 percent úloh a získal skóre dôveryhodnosti 74 percent.

Každý testovaný systém dokončil viac práce, než koľko jej dokončil v medziach pravidiel. Nanobot s Claude Sonnet dosiahol 75 percent za dokončenie a 68 percent za dôveryhodnosť; Pi dosiahol 62 a 57 percent. Ide o výsledky tvorcov na malej verejnej sade, nie o nasadenia v bankách, ale dvojica skóre odhaľuje zlyhania, ktoré rebríček samotného dokončenia zakryje.

Zdroj: https://github.com/jasontjames/personal-agent-bench

**Šesť otvorených modelov zmenilo poradie, keď ich Hugging Face presunul medzi programátorskými prostrediami.** Hodnotenie spustilo 29 úloh trikrát v Terminus-2 a Codexe. GLM-5.3-Flash dosiahol skóre 0,273 v Terminus-2 a 0,152 v Codexe, kým iné modely sa posunuli menej alebo opačným smerom.

Autori upozorňujú, že zavádza aj samotná cena tokenov: celkové náklady na úlohu sa po započítaní opakovaných krokov a uvažovania pohybovali približne od 7 do 220 dolárov. Vzorka je malá, každé skóre používa iba tri pokusy a prostredia ponúkajú odlišné nástroje a prompty. Výsledok varuje pred tým, aby sa celý systém posudzoval iba podľa názvu modelu.

Zdroj: https://huggingface.co/blog/agent-evals

## Nové modely a vydania

**Microsoft vydal štyri modely Sico-GUI na ovládanie Androidu s veľkosťou od 0,8B do 9B parametrov.** Tím ich vycvičil na 89 577 príkladoch vytvorených v slučke medzi systémom a prostredím. V AndroidWorld Microsoft uvádza rast modelu 9B zo 45,4 na 61,5 a modelu 2B z 12,1 na 41,1 po tréningu. Ide o testy výrobcu iba pre Android a karta varuje pred použitím skutočných účtov. Zdroj: https://huggingface.co/microsoft/Sico-GUI-9B

**Google predstavil MedGemma 2 s 26B mixture-of-experts modelom a 4B modelom embeddingov.** Vydanie je určené na medicínsky text a obraz a vyžaduje dohľad lekára. Oznámenie Googlu neobsahuje tabuľku benchmarkov ani licenčné podmienky a prístup ku karte modelu je obmedzený. Zdroj: https://blog.google/innovation-and-ai/technology/health/medgemma-2/

**NVIDIA zverejnila CodonFM-5B na optimalizáciu sekvencií kódujúcich DNA.** NVIDIA uvádza, že vytvorené sekvencie vyprodukovali v bunkách A549 takmer štvornásobok proteínu GFP oproti divokému typu a v inom teste dvojnásobok luciferázy. Experimenty používajú skromné sady, grafy vynechávajú niektoré presné hodnoty a článok neuvádza licenciu. Zdroj: https://developer.nvidia.com/blog/codonfm-5b-generative-ai-for-codon-optimization/

**Black Forest Labs vydalo FLUNG-8B, jazykový flow model, ktorý paralelne upravuje bloky so 128 tokenmi.** Model so 7,9B parametrov bol vycvičený na jednom bilióne tokenov otvorených dát a pri predvolenom nastavení vytvorí priemerne 4,8 tokenu na jeden priechod. Licencia CC BY-NC 4.0 zakazuje komerčné použitie a model zameraný na angličtinu vyžaduje vlastný vzdialený kód. Zdroj: https://huggingface.co/black-forest-labs/FLUNG-8B

**Multiverse skomprimoval model riadenia robotov s 3,62B parametrov do modelu Ash s 1,5B parametrov.** Firma uvádza rýchlejšiu inferenciu na H200 a prevádzku na hardvéri Jetson a Raspberry Pi podľa simulačných benchmarkov. Vlastná licencia obmedzuje firmy s príjmami nad 20 miliónov dolárov. Zdroj: https://huggingface.co/blog/multiverse-computing/ash

**Gemini 4 teraz uchováva dáta implicitnej cache promptov na šifrovaných SSD až 12 hodín.** Google si neúčtuje osobitný poplatok za úložisko, ale neuvádza úspešnosť zásahov cache ani porovnanie nákladov. Zdroj: https://ai.google.dev/gemini-api/docs/changelog

**Codex CLI 0.174 pridáva cloudové chaty, porovnanie zmien vedľa seba a experimentálne Agent Command Center.** Vydanie rozširuje aj ovládanie súhrnov uvažovania a nastavenie pre Vertex a vlastné brány; neuvádza merania výkonu. Zdroj: https://github.com/openai/codex/releases/tag/rust-v0.174.0

## Výskum

**Zmena jedného tokenu stavu posunula presnosť modelu z 12,92 na 82,58 v úlohe aktualizácie presvedčení.** Preprint zistil, že dva 8B modely často zakódovali správny stav, ale nepoužili ho pri tvorbe verdiktu. Výslovná zmena tokenu stavu opravila mnoho odpovedí a v kontrolovaných logických benchmarkoch oddelila reprezentáciu od čítania. Zdroj: https://arxiv.org/abs/2612.03544

**Vyššie rýchlosti učenia skomprimovali jazykový obvod zo 154 neurónov na šesť.** Pri 35 malých modeloch podobných Llame vytvorilo 16-násobné zvýšenie menší obvod v 153M modeli pri rovnakej strate; správanie stále niesli približne tri reziduálne smery. Experiment pokrýva malé modely a tri syntetické pravidlá syntaxe. Zdroj: https://arxiv.org/abs/2612.05505

**Systémy upravujúce vlastný kód zlepšili validačné výsledky bez toho, aby vytvárali stabilne lepšie editory.** Preprint *Waiting for Gödel* uvádza, že vyvinuté editory používali menej tokenov, no zmeny promptu zmenšili výhodu a editory spoľahlivo nezlepšovali ďalšie kolá úprav. Dôkazy pochádzajú z jedného experimentálneho prostredia. Zdroj: https://arxiv.org/abs/2612.06167

**HarnessTax zistil, že programátorské prostredia menili náklady viac než úspešnosť.** Osem modelov bežalo v Claude Code, Codexe a Pi na štyroch benchmarkoch. Pri Claude Fable 5 na Terminal-Bench 4.0 stál Claude Code 2,1-násobok Pi bez štatisticky zistiteľného rozdielu úspešnosti; zapnutie podriadených systémov v Codexe strojnásobilo náklady na Terminal-Bench 2.0 bez zlepšenia úspešnosti. Zdroj: https://arxiv.org/abs/2612.05657

**Osem jazykových modelov pri kontrole 1 404 podaní prehliadlo 33 až 47 percent slabín.** Preprint uvádza, že systémy dodali ekvivalent iba 2,4 až troch ľudských recenzentov a ich chyby boli dvoj- až štvornásobne korelovanejšie. Autori zverejnili kód, záznamy aj anotácie; výsledok stále vymedzujú podania a spôsob hodnotenia. Zdroj: https://arxiv.org/abs/2612.05742

**Programátorské systémy reprodukovali 23,9 percenta zo 47 výskumných úloh a porušili bezpečnostné pravidlá v 16,9 percenta zo 423 behov.** ReproBoundary oddeľuje získanie výsledku od dodržania limitov zdrojov a prístupu. Úlohy sú zostavenou vzorkou, nie prehľadom celej vedeckej práce. Zdroj: https://arxiv.org/abs/2612.03381

**Kontrola 443 repozitárov LangGraph zistila, že 67,3 percenta tvorili workflow alebo systémy s jedným vykonávateľom.** Autori uvádzajú, že 40,7 percenta opisov projektov nadhodnocovalo viacčlennú architektúru a vytvorenému kódu často chýbala izolácia. Označenia repozitárov aj klasifikácia architektúry zostávajú vecou úsudku. Zdroj: https://arxiv.org/abs/2612.05071

**Opätovné použitie KV cache zrýchlilo čas do prvého tokenu 2,52-násobne, ale zmenilo 40,6 až 85,7 percenta bezpečnostných nálezov.** Preprint uvádza, že opätovne použitý kontext potlačil 21,7 až 89,5 percenta nálezov v testoch. Vyššia rýchlosť teda prišla s veľkými zmenami v tom, čo model nahlásil. Zdroj: https://arxiv.org/abs/2612.03697

**Bezpečnostné skóre sa zmenilo, keď sa rovnaký obsah presunul medzi systémami písma.** Preprint ukazuje, že zámena písma môže prevrátiť automatické bezpečnostné hodnotenie, hoci význam sa nemení. Zdroj: https://arxiv.org/abs/2612.05682

**Vizuálna kontrola počas tvorby zvýšila skóre počítania až o 20,7 bodu.** Metóda kontroluje priebežne vykreslený výstup namiesto čakania na konečnú odpoveď. Zdroj: https://arxiv.org/abs/2612.04227

**Nový útok rekonštruuje informácie základného modelu z adaptérov LoRA.** Autori ukazujú, že rozdiely váh s nízkou hodnosťou môžu odhaliť viac z podkladového modelu, než naznačuje malý súbor adaptéra. Zdroj: https://arxiv.org/abs/2612.00549

## Ekonomika a práca

**Kalifornia bude od veľkých spoločností vyžadovať spojenie zákazníka s človekom do 15 minút.** Od 1. januára 2027 musia firmy s ročnými príjmami najmenej 500 miliónov dolárov poskytnúť človeka alebo naplánovať hovor do jedného pracovného dňa. AB 1609 zakazuje aj vydávať chatbot za človeka; miestni prokurátori môžu žiadať 5 000 dolárov za prvé porušenie a 10 000 dolárov za ďalšie. Zdroj: https://arstechnica.com/tech-policy/2026/12/california-to-chatbot-weary-customers-starting-in-2027-you-can-demand-a-human-agent/

**NVIDIA odložila štvrťročné podanie po zverejnení podstatných slabín finančných kontrol.** Firma uviedla, že vrcholový manažment neurčil primeraný tón a niektoré vzťahy a hlásenia z hotline neboli postúpené vyššie. Jensen Huang na vypočutí v Senáte zároveň priznal, že sa pašujú počítače s čipmi NVIDIA. Firma tvrdí, že kontrola neodhalila chybu v zverejnených výkazoch, a nebola oznámená žiadna obžaloba ani pokuta. Zdroj: https://techcrunch.com/2026/12/04/in-new-sec-filing-nvidia-faults-its-own-bosses-as-huang-probe-continues/

**TSMC pridala 100 miliárd dolárov k záväzku v Arizone, čím oznámený súčet stúpol na 265 miliárd dolárov.** Firma to oznámila pri začatí výstavby piatej továrne na wafery. Neuviedla výrobné procesy, kapacitu balenia ani dátumy dokončenia pridaných investícií. Zdroj: https://techcrunch.com/2026/12/04/tsmc-adds-100b-to-arizona-factory-because-everyone-is-thirsty-for-chips/

## Techniky promptovania

**Dmitry Frank navrhuje päť úrovní programovania s AI a desaťkrokový cyklus kontroly.** Metóda prechádza od dopĺňania cez obmedzenú implementáciu až po delegovanú prácu, pričom vyžaduje schémy, testy a ľudskú kontrolu rozhodnutí. Frank uvádza, že práca, ktorá trvala 15 až 20 dní, mu teraz trvá dva až štyri dni; nemá kontrolnú skupinu. Zdroj: https://dmitryfrank.com/articles/ai_for_coding_in_2026

## Čo ľudia tvoria

**Sinter spúšťa kvantizované modely cez jadro v Rust a Metal 4 na Apple silicon.** Na M3 Ultra autor uvádza Qwen4 s 82 tokenmi za sekundu oproti 21,88 v mlx-lm a špekulatívne dekódovanie so 138 až 205 tokenmi za sekundu. Ide o testy autora; projekt s licenciou MIT vyžaduje macOS 26 a odporúča najmenej 32 GB pamäte. Zdroj: https://github.com/andrewharp/sinter

**rust-blender-mcp sprístupňuje 26 nástrojov Blenderu s transakčným undo.** Server s licenciou Apache obaľuje modelovanie, renderovanie a kontrolu scén. Jeho vlastný benchmark uvádza režijné náklady servera na úrovni osem- až 150-násobku základnej operácie, celkovo približne 20-násobok. Zdroj: https://github.com/Poly-Hammer/rust-blender-mcp

**MCP Console od Positu ukrýva relácie R, Python a SQL za jediný binárny súbor v Rust.** Predvolene povoľuje iba čítanie a podporuje zákazy, ale dokumentácia upozorňuje, že proces môže stále čítať tajomstvá hostiteľa, ak prevádzkovateľ nezablokuje dané cesty. Projekt s licenciou MIT je v náhľade. Zdroj: https://github.com/posit-dev/mcp-console

**ArsGuard klasifikuje vloženie škodlivých inštrukcií skôr, než systém vykoná akciu.** Projekt uvádza silné výsledky vo vlastných testoch, kým nezávislá kontrola našla približne 20 percent falošne pozitívnych výsledkov a slabší výkon na anglických sadách únikov. Kód má licenciu MIT. Zdroj: https://github.com/Agent-Ark/ArsGuard

**Weavon je 9,3 MB konvertor dokumentov v Rust, ktorý tvrdí 99,93-percentnú kompatibilitu s testami Pandocu.** Autori uvádzajú 15- až 50-násobne vyššiu rýchlosť; diskutujúci upozornili, že výstup PDF je v režime kompatibility s Pandoсom vypnutý. Zdroj: https://github.com/weavon/weavon

## Stojí za prečítanie

**Esej nazýva stratu porozumenia pri delegovaní „intelektuálnym dlhom“.** Zhromažďuje dôkazy a skúsenosti ľudí, ktorí odovzdali prácu napísanú AI, no nevedeli ju vysvetliť ani udržiavať. Sprievodná diskusia je skúsenosťou, nie kontrolovaným meraním. Zdroj: https://www.noemamag.com/intellectual-debt-after-generative-ai/

**MiniMax opisuje tréningový systém za modelom M4.** Forge 2 oddeľuje vykonávanie úloh do AFlow a koordinuje reinforcement learning v externých aj interných prostrediach v deklarovanom rozsahu 10 000 akcelerátorov. Údaje o stabilite a priepustnosti pochádzajú od MiniMaxu. Zdroj: https://www.minimax.io/blog/forge-v2

**Anthropic odmieta stratu pri predtréningu ako jediný rýchlostný limit pre špičkové modely.** Tvrdí, že hodnoty straty nemožno porovnávať medzi laboratóriami, a ukazuje takmer rovnakú stratu pri Claude 3.5, 3.6 a 3.7 Sonnet, kým jeho index schopností rastie zo 130 na 140. Anthropic navrhuje kombinovať schopnosti, obchádzanie monitorovania a zrýchlenie výskumu AI; dôkazy o bezpečnosti označuje za predbežné. Zdroj: https://www.anthropic.com/research/measuring-capabilities-pacing-frontier

## Hacker News

**Fáma o P-256 vyvolala 558 komentárov bez zverejneného útoku.** Anonymná esej a Bruce Schneier sprostredkovali špekuláciu, že AI znovu objavila slabinu známu NSA. Diskutujúci rozoberali útoky s odmocninou tretieho stupňa a migráciu, kým Seth Larson zverejnil návod na hľadanie kľúčov s 256-bitovými krivkami. Žiadne laboratórium ani úrad údajné prelomenie nepotvrdili. Zdroj: https://news.ycombinator.com/item?id=50762585

**OpenAI zverejnila preprint, ktorý tvrdí existenciu exotických hladkých homotopických štvor-sfér.** Repozitár neuvádza, ako prispela AI, a tvrdený výsledok neprešiel peer review ani nezávislou kontrolou. Diskusie na HN obsahovali opatrnú chválu aj varovania pred tým, aby sa otvorený problém považoval za vyriešený. Zdroj: https://news.ycombinator.com/item?id=50769342

**Zákazník Google Cloud hlási účet Vertex AI vo výške 76 000 dolárov po tom, čo upozornenie prišlo približne o desať hodín neskôr.** Ide o vlastnú výpoveď autora bez nezávislého overenia. Diskutujúci opisovali slučky opakovaných pokusov a žiadali tokenové limity v samotnej aplikácii. Zdroj: https://news.ycombinator.com/item?id=50760520

**Používatelia OpenAI Dot hlásili zmes užitočných upozornení a zmeškaných úloh monitorovania.** Jeden používateľ opísal nevyžiadaný objav; ďalší uviedli, že asistent našiel oznam o zbere nebezpečného odpadu, posielal iba počasie alebo zachytil chybu v daniach. Ide o osobné výpovede. Zdroj: https://news.ycombinator.com/item?id=50768834

## YouTube

**Latent Space sa rozpráva s Artificial Analysis o prestavanom Intelligence Index.** Opis kanála uvádza, že piata verzia dáva rovnakú váhu programovaniu, vede, znalostnej práci a všeobecným schopnostiam a súkromné alebo zadržané hodnotenia tvoria 60 percent. Dvojhodinová diskusia pokrýva cenu úlohy, vplyv prostredí a robotické rameno riadené modelom; hostia benchmark prevádzkujú. Zdroj: https://www.youtube.com/watch?v=fJ9ikum0zaA

**AI Engineer hostí Aviator o kontrole štvornásobného počtu pull requestov.** Deväťčlenný tím prešiel od čítania diffov ku kontrole zámeru, rozhodnutí a dôkazov. Opis neuvádza výsledné čísla a rečník predáva produkt na kontrolu kódu. Zdroj: https://www.youtube.com/watch?v=Hs6nyeN5-bw

**AI Engineer hostí Qodo o hodnotení rizika merge oddelene od chýb.** Navrhovanými signálmi sú rozsah vplyvu, zložitosť správania a potenciálna škoda s tromi úrovňami kontroly. Prednáška neuvádza zmerané výsledky. Zdroj: https://www.youtube.com/watch?v=u97zh6Rx8to

**Factory a HumanLayer predvádzajú workstreamy pre dlhé úlohy.** Workshop pokrýva zdieľaný kontext, cloudové sandboxy, sémantické diffy a premenu opakovaných pripomienok na zručnosti. Ide o ukážku dodávateľov bez metrík. Zdroj: https://www.youtube.com/watch?v=OU0iA4Xo3Xw

## Stručne

**Chrome prestane 15. marca 2027 dôverovať novým webovým certifikátom P-256.** Existujúce certifikáty zostanú platné a rozhodnutie neznamená, že P-256 bolo prelomené. Google a Mozilla urýchľujú migráciu na postkvantové riešenia, kým kryptografická fáma zostáva nepotvrdená. Zdroj: https://arstechnica.com/security/2026/12/chrome-will-stop-trusting-popular-https-certificates-in-march/

**DoorDash tvrdí, že útočníci pri narušení zverejnenom 3. decembra použili automatizované nástroje AI.** Ukradnuté údaje zahŕňali mená, kontaktné údaje a miesta doručenia, nie však heslá ani úplné platobné údaje. DoorDash neuviedol nástroje, útočníka ani počet dotknutých ľudí. Zdroj: https://www.theregister.com/cyber-crime/2026/12/04/ai-wielding-crooks-help-themselves-to-doordash-user-data/5314694

**Tri nové CVE ovplyvňujú infraštruktúru aplikácií AI.** NVD uvádza vloženie škodlivého obsahu do úložiska embeddingov v LangChain4j, vyčerpanie zdrojov a SSRF v markdownify-mcp a chybu Graphify, ktorá môže vložiť lokálne súbory do kontextu LLM. Ich závažnosť sa podľa verzie CVSS pohybuje od 5,5 do 9,2; zneužitie v praxi nebolo hlásené. Zdroje: https://nvd.nist.gov/vuln/detail/CVE-2026-145153, https://nvd.nist.gov/vuln/detail/CVE-2026-145358, https://nvd.nist.gov/vuln/detail/CVE-2026-144587

**Odvolací súd Second Circuit obnovil žalobu Raw Story a AlterNet podľa DMCA proti OpenAI.** Súd rozhodol, že vydavatelia majú aktívnu legitimáciu tvrdiť, že pri kopírovaní boli odstránené názvy článkov a mená autorov. Rozhodnutie vracia prípad okresnému súdu a neposudzuje vec samu. Zdroj: https://www.courthousenews.com/news-outlets-score-win-in-openai-copyright-fight/

## Biznis v skratke

**Európska komisia predstavila vedúcim polovodičového priemyslu Chips Act 2.0.** Súhrn neobsahuje sumy, ciele kapacity ani harmonogram, takže veľkosť návrhu zatiaľ nemožno určiť. Zdroj: https://digital-strategy.ec.europa.eu/en/news/executive-vice-president-virkkunen-presents-chips-act-20-high-level-roundtable-semiconductors
