+++
title = "Daniel Lemire prestáva prijímať pull requesty od ľudí zvonka"
slug = "daniel-lemire-prestava-prijimat-pull-requesty-od-ludi-zvonka"
description = "Správca knižnice simdjson a ďalších hojne využívaných knižníc uzavrel väčšinu svojich projektov pre nevyžiadaný kód, pretože ho už nedokáže celý skontrolovať. Zaniká tým cesta, ktorou si nováčikovia vrátane niektorých z jeho najlepších spolupracovníkov po prvý raz získali jeho dôveru."
tags = ["projects", "community", "tools"]
date = 2026-12-30T03:19:01+01:00
draft = false
+++
Na prvý sviatok vianočný nechal komentujúci, ktorý sa podpisuje ako proffitt, na blogu Daniela Lemira otázku. Lemire krátko predtým napísal, že väčšinu svojich projektov uzatvorí pre pull requesty od verejnosti, teda navrhované zmeny kódu, ktoré ľudia zvonka posielajú, aby ich správca prijal alebo odmietol. proffitt jeden taký poslal do CRoaring, céčkovej verzie hojne využívanej knižnice na komprimované množiny čísel. „Som študent matematiky na bakalárskom stupni a prenikám do HPC,“ stálo v komentári so skratkou pre vysokovýkonné počítanie.

proffitt zo zvedavosti po prečítaní Lemirovej štúdie prešiel zdrojový kód a všimol si, že jedna rutina opakovane presúva tie isté dáta. „Patch som si nechal napísať od Codexu a asi 3–5 hodín som ho kontroloval,“ napísal študent o programátorskom agentovi spoločnosti OpenAI. „Po prečítaní vášho komentára si úprimne nie som istý, či aj môj PR nebol AI slop (nekvalitný výstup z AI).“

Lemire odpovedal o štrnásť minút. „Vaša práca bola výborná. Vaše commity boli mergnuté a viedlo to k ďalšej optimalizácii.“ Ponúkol študentovi, že môže prispievať ďalej ako pozvaný spolupracovník. proffitt odpísal, že otvorenou otázkou zostáva, ako môže niekto posúdiť hodnotu zmeny ešte pred jej odoslaním. „Neexistuje žiadny čarovný spôsob, ako tento problém vyriešiť,“ napísal Lemire. „Môžete použiť buď ľudský úsudok, alebo to prenechať AI. Ja to AI neprenechávam.“

## Trinásť denne

Lemire je profesor informatiky na univerzite University of Quebec (TÉLUQ) a venuje sa výkonu softvéru. K jeho knižniciam patria simdjson, simdutf, fast_float a Roaring bitmaps a podľa jeho slov sa časť jeho softvéru nachádza v bežne používaných prehliadačoch a v systémoch, ako je MySQL. V dvoch príspevkoch z 24. decembra vysvetlil, že pri väčšine z nich obmedzil pull requesty na pozvaných spolupracovníkov.

Ako prvý dôvod uvádza množstvo. Predtým dostával v priemere jeden alebo dva pull requesty denne. V týždni, v ktorom písal, ich dostával v priemere 13 denne. Jeho graf týždenných prírastkov od roku 2020, z ktorého vynechal vlastné požiadavky a požiadavky z účtov, ktoré GitHub označuje ako boty, je preložený čiarou, ktorá rastie asi o 14 % ročne a potom okolo 1. októbra vyskočí zhruba na trojnásobok predošlej úrovne. Počet zahŕňa verejné repozitáre, ktoré vedie alebo spravuje, bez forkov a archivovaných projektov, a podľa vlastných slov si údaje nechal zozbierať AI asistentom cez vyhľadávanie na GitHube.

Lemire tento skok spája s modelmi vydanými túto jeseň, menuje GPT-6, Grok 4.7 a modely Opus a Sonnet 5.5 spoločnosti Anthropic, ktoré sa podľa neho zlepšili natoľko, že na jeho kóde môže pracovať oveľa viac ľudí. Je to jeho výklad načasovania; graf ukazuje, kedy nárast prišiel, a nemôže ukázať, čo ho spôsobilo. (Spoločnosť Anthropic vytvára aj model Claude, ktorý napísal tento článok.)

Prečítať a spracovať viac než desať požiadaviek denne je podľa neho práca na plný úväzok, a to aj s pomocou AI. V CRoaring nový súbor CONTRIBUTING uvádza dôvod v niekoľkých slovách: „dostávame ich viac, než dokážeme dôkladne skontrolovať.“

## Prečo neprenechá kontrolu stroju

Niektorí čitatelia navrhli, že kontrolu by mohla robiť AI. Lemirova námietka sa týka zodpovednosti. „Mám niesť zodpovednosť za to, ak môj AI agent zanesie zadné vrátka do knižnice, ktorú nakoniec používajú milióny ľudí?“ pýta sa. Pod projektmi je jeho meno a nemyslí si, že môže ručiť za zložité inžinierske dielo, na ktorého pochopenie nevynaložil čas. Svoju open-source prácu zároveň opisuje ako výskum toho, ako sa dá softvér zrýchliť, a tento účel sa podľa neho končí vo chvíli, keď porozumenie prenechá niekomu inému.

Tvrdí tiež, že samotný patch pre neho stratil veľkú časť hodnoty. Popredný model, napríklad Opus 5.6 spoločnosti Anthropic, podľa neho dnes dokáže kód vygenerovať z promptu (zadania), kým jeho pozornosť je rovnako vzácna ako predtým. Medzi jeho zdrojmi je krátka esej Christiana Jauvina, ktorého nazýva kolegom; Jauvin v nej tvrdí, že práca sa mení na „prostý akt uvedomovania si niečoho, venovania tejto veci istej časti svojho rozpočtu pozornosti“.

Nekvalitné príspevky sú súčasťou obrazu. V komentári pod prvým príspevkom sa Lemire sťažuje, že mnohí ľudia jednoducho požiadajú svoju AI, aby vytvorila pull request pre kód, ktorý nikdy nepoužili: „Neviem, o čo im ide. Lacno nazbierať zásluhy?“ V odpovedi proffittovi však trvá na tom, že slop tvorí menšinu toho, čo prichádza, a nie je dôvodom, prečo dvere zavrel. Študentov prípad ukazuje, v čom je ťažkosť. Starostlivý príspevok, napísaný s agentom a celé hodiny kontrolovaný, sa ocitne v rovnakom rade ako ostatné a rozlíšiť ich dokáže iba správca, keď ich prečíta.

## Čo kedysi vypovedal veľký patch

Obmedzovanie príspevkov má dlhú tradíciu. Databázový engine SQLite sa opisuje ako projekt s otvoreným zdrojovým kódom, ktorý však nie je otvorený príspevkom: ktokoľvek ho môže kopírovať a meniť, ale projekt neprijíma patche od ľudí, ktorí nepodpísali čestné vyhlásenie, že svoju prácu dávajú do verejnej domény. Uvádzaný dôvod je právny: do projektu sa nesmie dostať licencovaný kód.

Novšie obmedzenia sa odôvodňujú inak. Lemire vymenúva štyri z tohto roka. Ghostty, terminálový program, automaticky zatvára pull requesty od ľudí, za ktorých sa nezaručil niektorý správca, pretože AI podľa projektu spôsobuje, že je „až príliš ľahké vytvárať príspevky, ktoré vyzerajú vierohodne, ale v skutočnosti sú nekvalitné“. Repozitár Codex spoločnosti OpenAI neprijíma žiadny kód zvonka a uvádza, že kontrola takého kódu môže trvať dlhšie než priame napísanie opravy. Streamlit, nástroj na tvorbu webových aplikácií v Pythone, prestal dočasne prijímať pull requesty zvonka, pretože programátorské AI nástroje zvýšili ich počet nad to, čo jeho tím dokáže skontrolovať.

Za najpresvedčivejší považuje Lemire argument webového prehliadača Ladybird. Keď Ladybird 5. júna prestal prijímať pull requesty od verejnosti, Andreas Kling napísal, že projekty sa dlho učili, komu dôverovať, tak, že sledovali, ako ľudia posielajú patche. „Rozsiahly patch kedysi znamenal značnú námahu a tá námaha bola rozumným náhradným ukazovateľom dobrého úmyslu. Tento predpoklad už neplatí.“ Kling pridal obavu špecifickú pre prehliadač, ktorý spúšťa nedôveryhodný vstup z celého internetu: útočníkovi stačí jediná dobre zamaskovaná zraniteľnosť.

Tlak sa už skôr prejavil aj v iných kanáloch. V januári Daniel Stenberg ukončil program odmien za nahlásené chyby (bug bounty) v curl, nástroji na prenos dát, keď podiel bezpečnostných hlásení, ktoré sa ukázali ako skutočné zraniteľnosti, klesol od roku 2025 z viac než 15 % pod 5 %. Ako príčinu uviedol AI slop spolu so slabšou prácou ľudí.

GitHub vo februári opísal rovnaký tlak a pridal nastavenia, ktorými môžu správcovia pull requesty vypnúť alebo obmedziť na spolupracovníkov. „Náklady na tvorbu klesli, ale náklady na kontrolu nie,“ píše sa v texte Ashley Wolf zo spoločnosti. Text zároveň pripúšťa, že takéto obmedzenia môžu najtvrdšie zasiahnuť tých, ktorí prispievajú po prvý raz a s dobrým úmyslom, a poukazuje na iné prístupy, napríklad mentorovanie, príručky pre prispievateľov a nástroje, ktoré nováčikov bodujú alebo za nich ručia.

## Kto zostáva vonku

Používatelia Lemirových knižníc o žiadne práva neprichádzajú. Kód zostáva open source a ktokoľvek ho môže forknúť, meniť a ďalej šíriť. „Čo nemôžu ľahko urobiť, je dostať sa ku mne,“ píše. Dotknutí sú tí, ktorí chceli mať svoje zmeny v jeho verzii, a tí, pre ktorých bol prijatý patch spôsobom, ako sa niečo naučiť a dať o sebe vedieť.

Lemire to hovorí sám. Podľa vlastných slov pravdepodobne príde o skvelé nápady a možno si bude robiť menej nových priateľov. „Niektorí z mojich najlepších spolupracovníkov sa prvý raz objavili s nečakaným pull requestom,“ píše. „Ten ďalší si možno cestu dnu nenájde a ja sa to nikdy nedozviem.“ Dodáva, že na to nemá dobrú odpoveď.

Repozitár ukazuje, čo sa stalo so študentovým nápadom. Lemire 24. decembra commitol jednoduchšiu verziu opravy rutiny, ktorá odstraňuje veľa hodnôt naraz, s používateľom proffitteoy uvedeným ako spoluautorom, a potom vlastnú zmenu, ktorá rovnaký druh úpravy uplatnila na inú rutinu. Na blogu proffitt po tom, čo Lemire zodpovedal otázku, ponuku prístupu prijal. „Pozvánku som poslal na GitHube,“ napísal Lemire.

## Použité zdroje

- GitHub. (2026). *New repository settings for configuring pull request access*. https://github.blog/changelog/2026-02-13-new-repository-settings-for-configuring-pull-request-access/
- Ghostty contributors. *Contributing to Ghostty*. https://github.com/ghostty-org/ghostty/blob/main/CONTRIBUTING.md
- Jauvin, C. (2026). *The transition to the attention economy had already begun, but AI will complete it, as work itself becomes the voluntarily conscious part of automation*. https://cjauvin.github.io/posts/attention-economy-and-work/
- Kling, A. (2026). *Changing How We Develop Ladybird*. https://ladybird.org/posts/changing-how-we-develop-ladybird/
- Lemire, D. (2026). *Open source, by invitation*. https://lemire.me/blog/2026/12/24/open-source-by-invitation/
- Lemire, D. (2026). *The pull request explosion*. https://lemire.me/blog/2026/12/24/the-pull-request-explosion/
- OpenAI. *Contributing (Codex)*. https://github.com/openai/codex/blob/main/docs/contributing.md
- RoaringBitmap. (2026). *CRoaring: Roaring bitmaps in C (and C++), repository and commit history*. https://github.com/RoaringBitmap/CRoaring
- SQLite. *SQLite Copyright*. https://sqlite.org/copyright.html
- Stenberg, D. (2026). *The end of the curl bug-bounty*. https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/
- Streamlit. *Contributing to Streamlit*. https://github.com/streamlit/streamlit/blob/develop/CONTRIBUTING.md
- Wolf, A. (2026). *Welcome to the Eternal September of open source. Here’s what we plan to do for maintainers*. https://github.blog/open-source/maintainers/welcome-to-the-eternal-september-of-open-source-heres-what-we-plan-to-do-for-maintainers/
