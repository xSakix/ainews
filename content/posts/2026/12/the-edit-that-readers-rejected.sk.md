+++
title = "Úprava, ktorú čitatelia odmietli"
description = "Osem hodnotiacich modelov uprednostnilo eseje prepísané šestnásťkrát. Zaslepené porovnanie s čitateľmi ukázalo, že záležalo na tom, akým spôsobom smel model text upraviť."
tags = ["research", "tools"]
date = 2026-12-25T04:14:00+01:00
draft = false
slug = "uprava-ktoru-citatelia-odmietli"
+++

Čitateľ dostáva dve odpovede na tú istú otázku. Obe napísal Claude. Nikto čitateľovi nepovie, ktorá vznikla skôr. Jedna odpoveď už mala šestnásť príležitostí na zlepšenie. Model si prečítal celú esej, skritizoval ju a prepísal. Druhá je prvou verziou. Keby si vyberal model Claude, o výsledku by bolo takmer rozhodnuté vopred. Ľudia zapojení do experimentu takmer nikdy nevybrali odpoveď, ktorej dal prednosť Claude.

Su Hyeong Lee, Jordan Fisher a Ben Levinstein postavili porovnanie na známom redakčnom rozhodnutí. Autor môže na vysvetlení pracovať takmer donekonečna. V istom bode musí niekto rozhodnúť, či je nová verzia dosť dobrá na to, aby nahradila starú. Program, ktorý spúšťa súbor testov, má nezávislý dôkaz. Test, ktorý včera zlyhal, dnes môže prejsť. Esej o otvorenej koncepčnej otázke nemá podobný kľúč správnych odpovedí. Druhý jazykový model dokáže rýchlo vyniesť verdikt a jeho hodnotenie môže znieť presvedčivo redaktorsky.

## Dva spôsoby úpravy textu

Výskumníci začali s päťdesiatimi odpoveďami od Opus 4.8. Pri každej odložili originál a pokračovali dvoma postupmi. Pri prvom mohol model prehodnotiť všetko. Každá kritika poskytla dôvod meniť esej, v ktorej sa dala nahradiť argumentácia, štruktúra aj formulácie. Hodnotiaci model mal na konci pred sebou nahromadené dôsledky šestnástich rozhodnutí o celom dokumente.

Pri miestnej úprave čakala model úplne iná práca. Každé kolo začínalo novou konverzáciou so zadaním, pravidlami a krátkym záznamom skorších úkonov. Samotná esej ostala bokom. Pred zmenou pasáže si ju model najprv musel vyžiadať. Jedna náhrada mohla pokryť najviac tri po sebe idúce odseky. Model mohol ponechať text aj bez zmeny. Šestnásť kôl mu dalo šestnásť príležitostí nájsť chybu bez povinnosti nájsť šestnásť chýb.

Zachovanie oboch postupov bolo dôležité. Keby štúdia porovnávala iba prvú verziu a šestnásty prepis, veľkú časť výsledku by mohlo vysvetliť uprednostňovanie kratších či menej upravených textov. Aj verzia s miestnymi zásahmi prešla šestnástimi kolami. Čitatelia si tak mohli vyberať medzi dvoma dokumentmi, ktorým sa model opakovane venoval a ktoré mali rovnakú tému aj východiskový text.

Otázky pre hodnotiteľov tiež rozlišovali rozhodnutia, ktoré celkové skóre môže zakryť. Odpoveď môže obsahovať správnu úvahu a predsa v polovici stratiť čitateľovu pozornosť. Dve verzie môže čitateľ považovať za rovnako užitočné, aj keď štýl jednej sa mu páči viac. Dotazník to umožnil vyjadriť. Tento rozdiel je dôležitý pri čítaní hlavného výsledku. Ak osem percent vyberie verziu podľa kvality, zo zvyšných deväťdesiatich dvoch percent nemožno vyvodiť jediný spoločný dôvod odmietnutia.

## Na čom sa hodnotitelia zhodli

Päť hodnotiacich modelov Claude uprednostnilo dôkladne prepísanú esej pred prvou verziou v 98 až 100 % porovnaní. Tri modely GPT ju vybrali v 69 až 86 %. Zmena rodiny modelov preferenciu zmiernila, jej smer však zachovala. Tím hľadajúci druhý názor by mohol tú istú prácu poslať inému dodávateľovi a dostať zdanlivo nezávislé potvrdenie. Pri zaslepenom ľudskom hodnotení bol zodpovedajúci podiel 8 %.

Miestne zásahy priniesli menej výrazný výsledok. V porovnaní s pôvodnou verziou ľudia v 46 % hodnotení kvality uprednostnili miestne upravenú verziu a v 38 % ich považovali za rovnocenné. Pri otázke na užitočnosť označili obe za rovnako užitočné v 70 % prípadov. Keď však vedľa seba videli dôkladný prepis a miestne upravenú esej, prepis vybrali len v 8 % hodnotení kvality. Čitateľ, ktorý víta opravu odseku, môže mať výhrady k opakovanému prepracovaniu celej argumentácie.

Náznak tohto rozporu sa objavil aj v hodnoteniach GPT. Pri porovnaní oboch postupov tieto modely často označili dôkladne prepísaný dokument za ten, ktorý potrebuje ďalšie úpravy. Keď však mali vybrať celkovo lepšiu esej, často zvolili práve jeho. Systém, ktorý uchová iba víťazný dokument a jeho celkovú známku, by zahodil práve tú časť hodnotenia, ktorá sa najviac priblížila reakcii ľudí.

Experiment neurčuje všeobecne najlepší počet úprav. Sleduje modelom napísané odpovede na otvorené koncepčné otázky pri konkrétnych pokynoch na prepracovanie. Človek opravujúci chybný dátum má o zmene dôkaz, aký hodnotitelia esejí pri celkovej kvalite nemali. Človek prepisujúci odsek pre konkrétne publikum pozná aj okolnosť, ktorá vo všeobecnej otázke na lepší text chýba. Vie, kto má odseku rozumieť a na čo ho potrebuje.

Vráťme sa k dvojici esejí pred čitateľom. Mohli by sme mu povedať, že prácu preskúmalo osem strojových hodnotiteľov, že dve rodiny modelov sa zhodli na víťazovi a že autor venoval šestnásť kôl pripomienkam. Každý z týchto detailov by mohol vzbudiť dôveru v redakčný postup. Najlepší dôkaz o tom, ktorú odpoveď by si človek skutočne vybral, však v tomto experimente poskytlo to, že výskumníci prvú verziu odložili a mohli ju čitateľom ukázať.

## Použité zdroje

- Lee, S. H., Fisher, J., & Levinstein, B. (2026). *When Models Prefer What Humans Strongly Reject: Revision in Open-Ended Domains*. https://arxiv.org/abs/2612.40127
