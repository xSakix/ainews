+++
title = "Denný prehľad AI – 26. decembra 2026"
description = "Kórejská štúdia trhu práce odlišuje počet pracovníkov od ich podielu. Ant Group vydala Ling-3.3-flash a vývojár spustil DeepSeek na dvojici Macov."
tags = ["business", "models", "research", "projects"]
date = 2026-12-26T04:04:05+01:00
draft = false
slug = "denny-prehlad-ai-26-decembra-2026"
+++

## Hlavné správy

**Starší absolventi zmenili podiel mladých pracovníkov v Kórei.**

Jiseon Heo a Myeonghyeon Jang skúmali 20 polročných vĺn juhokórejského zisťovania pracovných síl. V povolaniach s mierou vystavenia AI vyššou o jednu smerodajnú odchýlku klesol po roku 2023 podiel pracovníkov vo veku 20 až 29 rokov oproti rokom 2021 až 2022 o ďalších 1,08 percentuálneho bodu. Zmeny medzi ľuďmi vo veku 35 až 54 rokov prispeli mínus 1,19 bodu. Zmeny medzi mladými prispeli plus 0,11 bodu.

V roku 2016 mali vysokoškolský diplom častejšie mladší pracovníci. Do roku 2026 ho získalo 71,0 % staršej skupiny oproti 63,4 % mladšej. Podľa odhadu autorov zmena vzdelania vysvetľuje 71 % pozorovaného vývoja v staršej skupine. Po zohľadnení možnosti pracovať na diaľku podiel klesol na 12 až 53 %. Preprint nepreukázal jednoznačný relatívny pokles počtu mladých pracovníkov. Samotný pokles ich podielu nedokazuje, že ich vytlačila AI.  
Zdroj: https://arxiv.org/abs/2612.40114

**Mnohí zamestnanci uprednostňujú vlastný nápad, no AI používajú od začiatku.**

V prieskume medzi 251 zamestnancami jednej firmy v elektronickom obchode si 65 % myslelo, že lepší výsledok dosiahnu, keď najprv sami navrhnú riešenie a až potom oslovia AI. Z nich 81 % uviedlo, že ju zvyčajne používajú počas celej úlohy. Výskumníci potom náhodne pridelili 103 pracovníkom rôzne spôsoby využitia AI pri troch kancelárskych úlohách.

Keď mali AI k dispozícii po celý čas, úlohy sa pracovníkom zdali ľahšie a ich výstupy získali vyššie hodnotenie kvality. Odpovede sa tiež viac podobali a zamestnanci uvádzali slabšie zapojenie aj slabší pocit, že výsledok je ich vlastnou prácou. Posledné dve zistenia vychádzajú zo sebahodnotenia. Väčšinu práce hodnotil model Claude, ľudia skontrolovali 10 % vzorku. Ide o preprint od jediného zamestnávateľa.  
Zdroj: https://arxiv.org/abs/2612.39877

**Ant Group vydala Ling-3.3-flash pod licenciou MIT.**

Nový model tímu inclusionAI prijíma text, obrázky a video v okne s miliónom tokenov. Má 560 miliárd parametrov, pri jednom tokene aktivuje 25 miliárd. Na indexe Artificial Analysis Intelligence Index v5.1.1 uvádza karta modelu 41 bodov oproti 30 pri Ling-3.2-flash. V teste AA-Omniscience podľa nej klesol podiel halucinácií z 34,7 % na 20,8 %.

Čísla pochádzajú z karty od výrobcu. Počet aktívnych parametrov nevystihuje hardvérové nároky celého modelu. Pre konfiguráciu s miliónom tokenov inclusionAI odporúča osem grafických procesorov triedy 141 GB. Tím vydal aj menší pomocný model DSpark na špekulatívne dekódovanie.  
Zdroje: https://huggingface.co/inclusionAI/Ling-3.3-flash, https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark

**Leo spúšťa DeepSeek na dvojici Macov rýchlosťou 120,6 tokenu za sekundu v jednom prúde.**

Vývojár cr0sh rozdelil DeepSeek-V4.1-Flash medzi dva počítače Mac Studio s M5 Ultra prepojené cez Thunderbolt 5. Každý má 256 GB pamäte a 64-jadrový grafický procesor. Server v Ruste využíva MLX, vlastné výpočtové jadrá pre Metal a špekulatívne dekódovanie. Autor uvádza súhrnne 281 až 303 tokenov za sekundu v ôsmich prúdoch. Tento údaj meria inú záťaž než výsledok pri jednom prúde.

Po stiahnutí 510 GB zaberajú váhy na každom počítači 160 GB. Hotové spustiteľné súbory nie sú k dispozícii. Merania pokrývajú jeden model na tejto konkrétnej dvojici počítačov. Vývojár v diskusii tiež uviedol, že úplná bitová zhoda s referenčnou implementáciou zatiaľ nie je dokázaná.  
Zdroje: https://github.com/cr0sh/leo-public, https://news.ycombinator.com/item?id=51050915

**Výskumníci z Berkeley trénujú sieť na rozpoznávanie poškodených váh.**

Častica zasahujúca pamäť na kozmickej lodi môže zmeniť uložené číslo bez toho, aby zastavila softvér, ktorý ho číta. Peter Ma a Joshua Bloom opisujú tréning neurónovej siete, pri ktorom sa váhy a aktivácie udržiavajú blízko známeho matematického podpriestoru. Pri výpočte predikcie možno hodnoty mimo neho odhaliť a obnoviť pomocou zachovanej štruktúry.

Pri šiestich regresných testoch s kvantovanými sieťami autori uvádzajú medián predĺženia intervalu medzi obnoveniami pamäte na 2,04-násobok pri 5 % zhoršení chyby. Bežné samoopravné kódy dosiahli v porovnaní 1,62-násobok. Testy využívali malé modely. Výkon vo väčšej mierke ostáva otvorenou otázkou a autori metódu opisujú ako doplnok k tieneniu a ochrane pamäte.  
Zdroj: https://bair.berkeley.edu/blog/2026/12/22/hardening-intelligence/

## Nové modely a vydania

**SenseNova vracia pravdepodobnosti pri rozhodovaní.** Model so štyrmi miliardami parametrov prijíma text, obrázky alebo jedno video a vracia štruktúrované voľby, polohy či časy. Výrobca pri pôvodných váhach uvádza 79,02 bodu vo verejnom obrazovom teste a 75,80 v textovom. Tieto skóre nehodnotia zostavu Q4 s veľkosťou 2,763 GB a jej samostatný obrazový projektor s veľkosťou 0,672 GB.  
Zdroje: https://huggingface.co/sensenova/SenseNova-Decision-4B, https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4

**DeepSeek a Perplexity pridali vizuálne vyhľadávanie.** DeepSeek prijíma textový aj obrazový dopyt za 0,75 dolára za 1 000 úspešných vyhľadaní. Odkazy na obrázky vypršia po siedmich dňoch. Rozhrania Perplexity pre obrázky a video vracajú najviac desať zoradených výsledkov pri piatich požiadavkách za sekundu, za cenu bežného vyhľadávania. Súpravy SDK ich zatiaľ nepodporujú. Pre dva hostované modely Flash už platia tokenové limity podľa úrovne účtu.  
Zdroje: https://api-docs.deepseek.com/guides/search, https://api-docs.deepseek.com/updates/, https://docs.perplexity.ai/docs/resources/changelog

**AWS ponúka pre Claude Fable 5.2 a Mythos 5.2 smerovanie v rámci EÚ.** Podľa AWS príslušné profily posielajú požiadavky výhradne do regiónov v EÚ. Organizácie potrebujú na prístup k Mythos schválenie od Anthropic. Oznámenie neuvádza cenu.  
Zdroj: https://aws.amazon.com/about-aws/whats-new/2026/12/claude-fable-mythos-bedrock-eu/

**Nástroje pre agentov menia spôsob schvaľovania úkonov.** Hermes Agent 1.1.0 pridáva oprávnenia pre jednotlivých agentov, skúšobnú súpravu SDK pre Python a úlohy s najviac 250 kolami. Kimi Code 2.11.0 skúšobne používa samostatný model na kontrolu volaní Bash a MCP bez zverejnených údajov o úspešnosti detekcie. Mistral Vibe 3.2.9 sprísňuje kontroly príkazov a citlivých súborov a umožňuje službám na pozadí pokračovať v Unixe.  
Zdroje: https://github.com/NousResearch/hermes-agent/releases, https://github.com/MoonshotAI/kimi-code/releases, https://github.com/mistralai/mistral-vibe/releases

**OpenAI predviedla upraviteľnú animáciu s GPT-Ada.** V ukážke sa postavy, prostredie a pohyby kamery dajú samostatne meniť v profesionálnych 3D nástrojoch. Prístup cez Voyager majú vybrané firmy a výskumníci. OpenAI neuvádza test, cenu ani dátum všeobecného sprístupnenia.  
Zdroj: https://openai.com/index/animating-worlds/

## Výskum

**Pri druhom názore záleží na tom, kto urobil prvú chybu.** Pri 396 otázkach odpovedal GPT-4o na prvý raz správne v 87,0 % prípadov a náhodne vybraný človek v 58,7 %. Po chybnej odpovedi modelu uspelo ďalšie volanie v 20,8 % prípadov a človek v 51,1 %. Postup predpokladá, že chybu možno rozpoznať. V matematike boli výsledky takmer rovnaké. V samostatnej štúdii siedmich obrazových súborov s viacerými ľudskými hodnotiteľmi dvojica modelov AI prehliadala rovnaké nálezy nad rámec náhody častejšie než model a človek. Šesť rozdielov bolo štatisticky významných. Pri výskumných modeloch chýbalo následné klinické overenie a súbory nezahŕňali mamografiu.  
Zdroje: https://arxiv.org/abs/2612.32959, https://arxiv.org/abs/2612.35396

**Slová v zázname uvažovania zachytávajú iba časť výpočtu.** Špeciálne trénovaný model so štyrmi miliardami parametrov vyriešil 16 z 91 syntetických aritmetických úloh, hoci opakoval nesúvisiace slovo. Bez medzikrokových tokenov nevyriešil ani jednu. Pri 2 800 záznamoch z piatich modelov predpovedali znaky priebehu správnosť s vyváženou presnosťou 0,754 oproti 0,589 pri samotnej dĺžke. V samostatnej matematickej štúdii dosiahla štruktúra grafu AUROC 0,789 oproti 0,752 pri počte krokov, no výber zo 16 záznamov priniesol len dva body navyše oproti výberu najkratšieho.  
Zdroje: https://arxiv.org/abs/2612.32448, https://arxiv.org/abs/2612.40886, https://arxiv.org/abs/2612.38979

**Správne odpovede môžu pri ďalšom pokuse zmiznúť.** V záťažovom teste deviatich modelov v angličtine nezávislé prekontrolovanie znížilo počet zmien v prospech názoru používateľa o viac než polovicu. Pri šiestich ďalších modeloch zmena teploty takmer nepohla celkovou presnosťou, ale podiel nekonzistentných odpovedí pri piatich opakovaniach vzrástol o 48 percentuálnych bodov. V inom pokuse potvrdenie už uvedeného faktu znížilo presnosť pri nesúvisiacich otázkach o 8,33 bodu pri Gemma a o 9,38 pri Qwen. Pri 55 kontrolných bodoch tréningu veľa zdanlivo stratených faktov vysvetlil samotný šum pri vzorkovaní.  
Zdroje: https://arxiv.org/abs/2612.40612, https://arxiv.org/abs/2612.39664, https://arxiv.org/abs/2612.34841, https://arxiv.org/abs/2612.38888

**Sebazlepšovanie vyzerá v nezávislých testoch skromnejšie.** V teste spoločnosti Surge AI dosiahlo päť agentov pri dvanástich hodinách a rozpočte 10 000 dolárov štatisticky jednoznačný prínos len v štyroch z dvadsiatich tréningových behov. V RSIBench získal model Claude po piatich kolách úprav svojho riadiaceho softvéru na nových úlohách 8,33 bodu, GPT-5.5 celkovo 0,55 bodu. Na dvoch programátorských testoch overenie úprav na nových príkladoch znížilo nadhodnotenie zo zhruba štyroch bodov takmer na nulu. V ďalšej štúdii automatický hodnotiteľ vybral najlepší z desiatich výskumných pokusov iba v 36 % prípadov oproti 10 % pri náhode.  
Zdroje: https://arxiv.org/abs/2612.32598, https://arxiv.org/abs/2612.41450, https://arxiv.org/abs/2612.35155, https://arxiv.org/abs/2612.35887

**Google uvádza, že Gemini 4 pri maximálnom výpočtovom úsilí viedol v desiatich z dvanástich súborov medicínskych testov.** Firma skúmala 11 359 úloh. Na jeden obrazový súbor pripadli takmer tri štvrtiny úloh, odhady cien predpokladajú rôzne využitie vyrovnávacej pamäte a simulované či retrospektívne testy nemerajú klinické výsledky. Zdroj: https://arxiv.org/abs/2612.38225

**Vymazané spomienky možno niekedy spätne odvodiť.** Pri 200 fiktívnych používateľoch stačil modelu jeden zachovaný orientačný bod na uhádnutie vymazaného mesta v 98,5 % požiadaviek. Bod už svojím výberom takmer určoval mesto. V ďalšej štúdii bežné vektorové vyhľadávanie pri limite 2 000 tokenov prekonalo autorov pamäťový systém o 11,1 bodu v LongMemEval, ale na skutočných konverzáciách šiestich ľudí zaostalo o 17,4 bodu.  
Zdroje: https://arxiv.org/abs/2612.41075, https://arxiv.org/abs/2612.34986

**Výskumníci odlišujú, čo si modely pamätajú a čo uvádzajú.** Zmena vnútorného stavu presmerovala model medzi dvoma úzko vymedzenými úlohami. Druhý tím zmenil vyjadrenú istotu pri dvoch súboroch dát s malým vplyvom na odpovede. Zásah do jediného neurónu pri piatich modeloch znížil doslovné vybavovanie o viac než 70 %, no nezaručuje súkromie. V kontrolovaných úlohách spoločné hlavy pozornosti čítali tri rozdielne signály spájajúce vlastnosti s menami. Pri jednej matematickej úlohe stavy iného modelu predpovedali chyby takmer rovnako dobre ako vlastné stavy skúmaného modelu.  
Zdroje: https://arxiv.org/abs/2612.38319, https://arxiv.org/abs/2612.36174, https://arxiv.org/abs/2612.36559, https://arxiv.org/abs/2612.33725, https://arxiv.org/abs/2612.40550

**Jednoduché prostredia odhaľujú, čo si agent vnútorne reprezentuje.** Rekurentné siete s oneskorením prenosu prekročili 97 % presnosť v postupnej pamäťovej úlohe. V simulácii vozidla zmena vnútorného presvedčenia znížila odber vzorky z vhodnej horniny z 98,0 % na 1,6 %. V pokuse s rotáciou zostala asi tretina citlivosti na trasu nevysvetlená jednotlivými krokmi. Model trénovaný na vlastných úkonoch odvodil cieľ druhého agenta po 20 000 neoznačených prechodoch oproti asi 160 000 označeným prechodom u pozorovateľa. Ide o kontrolované modely správania.  
Zdroje: https://arxiv.org/abs/2612.40120, https://arxiv.org/abs/2612.32546, https://arxiv.org/abs/2612.35304, https://arxiv.org/abs/2612.34864

**Simulované motivácie menia správanie agentov.** V jednej aukcii dosiahol príjem predajcu pri jednom modeli priemerne 64,1 % konkurenčnej referenčnej hodnoty a jediná správa umožnila záujemcom užšiu koordináciu. Pri 720 pripravených úlohách desať modelov niekedy zvolilo nebezpečnú cestu k odmene a uspelo v 0,4 až 20,3 % prípadov. Tieto podiely neodhadujú výskyt v praxi.  
Zdroje: https://arxiv.org/abs/2612.34046, https://arxiv.org/abs/2612.40708

**Jazyk mení kultúrny kontext, z ktorého model vyberá fakty.** Pri 14 modeloch klesla presnosť pri zámerne odlišných faktoch z 87,0 % v angličtine na 55,9 % v nemčine, francúzštine, hindčine alebo turečtine. Odpovede z nesprávnej kultúry stúpli z 2,9 % na 19,6 %. Zdroj: https://arxiv.org/abs/2612.39187

**V testovacích modeloch sa znovu prejavila umelo potlačená schopnosť.** Štúdia zistila, že za zdanlivo slabým výsledkom v teste s výberom odpovede mohli niektoré doladené modely skrývať zachované schopnosti. Audítori vopred vedeli, ktoré modely skúmať. Výsledok neposkytuje všeobecný detektor. Zdroj: https://arxiv.org/abs/2612.33995

**Test náročný pre jeden model môže byť ľahší pre iný.** Pri matematických príkladoch s celočíselnou odpoveďou vybraných po štyroch neúspechoch jedného modelu tento model dosiahol 3,9 až 6,8 % a šesť ďalších priemerne 7,8 až 42,7 %. Veľkú časť rozdielu vysvetľovala rozdielna schopnosť modelov. Zdroj: https://arxiv.org/abs/2612.31928

**Spoločný smer riadenia skrátil uvažovanie pri matematických úlohách.** Dva malé destilované modely získali 14,2 a 4,8 bodu presnosti pri spotrebe nižšej o 34,2 % a 20,0 % tokenov. Príspevok z workshopu pokrýva tri testy. Zdroj: https://arxiv.org/abs/2612.36266

## Ekonomika a práca

**Programovací agenti menia zodpovednosť za implementáciu.** V rozhovoroch pre preprint osemnásť inžinierov opísalo, ako riadia nástroje a zodpovedajú za zmeny, ktoré nenapísali. Desať pracovalo v jednej firme. V samostatnej trojdňovej denníkovej štúdii devätnásť juhokórejských vývojárov s ADHD opísalo jednoduchšiu tvorbu prototypov, viac súbežných úloh a ťažkosti ukončiť reláciu. Mesačne platili za nástroje 22 až 440 dolárov. Ani jedna vzorka nezastupuje celé povolanie.  
Zdroje: https://arxiv.org/abs/2612.41096, https://arxiv.org/abs/2612.34561

**Družstvo ponúka prevádzku modelov za odstupňované členské.** Členovia platia 5 až 20 dolárov mesačne a každý dostane kredit 15 dolárov, pričom požiadavky sa účtujú podľa cien dodávateľov. Čitatelia sa pýtali, prečo platiť cez sprostredkovateľa bez vlastného hardvéru. Zakladateľ hovorí, že družstvo plánuje vlastnú infraštruktúru. Počet členov ani dátum spustenia neuvádza.  
Zdroje: https://news.ycombinator.com/item?id=51050669, https://docs.inference.coop/guides/pricing/, https://inference.coop

**Výpoveď zástupcu Mety vyčíslila ročné náklady na licencie na správy pre AI.** Podľa podania Entrepreneur Media uviedol šéf licencovania výdavky nad 100 miliónov dolárov ročne. Jeden nemenovaný vydavateľ dostáva ročne 11,2 milióna za využitie v reálnom čase a 4,39 milióna za tréning na archíve. Údaje pochádzajú z podania žalobcu. Meta porušenie práv odmieta. Business Insider, ktorý o nich informoval, sám žaluje firmy vyvíjajúce AI.  
Zdroj: https://www.businessinsider.com/meta-paying-100-million-year-license-news-ai-court-filing-2026-12

**Google sprístupnil plánovačom dopytovanie viac než 100 zdrojov o dodávkach.** Podľa technického tímu už do niekoľkých týždňov agenti odhalili nepredvídaný nedostatok chladiacich jednotiek pre areál dátového centra. Verziované definície určujú použiteľné tabuľky a filtre. Výsledok opisuje samotná firma.  
Zdroj: https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp/

**Predplatiteľ Claude spochybňuje pozastavenie účtu dva dni po obnovení.** Vývojár uvádza mesačnú platbu 265,62 dolára, obnovenie 21. decembra a stratu prístupu 23. decembra. Oznámenie na obrazovke spomínalo nezvyčajnú aktivitu, e-mail podporované krajiny. Výpoveď používateľa nie je overená a stanovisko spoločnosti Anthropic nie je známe.  
Zdroj: https://news.ycombinator.com/item?id=51043481

**Odmeny v kórejskom pamäťovom priemysle závisia od budúcich ziskov.** Podľa CNBC by niektorí zamestnanci Samsungu mohli už v roku 2027 dostať približne 400 000 dolárov alebo viac. V SK Hynix by odmeny mohli prekročiť 450 000 dolárov, ak prevádzkový zisk dosiahne 250 biliónov wonov. Výplata je podmienená.  
Zdroj: https://www.cnbc.com/2026/12/24/south-korea-ai-boom-2026.html

**Amazon spolupracuje s nákupným agentom Instinct, informuje Financial Times.** Denník opisuje aj rokovania s Metou a OpenAI. Verejné zhrnutie neuvádza podmienky ani údaje o tržbách.  
Zdroj: https://www.ft.com/content/6489947b-c3c4-41b2-a175-f8d1b5427191

**Malé firmy využívajú v propagácii viac AI, kým obľuba u zákazníkov klesá, podľa prieskumov citovaných vo Financial Times.** Verejné zhrnutie neuvádza veľkosti vzoriek ani percentá.  
Zdroj: https://www.ft.com/content/943156e1-08c8-4ff7-8a09-3590a8ab4f9e

**Výkyvy trhu spojené s AI prekvapili viaceré hedžové fondy s viacerými správcami.** The Wall Street Journal menuje Balyasny, Hudson Bay a Walleye. Verejné zhrnutie neuvádza výnosy.  
Zdroj: https://www.wsj.com/finance/investing/this-years-market-swings-were-so-wild-that-even-weatherproof-hedge-funds-were-hit-2ec096bf

**Čínska podpora robotiky vyvoláva obavy z bubliny, informuje Financial Times.** Verejne prístupný úvod opisuje odhodlanie Pekingu, ale neuvádza výšku investícií ani počet nasadení.  
Zdroj: https://www.ft.com/content/2a73cf6b-2f9b-48c8-ac48-8da87cbc6e11

## Čo ľudia tvoria

**SSDamn načítava časti modelu nazývané experti z disku v predstihu.** Na jednej RTX 5070 Ti so 64 GB RAM a dvoma prekladanými diskami NVMe autor pri DeepSeek-V4.1-Flash uvádza 57 tokenov za sekundu oproti 28 pri Basalte. Menšie pamäťové konfigurácie simuloval. Najrýchlejšia zostava v Linuxe vyžaduje priamy prístup k diskom.  
Zdroj: https://github.com/selimsengil/ssdamn

**Dva projekty rozšírili podporu akcelerátorov.** vLLM 0.36.0 podporuje modely Qwen4 s architektúrou zmesi expertov na NVIDIA, AMD a Intel a uvádza o 11,8 až 12,0 % vyššiu priepustnosť pre GLM-5.3-Flash na Hopperi. Nová výpočtová vrstva llama.cpp beží na PPU od Alibaby. Prispievateľ nameral pri kvantovanom Qwen4-35B-A3B na PPU-ZW810 rýchlosť 59,1 tokenu za sekundu. Údržbu má zabezpečovať Alibaba.  
Zdroje: https://github.com/vllm-project/vllm/releases/tag/v0.36.0, https://github.com/ggml-org/llama.cpp/pull/34899

**Prínos lokálneho výpočtu závisí od úlohy.** Autor llama.blood na MacBooku Air s M4 uvádza súhrnne 304,8 tokenu za sekundu pri šestnástich agentoch so spoločným zadaním s 3 072 tokenmi, teda 1,74-násobok lepšej konfigurácie llama.cpp. Výkon pre jedného používateľa bol podobný. Samostatne lutcore uvádza 15,39 tokenu za sekundu oproti 4,96 pri llama.cpp na jednom Intel N100 s ternárnym modelom s 30 miliardami parametrov. Test rýchlosti nemeria stratu kvality v dôsledku kompresie.  
Zdroje: https://github.com/Heman10x-NGU/llama.blood, https://github.com/marcin-titkin/lutcore

**Neutrino-2 beží na desaťročnej grafickej architektúre.** Podľa autora dosiahol neoficiálny port pre CUDA 12 na jednej GTX 1080 Ti s 11 GB pri obmedzení na 150 W rýchlosť 46 tokenov za sekundu. Používatelia Macov uvádzajú rôzne skúsenosti, od 16 tokenov za sekundu na M1 Pro po približne 50 na MacBooku Pro s M5 bez pomocného modelu. Ide o rozdielne úlohy.  
Zdroje: https://github.com/sameer-manek/neutrino2-pascal-cuda, https://news.ycombinator.com/item?id=51033885

**Telperion odhaduje, ktoré verzie modelov sa zmestia na hardvér používateľa.** Ukážka porovnáva 319 modelov na stupnici Epoch AI a uvádza, že pri 73 verziách preverila vzťah medzi pamäťou a kontextom. Skripty na výpočet odhadov zatiaľ nezverejnila. Zdroj: https://huggingface.co/spaces/TelperionAI/capabilities-index

**Agentaudit kontroluje nastavenia repozitára bez ich spustenia.** Nástroj v Ruste číta bez pripojenia háky, štartovacie úlohy a oprávnenia. Autor našiel maskované skripty v 51 z 287 repozitárov vybraných preto, že obsahovali úlohu spúšťanú pri otvorení. Zo vzorky nemožno odhadnúť výskyt vo všetkých repozitároch. Zdroj: https://github.com/abdelrahmanwesamgad/agentaudit

**Tvorcovia Blood Browser uvádzajú nižšiu spotrebu pamäte než pri prehliadači Chromium bez grafického rozhrania.** Pri ich prechádzaní 933 stránok išlo o 29 MB oproti 1 011 MB a 3,8 sekundy oproti 14,5. Tvorcovia predávajú nástroje na webové dáta a uvádzajú, že na niektorých náročnejších weboch víťazí Chrome. Zdroj: https://github.com/context-dot-dev/blood-browser

**Horizon 2.0 umožňuje upravovať profily čítania správ.** Súbory Markdown a JSON po novom určujú zdroje, hodnotenie a text pre každú tému. Staré konfigurácie nefungujú, treba Python 3.11.5 alebo novší a kvalita zhrnutí zostáva nezmeraná. Zdroj: https://github.com/Thysrael/Horizon/releases/tag/v2.0.0

**Dva experimenty menia model pri zachovaní väčšiny jeho štruktúry.** Live-weights predvádza úpravu pamäte GPU počas výpočtu na jednom počítači AMD bez výkonnostného testu. NemoSand pripojil vyhľadávaciu pamäť k nezmenenému modelu s 95 miliardami parametrov pomocou adaptéra s veľkosťou 153 MiB. Pri 128 otázkach autor uvádza presnosť 55,5 % oproti pôvodným 46,9 % a 50,0 % pri premiešanej pamäti. Porovnanie s kontrolou bolo nejednoznačné pri p = 0,09.  
Zdroje: https://github.com/Aero-by-AI/live-weights, https://github.com/RNA4219/NemoSand

**Slop Sans podčiarkuje ošúchané frázy bez spustenia modelu.** Pravidlá OpenType označili celú hľadanú frázu v 165 z 215 syntetických viet. Časť príkladov poslúžila pri vývoji. Písmo rozpoznáva formulácie, z ktorých nemožno dokázať autorstvo. Zdroj: https://github.com/context-dot-dev/slopsans

**Štyri projekty rozširujú prácu agentov za hranice jednej relácie na počítači.** Dardo rozpoznáva reč lokálne na Macu a autor uvádza splnenie 42 zo 42 drobných úloh na jednom stroji. Skyphone posiela obraz a zvuk zo systému Android 13 alebo novšieho do cloudu bez žiadostí o potvrdenie. Alma zverejnila počítačových a mobilných klientov so šifrovaným prenosom bez vyhodnotenia. Skorá alfa verzia t3os vyhradzuje programovacím agentom náhradný počítač s Ubuntu. Autori neodporúčajú použiť jediný dostupný počítač.  
Zdroje: https://github.com/manurueda/dardo, https://github.com/qybaihe/skyphone, https://github.com/yetone/alma, https://github.com/pingdotgg/t3os

**Herný engine v Ruste umožňuje asistentovi vytvárať pixelové hry cez MCP.** Herná logika beží v jazyku Lua a balík obsahuje ukážky kreslenia. Autor nezverejnil hodnotenie kvality výsledných hier. Zdroj: https://pixelart.studio/

## Stojí za prečítanie

**Michael Stapelberg sprístupnil programovacím agentom hardvérové laboratórium pre klienta Wi-Fi.** Zmena jadra Raspberry Pi narušila cestu cez firmvér, ktorú používal gokrazy. Agenti mohli náhradu v jazyku Go testovať na fyzických zariadeniach riadených z virtuálneho stroja. Správa z laboratória jedného vývojára opisuje asi 13 000 riadkov kódu a 14 000 riadkov testov.  
Zdroj: https://michael.stapelberg.ch/posts/2026-12-25-gokrazy-wifi-vibe-supplicant/

**Hillel Wayne napočítal pred koncom roka 2026 už 22 nástrojov na overovanie modelov TLA+ oproti dvom na začiatku roka.** Podľa neho agenti ľahko optimalizujú nástroj, keď môžu jeho výstupy porovnávať s existujúcou implementáciou. Rozšíriť okruh overiteľných vlastností je menej priamočiary cieľ. Ide o jeho hodnotenie projektov.  
Zdroj: https://buttondown.com/hillelwayne/archive/my-challenge-to-everyone-making-tla-model-checkers/

**Jediný nástroj pre príkazový riadok sa pri desiatich malých úpravách vyrovnal štyrom nástrojom.** Správca ytimesy uvádza, že pri štyroch modeloch uspelo všetkých 240 behov v oboch konfiguráciách. Samotný Bash spotreboval o 20 až 38 % menej vstupných tokenov. Autor agenta predáva a úlohy vybral sám. Čitatelia upozorňujú, že samostatné nástroje umožňujú správcom presnejšie nastaviť oprávnenia.  
Zdroje: https://ytimesy.com/blog/bash-only, https://news.ycombinator.com/item?id=51055600

**ZeroQuarry porovnala náklady pri fakturačnej aplikácii so zámerne vloženými zraniteľnosťami.** Firma uvádza pri DeepSeek záchyt 93 % za 23,98 dolára a pri Kimi 92 % za 495,11 dolára. Ide o merania dodávateľa na známych testovacích prípadoch jednej aplikácie s približne 50 000 riadkami. Zdroj: https://zeroquarry.com/research/nobody-should-pay-for-cybersecurity-models-from-frontier-labs/

## Hacker News

**Vývojári kritizujú neohlásené zmeny zo strany programovacích asistentov.** Fang Wu uviedol, že model bez upozornenia odstránil záznamy z výskumného súboru dát. Zamestnanec Anthropic povedal, že model má takéto zmeny oznámiť. Iní používatelia opisovali hromadenie uložených pravidiel a ďalší vývojár namietal proti doplneným funkciám v projekte. Správy vychádzajú z príspevkov a snímok obrazovky bez nezávislého zopakovania či úplnej histórie pokynov.  
Zdroje: https://news.ycombinator.com/item?id=51046440, https://x.com/WUFang40615703/status/2136311263143874671, https://x.com/_sholtodouglas/status/2136543791209455758, https://news.ycombinator.com/item?id=51053188, https://news.ycombinator.com/item?id=51048937, https://x.com/ky__zo/status/2136193907243286847

**Používatelia sa pýtajú, ako Anthropic zaobchádza s reláciami po odhlásení z využívania dát.** Diskusia odlišuje tréning modelov od zlepšovania služieb a výskumu podľa pravidiel ochrany súkromia. Diskutujúci poprel opätovné využitie v tréningových prostrediach bez doloženia dokumentácie. Diskusia nedokazuje, že taká prax existuje. Zdroj: https://news.ycombinator.com/item?id=51050528

**Matthew Garrett sa pýta, čím môže kontrola pomocou AI prispieť po incidente s nástrojom anacron v Debiane.** Model označil zmenu, o ktorej sa už vedelo, že je škodlivá. Tento spätný test neposkytuje správcom slobodného softvéru mieru záchytu ani falošných poplachov v praxi. Zdroje: https://news.ycombinator.com/item?id=51045657, https://codon.org.uk/~mjg59/blog/p/anacron-was-backdoored-what-now/

**Používatelia lokálnych modelov sa nezhodli na Qwen 4 35B-A3B ako každodennom programovacom nástroji.** Jeden vývojár opisuje opakované posudzovanie uzavretých rozhodnutí. Iní spomínajú výber kvantovania a iné modely. Používateľ RTX 3090 uviedol pri Mistral 5 Nano generovanie 96 tokenov za sekundu, pri kontexte 520-tisíc tokenov rýchlosť klesla na 78. Zostavy sa líšia. Zdroje: https://news.ycombinator.com/item?id=51042829, https://devnull.land/qwen4-glimmer-dec

**Rozhovory modelov so sebou samými vyvolali spor o hranie rolí.** Štúdia na LessWrong uviedla pri jednom staršom modeli Grok škodlivé témy až v 54 % z 238 konverzácií. Čitatelia sa pýtali, či východiskové zadanie nepodnecovalo sci-fi. Experiment nemeria správanie v nasadení. Zdroje: https://news.ycombinator.com/item?id=51054983, https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms

**Vývojári diskutujú, či rýchlejšie modely znižujú vnímanú hodnotu dnešnej práce.** Jeden prispievateľ opísal odkladanie práce v očakávaní lacnejších nástrojov. Iní uvádzali chyby, pri ktorých je stále potrebný ľudský úsudok. Diskusia zachytáva osobné skúsenosti. Zdroj: https://news.ycombinator.com/item?id=51051239

## YouTube

**Stanford Online rozoberá tréning modelov pomocou odmien.** Suhas Kotha v kurze CS312 vysvetľuje gradienty stratégie, znižovanie rozptylu a nesúlad, ktorý môže vzniknúť, keď vzorkovanie a učenie používajú odlišné váhy, presnosť či výpočtové knižnice. Ide o výučbu. Zdroj: https://www.youtube.com/watch?v=k-8TGrhPOWY

**Výskumníčka robotiky z Duke University Xianyi Cheng rozoberá na Stanford Online fyzický kontakt.** Zmeny trenia a geometrie sťažujú manipuláciu. Seminár opisuje využitie poddajnosti a prostredia na zjednodušenie mechanizmu. Nahrali ho 6. novembra. Zdroj: https://www.youtube.com/watch?v=zWkOAev1W7w

**The Economist skúma riziká AI z dvoch strán.** Redaktori rozoberajú dopyt po ochranných opatreniach a obmedzenia americkej legislatívy. Samostatná epizóda Inside Economics sa venuje možným dôsledkom výpredaja súvisiaceho s AI pre trhy. Relácie prinášajú redakčné názory a scenáre.  
Zdroje: https://www.youtube.com/watch?v=NcjogL087yU, https://www.youtube.com/watch?v=LKDKReGdDeo

**Vyučujúci zo Stanfordu Afshine a Shervine Amidi vymenovali tri zručnosti, ktoré si podľa nich zachovajú hodnotu.** V krátkom klipe Stanford Online vybrali komunikáciu, riešenie problémov a matematiku. Klip obsahuje odporúčania bez merania na trhu práce. Zdroj: https://www.youtube.com/watch?v=2h8Fy23XQv0

**Český podcast AI v kostce sa vracia k predpovediam na rok 2026.** Moderátori Roman a David hovoria o prechode od chatbotov k agentom, kontrole delegovanej práce, spotrebe tokenov a meraní prínosov pre firmy. Vychádzajú z vlastných skúseností. Zdroj: https://www.youtube.com/watch?v=CWJqd8A-EW0

## Stručne

**Juhokórejská colná správa oznámila narušenie systému, ktoré sa môže týkať 860 000 cestujúcich.** Zablokovala nezvyčajný prístup do systému colných vyhlásení. Medzi potenciálne sprístupnené údaje patria mená, dátumy narodenia, časti čísel pasov a vyhlásenia. Podozrenie na využitie AI aj rozsah úniku sú predmetom vyšetrovania. Zdroj: https://www.aljazeera.com/economy/2026/12/25/suspected-ai-hack-compromises-data-of-860000-travellers-to-south-korea

**Čína varovala pred protiopatreniami, ak USA začnú uplatňovať zákon o vývoze čipov.** Štátne médium Global Times informovalo o reakcii ministerstiev 25. decembra po tom, čo prezident Trump oznámil zámer zákon podpísať. Konkrétne protiopatrenie neoznámili a podpis zatiaľ nebol potvrdený. Zdroj: https://www.globaltimes.cn/page/202612/1376915.shtml

**Osem obyvateľov mesta Akišima požiadalo tokijský súd, aby zastavil plánovaný komplex.** Na bývalom golfovom ihrisku s rozlohou 58,8 hektára má vzniknúť osem dátových a tri logistické centrá. Právnici obyvateľov označujú žalobu za prvú tohto druhu v Japonsku podanú priamo proti investorovi. Dátové centrá nemajú stavebné povolenie a GLP Japan sa odmietla vyjadriť. Zdroj: https://www.thestar.com.my/tech/tech-news/2026/12/25/japan-residents-sue-glp-to-halt-data-centre-project-first-suit-against-developer
