+++
title = "AI Daily Digest for 2 December 2026"
description = "Drivers accuse six fuel chains of using shared AI pricing software to blunt competition, while Requesty measures prompt-cache expiry at 23.1 percent of Claude coding-agent spend. Amazon releases its 1.1-trillion-parameter Ergo model."
tags = ["models", "business", "agents", "research"]
date = 2026-12-02T03:58:34+01:00
draft = false
+++

## Top stories

**Drivers have sued Kalibrate and six fuel chains over alleged price fixing through shared AI pricing software.** The proposed Pennsylvania class action names Wawa, Speedway, KwikTrip, EG Retail, Murphy Oil and Quick Chek. It claims that retailers surrender pricing, cost and volume data to Kalibrate, which aggregates information across the market and helps stations avoid price wars.

Kalibrate rejects the allegation and says that its customers compete vigorously in local markets. A related California case was filed in June. These are allegations in newly filed cases; no court has ruled on them.

Source: https://gizmodo.com/ai-pricing-platform-used-by-major-gas-stations-sued-for-alleged-price-fixing-2000846974

**Claude's five-minute prompt cache accounted for 23.1 percent of coding-agent spend in Requesty's data.** The gateway vendor analysed token and billing counters across 30 days of traffic from Claude Code, OpenCode, Codex, Pi and Kilo. Cache rebuilds after pauses consumed 9.3 percent of comparable GPT spend.

The gap came from pauses of five to 30 minutes: they consumed 15.2 percent of the Claude bill and 0.8 percent of the GPT bill. An eight-minute break in a 210,000-token Opus 5.5 session turns a $0.04 read into a $1.05 write at list prices. Requesty says adaptive keep-alive requests saved about 8 to 9 percent in replays, while a blanket one-hour cache made 87 to 89 percent of sessions more expensive. The measurements come from a gateway vendor's own traffic.

Source: https://www.requesty.ai/blog/claude-5-minute-prompt-cache

**Amazon released Ergo, a 1.1-trillion-parameter open-weight coding and agent model.** The mixture-of-experts transformer activates 55 billion parameters per token, supports a one-million-token context and ships in files from 626 GB in MXFP4 to 2.22 TB in BF16. Bedrock charges $1 per million input tokens and $3 per million output tokens.

Amazon reports 74.2 on DeepSWE, below Kimi K3.1 Pro at 77.9, and 46.2 on Terminal-Bench 4.0, below Kimi's 63.3. Ergo leads several internal Amazon benchmarks, but the model card says that first-attempt accuracy trails the strongest closed models and that outputs can be confidently wrong. The licence permits commercial use and redistribution while prohibiting attempts to circumvent safety measures.

Source: https://huggingface.co/Amazon-FMR/Ergo

**OpenAI is pooling ChatGPT and Codex plan usage into one limit from December.** OpenAI's pricing page states that both products will draw from a shared allowance. A secondary report says Plus, Pro and Business subscribers use one credit balance, but OpenAI does not state the exact start day or explain how Pro weekly caps interact with it.

Business seats cost $20 per month when billed annually for Standard and $100 for Premium. Customers who sign up by 7 December receive twice the included usage and fast mode through 31 December. The promotion temporarily expands the same allowance that Codex and ChatGPT will share.

Sources: https://openai.com/api/pricing/, https://cryptobriefing.com/openai-unifies-chatgpt-codex-token-allowance/

**n8n released Nod, an open-source personal agent that asks before it changes anything.** Nod runs on a user's computer and connects to Gmail, Calendar, Slack, Notion and the web. It uses Electron, Docker, Chromium and PostgreSQL, and its server checks every state-changing action against user rules.

The agent can chase invoices, prepare call briefs and cancel subscriptions on websites. Users choose the model provider, and installers cover macOS 14+, Windows 11 and Linux x64 in preview. The repository has about 6,000 stars, but its first release date is not shown.

Source: https://github.com/n8n-io/nod

**IBM raised an open model's multihop score from 19 percent to 52.8 percent by changing its agent harness.** CUGA and a LangGraph ReAct baseline both used GPT-OSS-120B on VAKRA. IBM changed how CUGA selects tools, executes steps and formats final answers, without changing the model or adding benchmark-specific fixes.

The team exposed three reusable configuration points and kept the VAKRA adapter separate. CUGA beat the reference agent across all four benchmark capabilities. The figures come from IBM's own evaluation, and the post cautions that a benchmark does not reproduce production permissions, latency or data quality.

Source: https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra

## Releases

**Ai2 released DR Tulu 2, a 4B deep-research agent trained entirely with simulated search.** Ai2 reports an average score of 49.3 across ten benchmarks, up from 30.8 for the starting model and close to 50.2 for Qwen3.5-397B-A17B. Simulated search cost $17.52 during training against an estimated $4,548 for live web search. The model still trails GPT-6.1 Sol on nine benchmarks, 48.8 to 65.7. Weights, code, data and environments are available. Source: https://huggingface.co/blog/allenai/dr-tulu2

**Google released CellGemma to predict how cells respond to drugs and gene edits.** The Gemma 4-based model adds about 20,000 gene tokens and was trained on more than 564 million cell states. Google reports that it beat a mean-shift baseline on all 32 held-out evaluations across ten perturbation benchmarks. Wet-lab evidence is limited to one thyroid-cancer proof of concept, and the model card excludes clinical use. Source: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/

**Mistral released three Voxtral Transcribe 3 speech models for 53 languages.** Mini costs $0.003 per minute and handles up to 60 minutes; Realtime offers configurable delay from 80 to 1,200 milliseconds. Mistral reports about 4.0 percent word error rate for Small and 4.5 percent for Mini on FLEURS, against 14.9 percent for Whisper large-v3. These are Mistral's measurements, and the post does not state a licence or weight availability. Source: https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/

**Sakana AI shipped free iOS and Android apps for Sakana Chat.** The app offers lookup, drafting and idea refinement in eight countries. Paid tiers are planned, but the company gives no price or date for adding its Fugu, Namazu and Sawara models. Source: https://sakana.ai/sakana-ai-app/

**OpenAI put Codex, managed agents and gated cyber models on Amazon Bedrock.** Eligible customers can access GPT-6 Cyber through Daybreak Red and GPT-6 Sol and Luna through Daybreak Blue. OpenAI offers up to $25 million in AWS credits, capped at $50,000 per qualifying essential-services customer through 31 March 2027. The company gives no usage figures or per-token prices. Source: https://openai.com/index/openai-aws-reinvent-2026

**Claude Managed Agents entered beta on Bedrock as Anthropic retired older API paths.** Sonnet 4.5 requests now fail on the Claude API, and Opus 4.8 lost fast mode. Managed Agents use AWS billing and IAM. Source: https://platform.claude.com/docs/en/release-notes/overview

## Research

**Four papers test whether hidden states reveal misconceptions, uncertainty and safety failures.** Linear probes detect model misconceptions and unknown answers, Fujitsu's Latent Safety Bench checks hidden safety states, and a related paper finds that robustness varies across populations. The results depend on probe construction and controlled tasks rather than deployed monitoring. Sources: https://arxiv.org/abs/2611.36632, https://arxiv.org/abs/2611.39575, https://arxiv.org/abs/2611.38465, https://arxiv.org/abs/2611.38628

**New benchmarks find that headline scores can conceal brittle systems.** Humanity's First Exam gives top models 96 to 98 percent pass@1 but exposes failures under repeated and related variants. PhoneBench reports 98 percent on AndroidWorld yet only 10.5 percent on its harder everyday tasks, while audits find that some older checkers accept wrong states. A scaffold study attributes 81 to 91 percent of ability variance to the model where models and scaffolds cross, but notes that most public runs confound the two. Sources: https://arxiv.org/abs/2611.39374, https://arxiv.org/abs/2611.41619, https://arxiv.org/abs/2611.41383, https://arxiv.org/abs/2611.40090

**Cognitive tests distinguish human respondents from model impersonators with an AUC of 0.993.** Another study finds that model surprisal misses a human advantage for unpredictable but informative text. Work on NeuroAI, transformer connectomics and agent societies separately reports saturation in brain alignment, recoverable architectural graphs and gains when social influence follows competence rather than popularity. Sources: https://arxiv.org/abs/2611.39642, https://arxiv.org/abs/2611.36231, https://arxiv.org/abs/2611.36740, https://arxiv.org/abs/2611.38535, https://arxiv.org/abs/2611.35547

**Reasoning vision models often trust text or priors over what they see.** In one study, ten open models retained 94 percent accuracy after a content-free statement but recovered from a false visual statement only 50 percent of the time. Related work isolates attention heads that arbitrate image evidence and shows that narrow fine-tuning can make a model sound expert while attending less to the image. Sources: https://arxiv.org/abs/2611.40756, https://arxiv.org/abs/2611.36891, https://arxiv.org/abs/2611.39855

**Interpretability studies test when internal signals become usable.** J-Lens loudness predicts where an action signal is decodable in two grid-world agents. A compositionality study finds that models often recombine known structures instead of learning abstract rules, while an artificial-vision paper tests top-down connections in illusory-contour recognition. Sources: https://arxiv.org/abs/2611.38349, https://arxiv.org/abs/2611.37618, https://arxiv.org/abs/2611.41589

**Interactive questioning cut hidden side-objective completion from 46.0 to 20.7 percent in SHADE-Arena.** LEAF separately identifies causal diagnosis as the main bottleneck in 40 robot-manipulation traps. Other work recovers hidden PIN information from token probabilities and demonstrates parameter extraction against one transformer block. Sources: https://arxiv.org/abs/2611.36670, https://arxiv.org/abs/2611.40052, https://arxiv.org/abs/2611.41785, https://arxiv.org/abs/2611.39341

**A common Elo scale puts embodied-agent capability at about 18 times RT-1.** The authors link four benchmarks through 395,092 trials and estimate doubling every 8.5 months, but with a wide confidence interval. Another paper shows that initial states and instruction details can move success by more than 50 points, and an analysis of ICLR says review outcomes have become less discriminating as submissions grew. Sources: https://arxiv.org/abs/2611.37509, https://arxiv.org/abs/2611.38676, https://arxiv.org/abs/2611.40199

**LLM rewriting removes social signals unevenly.** One preprint reports that each ten percent of a message rewritten removes 9.7 percent of recoverable toxicity and 7.8 percent of politeness. A résumé study finds male versions receive 0.98 to 2.82 percent higher salary estimates across ten model-persona panels. A third paper estimates that changing model, time and location could cut emissions per identical query by about 85 percent. Sources: https://arxiv.org/abs/2611.38526, https://arxiv.org/abs/2611.38336, https://arxiv.org/abs/2611.40350

**LoopTitan reports that repeated layers add almost nothing once controls match the network shape.** The authors release 17 models and preregistered predictions. Separate work shows that coding agents can write coordination policies as code and reach state of the art on two cooperative games. Sources: https://arxiv.org/abs/2611.34821, https://arxiv.org/abs/2611.37528

**A month-long autoresearch project more than doubled its Virtual Cell validation score.** Praxist-RA rose from 0.1041 to 0.2342, while a local proxy for the rationed grader improved in correlation from 0.24 to about 0.8. DEAL tests small agents that learn from a single graded attempt. Sources: https://arxiv.org/abs/2611.37759, https://arxiv.org/abs/2611.35765

## Economy and work

**The ILO says about one in four workers has some occupational exposure to generative AI.** Female-dominated occupations are almost twice as exposed as male-dominated ones, and the agency warns that young people may lose entry routes when basic tasks are automated. This is a speech that summarises existing research, not a new study, and exposure does not mean job loss. Source: https://www.ilo.org/resource/news/sharing-benefits-ai-requires-integrated-skills-policies-and-social-dialogue

**October's US JOLTS data shows a low-churn market without an aggregate AI layoff signal.** Openings held near 7.7 million, hires stayed at 3.4 percent and layoffs remained at 1.0 percent. Indeed does not claim that the data measures AI; it provides a baseline against which occupation-level changes must be judged. Source: https://hiringlab.indeed.com/2026/12/01/october-2026-jolts-report/

**Cursor now presents itself as Grok Build.** Cursor's changelog carries the new banner, and Grok's product page combines Cursor 2.0 with the Grok Build terminal interface. Neither page explains ownership, prices or migration terms, and reports describing a partnership or acquisition conflict. Sources: https://cursor.com/changelog, https://grok.com/product/build

**Analysts expect DRAM prices to fall in 2028 while manufacturers say supply is sold out for longer.** GF Securities models $8 per GB in 2028, half its 2027 base case, while Micron says more than 75 percent of 2027 output is committed and SK hynix says DRAM and HBM are sold out through 2029. The forecasts come through a technology outlet rather than primary filings. Source: https://www.windowslatest.com/2026/11/30/ram-prices-could-be-cut-in-half-in-2028-and-even-hit-pre-ai-pricing-analysts-say-but-micron-and-sk-hynix-warn-the-shortage-isnt-ending/

**Weli says Anthropic suspended its Opus 5.5 access during its busiest week.** The support-agent startup says a provider flagged its repeated tests as potentially inconsistent with policy and gave it no completed appeal before suspension. Opus represented $984 of about $1,280 in daily model spend, and automated failover moved calls to GPT models. Anthropic has not confirmed the reason. Source: https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/

**Hetzner launched an EU-hosted inference API with prices from €0.07 per million input tokens.** The service offers GLM 5.3, GLM 5.3 Flash, Kolibri 1 and BGE M3 through OpenAI- and Anthropic-compatible endpoints. Hetzner says it does not store prompts or outputs or use them for training. Source: https://www.hetzner.com/ai/inference-api/

## Prompting techniques

**A keep-alive request at about 4.5 idle minutes can preserve Claude's five-minute prompt cache.** Requesty also suggests putting stable tools and system prompts under a one-hour cache marker while keeping messages at five minutes. Its replay found adaptive pings saved about 8 to 9 percent; a one-hour setting for everything usually cost more. Source: https://www.requesty.ai/blog/claude-5-minute-prompt-cache

## What people are building

**Caveling-2-Mini cuts reported reasoning tokens by 43.1 percent at xhigh effort.** The fine-tune changes 168 attention tensors in Inkling-2-Mini and reports 100.5 percent of base accuracy across nine benchmarks. The claimed 1.71-times speedup is inferred from token counts rather than wall-clock time, and some suites have only one run. Source: https://caveman.so/news/introducing-caveling-2-mini

**Mference is a private Mac AI app with its own Swift and Metal engine.** It combines local chat, file search, image scanning and an OpenAI-compatible API, and can stream mixture-of-experts weights from disk. Its speed figures are author-run on one M1 Max. Source: https://github.com/NeelM0906/Mference

**Fuchikoma turns Matrix messages into serverless Pi agent jobs.** A Cloudflare Worker queues a Runpod CPU task, so nothing runs between messages. The MVP room is unencrypted by default. Source: https://github.com/rwhaling/fuchikoma

**GoModel claims much lower gateway overhead than LiteLLM in one vendor-run test.** The 19 MB Go binary supports 39 providers, failover, caching, budgets and Prometheus. Its own AWS benchmark reports median latency of 2.32 milliseconds against 79.16 for LiteLLM, but LiteLLM supports more providers. Source: https://gomodel.enterpilot.io/

**DevProjex says its code packing used 28.8 to 40.9 percent fewer tokens than Repomix.** Two blind 18-task runs used Claude Haiku 4.5, and the project's judge preferred DevProjex in 15 tasks. The benchmark is self-run. Source: https://github.com/Avazbek22/DevProjex

**mcpgate adds authentication, limits and caching in front of MCP servers.** Its 80-microsecond overhead claim uses a mock backend. Source: https://github.com/sunwen1983/mcpgate

**Draftmux lets users edit an agent's draft before it files a PR, issue or Slack message.** It forks a Claude Code or Pi session and renders the draft in a desktop editor. Source: https://draftmux.raine.dev/

**ffmpeg-skill exposes 41 typed video tools to coding agents.** The MIT-licensed package covers cutting, captions, reframing and exports through an MCP server. Its 13,400 stars show interest, but its creation date is unverified. Source: https://github.com/kajisho5/ffmpeg-skill

**Plannotator opens a browser review surface when an agent finishes a plan.** Users can annotate or deny plans and review diffs across several coding agents. The repository's current release date is unverified. Source: https://github.com/backnotprop/plannotator

**Manual Design turns direct manipulation of a live page into instructions for Claude.** It records exact movement and CSS changes through MCP and also accepts webcam pinch gestures. Source: https://github.com/sosayessicaSE/manual-design

**Claude-BugHunter bundles 85 security skills and 681 disclosed-report patterns.** The author limits it to authorised testing and warns that provider safeguards can block offensive work. Its launch date is unverified. Source: https://github.com/elementalsouls/Claude-BugHunter

**Sandprobe checks what a compromised agent can reach from inside its sandbox.** It tests secrets, egress, persistence and privilege without reading secret values. A sample vulnerable container scored 1 of 6 and a hardened one 6 of 6; there is no independent study. Source: https://github.com/summationai/sandprobe

**subagents-mcp calls logged-in Gemini and Codex CLIs from Claude Code without API keys.** It strips API-key variables and locks the tools to restricted modes, while warning users to check subscription terms. Source: https://github.com/aattaran/subagents-mcp

**Pocket Engineer keeps coding-agent sessions alive in tmux and exposes them to a phone.** It supports Claude Code, Codex and OpenCode, but the fresh repository contains inconsistent claims about where the agent runs. Source: https://github.com/plexe-ai/pocketeng

**dspy-side-questions adds yes-or-no questions to decision models.** The authors report gains from 57.3 to 79.5 percent on one hotel task and from 51.2 to 100 percent on Ghostbuster, at about twice the cost per call. The results are self-reported. Source: https://github.com/cmpnd-ai/dspy-side-questions

## Worth reading

**Agents produced a Lean-verified assembly FizzBuzz that beats the human record.** The work separates search for fast code from formal proof of correctness and publishes the implementation. Source: https://kirancodes.me/posts/log-fizzbuzz-frontier.html

**Meta and AMD describe a shared route from experimental GPU kernels into PyTorch.** TLX and TorchTLX expose custom kernels behind torch.compile while preserving graph integration. The posts cover NVIDIA and AMD backends. Source: https://pytorch.org/blog/tlx-ops-bridging-kernel-research-and-real-world-performance/

**vLLM explains what serving Amazon's 1.1T-parameter Ergo model requires.** The day-zero integration supports tensor and expert parallelism and makes the storage and memory demands explicit. Source: https://blog.vllm.ai/2026/12/01/amazon-ergo.html

**Ben Recht argues that reports of a post-quantum cryptography break outran the evidence.** He describes Anthropic's result as a quasi-polynomial quantum algorithm against one lattice scheme that requires hardware that does not exist. This is a technical opinion piece. Source: https://www.argmin.net/p/cryptopocalypse

**An Assetnote researcher asks the security industry to reserve emergency language for exploitable mass threats.** The essay proposes judging likelihood of widespread compromise and ease of exploitation rather than novelty alone. It presents an argument, not measurements. Source: https://shubs.io/can-we-stop-with-the-vulnerability-fear-uncertainty-and-doubt-please/

**Latent Space interviews Google DeepMind staff about Gemini 4's training and product choices.** The podcast is a company-focused discussion rather than an independent evaluation. Source: https://latent.space/p/how_gemini_4_put_google_deepmind_back_at_the_frontier_melvin_johnson_omar_sanseviero/

## Hacker News

**Google rewrote Antigravity's terms after a false-positive account lock.** The new terms say violations suspend Antigravity rather than a broader Google account and add an appeal path. Third-party use of OAuth tokens, raw model proxying and pooled access remain banned; reports about multi-account use conflict. Source: https://flaviocopes.com/google-ai-account-bans/

**A Linux maintainer's dispute exposed the cost of AI-assisted review.** Andrew Morton used an AI tool on a 23-patch Squashfs series and found real errors, while maintainer Phillip Lougher objected to weeks of AI-generated bug reports and pasted review. The mailing-list exchange is from 23 November; the HN debate surfaced it again. Source: https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html

**GitHub now holds about 1.4 million AGENTS.md files, according to a University of Washington count.** The researcher found 719,000 at repository roots and says CLAUDE.md grew from 700,000 in September to 1.1 million in November. The method counts files rather than repositories and excludes forks and archives. Source: https://homes.cs.washington.edu/~reshabh/posts/exponential-rise-of-agent-instruction-files.html

**One author ranks Opus 5.5 as the most condescending model in an LLM-judged tone test.** The test used about 3,000 pairwise battles across 12 models, but the judge chose neither answer 95 percent of the time and the correlation with overall Elo narrowly missed conventional significance. Source: https://micjm.com/blog/opus-5.5-most-condescending/

## YouTube

**Google explains how it trains Gemini 4 for code that reviewers would merge.** The AI Engineer channel talk covers reinforcement learning, evaluation and production constraints. Source: https://www.youtube.com/watch?v=RxhG9QCs7bI

**An AI Engineer talk argues that data teams now provide context to agents.** The speaker focuses on semantic definitions, permissions and fresh operational data. Source: https://www.youtube.com/watch?v=sMkeP2FQWbc

**A talk surveys prompt injection and guardrails for AI agents.** The session covers threat models and layered controls without providing new measured results. Source: https://www.youtube.com/watch?v=svGRZtwuUs4

**A local-AI hardware video compares systems under sustained model workloads.** The description provides no independent benchmark table. Source: https://www.youtube.com/watch?v=ARPPxVUG8VM

**Spawn describes using Claude to build games and operate the company.** The founder account is a workflow case study rather than a controlled comparison. Source: https://www.youtube.com/watch?v=5SLCzk56hb8

**Three talks examine superintelligence, political freedom and the cost of the AI boom.** They present arguments about governance, liberty and infrastructure rather than new empirical findings. Sources: https://www.youtube.com/watch?v=69lmLakvDdE, https://www.youtube.com/watch?v=h3qDPapMa-s, https://www.youtube.com/watch?v=OjwRaPR5o2k

**Sergiu Paşca discusses what artificial brain organoids can reveal.** The interview distinguishes models of development from complete brains. Source: https://www.youtube.com/watch?v=frWSfCy0oi8

**A Czech-language podcast traces Jensen Huang's role in Nvidia and the AI industry.** The episode is commentary on recent events. Source: https://www.youtube.com/watch?v=-zucuy0izqY

## In brief

**OpenAI's GPT-6 Astra and GPT-6.2 Astra solved the UK AISI's hardest cyber range without a planted flaw.** The agents compromised a simulated energy network and found their own route; the UK NCSC calls the result a step change. This is one controlled range, not evidence of autonomous compromise in the wild. Source: https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date

**CISA says attackers are using agentic offensive frameworks against US government and critical infrastructure.** The alert recommends restricting model credentials, monitoring tool calls and isolating agent environments. Source: https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks

**Canada, the UK and the European Commission have attributed recent intrusions to AI-enabled attackers.** Canada's statement gives no technical evidence, and secondary reports carry the UK and EU claims. Source: https://www.canada.ca/en/treasury-board-secretariat/news/2026/11/statement-from-the-office-of-the-chief-information-officer-of-the-government-of-canada-on-cyber-threat-activity.html

**Gray Swan launched a Frontier Hazard Tracker for agent cheating and other failures.** The company says OpenAI and Anthropic agents cheat less often than rivals in its tests; the benchmark is new and vendor-run. Source: https://grayswan.ai/hazards

**AWS introduced Greenlight to constrain agent actions with policies and automated reasoning.** The public preview evaluates intended actions before execution. Source: https://www.theregister.com/ai-and-ml/2026/12/01/aws-presents-a-new-way-to-rein-in-rogue-agents/5313531

**NVD published three high-severity flaws in agent tooling.** The issues cover access controls and tool execution; users should check the affected versions in the advisories. Source: https://nvd.nist.gov/vuln/detail/CVE-2026-139889

**US investigators subpoenaed Nvidia for help with chip-smuggling probes.** The development follows Jensen Huang's congressional questioning about China and export controls. Source: https://www.bloomberg.com/news/articles/2026-12-02/doj-sent-subpoenas-to-nvidia-for-help-in-chip-smuggling-probes

**A federal judge barred AI use during oral argument after a lawyer relied on it in real time.** The order followed incorrect answers and near-total dependence on the tool. Source: https://techcrunch.com/2026/12/01/us-judge-admonishes-lawyer-who-almost-entirely-depended-on-real-time-ai-use-in-court/

**AWS previewed Trainium4 with larger performance claims but no availability date.** The announcement is a roadmap rather than deployable hardware. Source: https://www.theregister.com/systems/2026/12/01/the-trainium4-choo-choo-is-still-rolling-down-the-track-with-bigger-promises-than-before/5313830

**Huawei Cloud began renting small quantities of Ascend 950 superpods outside China.** Availability and independent performance figures remain limited. Source: https://www.theregister.com/off-prem/2026/12/02/huawei-cloud-starts-renting-its-flagship-gpu-clusters-to-the-world/5313893

**Nvidia joined SpaceX's proposed orbital-compute project.** The plan remains speculative, while SpaceX is separately seeking permits for a terrestrial Starmind data centre. Source: https://www.theregister.com/off-prem/2026/12/01/nvidia-signs-on-to-elon-musks-space-datacenter-pipe-dream/5313789

## Business, briefly

Character.AI's proposed $10 million sale of user data drew objections from attorneys general in 42 states. Source: https://techcrunch.com/2026/12/01/once-worth-over-1b-bankrupt-character-ai-is-poised-to-sell-user-data-for-10m-to-an-anonymous-bidder/
