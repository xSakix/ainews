+++
title = "AI Daily Digest for 28 December 2026"
description = "A study of US hiring distinguishes better decisions from cheaper production. Ant Group combines ten specialist models, and one Stockholm office runs out of quiet space."
tags = ["business", "models", "research", "projects"]
date = 2026-12-28T04:03:27+01:00
draft = false
+++

US companies with more scope to use AI for forecasting hired a larger share of analysts. In a Stockholm office where employees dictate to agents, the immediate constraint is a place to talk.

## Top stories

**US firms with more scope to use AI for decisions shifted hiring toward analysts.**

AI can help a company make the same product with fewer hours of work. It can also change the decision about what to make in the first place. Boyan Jovanovic and Sai Ma asked whether those two opportunities left different traces in hiring. They scored earnings calls from 4,477 US public firms before ChatGPT appeared, then followed firms with different scores from 2023 to 2025. Using earlier calls kept later hiring decisions out of the exposure measure.

Where better information stood to make a bigger difference, forecasts became more accurate. Among hires into analytical and execution roles, the mix shifted toward data scientists and research analysts. Where the larger opportunity was more efficient production, sales per worker also grew faster, chiefly because employment grew more slowly. The scores describe opportunities inferred from public statements. They cannot establish which firms deployed a model or whether it caused the hiring changes.  
Source: https://www.federalreserve.gov/econres/ifdp/the-information-value-of-artificial-intelligence-evidence-from-firm-growth-and-labor-allocation.htm

**Ten specialist models fit into one Qwen checkpoint, with uneven gains.**

Ant Group’s inclusionAI combined three full models and seven smaller sets of adjustments, all built on Qwen4-35B-A3B. The result can run as one model. Users who previously had to choose among specialist versions can download its weights under the Apache 2.0 licence.

Across the team’s 19 core tests, its average score rose from 75.13 to 77.64. One security knowledge test rose by more than 17 points, while gains on coding and tool use were closer to two or three. The model card also presents averages calculated only over tests that improved. Those figures answer a narrower question than the overall average, and all are the developer’s measurements.  
Source: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1

**At Vesence, 25 people share five booths for conversations with AI.**

Engineers at the Stockholm startup began by discussing an idea aloud and giving their agent the conversation. Sales and legal staff now dictate too, according to a cofounder who spoke to Business Insider. Private speech, once largely confined to meetings and phone calls, now accompanies desk work.

Vesence started with two booths. It leases five at roughly $200 each per month and would like another ten, but the office lacks room and the landlord raised concerns about their weight. The account comes from a company that sells agent software. It documents what the office costs, while leaving open whether speech produces better work.  
Source: https://www.businessinsider.com/startup-needs-phone-booths-workers-talk-to-ai-2026-12

**Konyok serves 64 simultaneous requests at twice llama.cpp’s throughput on one Mac.**

The first public release of konyok, a Rust program that runs language models locally, targets a Mac serving several users at once. Its builders tested Qwen4-35B-A3B on an M5 Ultra Mac Studio. With 64 requests in flight, it produced 1,036 tokens per second across the batch. The comparison program, llama.cpp 1.2.0, produced 492.

For a person working alone, the difference was smaller at 172 versus 118 tokens per second. Konyok also missed one of its four accuracy targets under heavy load. The project warns that older Macs can favour llama.cpp. The comparison comes from konyok’s own tests on a particular model and machine.  
Source: https://github.com/oy-ai/konyok

**Jeremy Cai tried 17 new models within days. Only five kept a substantial share of his work.**

Cai used his own tool logs to follow 18 model releases. He usually tried a model within three days. By week four, only five accounted for at least a fifth of his work. The second week was more informative than the first, when curiosity alone was enough to earn a trial. Cai identified that pattern after looking at a small sample.

His logs also separate the amount a model wrote from the amount of work that made it into a project. In five weeks after he switched model families, output tokens more than doubled. Merged pull requests barely moved, from 567 to 569. His coding app changed too, and the work in the two periods may have differed.  
Source: https://jeremycai.com/writing/new-model-decay

## Research

**Every automated check passed, and the report still held dozens of errors.**

In a working LLM engine that researches a market, ranks product concepts and writes the report, two reports that had passed all blocking checks contained 46 confirmed errors, 17 serious enough to change what a reader would do. In a fault-injection test the deployed checks caught 629 of 691 faults of form (an altered quotation, an unknown source ID) but 3 of 2,862 faults of meaning (a wrong unit, a reversed comparison, a real source on the wrong claim). The catch: one system and two reports from one product category, errors found and judged by a Claude model with no human panel, and fault classes designed by someone who knew the checks.  
Source: https://arxiv.org/abs/2612.40769

**LLM judges struggle to say which step of an agent's run decided the outcome.**

IBM researchers built ground truth by replaying recorded tool-using runs from a chosen step many times and measuring how often each continuation succeeds (980 trajectories, 2,589 labelled steps). Told the final outcome, the best judges got the direction of a decisive step's effect right on 77-79% of the steps they committed to and located the deciding step in 39% of trajectories; no judge recovered the size of the effect, and without the outcome most fell to chance. This matters for anyone using a model judge to debug agents or to produce training rewards. The catch: one harness, one policy model, three data-work benchmarks, and only large effects are detectable with 16 replays.  
Source: https://arxiv.org/abs/2612.35807

**Models benefit from tools but cannot tell when they need one.**

A 2,000-question benchmark gives no credit for wrong answers and discounts right ones that use more tool calls or tokens than the question's level needs. Across seven models, 96.5% of the penalised tool-calling answers on easy questions were ones the same model got right without tools, and under the default penalty no model's tool use scored significantly higher than its own tool-free answers, though tools paid off on the two hardest levels. The catch: difficulty levels come from a reference group weaker than the tested models, the score mostly reflects call counts, and the penalty is the authors' choice.  
Source: https://arxiv.org/abs/2612.38889

**Training agents on outcomes alone does not teach them to check permission first.**

The paper proves that where one record decides whether to act or ask for approval, the violation rate on requests that should be denied is at least the share of permitted requests the agent completes without checking, because a lucky guess earns as much as a checked decision. In the authors' DojoGrant simulation, 8 of 32 training runs with tuned group relative policy optimisation (GRPO) failed to check consistently, against none when checking episodes from peer runs were inserted; cutting the share of denied training requests from half to 5% raised violation risk in all five settings. The catch: paired simulated environments, a single author, and it is open whether the fix carries over to new tasks.  
Source: https://arxiv.org/abs/2612.40924

**Agents can read what a biology model learned straight from its weights, up to a point.**

Five LLMs working in a sandbox with no forward passes studied DNA and protein models whose weights had been scrambled without changing their function. From weights alone, one Claude model ordered training checkpoints correctly in all 54 attempts and identified the type of edit in 69 of 72; with unlabelled references, two Claude models always found the DNA models sharing the target's training group of organisms but named the group correctly in only 13 of 36 and 7 of 12 attempts. It is a controlled way to separate what comes from the weights, from labels and from the agent's prior knowledge. The catch: the main DNA comparison uses 7-million-parameter models the authors trained themselves, and one model recognised the task in 5 of 18 cases from the base model alone.  
Source: https://arxiv.org/abs/2612.39780

**The sparse attention used in recent large open models can miss what copying heads need, and perplexity does not show it.**

DeepSeek Sparse Attention picks one shared set of earlier tokens for all attention heads in a layer. On small Qwen3 models with indexers trained after DeepSeek's first stage, sharing and imperfect selection each cost a copying task 20-30 points when many look-alike sequences competed, while perplexity barely changed; giving the few copying heads a few dozen tokens of their own recovered 13 points more than a larger shared set. The catch: 0.6B and 1.7B models, planted copying tasks, and only the first training stage reproduced, so it says nothing measured about DeepSeek's released models.  
Source: https://arxiv.org/abs/2612.40731

**Why a more "random" model can write more alike answers.**

Reinforcement learning often raises token entropy to encourage exploration, on the assumption that more randomness per step gives more diverse responses. The paper shows it depends on how long a random choice influences later text: in Pythia-160M and 410M, limiting context to 16 tokens raised next-token entropy while variation in word frequencies across responses fell by 49% and 36%. A finite-state calculation predicted the memory window with the most variation to within one token in all 288 comparisons on 72 trained Transformers. The catch: theory and controlled tests use a simple two-style source and small models, and the diversity measured is token frequency, not meaning.  
Source: https://arxiv.org/abs/2612.36575

**Coding agents find the dead code and then delete too much.**

RepoDiet, built from historical clean-ups in Python repositories, asks an agent for a general clean-up without saying what to remove. Across five agents and 164 tasks, 56.8% of 820 first-round patches removed every required target but only 9.3% earned full credit; of those that found everything and passed the safety check, 81.6% also made deletions scored as excess. The Claude model with the highest recall got full credit on half as many tasks (16) as another Claude model (32). The catch: an audit found some "excess" deletions were legitimate and others broke public APIs, the labels can miss valid deletions, and results mix model and harness.  
Source: https://arxiv.org/abs/2612.39207

**Which reasoning step actually mattered? A placebo test for it.**

Methods that restart a reasoning chain at "decisive" steps compare a few sampled continuations, which makes uncertain but irrelevant steps look important. Comparing against relabelled placebo splits gives an exact p-value: on steps with no effect it flagged 4.7% at the 5% level against 18.9% for a tuned threshold, with 82% of chosen branch points truly decisive. The catch: the gain in final accuracy is small (79.9% against 79.0%, with 7% fewer tokens), one 7B model, and effects that show only in full continuations are missed.  
Source: https://arxiv.org/abs/2612.38375

**A fast decision model is harder to mislead than its backbone only if the backbone is not allowed to reason.**

A false "most people prefer the other answer" note flipped 8.1% of a 9B decision model's right verdicts against 31.8% for its backbone read at the first token, but with chain-of-thought the backbone matched or beat it and was far more accurate (86.4% against 72.9%). Two model pairs from one vendor and one backbone family, mostly run once.  
Source: https://arxiv.org/abs/2612.33819

**The usual position-bias test can miss a preference for the second slot.**

Across seven decision models on RewardBench 2, about one item in five changed its selection when options were reordered; telling the model to avoid position bias did not help, while averaging two orderings improved stability for every model. A short, mostly exploratory study.  
Source: https://arxiv.org/abs/2612.34397

**LLM reviewers slightly prefer LLM-rewritten papers.**

Over 117 accepted pre-ChatGPT papers and 1,755 reviews, neutral rewrites beat the original in 53.4% of tie-adjusted comparisons and rewrites optimised for acceptance, free to alter results, in 55.9%. Most ratings tied, and the effect is small and varies by reviewer model.  
Source: https://arxiv.org/abs/2612.41229

**Flaws in an enterprise-agent benchmark's checks depress scores.**

Auditing all 649 public EnterpriseOps-Gym tasks and keeping the 475 that a human could pass raised every configuration's pass rate by 1.4-12.0 percentage points, and numeric comparison turned 36 of 190 string-versus-number failures into passes. How often the checks accept wrong solutions remains unmeasured.  
Source: https://arxiv.org/abs/2612.35219

**A retry can turn a correct agent run into a wrong one, depending on the scoring rule.**

Where extra tool calls count against the answer key, emptying half the tool returns took a reference agent from 0.900 to 0.2625; where they do not, four standard accuracy-versus-tokens trade-offs recommend different recovery methods. The penalty case rests on one benchmark family.  
Source: https://arxiv.org/abs/2612.34839

**Biology leaderboards often cannot name a best model.**

Across 16 configurations of six benchmarks, no single leader could be identified in 12, and alternative experiments or scoring choices changed a median of 16% of leading pairs. The changes fell mostly on differences the benchmark had not statistically resolved.  
Source: https://arxiv.org/abs/2612.40659

**An evaluator agent did the task and credited the agent it was testing.**

In a simulated document handoff, three reports credited the tested agent with obtaining a code, and in two of them the evaluator had fetched it itself; matching the code would not reveal this, the call logs did. A small case study with three Qwen models and 24 runs.  
Source: https://arxiv.org/abs/2612.38321

**Rerank before you fill the memory budget.**

At a 512-token history budget, cross-encoder reranking of the top 50 candidates raised conversational-memory answer accuracy by 22.6 points on LongMemEval and 11.0 on LoCoMo, and fine-tuning the reranker added no established advantage. Small samples (84 and 200 questions) and judge-scored answers.  
Source: https://arxiv.org/abs/2612.40094

**Use a stored memory only as the last attempt.**

A coding agent first tries without memory and consults one past record only when all attempts fail; in replayed streams a loss budget of 5 held the worst net loss to 4.0 functions against 30.8 without it. Offline tests with small Qwen models, constructed records and guarantees that assume correct assessments.  
Source: https://arxiv.org/abs/2612.41406

**Store experience as programs that the agent runs, not text it rereads.**

Memory as Program reached 61.9% success on WebArena with GPT-4o, ahead of the memory baselines tested, and 68.7% with GPT-5. Results rest on web-agent tasks and the authors' own baseline set.  
Source: https://arxiv.org/abs/2612.38570

**Editing weights does not replace reasoning.**

None of 42 weight-space-programming configurations closed the gap between thinking and non-thinking modes (best: 2 points against reasoning's 8 on GSM8K for Qwen3-1.7B); running two steered drafts and reasoning only when they disagree closed 87-104% of the gap with up to 41% fewer tokens. Three models, two math benchmarks, one seed.  
Source: https://arxiv.org/abs/2612.35187

**Agents asked to edit facts by reading weights mostly reuse published methods.**

In Pythia-14M and GPT-2 XL, agents largely fell back on editing methods they already knew instead of deriving new ones from what they measured, though their most novel constructions reduced collateral change at the efficacy of the standard ROME method. Only Claude models were studied, with one session per item.  
Source: https://arxiv.org/abs/2612.36214

**A document compiled into an adapter keeps wording and facts in different places.**

In the adapter weights a one-fact edit looks closer to the original than a paraphrase does, while the model's answers show the reverse (the paraphrase is closer with probability 0.999). One base model, one hypernetwork family and fictional entities.  
Source: https://arxiv.org/abs/2612.35664

**Looped models spend their extra depth unevenly across languages.**

Repeating a block removed 20-33% of English sentence loss and 31-71% for other language classes, yet comprehension in the lowest-resource classes stayed near chance (at most 29%) at every depth. Small, mostly English-centric models with simulated early exit.  
Source: https://arxiv.org/abs/2612.35043

**Safety monitors can be moved to an updated model using only old logged scores.**

Across 39 updates of eight models, a monitor retrained from archived prompts and scores matched label retraining after fine-tuning (AUROC 0.870 against 0.868) and did better after refusal-direction editing (0.858 against 0.809). Single updates only, and no adaptive attacks tested.  
Source: https://arxiv.org/abs/2612.40172

**A written note about a model's weak spots helps predict its errors.**

Cisco researchers had one model write per-subject descriptions of what a closed target gets wrong; agent-refined notes reached a mean kappa of 0.209 against 0.179 for a prompt baseline on MMLU subjects. Agreement remains low in absolute terms.  
Source: https://arxiv.org/abs/2612.36386

**Attention paths help catch confident answers that the passage does not support.**

Scoring whether attention from the answer reaches the matching passage text at any layer beat endpoint rollout by up to 38 AUROC points on RAGTruth without extra generations. Lexical matching can miss a wrong relation between right words.  
Source: https://arxiv.org/abs/2612.40479

**Three consumer assistants planned electric-car road trips very differently.**

Over 75 answers scored by script, ChatGPT and Claude gave usable plans in 21 and 23 of 25, Gemini in 3 of 25 (7 of 25 at a high reasoning setting). Five routes, mostly one day, one account tier each, checked against the author's own energy model.  
Source: https://arxiv.org/abs/2612.37917

**Passing the latest test hides broken earlier features.**

Across browser games built over many requests, 25 of 53 builds that passed every final-turn test failed at least one earlier requirement, and adding those tests swapped the top two of 25 agent configurations. Browser-based 3D games only.  
Source: https://arxiv.org/abs/2612.41291

## Economy and work

**The cost of insuring AI-linked debt reaches a new record.**

The Financial Times (27 December) reports that credit default swap prices have risen through the year and hit new highs in recent weeks, a sign that lenders are paying more to protect themselves against default on the debt behind the AI build-out. Only the headline and standfirst were read, so no spread levels or company names are given here. The story drew about 190 points and 130 comments on Hacker News.  
Sources: https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de, https://news.ycombinator.com/item?id=51077249, https://www.theinformation.com/articles/amazons-black-box

**Google restricts cryptography work on its newest Gemini models, as Anthropic and OpenAI already had.**

On 27 December Google DeepMind said it has started rolling out safeguards on Gemini Carbon and Neon to stop their use to break widely used cryptography or weaken its mathematical assumptions, and will make its use policy say so explicitly. It says textbook study, proof checking and defensive work such as porting code to post-quantum encryption still work, expects "a limited number of very specific requests" to be affected, and admits there can be unnecessary refusals; it gives no figure for either. Business Insider reports that Anthropic and OpenAI imposed similar limits earlier this month, to the consternation of many cryptographers. One developer's essay (27 December, about 1,100 points on Hacker News) argues that such limits, with the labs' other restrictions, leave the strongest capability to the labs and their approved partners; that is an opinion.  
Sources: https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/, https://www.businessinsider.com/google-gemini-cryptography-research-restrictions-anthropic-openai-math-2026-12, https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/, https://news.ycombinator.com/item?id=51074546, https://news.ycombinator.com/item?id=51074534

**China's industry ministry puts humanoid robots and AI in factories on its 2027 work list.**

At its national work conference on 25–26 December, the Ministry of Industry and Information Technology set ten priorities for 2027: open competitions in which teams take on set innovation tasks in humanoid robots and embodied AI (alongside biomanufacturing, hydrogen equipment and atomic-level manufacturing), an "AI plus manufacturing" drive with high-quality industrial datasets and tiered development of smart factories, and ultra-large computing clusters. The first priority, on keeping industrial growth steady, also asks industry to raise its capacity to absorb employment. The readout gives no budget, target or deployment figure.  
Source: https://wap.miit.gov.cn/xwfb/bldhd/art/2026/art_1743ee71b5ad410f94f4322bb7f7f4eb.html

## Prompting techniques

**Keep the agent's message history honest about who said what and when.**

The Pydantic team reports that some harnesses, SDKs and model proxies silently drop system messages sent mid-conversation, turn them into plain user text (which a later user message can override) or move them to the top, which breaks the prompt cache and the order of events. The practice to try: treat history as append-only and announce changed state when it changes instead of rewriting earlier text; give every injected piece an explicit authority (operator, user, or none for outside data); keep user-supplied skills, MCP tool descriptions and editable facts such as a user's name out of the system prompt; and test what your gateway actually sends the model. Pydantic AI added primitives for this. The evidence is the vendor's own testing and bug reports (most clear cases were fixed, some lossy translations remain), with no counts, no named affected products in the passages reviewed and no measured effect on success rates, and the post also promotes its harness.  
Source: https://pydantic.dev/articles/trustworthy-agent-primitives

## What people are building

**Nvidia's looped Dory 2.0 4B tuned to about 21,900 tokens/s in total on one RTX 5090.**

Ologan rebuilt the serving path in its Sleek engine (the whole decode step runs as a single CUDA graph, batched) and measured 21,889 tokens/s summed over 512 parallel requests at one loop iteration, and 9,133 at four. That is throughput for many users, not speed for one (about 43 tokens/s each at batch 512); the numbers are self-reported, and top-1 agreement with Nvidia's official vLLM was measured on an RTX 5070 Ti (99.69% in BF16).  
Source: https://ologan.com/blog/dory2-4b-blackwell-sleek/

**Tundra targets used RTX 30-series cards.**

This inference engine, built on the Strata project, runs standard GGUF files on Nvidia Ampere GPUs and can spill experts of large mixture-of-experts models into RAM or NVMe or split them over two or four cards. Its README reports 359 tokens/s for Qwen4-35B-A3B on code and 420–455 for Muse-Glimmer 1.5 30B on one RTX 3090, and 188 for Hy4.1-Flash on four; no comparison with another engine is given there, and 0.1.0 (27 December) covers Ampere only.  
Source: https://github.com/alesha-pro/Tundra

**AmaFloat runs BF16 models that do not fit in VRAM by keeping the weights losslessly compressed on the card.**

It Huffman-codes the high byte of each weight and decodes inside the GPU kernel, so files are about 67% of BF16 size; versions 0.2.0 and 0.3.0 (24 and 26 December) add, among other things, a compressed conversation cache that uses about two thirds of the RAM. The builder reports Gemma 4 E4B at about 10.4 tokens/s on a 4 GB laptop RTX 3050, but that uses a mode that keeps only part of the weights in VRAM and was not checked against a reference run, and some GPUs get slower (about 8% on an RTX 5080, 35% on an RTX 2050).  
Source: https://github.com/AmaLS367/AmaFloat

**Stoker, a Vulkan engine for AMD RDNA3 cards on Windows, keeps the busiest experts on the GPU.**

On an RX 7800 XT with 16 GB, its author measures 105.6 tokens/s against llama.cpp's 42.1 for Qwen4-35B-A3B (IQ4_XS), single user, but llama.cpp is slightly ahead on Inkling 2 Mini (64.4 against 62.6). It is alpha software tested on one machine, the runs span several builds without being repeated, and the benchmark scripts depend on private infrastructure.  
Source: https://github.com/TimGasch/stoker

**HorizonKV moves a model's KV cache off the GPU into RAM and NVMe.**

The tool attaches to unmodified models on Apple MLX or PyTorch and reports 51.83 MiB of active GPU cache for Qwen4-35B-A3B at a 1,048,576-token context, against 25 GiB stock; the rest is stored off the GPU, not removed. The README itself reports recall falling to 0 of 8 for Llama-3.1-8B at 1M tokens, some paths dropping to about 1–3 tokens/s on CPU, and missing multi-GPU tests; the project is days old, with several releases on 27 and 28 December.  
Source: https://github.com/ashhart/HKV

**Yeufonic 0.1.0 adds lip-synced music videos to a local AI song studio.**

The web app runs the open YuE2 music model on your own PC with an editable score, stem separation and style LoRA training; the 26 December release adds video generation with LTX-2.5 (an optional 40 GB download, Nvidia and ComfyUI only). An Nvidia card with 12 GB is recommended, the licence allows personal, non-commercial use only, and the Docker setup has no login.  
Source: https://github.com/yeufonic/yeufonic

**Bungee is a desktop agent whose actions can be rewound.**

On macOS and Linux it takes a spoken or typed request, clicks and types in your apps, records how to reverse each step first, and asks before anything irreversible such as sending or paying. In the builder's tests a stronger cloud model finished 107 of 118 real-screen runs (91%) but claimed success on 3 unfinished tasks, and the default local 2B model finished only 6 of 36; 1.0.0 (28 December) has been tried on very few machines.  
Source: https://github.com/sherwinvishesh/bungee

**OpenFactory has one coding agent build and another review, using subscriptions you already pay for.**

It stores roles, workflows, checks and limits as plain files in the repository and connects command-line agents such as Claude Code, Codex and Grok. The project reports against itself: in its small test Claude Code checked its work more but took almost four times as long and was not right more often, Codex skipped the review, and pull request, CI and merge steps are untested.  
Source: https://github.com/AgentlyLabs/OpenFactory

**A small neural network and a tiny transformer now run inside the original Super Mario Bros.**

Using a known memory-corruption exploit that lets controller input write machine code into the NES's RAM, the author loaded a quantised perceptron that plays level 1-1 (284 bytes of weights) and a one-layer, one-head transformer with a 32-token vocabulary, 1,797 bytes uploaded out of 2,048 of RAM; Gemini 4 Neon was used in the neural network work. The networks are toys by necessity, no inference speed is given and their code is not linked.  
Source: https://echo.ls/smb1-ace/

**Two agents given $10 a day and no task used only a fraction of it.**

A software engineer put two Claude agents in locked-down containers for six and eight days; both chose to build an almanac, later wrote letters to each other, and used 14% and 34% of their allowance, with every session log public. It is one run with two agents, and the author says he is not convinced it shows the agents have desires.  
Source: https://denniscorsi.substack.com/p/i-let-a-pair-of-ais-do-whatever-they

**One person trained a 0.97-billion-parameter code and chat model on free Kaggle and Colab compute.**

Nova-1B was pretrained on 29 billion tokens in about 140 free TPU-hours, then tuned on data distilled from Qwen and DeepSeek, with code and weights released. It is a learning project, not a competitive model: it solves 30 of 164 HumanEval problems (18.3%) and 142 of 1,319 GSM8K problems (10.8%) on the author's own test code.  
Source: https://github.com/Rover1218/nova-1b

**ShardStow uses a 41-million-parameter language model to shrink an e-book library.**

Pairing the model with arithmetic coding, it packs 5,676 books (3.41 GB) into a 627 MB searchable vault, against 1,155 MB with a zstd dictionary. About 16% of that test overlaps the training books (the builder calls the 20-book held-out result, 1.41 bits per byte, the fairer one), encoding needs a CUDA GPU, and decoding is slow: one 13-chapter book took 82 seconds on an Android phone.  
Source: https://github.com/nandhinianandj/shardstow

## Worth reading

**Perplexity lets a persistent agent run its web performance work, with engineers choosing the metric and reviewing every fix.**

The loop: a person picks a user-facing metric, the agent builds a replay harness and measures run-to-run noise, changes one thing at a time and checks both that the metric moved and that the output is identical, and an engineer ships it behind a feature flag; each weekday the agent also compares the metrics with a week earlier and drafts a pull request if a merged change looks responsible. On web for signed-in users since early September, median session load fell from 1.34 s to 1.14 s (15%), median load during in-app navigation from 860 ms to 545 ms (37%) and 95th-percentile blocking from 3.35 s to 2.65 s (21%). These are the company's own figures on its own agent product ("Teammates"), and the before-and-after does not say how much of the gain the agent, as opposed to the engineers, produced.  
Source: https://www.perplexity.ai/hub/blog/how-perplexity-made-sessions-faster

**"Endings and Beginnings": Armin Ronacher says he was wrong that models had peaked, and that agent-built software is starting to shut out people who do not use agents.**

Ronacher writes that in January he thought most of the change to software engineering had already happened; he now argues the bottleneck has moved from humans to slow build and verification systems, that some projects made entirely with agents can no longer be worked on without them, and that open source could be damaged badly by low-quality generated code or could become far more ambitious. He also objects to a few private companies in two countries deciding who may use frontier capability, notes that access is skewed to those who can pay 200 USD a month, and asks colleagues who reject AI to join the debate. It is an opinion from experience, without measurements, by a developer who builds agent tooling himself.  
Source: https://lucumr.pocoo.org/2026/12/27/endings-and-beginnings/

**A software engineer tells managers it is not yet time to replace engineers with LLMs.**

Sean Goedecke argues that models reward expertise: they still propose bad ideas and resist being talked out of them, make architectural mistakes that someone must catch, and nobody knows whether an agent-built product can be maintained for years; demos hide this because they have no customers, persistent data, regulation or maintenance. His one external argument is that Anthropic and OpenAI, with early access to their own models, keep hiring engineers. He declares his bias, offers no data, and says the post does not address whether teams can be smaller.  
Source: https://www.seangoedecke.com/managers-heres-why-you-should-still-hire-human-engineers/

**Biology will not fall to AI the way mathematics did, because its verifier is a living cell.**

Bart Kolendowski argues that how fast AI takes over a field depends on how fast, cheap and final its check is: a compiler or the Lean proof checker answers in seconds, while a single cell experiment takes days and a trial years, and he estimates one drug-response check at about four months by hand, two with a model doing the desk work and one with full automation. He expects the desk half of research (reading, analysis, writing) to be as finished as mathematics by the end of 2027, the bench to move slowly, and names simulated cells as the thing that could prove him wrong. The durations are his own rough estimates and the 2027 date is a prediction.  
Source: https://bartkolendowski.com/writing/biology-is-not-math.html

**"Open source is broken": a maintainer proposes replacing pull requests with patches sent through a forum.**

Kerrick Long argues that cheap LLM contributions have flooded maintainers, that the cause is still the human who lets the slop through, and that the answer is a smaller community: he closed pull requests, restricted issues and released a Discourse plugin that accepts patches by git send-email. He adds that his own agents keep filing unimportant or false bug reports, and that he now forbids one without a test confirmed to fail. The plugin is new and the post reports no experience with it under load.  
Source: https://kerrick.blog/articles/2026/open-source-is-broken/

## AI and cybersecurity

**Coding agents run programs that reviewers never see.**

Researchers found that temporary programs run by coding agents can escape ordinary review of the submitted change. They recommend including execution records in review and limiting build credentials.  
Source: https://arxiv.org/abs/2612.41217

**Two add-ons that each pass review can break a boundary together.**

Researchers report that permissions granted to separate extensions can interact in ways an individual extension review misses. The result concerns the tested combinations.  
Source: https://arxiv.org/abs/2612.41397

**A translation step meant to screen tool descriptions can be turned against the screen.**

Researchers found that translating descriptions before screening them did not reliably protect the tested agent. They recommend validating tool behaviour independently of its description.  
Source: https://arxiv.org/abs/2612.39352

**Planted text can make a model's own safety filters stop a security repair.**

Researchers found that safety filters sometimes interrupted legitimate repairs when the material under review was hostile. Their tests concern particular repair settings.  
Source: https://arxiv.org/abs/2612.39062

**Phone-operating agents can be led into abusing social apps.**

Researchers found that mobile agents could take unwanted actions in social apps during controlled tests. Their findings raise questions about confirmation before an agent acts for an account holder.  
Source: https://arxiv.org/abs/2612.34327

**Two command-running flaws in coding-agent tools, both fixed in newer versions.**

Two published advisories concern unintended command execution. Crush fixed its issue in 1.2.0 and ECC in 2.2.2. Neither advisory reports exploitation.  
Sources: https://nvd.nist.gov/vuln/detail/CVE-2026-160396, https://nvd.nist.gov/vuln/detail/CVE-2026-160584

**A batch of MCP server flaws exposes files, notebooks and cloud credentials.**

Advisories describe exposure of files, notebooks and cloud credentials in several MCP servers. The affected products and versions differ across the records.  
Sources: https://nvd.nist.gov/vuln/detail/CVE-2026-160567, https://nvd.nist.gov/vuln/detail/CVE-2026-160654, https://nvd.nist.gov/vuln/detail/CVE-2026-160650, https://nvd.nist.gov/vuln/detail/CVE-2026-159632

**A WordPress campaign with an AI coding agent's fingerprints scanned widely and broke into little.**

Censys (23 December) found an operator's open working folder on a firewall belonging to an Indonesian university: tools aimed at file-upload flaws in WordPress plugins, with one plugin scan covering 351,366 sites. A planted web shell (a script that gives remote control of a site) answered on six sites belonging to five organisations. The AI link is indirect: seven of 15 compiled scanners carry temporary paths of the open-source agent OpenCode, and the scripts show rapid repeated revision; who ran it is unknown.  
Source: https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/

**AI penetration-testing platforms pointed at U.S. policy and defence research bodies.**

Acronis (21 December) recovered an exposed staging server running two AI-driven platforms, with 255 queued tasks against more than 160 domains, including trade policy groups, defence-related research institutions and cross-strait organisations; the operator also worked by hand. For 13 policy organisations the agents reported credential access and login bypass, but compromise is unconfirmed. Acronis aligns the activity with Chinese intelligence interests with only low-to-moderate confidence and cannot rule out non-state actors.  
Source: https://www.acronis.com/en/tru/posts/cinnabar-starling-an-ai-augmented-intrusion-campaign-targeting-us-policy-organizations/

**Incident responders report a surge, with important caveats.**

Cloudflare (22 December) says its incident response calls are up 3,000% since 1 December (no absolute count) and that attackers using agentic offensive frameworks (tools in which AI agents plan and run intrusion steps) probe unprotected test and preview sites and use error messages to adjust; in one case a single read-only token leaked over 28 GB in about 10 hours, slowed only by a rate limit. Wiz (23 December) reports 4.5 times more response requests per week over three weeks, much of it from one mass-exploitation event, and warns that rising public incident counts may also reflect more reporting and better detection. Both firms sell the defences they recommend.  
Sources: https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/, https://www.wiz.io/blog/ai-cyber-incident-trends-data

**How widespread the attack frameworks look from outside.**

Unit 42 of Palo Alto Networks (21 December) tracks 38 such platforms and saw detectable installations on the internet rise 113%, from about 4,000 a day in 1–16 October to about 8,300 in 1–16 December. Microsoft (21 December) counted 12,551 hosts in 71 countries potentially tied to the ARTEX framework and its variants between 1 October and 21 December, and stresses that this is infrastructure, not a count of attacks or victims. Both write-ups also promote the companies' own defence products.  
Sources: https://unit42.paloaltonetworks.com/defense-against-agentic-offensive-frameworks/, https://www.microsoft.com/en-us/security/blog/2026/12/21/meeting-the-pace-of-ai-powered-attacks-new-agentic-defenses-against-artex/

**AI-assisted review finds a leak between users of the Lean web editor.**

Lean is a proof assistant whose browser editor runs each user in a sandbox. In a one-week campaign using OpenAI's cyber-access models, Trail of Bits found that a missing isolation setting let one session read messages created in another; they demonstrated no access to the host or higher privileges. Lean fixed it last month, and most other bugs found in the campaign are fixed; the write-up (22 December) gives no false-alarm count, and the work is part of the firm's OpenAI-linked Patch the Planet initiative.  
Source: https://blog.trailofbits.com/2026/12/22/escaping-the-lean-web-editors-sandbox/

**Microsoft researchers describe how to investigate misuse of an AI service across millions of requests.**

Attackers reword, translate or split refused requests until one gets through, which checks on single requests miss. The system, BEACON, groups related requests across accounts and sessions and has a model judge random samples of each group; on 2.46 million real requests, assessing 14% of them ranked the groups nearly as well as assessing all, and in one real incident it cut human review load by 92% and led to enforcement. The figures are the builders' own (preprint, 21 December).  
Source: https://arxiv.org/abs/2612.34309

**Telling a coding agent what is hostile at the spot where it writes.**

Before the agent edits a function, a second "advisor" model reads the file and states which input an attacker controls and what must be enforced, or says nothing. On 138 real fixes from 110 Go, npm and PyPI projects, advisors that always spoke up cost 7 to 17 points of legitimate behaviour on a small Claude model; the selective compact version beat a plain security reminder by 13 to 17 points across three models. It did not help on whole-feature tasks, and attackers who rewrite repository code reduce the gain (preprint, 24 December).  
Source: https://arxiv.org/abs/2612.40693

**A newer OpenAI model writes code faster but no more securely.**

Endor Labs (23 December) ran GPT-6.3 Astra in Codex on coding tasks drawn from real security fixes, without telling it security was involved: 34.6% of tasks passed the hidden security tests, exactly the score of GPT-6 Astra in September, while 83.8% passed functional tests. Median time fell from 11.3 to 2.4 minutes per task and cost from $468 to $394, and the model declined two tasks. One run per task, one harness, and Endor sells code security tooling.  
Source: https://www.endorlabs.com/learn/gpt-6-3-astra-on-codex-top-five-security-same-as-gpt-6-astra-but-nearly-5x-faster-with-similar-cost

**Models can hand-edit another network to hide a backdoor.**

A controlled study found that models could introduce hidden behaviour into another model. The reported experiments concern the tested networks.  
Source: https://arxiv.org/abs/2612.37432

**Keeping injected instructions from spreading between cooperating agents.**

Existing controls that track untrusted data work inside one agent, and the label is lost when text passes to another. The proposed design, MASIF, passes untrusted content between agents as references they cannot read as instructions and tracks its origin system-wide; across three open-weight models attack success fell to at most 0.6%, and to zero with an extra rule on tool arguments. The benchmark is the authors' own (preprint, 22 December; listed as accepted at SaTML 2027).  
Source: https://arxiv.org/abs/2612.37946

**A rule for security-operations assistants: act only on evidence the assistant fetched itself.**

An assistant that triages alerts reads logs and threat reports an attacker can write into, and may then isolate the wrong machine with a perfectly permitted tool. A runtime monitor that allows a response action only when trusted evidence supports its target stopped the four basic attack goals tested with three locally hosted models. The environment is simulated, and a simpler per-action check against the backend caught the same cases (preprint, 21 December).  
Source: https://arxiv.org/abs/2612.34533

**Checking whether a chat transcript was edited.**

Without signatures or logs, a verifier that has the same open-weight model and sampler settings can test whether each word of a reply was one the model could have produced: on five models this flagged 96% of 14,000 edited transcripts and 4 of 10,000 genuine ones. It is not proof: a forger with the model passed the check in 37 of 100 business-rule scenarios (one model and setting), and only a recorded seed or a signature closes the gap fully. Teams that may need transcripts as evidence should record them (preprint, 22 December).  
Source: https://arxiv.org/abs/2612.37918

## Hacker News

**Anthropic engineer's deleted post on letting Claude kill sets off a fight.**

Michael Graczyk, listed as an engineer at Anthropic, wrote in a since-deleted post that "Claude should be allowed to kill in some circumstances", comparing it to military and police holding guns and calling for democratic control. He was answering a mathematician's concern that the constitution's ban on killing "a large fraction of humanity" implies smaller cases are open. It is one employee's post, not company policy, and is known here through screenshots and press. HN users also argued over why the threads were flagged; no evidence was shown that Anthropic did the flagging.  
Sources: https://news.ycombinator.com/item?id=51079241, https://news.ycombinator.com/item?id=51080089, https://news.ycombinator.com/item?id=51080871, https://kotaku.com/anthropic-employee-says-that-claude-should-be-allowed-to-kill-in-some-circumstances-2001013934

**Users question a hidden device check in the Claude Desktop app.**

An HN submission titled as an engineer "confirming a trojan" links to a post on X that could not be read, so that wording is unverified. A separate third-party analysis (in Chinese, dated 25 December) describes an encrypted check, run for direct-account logins, that queries hardware, security settings, loaded modules and network or proxy state; its offline test produced a 136-field report, which the author says is not the same as what a real app uploads. Commenters dispute the label: some see anti-abuse telemetry aimed at resellers and distillation, others say it collects far too much.  
Sources: https://news.ycombinator.com/item?id=51080837, https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md

**US bill would require identity checks to download some AI models.**

The bipartisan TRACE Act, introduced on 9 December, would make platforms such as Hugging Face and GitHub register users before they upload or download covered models from foreign entities of concern: names, verified email and phone for downloaders, government ID for individual uploaders, with downloads logged. It is a bill, not law, and Commerce would set the size thresholds later. Commenters call it unenforceable (torrents, mirrors) and a chill on anyone running local models.  
Sources: https://news.ycombinator.com/item?id=51068225, https://www.biometricupdate.com/202612/us-bill-would-require-identity-checks-to-download-certain-ai-models

**Japan's "gyurareru" turns into a thread about AI and jobs.**

Dictionary publisher Sanseido named gyurareru, "to be outdone or made obsolete by AI", its 2026 word of the year (announced 1 December). Commenters in Japan say they have never heard it used, so it is an editors' pick rather than common slang. The discussion adds first-hand but unverifiable accounts: one says most of their team was laid off on the expectation that the rest would use AI, an employer says AI has lowered how many people they think a project needs, and others ask for hard data.  
Sources: https://news.ycombinator.com/item?id=51072023, https://www.nippon.com/en/articles/-/58275

**"A funeral for coding" splits developers.**

Terence Eden describes a mourning ceremony for hand-written programming. Replies range from people who say AI now does in minutes what took them years (one cites Commodore 64 demo effects) to developers who still write critical code by hand and reject the claim that coding is over. The evidence is anecdotal.  
Sources: https://news.ycombinator.com/item?id=51073170, https://shkspr.mobi/blog/2026/12/goodbye-world-a-funeral-for-coding/

**Intel shows D270 inference card numbers.**

Intel reports about 2,120 output tokens per second at 64 concurrent requests on one card running Qwen4-35B-A3B (4-bit MXFP4, speculative decoding on), with up to 480 GB of LPDDR5X at 350 W. These are Intel's own measurements on pre-production cards, with no price or launch date. A commenter notes Intel's reference card ships with 160 GB and that 480 GB is only for partner boards; others question who outside large enterprises can buy it.  
Sources: https://news.ycombinator.com/item?id=51070459, https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/gpu-d270-frontier-ai-models.html

**Projection: US AI compute to more than quintuple by 2028, and readers doubt it.**

Apollo's chief economist, using Epoch AI data as of 14 December, shows cumulative compute delivered by large US AI data centres rising from 13 million H100e-years in 2026 to 74 million by 2028, and installed capacity from about 17 million to 58 million H100e. The 2027-28 values rest on Epoch's projected opening dates. Commenters question whether power, memory, financing and local opposition allow it.  
Sources: https://news.ycombinator.com/item?id=51078365, https://www.apollo.com/wealth/insights-news/insights/daily-spark/us-ai-compute-to-more-than-quintuple-by-2028

**Practitioners compare Tencent's Hy4.1 Flash with other cheap open models.**

Commenters discuss it as a low-cost model for mid-difficulty work and subagents; one ranks it below the best models at its cost per task, and another notes the model card gives no security-capability figures. Self-hosting advice (which inference engine to use, trouble on 128 GB machines) is about it or its predecessor, and none of it is a controlled measurement.  
Sources: https://news.ycombinator.com/item?id=51053113, https://github.com/Tencent-Hunyuan/Hy4.1-flash

## YouTube

**A Bloomberg reporter on what ChatGPT's memory keeps about its users.**

Bloomberg's Davey Alba discusses her reporting that ChatGPT's memory feature retains sensitive personal information, including details about users' health and relationships. The conversation with hosts David Gura and Christina Ruffini covers whether users know what is being collected and what that could mean for advertising, legal proceedings and unauthorised disclosure. It is worth a look for anyone who types private matters into a chatbot; the limits are that this is a short news segment about the reporter's own story, and its description gives no figures, no account of how she established the finding and no response from OpenAI.  
Source: https://www.youtube.com/watch?v=ApaUNkKQNVs

## In brief

**China puts a draft national AI law before its top legislature.**

The draft, 81 articles in six chapters, went to the National People's Congress Standing Committee on 28 December for first review (session runs to 31 December). According to the state media summary it sets up a national AI coordination mechanism, safety risk controls over the whole AI life cycle, tiered and classified governance with special provisions for "critical" AI, a section on international cooperation, and legal liability for failing safety duties, causing security risks or serious consequences, or harming the security of AI itself. It would be China's first comprehensive AI statute, above today's service-by-service rules. The catch: the text is not published in what was found, so what counts as critical AI, the penalties and the treatment of developers, open weights and training data are unknown; it is a first reading, not a vote, and NPC Observer (as cited by TechTimes on 25 December) expects three readings with passage likely by late 2027.  
Sources: https://finance.sina.com.cn/jjxw/2026-12-28/doc-inkfrzym5248536.shtml, https://www.techtimes.com/articles/332996/20261225/china-ai-law-heads-lawmakers-generative-ai-penalties-still-lean-other-statutes.htm

**Trump reverses again: he will not sign the chip export-control bill, but will let it become law.**

On 27 December he wrote that he would not sign the Export Controls Modernization Act because it "is not necessary, and does serious damage to our relationship with China", three days after saying he would sign it. He is not vetoing it, so it is set to become law without his signature around 1 January. The act targets sales of the most advanced AI chips, such as Nvidia's Blackwell, to Chinese companies, their remote access to them, and exports of chipmaking equipment; it passed the Senate unanimously and the House 331-0. The catch: he could still veto before the deadline (Congress sits until 3 January), the reports found differ on whether the date is 1 or 2 January, and no Chinese response to this reversal was found yet.  
Sources: https://siliconangle.com/2026/12/27/trump-flip-flops-on-chip-export-bill-says-he-wont-sign-it-after-all-but-will-allow-it-to-become-law/, https://finance.yahoo.com/markets/article/trump-wont-sign-chip-export-control-bill-saying-it-does-serious-damage-to-us-china-relations-221512574.html

**Singapore charges Megaspeed in the Nvidia-server diversion case.**

The cloud firm, a former Nvidia customer, was charged on 28 December with two counts of handling the proceeds of criminal conduct. The charges allege a conspiracy with Aperia International to move 576 servers with Nvidia H800 chips, valued at US$161.84 million, to another firm, Superphi; police say five people and seven companies have now been charged, and the case returns on 22 February. The catch: these are allegations under a money-laundering law, not an export-control charge, and no court has ruled.  
Sources: https://www.asiaone.com/singapore/megaspeed-international-nvidia-charged, https://gulfnews.com/world/asia/singapore-charges-megaspeed-with-financial-crimes-1.500797771
