+++
title = "AI 每日简报：2026年12月11日"
slug = "ai-daily-digest-for-11-december-2026"
description = "经历一年增长后，Adobe 预计创意订阅营收将趋于停滞。谷歌（Google）发布两款语音转录模型，Ai2 预告下一代 Olmo。"
tags = ["business", "models", "agents", "research"]
date = 2026-12-11T04:05:55+01:00
draft = false
+++

## 要闻

**Adobe 预计创意订阅业务增长将陷入停滞。**

Adobe 的创意产品订阅（包括 Photoshop 和 Premiere Pro）在 2026财年带来 118.9 亿美元营收，同比增长 9%。在周四的财报电话会上，管理层表示预计 2027财年营收将基本持平。最近一个季度该业务仍录得 6% 的增长。

该公司免费产品的月度用户数现已达 1.4 亿，增长 70%。其中有多少人会付费升级仍是未知数。Adobe 表示，AI 驱动产品的营收增长了两倍多，突破 4.5 亿美元。但运行这些功能同样需要成本，管理层预计更高的云服务和推理（inference）成本将使毛利率下降约 1 个百分点。

来源： https://www.sec.gov/Archives/edgar/data/0000796343/000079634326000177/adbeex991q426.htm, https://www.fool.com/earnings/call-transcripts/2026/12/10/adobe-adbe-q4-2026-earnings-call-transcript/

**Anthropic 受访者认为 AI 给自己带来的经济收益大于给他人带来的收益。**

Anthropic 于 10月访谈了 490,074 人。在谈及 AI 对自身经济状况影响的受访者中，76% 表示 AI 对自己有所帮助。但当受访者谈及他人时，超过五分之四的事例描述的都是损失。

这两组百分比统计的对象并不相同。一个人可以讲述多位熟人的经历，而且突出的挫折往往比平淡的工作日更容易被记住。艺术、设计和媒体行业从业者报告个人受损的可能性是其他人的两倍。此次调查为自愿参与，公布的数据无法确定更广泛劳动群体中究竟有多少人收入增加或减少。

来源： https://institute.anthropic.com/your-thoughts-on-ai

**谷歌（Google）分别针对通话和录音发布两款语音转录模型。**

Gemini Transcribe Live 1 可实时处理 88 种语言的语音，谷歌专门针对电话线路常见的 8 kHz 音频进行了调优。另一款模型 Gemini Transcribe 1 支持最长 8 小时的 93 种语言录音，并为每个词返回时间戳。

两款模型均支持输入最多 1,000 个术语，客服团队可借此提供来电者可能提及的产品名称。谷歌引用 Artificial Analysis 的数据称，流式转录的词错误率为 2.6%，录音转录为 2.2%。两项测试的条件并不相同。公告未说明定价和速率限制。

来源： https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/

**Ai2 用 17.8 天在 14 万亿个 token 上训练出下一代 Olmo。**

艾伦人工智能研究所（Allen Institute for AI）使用 3,072 块 Google Cloud TPU v4 芯片，预训练了一个 726 亿参数的模型。每个 token 仅激活其中 41 亿参数，且每 8 层才使用一次常规全注意力机制处理整个序列。

Ai2 称，在训练算力减少约 70% 的情况下，初步评测成绩达到或超过 Olmo 3 32B。该机构公布的基准测试细节很少，且后训练刚刚开始。从事非商业项目的研究人员可申请早期检查点。Ai2 计划于 2027年初公开模型权重、代码和训练数据，届时其他团队将能够验证这一对比结果。

来源： https://allenai.org/blog/google-cloud-neurips, https://huggingface.co/blog/allenai/google-cloud-neurips

**DiffCI 将 58% 的代码变更退回至完整测试套件。**

编程智能体（agent）可能只运行所修改函数的对应测试，从而漏掉调用该函数的其他软件包中的故障。DiffCI Core 通过读取代码变更、依赖图和持续集成配置，在推送代码前建议需要运行哪些测试，也可能建议运行全部测试。

在开发团队的回放测试中，精简后的运行方案仅选取了 2.2% 的测试文件，将测试时间缩短 93%。不过，该子集中的所有变更均不含失败测试，因此耗时数据无法证明这种筛选方式能可靠捕获回归问题。在开发团队对自己项目的另一项检查中，142 次跳过测试的决定里有 1 次漏掉了故障。这款开源工具仅提供建议，最终决定权仍归项目方所有。

来源： https://github.com/DiffCI/core

**Epoch 估计每 GB 缓存容纳的 token 数每年增至原来的 2.3 倍。**

Jason Li 检查了自 2023年7月以来发布的 79 个开放权重模型的配置文件，计算了模型每一层保留先前 token 信息所需的内存量。在 Epoch 的 90% 自助法置信区间内，每 GB 可容纳 token 数的年度提升幅度在 1.9 至 2.7 倍之间。

该计算假设采用 8 位缓存。服务器还需要内存来存放模型权重和临时计算结果，且不同模型的层数各异。采购方不能直接将单台机器的可用上下文长度每年乘以 2.3。这项估计仅反映了维持长对话可用成本中的一部分。

来源： https://epoch.ai/data-insights/context-cache-efficiency-open-models

## 新模型与发布

**Zyphra 测试单次前向传播即可起草并校验代码的模型。**

ZAYA1.5-8B-Diffusion 每次前向传播平均接受 7 个草稿 token 中的 2.2 个。在 Zyphra 的 478 条提示词测试中，当并发请求数达到 128 时，据称其 FP8 解码加速比从 2.1 倍降至 1.4 倍。采用 Apache 2.0 协议的权重已公开，完整报告尚未发布。

来源： https://www.zyphra.com/our-work/zaya1.5-8b-diffusion, https://news.ycombinator.com/item?id=50843159

**Qwen 发布用于生成矢量图形的模型权重。**

Qwen-SVG 面向以 SVG 代码描述的图形绘制任务。Hacker News 用户将其输出与通用 Qwen 模型进行了对比，但仅基于个别示例，并未进行受控对比测试。

来源： https://news.ycombinator.com/item?id=50837516, https://github.com/QwenLM/Qwen-SVG

**两个语音项目发布本地运行权重。**

美团采用 MIT 协议开源的 LongCat-AudioDiT2 模型可生成 24 kHz 的中英文语音。QVAC 采用 Apache 协议开源的 TranscribePsy2 提供 6.27 亿参数版本（支持 25 种欧洲语言）和 2.54 亿参数版本（支持 8 种语言）。

来源： https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B, https://huggingface.co/blog/qvac/transcribepsy2

**英伟达（NVIDIA）列出 7 款 Nemotron 模型背后的 72 个数据集。**

这份清单涵盖预训练及塑造回复风格的后续阶段。英伟达表示，在 Ultra 训练混合数据总计约 20 万亿个 token 中，有 9.1 万亿个来自 Nemotron-CC。

来源： https://huggingface.co/blog/nvidia/open-data-behind-nemotron-models

**Claude Code 支持恢复中断的工作流，Codex 新增插件搜索功能。**

Claude Code 2.1.345 可重启工作流，无需重复执行已完成的智能体任务。Codex 0.177.0 允许云端用户搜索已安装的插件，并在对话与任务之间切换。

来源： https://github.com/anthropics/claude-code/releases, https://github.com/openai/codex/releases

**llama.cpp 新增对 DSpark 的支持。**

版本 b13145 还调整了 DeepSeek41 处理提示词的方式。发布说明提及了一项优化，但未证实所有设备都能获得加速。

来源： https://github.com/ggml-org/llama.cpp/releases

## 研究

**两项研究发现，测试可能高估模型的遗忘程度。**

一个智能体从 13 个经编辑的小模型检查点中的 10 个里恢复出了虚构事实。在 TOFU 基准测试上，另一支团队发现某模型在同时检查全部 20 位作者时未能通过，但在 190 种可能的两两组合中通过了 189 组。两项实验均基于受控数据集。

来源： https://arxiv.org/abs/2612.15395, https://arxiv.org/abs/2612.14433

**模型内部可能已编码正确结论，却仍选择不同答案。**

在 ToMA 测试中，模型有时能正确推断他人的信念，随后的行动却前后矛盾。在 Corr2Cause 上，一个分类器从 Llama 的内部状态中取得了 91.2% 的平衡准确率，而模型本身每次都回答“否”。该分类器基于 4,000 个样本训练而成。

来源： https://arxiv.org/abs/2612.14374, https://arxiv.org/abs/2612.13667

**语言模型在数字频率上与人类相似，但在猜词游戏中表现迥异。**

Pythia-12B 复现了训练语料中的数字频率分布模式。在 As One 游戏中，成对的模型通常在两三轮内就能收敛到同一个词，而人类大约需要 8 轮。两项结果均不能证明模型与人类具有相同的心理过程。

来源： https://arxiv.org/abs/2612.13889, https://arxiv.org/abs/2612.15785

**切换语言会改变评测者能够观察到的结果。**

一篇预印本发现，泰语和泰卢固语的推理（reasoning）所消耗的 token 数量少于简单 token 计数所预测的水平。另一篇报告指出，监控器在英语中标记出了 85%–89% 的有害请求，在卢旺达语中则为 45%–60%。另一项涵盖 17 个模型的研究发现，增加算力对准确率的预测效果比对诚实度的预测效果更可靠。

来源： https://arxiv.org/abs/2612.13913, https://arxiv.org/abs/2612.15628, https://arxiv.org/abs/2612.15899

**两支工程团队在狭窄的测试条件下报告性能提升。**

多达 20 个智能体在 49 小时内构建出一个分子模拟引擎。在选定的蛋白质上，其运行速度达到 OpenMM 的 3.8 至 4.4 倍，此前两个版本曾通过了不够充分的测试。此外，Strata 通过从存储中按需读取部分专家模块，在一台 128 GB 内存的机器上以每秒 30 个 token 的速度运行了一个 188 GB 的模型。

来源： https://arxiv.org/abs/2612.15283, https://arxiv.org/abs/2612.15161

**研究人员测试智能体在多轮步骤中保留信息的能力。**

重新设计搜索智能体的工具在多代迭代中产生的收益并不均衡。LiTe 平均减少了 30% 的内部推理（reasoning）步骤，而 CarryKV 在 120 对合成对话中测试了保留缓存状态是否能准确记住“谁做了什么”。

来源： https://arxiv.org/abs/2612.14010, https://arxiv.org/abs/2612.12902, https://arxiv.org/abs/2612.15230, https://arxiv.org/abs/2612.12575, https://arxiv.org/abs/2612.12618

**机器人研究将预测动作与执行动作区分开来。**

在一项持续学习实验中，动作误差最高上升了 35 倍，而读取预测未来状态的解码器性能退化最多仅为 2.1 倍。另一项研究 EDIT 在运行期间动态调整机器人的控制策略，以补偿传感器或执行器的性能退化。

来源： https://arxiv.org/abs/2612.13298, https://arxiv.org/abs/2612.14417, https://arxiv.org/abs/2612.13645

**让数据再次通过 22 层，效果媲美更大规模的参数扩展。**

在一个 7,000 亿参数模型中，循环复用层仅增加 0.74% 的参数量，但在 3 项智能体基准测试上的表现与参数增加 38% 的设计相当。该对比仅覆盖上述任务，并不能说明两者的运行成本相同。

来源： https://arxiv.org/abs/2612.13385

**分析智能体在 28 个无规律数据集中有 18 个报告了虚假模式。**

统计学提示词和持续更新的假设登记簿各自在 28 次试验中消除了虚假发现。对于人为植入的信号，登记簿找回了 55.6%，而提示词仅找回 13.9%。研究人员全程使用合成数据库。

来源： https://arxiv.org/abs/2612.15333

**三项研究审视基准测试分数究竟衡量了什么。**

即便在视角匹配的情况下，9 个视觉模型仍在 85% 的对比中偏好西方风格的图像呈现。对 5,152 项界面任务的审查发现，任务几乎不需要记忆像素细节。在 AfroBench 上，与单纯依赖自我评估相比，结合多种置信度信号将 Brier 评分上的预测误差降低了 60.3%–92.2%。

来源： https://arxiv.org/abs/2612.15029, https://arxiv.org/abs/2612.16433, https://arxiv.org/abs/2612.12449

**OpenAI 测试分子结构重建能力。**

据 OpenAI 称，在 3 个标准样本上，GPT-6.2 Astra 的重建结果与已入库分辨率的误差在 0.1 埃以内。该公司与 Ligo Biosciences 共同开发了包含 100 项任务的基准测试，并用其测试了自家模型。

来源： https://openai.com/index/reconstructing-molecular-structures-with-ai/

## 经济与就业

**Anthropic 经济学家建模分析 AI 可能如何加速科研。**

作者估计，AI 可能已使 Anthropic 内部的能力提升速度翻倍。他们对截至 2028年的预测取决于研究任务实现自动化的速度，以及剩余人工环节对进度的拖累程度。

来源： https://www.anthropic.com/research/acceleration-in-ai-capabilities

**Spotify 营收增长之际裁员约 400 人。**

《财富》（Fortune）报道称，此次裁员涉及 5% 的员工，2027年可能还会有 250 个岗位受到影响。公司季度营收增长 16% 至 49.7 亿欧元。高管备忘录未明确将裁员与 AI 挂钩。

来源： https://fortune.com/2026/12/10/spotify-is-laying-off-5-of-its-staff-and-another-250-jobs-could-go-in-2027-as-its-co-ceos-confront-the-industrys-biggest-shift-since-piracy/

**Nscale 暂停西弗吉尼亚州数据中心项目。**

报道将这座原定为 Anthropic 建设的数据中心停工归因于融资困难。TechCrunch 称，施工可能会暂停至 2027年，董事会正在考虑出售该项目。是否出售尚未最终决定。

来源： https://hnonline.sk/finweb/zahranicna-ekonomika/96317953-britska-firma-nscale-pozastavuje-vystavbu-datoveho-centra-pre-anthropic-dovodom-su-problemy-s-financovanim, https://techcrunch.com/2026/12/10/nscales-anthropic-data-center-on-hold-as-nvidias-austerity-bites/

**博通（Broadcom）季度 AI 芯片营收达 223 亿美元。**

据公司披露，该项销售额同比增长 245%。博通预计下一财年 AI 产品营收将达 1,250 亿美元，但这一预测取决于未来订单情况。

来源： https://www.theregister.com/systems/2026/12/10/broadcom-thinks-ai-labs-cant-afford-to-run-gpus-because-custom-chips-are-more-efficient/5315779

**英伟达披露财务内部控制存在缺陷。**

该公司 12月9日提交的文件还披露了一张涉及 Megaspeed 的大陪审团传票。调取记录的要求表明存在调查，其结果尚无定论。

来源： https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm

## 大家在做什么

**两款记忆工具采用不同方式处理历史会话。**

Cocomem 通过 SQLite 检索 5 款编程工具的原始日志。Hindsight 1.3.2 则提取事实并结合语义、关键词、图谱和时间检索，同时新增对 Pydantic AI 2.x 的支持。

来源： https://github.com/cocoindex-io/cocomem, https://github.com/hindsightai/hindsight

**RuleCheck 用于测试规则指令，context-mode 用于精简工具输出。**

RuleCheck 对比 Claude Code 在启用与停用项目规则时的运行表现。Context-mode 将完整结果保存在本地搜索索引中，以便智能体按需检索更短的片段。

来源： https://github.com/moelsaka01/rulecheck, https://github.com/mksglu/context-mode

**桌面助手新增本地模型选项。**

Locally Uncensored 3.1.6 在其桌面应用中加入 Qwen4-35B-A3B。macOS 上的 KrewBot 以 Markdown 格式存储记忆，并可跨多家服务商起草邮件。

来源： https://github.com/PurpleDoubleD/locally-uncensored, https://github.com/krewbot-organization/LocalMuse

**Archify 用于绘制系统架构图，a2a-gateway 用于连接智能体。**

Archify 3.3.5 在生成独立 HTML 图表前会先校验结构化数据。这款用 Rust 编写的网关为 Agent2Agent 1.0 客户端提供服务发现和独立用量限制功能。

来源： https://github.com/tt-a1i/archify, https://github.com/csa7mdm/a2a-gateway

**两个 Rust 项目将智能体引入编辑器和终端。**

GoshCoder 可将任务委派给已安装的其他编程智能体。Romacs 0.1.0 用 Rust 管理编辑器缓冲区，并将繁重的 Lisp 任务移交至独立工作进程。

来源： https://github.com/goshitsarch-eng/GoshCoder, https://thanosapollo.org/posts/romacs-intro/

**Dotdot 为旧款 Echo Dot 赋予新用途。** 二代设备可作为语音终端，连接运行本地语音系统或 ChatGPT 语音模式的 Linux 电脑。来源： https://github.com/buddyh/dotdot

## 值得一读

**开发者在 GitLab 议题页面中发现隐藏的智能体指令。**

Mubelotix 将这段文本溯源至 GitLab 19.2，并在多个独立托管站点上发现了相同内容。GitLab 承认推广其命令行工具的措辞过于强硬，并提出了修改方案。

来源： https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/, https://news.ycombinator.com/item?id=50843712

**两项 Rubin 基准测试衡量了不同类型的速度。**

Meta 和英伟达报告称，软件改进先使旧平台上的训练吞吐量翻倍，随后新硬件又将其再翻一倍。另一项 vLLM 测试报告称，在智能体轨迹任务上部署一个 2.78 万亿参数模型时，单块 GPU 吞吐量最高提升至 8.08 倍。

来源： https://pytorch.org/blog/meta-and-nvidia-accelerate-a-muse-spark-open-pretraining-workload-4x-on-vera-rubin-nvl72-with-torchtitan/, https://vllm.ai/blog/2026-12-10-kimi-k31-pro-vera-rubin

**研究人员公开安全评分背后的单次运行记录。**

Hugging Face 和 EvalEval 发布了欧盟一项研究中的 16 项基准测试（共 19 项）。一项自动化实验将检测 F1 分数从 0.6 提升至 63.2，但在陌生任务上提升幅度较小。Latent Space 另行在 1,135 次工具调用上测试了 3 个模型。

来源： https://huggingface.co/blog/evaleval-eu-ai-office, https://www.lesswrong.com/posts/StkNQJqrpQjzswHE2/automated-monitor-researcher-1, https://latent.space/p/decision-models-security/

**一篇文章探讨合成实验遗漏了什么。** 作者将自然数据的约 13 项特征（包括局部性和组合性）与人工示例所保留的模式进行了对比。来源： https://www.lesswrong.com/posts/BXLhEvq9cnQQLCN3M/interpretability-needs-a-model-of-natural-data-structure

**Eugene Spafford 将新报告的漏洞追溯至陈旧的软件决策。**

这位普渡大学（Purdue University）教授认为，AI 辅助审查暴露了数十年来被推迟修复的问题。读者们正在讨论维护者如何消化这些新增报告。

来源： https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf, https://news.ycombinator.com/item?id=50842801

**一位 iOS 开发者探讨智能体需要应用提供什么。** Sam Henri Gold 结合 2024年在《纽约时报》（The New York Times）使用 App Intents 的经验，分析了拟议中的重构对开发者提出了哪些要求。来源： https://samhenri.gold/blog/20261209-rebuild-what-exactly/

**Cloudflare 公开其代码审查流程。** 脚本先将任务拆分再重新汇总，只读审查器对每个单元检查两遍，随后另由独立流程跨文件追踪问题。来源： https://blog.cloudflare.com/new-security-audit-skill/, https://github.com/cloudflare/security-audit-skill

## Hacker News

**开发者对如何衡量生产力存在分歧。**

一家咨询公司称其产出超过以往的 10 倍。另一场讨论则探讨自动化测试能否取代部分拉取请求（pull request）审查。这些案例均来自个别团队。

来源： https://news.ycombinator.com/item?id=50835699, https://news.ycombinator.com/item?id=50780860

**读者审视美国《安全人工智能法案》（SAFE AI Act）提案。** 这项众议院提案将要求部署前进行通知和测试，并为开发者设定新的法律责任。讨论围绕的是尚未通过的拟议立法。来源： https://news.ycombinator.com/item?id=50833479, https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf

**一位谷歌工程师解释离职原因。** 在谷歌工作 14 年后，Jeff Klingner 提及对 AI 军事用途以及能够自我改进的系统的担忧。该文陈述了他的个人离职理由。来源： https://news.ycombinator.com/item?id=50839045, https://whyileftgoogle.ai/

**Open Executive 提供每月 100 美元的托管服务。** 读者质疑企业究竟应将哪些管理决策交由智能体处理。该项目也公开了代码。来源： https://news.ycombinator.com/item?id=50780803, https://openexecutive.ai

## YouTube

**AI Engineer 举办两场代码审查专题分享。**

Google DeepMind 的 Philipp Schmid 演示了使用独立凭据构建拉取请求审查工具；Sonar 的 Andrew Finch 讨论了部署后的检查。视频简介未提供缺陷率对比数据。

来源： https://www.youtube.com/watch?v=8y9S9nh60zQ, https://www.youtube.com/watch?v=c3Zw3I_aowU

**两位创始人探讨智能体如何改变软件工作。**

在 Latent Space 节目中，Lovable 的 Fabian Hedin 解释团队如何在多个并行尝试中做选择；在 No Priors 节目中，Cognition 的 Scott Wu 分享了对工程岗位前景的看法。两人都立足于自身所在行业。

来源： https://www.youtube.com/watch?v=BSh9_j5MtOA, https://www.youtube.com/watch?v=NDv2pe5dN9w

**斯坦福大学（Stanford University）课程结合学习方法与版权问题。**

在两节 CS193T 课程中，Cynthia Bailey 探讨了学生如何利用 AI 练习高难度技能，以及美国版权法如何适用于训练材料。

来源： https://www.youtube.com/watch?v=RMt6D0oxBDg, https://www.youtube.com/watch?v=QCv-HMzsJ9U

**牛津大学（Oxford）研究人员报告友好型聊天机器人错误更多。** 牛津大学互联网研究所（Oxford Internet Institute）的一段视频提及 40 万条回复以及最高多出 30% 的错误。简短介绍提供的细节不足以独立核实该上限数值。来源： https://www.youtube.com/watch?v=4LXsmDZpUjQ

**一档德语视频探讨向新加密标准的过渡。** 在 c’t 3003 节目中，Malte Kirchner 剖析了一项呼吁加速过渡的联合倡议。简介未对其中关于 RSA 的说法给出定论。来源： https://www.youtube.com/watch?v=eOL8i1YAMoM

## 简讯

**Anthropic 修订风险评估，英国研究人员发布指导草案。**

Anthropic 现将自动化 AI 研究的风险评定为“不确定”，将灾难性对齐失效（misalignment）的风险评定为“低”，并将这一调整归因于模型能力提升。英国 AI 安全研究所（UK AI Security Institute）发布了三项供讨论的提案。

来源： https://www.anthropic.com/news/risk-report-updates, https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices

**TensorFlow 随 2.22 版本进入维护阶段。** The Register 报道称，谷歌计划仅提供关键修复和依赖更新，尚未公布停止支持的日期。来源： https://www.theregister.com/ai-and-ml/2026/12/10/pour-one-out-for-tensorflow-as-google-stops-working-on-its-groundbreaking-ml-library/5315937

**数据中心提案面临地方规划与电网审批。**

Tom’s Hardware 报道称，亚利桑那州一座拟建的 6 GW 站点以 7–2 通过了分区规划表决。Data Center Dynamics 报道称，英国并网排队容量达 75.8 GW，在建容量为 1.7 GW。这些数据均来自新闻摘要，且对应不同阶段。

来源： https://www.tomshardware.com/tech-industry/data-centers/spacex-wins-vote-for-controversial-usd50-billion-6-gigawatt-colossus-3-ai-data-center-in-arizona-despite-huge-public-opposition-residents-boo-approval-after-nearly-10-hour-hearing-which-saw-concerns-raised-over-water-power-and-wildlife, https://www.datacenterdynamics.com/en/news/ofgem-uk-data-center-queue-totals-758gw-with-only-17gw-under-construction/

## 后续关注

Ai2 计划于 2027年初发布下一代 Olmo 的权重、数据和代码。
