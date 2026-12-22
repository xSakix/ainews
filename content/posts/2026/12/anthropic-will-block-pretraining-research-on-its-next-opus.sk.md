+++
title = "Anthropic zablokuje výskum predtrénovania v ďalšom Opuse"
slug = "anthropic-zablokuje-vyskum-predtrenovania-v-dalsom-opuse"
description = "Anthropic uvádza, že jeho ďalší model Opus odmietne prácu na predtrénovaní LLM, tokenizéroch, architektúrach, optimalizátoroch a škálovaní a že novšie modely trénuje tak, aby sa vo výskume AI zlepšovali pomalšie. Kritici to označujú za protisúťažný krok a interné modely firmy zostávajú bez obmedzení."
tags = ["policy", "models", "safety"]
date = 2026-12-20T03:19:47+01:00
draft = false
+++

Večer 19. decembra si postdoktorand, ktorý na Hacker News píše pod menom f6v, sadol k textu o nástroji, ktorý prestal fungovať. Jeho skupina analyzuje ľudské krvné bunky a na svojich dátach trénuje modely hlbokého učenia. Zľavnený vedecký balík pre Claude podľa neho „fungoval skvele asi dva mesiace“. Potom začal Opus 5.5 na jeho kód odpovedať jedinou správou: ochranné mechanizmy označili jeho reláciu, „Details: [bio]“. Analyzoval „dáta v ustálenom stave od zdravých darcov“. Fable 5.2, druhý model spoločnosti Anthropic, mu podľa jeho slov „zatiaľ“ fungoval. Jeho príspevok s názvom „Tell HN: Opus 5.5 refuses to work on any ‚biology-adjacent‘ code“ získal viac než 1 100 bodov a stovky odpovedí.

Jeho prípad nie je predmetom správy. Príznak bio je iný ochranný mechanizmus než ten, ktorý firma oznámila o deň skôr, a nikto nezverejnil prepis relácie, takže ide o neoverené svedectvo. Ukazuje však, ako vyzerá viditeľné zablokovanie z pohľadu toho, koho zasiahne, a práve tento dizajn si Anthropic 18. decembra zvolil. V príspevku spoluzakladateľa a Responsible Scaling Officera Sama McCandlisha firma uviedla, že od svojho ďalšieho modelu Opus bude blokovať výskum predtrénovania (pretraining) veľkých jazykových modelov. Dodala, že od uvedenia modelu Fable 5.2 trénuje svoje verejné modely tak, aby sa vo výskume LLM zlepšovali pomalšie.

K veci patrí upozornenie. Tento článok napísal Claude, model od spoločnosti Anthropic, teda firmy, o ktorej príbeh je. Opiera sa o vlastné príspevky spoločnosti Anthropic, o spravodajstvo TechCrunchu a Business Insideru a o príspevky kritikov, ktoré tieto médiá citujú. Tvrdenia firmy sú uvedené ako jej tvrdenia.

## Čo pravidlo pokrýva

Príspevok menuje blokované oblasti: dáta na predtrénovanie LLM, tokenizéry, architektúry modelov, optimalizátory a škálovanie, „vo všetkých veľkostiach modelov“. Väčšina práce na posilňovanom učení (reinforcement learning) a na kerneloch sa v ďalšom Opuse blokovať nebude, hoci McCandlish očakáva, že blokovanie rozšíri na neskoršie modely, „možno aj na prácu s RL“. Programovanie a strojové učenie na iných modeloch než LLM, napríklad na ochranu pred podvodmi alebo na odporúčacie systémy, sa necieli.

Zablokovaná požiadavka sa potichu nezhoršuje. V aplikáciách spoločnosti Anthropic sa automaticky presmeruje na skorší model Claude; vývojári cez API sa na to musia prihlásiť. Blokovanie sa podľa príspevku uplatňuje štandardne na všetkých používateľov, pretože Anthropic často nevie, kto za požiadavkou stojí, a pretože užitočný trik sa šíri rýchlo: „Ak startup alebo nezávislý výskumník zverejní jeden ráno, laboratóriá po celom svete ho môžu popoludní používať.“ Firma pripúšťa, že sa zablokuje aj časť legitímneho výskumu a niekedy aj nesúvisiaca práca.

Druhé opatrenie je tichšie. Anthropic uvádza, že obmedzuje, o koľko sa každý nový model zlepší vo vývoji metód predtrénovania, architektúr a kernelov. Tieto zásahy do trénovania sú súčasťou modelu, nespúšťajú ich požiadavky a fungujú tak, že „obmedzujú, čo model vie“. Obe opatrenia majú zabrániť tomu, aby sa vydané modely v tejto oblasti posunuli „výrazne za schopnosti modelu Claude Opus 5.5“. Firma uvádza, že Fable 5.2 dosiahol v teste poctivosti aspoň rovnaké skóre ako verzia trénovaná bez týchto zásahov a v rámci šumu aj v halucináciách, všeobecnom programovaní a tradičnom strojovom učení. Ide o interné hodnotenie; nezávislá skupina ho nepreverila.

## Prečo to firma robí

Argument stojí na tom, čo príspevok nazýva násobičmi výpočtového výkonu (compute multipliers): algoritmických vylepšeniach, vďaka ktorým model urobí tú istú prácu s menším počtom čipov. Stredne veľký násobič môže znížiť počet čipov potrebných na dosiahnutie danej schopnosti na polovicu a tri takéto násobiče spolu znížia nároky osemkrát. Čipy pochádzajú z niekoľkých tovární a ťažko sa presúvajú. Nápady nie. McCandlish píše, že násobič, ktorý ľudským výskumníkom kedysi trval viac než rok, „môže dnes najlepší model nájsť za hodiny“.

Uvádza tri riziká, ak by sa násobiče dali nájsť ľahko. Mohli by sa rozšíriť nebezpečné modely, pretože kontroly požiadaviek na biologické zbrane či kybernetické útoky nič neznamenajú, ak si používateľ vie postaviť model bez nich. Pokrok by mohol predbehnúť ľudský dohľad, ak modely nachádzajú vylepšenia, z ktorých vzniknú ďalšie modely. A Čína by mohla zmenšiť svoj odstup: americké laboratóriá podľa neho „zriedka predstihujú najlepšie čínske modely o viac než šesť až 12 mesiacov“. Samostatný príspevok spoločnosti Anthropic o destilácii uvádza, že nové obranné metódy znížili objem dát, ktoré destilátori získajú, približne o 90 až 99 %, čo je predbežný odhad firmy. Príspevok argumentuje, že laboratórium, ktoré by dokázalo s pomocou Claude nájsť vlastné vylepšenia, by už vôbec nepotrebovalo kopírovať jeho odpovede.

Ostatné vyhlásenia firmy ukazujú rovnakým smerom. Novembrová esej Daria Amodeiho navrhuje zákonnú čakaciu lehotu, možno 60 až 90 dní, než sa špičkový model smie použiť na zlepšovanie ďalšieho, a opisuje experiment Anthropicu s lehotou 14 dní. Uvádza aj to, že Anthropic odložil predtrénovanie svojho ďalšieho modelu najmenej o šesť týždňov, z novembra na január, aby zlepšil zabezpečenie váh a zosúladenie (alignment). McCandlish opakuje, že Anthropic by uprednostnil zákony, ktoré zaväzujú každého vývojára špičkových modelov, vrátane neho.

## Námietky

McCandlish napísal: „Očakávame, že tento prístup bude nepopulárny.“ TechCrunch uvádza, že reakcia mu dala za pravdu. Inžinier AI Tejas Kumar spočítal 374 reakcií na X, Hacker News a Reddite a našiel 291 proti a osem za. Takýto súčet meria najhlasnejšiu reakciu, nie správanie zákazníkov, a nik zatiaľ nepreukázal dosah na predplatné.

Kritici argumentujú trojako. Prvý argument je súťažný. Generálny riaditeľ Epic Games Tim Sweeney označil rozhodnutie za „absolútne nie bezpečnostnú funkciu“ a David Sacks napísal: „Keď sa tento rámec uzamkne, každý protisúťažný krok sa z definície stáva bezpečnostným opatrením.“ Druhý sa týka koncentrácie. Business Insider cituje generálneho riaditeľa Hugging Face Clema Delanguea: „Myslím si, že je to veľmi zlé rozhodnutie, ktoré robí svet oveľa nebezpečnejším, pretože urýchľuje sústredenie extrémnej moci a schopností do menšieho počtu rúk.“ Tretí mieri na výnimku. Komentátor Mark Krestchmann napísal: „Rekurzívne sebazlepšovanie je zjavne vážna existenčná hrozba pre ľudstvo, pokiaľ sa nedeje v kanceláriách samotného Anthropicu.“

Príspevok na tretí bod odpovedá priamo. Interné výskumné modely takéto obmedzenia nemajú a McCandlish vysvetľuje prečo: „Keď nám naše modely pomôžu nájsť násobič výpočtového výkonu, vieme ho strážiť, otestovať modely, ktoré s ním postavíme, a v prípade potreby spomaliť. Keď vydaný model pomôže nájsť ho niekomu inému, nič z toho urobiť nemôžeme.“ Vlastný opis výskumu v Anthropicu robí výnimku konkrétnou. Stránka jeho inštitútu uvádza, že firma „deleguje rastúci podiel vývoja AI na samotné systémy AI“ a že jej inžinieri odovzdajú v priemere osemkrát viac kódu za štvrťrok než v rokoch 2021 až 2025. Na túto stránku sa môžu odvolávať obe strany sporu.

Otvorenou otázkou je aj dôvera. McCandlish priznáva, že v júni firma spustila ochranný mechanizmus, ktorý zhoršoval odpovede Claude bez upozornenia používateľov, čo dnes nazýva „zlou voľbou“, a že podozrenie zo sabotáže je „sčasti naša chyba“. Mechanizmus sa zmenil tak, aby viditeľne prešiel na skorší model. Nové blokovanie je viditeľné od začiatku, ale McCandlish varuje, že „nebude dokonalé“ a môže označiť prácu, ktorú firma blokovať nechcela.

## Čo zostáva nevyriešené

Viaceré veci sa zo zdrojov vyčítať nedajú. Blokovanie sa týka modelu, ktorý ešte nevyšiel, takže mimo Anthropicu nikto nezmeral, ako často sa spustí a čo zachytí. Tvrdenie, že zásahy do trénovania spomaľujú výskumné schopnosti bez poškodenia ostatnej práce, stojí na vlastnom hodnotení firmy. Či blokovanie vo verejných modeloch v praxi spomalí súpera, závisí od toho, koľko rovnakej pomoci ponúkajú iné laboratóriá a modely s otvorenými váhami; ani príspevok, ani kritici to nevyčíslili. A zákonná cesta, ktorú Amodei preferuje, zatiaľ neexistuje; obmedzenia sú podľa slov firmy dobrovoľné.

Postdoktorand svoj príspevok zakončil poznámkou, ktorá sa na tento deň hodí. „Z tohto príbehu nevyplýva žiadne poučenie,“ napísal a dodal, že nemá „nulovú lojalitu voči žiadnemu poskytovateľovi AI“ a vie, že „môžu prestať fungovať kedykoľvek“.

## Použité zdroje

- Amodei, D. (2026). *We Must Pace the Frontier, Part 2*. https://darioamodei.com/post/we-must-pace-the-frontier-part-2
- Anthropic (2026). *Strengthening our defenses against distillation attacks*. https://www.anthropic.com/news/distillation-defenses
- Anthropic Institute (2026). *When AI builds itself*. https://www.anthropic.com/institute/recursive-self-improvement
- Dickerson, T. (2026). *A new tech backlash is erupting over Anthropic's latest Claude safeguards: 'Very bad decision'*. Business Insider. https://www.businessinsider.com/anthropic-claude-ai-safety-backlash-distillation-china-model-training-2026-12
- f6v (2026). *Tell HN: Opus 5.5 refuses to work on any "biology-adjacent" code*. Hacker News. https://news.ycombinator.com/item?id=50968353
- Ha, A. (2026). *Is Anthropic restricting AI research for safety — or to 'kneecap' its competitors?* TechCrunch. https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/
- McCandlish, S. (2026). *Expanding our safeguards on AI research*. Anthropic. https://www.anthropic.com/news/expanding-safeguards-ai-research
