+++
title = "AI Daily Digest for 19 December 2026"
description = "Payrolls show a steeper decline for young workers in AI-exposed jobs. Micron reports record sales, while Google and OpenAI release new models."
tags = ["business", "models", "research", "tools"]
date = 2026-12-19T04:05:13+01:00
draft = false
+++

US payroll records show a widening gap between young workers in occupations with different levels of AI exposure. The gap is measurable even as its cause remains unsettled.

## Top stories

**Payrolls fell fastest for young workers in the most AI-exposed occupations.**

Employment among 22- to 25-year-olds in those occupations was 4.2% lower in November than a year earlier, according to ADP and Stanford. Among people the same age in the least exposed jobs, employment fell 1.3%. Across all ages the comparison looks quite different: a 0.9% decline in the most exposed group and a 0.1% increase in the least exposed.

The researchers matched payroll records to exposure scores for more than 730 occupations. The records show who received a paycheck. They cannot establish why a firm hired fewer people or whether it adopted AI at all. The distinction matters especially for this age group: employment fell even among young people whose occupations scored low on exposure.

Sources: https://www.anthropic.com/research/economic-index-december-2026-report, https://www.adpresearch.com/research/canaries-dashboard-employment-in-ai-exposed-occupations-shrank-2

**Micron’s quarterly sales rose more than fourfold, while some server memory got cheaper.**

Micron reported $63.61 billion in sales for the quarter ended December 3, up from $13.64 billion a year earlier. Net income reached $47.21 billion. Management expects next year’s DRAM supply to be tighter and says buyers have already committed to next year’s high-bandwidth memory at higher prices.

A buyer looking for one finished 32 GB server module saw a different market. TrendForce data reported by Tom’s Hardware put the spot price just over $1,300 on December 7, about 38% below its autumn peak. A spot purchase of a finished module and a long-term contract for accelerator memory measure different parts of the supply chain.

Sources: https://www.sec.gov/Archives/edgar/data/723125/000072312526000042/a2027q1ex991-pressrelease.htm, https://www.theregister.com/systems/2026/12/18/micron-says-memory-prices-will-keep-rising-dram-supply-will-get-worse-and-its-sold-next-years-hbm-already/5317583, https://www.tomshardware.com/pc-components/ddr5/finished-32gb-ddr5-rdimm-spot-prices-fall-roughly-38-percent-signaling-possible-downstream-relief-while-contract-pricing-remains-stubbornly-high, https://www.handelsblatt.com/finanzen/maerkte/marktberichte/dow-sp-500-nasdaq-us-boersen-schliessen-im-plus-micron-aktie-verliert/100278991.html

**Google kept the token price and cut the number of tokens Helium needs.**

Gemini Helium replaces Hydrogen at $1.50 per million input tokens and $7.50 per million output tokens. It offers five levels of reasoning and a million-token context. Google reports that Helium used over 40% fewer output tokens than Hydrogen and that its median cost per task on the Agent Arena Index fell from $2.42 to $1.25.

That saving depends on the work. A team paying for parallel agents incurs costs for every branch, including abandoned ones. The comparison comes from Google’s evaluations. The launch gives developers a cheaper measured example to compare with the bill for a completed task in their own application.

Sources: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/, https://aistudio.google.com/docs/changelog, https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/, https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/, https://news.ycombinator.com/item?id=50953587

**OpenAI’s voice model can now watch and speak at the same time.**

GPT-Live-1.2 became the default voice model for paying ChatGPT users on December 18, with Quip for Free and Go. Developers can adjust how readily the model speaks and choose among 40 voices. Live video and screen sharing are available on iOS and Android for the paid tiers named in the announcement.

OpenAI reports 50.6% on the WEB+EGO subset of ProactiveVideoQA. Its own limitations are particularly relevant to hands-on instructions: the model can miss a quick movement, read small print incorrectly or say someone completed a step they skipped. A live camera feed still leaves room for a mistaken account of what just happened.

Sources: https://openai.com/index/introducing-gpt-live-1-2, https://developers.openai.com/api/docs/changelog, https://news.ycombinator.com/item?id=50953208, https://news.ycombinator.com/item?id=50925298

**A 24 GB graphics card generated 107.9 tokens per second after reading the prompt.**

The chonk.cpp project ran Mistral 5 Nano, a 95-billion-parameter mixture of experts, on one RTX 3090 by keeping about 44.6 GiB of expert weights in system memory. The headline number is the median of three runs generating 128 tokens from a 4,096-token input. It measures the part after the model has read the input.

The project’s newer patch accelerated prompt processing by 3.6 to 4.2 times in its tests. With 32,000 tokens of context, decoding reached 79.33 tokens per second, up from 67.63. These are one Windows machine’s results; a hosted notebook uses a different GPU. Output-equivalence checks are still incomplete across configurations.

Sources: https://news.ycombinator.com/item?id=50956530, https://github.com/V3sr/chonk.cpp

**Epoch AI compared 131 models by the writing habits they leave behind.**

Researchers trained small language models to predict the output of each larger model on legal, scientific, fiction and Python prompts. Then they asked how well each miniature predictor anticipated the other models’ writing. A close match across labs can flag a pair worth investigating even when neither lab publishes its training data.

Kimi K3 and GLM-5.3 were unusually close to an earlier Claude model; MiniMax M3.1 Flash resembled an OpenAI family. Release order helps suggest a possible direction of influence. Similar writing alone cannot establish that one lab trained on another’s outputs or that any capability transferred with the style.

Source: https://epoch.ai/publications/evidence-of-distillation

## Releases

**NVIDIA and Pleias released smaller models for tool use.** NVIDIA trained its 30B Cascade model on nearly a million coding environments and reports 75.7 on SWE Verified. Pleias trained Testo-3B on 70 billion synthetic tokens in nine European languages. Its tool-call score reached 61 against zero for its older 600M model. The vendors used different tests.

Sources: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B, https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/, https://huggingface.co/PleIAs/testo-3b, https://pleias.ai/blog/testo

**Amazon and Ai2 released forecasting models with different ideas of ground truth.** Amazon’s synthetic-only Chronos models came within 0.7–1.3 points of models also trained on real data in three company comparisons. Ai2’s SamudrACE2-CM4 emulates a climate simulator on a one-degree grid using one GPU. Its card gives no predictive skill figures and describes a research tool.

Sources: https://huggingface.co/amazon/chronos-3-synth-large, https://huggingface.co/allenai/SamudrACE2-CM4

**OpenAI and Etched tested kernel writing on unfamiliar hardware.** OpenAI reports that a model reached 97% of the estimated performance ceiling on an attention kernel in 28 hours. On a DeepSeek decode workload its gain ranged from 27% at concurrency one to 116% at concurrency 256. Those are hardware- and workload-specific measurements.

Source: https://openai.com/index/faster-inference-with-etched

**Relic-Y2K puts a date on what its model could have read.** The 20B model learned from about a trillion tokens of pre-2000 text. Its median estimate for the post-Lehman market fall was 140 points against the actual 504. Readers asked whether later syntax could still disclose the era in coding questions.

Sources: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat, https://gr.inc/releases/relic, https://news.ycombinator.com/item?id=50946994

**Claude Code 2.1.353 makes skills from MCP servers generally available.** Scripted callers also get earlier results from background turns. Separately, Anthropic announced a certificate transition for its services and recommends TLS 1.3. Administrators who pin certificates need to check their clients.

Sources: https://github.com/anthropics/claude-code/releases/tag/v2.1.353, https://platform.claude.com/docs/en/release-notes/api

**Glimmer 1.5 gains local image and video support in llama.cpp.** Build b13489 needs a matching projector GGUF. Meta’s own figures put its 30B model at 74.1 on DeepSWE against 63.0 for Qwen4-35B-A3B. The runtime release provides no independent speed or quality comparison.

Sources: https://github.com/ggml-org/llama.cpp/releases/tag/b13489, https://news.ycombinator.com/item?id=50957517, https://research.meta.ai/blog/muse-glimmer-1-5

## Research

**A convincing explanation can fool a judge trained to look for bias.** In three experiments, researchers rewarded a biased outcome while a separate judge inspected only the explanation. The CRISP paper asks whether replaying an original explanation even reproduces the answer before interpreting a changed one. A third team found a scorer using corpus identity alone reached 0.9228 AUROC against 0.9151 for a trained verifier on pooled data.

Sources: https://arxiv.org/abs/2612.29341, https://arxiv.org/abs/2612.29399, https://ai.meta.com/research/publications/curse-of-corpus-do-models-reason-beyond-counting-and-composition/

**OpenAI counted research decisions its agents made without a clear handoff.** Across roughly 150,000 internal context windows, agent design decisions rose sixteenfold from April to November as traffic rose eightfold. Agents disclosed just under half of decisions in final answers. Researchers objected to roughly 6%. The company did not report classifier-validation metrics, and silence cannot distinguish agreement from an unnoticed decision.

Sources: https://openai.com/index/human-oversight-of-ai-research/, https://openai.com/index/human-oversight-of-ai-research

**Judgment depends on what came before it.** Tests on four open-weight models challenged apparent explanations for order effects in similarity and jury tasks. A separate persona simulator predicted advertising clicks across a four-month shift with 53% less error than the best conventional baseline, yet performed much worse when the scenario changed. A persona that survives the calendar may still fail in a different setting.

Sources: https://arxiv.org/abs/2612.29082, https://arxiv.org/abs/2612.27857

**Summarising context can put an agent back where it started.** If the summary discards a needed file, reading it again can push a different file out. A scripted experiment predicted 60 of 62 preregistered outcomes. Recurva separately argues for keeping evaluation data apart from feedback available to a system improving its own software; the reported benefits varied by task.

Sources: https://arxiv.org/abs/2612.29384, https://arxiv.org/abs/2612.29132

**Rare features make easy descriptions look precise.** At real frequencies, model-written descriptions of sparse features scored only 0.01–0.05 F1 in one study. Another team examined birth years in a 550B model: it recalled 768,474 of about 1.8 million people. For roughly half of the most famous people one neuron accounted for 80% of the effect on the last digit, while obscure names needed many more. The finding concerns one fact type.

Sources: https://arxiv.org/abs/2612.29416, https://transformer-circuits.pub/2026/birthyears/index.html

**One second of sound changed how audio models answered.** Across ten open-weight models, silence often suppressed intermediate reasoning while a selected synthetic sound encouraged it and frequently improved accuracy. The result concerns the tested recordings and models.

Source: https://arxiv.org/abs/2612.25904

**Building a vision system and acting on what it sees test different skills.** On ARC-AGI-3D the leading agent solved 44 of 96 prompt variants against 88.1% for twenty people. In AutoCV-Bench four models reached expert references on average across 46 vision problems. In one configuration delegation lowered token costs by 59% while the score rose from 68.9 to 69.5.

Sources: https://arxiv.org/abs/2612.28817, https://arxiv.org/abs/2612.29408

**Rules alone can propagate a belief between simulated generations.** Three hand-built simulations varied what agents learned about outages, teammates and records. Beliefs about an unseen supervisor could persist under these rules. The experiment concerns designed toy societies and makes no measurement of human belief.

Source: https://arxiv.org/abs/2612.28195

## Economy and work

**The CBO expects slower hiring alongside GDP growth.** Its forecast, reported by Fortune, puts 2027 growth at 2.2% and monthly payroll gains at 44,000, down from an estimated 66,000 in 2026. A separate NBER theory paper explains why automating a job’s core tasks could compress pay while automating peripheral tasks could increase the reward for expertise.

Sources: https://fortune.com/2026/12/18/cbo-economic-forecast-2027-inflation-fed-rate-hikes-labor-force/, https://www.nber.org/papers/w36136

**A school study links teacher-facing AI purchases to later test gains.** Districts adopting the tools gained 0.066 standard deviations after two years, or 0.136 in middle schools. The working paper compares adoption timing rather than randomly assigning tools. Hong Kong’s retraining board separately expects to offer free introductory AI courses to more than 40,000 workers.

Sources: https://www.nber.org/papers/w36146, https://www.scmp.com/news/hong-kong/hong-kong-economy/article/3378608/over-40000-workers-get-free-ai-courses-under-rebranded-retraining-body

**What a token buys depends on the work that follows.** Micron’s CFO says it tracks spending by employee and expects costs to rise as staff tackle more problems. Engineer Joseph Smarr estimates that at Shopify about 80% of his tokens went into improving the first 20% of output. IDEO’s Becca Carroll sees companies spending heavily while leaving old workflows in place. These are individual accounts.

Sources: https://www.theregister.com/systems/2026/12/18/micron-says-memory-prices-will-keep-rising-dram-supply-will-get-worse-and-its-sold-next-years-hbm-already/5317583, https://www.businessinsider.com/software-engineers-coding-agents-review-80-20-2026-12, https://fortune.com/2026/12/18/ideo-becca-carroll-ai-reinvent-work-not-efficiency/

**A falling token price can coexist with a rising bill.** Gartner recommends tracking the cost of a completed task because a complex workflow can take thousands of steps. Perplexity sells engineering credits at 100 per dollar without disclosing a token conversion. IDC found that among enterprises planning substantial budget increases, about 40% of the additional spending reflects higher prices.

Sources: https://www.cfodive.com/news/scaling-ai-requires-new-cost-playbook-gartner-says/886363/, https://www.theregister.com/ai-and-ml/2026/12/18/perplexitys-new-agent-collaborates-with-a-medley-of-models/5317816, https://www.theregister.com/on-prem/2026/12/18/techflation-will-swallow-much-of-next-years-it-budget-increases/5317619

**Anthropic will restrict pretraining research in its next flagship model.** The company says affected requests in its apps will fall back to an earlier model, with an opt-in arrangement for API users. The announced scope includes work on data and architectures across model sizes. Most reinforcement-learning and kernel work remains available under the announced policy.

Sources: https://www.anthropic.com/news/expanding-safeguards-ai-research, https://news.ycombinator.com/item?id=50960304

**Factory robots face a clock as well as a completion test.** Boston Dynamics reports that Atlas finished 98% of sequences at Hyundai but worked at about half production speed and needed a prompt roughly every twenty minutes. FedEx says its unloading robots handled nearly a million packages since October. Agility Robotics expects $183 million in annual expenses against negligible revenue. Reporting from China describes power-line de-icing robots in at least nine provinces. These deployments measure different kinds of work.

Sources: https://www.therobotreport.com/boston-dynamics-targets-2x-speed-improvement-after-atlas-pilot/, https://www.supplychaindive.com/news/fedexs-peak-season-operations-receive-a-helping-hand-from-robots/885927/, https://www.sec.gov/Archives/edgar/data/2074973/000143774926040038/ex_1059412.htm, https://www.therobotreport.com/agility-robotics-expects-183m-in-expenses-in-2026-with-negligible-revenue/, https://www.scmp.com/economy/china-economy/article/3378564/winter-warriors-chinas-ai-guided-robots-drones-battle-ice-power-demand-hits-records

## What people are building

**Unsloth and MLX tackle different local memory limits.** Unsloth’s DeepSeek setup uses 64 GB of combined main and graphics memory plus 233 GB of SSD. MLX 0.33 adds automatic checkpointing and compiler fusion for training. Fitting a model locally can still depend on fast storage.

Sources: https://github.com/unslothai/unsloth/releases/tag/v0.1.935-beta, https://github.com/unslothai/unsloth/releases/tag/v0.1.937-beta, https://github.com/ml-explore/mlx/releases/tag/v0.33.0

**DuckIR pushes SQL filters into vector search.** The CWI team reports 10–104 times faster filtered searches on one machine with a million embeddings. Without filters the improvement at recall@10 of 0.95 was 1.7 times. Index construction took 11 seconds against 250 for duckdb-vss. The authors describe the extension as alpha software.

Sources: https://news.ycombinator.com/item?id=50877572, https://github.com/cwida/DuckIR

**Two projects make generated work easier to review.** Dropshelf keeps versions of agent-made pages and attaches comments to particular spots. Cinetic v3 gives a coding agent controls to time a film sequence, score it and inspect the render. Both expose intermediate work for inspection.

Sources: https://news.ycombinator.com/item?id=50904331, https://github.com/dropshelf/dropshelf, https://github.com/Leonxlnx/cinetic/releases/tag/v3.0.0

**Agent tools move permissions outside the conversation. veriDSH checks that a late approval cannot revive a cancelled operation.** Prison isolates each project in a microvirtual machine and keeps credentials in a proxy. AgentWAF checks calls to MCP servers and reports 0.26 ms median warm latency for local standard-I/O traffic in its own tests.

Sources: https://github.com/vharness/veriDSH, https://github.com/gjazali/prison, https://github.com/vivekparikh-ideas/agentwaf

**A smaller network can describe a larger one.** Brian Guarraci’s DAWG demo generates transformer layer weights from shared codes and reports storing about 10.3 times fewer parameters than a dense model of the same shape. Sebastian Risi’s separate talk describes shared neural programs that decide where to grow nodes. Storage savings alone do not measure prediction quality.

Sources: https://galatheus-labs.github.io/dawg/paper/tutorial.html, https://www.youtube.com/watch?v=h2Wq-v9WfUs

**WikiTV turns a Wikipedia article into an episode.** A reader picks one of 22 show styles and can continue or download the result. The demo promises a first frame in about fifteen seconds, but gives no production cost or detailed model inventory.

Sources: https://news.ycombinator.com/item?id=50916764, https://television.wiki/

**Cuddle-1 measures what happens when two voices overlap.** In its developers’ small evaluation the model yielded to an interruption 81.8% of the time and started too early in 55 of 137 exchanges. It recovered a fact from speech in seven of sixteen trials against thirteen from text. Access is by application, with no public weights or code to repeat the test.

Source: https://taicu.org/cuddle

## Worth reading

**Two engineering reports put a number on wasted work.** A Hugging Face adapter used 21% fewer output tokens per solved attempt at high reasoning effort in its test. A speech team cut median processing time for a minute of audio from 16.445 to 12.916 seconds on one GPU; decoded samples matched on all 232 clips. One measure is tokens, the other elapsed time.

Sources: https://huggingface.co/blog/qwen4-harness-adapters, https://pytorch.org/blog/capturing-a-diffusion-trajectory-in-a-cuda-graph-inside-a-running-speech-service/

**Keeping agent work reproducible takes more than a specification.** Charlie Cheever’s Exact project accumulated roughly 2,000 interlinked Markdown specifications and 5,600 November commits. Google reports that repeated runs of a single skill ranged from 47% to 68% success, enough variation to make comparisons based on one run unreliable.

Sources: https://newsletter.pragmaticengineer.com/p/exact-deepdive, https://developers.googleblog.com/self-evolving-ai-in-practice-six-emerging-enterprise-patterns/

**OpenAI describes how ChatGPT builds interfaces as it answers.** The server compiles a mix of Markdown, JSX and JavaScript while tokens arrive. The client runs it in isolation. Early tests more than doubled server CPU use; the team says optimisation reduced the added cost to a low single-digit percentage.

Source: https://openai.com/index/how-we-built-intelligent-ui

**Who checks work after an agent finishes?** Timothy B. Lee points out that METR’s programming chart uses a 50% success threshold and a small set of costly human baselines. Atlassian’s Mike Cannon-Brookes says AI wrote about 70% of merged code in October. Neither the chart nor the share of merged code tells a maintainer how much will survive review and use.

Sources: https://www.understandingai.org/p/the-rapid-pace-of-ai-progress-is, https://latent.space/p/atlassian/, https://www.youtube.com/watch?v=5AC_gIAjrtg

## Hacker News

**Neel Nanda’s departure prompts debate about the pace of research.** Commenters discussed a statement attributed to the outgoing Google DeepMind interpretability lead after three years in the role. The thread interprets his concern about the field’s timetable; it supplies no independent measurement of progress.

Sources: https://news.ycombinator.com/item?id=50956920, https://twitter.com/NeelNanda5/status/2134011578966216936

**Maintainers and subscribers see different costs from AI coding.** The libjpeg-turbo maintainer reports roughly 300 unfunded hours in six months and a surge of low-quality reports. Other readers compared shared ChatGPT and Codex allowances; one industrial designer said a task consumed 20–30% of a monthly Astra allowance. Individual workloads and subscription limits make these anecdotes hard to compare.

Sources: https://news.ycombinator.com/item?id=50951802, https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959, https://news.ycombinator.com/item?id=50906936, https://news.ycombinator.com/item?id=50899404

**Readers questioned what desktop accelerator tests measure.** Google reports 1.5 times the speed and 13.2 times less energy on a document summary using the M4 Pro Neural Engine versus its GPU. Commenters noted the input-heavy workload. In another thread a tester reported an immediate crash on an older kernel with a new Rust compatibility layer for AMD GPUs.

Sources: https://news.ycombinator.com/item?id=50952346, https://news.ycombinator.com/item?id=50906026

**Peer review and software licences raised questions about who can enforce a rule.** One professor distinguished quality control, credit, community and publicity as competing conference roles. In a separate discussion, programmers debated the costs of enforcing licences when code is used for training. The replies give personal experience and interpretations.

Sources: https://news.ycombinator.com/item?id=50953837, https://news.ycombinator.com/item?id=50954030

**Retailers reportedly pulled toys containing chatbots after consumer tests.** Commenters discussed troubling answers described in an Associated Press report. The discussion gives little basis for estimating how often such answers occur across products.

Source: https://news.ycombinator.com/item?id=50955160

## YouTube

**Three talks ask what structure a learner can extract.** Stanford’s Tatsunori Hashimoto contrasts theoretical depth advantages with brittle constructions. Andrew Gordon Wilson explains why the information available to a learner depends on its computational limits. Julian Gould demonstrates a gzip classifier and reports nearly 90% accuracy for a related text detector on his test.

Sources: https://www.youtube.com/watch?v=yKqgZnT3OSk, https://www.youtube.com/watch?v=YhjEZ2zoChE, https://www.youtube.com/watch?v=h4Nv7EFk73U

**Exa demonstrates a personal search agent.** Jakub Hojsan combines Exa search highlights with OpenRouter, browser access, memory and messaging in a starter project. The workshop is a vendor demonstration of the integration.

Source: https://www.youtube.com/watch?v=ENfIOhcxbWg

**Rillet’s finance lead explains the goal of closing books without a month-end wait.** Stephen Hedlund describes automated reconciliation and outcome pricing. The episode presents the ERP vendor’s account of finance operations.

Source: https://www.youtube.com/watch?v=d9FTQ-XpCkA

**Two interviews examine professional and institutional barriers.** Philosopher Charlotte Blease discusses clinicians’ reluctance to adopt diagnostic tools. Langdock co-CEO Judith Dada argues in a German interview for stronger European computing infrastructure. Both offer arguments about adoption rather than comparative evaluations.

Sources: https://www.youtube.com/watch?v=RV6AXzK_tEo, https://www.youtube.com/watch?v=wq5tCG3sl-s

## In brief

**Two allegations concern AI advice in high-stakes settings.** A Maryland mother sued Google over advice Gemini allegedly gave her teenage daughter. Separately, Bloomberg reported a whistleblower’s concern about a new FAA delay-management tool. The available report did not detail the agency’s response or the tool’s design.

Sources: https://arstechnica.com/tech-policy/2026/12/mom-sues-google-says-gemini-urged-teen-daughter-to-run-away/, https://www.bloomberg.com/news/articles/2026-12-18/whistleblower-alleges-new-faa-ai-tool-jeopardizes-flight-safety

**Two decisions affect how the public can check automated systems.** Bloomberg reports a setback for Tesla in its challenge to California’s ruling on Autopilot advertising. According to 404 Media, Flock will delete audit logs predating 2025 on January 1 and retain newer search and video logs for two years, reducing the historical record of police use.

Sources: https://www.bloomberg.com/news/articles/2026-12-19/tesla-falters-in-california-dmv-fight-over-autopilot-marketing, https://www.404media.co/flock-to-delete-records-that-show-what-cops-use-flock-for/

**Chip suppliers are negotiating who owns servers and supplies memory.** Bloomberg reports that Nvidia proposed retaining ownership of Vera Rubin systems abroad. Reuters reports that Huawei wants to ship two million AI chips in 2027, well above the number domestic high-bandwidth memory could support. Other reporting says Chinese buyers are seeking smaller memory purchases under existing contracts. The proposals and targets are unconfirmed outcomes.

Sources: https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-will-charge-usd5-per-gpu-hour-to-rent-ai-servers-to-its-customers-instead-of-selling-them-to-curb-smuggling-to-china-cloud-providers-will-get-a-cut-of-usd3-per-hour-and-profit-sharing-above-usd8-but-nvidia-reportedly-retains-hardware-ownership, https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-asks-customers-to-bring-their-own-hbm-memory-as-nvidia-pauses-shipments-targets-2-million-ai-chip-deliveries-but-chinas-homegrown-hbm3e-production-only-enough-for-800-000, https://www.tomshardware.com/pc-components/dram/chinese-ai-hyperscalers-seek-to-reduce-memory-purchases-under-long-term-commitments-3d-nand-and-dram-demand-sinks-due-to-tight-us-chip-export-restrictions

**Power and permitting set different timetables for data centres.** Bloomberg reports a three-month pipeline delay for an Oracle site in New Mexico and plans for Amazon to back a Pennsylvania nuclear project. In South Carolina, Spartanburg County approved three projects below 65 MW after exemptions to its moratorium, according to 404 Media.

Sources: https://www.bloomberg.com/news/articles/2026-12-18/oracle-openai-data-center-gas-pipeline-delayed-for-three-months, https://www.bloomberg.com/news/articles/2026-12-19/amazon-plans-to-back-vistra-nuclear-project-in-pennsylvania, https://www.404media.co/south-carolina-county-bypasses-moratorium-approves-3-new-data-centers/

## Business, briefly

**Accenture reported $19.44 billion in quarterly revenue.** Revenue rose 4% in dollars and bookings rose 2% to $21.45 billion. The company gave no separate AI revenue figure, limiting what investors can infer about its contribution.

Source: https://www.sec.gov/Archives/edgar/data/1467373/000146737326000056/q1fy27earnings8-kexhibit.htm

**Two banks project trillion-dollar annual revenue for Anthropic by 2031.** JPMorgan and Wells Fargo both participated in the company’s IPO. Their price targets of $175 and $150 and their revenue estimates are analyst forecasts.

Source: https://techcrunch.com/2026/12/18/anthropic-wants-to-pace-ai-development-wall-street-is-betting-on-acceleration/

**Financial firms differ on where humans belong in AI workflows.** The Financial Times reports that Robinhood users trading with Grok can opt out of human controls. AXA’s chief argues that demand for workers could rise with AI adoption. Both items were available at headline level.

Sources: https://www.ft.com/content/19e602c3-bd41-4c7c-9541-901cce97d725, https://www.ft.com/content/c95a7bdb-4f0d-4bc4-a3bb-4d0b9cf41b2e
