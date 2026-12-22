+++
title = "Jeden súhlas sa po páde agenta zmenil na dve platby"
slug = "jeden-suhlas-sa-po-pade-agenta-zmenil-na-dve-platby"
description = "Test pádu ukázal, že šesť frameworkov pre agentov po reštarte zopakovalo schválenú platbu. Výsledok odhaľuje rozdiel medzi ľudským súhlasom a vykonaním práve raz."
tags = ["agents", "tools", "safety"]
date = 2026-12-04T04:24:00+01:00
draft = false
+++

Agent požiadal o platbu desiatich dolárov Alice. Osoba v testovacom scenári ju schválila. Nástroj pridal jeden riadok do lokálneho súboru platieb a testovací proces sa ukončil skôr, než stihol uložiť čokoľvek ďalšie.

Nový proces potom obnovil agenta z posledného checkpointu. Platba sa vykonala znova.

Rovnaký priebeh sa zopakoval vo frameworkoch LangGraph, Pydantic AI, OpenAI Agents SDK, Google ADK, Microsoft Agent Framework a Claude Agent SDK. Vo verejnom teste pádu od vývojára Salaha Eddina Makboula viedlo všetkých 140 behov s pádom k dvom platbám po jedinom schválení. Všetkých 140 kontrolných behov bez pádu vykonalo jednu platbu.

Modely neposlúchli zlý príkaz. Nezlyhala ani obrazovka so schválením. Duplikát vznikol v úzkom intervale medzi externou akciou a trvalým záznamom o tom, že sa už vykonala.

## Checkpoint vznikol až po presune peňazí

Frameworky pre agentov ukladajú dostatok stavu na to, aby sa proces mohol zastaviť, počkať na človeka a neskôr pokračovať. Tento postup umožňuje schvaľovať platby, e-maily, databázové zmeny a ďalšie kroky, ktoré sa nemajú vykonať bez kontroly. Zároveň pomáha procesu prežiť reštart.

Tieto dve vlastnosti sa stretávajú so známym problémom distribuovaných systémov. Externá služba môže prijať požiadavku skôr, než runtime agenta zaznamená jej výsledok. Ak proces v tomto intervale zanikne, checkpoint stále opisuje nedokončenú prácu. Obnovený beh vidí čakajúce volanie nástroja a vykoná ho.

Makboul vytvoril verziu tohto zlyhania pre každý framework. Agent používal zástupný model a falošnú banku, ktorú tvoril obyčajný súbor. Harness sa zastavil pri nástroji `pay`, ktorý vyžadoval schválenie. Po schválení nástroj pridal platbu a tvrdo ukončil proces, takže sa nespustil upratovací kód.

Nový proces pokračoval metódou, ktorú dokumentuje každý framework. LangGraph použil svoj SQLite checkpointer a rovnaký identifikátor vlákna. Pydantic AI obnovil históriu správ a odložené výsledky nástroja. OpenAI Agents SDK načítal serializovaný stav behu. Google ADK obnovil pokračovateľnú aplikáciu a reláciu. Microsoft načítal checkpoint workflowu. Claude Agent SDK obnovil reláciu po tom, čo hook odložil volanie.

Decembrové opakovanie testu použilo najnovšiu verziu každého frameworku dostupnú 30. novembra. LangGraph, Pydantic AI, OpenAI Agents SDK a Claude Agent SDK zopakovali platbu v 30 z 30 behov s pádom. Google ADK a Microsoft Agent Framework ju zopakovali v 10 z 10 behov. Makboul zverejnil 545 súborov s výsledkami behov, skripty aj krátke video testu.

## Schválenie odpovedá na inú otázku

Schválenie od človeka potvrdzuje, že navrhovaná akcia sa môže začať. Nedokazuje, že sa táto akcia ešte nikdy nevykonala.

Dokumentácia LangGraphu výslovne opisuje hranicu opakovania. Keď sa prerušený uzol obnoví, spustí sa znova od začiatku. Vývojárom preto odporúča, aby vedľajšie účinky pred prerušením boli idempotentné. Idempotentná operácia vytvorí rovnaký externý výsledok aj vtedy, keď dostane rovnakú požiadavku viackrát.

Google ADK pri nástrojoch, ktoré možno obnoviť, rovnako dokumentuje vykonanie aspoň raz. Tvorcom odporúča, aby nástroje kontrolovali duplicity a bránili im. Dokumentácia OpenAI pre zapojenie človeka podporuje serializáciu schváleného behu, no analýza Call4Agents upozorňuje, že samotné schválenie nezabezpečí vykonanie práve raz. Trvalé integrácie Pydantic AI používajú denník na prehratie dokončených krokov a zopakovanie operácie, ktorá práve prebiehala.

Pre framework sú to rozumné záruky. Runtime dokáže trvalo uložiť vlastný stav, no nemôže atómovo potvrdiť vzdialený bankový prevod spolu s lokálnym checkpointom, ak sa vzdialená služba nezúčastňuje na rovnakej transakcii. Siete zlyhávajú, odpovede sa strácajú a procesy sa môžu zastaviť až po tom, čo príjemca požiadavku vykonal.

Najbezpečnejším bežným riešením je stabilný idempotency key. Agent priradí zamýšľanej platbe jediný identifikátor a posiela ho pri každom opakovanom pokuse. Poskytovateľ, ktorý si kľúč pamätá, vráti pôvodný výsledok namiesto ďalšieho presunu peňazí. Test takýto kľúč zámerne nepoužil, pretože meral predvolené správanie frameworkov pri obnovení, nie ochranu platobného procesora.

Toto obmedzenie je dôležité. Výsledok nedokazuje, že tieto frameworky nedokážu podporovať platby. Ukazuje, že samotná vrstva ľudského schvaľovania neposkytuje chýbajúcu transakčnú sémantiku.

## Wrapper sa zastavil namiesto toho, aby hádal

Makboul otestoval pri rovnakom nástroji aj vlastnú knižnicu Call4Agents. Pred vyvolaním externej akcie zapíše záznam o zámere a po nej zaznamená výsledok. Proces môže spadnúť aj medzi týmito zápismi, druhý proces však už vidí, že akcia sa začala a jej výsledok sa neuložil.

Vo všetkých 180 behoch s pádom pri verzii 0.7.3 obsahovala falošná banka jednu platbu. Obnovený agent prešiel do stavu `EffectInDoubt` a zastavil sa, aby rozhodol človek. Netvrdil, že pôvodná platba uspela, ani neposlal ďalšiu.

Je to užšia záruka než automatické zotavenie. Beh zostane nedokončený, kým človek neskontroluje poskytovateľa alebo kým sa ho funkcia na zosúladenie nespýta, či sa prvá akcia dokončila. V reálnom systéme potrebuje wrapper spoľahlivé vyhľadanie, idempotency key poskytovateľa alebo operátora, ktorý nejednoznačnosť vyrieši.

Autor knižnice je zároveň autorom testu a experiment propaguje jeho riešenie. Zostava pokrýva jeden nástroj, jeden bod pádu, predvolené nastavenia frameworkov a jeden počítač s Windowsom. Zástupný model odstraňuje rozdiely v správaní modelov, čím sa zlyhanie vykonania ľahšie izoluje, no nič nehovorí o rozhodnutiach živého agenta. Decembrový test napriek tomu zopakoval rovnaký výsledok ako Makboulov test z 19. novembra, hoci frameworky medzitým prešli na novšie verzie.

## Vedľajšie účinky potrebujú vlastný stavový automat

Schvaľovacie systémy často zobrazujú jednoduchú postupnosť: navrhnúť, schváliť, vykonať, pokračovať. Trvalá implementácia potrebuje viac stavov. Akcia môže byť navrhnutá, schválená, začatá, dokončená, zamietnutá, neúspešná alebo ponechaná v neistote. Práve neistý stav nemožno po reštarte odvodiť z vlastného checkpointu.

Toto rozlíšenie neplatí iba pri platbách. Agent môže dvakrát odoslať e-mail, vytvoriť dva cloudové zdroje, znova zverejniť tú istú správu alebo zopakovať databázovú migráciu, hoci prvý pokus v skutočnosti uspel. Nástroj, ktorý po vypršaní času iba zopakuje pokus, mení neznámy výsledok na možný duplikát.

Frameworky poskytujú dostatok kontroly na riešenie problému. Tvorcovia môžu oddeliť externé akcie do malých funkcií nástrojov, priradiť im stabilné identifikátory operácií, uložiť zámer pred vykonaním a po nejednoznačnom zlyhaní zosúladiť stav. Nástroje, ktoré nemožno urobiť idempotentnými, potrebujú výslovný stav zastavenia a postup pre človeka. História konverzácie agenta nie je účtovnou knihou externého sveta.

V Makboulovom testovacom adresári je dôkaz o jeden riadok dlhší, než by mal byť. Schválenie sa objaví raz. Platba dvakrát. Po pridaní wrappera sa súbor vráti k jedinému riadku a reštartovaný agent čaká.

## Použité zdroje

- Anthropic. (2026). *Hooks reference*. https://code.claude.com/docs/en/hooks
- Call4Agents. (2026). *Crash test leaderboard: does one approved payment run twice after a crash?* https://salahmakboul.github.io/call4agents/leaderboard/
- Google. (2026). *Resume Agents — Agent Development Kit*. https://adk.dev/runtime/resume/
- LangChain. (2026). *Interrupts*. https://docs.langchain.com/oss/python/langgraph/interrupts
- Microsoft. (2026). *Agent Framework Workflows — Checkpoints*. https://learn.microsoft.com/en-us/agent-framework/workflows/checkpoints
- OpenAI. (2026). *Human-in-the-loop — OpenAI Agents SDK*. https://openai.github.io/openai-agents-python/human_in_the_loop/
- Pydantic. (2026). *Deferred Tools*. https://pydantic.dev/docs/ai/tools-toolsets/deferred-tools/
