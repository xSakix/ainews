+++
title = "AI Daily Digest for 17 December 2026"
description = "The New York Fed sees persistent price pressure from the AI build-out. LinkedIn reports a jump in AI engineering hires, and Google restricts access to Gemini Titanium."
tags = ["business", "models", "research", "tools"]
date = 2026-12-17T04:06:19+01:00
draft = false
+++

## Top stories

**Williams says the AI build-out is sustaining US inflation.**

New York Fed president John Williams described two economies in his December 15 speech. Investment in AI and spending by households whose stocks gained value are supporting demand. Housing and construction outside AI remain weak. Productivity growth is running at about 2.75%, against roughly 2.25% since 2019. Unemployment fell from about 4.5% to 4% this year.

With inflation at 3.75%, Williams expects supply in the AI industry to take time to catch up with demand. He considers wage growth consistent with the Fed’s 2% inflation goal and expects unemployment to ease to 3.75% by 2028. The Fed raised its target rate a quarter point to 4–4.25% last week. The speech gives one policymaker’s interpretation. It does not isolate how much AI contributed to prices or employment.

Source: https://www.newyorkfed.org/newsevents/speeches/2026/wil261215

**LinkedIn reports 71% growth in US hiring for AI engineers.**

US employers hired AI engineers through LinkedIn at a rate 71% higher in the third quarter than a year earlier. Overall US hiring on the platform spent most of 2026 running 20–25% below its pre-pandemic pace. The company reports that listings asking for AI literacy rose about 65% in a year. The requirement appears in openings for marketing managers, designers and administrative assistants.

Late in the year, the US hiring rate on LinkedIn finally rose year over year, the first such increase since July 2022. The number of jobs per applicant also increased through mid-November. LinkedIn’s chief economist considers it too early to call a recovery. Both measures reflect activity on the company’s platform, which has a different population from a representative survey of US workers.

Source: https://pulse.linkedin.com/research-and-trends/articles/look-back-at-2026

**Google limits Gemini Titanium to approved security teams.**

The new Fairwind Beacon tier admits critical-infrastructure operators, allied governments and authorized security researchers after additional review. The ordinary Fairwind tier still serves enterprise defenders. Google reports that Titanium found 140 previously unknown Chrome vulnerabilities. Five early-access research groups reported finding more than 100 previously unknown flaws in 48 hours. Neither count gives the severity distribution.

Google lists $6 per million input tokens and $30 per million output tokens. Its own tests also identify a weakness in the safeguards. Attempts to redirect the model through untrusted instructions succeeded in 65.3% of its prompt-injection tests. The performance and safety figures come from Google and its partners. In a Hacker News discussion, smaller teams questioned whether they could qualify for access.

Sources: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/, https://news.ycombinator.com/item?id=50921547

**Gemini Live Duplex keeps listening while it speaks.**

Google released two voice and video models on December 16. Live 1 supports more than 70 languages and 2,000 voices on the free and paid API tiers. In Google’s tests it completed 88% of tasks on Tau-Bench 3.0 Voice, up from 79.2% for its predecessor. Duplex can follow a camera or screen at one frame per second while producing speech. In Google’s demonstration it revises its guesses as a drawing takes shape.

Duplex averaged 88.4% on four Full-Duplex-Bench tasks covering interruptions, listening cues and competing voices. The beta is primarily tuned for English, limited to adults and subject to concurrency caps. Google warns that a listening cue can sound like agreement with harmful speech. The announcement gives a 95% discount on cached input but no measured latency or base price.

Sources: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/, https://aistudio.google.com/docs/changelog

**A Lean tool gives coding agents a counterexample before they try a proof.**

The open-source project formal asks a coding agent to describe a property of a pure function in Lean 4. Its own example claims that doubling any natural number produces an odd number. The checker returns zero as the input that disproves it. The developer can inspect that failure before paying for another attempt to write a proof. The tool itself uses no model or API key.

If a proof succeeds, the tool checks it again with a separate kernel. That establishes something precise about the specification the agent wrote. A missing requirement, a difference between the source code and its mathematical model, or a floating-point calculation represented by rational numbers can still matter to the running program. Installing the Mathlib library also requires several gigabytes.

Source: https://github.com/yamafaktory/formal

**Epoch spent about $4.5 million testing how models solve open mathematics problems.**

Epoch AI gave two OpenAI models up to $9,600 per Erdős problem, 32 times the usual $300 budget. Across 68 problems, independent retries yielded little extra beyond roughly $1,500–2,500 per problem. A single agent working longer continued to improve, as did teams that shared their work. Each tenfold increase in spending bought roughly the same number of additional solutions.

With GPT-6.2 Astra, 32 agents matched the quarter of problems solved by one agent working for three weeks. Six problems had no previously published solution, and their proofs were checked in Lean. A $300 attempt with the newer model also beat the older model’s best $9,600 result. That comparison spans just two models released 75 days apart. Costs on repeated attempts at the same problem varied by a factor of two to ten.

Source: https://epoch.ai/publications/inference-scaling-research-mathematics

## Releases

**Three labs offer models that return a decision score.** Google charges $0.10 per million input tokens for Gemini Decision 2 and nothing for output. It reports 120–170 ms per request and a 13-point gain to 79 on the Decision Index. Migrating requires recalibration. NVIDIA reports 18 ms per decision for its open 8B model on one RTX PRO 6000. Its partners used different tests. Shanghai AI Lab reports 73.76 on its own text index for its 27B model. Ollama now supports NVIDIA’s model, Clef 2 on Apple silicon and D3.1 Nano.

Sources: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/, https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/, https://huggingface.co/internlm/Sage-Decision-1.5-27B, https://github.com/ollama/ollama/releases/tag/v0.40.23

**NVIDIA cuts Qwen4’s checkpoint to 46.88 GB.** The BF16 version takes 113.65 GB. NVIDIA’s four-bit expert weights scored 86.70 versus 86.53 on GPQA Diamond at temperature 1.0. The comparison used the vendor’s setup for Blackwell GPUs with vLLM.

Source: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4

**Tencent releases streaming translation for ten language directions.** LIVoice produces text and 24 kHz speech across Chinese, English, Japanese and Korean. Tencent measured a median 4.808 seconds to first audio across eight directions. Test conditions differed across systems. Access to the roughly 14 GB weights requires approval, and the card excludes intended use in the EU.

Source: https://huggingface.co/tencent/LIVoice-Simul-4B

**Google puts agents into Gemini and Flow.** The Gemini tab handles email, calendars and web tasks in four countries. Sending messages or buying something needs confirmation, and Google Pay checkout is US-only. In Flow, eligible Ultra subscribers on desktop can assemble videos up to 60 seconds long. Planning is free during the preview, while generated media consume credits.

Sources: https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/, https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-agent-preview/

**Anthropic opens telemetry export and raises Claude Code’s parallel limit.** OpenTelemetry export leaves beta. The Rust SDK and tagged enterprise cost reporting are still in beta. Claude Code 2.1.349 raises the default cap from 20 concurrent subagents to 64, or 32 on machines with at most 4 GB of memory. Resuming an interrupted reply also stops silently repeating a command.

Sources: https://platform.claude.com/docs/en/release-notes/overview, https://github.com/anthropics/claude-code/releases/tag/v2.1.349

**Codex reports monthly spend, and the Agents API can request a revision.** Codex 0.178.0 warns at 70% and 85% of the spending limit and defaults eligible new sessions to GPT-6.3 Astra. The API’s beta outcomes feature lets a separate evaluator check a result against the user’s criteria. A two-iteration limit permits one revision.

Sources: https://github.com/openai/codex/releases/tag/rust-v0.178.0, https://developers.openai.com/api/docs/changelog

**Google shuts down the Live Music API.** Calls to the experimental real-time endpoint fail without redirection. Google points developers to non-real-time Lyria 4 at $0.10 per request. Separately, from January 12 Gemini 4 cache writes will cost 1.25 times the base input rate, with a five-minute minimum default lifetime for discounted reads and an opt-out.

Source: https://aistudio.google.com/docs/changelog

**A device standard adds support for fleets.** Anthropic and Arm describe one interface for agents to operate networks of sensors and robots, with safety limits per device. Infineon and Universal Robots describe work on compatibility. The specification remains a research preview with no published fleet-size or safety measurements.

Source: https://www.anthropic.com/news/model-hardware-standard-arm

## Research

**Remembering who learned what changes answers and negotiations.** A preprint reports that external structured memory raised belief-tracking accuracy from 69.4% to 98.6% and cut tokens per question by 72% with the same model. A small human pilot also benefited from notes. In a separate bargaining game Gemini found the high-payoff trade in 84 of 94 valid games against 35 for Claude. That behavioural fit alone cannot establish how either model represents beliefs.

Sources: https://arxiv.org/abs/2612.22006, https://github.com/petervdbempt/Theory-of-Mind-in-LLMs, https://arxiv.org/abs/2612.24649

**A model’s stated confidence misses signals already present inside it.** Across more than ten domains, researchers could predict correctness from hidden states before the model gave its self-assessment. A second team improved stated confidence on four benchmarks with five models by scoring predictions and presenting questions in batches. Gains varied with model strength and task difficulty.

Sources: https://arxiv.org/abs/2612.22939, https://arxiv.org/abs/2612.23649

**Two planning experiments separate preparation from decisions.** In a two-step task with four models, planning changed fewer than 5% of decisions when strategies conflicted, even when internal signals strengthened. In a separate one-model Sokoban test, retaining notes added 10–14 points over discarding them. Asking for concise advice up front reduced a 23-point gap to 1.9 points. Both results concern narrow tasks.

Sources: https://arxiv.org/abs/2612.24075, https://arxiv.org/abs/2612.21278

**Groups miss profitable choices when evidence is unevenly distributed.** In a coordination game with undisclosed odds, four of five model families withdrew in 75.83–99.17% of trials. An edit that shifted caution was tested on one 30B model. In a separate task, agents repeated common evidence and overlooked privately held facts. Sharing eight-byte fingerprints to identify missing facts raised Gemma accuracy from 30% to 93.8% and Qwen from 20.7% to 96.6%. Most tests used constructed problems.

Sources: https://arxiv.org/abs/2612.20286, https://github.com/EonHao/AgentEcho, https://arxiv.org/abs/2612.24280

**Physics agents improve on reference results for 30 of 41 open problems.** OpenPhysics-Bench tested 20 model and software configurations in 1,200 six-hour runs. The authors report 35 independently checked new results and stronger performance on certified calculations and proofs than on new constructions. Novelty is relative to the literature they compared.

Source: https://arxiv.org/abs/2612.18501

**Feedback can improve a score while leaving correctness unchanged.** One preprint finds that the same unit tests resist reward hacking on problems a model can solve but accept shortcuts on others. Its monitor needs some labelled examples. Another team raised accuracy on a fixed random-label benchmark from 48.93% to 57.13% in eight rounds with one bit of feedback per round. Independent test accuracy stayed near chance.

Sources: https://arxiv.org/abs/2612.20932, https://arxiv.org/abs/2612.18423

**Models silently accept implausible table entries.** Eight models in three clinical prediction tasks sometimes flagged unusual inputs only 1% of the time. Predictions shifted without an explanation. Explicit prompts to look for abnormalities helped inconsistently.

Source: https://arxiv.org/abs/2612.17152

**Additional loops usually reinforce a model’s first token choice.** In Ouro-family models another loop increased the leading token’s probability for 42–68% of tokens but changed the leader for 3–22%. At matched compute, longer reasoning improved accuracy more. A second group found loops could keep driving toward an answer after recognizing a missing premise. Training on a teacher’s refusal helped the model abstain. Both studies cover Ouro only.

Sources: https://arxiv.org/abs/2612.25599, https://arxiv.org/abs/2612.20316

**The format of a contrast changes how a model can be steered.** Prompts differing in one event variable produced better steering with less disturbance elsewhere than multiple-choice or Hangman prompts. The result covers three lexical tasks. The researchers found that the vectors encoded both the concept and parts of the prompt format.

Source: https://arxiv.org/abs/2612.20485

**Two papers ask what cognitive benchmarks actually measure.** A perspective paper proposes combining interpretability and psychology experiments to distinguish mechanisms behind equal scores. It offers no new measurements. A separate three-level test in 2D and 3D environments found gaps between multimodal performance and recognizing the consequences of one’s own actions. Its definition of self-awareness is specific to the authors’ protocol.

Sources: https://arxiv.org/abs/2612.19611, https://arxiv.org/abs/2612.24503

**A short training run adapts image encoders to panoramas.** 360-JEPA used 85,000 panoramas and 1.5 GPU-hours. Rotated segmentation improved on 15 of 16 encoders, and DINOv3-L gained over ten points on depth accuracy in the authors’ benchmark.

Source: https://arxiv.org/abs/2612.22573

## Economy and work

**OpenAI and Anthropic count how much work passes through agents.** OpenAI says agent products generated 76% of its enterprise output tokens in November, up from 38% six months earlier. The top tenth of firms used 8.1 times as many output tokens per active user as the median firm, up from 4.9 times in May. Anthropic says its internal platform ran 43,000 agents concurrently in October alongside 5,300 employees. Agents authored over 90% of merged changes. These are the labs’ own counts. Tokens and concurrent processes do not measure equivalent hours of human work.

Sources: https://openai.com/index/enterprise-ai-in-2027, https://www.anthropic.com/institute/scaling-agents

**Meesho filters automated review findings before developers see them.** Separate agents flag possible functional, security and performance defects. A verifier follows each finding through callers and dependent services, then a final pass removes duplicates. The customer account describes tracking the share of comments that developers resolve but gives no detection or time-saving rate.

Source: https://openai.com/business/customer-stories/meesho-code-review-codex

**SpaceX projects 500 permanent jobs at its $24 billion Starbase data center.** Draft municipal minutes reported by Business Insider put peak construction employment at about 5,500. Of the permanent roles, 85 would be in engineering and project leadership. The projected hourly pay is $25–38. SpaceX supplied the estimates in seeking property-tax relief, and the terms can change.

Source: https://www.businessinsider.com/spacex-pay-workers-ai-data-center-starbase-texas-hourly-salary-2026-12

**Insurance brokers expand AI pilots into quoting and claims.** A BCG partner quoted by Fortune reports reductions of up to 40% in time to quote and 50% in processing some claims. The figures are consultant estimates. Legacy systems, expensive models and too many simultaneous pilots can reduce returns.

Source: https://fortune.com/2026/12/16/insurers-are-betting-big-on-ai-heres-where-they-are-seeing-gains-and-changing-workflows-from-underwriting-to-claims-processing/

**Most finance chiefs in a US survey expect to spend more on AI.** Of 227 CFOs surveyed by Grant Thornton, 84% expected higher spending in 2027 and 48% planned a significant increase. Some 52% expected higher learning and development costs. These are self-reported plans from a small advisory-firm sample.

Sources: https://www.cfodive.com/news/cfos-expect-ai-boost-2027-profits-grant-thornton-tech-roi/886088/, https://www.cfodive.com/news/cfos-eye-ai-margin-ahead-2027-zuora-cofo-tech-roi/885949/

**Backblaze’s drive purchases concentrate in larger capacities.** Drives of 20 TB or more accounted for 96% of third-quarter deployments. Availability kept new models out of the mix, according to reporting on its quarterly drive figures. Nikkei separately reported pressure on conventional DRAM from demand for high-bandwidth memory. Its headline and introduction did not establish the size of the price gap.

Sources: https://asia.nikkei.com/business/tech/semiconductors/conventional-dram-price-tops-advanced-memory-chips-on-ai-boom, https://www.theregister.com/storage/2026/12/15/backblaze-says-ai-hard-disk-shortage-limits-its-choice-of-drives/5316684

**Citi warns cardholders about giving agents account credentials.** Business Insider reports that the bank distinguishes entering card details in some tools from authorizing a third party to access the account. Its customer email offers guidance and gives no loss figures.

Source: https://www.businessinsider.com/citi-credit-cards-ai-agents-2026-12

**South Korea sets out plans for free public AI agents.** Fortune reports that the service is intended for about 52 million citizens and would book trains or reserve public facilities by phone, text, app or television. Domestic models have priority. The announcement gave no usage or cost figures.

Source: https://fortune.com/2026/12/16/south-korea-free-ai-agents-homegrown-models/

## Prompting techniques

**Retries narrow the gap between polite and rude instructions.** Across five models and 250 coding problems in four South Asian languages, polite requests led by 1.14 points on average by the tenth attempt. The rudest form won four of five Hindi comparisons. Effects were small and depended on language and model. Source: https://arxiv.org/abs/2612.24854

## What people are building

**Three inference engines report what happens when model weights exceed GPU memory.** Magnitude reports median Qwen4 decoding of 710 tokens/s on an RTX 5090 and 77 on a 3060 with a 4K prompt and speculative decoding. SSD speed matters once weights exceed memory. Basalt reports 215 input tokens/s at 16,384 tokens on a 5090 paired with a 5060 Ti. Its engine requires Blackwell. Unsloth says it streams a 110 GB table from a 233 GB installation with 64 GB of combined memory. It gives no decoding speed. The projects measure different workloads.

Sources: https://github.com/magnitudedev/magnitude, https://github.com/jesdga95/basalt/releases, https://github.com/unslothai/unsloth/releases

**llama.cpp adds server service mode and explicit model unloading.** Version 1.2.0 extends the expert cache and supports Clef 2, Cohere Transcribe 2.0 and Nemotron Decision. A following Android build reports a 1.6–2.3-fold prompt-processing improvement on a single Adreno 840 device. Source: https://github.com/ggml-org/llama.cpp/releases

**A compiler packs TinyLlama and its weights into a 642 MB executable.** The aot-llm developer reports 113–128 tokens/s on eight M1 Pro CPU threads against 86–117 for Ollama or llama.cpp. Warm startup took roughly 0.2 ms. Its Metal path was slower than Ollama, and the Unix compiler supports a batch of one, a limited set of formats and no mixture-of-experts models.

Source: https://github.com/p10node/aot-llm

**PolyAct’s parallel coding benchmark comes with a higher bill.** On ten tasks run together, the project reports 206 of 240 against 78 for a single-agent baseline at 6.57 times the cost and 2.38 times the time. For tasks run individually the comparison was 206 against 196, at 2.07 times the cost and 0.21 times the time. The author does not define the multipliers or document isolation between parallel tasks.

Source: https://github.com/ringlochid/polyact-cli

**A browser detector struggles most with human drafts polished by AI.** At a 1% false-positive rate Authentic reports finding 95.2% of AI-written work documents and 87% of LinkedIn posts, but only 42.5–53.8% of edited human drafts. It flagged 0.70% of 50,000 human documents predating ChatGPT. The author describes the local verdict as a signal for review. Text below 75 words gets none, and the weights have a noncommercial license.

Source: https://github.com/mrgeorge/authentic

**Two desktop agents publish timings for different parts of a command.** Opensky’s author measured a scroll command at 266 ms with generated speech on a Mac. Hacker News readers questioned how transcription timing relates to a complete interaction. DeskDive reports 5.74 ms for a 1080p screen capture and 49.32 ms for a control step on Linux with an RTX 4090. These measurements do not establish which system completes a user’s task faster.

Sources: https://github.com/saadkamal/opensky, https://news.ycombinator.com/item?id=50920909, https://github.com/lymvista/DeskDive

**Two phone apps take different routes to local AI.** LocalGPT pairs a phone with an existing model server. Its authors recommend encrypted transport, and optional external services receive the data sent to them. Media Search indexes files on Android 12 or later using a roughly 462 MB embedding model. It indexes only the first ten pages of each PDF and excludes audio tracks inside videos. No search speed is reported.

Sources: https://github.com/yazinsai/localgpt, https://github.com/sohamw03/media-search

**Two lightweight clients keep different parts of an agent local.** The nxa macOS installer weighs 1,396,401 bytes in the author’s measurement, with the model running separately. Arden keeps memory in Markdown and state in SQLite, and offers encrypted iPhone synchronization. Its claims about surviving restarts and gating payments with Touch ID lack a published demonstration.

Sources: https://github.com/immane/nxa, https://github.com/arden-hq/arden

**Gremlins asks whether tests catch deliberate changes to Go code.** The tool reports which altered versions still pass, so a developer or agent can add tests and rerun them. Its guide distinguishes equivalent changes that no test should catch. It gives no measured improvement in test quality. Source: https://gremlins.dev/0.9/usage/agents/

**CADground turns a scan into editable CAD geometry.** In a 40-second demonstration an agent navigates a 3D scan, measures a roof and checks the resulting geometry against the scan. The early release provides no accuracy benchmark. Source: https://github.com/flatlogic/cadground

## Worth reading

**A verifier checks 60 further mathematical statements against Mathlib.** Andrew Sutherland reports that all 480 checks passed for 60 of 62 additional statements associated with the Alpöge proofs. Three runs needed a single-thread retry after a stack overflow. Readers on Hacker News found the identifiers difficult to interpret. Lean checks the statement supplied. A mathematician still has to establish that it expresses the intended result.

Sources: https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html, https://news.ycombinator.com/item?id=50899093, https://math.mit.edu/~drew/alpoge-anon-claude/index.html

**Two vLLM investigations distinguish hardware effects from software behaviour.** On eight AMD MI355X GPUs a trace suggested slow communication, yet a transfer expected to take 0.16–0.26 ms sat in a 7.81 ms gap. Fixing host stalls and a matrix kernel raised throughput by up to 63% in decode-heavy tests and 48% in prefill-heavy tests on that node. A separate team matched sampled-token log probabilities bit for bit between four NVIDIA GPUs and eight Atlas NPUs. Its guarantee covers one model’s forward pass before the training update, with gradients recomputed separately.

Sources: https://blog.vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce, https://blog.vllm.ai/blog/2026-12-15-zero-mismatch-gpu-atlas950-deepseek-v41

**A change in download counting complicates comparisons on Hugging Face.** Nathan Lambert tracked roughly 1,900 models and saw 40–50% drops in successive periods as libraries stopped counting cached loads. He also cites a traffic cap. The free portion of his analysis supports a change in measurement, while his view that usage continues to grow is an interpretation.

Source: https://www.interconnects.ai/p/can-you-trust-hugging-face-downloads

**Two OpenAI researchers put a cost on asking for advice.** Hemanth Asirvatham and Elliott Mokski argue that explaining a situation can consume more time than expert advice saves, particularly in a courtroom or classroom. They expect asynchronous work to respond differently. Their essay presents an argument without measurements. Source: https://openai.com/index/the-judgement-bubble

**Open-model advocates challenge proposals to restrict access.** Hugging Face argues that proprietary systems have also played a role in security incidents and that outsiders cannot inspect all safeguards. An open letter debated on Hacker News opposes identification checks and release bans. Both interventions make policy arguments. Neither offers a new comparative risk measurement.

Sources: https://huggingface.co/blog/huggingface/hugging-face-memo-series-security, https://news.ycombinator.com/item?id=50913048, https://openintelligence.foundation/protect-open-models/

**An essay contrasts the colors people see with those they name.** Programmer Tris compares an estimated ten million distinguishable colors with 2,369 Pantone names to argue that written text captures only part of human experience. The comparison illustrates an opinion about training data and does not measure its size. Source: https://www.namtao.com/it-s-not-wasted-data

## Hacker News

**Workers describe the cost of checking colleagues’ chatbot output.** One Hacker News participant described assistants connected to Slack replacing direct conversations. Others asked who should verify a plausible bug report before forwarding it. These are individual workplace accounts. Source: https://news.ycombinator.com/item?id=50927814

**Radiologists question what a CT-report benchmark counted as failure.** The benchmark owner reported failure on 81–93% of complete reports from general models. A radiologist noted that clinicians often see earlier images and reports. The thread did not resolve the scoring definition, and no independent replication was cited. Sources: https://news.ycombinator.com/item?id=50917761, https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/

**Developers disagree over the future price of AI tools.** One group expects falling costs per token to bring prices closer to hardware and electricity costs. Others expect subsidies to end and the market value of easily reproduced work to fall. The discussion offers no new price series. Sources: https://news.ycombinator.com/item?id=50911359, https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/

**Readers challenge a private coding benchmark for DeepSeek Flash.** Commenters questioned rankings and near-100% cache-hit rates for competing models. A separate index recorded a 12-point coding gain with DeepSeek’s own software. Individual coding experiences varied, and the private test cannot resolve the disagreement. Sources: https://news.ycombinator.com/item?id=50922254, https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark

**A security writer argues that old patch backlogs have become more expensive.** Brian Krebs says automation changes the economics of targeting neglected systems. Readers questioned whether small defenders can obtain comparable tools. Their predictions about future attacks are opinions. Sources: https://news.ycombinator.com/item?id=50914441, https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/

**An essay asks who chooses the problem when AI supplies answers.** The fast.ai author argues that learning to identify a worthwhile problem requires different practice from solving an assigned one. Readers countered that brainstorming with a model can also support problem selection. The discussion offers no new experiment. Sources: https://news.ycombinator.com/item?id=50921804, https://www.fast.ai/posts/2026-12-09-problem-finding/

**ReverseBench raises questions about memorized answers.** The maintainer says a leading Claude model sometimes cited benchmark answers with tools and web access disabled. Readers asked how independent evaluators could establish what a closed service does internally. The finding comes from one maintainer. Sources: https://news.ycombinator.com/item?id=50888823, https://github.com/nagisanzenin/ReverseBench

**Readers ask what a neural compression test should count.** Voyage AI uses next-token probabilities for lossless text compression. Commenters argued that possible overlap with Wikipedia training data and the size of the decoder matter when comparing compression ratios. The evaluation is the vendor’s own. Sources: https://news.ycombinator.com/item?id=50913660, https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/

**Hiring managers revisit take-home coding tests.** Hacker News participants suggested discussing previous projects or asking a candidate to review code with known defects. The small discussion records preferences without comparative hiring outcomes. Source: https://news.ycombinator.com/item?id=50903238

## YouTube

**Two AI Engineer talks follow agent-written changes through review.** PostHog’s Alex Lebedev describes turning product errors into proposed fixes and checking them after merge. The title credits agents with 6,000 shipped pull requests without an independent count. Stephen and Cassandra Chin show tools that connect a change with the commands and tests from the actual session. Their project demonstration gives no comparative figures.

Sources: https://www.youtube.com/watch?v=bQp756z71R0, https://www.youtube.com/watch?v=8DEN90VhnRo

**DeepMind describes six weeks of work on a quantum-memory proof.** Stanford physicist Patrick Hayden used Gemini and Lean to finish a stability argument for a passive three-dimensional quantum memory. The lab credits earlier community breakthroughs. Its account does not quantify which parts the model produced or checked. Source: https://www.youtube.com/watch?v=gDcIGyv1BKI

**A Czech bank keeps production deployment under human control.** In the Czech-language AI v kostce podcast, Česká spořitelna engineering chief Jaroslav Rychna discusses token budgets, automated checks and training more than 1,000 people. He reports slower junior hiring. These are the bank’s experiences. Source: https://www.youtube.com/watch?v=M4amh2ua1VI

**A Harvard panel examines what happens to private spiritual conversations.** Berkman Klein Center speakers discuss the use of chatbots for prayer and confession and cite OpenAI’s estimate of over 70 million religion-related requests per week. They raise questions about who controls that material and how an assistant acquires authority. Source: https://www.youtube.com/watch?v=Mj4VuZTrYnE

**Biotech founders judge a prediction by the experiment it saves.** On Latent Space, Dyno Therapeutics founders Adrian Veres and Sam Sinai distinguish predicting a laboratory result from predicting patient outcomes. Their argument about the value of failed experiments reflects their company’s experience. Source: https://www.youtube.com/watch?v=2AP6Cdi0Csk

**A Swiss economist discusses AI and unemployment on SRF.** In the German-language News Plus, ETH Zurich researcher Michael Siegenthaler attributes roughly half the rise in unemployment since 2022 to AI. The episode description does not specify the unemployment measure or identification method, both necessary for interpreting the estimate. Source: https://www.youtube.com/watch?v=fsqcoZWAj-c

**A Slovak podcast asks what AI companions teach about relationships.** In SME’s Srdečne, educator Veronika Valkovičová argues that a service designed to keep answering may encourage unrealistic expectations of a partner. She acknowledges its appeal for isolated people and discusses the commercial interests involved. This is her interpretation. Source: https://www.youtube.com/watch?v=8CdG_AVTsvw

## In brief

**Four US states ask a court to require independent checks before high-risk AI development continues.** Rhode Island, Kentucky, New Mexico and New Hampshire filed suit on December 16. The plaintiffs seek independent oversight and disclosure of incidents. Four former lab researchers submitted statements alleging safety standards were weakened before launches. The filings contain allegations. A court has yet to rule on the requested halt.

Sources: https://riag.ri.gov/press-releases/attorney-general-neronha-bipartisan-coalition-sue-ai-companies-seeking-independent, https://techcrunch.com/2026/12/16/former-ai-researchers-allege-openai-and-anthropic-bent-safety-standards-to-stay-competitive/

**The FTC proposes a $1 billion settlement over children’s access to Gemini.** The FTC alleges that Google enabled chatbot and search features for children under 13 without adequate notice and parental consent. The proposed order requires parental controls, a search option without Gemini chat and deletion of data absent consent. The commission voted 2–0. The order requires court approval.

Sources: https://www.ftc.gov/news-events/news/press-releases/2026/12/ftc-will-require-google-pay-record-1-billion-settle-charges-it-violated-childrens-privacy-law, https://news.ycombinator.com/item?id=50921426

**Security teams report shrinking time to respond to disclosed flaws.** An Airbus executive counted 65 highest-priority vulnerabilities through August against ten in all of 2025, without a breakdown by discovery method. Reports of incidents involving VMware vCenter and FortiWeb describe exploitation after fixes became available. In the FortiWeb case researchers observed activity six days after the advisory. Attribution to AI in individual incidents remains uncertain.

Sources: https://www.theregister.com/cyber-crime/2026/12/16/airbuss-all-hands-bug-alarms-go-off-65-times-as-ai-flaw-finding-goes-into-overdrive/5316379, https://www.bleepingcomputer.com/news/security/cisa-vmware-auth-bypass-flaw-now-exploited-in-ransomware-attacks/, https://www.theregister.com/security/2026/12/15/critical-vmware-vcenter-auth-bypass-bug-exploited-to-hijack-sso-directory-and-steal-secrets/5316858, https://www.theregister.com/security/2026/12/16/critical-fortinet-authentication-bypass-flaw-under-attack/5317115

**US lawmakers propose taxing power used by large AI data centers.** The bill sets out ten cents per kWh for centers with 20–500 MW of peak demand and twenty cents above 500 MW, with exemptions for government and university-only facilities. Sponsors project over $440 billion in ten years. The bill has been introduced and the estimate is theirs. Source: https://www.theregister.com/on-prem/2026/12/16/democrats-want-ai-datacenters-to-pay-for-their-power-habit/5317077

**Hardware vendors publish two different measures of inference capacity.** Hygon lists 288 GB of HBM3E and 7.2 TB/s of bandwidth for its liquid-cooled S4000. Its rack comparisons assume ideal conditions. Gimlet Labs reports over 1,600 tokens/s on an 816B model by splitting input processing and decoding between NVIDIA and Cerebras. That private preview gives no GPU-only baseline, price or latency.

Sources: https://www.tomshardware.com/tech-industry/artificial-intelligence/hygon-unveils-290-billion-transistor-ai-accelerator-claims-up-to-70-percent-of-the-performance-of-gb300-at-the-cost-of-efficiency-nvidia-retains-6-49x-performance-per-watt-lead-in-fp4-operations, https://www.theregister.com/systems/2026/12/16/gimlet-labs-serves-up-nvidia-gpus-on-cerebras-dinner-plate-sized-chips-for-super-fast-inference/5316845

**Chipmakers announce new US manufacturing commitments.** TSMC’s Texas project is valued at about $22.6 billion with 2,099 first-phase jobs and no production date. Samsung’s Taylor plan rises from $37 billion to as much as $133 billion, and Apple commits $8.5 billion to US-made Micron memory from 2028. The figures describe commitments rather than operating capacity. Source: https://www.theregister.com/public-sector/2026/12/16/merry-chipmas-tsmc-samsung-micron-cap-off-banner-year-with-massive-us-investments/5317155

**NVIDIA’s chief appears before a closed House session.** Reporting places Jensen Huang before lawmakers on December 16 after federal prosecutors charged three men over the alleged diversion of about $2.5 billion in server equipment. NVIDIA says it is cooperating. The charges remain unproven, and the closed session supplies no public testimony. Source: https://techcrunch.com/2026/12/16/nvidia-ceo-jensen-huangs-affair-with-alleged-chinese-spy-a-timeline/

## Business, briefly

**Cyera raised $1 billion at a reported $20 billion valuation.** The company sells tools that monitor and approve agents’ actions. Its valuation was $12 billion in June. No revenue or customer count accompanied the figures. Sources: https://techcrunch.com/2026/12/16/cyera-a-cybersecurity-startup-focused-on-agent-safety-raises-1b/, https://techcrunch.com/2026/12/16/cognition-acquires-zellic-its-second-cyber-acquisition-in-as-many-months/
