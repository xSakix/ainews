+++
title = "Prečo programovací agent nenájde výsledok kontroly kódu"
description = "Test pamäte rozlišuje dva dôvody, prečo programovací agent nenájde odpoveď. V jednom prípade sa doklad stratí ešte skôr, než ho môže posúdiť model, ktorý zoraďuje výsledky."
tags = ["agents", "research", "tools"]
date = 2026-12-10T06:24:48+01:00
draft = false
slug = "preco-programovaci-agent-nenajde-vysledok-kontroly-kodu"
+++

V správe číslo 341 je výsledok kontroly kódu. Test mal overiť priebežnú aktualizáciu, no vytvoril volanie, ktorého výsledok už bol hotový. Kontrolujúci označil príslušné riadky aj revíziu kódu. Kto by sa k práci vrátil po niekoľkých týždňoch, zrejme by si spomenul na funkciu. Po zmene číslo 108 sa dalo kliknúť na záznam postupu modelu. Ani jeden z týchto poznávacích znakov sa v správe s vysvetlením chyby nenachádza.

David Corvoysier na tejto výmene vysvetľuje problém s pamäťou programovacích agentov. Slová, podľa ktorých človek spozná úlohu, oddeľuje od výsledku kontroly šestnásť správ s volaniami nástrojov a ich výstupmi. Archív môže obsahovať celú reláciu do posledného bajtu a napriek tomu vznikne dojem, že sa výsledok stratil. Vývojár sa pýta na funkciu. Vyhľadávaču by pomohli slová opisujúce počiatočné podmienky testu.

## Na čo sa človek po čase naozaj opýta

Corvoysier postavil skúšku recall-eval na rozdiele medzi tým, čo si človek zapamätá, a tým, čo stroj zaznamená. Otázky sa týkajú rozhodnutia, skúmanej veci alebo výsledku. Člen tímu, ktorý hľadá staršie rozhodnutie, si málokedy pamätá presnú vetu, ktorou ho niekto oznámil. Keby si ju pamätal, možno by nástroj na vyhľadávanie v pamäti ani nepotreboval.

Otázka pomenuje predmet, no neprezradí odpoveď. Pravidlá obmedzujú aj to, koľko slov môže mať zadanie spoločných s dokladom. Za správny výsledok sa ráta pôvodná správa aj neskoršia pasáž, ktorá jej zistenie zopakuje. Správa ku commitu tak môže dostať rovnaký bod ako samotná kontrola kódu. Zodpovedá to spôsobu, akým vzniká softvér. Najzrozumiteľnejší záznam o rozhodnutí často niekto napíše až po tom, čo rozhodnutie padlo.

Súbor obsahuje 676 otázok v šiestich skupinách. Štyri vychádzajú zo skutočných relácií pri programovaní. Dve kontrolné skupiny používajú tie isté rozhovory o programovaní v angličtine a čínštine, bez volaní nástrojov. Rovnaký obsah rozhovorov poskytuje spoločný základ na porovnanie jazykov. Vyhľadávač môže dobre zvládať rozhovory o programovaní a pritom mať ťažkosti so záznamom, ktorý vznikne pri samotnej práci.

## Kde sa odpoveď stratí

Základný postup má dve časti. Vyhľadávanie podľa slov vyberie tridsať správ. Druhý model prečíta užší výber, posúdi súvis každej správy s otázkou a vráti najlepších osem. Vývojár nespokojný s výsledkom môže siahnuť po silnejšom druhom modeli. Ak správna odpoveď skončila deviata, zmena môže pomôcť. Ak ju prvý krok nezaradil ani medzi tridsať kandidátov, druhý model ju vôbec neuvidí.

Kontrolné rozhovory rozdiel pekne ukázali. Pri ShareGPT zaradil systém po preusporiadaní odpoveď medzi prvých osem výsledkov pri 96 % otázok. V záznamoch programovania odpoveď pri 19 až 33 % otázok chýbala už v pôvodnom užšom výbere. Dva systémy tak môžu dosiahnuť rovnaké slabé skóre, hoci každý potrebuje inú úpravu. Jednému pomôže zmena poradia. Druhý musí inak vymedziť úsek textu, v ktorom hľadá.

Alternatíva s názvom funes vytvára index relácií lokálne a k nájdeným pasážam pripája ich pôvod. K zhode vie pridať aj susedné časti rozhovoru. Ak nástroj odpovie inými slovami, než použil človek v pokyne, spoločný úsek môže obnoviť súvis medzi nimi. V zverejnených porovnaniach pridalo pripojenie okolitých správ pri programovaní 15 až 30 percentuálnych bodov, pri bežnom rozhovore najviac jeden. Tento rozdiel vysvetľuje prínos spoločného úseku lepšie než celkové umiestnenie nástroja v rebríčku.

## Čo stojí dlhší výsledok

Jeden výsledok môže obsahovať viac správ, a tým vzniká ďalší problém s meraním. Ak by jediným cieľom bolo niekam zahrnúť odpoveď, nástroj by mohol vrátiť celý záznam. Dosiahol by dokonalé skóre, no ďalší agent by stále musel nájsť užitočnú vetu sám. Starý záznam by mu navyše zabral miesto potrebné na čítanie aktuálnych súborov, nových pokynov aj vysvetlenie vlastného rozhodnutia.

Hodnotiaci skript preto uvádza popri počte zodpovedaných otázok aj veľkosť výsledku. V jednom verejnom behu našiel funes doklad medzi ôsmimi výsledkami pri 87 zo sto otázok, ale iba pri 38 ho umiestnil na prvé miesto. Mediánová dĺžka odpovede bola 15 656 znakov. Pre vývojára, ktorý rozhoduje, koľko histórie má agent dostať, opisujú tieto tri čísla rozdielne situácie. Aj doklad uprostred dlhého výberu má cenu. Rozhodujúca pasáž na prvom mieste však ušetrí ďalšie hľadanie.

Corvoysier ladil funes na tých istých otázkach. Úspešnosť od 82 do 92 % v jednotlivých súboroch preto ukazuje, čo návrh dokáže nájsť v známom materiáli. Vývojársky tím, ktorý ho zvažuje pre súkromný repozitár, by získal iný druh poznatku, keby si vyčlenil skutočné otázky ešte pred ladením. Nevydarené zostavenie programu, zamietnutý návrh aj dohodnutá výnimka z pravidla zanechajú rozličné stopy dokonca aj v archíve jediného tímu.

Pri kontrole zmeny číslo 108 môže výsledok s názvom funkcie nasmerovať vývojára do správnej časti archívu. Potrebuje však presnejší doklad. Test priradil hotový výsledok volaniu, ktoré malo ešte len prebiehať. Z tejto vety ďalší človek pochopí, čo treba zmeniť. A odstup medzi ňou a názvom funkcie už možno pri skúšaní pamäte zohľadniť.

## Zdroje

- Corvoysier, D. (2026). *Can Your Agent’s Memory Find the Answer?* https://huggingface.co/blog/recall-eval
- Corvoysier, D. (2026). *Funes recall evaluation results*. https://huggingface.co/datasets/dacorvo/funes-recall-eval
- Hugging Face (2026). *Funes*. https://github.com/huggingface/funes
- Hugging Face (2026). *Recall-eval*. https://huggingface.co/datasets/huggingface/recall-eval
