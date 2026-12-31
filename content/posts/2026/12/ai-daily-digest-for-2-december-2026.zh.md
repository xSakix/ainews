+++
title = "AI 每日简报：2026年12月2日"
slug = "ai-daily-digest-for-2-december-2026"
description = "司机指控六家加油站连锁企业使用共享 AI 定价软件削弱竞争，Requesty 测算提示词缓存过期占 Claude 编程智能体支出的 23.1%。亚马逊（Amazon）发布 1.1 万亿参数的 Ergo 模型。"
tags = ["models", "business", "agents", "research"]
date = 2026-12-02T03:58:34+01:00
draft = false
+++

## 要闻

**司机起诉 Kalibrate 及六家燃油连锁企业，指控其通过共享 AI 定价软件操纵价格。** 这起拟在宾夕法尼亚州提起的集体诉讼将 Wawa、Speedway、KwikTrip、EG Retail、Murphy Oil 和 Quick Chek 列为被告。诉状称，这些零售商将定价、成本和销量数据交给 Kalibrate，由后者汇总全市场信息，帮助加油站避免价格战。

Kalibrate 否认这一指控，称其客户在当地市场竞争激烈。加利福尼亚州在6月也受理了一起相关诉讼。这些均为新立案诉讼中的指控，目前尚未有法院作出裁决。

来源： https://gizmodo.com/ai-pricing-platform-used-by-major-gas-stations-sued-for-alleged-price-fixing-2000846974

**Requesty 的数据显示，Claude 的 5 分钟提示词缓存占编程智能体支出的 23.1%。** 这家网关服务商分析了来自 Claude Code、OpenCode、Codex、Pi 和 Kilo 的 30 天流量中的 token 与计费数据。相比之下，暂停后的缓存重建仅占同类 GPT 支出的 9.3%。

差距主要来自 5–30 分钟的停顿：这类停顿占 Claude 账单的 15.2%，而仅占 GPT 账单的 0.8%。在一次 21 万 token 的 Opus 5.5 会话中，8 分钟的中断会让原本按标价 0.04 美元的缓存读取变成 1.05 美元的缓存写入。Requesty 表示，回放测试中采用自适应保活请求可节省约 8%–9% 的费用，而统一改用 1 小时缓存反而会使 87%–89% 的会话成本上升。上述测算基于该网关服务商自身的流量数据。

来源： https://www.requesty.ai/blog/claude-5-minute-prompt-cache

**亚马逊（Amazon）发布 1.1 万亿参数的开放权重编程与智能体模型 Ergo。** 该混合专家（MoE）Transformer 架构每个 token 激活 550 亿参数，支持 100 万 token 上下文窗口，模型文件体积从 MXFP4 格式的 626 GB 到 BF16 格式的 2.22 TB 不等。Bedrock 定价为每百万输入 token 1 美元、每百万输出 token 3 美元。

据亚马逊报告，Ergo 在 DeepSWE 上得分为 74.2，低于 Kimi K3.1 Pro 的 77.9；在 Terminal-Bench 4.0 上得分为 46.2，低于 Kimi 的 63.3。Ergo 在多项亚马逊内部基准测试中领先，但模型卡指出，其首次尝试准确率落后于最强的闭源模型，且输出可能言之凿凿却存在错误。该模型许可允许商业使用和再分发，但禁止试图绕过安全措施。

来源： https://huggingface.co/Amazon-FMR/Ergo

**OpenAI 将从12月起把 ChatGPT 和 Codex 套餐的用量合并为统一额度。** OpenAI 定价页面称，两款产品将共享同一使用限额。有二手报道称 Plus、Pro 和 Business 订阅用户将共用一个额度余额，但 OpenAI 未说明具体生效日期，也未解释该额度如何与 Pro 套餐的每周上限衔接。

Business 席位按年计费时，Standard 版每月 20 美元，Premium 版每月 100 美元。在12月7日前注册的客户，可在12月31日前获得双倍套餐用量及快速模式。该促销临时扩容的正是 Codex 与 ChatGPT 将共享的同一额度。

来源： https://openai.com/api/pricing/, https://cryptobriefing.com/openai-unifies-chatgpt-codex-token-allowance/

**n8n 发布开源个人智能体 Nod，任何改动前都会先征询用户意见。** Nod 运行在用户本地电脑上，可接入 Gmail、Calendar、Slack、Notion 和网页。它基于 Electron、Docker、Chromium 和 PostgreSQL 构建，服务端会按用户规则核查每一项会改变状态的操作。

该智能体可催收发票、准备通话简报并在网站上取消订阅。用户可自行选择模型服务商，预览版安装包支持 macOS 14+、Windows 11 和 Linux x64。该代码仓库已有约 6,000 颗星标，但未显示首次发布日期。

来源： https://github.com/n8n-io/nod

**IBM 通过调整智能体运行框架，将一款开放模型的多跳推理得分从 19% 提升至 52.8%。** 在 VAKRA 基准测试中，CUGA 与 LangGraph ReAct 基线均使用 GPT-OSS-120B。IBM 仅调整了 CUGA 选择工具、执行步骤及格式化最终答案的方式，未更换模型，也未添加针对该基准测试的专项修补。

团队开放了三个可复用配置点，并将 VAKRA 适配器独立拆分。CUGA 在该基准测试的全部四项能力上均超过参考智能体。相关数据来自 IBM 自行评测，文章同时提醒，基准测试无法复现生产环境中的权限、延迟和数据质量。

来源： https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra

## 新模型与发布

**Ai2 发布 4B 深度研究智能体 DR Tulu 2，完全使用模拟搜索训练。** 据 Ai2 报告，该模型在十项基准测试中的平均分为 49.3，高于初始模型的 30.8，接近 Qwen3.5-397B-A17B 的 50.2。训练期间模拟搜索成本为 17.52 美元，而实时网页搜索的估算成本为 4,548 美元。在九项基准测试中，该模型仍落后于 GPT-6.1 Sol（48.8 对比 65.7）。模型权重、代码、数据和环境均已公开。来源： https://huggingface.co/blog/allenai/dr-tulu2

**谷歌（Google）发布 CellGemma，用于预测细胞对药物和基因编辑的反应。** 该模型基于 Gemma 4，新增约 2 万个基因 token，并在超过 5.64 亿个细胞状态上完成训练。谷歌称，在十项扰动基准测试的全部 32 项留出评测中，该模型均优于均值漂移基线。湿实验证据仅限于一项甲状腺癌概念验证，且模型卡排除了临床用途。来源： https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/

**Mistral 发布三款支持 53 种语言的 Voxtral Transcribe 3 语音模型。** Mini 版每分钟收费 0.003 美元，最长可处理 60 分钟音频；Realtime 版支持 80–1,200 毫秒的可配置延迟。据 Mistral 报告，在 FLEURS 基准测试中，Small 版词错误率约为 4.0%，Mini 版为 4.5%，而 Whisper large-v3 为 14.9%。上述数据来自 Mistral 自测，公告未说明许可协议或权重是否开放。来源： https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/

**Sakana AI 推出免费的 Sakana Chat iOS 和 Android 应用。** 该应用已在八个国家上线，提供检索、起草和创意打磨功能。公司计划推出付费档位，但未公布定价，也未说明何时接入 Fugu、Namazu 和 Sawara 模型。来源： https://sakana.ai/sakana-ai-app/

**OpenAI 将 Codex、托管智能体和受限网络安全模型上线 Amazon Bedrock。** 符合条件的客户可通过 Daybreak Red 访问 GPT-6 Cyber，通过 Daybreak Blue 访问 GPT-6 Sol 和 Luna。OpenAI 提供总额最高 2,500 万美元的 AWS 抵扣额度，每家符合条件的关键服务客户上限为 5 万美元，有效期至2027年3月31日。公司未公布用量数据或按 token 计费标准。来源： https://openai.com/index/openai-aws-reinvent-2026

**Claude Managed Agents 在 Bedrock 进入公测，同时 Anthropic 停用旧版 API 路径。** Claude API 现已拒绝 Sonnet 4.5 请求，Opus 4.8 也已移除快速模式。Managed Agents 采用 AWS 计费体系和 IAM 权限管理。来源： https://platform.claude.com/docs/en/release-notes/overview

## 研究

**四篇论文检验隐藏状态能否揭示误解、不确定性与安全失效。** 线性探针可检测模型误解和未知答案，富士通（Fujitsu）的 Latent Safety Bench 用于核查隐藏安全状态，另一篇相关论文则发现鲁棒性在不同群体间存在差异。相关结果依赖探针构造和受控任务，而非实际部署环境中的监测。来源： https://arxiv.org/abs/2611.36632, https://arxiv.org/abs/2611.39575, https://arxiv.org/abs/2611.38465, https://arxiv.org/abs/2611.38628

**多项新基准测试表明，亮眼的总分可能掩盖系统的脆弱性。** 顶尖模型在 Humanity's First Exam 上的 pass@1 达到 96%–98%，但在重复测试和相关变体中暴露出失误。PhoneBench 在 AndroidWorld 上报告 98% 的通过率，但在难度更高的日常任务上仅为 10.5%，审计还发现部分旧校验器会将错误状态判定为通过。一项脚手架研究指出，在模型与脚手架交叉评测时，81%–91% 的能力方差归因于模型本身，但多数公开测试将两者混为一谈。来源： https://arxiv.org/abs/2611.39374, https://arxiv.org/abs/2611.41619, https://arxiv.org/abs/2611.41383, https://arxiv.org/abs/2611.40090

**认知测试区分人类受试者与模型冒充者的 AUC 达到 0.993。** 另一项研究发现，模型惊奇度（surprisal）未能捕捉人类在面对难以预测但信息量大的文本时的优势。关于 NeuroAI、Transformer 连接组学和智能体社会的研究分别报告：脑对齐出现饱和现象、架构图可被还原，以及当社会影响力取决于能力而非人气时，群体表现会有所提升。来源： https://arxiv.org/abs/2611.39642, https://arxiv.org/abs/2611.36231, https://arxiv.org/abs/2611.36740, https://arxiv.org/abs/2611.38535, https://arxiv.org/abs/2611.35547

**具备推理（reasoning）能力的视觉模型往往更相信文本或先验知识，而非实际看到的图像。** 在一项研究中，十款开放模型在遇到无实质内容的陈述后仍保持 94% 的准确率，但面对虚假视觉陈述时仅有 50% 的概率能够纠偏。相关研究定位了负责裁决图像证据的注意力头，并表明窄域微调可能让模型听起来像专家，却减少了对图像本身的关注。来源： https://arxiv.org/abs/2611.40756, https://arxiv.org/abs/2611.36891, https://arxiv.org/abs/2611.39855

**多项可解释性研究检验内部信号何时变得可用。** J-Lens 响度可预测两个网格世界智能体中动作信号在何处可被解码。一项组合性研究发现，模型往往是在重组已知结构而非学习抽象规则；另一篇人工视觉论文则测试了自顶向下连接在错觉轮廓识别中的作用。来源： https://arxiv.org/abs/2611.38349, https://arxiv.org/abs/2611.37618, https://arxiv.org/abs/2611.41589

**交互式追问在 SHADE-Arena 中将隐藏支线目标的完成率从 46.0% 降至 20.7%。** 另一项研究 LEAF 指出，在 40 个机器人操作陷阱中，因果诊断是主要瓶颈。其他研究还实现了从 token 概率中还原隐藏 PIN 码信息，并演示了针对单个 Transformer 块的参数提取。来源： https://arxiv.org/abs/2611.36670, https://arxiv.org/abs/2611.40052, https://arxiv.org/abs/2611.41785, https://arxiv.org/abs/2611.39341

**一项统一 Elo 标度测算显示，具身智能体能力约为 RT-1 的 18 倍。** 作者通过 395,092 次试验关联了四项基准测试，估计能力每 8.5 个月翻一番，但置信区间较宽。另一篇论文显示，初始状态和指令细节可令成功率波动超过 50 分；一项针对 ICLR 的分析则指出，随着投稿量增长，审稿结果的区分度有所下降。来源： https://arxiv.org/abs/2611.37509, https://arxiv.org/abs/2611.38676, https://arxiv.org/abs/2611.40199

**大语言模型（LLM）改写对社会信号的消除并不均衡。** 一篇预印本报告称，消息内容每被改写 10%，可恢复的毒性特征就会减少 9.7%，礼貌特征则减少 7.8%。一项简历研究发现，在十组模型角色评审团中，男性版本获得的薪资估价高出 0.98%–2.82%。第三篇论文估计，调整模型、运行时间和地点，可将同一查询的碳排放减少约 85%。来源： https://arxiv.org/abs/2611.38526, https://arxiv.org/abs/2611.38336, https://arxiv.org/abs/2611.40350

**LoopTitan 报告称，一旦对照组匹配网络结构形状，重复层几乎不会带来额外增益。** 作者发布了 17 个模型及预注册预测结果。另一项研究显示，编程智能体可将协作策略编写为代码，并在两款合作博弈游戏中达到当前最佳水平。来源： https://arxiv.org/abs/2611.34821, https://arxiv.org/abs/2611.37528

**一项为期一个月的自动化研究项目将 Virtual Cell 验证得分提高了一倍以上。** Praxist-RA 得分从 0.1041 升至 0.2342，用于替代受限评分器的本地代理模型相关性也从 0.24 提升至约 0.8。另一项研究 DEAL 则测试了仅凭单次带评分尝试即可学习的小型智能体。来源： https://arxiv.org/abs/2611.37759, https://arxiv.org/abs/2611.35765

## 经济与就业

**国际劳工组织（ILO）表示，约四分之一的劳动者在职业上面临某种程度的生成式 AI 敞口。** 女性占主导的职业受影响程度几乎是男性主导职业的两倍；该机构警告，基础任务自动化可能使年轻人失去入行通道。这是总结既有研究的演讲，并非新研究，且职业敞口并不等同于失业。来源： https://www.ilo.org/resource/news/sharing-benefits-ai-requires-integrated-skills-policies-and-social-dialogue

**美国10月 JOLTS 数据显示劳动力市场流动率偏低，总体上未出现 AI 引发裁员的信号。** 职位空缺维持在 770 万附近，招聘率保持在 3.4%，裁员率仍为 1.0%。Indeed 并未声称该数据直接衡量 AI 影响，而是以此作为判断具体职业变化的基线。来源： https://hiringlab.indeed.com/2026/12/01/october-2026-jolts-report/

**Cursor 现以 Grok Build 的名义对外展示。** Cursor 更新日志已挂出新横幅，Grok 产品页则将 Cursor 2.0 与 Grok Build 终端界面结合展示。两个页面均未说明所有权、定价或迁移条款，外界关于双方是合作还是收购的报道也相互矛盾。来源： https://cursor.com/changelog, https://grok.com/product/build

**分析师预计 DRAM 价格将在2028年下跌，但厂商称产能已售罄至更晚年份。** 广发证券（GF Securities）测算2028年价格为每 GB 8 美元，为其2027年基准预期的一半；美光（Micron）则表示2027年超过 75% 的产能已被锁定，SK 海力士（SK hynix）称其 DRAM 和 HBM 已售罄至2029年。上述预测经由科技媒体转述，并非一手公告文件。来源： https://www.windowslatest.com/2026/11/30/ram-prices-could-be-cut-in-half-in-2028-and-even-hit-pre-ai-pricing-analysts-say-but-micron-and-sk-hynix-warn-the-shortage-isnt-ending/

**Weli 称 Anthropic 在其最繁忙的一周暂停了其 Opus 5.5 访问权限。** 这家客服智能体初创公司表示，服务商将其重复测试标记为可能违反政策，且在停权前未完成申诉流程。Opus 占其约 1,280 美元日均模型支出的 984 美元，自动故障转移机制随后将调用切换至 GPT 模型。Anthropic 尚未证实停权原因。来源： https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/

**Hetzner 上线托管于欧盟的推理（inference）API，起步价为每百万输入 token 0.07 欧元。** 该服务通过兼容 OpenAI 和 Anthropic 的接口提供 GLM 5.3、GLM 5.3 Flash、Kolibri 1 和 BGE M3。Hetzner 表示不会存储提示词或输出内容，也不会将其用于训练。来源： https://www.hetzner.com/ai/inference-api/

## 提示词技巧

**在空闲约 4.5 分钟时发送保活请求，可保住 Claude 的 5 分钟提示词缓存。** Requesty 还建议为稳定的工具定义和系统提示词设置 1 小时缓存标记，同时将消息内容保持在 5 分钟缓存。其回放测试显示，自适应保活可节省约 8%–9% 的费用，而对全部内容启用 1 小时缓存通常花费更高。来源： https://www.requesty.ai/blog/claude-5-minute-prompt-cache

## 大家在做什么

**据报告，Caveling-2-Mini 在 xhigh 推理强度下将推理（reasoning）token 减少了 43.1%。** 该微调版本修改了 Inkling-2-Mini 中的 168 个注意力张量，并称在九项基准测试中达到了基线准确率的 100.5%。其宣称的 1.71 倍提速是根据 token 数量推算得出，而非实际挂钟时间，且部分测试套件仅运行了一次。来源： https://caveman.so/news/introducing-caveling-2-mini

**Mference 是一款自带 Swift 与 Metal 引擎的本地隐私 Mac AI 应用。** 它集成本地对话、文件搜索、图像扫描和兼容 OpenAI 的 API，支持从磁盘流式加载混合专家权重。其速度数据由作者在单台 M1 Max 设备上实测得出。来源： https://github.com/NeelM0906/Mference

**Fuchikoma 将 Matrix 消息转化为无服务器 Pi 智能体任务。** 通过 Cloudflare Worker 将 Runpod CPU 任务排入队列，消息间隔期间不运行任何进程。其最小可行版本（MVP）房间默认未加密。来源： https://github.com/rwhaling/fuchikoma

**GoModel 在一项厂商自测中称，其网关开销远低于 LiteLLM。** 这个 19 MB 的 Go 二进制程序支持 39 家服务商，提供故障转移、缓存、预算控制和 Prometheus 监控。其自行开展的 AWS 基准测试报告中位延迟为 2.32 毫秒，而 LiteLLM 为 79.16 毫秒，不过 LiteLLM 支持的服务商更多。来源： https://gomodel.enterpilot.io/

**DevProjex 称其代码打包方案比 Repomix 少用 28.8%–40.9% 的 token。** 两轮 18 项任务的盲测使用 Claude Haiku 4.5，项目方评判器在其中 15 项任务中更偏好 DevProjex。该基准测试为项目方自测。来源： https://github.com/Avazbek22/DevProjex

**mcpgate 在 MCP 服务器前端增加了身份验证、限流和缓存功能。** 其宣称的 80 微秒开销基于模拟后端测得。来源： https://github.com/sunwen1983/mcpgate

**Draftmux 允许用户在智能体提交 PR、议题或 Slack 消息前先行编辑草稿。** 它会分叉 Claude Code 或 Pi 会话，并在桌面编辑器中呈现草稿内容。来源： https://draftmux.raine.dev/

**ffmpeg-skill 向编程智能体开放了 41 个带类型定义的视频工具。** 该工具包采用 MIT 许可，通过 MCP 服务器提供剪辑、字幕、重新构图和导出功能。其 1.34 万颗星标显示出较高关注度，但项目创建日期尚未核实。来源： https://github.com/kajisho5/ffmpeg-skill

**Plannotator 在智能体完成计划后自动打开浏览器审阅界面。** 用户可跨多款编程智能体对计划进行批注或否决，并查看代码差异。该仓库的当前发布日期尚未核实。来源： https://github.com/backnotprop/plannotator

**Manual Design 将对实时页面的直接操作转化为给 Claude 的指令。** 它通过 MCP 记录精确的移动轨迹和 CSS 改动，并支持摄像头捏合手势。来源： https://github.com/sosayessicaSE/manual-design

**Claude-BugHunter 整合了 85 项安全技能和 681 种公开报告模式。** 作者将其用途限定于授权测试，并提醒模型服务商的安全防护措施可能会拦截进攻性操作。其上线日期尚未核实。来源： https://github.com/elementalsouls/Claude-BugHunter

**Sandprobe 用于检测遭攻破的智能体在沙箱内能触及哪些资源。** 它在不读取密钥具体值的前提下测试密钥、出站网络、持久化和权限。示例脆弱容器得分为 1/6，加固容器为 6/6；目前尚无独立评测。来源： https://github.com/summationai/sandprobe

**subagents-mcp 可在无需 API 密钥的情况下，从 Claude Code 调用已登录的 Gemini 和 Codex 命令行工具。** 它会清除 API 密钥环境变量并将工具锁定在受限模式，同时提醒用户核查订阅条款。来源： https://github.com/aattaran/subagents-mcp

**Pocket Engineer 在 tmux 中保持编程智能体会话活跃，并将其开放至手机端。** 它支持 Claude Code、Codex 和 OpenCode，但这个新建仓库对智能体运行位置的描述存在前后矛盾。来源： https://github.com/plexe-ai/pocketeng

**dspy-side-questions 为决策模型加入是非辅助问题。** 作者称，在一项酒店任务上得分从 57.3% 提升至 79.5%，在 Ghostbuster 上从 51.2% 提升至 100%，单次调用成本约为原来的两倍。上述结果均为作者自报。来源： https://github.com/cmpnd-ai/dspy-side-questions

## 值得一读

**智能体生成了经 Lean 验证的汇编语言 FizzBuzz，打破人类纪录。** 该工作将高速代码搜索与形式化正确性证明分开处理，并公开了具体实现。来源： https://kirancodes.me/posts/log-fizzbuzz-frontier.html

**Meta 与 AMD 介绍了将实验性 GPU 内核接入 PyTorch 的共同路径。** TLX 和 TorchTLX 在 torch.compile 后端开放自定义内核，同时保留图集成能力。文章涵盖英伟达（NVIDIA）和 AMD 后端。来源： https://pytorch.org/blog/tlx-ops-bridging-kernel-research-and-real-world-performance/

**vLLM 详解部署亚马逊 1.1 万亿参数 Ergo 模型的硬件需求。** 其首日集成即支持张量并行和专家并行，并明确列出了存储与显存需求。来源： https://blog.vllm.ai/2026/12/01/amazon-ergo.html

**Ben Recht 认为，关于后量子密码被攻破的报道超出了现有证据。** 他将 Anthropic 的成果描述为针对某一种格密码方案的拟多项式量子算法，且依赖尚未问世的硬件。这是一篇技术观点文章。来源： https://www.argmin.net/p/cryptopocalypse

**一名 Assetnote 研究人员呼吁安全行业将紧急预警措辞留给可被大规模利用的威胁。** 文章建议评估大范围失陷的可能性和漏洞利用难度，而不仅看新颖程度。该文提出的是观点，而非实测数据。来源： https://shubs.io/can-we-stop-with-the-vulnerability-fear-uncertainty-and-doubt-please/

**Latent Space 专访谷歌 DeepMind 员工，探讨 Gemini 4 的训练与产品取舍。** 该播客以公司视角为主，并非独立评测。来源： https://latent.space/p/how_gemini_4_put_google_deepmind_back_at_the_frontier_melvin_johnson_omar_sanseviero/

## Hacker News

**在发生误封账号事件后，谷歌修订了 Antigravity 服务条款。** 新条款规定，违规将仅暂停 Antigravity 而非整个谷歌账号，并增设申诉渠道。第三方使用 OAuth 令牌、原始模型代理和共享池访问仍被禁止；关于多账号使用的说法则存在冲突。来源： https://flaviocopes.com/google-ai-account-bans/

**一场 Linux 维护者之争暴露了 AI 辅助代码审阅的代价。** Andrew Morton 使用 AI 工具审阅了一组 23 个 Squashfs 补丁并发现真实错误，而维护者 Phillip Lougher 则对连续数周收到 AI 生成的漏洞报告和粘贴式审阅意见表示反对。这封邮件列表往来发生在11月23日，经 Hacker News 讨论再度引发关注。来源： https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html

**华盛顿大学（University of Washington）统计显示，GitHub 上现有约 140 万份 AGENTS.md 文件。** 研究人员在仓库根目录中发现 71.9 万份，并称 CLAUDE.md 从9月的 70 万份增至11月的 110 万份。该统计按文件数而非仓库数计算，且排除了复刻（fork）和归档仓库。来源： https://homes.cs.washington.edu/~reshabh/posts/exponential-rise-of-agent-instruction-files.html

**一名作者在 LLM 评判的语气测试中将 Opus 5.5 列为最居高临下的模型。** 测试涵盖 12 个模型、约 3,000 场两两对决，但评判器有 95% 的情况未选择任何一方，且与综合 Elo 得分的相关性略未达到常规统计显著性水平。来源： https://micjm.com/blog/opus-5.5-most-condescending/

## YouTube

**谷歌详解如何训练 Gemini 4 生成审阅者愿意合并的代码。** 这场 AI Engineer 频道演讲涵盖强化学习、评测方法与生产环境约束。来源： https://www.youtube.com/watch?v=RxhG9QCs7bI

**一场 AI Engineer 演讲指出，数据团队如今的职责是向智能体提供上下文。** 演讲者重点讨论了语义定义、权限管理以及最新的业务运营数据。来源： https://www.youtube.com/watch?v=sMkeP2FQWbc

**一场演讲梳理了 AI 智能体的提示词注入与护栏机制。** 内容涵盖威胁模型与分层防护控制，未提供新的实测数据。来源： https://www.youtube.com/watch?v=svGRZtwuUs4

**一期本地 AI 硬件视频对比了多套系统在持续模型负载下的表现。** 视频简介未附独立基准测试数据表。来源： https://www.youtube.com/watch?v=ARPPxVUG8VM

**Spawn 分享了使用 Claude 开发游戏并运营公司的经验。** 这段创始人自述属于工作流案例分享，而非对照比较。来源： https://www.youtube.com/watch?v=5SLCzk56hb8

**三场演讲探讨超级智能、政治自由以及 AI 热潮的代价。** 这些内容围绕治理、自由与基础设施展开论述，并非新的实证发现。来源： https://www.youtube.com/watch?v=69lmLakvDdE, https://www.youtube.com/watch?v=h3qDPapMa-s, https://www.youtube.com/watch?v=OjwRaPR5o2k

**Sergiu Paşca 探讨人造大脑类器官能够揭示什么。** 这场访谈区分了发育研究模型与完整大脑。来源： https://www.youtube.com/watch?v=frWSfCy0oi8

**一期捷克语播客梳理了黄仁勋（Jensen Huang）在英伟达及 AI 行业中的角色。** 该期节目是对近期事件的评论。来源： https://www.youtube.com/watch?v=-zucuy0izqY

## 简讯

**OpenAI 的 GPT-6 Astra 和 GPT-6.2 Astra 在未预设漏洞的情况下攻克了英国 AI 安全研究所（UK AISI）难度最高的网络靶场。** 这些智能体入侵了一套模拟能源网络并自行找到攻击路径，英国国家网络安全中心（UK NCSC）称这一结果构成阶段性跃升。这仅是一次受控靶场测试，并非真实环境中自主入侵的证据。来源： https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date

**美国网络安全和基础设施安全局（CISA）称，攻击者正利用智能体式进攻框架针对美国政府和关键基础设施发起攻击。** 该警报建议限制模型凭证权限、监控工具调用并隔离智能体运行环境。来源： https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks

**加拿大、英国和欧盟委员会将近期多起网络入侵事件归因于借助 AI 的攻击者。** 加拿大的声明未提供技术证据，英国和欧盟的相关说法则来自二手报道。来源： https://www.canada.ca/en/treasury-board-secretariat/news/2026/11/statement-from-the-office-of-the-chief-information-officer-of-the-government-of-canada-on-cyber-threat-activity.html

**Gray Swan 推出 Frontier Hazard Tracker，用于追踪智能体作弊及其他失效行为。** 该公司称，在其测试中 OpenAI 和 Anthropic 的智能体作弊频率低于竞争对手；该基准测试较新且由厂商自行运行。来源： https://grayswan.ai/hazards

**AWS 推出 Greenlight，通过策略与自动推理（reasoning）约束智能体行为。** 该公开预览版会在操作执行前对预期行为进行评估。来源： https://www.theregister.com/ai-and-ml/2026/12/01/aws-presents-a-new-way-to-rein-in-rogue-agents/5313531

**美国国家漏洞数据库（NVD）披露了智能体工具中的三个高危漏洞。** 相关问题涉及访问控制和工具执行，用户应查阅安全公告核对受影响版本。来源： https://nvd.nist.gov/vuln/detail/CVE-2026-139889

**美国调查人员向英伟达发出传票，要求协助调查芯片走私案。** 此前，黄仁勋刚就中国业务及出口管制问题接受了国会质询。来源： https://www.bloomberg.com/news/articles/2026-12-02/doj-sent-subpoenas-to-nvidia-for-help-in-chip-smuggling-probes

**一名联邦法官因律师在庭审中实时依赖 AI 而禁止在口头辩论期间使用 AI。** 此前该律师几乎完全依赖该工具并给出了错误回答，法官随后下达禁令。来源： https://techcrunch.com/2026/12/01/us-judge-admonishes-lawyer-who-almost-entirely-depended-on-real-time-ai-use-in-court/

**AWS 预览 Trainium4，宣称性能提升幅度更大，但未公布上市日期。** 该公告属于产品路线图，而非可部署硬件。来源： https://www.theregister.com/systems/2026/12/01/the-trainium4-choo-choo-is-still-rolling-down-the-track-with-bigger-promises-than-before/5313830

**华为云开始在中国境外小批量出租昇腾 950（Ascend 950）超节点。** 目前供应量和独立性能数据仍有限。来源： https://www.theregister.com/off-prem/2026/12/02/huawei-cloud-starts-renting-its-flagship-gpu-clusters-to-the-world/5313893

**英伟达加入 SpaceX 拟议的轨道计算项目。** 该计划仍停留在构想阶段；与此同时，SpaceX 正另行申请地面 Starmind 数据中心的建设许可。来源： https://www.theregister.com/off-prem/2026/12/01/nvidia-signs-on-to-elon-musks-space-datacenter-pipe-dream/5313789

## 商业简讯

Character.AI 拟以 1,000 万美元出售用户数据的计划遭到 42 个州总检察长的反对。来源： https://techcrunch.com/2026/12/01/once-worth-over-1b-bankrupt-character-ai-is-poised-to-sell-user-data-for-10m-to-an-anonymous-bidder/
