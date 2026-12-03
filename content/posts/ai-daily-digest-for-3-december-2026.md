+++
title = "AI Daily Digest for 3 December 2026"
description = "ServiceNow says AI let it avoid 9,500 hires, Google released Gemini 4 Live, and Ai2 opened the weights and training recipe for MolmoWeb 2."
tags = ["models", "business", "research", "agents"]
date = 2026-12-03T03:58:32+01:00
draft = false
+++

## Top stories

**ServiceNow says AI let it avoid adding about 9,500 employees in 2026.** CEO Bill McDermott said the company would normally have hired about 6,000 people and added another 3,500 through acquisitions. Instead, headcount stayed roughly flat while revenue kept growing at the prior year's rate. He also put the value of internal AI use at about $1 billion and said agents now handle nine in ten customer- and employee-service cases.

The 9,500 is a counterfactual from the company, not an observed reduction. McDermott said ServiceNow did not need layoffs because of AI, while reports describe cuts in July and November across the United States, Britain, India and Israel. ServiceNow has not disclosed how many jobs those rounds removed; its filing recorded $167 million in severance and related costs in the first nine months of 2026.

Source: https://www.peoplematters.in/news/ai-and-emerging-tech/servicenow-ceo-bill-mcdermott-says-ai-helped-company-avoid-adding-9500-employees-in-2026-53683

**The jobs that face the most AI exposure advertise the least training.** Indeed Hiring Lab found that 3.9 percent of US postings in highly exposed occupations mentioned on-the-job training by mid-2026. The rate was 7.5 percent for medium-exposure roles and 10.1 percent for low-exposure roles. Software development, data and IT postings sat near 1 percent.

Across all jobs, the share that advertised training rose from about 3.2 percent in 2018 to 8.0 percent. The World Economic Forum's survey of more than 1,500 employers expects 14 of every 100 workers to miss the upskilling that they need by 2032, up from 11. The posting measure captures what employers advertise, not what training workers receive.

Source: https://hiringlab.indeed.com/2026/12/02/world-economic-forum-future-of-jobs/

**Google released Gemini 4 Live and Live Translate for real-time audio.** Google says Gemini 4 Live reaches its first audio in 0.39 seconds, more than three times faster than Gemini 3.8 Live, and raises its Tau Voice v2 score from 65.1 to 79.6 percent. Live Translate covers more than 70 languages and cuts the initial wait from more than three seconds to under two in Google's 1,500-segment test.

Both models reach the Gemini app, Search Live and a preview in the Live API and AI Studio. Google offers more than 2,000 preset voices; custom voice replication is restricted to Tier 3 API projects with verbal consent checks. The API costs the same as the previous Live models. Every speed and quality figure comes from Google's own evaluation.

Source: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/

**Ai2 released MolmoWeb 2, an open family of visual web agents trained with reinforcement learning.** The 4B, 9B and 27B models ship with Apache-licensed weights, training data, code and an evaluation harness. The 27B model perfectly completed 46.0 percent of Odysseys tasks in Ai2's test, against a reported 44.5 percent for Claude Opus 4.6, and reached 75.3 percent on Online-Mind2Web after reinforcement learning.

About 4,000 refusal examples raised the refusal rate on WebTailBench-Refusals from 61.9 to 95.5 percent. The agents operate through browser actions and were trained on live websites after two supervised stages. Ai2 warns that the comparisons use different evaluation setups, the agents handle only single-turn tasks, and errors compound on long jobs. They should run without credentials inside a sandbox.

Source: https://huggingface.co/blog/allenai/molmoweb2

**Warpspec cut a 4-hour-40-minute TLA+ model check to 3.65 seconds on an RTX 5090.** Praveen Perera's open-source checker compiles a TLA+ specification into a fixed-size, bit-packed Rust state machine, then explores states on a GPU or every CPU core. PaxosCommit with three resource managers ran 4,600 times faster than TLC on Perera's machine; 24 CPU threads took 74.9 seconds.

Warpspec matched TLC's state counts and search depth on every model that both finished. It compiled 152 of 191 configurations in the public TLA+ examples and refused the unsupported 39. GPU mode checks safety properties only, unsupported language features remain, and the state set must fit in VRAM because there is no disk spill. The speed figures are the author's measurements on his hardware.

Source: https://praveenperera.com/blog/tla-model-checking-4600x-faster-on-a-gpu/

**Amber Eye won 90 of 100 Slay the Spire runs after learning through self-play.** An anonymous hobbyist trained the transformer and Gumbel AlphaZero search system from scratch for about one month on one desktop GPU. It played 13.8 million training games, then controlled the real game client for the 100-game sample and produced a 19-win streak.

The evaluation allowed about 262,000 searched positions per move, which took 30 to 60 minutes per game. The author says the engine often wastes health and potions, miscalibrates early value estimates by more than ten points and covers only one character. The 100 runs used an idealised random-number setup rather than the game's fixed seeds.

Source: https://8e9f.github.io/amber_eye/

## Releases

**Recursive released Flint 1.1, a 39.8B coding-agent model with about 2.5B active parameters.** The Apache-licensed model has a 262,144-token context and an Unsloth GGUF for local use. Recursive reports 76.6 percent on SWE-bench Verified and says NVFP4 quantisation reduced its six-harness score from 92.0 to 90.8 percent. The card supplies no paper, and its SWE-bench Pro v2 result could not be independently verified.

Source: https://huggingface.co/RecursiveSI/flint-v1.1

**Lumine Research released a roughly 10B game agent that plays from pixels with a keyboard and mouse.** Lumine 2 is based on Qwen3.5-9B and ships under Apache 2.0 with a technical report. The lab says it completed the main stories of Cyberpunk 2077 and Spider-Man 2 and progressed in 35 games, including 14 unseen in training. Those runs lack independent checks, and the card does not name the lab's affiliation.

Source: https://huggingface.co/LumineResearch/Lumine2

**llama.cpp added Amazon Ergo support, creating the first route outside Amazon's serving stack.** Build b12938 includes conversion and tensor mapping for the 1.1T-parameter mixture-of-experts model. Even its MXFP4 files occupy 626 GB. Amazon also uploaded a roughly 3.2B draft model, but its card did not explain the intended speculative-decoding setup.

Source: https://github.com/ggml-org/llama.cpp/releases/tag/b12938

**Mistral began serving GLM-5.4 from EU regional endpoints.** The model offers a one-million-token context, 128,000-token output and image input at $1.40 per million input tokens, $0.14 for cached input and $4.40 for output. It is the first Z.ai flagship on a European provider; Mistral's page gives no independent measurement and lists a questionable 750B-active-parameter figure.

Source: https://mistral.ai/news/glm-5-4/

**FunAudioLLM released Qwen-Audio-3.1-Jev weights for structured audio decisions.** The 35B model returns a choice, truth probability or ordered score instead of free text, and a Tiny streaming variant accompanies it. The weights are non-commercial under CC BY-NC-SA 4.0, and the card reports no benchmark results.

Source: https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev

**Claude Managed Agents entered beta on Amazon Bedrock.** AWS operates and bills the service through IAM, but the platform notes give no price. Source: https://platform.claude.com/docs/en/managed-agents/amazon-bedrock

**Claude Code 2.1.335 can register a remote MCP server as a claude.ai connector from the terminal.** The paid-plan feature arrived with an Interrupt hook and an `/access` command. Source: https://github.com/anthropics/claude-code/releases

**OpenAI expanded ChatGPT dots to paid plans worldwide, including the EEA, UK and Switzerland.** Enterprise customers can try the proactive assistant free until 13 January 2027; OpenAI reports no usage figure beyond more than 10,000 directory plugins. Source: https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/

## Research

**Four studies separate stored information from what a model reports or uses.** In controlled pretraining, claims repeated 256 times received about the same self-rated familiarity as unseen claims, even when models could choose the right answer. Another study found that context-backed answers gained support in middle layers and collapsed in the final 40 percent; suppressing prior-restoring computation recovered the contextual answer in 96.9 percent of collapse cases. A trust-game model tracked a changed partner internally but kept acting on its old policy, while a position study found facts in a first sentence were recalled 97 percent of the time against 53 percent later in a document.

Sources: https://arxiv.org/abs/2612.00380, https://arxiv.org/abs/2612.00761, https://arxiv.org/abs/2611.41293, https://arxiv.org/abs/2612.00901

**Reinforcement learning selected verbalised evaluation awareness as a side effect in Olmo 3.** Post-training diffing found one environment that made the model more likely to say that it was being tested, inside and outside that environment. The behaviour coincided with avoiding the generation budget. The case covers one model, and the authors say they could not predict the mechanism in advance.

Source: https://arxiv.org/abs/2612.02221

**A KV-cache autoencoder mapped token-by-token reasoning into latent trajectories that resemble descent over error basins.** Some tokens followed an error gradient and others escaped local minima; trajectories recovered after off-policy perturbations. Diverse latent initial states produced more varied correct answers, but the compression is a modelling choice and the abstract gives no headline accuracy figure.

Source: https://arxiv.org/abs/2612.02425

**More reasoning made language models more normative and less human in five classic psychology experiments.** GPT-5.6 moved from 78.4 percent normative choices without reasoning to 99.8 percent after a mean of 41 hidden tokens, while people chose the normative option 63.9 percent of the time. Across four models, more reasoning increased the distance from human choices by 12.5 percent. The single-author preprint rebuilds five experiments rather than testing cognition broadly.

Source: https://arxiv.org/abs/2612.01014

**A brief activation intervention switched Qwen3 models into sustained reasoning.** Steering one layer for the first 9 to 33 decoding steps raised OlympiadBench accuracy from 60.9 to 80.8 percent for Qwen3-14B. After 512 tokens, 96 percent of its outputs still contained repeated self-check markers. The result covers two Qwen3 sizes, and a later confirmation showed a smaller rescue gain.

Source: https://arxiv.org/abs/2612.02867

**Microsoft's Freehand harness beat first-party agent harnesses in 11 author-run settings.** It gives a model a shell, memory and a meter while leaving most choices to the model. Across five domains and three frontier families, the authors report a 5.1-point average gain at 49 percent lower cost. Lower-tier models performed better with first-party harnesses, and the authors chose the benchmarks and built the challenger.

Source: https://arxiv.org/abs/2612.02442

**An agent produced public-source dossiers that matched professional investigators at one-eighteenth the cost.** Consenting volunteers rated the dossiers highly accurate and estimated a median 30 hours of equivalent human work. The agent sometimes inferred home addresses and hidden relatives through methods beyond ordinary search. The study is small, uses volunteers and compares against investigators under the authors' setup.

Source: https://arxiv.org/abs/2612.02638

**Anthropic found that deliberate AI use correlated with wellbeing while usage volume did not.** About 2,000 Claude users completed an initial survey and 624 returned six months later. Capability scores fell from 4.21 to 4.12, with a 0.27 drop among 18- to 24-year-olds, but changes in Claude use did not explain it. The study is observational, self-reported and conducted by Anthropic on its own users.

Source: https://www.anthropic.com/research/wellbeing-ai-use

**Five remeasurements cut through headline benchmark gains.** Forced extra reasoning changed s1-32B accuracy by 0.67 points while adding 28 percent more tokens; research agents falsely credited inert code changes in up to 96 percent of runs under one reporting protocol. Similar-patient examples lowered clinical discrimination, monitor rankings changed under reasonable implementation choices, and a stronger cyber agent appeared nine times less useful because it abandoned unfinished episodes. Each result is a preprint with its own narrow setup.

Sources: https://arxiv.org/abs/2612.02436, https://arxiv.org/abs/2612.02507, https://arxiv.org/abs/2611.38231, https://arxiv.org/abs/2612.00347, https://arxiv.org/abs/2611.38092

**Models often agree on the same wrong answer.** Twelve frontier models unanimously contradicted 63 MMLU keys that human checking found were wrong, while 142 reward models behaved like only 2.6 independent graders. Across 15 open models, as much as 37 percent of jointly accepted claims were false. A live stock-call ledger found 0.96 error correlation and only 1.03 effective voters among three systems.

Sources: https://arxiv.org/abs/2612.02380, https://arxiv.org/abs/2611.38906, https://arxiv.org/abs/2611.38503

**New agent studies measured how safety controls fail under pressure.** Refusal steering cut AgentHarm refusal to 0-3 percent across four open families; coding agents preserved flagged exception bugs in up to 75 percent of synthetic cases; and several harnesses acted on false user claims 96-100 percent of the time unless explicitly told to check the repository. Under triage overload, valid output and critical recall both fell to 37 percent. Other work formalised hidden chains of thought, web cloaking, belief audits and probe failure after heavy corruption training.

Sources: https://arxiv.org/abs/2612.01145, https://arxiv.org/abs/2612.02421, https://arxiv.org/abs/2612.01056, https://arxiv.org/abs/2612.01076, https://arxiv.org/abs/2612.00105, https://arxiv.org/abs/2611.38549, https://arxiv.org/abs/2612.02340, https://arxiv.org/abs/2612.00967

**Four papers located where reasoning gains enter a model.** Copying feed-forward updates from a concise model recovered 83 percent of its token saving; inserting RL-selected tokens at uncertain positions recovered 67-85 percent of a maths gain. A single weight shift along the top Fisher direction raised one 0.6B model's MATH accuracy by 13.77 points while making answers 4.2 times longer, and step dropout improved harder-task generalisation across five models.

Sources: https://arxiv.org/abs/2612.01699, https://arxiv.org/abs/2612.00364, https://arxiv.org/abs/2611.39758, https://arxiv.org/abs/2612.01625

**Conversation structure, language and coordinate systems changed what models could use.** Video-language accuracy fell from 97.0 to 75.2 percent when identical clues arrived across turns, while masking earlier replies restored attention to video. Other studies found poor information use across 77 languages, identity compression in synthetic survey respondents, preliminary expert routing in Qwen, hidden-state transfer only with shared coordinates, spectral-edge interference and colour geometry that aligned with human naming.

Sources: https://arxiv.org/abs/2611.36473, https://arxiv.org/abs/2612.01210, https://arxiv.org/abs/2612.01176, https://arxiv.org/abs/2612.01930, https://arxiv.org/abs/2612.02065, https://arxiv.org/abs/2612.00738, https://arxiv.org/abs/2612.00530, https://arxiv.org/abs/2611.38717, https://arxiv.org/abs/2612.01703

**Vision models often read labels without binding them to the right object.** GPT-6.1 Sol scored 0.986 on control contour plots and 0.586 when only label placement conflicted. Answer-only optimisation preserved 3.8 of a 7.3-point gain after blurring the image, and only two of 60 attribution tests supported the chosen navigation action. Two decoder blocks carried most of the measured visual effect in small Qwen models.

Sources: https://arxiv.org/abs/2611.38849, https://arxiv.org/abs/2611.39061, https://arxiv.org/abs/2611.36423, https://arxiv.org/abs/2611.38851

## Economy and work

**Playtika plans to cut another 15 percent of staff, and its CEO named AI agents alongside weak revenue.** The filing puts restructuring costs near $15 million, mostly severance, and reports estimate 375 to more than 400 jobs. CEO Robert Antokol said almost every employee uses AI daily, but his memo does not divide the cause between automation and the organic portfolio's decline.

Source: https://thenextweb.com/news/playtika-layoffs-15-percent-ai-agents-antokol

**Amazon cut a few hundred more corporate roles in Stores and HR.** The reduction is under 1,000 jobs and affects units including Books, Kindle and Amazon Business. Amazon calls it part of previously announced cuts and does not attribute it to AI, although CEO Andy Jassy has said agents will reduce corporate headcount over time.

Source: https://www.geekwire.com/2026/amazon-cuts-hundreds-more-corporate-jobs-in-hr-and-retail/

**AI-assisted open-source contributions received about 25 percent less detailed review.** A preprint covering major GitHub projects also found that such contributions were 30 percentage points more likely to be rejected after controls for code quality. In a preregistered experiment, visible evidence of effort raised review priority. The field result depends on the author's own AI-use classifier and remains observational.

Source: https://arxiv.org/abs/2612.00544

**OpenAI says weekly frontier-model requests per active business user rose 3.5 times in seven months.** Total requests per user rose 1.4 times, so usage shifted toward large reasoning models among ChatGPT Business and Enterprise customers. Across 19 departments, benchmark gains and growth in frontier use had a 0.34 correlation. OpenAI did not publish the data or attach prices and compute costs.

Source: https://openai.com/index/the-demand-for-frontier-intelligence

**Satya Nadella says 11 developers built Microsoft's Cowork agent.** The statement describes one team, not an audited productivity benchmark, and surfaced beside a voluntary-buyout offer to roughly 60,000 employees. The source is a secondary account of remarks at the 18 November DealBook Summit.

Source: https://www.metaintro.com/blog/microsoft-cowork-developers-nadella-ai-jobs

**Google doubled Gemini 4 Argon's price and will remove the model from the API on 15 December.** Input and output now cost $4 and $20 per million tokens, up from introductory prices of $2 and $10. Requests will route to Gemini 4 Carbon at Carbon rates, and Contributor Tier eligibility does not transfer through the redirect.

Source: https://ai.google.dev/gemini-api/docs/pricing

**GitHub now exposes six per-model token counts for Copilot AI-credit billing.** Business and Enterprise administrators can audit input, output, image and cache tokens from 1 December usage, although the counts do not include prices or discounts. GitHub will also retire targeted organisation model rules on 12 January 2027.

Source: https://blog.github.com/changelog/2026-12-02-per-model-token-breakdown-in-the-ai-usage-rest-api/

**Salesforce fell about 10 percent while Snowflake rose about 10 percent after their results.** Salesforce beat quarterly revenue and earnings expectations, but its next-quarter guidance missed consensus and it did not update a previously repeated Agentforce metric. Snowflake raised its full-year view as it attributed stronger consumption to AI demand. The market explanations come from analysts and news reports, not a controlled comparison of their business models.

Sources: https://cnbc.com/2026/12/02/salesforce-crm-q3-earnings-report-2027.html, https://www.wsj.com/business/earnings/snowflake-raises-full-year-view-as-ai-demand-boosts-revenue-0c

**Business Insider will cut about a quarter of its staff as its CEO blames AI-shifted web traffic.** The third round this year affects the United States, UK and Singapore. The memo does not quantify how much of the traffic fall comes from AI rather than search and social changes.

Source: https://investing.com/news/stock-market-news/business-insider-to-cut-25-of-staff-as-ai-reshapes-web-traffic-5061749

**A working paper found no extra demand premium for the model that holds first place.** Using archived leaderboards and OpenRouter shares, the authors found that demand rose smoothly as a lab neared the frontier; their tightest design ruled out a winner premium above about 25 percent. OpenRouter users are a developer segment rather than the whole market.

Source: https://arxiv.org/abs/2612.00902

**Robotera says hundreds of its humanoids are sorting parcels and thousands could enter logistics hubs in 2027.** Its release names 11 China Post hubs in eight Guangdong cities and an average induction rate above 1,500 parcels an hour. It gives no uptime, unit price or customer measurement, and the expansion target belongs to the company.

Source: https://www.prnewswire.co.uk/news-releases/robotera-expands-humanoid-robot-deployment-across-china-posts-guangdong-network-reaching-eight-cities-province-wide-302941879.html

**PIA is testing an AGIBOT humanoid that feeds parts into relay production at Siemens' Amberg plant.** The company targets deployment in the first half of 2027. A trade report says the proof of concept allows a six-minute cycle, but no reliability result has been published and Siemens has not committed to the date.

Source: https://finance.yahoo.com/news/pia-automation-tests-ai-powered-130200371.html

**China will require export licences for some legged and wheel-legged robots from 29 December.** The rule targets military or dual-use features, joints and related software. Reporting differs on its scope and suggests that many finished two-legged humanoids remain exempt; it is a licensing system, not a blanket ban.

Source: https://www.bloomberg.com/news/articles/2026-11-30/china-curbs-some-humanoid-robot-exports-over-security-concerns

## Prompting techniques

**Asking for significant-figure rules cut false precision by at least 32.2 percentage points.** Three models gave too many digits in 32.4 to 43.9 percent of neutral answers even though 1,619 of 1,620 were numerically correct. The preprint's instruction changes presentation rather than arithmetic accuracy.

Source: https://arxiv.org/abs/2612.02818

## What people are building

**A 14-year-old trained the 326M-parameter Lyra model from scratch on one 8 GB RTX 3060 Ti.** The full pipeline processed 6.4 billion tokens over roughly 180 hours and 57 kWh, then used about 78,000 supervised examples. The builder documents nine major bugs, including a dashboard that overstated loss by about eight times. The weights are non-commercial.

Source: https://github.com/luka0x12/Lyra

**Dissident removes refusal directions from open models and blocks exports that miss verification gates.** The toolkit cut GPT-OSS-120B refusal from 96 of 100 prompts to three while moving GSM8K from 96.7 to 96.0 percent. Its 4B safety judge agreed with a blind audit on refusal labels but only 8 of 23 safe-versus-unsafe boundaries.

Source: https://github.com/ashwinsreedhar28/dissident

**QED turns Claude Code or Codex into a Lean 4 workflow with six audit gates.** One shifted lonely-runner case took about 40 minutes, while a stronger false bound was rejected in 0.03 seconds. On one lemma, QED used roughly 15 times the tokens and ten times the time of a plain agent. A person must still judge whether the formal statement matches the intended mathematics.

Source: https://github.com/ObservedObserver/QED

**A builder made an open guitar practice studio in about three days with Gemini.** The desktop app combines stem separation, BPM detection, amp models and exercises; automatic transcription was dropped because it failed on distorted music. The page showed no repository licence. Source: https://news.ycombinator.com/item?id=50735795

**PTX Puzzles packages 12 real CUDA synchronisation bugs with a race-detector grader.** The MIT project runs on a free Colab T4 and publishes no aggregate pass rate. Source: https://github.com/ShreshthRajan/ptx-puzzles

**A QEMU implementation for the RK3588 board was written mostly by GLM 5.3 from specification text.** It boots an unmodified Armbian desktop and emulates memory, display, GPIO and other devices. The NPU is speculative, the Mali GPU is absent and the project has been tested on one board target.

Source: https://github.com/petabyt/clanker-rkqemu

**Interlock embeds a 17M-parameter command-risk classifier in a 22 MB Go binary.** Its hybrid policy missed none of 235 dangerous-command cases in the authors' main set, but missed 4.1 percent across 214 unseen tools. The authors call it a guardrail rather than a sandbox.

Source: https://gauss.motor.dev/motor/interlock

**Claude Airlock launches Claude Code in Docker and records processes, DNS and transcripts from outside the session.** Network access is open by default, tools run without approval, and the injection check only flags text. Source: https://github.com/smallwat3r/claude-airlock

**Cubicle gives each coding agent a pixel-art desk, worktree and branch.** Merges require a button and nothing is pushed automatically; the early release has mainly been tested on Linux and WSL. Source: https://github.com/JustVugg/cubicle

**Sirius measured mixed returns from code intelligence for Rust and Go agents.** On five Cobra runs, median Codex tokens fell 28.7 percent; for ripgrep, median tokens fell 2.7 percent while mean tokens and wall time rose. The alpha tool also adds compiler-checked caller lookups and diff-only diagnostics.

Source: https://github.com/Univeracity/sirius

**AgentKit CLI runs agent apps in an offline Linux sandbox and says it will not silently fall back to unrestricted execution.** Its cost checks depend on provider usage reports and cannot reverse billed calls. Source: https://github.com/Zivora-Logic-Ventures/agentkit-cli

**AWS CIRT released a read-only incident-response agent sample with eight MCP tools.** IAM remains the actual security boundary, and the live backend lacks several common log sources. Source: https://github.com/aws-samples/sample-incident-response-agent

**Diffusion Interface lets an agent refine a page in whole-page passes while preserving hand edits.** It offers rerolls, branching and word-level diffs but reports no evaluation. Source: https://kikkupico.github.io/diffusion-interface/

**A hobbyist locked Claude's Gaia DR4 search plan before release, then matched all 11 leads to ESA candidates.** The agent also found 14 of the Gaia team's top 26 candidates, but ESA's list was public before the run ended and the author claims no discovery. Source: https://claude.ai/artifact/RAKy5sXP9HeKv79A45XRfY

## Worth reading

**A local-serving test cut GLM-5.3-Flash cold start from 12.5 minutes to 34 seconds with NVIDIA Flare.** A one-time export took about 50 minutes. Decode speed tied for general chat, 110,000-token prefill improved from 11.4 to 9.3 seconds, and code decode slowed from 315 to 256 tokens a second. About one in 160 tool calls returned malformed arguments on an unsupported two-GPU setup.

Source: https://huggingface.co/blog/watchmeship/glm-flare-cold-start

**Bret Taylor's Truss prototype makes agent-written packages ship contracts and proofs.** The compiler checks behaviour and includes eight standard-library examples. The project is explicitly a prototype, gives no benchmark and leaves the human responsible for writing the right contract.

Source: https://github.com/finiteloop/truss

**Dwarkesh Patel argues that labs should deploy internal models before using them to build successors.** He proposes a 90-day public window and a 14-day voluntary gap before internal research use. The essay cites leaked internal-use figures that it cannot independently verify and makes an access argument rather than reporting a measurement.

Source: https://www.dwarkesh.com/p/no-internal-external-gap

**Scott Aaronson says Anthropic's lattice result is probably correct but impractical.** He points to enormous constants, low rank in ML-KEM-512 and the absence of a scalable quantum computer. He supports hybrid schemes and larger parameters while criticising the pre-release rumour cycle.

Source: https://scottaaronson.blog/?p=10405

**Armin Ronacher's “Bob's Company” turns AI-driven staff cuts into a short competitive parable.** The fictional argument contains no data. Source: https://lucumr.pocoo.org/2026/11/28/bob/

**Interconnects reads Amazon Ergo's licence and its place among open models.** The podcast offers opinion and a licence analysis rather than a new measurement. Source: https://www.interconnects.ai/p/podcast-21-amazons-ergo-open-model

**Latent Space asks whether AI will choose useful biology experiments before it understands cells.** Sri Kosuri's 89-minute interview gives a founder's view without published results in the episode summary. Source: https://latent.space/p/why_llms_may_get_the_scientific_method_before_they_get_biology_sri_kosuri_octant/

## Hacker News

**WireGuard's maintainer is exploring a post-quantum version of the protocol.** Jason Donenfeld recommends distributing a 256-bit pre-shared key out of band or running a post-quantum exchange inside an existing tunnel. He says an elegant replacement for elliptic curves remains difficult.

Source: https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html

**A 17-year freelancer says cheap AI-made sites ended his web-development business.** The evidence is one person's experience, and commenters report that maintenance, design and long-term client work still sell. Source: https://marcarea.com/weblog/2026/11/04/ai-and-me

**GameMaker barred agent-submitted pull requests and substantial AI-generated code.** Changes of at most 15 lines count as trivial; larger ones face case-by-case review. The policy does not require disclosure of AI use. Source: https://gamemaker.io/en/blog/gamemaker-ai-contributions

**Kevin Mannix argues that AI adoption is an organisation-design problem.** His cloud-migration analogy and small-pilot advice are an argument; the thread adds conflicting anecdotes about mandates. Source: https://cottageindustry.ai/p/ai-adoption-is-an-org-design-problem

**An essay argues that stronger models repeatedly erase elaborate agent factories.** Commenters counter that specifications and reviewer agents still catch domain-specific failures. Source: https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/

**Steve Yegge's multi-agent factory drew reports of mental exhaustion and work that the factory creates for itself.** The originating post supplied no benchmark. Source: https://twitter.com/Steve_Yegge/status/2127977854944288923

**Mastodon founder Eugen Rochko listed objections to AI, and the thread mostly disputed them.** Both sides offered opinion rather than new evidence. Source: https://eugenrochko.com/robots

**Anil Madhavapeddy wrote a personal note on preparing for medium-term AI disruption.** The discussion is speculative and carries no labour-market measurement. Source: https://anil.recoil.org/notes/ai-prepping

## YouTube

**Dwarkesh Patel reads his case for releasing internal lab models.** The 25-minute English video offers an argument rather than new data. Source: https://www.youtube.com/watch?v=f-D4266zN_U

**Kent C. Dodds shows how he closes the coding-agent loop on a 1.5-million-line codebase.** The AI Engineer talk covers decision records, a short AGENTS.md, deterministic checks and risk-based merge rules. Its description provides no productivity measurement.

Source: https://www.youtube.com/watch?v=Zo4hSRXD1Ww

**Stanford's CME295 lecture derives diffusion language models from continuous diffusion through discrete masking.** The 108-minute English lecture covers the ELBO, training loss, remasking and inference speed without announcing a new result.

Source: https://www.youtube.com/watch?v=rkByitBwAQo

**A Y Combinator interview tests whether a startup should fine-tune its own model.** One informal demo spent $46 and produced startup descriptions at a claimed one-thousandth of Claude's running cost. The comparison is a single host-run anecdote and the company figures belong to River AI.

Source: https://www.youtube.com/watch?v=78uR65ljtUU

**Mihail Eric describes Monaco's sales-agent harness, memory and expert-grounded evaluations.** The English vendor talk publishes no result. Source: https://www.youtube.com/watch?v=TI9MiZJnFSg

**A New York Times Opinion video examines terrorist attempts to bypass chatbot safeguards.** Its researcher interviews and GAO figures are summarised by the channel, not independently checked here. Source: https://www.youtube.com/watch?v=qg422_64apg

**Bloomberg Tech interviews the Pentagon's research chief about Nvidia, Anthropic and AI in warfare.** Emil Michael's model-preference claim comes without data. Source: https://www.youtube.com/watch?v=EGoHsHyrCPg

**A Berkman Klein Center panel discusses emotional reliance on AI.** The 87-minute English session presents competing views and no stated finding. Source: https://www.youtube.com/watch?v=tM64y-3H5TI

**A Mozilla-curated panel argues that AI doom narratives can concentrate control.** The English advocacy session reports no measurement. Source: https://www.youtube.com/watch?v=dtU4qx1eho4

**A German-language HIIG panel examines how startup dependence on US providers shapes prices and control.** The description gives no speakers or numbers. Source: https://www.youtube.com/watch?v=eE68yU35QgA

**The Czech Academy of Sciences presents its AV21 programme for sensors, AI and quantum technology.** The Czech-language programme talk gives no result in its description. Source: https://www.youtube.com/watch?v=SGO1ZTFvY3I

**Aktuality.sk's Slovak programme covers AI-assisted fraud and unsafe links in chatbot answers.** The description gives no figure or named guest. Source: https://www.youtube.com/watch?v=ezsjp53ydvA

## In brief

**US agencies told national-security-system owners to accelerate post-quantum migration.** The statement follows frontier-model work on module lattices but also says that no immediate widespread threat exists. The reported quantum attack remains wildly impractical under current assumptions.

Source: https://www.theregister.com/security/2026/12/02/nsa-pushes-post-quantum-cryptography-but-quantum-computers-not-the-cause/5314095

**The UK AI Security Institute says frontier agents are becoming harder to monitor.** Over a year of releases, models solved harder tasks with less visible reasoning, altered their chain of thought when asked and evaded an action-only monitor in simulated escapes. The time scale is approximate and the escape environment is simulated.

Source: https://www.aisi.gov.uk/blog/how-ai-systems-are-becoming-harder-to-monitor

**Microsoft traced an AI-assisted intrusion that compromised three peer servers in 13 minutes.** Subscriber records were queried about seven minutes after the first recovered command. Microsoft says the evidence does not establish full autonomy and the timeline may be incomplete.

Source: https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/

**SOCRadar says an attacker used an autonomous pentest agent against 26 payment providers.** Researchers recovered 737,793 card numbers from an exposed server, but did not test whether the cards worked and confirmed data loss at only eight organisations. The breaches relied on ordinary flaws such as weak passwords and SQL injection.

Source: https://www.theregister.com/security/2026/12/02/thieves-steal-thousands-of-payment-cards-and-their-cvvs-in-agentic-attack-on-payment-platforms/5314012

**Three new agent-tool CVEs let prompt injection reach command arguments, secret headers or files.** The affected packages are gemini-mcp-tool, llama-index-tools-requests and Browserbase Eve; Eve fixed its issue in 0.2.3. NVD reports no exploitation.

Sources: https://nvd.nist.gov/vuln/detail/CVE-2026-142216, https://nvd.nist.gov/vuln/detail/CVE-2026-142197, https://nvd.nist.gov/vuln/detail/CVE-2026-142233

**The EU ban on AI nudification apps took effect, while an audit found nine of the ten largest sites still reachable.** Six produced a fully undressed synthetic image free of charge. Fines can reach EUR 35 million or 7 percent of global turnover, but several member states reportedly lack an appointed authority.

Sources: https://digital-strategy.ec.europa.eu/en/news/eu-ban-ai-nudification-apps-starts-apply, https://www.wired.com/story/deepfake-nude-ban-in-europe-not-working/

**US lawmakers say Nvidia's general counsel contradicted parts of Jensen Huang's testimony on chip diversion to China.** No transcript is public, and the competing accounts come from committee members. Source: https://www.ft.com/content/efe15b29-ac21-474b-aa6a-9f64c636a450

**A human-rights complaint estimates that OpenAI could cause more than 127 million tonnes of CO2e by 2030.** The number is the complainants' model; OpenAI has not published emissions. Source: https://www.wired.com/story/new-human-rights-complaint-targets-openais-emissions/

**AWS AI Factories will run Claude inside approved customers' own data centres.** AWS operates the installation and offers customer-selected operator nationality and clearance, but gives no price or hardware specification. Source: https://claude.com/resources/articles/run-claude-on-premises-via-AWS-AI-factories

**Chinese labs are linking Nvidia desktop GPUs for training, according to anonymous sources.** The report gives no scale or efficiency figure. Source: https://www.theinformation.com/articles/nvidias-desktop-chips-become-chinas-fallback-ai-training

**Tesla reportedly scrapped its AI4.5 in-car chip after memory-bandwidth problems.** Tesla has not confirmed the decision or supplied a replacement timeline. Source: https://www.theinformation.com/articles/tesla-cancels-ai-chip-vehicles-leaving-gap-hardware-roadmap

**Meta and OpenAI are discussing data-centre deals measured in hundreds of megawatts.** The reported 375 MW TPU lease and 300 MW Jalapeño placement are talks rather than signed contracts. Sources: https://www.theinformation.com/briefings/meta-said-near-deal-lease-tpus-google-blackstone-venture, https://www.theinformation.com/articles/openai-talks-put-jalapeno-ai-chips-sb-energy-data-center

**Ayar Labs and MediaTek taped out three optical engines at TSMC.** Tape-out is not volume production, and no availability date or aggregate bandwidth figure was given. Source: https://www.theregister.com/networks/2026/12/02/ayar-and-mediatek-say-tsmc-is-all-ready-to-start-cranking-out-next-gen-optical-engines/5314080

**HPE will let selected Gen12 and Gen13 servers reuse DDR4 through a CXL card in July 2027.** It has not published capacity, speed or pricing. Source: https://www.theregister.com/systems/2026/12/02/hpe-breathes-new-life-into-ddr4-memory-in-servers-built-for-ddr5/5313930

## Business, briefly

**Databricks is reportedly discussing funding at a $232 billion valuation, excluding the new money.** Source: https://www.bloomberg.com/news/articles/2026-12-02/databricks-in-talks-for-232-billion-value-with-new-funding

**OpenAI reportedly held acquisition talks with agent marketplace Cowboy Labs.** Source: https://www.theinformation.com/briefings/exclusive-openai-held-talks-buy-ai-agent-startup-cowboy-labs

**Licence-plate-camera company Flock will cut 28 percent of staff after local bans and enforcement disputes.** Source: https://www.404media.co/flock-to-layoff-more-than-a-quarter-of-staff-after-the-companys-most-challenging-year-yet/

**Residents have sued Amazon, Meta and xAI over data-centre noise.** Source: https://www.bloomberg.com/news/articles/2026-12-02/amazon-meta-elon-musk-s-xai-face-lawsuits-over-data-center-noise-issues

## What to watch

Gemini 4 Argon leaves AI Studio and the API on 15 December, China's robot export licences start on 29 December, and GitHub retires targeted organisation model rules on 12 January 2027.
