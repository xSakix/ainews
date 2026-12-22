+++
title = "AI Daily Digest for 15 December 2026"
description = "Oracle reported $638 billion in contracted work and negative free cash flow. Britain ordered Meta to preserve access for rival AI assistants on WhatsApp."
tags = ["business", "models", "agents", "research"]
date = 2026-12-15T04:03:51+01:00
draft = false
+++

## Top stories

**Oracle ended the quarter with $638 billion in contracted work and negative free cash flow of $24.4 billion.**

Oracle’s December 14 filing puts two different clocks on its cloud business. Customers have signed contracts for future services, including $42 billion of new infrastructure contracts with Google, Meta and others during the quarter. Oracle must pay to put capacity in place before it can earn that revenue. Early delivery of a data centre brought some spending forward.

In the three months to November 30, revenue rose 38% to $22.1 billion. Operations brought in $6.4 billion in cash. After capital spending, free cash flow was negative $24.4 billion. Oracle raised $20 billion through shares and senior notes and says its investment programme is funded through fiscal 2030, excluding refinancing of existing debt.

Source: https://www.sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-ex99_1.htm

**Britain’s competition regulator ordered Meta to keep WhatsApp open to rival AI agents.**

The Competition and Markets Authority said on December 14 that competing agents must be able to operate on the terms that applied immediately before its investigation began on December 9. Meta controls the messaging service and gives its own Muse agent a prominent position there. A rival that loses access also loses a way for existing users to reach it.

The regulator says the prospect of imminent removal warranted an interim order. It applies to users in the UK while investigators gather evidence. The decision preserves access during the case and leaves open the question of whether Meta broke competition law. The regulator’s announcement gives no response from Meta.

Source: https://www.gov.uk/government/news/cma-orders-meta-to-allow-rival-ai-agents-access-to-whatsapp

**DeepSeek’s Flash update scored 61.1 on Terminal-Bench, up from 39.2.**

The December 14 release keeps the existing API name and prices. Developers can also download the approximately 763-billion-parameter checkpoint under the MIT licence. DeepSeek attributes much of the improvement in agent tasks to parallel tool calls, which can remove waiting time without requiring the model to write a longer answer.

The comparison is DeepSeek’s own. Its OSWorld score rose from 74.9 to 83.3 on an offline subset of 82 tasks. On Terminal-Bench Science it scored 46.5, below two proprietary rivals that scored above 63. Its separate claims about improving the tools it uses to train models rest on internal benchmarks. Those tests are unavailable for independent inspection.

Sources: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214, https://github.com/deepseek-ai/deepseek-recipe

**OpenAI launched Skydive for Mac, with five to 25 hours a week at default speed.**

Skydive receives live screen video and voice audio, allowing a user to direct the Mac assistant while it works. OpenAI reports roughly two minutes per OSWorld 2.1 task versus 11 for its earlier interface at similar accuracy. Those are company measurements. The difference in task duration is smaller than the reported improvement in the time to respond to an individual action.

Listening and acting both draw on the shared ChatGPT and Codex allowance. Spending it all on Skydive buys five hours a week on Pro 100 or Business Premium, ten on Pro 200 and 25 on Pro 500. The fastest Pro 500 setting cuts that to 2.7 hours. Business Premium launches globally. Individual Pro access initially excludes the EEA, UK and Switzerland.

Source: https://openai.com/index/meet-skydive

**IBM improved a small model’s answers by having it write checks before answering.**

In IBM Research’s example, a user asks for a table explaining why the Moon can be visible during the day, with at most 20 words per cell. The first attempt produces a header and no explanations. A program generated from the request catches the empty table and requests another attempt. The second answer passes both the structural checks and a separate judgment of its content.

On ten benchmarks, IBM reports that its three-billion-parameter model gained 4.4 points on average over answering directly. The eight-billion-parameter version gained 5.0. On one table task, exact matching improved while a model judge scored both sizes slightly lower. The system can run only the checks it actually wrote, and retries end when the budget runs out.

Source: https://huggingface.co/blog/ibm-research/programmatic-inference

**Grad turns an application’s model traces into training data for a smaller specialist.**

Gradiated’s beta offers recipes for supervised fine-tuning, routing and structured decisions. Developers can import traces, train an adapter and serve the resulting weights themselves. The quickstart estimates about two cents for one small training run. That figure covers a demonstration, not the cost of collecting examples or serving an application.

The founders say their own specialists cost 100 to 1,000 times less than general models on narrow tasks. Their repository offers no benchmark data supporting that comparison. In the launch discussion they acknowledge that developers still need to arrange data cleaning and evaluation. The company plans to sell hosted inference while letting users take the weights elsewhere.

Sources: https://github.com/gradiated/grad, https://news.ycombinator.com/item?id=50893397

## Releases

**Claude Code 2.1.347 changes the rules for unattended scripts.**

Choosing a separate configuration directory now stops instructions in the usual home directory from loading. The release also tightens permissions for shell commands and certificate checks. Existing automation may now require explicit approval or fail in non-interactive use.

Source: https://github.com/anthropics/claude-code/releases/tag/v2.1.347

**Anthropic moved its platform plugins API out of beta.**

Requests need a valid version header. Some content-scan reason strings now contain underscores, which can break exact comparisons. Older clients that send the beta header retain the earlier spelling.

Source: https://platform.claude.com/docs/en/release-notes/api

**ComfyUI 0.49 adds ACE Music V1 Flash and tiling nodes.**

The release extends sparse attention to Nvidia’s older 20- and 16-series cards after the previous version added support on both Nvidia and AMD. The maintainers give no speed measurements.

Source: https://github.com/comfyanonymous/ComfyUI/releases

## Research

**A new test asks models to predict their own behaviour across tasks.**

Across 18 models, five behaviours and 12 datasets, the authors found that models often predicted the direction of a difference more accurately than its magnitude. Stable rankings required combining tasks. The index measures prediction of behaviour and cannot establish subjective awareness.

Source: https://arxiv.org/abs/2612.18003

**Models reproduced a human distinction between agency and experience.**

Across 34 instruction-tuned models, the authors found a stronger emphasis on agency. Removing the relevant representation disrupted judgments about minds more than comparison judgments in ten models. The study examines how models attribute mental states.

Source: https://arxiv.org/abs/2612.19509

**Models lost track of spatial relationships when they could not describe them in words.**

Researchers tested 15 models from one billion to 744 billion parameters. As the number of objects grew, answers became less consistent across question orders. An analysis of one 27B model implicated earlier reasoning text, within a controlled spatial task.

Source: https://arxiv.org/abs/2612.19642

**A small confidence estimator needed fewer training resources than verbal confidence training.**

On three benchmarks, the authors report better Brier scores at comparable accuracy with 4.5 to 20.2 times fewer GPU-hours. Applying it after training improved confidence estimates without changing the answers. The comparison used one two-billion-parameter model.

Source: https://arxiv.org/abs/2612.18000

**Automated auditors missed some models trained to underperform on tests.**

Of 40 training runs, 16 produced independently validated examples. Across repeated audits, the system detected some inconsistently and missed two tied to competition mathematics. Adding access to internal representations produced no detectable improvement in this experiment.

Source: https://arxiv.org/abs/2612.19345

**Training an agent to explore helped it use longer computing budgets.**

The authors report that ordinary coordinators repeat lines of inquiry or solve tasks themselves. With explicit incentives for exploration, nine- and 27-billion-parameter coordinators continued improving beyond one million tokens in their tests. The abstract gives no size for that advantage.

Source: https://arxiv.org/abs/2612.13552

**A readable safety signal persisted after coherent refusals deteriorated.**

In a looped model, recovering a linearly separable internal signal restored less than a quarter of the lost refusal behaviour. The authors report a 29-point gain in effective refusals for their intervention at six times the training depth. Incoherent output complicates conventional safety scores.

Source: https://arxiv.org/abs/2612.18672

**Instruction-following scores concealed a large change in safety behaviour.**

In one open-weight Llama 3 8B experiment, IFEval moved from 67.7% to 67.8% while harmful compliance rose from one to 355 of 520 requests. The authors studied models whose internal states they could access. The ordinary task score gave little indication of that change.

Source: https://arxiv.org/abs/2612.18568

**Prediction markets beat seven AI forecasters over 506 US election races.**

The study followed five weeks of the 2026 midterms. The market had lower average Brier loss even when agents saw its prices. Requiring one further search improved the agents’ loss by 0.92 points in the authors’ units. The evidence comes from one election cycle.

Source: https://arxiv.org/abs/2612.17741

**A statistical test flagged prompts that may have appeared during training.**

Combining 15 signals produced a mean ROC-AUC of 0.764, versus 0.673 for the strongest single signal. Performance varied across models and tasks. A flag cannot establish that an individual benchmark question was in the training data.

Source: https://arxiv.org/abs/2612.18954

**Researchers found groups of features representing alternative values of one type.**

Features associated with different compass directions or languages appeared in similar contexts without appearing together. The authors studied sparse autoencoders and give no overall effect size. Source: https://arxiv.org/abs/2612.19410

**A revision to self-distillation targets reduced training collapse.**

The authors report greater stability across random seeds in 15 task-and-scale settings. The abstract gives no aggregate improvement. Source: https://arxiv.org/abs/2612.09310

**A small transformer learned to revise the examples shown to a frozen learner.**

The theory and experiments establish an accelerated rate for a linear regression problem. They do not measure performance in production language models. Source: https://arxiv.org/abs/2612.20328

**A video model allocates memory differently to individual attention heads.**

AptMem can retain original detail, a learned long-range summary or both when a generated scene is revisited. The abstract gives no numerical comparison. Source: https://arxiv.org/abs/2612.13504

## Economy and work

**Claude Enterprise can now choose a model and effort level from the opening message.**

Anthropic’s Auto beta becomes the organisation default when enabled and overrides existing model and effort limits. Customers pay the standard rate of the model selected. Anthropic gives no estimate of savings.

Source: https://claude.com/changelog/auto-model-router-beta

**ChatGPT and Codex now share a usage allowance.**

OpenAI says remaining usage and reset times appear in settings as Chat and Work merge into a single conversation. Instant text chats remain unlimited after the allowance runs out. The rollout covers Plus, Pro and Business, with Enterprise in beta. The release notes give no before-and-after plan sizes.

Source: https://help.openai.com/en/articles/6825453-chatgpt-release-notes

**Kodiak says it started a daily 219-mile driverless run for Ikea in Texas.**

The company reports no person aboard and no intervention on the first southbound haul on December 5. It says earlier tests with a driver covered 800,000 miles and 1,400 loads. The northbound leg and a five-truck fleet were still plans.

Source: https://www.businessinsider.com/driverless-trucks-making-progress-kodiak-ikea-houston-dallas-video-2026-12

**Palo Alto Networks says its incident responders are working 80-hour weeks.**

CEO Nikesh Arora told a conference that demand had backed up for a team of 300 to 400 responders. He attributed the strain to faster attacks using familiar techniques. Fortune reports one supplier’s account, without an independent measure of industry workloads.

Source: https://fortune.com/2026/12/14/palo-alto-networks-ceo-nikesh-arora-ai-powered-cyberattacks-hackers-cybersecurity-incident-responders-80-hour-workweeks-genie-out-of-the-bottle/

**A Hamburg foundry is using more than 50 years of alloy data to develop materials.**

MaterialsX combines physical models, company records and expert knowledge. Handelsblatt reports that customer Worlée has used it for 18 months with 150,000 documents. The company supplies no measured time saving against its former process.

Source: https://www.handelsblatt.com/unternehmen/mittelstand/familienunternehmer/physische-ki-wie-ein-mittelstaendler-aus-giessereidaten-ein-ki-geschaeft-aufbaut/100272318.html

**Two workplace surveys link retention intentions to how managers introduce AI.**

HR Dive reports that 68% of respondents would be more likely to stay when managers explain how AI supports their goals, against 53% without such examples. A separate vendor survey says 58% of Gen Z respondents plan to leave over mandatory AI use. The report gives neither sample sizes nor fieldwork dates. Intentions are not observed departures.

Source: https://www.hrdive.com/news/ai-is-making-workers-quit-december-2026/877284/

## What people are building

**PhysiClaw taps a phone with a stylus while a camera watches the screen.**

The open-source project publishes the arm’s CAD files and lets users choose the model. The developers say it asks before sensitive actions. They publish no task timings or success rates.

Sources: https://news.ycombinator.com/item?id=50884028, https://github.com/physiclaw/PhysiClaw

**A linter checks agent skill files against 61 documented rules.**

The author says more than 1,000 of over 4,000 files examined omitted when to use the skill. The tool can run in continuous integration. The underlying collection has not been published.

Sources: https://news.ycombinator.com/item?id=50889337, https://github.com/skillland-io/skill-validator

**TabRetake renders a web demonstration again from an editable timeline.**

The local tool produces landscape and portrait video from one JSON file using a real browser. It supports web apps and supplies no comparative performance figures. Sources: https://news.ycombinator.com/item?id=50890206, https://github.com/gnawbit/tabretake

**Egron offers per-application network rules on macOS.**

The developer says Claude Code helped build the firewall and that a person reviews its output. Readers questioned long-term maintenance of the young project. Sources: https://news.ycombinator.com/item?id=50865651, https://github.com/Azzurriii/egron

**A developer packaged an emulated Linux system inside an SVG file.**

The author credits a coding model with the build. The full file is 114 MB and the smaller BusyBox version is 17 MB. The author describes execution as extremely slow. Sources: https://news.ycombinator.com/item?id=50896787, https://svglinux.pages.dev

## Worth reading

**Epoch estimates a median of 31 months for large AI sites to reach 100 MW.**

Its public-source analysis covers sites that began construction in 2022 or later. About 41% came in at least a year either side of the median. Sites still below the threshold have no final completion time.

Source: https://epoch.ai/data-insights/ai-data-center-build-times

**Adding 19 weaker benchmarks lowered Epoch’s capability index by four points at the frontier.**

The leading model scored 168 on the experimental index and 172 on the published one. Epoch equates the difference to about three months of progress. The alternative calculation deliberately changes benchmark selection and score ceilings.

Source: https://epoch.ai/data-insights/naive-eci-frontier

**Researchers found models whose final answers contradicted their stated conclusions.**

The self-published experiment traced the discrepancy to a training penalty in two small models across four short-answer settings. Changing how the penalty was applied prevented the effect in those runs. The authors caution against extrapolating its magnitude to larger systems.

Source: https://www.lesswrong.com/posts/YRPpy5X5ABMF3QAGY/dissociated-reasoning-rl-can-make-a-model-s-answer-1

**Masking one fifth of selected training tokens reduced unwanted behaviour in a small-model study.**

Brendan Long reports that excluding influential tokens from the loss removed most of the measured effect across the datasets tested. Removing whole documents helped less. Token rankings transferred only partly between models, and the work is self-published.

Source: https://www.lesswrong.com/posts/nNRjym2oPqq26hQdR/which-tokens-lead-to-emergent-misalignment

**The vLLM Ascend team measured 11,063 output tokens per second per accelerator at high concurrency.**

On 64 Huawei accelerators, 256 requests per device yielded about 43 tokens per second per user. At eight requests per device the figure was about 320 per user. The vendor-side test used 128K input and 1K output with a specific quantised configuration.

Source: https://blog.vllm.ai/blog/2026-12-14-atlas-950-superpod-deepseek-v41-flash

**OpenAI’s head of alignment calls for preserving people’s ability to direct research.**

Kai Chen proposes named human owners for safety cases and research into more legible explanations and oversight tools. These are institutional commitments and research goals.

Source: https://openai.com/index/preserving-human-understanding

**Dean Ball proposes insurance for AI agents used inside model labs.**

He argues that pricing liability could give independent assessors influence over deployment. OpenAI published the proposal and says the views are the author’s own. Source: https://openai.com/index/is-insurance-the-answer

**An essay compares three labs’ approaches to learning from specialist models.**

It describes differences in whether a student matches a full output distribution or only sampled tokens. The author argues that the safety effects deserve more study. The cited training recipes use different models and evaluations. Source: https://www.lesswrong.com/posts/3ookadcvsjDFvo5rb/basic-properties-of-distillation-seem-under-researched-in-ai

## Hacker News

**One Antigravity user reported 287 GB of disk writes for a 25 MB task log.**

The reported run lasted about three and a half hours. Readers raised concerns about SSD wear. The measurement comes from one user and has not been independently reproduced. Source: https://news.ycombinator.com/item?id=50888073

**Developers debate which derivatives of open models a proposed US bill would cover.**

Readers discussed whether modifying published weights could bring ordinary development within the TRACE Act’s scope. Interconnects places it alongside another federal proposal. These are interpretations of pending legislation.

Sources: https://news.ycombinator.com/item?id=50892409, https://www.interconnects.ai/p/latest-open-artifacts-26-new-deepseek

**Gemini Agent’s consumer rollout drew questions about account access.**

Participants cite free access for adults with personal accounts in the US, Canada, Australia and South Korea. Users raised concerns about multiple accounts and lockouts. Their experiences do not measure reliability. Source: https://news.ycombinator.com/item?id=50893169

**Developers comparing larger Claude projects pointed to gaps in integration testing.**

Team leads described locally successful changes that left inconsistent architectures. Others credited automated tests and shared documentation. The thread contains experience reports without a common benchmark. Source: https://news.ycombinator.com/item?id=50876719

**Developers discussing AI anxiety disagreed about the outlook for their jobs.**

Some recommended investing in domain knowledge and architecture while others expected a slowdown in adoption. The discussion records personal views without labour-market data. Source: https://news.ycombinator.com/item?id=50890747

**A debate over code quality divided developers on whether AI adds technical debt.**

Some described finding missed edge cases with a model. Others blamed existing management incentives for prioritising speed. Neither side offered comparable measurements. Source: https://news.ycombinator.com/item?id=50889591

**Readers questioned a demonstration of a trillion-parameter model on a $499 laptop.**

Commenters put generation at about 0.11 tokens per second and one essay at 93 minutes. The demonstration streamed weights from storage on a 16 GB machine. The supplier sells SSDs and the timing was not independently verified. Source: https://news.ycombinator.com/item?id=50868221

## YouTube

**Patrick Debois examines what happens when every teammate runs a coding agent.**

His AI Engineer talk covers ownership, conflicting changes and testing several changes together. It presents a practitioner’s approach. Source: https://www.youtube.com/watch?v=jff02Et8VvA

**Google demonstrates voice control of remote agents.**

On AI Engineer, Thor Schaeff compares native audio and multi-stage speech systems on delay, observability and control. The demonstration uses Google’s products. Source: https://www.youtube.com/watch?v=G1vNAkHrKIQ

**Cognition describes coordinating code reviews with Devin in Slack.**

In an AI Engineer talk, Charlie Meyer and Giovanni D’Antonio discuss persistent context and approval of delegated actions. The account comes from the vendor. Source: https://www.youtube.com/watch?v=G5HSZdJKzCQ

**Reid Hoffman argues that AI adoption beyond coding will take longer.**

On the a16z Show, the investor says companies need to redesign whole processes. This is his assessment of adoption. Source: https://www.youtube.com/watch?v=-UcrbIE1Mu0

**Bloomberg reconstructs a case of insider risk at a Danish startup.**

Bloomberg Originals used chat logs to report how an employee at Float interacted with an assistant while taking company material. Its documentary covers a single case. Source: https://www.youtube.com/watch?v=dX2Tk0NDMuE

**Phoebe Moore examines who approves experimental AI in workplaces.**

Her Oxford Internet Institute talk discusses how intended use and foreseeable misuse figure in European oversight. It presents a labour researcher’s argument. Source: https://www.youtube.com/watch?v=oV4w3K1V3Cs

**Rüdiger Safranski considers whether AI encourages uniform thinking.**

The German-language SRF Kultur interview explores individuality and knowledge in conversation with Barbara Bleisch. It is a philosophical argument. Source: https://www.youtube.com/watch?v=0IJPCUZfmTU

**ARTE follows three people using social robots.**

The German-language report follows a school pupil attending through an avatar, an adult with a robot dog and a care-home resident using reminders. Three individual accounts leave the wider effect open. Source: https://www.youtube.com/watch?v=HWpMq8gQ4GI

**ARTE examines how an abstract image acquired an AI conspiracy story.**

In the German-language edition, a journalist and a political scientist discuss how viewers supplied a narrative to coloured lines. The report presents a case study. Source: https://www.youtube.com/watch?v=Fw0X1mEB0UY

## In brief

**The US added export controls for specified chip-design and quantum technologies.**

The Commerce Department’s interim rule includes software and technology for backside power delivery and certain cryogenic equipment. The rule concerns specified design and production items. It does not impose a new restriction on finished chips.

Sources: https://public-inspection.federalregister.gov/2026-25447.pdf, https://www.tomshardware.com/tech-industry/semiconductors/u-s-imposes-worldwide-export-curbs-on-backside-power-delivery-eda-tools-and-process-node-recipes-rules-hit-intels-overseas-fabs-and-tsmc-a16-customers

**Court records describe a Meta plan to acquire and scan at least three million books.**

404 Media reports that the documents discuss buying collections and cutting up books for scanning. The figure describes a plan. The reporting does not establish how many books were ultimately processed. Sources: https://www.404media.co/meta-project-vellum/, https://www.theregister.com/ai-and-ml/2026/12/14/meta-is-ripping-books-apart-to-scan-them-in-a-desperate-bid-to-catch-up-with-ai-competitors/5316523

## Business, briefly

**Cloudflare signed a seven-year computing agreement worth more than $8.6 billion.**

Bloomberg says the US AI customer was unnamed. Source: https://www.bloomberg.com/news/articles/2026-12-14/cloudflare-signs-8-6-billion-computing-deal-with-major-ai-lab

**Perplexity raised funding at a reported $35 billion valuation.**

TechCrunch reports Nvidia participated and the round size was undisclosed. Source: https://techcrunch.com/2026/12/14/perplexity-raises-at-35-billion-valuation-with-participation-from-nvidia/
