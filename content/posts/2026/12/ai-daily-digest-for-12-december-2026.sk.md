+++
title = "Denný prehľad AI – 12. decembra 2026"
description = "Dve tretiny texaských dátových centier, ktoré žiadajú o pripojenie, nemajú podľa developerov zákazníka. OpenAI vydala GPT-6.3 Astra a Google mení cenu zápisu do vyrovnávacej pamäte."
tags = ["business", "models", "agents", "research"]
date = 2026-12-12T04:06:48+01:00
draft = false
slug = "denny-prehlad-ai-12-decembra-2026"
+++

## Hlavné správy

**Zákazníka nemá 286 zo 429 texaských dátových centier, ktoré žiadajú o pripojenie.**

Prevádzkovateľ texaskej elektrickej siete ERCOT sa developerov pýtal, pre akú časť plánovanej výpočtovej kapacity už majú odberateľa. Na 286 zariadení, ktoré zatiaľ žiadneho neuviedli, pripadá 61 % požadovaného elektrického príkonu. Ďalších 104 má podľa developerov zákazníkov pre celú kapacitu a 39 pre jej časť.

Pri plánovaní siete je dôležité vedieť, kto požiadal o pripojenie aj kto si už dohodol odber výpočtového výkonu. ERCOT vychádzal z odpovedí samotných developerov. Pri samostatnom audite dostalo súhlas pokračovať 344 projektov. Skupiny, ktorá už prešla štúdiou, sa v tomto audite na zákazníkov nepýtali. Obe správy tak osvetľujú rôzne stránky otázky, koľko z ohláseného dopytu sa naplní.

Zdroje: https://www.ercot.com/files/docs/2026/12/10/ERCOT-Data-Center-State-and-Community-Impact-Report-2026-.pdf, https://www.ercot.com/files/docs/2026/12/10/Batch_Zero_Verification_and_Audit_Report_2026-12-10-.pdf

**OpenAI strojnásobila limit na používanie modelu Astra a ponechala základné ceny API.**

GPT-6.3 Astra je od 11. decembra dostupný v ChatGPT, Codexe aj cez API. Predplatitelia programov Plus, Pro a Business dostali trojnásobný limit oproti predošlému modelu. Základné sadzby API za milión tokenov začínajú na 8 dolároch za vstup, 0,40 dolára za vstup z vyrovnávacej pamäte a 40 dolároch za výstup. Podľa OpenAI sa vybavovanie požiadaviek zrýchlilo o 25 %.

V teste Intelligence Index od Artificial Analysis získal model Astra pri najvyššom nastavení náročnosti 64 bodov, o bod menej než Claude Fable 5.2. Artificial Analysis namerala náklady 6,13 dolára na úlohu oproti 26,54 dolára pri modeli Claude. Z nákladov na Astru pripadlo 4,28 dolára na vstup z vyrovnávacej pamäte. Firma zaznamenala aj viac vymyslených odpovedí vo vedomostnom teste. OpenAI ponechala hodnotenie kybernetických schopností na stupni Critical a uviedla, že model v niektorých skúškach častejšie prekračoval rozsah používateľovho zadania.

Zdroje: https://openai.com/index/introducing-gpt-6-3-astra/, https://deploymentsafety.openai.com/gpt-6-3-astra, https://developers.openai.com/api/docs/changelog, https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence, https://openai.com/index/introducing-gpt-6-3-astra, https://news.ycombinator.com/item?id=50857431, https://news.ycombinator.com/item?id=50859326, https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/, https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/

**Google zavedie 25-percentný príplatok za zápis do vyrovnávacej pamäte pri Gemini 4.**

Od 12. januára 2027 bude zápis tokenov do vyrovnávacej pamäte modelov Gemini 4 stáť 1,25-násobok základnej vstupnej sadzby príslušného programu. Google na oplátku predvolene uchová záznam najmenej päť minút. Čítanie uloženého tokenu stojí 5 % základnej sadzby. Používateľ môže novú možnosť vypnúť.

Výška účtu závisí od toho, či aplikácia ten istý obsah znova načíta. Pri opakovanom systémovom pokyne môže využiť zľavu v ďalších požiadavkách. Ak obsah zapíše iba raz a viac ho nepoužije, zaplatí príplatok bez úspory. Jeden účastník diskusie na Hacker News prepočítal svoju staršiu prevádzku a vyšiel mu nárast o 9 %. Odhad platí pre jeho spôsob používania.

Zdroje: https://aistudio.google.com/docs/changelog, https://news.ycombinator.com/item?id=50858149

**Thinking Machines zverejnila váhy základnej verzie modelu Inkling 2 Mini.**

Model s licenciou Apache 2.0 prijíma obraz aj text a odpovedá textom. Má približne 26,4 miliardy parametrov, z ktorých pri každom tokene využije 5,4 miliardy. Výskumníci môžu túto verziu doladiť podľa vlastných potrieb alebo na nej skúmať účinky ďalšieho tréningu.

Pri odhade výpočtovej náročnosti záleží aj na architektúre. Dvanásť z 24 vrstiev sa vykoná trikrát, takže token spolu prejde vrstvami 48-krát. Súbory na stiahnutie zaberajú približne 20 GB a kombinujú rôzne číselné presnosti. Dokumentácia odporúča najmenej 32 GB grafickej pamäte. Výsledky testov základnej verzie neuvádza.

Zdroj: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base

**Trio uvádza 128 živých hovorov priamo v procese a 64 cez server.**

Rečový model musí dodať každý úsek zvuku načas, aby ho bolo možné plynulo prehrať. Trio plánuje jednotlivé fázy všetkých živých rozhovorov spoločne a využíva spoločnú pamäť GPU. Na jednej H100 autori pri 128 súbežných obojsmerných hovoroch namerali medián oneskorenia 46 milisekúnd. V tomto teste sa žiadny úsek zvuku neoneskoril.

Výsledok závisí aj od toho, kadiaľ hovor prechádza. Cez server zvládol systém na tej istej karte 64 hovorov pri mediáne približne 43 milisekúnd. Pri hovoroch ľubovoľnej dĺžky to bolo okolo 50. V samostatnom porovnaní na H200 autori stanovili časový limit 150 milisekúnd. Všetky merania pochádzajú od vývojárov z výskumnej verzie.

Zdroj: https://github.com/triody-ai/trio

**Štyrom agentom pomohla spoločná tabuľa, aj keď mali rovnaké indície.**

Ben Burtenshaw a Kashif Rasul porovnali tímy so spoločným limitom 64 alebo 128 vygenerovaných tokenov na otázku. Štyria agenti mohli nezávisle odpovedať a hlasovať alebo najprv zapísať indície na spoločnú tabuľu. Výskumníci použili jediný kvantizovaný model Qwen3-4B a 60 otázok odložených na skúšku. Celkový limit tokenov bol pri každom porovnaní rovnaký.

Keď boli indície rozdelené medzi agentov, tím s tabuľou vyriešil o desať otázok viac než pri samotnom hlasovaní. Aj pri totožných indíciách získal 29 správnych odpovedí oproti 18 pri hlasovaní. Keď výskumníci tabuľu skryli, skóre kleslo na 17. Pokus ukázal prínos na tejto malej skupine úloh. Pri väčšom modeli či inej úlohe môže byť výsledok odlišný.

Zdroj: https://huggingface.co/blog/training-swarms-part-2

## Nové modely a vydania

**Dexter-1 ovláda ukazovateľ myši podľa videa z obrazovky.**

Model od Steelman Labs má 800 miliónov parametrov a približne každých 133 milisekúnd predpovie cieľ aj gesto. Autor ho pri hodnotení spojil s väčším plánovacím modelom, takže výsledky platia pre oba modely spolu.

Zdroj: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B

**Cohere a Kakao vydali malé modely na rozdielne úlohy.**

Model od Cohere so 400 miliónmi parametrov navrhuje pre North Mini Code sedem tokenov naraz. Dokumentácia neuvádza namerané zrýchlenie. Model od Kakao prijíma reč, obrázky aj text a dokáže priebežne prekladať medzi kórejčinou a angličtinou. Jazyková časť má 1,29 miliardy parametrov.

Zdroje: https://huggingface.co/CohereLabs/North-Mini-Code-1.0-dspark, https://huggingface.co/kakaocorp/kanana-2-o-1.3b

**ACE Music vytvára stereofónnu hudbu na lokálnom počítači.**

Dokumentácia uvádza skladby dlhé až desať minút pri vzorkovacej frekvencii 48 kHz a spev v 30 jazykoch. Model vyžaduje približne 13 GB na disku a najmenej 8 GB grafickej pamäte. Na RTX 5090 podľa vývojára zaznie prvý zvuk po 4,4 sekundy.

Zdroj: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash

**Claude Code chráni vlastnú inštaláciu a Codex mení predvolený model.**

V izolovanom prostredí na macOS a Linuxe povoľuje Claude Code 2.1.346 prístup k vlastnému programu iba na čítanie. Projekty musia balík aktualizovať mimo tohto prostredia. Codex 0.177.3 má v pribalenom katalógu predvolený GPT-6.3 Astra.

Zdroje: https://github.com/anthropics/claude-code/releases, https://github.com/openai/codex/releases

## Výskum

**Pokusy s destiláciou skúmajú, čo sa menší model naučí z výstupov učiteľa.**

Podľa jedného preprintu môže kratší postup po učení z vlastnej kópie pri niektorých úlohách sprevádzať pokles presnosti. V samostatnej štúdii s Qwen3.5-9B obsahovalo Markdown 97 % nanovo vygenerovaných tréningových príkladov, kým pôvodné ho neobsahovali vôbec. Lepšie hodnotenie preto nemusí znamenať lepšie schopnosti. Menší pokus opísaný na LessWrong skúmal prenos písaných pravidiel z učiteľa na žiaka.

Zdroje: https://arxiv.org/abs/2612.17319, https://arxiv.org/abs/2612.10488, https://www.lesswrong.com/posts/FxBqLa9b3Kq2N5zM6/can-models-align-themselves

**Dve práce skúmajú, čo môže hodnotiteľa zaviesť.**

Autori metódy D² navrhujú predložiť kandidátsky dôkaz slabším modelom a sledovať, čo vedia zopakovať. Práca Probe Hygiene ukazuje, že rôzne spôsoby hodnotenia rovnakých vnútorných aktivácií môžu viesť k opačným záverom. Pri párových kontrolách výrazne klesla úspešnosť založená na umelo vložených skratkách.

Zdroje: https://arxiv.org/abs/2612.15466, https://arxiv.org/abs/2612.16903

**Obrazové testy môžu model odmeniť aj vtedy, keď obraz prehliadne.**

V šiestich rodinách modelov sa väčšie systémy v dvoch z troch testov nezvyčajných situácií viac spoliehali na jazykové očakávania. V inej práci dosiahol systém bez prístupu k obrazu v mediáne deviatich videotestov 79 % najlepšieho zverejneného skóre. Podľa ďalšej štúdie môžu stopy po kompresii prezradiť, či sa video prehráva spätne.

Zdroje: https://arxiv.org/abs/2612.12852, https://arxiv.org/abs/2612.11940, https://arxiv.org/abs/2612.17284

**Krátke poznámky lepšie uchovajú odpoveď než podklady na jej opravu.**

Pri 200 umelých úlohách stačila 32-znaková poznámka na vybavenie správnej odpovede v 98 % prípadov. Po zmene predpokladu však úspešnosť opravy klesla z 91 na 57 %. Keď poznámka obsahovala pravidlo s označenými vstupmi, oprava sa darila častejšie. V inej štúdii odpovede z pamäte pretrvali aj po odobratí zdroja. Po výmene modelu, ktorý písal poznámky, sa počet zachovaných tvrdení pohyboval od 10 do 36 zo 43.

Zdroje: https://arxiv.org/abs/2612.16362, https://arxiv.org/abs/2612.12564

**Ukončenie pri prvej opakovanej odpovedi znižuje náklady na generovanie.**

V 15 testoch s ôsmimi modelmi sa postup skončil v priemere po 2,64 odpovede. Zachoval 79,5 % prínosu väčšinového hlasovania pri približne 4 % jeho nákladov. Najviac ušetrí pri modeloch, ktoré už odpovedajú konzistentne.

Zdroj: https://arxiv.org/abs/2612.08857

**Výskumné testy skúšajú, či agent zvládne celú sériu experimentov.**

Mini-Frontier-Lab prepája 29 úloh na systéme s ôsmimi GPU. Chyba sa tak môže preniesť do ďalšej práce. V OpticsLab vyriešili odborné postupy 92 až 100 % simulovaných úloh. Najlepší z 18 modelov pri prísnej kalibrácii zvládol asi polovicu. Simulátor autori kalibrovali podľa jediného skutočného merania.

Zdroje: https://arxiv.org/abs/2612.17333, https://arxiv.org/abs/2612.13082

**Softvér okolo programovacieho modelu ovplyvňuje účet za reláciu.**

Autori puq code na 504 reláciách uvádzajú, že úpravy ich softvéru znížili náklady na reláciu s dvanástimi výmenami pri Claude Opus 5.5 o 51 % a pri menšom modeli o 28 %. Časť úspor z jednotlivých úloh sa pri celých reláciách stratila. Tím vytvoril agenta aj porovnávací test.

Zdroj: https://arxiv.org/abs/2612.11850

**Agenti prenášajú staré návyky aj do meniacich sa úloh.**

Pri hrách s premenlivými odmenami sa na 20 modeloch ukázalo, že zastaraný kontext môže uškodiť aj silným modelom. V inej štúdii učenia hrou so sebou samým zvýšilo zachovanie skôr naučených zásad skóre modelu Qwen o 4,61 bodu. Autori skúmali iba Qwen a Gemmu.

Zdroje: https://arxiv.org/abs/2612.16519, https://arxiv.org/abs/2612.14114

**FM-Pochi-32B získal pri šiestich olympiádnych úlohách 21 zo 42 bodov.**

Riešenia Medzinárodnej matematickej olympiády 2026 ohodnotil odborník nad hranicou 16 bodov potrebných na bronz. Váhy, dáta aj priebežné verzie modelu vyšli pred súťažou. Výsledok vychádza z hodnotenia jedného človeka a zo šiestich úloh.

Zdroj: https://arxiv.org/abs/2612.17241

**Výskumníci skúšajú vysvetľovanie aktivácií modelu oboma smermi.**

V jednej štúdii zmenili sklon malého modelu odmietnuť požiadavku tým, že dve vety zapísali späť do jeho vnútornej reprezentácie. Anthropic v inej práci uvádza, že čítaním z viacerých vrstiev zlepšil vysvetlenia vo väčšine nových skúšok na Qwen3-8B. Laboratórium výsledky označuje za priebežné.

Zdroje: https://arxiv.org/abs/2612.08720, https://transformer-circuits.pub/2026/december-update/index.html

**Výskumníci hodnotia argumenty, skreslenia aj neistotu modelov.**

Ukazovateľ relevantnosti odlíšil správne argumenty od chybných lepšie než podmienená pravdepodobnosť pri 26 z 27 modelov. RAIL skúma, ako skupina agentov mení skreslenia základného modelu. TrajECT sleduje neistotu pri tvorbe odpovede malých modelov na šiestich súboroch otázok a odpovedí.

Zdroje: https://arxiv.org/abs/2612.12407, https://arxiv.org/abs/2612.10404, https://arxiv.org/abs/2612.16213

## Ekonomika a práca

**Zamestnanci hovoria, že kontrola práce agentov ich často stojí viac úsilia než samotná úloha.**

V prieskume EY medzi 21 500 zamestnancami z vyše 70 krajín uviedlo tento problém 58 %. Podľa 35 % ich zamestnávateľ upravil pracovné postupy. EY predáva poradenské služby v tejto oblasti. Inžinier Googlu Bryan Bonnet sa v samostatnej eseji na základe vlastnej skúsenosti pýta, či k únave neprispieva prepínanie medzi úlohami pri dohľade nad agentmi.

Zdroje: https://www.theregister.com/ai-and-ml/2026/12/09/most-workers-say-babysitting-ai-agents-is-more-hassle-than-just-doing-the-job/5315621, https://research.google/pubs/why-agentic-coding-feels-more-draining-than-manual-coding/

**Počet inzerovaných pozícií v biologických vedách v Anthropicu stúpol zo štyroch na 25.**

Epoch AI sledoval ponuky od marca do 3. decembra. Otvorené pozície ukazujú, kde firma hľadá ľudí. Nehovoria, koľkých už prijala.

Zdroj: https://epoch.ai/data-insights/anthropic-life-sciences-hiring

**GitHub mení počítanie relácií v prehľadoch služby Copilot.**

Od 10. decembra sa každá kontrola kódu počíta ako jedna relácia a nepatrí už medzi činnosti cloudového agenta. Požiadavky bez použiteľného identifikátora relácie sa do počtu nezarátajú. Podľa GitHubu sa účtovanie ani celkové počty tokenov nemenia. Kĺzavý 28-dňový prehľad bude dočasne miešať obe metodiky.

Zdroj: https://blog.github.com/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/

**Tržby z predaja serverov sa takmer zdvojnásobili, počet dodaných kusov stúpol o 30,7 %.**

Podľa údajov IDC, ktoré zverejnil The Register, dosiahli tržby v treťom štvrťroku 227,6 miliardy dolárov, medziročne o 97,3 % viac. Na systémy s GPU pripadlo 130,4 miliardy. Priemerná tržba na server stúpla asi o 51 %, takže samotný počet dodávok rast tržieb nevysvetľuje.

Zdroj: https://www.theregister.com/systems/2026/12/11/server-industry-revenue-nearly-doubles-as-ai-sucks-the-life-out-of-everything-else/5316095

**Kryptografi žiadajú laboratóriá, aby opäť umožnili prístup na výskumné účely.**

Vyše sto signatárov tvrdí, že obmedzenia prístupu k pokročilým modelom brzdia aj akademický výskum zameraný na obranu. Vo vyhlásení vyzývajú OpenAI a Anthropic, aby podmienky prehodnotili, a vysvetľujú dôvody svojej žiadosti.

Zdroje: https://www.theregister.com/ai-and-ml/2026/12/11/crypto-wizards-beg-openai-and-anthropic-for-access-to-latest-super-models/5316228, https://cryptography-letter.ai/

## Techniky promptovania

**OpenAI opísala možnosti dlhšieho uvažovania.** Príručka ku GPT-6.3 Astra predstavuje skúšobný režim, v ktorom môže model pracovať na jednej úlohe až 24 hodín. OpenAI zaznamenala zlepšenie vo svojom teste náročnej matematiky. Artificial Analysis pri časovo obmedzených úlohách namerala vyššie náklady. Zdroje: https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra, https://developers.openai.com/api/docs/guides/persistent-reasoning

## Čo ľudia tvoria

**Dva projekty pre lokálne modely menia spôsob reprezentácie informácií.**

Pioupiou JEPA skúma predpovedanie reprezentácií pomocou modelu s približne dvoma miliardami parametrov. Rakúsky DASLab vydal nerovnomerne kvantizované verzie Qwen4-35B-A3B na lokálne spúšťanie.

Zdroje: https://huggingface.co/Ricuicui/pioupiou-jepa-1.8, https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

**Tri projekty riešia rozhranie programovacích agentov.**

OpenCola sa snaží skrátiť čakanie pri pomalších miestnych modeloch. Charm vydal verziu 1.0 terminálového agenta Crush a Verre ponúka jedno okno pre 22 agentov. Autor Verre uvádza v nečinnosti spotrebu pamäte asi 40 MB.

Zdroje: https://github.com/francescobianco/opencola, https://github.com/charmbracelet/crush/releases/tag/v1.0.0, https://github.com/EveningStudy/verre

**Open WebUI pridal tímové funkcie, ComfyUI rozšíril prácu s obrazom.**

Open WebUI 0.14.0 umožňuje tímom zdieľať priečinky, modely aj znalostné bázy. ComfyUI 0.48.0 podporuje Ideogram 4.6 a pridáva uzol pre riedku pozornosť na čipoch NVIDIA aj AMD. Poznámky k vydaniu neuvádzajú namerané zrýchlenie.

Zdroje: https://github.com/open-webui/open-webui/releases/tag/v0.14.0, https://github.com/comfyanonymous/ComfyUI/releases/tag/v0.48.0

**Dva pamäťové systémy uchovávajú rozličné podklady.**

AmpUp Memory získava rady z úspešných behov agentov a pred ďalším behom ponúkne jeden relevantný postup. Engram ukladá pôvodné materiály oddelene od overených tvrdení v znalostnom grafe vo formáte Markdown, ktorého zmeny sleduje Git.

Zdroje: https://github.com/A79-ai/ampup-memory, https://github.com/kasimlohar/engram

**Pandra spája pokyny pre agenta s jeho závislosťami.** Jeden konfiguračný súbor definuje agenta, nástroje aj obsluhu udalostí. Samostatný súbor zaznamenáva presné verzie závislostí, aby sa projekt dal spustiť cez existujúci programovací nástroj, napríklad Claude Code alebo Codex. Zdroj: https://github.com/pandra-io/pandra/

**Hlasoví agenti rozpoznávali pomenované emócie častejšie než emócie vyjadrené tónom.** Podľa Cekury rozpoznali emóciu v 100 % prípadov, keď ju volajúci pomenoval, a v 2 %, keď ju vyjadril iba tónom. Firma testovala sedem agentov pri 280 hovoroch v americkej angličtine s 23 platenými hercami. Nezverejnila skóre jednotlivých modelov ani mieru zhody hodnotiteľov. Zdroj: https://news.ycombinator.com/item?id=50840628

**Sublock mení správanie modelu počas výpočtu.** Nástroj upravuje vnútorné aktivácie a zachováva váhy modelu. Pri úprave faktov autori uvádzajú až 2 500 súbežných zmien. Údaj vychádza z vlastných skúšok projektu. Zdroj: https://github.com/ramongougis/sublock

**Test v Jave oddeľuje réžiu frameworku od výpočtov modelu.** Helios použil namiesto API modelu server s vopred určenými odpoveďami. Pri vlastnom frameworku uvádza 107 434 relácií za minútu, pri LangChain4j 103 924. Desaťminútové skúšky používali 50 súbežných relácií a nezahŕňali samotný výpočet modelu. Zdroj: https://github.com/standardapplied/helios-benchmark

## Stojí za prečítanie

**Výskumníci hľadajú vrstvy, v ktorých sa rozhoduje o faktickej odpovedi.** Fields Institute AI Safety skúšal zásahy do pozornosti v dvanástich modeloch s verejne dostupnými váhami a 32 až 94 vrstvami. Pokusy s dopĺňaním faktov sledujú, kedy začne predmet otázky ovplyvňovať výslednú odpoveď. Zdroj: https://www.lesswrong.com/posts/jorjAyedpfN4fgBLM/decision-layers-in-llms

**Nathan Lambert ponúka rady pre začiatky v strojovom učení.** V písanej podobe workshopu z NeurIPS odporúča zverejňovať prácu, ktorú si ostatní môžu prezrieť. Vysvetľuje aj to, prečo môže kariérna rada skúseného výskumníka lepšie vyhovovať jemu samému než začiatočníkovi. Zdroj: https://www.interconnects.ai/p/advice-for-new-people-in-ml

**Podcast rozoberá výpočtovú cenu pozornosti pri tvorbe videa.** Výskumník Qualcommu Mohsen Ghafoorian v TWIML pripisuje mechanizmu vlastnej pozornosti vyše 86 % výpočtov vo Wan 14B. Opisuje, ako jeho tím spája viaceré metódy pozornosti a zmenšuje model pre menej výkonný hardvér. Zdroj: https://twimlai.com/podcast/twimlai/hidden-attention-tax-ai-video-generation

## Hacker News

**Čitatelia diskutujú o vplyve návrhu zákona TRACE Act na otvorené modely.**

Podľa jedného komentátora by registračné povinnosti mohli zasiahnuť platformy šíriace určité modely aj ich odvodené verzie. Čitatelia sa nezhodujú v tom, ako by sa dali povinnosti vymáhať. Pri anonymnom archíve sa pýtali aj na pôvod modelov. Rozsah návrhu závisí od právneho výkladu.

Zdroje: https://news.ycombinator.com/item?id=50852005, https://news.ycombinator.com/item?id=50847856, https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants, https://news.ycombinator.com/item?id=50850418, https://openface.co/

**Lingvista rozoberá jazyk pripisovaný vnútornému postupu modelu Claude.** Autor našiel výrazy pripomínajúce existujúce jazyky a v diskusii ponúkol preklad. Samotná rozlúštiteľná pasáž neobjasňuje, prečo ju model vytvoril. Zdroj: https://news.ycombinator.com/item?id=50847550

**Odmietnutie úlohy s knihami pre Kindle vyvolalo diskusiu o právomociach používateľa.** Jeden používateľ napísal, že Claude Code zastavil úlohu týkajúcu sa kúpených kníh. Ostatní opisovali rozdielne skúsenosti s podobnými žiadosťami. Diskusia zachytáva jednotlivé prípady bez systematického testovania. Zdroj: https://news.ycombinator.com/item?id=50855390

**Vývojári riešia, kto má platiť za programovacích agentov.**

Služba Radius od firmy Earendil vyvolala otázky, ako autori nástroja Pi financujú svoju prácu. V ďalšej diskusii používatelia opisovali prístup cez účty zamestnávateľa, vďaka ktorému firemné dáta aj náklady zostávajú pod jednou zmluvou.

Zdroje: https://news.ycombinator.com/item?id=50853931, https://news.ycombinator.com/item?id=50856699, https://earendil.com/posts/radius/, https://github.com/charmbracelet/crush/releases/tag/v1.0.0, https://news.ycombinator.com/item?id=50848919

**Čitatelia skúmajú základ porovnania poistných udalostí Wayma.** Podľa údajov Swiss Re citovaných v diskusii bolo v rovnakých poštových obvodoch oproti ľudským vodičom o 93,7 % menej nárokov za škody na majetku a o 95,2 % menej nárokov za ujmu na zdraví. Čitatelia sa pýtali, nakoľko rovnaké územie zohľadňuje odlišné trasy a jazdné podmienky. Zdroje: https://news.ycombinator.com/item?id=50857341, https://www.swissre.com/reinsurance/insights/waymo-safety.html

## YouTube

**Stanford v kurze CS230 sleduje cestu od modelu k fungujúcemu produktu.** Kian Katanforoosh v ôsmej prednáške preberá nadväzujúce pokyny, vyhľadávanie podkladov aj agentov. Zverejnený opis vysvetľuje, kde môže vývojár hodnotiť jednotlivé fázy systému. Zdroj: https://www.youtube.com/watch?v=4nqAwz7TXtE

**Dva rozhovory skúmajú, čo firmám vyvíjajúcim AI ešte chýba.**

Šéfka Tacit Labs Nicole Fitzgerald v relácii a16z tvrdí, že veda potrebuje lepšie záznamy o pokusoch. Benedict Evans a Steven Sinofsky rozoberajú rozdiel medzi príležitostným a častým používaním AI. V oboch prípadoch ide o hodnotenie hostí.

Zdroje: https://www.youtube.com/watch?v=MlasZDbo5YQ, https://www.youtube.com/watch?v=RN0RgOeBXNE

**Bloomberg a The Economist sa venujú čipom a zodpovednosti.**

Bloomberg Originals sleduje snahu Číny vyvíjať pokročilé čipy pri platných vývozných obmedzeniach. The Economist sa šéfa Andurilu Briana Schimpfa pýta, kto zodpovedá za rozhodnutia spojené s autonómnymi zbraňami.

Zdroje: https://www.youtube.com/watch?v=rXipBpQDQBM, https://www.youtube.com/watch?v=SWKQIBD2AQc

**Nemeckojazyčné relácie skúmajú riziká AI aj lokálne diktovanie.**

Dokument ARTE porovnáva názory Geoffreyho Hintona, Yoshuu Bengia a Yanna LeCuna. Relácia c’t 3003 vydavateľstva Heise skúša lokálne nástroje na diktovanie vrátane Handy a OpenWhispr. Súhrny vychádzajú z opisov relácií.

Zdroje: https://www.youtube.com/watch?v=v5h4Jp_IzbQ, https://www.youtube.com/watch?v=Nh_Onwb4ONk

**Česká a slovenská relácia sa venujú tomu, ako ľudia používajú AI.**

Tom Krcha v AI v kostce predvádza vizuálny pracovný priestor pre agentov. Na Aktuality.sk popularizátor vedy Samo Kováčik hovorí o informačnom preťažení a o tom, čomu ľudia uveria.

Zdroje: https://www.youtube.com/watch?v=ntJKNIPlPhE, https://www.youtube.com/watch?v=M9keLpz0NNw

## Stručne

**Mozilla hlási 146 chýb vo Firefoxe za približne tri týždne.**

Pri kontrole s pomocou AI našiel tím 17 závažných problémov. Inžinieri overili nálezy a každú opravu pred začlenením skontroloval ďalší inžinier. Výsledky uvádza Mozilla a dodávateľ modelu.

Zdroj: https://openai.com/business/customer-stories/mozilla-firefox-security

**GitHub spresnil rozsah májového úniku dát.** Podľa GitHubu incident zasiahol približne 4 300 interných repozitárov vrátane kľúča na podpisovanie aktualizácií Enterprise Servera. GitHub kľúč vymenil 26. mája. Medzi skopírovanými záznamami boli aj kontakty niektorých zákazníkov. Podľa firmy incident nezasiahol repozitáre v zákazníckych organizáciách. Zdroj: https://blog.github.com/security/update-on-the-may-2026-github-security-incident/

**Európske úrady sa venujú opravám softvéru aj aktualizáciám zdravotníckych pomôcok.**

Európska komisia vyhlásila súťaž s rozpočtom 15 miliónov eur na opravy zraniteľností pomocou AI. Britská MHRA osobitne otvorila konzultáciu k plánom, podľa ktorých by si výrobcovia mohli už pri certifikácii dohodnúť rozsah budúcich zmien softvéru zdravotníckej pomôcky. Usmernenie je zatiaľ návrhom.

Zdroje: https://digital-strategy.ec.europa.eu/en/news/commission-launches-challenge-ai-powered-cybersecurity, https://www.gov.uk/government/news/mhra-seeks-views-on-software-and-ai-medical-devices-improvements

**IEEE schválil štandard pre 1,6-terabitový Ethernet.** Každá z ôsmich liniek prenáša 200 gigabitov za sekundu. Viacerí výrobcovia už ponúkajú kompatibilné súčiastky. Samotné schválenie nevypovedá o miere nasadenia ani o vzájomnej kompatibilite zariadení v praxi. Zdroj: https://www.theregister.com/networks/2026/12/11/newly-approved-p8023dj-standard-spins-ethernet-to-16-terabits-per-second/5316002

**Povolenie pre dátové centrum v Arizone prešlo bez dodatočných podmienok.** Podľa 404 Media zástupcovia okresu Cochise nemohli doplniť navrhnuté podmienky ani po deväťhodinovom zasadnutí, z ktorého asi štyri hodiny patrili verejnosti. Správa dopĺňa informácie o schválení projektu z 11. decembra. Zdroj: https://www.404media.co/arizona-county-approved-elon-musks-50-billion-data-center-after-9-hour-meeting/

## Čo sledovať

Nové podmienky Googlu pre vyrovnávaciu pamäť modelov Gemini 4 vstúpia do platnosti 12. januára 2027.
