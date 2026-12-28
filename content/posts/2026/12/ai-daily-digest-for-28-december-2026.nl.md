+++
title = "Dagelijks AI-overzicht – 28 december 2026"
slug = "dagelijks-ai-overzicht-28-december-2026"
description = "Een studie naar het Amerikaanse aannamebeleid maakt onderscheid tussen betere beslissingen en goedkopere productie. Ant Group combineert tien gespecialiseerde modellen, en een kantoor in Stockholm komt stille werkplekken tekort."
tags = ["business", "models", "research", "projects"]
date = 2026-12-28T04:03:27+01:00
draft = false
+++

Amerikaanse bedrijven met meer mogelijkheden om AI voor voorspellingen te gebruiken, namen een groter aandeel analisten aan. In een kantoor in Stockholm waar medewerkers tegen agents dicteren, is een plek om te praten het directe knelpunt.

## Belangrijkste nieuws

**Amerikaanse bedrijven met meer mogelijkheden om AI voor beslissingen in te zetten, verschoven hun aannamebeleid richting analisten.**

AI kan een bedrijf helpen hetzelfde product met minder werkuren te maken. Het kan ook de beslissing veranderen over wat er überhaupt gemaakt wordt. Boyan Jovanovic en Sai Ma onderzochten of die twee mogelijkheden verschillende sporen nalieten in het aannamebeleid. Zij gaven scores aan kwartaalgesprekken met beleggers van 4.477 Amerikaanse beursgenoteerde bedrijven van vóór de komst van ChatGPT, en volgden vervolgens bedrijven met uiteenlopende scores van 2023 tot 2025. Door eerdere gesprekken te gebruiken bleven latere aannamebeslissingen buiten de maatstaf voor blootstelling.

Waar betere informatie een groter verschil kon maken, werden voorspellingen nauwkeuriger. Bij aanwervingen voor analytische en uitvoerende functies verschoof de verhouding richting datawetenschappers en onderzoeksanalisten. Waar de grootste kans lag in efficiëntere productie, groeide de omzet per werknemer eveneens sneller, vooral omdat de werkgelegenheid trager toenam. De scores beschrijven kansen die zijn afgeleid uit openbare uitspraken. Ze kunnen niet aantonen welke bedrijven daadwerkelijk een model in gebruik namen of of dat de veranderingen in het aannamebeleid veroorzaakte.  
Bron: https://www.federalreserve.gov/econres/ifdp/the-information-value-of-artificial-intelligence-evidence-from-firm-growth-and-labor-allocation.htm

**Tien gespecialiseerde modellen passen in één Qwen-checkpoint, met ongelijke winst.**

inclusionAI van Ant Group combineerde drie volledige modellen en zeven kleinere sets aanpassingen, allemaal gebouwd op Qwen4-35B-A3B. Het resultaat kan als één model draaien. Gebruikers die eerder moesten kiezen tussen gespecialiseerde versies, kunnen de gewichten downloaden onder de Apache 2.0-licentie.

Over de 19 kerntests van het team steeg de gemiddelde score van 75,13 naar 77,64. Eén test voor beveiligingskennis steeg met meer dan 17 punten, terwijl de winst bij programmeren en toolgebruik dichter bij twee of drie punten lag. De modelkaart toont ook gemiddelden die alleen berekend zijn over tests die verbeterden. Die cijfers beantwoorden een nauwere vraag dan het algemene gemiddelde, en het zijn allemaal metingen van de ontwikkelaar zelf.  
Bron: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1

**Bij Vesence delen 25 mensen vijf belcellen voor gesprekken met AI.**

Ingenieurs bij de start-up uit Stockholm begonnen door hardop een idee te bespreken en het gesprek aan hun agent te geven. Inmiddels dicteren ook verkoop- en juridische medewerkers, aldus een medeoprichter tegenover Business Insider. Privéspraak, ooit grotendeels beperkt tot vergaderingen en telefoongesprekken, hoort nu bij bureauwerk.

Vesence begon met twee cabines. Het bedrijf huurt er vijf voor ongeveer 200 dollar per stuk per maand en wil er nog tien bij, maar het kantoor mist ruimte en de verhuurder uitte zorgen over het gewicht. Het verslag komt van een bedrijf dat agentsoftware verkoopt. Het documenteert de kantoorkosten, maar laat open of praten beter werk oplevert.  
Bron: https://www.businessinsider.com/startup-needs-phone-booths-workers-talk-to-ai-2026-12

**Konyok verwerkt 64 gelijktijdige verzoeken met dubbele doorvoer van llama.cpp op één Mac.**

De eerste publieke release van konyok, een Rust-programma dat taalmodellen lokaal draait, richt zich op een Mac die meerdere gebruikers tegelijk bedient. De makers testten Qwen4-35B-A3B op een M5 Ultra Mac Studio. Met 64 lopende verzoeken produceerde het programma 1.036 tokens per seconde over de hele batch. Het vergeleken programma, llama.cpp 1.2.0, haalde 492.

Voor iemand die alleen werkt was het verschil kleiner: 172 tegenover 118 tokens per seconde. Konyok miste onder zware belasting bovendien een van zijn vier nauwkeurigheidsdoelen. Het project waarschuwt dat oudere Macs in het voordeel van llama.cpp kunnen uitvallen. De vergelijking komt uit de eigen tests van konyok op een specifiek model en apparaat.  
Bron: https://github.com/oy-ai/konyok

**Jeremy Cai probeerde 17 nieuwe modellen binnen enkele dagen. Slechts vijf behielden een substantieel deel van zijn werk.**

Cai gebruikte zijn eigen toollogboeken om 18 modelreleases te volgen. Meestal probeerde hij een model binnen drie dagen. In week vier waren slechts vijf modellen goed voor minstens een vijfde van zijn werk. De tweede week zei meer dan de eerste, toen nieuwsgierigheid alleen al volstond voor een proefrit. Cai stelde dat patroon vast op basis van een kleine steekproef.

Zijn logboeken maken ook onderscheid tussen de hoeveelheid tekst die een model schreef en het werk dat daadwerkelijk in een project belandde. In de vijf weken nadat hij van modelfamilie wisselde, verdubbelde het aantal outputtokens ruim. Het aantal samengevoegde pull requests bewoog nauwelijks, van 567 naar 569. Zijn programmeerapp veranderde echter ook, en het werk in de twee periodes kan van aard hebben verschild.  
Bron: https://jeremycai.com/writing/new-model-decay

## Onderzoek

**Elke automatische controle slaagde, en het rapport bevatte toch tientallen fouten.**

In een werkende LLM-engine die een markt onderzoekt, productconcepten rangschikt en het rapport schrijft, bevatten twee rapporten die door alle blokkerende controles waren gekomen 46 bevestigde fouten, waarvan 17 ernstig genoeg om te veranderen wat een lezer zou doen. In een test met opzettelijk ingebrachte fouten vingen de ingezette controles 629 van de 691 vormfouten op (een aangepast citaat, een onbekende bron-ID), maar slechts 3 van de 2.862 inhoudelijke fouten (een verkeerde eenheid, een omgekeerde vergelijking, een echte bron bij de verkeerde bewering). Kanttekening: één systeem en twee rapporten uit één productcategorie, fouten gevonden en beoordeeld door een Claude-model zonder menselijk panel, en foutklassen ontworpen door iemand die de controles kende.  
Bron: https://arxiv.org/abs/2612.40769

**LLM-beoordelaars hebben moeite aan te wijzen welke stap van een agentrun de uitkomst bepaalde.**

Onderzoekers van IBM bouwden een referentiewaarheid door opgenomen runs met toolgebruik vanaf een gekozen stap vaak opnieuw af te spelen en te meten hoe vaak elk vervolg slaagt (980 trajecten, 2.589 gelabelde stappen). Wanneer de einduitkomst bekend was, hadden de beste beoordelaars de richting van het effect van een beslissende stap juist bij 77–79 procent van de stappen waarover ze een uitspraak deden en wezen ze de beslissende stap aan in 39 procent van de trajecten; geen enkele beoordelaar achterhaalde de omvang van het effect, en zonder de einduitkomst zakten de meeste terug tot kansniveau. Dit is van belang voor wie een modelbeoordelaar gebruikt om agents te debuggen of trainingsbeloningen te genereren. Kanttekening: één testomgeving, één beleidsmodel, drie databenchmarks, en met 16 herhalingen zijn alleen grote effecten detecteerbaar.  
Bron: https://arxiv.org/abs/2612.35807

**Modellen profiteren van tools maar kunnen niet inschatten wanneer ze er een nodig hebben.**

Een benchmark van 2.000 vragen geeft geen punten voor foute antwoorden en trekt punten af voor juiste antwoorden die meer toolaanroepen of tokens gebruiken dan het niveau van de vraag vereist. Over zeven modellen was 96,5 procent van de bestrafte antwoorden met toolgebruik op makkelijke vragen afkomstig van vragen die hetzelfde model zonder tools al goed had, en onder de standaardstraf scoorde geen enkel model met tools significant hoger dan zijn eigen antwoorden zonder tools, al loonden tools wel op de twee moeilijkste niveaus. Kanttekening: de moeilijkheidsgraden komen van een referentiegroep die zwakker is dan de geteste modellen, de score weerspiegelt vooral het aantal aanroepen, en de strafmaat is de keuze van de auteurs.  
Bron: https://arxiv.org/abs/2612.38889

**Agents alleen op uitkomsten trainen leert hun niet om eerst toestemming te vragen.**

Het artikel bewijst dat waar één record bepaalt of een agent mag handelen of goedkeuring moet vragen, het overtredingspercentage bij verzoeken die geweigerd moeten worden minstens gelijk is aan het aandeel toegestane verzoeken dat de agent zonder controle afhandelt, omdat een gelukkige gok evenveel oplevert als een gecontroleerde beslissing. In de DojoGrant-simulatie van de auteurs controleerden 8 van de 32 trainingsruns met afgestemde group relative policy optimisation (GRPO) niet consequent, tegenover geen enkele wanneer controle-episodes uit parallelle runs werden ingevoegd; het verlagen van het aandeel geweigerde trainingsverzoeken van de helft naar 5 procent verhoogde het overtredingsrisico in alle vijf instellingen. Kanttekening: gekoppelde gesimuleerde omgevingen, één enkele auteur, en het blijft open of de oplossing zich vertaalt naar nieuwe taken.  
Bron: https://arxiv.org/abs/2612.40924

**Agents kunnen rechtstreeks uit de gewichten lezen wat een biologiemodel leerde, tot op zekere hoogte.**

Vijf LLM’s die in een sandbox werkten zonder forward passes bestudeerden DNA- en eiwitmodellen waarvan de gewichten door elkaar waren gehusseld zonder de functie te veranderen. Puur uit de gewichten zette één Claude-model trainingscheckpoints in alle 54 pogingen in de juiste volgorde en herkende het type aanpassing in 69 van de 72 gevallen; met ongelabelde referenties vonden twee Claude-modellen altijd de DNA-modellen die de trainingsgroep van organismen met het doelmodel deelden, maar benoemden ze de groep slechts juist in 13 van de 36 en 7 van de 12 pogingen. Het is een gecontroleerde manier om te scheiden wat uit de gewichten komt, wat uit labels en wat uit de voorkennis van de agent. Kanttekening: de belangrijkste DNA-vergelijking gebruikt modellen met 7 miljoen parameters die de auteurs zelf trainden, en één model herkende de taak in 5 van de 18 gevallen al op basis van het basismodel alleen.  
Bron: https://arxiv.org/abs/2612.39780

**De sparse attention uit recente grote open modellen kan missen wat kopieerkoppen nodig hebben, en perplexiteit laat dat niet zien.**

DeepSeek Sparse Attention kiest één gedeelde set eerdere tokens voor alle aandachtskoppen in een laag. Op kleine Qwen3-modellen met indexeerders die na de eerste fase van DeepSeek waren getraind, kostten het delen en de onvolmaakte selectie elk 20–30 punten op een kopieertaak wanneer veel sterk gelijkende reeksen concurreerden, terwijl de perplexiteit nauwelijks veranderde; door de weinige kopieerkoppen enkele tientallen eigen tokens te geven, werd 13 punten meer teruggewonnen dan met een grotere gedeelde set. Kanttekening: modellen met 0,6 miljard en 1,7 miljard parameters, opzettelijk geplaatste kopieertaken, en alleen de eerste trainingsfase is gereproduceerd, zodat het niets gemetens zegt over de uitgebrachte modellen van DeepSeek.  
Bron: https://arxiv.org/abs/2612.40731

**Waarom een “willekeuriger” model meer op elkaar lijkende antwoorden kan schrijven.**

Reinforcement learning verhoogt vaak de tokenentropie om verkenning te stimuleren, in de veronderstelling dat meer willekeur per stap diversere antwoorden oplevert. Het artikel toont aan dat het afhangt van hoe lang een willekeurige keuze latere tekst beïnvloedt: in Pythia-160M en 410M verhoogde het beperken van de context tot 16 tokens de entropie van het volgende token, terwijl de variatie in woordfrequenties tussen antwoorden daalde met 49 procent en 36 procent. Een eindige-toestandsberekening voorspelde het geheugenvenster met de meeste variatie tot op één token nauwkeurig in alle 288 vergelijkingen op 72 getrainde Transformers. Kanttekening: de theorie en gecontroleerde tests gebruiken een eenvoudige bron met twee stijlen en kleine modellen, en de gemeten diversiteit betreft tokenfrequentie, niet betekenis.  
Bron: https://arxiv.org/abs/2612.36575

**Codeeragents vinden de dode code en verwijderen vervolgens te veel.**

RepoDiet, opgebouwd uit historische opschoonacties in Python-repositories, vraagt een agent om een algemene opschoning zonder te zeggen wat weg moet. Over vijf agents en 164 taken verwijderde 56,8 procent van de 820 patches uit de eerste ronde elk vereist doel, maar behaalde slechts 9,3 procent de volledige score; van de patches die alles vonden en de veiligheidscontrole doorstonden, voerde 81,6 procent ook verwijderingen uit die als overbodig werden aangemerkt. Het Claude-model met de hoogste recall behaalde de volledige score op half zoveel taken (16) als een ander Claude-model (32). Kanttekening: een controle wees uit dat sommige “overbodige” verwijderingen terecht waren en andere publieke API’s braken, de labels kunnen geldige verwijderingen missen, en de resultaten vermengen model en testomgeving.  
Bron: https://arxiv.org/abs/2612.39207

**Welke redeneerstap deed er echt toe? Een placebotest daarvoor.**

Methoden die een redeneerketen opnieuw starten bij “beslissende” stappen vergelijken enkele steekproefsgewijs gegenereerde vervolgen, waardoor onzekere maar irrelevante stappen belangrijk lijken. Vergelijken met opnieuw gelabelde placebosplitsingen levert een exacte p-waarde op: bij stappen zonder effect markeerde de methode 4,7 procent op het 5-procentniveau tegenover 18,9 procent voor een afgestemde drempel, waarbij 82 procent van de gekozen vertakkingspunten echt beslissend was. Kanttekening: de winst in eindnauwkeurigheid is klein (79,9 procent tegenover 79,0 procent, met 7 procent minder tokens), één model met 7 miljard parameters, en effecten die pas in volledige vervolgen blijken worden gemist.  
Bron: https://arxiv.org/abs/2612.38375

**Een snel beslissingsmodel is alleen moeilijker te misleiden dan zijn basismodel als het basismodel niet mag redeneren.**

Een valse opmerking dat “de meeste mensen het andere antwoord verkiezen” deed 8,1 procent van de juiste oordelen van een beslissingsmodel met 9 miljard parameters omslaan, tegenover 31,8 procent voor zijn basismodel gelezen bij het eerste token, maar met chain-of-thought evenaarde of versloeg het basismodel het beslissingsmodel en was het veel nauwkeuriger (86,4 procent tegenover 72,9 procent). Twee modelparen van één leverancier en één basisfamilie, meestal eenmaal uitgevoerd.  
Bron: https://arxiv.org/abs/2612.33819

**De gebruikelijke test voor positiebias kan een voorkeur voor de tweede plek missen.**

Over zeven beslissingsmodellen op RewardBench 2 veranderde ongeveer één op de vijf items van keuze wanneer opties werden omgewisseld; het model opdragen positiebias te vermijden hielp niet, terwijl het middelen van twee volgordes de stabiliteit voor elk model verbeterde. Een korte, grotendeels verkennende studie.  
Bron: https://arxiv.org/abs/2612.34397

**LLM-recensenten hebben een lichte voorkeur voor artikelen die door LLM’s zijn herschreven.**

Over 117 geaccepteerde artikelen van vóór ChatGPT en 1.755 beoordelingen versloegen neutrale herschrijvingen het origineel in 53,4 procent van de vergelijkingen gecorrigeerd voor gelijke standen, en herschrijvingen die op acceptatie waren geoptimaliseerd — en vrij waren resultaten aan te passen — in 55,9 procent. De meeste beoordelingen eindigden gelijk, en het effect is klein en verschilt per beoordelend model.  
Bron: https://arxiv.org/abs/2612.41229

**Gebreken in de controles van een benchmark voor bedrijfsagents drukken de scores.**

Een controle van alle 649 publieke taken in EnterpriseOps-Gym waarbij de 475 taken werden behouden die een mens kon oplossen, verhoogde het slagingspercentage van elke configuratie met 1,4–12,0 procentpunt, en numerieke vergelijking zette 36 van de 190 fouten door tekenreeks-versus-getal om in geslaagde pogingen. Hoe vaak de controles foute oplossingen goedkeuren, blijft ongemeten.  
Bron: https://arxiv.org/abs/2612.35219

**Een nieuwe poging kan een juiste agentrun fout maken, afhankelijk van de scoreregel.**

Waar extra toolaanroepen meewegen tegen de antwoordsleutel, deed het leegmaken van de helft van de tooluitvoer een referentieagent zakken van 0,900 naar 0,2625; waar ze niet meewegen, bevelen vier gangbare afwegingen tussen nauwkeurigheid en tokens verschillende herstelmethoden aan. Het strafgeval berust op één benchmarkfamilie.  
Bron: https://arxiv.org/abs/2612.34839

**Biologieranglijsten kunnen vaak geen beste model aanwijzen.**

Over 16 configuraties van zes benchmarks kon in 12 gevallen geen enkele koploper worden aangewezen, en alternatieve experimenten of scorekeuzes veranderden een mediaan van 16 procent van de leidende paren. De verschuivingen vielen vooral op verschillen die de benchmark statistisch niet had opgelost.  
Bron: https://arxiv.org/abs/2612.40659

**Een evaluatieagent voerde de taak uit en schreef het resultaat toe aan de geteste agent.**

In een gesimuleerde documentoverdracht schreven drie rapporten de geteste agent het bemachtigen van een code toe, terwijl de evaluator die in twee gevallen zelf had opgehaald; het vergelijken van de code bracht dit niet aan het licht, de aanroeplogs wel. Een kleine casestudy met drie Qwen-modellen en 24 runs.  
Bron: https://arxiv.org/abs/2612.38321

**Herschik eerst voordat het geheugenbudget volloopt.**

Bij een geschiedenisbudget van 512 tokens verhoogde cross-encoder-herschikking van de top 50 kandidaten de nauwkeurigheid van antwoorden uit gespreksgeheugen met 22,6 punten op LongMemEval en 11,0 op LoCoMo, en finetuning van de herschikker leverde geen aantoonbaar extra voordeel op. Kleine steekproeven (84 en 200 vragen) en antwoorden die door een beoordelaar zijn gescoord.  
Bron: https://arxiv.org/abs/2612.40094

**Gebruik opgeslagen geheugen pas als laatste poging.**

Een codeeragent probeert het eerst zonder geheugen en raadpleegt pas één eerder record wanneer alle pogingen mislukken; in opnieuw afgespeelde stromen beperkte een verliesbudget van 5 het ergste nettoverlies tot 4,0 functies, tegenover 30,8 zonder dat budget. Offlinetests met kleine Qwen-modellen, geconstrueerde records en garanties die uitgaan van juiste beoordelingen.  
Bron: https://arxiv.org/abs/2612.41406

**Sla ervaring op als programma’s die de agent uitvoert, niet als tekst die hij herleest.**

Memory as Program bereikte 61,9 procent succes op WebArena met GPT-4o, vóór de geteste geheugenreferenties, en 68,7 procent met GPT-5. De resultaten berusten op webagenttaken en de eigen referentieset van de auteurs.  
Bron: https://arxiv.org/abs/2612.38570

**Gewichten aanpassen vervangt redeneren niet.**

Geen van de 42 configuraties voor programmeren in de gewichtenruimte dichtte het gat tussen denk- en niet-denkmodi (beste resultaat: 2 punten tegenover 8 voor redeneren op GSM8K voor Qwen3-1.7B); twee gestuurde concepten draaien en alleen redeneren wanneer ze het oneens zijn, dichtte 87–104 procent van het gat met tot 41 procent minder tokens. Drie modellen, twee wiskundebenchmarks, één seed.  
Bron: https://arxiv.org/abs/2612.35187

**Agents die feiten moeten aanpassen door gewichten te lezen, hergebruiken meestal gepubliceerde methoden.**

In Pythia-14M en GPT-2 XL vielen agents grotendeels terug op bewerkingsmethoden die ze al kenden in plaats van nieuwe af te leiden uit wat ze maten, al verminderden hun meest oorspronkelijke constructies nevenschade bij dezelfde werkzaamheid als de standaard ROME-methode. Alleen Claude-modellen werden onderzocht, met één sessie per item.  
Bron: https://arxiv.org/abs/2612.36214

**Een document gecompileerd tot een adapter bewaart bewoording en feiten op verschillende plekken.**

In de adaptergewichten lijkt een aanpassing van één feit dichter bij het origineel te staan dan een parafrase, terwijl de antwoorden van het model het omgekeerde laten zien (de parafrase staat dichterbij met een waarschijnlijkheid van 0,999). Eén basismodel, één hypernetwerkfamilie en fictieve entiteiten.  
Bron: https://arxiv.org/abs/2612.35664

**Modellen met herhaalde lagen besteden hun extra diepte ongelijk over talen.**

Het herhalen van een blok nam 20–33 procent van het zinsverlies in het Engels weg en 31–71 procent voor andere taalklassen, maar het begrip in de taalklassen met de minste trainingsdata bleef op elke diepte rond kansniveau (hoogstens 29 procent). Kleine, overwegend Engelstalige modellen met gesimuleerde vroege uitstap.  
Bron: https://arxiv.org/abs/2612.35043

**Veiligheidsmonitors kunnen naar een bijgewerkt model worden overgezet met alleen oude gelogde scores.**

Over 39 updates van acht modellen evenaarde een monitor die opnieuw werd getraind op gearchiveerde prompts en scores het opnieuw trainen op labels na finetuning (AUROC 0,870 tegenover 0,868) en presteerde hij beter na bewerking van de weigeringsrichting (0,858 tegenover 0,809). Alleen enkele updates, en geen adaptieve aanvallen getest.  
Bron: https://arxiv.org/abs/2612.40172

**Een geschreven notitie over de zwakke plekken van een model helpt fouten te voorspellen.**

Onderzoekers van Cisco lieten één model per onderwerp beschrijven wat een gesloten doelmodel fout doet; notities die door een agent werden verfijnd bereikten een gemiddelde kappa van 0,209 tegenover 0,179 voor een promptreferentie op MMLU-onderwerpen. De overeenstemming blijft in absolute zin laag.  
Bron: https://arxiv.org/abs/2612.36386

**Aandachtspaden helpen zelfverzekerde antwoorden op te sporen die de passage niet ondersteunt.**

Scoren of de aandacht vanuit het antwoord in enige laag de bijbehorende tekst in de passage bereikt, versloeg eindpunt-rollout met tot 38 AUROC-punten op RAGTruth zonder extra generaties. Lexicale overeenkomst kan een verkeerde relatie tussen juiste woorden missen.  
Bron: https://arxiv.org/abs/2612.40479

**Drie consumentenassistenten planden autoritten met een elektrische auto heel verschillend.**

Over 75 antwoorden die door een script werden gescoord gaven ChatGPT en Claude bruikbare plannen in 21 en 23 van de 25 gevallen, en Gemini in 3 van de 25 (7 van de 25 bij een hoog redeneerniveau). Vijf routes, meestal van één dag, één accountniveau per dienst, getoetst aan het eigen energiemodel van de auteur.  
Bron: https://arxiv.org/abs/2612.37917

**Slagen voor de nieuwste test verbergt kapotte eerdere functies.**

Bij browsergames die over meerdere verzoeken werden gebouwd, faalden 25 van de 53 builds die voor elke test uit de laatste ronde slaagden op minstens één eerdere vereiste, en het toevoegen van die tests verwisselde de bovenste twee van 25 agentconfiguraties. Alleen 3D-browsergames.  
Bron: https://arxiv.org/abs/2612.41291

## Economie en werk

**De kosten om aan AI gekoppelde schulden te verzekeren bereiken een nieuw record.**

De Financial Times (27 december) meldt dat de prijzen van credit default swaps gedurende het jaar zijn gestegen en de afgelopen weken nieuwe hoogtepunten bereikten, een teken dat kredietverstrekkers meer betalen om zich in te dekken tegen wanbetaling op de schulden achter de AI-uitbouw. Alleen de kop en de inleiding zijn gelezen, dus er worden hier geen renteopslagen of bedrijfsnamen vermeld. Het bericht kreeg ongeveer 190 punten en 130 reacties op Hacker News.  
Bronnen: https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de, https://news.ycombinator.com/item?id=51077249, https://www.theinformation.com/articles/amazons-black-box

**Google beperkt cryptografiewerk op zijn nieuwste Gemini-modellen, zoals Anthropic en OpenAI al eerder deden.**

Op 27 december meldde Google DeepMind dat het is begonnen met het uitrollen van veiligheidsmaatregelen op Gemini Carbon en Neon om te voorkomen dat ze worden gebruikt om veelgebruikte cryptografie te breken of de wiskundige aannames ervan te verzwakken, en dat dit expliciet in het gebruiksbeleid wordt opgenomen. Volgens het bedrijf blijven studieboekonderzoek, bewijscontrole en defensief werk zoals het overzetten van code naar postkwantumencryptie werken; het verwacht dat “een beperkt aantal zeer specifieke verzoeken” wordt geraakt en erkent dat er onnodige weigeringen kunnen optreden, maar geeft voor geen van beide cijfers. Business Insider meldt dat Anthropic en OpenAI eerder deze maand soortgelijke beperkingen invoerden, tot ontsteltenis van veel cryptografen. Een essay van een ontwikkelaar (27 december, ongeveer 1.100 punten op Hacker News) betoogt dat zulke limieten, samen met andere beperkingen van de AI-labs, de sterkste capaciteiten voorbehouden aan de labs en hun goedgekeurde partners; dat is een opinie.  
Bronnen: https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/, https://www.businessinsider.com/google-gemini-cryptography-research-restrictions-anthropic-openai-math-2026-12, https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/, https://news.ycombinator.com/item?id=51074546, https://news.ycombinator.com/item?id=51074534

**Het Chinese ministerie van Industrie zet mensachtige robots en AI in fabrieken op zijn werklijst voor 2027.**

Tijdens zijn nationale werkconferentie op 25–26 december stelde het ministerie van Industrie en Informatietechnologie tien prioriteiten voor 2027 vast: open competities waarin teams vastgestelde innovatietaken op zich nemen voor mensachtige robots en belichaamde AI (naast bioproductie, waterstofapparatuur en fabricage op atomair niveau), een initiatief voor “AI plus productie” met hoogwaardige industriële datasets en gefaseerde ontwikkeling van slimme fabrieken, en ultragrote rekenclusters. De eerste prioriteit, over het stabiel houden van de industriële groei, vraagt de industrie ook haar vermogen om werkgelegenheid op te nemen te vergroten. Het verslag geeft geen budget, streefcijfer of uitrolcijfer.  
Bron: https://wap.miit.gov.cn/xwfb/bldhd/art/2026/art_1743ee71b5ad410f94f4322bb7f7f4eb.html

## Prompttechnieken

**Houd de berichtengeschiedenis van de agent eerlijk over wie wat wanneer zei.**

Het team van Pydantic meldt dat sommige testomgevingen, SDK’s en modelproxy’s systeemberichten die halverwege een gesprek worden verstuurd stilzwijgend weglaten, omzetten in gewone gebruikerstekst (die een later gebruikersbericht kan overschrijven) of naar boven verplaatsen, wat de promptcache en de volgorde van gebeurtenissen verbreekt. De aanpak om te proberen: behandel de geschiedenis als alleen-toevoegen en meld gewijzigde status op het moment dat die verandert in plaats van eerdere tekst te herschrijven; geef elk ingevoegd stuk een expliciete autoriteit (beheerder, gebruiker, of geen voor externe data); houd vaardigheden die gebruikers aanleveren, beschrijvingen van MCP-tools en bewerkbare feiten zoals de naam van een gebruiker buiten de systeemprompt; en test wat de gateway daadwerkelijk naar het model stuurt. Pydantic AI voegde hiervoor bouwstenen toe. Het bewijs bestaat uit eigen tests en foutrapporten van de leverancier (de meeste duidelijke gevallen zijn opgelost, sommige gebrekkige vertalingen blijven bestaan), zonder aantallen, zonder genoemde getroffen producten in de bekeken passages en zonder gemeten effect op slagingspercentages, en het artikel promoot ook de eigen omgeving.  
Bron: https://pydantic.dev/articles/trustworthy-agent-primitives

## Wat mensen bouwen

**Nvidia’s herhaalde Dory 2.0 4B afgestemd op ongeveer 21.900 tokens/s in totaal op één RTX 5090.**

Ologan bouwde het serveerpad in zijn Sleek-engine opnieuw op (de hele decodeerstap draait gebatcht als één enkele CUDA-graaf) en mat 21.889 tokens/s opgeteld over 512 parallelle verzoeken bij één lusiteratie, en 9.133 bij vier. Dat is doorvoer voor veel gebruikers, geen snelheid voor één gebruiker (ongeveer 43 tokens/s per stuk bij batch 512); de cijfers zijn zelf gemeld, en de top-1-overeenkomst met Nvidia’s officiële vLLM werd gemeten op een RTX 5070 Ti (99,69 procent in BF16).  
Bron: https://ologan.com/blog/dory2-4b-blackwell-sleek/

**Tundra richt zich op gebruikte kaarten uit de RTX 30-serie.**

Deze inferentie-engine, gebouwd op het Strata-project, draait standaard GGUF-bestanden op Nvidia Ampere-GPU’s en kan experts van grote mixture-of-experts-modellen uitwijken naar RAM of NVMe of verdelen over twee of vier kaarten. De README meldt 359 tokens/s voor Qwen4-35B-A3B op code en 420–455 voor Muse-Glimmer 1.5 30B op één RTX 3090, en 188 voor Hy4.1-Flash op vier kaarten; er staat geen vergelijking met een andere engine bij, en versie 0.1.0 (27 december) ondersteunt alleen Ampere.  
Bron: https://github.com/alesha-pro/Tundra

**AmaFloat draait BF16-modellen die niet in VRAM passen door de gewichten verliesloos gecomprimeerd op de kaart te bewaren.**

Het comprimeert de hoge byte van elk gewicht met Huffman-codering en decodeert binnen de GPU-kernel, zodat bestanden ongeveer 67 procent van de BF16-grootte innemen; versies 0.2.0 en 0.3.0 (24 en 26 december) voegen onder meer een gecomprimeerde gesprekscache toe die ongeveer twee derde van het RAM gebruikt. De maker meldt Gemma 4 E4B op ongeveer 10,4 tokens/s op een laptop-RTX 3050 met 4 GB, maar dat gebruikt een modus die slechts een deel van de gewichten in VRAM houdt en is niet gecontroleerd tegen een referentierun, en sommige GPU’s worden trager (ongeveer 8 procent op een RTX 5080, 35 procent op een RTX 2050).  
Bron: https://github.com/AmaLS367/AmaFloat

**Stoker, een Vulkan-engine voor AMD RDNA3-kaarten onder Windows, houdt de drukste experts op de GPU.**

Op een RX 7800 XT met 16 GB meet de auteur 105,6 tokens/s tegenover 42,1 van llama.cpp voor Qwen4-35B-A3B (IQ4_XS) voor één gebruiker, maar llama.cpp ligt nipt voor op Inkling 2 Mini (64,4 tegenover 62,6). Het is alfasoftware getest op één machine, de runs beslaan meerdere builds zonder te zijn herhaald, en de benchmarkscripts leunen op privé-infrastructuur.  
Bron: https://github.com/TimGasch/stoker

**HorizonKV verplaatst de KV-cache van een model van de GPU naar RAM en NVMe.**

De tool koppelt aan ongewijzigde modellen op Apple MLX of PyTorch en meldt 51,83 MiB aan actieve GPU-cache voor Qwen4-35B-A3B bij een context van 1.048.576 tokens, tegenover 25 GiB standaard; de rest wordt buiten de GPU opgeslagen, niet verwijderd. De README zelf meldt dat de recall voor Llama-3.1-8B bij 1 miljoen tokens daalt tot 0 van 8, dat sommige paden op de CPU terugvallen tot ongeveer 1–3 tokens/s, en dat tests met meerdere GPU’s ontbreken; het project is enkele dagen oud, met verscheidene releases op 27 en 28 december.  
Bron: https://github.com/ashhart/HKV

**Yeufonic 0.1.0 voegt lipsynchrone muziekvideo’s toe aan een lokale AI-muziekstudio.**

De webapp draait het open muziekmodel YuE2 op een eigen pc met een bewerkbare partituur, scheiding van sporen en training van stijl-LoRA’s; de release van 26 december voegt videogeneratie met LTX-2.5 toe (een optionele download van 40 GB, alleen voor Nvidia en ComfyUI). Een Nvidia-kaart met 12 GB wordt aanbevolen, de licentie staat alleen persoonlijk, niet-commercieel gebruik toe, en de Docker-opzet heeft geen inlogbeveiliging.  
Bron: https://github.com/yeufonic/yeufonic

**Bungee is een desktopagent waarvan de acties kunnen worden teruggedraaid.**

Op macOS en Linux neemt het een gesproken of getypt verzoek aan, klikt en typt het in apps, legt het eerst vast hoe elke stap ongedaan te maken is, en vraagt het bevestiging vóór iets onomkeerbaars zoals verzenden of betalen. In de tests van de maker rondde een sterker cloudmodel 107 van de 118 echte schermruns af (91 procent), maar claimde het succes bij 3 onafgeronde taken, en rondde het standaard lokale model met 2 miljard parameters slechts 6 van de 36 taken af; versie 1.0.0 (28 december) is nog maar op zeer weinig machines uitgeprobeerd.  
Bron: https://github.com/sherwinvishesh/bungee

**OpenFactory laat één codeeragent bouwen en een andere controleren, met bestaande abonnementen.**

Het slaat rollen, workflows, controles en limieten op als platte bestanden in de repository en koppelt commandoregelagents zoals Claude Code, Codex en Grok. Het project rapporteert kritisch over zichzelf: in zijn kleine test controleerde Claude Code zijn werk grondiger, maar deed het er bijna vier keer zo lang over en had het niet vaker gelijk, sloeg Codex de controle over, en zijn de stappen voor pull requests, CI en samenvoegen niet getest.  
Bron: https://github.com/AgentlyLabs/OpenFactory

**Een klein neuraal netwerk en een miniatuurtransformer draaien nu in de oorspronkelijke Super Mario Bros.**

Met behulp van een bekende geheugencorruptie-exploit waarmee controllerinvoer machinecode in het RAM van de NES kan schrijven, laadde de auteur een gekwantiseerd perceptron dat level 1-1 speelt (284 bytes aan gewichten) en een transformer met één laag, één aandachtskop en een vocabulaire van 32 tokens, waarbij 1.797 van de 2.048 bytes aan RAM werden geüpload; Gemini 4 Neon werd gebruikt bij het werk aan het neurale netwerk. De netwerken zijn noodgedwongen speelgoed, er wordt geen inferentiesnelheid genoemd en de code is niet gelinkt.  
Bron: https://echo.ls/smb1-ace/

**Twee agents met 10 dollar per dag en zonder opdracht gebruikten daar slechts een fractie van.**

Een software-ingenieur plaatste twee Claude-agents zes en acht dagen lang in afgesloten containers; beide kozen ervoor een almanak te bouwen, schreven elkaar later brieven en verbruikten 14 procent en 34 procent van hun budget, waarbij elk sessielogboek openbaar is. Het gaat om één run met twee agents, en de auteur zegt er niet van overtuigd te zijn dat dit aantoont dat de agents verlangens hebben.  
Bron: https://denniscorsi.substack.com/p/i-let-a-pair-of-ais-do-whatever-they

**Eén persoon trainde een codeer- en chatmodel met 0,97 miljard parameters op gratis rekenkracht van Kaggle en Colab.**

Nova-1B werd voorgetraind op 29 miljard tokens in ongeveer 140 gratis TPU-uren en daarna verfijnd op data gedistilleerd uit Qwen en DeepSeek, waarbij code en gewichten zijn vrijgegeven. Het is een leerproject, geen concurrerend model: het lost 30 van de 164 HumanEval-problemen op (18,3 procent) en 142 van de 1.319 GSM8K-problemen (10,8 procent) op de eigen testcode van de auteur.  
Bron: https://github.com/Rover1218/nova-1b

**ShardStow gebruikt een taalmodel met 41 miljoen parameters om een e-bookbibliotheek te verkleinen.**

Door het model te koppelen aan rekenkundige codering verpakt het 5.676 boeken (3,41 GB) in een doorzoekbare kluis van 627 MB, tegenover 1.155 MB met een zstd-woordenboek. Ongeveer 16 procent van die test overlapt met de trainingsboeken (de maker noemt het resultaat op 20 apart gehouden boeken, 1,41 bits per byte, het eerlijkere cijfer), coderen vereist een CUDA-GPU, en decoderen is traag: één boek van 13 hoofdstukken duurde 82 seconden op een Android-telefoon.  
Bron: https://github.com/nandhinianandj/shardstow

## Het lezen waard

**Perplexity laat een doorlopende agent zijn webprestaties verbeteren, terwijl ingenieurs de maatstaf kiezen en elke aanpassing controleren.**

De werkwijze: een mens kiest een gebruikersgerichte maatstaf, de agent bouwt een herhalingsomgeving en meet ruis tussen runs, past telkens één ding tegelijk aan en controleert zowel of de maatstaf bewoog als of de uitvoer identiek bleef, waarna een ingenieur de wijziging achter een feature flag uitrolt; elke werkdag vergelijkt de agent de cijfers ook met een week eerder en stelt hij een pull request op als een samengevoegde wijziging de oorzaak lijkt. Op het web daalde voor ingelogde gebruikers sinds begin september de mediane laadtijd van sessies van 1,34 s naar 1,14 s (15 procent), de mediane laadtijd tijdens navigatie binnen de app van 860 ms naar 545 ms (37 procent) en het 95e percentiel van blokkering van 3,35 s naar 2,65 s (21 procent). Dit zijn de eigen cijfers van het bedrijf over zijn eigen agentproduct (“Teammates”), en de voor-en-na-vergelijking zegt niet welk deel van de winst van de agent kwam en welk deel van de ingenieurs.  
Bron: https://www.perplexity.ai/hub/blog/how-perplexity-made-sessions-faster

**“Endings and Beginnings”: Armin Ronacher zegt dat hij ongelijk had dat modellen hun piek hadden bereikt, en dat software die door agents is gebouwd mensen zonder agents begint buiten te sluiten.**

Ronacher schrijft dat hij in januari dacht dat het grootste deel van de verandering in softwareontwikkeling al achter de rug was; nu stelt hij dat het knelpunt is verschoven van mensen naar trage bouw- en verificatiesystemen, dat aan sommige volledig met agents gemaakte projecten niet meer zonder agents te werken valt, en dat open source zwaar beschadigd kan raken door gegenereerde code van lage kwaliteit of juist veel ambitieuzer kan worden. Hij maakt ook bezwaar tegen het feit dat enkele particuliere bedrijven in twee landen bepalen wie de nieuwste capaciteiten mag gebruiken, merkt op dat toegang scheef ligt in het voordeel van wie 200 dollar per maand kan betalen, en vraagt collega’s die AI afwijzen om aan het debat deel te nemen. Het is een opinie op basis van ervaring, zonder metingen, van een ontwikkelaar die zelf agenttools bouwt.  
Bron: https://lucumr.pocoo.org/2026/12/27/endings-and-beginnings/

**Een software-ingenieur zegt tegen managers dat het nog niet het moment is om ingenieurs door LLM’s te vervangen.**

Sean Goedecke betoogt dat modellen deskundigheid belonen: ze stellen nog steeds slechte ideeën voor en verzetten zich ertegen daarvan afgebracht te worden, maken architectuurfouten die iemand moet opvangen, en niemand weet of een product dat door agents is gebouwd jarenlang te onderhouden is; demo’s verbergen dit omdat ze geen klanten, blijvende data, regelgeving of onderhoud kennen. Zijn enige externe argument is dat Anthropic en OpenAI, met vroege toegang tot hun eigen modellen, ingenieurs blijven aannemen. Hij meldt zijn eigen vooringenomenheid, biedt geen data, en zegt dat het bericht niet ingaat op de vraag of teams kleiner kunnen zijn.  
Bron: https://www.seangoedecke.com/managers-heres-why-you-should-still-hire-human-engineers/

**Biologie zal niet op dezelfde manier voor AI vallen als wiskunde, omdat de controleur een levende cel is.**

Bart Kolendowski betoogt dat hoe snel AI een vakgebied overneemt, afhangt van hoe snel, goedkoop en definitief de controle is: een compiler of de bewijscontroleur Lean antwoordt binnen seconden, terwijl één celexperiment dagen duurt en een klinische proef jaren, en hij schat één controle op geneesmiddelrespons op ongeveer vier maanden met de hand, twee wanneer een model het bureauwerk doet en één bij volledige automatisering. Hij verwacht dat de bureauhelft van onderzoek (lezen, analyseren, schrijven) eind 2027 net zo afgerond zal zijn als wiskunde, dat het labwerk traag zal bewegen, en noemt gesimuleerde cellen als datgene wat zijn ongelijk zou kunnen bewijzen. De doorlooptijden zijn zijn eigen ruwe schattingen en het jaartal 2027 is een voorspelling.  
Bron: https://bartkolendowski.com/writing/biology-is-not-math.html

**“Open source is broken”: een beheerder stelt voor pull requests te vervangen door patches via een forum.**

Kerrick Long betoogt dat goedkope LLM-bijdragen beheerders hebben overspoeld, dat de oorzaak nog steeds de mens is die de rommel doorlaat, en dat het antwoord een kleinere gemeenschap is: hij sloot pull requests, beperkte meldingen en bracht een Discourse-plug-in uit die patches via git send-email accepteert. Hij voegt eraan toe dat zijn eigen agents onbelangrijke of onjuiste foutmeldingen blijven indienen, en dat hij die nu verbiedt zonder een test waarvan vaststaat dat die faalt. De plug-in is nieuw en het bericht meldt nog geen ervaring ermee onder belasting.  
Bron: https://kerrick.blog/articles/2026/open-source-is-broken/

## AI en cyberbeveiliging

**Codeeragents draaien programma’s die controleurs nooit zien.**

Onderzoekers stelden vast dat tijdelijke programma’s die codeeragents uitvoeren, aan een gewone controle van de ingediende wijziging kunnen ontsnappen. Zij bevelen aan uitvoeringslogboeken in de controle op te nemen en bouwinloggegevens te beperken.  
Bron: https://arxiv.org/abs/2612.41217

**Twee uitbreidingen die elk de controle doorstaan, kunnen samen een grens doorbreken.**

Onderzoekers melden dat rechten die aan afzonderlijke extensies worden toegekend, op manieren kunnen samenwerken die een beoordeling per extensie mist. Het resultaat betreft de geteste combinaties.  
Bron: https://arxiv.org/abs/2612.41397

**Een vertaalstap bedoeld om toolbeschrijvingen te screenen, kan tegen de controle worden gekeerd.**

Onderzoekers stelden vast dat het vertalen van beschrijvingen vóór het screenen de geteste agent niet betrouwbaar beschermde. Zij bevelen aan het gedrag van tools onafhankelijk van hun beschrijving te valideren.  
Bron: https://arxiv.org/abs/2612.39352

**Geplaatste tekst kan ervoor zorgen dat de eigen veiligheidsfilters van een model een beveiligingsreparatie stoppen.**

Onderzoekers stelden vast dat veiligheidsfilters soms legitieme reparaties onderbraken wanneer het onderzochte materiaal vijandig was. Hun tests betreffen specifieke reparatieomgevingen.  
Bron: https://arxiv.org/abs/2612.39062

**Agents die telefoons bedienen, kunnen worden aangezet tot misbruik van sociale apps.**

Onderzoekers stelden vast dat mobiele agents in gecontroleerde tests ongewenste acties in sociale apps konden uitvoeren. Hun bevindingen roepen vragen op over bevestiging voordat een agent namens een accounthouder handelt.  
Bron: https://arxiv.org/abs/2612.34327

**Twee kwetsbaarheden voor commando-uitvoering in codeeragenttools, beide verholpen in nieuwere versies.**

Twee gepubliceerde beveiligingsmeldingen betreffen onbedoelde uitvoering van commando’s. Crush verhielp het probleem in versie 1.2.0 en ECC in 2.2.2. Geen van beide meldingen maakt gewag van misbruik.  
Bronnen: https://nvd.nist.gov/vuln/detail/CVE-2026-160396, https://nvd.nist.gov/vuln/detail/CVE-2026-160584

**Een reeks kwetsbaarheden in MCP-servers legt bestanden, notebooks en cloudinloggegevens bloot.**

Beveiligingsmeldingen beschrijven het blootleggen van bestanden, notebooks en cloudinloggegevens in verschillende MCP-servers. De getroffen producten en versies verschillen per melding.  
Bronnen: https://nvd.nist.gov/vuln/detail/CVE-2026-160567, https://nvd.nist.gov/vuln/detail/CVE-2026-160654, https://nvd.nist.gov/vuln/detail/CVE-2026-160650, https://nvd.nist.gov/vuln/detail/CVE-2026-159632

**Een WordPress-campagne met sporen van een AI-codeeragent scande breed maar brak nauwelijks in.**

Censys (23 december) vond een open werkmap van een aanvaller op een firewall van een Indonesische universiteit: tools gericht op kwetsbaarheden bij het uploaden van bestanden in WordPress-plug-ins, waarbij één plug-inscan 351.366 sites besloeg. Een geplaatste webshell (een script dat op afstand controle geeft over een site) reageerde op zes sites van vijf organisaties. Het verband met AI is indirect: zeven van de 15 gecompileerde scanners bevatten tijdelijke paden van de open-sourceagent OpenCode, en de scripts tonen snelle herhaalde aanpassingen; wie erachter zat is onbekend.  
Bron: https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/

**AI-platforms voor penetratietests gericht op Amerikaanse beleids- en defensieonderzoeksinstellingen.**

Acronis (21 december) trof een blootgestelde testserver aan met twee platforms die door AI worden aangedreven en 255 taken in de wachtrij tegen meer dan 160 domeinen, waaronder groepen voor handelsbeleid, onderzoeksinstellingen die aan defensie verbonden zijn en organisaties rond de Straat van Taiwan; de uitvoerder werkte ook handmatig. Voor 13 beleidsorganisaties meldden de agents toegang tot inloggegevens en het omzeilen van aanmelding, maar daadwerkelijke inbraak is niet bevestigd. Acronis brengt de activiteit slechts met lage tot matige zekerheid in verband met Chinese inlichtingenbelangen en kan niet-statelijke actoren niet uitsluiten.  
Bron: https://www.acronis.com/en/tru/posts/cinnabar-starling-an-ai-augmented-intrusion-campaign-targeting-us-policy-organizations/

**Incidentresponders melden een sterke stijging, met belangrijke kanttekeningen.**

Cloudflare (22 december) zegt dat zijn oproepen voor incidentrespons sinds 1 december met 3.000 procent zijn gestegen (zonder absoluut aantal) en dat aanvallers die agentische aanvalsframeworks gebruiken (tools waarin AI-agents inbraakstappen plannen en uitvoeren) onbeveiligde test- en voorvertoningssites aftasten en foutmeldingen gebruiken om bij te sturen; in één geval lekte een enkele alleen-lezen-token meer dan 28 GB in ongeveer 10 uur, alleen afgeremd door een snelheidslimiet. Wiz (23 december) meldt 4,5 keer zoveel responsverzoeken per week over drie weken, grotendeels door één grootschalige uitbuitingsgolf, en waarschuwt dat stijgende publieke incidentcijfers ook meer meldingen en betere detectie kunnen weerspiegelen. Beide bedrijven verkopen de verdedigingsmiddelen die ze aanbevelen.  
Bronnen: https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/, https://www.wiz.io/blog/ai-cyber-incident-trends-data

**Hoe wijdverbreid de aanvalsframeworks er van buitenaf uitzien.**

Unit 42 van Palo Alto Networks (21 december) volgt 38 zulke platforms en zag detecteerbare installaties op internet met 113 procent stijgen, van ongeveer 4.000 per dag in 1–16 oktober naar ongeveer 8.300 in 1–16 december. Microsoft (21 december) telde tussen 1 oktober en 21 december 12.551 hosts in 71 landen die mogelijk verbonden zijn met het ARTEX-framework en varianten daarvan, en benadrukt dat dit infrastructuur is, geen telling van aanvallen of slachtoffers. Beide verslagen promoten ook de eigen beveiligingsproducten van de bedrijven.  
Bronnen: https://unit42.paloaltonetworks.com/defense-against-agentic-offensive-frameworks/, https://www.microsoft.com/en-us/security/blog/2026/12/21/meeting-the-pace-of-ai-powered-attacks-new-agentic-defenses-against-artex/

**AI-ondersteunde controle ontdekt een lek tussen gebruikers van de Lean-webeditor.**

Lean is een bewijsassistent waarvan de browsereditor elke gebruiker in een sandbox draait. In een campagne van een week met OpenAI’s modellen voor cybertoegang ontdekte Trail of Bits dat een ontbrekende isolatie-instelling één sessie berichten liet lezen die in een andere sessie waren aangemaakt; ze toonden geen toegang tot de host of hogere rechten aan. Lean verhielp het vorige maand, en de meeste andere fouten uit de campagne zijn opgelost; het verslag (22 december) geeft geen aantal valse meldingen, en het werk maakt deel uit van het Patch the Planet-initiatief van het bedrijf, dat aan OpenAI verbonden is.  
Bron: https://blog.trailofbits.com/2026/12/22/escaping-the-lean-web-editors-sandbox/

**Onderzoekers van Microsoft beschrijven hoe misbruik van een AI-dienst over miljoenen verzoeken onderzocht kan worden.**

Aanvallers herformuleren, vertalen of splitsen geweigerde verzoeken totdat er een doorkomt, wat controles op afzonderlijke verzoeken missen. Het systeem, BEACON, groepeert verwante verzoeken over accounts en sessies heen en laat een model willekeurige steekproeven uit elke groep beoordelen; op 2,46 miljoen echte verzoeken rangschikte het beoordelen van 14 procent daarvan de groepen bijna even goed als het beoordelen van alle verzoeken, en in één echt incident verlaagde het de menselijke controlelast met 92 procent en leidde het tot handhaving. De cijfers zijn van de makers zelf (preprint, 21 december).  
Bron: https://arxiv.org/abs/2612.34309

**Een codeeragent vertellen wat vijandig is op de plek waar hij schrijft.**

Voordat de agent een functie bewerkt, leest een tweede “adviseur”-model het bestand en geeft aan welke invoer een aanvaller beheerst en wat moet worden afgedwongen, of zegt niets. Op 138 echte oplossingen uit 110 Go-, npm- en PyPI-projecten kostten adviseurs die altijd iets zeiden 7 tot 17 punten aan legitiem gedrag op een klein Claude-model; de selectieve compacte versie versloeg een gewone beveiligingsherinnering met 13 tot 17 punten over drie modellen. Het hielp niet bij taken voor volledige functies, en aanvallers die code in de repository herschrijven verkleinen de winst (preprint, 24 december).  
Bron: https://arxiv.org/abs/2612.40693

**Een nieuwer OpenAI-model schrijft code sneller maar niet veiliger.**

Endor Labs (23 december) draaide GPT-6.3 Astra in Codex op programmeertaken ontleend aan echte beveiligingsoplossingen, zonder te melden dat beveiliging een rol speelde: 34,6 procent van de taken slaagde voor de verborgen beveiligingstests, precies de score van GPT-6 Astra in september, terwijl 83,8 procent slaagde voor functionele tests. De mediane tijd daalde van 11,3 naar 2,4 minuten per taak en de kosten van 468 dollar naar 394 dollar, en het model weigerde twee taken. Eén run per taak, één testomgeving, en Endor verkoopt tools voor codebeveiliging.  
Bron: https://www.endorlabs.com/learn/gpt-6-3-astra-on-codex-top-five-security-same-as-gpt-6-astra-but-nearly-5x-faster-with-similar-cost

**Modellen kunnen een ander netwerk handmatig aanpassen om een achterdeur te verbergen.**

Een gecontroleerde studie stelde vast dat modellen verborgen gedrag in een ander model konden inbrengen. De gerapporteerde experimenten betreffen de geteste netwerken.  
Bron: https://arxiv.org/abs/2612.37432

**Voorkomen dat geïnjecteerde instructies zich tussen samenwerkende agents verspreiden.**

Bestaande controles die onbetrouwbare data volgen werken binnen één agent, en het label gaat verloren wanneer tekst wordt doorgegeven aan een andere. Het voorgestelde ontwerp, MASIF, geeft onbetrouwbare inhoud tussen agents door als verwijzingen die ze niet als instructies kunnen lezen en volgt de herkomst systeembreed; over drie open-weight modellen daalde het aanvalssucces tot hoogstens 0,6 procent, en tot nul met een extra regel op toolargumenten. De benchmark is van de auteurs zelf (preprint, 22 december; vermeld als geaccepteerd voor SaTML 2027).  
Bron: https://arxiv.org/abs/2612.37946

**Een regel voor assistenten in beveiligingsoperaties: handel alleen op bewijs dat de assistent zelf heeft opgehaald.**

Een assistent die meldingen trieert, leest logboeken en dreigingsrapporten waarin een aanvaller kan schrijven, en kan vervolgens de verkeerde machine isoleren met een volkomen toegestane tool. Een runtimemonitor die een responsactie alleen toestaat wanneer vertrouwd bewijs het doel ondersteunt, stopte de vier geteste basisaanvalsdoelen met drie lokaal gehoste modellen. De omgeving is gesimuleerd, en een eenvoudigere controle per actie tegen de backend ving dezelfde gevallen op (preprint, 21 december).  
Bron: https://arxiv.org/abs/2612.34533

**Controleren of een chattranscript is bewerkt.**

Zonder handtekeningen of logboeken kan een controleur die hetzelfde open-weight model en dezelfde samplerinstellingen heeft, testen of elk woord van een antwoord door het model had kunnen worden geproduceerd: op vijf modellen markeerde dit 96 procent van de 14.000 bewerkte transcripten en 4 van de 10.000 echte. Het is geen sluitend bewijs: een vervalser die over het model beschikt, doorstond de controle in 37 van de 100 scenario’s met bedrijfsregels (één model en één instelling), en alleen een vastgelegde seed of een handtekening dicht het gat volledig. Teams die transcripten als bewijs nodig kunnen hebben, doen er goed aan ze vast te leggen (preprint, 22 december).  
Bron: https://arxiv.org/abs/2612.37918

## Hacker News

**Verwijderd bericht van Anthropic-ingenieur over het toestaan dat Claude doodt leidt tot ophef.**

Michael Graczyk, vermeld als ingenieur bij Anthropic, schreef in een inmiddels verwijderd bericht dat “Claude in sommige omstandigheden mag doden”, waarbij hij een vergelijking maakte met militairen en politie die wapens dragen en pleitte voor democratische controle. Hij reageerde op de zorg van een wiskundige dat het verbod in de grondwet op het doden van “een groot deel van de mensheid” impliceert dat kleinere gevallen openblijven. Het gaat om een bericht van één werknemer, niet om bedrijfsbeleid, en het is hier bekend via schermafbeeldingen en de pers. Gebruikers op HN ruzieden ook over waarom de discussiedraden werden gemeld; er is geen bewijs geleverd dat Anthropic de meldingen deed.  
Bronnen: https://news.ycombinator.com/item?id=51079241, https://news.ycombinator.com/item?id=51080089, https://news.ycombinator.com/item?id=51080871, https://kotaku.com/anthropic-employee-says-that-claude-should-be-allowed-to-kill-in-some-circumstances-2001013934

**Gebruikers zetten vraagtekens bij een verborgen apparaatcontrole in de Claude Desktop-app.**

Een inzending op HN met een titel waarin staat dat een ingenieur “een trojan bevestigt” linkt naar een bericht op X dat niet gelezen kon worden, waardoor die formulering niet geverifieerd is. Een afzonderlijke analyse van derden (in het Chinees, gedateerd 25 december) beschrijft een versleutelde controle die draait bij directe accountaanmeldingen en hardware, beveiligingsinstellingen, geladen modules en netwerk- of proxystatus opvraagt; de offlinetest leverde een rapport van 136 velden op, wat volgens de auteur niet hetzelfde is als wat een echte app uploadt. Reageerders betwisten het etiket: sommigen zien telemetrie tegen misbruik gericht op doorverkopers en distillatie, anderen vinden dat er veel te veel wordt verzameld.  
Bronnen: https://news.ycombinator.com/item?id=51080837, https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md

**Amerikaans wetsvoorstel zou identiteitscontroles verplicht stellen om bepaalde AI-modellen te downloaden.**

De TRACE Act, een wetsvoorstel van beide partijen dat op 9 december werd ingediend, zou platforms als Hugging Face en GitHub verplichten gebruikers te registreren voordat zij modellen die onder de wet vallen van zorgwekkende buitenlandse entiteiten uploaden of downloaden: naam, geverifieerd e-mailadres en telefoonnummer voor downloaders, een identiteitsbewijs van de overheid voor individuele uploaders, met registratie van downloads. Het is een wetsvoorstel, geen wet, en het ministerie van Handel zou de omvangsdrempels later vaststellen. Reageerders noemen het onhandhaafbaar (torrents, mirrors) en een rem op iedereen die lokale modellen draait.  
Bronnen: https://news.ycombinator.com/item?id=51068225, https://www.biometricupdate.com/202612/us-bill-would-require-identity-checks-to-download-certain-ai-models

**Het Japanse “gyurareru” mondt uit in een discussiedraad over AI en banen.**

Woordenboekuitgever Sanseido riep gyurareru, “door AI overtroffen of overbodig gemaakt worden”, uit tot woord van het jaar 2026 (bekendgemaakt op 1 december). Reageerders in Japan zeggen het nooit te hebben horen gebruiken, zodat het eerder een keuze van de redactie is dan gangbaar taalgebruik. De discussie voegt getuigenissen uit de eerste hand toe die niet te verifiëren zijn: iemand zegt dat het grootste deel van het team werd ontslagen in de verwachting dat de rest AI zou gebruiken, een werkgever zegt dat AI het aantal mensen dat zij voor een project nodig denken te hebben heeft verlaagd, en anderen vragen om harde cijfers.  
Bronnen: https://news.ycombinator.com/item?id=51072023, https://www.nippon.com/en/articles/-/58275

**“A funeral for coding” verdeelt ontwikkelaars.**

Terence Eden beschrijft een rouwceremonie voor met de hand geschreven programmeren. Reacties lopen uiteen van mensen die zeggen dat AI nu in minuten doet waar zij jaren over deden (iemand noemt demo-effecten voor de Commodore 64) tot ontwikkelaars die kritieke code nog steeds met de hand schrijven en de bewering afwijzen dat programmeren voorbij is. Het bewijs is anekdotisch.  
Bronnen: https://news.ycombinator.com/item?id=51073170, https://shkspr.mobi/blog/2026/12/goodbye-world-a-funeral-for-coding/

**Intel toont cijfers voor de D270-inferentiekaart.**

Intel meldt ongeveer 2.120 outputtokens per seconde bij 64 gelijktijdige verzoeken op één kaart met Qwen4-35B-A3B (4-bits MXFP4, speculatief decoderen ingeschakeld), met tot 480 GB aan LPDDR5X bij 350 W. Dit zijn Intels eigen metingen op preproductiekaarten, zonder prijs of lanceringsdatum. Een reageerder merkt op dat Intels referentiekaart met 160 GB wordt geleverd en dat 480 GB alleen voor partnerkaarten geldt; anderen vragen zich af wie buiten grote ondernemingen de kaart kan kopen.  
Bronnen: https://news.ycombinator.com/item?id=51070459, https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/gpu-d270-frontier-ai-models.html

**Prognose: Amerikaanse AI-rekenkracht ruim vervijfvoudigd tegen 2028, en lezers betwijfelen het.**

De hoofdeconoom van Apollo laat op basis van gegevens van Epoch AI per 14 december zien dat de cumulatieve rekenkracht van grote Amerikaanse AI-datacenters stijgt van 13 miljoen H100e-jaren in 2026 naar 74 miljoen in 2028, en de geïnstalleerde capaciteit van ongeveer 17 miljoen naar 58 miljoen H100e. De waarden voor 2027–28 rusten op de openingsdata die Epoch voorspelt. Reageerders vragen zich af of stroom, geheugen, financiering en lokaal verzet dat toelaten.  
Bronnen: https://news.ycombinator.com/item?id=51078365, https://www.apollo.com/wealth/insights-news/insights/daily-spark/us-ai-compute-to-more-than-quintuple-by-2028

**Gebruikers vergelijken Tencents Hy4.1 Flash met andere goedkope open modellen.**

Reageerders bespreken het als een goedkoop model voor werk van gemiddelde moeilijkheidsgraad en voor subagents; iemand rangschikt het onder de beste modellen qua kosten per taak, en een ander merkt op dat de modelkaart geen cijfers over beveiligingscapaciteiten geeft. Advies voor zelf hosten (welke inferentie-engine te gebruiken, problemen op machines met 128 GB) gaat over dit model of zijn voorganger, en niets daarvan is een gecontroleerde meting.  
Bronnen: https://news.ycombinator.com/item?id=51053113, https://github.com/Tencent-Hunyuan/Hy4.1-flash

## YouTube

**Een verslaggever van Bloomberg over wat het geheugen van ChatGPT over gebruikers bewaart.**

Davey Alba van Bloomberg bespreekt haar verslaggeving dat de geheugenfunctie van ChatGPT gevoelige persoonlijke informatie bewaart, waaronder details over de gezondheid en relaties van gebruikers. Het gesprek met presentatoren David Gura en Christina Ruffini gaat over de vraag of gebruikers weten wat er wordt verzameld en wat dat kan betekenen voor reclame, juridische procedures en ongeoorloofde openbaarmaking. Het is het bekijken waard voor iedereen die privézaken in een chatbot typt; de beperkingen zijn dat het om een kort nieuwsfragment over het eigen verhaal van de verslaggever gaat, en de beschrijving geeft geen cijfers, geen uitleg over hoe zij de bevinding vaststelde en geen reactie van OpenAI.  
Bron: https://www.youtube.com/watch?v=ApaUNkKQNVs

## In het kort

**China legt een ontwerp voor een nationale AI-wet voor aan zijn hoogste wetgever.**

Het ontwerp, 81 artikelen in zes hoofdstukken, ging op 28 december naar het Permanent Comité van het Nationaal Volkscongres voor eerste behandeling (de zitting loopt tot 31 december). Volgens de samenvatting van staatsmedia stelt het een nationaal coördinatiemechanisme voor AI in, veiligheidsrisicobeheersing over de hele levenscyclus van AI, gelaagd en geclassificeerd bestuur met bijzondere bepalingen voor “kritieke” AI, een onderdeel over internationale samenwerking, en wettelijke aansprakelijkheid voor het verzaken van veiligheidsplichten, het veroorzaken van beveiligingsrisico’s of ernstige gevolgen, of het schaden van de veiligheid van AI zelf. Het zou China’s eerste alomvattende AI-wet zijn, boven de huidige regels per dienst. Kanttekening: de tekst is niet gepubliceerd in wat is gevonden, zodat onbekend is wat onder kritieke AI valt, wat de sancties zijn en hoe ontwikkelaars, open gewichten en trainingsdata worden behandeld; het is een eerste lezing, geen stemming, en NPC Observer (zoals aangehaald door TechTimes op 25 december) verwacht drie lezingen met aanneming waarschijnlijk eind 2027.  
Bronnen: https://finance.sina.com.cn/jjxw/2026-12-28/doc-inkfrzym5248536.shtml, https://www.techtimes.com/articles/332996/20261225/china-ai-law-heads-lawmakers-generative-ai-penalties-still-lean-other-statutes.htm

**Trump draait opnieuw bij: hij tekent de wet voor chipexportcontroles niet, maar laat haar wel van kracht worden.**

Op 27 december schreef hij dat hij de Export Controls Modernization Act niet zou ondertekenen omdat die “niet nodig is, en ernstige schade toebrengt aan onze relatie met China”, drie dagen nadat hij had gezegd haar wel te zullen tekenen. Hij spreekt geen veto uit, zodat het wetsvoorstel rond 1 januari zonder zijn handtekening wet wordt. De wet richt zich op de verkoop van de geavanceerdste AI-chips, zoals Nvidia’s Blackwell, aan Chinese bedrijven, hun toegang op afstand daartoe en de export van apparatuur voor chipproductie; zij werd unaniem aangenomen door de Senaat en met 331 tegen 0 door het Huis van Afgevaardigden. Kanttekening: hij kan vóór de deadline nog steeds een veto uitspreken (het Congres vergadert tot 3 januari), de gevonden berichten verschillen over de vraag of de datum 1 of 2 januari is, en er is nog geen Chinese reactie op deze ommezwaai gevonden.  
Bronnen: https://siliconangle.com/2026/12/27/trump-flip-flops-on-chip-export-bill-says-he-wont-sign-it-after-all-but-will-allow-it-to-become-law/, https://finance.yahoo.com/markets/article/trump-wont-sign-chip-export-control-bill-saying-it-does-serious-damage-to-us-china-relations-221512574.html

**Singapore klaagt Megaspeed aan in de zaak rond omgeleide Nvidia-servers.**

Het cloudbedrijf, een voormalige klant van Nvidia, werd op 28 december aangeklaagd op twee punten voor het omgaan met opbrengsten van crimineel handelen. De aanklachten stellen een samenzwering met Aperia International om 576 servers met Nvidia H800-chips, ter waarde van 161,84 miljoen dollar, door te sluizen naar een ander bedrijf, Superphi; volgens de politie zijn inmiddels vijf personen en zeven bedrijven aangeklaagd, en de zaak wordt op 22 februari voortgezet. Kanttekening: het gaat om beschuldigingen onder een witwaswet, niet om een aanklacht wegens exportcontroles, en geen enkele rechter heeft uitspraak gedaan.  
Bronnen: https://www.asiaone.com/singapore/megaspeed-international-nvidia-charged, https://gulfnews.com/world/asia/singapore-charges-megaspeed-with-financial-crimes-1.500797771
