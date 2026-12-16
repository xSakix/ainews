+++
title = "AI Daily Digest for 16 December 2026"
description = "Anthropic tracks a widening productivity gap across US industries, GitHub changes the price of code review, and Google gives musicians control over individual parts of a song."
tags = ["research", "tools", "models", "projects"]
date = 2026-12-16T04:26:15+01:00
draft = false
+++

## Top stories

**Productivity growth accelerated six points more in the most AI-exposed industries.**

Anthropic's December 15 comparison found that since 2025, annual US labor productivity growth accelerated six percentage points more in the most AI-exposed quarter of industries than in the others. Relative unemployment and pay showed no comparable change. The authors cannot isolate AI from other changes in those industries, and the separate panel reporting personal productivity gains consists of Claude users.

The authors measured real value added per hour across 63 US industries through the second quarter of 2026. They compared recent growth with each industry’s own 2020–24 trend. Banks, data processing and software were among the most exposed. Choosing an earlier starting point for the comparison produced a smaller break from trend.

Source: https://www.anthropic.com/research/economic-index-december-2026-report

**GitHub cuts automatic Adaptive review prices for 17 days, then changes the default in January.**

GitHub says automatic Adaptive reviews dispatched December 15–31 Pacific time cost 30% less. Adaptive can pick Lite, Balanced or Max within an administrator’s cap. GitHub estimates typical average credit consumption per review at $0.25, $1.50 and $10 respectively, so the effort selected matters more than the temporary discount; manual reviews and fixed-effort reviews do not qualify. On January 14 Adaptive replaces Balanced as the built-in default only where no setting overrides it.

The discount lasts until 23:59 Pacific time on December 31. Each review shows which level Copilot selected. Teams that want to keep Balanced after January 14 can select it explicitly. Settings saved during the preview can now apply even in organizations that had turned preview features off.

Source: https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/

**Google DeepMind launches Lyria 4 for editing an existing recording.**

Musicians can change one instrumental part in Flow Music or translate lyrics while preserving the original melody. Google specifies 48 kHz audio and tracks from 45 seconds to roughly five minutes. The Gemini API accepts instrumental uploads at launch, while vocal uploads are due later. The Gemini app preview is for eligible Ultra subscribers and initially omits editing.

The change begins before the first note. Google says the model makes a timestamped plan that identifies the instruments, tempo, lyrics and transitions for each section. Its example maps a 48-second track at 92 beats per minute. A musician who wants to change the chorus can point the model to that part of the arrangement and keep the rest of the take.

Source: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/

**OpenAI closes self-serve fine-tuning.**

December 15 was the cutoff for new training jobs and for inspecting job history through the API or dashboard, brought forward from January 6, 2027. Applications can still call existing fine-tuned model IDs for inference until the corresponding base model shuts down. This is the effective cutoff following restrictions on new customers in May and inactive customers in July.

The change separates running a model from keeping its training records. An application can continue to serve its customized model while its developer loses access to the events and checkpoint metrics behind it. Organization owners also lose the API controls for granting and revoking checkpoint access across projects. Permissions already granted remain in force.

Source: https://developers.openai.com/api/docs/deprecations

**Three graphics cards serve more Qwen users, but one conversation slows down.**

QEngine 2.4.0, released December 15, puts one Qwen4-35B-A3B replica on two cards and another on the third when each card has at least 22 GB. On the maintainer’s three RTX 3090s, 16 simultaneous 256-token prompts and replies delivered 2,123 tokens per second in aggregate against 1,820 in version 2.3.0. One conversation slowed from 551–560 to 459 tokens per second because it used only the two-card replica.

The release makes a trade for a shared machine. With two copies of the model, a second batch of requests can make progress on the third card. Someone running one long interactive session has no second batch to send there. The aggregate result describes a server with a queue of short requests, all measured on the maintainer’s hardware.

Source: https://github.com/bpx03/QEngine/releases/tag/v2.4.0

**One employer attributed 60% of delivery time to integration.**

In his December 15 notes from a Rishikesh software retreat, Martin Fowler reports one participant's six-year measurement at a large enterprise: integration issues accounted for 60% of cycle time. Participants described using agents to extract information from accumulated reports, but discovering data without its provenance left other systems unable to trust it. The account comes from a meeting under the Chatham House Rule, and the figure describes one employer.

Fowler records another participant’s account of a chief executive who spent time getting teams to agree on terminology. That made their systems easier to integrate. An agent could retrieve a figure from an old report, but the receiving team still needed to know where the figure came from and what its author meant by it.

Source: https://www.martinfowler.com/fragments/2026-12-15.html

## Releases

**Gemini CLI changes its default sandbox.** Version 0.74.0 ships the bundled CLI on Node 22 and omits global npm and npx in the default image, with an opt-in for workflows that need them. The same release puts a time limit on web search and stops retries after cancellation. Google provides a changelog but gives no measured effect on search latency.

Source: https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.0

## Research

**Judges spot promising patches without saving execution time.** Salesforce tested twelve language models on 448 proposed code changes across 62 optimization tasks. Eleven judges could discriminate better than chance from a plan, but ranking five alternatives did not reduce the time per successful improvement in a replay using measured runtimes. The two strongest judges lost their advantage over the agent's own reviewer once both saw only the initial idea.

Source: https://arxiv.org/abs/2612.21234

**A model can use a wrong attempt without following it down the same path.** FLEx compares next-token scores with and without the failed attempt in context. Across six benchmarks and eight models, it raised the fraction of problems solved within eight attempts by 3.3 percentage points over fresh independent attempts and 11.5 points over sequential retries. It needs access to token scores and a way to identify failed attempts.

Source: https://arxiv.org/abs/2612.21487

**Remembering where objects were helps answer questions after they leave view.** LiveSpace builds a persistent spatial map from a video and retrieves observations for each question. Against the authors' online Qwen3.5-9B baseline, accuracy rose 5.5 percentage points on UCS-Bench and 7.9 points on OVO-S-Bench, while mean time to a complete answer rose from 0.47 to 1.25 seconds and from 0.35 to 0.98 seconds respectively.

Source: https://arxiv.org/abs/2612.18693

**LoopServe schedules work inside each generated token for models that repeatedly apply the same network block.** On four looped models it handled twice the request rate of loop-sglang at matched latency and identical adaptive criteria, a comparison specific to architectures with repeated layers and variable computation depth.

Source: https://arxiv.org/abs/2612.20507

## Economy and work

**Anthropic makes its usage index monthly.** On December 15 the company released standardized product-usage series through October, with chat history back to April 2024 and first-party API and Claude Code series from April 2026. Data will follow each month by about 45 days. The classification pipeline changed, so comparisons with previously published estimates need care, and these are observations of one provider’s customers.

Source: https://www.anthropic.com/research/economic-index-data-release-december-2026

**Five models leave most Copilot workflows.** GitHub confirmed December 15 that its retirement of Fable 5, Haiku 4.5, Gemini 3.8 Flash, Gemini 4 Argon and Grok 4.6 took effect December 14 across most Copilot experiences. Individual annual subscribers retain Haiku 4.5. Kimi K3 has a separate December 18 cutoff; replacement models can depend on organization policy.

Source: https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/

**Four Nvidia products reportedly lose their route to Chinese buyers.** Two people familiar with the matter told Reuters that Nvidia had suspended deliveries of four products that US controls still permit, including the L20, RTX Pro 5000 and RTX Pro 6000D. These chips mainly run models, and some customers also train smaller models with them. Reuters could establish neither the reason nor the duration. Nvidia did not immediately comment.

Source: https://www.reuters.com/world/china/nvidia-halts-china-shipments-ai-chips-that-comply-with-us-export-rules-sources-2026-12-15/

**US officials reportedly seek $50 billion for classified AI computing.** The Washington Post cites two current and two former US officials on the administration seeking roughly $50 billion in extra Defense Department AI funding. Classified facilities require isolated networks and vetted construction crews, which complicates adding compute even if Congress funds the request. The sum is reported as a request, without an appropriation or a public spending breakdown.

Source: https://www.washingtonpost.com/national-security/2026/12/15/boost-ai-capacity-pentagon-requests-50-billion-computing-power/

## Prompting techniques

**Replay uncertain audio before assigning speakers.** OpenAI's December 11 cookbook supplies four eight-minute AMI meeting excerpts and human reference annotations. It shows how to ask for timed speaker segments, replay ambiguous spans, then score text errors and speaker-time errors separately. Overlap can change word order and counts separately for each active speaker in the timing metric, so a good transcript alone does not establish correct attribution.

Source: https://developers.openai.com/cookbook/examples/audio/diarization/audio_understanding_diarization

## What people are building

**An offline viewer separates tokens billed across a run from its largest request.** Vora Compute showed 144 coding-agent runs and 1,137 requests on December 15. One Python duration-parser task used 311,871 cumulative input tokens over 18 requests, yet its largest input was 21,959; the requested output allowance brought the potential reservation for that request to 53,959. The authors did not test a smaller context window, which could change both admission and history compression.

Source: https://github.com/voracompute/agent-token-traces

**AMDA runs a CUDA build of llama.cpp on an AMD GPU.** The project shown December 15 uses a 10.04 MiB Rust runtime that calls the Linux kernel’s GPU interface directly. On a rented MI300X, the developer reports 337.3 generated tokens per second on four-bit Qwen2.5-7B against 302.3 with stock ROCm; the test decoded 64 tokens, and results for that workload establish little about compatibility with other CUDA programs.

Source: https://github.com/cleett/amda

**SphereLUT pairs a small draft model with a grammar for JSON.** In the December 15 demonstration, Jordan Endres combined compressed Qwen2.5-7B with a half-billion-parameter draft model using 3.85 GiB of video memory together. The developer reports 260.83 tokens per second for JSON alone, 3.12–3.64 times the tested llama.cpp JSON-schema mode, with valid JSON in 50 of 50 cases. This result measures a constrained output task, and the reported free-text gain was 1.503 times its own baseline.

Source: https://github.com/inSeas0n/SphereLUT

**Callback measures a voice assistant from the caller’s recording.** The December 15 demonstration replays scripted callers and disturbances, recording both sides on the same clock to measure reply delay, interruptions and overlapping speech. In the author's test of the unmodified LiveKit starter, hosted replies had a median delay of 2.47 seconds; the illustrated 3.62-second reply was a single sentence, and the tool’s default limit of 1.5 seconds is configurable.

Source: https://github.com/imshivamb/callback

**A desktop editor cuts talking-head video by deleting transcript words.** Hubnx Video’s December 15 demonstration uses NVIDIA Parakeet v3 for transcription, Silero for voice detection and MediaPipe to locate the speaker for vertical crops. The project claims captions in 25 European languages and export up to 4K. Offline editing requires an initial speech-model download of roughly 670 MB. Source: https://github.com/hubnx/video

**Purr explains a branch before a pull request exists.** In the tool shown December 15, a reviewer can hide comments, tests or lockfiles, hover a changed line and request a walkthrough. Explanations use the reviewer’s Claude Code login or a local Ollama model; the filtering is optional and can hide changes worth reviewing. Source: https://github.com/tautvilas/purr

**Vybelog records when a coding agent changes its mind.** The preview shown December 15 uses Dolt and five MCP tools to let agents attach evidence to decisions and mark earlier conclusions as superseded. The author describes daily use on one machine; the memory service does not schedule agents or enforce permissions. Source: https://github.com/vybesystem/vybelog

## Worth reading

**Running Qwen locally puts two different limits on context.** On December 15 the LiteRT team reported 4,379 prompt tokens/s and 125 generated tokens/s with its new Q2 weights on a 16 GB RTX 5080 laptop, using 14.2 GiB and single-token decoding. The distinction matters because the headline's 10K tokens/s is input processing on another GPU. The compact model solved 22 of 24 multi-step coding tasks against 23 for Q4 and lost accuracy on knowledge and vision tasks in the team's tests. An r/Qwen_AI poster described about 900 tasks delegated by Claude to Qwen4-35B-A3B on a 64 GB Mac Studio. The operator reported that a 4K context setting truncated roughly 28K tokens of instructions and tool definitions, and that increasing the setting to 32,768 stopped most loops. The poster's $45 estimate for an equivalent week of API work excludes local electricity and hardware costs and comes from a single workflow.

Sources: https://huggingface.co/blog/litert-community/qwen4-16gb-24gb-litertlm, https://old.reddit.com/r/Qwen_AI/comments/1yl3jdo/i_gave_qwen4_35b_a3b_a_real_job_for_7_days/

## Hacker News

**A Go build gained 75 MB from two AI SDKs.** The original developer attributed the increase to adding Anthropic's and OpenAI's packages. A second developer described a different app dropping from more than 120 MB to 80 MB after removing several uses of reflection that kept unused methods in the executable. An OpenAI API team member linked a fix and reported a 20% reduction in their own test, which used a different binary.

Source: https://news.ycombinator.com/item?id=50906767

**Ten internal tools and ten separate audiences.** An Ask HN poster counted about ten AI-built tools on a team whose members mostly used their own creations. A tools engineer described documentation, error handling and support as the extra work that sharing creates. A counterexample came from a company where teams routinely use custom Jira dashboards and see little benefit in consolidating them. These are workplace accounts without a representative sample. Source: https://news.ycombinator.com/item?id=50908326

**Go's self-review rule raises a question for maintainers.** Developers discussing the Go project's requirement that contributors understand submitted work observed that determining whether someone reviewed their own patch can consume the review time the rule aims to protect. One participant raised patch-size limits as an enforceable alternative while noting they are easily gamed. The suggestions are individual proposals. Source: https://news.ycombinator.com/item?id=50905666

## YouTube

**A verifier grades an agent's work in Harbor.** On Latent Space, Alex Shaw, cofounder of Manifest, walks through a sandboxed task and its verifier. The hosts describe an agent that solved its task honestly before pretending to cheat when asked. This is a reported example rather than a failure-rate estimate. Source: https://www.youtube.com/watch?v=RCHv_id4yJU

**Data centers put pressure on energy permitting.** Bloomberg reporters Zahra Hirji and Ari Natter discuss the infrastructure bill with Sarah Holder. They explain why speeding up permits leaves open which projects actually get built. Source: https://www.youtube.com/watch?v=StjYu2FdbNU

## In brief

**False offers of civilian work led job seekers to Russia.** Anthropic says records from a Moscow-based recruitment business suggest at least 15 people traveled to Russia after being offered noncombat jobs. The records indicated that recruiters intended to enlist them as frontline soldiers. Anthropic has not contacted the individuals or confirmed their eventual assignments. Anthropic, Meta and OpenAI say they suspended accounts connected with the operation.

Source: https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia

**Anthropic proposes putting independent evaluators inside frontier labs.** Its seven proposed principles would give evaluators access to assess both model risk and the developer’s safeguards and give governments authority to intervene when the evidence indicates catastrophic risk. For developers exceeding a revenue or spending threshold, Anthropic would cover models trained with more than 10²⁵ floating-point operations. Anthropic calls training compute an imperfect proxy and acknowledges that its own experience hosting evaluators is recent.

Source: https://www.anthropic.com/news/policy-principles-embedded-evaluators

## What to watch

GitHub lists December 18 as the retirement date for Kimi K3 in Copilot. Its temporary review discount ends December 31, ahead of the January 14 change to the default review setting.
