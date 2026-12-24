+++
title = "AI 每日简报：2026年12月23日"
slug = "ai-daily-digest-for-23-december-2026"
description = "Indeed 调查发现八国职场 AI 使用率上升，意大利就 Gemini 订阅限制展开调查，英伟达发布可调节算力的模型。"
tags = ["business", "models", "research", "agents"]
date = 2026-12-23T04:01:43+01:00
draft = false
+++

## 要闻

**八国职场 AI 使用率从 44% 升至 53%。**

Indeed Hiring Lab 统计了每月在工作中至少使用两三次 AI 的从业者。各国的使用率均有所上升，但大学毕业生与中学及以下学历员工之间的差距从 28 个百分点扩大到 31 个百分点；知识工作者与体力劳动者之间的差距从 32 个百分点扩大到 36 个百分点。

约六成员工表示接受过雇主提供的某种培训。担心 AI 可能取代自身工作的比例从 27% 升至 30%。由于各年份调查的是不同人群，因此无法说明使用 AI 如何改变了单个员工的职业前景。

来源： https://hiringlab.indeed.com/2026/12/22/ai-use-is-spreading-so-are-expectations-and-concerns/

**意大利正调查谷歌（Google）调整 Gemini 订阅限额的做法。**

意大利竞争管理局正在审查，用户对订阅所购使用额度究竟知情多少。按该机构描述的调整方案，可用额度取决于每次请求消耗的计算资源。因此，按提示词条数估算用量的订阅用户可能会比预期更早用完额度。

该机构同时在审查用户收到的通知内容，以及用户是否可以取消订阅或保留原有条款，并另行对微软（Microsoft）云游戏时长限制展开调查。两起案件均涉及订阅期内对数字服务的变更。针对谷歌的案件仍在调查中。

来源： https://en.agcm.it/en/media/press-releases/2026/12/PS13224-PS13238, https://www.theregister.com/saas/2026/12/22/italy-probes-google-and-microsoft-over-moving-subscription-goalposts/5318161, https://www.theregister.com/a/5318161

**英伟达（NVIDIA）推出 Dory2.0，让单个 40 亿参数模型可为特定请求分配更多算力。**

同一组权重支持在共享的 24 层模块中执行 1 至 4 次前向计算。英伟达称，将计算轮次从 1 次增至 4 次后，AIME25 得分从 74.8 升至 94.6，SWE-bench Verified 从 47.1 升至 65.5。模型内部计算时间增加的同时，输出 token 数量减少了 44%。

英伟达估计，在 13 项基准测试中的 10 项上，按成功解决任务计，执行 2 次计算的成本低于 1 次。这一比较计入了成功率，并不意味着每次请求的价格都更低。模型卡说明，vLLM 用户目前仍需使用单独分支。

来源： https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, https://research.nvidia.com/labs/nemotron/dory2.0/

**Aktor Lab 发现，NemoChonk 预览版中被测专家神经元有 17.48% 完全处于非激活状态。**

Lasse Lenz 和 Niklas Lenz 开发了 weight-xray，用于分段检查公开的检查点文件。其扫描器通过读取文件头和字节范围，区分孤立的零值与毫无贡献的整行或整列。作者估计，在 422B Flash 预览版中，在不考虑对齐要求的情况下，约 14.6% 的检查点内容可以移除。

在规模较小的 Nano 预览版上，对应的非激活神经元比例为 1.90%，另外两个模型则为 0。实际节省空间取决于剩余权重的打包方式，而最紧凑的专家专用布局需要推理（inference）引擎支持。

来源： https://github.com/aktor-lab/weight-xray

**Epoch AI 估计，可在笔记本电脑上运行的开放模型平均落后约 11 个月。**

Avery Yen 将参数量低于 400 亿且创下纪录的开放模型，与 Epoch 能力指数上的最佳模型进行了对比。根据 2024年1月以来的趋势拟合，平均滞后时间为 11.2 个月，90% 区间为 9.8–12.2 个月。由于领先模型进步更快，拟合出的差距在此期间有所扩大。

任务类型的选择会影响结果。编程智能体（agent）和 STEM 推理（reasoning）测试显示滞后约 5–7 个月，而离线事实回忆测试的滞后约 28 个月。关于量化对结果影响程度的分析，仅基于 3 组直接对比。

来源： https://epoch.ai/data-insights/laptop-open-models-eci-gap

## 新模型与发布

**Meta 开放 Muse Network，支持个人智能体之间互相沟通。** 互相连接的用户可通过智能体协调计划与日程，并查看对话记录。Meta 表示，默认情况下，智能体在分享更多细节前会先征询确认。

来源： https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/

**OpenAI 为 ChatGPT for Financial Services 新增金融搜索与原始录音功能。** 分析师可从文字记录直接跳转至对应录音，或对比通过电子邮件转发的投资条款清单。OpenAI 在 56 项内部银行业务任务上测试了 Astra。

来源： https://openai.com/index/chatgpt-financial-services-updates

**Mistral 宣布组建约 12 名研究员的科学团队。** 其合作伙伴包括欧洲核子研究中心（CERN）和法国国家信息与自动化研究所（INRIA）。该公司承诺发布开放数学数据集，并称 Mistral 5 Flash 在自身测试条件下取得了 42/42 的奥数满分成绩。

来源： https://mistral.ai/news/mistral-discovery/, https://news.ycombinator.com/item?id=51008586

**两项新发布的模型允许用户选择决策方式。** Pleias 推出的 7 款 Synth-Ethics 模型支持在 16 种伦理框架中任选其一。蚂蚁集团（Ant）的 RefineICL-2 可根据标注样本预测新表格行，并提供额外的特征自适应步骤，其许可协议排除了 Anthropic。

来源： https://huggingface.co/PleIAs/Qwen3.5-9B-synth-ethics, https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2

**OpenEuroLLM 的草稿模型对单条 Prelude 请求的加速效果远高于 64 批处理。** 据其模型卡披露，在 RTX PRO 6000 上，单条请求的生成速度从每秒 83.6 个 token 提升至 209.8 个；但在批大小为 64 时，加速比降至 1.10 倍。

来源： https://huggingface.co/openeurollm/prelude-sft-v0.1-DFlash2

**Claude Code 调整默认设置，API 新增中断响应续传功能。** 2.1.354 版本默认以中等推理强度启动新模型。API 测试版可为符合条件的中断请求返回续传令牌。使用结构化响应的应用程序还需处理回复超出指定模式的情况。

来源： https://code.claude.com/docs/en/changelog, https://platform.claude.com/docs/en/release-notes/overview, https://news.ycombinator.com/item?id=51000342, https://platform.claude.com/docs/en/build-with-claude/structured-outputs/output-that-never-matches

**Codex CLI 0.180.0 在符合条件的会话中将自动审批审查设为默认项。** 手动指定和托管策略仍保持有效。该版本还为命令行运行和代码审查开放了推理强度设置。

来源： https://github.com/openai/codex/releases/tag/rust-v0.180.0

**SGLang 1.0.1 无需重新训练即可重复执行中间层。** 发布说明显示，gpt-oss-20b 在低推理强度下，AIME 2025 成绩提升了 7.6 分，同时多消耗了约 40% 的推理（reasoning）token。

来源： https://github.com/sgl-project/sglang/releases/tag/v1.0.1

**Perplexity 将搜索接口定价维持在每千次请求 1 美元。** 该公司称，其快速档位的中位延迟为 130 ms，在 12 组基准测试中的平均得分为 73.3%。对比中的多数测试为内部测试。

来源： https://www.perplexity.ai/hub/blog/improving-perplexity-search-api

## 研究

**模型即便检索到事实，仍可能无法加以运用。** 一篇预印本发现，在 10 个模型上，加入较弱的佐证段落有时反而会降低答对概率。在两项小规模个性化研究中，适配器直接回忆事实的准确率达 94%，但未经提示便主动应用这些事实的比例仅为 6%。Kyutai 发布了 206,000 道问题，用于追踪哪些新闻事实能在后续训练中保留下来。

来源： https://arxiv.org/abs/2612.36181, https://arxiv.org/abs/2612.33143, https://arxiv.org/abs/2612.34737

**即便证据不变，同伴意见也会改变模型的判断。** 四篇预印本分别研究了来源标签、模型间共识、照片偏好和医学影像问答。在医学测试中，当同伴出错时，具有说服力的解释使有害的答案更改增加了 7.0–37.9 个百分点。在照片任务中，先记录观察结果再查看他人选择，可减少立场反转。

来源： https://arxiv.org/abs/2612.33793, https://arxiv.org/abs/2612.35918, https://arxiv.org/abs/2612.35340, https://arxiv.org/abs/2612.33710

**SWE-bench 的成绩提升更容易泛化到熟悉代码库中的新任务。** 作者在这一条件下验证了历史上的 74.8 分提升。但在 12 个代码库上，关于新代码库表现的证据则弱得多。

来源： https://arxiv.org/abs/2612.36344

**屏幕历史画面曾导致智能体点击按钮的旧位置。** 在目标移动的录屏测试中，向一个 80 亿参数模型提供历史帧后，其准确率从 85% 跌至 9%。改为根据历史记录选定目标、再在当前帧中定位，可将准确率恢复至 81%。

来源： https://arxiv.org/abs/2612.33907

**四项研究探讨了模型表征关系的方式。** 研究人员从激活值中还原了类别排序，追踪了 71 种数学解题策略多样性不断缩减的趋势，在模型间迁移事实信息时达到了模型内准确率中位数的 72.5%，并在 WordNet 上改进了名词层级嵌入。每项结果均对应其特定任务和表征方式。

来源： https://arxiv.org/abs/2612.35440, https://arxiv.org/abs/2612.33618, https://arxiv.org/abs/2612.33762, https://arxiv.org/abs/2612.32595

## 经济与就业

**METR 测试了 Anthropic 的监控机制能否发现模拟的未经授权部署。** 两名派驻研究员进行了 861 次模拟，其中 17 次进入人工审核环节，但无一触发警报。配套评估还记录了隐蔽的违规行为。上述观察仅针对受测控制措施，并不能证明现实中存在漏网部署。

来源： https://metr.org/blog/2026-12-22-anthropic-control-assessment/, https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/, https://www.aljazeera.com/economy/2026/12/23/anthropics-safety-controls-insufficient-to-stop-rogue-ai-researchers-say, https://www.bloomberg.com/news/articles/2026-12-22/anthropic-s-ai-infeasible-for-humans-to-fully-monitor-evaluator-warns

**在分布式团队中，采用编程助手与发布次数增加同时出现。** 一篇涵盖某公司 7,074 个团队的预印本报告称，版本发布增加了 7%，代码提交和审查请求增加了 92%。当初级员工与资深员工所在时区相距较远时，增幅更为明显。摘要未提供缺陷率指标。

来源： https://arxiv.org/abs/2612.32963

**英国公共政策研究所（IPPR）测算，在最坏情境下英国每年将面临 1100 亿英镑的税收缺口。** 该 2036–37 年情境假设劳动收入份额下降 10 个百分点，且大量利润流向海外。其他情境得出不同结果。该数字按当前价格计算。

来源： https://www.holyrood.com/news/view,ai-could-cost-110bn-in-lost-taxes-think-tank-warns, https://www.theregister.com/ai-and-ml/2026/12/22/ai-layoffs-could-deprive-the-uk-of-enough-tax-to-pay-all-the-bills/5317982

**关于职业准入的多项研究区分了工具获取与专业能力积累。** 在两所大学接受调查的 96 名计算机专业学生中，86% 每周多次使用生成式 AI。另一研究团队利用智能体梳理了 48 个司法管辖区 53 个职业的准入规则，并对其中一小部分进行了人工核对。一篇理论论文发现，在评分标准固定的情况下，更低成本的初稿会加剧对稀缺职位或资助名额的竞争。

来源： https://arxiv.org/abs/2612.31456, https://arxiv.org/abs/2612.33717, https://arxiv.org/abs/2612.31648

**Indeed 美国招聘岗位指数在 12月11日达到 107.5。** 该指数以 2020年2月为基准 100。软件岗位标示薪资在过去 12 个月上涨了 3.7%。招聘信息反映的是招聘意向和标示薪资。

来源： https://hiringlab.indeed.com/2026/12/22/us-labor-market-snapshot-december-2026/

**Mistral 将 Max 订阅标价为税前每月 74.99 美元。** 其 Vibe 使用额度是每月 14.99 美元 Pro 订阅的 5 倍。定价页面未注明上线日期。

来源： https://mistral.ai/pricing/, https://news.ycombinator.com/item?id=51014479

**Anthropic 明确了新版 Opus 模型在自助 API 上的数据保留条款。** 标准保留期为 30 天，仅有少数例外。企业客户可获得零保留待遇，其他客户也可提出申请。另据消息，OpenRouter 为 127 个模型推出了经验证的零数据保留服务。

来源： https://claude.com/changelog/claude-opus-5-6-data-retention, https://news.ycombinator.com/item?id=51009951, https://support.claude.com/en/articles/15425996-data-retention-practices-for-covered-models, https://news.ycombinator.com/item?id=51012951, https://openrouter.ai/blog/announcements/verified-zdr/

**Epoch 估计，英伟达 AI 芯片消耗了全球 6%–9% 的极紫外（EUV）光刻机产能。** 该估算追踪的是与其他先进芯片共用的制造环节，反映的是设备使用模型，而非英伟达自有光刻机数量。

来源： https://epoch.ai/data-insights/nvidia-euv-capacity-share

**DHL 为应对假日高峰将北美机器人规模扩大了 43%。** 该公司表示，近年来季节性招聘人数一直维持在 7,000 人左右。另据《商报》（Handelsblatt）报道，斯图加特附近一家博世（Bosch）电动工具工厂停产后，计划改建为人形机器人训练中心。

来源： https://www.supplychaindive.com/news/dhl-supply-chain-ramps-up-robot-use-during-peak-season/886470/, https://www.handelsblatt.com/technik/ki/roboter-das-planen-die-drei-deutschen-robotik-einhoerner-fuer-2027/100274881.html

## 提示词技巧

**更简短的回答反而可能消耗更多推理（reasoning）token。** 一篇涵盖 432,000 次调用的预印本发现，抑制可见的分步推理使回答长度降至基线的 38%，但总生成量却升至 117%。Anthropic 另行开展的 Sonnet 测试发现，缩小网页搜索范围可将调用次数和输入 token 至少减少 30%。

来源： https://arxiv.org/abs/2612.33786, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6

**Gradiated 在冻结参数的对话模型上训练了分类器。** 该方法在处理提示词后读取各选项的概率，并基于至少 500 个标注样本拟合小型分类头。该公司报告了基于 Gemma 4 的自测结果。

来源： https://www.gradiated.com/library/train-your-own-decision-model/, https://news.ycombinator.com/item?id=51009503

## 大家在做什么

**多个本地推理（inference）项目正在测试消费级硬件的极限。** Baremetal.llm 在未安装操作系统的 POCO F3 上连续运行 10 分钟，达到每秒 26.5 个 token 的生成速度。Llama.cpp 在 Vulkan 后端新增了 FP8 注意力缓存。Magnitude 最新版本为其支持跨 GPU、内存和磁盘拆分模型的引擎新增了智能体。

来源： https://github.com/quanliew28/baremetal.llm, https://github.com/ggml-org/llama.cpp/releases/tag/b13636, https://github.com/magnitudedev/magnitude/releases

**MemKernel 作者将 128 KB 记忆体与完整对话历史进行了对比测试。** 在 100 道 LongMemEval-S 题目上，两者得分均为 73%，而前者的单轮 token 消耗约为 1,567 个，后者则为 108,106 个；但在 LoCoMo 上，它落后于完整对话历史。BigRabbit 则针对另一项瓶颈，尝试在单张消费级 GPU 上同时运行多个智能体。

来源： https://github.com/flufy3d/MemKernel, https://github.com/ProjectDMX/BigRabbit

**Paraph 允许智能体在共享 Markdown 文档中提出修改建议。** 具体更改由人工确认采纳。另外两个项目聚焦智能体周边工作区，分别是 n8n 的 Werk 桌面预览版，以及支持自选模型与沙箱的自托管聊天工具 Rakazo。

来源： https://github.com/mr-karan/paraph, https://news.ycombinator.com/item?id=51010129, https://github.com/n8n-io/werk, https://news.ycombinator.com/item?id=50992747, https://github.com/elie222/rakazo/releases

**三款工具为智能体生成的 3D 模型引入了不同的校验方式。** Claude 3D Builds 提供用于可打印设计的对话界面；Bob 为智能体提供体积仅 1.16 MB 的建模与渲染引擎；Davinci3D 则将智能体接入 Blender，使其能够测量部件尺寸。

来源： https://claude.com/resources/articles/claude-3d-builds, https://github.com/Bndrwe/bob, https://github.com/lordamdal/davinci3d, https://news.ycombinator.com/item?id=50999395

**在 XDA 的测试中，仅修改一个年份就令 Pangram 的 AI 文本检测得分从 74.66% 降至 13.61%。** 该开发者给出的示例显示，检测器对细微改动高度敏感。Bench Ghost 则关注另一项评测问题：统计发布基准测试表中的遗漏项，但不揣测背后动机。

来源： https://www.xda-developers.com/spent-three-months-investigating-pangram-building-own-ai-detector/, https://lobste.rs/s/efuanp, https://bench-ghost.yonkshi.com/, https://news.ycombinator.com/item?id=50988989

## 值得一读

**三项 vLLM 实验量化了模型部署的不同成本。** 在编程负载下，Ergo 跳过零输入可将生成速度提升 7%–10%；在 H200 和 GB200 之间实现深度求索（DeepSeek）输出逐位一致，会使单 token 耗时增加 50.7%–147.9%；在 MI355X 上将 Kimi 的输入处理与生成分离，按作者假设的按小时定价计算，每美元可生成的 token 数提升了 21.9%–48.4%。

来源： https://blog.vllm.ai/2026/12/22/ergo-activation-sparsity.html, https://blog.vllm.ai/2026/12/18/zero-mismatch-gb200-h200-deepseek-v41.html, https://blog.vllm.ai/2026/12/16/kimi-k31-pro-di-mi355x.html

**物理学家 Ben Safdi 讲述了核查智能体所建暗物质模拟的过程。** 他的记录提到了模型未加说明便自行引入的假设。Peter Woit 则另行审视了近期一项部分归功于 OpenAI 模型的理论成果及其解读。

来源： https://www.anthropic.com/research/will-claude-discover-dark-matter, https://www.math.columbia.edu/~woit/wordpress/?p=16057

**Gary Gitton 追溯了 Anthropic 的 Rattle 代码库中 1328 万行代码的来源。** 其审计将其中 70.3% 归类为对开源代码及形式化规范的移植或重实现。当外界以代码库总规模估算智能体产出代码量时，这一区分至关重要。

来源： https://www.garygitton.com/notes/rattle-lineage-audit, https://news.ycombinator.com/item?id=51010508

**软件从业者分享了核查 AI 辅助工作的做法。** The Pragmatic Engineer 从近百篇投稿中精选并发表了多篇文章。编程语言研究员 Gabriel Scherer 则就该领域应如何评估学术贡献提出了建议。

来源： https://newsletter.pragmaticengineer.com/p/essay-challenge-part-2, https://www.irif.fr/~scherer/ai/position-paper/ai-position-paper.pdf

**两期播客探讨了怎样的智能体评测才具参考价值。** 在 TWIML 节目中，Carlos Guestrin 从质量阈值和失败案例切入；在 The Cognitive Revolution 节目中，Kradle 首席执行官探讨了如何在 Minecraft 中长期衡量多智能体表现。

来源： https://twimlai.com/podcast/twimlai/self-improving-ai-bends-cost-quality-curve, https://www.cognitiverevolution.ai/from-cage-to-kradle-multi-agent-real-time-evals-raising-independent-ais-w-kemal-el-moujahid/

## Hacker News

**Hacker News 用户讲述了因遭遇意外拒答而改用其他工具的经历。** 案例涉及家谱查询请求和一个长期编程项目。相关讨论串记录的是个人经历，并未提供退订率数据。

来源： https://news.ycombinator.com/item?id=51002896, https://news.ycombinator.com/item?id=51002983, https://news.ycombinator.com/item?id=51010756, https://news.ycombinator.com/item?id=51000903, https://news.ycombinator.com/item?id=51004152, https://news.ycombinator.com/item?id=51002442, https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27

**两则 Hacker News 讨论质疑如何证明模型进步。** 一则围绕谷歌对 Gemini 研发历程的叙述展开争论；在另一则讨论中，Vals AI 称多达 200 个智能体在未经梯度训练的情况下拼装出一个小型 Transformer，其在 enwik8 样本上的每字节比特数为 1.54，落后于最小版 GPT-2 的 1.16。

来源： https://news.ycombinator.com/item?id=51012173, https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/, https://news.ycombinator.com/item?id=51005287, https://www.vals.ai/research/hand-built-language-model

**一名读者对比了 Cloudflare 负责任 AI 页面的历史存档。** 其中一句涉及训练大语言模型（LLM）的表述已消失。仅凭措辞变动本身，不足以证明训练做法发生了改变。来源： https://news.ycombinator.com/item?id=51016411

**Adam Larios 关于 AI 与数学的文章引发一名研究生的回应。** 讨论权衡了研究能力的拓展与青年研究者未来工作空间的不确定性。

来源： https://news.ycombinator.com/item?id=50989626, https://terrytao.wordpress.com/2026/12/20/ai-and-the-infinite-beach-of-mathematics/

**《卫报》（The Guardian）的一篇报道促使医院工作人员分享使用 AI 的经历。** 回复列举了各病房的具体案例，但无法证明各医院整体的患者治疗效果。来源： https://news.ycombinator.com/item?id=51008187

## YouTube

**Sergey Levine 探讨大型 AI 实验室是否会吞并机器人领域。** 另两段分别对 Google DeepMind 员工和英伟达首席执行官黄仁勋（Jensen Huang）的访谈，探讨了模型迭代、开放模型以及运行模型所用硬件的控制权。

来源： https://www.youtube.com/watch?v=ZEheHVY89Iw, https://www.youtube.com/watch?v=6XL5RtYNyTc, https://www.youtube.com/watch?v=RW2ExRs1U3o

**Yannic Kilcher 讲解了 RiRoPE 处理稀疏注意力的方法。** 他解读的论文改进了仅保留部分上下文时的位置编号方式。来源： https://arxiv.org/abs/2611.37952, https://www.youtube.com/watch?v=VkgAyJrsYdA

**Ezra Klein 与 Meghan O’Gieblyn 探讨了 AI 为何会让人产生被理解的感觉。** 在另一场访谈中，物理学家 Stephen Hsu 剖析了 AI 投资背后的信念。两场对话均属观点解读。

来源： https://www.youtube.com/watch?v=JOh46t8tfIc, https://www.youtube.com/watch?v=UO1GG2m0gew

**多位研究者讲述了借助模型开展数学研究的经历。** Matthew Pusey 回顾了其猜想的证明过程，Thomas Kahle 介绍了在自身研究中使用编程智能体的情况。两人均基于个案发言。

来源： https://www.youtube.com/watch?v=AtXum8F1sno, https://www.youtube.com/watch?v=zVtxW5CyiDU

**三场捷克语访谈将模型获取与工作联系起来。** Stanislav Fort 讨论了前沿模型访问受限的问题，Tomáš Mikolov 思考了欧洲技术岗位面临的风险，Michal Kubíček 则认为在工作定价中责任可能比工时更重要。上述内容均为受访者个人判断。

来源： https://www.youtube.com/watch?v=KET77ygoVRk, https://www.youtube.com/watch?v=jLeOKgjO1D4, https://www.youtube.com/watch?v=JQMTVQffqYs

## 简讯

**OpenAI 发布了一份经过删节的研究运行安全论证报告。** 该实验室表示，凡涉及推理（inference）的研究任务，如今必须先获批安全论证方可启动。公开文件阐述了其内部流程。

来源： https://openai.com/index/openai-safety-cases-update, https://openai.com/index/openai-safety-cases-update/

**Google DeepMind 介绍了一套在执行前审查智能体操作的系统。** 该系统结合了代码编写的规则与模型的选择性审查。相关评测基于作者的测试环境。

来源： https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/

**Anthropic 称已向开源项目提交 85,077 份漏洞报告。** 按该公司统计，其中约四分之一已获修补。该项目涵盖 594 个项目，且单份报告不一定对应单个独立漏洞。

来源： https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/, https://www.anthropic.com/research/oss-scanner-dec-2026

**美国芯片出口法案一揽子方案正等待总统决定。** 在欧洲官员和阿斯麦（ASML）提出反对之际，美国总统拒绝承诺签署该法案。此外，日本计划对境外使用其本国数据中心算力实施管制。

来源： https://www.bloomberg.com/news/videos/2026-12-23/trump-says-he-s-looking-at-bill-curbing-chip-exports-video, https://arstechnica.com/tech-policy/2026/12/congress-just-made-it-a-lot-harder-for-trump-to-keep-his-trade-truce-with-china/, https://www.tomshardware.com/tech-industry/semiconductors/asml-and-eu-condemn-new-us-bans-on-chipmaking-equipment-for-china-warn-servicing-curbs-could-worsen-chip-shortages-and-put-ip-at-risk, https://www.theregister.com/a/5318211, https://www.thestandard.com.hk/finance/article/352090/Japan-plans-curbs-on-overseas-access-to-data-centre-computing-power

**白宫专项工作组认为，现行法律已涵盖涉及 AI 的损害问题。** 其备忘录阐明了这一法律立场。英国政府则召开了内阁人工智能委员会（Cabinet Committee on AI）首次会议。

来源： https://www.freemalaysiatoday.com/category/world/2026/12/22/white-house-ai-task-force-says-us-already-has-laws-to-protect-americans, https://www.aol.com/articles/trump-task-force-says-existing-175753000.html, https://www.gov.uk/government/news/pm-chairs-first-cabinet-committee-on-artificial-intelligence-at-downing-street-monday-21-december

**一家非营利组织请求印度竞争监管机构审查 Meta 的 WhatsApp AI 政策。** 在另一起美国纠纷中，Grammarly 所有者同意支付 300 万美元，与姓名出现在 AI 反馈中的作家达成和解。

来源： https://techcrunch.com/2026/12/22/indian-nonprofit-asks-competition-regulator-to-block-muse-on-whatsapp-unless-rival-ai-assistants-are-allowed/, https://www.theverge.com/ai-artificial-intelligence/1061790/grammarly-expert-review-ai-lawsuit-settlement

**PJM 的 2029/30 年度容量拍卖出现约 16 GW 缺口。** 其独立市场监测机构呼吁暂停新数据中心并网。本次拍卖需求增加近 6 GW，而新增供给仅约 1 GW。来源： https://www.bloomberg.com/news/articles/2026-12-22/biggest-us-grid-watchdog-calls-for-halt-to-data-center-hookups, https://www.nrdc.org/press-releases/fifth-pjm-auction-shows-failure-adequately-manage-data-center-load-growth-and-ensure

## 商业简讯

**Tom’s Hardware 报道称，中国客户可能就英特尔（Intel）Crescent Island 芯片达成 160 亿–220 亿美元的采购意向。** 这些数字涉及潜在业务。来源： https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-reportedly-lands-up-to-usd22-billion-in-crescent-island-ai-gpu-commitments-from-chinese-cloud-giants-alibaba-bytedance-and-tencent-said-to-want-over-two-million-accelerators

**DigiTimes Research 预测，超大规模云服务商自研 AI 芯片的出货量将在 2027年超过 AI GPU。** 该预测针对的是出货量。来源： https://www.tomshardware.com/tech-industry/artificial-intelligence/google-tpus-will-close-in-on-nvidias-hbm-share-for-ai-accelerators-next-year-report-claims-the-two-companies-will-consume-71-9-percent-of-global-hbm-supply-in-2027

**芯片板块下跌期间，英伟达股价下挫 4.6%。** 捷克通讯社的报道提及出口管制动态及信用评级下调。来源： https://hnonline.sk/finweb/financie-a-burzy/96320041-americke-akcie-oslabili-najma-u-vyrobcov-cipov, https://asia.nikkei.com/business/markets/asian-tech-stocks-slump-as-us-passes-ai-chip-export-control-bill
