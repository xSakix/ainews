+++
title = "Denný prehľad AI – 16. decembra 2026"
description = "Anthropic zaznamenal prehlbujúci sa rozdiel v produktivite amerických odvetví, GitHub mení cenu kontroly kódu a Google umožňuje hudobníkom upraviť jednotlivé časti skladby."
tags = ["research", "tools", "models", "projects"]
date = 2026-12-16T04:26:15+01:00
draft = false
slug = "denny-prehlad-ai-16-decembra-2026"
+++

## Hlavné správy

**V odvetviach najviac vystavených vplyvu AI sa rast produktivity zrýchlil o šesť bodov viac.**

Podľa porovnania, ktoré Anthropic zverejnil 15. decembra, sa od roku 2025 medziročný rast produktivity práce v štvrtine amerických odvetví najviac vystavených vplyvu AI zrýchlil o šesť percentuálnych bodov viac než v ostatných. Relatívne mzdy ani nezamestnanosť sa porovnateľne nezmenili. Autori nevedia oddeliť vplyv AI od ostatných zmien v týchto odvetviach. Samostatnú skupinu respondentov, ktorí odhadovali prínos pre vlastnú produktivitu, tvoria používatelia Claude.

Autori merali reálnu pridanú hodnotu na odpracovanú hodinu v 63 amerických odvetviach do druhého štvrťroka 2026. Nedávny rast porovnali s vývojom každého odvetvia v rokoch 2020 až 2024. Medzi najviac vystavené patrili banky, spracovanie dát a softvér. Keď autori zvolili skorší začiatok porovnania, odchýlka od trendu bola menšia.

Zdroj: https://www.anthropic.com/research/economic-index-december-2026-report

**GitHub na 17 dní zlacnil automatické kontroly kódu v režime Adaptive. V januári zmení predvolené nastavenie.**

Podľa GitHubu stoja automatické kontroly odoslané v režime Adaptive od 15. do 31. decembra podľa tichomorského času o 30 % menej. Adaptive vyberá medzi úrovňami Lite, Balanced a Max do limitu správcu. GitHub odhaduje priemernú spotrebu kreditov na kontrolu v hodnote 0,25, 1,50 a 10 dolárov podľa úrovne. Výber úrovne tak zaváži viac než dočasná zľava. Ručné kontroly ani kontroly s pevnou úrovňou do nej nespadajú. Dňa 14. januára nahradí Adaptive predvolenú úroveň Balanced tam, kde ju neprebíja iné nastavenie.

Zľava sa končí 31. decembra o 23.59 tichomorského času. Pri každej kontrole vidno, akú úroveň Copilot vybral. Tímy, ktoré chcú po 14. januári zostať pri Balanced, si túto úroveň môžu výslovne nastaviť. Nastavenia uložené počas skúšobnej prevádzky teraz môžu platiť aj v organizáciách, ktoré skúšobné funkcie vypli.

Zdroj: https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/

**Google DeepMind vydal Lyriu 4 na úpravu existujúcich nahrávok.**

Hudobníci môžu vo Flow Music zmeniť part jedného nástroja alebo preložiť text a zachovať pôvodnú melódiu. Google uvádza vzorkovaciu frekvenciu 48 kHz a dĺžku skladby od 45 sekúnd do približne piatich minút. Rozhranie Gemini API zatiaľ prijíma inštrumentálne nahrávky, spev má pribudnúť neskôr. Skúšobná verzia v aplikácii Gemini je dostupná vybraným predplatiteľom Ultra a spočiatku neumožňuje úpravy.

Zmena sa začína ešte pred prvým tónom. Podľa Googlu model zostaví časový plán nástrojov, tempa, textu a prechodov pre každú časť. V príklade mapuje 48-sekundovú skladbu v tempe 92 úderov za minútu. Hudobník, ktorý chce zmeniť refrén, môže model nasmerovať na toto miesto a zvyšok nahrávky ponechať.

Zdroj: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/

**OpenAI ukončila samoobslužné dolaďovanie modelov.**

Po 15. decembri už nemožno zadávať nové tréningové úlohy ani cez API či ovládací panel prezerať ich históriu. Pôvodný termín bol 6. januára 2027. Aplikácie môžu existujúce doladené modely naďalej volať pod ich identifikátorom až do vypnutia príslušného základného modelu. V máji OpenAI obmedzila prístup novým zákazníkom a v júli neaktívnym.

Zmena oddeľuje prevádzku modelu od uchovávania záznamov o tréningu. Aplikácia môže naďalej používať prispôsobený model, aj keď vývojár príde o prístup k udalostiam a metrikám kontrolných bodov. Vlastníci organizácií cez API už ani neudelia či neodoberú prístup ku kontrolným bodom naprieč projektmi. Už udelené oprávnenia zostávajú v platnosti.

Zdroj: https://developers.openai.com/api/docs/deprecations

**Tri grafické karty obslúžia viac používateľov Qwenu, no jediný rozhovor sa spomalí.**

QEngine 2.4.0 z 15. decembra rozloží jednu kópiu Qwen4-35B-A3B na dve karty a druhú umiestni na tretiu, ak má každá aspoň 22 GB pamäte. Na troch kartách RTX 3090 správcu projektu dosiahlo 16 súbežných požiadaviek s 256-tokenovým vstupom aj odpoveďou spolu 2 123 tokenov za sekundu oproti 1 820 vo verzii 2.3.0. Jediný rozhovor využil iba kópiu na dvoch kartách a spomalil z 551 až 560 na 459 tokenov za sekundu.

Toto rozdelenie má zmysel na zdieľanom počítači. Pri dvoch kópiách modelu môže tretia karta spracúvať ďalšiu dávku požiadaviek. Pri jedinom dlhom interaktívnom rozhovore na ňu niet čo poslať. Celkový výkon teda opisuje server s radom krátkych požiadaviek. Všetky merania prebehli na hardvéri správcu projektu.

Zdroj: https://github.com/bpx03/QEngine/releases/tag/v2.4.0

**V jednom podniku pripadlo 60 % času dodania na integráciu.**

Martin Fowler vo svojich poznámkach zo stretnutia vývojárov v Rišikéši z 15. decembra opisuje šesťročné meranie jedného účastníka vo veľkom podniku. Problémy s integráciou predstavovali 60 % času dodania. Účastníci využívali agentov na získavanie údajov zo starších správ. Keď však nepoznali pôvod údaja, ďalšie systémy sa naň nemohli spoľahnúť. Stretnutie sa riadilo pravidlom Chatham House a údaj pochádza od jediného zamestnávateľa.

Fowler zaznamenal aj skúsenosť účastníka s generálnym riaditeľom, ktorý venoval čas zjednoteniu názvoslovia medzi tímami. Ich systémy sa potom ľahšie prepájali. Agent dokázal zo starej správy získať číslo, no tím, ktorý ho preberal, stále potreboval vedieť, odkiaľ pochádza a čo ním autor myslel.

Zdroj: https://www.martinfowler.com/fragments/2026-12-15.html

## Nové modely a vydania

**Gemini CLI mení predvolené izolované prostredie.** Verzia 0.74.0 dodáva pribalený nástroj pre príkazový riadok na Node 22. Predvolený obraz už neobsahuje globálne príkazy npm a npx, no v prípade potreby ich možno zapnúť. Vydanie tiež časovo obmedzuje vyhľadávanie na webe a po zrušení zastaví opakované pokusy. Google v zozname zmien neuvádza meranie vplyvu na odozvu vyhľadávania.

Zdroj: https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.0

## Výskum

**Hodnotiace modely spoznali sľubné úpravy, pri vykonávaní však neušetrili čas.** Salesforce otestoval dvanásť jazykových modelov na 448 návrhoch zmien kódu pri 62 optimalizačných úlohách. Jedenásť modelov dokázalo už z plánu odhadnúť úspech lepšie než náhoda. Zoradenie piatich alternatív však pri simulácii s nameranými časmi neskrátilo čas na jedno úspešné zlepšenie. Keď dva najlepšie hodnotiace modely aj interný posudzovateľ agenta videli iba úvodný nápad, náskok oboch modelov zmizol.

Zdroj: https://arxiv.org/abs/2612.21234

**Model sa môže poučiť z chybného pokusu bez toho, aby chybu zopakoval.** FLEx porovnáva skóre nasledujúceho tokenu pri zahrnutí neúspešného pokusu do kontextu aj bez neho. V šiestich testoch s ôsmimi modelmi vzrástol podiel problémov vyriešených do ôsmich pokusov o 3,3 percentuálneho bodu oproti nezávislým pokusom a o 11,5 bodu oproti postupným opravám. Metóda vyžaduje prístup ku skóre tokenov a spôsob, ako rozpoznať neúspešný pokus.

Zdroj: https://arxiv.org/abs/2612.21487

**Pamäť polohy pomáha odpovedať na otázky o predmetoch, ktoré už nevidno.** LiveSpace vytvára z videa trvalú priestorovú mapu a pri každej otázke v nej vyhľadáva pozorovania. Oproti priebežne pracujúcemu modelu Qwen3.5-9B autorov sa presnosť zvýšila o 5,5 percentuálneho bodu v UCS-Bench a o 7,9 bodu v OVO-S-Bench. Priemerný čas do úplnej odpovede stúpol z 0,47 na 1,25 sekundy a z 0,35 na 0,98 sekundy.

Zdroj: https://arxiv.org/abs/2612.18693

**LoopServe plánuje prácu pri tvorbe jednotlivých tokenov v modeloch, ktoré opakovane používajú ten istý blok siete.** Pri štyroch takýchto modeloch zvládol dvojnásobný počet požiadaviek za rovnaký čas ako loop-sglang pri rovnakej odozve a rovnakých pravidlách prispôsobovania výpočtu. Porovnanie platí pre architektúry s opakovaním vrstiev a premenlivou hĺbkou výpočtu.

Zdroj: https://arxiv.org/abs/2612.20507

## Ekonomika a práca

**Anthropic bude zverejňovať index využívania každý mesiac.** Dňa 15. decembra firma vydala štandardizované časové rady do októbra. História chatu siaha do apríla 2024 a údaje z vlastného API a Claude Code do apríla 2026. Mesačné údaje budú vychádzať približne so 45-dňovým odstupom. Pri porovnávaní so staršími odhadmi treba zohľadniť zmenu klasifikácie aj to, že merania zachytávajú zákazníkov jediného poskytovateľa.

Zdroj: https://www.anthropic.com/research/economic-index-data-release-december-2026

**Päť modelov už nie je dostupných vo väčšine funkcií Copilota.** GitHub 15. decembra potvrdil, že 14. decembra vo väčšine funkcií Copilota vyradil Fable 5, Haiku 4.5, Gemini 3.8 Flash, Gemini 4 Argon a Grok 4.6. Jednotlivcom s ročným predplatným zostáva Haiku 4.5. Pre Kimi K3 platí samostatný termín 18. decembra. Dostupná náhrada môže závisieť od pravidiel organizácie.

Zdroj: https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/

**Štyri produkty Nvidie podľa zdrojov Reuters už neprúdia k čínskym kupcom.** Dvaja ľudia oboznámení so situáciou agentúre Reuters povedali, že Nvidia pozastavila dodávky štyroch produktov, ktoré americké pravidlá stále povoľujú. Patria medzi ne L20, RTX Pro 5000 a RTX Pro 6000D. Čipy slúžia najmä na prevádzku modelov, niektorí zákazníci na nich trénujú aj menšie modely. Reuters nezistil dôvod ani trvanie prestávky. Nvidia sa bezprostredne nevyjadrila.

Zdroj: https://www.reuters.com/world/china/nvidia-halts-china-shipments-ai-chips-that-comply-with-us-export-rules-sources-2026-12-15/

**Americká vláda podľa správ žiada 50 miliárd dolárov na utajované výpočty pre AI.** Denník Washington Post s odvolaním na dvoch súčasných a dvoch bývalých predstaviteľov USA píše, že vláda žiada približne 50 miliárd dolárov navyše na AI pre ministerstvo obrany. Utajované pracoviská potrebujú oddelené siete aj preverené stavebné tímy. Rozšírenie kapacity to sťaží aj vtedy, ak Kongres peniaze schváli. Ide o správu o žiadosti, bez schválených prostriedkov či verejného rozpisu výdavkov.

Zdroj: https://www.washingtonpost.com/national-security/2026/12/15/boost-ai-capacity-pentagon-requests-50-billion-computing-power/

## Techniky promptovania

**Pred priradením hovoriaceho sa dá nejasný úsek prehrať znova.** Návod OpenAI z 11. decembra ponúka štyri osemminútové ukážky porád z korpusu AMI s ľudskými anotáciami. Ukazuje, ako si vyžiadať časové úseky jednotlivých hovoriacich, zopakovať nejasné miesta a oddelene hodnotiť chyby v slovách a v čase pripísanom hovoriacim. Súbežná reč môže meniť poradie slov a v časovej metrike sa započítava každému aktívnemu hovoriacemu. Kvalitný prepis sám osebe nezaručuje správne priradenie hlasov.

Zdroj: https://developers.openai.com/cookbook/examples/audio/diarization/audio_understanding_diarization

## Čo ľudia tvoria

**Lokálny prehliadač rozlišuje celkový počet účtovaných tokenov a najväčšiu požiadavku.** Vora Compute 15. decembra ukázala 144 behov programovacích agentov a 1 137 požiadaviek. Pri úlohe na spracovanie časových intervalov v Pythone si 18 požiadaviek celkovo vyžiadalo 311 871 vstupných tokenov, no najväčší vstup mal 21 959. Po pripočítaní povolenej dĺžky odpovede mohla rezervácia tejto požiadavky dosiahnuť 53 959 tokenov. Autori netestovali kratšie kontextové okno, ktoré by mohlo ovplyvniť prijatie požiadavky aj kompresiu histórie.

Zdroj: https://github.com/voracompute/agent-token-traces

**AMDA spustí zostavu llama.cpp pre CUDA na grafickom procesore AMD.** Projekt predstavený 15. decembra používa 10,04 MiB veľké prostredie napísané v Ruste, ktoré priamo volá rozhranie linuxového jadra pre GPU. Na prenajatom MI300X vývojár uvádza 337,3 generovaného tokenu za sekundu so štvorbitovým Qwen2.5-7B oproti 302,3 so štandardným ROCm. Test generoval 64 tokenov a veľa nehovorí o kompatibilite s inými programami pre CUDA.

Zdroj: https://github.com/cleett/amda

**SphereLUT kombinuje malý návrhový model s gramatikou JSON.** Jordan Endres 15. decembra spojil komprimovaný Qwen2.5-7B s návrhovým modelom s pol miliardou parametrov. Spolu zabrali 3,85 GiB videopamäte. Pri výstupe výhradne vo formáte JSON autor nameral 260,83 tokenu za sekundu, teda 3,12- až 3,64-násobok testovaného režimu llama.cpp so schémou JSON. Všetkých 50 výstupov bolo platných. Výsledok platí pre obmedzený výstup. Pri voľnom texte bol výkon 1,503-násobkom vlastnej východiskovej hodnoty.

Zdroj: https://github.com/inSeas0n/SphereLUT

**Callback meria hlasového asistenta z nahrávky volajúceho.** Ukážka z 15. decembra prehráva pripravené telefonáty aj rušivé zvuky a zaznamenáva obe strany so spoločnými hodinami. Meria oneskorenie odpovede, prerušenia a súbežnú reč. V teste autora dosiahla neupravená štartovacia aplikácia LiveKit v hostovanej prevádzke medián oneskorenia 2,47 sekundy. Ilustračná odpoveď s časom 3,62 sekundy pozostávala z jedinej vety a predvolený limit 1,5 sekundy možno meniť.

Zdroj: https://github.com/imshivamb/callback

**V desktopovom editore sa video s hovoriacim strihá vymazaním slov z prepisu.** Hubnx Video v ukážke z 15. decembra využíva NVIDIA Parakeet v3 na prepis, Silero na detekciu hlasu a MediaPipe na určenie polohy hovoriaceho pri zvislom výreze. Projekt uvádza titulky v 25 európskych jazykoch a export až do 4K. Na prácu bez internetu si treba najprv stiahnuť rečový model s veľkosťou približne 670 MB. Zdroj: https://github.com/hubnx/video

**Purr vysvetlí zmeny vo vetve ešte pred otvorením požiadavky na začlenenie.** V ukážke z 15. decembra si môže posudzovateľ skryť komentáre, testy či súbory so zamknutými verziami závislostí, ukázať na zmenený riadok a vyžiadať si vysvetlenie. Použije svoje prihlásenie do Claude Code alebo lokálny model cez Ollama. Voliteľný filter môže skryť aj zmeny, ktoré si zaslúžia pozornosť. Zdroj: https://github.com/tautvilas/purr

**Vybelog zaznamenáva, kedy programovací agent zmenil názor.** Ukážková verzia z 15. decembra používa Dolt a päť nástrojov MCP. Agenti môžu rozhodnutia spojiť s dôkazmi a označiť prekonané závery. Autor opisuje každodenné používanie na jednom počítači. Pamäťová služba neplánuje prácu agentov ani nevynucuje oprávnenia. Zdroj: https://github.com/vybesystem/vybelog

## Stojí za prečítanie

**Lokálna prevádzka Qwenu odhaľuje dve rôzne obmedzenia kontextu.** Tím LiteRT 15. decembra uviedol, že s novými váhami Q2 na notebooku s RTX 5080 so 16 GB pamäte spracoval 4 379 vstupných a vygeneroval 125 výstupných tokenov za sekundu. Obsadil 14,2 GiB a dekódoval po jednom tokene. Titulkových 10-tisíc tokenov za sekundu označuje spracovanie vstupu na inom GPU. Kompaktný model vyriešil 22 z 24 viacstupňových programovacích úloh oproti 23 pri Q4 a v testoch tímu stratil presnosť pri vedomostných a obrazových úlohách. Používateľ r/Qwen_AI opísal približne 900 úloh, ktoré Claude delegoval modelu Qwen4-35B-A3B na Macu Studio so 64 GB pamäte. Podľa používateľa kontext s veľkosťou 4K orezal približne 28K tokenov pokynov a definícií nástrojov. Zvýšenie na 32 768 zastavilo väčšinu slučiek. Odhad 45 dolárov za porovnateľný týždeň práce cez API nezahŕňa miestne náklady na elektrinu ani hardvér a vychádza z jediného pracovného postupu.

Zdroje: https://huggingface.co/blog/litert-community/qwen4-16gb-24gb-litertlm, https://old.reddit.com/r/Qwen_AI/comments/1yl3jdo/i_gave_qwen4_35b_a3b_a_real_job_for_7_days/

## Hacker News

**Dve súpravy SDK pre AI zväčšili program v Go o 75 MB.** Pôvodný vývojár pripísal nárast pridaniu balíkov od Anthropic a OpenAI. Druhý opísal inú aplikáciu, ktorá sa zmenšila z viac ako 120 MB na 80 MB po odstránení niekoľkých použití reflexie, ktoré ponechávali nepoužívané metódy vo výslednom súbore. Člen tímu API v OpenAI pripojil odkaz na opravu a vo vlastnom teste s iným programom uviedol zmenšenie o 20 %.

Zdroj: https://news.ycombinator.com/item?id=50906767

**Desať interných nástrojov si našlo desať samostatných skupín používateľov.** Autor otázky na Ask HN napočítal v tíme približne desať nástrojov vytvorených pomocou AI, pričom členovia väčšinou používali vlastné výtvory. Vývojár interných nástrojov opísal, koľko práce navyše pri zdieľaní vyžadujú dokumentácia, ošetrenie chýb a podpora. Protipríklad prišiel z firmy, kde tímy bežne používajú vlastné prehľady v Jire a v ich spojení vidia malý prínos. Ide o skúsenosti z pracovísk bez reprezentatívnej vzorky. Zdroj: https://news.ycombinator.com/item?id=50908326

**Pravidlo projektu Go o vlastnej kontrole otvára otázku pre správcov.** Vývojári diskutovali o požiadavke, aby prispievatelia rozumeli odovzdanej práci. Overovanie, či si autor skontroloval vlastnú úpravu, môže spotrebovať práve ten čas, ktorý má pravidlo ušetriť. Jeden účastník navrhol obmedziť veľkosť zmien, hoci sám upozornil, že limit sa ľahko obíde. Ide o jednotlivé návrhy. Zdroj: https://news.ycombinator.com/item?id=50905666

## YouTube

**V systéme Harbor hodnotí výsledok agenta overovací program.** Alex Shaw, spoluzakladateľ firmy Manifest, v podcaste Latent Space ukazuje izolovanú úlohu aj program, ktorý ju overuje. Moderátori opisujú agenta, ktorý úlohu vyriešil poctivo a až potom na požiadanie predstieral podvod. Ide o jeden opísaný prípad, frekvenciu zlyhaní z neho nepoznáme. Zdroj: https://www.youtube.com/watch?v=RCHv_id4yJU

**Dátové centrá zvyšujú tlak na povoľovanie energetických projektov.** Reportéri Bloombergu Zahra Hirji a Ari Natter hovoria so Sarah Holder o zákone týkajúcom sa infraštruktúry. Vysvetľujú, prečo rýchlejšie vydávanie povolení ešte neurčuje, ktoré projekty sa napokon postavia. Zdroj: https://www.youtube.com/watch?v=StjYu2FdbNU

## Stručne

**Falošné ponuky civilnej práce priviedli uchádzačov do Ruska.** Podľa Anthropic záznamy moskovskej náborovej firmy naznačujú, že po ponuke práce mimo bojov vycestovalo do Ruska najmenej 15 ľudí. Zo záznamov vyplývalo, že náborári ich chceli získať ako vojakov na front. Anthropic týchto ľudí nekontaktoval ani nepotvrdil, kam ich napokon zaradili. Anthropic, Meta a OpenAI uviedli, že účty spojené s operáciou pozastavili.

Zdroj: https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia

**Anthropic navrhuje, aby v laboratóriách vyvíjajúcich najpokročilejšie modely pôsobili nezávislí hodnotitelia.** Sedem zásad má hodnotiteľom zabezpečiť prístup k posudzovaniu rizík modelu aj ochranných opatrení vývojára. Vlády by mohli zasiahnuť pri dôkazoch o katastrofickom riziku. U vývojárov presahujúcich istú hranicu príjmov alebo výdavkov by sa návrh vzťahoval na modely trénované s viac ako 10²⁵ operáciami s pohyblivou rádovou čiarkou. Anthropic považuje výpočty pri tréningu len za približný ukazovateľ a priznáva, že s pôsobením hodnotiteľov vo vlastnom laboratóriu má krátku skúsenosť.

Zdroj: https://www.anthropic.com/news/policy-principles-embedded-evaluators

## Čo sledovať

GitHub uvádza 18. december ako termín vyradenia Kimi K3 z Copilota. Dočasná zľava na kontroly sa končí 31. decembra, pred zmenou predvoleného nastavenia 14. januára.
