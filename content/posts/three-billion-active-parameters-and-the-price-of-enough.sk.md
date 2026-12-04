+++
title = "Tri miliardy aktívnych parametrov a cena modelu, ktorý už stačí"
slug = "tri-miliardy-aktivnych-parametrov-a-cena-modelu-ktory-uz-staci"
description = "Alibaba vydala Qwen4-35B-A3B pod licenciou Apache 2.0. Svoju riedku architektúru novej generácie tak zmenšila do modelu, ktorý pri každom tokene aktivuje len tri miliardy parametrov. Na vývojárskych fórach aj v komunitách okolo lokálneho hardvéru táto novinka odklonila debatu od otázky, kto drží absolútne prvenstvo v benchmarkoch, k praktickejšej dileme: aký lacný a rýchly musí byť otvorený model pod vlastnou kontrolou, aby dvestodolárové predplatné v cloude prestalo dávať zmysel."
tags = ["models", "community", "business"]
date = 2026-12-04T06:00:00+01:00
draft = false
+++

O pol šiestej ráno cvakne radiátor a modré svetlo z okna terminálu pretne pracovný stôl skôr, než zovrie voda v kanvici. Počítadlo sťahovania sa pomaly posúva cez osemdesiat gigabajtov a vedľa môjho kolena na voľnobeh hučí ventilátor jedinej bežnej grafickej karty. Pred dvoma rokmi znamenalo čakanie na váhy modelu vyhradiť si celé popoludnie a pripraviť sa na sklamanie. Dnes ráno sledujem, ako sa na lokálny disk ukladá riedky model s tridsiatimi piatimi miliardami parametrov, zatiaľ čo vo vedľajšej karte prehliadača leží neprečítaný e-mail s vyúčtovaním za cloud. Rozdiel medzi tým, čo patrí do dátového centra v San Franciscu, a tým, čo môže potichu stáť na pracovnom stole, sa zúžil na hrúbku jedného kvantizačného súboru.

## Zmenšená architektúra za klamlivým označením

Alibaba vydala Qwen4-35B-A3B 4. decembra 2026 ako prvý verejne dostupný model s otvorenými váhami z generácie Qwen4. Na papieri pôsobí hlavné číslo skromne. Základ modelu tvorí tridsaťpäť miliárd parametrov a pri generovaní každého tokenu sa z nich aktivujú len tri miliardy. Napriek tomu natívne spracúva text, obrázky aj video v kontextovom okne s rozsahom jedného milióna tokenov. Vo vlastných benchmarkoch, ktoré Alibaba zverejnila pri uvedení, dosiahol model v teste DeepSWE skóre 61,8. Tesne tak predbehol svojho podstatne väčšieho predchodcu, 125-miliardový Qwen3.8-Flash-Next, hoci ten si v benchmarku FrontierCode udržal jedenásťbodový náskok.

Pre každého, kto si chce model spustiť doma, však jeho označenie skrýva dôležitú fyzickú realitu. Architektúra totiž obsahuje aj tabuľku n-gramových embeddingov pre bigramy a trigramy s dvadsiatimi miliardami parametrov a modul na predikciu viacerých tokenov s ďalšími dvoma miliardami. Kompletný balík váh na platforme Hugging Face tak v skutočnosti uchováva približne 56,8 miliardy parametrov rozdelených do tridsiatich troch súborov s celkovou veľkosťou 113,6 gigabajtu. Tieto vyššie pamäťové nároky model priamo zdedil po Qwen3.8-Flash-Next, ktorý pre generáciu Qwen4 poslúžil ako architektonická generálka.

Inžinieri pritom zmapovali kostru modelu už týždne pred vydaním, keď prechádzali verejné návrhy zmien (pull requesty) v projektoch OpenVINO, SGLang a Qwen-Code. Z týchto zmien v kóde vyplynulo, že model tvorí štyridsať vrstiev rozdelených na tridsať blokov Gated DeltaNet a desať vrstiev Qwen Sparse Attention. Dopĺňa ich 256 smerovaných expertov, z ktorých zostáva pri výpočte aktívnych osem spolu s jedným zdieľaným expertom. Ide tak o kompaktný, zmenšený odraz modelu Flash-Next, ktorý pracuje s 512 expertmi a desiatimi aktívnymi pozíciami. Prví testeri, ktorí nové váhy vyskúšali cez nástroj Unsloth, zaznamenali výrazný rozdiel medzi jednotlivými úrovňami uvažovania. V nízkom režime pôsobil model zbrklo a navrhoval nedotiahnuté úpravy kódu. Po prepnutí do vysokého režimu si však udržal rýchlosť a zbavil sa opakovaného zacyklenia, ktoré trápilo staršie otvorené verzie.

## Benchmarky verzus servisné okná

Nezávislé hodnotenia rýchlo zasadili novinku do triezveho kontextu. Spoločnosť Artificial Analysis pridelila modelu Qwen4-35B-A3B pri maximálnom uvažovaní skóre 25 vo svojom rebríčku Intelligence Index. Model pritom dosahoval rýchlosť 238 tokenov za sekundu a priemernú cenu 55 centov za úlohu, čo vychádza z cien API na úrovni 6 centov za milión vstupných a 36 až 48 centov za milión výstupných tokenov. Uzavretí giganti zostávajú vysoko nad ním. Na čele toho istého indexu stojí Claude Fable 5.2 od Anthropicu so skóre 65 a podľa samostatného decembrového dlhodobého prehľadu Sebastiana Raschku prichádzajú vlajkové modely s otvorenými váhami na trh s dvoj- až šesťmesačným odstupom za uzavretou špičkou.

Z diskusií na Hacker News a Reddite však vyplýva, ako málo tento odstup trápi inžinierov, ktorí sledujú návratnosť investícií a nie prvé priečky v rebríčkoch. Jeden systémový administrátor opísal, ako zrušil dvestodolárové mesačné predplatné služby Claude, prešiel na dvadsaťdolárový ChatGPT a vyše deväťdesiatpäť percent rutinného programovania a správy infraštruktúry v nástrojoch Ansible, Prometheus, VictoriaMetrics, Zabbix a Grafana presunul na Qwen3.8-Flash-Next. Iní vývojári smerujú požiadavky na modely s otvorenými váhami cez OpenRouter a opencode rýchlosťou 150 až 300 tokenov za sekundu. Využívajú ich na hľadanie zraniteľností a overiteľné úlohy, pri ktorých rýchlosť, nízka cena a to, že model svojvoľne neodmieta požiadavky, zavážia viac než rafinovanosť špičkových modelov.

Produkčný softvér sa však mení pomalšie než ošiaľ okolo nových modelov. Jeden infraštruktúrny inžinier priznal, že za proxy serverom LiteLLM a klastrom vLLM stále prevádzkuje Qwen 3.6 27B, hoci si Flash-Next stiahol už pred mesiacmi. Dôvod bol prozaický: naplánovať servisné okno v živej internej službe prináša viac komplikácií, než koľko by prechod na novší model ušetril. Skeptici v tých istých vláknach namietali ostrejšie. Podľa nich lacnejšie otvorené modely pri dlhších programátorských úlohách stále zanášajú do kódu nenápadný technický dlh a nedosahujú ani úroveň toho, čo uzavretá špička dokázala odovzdať pred pol rokom. Unavene však zneli aj zástancovia komerčných modelov, ktorí spomínali, ako kričali na Claude Opus 5.5 po tom, čo im zlúčil dvadsať duplicitných funkcií do jednej a potichu tým vymazal tucet ťažko vybojovaných opráv chýb.

## Ekonomika rozdávania váh zadarmo

Pod technickými porovnaniami sa skrýva nedoriešená obchodná otázka. Keď si vývojár v Európe alebo Severnej Amerike stiahne váhy pod licenciou Apache 2.0 z Chang-čou a prevádzkuje ich na vlastnom hardvéri alebo cez externého sprostredkovateľa, Alibaba z tejto inferencie nezinkasuje vôbec nič. Na Reddite si používatelia najskôr vymieňali čierny humor o nádeji, že Qwen4 napokon urobí z platených uzavretých modelov zbytočnosť. Jeden z komentujúcich takéto očakávania označil za čistý sebaklam, hoci si hneď vypýtal ďalšie potiahnutie z inhalátora. Potom sa debata stočila k priamočiarejšej ekonomickej otázke: akú hodnotu vlastne Alibaba získa, ak západné firmy preberú jej váhy bez toho, aby sa čo i len dotkli služby Alibaba Cloud?

Nikto v diskusiách neponúkol jednoduchú odpoveď. Zaznela len pragmatická poznámka, že korporátna otvorenosť prežije iba dovtedy, kým sa oplatí v účtovnej súvahe. Obavy komunity pritom viac než geopolitika určujú hardvérové obmedzenia. Používatelia s bežnými pracovnými stanicami prosili Alibabu, aby pri budúcich verziách Flash nenafukovala počet parametrov za hranicu, za ktorou musí štvorbitová kvantizácia ustúpiť zhoršenej dvojbitovej kompresii. Každá miliarda parametrov navyše v smerovaných expertoch vyradí z lokálnej inferencie ďalšie počítače; každé zlepšenie vo vyhľadávacích tabuľkách n-gramov či v efektivite KV cache znamená odklad.

O siedmej okno za monitorom zosivelo ranným svetlom a kontrolný súčet konečne prešiel. Načítal som kvantizovanú verziu Qwen4-35B-A3B, nastavil vysokú úroveň uvažovania a dal som mu zamotaný skript na refaktoring, ktorý som odkladal od utorka. Tokeny sa sypali cez obrazovku bez varovania pred prekročením limitu požiadaviek, bez chyby 429 z nadradeného proxy servera a bez narastajúceho počítadla v rohu. Nebola to najchytrejšia myseľ na svete a pri druhej kontrole som ešte zachytil okrajový prípad, ktorý model prehliadol. Bol však rýchly, bežal lokálne a na prácu, ktorú som mal dnes ráno pred sebou, stačil.

## Zdroje

Alibaba Qwen Team. Qwen/Qwen4-35B-A3B Model Card. [https://huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)

Artificial Analysis. Qwen4 35B A3B — Intelligence, Performance and Price Analysis. [https://artificialanalysis.ai/models/qwen4-35b-a3b](https://artificialanalysis.ai/models/qwen4-35b-a3b)

BenchLM. LLM Price vs Performance: Best Value AI Models (December 2026). [https://benchlm.ai/llm-price-performance](https://benchlm.ai/llm-price-performance)

Hacker News Community. How Far Behind Are Open-Weight Models?. [https://news.ycombinator.com/item?id=50748168](https://news.ycombinator.com/item?id=50748168)

Kazantsev, Roman. OpenVINO Commit c6574311febd99d46775c0b23e3b0530bb8acf59. [https://github.com/rkazants/openvino/commit/c6574311febd99d46775c0b23e3b0530bb8acf59](https://github.com/rkazants/openvino/commit/c6574311febd99d46775c0b23e3b0530bb8acf59)

OpenVINO Toolkit Contributors. Pull Request 40118. [https://github.com/openvinotoolkit/openvino/pull/40118](https://github.com/openvinotoolkit/openvino/pull/40118)

Plotly Engineering. Two Years of LLM Progress on Data Analysis. [https://plotly.com/blog/llm-progress-data-analysis-2024-2026/](https://plotly.com/blog/llm-progress-data-analysis-2024-2026/)

QwenLM Contributors. Qwen-Code Pull Request 15762. [https://github.com/QwenLM/qwen-code/pull/15762](https://github.com/QwenLM/qwen-code/pull/15762)

Reddit r/LocalLLaMA Community. Apsara Conference: Qwen4 Next Week. [https://www.reddit.com/r/LocalLLaMA/comments/1xif6lf/apsara_conference_qwen4_next_week/](https://www.reddit.com/r/LocalLLaMA/comments/1xif6lf/apsara_conference_qwen4_next_week/)

SGLang AMD Contributors. SGLang AMD Mono Pull Request 227. [https://github.com/sgl-project/sgl-amd-mono/pull/227](https://github.com/sgl-project/sgl-amd-mono/pull/227)
