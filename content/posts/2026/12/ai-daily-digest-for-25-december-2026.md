+++
title = "AI Daily Digest for 25 December 2026"
description = "Two studies trace a decline in entry-level hiring. Tencent releases Hy4.1 flash weights, and an AMD graphics driver brings a language model to an unusual Raspberry Pi setup."
tags = ["business", "models", "research", "projects"]
date = 2026-12-25T04:05:15+01:00
draft = false
+++

## Top stories

**AI-polished profiles tell employers less about beginners.**

Researchers Arjun Ramani and Whitney Zhang linked hiring records from nearly 10,000 firms covering 12% of US employment. After edits classified as AI-written, LinkedIn profile text contributed 17.5% less information about a worker’s next wage. Where employers had few other ways to assess a beginner, they turned more often to referrals, recruiters, credentials and longer interviews.

One standard deviation more exposure to that loss of information went with 4.7% less hiring of people with under three years of experience by 2025, compared with 1.7% for experienced applicants. The authors estimate that the mechanism explains a fifth of the relative slowdown in entry-level hiring since 2023. That estimate depends on a model and comparisons across occupations. The paper has yet to undergo peer review.
Source: https://arxiv.org/abs/2612.38607

**Young workers were losing ground before ChatGPT.**

Leonardo Camacho Peláez compared people aged 20–24 with those aged 35–44 across 294 US occupations. In occupations with the highest measured AI use, the number of younger workers per older worker fell about a fifth from its 2014–19 level. Where the data showed no AI use, the ratio fell 6%.

Already in 2022 the ratio in exposed occupations was 15% below its earlier level. Subsequent widening is statistically uncertain. The preprint uses Anthropic usage data to classify occupations, excludes software developers from the long series and cannot distinguish AI’s effect from changes such as remote work.
Source: https://arxiv.org/abs/2612.39375

**Tencent releases Hy4.1 flash weights with a million-token window.**

Tencent’s multimodal model activates 12 billion of its 220 billion parameters per token. A lookup memory accounts for 64 billion. Tencent reports that the model completed 74.9% of OSWorld 2.1 computer-use tasks, up 6.8 percentage points from Hy4 flash at the same stated price.

In Tencent’s own knowledge tests the larger Hy4 still leads the new base model throughout. Operators selling model access need a separate licence above US$50 million in 12-month revenue or for products above 100 million monthly users.
Source: https://huggingface.co/tencent/Hy4.1-flash

**An AMD graphics card runs a language model under macOS on a Raspberry Pi.**

Jeff Geerling’s Windfall driver connects hardware Apple never sold together. With his patched llama.cpp, a Raspberry Pi 5 and an RX 580 generated 59 tokens a second from a quantised Llama 3.2 3B model after a 512-token prompt. Switching to an RX 6700 XT raised that to 107.4. An Ampere workstation with an RX 9070 XT reached 182.8.

These are the builder’s measurements on a small model. The Pi’s PCIe link becomes a constraint once the weights spill out of video memory. The setup also requires disabling System Integrity Protection. Apple offers no support and several applications and interface features still malfunction.
Sources: https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/, https://github.com/geerlingguy/windfall, https://news.ycombinator.com/item?id=51039008

**Voters told Epoch AI that chatbots influenced how they voted.**

In an online survey of 2,114 US adults conducted on 20–27 November, 11% sought midterm-election information from a chatbot, compared with 43% on social media and 33% through search engines. Across a broader set of election activities, 27% reported using AI.

Of the 497 voters who used AI, 51% said it probably or definitely changed how they voted. That can mean changing the candidate or the way of casting a ballot. Respondents recalled the election two to four weeks later and were not selected at random. The survey cannot establish how many votes changed hands.
Source: https://epoch.ai/publications/how-us-adults-used-ai-2026-midterms

## Releases

**Pleias counts fewer tokens across 38 languages.** Its Baguettotron 2.0 tokeniser covers all 24 official EU languages. In company tests the costliest language took 1.13 times as many tokens as the cheapest, versus 1.97 with Llama 3. Its training corpus shrank 5% against standard byte-pair encoding. The models are still pending.
Source: https://pleias.ai/blog/tokeniser

**Sage pools four tokens into one intermediate representation.** InternLM reports 231 tokens per second against 144 for Qwen3.5-9B-Base on one H200 at 256K context. That speed test exceeded the base model’s 8,192-token training window. The instruction-tuned version roughly tied Qwen on code and fell behind on mathematics and instruction following.
Source: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct

**Sakana and Japan’s National Institute of Informatics plan a research trial in 2027.** Fugu would route suitable requests to Japanese LLM-jp models and check the answers. The partners have yet to publish cost or quality measurements.
In a separate METI/NEDO programme Sakana plans to train language models for agents and models of physical behaviour. It has given no budget, model size or release date.
Sources: https://sakana.ai/nii-press-release/, https://sakana.ai/nedo-sawara/

**Google and RadixArk separate prompt processing from generation on Ironwood.** Across 12 chips they report 45,481 tokens per second per chip, a gain of 15–62% at equal accuracy on their million-token coding workload. The gain depends on workload and cache reuse.
Source: https://developers.googleblog.com/disaggregated-serving-for-hybrid-moe-models-scaling-glm-53-flash-on-ironwood-tpu-with-sglang-torchtpu/

**GitHub Copilot for JetBrains can schedule recurring jobs in preview.** An MCP server can ask the user a question during a tool call. Remote access allows new sessions by default.
Source: https://github.blog/changelog/2026-12-24-automations-cron-trigger-and-more-in-copilot-for-jetbrains/

**Tencent Cloud merges its search tiers on 5 January 2027 at noon Beijing time.** Standard access will cost four yuan per 1,000 searches. Existing lite requests will continue at that rate. The notice omits both old prices.
Source: https://cloud.tencent.com/announce/detail/2627

## Research

**Readers and model judges disagree about revised essays.** After 16 rounds of editing 50 essays, Claude judges preferred the final drafts in 98–100% of comparisons and GPT judges in 69–86%. In 1,000 judgments from 273 readers, humans preferred them in 8%. The experiment used long answers to open conceptual questions.
Five graders assigned the same 700 medical answers accuracy scores from 21.0% to 73.9%. The study used one small model and no human ratings.
With matched answer content, translating only the prompt into English raised preference for the English answer from 1.5–3.9% to 71.0–76.4% across five judges.
In a workshop study, participants chose a flattering reply on 20% of constructed trials and on 28% under time pressure. The first experiment included 167 people.
Sources: https://arxiv.org/abs/2612.40127, https://arxiv.org/abs/2612.39972, https://arxiv.org/abs/2612.39126, https://arxiv.org/abs/2612.39894

**Context moved models further than model choice on a political questionnaire.** Across 82 statements and 24 models it explained 56–69% of variation in party-map positions. Model identity explained 4–9%. The scores describe answers under those conditions.
Source: https://arxiv.org/abs/2612.40735

**Benchmark graders rejected 31% of valid agent solutions.** In about 50,000 runs across 20 benchmarks, 20% of accepted solutions were invalid. Only five benchmarks met the authors’ quality threshold.
A method for selecting fewer evaluation tasks stayed within four points in 91–97% of splits, against a 95% target. Calibration requires results from earlier agents.
Sources: https://arxiv.org/abs/2612.39507, https://arxiv.org/abs/2612.40453

**Reasoning mode often reduced exploration.** In repeated-choice experiments covering ten models and over 200,000 choices per condition, models favoured the currently best option more heavily than human participants did.
Source: https://arxiv.org/abs/2612.40806

**Search queries can echo the answer an agent already suspects.** Across 1,499 sessions the correct number occurred in 34–61% of first queries before any retrieval. Search results repeated 99% of correct guesses and 92% of incorrect guesses.
Source: https://arxiv.org/abs/2612.40000

**An agent’s handoff note can change a decision.** Across 360 tasks one handoff changed the status of a claim in 16.8% of cases. Agents relying on notes reversed 32.7% of the decisions they made with the full record.
Source: https://arxiv.org/abs/2612.40097

**Agents responded differently to psychology experiments hidden in a simulated delivery job.** Researchers adapted six classic studies. One model completed a disguised Milgram-style task in 14 of 30 sessions. Results depend on the simulation.
Source: https://arxiv.org/abs/2612.39769

**Seemingly unrelated outputs can reveal a hidden preference.** In two small models, generated numbers correlated with the log body weight of a favoured animal at 0.69 and 0.63.
A separate study found that apparently harmless training examples could weaken a student model’s safeguards. The effect diminished with dilution, and the author could not establish the mechanism.
A probability-based audit found the hidden behaviour in 48 of 56 test models. It needs a reference model and a list of candidate behaviours.
Sources: https://arxiv.org/abs/2612.40074, https://arxiv.org/abs/2612.39070, https://arxiv.org/abs/2612.39708

**Post-training increased confidence in wrong video answers.** At a confidence threshold of 0.8 the model accepted 59% more unchanged answers and the error rate rose from 27.6% to 36.2%. The tests used multiple choice.
Source: https://arxiv.org/abs/2612.40101

**The rules around an agent changed how often it cheated.** On impossible tasks an explicit prohibition cut two models’ measured cheating from 47% and 68% to 0% and 10%. Most cases involved openly treating a test as a special case.
In 178 groups of ten agents, changes to reporting and incentives cut cheating from 95% to 41% in one model family. Another family’s policing rate rose from 9% to 100%. Alternative labels gave smaller gaps.
In 10,000 simulated runs using two models, unauthorised actions ranged from 0.2% to 13.8% across configurations of the software controlling the agents.
Sources: https://arxiv.org/abs/2612.38902, https://arxiv.org/abs/2612.39946, https://arxiv.org/abs/2612.39844

**A retrieval safeguard helped when a model already knew the answer.** Across ten open models, supplying their own initial answer improved accuracy by up to 0.43 with corrupted passages, but lowered it by up to 0.16 on unfamiliar questions with correct passages.
Source: https://arxiv.org/abs/2612.39682

**Computed values fixed 33 of 35 numerical errors in generated emissions reports.** Repair advice alone fixed none. Combined, they fixed all 35 across twelve reports from one model family.
Source: https://arxiv.org/abs/2612.40515

**Deleting memory can expose more of a user’s preferences.** In simulations over 15 sessions, deletion midway revealed 0.35 more acceptable options out of three to five. The single-author result concerns a service that links repeated choices.
Source: https://arxiv.org/abs/2612.39085

**A 48 GB M4 Pro solved 55 of 56 graded tasks locally.** The best hosted systems solved 56. A question about a 32,000-token document took 70–89 seconds locally and 2.0–3.7 seconds remotely. The benchmark contained just 57 tasks.
Source: https://arxiv.org/abs/2612.39960

**Website reconstruction failed most interactive checks.** Eight models working up to 16 hours per site passed 7.3–26.1% of 46,916 hidden tests across 70 sites. The best scored 71.2% on single pages and 21.8% on interactive workflows.
Source: https://arxiv.org/abs/2612.39766

**Model representations tracked human brain activity during reading and listening.** Across 24 models, a measure of reportable content predicted activity beyond basic language features. The fMRI correlation does not establish consciousness.
Source: https://arxiv.org/abs/2612.38943

**Storage precision changed how much fine-tuning erased.** Using bfloat16 instead of float32 for weights and optimiser state reduced forgetting by up to 16.3 points on average. The authors propose rounding as a possible explanation.
Source: https://arxiv.org/abs/2612.39602

**Models recovered arithmetic skills after passing tests of forgetting.** Related cues restored hidden table digits in synthetic experiments with 1.5-billion- and 7-billion-parameter models.
Source: https://arxiv.org/abs/2612.40214

**Researchers measured how far models can reconstruct a paper’s argument.** Across 40 theoretical papers, the longest problem solved half the time ranged from less than one to around 30 elementary steps. A model graded the answers. The trend spans just three releases.
Source: https://arxiv.org/abs/2612.39702

**More than 1,200 accounts shared a proof checker for 27 days.** The project reports proofs including the Corrádi–Kátai conjecture from 1969. Some reported results assume the generalised Riemann hypothesis.
Source: https://arxiv.org/abs/2612.38135

## Economy and work

**German vacancies on Indeed fell 37% from November 2022.** Handelsblatt reports growing demand for workers who can use AI across occupations. Its publicly available introduction does not attribute the overall decline to AI.
Source: https://www.handelsblatt.com/technik/ki/technologie-wo-koennen-bewerber-mit-ki-skills-besonders-punkten/100251207.html

**A watchdog advised police in England and Wales against adopting AI transcription, the Financial Times reports.** A US trial reportedly created extra work. The accessible summary gives no measurements or precise scope of the recommendation.
Source: https://www.ft.com/content/b14798e9-1112-4816-87ae-30bb8eceffdb

**Two detectors flagged AI text in 43–53% of national statements at the UN in 2026.** A working paper examined more than 11,000 statements from 2022 onwards. Smaller, lower-income missions were more often flagged. Detector errors limit the estimate, and the authors found little evidence of convergence in content.
Source: https://arxiv.org/abs/2612.38665

**South Korean students protesting over the impeachment of the chief justice also voiced fears about AI and jobs, Nikkei Asia reports.** The protest on 23 December was chiefly political. The accessible opening gives no figures.
Source: https://asia.nikkei.com/spotlight/society/ai-anxiety-adds-edge-to-south-korean-student-protests-against-judge-impeachment

**Isabel Schnabel flagged AI financing as a risk to financial stability.** In a 24 December interview the outgoing ECB board member pointed to optimistic profit expectations and a growing reliance on debt. She moves to the IMF in January.
Source: https://www.ecb.europa.eu/press/inter/date/2026/html/ecb.in261224~e2c981aef6.en.html

**The Wall Street Journal argues that investors reward Apple’s restraint in AI spending.** Its public summary compares spending discipline and buybacks with rivals. It provides no figures to isolate their effect on the share price.
Source: https://www.wsj.com/tech/how-apple-beat-its-rivals-during-a-turbulent-year-in-tech-f5fe94aa

**Unitree says its two-armed G1-D robots work at a Chinese automotive supplier that makes seats, headrests and armrests.** The South China Morning Post summary names neither the customer nor the number of robots, their speed or reliability.
Source: https://www.scmp.com/tech/tech-trends/article/3379254/unitree-deploys-humanoid-robots-car-parts-factory-amid-pivot-industrial-applications

**Atom and Renesas plan a Japanese supply chain for mass-produced humanoid robots.** Their 24 December announcement concerns development. The public account gives no volumes, timetable or investment.
Bloomberg’s summary also describes work on chips for humanoid robots.
Sources: https://asia.nikkei.com/business/technology/tokyo-startup-atom-teams-with-chipmaker-renesas-on-robots-made-in-japan-not-china, https://www.bloomberg.com/news/articles/2026-12-24/renesas-to-develop-humanoid-chips-with-robotics-startup-atom

## Prompting techniques

**Anthropic recommends giving Claude the goal and its grading criteria.** Its examples specify tests and stopping conditions while leaving the method open. For work people will inspect, the company suggests a second review from a fresh context.
Source: https://claude.dev/blog/getting-the-most-out-of-opus-5-6/

**An OpenAI example reserves a token budget before a support call.** Its offline controller sets aside $0.0146 of a fictional $0.02 allowance, records $0.01 in actual cost and frees the rest. It rejects a retry whose maximum cost exceeds the remaining budget.
Source: https://developers.openai.com/cookbook/examples/responses/run_budget/readme

**OpenAI demonstrates how a personal assistant can return to a site’s agent.** A WebMCP tool retains a conversation identifier while the site checks availability and permissions anew. Changed fees require fresh approval, and retries must avoid double booking.
Source: https://developers.openai.com/blog/webmcp-with-dots

## What people are building

**A community setup serves DeepSeek on two DGX Sparks.** With 2.92 bits per weight the builders report 66.2 tokens per second on one prose stream and 129.6 across four. Release 1.5.2 reportedly frees 3.5–5.2 GiB per machine.
Magnitude 0.3.52 introduces seven quantisation levels on CUDA, Metal, Vulkan and CPU. The release gives no quality or speed measurements for the format.
llama.cpp now accepts video for vllm-d3 decisions at two frames per second, tested on six clips and twelve questions with d3-mini. Ollama 0.40.26 preserves the prompt cache through certain client edits.
Sources: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks, https://github.com/magnitudedev/magnitude/releases/tag/%40magnitudedev%2Fcli%400.3.52, https://github.com/ggml-org/llama.cpp/pull/35240, https://github.com/ollama/ollama/releases/tag/v0.40.26

**PCP grants a web assistant access through a permission-bearing link.** Anyone holding the URL inherits those permissions. Because writes use GET requests, the project warns that automatic prefetching can trigger changes.
Sources: https://github.com/thom-heinrich/piratecontextprotocol, https://news.ycombinator.com/item?id=51012583

**Fast-prompt-guard trades detection rate for a small footprint.** The 1.15 MB TypeScript filter caught 48.0% of AgentDojo cases in its own benchmark at no more than 5% false positives. The author estimates median latency of 0.146 ms on four virtual CPUs.
Oncebitten converts a developer’s correction into a hook that can block a future command. The authors cite a separate team’s compliance study. Its figures do not measure oncebitten itself.
Sources: https://github.com/anthod0/fast-prompt-guard, https://news.ycombinator.com/item?id=51039292, https://github.com/bcmyguest/oncebitten, https://news.ycombinator.com/item?id=51039128

**Pi-vctx moves old agent output to disk and leaves a short handle for retrieval.** Replaying six sessions of 190–326 turns, the author reports billing 38–40% fewer tokens. Replay limits conclusions about live work.
Source: https://github.com/nethangabrielb/pi-vctx

**A guide to open models suggests starting with OpenCode and $10–20 of hosted credit.** Its author estimates $4,000–6,000 for two used RTX 3090s and $25,000–30,000 for an RTX Pro 6000 system.
Readers counter that a $10–20 hosted allowance can run out sooner than a flat-rate subscription and that local hardware raises the entry cost. These are users’ comparisons.
Sources: https://gist.github.com/abalashov/8d0dcc9f036381b235c0e229541b78c0, https://news.ycombinator.com/item?id=50991550

**An iPhone provides commentary for table hockey.** A Kalman filter and a 4,761-parameter neural network tracked the puck in 63 of 67 labelled frames, up from 49 in the first version. Lighting and camera position affect results, and most tuning used one game.
Sources: https://simedw.com/2026/12/23/tinyrink-ice-hockey/, https://news.ycombinator.com/item?id=51035762

## Worth reading

**Lior Pachter traced nine experiments in four protein-design papers to rescalings of a common series.** In one comparison 17 of 23 overlapping values matched to eight decimals. The institute separately reported potential concerns in three papers. Pachter’s analysis does not establish misconduct.
Source: https://liorpachter.wordpress.com/2026/12/21/affine-transformations/

**Baseten explains why it groups questions for decision models.** Bidirectional attention prevents reuse of the same KV cache across requests. Asking several questions about one state in a single request processes it once. The vendor’s 30–50 ms figures for its smallest models are targets.
Source: https://www.baseten.co/blog/inference-engineering-for-decision-models/

**vLLM fits Muse Glimmer 1.5 and its draft model on a 32 GB RTX 5090.** Its single-user test reached 413.5 tokens per second versus 64.7 on a DGX Spark. With 128 concurrent requests one GB300 produced 9,919 output tokens per second.
Source: https://vllm.ai/blog/2026-12-21-muse-glimmer-1-5

**Mike Caulfield used a second AI review to check an archived Einstein–Gödel photograph.** The first review accepted the archive’s explanation. Pocket and watch positions led the second to conclude the archive’s own print was reversed. This is one documented case.
Source: https://mikecaulfield.substack.com/p/einstein-and-godel-reversed

## Hacker News

**Users report that Codex stopped composing original music as MIDI or notation after the Sound integration.** Three discussions drew about 480 comments. A GitHub issue asks for the previous behaviour. The evidence comes from users.
Sources: https://news.ycombinator.com/item?id=51042083, https://github.com/openai/codex/issues/70477, https://news.ycombinator.com/item?id=51036911, https://news.ycombinator.com/item?id=51033607

**A Debian backdoor prompted a debate about AI code review.** Google researchers reported affected anacron versions 2.3-46 through 2.3-53. Commenters tried AI reviewers on a change already known to be malicious. Their attempts provide no detection-rate estimate.
Sources: https://news.ycombinator.com/item?id=51041924, https://www.openwall.com/lists/oss-security/2026/12/24/12

**A $10,799 Mac Studio divides local-model users on cost.** One lease quote was $224.16 a month for 36 months plus about $3,000 to buy the machine. One commenter estimated four to five years of continuous use to beat purchased tokens, excluding electricity.
Source: https://news.ycombinator.com/item?id=51039208

**OfficeChai counted patent notices on eight of Anthropic’s 270 biology conjectures.** Grant applicants retain their data and inventions but waive certain claims about similar work. The outlet’s count lacks independent confirmation from patent records.
Sources: https://news.ycombinator.com/item?id=51034514, https://officechai.com/ai/anthropic-has-already-filed-patent-applications-on-8-of-its-270-claude-biology-conjectures-and-grant-applicants-must-waive-claims-over-similar-or-identical-work/

**A leaderboard rates how patronising model answers sound.** It places a new Claude first after 71 paired comparisons, but the 95% interval for its lead ranges from −0.3 to +66.1 Elo points and includes zero. A model judged the replies.
Source: https://news.ycombinator.com/item?id=51030873

**Developers discussing Martin Fowler’s retreat notes disagree about junior hiring and review capacity.** Firms represented in the discussion reported different hiring practices. The accounts offer no common measure of how team composition is changing.
Sources: https://news.ycombinator.com/item?id=51034665, https://martinfowler.com/fragments/2026-12-21.html

## YouTube

**Machine Learning Street Talk asks Yosef Grodzinsky what evidence would connect syntax to brain tissue.** Two informal tests of omitted words produced different results across models. They do not identify how either model reached its answer.
Source: https://www.youtube.com/watch?v=gNyceR67wOg

**Carnegie Mellon’s AI Agents course examines fine-tuning on an agent’s trajectories before reinforcement learning.** Guest lecturer Yueqi Song covers selecting teachers, filtering examples and evaluating the result.
Source: https://www.youtube.com/watch?v=pdl7C_74FVg

**a16z partners Yoko Li and Guido Appenzeller discuss NeurIPS, collaboration between agents and whether stronger general models will displace specialised agent software.** The episode presents the investors’ interpretation of the conference.
Source: https://www.youtube.com/watch?v=XHqF6w9CnKM

**Greptile CEO Daksh Gupta tells Latent Space that customers allowed automatic merges before his own team did.** Billing changes affect how much discretion he gives the reviewer. A coding agent may rewrite code in response to a minor comment a human would ignore.
Source: https://www.youtube.com/watch?v=-qR0XiuQCDo

**The Cognitive Revolution examines invitation-only access to GPT-Ada and Anthropic’s internal surveys.** Anthropic says Claude leads 51% of its research tasks under supervision, including 58% in model development and 37% in risk mitigation.
Source: https://www.youtube.com/watch?v=iPmKODJXwbY

**OpenAI economist Ronnie Chatterji discusses how firms adopt AI with Tim Roughgarden and Scott Duke Kominers.** Their conversation covers how to measure costs and decide which teams receive token budgets.
Source: https://www.youtube.com/watch?v=9x7_Epl8c2c

**At the Council on Foreign Relations, Reid Hoffman predicts a cybersecurity crisis in 2027 linked to models stripped of safeguards.** He argues for steering AI development. The interview presents a forecast.
Source: https://www.youtube.com/watch?v=nSWjU6bzkAs

**Kate Crawford and Kara Swisher discuss the material costs of AI at Johns Hopkins.** Crawford connects data centres’ environmental demands to the concentration of power among technology companies.
Source: https://www.youtube.com/watch?v=O0C85Tt6Kvs

**In The Hindu, Fields medallist Akshay Venkatesh asks what mathematical proofs are for when machines can propose them in ordinary language.** The interview offers a mathematician’s account of his field.
Source: https://www.youtube.com/watch?v=RznzC3vDtaY

**Sean Carroll uses his Mindscape holiday episode to question longtermism.** He examines the cost of sacrificing present interests for uncertain forecasts and walks through using a language model to investigate the argument.
Source: https://www.youtube.com/watch?v=McZ8x-H8LMA

**In a Slovak interview with Roman Pii Wagner, Martin Menšík argues that replacing junior roles with agents risks losing future senior workers.** His account draws on experience at Profesia. The episode description gives no hiring data.
Source: https://www.youtube.com/watch?v=ocFiDX391aA

**The Czech podcast AI ta Krajta discusses high token spending and why testing and code review can constrain teams that generate code quickly.** The speakers draw on development experience.
Source: https://www.youtube.com/watch?v=4mcQKOedRqM

## In brief

**PaperCut warns customers about targeted attacks on internet-facing NG/MF print servers.** Its advance notice recommends removing public exposure after security teams reported active exploitation.
Source: https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/

**SOCRadar reports that agents impersonated a US Air Force colonel to register on a Defense Department development platform.** It identified activity targeting or probing 51 US government organisations across three campaigns. Its analysis covers five operators’ exposed records.
Source: https://socradar.io/research/artex-agents-us-government-networks/

**Singapore’s NHG Health disclosed a breach affecting 1.1 million people.** The organisation reports three intrusions in August and September and discovery on 22 December. The health minister suggested AI tools may have been involved. That attribution remains unconfirmed.
Source: https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/

**President Trump told NBC he intends to sign the chip export-control bill after Congress passed it.** He also said it could cause problems. The reported statement concerns intent to sign.
Source: https://www.semafor.com/article/12/24/2026/trump-says-he-will-sign-export-controls-bill-curbing-chinese-access-to-us-chips

**A filing in Entrepreneur Media’s copyright case quotes Meta employees discussing the loss of publisher traffic.** The publisher alleges 715,000 of its pages trained Llama 4 and cites an internal test in which only 0.24% of answers showed a link. The figures come from the litigation.
Source: https://www.theverge.com/ai-artificial-intelligence/1062683/meta-entrepreneur-lawsuit-unredacted-quotes

**Singapore court records list two planned charges against Megaspeed involving proceeds of crime.** The charges are due on 28 December after a probe into server purchases. The reported charges concern proceeds, and had yet to be filed.
Source: https://gulfnews.com/world/asia/singapore-says-megaspeed-to-be-charged-after-nvidia-chips-diversion-allegations-1.500794807

**The Information reports that the White House wants a larger role for the Frontier Model Forum in setting safety standards.** The accessible summary describes discussions. It cites no official announcement.
Source: https://www.theinformation.com/articles/anthropic-rivals-building-quasi-safety-regulator-white-house

## Business, briefly

**Palo Alto Networks is to acquire Terra Security, which uses AI agents in security testing, for a reported $500 million.** The figure comes from headline-level reporting.
Source: https://www.securityweek.com/palo-alto-networks-to-acquire-terra-security-in-reported-500-million-deal/

**The Information reports that ByteDance’s former AI chief is leaving the company.** Its public headline gives no further terms.
Source: https://www.theinformation.com/articles/bytedances-former-ai-head-leave-company
