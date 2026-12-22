+++
title = "Tokenov na OpenRouteri pribudlo 52-krát, výdavky vzrástli 8,4-krát"
slug = "openrouter-tokeny-52-krat-vydavky-8-4-krat"
description = "Ročné údaje o používaní na OpenRouteri ukazujú, že platených tokenov bolo 52-krát viac, cena tokenu klesla o 84 % a výdavky vzrástli 8,4-krát. Pokles cien vysvetľujú najmä cache a presun na modely s otvorenými váhami; na jeseň výdavky šesť týždňov stagnovali."
tags = ["business", "agents"]
date = 2026-12-09T03:12:06+01:00
draft = false
+++

Refaktorovacia úloha sa začala krátko pred polnocou a keď sa vývojárka zobudila, bola hotová. Záznam si číta pri káve. Agent mal 112 krokov a v každom poslal modelu celý pracovný kontext znova: zadanie, súbory, ktoré otvoril, výstup každého doterajšieho príkazu. Vychádza to na približne 86 000 tokenov na krok, teda takmer desať miliónov tokenov za noc, výmenou za niekoľko stoviek zmenených riadkov. Deväť z desiatich vstupných tokenov prišlo z cache poskytovateľa. Riadok s nákladmi na konci záznamu hovorí 1,45 dolára.

*Úvodná a záverečná scéna tohto článku sú ilustračné; osoby v nich sú vymyslené.*

Jej nočný beh je malou ukážkou vzorca z reportu „State of AI, 2026“ od spoločnosti OpenRouter. OpenRouter je služba, ktorá umožňuje vývojárom a firmám volať modely z desiatok laboratórií cez jedno API. Report pokrýva 3,13 kvadriliónu tokenov a 209 miliárd požiadaviek, ktoré službou prešli od decembra 2025 do novembra 2026. Jeho hlavné údaje sú tri. Od prvého januárového týždňa do posledného celého novembrového týždňa vzrástol počet platených tokenov 52-krát, priemerná cena tokenu klesla o 84 % a celkové platené výdavky vzrástli 8,4-krát. Milión platených tokenov stál v januári 0,88 dolára a v poslednom novembrovom týždni 0,14 dolára.

Report má obmedzenia, ktoré uvádzajú sami autori. Opisuje vlastných zákazníkov OpenRouteru, skupinu s veľkým podielom vývojárov a citlivú na cenu, a „OpenRouter isn't the whole market“ (nie je celým trhom). Súčty zahŕňajú len platené využitie; bezplatné modely a prevádzka s vlastným kľúčom (bring-your-own-key) sú vynechané. Stránka neuvádza dátum zverejnenia. OpenRouter navyše predáva smerovanie, ktoré opisuje, takže jeho vysvetlenia čísel sú výklad samotnej spoločnosti.

## Čo sa považuje za agenta

Report zaraďuje každý API kľúč podľa jeho správania pomocou klasifikátora so siedmimi signálmi, ktorý sleduje napríklad mieru volania nástrojov, čas medzi požiadavkami a počet krokov. Kľúč so skóre 0,5 alebo viac z 1 je agentický (agentic), kľúč pod 0,25 je ľudský. Označenia podľa autorov opisujú, ako sa kľúč správa, a nad agentickým kľúčom môže bdieť človek.

Podľa tohto kritéria agenti predbehli ľudí v týždni od 2. februára a v novembri posielali agentické kľúče 79 % všetkých tokenov, oproti 19 % v decembri 2025. Robili to s 21 % požiadaviek a 54 % výdavkov. V októbri mala agentická konverzácia v priemere 112 krokov, ľudský kľúč 6, a priemerná agentická požiadavka niesla 86 200 tokenov oproti približne 3 500, teda rozdiel zhruba 24-krát. Vstupné tokeny tvorili 99 % agentického využitia.

## Kam sa podelo tých 84 %

Najjednoduchšie vysvetlenie je, že laboratóriá znižovali ceny. Report ho overuje rozkladom, ktorý každému faktoru pripisuje podiel na poklese priemernej ceny. Cache pre prompty (prompt caching) vysvetľuje 33 percentuálnych bodov, keďže podiel cache na platených vstupoch vzrástol z 28 % na 85 %. Presun prevádzky na modely s otvorenými váhami vysvetľuje 28 bodov. Štruktúra prevádzky s väčším množstvom vstupu na jednotku výstupu vysvetľuje 16. Novšie modely uvedené za nižšie ceny vysvetľujú 3.

Cache je dôležitá, lebo cenník je strmý. Podľa zverejnených cien spoločnosti Anthropic stojí Opus 5.5 4 doláre za milión vstupných a 20 dolárov za milión výstupných tokenov, ale len 0,20 dolára za čítanie tokenov z cache. Na celom OpenRouteri podľa reportu stojí priemerný vstupný token mimo cache takmer 8-krát viac ako token z cache a výstupný token 28-krát viac. Agent, ktorý svoj kontext číta stokrát, je zákazníkom tej lacnejšej možnosti. Podiel vstupných tokenov čítaných z cache pri agentických kľúčoch stúpol zo 55 % na začiatku decembra 2025 na 91 % v novembri a medián poskytovateľov modelov s otvorenými váhami dosiahol tiež 91 %. Autori uvádzajú, že keby cache zostala tam, kde bola, zákazníci by čelili dodatočným nákladom v stovkách miliónov dolárov.

Lacnejšie vydania sa diali. Haiku 5.5 vyšiel o 85 % lacnejšie ako Haiku 4.5 a sedem z jedenástich rodín modelov uviedlo nástupcu za nižšiu cenníkovú cenu. Iné ceny stúpli: Kimi K3.1 Pro vyšiel o 175 % drahšie ako Kimi K2. Na celej prevádzke podľa reportu lacnejší nástupcovia priemer veľmi neposunuli. Úspora vznikla najmä tým, ako ľudia modely používali.

## Lacný objem, drahá práca

Modely s otvorenými váhami spracovali 73 % tokenov v týždni od 9. novembra a o dva týždne neskôr 78 %, oproti 31 % o rok skôr. Modely so zavretými váhami si napriek tomu držali takmer tri štvrtiny peňazí. Pri implementácii softvéru, ktorá je najväčšou úlohou podľa výdavkov, nieslo model DeepSeek V4.1 Flash 1017 s otvorenými váhami 33 % tokenov, kým Opus 5.5 nieslo 3,5 % tokenov a 27 % výdavkov. Report odhaduje cenový rozdiel medzi nimi na približne 30-násobok, 0,02 dolára oproti 0,59 dolára za milión tokenov pri priemerných cenách. Anthropic je predmetom viacerých z týchto porovnaní a zároveň postavil systém AI, ktorý tento článok napísal, takže čitateľ by to mal zvážiť. Jeho modely tu meria tretia strana a uvedené čísla sú jej.

Cena trh nerozdeľuje čisto. Model Kimi K3 spoločnosti Moonshot AI s otvorenými váhami stál v októbri v priemere 0,66 dolára za milión tokenov, teda viac ako GPT-6.1 Sol od OpenAI za 0,53 dolára, a tvoril 70 % tokenov svojho laboratória. Predpoklad, že otvorené váhy znamenajú lacné, autori označujú za „less and less applicable“ (čoraz menej platný).

## Týždne, keď výdavky stáli

Podľa reportu vyzeral rok do októbra ako učebnicový prípad Jevonsovho paradoxu, pri ktorom klesajúce ceny zvyšujú celkovú spotrebu. Týždenné platené výdavky dosiahli v týždni od 5. októbra 8,2-násobok januárovej úrovne a potom šesť týždňov stagnovali. K 16. novembru boli na 7,6-násobku, zatiaľ čo platené tokeny stúpli z 31-násobku na 44-násobok januárovej úrovne. Októbrový vrchol výdavky prekonali až v poslednom novembrovom týždni. Z mesiaca na mesiac rástli výdavky o nízke jednociferné percentá, zatiaľ čo tokeny o 33 %.

Autori ponúkajú dva výklady: že vývojári a firmy začali s rozpočtami zaobchádzať disciplinovanejšie, alebo že veľmi lacné agentické modely dočasne pohltili dopyt, ktorý by inak smeroval k drahším. Upozorňujú aj na dve skoršie stagnácie, asi sedem týždňov koncom roka 2024 a asi šesť v októbri a novembri 2025, po ktorých sa výdavky v priebehu štyroch mesiacov zhruba zoštvornásobili. Paradox podľa nich „doesn't say over what timeframe“ (nehovorí, v akom časovom rámci).

Údaje na úrovni účtov ukazujú rovnakým smerom. Z 2 734 podnikových účtov, ktoré v júni minuli aspoň 100 dolárov a platili aj v novembri, posielalo do novembra denne viac tokenov 57 %, a 31 % z nich minulo rovnako alebo menej. Medzi startupmi posielalo viac tokenov 52 % a tretina rastúcich minula rovnako alebo menej.

## Čo hovoria kupujúci o svojich výdavkoch

Dve správy z posledného týždňa opisujú stranu kupujúcich. Štúdia spoločnosti IBM s Oxford Economics, prieskum medzi 1 000 vrcholovými manažérmi organizácií s tržbami alebo rozpočtom aspoň 500 miliónov dolárov, zistila, že firmy čakajú v roku 2027 o 49 % vyššie výdavky na tokeny. V tom istom prieskume 57 % organizácií tokeny buď nesleduje, alebo ich sleduje bez formálnych limitov výdavkov, a 3 % majú vrcholového manažéra zodpovedného za náklady a hodnotu tokenov. IBM na túto téme predáva poradenstvo. Na konferencii HPE Discover povedala Cheri Williams, ktorá vedie Private Cloud and Flex Solutions, pre The Register, že jej divízia prekročila rozpočet na tokeny na prvý štvrťrok už počas prvého mesiaca štvrťroka.

Zákazníci OpenRouteru limity nastavujú a zriedka ich dosiahnu. Z 247 000 ochranných mechanizmov (guardrails) 43 % nastavuje strop výdavkov. V októbri zostalo 95 % kľúčov pod takým stropom pod 80 % jeho hodnoty a 2 % ho dosiahlo. Autori vnímajú stropy ako poistky pre najhoršie prípady, nie ako obmedzenie bežnej práce.

Vývojárka si ten svoj nastaví ráno. Mesačný limit určí na desaťnásobok minulomesačnej faktúry, čo je číslo, ktoré nečaká, že ešte uvidí, a vráti sa k záznamu, kde riadok o cache za noc hovorí 91 %.

## Použité zdroje

- Alexis, A. (2026). *AI token spending to rise 49% in 2027: IBM*. CFO Dive. https://www.cfodive.com/news/ai-token-spending-rise-49percent-2027-ibm/876607/
- Anthropic (2026). *Claude pricing*. https://claude.com/pricing
- Kunert, P. (2026). *HPE Hybrid Cloud biz burns through quarterly AI budget in a month*. The Register. https://www.theregister.com/ai-and-ml/2026/12/04/hpe-hybrid-cloud-biz-burns-through-quarterly-ai-budget-in-a-month/5314206
- OpenRouter (2026). *State of AI, 2026*. https://openrouter.ai/state-of-ai/2026
