+++
title = "Denný prehľad AI – 20. decembra 2026"
description = "Newyorský Fed porovnal obavy pracovníkov zo straty práce, výskumníci BIS vystopovali držiteľov dlhu spojeného s AI a malý model určuje vtáky priamo v telefóne."
tags = ["business", "models", "research", "projects"]
date = 2026-12-20T03:57:43+01:00
draft = false
slug = "denny-prehlad-ai-20-decembra-2026"
+++

Ľudia, ktorí kedysi podobne odhadovali riziko straty zamestnania, dnes odpovedajú rozdielne. Prieskum newyorského Fedu zachytáva zmenu očakávaní skôr, než sa dá určiť, ktoré konkrétne pracovné miesta AI nahradila.

## Hlavné správy

**V povolaniach viac vystavených AI odhadujú pracovníci v USA riziko prepustenia takmer o tri percentuálne body vyššie.**

Výskumníci newyorského Fedu prepojili mesačný prieskum s indexom úloh, ktoré by AI mohla v jednotlivých povolaniach urýchliť. Pred rokom 2024 ľudia v povolaniach nad aj pod mediánom vystavenia odpovedali na otázku o strate práce v nasledujúcom roku podobne. V júni 2026 už skupina s vyšším vystavením odhadovala riziko takmer o tri percentuálne body vyššie. V relatívnom vyjadrení bol rozdiel 28 %.

Prieskum pokrýva obdobie od januára 2013 do júna 2026. Rozdiel sa výrazne prejavil medzi vysokoškolákmi a ľuďmi s vyššími príjmami. Rozdelenie pracovníkov medzi povolania s rôznou mierou vystavenia pritom zostalo pomerne stabilné. Zmenili sa očakávania respondentov. Prieskum neukazuje, či ich zamestnávateľ zaviedol nový nástroj alebo zrušil pracovné miesto.

Zdroj: https://libertystreeteconomics.newyorkfed.org/2026/12/ai-exposure-and-the-rise-of-labor-market-pessimism/

**Výskumníci BIS pripísali poisťovniam 18 % dlhu súvisiaceho s AI.**

Kto drží dlh, z ktorého sa financuje nové dátové centrum? Výskumníci Banky pre medzinárodné zúčtovanie odhadujú, že banky a súkromné úverové fondy spolu držia asi 30 % dlhu spojeného s AI, poisťovne 18 % a investičné fondy 16 %. Pri viac než šestine držiteľa nedokázali určiť. Táto medzera sťažuje odhad, kto by znášal stratu.

Americké životné poisťovne kupujú cenné papiere kryté nájmami dátových centier, ktoré platia veľké technologické firmy. Môžu vynášať viac než dlhopisy samotných nájomcov a pritom podliehajú rovnako nízkym kapitálovým požiadavkám ako iný vysoko hodnotený dlh. Autori v scenároch podľa minulých kríz odhadujú mierne počiatočné straty za sektor ako celok. V jednotlivých poisťovniach môžu byť väčšie. Ide o odhady autorov.

Zdroj: https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk

**Malý model na určovanie vtákov tesne prekonal svoj učiteľský model na fotografiách z terénu.**

John Lian chcel určiť vtáky na stovkách vlastných záberov bez toho, aby každý posielal do plateného API. Jeho WingCLIP-0.3 má 38,7 milióna parametrov a beží v prehliadači aj na iPhone. V jeho teste na zbierke NABirds Cornellovej univerzity umiestnil správny druh na prvé miesto v 86,8 % prípadov. Učiteľský model BioCLIP-2 s 304 miliónmi parametrov dosiahol 86,3 %.

Oba modely vyberali z 11 167 druhov, hoci testovacie fotografie zachytávali iba 401 severoamerických druhov. Lian trénoval na samostatnej zbierke záberov z iNaturalist približne tridsať hodín na GPU. Presnosť pôvodného plateného API nemeral a uzavreté ornitologické modely do porovnania nezahrnul. Zverejnené váhy majú licenciu na nekomerčné použitie.

Zdroj: https://johnlian.net/posts/wingdex/

**Prime Intellect zverejnil váhy modelu, ktorý z 284 miliárd parametrov aktivuje 13 miliárd.**

INTELLECT-4 vychádza z modelu DeepSeek. Prime Intellect uvádza vyše päť miliónov tréningových behov za deväť a pol dňa na 456 GPU B200. V tréningovom hodnotení DeepSWE vzrástla pri najvyššej úrovni uvažovania úspešnosť prvého pokusu z 38,0 % na 56,6 %. Na konci prekonalo pôvodný výsledok aj nižšie nastavenie uvažovania pri spotrebe približne o tretinu menšieho počtu tokenov.

Textový model prijíma kontext s miliónom tokenov. Pri zverejnenom porovnaní sa jednotliví agenti spúšťali v odlišnom softvéri a do tabuľky sa vždy dostala vyššia z publikovanej a novo nameranej hodnoty. Náklady pochádzajú zo vzorca. Tím si teda môže dostupné váhy vyskúšať vo svojej aplikácii, skutočné náklady pri vlastnej záťaži si však musí zmerať.

Zdroje: https://www.primeintellect.ai/blog/intellect-4, https://huggingface.co/PrimeIntellect/INTELLECT-4

**Najúspešnejší herný agent v teste Epochu vyhral 15 z 90 behov, za špičkovým hráčom zaostal.**

Epoch AI nechala tri modely hrať režim Dread Mode v Slay the Spire 2 cez rovnaké ovládanie, aké majú ľudia. GPT-6.3 Astra vyhral 16,67 % behov, model Googlu 6,67 % a model Anthropicu ani jeden. Priemerná úspešnosť ľudí v údajoch dosiahla 6,10 %. Streamer, ktorého výkony výskumníci preverili, vyhral 23 zo 66 hier, teda 34,85 %.

Každý model dostal pri každej zo šiestich postáv rovnakých pätnásť náhodne vybraných počiatočných podmienok. Ľudia nemali tú istú pevnú zostavu a opakované pokusy jedného hráča spolu súvisia. Model môže vypadnúť aj pre chybu pri ovládaní rozhrania. Čísla opisujú víťazstvá za daných podmienok v priebežne menenej beta verzii hry.

Zdroj: https://epoch.ai/data-insights/slay-the-spire-2-dread-mode

**Meta vydala váhy modelov, ktoré sa učia z viacerých súbežných reprezentácií reči.**

GSLM2 spája jazykový model hovorenej reči s enkóderom SpidR 2.0. Enkóder prevádza zvuk na diskrétne jednotky na rôznych úrovniach abstrakcie. Spoločný model sa učí, ako sa tieto reprezentácie vyvíjajú súbežne. Modely majú od 90 miliónov do 6,5 miliardy parametrov a tréning zahŕňal až šesť miliónov hodín reči.

Práca vyšla 31. októbra. Decembrovou novinkou sú váhy dostupné s nekomerčnou licenciou. Výskumníci uvádzajú zlepšenie v troch jazykových úlohách. Tie skúmajú, čo sa model naučí z reči, a neurčujú, ako by si nasadený hlasový asistent poradil s rozhovorom.

Zdroje: https://huggingface.co/facebook/gslm2-6.5b, https://arxiv.org/abs/2611.01143

## Nové modely a vydania

**Granite Switch od IBM dokáže posúdiť rozhovor, ktorý práve prečítal.** Predbežná verzia spája základ s ôsmimi miliardami parametrov, bezpečnostný adaptér a jedenásť sond do modelu s približne 9,6 miliardy parametrov. Pri zmene režimu môže znovu použiť kontext z vyrovnávacej pamäte. IBM v karte neuvádza skóre a odporúča testy v konkrétnej aplikácii.

Zdroj: https://huggingface.co/ibm-granite/granite-switch-4.2-preview

**Miestne prostredia rozšírili podporu decembrových modelov.** Ollama 0.40.25 pridáva NemoChonk v MLX a Muse Glimmer 1.5. LM Studio 1.2.7 podporuje Glimmer aj uvažovanie a volanie nástrojov v DeepSeek V4.1. Beta Unsloth pridáva popri nových rodinách aj lokálny tréning GRPO. Uvádzaných 64 GB pre DeepSeek zahŕňa operačnú aj grafickú pamäť.

Zdroje: https://github.com/ollama/ollama/releases/tag/v0.40.25, https://lmstudio.ai/changelog, https://github.com/unslothai/unsloth/releases/tag/v0.1.939-beta

**llama.cpp spojil výpočtové operácie expertov vo Vulkane.** Autor zostavenia b13522 uvádza v geometrickom priemere o 5,6 % rýchlejšie generovanie na ôsmich modeloch so zmesou expertov na RTX 5090. Rozdiel pri čítaní vstupu zostal v rámci šumu merania. Ďalšie zostavenia pridali násobenie v bfloat16 vo Vulkane a zmeny pri načítaní kvantovaných modelov v CUDA.

Zdroje: https://github.com/ggml-org/llama.cpp/releases/tag/b13526, https://github.com/ggml-org/llama.cpp/releases/tag/b13522

**Claude môže cez API prijímať obrázky z nástrojov MCP.** Predbežné rozhranie odovzdá modelu obrázok z výsledku volania, takže si môže prezrieť graf či snímku obrazovky. OpenAI samostatne opisuje marketingový doplnok prepájajúci pravidlá značky, zákaznícky výskum a nástroje kampane. Príklady prínosu pochádzajú od zákazníkov.

Zdroje: https://platform.claude.com/docs/en/release-notes/overview, https://openai.com/index/market-beyond-your-means/

## Výskum

**Naučiť sa odpoveď opraviť a vedieť, kedy prestať, sú dve rôzne schopnosti.** V šiestich vývojových líniách modelov do 32 miliárd parametrov tréning napodobňovaním lepšie rozlíšil užitočné opravy od zbytočných než samotná odmena za výsledok. SkipStop používa nemenný model na určenie, kedy ďalšie uvažovanie málo zmení. Autori vo svojom porovnaní uvádzajú o 40 % menej tokenov pri takmer rovnakej presnosti.

Zdroje: https://arxiv.org/abs/2612.21468, https://arxiv.org/abs/2612.25461

**Miesto, kde si model uchová fakt, ovplyvňuje jeho vybavenie.** V kontrolovaných hybridných modeloch ďalšie vrstvy pozornosti oslabili vplyv rekurentného stavu na presné odpovede. Signály o jazyku a štýle zostali. V samostatnom experimente umožnili asociatívne aktualizácie váh modelu Qwen2.5-1.5B vybaviť si 504 z 512 vymyslených faktov predložených v skupinách po 32. Výsledok sa týka kontrolovanej pamäťovej úlohy.

Zdroje: https://arxiv.org/abs/2612.28608, https://arxiv.org/abs/2612.23547

**Opis používateľa sa môže rozchádzať so správaním modelu voči nemu.** Jedna štúdia odlišuje informáciu zo zadania od toho, čo model vyvodí zo štýlu písania. Autori stanoviska odporúčajú pred pripísaním presvedčenia vnútorným príznakom preveriť aj správanie. Ďalšia práca ukázala, že pri prekrývaní tréningových a testovacích dát môže odstránenie pojmu pôsobiť úplnejšie, než je.

Zdroje: https://arxiv.org/abs/2612.29034, https://arxiv.org/abs/2612.22864, https://arxiv.org/abs/2612.27328

**Metriky odpovedí zachytili tiché výmeny modelu, ktoré metriky aktivity prehliadli.** V 866 527 verejných rozhovoroch jednej služby odhalili ukazovatele odpovedí päť zo siedmich neohlásených výmen pri dovolenej 5 % miere falošných poplachov. Ukazovatele aktivity nezachytili ani jednu. Autori odvodili dátumy z histórie softvéru. Pokračovanie rozhovoru málo vypovedá o tom, či si človek zmenu všimol.

Zdroj: https://arxiv.org/abs/2612.22758

**Viac pripomienok môže vytvoriť dojem lepšieho hľadania chýb.** V štúdii siedmich modelov vyššia úroveň uvažovania zvýšila cenu za nájdenú známu chybu pri všetkých piatich modeloch testovaných s limitom dvoch pripomienok. Priradenie pripomienok k chybám posudzovali aj dva modely AI. Qodo samostatne uvádza, že GPT-5.6 pri jeho teste spotreboval asi polovicu tokenov na kontrolu oproti GPT-5.5 a pracoval 1,5-krát rýchlejšie. Štúdie merajú odlišné náklady.

Zdroje: https://arxiv.org/abs/2612.25690, https://openai.com/business/customer-stories/qodo

**Tvrdenia o kvantovaní a tréningu závisia od porovnávacieho základu.** Pri NF4 stratila Llama-3.1-8B na BBQ 5,12 bodu, Qwen2.5-7B stratil 0,83 a pri Mistral-7B sa významná strata nepreukázala. Pri nezávislom opakovaní PROF-GRPO bežný tréning na MATH-500 neprekonal pôvodný model. Navrhované vysvetlenie prínosu novej metódy tak zostalo nepreverené.

Zdroje: https://arxiv.org/abs/2612.24159, https://arxiv.org/abs/2612.22800

**Predpovedanie sveta a jeho ovládanie dávajú rôznu váhu jednotlivým chybám.** Pridanie predikcie pozorovaní znížilo pri jednom spôsobe váženia stratovej funkcie priemernú úspešnosť v ScienceWorld o 14,05 bodu v troch behoch. Ďalšia štúdia skúšala päť naučených modelov sveta. Zdanlivé fyzikálne zákony v nich mohli odrážať obmedzenia pamäti alebo spôsob prenosu informácií v sieti.

Zdroje: https://arxiv.org/abs/2612.28456, https://arxiv.org/abs/2612.25794

**Ľudia si osvojili štruktúru virtuálnej budovy bez výslovnej mapy.** V štúdii 35 dospelých, ktorí prechádzali ôsmimi miestnosťami, účastníci s pravidlom zodpovedajúcim dispozícii odhalili pravidelnosť na úrovni krídel. Pri prechode medzi krídlami sa vybavovanie spomalilo. Dôkaz pochádza z malej navigačnej úlohy s ľuďmi.

Zdroj: https://arxiv.org/abs/2612.23308

## Ekonomika a práca

**Švajčiarski výskumníci odhadujú podiel AI na raste nezamestnanosti.** V jedenástich odvetviach stúpla miera z 3,7 % na 5,2 %. Autori podľa SRF a swissinfo pripisujú 0,8 percentuálneho bodu generatívnej AI. Samotná práca nebola dostupná a výskumníci pripúšťajú aj vplyv spomalenia ekonomiky. Business Insider v samostatnej reportáži sledoval sedem amerických absolventov informatiky. Jeden poslal vyše 400 žiadostí. Z jeho skúsenosti sa nedá určiť, ako často takto prebieha hľadanie práce.

Zdroje: https://www.swissinfo.ch/eng/future-of-work/study-ai-is-driving-up-unemployment-in-switzerland/92544490, https://srf.ch/news/wirtschaft/studie-der-kof-ki-verursacht-zusaetzlich-20-000-arbeitslose-in-der-schweiz, https://www.businessinsider.com/computer-science-graduates-job-market-ai-era-2026-12

**Bank of England zaradila výdavky na AI medzi dôvody, prečo bola britská ekonomika silnejšia, než čakala.** Výbor ponechal sadzbu na 4 % pomerom hlasov päť ku štyrom. Menšina chcela 4,25 %. Zápisnica spomína podnikové služby spojené s AI bez vyčíslenia ich príspevku k rastu. Za hlavný dôvod inflácie označuje výpadky na trhu s energiami.

Zdroj: https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2026/december-2026

**Jedno porovnanie modelov oceňuje dokončenú úlohu.** V prehľade Lukasa Schwaba z 15. decembra získal najlepší model Anthropicu o 0,74 bodu indexu viac než GPT-6.3 Astra pri 4,3-násobnej cene za úlohu. Výsledok závisí od zvoleného indexu, úrovne uvažovania a dátumu. Čitatelia spochybnili podobnosť testu s vlastnou prácou pri programovaní.

Zdroje: https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html, https://news.ycombinator.com/item?id=50971112

**Letecký dispečer opísal rozpory s odporúčaniami systému FAA.** Michael Rejent oznámil Kongresu, že odporúčania SMART počas viacerých jesenných incidentov odporovali úsudku miestnych dispečerov. Jeho právnici tvrdia, že unáhlené zavedenie zvýšilo pracovnú záťaž. Správy spomínajú aj predbežné debaty o riadení lietadiel vo výške. Tie nemajú termín nasadenia a znamenali by inú mieru zodpovednosti než odporúčania pri predchádzaní preťaženiu.

Zdroje: https://techcrunch.com/2026/12/19/faa-whistleblower-says-ai-rollout-is-leaving-air-traffic-controllers-confused-and-frustrated/, https://www.handelsblatt.com/politik/international/luftfahrt-us-luftfahrtbehoerde-will-aufgaben-von-fluglotsen-an-ki-uebertragen/100279129.html

**Na obmedzenie predtrénovania od Anthropicu reagovali vývojári protestnou licenciou a prísľubmi zrušenia predplatného.** Zverejnili MITNC-1.0, ktorá Anthropicu neudeľuje oprávnenia, a vznikla kampaň zbierajúca prísľuby. TechCrunch informoval o kritike šéfa Epic Games Tima Sweeneyho. Výskumník samostatne opísal neopodstatnené zablokovanie a ďalší diskutujúci navrhli prispievať hodnoteniami otvorených modelov. Príspevky dokladajú protest, počet zrušených predplatných z nich nemožno spoľahlivo určiť.

Zdroje: https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/, https://www.businessinsider.com/anthropic-claude-ai-safety-backlash-distillation-china-model-training-2026-12, https://news.ycombinator.com/item?id=50966598, https://news.ycombinator.com/item?id=50970379, https://news.ycombinator.com/item?id=50965083, https://github.com/the-shop/mitnc, https://dumpclaude.com/, https://news.ycombinator.com/item?id=50971192, https://news.ycombinator.com/item?id=50968353, https://news.ycombinator.com/item?id=50960937, https://www.interconnects.ai/p/anthropics-guardrails-against-open

## Čo ľudia tvoria

**Projekty miestneho spúšťania modelov uvádzajú zrýchlenia na rôznom hardvéri a zadaniach.** Loopy dosiahol na RTX 5090 priemer 713,4 výstupného tokenu za sekundu pri špekulatívnom generovaní v troch behoch jediného zadania. Actual Computer zverejnil svoj nástroj s novými maticovými operáciami pre NVIDIA a Apple M5. CDX Fold uvádza až o 44,1 % nižšiu špičkovú spotrebu pamäte v Metale. JetBrains samostatne nameral 167 tokenov za sekundu na 12 GB RTX 4070 SUPER. Merania vývojárov prebehli v odlišných podmienkach.

Zdroje: https://github.com/itsthecsguy/loopy, https://github.com/actual-computer/actual-cpp, https://cdxengine.com/fold_en, https://news.ycombinator.com/item?id=50964502, https://blog.jetbrains.com/junie/2026/12/qwen4-35b-junie-local/

**Dva projekty zjednodušujú prevádzku a kontrolu služieb pre agentov.** Neoficiálny prepis Hindsight do Go implementuje 102 zo 137 trás HTTP a 39 nástrojov MCP. Autor v malom nasadení nameral 59 až 83 MB rezidentnej pamäte oproti 429 až 484 MB pri pôvodnej verzii. Patchbay z jedného procesu Node.js sleduje prepisy relácií a v prehliadači zobrazuje agentov, pomocníkov aj zadania.

Zdroje: https://github.com/nkopylov/hindsight-go-port/, https://github.com/ktataa/patchbay

**Freefall prepája hlas a obrazovku s agentom na Macu.** Projekt oddeľuje aplikáciu v lište napísanú v Swifte od plánovača v Pythone a pred vykonaním kontroluje navrhnuté kroky. Open WebUI samostatne odporúča prechod na 0.14.3 pre bezpečnostné opravy. Poznámky k vydaniu jednotlivé problémy nevymenúvajú.

Zdroje: https://github.com/walidboulanouar/freefall, https://github.com/open-webui/open-webui/releases/tag/v0.14.3

**Formulácia zadania zmenila návrhy webov aj výber súčiastok.** Slop Bench ohodnotil 1 100 generovaných webov jediným nástrojom. Šesť z osemnástich zručností pre dizajn zhoršilo skóre jedného modelu Claude. Pri 96 simulovaných návrhoch dosiek Socket Index zistil, že po doplnení pokynu o cene sa najčastejšia voľba mikrokontroléra zmenila zo STMicroelectronics na WCH. Ani jedna štúdia nemerala skutočné nákupy zákazníkov.

Zdroje: https://github.com/dailydotdev/slop-bench, https://socketindex.com/

**Impulse AI uvádza medaily v desiatich z pätnástich náročných súťaží MLE-bench.** V ľahšej skupine hlási devätnásť medailí z dvadsiatich dvoch. Firma nezverejnila model, výpočtový rozpočet ani mieru ľudskej účasti. Oficiálny rebríček uzavrel prihlášky v apríli, takže výsledok nemá postavenie novo prijatého záznamu.

Zdroj: https://www.impulselabs.ai/

## Stojí za prečítanie

**Obsluha veľkých modelov na viacerých zariadeniach prináša rôzne kompromisy.** Inžinieri NVIDIA a Inferact dosiahli zhodu výstupov dopredného výpočtu na H200 a GB200, ale čas na výstupný token stúpol o 50,7 až 147,9 %. AMD a vLLM uvádzajú 63,1 milióna tokenov za dolár pri oddelenom čítaní vstupu a generovaní, ak hodina GPU stojí 1,50 dolára. Na ôsmich čipoch Ascend ďalší tím presúval kópie vyťažených expertov medzi krokmi a nameral o 7,5 % vyššiu výstupnú priepustnosť. Štúdie používajú rôzne modely a metriky.

Zdroje: https://vllm.ai/blog/2026-12-18-zero-mismatch-gb200-h200-deepseek-v41, https://vllm.ai/blog/2026-12-16-kimi-k31-pro-di-mi355x, https://vllm.ai/blog/2026-12-18-vllm-ascend-eplb

**Epoch odhaduje klesajúci podiel nelicencovaného dovozu čipov do Číny na svetových dodávkach.** Odhad podľa colných údajov klesol z 8,83 % v druhom štvrťroku 2025 na 0,79 % v treťom štvrťroku 2026. Údaje o fyzickom dovoze nezachytia všetky formy vzdialeného prístupu. Tom’s Hardware informuje o nových požiadavkách Nvidie, aby zahraniční cloudoví poskytovatelia sledovali nájomcov. Vplyv podmienok na dodávky je neistý.

Zdroje: https://epoch.ai/data-insights/china-chip-smuggling-shrinking-share, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidias-new-rules-force-ai-clouds-to-track-who-really-rents-their-ai-gpus-move-targets-chinese-remote-access-risks-shipment-delays

**Dva technické prehľady rozlišujú medzi vytvorením práce a jej dokončením.** Latent Space cituje údaje LinearB, podľa ktorých požiadavky agentov na začlenenie kódu čakali 5,3-krát dlhšie na prevzatie. Do tridsiatich dní sa začlenilo 32,7 % oproti 84,4 % pri ľudských požiadavkách. Sebastian Raschka v samostatnom teste ukázal cenu ďalšieho výpočtu. Pri jednom, dvoch a troch priechodoch modelom v slučke nameral na DGX Spark 68,0, 48,6 a 37,8 tokenu za sekundu.

Zdroje: https://latent.space/p/top-5-ai-dev-trends-2026/, https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4

**Maciej Cegłowski sa pýta, čo kedysi dokazoval napísaný text.** Na základe stretnutia na Cornellovej univerzite tvrdí, že zamestnávatelia, súdy a školy považovali dokument aj za dôkaz vynaloženého času. Keď sa dá vytvoriť lacno, inštitúcia musí nájsť iný spôsob overenia. Ide o esej založenú na pozorovaní.

Zdroj: https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm

## Hacker News

**Čitatelia diskutovali o zodpovednosti za rozhodnutia laboratórií aj za zverejnenú matematiku.** NPR informovalo o súdnych vyhláseniach bývalých pracovníkov laboratórií v žalobe štyroch štátnych generálnych prokurátorov. V samostatnej diskusii sa matematik Levent Alpöge ospravedlnil za správanie pri dôkaze vytvorenom s pomocou Claude. Jeho opis interného modelu je osobné tvrdenie, nezávislá matematická kontrola je samostatná otázka.

Zdroje: https://news.ycombinator.com/item?id=50964854, https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety, https://news.ycombinator.com/item?id=50969969, https://www.businessinsider.com/levent-alpoge-anthropic-math-apology-2026-12, https://news.ycombinator.com/item?id=50964415

**Rýchlejšie vyhľadávanie môže presunúť náklady do úložiska.** Google opisuje graf kódu v Spanneri, z ktorého agent získava štruktúru bez opakovaného čítania celých súborov. Čitatelia upozornili na závislosť od služby. Samostatná práca uvádza predikciu ďalšieho tokenu za 0,76 ms na jednom jadre CPU. Podľa komentujúceho potrebuje plná pamäť na vyhľadávanie okolo 18 GB. Rýchlosť platí pre konkrétnu zostavu.

Zdroje: https://news.ycombinator.com/item?id=50967147, https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner, https://news.ycombinator.com/item?id=50958326, https://arxiv.org/abs/2612.28930

## YouTube

**Tri rozhovory skúmajú, čo sa deje, keď agent musí vyberať.** Stefania Druga rozoberá záťaž pri súbežnom dohľade nad programovaním. Sebastian Risi opisuje, ako výber obrazov v Picbreederi smeroval k hubám. Chris Watkins ukazuje, ako môže požiadavka na odpoveď áno alebo nie ešte pred vysvetlením priviesť model k obhajobe prvého odhadu. Ide o ukážky a argumenty hostí.

Zdroje: https://www.youtube.com/watch?v=vMZJuiriKIc, https://www.youtube.com/watch?v=xXnf5WLL0Ws, https://www.youtube.com/watch?v=reY8fqEvozE

**Dve diskusie sa pozerajú na podnikanie s agentmi.** The Cognitive Revolution spája odborníkov pracujúcich na osobných agentoch, hlase a tvorbe softvéru. Jedenásť investorov a16z rozoberá svoje očakávania na rok 2027 v hardvérovom inžinierstve, vede a nákladoch. Druhá relácia predstavuje prognózu investorov.

Zdroje: https://www.youtube.com/watch?v=WaVCW8NSxIY, https://www.youtube.com/watch?v=GYrXuzZLoP4

**Regulácii sa venujú koncoročné relácie v angličtine aj slovenčine.** Diskusia Institute of Art and Ideas sa pýta, akú moc majú štáty nad technologickými firmami. Hard Fork rozoberá vypočúvania súvisiace s Nvidiou a Center for Humane Technology odpovedá poslucháčom. V relácii SME Klik 418 Ondrej Podstupka a Martin Hodás od 1:35 hovoria o navrhovaných brzdách vývoja AI a od 19:18 o ovládaní počítača.

Zdroje: https://www.youtube.com/watch?v=VG5RQtS3jug, https://www.youtube.com/watch?v=uBNdA_R--KA, https://www.youtube.com/watch?v=GZVwc8Tfa5k, https://www.youtube.com/watch?v=DH01NTO_fLU

**Reportáž z Nigérie sleduje skríning tuberkulózy s pomocou AI.** Reportérka New York Times Stephanie Nolen skúma, či môžu nástroje pomôcť zdravotníkom vyšetriť viac ľudí. Opis videa neuvádza diagnostickú presnosť ani podiel vyšetrenej populácie, takže rozsah prípadného prínosu zostáva otvorený.

Zdroj: https://www.youtube.com/watch?v=MjXVaKuBuKk

## Stručne

**Nedostatok hardvéru a výrobné plány sa odrážajú v rozdielnych cenovkách.** Tom’s Hardware uvádza odhad osem miliárd dolárov pre výskumnú továreň Tesly a informuje o počítačoch japonskej firmy Unitcom s repasovaným 16 GB modulom DDR4. Podľa grafickej karty stoja približne 1 112 až 1 390 dolárov. Suma pri továrni je odhad, ceny počítačov patria ku konkrétnym zostavám.

Zdroje: https://www.tomshardware.com/tech-industry/semiconductors/teslas-r-and-d-terafab-chip-fab-cost-jumps-167-percent-to-usd8-billion-in-under-eight-months-massive-2-million-square-foot-fab-is-larger-than-americas-largest-chip-research-complex, https://www.tomshardware.com/pc-components/ram/memory-shortage-pushes-brand-new-gaming-pcs-to-ship-with-used-ram-unitcom-pairs-a-single-refurbished-16gb-ddr4-stick-with-ryzen-chip-starting-at-usd1-112
