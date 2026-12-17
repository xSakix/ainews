+++
title = "Denný prehľad AI – 17. decembra 2026"
description = "Newyorský Fed vidí v investíciách do AI pretrvávajúci tlak na ceny. LinkedIn zaznamenal prudký rast náboru inžinierov AI a Google obmedzil prístup k bezpečnostnému modelu Titanium."
tags = ["business", "models", "research", "tools"]
date = 2026-12-17T04:06:19+01:00
draft = false
slug = "denny-prehlad-ai-17-decembra-2026"
+++

## Hlavné správy

**Williams pripisuje výstavbe infraštruktúry pre AI pretrvávajúci tlak na ceny v USA.**

Prezident newyorského Fedu John Williams v prejave 15. decembra opísal dve časti ekonomiky. Investície do AI a výdavky domácností, ktorým stúpla hodnota akcií, podporujú dopyt. Bývanie a výstavba mimo AI zostávajú slabé. Produktivita rastie tempom približne 2,75 % oproti asi 2,25 % od roku 2019. Nezamestnanosť tento rok klesla z približne 4,5 % na 4 %.

Pri inflácii 3,75 % Williams očakáva, že ponuka v odvetví AI bude potrebovať čas, aby dobehla dopyt. Rast miezd podľa neho zodpovedá dvojpercentnému inflačnému cieľu Fedu. Do roku 2028 očakáva pokles nezamestnanosti na 3,75 %. Fed minulý týždeň zvýšil cieľové pásmo sadzby o štvrť percentuálneho bodu na 4 až 4,25 %. Prejav zachytáva pohľad jedného predstaviteľa centrálnej banky. Samostatný príspevok AI k cenám ani zamestnanosti nevyčísľuje.

Zdroj: https://www.newyorkfed.org/newsevents/speeches/2026/wil261215

**Podľa LinkedInu nábor inžinierov AI v USA vzrástol o 71 %.**

V treťom štvrťroku prijímali americkí zamestnávatelia cez LinkedIn inžinierov AI o 71 % rýchlejším tempom než rok predtým. Celkový nábor v USA na platforme pritom počas väčšiny roka 2026 zaostával za tempom spred pandémie o 20 až 25 %. Pracovných ponúk vyžadujúcich gramotnosť v oblasti AI podľa firmy za rok pribudlo približne 65 %. Požiadavka sa objavuje aj pri marketingových manažéroch, dizajnéroch a administratívnych asistentoch.

Koncom roka sa tempo náboru v USA na LinkedIne prvýkrát od júla 2022 medziročne zvýšilo. Do polovice novembra rástol aj počet pracovných miest na uchádzača. Podľa hlavnej ekonómky LinkedInu je predčasné hovoriť o oživení. Oba ukazovatele zachytávajú aktivitu na platforme, ktorej používatelia sa zložením líšia od reprezentatívnej vzorky amerických pracovníkov.

Zdroj: https://pulse.linkedin.com/research-and-trends/articles/look-back-at-2026

**Google sprístupnil Gemini Titanium len schváleným bezpečnostným tímom.**

Do novej úrovne Fairwind Beacon sa po dodatočnom preverení dostanú prevádzkovatelia kritickej infraštruktúry, spojenecké vlády a oprávnení bezpečnostní výskumníci. Bežná úroveň Fairwind naďalej slúži firemným bezpečnostným tímom. Podľa Googlu našiel Titanium v prehliadači Chrome 140 dovtedy neznámych zraniteľností. Päť výskumných skupín s predbežným prístupom uviedlo vyše 100 nových chýb za 48 hodín. Ani jeden údaj neukazuje rozdelenie podľa závažnosti.

Google uvádza cenu 6 dolárov za milión vstupných tokenov a 30 dolárov za milión výstupných. Jeho testy odhalili aj slabinu ochrany. Pokusy presmerovať model pomocou nedôveryhodných pokynov uspeli v 65,3 % testov typu prompt injection. Údaje o výkone a bezpečnosti pochádzajú od Googlu a jeho partnerov. Menšie tímy sa v diskusii na Hacker News pýtali, či budú môcť splniť podmienky prístupu.

Zdroje: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/, https://news.ycombinator.com/item?id=50921547

**Gemini Live Duplex počúva, aj keď práve hovorí.**

Google 16. decembra vydal dva modely na prácu s hlasom a obrazom. Live 1 podporuje v bezplatnej aj platenej verzii API viac ako 70 jazykov a 2 000 hlasov. V testoch Googlu splnil 88 % úloh Tau-Bench 3.0 Voice oproti 79,2 % pri predchodcovi. Duplex môže počas reči sledovať kameru alebo obrazovku rýchlosťou jednej snímky za sekundu. V ukážke priebežne mení svoj tip podľa toho, ako vzniká kresba.

Duplex dosiahol priemer 88,4 % v štyroch úlohách Full-Duplex-Bench, ktoré zahŕňajú prerušenia, prejavy počúvania aj viacero hlasov. Skúšobná verzia je vyladená najmä pre angličtinu, prístupná dospelým a má limity na počet súbežných relácií. Google upozorňuje, že prejav počúvania môže znieť ako súhlas so škodlivým výrokom. Oznámil 95 % zľavu na uložený vstup, no neuviedol nameranú odozvu ani základnú cenu.

Zdroje: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/, https://aistudio.google.com/docs/changelog

**Nástroj pre Lean dá programovaciemu agentovi protipríklad ešte pred pokusom o dôkaz.**

Otvorený projekt formal umožňuje programovaciemu agentovi opísať vlastnosť čistej funkcie v jazyku Lean 4. V príklade sa tvrdí, že dvojnásobok každého prirodzeného čísla je nepárny. Nástroj vráti nulu ako vstup, ktorý tvrdenie vyvracia. Vývojár si môže chybu pozrieť skôr, než zaplatí za ďalší pokus o napísanie dôkazu. Samotný nástroj nepotrebuje model ani kľúč API.

Ak dôkaz uspeje, nástroj ho znova skontroluje samostatným jadrom. Výsledok platí pre špecifikáciu, ktorú agent napísal. Pri behu programu však môže zavážiť vynechaná požiadavka, odlišnosť medzi zdrojovým kódom a jeho matematickým modelom či nahradenie výpočtu s pohyblivou rádovou čiarkou racionálnymi číslami. Knižnica Mathlib navyše pri inštalácii vyžaduje niekoľko gigabajtov.

Zdroj: https://github.com/yamafaktory/formal

**Epoch vynaložil približne 4,5 milióna dolárov na test riešenia otvorených matematických problémov.**

Epoch AI poskytol dvom modelom OpenAI na jeden Erdősov problém až 9 600 dolárov, teda 32-násobok zvyčajného rozpočtu 300 dolárov. Pri 68 problémoch prinášali nezávislé opakovania nad hranicou približne 1 500 až 2 500 dolárov na problém už len malý úžitok. Jediný agent pracujúci dlhšie sa ďalej zlepšoval, podobne aj tímy zdieľajúce postup. Každé desaťnásobné zvýšenie výdavkov prinieslo zhruba rovnaký počet ďalších riešení.

Pri GPT-6.2 Astra vyriešilo 32 agentov rovnakú štvrtinu problémov ako jediný agent pracujúci tri týždne. Šesť problémov dovtedy nemalo publikované riešenie a ich dôkazy prešli kontrolou v jazyku Lean. Pokus za 300 dolárov s novším modelom prekonal aj najlepší výsledok staršieho modelu za 9 600 dolárov. Porovnanie zahŕňa iba dva modely vydané s odstupom 75 dní. Náklady pri opakovaní toho istého problému sa líšili dvojnásobne až desaťnásobne.

Zdroj: https://epoch.ai/publications/inference-scaling-research-mathematics

## Nové modely a vydania

**Tri laboratóriá ponúkajú modely, ktoré vracajú skóre pre jednotlivé rozhodnutia.** Google za Gemini Decision 2 účtuje 0,10 dolára za milión vstupných tokenov, za výstup nič. Uvádza 120 až 170 ms na požiadavku a zlepšenie o 13 bodov na 79 v Decision Index. Pri prechode treba výsledky znova kalibrovať. NVIDIA pri otvorenom modeli s ôsmimi miliardami parametrov uvádza 18 ms na rozhodnutie na jednej RTX PRO 6000. Jej partneri použili rôzne testy. Shanghai AI Lab nameralo pri svojom 27-miliardovom modeli 73,76 bodu vo vlastnom textovom indexe. Ollama už podporuje model Nvidie, Clef 2 na čipoch Apple aj D3.1 Nano.

Zdroje: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/, https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/, https://huggingface.co/internlm/Sage-Decision-1.5-27B, https://github.com/ollama/ollama/releases/tag/v0.40.23

**NVIDIA zmenšila váhy Qwen4 na 46,88 GB.** Verzia BF16 zaberá 113,65 GB. So štvorbitovými váhami expertov dosiahla NVIDIA v GPQA Diamond pri teplote 1,0 skóre 86,70 oproti 86,53. Porovnanie vychádza zo zostavy výrobcu s kartami Blackwell a vLLM.

Zdroj: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4

**Tencent vydal priebežný preklad pre desať jazykových smerov.** LIVoice vytvára text aj reč so vzorkovacou frekvenciou 24 kHz medzi čínštinou, angličtinou, japončinou a kórejčinou. V ôsmich smeroch Tencent nameral medián 4,808 sekundy do prvého zvuku. Podmienky testov sa medzi systémami líšili. Prístup k približne 14 GB váh podlieha schváleniu a podľa karty model nie je určený na používanie v EÚ.

Zdroj: https://huggingface.co/tencent/LIVoice-Simul-4B

**Google pridal agentov do Gemini a Flow.** Karta v Gemini vybavuje e-maily, kalendár aj webové úlohy v štyroch krajinách. Odoslanie správy či nákup treba potvrdiť a platiť cez Google Pay možno len v USA. Vo Flow môžu oprávnení predplatitelia Ultra na počítači zostaviť videá do 60 sekúnd. Plánovanie je počas skúšobnej prevádzky bezplatné, tvorba médií čerpá kredity.

Zdroje: https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/, https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-agent-preview/

**Anthropic sprístupnil export telemetrie a zvýšil limit súbehu v Claude Code.** Export cez OpenTelemetry ukončil skúšobnú prevádzku. Rust SDK aj výkazy podnikových nákladov podľa značiek sú stále v beta verzii. Claude Code 2.1.349 zvyšuje predvolený počet súbežných podriadených agentov z 20 na 64, pri pamäti najviac 4 GB na 32. Po obnovení prerušenej odpovede už nástroj potichu nezopakuje príkaz.

Zdroje: https://platform.claude.com/docs/en/release-notes/overview, https://github.com/anthropics/claude-code/releases/tag/v2.1.349

**Codex zobrazuje mesačné výdavky a Agents API si môže vyžiadať opravu.** Codex 0.178.0 upozorní pri dosiahnutí 70 % a 85 % limitu výdavkov. V oprávnených nových reláciách predvolene používa GPT-6.3 Astra. Skúšobná funkcia outcomes v API umožňuje samostatnému hodnotiteľovi overiť výsledok podľa kritérií používateľa. Limit dvoch iterácií povoľuje jednu opravu.

Zdroje: https://github.com/openai/codex/releases/tag/rust-v0.178.0, https://developers.openai.com/api/docs/changelog

**Google vypol Live Music API.** Volania experimentálneho rozhrania pre hudbu v reálnom čase zlyhajú bez presmerovania. Google odporúča na tvorbu mimo reálneho času Lyriu 4 za 0,10 dolára na požiadavku. Od 12. januára bude zápis do vyrovnávacej pamäte Gemini 4 stáť 1,25-násobok základnej vstupnej sadzby. Predvolená minimálna životnosť pre zlacnené čítanie bude päť minút s možnosťou odhlásenia.

Zdroj: https://aistudio.google.com/docs/changelog

**Štandard pre zariadenia už počíta s celými skupinami prístrojov.** Anthropic a Arm opisujú spoločné rozhranie pre agentov na obsluhu sietí senzorov a robotov s bezpečnostnými limitmi pre každé zariadenie. Infineon a Universal Robots uvádzajú práce na kompatibilite. Špecifikácia je zatiaľ výskumnou ukážkou bez publikovaných meraní veľkosti siete či bezpečnosti.

Zdroj: https://www.anthropic.com/news/model-hardware-standard-arm

## Výskum

**Pamäť o tom, kto čo vie, mení odpovede aj priebeh vyjednávania.** Podľa preprintu zvýšila externá štruktúrovaná pamäť presnosť sledovania presvedčení zo 69,4 % na 98,6 % a znížila počet tokenov na otázku o 72 % pri rovnakom modeli. Poznámky pomohli aj malej skupine ľudí. V samostatnej vyjednávacej hre našiel Gemini výhodný obchod v 84 z 94 platných hier, Claude v 35. Samotné správanie nevysvetľuje, ako modely reprezentujú presvedčenia.

Zdroje: https://arxiv.org/abs/2612.22006, https://github.com/petervdbempt/Theory-of-Mind-in-LLMs, https://arxiv.org/abs/2612.24649

**Vyjadrená istota modelu nezachytáva všetky signály z jeho vnútra.** Vo viac ako desiatich oblastiach dokázali výskumníci predpovedať správnosť odpovede zo skrytých stavov skôr, než model vyslovil vlastné hodnotenie. Druhý tím zlepšil vyjadrenú istotu piatich modelov v štyroch testoch bodovaním predpovedí a zadávaním otázok v skupinách. Prínos závisel od schopností modelu a náročnosti úlohy.

Zdroje: https://arxiv.org/abs/2612.22939, https://arxiv.org/abs/2612.23649

**Dva pokusy s plánovaním odlišujú prípravu od samotného rozhodnutia.** V dvojkrokovej úlohe so štyrmi modelmi zmenilo plánovanie pri konflikte stratégií menej než 5 % rozhodnutí, aj keď vnútorné signály zosilneli. V samostatnom teste jedného modelu v hre Sokoban prinieslo uchovanie poznámok oproti ich zahodeniu 10 až 14 bodov. Žiadosť o stručnú radu pred začiatkom zmenšila 23-bodový rozdiel na 1,9 bodu. Oba výsledky sa týkajú úzko vymedzených úloh.

Zdroje: https://arxiv.org/abs/2612.24075, https://arxiv.org/abs/2612.21278

**Skupinám unikajú výhodné možnosti, keď majú účastníci rôzne informácie.** V koordinačnej hre s neznámou pravdepodobnosťou odstúpili štyri z piatich rodín modelov v 75,83 až 99,17 % pokusov. Úpravu ovplyvňujúcu opatrnosť autori vyskúšali na jedinom modeli s 30 miliardami parametrov. V inej úlohe agenti opakovali spoločné dôkazy a prehliadali fakty známe jednotlivcom. Zdieľaním osembajtových odtlačkov na určenie chýbajúcich faktov stúpla presnosť Gemmy z 30 % na 93,8 % a Qwenu z 20,7 % na 96,6 %. Väčšina úloh bola umelo zostavená.

Zdroje: https://arxiv.org/abs/2612.20286, https://github.com/EonHao/AgentEcho, https://arxiv.org/abs/2612.24280

**Agenti vo fyzike zlepšili referenčné výsledky pri 30 zo 41 otvorených problémov.** OpenPhysics-Bench otestoval 20 kombinácií modelu a softvéru v 1 200 šesťhodinových behoch. Autori uvádzajú 35 nezávisle overených nových výsledkov a lepší výkon pri overiteľných výpočtoch a dôkazoch než pri nových konštrukciách. Novosť posudzovali voči porovnávanej literatúre.

Zdroj: https://arxiv.org/abs/2612.18501

**Spätná väzba môže zlepšiť skóre aj bez zlepšenia správnosti.** Podľa jedného preprintu tie isté jednotkové testy odolávajú obchádzaniu odmeny pri úlohách, ktoré model zvládne, no pri iných pripustia skratky. Monitor autorov potrebuje časť príkladov s označeným výsledkom. Druhý tím zvýšil presnosť na pevnom teste s náhodnými značkami zo 48,93 % na 57,13 % za osem kôl s jediným bitom spätnej väzby na kolo. Na nezávislom teste zostala presnosť blízko náhode.

Zdroje: https://arxiv.org/abs/2612.20932, https://arxiv.org/abs/2612.18423

**Modely mlčky prijímajú nepravdepodobné hodnoty v tabuľkách.** Osem modelov v troch úlohách klinickej predikcie v niektorých prípadoch upozornilo na neobvyklé vstupy iba v 1 % prípadov. Predpovede sa menili bez vysvetlenia. Výslovný pokyn hľadať odchýlky pomáhal nejednotne.

Zdroj: https://arxiv.org/abs/2612.17152

**Ďalší priechod slučkou zvyčajne posilní prvú voľbu tokenu.** V modeloch rodiny Ouro zvýšil ďalší priechod pravdepodobnosť vedúceho tokenu pri 42 až 68 % tokenov, no prvú voľbu zmenil pri 3 až 22 %. Pri rovnakom výpočtovom rozpočte viac pomohlo dlhšie uvažovanie. Druhá skupina zistila, že model v slučke hľadal odpoveď aj po rozpoznaní chýbajúceho predpokladu. Tréning na odmietnutí učiteľského modelu mu pomohol zdržať sa odpovede. Obe práce skúmali iba Ouro.

Zdroje: https://arxiv.org/abs/2612.25599, https://arxiv.org/abs/2612.20316

**Formát kontrastu mení účinok zásahu do modelu.** Zadania líšiace sa jednou premennou udalosti umožnili lepšie usmernenie s menším vplyvom na ostatné situácie než otázky s výberom možností či hra šibenica. Výsledok sa týka troch lexikálnych úloh. Podľa autorov vektory zachytávali pojem aj časti formátu zadania.

Zdroj: https://arxiv.org/abs/2612.20485

**Dve práce skúmajú, čo vlastne merajú kognitívne testy.** Názorová štúdia navrhuje spojiť interpretovateľnosť s psychologickými experimentmi, aby odlíšila mechanizmy za rovnakými skóre. Nové merania nepredkladá. Samostatný trojúrovňový test v 2D a 3D prostredí našiel rozdiely medzi multimodálnym výkonom a rozpoznávaním následkov vlastných krokov. Definícia sebauvedomenia závisí od protokolu autorov.

Zdroje: https://arxiv.org/abs/2612.19611, https://arxiv.org/abs/2612.24503

**Krátky tréning prispôsobuje obrazové enkodéry panorámam.** 360-JEPA využil 85-tisíc panorám a 1,5 hodiny na GPU. Segmentácia po otočení sa zlepšila pri 15 zo 16 enkodérov. Presnosť odhadu hĺbky pri DINOv3-L stúpla v teste autorov o viac ako desať bodov.

Zdroj: https://arxiv.org/abs/2612.22573

## Ekonomika a práca

**OpenAI a Anthropic počítajú, koľko práce prechádza cez agentov.** Podľa OpenAI tvorili nástroje s agentmi v novembri 76 % výstupných tokenov podnikových zákazníkov oproti 38 % pred polrokom. Horná desatina firiem využila na aktívneho používateľa 8,1-násobok výstupných tokenov mediánovej firmy, v máji to bol 4,9-násobok. Anthropic uvádza, že jeho interná platforma v októbri prevádzkovala 43-tisíc agentov súčasne popri 5 300 zamestnancoch. Agenti napísali vyše 90 % začlenených zmien. Údaje pochádzajú od samotných laboratórií. Tokeny ani súbežné procesy nevyjadrujú ekvivalent odpracovaných ľudských hodín.

Zdroje: https://openai.com/index/enterprise-ai-in-2027, https://www.anthropic.com/institute/scaling-agents

**Meesho filtruje nálezy z automatickej kontroly ešte pred zobrazením vývojárom.** Samostatní agenti označujú možné funkčné, bezpečnostné a výkonnostné chyby. Overovací agent sleduje každý nález cez volajúci kód a závislé služby, záverečná kontrola odstráni duplicity. Zákazník sleduje podiel pripomienok, ktoré vývojári vyriešia, no neuvádza mieru zachytenia chýb ani časovú úsporu.

Zdroj: https://openai.com/business/customer-stories/meesho-code-review-codex

**SpaceX pri dátovom centre Starbase za 24 miliárd dolárov očakáva 500 stálych miest.** Podľa návrhu zápisnice samosprávy, o ktorom informoval Business Insider, by na stavbe v čase špičky pracovalo asi 5 500 ľudí. Zo stálych miest by 85 pripadlo na inžinierov a vedenie projektu. Očakávaná hodinová mzda je 25 až 38 dolárov. SpaceX odhady predložila pri žiadosti o úľavu na dani z nehnuteľnosti a podmienky sa môžu zmeniť.

Zdroj: https://www.businessinsider.com/spacex-pay-workers-ai-data-center-starbase-texas-hourly-salary-2026-12

**Poisťovací sprostredkovatelia rozširujú pilotné projekty AI na ponuky a poistné udalosti.** Partner BCG pre Fortune uviedol skrátenie času na vypracovanie ponuky až o 40 % a spracovania niektorých poistných udalostí až o 50 %. Ide o odhady konzultanta. Výnosy môžu znížiť staršie systémy, drahé modely a priveľa súbežných pilotných projektov.

Zdroj: https://fortune.com/2026/12/16/insurers-are-betting-big-on-ai-heres-where-they-are-seeing-gains-and-changing-workflows-from-underwriting-to-claims-processing/

**Väčšina finančných riaditeľov v americkom prieskume očakáva vyššie výdavky na AI.** Z 227 finančných riaditeľov oslovených firmou Grant Thornton očakávalo 84 % vyššie výdavky v roku 2027 a 48 % plánovalo výrazné zvýšenie. Asi 52 % čakalo rast nákladov na vzdelávanie a rozvoj. Ide o deklarované plány malej vzorky oslovenej poradenskou firmou.

Zdroje: https://www.cfodive.com/news/cfos-expect-ai-boost-2027-profits-grant-thornton-tech-roi/886088/, https://www.cfodive.com/news/cfos-eye-ai-margin-ahead-2027-zuora-cofo-tech-roi/885949/

**Backblaze nakupuje najmä disky s vyššou kapacitou.** Disky s kapacitou aspoň 20 TB tvorili 96 % nasadených kusov v treťom štvrťroku. Podľa správy o štvrťročných údajoch bránila dostupnosť zaradeniu nových modelov. Nikkei samostatne informovalo o tlaku dopytu po vysokopriepustnej pamäti na bežnú DRAM. Z titulku a úvodu nebolo možné určiť veľkosť cenového rozdielu.

Zdroje: https://asia.nikkei.com/business/tech/semiconductors/conventional-dram-price-tops-advanced-memory-chips-on-ai-boom, https://www.theregister.com/storage/2026/12/15/backblaze-says-ai-hard-disk-shortage-limits-its-choice-of-drives/5316684

**Citi varuje držiteľov kariet pred poskytovaním prihlasovacích údajov agentom.** Podľa Business Insider banka odlišuje zadanie údajov karty do niektorých nástrojov od udelenia prístupu tretej strane k účtu. E-mail zákazníkom obsahuje odporúčania bez údajov o stratách.

Zdroj: https://www.businessinsider.com/citi-credit-cards-ai-agents-2026-12

**Južná Kórea predstavila plán bezplatných verejných AI agentov.** Podľa Fortune má služba pre približne 52 miliónov občanov rezervovať vlaky či verejné zariadenia cez telefón, správu, aplikáciu alebo televízor. Prednosť majú domáce modely. Pri oznámení nezazneli údaje o využívaní ani nákladoch.

Zdroj: https://fortune.com/2026/12/16/south-korea-free-ai-agents-homegrown-models/

## Techniky promptovania

**Opakované pokusy zmenšili rozdiel medzi zdvorilými a hrubými pokynmi.** Pri piatich modeloch a 250 programovacích úlohách v štyroch juhoázijských jazykoch mali zdvorilé žiadosti pri desiatom pokuse priemerný náskok 1,14 bodu. Najhrubšia forma vyhrala štyri z piatich porovnaní v hindčine. Rozdiely boli malé a záviseli od jazyka aj modelu. Zdroj: https://arxiv.org/abs/2612.24854

## Čo ľudia tvoria

**Tri nástroje opisujú prevádzku modelov, ktorých váhy sa nezmestia do pamäte GPU.** Magnitude pri Qwen4 uvádza medián 710 výstupných tokenov za sekundu na RTX 5090 a 77 na 3060 pri vstupe s dĺžkou 4K a špekulatívnom dekódovaní. Keď váhy presiahnu pamäť, záleží aj na rýchlosti SSD. Basalt uvádza 215 vstupných tokenov za sekundu pri dĺžke 16 384 tokenov na 5090 spárovanej s 5060 Ti. Vyžaduje architektúru Blackwell. Unsloth podľa autorov načítava 110 GB tabuľku z 233 GB inštalácie pri celkovej pamäti 64 GB. Rýchlosť dekódovania neuvádza. Projekty merali rôzne záťaže.

Zdroje: https://github.com/magnitudedev/magnitude, https://github.com/jesdga95/basalt/releases, https://github.com/unslothai/unsloth/releases

**llama.cpp pridal režim systémovej služby a výslovné uvoľnenie modelu.** Verzia 1.2.0 rozširuje vyrovnávaciu pamäť expertov a podporuje Clef 2, Cohere Transcribe 2.0 aj Nemotron Decision. Pri následnej zostave pre Android autori uvádzajú 1,6- až 2,3-násobné zrýchlenie spracovania vstupu na jedinom zariadení s Adreno 840. Zdroj: https://github.com/ggml-org/llama.cpp/releases

**Kompilátor zabalil TinyLlamu aj s váhami do 642 MB spustiteľného súboru.** Vývojár aot-llm uvádza 113 až 128 tokenov za sekundu na ôsmich vláknach CPU M1 Pro oproti 86 až 117 pri Ollama alebo llama.cpp. Štart so zahriatou vyrovnávacou pamäťou trval približne 0,2 ms. Verzia pre Metal bola pomalšia než Ollama. Kompilátor pre Unix podporuje dávku s jednou položkou a obmedzený výber formátov, modely so zmesou expertov nepodporuje.

Zdroj: https://github.com/p10node/aot-llm

**Paralelné programovanie s PolyAct dosiahlo v teste vyššie skóre aj vyšší účet.** Pri desiatich súbežných úlohách projekt uvádza 206 z 240 oproti 78 pri jedinom agentovi, pri 6,57-násobných nákladoch a 2,38-násobnom čase. Pri jednotlivých úlohách dosiahol 206 oproti 196 pri 2,07-násobných nákladoch a 0,21-násobnom čase. Autor nedefinuje násobky ani nedokumentuje oddelenie súbežných úloh.

Zdroj: https://github.com/ringlochid/polyact-cli

**Detektor v prehliadači má najväčší problém s ľudskými textami upravenými pomocou AI.** Pri 1 % falošných poplachov Authentic podľa autora rozpoznal 95,2 % pracovných dokumentov napísaných AI a 87 % príspevkov na LinkedIne, no iba 42,5 až 53,8 % upravených ľudských textov. Označil 0,70 % z 50-tisíc ľudských dokumentov spred ChatGPT. Autor označuje miestny výsledok za podnet na kontrolu. Text kratší ako 75 slov nehodnotí a váhy majú nekomerčnú licenciu.

Zdroj: https://github.com/mrgeorge/authentic

**Dva desktopové nástroje zverejnili časy rôznych častí príkazu.** Autor Opensky nameral na Macu pri generovanej reči 266 ms pre príkaz na posunutie stránky. Čitatelia Hacker News sa pýtali, ako čas prepisu súvisí s celou interakciou. DeskDive uvádza 5,74 ms na zachytenie obrazovky v rozlíšení 1080p a 49,32 ms na jeden krok ovládania v Linuxe s RTX 4090. Z meraní nemožno určiť, ktorý systém rýchlejšie dokončí úlohu používateľa.

Zdroje: https://github.com/saadkamal/opensky, https://news.ycombinator.com/item?id=50920909, https://github.com/lymvista/DeskDive

**Dve mobilné aplikácie pristupujú k lokálnej AI odlišne.** LocalGPT spáruje telefón s existujúcim modelovým serverom. Autori odporúčajú šifrované spojenie a voliteľné externé služby dostávajú údaje, ktoré im používateľ pošle. Media Search indexuje súbory od Androidu 12 pomocou približne 462 MB modelu na tvorbu vektorov. Z PDF indexuje iba prvých desať strán a nezahŕňa zvukové stopy videí. Rýchlosť vyhľadávania autori neuvádzajú.

Zdroje: https://github.com/yazinsai/localgpt, https://github.com/sohamw03/media-search

**Dva malé klientske programy uchovávajú lokálne rôzne časti agenta.** Inštalátor nxa pre macOS má podľa autora 1 396 401 bajtov, pričom model beží samostatne. Arden uchováva pamäť v Markdowne a stav v SQLite a ponúka šifrovanú synchronizáciu s iPhonom. K tvrdeniam o zachovaní úloh po reštarte a potvrdzovaní platieb cez Touch ID chýba zverejnená ukážka.

Zdroje: https://github.com/immane/nxa, https://github.com/arden-hq/arden

**Gremlins skúma, či testy zachytia zámerné zmeny kódu v Go.** Nástroj vypíše upravené verzie, ktoré stále prejdú, aby vývojár alebo agent mohol doplniť testy a zopakovať ich. Návod osobitne rozlišuje rovnocenné zmeny, ktoré žiaden test nemá zachytiť. Namerané zlepšenie kvality testov neuvádza. Zdroj: https://gremlins.dev/0.9/usage/agents/

**CADground mení sken na upraviteľnú geometriu CAD.** V 40-sekundovej ukážke sa agent pohybuje v 3D skene, zmeria strechu a skontroluje výslednú geometriu voči skenu. Prvé vydanie neuvádza test presnosti. Zdroj: https://github.com/flatlogic/cadground

## Stojí za prečítanie

**Overovateľ porovnal ďalších 60 matematických tvrdení s knižnicou Mathlib.** Andrew Sutherland uvádza, že prešlo všetkých 480 kontrol pre 60 zo 62 dodatočných tvrdení súvisiacich s Alpögeho dôkazmi. Tri behy bolo po pretečení zásobníka potrebné zopakovať na jednom vlákne. Čitateľom Hacker News sa identifikátory ťažko interpretovali. Lean kontroluje zadané tvrdenie. Matematik ešte musí určiť, či vyjadruje zamýšľaný výsledok.

Zdroje: https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html, https://news.ycombinator.com/item?id=50899093, https://math.mit.edu/~drew/alpoge-anon-claude/index.html

**Dve analýzy vLLM oddeľujú vplyv hardvéru od správania softvéru.** Pri ôsmich kartách AMD MI355X naznačoval záznam pomalú komunikáciu, ale prenos očakávaný za 0,16 až 0,26 ms sa nachádzal v medzere dlhej 7,81 ms. Po odstránení čakania na hostiteľský proces a úprave jadra na násobenie matíc stúpla na tomto uzle priepustnosť až o 63 % pri prevahe dekódovania a o 48 % pri prevahe spracovania vstupu. Iný tím dosiahol bitovú zhodu logaritmických pravdepodobností vybraných tokenov medzi štyrmi GPU NVIDIA a ôsmimi NPU Atlas. Záruka sa týka dopredného priechodu jediného modelu pred tréningovou aktualizáciou, gradienty sa prepočítavajú samostatne.

Zdroje: https://blog.vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce, https://blog.vllm.ai/blog/2026-12-15-zero-mismatch-gpu-atlas950-deepseek-v41

**Zmena počítania stiahnutí komplikuje porovnania na Hugging Face.** Nathan Lambert sledoval približne 1 900 modelov a zaznamenal v jednotlivých obdobiach poklesy o 40 až 50 %, keď knižnice prestali počítať načítania z vyrovnávacej pamäte. Spomína tiež limit prevádzky. Voľne prístupná časť analýzy dokladá zmenu merania. Pokračujúci rast používania je jeho interpretáciou.

Zdroj: https://www.interconnects.ai/p/can-you-trust-hugging-face-downloads

**Dvaja výskumníci OpenAI opisujú cenu žiadosti o radu.** Hemanth Asirvatham a Elliott Mokski tvrdia, že vysvetľovanie situácie môže najmä v súdnej sieni či triede trvať dlhšie než čas ušetrený odbornou radou. Pri práci bez potreby okamžitej reakcie očakávajú iný výsledok. Esej predkladá argument bez meraní. Zdroj: https://openai.com/index/the-judgement-bubble

**Zástancovia otvorených modelov spochybňujú návrhy na obmedzenie prístupu.** Hugging Face tvrdí, že pri bezpečnostných incidentoch zohrali úlohu aj uzavreté systémy a že ľudia zvonka nemôžu kontrolovať všetky ochranné opatrenia. Otvorený list, o ktorom sa diskutovalo na Hacker News, odmieta overovanie totožnosti aj zákazy vydania. Oba príspevky formulujú stanovisko k regulácii. Ani jeden neprináša nové porovnávacie meranie rizík.

Zdroje: https://huggingface.co/blog/huggingface/hugging-face-memo-series-security, https://news.ycombinator.com/item?id=50913048, https://openintelligence.foundation/protect-open-models/

**Esej porovnáva farby, ktoré ľudia vidia, s tými, ktoré pomenúvajú.** Programátor Tris porovnáva odhadom desať miliónov rozlíšiteľných farieb s 2 369 názvami Pantone. Tvrdí, že písaný text zachytáva len časť ľudskej skúsenosti. Porovnanie ilustruje jeho názor na tréningové dáta, ich objem nemeria. Zdroj: https://www.namtao.com/it-s-not-wasted-data

## Hacker News

**Pracovníci opisujú náklady na overovanie výstupov chatbotov od kolegov.** Jeden účastník Hacker News opísal, ako asistenti pripojení k Slacku nahrádzajú priame rozhovory. Ďalší sa pýtali, kto má preveriť vierohodnú správu o chybe pred preposlaním. Ide o jednotlivé skúsenosti z pracovísk. Zdroj: https://news.ycombinator.com/item?id=50927814

**Rádiológovia spochybňujú definíciu zlyhania v teste správ z CT.** Autor testu uviedol zlyhanie pri 81 až 93 % úplných správ od všeobecných modelov. Rádiológ upozornil, že lekári často vidia aj staršie snímky a nálezy. Diskusia nevyriešila definíciu hodnotenia a neuviedla nezávislé zopakovanie testu. Zdroje: https://news.ycombinator.com/item?id=50917761, https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/

**Vývojári sa nezhodujú na budúcich cenách nástrojov AI.** Jedna skupina očakáva, že pokles nákladov na token priblíži ceny k nákladom na hardvér a elektrinu. Iní čakajú koniec dotovania a pokles trhovej hodnoty ľahko reprodukovateľnej práce. Diskusia neprináša nové časové rady cien. Zdroje: https://news.ycombinator.com/item?id=50911359, https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/

**Čitatelia spochybňujú neverejný programovací test pre DeepSeek Flash.** Diskutujúci namietali proti poradiu aj takmer 100 % podielu zásahov do vyrovnávacej pamäte pri konkurenčných modeloch. Iný index zaznamenal s vlastným softvérom DeepSeek zlepšenie o 12 bodov. Osobné skúsenosti s programovaním sa líšili a neverejný test spor nerozhodol. Zdroje: https://news.ycombinator.com/item?id=50922254, https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark

**Podľa bezpečnostného publicistu rastie cena odkladania starších opráv.** Brian Krebs tvrdí, že automatizácia mení ekonomiku útokov na zanedbané systémy. Čitatelia sa pýtali, či majú malí prevádzkovatelia prístup k porovnateľným obranným nástrojom. Ich predpovede budúcich útokov sú názormi. Zdroje: https://news.ycombinator.com/item?id=50914441, https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/

**Esej sa pýta, kto vyberá problém, keď AI dodáva odpovede.** Autor z fast.ai tvrdí, že rozpoznať hodnotný problém sa človek učí inak než riešiť zadanú úlohu. Čitatelia namietali, že aj spoločné hľadanie nápadov s modelom môže pomôcť pri výbere problému. Diskusia nepriniesla nový experiment. Zdroje: https://news.ycombinator.com/item?id=50921804, https://www.fast.ai/posts/2026-12-09-problem-finding/

**ReverseBench otvára otázku zapamätaných odpovedí.** Podľa správcu jeden z najlepších modelov Claude niekedy citoval odpovede testu aj pri vypnutých nástrojoch a prístupe na web. Čitatelia sa pýtali, ako môžu nezávislí hodnotitelia overiť vnútorné fungovanie uzavretej služby. Zistenie pochádza od jediného správcu. Zdroje: https://news.ycombinator.com/item?id=50888823, https://github.com/nagisanzenin/ReverseBench

**Čitatelia sa pýtajú, čo započítať pri teste neurónovej kompresie.** Voyage AI používa pravdepodobnosti ďalších tokenov na bezstratovú kompresiu textu. Podľa diskutujúcich pri porovnávaní kompresných pomerov záleží aj na možnom prekrytí s tréningovými dátami z Wikipédie a na veľkosti dekodéra. Hodnotenie pripravil samotný dodávateľ. Zdroje: https://news.ycombinator.com/item?id=50913660, https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/

**Náborári prehodnocujú programovacie úlohy na doma.** Účastníci Hacker News navrhovali rozobrať predchádzajúce projekty alebo dať uchádzačovi skontrolovať kód so známymi chybami. Malá diskusia zachytáva preferencie bez porovnania výsledkov náboru. Zdroj: https://news.ycombinator.com/item?id=50903238

## YouTube

**Dve prednášky AI Engineer sledujú zmeny napísané agentmi až po kontrolu.** Alex Lebedev z PostHog opisuje premenu chýb produktu na návrhy opráv a kontrolu po začlenení. Titulok pripisuje agentom 6 000 dodaných požiadaviek na začlenenie bez nezávislého súčtu. Stephen a Cassandra Chin ukazujú nástroje spájajúce zmenu s príkazmi a testmi zo skutočnej relácie. V ukážke vlastného projektu neuvádzajú porovnávacie čísla.

Zdroje: https://www.youtube.com/watch?v=bQp756z71R0, https://www.youtube.com/watch?v=8DEN90VhnRo

**DeepMind opisuje šesť týždňov práce na dôkaze o kvantovej pamäti.** Stanfordský fyzik Patrick Hayden použil Gemini a Lean na dokončenie argumentu o stabilite pasívnej trojrozmernej kvantovej pamäte. Laboratórium pripomína predchádzajúce objavy komunity. Nevyčíslilo, ktoré časti model vytvoril alebo overil. Zdroj: https://www.youtube.com/watch?v=gDcIGyv1BKI

**V českej banke zostáva nasadenie do produkcie pod ľudskou kontrolou.** V českom podcaste AI v kostce hovorí riaditeľ vývoja Českej sporiteľne Jaroslav Rychna o rozpočtoch na tokeny, automatických kontrolách a vyškolení viac ako 1 000 ľudí. Uvádza pomalší nábor juniorov. Ide o skúsenosť tejto banky. Zdroj: https://www.youtube.com/watch?v=M4amh2ua1VI

**Panel na Harvarde skúma, čo sa deje so súkromnými duchovnými rozhovormi.** Hostia Berkman Klein Center rozoberajú používanie chatbotov pri modlitbách či spovediach a citujú odhad OpenAI o viac ako 70 miliónoch požiadaviek súvisiacich s náboženstvom týždenne. Pýtajú sa, kto má nad týmto obsahom kontrolu a ako asistent získava autoritu. Zdroj: https://www.youtube.com/watch?v=Mj4VuZTrYnE

**Zakladatelia biotechnologickej firmy hodnotia predpoveď podľa experimentu, ktorý ušetrí.** Adrian Veres a Sam Sinai z Dyno Therapeutics v podcaste Latent Space rozlišujú medzi predpovedaním laboratórneho výsledku a výsledku u pacienta. Ich názor na hodnotu neúspešných experimentov vychádza zo skúseností vlastnej firmy. Zdroj: https://www.youtube.com/watch?v=2AP6Cdi0Csk

**Švajčiarsky ekonóm na SRF rozoberá súvis AI s nezamestnanosťou.** V nemeckojazyčnom News Plus pripisuje Michael Siegenthaler z ETH Zürich približne polovicu nárastu nezamestnanosti od roku 2022 vplyvu AI. Opis epizódy neuvádza ukazovateľ nezamestnanosti ani spôsob určenia príčiny. Oboje je potrebné na interpretáciu odhadu. Zdroj: https://www.youtube.com/watch?v=fsqcoZWAj-c

**Slovenský podcast sa pýta, čo nás virtuálni partneri učia o vzťahoch.** V podcaste SME Srdečne pedagogička Veronika Valkovičová tvrdí, že služba navrhnutá tak, aby stále odpovedala, môže podporovať nereálne očakávania od partnera. Pripúšťa jej príťažlivosť pre osamelých ľudí a hovorí o obchodných záujmoch v pozadí. Ide o jej interpretáciu. Zdroj: https://www.youtube.com/watch?v=8CdG_AVTsvw

## Stručne

**Štyri americké štáty žiadajú súd o nezávislé kontroly pred pokračovaním rizikového vývoja AI.** Rhode Island, Kentucky, Nové Mexiko a New Hampshire podali žalobu 16. decembra. Žalobcovia žiadajú nezávislý dohľad a zverejňovanie incidentov. Štyria bývalí výskumníci laboratórií predložili vyhlásenia, podľa ktorých sa pred vydaniami zmiernili bezpečnostné štandardy. Ide o tvrdenia v súdnych podaniach. O požadovanom zastavení súd zatiaľ nerozhodol.

Zdroje: https://riag.ri.gov/press-releases/attorney-general-neronha-bipartisan-coalition-sue-ai-companies-seeking-independent, https://techcrunch.com/2026/12/16/former-ai-researchers-allege-openai-and-anthropic-bent-safety-standards-to-stay-competitive/

**FTC navrhuje urovnanie za miliardu dolárov pre prístup detí ku Gemini.** FTC tvrdí, že Google deťom mladším ako 13 rokov zapol chat a funkcie vyhľadávania bez primeraného oznámenia a súhlasu rodičov. Navrhované opatrenie vyžaduje rodičovské ovládanie, možnosť vyhľadávania bez chatu Gemini a vymazanie údajov pri chýbajúcom súhlase. Komisia hlasovala 2 : 0. Opatrenie musí schváliť súd.

Zdroje: https://www.ftc.gov/news-events/news/press-releases/2026/12/ftc-will-require-google-pay-record-1-billion-settle-charges-it-violated-childrens-privacy-law, https://news.ycombinator.com/item?id=50921426

**Bezpečnostné tímy uvádzajú čoraz kratší čas na reakciu po zverejnení chýb.** Predstaviteľka Airbusu napočítala do augusta 65 zraniteľností s najvyššou prioritou oproti desiatim za celý rok 2025. Spôsoby objavenia nerozlíšila. Správy o incidentoch s VMware vCenter a FortiWeb opisujú zneužívanie po vydaní opráv. Pri FortiWeb výskumníci zaznamenali aktivitu šesť dní po upozornení. Úloha AI pri jednotlivých incidentoch zostáva neistá.

Zdroje: https://www.theregister.com/cyber-crime/2026/12/16/airbuss-all-hands-bug-alarms-go-off-65-times-as-ai-flaw-finding-goes-into-overdrive/5316379, https://www.bleepingcomputer.com/news/security/cisa-vmware-auth-bypass-flaw-now-exploited-in-ransomware-attacks/, https://www.theregister.com/security/2026/12/15/critical-vmware-vcenter-auth-bypass-bug-exploited-to-hijack-sso-directory-and-steal-secrets/5316858, https://www.theregister.com/security/2026/12/16/critical-fortinet-authentication-bypass-flaw-under-attack/5317115

**Americkí zákonodarcovia navrhujú zdaniť elektrinu veľkých dátových centier pre AI.** Návrh počíta s desiatimi centmi za kWh pri špičkovom odbere 20 až 500 MW a dvadsiatimi centmi nad 500 MW. Výnimku majú vládne a výlučne univerzitné zariadenia. Predkladatelia očakávajú za desať rokov vyše 440 miliárd dolárov. Ide o ich odhad k predloženému návrhu. Zdroj: https://www.theregister.com/on-prem/2026/12/16/democrats-want-ai-datacenters-to-pay-for-their-power-habit/5317077

**Výrobcovia hardvéru zverejnili dve rôzne miery kapacity pri prevádzke modelov.** Hygon pri kvapalinou chladenom S4000 uvádza 288 GB HBM3E a priepustnosť 7,2 TB/s. Porovnania zostáv predpokladajú ideálne podmienky. Gimlet Labs uvádza vyše 1 600 tokenov za sekundu pri modeli s 816 miliardami parametrov po rozdelení spracovania vstupu a dekódovania medzi NVIDIA a Cerebras. Pri neverejnej skúšobnej prevádzke chýba porovnanie s čisto grafickou zostavou, cena aj odozva.

Zdroje: https://www.tomshardware.com/tech-industry/artificial-intelligence/hygon-unveils-290-billion-transistor-ai-accelerator-claims-up-to-70-percent-of-the-performance-of-gb300-at-the-cost-of-efficiency-nvidia-retains-6-49x-performance-per-watt-lead-in-fp4-operations, https://www.theregister.com/systems/2026/12/16/gimlet-labs-serves-up-nvidia-gpus-on-cerebras-dinner-plate-sized-chips-for-super-fast-inference/5316845

**Výrobcovia čipov oznámili nové záväzky v americkej výrobe.** Texaský projekt TSMC má hodnotu približne 22,6 miliardy dolárov a v prvej fáze má vytvoriť 2 099 miest, zatiaľ bez termínu výroby. Plán Samsungu v Taylore stúpol z 37 miliárd až na 133 miliárd dolárov. Apple prisľúbil od roku 2028 nákup pamätí Micron vyrobených v USA za 8,5 miliardy dolárov. Čísla vyjadrujú záväzky, kapacita ešte nie je v prevádzke. Zdroj: https://www.theregister.com/public-sector/2026/12/16/merry-chipmas-tsmc-samsung-micron-cap-off-banner-year-with-massive-us-investments/5317155

**Šéf Nvidie vystúpil na neverejnom rokovaní Snemovne reprezentantov.** Podľa medializovaných informácií Jensen Huang vystúpil pred zákonodarcami 16. decembra po tom, čo federálna prokuratúra obvinila troch mužov pre údajné presmerovanie serverového vybavenia za približne 2,5 miliardy dolárov. NVIDIA uvádza, že spolupracuje. Vina nebola preukázaná a z neverejného rokovania nie je k dispozícii verejná výpoveď. Zdroj: https://techcrunch.com/2026/12/16/nvidia-ceo-jensen-huangs-affair-with-alleged-chinese-spy-a-timeline/

## Biznis v skratke

**Cyera získala miliardu dolárov pri uvádzanej hodnote firmy 20 miliárd.** Firma predáva nástroje na sledovanie a schvaľovanie krokov agentov. V júni mala hodnotu 12 miliárd dolárov. Údaje nesprevádzali tržby ani počet zákazníkov. Zdroje: https://techcrunch.com/2026/12/16/cyera-a-cybersecurity-startup-focused-on-agent-safety-raises-1b/, https://techcrunch.com/2026/12/16/cognition-acquires-zellic-its-second-cyber-acquisition-in-as-many-months/
