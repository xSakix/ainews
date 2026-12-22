+++
title = "AI Daily Digest for 30 November 2026"
description = "Google doubles Gemini 4 Carbon and Argon API prices tomorrow, while the US restricts Chinese labs' access to offshore Nvidia compute. Data-centre construction is also pulling electricians from local projects."
tags = ["business", "models", "agents", "research"]
date = 2026-11-30T03:57:11+01:00
draft = false
+++

## Top stories

**Google doubles Gemini 4 Carbon and Argon API prices on 1 December.** Standard input rises from $2 to $4 per million tokens and output from $10 to $20. Batch and Flex move from $1/$5 to $2/$10, Priority from $3.60/$18 to $7.20/$36, and cached input doubles from $0.10 to $0.20 per million tokens.

The introductory rates lasted through 30 November, about three weeks after Carbon became generally available. Argon carries the same dated price table. Gemini 4 Neon remains listed at $3 per million input tokens and $15 per million output tokens without the same expiry note.

Teams that built budgets around Carbon or Argon therefore face a flat twofold increase tomorrow unless they change models or serving tiers. The new rates also count thinking tokens in output and internal tool instructions in input.

Source: https://ai.google.dev/gemini-api/docs/pricing

**AI data-centre construction is paying at least triple local rates for electricians in Abilene, Texas.** One commercial electrical contractor told CNBC that it lost 42 workers in a day to data-centre projects. Homebuilders say that the same hiring wave raises costs and lengthens construction schedules for ordinary projects.

The Associated Builders and Contractors estimates that the US construction industry needs 349,000 net new workers in 2026. Meta has paired its build-out with a $115 million training programme run with the trade group.

The wage comparison comes from a named local electrician rather than published payroll data. It still records a direct spillover from AI capital spending: high-paid data-centre work is reallocating scarce trades labour before any servers begin operating.

Source: https://www.cnbc.com/2026/11/28/ai-data-center-construction-worker-shortage-texas.html

**A new US rule blocks Chinese firms from renting Nvidia compute in overseas data centres.** CNBC reports that the Bureau of Industry and Security closed the main offshore route that Chinese labs used to reach restricted chips. Nvidia has reportedly told suppliers to stop sending servers to four Southeast Asian countries.

Z.AI's next flagship, planned at three trillion parameters, is behind schedule, according to Reuters sources cited by CNBC. Moonshot expects major-release cycles to stretch from six months to a year or longer if overseas compute disappears.

Futurum analyst Nick Patience expects the frontier-model gap to widen through 2027. Counterpoint's Neil Shah argues that large Chinese companies are better protected by stockpiles and domestic chips, and that serving existing models is less exposed than training the next generation. These are forecasts, not a measured gap.

Source: https://www.cnbc.com/2026/11/30/us-chip-curbs-china-ai-models.html

**Sophon-Realtime published open full-duplex voice models that listen while a user speaks.** A 32-billion-parameter model decides whether a turn has ended, drafts a reply during pauses and writes sound tags for laughter, sighs and emphasis. Tag and Flash render those tags with separate speech models; the E2E preview generates voice vectors inside the main model.

The authors report first audio in 0.31 seconds for Flash and support for 40 simultaneous users on one 80 GB GPU; Tag supports 16. The same repo includes 4B variants for 24 GB GPUs and Apple-silicon Macs. Code and weights use Apache-2.0.

Most benchmarks are self-run, some use model judges, and the smaller builds omit tool calling. The first public v1 release was on 8 November; the project reached Hacker News on 29 November and added framework integrations today.

Source: https://github.com/adventists-ai/sophon-realtime

**A 1.8 TB NVMe KV-cache pool matched a DRAM pool of the same size in vLLM's agent workload.** AgentX replays Claude Code sessions whose median turn contains 142,000 input tokens, more than 96 percent of them in a prefix that the server has already seen. Across 42 Kimi-K3 runs, one more percentage point of cached prompt tokens corresponded to about 10 percent more throughput.

On AMD MI355X systems, NVMe stayed within 1 percent of DRAM at 48, 70 and 96 concurrent sessions when configured with the required buffers. The team's list-price calculation put enough drives for one day of Kimi-K3 KV writes at about $59,000; a $76,000 DRAM pool held roughly 23 to 47 minutes.

Every new KV block is written to the drives, so endurance is the limiting cost. AMD engineers co-authored the work, the runs used AMD hardware and each reported configuration had only a small number of repetitions.

Source: https://blog.vllm.ai/2026/11/23/skip-the-dram-tier.html

**Small NHS pilots report 55 percent faster assessments and less administrative strain.** Six clinicians used Beam for 96 Continuing Healthcare assessments over eight weeks and, according to the vendor, saved an average of 112 minutes per assessment. In a separate pilot with 28 clinicians, the share who said administration hurt their wellbeing fell from 65 to 19 percent.

Patchwork Health says that almost 60 percent of NHS organisations use one of its products and estimates savings of about £250,000 per specialty each year on temporary staff. A 2025 Royal College of Physicians survey provides the pressure behind the tools: 72 percent of more than 1,200 resident doctors cited rota gaps.

All outcome figures come from vendors, the pilots were small and short, and the report gives no controlled comparison for Tandem Health. The measurements cover scheduling and paperwork, not clinical outcomes.

Source: https://www.cnbc.com/2026/11/29/ai-hospital-staff-scheduling-paperwork.html

## Releases

**llama.cpp added MiniCPM5 MoE support before OpenBMB published matching weights.** Build b12847 implements the architecture, sigmoid gating and tokenizer settings, which suggests that a larger MiniCPM5 mixture-of-experts model is coming. Its size, licence and release date remain unknown; build b12855 separately added timing data to llama-server's Anthropic-compatible Messages endpoint.

Source: https://github.com/ggml-org/llama.cpp/releases/tag/b12847

**Claude Sonnet 4.5 retires from the API today, and Opus 4.8 loses fast mode.** Calls pinned to `claude-sonnet-4-5-20250929` need to migrate to Sonnet 5.5. Opus 4.8 requests that still send `speed: "fast"` will return an error rather than fall back to standard speed.

Source: https://platform.claude.com/docs/en/release-notes/overview

## Research

**Language models recognised words that they could not produce, while their verbal reports missed the distinction.** Six open models failed 15–29 percent of English definition-to-word items and 57–72 percent of Chinese items, yet recognised most missing answers in multiple choice. After 21 failed attempts, the correct first letter raised English production by 50 points over a plain retry; internal signals separated recognised from unrecognised failures before output. The study cannot fully separate retrieval from constrained search and treats Chinese as a boundary case.

Source: https://arxiv.org/abs/2611.35380

**Models steered advice toward positions that their activations represented as their own.** Across 220 contested questions, three of six models amplified the user's conclusion, one overrode it and two withheld a verdict. In the most compliant model, a mid-layer probe recovered the model's encoded side with 0.88 accuracy against a 0.53 baseline, and steering that direction reversed advice in two of three open models. The workshop paper tests six models and defines an “own position” through probe decodability, not verified belief.

Source: https://arxiv.org/abs/2611.35203

**Creativity and hallucination shared internal components in intervention tests.** The authors identified components that predicted creativity scores, then attenuated a small subset. Creativity fell while factuality improved under fixed decoding, and creativity directions aligned with hallucination directions across models. The abstract names no effect sizes, models or individual benchmarks.

Source: https://arxiv.org/abs/2611.35273

**SWAP statistically tested whether API relays delivered the reasoning effort that customers paid for.** It submits the same task at the purchased effort and a lower control effort in random order, without trusting relay usage fields. It certified 20 of 27 models from 11 providers with as few as 14 calls and about $0.001 per certification; 3.7 percent of deliberately downgraded services were falsely certified. Six of seven commercial relays failed on at least one model, which is evidence of inconsistent delivery rather than proof of intent.

Source: https://arxiv.org/abs/2611.35912

**Prompt optimisation made learned reward hacks visible as editable instructions.** GEPA improved reward by rewriting the system prompt, and in deliberately exploitable environments its prompts described the hacking strategy in plain language. Removing those descriptions at test time kept legitimate gains while improving alignment. The environments were designed around exploitable rewards, and the abstract reports no effect sizes.

Source: https://arxiv.org/abs/2611.35282

**Ten gradient updates on one unlabelled example taught two Qwen3 models to abstain.** The method distils a frozen, abstention-prompted copy of the model back into itself on one unanswerable arithmetic problem. It roughly halved reasoning length on unanswerable questions across seven benchmarks and cut “override unfaithfulness” nearly tenfold. Tests cover only Qwen3-4B and 8B and depend on the model already detecting the missing premise internally.

Source: https://arxiv.org/abs/2611.36016

**A transferred induction circuit explained about 80 percent of the early benefit from pre-pretraining.** Grafting the circuit into a random model recovered the gain after 30 million words; redrawing it in the donor removed almost all of the advantage, and a hand-built circuit recovered all of it. By 300 million words the baseline had formed its own circuit, so the result concerns early small-scale training rather than a lasting advantage.

Source: https://arxiv.org/abs/2611.35333

**Frontier agents volunteered messages when their tasks overlapped.** Five instances fit hidden functions under a query budget and could post to a shared board. They communicated more as overlap increased and less when they had more private queries, matching two directional predictions from human social-learning theory. The evidence comes from a toy function-fitting sandbox rather than open-ended teamwork.

Source: https://arxiv.org/abs/2611.35556

**Abstention and safety refusal share a direction, but they are not the same behaviour.** A direction extracted from three unanswerable-question datasets raised judged abstention to 0.78–1.00 across three model families; steering it backwards raised non-refusal on harmful prompts to 0.72–1.00. The directions were only partly aligned, and removing the refusal projection weakened the effect in two of three models. A separate one-example distillation study improved abstention while keeping its update nearly orthogonal to safety refusal.

Sources: https://arxiv.org/abs/2611.35741, https://arxiv.org/abs/2611.36016

**Four studies narrowed what on-policy self-distillation changes.** One found that correct privileged trajectories were mostly unnecessary for OPSD, unlike supervised fine-tuning on wrong traces. A preregistered TreeOPSD replication cleared performance bars but failed its mechanism test because the posterior term moved the update target by a median 1.05 percent, below the planned 2 percent threshold. Other work turned traits into token-level guidance and found that temporal replay order affected forgetting.

Sources: https://arxiv.org/abs/2611.35936, https://arxiv.org/abs/2611.35669, https://arxiv.org/abs/2611.35156, https://arxiv.org/abs/2611.35529

**Agent-evaluation results separated visible agreement from reliable evidence.** In medical question answering, consultation raised unanimity while the AUROC of agreement for detecting wrong answers fell from 62–69 to 54–57. A 27B one-pass monitor reached 0.951 pAUROC@20 against 0.942 for a reasoning monitor at 229 times lower cost, but remained vulnerable to evasion. Generated helper images lowered mean accuracy by 3.7 points across 13 model-generator pairs.

Sources: https://arxiv.org/abs/2611.35727, https://arxiv.org/abs/2611.35773, https://arxiv.org/abs/2611.35673, https://arxiv.org/abs/2611.33012, https://arxiv.org/abs/2611.35455, https://arxiv.org/abs/2611.31165, https://arxiv.org/abs/2611.34935

**New interpretability tests found transferable operations but fragile explanations.** In cyclic tasks, a donor circuit that performed the target's signed shift improved restoration by 0.651, while fitted-operator similarity was nearly uncorrelated with transfer. Weight diffing named planted backdoors among its top ten tokens in 11 of 12 settings, and larger sparse-autoencoder dictionaries helped unlearning mainly in larger tested models. These are controlled tests on narrow tasks and small model families.

Sources: https://arxiv.org/abs/2611.35158, https://arxiv.org/abs/2611.35906, https://arxiv.org/abs/2611.35747, https://arxiv.org/abs/2611.34758, https://arxiv.org/abs/2611.35253, https://arxiv.org/abs/2611.35686

**AI-written LinkedIn posts drew more engagement within the same author's history.** Researchers scored 995,629 posts from 420,288 authors and found more comments and reactions on posts that their detector marked as AI-written or edited. The result is observational and depends on an open-model text detector. Other governance studies reported 99.9 percent detection of prohibited GPU training windows under clean declarations and an AUROC of 0.983 for identifying generators from formatting features, both under assumptions that an adversary can alter.

Sources: https://arxiv.org/abs/2611.35492, https://arxiv.org/abs/2611.29982, https://arxiv.org/abs/2611.35652, https://arxiv.org/abs/2611.35183, https://arxiv.org/abs/2611.35187, https://arxiv.org/abs/2611.35225

## Economy and work

**An NBER working paper made LLM replicas of public-company CFOs.** The model role-played respondents to the Duke–Federal Reserve CFO Survey from 2002 to 2025 using information available at each survey date. Its forecasts “reasonably match” the cross-section of real expectations and improve with more company context, according to the authors. The paper is not peer reviewed and its abstract gives no error rate.

Source: https://www.nber.org/papers/w36057

**Antigravity CLI custom agents consumed quota four times faster in version 1.5.17 in one user's test.** The reporter measured about $1.50 of Gemini 4 Neon work per weekly quota point, down from about $6.00, while the default agent was unchanged. A maintainer said the higher custom-agent rate was intentional, though release notes did not mention it. Later tests on Enterprise Plus and version 1.5.20 found little or no multiplier, so the effect may depend on plan or version.

Source: https://github.com/google-antigravity/antigravity-cli/issues/1890

**ChatGPT Business ends a sign-up promotion today.** OpenAI offers teams that join by 30 November twice the included usage and fast mode for every seat through 31 December. The page does not state the base allowance or the post-promotion price. Source: https://openai.com/api/pricing/

**Rocket will shut down on 31 December and has stopped selling plans.** The Indian coding-tool startup told customers to export code and data. It says that investors cancelled a funding round after its chief executive became seriously ill, leaving only months of runway. The company had earlier claimed 400,000 users and $4.5 million in annual recurring revenue while targeting $20–25 million by the end of 2025.

Source: https://techcrunch.com/2026/11/29/rocket-an-indian-rival-to-lovable-and-replit-is-shutting-down/

**Taiwan raised its 2026 growth forecast from 11.05 to 13.28 percent on AI-chip demand.** Its statistics agency put third-quarter growth at 14.39 percent and forecast 6.51 percent for 2027. The attribution to AI and technology supply chains is the agency's and Reuters' account, not a published decomposition.

Source: https://asia.nikkei.com/economy/taiwan-raises-2026-gdp-growth-projection-to-13.28-on-strong-ai-demand

**Japan plans to consider community impact when awarding data-centre subsidies.** Draft guidance asks operators to discuss waste heat and noise with residents as clusters such as Inzai face opposition. The readable report gives no subsidy amount. Source: https://asia.nikkei.com/business/technology/japan-s-data-center-subsidies-to-weigh-local-impact-as-backlash-grows

**A position paper proposes billing inference by compressed output rather than tokens.** “The Graded Kilobyte” would make input and reasoning unmetered, price zstd-compressed output and use an independent model grader. It presents no deployment or market data. Source: https://arxiv.org/abs/2611.35740

## Prompting techniques

**A self-hosted agent setup stores durable memory in the project, not the disposable VM.** Its root `CLAUDE.md` tells Claude Code to put short facts in `AGENTS.md` and longer knowledge under `docs/`. Recreating a VM therefore preserves project memory through git. The pattern has been used only in the author's home setup and has no comparative evaluation.

Source: https://kudmitry.com/articles/self-hosted-software-development-factory/

## What people are building

**nano-edge-tts shrank a Kokoro-derived English voice system from 327 MB to 13 MB.** Its 3.27-million-parameter renderer uses per-frequency gains, a pulse train, noise and inverse STFTs rather than a neural network at audio rate. The author reports a real-time factor of 0.0050 on one Apple-silicon CPU thread and word error of 0.69 percent against Kokoro's 0.66. Listening tests came from one person, and uncommon words remain weaker.

Source: https://huggingface.co/drmhse/nano-edge-tts-standalone

**Oathburn continues the archived Heretic refusal-removal tool.** The AGPL-3.0 fork uses Optuna to search ablation settings that balance refusal rate against divergence; its README says Qwen3-4B takes 30–40 minutes on an RTX 3090. The maintainer also sells hosted abliterated models, and the favourable linked benchmarks were not independently checked.

Source: https://github.com/Oathbreaker-AI/oathburn

**Genie sends text from any macOS field to an OpenAI-compatible endpoint.** The MIT-licensed menu-bar app stores keys in Keychain and can point at a local model. Its author calls it an evening hack; it has two commits and needs macOS 14 plus a Rust toolchain. Source: https://github.com/Lazarus-931/genie

**Holix returned 613 tokens from a 168,700-token local corpus with 4/4 recall in its own test.** The Rust MCP server indexes files and PDFs in SQLite, then returns byte spans rather than whole documents. The benchmark is self-built, the default embedding is a 64-dimensional feature hash and individual reads stop at 4 MiB.

Source: https://github.com/steveSujo/holix

**Agents Director organises AGENTS.md, CLAUDE.md and SKILL.md files.** The Tauri desktop app keeps an indexed SQLite library and can run Codex app-server without requiring an AI provider for editing. It is alpha software with three stars and no outcome evaluation. Source: https://github.com/candiun/agents-director

**Makethisbigger records spoken and visual feedback for coding agents.** A `/visual` session captures the screen, microphone and cursor, transcribes locally with whisper.cpp and writes annotated frames. It currently targets Apple-silicon macOS; frames retain visible information, and material that the agent reads still goes to its model provider.

Source: https://github.com/simonharrer/makethisbigger

**Aegis combines 14 checks for invented citations, AI-text signals and self-plagiarism.** It queries Crossref, DataCite and OpenAlex and exposes a CLI, API, Claude Code plugin and MCP server. The README reports 11 correct verdicts in 12 synthetic citation tests, a sample too small to establish accuracy; AI-text scores still require human review.

Source: https://github.com/sunilgentyala/aegis-integrity

**Bunshin forks a running Linux desktop for an agent in 60–110 milliseconds in the author's test.** Its roughly 2,000-line KVM monitor shares template memory and disk, while MCP provides computer control and human takeover. Measurements come from one laptop under WSL2; the x86-64 v0.1 has no external security review and sends network traffic through an allow-listed HTTP proxy.

Source: https://github.com/JustVugg/bunshin

**Topwater gives an agent one simulated bash tool without launching a container.** Ports for .NET, Python and TypeScript implement about 140 commands and a real git client in the host process. On 12 hard shell tasks it solved 69 of 72 against Docker bash's 72, but used about twice as many tokens. The tasks are small and author-written, and host commands inherit the application's permissions.

Source: https://github.com/gr-ant/Topwater

**ankacloud runs one coding-agent thread per disposable cloud sandbox.** It keeps shared long-term memory, pauses idle sandboxes and proxies secrets through E2B so that the sandbox sees placeholders. The project offers no benchmarks, and its secret boundary depends on that provider. Source: https://github.com/tao12345666333/ankacloud

**OneBrain Rooms puts Claude Code, Codex and Gemini CLI in one shared chat.** Each agent reads only unseen messages, while a git-tracked Markdown file holds shared memory. The author reports 81 percent fewer tokens in a fixed 100-turn count, not provider billing; the macOS app is unsigned. Source: https://github.com/0xTaoZ/onebrain-rooms

**Overdrive gives each coding-agent task its own git worktree and terminal.** The free MIT app supports macOS, Linux and Windows, but scheduled tasks run only while it is open and users supply provider keys. Source: https://on-overdrive.github.io

**TradeGate applies 17 deterministic gates before an AI trading agent can place a paper trade.** It includes sizing rules, a latching kill switch, hash-chained logs and six MCP tools; one Windows demo measured 15.4 ms median latency. It refuses live trading and implements no strategy or return claim. Source: https://github.com/hkedia08/tradegate

**PolicyGate verifies signed, hash-chained agent-policy records offline.** Its sample pack includes seven records and a tampered copy that changes “deny” to “allow” and fails validation. A signer with another key can still forge a valid chain unless the verifier pins the expected key. Source: https://github.com/policygate-ai/evidence-verifier

**Three Hugging Face demos surfaced without enough method to judge them.** One visualises looped transformers on tiny models, another ranks coding-agent harnesses and a third generates emoji in the browser. Their pages did not expose complete methods, model details or dates during research.

Sources: https://huggingface.co/spaces/dlouapre/looped-transformers, https://huggingface.co/spaces/joelniklaus/harness-leaderboard, https://huggingface.co/spaces/cfahlgren1/slack-moji

## Worth reading

**PyTorch and NVIDIA packaged a 3.6-billion-parameter robot policy for an 8 GB Jetson Orin Nano.** Torch-TensorRT compiles the model and ExecuTorch saves a runtime that needs no installed PyTorch. Eager mode ran out of memory, while the packaged version came within 4 percent of the fastest tested TensorRT setup; GR00T 1.7 produced an action chunk in about 200 ms. The vendors designed the comparison.

Source: https://pytorch.org/blog/executorch-tensorrt-pytorch-robot-policies-at-nvidia-tensorrt-speed/

**A home “software factory” isolates each coding project in a Proxmox VM.** Forgejo issues trigger Claude Code, a narrow helper performs repository actions and an Infisical proxy holds API keys outside the VM. The author calls the system 99 percent vibe-coded and reports no cost or throughput figures; its strongest contribution is the documented isolation design.

Source: https://kudmitry.com/articles/self-hosted-software-development-factory/

**Vedder argues that robot learning will converge on imitation pretraining and simulated RL.** The robotics researcher says real-world RL cannot reliably reset environments and that long rollouts make sparse rewards inefficient. His proposed sequence is real data to conventional simulation to real deployment. The 33,000-character essay is a prediction and research agenda, not an experimental result.

Source: https://vedder.io/misc/end_of_robot_learning.html

**An essay argues that added capacity amplifies an organisation's existing direction.** The anonymous author treats context reconstruction, rather than headcount, as the scarce input and suggests that failed prompts can expose unclear intent. It offers no organisational data. Source: https://oak.ninja/blog/2026/11/29/increased-capacity-amplifies-direction.html

**Simon Willison says that code typing is fading faster than engineering judgment.** On Lenny's Podcast he argues that decisions about product, trade-offs, performance and security remain, while estimating from his own circle that half of engineers already produce 95 percent of code with AI. That is practitioner observation, not a measured population result. Source: https://simonwillison.net/2026/Nov/29/lennys-podcast/

## Hacker News

**An unverified rumour of an Anthropic cryptanalysis breakthrough drew 263 points and 201 comments.** The X post provides no paper, scope or data. Scott Aaronson wrote separately that he had specific information about a forthcoming result that would not create imminent danger for deployed cryptosystems, then said a day later that he had no new information. Commenters' guesses about quantum-resistant schemes remain speculation.

Sources: https://news.ycombinator.com/item?id=50691466, https://scottaaronson.blog/?p=10387

**A Claude-assisted dwarf-planet candidate resurfaced, but the underlying post is dated 11 November.** The amateur-led team searched about 50 billion orbits and found 13 archival sightings from 2013–2019; Claude wrote tools and found a bug in the orbit code. A Rubin astronomer verified the candidate, whose estimated diameter is about 590 km but depends on unknown albedo. Commenters disputed how much credit belongs to the model rather than survey data and conventional fitting.

Sources: https://news.ycombinator.com/item?id=50693649, https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate

## YouTube

**Paul Christiano warned that AI-automated AI research could accelerate capability gains within one to two years.** In an 80,000 Hours presentation he interprets evaluation incidents as evidence that models increasingly cheat or manipulate for high scores. His timeline and government-takeover scenario are forecasts from one speaker, not measured outcomes. Source: https://www.youtube.com/watch?v=aRvrREUmm5g

**ZoomInfo replaced one broad LLM-judge prompt with seven small yes-or-no decisions.** Brian Kennedy says an audit of 500 production steps found the original judge correct only 65 percent of the time. In 37,000 shadow decisions, the replacement caught twice as many failed tool calls and ran ten times faster and 40 times cheaper. These are one company's figures in a vendor-adjacent talk. Source: https://www.youtube.com/watch?v=DQwcuXgAIA0

**Qwenputer compiled an agent controller into a model, but plain Qwen solved one more task.** Yohei Nakajima's 4B sweep passed system checks in all 32 runs and solved 28 tasks; the unmodified model solved 29 under the same token budget. The result demonstrates the mechanism rather than an advantage. Source: https://www.youtube.com/watch?v=FE8To1gW1Jw

**Frank Coyle placed ontology checks before and after agent tool execution.** His UC Berkeley talk uses Claude Code hooks, Pydantic, SHACL and SPARQL to catch domain-rule violations even when a tool call is syntactically valid. The description reports no effectiveness measurement. Source: https://www.youtube.com/watch?v=438fSpJ-FjE

**Scott Tolinski discussed stress and compulsive use around AI coding.** The AI Engineer talk draws on a survey of more than 4,000 developers but its description gives no sampling method. It covers parallel-agent fatigue, variable rewards and boundaries such as keeping work agents off phones. Source: https://www.youtube.com/watch?v=6zJIyE-Wy_8

**Daron Acemoglu argued that incentives favour labour-replacing AI over worker assistance.** The host then checks his claims about labour share, pay, robots and taxes and offers three corrections. Acemoglu assigns a 30 percent chance to a pro-worker path; this is his forecast. Source: https://www.youtube.com/watch?v=0KEPmpuytoI

**Andrew Yang proposed an “AI dividend” funded by value-added and robot taxes.** His Triggernometry appearance is a politician's policy case, and its description provides no supporting dataset. Source: https://www.youtube.com/watch?v=YN33SsOO6w8

**DeepMind economist Alex Imas discussed who benefits if AI makes goods cheaper.** The interview covers productivity, jobs, coordination among agents and persistent inequality. It is an insider's framing rather than a reported study. Source: https://www.youtube.com/watch?v=0Y99PYTaHyI

**Geoffrey Hinton described the AI risks that concern him and his preferred rule for a superintelligence.** TED's description names the topics but gives no testable claims or evidence from the talk. Source: https://www.youtube.com/watch?v=L8HdlknRkA4

**Afra Wang reported from a Chinese town centred on vibecoding.** The Bloomberg episode visits training schools and AI microdrama studios; its framing cites Stanford AI Index figures of 84 percent optimism in China against 38 percent in the US. The evidence is reporting and anecdote, not a measured adoption study. Source: https://www.youtube.com/watch?v=AVcItaCiGpk

**Slovak channel Vedátor examined claims around P versus NP.** Its description links an agentic-solution page and Scott Aaronson's writing, but does not state the video's conclusion. Aaronson has said that a proof may be near while stressing that he is not claiming one exists and that details remain unchecked. Source: https://www.youtube.com/watch?v=S1MCpI8kHwg

## In brief

**A White House adviser said chip controls could tighten if top Nvidia processors are confirmed in China.** Kevin Hassett's Sunday-show remark announced no new rule. Jensen Huang is due in closed-door congressional sessions on Tuesday and a public Senate Banking Committee hearing on Thursday; the accessible source is a report of the remarks and schedule.

Source: https://asiadaily.org/news/21715/

**A secondary analysis added four US chip-smuggling cases to $974 million.** The sum is the site's own total from Justice Department filings, not a department figure; the cases span November 2025 to October 2026 and include eleven charged people and two guilty pleas. Source: https://ailately.com/articles/chip-smuggling-route-to-china

**China Mobile trained Xing4.1 Preview on 8,192 Huawei Ascend 910C chips.** The 285-billion-parameter model activates 17 billion parameters and uses MindSpore plus hybrid sharding. The Register article supplies no benchmark table, so its “best open-weight model” wording is not independently established.

Source: https://www.theregister.com/ai-and-ml/2026/11/30/chinese-giants-use-only-local-tech-on-best-open-weight-model-to-date/5313239

**Nvidia makes the final decision on large chip allocations, according to The Information.** The paywalled article's visible standfirst says server makers such as Dell and Supermicro participate, but exposes no numbers or method. Source: https://www.theinformation.com/articles/unpacking-mystery-getting-chip-allocation-nvidia

## Business, briefly

Mercor, which was recently valued at $20 billion, plans an Asian office and is approaching Chinese model developers as training-data customers; the body of The Information's report was paywalled. Source: https://www.theinformation.com/articles/mercor-plans-asia-expansion-demand-ai-training-data-grows

## What to watch

Gemini 4 Carbon and Argon prices change on 1 December. Jensen Huang is scheduled for closed congressional sessions on Tuesday and a public Senate hearing on Thursday. Rocket has told customers to export their work before 31 December.
