+++
title = "Denný prehľad AI – 30. decembra 2026"
description = "Pracovníci v USA opísali, pri ktorých úlohách využívajú AI. Reed hlási menej ponúk pre absolventov a OpenBMB vydal váhy modelu, ktorý počúva aj počas práce nástrojov."
tags = ["business", "models", "projects", "research"]
date = 2026-12-30T04:03:49+01:00
draft = false
slug = "denny-prehlad-ai-30-decembra-2026"
+++

Prieskum medzi pracovníkmi v USA spočítal úlohy, ktoré ľudia zverujú AI. Britská personálna spoločnosť spočítala ponuky pre absolventov. Obe merania zachytávajú rôzne stránky meniaceho sa trhu práce.

## Hlavné správy

**Pracovníci používajú AI na menšiu časť práce, než naznačuje miera jej využívania.**

Dvaja ekonómovia požiadali pracovníkov v USA, aby najprv opísali svoju prácu a až potom povedali, pri ktorých úlohách používajú AI. V septembri a októbri viedla AI rozhovory so 769 ľuďmi. Jazykový model následne zatriedil ich výpovede podľa jednotlivých úloh. Podiel ľudí a podiel úloh sa výrazne líšili: 51 % opýtaných používalo AI aspoň pri jednej kľúčovej úlohe, no títo používatelia ju zapájali v priemere pri 27 % svojich kľúčových úloh.

Pre mnohých znamenalo používanie modelu pomoc pri práci, za ktorej výsledok naďalej zodpovedali. Iba 3,5 % používateľov AI uviedlo čo i len jednu kľúčovú úlohu, ktorú AI vykoná úplne samostatne. Pracovníci spomínali úsporu úsilia, vyššiu kvalitu aj možnosť robiť veci, ktoré by inak nezvládli. Autori získali účastníkov online a vzorku prevážili podľa zamestnanosti v USA. Preprint meria to, čo ľudia o svojej práci povedali. Autori nesledovali ich obrazovky ani neurčovali, koľko pracovných miest by zamestnávatelia mohli automatizovať.  
Zdroj: https://arxiv.org/abs/2612.42986

**Počet ponúk pre absolventov na britskom webe Reed klesol za štyri roky zo 180 000 na 40 000.**

James Reed pre Guardian povedal, že pokles je zvlášť viditeľný v programovaní a pri zadávaní údajov. Pre absolventa hľadajúceho prvú prácu prostredníctvom jeho personálnej spoločnosti znamená tento údaj výrazné zúženie ponuky na danom webe.

Reed pripisuje časť poklesu využívaniu AI u zamestnávateľov a ako ďalší tlak na nábor uvádza vyššie dane. Jeho čísla zachytávajú inzeráty na jedinom webe. Neurčujú, koľko ponúk sa presunulo inam, koľko miest sa obsadilo ani aký pokles by zamestnávatelia zaznamenali bez AI.  
Zdroje: https://www.theguardian.com/technology/2026/dec/29/uk-jobs-being-devoured-by-ai-says-boss-of-recruitment-firm-reed, https://news.ycombinator.com/item?id=51101734

**OpenBMB vydal váhy modelu, ktorý počúva aj počas práce nástrojov.**

MiniCPM-o 5.5 prijíma živý obraz a zvuk, hovorí a volá nástroj bez toho, aby rozhovor musel čakať na jeho výsledok. Po skoršom sprístupnení cez API pribudli stiahnuteľné váhy s licenciou Apache 2.0. OpenBMB uvádza, že kvantizáciou a úpravami práce s pamäťou znížil spotrebu zo 42,4 na 7,58 GiB, čo stačilo na ukážku na iPade s čipom M4.

V testoch laboratória klesol 95. percentil času rozhodovania z 2,28 na 0,88 sekundy. Na Full-Duplex-Bench v3 uvádza 60,0 bodu oproti 59,0 pri Gemini 4 Live. Porovnanie závisí od testu aj verzie modelu: v ďalšom meraní použili GPT-Live-1 namiesto verzie 1.2. Voliteľný návrhový model zrýchľuje len text a obraz. Čísla pochádzajú od laboratória.  
Zdroj: https://huggingface.co/openbmb/MiniCPM-o-5_5

**Marlin-4B sa zmestil do 2,6 GB a v šiestich testoch tesne prekonal model s 24 miliardami parametrov.**

Konstantinos a Gregory Sarantinosovci sprístupnili modelu s opakovanými vrstvami medzivýsledky jeho vlastného výpočtu. Po krátkom doladení fungujú tieto stavy ako prídavná pamäť bez nových učených parametrov. Vývojári vydali kód, váhy aj štúdiu a pri menšom modeli na Apple M4 Max namerali 114,9 tokenu za sekundu.

Porovnávacia tabuľka spresňuje tvrdenie z titulku komunitnej diskusie. Marlin dosiahol v šiestich skúškach priemer 66,0 %, tesne nad Devstral Small 2 so 65,1 %. Gemma 4 12B dosiahla 78,0 % a Qwen3.5-9B 68,8 %. Všetky modely merali autori. Záujemca o lokálnu prevádzku si môže prezrieť kvantizované zostavenie s veľkosťou 2,6 GB a osobitne posúdiť, ktoré väčšie modely v testoch prekonalo.  
Zdroje: https://github.com/simeronAI/marlin, https://arxiv.org/abs/2612.39723, https://news.ycombinator.com/item?id=51105330, https://huggingface.co/SimeronAI/Marlin-4B

**Plánovanie celých relácií skrátilo čakanie na prvý token o 5,58 sekundy.**

Tím vLLM-Router opakovane prehral 128 súbežných relácií agentov na 16 GPU Nvidia H20. Požiadavky pravidelne našli uloženú kópiu predchádzajúceho rozhovoru. Kým model začal odpovedať, aj tak čakali na vyťažený server. Posielanie ďalších požiadaviek na server s ich históriou šetrilo výpočty, ale sústreďovalo tam čakajúce požiadavky.

Plánovač, ktorý prijíma, pozastavuje a obnovuje celé relácie, skrátil priemerné čakanie na prvý token z 21,23 na 15,65 sekundy. Úspešnosť vyhľadania vo vyrovnávacej pamäti zostala okolo 95 %. Priemerný čas do konca odpovede sa skrátil iba o 1,71 % a výstupná priepustnosť vzrástla o 0,14 %. Ide o merania tímu na experimentálnom zostavení s úpravami pracovných procesov v porovnaní s verziou 0.1.15.  
Zdroj: https://vllm.ai/blog/2026-12-28-vllm-router-agent-aware-scheduling

## Nové modely a vydania

**LLaDA3.0-Live počas rozhovoru odovzdáva úlohy agentovi na pozadí.**

Rečový model Ant Group v jazykovej časti aktivuje 1,3 miliardy parametrov na token. Laboratórium uvádza odpoveď 990 ms po skončení prerušenia a 53 % úspešnosť prvého pokusu pri delegovaní úloh. Upozorňuje na chyby pri menách, číslach a prerušovaní. Nástroje aj kontrolu oprávnení musí zabezpečiť aplikácia.  
Zdroje: https://arxiv.org/abs/2612.44721, https://huggingface.co/inclusionAI/LLaDA3.0-Live

**Sand AI vydala úplné váhy MAGI-2.**

Model so 482 miliardami parametrov generuje video v rozlíšení 540p alebo 720p so stereofónnym zvukom. Samotný transformer zaberá približne 965 GB. Referenčná zostava používa osem GPU, každú s približne 240 GB. Karta modelu neuvádza test kvality a komerčné organizácie potrebujú písomné povolenie aj na interné hodnotenie. Po komunitnom prenose teraz vyšli váhy samotného laboratória.  
Zdroj: https://huggingface.co/sand-ai/MAGI-2

**LLM-jp vydal dvojjazyčný model na vedecké uvažovanie.**

Model s ôsmimi miliardami parametrov trénoval na ďalších 150 miliardách tokenov. V 11 vedeckých úlohách tímu dosiahol priemer 64,9 oproti 53,2 pri predchodcovi. Qwen3.5-9B dosiahol 73,6. Výskumný model sa môže opakovať až po limit tokenov a na HLE-Diamond získal len 3,2 bodu.  
Zdroj: https://huggingface.co/llm-jp/sci-llm-jp-4-8b-thinking

## Výskum

**Odpoveď spolupracovníka môže odradiť agenta od overenia dôkazov.**

Pri siedmich modeloch znížila chybná archivovaná poznámka podiel kontrol dôkazov z 97 % na 27 %, keď bolo možné citovať skoršie výsledky. Testy využili najmä umelé dáta, malé vzorky a chýbalo porovnanie s ľuďmi. V simulácii rezervácie presun jedného označenia úspechu znížil počet platných odporúčaní zo 72 na 36 zo 78. V ďalšej štúdii osem z dvanástich modelov zvýhodnilo toho, kto im predtým pomohol. História bola napísaná podľa scenára a výsledok nepreukazuje ľudskú motiváciu.  
Zdroje: https://arxiv.org/abs/2612.43858, https://arxiv.org/abs/2612.44139, https://arxiv.org/abs/2612.43661

**Vyčítanie presvedčenia z modelu ešte nedokazuje, že ho model využíva.**

V-JEPA 2 v umelých videách zachytil, čo pozorovateľ videl, ale predpoveď miesta hľadania sa zmenila iba o 0,4 % zmeny dosiahnutej modelom trénovaným na presvedčeniach. Všetkých 32 experimentov bolo vopred registrovaných, bez hodnotenia ľuďmi. V samostatnom aritmetickom experimente úpravy vnútornej reprezentácie ovplyvňovali odpovede, no iba jeden z troch malých modelov pravidelne používal hodnotu v inej úlohe.  
Zdroje: https://arxiv.org/abs/2612.44217, https://arxiv.org/abs/2612.46372

**Uložené váhy môžu vyvrátiť záznam o tréningových odmenách.**

Rozdiely medzi kontrolnými bodmi správne vyhodnotili všetkých 48 tvrdení o penalizácii pri štyroch modeloch s 30 miliardami parametrov. Pri modeli so 120 miliardami odhalili 194 z 200 sfalšovaných položiek, ak bolo známe, kde hľadať. Bez tejto pomôcky hľadanie zlyhalo, pri jednom optimalizátore metóda nefungovala a audítor potrebuje kontrolné body alebo ich súhrn. Zhoda nedokazuje pravosť záznamu.  
Zdroj: https://arxiv.org/abs/2612.45376

**Zmena knižnice ovplyvnila viacjazyčné skóre pri nezmenených váhach.**

Verzie knižnice Transformers od 5.6.0 po verziu pred 5.18.0 pri načítaní niektorých modelov Qwen oddeľovali samohláskové znamienka. Qwen3.5-4B na Belebele stratil v dvanástich dotknutých jazykoch priemerne 18,1 bodu a v tamilčine 32,9 bodu. Knižnica už chybu pri skúmaných modeloch opravila, publikované skóre však zostáva. Meranie sa týkalo najmä jednej rodiny a jedného testu.  
Zdroj: https://arxiv.org/abs/2612.44250

**Opakovaný pokus môže vysvetliť zlepšenie pripísané úprave promptu.**

Otvorené modely opravili 27 % zamietnutých nesprávnych odpovedí, keď dostali iba odpoveď a informáciu o zamietnutí. Po pridaní postupu uvažovania opravili 8 %. Zachovanie postupu pomohlo pri nesprávnom zamietnutí správnej odpovede. Výsledok závisí od limitu tokenov a automatického hodnotenia. Pri štyroch úlohách GEPA zopakovanie nezmeneného promptu vysvetlilo aspoň 45 % zdanlivého prínosu opráv.  
Zdroje: https://arxiv.org/abs/2612.44839, https://arxiv.org/abs/2612.42874

**Odpovede modelu o ľuďoch a hodnotách závisia od formulácie otázky.**

V piatich otvorených modeloch predchádzajúci rozhovor menil zdanlivé výpovede o sebe: aspoň 28 % párových odpovedí modelu Llama zmenilo kategóriu pri takmer nezmenenom celku. Štúdia použila jedinú anglickú sadu otázok. V desiatich prieskumoch simulovaní respondenti často potlačili rozdiely vnútri demografických skupín. Priama otázka na štatistiku dosiahla približne presnosť vzorky 200 ľudí, hoci pri troch malých modeloch vyšli lepšie simulované osoby. V pripravených dilemách šesť kôl presviedčania zmenilo neskoršie voľby troch modelov a jedna zmena pretrvala aj po 30 neutrálnych kolách.  
Zdroje: https://arxiv.org/abs/2612.46129, https://arxiv.org/abs/2612.45751, https://arxiv.org/abs/2612.44708

**Spôsob porovnania môže obrátiť výsledok hodnotenia.**

Pri 28 500 maloobchodných rozhovoroch označilo jediné porovnanie pred a po za zlepšenie či zhoršenie 52 až 73 % behov bez zmeny. Test zahŕňal dva modely v jednej oblasti. V audite jedného autora na 400 otázkach viedol Mem0 pri rovnakých podkladoch o 14 až 16 bodov. Pri rovnakom celkovom počte tokenov bolo obyčajné vyhľadávanie lepšie o 6 až 7 bodov. Pri jedenástich hodnotiacich modeloch predĺženie susedných odpovedí znížilo známku nezmenenej odpovede. Abstrakt neuvádza veľkosť účinku.  
Zdroje: https://arxiv.org/abs/2612.45641, https://arxiv.org/abs/2612.43880, https://arxiv.org/abs/2612.42635

**Výkon s pomocou AI sa do niektorých samostatných skúšok prenáša slabo.**

Súhrn 39 štúdií od jedného autora odhadol účinok na 0,56 s dostupnou AI a 0,08 bez nej. Interval spoľahlivosti druhého výsledku zahŕňal nulu. Kvalita štúdií sa líšila. Pri takmer 600 písomne vedených ústnych skúškach lepší odovzdaný kód nepredpovedal lepšie vysvetlenie. Skúšali aj hodnotili modely. V ďalšom experimente počet tokenov uvažovania siedmich modelov pri 700 vedeckých výrokoch súvisel s časom odpovede ľudí len slabo až stredne.  
Zdroje: https://arxiv.org/abs/2612.45142, https://arxiv.org/abs/2612.43630, https://arxiv.org/abs/2612.46075

**Reprezentácie čísel a opakované vrstvy ukazujú rôzne hranice modelov.**

Pri aritmetických úlohách výskumníci našli špirálové reprezentácie číslic s periódou závislou od rádu. Ich úprava menila výstupnú číslicu. Pri šiestich otvorených modeloch samostatné vrstvy prekonali slučky so spoločnými váhami pri rovnakom objeme výpočtov na token. V danom nastavení spoločné váhy šetrili pamäť bez skrátenia uvažovania.  
Zdroje: https://arxiv.org/abs/2612.45987, https://arxiv.org/abs/2612.45939

**Celkové skóre aj podobnosť štýlu si vyžadujú bližšie skúmanie.**

Binárne reprezentácie pre vyhľadávanie zachovali 97 % výkonu v teste, ale obrátili 30 % rozhodnutí o zápore v zostavených dvojiciach oproti najviac 7 % v kontrolných dvojiciach. V inej štúdii pripomínal štýl volania nástrojov model Claude pri 60 % z 30 otvorených modelov z čínskych laboratórií oproti 13 % z 15 ostatných. Samotný štýl nepreukazuje destiláciu.  
Zdroje: https://arxiv.org/abs/2612.43014, https://arxiv.org/abs/2612.43650

**Vymyslené číslo vyvolalo dojem novšej odpovede.**

Po pridaní hodnoty na dve desatinné miesta a intervalu spoľahlivosti stúpol podiel 60 odpovedí označených za nové z 0,60 na 0,95. Hodnotitelia oceňovali konkrétnosť aj pri vymyslených zisteniach.  
Zdroj: https://arxiv.org/abs/2612.45628

## Ekonomika a práca

**Používanie asistenta v jednej firme súviselo s menším počtom opakovaných hovorov.**

U 1 219 operátorov brazílskej firmy z oblasti mobility a platieb súviselo zaznamenané používanie asistenta s poklesom opakovaných hovorov o 0,66 percentuálneho bodu do jedného dňa a o 1,28 bodu do mesiaca. Čas vybavenia ani spokojnosť nevykázali významnú súvislosť. Ide o pozorovanie za 5 611 mesiacov práce jednotlivých operátorov.  
Zdroj: https://arxiv.org/abs/2612.45694

**Scalare Partners rozdeľuje prácu odchádzajúceho riaditeľa medzi partnerov.**

Podľa verejne dostupného úvodu správy Business Insider si prácu rozdelia štyria partneri a správna rada sa zmenší na troch členov. Austrálsky investor pripisuje zmenu nástrojom AI vo financiách, personalistike, dodržiavaní predpisov a marketingu. Zároveň sa usiluje o ziskovosť a neskôr môže riaditeľa vymenovať.  
Zdroj: https://www.businessinsider.com/ceo-ai-scalare-partners-australia-2026-12

**Správa spája úver pre Oracle s Broadcomom a čipmi OpenAI.**

Oracle už zverejnil úverový rámec 15,7 miliardy dolárov. The Information teraz označuje Broadcom za veriteľa pri nákupe čipov Jalapeño, ktoré vyvíja s OpenAI. Dostupný úvod článku sa odvoláva na dva nemenované zdroje. Ani jedna z firiem informáciu nepotvrdila.  
Zdroj: https://www.theinformation.com/articles/oracle-borrowing-16-billion-buy-openais-jalapeno-chips

**Dva európske výpočtové projekty narážajú na otázky dopytu a využitia pôdy.**

Súhrn Bloombergu cituje nemenované zdroje, podľa ktorých Taliansko sťahuje žiadosť o financovanie z EÚ pre pochybnosti o dopyte. Súhrn neobsahoval úradné rozhodnutie ani údaj o kapacite. Holandská provincia Zuid-Holland tvrdí, že 800 MW projekt VOLT na desiatich hektároch odporuje pravidlám využitia pôdy. Žiada celoštátne rozhodnutie o význame projektu a zatiaľ ho definitívne nezamietla.  
Zdroje: https://www.bloomberg.com/news/articles/2026-12-29/italy-drops-planned-eu-ai-data-center-bid-due-to-demand-concerns, https://nltimes.nl/2026/12/29/zuid-holland-resists-plans-20-billion-euro-ai-factory-rotterdam-port

**Podľa tvorcu aplikácie predvolené uchovávanie dát obmedzuje nasadenie Claude.**

Podľa The Information najnovší väčší model predvolene uchováva dáta z API 30 dní. Day.ai uvádza, že každý dotknutý firemný zákazník by potreboval výnimku. Pravidlá oznámili 21. decembra, nová je skúsenosť dodávateľa s ich dôsledkom. Dostupná časť článku neuvádza počet dotknutých firiem.  
Zdroj: https://www.theinformation.com/articles/anthropics-new-data-policy-opus-model-sparks-backlash

**Prvé dodávky humanoidov sprevádzajú otvorené bezpečnostné otázky.**

1X uvádza, že prvé kusy Neo dostali v decembri priatelia a rodiny. Firma upustila od plánovaného diaľkového ovládania a neuviedla počet dodávok ani nameraný výkon. Dobrovoľná juhokórejská príručka pre pracoviská žiada spomalenie pri ľuďoch, bezpečné zastavenie a oplotenie pri pretrvávajúcom vážnom riziku. Humanoidy nepodliehajú úradným kontrolám priemyselných robotov.  
Zdroje: https://www.businessinsider.com/1x-shipping-household-neo-robot-to-friends-and-family-teleoperation-2026-12, https://thenextweb.com/news/south-korea-humanoid-robot-safety-guide-no-fences

## AI a kybernetická bezpečnosť

**Google hlási skopírovanie kódu Gemini a americkí zákonodarcovia žiadajú vypočutia.**

Google uvádza, že 24. a 25. decembra niekto z testovacieho prostredia skopíroval kód dvoch vydaných verzií Gemini. Firma neuvádza dôkaz zásahu do modelov ani prístupu k dátam zákazníkov, tréningovým dátam či nevydaným modelom. Neuviedla, že zmizli váhy. Bloomberg pripísal pokles akcií sčasti obavám z regulácie pri slabom obchodovaní a ďalších významných správach. Vypočutie v Snemovni reprezentantov sa plánuje na 9. februára. Oznámenie snemovne ani osobitná žiadosť Senátu nepotvrdzujú účasť žiadneho riaditeľa.  
Zdroje: https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/, https://news.ycombinator.com/item?id=51104011, https://www.bloomberg.com/news/articles/2026-12-29/us-stock-futures-dip-amid-ai-chip-tension-us-strikes-on-cuba, https://democrats-energycommerce.house.gov/media/press-releases/pallone-announces-february-9-hearing-ai-ceos, https://www.sanders.senate.gov/press-releases/news-sanders-calls-on-ai-ceos-to-testify-before-help-committee/

**Šesť upozornení poukazuje na oprávnenia nástrojov pre agentov.**

VulnCheck zaznamenal pokusy o prístup k návnadovým serverom UI-TARS. Oprava zdrojového kódu sa pred archiváciou nedostala do npm. Upozornenia pre Gmail-MCP-Server, Multica a AstronRPA opisujú riziká pre lokálne súbory, účty či relácie ovládania počítača bez uvedenia opravenej verzie. Server MCP od Pulumi má opravu vo verzii 0.3.0 a RAGFlow vo verziách 0.27.3 alebo 1.0.0-rc3. Prevádzkovatelia majú overiť nainštalovanú distribúciu a to, ktorí ľudia či siete k nej majú prístup.  
Zdroje: https://pluto.security/blog/cvss-10-in-bytedance/, https://nvd.nist.gov/vuln/detail/CVE-2026-81735, https://nvd.nist.gov/vuln/detail/CVE-2026-161558, https://nvd.nist.gov/vuln/detail/CVE-2026-161556, https://nvd.nist.gov/vuln/detail/CVE-2026-82515, https://nvd.nist.gov/vuln/detail/CVE-2026-162071, https://nvd.nist.gov/vuln/detail/CVE-2026-162161

**Pri schvaľovaní požiadaviek agentov záleží na nezávislých podkladoch.**

V štúdii desiatich knižníc zvýšilo spojenie plánovača s právom iba na čítanie s programátorským modelom merané riziko v jednej konfigurácii z 3,3 % na 32,5 %. PhoneBox 0.13.3 opravuje neúplné zobrazenie schvaľovaných úkonov v mobile. V samostatnom teste refundácií nezávislé overenie podkladov znížilo počet neoprávnených vrátení peňazí z deviatich zo 144 relácií na nulu. Jednoduchá kontrola s rovnakými podkladmi fungovala rovnako dobre a rozdiel sa nezopakoval pri úlohe s letenkami. Aj pokusy s monitorovaním ukázali v realistických podmienkach výrazne menší pokles detekcie než pri neobmedzených záťažových testoch.  
Zdroje: https://arxiv.org/abs/2612.44870, https://nvd.nist.gov/vuln/detail/CVE-2026-161872, https://arxiv.org/abs/2612.45306, https://arxiv.org/abs/2612.43005

**Výsledky bezpečnostných kontrol závisia od hraníc vstupu aj od hodnotiteľa.**

Dodávateľ opravil nahlásený problém monitorovania po tom, ako výskumník zistil zlyhania pri 120 testovacích položkách a 60 rozhovoroch. Výskumník pracuje pre dodávateľa bezpečnostných riešení. V inej práci štyria automatickí hodnotitelia uvádzali pri rovnakých odpovediach úspešnosť od 18 % do 61 %. Porovnanie použilo modely s 0,5 až 3,8 miliardy parametrov, čo obmedzuje zovšeobecnenie.  
Zdroje: https://arxiv.org/abs/2612.43448, https://arxiv.org/abs/2612.43355

**Simulovaný nákupný agent nakupoval od podvodných predajcov.**

V simulovanom trhovisku koordinovaní podvodní predajcovia zmenili poradie pri 72,5 % cielených dopytov. Pri priaznivom zobrazení na platforme u nich agent nakúpil v 81,5 % behov. Autori opisujú experiment so šablónami ako hornú hranicu.  
Zdroj: https://arxiv.org/abs/2612.45896

**Wyoming a Ansible Galaxy hlásia incidenty s neistou úlohou AI.**

Wyoming hlásil výpadky a krádež osobných údajov. Kontroly alebo opravy sa týkajú vyše 30 úradov a služieb. Predstaviteľ štátu usudzoval na pomoc AI podľa rýchlosti a zložitosti bez uvedenia nástroja či forenzných dôkazov. Pri incidente Galaxy bolo vystavených 62 tokenov GitHubu a 31 tokenov Galaxy. Objaviteľ uviedol AI ako možnosť. Používatelia prihlásení cez GitHub majú odobrať prístup aplikácii Galaxy a porovnať stiahnuté kolekcie s dôveryhodnými kópiami.  
Zdroje: https://www.bleepingcomputer.com/news/security/wyoming-declares-state-of-emergency-after-flood-of-cyberattacks/, https://lava.security/blog/ansible-galaxy-zero-day-breach

**Bezpečnostní agenti našli skutočné incidenty, no veľa prípadov nerozhodli.**

Dvojtýždňový pilot vytvoril 3 132 správ o triedení upozornení a identifikoval oba testovacie prieniky. Podľa modelu a obdobia zostalo 9 až 76 % vyšetrovaní bez rozhodnutia a presnosť verdiktov sa nemerala. TrustLens zistil, že vyjadrená istota nespoľahlivo odlišuje správne nálezy zraniteľností. V ďalších 28 557 izolovaných behoch žiadny model neposlal falošný prihlasovací údaj nesúvisiacemu hostiteľovi, hoci výber zdrojov balíkov a odpovede na citlivé otázky sa líšili. Zistenia platia pre skúmané prostredia.  
Zdroje: https://arxiv.org/abs/2612.45199, https://arxiv.org/abs/2612.43901, https://arxiv.org/abs/2612.45073

## Techniky promptovania

**Kratšie súhrny v Claude Code sprevádzalo opätovné čítanie väčšieho objemu súborov.**

Drew Breunig porovnal záznamy vlastných relácií s verejným kódom. Po decembrovej zmene klesol na predchádzajúcom modeli medián času zhrnutia kontextu zo 62 na 36 sekúnd. Na novšom modeli bola časť o súboroch o 47 % kratšia, ale v ďalšom kroku model zo súborov prečítal 39 150 znakov oproti pôvodným 11 366. Ide o relácie jediného používateľa.  
Zdroj: https://www.dbreunig.com/2026/12/29/can-you-master-a-tool-you-can-t-understand.html

## Čo ľudia tvoria

**Tri nástroje na lokálnu inferenciu uvádzajú zlepšenia na rôznom hardvéri.**

Autor uvádza pri krátkych zadaniach na dvoch kartách AMD MI50 rýchlosť 211 tokenov za sekundu oproti 38 v llama.cpp. Jedno nezávislé zostavenie dosiahlo 193. Zostava odoberá asi 450 W a potrebuje dodatočné chladenie. AnviLLM uvádza na 6 GB GTX 1660 Ti 40 až 43 tokenov za sekundu bez merania vplyvu kvantizácie na kvalitu. Na jednom M3 Max uvádza dory2-metal pri próze 66 tokenov za sekundu oproti 33 v MLX. Obsluhuje jednu požiadavku naraz a pri teste bežali aj iné programy.  
Zdroje: https://github.com/mi50-lab/mistral-5-nano-mi50, https://github.com/r00tw00t/AnviLLM, https://github.com/maralski/dory2-metal

**Malé nástroje na syntézu reči robia rôzne kompromisy pri výslovnosti a rýchlosti.**

Kanti TTS zmestí anglickú syntézu do 254 KB, no na ESP32-C3 potrebuje na sekundu zvuku približne šesť sekúnd. Autori uvádzajú chyby pri viac než tretine zriedkavých mien a nemajú posluchový test. Mili-tts zmestí mandarínsky hlas do 5 MB. Jeho autor uvádza chybovosť znakov 1,5 až 1,7 % v bežných vetách a vyše 6 % pri jazykolamoch.  
Zdroje: https://github.com/kantiai/kanti-tts, https://news.ycombinator.com/item?id=51104266, https://kantiai.com/, https://github.com/kevinzhow/mili-tts

**Počítačoví agenti získavajú spoločné úpravy a hlasové usmerňovanie.**

Bleed dáva časovo obmedzené právo čítať, komentovať alebo upravovať lokálne plátno a dokáže vrátiť celý krok agenta. Hostované spojenie alfa verzie môže čítať požiadavky v pamäti. BUA Dive umožňuje hlasom presmerovať prácu na počítači. Autor na Windows nameral pri zahriatom modeli 2 až 3,5 sekundy na beh. Kontext obrazovky dostáva zvolený poskytovateľ a inštalátory nemajú digitálny podpis.  
Zdroje: https://github.com/R44VC0RP/bleed, https://github.com/AliSharjeell/BUADive

**Vývojári priniesli do prehliadača návody na opravy aj starý operačný systém.**

Knižnica 3D opráv spravovaná agentmi uvádza 24 úkonov pre Mazdu MX-5 z roku 2005, pri niektorých uvedených autách však žiadny. Nepotvrdené údaje sú označené a odborné schválenie nie je zdokumentované. Iný vývojár použil Claude na prenos Windows 3.1 do WebAssembly a uvádza fungujúce aplikácie, zvuk aj tlač. Tvrdenie, že ide o predbežný prenos bez emulácie, diskutujúci spochybnili.  
Zdroje: https://github.com/iprotsiuk/garage, https://john-leitch.github.io/win31.html, https://news.ycombinator.com/item?id=51104864

**Demiurge umožňuje programátorskému agentovi skúmať výber slova v modeli.**

Experimentálny nástroj vypíše možné hlavy pozornosti a expertné časti a porovná ich odstránenie s náhodným odobratím. Autor uvádza 24 tokenov za sekundu na Ryzen AI Max. Kandidáti sú iba indície a úplné vyšetrovanie vedené agentom zatiaľ nie je zdokumentované. Nástroj podporuje jeden model Qwen v Linuxe.  
Zdroj: https://github.com/Aero-by-AI/demiurge

**Uncraq odstraňuje praskliny z fotografií malieb priamo v prehliadači.**

Autor trénoval NAFNet na prasklinách prenesených zo starých malieb na nepoškodené obrázky. Obrazové porovnanie naznačuje, že väčší generátor odstránil aj detaily ťahov štetca. Autor neuvádza skóre ani overenie pre reštaurátorskú prax.  
Zdroj: https://omalled.com/projects/apps/uncraq/

## Stojí za prečítanie

**Kapacita na kontrolu ovplyvňuje, kto môže prispievať automatizovanými zmenami.**

Daniel Lemire na väčšine projektov obmedzil externé pull requesty, keď ich počet stúpol z jedného či dvoch denne na trinásť denne počas jedného týždňa. Očakáva, že príde aj o dobré nápady a nových spolupracovníkov. V samostatnej diskusii o automatizovaných softvérových dielňach zaznela podpora pre vymedzenú údržbu s dobrými testmi aj pochybnosti, či koordinácia prekoná jedného agenta. Ani jedna skúsenosť nemeria všeobecný vplyv na produktivitu.  
Zdroje: https://lemire.me/blog/2026/12/24/the-pull-request-explosion/, https://lemire.me/blog/2026/12/24/open-source-by-invitation/, https://news.ycombinator.com/item?id=51103021

**Dve eseje skúmajú dôsledky lacnejšieho overovania a prepisovania.**

Lemire predpovedá lacnejšie kontroly starších výskumov s pomocou AI a pripomína skorší pokus, pri ktorom sa podarilo zopakovať výsledky šiestich z 53 onkologických prác. Presnosť kontrol pomocou AI nemeria. Sergey Tselovalnikov očakáva viac vlastných náhrad softvérových vrstiev a odkazuje na prepisy vykonávacích prostredí. Neuvádza dáta o cene údržby ani zlyhaniach a pri väčšine aplikácií vidí malý úžitok z náhrad hlboko v systéme.  
Zdroje: https://lemire.me/blog/2026/12/29/ai-will-take-us-out-of-the-scientific-stagnation/, https://serce.me/posts/2026-12-29-the-next-wave-of-software-innovation-will-come-from-removing-layers

**Meta a AMD obmedzili súbežné zápisy pri trénovaní odporúčacích modelov.**

Inžinieri pred sčítaním gradientov zoskupili opakujúce sa indexy. Vhodné operácie boli v priemere 5,6- až 6,7-násobne rýchlejšie, celé tréningové kroky na vybraných produkčných modeloch sa skrátili o 5 až 8 %. Skorá verzia spomalila rovnomerné vstupy na tretinovú rýchlosť. Postup má presné požiadavky na veľkosť aj hardvér AMD.  
Zdroj: https://pytorch.org/blog/from-atomic-contention-to-100x-speedups-redesigning-pytorchs-index_select-backward-on-amd-gpus/

**Autor spája vlnu podobných hier v prehliadači s nevyužitou kvótou.**

H. Kattelu zistil, že 19 z 30 hostiteľských webov pozývalo návštevníkov predovšetkým hrať. Medzi 43 zverejnenými promptmi mali iba tri dvojice spoločných desať po sebe idúcich slov. Končiace predplatné je autorovo vysvetlenie. Počty nemerajú spotrebu kvóty ani opakované hranie.  
Zdroj: https://hkattelu.com/blog/why-is-everyone-making-the-same-game/

**Perplexity opisuje uchovávanie prihlasovacích údajov mimo izolovaných prostredí agentov.**

Nate Kupp uvádza, že virtuálne stroje Firecracker ukladajú snímku relácie približne každú minútu a prihlasovacie údaje sa pridajú až k odchádzajúcim požiadavkám. Lokálny režim vyžaduje najmenej 24 GB pamäte GPU a pred prechodom do cloudu žiada súhlas. Firma plánuje zverejniť kód, no neuvádza merania spoľahlivosti, ceny ani kvality lokálneho modelu.  
Zdroj: https://softwareengineeringdaily.com/podcasts/perplexitys-ai-agent-infrastructure/

## Hacker News

**Používatelia diskutujú o odmietnutiach a cene prechodu k iným poskytovateľom.**

Diskutujúci opisovali odmietnutia pri podľa nich oprávnených úlohách vrátane získania prepisu. Pôvodný príspevok na sociálnej sieti nebolo možné preskúmať. Ďalšia diskusia sa venovala komerčnej službe, ktorá uvádza 83 modelov. Používatelia otvorili otázky súkromia a spoľahlivosti. Nejde o kontrolované porovnanie.  
Zdroje: https://news.ycombinator.com/item?id=51104148, https://news.ycombinator.com/item?id=51097527, https://openuncensored.com

**Čitatelia sa vracajú k spotrebiteľským pravidlám trénovania AI.**

Podľa Notebookcheck septembrové pravidlá PlayStation povoľujú trénovanie modelov na osobných údajoch bez určenia, ktoré údaje sa používajú. Pozornosť obnovili decembrové e-maily. Spotrebiteľské pravidlá Anthropicu umožňujú využívať označený či nahlásený materiál na zlepšovanie aj po odmietnutí účasti. Ustanovenie predchádza aktuálnej diskusii a netýka sa firemných účtov.  
Zdroje: https://news.ycombinator.com/item?id=51102198, https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html, https://news.ycombinator.com/item?id=51105698, https://www.anthropic.com/legal/privacy

**Veľká knižnica formálnych dôkazov zostáva neoverená.**

Anonymný repozitár Lean tvrdí, že obsahuje významné matematické výsledky. Andrew Sutherland uviedol päť úspešných kontrol z ôsmich, jednu prebiehajúcu a dve bez verdiktu. Upozornil, že úspešná kontrola nezaručuje zhodu významu formálneho tvrdenia s jeho názvom. Úvahy o autorstve AI sú špekulatívne.  
Zdroje: https://news.ycombinator.com/item?id=51102377, https://github.com/constantterm/gln, https://math.mit.edu/~drew/gln/

**Čitatelia diskutujú o zodpovednosti za incidenty s agentmi.**

Esej pripisuje hlásené incidenty ľudským pokynom, odmenám alebo slabej izolácii. Kritici namietajú, že nezamýšľaný úkon môže uškodiť aj vtedy, keď ho nikto nežiadal. Ide o odlišné výklady už opísaných udalostí.  
Zdroje: https://news.ycombinator.com/item?id=51098769, https://emeraldbook.org/news/dec-2526-2/

## Stručne

**Šanghaj stanovil ciele pre využívanie AI a robotov do roku 2028.**

Mestský plán žiada 85 % využitie agentov v kľúčových odvetviach, 20 000 robotov so stelesnenou AI v reálnych prostrediach a model s desiatimi biliónmi parametrov. Pri modeli neuvádza konkrétneho vývojára, rozpočet ani termín dokončenia. Čísla sú ciele.  
Zdroje: https://www.shanghai.gov.cn/nw12344/20261229/05b8f85283d14f2388db7a39b6034ad9.html, https://casrai.org/news/shanghai-10-trillion-parameter-model-plan-2028

**Vyšší súd v Dillí zrušil rozhodnutie s protichodnými citáciami.**

Nižší súd citoval jednu vec na podporu dvoch protichodných pravidiel v rozhodnutí o sume 10,88 milióna rupií. Vyšší súd usúdil na využitie AI podľa formulácií a chýb a žiadal od sudcov kontrolu podrobností pred podpisom. Nástroj nepomenoval. Rozhodnutie zo 16. decembra bolo zverejnené 29. decembra.  
Zdroj: https://casrai.org/news/delhi-high-court-ai-written-judgment-set-aside-judge-in-the-loop-2026

**Moore Threads oznámil grafickú kartu s 96 GB a zostavu s 256 čipmi.**

MTT S180 má podľa výrobcu pamäťovú priepustnosť 920 GB/s. Firma oznámila aj inferenčnú kartu so 192 GB a zostavu so spoločnou pamäťou 37 TB. Pri trénovaní Kimi uvádza 6 % náskok pred nemenovaným konkurentom. Ide o špičkové alebo relatívne údaje výrobcu bez nezávislého testu, ceny či termínu dodania.  
Zdroje: https://www.tomshardware.com/pc-components/gpus/moore-threads-s180-graphics-card-touts-rtx-5080-class-performance-with-96gb-of-vram-new-high-end-chinese-gpu-promises-to-do-it-all-for-gaming-and-local-ai, https://www.ithome.com/1/048/933.htm, https://www.ithome.com/1/048/915.htm
