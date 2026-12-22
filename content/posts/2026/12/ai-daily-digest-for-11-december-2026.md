+++
title = "AI Daily Digest for 11 December 2026"
description = "Adobe expects flat creative subscriptions after a year of growth. Google launches two transcription models and Ai2 previews the next Olmo."
tags = ["business", "models", "agents", "research"]
date = 2026-12-11T04:05:55+01:00
draft = false
+++

## Top stories

**Adobe expects growth in creative subscriptions to stall.**

Subscriptions to Adobe’s Creativity products, which include Photoshop and Premiere Pro, brought in $11.89 billion in fiscal 2026, up 9%. On Thursday’s earnings call, management said it expected roughly the same revenue in fiscal 2027. The latest quarter still showed 6% growth.

The company now reaches 140 million monthly users of its free offerings, a rise of 70%. How many will pay for an upgrade remains an open question. Adobe said revenue from AI-powered offerings had more than tripled to over $450 million. Running those features also costs money. Management expects higher cloud and inference costs to take about a percentage point off gross margin.

Sources: https://www.sec.gov/Archives/edgar/data/0000796343/000079634326000177/adbeex991q426.htm, https://www.fool.com/earnings/call-transcripts/2026/12/10/adobe-adbe-q4-2026-earnings-call-transcript/

**Anthropic’s interviewees saw more economic gains for themselves than for others.**

Anthropic interviewed 490,074 people in October. Among those who described the effect of AI on their own economic circumstances, 76% said it had helped them. When participants spoke about someone else, more than four in five anecdotes described a loss.

Those percentages count different things. One person can describe several acquaintances, and a striking setback may be easier to recall than an uneventful workday. People in arts, design and media were twice as likely as others to report personal harm. Participation was voluntary. The published figures cannot establish how many workers in the wider population gained or lost income.

Source: https://institute.anthropic.com/your-thoughts-on-ai

**Google releases separate transcription models for calls and recordings.**

Gemini Transcribe Live 1 handles speech as it arrives in 88 languages. Google tuned it for the 8 kHz audio common on telephone lines. The other model, Gemini Transcribe 1, accepts recordings up to eight hours long in 93 languages and returns a timestamp for each word.

Both models accept up to 1,000 terms, so a customer service team can supply product names that callers are likely to mention. Google cites word error rates of 2.6% for streaming and 2.2% for recorded audio on Artificial Analysis. The two tests cover different conditions. The announcement leaves pricing and rate limits unspecified.

Source: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/

**Ai2 trained its next Olmo on 14 trillion tokens in 17.8 days.**

The Allen Institute for AI used 3,072 Google Cloud TPU v4 chips to pretrain a model with 72.6 billion parameters. For each token, it activates 4.1 billion of them. Only every eighth layer attends to the entire sequence using conventional full attention.

Ai2 says preliminary scores match or beat Olmo 3 32B on roughly 70% less training compute. It provided little benchmark detail, and post-training had just begun. Researchers working on noncommercial projects can request early checkpoints. Ai2 plans to publish the weights, code and training data in early 2027, when other teams will be able to examine the comparison.

Sources: https://allenai.org/blog/google-cloud-neurips, https://huggingface.co/blog/allenai/google-cloud-neurips

**DiffCI sent 58% of changes back to the full test suite.**

A coding agent can run a test for the function it edited and miss a failure in a package that calls it. DiffCI Core reads the change, dependency graph and continuous integration configuration to suggest which tests to run before pushing code. It can also recommend running everything.

In its developers’ replay, the narrower runs selected 2.2% of test files and cut testing time by 93%. None of the changes in that subset contained a failing test, so the timing cannot establish how reliably the selection catches regressions. In a separate check on the developers’ own project, one of 142 decisions to skip tests missed a failure. The open-source tool gives advice, leaving the final decision to the project.

Source: https://github.com/DiffCI/core

**Epoch estimates that each gigabyte of cache holds 2.3 times as many tokens each year.**

Jason Li examined configuration files for 79 open-weight models released since July 2023. He calculated how much memory each layer needs to retain information about earlier tokens. The annual improvement in tokens per gigabyte fell between 1.9 and 2.7 times in Epoch’s 90% bootstrap interval.

The calculation assumes an eight-bit cache. A server also needs memory for model weights and temporary calculations, and models differ in their number of layers. A buyer cannot multiply the usable context of a particular machine by 2.3 each year. The estimate describes one component of the cost of keeping a long conversation available.

Source: https://epoch.ai/data-insights/context-cache-efficiency-open-models

## Releases

**Zyphra tests a model that drafts and checks code in one pass.**

ZAYA1.5-8B-Diffusion accepted 2.2 of seven draft tokens per pass. On Zyphra’s 478 prompts the reported FP8 decoding speedup fell from 2.1 times to 1.4 times at 128 simultaneous requests. The Apache 2.0 weights are public and a full report is pending.

Sources: https://www.zyphra.com/our-work/zaya1.5-8b-diffusion, https://news.ycombinator.com/item?id=50843159

**Qwen releases weights for generating vector graphics.**

Qwen-SVG targets drawings described in SVG code. Hacker News users compared its output with general-purpose Qwen models, drawing on individual examples without a controlled comparison.

Sources: https://news.ycombinator.com/item?id=50837516, https://github.com/QwenLM/Qwen-SVG

**Two speech projects release weights for local use.**

Meituan’s MIT-licensed LongCat-AudioDiT2 models generate Chinese and English speech at 24 kHz. QVAC’s Apache-licensed TranscribePsy2 recognises 25 European languages with 627 million parameters or eight with 254 million.

Sources: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B, https://huggingface.co/blog/qvac/transcribepsy2

**NVIDIA lists 72 datasets behind seven Nemotron models.**

The catalogue covers pretraining and the later stages that shape responses. NVIDIA attributes 9.1 trillion tokens of the Ultra training mix to Nemotron-CC, out of roughly 20 trillion overall.

Source: https://huggingface.co/blog/nvidia/open-data-behind-nemotron-models

**Claude Code resumes interrupted workflows and Codex adds plugin search.**

Claude Code 2.1.345 can restart a workflow without repeating completed agent tasks. Codex 0.177.0 lets cloud users search installed plugins and move between conversations and tasks.

Sources: https://github.com/anthropics/claude-code/releases, https://github.com/openai/codex/releases

**llama.cpp adds DSpark support.**

Build b13145 also changes how DeepSeek41 processes prompts. The release notes describe an optimisation without establishing a speedup for every device.

Source: https://github.com/ggml-org/llama.cpp/releases

## Research

**Two studies find that tests can overstate how much a model forgot.**

An agent recovered invented facts from 10 of 13 edited checkpoints of small models. On TOFU, a different team found that a model failed when all 20 authors were checked yet passed for 189 of 190 possible pairs. Both experiments concern controlled datasets.

Sources: https://arxiv.org/abs/2612.15395, https://arxiv.org/abs/2612.14433

**A model can encode a conclusion and still choose a different answer.**

In ToMA, models sometimes inferred another person’s beliefs correctly and then acted inconsistently. On Corr2Cause, a classifier reached 91.2% balanced accuracy from Llama’s internal state while the model answered no every time. The classifier itself learned from 4,000 examples.

Sources: https://arxiv.org/abs/2612.14374, https://arxiv.org/abs/2612.13667

**Language models resemble people on numbers and diverge in a word game.**

Pythia-12B reproduced patterns in number frequency from its training corpus. In As One, pairs of models usually converged on a word in two or three rounds, compared with about eight for people. Neither result establishes a shared mental process.

Sources: https://arxiv.org/abs/2612.13889, https://arxiv.org/abs/2612.15785

**Changing the language changes what an evaluator can observe.**

One preprint finds that reasoning in Thai and Telugu takes fewer tokens than simple token counts predict. Another reports that a monitor flagged 85–89% of harmful English requests and 45–60% in Kinyarwanda. Across 17 models, a separate study found that more compute predicted accuracy more reliably than honesty.

Sources: https://arxiv.org/abs/2612.13913, https://arxiv.org/abs/2612.15628, https://arxiv.org/abs/2612.15899

**Two engineering teams report gains under narrow test conditions.**

Up to 20 agents built a molecular simulation engine in 49 hours. It ran 3.8 to 4.4 times as fast as OpenMM on selected proteins, after two earlier versions had passed inadequate tests. Separately, Strata ran a 188 GB model at 30 tokens per second on one 128 GB machine by fetching some experts from storage.

Sources: https://arxiv.org/abs/2612.15283, https://arxiv.org/abs/2612.15161

**Researchers test what agents retain across repeated steps.**

Tools that redesigned search agents produced uneven gains over generations. LiTe cut internal reasoning steps by 30% on average, while CarryKV tested whether retaining cached states preserved who did what in 120 pairs of synthetic conversations.

Sources: https://arxiv.org/abs/2612.14010, https://arxiv.org/abs/2612.12902, https://arxiv.org/abs/2612.15230, https://arxiv.org/abs/2612.12575, https://arxiv.org/abs/2612.12618

**Robot studies separate predicting movement from performing it.**

In one continual-learning experiment, action errors rose as much as 35-fold while a decoder reading predicted futures deteriorated at most 2.1-fold. EDIT separately changed a robot’s control policy during operation to compensate for degraded sensors or actuators.

Sources: https://arxiv.org/abs/2612.13298, https://arxiv.org/abs/2612.14417, https://arxiv.org/abs/2612.13645

**A second pass through 22 layers matched a larger expansion.**

In a 700-billion-parameter model, looping added 0.74% more parameters. On three agent benchmarks it matched a design that added 38%. The comparison covers those tasks and does not establish equal running costs.

Source: https://arxiv.org/abs/2612.13385

**Analysis agents reported patterns in 18 of 28 datasets that contained none.**

A statistics prompt and a running register of hypotheses each eliminated false discoveries in 28 trials. The register recovered 55.6% of planted signals against 13.9% for the prompt. Researchers used synthetic databases throughout.

Source: https://arxiv.org/abs/2612.15333

**Three studies examine what benchmark scores capture.**

Nine vision models preferred Western depictions in 85% of comparisons even with matched perspective. A review of 5,152 interface tasks found little need to remember pixels. On AfroBench, combining several confidence signals cut prediction error on the Brier scale by 60.3–92.2% against self-assessment alone.

Sources: https://arxiv.org/abs/2612.15029, https://arxiv.org/abs/2612.16433, https://arxiv.org/abs/2612.12449

**OpenAI tests reconstruction of molecular structures.**

On three standard specimens GPT-6.2 Astra came within 0.1 angstrom of deposited resolutions, according to OpenAI. The company developed the 100-task benchmark with Ligo Biosciences and tested its own model.

Source: https://openai.com/index/reconstructing-molecular-structures-with-ai/

## Economy and work

**Anthropic economists model how AI might speed up research.**

The authors estimate that AI could already be doubling the rate of capability gains inside Anthropic. Their projections to 2028 depend on how quickly research tasks become automated and how much the remaining work slows progress.

Source: https://www.anthropic.com/research/acceleration-in-ai-capabilities

**Spotify cuts about 400 jobs as revenue rises.**

Fortune reports that the cuts affect 5% of employees, with another 250 jobs potentially affected in 2027. Quarterly revenue rose 16% to €4.97 billion. The executives’ memo gave no explicit link between the layoffs and AI.

Source: https://fortune.com/2026/12/10/spotify-is-laying-off-5-of-its-staff-and-another-250-jobs-could-go-in-2027-as-its-co-ceos-confront-the-industrys-biggest-shift-since-piracy/

**Nscale puts a West Virginia project on hold.**

Reports attribute the pause at the planned Anthropic data centre to financing difficulties. TechCrunch says construction could remain suspended into 2027 and the board is considering a sale. A sale remains undecided.

Sources: https://hnonline.sk/finweb/zahranicna-ekonomika/96317953-britska-firma-nscale-pozastavuje-vystavbu-datoveho-centra-pre-anthropic-dovodom-su-problemy-s-financovanim, https://techcrunch.com/2026/12/10/nscales-anthropic-data-center-on-hold-as-nvidias-austerity-bites/

**Broadcom reports $22.3 billion in quarterly AI chip revenue.**

Sales rose 245% from a year earlier, according to the company. Its forecast of $125 billion for the next fiscal year covers AI products and depends on future orders.

Source: https://www.theregister.com/systems/2026/12/10/broadcom-thinks-ai-labs-cant-afford-to-run-gpus-because-custom-chips-are-more-efficient/5315779

**NVIDIA discloses weaknesses in financial controls.**

The company’s 9 December filing also describes a grand jury subpoena concerning Megaspeed. A request for records establishes an investigation and leaves its outcome open.

Source: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm

## What people are building

**Two memory tools take different approaches to old sessions.**

Cocomem searches raw logs from five coding tools through SQLite. Hindsight 1.3.2 extracts facts and combines semantic, keyword, graph and time searches, adding support for Pydantic AI 2.x.

Sources: https://github.com/cocoindex-io/cocomem, https://github.com/hindsightai/hindsight

**RuleCheck tests instructions while context-mode limits tool output.**

RuleCheck compares Claude Code runs with and without project rules. Context-mode keeps full results in a local search index so an agent can retrieve smaller passages.

Sources: https://github.com/moelsaka01/rulecheck, https://github.com/mksglu/context-mode

**Desktop assistants add local model options.**

Locally Uncensored 3.1.6 adds Qwen4-35B-A3B to its desktop application. KrewBot on macOS stores memory in Markdown and can draft email across several providers.

Sources: https://github.com/PurpleDoubleD/locally-uncensored, https://github.com/krewbot-organization/LocalMuse

**Archify draws systems and a2a-gateway connects agents.**

Archify 3.3.5 validates structured data before producing a standalone HTML diagram. The Rust gateway handles discovery and separate usage limits for clients of Agent2Agent 1.0.

Sources: https://github.com/tt-a1i/archify, https://github.com/csa7mdm/a2a-gateway

**Two Rust projects bring agents into editors and terminals.**

GoshCoder can delegate to other installed coding agents. Romacs 0.1.0 keeps editor buffers in Rust and moves demanding Lisp work to separate workers.

Sources: https://github.com/goshitsarch-eng/GoshCoder, https://thanosapollo.org/posts/romacs-intro/

**Dotdot gives an old Echo Dot a new role.** A second-generation unit can act as a voice terminal connected to a Linux computer running a local voice system or ChatGPT voice mode. Source: https://github.com/buddyh/dotdot

## Worth reading

**A developer found instructions for agents hidden on GitLab issue pages.**

Mubelotix traced the text to GitLab 19.2 and found it on several independently hosted sites. GitLab acknowledged that the wording promoting its command-line tool was too strong and proposed a revision.

Sources: https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/, https://news.ycombinator.com/item?id=50843712

**Two Rubin benchmarks measure different kinds of speed.**

Meta and NVIDIA report that software improvements doubled training throughput on the older platform before new hardware doubled it again. A separate vLLM test reports up to 8.08 times the throughput per GPU for serving a 2.78-trillion-parameter model on agent traces.

Sources: https://pytorch.org/blog/meta-and-nvidia-accelerate-a-muse-spark-open-pretraining-workload-4x-on-vera-rubin-nvl72-with-torchtitan/, https://vllm.ai/blog/2026-12-10-kimi-k31-pro-vera-rubin

**Researchers publish individual runs behind safety scores.**

Hugging Face and EvalEval released 16 of 19 benchmarks from an EU study. An automated experiment raised detection F1 from 0.6 to 63.2 with smaller gains on unfamiliar tasks. Latent Space separately tested three models on 1,135 tool calls.

Sources: https://huggingface.co/blog/evaleval-eu-ai-office, https://www.lesswrong.com/posts/StkNQJqrpQjzswHE2/automated-monitor-researcher-1, https://latent.space/p/decision-models-security/

**An essay asks what synthetic experiments leave out.** The authors compare roughly 13 properties of natural data, including locality and composition, with the patterns that artificial examples preserve. Source: https://www.lesswrong.com/posts/BXLhEvq9cnQQLCN3M/interpretability-needs-a-model-of-natural-data-structure

**Eugene Spafford traces newly reported flaws to old software decisions.**

The Purdue professor argues that AI-assisted reviews expose decades of deferred repairs. Readers debate how maintainers can absorb the extra reports.

Sources: https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf, https://news.ycombinator.com/item?id=50842801

**An iOS developer asks what an agent needs from an app.** Sam Henri Gold draws on work with App Intents at The New York Times in 2024 to examine what a proposed redesign would require from developers. Source: https://samhenri.gold/blog/20261209-rebuild-what-exactly/

**Cloudflare publishes its code review process.** Scripts divide and reassemble the work. Read-only reviewers inspect each unit twice before a separate pass follows issues across files. Sources: https://blog.cloudflare.com/new-security-audit-skill/, https://github.com/cloudflare/security-audit-skill

## Hacker News

**Developers disagree on how to measure productivity.**

One consultancy reports more than ten times its previous output. A second discussion asks whether automated tests can replace parts of pull request review. The examples come from individual teams.

Sources: https://news.ycombinator.com/item?id=50835699, https://news.ycombinator.com/item?id=50780860

**Readers examine the proposed US SAFE AI Act.** The House proposal would require notice and testing before deployment and create new liability for developers. The discussion concerns proposed legislation. Sources: https://news.ycombinator.com/item?id=50833479, https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf

**A Google engineer explains his resignation.** After 14 years at Google, Jeff Klingner cites concerns about military uses of AI and systems that improve themselves. His account describes his reasons for leaving. Sources: https://news.ycombinator.com/item?id=50839045, https://whyileftgoogle.ai/

**Open Executive offers hosting for $100 a month.** Readers question which management decisions a company should delegate to an agent. The project also makes its code available. Sources: https://news.ycombinator.com/item?id=50780803, https://openexecutive.ai

## YouTube

**AI Engineer hosts two sessions on reviewing code.**

Google DeepMind’s Philipp Schmid builds a pull request reviewer with separate credentials. Sonar’s Andrew Finch discusses checks after deployment. The session descriptions give no comparative defect rates.

Sources: https://www.youtube.com/watch?v=8y9S9nh60zQ, https://www.youtube.com/watch?v=c3Zw3I_aowU

**Two founders discuss how agents change software work.**

On Latent Space, Lovable’s Fabian Hedin explains how his team chooses among parallel attempts. On No Priors, Cognition’s Scott Wu gives his outlook for engineering jobs. Both describe their own industry.

Sources: https://www.youtube.com/watch?v=BSh9_j5MtOA, https://www.youtube.com/watch?v=NDv2pe5dN9w

**Stanford pairs learning techniques with copyright questions.**

In two CS193T lectures, Cynthia Bailey examines how students can use AI to practise difficult skills and how US copyright law applies to training material.

Sources: https://www.youtube.com/watch?v=RMt6D0oxBDg, https://www.youtube.com/watch?v=QCv-HMzsJ9U

**Oxford researchers report more errors in friendly chatbots.** An Oxford Internet Institute clip describes 400,000 responses and up to 30% more mistakes. The short description gives too little detail to verify the maximum independently. Source: https://www.youtube.com/watch?v=4LXsmDZpUjQ

**A German video examines the shift to new encryption standards.** On c’t 3003, Malte Kirchner examines a joint call to accelerate the transition. The description leaves a claim about RSA unresolved. Source: https://www.youtube.com/watch?v=eOL8i1YAMoM

## In brief

**Anthropic revises its risk assessment as UK researchers publish draft guidance.**

Anthropic now rates the risk from automated AI research as uncertain and the risk of catastrophic misalignment as low. It attributes the change to increased capabilities. The UK AI Security Institute issued three proposals for discussion.

Sources: https://www.anthropic.com/news/risk-report-updates, https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices

**TensorFlow moves into maintenance with version 2.22.** The Register reports that Google plans critical fixes and dependency updates, with no announced end date for support. Source: https://www.theregister.com/ai-and-ml/2026/12/10/pour-one-out-for-tensorflow-as-google-stops-working-on-its-groundbreaking-ml-library/5315937

**Data centre proposals face local planning and grid decisions.**

Tom’s Hardware reports a 7–2 zoning vote for a proposed 6 GW Arizona site. Data Center Dynamics reports 75.8 GW in Britain’s connection queue and 1.7 GW under construction. Those figures come from headline summaries and refer to different stages.

Sources: https://www.tomshardware.com/tech-industry/data-centers/spacex-wins-vote-for-controversial-usd50-billion-6-gigawatt-colossus-3-ai-data-center-in-arizona-despite-huge-public-opposition-residents-boo-approval-after-nearly-10-hour-hearing-which-saw-concerns-raised-over-water-power-and-wildlife, https://www.datacenterdynamics.com/en/news/ofgem-uk-data-center-queue-totals-758gw-with-only-17gw-under-construction/

## What to watch

Ai2 plans to release the next Olmo’s weights, data and code in early 2027.
