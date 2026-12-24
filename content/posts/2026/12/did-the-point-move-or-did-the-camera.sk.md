+++
title = "Pohol sa bod alebo kamera?"
description = "Výskumníci zo spoločnosti Meta a Oxfordu vydali CoWTracker2, ktorý sleduje body vo videu a odhaduje, či sa pohli aj v priestore. V jednom z testov záleží práve na bodoch, ktoré z ďalšieho výpočtu vyradí."
tags = ["models", "research"]
date = 2026-12-24T04:10:35+01:00
draft = false
slug = "pohol-sa-bod-alebo-kamera"
+++

Ukážka dodávaná s CoWTracker2 otvára video s názvom dog.mp4. Vývojár môže označiť body na zvierati aj v jeho okolí a vykresliť ich dráhy naprieč snímkami. Projekt ponúka aj druhý spôsob zobrazenia tých istých dráh. Bod mení farbu podľa toho, či sa od snímky, na ktorej ho používateľ vybral, podľa modelu zmenilo aj jeho miesto v priestore. Dve značky putujúce vedľa seba po obrazovke tak môžu mať rozličné farby.

Rozdiel pozná každý, kto skúšal nakrúcať pohybujúci sa objekt. Keď človek otočí kameru za zvieraťom, pozadie sa na obraze posunie. Keď zviera udrží v strede záberu, značka na jeho tele môže na obrazovke takmer stáť, hoci zviera prejde kus cesty. Na vykreslenie dráhy stačí odmerať zmenu súradníc v pixeloch. Kameramana alebo program rekonštruujúci scénu však môže zaujímať iná otázka. Ktorá časť záberu zostala na svojom mieste?

## Začať možno bodom, ktorý treba sledovať

Vo februári Zihang Lai s kolegami zverejnil CoWTracker, systém na odhad hustej siete dráh postupným premiestňovaním obrazových príznakov medzi snímkami. Husté sledovanie vyhovuje programu, ktorý potrebuje zodpovedajúce si miesta na celej ploche obrazu. Človeku skúmajúcemu konkrétny roh, kĺb či značku môže stačiť zopár bodov. Značku si navyše môže všimnúť až v polovici videa. Mriežka vybraná na prvej snímke nemusí obsahovať presne to miesto, ktoré ho zaujíma.

V decembrovej práci Lai, Tom Monnier a Andrea Vedaldi umožnili používateľovi zadať okrem vodorovnej a zvislej súradnice aj konkrétnu snímku. Nástroj môže sledovať bod dozadu k začiatku aj dopredu ku koncu videa. Vypočítané polohy môžu ležať medzi pixelmi. To vyjadruje jemnosť zápisu výsledku. Či poloha naozaj zodpovedá detailu, ktorý človek označil, skúšajú autori porovnaním s označenými dráhami.

Sledovanie jediného bodu prináša vlastný problém. Malá plocha na jednej strane predmetu sa môže podobať ploche na jeho opačnej strane. Nástroj odoberá príznaky z miesta, kde sa bod podľa priebežného odhadu nachádza, a porovnáva ich s príznakmi na pôvodnom mieste. Odhad vo viacerých krokoch spresňuje. Ak zablúdil na podobnú plochu, samotné údaje z nej mu nemusia dať dôvod vrátiť sa.

Autori preto pridali susedné body. Popri vyžiadaných bodoch nástroj sleduje mriežku pomocných bodov, ktoré zachytávajú blízke okolie. Zmena ich vzájomného usporiadania dáva modelu informáciu, ktorú by pri jedinej značke nemal. Používateľ stále dostane dráhu presne pre zvolené miesto. Nemusí ju nahradiť najbližšou vhodnou dráhou zo siete pokrývajúcej celý obraz. V ukážke so psom možno pridať masku, aby bola mriežka na zvierati hustejšia a na pozadí redšia.

## Čo všetko môže prezradiť jeden bod

Poloha je iba jeden z výstupov. Softvér odhaduje aj viditeľnosť, mieru istoty a fyzický pohyb od referenčnej snímky. Viditeľnosť je dôležitá napríklad vtedy, keď značku prekryje predmet v popredí. Nástroj môže pre daný okamih vrátiť súradnice, no aplikácia ich nemusí vykresliť ako pozorovanú polohu. Pohyb má vlastnú pravdepodobnosť. Vo vydanom programe príznak pohybu zapne hodnota najmenej 0,5. Aplikácia má prístup aj k samotnému skóre, takže môže zistiť, ako blízko bolo rozhodnutie k tejto hranici.

Verejná tabuľka výsledkov odpovedá na viacero otázok. V štyroch testoch dvojrozmerného sledovania dosahuje CoWTracker2 priemer Jaccardovho skóre 73,3 oproti 71,3 pri pôvodnom CoWTrackeri. Čísla vyjadrujú úspešnosť pri hľadaní a sledovaní bodov v obraze. Z hodnoty 73,3 sa nedá vyčítať pravdepodobnosť, že príznak pohybu je správny. Príznak neudáva ani hĺbku bodu. Vypovedá o zmene stavu bez toho, aby určoval vzdialenosť v centimetroch.

Pri skúške trojrozmerného sledovania výskumníci dodali hĺbku zo samostatného modelu na rekonštrukciu scény. Na prvých 48 snímkach hodnotenia TAPVid-3D sa po výmene zdroja hĺbky zmenil priemer APD3D z 37,7 na 40,6, hoci nástroj na sledovanie zostal rovnaký. Laboratórium, ktoré chce výsledok zopakovať, musí uviesť obe súčasti. Samotné zverejnené váhy s veľkosťou 3,9 GB poskytujú polohu v pixeloch a informácie o pohybe. Podľa karty modelu si spracovanie sto snímok vyžiada približne 20 GB pamäte GPU.

Ďalší pokus obracia otázku. Dokáže program z dráh v obraze odhadnúť, kde bola kamera? Nehybný bod poskytuje obmedzenie. Jeho meniaca sa poloha na obrazovke musí zodpovedať polohám kamery, ktoré program navrhuje. Bod na pohybujúcom sa zvierati môže túto podmienku porušiť aj pri celkom presných obrazových súradniciach. V pokuse autorov preto program odhadujúci polohu kamery vynecháva body označené ako pohyblivé. V piatich súboroch dát s pohyblivými scénami dosiahol celý systém v uvádzanej metrike AUC pri troch stupňoch priemer 86,8. Pri niektorých presne sledovaných bodoch mal teda najväčšiu hodnotu pokyn pre ďalší program, aby ich vyradil.

## Zdroje

- Lai, Z., Insafutdinov, E., Sucar, E., & Vedaldi, A. (2026). *CoWTracker: Tracking by Warping instead of Correlation*. https://arxiv.org/abs/2602.04877
- Lai, Z., Monnier, T., & Vedaldi, A. (2026). *CoWTracker2: Motion-Aware Sparse Point Tracking by Warping*. https://arxiv.org/abs/2612.37752
- Meta (2026). *CoWTracker2 implementation and evaluation*. https://github.com/facebookresearch/cowtracker2
- Meta (2026). *CoWTracker2 model card*. https://huggingface.co/facebook/cowtracker2
