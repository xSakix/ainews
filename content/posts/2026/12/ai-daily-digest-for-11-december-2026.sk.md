+++
title = "Denný prehľad AI – 11. decembra 2026"
description = "Adobe po roku rastu očakáva stagnáciu tržieb z predplatného tvorivých aplikácií. Google uviedol dva modely na prepis reči a Ai2 predstavil pripravovaný model Olmo."
tags = ["business", "models", "agents", "research"]
date = 2026-12-11T04:05:55+01:00
draft = false
slug = "denny-prehlad-ai-11-decembra-2026"
+++

## Hlavné správy

**Adobe očakáva stagnáciu tržieb z predplatného tvorivých aplikácií.**

Predplatné produktov divízie Creativity, kam patria Photoshop aj Premiere Pro, prinieslo Adobe vo fiškálnom roku 2026 tržby 11,89 miliardy dolárov. Medziročne stúpli o 9 %. Vo štvrtok vedenie pri predstavovaní výsledkov uviedlo, že vo fiškálnom roku 2027 očakáva zhruba rovnakú sumu. V poslednom štvrťroku tržby ešte rástli o 6 %.

Bezplatné produkty firmy využíva mesačne 140 miliónov ľudí, o 70 % viac než pred rokom. Otázkou zostáva, koľkí prejdú na platenú verziu. Podľa Adobe sa tržby z ponuky s AI viac než strojnásobili a prekročili 450 miliónov dolárov. Prevádzka týchto funkcií však niečo stojí. Vedenie odhaduje, že vyššie náklady na cloud a výpočty modelov znížia hrubú maržu asi o jeden percentuálny bod.

Zdroje: https://www.sec.gov/Archives/edgar/data/0000796343/000079634326000177/adbeex991q426.htm, https://www.fool.com/earnings/call-transcripts/2026/12/10/adobe-adbe-q4-2026-earnings-call-transcript/

**Účastníci rozhovorov s Anthropicom častejšie opisovali prínos AI pre seba než pre iných.**

Anthropic v októbri oslovil 490 074 ľudí. Spomedzi tých, ktorí opísali vplyv AI na vlastnú ekonomickú situáciu, uviedlo 76 %, že im pomohla. Keď hovorili o niekom inom, vo viac ako štyroch z piatich príbehov opisovali zhoršenie situácie.

Každý údaj má iný základ. Jeden človek môže hovoriť o viacerých známych a na výrazný neúspech si možno spomenie skôr než na všedný pracovný deň. Ľudia z umenia, dizajnu a médií uvádzali vlastnú ujmu dvakrát častejšie než ostatní. Účasť bola dobrovoľná. Z výsledkov sa nedá určiť, koľkým pracujúcim v celej populácii príjem stúpol alebo klesol.

Zdroj: https://institute.anthropic.com/your-thoughts-on-ai

**Google vydal osobitné modely na prepis hovorov a nahrávok.**

Gemini Transcribe Live 1 priebežne prepisuje reč v 88 jazykoch. Google ho prispôsobil aj zvuku so vzorkovacou frekvenciou 8 kHz, ktorá je bežná pri telefonovaní. Druhý model, Gemini Transcribe 1, prijíma až osemhodinové nahrávky v 93 jazykoch a ku každému slovu priradí časový údaj.

Obom modelom možno zadať až 1 000 výrazov. Zákaznícka podpora im tak môže poskytnúť názvy výrobkov, o ktorých volajúci zvyknú hovoriť. Google cituje z meraní Artificial Analysis chybovosť slov 2,6 % pri živom prepise a 2,2 % pri nahrávkach. Testy prebiehali za rozdielnych podmienok. Ceny ani limity požiadaviek firma v oznámení neuviedla.

Zdroj: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/

**Ai2 predtrénoval nový model Olmo na 14 biliónoch tokenov za 17,8 dňa.**

Allen Institute for AI použil 3 072 čipov TPU v4 v Google Cloud. Model má 72,6 miliardy parametrov, z ktorých pri každom tokene využíva 4,1 miliardy. Klasickú plnú pozornosť nad celou postupnosťou používa iba každá ôsma vrstva.

Podľa Ai2 sa predbežné výsledky vyrovnajú modelu Olmo 3 32B alebo ho prekonajú pri zhruba o 70 % menšom objeme výpočtov počas tréningu. Podrobností o testoch je málo a ďalšia fáza tréningu sa ešte len začala. Výskumníci v nekomerčných projektoch môžu požiadať o prístup k priebežným verziám. Váhy, kód a tréningové dáta plánuje Ai2 zverejniť začiatkom roka 2027. Vtedy si budú môcť porovnanie preveriť aj iné tímy.

Zdroje: https://allenai.org/blog/google-cloud-neurips, https://huggingface.co/blog/allenai/google-cloud-neurips

**DiffCI odporučil pri 58 % zmien spustiť všetky testy.**

Programovací agent môže otestovať upravenú funkciu a prehliadnuť chybu v balíku, ktorý ju volá. DiffCI Core pred odoslaním kódu preskúma zmenu, graf závislostí aj nastavenia priebežnej integrácie a navrhne, ktoré testy spustiť. Niekedy odporučí celú súpravu.

Keď autori zopakovali staršie behy a nástroj dokázal výber zúžiť, stačilo mu 2,2 % testovacích súborov a čas testovania klesol o 93 %. Pri žiadnej zo zmien v tejto skupine však testy nezlyhali. Z merania času sa preto nedá určiť, ako spoľahlivo výber odhalí nové chyby. Pri samostatnej kontrole vlastného projektu autori zistili, že zo 142 rozhodnutí vynechať testy jedno zakrylo zlyhanie. Otvorený nástroj dáva odporúčanie, o ktorom rozhoduje tím.

Zdroj: https://github.com/DiffCI/core

**Podľa Epoch sa do gigabajtu pamäte na vrstvu zmestí každý rok 2,3-krát viac tokenov.**

Jason Li preskúmal konfiguračné súbory 79 modelov s verejne dostupnými váhami, ktoré vyšli od júla 2023. Vypočítal, koľko pamäte potrebuje každá vrstva na uchovanie informácií o predošlých tokenoch. Deväťdesiatpercentný interval odhadu ročného rastu kapacity, ktorý Epoch získal opakovaným výberom zo vzorky, siahal od 1,9- po 2,7-násobok.

Výpočet predpokladá osembitovú vyrovnávaciu pamäť. Server potrebuje miesto aj na váhy a priebežné výpočty. Modely sa navyše líšia počtom vrstiev. Pri konkrétnom počítači sa preto nedá každý rok jednoducho vynásobiť využiteľná dĺžka kontextu číslom 2,3. Odhad opisuje iba jednu zložku nákladov na uchovanie dlhého rozhovoru.

Zdroj: https://epoch.ai/data-insights/context-cache-efficiency-open-models

## Nové modely a vydania

**Zyphra skúša model, ktorý v jednom kroku navrhuje aj kontroluje kód.**

ZAYA1.5-8B-Diffusion prijal v priemere 2,2 zo siedmich navrhnutých tokenov na krok. Pri 478 zadaniach firmy kleslo zrýchlenie generovania vo formáte FP8 z 2,1-násobku na 1,4-násobok pri 128 súbežných požiadavkách. Váhy sú dostupné pod licenciou Apache 2.0, úplná správa sa pripravuje.

Zdroje: https://www.zyphra.com/our-work/zaya1.5-8b-diffusion, https://news.ycombinator.com/item?id=50843159

**Qwen zverejnil váhy modelu na tvorbu vektorovej grafiky.**

Qwen-SVG vytvára kresby zapísané v kóde SVG. Používatelia Hacker News porovnávali výstupy so všeobecnými modelmi Qwen na jednotlivých príkladoch bez kontrolovaného experimentu.

Zdroje: https://news.ycombinator.com/item?id=50837516, https://github.com/QwenLM/Qwen-SVG

**Dva projekty zverejnili váhy rečových modelov na lokálne použitie.**

Modely LongCat-AudioDiT2 od Meituanu s licenciou MIT vytvárajú čínsku a anglickú reč pri 24 kHz. TranscribePsy2 od QVAC s licenciou Apache rozpoznáva s 627 miliónmi parametrov 25 európskych jazykov a s 254 miliónmi osem.

Zdroje: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B, https://huggingface.co/blog/qvac/transcribepsy2

**NVIDIA uvádza 72 súborov dát pre sedem modelov Nemotron.**

Katalóg pokrýva predtrénovanie aj neskoršie fázy, ktoré formujú odpovede. Podľa NVIDIE pochádzalo z Nemotron-CC 9,1 bilióna tokenov z celkových približne 20 biliónov v tréningovej zmesi pre Ultra.

Zdroj: https://huggingface.co/blog/nvidia/open-data-behind-nemotron-models

**Claude Code obnoví prerušenú prácu a Codex vyhľadá doplnky.**

Claude Code 2.1.345 dokáže obnoviť postup bez opakovania hotových úloh agentov. Codex 0.177.0 umožňuje v cloude vyhľadávať nainštalované doplnky a prepínať medzi rozhovormi a úlohami.

Zdroje: https://github.com/anthropics/claude-code/releases, https://github.com/openai/codex/releases

**llama.cpp pridal podporu pre DSpark.**

Zostavenie b13145 mení aj spracovanie zadaní pri architektúre DeepSeek41. Poznámky k vydaniu opisujú optimalizáciu, no nepreukazujú zrýchlenie na každom zariadení.

Zdroj: https://github.com/ggml-org/llama.cpp/releases

## Výskum

**Dve štúdie ukazujú, že testy môžu preceňovať mieru zabúdania modelov.**

Agent obnovil vymyslené fakty v desiatich z 13 upravených verzií malých modelov. Iný tím pri teste TOFU zistil, že model pri kontrole všetkých 20 autorov neuspel, no pri skúšaní dvojíc prešiel v 189 zo 190 prípadov. Obe práce používajú kontrolované súbory dát.

Zdroje: https://arxiv.org/abs/2612.15395, https://arxiv.org/abs/2612.14433

**Model môže mať vnútorne zachytený správny záver a odpovedať inak.**

V teste ToMA modely niekedy správne odhadli presvedčenie iného človeka, no konali v rozpore s odhadom. V Corr2Cause dosiahol klasifikátor z vnútorného stavu modelu Llama vyváženú presnosť 91,2 %, kým model vždy odpovedal záporne. Samotný klasifikátor sa učil na 4 000 príkladoch.

Zdroje: https://arxiv.org/abs/2612.14374, https://arxiv.org/abs/2612.13667

**Pri číslach sa modely podobajú ľuďom, v slovnej hre sa líšia.**

Pythia-12B zopakoval vzory vo frekvencii čísel z tréningových textov. V hre As One sa dvojice modelov zvyčajne zhodli na slove za dve až tri kolá, ľudia asi za osem. Ani jeden výsledok nedokazuje rovnaký spôsob myslenia.

Zdroje: https://arxiv.org/abs/2612.13889, https://arxiv.org/abs/2612.15785

**Jazyk mení to, čo hodnotiteľ dokáže zachytiť.**

Podľa jedného preprintu si postup v thajčine a telugčine vyžaduje menej tokenov, než by sa čakalo podľa jednoduchého prepočtu. V druhom zachytila kontrola 85 až 89 % škodlivých požiadaviek v angličtine a 45 až 60 % v jazyku kinyarwanda. V samostatnej štúdii 17 modelov súvisel väčší objem výpočtov spoľahlivejšie s presnosťou než s úprimnosťou.

Zdroje: https://arxiv.org/abs/2612.13913, https://arxiv.org/abs/2612.15628, https://arxiv.org/abs/2612.15899

**Dva tímy uvádzajú zrýchlenie v úzko vymedzených podmienkach.**

Najviac 20 agentov vytvorilo za 49 hodín program na molekulárne simulácie. Pri vybraných bielkovinách bol 3,8- až 4,4-krát rýchlejší než OpenMM. Dve skoršie verzie prešli len vďaka slabým testom. Strata v inom pokuse spustila 188 GB model na jedinom počítači so 128 GB pamäte rýchlosťou 30 tokenov za sekundu. Časť expertov načítavala z disku.

Zdroje: https://arxiv.org/abs/2612.15283, https://arxiv.org/abs/2612.15161

**Výskumníci skúmajú, čo sa pri opakovaných krokoch zachová.**

Nástroje na úpravu vyhľadávacích agentov dosahovali v jednotlivých generáciách nerovnomerné zlepšenia. LiTe skrátil počet vnútorných krokov v priemere o 30 %. Autori CarryKV skúmali na 120 dvojiciach umelých rozhovorov, či uchovanie medzivýsledkov zachová informáciu o tom, kto čo urobil.

Zdroje: https://arxiv.org/abs/2612.14010, https://arxiv.org/abs/2612.12902, https://arxiv.org/abs/2612.15230, https://arxiv.org/abs/2612.12575, https://arxiv.org/abs/2612.12618

**Štúdie robotov odlišujú predpovedanie pohybu od jeho vykonania.**

Pri priebežnom učení vzrástla chyba vykonávania akcií až 35-násobne, no dekodér predpovedaných budúcich stavov sa zhoršil najviac 2,1-násobne. Metóda EDIT v inom pokuse upravovala riadenie robota počas prevádzky, aby vyrovnala zhoršenie funkcie snímačov či pohonov.

Zdroje: https://arxiv.org/abs/2612.13298, https://arxiv.org/abs/2612.14417, https://arxiv.org/abs/2612.13645

**Druhý prechod cez 22 vrstiev sa vyrovnal väčšiemu rozšíreniu modelu.**

V modeli so 700 miliardami parametrov pribudlo vďaka slučke 0,74 % parametrov. V troch testoch agentov sa výsledok vyrovnal návrhu s 38 % parametrov navyše. Z porovnania týchto úloh nevyplývajú rovnaké prevádzkové náklady.

Zdroj: https://arxiv.org/abs/2612.13385

**Analytickí agenti hlásili vzory v 18 z 28 súborov, ktoré žiadne neobsahovali.**

Pokyn pracovať ako štatistik aj priebežný zoznam hypotéz odstránili falošné nálezy vo všetkých 28 skúškach. So zoznamom agenti odhalili 55,6 % vložených signálov, so samotným pokynom 13,9 %. Výskumníci používali umelé databázy.

Zdroj: https://arxiv.org/abs/2612.15333

**Tri práce skúmajú, čo zachytáva skóre v testoch.**

Deväť obrazových modelov uprednostnilo západné vyobrazenia v 85 % porovnaní aj pri rovnakej perspektíve. Analýza 5 152 úloh v rozhraniach ukázala, že si len zriedka treba pamätať pixely. V AfroBench znížila kombinácia viacerých ukazovateľov istoty chybu podľa Brierovho skóre oproti sebahodnoteniu o 60,3 až 92,2 %.

Zdroje: https://arxiv.org/abs/2612.15029, https://arxiv.org/abs/2612.16433, https://arxiv.org/abs/2612.12449

**OpenAI skúša rekonštrukciu štruktúry molekúl.**

Podľa OpenAI sa rozlíšenie pri troch štandardných vzorkách líšilo od uložených hodnôt najviac o 0,1 angströmu. Firma vytvorila test so 100 úlohami spolu s Ligo Biosciences a skúšala v ňom vlastný model GPT-6.2 Astra.

Zdroj: https://openai.com/index/reconstructing-molecular-structures-with-ai/

## Ekonomika a práca

**Ekonómovia Anthropicu modelujú, ako by AI mohla zrýchliť výskum.**

Autori odhadujú, že AI už možno zdvojnásobuje tempo zlepšovania modelov v Anthropicu. Ich výhľad do roku 2028 závisí od rýchlosti automatizácie výskumných úloh aj od toho, ako postup spomalia zostávajúce práce.

Zdroj: https://www.anthropic.com/research/acceleration-in-ai-capabilities

**Spotify ruší približne 400 miest napriek rastu tržieb.**

Podľa Fortune sa škrty týkajú 5 % zamestnancov a v roku 2027 môžu zasiahnuť ďalších 250 miest. Štvrťročné tržby stúpli o 16 % na 4,97 miliardy eur. Vedenie v správe zamestnancom prepúšťanie výslovne nespojilo s AI.

Zdroj: https://fortune.com/2026/12/10/spotify-is-laying-off-5-of-its-staff-and-another-250-jobs-could-go-in-2027-as-its-co-ceos-confront-the-industrys-biggest-shift-since-piracy/

**Nscale pozastavila projekt v Západnej Virgínii.**

Médiá pripisujú prestávku pri výstavbe dátového centra pre Anthropic problémom s financovaním. Podľa TechCrunch môže trvať až do roku 2027 a správna rada zvažuje predaj. Zatiaľ o ňom nerozhodla.

Zdroje: https://hnonline.sk/finweb/zahranicna-ekonomika/96317953-britska-firma-nscale-pozastavuje-vystavbu-datoveho-centra-pre-anthropic-dovodom-su-problemy-s-financovanim, https://techcrunch.com/2026/12/10/nscales-anthropic-data-center-on-hold-as-nvidias-austerity-bites/

**Broadcom hlási štvrťročné tržby z čipov pre AI vo výške 22,3 miliardy dolárov.**

Podľa firmy medziročne stúpli o 245 %. Odhad 125 miliárd dolárov na ďalší fiškálny rok zahŕňa produkty pre AI a závisí od budúcich objednávok.

Zdroj: https://www.theregister.com/systems/2026/12/10/broadcom-thinks-ai-labs-cant-afford-to-run-gpus-because-custom-chips-are-more-efficient/5315779

**NVIDIA priznala nedostatky vo finančnej kontrole.**

V podaní z 9. decembra firma opisuje aj predvolanie od veľkej poroty v súvislosti s Megaspeed. Žiadosť o dokumenty potvrdzuje vyšetrovanie, jeho výsledok zostáva otvorený.

Zdroj: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm

## Čo ľudia tvoria

**Dva nástroje pristupujú k pamäti agentov rozdielne.**

Cocomem cez SQLite vyhľadáva v pôvodných záznamoch piatich programovacích nástrojov. Hindsight 1.3.2 vyberá fakty a spája vyhľadávanie podľa významu, slov, vzťahov a času. Pribudla podpora Pydantic AI 2.x.

Zdroje: https://github.com/cocoindex-io/cocomem, https://github.com/hindsightai/hindsight

**RuleCheck skúša pokyny a context-mode obmedzuje objem výstupov nástrojov.**

RuleCheck porovnáva behy Claude Code s pravidlami projektu a bez nich. Context-mode ukladá celé výsledky do lokálneho indexu, z ktorého si agent vyberá kratšie pasáže.

Zdroje: https://github.com/moelsaka01/rulecheck, https://github.com/mksglu/context-mode

**Aplikácie pre osobné počítače rozširujú ponuku miestnych modelov.**

Locally Uncensored 3.1.6 pridal Qwen4-35B-A3B. KrewBot v systéme macOS ukladá pamäť vo formáte Markdown a vie pripravovať e-maily pre viacero služieb.

Zdroje: https://github.com/PurpleDoubleD/locally-uncensored, https://github.com/krewbot-organization/LocalMuse

**Archify kreslí systémy a a2a-gateway prepája agentov.**

Archify 3.3.5 pred vytvorením samostatného diagramu v HTML skontroluje štruktúrované dáta. Brána v Ruste zabezpečuje vyhľadanie agentov a osobitné limity pre klientov protokolu Agent2Agent 1.0.

Zdroje: https://github.com/tt-a1i/archify, https://github.com/csa7mdm/a2a-gateway

**Dva projekty v Ruste prinášajú agentov do editorov a terminálov.**

GoshCoder dokáže prideliť úlohy ďalším nainštalovaným programovacím agentom. Romacs 0.1.0 uchováva obsah editora v Ruste a náročný kód v Lispe presúva do samostatných procesov.

Zdroje: https://github.com/goshitsarch-eng/GoshCoder, https://thanosapollo.org/posts/romacs-intro/

**Dotdot dáva staršiemu Echo Dot novú úlohu.** Zariadenie druhej generácie môže slúžiť ako hlasový terminál pripojený k počítaču s Linuxom. Na ňom môže bežať lokálny hlasový systém alebo hlasový režim ChatGPT. Zdroj: https://github.com/buddyh/dotdot

## Stojí za prečítanie

**Vývojár objavil na stránkach úloh GitLabu skryté pokyny pre agentov.**

Mubelotix vystopoval text k verzii GitLab 19.2 a našiel ho aj na viacerých nezávisle prevádzkovaných stránkach. GitLab uznal, že formulácia propagujúca jeho príkazový nástroj bola príliš dôrazná, a navrhol úpravu.

Zdroje: https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/, https://news.ycombinator.com/item?id=50843712

**Dva testy platformy Rubin merajú rozličné zrýchlenia.**

Podľa spoločností Meta a NVIDIA úpravy softvéru zdvojnásobili priepustnosť tréningu na staršej platforme a nový hardvér ju zdvojnásobil znova. Samostatný test vLLM uvádza pri obsluhe modelu s 2,78 bilióna parametrov na záznamoch práce agentov až 8,08-násobnú priepustnosť na GPU.

Zdroje: https://pytorch.org/blog/meta-and-nvidia-accelerate-a-muse-spark-open-pretraining-workload-4x-on-vera-rubin-nvl72-with-torchtitan/, https://vllm.ai/blog/2026-12-10-kimi-k31-pro-vera-rubin

**Výskumníci zverejnili jednotlivé behy bezpečnostných skúšok.**

Hugging Face a EvalEval sprístupnili 16 z 19 testov štúdie EÚ. Pri automatizovanom pokuse vzrástlo skóre F1 pri odhaľovaní problémov z 0,6 na 63,2, na neznámych úlohách bol prínos menší. Latent Space osobitne vyskúšal tri modely na 1 135 volaniach nástrojov.

Zdroje: https://huggingface.co/blog/evaleval-eu-ai-office, https://www.lesswrong.com/posts/StkNQJqrpQjzswHE2/automated-monitor-researcher-1, https://latent.space/p/decision-models-security/

**Esej skúma, čo chýba pokusom s umelými dátami.** Autori porovnávajú približne 13 vlastností prirodzených údajov vrátane miestnych väzieb a skladania celkov z častí so vzormi, ktoré zachovávajú umelé príklady. Zdroj: https://www.lesswrong.com/posts/BXLhEvq9cnQQLCN3M/interpretability-needs-a-model-of-natural-data-structure

**Eugene Spafford spája nové hlásenia chýb so starými rozhodnutiami pri vývoji.**

Profesor z Purdue tvrdí, že kontroly pomocou AI odhaľujú desaťročia odkladaných opráv. Čitatelia diskutujú, ako majú správcovia projektov zvládnuť prílev hlásení.

Zdroje: https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf, https://news.ycombinator.com/item?id=50842801

**Vývojár pre iOS sa pýta, čo agent potrebuje od aplikácie.** Sam Henri Gold pri úvahe o dosahu navrhovaných zmien na vývojárov vychádza z práce s App Intents pre denník The New York Times v roku 2024. Zdroj: https://samhenri.gold/blog/20261209-rebuild-what-exactly/

**Cloudflare zverejnil svoj postup kontroly kódu.** Skripty prácu rozdelia a výsledky spoja. Kontrolóri s prístupom na čítanie prejdú každú časť dvakrát. Ďalšia kontrola sleduje súvislosti medzi súbormi. Zdroje: https://blog.cloudflare.com/new-security-audit-skill/, https://github.com/cloudflare/security-audit-skill

## Hacker News

**Vývojári sa nezhodujú v meraní produktivity.**

Jedna poradenská firma uvádza vyše desaťnásobný objem práce. Druhá diskusia skúma, či automatické testy môžu prevziať časť kontroly návrhov zmien. Príklady pochádzajú od jednotlivých tímov.

Zdroje: https://news.ycombinator.com/item?id=50835699, https://news.ycombinator.com/item?id=50780860

**Čitatelia rozoberajú americký návrh zákona SAFE AI Act.** Návrh v Snemovni reprezentantov by zaviedol povinné oznámenie a testovanie pred nasadením aj novú zodpovednosť vývojárov. Diskusia sa týka pripravovanej legislatívy. Zdroje: https://news.ycombinator.com/item?id=50833479, https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf

**Inžinier Googlu vysvetľuje svoj odchod.** Jeff Klingner po 14 rokoch v Googli uvádza obavy z vojenského využitia AI a zo systémov, ktoré samy seba zdokonaľujú. Opisuje vlastné dôvody odchodu. Zdroje: https://news.ycombinator.com/item?id=50839045, https://whyileftgoogle.ai/

**Open Executive ponúka prevádzku za 100 dolárov mesačne.** Čitatelia sa pýtajú, ktoré manažérske rozhodnutia má firma zveriť agentovi. Projekt sprístupňuje aj zdrojový kód. Zdroje: https://news.ycombinator.com/item?id=50780803, https://openexecutive.ai

## YouTube

**AI Engineer prináša dve prednášky o kontrole kódu.**

Philipp Schmid z Google DeepMind zostavil nástroj na kontrolu zmien s oddelenými prihlasovacími údajmi. Andrew Finch zo Sonaru rozoberá kontroly po nasadení. Opisy prednášok neporovnávajú chybovosť.

Zdroje: https://www.youtube.com/watch?v=8y9S9nh60zQ, https://www.youtube.com/watch?v=c3Zw3I_aowU

**Dvaja zakladatelia hovoria o zmenách vo vývoji softvéru.**

Fabian Hedin z Lovable v relácii Latent Space vysvetľuje, ako jeho tím vyberá spomedzi súbežných pokusov. Scott Wu z Cognition v No Priors odhaduje budúcnosť pracovných miest vývojárov. Obaja hovoria o vlastnom odvetví.

Zdroje: https://www.youtube.com/watch?v=BSh9_j5MtOA, https://www.youtube.com/watch?v=NDv2pe5dN9w

**Stanford spája techniky učenia s otázkami autorského práva.**

Cynthia Bailey v dvoch prednáškach kurzu CS193T skúma, ako si študenti môžu s AI precvičovať náročné zručnosti a ako sa na tréningové dáta vzťahuje americké autorské právo.

Zdroje: https://www.youtube.com/watch?v=RMt6D0oxBDg, https://www.youtube.com/watch?v=QCv-HMzsJ9U

**Oxfordskí výskumníci uvádzajú viac chýb pri priateľských četbotoch.** Klip Oxford Internet Institute opisuje 400 000 odpovedí a až o 30 % viac chýb. Stručný opis neposkytuje dosť podrobností na nezávislé overenie najvyššej hodnoty. Zdroj: https://www.youtube.com/watch?v=4LXsmDZpUjQ

**Nemecké video rozoberá prechod na nové štandardy šifrovania.** Malte Kirchner v relácii c’t 3003 skúma spoločnú výzvu na urýchlenie prechodu. Opis necháva tvrdenie o RSA otvorené. Zdroj: https://www.youtube.com/watch?v=eOL8i1YAMoM

## Stručne

**Anthropic upravil hodnotenie rizík a britskí výskumníci zverejnili návrh odporúčaní.**

Anthropic hodnotí riziko automatizovaného výskumu AI ako neisté a riziko katastrofálneho odklonu od ľudských cieľov ako nízke. Zmenu pripisuje rastúcim schopnostiam modelov. Britský AI Security Institute predložil na diskusiu tri návrhy.

Zdroje: https://www.anthropic.com/news/risk-report-updates, https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices

**TensorFlow od verzie 2.22 prechádza do režimu údržby.** Podľa The Register plánuje Google opravy kritických chýb a aktualizácie závislostí. Dátum ukončenia podpory neoznámil. Zdroj: https://www.theregister.com/ai-and-ml/2026/12/10/pour-one-out-for-tensorflow-as-google-stops-working-on-its-groundbreaking-ml-library/5315937

**O projektoch dátových centier rozhodujú samosprávy aj možnosti elektrickej siete.**

Podľa Tom’s Hardware dopadlo hlasovanie o územnom pláne pre navrhovaný areál s výkonom 6 GW v Arizone pomerom 7 ku 2. Data Center Dynamics uvádza, že v Británii čakajú na pripojenie projekty so 75,8 GW a vo výstavbe je 1,7 GW. Čísla pochádzajú zo súhrnov v titulkoch a opisujú rôzne fázy.

Zdroje: https://www.tomshardware.com/tech-industry/data-centers/spacex-wins-vote-for-controversial-usd50-billion-6-gigawatt-colossus-3-ai-data-center-in-arizona-despite-huge-public-opposition-residents-boo-approval-after-nearly-10-hour-hearing-which-saw-concerns-raised-over-water-power-and-wildlife, https://www.datacenterdynamics.com/en/news/ofgem-uk-data-center-queue-totals-758gw-with-only-17gw-under-construction/

## Čo sledovať

Ai2 plánuje začiatkom roka 2027 zverejniť váhy, dáta aj kód nového modelu Olmo.
