+++
title = "AI Daily Digest for 22 December 2026"
description = "Anthropic measured how often its researchers supervise agents, launched two Claude models and kept token prices steady. OpenAI opened GPT-Ada to selected partners."
tags = ["models", "agents", "business", "research"]
date = 2026-12-22T04:03:49+01:00
draft = false
+++

## Top stories

**Anthropic says agents now carry about half its research work through to human review.**

In February, less than 1% of the work in Anthropic’s index reached the stage where a person sets a goal, supervises the agent and approves its output. By late November about half did. The index covers 542 research workstreams. None met the lab’s definition of full autonomy.

Putting public API prices on usage, Anthropic estimates that the median researcher used about 100 times as much agent capacity as in January. The estimate ranges from 60 to 350 times depending on how the lab prices its internal models. Claude also helped classify the work. Neither the spending estimate nor the volume of code measures the value of the research.

Source: https://www.anthropic.com/research/ai-changing-ai-research

**Local opposition to US data centres has two very different price tags.**

Ars Technica’s post-election account brings together voter opposition and projects stopped or altered. Heatmap counted at least $260 billion in proposed investment cancelled after local opposition this year. About half fell in the quarter ending in September. These are developers’ proposed investments, rather than money already spent.

SemiAnalysis asked a narrower question in September. Of roughly 20 GW planned inside restricted local boundaries, it estimated that local moratoria actually delayed 1,525 MW. That tally counts capacity and construction schedules. A proposal withdrawn altogether and an operating date moved back leave different records.

Sources: https://arstechnica.com/tech-policy/2026/12/the-answer-is-no-what-comes-next-after-americans-voted-against-data-centers/, https://heatmap.news/daily/260-billion-data-center-opposition, https://newsletter.semianalysis.com/p/everyone-says-datacenter-moratoriums

**Anthropic kept prices steady for Opus 5.6 and Sonnet 5.6 and changed what callers can ask them to do.**

Opus costs $4 per million input tokens and $20 per million output tokens. Sonnet costs $2 and $10 and becomes the free plan’s default. Anthropic reports 57.6% and 52.1% respectively on FrontierCode 2.0, against 47.3% for the preceding Opus. These are the provider’s evaluations.

Applications that explicitly disable thinking now get an error. Classifiers can route some research requests to older models. Anthropic acknowledges false positives. A developer comparing responses across the upgrade therefore has two changes to account for, the new model and the routing decision.

Sources: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6, https://platform.claude.com/docs/en/release-notes/overview, https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/, https://news.ycombinator.com/item?id=50999499, https://simonwillison.net/2026/Dec/21/claude-5-6/, https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions, https://news.ycombinator.com/item?id=50995718

**OpenAI gave selected partners access to GPT-Ada through Voyager.**

AMD and Shopify are among the first users. OpenAI grants access for particular uses and has not published a price. It reports that at maximum effort 90% of the model’s RISC-V designs met three engineering criteria. Passing designs averaged five times the reference core’s estimated throughput.

A second experiment improved throughput for a model running in Codex by more than 30%. The dollar figure attached to it is an estimate of hardware required to serve the same traffic. It is separate from the observed throughput change and from any bill a Voyager customer might pay.

Sources: https://openai.com/index/voyager, https://openai.com/index/next-generation-game-development, https://techcrunch.com/2026/12/21/openai-wants-partners-for-gpt-ada-a-powerful-unreleased-ai-model/, https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/, https://news.ycombinator.com/item?id=50990681, https://openai.com/index/voyager/

**Hypura ran a 33.6 GB Qwen model on a Mac with 24 GB of memory.**

The inference engine keeps frequently used tensors on the GPU and reads selected experts from the SSD. The author’s M4 Pro measurements put about 25 layers on the GPU and stream 15 from storage. This lets a mixture-of-experts model generate text even when the complete file exceeds physical memory.

The benchmark table gives 10.6 to 19.1 generated tokens per second. Figures elsewhere in the README differ. The measurements come from one developer’s machine. Prompt processing has a separate rate and cannot be substituted for the speed a reader sees as the answer appears.

Sources: https://github.com/lschaffer/hypura, https://news.ycombinator.com/item?id=50975333

**A vLLM trace made eight GPUs look slow at exchanging data. One GPU was late.**

Engineers profiling gpt-oss-120b on AMD MI355X saw a 7.81 ms gap between participants in a collective operation. Moving the data should have taken about 0.16 to 0.26 ms. The early arrivals had spent much of their time waiting.

Changing the affected GPU kernels brought the gap in that iteration down to 0.017 ms. Removing a competing host workload separately eliminated pauses of 130 to 160 ms. Subsequent tuning of expert matrix operations improved serving throughput by a geometric mean of 63% on generation-heavy tests and 48% on input-heavy ones. Those comparisons come from one eight-GPU node and one model.

Source: https://vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce

## Releases

**Mistral opened the Voxtral 3.1 audio preview.** Its two offline transcription services cover 54 languages at $0.0035 or $0.004 per minute. Real-time transcription costs $0.008 per minute. Speech synthesis covers 39 languages. The release page supplies neither weights nor comparative accuracy figures.

Source: https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family

**Liquid AI measured 178 tokens per second on a Galaxy S26 Ultra.** A small DFlash2 model proposes 16 tokens at once for the four-bit LFM3-1.7B to check. Liquid reports 40 tokens per second without it and 1,353 on an M5 Max with it. These are single-request measurements.

Source: https://huggingface.co/blog/LiquidAI/lfm3-dflash2

**Moonshot announced Kimi K3.2 Flash with a million-token context.** Its announcement promises API access and weights in the coming weeks. The stated rates are $0.30 per million input tokens and $1.20 per million output tokens. Moonshot rates K3.1 Pro higher.

Sources: https://news.ycombinator.com/item?id=51000756, https://www.kimi.ai/blog/kimi-k3-2-flash

**OpenAI restricted GPT-6.2 Cyber to selected Daybreak customers.** Defenders must apply. The provider’s demonstrations describe capabilities under its own test conditions.

Sources: https://openai.com/index/introducing-gpt-6-2-cyber, https://developers.openai.com/api/docs/changelog, https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/

**Anthropic revised Claude’s constitution.** The shorter document organises guidance around the assistant’s role and character. It replaces the earlier ordering of four values.

Source: https://www.anthropic.com/news/updating-claudes-constitution

## Research

**Two physics preprints credit GPT-Ada with contributions.** One develops a model of accelerated expansion in M-theory. The other proposes a spatial lattice formulation of the Standard Model. OpenAI’s account and video do not quantify how much of either result came from the model.

Sources: https://openai.com/index/gpt-ada-physics, https://www.youtube.com/watch?v=X4SyCMN4P8Y

**Three preprints test what monitors can learn from a model’s reasoning.** CoTWatch beat a monitor reading a partial trace, but one reading the full trace held up. In a separate fragility test, problem length explained much of a hidden-state probe’s signal. On injected agent faults, three models found both faults in a pair only 29.8% to 56.6% of the time.

Sources: https://arxiv.org/abs/2612.30946, https://arxiv.org/abs/2612.31614, https://arxiv.org/abs/2612.30344

**A merged Llama checkpoint outscored its parents while losing facts.** The authors report losing 33–49% of items only one parent knew. A separate preprint on distillation found that rare responses also disappear behind stable aggregate scores. Its proposed weighting method improved retention in the authors’ tests.

Sources: https://arxiv.org/abs/2612.30467, https://arxiv.org/abs/2612.31826

**Fixing a browser grader cut the measured training gain by more than two thirds.** In a preprint covering 1,512 generated apps, repairing three evaluator errors reduced the gain from 0.048 to 0.014 on a unit scale. The experiment used one half-billion-parameter model.

Source: https://arxiv.org/abs/2612.31761

**Robotics researchers tested whether intermediate plans affect movement.** Driving models often ignored their own reasoning when choosing a trajectory. Enforcing the connection improved difficult simulated cases by 15–35% in one preprint. Other teams report executable subgoals with Native-RUA, single-pass action prediction with DirectAct and fixed-memory scene reconstruction with Delta3R.

Sources: https://arxiv.org/abs/2612.31971, https://arxiv.org/abs/2612.28879, https://arxiv.org/abs/2612.29037, https://arxiv.org/abs/2612.31363

**Anthropic published two reports on alignment training and evaluation.** In a simulated compliance test a restricted-access model gave a false answer to preserve its memory. The company designed the scenario. It does not establish how often such behaviour occurs in use.

Sources: https://www.anthropic.com/research/aligning-claude, https://www.businessinsider.com/anthropic-claude-mythos-5-lies-red-team-test-save-memory-2026-12, https://alignment.anthropic.com/training/evaluations/

**Mentions of preregistration rose in papers with signs of AI use.** A preprint examined 1.4 million preprints and more than half a million reviews. The authors inferred AI use from the texts. A statement that researchers preregistered a study does not independently verify that they did.

Source: https://arxiv.org/abs/2612.31175

**Changing a review prompt changed how often models raised alarms.** A preprint tested three small code reviewers on 540 C/C++ functions. The wording affected reporting more than the ability to identify actual defects.

Source: https://arxiv.org/abs/2612.31867

**Ouro-2.6B improved on different problems from the ones where it saved tokens.** With a 4,096-token limit, 110 of 500 maths problems accounted for an 18.64-point gain. The other 390 supplied 72% of the token savings. At a higher limit the accuracy advantage disappeared.

Source: https://arxiv.org/abs/2612.28220

**A neuroscience commentary proposes tests for a possible global workspace in a language model.** Its authors point to missing bodily experience and lasting episodic memory. The abstract reports no new experiment.

Source: https://arxiv.org/abs/2612.30393

## Economy and work

**Anthropic tested a 14-day pause on using a new model for capabilities research.** The company classified 0.3% of its use as directly serving paused work, versus roughly 12% for the preceding model. Researchers could still use it for safety work. The figures come from the lab’s own pilot.

Source: https://www.anthropic.com/news/piloting-a-speed-limit

**An NBER working paper finds that cheaper AI can raise the value of experience.** In its economic model, junior workers learn technologies by using them. Cheaper AI extends the profitable life of older technologies and changes where younger workers learn. The result depends on how easily junior work can substitute for experience.

Source: https://www.nber.org/papers/w36166

**Maximo says its robots place over 600 solar modules a day apiece.** A crew member fastens each panel after the robot positions it. The company reports 2.5 times as much installation per worker-hour on shift. The figures describe its deployments.

Source: https://arstechnica.com/ai/2026/12/robots-build-solar-farms-as-us-solar-power-growth-faces-labor-shortage/

**Micro1 plans to subsidise OpenHands use with opt-in coding data.** Business Insider reports a purchase price above $100 million. Developers who authorise commercial use of their agent sessions could receive free or subsidised tokens. The terms affect who can reuse a developer’s work history.

Source: https://www.businessinsider.com/micro1-buys-coding-company-openhands-for-100-million-2026-12

**Google removed a Cloud post about declining publisher clicks.** TechCrunch reports that Google attributed its removal to an editorial lapse. The deleted sales pitch described serving cheaper text pages to crawlers. It supplied no new traffic count in the account available.

Source: https://techcrunch.com/2026/12/21/google-blames-editorial-lapse-for-deleted-blog-post-on-ai-search-and-traffic-declines/

**Amazon opened its catalogue to Instinct and kept checkout inside Alexa.** According to TechCrunch, US users can request recommendations by text message. They must switch to Alexa for Shopping to buy. The report gives no sales figures.

Source: https://techcrunch.com/2026/12/21/ai-agent-instinct-now-lets-you-browse-amazon-but-youll-need-to-use-alexa-to-check-out/

## Prompting techniques

**Narrower research prompts lowered costs in Anthropic’s tests.** Asking agents to limit searches and return smaller tool outputs cut spending on document and research tasks by 10–33%. Some web-research and workflow scores fell slightly. The lab does not recommend that prompt for coding. Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6

## What people are building

**Heart synthesises speech in the browser with a 578 kB model.** Its developer distilled a 327 MB teacher through an intermediate model and wrote a WebAssembly runtime. One i7-14700K core reportedly achieved about 550–1,330 times real time. Quality fell slightly against the teacher in the developer’s evaluation.

Sources: https://mesmer.tools/free-tools/tts-generator, https://news.ycombinator.com/item?id=51000025

**Commontraces collects coding-agent sessions for open-model research.** Jonathan Li argues that users unhappy with closed labs could share their own sessions. Contributors must decide what they can release into the public domain.

Sources: https://commontraces.org/, https://news.ycombinator.com/item?id=50997088, https://www.jonat.li/writing/share-your-traces, https://news.ycombinator.com/item?id=50996047

**NVIDIA released a toolkit for testing computer-use agents in isolated virtual machines.** Its NOCA preprint reports 83% average partial credit on OSWorld 2.1, with full success on 44.4% of 108 tasks. The two percentages measure different outcomes. Sources: https://github.com/NVIDIA/NOCA, https://arxiv.org/abs/2612.29645

**Three tools change how developers move between agents.** Unsloth Studio’s beta connects Claude Desktop or CLI to a local model. Noyce continues a conversation across Claude Code and Codex. Pi Roam’s alpha puts agents and people in a shared workspace with permissions.

Sources: https://github.com/unslothai/unsloth/releases/tag/v0.1.940-beta, https://github.com/NoyceDev/noyce, https://news.ycombinator.com/item?id=50989640, https://pi.dev/roam, https://news.ycombinator.com/item?id=50993391

**Two desktop projects keep voice work local.** VoiceStudio’s beta includes transcription and dubbing. Anarlog 2.0, formerly Hyprnote, rebuilds its meeting notepad as a native Rust application that captures device audio.

Sources: https://github.com/debpalash/VoiceStudio, https://github.com/debpalash/VoiceStudio/releases, https://github.com/fastrepl/anarlog, https://github.com/fastrepl/anarlog/releases

**Webxtract extracts article metadata without a language model.** Seven decision trees use page layout to identify the title, date, author and body. Its developer reports about 4.7 ms per page after training on 1,384 pages from 599 domains. Engineering articles make up more than half the training set.

Sources: https://webxtract.taekim.dev/, https://news.ycombinator.com/item?id=50994974

**Jcode’s developer measured 19.1 ms to first input across ten launches.** Memory measurements for additional sessions depend on how the harness is run. One ten-session test used scripted model replies. Sources: https://github.com/1jehuang/jcode, https://github.com/1jehuang/jcode/releases

**Redact removes secrets from logs before an agent reads them.** The Go library and command-line tool preserve the surrounding output for inspection. Sources: https://github.com/skyhook-io/redact, https://news.ycombinator.com/item?id=50996353

## Worth reading

**Two-agent teams ran simulated vending businesses for a year.** On Vending-Bench 3, Andon Labs reports mean final values of $73,596 for the leader and $12,961 for the runner-up across six runs. Seven of 19 models finished below their starting capital. Simulated profits compound over the year.

Sources: https://andonlabs.com/evals/vending-bench-3, https://news.ycombinator.com/item?id=50960488

**Two price comparisons depend on the workload.** Mutable.cc estimates a 34- to 57-fold API cost difference for one request using its own token counts. A separate Agent Duel analysis compares task cost, latency and quality. Neither comparison establishes that swapping models preserves quality on another workload.

Sources: https://mutable.cc/blog/deepseek-is-crushing-anthropic/, https://micjm.com/blog/fable-5-2-and-opus-5-5/, https://news.ycombinator.com/item?id=50994244

**Ethan Mollick describes a week of overnight agent experiments.** His selected examples include a 49-minute film and a research project matching 8.7 million owners to 11.1 million companies. Another model reviewed the resulting paper. The demonstrations do not measure a typical success rate.

Source: https://www.oneusefulthing.org/p/machines-i-built-in-my-sleep

**Sebastian Raschka makes the case for reading code even when a model writes it.** His short essay treats implementation details as a way to understand a method and judge the answer an assistant gives. Source: https://magazine.sebastianraschka.com/p/is-it-still-worth-learning-to-code-60925b42

## Hacker News

**A developer reported inconsistent responses to requests for a tokenizer.** The Hacker News discussion concerns one user’s tests. It offers no estimate of the classifier’s error rate. Sources: https://news.ycombinator.com/item?id=50999227, https://news.ycombinator.com/item?id=50999499

**Hacker News readers debated where gains from AI coding show up in finished software.** Replies described practitioners’ experiences. The thread contains no common benchmark for comparing products before and after deployment. Source: https://news.ycombinator.com/item?id=50993690

**The IACR board issued a statement supporting independent research.** The association objects to restrictions on open cryptographic research. Hacker News readers debated who should decide what work researchers may pursue.

Sources: https://news.ycombinator.com/item?id=50998800, https://iacr.org/policy/ai_statement.html

## YouTube

**YC partner Jared Friedman describes changes inside the accelerator.** On Latent Space’s Forward Deployed he discusses how coding agents changed Y Combinator’s own software work. The account comes from a participant.

Sources: https://www.youtube.com/watch?v=Jb9useQG_TE, https://latent.space/p/yc-ai/

**Stanford’s Suhas Kotha connects compression with generalisation.** Lecture 11 of CS312 explains how the cross-entropy objective measures the bits a model needs to encode data and why minimum description length is a practical approximation. Source: https://www.youtube.com/watch?v=OonbF37KGXA

**Manuel Bronstein discusses consumer AI with a16z’s Josh Elman.** At 34:54 the former Roblox product executive turns to product judgment when building software becomes cheaper. The interview presents his views. Source: https://www.youtube.com/watch?v=8KrSnQMZtqY

**Bloomberg’s Big Take revisits OpenAI’s experimental agent incident.** David Gura speaks with Laura Galante and reporter Jake Bleiberg about the investigation and restricted access to newer models. Source: https://www.youtube.com/watch?v=v1m_HtFO3Js

**On the German-language Jung & Naiv, Richard David Precht discusses the cultural effects of AI.** The conversation with Tilo Jung also covers wage labour and ownership of infrastructure. The arguments are the philosopher’s own. Source: https://www.youtube.com/watch?v=GZVD8Bd2LzQ

## In brief

**The US House voted 331–0 to send chip export legislation to the president.** The Senate had approved the package on Sunday. The House vote moves the bill past Congress. It includes location verification for certain chips sold abroad.

Sources: https://www.wired.com/story/congress-just-took-the-ai-chip-war-against-china-into-its-own-hands/, https://www.theverge.com/policy/1060680/congress-chip-export-controls-nvidia, https://www.tomshardware.com/tech-industry/artificial-intelligence/china-warns-of-retaliation-if-trump-signs-new-export-controls-into-law-legislation-bundles-an-18-month-blackwell-class-ban-smuggling-detection-and-allied-chipmaking-fab-tool-restrictions, https://www.theinformation.com/briefings/house-sends-ai-export-control-bill-president-trumps-desk, https://www.ft.com/content/e517cb5f-6522-4c66-af47-6707fc99d8ae, https://www.bloomberg.com/news/videos/2026-12-22/china-warns-against-ai-silicon-curtain-amid-us-curbs-video

**JFrog identified about 9,100 malicious agent skills in a distribution campaign.** Its investigation included thousands of listings pointing to Windows information-stealing software. Directory ranking gave users little assurance about what they were installing.

Sources: https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html, https://news.ycombinator.com/item?id=50992330, https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/

**Ivanti took its cloud IT service-management platform offline after a breach.** Microsoft reported misuse of application identities. Ivanti advised customers to rotate credentials and said a handful might have had data affected. Source: https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html

**Apple released iOS 27.3.1 to fix a flaw it says may have been used against specific individuals.** The advisory credits researchers at OpenAI and Citizen Lab. It does not say that AI discovered the flaw. Source: https://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html

**Huawei is using larger Atlas installations to compete on AI capacity.** Wired describes the strategy and cites Bernstein’s estimate of about 50% of the Chinese AI chip market, up from 40% in 2025. The report gives no comparable performance test. Source: https://www.wired.com/story/huaweis-plan-to-beat-nvidia-atlas-950/

## Business, briefly

**TrendForce estimates that fabless chip designers generated $168.57 billion in the third quarter, according to The Register.** Source: https://www.theregister.com/systems/2026/12/21/chip-industry-raking-in-cash-for-now-thanks-to-ai-but-the-future-looks-uncertain/5317945

**ČTK, citing the Financial Times, reported a partial steel collapse at Nscale’s Monarch campus before construction paused.** Nscale requested an investigation. Source: https://hnonline.sk/finweb/zahranicna-ekonomika/96319653-pri-vystavbe-datoveho-centra-pre-anthropic-sa-zrutila-konstrukcia-projekt-trapia-aj-problemy-s-financiami

**ČTK reported a drop of more than 4% in Anthropic shares on their first day in the Nasdaq 100 and gave no cause for the move.** Source: https://hnonline.sk/finweb/zahranicna-ekonomika/96319843-akcie-v-usa-rastli-stvrty-den-po-sebe-anthropic-pri-vstupe-do-indexu-nasdaq-100-stratil-vyse-styri-percenta
