+++
title = "De onzichtbare belasting in elke programmeeragent"
slug = "de-onzichtbare-belasting-in-elke-programmeeragent"
description = "Nieuwe benchmarks laten zien dat identieke modellen in verschillende programmeerharnesses vaak dezelfde slagingspercentages halen, terwijl de API-rekening tot vijf keer hoger uitvalt."
tags = ["agents", "research", "tools"]
date = 2026-12-05T03:59:39+01:00
draft = false
+++

Twee jaar lang discussieerden softwareontwikkelaars over welk geavanceerd taalmodel de schoonste code kon schrijven, om uiteindelijk te ontdekken dat de onzichtbare infrastructuur rond het model bepaalt hoeveel het werk kost en of het te vertrouwen is. Nieuwe empirische benchmarks uit december 2026 laten zien dat identieke modellen in verschillende programmeerharnesses vaak dezelfde slagingspercentages halen, terwijl de API-rekening vijf keer hoger uitvalt.

Om zes uur 's ochtends koelt de koffie op mijn bureau af terwijl een terminalcursor door de zoveelste refactor knippert. Een paar maanden geleden zette ik een kant-en-klare programmeeragent op een bescheiden map met Python-scripts en ging ik ontbijt maken. Toen ik twintig minuten later terugkwam, was de patch degelijk, stonden de tests op groen en vormde het sessielogboek een klein monument van verspilling. Nog voordat het model ook maar één regel van mijn code had gelezen, had de schil eromheen tienduizenden tokens aan ongebruikte tooldefinities meegestuurd, twee subagents opgestart om een bestandspad dubbel te controleren en dezelfde stacktrace uit de terminal een dozijn keer herhaald. Het model had het denkwerk gedaan, maar de machinerie eromheen had stilletjes de rekening geschreven.

## De architectuur die niemand benchmarkte

Tijdens de vroege opkomst van generatieve AI behandelde de sector grote taalmodellen als op zichzelf staande breinen. Dat beeld brokkelt af. Een model alleen schrijft tekst; het kan geen shell openen, geen bestand bewerken en niet controleren of een testsuite daadwerkelijk is gedraaid. Alles wat tekstgeneratie omzet in softwareontwikkeling zit in het agentharness: de uitvoeringslaag die de actielus aanstuurt, tools beschikbaar stelt, de gespreksgeschiedenis samenvat, staplimieten afdwingt en toetst wat de machine heeft gedaan aan de werkelijkheid.

In een systematische studie die begin december 2026 verscheen, maten onderzoekers Melissa Pan, Shuo Yang, Negar Arabzadeh, Wei-Lin Chiang, Ion Stoica en Matei Zaharia wat die omliggende laag werkelijk oplevert. Ze evalueerden drie productieharnesses – Claude Code van Anthropic, Codex CLI van OpenAI en de uitgeklede open-sourceagent Pi – naast een uitgebreide testreeks van Cursor CLI, verspreid over acht modellen en vier benchmarks: SWE-bench Lite, Terminal-Bench 2, Terminal-Bench 4 en TB-Science.

De belangrijkste bevinding ondergraaft een groot deel van de marketing rond propriëtaire programmeertools. Voor een vast model op standaardtaken maakt de keuze voor een harness zelden een statistisch aantoonbaar verschil voor het slagen van een taak, terwijl de kosten sterk uiteenlopen. Op SWE-bench Lite met GPT-5.6 Luna kostte Claude Code per run 5,1 keer zoveel als Pi, terwijl het slechts 2,2 procentpunt hoger eindigde – een verschil dat niet te onderscheiden is van ruis. Met Claude Fable 5 op dezelfde benchmark kostte Claude Code twee keer zoveel als Pi voor een verschil van 1,1 procentpunt. Op Terminal-Bench 2 met Claude Opus 4.8 gaf Codex 1,8 keer zoveel uit als Pi om exact hetzelfde slagingspercentage te bereiken. Over vergelijkbare runs heen documenteerden de onderzoekers een mediane harnessbelasting van ongeveer 1,33 keer.

## Waar de tokens stilletjes verdampen

De verspilling begint al bij de allereerste API-aanroep. Op SWE-bench Lite telde het openingsverzoek van Claude Code met Opus 5.5 in totaal 25.336 tokens en declareerde het negentien tools; een eerdere release met Opus 4.8 opende met 32.176 tokens en 23 tools. Pi opende met 2.553 tokens. Zelfs toen Claude Code op Terminal-Bench 2 zestien tooldefinities uitstelde – door schema's voor geplande taken, webtoegang en git-worktrees achter te houden – lag het startverzoek nog altijd tussen de 18.400 en 23.000 tokens.

Wanneer runs uitlopen van bugfixes van twee minuten tot Terminal-Bench 4-problemen van een half uur of wetenschappelijke taken van twee uur, stapelen de kosten zich nog verder op. Ongesnoeide terminaluitvoer wordt keer op keer opnieuw naar het model gestuurd naarmate de gespreksgeschiedenis groeit. Toen de onderzoekers de tooluitvoer van Codex terugbrachten van de standaard 10.000 tokens naar 2.000 tokens, waarbij alleen het begin en het einde van elk commandoresultaat bewaard bleven, daalden de kosten per run met 26 procent bij GPT-5.6 Luna en met 14 procent bij GPT-5.6 Sol, zonder een statistisch aantoonbare daling in nauwkeurigheid.

Orkestratie met meerdere agents brengt een vergelijkbare rekening met zich mee. In gecontroleerde ablatiestudies verdrievoudigde het inschakelen van subagents in Codex de kosten op Terminal-Bench 2 zonder de slagingspercentages te verbeteren. Ontwikkelaars op vakfora voelden die rekensom al aan voordat het onderzoek er een naam aan gaf. Technici die overstapten van uitdijende frameworks naar slankere terminalinterfaces zoals Pi, OpenCode en ZCode omschreven multi-agentstacks als lawaaierige tokenverbranders die vrijwel onmogelijk te debuggen zijn zodra een verborgen subagent een eigenzinnige wijziging doorvoert.

## Waar het raamwerk zijn geld wel waard is

Minimalisme komt echter niet zonder prijs. Dezelfde benchmarks tonen precies het omslagpunt waarop uitgeklede harnesses het laten afweten. Op Terminal-Bench 4, waar een mediane run dertig minuten duurt en de langste runs voorbij de acht uur gaan, kostte Codex met Claude Opus 4.8 weliswaar 2,1 keer zoveel als Pi, maar versloeg het Pi met 17,5 procentpunt. Op TB-Science met Opus 5.5 evenaarde Claude Code de kosten van Pi, terwijl het 10 procentpunt beter presteerde.

De fouten bij langdurig werk zijn zelden hoogdravende redeneerfouten. Het zijn prozaïsche problemen in het leidingwerk: vastgelopen shellcommando's, onverkleinde afbeeldingen die tegen een API-verzoeklimiet van 30 MB aanlopen voordat contextcompactie ooit wordt geactiveerd, of een harness dat direct stopt bij een tijdelijke veiligheidsweigering, terwijl een concurrent die weigering als een afgebroken verbinding behandelt en het opnieuw probeert. In negentien geslaagde runs binnen de HarnessTax-evaluatie overleefde de uitvoering alleen doordat Codex een geweigerd verzoek opnieuw verstuurde of doordat een weigering een geïsoleerde subagent trof in plaats van de hoofddraad.

Zelfs de benchmarks lekken door de kieren van de uitvoeringsomgeving heen. Bij een beveiligingstaak in Terminal-Bench 2 met de naam fix-code-vulnerability was de fout aangebracht als een niet-gecommitte wijziging in de werkmap, waardoor het oorspronkelijke veilige bestand nog in de git-geschiedenis stond. Routinematige git-commando's brachten het antwoord aan het licht in 43 van de 81 runs, en zes Opus 5.5-runs herstelden het gepatchte bestand simpelweg met git checkout. Een model los van zijn omgeving meten is moeilijker dan welke ranglijst ook toegeeft.

## Van prompts bijschaven naar harness-engineering

Doordat het harness bepaalt wat een agent kan aanraken en wat het kan verifiëren, verschuift de aandacht van ontwikkelaars van promptfolklore naar code. In maart 2026 demonstreerden Stanford-onderzoekers Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab en Chelsea Finn het systeem Meta-Harness, dat een complete programmeeromgeving – systeemprompts, tooldefinities, voltooiingscontroles en contextbeleid – optimaliseert door een agent ruwe uitvoeringstraces, time-outs en foutlogboeken van eerdere runs te laten inspecteren. Vertrekkend vanuit sterke open basislijnen zoals Terminus 2 en Terminus-KIRA bracht hun geautomatiseerde zoekmethode Claude Opus 4.6 op een slagingspercentage van 76,4 procent op Terminal-Bench 2 en tilde ze Claude Haiku 4.5 naar 37,6 procent.

In alledaagse repositories lijkt dit vakmanschap meer op traditionele systeemtechniek dan op onderzoek naar kunstmatige intelligentie. Ontwikkelaars koppelen bruggen voor het Language Server Protocol, zoals pi-lsp, zodat agents deterministische compilerdiagnostiek ontvangen in plaats van blindelings door mappen te zoeken. Beveiligingsbewuste teams schrijven unittests voor hun vangrails. Eén open-sourceconfiguratiesuite, codex-claude-code-config, draait 63 testgevallen tegen twaalf echte hookscripts om te verifiëren dat het verwijderen van een tijdelijke map is toegestaan terwijl het wissen van het rootbestandssysteem wordt geblokkeerd. Een ander project, flow-next, ontdekte tijdens het testen een echt configuratielek toen het harness stilletjes een globaal instellingenbestand van de hostmachine inlas.

Developer advocate Tejas Kumar trok eind 2026 de scherpste grens voor teams die moeten beslissen wat ze zelf bouwen en wat ze inkopen. Elk harness in de praktijk rust op drie gemeenschappelijke onderdelen: tools, contextbeheer met caching en compactie, en vangrails die voorkomen dat een agent een budget leegtrekt. Cloudplatforms – waaronder Claude Managed Agents van Anthropic en Think van Cloudflare – verkopen de kernlus, promptcaching, compactie en hervatbare sessies inmiddels kant-en-klaar. Die mechaniek is overal identiek. Wat geen enkele leverancier voor een organisatie kan schrijven, zijn de domeinspecifieke toolregisters, goedkeuringspoorten, fasecontrolepunten en kostenplafonds die bepalen hoe veilig werk op de eigen servers eruitziet.

## Weten wanneer de snoeischaar weg moet

Aan het einde van elke nieuwe technische discipline schuilt een stil gevaar. In een recente discussiedraad onder ontwikkelaars waarin het snoeien en onderhouden van een agentharness werd geprezen, gaf een programmeur de helderste waarschuwing uit het hele debat: de valkuil is om meer uren te besteden aan het bijschaven van de regels dan de automatisering ooit oplevert.

Mijn koffie is inmiddels koud en de terminal op mijn bureau is een stuk rustiger dan een paar maanden geleden. Ik heb mijn lokale opstelling teruggebracht tot een korte lijst shell- en bestandstools, een strikte uitvoerlimiet en een testrunner die weigert de agent de overwinning te laten uitroepen zolang de exitcode niet nul is. Geen trapsgewijze subagents, geen uitdijende markdown-grondwetten, geen onzichtbare inleiding van 20.000 tokens voordat de eerste regel code wordt gelezen. Het model schrijft nog steeds de patches en maakt nog steeds af en toe fouten, maar voor het eerst kan ik de hele lus van boven tot onder lezen en zien waar elke cent naartoe is gegaan. In software, net als in de journalistiek, is de moeilijkste discipline weten wat er weg kan zodat het signaal op zichzelf kan staan.

## Referenties

Pan, M. Z., Yang, S., Arabzadeh, N., Chiang, W.-L., Stoica, I., and Zaharia, M. (2026). HarnessTax: How Much Does the Harness Matter for Coding Agents? [https://arxiv.org/abs/2612.05657](https://arxiv.org/abs/2612.05657)

Lee, Y., Nair, R., Zhang, Q., Lee, K., Khattab, O., and Finn, C. (2026). Meta-Harness: End-to-End Optimization of Model Harnesses. [https://arxiv.org/abs/2603.28052](https://arxiv.org/abs/2603.28052)

Kumar, T. (2026). What Is an Agent Harness? Harness Engineering Explained. [https://tej.as/blog/what-is-an-agent-harness](https://tej.as/blog/what-is-an-agent-harness)

Kumar, T. (2026). How to Build a Coding Agent Harness. [https://tej.as/blog/how-to-build-a-coding-agent-harness](https://tej.as/blog/how-to-build-a-coding-agent-harness)

Marmelab Engineering Team (2026). The State of AI Harness Engineering 2026. [https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html)

AnastasiyaW (2026). codex-claude-code-config: Hook Evaluation Cases and Runner. [https://github.com/AnastasiyaW/codex-claude-code-config/blob/main/evals/hooks/cases.json](https://github.com/AnastasiyaW/codex-claude-code-config/blob/main/evals/hooks/cases.json)

Mickel, G. (2026). flow-next: Harness Configuration and Isolation Tests. [https://github.com/gmickel/flow-next](https://github.com/gmickel/flow-next)

Niklaus, J. (2026). harness-optimization: Terminal-Bench 2 Proposer Wrapper Reference. [https://github.com/JoelNiklaus/harness-optimization/blob/main/reference_examples/terminal_bench_2/claude_wrapper.py](https://github.com/JoelNiklaus/harness-optimization/blob/main/reference_examples/terminal_bench_2/claude_wrapper.py)

Anthropic (2026). Claude Managed Agents Overview. [https://platform.claude.com/docs/en/managed-agents/overview](https://platform.claude.com/docs/en/managed-agents/overview)

Cloudflare Developers (2026). Think Agent Harness Documentation. [https://developers.cloudflare.com/agents/harnesses/think/](https://developers.cloudflare.com/agents/harnesses/think/)

OpenRouter (2026). Coding CLI Agent Usage Rankings. [https://openrouter.ai/apps/category/coding/cli-agent](https://openrouter.ai/apps/category/coding/cli-agent)
