+++
title = "Ako neurónová sieť rozpozná poškodenú váhu"
description = "Astronómovia z Berkeley naučili malé siete obnovovať poškodené čísla z okolitých hodnôt. Pri simulovaných poruchách približne zdvojnásobili interval do potrebnej obnovy pamäte."
tags = ["research", "hardware"]
date = 2026-12-26T04:04:05+01:00
draft = false
slug = "ako-neuronova-siet-rozpozna-poskodenu-vahu"
+++

Častica preletí pamäťovým čipom. Jeden uložený bit sa zmení a neurónová sieť pri ďalšom čítaní z tej istej adresy dostane iné číslo. Program môže výpočet dokončiť a vrátiť predikciu, ktorá vyzerá celkom bežne. Pri novom meraní na kozmickej lodi nikto nedodal správnu odpoveď, s ktorou by sa dala porovnať.

Takýto sled udalostí opisujú Peter Ma a Joshua Bloom z katedry astronómie v Berkeley v decembrovom texte o tréningu sietí pre vesmír. Inžinieri už dlho chránia pamäť pred žiarením. Astronómovia skúmali, aké stopy by mohli zostať v samotnom poškodenom modeli. Dokázali by ďalšie čísla v riadku váh napovedať procesoru, ktorému číslu neveriť, a potom pomôcť vypočítať použiteľnú náhradu?

Otázka je aktuálnejšia, keďže firmy navrhujú počítače na prevádzku na obežnej dráhe. Ma a Bloom poukazujú na oznámenie spoločnosti NVIDIA o vesmírnej výpočtovej platforme so SpaceX. Vo vlastnom októbrovom článku testovali oveľa menšie systémy. Najvýpovednejším výsledkom je časový interval. Ako dlho dokázala kvantovaná sieť pri simulovaných poruchách vytvárať predikcie v stanovenej tolerancii chyby, kým bolo potrebné obnoviť pamäť?

## Vzor naučený pred štartom

Radič pamäte a natrénovaná sieť majú o tých istých číslach rôzne informácie. Radič s bežným samoopravným kódom dokáže opraviť jeden zmenený bit v chránenom slove a odhaliť dva. Častica však môže narušiť zhluk buniek. Pri vrstvení pamäťových čipov nad seba, ako vo vysokopriepustnej pamäti, môže preletieť viacerými vrstvami. Bežný hardvér na malých družiciach vôbec nemusí mať opravu chýb.

Metóda z Berkeley začína skôr, kým sa čísla ešte len učia. Tréning odmeňuje sieť za plnenie úlohy a penalizuje váhy a medzivýsledky, ktoré sa príliš vzdialia od zvoleného matematického podpriestoru. Medzi položkami vektora tak vzniknú vzťahy použiteľné aj po nasadení. Procesor dokáže znova vypočítať bázu určujúcu podpriestor bez uloženia ďalšej neporušenej kópie siete.

Jednoduchou analógiou je stĺpec meraní, ktoré bežne sledujú hladkú krivku. Ak jedna hodnota vyskočí a ostatné stále opisujú krivku, okolité merania nesú informáciu o chýbajúcej hodnote. Výskumníci pri tréningu zavádzajú vzťah práve preto, aby mal procesor oporu pri jej odvodení. Voľne trénovaná sieť by nezvyčajnú súradnicu mohla používať z dobrého dôvodu. Úprava iba na základe nezvyčajnosti by zaviedla novú chybu.

## Prečo si oprava vyžaduje dva prechody

Pri prvom prechode procesor premietne vektor do očakávaného podpriestoru a porovná rekonštrukciu s načítanými hodnotami. Veľký rozdiel sústredený do niekoľkých položiek je dôvodom na bližšiu kontrolu. Pri bežnom rozptyle malých rozdielov zostane riadok nedotknutý. Porovnanie možno vykonať počas výpočtu predikcie bez čakania na dodatočné pozorovanie správneho výsledku.

Bolo by lákavé použiť prvú rekonštrukciu ako opravený riadok. Vypočítala sa však zo všetkých údajov v riadku vrátane poškodenej položky. Pri premietaní sa súradnice kombinujú. Jediné chybné číslo tak môže preniesť časť chyby do viacerých správnych hodnôt. Prvý prechod našiel podozrivú položku, ale ešte nedodal dôveryhodnú náhradu.

V druhom prechode majú označené položky pri odhade menšiu alebo nulovú váhu. Informácie na rekonštrukciu poskytujú zachované súradnice a procesor nahrádza iba podozrivé hodnoty. Rozdiel je podstatný, hoci obe operácie možno opísať ako premietnutie do rovnakého podpriestoru. V jednom prípade sa chybné číslo podieľa na výpočte vlastnej náhrady. V druhom odhad vychádza z údajov, ktoré poruchu prečkali.

## Čo znamená dvojnásobný interval

Ma a Bloom použili šesť regresných testov. Toleranciu vyjadrili nárastom odmocniny zo strednej kvadratickej chyby, ktorá meria veľkosť odchýlok číselných predikcií od cieľových hodnôt. Pri povolenom náraste o 5 % sa medián intervalu medzi obnoveniami pamäte predĺžil na 2,04-násobok intervalu bez ochrany. Pri testovanom bežnom kóde išlo o 1,62-násobok. Po rozšírení tolerancie na 50 % dosiahli príslušné pomery 1,96 a 1,07. Tieto pomery opisujú simuláciu za určených podmienok. Prevádzkovateľovi nepovedia, koľko hodín vydrží konkrétna družica.

V samostatnom porovnaní zostal natrénovaný model rovnaký a výskumníci iba zapínali a vypínali opravu. Tým oddelili dve možné vysvetlenia lepších predikcií. Sieť sa mohla jednoducho naučiť znášať poruchy, prípadne ďalší prínos poskytla rekonštrukcia hodnôt. Zapnutie opravy znížilo integrovanú mieru dodatočnej chyby autorov približne o ďalších 23 %. Záleží na tom, ktorý údaj sa cituje. Percento opisuje nahromadenú dodatočnú chybu, kým hlavný pomer meria čas po dosiahnutie zvoleného prahu.

Inžinier zodpovedný za let by aj naďalej musel rozhodnúť, ako často obnovovať pamäť a či po použití zapísať rekonštruovanú hodnotu späť. Testy neriešia ani jednu z týchto otázok a otvorené zostáva aj rozšírenie metódy na väčšie siete. V pokuse z Berkeley sa zmenil okamih tesne po prečítaní pamäte. Skôr než poškodené číslo vstúpilo do ďalšej predikcie, sieť ho dokázala porovnať so zvyškom riadka.

## Použité zdroje

- Ma, P., & Bloom, J. S. (2026). *Hardening Neural Networks for Space*. https://bair.berkeley.edu/blog/2026/12/22/hardening-intelligence/
- Ma, P. X., & Bloom, J. S. (2026). *A Radiation-Hardened, Fault-Aware Quantized Neural Network That Self-Heals*. https://arxiv.org/abs/2610.27621
- NVIDIA (2026). *NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX*. https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex
