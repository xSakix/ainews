+++
title = "Model poznal slovo, ale nedokázal ho vysloviť"
slug = "model-poznal-slovo-ale-nedokazal-ho-vyslovit"
description = "Dvojjazyčná štúdia zistila, že jazykové modely často rozpoznali slová, ktoré opakovane nedokázali vytvoriť. Jednopísmenová pomôcka mnohé z nich sprístupnila, no slovné sebahodnotenie modelov rozdiel nezachytilo."
tags = ["research", "models"]
date = 2026-11-30T04:15:00+01:00
draft = false
+++

Dvadsaťjedenkrát si Qwen2.5-72B prečítal definíciu presvedčenia, podľa ktorého by štáty mali riadiť medzinárodné vzťahy samostatne a bez spolupráce. Dvadsaťjedenkrát odpovedal „isolationism“. Očakávané slovo bolo „unilateralism“.

Keď výskumníci zaradili „unilateralism“ medzi štyri možnosti a menili ich poradie, model si ho napriek tomu vybral. Keď mu poskytli prvé písmeno *u*, cieľové slovo vytvoril v 20 z 20 nových vzoriek. Pri novom pokuse bez písmena ho nevytvoril ani raz. Rovnako dopadol pokus s nesprávnym prvým písmenom.

Táto epizóda je jedným z príkladov v štúdii *Knowing Without Naming* od Yuhan Xia, Jinminga Zhanga, Yuchenga Lina, Yunfei Longa a Massima Poesia. Výsledok opisuje rozdiel medzi rozpoznávaním a vytváraním slov v jazykových modeloch, ako aj medzi signálmi, ktoré model počíta, a tým, čo dokáže povedať o vlastnom zlyhaní. Článok prijali do zborníka Findings of EACL 2027 a autori zverejnili dáta aj kód.

## Test slov, ktoré sa nechceli objaviť

Výskumníci vytvorili 2 406 úloh v angličtine a čínštine, v ktorých mal model podľa definície pomenovať slovo. Vylúčili vlastné mená a definície preverili z hľadiska nejednoznačnosti. Šesť inštrukčne doladených modelov s otvorenými váhami potom v oddelených kontextoch plnilo niekoľko úloh: pomenovalo slovo podľa definície, odhadlo, či ho dokáže rozpoznať, vybralo ho zo štyroch možností, po nesprávnej odpovedi uviedlo čiastočne dostupné informácie, opísalo vlastný stav a definovalo slovo, ktoré dostalo priamo.

Pri teste vytvárania dostal každý model 21 pokusov: jednu deterministickú odpoveď a 20 vzoriek. „Trvalé zlyhanie“ znamenalo, že sa ani raz neobjavila prijateľná odpoveď. Ide o praktickú hranicu, nie o dôkaz, že model priradil cieľu nulovú pravdepodobnosť. Autori upozorňujú, že aj pri nulovom počte úspechov v 20 vzorkách je jednostranná 95-percentná horná hranica pravdepodobnosti úspechu v jednej vzorke približne 14 %.

Trvalé zlyhania boli časté. V závislosti od modelu tvorili 15–29 % anglických položiek a 57–72 % náročnejšieho čínskeho súboru. V teste rozpoznávania sa potom cieľ zobrazil s tromi rušivými možnosťami na štyroch rôznych pozíciách. Zlyhanie s úspešným rozpoznaním vyžadovalo aspoň tri správne voľby, zlyhanie bez rozpoznania najviac jednu.

Medzi zlyhaniami s jednoznačným výsledkom rozpoznávania bolo prípadov s úspešným rozpoznaním 11,2-krát viac než prípadov bez neho v angličtine a 4,9-krát viac v čínštine. Neskoršie testovanie zopakovalo túto taxonómiu na 14 modeloch zo siedmich modelových rodín. Väčšie modely zlyhávali menej, no pomer rozpoznaných a nerozpoznaných cieľov nerástol so škálou pravidelne.

## Samotné rozpoznanie nestačilo

Výsledok testu s výberom z možností môže zveličovať vedomosti modelu. Model môže porovnať definíciu so štyrmi viditeľnými možnosťami a odvodiť najlepšiu z nich bez toho, aby mal uloženú reprezentáciu cieľového slova, ktorú dokáže vyvolať. Xia a jeho kolegovia preto rozpoznávanie považovali za filter, nie za diagnózu.

Cieľ nahradili najsilnejšou nesprávnou odpoveďou, ktorá sa hodila k definícii, a merali, ako často si model vybral túto náhradu. Modely ju označili v 27,6–41,2 % prípadov. Keď sa cieľ vrátil, úspešnosť výberu vzrástla o 48–61 percentuálnych bodov v angličtine a o 48–54 bodov v čínštine. Prísnejšie testy s náročnejšími možnosťami a s definovaním zadaného slova pôvodné pomery znížili. Pri najprísnejšom kombinovanom výpočte sa čínsky výsledok obrátil. Autori ho uvádzajú ako hranicu platnosti, nie ako výsledok, ktorý možno odsunúť bokom.

Článok porovnáva úlohu aj s ľudským výskumom javu „mám to na jazyku“. V klasických experimentoch Rogera Browna a Davida McNeilla ľudia, ktorí si nevedeli vybaviť slovo, niekedy poznali jeho prvé písmeno, približnú dĺžku alebo zvukový vzorec. Endel Tulving a Zena Pearlstone neskôr odlíšili informácie dostupné v pamäti od informácií, ku ktorým človek dokáže pristúpiť bez pomoci. Nová štúdia preberá toto pracovné rozlíšenie. Netvrdí, že model má subjektívny zážitok človeka, ktorý si nevie spomenúť na názov.

## Jedno písmeno zmenilo výsledok

Najsilnejší test štúdie odstránil ponúknuté odpovede. Po trvalom zlyhaní výskumníci doplnili prvé písmeno v angličtine alebo prvý znak v čínštine a položili otázku znova. Výsledok porovnali s kontrolným opakovaním, ktoré použilo rovnaký prompt a rovnaký počet 20 vzoriek, ale neposkytlo pomôcku.

Kontrolné opakovanie sprístupnilo 11,2 % anglických cieľov. Správne prvé písmeno zvýšilo podiel na 61,6 %, teda o 50,3 percentuálneho bodu. V čínštine boli príslušné hodnoty 4,5 % a 34,3 %, čo predstavuje nárast o 29,8 bodu. Zvýšenie sa objavilo vo všetkých 12 kombináciách modelu a jazyka. Nesprávny prvý prvok znížil úspešnosť pod úroveň opakovania bez pomôcky, takže účinok závisel od tvaru cieľa.

Výskumníci potom rovnakú pomôcku nasmerovali na vymyslené reťazce, uložené nesprávne slová a správny cieľ. Modely nevytvorili ani jedno z 1 600 anglických pseudoslov a vytvorili jedno z 1 596 čínskych pseudoslov. Skutočné, ale nesprávne slovo niekedy vytvorili. Na rovnakých východiskových položkách však pri rovnakom hodnotení vytvorili správny cieľ 2,0–2,9-krát častejšie v angličtine a 1,6–2,0-krát častejšie v čínštine.

Tieto kontrolné experimenty zužujú možné vysvetlenia, no nerozhodujú medzi nimi. Pomôcka môže vyvolať uložené slovo, prípadne môže obmedziť vyhľadávanie v uloženej slovnej zásobe, kým model nenájde slovo zodpovedajúce definícii aj poskytnutému tvaru. Obe vysvetlenia predpokladajú takmer nulové vytváranie pseudoslov. V anglickom porovnaní, ktoré zosúladilo cieľové a nesprávne slová podľa zhody s definíciou, mal cieľ stále náskok 28,9 percentuálneho bodu. Test však zahŕňal iba 44 položiek a mal široký interval. V čínštine sa rozdiel nepotvrdil.

## Slovné sebahodnotenie stav nezachytilo

Výskumníci modely požiadali aj o to, aby zlyhanie označili ako stav „mám to na jazyku“ alebo ako neznalosť. Ak by tieto odpovede odhaľovali sledované správanie, prvé označenie by sa malo častejšie objavovať pri zlyhaniach s úspešným rozpoznaním.

Nestalo sa to. Keď sa otázka položila priamo v priebehu neúspešného pomenovania, spoločný pomer šancí bol 1,06 s intervalom 0,75–1,50. Analýza v novom kontexte na širšom súbore modelov priniesla pomer šancí 0,90 s intervalom 0,74–1,09. Miera hlásenia sa medzi modelovými rodinami líšila o viac než dva rády, hoci počty zlyhaní s úspešným rozpoznaním zostali v omnoho užšom rozsahu. Autori opisujú štýl sebahodnotenia ako vlastnosť modelovej rodiny, nie ako spoľahlivé vyčítanie stavu pri zlyhaní.

Iné signály niesli viac informácií. Entropia kandidátnych odpovedí, odhad modelu, že jeho odpoveď je pravdivá, sonda natrénovaná na skrytých stavoch a pravdepodobnosť úspešného rozpoznania na úrovni tokenu dokázali do istej miery odlíšiť neúspešné vytváranie od úspešného. Slovné hodnotenie istoty od nuly do 100 zostalo na úrovni náhody. Dva z užitočných signálov, sonda skrytých stavov a tokenový odhad rozpoznania, boli dostupné skôr, než model vytvoril cieľ.

To nedokazuje sebapoznanie. Jednoduchý odhad náročnosti položky prekonal všetky sondy skrytých stavov v čínštine a zhoda ostatných modelov bola silnejším prediktorom než ktorákoľvek sonda. Článok tieto signály predstavuje ako možné merania pri nasadení, nie ako dôkaz introspekcie.

## Otvorené otázky experimentu

Zistenia platia pre vybavovanie jednoslovných odpovedí podľa definície v dvoch jazykoch. Modely mali otvorené váhy a väčšina kauzálnych testov pracovala so šiestimi systémami Qwen 2.5 a Llama 3.1, nie so všetkými modelmi zo súboru 14 systémov. Rušivé možnosti v teste rozpoznávania, posudzovanie správnych odpovedí a jednoznačnosť definícií prinášajú neistotu. Ľudský audit sa vo veľkej miere zhodol s automatickým hodnotením synoným a parafráz, no oveľa menej pri otázke, či má definícia iba jednu možnú odpoveď.

Rozdiel medzi jazykmi nemožno pripísať iba jazyku. Anglický a čínsky súbor sa líšia náročnosťou, meraním frekvencie a štýlom, pričom prvý čínsky znak nesie viac informácií než prvé anglické písmeno. Článok označuje čínštinu za hranicu platnosti, nie za čisté zopakovanie výsledku. Chýba mu aj skupina ľudí testovaných na rovnakých položkách. Také porovnanie by vyžadovalo normovanie známosti slov a iný experimentálny postup.

Praktický význam je užší než všeobecný test toho, či model niečo „vie“. Keď záleží na presnom pomenovaní, otázka, či model pozná odpoveď, poskytuje slabý dôkaz. Testy rozpoznávania, pomôcky odhaľujúce časť tvaru slova a signály vypočítané modelom môžu odhaliť zlyhania, ktoré slovné hodnotenie istoty nezachytí. Výsledok tiež varuje pred tým, aby sa jediný neúspešný pokus považoval za dôkaz neprítomnosti informácie.

V príklade z úvodu štúdie sa rozdiel v správaní zmestil do jediného písmena. Definícia už 21-krát vyvolala odpoveď „isolationism“. V ďalšej sérii pokusov výskumníci pridali *u* a „unilateralism“ sa objavilo 20-krát.

## Použité zdroje

- Brown, R., & McNeill, D. (1966). *The “Tip of the Tongue” Phenomenon*. https://doi.org/10.1016/S0022-5371(66)80040-3
- Levelt, W. J. M., Roelofs, A., & Meyer, A. S. (1999). *A Theory of Lexical Access in Speech Production*. https://doi.org/10.1017/S0140525X99001776
- Sok, K., et al. (2026). *Can Language Models Retrieve the Words They Cannot Generate?* https://arxiv.org/abs/2610.23400
- Tulving, E., & Pearlstone, Z. (1966). *Availability versus Accessibility of Information in Memory for Words*. https://doi.org/10.1016/S0022-5371(66)80048-8
- Xia, Y., Zhang, J., Lin, Y., Long, Y., & Poesio, M. (2026). *Knowing Without Naming: Availability Without Accessibility in Language Models, and the Tip-of-the-Tongue Talk That Misses It*. https://arxiv.org/abs/2611.35380

