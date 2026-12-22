+++
title = "HPE minula štvrťročný rozpočet na AI za jediný mesiac"
slug = "hpe-minula-stvrtrocny-rozpocet-na-ai-za-jediny-mesiac"
description = "Divízia Hybrid Cloud spoločnosti HPE tvrdí, že rozpočet na tokeny na prvý štvrťrok minula do mesiaca a smeruje k dvojnásobku ročnej alokácie. Podobne dopadli Uber, Accenture a ďalší. Firmy vidia účet skôr, než vedia povedať, čo za ne kúpil."
tags = ["business", "agents"]
date = 2026-12-05T03:13:28+01:00
draft = false
+++

„Sme od toho rozpočtu tak ďaleko, že sme už v prvom mesiaci prvého štvrťroka prekročili rozpočet na celý prvý štvrťrok.“ Povedala to Cheri Williams novinárovi webu The Register na konferencii HPE Discover v Barcelone tento týždeň. Vedie Private Cloud and Flex Solutions v spoločnosti HPE, divíziu s 5 000 ľuďmi, a opisovala, čo sa stane s plánom zostaveným na fiškálny rok, keď ľudia, ktorých sa týka, začnú používať AI agentov. Prvý štvrťrok fiškálneho roka 2027 sa v spoločnosti začal v novembri. Podľa jej slov divízia smeruje k tomu, že do konca roka minie na tokeny najmenej dvojnásobok rozpočtu.

Williams odmietla uviesť výšku rozpočtu s odvolaním na dôvernosť, preto sa prekročenie nedá prepočítať na doláre. Rozhovor však ukazuje, ako k nemu došlo. Umelú inteligenciu používajú všetci zamestnanci divízie. HPE chce, aby sa jej oddelenie výskumu a vývoja stalo „agentic-first“: AI agenti by mali riadiť prácu naprieč produktom, inžinierstvom a testovaním, zatiaľ čo ľudia určujú ciele a nesú zodpovednosť. „Takže míňame veľa tokenov,“ povedala Williams, „ale nič z toho nie je koordinované a zosúladené.“

## Vzorec s dátumami

HPE je najnovším zápisom v zozname, ktorý rastie od jari. V apríli technický riaditeľ spoločnosti Uber povedal The Information, že firma už vyčerpala rozpočet na Claude Code na celý rok 2026. O mesiac neskôr prevádzkový riaditeľ Uberu Andrew Macdonald v rozhovore uviedol, že medzi vyššími výdavkami a dodaným produktom nevie nájsť spojnicu. „Tá spojnica tam zatiaľ nie je, však?“ povedal a dodal, že nevie povedať, že firma vyrába „o 25 % viac užitočných funkcií pre zákazníkov“. Business Insider napísal, že generálny riaditeľ Uberu na telefonáte k výsledkom v tom istom mesiaci uviedol, že firma spomaľuje nábor, aby vyrovnala investície do AI.

V októbri 404 Media informoval, že Accenture oznámila mnohým zamestnancom, že na Claude bude míňať len 29 dolárov mesačne na osobu, hoci niektorí z nich míňali až 1 000 dolárov. Článok The Register o HPE dopĺňa ďalšie dva prípady z predchádzajúcich správ, ktoré sme v tomto článku neotvárali: Walmart nahradil neobmedzené používanie agentov limitmi na tokeny a Booking.com zaviedol odstupňované limity výdavkov. The Register tiež uvádza, že Accenture teraz vyžaduje, aby sa vyššia spotreba viazala na rozpočty projektov.

Medzi týmito udalosťami dala jedna výskumná skupina číslam otázku, ktorú nastolil Macdonald. Výskumníci z JetBrains, Carnegie Mellon University a University of California, Irvine zverejnili 10. novembra preprint, ktorý prepojil päť týždňov spotreby tokenov v kódovacích agentoch s commitmi 404 inžinierov z JetBrains. Spotreba tokenov sa menila najmä medzi ľuďmi a najintenzívnejšími používateľmi zostávali tí istí. V týždňoch s podobným počtom commitov bola spotreba na 90. percentile 39- až 240-krát vyššia než na 10. percentile. U jedného inžiniera zdvojnásobenie spotreby sprevádzalo približne o 10 % viac commitov. Autori, ktorých práca neprešla recenzným konaním, odporúčajú používať spotrebu tokenov najviac na evidenciu zdrojov a takmer na nič iné.

Dohromady tieto správy opisujú naraz rozpočtový problém aj problém merania. Oddelenie vidí účet. Oveľa ťažšie vie povedať, čo za ten účet získalo.

## Kam tokeny idú

Williams ponúka čiastkovú odpoveď zvnútra firmy. Experimenty sú podľa nej často lacnejšie vo verejnom cloude, no prechod do produkcie vystaví firmu tomu, čo nazýva „výzvou tokenomiky“. Mnoho používateľov, povedala, „kladie viac otázok, zadáva viac promptov, aby dostalo lepší e-mail alebo lepšiu prezentáciu alebo čokoľvek iné“, a inžinierska práca s AI záťaž zvyšuje. Seba zaradila medzi nich.

Vyslovila aj názor na to, čo sa má počítať. Model môže vytvoriť niečo nesprávne, povedala, a potom „sa do kontroly, opakovaného spúšťania a znovu opakovaného spúšťania zapája viacero ľudí“. Meradlom, ktoré chce, sú preto „náklady na výsledok“, čo zahŕňa celý reťazec práce, nielen tokeny. HPE tvrdí, že hodnotu meria kratšími cyklami vývoja a testovania a rýchlejším riešením chýb. Článok neuvádza čísla ani k jednému, takže vlastné prínosy spoločnosti zostávajú tvrdením.

## Čo HPE stavia ako odpoveď

Odpoveďou firmy je smerovanie práce. Williams uviedla, že HPE postavila smerovač nad funkciou Intelligent Model Routing v platforme Private Cloud AI, ktorý posiela každú požiadavku na model tam, kde sa to ekonomicky najviac oplatí. Ten istý nástroj umožňuje administrátorom priradiť výdavky používateľovi, skupine alebo organizácii. HPE identifikuje najväčších používateľov a sleduje, ktoré úlohy spotrebúvajú najviac tokenov, a plánuje presunúť viac práce na modely s otvorenými váhami vo vlastnom privátnom cloude. Spoločnosť nepomenovala poskytovateľov modelov, ktorých používa dnes.

Rovnaká funkcia je aj produkt. Pred barcelonskou udalosťou HPE 1. decembra oznámila hybridné smerovanie modelov pre Private Cloud AI, ktoré sa očakáva v prvom štvrťroku 2027 a je postavené na knižnici NeMo Switchyard od Nvidie. Podľa HPE pred nasmerovaním požiadavky odhaduje náklady na tokeny voči rozpočtom a limitom a hlási spotrebu podľa záťaže, tímu, aplikácie alebo agenta. Súčasťou oznámenia bolo aj meranie a účtovanie na báze tokenov pre interné prefakturovanie. HPE predáva infraštruktúru, ktorú majú títo zákazníci prevádzkovať, takže jej opis problému a jej produktová ponuka mieria rovnakým smerom. Čitatelia by si to mali uvedomiť.

## Žiadna zázračná zbraň

Existuje spôsob, ako prekročenie rozpočtu ukončiť okamžite, a Williams ho pomenovala skôr, než sa jej naň niekto spýtal. „Neexistuje žiadna zázračná zbraň,“ povedala, „pokiaľ ľudí neodstrihneme, čo nie je náš zámer.“ Zavedenie AI do bežnej prevádzky bude podľa nej v nasledujúcich 12 až 18 mesiacoch kľúčové, pretože práca sa presúva z experimentov do produkcie, zatiaľ čo množstvo experimentovania pokračuje. Povedala to asi mesiac po začiatku fiškálneho roka, ktorý má dvanásť.

## Použité zdroje

- 404 Media (2026). *Accenture Tells Employees They Can Now Spend Only $29 on Claude Per Month*. https://www.404media.co/accenture-tells-employees-they-can-now-spend-only-29-on-claude-per-month/
- Agarwal, S., Lvova, O., Sergeyuk, A., Serova, A., Bryksin, T., Zimmermann, T., & Vasilescu, B. (2026). *The AI Era's Lines of Code? A Case Study on What an Engineer's Token Spend Measures*. https://arxiv.org/abs/2611.13396
- Bharade, A. (2026). *Uber's COO says it's getting harder to justify the money spent on AI tokenmaxxing*. Business Insider, via Yahoo Finance. https://finance.yahoo.com/sectors/technology/articles/ubers-coo-says-getting-harder-050841491.html
- Kunert, P. (2026). *HPE Hybrid Cloud biz burns through quarterly AI budget in a month*. The Register. https://www.theregister.com/ai-and-ml/2026/12/04/hpe-hybrid-cloud-biz-burns-through-quarterly-ai-budget-in-a-month/5314206
- Robinson, D. (2026). *HPE gives private AI agents tighter reins and a spending limit*. The Register. https://www.theregister.com/on-prem/2026/12/01/hpe-gives-private-ai-agents-tighter-reins-and-a-spending-limit/5313652
