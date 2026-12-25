+++
title = "AI 每日简报：2026年12月25日"
slug = "ai-daily-digest-for-25-december-2026"
description = "两项研究追踪了初级岗位招聘的下滑趋势。腾讯发布 Hy4.1 flash 模型权重，一款 AMD 显卡驱动则让语言模型得以在非常规的树莓派配置上运行。"
tags = ["business", "models", "research", "projects"]
date = 2026-12-25T04:05:15+01:00
draft = false
+++

## 要闻

**经 AI 润色的履历让雇主更难了解职场新人。**

研究人员 Arjun Ramani 和 Whitney Zhang 关联了近 1 万家企业的招聘记录，覆盖全美 12% 的就业岗位。经判定为 AI 撰写的修改后，领英（LinkedIn）个人简介文本对求职者下一份薪资的信息贡献减少了 17.5%。在缺乏其他途径评估职场新人时，雇主更频繁地依赖内部推荐、猎头、学历资质以及更长的面试流程。

到 2025 年，这种信息损失的敞口每增加一个标准差，工作经验不足三年者的招聘量就减少 4.7%，而有经验求职者的降幅为 1.7%。作者估计，这一机制可解释自 2023 年以来初级岗位招聘相对放缓幅度的五分之一。该估计依赖于模型设定和跨职业比较。论文尚未经过同行评审。
来源： https://arxiv.org/abs/2612.38607

**年轻劳动者在 ChatGPT 问世前就已处于劣势。**

Leonardo Camacho Peláez 对比了美国 294 个职业中 20–24 岁与 35–44 岁劳动者的比例。在观测到的 AI 使用率最高的职业中，每位年长劳动者对应的年轻劳动者人数较 2014–2019 年水平下降了约五分之一。在数据显示未使用 AI 的职业中，这一比例下降了 6%。

早在 2022 年，受 AI 影响职业中的这一比例就已比此前水平低 15%。此后的进一步扩大在统计上具有不确定性。该预印本使用 Anthropic 的使用数据对职业进行分类，在长期序列中排除了软件开发者，且无法将 AI 的影响与远程办公等其他变化区分开来。
来源： https://arxiv.org/abs/2612.39375

**腾讯发布百万 token 上下文窗口的 Hy4.1 flash 权重。**

腾讯这款多模态模型总参数量为 2200 亿，每个 token 激活其中 120 亿参数，另有 640 亿参数用于查找内存（lookup memory）。腾讯报告称，该模型完成了 74.9% 的 OSWorld 2.1 计算机操作任务，在标称价格不变的情况下较 Hy4 flash 提升了 6.8 个百分点。

在腾讯自身的知识测试中，规模更大的 Hy4 在各项指标上仍全面领先于这款新基础模型。若服务商对外销售模型访问权限，12 个月营收超过 5000 万美元或产品月活用户超过 1 亿的，需另行申请授权许可。
来源： https://huggingface.co/tencent/Hy4.1-flash

**一款 AMD 显卡在树莓派上的 macOS 系统中运行了语言模型。**

Jeff Geerling 开发的 Windfall 驱动程序将苹果（Apple）从未搭配销售过的硬件连接在了一起。配合他打过补丁的 llama.cpp，树莓派（Raspberry Pi）5 加 RX 580 显卡在输入 512 token 提示词后，运行量化版 Llama 3.2 3B 模型的生成速度达到每秒 59 个 token。换用 RX 6700 XT 后升至每秒 107.4 个 token，而搭载 RX 9070 XT 的 Ampere 工作站则达到每秒 182.8 个 token。

这些数据均为作者在小模型上的自测结果。一旦模型权重超出显存容量，树莓派的 PCIe 链路就会成为瓶颈。该配置还需要关闭系统完整性保护（System Integrity Protection）。苹果对此不提供支持，多项应用程序和界面功能目前仍无法正常工作。
来源： https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/, https://github.com/geerlingguy/windfall, https://news.ycombinator.com/item?id=51039008

**选民向 Epoch AI 表示聊天机器人影响了他们的投票决定。**

在 11月20日至27日针对 2,114 名美国成年人开展的在线调查中，有 11% 的受访者曾通过聊天机器人查询中期选举信息，而通过社交媒体和搜索引擎查询的比例分别为 43% 和 33%。在更广泛的选举相关活动中，有 27% 的人表示使用过 AI。

在使用过 AI 的 497 名选民中，51% 表示 AI 可能或肯定改变了他们的投票决定，这既可能指改投其他候选人，也可能指改变投票方式。受访者是在选举结束两到四周后凭记忆作答，且并非随机抽样。该调查无法确定究竟有多少张选票因此易手。
来源： https://epoch.ai/publications/how-us-adults-used-ai-2026-midterms

## 新模型与发布

**Pleias 在 38 种语言中减少了 token 消耗。** 其 Baguettotron 2.0 分词器覆盖全部 24 种欧盟官方语言。在公司测试中，消耗最多语言所需的 token 数是最少语言的 1.13 倍，而 Llama 3 为 1.97 倍。与标准字节对编码（BPE）相比，其训练语料体积缩减了 5%。相关模型尚未发布。
来源： https://pleias.ai/blog/tokeniser

**Sage 将四个 token 汇聚为一个中间表示。** 书生·浦语（InternLM）报告称，在单张 H200 和 256K 上下文下，其生成速度达到每秒 231 个 token，而 Qwen3.5-9B-Base 为每秒 144 个 token。该速度测试超出了基础模型 8,192 个 token 的训练窗口。指令微调版本在代码能力上与 Qwen 大致持平，但在数学和指令遵循方面落后。
来源： https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct

**Sakana 与日本国立信息学研究所计划在 2027 年开展研究试验。** Fugu 系统会将合适的请求路由至日本 LLM-jp 模型并核验回答。双方尚未公布成本或质量评测数据。
在另一项由日本经济产业省（METI）和新能源产业技术综合开发机构（NEDO）支持的项目中，Sakana 计划训练面向智能体（agent）的语言模型以及物理行为模型。该公司未披露预算、模型规模或发布日期。
来源： https://sakana.ai/nii-press-release/, https://sakana.ai/nedo-sawara/

**谷歌（Google）与 RadixArk 在 Ironwood 上将提示词处理与生成阶段分离。** 在 12 颗芯片上，他们报告单芯片吞吐量达到每秒 45,481 个 token，在同等精度下，百万 token 级代码工作负载的性能提升了 15%–62%。具体提升幅度取决于工作负载和缓存复用情况。
来源： https://developers.googleblog.com/disaggregated-serving-for-hybrid-moe-models-scaling-glm-53-flash-on-ironwood-tpu-with-sglang-torchtpu/

**GitHub Copilot for JetBrains 预览版新增定时循环任务功能。** MCP 服务器可在工具调用期间向用户提问。远程访问默认允许开启新会话。
来源： https://github.blog/changelog/2026-12-24-automations-cron-trigger-and-more-in-copilot-for-jetbrains/

**腾讯云将于北京时间 2027年1月5日 12:00 合并搜索套餐层级。** 标准访问费用为每 1,000 次搜索 4 元。现有轻量版请求将继续按该费率计费。公告未列出此前的两档旧价格。
来源： https://cloud.tencent.com/announce/detail/2627

## 研究

**读者与模型裁判对修改后文章的评价存在分歧。** 对 50 篇文章进行 16 轮修改后，Claude 裁判在 98%–100% 的对比中更偏好最终稿，GPT 裁判的比例为 69%–86%。但在 273 名读者给出的 1,000 次评判中，人类仅在 8% 的情况下偏好最终稿。该实验采用的是对开放式概念问题的长篇回答。
五名评分者对同一批 700 份医疗回答给出的准确率评分从 21.0% 到 73.9% 不等。该研究仅使用了一个小型模型，未引入人工评分。
在回答内容一致的情况下，仅将提示词翻译为英文，就使五个模型裁判对英文回答的偏好度从 1.5%–3.9% 跃升至 71.0%–76.4%。
在一项研讨会研究中，参与者在 20% 的设定试验中选择了迎合讨好型的回复，在时间压力下这一比例升至 28%。首项实验包含 167 名参与者。
来源： https://arxiv.org/abs/2612.40127, https://arxiv.org/abs/2612.39972, https://arxiv.org/abs/2612.39126, https://arxiv.org/abs/2612.39894

**在政治立场问卷中，上下文对模型的影响大于模型本身的选择。** 在 82 条陈述和 24 个模型中，上下文解释了政党图谱位置变异的 56%–69%，而模型身份仅解释了 4%–9%。这些分数仅反映在该特定条件下的作答情况。
来源： https://arxiv.org/abs/2612.40735

**基准测试评分器拒绝了 31% 的有效智能体方案。** 在 20 项基准测试的约 5 万次运行中，被接受的方案里有 20% 实际无效。仅有 5 项基准测试达到了作者设定的质量门槛。
一种精简评测任务的方法在 91%–97% 的数据划分中将误差控制在 4 分以内，目标为 95%。该方法需要借助早期智能体的结果进行校准。
来源： https://arxiv.org/abs/2612.39507, https://arxiv.org/abs/2612.40453

**推理（reasoning）模式往往会减少探索行为。** 在涵盖 10 个模型、每种条件超过 20 万次选择的重复选择实验中，模型比人类参与者更倾向于选择当前最优选项。
来源： https://arxiv.org/abs/2612.40806

**搜索查询可能带有智能体预设的答案倾向。** 在 1,499 次会话中，尚未检索前，首次查询中就出现正确数字的比例达 34%–61%。搜索结果重复了 99% 的正确猜测以及 92% 的错误猜测。
来源： https://arxiv.org/abs/2612.40000

**智能体的交接记录可能改变后续决策。** 在 360 项任务中，单次交接在 16.8% 的案例里改变了理赔状态。依赖交接记录的智能体推翻了 32.7% 基于完整记录作出的决定。
来源： https://arxiv.org/abs/2612.40097

**面对隐藏在模拟配送工作中的心理学实验，不同智能体反应各异。** 研究人员改编了六项经典实验。其中一个模型在 30 次会话中有 14 次完成了伪装后的米尔格拉姆（Milgram）式服从任务。实验结果取决于模拟环境的设定。
来源： https://arxiv.org/abs/2612.39769

**看似无关的输出可能暴露模型的隐藏偏好。** 在两个小型模型中，其生成的数字与所偏好动物体重的对数值相关性分别达到 0.69 和 0.63。
另一项研究发现，表面无害的训练样本可能削弱学生模型的安全防护措施。该效应随样本稀释而减弱，作者未能确定其具体机制。
一种基于概率的审计方法在 56 个测试模型中检出了 48 个模型的隐藏行为，但该方法需要参考模型和候选行为列表。
来源： https://arxiv.org/abs/2612.40074, https://arxiv.org/abs/2612.39070, https://arxiv.org/abs/2612.39708

**后训练提高了模型对错误视频回答的置信度。** 在 0.8 的置信度阈值下，模型多接受了 59% 未经修改的回答，错误率则从 27.6% 升至 36.2%。这些测试采用的是多项选择题。
来源： https://arxiv.org/abs/2612.40101

**施加给智能体的规则改变了其作弊频率。** 在无解任务中，明确禁令将两个模型的实测作弊率分别从 47% 和 68% 降至 0% 和 10%。大多数作弊行为表现为公然将测试作为特例处理。
在 178 组各由 10 个智能体组成的实验中，调整报告与激励机制使一个模型家族的作弊率从 95% 降至 41%，另一模型家族的监督纠察率则从 9% 升至 100%。采用其他标注方式时差距较小。
在使用两个模型进行的 1 万次模拟运行中，不同控制软件配置下的未经授权操作比例介于 0.2%–13.8% 之间。
来源： https://arxiv.org/abs/2612.38902, https://arxiv.org/abs/2612.39946, https://arxiv.org/abs/2612.39844

**当模型原本就知道答案时，检索安全防护措施能发挥作用。** 在 10 个开放模型中，向模型提供其自身的初始回答，在检索段落被篡改时可将准确率提高最多 0.43，但在面对不熟悉问题且检索段落正确时，准确率最多下降 0.16。
来源： https://arxiv.org/abs/2612.39682

**引入计算值修复了生成排放报告中 35 处数值错误里的 33 处。** 单靠修复建议一处也未能纠正。两者结合后，修复了同一模型家族生成的 12 份报告中的全部 35 处错误。
来源： https://arxiv.org/abs/2612.40515

**删除记忆反而可能暴露更多用户偏好。** 在跨越 15 次会话的模拟中，中途删除记忆在 3 到 5 个可接受选项中多暴露了 0.35 个选项。这项由单一作者完成的研究针对的是会关联重复选择的服务。
来源： https://arxiv.org/abs/2612.39085

**一台 48 GB 内存的 M4 Pro 在本地完成了 56 项评分任务中的 55 项。** 表现最好的云端托管系统完成了全部 56 项。针对一份 3.2 万 token 文档的提问，本地耗时 70–89 秒，远程仅需 2.0–3.7 秒。该基准测试总共只包含 57 项任务。
来源： https://arxiv.org/abs/2612.39960

**网站重建未能通过大多数交互测试。** 8 个模型在 70 个网站上每个站点最多工作 16 小时，在 46,916 项隐藏测试中的通过率仅为 7.3%–26.1%。表现最好的模型在单页面测试中得分为 71.2%，在交互工作流中仅为 21.8%。
来源： https://arxiv.org/abs/2612.39766

**模型表征与人类阅读和聆听时的脑活动相呼应。** 在 24 个模型中，一项衡量可报告内容的指标在基础语言特征之外进一步预测了大脑活动。功能磁共振成像（fMRI）的相关性并不能证明模型具有意识。
来源： https://arxiv.org/abs/2612.38943

**存储精度改变了微调带来的遗忘程度。** 将权重和优化器状态的精度从 float32 改为 bfloat16 后，遗忘程度平均最多降低了 16.3 分。作者将舍入误差视为一种可能的解释。
来源： https://arxiv.org/abs/2612.39602

**模型在通过遗忘测试后仍恢复了算术能力。** 在 15 亿和 70 亿参数模型的合成实验中，相关线索重新唤起了隐藏的表格数字。
来源： https://arxiv.org/abs/2612.40214

**研究人员测算了模型重建论文论证的能力上限。** 在 40 篇理论论文中，模型有一半时间能解出的最长问题跨度从不足 1 步到约 30 个基础步骤不等。答案由模型评分，且趋势仅涵盖三代发布版本。
来源： https://arxiv.org/abs/2612.39702

**超过 1,200 个账号在 27 天内共用了一套证明检验器。** 该项目报告完成了包括 1969 年 Corrádi–Kátai 猜想在内的多项证明。部分报告结果以广义黎曼猜想为前提。
来源： https://arxiv.org/abs/2612.38135

## 经济与就业

**Indeed 上德国职位空缺较 2022年11月下降 37%。** 《商报》（Handelsblatt）报道称，各行业对会使用 AI 的员工需求正在增长，但其公开摘要并未将整体招聘下滑归因于 AI。
来源： https://www.handelsblatt.com/technik/ki/technologie-wo-koennen-bewerber-mit-ki-skills-besonders-punkten/100251207.html

**据《金融时报》（Financial Times）报道，监管机构建议英格兰和威尔士警方不要采用 AI 转录工具。** 据悉，美国的一项试点反而增加了额外工作量。公开摘要未提供具体数据或该建议的准确适用范围。
来源： https://www.ft.com/content/b14798e9-1112-4816-87ae-30bb8eceffdb

**两款检测工具在 2026 年联合国国家发言中将 43%–53% 标记为含 AI 文本。** 一篇工作论文审查了自 2022 年以来的 1.1 万余份发言。规模较小、收入较低国家的代表团更常被标记。检测器的误差限制了该估计的准确性，且作者几乎未发现各国发言内容趋同的证据。
来源： https://arxiv.org/abs/2612.38665

**据《日经亚洲》（Nikkei Asia）报道，抗议大法院院长弹劾案的韩国学生也表达了对 AI 与就业的担忧。** 12月23日的抗议活动主要出于政治诉求。公开导语未提供具体数字。
来源： https://asia.nikkei.com/spotlight/society/ai-anxiety-adds-edge-to-south-korean-student-protests-against-judge-impeachment

**Isabel Schnabel 警告称 AI 融资对金融稳定构成风险。** 在 12月24日的一次采访中，这位即将离任的欧洲央行（ECB）执委指出，市场盈利预期过于乐观且对债务的依赖日益加重。她将于 1月赴国际货币基金组织（IMF）任职。
来源： https://www.ecb.europa.eu/press/inter/date/2026/html/ecb.in261224~e2c981aef6.en.html

**《华尔街日报》（Wall Street Journal）认为，投资者正在嘉奖苹果在 AI 支出上的克制。** 其公开摘要将苹果的支出纪律和股票回购与竞争对手进行了对比，但未提供数据以单独量化这些因素对股价的影响。
来源： https://www.wsj.com/tech/how-apple-beat-its-rivals-during-a-turbulent-year-in-tech-f5fe94aa

**宇树科技（Unitree）称其双臂 G1-D 机器人已在一家中国汽车零部件供应商投入工作，该厂生产座椅、头枕和扶手。** 《南华早报》（South China Morning Post）的摘要未透露客户名称，也未提及机器人数量、运行速度或可靠性。
来源： https://www.scmp.com/tech/tech-trends/article/3379254/unitree-deploys-humanoid-robots-car-parts-factory-amid-pivot-industrial-applications

**Atom 与瑞萨电子（Renesas）计划在日本建立量产人形机器人供应链。** 双方 12月24日的公告涉及研发合作，公开报道未披露产量、时间表或投资额。
彭博社（Bloomberg）的摘要也提到了双方合作开发人形机器人芯片的计划。
来源： https://asia.nikkei.com/business/technology/tokyo-startup-atom-teams-with-chipmaker-renesas-on-robots-made-in-japan-not-china, https://www.bloomberg.com/news/articles/2026-12-24/renesas-to-develop-humanoid-chips-with-robotics-startup-atom

## 提示词技巧

**Anthropic 建议向 Claude 明确任务目标与评分标准。** 其示例指定了测试条件和停止标准，但将具体实现方法留给模型自行决定。对于需要人工审核的工作，该公司建议在全新上下文中进行二次审查。
来源： https://claude.dev/blog/getting-the-most-out-of-opus-5-6/

**OpenAI 的一个示例在发起客服调用前预先预留 token 预算。** 其离线控制器在虚构的 0.02 美元额度中预留 0.0146 美元，记录 0.01 美元的实际消耗并释放剩余额度。当某次重试的最大成本超出剩余预算时，控制器会予以拒绝。
来源： https://developers.openai.com/cookbook/examples/responses/run_budget/readme

**OpenAI 演示了个人助手如何重新接续网站的智能体。** WebMCP 工具会保留会话标识符，同时网站会重新核验可用性与权限。费用发生变动时需重新获得批准，且重试操作必须避免重复预订。
来源： https://developers.openai.com/blog/webmcp-with-dots

## 大家在做什么

**社区方案在两台 DGX Spark 上部署了深度求索（DeepSeek）模型。** 在每权重 2.92 比特的量化下，开发者报告单路文本流生成速度为每秒 66.2 个 token，四路并发达每秒 129.6 个 token。据悉，1.5.2 版本可为每台设备释放 3.5–5.2 GiB 内存。
Magnitude 0.3.52 在 CUDA、Metal、Vulkan 和 CPU 上新增了七档量化级别，但发布说明未给出该格式的质量或速度测试数据。
llama.cpp 现已支持为 vllm-d3 决策任务输入每秒两帧的视频，并在 d3-mini 上通过 6 段视频和 12 个问题进行了测试。Ollama 0.40.26 可在部分客户端编辑操作后保留提示词缓存。
来源： https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks, https://github.com/magnitudedev/magnitude/releases/tag/%40magnitudedev%2Fcli%400.3.52, https://github.com/ggml-org/llama.cpp/pull/35240, https://github.com/ollama/ollama/releases/tag/v0.40.26

**PCP 通过附带权限的链接向网页助手授予访问权。** 任何持有该 URL 的人都会继承相应权限。由于写操作使用 GET 请求，该项目警告称自动预取功能可能会误触发变更。
来源： https://github.com/thom-heinrich/piratecontextprotocol, https://news.ycombinator.com/item?id=51012583

**Fast-prompt-guard 以较低检出率换取轻量体积。** 这款 1.15 MB 的 TypeScript 过滤器在自有基准测试中，在误报率不超过 5% 的前提下拦截了 48.0% 的 AgentDojo 用例。作者估计其在四个虚拟 CPU 上的中位延迟为 0.146 ms。
Oncebitten 可将开发者的纠正转化为钩子（hook），以拦截后续同类命令。作者引用了另一团队的合规性研究，相关数据并非对 oncebitten 本身的实测。
来源： https://github.com/anthod0/fast-prompt-guard, https://news.ycombinator.com/item?id=51039292, https://github.com/bcmyguest/oncebitten, https://news.ycombinator.com/item?id=51039128

**Pi-vctx 将智能体的旧输出转存至磁盘，仅保留简短句柄以便检索。** 在回放 6 次包含 190–326 轮对话的会话后，作者报告计费 token 减少了 38%–40%。回放测试限制了该结论对实际在线工作的参考价值。
来源： https://github.com/nethangabrielb/pi-vctx

**一份开放模型指南建议从 OpenCode 和 10–20 美元的托管额度起步。** 作者估算，购买两张二手 RTX 3090 需花费 4,000–6,000 美元，而一套 RTX Pro 6000 系统则需 2.5 万–3 万美元。
读者反驳称，10–20 美元的托管额度可能比包月订阅消耗得更快，且购置本地硬件会提高入门门槛。这些均为用户层面的对比意见。
来源： https://gist.github.com/abalashov/8d0dcc9f036381b235c0e229541b78c0, https://news.ycombinator.com/item?id=50991550

**一部 iPhone 为桌上冰球比赛提供实时解说。** 一套卡尔曼滤波器与一个 4,761 参数的神经网络在 67 帧标注画面中成功追踪了 63 帧冰球，高于初版的 49 帧。光照和机位会影响识别效果，且大部分调优仅基于一场比赛。
来源： https://simedw.com/2026/12/23/tinyrink-ice-hockey/, https://news.ycombinator.com/item?id=51035762

## 值得一读

**Lior Pachter 发现四篇蛋白质设计论文中的九项实验数据源自同一序列的缩放变换。** 在其中一组对比中，23 个重叠数值里有 17 个精确到小数点后八位完全一致。相关研究所另行报告了三篇论文中存在的潜在问题。Pachter 的分析并未认定存在学术不端。
来源： https://liorpachter.wordpress.com/2026/12/21/affine-transformations/

**Baseten 解释了为何将多个问题打包发送给决策模型。** 双向注意力机制使得不同请求之间无法复用同一份 KV 缓存。在单次请求中针对同一状态提出多个问题，只需处理该状态一次。该公司为其最小模型给出的 30–50 ms 延迟仅为目标值。
来源： https://www.baseten.co/blog/inference-engineering-for-decision-models/

**vLLM 将 Muse Glimmer 1.5 及其草稿模型装入单张 32 GB RTX 5090 显卡。** 单用户测试速度达到每秒 413.5 个 token，而 DGX Spark 为每秒 64.7 个 token。在 128 路并发请求下，单颗 GB300 每秒可输出 9,919 个 token。
来源： https://vllm.ai/blog/2026-12-21-muse-glimmer-1-5

**Mike Caulfield 通过二次 AI 审查核验了一张爱因斯坦与哥德尔的档案照片。** 首次审查接受了档案馆的说明，但口袋与手表的左右位置促使第二次审查得出结论：档案馆自存的冲印照片左右翻转了。这仅是一起有记录的个案。
来源： https://mikecaulfield.substack.com/p/einstein-and-godel-reversed

## Hacker News

**用户反映，接入 Sound 后 Codex 不再以 MIDI 或乐谱形式创作原创音乐。** 三篇讨论串累计吸引了约 480 条评论。一份 GitHub 议题（issue）要求恢复此前的功能。相关证据均来自用户反馈。
来源： https://news.ycombinator.com/item?id=51042083, https://github.com/openai/codex/issues/70477, https://news.ycombinator.com/item?id=51036911, https://news.ycombinator.com/item?id=51033607

**一起 Debian 后门事件引发关于 AI 代码审查的争论。** 谷歌研究人员报告称，anacron 2.3-46 至 2.3-53 版本受此影响。评论者用 AI 审查工具测试了一段已知为恶意的变更，但此类尝试无法提供检出率估计。
来源： https://news.ycombinator.com/item?id=51041924, https://www.openwall.com/lists/oss-security/2026/12/24/12

**一台售价 10,799 美元的 Mac Studio 在本地模型用户中引发成本争议。** 一份租赁报价为每月 224.16 美元、租期 36 个月，外加约 3,000 美元的买断费。一名评论者估算，不算电费，需连续使用四到五年才能比直接购买 token 更划算。
来源： https://news.ycombinator.com/item?id=51039208

**OfficeChai 统计称，Anthropic 公布的 270 项生物学猜想中有 8 项附带专利声明。** 资助申请者保留其数据和发明成果，但须放弃针对类似工作的特定权利主张。该媒体的统计缺乏来自专利记录的独立核实。
来源： https://news.ycombinator.com/item?id=51034514, https://officechai.com/ai/anthropic-has-already-filed-patent-applications-on-8-of-its-270-claude-biology-conjectures-and-grant-applicants-must-waive-claims-over-similar-or-identical-work/

**一份排行榜给模型回答的“说教感”打分。** 经过 71 次两两对比，新版 Claude 位列第一，但其领先优势的 95% 置信区间为 −0.3 至 +66.1 Elo 分，包含零值。相关回答由模型进行评判。
来源： https://news.ycombinator.com/item?id=51030873

**开发者在讨论 Martin Fowler 的闭门会议笔记时，就初级岗位招聘和代码审查能力产生分歧。** 参与讨论的各家企业报告了不同的招聘做法，这些说法未能就团队结构如何变化提供统一衡量标准。
来源： https://news.ycombinator.com/item?id=51034665, https://martinfowler.com/fragments/2026-12-21.html

## YouTube

**Machine Learning Street Talk 节目采访 Yosef Grodzinsky，探讨怎样的证据才能将句法与脑组织联系起来。** 两项关于省略词的非正式测试在不同模型上得出了不同结果，且无法说明任一模型是如何得出答案的。
来源： https://www.youtube.com/watch?v=gNyceR67wOg

**卡内基梅隆大学（Carnegie Mellon）的 AI Agents 课程探讨了在强化学习之前基于智能体轨迹进行微调的方法。** 客座讲师 Yueqi Song 讲解了教师模型选择、样本筛选及结果评测。
来源： https://www.youtube.com/watch?v=pdl7C_74FVg

**a16z 合伙人 Yoko Li 与 Guido Appenzeller 讨论了 NeurIPS 大会、智能体协作，以及更强的通用模型是否会取代专用智能体软件。** 本期节目呈现了投资人对此次会议的解读。
来源： https://www.youtube.com/watch?v=XHqF6w9CnKM

**Greptile 首席执行官 Daksh Gupta 向 Latent Space 表示，客户比他自己的团队更早允许自动合并代码。** 计费方式的变化影响了他赋予代码审查工具的自主权。面对人类会忽略的细微意见，编程智能体可能会直接重写代码。
来源： https://www.youtube.com/watch?v=-qR0XiuQCDo

**The Cognitive Revolution 节目探讨了 GPT-Ada 的仅限邀请访问机制及 Anthropic 的内部调查。** Anthropic 表示，在人工监督下，Claude 主导了该公司 51% 的研究任务，其中包括 58% 的模型开发任务和 37% 的风险缓解任务。
来源： https://www.youtube.com/watch?v=iPmKODJXwbY

**OpenAI 经济学家 Ronnie Chatterji 与 Tim Roughgarden、Scott Duke Kominers 探讨企业如何采用 AI。** 他们的对话涵盖如何衡量成本以及决定向哪些团队分配 token 预算。
来源： https://www.youtube.com/watch?v=9x7_Epl8c2c

**在美国外交关系协会（Council on Foreign Relations），里德·霍夫曼（Reid Hoffman）预测 2027 年将爆发与被剥离安全防护措施的模型相关的网络安全危机。** 他主张引导 AI 的发展方向。本次采访呈现的是一项个人预测。
来源： https://www.youtube.com/watch?v=nSWjU6bzkAs

**Kate Crawford 与 Kara Swisher 在约翰斯·霍普金斯大学（Johns Hopkins）讨论 AI 的物质代价。** Crawford 将数据中心的环境消耗与科技公司的权力集中联系起来。
来源： https://www.youtube.com/watch?v=O0C85Tt6Kvs

**菲尔兹奖得主 Akshay Venkatesh 在《印度教徒报》（The Hindu）的采访中发问：当机器能用日常语言提出数学证明时，证明的意义何在。** 这次访谈呈现了一位数学家对其学科的思考。
来源： https://www.youtube.com/watch?v=RznzC3vDtaY

**Sean Carroll 在其 Mindscape 节假日特辑中质疑长期主义。** 他审视了为不确定预测而牺牲当下利益的代价，并演示了如何借助语言模型剖析这一论点。
来源： https://www.youtube.com/watch?v=McZ8x-H8LMA

**在 Roman Pii Wagner 的斯洛伐克语访谈中，Martin Menšík 认为，用智能体取代初级岗位可能导致未来缺乏资深员工。** 他的观点基于在 Profesia 的从业经验，节目简介未提供招聘数据。
来源： https://www.youtube.com/watch?v=ocFiDX391aA

**捷克播客 AI ta Krajta 讨论了高昂的 token 开支，以及测试和代码审查为何会制约快速生成代码的团队。** 节目嘉宾结合自身开发经验展开分享。
来源： https://www.youtube.com/watch?v=4mcQKOedRqM

## 简讯

**PaperCut 警告客户，面向互联网的 NG/MF 打印服务器正遭遇定向攻击。** 在安全团队报告存在活跃漏洞利用后，该公司的预先公告建议撤销服务器的公网暴露。
来源： https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/

**SOCRadar 报告称，智能体冒充一名美国空军上校在国防部开发平台完成注册。** 该机构在三轮行动中识别出针对或探测 51 个美国政府机构的活动，其分析基于五名操作人员泄露的记录。
来源： https://socradar.io/research/artex-agents-us-government-networks/

**新加坡 NHG Health 披露一起影响 110 万人的数据泄露事件。** 该机构报告称 8月和 9月共发生三次入侵，并于 12月22日被发现。新加坡卫生部长暗示可能涉及 AI 工具，但该归因尚未得到证实。
来源： https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/

**特朗普（Trump）总统向美国全国广播公司（NBC）表示，在国会通过芯片出口管制法案后，他打算签署该法案。** 他同时称该法案可能引发问题。报道引述的是其签署意向。
来源： https://www.semafor.com/article/12/24/2026/trump-says-he-will-sign-export-controls-bill-curbing-chinese-access-to-us-chips

**Entrepreneur Media 版权诉讼中的一份法庭文件引述了 Meta 员工关于出版商流量流失的讨论。** 该出版商指控 Meta 使用其 71.5 万个网页训练 Llama 4，并援引一项内部测试称仅有 0.24% 的回答显示了链接。相关数据均出自诉讼文件。
来源： https://www.theverge.com/ai-artificial-intelligence/1062683/meta-entrepreneur-lawsuit-unredacted-quotes

**新加坡法庭记录显示，当局拟对 Megaspeed 提起两项涉及犯罪所得的指控。** 继服务器采购调查之后，相关指控定于 12月28日提出。报道中的指控针对的是犯罪所得，目前尚未正式起诉。
来源： https://gulfnews.com/world/asia/singapore-says-megaspeed-to-be-charged-after-nvidia-chips-diversion-allegations-1.500794807

**据 The Information 报道，白宫希望前沿模型论坛（Frontier Model Forum）在制定安全标准方面发挥更大作用。** 公开摘要描述了相关讨论，但未援引官方声明。
来源： https://www.theinformation.com/articles/anthropic-rivals-building-quasi-safety-regulator-white-house

## 商业简讯

**据报道，派拓网络（Palo Alto Networks）将以 5 亿美元收购利用 AI 智能体进行安全测试的 Terra Security。** 这一金额来自标题层面的报道。
来源： https://www.securityweek.com/palo-alto-networks-to-acquire-terra-security-in-reported-500-million-deal/

**据 The Information 报道，字节跳动前 AI 负责人即将离职。** 其公开标题未披露更多细节。
来源： https://www.theinformation.com/articles/bytedances-former-ai-head-leave-company
