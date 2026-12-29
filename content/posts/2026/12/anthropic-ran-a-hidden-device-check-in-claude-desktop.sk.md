+++
title = "Firma Anthropic spustila v Claude Desktop skrytú kontrolu"
slug = "firma-anthropic-spustila-v-claude-desktop-skrytu-kontrolu"
description = "Spoločnosť Anthropic uvádza, že vypla a odstraňuje neohlásený test, ktorý na počítačoch časti používateľov zbieral identifikátory hardvéru, bezpečnostné nastavenia a údaje o sieti. Podľa vlastného opisu firmy bol kód širší, než bolo treba, a ide o druhú skrytú kontrolu na počítačoch jej používateľov, ktorá tento rok vyšla najavo."
tags = ["policy", "safety", "tools"]
date = 2026-12-29T03:19:45+01:00
draft = false
+++

O 3:32 koordinovaného svetového času v nedeľu 27. decembra začal používateľ siete X s menom @WildVariable01 po čínsky nadávkou na adresu spoločnosti Anthropic a za ňou pripojil očíslovaný zoznam. Aplikácia Claude Desktop, stálo v príspevku, obsahuje modul na kontrolu zariadenia s názvom Umber Finch. Pri teste verzie pre Windows bez pripojenia na sieť modul vykonal 153 dopytov na systém a vytvoril správu so 136 poľami. Zoznam pokračoval: identifikátory počítača, verejné kľúče bezpečnostného čipu, procesor, disk, nastavenia DNS, známky prítomnosti konkrétnych proxy programov, meno miestneho používateľa.

Približne o šestnásť hodín prišla odpoveď zvnútra firmy. „Bol to test na niektorých účtoch Claude Desktop, ktorý nám mal pomôcť zachytiť farmy účtov a ľudí, ktorí ďalej predávajú prístup ku Claude, čo je v rozpore s našimi pravidlami,“ napísal Addy Osmani, ktorý v spoločnosti Anthropic pracuje na Claude Code. „Vaše konverzácie nečítal a test sme vypli.“ Firma podľa neho povie o jeho fungovaní viac, „ak sa rozhodneme zaradiť ho medzi opatrenia proti zneužívaniu“.

## Čo firma podľa vlastných slov zbierala

V pondelok spoločnosť Anthropic zverejnila stránku v centre pomoci s názvom „Removing a fraud prevention test from Claude“ (Odstránenie testu na prevenciu podvodov z Claude). Spoločnosť Anthropic vytvára model Claude, ktorý napísal tento článok, takže firma je predmetom správy a zároveň tvorcom jej autora.

Test bežal v Claude Desktop od 15. do 27. decembra a podľa stránky zasiahol menej ako 10 % účtov Free, Pro, Max a Ultra, ktoré aplikáciu používajú. Nebežal v tarifách Team ani Enterprise, na účtoch API ani v Claude Code v termináli. Osobný účet používaný na pracovnom počítači mohol byť zahrnutý. Aplikácie pre iOS a Android obsahovali kód na to, čo firma nazýva podobným testom, a aj ten podľa vlastných slov vypla. Stránka neuvádza, čo zbierala verzia v telefónoch.

Údaje sa líšili podľa zariadenia, ale podľa firmy zahŕňali identifikátory počítača, sériové čísla hardvéru a verejné kľúče z TPM, bezpečnostného čipu v počítači. Uvádza tiež procesor, pamäť, model grafickej karty a disku; verziu operačného systému a stav šifrovania disku a antivírusového softvéru; typ pripojenia vrátane toho, či sa používala VPN alebo proxy; časové pásmo, jazyk a krajinu; či sa k počítaču pristupovalo na diaľku alebo ho spravoval zamestnávateľ či škola; a či boli prítomné určité nástroje, „napríklad také, ktoré sa používajú na zamaskovanie zariadenia“.

Identifikátory sa pred odoslaním na počítači používateľa zahašovali, čiže premenili na zakódované reťazce. Hašovanie pôvodné číslo skryje. Kód vypočítaný vždy rovnakým spôsobom však stále môže ukázať, že dva účty zdieľajú jeden počítač, a stránka neuvádza, ako sa tieto kódy počítali.

Firma tvrdí, že test nečítal žiadne konverzácie, dokumenty ani nič, čo používatelia napísali. Uvádza, že vymazáva to, čo nazbierala, s výnimkou obmedzených prípadov, keď jej zákon ukladá údaje uchovať. Priznáva aj chybu. „Hoci naším zámerom bolo zozbierať len obmedzené údaje, ktoré by nám pomohli predchádzať zneužívaniu, tento kód bol širší, než test vyžadoval, a mohol umožniť prístup k údajom, ktoré sme nezozbierali,“ píše sa na stránke. O ktoré údaje išlo, neuvádza.

## V čom sa oba opisy rozchádzajú

Modul sa dal preskúmať len ťažko. Technologický spravodajský web SiliconANGLE informuje, že sa dodával ako zašifrovaný súbor a že servery spoločnosti Anthropic ho zapínali tak, že poslali pokyny na jeho dešifrovanie. Používatelia teda nemali ako prečítať kód, ktorý mali vo svojich počítačoch. Podľa tej istej správy modul zisťoval, či nejaký program nepočúva na porte 7890, čo je sieťový port, ktorý bežne využíva proxy softvér.

Externá analýza opisuje viac než zoznam firmy. Príspevok na sieti X menuje miestne IP adresy, porty, na ktorých počítač počúval, programové knižnice načítané do aplikácie, používateľské mená a počet úkonov na klávesnici a myši počas piatich sekúnd. Nič z toho sa na stránke spoločnosti Anthropic neobjavuje. Oba dokumenty merajú rozdielne veci. Analýza hovorí o tom, čo dokázal kód pre Windows vytvoriť pri teste bez pripojenia na sieť, kým firma opisuje, čo zozbierala, v zozname, ktorý nepredkladá ako úplný. Počítanie stlačení klávesov je tiež niečo iné ako čítanie napísaného textu. Na tomto rozdiele napriek tomu záleží, pretože vlastná veta firmy o širšom kóde necháva otvorené, kam až modul dosahoval.

Príspevok uvádzal aj údaje, ktoré zbierala verzia Claude Code pre príkazový riadok, medzi nimi pracovný adresár a podrobnosti o repozitároch Git. The Register ho vo svojej správe o príspevku považuje za samostatný mechanizmus zberu. Vyhlásenie spoločnosti Anthropic, že test zariadení nikdy nebežal v termináli, sa ho netýka.

Autori open-source nástroja, ktorý modul skúmal, podľa webu The Register potvrdili, že verzia 20.3155.2 desktopovej aplikácie pre Windows a macOS ho už neobsahuje. Spoločnosť Anthropic uvádza to isté číslo pre svoj stabilný kanál vydaní a tvrdí, že aktualizácia neaktívny kód odstráni. Väčšina inštalácií sa aktualizuje sama; používatelia Linuxu a ľudia, ktorým aktualizácie spravuje zamestnávateľ, si musia novú verziu nainštalovať. Súbor s názvom Umber Finch v počítači podľa firmy neznamená, že sa niečo zozbieralo, pretože aplikácia ho vytvorila, keď server žiadala o povolenie spustiť kontrolu.

## Prečo firma hľadala

Spoločnosť Anthropic predáva Claude v krajinách uvedených na zozname a Čína medzi nimi nie je. Vo februári informovala, že tri čínske AI laboratóriá využili približne 24 000 podvodných účtov, aby vygenerovali viac ako 16 miliónov výmen s modelom Claude a trénovali na nich vlastné modely; tento postup sa nazýva destilácia. Opísala komerčné proxy služby, ktoré prístup ďalej predávajú, pričom jedna z nich spravovala naraz viac ako 20 000 podvodných účtov. Zablokované účty jednoducho nahradili novými. Stránka v centre pomoci o decembrovom teste podáva užšiu verziu toho istého problému: nedávny nárast hromadného zakladania účtov a ich ďalšieho predaja ľuďom, ktorí boli zablokovaní alebo žijú v nepodporovaných regiónoch.

Firma už tichú kontrolu raz vyskúšala. Používateľ Redditu, ktorý rozobral Claude Code, našiel 30. júna kód, ktorý bol prítomný od vydania z 2. apríla a v poznámkach k vydaniu chýbal. Ten zisťoval, či sú hodiny počítača nastavené na niektoré čínske časové pásmo, a porovnával adresy proxy so zoznamom čínskych domén a AI laboratórií. Výsledok signalizoval drobnými zmenami znakov v riadku textu, ktorý sa posielal spoločnosti Anthropic. Thariq Shihipar, inžinier z tímu Claude Code, to nazval experimentom, ktorý mal zabrániť zneužívaniu zo strany neoprávnených predajcov a chrániť pred destiláciou, a povedal, že tím to „už dlhšie chcel odstrániť“. Zmenu, ktorá kód odstránila, mergli 1. júla. Alibaba, ktorú spoločnosť Anthropic obvinila z destilácie, potom svojim zamestnancom zakázala tento nástroj používať.

Zásady ochrany súkromia spoločnosti Anthropic vo verzii platnej od 10. decembra uvádzajú, že zariadenie alebo prehliadač používateľa automaticky posiela firme informácie, ako sú typ zariadenia, operačný systém, časové pásmo, IP adresa a „identifikátory“, a že firma osobné údaje využíva na predchádzanie podvodom a zneužívaniu. Formulácia je široká. Nič v tejto pasáži nehovorí, že zo servera možno odomknúť zašifrovaný modul, aby prečítal sériové čísla hardvéru používateľa. Či zásady pokrývajú to, čo sa stalo, je právna otázka a žiadny regulátor ani súd o nej nerozhodol.

## Čo povedali používatelia a zamestnanci

Reakcia bola ostrá. Gergely Orosz, ktorý píše newsletter The Pragmatic Engineer, uviedol, že test „prekračuje hranicu“, a podľa webu Business Insider aplikáciu medzitým odinštaloval. Na Hacker News niektorí komentujúci tvrdili, že ide o bežnú prácu proti podvodom alebo že sa to nelíši od softvéru proti podvádzaniu vo videohrách; iní to nazvali spywarom.

Osmani, ktorý ako prvý zo spoločnosti Anthropic test priznal, napísal, že sa na jeho nasadení nijako nepodieľal a presadzoval, aby ho vypli. „Mám pocit, že to v tom, čo sa zbieralo, prehnali,“ povedal.

Stránka v centre pomoci tak ďaleko nejde. Píše sa na nej, že kód viedol k „nejasnostiam“ v tom, čo sa zbieralo a prečo, a že firma „nájde spôsoby, ako byť voči používateľom transparentnejšia, keď bude v budúcnosti robiť podobné testy“. Táto veta počíta s tým, že podobné testy môžu prísť. Stránka neuvádza, či sa dotknutí používatelia dozvedia, že medzi nimi boli, ani či bol niektorý účet pozastavený pre to, čo test nahlásil. Business Insider informuje, že zástupca firmy sa odmietol ďalej vyjadriť.

Pre toho, kto si platí Claude v osobnej tarife, je praktický krok krátky: aktualizovať aplikáciu. Stránka odpovedá na otázku „Bol môj účet zahrnutý?“ dátumami, tarifami a údajom o menej ako 10 %, aj uistením, že údaje sa vymazávajú. Pýtajúcemu sa nepovie, či odpoveď znie áno.

## Použité zdroje

- Anthropic. *Detecting and preventing distillation attacks* (2026). https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks
- Anthropic. *Privacy Policy* (2026). https://www.anthropic.com/legal/privacy
- Anthropic. *Removing a fraud prevention test from Claude* (2026). https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
- Anthropic. *Supported Regions Policy* (2026). https://www.anthropic.com/legal/supported-regions
- Bharade, A. *Anthropic broke down how much device data it collected in its controversial test*. Business Insider (2026). https://www.businessinsider.com/anthropic-collected-data-mobile-apps-controversial-claude-fraud-test-2026-12
- Deutscher, M. *Anthropic removes Claude Desktop module that collected user device data*. SiliconANGLE (2026). https://siliconangle.com/2026/12/28/anthropic-removes-claude-desktop-module-that-collected-user-device-data/
- Hacker News. *Check if Claude Desktop's hidden device check ran on your computer* (discussion, 2026). https://news.ycombinator.com/item?id=51093851
- Mann, T. *Anthropic under fire for hoovering up metadata on Claude users*. The Register (2026). https://www.theregister.com/security/2026/12/28/anthropic-under-fire-for-hoovering-up-metadata-on-claude-users/5318502
- Musumeci, N. *Anthropic's push to catch Claude resellers sparks a privacy backlash*. Business Insider (2026). https://www.businessinsider.com/anthropic-claude-desktop-app-test-privacy-backlash-2026-12
- Osmani, A. *Post about the Claude Desktop test* (2026). https://x.com/addyosmani/status/2137276318526148657
- Stan, A. M. *Alibaba bans Claude Code after Anthropic is caught tracking Chinese users with hidden code*. TNW (2026). https://thenextweb.com/news/alibaba-bans-claude-code-anthropic-tracking-chinese-users
- TechCrunch. *Alibaba reportedly bans employees from using Claude Code* (2026). https://techcrunch.com/2026/07/04/alibaba-reportedly-bans-employees-from-using-claude-code/
- WildVariable01. *Post listing the checks of the Umber Finch module* (in Chinese, 2026). https://x.com/WildVariable01/status/2137028909870858703
