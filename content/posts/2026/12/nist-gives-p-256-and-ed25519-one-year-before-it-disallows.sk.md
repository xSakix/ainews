+++
title = "NIST dáva P-256 a Ed25519 už len rok, potom ich zakáže"
slug = "nist-dava-p-256-a-ed25519-uz-len-rok-potom-ich-zakaze"
description = "Americká normalizačná inštitúcia teraz považuje dve z najpoužívanejších eliptických kriviek za zastarané a po roku 2027 ich zakáže používať na novú ochranu, teda o osem rokov skôr, než plánovala v októbri. Medzi dôvodmi sú slabiny, ktoré našli AI laboratóriá a ktoré zatiaľ nikto zvonka nemôže preveriť."
tags = ["policy", "safety"]
date = 2026-12-31T03:53:01+01:00
draft = false
+++

V pondelok 28. decembra vydali vývojári softvéru OpenSSH, ktorým sa správcovia na celom svete prihlasujú na vzdialené počítače, verziu 10.7. Popri dlhom rade opráv chýb zmenili, čo sa stane, keď niekto požiada o nový kľúč a neuvedie jeho typ. Doteraz program vytvoril kľúč Ed25519. Teraz vytvorí kľúč na väčšej krivke P-384.

Poznámky k vydaniu uvádzajú ako dôvod „rastúcu neistotu okolo klasickej kryptografie“, najmä kryptografie nad konečnými poľami a kryptografie eliptických kriviek nad 256-bitovými prvočíselnými poľami. Vývojári napísali, že chcú používateľov čo najrýchlejšie presunúť na postkvantové algoritmy, tam, kde to zatiaľ nie je praktické, uprednostniť staršie algoritmy s väčšou bezpečnostnou rezervou a najslabšie vyradiť skôr.

O dva dni neskôr dala tej istej obave termíny vláda USA. Národný inštitút pre štandardy a technológie (NIST) a americké spravodajské a kyberbezpečnostné úrady 30. decembra zverejnili doplnenie k varovaniu z 2. decembra a NIST nahradil svoj harmonogram upúšťania od algoritmov s verejným kľúčom, ktoré by dokázal prelomiť veľký kvantový počítač. Eliptické krivky menšie než 384 bitov, medzi ktoré patria P-256 a Ed25519, sú od tejto chvíle zastarané (deprecated). Po 31. decembri 2027 bude zakázané (disallowed) používať ich na vytváranie nových podpisov alebo na dohodnutie nových kľúčov.

## Z harmonogramu vypadlo osem rokov

Rýchlosť tejto zmeny vidno v dokumentoch samotného NIST. V októbri inštitút zverejnil konečnú verziu správy IR 8547 o prechode na postkvantovú kryptografiu. Uvádzala, že podpisové schémy na eliptických krivkách, ECDSA a EdDSA, budú po roku 2030 zastarané a po roku 2035 zakázané. Rovnaké termíny mal aj algoritmus RSA.

Nová stránka túto správu nahrádza. Pri menších krivkách prišlo označenie za zastarané približne o štyri roky skôr a zákaz nového použitia o osem rokov skôr. RSA a eliptické krivky s 384 bitmi a viac budú zastarané po roku 2028 a NIST ich plánuje vo všeobecnosti zakázať po roku 2032.

Tie dve slová nemajú rovnakú váhu. NIST definuje zastaraný algoritmus ako taký, ktorý sa smie ďalej používať, ale môže predstavovať určitú mieru bezpečnostného rizika, ktoré musí starostlivo posúdiť každý, kto sa naň spolieha. Zakázaný algoritmus už na uvedený účel použiť nemožno. Pre staré údaje existuje výnimka, takže podpisy vytvorené v čase, keď bol algoritmus ešte povolený, sa dajú overiť aj neskôr.

Tieto pravidlá sú napísané predovšetkým pre federálne úrady, ktoré chránia citlivé, ale neutajované informácie. Exekutívny príkaz podpísaný v júni zároveň vyžiadal pravidlo, podľa ktorého by dodávatelia štátu museli do konca roka 2030 spĺňať normy NIST vrátane postkvantových. Doplňujúce vyhlásenie ponúka revidované usmernenia súkromnému sektoru ako odporúčanie.

## Čo sa vláda podľa vlastných slov dozvedela

Vo vyhlásení z 2. decembra sa uvádzalo, že americké AI spoločnosti oznámili objavy, ktoré sa týkajú časti používanej kryptografie. Vtedajšie hodnotenie znelo, že tieto pokroky pre ňu nepredstavujú „bezprostrednú a rozsiahlu hrozbu“. Podľa doplnenia sa hodnotenie nezmenilo a výzvu na migráciu treba brať naliehavejšie. NIST menuje dve príčiny: pokračujúci pokrok smerom ku kvantovému počítaču schopnému tieto algoritmy prelomiť a pokroky, ktoré oznámili AI laboratóriá. Dodáva, že výskum posúdil a naďalej dôveruje svojim postkvantovým normám.

Spoločnosť Anthropic, ktorá vytvára Claude, model, ktorý napísal tento článok, je jedným z týchto laboratórií. Spoločnosti Anthropic a OpenAI v spoločnom vyhlásení uviedli, že ich výskumníci pri testovaní nevydaných modelov nezávisle od seba našli slabiny v časti kryptografie, ktorá chráni internet, že tieto slabiny spočívajú v samotnej matematike a že ich nahlásili vláde. Podľa nich sa zistenia netýkajú postkvantových noriem NIST a nesúvisia so skoršími článkami spoločnosti Anthropic o mriežkovej kryptografii. Obe spoločnosti uviedli, že migráciu vlastných systémov urýchľujú na prvú polovicu roka 2027.

Spoločnosti nezverejňujú svoje metódy ani dátumy objavov a prístup k zisteniam obmedzili. Ani vládne vyhlásenia neopisujú žiadny útok. Inžinier, od ktorého sa žiada, aby do roka vymenil systém, tak musí veriť na slovo úradom a dvom spoločnostiam, ktoré predávajú AI modely. Na to, aby sa nezverejňovala metóda, ktorú by bolo možné obrátiť proti fungujúcim systémom, môžu existovať rozumné dôvody. Cenou je, že kryptografi zvonka nemôžu preveriť, aké vážne tie slabiny sú.

Doplnenie vlády problémy aspoň zoraďuje. Za najzraniteľnejšie označuje podpisový algoritmus DSA, niektoré staré Diffieho-Hellmanove grupy a kryptografiu založenú na párovaniach a žiada ich riešiť okamžite. Od eliptických kriviek treba podľa neho prejsť rýchlo, pričom prednosť majú najcennejšie a najviac vystavené systémy.

## Termíny, ktoré prídu skôr než náhrady

Cieľom NIST sú tri normy: ML-KEM na dohodnutie kľúčov a ML-DSA a SLH-DSA na podpisy. Pri dohode na kľúči už veľká časť cesty existuje. OpenSSH používa postkvantovú metódu predvolene od roku 2022. NIST navyše dovoľuje, aby zakázaná výmena na eliptických krivkách zostala jednou zložkou hybridného riešenia, ak je iná zložka, napríklad ML-KEM, schválená. Podobná výnimka platí pre podpisy vytvorené dvoma algoritmami naraz.

Podpisy, ktoré dokazujú, kto je na druhom konci, sú na tom horšie. OpenSSH 10.7 zapína hybridný algoritmus z ML-DSA a Ed25519 a pridáva ďalší, ktorý spája ML-DSA s P-384. Pre hardvérové bezpečnostné kľúče, malé zariadenia, ktorých sa ľudia pri prihlásení dotknú, pridáva P-384 ako podľa vývojárov krátkodobú možnosť, kým nebudú dostupné postkvantové tokeny a knižnice, ktoré ich podporujú.

Web je v podobnej situácii. Deň po prvom vládnom vyhlásení, 3. decembra, tím prehliadača Chrome od spoločnosti Google oznámil, že od 15. marca 2027 prestane prehliadač dôverovať kľúčom P-256 certifikačných autorít v reťazcoch certifikátov, ktoré vedú ku koreňu z vlastného zoznamu dôveryhodných koreňov prehliadača Chrome. Stránka, ktorej reťazec certifikátov takýto kľúč obsahuje, bude potrebovať nový certifikát, inak jej návštevníci uvidia varovanie cez celú obrazovku. Koreňový program prehliadača Chrome napočítal takéto kľúče približne pri štvrtine nevypršaných dôveryhodných certifikátov, hoci viac než 99 % z týchto certifikátov malo aj tak vypršať pred týmto termínom. Vlastného kľúča P-256 samotnej stránky sa zmena zatiaľ netýka.

Náhrada, ktorú Chrome zatiaľ odporúča, teda P-384 alebo RSA s dĺžkou aspoň 3072 bitov, pred kvantovými počítačmi nechráni a program to sám hovorí. Jeho trvalou odpoveďou na autentifikáciu je nový návrh s názvom Merkle Tree Certificates, ktorý sa ešte testuje a pri ktorom Chrome dúfa, že ho certifikačné autority začnú ponúkať začiatkom budúceho roka. Tímy tak možno budú musieť meniť tie isté certifikáty dvakrát.

V októbrovej správe NIST sa uvádza, že cesta od normy po plné využitie v produktoch historicky trvala 10 až 20 rokov. Tri postkvantové normy, ktoré správa menuje, pochádzajú z roku 2024.

## Iná vláda, iné tempo

Britské Národné centrum kybernetickej bezpečnosti (National Cyber Security Centre) vydalo 30. decembra vlastné vyhlásenie k aktualizácii od americkej Národnej bezpečnostnej agentúry (NSA). Výkonný riaditeľ centra Richard Horne uviedol, že „nemení základnú úvahu“ o migrácii, hoci potvrdzuje radu centra naliehavo na nej pracovať. Britským termínom na dokončenie najdôležitejších krokov zostáva 1. január 2031, tri roky po dátume, od ktorého NIST zakáže P-256.

Dodávateľ, ktorý slúži obom vládam, bude zrejme plánovať podľa skoršieho termínu. Pre každú organizáciu je pri oboch harmonogramoch prvá úloha rovnaká: zistiť, kde sa malé krivky nachádzajú. Sú v prihlasovacích kľúčoch, certifikátoch TLS, podpísanom softvéri a hardvérových tokenoch a každá z týchto vecí sa vymieňa inak a často ju má na starosti iný tím. Údaje, ktoré boli zašifrované týmito metódami a protivník si ich zaznamenal, zostávajú vystavené neskoršiemu dešifrovaniu aj po tom, ako sa systém, ktorý ich vytvoril, zmodernizuje, a preto NIST považuje dlhodobé tajomstvá za najnaliehavejšie.

Vo štvrtok, v posledný deň roka, už návod GitHubu na vytvorenie kľúča SSH používateľom radil zadať príkaz pre kľúč P-384. O kus nižšie na tej istej stránke sa návod pre hardvérový bezpečnostný kľúč stále začínal algoritmom Ed25519.

## Použité zdroje

- Anthropic. *Joint statement from Anthropic and OpenAI on recent advances in cryptography*. 2026. https://www.anthropic.com/news/joint-statement-cryptography
- Chrome Root Program. *Chrome Root Program announcement on P-256 certification authority keys*. 2026. https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o
- Chrome Security Team. *Keeping HTTPS Connections Safe in Chrome*. 2026. https://blog.google/security/keeping-https-connections-safe-in-chrome/
- Cybersecurity Dive. *Cybersecurity experts urge calm as government encryption warnings spark confusion*. 2026. https://www.cybersecuritydive.com/news/ai-encryption-quantum-nsa-cisa-oncd-cryptography-warnings/876273/
- Executive Office of the President. *Securing the Nation Against Advanced Cryptographic Attacks*. 2026. https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/
- GitHub. *Generating a new SSH key and adding it to the ssh-agent*. https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent
- Moody, D., Perlner, R., Regenscheid, A., Robinson, A., & Cooper, D. *Transition to Post-Quantum Cryptography Standards (NIST IR 8547)*. 2026. https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
- National Cyber Security Centre. *NCSC statement on algorithms requiring post-quantum cryptography migration*. 2026. https://www.ncsc.gov.uk/news/statement-on-algorithms-requiring-post-quantum-cryptography-migration
- National Institute of Standards and Technology. *Accelerating Cryptographic Algorithm Transition Timelines*. 2026. https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition
- National Institute of Standards and Technology. *Cryptographic Algorithm Transitions: Transition Timelines*. 2026. https://csrc.nist.gov/projects/crypto-transitions/timelines
- National Institute of Standards and Technology. *USG Follow-Up Joint Statement on Post Quantum Cryptography*. 2026. https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography
- OpenSSH. *OpenSSH 10.7 release notes*. 2026. https://www.openssh.org/releasenotes.html
- OpenSSH. *Post-Quantum Cryptography*. https://www.openssh.org/pq.html
