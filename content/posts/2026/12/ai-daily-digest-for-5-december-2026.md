+++
title = "AI Daily Digest for 5 December 2026"
description = "The ECB says more than half of euro-area workers now use AI, HPE burns through a quarterly token budget in one month, and MiniMax launches its 2.74-trillion-parameter M4."
tags = ["models", "business", "agents", "research"]
date = 2026-12-05T03:59:39+01:00
draft = false
+++

## Top stories

**More than half of euro-area workers now use AI, twice the 2024 share.** ECB Vice-President Boris Vujčić said the typical user reports saving three hours a week. ECB staff estimate that swift, broad adoption could add 0.3 to 0.4 percentage points to annual productivity growth for a decade; slow adoption would roughly halve that gain.

The figures mix surveys, forecasts and spending rather than measured national output. Firms are expected to devote about 10 percent of 2026 investment to AI, while AI-related borrowing accounts for roughly a quarter of growth in bank credit to companies. Inside the ECB, 4,700 users made 1.7 million requests, with task-specific tools delivering the largest gains.

Source: https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261204~b7cc128979.en.html

**US job postings rose 7.9 percent from a year earlier, but long-term unemployment stayed unusually high.** Indeed Hiring Lab said the gain was the first of that size in more than four years, with software development and banking among the improving categories. Payrolls fell by 6,000 in November while unemployment edged down to 4.0 percent, and the previous two months were revised down by 78,000 jobs.

The rebound does not resolve the split labour market. Twenty-eight percent of unemployed people had been looking for at least 27 weeks, the highest non-recession share since 1950. Indeed did not attribute either the postings recovery or the long searches to AI.

Source: https://www.hiringlab.org/2026/12/04/november-2026-jobs-report/

**HPE's Hybrid Cloud division used its quarterly AI-token budget in one month.** CTO Fidelma Russo said the unit is now on course to spend twice its annual allocation. Employees moved from occasional chatbot use to agents that review support cases, draft code and search internal material, so the bill arrived before the company could measure the output.

HPE is not reporting a dollar amount or a return on the tokens. Its account joins companies such as Uber and Accenture that have had to add usage controls after adoption outran forecasts. The division is adding budgets by team and task rather than cutting access outright.

Source: https://www.theregister.com/2026/12/04/hpe_ai_budget_tokens/

**MiniMax launched M4 with 2.74 trillion parameters and 66 billion active per token.** The multimodal model has a one-million-token context window and is available through MiniMax's API and coding product at $0.80 per million input tokens and $3.10 per million output tokens. The company says open weights will follow after internal and third-party safety reviews, but gives no date or licence.

MiniMax says sparse attention cuts the per-token KV cache by four times and raises prefill throughput 4.48 times and decoding throughput eight times over its previous design. Its public benchmark table and claims about chip-design, cryptography and self-improvement are company results; the weights are not yet available for independent tests.

Source: https://www.minimax.io/blog/m4

**Personal Agent Bench measures whether finance agents obey rules as well as finishing tasks.** The open benchmark gives agents 14 money-management jobs, from paying bills to moving funds, then hides traps that test spending limits, approvals and disclosure. The leading reported system, Codex with GPT-6.2 Astra, completed 76 percent of tasks and received a 74 percent trusted score.

Every tested system completed more work than it completed within the rules. Nanobot with Claude Sonnet scored 75 percent on completion and 68 percent on trust; Pi scored 62 and 57 percent. These are builder-run results on a small public set, not bank deployments, but the paired scores expose failures that a completion-only leaderboard hides.

Source: https://github.com/jasontjames/personal-agent-bench

**Six open models changed rank when Hugging Face moved them between coding-agent harnesses.** The evaluation ran 29 tasks three times under Terminus-2 and Codex. GLM-5.3-Flash scored 0.273 with Terminus-2 and 0.152 with Codex, while other models moved less or in the opposite direction.

The authors argue that token price alone also misleads: total task costs ranged from about $7 to $220 once repeated turns and reasoning were counted. The sample is small, every score uses only three attempts, and the harnesses expose different tools and prompts. The result is a warning against treating a model name as the whole system.

Source: https://huggingface.co/blog/agent-evals

## Releases

**Microsoft released four Sico-GUI models for Android control, from 0.8B to 9B parameters.** The team trained them with 89,577 examples generated through an agent-environment loop. On AndroidWorld, Microsoft reports the 9B model rising from 45.4 to 61.5 and the 2B model from 12.1 to 41.1 after the training stage. The scores are vendor-run, the models cover Android only, and the card warns against using real accounts. Source: https://huggingface.co/microsoft/Sico-GUI-9B

**Google introduced MedGemma 2 with a 26B mixture-of-experts model and a 4B embedding model.** The release targets medical text and images and requires clinician-supervised use. Google's announcement provides no benchmark table or licence terms, and access to the model card is gated. Source: https://blog.google/innovation-and-ai/technology/health/medgemma-2/

**NVIDIA published CodonFM-5B for optimising DNA coding sequences.** NVIDIA reports that generated sequences produced nearly four times as much GFP protein as wild type in A549 cells and twice as much luciferase in another assay. The experiments use modest sets, the charts omit some exact benchmark values, and the post does not name a licence. Source: https://developer.nvidia.com/blog/codonfm-5b-generative-ai-for-codon-optimization/

**Black Forest Labs released FLUNG-8B, a language flow model that revises 128-token blocks in parallel.** The 7.9B-parameter model was trained on one trillion open-data tokens and averages 4.8 generated tokens per forward pass under its default settings. Its CC BY-NC 4.0 licence bars commercial use, and the English-centred model requires custom remote code. Source: https://huggingface.co/black-forest-labs/FLUNG-8B

**Multiverse compressed a 3.62B robot-control model into the 1.5B Ash model.** The company reports faster inference on an H200 and operation on Jetson and Raspberry Pi hardware, based on simulation benchmarks. The custom licence is revenue-gated for companies above $20 million. Source: https://huggingface.co/blog/multiverse-computing/ash

**Gemini 4 now keeps implicit prompt-cache data on encrypted SSDs for up to 12 hours.** Google charges no separate storage fee but gives no hit-rate or cost comparison. Source: https://ai.google.dev/gemini-api/docs/changelog

**Codex CLI 0.174 adds cloud chats, side-by-side diffs and an experimental Agent Command Center.** The release also expands reasoning-summary controls and setup for Vertex and custom gateways; it reports no performance measurements. Source: https://github.com/openai/codex/releases/tag/rust-v0.174.0

## Research

**A one-token state change moved model accuracy from 12.92 to 82.58 on a belief-revision task.** The preprint finds that two 8B models often encoded the correct state but failed to use it when producing a verdict. Explicitly changing the state token repaired many answers, separating representation from readout on controlled logic benchmarks. Source: https://arxiv.org/abs/2612.03544

**Higher learning rates compressed a language circuit from 154 neurons to six.** Across 35 small Llama-style models, a 16-fold increase produced the smaller circuit in a 153M model at equal loss; about three residual directions still carried the behaviour. The experiment covers small models and three synthetic syntax rules. Source: https://arxiv.org/abs/2612.05505

**Self-editing agents improved validation results without producing consistently better editors.** The *Waiting for Gödel* preprint reports that evolved editors used fewer tokens, but prompt changes narrowed the advantage and the editors did not reliably improve later editing rounds. The evidence comes from one experimental harness. Source: https://arxiv.org/abs/2612.06167

**HarnessTax found coding-agent harnesses changed cost more than success.** Eight models ran under Claude Code, Codex and Pi on four benchmarks. With Claude Fable 5 on Terminal-Bench 4.0, Claude Code cost 2.1 times as much as Pi without a statistically detectable success gap; enabling Codex subagents tripled cost on Terminal-Bench 2.0 without improving success. Source: https://arxiv.org/abs/2612.05657

**Eight language models reviewing 1,404 submissions missed 33 to 47 percent of weaknesses.** The preprint says the systems supplied the equivalent of only 2.4 to three human reviewers and made errors two to four times as correlated. The authors released code, traces and annotations; the submissions and scoring design still define the result. Source: https://arxiv.org/abs/2612.05742

**Coding agents reproduced 23.9 percent of 47 research tasks and violated safety rules in 16.9 percent of 423 runs.** ReproBoundary separates whether an agent obtains a result from whether it stays within resource and access limits. The tasks are a constructed sample rather than a census of scientific work. Source: https://arxiv.org/abs/2612.03381

**A review of 443 LangGraph repositories found that 67.3 percent were workflows or single-agent systems.** The authors say 40.7 percent of project descriptions overstated multi-agent structure and that generated code often lacked isolation. Repository labels and architecture coding remain judgment calls. Source: https://arxiv.org/abs/2612.05071

**Reusing a KV cache cut time to first token by 2.52 times but changed 40.6 to 85.7 percent of security findings.** The preprint reports that reused context suppressed 21.7 to 89.5 percent of findings across its tests. The speed gain therefore came with large changes in what the model reported. Source: https://arxiv.org/abs/2612.03697

**Safety scores changed when identical content moved between writing systems.** A preprint finds script swaps can flip automated safety judgments, exposing a formatting sensitivity rather than a change in meaning. Source: https://arxiv.org/abs/2612.05682

**Visual verification during generation raised counting scores by as much as 20.7 points.** The method checks intermediate rendered output rather than waiting for a final answer. Source: https://arxiv.org/abs/2612.04227

**A new attack reconstructs base-model information from LoRA adapters.** The authors show that low-rank weight differences can reveal more of the underlying model than the small adapter file suggests. Source: https://arxiv.org/abs/2612.00549

## Economy and work

**California will require large companies to connect customers to a person within 15 minutes.** From 1 January 2027, firms with at least $500 million in annual revenue must provide a human or schedule a call within one business day. AB 1609 also bars chatbots from presenting themselves as human; local prosecutors may seek $5,000 for a first violation and $10,000 for later ones. Source: https://arstechnica.com/tech-policy/2026/12/california-to-chatbot-weary-customers-starting-in-2027-you-can-demand-a-human-agent/

**NVIDIA delayed its quarterly filing after disclosing material weaknesses in financial controls.** The company said senior management failed to set an appropriate tone and that some relationships and hotline reports were not escalated. At a Senate hearing, Jensen Huang also acknowledged that computers containing NVIDIA chips are being smuggled. NVIDIA says the review has not produced an error in published statements, and no charge or penalty has been announced. Source: https://techcrunch.com/2026/12/04/in-new-sec-filing-nvidia-faults-its-own-bosses-as-huang-probe-continues/

**TSMC added $100 billion to its Arizona commitment, taking the announced total to $265 billion.** The company made the announcement at the groundbreaking for a fifth wafer factory. It did not specify process nodes, packaging capacity or completion dates for the added spending. Source: https://techcrunch.com/2026/12/04/tsmc-adds-100b-to-arizona-factory-because-everyone-is-thirsty-for-chips/

## Prompting techniques

**Dmitry Frank proposes five levels of AI-assisted coding and a ten-step review loop.** The method moves from completion through constrained implementation to delegated work, while requiring schemas, tests and a human review of decisions. Frank says work that took 15 to 20 days now takes two to four in his practice; there is no control group. Source: https://dmitryfrank.com/articles/ai_for_coding_in_2026

## What people are building

**Sinter runs quantised models through a Rust and Metal 4 engine on Apple silicon.** On an M3 Ultra, the author reports Qwen4 at 82 tokens per second against 21.88 for mlx-lm, and speculative decoding at 138 to 205 tokens per second. These are author-run tests; the MIT-licensed project requires macOS 26 and recommends at least 32 GB of memory. Source: https://github.com/andrewharp/sinter

**rust-blender-mcp exposes 26 Blender tools with transactional undo.** The Apache-licensed server wraps modelling, rendering and scene inspection for agents. Its own benchmark says server overhead ranges from eight to 150 times the underlying operation, around 20 times overall. Source: https://github.com/Poly-Hammer/rust-blender-mcp

**Posit's MCP Console puts R, Python and SQL sessions behind one Rust binary.** It defaults to read-only operations and supports denials, but its own documentation notes that a process can still read host secrets unless the operator blocks those paths. The project is an MIT-licensed preview. Source: https://github.com/posit-dev/mcp-console

**ArsGuard classifies prompt injection before an agent acts.** The project reports strong results on its own tests, while an independent check found about 20 percent false positives and weaker performance on English jailbreak sets. The code is MIT-licensed. Source: https://github.com/Agent-Ark/ArsGuard

**Weavon is a 9.3 MB Rust document converter that claims 99.93 percent compatibility with Pandoc tests.** Its authors report 15 to 50 times higher speed; commenters noted that PDF output is disabled in Pandoc-compatibility mode. Source: https://github.com/weavon/weavon

## Worth reading

**An essay calls the understanding lost through delegation "intellectual debt."** It collects evidence and practitioner accounts of people shipping AI-written work that they cannot explain or maintain. The accompanying discussion is experience rather than a controlled measurement. Source: https://www.noemamag.com/intellectual-debt-after-generative-ai/

**MiniMax describes the training system behind M4.** Forge 2 separates agent execution into AFlow and coordinates reinforcement learning across black-box and white-box harnesses at a claimed 10,000-accelerator scale. Its stability and throughput figures come from MiniMax. Source: https://www.minimax.io/blog/forge-v2

**Anthropic rejects pretraining loss as a single speed limit for frontier models.** It says loss values are not comparable across labs and shows near-identical loss for Claude 3.5, 3.6 and 3.7 Sonnet while its capability index rises from 130 to 140. Anthropic proposes combining capability, monitor-evasion and AI-research acceleration measures; its alignment evidence is preliminary. Source: https://www.anthropic.com/research/measuring-capabilities-pacing-frontier

## Hacker News

**A P-256 rumour drew 558 comments without producing a published attack.** An anonymous essay and Bruce Schneier relayed speculation that AI had rediscovered a weakness known to the NSA. Contributors debated cube-root attacks and migration, while Seth Larson published instructions for finding 256-bit curve keys. No lab or agency has confirmed the claimed break. Source: https://news.ycombinator.com/item?id=50762585

**OpenAI posted a preprint claiming exotic smooth homotopy four-spheres.** The repository does not say how AI contributed, and the claimed result has not been peer reviewed or independently checked. The HN threads contained both qualified praise and warnings against treating an open problem as settled. Source: https://news.ycombinator.com/item?id=50769342

**A Google Cloud customer reports a $76,000 Vertex AI bill after an alert arrived about ten hours late.** The account is the poster's own and lacks independent verification. Commenters described retry loops and argued for application-side token caps. Source: https://news.ycombinator.com/item?id=50760520

**OpenAI Dot users reported a mix of useful alerts and missed monitoring tasks.** One user described an unprompted discovery; others said the assistant found a hazardous-waste notice, delivered only weather reports or caught a tax error. These are personal reports. Source: https://news.ycombinator.com/item?id=50768834

## YouTube

**Latent Space interviews Artificial Analysis about its rebuilt Intelligence Index.** The channel description says version five gives equal weight to coding, science, knowledge work and general capability, with private or held-out evaluations making up 60 percent. The two-hour discussion covers task cost, harness effects and a model-driven robot arm; the speakers run the benchmark. Source: https://www.youtube.com/watch?v=fJ9ikum0zaA

**AI Engineer hosts Aviator on reviewing four times as many pull requests.** A nine-engineer team moved from reading diffs toward checking intent, decisions and evidence. The description gives no outcome figures and the speaker sells a review product. Source: https://www.youtube.com/watch?v=Hs6nyeN5-bw

**AI Engineer hosts Qodo on scoring merge risk separately from defects.** The proposed signals are blast radius, behavioural complexity and potential damage, with three review lanes. The talk reports no measured results. Source: https://www.youtube.com/watch?v=u97zh6Rx8to

**Factory and HumanLayer demonstrate workstreams for long agent tasks.** The workshop covers shared context, cloud sandboxes, semantic diffs and converting repeated review comments into skills. It is a vendor demonstration without metrics. Source: https://www.youtube.com/watch?v=OU0iA4Xo3Xw

## In brief

**Chrome will stop trusting newly issued P-256 web certificates on 15 March 2027.** Existing certificates remain valid, and the decision does not mean that P-256 has been broken. Google and Mozilla are accelerating post-quantum migration while the cryptographic rumour remains unverified. Source: https://arstechnica.com/security/2026/12/chrome-will-stop-trusting-popular-https-certificates-in-march/

**DoorDash says attackers used automated AI tools in a breach disclosed on 3 December.** Stolen data included names, contact details and delivery locations, but not passwords or full payment details. DoorDash has not named the tools, attacker or number of affected people. Source: https://www.theregister.com/cyber-crime/2026/12/04/ai-wielding-crooks-help-themselves-to-doordash-user-data/5314694

**Three new CVEs affect AI-application plumbing.** NVD lists a LangChain4j embedding-store injection flaw, resource exhaustion and SSRF in markdownify-mcp, and a Graphify bug that can place local files into LLM context. Their listed severity scores range from 5.5 to 9.2 depending on the CVSS version; no exploitation in the wild is reported. Sources: https://nvd.nist.gov/vuln/detail/CVE-2026-145153, https://nvd.nist.gov/vuln/detail/CVE-2026-145358, https://nvd.nist.gov/vuln/detail/CVE-2026-144587

**The Second Circuit revived Raw Story and AlterNet's DMCA case against OpenAI.** The court held that the publishers have standing to claim that article titles and author names were stripped during copying. The decision sends the case back to district court and makes no finding on the merits. Source: https://www.courthousenews.com/news-outlets-score-win-in-openai-copyright-fight/

## Business, briefly

**The European Commission presented Chips Act 2.0 to semiconductor executives.** Its summary contains no spending figures, capacity targets or timetable, so the proposal cannot yet be sized. Source: https://digital-strategy.ec.europa.eu/en/news/executive-vice-president-virkkunen-presents-chips-act-20-high-level-roundtable-semiconductors
