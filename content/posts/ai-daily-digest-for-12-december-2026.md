+++
title = "AI Daily Digest for 12 December 2026"
description = "Two-thirds of Texas data centres seeking power reported no customer. OpenAI released GPT-6.3 Astra and Google set a new price for writing Gemini 4 prompts to cache."
tags = ["business", "models", "agents", "research"]
date = 2026-12-12T04:06:48+01:00
draft = false
+++

## Top stories

**286 of 429 Texas data centres seeking grid power reported no customer.**

Texas grid operator ERCOT asked developers how much of their planned computing capacity already had a buyer. The 286 facilities reporting no customer accounted for 61% of the electricity demand requested by the group. Another 104 reported customers for all their capacity and 39 for part of it.

For a grid planner, a request to connect a facility and a commitment to buy its computing output answer different questions. ERCOT relied on developers’ own answers. A separate audit cleared 344 projects to proceed and did not ask the group already studied about customers. The two reports give different views of how much proposed demand will materialise.

Sources: https://www.ercot.com/files/docs/2026/12/10/ERCOT-Data-Center-State-and-Community-Impact-Report-2026-.pdf, https://www.ercot.com/files/docs/2026/12/10/Batch_Zero_Verification_and_Audit_Report_2026-12-10-.pdf

**OpenAI triples included Astra usage and keeps base API rates unchanged.**

GPT-6.3 Astra arrived in ChatGPT, Codex and the API on December 11. Plus, Pro and Business subscribers get three times the included usage of its predecessor. Standard API rates start at $8 per million input tokens, $0.40 for cached input and $40 for output. OpenAI reports 25% faster serving.

On the Artificial Analysis Intelligence Index, Astra scored 64 at maximum effort, one point below Claude Fable 5.2. The benchmark company measured $6.13 per task against $26.54 for Claude. Cached input accounted for $4.28 of Astra’s bill. The company also measured more hallucinations on its knowledge test. OpenAI retained its Critical cybersecurity rating and reported regressions in keeping actions within the user’s request.

Sources: https://openai.com/index/introducing-gpt-6-3-astra/, https://deploymentsafety.openai.com/gpt-6-3-astra, https://developers.openai.com/api/docs/changelog, https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence, https://openai.com/index/introducing-gpt-6-3-astra, https://news.ycombinator.com/item?id=50857431, https://news.ycombinator.com/item?id=50859326, https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/, https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/

**Google sets a 25% premium on Gemini 4 cache writes.**

Starting January 12, 2027, writing tokens to a Gemini 4 prompt cache will cost 1.25 times the service tier’s base input rate. In return, Google will keep entries for at least five minutes by default. Reading a cached token costs 5% of the base rate. Google offers an opt-out.

The bill will depend on whether an application reads the same material again. A repeated system prompt can earn the read discount on later requests. A prompt written once and never reused incurs the premium without that saving. One Hacker News commenter calculated a 9% increase on their own historical traffic. That estimate applies to one workload.

Sources: https://aistudio.google.com/docs/changelog, https://news.ycombinator.com/item?id=50858149

**Thinking Machines releases the base weights of Inkling 2 Mini.**

The Apache 2.0 checkpoint accepts images and text and produces text. It has about 26.4 billion parameters, of which 5.4 billion are active per token. Researchers can use this stage of the model to study the effects of subsequent training or to fine-tune their own version.

Its architecture changes how to read the parameter count. Twelve of the 24 layers run three times, so each token passes through 48 layer applications. The roughly 20 GB download uses mixed numerical precision. The model card recommends at least 32 GB of video memory and provides no benchmark results for the base checkpoint.

Source: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base

**Trio reports 128 live calls in process and 64 through its server.**

A speech model must deliver each piece of audio before its playback deadline. Trio schedules the stages of all active conversations together and shares GPU memory across them. Its developers measured 46 milliseconds of median latency across 128 simultaneous full-duplex calls on one H100, with no late frames in that test.

The route through the actual server matters. On the same card the team reported 64 calls at roughly 43 milliseconds through its server, or about 50 for calls of arbitrary length. A separate H200 comparison used a 150-millisecond deadline. These are measurements from the developers’ research preview.

Source: https://github.com/triody-ai/trio

**Four agents gained even when they all had the same clues.**

Ben Burtenshaw and Kashif Rasul compared teams with shared generation budgets of 64 or 128 tokens per question. Four independent answers could be put to a vote, or the agents could first write to a shared board. They used one quantised Qwen3-4B model and 60 held-out questions, keeping the total token budget fixed.

When clues were divided among the agents, the board helped them solve ten more questions than voting alone. Even with identical clues, the board group solved 29 questions against 18 for the vote. Hiding the board cut the score to 17. The result isolates a benefit on this small benchmark. It leaves open whether a larger model or a different task would gain as much.

Source: https://huggingface.co/blog/training-swarms-part-2

## Releases

**Dexter-1 uses screen video to guide a mouse pointer.**

Steelman Labs’ model has 800 million parameters and predicts a target and gesture about once every 133 milliseconds. The developer paired it with a larger planner for its evaluations, so the scores describe the combined system.

Source: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B

**Cohere and Kakao release small models for different jobs.**

Cohere’s 400-million-parameter model drafts seven tokens at a time for North Mini Code, with no published speedup on its card. Kakao’s model accepts speech, images and text and supports streaming translation between Korean and English. Its language component has 1.29 billion parameters.

Sources: https://huggingface.co/CohereLabs/North-Mini-Code-1.0-dspark, https://huggingface.co/kakaocorp/kanana-2-o-1.3b

**ACE Music targets local stereo generation.**

The model card describes tracks up to ten minutes long at 48 kHz, with vocals in 30 languages. It calls for roughly 13 GB of disk space and at least 8 GB of GPU memory. The developer reports 4.4 seconds to first audio on an RTX 5090.

Source: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash

**Claude Code protects its installation and Codex changes its default.**

Claude Code 2.1.346 makes its own program read-only in the macOS and Linux sandbox. Projects that update that package must do so outside the sandbox. Codex 0.177.3 makes GPT-6.3 Astra the default in its bundled catalogue.

Sources: https://github.com/anthropics/claude-code/releases, https://github.com/openai/codex/releases

## Research

**Distillation experiments test what students learn from model outputs.**

One preprint finds that shorter reasoning after self-distillation can accompany a loss of accuracy on some tasks. In a separate Qwen3.5-9B study, Markdown appeared in 97% of regenerated training examples and none of the originals, complicating claims about improved ability. A small LessWrong experiment tests whether written norms transfer from a teacher to a student.

Sources: https://arxiv.org/abs/2612.17319, https://arxiv.org/abs/2612.10488, https://www.lesswrong.com/posts/FxBqLa9b3Kq2N5zM6/can-models-align-themselves

**Two papers test how easily an evaluator can be misled.**

The D² authors propose giving a candidate proof to weaker models and testing what they can reproduce. Probe Hygiene finds that different evaluation choices can produce opposite conclusions from the same internal activations. Its paired controls sharply reduced performance on planted shortcuts.

Sources: https://arxiv.org/abs/2612.15466, https://arxiv.org/abs/2612.16903

**Visual tests can reward a model for overlooking the image.**

Across six model families, larger systems leaned more heavily on language expectations on two of three counterfactual benchmarks. A separate frame-blind predictor reached 79% of the best published score on the median of nine video tests. Another study found that compression artefacts can reveal whether a clip is playing backwards.

Sources: https://arxiv.org/abs/2612.12852, https://arxiv.org/abs/2612.11940, https://arxiv.org/abs/2612.17284

**Short notes preserve answers better than they preserve corrections.**

On 200 synthetic problems, recall reached 98% with a 32-character note, but revision fell from 91% to 57% when a premise changed. Storing the rule with labelled inputs improved correction in a controlled comparison. Another study found that cached answers survived source withdrawal, with retention ranging from 10 to 36 of 43 cases when the memory writer changed.

Sources: https://arxiv.org/abs/2612.16362, https://arxiv.org/abs/2612.12564

**Stopping at the first repeated answer cuts sampling cost.**

Across 15 benchmarks and eight models, the method stopped after 2.64 answers on average. It recovered 79.5% of the gain from majority voting at about 4% of its cost. It saves the most when a model already gives consistent answers.

Source: https://arxiv.org/abs/2612.08857

**Research benchmarks test whether an agent can finish a sequence of experiments.**

Mini-Frontier-Lab links 29 tasks on an eight-GPU system so a mistake can carry into later work. In OpticsLab, expert procedures solved 92–100% of simulated tasks. The best of 18 models passed about half under strict calibration. The simulator was calibrated on one real measurement.

Sources: https://arxiv.org/abs/2612.17333, https://arxiv.org/abs/2612.13082

**The software around a coding model can change a session’s bill.**

On 504 sessions, the developers of puq code report that changes to their software cut the cost of a twelve-turn session by 51% with Claude Opus 5.5 and 28% with a smaller model. Some savings seen on single tasks disappeared over full sessions. The team built the agent and its comparison benchmark.

Source: https://arxiv.org/abs/2612.11850

**Agents carry old habits into changing tasks.**

Across 20 models playing games with changing rewards, obsolete context could hurt even strong performers. Separately, a self-play study found that retaining previously learned principles raised a Qwen score by 4.61 points. Its tests covered only Qwen and Gemma.

Sources: https://arxiv.org/abs/2612.16519, https://arxiv.org/abs/2612.14114

**FM-Pochi-32B earns 21 of 42 points on six Olympiad problems.**

A human expert graded the model’s 2026 International Mathematical Olympiad solutions above the 16-point bronze threshold. Its weights, data and training checkpoints were released before the contest. The result rests on one grader and six problems.

Source: https://arxiv.org/abs/2612.17241

**Researchers test explanations of model activations in both directions.**

One study changed a small model’s refusal behaviour by writing two sentences back into an internal representation. Anthropic separately reports that reading multiple layers improved its explanations on most of a new set of Qwen3-8B tests. The lab describes these results as work in progress.

Sources: https://arxiv.org/abs/2612.08720, https://transformer-circuits.pub/2026/december-update/index.html

**Evaluators study arguments, bias and uncertainty from different angles.**

A relevance measure separated sound from unsound arguments better than conditional probability in 26 of 27 models. RAIL examined how groups of agents changed the biases of the underlying model. TrajECT tracked uncertainty as small models generated answers across six question-answering datasets.

Sources: https://arxiv.org/abs/2612.12407, https://arxiv.org/abs/2612.10404, https://arxiv.org/abs/2612.16213

## Economy and work

**Employees report that checking agent work often costs more effort than doing it.**

In an EY survey of 21,500 employees in more than 70 countries, 58% reported this problem and 35% said their employer had redesigned workflows. EY sells related consulting services. Google engineer Bryan Bonnet separately offers a hypothesis about the strain of switching between supervisory tasks, based on personal experience.

Sources: https://www.theregister.com/ai-and-ml/2026/12/09/most-workers-say-babysitting-ai-agents-is-more-hassle-than-just-doing-the-job/5315621, https://research.google/pubs/why-agentic-coding-feels-more-draining-than-manual-coding/

**Anthropic’s advertised life-sciences roles rose from four to 25.**

Epoch AI counted postings between March and December 3. Open positions show where a company is recruiting. They cannot establish how many people it hired.

Source: https://epoch.ai/data-insights/anthropic-life-sciences-hiring

**GitHub changes the denominator in Copilot usage reports.**

From December 10, each code review counts as one session and reviews no longer count as cloud-agent activity. Requests without a usable session identifier drop out of session counts. GitHub says billing and token totals are unchanged. The rolling 28-day report will temporarily mix both methods.

Source: https://blog.github.com/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/

**Server revenue nearly doubled while shipments rose 30.7%.**

IDC figures reported by The Register put third-quarter sales at $227.6 billion, up 97.3% year on year. GPU-accelerated systems accounted for $130.4 billion. Average revenue per server rose about 51%, so shipment growth alone cannot explain the sales figure.

Source: https://www.theregister.com/systems/2026/12/11/server-industry-revenue-nearly-doubles-as-ai-sucks-the-life-out-of-everything-else/5316095

**Cryptographers ask labs to reopen access for research.**

More than 100 signatories argue that restrictions on advanced models also hold back defensive academic work. The statement asks OpenAI and Anthropic to reconsider access. It presents the researchers’ case for a change.

Sources: https://www.theregister.com/ai-and-ml/2026/12/11/crypto-wizards-beg-openai-and-anthropic-for-access-to-latest-super-models/5316228, https://cryptography-letter.ai/

## Prompting techniques

**OpenAI documents how to use longer reasoning runs.** The GPT-6.3 Astra guide describes a beta mode that can work on a problem for up to 24 hours. OpenAI reports a gain on its internal hard-maths set, while Artificial Analysis found higher costs on time-limited tasks. Sources: https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra, https://developers.openai.com/api/docs/guides/persistent-reasoning

## What people are building

**Two local-model projects change how models represent information.**

Pioupiou JEPA explores predicting representations with a roughly two-billion-parameter model. Austria’s DASLab released non-uniform quantisations of Qwen4-35B-A3B for local inference.

Sources: https://huggingface.co/Ricuicui/pioupiou-jepa-1.8, https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

**Three projects tackle the coding-agent interface.**

OpenCola aims to keep slower local models responsive, Charm released version 1.0 of its terminal agent Crush, and Verre provides a desktop window for 22 agents. Verre’s developer reports about 40 MB of idle memory use.

Sources: https://github.com/francescobianco/opencola, https://github.com/charmbracelet/crush/releases/tag/v1.0.0, https://github.com/EveningStudy/verre

**Open WebUI and ComfyUI add team and image features.**

Open WebUI 0.14.0 lets teams share folders, models and knowledge bases. ComfyUI 0.48.0 adds Ideogram 4.6 and a sparse attention node for NVIDIA and AMD. The notes give no speed measurements for that change.

Sources: https://github.com/open-webui/open-webui/releases/tag/v0.14.0, https://github.com/comfyanonymous/ComfyUI/releases/tag/v0.48.0

**Two memory systems retain different kinds of evidence.**

AmpUp Memory extracts advice from successful agent runs and returns one relevant skill before a later run. Engram stores original material separately from reviewed claims in a Markdown knowledge graph tracked in Git.

Sources: https://github.com/A79-ai/ampup-memory, https://github.com/kasimlohar/engram

**Pandra packages agent instructions with their dependencies.** One configuration file defines the agent, tools and hooks. A lockfile records dependencies so the same project can run through an existing coding tool such as Claude Code or Codex. Source: https://github.com/pandra-io/pandra/

**Voice agents recognised spoken emotion labels more readily than tone.** Cekura reports 100% recognition when callers named an emotion and 2% when they conveyed it only by tone. The vendor tested seven agents in 280 US-English calls with 23 paid actors. It did not publish individual model scores or agreement among graders. Source: https://news.ycombinator.com/item?id=50840628

**Sublock adjusts model behaviour during inference.** The toolkit changes internal activations while leaving model weights intact. The authors report up to 2,500 simultaneous edits in a fact-editing mode. That figure comes from the project’s own tests. Source: https://github.com/ramongougis/sublock

**A Java benchmark isolates framework overhead.** Using a scripted server in place of a model API, Helios reports 107,434 sessions per minute for its own framework and 103,924 for LangChain4j. The ten-minute tests used 50 concurrent sessions and exclude model inference time. Source: https://github.com/standardapplied/helios-benchmark

## Worth reading

**Researchers look for layers that settle a factual answer.** Fields Institute AI Safety tested attention interventions across twelve open-weight models with 32 to 94 layers. The experiments use fact-completion prompts and examine when the subject of a question begins to affect the eventual answer. Source: https://www.lesswrong.com/posts/jorjAyedpfN4fgBLM/decision-layers-in-llms

**Nathan Lambert offers advice on beginning a career in machine learning.** In a written version of his NeurIPS workshop talk, Lambert argues for publishing work that others can inspect. He also explains why an established researcher’s career advice may fit the adviser better than a newcomer. Source: https://www.interconnects.ai/p/advice-for-new-people-in-ml

**A podcast examines the cost of attention in video generation.** On TWIML, Qualcomm researcher Mohsen Ghafoorian attributes more than 86% of computation in Wan 14B to self-attention. He explains how his team combines attention methods and reduces a model for smaller hardware. Source: https://twimlai.com/podcast/twimlai/hidden-attention-tax-ai-video-generation

## Hacker News

**Readers debate how the proposed TRACE Act would affect open models.**

A commentator argues that registration requirements could reach platforms distributing certain models and derivatives. Readers disagree about enforcement. An anonymous archive also drew questions about provenance. The bill’s reach remains a matter of legislative interpretation.

Sources: https://news.ycombinator.com/item?id=50852005, https://news.ycombinator.com/item?id=50847856, https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants, https://news.ycombinator.com/item?id=50850418, https://openface.co/

**A linguist examines language attributed to Claude’s internal reasoning.** The author identified words resembling existing languages and offered a translation in the discussion. A decipherable passage alone cannot establish why a model produced it. Source: https://news.ycombinator.com/item?id=50847550

**A reported Kindle refusal prompts a debate over user control.** A poster said Claude Code stopped a task involving purchased books. Commenters offered conflicting accounts of similar requests. The discussion provides anecdotes rather than a systematic refusal test. Source: https://news.ycombinator.com/item?id=50855390

**Developers discuss who should pay for coding agents.**

Earendil’s Radius service prompted questions about how the makers of Pi fund their work. In a separate discussion, users described routing agents through employer accounts to keep company data and costs under one contract.

Sources: https://news.ycombinator.com/item?id=50853931, https://news.ycombinator.com/item?id=50856699, https://earendil.com/posts/radius/, https://github.com/charmbracelet/crush/releases/tag/v1.0.0, https://news.ycombinator.com/item?id=50848919

**Readers question the comparison behind Waymo insurance figures.** Swiss Re figures quoted in the discussion put property-damage claims 93.7% lower and bodily-injury claims 95.2% lower than for human drivers in the same postcodes. Readers asked how well geography accounts for different routes and driving conditions. Sources: https://news.ycombinator.com/item?id=50857341, https://www.swissre.com/reinsurance/insights/waymo-safety.html

## YouTube

**Stanford’s CS230 lecture follows a model into a working product.** Kian Katanforoosh covers prompt chains, retrieval and agents in lecture eight. The published description explains where an engineer can evaluate separate stages of a system. Source: https://www.youtube.com/watch?v=4nqAwz7TXtE

**Two interviews examine what AI businesses still lack.**

Tacit Labs chief Nicole Fitzgerald argues on a16z that scientific work requires better records of experiments. Benedict Evans and Steven Sinofsky discuss the gap between occasional and frequent AI use. Both interviews present the speakers’ assessments.

Sources: https://www.youtube.com/watch?v=MlasZDbo5YQ, https://www.youtube.com/watch?v=RN0RgOeBXNE

**Bloomberg and The Economist examine chips and accountability.**

Bloomberg Originals covers China’s efforts to develop advanced chips under export restrictions. The Economist asks Anduril chief Brian Schimpf who bears responsibility for decisions involving autonomous weapons.

Sources: https://www.youtube.com/watch?v=rXipBpQDQBM, https://www.youtube.com/watch?v=SWKQIBD2AQc

**German-language programmes examine AI risk and local dictation.**

ARTE’s documentary compares the views of Geoffrey Hinton, Yoshua Bengio and Yann LeCun. Heise’s c’t 3003 tests local dictation tools including Handy and OpenWhispr. These summaries follow the programme descriptions.

Sources: https://www.youtube.com/watch?v=v5h4Jp_IzbQ, https://www.youtube.com/watch?v=Nh_Onwb4ONk

**Czech and Slovak programmes discuss how people use AI.**

On AI v kostce, Tom Krcha demonstrates a visual workspace for agents. On Aktuality.sk, science communicator Samo Kováčik discusses information overload and how people decide which claims to believe.

Sources: https://www.youtube.com/watch?v=ntJKNIPlPhE, https://www.youtube.com/watch?v=M9keLpz0NNw

## In brief

**Mozilla reports 146 Firefox bugs in about three weeks.**

The project identified 17 high-severity issues during an AI-assisted review. Engineers checked findings and a second engineer reviewed patches before they were merged. The results are reported by Mozilla and its model provider.

Source: https://openai.com/business/customer-stories/mozilla-firefox-security

**GitHub revises the scope of its May breach.** GitHub says the incident affected about 4,300 internal repositories, including a key used to sign Enterprise Server updates. GitHub replaced the key on May 26. The copied records included some customer contacts, and GitHub says repositories hosted in customer organisations were unaffected. Source: https://blog.github.com/security/update-on-the-may-2026-github-security-incident/

**European authorities address software repair and medical device updates.**

The European Commission announced a €15 million competition for AI-assisted vulnerability remediation. Britain’s MHRA separately opened a consultation on plans that would let medical device manufacturers agree a range of future software changes during certification. The guidance is a draft.

Sources: https://digital-strategy.ec.europa.eu/en/news/commission-launches-challenge-ai-powered-cybersecurity, https://www.gov.uk/government/news/mhra-seeks-views-on-software-and-ai-medical-devices-improvements

**IEEE approves the standard for 1.6-terabit Ethernet.** Eight lanes carry 200 gigabits per second each. Several vendors already offer compatible components. Approval alone gives no measure of deployment or interoperability. Source: https://www.theregister.com/networks/2026/12/11/newly-approved-p8023dj-standard-spins-ethernet-to-16-terabits-per-second/5316002

**An Arizona data centre permit passed without additional conditions.** 404 Media reports that Cochise County commissioners could not add proposed conditions after a nine-hour meeting with about four hours of public comment. The report adds detail to the approval covered on December 11. Source: https://www.404media.co/arizona-county-approved-elon-musks-50-billion-data-center-after-9-hour-meeting/

## What to watch

Google’s new cache terms for Gemini 4 take effect on January 12, 2027.
