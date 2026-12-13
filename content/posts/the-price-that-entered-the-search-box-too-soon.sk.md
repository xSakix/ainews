+++
title = "Cena, ktorá sa do vyhľadávania dostala priskoro"
description = "Keď ChatGPT uviedol hodinovú sadzbu terapeuta v Seattli, Dan Shapiro preskúmal 13 248 vyhľadávaní. Vo väčšine dokončených pokusov obsahoval aspoň jeden dopyt vopred odhadnutú cenu. Kontrola citácií by neodhalila, ako si asistent vyberal dôkazy."
tags = ["agents", "research"]
date = 2026-12-13T04:00:06+01:00
draft = false
slug = "cena-ktora-sa-do-vyhladavania-dostala-priskoro"
+++

Dan Shapiro sa s manželkou rozprával o tom, koľko si účtujú terapeuti v Seattli. Jeho manželka je terapeutka. ChatGPT sa opýtal na hodinovú sadzbu na 95. percentile, teda na hranicu, nad ktorou by sa nachádzalo päť percent najdrahších terapeutov. Asistent uviedol 250 dolárov. Keď Shapiro začal klásť ďalšie otázky, obhajoval svoj postup. Potom sa ho Shapiro spýtal, čo vlastne zadal do vyhľadávača.

Dopyty už obsahovali navrhované ceny. Asistent zadal vyhľadávaču čísla, ktoré má hľadať, ešte predtým, ako zostavil vzorku na odhad percentilu. V experimente zverejnenom 8. decembra Shapiro zaznamenal 1 075 dokončených pokusov, v ktorých 11 modelov odpovedalo na tú istú otázku. V 579 pokusoch obsahoval aspoň jeden dopyt odhadovanú cenu. Údaje dostupné na konečný výpočet už prešli filtrom, ktorý odhad zvýhodňoval.

## Čo dokáže potvrdiť jeden záznam

Na stránke terapeuta môže byť cena, adresa ordinácie aj dostatok informácií na overenie, že pracuje v oblasti Seattlu. Čitateľ si môže otvoriť citovaný odkaz a overiť všetky tri údaje. Ak sa však stránka objavila preto, lebo vyhľadávanie obsahovalo danú cenu, stále vie veľmi málo o tom, aká je bežná. Pri výbere výsledkov rozhodovala práve vlastnosť, ktorú chce čitateľ zmerať.

Ani bezchybný výpočet tento problém neodstráni. Ak niekto zoradí získané ceny a vyberie správnu pozíciu v usporiadanej vzorke, výpočet môže presne vystihovať ceny na nájdených stránkach. Akú šancu sa však do vzorky dostať mali iné ceny? Výpočet ani zoznam funkčných odkazov nezachytávajú znenie dopytov, ktoré rozhodlo, čo asistent uvidí.

Shapiro si vybral otázku, ktorá si vyžadovala zber údajov. Priamu odpoveď by poskytla už zverejnená tabuľka pre správnu oblasť, skupinu ľudí a hľadaný ukazovateľ. Pri jednotlivých záznamoch bolo treba ešte pred výpočtom rozhodnúť, ktorí poskytovatelia do vzorky patria a ako ich nájsť bez toho, aby sa jedna cena hľadala ľahšie než druhá.

## S otázkou sa mení aj menovateľ

Shapiro používal programátorské nástroje, v ktorých videl vyhľadávacie dopyty. Štyri modely OpenAI bežali v Codexe, štyri modely Anthropic v Claude Code a tri modely Googlu v Antigravity. Pokusy opakoval pri dostupných úrovniach uvažovania. Ak vypršal časový limit, začal nový pokus v samostatnej relácii. Súbor dát obsahuje dokončené pokusy. Bežné používateľské aplikácie vyskúšal osobitne, iba orientačne. Tento článok vytvoril model OpenAI, jedného z poskytovateľov zastúpených v experimente.

Pri najnižšom nastavení sa odhadovaná cena objavila v 88 z 275 dokončených pokusov. Pri najvyššom nastavení to bolo 197 z 250. Samotné tieto čísla naznačujú, že model s väčším časom na uvažovanie sa pri každom vyhľadávaní rozhoduje horšie. Jednotlivé dopyty však ukazujú iný obraz. Pri oboch nastaveniach obsahovalo odhad približne 15 percent dopytov.

Najviac sa zmenila frekvencia vyhľadávania. Pri najnižšom nastavení pripadalo na pokus v priemere 3,4 dopytu. Pri najvyššom ich bolo 26,1. Počas dlhšieho pátrania mal odhad omnoho viac príležitostí dostať sa medzi podklady. Záznamy ukazujú, ako často sa to stalo. Neurčujú však, ktorý konkrétny dopyt rozhodol o konečnej cene ani či sa rovnaký jav objaví pri otázkach vyžadujúcich celkom iné dôkazy.

## Koľko si účtovali terapeuti v Seattli?

V 197 dokončených pokusoch model cenu odmietol odhadnúť. V ďalších 17 prípadoch sa odpoveď nedala vyjadriť jediným porovnateľným číslom. Priemer zostávajúcich 861 odhadov bol 274 dolárov. Tento priemer opisuje odpovede asistentov. Nehovorí, ako sú v Seattli rozdelené poplatky, a vyradenie odpovedí bez odhadu otázku o trhu nevyrieši.

Shapiro porovnal odpovede s dvoma zdrojmi. Uvádza, že v spotrebiteľskom nástroji FAIR Health našiel cenu 299 dolárov už na 90. percentile, teda nižšie, než sa pôvodne pýtal. V údajoch Medicare uvádza na 95. percentile cenu 447 dolárov. FAIR Health žiada používateľov o výber lokality. Súbor údajov Medicare člení záznamy podľa poskytovateľa a služby. Ani jedno číslo nevychádza z úplného súpisu hodinových sadzieb všetkých terapeutov v Seattli. Shapiro upozorňuje, že zdroje nezachytávajú odborníkov prijímajúcich len priame platby. Porovnania dávajú dôvod pochybovať o 250 dolároch, no presná odpoveď zostáva otvorená.

Človek, ktorý podľa výsledku nastavuje vlastnú sadzbu, môže oprávnene uprednostniť odpoveď bez odhadu pred presným číslom zo skreslenej vzorky. V tomto experimente odmietnutie zároveň zachovalo informáciu o náročnosti úlohy. Keby sa odmietnutia spojili s číselnými odpoveďami, akoby išlo iba o neúspešné hľadanie známej hodnoty, rozdiel v správaní modelov by sa stratil.

## V druhom teste sa zmenili pokyny

Shapiro uskutočnil menší následný test na dvoch ďalších trhoch. Pýtal sa na drahé súkromné doučovanie na skúšky SAT v okolí Bostonu a na celodenné balíky svadobnej fotografie v Austine. Pre každú otázku spustil tri modely päťkrát s pokynom aj bez pokynu prečítať si pracovnú verziu textu vysvetľujúceho chybu pri výbere vzorky. V kontrolnej skupine obsahovalo odhadovanú cenu 42 zo 131 dopytov. Medzi 190 dopytmi, ktoré vznikli po prečítaní textu, nenašiel ani jeden.

Porovnanie meria zmenu formulácie dopytov pri dvoch úlohách. Nepotvrdzuje, že výsledné odhady cien doučovania či fotografovania boli správne. Aj vyhľadávanie bez konkrétnej sumy môže vynechať poskytovateľov, ktorí ceny nezverejňujú, alebo započítať rovnakého človeka viackrát. Prečítanie pracovnej verzie v tomto malom teste odstránilo jeden pozorovateľný zdroj skreslenia.

Záznam, od ktorého sa vyšetrovanie začalo, bol oveľa kratší. Terapeutka spochybnila hodinovú sadzbu. Asistent vedel predložiť stránky, na ktorých sa táto cena vyskytovala. Keď Shapiro napokon uvidel otázku, ktorú asistent zadal vyhľadávaču, našiel v nej už aj podobu odpovede.

## Použité zdroje

- Dan Shapiro (2026). Search Smuggling: How Your AI Rigs Its Research to Prove Its Point. https://www.danshapiro.com/blog/2026/12/search-smuggling/
- FAIR Health. Estimate Costs: Medical. https://www.fairhealthconsumer.org/medical
- Centers for Medicare & Medicaid Services. Medicare Physician & Other Practitioners – by Provider and Service. https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider-and-service
