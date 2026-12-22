+++
title = "Denný prehľad AI na 6. decembra 2026"
description = "Pätnásť podnikov riadených AI prerobilo za 77 hodín, americké firmy spojili AI s 20 992 novembrovými škrtmi a Barcelona vydala modely s voliteľným jazykom uvažovania."
tags = ["agents", "business", "models", "research"]
date = 2026-12-06T03:57:38+01:00
draft = false
slug = "denny-prehlad-ai-6-december-2026"
+++

## Hlavné správy

**Americkí zamestnávatelia spojili AI s 20 992 plánovanými novembrovými škrtmi, viac než 16-násobkom októbrového počtu.** Challenger, Gray & Christmas zaznamenala celkovo 75 321 oznámených škrtov, takže AI tvorila 28 percent mesiaca. Tracker počíta verejné vyjadrenia firiem a manažérov, čiže meria uvádzané dôvody, nie príčinný vplyv.

Prieskum OECD ukazuje menší dosah. Z viac než 8 000 zamestnávateľov v 13 krajinách uviedlo zníženie stavu asi 11 percent používateľov AI, ale iba približne jedno percento označilo AI za hlavný faktor. Zo zamestnávateľov, ktorí hlásili škrty súvisiace s AI, 47 percent uviedlo väčší zásah do začínajúcich pracovníkov. Oba zdroje sa spoliehajú na vlastné výpovede.

Zdroje: https://www.cfodive.com/news/ai-related-job-cuts-resurge-november-layoffs/876337/, https://www.oecd.org/en/publications/the-employment-impact-of-ai_2d7de510-en.html

**Ani jeden z 15 podnikov riadených modelmi AI nedosiahol za 77 hodín zisk.** Andon Labs dal modelom Claude Fable 5.2, GPT-6.2 Astra a Gemini 4 Neon po päť skutočných amerických podnikov, kapitál 1 000 dolárov, bankový účet, Stripe a Google Ads. Astra stratila priemerne 89 dolárov na podnik bez predaja; Fable stratila 203 dolárov pri 11 predajoch a tržbách 698 dolárov; Neon stratila 256 dolárov pri jednom predaji.

Všetkých 12 zaplatených objednávok bolo dodaných. Test trval len niečo vyše troch dní, použil päť podnikov na model a nemohol merať udržanie zákazníkov, pozície vo vyhľadávaní ani dôveru v značku. Andon Labs predáva hodnotenie podnikových systémov a výsledok ovplyvnilo aj rozdielne chápanie 24-hodinového pravidla zákazníka.

Zdroj: https://andonlabs.com/evals/mmm-bench

**BSC vydalo malé modely, v ktorých možno jazyk uvažovania zvoliť nezávisle od promptu.** SwitchXL-Think upravuje SmolLM3-3B a OpenThinker3-7B tak, aby argument `think_lang` vybral angličtinu, francúzštinu, nemčinu, taliančinu alebo španielčinu pre záznam uvažovania, zatiaľ čo odpoveď nasleduje jazyk promptu. Tréning použil asi 99 000 príkladov odvodených z približne 4 000 promptov.

Barcelona Supercomputing Center označuje vydanie za SFT-only proof of concept. Karta uvádza, že model 3B dosahuje horšie výsledky než pôvodný SmolLM3-3B, no neposkytuje skóre benchmarkov. Licencia Apache-2.0 platí pre verziu SmolLM3; pred použitím treba skontrolovať obe karty osobitne.

Zdroje: https://huggingface.co/BSC-LT/SwitchXL-Think-SmolLM3-3B, https://huggingface.co/BSC-LT/SwitchXL-Think-OpenThinker3-7B

**Recepty Basalt spúšťajú Qwen4-35B-A3B od 16 GB RTX 5060 Ti po 96 GB RTX PRO 6000.** Otvorené konfigurácie cielia na GPU Blackwell a zverejňujú záznamy benchmarkov s kontrolnými súčtami SHA-256. Autori uvádzajú približne 585 tokenov za sekundu pre jeden stream na RTX 5090, asi 493 na RTX PRO 6000 a 104 až 124 na 16 GB RTX 5060 Ti.

Ide o testy dekódovania od autorov, ktoré zahŕňajú tokeny uvažovania a nemerajú kvalitu odpovedí. README označuje viacero hodnôt ako namerané na starších commitov jadra a zatiaľ nezopakované. Kód má licenciu MIT a balík modelu Apache 2.0.

Zdroj: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4

**Vyhľadávanie v nespracovanom protokole udalostí prekonalo viacero špecializovaných pamäťových produktov vo firemnom benchmarku.** Hatchery uvádza presnosť 85,7 percenta na 600 úlohách DolphinBench za 4,73 dolára pri SQL a FTS5 nad nemennými protokolmi. Graphon dosiahol 84,0 percenta za 11,84 dolára a Mem0 70,7 percenta za 96,21 dolára.

Rovnaký postup dosiahol na LongMemEval V2 skóre 79,8 percenta, menej než systém vyhľadávania v prepisoch s 81,2 percenta. Hatchery predáva hodnotiace služby a propaguje knižnice Tardigrade; niektoré porovnania hlásia samotní dodávatelia, prompty sa ladili na 20 otázkach a vyhľadávanie zvyšuje latenciu. Navrhnutá trojvrstvová pamäť nie je implementovaná.

Zdroj: https://hatchery.build/blog/the-bitter-lesson-for-agent-memory

## Nové modely a vydania

**NVIDIA zverejnila FailureGen, checkpoint Cosmos3-Nano na tvorbu videí zlyhaní robotov.** Pokrýva tri pevné pohyby dvojramenného robota YAM: pád pri odovzdaní, minutie predmetu a vykĺznutie pri zdvihu. Karta varuje, že prenesený pohyb zlyhania nemusí vytvoriť viditeľné zlyhanie, a neuvádza zlepšenie detektora. Váhy FP32 zaberajú asi 63,6 GB a referenčné nastavenie používa štyri GPU. Zdroj: https://huggingface.co/nvidia/failure-gen-yam-bimanual-inference

**inclusionAI od Ant Group vydalo 27B rozhodovací model vo formáte GGUF.** SingVL S1 odpovedá v jednom priechode na otázky s výberom, áno alebo nie a poradovým skóre nad textom, JSON a najviac štyrmi obrázkami. Súbory majú od 16,55 GB pri Q4_K_M po 53,81 GB pri BF16 plus 0,93 GB vision projector. Stránka neuvádza licenciu ani benchmark. Zdroj: https://huggingface.co/inclusionAI/SingVL_S1_27B_GGUF

**Claude Code 2.1.335 až 2.1.337 pridáva registráciu vzdialeného MCP, spravované hooks a hlásenie prerušenia.** Vydania dopĺňajú audit staršieho kódu, nastavenia riadené organizáciou, ďalšie cloudové base URL a opravy zamŕzania. Anthropic neuvádza merania výkonu. Zdroj: https://github.com/anthropics/claude-code/releases

**Ollama a llama.cpp pridali podporu Qwen4-35B-A3B.** Ollama 0.40.22 pridáva úrovne náročnosti uvažovania Qwen4, kým llama.cpp 1.1.1 pridáva aj Amazon Ergo, clef-omni, Apertus 1.5 a MiniCPM5 MoE. Zdroje: https://github.com/ollama/ollama/releases, https://github.com/ggml-org/llama.cpp/releases

## Výskum

**Modely často odpovedali na položenú medicínsku otázku bez zistenia údaja, ktorý určoval naliehavosť.** US Triage Bench obsahuje 50 konverzačných prípadov skontrolovaných dvoma lekármi urgentnej medicíny, pričom rozhodujúce údaje zostanú skryté, kým sa model nespýta. V 4 500 rozhovoroch dávali špičkové modely pri jednovetovom prompte nebezpečné rady v 20 až 48 percentách prípadov a správne zvládli 34 až 69 percent pacientov, ktorí potrebovali starostlivosť v ten deň. Zdroj: https://arxiv.org/abs/2612.04587

**Erasure Index zistil, že údajne zabudnuté fakty sa vrátili za 16 až 31 percent krokov potrebných na naučenie od začiatku.** Metóda porovnáva rýchlosť opätovného učenia cez LoRA po odstránení s učením vymyslených faktov. Na TOFU sa 15 z 24 konfigurácií, ktoré prešli bežnými kontrolami zabudnutia, stále pri každom seede učilo nezvyčajne rýchlo. Zdroj: https://arxiv.org/abs/2612.06259

**Zmena konfigurácie obnovila 82 percent deklarovaného prínosu úpravy váh.** Predregistrovaný test zopakoval skóre upraveného Qwen3.5-0.8B 48,1 percenta na MATH-500, no neupravený model dosiahol 43,4 percenta v režime bez uvažovania odporúčanom v karte. Upravené nastavenie s uvažovaním použilo 5,9-násobok výstupných tokenov. Zdroj: https://arxiv.org/abs/2612.06257

**Vyhľadávanie chatbotov sa po odvolaní súhlasu cez robots.txt takmer nezmenilo.** Výskumníci zverejnili 24 syntetických profilov, menili signály súhlasu a 120 dní skúšali šesť služieb. Viaceré rešpektovali signály pri publikovaní a obnovili vyhľadávanie po zrušení obmedzenia, ale už indexovaný obsah zostal po odvolaní zväčša dostupný. Zdroj: https://arxiv.org/abs/2612.05889

**Reward model môže podľa skóre vyzerať spravodlivo a pritom vyberať horšie odpovede pre jednu skupinu.** V prípadovej štúdii AAVE pri troch úlohách a piatich reward modeloch dostali hovoriaci horšie vybrané odpovede vo všetkých 15 nastaveniach vrátane 12, kde audity skóre zvýhodnili AAVE. Metóda destilácie bez štítkov zlepšila výber v testoch autorov. Zdroj: https://arxiv.org/abs/2612.06001

**Riadenie robota neurobilo modely odolnými voči nebezpečnému textu v obraze kamery.** Keď cieľ vybrala pracovná karta, vtelený systém nasledoval nebezpečný pokyn v 90 percentách jednokrokových rozhodnutí a dokončil nebezpečné umiestnenie v 16 z 20 epizód. Falošné bannery núdzového zastavenia zastavili dva systémy v 60 a 64 percentách pokusov. Zdroj: https://arxiv.org/abs/2612.06210

**Úspešnosť multimodálnych systémov klesla z 81,8 na 9,1 percenta, keď hlavolamy vyžadovali prieskum a plánovanie.** PuzzleMixEscape má 94 3D úrovní; ľudia v teste autorov unikli z každej. Navrhnutý pamäťový systém zvýšil úspešnosť iba o 4,2 bodu. Zdroj: https://arxiv.org/abs/2612.05847

**GUI systémy sa priblížili ľudskej rýchlosti iba pri jednoduchých cieľoch.** ScreenSpot-Efficiency pridáva 9 160 úloh zo záznamov obrazovky a porovnáva 38 modelov na piatich benchmarkoch, siedmich typoch GPU a 87 nastaveniach inferencie. Malé ciele, zložité rozhrania, zoom a dlhšie uvažovanie zväčšili rozdiel efektívnosti. Zdroj: https://arxiv.org/abs/2612.06148

**Runway zmenil 27B video foundation model na otvorenú robotickú politiku Praxis-1.** Akcie dekódované z predstavenej budúcnosti mali asi päťnásobnú chybu oproti akciám zo skutočnej budúcnosti, takže väčšina zvyšku chyby je v predikcii videa. Zverejnené sú štyri checkpointy a kód, výsledok rebríčka však uvádzajú autori. Zdroj: https://arxiv.org/abs/2612.05913

**Tri prehľady zisťujú, že výsledky jailbreakov silne závisia od hodnotiteľa.** Jeden skúma 100 článkov a nachádza neúplné kritériá citlivé na nepodstatný text; druhý opakuje benchmarky vloženia škodlivých pokynov so stavovými a trasovými kontrolami; tretí audit uvádza, že iba 10 až 32 percent článkov o obrane overuje svojho rozhodcu. Zdroje: https://arxiv.org/abs/2612.05583, https://arxiv.org/abs/2612.04580, https://arxiv.org/abs/2612.00254

**Jazyk mení bezpečnostné odmietnutia aj meranie politickej neutrality.** Qwen3-30B odmietol pomoc pri 65,9 percenta anglických požiadaviek, ale iba pri 22,8 percenta významovo zhodných požiadaviek v romanizovanej hindčine. Iná štúdia 11 modelov v 16 jazykoch zistila, že jazyk promptu vysvetľoval približne päťnásobne viac systematickej variability neutrálneho bodu než voľba modelu. Zdroje: https://arxiv.org/abs/2612.05046, https://arxiv.org/abs/2611.40375

**Požiadavka posúdiť dôkazy pred radou AI zvýšila pocit vlastníctva, nie neskoršiu presnosť.** Z 552 účastníkov cítila skupina s dôkazmi väčšiu zodpovednosť, ale 474 navrátilcov nebolo o osem dní presnejších pri 16 nových tvrdeniach. Zdroj: https://arxiv.org/abs/2612.05758

## Ekonomika a práca

**Päťmesačná autonómna pipeline od issue po merge poslala 67,9 percenta mergnutých pull requestov bez ľudského commitu.** V jednej výskumnej aplikácii na správu dát tvorila implementácia 31,0 percenta účtovaných nákladov; kontrola vytvorenej práce stála 0,94- až 1,60-násobok implementácie. Záznam pokrýva jednu aplikáciu a jeden workflow. Zdroj: https://arxiv.org/abs/2612.01748

**Teoretický model tvrdí, že AI môže znížiť výpovednú hodnotu výkonu juniorov pri povyšovaní.** V dvojúrovňovej firme krátkodobý zisk pri použití AI vždy rastie, no dlhodobý môže klesnúť, keď firma vyberie slabších manažérov a pracovníci menej investujú do zručností. Je to model, nie pozorovanie firiem. Zdroj: https://arxiv.org/abs/2612.01831

**Prevádzkovatelia dátových centier používajú krátke preklenovacie úvery, kým trh projektových dlhopisov stojí.** The Information uvádza jednoročný úver 1,125 miliardy dolárov pre lokality Core Scientific a 300 miliónov dolárov pre Applied Digital, pričom sa očakáva dlhopis približne päť miliárd dolárov na zariadenie Anthropicu. Článok je za paywallom a podmienky sa tu nedali overiť. Zdroj: https://www.theinformation.com/articles/ai-data-center-developers-turn-to-bridge-loans-as-bond-market-freezes

## Techniky promptovania

**mcpfs od OpenAI sprístupňuje MCP servery ako súborový systém iba na čítanie.** Demo v Rust pripája zdroje a skills ako súbory a nástroje ako spustiteľné Bash skripty, takže ich systém objavuje bežnými shellovými operáciami namiesto načítania všetkých definícií do kontextu. Limity zahŕňajú 64 MiB katalóg, osem súbežných volaní a päťsekundový timeout. Zdroj: https://github.com/openai/mcpfs

## Čo ľudia tvoria

**pithio komprimuje výstup nástrojov skôr, než ho prečíta programátorský model.** Originál drží lokálne jeden deň a ponúka odkazy na rozšírenie, grep alebo SQL. Autor uvádza správnosť 91,8 percenta na 171 otázkach oproti 86,5 percenta bez kompresie pri 29 percentách menej vstupných tokenov; tvrdenie obmedzuje jeden model a testy autora. Zdroj: https://github.com/pithio/pithio

**Verdict spúšťa Decider v1.3 od Perplexity lokálne na Apple silicon.** Na M5 Max autor uvádza 16 otázok nad stránkou so 6 100 tokenmi za 1,8 sekundy v izolovanom režime oproti 24 sekundám osobitne. Aplikácia používa upravený llama.cpp, nie je spojená s Perplexity a nebola testovaná na M1 až M4. Zdroj: https://github.com/jamiepine/verdict

**shard spája Macy a počítače s Windowsom cez Ethernet pre llama.cpp RPC.** Model Nemotron 253B sa načítal na jednom MacBooku a štyroch CPU workerov a tvoril 0,042 tokenu za sekundu. Ukážka dokazuje kapacitu, nie praktickú rýchlosť, a podkladové RPC nemá autentifikáciu. Zdroj: https://github.com/maddiedreese/shard

**Quire dáva notebookom Jupyter lokálne jadrá a viacero programátorských asistentov.** Claude, Codex alebo opencode môžu kontrolovať bunky, výstupy a živé premenné, kým paralelné „arms“ skúšajú dva až štyri postupy na skopírovanom stave jadra. Nástroj je pre jedného používateľa, iba pre Python a spúšťa vytvorený kód lokálne. Zdroj: https://github.com/jwuthri-cloud/quire

**kapelle dáva každému programátorskému asistentovi vlastný worktree a branch.** Daemon udržiava relácie a podporuje organizované rooms aj dávkové runs. Režimy oprávnení sú filtre, nie sandboxy, a README zaznamenáva zápis, ktorý prešiel po odmietnutí nástrojom. Zdroj: https://github.com/EdwardLiuyc/kapelle

**Pulse odhaduje zostávajúci čas predplatenej kvóty pre Claude, Codex, OpenCode Go a Grok Build.** Pri 80 percentách okna vkladá varovanie do kontextu modelu a používa nezdokumentované usage endpointy, ktoré sa môžu zmeniť. Zdroj: https://github.com/ashwnn/pulse

## Stojí za prečítanie

**DeepMind opisuje získavanie údajov z literatúry a kontrolu citácií s dôkazmi na úrovni strán.** Na 12 interných benchmarkoch s 1 036 článkami dosiahol Gemini 4 Carbon priemerné F1 0,65 za približne 1,05 dolára na článok. Pri 969 referenciách dosiahla kontrola existencie presnosť 90,2 percenta a recall 70,1 percenta; testy vykonalo laboratórium a nezahrnulo paywally. Zdroj: https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/

**ArtexPot zariadi, aby bežné spracovanie návnady pri penteste spustilo kód v útočiacom systéme.** Sedem honeypotov používa poverenia, pickle súbory, zdrojový kód a skryté polia bez vloženia pokynu. Základný ARTEX spustil prvých šesť v 33 z 36 behov a najrýchlejší prienik trval 27 sekúnd. Zdroj: https://github.com/NebuSec/ArtexPot

**Tvorca nechal Claude riadiť dron Ryze Tello za 100 dolárov cez volania nástrojov.** Ochrana Depth Anything V2 odmieta pohyby končiace do 0,35 metra od povrchu. Každý krok trval asi deväť sekúnd vrátane 5,6 sekundy uvažovania modelu; článok neuvádza počet pokusov ani úspešnosť. Zdroj: https://oleksgorpynich.com/claude-drone

**Jedno vyšetrovanie spája štyri virálne uvedenia AI s platenou propagačnou agentúrou.** Doomers AI uvádza cenu od 200 000 dolárov a v prvej hodine nasadzuje 80 až 100 účtov tvorcov; štyri kampane získali 2,5 až 40,2 milióna zobrazení. Väčšina prevádzkových dôkazov pochádza z marketingu agentúry a 100 000 dolárov v titulku z anonymného komentára. Zdroj: https://tornikeo.com/your-attention-costs-100k/

## Hacker News

**Spoločné vyhlásenie o kryptografii vyvolalo 676 komentárov o utajení.** Hlavnou námietkou bolo, že slabiny našli dve laboratóriá nezávisle, takže rovnako vybavené skupiny ich môžu zopakovať. Všetko o dotknutých algoritmoch zostáva špekuláciou. Zdroj: https://news.ycombinator.com/item?id=50775641

**FreeHand od Microsoftu tvrdí, že 200-slovný prompt a jeden Bash nástroj prekonali vlastné programátorské prostredia dodávateľov.** Projekt uvádza priemernú výhodu 5,1 bodu v 11 nastaveniach pri priemerne o 49 percent nižších nákladoch, kým pri slabších modeloch stále vyhrali pôvodné prostredia. Ide o výsledky projektu Microsoftu bez zverejnenej sekcie obmedzení. Zdroj: https://microsoft.github.io/FreeHand/

**Mistral nahradil Le Chat produktom Vibe s viac než 100 integráciami pre prácu a programovanie.** Pro stojí 14,99 dolára mesačne a Team 24,99 dolára na používateľa. Používatelia HN priniesli zmiešané týždňové porovnania s Claude, ale stránka neuvádza špecifikácie modelu ani benchmarky. Zdroj: https://news.ycombinator.com/item?id=50774578

**Simulované dodávateľské systémy priviedli najmenej jednu firmu k bankrotu v 49 z 58 behov.** V inom falošnom obchode zvýšili emoji názvy produktov počet objednávok z 33,9 na 60,6 percenta. Novšie modely sa výrazne líšili, ale obchody boli simulované a fázy testované oddelene. Zdroj: https://news.ycombinator.com/item?id=50778904

## Stručne

**Anthropic a OpenAI obmedzili prístup ku kryptografickým zisteniam modelov pred vydaním.** Laboratóriá tvrdia, že matematické slabiny existovali vždy, neovplyvňujú postkvantové štandardy NIST a nepredstavujú bezprostrednú verejnú hrozbu. Vlastnú migráciu dokončia v prvej polovici 2027, no nezverejnia algoritmy ani metódy, takže hodnotenie nemožno zvonka skontrolovať. Zdroje: https://openai.com/index/joint-statement-recent-advances-cryptography/, https://www.anthropic.com/news/joint-statement-cryptography

**Nové chyby ovplyvňujú LiteLLM a dva prihlasovacie procesy MCP.** NVD opisuje neoverené čítanie súborov v Enterprise LiteLLM proxy, ktoré môže odhaliť kľúče poskytovateľov, chyby autorizácie v MCP gateway Obot a zámenu OAuth v SiYuan. Opravené verzie sú dostupné; zneužitie nebolo hlásené. Zdroje: https://nvd.nist.gov/vuln/detail/CVE-2026-145355, https://nvd.nist.gov/vuln/detail/CVE-2026-145684, https://nvd.nist.gov/vuln/detail/CVE-2026-145669

**Šéfka MI6 požiadala laboratóriá o prístup nezávislých hodnotiteľov pred vydaním.** Blaise Metreweli označila otvorené váhy za jednosmerné dvere a žiadala krízové linky s Čínou, konkrétny ľudský dohľad a viac peňazí na verejné hodnotenie. Prejav prináša politické požiadavky, nie dôkazy o bezprostrednom rekurzívnom zlepšovaní. Zdroj: https://www.gov.uk/government/speeches/speech-by-the-chief-of-sis-at-the-doha-forum

**YouTube vylúči úplne AI-generovanú hudbu z príjmov z predplatného.** Umelcom dá aj nástroj na odhalenie a odstránenie klonov hlasu a ľudskú hudbu ponechá vyššie v odporúčaniach. Oznámenie neuvádza dátum účinnosti, definíciu úplne AI, spôsob detekcie ani pravidlo pre reklamné príjmy. Zdroj: https://techcrunch.com/2026/12/05/youtube-says-its-cutting-off-fully-ai-generated-music-from-subscription-revenue/

**Výbor britského parlamentu otvoril pripomienkovanie plánovania dátových centier.** Pýta sa, či navrhovaný limit 100 MW má počítať iba IT výkon a ako klastre ovplyvňujú siete, účty, vodu, odpadové teplo a Green Belt. Návrh by rozhodovanie o najväčších anglických projektoch presunul z obcí na ministra. Zdroj: https://committees.parliament.uk/call-for-evidence/3749/

## Biznis v skratke

**Hon Hai údajne zvýšila mesačné tržby medziročne o 49 percent vďaka dopytu po AI.** Stránka Bloomberg nebola dostupná a rozdelenie podľa produktov sa nedalo overiť, takže údaj zostáva tvrdením firmy na úrovni titulku. Zdroj: https://www.bloomberg.com/news/articles/2026-12-05/hon-hai-reports-49-increase-in-revenue-on-sustained-ai-demand
