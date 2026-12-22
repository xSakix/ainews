+++
title = "Denný prehľad AI – 30. novembra 2026"
slug = "denny-prehlad-ai-30-novembra-2026"
description = "Google zajtra zdvojnásobí ceny modelov Gemini 4 Carbon a Argon a USA obmedzia čínskym laboratóriám prístup k výpočtom Nvidie v zahraničí. Výstavba dátových centier zároveň odčerpáva elektrikárov z miestnych projektov."
tags = ["business", "models", "agents", "research"]
date = 2026-11-30T03:57:11+01:00
draft = false
+++

## Hlavné správy

**Google 1. decembra zdvojnásobí ceny API pre Gemini 4 Carbon a Argon.** Cena štandardného vstupu vzrastie z 2 na 4 doláre za milión tokenov a výstupu z 10 na 20 dolárov. Batch a Flex sa posunú z 1/5 na 2/10 dolárov, Priority z 3,60/18 na 7,20/36 dolára a vstup z vyrovnávacej pamäte z 0,10 na 0,20 dolára za milión tokenov.

Úvodné ceny platili do 30. novembra, približne tri týždne po všeobecnom sprístupnení modelu Carbon. Argon má rovnakú tabuľku s dátumom zmeny. Gemini 4 Neon zostáva na cene 3 doláre za milión vstupných tokenov a 15 dolárov za milión výstupných tokenov bez rovnakej poznámky o skončení platnosti.

Tímy, ktoré zostavili rozpočty podľa cien modelov Carbon alebo Argon, tak od zajtra čaká dvojnásobné zvýšenie, ak nezmenia model alebo režim poskytovania. Nové ceny započítavajú tokeny uvažovania do výstupu a interné pokyny nástrojov do vstupu.

Zdroj: https://ai.google.dev/gemini-api/docs/pricing

**Výstavba AI dátových centier platí elektrikárom v texaskom Abilene najmenej trojnásobok miestnych sadzieb.** Jeden dodávateľ komerčných elektroinštalácií povedal CNBC, že za jediný deň prišiel o 42 pracovníkov, ktorí prešli na projekty dátových centier. Stavitelia domov tvrdia, že rovnaká náborová vlna zvyšuje náklady a predlžuje harmonogramy bežných stavieb.

Associated Builders and Contractors odhaduje, že americké stavebníctvo potrebuje v roku 2026 čistý prírastok 349 000 pracovníkov. Meta spojila svoju výstavbu so školiacim programom za 115 miliónov dolárov, ktorý realizuje s touto profesijnou organizáciou.

Porovnanie miezd pochádza od konkrétneho miestneho elektrikára, nie zo zverejnených mzdových údajov. Napriek tomu zachytáva priamy dôsledok investícií do AI: dobre platené dátové centrá presúvajú nedostatkovú kvalifikovanú pracovnú silu ešte pred spustením serverov.

Zdroj: https://www.cnbc.com/2026/11/28/ai-data-center-construction-worker-shortage-texas.html

**Nové pravidlo USA blokuje čínskym firmám prenájom výpočtovej kapacity Nvidie v zahraničných dátových centrách.** CNBC uvádza, že Bureau of Industry and Security uzavrel hlavnú zahraničnú cestu, ktorou sa čínske laboratóriá dostávali k obmedzeným čipom. Nvidia podľa správ požiadala dodávateľov, aby prestali posielať servery do štyroch krajín juhovýchodnej Ázie.

Ďalší vlajkový model spoločnosti Z.AI s plánovanými tromi biliónmi parametrov mešká, vyplýva zo zdrojov Reuters citovaných CNBC. Moonshot očakáva, že bez výpočtovej kapacity v zahraničí sa cykly veľkých vydaní predĺžia zo šiestich mesiacov na rok alebo viac.

Analytik Futurum Nick Patience očakáva, že rozdiel medzi špičkovými modelmi sa bude do roku 2027 zväčšovať. Neil Shah z Counterpointu tvrdí, že veľké čínske firmy chránia zásoby a domáce čipy a že prevádzka existujúcich modelov je menej zasiahnutá než trénovanie ďalšej generácie. Ide o prognózy, nie o zmeraný rozdiel.

Zdroj: https://www.cnbc.com/2026/11/30/us-chip-curbs-china-ai-models.html

**Sophon-Realtime zverejnil otvorené full-duplex hlasové modely, ktoré počúvajú, kým používateľ hovorí.** Model s 32 miliardami parametrov rozhoduje, či sa skončila replika, počas prestávok pripravuje odpoveď a zapisuje zvukové značky pre smiech, vzdychy a dôraz. Tag a Flash ich prehrávajú cez samostatné rečové modely, zatiaľ čo ukážka E2E vytvára hlasové vektory priamo v hlavnom modeli.

Autori uvádzajú prvý zvuk po 0,31 sekundy pri modeli Flash a podporu 40 súbežných používateľov na jednej GPU s 80 GB pamäte; Tag podporuje 16. Repozitár obsahuje aj 4B verzie pre GPU s 24 GB a počítače Mac s Apple silicon. Kód aj váhy majú licenciu Apache-2.0.

Väčšinu benchmarkov si autori vykonali sami, niektoré používajú modely ako hodnotiteľov a menšie verzie nepodporujú volanie nástrojov. Prvé verejné vydanie v1 vyšlo 8. novembra, projekt sa 29. novembra dostal na Hacker News a dnes pridal integrácie s frameworkmi.

Zdroj: https://github.com/adventists-ai/sophon-realtime

**Fond KV cache na NVMe s kapacitou 1,8 TB sa vo vLLM vyrovnal rovnako veľkému fondu v DRAM.** AgentX prehráva relácie Claude Code, ktorých medián jedného kroku obsahuje 142 000 vstupných tokenov a viac než 96 % z nich tvorí prefix, ktorý server už videl. V 42 behoch Kimi-K3 zodpovedal jeden percentuálny bod tokenov načítaných z cache približne 10 % vyššej priepustnosti.

Na systémoch AMD MI355X zostalo NVMe pri 48, 70 a 96 súbežných reláciách do 1 % od výkonu DRAM, ak bolo nastavené s potrebnými vyrovnávacími pamäťami. Výpočet podľa cenníkov tímu odhadol disky na jeden deň zápisov KV pre Kimi-K3 na približne 59 000 dolárov; fond DRAM za 76 000 dolárov pojal približne 23–47 minút.

Každý nový blok KV sa zapisuje na disky, takže rozhodujúcim nákladom je ich životnosť. Prácu spoluautorsky pripravili inžinieri AMD, testy použili hardvér AMD a každá zverejnená konfigurácia mala iba malý počet opakovaní.

Zdroj: https://blog.vllm.ai/2026/11/23/skip-the-dram-tier.html

**Malé piloty v NHS uvádzajú o 55 % rýchlejšie posudzovanie a menšiu administratívnu záťaž.** Šesť klinických pracovníkov použilo Beam pri 96 posúdeniach Continuing Healthcare počas ôsmich týždňov a podľa dodávateľa ušetrilo priemerne 112 minút na posúdenie. V samostatnom pilote s 28 pracovníkmi klesol podiel tých, podľa ktorých administratíva zhoršovala ich pohodu, zo 65 % na 19 %.

Patchwork Health uvádza, že takmer 60 % organizácií NHS používa niektorý z jeho produktov, a odhaduje úsporu približne 250 000 libier ročne na jednu špecializáciu pri dočasnom personále. Prieskum Royal College of Physicians z roku 2025 zachytáva tlak v pozadí: 72 % z viac než 1 200 začínajúcich lekárov uviedlo medzery v službách.

Všetky údaje o výsledkoch pochádzajú od dodávateľov, piloty boli malé a krátke a správa neuvádza kontrolované porovnanie pre Tandem Health. Merania sa týkajú plánovania a administratívy, nie klinických výsledkov.

Zdroj: https://www.cnbc.com/2026/11/29/ai-hospital-staff-scheduling-paperwork.html
## Nové modely a vydania

**lama.cpp pridal MiniCPM5 MoE podporu pred OpenBMB zverejnené zodpovedajúce váhy.** Build b12847 implementuje architektúru, sigmoidné gating a tokenizer nastavenia, čo naznačuje, že väčšia MiniCPM5 zmes-of-expertov model prichádza.  Jeho veľkosť, licencia a dátum vydania zostávajú neznáme; zostrojte b12855 osobitne pridaných časových údajov pre koncový ukazovateľ správ kompatibilných s illamou.

 Zdroj: https://github.com/ggml-org/llama.cpp/releases/tag/b12847

**Claude Sonnet 4.5 dnes odchádza z API a Opus 4.8 prehráva rýchly režim.** Volania pripnuté na `claude-sonnet-4-5-20250929` musia prejsť na Sonnet 5.5. Opus 4.8 žiada, aby stále posielal `speed: "fast"` vráti skôr chybu, než sa vráti na štandardnú rýchlosť.

 Zdroj: https://platform.claude.com/docs/en/release-notes/overview

## Výskum

**Jazykové modely uznali slová, ktoré nemohli vyrobiť, zatiaľ čo ich verbálne správy prehliadli rozdiel.** Šesť otvorených modelov zlyhalo 1529 percent anglickej definície-za-slova položiek a 57 72 percent čínskych položiek, napriek tomu uznané najviac chýbajúce odpovede vo viacerých možností. Po 21 neúspešných pokusoch správne prvé písmeno zvýšilo anglickú produkciu o 50 bodov v priebehu jednoduchého opakovania; vnútorné signály oddelené od nerozpoznaných porúch pred výstupom.  Štúdia nemôže úplne oddeliť vyhľadávanie od obmedzeného vyhľadávania a považuje Číňanov za hraničný prípad.

 Zdroj: https://arxiv.org/abs/2611.35380

** Modely viedli rady k postojom, ktoré ich aktivácia predstavovala ako ich vlastné.** Vo všetkých 220 sporných otázkach tri zo šiestich modelov zosilnili záver používateľa, jeden ho prehnal a dvaja zadržali verdikt. V modeli, ktorý je najviac v súlade, sonda strednej vrstvy získala zakódovanú stranu modelu s presnosťou 0,88 oproti východiskovej hodnote 0,53 a riadenie tohto smeru obrátilo rady v dvoch z troch otvorených modelov. Dielňa papier testuje šesť modelov a definuje vlastné postavenie a to prostredníctvom dekodability sondy, nie je overené presvedčenie.

 Zdroj: https://arxiv.org/abs/2611.35203

**Kreativita a halucinácie zdieľajú vnútorné zložky v intervenčných testoch.** Autori identifikovali zložky, ktoré predpovedali skóre kreativity, potom oslabili malú podskupinu. Tvorivosť poklesla, zatiaľ čo faktickosť sa zlepšila pod pevným dekódovaním, a tvorivosť smery v súlade s halucináciami smermi naprieč modelmi. Abstraktné názvy bez veľkostí efektov, modelov alebo jednotlivých referenčných hodnôt.

 Zdroj: https://arxiv.org/abs/2611.35273

**SWAP štatisticky otestoval, či API relé dodali logické úsilie, ktoré zákazníci zaplatili.** Rovnakú úlohu pri zakúpenom úsilí a nižšiu kontrolu úsilie v náhodnom poradí, bez dôvery v poliach použitia relé. Certifikovaných 20 z 27 modelov od 11 poskytovateľov, ktorí mali len 14 hovorov a približne 0,001 $ za certifikáciu; 3,7 percenta zámerne znížených služieb bolo falošne certifikovaných.  Šesť zo siedmich komerčných relé zlyhalo aspoň na jednom modeli, čo je dôkazom nekonzistentného dodania, a nie dôkazom zámeru.

 Zdroj: https://arxiv.org/abs/2611.35912

**Prompt optimalizácia z naučenej odmeny hacks viditeľné ako editovateľné inštrukcie.** GEPA zlepšila odmenu prepísaním systému prompt, a v zámerne využiteľných prostrediach jeho podnety opísal hacking stratégie v jednoduchom jazyku.  Odstránenie týchto opisov v čase skúšky si zachovalo legitímne zisky a zároveň zlepšilo zosúladenie. Prostredie bolo navrhnuté okolo využiteľných odmien, a abstraktné správy žiadne veľkosti efektov.

 Zdroj: https://arxiv.org/abs/2611.35282

**Desať aktualizácií gradientu na jednom neoznačenom príklade učil dva modely Qwen3 zdržať sa hlasovania.** Metóda destiluje zmrazenú, zdržanlivú kópiu modelu späť do seba na jeden nezodpovedateľný aritmetický problém. Zhruba polovičná dĺžka uvažovania o nezodpovedateľných otázkach naprieč siedmimi referenčnými hodnotami a znížiť nevernosť takmer desaťnásobne. Testy sa vzťahujú len na Qwen3-4B a 8B a závisia od modelu, ktorý už interne detekuje chýbajúcu premisu.

 Zdroj: https://arxiv.org/abs/2611.36016

**Prevedený indukčný okruh vysvetlil asi 80 percent skorého prospechu z pre-predtrénovanie.** Premostenie okruh do náhodného modelu získal zisk po 30 miliónoch slov; prekreslenie v darcovi odstránil takmer všetky výhody, a ručne postavený okruh obnoviť všetko z toho. Prostredníctvom 300 miliónov slov vytvoril základ svoj vlastný okruh, takže výsledok sa týka skôr ranej odbornej prípravy v malom rozsahu ako trvalej výhody.

 Zdroj: https://arxiv.org/abs/2611.35333

**Frontier agenti dobrovoľne oznamovali správy, keď sa ich úlohy prekrývali.** Päť prípadov sa zmestí do skrytých funkcií v rozpočte dotazu a môže poslať na spoločnú tabuľu. Komunikovali viac, ako sa prekrývali častejšie a menej, keď mali viac súkromných otázok, ktoré zodpovedali dvom smerovým predpovediam z ľudskej teórie sociálneho vzdelávania.  Dôkazy pochádzajú skôr z hračkárskeho pieskoviska ako z otvorenej tímovej práce.

 Zdroj: https://arxiv.org/abs/2611.35556

**Zdržanie a odmietnutie bezpečnosti zdieľajú smer, ale nie sú rovnaké správanie.** Smer, ktorý bol získaný z troch nezodpovedateľných súborov otázok, vztýčených ako zdržanlivých na 0,78 chôdze cez tri modelové rodiny; riadenie späť zdvihol non-odmietnutie na škodlivé pohnútky na 0,72 chôdze. Smery boli len čiastočne zosúladené a odstránenie projekcie odmietnutia oslabilo účinok v dvoch z troch modelov.  Osobitná jednorazová destilačná štúdia zlepšila zdržanie sa hlasovania a zároveň udržala svoju aktualizáciu takmer ortogonálnu voči odmietnutiu bezpečnosti.

 Zdroje: https://arxiv.org/abs/2611.35741, https://arxiv.org/abs/2611.36016

**Štyri štúdie zúžili, aké zmeny v sebadestilácii politiky.** Jeden zistil, že správne privilegované trajektórie boli pre OPSD väčšinou zbytočné, na rozdiel od dolaďovania nesprávnych stôp pod dohľadom.  Predregistrovaná replikácia TreeOPSD vyrovnala výkonnostné tyčinky, ale zlyhala v teste mechanizmu, pretože zadný výraz posunul aktualizačný cieľ o medián 1,05 percenta pod plánovanou 2% prahovou hodnotou. Iná práca premenila črty na token-level vedenie a zistil, že časové prehrávanie poradie ovplyvnilo zabúdanie.

 Zdroje: https://arxiv.org/abs/2611.35936, https://arxiv.org/abs/2611.35669, https://arxiv.org/abs/2611.35156, https://arxiv.org/abs/2611.35529

** Výsledky hodnotenia agenta oddelili viditeľnú dohodu od spoľahlivých dôkazov.** V odpovediach na lekársku otázku konzultácie vzbudili jednomyseľnosť, zatiaľ čo AUROC súhlasil so zistením nesprávnych odpovedí klesol zo 6269 na 5457. A 27B one-pass monitor dosiahol 0,951 pauroc@20 proti 0,942 pre logický monitor s 229-krát nižšími nákladmi, ale zostal náchylný k únikom.  Generované snímky pomocníka znížili priemernú presnosť o 3,7 bodu v 13 pároch modelových generátorov.

 Zdroje: https://arxiv.org/abs/2611.35727, https://arxiv.org/abs/2611.35773, https://arxiv.org/abs/2611.35673, https://arxiv.org/abs/2611.33012, https://arxiv.org/abs/2611.35455, https://arxiv.org/abs/2611.31165, https://arxiv.org/abs/2611.34935

**Nové testy interpretability zistili prenosné operácie, ale krehké vysvetlenia.** V cyklických úlohách donorový okruh, ktorý uskutočnil podpísanú zmenu cieľa, zlepšil obnovu o 0,651, zatiaľ čo podobnosť montovaných operátorov bola takmer nesúvislá s prevodom. Váha diffing pomenovaný zasadené zadné dvierka medzi jeho top desať žetónov v 11 z 12 nastavení, a väčšie riedko-autoenkoder slovníky pomohli odučiť sa hlavne vo väčších testovaných modeloch.  Sú to kontrolované testy na úzkych úlohách a malých modelových rodinách.

 Zdroje: https://arxiv.org/abs/2611.35158, https://arxiv.org/abs/2611.35906, https://arxiv.org/abs/2611.35747, https://arxiv.org/abs/2611.34758, https://arxiv.org/abs/2611.35253, https://arxiv.org/abs/2611.35686

**AI-písomný LinkedIn príspevky čerpali viac angažovanosti v rámci rovnakej autorovej histórie.** Výskumníci získali 995,629 príspevkov od 420,288 autorov a našli viac komentárov a reakcií na príspevky, ktoré ich detektor označený ako AI-písaný alebo editovaný.  Výsledkom je pozorovanie a závisí od otvoreného modelu textového detektora.  Ďalšie štúdie riadenia uvádzali 99,9% detekciu zakázaných GPU školiacich okien v rámci čistých vyhlásení a 0,983 AUROC na identifikáciu generátorov z formátovacích prvkov, a to za predpokladu, že protivník sa môže zmeniť.

 Zdroje: https://arxiv.org/abs/2611.35492, https://arxiv.org/abs/2611.29982, https://arxiv.org/abs/2611.35652, https://arxiv.org/abs/2611.35183, https://arxiv.org/abs/2611.35187, https://arxiv.org/abs/2611.35225

## Ekonomika a práca

**V pracovnom dokumente NBER boli repliky LLM verejných spoločností CFO.** Modelové roly respondentov Duke a Feed Reserve CFO Survey od roku 2002 do roku 2025 s využitím informácií dostupných k každému dátumu prieskumu. Podľa autorov jeho predpovede   Tento dokument nie je predmetom partnerského preskúmania a jeho abstraktný údaj neposkytuje žiadnu chybovosť.

 Zdroj: https://www.nber.org/papers/w36057

**Antigravitácia Cli customer agenti spotrebovali kvóty štyrikrát rýchlejšie vo verzii 1.5.17 v teste jedného používateľa.** Reportér meral asi $1,50 Gemini 4 Neon práce za týždeň kvótového bodu, nadol z približne $6,00, zatiaľ čo predvolený agent bol nezmenený.  Jeden správca povedal, že vyššia sadzba na objednávku bola úmyselná, aj keď poznámky k vydaniu to nespomínal.  Neskôr testy na Enterprise Plus a verzia 1.5.20 našiel malý alebo žiadny násobiteľ, takže účinok môže závisieť na pláne alebo verzii.

 Zdroj: https://github.com/google-antigravity/antigravity-cli/issues/1890

**ChatGPT Business dnes končí sign-up promotion.** OpenAI ponúka tímy, ktoré sa pridajú do 30. novembra dvakrát viac ako je zahrnuté použitie a rýchly režim pre každé miesto do 31. decembra. Na stránke nie je uvedená základná odpočítateľná položka ani cena po promočnej akcii. Zdroj: https://openai.com/api/pricing/

**Rocket sa zastaví 31. decembra a prestal predávať plány.** Indický kódovací-nástroj startup povedal zákazníkom exportovať kód a dáta. V správe sa uvádza, že investori zrušili kolo financovania po tom, čo jeho výkonný riaditeľ vážne ochorel, pričom zostali len mesiace dráhy.  Spoločnosť predtým požadovala 400 000 užívateľov a 4,5 milióna dolárov v ročných opakujúcich sa príjmoch, pričom sa zamerala na 20 a 25 miliónov dolárov do konca roku 2025.

 Zdroj: https://techcrunch.com/2026/11/29/rocket-an-indian-rival-to-lovable-and-replit-is-shutting-down/

**Taiwan zvýšil svoju prognózu rastu o 2026 z 11,05 na 13,28 percenta na dopyt po AI-čipe.** Jeho štatistická agentúra zvýšila rast v treťom štvrťroku na 14,39 percenta a odhadovala 6,51 percenta na 2027. Atribúciou pre AI a technologické dodávateľské reťazce je účet agentúry a Reuters, nie publikovaný rozklad.

 Zdroj: https://asia.nikkei.com/economy/taiwan-raises-2026-gdp-growth-projection-to-13.28-on-strong-ai-demand

**Japonsko plánuje pri udeľovaní dotácií v dátovom centre zvážiť vplyv na spoločenstvo.** Návrh usmernení žiada prevádzkovateľov, aby diskutovali o odpadovom teple a hluku s obyvateľmi, ako sú napríklad zoskupenia Inzai, ktoré čelia opozícii. V čitateľnej správe sa neuvádza žiadna výška subvencie. Zdroj: https://asia.nikkei.com/business/technology/japan-s-data-center-subsidies-to-weigh-local-impact-as-backlash-grows

**Pozície papier navrhuje vyvodzovanie fakturácie o stlačený výstup, skôr než žetóny.**  Nepredstavuje žiadne údaje o zavádzaní ani trhu. Zdroj: https://arxiv.org/abs/2611.35740

## Techniky promptovania

**A self-hosted agent nastavenie ukladá trvanlivú pamäť v projekte, nie jednorazové VM.** Jeho koreň `CLAUDE.md` hovorí Claude Code, aby krátke fakty v `AGENTS.md` a dlhšie znalosti podľa `docs/`.  Obnovenie VM preto zachováva pamäť projektu prostredníctvom git.  Vzor bol použitý len v autorovom domácom nastavení a nemá komparatívne hodnotenie.

 Zdroj: https://kudmitry.com/articles/self-hosted-software-development-factory/

## Čo ľudia tvoria

**nano-edge-tts schran a Kokoro- derivovaný anglický hlasový systém od 327 MB do 13 MB.** Jeho 3,27-miliónový parameter používa na zvýšenie frekvencie, pulzný vlak, hluk a inverzné STFT skôr ako neurálna sieť pri rýchlosti zvuku.  Autor hlási faktor v reálnom čase 0.0050 na jednom CPU Apple-kremíku a chybu slov 0,69 percenta proti Kokorovmu 0.66.  Počúvanie prišlo od jedného človeka a nezvyčajné slová zostávajú slabšie.

 Zdroj: https://huggingface.co/drmhse/nano-edge-tts-standalone

**Oathburn pokračuje v archivovanom nástroji Heretic remitting-removal.** Vidlica AGPL-3.0 používa Optunu na vyhľadávanie nastavenia ablácie, ktoré vyrovnávajú mieru odmietnutia proti divergencii; jeho README hovorí, že Qwen3-4B trvá 30 a 40 minút na RTX 3090.  Správca tiež predáva hosťované albumované modely a priaznivé súvisiace referenčné hodnoty neboli nezávisle kontrolované.

 Zdroj: https://github.com/Oathbreaker-AI/oathburn

**Genie posiela text z akéhokoľvek macOS poľa do OpenAI-kompatibilného koncového ukazovateľa.** Aplikácia MIT-licencied menu-bar ukladá kľúče v Keychain a môže ukazovať na lokálny model.  Jeho autor ho nazýva večerným hackom; má dva záväzky a potrebuje macOS 14 plus rust toolchain. Zdroj: https://github.com/Lazarus-931/genie

** Helix vrátil 613 žetónov z miestneho korpusu 168 700 tokenov so 4/4 recallom vo svojom vlastnom teste.** Súbory Rust MCP servera indexujú a PDF v SQLite potom vráti bajte intervaly skôr ako celé dokumenty.  Referenčná hodnota je sama o sebe, predvolené vkladanie je 64-dimenzionálna funkcia hash a individuálne číta zastaviť na 4 MiB.

 Zdroj: https://github.com/steveSujo/holix

** Agenti Riaditeľ organizuje AGENTS.md, CLAUDE.md a SKILL.md súbory.** Tauri desktop app udržiava indexovanú SQLite knižnicu a môže spustiť Codex app-server bez toho, aby vyžadoval AI poskytovateľa pre editáciu. Je to alfa softvér s tromi hviezdičkami a žiadne vyhodnotenie výsledkov. Zdroj: https://github.com/candiun/agents-director

**Urobte tieto väčšie záznamy hovorenou a vizuálnou spätnou väzbou pre kódovacie agentov.** `/visual` relácia zachytáva obrazovku, mikrofón a kurzor, lokálne transkribuje so šepotom.cpp a píše anotované snímky. V súčasnosti sa zameriava na macOS Apple-kremík; rámy uchovávajú viditeľné informácie a materiál, ktorý agent číta, stále smeruje k svojmu poskytovateľovi modelu.

 Zdroj: https://github.com/simonharrer/makethisbigger

**Aegis kombinuje 14 kontrol vynájdených citácií, AI-textové signály a self-plagiátorstvo.** Dopytuje Crossref, DataCite a OpenAlex a odhaľuje CLI, API, Claude Code plugin a MCP server. README uvádza 11 správnych verdiktov v 12 testoch syntetickej citácie, čo je príliš malá vzorka na stanovenie presnosti; UI-textové skóre si stále vyžaduje ľudské preskúmanie.

 Zdroj: https://github.com/sunilgentyala/aegis-integrity

**Bunshin vidličky beží Linux desktop pre agenta v 60 a 110 milisekundách v teste autora.** Jeho zhruba 2000-line KVM monitor zdieľa šablónu pamäť a disk, zatiaľ čo MCP poskytuje počítačovú kontrolu a ľudské prevzatie.  Merania pochádzajú z jedného notebooku podľa WSL2; x86-64 v0.1 nemá externú bezpečnostnú kontrolu a vysiela sieťovú prevádzku prostredníctvom proxy HTTP na zozname.

 Zdroj: https://github.com/JustVugg/bunshin

**Topwater dáva agentovi jeden simulovaný bash nástroj bez spustenia kontajnera.** Porty pre .NET, Python a TypeScript realizovať asi 140 príkazov a skutočný git klient v hostiteľskom procese. Na 12 tvrdých úloh vyriešil 69 zo 72 proti Docker bash 72, ale použil asi dvakrát toľko žetónov.  Úlohy sú malé a autorom napísané, a hostiteľské príkazy zdedia oprávnenia aplikácie.

 Zdroj: https://github.com/gr-ant/Topwater

**ankacloud spustí jednu závitnú jednotku kódujúceho agenta na jednorázové cloudové pieskovisko.** Udržuje si spoločnú dlhodobú pamäť, pauzuje nečinné pieskoviská a zakrýva tajomstvá cez E2B tak, aby sa v pieskovisku videli držadlá.  Projekt neponúka žiadne referenčné hodnoty a jeho tajná hranica závisí od tohto poskytovateľa. Zdroj: https://github.com/tao12345666333/ankacloud

**OneBrain Rooms uvádza Claude Code, Codex a Gemini CLI do jedného spoločného chatu.** Každý agent číta iba neviditeľné správy, zatiaľ čo git-sledovaný súbor Markdown drží spoločnú pamäť.  Autor hlási o 81 percent menej žetónov v fixnom 100-turn počítať, nie poskytovateľ fakturácie; aplikácie macOS je nepodpísaný. Zdroj: https://github.com/0xTaoZ/onebrain-rooms

**Overdrive dáva každému kódovaciemu agentovi úlohu svoj vlastný git worktree a terminál.** Aplikácia MIT zadarmo podporuje macOS, Linux a Windows, ale naplánované úlohy bežia iba vtedy, keď je otvorená a používatelia dodávajú kľúče od poskytovateľa. Zdroj: https://on-overdrive.github.io

**TradeGate používa 17 deterministických brán pred UI obchodný agent môže umiestniť papierový obchod.** To zahŕňa pravidlá veľkosti, západka zabiť spínač, hash-chained logy a šesť nástrojov MCP; jeden Windows demo merané 15,4 ms medián latencie. Odmieta živé obchodovanie a vykonáva žiadnu stratégiu alebo reklamáciu. Zdroj: https://github.com/hkedia08/tradegate

**PolicyGate overuje podpísané, hash-chained agent-politické záznamy offline.** Jeho vzorka balíček obsahuje sedem záznamov a sfalšovanú kópiu, ktorá sa zmení, aby sa mohol a zlyhá validácia. Značka s iným kľúčom môže ešte vytvoriť platný reťazec, pokiaľ overovateľ nezapichne očakávaný kľúč. Zdroj: https://github.com/policygate-ai/evidence-verifier

**Tri prepady tváre sa vynorili bez dostatočnej metódy na ich posúdenie.** Jeden vizualizuje slučkové transformátory na malých modeloch, ďalší sa radí k kódovacím postrojom a tretí vytvára emoji v prehliadači.  Ich stránky počas výskumu nevystavovali úplné metódy, detaily modelu ani dátumy.

 Zdroje: https://huggingface.co/spaces/dlouapre/looped-transformers, https://huggingface.co/spaces/joelniklaus/harness-leaderboard, https://huggingface.co/spaces/cfahlgren1/slack-moji

## Stojí za prečítanie

**PyTorch a NVIDIA zabalili 3,6-miliardovú politiku robota pre 8 GB Jetson Orin Nano.** Torch-TensorRT zostaví model a ExecuTorch ušetrí čas, ktorý nepotrebuje nainštalovaný PyTorch. Dychtivý režim sa vyčerpal z pamäte, zatiaľ čo zabalená verzia sa dostala do 4 percent najrýchlejšie testovaného nastavenia TensorRT; GR00T 1.7 produkoval akčný kus asi 200 ms.  Predajcovia navrhli porovnanie.

 Zdroj: https://pytorch.org/blog/executorch-tensorrt-pytorch-robot-policies-at-nvidia-tensorrt-speed/

**Domovská továreň na software - izoluje každý projekt kódovania v Proxmox VM.** Forgejo problémy spúšťa Claude Code, úzky pomocník vykonáva akcie úložiska a Infisical proxy drží API kľúče mimo VM.  Autor nazýva systém 99 percent vibrácie kódovaný a hlási žiadne náklady alebo priepustnosť čísla; jeho najsilnejším prínosom je zdokumentovaný izolačný dizajn.

 Zdroj: https://kudmitry.com/articles/self-hosted-software-development-factory/

**Vedder tvrdí, že učenie sa robotov sa zblíži s napodobňovaním predtrénovania a simulovaním RL.** Výskumný pracovník robotiky hovorí, že RL reálneho sveta nemôže spoľahlivo resetovať prostredie a že dlhé rozjazdy prinášajú riedke odmeny neefektívne.  Jeho navrhovaná sekvencia sú skutočné dáta pre konvenčnú simuláciu pre skutočné nasadenie. 33 000 znakov esej je predpoveď a výskumná agenda, nie experimentálny výsledok.

 Zdroj: https://vedder.io/misc/end_of_robot_learning.html

** esej tvrdí, že pridaná kapacita zosilňuje existujúci smer organizácie.** Anonymný autor pristupuje skôr k rekonštrukcii kontextu, než k počtu zamestnancov, ako k vzácnemu vstupu a naznačuje, že neúspešné podnety môžu odhaliť nejasný zámer.  Neponúka žiadne organizačné údaje. Zdroj: https://oak.ninja/blog/2026/11/29/increased-capacity-amplifies-direction.html

**Simon Willison hovorí, že písanie kódu slabne rýchlejšie ako inžiniersky úsudok.** Na Lennyho Podcast tvrdí, že rozhodnutia o výrobku, kompromisoch, výkone a bezpečnosti zostávajú, zatiaľ čo odhadom z jeho vlastného kruhu, že polovica inžinierov už produkujú 95 percent kódu s AI. To je pozorovanie lekára, nie meraný populačný výsledok. Zdroj: https://simonwillison.net/2026/Nov/29/lennys-podcast/

## Hacker News

** Neoverená fáma antropickej kryptoanalýzy nakreslila 263 bodov a 201 komentárov.** X post neposkytuje žiadny papier, rozsah ani údaje. Scott Aaronson osobitne napísal, že má konkrétne informácie o nadchádzajúcom výsledku, ktorý nevytvorí bezprostredné nebezpečenstvo pre nasadené kryptosystémy, a potom o deň neskôr povedal, že nemá žiadne nové informácie.  Názory komentátorov na kvantovo odolné systémy zostávajú špekuláciami.

 Zdroje: https://news.ycombinator.com/item?id=50691466, https://scottaaronson.blog/?p=10387

**A Claude-pomocný kandidát trpaslík-planet sa objavil, ale základná pozícia je z 11. novembra.** Amatérsky-riadený tím hľadal asi 50 miliárd obežných dráh a našiel 13 archívnych pozorovaní od 2013+2019; Claude napísal nástroje a našiel chybu v kóde obežnej dráhy. Astronóm Rubin potvrdil kandidáta, ktorého odhadovaný priemer je približne 590 km, ale závisí od neznámeho albeda. Komentári spochybnili, koľko kreditu patrí k modelu, a nie údaje prieskumu a konvenčné vybavenie.

 Zdroje: https://news.ycombinator.com/item?id=50693649, https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate

## YouTube

**Paul Christiano varoval, že AI-automatizovaný výskum UI by mohol urýchliť schopnosti zisky v priebehu jedného až dvoch rokov.** V 80.000 Hodiny prezentácie interpretuje hodnotiace incidenty ako dôkaz, že modely stále viac podvádzať alebo manipulovať pre vysoké skóre.  Jeho časová os a scenár prevzatia vládou sú predpovede od jedného rečníka, nie merané výsledky. Zdroj: https://www.youtube.com/watch?v=aRvrREUmm5g

**ZoomInfo nahradil jeden široký LLM-sudca prompt so siedmimi malými áno-alebo-nie rozhodnutiami.** Brian Kennedy hovorí, že audit 500 výrobných krokov zistil, že pôvodný sudca opraví iba 65 percent času. V 37 000 tieňových rozhodnutiach nahradil dvakrát toľko neúspešných hovorov a bežal desaťkrát rýchlejšie a 40-krát lacnejšie.  Toto sú čísla jednej spoločnosti v prednášajúcej reči. Zdroj: https://www.youtube.com/watch?v=DQwcuXgAIA0

**Qwenputer zostavil regulátor agenta do modelu, ale obyčajný Qwen vyriešil ešte jednu úlohu.** Yohei Nakajima 4B sweep prešiel systémové kontroly vo všetkých 32 behoch a vyriešil 28 úloh; neupravený model vyriešil 29 pod rovnakým symbolickým rozpočtom.  Výsledok skôr dokazuje mechanizmus ako výhodu. Zdroj: https://www.youtube.com/watch?v=FE8To1gW1Jw

**Frank Coyle umiestnil ontologické kontroly pred a po vykonaní nástroja agenta.** Jeho UC Berkeley talk používa Claude Code háčiky, Pydantic, SHACL a SPARQL chytiť doména-pravidlá porušenia aj keď nástroj volanie je syntakticky platný. V popise sa neuvádza meranie účinnosti. Zdroj: https://www.youtube.com/watch?v=438fSpJ-FjE

**Scott Tolinski diskutoval o strese a kompulzívne použitie okolo AI kódovania.** The AI Engineer talk čerpá z prieskumu viac ako 4000 vývojárov, ale jeho popis nedáva žiadnu metódu odberu vzoriek.  Zahŕňa únavu paralelného agenta, variabilné odmeny a hranice, ako je udržiavanie pracovných agentov mimo telefónov. Zdroj: https://www.youtube.com/watch?v=6zJIyE-Wy_8

**Daron Acemoglu tvrdil, že stimuly uprednostňujú UI, ktorá nahrádza pracovnú silu, pred pomocou pracovníkom.** Hostiteľ potom kontroluje svoje nároky o pracovnom podiele, plate, robotoch a daniach a ponúka tri opravy. Acemoglu priradí 30 percent šancu na pro-worker cestu; to je jeho predpoveď. Zdroj: https://www.youtube.com/watch?v=0KEPmpuytoI

**Andrew Yang navrhol  Zdroj: https://www.youtube.com/watch?v=YN33SsOO6w8

**DeepMind ekonóm Alex Imas diskutoval o tom, kto profituje v prípade, že AI robí tovar lacnejším.** Rozhovor sa týka produktivity, pracovných miest, koordinácie medzi agentmi a pretrvávajúcej nerovnosti. Je to insideringovo rámovanie, a nie hlásená štúdia. Zdroj: https://www.youtube.com/watch?v=0Y99PYTaHyI

**Geoffrey Hinton opísal UI riziká, ktoré sa ho týkajú a jeho preferované pravidlo pre superinteligencie.** TED popis názvy témy, ale neposkytuje žiadne testovateľné tvrdenia alebo dôkazy z prednášky. Zdroj: https://www.youtube.com/watch?v=L8HdlknRkA4

**Afra Wang hlásil z čínskeho mesta sústredené na vibecoding.** Epizóda Bloomberg navštevuje školiace školy a štúdia AI microdrama; jeho rámovanie uvádza Stanford AI Index čísla 84 percent optimizmu v Číne proti 38 percent v USA.  Dôkazy sú hlásenia a anekdota, nie nameraná adopčná štúdia. Zdroj: https://www.youtube.com/watch?v=AVcItaCiGpk

**Slovenský kanál Vedátor skúmal tvrdenia okolo P versus NP.** Jeho opis spája stránku agenta s písaním Scotta Aaronsona, ale neuvádza záver videa. Aaronson povedal, že dôkaz môže byť blízko, pričom zdôrazňuje, že o ňom netvrdí, že existuje, a že detaily zostávajú nekontrolované. Zdroj: https://www.youtube.com/watch?v=S1MCpI8kHwg

## Stručne

**Poradca Bieleho domu povedal, že ovládanie čipov by mohlo sprísniť, ak by top procesory Nvidia boli potvrdené v Číne.** Kevin Hasset v nedeľu-ukážka poznámka oznámila žiadne nové pravidlo. Jensen Huang má byť v utorok na uzavretých kongresových zasadnutiach a vo štvrtok sa uskutoční verejné vypočutie výboru pre bankovníctvo Senátu; dostupným zdrojom je správa o poznámkach a harmonograme.

 Zdroj: https://asiadaily.org/news/21715/

**Sekundárna analýza pridala štyri prípady pašovania žetónov v USA na 974 miliónov dolárov.** Suma je vlastný súčet stránok z podania Ministerstva spravodlivosti, nie číslo oddelenia; prípady sú od novembra 2025 do októbra 2026 a zahŕňajú jedenásť obvinených osôb a dva vinné dôvody. Zdroj: https://ailately.com/articles/chip-smuggling-route-to-china

**Čína Mobile trénovaný Xing4.1 Preview na 8,192 Huawei Ascend 910C čipy.** Model 285-miliardový parameter aktivuje 17 miliárd parametrov a používa MindSpore plus hybridné sekanie.  Článok registra neobsahuje referenčnú tabuľku, takže jeho najnajlepší model s otvorenou váhou a formulácia nie je nezávisle stanovená.

 Zdroj: https://www.theregister.com/ai-and-ml/2026/11/30/chinese-giants-use-only-local-tech-on-best-open-weight-model-to-date/5313239

**Nvidia robí konečné rozhodnutie o prideľovaní veľkých čipov, podľa The Information.** Viditeľný článok je prvý, hovorí, že tvorcovia serverov ako Dell a Supermicro sa zúčastňujú, ale odhaľuje žiadne čísla alebo metódu. Zdroj: https://www.theinformation.com/articles/unpacking-mystery-getting-chip-allocation-nvidia

## Biznis v skratke

Mercor, ktorý bol nedávno ohodnotený na $ 20 miliárd, plánuje ázijskú kanceláriu a blíži čínskych modelových vývojárov ako školiacich-dáta zákazníkov; telo správy The Information bol paywalled. Zdroj: https://www.theinformation.com/articles/mercor-plans-asia-expansion-demand-ai-training-data-grows

## Čo sledovať

 Ceny uhlíka a argónu sa 1. decembra menia. Jensen Huang je naplánovaný na uzavreté kongresové zasadnutia v utorok a verejné vypočutie senátu vo štvrtok. Rocket povedal zákazníkom, aby svoju prácu exportovali pred 31. decembrom.


