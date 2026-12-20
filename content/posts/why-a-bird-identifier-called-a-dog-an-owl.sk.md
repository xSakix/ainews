+++
title = "Prečo aplikácia na určovanie vtákov označila psa za sovu"
description = "Malý model WingDexu tesne prekonal svoj učiteľský model na fotografiách vtákov. Dvanásť záberov psov odhalilo iný problém. Vývojár vysvetlil, ktoré chyby bol ochotný prijať."
tags = ["research", "projects"]
date = 2026-12-20T03:57:43+01:00
draft = false
slug = "preco-aplikacia-na-urcovanie-vtakov-oznacila-psa-za-sovu"
+++

Ostrejšia fotografia mala pomôcť. Prvý záber bol rozmazaný a WingDex označil psa za americkú plamienku so skóre 82 %. Na ostrejšom zábere toho istého psa spredu skóre kleslo na 34 %. Sova však zostala na prvom mieste. Bola stále jediným zvieraťom, ktoré aplikácia ukázala testerke.

Tieto dva zábery opisuje septembrové chybové hlásenie k aplikácii Johna Liana na určovanie vtákov. V decembri Lian zverejnil, ako vytvoril klasifikátor bežiaci priamo v zariadení. Na zbierke NABirds Cornellovej univerzity jeho malý model v autorovom porovnaní tesne predstihol oveľa väčší učiteľský model. Chybu z hlásenia však tento test ani nemal prečo zachytiť. Ľudia, ktorí zbierku zostavili, už za počítač urobili prvé rozhodnutie. Na zábere bol vták.

## Čo skúša test na vtákoch

Cornell opisuje NABirds ako zbierku asi 48-tisíc anotovaných fotografií z terénu. Jeden druh môže mať viac vizuálnych kategórií. Samce, samice a mláďatá toho istého druhu môžu vyzerať natoľko odlišne, že si zaslúžia samostatné označenia. Je to náročná a užitočná skúška. Úspešný systém rozoznáva podstatné rozdiely aj medzi zvieratami, ktoré príležitostný fotograf sotva rozlíši.

Lian úlohu v jednom ohľade sťažil. Hoci jeho hodnotenie zahŕňalo 401 severoamerických druhov, obom modelom nechal na výber 11 167 názvov z celosvetového zoznamu. Obmedziť ponuku len na severoamerické druhy zastúpené v teste by znamenalo poskytnúť modelom pomôcku, akú aplikácia pri bežnom používaní nemá. WingCLIP-0.3 umiestnil pri širšom výbere správneho vtáka na prvé miesto v 86,8 % prípadov. BioCLIP-2 dosiahol 86,3 %. Ani jedno číslo nemeria presnosť plateného API, ktoré chcel Lian nahradiť.

Predĺženie zoznamu je jeden spôsob, ako otázku sťažiť. Dovoliť odmietnuť celý zoznam je iná vec. Aj keby pribudlo desaťtisíc názvov vtákov, pri dvoch fotografiách psa zostane problém rovnaký. Niektorý vták bude vždy prvý. Poradie aplikácii povie, ktorý názov bol najbližšie. Samo osebe človeku s telefónom nepovie, či sa na záber hodí vôbec niektorý.

## Menší model na užšiu úlohu

Učiteľský model BioCLIP-2 rozpoznáva mnoho foriem života. Lian potreboval žiaka, ktorý pobeží na telefóne a dobre zvládne jednu časť tejto práce. Pri destilácii vedomostí dostáva menší model príklady výstupov väčšieho. Skoršia práca o tejto metóde zistila, že veľký rozdiel vo veľkosti môže prenos sťažiť. Výskumníci vyskúšali medzistupeň. Pomocný model bol dosť veľký na učenie od učiteľa a zároveň dosť malý, aby ho napodobnil ešte menší žiak.

Aj WingDex využil prostredného žiaka. Okrem odpovedí učiteľa mu dal aj fotografie s označeným druhom vtáka. Konečný žiak mal 38,7 milióna parametrov oproti učiteľovým 304 miliónom. Číselné porovnanie môže znieť ako verdikt o lepšom modeli, až kým si človek nepripomenie, čo všetko sa na skúške nepýtalo. Prírodovedcovi, ktorý potrebuje určiť rybu či rastlinu, polbodový náskok špecialistu na vtáky veľa nepovie.

Pri čítaní výsledku záleží aj na rozdelení dát. Fotograf často urobí pri jednom pozorovaní sériu záberov. Ak sa jeden použije na tréning a takmer totožný susedný na overovanie, model môže zdanlivo rozpoznať nové zviera, hoci len spoznal známu fotografiu. Lian preto pri rozdeľovaní snímok z iNaturalist ponechal celé pozorovania pohromade. Na konečné porovnanie použil samostatne zostavenú zbierku Cornellovej univerzity. Tým zabránil príliš ľahkej verzii otázky o vtákoch. Otázka psa zostala otvorená.

## Dvanásť fotografií mimo testu

Testerka vyskúšala v beta verzii dvanásť fotografií psov. Štyri aplikácia odmietla a pri ôsmich uviedla vtáka. Vo všetkých nesprávnych odpovediach išlo o sovy, spolu o štyri druhy. Niektoré skóre bolo také nízke, že ho rozhranie zafarbilo načerveno. Varovanie zmenilo farbu odpovede, no v zozname výsledkov človek stále videl to isté. Hlásenie kládlo otázku, či slabého jediného kandidáta vôbec zobrazovať. Dvanásť snímok nestačí na odhad chybovosti vo všetkých fotogalériách, ale dobre ukazuje, o čom musí autor aplikácie rozhodnúť.

Lian opisuje tréning malého doplnkového klasifikátora, ktorý rozpoznáva snímky bez vtáka. Používa obrazové reprezentácie, ktoré aplikácia aj tak počíta. Zostáva rozhodnúť, kam nastaviť prah. Prísnejšie pravidlo môže ušetriť viacerým majiteľom psov prekvapujúce určenie druhu, ale aj zahodiť skutočného vtáka odfotografovaného z nevhodného uhla. Každá z týchto chýb má pre rôznych ľudí inú cenu. Človek prechádzajúci stovky pozorovaní možno radšej opraví zatúlaného psa, ako by prišiel o jediný záber druhu, ktorý v ten deň videl.

Vývojár odpovedal testerke 13. septembra. Filter nastavil tak, aby prepustil asi pätinu snímok bez vtáka a zároveň odmietol menej než pol percenta skutočných vtáčích záberov. Vtedy zmenu neplánoval. Čísla opisujú zamýšľané nastavenie filtra, nie záruku pre každé plemeno psa. Hlásenie je uzavreté. Zostali v ňom dve podoby toho istého zvieraťa. Rozmazaná, 82 %. Ostrá, 34 %. V oboch prípadoch americká plamienka.

## Zdroje

- https://github.com/jlian/wingdex/issues/387
- https://johnlian.net/posts/wingdex/
- https://dl.allaboutbirds.org/nabirds
- https://arxiv.org/abs/1902.03393
- https://github.com/inaturalist/inaturalist-open-data
