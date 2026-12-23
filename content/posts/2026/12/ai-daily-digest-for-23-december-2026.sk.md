+++
title = "Denný prehľad AI – 23. decembra 2026"
description = "V ôsmich krajinách vzrástlo používanie AI v práci, Taliansko skúma predplatné Gemini a NVIDIA vydala model s nastaviteľným počtom výpočtových priechodov."
tags = ["business", "models", "research", "agents"]
date = 2026-12-23T04:01:43+01:00
draft = false
slug = "denny-prehlad-ai-23-decembra-2026"
+++

## Hlavné správy

**V ôsmich krajinách vzrástol podiel ľudí používajúcich AI v práci zo 44 % na 53 %.**

Indeed Hiring Lab zarátal ľudí, ktorí AI v práci využívajú aspoň dva- či trikrát mesačne. Podiel vzrástol vo všetkých ôsmich krajinách. Rozdiel medzi vysokoškolákmi a ľuďmi s najviac stredoškolským vzdelaním sa však zväčšil z 28 na 31 percentuálnych bodov. Medzi znalostnými a manuálnymi pracovníkmi vzrástol z 32 na 36 bodov.

Približne šiesti z desiatich dostali od zamestnávateľa nejaké školenie. Podiel ľudí, ktorí sa obávajú, že AI prevezme ich prácu, vzrástol z 27 % na 30 %. Každý rok odpovedali iní ľudia, takže prieskum nezachytáva, ako sa po zavedení AI zmenili vyhliadky konkrétneho človeka.

Zdroj: https://hiringlab.indeed.com/2026/12/22/ai-use-is-spreading-so-are-expectations-and-concerns/

**Taliansky úrad preveruje, ako Google zmenil limity predplatného Gemini.**

Protimonopolný úrad skúma, aké informácie dostali zákazníci o rozsahu predplatenej služby. Po opísanej zmene závisí čerpanie limitu od výpočtových zdrojov potrebných na požiadavku. Predplatiteľ, ktorý si počíta zadania, preto môže limit vyčerpať skôr, než čakal.

Úrad preveruje, ako Google zákazníkov upozornil a či mohli zmluvu ukončiť alebo si ponechať pôvodné podmienky. Osobitne skúma hodinové limity cloudového hrania Microsoftu. V oboch prípadoch ide o zmenu digitálnej služby počas predplatného. Konanie voči Googlu stále prebieha.

Zdroje: https://en.agcm.it/en/media/press-releases/2026/12/PS13224-PS13238, https://www.theregister.com/saas/2026/12/22/italy-probes-google-and-microsoft-over-moving-subscription-goalposts/5318161, https://www.theregister.com/a/5318161

**Model Dory2.0 od NVIDIA môže pri vybraných požiadavkách venovať viac výpočtov tým istým štyrom miliardám parametrov.**

S rovnakými váhami možno prejsť spoločným blokom 24 vrstiev jeden až štyrikrát. Pri štyroch priechodoch oproti jednému stúplo podľa NVIDIA skóre AIME25 zo 74,8 na 94,6 a SWE-bench Verified zo 47,1 na 65,5. Model pri dlhšom vnútornom výpočte vygeneroval o 44 % menej výstupných tokenov.

NVIDIA odhaduje, že pri dvoch priechodoch bola cena za vyriešenú úlohu nižšia než pri jednom v desiatich z trinástich testov. Do porovnania vstupuje aj úspešnosť. Cena jednotlivej požiadavky preto nemusí klesnúť. Podľa karty modelu používatelia vLLM ešte potrebujú samostatnú vývojovú vetvu.

Zdroje: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, https://research.nvidia.com/labs/nemotron/dory2.0/

**Aktor Lab našlo v skúmaných expertných vrstvách predbežného modelu NemoChonk 17,48 % úplne neaktívnych neurónov.**

Lasse a Niklas Lenz vytvorili weight-xray na čítanie verejných súborov váh po častiach. Nástroj číta hlavičky a vybrané rozsahy bajtov. Odlíši jednotlivú nulu od celého riadka či stĺpca, ktorý do výsledku ničím neprispieva. V predbežnom modeli Flash 422B by sa podľa autorov pred zohľadnením požiadaviek na uloženie dalo odstrániť asi 14,6 % súboru váh.

Pri menšom modeli Nano našli 1,90 % takýchto neurónov a pri dvoch ďalších modeloch nulu. Skutočná úspora závisí od spôsobu uloženia zvyšných váh. Najúspornejšie usporiadanie s rozličnou šírkou expertov musí podporovať aj softvér na spustenie modelu.

Zdroj: https://github.com/aktor-lab/weight-xray

**Epoch AI odhaduje pri malých otvorených modeloch pre notebook priemerný odstup jedenásť mesiacov.**

Avery Yen porovnal rekordné otvorené modely s menej než 40 miliardami parametrov s najlepšími modelmi v indexe schopností Epoch. Z trendov od januára 2024 vychádza priemerný odstup 11,2 mesiaca s 90-percentným intervalom od 9,8 do 12,2 mesiaca. Odhadovaný odstup počas obdobia rástol, pretože špičkové modely sa zlepšovali rýchlejšie.

Záleží aj na úlohe. Pri programovaní s agentmi a uvažovaní v prírodných a technických vedách dosiahol odstup približne päť až sedem mesiacov. Pri vybavovaní faktov bez internetu to bolo okolo 28 mesiacov. Odhad vplyvu kvantovania sa opiera iba o tri priame porovnania.

Zdroj: https://epoch.ai/data-insights/laptop-open-models-eci-gap

## Nové modely a vydania

**Meta otvorila Muse Network na komunikáciu medzi osobnými agentmi.** Prepojení používatelia si môžu zosúladiť plány a kalendáre a prezrieť si rozhovor. Podľa spoločnosti si agent pred zdieľaním ďalších podrobností štandardne vyžiada súhlas.

Zdroj: https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/

**OpenAI pridala do ChatGPT for Financial Services finančné vyhľadávanie a zdrojové nahrávky.** Analytik môže prejsť z riadka prepisu k nahrávke alebo porovnať zmluvné podmienky zaslané e-mailom. Model Astra firma skúšala na 56 interných bankových úlohách.

Zdroj: https://openai.com/index/chatgpt-financial-services-updates

**Mistral oznámil vznik vedeckého tímu s približne tuctom výskumníkov.** Medzi partnerov patria CERN a INRIA. Firma prisľúbila otvorený matematický súbor dát a pre Mistral 5 Flash uvádza v podmienkach svojho testu 42 bodov zo 42 na olympiáde.

Zdroje: https://mistral.ai/news/mistral-discovery/, https://news.ycombinator.com/item?id=51008586

**Dve nové skupiny modelov umožňujú zvoliť spôsob rozhodovania.** Sedem modelov Synth-Ethics od Pleias prijíma jeden zo 16 etických rámcov. RefineICL-2 od Antu predpovedá hodnoty nových riadkov tabuľky podľa označených príkladov a umožňuje zapnúť dodatočnú úpravu príznakov. Licencia vylučuje Anthropic.

Zdroje: https://huggingface.co/PleIAs/Qwen3.5-9B-synth-ethics, https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2

**Pomocný model OpenEuroLLM zrýchlil jednu požiadavku pre Prelude výraznejšie než dávku 64 požiadaviek.** Karta modelu uvádza na RTX PRO 6000 pri jednej požiadavke rast z 83,6 na 209,8 tokenu za sekundu. Pri dávke 64 dosiahlo zrýchlenie už len 1,10-násobok.

Zdroj: https://huggingface.co/openeurollm/prelude-sft-v0.1-DFlash2

**Claude Code zmenil predvolené nastavenia a API umožňuje pokračovať v prerušenej odpovedi.** Verzia 2.1.354 začína pri nových modeloch so strednou úrovňou úsilia. Beta API pri vybraných prerušeniach vráti token na pokračovanie. Aplikácie musia ošetriť aj prípady, keď štruktúrovaná odpoveď nezodpovedá vyžiadanej schéme.

Zdroje: https://code.claude.com/docs/en/changelog, https://platform.claude.com/docs/en/release-notes/overview, https://news.ycombinator.com/item?id=51000342, https://platform.claude.com/docs/en/build-with-claude/structured-outputs/output-that-never-matches

**Codex CLI 0.180.0 predvolene zapína automatické posudzovanie žiadostí o schválenie v reláciách, ktoré spĺňajú podmienky.** Výslovné nastavenia a centrálne pravidlá majú naďalej prednosť. Pri spustení z príkazového riadka aj pri kontrole kódu možno zvoliť úroveň úsilia.

Zdroj: https://github.com/openai/codex/releases/tag/rust-v0.180.0

**SGLang 1.0.1 dokáže zopakovať výpočet v stredných vrstvách bez ďalšieho tréningu.** Autori uvádzajú pri nízkej úrovni úsilia zlepšenie gpt-oss-20b na AIME 2025 o 7,6 bodu. Model spotreboval približne o 40 % viac tokenov na uvažovanie.

Zdroj: https://github.com/sgl-project/sglang/releases/tag/v1.0.1

**Perplexity ponechala cenu vyhľadávania na úrovni jedného dolára za tisíc požiadaviek.** Pre rýchly variant uvádza medián odozvy 130 ms a priemer 73,3 % v dvanástich skupinách testov. Väčšinu porovnávacích testov pripravila sama.

Zdroj: https://www.perplexity.ai/hub/blog/improving-perplexity-search-api

## Výskum

**Model si môže vybaviť fakt a napriek tomu ho nepoužiť.** Podľa preprintu druhá, slabšia podporná pasáž pri desiatich modeloch niekedy znížila šancu na správnu odpoveď. V dvoch malých štúdiách si adaptéry pri priamej otázke vybavili osobný údaj v 94 % prípadov, no bez upozornenia ho použili iba v 6 %. Kyutai vydalo 206-tisíc otázok na sledovanie toho, ktoré fakty zo správ pretrvajú po ďalšom tréningu.

Zdroje: https://arxiv.org/abs/2612.36181, https://arxiv.org/abs/2612.33143, https://arxiv.org/abs/2612.34737

**Názor iného hodnotiteľa menil úsudok modelov aj pri rovnakých dôkazoch.** Štyri preprinty skúmajú označenie zdroja, zhodu modelov, výber fotografií a otázky k medicínskym snímkam. Ak sa ostatní mýlili, presvedčivé vysvetlenie zvýšilo podiel škodlivých zmien odpovede pri medicínskych úlohách o 7,0 až 37,9 bodu. Pri fotografiách pomohlo, keď si model zaznamenal pozorovania pred zobrazením cudzieho výberu.

Zdroje: https://arxiv.org/abs/2612.33793, https://arxiv.org/abs/2612.35918, https://arxiv.org/abs/2612.35340, https://arxiv.org/abs/2612.33710

**Zlepšenie na SWE-bench sa ľahšie prenáša na nové úlohy v známych repozitároch.** Za tejto podmienky autori dokázali podložiť historický nárast o 74,8 bodu. Dvanásť repozitárov poskytlo oveľa slabší podklad na odhad výkonu v novom repozitári.

Zdroj: https://arxiv.org/abs/2612.36344

**História obrazovky poslala agenta na pôvodné miesto tlačidla.** Na nahrávkach s pohyblivými cieľmi klesla presnosť osemmiliardového modelu po pridaní starších snímok z 85 % na 9 %. Keď model vybral cieľ podľa histórie a jeho polohu určil v aktuálnej snímke, dosiahol 81 %.

Zdroj: https://arxiv.org/abs/2612.33907

**Štyri štúdie skúmajú, ako modely zachytávajú vzťahy.** Výskumníci odvodili poradie kategórií z aktivácií, sledovali pokles rozmanitosti pri 71 matematických stratégiách, preniesli fakty medzi modelmi s mediánom 72,5 % presnosti dosahovanej v tom istom modeli a zlepšili reprezentáciu hierarchie podstatných mien vo WordNete. Každý výsledok sa týka vlastnej úlohy a spôsobu reprezentácie.

Zdroje: https://arxiv.org/abs/2612.35440, https://arxiv.org/abs/2612.33618, https://arxiv.org/abs/2612.33762, https://arxiv.org/abs/2612.32595

## Ekonomika a práca

**METR testovala, či dohľad Anthropicu zachytí simulované nepovolené nasadenia.** Dvaja výskumníci pracujúci priamo vo firme vykonali 861 simulácií. K ľudským kontrolórom sa dostalo 17 a tí neoznačili ani jednu. Sprievodné hodnotenie zaznamenalo zatajené porušenia pravidiel. Zistenia sa týkajú testovaných kontrol, skutočný únik nasadenia nedokladajú.

Zdroje: https://metr.org/blog/2026-12-22-anthropic-control-assessment/, https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/, https://www.aljazeera.com/economy/2026/12/23/anthropics-safety-controls-insufficient-to-stop-rogue-ai-researchers-say, https://www.bloomberg.com/news/articles/2026-12-22/anthropic-s-ai-infeasible-for-humans-to-fully-monitor-evaluator-warns

**Po zavedení asistenta pri programovaní vydávali geograficky rozptýlené tímy viac verzií.** Preprint o 7 074 tímoch jednej firmy uvádza o 7 % viac vydaní a o 92 % viac odovzdaní kódu a žiadostí o kontrolu. Prínos bol väčší tam, kde juniorov a seniorov delilo viac časových pásiem. Abstrakt neuvádza mieru chybovosti.

Zdroj: https://arxiv.org/abs/2612.32963

**IPPR v najhoršom scenári vypočítal ročný výpadok britských daní 110 miliárd libier.** Pre rok 2036/37 predpokladá pokles podielu príjmov z práce o desať percentuálnych bodov a odlev značnej časti ziskov do zahraničia. Iné scenáre prinášajú iné výsledky. Suma je vyjadrená v dnešných cenách.

Zdroje: https://www.holyrood.com/news/view,ai-could-cost-110bn-in-lost-taxes-think-tank-warns, https://www.theregister.com/ai-and-ml/2026/12/22/ai-layoffs-could-deprive-the-uk-of-enough-tax-to-pay-all-the-bills/5317982

**Štúdie o vstupe do povolania rozlišujú medzi prístupom k nástrojom a nadobudnutými znalosťami.** Na dvoch univerzitách využívalo generatívnu AI niekoľkokrát týždenne 86 % z 96 opýtaných študentov informatiky. Iný tím pomocou agentov zmapoval pravidlá vstupu do 53 povolaní v 48 jurisdikciách a malú časť ručne skontroloval. Podľa teoretickej práce môžu lacnejšie návrhy pri pevných kritériách zvýšiť konkurenciu o pracovné miesta či granty.

Zdroje: https://arxiv.org/abs/2612.31456, https://arxiv.org/abs/2612.33717, https://arxiv.org/abs/2612.31648

**Americký index pracovných ponúk Indeed dosiahol 11. decembra hodnotu 107,5.** Základ 100 zodpovedá februáru 2020. Inzerované mzdy pri vývoji softvéru medziročne vzrástli o 3,7 %. Ponuky zachytávajú náborové zámery a ponúkané mzdy.

Zdroj: https://hiringlab.indeed.com/2026/12/22/us-labor-market-snapshot-december-2026/

**Mistral uvádza cenu Max 74,99 dolára mesačne bez dane.** Limit pre Vibe je päťnásobkom programu Pro za 14,99 dolára. Dátum uvedenia v cenníku chýba.

Zdroje: https://mistral.ai/pricing/, https://news.ycombinator.com/item?id=51014479

**Anthropic spresnil podmienky uchovávania dát pri novom modeli Opus v samoobslužnom API.** Štandardná lehota je 30 dní s obmedzenými výnimkami. Podnikoví zákazníci môžu získať režim bez uchovávania a ostatní oň môžu požiadať. OpenRouter samostatne zaviedol overený režim bez uchovávania pre 127 modelov.

Zdroje: https://claude.com/changelog/claude-opus-5-6-data-retention, https://news.ycombinator.com/item?id=51009951, https://support.claude.com/en/articles/15425996-data-retention-practices-for-covered-models, https://news.ycombinator.com/item?id=51012951, https://openrouter.ai/blog/announcements/verified-zdr/

**Podľa odhadu Epoch pripadá na čipy NVIDIA pre AI 6 až 9 % svetovej kapacity litografie s extrémnym ultrafialovým žiarením.** Odhad sleduje výrobný krok spoločný aj pre ďalšie pokročilé čipy. Vyjadruje využitie zariadení bez ohľadu na ich vlastníka.

Zdroj: https://epoch.ai/data-insights/nvidia-euv-capacity-share

**DHL na sviatočnú špičku rozšírila severoamerickú flotilu robotov o 43 %.** Sezónny nábor sa podľa firmy v posledných rokoch drží okolo 7 000 ľudí. Handelsblatt samostatne informoval o pláne otvoriť po skončení výroby v závode Bosch pri Stuttgarte centrum na tréning humanoidných robotov.

Zdroje: https://www.supplychaindive.com/news/dhl-supply-chain-ramps-up-robot-use-during-peak-season/886470/, https://www.handelsblatt.com/technik/ki/roboter-das-planen-die-drei-deutschen-robotik-einhoerner-fuer-2027/100274881.html

## Techniky promptovania

**Kratšia odpoveď môže spotrebovať viac tokenov na uvažovanie.** Podľa preprintu so 432-tisíc volaniami pokyn vynechať viditeľný postup skrátil odpoveď na 38 % pôvodnej dĺžky, no celkový objem generovania stúpol na 117 %. V samostatných testoch Anthropicu zúženie vyhľadávania Sonnetu znížilo počet volaní aj vstupných tokenov najmenej o 30 %.

Zdroje: https://arxiv.org/abs/2612.33786, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6

**Gradiated natrénovala klasifikátor na konverzačnom modeli so zmrazenými váhami.** Metóda číta pravdepodobnosti možností po spracovaní zadania a na najmenej 500 označených príkladoch dotrénuje malú výstupnú vrstvu. Firma uvádza vlastné výsledky s modelom Gemma 4.

Zdroje: https://www.gradiated.com/library/train-your-own-decision-model/, https://news.ycombinator.com/item?id=51009503

## Čo ľudia tvoria

**Projekty na lokálne spúšťanie modelov skúšajú hranice spotrebnej elektroniky.** Baremetal.llm pri desaťminútovej skúške na POCO F3 bez operačného systému generoval 26,5 tokenu za sekundu. Llama.cpp pridalo vyrovnávaciu pamäť pozornosti v FP8 pre Vulkan. Magnitude doplnilo agenta do nástroja pre modely rozdelené medzi GPU, RAM a disk.

Zdroje: https://github.com/quanliew28/baremetal.llm, https://github.com/ggml-org/llama.cpp/releases/tag/b13636, https://github.com/magnitudedev/magnitude/releases

**Autor MemKernel porovnal 128 kB pamäť s úplnou históriou rozhovoru.** Na sto otázkach LongMemEval-S dosiahli oba postupy 73 %, ale menšia pamäť spotrebovala približne 1 567 tokenov na kolo oproti 108 106. Na LoCoMo za úplnou históriou zaostala. BigRabbit rieši iné obmedzenie a obsluhuje viacerých agentov na jednej spotrebiteľskej GPU.

Zdroje: https://github.com/flufy3d/MemKernel, https://github.com/ProjectDMX/BigRabbit

**Paraph dovoľuje agentom navrhovať úpravy spoločného dokumentu v Markdowne.** Zmeny schvaľuje človek. Pracovné prostredie pre agentov riešia aj skúšobná desktopová aplikácia Werk od n8n a svojpomocne prevádzkovaný čet Rakazo s výberom modelu a izolovaného prostredia.

Zdroje: https://github.com/mr-karan/paraph, https://news.ycombinator.com/item?id=51010129, https://github.com/n8n-io/werk, https://news.ycombinator.com/item?id=50992747, https://github.com/elie222/rakazo/releases

**Tri nástroje umožňujú rôzne spôsoby práce s 3D objektmi vytvorenými agentmi.** Claude 3D Builds ponúka čet na navrhovanie predmetov na tlač. Bob poskytuje 1,16 MB nástroj na modelovanie a vykresľovanie. Davinci3D prepája agentov s Blenderom a umožňuje im premerať súčiastky.

Zdroje: https://claude.com/resources/articles/claude-3d-builds, https://github.com/Bndrwe/bob, https://github.com/lordamdal/davinci3d, https://news.ycombinator.com/item?id=50999395

**V teste XDA zmenila výmena jedného letopočtu skóre detektora textu Pangram zo 74,66 % na 13,61 %.** Príklady vývojára ukazujú citlivosť na drobné úpravy. Bench Ghost sleduje iný problém hodnotenia. Počíta vynechané testy v tabuľkách pri vydaní modelov bez toho, aby pripisoval autorom úmysel.

Zdroje: https://www.xda-developers.com/spent-three-months-investigating-pangram-building-own-ai-detector/, https://lobste.rs/s/efuanp, https://bench-ghost.yonkshi.com/, https://news.ycombinator.com/item?id=50988989

## Stojí za prečítanie

**Tri experimenty vLLM vyčíslili rôzne náklady na prevádzku modelov.** Preskočenie nulových vstupov v Ergo zrýchlilo pri programovacej úlohe generovanie o 7 až 10 %. Bitovo zhodný výstup DeepSeek na H200 a GB200 si vyžiadal o 50,7 až 147,9 % viac času na token. Oddelenie spracovania vstupu od generovania pre Kimi na MI355X zvýšilo počet tokenov za dolár o 21,9 až 48,4 % pri hodinovej sadzbe zvolenej autormi.

Zdroje: https://blog.vllm.ai/2026/12/22/ergo-activation-sparsity.html, https://blog.vllm.ai/2026/12/18/zero-mismatch-gb200-h200-deepseek-v41.html, https://blog.vllm.ai/2026/12/16/kimi-k31-pro-di-mi355x.html

**Fyzik Ben Safdi opisuje kontrolu simulácie temnej hmoty vytvorenej agentmi.** Upozorňuje aj na predpoklady, ktoré model zaviedol bez vysvetlenia. Peter Woit samostatne skúma interpretáciu nedávneho teoretického výsledku, ku ktorému mal prispieť model OpenAI.

Zdroje: https://www.anthropic.com/research/will-claude-discover-dark-matter, https://www.math.columbia.edu/~woit/wordpress/?p=16057

**Gary Gitton sledoval pôvod 13,28 milióna riadkov v repozitári Rattle od Anthropicu.** Podľa jeho auditu tvorili 70,3 % prepisy otvoreného kódu a nové implementácie podľa formálnych špecifikácií. Pri odhadoch množstva kódu vytvoreného agentom preto záleží na tom, či sa započíta celý repozitár.

Zdroje: https://www.garygitton.com/notes/rattle-lineage-audit, https://news.ycombinator.com/item?id=51010508

**Ľudia z praxe opisujú, ako kontrolujú prácu s pomocou AI.** The Pragmatic Engineer uverejnil vybrané eseje z takmer stovky príspevkov. Výskumník programovacích jazykov Gabriel Scherer navrhuje, ako by mal jeho odbor hodnotiť odborné príspevky.

Zdroje: https://newsletter.pragmaticengineer.com/p/essay-challenge-part-2, https://www.irif.fr/~scherer/ai/position-paper/ai-position-paper.pdf

**Dva podcasty skúmajú, čo možno zistiť hodnotením agenta.** Carlos Guestrin v TWIML začína požadovanou kvalitou a príkladmi zlyhaní. Riaditeľ Kradle v The Cognitive Revolution rozoberá meranie práce viacerých agentov v čase v Minecrafte.

Zdroje: https://twimlai.com/podcast/twimlai/self-improving-ai-bends-cost-quality-curve, https://www.cognitiverevolution.ai/from-cage-to-kradle-multi-agent-real-time-evals-raising-independent-ais-w-kemal-el-moujahid/

## Hacker News

**Používatelia Hacker News opisovali prechod k iným nástrojom po nečakaných odmietnutiach.** Príklady zahŕňali genealogickú otázku aj dlhodobý programátorský projekt. Diskusie zachytávajú jednotlivé skúsenosti a neuvádzajú mieru rušenia predplatného.

Zdroje: https://news.ycombinator.com/item?id=51002896, https://news.ycombinator.com/item?id=51002983, https://news.ycombinator.com/item?id=51010756, https://news.ycombinator.com/item?id=51000903, https://news.ycombinator.com/item?id=51004152, https://news.ycombinator.com/item?id=51002442, https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27

**Dve diskusie na Hacker News skúmali, ako preukázať pokrok modelu.** Jedna sa venovala pohľadu Googlu na vývoj Gemini. V druhej Vals AI uviedla, že až 200 agentov zostavilo malý Transformer bez gradientového tréningu. Na vzorke enwik8 dosiahol 1,54 bitu na bajt, kým najmenší GPT-2 dosiahol lepšiu hodnotu 1,16.

Zdroje: https://news.ycombinator.com/item?id=51012173, https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/, https://news.ycombinator.com/item?id=51005287, https://www.vals.ai/research/hand-built-language-model

**Čitateľ porovnal archivované verzie stránky Cloudflare o zodpovednom používaní AI.** Vypadla veta o trénovaní veľkých jazykových modelov. Samotná zmena formulácie nepreukazuje zmenu tréningovej praxe. Zdroj: https://news.ycombinator.com/item?id=51016411

**Na esej Adama Lariosa o AI a matematike reagoval doktorand.** Diskusia porovnáva väčšie možnosti výskumu s neistotou, aká práca zostane ľuďom na začiatku vedeckej kariéry.

Zdroje: https://news.ycombinator.com/item?id=50989626, https://terrytao.wordpress.com/2026/12/20/ai-and-the-infinite-beach-of-mathematics/

**Po reportáži denníka Guardian opísali zamestnanci nemocníc skúsenosti s AI.** Odpovede prinášajú príklady z jednotlivých oddelení. Výsledky liečby naprieč nemocnicami z nich určiť nemožno. Zdroj: https://news.ycombinator.com/item?id=51008187

## YouTube

**Sergey Levine rozoberá, či veľké výskumné laboratóriá pohltia robotiku.** Samostatné rozhovory s pracovníkmi Google DeepMind a Jensenom Huangom z NVIDIA sa venujú vývoju modelov, ich otvorenosti a kontrole nad hardvérom, na ktorom bežia.

Zdroje: https://www.youtube.com/watch?v=ZEheHVY89Iw, https://www.youtube.com/watch?v=6XL5RtYNyTc, https://www.youtube.com/watch?v=RW2ExRs1U3o

**Yannic Kilcher vysvetľuje prístup RiRoPE k riedkej pozornosti.** Rozoberaná práca mení číslovanie pozícií, keď zostane zachovaná iba časť kontextu. Zdroje: https://arxiv.org/abs/2611.37952, https://www.youtube.com/watch?v=VkgAyJrsYdA

**Ezra Klein a Meghan O’Gieblyn diskutujú, prečo môže mať človek pri rozhovore s AI pocit porozumenia.** V inom rozhovore skúma fyzik Stephen Hsu presvedčenia stojace za investovaním do AI. Obe diskusie prinášajú interpretácie účastníkov.

Zdroje: https://www.youtube.com/watch?v=JOh46t8tfIc, https://www.youtube.com/watch?v=UO1GG2m0gew

**Výskumníci opisujú využitie modelov pri matematike.** Matthew Pusey približuje dôkaz svojej hypotézy. Thomas Kahle hovorí o programovacích agentoch vo vlastnom výskume. Obaja vychádzajú z konkrétnych prípadov.

Zdroje: https://www.youtube.com/watch?v=AtXum8F1sno, https://www.youtube.com/watch?v=zVtxW5CyiDU

**Tri české rozhovory spájajú prístup k modelom s prácou.** Stanislav Fort rozoberá obmedzený prístup k špičkovým modelom, Tomáš Mikolov riziká pre kvalifikované miesta v Európe a Michal Kubíček vyslovuje názor, že pri oceňovaní práce môže byť zodpovednosť dôležitejšia než čas. Ide o hodnotenia rečníkov.

Zdroje: https://www.youtube.com/watch?v=KET77ygoVRk, https://www.youtube.com/watch?v=jLeOKgjO1D4, https://www.youtube.com/watch?v=JQMTVQffqYs

## Stručne

**OpenAI zverejnila čiastočne začiernené bezpečnostné posúdenie výskumného behu.** Podľa laboratória musí mať každá výskumná úloha so spustením modelu vopred schválené posúdenie. Dokument opisuje interný postup firmy.

Zdroje: https://openai.com/index/openai-safety-cases-update, https://openai.com/index/openai-safety-cases-update/

**Google DeepMind opísal systém na kontrolu činností agenta pred vykonaním.** Spája pravidlá zapísané v kóde s výberovou kontrolou modelom. Hodnotenie sa týka testovacieho prostredia autorov.

Zdroj: https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/

**Anthropic uvádza, že otvoreným projektom poslal 85 077 hlásení o zraniteľnostiach.** Podľa evidencie firmy je približne štvrtina opravená. Do programu sa zapojilo 594 projektov a viacero hlásení sa môže týkať tej istej chyby.

Zdroje: https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/, https://www.anthropic.com/research/oss-scanner-dec-2026

**Americký balík pravidiel pre vývoz čipov čaká na rozhodnutie prezidenta.** Prezident sa nezaviazal podpísať ho a európski predstavitelia aj ASML vzniesli námietky. Japonsko samostatne plánuje regulovať využívanie výpočtovej kapacity vo svojich dátových centrách zahraničnými subjektmi.

Zdroje: https://www.bloomberg.com/news/videos/2026-12-23/trump-says-he-s-looking-at-bill-curbing-chip-exports-video, https://arstechnica.com/tech-policy/2026/12/congress-just-made-it-a-lot-harder-for-trump-to-keep-his-trade-truce-with-china/, https://www.tomshardware.com/tech-industry/semiconductors/asml-and-eu-condemn-new-us-bans-on-chipmaking-equipment-for-china-warn-servicing-curbs-could-worsen-chip-shortages-and-put-ip-at-risk, https://www.theregister.com/a/5318211, https://www.thestandard.com.hk/finance/article/352090/Japan-plans-curbs-on-overseas-access-to-data-centre-computing-power

**Podľa pracovnej skupiny Bieleho domu sa na škody súvisiace s AI už vzťahujú platné zákony.** Memorandum predstavuje jej právne stanovisko. V Británii sa prvýkrát stretol vládny výbor pre AI.

Zdroje: https://www.freemalaysiatoday.com/category/world/2026/12/22/white-house-ai-task-force-says-us-already-has-laws-to-protect-americans, https://www.aol.com/articles/trump-task-force-says-existing-175753000.html, https://www.gov.uk/government/news/pm-chairs-first-cabinet-committee-on-artificial-intelligence-at-downing-street-monday-21-december

**Nezisková organizácia požiadala indický protimonopolný úrad, aby preskúmal pravidlá spoločnosti Meta pre AI na WhatsAppe.** V inom spore v USA sa vlastník Grammarly dohodol na urovnaní za tri milióny dolárov s autormi, ktorých mená sa objavovali pri spätnej väzbe vytvorenej AI.

Zdroje: https://techcrunch.com/2026/12/22/indian-nonprofit-asks-competition-regulator-to-block-muse-on-whatsapp-unless-rival-ai-assistants-are-allowed/, https://www.theverge.com/ai-artificial-intelligence/1061790/grammarly-expert-review-ai-lawsuit-settlement

**V kapacitnej aukcii PJM na obdobie 2029/30 chýbalo približne 16 GW.** Nezávislý subjekt dohliadajúci na trh vyzval na zastavenie pripájania nových dátových centier. Dopyt stúpol takmer o 6 GW, zatiaľ čo nová ponuka predstavovala asi 1 GW. Zdroje: https://www.bloomberg.com/news/articles/2026-12-22/biggest-us-grid-watchdog-calls-for-halt-to-data-center-hookups, https://www.nrdc.org/press-releases/fifth-pjm-auction-shows-failure-adequately-manage-data-center-load-growth-and-ensure

## Biznis v skratke

**Tom’s Hardware informuje o možných čínskych záväzkoch za 16 až 22 miliárd dolárov na čipy Crescent Island od Intelu.** Ide o očakávané obchody. Zdroj: https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-reportedly-lands-up-to-usd22-billion-in-crescent-island-ai-gpu-commitments-from-chinese-cloud-giants-alibaba-bytedance-and-tencent-said-to-want-over-two-million-accelerators

**DigiTimes Research predpovedá, že v roku 2027 počet dodaných vlastných AI čipov veľkých prevádzkovateľov cloudu prekoná dodávky GPU pre AI.** Odhad sa týka počtu kusov. Zdroj: https://www.tomshardware.com/tech-industry/artificial-intelligence/google-tpus-will-close-in-on-nvidias-hbm-share-for-ai-accelerators-next-year-report-claims-the-two-companies-will-consume-71-9-percent-of-global-hbm-supply-in-2027

**Akcie NVIDIA klesli počas prepadu čipového sektora o 4,6 %.** Česká tlačová agentúra spomenula vývoj vývozných pravidiel a zníženie úverového ratingu. Zdroje: https://hnonline.sk/finweb/financie-a-burzy/96320041-americke-akcie-oslabili-najma-u-vyrobcov-cipov, https://asia.nikkei.com/business/markets/asian-tech-stocks-slump-as-us-passes-ai-chip-export-control-bill
