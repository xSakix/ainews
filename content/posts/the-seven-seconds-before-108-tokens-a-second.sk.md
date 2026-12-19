+++
title = "Sedem sekúnd pred rýchlosťou 108 tokenov za sekundu"
description = "Vývojár spustil 95-miliardový model Mistralu na jednej RTX 3090. Záznamy meraní ukazujú, prečo čakanie na prvé slovo vypovedá o niečom inom než rýchlosť ďalších 128 tokenov."
tags = ["models", "projects"]
date = 2026-12-19T04:05:13+01:00
draft = false
slug = "sedem-sekund-pred-rychlostou-108-tokenov-za-sekundu"
+++

V teste, ktorý sa dostal na titulnú stránku Hacker News, musel počítač prečítať úryvok, kým mohol napísať prvé slovo. Úryvok sa opakoval, až kým nezaplnil 4 096 tokenov. Išlo o stolový počítač s Windowsom a jedinou kartou RTX 3090. Vývojár vystupujúci pod menom V3sr uviedol pri odpovedi 107,92 tokenu za sekundu. Čas čítania otázky do merania nezahrnul.

Vynechanie času je zdokumentované v tabuľke meraní. Nižšie na tej istej stránke je aj druhý údaj. Nastavenie s najrýchlejším generovaním v prvej verzii čítalo vstup rýchlosťou 576 tokenov za sekundu. Pri tejto rýchlosti počítač číta úryvok niečo vyše sedem sekúnd. Vygenerovanie 128 tokenov by potom pri uvádzanej rýchlosti trvalo asi 1,2 sekundy. Výpočet ilustruje dva druhy čakania, nejde o nezávislé meranie celého behu.

## Kde sa nachádzajú ostatné váhy

Mistral 5 Nano má 95 miliárd parametrov. Verzia použitá vo veľkej časti testov zaberá 49,72 GiB. Grafická karta má 24 GB pamäte. Čitateľovi môže napadnúť, či vývojár nezabudol v zozname výbavy na druhú kartu. Pokus umožňuje súčiastka na druhej strane konektora. Počítač má 64 GB bežnej operačnej pamäte, z ktorej približne 44,6 GiB zaberajú váhy expertov modelu.

Model so zmesou expertov vyberá pri spracovaní tokenu, ktorých expertov použije. Celá zbierka musí byť niekde dostupná. Na konkrétnom výpočte sa však zúčastní len vybraná časť. Projekt drží vyrovnávaciu pamäť na GPU a zvyšok ponecháva v operačnej pamäti, odkiaľ ho môže preniesť. Namiesto celkovej kapacity grafickej pamäte tak rozhoduje bezprostrednejšia otázka. Budú správne váhy na karte včas?

Smerovač už pozná vybraných expertov, kým ešte prebieha iná časť výpočtu. Oprava využije tento interval na začatie prenosu cez PCIe. V porovnaní vývojára zostala úspešnosť nájdenia váh vo vyrovnávacej pamäti v oboch prípadoch 85,24 %. Po zapnutí načítania vopred vzrástlo generovanie zo 62,95 na 69,64 tokenu za sekundu. Výsledok je zaujímavý práve preto, že sa úspešnosť pamäte nezmenila. Väčšia časť čakania prebehla súbežne s inou prácou.

## Tri rýchlosti pre troch používateľov

Hlavný údaj je medián troch krátkych generovaní. Projekt uvádza aj 158,34 tokenu za sekundu pri úprave kódu po zahriatí a 209,08 pri ôsmich súbežných požiadavkách. Sú to odpovede na tri rozdielne otázky. Programátor upravujúci známy kód môže využiť opakované sekvencie a už naplnenú pamäť. Prevádzkovateľa služby pre osem ľudí zaujíma celkové množstvo vykonanej práce. Posledné číslo sčíta výstup všetkých ôsmich používateľov a až potom ho vydelí uplynutým časom.

Aj na rovnakom počítači mení výsledok iný dokument. Pri kontexte s 32-tisíc tokenmi zvýšila novšia oprava rýchlosť generovania zo 67,63 na 79,33 tokenu za sekundu. Väčší posun nastal pri čítaní. Spracovanie vstupu bolo pri skúmaných dĺžkach 3,6- až 4,2-krát rýchlejšie. Vývojár, ktorý vloží dlhý súbor a chce krátku odpoveď, si to môže všimnúť skôr než ďalších desať tokenov za sekundu po rozbehnutí výstupu.

Niektoré skratky majú svoju cenu. Návrhový model môže ponúknuť niekoľko tokenov, ktoré cieľový model skontroluje. Pri odmietnutí návrhu musí program obnoviť stav zodpovedajúci prijatej predpone. Projekt vracia tento stav priamo v pamäti. Záznamy obsahujú aj zmeny, ktoré sa neoplatili. Jedno nastavenie návrhov pri 32-tisíc tokenoch znížilo podiel prijatých tokenov zo 69,48 % na 58,55 %. Aj návrh, ktorý cieľový model neskôr odmietne, zabral čas na vytvorenie a kontrolu.

## Čo potvrdili kontroly výstupu

Rýchly model, ktorý nebadane zmení odpoveď, sa hodnotí ťažšie než pomalý. Vývojár porovnával pravdepodobnosti ďalšieho tokenu s referenciou na 32 úsekoch WikiText-2, každý mal 512 tokenov. Priemerná divergencia dosiahla podľa merania 0,00211 pre Q8_0 a 0,00475 pre Q6_K. Údaje opisujú zhodu na konkrétnom súbore textov. Ani jeden neurčuje, ako dobre model upraví náročný program alebo dodrží pokyny v dlhom rozhovore.

Projekt zaznamenáva aj medzery v kontrole. Pri jedenástich z dvanástich nastavení v jednej tabuľke chýbajú uložené odtlačky výstupov. Všetkých dvanásť našlo určený úryvok vložený do polovice kontextu. Jediná ukážka zachovaná v zázname však obsahuje aj text navyše. Nájdenie úryvku dokazuje, že bol dostupný. Až porovnanie celých výstupov by odpovedalo, či optimalizácia zachovala aj všetko ostatné.

Pre záujemcu o zopakovanie merania je verejný zápisník pozvánkou s dôležitou podmienkou. Počíta s RTX PRO 6000 Blackwell s 96 GB. Meranie prebehlo na RTX 3090 s konkrétnou revíziou llama.cpp a samostatnou opravou. Zápisník predvedie softvér, ale väčšia karta mení pamäťové obmedzenie, vďaka ktorému bol výsledok stolového počítača zaujímavý. Pri pôvodnom stroji tak v tabuľke stále stoja za pozornosť dva riadky. Jeden ukazuje tempo vznikajúcej odpovede, druhý čas potrebný na prečítanie úryvku.

## Zdroje

- https://github.com/V3sr/chonk.cpp
- https://github.com/V3sr/chonk.cpp/blob/main/docs/receipts/rtx3090_arm_e_100tps_finisher_receipt.json
- https://github.com/ggml-org/llama.cpp/pull/35028
