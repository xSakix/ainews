+++
title = "Ktorý model dostane aj druhý týždeň?"
description = "Jeremy Cai sledoval, ktoré nové modely používal pri programovaní aj po uvedení na trh. Záznamy ukazujú aj to, čo sa stalo s dokončenými zmenami, keď sa objem výstupu AI zdvojnásobil."
tags = ["tools", "models", "essays"]
date = 2026-12-28T04:06:13+01:00
draft = false
slug = "ktory-model-dostane-aj-druhy-tyzden"
+++

Dvanásteho novembra vytvoril jediný model 87 % výstupu AI v záznamoch Jeremyho Caia. O deň neskôr mal podiel 9 %. Opus 5.5 si v ďalších dňoch časť práce získal späť. Najväčší podiel už nikdy nedosiahol. Na týždennom grafe pritom táto výmena vyzerá celkom pozvoľne.

Cai mal dostatok záznamov z nástrojov na programovanie, aby mohol výmenu sledovať deň po dni. Videl, ktorý model vytvoril akú časť zaznamenaného textu. Dokázal tiež zistiť, ktoré zmeny sa dostali do jeho projektov. Oba záznamy rozprávajú odlišný príbeh o vývojárovi, ktorý rád skúša najnovšie vydania.

Začal s 18 významnými modelmi, ktoré vyšli od konca apríla do konca novembra. Takmer každý výrobca mohol počítať s jeho pozornosťou. Sedemnásť z 18 modelov vyskúšal do troch dní. Keď vývojár zverí novinke väčšinu dennej práce, možno našiel lepší nástroj. Možno len trávi deň zisťovaním, čo dokáže. V prvých reláciách sa tieto vysvetlenia ťažko odlišujú aj samotnému vývojárovi.

## Návrat k modelu

Rozdiel sa ukázal v druhom týždni. Štyri modely vtedy vykonávali aspoň polovicu Caiovej práce podľa podielu výstupných tokenov. Všetky štyri si aj vo štvrtom týždni udržali viac než polovicu. Žiadny ďalší model to nedosiahol. Nižší prah skupinu príliš nerozšíril. Vo štvrtom týždni zabezpečovalo aspoň pätinu jeho práce iba päť modelov.

Pre Caia sa obe rozhodnutia líšili v jednoduchej veci. Novinku skúšal takmer automaticky. Vrátiť sa k nej znamenalo znovu jej dať prednosť pred nástrojom, ktorý už fungoval. Pri 18 modeloch dosiahla korelácia podielov v prvom a štvrtom týždni 0,45. Keď použil druhý týždeň, stúpla na 0,90. Na vzťah prišiel až pri skúmaní dát. Malá vzorka od jedného nadšeného používateľa nedáva záruku, že predpovie jeho ďalší výber, nieto ešte rozhodnutie iného vývojára.

Ak sa sleduje poskytovateľ, niektoré prechody úplne zaniknú. Neon zastal v druhom týždni 18 % Caiovej práce a vo štvrtom 42 %. Musel vytlačiť Hydrogen, ktorý vyšiel o šesť dní skôr. Oba pochádzajú od Googlu. Pre vývojára to bola výmena nástrojov. V štatistike zákazníkov podľa firiem sa ten istý človek stále vracal k tej istej spoločnosti.

Oveľa väčšia štúdia ukazuje rozdiel medzi tým, že sa človek k modelu vôbec vráti, a tým, že mu zverí väčšinu práce. Malika Aubakirová s kolegami analyzovala viac než 100 biliónov tokenov použitých cez OpenRouter. Niektoré z prvých skupín používateľov Gemini 2.5 Pro a Claude 4 Sonnet boli mimoriadne stále. Približne štyria z desiatich tieto modely používali aj o päť mesiacov. Do štatistiky udržania používateľov sa mohol dostať aj človek, ktorý sa vrátil raz a takmer všetky úlohy posielal inam. Caiovo meranie by úbytok tejto práce zachytilo.

## Čo sa zmenilo spolu s modelom

V ôsmich z desiatich týždňov, keď sa zmenil Caiov najpoužívanejší model, sa zmenila aj jeho najpoužívanejšia aplikácia na programovanie. Hydrogen a Neon používal takmer výlučne cez Antigravity. Väčšina výstupu z Opus 5.5 pochádzala z Claude Code. Aplikácia určuje, s akými agentmi, predvolenými nastaveniami a limitmi sa vývojár stretne. Zo záznamov vidieť, ktorú kombináciu si vybral. Nedá sa z nich povedať, do akej miery si ju zvolil pre samotný model.

Vývojársky prieskum Stack Overflow z roku 2026 naznačuje, prečo na tomto rozdiele záleží. Najčastejšie uvádzaným využitím AI boli programátorskí asistenti a agenti, pred univerzálnymi chatbotmi. Pre vývojára, ktorý trávi v aplikácii na programovanie celé hodiny, sa pri výmene mení prostredie, v ktorom úlohu zadáva a kontroluje. Cai opisuje náklady ako opätovné učenie sa, kde má model sklon zjednodušiť si prácu a koľko vysvetľovania úloha potrebuje.

Jedno porovnanie mu umožnilo sledovať dôsledky výmeny aj po tom, čo model dopísal text. Spočítal výsledky za päť týždňov pred prechodom na Gemini 4 a za päť týždňov po ňom. Počet výstupných tokenov vzrástol o 102 %. Počet commitov klesol o 12 %. Počet pull requestov, ktoré mergol, stúpol z 567 na 569.

Tieto súčty nepreukazujú, že modely dosiahli rovnakú produktivitu. Dve mergnuté zmeny môžu predstavovať veľmi rozdielne množstvo práce. V jednom týždni Cai mergol 413 pull requestov, v inom dva. Úlohy mohli byť náročnejšie a nástroje môžu počítať tokeny odlišne. Prekvapilo ho, že videl zvýšenú aktivitu, ale nevšimol si, ako málo sa zmenil počet prijatých zmien.

Aj v jeho skorých záznamoch sú medzery. Za máj a jún spolu zaznamenal menej aktivity než počas najrušnejšieho novembrového dňa. Niektoré skoršie relácie v Claude Code aj v cloude chýbajú. Po vyradení GPT-5.5, ktorého podiel preto môže byť nadhodnotený, korelácia trochu klesne. Druhý týždeň stále súvisí so štvrtým oveľa tesnejšie než prvý.

Na konci vyhodnocovania mal Cai v rukách ďalší sľubný model. Opus 5.6 už v prvých piatich dňoch vytvoril 70 % jeho výstupu. O pár týždňov skôr dosiahol DeepSeek V4.1 Flash v prvom týždni 61 %. V treťom ho už nepoužíval. Pri Opuse záznamy ešte nezachytávali tú časť príbehu, v ktorej sa obe skúsenosti dali rozlíšiť.

## Použité zdroje

- Aubakirova, M., Atallah, A., Clark, C., Summerville, J., & Midha, A. (2026). *State of AI: An Empirical 100 Trillion Token Study with OpenRouter*. https://arxiv.org/abs/2601.10088
- Cai, J. (2026). *New Model Decay*. https://jeremycai.com/writing/new-model-decay
- Stack Overflow (2026). *Developer Survey: AI*. https://survey.stackoverflow.co/2026/ai
