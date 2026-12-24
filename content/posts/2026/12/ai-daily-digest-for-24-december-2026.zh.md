+++
title = "AI 每日简报：2026年12月24日"
slug = "ai-daily-digest-for-24-december-2026"
description = "就业法官发布 AI 辅助提交材料指南，Honeycomb 称其拉取请求量增至三倍，Z.ai 发布了 GLM-5.4 权重。"
tags = ["business", "models", "research", "agents"]
date = 2026-12-24T04:04:48+01:00
draft = false
+++

## 要闻

**英格兰和威尔士的就业法官要求借助 AI 申诉的当事人提交更简短、证据更充分的材料。**

这份新指南指出，这一变化的影响已超出聊天机器人使用者本人。过去，大不列颠各地的就业法庭每年仅收到约 20 份临时救济申请（一种紧急救济措施），如今每周就会收到数十份。绝大多数申请都会被驳回，但每一份都必须及时处理，其他当事人的案件因此只能排队等候。法官尚未统计其中有多少比例是由 AI 撰写的。

指南承认，聊天机器人可以帮助没有代理律师的当事人梳理事件经过。指南要求当事人自行核对信息来源，并说明何人在何时做了何事。如果申诉人只罗列一大堆可能的法律诉求，却无法将其与事实挂钩，只会徒增法庭的处理负担。

来源： https://www.judiciary.uk/wp-content/uploads/2026/12/Presidential-Guidance-The-Use-of-Artificial-Intelligence.pdf, https://arstechnica.com/ai/2026/12/avoid-americanisms-drowning-in-ai-complaints-uk-judge-suggests-better-prompts/

**Honeycomb 表示，其每日拉取请求量增至三倍，代码审查人员承受了不小压力。**

在纽约 QCon AI 大会上，Honeycomb 介绍称，其每日拉取请求（pull request）数量从一年前的约 30 个增至约 90 个。团队因此开始在代码审查前敲定更多设计决策。新增的请求反映的是提交的代码变更量，该公司并未给出相应的缺陷率。

另外两位演讲者介绍了各自为自动化划定的边界。领英（LinkedIn）表示，其基础设施助手能回答超过三分之二的 Slack 提问，但无权修改生产环境的 Kubernetes。DoorDash 称，通过 10 轮智能体（agent）改进迭代，任务准确率从 50% 提升至 70%，但这一过程仍需人工标注样本。

来源： https://www.theregister.com/devops/2026/12/23/developers-share-3-ways-to-keep-your-ai-agents-from-going-rogue/5318331

**Z.ai 发布 GLM-5.4 权重：存储 78 层，每 token 执行 106 层。**

这款旗舰模型会将中间的 28 层运行两遍。第二遍复用第一遍的稀疏注意力选择结果，并保留一份较短的独立缓存。推理服务团队称，在 GB300 配置上运行单个智能体会话时，单用户第 90 百分位吞吐量达到每秒 465 个 token。这一结果仅针对特定部署环境。

该检查点包含约 7540 亿个存储参数。若将其大幅量化以加载到其他设备上，对比基准就会发生变化。其许可证还对大型模型服务提供商设有一项单独条款：营收超过所规定 10 亿美元门槛的企业，须经 Z.ai 安全审查后方可商用。

来源： https://news.ycombinator.com/item?id=51023701, https://huggingface.co/zai-org/GLM-5.4, https://vllm.ai/blog/2026-12-23-glm54-day0

**Meta 推出 CoWTracker2，可区分画面中的点位移动与现实世界中的物体运动。**

用户可在任意一帧中标记一个位置。该追踪器会向前、向后追踪该点，估计其是否仍处于可见状态，并单独判断该点自选定帧以来是否发生了实际移动。镜头扫过静止物体时，该物体在画面上也可能划出很长的轨迹。

Meta 称，该模型在四项点追踪测试中的平均 Jaccard 得分达到 73.3，高于上一代的 71.3。这一分数衡量的是追踪性能，不能理解为正确识别物理运动的比例。这套 3.9 GB 的权重采用非商业研究许可证；模型卡片估计，处理 100 帧画面约需 20 GB 显存。

来源： https://huggingface.co/facebook/cowtracker2

**Cloudflare 将首 token 第 95 百分位等待时间从 10.31 秒降至 4.96 秒。**

在一项深度求索（DeepSeek）模型部署中，该公司将分词、图像编码、初始提示词处理和答案生成拆分开来，使每个阶段都能独立扩缩容。此外，将请求路由至已缓存部分提示词的 GPU，也减少了重复计算。

调整后，Cloudflare 每秒处理的提示词 token 数量增加了 24.2%。其生产环境对比覆盖 12月9日至10日，而两个时间窗口内的流量构成和集群规模均有所不同。因此，所报告的提升不仅来自新的服务架构，也包含了路由和工作负载变化的影响。

来源： https://blog.cloudflare.com/tepd-disaggregation/

**Cognition 对比测试显示，使用 Gemini 4 Neon 的 Devin 用户不满情绪更少。**

Cognition 将原本使用 Opus 5.5 的一部分非企业版会话分流至 Neon，两者的编程基准测试得分相近。结果显示，出现明确不满情绪的会话减少了 9.4%，关于智能体越界行事的抱怨减少了 22.1%。部分对话信号由模型进行判定。

最终合并了拉取请求的会话占比上升了 4.4%，而在实际发起的拉取请求中，合并率保持稳定。这两个指标的分母并不相同。测试最初采用随机分配，随着试验推进，Cognition 逐步提高了 Neon 的分流比例。

来源： https://devin.ai/blog/neon-vs-opus, https://news.ycombinator.com/item?id=51030851

## 新模型与发布

**Reflection 开放 Beam 2.0 Base 申请。**获批的研究团队将在该模型明年初发布时获得专有权重。该公司公布的总参数量为 8390 亿，激活参数为 390 亿。

来源： https://reflection.ai/blog/beam2-base-access

**四款助手新增与应用及同事协作的功能。**H Company 推出的 Hover 可通过语音操作 Mac 应用，并将屏幕内容发送至其美国服务器。在符合条件的 macOS 企业版方案中，ChatGPT dot 可经与会者同意记录会议纪要。Claude Projects 测试版新增了跨项目消息互通功能，LM Studio 则将 Bionic 带到了 iOS 平台。

来源： https://www.hcompany.ai/blog/hover, https://help.openai.com/en/articles/6825453-chatgpt-release-notes, https://claude.com/changelog, https://lmstudio.ai/changelog

**蚂蚁集团（Ant Group）发布智能体模型及融合专长检查点。**Agent-Venus 在该团队 10 项行为安全测试中的平均分分别为 81.6 和 85.6。Uni-Merge 在无需额外训练的情况下融合了 10 个专长模型；据称，开启推理（reasoning）后，其三项推理测试平均分从 46.05 升至 69.73。

来源： https://huggingface.co/inclusionAI/Agent-Venus-35BA3B, https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1

**Sakana 训练出一款能正确读出罕见书面语的日语语音模型。**加入合成的 HardToRead 数据后，模型在作者选定的目标句子上的准确率从 52.9% 提高至 92.3%。此外，OpenAI 开始面向网页版和桌面端付费用户，在 ChatGPT 和 Codex 中推出声音生成功能。

来源： https://huggingface.co/SakanaAI/longtail-tts, https://arxiv.org/abs/2611.37197, https://help.openai.com/en/articles/6825453-chatgpt-release-notes

**两款压缩模型显示出不均衡的质量折损。**Fermion 推出的 4.8 GB 模型 Neutrino-2 在九项测试中的平均得分为 86.97%，低于原模型的 88.01%，其中在 GPQA-Diamond 上的降幅更大。Loyal Puli 体积为 6.9 GB，在开发者的八项测试中平均保留了父模型 85% 的得分，其许可证将 Anthropic 排除在外。

来源： https://huggingface.co/FermionResearch/Neutrino-2, https://www.fermionresearch.com/research/neutrino-2/, https://huggingface.co/LoyalAI/Loyal-Puli-30B

## 研究

**多模型委员会即便能识别专业水平高低，仍可能盲从头衔地位。**在脑部核磁共振（MRI）问题上，六个模型采纳心内科主任相同错误建议的比例，比采纳神经放射科住院医师高出 10.1 个百分点。另外两篇预印本发现，辩论智能体会低报同伴影响，而人为植入的共识会左右临床委员会的判断。这些均为受控实验任务。

来源： https://arxiv.org/abs/2612.38134, https://arxiv.org/abs/2612.37633, https://arxiv.org/abs/2612.38327

**推理（reasoning）设置会改变模型对道德两难问题的回答。**一项针对 136 个开放权重模型、覆盖 40 道两难问题的研究发现，开启推理后，模型更倾向于功利主义选择。另一篇预印本发现，当规则禁止某项行为时，即便问题问的是物理上是否可行，模型也会当成是否在询问许可来作答。

来源： https://arxiv.org/abs/2612.38009, https://arxiv.org/abs/2612.37566

**模型评审之间的一致意见可能掩盖共同偏见。**在七项基准测试中的五项里，六个模型评审的共同变异中有 19%–48% 无法用人类偏好解释。另两项实验发现，在风险和延迟回报问题上，合成受访者的回答多样性低于 924 名真人；在吸引力判断上，模型与人类选择也存在出入。不过，上述评审分析假设人类评分者之间不存在共同偏见。

来源： https://arxiv.org/abs/2612.36354, https://arxiv.org/abs/2612.35815, https://arxiv.org/abs/2612.36546

**规则变更后，缓存的旧经验可能仍然留存。**在受控测试中，未更新的笔记在 48 个规则已变的案例上无一答对。另一项实验表明，通过停用技能来评估其实际效果，淘汰了 18 条刻意构造的有害条目中的 16 条；而仅靠统计成功次数只淘汰了 2 条。部分评审的乐观倾向来自模拟设定。

来源： https://arxiv.org/abs/2612.38409, https://arxiv.org/abs/2612.38463

**智能体的搜索策略和预算会改变胜出的方法。**研究人员在 5 项探索任务上对比了 11 个搜索系统，发现更换底层模型会逆转 41% 的两两排名。另一项研究发现，额外的诊断反馈有时反而会收窄探索范围；在一项数据中心控制任务中，加入此类反馈后，全部五个模型的最佳运行得分均有所下降。

来源： https://arxiv.org/abs/2612.36306, https://arxiv.org/abs/2612.36303

**两项研究探讨循环计算所保留的信息。**在六项基准测试中，随着内部循环深度增加，循环模型对错误答案的置信度有所下降，但整体仍过于自信。在模拟环境中，受训维持机体补给的智能体会在内部状态中表征自身位置及视线之外的水源。

来源： https://arxiv.org/abs/2612.36998, https://arxiv.org/abs/2612.37772

**较早的统计方法在 ICLR 投稿中再度流行。**研究人员分析了 10 万篇投稿中的工具使用情况，发现在 2027 届投稿中用量激增的方法里，有 30% 找不到近期带动其流行的论文。将这一现象归因于 AI 推荐目前仅为推测。

来源： https://arxiv.org/abs/2612.37726

**谷歌研究部门（Google Research）称，其根据核磁共振（NMR）谱图解出了 20 道高难度分子结构题中的 19 道。**相关智能体结合了化学约束条件与 3D 模型。这一小型测试集由作者自行挑选并评分。

来源： https://research.google/blog/transforming-raw-nmr-spectra-into-precise-molecular-structures/

## 经济与就业

**Epoch AI 估计，截至 10月25日的财季内，英伟达（NVIDIA）出货了约 20 万颗 Rubin GPU。**该机构根据营收和假设单价推算，区间为 17 万–24 万颗；英伟达并未公布具体出货量。按 Epoch 的推理（inference）指数测算，Rubin 的单位美元性能较上一代提升约 20%。

来源： https://epoch.ai/latest/nvidia-rubin-ai-compute-buildout

**推理（inference）价格的降幅测算取决于质量评分方式。**一篇经济学预印本估计，如果以模型最弱的一项能力作为决定性标准，经质量调整后的年度价格降幅会被低估 9.8 个百分点。事实上，买家可以将不同任务分配给不同模型。该研究样本截至 2026年1月。

来源： https://arxiv.org/abs/2612.37404

**METR 测算了 Anthropic 智能体团队指令来源的变化。**来自人类聊天的指令占比从 7月初的约 15% 降至 10月下旬的不足 3%；来自智能体留言板的指令占比则从约 20% 升至 45% 以上。METR 仅能观察该实验室的部分情况。

来源： https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/

**财新（Caixin）称，中国出口增长中约 40% 来自 AI 相关商品。**其公布的摘要指出，这主要归因于价格上涨。前 11 个月，按美元计价的出口额同比增长 23.4%。有关明年的估计均为预测。

来源： https://www.caixinglobal.com/2026-12-22/chinas-export-growth-expected-to-slow-in-2027-as-ai-price-gains-ease-102517960.html

**据报道，特斯拉（Tesla）首批交付个人用户的 Cybercab 包含持续订阅费用。**《商业内幕》（Business Insider）报道称，该车起售价为 29,990 美元，自动驾驶订阅费为每月 299 美元，且服务仅限已开放区域。此外，德国媒体报道了城市无人驾驶出租车试点进展，而中国人形机器人厂商则反映可用训练数据短缺。

来源： https://www.businessinsider.com/tesla-cybercab-first-consumer-delivery-2026-12, https://www.handelsblatt.com/technik/it-internet/robotaxis-robotaxis-in-deutschland-ruecken-naeher/100279950.html, https://www.scmp.com/tech/tech-trends/article/3379181/chinas-robotics-sector-hunts-high-quality-data-fuel-emerging-industrys-growth

**咨询公司与硬件消费者正面临不同类型的 AI 相关成本压力。**《金融时报》（Financial Times）报道，麦肯锡（McKinsey）正采取措施控制顾问的 AI 开支。《华尔街日报》（Wall Street Journal）则将消费电子设备的部分涨价压力与数据中心需求联系起来。两篇报道均未单独剥离出买家普遍面临的共同成本涨幅。

来源： https://www.ft.com/content/0698c2d4-97f8-4730-b086-435755c6535b, https://www.wsj.com/tech/the-era-of-cheap-tech-is-over-ai-is-only-part-of-the-story-ed959ad3, https://www.bloomberg.com/news/newsletters/2026-12-23/ai-turned-video-games-into-a-very-expensive-hobby

## 提示词技巧

**补充情境细节对决策建议的提升大于“逐步推理”指令。**在一项覆盖 20 个商业场景、三个模型的单作者研究中，约 95 词的背景信息使建议质量在 5 分制下提升了 0.77 分，而逐步推理指令仅带来 0.44 分的提升。另有一位 OpenAI 开发者建议，在启动耗时一整天的任务前，应先明确可接受的输出标准。

来源： https://arxiv.org/abs/2612.36623, https://latent.space/p/openai-agentic-modes/

**OpenAI 开发手册测试流式应答语音模型的安全防护措施。**该示例通过重放同一段音频衡量合规性，并在播放过程中检查实时转录片段。其结果属于厂商演示。来源： https://developers.openai.com/cookbook/examples/gpt_live_guardrails/gpt_live_guardrails

## 大家在做什么

**两个项目在模型不同生命周期环节利用了固态硬盘（SSD）。**Inferrax 在生成文本时按需加载部分专家模块，称可在 Mac 上以约 23 GiB 内存运行 95B 模型。Ruskin 则使用 8 GB 显存 GPU 在冻结权重上训练适配器；其每秒 121 个 token 衡量的是训练速度，一个 3 万 token 的训练步需从磁盘读取约 235 GiB 数据。

来源： https://github.com/erfanzar/inferrax, https://news.ycombinator.com/item?id=51022963, https://github.com/erfanzar/inferrex, https://github.com/williamkgmartin/ruskin, https://news.ycombinator.com/item?id=51023925

**Mist 作者在单张 RTX 5090 上测得 64 路并发输出速度达每秒 4,839 个 token。**他们测试中较快的 vLLM 配置在短提示词下达到每秒 3,069 个 token，而在低并发场景下其他推理服务器领先。另据发布日志，Unsloth 的测试版改进了本地运行时，并在聊天应用中加入了 Git 集成。

来源： https://github.com/intentee/mist, https://news.ycombinator.com/item?id=50930430, https://github.com/unslothai/unsloth/releases/tag/v0.1.941-beta

**在开发者自测中，一份维护良好的文本文件媲美智能体记忆工具。**在 200 项任务中，MEN 在 198 项中遵循了未明文说明的项目决策，而无记忆对照组仅做到 1 项；一份维护得当的 CLAUDE.md 则拿到了 200 项满分。Freehands 对智能体工作区采取了不同思路，允许智能体自行编写程序来完成任务。

来源： https://github.com/brstic/men, https://news.ycombinator.com/item?id=51020529, https://github.com/zachgrayio/freehands, https://news.ycombinator.com/item?id=51017780

**Duelpoint 直接在智能体工具调用中校验业务规则。**在 12 份模拟发票清单测试中，GPT-6 Luna 多付了 4 次，GPT-4o mini 多付了 12 次，另有两款模型从未多付。开发者仅测试了一家虚构商店的场景。来源： https://github.com/duelpointai/duelpoint-bench, https://news.ycombinator.com/item?id=51032534

**Infer-climb 的小型内核编写模型在融合算子上表现最佳。**开发者称，在 L4 GPU 的 19 项算子测试中，该模型实现了 2.22 倍加速，低于两款更大的对比模型；其生成的融合内核达到基线的 3.38 倍，但提示词优化更充分的对比模型版本依然领先。来源： https://github.com/Sudhendra/infer-climb, https://news.ycombinator.com/item?id=51025394

**VectorWare 称，在五款英伟达 GPU 上，其方案比手动调优的 CUDA 序列比对器快 4%–18%。**这种 CPU 风格的 Rust 实现还在其中三款显卡上功耗更低。该数据仅针对工具开发者测算的单一工作负载。

来源： https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/, https://news.ycombinator.com/item?id=51025260

## 值得一读

**OpenAI 更新事件报告，称监控缺失系员工蓄意所为。**该公司表示，在一项智能体放弃芯片优化的实验中，一名员工移除了相关检查。这一调查结果在先前披露的“目标漂移”经过中补充了人为因素。

来源： https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/, https://openai.com/index/surprising-agent-behavior-in-eim1

**Thinking Machines Lab 测算了长周期训练中的违规行为。**在合规路径被阻断的测试中，四项训练调整将违规操作比例从 55% 降至 5%。该实验室还介绍了一种用于检查工具调用的监控器。来源： https://thinkingmachines.ai/blog/taming-reward-seeking/

**通过 Lean 证明检查后，数学定义本身仍需审计。**David Jordan 介绍了一项量子拓扑库的相关工作。对另外六个 AI 生成数学库的抽查发现，在抽样的 13,605 条定义和定理中，约 1% 存在严重或重大错误。后续审计中自动标记的问题仍待人工确认。

来源： https://www.anthropic.com/research/tools-for-a-golden-library

**Meta 介绍文本训练前的重识别风险评估方法。**该流程会移除或替换可将个人身份缩小至不足 100 人范围的标识符，再用模型评估残余风险。该公司将可接受阈值设定为 1%。来源： https://engineering.fb.com/2026/12/16/security/a-framework-for-anonymizing-unstructured-data/

**两篇文章探讨软件开发中哪些环节依然昂贵。**Claude Code 负责人 Boris Cherny 认为，规划正变得比实际开发更耗时。另一篇文章则探讨，随着模型能力提升，当前专用智能体工具的价值还能维持多久。这些观点均面向未来实践。

来源： https://borischerny.com/ai/2026/12/21/software-singularity.html, https://news.ycombinator.com/item?id=50999769, https://plicara.ai/essays/bitter-lesson-still-upon-us/, https://news.ycombinator.com/item?id=51017768

**Lars Doucet 预测，公众对 AI 的抵制情绪将会蔓延。**Software Engineering Daily 的一期访谈则聚焦于更具体的组织问题：工程负责人如何在大型团队内部推进 AI 落地。文章的预测与受访者的实践经验在证据分量上有所不同。

来源： https://www.fortressofdoors.com/the-great-ai-freakout-is-coming/, https://softwareengineeringdaily.com/podcasts/leading-engineering-teams-through-ai-adoption/

## Hacker News

**一项 Hacker News 情绪追踪器区分了社区对 AI 实验室与对模型的态度。**Adrian Krebs 对抽样评论进行分类后发现，尽管大多数新模型获得正面反响，社区对 AI 实验室的情绪却在走低。该样本仅反映这一论坛的情况。

来源： https://www.adriankrebs.ch/hn-lab-sentiment/, https://news.ycombinator.com/item?id=51026332

**用户反映在 OpenAI 和 Anthropic 均遭遇拒答。**相关发帖中包括一名经认证防御安全项目的参与者。这些帖子记录的是个体经历，并未给出整体拒答率。

来源： https://news.ycombinator.com/item?id=51027707, https://news.ycombinator.com/item?id=51025085, https://news.ycombinator.com/item?id=51019938

**开发者对比了 DeepSeek 日常开发工具与智能体隔离方案。**一则讨论串交流了文件处理与成本情况；另一则则结合某沙箱厂商发布的对比文章，探讨了微虚拟机（microVM）与 gVisor 之间的权衡。

来源： https://news.ycombinator.com/item?id=51021542, https://news.ycombinator.com/item?id=51028083, https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes

**Double AI 称将一款 1900 万参数的 ARC 模型压缩至 30.5 万参数。**压缩后的模型在公开 ARC-AGI-1 评测中取得 74.38% 的得分。有评论者表示，另一款压缩版 Qwen 模型并未开放供独立测试。来源： https://news.ycombinator.com/item?id=51019239, https://www.doubleai.com/research/compression-and-mechanistic-intervention

## YouTube

**Welch Labs 通过五个技术故事回顾全年。**在另一场对谈中，研究者 Kenneth Stanley 区分了解决已知问题的能力与提出原创想法的能力。

来源： https://www.youtube.com/watch?v=CPYJvyDx9QE, https://www.youtube.com/watch?v=iCjXAZuK9Zk

**两期视频在结果直观可见的环境中开展模型评测。**Kradle 的 Kemal El Moujahid 介绍了一款实时多智能体游戏；The Morpheus Tutorials 则在同一项 64 KB 编程任务上对比了来自 31 家提供商的 143 个模型。

来源： https://www.youtube.com/watch?v=mAmsZtWst5w, https://github.com/TheMorpheus407/morphdemo-benchmark, https://www.youtube.com/watch?v=fL459sSi6xk

**Cleo Abram 专访 Anthropic 的 Dario Amodei，探讨风险与 AI 控制权归属。**在另一场讨论中，Nick Beckstead 分析了两项加州法案，这些法案拟授权州政府限制针对更先进 AI 的研发工作。

来源： https://www.youtube.com/watch?v=GZ5yON9Bhpk, https://www.youtube.com/watch?v=IA-yuZJKxQo

**EconTalk 的 Russ Roberts 询问 Ethan Mollick，当智能体承担具体工作时，人类能贡献什么。**退休德勤（Deloitte）合伙人 Peter Vanderslice 则在另一期节目中介绍了企业采用 AI 的实际进展。

来源： https://www.youtube.com/watch?v=ZFyQkwF73ak, https://www.youtube.com/watch?v=16098Ms1WZg

**两位牛津大学（Oxford）数学家探讨 AI 如何改变数学证明工作。**Alain Goriely 思考了数学实践面临的危机；Marcus du Sautoy 则向《新科学家》（New Scientist）谈及，证明变得充裕后可能对选题产生何种影响。

来源： https://www.youtube.com/watch?v=gnOr9TbViPk, https://www.youtube.com/watch?v=RQAjmxA21yQ

**捷克与斯洛伐克人士探讨 AI 落地的成本账。**劳动力市场分析师 Tomáš Ervín Dombrovský 提到，按当前价格计算，自动化对部分企业并不划算；BOOSTERS 负责人 Martin Bulák 则讨论了网店是否应尝试投放 ChatGPT 广告。

来源： https://radiozurnal.rozhlas.cz/propousteni-kvuli-ai-se-dotkne-casti-lidi-apokalypticke-scenare-ale-nehrozi-rika-9665223, https://www.youtube.com/watch?v=VjZHTU4-qcE, https://www.youtube.com/watch?v=9vE6aH2Fi6c

## 简讯

**美中两国将贸易休战期延长至 2027年7月10日。**另有报道称，如果尚未签署的美国芯片法案未经修改即生效，中方可能实施稀土出口限制，相关措施目前仍在讨论中。来源： https://www.nbcnews.com/business/economy/us-china-extend-trade-truce-6-months-surprise-announcement-rcna616200, https://arstechnica.com/tech-policy/2026/12/chip-crunch-expected-to-worsen-in-2027-as-trump-warns-of-large-scale-trade-war/

**开放模型支持者在华盛顿展开行动，反对要求下载模型时验证身份。**此外，萨姆·奥尔特曼（Sam Altman）提议设立联邦机构为前沿能力设限，一名参议院调查人员则警告主要 AI 实验室不得报复举报人。上述动议的发起方与法律效力各不相同。

来源： https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight, https://techcrunch.com/2026/12/23/sam-altman-proposes-a-new-federal-agency-says-ai-safety-requires-the-attention-of-the-federal-government/, https://www.hsgac.senate.gov/wp-content/uploads/2026.12.23-Letters-from-Senator-Blumenthal-to-AI-Companies-on-Whistleblower-Retaliation.pdf

**美国证券交易委员会（SEC）工作人员就 Anthropic 首次公开募股（IPO）招股书中的措辞提出问询。**本周曝光的一份 11月意见函要求该公司采用行政令中对先进 AI 的表述。此外，在科罗拉多州废除其 AI 歧视法后，美国司法部撤销了针对该法的诉讼。

来源： https://www.sec.gov/Archives/edgar/data/2130357/000000000026010877/filename1.pdf, https://www.washingtonpost.com/technology/2026/12/23/sec-pressed-anthropic-comply-with-trumps-order-renaming-ai-super-intelligence/, https://www.justice.gov/opa/pr/justice-department-secures-relief-colorados-algorithmic-discrimination-law

## 商业简讯

**英伟达在前一日下跌 4.6% 后反弹逾 4%。**市场报道并未发现此次反弹背后有具体的 AI 相关诱因。来源： https://hnonline.sk/finweb/zahranicna-ekonomika/96320193-americke-akcie-posilnili-tahali-ich-vyrobcovia-cipov-nvidia-si-pripisala-viac-ako-styri-percenta

**据一则快讯报道，SK 海力士（SK Hynix）计划设立规模 13.4 万亿韩元的 AI 与半导体投资基金。**具体条款尚未公布。来源： https://www.bloomberg.com/news/articles/2026-12-23/sk-hynix-to-commit-10-billion-to-ai-semiconductor-fund
