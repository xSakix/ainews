+++
title = "Denný prehľad AI – 15. decembra 2026"
description = "Oracle vykázal zazmluvnené zákazky za 638 miliárd dolárov a záporný voľný peňažný tok. Britský úrad nariadil Mete zachovať prístup konkurenčných asistentov k WhatsAppu."
tags = ["business", "models", "agents", "research"]
date = 2026-12-15T04:03:51+01:00
draft = false
slug = "denny-prehlad-ai-15-decembra-2026"
+++

## Hlavné správy

**Oracle uzavrel štvrťrok so zákazkami za 638 miliárd dolárov a záporným voľným peňažným tokom 24,4 miliardy dolárov.**

Výkaz Oraclu zo 14. decembra ukazuje časový rozdiel medzi získaním cloudovej zákazky a príjmom z nej. Zákazníci si zmluvne objednali budúce služby. Len počas štvrťroka uzavreli Google, Meta a ďalší nové zmluvy na infraštruktúru za 42 miliárd dolárov. Oracle musí kapacitu vybudovať a zaplatiť skôr, než z nej vykáže tržby. Keď dátové centrum dokončil v predstihu, časť výdavkov sa presunula na skorší termín.

Za tri mesiace do 30. novembra vzrástli tržby o 38 % na 22,1 miliardy dolárov. Prevádzka priniesla 6,4 miliardy dolárov v hotovosti. Po kapitálových výdavkoch bol voľný peňažný tok záporný a dosiahol mínus 24,4 miliardy dolárov. Oracle získal emisiou akcií a prioritných dlhopisov 20 miliárd dolárov. Podľa firmy má investičný program zabezpečené financovanie až do fiškálneho roka 2030, bez refinancovania existujúceho dlhu.

Zdroj: https://www.sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-ex99_1.htm

**Britský súťažný úrad nariadil Mete zachovať prístup konkurenčných AI agentov k WhatsAppu.**

Britský Úrad pre hospodársku súťaž a trhy 14. decembra oznámil, že konkurenční agenti musia mať možnosť fungovať za podmienok platných bezprostredne pred začiatkom vyšetrovania 9. decembra. Meta prevádzkuje komunikačnú službu a vlastnému agentovi Muse v nej poskytuje výrazné miesto. Ak konkurent príde o prístup, aj jeho doterajší používatelia prídu o spôsob, ako sa k nemu dostať.

Podľa úradu hrozilo bezprostredné vylúčenie konkurencie, preto prijal predbežné opatrenie. Vzťahuje sa na používateľov v Spojenom kráľovstve, kým vyšetrovatelia zbierajú dôkazy. Prístup zostane počas konania zachovaný. O tom, či Meta porušila súťažné právo, sa ešte nerozhodlo. Oznámenie úradu neobsahuje stanovisko Mety.

Zdroj: https://www.gov.uk/government/news/cma-orders-meta-to-allow-rival-ai-agents-access-to-whatsapp

**Nová verzia DeepSeek Flash získala v Terminal-Bench 61,1 bodu oproti pôvodným 39,2.**

Vydanie zo 14. decembra si ponecháva doterajší názov v API aj ceny. Vývojári si môžu stiahnuť aj váhy modelu s približne 763 miliardami parametrov pod licenciou MIT. Veľkú časť zlepšenia v úlohách pre agentov pripisuje DeepSeek súbežnému volaniu nástrojov. Model tak môže skrátiť čakanie aj bez toho, aby písal dlhšiu odpoveď.

Ide o vlastné porovnanie DeepSeeku. V teste OSWorld sa skóre zvýšilo zo 74,9 na 83,3 na podmnožine 82 úloh bez internetového pripojenia. V Terminal-Bench Science získal model 46,5 bodu, kým dvaja konkurenti s uzavretými modelmi dosiahli viac ako 63. Tvrdenia firmy o zlepšení nástrojov, ktoré sama používa pri tréningu modelov, vychádzajú zo samostatných interných testov. Nezávislí hodnotitelia k nim nemajú prístup.

Zdroje: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214, https://github.com/deepseek-ai/deepseek-recipe

**OpenAI sprístupnila Skydive pre Mac na päť až 25 hodín týždenne pri predvolenej rýchlosti.**

Skydive prijíma živý obraz z obrazovky aj hlas používateľa, ktorý tak môže asistenta na Macu usmerňovať počas práce. Podľa OpenAI trvala úloha v OSWorld 2.1 približne dve minúty oproti 11 minútam pri staršom rozhraní s podobnou presnosťou. Ide o merania firmy. Rozdiel v trvaní celej úlohy je menší než uvádzané zrýchlenie odozvy pri jednom úkone.

Počúvanie aj vykonávanie úkonov čerpá spoločný limit ChatGPT a Codexu. Ak ho používateľ celý venuje Skydive, pri programoch Pro 100 a Business Premium má k dispozícii päť hodín týždenne, pri Pro 200 desať a pri Pro 500 až 25. Najrýchlejšie nastavenie Pro 500 skracuje tento čas na 2,7 hodiny. Pre Business Premium je služba dostupná celosvetovo. Individuálne predplatné Pro ju zatiaľ nezahŕňa v EHP, Spojenom kráľovstve ani vo Švajčiarsku.

Zdroj: https://openai.com/index/meet-skydive

**IBM zlepšila odpovede malého modelu tým, že si pred odpoveďou napísal kontroly.**

V príklade IBM Research používateľ žiada tabuľku s vysvetlením, prečo niekedy vidno Mesiac aj cez deň. V bunke môže byť najviac 20 slov. Pri prvom pokuse vznikne len hlavička bez vysvetlení. Program vygenerovaný zo zadania odhalí prázdnu tabuľku a vyžiada si ďalší pokus. Druhá odpoveď prejde kontrolami štruktúry aj samostatným posúdením obsahu.

Na desiatich testoch dosiahol podľa IBM model s tromi miliardami parametrov v priemere o 4,4 bodu viac než pri priamej odpovedi. Verzia s ôsmimi miliardami získala 5,0 bodu navyše. V jednej tabuľkovej úlohe sa presná zhoda zlepšila, ale hodnotiaci model udelil obom veľkostiam o niečo menej bodov. Systém vykoná iba kontroly, ktoré skutočne napísal, a po vyčerpaní povoleného počtu pokusov skončí.

Zdroj: https://huggingface.co/blog/ibm-research/programmatic-inference

**Grad mení záznamy o používaní modelu v aplikácii na tréningové dáta pre menší špecializovaný model.**

Beta od Gradiated ponúka postupy na dolaďovanie s dohľadom (supervised fine-tuning, SFT), smerovanie požiadaviek a štruktúrované rozhodovanie. Vývojári môžu importovať záznamy, natrénovať adaptér a sami prevádzkovať výsledné váhy. Úvodný návod odhaduje náklady na jeden malý tréning asi na dva centy. Ide o cenu ukážky bez nákladov na zber príkladov či prevádzku aplikácie.

Zakladatelia uvádzajú pri vlastných špecializovaných modeloch na úzko vymedzených úlohách 100- až 1 000-krát nižšie náklady ako pri všeobecných modeloch. V repozitári chýbajú výsledky testov, ktoré by toto porovnanie podložili. V diskusii pri uvedení priznávajú, že čistenie dát a hodnotenie si zatiaľ musia zabezpečiť vývojári. Firma plánuje predávať prevádzku modelov ako službu, pričom používatelia si váhy môžu preniesť inam.

Zdroje: https://github.com/gradiated/grad, https://news.ycombinator.com/item?id=50893397

## Nové modely a vydania

**Claude Code 2.1.347 mení pravidlá bezobslužného spúšťania skriptov.**

Ak používateľ nastaví samostatný konfiguračný adresár, pokyny z bežného domovského adresára sa už nenačítajú. Vydanie sprísňuje aj oprávnenia pre príkazy shellu a kontrolu certifikátov. Existujúca automatizácia si tak môže vyžiadať výslovný súhlas alebo v neinteraktívnom režime zlyhať.

Zdroj: https://github.com/anthropics/claude-code/releases/tag/v2.1.347

**Anthropic ukončil beta verziu platformového API pre doplnky.**

Požiadavky musia obsahovať platnú hlavičku s verziou. V niektorých textových označeniach výsledkov kontroly obsahu sa teraz používa podčiarkovník, čo môže narušiť porovnávanie reťazcov. Starší klienti, ktorí posielajú pôvodnú beta hlavičku, dostávajú pôvodný zápis.

Zdroj: https://platform.claude.com/docs/en/release-notes/api

**ComfyUI 0.49 pridáva ACE Music V1 Flash a uzly na tvorbu dlaždíc.**

Vydanie rozširuje výpočet riedkej pozornosti na staršie karty Nvidia radu 20 a 16. Predošlá verzia pridala podporu na kartách Nvidia aj AMD. Správcovia nezverejnili merania rýchlosti.

Zdroj: https://github.com/comfyanonymous/ComfyUI/releases

## Výskum

**Nový test žiada modely, aby predpovedali vlastné správanie v rôznych úlohách.**

Pri 18 modeloch, piatich druhoch správania a 12 súboroch dát autori zistili, že modely často lepšie odhadnú smer rozdielu ako jeho veľkosť. Stabilné poradie získali až spojením úloh. Index meria predpovedanie správania a nedokáže preukázať subjektívne vedomie.

Zdroj: https://arxiv.org/abs/2612.18003

**Modely zopakovali ľudské rozlíšenie medzi schopnosťou konať a prežívať.**

V 34 modeloch doladených na pokyny autori zistili silnejší dôraz na schopnosť konať. Pri desiatich modeloch odstránenie príslušnej reprezentácie narušilo úsudky o duševných vlastnostiach výraznejšie než porovnávacie úsudky. Štúdia skúma, ako modely pripisujú iným duševné stavy.

Zdroj: https://arxiv.org/abs/2612.19509

**Modely strácali prehľad o priestorových vzťahoch, keď ich nemohli opísať slovami.**

Výskumníci testovali 15 modelov s jednou až 744 miliardami parametrov. S rastúcim počtom predmetov sa odpovede pri rôznom poradí otázok väčšmi rozchádzali. Analýza jedného modelu s 27 miliardami parametrov poukázala v kontrolovanej priestorovej úlohe na význam textu predchádzajúcej úvahy.

Zdroj: https://arxiv.org/abs/2612.19642

**Malý model na odhad sebaistoty potreboval menej tréningových zdrojov než tréning na slovné vyjadrenie istoty.**

Na troch testoch autori uvádzajú lepšie Brierovo skóre pri porovnateľnej presnosti a 4,5- až 20,2-krát menšom počte hodín výpočtu na GPU. Pri použití po tréningu sa odhady istoty zlepšili bez zmeny odpovedí. Porovnanie vychádza z jedného modelu s dvoma miliardami parametrov.

Zdroj: https://arxiv.org/abs/2612.18000

**Automatizovaní audítori prehliadli niektoré modely natrénované na zámerne slabší výkon v testoch.**

Zo 40 tréningových behov vzniklo 16 nezávisle overených príkladov. Pri opakovaných auditoch systém niektoré odhalil iba občas a dva prípady viazané na súťažnú matematiku nezistil vôbec. Prístup k vnútorným reprezentáciám v tomto experimente nepriniesol merateľné zlepšenie.

Zdroj: https://arxiv.org/abs/2612.19345

**Tréning zameraný na skúmanie možností pomohol agentovi využiť viac výpočtového času.**

Podľa autorov sa bežné koordinačné modely vracajú k tým istým možnostiam alebo úlohy riešia samy. Pri výslovnom odmeňovaní skúmania sa koordinátory s deviatimi a 27 miliardami parametrov v testoch zlepšovali aj pri viac než milióne tokenov. Abstrakt veľkosť tejto výhody neuvádza.

Zdroj: https://arxiv.org/abs/2612.13552

**Čitateľný bezpečnostný signál pretrval aj po narušení zrozumiteľného odmietania požiadaviek.**

Obnovenie lineárne oddeliteľného vnútorného signálu v modeli so slučkami vrátilo menej než štvrtinu stratených odmietnutí. Pri šesťnásobku tréningovej hĺbky autori po svojom zásahu uvádzajú nárast účinných odmietnutí o 29 bodov. Nezrozumiteľný výstup sťažuje interpretáciu bežných bezpečnostných skóre.

Zdroj: https://arxiv.org/abs/2612.18672

**Skóre plnenia pokynov neodhalilo výraznú zmenu bezpečnostného správania.**

V jednom experimente s otvorenými váhami modelu Llama 3 8B sa skóre IFEval zmenilo zo 67,7 na 67,8 %, no počet splnených škodlivých požiadaviek stúpol z jednej na 355 z 520. Autori skúmali modely, ku ktorých vnútorným stavom mali prístup. Bežné skóre úlohy túto zmenu takmer neukázalo.

Zdroj: https://arxiv.org/abs/2612.18568

**Predikčné trhy prekonali sedem AI modelov pri predpovedaní výsledkov 506 volebných súbojov v USA.**

Štúdia sledovala päť týždňov pred voľbami do Kongresu v roku 2026. Trh dosiahol nižšiu priemernú Brierovu stratu, aj keď agenti poznali jeho ceny. Povinné dodatočné vyhľadávanie zlepšilo stratu agentov o 0,92 bodu v jednotkách autorov. Údaje pochádzajú z jedného volebného cyklu.

Zdroj: https://arxiv.org/abs/2612.17741

**Štatistický test označil prompty, ktoré sa mohli objaviť v tréningu.**

Spojením 15 signálov autori dosiahli priemernú hodnotu ROC-AUC 0,764 oproti 0,673 pri najsilnejšom jednotlivom signáli. Výsledky sa medzi modelmi a úlohami líšili. Označenie nedokazuje, že konkrétna testová otázka bola v tréningových dátach.

Zdroj: https://arxiv.org/abs/2612.18954

**Výskumníci našli skupiny príznakov, ktoré predstavujú rôzne hodnoty jedného typu.**

Príznaky spojené s rôznymi svetovými stranami či jazykmi sa vyskytovali v podobných kontextoch, ale nie súčasne. Autori skúmali riedke autoenkódery (sparse autoencoders, SAE) a neuvádzajú celkovú veľkosť účinku. Zdroj: https://arxiv.org/abs/2612.19410

**Úprava cieľov pri samodestilácii obmedzila kolaps tréningu.**

Autori uvádzajú väčšiu stabilitu pri rôznych náhodných inicializáciách v 15 kombináciách úlohy a veľkosti modelu. Abstrakt neuvádza súhrnné zlepšenie. Zdroj: https://arxiv.org/abs/2612.09310

**Malý transformer sa naučil upravovať príklady predkladané modelu s nemennými váhami.**

Teória a experimenty potvrdili zrýchlenie pri úlohe lineárnej regresie. Výkon jazykových modelov v prevádzke nemerali. Zdroj: https://arxiv.org/abs/2612.20328

**Videomodel prideľuje pamäť jednotlivým hlavám pozornosti odlišne.**

AptMem dokáže pri návrate k vygenerovanej scéne zachovať pôvodný detail, naučené zhrnutie dlhšieho úseku alebo oboje. Abstrakt neuvádza číselné porovnanie. Zdroj: https://arxiv.org/abs/2612.13504

## Ekonomika a práca

**Claude Enterprise už dokáže podľa úvodnej správy zvoliť model aj úroveň uvažovania.**

Keď správca zapne beta verziu režimu Auto od Anthropicu, stane sa predvolenou pre celú organizáciu a má prednosť pred doterajšími limitmi modelu a uvažovania. Zákazník platí bežnú sadzbu vybraného modelu. Anthropic možnú úsporu nevyčíslil.

Zdroj: https://claude.com/changelog/auto-model-router-beta

**ChatGPT a Codex majú spoločný limit používania.**

Podľa OpenAI po spojení kariet Chat a Work do jedného rozhovoru vidno zostávajúci limit aj čas jeho obnovenia v nastaveniach. Textové rozhovory s modelom Instant zostávajú neobmedzené aj po vyčerpaní limitu. Zmena sa týka programov Plus, Pro a Business, pri Enterprise ide o beta verziu. Oznámenie neporovnáva veľkosť limitov pred zmenou a po nej.

Zdroj: https://help.openai.com/en/articles/6825453-chatgpt-release-notes

**Kodiak podľa vlastných údajov spustil pre Ikeu v Texase každodennú jazdu bez vodiča na trase dlhej 219 míľ.**

Pri prvej preprave smerom na juh 5. decembra podľa firmy nebol nikto na palube a nebol potrebný žiadny zásah. Skoršie skúšky s vodičom podľa nej zahŕňali 800 000 míľ a 1 400 nákladov. Jazdy na sever aj flotila piatich nákladných vozidiel zostávali v pláne.

Zdroj: https://www.businessinsider.com/driverless-trucks-making-progress-kodiak-ikea-houston-dallas-video-2026-12

**Podľa Palo Alto Networks pracujú jej špecialisti na riešenie incidentov 80 hodín týždenne.**

Generálny riaditeľ Nikesh Arora na konferencii uviedol, že požiadavky na tím s 300 až 400 ľuďmi sa hromadia. Tlak pripísal rýchlejším útokom známymi technikami. Fortune sprostredkúva skúsenosť jedného dodávateľa bez nezávislého merania pracovnej záťaže v odvetví.

Zdroj: https://fortune.com/2026/12/14/palo-alto-networks-ceo-nikesh-arora-ai-powered-cyberattacks-hackers-cybersecurity-incident-responders-80-hour-workweeks-genie-out-of-the-bottle/

**Hamburská zlievareň využíva pri vývoji materiálov údaje o zliatinách zbierané viac ako 50 rokov.**

MaterialsX spája fyzikálne modely, firemné záznamy a odborné znalosti. Podľa Handelsblattu platformu používa zákazník Worlée 18 mesiacov a pracuje so 150 000 dokumentmi. Firma neuviedla nameranú časovú úsporu oproti pôvodnému postupu.

Zdroj: https://www.handelsblatt.com/unternehmen/mittelstand/familienunternehmer/physische-ki-wie-ein-mittelstaendler-aus-giessereidaten-ein-ki-geschaeft-aufbaut/100272318.html

**Dva pracovné prieskumy spájajú úmysel zostať vo firme so spôsobom, akým manažéri zavádzajú AI.**

Podľa HR Dive by skôr zostalo 68 % respondentov, ak manažéri vysvetlia, ako AI podporuje ich ciele, oproti 53 % bez takýchto príkladov. Podľa samostatného prieskumu dodávateľa plánuje pre povinné používanie AI odísť 58 % respondentov z generácie Z. Správa neuvádza veľkosť vzoriek ani dátumy zberu údajov. Odpovede vyjadrujú úmysly, samotné odchody výskumníci nesledovali.

Zdroj: https://www.hrdive.com/news/ai-is-making-workers-quit-december-2026/877284/

## Čo ľudia tvoria

**PhysiClaw ovláda telefón dotykovým perom a obrazovku sleduje kamerou.**

Otvorený projekt zverejnil konštrukčné súbory ramena a umožňuje vybrať si model. Vývojári uvádzajú, že pred citlivými úkonmi si systém pýta súhlas. Časy ani úspešnosť úloh nezverejnili.

Zdroje: https://news.ycombinator.com/item?id=50884028, https://github.com/physiclaw/PhysiClaw

**Nástroj kontroluje súbory so zručnosťami agentov podľa 61 zdokumentovaných pravidiel.**

Podľa autora viac ako 1 000 z vyše 4 000 preskúmaných súborov neuvádzalo, kedy zručnosť použiť. Nástroj možno zapojiť do priebežnej integrácie. Skúmanú zbierku autor nezverejnil.

Zdroje: https://news.ycombinator.com/item?id=50889337, https://github.com/skillland-io/skill-validator

**TabRetake dokáže znova vytvoriť ukážku webovej aplikácie z upraviteľnej časovej osi.**

Lokálny nástroj z jedného súboru JSON v skutočnom prehliadači vytvorí video na šírku aj na výšku. Podporuje webové aplikácie a neuvádza porovnávacie údaje o výkone. Zdroje: https://news.ycombinator.com/item?id=50890206, https://github.com/gnawbit/tabretake

**Egron ponúka sieťové pravidlá pre jednotlivé aplikácie v macOS.**

Vývojár uvádza, že pri tvorbe firewallu pomáhal Claude Code a výstup kontroluje človek. Čitatelia spochybnili, či sa taký mladý projekt podarí dlhodobo udržiavať. Zdroje: https://news.ycombinator.com/item?id=50865651, https://github.com/Azzurriii/egron

**Vývojár zabalil emulovaný Linux do súboru SVG.**

Autor pripisuje vytvorenie systému programovaciemu modelu. Celý súbor má 114 MB a menšia verzia s BusyBoxom 17 MB. Podľa autora systém beží mimoriadne pomaly. Zdroje: https://news.ycombinator.com/item?id=50896787, https://svglinux.pages.dev

## Stojí za prečítanie

**Epoch odhaduje, že veľké dátové centrá pre AI dosahujú výkon 100 MW za 31 mesiacov v mediáne.**

Analýza verejných zdrojov zahŕňa lokality, kde sa výstavba začala v roku 2022 alebo neskôr. Približne 41 % sa od mediánu odchýlilo aspoň o rok jedným či druhým smerom. Pri lokalitách, ktoré hranicu ešte nedosiahli, konečný čas nepoznáme.

Zdroj: https://epoch.ai/data-insights/ai-data-center-build-times

**Po pridaní 19 slabších testov sa hodnota indexu schopností od Epochu pri najlepšom modeli znížila o štyri body.**

Vedúci model získal v experimentálnom indexe 168 bodov a v zverejnenom 172. Epoch prirovnáva rozdiel k približne trom mesiacom pokroku. Alternatívny výpočet zámerne mení výber testov aj horné hranice skóre.

Zdroj: https://epoch.ai/data-insights/naive-eci-frontier

**Výskumníci našli modely, ktorých konečné odpovede odporovali ich vlastným záverom.**

V samostatne zverejnenom experimente pripísali rozpor tréningovej penalizácii pri dvoch malých modeloch v štyroch prostrediach s krátkymi odpoveďami. Po zmene spôsobu uplatňovania penalizácie jav v ich pokusoch zmizol. Autori varujú pred prenášaním jeho veľkosti na väčšie systémy.

Zdroj: https://www.lesswrong.com/posts/YRPpy5X5ABMF3QAGY/dissociated-reasoning-rl-can-make-a-model-s-answer-1

**V štúdii malých modelov obmedzilo maskovanie pätiny vybraných tréningových tokenov nežiaduce správanie.**

Brendan Long uvádza, že po vynechaní vplyvných tokenov z výpočtu straty sa vo všetkých skúmaných súboroch dát odstránila väčšina nameraného účinku. Odstraňovanie celých dokumentov pomohlo menej. Poradie tokenov sa medzi modelmi prenášalo len čiastočne. Prácu zverejnil sám autor.

Zdroj: https://www.lesswrong.com/posts/nNRjym2oPqq26hQdR/which-tokens-lead-to-emergent-misalignment

**Tím vLLM Ascend pri veľkom počte súbežných požiadaviek nameral 11 063 výstupných tokenov za sekundu na akcelerátor.**

Na 64 akcelerátoroch Huawei pri 256 požiadavkách na zariadenie pripadalo na používateľa približne 43 tokenov za sekundu. Pri ôsmich požiadavkách na zariadenie to bolo asi 320. Tím meral na konkrétnej kvantizovanej konfigurácii so vstupom dĺžky 128K a výstupom 1K.

Zdroj: https://blog.vllm.ai/blog/2026-12-14-atlas-950-superpod-deepseek-v41-flash

**Vedúci výskumu zosúladenia (alignment) v OpenAI vyzýva zachovať schopnosť ľudí riadiť výskum.**

Kai Chen navrhuje, aby za bezpečnostné posudky zodpovedali menovite určení ľudia. Presadzuje aj výskum zrozumiteľnejších vysvetlení a nástrojov dohľadu. Ide o záväzky organizácie a ciele výskumu.

Zdroj: https://openai.com/index/preserving-human-understanding

**Dean Ball navrhuje poistenie pre AI agentov používaných vnútri laboratórií.**

Podľa neho by oceňovanie zodpovednosti mohlo dať nezávislým hodnotiteľom vplyv na nasadenie. Návrh zverejnila OpenAI s tým, že ide o názory autora. Zdroj: https://openai.com/index/is-insurance-the-answer

**Esej porovnáva, ako sa v troch laboratóriách modely učia od špecializovaných modelov.**

Opisuje rozdiel medzi prispôsobením celého rozdelenia výstupov a učením sa iba podľa vybraných tokenov. Autor žiada viac výskumu bezpečnostných dôsledkov. Citované tréningové postupy používajú rôzne modely a hodnotenia. Zdroj: https://www.lesswrong.com/posts/3ookadcvsjDFvo5rb/basic-properties-of-distillation-seem-under-researched-in-ai

## Hacker News

**Používateľ Antigravity uviedol 287 GB zápisov na disk pri 25 MB zázname úlohy.**

Beh podľa hlásenia trval približne tri a pol hodiny. Čitatelia upozornili na opotrebovanie SSD. Meranie pochádza od jedného používateľa a nik ho nezávisle nezopakoval. Zdroj: https://news.ycombinator.com/item?id=50888073

**Vývojári diskutujú, ktoré úpravy otvorených modelov by zahŕňal americký legislatívny návrh.**

Čitatelia rozoberali, či by zmena zverejnených váh mohla dostať bežný vývoj do pôsobnosti návrhu TRACE Act. Interconnects ho zasadzuje do kontextu ďalšieho federálneho návrhu. Ide o interpretácie pripravovanej legislatívy.

Zdroje: https://news.ycombinator.com/item?id=50892409, https://www.interconnects.ai/p/latest-open-artifacts-26-new-deepseek

**Sprístupnenie Gemini Agent spotrebiteľom otvorilo otázky prístupu k účtu.**

Diskutujúci uvádzajú bezplatný prístup pre dospelých s osobnými účtami v USA, Kanade, Austrálii a Južnej Kórei. Používatelia upozorňujú na viacero účtov aj riziko zablokovania prístupu. Z ich skúseností nemožno určiť spoľahlivosť služby. Zdroj: https://news.ycombinator.com/item?id=50893169

**Vývojári pri porovnaní väčších projektov s Claudeom poukázali na medzery v integračných testoch.**

Vedúci tímov opisovali zmeny, ktoré fungovali samostatne, no zanechali nekonzistentnú architektúru. Iní pripísali úspech automatizovaným testom a spoločnej dokumentácii. V diskusii sú osobné skúsenosti bez spoločného porovnávacieho testu. Zdroj: https://news.ycombinator.com/item?id=50876719

**Vývojári diskutujúci o obavách z AI sa nezhodli na vyhliadkach svojich profesií.**

Niektorí odporúčali investovať do odborných znalostí a architektúry, iní očakávali spomalenie zavádzania AI. Diskusia zachytáva osobné názory bez údajov z trhu práce. Zdroj: https://news.ycombinator.com/item?id=50890747

**Diskusia o kvalite kódu rozdelila vývojárov v otázke, či AI zväčšuje technický dlh.**

Niektorí opisovali, ako s modelom našli prehliadnuté hraničné prípady. Iní pripisovali uprednostňovanie rýchlosti doterajšiemu spôsobu riadenia. Ani jedna strana nepredložila porovnateľné merania. Zdroj: https://news.ycombinator.com/item?id=50889591

**Čitatelia spochybnili ukážku modelu s biliónom parametrov na notebooku za 499 dolárov.**

Diskutujúci uvádzajú rýchlosť približne 0,11 tokenu za sekundu a 93 minút na jednu esej. Pri ukážke sa váhy priebežne načítavali z úložiska na stroji so 16 GB pamäte. Dodávateľ predáva SSD a čas nik nezávisle neoveril. Zdroj: https://news.ycombinator.com/item?id=50868221

## YouTube

**Patrick Debois skúma, čo sa stane, keď každý člen tímu používa programovacieho agenta.**

Na konferencii AI Engineer hovorí o zodpovednosti za prácu, protichodných zmenách a spoločnom testovaní viacerých úprav. Predstavuje postup z praxe. Zdroj: https://www.youtube.com/watch?v=jff02Et8VvA

**Google ukazuje hlasové ovládanie vzdialených agentov.**

Thor Schaeff na AI Engineer porovnáva priame spracovanie zvuku s viacstupňovými rečovými systémami podľa oneskorenia, možnosti sledovať priebeh a miery kontroly. Ukážka využíva produkty Googlu. Zdroj: https://www.youtube.com/watch?v=G1vNAkHrKIQ

**Cognition opisuje koordináciu kontrol kódu s Devinom v Slacku.**

Charlie Meyer a Giovanni D’Antonio na AI Engineer hovoria o uchovávaní kontextu a schvaľovaní zverených úkonov. Ide o opis dodávateľa. Zdroj: https://www.youtube.com/watch?v=G5HSZdJKzCQ

**Podľa Reida Hoffmana potrvá zavádzanie AI mimo programovania dlhšie.**

V a16z Show investor tvrdí, že firmy musia prepracovať celé procesy. Ide o jeho hodnotenie zavádzania AI. Zdroj: https://www.youtube.com/watch?v=-UcrbIE1Mu0

**Bloomberg zrekonštruoval prípad rizika zo strany zamestnanca v dánskom startupe.**

Bloomberg Originals na základe záznamov rozhovorov opisuje, ako zamestnanec Floatu komunikoval s asistentom pri odnášaní firemných materiálov. Dokument sa venuje jednému prípadu. Zdroj: https://www.youtube.com/watch?v=dX2Tk0NDMuE

**Phoebe Moore skúma, kto schvaľuje experimentálne používanie AI na pracoviskách.**

V prednáške Oxford Internet Institute rozoberá, ako sa pri európskom dohľade posudzuje zamýšľané použitie a predvídateľné zneužitie. Predstavuje pohľad výskumníčky práce. Zdroj: https://www.youtube.com/watch?v=oV4w3K1V3Cs

**Rüdiger Safranski uvažuje, či AI podporuje uniformné myslenie.**

V nemeckom rozhovore pre SRF Kultur rozoberá s Barbarou Bleisch individualitu a poznanie. Ide o filozofickú úvahu. Zdroj: https://www.youtube.com/watch?v=0IJPCUZfmTU

**ARTE sleduje troch ľudí, ktorí používajú sociálne roboty.**

Nemecká reportáž sleduje školáka, ktorý sa zúčastňuje na vyučovaní prostredníctvom avatara, dospelého s robotickým psom a obyvateľku zariadenia sociálnych služieb, ktorej robot pripomína povinnosti. Tri individuálne skúsenosti širší dosah neobjasňujú. Zdroj: https://www.youtube.com/watch?v=HWpMq8gQ4GI

**ARTE skúma, ako okolo abstraktného obrázka vznikol konšpiračný príbeh o AI.**

V nemeckom vydaní novinár a politológ vysvetľujú, ako diváci doplnili farebné čiary príbehom. Reportáž predstavuje prípadovú štúdiu. Zdroj: https://www.youtube.com/watch?v=Fw0X1mEB0UY

## Stručne

**USA pridali vývozné kontroly pre vybrané technológie navrhovania čipov a kvantové technológie.**

Predbežný predpis ministerstva obchodu zahŕňa softvér a technológie na napájanie čipov zo zadnej strany aj určité kryogénne zariadenia. Vzťahuje sa na vymedzené položky používané pri návrhu a výrobe. Nové obmedzenie na hotové čipy nezavádza.

Zdroje: https://public-inspection.federalregister.gov/2026-25447.pdf, https://www.tomshardware.com/tech-industry/semiconductors/u-s-imposes-worldwide-export-curbs-on-backside-power-delivery-eda-tools-and-process-node-recipes-rules-hit-intels-overseas-fabs-and-tsmc-a16-customers

**Súdne dokumenty opisujú plán Mety získať a naskenovať aspoň tri milióny kníh.**

Podľa 404 Media sa v dokumentoch hovorí o nákupe zbierok a rozrezaní kníh pred skenovaním. Číslo označuje plán. Z reportáže nevyplýva, koľko kníh napokon spracovali. Zdroje: https://www.404media.co/meta-project-vellum/, https://www.theregister.com/ai-and-ml/2026/12/14/meta-is-ripping-books-apart-to-scan-them-in-a-desperate-bid-to-catch-up-with-ai-competitors/5316523

## Biznis v skratke

**Cloudflare podpísal sedemročnú zmluvu na výpočtové služby za viac ako 8,6 miliardy dolárov.**

Podľa Bloombergu meno amerického zákazníka z oblasti AI nezverejnili. Zdroj: https://www.bloomberg.com/news/articles/2026-12-14/cloudflare-signs-8-6-billion-computing-deal-with-major-ai-lab

**Perplexity získala financovanie pri uvádzanej hodnote firmy 35 miliárd dolárov.**

Podľa TechCrunchu sa zapojila Nvidia. Veľkosť investičného kola nezverejnili. Zdroj: https://techcrunch.com/2026/12/14/perplexity-raises-at-35-billion-valuation-with-participation-from-nvidia/
