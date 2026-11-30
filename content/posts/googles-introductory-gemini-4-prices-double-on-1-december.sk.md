+++
title = "Úvodné ceny Gemini 4 od Googlu sa 1. decembra zdvojnásobia"
slug = "uvodne-ceny-gemini-4-od-googlu-sa-1-decembra-zdvojnasobia"
description = "Cenníkové ceny modelov Gemini 4 Carbon a Argon od Googlu stúpnu 1. decembra z 2 a 10 dolárov na 4 a 20 dolárov za milión tokenov, čím sa skončí trojtýždňová úvodná sadzba. V tom istom týždni používatelia kódovacieho agenta Antigravity od Googlu namerali štvornásobný odpočet kvóty, ktorý nikto neohlásil. Obe zmeny dopadajú na vývojárov, ktorí rozpočet plánujú v tokenoch."
tags = ["business", "tools"]
date = 2026-11-30T03:12:00+01:00
draft = false
+++

Vývojár, ktorý píše pod menom mascarenhas, 26. novembra dvakrát spustil rovnakú úlohu na stroji s Fedorou 45, raz vo verzii 1.5.16 príkazového agenta Antigravity od Googlu a raz vo verzii 1.5.17. Použil vlastného agenta na modeli Gemini 4 Neon a zapísal si, koľko z týždennej kvóty každý beh stál. Vo verzii 1.5.16 jeden percentuálny bod týždenného limitu pokryl využitie za približne 6,00 dolára v prepočte na ceny API. Vo verzii 1.5.17 pokryl 1,50 dolára. Pomer vyšiel 4,001. Počty tokenov boli takmer rovnaké, 740 vstupných a 2 441 výstupných tokenov v starej verzii oproti 737 a 3 066 v novej, takže spotreba nevzrástla. Vzrástla cena za token.

Podal to ako regresiu. Nasledujúci deň správca issue uzavrel s vetou „Je to úmyselné, nie je to regresia“ a vysvetlil, že konverzácie vlastných agentov „sa účtujú ako požiadavky vlastného agenta, ktoré čerpajú kvótu vyššou sadzbou než predvolený agent“. Odpoveď získala približne 520 reakcií s palcom nadol.

## Sadzba, ktorá sa končí 30. novembra

Zmena v Antigravity bola tichá. Tá na cenníku Gemini API od Googlu je napísaná na očiach. Gemini 4 Carbon, najschopnejší uvažovací model spoločnosti, sa 10. novembra stal všeobecne dostupným pre platiacich vývojárov. Záznam v changelogu z toho dňa označil cenu za „úvodnú“: 2 doláre za milión vstupných tokenov a 10 dolárov za milión výstupných tokenov „do 30. novembra 2026“. Cenník teraz uvádza ďalší krok pre Carbon aj Gemini 4 Argon. Od 1. decembra bude vstup stáť 4 doláre a výstup 20 dolárov a zvýhodnená sadzba za vstup z cache sa zmení z 0,10 dolára na 0,20 dolára. Dávkové a flex úrovne sa presunú z 1 a 5 dolárov na 2 a 10 dolárov a prioritná úroveň z 3,60 a 18 dolárov na 7,20 a 36 dolárov. Zdvojnásobí sa každý riadok.

Dva ďalšie modely z rodiny sa tento harmonogram netýka. Gemini 4 Neon je uvedený za 3 a 15 dolárov a Gemini 4 Hydrogen za 1,50 a 7,50 dolára, bez dátumu skončenia pri jednom ani druhom. Od 1. decembra teda Carbon a Argon stoja za token viac ako Neon, čo je opačné poradie než dovtedy.

## Čo za token dostanete

Cena za token o účte veľa nehovorí a Googlova vlastná dokumentácia to hovorí otvorene. Carbon podľa nej „míňa pri zložitých úlohách na jedno kolo viac tokenov uvažovania než Argon“ a tokeny uvažovania sa účtujú ako výstup. Príručka k migrácii radí vývojárom, ktorí prechádzajú z Argonu, ponechať úroveň uvažovania na predvolenej hodnote medium, pokiaľ si úloha nevyžaduje viac. Keď Google oznámil všeobecnú dostupnosť Carbonu, opísal Argon ako „ideálnu voľbu pre väčšinu softvérového inžinierstva a práce so znalosťami“ a Carbon ako model určený na úlohy, ktoré „preveria hranice inteligencie modelu“. Google tiež tvrdí, že na benchmarkoch, ktoré uviedol, vychádza Carbon lacnejšie na úlohu ako najlepší externý model. Tieto čísla sú vlastné údaje spoločnosti a na stránke nie je napísané, či predpokladajú úvodnú cenu.

Pre výpočet to znamená veľa. Tím, ktorý v novembri presunul záťaž z Argonu na Carbon, platil rovnakú sadzbu za token a viac tokenov na jedno kolo. Od decembra platí dvojnásobnú sadzbu navyše. Ani cenník, ani dokumentácia neuvádzajú, aký je súhrnný účinok pre danú záťaž, a práve toto číslo potrebuje rozpočet. Jediný spôsob, ako ho zistiť, je spustiť záťaž na oboch modeloch a prečítať merač.

## Merač vo vnútri produktu

Vlákno k Antigravity ukazuje druhú polovicu problému. Mnohí vývojári za tokeny neplatia vôbec. Platia predplatné, ktoré im dáva týždenný a päťhodinový limit, a počet tokenov za jeden percentuálny bod sa nezverejňuje. Zmena tohto výmenného kurzu nie je vidieť na cenníku. Prejaví sa ako ukazovateľ, ktorý sa pohybuje rýchlejšie.

Presne to opisujú neskoršie príspevky vo vlákne. Jeden používateľ napísal, že päťhodinový limit sa vyčerpal za 45 minút namiesto obvyklých štyroch až piatich hodín. Iný uviedol desať minút. Viacerí napísali, že zmena sa neobjavila v žiadnych poznámkach k vydaniu, a jeden odkázal na otvorený list, v ktorom žiadajú Google, aby zmeny kvót oznamoval skôr, než nadobudnú účinnosť. Používateľ na Windowse videl spotrebu približne 1,05-krát vyššiu než zvyčajne, nie štvornásobnú, a tester s projektom Enterprise Plus zistil, že vlastní aj predvolení agenti čerpajú vo verzii 1.5.20 rovnakú kvótu na token. Vzorky sú malé a účinok môže závisieť od plánu, platformy a verzie. Vyjadrenie správcu potvrdzuje, že vlastní agenti čerpajú kvótu vyššou sadzbou. Sadzbu neuvádza a mascarenhasových 4,00 je meranie jednej osoby na spotrebiteľskom pláne.

Správca poradil spúšťať bez prepínača `--agent` a inštrukcie dať namiesto toho do súborov AGENTS.md, GEMINI.md alebo do skills. Takéto riešenie je možné len preto, že sadzba predvoleného agenta zostala rovnaká. Cena funkcie sa zmenila, hoci funkcia ostala rovnaká.

## Dva spôsoby, ako sa cena mení

Obe udalosti spolu ukazujú, ako sa na tomto trhu menia náklady vývojárov. Jedna zmena sa oznámi týždne vopred na cenníku, s dátumom, a týka sa pomenovaného produktu. Je čestnejšia z oboch a stále dopadne na tím, ktorý si zostavil pracovný postup, kým bola sadzba nízka. Druhou je násobiteľ vo vnútri klientskeho nástroja, ktorý objaví niekto s tabuľkou, správca ho dodatočne potvrdí a podľa vlákna chýba v poznámkach k vydaniu.

Ani jedno nie je nezvyčajné. Úvodné ceny existujú preto, aby prilákali využitie, a dodávateľ ich môže ukončiť v deň, ktorý uviedol. Účet, ktorý rastie, lebo vzrástlo využitie, je niečo iné ako účet, ktorý rastie, lebo dodávateľ zmenil sadzbu, a predplatiteľ nemá nástroj, ktorým by ich rozlíšil. Jeden používateľ vo vlákne sa spýtal, ako sa má niekto rozpočtovať, ak sa ceny tokenov môžu zmeniť bez upozornenia. Prvá z týchto cien sa 1. decembra zdvojnásobí v deň, ktorý Google dopredu zapísal. Druhá sa môže zmeniť znova, bez akéhokoľvek dátumu.

## Použité zdroje

- Google. (2026). *Gemini Developer API pricing*. https://ai.google.dev/gemini-api/docs/pricing
- Google. (2026). *Gemini API changelog*. https://ai.google.dev/gemini-api/docs/changelog
- Google. (2026). *What's new in Gemini 4 Carbon*. https://ai.google.dev/gemini-api/docs/whats-new-gemini-4-carbon
- Google. (2026). *Gemini 4 Carbon is now available*. https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/
- mascarenhas et al. (2026). *agy acp --agent custom-agent consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16*, issue 1890, google-antigravity/antigravity-cli. https://github.com/google-antigravity/antigravity-cli/issues/1890
