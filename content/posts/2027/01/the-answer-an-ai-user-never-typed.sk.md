+++
title = "Odpoveď, ktorú simulovaný používateľ nenapísal"
description = "Agent ponúkol tri formáty súboru. Človek si vypýtal štvrtý. Tri modely pri zopakovaní rozhovoru vybrali Word a odhalili slabé miesto simulácií používateľov."
tags = ["research", "agents"]
date = 2027-01-01T04:00:00+01:00
draft = false
slug = "odpoved-ktoru-simulovany-pouzivatel-nenapisal"
+++

Agent ponúkol tri spôsoby odovzdania práce. Mohol vytvoriť dokument vo Worde, napísať súbory v Markdowne alebo pripraviť zvukový komentár. Človek pri klávesnici napísal štyri písmená: html. Keď výskumníci predložili rovnaký rozhovor trom modelom v úlohe používateľa, každý vybral dokument vo Worde. Všetky tri odpovedali na otázku. Ani jeden si nevypýtal súbor, ktorý človek chcel.

Zihan Chen a kolegovia zo Stevens Institute of Technology, Columbia University a University of Massachusetts Boston vybrali príklad zo skutočného rozhovoru. V preprinte z 30. decembra skúmajú situáciu, keď agent napíše otázku, vyberie ponúkané možnosti a ďalší model zahrá človeka, ktorý má odpovedať. Pre tímy testujúce asistentov je to lákavé usporiadanie. Môžu zopakovať tisíce rozhovorov bez náboru tisícov ľudí. Ústretový partner však môže aj nevhodne položenú otázku vykresliť ako dobrú.

## O čom rozhodne kliknutie

Tím zhromaždil 21 289 spresňujúcich otázok položených viac než 3 000 ľuďom. Jedna skupina verejných záznamov zachytávala vývojárov otvoreného softvéru pri práci s programátorskými asistentmi. Druhá zachytávala bežných používateľov. V záznamoch zostalo niečo, čo by sa zo samotného prepisu viet modelu mohlo vytratiť: aké možnosti ponúklo rozhranie, na ktorú človek klikol a či do voľného poľa napísal vlastnú odpoveď. Kliknutie na druhú možnosť trvá rovnako krátko ako na prvú. Projektu však môže dať iný smer.

Rozdiel je dôležitý, keď produktový tím zisťuje, či malo prerušenie práce zmysel. Asistent, ktorý sa spýta na neznámu preferenciu, môže jedinou otázkou získať zásadnú informáciu. Asistent, ktorý opíše už naplánovaný postup a dostane kliknutie na prvú možnosť, možno získal povolenie, uistenie alebo len veľmi málo. Ak tím sleduje iba dokončené úlohy, oba rozhovory môžu vyzerať rovnako. Výskumníci sa preto vrátili k tomu, čo ľudia skutočne odpovedali.

Vývojári potvrdili prvú možnosť v 59 % otázok. V 31 % usmernili asistenta inak a v 10 % zostala otázka otvorená. Pri bežných používateľoch vyšli podiely inak: 33 % potvrdení, 46 % zmien smeru a 21 % otvorených otázok. Tím, ktorý ladí asistenta iba podľa kliknutí vývojárov, by mohol považovať potvrdenie za bežný výsledok a prehliadnuť najväčšiu skupinu odpovedí ostatných. Ani pridelenie rovnakej váhy každému vývojárovi túto časť výsledku výrazne nezmenilo, hoci desať najaktívnejších vývojárov dostalo vyše štvrtiny otázok.

## Odpoveď mimo ponuky

Výber druhej ponúknutej možnosti aj napísanie úplne novej odpovede menia postup asistenta. Pre hodnotiteľa je však medzi nimi dôležitý rozdiel. Druhá možnosť už patrila medzi riešenia, ktoré agent predvídal. Voľné pole môže priniesť požiadavku, s ktorou agent vôbec nepočítal. Mlčanie je zase iný prípad. Aplikácia možno musí čakať, vynechať krok alebo pokračovať s predvolenou možnosťou, ktorú dokáže zdôvodniť. Simulátor, ktorý vždy na niečo klikne, tieto situácie takmer netestuje.

Chenov tím predložil vzorku pozorovaných otázok trom modelom Claude. V tejto vzorke vývojári napísali niečo iné alebo neodpovedali v 17 % prípadov. Bežní používatelia to urobili v 34 %. Pri modeloch zastupujúcich ľudí dosiahol najvyšší podiel 4 %. Modely mali k dispozícii rozhovor pred otázkou. V niektorých podmienkach výskumníci poskytli aj informácie, ktoré agent bežne nemá, napríklad neskoršie vyjadrenia človeka či frekvenciu odpovedí mimo ponuky. Ani oznámenie podielu, ktorý mal model napodobniť, nepriblížilo jeho jednotlivé voľby rozdeleniu ľudských odpovedí.

Daeheon Jeong a kolegovia už skôr skúmali, prečo asistent obsadený do úlohy používateľa zostáva nezvyčajne ochotný. Sledovali rozdiely vnútri modelov, keď ten istý dialóg dostali raz z pohľadu asistenta a raz z pohľadu používateľa. Úpravou získaného signálu dokázali posilniť správanie pripomínajúce používateľa. Mohli ho však aj zveličiť a prekryť individuálny profil, ktorý mala simulácia napodobniť. Model s pokynom byť menej ústretový sa môže stať rovnako nevierohodným zákazníkom v opačnom smere.

## Keď otázka zmení zadanie

Nová štúdia meria niečo užšie a ľahšie overiteľné než dojem, či simulovaná osoba pôsobí skutočne. Pri rovnakej ponuke v rovnakom kontexte počíta rozhodnutia, ktoré ponuka nepredvídala. Autori zverejnili kód a tabuľky odpovedí, takže hodnotiteľ môže rozlíšiť človeka, ktorý uprednostnil inú ponúknutú možnosť, od človeka s novou požiadavkou. Samotný podiel prvých možností by tieto prípady zmiešal. Počítanie iba opustených úloh by prehliadlo človeka, ktorý zostal, napísal štyri písmená a zachránil výsledok.

Záznamy majú svoje hranice. Prvá ponuka agenta je rozumný odhad toho, čo by urobil bez odpovede. Pri zodpovedanej otázke však výskumníci nemôžu spätne sledovať toho istého agenta pri tej istej úlohe bez odpovede. Navrhujú pokus, pri ktorom by náhodne vybrané otázky používateľovi nepoložili. Tím by mohol zmerať, či zásah človeka zmenil výsledok a či sa agent opravou riadil. Zverejnené podiely opisujú zaznamenané rozhovory v dvoch skupinách a neurčujú všeobecnú frekvenciu, s akou sa má asistent pýtať.

V inom rozhovore sa agent vývojára spýtal, ako zaobchádzať s opakujúcou sa otázkou. Ponúkol náhradu z programu alebo vynechanie kola. Všetky tri modely vybrali náhradu. Vývojár v odporúčaní našiel čosi použiteľné a spýtal sa, či by na jeho základe mohli preformulovať pôvodnú otázku. Ponuka dodala podklad. Tretiu možnosť doplnil človek.

## Zdroje

- Chen, Z., Zhu, D., Li, Z., & Zheng, L. N. (2026). *Asking or Confirming? How People and Simulated Users Answer AI Agents’ Clarifying Questions*. https://arxiv.org/abs/2612.49042
- Chen, Z., et al. (2026). *Asking or Confirming?* Kód a tabuľky odpovedí. https://github.com/ZihanChen1995/asking-or-confirming
- Jeong, D., et al. (2026). *Investigating Assistant Bias in LLM User Simulators Using a Role Vector*. https://aclanthology.org/2026.findings-emnlp.2426/
