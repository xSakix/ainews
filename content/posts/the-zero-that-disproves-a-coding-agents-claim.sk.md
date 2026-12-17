+++
title = "Nula, ktorá vyvracia tvrdenie programovacieho agenta"
description = "Nástroj formal žiada od programovacieho agenta presne formulovať, čo má jeho program robiť. Dva krátke príklady ukazujú, ako pri kontrole odlíšiť nepravdivé tvrdenie od nevydareného dôkazu pravdivého tvrdenia."
tags = ["agents", "tools", "projects"]
date = 2026-12-17T04:13:35+01:00
draft = false
slug = "nula-ktora-vyvracia-tvrdenie-programovacieho-agenta"
+++

Odpoveď v ukážke projektu je nula. Programovací agent dostal funkciu, ktorá zdvojnásobí prirodzené číslo, a tvrdenie, že výsledok je vždy nepárny. Nástroj vráti vstup, ktorý tvrdenie vyvracia. Dvojnásobok nuly je nula. Aj zvyšok po delení dvoma je nula, hoci navrhnutá vlastnosť vyžaduje jednotku.

Vývojár môže spor rozhodnúť bez toho, aby čítal čo i len riadok agentovej úvahy. Vstup, výpočet aj očakávaný výsledok sa zmestia na obrazovku. Druhý príklad z toho istého projektu vyzerá na prvý pohľad podobne. Nástroj znova hlási problém s dôkazom. Tentoraz by však bolo chybou meniť tvrdenie.

## Keď tvrdenie obstojí aj po neúspešnom dôkaze

Otvorený projekt sa volá formal. Umožňuje programovaciemu agentovi opísať funkciu a jej požadované správanie v jazyku Lean, v ktorom môže počítač kontrolovať matematické dôkazy. Druhý príklad pracuje s kruhovou štruktúrou, kde sa index po prekročení konca vráti na začiatok. Pri kladnej veľkosti má takto upravený index vždy ležať medzi nulou a veľkosťou štruktúry, bez zahrnutia hornej hranice. Implementácia, ktorá by vrátila samotnú veľkosť, by mohla ukázať o jednu pozíciu za posledný prvok.

Prvý dôkaz žiada automatiku jazyka Lean pre aritmetiku, aby naraz preukázala celý rozsah. V odpovedi zaznamenanej v projekte vidno neúspech na štvrtom riadku. Oproti zdvojnásobovaniu je tu podstatný rozdiel. Aritmetický postup opisuje podmienky, pri ktorých by mohol byť zvyšok záporný. Nenašiel však konkrétny index a kladnú veľkosť kruhovej štruktúry, pri ktorých by taký zvyšok naozaj vyšiel.

Ďalší dôkaz ponechá pôvodné tvrdenie bezo zmeny. Použije dva výsledky z knižnice jazyka Lean pre túto konkrétnu operáciu výpočtu zvyšku. Prvý hovorí, že pri kladnom deliteľovi je výsledok aspoň nula. Druhý stanovuje, že je menší ako deliteľ. Spolu dávajú presne tie dve hranice, ktoré program potrebuje. V zaznamenanom výsledku je už vlastnosť rozsahu označená ako overená.

## Kto dodáva dôkazy

Samotný formal nepotrebuje jazykový model ani kľúč API. Agent pracujúci na softvéri vyberie vlastnosť a zapíše matematickú podobu funkcie. Formal môže následne hľadať hodnoty, ktoré vlastnosti odporujú, skúšať dôkazové postupy alebo vyhľadať v knižnici výsledky, ktoré by mohli pomôcť. Konkrétny vstup, pri ktorom tvrdenie neplatí, môže agentovi ušetriť dlhý a márny pokus o dôkaz.

Na hľadanie protipríkladu slúži Plausible, nástroj na testovanie vlastností v jazyku Lean. Jeho dokumentácia uvádza jednoduchý príklad. Podľa skúmaného tvrdenia sa dve polia rovnakej dĺžky rovnajú. Plausible vráti dve polia s jedným prvkom. V jednom je nula, v druhom jednotka. Dĺžky sa zhodujú, obsah sa líši a chybu možno skontrolovať bez znalosti toho, ako príklady vznikli. Ak sa taká dvojica pri hľadaní nenájde, všeobecné tvrdenie ešte treba dokázať.

Keď agent dodá úspešný dôkaz, formal predloží človeku na kontrolu iný druh podkladu. Lean skontroluje dôkaz. Druhý proces jazyka Lean samostatne načíta špecifikáciu a overí deklarácie bez spustenia kódu od autora dôkazu. Formal potom pošle exportovaný výsledok do con-ron, nezávisle napísaného overovacieho jadra v Ruste. Samotné zopakovanie kontroly v ďalšom procese jazyka Lean by ponechalo obe kontroly závislé od tej istej implementácie jadra.

## Čo ešte musí posúdiť človek

Overovací nástroj môže všetky kroky vykonať správne, aj keď v špecifikácii niečo dôležité chýba. V príklade s kruhovou štruktúrou je podmienkou kladná veľkosť. Vďaka nej sa dajú použiť oba knižničné výsledky. Tvrdenie však zároveň vylučuje prázdnu štruktúru. Ak volajúci môže zadať nulovú veľkosť, človek pri kontrole ešte potrebuje vedieť, čo vtedy urobí skutočný program.

Prepis do matematiky môže zmeniť hraničný prípad. Lean priraďuje hodnoty aj deleniu nulou a zvyšku po delení nulou. Odčítanie prirodzených čísel sa zastaví na nule. Zdrojový jazyk môže na tom istom mieste vyvolať výnimku alebo vrátiť záporný výsledok. Formal upozorňuje na niektoré takéto rozdiely vrátane deliteľa bez kontroly na nulu. Vie tiež zámerne pozmeniť matematickú funkciu a znova hľadať vstup, pri ktorom tvrdenie zlyhá. Ak vlastnosť platí aj pre verziu s iným správaním, autor možno zadal príliš málo podmienok.

Na obrazovke zostáva po každom z pôvodných príkladov iný podklad. Pri kruhovej štruktúre si človek môže prečítať predpoklad o kladnej veľkosti aj dva výsledky, ktoré určujú hranice. Pri zdvojnásobovaní môže ukázať prstom na jedinú hodnotu, ktorá rozhoduje o celom tvrdení. Ani ďalšia práca na novom dôkaze neurobí z dvojnásobku nuly nepárne číslo.

## Zdroje

- Lean community. *Plausible: a property testing framework for Lean 4*. https://github.com/leanprover-community/plausible
- Lean Language Reference. *Elaboration and Compilation*. https://lean-lang.org/doc/reference/latest/Elaboration-and-Compilation/
- Yamafaktory. *formal: Lean 4 specs for any code*. https://github.com/yamafaktory/formal
