+++
title = "AI zasahuje väčšinu zamestnaní, no málokedy väčšinu práce"
slug = "ai-zasahuje-vacsinu-zamestnani-no-malokedy-vacsinu-prace"
description = "Druhá štúdia o používaní AI od Googlu, vychádzajúca zo 60 miliónov interakcií s Gemini zo septembra 2026, zistila, že 250 pracovných činností tvorí takmer tri štvrtiny používania AI v práci. Tieto činnosti sa vyskytujú v približne 78 % povolaní, no polovicu práce alebo viac tvoria len v 11 % z nich. Autori to nazývajú pokračujúcim dopĺňaním ľudskej práce; dáta však nepovedia, či je niekto produktívnejší."
tags = ["business", "research"]
date = 2026-12-18T03:20:58+01:00
draft = false
+++

Je desať minút po šiestej večer a elektrikár stojí v technickej miestnosti pri otvorenom rozvádzači. Čerpadlo na treťom poschodí budovy tento týždeň dvakrát vyhodilo istič a nájomca chce správu ešte pred víkendom. Elektrikár odfotí štítok, napíše do telefónu číslo modelu a opýta sa, aký prúd má motor pri plnom zaťažení odoberať. Potom sa opýta na článok miestnej normy, ktorý sa týka odpojovača, čo má pred sebou. Na zadnej bočnici dodávky nadiktuje tri vety o tom, čo zistil, a požiada o upravený záznam o údržbe. Celá výmena trvá jedenásť minút. Ostatných sedem hodín jeho dňa sa bez AI zaobišlo.

*Úvodná a záverečná scéna tohto článku sú ilustračné; osoby v nich sú vymyslené.*

Program Google AI & Economy zverejnil 15. decembra preprint, ktorý takých ľudí, ako je on, opisuje číslami. Práca s názvom „Useful, Ubiquitous, Uneven“ je druhým vydaním štúdie ATLAS, ktorá priraďuje používanie produktov Googlu s AI k oficiálnym zoznamom povolaní a činností, s ktorými pracujú ekonómovia. Zhŕňa ju veta, že AI „sa dotýka väčšiny zamestnaní, no zriedka väčšiny zamestnania“. Autormi sú výskumníci Googlu, medzi nimi James Manyika, a preprint neprešiel recenzným konaním. Ďakuje Diane Coyleovej, Michaelovi Spenceovi a Davidovi Autorovi za posúdenie, to však nie je to isté ako recenzia v odbornom časopise.

## Čo sa počítalo

Vzorku tvorí 60 miliónov anonymizovaných interakcií zo septembra 2026, teda štyrikrát viac než 15 miliónov v prvom vydaní, ktoré vyšlo v júli. Pochádzajú z aplikácie Gemini, z režimu AI Mode vo Vyhľadávaní Googlu a z rozhrania Gemini API zo 151 krajín. Osobné údaje sa odstraňujú ako prvé. Klasifikátor Gemini 3.1 Flash Lite zhrnie každú konverzáciu a zaradí ju do práce alebo mimo práce. Nástroj DeepMindu na zhlukovanie potom priradí pracovné konverzácie k O*NET, americkému vládnemu katalógu povolaní a ich úloh, a k číselníkom povolaní Medzinárodnej organizácie práce. Žiadna analýza nezahŕňa segment s menej než desiatimi používateľmi.

Práca je menšou časťou obrazu. Deväť z desiatich konverzácií sa týka niečoho iného. Učenie je druhou najväčšou kategóriou, 16,9 % všetkých konverzácií, za voľným časom a pred prácou s 9,7 %.

## Tvar zamestnania

O*NET člení povolania na úlohy, ktoré patria do jedného zamestnania, ale aj na 2 083 podrobných pracovných činností, ktoré presahujú hranice zamestnaní, napríklad „napísať reklamný alebo propagačný materiál“ či „analyzovať obchodné alebo finančné údaje“. Podľa druhého zoznamu autori zistili, že 250 činností, teda 12 % zoznamu, tvorí 73,2 % používania AI v práci. Týchto 250 sa vyskytuje v 722 z 923 povolaní, čiže v 78,2 %. Polovicu činností zamestnania alebo viac však tvoria len v 10,8 % povolaní. Najčastejšie činnosti pripomínajú písací stôl: písanie propagačných materiálov, úprava softvéru, návrh webových stránok, tvorba finančných modelov, príprava zmlúv a dokumentácie na zabezpečenie súladu s predpismi, preklad, zadávanie údajov.

Štúdia zároveň zisťuje, že používanie sa šíri. Určité používanie AI sa teraz objavuje v 1 858 z 2 083 činností. Povolania s najväčším používaním na jedného pracovníka, medzi ktoré patria aj softvéroví vývojári, vytvorili v prvom vydaní asi 69 % pracovných konverzácií a v tomto asi 63 %. Autori to čítajú ako „postupné šírenie namiesto náhleho, plošného prevratu“. Činnosti, pri ktorých AI nikto nepoužíva, sú tie, ktoré sa viažu na málo povolaní: mediánom sú štyri, oproti siedmim pri činnostiach, kde sa používanie zaznamenalo.

Povolania bielych golierov generujú okolo 90 % používania AI v práci. Fyzické a manuálne povolania generujú necelých 10 %, pričom remeselné profesie, teda elektrikári, inštalatéri, tesári a mechanici, prispievajú 5,9 %. Tieto skupiny tvoria 56,9 % pracovných miest vo svete, takže ich podiel na používaní je menej než jedna sedmina ich podielu na zamestnanosti. Služby a predaj sú ešte nižšie, 1,9 % používania oproti 17,9 % zamestnanosti. Práca uvádza, že remeselníci používajú AI na diagnostiku porúch, kontrolu špecifikácií súčiastok a bezpečnostných predpisov a na písanie záznamov o údržbe.

## Čo dáta nepovedia

Autori uvádzajú vlastné obmedzenia hneď na začiatku. Záznamy ukazujú, na čo sa ľudia pýtali, nie či im odpoveď pomohla, a telemetria sama podľa autorov „nedokáže priamo zachytiť zámer používateľa ani výsledky produktivity“. Vzorka vynecháva podnikové účty Workspace, Vertex AI, platené používanie API, AI Overviews, NotebookLM a agentické používanie (agentic), takže používanie vo firmách môže byť podhodnotené. Klasifikácia modelom prináša chybu a tá rastie pri najjemnejšej úrovni detailu. Porovnania s prvým vydaním sú citlivé na väčšiu vzorku a na zmenu koncového bodu modelu, preto práca porovnáva len hrubé súhrny. V poznámke pod čiarou autori dodávajú, že podľa ich najlepšieho odhadu sa od prvej štúdie podstatne nezvýšil ani podiel úloh zamestnania, ktoré AI pokrýva, ani objem práce, ktorú vykoná od začiatku do konca.

Táto výhrada je dôležitá pre čítanie titulku. Slová „široké a plytké“ opisujú počet konverzácií v produktoch jednej spoločnosti. Nehovoria, koľko hodnoty z práce tieto konverzácie nesú. Jediná dobre mierená otázka môže znamenať viac než sto nahodilých a štúdia ich nevie od seba odlíšiť.

Zapadá však do skoršej práce. Výskumníci Microsoftu na 200 000 konverzáciách s Bing Copilot v roku 2025 uviedli, že „väčšina povolaní má zložky informačnej práce“ a že použiteľnosť AI zasahuje všetky odvetvia. Prvé vydanie Googlu, zostavené z údajov z apríla 2026, zistilo rovnakú šírku a rovnakú plytkosť. Záznamy dvoch spoločností, ktoré ukazujú rovnakým smerom, presviedčajú viac než záznamy jednej, hoci ide v oboch prípadoch o záznamy z produktov ich vlastníkov.

## Ten istý rok, iné meranie

Prieskumy medzi zamestnancami nehovoria o tenkom plátku. Prieskum spoločnosti Perceptyx medzi 1 378 zamestnanými dospelými v Severnej Amerike, Európe a Austrálii, realizovaný v októbri a zverejnený 8. decembra, zistil, že medzi zamestnancami s najpozitívnejšou skúsenosťou s AI sa 68 % obáva, že jej používanie povedie ostatných k tomu, že budú ich prácu vnímať ako menej hodnotnú. Medzi ostatnými používateľmi AI to bolo 42 %. Menej než štyria z desiatich používateľov AI uviedli, že ich organizácia jasne vysvetľuje, ako AI ovplyvní ich zamestnanie. Zo zástupcov vedenia 62 % uviedlo, že ich organizácia vysvetlila, čo AI znamená pre jednotlivé role, ale súhlasila len približne štvrtina radových zamestnancov. Ide o prieskum dodávateľa, tu sprostredkovaný z druhej ruky cez HR Dive, a nezverejňuje veľkosti podskupín.

Oba zdroje merajú niečo iné a práve vzdialenosť medzi nimi je podstatou veci. Ak AI pokrýva malú časť väčšiny zamestnaní, úzkosť môže bežať ďaleko pred tým, čo softvér robí. Môže však aj odrážať, že malá časť stačí na zmenu toho, kto dostane uznanie za prácu.

## Dosah, nie hĺbka

Najprekvapivejšie číslo v práci sa netýka zamestnaní, ale zemepisu. Viac než 90 % rozdielov medzi krajinami pochádza z toho, koľko ľudí používa AI týždenne na obyvateľa, nie z toho, koľko toho robí každý používateľ. Najvyššia pätina krajín má 26-krát viac týždenných používateľov na obyvateľa než najnižšia pätina, zatiaľ čo ľudia, ktorí AI používajú, sa v objeme konverzácií líšia len 1,3-krát. Obmedzenie porovnania na ľudí s prístupom na internet zmenšuje rozdiel z 26-násobku na 7-násobok. V spodnej pätine krajín je online 28 % obyvateľov a základné mobilné dáta stoja 7 % mesačného príjmu. Dospelí vo veku 18 až 34 rokov používajú AI na obyvateľa dvakrát častejšie než dospelí vo veku 45 až 64 rokov.

Autori na záver uvádzajú, že údaje podporujú „pokračujúce dopĺňanie úloh namiesto náhleho vytláčania“. Dodávajú tiež, že len dlhodobé a experimentálne dôkazy ukážu, či sa ušetrený čas mení na produktivitu a ako závislosť od AI mení zručnosti, kariéry a mzdy.

Elektrikár v technickej miestnosti nič z toho nevidí. Zatvorí rozvádzač, prepíše záznam do knihy budovy a ide domov. Zajtra bude ručne zapájať podrozvádzač. Štúdia započíta jeho jedenásť minút ako používanie AI v práci a robí to správne. Pre ostatných sedem hodín nemá stĺpec.

## Použité zdroje

- Abi-Rafeh, R., Aimard, G., Chen, Y., Codreanu, M., Iscenko, Z., Levine, J., et al. (2026). *Useful, Ubiquitous, Uneven: Findings from Google's AI & Economy ATLAS 2.0*. https://arxiv.org/abs/2612.24667
- Iscenko, Z., Strand, S., Chen, Y., Aimard, G., Codreanu, M., Sampathkumar, V., et al. (2026). *Google's AI & Economy ATLAS v1.0: Mapping Gemini Usage in the Economy*. https://arxiv.org/abs/2608.00038
- Kalser, L. (2026). *Employees worry leaders will give AI the credit for their work, survey finds*. HR Dive, 17 December 2026. https://www.hrdive.com/news/employees-worry-leaders-will-give-ai-the-credit-for-their-work-survey-find/886215/
- Tomlinson, K., Jaffe, S., Wang, W., Counts, S., & Suri, S. (2025). *Working with AI: Measuring the Applicability of Generative AI to Occupations*. https://arxiv.org/abs/2507.07935
