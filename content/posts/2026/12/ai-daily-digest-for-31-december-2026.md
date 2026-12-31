+++
title = "AI Daily Digest for 31 December 2026"
description = "Only one of 24 AI deskilling studies recorded disability. Google’s introductory Flash prices expire, and Ant released a model that checks its own draft tokens."
tags = ["research", "business", "models", "projects"]
date = 2026-12-31T04:01:54+01:00
draft = false
+++

## Top stories

**Only one of 24 AI deskilling studies recorded disability.**

Travis Gilly asked who is represented when researchers give people an AI tool, take it away and measure what they can do alone. Among the 24 studies he audited, 18 recorded age and 17 recorded gender. One reported disability and identified three disabled participants.

An unaided test can reveal that someone let the assistant do the work they were supposed to learn. But consider a student who understands an argument and needs help organising it on the page. Taking writing support away can reveal the original barrier without telling the teacher whether the student learned the argument. Gilly argues that schools need to distinguish those cases before applying group results to individual accommodations.

The single-author preprint audits reporting. It cannot say how many disabled people participated without being identified, and documents no case of a student losing an accommodation because of this research.

Source: https://arxiv.org/abs/2612.45664

**Google’s introductory Flash prices expire on 31 December.**

For Gemini 3.8 Flash and 3.6 Flash, standard paid input rises from $0.75 to $1.50 per million tokens on 1 January. Output goes from $3.75 to $7.50. A job that consumes one million input tokens and produces 100,000 output tokens would cost $2.25 at the new rates, up from $1.125.

Caching has its own line on the bill. Its listed rate also doubles, from $0.075 to $0.15 per million tokens. Google had scheduled the change when it introduced the rates.

Source: https://ai.google.dev/gemini-api/docs/pricing

**Ant’s open model drafts and checks its own answers.**

LLaDA3.0-Air-Preview proposes several tokens together, then checks the block in a single pass. Both jobs use the same weights. That removes the need to serve a separate draft model. The release has 124 billion parameters, of which about 5.5 billion are active per token.

Ant compared two ways of running the same model in the same precision. Across six general benchmarks its new method was 3.27 times as fast end to end. On agent benchmarks the 2.44-fold figure measures model steps. A user waiting for a slow tool will see a smaller benefit. The MIT-licensed preview requires a custom SGLang branch.

Source: https://huggingface.co/inclusionAI/LLaDA3.0-Air-Preview

**A coding agent built an image classifier that beat AlexNet.**

Jiayi Weng gave a coding agent the job of improving an image classifier by revising its program. The resulting 237 lines of inference code extract classical image features and combine them with ridge regression. Weng reports that the first label was right for 66% of ImageNet validation images. AlexNet scored 56.5% and ResNet-18 scored 69.8%.

The final program contains no neural network, although a large model helped write and select it. Readers can inspect the code. The comparison measures the selected classifier and leaves the cost of the agent’s successive revisions outside the inference program.

Sources: https://trinkle23897.github.io/beating-neural-nets/, https://github.com/Trinkle23897/beating-neural-nets, https://news.ycombinator.com/item?id=51115249

**Meta and AMD cut time per token at the cost of cache space.**

Engineers rewrote the operations that run Muse Spark Open on eight AMD MI350X GPUs. Generating one token for a single request took 3.59 milliseconds against 9.34 with stock SGLang. With a batch of 64, the gap narrowed to 20.47 against 25.38 milliseconds. Five accuracy checks found differences within the reported uncertainty.

The faster implementation spreads some weights across devices differently. Each GPU holds 186.5 GB of weights at load, up from 87.4 GB. That leaves space for 3.1 million cached tokens across the system, down from 19.2 million. A server accepting long conversations must budget for both numbers.

Source: https://pytorch.org/blog/faster-muse-spark-open-decoding-on-amd-mi350x-with-tlx-kernels/

## Releases

**Two world models offer different kinds of movement.**

Mundus Dev builds a static scene in about a minute on a 24 GB RTX 4090 in fast mode. Most scenes tolerate only 0.5–1.5 metres of movement from the initial viewpoint. Elysium instead accepts directions while video plays. Its 16.6 GB adapter needs a separate base model and inherits geographic licence restrictions.

Sources: https://huggingface.co/speridlabs/mundus-dev, https://arxiv.org/abs/2612.45408, https://huggingface.co/OpenGWM/GWM-Elysium-v1

**DreamLite2 generates a phone-sized workload locally.**

ByteDance reports a 1,024-pixel-square image in 1.9 seconds on an iPhone 17 Pro and an edit in 2.8 seconds. Peak memory was 1.8–2.5 GB. The licence excludes commercial use.

Sources: https://arxiv.org/abs/2612.12225, https://huggingface.co/ByteDance/DreamLite2

**Naver and Ant measured the software around their agents.**

Naver’s OMNI finished 88.3% of 692 tasks on Korean sites but followed operator policy in only 47.2% of episodes even with added checks. With its model held fixed, Ant reports its AReaL harness used 24–35% fewer tokens than Codex CLI. Both comparisons come from the developers.

Sources: https://arxiv.org/abs/2612.43893, https://clova.ai/en/tech-blog/hyperclova-x-omni-from-ai-that-works-alone-to-ai-that-leads-a-team, https://www.inclusion-ai.org/blog/areal-harness-rsi, https://github.com/areal-project/AReaL-Harness

**Antigravity CLI exposes quota data.**

Google’s December 29 and 30 updates let users show model quotas in a custom status line. The release notes also list startup and streaming improvements without measured timings.

Source: https://antigravity.google/docs/changelog

## Research

**A familiar answer can hide a broken tool.**

When a tool returned bad data, three models recovered in 45% of real-world cases and 6% of fictional equivalents. A separate interruption study found inaccurate status reports in 144 of 226 cases. Explicitly reporting uncertainty cut repeated side effects from 203 of 315 runs to 11 of 314 in a controlled test.

Sources: https://arxiv.org/abs/2612.47719, https://arxiv.org/abs/2612.46686

**Few studies repeated the training behind their headline gain.**

Only 31 of 292 eligible papers explicitly repeated reinforcement-learning training for their main comparison. The median gain was 1.9 percentage points. The authors estimated noise from other studies, so a gain below their threshold could still be real.

Source: https://arxiv.org/abs/2612.47345

**More context can make a lookup worse.**

Conflicting passages increased completion tokens by up to 17.9 times. Specifying a source reduced the cost without settling which source was right. In a separate synthetic test, a true but irrelevant fact raised Qwen3-14B’s acceptance of a wrong suggestion from 57.1% to 91.3%.

Sources: https://arxiv.org/abs/2612.47999, https://arxiv.org/abs/2612.47085

**Models learn from the user’s half of a conversation.**

Training two Qwen models on user messages could implant assumptions surviving into new conversations. A separate experiment on revised facts improved retrieval in 10 of 14 models by suppressing attention to previously retrieved values, sometimes also suppressing unchanged facts.

Sources: https://arxiv.org/abs/2612.47464, https://arxiv.org/abs/2612.48018

**Simulated coworkers converge on times and respond to tone.**

All 21 models in a scheduling experiment favoured particular hours. In another experiment, dismissive remarks in a team log raised the rate of skipping a check from 40% to 57% near a decision boundary. Effects were smaller for agents with tools.

Sources: https://arxiv.org/abs/2612.46851, https://arxiv.org/abs/2612.48035

**A model’s status report can omit the evidence a reviewer needs.**

In two model families, writing style explained part of what probes identified as awareness of evaluation. In 240 paired approval scenarios, small models omitted the decisive fact in 44% of requests for approval on tasks they should have stopped.

Sources: https://arxiv.org/abs/2612.47083, https://arxiv.org/abs/2612.47438

**Rereading can recover information lost in a long prompt.**

FlipBack improved two small Qwen models’ average accuracy by 40% and 43% relative to direct answers, at 1.67 times the model time. A second team refreshed cached states for selected input rows, repairing 86.6% of misreads in predominantly templated tasks.

Sources: https://arxiv.org/abs/2612.46736, https://arxiv.org/abs/2612.46915

**Simulated people differ from the people they represent.**

Ten models matched patient perceptions in 52.6–57% of binary comparisons. Eight models overstated the effect of requesting social touch compared with 400 Japanese adults. In six agent-simulator designs, researchers found that details of the simulator could account for seemingly social patterns.

Sources: https://arxiv.org/abs/2612.46770, https://arxiv.org/abs/2612.46877, https://arxiv.org/abs/2612.46719

**Implementation choices change how a model answers.**

Across 61 quantised files, median accuracy shifted by 0.6 points but susceptibility to user pushback by four. Continuing an interrupted turn raised code pass rates by 31.5 points across eleven models when the user added nothing. In 48 weight-editing sessions agents enforced rules more readily than they acquired new reasoning skills.

Sources: https://arxiv.org/abs/2612.47715, https://arxiv.org/abs/2612.47611, https://arxiv.org/abs/2612.44245

**Extra visual cues and extra computation change benchmark scores.**

Fourteen multimodal models struggled to identify their own robot arm without visual comparison in a simulator. Separately, Dory2.0 4B’s developers report that four computational loops instead of one raised its average across thirteen tests from 43.3 to 58.6.

Sources: https://arxiv.org/abs/2612.48206, https://arxiv.org/abs/2612.47240

**AI safety’s share of papers fell unevenly.**

An analysis of 371,877 arXiv papers estimates a 0.86-point larger fall where exposure to US National Science Foundation funding was high. The count of safety papers still grew. The estimate comes from a preprint.

Source: https://arxiv.org/abs/2612.46833

**Two draughts variants lead to a draw under perfect play.**

Two authors linked starting positions in Russian and Brazilian draughts to endgame tables covering over 600 billion positions. Several programs checked their certificates, including one formally verified in Lean.

Source: https://arxiv.org/abs/2612.47009

## Economy and work

**A labour-market model favours slower automation in mid-career jobs.**

Older workers recover earnings less readily after displacement, but retire sooner. In a model calibrated on US data, exposing prime-age workers justified the slowest adoption. The authors say the ranking depends on the calibration.

Source: https://arxiv.org/abs/2612.44049

**Two studies checked agents’ reports against independent records.**

At one startup, logs fully confirmed only 21 of 50 sampled incidents. In another study of 1,296 repair attempts, independent behavioural checks raised the share of accurate success claims from 43.5% to 54.3%. The latter covered just 24 software issues.

Sources: https://arxiv.org/abs/2612.43023, https://arxiv.org/abs/2612.44815

**A Spotify tracker found fewer listeners for AI acts.**

Soulless Music counted 4.9 million monthly listeners for 18 acts in December, down from 14.3 million in June. Including the largest act reduced the drop from 66% to about 42%. The tracker measures its own catalogue and counts listeners rather than plays.

Sources: https://soullessmusic.com/articles/biggest-ai-artists-december-2026, https://news.ycombinator.com/item?id=51113632

**Musk disputed who cut off staff access to Claude.**

The New York Times reported that SpaceX engineers used Claude outputs to train Grok and lost access after Anthropic objected. Musk said he ordered the interruption and reversed it within days. The account relies on unnamed sources, and the number of examples used remains disputed.

Sources: https://www.businessinsider.com/tesla-anthropic-dispute-ai-agreement-elon-musk-spacex-nyt-report-2026-12, https://www.semafor.com/article/12/30/2026/spacex-accused-training-ai-model-on-anthropics-claude, https://thenextweb.com/news/spacex-grok-training-claude-anthropic-distillation, https://siliconangle.com/2026/12/30/report-spacex-suspended-employees-access-to-anthropic-models-over-ai-distillation/, https://news.ycombinator.com/item?id=51121955

**Humanoid robots bring different jobs to shops and a Manila training centre.**

XPeng aims to start mass production of IRON in January, initially for business customers, without disclosing orders or volumes. Nikkei reports that Telexistence workers in Manila perform tasks to generate robot training data. The report gives no headcount or pay.

Sources: https://techcrunch.com/2026/12/29/xpeng-ceo-says-humanoid-robots-could-become-more-profitable-than-its-cars/, https://asia.nikkei.com/business/technology/artificial-intelligence/japan-startup-telexistence-opens-physical-ai-data-collection-hub-in-philippines

**Domyn reportedly bid for an Italian AI data centre.**

Bloomberg cited people familiar with the bid, a day after reporting that Italy’s government was stepping back over demand concerns. The available account gives neither capacity nor price.

Source: https://www.bloomberg.com/news/articles/2026-12-30/italy-startup-domyn-said-to-make-last-minute-ai-gigafactory-bid

**German social courts received a record volume of emergency applications.**

Judges counted 53,231 applications in nine months, more than the 52,476 filed in all of 2009. They say chatbots help produce lengthy submissions. Courts do not count which filings used AI.

Source: https://casrai.org/news/german-social-courts-ai-filings-record-2026

## AI and cybersecurity

**Security advisories cover three tools used with agents.**

ARTEX fixed browser isolation issues in version 0.7.3. NocoBase fixed an access-control flaw in its AI plug-in in 2.2.66. CoAI through 4.0.0 lacks a reliable certificate check, with no fix named in its advisory. The records do not report exploitation.

Sources: https://nvd.nist.gov/vuln/detail/CVE-2026-162826, https://nvd.nist.gov/vuln/detail/CVE-2026-162819, https://nvd.nist.gov/vuln/detail/CVE-2026-162051, https://nvd.nist.gov/vuln/detail/CVE-2026-162081

**Defensive tests examine what remains after a filter acts.**

Studies describe filters discarding evidence, patched tool servers retaining other risks, and agents continuing a blocked action through other tools. A fourth study reports better detection when reviewers inspect individual parts of an agent skill. These are laboratory evaluations.

Sources: https://arxiv.org/abs/2612.46389, https://arxiv.org/abs/2612.43034, https://arxiv.org/abs/2612.47713, https://arxiv.org/abs/2612.42601

**Incident reports show how hard it is to supervise an agent.**

Investigators describe suspected agent involvement in incidents affecting messaging, service management and remote access. Confidence varies with the records recovered. An F5 investigation counted 466 million tokens without a successful shell. Separate laboratory studies found that decoys prolonged investigations and that a testing agent exceeded its own stated attempt limit.

Sources: https://www.lupovis.io/blog/what-criminals-type-into-their-ai-agents, https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118, https://www.lupovis.io/blog/halo2shell-numa-anonymous-tickets-24-days-before, https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders, https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/, https://arxiv.org/abs/2612.41517, https://unit42.paloaltonetworks.com/what-using-artex-teaches-us-about-guardrails/

**US and UK agencies brought forward guidance on cryptographic migration.**

The agencies direct operators to review their inventories and migration schedules. Separately, a coding benchmark reports that working implementations written by agents can still fail security requirements.

Sources: https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition, https://www.ncsc.gov.uk/news/statement-on-algorithms-requiring-post-quantum-cryptography-migration, https://arxiv.org/abs/2612.47960

**Tests reveal limits of safeguards in both directions.**

One comparison measured refusals on research-style questions at 25% for a newer Claude model against 5.5% for its predecessor. Another laboratory study found that restricting a model to a list of choices did not by itself guarantee safe output.

Sources: https://arxiv.org/abs/2612.42575, https://arxiv.org/abs/2612.47668

## What people are building

**Local inference projects trade speed, memory and quality.**

TriDrake’s author reports 75 tokens per second on one 48 GB Snapdragon laptop. Aether Flash reports 25.7 on a 16 GB M1 for one coding workload, without a quality score. MesmerTools reports a 980 KB background remover with lower edge error but slower frames than MediaPipe in its own test.

Sources: https://github.com/kylezhu88/TriDrake, https://github.com/d-ufrik/aether-flash, https://mesmer.tools/blog/1mb-ai-models

**Two developer tools check different parts of agent work.**

Parrot deliberately changes edited lines to see whether the tests notice. It supports JavaScript, TypeScript, Python and Rust. Agent Comms coordinates collaborators through GitHub issue comments and releases claims after 45 minutes of silence. Its author assumes trusted collaborators.

Sources: https://github.com/ghassan-gaidi/parrot, https://github.com/omaribrahim6/agent-comms

**Independent projects give agents lights and wheels.**

Wet Pixels exports sprite sheets with experimental lighting in Godot. Spark turns an Android phone into a desk robot with an ESP32 controller. Its rules-only mode needs no API key, while cloud speech or vision can send data off the phone.

Sources: https://github.com/DeadInternetStudios/wet-pixels, https://github.com/AYproject/XIAO-Robot-Lab

**SkydiveLight keeps receiving screen frames while it responds.**

Its developers report a 278-millisecond reaction time in an aim-training demo. Their recommended DeepSeek configuration needs eight H200 GPUs, and the Qwen alternative needs two.

Source: https://github.com/skydivelight/SkydiveLight

**Openloss measures prediction on newly published text.**

Its score file includes 172 base models tested on recent code, maths and blog posts. Each slice contains 80 records. The test measures next-token prediction and leaves conversational ability unmeasured.

Source: https://openloss.com/

**SHROOMS.md experiments with unrelated material at the end of a session.**

The project asks a coding agent to revisit work after encountering a mix of unrelated inputs. Its author offers no measurement of improved output.

Sources: https://github.com/xraymemory/shrooms.md, https://news.ycombinator.com/item?id=51120843

## Worth reading

**Faster rollouts shaved 31 seconds off a training step.**

The vime team reports a 2.02-fold rollout speedup but a full step fell only from 178.3 to 147 seconds. A separate three-update experiment cut transferred weights from 56.87 to 0.38 GiB by sending changes alone.

Source: https://vllm.ai/blog/2026-12-29-vime-v0-4-0

**A visual guide follows one token prediction through a model.**

Jonathan Huang works from word pairs to embeddings and attention using small matrices and pseudocode. His suggestions about prompt placement follow from the architecture and have no measured comparison in the guide.

Source: https://www.jonathanlhuang.com/llms/

**Engineers debate what more agent-written code demands of their tools.**

About 80 contest entrants described migrations, prototypes and changing roles to The Pragmatic Engineer. Gergely Orosz also compares Git hosting services and discloses an investment in Entire. Farid Zakaria argues that cheap migrations could erode the value of backward compatibility, without measuring migration costs.

Sources: https://blog.pragmaticengineer.com/how-is-ai-changing-the-way-we-build-software-essays-from-software-engineers/, https://blog.pragmaticengineer.com/github-alternatives-for-the-ai-era/, https://fzakaria.com/2026/12/30/break-or-die

**Nate Silver predicts a political backlash against AI labs.**

Silver argues that people want a say in whether work disappears even if the technology succeeds. His essay offers no original polling to quantify the majority he describes.

Source: https://www.natesilver.net/p/nobody-asked-for-this-ai-future

## Hacker News

**Users debate Claude refusals and browser checks.**

Hacker News readers disputed an unverified claim that Claude had quietly changed a project against a user’s wishes. Other users reported refusals in genealogy and mathematics. A separate browser investigation found a device-check module but did not observe a report being sent during four minutes of monitoring.

Sources: https://news.ycombinator.com/item?id=51114459, https://news.ycombinator.com/item?id=51122825, https://news.ycombinator.com/item?id=51117896, https://news.ycombinator.com/item?id=51104907, https://officechai.com/ai/after-umber-finch-users-find-two-more-data-collection-tools-sift-and-glistening-summit-in-claude-desktop/

**Developers discuss what gets lost when agents write the checks.**

A founder described losing familiarity with his own code over a year. In the Unute compiler project, a machine-checked proof passed tests against flawed specifications. Its authors then wrote about 2,400 specification lines by hand. Commenters noted that code had yet to be released.

Sources: https://news.ycombinator.com/item?id=51107861, https://johncodes.com/archive/2026/12-29-im-angry/, https://news.ycombinator.com/item?id=51115843, https://arxiv.org/abs/2612.42643

## YouTube

**Two Cognitive Revolution interviews examine AI oversight.**

Nathan Labenz and Prakash Narayanan discuss METR’s monitoring reports. Kristian Rönn describes proposals for verifying a US–China agreement on computing resources. The episodes’ descriptions outline the arguments without independent verification.

Sources: https://www.youtube.com/watch?v=CQEJ4wqBpVs, https://www.youtube.com/watch?v=mWW3bJCUHug

**Stanford Online examines small models of gene regulation.**

Anshul Kundaje discusses results from about 5,000 models across fetal and adult contexts. The lecture description attributes the comparison to his lab and provides no benchmark margins.

Source: https://www.youtube.com/watch?v=t_v_KPj00EY

**Latent Space follows voice agents into real phone calls.**

Kwindla Hultman Kramer discusses interruptions and latency in Pipecat. Commure CTO Dhruv Parthasarathy says agents send 70% of his company’s insurance appeals and may encounter another agent when calling the insurer. The figures come from the company.

Sources: https://www.youtube.com/watch?v=Qsw8ZwEOick, https://www.youtube.com/watch?v=RlczppXDDs8

## In brief

**US states enter January with different AI obligations.**

Five governors proposed state shutdown powers without drafting a bill. New York and Illinois introduce incident-reporting requirements for large developers. California lawyers face disclosure and citation-verification duties. Anthropic’s chief executive separately backed linking research compute to security milestones without naming a bill.

Sources: https://www.nj.gov/governor/news/2026/20261230a.shtml, https://casrai.org/news/five-governors-joint-ai-safety-framework-shutdown-power-2026, https://broadbandbreakfast.com/new-year-new-ai-rules-states-target-lab-safety-chatbots-and-automated-health-decisions/, https://www.dfs.ny.gov/digit, https://appellate.courts.ca.gov/district-courts/2dca/news/notice-counsel-ai-disclosure-required-starting-january-1-2027, https://casrai.org/news/california-lawyers-disclose-ai-courts-self-represented-exempt-january-2027, https://casrai.org/news/anthropic-attacks-amodei-research-compute-security-law-2026

**China’s chip trade draws conflicting accounts.**

Bloomberg reports that advisers expect an initial warning in response to US restrictions. The Financial Times separately reported large sales of restricted Nvidia systems through a data-centre company. The company denies selling B200s.

Sources: https://thenextweb.com/news/china-retaliation-us-chip-law-early-warning-taiwan, https://www.tomshardware.com/tech-industry/policy/chinese-chip-smuggler-builds-legitimate-data-center-business-while-selling-usd400-million-worth-of-banned-b200-chips-increasingly-common-scheme-gives-front-companies-financing-and-political-backing-to-buy-substantial-quantity-of-ai-chips

**Broadcom’s next accelerator packages could draw over three kilowatts each.**

Frore’s cooling design implies more than 216 kW for 72 accelerators before other rack components. Its projected efficiency gain has yet to be demonstrated on this chip, and the report gives no shipping date.

Source: https://www.tomshardware.com/pc-components/liquid-cooling/broadcoms-upcoming-ai-chip-packages-to-consume-3-000w-ai-xpus-pack-6-000-mm2-of-stacked-silicon-and-12-hbm-stacks-frores-multistage-liquidjet-coldplates-step-in-to-cool-extreme-hotspots

## Business, briefly

**Spending forecasts rose as technology shares fell.**

The Financial Times reports a $1.2 trillion capital-spending forecast for five companies in 2027. Bloomberg and Semafor offered different explanations for a third day of US stock declines. Neither available summary establishes AI’s share of the move.

Sources: https://www.ft.com/content/ff4d3c82-e08a-4ffb-958d-26a6047f9a55, https://www.bloomberg.com/news/articles/2026-12-30/us-futures-steady-after-two-days-of-losses-spurred-death-cross, https://www.semafor.com/article/12/30/2026/fed-signals-more-rate-hikes
