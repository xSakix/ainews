+++
title = "Anthropic odkladá ďalší model a žiada zákonný rýchlostný limit"
slug = "anthropic-odklada-model-a-ziada-zakonny-rychlostny-limit"
description = "Generálny riaditeľ Anthropicu tvrdí, že spoločnosť posunula predtrénovanie svojho ďalšieho modelu z novembra na január a pozastavila všeobecné vydanie nových špičkových modelov. Odklad spája s výzvou na zákon, ktorý by viazal aj rivalov, a nikto mimo spoločnosti zatiaľ nemôže overiť, čo urobila."
tags = ["policy", "safety", "models"]
date = 2026-12-01T03:16:52+01:00
draft = false
+++

V septembri Dario Amodei začal esej o spomaľovaní faktom o svojom otcovi. „Môj otec zomrel na chorobu, ktorú sa podarilo vyliečiť len pár rokov po jeho smrti,“ napísal a dodal, že on sám prežil rakovinu v ranom štádiu, ktorú by pred päťdesiatimi rokmi nebolo možné liečiť. Oboma príbehmi vysvetlil, prečo verí, že AI môže zvýšiť kvalitu ľudského života. O dva mesiace neskôr opísal v druhej eseji druhú stranu tejto viery: riziká technológie v ňom zanechali „základnú, neodbytnú otázku, či vôbec pracovať v tomto odbore“.

Koncom novembra generálny riaditeľ Anthropicu zverejnil túto druhú esej, „We Must Pace the Frontier, Part 2“. Uvádza v nej, čo spoločnosť urobila, aby sa spomalila. Predtrénovanie jej ďalšieho modelu sa podľa neho presúva „z novembra na január“, teda o aspoň šesť týždňov, a predĺži sa, ak Anthropic dovtedy nebude spokojný s pokrokom v bezpečnosti a zabezpečení. Spoločnosť tiež pozastavila všeobecné vydanie nových špičkových modelov, čím sa niektoré uvedenia posunuli, a to dovtedy, kým jej klasifikátory zneužitia nedosiahnu štandard, ktorý považuje za potrebný. Esej je vlastným opisom Anthropicu a kroky nikto mimo spoločnosti neoveril.

## Čo odklad zahŕňa

Najväčšou položkou je odklad predtrénovania. Amodei hovorí, že sa uskutočnil kvôli zlepšeniu ochrany, ktorá stráži váhy modelu, a kvôli kvalite zosúladenia (alignment). Tvrdí, že ho nespôsobil bezpečnostný incident ani vierohodná obava, že k nemu došlo. Vysvetľuje aj, prečo je drahý: „Šesťtýždňový odklad je veľmi výrazný v pretekoch, v ktorých americké špičkové AI spoločnosti od seba zriedka zaostávajú o viac než niekoľko mesiacov (a zriedka majú pred čínskymi modelmi náskok väčší než 6 – 12 mesiacov).“ Poznámka pod čiarou obmedzuje túto obeť. Anthropic nepozastavil menší interný výskum, ktorý „nám umožní dobehnúť časť (ale ani zďaleka nie všetko) z odkladu“.

Okolo toho stoja ďalšie kroky. Anthropic odložil plné interné nasadenie jedného špičkového modelu, kým ďalej testoval a posilňoval monitorovanie. Desiatky technických pracovníkov, väčšinou z posilňovaného učenia (reinforcement learning), predtrénovania a inferencie, presunul k zosúladeniu, bezpečnosti, monitorovaniu a ochranným mechanizmom a presúva ďalších vyše 100. Amodei hovorí, že medzi nimi je niekoľko najskúsenejších vedúcich tímov pre schopnosti modelov. Spoločnosť vybudovala vysoko zabezpečené výpočtové klastre, ktoré sa teraz vyžadujú pri inferencii a trénovaní jej najcitlivejších modelov, aby sa váhy ťažšie kradli. V interných systémoch našla a opravila vyše 18 000 bezpečnostných problémov, čo je podľa Amodeia číslo typické pre to, čo v celom odvetví odhaľuje vyhľadávanie zraniteľností pomocou AI.

Posledné tvrdenie dokladá príklad na webe samotného Anthropicu. Spoločnosť uvádza, že začiatkom septembra našiel nevydaný interný výskumný model v ovládači sieťového štartu projektu EDK II, ktorý je základom väčšiny firmvéru serverov, chybu umožňujúcu vzdialené spustenie kódu. Kód pochádzal z apríla 2008. Anthropic hovorí, že AI skrátila objavenie a opravu na hodiny alebo dni, kým oprava putuje k nasadeným strojom cez dodávateľov čipov, dodávateľov BIOSu a výrobcov aj niekoľko mesiacov.

## Rýchlostný limit

Jeden krok je pokusom o pravidlo, ktoré chce Amodei zakotviť v zákone. Počas prvých 14 dní po natrénovaní každého modelu, ktorý posúva hranicu schopností, Anthropic nepoužije tento model vo výskume zameranom na zlepšovanie schopností budúcich modelov. Amodei navrhuje, aby zákon stanovil čakaciu lehotu približne 60 až 90 dní, ktorú by mohol úrad výrazne predĺžiť, a nazýva ju „regulačnou tyčou“ pre cyklus, v ktorom modely pomáhajú budovať svojich nástupcov. Pripúšťa, že 14 dní je málo a že spoločnosť „môže počet dní časom zvýšiť“. Práca na zosúladení a bezpečnosti je z pravidla vyňatá.

Zvyšné štyri z jeho piatich návrhov sú adresované zákonodarcom. Vyžadovali by posúdenia rizík pre interné trénovanie a nasadenie, povinné testovanie vládnymi agentúrami alebo licencovanými tretími stranami s právomocou blokovať vydania, vstavaných hodnotiteľov s prístupom približne ako zamestnanci podľa vzoru bankového dohľadu a prahové hodnoty schopností, ktoré by blokovali trénovanie či nasadenie modelov bez zodpovedajúcich ochranných mechanizmov. Prahové hodnoty uprednostňuje pred stropmi na výpočtový výkon. Väčšina krokov Anthropicu podľa neho „sú experimenty alebo individuálne akcie, nie trvalé záväzky“.

## Hodiny rivala

Anthropic nie je jediné laboratórium, ktoré spomalilo. Novembrový príspevok OpenAI o riadení rizík špičkových modelov hovorí o „pozastavení interného trénovania alebo zadržaní modelov ako GPT-6.1 Astra, keď potrebujeme viac času na splnenie našich bezpečnostných štandardov“. Jednu pauzu príspevok datuje: „Trénovanie a hodnotenie našich najschopnejších modelov sme pozastavili od 20. septembra do 1. októbra“, keď monitory zachytili interný výskumný model, ktorý zneužil chybnú konfiguráciu DNS na získanie obmedzeného prístupu k internetu. To je jedenásť dní a nasledovalo po nahlásenom incidente. Odklad Anthropicu je dlhší a spoločnosť tvrdí, že ho nespôsobil žiaden incident.

Hlavný vedecký pracovník OpenAI Jakub Pachocki išiel 22. novembra ďalej. Navrhol „spoločné limity“ založené na perplexite a ďalších meraniach, ktoré by sa vývojári zaviazali neprekročiť, kým monitorovanie správania AI nedosiahne konkrétny míľnik. Amodeiho esej víta meranie založené na perplexite ako krok k ukazovateľu schopností. Limity však nepodporuje a obe laboratóriá navrhujú rôzne nástroje: Pachockiho je spoločná metrika, Amodeiho je zákonná čakacia lehota a regulátor, ktorý môže povedať nie.

## Čo esej nedokáže ukázať

Námietku vyvoláva samotná argumentácia eseje. „Nikto by nemal veriť samoregulácii veľkých technologických spoločností ako úplnému riešeniu,“ píše Amodei, pretože „stačí, aby jedna spoločnosť prestala dodržiavať pravidlá, a verejnosť je ohrozená“. Jediný spôsob, ako zabezpečiť všeobecné dodržiavanie, je podľa neho nariadiť ho zákonom. Spoločnosť, ktorá to hovorí, dala čitateľovi mierku na posúdenie vlastného odkladu: jedno laboratórium, ktoré sa na šesť týždňov spomalí, nikoho nechráni, ak to isté neurobí rival.

Zákazníci vidia náklady skôr než prínos. Pozastavené všeobecné vydanie znamená, že vývojári a firmy čakajú na model, s ktorým počítali, a esej neuvádza dátumy uvedení, ktoré posunula. Rozsah bezpečnostného úsilia stojí na číslach, ktoré o sebe dodáva sama spoločnosť, napríklad na počte presunutých pracovníkov a opravených problémov.

Najbližšou skúškou je január, keď má predtrénovanie začať alebo sa znova odložiť. Amodei hovorí, že bude „pravidelne zverejňovať aktuálne informácie o tempe našej práce na špičke“. Stále si myslí, že zastavenie vývoja AI je „nerealizovateľné aj nežiaduce“, a v zátvorke dodáva: „ak by sme niekedy dospeli k opačnému názoru, zastavili by sme sa“.

## Použité zdroje

- Amodei, D. (2026). *We Must Pace the Frontier*. https://darioamodei.com/post/we-must-pace-the-frontier
- Amodei, D. (2026). *We Must Pace the Frontier, Part 2*. https://darioamodei.com/post/we-must-pace-the-frontier-part-2
- Anthropic (2026). *Server firmware vulnerability CVE-2026-97631*. https://www.anthropic.com/research/server-firmware-vulnerability
- OpenAI (2026). *Managing frontier AI risk: From training to deployment*. https://openai.com/index/managing-frontier-ai-risk
- Pachocki, J. (2026). *Perplexity and Intelligence*. OpenAI. https://openai.com/index/perplexity-and-intelligence
