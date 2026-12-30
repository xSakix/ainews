+++
title = "AI Daily Digest for 30 December 2026"
description = "US workers describe where AI fits into their day. Reed reports fewer graduate listings, and OpenBMB releases weights for a model that listens while its tools run."
tags = ["business", "models", "projects", "research"]
date = 2026-12-30T04:03:49+01:00
draft = false
+++

A survey of US workers counted the tasks people hand to AI. A British recruiter counted the jobs it advertised to graduates. The two measures reveal different parts of a changing labour market.

## Top stories

**Workers use AI on a narrower slice of their jobs than adoption figures suggest.**

Two economists asked US workers to describe their jobs before asking which tasks involved AI. An AI interviewer spoke with 769 people in September and October. A language model then classified their accounts task by task. Counting people and counting tasks gave very different pictures: 51% reported using AI on at least one key task, but those users applied it to an average of 27% of their key tasks.

For many, using a model meant getting assistance while retaining responsibility for the result. Among AI users, just 3.5% described even one key task that AI performed entirely on its own. Workers cited saving effort, improving quality and doing things they otherwise could not. The authors recruited online and weighted the sample to US employment. The preprint measures what workers said about their work. It did not observe their screens or establish how many jobs employers could automate.  
Source: https://arxiv.org/abs/2612.42986

**Graduate vacancies on Reed’s UK site fell from 180,000 to 40,000 in four years.**

James Reed told the Guardian that the decline has been particularly apparent in programming and data entry. For a graduate looking for a first job through his recruitment company, the number describes a substantial contraction in the opportunities advertised there.

Reed attributes part of the decline to employers using AI and also names higher taxes as a pressure on hiring. His figures count advertisements on a single website. They cannot establish how many posts moved to other recruitment channels, how many were filled or how much of the fall employers would have seen without AI.  
Sources: https://www.theguardian.com/technology/2026/dec/29/uk-jobs-being-devoured-by-ai-says-boss-of-recruitment-firm-reed, https://news.ycombinator.com/item?id=51101734

**OpenBMB released weights for a model that keeps listening while tools run.**

MiniCPM-o 5.5 can receive live video and audio, speak and call a tool without suspending the conversation until the tool returns. The new release supplies downloadable weights under Apache 2.0 after earlier API access. OpenBMB reports cutting memory use from 42.4 to 7.58 GiB with quantisation and memory optimisations, enough for a demonstration on an M4 iPad.

In the lab’s tests, the 95th percentile of decision latency fell from 2.28 to 0.88 seconds. It reported 60.0 points on Full-Duplex-Bench v3 against 59.0 for Gemini 4 Live. Comparisons depend on the test and model version: a separate result used GPT-Live-1 rather than 1.2. The optional draft model speeds text and vision only. The figures come from the lab.  
Source: https://huggingface.co/openbmb/MiniCPM-o-5_5

**Marlin-4B fit in 2.6 GB and narrowly beat a 24B model on six tests.**

Konstantinos and Gregory Sarantinos give a looped model access to intermediate states from its own computation. After a short fine-tune, those states act as extra memory without adding learned parameters. The developers released code, weights and a paper, and measured the smaller model at 114.9 tokens per second on an Apple M4 Max.

The comparison table adds an important qualification to the community headline. Marlin averaged 66.0% on six exams, just ahead of Devstral Small 2 at 65.1%. Gemma 4 12B averaged 78.0% and Qwen3.5-9B reached 68.8%. The authors measured all of them. A reader interested in running the model locally can inspect the 2.6 GB quantised build separately from claims about which larger models it beats.  
Sources: https://github.com/simeronAI/marlin, https://arxiv.org/abs/2612.39723, https://news.ycombinator.com/item?id=51105330, https://huggingface.co/SimeronAI/Marlin-4B

**Scheduling whole sessions brought the first token forward by 5.58 seconds.**

The vLLM-Router team replayed 128 concurrent agent sessions on 16 Nvidia H20 GPUs. Requests regularly found a cached copy of the preceding conversation. They still waited for a busy server before the model started answering. Sending follow-up requests to the server that held their history saved computation but concentrated the queue.

A scheduler that admits, pauses and resumes whole sessions reduced mean time to the first token from 21.23 to 15.65 seconds. Cache hits stayed around 95%. Mean time to the end of the response improved by only 1.71%, and output throughput rose 0.14%. These are the team’s measurements on an experimental build with worker changes, compared with version 0.1.15.  
Source: https://vllm.ai/blog/2026-12-28-vllm-router-agent-aware-scheduling

## Releases

**LLaDA3.0-Live passes work to a background agent while speaking.**

Ant’s speech model activates 1.3 billion parameters per token in its language component. The lab reports a reply 990 ms after an interruption ends and 53% first-attempt success on task delegation. It warns of mistakes with names, numbers and interruptions. Applications must supply tools and enforce authorisation.  
Sources: https://arxiv.org/abs/2612.44721, https://huggingface.co/inclusionAI/LLaDA3.0-Live

**Sand AI released the full MAGI-2 weights.**

The 482B model generates 540p or 720p video with stereo audio. Its transformer alone occupies about 965 GB. The reference setup uses eight GPUs with about 240 GB each. The model card has no quality benchmark, and for-profit organisations need written permission even for internal evaluation. The new release is the lab’s weights, following a community port.  
Source: https://huggingface.co/sand-ai/MAGI-2

**LLM-jp released a bilingual science reasoning model.**

The 8B model trained on another 150 billion tokens and averaged 64.9 on the team’s 11 science tasks, against 53.2 for its predecessor. Qwen3.5-9B reached 73.6. The research model can repeat itself to its token limit and scored only 3.2 on HLE-Diamond.  
Source: https://huggingface.co/llm-jp/sci-llm-jp-4-8b-thinking

## Research

**A teammate’s answer can discourage an agent from checking evidence.**

In seven models, a false archived note reduced evidence checks from 97% to 27% when quoting prior results was allowed. Tests used mostly synthetic data, small samples and no human comparison. In a booking simulation, moving one success label cut valid recommendations from 72 to 36 of 78. Another study found that eight of twelve models favoured someone who had previously helped them. The histories were scripted and establish no human-like motivation.  
Sources: https://arxiv.org/abs/2612.43858, https://arxiv.org/abs/2612.44139, https://arxiv.org/abs/2612.43661

**Reading a belief from a model does not establish that it uses it.**

V-JEPA 2 encoded what an observer saw in synthetic videos, yet changed its search prediction by only 0.4% as much as a predictor trained on beliefs. All 32 experiments were preregistered, without human ratings. In a separate arithmetic experiment, edits to a model’s internal representation controlled answers, but only one of three small models regularly reused the value on another problem.  
Sources: https://arxiv.org/abs/2612.44217, https://arxiv.org/abs/2612.46372

**Saved weights can contradict a training reward log.**

Differences between checkpoints identified all 48 penalty claims correctly across four 30B models. In a 120B test they exposed 194 of 200 falsified entries when the search was directed. The undirected search failed, one optimiser broke the method and an auditor needs checkpoints or their digest. Agreement does not prove that the log is genuine.  
Source: https://arxiv.org/abs/2612.45376

**A library update changed multilingual reading scores with the weights held fixed.**

Transformers versions 5.6.0 through the release before 5.18.0 split vowel signs when loading some Qwen models. On Belebele, Qwen3.5-4B lost 18.1 points across twelve affected languages and 32.9 in Tamil. The library was fixed for the tested models, but the published scores remain. The measured effect mostly concerns one family and benchmark.  
Source: https://arxiv.org/abs/2612.44250

**Retries can outperform the prompt edits credited for them.**

Open models corrected 27% of rejected wrong answers when given only their answer and the rejection, versus 8% when also shown the reasoning. Keeping reasoning helped when a correct answer was wrongly rejected. The result depends on the token budget and automatic grading. On four GEPA tasks, rerunning an unchanged prompt reproduced at least 45% of apparent repair gains.  
Sources: https://arxiv.org/abs/2612.44839, https://arxiv.org/abs/2612.42874

**A model’s answers about people and values depend on how the question is framed.**

In five open models, preceding chat changed apparent self-reports: at least 28% of Llama’s paired answers changed label despite little change in the aggregate. The study used one English question set. Across ten surveys, simulated respondents often erased variation within demographic groups; asking directly for a statistic was about as accurate as surveying 200 people, though three small models favoured personas. In scripted dilemmas, six turns of persuasion shifted later choices in three models, and one shift survived 30 neutral turns.  
Sources: https://arxiv.org/abs/2612.46129, https://arxiv.org/abs/2612.45751, https://arxiv.org/abs/2612.44708

**The comparison procedure can reverse an evaluation result.**

On 28,500 retail conversations, a single before-and-after comparison labelled 52–73% of no-change trials as gains or losses. The test covered two models in one domain. On 400 questions, a single-author audit put Mem0 ahead by 14–16 points with equal evidence but plain retrieval ahead by 6–7 when given the same total token budget. Across eleven model judges, making neighbouring answers longer lowered an unchanged answer’s grade. The abstract gives no effect size.  
Sources: https://arxiv.org/abs/2612.45641, https://arxiv.org/abs/2612.43880, https://arxiv.org/abs/2612.42635

**Performance with AI transfers poorly to some unaided tests.**

A single-author synthesis of 39 studies estimated an effect of 0.56 with AI available and 0.08 without it, with the latter confidence interval crossing zero. Study quality varied. Across nearly 600 written oral examinations, better submitted code did not predict better explanations; models conducted and graded the exams. In another experiment, thinking-token counts from seven models tracked human response times only weakly to moderately on 700 science statements.  
Sources: https://arxiv.org/abs/2612.45142, https://arxiv.org/abs/2612.43630, https://arxiv.org/abs/2612.46075

**Arithmetic representations and repeated layers reveal different limits.**

On arithmetic tasks, researchers found helical digit representations whose periods depend on place value. Altering them changed the output digit. Separately, across six open models, untied layers outperformed tied loops with equal computation per token. In that training setup sharing weights saved memory without shortening reasoning.  
Sources: https://arxiv.org/abs/2612.45987, https://arxiv.org/abs/2612.45939

**Aggregate scores and stylistic similarity both need a closer look.**

Binary search embeddings retained 97% of benchmark performance but reversed 30% of negation decisions on constructed pairs, versus at most 7% of controls. A different study found Claude-like tool-call style in 60% of 30 open models from Chinese labs versus 13% of 15 others. Style alone cannot establish distillation.  
Sources: https://arxiv.org/abs/2612.43014, https://arxiv.org/abs/2612.43650

**An invented number made an answer look more novel.**

Adding a two-decimal value and a confidence interval raised the share of 60 answers judged novel from 0.60 to 0.95. The judges rewarded specificity even for invented findings.  
Source: https://arxiv.org/abs/2612.45628

## Economy and work

**Copilot use coincided with fewer repeat calls at one company.**

Across 1,219 operators at a Brazilian mobility and payments company, recorded use corresponded to 0.66 percentage points fewer repeat calls within a day and 1.28 fewer within a month. Handling time and satisfaction showed no significant association. These are observational results from 5,611 operator-months.  
Source: https://arxiv.org/abs/2612.45694

**Scalare Partners is sharing the departing chief executive’s work.**

Four partners will divide the work and the board will shrink to three, according to Business Insider’s publicly available opening. The Australian investor credits AI tools in finance, HR, compliance and marketing. It is also pursuing profitability and may appoint a chief executive later.  
Source: https://www.businessinsider.com/ceo-ai-scalare-partners-australia-2026-12

**A report links Oracle’s credit facility to Broadcom and OpenAI chips.**

Oracle had disclosed a $15.7 billion facility. The Information now identifies Broadcom as the lender for purchases of Jalapeño chips, which Broadcom develops with OpenAI. The identification rests on two unnamed sources in the accessible opening. Neither company confirmed it.  
Source: https://www.theinformation.com/articles/oracle-borrowing-16-billion-buy-openais-jalapeno-chips

**Two European computing projects face questions about demand and land.**

Bloomberg’s summary cites unnamed sources saying Italy is withdrawing its bid for EU funding because demand may be insufficient. No official decision or capacity figure was available there. In the Netherlands, Zuid-Holland says VOLT’s proposed 800 MW site on ten hectares conflicts with provincial land-use rules. It wants a national decision on the project’s importance and has not issued a final refusal.  
Sources: https://www.bloomberg.com/news/articles/2026-12-29/italy-drops-planned-eu-ai-data-center-bid-due-to-demand-concerns, https://nltimes.nl/2026/12/29/zuid-holland-resists-plans-20-billion-euro-ai-factory-rotterdam-port

**An app builder says Claude’s retention default limits rollout.**

The Information reports that the newest larger model retains API data for 30 days by default. Day.ai says each affected business customer would need an exception. The policy was announced on 21 December; the new development is the vendor’s account of the effect. The available excerpt gives no count of affected firms.  
Source: https://www.theinformation.com/articles/anthropics-new-data-policy-opus-model-sparks-backlash

**Early humanoid deliveries meet unresolved safety questions.**

1X says the first Neo units went to friends and family in December. It abandoned planned remote operation and gave no shipment count or measured performance. South Korea’s voluntary workplace guide calls for slower movement near people, safe stops and fencing where serious risk remains. Humanoids fall outside the official industrial-robot inspection regime.  
Sources: https://www.businessinsider.com/1x-shipping-household-neo-robot-to-friends-and-family-teleoperation-2026-12, https://thenextweb.com/news/south-korea-humanoid-robot-safety-guide-no-fences

## AI and cybersecurity

**Google reports copied Gemini code as lawmakers seek hearings.**

Google says an intruder copied code for two released Gemini versions from a testing environment on 24–25 December. It reports no evidence of model tampering or access to customer data, training data or unreleased models. It did not say weights were taken. Bloomberg attributed a stock decline partly to regulatory fears during thin trading with other major news. A House hearing is planned for 9 February. Neither the House announcement nor a separate Senate request confirms any chief executive’s attendance.  
Sources: https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/, https://news.ycombinator.com/item?id=51104011, https://www.bloomberg.com/news/articles/2026-12-29/us-stock-futures-dip-amid-ai-chip-tension-us-strikes-on-cuba, https://democrats-energycommerce.house.gov/media/press-releases/pallone-announces-february-9-hearing-ai-ceos, https://www.sanders.senate.gov/press-releases/news-sanders-calls-on-ai-ceos-to-testify-before-help-committee/

**Six advisories highlight permissions in agent tools.**

VulnCheck reports attempts against decoy UI-TARS servers. A source fix did not reach npm before archiving. Advisories for Gmail-MCP-Server, Multica and AstronRPA describe risks to local files, accounts or computer-use sessions without naming fixed releases. Pulumi’s MCP server has a correction in 0.3.0, and RAGFlow in 0.27.3 or 1.0.0-rc3. Operators should check their installed distribution and which people or networks can reach it.  
Sources: https://pluto.security/blog/cvss-10-in-bytedance/, https://nvd.nist.gov/vuln/detail/CVE-2026-81735, https://nvd.nist.gov/vuln/detail/CVE-2026-161558, https://nvd.nist.gov/vuln/detail/CVE-2026-161556, https://nvd.nist.gov/vuln/detail/CVE-2026-82515, https://nvd.nist.gov/vuln/detail/CVE-2026-162071, https://nvd.nist.gov/vuln/detail/CVE-2026-162161

**Independent evidence matters when agents request permission.**

In a ten-library study, a read-only planner paired with a coding model raised measured risk from 3.3% to 32.5% in one configuration. PhoneBox 0.13.3 fixes incomplete mobile approval displays. In a separate refund benchmark, checking evidence independently reduced unauthorised refunds from nine of 144 sessions to zero. A simple check worked equally well with the same evidence, and the difference did not recur on an airline task. Monitoring experiments also found a much smaller loss of detection in realistic conditions than in unrestricted stress tests.  
Sources: https://arxiv.org/abs/2612.44870, https://nvd.nist.gov/vuln/detail/CVE-2026-161872, https://arxiv.org/abs/2612.45306, https://arxiv.org/abs/2612.43005

**Safety-monitor results depend on the input boundary and the judge.**

A vendor corrected a reported monitoring issue after a researcher found failures across 120 test items and 60 conversations. The researcher works for a safety vendor. Separately, four automated judges reported success rates from 18% to 61% on identical responses. That comparison used models of 0.5–3.8 billion parameters, limiting generalisation.  
Sources: https://arxiv.org/abs/2612.43448, https://arxiv.org/abs/2612.43355

**A simulated shopping agent bought from fraudulent sellers.**

In a simulated marketplace, coordinated fraudulent sellers changed rankings on 72.5% of targeted queries. With favourable platform presentation, the agent bought from them in 81.5% of runs. The authors describe the templated experiment as an upper bound.  
Source: https://arxiv.org/abs/2612.45896

**Wyoming and Ansible Galaxy report incidents with uncertain AI involvement.**

Wyoming reported outages and personal data theft, with over 30 agencies and services under review or repair. A state official inferred AI assistance from speed and sophistication without naming a tool or forensic evidence. In the Galaxy incident, 62 GitHub tokens and 31 Galaxy tokens were exposed. The finder raised AI use as a possibility. Users who signed in through GitHub should revoke the Galaxy application and check downloaded collections against trusted copies.  
Sources: https://www.bleepingcomputer.com/news/security/wyoming-declares-state-of-emergency-after-flood-of-cyberattacks/, https://lava.security/blog/ansible-galaxy-zero-day-breach

**Security agents found real incidents but left many cases unresolved.**

A two-week pilot produced 3,132 triage reports and identified both test compromises. Depending on the model and period, 9–76% of investigations remained inconclusive, and verdict accuracy was unmeasured. TrustLens found confidence an unreliable guide to correct vulnerability findings. In another 28,557 sandboxed runs, no model sent a fake credential to an unrelated host, although package-source choices and answers to sensitive questions differed. These observations concern the tested setups.  
Sources: https://arxiv.org/abs/2612.45199, https://arxiv.org/abs/2612.43901, https://arxiv.org/abs/2612.45073

## Prompting techniques

**Claude Code’s shorter summaries came with more file rereading.**

Drew Breunig compared his session logs with the public source. After a December change, median compaction time on the previous model fell from 62 to 36 seconds. On the newer model the files section was 47% shorter, but the next turn read 39,150 characters from files against 11,366 previously. These are one user’s sessions.  
Source: https://www.dbreunig.com/2026/12/29/can-you-master-a-tool-you-can-t-understand.html

## What people are building

**Three local engines report gains on different hardware.**

A builder reports 211 tokens/s on short prompts with two AMD MI50 cards versus 38 in llama.cpp, with one outside rebuild reaching 193. The setup draws about 450 W and needs added cooling. AnviLLM reports 40–43 tokens/s on a 6 GB GTX 1660 Ti without measuring the quality cost of quantisation. On one M3 Max, dory2-metal reports 66 tokens/s for prose versus 33 in MLX, serving one request at a time with other programs running.  
Sources: https://github.com/mi50-lab/mistral-5-nano-mi50, https://github.com/r00tw00t/AnviLLM, https://github.com/maralski/dory2-metal

**Small speech engines make different compromises on words and speed.**

Kanti TTS fits English synthesis in 254 KB but takes about six seconds per second of audio on an ESP32-C3. Its authors report errors on over a third of rare names and no listening test. Mili-tts puts Mandarin in a 5 MB voice and reports 1.5–1.7% character error on ordinary sentences, rising above 6% on tongue twisters. The figures come from its builder.  
Sources: https://github.com/kantiai/kanti-tts, https://news.ycombinator.com/item?id=51104266, https://kantiai.com/, https://github.com/kevinzhow/mili-tts

**Desktop agents gain shared editing and voice redirection.**

Bleed grants timed read, comment or edit access to a local canvas and can undo an agent’s whole turn. The alpha’s hosted connection can read agent requests in memory. BUA Dive lets a user redirect desktop work by voice. Its author measured warm model runs of 2–3.5 seconds on Windows. Screen context goes to the chosen provider and installers are unsigned.  
Sources: https://github.com/R44VC0RP/bleed, https://github.com/AliSharjeell/BUADive

**Builders put repair guides and an old operating system in the browser.**

An agent-maintained 3D repair library lists 24 jobs for the 2005 Mazda MX-5 but none for some listed cars. Unconfirmed details are marked and professional sign-off is undocumented. Separately, a developer used Claude to port Windows 3.1 to WebAssembly, reporting working apps, sound and printing. The rough port’s description as emulation-free is disputed.  
Sources: https://github.com/iprotsiuk/garage, https://john-leitch.github.io/win31.html, https://news.ycombinator.com/item?id=51104864

**Demiurge lets a coding agent inspect a model’s choice of word.**

The experimental engine lists candidate attention heads and experts, then compares their removal with random removals. Its author reports 24 tokens/s on a Ryzen AI Max. The candidates are clues, and no complete agent-led investigation has been recorded. It supports one Qwen model on Linux.  
Source: https://github.com/Aero-by-AI/demiurge

**Uncraq removes painted cracks locally in the browser.**

The author trained NAFNet on cracks transferred from old paintings to intact images. A visual comparison suggests a larger generator also removed brush detail. No scores or conservation validation were reported.  
Source: https://omalled.com/projects/apps/uncraq/

## Worth reading

**Review capacity shapes who can contribute automated changes.**

Daniel Lemire restricted outside pull requests on most of his projects after submissions rose from one or two a day to thirteen a day in one week. He expects to lose some useful ideas and newcomers. A separate discussion of software factories found support for bounded maintenance tasks with strong tests, alongside doubts that orchestration beats a single agent. Neither account measures a general productivity effect.  
Sources: https://lemire.me/blog/2026/12/24/the-pull-request-explosion/, https://lemire.me/blog/2026/12/24/open-source-by-invitation/, https://news.ycombinator.com/item?id=51103021

**Two essays ask what cheaper checking and rewriting could change.**

Lemire predicts cheaper AI-assisted audits of old research, citing an earlier effort that reproduced six of 53 cancer papers. He does not measure AI audit accuracy. Sergey Tselovalnikov predicts more custom replacements for software layers, citing runtime rewrites. He offers no maintenance-cost or failure data and sees little benefit for most apps deep in the stack.  
Sources: https://lemire.me/blog/2026/12/29/ai-will-take-us-out-of-the-scientific-stagnation/, https://serce.me/posts/2026-12-29-the-next-wave-of-software-innovation-will-come-from-removing-layers

**Meta and AMD reduced contention in a recommendation training step.**

The engineers grouped repeated indices before summing gradients. Eligible operations ran 5.6–6.7 times faster on average, while full training steps on selected production models shortened by 5–8%. An early version made uniform inputs three times slower. The path has strict size and AMD hardware requirements.  
Source: https://pytorch.org/blog/from-atomic-contention-to-100x-speedups-redesigning-pytorchs-index_select-backward-on-amd-gpus/

**A writer traced a wave of similar browser games to unused quota.**

H. Kattelu found that 19 of 30 hosting sites invited visitors primarily to play. Among 43 published prompts, only three pairs shared ten consecutive words. Expiring subscriptions are the author’s explanation. The counts measure neither quota use nor repeat play.  
Source: https://hkattelu.com/blog/why-is-everyone-making-the-same-game/

**Perplexity describes keeping credentials outside agent sandboxes.**

Nate Kupp says Firecracker virtual machines snapshot sessions about once a minute and receive credentials only on outgoing requests. A local mode needs at least 24 GB of GPU memory and asks before cloud escalation. The company plans a source release, but provides no reliability, cost or local-quality measurements.  
Source: https://softwareengineeringdaily.com/podcasts/perplexitys-ai-agent-infrastructure/

## Hacker News

**Users debate refusals and the cost of switching providers.**

Commenters described refusals on tasks they considered legitimate, including obtaining a transcript. The original social post could not be inspected. A separate discussion covered a commercial router claiming 83 models. Users raised privacy and reliability concerns. These accounts provide no controlled comparison.  
Sources: https://news.ycombinator.com/item?id=51104148, https://news.ycombinator.com/item?id=51097527, https://openuncensored.com

**Readers revisit consumer policies on AI training.**

Notebookcheck reports that PlayStation’s September policy permits model training on personal information, without specifying which data are used. December emails renewed attention. Anthropic’s consumer policy allows flagged or reported material to be used for improvement despite an opt-out. The clause predates this week’s debate and does not apply to business accounts.  
Sources: https://news.ycombinator.com/item?id=51102198, https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html, https://news.ycombinator.com/item?id=51105698, https://www.anthropic.com/legal/privacy

**A large formal proof library remains unverified.**

An anonymous Lean repository claims major mathematical results. Andrew Sutherland reported five of eight checks passed, one running and two without a verdict. He cautioned that passing a check cannot show that a formal statement means what its name suggests. Suggestions of AI authorship are speculative.  
Sources: https://news.ycombinator.com/item?id=51102377, https://github.com/constantterm/gln, https://math.mit.edu/~drew/gln/

**Readers dispute how to assign responsibility for agent incidents.**

An essay attributes reported incidents to human instructions, rewards or weak containment. Critics say an unintended action can cause harm even when nobody asked for that outcome. These are competing interpretations rather than new incident findings.  
Sources: https://news.ycombinator.com/item?id=51098769, https://emeraldbook.org/news/dec-2526-2/

## In brief

**Shanghai set targets for AI adoption and robots by 2028.**

The city plan calls for 85% agent adoption in key sectors, 20,000 embodied-AI robots in real settings and a ten-trillion-parameter model. It gives no named developer, budget or completion date for the model. The figures are targets.  
Sources: https://www.shanghai.gov.cn/nw12344/20261229/05b8f85283d14f2388db7a39b6034ad9.html, https://casrai.org/news/shanghai-10-trillion-parameter-model-plan-2028

**Delhi High Court set aside a judgment with contradictory citations.**

A lower court had cited one case for two opposing rules in an award of 10.88 million rupees. The High Court inferred AI use from wording and errors and instructed judges to verify details before signing. It named no tool. The decision dated 16 December was uploaded on 29 December.  
Source: https://casrai.org/news/delhi-high-court-ai-written-judgment-set-aside-judge-in-the-loop-2026

**Moore Threads announced a 96 GB graphics card and a 256-chip rack.**

The MTT S180 is rated at 920 GB/s of memory bandwidth. The company also announced a 192 GB inference card and a rack pooling 37 TB. It claims 6% faster Kimi training than an unnamed competitor. These are vendor peak or relative figures, without an independent benchmark, price or shipping date.  
Sources: https://www.tomshardware.com/pc-components/gpus/moore-threads-s180-graphics-card-touts-rtx-5080-class-performance-with-96gb-of-vram-new-high-end-chinese-gpu-promises-to-do-it-all-for-gaming-and-local-ai, https://www.ithome.com/1/048/933.htm, https://www.ithome.com/1/048/915.htm
