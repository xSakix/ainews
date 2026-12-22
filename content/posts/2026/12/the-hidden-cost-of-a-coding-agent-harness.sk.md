+++
title = "Neviditeľná daň v každom programátorskom agentovi"
description = "Nové benchmarky ukazujú, že rovnaké modely v rôznych programátorských prostrediach často dosahujú zhodnú úspešnosť, no účty za API dokážu zvýšiť až päťnásobne."
tags = ["agents", "research", "tools"]
date = 2026-12-05T03:59:39+01:00
draft = false
slug = "skryte-naklady-programatorskeho-prostredia-ai"
+++

Dva roky sa softvéroví inžinieri sporili, ktorý špičkový jazykový model dokáže napísať najčistejší kód. Napokon však zistili, že o cene práce aj o tom, či jej možno dôverovať, rozhoduje neviditeľná vrstva okolo modelu. Nové empirické benchmarky z decembra 2026 ukazujú, že rovnaké modely spustené v rôznych programátorských prostrediach často dosahujú zhodnú úspešnosť, no účty za API dokážu zvýšiť až päťnásobne.

O šiestej ráno mi na stole chladne káva a v termináli bliká kurzor uprostred ďalšieho refaktoringu. Pred niekoľkými mesiacmi som nasmeroval bežne dostupného programátorského agenta na skromný adresár so skriptami v Pythone a odišiel som si pripraviť raňajky. Keď som sa o dvadsať minút vrátil, oprava bola slušná, testy svietili nazeleno a záznam relácie pripomínal malý pomník plytvania. Skôr než model stihol prečítať jediný riadok môjho kódu, obslužná vrstva okolo neho odoslala desaťtisíce tokenov s nepoužitými definíciami nástrojov, spustila dvoch podagentov len na overenie cesty k súboru a dvanásťkrát za sebou zopakovala ten istý chybový výpis z terminálu. Premýšľal model, no faktúru v tichosti napísala mašinéria okolo neho.

## Architektúra, ktorú nikto nemeral

Odvetvie strávilo úvodný boom generatívnej umelej inteligencie (AI) presvedčením, že veľké jazykové modely (LLM) fungujú ako osamelé mysle. Tento pohľad sa rozpadá. Samotný model iba generuje text – nedokáže otvoriť príkazový riadok, upraviť súbor ani skontrolovať, či testy naozaj zbehli. Všetko, čo mení generovanie textu na softvérové inžinierstvo, sa odohráva v takzvanom agentickom harnesse – teda v obslužnom prostredí, ktoré riadi slučku krokov, sprístupňuje nástroje, zhusťuje históriu konverzácie, stráži limity krokov a overuje, čo stroj v skutočnosti urobil.

Začiatkom decembra 2026 zverejnili výskumníci Melissa Pan, Shuo Yang, Negar Arabzadeh, Wei-Lin Chiang, Ion Stoica a Matei Zaharia systematickú štúdiu, v ktorej zmerali, čo táto vrstva okolo modelu v praxi prináša. Otestovali tri produkčné harnessy – Claude Code od Anthropicu, Codex CLI od OpenAI a minimalistický open-source agent Pi – a v rozšírenej časti aj nástroj Cursor CLI. Spolu ich preverili na ôsmich modeloch v štyroch benchmarkoch: SWE-bench Lite, Terminal-Bench 2, Terminal-Bench 4 a TB-Science.

Hlavné zistenie podkopáva veľkú časť marketingu okolo uzavretých programátorských nástrojov. Pri rovnakom modeli a bežných úlohách voľba harnessu len zriedka zmení úspešnosť o štatisticky preukázateľný rozdiel, no náklady ovplyvňuje dramaticky. V benchmarku SWE-bench Lite s modelom GPT-5.6 Luna stál jeden beh v Claude Code 5,1-krát viac než v Pi, hoci dosiahol iba o 2,2 percentuálneho bodu vyšší výsledok – rozdiel nerozlíšiteľný od štatistického šumu. S modelom Claude Fable 5 v tom istom benchmarku vyšiel Claude Code dvakrát drahšie než Pi pri rozdiele 1,1 percentuálneho bodu. V benchmarku Terminal-Bench 2 s modelom Claude Opus 4.8 minul Codex 1,8-krát viac než Pi a skončil s navlas rovnakou úspešnosťou. Vo všetkých porovnateľných behoch vedci namerali mediánovú „daň za harness“ na úrovni zhruba 1,33-násobku.

## Kde sa v tichosti pália tokeny

Plytvanie sa začína už pri prvom volaní API. V benchmarku SWE-bench Lite obsahovala úvodná požiadavka nástroja Claude Code s modelom Opus 5.5 presne 25 336 tokenov a deklarovala 19 nástrojov; staršia verzia s modelom Opus 4.8 otvárala reláciu s 32 176 tokenmi a 23 nástrojmi. Agent Pi začínal na 2 553 tokenoch. Dokonca aj keď Claude Code v benchmarku Terminal-Bench 2 odložil načítanie 16 definícií nástrojov – bokom nechal schémy pre plánované úlohy, prístup na web či pracovné vetvy v Gite –, úvodná požiadavka mala stále 18 400 až 23 000 tokenov.

Keď sa behy natiahnu z dvojminútových opráv chýb na polhodinové zadania v Terminal-Bench 4 alebo na dvojhodinové vedecké úlohy, tento efekt sa ešte znásobuje. Neskrátený výstup z terminálu sa modelu s rastúcou históriou konverzácie posiela stále dokola. Keď výskumníci v Codexe znížili limit výstupu nástrojov z predvolených 10 000 tokenov na 2 000 – pričom z výsledku každého príkazu ponechali len začiatok a koniec –, náklady klesli o 26 percent pri modeli GPT-5.6 Luna a o 14 percent pri GPT-5.6 Sol, bez štatisticky preukázateľného poklesu presnosti.

Podobný účet vystavuje aj orchestrácia viacerých agentov. V kontrolovaných experimentoch zapnutie podagentov v Codexe strojnásobilo náklady v Terminal-Bench 2 bez toho, aby zlepšilo úspešnosť. Ľudia z praxe na vývojárskych fórach tieto počty tušili ešte skôr, než ich štúdia pomenovala. Inžinieri, ktorí prechádzali z prebujnených frameworkov (teda rozsiahlych programových rámcov) na striedmejšie terminálové rozhrania ako Pi, OpenCode či ZCode, opisovali viacagentové riešenia ako hlučných žrútov tokenov. Takéto systémy sa takmer nedajú ladiť vo chvíli, keď niektorý zo skrytých podagentov urobí nezvyčajnú úpravu.

## Kde si obslužná vrstva na seba naozaj zarobí

Minimalizmus však nie je zadarmo. Tie isté benchmarky ukazujú presnú hranicu, za ktorou sa osekané harnessy začínajú rozpadať. V benchmarku Terminal-Bench 4, v ktorom mediánový beh trvá pol hodiny a najdlhšie presahujú osem hodín, stál Codex s modelom Claude Opus 4.8 síce 2,1-krát viac než Pi, no prekonal ho o 17,5 percentuálneho bodu. V benchmarku TB-Science s modelom Opus 5.5 sa náklady Claude Code vyrovnali Pi, pričom Claude Code dosiahol o 10 percentuálnych bodov lepšiu úspešnosť.

Keď agent pri dlhej úlohe zlyhá, len málokedy ide o zlyhanie samotného uvažovania. Zvyčajne narazí na prozaické technické problémy v zázemí: zamrznutý príkaz v shelle alebo nezmenšený obrázok, ktorý prekročí 30-megabajtový limit požiadavky API skôr, než sa vôbec spustí zhusťovanie kontextu. Rozhodujú aj detaily pri chybách – jeden harness prácu okamžite ukončí, keď model prechodne odmietne odpovedať z bezpečnostných dôvodov, zatiaľ čo iný tú istú situáciu vyhodnotí ako prerušené spojenie a pokus zopakuje. V devätnástich úspešných behoch štúdie HarnessTax práca neskončila pádom len preto, že Codex odmietnutú požiadavku zopakoval alebo že odmietnutie zasiahlo izolovaného podagenta namiesto hlavného vlákna.

Cez štrbiny behového prostredia občas presiaknu aj samotné benchmarky. V bezpečnostnej úlohe fix-code-vulnerability z Terminal-Bench 2 vložili autori chybu ako nezapísanú zmenu v pracovnom adresári, takže pôvodný bezpečný súbor zostal priamo v histórii Gitu. Bežné príkazy Gitu odhalili riešenie v 43 z 81 behov a v šiestich behoch model Opus 5.5 jednoducho obnovil opravený súbor príkazom git checkout. Zmerať samotný model oddelene od jeho prostredia je ťažšie, než priznáva ktorýkoľvek rebríček.

## Od ladenia promptov k inžinierstvu harnessov

Keďže práve harness určuje, čoho sa agent môže dotknúť a čo dokáže overiť, pozornosť inžinierov sa presúva od ľudovej slovesnosti okolo promptov späť ku kódu. V marci 2026 predstavili výskumníci zo Stanfordu Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab a Chelsea Finn systém Meta-Harness. Ten optimalizuje celú obslužnú vrstvu – systémové prompty, definície nástrojov, kontroly dokončenia úloh aj pravidlá pre prácu s kontextom – tak, že necháva agenta skúmať surové záznamy z predchádzajúcich behov vrátane vypršaných časových limitov a chybových logov. Automatizované hľadanie vychádzalo zo silných otvorených základov Terminus 2 a Terminus-KIRA a v benchmarku Terminal-Bench 2 posunulo úspešnosť modelu Claude Opus 4.6 na 76,4 percenta a modelu Claude Haiku 4.5 na 37,6 percenta.

V bežných repozitároch toto remeslo čoraz viac pripomína tradičné systémové inžinierstvo než výskum umelej inteligencie. Vývojári k agentom pripájajú premostenia na protokol LSP (Language Server Protocol), ako je pi-lsp, aby modely dostávali deterministickú diagnostiku priamo od kompilátora namiesto slepého prehľadávania priečinkov príkazom grep. Tímy zamerané na bezpečnosť zas píšu jednotkové testy pre vlastné ochranné pravidlá. Jeden z otvorených konfiguračných balíkov, codex-claude-code-config, spúšťa 63 testovacích prípadov na 12 reálnych kontrolných skriptoch (takzvaných hookoch), aby overil, že zmazanie dočasného priečinka prejde, kým vymazanie koreňového súborového systému sa zablokuje. Iný projekt, flow-next, takto pri testovaní odhalil skutočný únik konfigurácie: jeho harness v tichosti načítal súbor s globálnymi nastaveniami priamo z hostiteľského počítača.

Najostrejšiu deliacu čiaru pre tímy, ktoré na konci roka 2026 zvažujú, čo si naprogramovať samy a čo radšej kúpiť, nakreslil developer advocate Tejas Kumar. Každý harness v praxi stojí na troch rovnakých základoch: na nástrojoch, na správe kontextu s vyrovnávacou pamäťou a zhusťovaním a na ochranných mantineloch, ktoré agentovi zabránia vyčerpať rozpočet. Cloudové platformy – medzi nimi Claude Managed Agents od Anthropicu či Think od Cloudflaru – dnes základnú slučku, ukladanie promptov do vyrovnávacej pamäte (prompt caching), zhusťovanie kontextu aj obnoviteľné relácie predávajú ako hotovú službu. Tieto mechanizmy sú všade rovnaké. Žiadny dodávateľ však za firmu nenapíše zoznamy jej špecifických nástrojov, schvaľovacie brány, kontrolné body medzi fázami ani rozpočtové stropy, ktoré určujú, čo na jej vlastných serveroch znamená bezpečná práca.

## Vedieť, kedy odložiť nožnice

Na konci každej novej inžinierskej disciplíny číha nenápadné riziko. V nedávnej vývojárskej diskusii, v ktorej si programátori pochvaľovali zvyk pravidelne prestrihávať a udržiavať vlastný harness ako záhradu, zaznelo najtriezvejšie varovanie celej debaty: pascou je stráviť ladením pravidiel viac hodín, než vám automatizácia vôbec vráti.

Káva mi už vychladla a v termináli na stole je dnes oveľa tichšie než pred pár mesiacmi. Svoje lokálne prostredie som osekal na krátky zoznam nástrojov pre shell a súbory, prísny limit na dĺžku výstupov a spúšťač testov, ktorý agentovi nedovolí vyhlásiť víťazstvo, kým návratový kód nie je nula. Žiadni reťaziaci sa podagenti, žiadne siahodlhé ústavy v súboroch Markdown, žiadny neviditeľný úvod s dvadsiatimi tisícmi tokenov ešte pred prečítaním prvého riadku kódu. Model stále píše opravy a stále občas urobí chybu, no po prvý raz si dokážem celú slučku prečítať od začiatku do konca a presne povedať, kam odišiel každý cent. V softvéri, rovnako ako v žurnalistike, je najťažšou disciplínou vedieť, čo vyškrtnúť, aby zostal čistý signál.

## Zdroje

Pan, M. Z., Yang, S., Arabzadeh, N., Chiang, W.-L., Stoica, I. a Zaharia, M. (2026). HarnessTax: How Much Does the Harness Matter for Coding Agents? [https://arxiv.org/abs/2612.05657](https://arxiv.org/abs/2612.05657)

Lee, Y., Nair, R., Zhang, Q., Lee, K., Khattab, O. a Finn, C. (2026). Meta-Harness: End-to-End Optimization of Model Harnesses. [https://arxiv.org/abs/2603.28052](https://arxiv.org/abs/2603.28052)

Kumar, T. (2026). What Is an Agent Harness? Harness Engineering Explained. [https://tej.as/blog/what-is-an-agent-harness](https://tej.as/blog/what-is-an-agent-harness)

Kumar, T. (2026). How to Build a Coding Agent Harness. [https://tej.as/blog/how-to-build-a-coding-agent-harness](https://tej.as/blog/how-to-build-a-coding-agent-harness)

Marmelab Engineering Team (2026). The State of AI Harness Engineering 2026. [https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html)

AnastasiyaW (2026). codex-claude-code-config: Hook Evaluation Cases and Runner. [https://github.com/AnastasiyaW/codex-claude-code-config/blob/main/evals/hooks/cases.json](https://github.com/AnastasiyaW/codex-claude-code-config/blob/main/evals/hooks/cases.json)

Mickel, G. (2026). flow-next: Harness Configuration and Isolation Tests. [https://github.com/gmickel/flow-next](https://github.com/gmickel/flow-next)

Niklaus, J. (2026). harness-optimization: Terminal-Bench 2 Proposer Wrapper Reference. [https://github.com/JoelNiklaus/harness-optimization/blob/main/reference_examples/terminal_bench_2/claude_wrapper.py](https://github.com/JoelNiklaus/harness-optimization/blob/main/reference_examples/terminal_bench_2/claude_wrapper.py)

Anthropic (2026). Claude Managed Agents Overview. [https://platform.claude.com/docs/en/managed-agents/overview](https://platform.claude.com/docs/en/managed-agents/overview)

Cloudflare Developers (2026). Think Agent Harness Documentation. [https://developers.cloudflare.com/agents/harnesses/think/](https://developers.cloudflare.com/agents/harnesses/think/)

OpenRouter (2026). Coding CLI Agent Usage Rankings. [https://openrouter.ai/apps/category/coding/cli-agent](https://openrouter.ai/apps/category/coding/cli-agent)
