+++
title = "Prečo programátorský agent čakal aj pri 95 % úspešnosti cache"
description = "Pri opätovnom prehratí 128 relácií doručil smerovač vLLM prvý token o 5,58 sekundy skôr. Pomohlo rozhodovanie o tom, kedy môže vracajúci sa agent využiť obsadený server."
tags = ["agents", "tools", "hardware"]
date = 2026-12-30T04:10:29+01:00
draft = false
slug = "preco-agent-cakal-aj-pri-95-percentnej-uspesnosti-cache"
+++

V štyridsiatom kroku jednej programátorskej relácie dostal server 131 264 tokenov. Z nich 129 408 videl už v predchádzajúcom kroku. Mal takmer celý rozhovor: pokyny, dovtedajšiu prácu agenta aj získané výsledky. Zmenil sa iba koniec. Pre človeka či proces čakajúci na odpoveď to znie nádejne. Záleží však na tom, ktorý server má čas odpovedať.

Tím vLLM-Router skúmal oneskorenie opakovaným prehrávaním práce programátorských agentov. Agent posiela jazykovému modelu postupnosť požiadaviek. Medzitým môže vyhľadať súbor alebo čakať na testy. Po návrate zvyčajne znova pošle celý rozhovor doplnený o výsledok nástroja. Server, ktorý si uchoval medzivýpočty zo spracovania skoršieho textu, ich môže znovu použiť. Smerovač má preto dôvod poslať vracajúceho sa agenta práve k tejto kópii modelu.

Pri jednotlivej požiadavke má také rozhodnutie dobrý dôvod. Ak sa po dokončení testov k tomu istému serveru vráti viacero agentov, situácia sa mení. Každý nájde potrebný medzivýpočet. Každý sa aj tak zaradí do radu. Iný server môže mať voľnú kapacitu, no presun by znamenal opätovné spracovanie časti starého rozhovoru.

## Čo sa deje medzi požiadavkami

Tím v záťaži AgentX s dlhými kontextmi napočítal 28 051 prestávok medzi krokmi. Takmer štyri z piatich trvali najviac desať sekúnd. O niečo viac než desatina bola dlhšia ako minúta, ale na tieto dlhé prestávky pripadalo takmer deväť desatín všetkého času medzi krokmi. Ponechať miesto každému agentovi, ktorý sa odmlčí, by uľahčilo väčšinu rýchlych návratov. Pri najdlhších prestávkach by však kapacita zostávala nevyužitá.

Aj presun každej vracajúcej sa požiadavky do najkratšieho radu má svoju cenu. V simulácii zostalo pri relácii na jedinej replike mimo lokálne rozpoznaného začiatku textu 3,1 % vstupu. Striedanie štyroch replík zvýšilo tento podiel na 11,2 %. Medzivýpočty v klastri stále boli. Nachádzali sa však na inom stroji než na tom, ktorý mal práve vybaviť požiadavku.

Smerovač zavádza jednotku práce, ktorá pretrvá aj po skončení jednotlivej požiadavky. Aplikácia označí súvisiace požiadavky ako súčasť jedného programu. Plánovač môže program prijať, počas volania nástroja mu krátko držať miesto, pozastaviť ho a neskôr znovu zvážiť jeho prijatie. Podľa príručky je tento režim voliteľný. Požiadavky bez príslušných metadát sa smerujú bežným spôsobom.

Nový program môže pred pridelením k stroju čakať v spoločnom rade. Smerovač tak môže meniť rozhodnutie podľa aktuálnej záťaže. Keď aktívny program zavolá nástroj, plánovač z jeho histórie odhadne, dokedy sa oplatí držať mu miesto. Predvolený horný limit je desať sekúnd. Pri nedostatku histórie môže program pozastaviť ihneď. Uvoľnenie logického miesta samo osebe nedáva pokyn vymazať uložený rozhovor. Fyzické bloky pamäte spravuje nástroj osobitne.

## Čo sa zlepšilo pre klienta

V porovnaní, ktorým tím otvoril správu, využívalo 128 súbežných relácií 16 GPU Nvidia H20-3e. Na obslužných replikách prebiehalo spracovanie zadania aj generovanie odpovede. Pri verzii smerovača 0.1.15 čakala priemerná požiadavka v rade vykonávacieho nástroja 19,58 sekundy. Pri experimentálnom zostavení tím odhaduje 14,14 sekundy spolu v rade brány aj nástroja. Treba rátať oba, pretože plánovač môže presunúť čakanie na skoršie miesto bez toho, aby ho odstránil.

Klient poskytol meranie nezávislé od umiestnenia radu. Priemerný čas do prvého tokenu klesol z 21,23 na 15,65 sekundy. Úspešnosť vyhľadania začiatku textu vo vyrovnávacej pamäti zostala pri oboch behoch približne 95 %. Prehľad sledujúci iba toto percento by nezachytil najviditeľnejšiu zmenu pre človeka čakajúceho na prvé slová.

Čakanie na celú odpoveď ukázalo inú časť výsledku. Priemer klesol zo 70,68 na 69,47 sekundy. Výstupná priepustnosť sa zmenila o 0,14 %. Ide o vlastné prehrávanie záťaže projektu na konkrétnom hardvéri a experimentálnom softvéri vrátane úprav pracovných procesov. Z výsledku nemožno všeobecne prepočítavať úspešnosť vyhľadania v pamäti na ušetrené sekundy. Pri štyridsiatom kroku agenta vyrovnávacia pamäť odpovedala na otázku, koľko práce môže server znovu využiť. Prvý token ukázal, kedy server skutočne začal odpoveď doručovať.

## Použité zdroje

- SemiAnalysis (2026). *AgentX Harness*. https://github.com/SemiAnalysisAI/agentx-harness/tree/agentx-v1.0.14
- vLLM Project (2026). *Program scheduling*. https://github.com/vllm-project/router/blob/main/docs/program_scheduling/program-scheduling.md
- vLLM-Router team (2026). *Agent-aware scheduling*. https://vllm.ai/blog/2026-12-28-vllm-router-agent-aware-scheduling
