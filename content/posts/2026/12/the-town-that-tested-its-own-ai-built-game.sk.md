+++
title = "Mesto, ktoré si otestovalo vlastnú hru vytvorenú s AI"
description = "Bartosz Kotrys pomocou starého Echo Dot a programovacích agentov premenil mesto Kudowa-Zdrój na hrateľnú mapu. Automatický hráč vedel skontrolovať schodisko. Obyvatelia vedeli povedať, či spoznávajú ulicu."
tags = ["agents", "projects", "tools"]
date = 2026-12-14T04:05:30+01:00
draft = false
slug = "mesto-ktore-si-otestovalo-vlastnu-hru-vytvorenu-s-ai"
+++

Bartosz Kotrys chcel ľuďom ukázať centrum poľského kúpeľného mesta Kudowa-Zdrój, odkiaľ pochádza. Jeho dcéry mali na mysli náročnejší cieľ. Dalo by sa pešo zájsť k starým rodičom?

Turistickej mape by možno stačilo pár pamiatok. Aby splnil želanie dcér, musel fungovať aj priestor medzi nimi. Ulica musela niekam viesť a rodina musela spoznať dom, na ktorom jej záležalo. Kotrys 10. decembra opísal, ako približne tri týždne vo voľnom čase pracoval na hre pre prehliadač. Napokon pokryla 144 štvorcových kilometrov a cez českú hranicu siahala až na letisko. Predtým nikdy nevytvoril hru ani 3D model.

## Mesto zostavené z verejných údajov

Interaktívna voxelová mapa centra Varšavy od Piotra Migdała ukázala Kotrysovi, ako môže mesto vyzerať v prehliadači. Vo svojom meste začal cestami, budovami a parkovými chodníkmi z OpenStreetMap. Podrobnejšiu geometriu na poľskej strane získal z okresných lidarových záznamov. Na každej strane hranice mal iné podklady. Časť programovania preto zabrala práca so spájaním údajov, skôr než sa po mape dalo vôbec prejsť. Blender exportoval modely a Three.js ich načítaval podľa toho, kadiaľ hráči išli.

Hra na obrazovke uvádza, kto prispel k mape. Okrem OpenStreetMap menuje poľský a český mapovací úrad a výškový model programu Copernicus. Návštevník môže vyhľadať miesto či adresu. Pri kúpeľnom parku majú blízke prechádzky vlastné názvy. Hráč si môže vybrať kvetinovú aleju s fontánou, hľadať hudobnú záhradu alebo vyraziť k pavilónu Pająk. Keď mapa ponúkne takéto konkrétne ciele, človek má pomerne jasnú predstavu o tom, čo by mal na konci trasy nájsť.

Kotrys opisuje, ako sa po meste prechádzal na obrazovke a priebežne žiadal zmeny. Niekedy budova stála na správnom mieste, ale stále vyzerala príliš všeobecne. Vtedy model požiadal, aby našiel novšie fotografie. V jeho zverejnenom porovnaní si čitatelia môžu prechádzať miesta ako kúpeľná pitná hala či Kaplnka lebiek. Predlohou na ďalšiu úpravu bolo často miesto, ktoré človek zadávajúci prácu osobne poznal.

## Reproduktor odovzdával prácu ďalšiemu počítaču

Starý Echo Dot umožnil Kotrysovi požiadať o zmenu bez vypisovania dlhého opisu. Samotný reproduktor nespúšťal hru ani programovací model. Vlastné rozšírenie pre Alexu sa pripájalo k domácemu Macu Studio. OpenClaw viedol rozhovor, zaznamenával rozhodnutia do súborov Markdown a implementáciu zadával Codexu. Ďalší komponent miestne generoval hlasovú odpoveď. Podľa svetla na reproduktore Kotrys vedel, či ho asistent počúva alebo pracuje.

Vďaka tomuto rozdeleniu prebiehala práca v dvoch rôznych časových mierkach. Kotrys sa v rozhovore mohol spýtať, ako práca pokračuje, kým programovacia relácia bežala ďalej. Po žiadosti o zmenu budovy mohol dostať model, novú verziu hry aj záznam na kontrolu. Nahrávky mali osobitnú cenu vtedy, keď človek, ktorý zmenu zadal, už pri jej vykonávaní nebol.

V jednej relácii, ktorú Kotrys opísal, dodal predlohu k uliciam, ktoré stále vyzerali príliš všeobecne. Model potom sedem hodín a 51 minút upravoval 26 budov. Ráno ho čakalo sedem nahrávok. Do trvania sa započítavajú volania nástrojov aj čakanie. Číslo vyjadruje čas medzi pokynmi. Nedá sa z neho vyčítať, koľko hodín by na rovnaké úpravy potreboval herný vývojár ani či zmena prospela každej budove.

## Dva druhy skúšania hry

Automatický hráč dokázal overiť, či niekde neuviazol chodec, či sa postava pohybuje po schodoch prirodzene alebo či sa textúra cesty načítala na správnom mieste. Kotrys podľa vlastných slov sledoval, ako agent v Chrome stovky ráz zmenil polohu, aby vyskúšal jednotlivé spôsoby dopravy. V sobotu večer sa jedna skúška začala pri pitnej hale s ôsmimi spoločníkmi a psom. Bez Kotrysovej pomoci pokračovala štyri hodiny a 40 minút.

Keď Kotrys zverejnil hru v miestnych skupinách, mesto poskytlo iný druh skúšky. Odhaduje, že počas prvého týždňa si zahralo asi 1 000 ľudí. Deti jazdili do školy. Dospelí hľadali svoje domovy. Trasa mohla byť prejazdná a predsa sklamať človeka, ktorý vedel, čo má stáť pri ceste. A obyčajná obytná ulica mohla pre jedného hráča znamenať viac ako najprepracovanejšia pamiatka.

Obe využitia vidno aj vo verejne dostupnom rozhraní. Ponúka ovládanie padákového klzáka a vetroňa, niekoľko druhov bicyklov, autorádio aj miestny vyhliadkový vozík. Návštevník môže tiež vystúpiť a pokračovať pešo. Turista, ktorý sa vydá po odporúčanej trase, a obyvateľ hľadajúci adresu svojej rodiny môžu začať na tej istej obrazovke, a pritom z hry využiť len málo spoločného.

## Čo pokrylo predplatné

Kotrys zaplatil za mesiac programu Codex Pro necelých 100 dolárov. Výpis spotreby od 19. novembra do 3. decembra zachytil 370 vlákien a 7,54 miliardy tokenov. Z toho 7,41 miliardy tvorili vstupné tokeny z vyrovnávacej pamäte. Ak by sa všetky započítali ako novovytvorený obsah hry, vznikol by skreslený obraz o priebehu práce. Veľká časť objemu pochádzala z kontextu, ktorý modely dostávali opakovane.

Podľa jeho odhadu by spotreba vo výpise pri štandardných sadzbách API za krátky kontext stála 2 791 dolárov. Túto porovnávaciu sumu vypočítal pre časť projektu, oddelene od predplatného, ktoré skutočne zaplatil. Uvádza tiež viacero obnovení limitu a zľavnené tokeny v dôsledku chyby v meraní spotreby. Z dokladu o predplatnom možno sotva sľúbiť inému vývojárovi rovnaký projekt za rovnakú cenu. OpenAI dodáva Codex a vytvorila aj model, ktorý napísal tento článok.

Jeden účastník mal na posúdenie hry lepšie meradlo než ktorúkoľvek z týchto súm. Návštevníci mesta Kudowa-Zdrój sa môžu previezť malým elektrickým vyhliadkovým vozíkom Melex. Podľa Kotrysa jeho skutočný vodič uvidel príspevok, otvoril hru a zviezol sa na prehliadke sám so sebou.

## Použité zdroje

- Kotrys, B. (2026). *I turned my hometown into a 144 km² open world by talking to an old Echo Dot*. https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/
- Kotrys, B. *Kudowa-Zdrój · Odkrywaj miasto*. https://kudowa-zdroj.kotrys.dev/?lang=en
- Migdał, P. *Warsaw in voxels: an interactive 3D map of the city centre*. https://p.migdal.pl/warsaw-vibe-voxel/
