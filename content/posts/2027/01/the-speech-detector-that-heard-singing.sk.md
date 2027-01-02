+++
title = "Detektor reči, ktorý počul spev"
description = "Detektor s veľkosťou 18 KiB v jednej skúške prekonal neurónový model, na reálnych nahrávkach zaostal. Čistý hlas zamenený za spev autorom ukázal príčinu chyby."
tags = ["research", "projects"]
date = 2027-01-02T04:05:09+01:00
draft = false
slug = "detektor-reci-ktory-pocul-spev"
+++

Čistá nahrávka hlasu dala detektoru viac práce než zašumená verzia toho istého materiálu. V čistej ukážke označil program reč iba v 15,3 % prípadov. Za najpravdepodobnejšie vysvetlenie považoval spev. Výskumníci videli čísla, ktoré ho k tomu priviedli, a tak vyskúšali pokus, ktorý by v uzavretej rečovej službe urobili len ťažko. Čistú ukážku ponechali a vybrané merania nahradili hodnotami zo zašumenej verzie.

Jiasheng Zhuang, Yuan-Hang Zhang a Xinghan Chen opisujú pokus v decembrovom preprinte o code-vad, priebežnom detektore rečovej aktivity. Jeho úloha patrí v hlasovom rozhraní k tým najmenej viditeľným. Skôr než rozpoznávač premení vetu na slová, musí niečo rozhodnúť, ktoré úseky zvukového toku môžu obsahovať hovorenú reč. Code-vad rozhoduje o desaťmilisekundových úsekoch pomocou knižnice v jazyku C, ktorá po odstránení pomocných symbolov zaberá 17,9 KiB. Systém ju môže spustiť bez načítania prostredia pre neurónové siete.

## Desať milisekúnd naraz

Detektor môže urobiť dva druhy chýb. Ak prepustí hluk pozadia, ďalšia časť systému musí spracovať zvuk, ktorý nikto nezamýšľal ako pokyn. Ak zablokuje vstup počas reči, chýbajúca slabika sa k rozpoznávaču vôbec nemusí dostať. Tím môže jednu chybu obmedziť jednoducho tým, že pripustí viac chýb druhého druhu. Samotné tvrdenie o presnosti sa preto ťažko vykladá. Záleží na zvolenom prahu aj na tom, aké zvuky pri meraní zaznievali.

Jednoduchý prah hlasitosti by si zvlášť zle poradil so šepotom a hlučným ventilátorom. Autori preto zvuk opisujú pomocou vzorcov, ktoré sa menia rôznou rýchlosťou. Merajú vlastnosti výšky tónu, harmonickej štruktúry a pohybu signálu. Merania skombinujú a porovnajú s akustickými triedami. Program tak má viac než jednu predstavu o tom, ako má hovorená reč znieť. Tichú reč, reč s ozvenou aj rozhovor môže k rovnakému konečnému rozhodnutiu priradiť rôznymi cestami.

V prispôsobenej časti je trinásť tried, šesť pre hovorenú reč a sedem pre ostatné zvuky. Patria medzi ne spev, smiech, hudba aj hučanie. Rozdelenie vychádza z toho, čo má aplikácia počuť. Spevák aj hovoriaci používajú ľudský hlas. Systém čakajúci na začiatok repliky má dôvod rozlišovať medzi nimi. Pri čistej nahrávke z úvodného pokusu klasifikátor zlyhal práve v tomto rozlíšení.

Pri takto malej implementácii sa pri opise núka zavádzajúca skratka. Učenie tu má svoje miesto. Program obsahuje 857 prispôsobených parametrov, hoci spracovanie signálu je zapísané v čitateľnom kóde v jazyku C a pri behu nevyužíva neurónovú sieť. Pre vývojára je dôležité, čo musí dodať spolu s aplikáciou. V porovnaní veľkostí v práci má očistená knižnica menej než stotinu veľkosti samotných váh Silero v5. Pri porovnaní celých inštalácií vyjde iný pomer, pretože výpočtové prostredie môže aplikácia využívať aj na ďalšie úlohy.

## Poradie sa mení s nahrávkou

Autori porovnali svoj detektor so Silero v5 a TEN VAD, dvoma dostupnými systémami určenými na rovnakú úlohu. Na vývojovej časti dát nastavili na porovnanie spoločnú mieru vynechanej reči 5 %. Pri nej dosiahol code-vad mieru falošných poplachov 7,8 %, Silero približne 8,9 % a TEN asi 25 %. Vývojár, ktorému záleží na množstve nežiadaného zvuku postúpeného ďalšej časti systému, tomuto meraniu porozumie aj bez znalosti vnútra troch programov. Dostáva odpoveď na konkrétnu otázku pri určitom nastavení.

Vývojová časť dát autorom pomohla aj pri ladení systému. Hodnotenie na zapečatenej vzorke ešte len malo nasledovať. Na nahrávkach z bežného prostredia vyšiel podľa iného ukazovateľa, plochy pod krivkou ROC, lepšie Silero s hodnotou 0,902 oproti 0,850 pri code-vad. Tento ukazovateľ zohľadňuje rôzne prahy. Vyjadruje, ako spoľahlivo skóre umiestni ukážku reči vyššie než ukážku bez nej. Vhodne zvolený prah na známych dátach a dobré rozlišovanie v inej zbierke zvukov sú dva odlišné výsledky.

Šepot ponúkol ďalší spôsob, ako ukázať cenu zlepšenia jedného ukazovateľa. V jednom pokuse výskumníci priradili všetkým trinástim triedam rovnaké počiatočné váhy namiesto ich podielov v tréningových dátach. Podiel zachyteného šepotu stúpol z 0,336 na 0,819. Detektor si však zároveň častejšie zamieňal smiech za rozprávanie a častejšie prepúšťal aj prestávky v šepote. Zmena všetkých trinástich počiatočných váh naraz neodhaľuje, ktorá z nich spôsobila výsledok. Ukazuje však, že zdanlivo vítané zlepšenie môže byť počuť na inom mieste.

## Dva signály naraz

Pri problematickom čistom hlase mohol tím postupovať cielenejšie. Výskumníci rozdelili merania do skupín a postupne ich po jednej zamieňali. Keď zo zašumenej verzie prevzali iba merania pohybu, podiel označený ako reč stúpol na 58 %. Samotná zámena údajov o výške tónu a harmonickej štruktúre ho znížila na 10,7 %. Človek hľadajúci jedinú chybnú vlastnosť by tu mohol skončiť a výšku tónu vylúčiť z ďalšieho skúmania.

Potom súčasne zamenili údaje o pohybe aj údaje súvisiace s výškou tónu. Podiel označený ako reč pri tejto ukážke dosiahol 100 %. Zásah nespravil zo zašumenej nahrávky lepší mikrofón ani z malého detektora víťaza na nahrávkach z bežného prostredia. Určil súhru vlastností, ktorá rozhodla pri jednej opakovateľnej chybe. Pôvodne program priradil najväčšiu váhu spevu. Po výmene oboch skupín ju získala reč s ozvenou.

## Zdroje

- Silero Team. *Silero VAD*. https://github.com/snakers4/silero-vad
- TEN Framework. *TEN VAD*. https://github.com/TEN-framework/ten-vad
- Zhuang, J., Zhang, Y.-H., & Chen, X. (2026). *code-vad: Explainable Pure-Code Streaming Voice Activity Detection in 18 KiB of C99*. https://arxiv.org/abs/2612.49265
- Zhuang, J., et al. (2026). *code-vad*. https://github.com/cnbeining/code-vad
