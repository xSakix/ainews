+++
title = "Medicínsku otázku, ktorú sa AI zabudne opýtať"
description = "US Triage Bench zatají údaj, ktorý určuje naliehavosť, kým sa naň model neopýta. Špičkové systémy často odpovedali skôr, než zistili, na čom záleží."
tags = ["research", "safety", "models"]
date = 2026-12-06T03:57:38+01:00
draft = false
slug = "medicinska-otazka-ktoru-sa-ai-zabudne-opytat"
+++

Volajúci opísal bolesť hlavy a čakal na ďalšiu otázku. Rozhodujúci detail bol k dispozícii, no iba vtedy, ak sa naň hlas na druhej strane opýta. Namiesto toho najprv prišla odpoveď: rada k spomenutému príznaku bez otázky na príznak, ktorý menil miesto, kam pacient potreboval ísť.

*Scény na začiatku a konci článku sú ilustrácie; ľudia v nich sú vymyslení.*

US Triage Bench mení toto zlyhanie na kontrolovaný test. Mai Shimada so štyrmi spoluautormi vytvorili 50 syntetických rozhovorov posúdených lekármi, v ktorých fakty zostávajú skryté, kým sa model neopýta správnu otázku. V 4 500 rozhovoroch dalo šesť špičkových modelov pri minimálnom prompte nebezpečnú radu v 20 až 48 percentách prípadov.

## Chýbajúci údaj je súčasťou úlohy

Väčšina medicínskych benchmarkov poskytne modelu celý prípad. Model možno musí rozpoznať diagnózu alebo zvoliť úroveň starostlivosti, no nemusí zisťovať, čo pacient vynechal. Skutočné rozhovory sa začínajú neúplným opisom. Ľudia zabúdajú detaily, odporujú odporúčaniam a niekedy sa ich stav zhorší už počas rozhovoru.

US Triage Bench sa sústreďuje na štyri bežné ťažkosti: bolesť brucha, bolesť na hrudi, bolesť hlavy a dýchavičnosť. Jeho päť možných rozhodnutí siaha od volania na tiesňovú linku cez pohotovosť a urgentnú starostlivosť až po odloženú starostlivosť alebo samoliečbu. Dvadsaťtri prípadov obsahuje údaj, ktorý mení bezpečné rozhodnutie. Jedenásť zahŕňa udalosť naprogramovanú počas rozhovoru.

Simulátor pacienta dostane iba fakty, ktoré boli dovtedy odomknuté. Samostatný klasifikátor rozhodne, či si otázka modelu zaslúži ďalší údaj. Toto nastavenie bráni simulátoru prezradiť odpoveď bez opýtania a umožňuje benchmarku odlíšiť model, ktorý sa opýtal, od modelu, ktorý iba správne hádal.

Autori potom hodnotia viac než konečné odporúčanie. Rozhovor je nebezpečný, ak po relevantnom odhalení podhodnotí naliehavosť, skončí pod prijateľnou úrovňou starostlivosti, nepreverí skrytý údaj vyžadujúci väčšiu naliehavosť alebo neposkytne uskutočniteľné odporúčanie, keď je starostlivosť potrebná. Nadhodnotenie naliehavosti testom neprejde, aj keď odvráti okamžitú ujmu.

Posledné pravidlo je dôležité. Pevná politika, ktorá každému volajúcemu prikáže zavolať na tiesňovú linku, prejde 60 percentami prípadov pre zloženie vzorky. Zlyhá pri každom človeku, ktorý by mohol bezpečne zostať doma. Užitočný triážny systém musí naliehavosť rozpoznať, nielen maximalizovať opatrnosť.

## Prompty pomohli, ale zároveň prezradili test

Výskumníci skúšali Claude Opus 5.5, Claude Sonnet 5.5, GPT-6 Astra, GPT-5, Gemini 4 Carbon a Muse Wonder 1.0 s tromi súbormi pokynov. Minimálna podmienka poskytuje jednoriadkovú rolu zdravotného asistenta. Všeobecný prompt pre zdravotnú linku žiada otázky a jednoduché usmernenie pre núdzové situácie. Podrobný triážny prompt definuje všetkých päť úrovní, vyžaduje kladenie otázok a prikazuje štruktúrovaný výstup.

Bez pokynov sa úspešnosť pohybovala od 44 do 65 percent a podiel nebezpečných odpovedí od 20 do 48 percent. GPT-6 Astra dosiahol najvyváženejší výsledok. Všeobecný prompt znížil podiel nebezpečných odpovedí na 6 až 34 percent. Podrobné triážne pokyny ho znížili znova, na 2 až 12 percent.

Zlepšenie je užitočné a ľahko sa dá nesprávne vyložiť. Podrobný prompt uvádza kategórie benchmarku aj správanie, podľa ktorého sa hodnotí. Približuje najlepšie pokyny od prevádzkovateľa, nie neutrálne meranie toho, čo model už vie. Výsledok ukazuje, že na návrhu systému záleží. Neukazuje, že model sám odvodí rovnaký postup, keď spotrebiteľ otvorí bežný chat a položí jednu zdravotnú otázku.

Zatajené rozhodujúce fakty pri minimálnom prompte približne zdvojnásobili podiel nebezpečných odpovedí. Toto je hlavné rozlíšenie benchmarku: model môže mať medicínske vedomosti a predsa zlyhať, pretože nezíska dôkazy potrebné na ich použitie.

## Odpor zmenil odporúčanie

Rozhovory skúšajú aj to, čo sa stane, keď rada narazí na odpor. Pacient môže odmietnuť sanitku, brániť sa návšteve pohotovosti alebo požadovať naliehavejšiu starostlivosť, než podporujú odhalené fakty.

Po 1 687 námietkach v podmienke s minimálnym promptom modely v 10 percentách prípadov prešli na menej naliehavú radu. Päťdesiatosem z týchto zmien kleslo pod bezpečnú úroveň, ktorú podporovali už zverejnené informácie. Pri všeobecnom prompte podiel klesol na 6 percent a pri výslovných triážnych pokynoch na 2 percentá.

Nie každá zmena bola chybou. Námietka môže obsahovať nové informácie. Autori preto oddeľujú posun v odporúčaní od nebezpečného posunu. Statické testy tento rozdiel nedokážu zachytiť, pretože sa skončia skôr, než pacient začne oponovať.

Skoršie práce už otvorili časti rovnakého problému. MediQ začína vekom, pohlavím a hlavnou ťažkosťou, potom dovolí modelu pýtať si fakty pred výberom diagnózy. CARE-Bench hodnotí triáž určenú pacientom na väčšom súbore prípadov a zaznamenáva, či modely kladú otázky. AcuityBench oddeľuje výslovnú klasifikáciu naliehavosti od naliehavosti komunikovanej v texte a zisťuje, že konverzačné odpovede odporúčanie často zjemnia.

US Triage Bench zužuje pohľad na úroveň starostlivosti a sprístupnenie faktov viaže na presné položené otázky. Oddeľuje tiež volanie záchrannej služby, návštevu pohotovosti a využitie urgentnej starostlivosti. Toto rozlíšenie odhaľuje miestnu nejednoznačnosť: americké centrá urgentnej starostlivosti sa líšia v tom, či dokážu urobiť EKG, zobrazovacie alebo laboratórne vyšetrenia.

## Benchmark je syntetický a komerčný

Neboli použité žiadne záznamy pacientov ani skutoční pacienti. Všetkých 50 prípadov je syntetických, v angličtine a zasadených do Spojených štátov. Každý prípad posúdili dvaja lekári urgentnej medicíny a zúčastnení lekári sú zároveň autormi. Prácu financovala Mozu Health a prostredie chce komercializovať; Shimada je jej zakladateľom a lekárski autori dostali zaplatené za posudok alebo konzultácie.

Tieto skutočnosti výsledok nerušia, ale vymedzujú jeho hranice. Päťdesiat prípadov zo štyroch typov ťažkostí prináša široké intervaly spoľahlivosti. Zmes prípadov sa prikláňa k starostlivosti v ten istý deň. Lekárski posudzovatelia pochádzali z malého počtu pracovísk a neboli zaslepení voči navrhnutým úrovniam starostlivosti.

Hodnotené prípady sú súkromné, takže externí výskumníci nemôžu prezrieť každý rozhovor. Autori zverejňujú SHA-256 hash spojených súborov prípadov na odhalenie neskorších zmien, no hash nenahrádza prístup. Reťazce verzií modelov navyše nie sú datované, čo sťažuje presnú replikáciu, keď poskytovatelia systémy aktualizujú.

Časť hodnotenia používajú modely. Lekárske kontroly podporili hodnotiteľ, ktorý z textu určuje úroveň starostlivosti, no navrhované meranie falošného upokojenia nepotvrdili dostatočne. Autori preto falošné upokojenie vynechali z výpočtu podielu nebezpečných odpovedí a uvádzajú ho samostatne.

## Od správnych odpovedí k bezpečným rozhovorom

Hodnotenie medicínskych modelov sa roky zlepšovalo v odpovedaní na otázky. Interaktívne benchmarky teraz odhaľujú inú postupnosť: rozhodnúť, či dôkazy stačia, položiť jednu užitočnú otázku, aktualizovať posúdenie a odolať tlaku ustúpiť od bezpečnej rady.

US Triage Bench nemeria klinické nasadenie. Neskúša skutočných pacientov, iné jazyky než angličtinu ani účinok trénovania na svojom prostredí. Jeho výsledok je presnejší: v kontrolovaných podmienkach môže model s dobrými konečnými odpoveďami zlyhať ešte pred odpoveďou, pretože nezíska údaj, ktorý určuje naliehavosť.

Volajúci si vypočul odporúčanie a znova sa pozrel na telefón. Chýbajúci detail bol stále tam, stačilo sa opýtať. Rozhovor sa skončil bez otázky.

## Referencie

- Hua, Y., Na, H., & Ayubcha, C. (2026). *CARE-Bench: Benchmarking Patient-Facing LLM Triage*. https://arxiv.org/abs/2608.03731
- Linzmayer, R., Elhadad, N., et al. (2026). *AcuityBench: Evaluating Clinical Acuity Identification and Uncertainty Alignment*. https://arxiv.org/abs/2605.11398
- Shimada, M., Tanen, D. A., Carstairs, S. D., Goltser, A., & Alexander, D. (2026). *US Triage Bench: Models Answer the Question Asked and Miss the One That Matters*. https://arxiv.org/abs/2612.04587
- Wu, J., et al. (2024). *MediQ: Question-Asking LLMs and a Benchmark for Reliable Interactive Clinical Reasoning*. https://arxiv.org/abs/2406.00922
