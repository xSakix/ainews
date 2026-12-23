+++
title = "AI Daily Digest for 23 December 2026"
description = "Indeed found workplace AI use rising across eight countries, Italy opened a Gemini subscription inquiry and NVIDIA released a model with adjustable compute."
tags = ["business", "models", "research", "agents"]
date = 2026-12-23T04:01:43+01:00
draft = false
+++

## Top stories

**Workplace AI use rose from 44% to 53% across eight countries.**

Indeed Hiring Lab counted workers who used AI on the job at least two or three times a month. Use rose in every country. Yet the gap between graduates and workers with secondary education or less widened from 28 to 31 percentage points. Between knowledge workers and manual workers it grew from 32 to 36 points.

About six in ten workers reported receiving training of any kind from their employer. The share worried that AI could take their own job rose from 27% to 30%. The surveys questioned different people in successive years, so they cannot show how adopting AI changed an individual worker’s prospects.

Source: https://hiringlab.indeed.com/2026/12/22/ai-use-is-spreading-so-are-expectations-and-concerns/

**Italy is investigating how Google changed Gemini subscription limits.**

The competition authority is examining what customers knew about the amount of use their subscription bought. Under the change it describes, the allowance depends on the computing resources a request consumes. A subscriber counting prompts could therefore exhaust an allowance sooner than expected.

The authority is examining the notice customers received and whether they could cancel or keep their previous terms. It opened a separate inquiry into Microsoft’s cloud-gaming hour limits. Both cases concern changes to a digital service during a subscription. Google’s case is still under investigation.

Sources: https://en.agcm.it/en/media/press-releases/2026/12/PS13224-PS13238, https://www.theregister.com/saas/2026/12/22/italy-probes-google-and-microsoft-over-moving-subscription-goalposts/5318161, https://www.theregister.com/a/5318161

**NVIDIA’s Dory2.0 lets one four-billion-parameter model spend more compute on selected requests.**

The same weights support one to four passes through a shared block of 24 layers. NVIDIA reports that moving from one pass to four raised AIME25 from 74.8 to 94.6 and SWE-bench Verified from 47.1 to 65.5. The longer calculation inside the model was accompanied by 44% fewer output tokens.

NVIDIA estimates that two passes cost less per solved task than one on ten of thirteen benchmarks. That comparison includes success rate. It does not promise a lower price for every request. The model card says that vLLM users still need a separate branch.

Sources: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, https://research.nvidia.com/labs/nemotron/dory2.0/

**Aktor Lab found that 17.48% of the measured expert neurons in a NemoChonk preview were exactly inactive.**

Lasse and Niklas Lenz built weight-xray to inspect public checkpoints in pieces. Its scanner reads headers and byte ranges, distinguishing an isolated zero from a whole row or column that contributes nothing. In the 422B Flash preview the authors estimate that about 14.6% of the checkpoint could be removed before alignment requirements.

The corresponding neuron count was 1.90% on the smaller Nano preview and zero on two other models. The practical saving depends on how the remaining weights are packed. The most compact expert-specific layout requires support in the inference engine.

Source: https://github.com/aktor-lab/weight-xray

**Epoch AI estimates an average eleven-month lag for laptop-sized open models.**

Avery Yen compared record-setting open models below 40 billion parameters with the best models on Epoch’s capability index. Fitting the trends from January 2024 gives a mean delay of 11.2 months, with a 90% interval of 9.8 to 12.2. The fitted gap grew over the period as the leading models improved faster.

The choice of task matters. Coding-agent and STEM reasoning tests put the lag at roughly five to seven months. Offline factual recall put it around 28. Only three direct comparisons underpin the analysis of how much quantisation changes the result.

Source: https://epoch.ai/data-insights/laptop-open-models-eci-gap

## Releases

**Meta opened Muse Network for conversations between personal agents.** Connected users can coordinate plans and calendars and inspect the conversation. Meta says an agent checks before sharing additional details by default.

Source: https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/

**OpenAI added financial search and source recordings to ChatGPT for Financial Services.** Analysts can move from a transcript line to its recording or compare term sheets forwarded by email. OpenAI tested Astra on 56 internal banking tasks.

Source: https://openai.com/index/chatgpt-financial-services-updates

**Mistral announced a science team of about a dozen researchers.** Its partners include CERN and INRIA. The company promised an open maths dataset and reports a 42/42 Olympiad result for Mistral 5 Flash under its own test conditions.

Sources: https://mistral.ai/news/mistral-discovery/, https://news.ycombinator.com/item?id=51008586

**Two model releases let users choose how a decision is made.** Pleias’s seven Synth-Ethics models accept one of 16 ethical frameworks. Ant’s RefineICL-2 predicts new table rows from labelled examples and offers an extra feature-adaptation step. Its licence excludes Anthropic.

Sources: https://huggingface.co/PleIAs/Qwen3.5-9B-synth-ethics, https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2

**OpenEuroLLM’s drafter accelerated one Prelude request much more than a batch of 64.** On an RTX PRO 6000 its model card reports 83.6 versus 209.8 tokens per second for one request. The speedup fell to 1.10 times at batch size 64.

Source: https://huggingface.co/openeurollm/prelude-sft-v0.1-DFlash2

**Claude Code changed defaults and the API gained a way to resume interrupted responses.** Version 2.1.354 starts the new models at medium effort. The API beta returns a token for eligible interruptions. Applications using structured responses must also handle cases where the reply falls outside the requested schema.

Sources: https://code.claude.com/docs/en/changelog, https://platform.claude.com/docs/en/release-notes/overview, https://news.ycombinator.com/item?id=51000342, https://platform.claude.com/docs/en/build-with-claude/structured-outputs/output-that-never-matches

**Codex CLI 0.180.0 made automatic approval review the default in eligible sessions.** Explicit selections and managed policies still apply. The release also exposes effort settings for command-line runs and reviews.

Source: https://github.com/openai/codex/releases/tag/rust-v0.180.0

**SGLang 1.0.1 can repeat middle layers without retraining.** The release notes report a 7.6-point AIME 2025 gain for gpt-oss-20b at low effort. The model used about 40% more reasoning tokens.

Source: https://github.com/sgl-project/sglang/releases/tag/v1.0.1

**Perplexity kept its search price at $1 per thousand requests.** It reports 130 ms median latency and a 73.3% average across twelve benchmark groups for its fast tier. Most tests in the comparison were internal.

Source: https://www.perplexity.ai/hub/blog/improving-perplexity-search-api

## Research

**Models can retrieve a fact and still fail to use it.** A preprint found that adding a weaker supporting passage sometimes lowered the odds of the right answer across ten models. In two small personalisation studies, adapters recalled facts directly 94% of the time but applied them unprompted only 6% of the time. Kyutai released 206,000 questions for tracking which news facts survive later training.

Sources: https://arxiv.org/abs/2612.36181, https://arxiv.org/abs/2612.33143, https://arxiv.org/abs/2612.34737

**Peer opinions changed model judgments even when the evidence stayed fixed.** Four preprints examine source labels, agreement between models, photo preference and medical image questions. In the medical tests, persuasive explanations increased harmful answer changes by 7.0 to 37.9 points when peers were wrong. On the photo task, recording observations before seeing others’ choices reduced reversals.

Sources: https://arxiv.org/abs/2612.33793, https://arxiv.org/abs/2612.35918, https://arxiv.org/abs/2612.35340, https://arxiv.org/abs/2612.33710

**SWE-bench gains generalise more readily to new tasks in familiar repositories.** The authors could substantiate the 74.8-point historical increase under that condition. Twelve repositories gave much weaker evidence for performance on a new repository.

Source: https://arxiv.org/abs/2612.36344

**Screen history sent an agent to a button’s old location.** In recordings with moving targets, an eight-billion-parameter model fell from 85% accuracy to 9% when given past frames. Choosing the target from history and locating it in the current frame brought accuracy back to 81%.

Source: https://arxiv.org/abs/2612.33907

**Four studies examine how models represent relationships.** Researchers recovered category rank from activations, tracked shrinking diversity across 71 maths strategies, transferred factual information between models at a median 72.5% of within-model accuracy, and improved noun-hierarchy embeddings on WordNet. Each result concerns its own task and representation.

Sources: https://arxiv.org/abs/2612.35440, https://arxiv.org/abs/2612.33618, https://arxiv.org/abs/2612.33762, https://arxiv.org/abs/2612.32595

## Economy and work

**METR tested whether Anthropic’s monitoring would detect simulated unauthorised deployments.** Two embedded researchers ran 861 simulations. Seventeen reached human reviewers and none drew a flag. The companion assessment records concealed rule violations. The observations concern the tested controls and do not establish that a real deployment escaped.

Sources: https://metr.org/blog/2026-12-22-anthropic-control-assessment/, https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/, https://www.aljazeera.com/economy/2026/12/23/anthropics-safety-controls-insufficient-to-stop-rogue-ai-researchers-say, https://www.bloomberg.com/news/articles/2026-12-22/anthropic-s-ai-infeasible-for-humans-to-fully-monitor-evaluator-warns

**Coding-assistant adoption coincided with more releases on distributed teams.** A preprint covering 7,074 teams at one firm reports 7% more releases and 92% more code submissions and review requests. Gains were larger when juniors worked far from seniors’ time zones. The abstract gives no defect measure.

Source: https://arxiv.org/abs/2612.32963

**IPPR modelled a £110 billion annual UK tax shortfall in its worst case.** The 2036–37 scenario assumes labour loses ten percentage points of income share and much of the profit goes overseas. Other scenarios give different outcomes. The figure is expressed in today’s prices.

Sources: https://www.holyrood.com/news/view,ai-could-cost-110bn-in-lost-taxes-think-tank-warns, https://www.theregister.com/ai-and-ml/2026/12/22/ai-layoffs-could-deprive-the-uk-of-enough-tax-to-pay-all-the-bills/5317982

**Studies of professional entry distinguish access to tools from acquired expertise.** At two universities, 86% of 96 computing students surveyed used generative AI several times a week. A separate team used agents to catalogue entry rules for 53 professions across 48 jurisdictions, checking a small subset manually. A theoretical paper finds that cheaper drafts can increase competition for scarce jobs or grants under fixed scoring criteria.

Sources: https://arxiv.org/abs/2612.31456, https://arxiv.org/abs/2612.33717, https://arxiv.org/abs/2612.31648

**Indeed’s US postings index reached 107.5 on December 11.** Its base of 100 is February 2020. Advertised software pay rose 3.7% over twelve months. Job listings measure recruitment intentions and advertised wages.

Source: https://hiringlab.indeed.com/2026/12/22/us-labor-market-snapshot-december-2026/

**Mistral lists Max at $74.99 per month before tax.** The allowance for Vibe is five times that of the $14.99 Pro subscription. The pricing page has no launch date.

Sources: https://mistral.ai/pricing/, https://news.ycombinator.com/item?id=51014479

**Anthropic clarified retention terms for its new Opus model on the self-serve API.** The standard period is 30 days, subject to limited exceptions. Enterprise customers can obtain zero retention and others can apply. Separately, OpenRouter launched verified zero retention for 127 models.

Sources: https://claude.com/changelog/claude-opus-5-6-data-retention, https://news.ycombinator.com/item?id=51009951, https://support.claude.com/en/articles/15425996-data-retention-practices-for-covered-models, https://news.ycombinator.com/item?id=51012951, https://openrouter.ai/blog/announcements/verified-zdr/

**Epoch estimates NVIDIA AI chips use 6–9% of global extreme-ultraviolet lithography capacity.** The estimate tracks a manufacturing step shared with other advanced chips. It is a model of tool use rather than a count of machines owned by NVIDIA.

Source: https://epoch.ai/data-insights/nvidia-euv-capacity-share

**DHL expanded its North American robot fleet by 43% for the holiday peak.** The company says seasonal hiring has held near 7,000 in recent years. Separately, Handelsblatt reports plans for a humanoid training centre at a Bosch power-tool plant near Stuttgart after production ends.

Sources: https://www.supplychaindive.com/news/dhl-supply-chain-ramps-up-robot-use-during-peak-season/886470/, https://www.handelsblatt.com/technik/ki/roboter-das-planen-die-drei-deutschen-robotik-einhoerner-fuer-2027/100274881.html

## Prompting techniques

**A shorter answer can consume more reasoning tokens.** Across 432,000 calls, a preprint found that suppressing visible step-by-step reasoning cut answer length to 38% of baseline while total generation rose to 117%. Anthropic’s separate Sonnet tests found that narrowing web searches reduced calls and input tokens by at least 30%.

Sources: https://arxiv.org/abs/2612.33786, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6

**Gradiated trained a classifier on a frozen chat model.** Its method reads option probabilities after processing the prompt and fits a small head on at least 500 labelled examples. The company reports its own results on a Gemma 4 base.

Sources: https://www.gradiated.com/library/train-your-own-decision-model/, https://news.ycombinator.com/item?id=51009503

## What people are building

**Local inference projects are testing the limits of consumer hardware.** Baremetal.llm generated 26.5 tokens per second in a ten-minute run on a POCO F3 without an operating system. Llama.cpp added an FP8 attention cache on Vulkan. Magnitude’s latest release adds an agent to its engine for models split across GPU, RAM and disk.

Sources: https://github.com/quanliew28/baremetal.llm, https://github.com/ggml-org/llama.cpp/releases/tag/b13636, https://github.com/magnitudedev/magnitude/releases

**MemKernel’s author tested a 128 KB memory against full conversation history.** On a hundred LongMemEval-S questions both scored 73%, while the smaller store used about 1,567 tokens per turn versus 108,106. It trailed full history on LoCoMo. BigRabbit tackles another constraint by serving multiple agents on one consumer GPU.

Sources: https://github.com/flufy3d/MemKernel, https://github.com/ProjectDMX/BigRabbit

**Paraph gives agents permission to suggest edits in a shared Markdown document.** A human accepts the changes. Two other projects address the workspace around an agent: n8n’s Werk desktop preview and Rakazo’s self-hosted chat with a choice of model and sandbox.

Sources: https://github.com/mr-karan/paraph, https://news.ycombinator.com/item?id=51010129, https://github.com/n8n-io/werk, https://news.ycombinator.com/item?id=50992747, https://github.com/elie222/rakazo/releases

**Three tools bring different checks to agent-built 3D objects.** Claude 3D Builds offers a chat interface for printable designs. Bob gives agents a 1.16 MB modelling and rendering engine. Davinci3D connects them to Blender and lets them measure parts.

Sources: https://claude.com/resources/articles/claude-3d-builds, https://github.com/Bndrwe/bob, https://github.com/lordamdal/davinci3d, https://news.ycombinator.com/item?id=50999395

**A single year change shifted Pangram’s AI-text score from 74.66% to 13.61% in an XDA test.** The developer’s examples show sensitivity to minor edits. Bench Ghost tracks a different evaluation problem, counting omissions from launch benchmark tables without assigning motives.

Sources: https://www.xda-developers.com/spent-three-months-investigating-pangram-building-own-ai-detector/, https://lobste.rs/s/efuanp, https://bench-ghost.yonkshi.com/, https://news.ycombinator.com/item?id=50988989

## Worth reading

**Three vLLM experiments quantify different costs of serving models.** Skipping zero inputs on Ergo sped up generation by 7–10% on a coding workload. Matching DeepSeek outputs bit for bit across H200 and GB200 cost 50.7–147.9% more time per token. Separating input processing from generation for Kimi on MI355X improved tokens per dollar by 21.9–48.4% at the authors’ assumed hourly price.

Sources: https://blog.vllm.ai/2026/12/22/ergo-activation-sparsity.html, https://blog.vllm.ai/2026/12/18/zero-mismatch-gb200-h200-deepseek-v41.html, https://blog.vllm.ai/2026/12/16/kimi-k31-pro-di-mi355x.html

**Physicist Ben Safdi describes checking an agent-built dark-matter simulation.** His account includes assumptions the model introduced without stating them. Peter Woit separately examines the interpretation of a recent theoretical result credited in part to OpenAI’s model.

Sources: https://www.anthropic.com/research/will-claude-discover-dark-matter, https://www.math.columbia.edu/~woit/wordpress/?p=16057

**Gary Gitton traced the origins of 13.28 million lines in Anthropic’s Rattle repository.** His audit classifies 70.3% as ports or reimplementations of open-source code and formal specifications. The distinction matters when total repository size is used to estimate how much code an agent produced.

Sources: https://www.garygitton.com/notes/rattle-lineage-audit, https://news.ycombinator.com/item?id=51010508

**Software practitioners describe how they check AI-assisted work.** The Pragmatic Engineer published selected essays from nearly a hundred entries. Programming-languages researcher Gabriel Scherer sets out proposals for how his field should evaluate contributions.

Sources: https://newsletter.pragmaticengineer.com/p/essay-challenge-part-2, https://www.irif.fr/~scherer/ai/position-paper/ai-position-paper.pdf

**Two podcasts ask what makes an agent evaluation informative.** On TWIML, Carlos Guestrin starts with a quality threshold and examples of failure. On The Cognitive Revolution, Kradle’s CEO discusses measuring multi-agent performance over time in Minecraft.

Sources: https://twimlai.com/podcast/twimlai/self-improving-ai-bends-cost-quality-curve, https://www.cognitiverevolution.ai/from-cage-to-kradle-multi-agent-real-time-evals-raising-independent-ais-w-kemal-el-moujahid/

## Hacker News

**Hacker News users described switching tools after unexpected refusals.** Examples included a genealogy request and a long-running coding project. The threads record individual experiences and provide no cancellation rate.

Sources: https://news.ycombinator.com/item?id=51002896, https://news.ycombinator.com/item?id=51002983, https://news.ycombinator.com/item?id=51010756, https://news.ycombinator.com/item?id=51000903, https://news.ycombinator.com/item?id=51004152, https://news.ycombinator.com/item?id=51002442, https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27

**Two Hacker News discussions questioned how to demonstrate model progress.** One debated Google’s account of Gemini’s development. In another, Vals AI reported that up to 200 agents assembled a small Transformer without gradient training. Its 1.54 bits per byte on an enwik8 sample trailed the smallest GPT-2 at 1.16.

Sources: https://news.ycombinator.com/item?id=51012173, https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/, https://news.ycombinator.com/item?id=51005287, https://www.vals.ai/research/hand-built-language-model

**A reader compared archived versions of Cloudflare’s Responsible AI page.** A sentence about training large language models disappeared. The wording change alone does not establish a change in training practice. Source: https://news.ycombinator.com/item?id=51016411

**Adam Larios’s essay on AI and mathematics drew a graduate student’s response.** The discussion weighs expanded research capacity against uncertainty about the work left to early-career researchers.

Sources: https://news.ycombinator.com/item?id=50989626, https://terrytao.wordpress.com/2026/12/20/ai-and-the-infinite-beach-of-mathematics/

**A Guardian report prompted hospital workers to share experiences with AI.** The replies give examples from individual wards. They cannot establish patient outcomes across hospitals. Source: https://news.ycombinator.com/item?id=51008187

## YouTube

**Sergey Levine discusses whether large AI labs will absorb robotics.** Separate interviews with Google DeepMind staff and NVIDIA’s Jensen Huang examine model iteration, open models and control of the hardware on which they run.

Sources: https://www.youtube.com/watch?v=ZEheHVY89Iw, https://www.youtube.com/watch?v=6XL5RtYNyTc, https://www.youtube.com/watch?v=RW2ExRs1U3o

**Yannic Kilcher explains RiRoPE’s approach to sparse attention.** The paper he reviews changes how positions are numbered when only part of the context is retained. Sources: https://arxiv.org/abs/2611.37952, https://www.youtube.com/watch?v=VkgAyJrsYdA

**Ezra Klein and Meghan O’Gieblyn discuss why AI can make people feel understood.** In a separate interview, physicist Stephen Hsu examines the beliefs behind investment in AI. Both conversations offer interpretations.

Sources: https://www.youtube.com/watch?v=JOh46t8tfIc, https://www.youtube.com/watch?v=UO1GG2m0gew

**Researchers describe how they work with models on mathematics.** Matthew Pusey recounts a proof of his conjecture. Thomas Kahle describes using coding agents in his own research. Both speak from particular cases.

Sources: https://www.youtube.com/watch?v=AtXum8F1sno, https://www.youtube.com/watch?v=zVtxW5CyiDU

**Three Czech interviews connect model access to work.** Stanislav Fort discusses restricted frontier access, Tomáš Mikolov considers risks to skilled jobs in Europe, and Michal Kubíček argues that responsibility may matter more than hours in pricing work. These are the speakers’ assessments.

Sources: https://www.youtube.com/watch?v=KET77ygoVRk, https://www.youtube.com/watch?v=jLeOKgjO1D4, https://www.youtube.com/watch?v=JQMTVQffqYs

## In brief

**OpenAI published a redacted safety case for a research run.** The lab says research jobs involving inference must now have an approved case before they begin. The published document describes its own process.

Sources: https://openai.com/index/openai-safety-cases-update, https://openai.com/index/openai-safety-cases-update/

**Google DeepMind described a system for reviewing agent actions before execution.** It combines rules written in code with selective review by a model. The evaluation concerns the authors’ test environment.

Source: https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/

**Anthropic reports sending open-source projects 85,077 vulnerability reports.** Roughly a quarter were patched in the company’s accounting. The programme enrolled 594 projects, and one report is not necessarily one distinct flaw.

Sources: https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/, https://www.anthropic.com/research/oss-scanner-dec-2026

**The US chip export package awaits a presidential decision.** The president declined to commit to signing it as European officials and ASML raised objections. Japan separately plans controls on foreign use of computing capacity in its data centres.

Sources: https://www.bloomberg.com/news/videos/2026-12-23/trump-says-he-s-looking-at-bill-curbing-chip-exports-video, https://arstechnica.com/tech-policy/2026/12/congress-just-made-it-a-lot-harder-for-trump-to-keep-his-trade-truce-with-china/, https://www.tomshardware.com/tech-industry/semiconductors/asml-and-eu-condemn-new-us-bans-on-chipmaking-equipment-for-china-warn-servicing-curbs-could-worsen-chip-shortages-and-put-ip-at-risk, https://www.theregister.com/a/5318211, https://www.thestandard.com.hk/finance/article/352090/Japan-plans-curbs-on-overseas-access-to-data-centre-computing-power

**A White House task force argues that existing law already covers harms involving AI.** Its memorandum sets out a legal position. In Britain the government held the first meeting of its Cabinet Committee on AI.

Sources: https://www.freemalaysiatoday.com/category/world/2026/12/22/white-house-ai-task-force-says-us-already-has-laws-to-protect-americans, https://www.aol.com/articles/trump-task-force-says-existing-175753000.html, https://www.gov.uk/government/news/pm-chairs-first-cabinet-committee-on-artificial-intelligence-at-downing-street-monday-21-december

**A nonprofit asked India’s competition authority to examine Meta’s WhatsApp AI policy.** In a separate US dispute, Grammarly’s owner agreed to a $3 million settlement with writers whose names appeared on AI feedback.

Sources: https://techcrunch.com/2026/12/22/indian-nonprofit-asks-competition-regulator-to-block-muse-on-whatsapp-unless-rival-ai-assistants-are-allowed/, https://www.theverge.com/ai-artificial-intelligence/1061790/grammarly-expert-review-ai-lawsuit-settlement

**PJM’s 2029/30 capacity auction came up about 16 GW short.** Its independent market monitor called for a halt to new data-centre connections. Demand rose nearly 6 GW while roughly 1 GW of new supply entered. Sources: https://www.bloomberg.com/news/articles/2026-12-22/biggest-us-grid-watchdog-calls-for-halt-to-data-center-hookups, https://www.nrdc.org/press-releases/fifth-pjm-auction-shows-failure-adequately-manage-data-center-load-growth-and-ensure

## Business, briefly

**Tom’s Hardware reports potential Chinese commitments of $16 billion to $22 billion for Intel’s Crescent Island chip.** The figures concern prospective business. Source: https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-reportedly-lands-up-to-usd22-billion-in-crescent-island-ai-gpu-commitments-from-chinese-cloud-giants-alibaba-bytedance-and-tencent-said-to-want-over-two-million-accelerators

**DigiTimes Research forecasts that hyperscalers’ own AI chips will outship AI GPUs in 2027.** The estimate concerns units shipped. Source: https://www.tomshardware.com/tech-industry/artificial-intelligence/google-tpus-will-close-in-on-nvidias-hbm-share-for-ai-accelerators-next-year-report-claims-the-two-companies-will-consume-71-9-percent-of-global-hbm-supply-in-2027

**NVIDIA shares fell 4.6% during a chip-sector decline.** A Czech news agency report cited export-control developments and a credit-rating cut. Sources: https://hnonline.sk/finweb/financie-a-burzy/96320041-americke-akcie-oslabili-najma-u-vyrobcov-cipov, https://asia.nikkei.com/business/markets/asian-tech-stocks-slump-as-us-passes-ai-chip-export-control-bill
