+++
title = "Agentúry varujú pred rizikom pre šifrovanie po objavoch AI firiem"
slug = "agentury-varuju-pred-rizikom-pre-sifrovanie"
description = "Americké kybernetické agentúry 2. decembra oznámili, že AI spoločnosti im oznámili objavy, ktoré sa týkajú časti používanej kryptografie, no riziko označili za neokamžité a nie plošné. Podrobnosti nie sú zverejnené, pokyny na prechod sú naliehavé a bitcoin klesol na dvojročné minimum."
tags = ["policy", "business", "safety"]
date = 2026-12-04T03:16:59+01:00
draft = false
+++

V štvrtok ráno 3. decembra stál bitcoin okolo 51 000 dolárov. Deň predtým bol nad 59 000 dolármi. CBS News napočítala 14-percentný pokles na dvojročné minimum a v druhej polovici rána sa cena vrátila nad 54 000 dolárov. Akcie Coinbase klesli o 9,8 %, akcie firmy Strategy, ktorá podľa vlastných slov drží približne 4 % všetkých bitcoinov, o 14,7 %. City AM, ktorý informoval skôr v ten istý deň, uvádzal cenu 53 845 dolárov, teda pokles o niečo viac než 9 %. Čísla sa líšia podľa hodiny. Príčina, ktorú uvádzali všetky správy, sa nelíšila: krátke vládne vyhlásenie z predchádzajúceho dňa, podľa ktorého AI spoločnosti oznámili Washingtonu čosi, čo vyhlásenie bližšie neopísalo.

## Čo agentúry uviedli

V stredu 2. decembra zverejnili Úrad národného riaditeľa pre kybernetickú bezpečnosť, Národná bezpečnostná agentúra (NSA) a Agentúra pre kybernetickú bezpečnosť a bezpečnosť infraštruktúry (CISA) spoločné vyhlásenie. Cybersecurity Dive cituje jeho ústrednú vetu: „Americké [AI] spoločnosti nedávno oznámili objavy, ktoré ovplyvňujú bezpečnosť časti kryptografie, ktorá sa v súčasnosti používa.“ Vyhlásenie ďalej hodnotí „po konzultácii s týmito technologickými spoločnosťami“, že nedávne pokroky „nepredstavujú bezprostredné a rozsiahle ohrozenie tejto kryptografie“. Dodáva, že vzhľadom na rýchlosť vývoja v odbore majú priemysel a vláda „urýchlene modernizovať“ digitálnu infraštruktúru. Nevymenúva spoločnosti, algoritmy ani zistenia.

NSA vydala v ten istý deň aj vlastné odporúčanie určené vlastníkom a prevádzkovateľom systémov národnej bezpečnosti a ich dodávateľom. Vyzvala ich, aby „okamžite urýchlili“ prechod na postkvantovú kryptografiu, teda algoritmy navrhnuté tak, aby odolali kvantovým počítačom. Uviedla, že protivníci „už zhromažďujú šifrované informácie, aby ich dešifrovali, keď budú mať na to schopnosti“. Odporúčanie vymenúva metódy, ktoré vláda neschvaľuje na použitie, vrátane niektorých, ktoré zabezpečujú webové stránky, podpisujú softvér a tvoria základ kryptomien. Podľa The Record neuvádza, že by tieto metódy boli prelomené. Navrhuje, aby ako provizórne riešenie tam, kde sa systémy zatiaľ nedajú modernizovať, poslúžili väčšie verzie zavedených algoritmov, napríklad 3 072-bitový RSA.

Krátko nato vydali veľké technologické spoločnosti spoločné vyhlásenie z dvoch viet. Verzia na stránke OpenAI uvádza osem signatárov: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI a Oracle. Verzia na stránke Anthropic pridáva Metu. „Dôrazne podporujú“ pokyny a chcú, aby organizácie prešli na algoritmy zo štandardov, ktoré vydal americký Národný inštitút pre štandardy a technológie (NIST), „čo najskôr“. Ani oni neposkytujú podrobnosti o objavoch.

## Jediný zverejnený výsledok

Verejne je viditeľný iba jeden kandidát na tieto objavy a ani agentúry, ani spoločnosti netvrdia, že je to ten. Dva dni pred vyhlásením, 30. novembra, zverejnila spoločnosť Anthropic, ktorá vyrába aj modely Claude, štyri teoretické práce o mriežkovej kryptografii, teda o matematike, na ktorej stoja ML-KEM a ML-DSA, dva štandardy NIST pre výmenu kľúčov a digitálne podpisy. Podľa National Law Review vznikla táto práca s pomocou nevydaných modelov. Hlavným výsledkom je kvantový algoritmus, ktorý beží v kvázipolynomiálnom čase proti niektorým problémom modulových mriežok. The Hacker News uvádza, že práce vyšli so strojovo overenými dôkazmi, 132 hlavných tvrdení preverených v dokazovacom asistentovi Lean.

Praktický význam je malý a hovoria to všetci, ktorí ho posudzovali. Cryptography Incident Review Group, 21 akademických a priemyselných kryptografov, ktorí pôsobia v osobnej funkcii, zistila, že pri použití na štandardy v podobe, v akej sú nasadené, si metóda vyžaduje „galaktický“ objem výpočtov. Ani 2^1000 kvantových operácií by zďaleka nestačilo na jej cenu proti najmenším sadám parametrov, ML-KEM-512 a ML-DSA-44. Člen skupiny, ktorý píše pre IBM Research, ktorej tím pomáhal oba štandardy navrhnúť, vysvetlil prečo: štandardy zvyšujú úroveň bezpečnosti pridávaním štruktúrnych zložiek, pričom každá zostáva na pevnej veľkosti 256, a náklady nového útoku tým stále rastú exponenciálne. Anthropic uvádza, že nezaznamenal zlepšenie klasických útokov na žiadny bežný mriežkový systém. To, čo sa pohlo, je podľa neho jeho dlhodobá dôvera v štruktúrované mriežky, ktorá je teraz nižšia. Skupina očakáva, že útok sa zlepší, a práve to označuje za otvorenú otázku.

The Hacker News uvádza aj skorší výsledok toho istého úsilia: útok odvodený s pomocou modelu Claude získal funkčný podpisový kľúč z HAWK-256, výzvovej sady parametrov kandidátskej podpisovej schémy v procese NIST, a tím HAWK schému nasledujúci deň stiahol.

## Dve čítania jedného vyhlásenia

Znenie vlády necháva priestor aj pre pokojné, aj pre znepokojené čítanie a odborníci siahli po oboch. Nicholas Weaver z International Computer Science Institute povedal pre Cybersecurity Dive, že vyhlásenie „vlastne nezneje nove“, pretože NSA už dlho tvrdo presadzuje postkvantové algoritmy. Rob Joyce, bývalý riaditeľ NSA pre kybernetickú bezpečnosť, povedal, že ľudia „vidia vo vládnych odporúčaniach priveľa“, a nazval ich „strategickou výzvou do zbrane. Nie je to taktická pohotovosť.“ Chris Krebs, bývalý riaditeľ CISA, uviedol, že posolstvo je, že „hodiny tikajú“.

Steven Bellovin z Institute for Technology Law and Policy na Georgetown Law sa postavil na druhú stranu otázky. Agentúry môžu podľa neho očakávať pokrok pri faktorizácii alebo eliptických krivkách a spýtal sa: „Čo ak AI našla efektívny algoritmus na faktorizáciu alebo efektívny spôsob, ako prelomiť RSA bez faktorizácie?“ Dodal, že by to len máloho prekvapilo, vzhľadom na nedávne tvrdenia AI laboratórií, že vyriešili veľké matematické problémy. Podľa Cybersecurity Dive a City AM RSA a kryptografia na eliptických krivkách chránia bankové transakcie a zdravotné záznamy a eliptické krivky chránia bitcoin. Nič z verejných záznamov takýto výsledok nenaznačuje. Vlastná veta agentúr hovorí iba to, že časť kryptografie je ovplyvnená a že ohrozenie nie je bezprostredné.

Práve v tejto medzere pracoval trh. Ben Emons z Fed Watch Advisors napísal vo štvrtkovej poznámke, že bitcoinu bezprostredne nič nehrozí, ale že investori „môžu čoraz viac započítavať nákladné modernizácie protokolu“.

## Termín, ktorý sa posunul

Pred týmto týždňom určoval harmonogram júnový exekutívny príkaz číslo 14412, ktorý dáva federálnym agentúram čas do roku 2035 na dokončenie postkvantovej migrácie a vyžaduje, aby sa systémy s vysokou hodnotou a vysokým dopadom presunuli do roku 2030 pri kľúčoch a do roku 2031 pri digitálnych podpisoch. Tie termíny predpokladali, že tlak príde z kvantového hardvéru. Právnická analýza v National Law Review tvrdí, že nové vyhlásenie „podstatne mení obraz rizika“: ohrozenie už nepramení iba z kvantových počítačov a organizácie majú prehodnotiť harmonogramy namiesto spoliehania sa na roky 2030 a 2031. Očakáva aj prísnejšie požiadavky vo verejnom obstarávaní a tvrdí, že predstavenstvá majú pripravenosť brať ako otázku riadenia. To je čítanie právnikov, nie pravidlo. Samotné vyhlásenie žiadny termín nestanovuje.

Štruktúra je to, čo vydrží. Agentúry uvádzajú, že spoločnosti svoje zistenia vláde oznámili a že hodnotenie vzniklo po konzultácii s nimi. Verejnosť sa dozvedela, že čosi existuje, z vyhlásenia, ktoré zamlčalo, čo to je. Mriežkové práce Anthropic ukazujú, že laboratórium môže aj zverejniť, s vonkajším posúdením, a že výsledok môže byť zverejnený a napriek tomu sa dá pochopiť ako väčší, než je.

Pokyn, ktorý z toho vzišiel, je dosť jasný. Dve vety spoločností hovoria, aby sa prešlo na algoritmy NIST. Kryptografi z IBM dodávajú, že systémy treba stavať tak, aby sa jeden algoritmus dal rýchlo vymeniť, a že hybridy môžu spájať schémy s odlišnými matematickými základmi. Matthew Prince z Cloudflare podľa City AM napísal na X, že „nie sme stratení“, ale že „toto už nie je cvičenie“.

## Použité zdroje

- Anthropic. *Joint statement on post-quantum cryptography*. 2026. https://www.anthropic.com/news/joint-statement-post-quantum-cryptography
- CBS News (Picchi, A.). *Bitcoin is tanking amid rising quantum computing risks. Here's why*. 2026. https://www.cbsnews.com/news/bitcoin-cryptography-ai-nsa-warning/
- City AM. *Bitcoin tumbles to two-year low after encryption bombshell*. 2026. https://www.cityam.com/bitcoin-tumbles-to-two-year-low-after-encryption-bombshell/
- Cybersecurity Dive. *Cybersecurity experts urge calm as government encryption warnings spark confusion*. 2026. https://www.cybersecuritydive.com/news/ai-encryption-quantum-nsa-cisa-oncd-cryptography-warnings/876273/
- IBM Research. *What Anthropic's new research means for PQC*. 2026. https://research.ibm.com/blog/anthropic-pqc-security
- National Law Review. *What the new federal joint statement on AI-driven cryptographic advances means for your organization*. 2026. https://natlawreview.com/article/what-new-federal-joint-statement-ai-driven-cryptographic-advances-means-your
- OpenAI. *Joint statement on transition to post-quantum cryptography*. 2026. https://openai.com/index/joint-statement-post-quantum-cryptography
- Office of the National Cyber Director, NSA and CISA. *Joint statement on recent advances in cryptographic and cybersecurity capabilities*. 2026. https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
- The Hacker News. *Claude AI finds quantum attack on ML-KEM and ML-DSA math, but it is far from practical*. 2026. https://thehackernews.com/2026/12/anthropics-ai-discovers-new-attack-on.html
- The Record (Recorded Future News). *Feds: AI firms disclosed 'recent discoveries' on cryptography; NSA wants quicker switch to quantum resistance*. 2026. https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance
