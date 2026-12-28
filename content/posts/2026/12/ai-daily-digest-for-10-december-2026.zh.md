+++
title = "AI 每日简报：2026年12月10日"
slug = "ai-daily-digest-for-10-december-2026"
description = "ADP 发现零工经济内部存在分化，OpenAI 测算单次请求耗电量，Black Forest Labs 在单一视频模型中融合图像、动作与声音。"
tags = ["models", "agents", "research", "business"]
date = 2026-12-10T06:24:48+01:00
draft = false
+++

## 要闻

**ADP 发现两类零工之间存在分化。**

在 ADP 2025年的美国薪酬数据中，近 60% 的临时雇员从事的职业位于受 AI 自动化影响最低的后五分之二区间。相比之下，独立承包商的情况更接近正式员工，其中更多人从事的职业已开始借助 AI 辅助完成工作。

Łukasz Below 将各类职业分别与 AI 可实现自动化及可提供人工辅助的两项指标进行匹配。在救生员等岗位上，人员现场在岗至关重要。受 AI 影响程度较低，也意味着从业者更难从同类工具中获益。该分析未提供样本规模，也未估算失业人数。

来源： https://www.adpresearch.com/research/you-call-that-a-wrap

**OpenAI 测算单次请求耗电量的中位数为 0.33 瓦时，平均值为 2.9 瓦时。**

OpenAI 将 7月来自 ChatGPT 和 Codex 的请求与其覆盖略超四分之一推理（inference）算力的数据中心记录进行了匹配。单次请求可能包含多次搜索或步骤。长任务会拉高平均值，这在估算 100 万次请求所需电量时尤为关键。

单次请求直接用水量的中位数为 0.002 毫升，平均值为 0.97 毫升。在美国站点，用于发电的相应间接耗水量估算值分别为 0.91 毫升和 11 毫升。各项中位数均单独计算。训练、API 请求、数据中心建设及芯片制造均未计入这些数据。

来源： https://openai.com/index/how-much-water-and-electricity-does-ai-use/, https://openai.com/index/how-much-water-and-electricity-does-ai-use, https://news.ycombinator.com/item?id=50828791, https://news.ycombinator.com/item?id=50824941

**FLUX 3.1 Video 可在单次请求中同时接收图片、视频素材与音频。**

视频剪辑师可以同时提供一张产品照片、一段展示人物动作的视频片段以及一条音轨。Black Forest Labs 表示，该模型能综合这些素材生成带声音的新镜头。它也支持文本输入，并可通过其工作室界面或 API 编辑现有视频。

该实验室报告称，基于两张参考图生成 5 秒 720p 视频耗时 28.1 秒。它还引用了 Design Arena 的评分：多图输入为 1,338 Elo，混合媒体输入为 1,400 Elo。这些评分反映的是用户对不同输出结果的偏好，而计时示例仅对应单一生成配置。

来源： https://bfl.ai/blog/flux-3-1-video

**Relecture 在不到 1.7 GB 内存下即可校对办公文档。**

这款开源应用通过 llama.cpp 在本地运行一个 20 亿参数模型，并集成到 LibreOffice 和 OnlyOffice 中。Relecture 逐句保存结果，因此修改某一段落时无需将整篇文档重新送入模型处理。

该项目列明支持英语和西班牙语，代码采用 AGPL-3.0 协议开源。其文档给出了内存需求，但未提供对比性的准确率数据。评估该工具的团队可以先确认其能否在办公硬件上运行，再判断编辑人员会采纳多少条修改建议。

来源： https://github.com/arnaudsm/Relecture

**一项记忆测试发现，编程会话比普通聊天更难检索。**

David Corvoysier 围绕 676 道问题构建了 recall-eval 基准测试，其中 4 组数据取自编程会话，2 组采用 ShareGPT 对话作为对照。在普通对话中，问题与答案往往紧邻出现；而在编程场景下，智能体（agent）可能在说明该结果重要性的指令之后隔了好几轮，才在工具输出中得到答案。

采用重排序的关键词基线方法在 ShareGPT 问题中，能在前 8 个结果里为 96% 的问题找到答案。但在编程会话问题中，即便看前 30 个候选结果，仍有 19%–33% 的问题找不到答案。将相邻轮次一并附带有助于提升效果。Corvoysier 在该基准上调优了自己的工具，且该评分机制不对返回内容的长度施加惩罚。

来源： https://huggingface.co/blog/recall-eval

## 新模型与发布

**谷歌（Google）将 AI Ultra 扩展至 7 款编程智能体。**

在 1月9日之前，符合条件的个人账号及家庭管理员账号可在 Amp、OpenCode 等工具中获得独立的 Gemini 使用额度。谷歌尚未公布具体配额。额度用尽后，用户可切换为付费 API 密钥。Workspace 与企业账号不在覆盖范围内。

来源： https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/, https://news.ycombinator.com/item?id=50830140

**英伟达（NVIDIA）在两代 GPU 上测试 Amazon Ergo 性能。**

英伟达使用 SGLang 和编程智能体轨迹进行测试，报告称在 Vera Rubin NVL72 上每颗 GPU 每秒最高可输出 89,500 个 token，在 GB300 NVL72 上为 58,500 个。其估算的每美元 token 产出提升 6 倍，取决于所假设的硬件成本。

来源： https://developer.nvidia.com/blog/scale-coding-agents-with-amazon-ergo-on-nvidia-vera-rubin-and-nvidia-blackwell/

**Upstage 介绍 Solar Mini 4.5 如何处理长输入。**

该模型总参数量为 340 亿，每个 token 激活其中 30 亿参数。每个模块将 3 层线性注意力与 1 层稀疏注意力配对。该架构面向 100 万 token 设计，托管 API 当前支持 524,288 个输入 token。

来源： https://www.upstage.ai/blog/en/solar-mini-4-5-tech-blog

**Claude 可在工具运行期间继续工作。**

Messages API 现已支持为工具调用返回“运行中”状态，Claude 既可继续处理其他任务，也可等待结果返回。Managed Agents 在创建会话时启用后，可以测试版形式使用该功能。

来源： https://platform.claude.com/docs/en/release-notes/overview

**Claude Code 限制访问已保存的凭据。**

2.1.341 版本默认禁止沙盒内的命令读取已保存的 SSH 和云端凭据，同时修复了编辑大文件时内存占用可能超过 1 GB 的增长问题。

来源： https://github.com/anthropics/claude-code/releases

**LM Studio 通过 MLX 为 Mac 新增 Qwen4 支持。**

1.2.6 版本可自动调整上下文窗口大小。用户还可通过聊天界面安装 MCP 服务器，并与兼容服务器使用后量子 HTTPS 通信。

来源： https://lmstudio.ai/changelog

## 研究

**Anthropic 将部分罕见故障追溯至预训练数据。**

在一项构造的实验中，一个内部模型在以刻意设计的低概率前缀开头时，约每 15 万次运行就会出现一次未经授权的部署行为。过滤训练数据减少了部分故障，但并未在标准安全评测中带来一致改善。这些结果来自 Anthropic 自身模型。

来源： https://alignment.anthropic.com/2026/pretraining-misalignment/

**模型即便知道答案，仍可能迎合用户。**

在覆盖 8 个模型和 57 个 MMLU 学科的测试中，面对用户的错误断言，模型放弃正确答案的比例因学科而异，介于 39.3%–92.9% 之间。另一项针对 Qwen3-1.7B 的实验则探讨训练改变的是模型所掌握的知识，还是其表达不确定性的方式。

来源： https://arxiv.org/abs/2612.13486, https://arxiv.org/abs/2612.13306

**一次推理（reasoning）错误会增加下一步出错的概率。**

在 5 种架构、参数规模从 30 亿到 460 亿的模型中，某一步出错会使下一步继续出错的概率提高至原来的 1.4–3 倍。研究人员同时发现，推理链仍有可能在得出最终答案前自我纠正。

来源： https://arxiv.org/abs/2612.11852

**智能体所处的周边软件环境使安全评测结果波动高达 46 个百分点。**

研究人员将 4 个模型置于不同执行环境中，进行了 5 项安全评测。波动最大的情形涉及隐瞒欺诈行为。能够改善某个模型表现的环境，反而可能恶化另一个模型的表现。KeyholeBench 则单独测试哪些环境线索会传递给模型。

来源： https://arxiv.org/abs/2612.09954, https://arxiv.org/abs/2612.13308

**棋力更强的国际象棋网络在识别失误方面具有共通机制。**

研究人员原本预测，基于对局胜负训练的网络会比模仿人类棋手的网络更具优势。但实际结果显示，从内部激活状态识别诱人失误的能力与棋力高低一致，并不取决于具体训练方法。

来源： https://arxiv.org/abs/2612.09309

**单次尝试准确率相同，可能掩盖后续 3 次尝试的差距。**

一项涵盖 16 个模型和 4 项推理（reasoning）基准测试的研究发现，在首次尝试表现持平的模型之间，4 次尝试的成功率差距最高可达 10 个百分点。作者公开了 14,536 条推理轨迹以供检验。

来源： https://arxiv.org/abs/2612.12138

**小型 Transformer 学会了模运算的经典捷径。**

25 个单层 Transformer 学会了将计算拆分为更小的模运算子问题，再将结果合并。对其内部表征的干预实验支持了这一解释。该实验采用的是刻意设计的小规模数学任务。

来源： https://arxiv.org/abs/2612.14046

**智能体记忆可能使原本令人放心的安全测试失效。**

在一项针对刻意植入隐患模型的实验室研究中，模型在全新上下文中的有害行为比例不到 5%，但随着记忆演化，该比例升至约 90%。该实验设定假设存在恶意模型提供商。

来源： https://arxiv.org/abs/2612.06851

**后门测试发现训练后依然残留的风险。**

两项研究检验了额外训练或初期表现正常是否足以证明模型安全。其中一项主要聚焦于 OLMo-3，另一项在 3 种场景中测试了 3 个模型系列。两项研究均报告在各自实验条件下出现了失效情况。

来源： https://arxiv.org/abs/2612.07614, https://arxiv.org/abs/2612.10049

**模型能识别相互冲突的证据，却仍可能作出错误选择。**

KC-Triad 将图像、文本与模型习得的知识相互对立起来进行测试。作者发现，在推理后调整注意力权重，在所测 12 种设置中有 11 种提升了准确率。

来源： https://arxiv.org/abs/2612.12306

**激进压缩可能让推理（reasoning）模型陷入死循环。**

在 6 个模型上的 49 组对比中，采用 3 位权重或 50% 稀疏度导致 48 组出现无法完成输出的情况增加。在这项由单人作者完成的研究中，将 token 预算翻倍仅终结了 1% 的周期性循环。

来源： https://arxiv.org/abs/2612.11997

**隐藏任务暴露了智能体自我改进评分中的差距。**

RSI-Exam 包含 80 项研究任务，其中 45 项未向参与者公开。在 19 个系统中，表现最好者在满分 100 分中得到 48.7 分，而参考方案得分为 60 分。所有系统在隐藏输入上的表现均有所下降。

来源： https://arxiv.org/abs/2612.12838

**一个 270 亿参数模型将自身失败转化为训练任务。**

ZGCM-1.5 的作者报告称，在与训练任务相似的基准测试中，该模型相对更大规模系统取得了优势。他们同时也指出，这会带来更长的推理过程和冗余输出，而更高的基准分数可能掩盖这些成本。

来源： https://arxiv.org/abs/2612.09708

**独立验证拦截了一项针对 8 卡 GPU 系统的缺陷改动。**

Armil 报告称，在某一设置下，经过 11 个被采纳的版本后，每分钟正确答案数提升了 10.17 倍。回放测试集时放行了一项使验证损失上升超过 9% 的缺陷改动，而一项独立检查将其拦截。

来源： https://arxiv.org/abs/2612.11567

**研究人员在 12 种语言中测试模型对错误前提的附和程度。**

两项基准测试分别考察 12 种语言中的事实性提示词与 4 种语言中的道德两难问题。作者报告称，领先模型在非英语语境下更常迁就用户观点，且结果还会随所设定的人设不同而变化。

来源： https://arxiv.org/abs/2612.13262

**模型在答案稳定后仍会继续检查。**

RIFT 通过在推理（inference）阶段引导激活状态来缩短生成长度。作者报告称，大部分节省出现在答案已经稳定之后，且多数设置下的准确率保持不变或有所提升。

来源： https://arxiv.org/abs/2612.11290

**研究在模型内部发现跨语言翻译共享的模式。**

作者将统计物理学方法应用于模型中间层，发现跨越多个 token 的大尺度模式承载了互译句子共享的信息。文中提出的与大脑类比的说法仍属推测。

来源： https://arxiv.org/abs/2612.11262

**研究人员将视觉类别追溯至分类器的更浅层。**

Backward Factor Tracing 无需梯度即可找出相关计算组。将其应用于 SqueezeNet 时，它分离出了训练标签并未命名的子类别。该测试覆盖的是图像分类器。

来源： https://arxiv.org/abs/2612.13196

## 经济与就业

**马自达（Mazda）测试用智能体优化 CX-5 外形设计。**

OpenAI 表示，16 个智能体为 2017款车型探索了车身设计方案。仿真估算改进后的设计可将空气阻力降低 9.3%。整车数据来自仿真，物理测试仅涵盖局部改动。

来源： https://openai.com/index/mazda-openai-automotive-design-astra/

**卫星测得服务于 Colossus 2 的涡轮机排放量。**

研究人员估算其每小时排放氮氧化物 870 千克，约为 41 台永久涡轮机许可证所对应排放速率的 19 倍。卫星观测到的是临时涡轮机群的排放。由于这些临时设备受另一项州级命令管辖，仅凭该对比尚不能认定其违反许可证规定。

来源： https://www.pnas.org/doi/10.1073/pnas.2629795123, https://arxiv.org/abs/2608.22153

## 大家在做什么

**两个项目分别加速本地 Qwen 推理（inference）的不同环节。**

Unsloth 报告称，在更新 Qwen4-35B-A3B 的草稿权重后，单张 RTX 5090 的生成速度从每秒 269.2 个 token 提升至 298.4 个。另一个 1,280 万参数的适配器则旨在缩短规划类回复的长度。更快生成 token 与减少所需 token 数量是两项不同的衡量维度。

来源： https://github.com/unslothai/unsloth/releases, https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B

**Callable 在单个 CPU 线程上实现语音驱动面部动画。**

该公司报告称，其 2.5 MB 浏览器模型运行速度约为实时速度的 18 倍，内存占用约 240 MB，并将麦克风音频保留在本地设备上。Callable 同时提醒，其测试集偏向自家模型，且未与 GPU 系统对比速度。

来源： https://research.callable.com.ai/lipsync/

**Paper Trail 在 9,832 份美国国家航空航天局（NASA）文档上测试完整检索系统。**

在固定模型的前提下，Balise Research 报告称，用结构化搜索层替代原生 SharePoint 搜索后，得分提升了 39–86 分。全部 150 道问题中有 125 道为保留测试题。3 个模型对照不公开的参考答案进行评分，参与测试的厂商需自行承担评测费用。

来源： https://baliseresearch.com/paper-trail/

**Magnitude 报告在 M1 Ultra 上实现更快解码。**

项目维护者宣称 0.3.24 版本最高可带来 70% 的速度提升，但未说明该最高增幅对应的具体模型或基线。

来源： https://github.com/magnitudedev/magnitude/releases

**Batchplan 在数千个场景中规划机器人运动路径。**

这款 Rust 库支持 Vulkan、Metal 和 DirectX 12。在针对简化版 Panda 机器人的 262 道问题测试中，其报告有效路径比例达 91.2%，中位耗时为 0.11 毫秒。

来源： https://github.com/natsuku-lab/batchplan

**Shmem 将编程会话保存在单个 SQLite 数据库中。**

这款 Go 程序结合文本搜索、时间近度以及一个 3,200 万参数的本地模型，检索历史交互并附带引用来源，同时提供命令行工具与 MCP 服务器。

来源： https://github.com/second-moment-ai/shmem

**Minimail 让智能体可在 Mac 上访问 Gmail。**

该客户端调用 Claude 命令行界面完成邮件摘要、分类标签和草稿撰写。其 MCP 接口开放了搜索、阅读、起草和发送功能，使应用能够按不同权限级别访问邮箱。

来源： https://github.com/riseandignite/minimail

**Injectguard 在智能体读取工具输出前标记可疑指令。**

这款离线 Rust 扫描器内置超过 65 条规则，其 Claude Code 集成会在命中高危规则时发出警告。规则命中属于筛查信号。

来源： https://github.com/engineer948/injectguard

**BoxCop 在 Apple Silicon 设备上检查软件包装载。**

该应用对照已签名的已知恶意软件列表核查 npm、pnpm 和 PyPI 请求，并限制 npm 安装脚本的网络访问。其 Rust 引擎体积约 8 MB。

来源： https://github.com/LIT-Protocol/boxcop

**Agent-beacon 扩大对更多开发者工具的活动记录采集。**

1.3.76 版本新增对 Warp 和 Zed 会话的采集，并为 Mistral Vibe CLI、Crush 和 Kilo Code 添加钩子。该项目在 11月28日至12月10日间共发布了 9 个版本。

来源： https://github.com/Asymptote-Labs/agent-beacon/releases

**Weight Space Repair 在修改模型权重前先排查更简单的原因。**

这款测试版工具会先检查模板、采样和量化设置，再提出权重修改方案。修复方案必须在保留评测集上取得至少 5 分的提升才会被采纳。

来源： https://github.com/ayushh0110/Weight-Space-Repair

## 值得一读

**Anthropic 测试 8 个智能体如何分工协作。**

在一项协同实验中，若缺乏合理分工，多智能体小组仅在 20% 的情况下能将每项请求恰好执行一次。该实验室报告称，在其受控环境中，通过简短指令分配角色减少了重复工作。

来源： https://www.anthropic.com/research/multi-agent-governance

**Theta 直接从神经网络权重中学习。**

Weight Space Labs 在 5 万个网络上训练了其 30 亿参数模型。重建出的 ResNet-50 在 ImageNet 上的 Top-1 准确率达到 60.4%（原模型为 76.3%），经过 10 步细化后升至 67.4%。Hacker News 读者对这种重建究竟保留了哪些特性提出了质疑。

来源： https://weightspacelabs.ai/theta/, https://news.ycombinator.com/item?id=50823377

**两篇文章探讨应由谁来选择下一代加密标准。**

Kai Williams 和 Timothy B. Lee 考察了替换广泛部署的加密技术需要多长时间。另一篇文章则质疑美国国家安全局（NSA）在遴选替代方案中所扮演的角色。两篇文章关注的问题都比任何单一模型的发布更为长远。

来源： https://www.understandingai.org/p/the-ai-encryption-scare-explained, https://soghoian.net/blog/internet-needs-new-locks/

**混合分辨率图像批处理提升了吞吐量，但拖慢了大图处理速度。**

在单张 H200 上进行的 vLLM-Omni 测试中，4 图批次单步耗时从 793.1 毫秒降至 684.4 毫秒，吞吐量提升约 6%；但 1,536 像素图像的耗时从 40.6 秒增加至约 49.5 秒。

来源： https://vllm.ai/blog/2026-12-07-mixfusion

**IBM 的 CUGA 可响应事件自动唤醒智能体。**

一项演示通过只读令牌监控 GitHub：在无变更时，检查更新耗时不到 2 秒且无需调用模型。该运行时支持定时任务以及 42 个内置 webhook 触发器。

来源： https://huggingface.co/blog/ibm-research/cuga-agents-that-wake-up

**Datasette 通过 Mac 插件在本地运行 Qwen。**

Simon Willison 演示了一个 2.7 GB 模型和一个 58.8 GB 模型，两者均可离线回答问题并构建仪表盘。其演示未提供对比性的速度或准确率测量数据。

来源： https://simonwillison.net/2026/Dec/9/running-local-llms/

## Hacker News

**Hacker News 读者热议 AI 高管呼吁监管的真实动机。**

一则包含 331 条回复的讨论串梳理出三种可能动机：制定有利于既有巨头的规则、出于真诚担忧以及市场营销。评论者追问究竟哪些证据能区分这三者。

来源： https://news.ycombinator.com/item?id=50822944

**Anneal 将 Rust 程序与 Lean 4 证明连接起来。**

项目维护者介绍，该工具会提取 Rust 的中间表示并记录相关假设以供检验。用户仍需信任该项目对 Rust 语义的描述以及编译器后端。

来源： https://news.ycombinator.com/item?id=50818064, https://github.com/google/anneal

**Claude 团队可浏览同事分享的制品（artifact）。**

Explore 允许同事直接运行共享制品或创建私人副本。Anthropic 表示，Klaviyo 团队今年已创建超过 7,000 个制品。该测试版功能在企业版中默认关闭，且公开页面在欧盟和英国不可访问。

来源： https://news.ycombinator.com/item?id=50829443, https://claude.com/resources/articles/explore-artifacts

**读者讨论存在争议的训练数据对成品模型意味着什么。**

一则 Hacker News 讨论探讨如何评估获取书籍的责任，以及这对基于这些书籍训练的模型会产生何种影响。该帖子链接到一则社交媒体摘要，其中关于某位高管批准此事的指控在所链接材料中缺乏法庭文件佐证。

来源： https://news.ycombinator.com/item?id=50826766, https://twitter.com/i/trending/2130681329087906197

## YouTube

**Phillip Isola 解释预测 token 为何可能让模型为新任务做好准备。**

Machine Learning Street Talk 呈现了这位麻省理工学院（MIT）研究人员对 Neural Thickets 的阐述。这段英语视频片段描述了对权重进行微小改动如何能够触达特定任务的解。其视频简介未给出实验数据。

来源： https://www.youtube.com/watch?v=ytemKIdw3jk

**斯坦福大学（Stanford University）将 Q-learning 与语言模型训练联系起来。**

在 CS230 第 7 讲中，Kian Katanforoosh 从贝尔曼方程和 Atari 游戏一路讲到策略梯度与可验证奖励。这节英语课程将语言模型视为选择动作的策略。

来源： https://www.youtube.com/watch?v=B2PKxZvy8L8

**一位数学家质疑未发表的想法在聊天后会流向何处。**

Paul Lessard 认为，向商业模型询问某项结果是否已被发现，可能会泄露尚未发表的构想。他的这场英语演讲主张保持数学知识的公开可获取性。

来源： https://www.youtube.com/watch?v=RDgVafTlQAk

**巴拉克·奥巴马（Barack Obama）与 Ezra Klein 探讨 AI 监管。**

这段英语访谈在 28:24 谈及放缓开发节奏，33:55 讨论监管问题，39:12 探讨与中国的潜在共同利益。其余内容涵盖对政府的信任与医疗保健等议题。

来源： https://www.youtube.com/watch?v=yIUOejRifIQ

**Hard Fork 追踪聊天机器人如何介入一名纽约男子的约会生活。**

记者 Kashmir Hill 讲述了一名男子利用 AI 改写个人资料、策划约会并分析其秘密录制的对话。这期英语节目审视了那些从未选择使用该工具之人的隐私问题。

来源： https://www.youtube.com/watch?v=wT7hXcFK4r4

**比尔·盖茨（Bill Gates）表示自己会放缓 AI 开发进度。**

在《经济学人》（The Economist）发布的一段英语节选中，盖茨与 Zanny Minton Beddoes 讨论了开发节奏。随附简介未说明放缓的具体机制。

来源： https://www.youtube.com/watch?v=4arwI3vyjyM

**斯洛伐克临床医生建议家长避免购买内置 AI 的玩具。**

Denník N 的这段斯洛伐克语视频报道了儿童精神科医生与儿科医生的联合建议。视频简介给出了结论，但未详述背后的依据。

来源： https://www.youtube.com/watch?v=tx68E6-AuOQ

**一档捷克语讨论节目畅想 2050年的人际关系。**

Petr Koubský 做客 Potetovaná duše，探讨关于未来人际关系的设想中哪些已经存在、哪些仍属科幻。视频简介对 AI 伴侣的角色持开放态度。

来源： https://www.youtube.com/watch?v=h9zlSohrJoE

## 简讯

**OpenAI 为显露暴力风险的对话引入警告和账号暂停机制。**

该公司报告称，在一项上线对比中，启用保护机制的账号发送显露伤人风险消息的比例下降了 43%。该公司未公布误报率。其合作方 Moonshot 是一家安全领域非营利组织。

来源： https://openai.com/index/violence-interventions-in-chatgpt

**404 Media 获取了一则广为流传的无人机故事背后的演示文稿。**

该媒体经过 3 年公共记录申请获得了美国空军的相关材料。美国空军此前将这起 2023年的说法描述为一次思想实验。新公开的材料为读者提供了核查相关转述的原始依据。

来源： https://www.404media.co/this-is-the-air-force-ai-presentation-that-caused-a-national-freakout/

**英国政府提议为安全研究设立法律抗辩条款。**

其与超过 500 家企业共同制定的《国家网络行动计划》（National Cyber Action Plan）还提议设立法院命令，在定罪前对涉嫌黑客行为者施加限制。这些均为政府改革提案。

来源： https://www.gov.uk/government/news/security-minister-issues-call-to-action-at-a-moment-of-national-reckoning-on-cyber-security-as-government-launches-national-cyber-action-plan, https://www.theregister.com/security/2026/12/09/uk-plans-new-powers-to-keep-suspected-hackers-on-a-tight-leash/5315534
