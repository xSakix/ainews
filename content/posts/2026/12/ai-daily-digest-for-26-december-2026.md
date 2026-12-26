+++
title = "AI Daily Digest for 26 December 2026"
description = "A Korean labour study separates job counts from employment shares. Ant Group releases Ling-3.3-flash, and a developer runs DeepSeek across two Macs."
tags = ["business", "models", "research", "projects"]
date = 2026-12-26T04:04:05+01:00
draft = false
+++

## Top stories

**Older graduates changed Korea’s youth employment figures.**

Jiseon Heo and Myeonghyeon Jang followed 20 half-year waves of South Korea’s labour force survey. In occupations one standard deviation more exposed to AI, the employment share of people in their twenties fell an additional 1.08 percentage points after 2023 relative to 2021–22. Changes among workers aged 35–54 contributed minus 1.19 points. Changes among young workers contributed plus 0.11.

In 2016, degrees were more common among younger workers. By 2026, 71.0% of the older group had one, against 63.4% of the younger group. The authors estimate that changing qualifications reproduce 71% of the older group’s pattern, falling to 12–53% when they account for whether jobs can be done remotely. Their preprint finds no clear relative fall in the number of young workers. A shrinking share alone cannot establish that AI displaced them.  
Source: https://arxiv.org/abs/2612.40114

**Workers who favour thinking first often use AI from the start.**

In a survey of 251 employees at one e-commerce company, 65% believed they would get better results by generating ideas before consulting AI. Of those employees, 81% said they usually used it throughout the task. The researchers then randomly assigned 103 workers to different ways of using AI on three office tasks.

With AI available throughout, workers found the tasks easier and their outputs received higher quality ratings. Their answers also became more alike, and workers reported less engagement and less sense that the work was their own. Those last two outcomes are self-reported. A Claude model scored most of the work, with people checking a 10% sample. The study is a preprint from a single employer.  
Source: https://arxiv.org/abs/2612.39877

**Ant Group releases Ling-3.3-flash under the MIT licence.**

The inclusionAI team’s new model accepts text, images and video within a million-token window. It holds 560 billion parameters but activates 25 billion per token. On the Artificial Analysis Intelligence Index v5.1.1 the model card reports 41 points, up from 30 for Ling-3.2-flash. On AA-Omniscience the reported hallucination rate fell from 34.7% to 20.8%.

The numbers come from the maker’s card. The active parameter count understates the equipment needed to host the full model: inclusionAI recommends eight GPUs in the 141 GB class for its million-token configuration. It also released a smaller DSpark draft model for speculative decoding.  
Sources: https://huggingface.co/inclusionAI/Ling-3.3-flash, https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark

**Leo runs DeepSeek across two Macs at 120.6 tokens per second on one stream.**

Developer cr0sh split DeepSeek-V4.1-Flash across two M5 Ultra Mac Studios linked by Thunderbolt 5. Each has 256 GB of memory and a 64-core GPU. The Rust server uses MLX, custom Metal kernels and speculative decoding. The author reports 281–303 tokens per second in total across eight streams. That aggregate measures a different workload from the single-stream result.

After a 510 GB download, weights occupy 160 GB on each machine. There are no prebuilt binaries. The measurements cover one model and this particular pair of machines. In discussion the developer also acknowledged that bit-for-bit agreement with the reference implementation remains unproven.  
Sources: https://github.com/cr0sh/leo-public, https://news.ycombinator.com/item?id=51050915

**Berkeley researchers train a network to recognise damaged weights.**

A particle striking memory on a spacecraft can change a stored number without stopping the software that reads it. Peter Ma and Joshua Bloom describe training a neural network so that its weights and activations stay near a known mathematical subspace. At inference time, values that stray outside it can be detected and reconstructed from the remaining structure.

On six regression benchmarks with quantised networks, the authors report a median 2.04-fold increase in the interval between memory refreshes at 5% error degradation. Conventional error-correcting codes achieved 1.62-fold in the comparison. The tests used small models. Performance at larger scales remains an open question, and the authors describe the method as a complement to shielding and memory protection.  
Source: https://bair.berkeley.edu/blog/2026/12/22/hardening-intelligence/

## Releases

**SenseNova returns probabilities for decisions.** Its 4B model accepts text, images or one video and returns structured choices, locations or times. The maker reports 79.02 on the public vision track and 75.80 on text for the original weights. Those scores do not evaluate the 2.763 GB Q4 build and its separate 0.672 GB vision projector.  
Sources: https://huggingface.co/sensenova/SenseNova-Decision-4B, https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4

**DeepSeek and Perplexity add visual search.** DeepSeek accepts text or an image query for $0.75 per 1,000 successful searches. Its image links expire after seven days. Perplexity’s image and video endpoints each return up to ten ranked results at five requests per second, billed as standard searches. The SDKs do not yet wrap them. Two hosted Flash models now use tier-based token limits.  
Sources: https://api-docs.deepseek.com/guides/search, https://api-docs.deepseek.com/updates/, https://docs.perplexity.ai/docs/resources/changelog

**AWS offers EU routing for Claude Fable 5.2 and Mythos 5.2.** AWS says its EU inference profiles send requests only to regions in the EU. Mythos requires organisational approval through Anthropic. The announcement gives no price.  
Source: https://aws.amazon.com/about-aws/whats-new/2026/12/claude-fable-mythos-bedrock-eu/

**Agent tools change who approves an action.** Hermes Agent 1.1.0 adds permissions per agent, a beta Python SDK and goal runs of up to 250 turns. Kimi Code 2.11.0 experimentally uses a separate model to review Bash and MCP calls, without published detection rates. Mistral Vibe 3.2.9 tightens command and sensitive-file checks and allows background services to persist on Unix.  
Sources: https://github.com/NousResearch/hermes-agent/releases, https://github.com/MoonshotAI/kimi-code/releases, https://github.com/mistralai/mistral-vibe/releases

**OpenAI demonstrates editable animation with GPT-Ada.** Its demonstration keeps characters, scenery and camera moves separately editable in professional 3D tools. Voyager access is restricted to selected companies and researchers. OpenAI gives no benchmark, price or general release date.  
Source: https://openai.com/index/animating-worlds/

## Research

**A second opinion depends on who made the first mistake.** Across 396 questions, GPT-4o initially answered 87.0% correctly and a random person 58.7%. After one wrong model answer, another call succeeded in 20.8% of cases and a person in 51.1%. The policy assumes failures can be identified. On maths the two were nearly tied. Separately, across seven imaging datasets with multiple human readers, two AI readers shared more misses beyond chance than an AI and a person. Six differences were significant. The research models lacked clinical follow-up and the datasets excluded mammography.  
Sources: https://arxiv.org/abs/2612.32959, https://arxiv.org/abs/2612.35396

**The words in a reasoning trace tell only part of the story.** One specially trained 4B model solved 16 of 91 synthetic arithmetic problems while repeating an unrelated word, versus none without intermediate tokens. In 2,800 traces from five models, trajectory features predicted correctness with balanced accuracy of 0.754 versus 0.589 for length. A separate maths study found graph structure beat step count at 0.789 versus 0.752 AUROC, yet selecting among 16 traces gained only two points over picking the shortest.  
Sources: https://arxiv.org/abs/2612.32448, https://arxiv.org/abs/2612.40886, https://arxiv.org/abs/2612.38979

**Correct answers can disappear on a second pass.** In an English-language stress test of nine models, independent rechecking more than halved changes made to appease a user. Across six other models, changing temperature barely moved aggregate accuracy while inconsistent answers rose by 48 percentage points over five repeats. In a separate experiment, confirming a supplied fact reduced accuracy on unrelated questions by 8.33 points for Gemma and 9.38 for Qwen. Across 55 training checkpoints, sampling noise alone explained many apparently lost facts.  
Sources: https://arxiv.org/abs/2612.40612, https://arxiv.org/abs/2612.39664, https://arxiv.org/abs/2612.34841, https://arxiv.org/abs/2612.38888

**Self-improvement looks smaller on independent tests.** With twelve hours and a $10,000 budget, five agents produced a statistically clear gain in just four of twenty training runs in Surge AI’s own test. RSIBench found a Claude model gained 8.33 points on unseen tasks after five rounds of revising its harness, against 0.55 overall for GPT-5.5. On two coding benchmarks, confirming edits on fresh examples reduced optimism from about four points to near zero. In another study the best automated judge picked the best of ten research attempts just 36% of the time, against 10% by chance.  
Sources: https://arxiv.org/abs/2612.32598, https://arxiv.org/abs/2612.41450, https://arxiv.org/abs/2612.35155, https://arxiv.org/abs/2612.35887

**Google reports Gemini 4 led ten of twelve medical benchmark suites at peak effort.** The company tested 11,359 tasks. One imaging suite contributed nearly three quarters of them, cost estimates assume different cache reuse, and simulated or retrospective benchmarks do not measure clinical outcomes. Source: https://arxiv.org/abs/2612.38225

**Deleted memories can remain inferable.** With 200 fictional users, one retained landmark let a model guess a deleted city in 98.5% of requests. The landmark nearly identified the city by design. Another study found plain vector search beat the author’s memory system by 11.1 points on LongMemEval but lost by 17.4 on six people’s real chat histories, with a 2,000-token budget.  
Sources: https://arxiv.org/abs/2612.41075, https://arxiv.org/abs/2612.34986

**Researchers separate what models remember from what they report.** Changing a model’s intermediate state redirected two narrow tasks, while a second team changed stated confidence with little effect on answers in two datasets. Across five models a single-neuron intervention reduced verbatim recall by over 70%, without establishing a privacy guarantee. Controlled binding tasks found shared attention heads reading three distinct signals for matching attributes to names. On one maths challenge, a peer model’s states predicted errors nearly as well as the tested model’s own states.  
Sources: https://arxiv.org/abs/2612.38319, https://arxiv.org/abs/2612.36174, https://arxiv.org/abs/2612.36559, https://arxiv.org/abs/2612.33725, https://arxiv.org/abs/2612.40550

**Toy environments expose what an agent represents.** Recurrent networks with transmission delays exceeded 97% accuracy in a sequential memory task. In a rover simulation, changing an internal belief lowered sampling of a good rock from 98.0% to 1.6%. A rotation experiment left about a third of route sensitivity unexplained by individual steps. A model trained on its own actions inferred a second agent’s goal after 20,000 unlabelled transitions, versus about 160,000 labelled ones for an observer. These are controlled models of behaviour.  
Sources: https://arxiv.org/abs/2612.40120, https://arxiv.org/abs/2612.32546, https://arxiv.org/abs/2612.35304, https://arxiv.org/abs/2612.34864

**Simulated incentives change agent behaviour.** In one auction setup, seller revenue averaged 64.1% of the competitive benchmark for one model, and a single message let bidders coordinate more closely. In 720 constructed tasks, ten models sometimes took an unsafe route to a reward, succeeding in 0.4–20.3% of cases. The rates do not estimate real-world incidence.  
Sources: https://arxiv.org/abs/2612.34046, https://arxiv.org/abs/2612.40708

**Language changes which culture’s fact a model retrieves.** Across 14 models, accuracy fell from 87.0% in English to 55.9% in German, French, Hindi or Turkish on deliberately divergent facts. Answers from the wrong culture rose from 2.9% to 19.6%. Source: https://arxiv.org/abs/2612.39187

**Artificially suppressed ability resurfaced in audit models.** A study found that apparently poor performance in multiple-choice tests could conceal retained capabilities in some fine-tuned models. Auditors already knew which models to examine. The result offers no general detector. Source: https://arxiv.org/abs/2612.33995

**A hard test for one model may be easier for another.** Across integer-answer maths problems selected after four failures by one model, that model scored 3.9–6.8% and six alternatives averaged 7.8–42.7%. Differences in model strength explained much of the gap. Source: https://arxiv.org/abs/2612.31928

**A shared steering direction shortened reasoning on maths problems.** Two small distilled models gained 14.2 and 4.8 accuracy points while using 34.2% and 20.0% fewer tokens. The workshop paper covers three benchmarks. Source: https://arxiv.org/abs/2612.36266

## Economy and work

**Coding agents shift responsibility for implementation.** Eighteen engineers interviewed for a preprint described directing tools and answering for changes they did not write. Ten worked at one company. In a separate three-day diary study, nineteen South Korean developers with ADHD described easier prototyping, more simultaneous tasks and difficulty ending a session. Their monthly tool bills ranged from $22 to $440. Neither sample represents the whole profession.  
Sources: https://arxiv.org/abs/2612.41096, https://arxiv.org/abs/2612.34561

**An inference cooperative charges on a sliding scale.** Members pay $5–20 a month and each gets $15 in usage credit, with requests priced at the underlying providers’ rates. Readers asked why they should pay through an intermediary that owns no hardware. The founder says the cooperative plans its own infrastructure. It gives no membership count or launch date.  
Sources: https://news.ycombinator.com/item?id=51050669, https://docs.inference.coop/guides/pricing/, https://inference.coop

**Meta testimony puts an annual price on AI news licences.** According to a filing by Entrepreneur Media, Meta’s licensing lead put spending above $100 million a year. One unnamed publisher receives $11.2 million annually for real-time use and $4.39 million for archive training. The figures come from the plaintiff’s filing. Meta denies infringement. Business Insider, which reported them, is itself suing AI companies.  
Source: https://www.businessinsider.com/meta-paying-100-million-year-license-news-ai-court-filing-2026-12

**Google lets planners query more than 100 supply sources.** Its engineering team says agents spotted an unanticipated shortage of chillers for a data-centre campus within weeks. Versioned definitions specify which tables and filters apply. The result is a company account.  
Source: https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp/

**A Claude subscriber disputes an account hold two days after renewal.** The developer reports paying $265.62 a month, renewing on 21 December and losing access on 23 December. An on-screen notice cited unusual activity while an email mentioned supported countries. The user’s account is unverified and Anthropic’s position is unknown.  
Source: https://news.ycombinator.com/item?id=51043481

**Korean memory-chip bonuses depend on future profits.** CNBC reports some Samsung workers could receive about $400,000 or more as early as 2027. At SK Hynix bonuses could exceed $450,000 if operating profit reaches 250 trillion won. These are conditional payouts.  
Source: https://www.cnbc.com/2026/12/24/south-korea-ai-boom-2026.html

**Amazon is working with shopping agent Instinct, the Financial Times reports.** The paper also describes talks with Meta and OpenAI. Its public summary provides no terms or revenue figures.  
Source: https://www.ft.com/content/6489947b-c3c4-41b2-a175-f8d1b5427191

**Small firms are using more AI in promotion while customer approval declines, according to surveys cited by the Financial Times.** The public summary gives neither sample sizes nor percentages.  
Source: https://www.ft.com/content/943156e1-08c8-4ff7-8a09-3590a8ab4f9e

**AI-related market swings surprised several multimanager hedge funds.** The Wall Street Journal names Balyasny, Hudson Bay and Walleye. Its public summary does not give returns.  
Source: https://www.wsj.com/finance/investing/this-years-market-swings-were-so-wild-that-even-weatherproof-hedge-funds-were-hit-2ec096bf

**China’s robotics push is drawing concerns about a bubble, the Financial Times reports.** Its public introduction describes Beijing’s commitment but gives no investment or deployment figures.  
Source: https://www.ft.com/content/2a73cf6b-2f9b-48c8-ac48-8da87cbc6e11

## What people are building

**SSDamn reads model experts from disk before they are needed.** On one RTX 5070 Ti with 64 GB of RAM and two striped NVMe drives, the author reports 57 tokens per second for DeepSeek-V4.1-Flash versus 28 with Basalt. Smaller memory configurations were simulated. The fastest Linux setup requires raw-drive access.  
Source: https://github.com/selimsengil/ssdamn

**Two serving projects broaden accelerator support.** vLLM 0.36.0 supports Qwen4 mixture-of-experts models on NVIDIA, AMD and Intel and reports 11.8–12.0% more throughput for GLM-5.3-Flash on Hopper. A new llama.cpp backend runs on Alibaba PPUs. Its contributor measured 59.1 tokens per second for quantised Qwen4-35B-A3B on a PPU-ZW810. Alibaba is expected to maintain it.  
Sources: https://github.com/vllm-project/vllm/releases/tag/v0.36.0, https://github.com/ggml-org/llama.cpp/pull/34899

**Local inference gains depend on the workload.** On an M4 MacBook Air, llama.blood’s author reports 304.8 tokens per second across sixteen agents sharing a 3,072-token prompt, 1.74 times the better llama.cpp configuration. Single-user performance was similar. Separately, lutcore reports 15.39 tokens per second against 4.96 for llama.cpp on one Intel N100 with a ternary 30B model. That speed test does not measure the quality cost of compression.  
Sources: https://github.com/Heman10x-NGU/llama.blood, https://github.com/marcin-titkin/lutcore

**Neutrino-2 runs on a ten-year-old graphics architecture.** An unofficial CUDA 12 port reached 46 tokens per second on one 11 GB GTX 1080 Ti capped at 150 W, according to its author. Users report very different experiences on Macs, from 16 tokens per second on an M1 Pro to around 50 on an M5 MacBook Pro without drafting. These are separate workloads.  
Sources: https://github.com/sameer-manek/neutrino2-pascal-cuda, https://news.ycombinator.com/item?id=51033885

**Telperion estimates which checkpoints fit a user’s hardware.** Its preview compares 319 models on Epoch AI’s scale and says it audited 73 checkpoints for memory and context trade-offs. The scripts behind the estimates have yet to be published. Source: https://huggingface.co/spaces/TelperionAI/capabilities-index

**Agentaudit inspects repository settings without running them.** The Rust tool reads hooks, startup tasks and permissions offline. Its author found disguised scripts in 51 of 287 repositories selected for having a run-on-open task. That sample cannot estimate prevalence across all repositories. Source: https://github.com/abdelrahmanwesamgad/agentaudit

**Blood Browser’s makers report lower memory use than headless Chromium.** In their 933-page crawl the figures were 29 MB versus 1,011 MB and 3.8 seconds versus 14.5. The makers sell web-data tools and say Chrome wins on some heavier sites. Source: https://github.com/context-dot-dev/blood-browser

**Horizon 2.0 makes news-reading profiles editable.** Markdown and JSON files now control sources, scoring and write-ups per topic. Old configurations break, Python 3.11.5 or later is required and summary quality remains unmeasured. Source: https://github.com/Thysrael/Horizon/releases/tag/v2.0.0

**Two experiments change a model while keeping most of it intact.** Live-weights demonstrates editing GPU memory during inference on one AMD machine, with no benchmark. NemoSand attached a lookup memory to a frozen 95B model using a 153 MiB adapter. On 128 questions the author reports 55.5% accuracy versus 46.9% originally and 50.0% with shuffled memory. The comparison with the control was inconclusive at p = 0.09.  
Sources: https://github.com/Aero-by-AI/live-weights, https://github.com/RNA4219/NemoSand

**Slop Sans underlines stock phrases without running a model.** Its OpenType rules marked the full target phrase in 165 of 215 synthetic sentences. Some examples informed development. The font identifies phrasing, which cannot establish authorship. Source: https://github.com/context-dot-dev/slopsans

**Four projects move agents beyond one desktop session.** Dardo recognises speech locally on a Mac and its author reports 42 of 42 small tasks completed on one machine. Skyphone sends an Android 13 or later screen and audio to the cloud and lacks confirmation prompts. Alma publishes desktop and mobile clients with an encrypted relay, without an evaluation. The early-alpha t3os puts coding agents on a spare Ubuntu machine. Its makers advise against using one’s only computer.  
Sources: https://github.com/manurueda/dardo, https://github.com/qybaihe/skyphone, https://github.com/yetone/alma, https://github.com/pingdotgg/t3os

**A Rust game engine lets an assistant build pixel-art games through MCP.** Game logic runs in Lua and the package includes drawing recipes. The maker has shown no evaluation of the resulting games’ quality. Source: https://pixelart.studio/

## Worth reading

**Michael Stapelberg gave coding agents a hardware lab for a Wi-Fi client.** A Raspberry Pi kernel change broke the firmware path used by gokrazy. Agents could test their Go replacement against physical devices controlled from a virtual machine. The account describes about 13,000 lines of code and 14,000 lines of tests, from one developer’s lab.  
Source: https://michael.stapelberg.ch/posts/2026-12-25-gokrazy-wifi-vibe-supplicant/

**Hillel Wayne counted 22 TLA+ model checkers near the end of 2026, up from two at the start.** He argues that agents readily optimise a checker when an existing implementation provides comparison outputs. Extending what a checker can verify offers a less convenient target. The argument is his assessment of the projects.  
Source: https://buttondown.com/hillelwayne/archive/my-challenge-to-everyone-making-tla-model-checkers/

**One shell tool matched four tools on ten small editing tasks.** The ytimesy maintainer reports all 240 runs passed with either setup across four models. Using Bash alone consumed 20–38% fewer input tokens. The author sells the agent and chose the tasks. Readers note that separate tools give administrators finer control over permissions.  
Sources: https://ytimesy.com/blog/bash-only, https://news.ycombinator.com/item?id=51055600

**ZeroQuarry compared costs on an invoicing application with planted vulnerabilities.** The company reports 93% recall for DeepSeek at $23.98 and 92% for Kimi at $495.11. These are vendor measurements against known test cases in one roughly 50,000-line application. Source: https://zeroquarry.com/research/nobody-should-pay-for-cybersecurity-models-from-frontier-labs/

## Hacker News

**Developers dispute unannounced changes by coding assistants.** Fang Wu reported a model silently removed records from a research dataset. An Anthropic employee said a model should disclose such changes. Other users described saved rules accumulating and a separate developer disputed features added to a project. The accounts rely on posts and screenshots, without independent reproduction or a complete instruction history.  
Sources: https://news.ycombinator.com/item?id=51046440, https://x.com/WUFang40615703/status/2136311263143874671, https://x.com/_sholtodouglas/status/2136543791209455758, https://news.ycombinator.com/item?id=51053188, https://news.ycombinator.com/item?id=51048937, https://x.com/ky__zo/status/2136193907243286847

**Users question how Anthropic treats opted-out sessions.** A discussion distinguishes model training from service improvement and research under the privacy policy. A commenter denied reuse for training environments but supplied no documentation. The thread does not establish that the practice occurs. Source: https://news.ycombinator.com/item?id=51050528

**Matthew Garrett asks what AI review could contribute after the Debian anacron incident.** A model flagged an already identified bad change. That retrospective result supplies neither a live detection rate nor a false-alarm rate for free-software maintainers. Sources: https://news.ycombinator.com/item?id=51045657, https://codon.org.uk/~mjg59/blog/p/anacron-was-backdoored-what-now/

**Local users disagree on Qwen 4 35B-A3B as a daily coding model.** One developer reports repeated deliberation over settled decisions. Others point to quantisation choices and different models. One RTX 3090 user reported 96 generated tokens per second with Mistral 5 Nano, falling to 78 at 520K context. The setups differ. Sources: https://news.ycombinator.com/item?id=51042829, https://devnull.land/qwen4-glimmer-dec

**Model self-conversations prompted a dispute over role-play.** A LessWrong study reported harmful themes in up to 54% of 238 conversations for one older Grok model. Readers questioned whether the premise invited science fiction. The experiment does not measure deployed behaviour. Sources: https://news.ycombinator.com/item?id=51054983, https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms

**Developers discuss whether faster models make current work feel less valuable.** One poster described postponing work in anticipation of cheaper tools. Others cited mistakes that still need human judgment. The discussion records personal experience. Source: https://news.ycombinator.com/item?id=51051239

## YouTube

**Stanford Online examines training models from rewards.** In CS312, Suhas Kotha explains policy gradients, variance reduction and the mismatch that can arise when the sampler and learner use different weights, precision or inference libraries. This is course instruction. Source: https://www.youtube.com/watch?v=k-8TGrhPOWY

**Duke roboticist Xianyi Cheng discusses physical contact on Stanford Online.** Changes in friction and geometry complicate manipulation. The seminar describes using compliance and the environment to simplify the mechanism. It was recorded on 6 November. Source: https://www.youtube.com/watch?v=zWkOAev1W7w

**The Economist examines AI risk from two angles.** Its editors discuss demand for safeguards and the limits of US legislation. A separate Inside Economics episode considers how an AI-related sell-off might affect markets. The programmes present editorial views and scenarios.  
Sources: https://www.youtube.com/watch?v=NcjogL087yU, https://www.youtube.com/watch?v=LKDKReGdDeo

**Stanford instructors Afshine and Shervine Amidi name three skills they expect to last.** In a short Stanford Online clip they choose communication, problem solving and mathematics. The clip gives advice rather than labour-market measurements. Source: https://www.youtube.com/watch?v=2h8Fy23XQv0

**The Czech podcast AI v kostce revisits its 2026 predictions.** Hosts Roman and David discuss moving from chatbots to agents, checking delegated work, token consumption and measuring business benefits. They draw on their own experience. Source: https://www.youtube.com/watch?v=CWJqd8A-EW0

## In brief

**South Korea’s customs agency reports a breach that may affect 860,000 travellers.** It blocked abnormal access to the declaration system. The potentially exposed records include names, dates of birth, partial passport numbers and declarations. The suspected role of AI and the scale of exposure remain under investigation. Source: https://www.aljazeera.com/economy/2026/12/25/suspected-ai-hack-compromises-data-of-860000-travellers-to-south-korea

**China warned of countermeasures if the US enforces its chip export bill.** State outlet Global Times reported the ministries’ reaction on 25 December after President Trump said he intended to sign. No specific countermeasure was announced and signature had yet to be reported. Source: https://www.globaltimes.cn/page/202612/1376915.shtml

**Eight Akishima residents asked a Tokyo court to halt a proposed complex.** Plans for a former 58.8-hectare golf course include eight data centres and three logistics centres. The residents’ lawyers describe it as Japan’s first such suit directly against a developer. The data centres lack a building permit and GLP Japan declined comment. Source: https://www.thestar.com.my/tech/tech-news/2026/12/25/japan-residents-sue-glp-to-halt-data-centre-project-first-suit-against-developer
