+++
title = "AI Daily Digest for 20 December 2026"
description = "The New York Fed measures a gap in workers’ expectations, BIS researchers trace AI debt, and a bird identification model runs on a phone."
tags = ["business", "models", "research", "projects"]
date = 2026-12-20T03:57:43+01:00
draft = false
+++

Workers who once gave similar answers about the chance of losing a job now see different odds. The change shows up in a New York Fed survey well before anyone can say which individual jobs AI has displaced.

## Top stories

**US workers in more AI-exposed jobs put their layoff risk almost three percentage points higher.**

New York Fed researchers matched a monthly survey of workers to an index of the tasks AI could speed up in each occupation. Before 2024, workers above and below the median exposure gave similar answers when asked about losing their jobs in the next year. By June 2026 the more exposed group put its chances almost three percentage points higher, a relative difference of 28%.

The survey ran from January 2013 through June 2026. The gap was particularly apparent among college graduates and higher earners. The occupational distribution of exposure remained fairly stable. What moved was the expectation workers reported. The survey does not show whether an employer installed a tool or eliminated a position.

Source: https://libertystreeteconomics.newyorkfed.org/2026/12/ai-exposure-and-the-rise-of-labor-market-pessimism/

**BIS researchers traced 18% of AI-related debt to insurers.**

Who owns the debt behind a new data centre? Researchers at the Bank for International Settlements estimate that banks and private-credit funds together hold about 30% of AI-related debt, insurers 18% and investment funds 16%. They could not trace more than a sixth to an identifiable holder. That gap matters when estimating where a loss would land.

US life insurers buy securities backed by data-centre leases to large technology companies. Those securities can yield more than the tenants’ corporate bonds while attracting the same low capital charge as other highly rated debt. The authors estimate moderate initial losses across insurers under historical stress scenarios, with larger losses possible at individual firms. The estimates are the authors’ own.

Source: https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk

**A bird identification app’s small model edged out its teacher on field photographs.**

John Lian wanted to identify hundreds of birds in his photo library without sending every picture to a paid API. His WingCLIP-0.3 model has 38.7 million parameters and runs in a browser or on an iPhone. On his test using Cornell’s NABirds collection, it ranked the correct species first in 86.8% of cases against 86.3% for its 304-million-parameter teacher, BioCLIP-2.

Both models had to choose among 11,167 species even though the test images covered only 401 North American species. Lian trained on separate iNaturalist images for about thirty GPU-hours. He did not measure the accuracy of the original paid API, and proprietary birding models were outside his comparison. The released weights have a noncommercial licence.

Source: https://johnlian.net/posts/wingdex/

**Prime Intellect published weights for a model that activates 13 billion of its 284 billion parameters.**

INTELLECT-4 builds on a DeepSeek model. Prime Intellect reports more than five million training rollouts in nine and a half days on 456 B200 GPUs. In its DeepSWE training evaluation, success on the first attempt at maximum reasoning effort rose from 38.0% to 56.6%. At the end, even the lower effort setting surpassed the starting maximum-effort score while using a third fewer tokens.

The text model accepts a million tokens of context. Its published comparison used different software to run different agents and took the higher of previously published and newly measured scores in each cell. The cost estimates come from a formula. Readers choosing a model for an existing application therefore have weights to test, but no controlled cost comparison for their own workload.

Sources: https://www.primeintellect.ai/blog/intellect-4, https://huggingface.co/PrimeIntellect/INTELLECT-4

**Epoch’s strongest game agent won 15 of 90 runs, behind a top human player.**

Epoch AI had three models play Dread Mode in Slay the Spire 2 through the same controls available to people. GPT-6.3 Astra won 16.67% of its runs, Google’s model 6.67%, and Anthropic’s none. The average human win rate in the data was 6.10%. A streamer whose performances the researchers checked won 23 of 66 games, or 34.85%.

Each model faced the same fifteen random starting conditions for each of six characters. Human runs did not use that fixed set and repeated attempts by one player are related. An interface mistake can also end a model’s run. These figures describe wins under the tested conditions in a changing beta version of the game.

Source: https://epoch.ai/data-insights/slay-the-spire-2-dread-mode

**Meta released weights for models that learn from speech in several streams.**

GSLM2 pairs a spoken language model with the SpidR 2.0 encoder. The encoder converts audio into discrete units at different levels of abstraction. A shared model learns how those streams evolve together. The work ranges from 90 million to 6.5 billion parameters and includes training on up to six million hours of speech.

The paper appeared on October 31. The December development is access to the weights under a noncommercial licence. The researchers report gains on three linguistic tasks. Those tasks test what a model learns from speech; they do not establish how a deployed voice assistant would handle a conversation.

Sources: https://huggingface.co/facebook/gslm2-6.5b, https://arxiv.org/abs/2611.01143

## Releases

**IBM’s Granite Switch can judge the conversation it just read.** The preview combines an 8B base, a safety adapter and eleven probes in a checkpoint of about 9.6B parameters. Switching modes can reuse the conversation cache. IBM gives no benchmark scores on the card and calls for application-level testing.

Source: https://huggingface.co/ibm-granite/granite-switch-4.2-preview

**Local runtimes broaden support for December’s models.** Ollama 0.40.25 adds NemoChonk on MLX and Muse Glimmer 1.5. LM Studio 1.2.7 adds Glimmer and support for DeepSeek V4.1 reasoning and tool calls. Unsloth’s beta adds local GRPO training alongside support for the new model families. Its 64 GB figure for DeepSeek counts main and graphics memory together.

Sources: https://github.com/ollama/ollama/releases/tag/v0.40.25, https://lmstudio.ai/changelog, https://github.com/unslothai/unsloth/releases/tag/v0.1.939-beta

**llama.cpp fused expert operations on Vulkan.** The author of build b13522 reports a 5.6% geometric-mean gain in generation across eight mixture-of-experts models on an RTX 5090. Prompt processing stayed within measurement noise. Subsequent builds added bfloat16 multiplication on Vulkan and changes to quantised model loading on CUDA.

Sources: https://github.com/ggml-org/llama.cpp/releases/tag/b13526, https://github.com/ggml-org/llama.cpp/releases/tag/b13522

**Claude’s API can receive pictures from MCP tools.** A beta interface passes images from tool results to the model, allowing it to inspect a returned chart or screenshot. OpenAI separately describes a marketing plugin that connects brand guidelines, customer research and campaign tools. Its performance examples come from customers.

Sources: https://platform.claude.com/docs/en/release-notes/overview, https://openai.com/index/market-beyond-your-means/

## Research

**Learning to revise and learning when to stop are different skills.** Across six model lineages up to 32B parameters, imitation training better distinguished useful revisions from pointless ones than reinforcement learning on the outcome alone. SkipStop uses a frozen model to detect when further thinking changes little. Its authors report 40% fewer tokens at nearly the same accuracy in their comparison.

Sources: https://arxiv.org/abs/2612.21468, https://arxiv.org/abs/2612.25461

**Where a model keeps a fact changes how it can be recovered.** In controlled hybrid models, increasing the number of attention layers weakened the influence of recurrent state on exact answers while leaving signals about language and style. In a separate experiment, associative weight updates let Qwen2.5-1.5B retrieve 504 of 512 invented facts presented in groups of 32. The result concerns a controlled recall task.

Sources: https://arxiv.org/abs/2612.28608, https://arxiv.org/abs/2612.23547

**A model’s description of its user can diverge from its behaviour.** One study separates what a model is told about a writer from what it infers from the text. A position paper argues for behavioural checks before attributing beliefs to internal features. A third study found that fitting and testing a concept eraser on overlapping data can make erasure appear more complete than it is.

Sources: https://arxiv.org/abs/2612.29034, https://arxiv.org/abs/2612.22864, https://arxiv.org/abs/2612.27328

**Answer quality measures detected silent model swaps that engagement missed.** In 866,527 public conversations on one service, answer measures flagged five of seven unannounced replacements at a 5% false-alarm budget. Engagement measures flagged none. Replacement dates were inferred from software history, and continued conversation reveals little about whether a person noticed a change.

Source: https://arxiv.org/abs/2612.22758

**More review comments can look like better bug detection.** In a seven-model study, higher reasoning effort raised the cost per matched bug for all five models tested with a two-comment cap. Matching comments to known bugs required judgement, including two AI judges. Separately, Qodo reports that GPT-5.6 used roughly half as many tokens per review as GPT-5.5 and ran 1.5 times as fast on its benchmark. The studies measure different costs.

Sources: https://arxiv.org/abs/2612.25690, https://openai.com/business/customer-stories/qodo

**Quantisation and training claims change with the baseline.** At NF4, Llama-3.1-8B lost 5.12 points on BBQ, Qwen2.5-7B lost 0.83, and Mistral-7B showed no significant loss. In a separate replication of PROF-GRPO, the ordinary training baseline did not improve over the original model on MATH-500. That left the proposed explanation for the new method’s gain untested.

Sources: https://arxiv.org/abs/2612.24159, https://arxiv.org/abs/2612.22800

**Predicting a world and controlling it reward different errors.** Adding observation prediction reduced average success in ScienceWorld by 14.05 points across three seeds under one loss-weighting rule. Another study tested five learned world models and found that their apparent physical laws could reflect memory limits or the way information moves through the network.

Sources: https://arxiv.org/abs/2612.28456, https://arxiv.org/abs/2612.25794

**People learned the structure of a virtual building without an explicit map.** In a study of 35 adults navigating eight rooms, participants given a rule aligned with the building’s layout picked up a regularity at the level of its wings. Crossing a wing boundary slowed retrieval. The evidence comes from a small human navigation task.

Source: https://arxiv.org/abs/2612.23308

## Economy and work

**Swiss researchers estimate an AI contribution to rising unemployment.** Across eleven sectors the rate rose from 3.7% to 5.2%; the authors attribute 0.8 percentage points to generative AI, according to SRF and swissinfo. The underlying paper was unavailable and the researchers acknowledge an economic slowdown. In a separate US report, Business Insider followed seven computer-science graduates. One sent over 400 applications. That experience cannot establish the frequency of such searches.

Sources: https://www.swissinfo.ch/eng/future-of-work/study-ai-is-driving-up-unemployment-in-switzerland/92544490, https://srf.ch/news/wirtschaft/studie-der-kof-ki-verursacht-zusaetzlich-20-000-arbeitslose-in-der-schweiz, https://www.businessinsider.com/computer-science-graduates-job-market-ai-era-2026-12

**The Bank of England names AI spending among the reasons UK activity exceeded expectations.** Its committee voted five to four to hold the policy rate at 4%; the minority wanted 4.25%. The minutes cite AI-related business services but do not quantify their contribution to growth. They identify energy disruption as the principal inflation driver.

Source: https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2026/december-2026

**One model comparison prices the completed task.** Lukas Schwab’s December 15 snapshot put Anthropic’s highest-scoring model 0.74 index points ahead of GPT-6.3 Astra at 4.3 times its cost per task. The result depends on the selected index, reasoning settings and date. Readers disputed whether that workload resembles their own coding sessions.

Sources: https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html, https://news.ycombinator.com/item?id=50971112

**A named air traffic controller described conflicts with FAA recommendations.** Michael Rejent told Congress that SMART recommendations had contradicted local judgement during several incidents this autumn. His lawyers say rushed implementation increased workload. Reports also describe early discussions about aircraft at altitude. Those discussions have no deployment timetable; they concern a different level of responsibility from a tool that advises on congestion.

Sources: https://techcrunch.com/2026/12/19/faa-whistleblower-says-ai-rollout-is-leaving-air-traffic-controllers-confused-and-frustrated/, https://www.handelsblatt.com/politik/international/luftfahrt-us-luftfahrtbehoerde-will-aufgaben-von-fluglotsen-an-ki-uebertragen/100279129.html

**Anthropic’s pretraining restriction drew a licence protest and cancellation pledges.** Developers published MITNC-1.0, which withholds permissions from Anthropic, and a campaign began collecting pledges. TechCrunch reported criticism from Epic Games chief Tim Sweeney. A researcher separately described a false positive, while other commenters proposed contributing evaluations to open models. Posts and pledges are evidence of a protest; they give no reliable count of cancelled subscriptions.

Sources: https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/, https://www.businessinsider.com/anthropic-claude-ai-safety-backlash-distillation-china-model-training-2026-12, https://news.ycombinator.com/item?id=50966598, https://news.ycombinator.com/item?id=50970379, https://news.ycombinator.com/item?id=50965083, https://github.com/the-shop/mitnc, https://dumpclaude.com/, https://news.ycombinator.com/item?id=50971192, https://news.ycombinator.com/item?id=50968353, https://news.ycombinator.com/item?id=50960937, https://www.interconnects.ai/p/anthropics-guardrails-against-open

## What people are building

**Desktop inference projects report gains on different hardware and prompts.** Loopy’s 713.4 output tokens per second on an RTX 5090 used speculative generation and one prompt averaged over three runs. Actual Computer released its local engine with new matrix operations for NVIDIA and Apple M5. CDX Fold claims up to 44.1% lower peak Metal memory. JetBrains separately reports 167 tokens per second on a 12 GB RTX 4070 SUPER. These are developer measurements under different conditions.

Sources: https://github.com/itsthecsguy/loopy, https://github.com/actual-computer/actual-cpp, https://cdxengine.com/fold_en, https://news.ycombinator.com/item?id=50964502, https://blog.jetbrains.com/junie/2026/12/qwen4-35b-junie-local/

**Two builders made agent services easier to inspect or host.** The unofficial Go port of Hindsight implements 102 of 137 HTTP routes and 39 MCP tools. Its author reports 59–83 MB resident memory in a small deployment against 429–484 MB for the original. Patchbay watches session transcripts from one Node.js process and displays agents, helpers and prompts in a browser.

Sources: https://github.com/nkopylov/hindsight-go-port/, https://github.com/ktataa/patchbay

**Freefall connects voice and screen input to a Mac desktop agent.** The project separates a Swift menu-bar app from its Python planner and checks proposed actions before execution. Separately, Open WebUI recommends moving to 0.14.3 for security fixes. Its release notes do not identify the individual issues.

Sources: https://github.com/walidboulanouar/freefall, https://github.com/open-webui/open-webui/releases/tag/v0.14.3

**Prompt wording changed both website designs and component orders.** Slop Bench graded 1,100 generated websites with a single checker. Six of eighteen design skills worsened one Claude model’s score. In 96 simulated circuit-board designs, Socket Index found that adding a cost instruction shifted the dominant microcontroller choice from STMicroelectronics to WCH. Neither study measures what real customers ultimately bought.

Sources: https://github.com/dailydotdev/slop-bench, https://socketindex.com/

**Impulse AI reports medals in ten of fifteen hard MLE-bench competitions.** It also reports nineteen medals in twenty-two Lite competitions. The company did not disclose the model, compute budget or degree of human involvement. Its claim cannot be read as a newly accepted official leaderboard entry, since submissions closed in April.

Source: https://www.impulselabs.ai/

## Worth reading

**Serving large models across devices involves different tradeoffs.** NVIDIA and Inferact engineers matched forward outputs on H200 and GB200 systems, but time per output token rose 50.7–147.9%. AMD and vLLM report 63.1 million tokens per dollar for a split prefill/decode setup using an assumed $1.50 per GPU-hour. On eight Ascend chips, another team reports 7.5% higher output throughput from moving copies of busy experts between steps. The studies use different models and metrics.

Sources: https://vllm.ai/blog/2026-12-18-zero-mismatch-gb200-h200-deepseek-v41, https://vllm.ai/blog/2026-12-16-kimi-k31-pro-di-mi355x, https://vllm.ai/blog/2026-12-18-vllm-ascend-eplb

**Epoch estimates a shrinking global share for unlicensed chip imports into China.** Its customs-based estimate fell from 8.83% of world supply in the second quarter of 2025 to 0.79% in the third quarter of 2026. Data on physical imports cannot capture every form of remote access. Tom’s Hardware reports new Nvidia requirements for overseas cloud providers to track renters, based on terms whose impact on shipments remains uncertain.

Sources: https://epoch.ai/data-insights/china-chip-smuggling-shrinking-share, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidias-new-rules-force-ai-clouds-to-track-who-really-rents-their-ai-gpus-move-targets-chinese-remote-access-risks-shipment-delays

**Two engineering reviews separate generating work from finishing it.** Latent Space cites LinearB data in which agent pull requests waited 5.3 times longer for someone to pick them up; 32.7% merged within thirty days against 84.4% for human requests. Sebastian Raschka’s separate hardware tests show the cost of extra computation: one, two and three passes through a looped model decoded at 68.0, 48.6 and 37.8 tokens per second on his DGX Spark.

Sources: https://latent.space/p/top-5-ai-dev-trends-2026/, https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4

**Maciej Cegłowski asks what written work used to prove.** Reporting from a Cornell summit, he argues that employers, courts and universities treated a document as evidence somebody spent time on it. Generating that document cheaply leaves the institution with a verification problem. The essay develops an argument from observation.

Source: https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm

## Hacker News

**Readers debated accountability for laboratory decisions and published mathematics.** NPR reported sworn statements by former lab staff in a lawsuit brought by four state attorneys general. In a separate discussion, mathematician Levent Alpöge apologised for his conduct around a Claude-assisted proof. His account of internal model behaviour is a personal claim, distinct from independent checking of the mathematics.

Sources: https://news.ycombinator.com/item?id=50964854, https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety, https://news.ycombinator.com/item?id=50969969, https://www.businessinsider.com/levent-alpoge-anthropic-math-apology-2026-12, https://news.ycombinator.com/item?id=50964415

**Faster lookup can shift the cost into storage.** Google describes a code graph in Spanner that lets an agent retrieve structure without repeatedly reading whole files. Readers questioned the service dependency. Separately, a paper reports next-token prediction in 0.76 ms on one CPU core. A commenter notes that the full retrieval memory needs around 18 GB; the speed claim concerns that particular setup.

Sources: https://news.ycombinator.com/item?id=50967147, https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner, https://news.ycombinator.com/item?id=50958326, https://arxiv.org/abs/2612.28930

## YouTube

**Three interviews examine what happens when an agent must choose.** Stefania Druga discusses the burden of supervising parallel coding sessions. Sebastian Risi describes visual selection converging on mushrooms in Picbreeder. Chris Watkins illustrates how demanding a yes-or-no answer before an explanation can encourage a model to defend an early guess. These are interview demonstrations and arguments.

Sources: https://www.youtube.com/watch?v=vMZJuiriKIc, https://www.youtube.com/watch?v=xXnf5WLL0Ws, https://www.youtube.com/watch?v=reY8fqEvozE

**Two panels look ahead to agent businesses.** The Cognitive Revolution brings together practitioners working on personal agents, voice and software production. Eleven a16z investors discuss their 2027 expectations for hardware engineering, science and costs. The latter is an investor forecast.

Sources: https://www.youtube.com/watch?v=WaVCW8NSxIY, https://www.youtube.com/watch?v=GYrXuzZLoP4

**Regulation reached year-end programmes in English and Slovak.** An Institute of Art and Ideas debate asks how states can exercise power over technology firms. Hard Fork examines the Nvidia hearings, and the Center for Humane Technology answers listeners’ questions. In SME’s Klik 418, Ondrej Podstupka and Martin Hodás discuss proposed brakes on AI development from 1:35 and computer use from 19:18.

Sources: https://www.youtube.com/watch?v=VG5RQtS3jug, https://www.youtube.com/watch?v=uBNdA_R--KA, https://www.youtube.com/watch?v=GZVwc8Tfa5k, https://www.youtube.com/watch?v=DH01NTO_fLU

**A report from Nigeria follows AI-assisted tuberculosis screening.** New York Times reporter Stephanie Nolen examines whether tools can help health workers screen more people. The video description supplies neither diagnostic accuracy nor population coverage, so it leaves the size of any benefit open.

Source: https://www.youtube.com/watch?v=MjXVaKuBuKk

## In brief

**Hardware shortages and production plans show up in different price tags.** Tom’s Hardware reports an $8 billion estimate for Tesla’s research fab and Japanese Unitcom desktops shipping with a refurbished 16 GB DDR4 module. Prices for those PCs range from roughly $1,112 to $1,390 by graphics card. The fab figure is an estimate, while the PC prices refer to specific configurations.

Sources: https://www.tomshardware.com/tech-industry/semiconductors/teslas-r-and-d-terafab-chip-fab-cost-jumps-167-percent-to-usd8-billion-in-under-eight-months-massive-2-million-square-foot-fab-is-larger-than-americas-largest-chip-research-complex, https://www.tomshardware.com/pc-components/ram/memory-shortage-pushes-brand-new-gaming-pcs-to-ship-with-used-ram-unitcom-pairs-a-single-refurbished-16gb-ddr4-stick-with-ryzen-chip-starting-at-usd1-112
