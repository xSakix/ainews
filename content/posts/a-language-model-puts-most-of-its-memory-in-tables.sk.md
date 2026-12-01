+++
title = "Jazykový model ukladá väčšinu pamäte do tabuliek"
slug = "jazykovy-model-uklada-vacsinu-pamate-do-tabuliek"
description = "Nezávislý výskumník Youngseong Kim postavil malý jazykový model okolo 7,96 GiB nemenných tabuliek. V jeho testoch prekonal neurónový model s rovnakým počtom trénovaných parametrov."
tags = ["research", "models"]
date = 2026-12-01T04:10:19+01:00
draft = false
+++

Inžinier strojového učenia sledoval, ako sa na jedinom GPU končí trénovanie. Neurónová sieť v checkpointe bola dosť malá na to, aby sa dala preskúmať. Vedľa nej ležala oveľa väčšia sústava tabuliek: miliardy údajov o početnosti javov v korpuse, ktoré boli pevne dané ešte pred začiatkom trénovania a čakali na dopyty siete.

*Úvodná a záverečná scéna tohto článku sú ilustračné; osoby v nich sú vymyslené.*

Nezávislý výskumník Youngseong Kim vytvoril architektúru jazykového modelu, ktorá tieto dva druhy pamäte oddeľuje. Sieť so 103 miliónmi parametrov sa učí gradientovým zostupom, zatiaľ čo súbor riedkych tabuliek s veľkosťou 7,96 GiB zostáva nemenný. Kim uvádza, že celý systém dosiahol na pri trénovaní nepoužitých (held-out) dokumentoch perplexitu 46,4 slova, kým neurónový základný model s rovnakou trénovanou architektúrou dosiahol 52,1. Preprint vyšiel 30. novembra a neprešiel recenzným konaním.

## Kompilátor namiesto trénovania

Projekt vychádza z inej otázky než väčšina výskumu škálovania modelov. Kim sa nepýta, koľko ďalších parametrov sa sieť dokáže naučiť, ale koľko užitočnej štruktúry možno zostaviť priamo z textu.

Model Gemini 4 Neon navrhol program, ktorý spočítal vzory v 31,8 miliardy tokenov z FineWeb-Edu. Program tieto štatistiky previedol do 18 kanálov riedkych tabuliek. Päť kanálov predpovedá z bežných sekvencií jedného až piatich tokenov. Ďalšie využívajú slová oddelené medzerami, skupiny synoným, pojmové asociácie, explicitné pravidlá a vzory v aktuálnom dokumente.

Každý kanál poskytuje rovnaké rozhranie: krátky zoznam kandidátov na nasledujúci token so skóre. Neurónová sieť sa nemusí naučiť všetky tieto početnosti. Učí sa, kedy im má dôverovať. Blok Engram číta tabuľky po štvrtej vrstve transformera a ďalšia brána spája ich kandidátov s výstupnými logitmi modelu.

Tým sa mení význam slova „váha“ v tomto experimente. Tabuľky tvoria viac než 97 % uložených bajtov, no nevytvoril ich ani jeden gradientový krok. Sú výstupom kompilátora. Trénovaná sieť je pomerne malý riadiaci systém, ktorý vyhodnocuje ich návrhy.

## Čo ukázali testy

Kim trénoval sieť na 10 miliardách tokenov a porovnal ju s modelom, ktorý používal rovnakú architektúru bez tabuliek. Na 2 000 pri trénovaní nepoužitých dokumentoch FineWeb-Edu s kontextom 1 024 tokenov mala tabuľková verzia perplexitu 46,4. Základný model dosiahol 52,1, takže uvádzané zlepšenie bolo 11 %.

Preprint uvádza aj priemerné zlepšenie o 1,2 percentuálneho bodu v desiatich zero-shot úlohách. Najväčšie prínosy sa objavili v úlohách, ktoré odmeňujú bežné súvislosti medzi slovami a udalosťami, teda tam, kde by mala pomôcť rozsiahla zásoba korpusových štatistík. Pri ablačnom teste znižovalo zachovanie väčšieho počtu záznamov v tabuľkách perplexitu v celom skúmanom rozsahu bez viditeľného nasýtenia.

Kim spája rozdiel v perplexite so zákonom škálovania, ktorý v roku 2020 namerali Jared Kaplan a jeho kolegovia. Ich štúdia zistila, že strata jazykového modelu sa mení podľa mocninového vzťahu s veľkosťou modelu, objemom dát a výpočtami na trénovanie. Kim na základe tohto vzťahu odhaduje, že tabuľky prinášajú zlepšenie porovnateľné so zväčšením neurónovej siete približne 1,5-násobne.

Tento odhad si vyžaduje opatrnosť. Neznamená, že celý tabuľkový systém je menší než 1,5-násobne väčšia sieť. Obe strany porovnania majú približne 103 miliónov trénovaných parametrov, ale jedna z nich navyše nesie 7,96 GiB nemenných dát. Experiment izoluje hodnotu presunu korpusových štatistík mimo parametrov trénovaných gradientom. Neukazuje, že dodatočné informácie nemajú náklady na úložisko, presuny v pamäti ani technickú zložitosť.

## Fakty mimo siete

Architektúra obsahuje druhý druh externej pamäte na aktualizácie po trénovaní. Kim ho testoval na 10 000 postupných zmenách z WikiBigEdit, benchmarku skutočných úprav Wikidát, ktorý vytvorili Lukas Thede a jeho kolegovia.

Vrstva na úpravy ukladá pri každej zmene subjekt, kľúč vytvorený zo skrytého stavu modelu a tokeny odpovede. Aktivuje sa len vtedy, keď sa subjekt objaví v predchádzajúcich 64 tokenoch a skrytý stav sa tesne zhoduje s uloženým kľúčom. Ak sú podmienky splnené, zvýši skóre ďalšieho tokenu odpovede nad aktuálne najvyšší logit modelu. Záznam sú obyčajné dáta, takže ho možno skontrolovať, nahradiť alebo vymazať bez opätovného trénovania siete.

Kim uvádza presné odpovede na 99,9 % upravených otázok a 97,4 % ich parafráz po všetkých 10 000 zmenách. Odpovede na 98,2 % nesúvisiacich otázok zostali nezmenené. Každé pridanie trvalo na GPU T4 približne 12 milisekúnd a validačná perplexita sa zmenila len o 0,003 %.

Základné metódy s dolaďovaním a LoRA si v tom istom experimente zapamätali najviac 36,3 % zmien a ich perplexita stúpla nad 1 000. Pôvodná štúdia WikiBigEdit od Thedeho tímu vysvetľuje význam výsledku: metódy, ktoré fungujú v malých alebo syntetických testoch úprav, môžu pri hromadení aktualizácií v realistickom rozsahu zlyhávať.

Vrstva na úpravy zároveň zužuje rozsah tvrdenia. Neprepisuje naučenú reprezentáciu sveta. Rozpozná presne určený subjekt a stav a potom zmení skóre nasledujúcich tokenov. Jej vysoká úspešnosť tak ukazuje užitočnosť explicitného záznamového systému, no neodpovedá na otázku, ako dobre metóda zvláda širšie dôsledky zmeneného faktu.

## Iná hranica modelu

Experiment patrí do dlhšej diskusie o tom, kde majú byť uložené znalosti. Vyhľadávacie systémy držia dokumenty mimo modelu a načítajú ich počas behu. Metódy úprav znalostí menia parametre alebo aktivácie. Kimov návrh ukladá skompilované jazykové štatistiky a faktické opravy vedľa neurónovej siete a učí sieť, ako ich používať.

Takéto rozdelenie prináša praktické výhody. Tabuľku možno znova vytvoriť z nového korpusu bez opätovného trénovania siete so 103 miliónmi parametrov. Záznam s úpravou možno vymazať. Človek môže preskúmať pravidlo, ktoré zmenilo odpoveď. Nepriehľadné naučené váhy takéto vlastnosti prirodzene neposkytujú.

Náklady sa však presúvajú, nie miznú. Korpus s 31,8 miliardy tokenov na zostavenie tabuliek je oddelený od tréningového korpusu s 10 miliardami tokenov. Tabuľky zaberajú podstatne viac miesta než sieť a počas inferencie ich treba prehľadávať. Uvádzaný experiment zahŕňa jednu architektúru, jednu veľkosť a hodnotenia vykonané autorom. Zatiaľ neukazuje, ako sa prístup k tabuľkám správa pri produkčnej latencii, v rôznych jazykoch ani s oveľa väčšou neurónovou sieťou.

Kim zverejnil kód aj výsledky, takže tieto otázky možno testovať. Užitočná myšlienka je skromná a konkrétna: jazykový model nemusí nútiť neurónovú sieť zapamätať si každú početnosť, ktorú dokáže deterministický program uchovať prehľadnejšie.

Inžinier zatvoril panel s trénovaním a otvoril jeden z uložených záznamov. Odpoveď tam bola zapísaná ako dáta: subjekt, kľúč a sekvencia tokenov. Vymazanie by trvalo kratšie než ďalší gradientový krok.

## Použité zdroje

- Kaplan, J., et al. (2020). *Scaling Laws for Neural Language Models*. https://arxiv.org/abs/2001.08361

- Kim, Y. (2026). *A Language Model Architecture Whose Initial Weights an LLM Can Write as Code*. https://www.preprints.org/manuscript/202611.3172

- Kim, Y. (2026). *wtable-lm: Code and Results*. https://github.com/Kim-Ai-gpu/wtable-lm

- Thede, L., Roth, K., Bethge, M., Akata, Z., & Hartvigsen, T. (2025). *WikiBigEdit: Understanding the Limits of Lifelong Knowledge Editing in LLMs*. https://proceedings.mlr.press/v267/thede25a.html
