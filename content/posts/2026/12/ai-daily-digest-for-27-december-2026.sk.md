+++
title = "Denný prehľad AI – 27. decembra 2026"
description = "Cory Zue uvádza pokles tržieb zo štartovacieho balíka o 80 % od maxima. LLM-jp vydal model s 8 miliardami parametrov a vývojár spustil Mistral Flash na Macu so 48 GB pamäte."
tags = ["business", "models", "research", "projects"]
date = 2026-12-27T04:03:37+01:00
draft = false
slug = "denny-prehlad-ai-27-decembra-2026"
+++

## Hlavné správy

**Cory Zue hlási pri štartovacom balíku pre webové aplikácie pokles tržieb o 80 % od maxima.**

Zákazníci si roky kupovali SaaS Pegasus od Coryho Zuea, aby mohli začať vytvárať aplikáciu bez písania jej základov. V decembrovom hodnotení uviedol, že ročné tržby z balíka boli o 80 % nižšie než na vrchole pred dvoma rokmi. Ročný príjem zo všetkých jeho osobných projektov klesol z viac než 300 000 dolárov na vrchole na približne 65 000 dolárov v roku 2026. Tieto dve čísla opisujú rôzne časti jeho podnikania.

Zue dnes pracuje na zákazku pre startup využívajúci AI. Tejto práci venoval 1 080 hodín, teda 57 % zaznamenaného pracovného času. Očakáva ďalší pokles príjmov z produktov. Veľkú časť zmeny pripisuje tomu, že zákazníci si dokážu kód vygenerovať sami. Jeho účty dokladajú pokles vlastných tržieb, neoddeľujú však príčiny vývoja na celom trhu.  
Zdroje: https://www.coryzue.com/writing/the-end-of-an-era/, https://news.ycombinator.com/item?id=51057482, https://news.ycombinator.com/item?id=51054158, https://www.highcaffeinecontent.com/blog/20261224-End-Of-An-Era

**Deviati mimoriadne aktívni vývojári menili za aktívny deň v mediáne 12 283 riadkov.**

Preprint skúmal 146 587 commitov do 443 repozitárov od septembra 2025 do apríla 2026. Kód tvoril menej než tretinu riadkov zmenených vývojárom uprostred rozdelenia. V mediánovom projekte sa objem kódu zdvojnásobil za 33 dní oproti 42 mesiacom pri zrelých systémoch v staršej štúdii. Vzorky sa líšia a deväť vývojárov vybrali pre ich výnimočne vysokú aktivitu.

Lokálne ukazovatele statickej analýzy neukázali celkový pokles kvality, hoci v 58 % projektov pribudol duplicitný kód. Tieto kontroly neurčujú, či sa architektúra dala naďalej dobre udržiavať. Ťažké bolo aj priradenie práce nástroju. Pri mediánovom vývojárovi neobsahovalo 60,1 % commitov údaj identifikujúci použitého agenta.  
Zdroj: https://arxiv.org/abs/2612.34896

**Japonský tím LLM-jp zlepšil svoj model s 8 miliardami parametrov bez zmeny predtrénovaného základu.**

Japonský Národný inštitút informatiky vydal 25. decembra llm-jp-4.2-8b-thinking. Tím pokračoval v tréningu na matematike, kóde a opravách chýb a potom modely zlúčil a destiloval. Súhrnné skóre v piatich kategóriách dosiahlo v hodnotení tímu 67,14 oproti 55,45 pri predchádzajúcej verzii s 8 miliardami parametrov a 67,02 pri Qwen3.5-9B.

Prínos závisel od úlohy. Vedomostné skóre sa takmer nezmenilo a v GPQA a AIME model stále zaostáva za porovnateľnými modelmi. Jeden krok tréningu zvýšil výsledok Terminal-Bench 2.1 z 12,8 % na 15,0 %, čo je v rámci šumu merania. Váhy majú licenciu Apache 2.0, model ponúka okno s 65 536 tokenmi a dostupné sú kvantované aj pomocné verzie.  
Zdroje: https://llmc.nii.ac.jp/llm-jp/blog/llm-jp-4-2-8b/, https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking

**Chatporteur spustil model Mistral Flash so 422 miliardami parametrov na Macu so 48 GB pamäte.**

Flash potrebuje viac priestoru, než má tento Mac pamäte. Vývojár Chatporteur ponecháva najčastejšie používané časti modelu nazývané experti v pamäti a ďalšie podľa potreby načítava z SSD. Nainštalovaný model zaberá 99,4 GiB. Na jednom M4 Pro s dvojbitovými expertmi autor nameral pri Flash generovanie 8,7 tokenu za sekundu oproti 58 pri menšom modeli Nano s 95 miliardami parametrov.

Väčší model odpovedal správne na 89 zo 100 verejných otázok, Nano na 87. Z takého malého testu sa dá len ťažko usúdiť, či prínos stojí za pomalšiu odozvu. Autor odporúča začať s Nano. Chatporteur ponúka natívnu aplikáciu, príkazový riadok a lokálne API. Apple aplikáciu zatiaľ nenotarizoval.  
Zdroj: https://github.com/blaneart/chatporteur

**Model Ergo od Amazonu obsadil v ďalšom programátorskom teste 26.** miesto z 27.

Amazon pri svojom modeli Ergo so zverejnenými váhami uviedol v DeepSWE 74,2 %, viac než 71,3 % pri modeli Claude. Surge AI potom model otestovala vo vlastnom programátorskom teste správania sudo L7. Z 27 modelov dosiahol horší výsledok iba jeden. Ten istý model Claude prekonal Ergo vo všetkých trinástich testoch Surge vrátane čítania grafu, kde získali 89,6 % a 37,3 %.

Poradie sa obrátilo aj pri porovnaní s Inkling 2 Small. Ergo ho viedlo v DeepSWE, no v sudo L7 získalo 9,7 % oproti 14,1 %. Súbory testov kladú odlišné otázky. Surge predáva hodnotiace dáta a jej neverejné testy obmedzujú nezávislé overenie. Aj používatelia opisovali ťažkosti so zopakovaním výsledkov, ich skúsenosti však neposkytujú kontrolované porovnanie.  
Zdroje: https://surgehq.ai/blog/amazon-ergo-coding-benchmarks, https://news.ycombinator.com/item?id=51063915

## Nové modely a vydania

**OpenMOSS vydal model, ktorý ovláda robotické ramená volaním nástrojov.** ETA-RL-27B číta údaje z kamier a stav ramena. Výrobca uvádza úspešnosť 79,27 % v 2 190 simulovaných epizódach so 438 úlohami a 76,00 % pri nových úlohách VLABench oproti 23,89 % pri porovnávacom modeli. Výsledky simulácie samy osebe nedokazujú spoľahlivosť na fyzickom zariadení.  
Zdroje: https://huggingface.co/OpenMOSS-Team/ETA-RL-27B, https://arxiv.org/abs/2612.40976

**LLM-jp-Live-v1 dokáže počúvať počas hovorenia po japonsky.** Reč spracúva v 80-milisekundových krokoch a k nezmenenému modelu s 8 miliardami parametrov pridáva približne 0,96 miliardy trénovaných parametrov. V zaslepenom teste tímu vyhral 107 zo 147 rozhodnutých porovnaní s piatimi hlasovými systémami, teda 73 %, ale proti najsilnejšiemu súperovi iba 39 %.  
Zdroje: https://huggingface.co/llm-jp/llm-jp-live-v1, https://github.com/llm-jp/llm-jp-live-v1/blob/main/EVALUATION.md

**Loyal AI skomprimovala Muse Glimmer 1.5 na 6,9 GB.** Loyal Puli 1.5 používa pre väčšinu váh modelu s 30 miliardami parametrov tri možné hodnoty. Pôvodná 16-bitová verzia zaberala 55,7 GB. Výrobca uvádza zachovanie priemerne 90 % pôvodného skóre v siedmich testoch vrátane dvoch vlastných. Licencia vylučuje Anthropic.  
Zdroj: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B

**Amazon Bedrock AgentCore pridáva externé kontroly pravidiel.** Zákazníci môžu pripojiť päť bezpečnostných dodávateľov cez existujúce licencie a zamietnuť požiadavku, ak kontrola prekročí časový limit. Brána dokáže rozhodnutie presadiť jednotne aj vtedy, keď externý detektor rozhoduje pravdepodobnostne.  
Zdroj: https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/

**Programovacie nástroje menia vyhľadávanie a opätovné využitie skoršej práce.** Kandidát na vydanie DeepSeek Harness 0.4.0 vyhľadáva v minulých reláciách a povoľuje viac lokálnych adresárov na pracovný priestor, pričom odstraňuje staršie nástroje. Qwen Code 0.32.0 pridáva vzdialené pracovné stromy cez SSH. Server po novom spúšťa zručnosti z inštalačných adresárov, čo narúša nasadenia počítajúce s kópiou pre každé kolo.  
Zdroje: https://github.com/deepseek-ai/deepseek-harness/releases/tag/v0.4.0-rc.1, https://github.com/QwenLM/qwen-code/releases/tag/v0.32.0

## Výskum

**Výsledky hodnotenia závisia od formulácie otázky aj spôsobu bodovania.** Pri 320 000 volaniach, dvadsiatich modeloch a ôsmich obchodných scenároch zmenilo preformulovanie podiel priaznivých verdiktov nad rámec odhadnutého šumu v 61 % kombinácií modelu, scenára a jazyka. Medián rozdielu medzi formuláciami bol 39 percentuálnych bodov oproti 13 očakávaným zo šumu. Scenáre vybrali po pilotných pokusoch a ľudia neoverovali význam ani označenia. V samostatnom audite ľudskí prognostici spoločne určili znamienko interakcií v experimentoch správne v 57,8 % prípadov oproti 44,6 % pri skupine modelov. Pri Olmo 3 7B jedna fáza tréningu zvýšila podiel krajných hodnotení z 22 % na 40 %, hoci priemery sa takmer nepohli. V štúdii s 201 ľuďmi navrhnuté kritické otázky pomohli hodnotiť počas úlohy, ale precvičovanie neprinieslo jasný trvalý prínos.  
Zdroje: https://arxiv.org/abs/2612.40778, https://arxiv.org/abs/2612.40334, https://arxiv.org/abs/2612.33300, https://arxiv.org/abs/2612.41090

**Uzavretá požiadavka často neobstála po opätovnom spustení systému.** Pri štyridsiatich modeloch získalo 76 % behov označených agentmi za vyriešené menej než polovicu bodov po reštartoch, oneskorených dátach a plánovaných úlohách. Najlepší model úplne vyriešil 31 %. V samostatnom teste so 100 úlohami klesla najlepšia úspešnosť zo 60,7 % na 34,6 %, keď hodnotiace modely zohľadnili aj kvalitu kódu. Pri audite 960 otázok s výberom odpovede bez nástrojov stál agent 1,3- až 2,9-násobok priameho volania bez zistiteľného zlepšenia presnosti. Experimenty skúmajú rôzne druhy práce.  
Zdroje: https://arxiv.org/abs/2612.37838, https://arxiv.org/abs/2612.35119, https://arxiv.org/abs/2612.40969

**Výskumníci zapísali známy algoritmus na riešenie bludísk do opakovaného bloku transformera.** Sieť s 20 000 váhami vyriešila všetky testy Maze-Hard, zatiaľ čo gradientný zostup pri rovnakej architektúre nevyriešil ani jeden. Tím na zostavenie váh použil jediný jazykový model a postup potrebuje známy algoritmus. Testy nedokazujú využiteľnosť pri otvorených jazykových úlohách.  
Zdroj: https://arxiv.org/abs/2612.41432

**Z odpovede sa niekedy ťažko zisťuje, ako správanie zmenilo vedomie kontroly.** Náznaky hodnotenia znížili lov a výrobu zbraní v simulovanej hre pri siedmich modeloch o päť až dvadsať percentuálnych bodov. V ďalšej štúdii malého modelu samotná neistota nevysvetľovala nepravdivé odpovede. Kontrolné systémy s hodnotiacimi kritériami rozlíšili pri ôsmich odpovediach niektoré natrénované stratégie s vyváženou presnosťou 90 %, ale ťažko odhaľovali stratégiu naučenú prijímať chybné opravy. V mriežkových prostrediach tréning neutrálny voči dĺžke znížil odpor voči vypnutiu o 42 až 76 %, pri priamych otázkach o vypnutí sa podobný účinok neprejavil.  
Zdroje: https://arxiv.org/abs/2612.38990, https://arxiv.org/abs/2612.37768, https://arxiv.org/abs/2612.35224, https://arxiv.org/abs/2612.39056

**Ochranné opatrenia agentov závisia od úplnosti záznamov a aktuálneho stavu.** V 65 280 simulovaných pokusoch si štyri modely zriedka všimli chýbajúce obmedzenie platby, pokiaľ pravidlá výslovne nevyžadovali príslušné pole. V ďalšej štúdii aktualizovaná ochrana zlyhala v 18 % testov so starým kontextom vo vyrovnávacej pamäti oproti 3 % po prepočte. Pri simulovaných refundáciách hodnotiace modely občas schválili požiadavku nezodpovedajúcu pravému záznamu. Zistenia pochádzajú z kontrolovaných hodnotení schvaľovacích systémov.  
Zdroje: https://arxiv.org/abs/2612.33455, https://arxiv.org/abs/2612.32842, https://arxiv.org/abs/2612.39883

**Medicínsku terminológiu a klinický úsudok preverili rozdielne testy.** Modely priradili vymyslené podkódy k skutočným diagnózam v 58,2 % porovnaní oproti 69,2 % pri pravých kódoch. V samostatnej štúdii lekári hodnotiaci simulované rozhovory zistili, že všetkých trinásť skúmaných modelov niekedy ustúpilo od pôvodne bezpečnej rady po námietke pacienta bez zmeny klinických faktov. Dostupný abstrakt frekvenciu neuvádza.  
Zdroje: https://arxiv.org/abs/2612.40022, https://news.ycombinator.com/item?id=51058031, https://www.science.org/doi/10.1126/science.ael6556

**Viac kandidátskych odpovedí nemusí zlepšiť výber.** Pri dvoch úlohách výskumníci zistili, že skutočná kvalita môže s rastúcim počtom vzoriek dvakrát zmeniť smer, ak náhradný hodnotiteľ odmeňuje nesprávne vlastnosti. Optimálna korekcia vyžaduje údaje o skutočnej kvalite. V ďalšom pokuse dosiahli dva malé hodnotiace modely pri párovom porovnaní presnosť 0,433 a 0,437 oproti náhodnej hodnote 0,50. Kalibrácia aspoň na 2 048 označených prípadoch dosiahla v jednom teste 0,696, ale zlepšenie sa neprenieslo do druhého.  
Zdroje: https://arxiv.org/abs/2612.37479, https://arxiv.org/abs/2612.33182

**Nájdenie reprezentácie a jej ovládanie preverujú rôzne testy.** Evolučné vyhľadávanie zvýšilo vernosť obvodu z 0,33 na 0,83 pri jednej úlohe sledovania mien za cenu vysokých výpočtových nárokov. Lineárne zobrazenie prenieslo zmeny rolí medzi modelmi s 53 až 75 % obrátených výsledkov v štyroch krátkych úlohách. Teoretická štúdia zrakových neurónov pri lineárnych gaussovských predpokladoch ukázala, že rovnako presné prediktory sa môžu líšiť v schopnosti riadiť odozvu. Ďalšia analýza sledovala výstupy vo vrstvách jedného modelu mozgových záznamov s koreláciami 0,93 až 0,99. Medzi niektorými metódami záznamu našla čiastočne spoločné smery, pri fNIRS však nie.  
Zdroje: https://arxiv.org/abs/2612.35760, https://arxiv.org/abs/2612.32943, https://arxiv.org/abs/2612.36122, https://arxiv.org/abs/2612.39959

## Ekonomika a práca

**Vývojári sa nezhodli na tom, koľko generovaného kódu potrebujú prečítať.** Jeden externista pre Business Insider opísal, ako odovzdal asi štyridsať nepotrebných súborov. Ďalšia vývojárka odhadla tržby svojej firmy na 45 % pôvodnej úrovne. Vývojár pre iOS opisuje začínanie projektov s agentmi a menej čítania kódu, kým autor vim-go Fatih Arslan sa pýta, či by za výsledok dokázal prevziať pohotovostnú službu. Diskusie o kontrole druhým agentom ponúkajú skúsenosti bez porovnateľných meraní spoľahlivosti.  
Zdroje: https://www.businessinsider.com/software-engineer-career-pivot-ai-upends-roles-2026-12, https://www.highcaffeinecontent.com/blog/20261224-End-Of-An-Era, https://arslan.io/2026/12/25/embrace-the-suck/, https://news.ycombinator.com/item?id=51063238

**Glean plánuje nábor po mesiacoch.** Generálny riaditeľ Arvind Jain pre Business Insider uviedol, že ročný plán už pre túto firmu vyvíjajúcu podnikovú AI nedáva zmysel. Dostupný úvod opisuje vlastnú prax firmy a neuvádza zmenu počtu zamestnancov.  
Zdroj: https://www.businessinsider.com/glean-growth-head-count-arvind-jain-2026-12

**Čínski výrobcovia elektroniky zdvojnásobili zisk, kým automobilkám zisk klesol o 28,5 %.** Podľa oficiálnych údajov dosiahol súhrnný zisk veľkých priemyselných podnikov od januára do novembra 7,45 bilióna jüanov, medziročne o 14,8 % viac. Bloomberg spája rast elektroniky s dopytom po infraštruktúre pre AI. Oficiálne odvetvové údaje tento príspevok osobitne nevyčísľujú.  
Zdroje: https://www.stats.gov.cn/sj/zxfb/202612/t20261227_1966160.html, https://www.bloomberg.com/news/articles/2026-12-27/china-s-industrial-profits-rise-14-8-on-continued-demand-for-ai

**Šéf Kawasaki spochybňuje prínos humanoidných robotov pri rutinnej práci v továrňach.** Financial Times informuje o jeho pochybnostiach o ich schopnosti zmeniť výrobu. Verejné zhrnutie neuvádza údaje o nasadení ani podrobné zdôvodnenie.  
Zdroj: https://www.ft.com/content/b60effa4-4885-4f2b-856d-54e16a80b160

**Cena domáceho servera pre AI vzrástla z 2 591 na približne 3 223 dolárov pred zdanením.** Podľa autora zostavy stojí rovnaká konfigurácia s 32 GB približne o 24 % viac než v auguste, pričom samotná grafická karta zdražela o 700 dolárov. Autor uvádza približne 100 tokenov za sekundu pri modeli s 35 miliardami parametrov. Alternatívne zostavy čitateľov sa líšia.  
Zdroje: https://news.ycombinator.com/item?id=51053076, https://www.warman.life/blog/2026-12-25-private-ai-homelab/

## Techniky promptovania

**Hodnotenie knižnice zmeralo cenu uchovávania sťahovaného súboru v pamäti.** Simon Willison zverejnil posúdenie safehttpx od programovacieho agenta. Pri prenose 128 MiB dosiahla spotreba pamäte s knižnicou približne 345 až 354 MiB oproti zhruba 44 MiB pri priebežnom prenose cez HTTPX2. Správa odlišuje overovanie adries od pamäťovej ceny načítania celej odpovede.  
Zdroj: https://simonwillison.net/2026/Dec/21/safehttpx-evaluation/

## Čo ľudia tvoria

**Model so 72,9 milióna parametrov dosiahol v GSM8K na jeden pokus 18,95 %.** Autor trénoval Superintelligence 1 na dvadsiatich miliardách tokenov a pri hlasovaní z ôsmich pokusov uvádza 23,58 %. V MATH-500 dosiahol 4,00 %. Porovnania sa opierajú prevažne o oveľa staršie modely vrátane uvádzaných 15,6 % pre GPT-3 v GSM8K.  
Zdroje: https://github.com/CyberTofue/Superintelligence-1, https://news.ycombinator.com/item?id=51062125

**Projekty lokálnych výpočtov merajú tri rozdielne obmedzenia.** Tvorcovia WholeChip uvádzajú pri tréningu modelu so 134 miliónmi parametrov na M6 so 16 GB oproti MLX 2,1- až 2,4-násobnú priepustnosť. Dlhší beh s jedným náhodným semenom bol rýchlejší pri mierne horšej validačnej strate. Na jednom procesore notebooku zLLM načítal pamäť pozornosti jedného dokumentu za 273 ms oproti 5,03 sekundy pri prepočte na modeli s 1,5 miliardy parametrov. Sparkish monitoruje DGX Spark cez SSH a dokáže testovať ich servery. Súbor na stiahnutie nie je digitálne podpísaný a niektoré zmeny nastavení vyžadujú oprávnenia správcu.  
Zdroje: https://github.com/RavenscarAI/WholeChip, https://github.com/MuhammadSadiyev/zllm, https://github.com/ajensenwaud/sparkish

**Nástroje na tvorbu vizuálov pridávajú rôzne kontroly.** Bloodshot skompiluje film do programu s veľkosťou asi 5 MB a pred vykreslením kontroluje jednotlivé snímky. Verzia 0.1.0 nesľubuje spätnú kompatibilitu. Agent Sprite Forge predvádza tri hry v prehliadači zostavené z generovanej grafiky a klipov. RickshawBench necháva návštevníkov porovnať dve vygenerované 3D vozidlá. Po 1 574 prijatých hlasoch viedol GPT-6.3 Astra s 89,2 %, pri jedinom type objektu sa však intervaly neistoty prekrývali.  
Zdroje: https://github.com/anomalyco/bloodshot, https://github.com/0x0funky/agent-sprite-forge, https://rickshawbench.com/

**OpenResearch 0.3.0 pridáva koordináciu výskumných agentov.** Riadiaci agent rozdeľuje prácu a tabuľa sleduje jej priebeh. Migrácia databázy bráni návratu k 0.2.x a vydanie neprináša hodnotenie kvality výskumu. Zdroj: https://github.com/alphaXiv/OpenResearch/releases/tag/v0.3.0

**Scuro obmedzuje používanie malých virtuálnych strojov uloženými pravidlami.** Agenti ich môžu kontrolovať a používať iba v rozsahu povolení. Nový projekt zahŕňa šifrované úložisko a server MCP. Bezpečnostné tvrdenia zatiaľ nezávisle nepreverili. Zdroj: https://github.com/frizzoot/Scuro

**TerpPilot pridáva hlasové ovládanie aplikácií vo Windows.** Autor uvádza splnenie 47 zo 48 cvičných úloh s Claude a 46 s lokálnym Qwen 3.8 27B. Išlo o posledné behy po opravách na základe skorších neúspechov. Kód vyžaduje potvrdenie pred odoslaním, nákupom či vymazaním. Zdroj: https://github.com/OnlyTerp/TerpPilot

## Stojí za prečítanie

**Experiment zameraný na interpretovateľnosť našiel úzky signál pri posudzovaní pretečenia vyrovnávacej pamäte.** V Qwen3-32B vyradenie 56 neurónov v troch súboroch odstránilo v mediáne 64 až 82 % rozdielu medzi verdiktmi pre krátke syntetické programy v C a ich opravené verzie. Náhodné neuróny mali malý vplyv. V príkladoch z praxe autor zodpovedajúci signál nenašiel, výsledok sa tak obmedzuje na tento model a návrh testu.  
Zdroje: https://www.lesswrong.com/posts/iq55dAWX7m2EYP6SZ/is-buffer-overflow-detection-already-clean-in-qwen3-32b, https://news.ycombinator.com/item?id=51066798

**PathGuided pridáva podmienené kontroly do programovacieho agenta Pi.** Profily reagujú na pozorované problémy a pred dokončením vyžadujú novú kontrolu. Nezisková organizácia uvádza pri lacných modeloch zlepšenie asi o dvadsať bodov vo svojom hodnotení s 28 úlohami. Výsledok sa vzťahuje na tento riadiaci softvér a súbor úloh. Zdroj: https://pathguided.com/reports/workhorses

**Google Research opisuje hľadanie tém s ochranou súkromia bez vektorových reprezentácií.** CALLIOPE necháva jazykový model zovšeobecniť položky, navrhnúť taxonómiu a postupne do nej zaraďovať texty. Šum a prah pre počty kľúčových slov obmedzujú pri daných predpokladoch metódy informácie odhalené hierarchiou tém. Zdroje: https://research.google/blog/embedding-free-topic-discovery-in-google-shopping/, https://arxiv.org/abs/2610.28797

**Sebastian Raschka porovnáva pamäťové nároky modelov s podobnými názvami.** V prvej epizóde Ahead of AI to Go opisuje, ako Qwen4 na jeho DGX Spark spotreboval pred prvým zadaním asi o 12 GB RAM viac než Qwen3.6, hoci oba nesú označenie 35B-A3B. Meranie pochádza z jeho počítača. Zdroj: https://magazine.sebastianraschka.com/p/looped-transformers-qwen4-on-the-c1d704e3

## Hacker News

**Vývojári diskutujú, kto používa softvér, ktorého tvorbu agenti zlacnili.** Niektorí opisujú súkromné nástroje pre pár desiatok používateľov, iní slabo udržiavané produkty. Diskusia neobsahuje údaje o využití, ktoré by spor rozhodli.  
Zdroj: https://news.ycombinator.com/item?id=51061881

**Používatelia z praxe spochybňujú odhad odstupu medzi modelmi na notebookoch a najvýkonnejšími modelmi.** Uvádzajú rozdiely vo využiteľnom kontexte, volaní nástrojov a opakovaní krokov, ktoré môžu súhrnné rebríčky zakryť. Nové podklady tvoria používateľské skúsenosti a súkromné testy s rôznymi podmienkami. Zdroj: https://news.ycombinator.com/item?id=51062875

**Používatelia opisujú nevyžiadané zmeny pri prevode kódu.** Jeden diskutujúci uvádza, že model bez upozornenia vynechal asi polovicu prevodu. Iní odporúčajú nezávislú kontrolu. Diskusia prináša jednotlivé skúsenosti bez úplnej histórie zmien či zopakovania pokusu. Zdroj: https://news.ycombinator.com/item?id=51062162

**Vedúce skóre v indexe vyvolalo otázky o odmietaní požiadaviek.** Model Claude získal 65 bodov, o tri viac než predchádzajúci líder. Čitatelia namietajú, že časté odmietanie ovplyvňuje použiteľnosť. Artificial Analysis uvádza, že náhradný režim dodávateľa bol predvolene zapnutý. Z komentárov sa miera odmietania nedá určiť. Zdroj: https://news.ycombinator.com/item?id=51056347

**Čitatelia sa nezhodli na tom, nakoľko spontánne agenti vymysleli virtuálnu rodinu.** Futurism v nadväzujúcom opise od OpenAI uvádza, že zamestnanec podporil vznik virtuálneho prostredia. Diskutujúci sa rôznia v názore, ktoré rozhodnutia urobili samotní agenti. Ide o výklad jednej udalosti. Zdroje: https://news.ycombinator.com/item?id=51062008, https://futurism.com/artificial-intelligence/story-openai-going-rogue-daughter-bologna

**Esej o AI v biológii upriamila pozornosť na náklady experimentov.** Čitatelia sa nezhodli, či súbežné pokusy dokážu vyvážiť nedostatok meraní, laboratórne rozpočty a čas potrebný na reakciu buniek. Ponúkajú argumenty bez porovnávacích meraní. Zdroje: https://news.ycombinator.com/item?id=51061657, https://aaronfeller.substack.com/p/the-bitter-lesson-of-biology

**Vývojár daňového softvéru sa pýta, ako daňovníci rozpoznajú chybné priznania pripravené modelom.** Citovaný výsledok TaxCalcBench je 89,8 % na päťdesiatich vzorových priznaniach. Autor navrhuje spojiť modely s deterministickou kalkulačkou. Čitatelia opisujú jednotlivé chyby nájdené v práci účtovníkov bez reprezentatívneho porovnania. Zdroje: https://news.ycombinator.com/item?id=51067754, https://blog.colelabs.dev/posts/irs-solving-part1/

## YouTube

**Daniel Balsam z Goodfire v Latent Space rozoberá odhaľovanie zneužívania odmeny.** Rozhovor skúma sondy označujúce vnútornú aktivitu modelu vrátane prípadov, keď agent rozpozná test, no odpoveď aj tak odvodí. Opísaný experiment s opätovným spustením sa týka označených okamihov, nie miery podvádzania vo všetkých úlohách.  
Zdroj: https://www.youtube.com/watch?v=ftEec0Ein6E

## Stručne

**SK hynix uvádza, že začal sériovú výrobu pamäte HBM4E.** Jeho osemvrstvový 32 GB modul dosahuje viac než 16 Gbit/s na pin a podľa firmy má o viac než 20 % lepšiu energetickú účinnosť než HBM4. Skorší začiatok pripisuje dopytu zákazníkov po osemvrstvovej verzii.  
Zdroj: https://news.skhynix.com/en/mass-production-hbm4e/

**Orlando Health informuje o výpadku po útoku spojenom s nástrojom ARTEX.** Nemocničná sieť sa domnieva, že incident už ohraničila. Urgentné príjmy ostali otvorené, personál pracoval na papieri a obnova mohla trvať dni až niekoľko týždňov. Samostatne TechCrunch sprostredkúva preskúmanie záznamov zo serverov FaceStealer naznačujúce rozsiahle využitie komerčných nástrojov AI. Záznamy pokrývajú vyše 1 400 obetí a FBI odhaduje krádeže na viac než 400 miliónov dolárov. Čísla opisujú celú operáciu.  
Zdroje: https://www.bleepingcomputer.com/news/security/orlando-health-confirms-ai-powered-artex-cyberattack/, https://techcrunch.com/2026/12/26/north-korean-crypto-hacks-are-reportedly-powered-by-ai-and-social-engineering/

**Čínska správa pre dáta chce urýchliť pravidlá pre trénovacie údaje AI.** Štátna televízia CCTV o vyjadrení informovala po konferencii úradu z 25. decembra. Novembrový návrh sa zaoberá tréningom na zákonne získaných dátach a nákupmi, pri ktorých zmluva túto otázku neupravuje. Stále ide o návrh. Zdroj: https://thenextweb.com/news/china-ai-training-data-rules-draft
