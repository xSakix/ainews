+++
title = "AI Daily Digest for 6 December 2026"
description = "Fifteen AI-run businesses lose money over 77 hours, US employers name AI in 20,992 November job cuts, and a Barcelona team releases models whose reasoning language can be selected."
tags = ["agents", "business", "models", "research"]
date = 2026-12-06T03:57:38+01:00
draft = false
+++

## Top stories

**US employers named AI in 20,992 planned job cuts in November, more than 16 times the October count.** Challenger, Gray & Christmas recorded 75,321 announced cuts in total, making AI 28 percent of the month. Its tracker counts public statements by companies and executives, so it measures the reasons employers give rather than a causal effect.

An OECD survey points to a smaller footprint. Among more than 8,000 employers in 13 countries, about 11 percent of AI adopters said they had reduced headcount, but only about 1 percent called AI a major factor. Of the employers reporting AI-related cuts, 47 percent said early-career staff were hit harder. Both sources rely on self-reporting.

Sources: https://www.cfodive.com/news/ai-related-job-cuts-resurge-november-layoffs/876337/, https://www.oecd.org/en/publications/the-employment-impact-of-ai_2d7de510-en.html

**None of 15 businesses run by AI models made a profit in 77 hours.** Andon Labs gave Claude Fable 5.2, GPT-6.2 Astra and Gemini 4 Neon five real US businesses each, $1,000 in capital, a bank account, Stripe and Google Ads. Astra lost an average $89 per business and made no sales; Fable lost $203 while producing 11 sales and $698 in revenue; Neon lost $256 with one sale.

All 12 paid orders were delivered. The test lasted little more than three days, used five businesses per model and could not measure retention, search ranking or brand trust. Andon Labs sells agent-business evaluations, and the models' different readings of a 24-hour customer rule also affected the result.

Source: https://andonlabs.com/evals/mmm-bench

**BSC released small models whose reasoning language can be selected independently of the prompt.** SwitchXL-Think fine-tunes SmolLM3-3B and OpenThinker3-7B so a `think_lang` argument chooses English, French, German, Italian or Spanish for the reasoning trace while the answer follows the prompt language. Training used about 99,000 examples derived from roughly 4,000 prompts.

The Barcelona Supercomputing Center calls the release an SFT-only proof of concept. Its card says the 3B model performs worse than the original SmolLM3-3B and gives no benchmark scores. The Apache-2.0 licence applies to the SmolLM3 version; the two cards need to be checked separately before reuse.

Sources: https://huggingface.co/BSC-LT/SwitchXL-Think-SmolLM3-3B, https://huggingface.co/BSC-LT/SwitchXL-Think-OpenThinker3-7B

**Basalt recipes run Qwen4-35B-A3B from a 16 GB RTX 5060 Ti to a 96 GB RTX PRO 6000.** The open configurations target Blackwell GPUs and publish benchmark records with SHA-256 receipts. The authors report about 585 tokens per second for one stream on an RTX 5090, roughly 493 on an RTX PRO 6000 and 104 to 124 on a 16 GB RTX 5060 Ti.

These are author-run decode tests, include thinking tokens and do not measure answer quality. The README marks several figures as measured on older engine commits and not yet repeated. The code is MIT-licensed and the model pack uses Apache 2.0.

Source: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4

**Searching a raw event log beat several specialised agent-memory products in a vendor benchmark.** Hatchery reports 85.7 percent accuracy on 600 DolphinBench tasks at $4.73 using SQL and FTS5 over immutable logs. Graphon reached 84.0 percent at $11.84, while Mem0 reached 70.7 percent at $96.21.

The same approach scored 79.8 percent on LongMemEval V2, below a transcript-search system at 81.2 percent. Hatchery sells evaluation services and promotes its Tardigrade libraries; some comparisons are self-reported, prompts were tuned on 20 questions and per-query search adds latency. The proposed three-tier memory design is not implemented.

Source: https://hatchery.build/blog/the-bitter-lesson-for-agent-memory

## Releases

**NVIDIA published FailureGen, a Cosmos3-Nano checkpoint for generating robot-failure videos.** It covers three fixed motions on a bimanual YAM robot: a handover drop, pickup miss and pickup slip. The card warns that transferred failure motion may not produce a visible failure and gives no detector-improvement result. The FP32 weights occupy about 63.6 GB and the reference setup uses four GPUs. Source: https://huggingface.co/nvidia/failure-gen-yam-bimanual-inference

**Ant Group's inclusionAI released a 27B decision model in GGUF form.** SingVL S1 answers choice, yes-or-no and ordinal-scoring questions over text, JSON and up to four images in one forward pass. Files range from 16.55 GB at Q4_K_M to 53.81 GB at BF16, plus a 0.93 GB vision projector. The page states no model licence or benchmark. Source: https://huggingface.co/inclusionAI/SingVL_S1_27B_GGUF

**Claude Code 2.1.335 through 2.1.337 add remote MCP registration, managed hooks and interrupt reporting.** The releases also add a harness audit for older agent code, organisation-managed settings, extra cloud base URLs and fixes for freezes. Anthropic gives no performance measurements. Source: https://github.com/anthropics/claude-code/releases

**Ollama and llama.cpp added Qwen4-35B-A3B support.** Ollama 0.40.22 adds Qwen4 reasoning-effort levels, while llama.cpp 1.1.1 also adds Amazon Ergo, clef-omni, Apertus 1.5 and MiniCPM5 MoE. Sources: https://github.com/ollama/ollama/releases, https://github.com/ggml-org/llama.cpp/releases

## Research

**Models often answered the medical question asked without discovering the fact that determined urgency.** US Triage Bench contains 50 conversational cases reviewed by two emergency physicians, with deciding details withheld until the model asks. Across 4,500 conversations, flagship models gave unsafe advice in 20 to 48 percent under a one-line prompt and correctly handled 34 to 69 percent of patients who needed same-day care. Source: https://arxiv.org/abs/2612.04587

**An Erasure Index found that supposedly forgotten facts returned in 16 to 31 percent of the steps needed to learn them from scratch.** The method compares LoRA relearning speed after unlearning with learning invented facts. On TOFU, 15 of 24 configurations that passed ordinary forgetting checks still relearned unusually fast at every seed. Source: https://arxiv.org/abs/2612.06259

**A configuration change recovered 82 percent of a reported weight-editing gain.** A preregistered test reproduced an edited Qwen3.5-0.8B score of 48.1 percent on MATH-500, but the unedited model reached 43.4 percent when run in its model-card non-thinking configuration. The edited thinking setup used 5.9 times as many output tokens. Source: https://arxiv.org/abs/2612.06257

**Chatbot retrieval changed little after consent was withdrawn through robots.txt.** Researchers published 24 synthetic profiles, changed consent signals and queried six services for 120 days. Several services respected signals present at publication and resumed retrieval after restrictions lifted, but already indexed content largely remained retrievable after withdrawal. Source: https://arxiv.org/abs/2612.05889

**A reward model can look fair by scores while selecting worse answers for one group.** In an AAVE case study across three tasks and five reward models, speakers received worse selected answers in all 15 settings, including 12 where score audits favoured AAVE. A label-free distillation method improved selection in the authors' tests. Source: https://arxiv.org/abs/2612.06001

**Robot control did not make models resistant to hazardous text inside camera images.** When a work-order card chose the destination, an embodied system followed a dangerous instruction in 90 percent of single-step decisions and completed the hazardous placement in 16 of 20 episodes. Forged emergency-stop banners halted two systems in 60 and 64 percent of trials. Source: https://arxiv.org/abs/2612.06210

**Multimodal agents fell from 81.8 percent to 9.1 percent escape rates when puzzles required exploration and planning.** PuzzleMixEscape has 94 3D levels; humans escaped every level in the authors' test. A proposed memory system raised model escape rates by only 4.2 points. Source: https://arxiv.org/abs/2612.05847

**GUI agents approached human speed only on simple targets.** ScreenSpot-Efficiency adds 9,160 tasks from screen recordings and compares 38 models across five benchmarks, seven GPU types and 87 inference settings. Small targets, complex interfaces, zooming and extended reasoning widened the efficiency gap. Source: https://arxiv.org/abs/2612.06148

**Runway turned a 27B video foundation model into the open Praxis-1 robot policy.** Actions decoded from an imagined future had about five times the error of actions decoded from the true future, locating most remaining error in video prediction. Four checkpoints and code are released, while the leaderboard result remains author-reported. Source: https://arxiv.org/abs/2612.05913

**Three reviews find that jailbreak results depend heavily on the evaluator.** One surveys 100 papers and finds incomplete criteria sensitive to irrelevant text; another replays prompt-injection benchmarks with state and trace checks; a third audit says only 10 to 32 percent of defence papers validate their judge. Sources: https://arxiv.org/abs/2612.05583, https://arxiv.org/abs/2612.04580, https://arxiv.org/abs/2612.00254

**Language changes both safety refusals and political-neutrality measurements.** Qwen3-30B withheld help on 65.9 percent of English requests but 22.8 percent of matched Romanized Hindi requests. A separate study of 11 models in 16 languages found the prompt language explained about five times more systematic variance in the neutral point than the model choice. Sources: https://arxiv.org/abs/2612.05046, https://arxiv.org/abs/2611.40375

**Asking people to inspect evidence before AI advice raised ownership, not later accuracy.** Among 552 participants, the evidence-first group felt more ownership, but 474 returnees were no more accurate eight days later on 16 new claims. Source: https://arxiv.org/abs/2612.05758

## Economy and work

**A five-month autonomous issue-to-merge pipeline sent 67.9 percent of merged pull requests through without a human commit.** On one research data-management application, implementation was 31.0 percent of billed cost; reviewing the generated work cost 0.94 to 1.60 times implementation. The log covers one application and one workflow. Source: https://arxiv.org/abs/2612.01748

**A theoretical model says AI can make junior performance less informative for promotion.** In the two-tier firm, short-run profit always rises with AI use, but long-run profit can fall when the company selects weaker managers and workers invest less in skills. It is a model, not an observation of firms. Source: https://arxiv.org/abs/2612.01831

**Data-centre developers are using short bridge loans while the project-bond market stalls.** The Information reports a $1.125 billion one-year loan for Core Scientific sites and a $300 million bridge for Applied Digital, with a roughly $5 billion Anthropic-facility bond expected next. The report is paywalled and the terms cannot be checked here. Source: https://www.theinformation.com/articles/ai-data-center-developers-turn-to-bridge-loans-as-bond-market-freezes

## Prompting techniques

**OpenAI's mcpfs exposes MCP servers as a read-only filesystem.** The Rust demo mounts resources and skills as files and tools as executable Bash scripts, letting an agent discover them with ordinary shell operations instead of loading every definition into context. Limits include 64 MiB for the catalogue, eight concurrent calls and a five-second timeout. Source: https://github.com/openai/mcpfs

## What people are building

**pithio compresses tool output before a coding model reads it.** It keeps the original locally for a day and provides handles for expansion, grep or SQL. The author reports 91.8 percent correctness on 171 questions versus 86.5 percent without compression, with 29 percent fewer input tokens; one model and author-run tests limit the claim. Source: https://github.com/pithio/pithio

**Verdict runs Perplexity's Decider v1.3 locally on Apple silicon.** On an M5 Max, the author reports 16 questions over a 6,100-token page taking 1.8 seconds in isolated mode versus 24 seconds separately. The app uses a patched llama.cpp, is not affiliated with Perplexity and has not been tested on M1 through M4. Source: https://github.com/jamiepine/verdict

**shard pools Macs and Windows PCs over Ethernet for llama.cpp RPC.** A 253B Nemotron model loaded across one MacBook and four CPU workers, then generated at 0.042 tokens per second. The proof shows capacity rather than useful speed, and the underlying RPC has no authentication. Source: https://github.com/maddiedreese/shard

**Quire gives Jupyter notebooks local kernels and several coding assistants.** Claude, Codex or opencode can inspect cells, outputs and live variables, while parallel "arms" try two to four approaches on copied kernel state. It is single-user, Python-only and executes generated code on the local machine. Source: https://github.com/jwuthri-cloud/quire

**kapelle gives each coding assistant a worktree and branch.** Its daemon keeps sessions alive and supports orchestrated rooms and batch runs. Permission modes are filters rather than sandboxes, and the README records a write that passed after the tool refused it. Source: https://github.com/EdwardLiuyc/kapelle

**Pulse estimates subscription-quota runway for Claude, Codex, OpenCode Go and Grok Build.** It injects warnings into model context at 80 percent of a window, using undocumented usage endpoints that may change. Source: https://github.com/ashwnn/pulse

## Worth reading

**DeepMind describes literature extraction and citation auditing with page-level evidence.** Across 12 internal benchmarks covering 1,036 papers, Gemini 4 Carbon reached 0.65 mean F1 at about $1.05 per paper. On 969 references, existence checking reached 90.2 percent precision and 70.1 percent recall; the lab ran the tests and excluded paywalled sources. Source: https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/

**ArtexPot makes ordinary handling of pentest bait execute code inside the attacking system.** Seven honeypots use credentials, pickles, source code and hidden fields without prompt injection. The stock ARTEX system triggered the first six in 33 of 36 runs, with the fastest compromise in 27 seconds. Source: https://github.com/NebuSec/ArtexPot

**A builder let Claude fly a $100 Ryze Tello drone through tool calls.** A Depth Anything V2 guard rejects moves ending within 0.35 metres of a surface. Each step took about nine seconds, including 5.6 seconds of model reasoning; the post gives no trial count or success rate. Source: https://oleksgorpynich.com/claude-drone

**One investigation traces four viral AI launches to a paid promotion agency.** Doomers AI says launches start at $200,000 and seeds 80 to 100 creator accounts in the first hour; the four listed campaigns drew 2.5 million to 40.2 million views. Most operational evidence comes from the agency's own marketing, and the headline's $100,000 figure comes from an anonymous comment. Source: https://tornikeo.com/your-attention-costs-100k/

## Hacker News

**The joint cryptography statement drew 676 comments about secrecy.** The main objection was that two labs found the weaknesses independently, so equally resourced groups may repeat them. Everything about the affected algorithms remains speculation. Source: https://news.ycombinator.com/item?id=50775641

**Microsoft's FreeHand says a 200-word prompt and one Bash tool beat first-party coding harnesses.** It reports a 5.1-point average advantage across 11 settings at 49 percent lower average cost, while first-party harnesses still won on lower-tier models. These are Microsoft project results without a published limitations section. Source: https://microsoft.github.io/FreeHand/

**Mistral replaced Le Chat with Vibe, a work and coding product with more than 100 integrations.** Pro costs $14.99 a month and Team $24.99 per user. HN users offered mixed one-week comparisons with Claude, but the page gives no model specifications or benchmarks. Source: https://news.ycombinator.com/item?id=50774578

**Simulated supply-chain systems bankrupted at least one company in 49 of 58 runs.** In a separate mock store, emoji product labels raised order placement from 33.9 to 60.6 percent. Newer models varied widely, but the stores were simulated and the stages were tested separately. Source: https://news.ycombinator.com/item?id=50778904

## In brief

**Anthropic and OpenAI restricted access to cryptography findings made with unreleased models.** The labs say the mathematical weaknesses have always existed, do not affect NIST post-quantum standards and pose no immediate public threat. They will finish their own migration in the first half of 2027, but publish neither the affected algorithms nor the methods, so outsiders cannot check the assessment. Sources: https://openai.com/index/joint-statement-recent-advances-cryptography/, https://www.anthropic.com/news/joint-statement-cryptography

**New flaws affect LiteLLM and two MCP sign-in flows.** NVD describes an unauthenticated file-read flaw in Enterprise LiteLLM proxies that could expose provider keys, authorization flaws in Obot's MCP gateway and an OAuth mix-up in SiYuan. Patched versions are available; no exploitation was reported. Sources: https://nvd.nist.gov/vuln/detail/CVE-2026-145355, https://nvd.nist.gov/vuln/detail/CVE-2026-145684, https://nvd.nist.gov/vuln/detail/CVE-2026-145669

**The MI6 chief asked labs to give independent evaluators access before release.** Blaise Metreweli called open weights a one-way door and asked for crisis hotlines with China, concrete human supervision and more funding for public evaluation. The speech supplies policy demands rather than evidence of imminent recursive improvement. Source: https://www.gov.uk/government/speeches/speech-by-the-chief-of-sis-at-the-doha-forum

**YouTube will exclude fully AI-generated music from subscription royalties.** It also gives artists a voice-clone detection and takedown tool while keeping human-made music higher in recommendations. The announcement gives no effective date, definition of fully AI, detection method or rule for advertising revenue. Source: https://techcrunch.com/2026/12/05/youtube-says-its-cutting-off-fully-ai-generated-music-from-subscription-revenue/

**A UK Commons committee opened evidence on the data-centre planning framework.** It asks whether the proposed 100 MW threshold should count only IT power and how clusters affect grids, bills, water, waste heat and Green Belt land. The draft would move decisions on the largest English projects from councils to the secretary of state. Source: https://committees.parliament.uk/call-for-evidence/3749/

## Business, briefly

**Hon Hai reportedly raised monthly sales 49 percent from a year earlier on AI demand.** Bloomberg's page was unavailable and the product breakdown could not be checked, so the figure remains a headline-level company claim. Source: https://www.bloomberg.com/news/articles/2026-12-05/hon-hai-reports-49-increase-in-revenue-on-sustained-ai-demand
