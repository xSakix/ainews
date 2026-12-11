+++
title = "Test, ktorý DiffCI vynechal, a chyba, ktorú prehliadol"
description = "DiffCI prehliadol chybu, lebo test čítal súbor bez toho, aby ho importoval. Tri verejné analýzy ukazujú, ako výber ukazovateľa mení pohľad na úsporu pri testovaní."
tags = ["agents", "tools", "projects"]
date = 2026-12-11T04:09:48+01:00
draft = false
slug = "test-ktory-diffci-vynechal"
+++

V projekte DentalPresence sa 26. novembra zmenilo, ako stránka zubnej ambulancie načítava údaje z jej profilu. Presne na takúto zmenu existoval test. Otvoril zdrojový súbor stránky, prečítal ho ako text a hľadal v ňom konkrétny vzor. Keď DiffCI zostavoval zoznam testov, ktoré treba spustiť, tento vynechal.

Pri spustení všetkých testov sa chyba ukázala. O dva commity neskôr už bola opravená. Medzitým z rovnakého dôvodu zlyhalo ďalšie zostavenie programu. Kto by počítal neúspešné zostavenia, videl by dve červené značky. Kto by skúmal, čo nástroj pri výbere testov prehliadol, našiel by jednu novú chybu a pomerne presný opis jej vzniku.

Hlavný správca DiffCI Aditya Kale zverejnil tento opis spolu s priebežnými výsledkami nástroja. Vývojárovi, ktorý by chcel skrátiť testovanie, dal konkrétny tip, čo hľadať vo vlastnom projekte. Medzi testami môže byť súbor, ktorý závisí od iného súboru, hoci ho nikde neimportuje.

## Väzba, ktorú v grafe nebolo vidieť

Import po sebe zanecháva viditeľnú stopu. Stránka volá funkciu z modulu, ďalší modul importuje stránku a test zasa tento druhý modul. Program môže od upravenej funkcie sledovať väzby opačným smerom a zostaviť zoznam testov, ktoré by sa k zmene mohli dostať. Podobne to funguje aj medzi balíkmi, ak nastavenia zostavenia opisujú ich vzájomné vzťahy.

Test, ktorý so zdrojovým kódom zaobchádza ako s dokumentom, má k programu iný vzťah. Môže skontrolovať prítomnosť konkrétneho výrazu bez toho, aby vykonal čo len jeden riadok zo súboru. Človeku, ktorý v teste vidí cestu k súboru, je závislosť zrejmá. Nástroju, ktorý sleduje importy, sa stopa skončí skôr, než sa dostane k tomuto dôkazu.

Kale navrhol sledovať aj cesty k súborom zapísané priamo v testoch. V prípadoch, ako je stránka ambulancie, by tým vznikla konkrétna väzba, po ktorej by nástroj mohol postupovať. Z rovnakého dôvodu pri zmene konfigurácie často odporúča spustiť všetky testy. Aj drobná úprava súboru s opisom balíka môže ovplyvniť veľkú časť projektu a z grafu sa nemusí dať spoľahlivo určiť, kam až dosiahne.

## Ktoré zmeny skutočne spôsobili chybu?

V záznamoch projektu najviac láka údaj o jedinom prehliadnutom zlyhaní zo 142 skontrolovaných rozhodnutí vynechať testy. Len pri troch z týchto 142 zmien však niektorý test zlyhal. Množstvo úspešných zostavení ukazuje, že nástroj mal často priestor ušetriť čas. O tom, ako spoľahlivo rozpozná práve ten test, ktorý by zlyhal, vypovedá oveľa menej.

Aj úplný beh mal obmedzenia. Jedna skupina testov smerovania požiadaviek v DentalPresence využívala samostatné prostredie a v porovnaní chýbala. Ak by nástroj prehliadol chybu v tejto skupine, do štatistiky by sa nikdy nedostala. V zázname autori takúto medzeru odlišujú od úspešnej kontroly. Je to dôležité pre tímy, ktoré spúšťajú integračné testy v inej úlohe než jednotkové.

V ďalšej štúdii začal Kale neúspešnými zostaveniami z dvoch repozitárov, na ktorých pracovali programovací agenti. Každú zmenu znova spustil v samostatnom kontajneri. Keď niektorá fáza zlyhala, zopakoval ju na verzii pred zmenou. Ak staršia verzia prešla, chybu priniesla nová zmena. Ak zlyhala aj staršia verzia, vývojár by pri hľadaní príčiny musel zájsť hlbšie do histórie.

Zhruba sedem z desiatich neúspešných commitov už problém zdedilo. Z 38 zmien, ktoré priniesli nové zlyhanie, by miestne kontroly zachytili 32 ešte pred odoslaním kódu. Zvyšných šesť prípadov opisuje iné riziko než jediný vynechaný test z predošlého záznamu. Pri opakovaní starších behov išlo o to, ako často by celý postup pri rôznych druhoch kontrol varoval vývojára včas.

Tím zámerne vložil do kódu aj 393 drobných chýb. Menil napríklad porovnania či hraničné hodnoty. Úplná súprava odhalila 186 chýb. Vybrané testy ich zachytili 185. Pri pohľade na posledné dve čísla ľahko unikne väčší rozdiel. Viac než polovica umelo vložených chýb prešla aj po spustení všetkých testov. Rozšírenie výberu nepomôže pri chybe, ktorú nedokáže rozpoznať žiadny z nich.

## Kde sa míňajú minúty

Na porovnanie času použil Kale šesť starších zlúčení zmien z verejného repozitára Cal.com. Výskumníci spúšťali testy vo vlastnom prostredí. Cal.com sa na pokuse nezúčastnil. Päť zo šiestich zlúčení vybrali podľa pravidla, ktoré stanovili vopred. Obmedzili tak možnosť dodatočne vybrať príklady s mimoriadne priaznivými časmi.

Z približne 250 súborov vybral nástroj jeden až päť. Po započítaní času analýzy sa samotné testovanie skrátilo o 86 až 91,6 %. Vývojár čakajúci na dokončenie celej úlohy by pocítil menší rozdiel. V oboch prípadoch bolo ešte treba nainštalovať závislosti a pripraviť prostredie. Po započítaní týchto krokov klesla úspora na 44,2 %.

Na rozdiele záleží, keď programovací agent opakuje kontrolu niekoľkokrát na rovnakom počítači. Závislosti už môže mať nainštalované. Nový pracovný uzol v službe priebežnej integrácie ich možno musí stiahnuť pri každom behu. Rovnaký výber testov tak môže raz skrátiť čakanie výrazne a inokedy len mierne, hoci samotné testy trvajú presne rovnako dlho.

V oboch repozitároch z Kaleovho vlastného záznamu začal 28. novembra vyberať testy pre bežné zostavenia DiffCI. Každú noc naďalej spúšťajú celú súpravu a zaznamenávajú zlyhania, ktoré kratším kontrolám unikli. Práve takáto druhá kontrola 26. novembra odhalila súvis medzi stránkou ambulancie a testom, ktorý ju otvoril ako obyčajný text.

## Zdroje


- DiffCI (2026). *DiffCI Core*. https://github.com/DiffCI/core
- Kale, A. (2026). *Change-aware test selection on cal.com*. https://diffci.com/case-studies/calcom
- Kale, A. (2026). *Two months of DiffCI on its own repositories*. https://diffci.com/case-studies/dogfood-record
- Kale, A. (2026). *Would DiffCI have caught agent-introduced CI breakage before the push?* https://diffci.com/case-studies/agent-breakage-replay
