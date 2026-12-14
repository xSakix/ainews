+++
title = "AI Daily Digest for 14 December 2026"
description = "California will require employers to identify jobs lost to automation. GitHub corrected its Copilot usage counts, and DeepMind tested two ways to relieve power-grid overloads."
tags = ["business", "tools", "research", "agents"]
date = 2026-12-14T04:04:30+01:00
draft = false
+++

## Top stories

**California will require employers to identify jobs lost to automation.**

Starting on 1 January 2027, a covered employer that attributes a mass layoff, relocation or termination wholly or substantially to automation must identify it as technological displacement in its California WARN notice. According to employment law firm Littler, the notice must say how many jobs the technology displaced, where the people worked, what they did and what type of system took over.

The distinction matters for workers whose whole department closes but whose jobs disappear for different reasons. The law leaves employers to judge what counts as a substantial contribution. The state employment department will publish quarterly summaries. Those records will show what employers reported, with a level of detail that a press announcement rarely supplies.

Sources: https://apcp.assembly.ca.gov/media/1199, https://www.littler.com/news-analysis/asap/california-amends-its-warn-act-again

**GitHub corrected two counts that employers use to track Copilot adoption.**

A developer who used Copilot to review code could previously appear in the count of cloud-agent users, even without separately using the cloud agent. One review could also spawn several sessions behind the scenes, each recorded as a review. GitHub corrected both measures starting with reports for 10 December. A team can therefore show a drop in activity on that date while its developers continue working exactly as before.

Earlier days retain the old definitions. For 28 days, rolling totals can contain counts produced both ways. GitHub says token totals, requests, AI credits and billing are unaffected. Separately, it says eligible subscribers using GPT-6.3 Astra pay the provider’s list price under usage-based billing. The changelog gives no per-token price.

Sources: https://github.blog/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/, https://github.blog/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/

**DeepMind cut line overloads by 31% in a simulated electricity grid.**

A transmission operator can redistribute power without building a new line. One option is to change the setting of a phase-shifting transformer. Another is to open or close a switch. DeepMind built a separate model for each decision and paired its predictions with a solver that checks how electricity flows through the network.

In a simulation with over 1,000 substations and 29 adjustable transformers, CANOS-PST matched a conventional optimiser’s reduction in overloads and ran roughly 100 to 1,000 times faster. CANOS-Switch reduced overloads by 21%, compared with 10% for a fast approximation and about 20% for a slower solver. These are DeepMind’s measurements on synthetic networks. Neither result measures performance in a working control room.

Sources: https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/, https://arxiv.org/abs/2612.08029

**A developer built a playable 144 km² map of his Polish hometown.**

Bartosz Kotrys wanted to show visitors the centre of Kudowa-Zdrój. His daughters wanted to walk to their grandparents’ house. Over three weeks of spare time, he used a voice assistant on an old Echo Dot to direct a coding agent, which built and tested a browser game. The map now extends across the Czech border to an airfield.

Kotrys reports about 1,000 players in the first week. His usage export counted 7.54 billion tokens in 370 threads, including 7.41 billion cached input tokens. He paid just under $100 for his subscription and estimates that the work in the export would cost $2,791 at short-context API rates. Several usage-limit resets and a metering error affected the comparison.

Source: https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/

**Modal found that Rubin’s higher throughput buys a smaller gain per joule.**

Compared with Blackwell Ultra, Modal’s engineers put dense FP4 throughput at roughly 2.3 times as high and bandwidth from high-bandwidth memory to the processing units at 2.4 times as high. Power draw at the rated limit is also about 2.1 times as high. The authors estimate an improvement of about 10% in operations per joule.

Where a kernel reads its data matters. Modal measured 8.6 TB/s for local reads against 3.6 TB/s when the data crossed to the other die. In one verification step, changing the placement reduced execution time by 4–5% and energy use by 2–4%. Modal sells inference services and tested its own workloads. Its largest gains were specific to particular kernels and batch sizes.

Source: https://modal.com/blog/reprogramming-rubin

## Releases

**GitHub added decision models to the Copilot CLI and SDK.**

One call can ask up to 32 multiple-choice or scoring questions about shared material and return a probability for each answer. The preview is available programmatically on all plans. GitHub gives no benchmark, price or model size.

Source: https://github.blog/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/

**Claude Code 2.1.346 changes what automation sees when a prompt fails to build.**

Text and JSON runs now exit with status 1 on that failure. The release also protects the installed program from writes inside its sandbox and fixes premature termination of commands with timeouts over ten minutes.

Source: https://github.com/anthropics/claude-code/releases

**Nvidia posted EgoHand-v2-EA weights under an evaluation licence.**

The listing identifies a fine-tune of Cosmos3-Nano uploaded on 11 December. Its public metadata gives no task description, size or benchmark.

Source: https://huggingface.co/nvidia/EgoHand-v2-EA

## Research

**An article as short as “an” can carry a model’s apparent plan.**

In occupation-completion tests on Qwen3, replaying the intervening article reproduced 82–94% of the measured change in the likelihood of the noun’s first token. Interventions also found an internal effect when the article was fixed. The result concerns this specific language task.

Source: https://arxiv.org/abs/2612.17960

**Extra loops helped models retrieve facts but rarely helped them connect two unseen facts.**

On 52,827 factual queries, the tested looped models struggled when the two facts never appeared together. A companion preprint kept pending operations readable during training and achieved 99.92% accuracy at 2,048 hops after training on at most two. That result came from synthetic tasks with controlled rules.

Sources: https://arxiv.org/abs/2612.17704, https://arxiv.org/abs/2612.15632

**Vision models matched human sensitivity to some flat colours and fell behind on 3D objects.**

Researchers used the same odd-one-out test and thresholds for people and 22 model configurations. Larger models generally needed smaller colour differences. None matched overall human sensitivity on rendered objects, and the task cannot identify the internal mechanism.

Source: https://arxiv.org/abs/2612.18387

**A small change in wording undid training on what a speaker could know.**

Across four open models, mean selectivity fell below 30% when the description introduced a second set of objects. Training with paired examples produced 100% selectivity in one 4B setting when the pair was visible, versus 30% on average with a 25-point spread when items appeared alone. The tests covered one linguistic phenomenon.

Source: https://arxiv.org/abs/2612.14399

**A small model learned from failed attempts even without a graded reward.**

On hard mathematics problems, researchers report that Qwen3-4B solved more tasks within 4,096 attempts and reached a first solution sooner than the frozen model on tasks both could solve. The abstract gives no percentage gain or comparison with stronger training methods.

Source: https://arxiv.org/abs/2612.15433

**Quantised releases can differ from the original in tests of forgotten material.**

In a preprint on small models and the TOFU benchmark, some compressed versions recovered 18–46% of the earlier drop in answer likelihood, compared with 0.4% under ordinary quantisation. Only one of three methods restored a clear preference for correct answers. Checking the packaged model requires access to the full-precision release.

Source: https://arxiv.org/abs/2612.13071

**A probe predicted crashes in optimisation code before execution.**

The authors report an AUROC of 0.85 and transfer to an unseen problem. The test involved generated optimisation heuristics. Source: https://arxiv.org/abs/2612.16837

**Researchers taught models to revise only the reasoning that a new instruction invalidated.**

On out-of-domain datasets, the authors report gains of 4.1 to 8.6 percentage points over the untrained model. The evaluation used a synthetic data pipeline. Source: https://arxiv.org/abs/2612.17973

**An optimiser used its stored gradient statistics to reduce forgetting.**

The authors report improvements on several architectures, including pretrained GPT-2, without replaying older examples. Storing the history costs memory and the abstract gives no effect size. Source: https://arxiv.org/abs/2612.16785

**Researchers changed the frequency of phrases such as “day to day” during pretraining.**

Both the variety of examples and their frequency distribution affected generalisation. The study covers a single English construction. Source: https://arxiv.org/abs/2612.17869

**An EEG test compared 15 pretrained encoders with randomly initialised twins.**

The authors report a correlation of 0.95 across separate patient groups. Six of eight preregistered predictions held after correction for multiple comparisons. The index was tested on EEG models. Source: https://arxiv.org/abs/2612.16910

## Economy and work

**A wage model explains why pay alone cannot show whether workers underestimate AI.**

Joshua Gans and his co-author model workers choosing occupations with different exposure to automation. If people disagree about the risk, the most optimistic can select the most exposed jobs. The NBER working paper offers a theoretical explanation and no new wage data or estimate of the effect’s size.

Source: https://www.nber.org/papers/w36094

**A German mobile operator says 25 people built its service with hundreds of agents.**

Simsalasim founder Lars Hinrichs told Handelsblatt that his team built billing and customer-service software for a planned €10 monthly unlimited-data plan. Building those systems also leaves maintenance and liability with the operator. The service had yet to launch, and the founder supplied no uptime, cost or defect measurements.

Source: https://www.handelsblatt.com/technik/it-internet/simsalasim-xing-gruender-baut-mobilfunkanbieter-mit-ki-agenten/100273730.html

**Chinese robotics firms are paying performers to repeat dances for training data.**

The South China Morning Post describes performers repeating sequences seven, eight or sometimes dozens of times in front of sensors. Its report contrasts polished ballet movements with difficulty handling cups or laundry. The accessible account gives no pay figures or success rates.

Source: https://www.scmp.com/tech/tech-trends/article/3377814/how-chinese-firms-breathed-life-dancing-robots-will-they-ever-outperform-humans

## Prompting techniques

**A coding plugin helped the weakest model and cost the strongest more per issue.**

Ajay Chavda cites Randal Olson’s test on 42 issues. With the plugin, the strongest model’s solve rate fell from 65.5% to 54.8% as its median cost rose from $0.75 to $2.19. The weakest model improved from 27.4% to 34.5%. Chavda separately reports that checks outside the model blocked 3,787 tool calls in his own system. He has yet to test his own instructions on Olson’s benchmark.

Sources: https://ajaychavda.com/blog/turn-off-superpowers-frontier-models, https://news.ycombinator.com/item?id=50872677

**Mopan turns a pixel-art brief into checks that an assistant can apply to screenshots.**

The team specifies a single canvas, whole-number scaling and a palette of 32 to 48 colours. Its proposed walk cycle uses six to eight frames. The guide promotes its own tool and supplies no measured improvement.

Source: https://mopan.ai/blog/how-to-make-real-pixel-art-games-with-ai

## What people are building

**Carillon split a 35B model across 16 rented CPU machines.**

Luca Persichini reports 55–80 tokens per second for one user and 18.2 each for eight users on an emulated gigabit link. A single 64-core machine was faster in the single-user comparison. The prototype ran on Linux and has yet to run on physical office PCs.

Source: https://github.com/lucapersichini/carillon

**Fork heads answered five questions after reading the context once.**

On 150 SQuAD questions a modified Qwen3 0.6B reached 56.0% exact match in 1.99 seconds, against 56.7% in 10.27 seconds for separate calls. The authors’ accuracy intervals span roughly eight points either way. They tested independent short answers on one laptop.

Source: https://rev0.codes/research/subagents-are-inefficient

**A Vulkan optimisation worked on one Radeon and failed to speed up another.**

The vk-evolve maintainer reports 18–19% faster attention at an 8,192-token prompt on an RX 6800 XT. Independent RX 9070 tests found no repeatable end-to-end gain from five patches that passed correctness checks. RDNA 3 remains untested.

Source: https://accursedgalaxy.github.io/vk-evolve/

**OXIL accelerated long prompts on one Apple M1 Max.**

The author reports 717 tokens per second for a cold 16K-token prompt, against 376 for oMLX. Sustained decoding slowed as the machine warmed. The first release supports only the Qwen4-35B-A3B architecture in MLX format.

Source: https://github.com/zach0028/oxil

**KennelBench follows a coding agent through 18 revisions of a dog-daycare API.**

Hidden tests include recovery after a forced stop and a load of 50 requests per second. The project lists 29 completed runs. Three runs per language leave considerable uncertainty, and costs quoted for untested combinations are estimates.

Source: https://www.kennelbench.pet/

**A 26-year-old GeForce 2 MX ran a small language model.**

Mike Ayles reports 8.4–8.6 tokens per second for his 27.8-million-parameter model and 27 correct answers on 30 fixed questions. The demonstration needs additional hardware, and the public rig is available only when powered on.

Source: https://www.mikeayles.com/geforce2llm/

**Pirate Face distributes model files through BitTorrent.**

The project says its client checks files against Hugging Face hashes and can locate shared copies after a listing disappears. Continued availability depends on seeders. Source: https://github.com/pirateface/pirateface_cli

**Turbo.cpp loads a 3B quantised model in 140 milliseconds in its developer’s test.**

The early x86-64 engine matched greedy output for about the first 20 tokens. Its README provides no generation-speed comparison with llama.cpp. Source: https://github.com/rithvik-708/turbo.cpp

## Worth reading

**Eugene Yan shows how the same evaluation can yield different scores.**

Across 23 runs of one LiveMCPBench setup, results ranged from 57.9% to 76.8%. Yan, who works at Anthropic, draws on other teams’ measurements to argue for auditing graders and tracking human review and rework.

Source: https://eugeneyan.com/speaking/neurips-2026

**Joan Cabezas models what another jump in AI revenue would require.**

His scenarios put December 2027 annualised revenue near $500 billion without another surge and $1 trillion with a stronger one. The latter requires roughly 5.7 times as much compute or more revenue per unit. The speculative fit rests on two observed surges, both driven by one lab, and partly estimated revenue.

Source: https://epochai.substack.com/p/what-happens-if-ai-revenue-growth

**Simon Willison assembled a 30-second video with Astra and six generated images.**

Code produced sound and animation without a video model. In a separate Blender trial, a parrot’s face slipped out of sync with its body. The experiments reflect one person’s $200 subscription and give no controlled comparison.

Source: https://simonwillison.net/2026/Dec/13/astra-is-a-beast/

**Apify says it paid tool developers more than $2 million in October.**

On Latent Space, CEO Jan Curn put the payout at about four times the previous year’s level. It is an unaudited figure from the marketplace operator.

Source: https://latent.space/p/apify/

**Shot-scraper can now record a browser session from a list of actions.**

Simon Willison’s command accepts YAML that an agent can write. The release gives no measurement of how much time a recording saves a reviewer. Source: https://simonwillison.net/2026/Dec/13/shot-scraper-video/

## Hacker News

**A debate about AI text volume turns on which words get counted.**

SID Research estimates that by December models will have generated about 1.7 times the stock of all human digital text. The estimate extrapolates from 2024 and counts generated output even if nobody reads or saves it. Readers on Hacker News questioned whether those stocks are comparable. Sources: https://news.ycombinator.com/item?id=50879862, https://www.sid.ai/research/llm-output-vs-human-text

**Armin Ronacher asks who will read languages that agents design for one another.**

He argues that Rust gives an agent useful feedback before execution while its compile times and disk use burden concurrent work. The piece is an engineering argument. Its account of another company’s migration is secondhand. Sources: https://news.ycombinator.com/item?id=50878383, https://lucumr.pocoo.org/2026/12/13/a-language-for-nobody/

**An open-weight music model prompted requests for tools musicians can direct.**

In the Hacker News discussion of Ace Music V1 Flash, some participants preferred audio-to-MIDI conversion and controllable instruments to whole-song generation. The discussion gives no comparative measurements. Sources: https://news.ycombinator.com/item?id=50874344, https://github.com/ACE-Music/ACE-Music-V1-Flash

**Grafana’s observability models drew questions about what incident investigators can see.**

One reader questioned the models’ standing on Grafana’s own leaderboard. Another pointed to the code and ticket history needed to investigate incidents. These are commenters’ objections to the vendor’s release. Sources: https://news.ycombinator.com/item?id=50843120, https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/

## YouTube

**Baseten shows how to keep a coding client and change the inference provider.**

On AI Engineer, Francisco Javier Arceo traces a request through a client and a vLLM server that handles tools and conversation state. The talk includes a Codex demonstration. Source: https://www.youtube.com/watch?v=8qaJcrhTraA

**Ivan Leo describes moving repeated context-setting into reusable tools.**

In his AI Engineer talk, the Google DeepMind engineer shows his workflow in Antigravity and reserves goal-setting and verification for people. Source: https://www.youtube.com/watch?v=GURwzKssTnk

**Databricks engineers demonstrate a code review that can lead to a tested repair.**

On AI Engineer, Elise Gonzales and Bradford Chang show Omnigent with GitHub Actions, configurable review policies and human approval. Source: https://www.youtube.com/watch?v=TqWEJhxcWzk

**Microsoft AI’s chief calls for US legislation next year.**

On Bloomberg Tech, Mustafa Suleyman expresses concern about deception and describes a strategy of cheaper specialised models. These are the views and plans of a participant in the market. Source: https://www.youtube.com/watch?v=JQBUv2zvEIU

**Bloomberg reports that Goldman Sachs is considering a cut in junior hiring.**

The Bloomberg Tech segment puts the contemplated reduction at at least 10% and gives no baseline headcount. Goldman has not announced that policy. Source: https://www.youtube.com/watch?v=rPQfWxO8dNY

**Bloomberg reports a 22% annual rise in San Francisco’s median rent.**

Sarah Holder attributes part of the increase to AI wealth on Bloomberg This Weekend. The segment offers a reporter’s interpretation of the cause. Source: https://www.youtube.com/watch?v=jbcH7crKutI

**The Cognitive Revolution examines agents operating with real capital.**

The episode discusses an Andon Labs experiment in which autonomous models failed to earn a profit. A broader prediction about AI capturing economic value belongs to the analysts whose argument the hosts discuss. Source: https://www.youtube.com/watch?v=11fgc9bbytM

**Yanis Varoufakis argues for changing ownership rights over machines and data.**

His Institute of Art and Ideas talk presents a political argument about recommendation algorithms and advertising. Source: https://www.youtube.com/watch?v=tjHAQEyXVF4

**Aktuality.sk asks which business decisions Slovak managers should delegate.**

The Slovak-language Živé segment distinguishes processing an invoice from advising management. Its description provides no adoption figures. Source: https://www.youtube.com/watch?v=ViFwfEhuyJw

**Jack Clark presents the talk Anthropic gives new employees.**

The company’s Inside Anthropic episode offers a co-founder’s account of the organisation. The public description supplies little detail about the talk. Source: https://www.youtube.com/watch?v=RgXOg5SzkWM

## In brief

**AIR Research Lab reports that a campaign reached more than 400 repositories.**

The security vendor counted about 50 affected accounts by 10 December and says the public search record is incomplete. It could not establish what information reached the operator. The findings concern that point in time. Source: https://www.air.security/blog-posts/ai-hulud
