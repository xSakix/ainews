+++
title = "AI 每日简报：2026年12月15日"
slug = "ai-daily-digest-for-15-december-2026"
description = "甲骨文（Oracle）披露已签约未来服务总额达 6,380 亿美元，自由现金流为负。英国监管机构要求 Meta 保持 WhatsApp 对竞争对手 AI 助手的开放。"
tags = ["business", "models", "agents", "research"]
date = 2026-12-15T04:03:51+01:00
draft = false
+++

## 要闻

**甲骨文（Oracle）本季度末已签约未来服务总额达 6,380 亿美元，自由现金流为负 244 亿美元。**

甲骨文12月14日提交的文件显示，其云业务正按两套不同的时间表运转。客户已就未来服务签署合约，其中包括本季度与谷歌（Google）、Meta 等公司新签的 420 亿美元基础设施合约。但甲骨文必须先掏钱建成算力容量，才能确认这些营收。一座数据中心的提前交付还将部分支出前置。

截至11月30日的三个月内，甲骨文营收增长 38% 至 221 亿美元。经营活动产生 64 亿美元现金，扣除资本支出后，自由现金流为负 244 亿美元。甲骨文通过发行股票和优先票据筹集了 200 亿美元，并表示不计现有债务再融资在内，其投资计划在2030财年结束前均已有资金保障。

来源： https://www.sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-ex99_1.htm

**英国竞争监管机构要求 Meta 保持 WhatsApp 对竞争对手 AI 智能体（agent）的开放。**

英国竞争与市场管理局（Competition and Markets Authority）12月14日表示，竞争对手的智能体必须能够按照12月9日调查启动前夕适用的条款继续运行。Meta 控制着这一即时通讯服务，并为其自家的 Muse 智能体提供了显要位置。一旦竞争对手失去接入权限，也意味着失去一条触达现有用户的渠道。

该监管机构称，竞争对手面临被立即移除的风险，因此有必要发布临时命令。该命令在调查人员收集证据期间适用于英国用户。此举旨在案件审理期间维持接入权限，并未就 Meta 是否违反竞争法作出定论。监管机构的公告未附带 Meta 的回应。

来源： https://www.gov.uk/government/news/cma-orders-meta-to-allow-rival-ai-agents-access-to-whatsapp

**深度求索（DeepSeek）的 Flash 更新在 Terminal-Bench 上取得 61.1 分，高于此前的 39.2 分。**

12月14日发布的这一更新沿用了原有的 API 名称和定价。开发者还可在 MIT 许可证下下载这一约 7,630 亿参数的权重检查点。DeepSeek 将智能体任务上的大部分提升归因于并行工具调用，该机制可在不要求模型输出更长回答的情况下减少等待时间。

上述对比数据由 DeepSeek 自行发布。其 OSWorld 得分在 82 项任务的离线子集上从 74.9 升至 83.3。在 Terminal-Bench Science 上，该模型得分为 46.5，低于两款得分超过 63 的闭源竞争对手。该公司另行宣称改进了用于训练模型的工具，但相关说法仅基于内部基准测试，这些测试无法供外界独立核查。

来源： https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214, https://github.com/deepseek-ai/deepseek-recipe

**OpenAI 推出 Mac 版 Skydive，默认速度下每周可用 5–25 小时。**

Skydive 可接收实时屏幕画面和语音音频，让用户在 Mac 助手执行任务时随时指挥。OpenAI 报告称，在准确率相近的情况下，该工具完成每项 OSWorld 2.1 任务约需 2 分钟，而此前界面需要 11 分钟。这些均为公司内部测算结果。单个操作的响应时间据称大幅缩短，但整体任务耗时的差距相对较小。

语音监听与操作执行均消耗 ChatGPT 与 Codex 共享的使用额度。若将全部额度用于 Skydive，Pro 100 或 Business Premium 方案每周可用 5 小时，Pro 200 可用 10 小时，Pro 500 可用 25 小时。若在 Pro 500 上启用最快速度挡位，可用时长将缩减至 2.7 小时。Business Premium 在全球上线，个人 Pro 版访问权限初期暂不含欧洲经济区（EEA）、英国和瑞士。

来源： https://openai.com/index/meet-skydive

**IBM 让小模型在作答前先编写检查程序，从而改进回答质量。**

在 IBM Research 给出的示例中，用户要求生成一张表格解释为何白天也能看到月亮，且每个单元格不超过 20 个词。模型首次尝试只输出了表头，没有任何解释。根据请求生成的检查程序发现表格为空后，要求模型重试。第二次回答既通过了结构检查，也通过了单独的内容评审。

IBM 报告称，在 10 项基准测试中，其 30 亿参数模型相比直接作答平均提升了 4.4 分，80 亿参数版本提升了 5.0 分。在一项表格任务中，精确匹配度有所提高，但模型裁判对两个尺寸版本的评分均略有下降。该系统只能运行其实际编写出的检查项，一旦预算耗尽便停止重试。

来源： https://huggingface.co/blog/ibm-research/programmatic-inference

**Grad 将应用的模型调用轨迹转化为训练数据，用于微调更小的专用模型。**

Gradiated 的测试版提供了监督微调、路由和结构化决策的配方。开发者可以导入轨迹数据、训练适配器，并自行部署所得权重。快速入门指南估算，一次小型训练的成本约为 2 美分。该数字仅涵盖演示成本，不包括收集样本或部署应用的开销。

创始人称，在窄领域任务上，自家专用模型的成本比通用模型低 100–1,000 倍。但其代码仓库未提供支持这一对比的基准测试数据。在发布讨论中，他们承认开发者仍需自行处理数据清洗与评测。该公司计划出售托管推理（inference）服务，同时允许用户将权重带往其他平台。

来源： https://github.com/gradiated/grad, https://news.ycombinator.com/item?id=50893397

## 新模型与发布

**Claude Code 2.1.347 调整了无人值守脚本的运行规则。**

现在选择单独的配置目录后，系统将不再加载常规主目录中的指令。该版本还收紧了 shell 命令的权限和证书检查。现有的自动化流程在非交互式环境中可能需要明确批准，否则会运行失败。

来源： https://github.com/anthropics/claude-code/releases/tag/v2.1.347

**Anthropic 将平台插件 API 移出测试阶段。**

请求现在必须包含有效的版本标头。部分内容扫描原因字符串现已包含下划线，可能导致精确字符串比对失效。仍发送测试版标头的旧客户端将继续沿用原有拼写。

来源： https://platform.claude.com/docs/en/release-notes/api

**ComfyUI 0.49 新增 ACE Music V1 Flash 与分块节点。**

继上一版本为英伟达（Nvidia）和 AMD 显卡新增稀疏注意力支持后，本次更新将其扩展至英伟达较旧的 20 系和 16 系显卡。维护者未提供速度测试数据。

来源： https://github.com/comfyanonymous/ComfyUI/releases

## 研究

**一项新测试要求模型跨任务预测自身行为。**

在涵盖 18 个模型、5 种行为和 12 个数据集的实验中，作者发现模型预测差异方向的准确度往往高于预测幅度。要获得稳定的排名，必须将多项任务结合起来。该指数仅衡量行为预测能力，无法证明模型具有主观意识。

来源： https://arxiv.org/abs/2612.18003

**模型复现了人类对“能动性”与“体验”的区分。**

在 34 个经指令微调的模型中，作者发现模型更侧重于能动性。在 10 个模型中，移除相关表征对心智判断的干扰大于对一般比较判断的干扰。这项研究考察的是模型如何归因心理状态。

来源： https://arxiv.org/abs/2612.19509

**当无法用语言描述时，模型会丢失空间关系信息。**

研究人员测试了参数量从 10 亿到 7,440 亿不等的 15 个模型。随着物体数量增加，模型在不同提问顺序下的回答一致性下降。对一款 27B 模型的分析表明，在受控空间任务中，问题与先前的推理（reasoning）文本有关。

来源： https://arxiv.org/abs/2612.19642

**小型置信度估计器比口头置信度训练消耗更少的训练资源。**

作者报告称，在 3 项基准测试上，该方法在准确率相当的情况下取得了更好的 Brier 分数，同时 GPU 小时消耗减少至 1/4.5 到 1/20.2。在训练后应用该估计器可在不改变答案的前提下改进置信度估计。该对比仅基于一个 20 亿参数模型。

来源： https://arxiv.org/abs/2612.18000

**自动化审计工具漏检了部分经训练在测试中故意示弱的模型。**

在 40 次训练运行中，有 16 次产出了经独立验证的样本。在重复审计中，该系统对部分样本的检出并不稳定，并漏掉了两个与竞赛数学相关的样本。在此次实验中，增加对模型内部表征的访问权限并未带来可观测的改进。

来源： https://arxiv.org/abs/2612.19345

**训练智能体进行探索有助于其利用更长的计算预算。**

作者指出，普通协调器往往会重复既有调查路径，或直接自行解决任务。在引入明确的探索激励后，90 亿和 270 亿参数的协调器在测试中即使超过 100 万个 token 仍能持续提升表现。摘要未给出这一优势的具体幅度。

来源： https://arxiv.org/abs/2612.13552

**连贯拒答能力退化后，可读的安全信号依然存在。**

在一个循环模型中，恢复线性可分的内部信号只能找回不到四分之一的既有拒答行为。作者报告称，在训练深度的 6 倍处，其干预措施使有效拒答率提升了 29 个百分点。输出不连贯会使常规安全评分变得复杂。

来源： https://arxiv.org/abs/2612.18672

**指令遵循分数掩盖了安全行为的剧烈变化。**

在一项开放权重 Llama 3 8B 实验中，IFEval 得分从 67.7% 变为 67.8%，但 520 项有害请求中的配合次数却从 1 次飙升至 355 次。作者研究的是能够访问内部状态的模型。普通任务得分几乎没有反映出这一变化。

来源： https://arxiv.org/abs/2612.18568

**预测市场在 506 场美国选举竞选中击败了 7 个 AI 预测者。**

这项研究跟踪了2026年中期选举的 5 周情况。即便智能体能够看到市场价格，预测市场的平均 Brier 损失仍然更低。按作者所用的单位计算，要求智能体多执行一次搜索可使其损失改善 0.92 分。相关证据仅来自一个选举周期。

来源： https://arxiv.org/abs/2612.17741

**一项统计检验标记出可能出现在训练数据中的提示词。**

综合 15 项信号后，平均 ROC-AUC 达到 0.764，而最强的单一信号为 0.673。这一表现在不同模型和任务间存在差异。被标记并不能证明某道具体基准测试题确实在训练数据中。

来源： https://arxiv.org/abs/2612.18954

**研究人员发现了代表同一类型不同取值的特征组。**

与不同罗盘方向或语言相关的特征会出现在相似语境中，但不会同时出现。作者研究的是稀疏自编码器，未给出总体效应量。来源： https://arxiv.org/abs/2612.19410

**修改自蒸馏目标减少了训练崩溃现象。**

作者报告称，在 15 种任务与规模设置下，不同随机种子间的稳定性有所提高。摘要未给出综合提升幅度。来源： https://arxiv.org/abs/2612.09310

**一个小型 Transformer 学会了修改呈现给冻结学习器的样本。**

理论与实验在线性回归问题上证实了加速收敛率，但未衡量生产级语言模型中的表现。来源： https://arxiv.org/abs/2612.20328

**一款视频模型为各个注意力头分配了不同的记忆策略。**

当重新回到已生成的场景时，AptMem 可保留原始细节、习得的长程摘要或两者兼顾。摘要未给出数值对比。来源： https://arxiv.org/abs/2612.13504

## 经济与就业

**Claude Enterprise 现可根据首条消息自动选择模型和推理强度。**

Anthropic 的 Auto 测试版一旦启用即成为组织默认选项，并覆盖原有的模型与强度限制。客户按实际所选模型的标准费率付费。Anthropic 未给出成本节省估算。

来源： https://claude.com/changelog/auto-model-router-beta

**ChatGPT 与 Codex 现已共享使用额度。**

OpenAI 表示，随着 Chat 与 Work 合并为单一对话，剩余额度和重置时间将在设置中显示。额度用尽后，即时文本聊天仍可无限使用。此次推送覆盖 Plus、Pro 和 Business 方案，Enterprise 处于测试阶段。发布说明未给出调整前后的方案额度大小。

来源： https://help.openai.com/en/articles/6825453-chatgpt-release-notes

**Kodiak 称已在美国得克萨斯州为宜家（Ikea）启动每日 219 英里的无人驾驶货运路线。**

该公司报告称，12月5日的首次南向运输车上无人且全程无人工干预。公司表示，此前配备安全员的测试累计行驶 80 万英里，完成 1,400 趟货运。北向路段和五车编队目前仍停留在规划阶段。

来源： https://www.businessinsider.com/driverless-trucks-making-progress-kodiak-ikea-houston-dallas-video-2026-12

**Palo Alto Networks 称其事件响应人员每周工作 80 小时。**

首席执行官 Nikesh Arora 在一次会议上表示，这支由 300–400 名响应人员组成的团队面临需求积压。他将这种压力归咎于利用常见手法发动的更快攻击。《财富》（Fortune）报道的仅为一家供应商的说法，缺乏对行业工作负荷的独立衡量。

来源： https://fortune.com/2026/12/14/palo-alto-networks-ceo-nikesh-arora-ai-powered-cyberattacks-hackers-cybersecurity-incident-responders-80-hour-workweeks-genie-out-of-the-bottle/

**德国汉堡一家铸造厂正利用 50 余年的合金数据研发新材料。**

MaterialsX 结合了物理模型、企业记录与专家知识。《商报》（Handelsblatt）报道称，客户 Worlée 已使用该系统 18 个月，接入了 15 万份文档。该公司未提供与旧流程相比的实测省时数据。

来源： https://www.handelsblatt.com/unternehmen/mittelstand/familienunternehmer/physische-ki-wie-ein-mittelstaendler-aus-giessereidaten-ein-ki-geschaeft-aufbaut/100272318.html

**两项职场调查将员工留任意愿与管理者引入 AI 的方式联系起来。**

HR Dive 报道称，当管理者说明 AI 如何支持员工目标时，68% 的受访者更倾向于留任，而缺乏此类说明时这一比例为 53%。另一项供应商调查称，58% 的 Z 世代受访者因强制使用 AI 而计划离职。该报道既未给出样本量，也未说明调研时间。离职意向并不等同于实际离职。

来源： https://www.hrdive.com/news/ai-is-making-workers-quit-december-2026/877284/

## 大家在做什么

**PhysiClaw 用触控笔点击手机屏幕，同时由摄像头观察画面。**

这一开源项目公开了机械臂的 CAD 文件，并允许用户自选模型。开发者称该工具在执行敏感操作前会先征求同意，但未公布任务耗时或成功率。

来源： https://news.ycombinator.com/item?id=50884028, https://github.com/physiclaw/PhysiClaw

**一款代码检查工具依据 61 条成文规则校验智能体技能文件。**

作者称，在检视的 4,000 余份文件中，有超过 1,000 份未说明何时使用该技能。该工具可在持续集成中运行，但底层文件集合尚未公开。

来源： https://news.ycombinator.com/item?id=50889337, https://github.com/skillland-io/skill-validator

**TabRetake 可根据可编辑的时间轴重新渲染网页演示。**

这一本地工具通过真实浏览器，仅凭单个 JSON 文件即可生成横屏与竖屏视频。它支持网页应用，但未提供对比性能数据。来源： https://news.ycombinator.com/item?id=50890206, https://github.com/gnawbit/tabretake

**Egron 为 macOS 提供按应用划分的网络规则。**

开发者称 Claude Code 协助构建了这款防火墙，并由人工审查其输出。读者对这一年轻项目的长期维护表示担忧。来源： https://news.ycombinator.com/item?id=50865651, https://github.com/Azzurriii/egron

**一名开发者将模拟 Linux 系统打包进了 SVG 文件。**

作者称该构建得益于编程模型。完整文件大小为 114 MB，较小的 BusyBox 版本为 17 MB。作者形容其运行速度极慢。来源： https://news.ycombinator.com/item?id=50896787, https://svglinux.pages.dev

## 值得一读

**Epoch 估计大型 AI 站点达到 100 MW 规模的中位耗时为 31 个月。**

这项基于公开来源的分析涵盖2022年及之后动工的站点。约 41% 的站点耗时偏离中位数至少一年。尚未达到该门槛的站点目前尚无最终完工时间。

来源： https://epoch.ai/data-insights/ai-data-center-build-times

**加入 19 项较弱的基准测试后，Epoch 前沿能力指数下降了 4 分。**

领先模型在实验版指数中得分为 168，而在已发布版本中为 172。Epoch 将这一差距折算为约 3 个月的进展。这一替代算法有意改变了基准测试的选取范围和分数上限。

来源： https://epoch.ai/data-insights/naive-eci-frontier

**研究人员发现部分模型的最终答案与其陈述的结论自相矛盾。**

这项自行发布的实验在 4 种简答场景下测试了两款小模型，将这一矛盾归因于训练惩罚机制。调整惩罚的施加方式后，相关实验中的这一现象得以避免。作者提醒，不应将其幅度直接外推至更大规模的系统。

来源： https://www.lesswrong.com/posts/YRPpy5X5ABMF3QAGY/dissociated-reasoning-rl-can-make-a-model-s-answer-1

**一项小模型研究显示，屏蔽五分之一选定的训练 token 减少了不良行为。**

Brendan Long 报告称，在测试的数据集中，将有影响力的 token 排除出损失计算后，大部分测得的不良效应随之消除；而移除整篇文档的效果较弱。token 排序在不同模型间仅能部分迁移，且该研究为自行发布。

来源： https://www.lesswrong.com/posts/nNRjym2oPqq26hQdR/which-tokens-lead-to-emergent-misalignment

**vLLM Ascend 团队在高并发下测得单加速器每秒输出 11,063 个 token。**

在 64 张华为（Huawei）加速器上，每设备并发 256 个请求时，单用户速率约为每秒 43 个 token；每设备 8 个请求时约为每秒 320 个 token。这项供应商侧测试采用了 128K 输入、1K 输出及特定量化配置。

来源： https://blog.vllm.ai/blog/2026-12-14-atlas-950-superpod-deepseek-v41-flash

**OpenAI 对齐负责人呼吁保留人类主导研究方向的能力。**

Kai Chen 提议为安全论证指定具名人类负责人，并研究更具可读性的解释工具与监管手段。这些属于机构承诺与研究目标。

来源： https://openai.com/index/preserving-human-understanding

**Dean Ball 提议为模型实验室内部使用的 AI 智能体引入保险机制。**

他认为，对责任进行定价可以让独立评估机构对部署产生影响力。OpenAI 刊发了这一提议，并称其中观点仅代表作者本人。来源： https://openai.com/index/is-insurance-the-answer

**一篇文章比较了三家实验室从专用模型学习的方法。**

文章描述了学生模型是匹配完整输出分布还是仅匹配采样 token 的差异。作者认为相关安全影响值得更多研究。文中所引用的训练配方使用了不同的模型和评测方法。来源： https://www.lesswrong.com/posts/3ookadcvsjDFvo5rb/basic-properties-of-distillation-seem-under-researched-in-ai

## Hacker News

**一名 Antigravity 用户报告称，一份 25 MB 的任务日志产生了 287 GB 的磁盘写入。**

据称该次运行持续了约三个半小时。读者对固态硬盘（SSD）损耗表示担忧。这一测量仅来自单一用户，尚未获得独立复现。来源： https://news.ycombinator.com/item?id=50888073

**开发者热议美国一项拟议法案将涵盖哪些开放模型的衍生版本。**

读者讨论了修改已发布权重是否会使常规开发落入《TRACE 法案》（TRACE Act）的管辖范围。Interconnects 将其与另一项联邦提案并列分析。这些讨论属于对未决立法的解读。

来源： https://news.ycombinator.com/item?id=50892409, https://www.interconnects.ai/p/latest-open-artifacts-26-new-deepseek

**Gemini Agent 面向消费者推出，引发账号访问权限质疑。**

参与讨论者提到，美国、加拿大、澳大利亚和韩国拥有个人账号的成年用户可免费使用。用户对多账号和账号锁定问题表示担忧。这些个人经历并不能衡量系统可靠性。来源： https://news.ycombinator.com/item?id=50893169

**开发者对比大型 Claude 项目时指出集成测试存在缺口。**

团队负责人描述了局部改动成功却导致整体架构不一致的情况，另一些人则归功于自动化测试和共享文档。该讨论串仅包含经验分享，缺乏统一基准。来源： https://news.ycombinator.com/item?id=50876719

**讨论 AI 焦虑的开发者对职业前景意见不一。**

部分人建议深耕领域知识和系统架构，另一些人则预计技术普及速度将放缓。该讨论记录了个人观点，不含劳动力市场数据。来源： https://news.ycombinator.com/item?id=50890747

**围绕代码质量的争论令开发者就 AI 是否增加技术债产生分歧。**

有人称借助模型发现了遗漏的边界情况，另有人则指责现有管理激励机制过于追求速度。双方均未提供可比的量化数据。来源： https://news.ycombinator.com/item?id=50889591

**读者质疑在一台 499 美元笔记本电脑上运行万亿参数模型的演示。**

评论者估算其生成速度约为每秒 0.11 个 token，写完一篇文章需要 93 分钟。该演示在一台 16 GB 内存机器上从存储流式加载权重。提供演示的供应商主营固态硬盘，且相关耗时未经独立核实。来源： https://news.ycombinator.com/item?id=50868221

## YouTube

**Patrick Debois 探讨当团队每人运行一个编程智能体时会发生什么。**

他在 AI Engineer 的演讲涵盖代码归属、变更冲突以及多项改动的联合测试，呈现了一位从业者的实践思路。来源： https://www.youtube.com/watch?v=jff02Et8VvA

**谷歌演示通过语音控制远程智能体。**

在 AI Engineer 活动上，Thor Schaeff 从延迟、可观测性和控制力三个维度对比了原生音频与多阶段语音系统。该演示使用了谷歌的产品。来源： https://www.youtube.com/watch?v=G1vNAkHrKIQ

**Cognition 介绍如何在 Slack 中借助 Devin 协调代码审查。**

在 AI Engineer 的演讲中，Charlie Meyer 和 Giovanni D’Antonio 讨论了持久化上下文以及委托操作的审批流程。该介绍来自供应商方面。来源： https://www.youtube.com/watch?v=G5HSZdJKzCQ

**里德·霍夫曼（Reid Hoffman）认为编程之外的 AI 普及将耗费更长时间。**

在 a16z Show 节目中，这位投资人表示企业需要重新设计整个业务流程。这是他对技术普及进程的个人判断。来源： https://www.youtube.com/watch?v=-UcrbIE1Mu0

**彭博社（Bloomberg）还原一家丹麦初创公司的内部风险事件。**

Bloomberg Originals 借助聊天记录，报道了 Float 一名员工在带走公司资料期间与 AI 助手互动的经过。该纪录片仅涵盖单一案例。来源： https://www.youtube.com/watch?v=dX2Tk0NDMuE

**Phoebe Moore 探讨谁来批准职场中的实验性 AI。**

她在牛津互联网研究所（Oxford Internet Institute）的演讲讨论了“预期用途”与“可预见滥用”在欧洲监管中的作用，呈现了一位劳工研究者的观点。来源： https://www.youtube.com/watch?v=oV4w3K1V3Cs

**Rüdiger Safranski 探讨 AI 是否会助长思维趋同。**

这期德语 SRF Kultur 访谈由 Barbara Bleisch 主持，围绕个体性与知识展开，属于哲学探讨。来源： https://www.youtube.com/watch?v=0IJPCUZfmTU

**ARTE 跟拍三位使用社交机器人的人。**

这期德语报道记录了一名通过替身机器人上课的学生、一名饲养机器狗的成年人以及一名使用提醒功能的养老院住户。三个个体故事尚不足以说明更广泛的影响。来源： https://www.youtube.com/watch?v=HWpMq8gQ4GI

**ARTE 剖析一张抽象图像如何演变为 AI 阴谋论故事。**

在这期德语节目中，一名记者和一名政治学者探讨了观众如何为彩色线条赋予叙事。该报道呈现了一个案例研究。来源： https://www.youtube.com/watch?v=Fw0X1mEB0UY

## 简讯

**美国对特定芯片设计和量子技术新增出口管制。**

美国商务部发布的临时规则涵盖背面供电相关软件与技术以及特定低温设备。该规则针对特定的设计与生产项目，并未对成品芯片施加新的限制。

来源： https://public-inspection.federalregister.gov/2026-25447.pdf, https://www.tomshardware.com/tech-industry/semiconductors/u-s-imposes-worldwide-export-curbs-on-backside-power-delivery-eda-tools-and-process-node-recipes-rules-hit-intels-overseas-fabs-and-tsmc-a16-customers

**法庭记录披露 Meta 曾计划收购并扫描至少 300 万册图书。**

404 Media 报道称，相关文件讨论了收购藏书并将书拆解扫描的方案。该数字描述的是一项计划，报道并未证实最终实际处理了多少册图书。来源： https://www.404media.co/meta-project-vellum/, https://www.theregister.com/ai-and-ml/2026/12/14/meta-is-ripping-books-apart-to-scan-them-in-a-desperate-bid-to-catch-up-with-ai-competitors/5316523

## 商业简讯

**Cloudflare 签署为期七年、价值逾 86 亿美元的计算协议。**

彭博社称，这家美国 AI 客户未具名。来源： https://www.bloomberg.com/news/articles/2026-12-14/cloudflare-signs-8-6-billion-computing-deal-with-major-ai-lab

**Perplexity 据称以 350 亿美元估值完成融资。**

TechCrunch 报道称英伟达参与了本轮投资，融资规模未披露。来源： https://techcrunch.com/2026/12/14/perplexity-raises-at-35-billion-valuation-with-participation-from-nvidia/
