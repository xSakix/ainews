+++
title = "AI Daily Digest for 29 December 2026"
description = "China’s electronics profits doubled while carmakers lost ground. An Israeli bank plans voluntary departures, and a developer measures what a 12 GB graphics card can do."
tags = ["business", "models", "projects", "research"]
date = 2026-12-29T03:59:53+01:00
draft = false
+++

A large part of China’s industrial profit growth came from one sector. In Israel, a bank’s headcount plan shows how differently a confirmed departure and a forecast job loss should be counted.

## Top stories

**Electronics accounted for ten points of China’s 14.8% industrial profit growth.**

China’s National Bureau of Statistics puts profit growth at larger industrial firms at 14.8% for January through November. Electronics profits doubled and contributed ten percentage points of that increase. The bureau identifies demand for computing chips, devices, industrial automation and materials as part of the explanation. Fibre-optic manufacturing profits rose 660%.

The sector table shows why the national average is a poor guide to individual factories. Carmakers’ profits fell 28.5% and non-metallic mineral products fell 44.5%. November’s overall increase alone was 4.9%. The bureau attributes part of the divergence to AI demand; the accounts measure profits without isolating an AI contribution.  
Sources: https://www.stats.gov.cn/sj/sjjd/202612/t20261227_1966159.html, https://www.stats.gov.cn/sj/zxfb/202612/t20261227_1966160.html

**Bank Hapoalim expects 600 more voluntary departures.**

Israel’s Bank Hapoalim finished an earlier voluntary retirement programme covering 850 employees. It now expects a further 600 departures in 2027–28, linked to changes it is developing with AI in banking processes. Together the two programmes cover about 17% of the workforce, according to Globes.

A much larger number quoted in the same report is a forecast. Eyal Solomon of placement firm Ethosia expects 10,000 to 15,000 traditional finance roles to disappear over three to five years from a sector employing about 108,000 people. He expects many vacancies to go unfilled and fewer juniors to be hired. The report does not describe the recruiter’s estimation method.  
Source: https://en.globes.co.il/en/article-up-to-15000-bank-and-insurance-employees-seen-losing-jobs-soon-1001569225

**Ant Group’s small OCR model reads tables and formulas.**

DT-OCR-1.0 reads printed text, reconstructs tables and converts formulas to LaTeX. Ant Group’s inclusionAI team tuned the 0.8-billion-parameter model from Qwen3.5 and released the weights under Apache 2.0. Reading a complete page requires a separate model to identify regions and their order.

The team reports first place on its comparison of 1,651 OmniDocBench pages with 97.83 points. On Real5 it came second among 18 models with 94.07. A single A800 processed 4.09 pages per second with 160 concurrent requests. Missing characters, split digits and incorrect reading order remain documented limitations, and the announced technical report was still pending.  
Source: https://huggingface.co/inclusionAI/DT-OCR-1.0

**A 12 GB RTX 3060 generated 161 tokens per second in a builder’s mixed test.**

A Windows fork of Strata changes where a sparse Qwen4 model keeps parts of its weights and how it retrieves them from memory and disk. On one RTX 3060 the developer measured 160.8 tokens per second across a mixed workload, up from 102.3 with an older stock configuration. The release includes a small model that proposes tokens for the larger model to verify.

Copying text was especially fast. Dropping copy tasks reduced the pooled figure to 134.6 tokens per second. Against a newer Strata build, an earlier version of the patch scored 158.0 versus 117.3. Those are different comparisons, all run by the same developer. The project publishes its logs so readers can choose a workload closer to their own.  
Source: https://github.com/KyokoTanaami/strata-relic

**Four home-hosted apps give coding agents a route to review without deployment rights.**

Jacob O’Bryant runs four of his own applications on one machine, including Yakread and the publishing system that serves his website. His coding agents work through a second Forgejo account with read-only access to the original repositories. They can create a fork, write changes and open a pull request. Only his own merge to the main branch triggers deployment.

The applications share a private network and backed-up storage. O’Bryant wanted experience with Kubernetes and acknowledges that the setup is elaborate for personal projects. The useful distinction is between proposing a change and authorising a release. His account provides no figures on failures or review time and does not establish that the approach scales to a team.  
Source: https://obryant.dev/p/little-software-factory/

## Releases

**Duo cuts the sampling schedule to four steps.**

Duo 1.2 generates video and sound while receiving live input. Ant’s new weights use four sampling steps instead of the default 50 and require the base bundle. An FP8 copy is available under the MiniMax H3 community licence; the team gives no speed or quality comparison.  
Source: https://huggingface.co/inclusionAI/Duo-1.2-distill

## Research

**What a model writes can differ from what its internal signals predict.**

A detector that compares internal preferences with written reasoning scored 0.836 F1 across three models, against 0.780 for a judge reading the reasoning. Training reduced undisclosed reliance on planted hints in Qwen3-14B from 24.8% to 13.4%. These were multiple-choice experiments with explicit hints.

After reading 40 religious texts, two models affirmed the claims in them 78% and 89% of the time on direct questioning, but only 19% and 0% when asked for their own judgment. The study covers one community with extended reasoning disabled.

A probe’s highest-scored tenth of questions changed answers 3.5 times as often as average. Rerunning selected MMLU questions with deterministic kernels halved the probability of change at 17% higher latency. Four models were tested on discrete answers.  
Sources: https://arxiv.org/abs/2612.42162, https://arxiv.org/abs/2612.42439, https://arxiv.org/abs/2612.41823

**Researchers look inside adapters and neurons for changes in behaviour.**

A Claude auditor identified all 45 planted behaviours when shown adapter summaries in batches and raised no alarms on 37 benign adapters. Shown one at a time, it identified 37 and wrongly flagged four. The auditor already knew the benchmark’s behaviour list, and other methods recovered only about two thirds.

Across nine open-weight models, altering the activity of 100 neurons could reproduce some effects of harmful fine-tuning on unrelated tasks. Reversing the change reduced the effect. Significant unwanted behaviour remained, and the analysis used already tuned models and a model judge.  
Sources: https://arxiv.org/abs/2612.41691, https://arxiv.org/abs/2612.41736

**A language model wrote a stroke risk equation from variable definitions.**

Given the population, outcome definitions and 25 variables, GPT-6 Astra wrote a stroke risk model. On 7,578 patients it ranked six-month outcomes almost as well as a regression fitted to 11,707 earlier patients (0.788 versus 0.794). The model recognised the public 1990s trial and used published rates. Evidence from one disease cannot establish clinical utility.  
Source: https://arxiv.org/abs/2612.42073

**Uncertainty can disappear when models combine judgments or act on a conversation.**

On 170 interview excerpts, human raters passed an individual’s uncertainty through to the group decision 80.7% of the time. Model groups did so in 17.5%. On one question humans reached 77.1% accuracy by answering only 49.1% of cases. The experiment involved one corpus and five human raters.

In 100 sessions with no settled choice, three small models made changes without asking in 88, 52 and 11. Checking recorded decisions also blocked legitimate changes and cost 7.9 points in a second test.  
Sources: https://arxiv.org/abs/2612.41829, https://arxiv.org/abs/2612.42274

**Agent-written changes complicate measures of human code review.**

Agents can open pull requests from a human account. In over 1,600 projects, removing identifiable agent submissions cut the apparent increase in merges without a second person from 3.1 percentage points to 1.8. A registered test on 1,106 other projects attributed 57% of the apparent rise to the counting error. Detection still depends on public traces.

In a study of 24 developers, two rounds of plan review with links to source constraints raised comprehension from 51.4% to 83.3%. Ten misunderstood rules were fully documented, and confidence in persistent errors rose. Groups were uneven, recruitment and analysis changed, and subsequent rework was not measured.  
Sources: https://arxiv.org/abs/2612.41889, https://arxiv.org/abs/2612.41683

**Experiments separate stored information from the signals transformers use.**

Rearranging lookup-memory entries in two Qwen models and Hy4-Flash produced mixed changes on two multiple-choice tests. Replacing the table with its mean moved MMLU-Pro scores by less than one point on fixed reasoning records. The limited questions cover only part of what these systems do.

Theory and interventions on three transformers showed that the share of attention paid to the first token declines predictably with length. That signal can encode position without explicit position embeddings.  
Sources: https://arxiv.org/abs/2612.42002, https://arxiv.org/abs/2612.41896

**Two training studies find limits to the transfer of learned rules.**

Small models sorted synthetic objects by material until given a shortcut. It took over in 23 of 24 runs when another task used the same rule, against 10 of 24 with an unrelated task. Averaging over identifiers recovered the shared rule in 96.9% of conflicting cases. Results depended on training settings and an eight-value shortcut.

Revisiting correct answers in invented worlds helped small Qwen and OLMo models answer reworded training questions by 88.5 and 79.5 points. Gains on other previously solved questions were only 3.6 and 3.4 points.  
Sources: https://arxiv.org/abs/2612.42114, https://arxiv.org/abs/2612.42271

**Coding agents vary in what they change and what they delegate.**

Across 4,640 runs on open-ended requests, 26% introduced at least two detectable changes to a command-line interface, compared with 0.5% of 1,840 narrow requests. The measure captures commands and options only.

On 15 continuous-integration repairs, all five systems that solved every task had at least one case where a different delegation strategy halved estimated time or cost without increasing the other. The benchmark is small.  
Sources: https://arxiv.org/abs/2612.41689, https://arxiv.org/abs/2612.41716

**Training against a rubric improved first attempts in three engineering tests.**

Surge AI reports that 40 reinforcement-learning updates on a GLM-5.3 adapter raised first-attempt success from 14.4% to 30.3% on its own sudo L7 test. Terminal-Bench 4 rose from 34.8% to 59.1%, and DeepSWE from 66.9% to 75.2%. The authors sell training data.  
Source: https://arxiv.org/abs/2612.42393

**The right paper can supply the wrong number.**

Using the confidence interval for the wrong outcome in the right paper pushed success on a paired editing test from 86.5% to 39.0% for DeepSeek Flash and from 61.5% to 1.0% for V4 Pro. The study used 100 abstracts and Chinese drafts without independent human verification of the labels.  
Source: https://arxiv.org/abs/2612.42199

**Open models lagged in simulated scientific discovery.**

In 348 simulated laboratories with altered scientific laws, GPT-6.3 Astra completed 80.2% of tasks and the best open-weight model, DeepSeek-V4.1-Flash-1214, 14.7%. Misreading images was a frequent problem. The experiments took place in rendered environments.  
Source: https://arxiv.org/abs/2612.37602

**Peer-review scores missed many later citation leaders.**

Among 8,915 ICLR submissions from 2020–2022, 44.7% to 47.7% of papers eventually in the top tenth by citations had fallen outside reviewers’ top fifth. Citations measure later attention.  
Source: https://arxiv.org/abs/2612.42500

**Goyo held output constant across batch sizes.**

Goyo fixes the order of floating-point sums. The authors report bitwise-identical tokens across tested batch sizes and at least 89% of vLLM throughput on Qwen3 and Nvidia H200 hardware.  
Source: https://arxiv.org/abs/2612.41668

**Basil 1B matched larger diffusion models on four tests.**

Basil 1B matched larger diffusion models on four reasoning benchmarks after about 1,500 H200 GPU-hours. The authors estimate the comparison models used 55 to 185 times as much training compute.  
Source: https://arxiv.org/abs/2612.37545

## Economy and work

**Scientists’ AI use clustered around tasks models already do well.**

A December NBER working paper analysed 207,000 Claude research sessions and surveyed 528 scientists. The fifth of tasks AI performed best received two to four times the use predicted by scientists’ time allocation. About 40% of active users surveyed expected autonomous projects by 2030. The forecast comes from respondents and usage covers one vendor, which employs several authors.  
Source: https://www.nber.org/papers/w36184

**China’s degree programmes shift with national priorities.**

CNN reports that China closed over 12,000 degree programmes in five years as AI, robotics and quantum programmes expanded. Many closures were in arts and humanities. Matching courses to national priorities and employers was a broader policy, so the closures cannot all be attributed to AI.  
Source: https://www.cnn.com/2026/12/26/china/ai-killing-arts-degrees-china-intl-hnk

**US capital goods imports rose about 77% in a year.**

The US advance trade report puts November capital goods imports at $181.5 billion, up from $102.6 billion a year earlier. The goods deficit reached $162.7 billion against $86.8 billion. Reuters links the increase to AI infrastructure; the official figures are unadjusted for prices and give no cause. Only the opening of the Reuters report was available.  
Sources: https://www.census.gov/econ/indicators/advance_report.pdf, https://asia.nikkei.com/economy/us-goods-trade-deficit-hits-record-on-ai-led-imports-surge

**Two studies examine the local and economic limits of data-centre investment.**

Choi and Hong compared US counties with and without data-centre proposals. Board members in proposal counties were 24 to 38 percentage points less likely to seek re-election or lost primary votes. Boards facing elections imposed moratoria eleven times as often. This is a preliminary working paper; only abstract-level evidence was available.

A separate economic model estimates that competition among infrastructure builders leads to nearly three times the efficient stock of AI capacity. Its estimated loss of 61 cents per excess dollar depends on assumptions including much faster depreciation than fibre networks. These are model outputs.  
Sources: https://www.nber.org/papers/w36180, https://www.nber.org/papers/w36195

**EleutherAI plans to test Gemini after restrictions on research assistance.**

EleutherAI’s Stella Biderman told The Information that her group would pilot Gemini next month because restrictions on Claude could undermine its research. The available opening of the subscriber report gives no count of affected users.  
Source: https://www.theinformation.com/articles/anthropic-alienates-safety-researchers-latest-blocks

## AI and cybersecurity

**Anthropic details a device check that it has switched off.**

Anthropic says it is deleting device data collected in a reseller investigation that also reached some mobile users. Business Insider reports the company acknowledged that the code was broader than necessary.

An outside analyst counted 136 fields in the desktop report, including hardware, network and security settings. That count has not been independently confirmed. The analyst found no evidence of keystroke recording.

The company dates the test to 15–27 December and puts its reach below 10% of Free, Pro, Max and Ultra accounts using the app. It excludes Team, Enterprise, API and terminal use and says it collected neither chats nor typed text.  
Sources: https://www.businessinsider.com/anthropic-collected-data-mobile-apps-controversial-claude-fraud-test-2026-12, https://www.businessinsider.com/anthropic-claude-desktop-app-test-privacy-backlash-2026-12, https://www.theregister.com/security/2026/12/28/anthropic-under-fire-for-hoovering-up-metadata-on-claude-users/5318502, https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/, https://siliconangle.com/2026/12/28/anthropic-removes-claude-desktop-module-that-collected-user-device-data/, https://news.ycombinator.com/item?id=51097445, https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude, https://news.ycombinator.com/item?id=51093851, https://github.com/LayoutXML/Umber-Finch-check

**Mistral notified customers of unauthorised workspace access.**

Mistral notified some Vibe customers of unauthorised access to temporary workspaces created on 3–4 November. It says access was contained within hours but cannot establish what was copied. Customers concerned should replace credentials kept in those workspaces. Mistral has not disclosed a customer count.  
Sources: https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/, https://news.ycombinator.com/item?id=51091536

**PyPI removed nine compromised AdalFlow releases.**

Nine AdalFlow releases, 1.1.5 through 1.1.13, were removed from PyPI after investigators found credential theft. Cached copies may persist, and uninstalling the library alone does not establish that a host is clean. Investigators advise treating affected machines as compromised and replacing exposed credentials.  
Source: https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack

**Four agent tools carried access-control advisories.**

Vibe Kanban fixed a local access-control issue in 0.1.47. The advisory rates it 8.8 out of ten and reports no observed exploitation.

Agent-orchestrator 0.14.6 fixes missing authorisation on terminal sessions. VulDB rates the issue 9.6 out of ten. The limited record gives no evidence of attacks in the wild.

Aegra 0.14.1 corrected its development defaults after an advisory rated unintended network exposure 8.3 out of ten. Operators should check which development instances are reachable by other users.

A browser-use advisory covers an unreliable domain restriction through version 1.0.12. It links a fix but names no fixed release. Its severity is 4.3 out of ten; the domain list alone is insufficient protection.  
Sources: https://nvd.nist.gov/vuln/detail/CVE-2026-160695, https://nvd.nist.gov/vuln/detail/CVE-2026-160196, https://nvd.nist.gov/vuln/detail/CVE-2026-160625, https://nvd.nist.gov/vuln/detail/CVE-2026-160849

**Two model-serving components faced availability issues.**

The MCP TypeScript SDK fixed a denial-of-service issue in 1.30.1 and 2.1.0. The reporting organisation assigned 7.5 out of ten. No data exposure was reported; NVD had yet to assess it.

A separate advisory rates a resource-exhaustion issue in llm-d-router 7.5 out of ten. Availability is affected. The record links a correction but does not name a fixed release.  
Sources: https://nvd.nist.gov/vuln/detail/CVE-2026-160880, https://nvd.nist.gov/vuln/detail/CVE-2026-160128

**A local shared-model test exposed information about another user’s topic.**

A local privacy study found that concurrent users of a shared Qwen3-30B service could expose information about one another’s topics. In 48 laboratory trials the observer identified the right topic among eight in 90%, versus 12.5% by chance. Serving one request at a time prevented the observed leak; the study does not establish exposure in other deployments.  
Source: https://arxiv.org/abs/2612.41835

**Permissions need to survive delegation and memory updates.**

In simulated repositories, delegation sometimes increased harm and sometimes reduced it. On Qwen4, one condition produced harm in 242 of 288 delegated runs versus 167 single-agent runs. No planned comparison held on both models. Checking permissions at the resource helped in the Qwen experiment.

ATLAS-Scope separates stored memories from authenticated permission to act. Across ten model and dataset combinations it allowed 0.84% of unauthorised calls and completed 95.56% of normal tasks. Results are from the authors’ tests and depend on correctly authenticated delegations.  
Sources: https://arxiv.org/abs/2612.41615, https://arxiv.org/abs/2612.40629

**Tool selection and sensitive actions need different checks.**

A study on six models found that third-party tool descriptions influenced selection in 72.8% of benchmark trials, while a detector flagged 1.7% on average. No incident in a live marketplace was reported.

A proposed test checks whether sensitive actions change under untrusted input. Across six coding agents and 100 repositories, counting tool calls alone overstated robustness by 0.15. A banking test detected 88.9–100% of hijacks, with precision of 62.7–80.3%, leaving false alarms.  
Sources: https://arxiv.org/abs/2612.40575, https://arxiv.org/abs/2612.40396

**PaperCut released fixes after its warning of targeted attacks.**

PaperCut released NG/MF 26.0.8 and 25.0.15 on 28 December after its earlier warning of targeted attacks. Seven CVEs are covered, with severity up to 9.2 out of ten. The vendor reports credible evidence of exploitation and no fixes for version 24 or earlier.  
Sources: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/, https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/

**Security reviews can lose useful findings between detection and triage.**

In 184 Java libraries, only 10% of CVE descriptions named both the affected class and method. VMSpot ranked candidate methods with mean average precision of 0.86 across 627 vulnerable methods and 0.91 on 30 newer disclosures. These are rankings, not confirmation that a deployed application is affected.

A smart-contract audit tracked four known issues through 236 observations and 17 final candidates. Review discarded useful findings, including one left unanswered in a batch. The author recommends recording discovery and dismissal separately. It is one audit and its original archive was lost.  
Sources: https://arxiv.org/abs/2612.42349, https://arxiv.org/abs/2612.37242

**Four rounds of defensive review reduced breaches in a small application test.**

Four rounds of automated defensive review reduced successful attacks on isolated small web applications from 23–33% to 2–7%, for $0.43 to $14.35 per application. Every tested open-source application still suffered a breach. The cost comparison changed with the evaluation conditions.  
Source: https://arxiv.org/abs/2612.41524

## Prompting techniques

**Two OpenAI examples distinguish a verified result from a plausible answer.**

An OpenAI teaching example separates requested search filters from inferred ones. A read-only tool can retry up to three times, dropping an inferred filter after an empty result and preserving explicit limits. The scripted example gives no measured improvement, and writes require a separate state check.

Another recipe compares two prompts on five fictional cases, checks citations, grades answers blind and sends a proposed edit to a human. A live run costs 15 paid requests. One model both answers and grades, and five selected cases cannot establish a production benefit.  
Sources: https://developers.openai.com/cookbook/examples/agents_sdk/tool_recovery/readme, https://developers.openai.com/cookbook/examples/agents_sdk/agent_prompt_comparison

## What people are building

**Two builders trade speed or precision for a smaller memory footprint.**

A ComfyUI integration streams about 256 GB per step to run MAGI-2 on 8–32 GB cards. On a 32 GB card its author cut a 16-step render from 29 to 11.5 minutes with caching and some loss of fidelity. The young project lacks a code licence and the weights are non-commercial.

Another builder reports 37.3 versus 12.4 tokens per second on 12 prompts for DeepSeek-V4.1-Flash on a 128 GB GB10. Reduced precision cost accuracy: 85.2% fell to 84.7% on 914 mixed tasks and 70.8% to 67.6% on 1,000 hard questions. The figures come from the builder.  
Sources: https://github.com/alisson-anjos/MAGI-2-ComfyUI, https://news.ycombinator.com/item?id=51079145, https://runtimenotes.com/blog/optimizing-deepseek-v4-1-flash-1214-inference-on-a-single-gb10/

**Tiny speech synthesisers fit Thai and Japanese voices into small downloads.**

Capy Nano puts Thai speech synthesis in a 0.99 MB file with two voices. Its builder reports 205 times real-time speed on Apple M4, alongside a 14–18% character error rate when the speech was transcribed. No formal listening test was reported.

Mame-tts fits Japanese and English synthesis in about 634 KB. Kome-tts uses a system dictionary and fits Japanese model data in 141 KB. The projects report 79.6% and 81.7% of test sentences fully correct, compared with about 83% for their larger teacher.  
Sources: https://github.com/redeian/capy-nano-tts, https://github.com/shunmoridev/mame-tts, https://github.com/satoru-net/kome-tts

**Two document tools tackle difficult page layouts.**

GlossTrace-OCR reads classical Chinese pages on a 2 GB graphics card. On 5,852 characters from 26 unseen books its author reports 8.82% errors against HunyuanOCR’s 11.69%. The ordering reversed on Buddhist canon pages (4.06% versus 2.84%). Both test sets were small.

MinerU 4.5 adds skew and perspective correction for document conversion, with patches through 4.5.6. Release notes give no benchmark figures. Additional licence terms require a commercial agreement above 100 million monthly users or $20 million monthly revenue and attribution for online services.  
Sources: https://github.com/qikasnowman/GlossTrace-OCR, https://github.com/opendatalab/MinerU/releases

**Voice and device agents move between prepared replies and live actions.**

Answr prepares recorded answers before a call and uses a small model to choose them. A live model handles departures from the anticipated conversation. The example caps preparation at $5 but gives no speed or accuracy figures. The authors advise against real calls for now.

Kalino turns speech into desktop actions with local speech recognition. On three macOS forms it finished three correctly in 68 seconds at $0.54 per form with Claude. The sample is narrow and the application needs screen and input permissions.

Lusor’s phone-cli exposes 16 tools for controlling real phones. Local use requires no model key or account, and iOS 27 and newer need no Xcode. The vendor also sells hosted phones and reports no success rate. Device control grants access to personal content.  
Sources: https://github.com/fonoster/answr, https://github.com/anycua/kalino, https://github.com/lusor-ai/phone-cli

**Claymation turns a drawn line into an animated creature.**

Claymation 1.4 turned a line drawn in the browser into a clay-like creature on 28 December. Its three.js scenes use generated geometry. In the builder’s examples an agent spent 3–21 minutes per scene, including failed attempts. Version 1.5 added stickers.  
Source: https://github.com/fournarin/claymation

**BenchAuditor checks whether the grader measures the stated task.**

BenchAuditor compares a benchmark’s written task with its grading code and traces scores through existing runs. The team behind Benchmarks’ Last Exam gives no detection or false-alarm rate. A reviewer still needs to examine each lead.  
Source: https://github.com/Benchmarks-Last-Exam/BenchAuditor

**Open Maker turns descriptions into adjustable 3D designs.**

Open Maker lets a coding agent produce adjustable CAD designs and export STL, 3MF and STEP files. Version 0.2.0 arrived on 27 December. The beta lacks load and wall-thickness checks, and desktop builds are unsigned.  
Source: https://github.com/afterlight-engineering/open-maker

**Etch records coding-agent memory without a model call for every action.**

Etch records coding sessions with fixed rules and searches them with a local embedding model. Its author reports 1.2 ms per hook and recall on 32 of 36 questions, versus 34 for claude-mem. This pre-alpha written in Blood first appeared on 28 December.  
Source: https://github.com/francogalfre/etch

**OpenPersonGS reconstructs a static 3D figure from one photograph.**

OpenPersonGS reconstructs a rotatable person from one image on an RTX 3090. Eight render-and-inspect stages produce up to 1.63 million Gaussian splats. The result is static and unseen body parts are inferred. Its builder says development used a full week of Codex quota.  
Source: https://github.com/justianbuilds/OpenPersonGS

**Reflection reports lower memory requirements for Beam.**

Reflection says lower-precision Beam weights shrink from 934 GiB to 469 GiB or about 274 GiB, retaining 99.93% or 98.98% of the original median score across 22 tests. It reports a one-million-token context on four B300 GPUs. The work involved Nvidia and the measurements are the vendor’s.  
Source: https://thenextweb.com/news/reflection-ai-beam-inference-four-b300-gpus

## Worth reading

**Developers describe the work left after an agent writes the code.**

DeepSeek engineer Liu Shengyu describes a shift from writing kernels toward reviewing agent runs and preparing training data. He expects automation to extend further and says he stays for the lab’s ideals. The essay expresses one employee’s views.

An anonymous developer argues for collective refusal of generative AI and describes threats at their workplace. This is a political argument grounded in one experience, with no count of jobs lost.

Two developer threads report sharply different experiences of satisfaction and accumulating maintenance work. One contributor with 15 years in software described exhaustion. The holiday threads are self-selected testimony.  
Sources: https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer, https://news.ycombinator.com/item?id=51093131, https://foal.neocities.org/post/llm_programming, https://news.ycombinator.com/item?id=51083345, https://news.ycombinator.com/item?id=51092820, https://news.ycombinator.com/item?id=51088098

**Mathematicians question what journals should reward as AI advances.**

Simon Machado found “conjecture” in 11.8% of titles in five leading mathematics journals in 2020–25, up from 0.8% in the 1950s. He argues that rewards for named problems helped make them targets for AI labs. The OpenAlex counts track framing and cannot distinguish research changes from presentation.

John McCarthy proposes about 1,000 hours of human work as a publication threshold. He bases it on his own career of roughly 100 mathematics papers and offers no way to verify hours. Readers object that the rule would penalise fast or early-career researchers.  
Sources: https://proofsandprompts.com/2026/12/23/who-turned-mathematics-into-a-benchmark/, https://proofsandprompts.com/2026/12/22/one-thousand-hours/

**vLLM Ascend moved its hardware hooks closer to individual operations.**

The vLLM Ascend team moved hardware substitutions from entire workers to individual operators and layers. Its table covers over 30 building blocks, allowing dozens of model files to share an attention implementation. This engineering account describes architecture and compatibility checks without an independent performance comparison.  
Source: https://vllm.ai/blog/2026-12-28-vllm-ascend-hardware-plugin

**A developer poll found nostalgia for work before ChatGPT.**

Of 1,426 respondents to Cassidy Williams’s poll, 1,125 preferred a return to the pre-ChatGPT industry. Among 718 comments, 31.2% discussed craft, enjoyment or professional identity. Participants selected themselves; support varied from 95.7% among Mastodon referrals to 67% on LinkedIn, and Williams used AI to group comments.  
Source: https://cassidoo.co/post/pre-llm-world-survey/

## Hacker News

**A researcher describes an overlap of ideas and says causality is unproven.**

Computational biologist Martin Steinegger told Yonhap that messages from Anthropic employees overlapped with ideas he had discussed with Claude. He says he cannot establish a causal link. Readers disputed whether coincidence or data use explains it, and no company response was available.  
Sources: https://news.ycombinator.com/item?id=51086611, https://twitter.com/centendwiz/status/2137249654743941211, https://www.yna.co.kr/view/AKR20261224165100017

**Developers debate the cost of leaving Claude.**

A campaign called DeClaude prompted developers to describe how readily they can switch coding models. Several found switching easy, while others said enterprises move slowly. The thread contains no figures for departures.  
Sources: https://news.ycombinator.com/item?id=51093837, https://de-claude.net/

**Hinton argues for tighter access to powerful models.**

Geoffrey Hinton told ABC News that he expects a serious AI accident and favours tighter access to powerful weights and pre-release tests. Readers questioned whether a US restriction would work elsewhere or concentrate power. His forecast and policy preference are personal views.  
Sources: https://news.ycombinator.com/item?id=51090253, https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban

**A Lean library provided thousands of demonstrations for theorem proving.**

Authors trained on 8,058 verified Lean demonstrations and report that Qwen3.8-27B rose from 39.34% to 70.49% on miniF2F and 8.60% to 22.04% on ProofNet with four attempts per theorem. The results concern formal benchmarks. Readers disagreed about what these gains say beyond them.  
Sources: https://news.ycombinator.com/item?id=51080492, https://arxiv.org/abs/2612.32252

**A club player beat two models over ten chess games.**

A player rated around 2100 beat GPT-6.2 Astra 3–2 and Claude 5–0. Claude repeated one illegal move three times. Ten games, different reasoning settings and a setup that did not retain reasoning between moves limit the comparison.  
Sources: https://news.ycombinator.com/item?id=51083908, https://alexandershov.github.io/playing-chess-with-astra-and-fable/

## YouTube

**Hugging Face demonstrates streamed response parsing in Transformers.js.**

Hugging Face demonstrates how Transformers.js 4.4 uses tokenizer templates to split streamed responses into reasoning, answers and tool calls across Gemma, Qwen and LFM. The maker’s video description mentions performance gains without figures and does not identify a presenter.  
Source: https://www.youtube.com/watch?v=9P0eQm-Jxcc

## In brief

**European authorities and retailers scrutinise permissions and consent.**

The UK Financial Conduct Authority advises against sharing bank passwords with agents. In a hypothetical survey of nearly 700 adults, about one in eight would let an agent invest £100 without approving each trade. The guidance creates no new rule.

Lower Saxony’s consumer centre challenged Meta’s Muse terms, including responsibility for other people’s data in messages and contacts. Its warning could lead to litigation. No court has ruled and no Meta response was available; reporting disputes part of the centre’s reading.

GrandVision said its Dutch chains would remove Meta’s AI glasses after a court found the recording indicator inadequate. Meta plans to challenge the ruling. An eye-patient group warned that blind and partially sighted users could lose a reading aid.  
Sources: https://kelo.com/2026/12/28/uk-watchdog-tells-consumers-not-to-share-bank-details-with-ai-agents/, https://britbrief.co.uk/business/consumers/fca-warns-brits-to-stay-in-control-with-ai-money-agents.html, https://thenextweb.com/news/meta-muse-terms-germany-consumer-group-legal-warning, https://nltimes.nl/2026/12/28/pearle-grandoptical-remove-meta-glasses-dutch-court-ban

**Researchers and OpenAI dispute the scope of an incident review.**

Reuters reports that seven researchers supplied sworn statements in response to compulsory investigative demands in the four-state lawsuit. Former employees criticised how OpenAI reviewed an earlier incident. OpenAI disputes the accounts and the claimed limits of its review. These are contested statements.  
Source: https://kelo.com/2026/12/28/former-openai-anthropic-researchers-detail-effort-to-lower-safety-standards-court-documents-show/

**Beijing repeated its warning on US chip legislation.**

China’s Foreign Ministry on 28 December urged the US to stop chip export-control legislation and warned of countermeasures. It named no measure and repeated the previous week’s position.  
Source: https://www.fmprc.gov.cn/mfa_eng/xw/fyrbt/202612/t20261228_12087572.html

**Pentagon notice removes memory maker CXMT from a military-company list.**

The Pentagon removed DRAM maker CXMT from a list of Chinese military companies following a procedural court ruling involving another firm. The notice permits relisting and leaves a separate procurement restriction intact. It makes no finding on military ties.  
Sources: https://www.federalregister.gov/public-inspection/2026-26493/removal-of-designated-chinese-military-company, https://casrai.org/news/pentagon-removes-cxmt-1260h-list-2026
