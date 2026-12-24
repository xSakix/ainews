+++
title = "AI 每日简报：2026年12月20日"
slug = "ai-daily-digest-for-20-december-2026"
description = "纽约联邦储备银行测得劳动者失业预期分化，国际清算银行研究人员追踪 AI 相关债务流向，一款鸟类识别模型可在手机上运行。"
tags = ["business", "models", "research", "projects"]
date = 2026-12-20T03:57:43+01:00
draft = false
+++

过去对失业风险看法相近的劳动者，如今给出了不同的判断。在人们尚无法指明 AI 究竟取代了哪些具体岗位之前，这种变化就已经出现在纽约联邦储备银行（New York Fed）的一项调查中。

## 要闻

**处于 AI 敞口较高岗位的美国劳动者，对自身裁员风险的评估高出近 3 个百分点。**

纽约联邦储备银行研究人员将一项月度劳动者调查与衡量 AI 可在各职业中加速哪些任务的指数进行了匹配。2024年之前，AI 敞口高于中位数与低于中位数的劳动者在回答“未来一年内失业的几率”时给出的答案相近。到2026年6月，敞口较高群体对自身失业几率的评估高出近 3 个百分点，相对差距达 28%。

该调查从2013年1月持续至2026年6月。这一差距在大学毕业生和高收入群体中尤为明显。各职业的 AI 敞口分布基本保持稳定，发生变化的是劳动者报告的预期。该调查并未说明雇主是否部署了相关工具或裁撤了岗位。

来源： https://libertystreeteconomics.newyorkfed.org/2026/12/ai-exposure-and-the-rise-of-labor-market-pessimism/

**国际清算银行研究人员追踪发现，保险公司持有 18% 的 AI 相关债务。**

新建数据中心背后的债务由谁持有？国际清算银行（BIS）研究人员估计，银行和私募信贷基金合计持有约 30% 的 AI 相关债务，保险公司持有 18%，投资基金持有 16%。超过六分之一的债务无法追踪到明确持有人。在评估潜在损失将落在何处时，这一信息缺口至关重要。

美国寿险公司购买了以大型科技公司数据中心租约为抵押的证券。这类证券的收益率可能高于承租科技公司的企业债，同时却像其他高评级债务一样仅适用较低的资本计提要求。作者估计，在历史压力情景下，保险业整体初期损失较为温和，但个别机构可能面临更大亏损。这些测算属于作者的个人估计。

来源： https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk

**一款观鸟应用的小模型在野外照片测试中险胜教师模型。**

John Lian 希望识别自己相册中的数百张鸟类照片，又不想把每张图都发给付费 API。他的 WingCLIP-0.3 模型仅有 3,870 万参数，可在浏览器或 iPhone 上运行。在他使用康奈尔大学（Cornell）NABirds 数据集进行的测试中，该模型将正确物种排在第一位的比例达到 86.8%，超过参数量为 3.04 亿的教师模型 BioCLIP-2（86.3%）。

尽管测试图像仅涵盖 401 种北美鸟类，两个模型都必须从 11,167 个物种中作答。Lian 使用独立的 iNaturalist 图像进行了约 30 个 GPU 小时的训练。他没有测量原付费 API 的准确率，专有观鸟模型也未纳入对比。已发布的模型权重采用非商业许可。

来源： https://johnlian.net/posts/wingdex/

**Prime Intellect 发布新模型权重，在 2,840 亿总参数中激活 130 亿参数。**

INTELLECT-4 基于深度求索（DeepSeek）模型构建。Prime Intellect 报告称，该模型在 456 块 B200 GPU 上历时 9 天半，完成了超过 500 万次训练采样（rollout）。在其 DeepSWE 训练评测中，最高推理强度下的首次尝试成功率从 38.0% 升至 56.6%。训练结束时，即便使用较低推理强度设置，其得分也超过了初始最高强度水平，且 token 用量减少三分之一。

该文本模型支持 100 万 token 的上下文窗口。不过，其公布的对比结果使用不同软件运行不同智能体（agent），且每个数据格均取此前已公布分数与新测分数中的较高值；成本估算则来自公式推算。因此，为现有应用选型的读者虽然拿到了可供测试的权重，但仍缺乏针对自身工作负载的受控成本对比。

来源： https://www.primeintellect.ai/blog/intellect-4, https://huggingface.co/PrimeIntellect/INTELLECT-4

**Epoch 最强游戏智能体在 90 局中赢下 15 局，落后于人类顶尖玩家。**

Epoch AI 让 3 个模型通过与人类相同的操作界面游玩《Slay the Spire 2》的 Dread Mode。GPT-6.3 Astra 胜率为 16.67%，谷歌（Google）模型为 6.67%，Anthropic 模型未尝胜绩。数据中人类玩家的平均胜率为 6.10%。研究人员核查的一名主播在 66 局中赢下 23 局，胜率达 34.85%。

每个模型在 6 个角色上都面对相同的 15 种随机开局条件。人类对局并未采用这一固定条件集，且同一玩家的多次尝试彼此相关。此外，一次界面操作失误也可能导致模型对局结束。这些数据仅反映该游戏在持续变动的测试版及特定测试条件下的胜率。

来源： https://epoch.ai/data-insights/slay-the-spire-2-dread-mode

**Meta 发布多流语音学习模型权重。**

GSLM2 将口语语言模型与 SpidR 2.0 编码器结合。该编码器把音频转换为不同抽象层级的离散单元，再由共享模型学习这些信息流如何协同演变。相关模型参数规模从 9,000 万到 65 亿不等，训练数据最多包含 600 万小时语音。

对应论文已于10月31日发表，12月的进展在于以非商业许可开放了模型权重。研究人员报告该模型在 3 项语言任务上取得提升。这些任务检验模型从语音中学到了什么，但并不能证明部署后的语音助手在实际对话中的表现。

来源： https://huggingface.co/facebook/gslm2-6.5b, https://arxiv.org/abs/2611.01143

## 新模型与发布

**IBM 的 Granite Switch 可对刚读过的对话作出评判。** 该预览版将 8B 基础模型、安全适配器与 11 个探针整合进约 9.6B 参数的检查点中，切换模式时可复用对话缓存。IBM 未在模型卡中提供基准测试分数，并呼吁进行应用级测试。

来源： https://huggingface.co/ibm-granite/granite-switch-4.2-preview

**本地运行环境扩大对12月新模型的支持。** Ollama 0.40.25 新增对 MLX 上的 NemoChonk 以及 Muse Glimmer 1.5 的支持。LM Studio 1.2.7 新增对 Glimmer 的支持，并支持 DeepSeek V4.1 的推理（reasoning）与工具调用。Unsloth 测试版在支持新模型系列的同时加入了本地 GRPO 训练，其针对 DeepSeek 给出的 64 GB 数值系将内存与显存合并计算。

来源： https://github.com/ollama/ollama/releases/tag/v0.40.25, https://lmstudio.ai/changelog, https://github.com/unslothai/unsloth/releases/tag/v0.1.939-beta

**llama.cpp 在 Vulkan 上融合专家计算操作。** b13522 版本作者报告称，在 RTX 5090 上测试 8 个混合专家（MoE）模型，生成速度的几何平均提升为 5.6%，提示词处理速度则处于测量误差范围内。后续版本还在 Vulkan 上新增了 bfloat16 乘法，并调整了 CUDA 上的量化模型加载方式。

来源： https://github.com/ggml-org/llama.cpp/releases/tag/b13526, https://github.com/ggml-org/llama.cpp/releases/tag/b13522

**Claude 的 API 可接收来自 MCP 工具的图片。** 一项测试版接口可将工具返回结果中的图像传给模型，使其能够查看返回的图表或截图。OpenAI 则另行介绍了一款营销插件，用于连接品牌规范、客户调研与营销活动工具，其性能示例来自客户。

来源： https://platform.claude.com/docs/en/release-notes/overview, https://openai.com/index/market-beyond-your-means/

## 研究

**学会修改与学会何时停止是两种不同的能力。** 在参数规模最高达 32B 的 6 个模型系列上，模仿训练比仅基于结果的强化学习更能区分有效修改与无意义修改。SkipStop 使用冻结模型判断继续思考是否几乎不再带来变化，作者称在其对比中以几乎相同的准确率减少了 40% 的 token 用量。

来源： https://arxiv.org/abs/2612.21468, https://arxiv.org/abs/2612.25461

**模型存储事实的位置会影响其能否被提取。** 在受控混合架构模型中，增加注意力层数会削弱循环状态对精确答案的影响，但会保留语言和风格信号。在另一项实验中，关联权重更新使 Qwen2.5-1.5B 从按每组 32 条给出的 512 条虚构事实中检索出 504 条。该结果针对的是受控回忆任务。

来源： https://arxiv.org/abs/2612.28608, https://arxiv.org/abs/2612.23547

**模型对用户的描述可能与其实际行为相背离。** 一项研究将告知模型的作者信息与模型从文本中推断出的信息区分开来。一篇立场论文主张，在将信念归因于内部特征之前应先进行行为检验。第三项研究发现，在存在重叠的数据上拟合与测试概念擦除器，会让擦除效果显得比实际情况更彻底。

来源： https://arxiv.org/abs/2612.29034, https://arxiv.org/abs/2612.22864, https://arxiv.org/abs/2612.27328

**回答质量指标检测出了互动指标漏掉的静默模型替换。** 在某服务的 866,527 段公开对话中，在 5% 误报率上限下，回答质量指标标记出 7 次未公开模型替换中的 5 次，互动指标则一次也未发现。替换日期是根据软件历史记录推断的，且用户是否继续对话很难说明其是否察觉了变化。

来源： https://arxiv.org/abs/2612.22758

**评论条数增多可能让人误以为漏洞检测效果更好。** 一项涵盖 7 个模型的研究显示，在限制最多 2 条评论的条件下，提高推理强度使全部 5 个受测模型每匹配一个漏洞的成本都有所上升。将评论与已知漏洞匹配需要人工与模型判断，其中包括两名 AI 评审员。另据 Qodo 报告，在其基准测试中，GPT-5.6 每次代码审查的 token 用量约为 GPT-5.5 的一半，运行速度是后者的 1.5 倍。这两项研究衡量的并非同一类成本。

来源： https://arxiv.org/abs/2612.25690, https://openai.com/business/customer-stories/qodo

**量化与训练效果的结论会随基线变化而改变。** 在 NF4 量化下，Llama-3.1-8B 在 BBQ 基准测试上下降 5.12 分，Qwen2.5-7B 下降 0.83 分，Mistral-7B 则未出现显著下降。在另一项对 PROF-GRPO 的复现中，常规训练基线在 MATH-500 上并未超过原始模型，导致新方法增益的拟议解释未能得到检验。

来源： https://arxiv.org/abs/2612.24159, https://arxiv.org/abs/2612.22800

**预测世界与控制世界所惩罚的误差并不相同。** 在一种损失权重规则下，加入观测预测使 ScienceWorld 中 3 个随机种子的平均成功率下降了 14.05 分。另一项研究测试了 5 个学习得到的世界模型，发现它们看似遵循的物理规律可能反映的是记忆限制或信息在网络中的传递方式。

来源： https://arxiv.org/abs/2612.28456, https://arxiv.org/abs/2612.25794

**人们无需明确地图也能掌握虚拟建筑的结构。** 在一项 35 名成年人穿行 8 个房间的研究中，获得与建筑布局一致规则的受试者掌握了建筑翼区层面的规律，跨越翼区边界会减慢信息提取速度。该证据来自一项小规模人类导航任务。

来源： https://arxiv.org/abs/2612.23308

## 经济与就业

**瑞士研究人员估计 AI 推高了失业率。** 据瑞士广播电视台（SRF）和 swissinfo 报道，在 11 个行业中，失业率从 3.7% 升至 5.2%，作者将其中的 0.8 个百分点归因于生成式 AI。该研究原始论文未能获取，研究人员也承认存在经济放缓因素。在另一篇美国报道中，《商业内幕》（Business Insider）跟踪了 7 名计算机科学专业毕业生，其中一人投出了 400 多份求职申请。这类个案经历无法证明此类求职困境的普遍程度。

来源： https://www.swissinfo.ch/eng/future-of-work/study-ai-is-driving-up-unemployment-in-switzerland/92544490, https://srf.ch/news/wirtschaft/studie-der-kof-ki-verursacht-zusaetzlich-20-000-arbeitslose-in-der-schweiz, https://www.businessinsider.com/computer-science-graduates-job-market-ai-era-2026-12

**英国央行将 AI 支出列为英国经济活动超预期原因之一。** 英国央行（Bank of England）货币政策委员会以 5 比 4 投票决定将政策利率维持在 4%，少数派主张升至 4.25%。会议纪要提及 AI 相关商业服务，但未量化其对经济增长的贡献，并指出能源中断仍是通胀的主要推手。

来源： https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2026/december-2026

**一项模型对比按完成单个任务的成本计价。** Lukas Schwab 12月15日的快照显示，Anthropic 得分最高的模型领先 GPT-6.3 Astra 0.74 个指数点，但单任务成本是后者的 4.3 倍。这一结果取决于所选指数、推理设置和日期。读者对该工作负载是否接近自己的编程场景存在争议。

来源： https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html, https://news.ycombinator.com/item?id=50971112

**一名实名空管员讲述与美国联邦航空管理局（FAA）建议系统的冲突。** Michael Rejent 向美国国会表示，今年秋季数起事件中，SMART 系统的建议与现场判断相抵触。其律师称仓促上线增加了工作负荷。报道还提到有关高空飞行器的早期讨论，但这些讨论并无部署时间表，且其涉及的责任层级与提供拥堵建议的工具截然不同。

来源： https://techcrunch.com/2026/12/19/faa-whistleblower-says-ai-rollout-is-leaving-air-traffic-controllers-confused-and-frustrated/, https://www.handelsblatt.com/politik/international/luftfahrt-us-luftfahrtbehoerde-will-aufgaben-von-fluglotsen-an-ki-uebertragen/100279129.html

**Anthropic 的预训练限制引发许可证抗议与退订承诺。** 开发者发布了排除 Anthropic 授权的 MITNC-1.0 许可证，一项活动也开始征集退订承诺。TechCrunch 报道了 Epic Games 首席执行官 Tim Sweeney 的批评。一名研究人员另行描述了一起误判案例，也有评论者提议为开放模型贡献评测数据。发帖与承诺说明存在抗议声浪，但并不能提供可靠的实际退订数量。

来源： https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/, https://www.businessinsider.com/anthropic-claude-ai-safety-backlash-distillation-china-model-training-2026-12, https://news.ycombinator.com/item?id=50966598, https://news.ycombinator.com/item?id=50970379, https://news.ycombinator.com/item?id=50965083, https://github.com/the-shop/mitnc, https://dumpclaude.com/, https://news.ycombinator.com/item?id=50971192, https://news.ycombinator.com/item?id=50968353, https://news.ycombinator.com/item?id=50960937, https://www.interconnects.ai/p/anthropics-guardrails-against-open

## 大家在做什么

**桌面端推理（inference）项目在不同硬件与提示词条件下报告性能提升。** Loopy 在 RTX 5090 上达到每秒 713.4 个输出 token，采用推测生成，且基于单个提示词 3 次运行的平均值。Actual Computer 发布了本地引擎，为英伟达（NVIDIA）和苹果（Apple）M5 提供新的矩阵运算实现。CDX Fold 宣称可将 Metal 峰值内存降低最高 44.1%。JetBrains 另行报告在 12 GB 显存的 RTX 4070 SUPER 上实现每秒 167 个 token。这些均为开发者在不同条件下的实测结果。

来源： https://github.com/itsthecsguy/loopy, https://github.com/actual-computer/actual-cpp, https://cdxengine.com/fold_en, https://news.ycombinator.com/item?id=50964502, https://blog.jetbrains.com/junie/2026/12/qwen4-35b-junie-local/

**两名开发者让智能体服务更易于检查或托管。** Hindsight 的非官方 Go 移植版实现了 137 条 HTTP 路由中的 102 条以及 39 个 MCP 工具，作者报告其在小型部署中的常驻内存为 59–83 MB，原版则为 429–484 MB。Patchbay 通过单个 Node.js 进程监控会话记录，并在浏览器中展示智能体、辅助工具和提示词。

来源： https://github.com/nkopylov/hindsight-go-port/, https://github.com/ktataa/patchbay

**Freefall 将语音与屏幕输入接入 Mac 桌面智能体。** 该项目将 Swift 菜单栏应用与 Python 规划器分离，并在执行前检查拟议操作。另据 Open WebUI 发布说明，建议升级至 0.14.3 版本以获取安全修复，但说明未列出具体漏洞。

来源： https://github.com/walidboulanouar/freefall, https://github.com/open-webui/open-webui/releases/tag/v0.14.3

**提示词措辞同时改变了网站设计与元器件选型。** Slop Bench 使用单一检查器对 1,100 个生成网站评分，发现 18 项设计技能中有 6 项拉低了一款 Claude 模型的得分。在 96 项模拟电路板设计中，Socket Index 发现加入成本指令后，主导微控制器选择从意法半导体（STMicroelectronics）转向了沁恒微电子（WCH）。两项研究均未衡量真实客户最终的采购情况。

来源： https://github.com/dailydotdev/slop-bench, https://socketindex.com/

**Impulse AI 报告在 15 项高难度 MLE-bench 竞赛中获得 10 枚奖牌。** 该公司还报告在 22 项 Lite 竞赛中获得 19 枚奖牌，但未披露所用模型、算力预算或人工参与程度。由于官方榜单已于4月关闭提交，这一说法不能被视为新获认可的官方榜单成绩。

来源： https://www.impulselabs.ai/

## 值得一读

**跨设备部署大模型面临不同权衡。** 英伟达与 Inferact 工程师在 H200 与 GB200 系统上实现了前向输出一致，但单输出 token 耗时增加了 50.7%–147.9%。AMD 与 vLLM 报告称，在假设每 GPU 小时 1.50 美元的条件下，预填充与解码分离方案可实现每美元 6,310 万 token。另一团队在 8 颗昇腾（Ascend）芯片上，通过在计算步骤间迁移高负载专家副本，将输出吞吐量提升了 7.5%。这些研究使用了不同的模型和指标。

来源： https://vllm.ai/blog/2026-12-18-zero-mismatch-gb200-h200-deepseek-v41, https://vllm.ai/blog/2026-12-16-kimi-k31-pro-di-mi355x, https://vllm.ai/blog/2026-12-18-vllm-ascend-eplb

**Epoch 估计流向中国的无许可芯片进口在全球供应中的占比正在缩小。** 其基于海关数据的估算显示，这一比例从2025年第二季度的 8.83% 降至2026年第三季度的 0.79%。实物进口数据无法涵盖所有形式的远程访问。Tom’s Hardware 报道称，英伟达出台新规要求海外云服务商追踪租户身份，相关条款对出货量的影响尚不确定。

来源： https://epoch.ai/data-insights/china-chip-smuggling-shrinking-share, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidias-new-rules-force-ai-clouds-to-track-who-really-rents-their-ai-gpus-move-targets-chinese-remote-access-risks-shipment-delays

**两篇工程综述将“生成代码”与“完成交付”区分开来。** Latent Space 引用 LinearB 数据指出，智能体提交的拉取请求（PR）等待人工接手的时间是人类的 5.3 倍，30 天内合并率为 32.7%，人类提交的则为 84.4%。Sebastian Raschka 另行开展的硬件测试展示了额外计算的代价：在他的 DGX Spark 上，循环模型执行 1 次、2 次和 3 次前向传播时，解码速度分别为每秒 68.0、48.6 和 37.8 个 token。

来源： https://latent.space/p/top-5-ai-dev-trends-2026/, https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4

**Maciej Cegłowski 追问书面作品过去究竟证明了什么。** 他在报道康奈尔大学一场峰会时指出，雇主、法院和高校历来将一份文档视为某人投入了时间的证明。当文档可以廉价生成时，这些机构便面临核验难题。该文是基于观察展开的论述。

来源： https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm

## Hacker News

**读者围绕实验室决策问责与已发表数学证明展开讨论。** 美国国家公共电台（NPR）报道了 4 名州总检察长提起诉讼中前实验室员工的宣誓证词。在另一场讨论中，数学家 Levent Alpöge 就其在一项 Claude 辅助证明中的行为道歉。他关于模型内部机制的说法属于个人陈述，不同于对数学证明本身的独立核验。

来源： https://news.ycombinator.com/item?id=50964854, https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety, https://news.ycombinator.com/item?id=50969969, https://www.businessinsider.com/levent-alpoge-anthropic-math-apology-2026-12, https://news.ycombinator.com/item?id=50964415

**更快的查找可能把成本转移到存储端。** 谷歌介绍了 Spanner 上的代码图谱，让智能体无需反复读取整个文件即可检索代码结构，读者对这种服务依赖性提出质疑。另有一篇论文报告在单核 CPU 上实现 0.76 ms 的下一 token 预测。有评论者指出完整检索内存需要约 18 GB，上述速度说法仅针对该特定配置。

来源： https://news.ycombinator.com/item?id=50967147, https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner, https://news.ycombinator.com/item?id=50958326, https://arxiv.org/abs/2612.28930

## YouTube

**三场访谈探讨智能体必须做出选择时会发生什么。** Stefania Druga 讨论了同时监管多个并行编程会话带来的负担。Sebastian Risi 介绍了 Picbreeder 中视觉选择最终趋同于蘑菇形态的现象。Chris Watkins 演示了在要求解释之前先逼问“是或否”的答案，如何促使模型为早先的猜测辩护。这些内容均属访谈演示与观点阐述。

来源： https://www.youtube.com/watch?v=vMZJuiriKIc, https://www.youtube.com/watch?v=xXnf5WLL0Ws, https://www.youtube.com/watch?v=reY8fqEvozE

**两场圆桌讨论展望智能体商业前景。** The Cognitive Revolution 聚集了从事个人智能体、语音与软件生产的从业者。11 位 a16z 投资人讨论了他们对2027年硬件工程、科学与成本的预期，后者属于投资人预测。

来源： https://www.youtube.com/watch?v=WaVCW8NSxIY, https://www.youtube.com/watch?v=GYrXuzZLoP4

**监管议题进入英语与斯洛伐克语年终节目。** Institute of Art and Ideas 的一场辩论探讨国家如何对科技公司行使权力。Hard Fork 剖析了英伟达听证会，Center for Humane Technology 则回答了听众提问。在 SME 的《Klik 418》节目中，Ondrej Podstupka 与 Martin Hodás 从 1:35 起讨论了拟议中的 AI 发展制动措施，并从 19:18 起讨论了计算机操控（computer use）。

来源： https://www.youtube.com/watch?v=VG5RQtS3jug, https://www.youtube.com/watch?v=uBNdA_R--KA, https://www.youtube.com/watch?v=GZVwc8Tfa5k, https://www.youtube.com/watch?v=DH01NTO_fLU

**一篇来自尼日利亚的报道关注 AI 辅助结核病筛查。** 《纽约时报》（New York Times）记者 Stephanie Nolen 考察了相关工具能否帮助医护人员筛查更多人。视频简介既未提供诊断准确率，也未说明人群覆盖率，因此实际收益大小尚无定论。

来源： https://www.youtube.com/watch?v=MjXVaKuBuKk

## 简讯

**硬件短缺与产能计划体现在不同的价签上。** Tom’s Hardware 报道称，特斯拉（Tesla）研发晶圆厂的成本估计达 80 亿美元，日本 Unitcom 台式机则搭载翻新 16 GB DDR4 内存条出货，按显卡配置不同，整机售价约在 1,112 至 1,390 美元之间。晶圆厂数字为估算值，台式机售价则对应特定配置。

来源： https://www.tomshardware.com/tech-industry/semiconductors/teslas-r-and-d-terafab-chip-fab-cost-jumps-167-percent-to-usd8-billion-in-under-eight-months-massive-2-million-square-foot-fab-is-larger-than-americas-largest-chip-research-complex, https://www.tomshardware.com/pc-components/ram/memory-shortage-pushes-brand-new-gaming-pcs-to-ship-with-used-ram-unitcom-pairs-a-single-refurbished-16gb-ddr4-stick-with-ryzen-chip-starting-at-usd1-112
