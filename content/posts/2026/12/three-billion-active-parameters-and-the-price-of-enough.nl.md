+++
title = "Drie miljard actieve parameters: wat kost goed genoeg?"
slug = "drie-miljard-actieve-parameters-wat-kost-goed-genoeg"
description = "Alibaba heeft Qwen4-35B-A3B uitgebracht onder de Apache 2.0-licentie en zijn nieuwe architectuur verkleind tot een model dat per token maar drie miljard parameters activeert. Op ontwikkelaarsfora en onder mensen die modellen op eigen hardware draaien, verschuift de discussie van de hoogste benchmarkscore naar een praktischer vraag: hoe goedkoop, snel en beheersbaar moet een open model zijn voordat een cloudabonnement van tweehonderd dollar zijn geld niet meer waard is?"
tags = ["models", "community", "business"]
date = 2026-12-04T06:00:00+01:00
draft = false
+++

Om half zes ’s ochtends tikt de radiator aan. Nog voor het water kookt, valt het blauwe licht van een terminalvenster over mijn bureau. De downloadteller kruipt voorbij de tachtig gigabyte. Naast mijn knie zoemt de ventilator van één gewone grafische kaart op zijn laagste toerental. Twee jaar geleden maakte ik een middag vrij om op modelgewichten te wachten en hield ik alvast rekening met een teleurstelling. Nu zie ik een dunbezet model met vijfendertig miljard parameters op mijn lokale schijf binnenstromen, terwijl in het volgende browsertabblad een ongelezen mail over mijn cloudrekening staat. Tussen wat thuishoort in een datacenter in San Francisco en wat stilletjes op een bureau past, zit nog maar de dikte van een kwantisatiebestand.

## Een kleine architectuur achter een misleidende naam

Op 4 december 2026 bracht Alibaba Qwen4-35B-A3B uit, het eerste publiek beschikbare model met open gewichten van de Qwen4-generatie. Het opvallendste cijfer klinkt bescheiden. Het basismodel telt vijfendertig miljard parameters, waarvan het er voor elk gegenereerd token slechts drie miljard activeert. Toch verwerkt het van huis uit tekst, beeld en video in een contextvenster van een miljoen tokens. In Alibaba’s eigen benchmarks bij de lancering haalde het model 61,8 op DeepSWE, net boven zijn veel grotere voorganger Qwen3.8-Flash-Next met 125 miljard parameters. Op FrontierCode hield Flash-Next een voorsprong van elf punten.

Wie de gewichten thuis wil draaien, merkt dat de naam weinig zegt over de benodigde ruimte. Naast het basismodel bevat de architectuur een tabel met twintig miljard parameters voor de representatie van bigrammen en trigrammen, plus een module met twee miljard parameters die meerdere tokens tegelijk voorspelt. Het volledige checkpoint op Hugging Face bevat daardoor circa 56,8 miljard parameters, verdeeld over drieëndertig bestanden van samen 113,6 gigabyte. Dat extra geheugenbeslag is rechtstreeks geërfd van Qwen3.8-Flash-Next, de generale repetitie voor de architectuur van Qwen4.

Al weken voor de lancering hadden ontwikkelaars de hoofdlijnen in kaart gebracht via openbare wijzigingsvoorstellen in OpenVINO, SGLang en Qwen-Code. Uit die commits bleken veertig lagen: dertig Gated DeltaNet-blokken en tien lagen Qwen Sparse Attention. Van de 256 selecteerbare experts zijn er acht actief naast één gedeelde expert. Het is een compacte afspiegeling van Flash-Next met zijn 512 experts en tien actieve plaatsen. De eerste mensen die de gewichten met Unsloth testten, zagen een groot verschil tussen de redeneerstanden. Op de lage stand ging het model voortvarend maar slordig te werk bij codewijzigingen. Op de hoge stand bleef het snel, zonder in de herhalingen te vervallen waar eerdere open modellen op vastliepen.

## Benchmarks tegenover onderhoudsvensters

Onafhankelijke metingen plaatsten de nieuwe release snel in perspectief. Bij het hoogste redeneerniveau gaf Artificial Analysis Qwen4-35B-A3B een score van 25 op zijn Intelligence Index. Het mat 238 tokens per seconde en gemiddeld 55 dollarcent per taak, bij API-tarieven van zes dollarcent per miljoen invoertokens en 36 tot 48 dollarcent per miljoen uitvoertokens. De grote gesloten modellen staan nog ver daarboven. Claude Fable 5.2 van Anthropic leidt dezelfde index met 65 punten. Een afzonderlijke analyse van Sebastian Raschka uit december, die releases over langere tijd volgde, liet zien dat de beste modellen met open gewichten bij hun lancering twee tot zes maanden achterliepen op de beste gesloten modellen.

Uit discussies op Hacker News en Reddit blijkt echter hoe weinig dat verschil telt voor ontwikkelaars die naar rendement kijken. Een systeembeheerder vertelde dat hij zijn Claude-abonnement van tweehonderd dollar per maand had ingeruild voor ChatGPT van twintig dollar. Qwen3.8-Flash-Next verzorgde meer dan vijfennegentig procent van zijn routinewerk aan code en infrastructuur met Ansible, Prometheus, VictoriaMetrics, Zabbix en Grafana. Andere ontwikkelaars gebruiken open modellen via OpenRouter en opencode met 150 tot 300 tokens per seconde voor onderzoek naar kwetsbaarheden en voor taken waarvan de uitkomst te controleren is. Daar wegen snelheid, lage kosten en het uitblijven van willekeurige weigeringen zwaarder dan de verfijning van een topmodel.

Productiesoftware verandert intussen trager dan het enthousiasme op de fora. Een infrastructuuringenieur bekende dat hij achter een LiteLLM-proxy en een vLLM-cluster nog steeds Qwen 3.6 27B draaide, hoewel hij Flash-Next al maanden geleden had gedownload. Een onderhoudsvenster afspreken voor een interne dienst in bedrijf kostte meer moeite dan de overstap zou besparen. Sceptici in dezelfde discussies gingen verder: bij langdurige programmeertaken zouden goedkopere open modellen ongemerkt technische schuld opbouwen en niet kunnen leveren wat topmodellen zes maanden geleden al konden. Zelfs voorstanders van gesloten modellen klonken vermoeid. Een van hen had naar eigen zeggen tegen Claude Opus 5.5 staan schreeuwen nadat het twintig dubbele functies had samengevoegd en daarbij geruisloos een dozijn moeizaam verkregen foutcorrecties had gewist.

## Wat levert het weggeven van de gewichten op?

Onder de technische vergelijkingen schuilt een onbeantwoorde zakelijke vraag. Als een ontwikkelaar in Europa of Noord-Amerika een checkpoint met Apache 2.0-licentie uit Hangzhou downloadt en het lokaal of via een tussenpersoon draait, verdient Alibaba niets aan de inferentie. Op Reddit dreven lezers de spot met de hoop dat Qwen4 betaalde gesloten modellen eindelijk overbodig zou maken. Een reageerder noemde het pure zelftroost en vroeg meteen om nog een trekje uit de inhalator. Daarna volgde de zakelijker vraag: wat schiet Alibaba er eigenlijk mee op als westerse bedrijven zijn gewichten gebruiken zonder ooit Alibaba Cloud aan te raken?

Niemand kwam met een sluitend antwoord. Wel merkte iemand nuchter op dat openheid bij een bedrijf alleen standhoudt zolang ze ook op de balans iets oplevert. Ondertussen baart de grens van wat hun hardware aankan de gebruikers meer zorgen dan de geopolitiek. Mensen met gewone werkstations smeekten Alibaba om toekomstige Flash-modellen niet zo groot te maken dat ze van vierbitskwantisatie naar tweebitscompressie met kwaliteitsverlies moeten overstappen. Elk miljard extra parameters in de selecteerbare experts sluit weer een machine uit van lokale inferentie. Elke verbetering aan de n-gramtabellen of de efficiëntie van de KV-cache geeft wat ademruimte.

Tegen zevenen kleurde het raam achter mijn monitor grijs van het daglicht en klopte eindelijk de controlesom. Ik laadde een gekwantiseerde versie van Qwen4-35B-A3B, zette het redeneerniveau op hoog en gaf het een onontwarbaar refactoringscript dat ik sinds dinsdag had laten liggen. De tokens stroomden over het scherm, zonder waarschuwing voor een gebruikslimiet, zonder 429-fout van een bovenliggende proxy en zonder oplopende teller in de hoek. Het was niet het slimste brein op aarde. Bij de tweede controle vond ik nog een randgeval waar het overheen was gestapt. Maar het was snel, het draaide lokaal en voor het werk dat vanochtend voor me lag, was dat genoeg.

## Referenties

Alibaba Qwen Team. Qwen/Qwen4-35B-A3B Model Card. [https://huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)

Artificial Analysis. Qwen4 35B A3B — Intelligence, Performance and Price Analysis. [https://artificialanalysis.ai/models/qwen4-35b-a3b](https://artificialanalysis.ai/models/qwen4-35b-a3b)

BenchLM. LLM Price vs Performance: Best Value AI Models (December 2026). [https://benchlm.ai/llm-price-performance](https://benchlm.ai/llm-price-performance)

Hacker News Community. How Far Behind Are Open-Weight Models?. [https://news.ycombinator.com/item?id=50748168](https://news.ycombinator.com/item?id=50748168)

Kazantsev, Roman. OpenVINO Commit c6574311febd99d46775c0b23e3b0530bb8acf59. [https://github.com/rkazants/openvino/commit/c6574311febd99d46775c0b23e3b0530bb8acf59](https://github.com/rkazants/openvino/commit/c6574311febd99d46775c0b23e3b0530bb8acf59)

OpenVINO Toolkit Contributors. Pull Request 40118. [https://github.com/openvinotoolkit/openvino/pull/40118](https://github.com/openvinotoolkit/openvino/pull/40118)

Plotly Engineering. Two Years of LLM Progress on Data Analysis. [https://plotly.com/blog/llm-progress-data-analysis-2024-2026/](https://plotly.com/blog/llm-progress-data-analysis-2024-2026/)

QwenLM Contributors. Qwen-Code Pull Request 15762. [https://github.com/QwenLM/qwen-code/pull/15762](https://github.com/QwenLM/qwen-code/pull/15762)

Reddit r/LocalLLaMA Community. Apsara Conference: Qwen4 Next Week. [https://www.reddit.com/r/LocalLLaMA/comments/1xif6lf/apsara_conference_qwen4_next_week/](https://www.reddit.com/r/LocalLLaMA/comments/1xif6lf/apsara_conference_qwen4_next_week/)

SGLang AMD Contributors. SGLang AMD Mono Pull Request 227. [https://github.com/sgl-project/sgl-amd-mono/pull/227](https://github.com/sgl-project/sgl-amd-mono/pull/227)
