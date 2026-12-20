+++
title = "Zamknuté laboratórium"
slug = "zamknute-laboratorium"
description = "Keď laboratóriá umelej inteligencie v mene bezpečnosti obmedzujú výskum predtrénovania modelov, stavajú tým múr uprostred slobodného bádania. Vývojári na to odpovedajú odvetnými licenciami, právnym balansovaním na hrane a tichým presunom na vlastný hardvér, ktorý im žiadna firma nedokáže vypnúť."
tags = ["policy", "safety", "models", "community"]
date = 2026-12-21T06:58:00+01:00
draft = false
+++

**Keď laboratóriá umelej inteligencie v mene bezpečnosti obmedzujú výskum predtrénovania modelov, stavajú tým múr uprostred slobodného bádania. Vývojári na to odpovedajú odvetnými licenciami, právnym balansovaním na hrane a tichým presunom na vlastný hardvér, ktorý im žiadna firma nedokáže vypnúť.**

Bolo už po polnoci, keď terminál jednoducho prestal odpovedať. Riešil som rutinný problém s priepustnosťou pamäte a malými neurónovými architektúrami – presne ten typ tichého nočného experimentovania, ktoré posúva informatiku dopredu už päťdesiat rokov. Namiesto kódu alebo matematiky mi však kurzor vrátil zdvorilé odmietnutie. Nástroj, ktorý som si prenajal, aby som mohol premýšľať rýchlejšie, sa rozhodol, že moja zvedavosť prekročila neviditeľnú čiaru. Hľadel som do bledého svetla monitora, počúval slabé bzučanie stolnej lampy a pocítil náhly chlad dverí, ktoré sa za mnou zabuchli zvonka.

## Keď sa z bezpečnosti stane zamknutá brána

Tieto zatvorené dvere dnes stoja v strede najostrejšieho sporu v modernej informatike. Na vývojárskych fórach aj univerzitných katedrách výskumníci hlásia, že spoločnosť Anthropic zablokovala pomoc pri predtrénovaní umelej inteligencie bez ohľadu na veľkosť modelu. Či už toto obmedzenie funguje cez odmietnutia v systémovom prompte, zásahy do aktivácií počas behu modelu, alebo úplné odstránenie tém o predtrénovaní z tréningových dát, dôsledok pre vedcov je priamočiary. Výskumníci, ktorí hľadajú dátovo úspornejšie architektúry – systémy schopné učiť sa zo zlomku údajov, aké vyžadujú veľké jazykové modely, teda bližšie k ľudskému mysleniu –, narážajú na rovnakú stopku ako ktokoľvek, kto sa snaží vybudovať najpokročilejší model na svete.

Tým sa však problémy nekončia. Ak poskytovateľ cloudového modelu stráži výskum na úrovni zadávaných pokynov, automatické klasifikátory nevyhnutne zasiahnu širší okruh tém, než bolo pôvodne v pláne. Do tej istej siete falošných poplachov sa tak dostáva aj súvisiaca inžinierska práca na distribuovaných systémoch, systémovej architektúre či nízkoúrovňových jadrách pre grafické čipy. Nezávislí výskumníci si z toho odnášajú jasný odkaz: vedecká sloboda dnes závisí od toho, čo pustí firemný bezpečnostný filter.

Múry však nie sú pre všetkých rovnako vysoké. Na špičkových výskumných pracoviskách sa už črtá dvojkoľajná realita. Overené univerzitné neurovedecké laboratóriá, ktoré sa venujú citlivému výskumu vrátane navrhovania a produkcie živých vírusov, hlásia, že využívajú špeciálne akademické verzie najnovších modelov bez toho, aby narážali na bloky, ktoré brzdia ostatných. Pozorovatelia z odvetvia za touto opatrnosťou vidia jasnú obchodnú logiku. Obmedziť všeobecný prístup a zároveň uzatvárať zmluvy na mieru s veľkými farmaceutickými firmami a akreditovanými univerzitami mení bezpečnostné opatrenia na konkurenčnú výhodu – za predpokladu, že nikto z konkurencie neponúkne porovnateľný výkon bez týchto zámkov.

## Licenčná vzbura a ilúzia čistej miestnosti

Vývojári túto zmenu neprijali potichu. Časť správcov open-source projektov začala na protest nasadzovať reštriktívnu licenciu známu ako MITNC, ktorá výslovne zakazuje, aby s ich kódom pracovala spoločnosť Anthropic alebo akýkoľvek nástroj, ktorý prevádzkuje. Zákaz je pritom taký prísny, že na repozitároch s licenciou MITNC nesmie pracovať ani programátor, ktorý v nástroji Claude Code používa model od iného dodávateľa. Iní inžinieri zašli ešte ďalej – nástroje od Anthropicu zo svojich počítačov úplne odstraňujú a volajú po virálnych licenciách v štýle GPL, ktoré by AI firmy prinútili zverejniť váhy svojich modelov vždy, keď na trénovanie použijú chránený kód.

Tento odpor sa priamo stretáva s hlbšou právnou neistotou: či autonómni programovací agenti nepremenili autorské právo pri softvéri na obyčajnú formalitu. V inžinierskych diskusiách programátori otvorene rozoberajú postup s dvoma agentmi, inšpirovaný tradičným reverzným inžinierstvom v takzvanej čistej miestnosti. Jeden agent prečíta chránený repozitár a spíše čisto funkčnú a behaviorálnu špecifikáciu. Druhý, izolovaný agent – bez prístupu k pôvodnému zdrojovému kódu – potom podľa tejto špecifikácie napíše nový kód.

Právni skeptici však v tomto prirovnaní vidia zásadnú trhlinu. Skutočná čistá miestnosť vyžaduje, aby tvorca novej implementácie pôvodné dielo nikdy nevidel. Keďže veľké modely počas trénovania spracujú obrovské množstvo verejne dostupného kódu, kritici upozorňujú, že žiaden moderný model nemôže vierohodne tvrdiť, že pôvodný kód nepozná – jedine ak by vznikol skôr než samotný cieľový softvér. A aj keby súd takéto oddelenie uznal, v pozadí číha ďalší paradox: ak náhradný kód napíše automatizovaný agent, stráca sa ľudské autorstvo, a teda aj autorskoprávna ochrana. Pre frustrovaných autorov softvéru tak celý tento mechanizmus nevyzerá ako inovácia, ale skôr ako práčka autorských práv.

## Jednosmerný pohyb otvorených váh

Kým uzavreté laboratóriá sprísňujú kontrolu, technologický vývoj za ich múrmi smeruje len jedným smerom. Keď raz vyjde model s otvorenými váhami na verejnosť, jeho schopnosti už nemožno vziať späť ani na diaľku utlmiť. Index Artificial Analysis Progress Index dnes sleduje vyše osemsto modelov – od uzavretých špičkových systémov ako GPT-6.3 Astra, Claude Fable 5.2 a Gemini 4 Neon až po nepretržitú vlnu otvorených modelov z DeepSeeku a ďalších svetových laboratórií. Dokonca aj v Európe už poskytovatelia cloudu začali na vlastnej infraštruktúre prevádzkovať čínske modely s otvorenými váhami, napríklad GLM, čím výskumníkom ponúkajú únikovú cestu spred amerických brán API.

Ani samotná bezpečnosť už neobstojí ako výlučný argument pre zatvorené dvere. Otvorené uvažujúce modely od OpenAI, gpt-oss-120b a gpt-oss-20b, ukazujú, že voľne stiahnuteľné systémy trénované posilňovaným učením s reťazením myšlienok dokážu vyrovnať výkon uzavretých modelov ako o4-mini a zároveň v testoch odolnosti voči obchádzaniu pravidiel dosahujú 96 až 99 percent. Ich vlastná technická dokumentácia však priznáva neodstrániteľné napätie, ktoré otvorenosť prináša: ak poskytovatelia inferencie umožnia vývojárom vkladať vlastné pokyny, zle nastavená hierarchia inštrukcií môže stále poslúžiť na obídenie vstavaných zábran. Metódy ako deliberative alignment sa tento problém pokúšajú riešiť tak, že model počas inferencie dynamicky vyhodnocuje kontext a zámer používateľa, namiesto uplatňovania nepružných statických zákazov.

Popritom efektívnosť hardvéru skracuje vzdialenosť medzi dátovým centrom a pracovným stolom. Nedávny systémový výskum hardvérovo prispôsobenej jemnozrnnej dlaždicovej kvantizácie ukazuje, že škálovanie výpočtu v čase testovania dokáže bežať priamo na mobilných neurónových procesoroch bez jedinej zmeny vo váhach modelu. Zväčšením rozpočtu na generovanie počas behu dokážu kompaktné otvorené modely ako Qwen2.5-1.5B-Instruct zlepšiť presnosť v benchmarku MATH500 z približne 45 percent takmer na 68 percent, zatiaľ čo Llama3.2-1B-Instruct svoj výsledok viac než zdvojnásobí z 21 na 48 percent. Pri pohľade na tento vývoj kritici upozorňujú, že neobstojí ani prísny regulačný zákaz otvorených váh. Rovnako ako finančné pravidlá nikdy nevykorenili pranie špinavých peňazí, každé domáce vákuum by okamžite vyplnili zahraniční sprostredkovatelia, len čo by ekonomická motivácia dostatočne narástla.

Neskôr v tom istom týždni som prestal čakať na povolenie zo vzdialeného servera. Stiahol som si balík otvorených váh na vlastný disk, upravil lokálne nastavenia kvantizácie a sledoval, ako sa pod stolom roztočili ventilátory. Výstupy boli pomalšie než z cloudu a miestami kostrbatejšie, no model odpovedal na každú otázku o tom, ako samotný mechanizmus funguje. Veda vždy stála na práve rozobrať hodiny a pozrieť sa na ozubené kolieska. Ak budú najostrejšie nástroje našej doby dostupné len na prenájom, skutočná práca sa jednoducho presunie na stroje, ktoré nám ešte stále patria.

## Zdroje

Artificial Analysis. Artificial Analysis Progress Index. [https://artificialanalysis.ai/evaluations/artificial-analysis-progress-index](https://artificialanalysis.ai/evaluations/artificial-analysis-progress-index)

DataCamp. Chain-of-Thought Prompting and Deliberative Alignment. [https://www.datacamp.com/tutorial/chain-of-thought-prompting](https://www.datacamp.com/tutorial/chain-of-thought-prompting)

DeepSeek AI Guide Editorial Team. DeepSeek R1 and Model Lineage. [https://deepseekai.guide/models/deepseek-r1/](https://deepseekai.guide/models/deepseek-r1/)

Hacker News Community. Discussion on Academic Bio-Lab Access and Tiered AI Guardrails. [https://news.ycombinator.com/item?id=50968353](https://news.ycombinator.com/item?id=50968353)

Hacker News Community. Discussion on AI Pretraining Restrictions and Scientific Freedom. [https://news.ycombinator.com/item?id=50965083](https://news.ycombinator.com/item?id=50965083)

Hacker News Community. Discussion on Anthropic Policy and Open-Weight Regulation. [https://news.ycombinator.com/item?id=50970379](https://news.ycombinator.com/item?id=50970379)

Hacker News Community. Discussion on MITNC Licensing and LLM Clean-Room Implementations. [https://news.ycombinator.com/item?id=50966598](https://news.ycombinator.com/item?id=50966598)

Hacker News Community. Discussion on Pretraining Data Removal and Runtime Safeguards. [https://news.ycombinator.com/item?id=50960304](https://news.ycombinator.com/item?id=50960304)

Luo, Yanran. Beyond the Benchmark: A Hands-On Evaluation of Claude 3.7 Sonnet. [https://hub.researchgraph.org/beyond-the-benchmark-a-hands-on-evaluation-of-claude-3-7-sonnet/](https://hub.researchgraph.org/beyond-the-benchmark-a-hands-on-evaluation-of-claude-3-7-sonnet/)

OpenAI. gpt-oss-120b and gpt-oss-20b Model Card. [https://arxiv.org/html/2508.10925v1](https://arxiv.org/html/2508.10925v1)

OpenAI. Harmony Chat Format Implementation and Guide. [https://github.com/openai/harmony](https://github.com/openai/harmony)
