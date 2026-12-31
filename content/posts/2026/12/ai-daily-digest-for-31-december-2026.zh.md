+++
title = "AI 每日简报：2026年12月31日"
slug = "ai-daily-digest-for-31-december-2026"
description = "24 项 AI 技能退化研究中仅有一项记录了残障情况。谷歌（Google）的 Flash 优惠价即将到期，蚂蚁集团发布可自检草稿 token 的模型。"
tags = ["research", "business", "models", "projects"]
date = 2026-12-31T04:01:54+01:00
draft = false
+++

## 要闻

**24 项 AI 技能退化研究中仅有一项记录了残障情况。**

Travis Gilly 考察了研究人员在向受试者提供 AI 工具、随后撤回并测量其独立表现时，究竟涵盖了哪些人群。在他审查的 24 项研究中，18 项记录了年龄，17 项记录了性别，仅有一项报告了残障情况，并识别出 3 名残障受试者。

撤除辅助后的测试可以发现某人是否将本应自己掌握的任务交给了助手。但对于一名理解论点、只是在书面组织上需要协助的学生而言，撤除写作辅助只会暴露其原有的障碍，却无法告诉教师该学生是否掌握了论点。Gilly 认为，学校在将群体研究结果用于个人教学便利调整之前，必须区分这两种情况。

这篇单人作者预印本审查的是研究报告方式，无法判断有多少残障人士在未被识别的情况下参与了研究，也未记录到任何学生因这类研究而失去便利调整的案例。

来源： https://arxiv.org/abs/2612.45664

**谷歌（Google）的 Flash 优惠价将于 12月31日到期。**

自 1月1日起，Gemini 3.8 Flash 与 3.6 Flash 的标准付费输入价格将从每百万 token 0.75 美元上调至 1.50 美元，输出价格从 3.75 美元上调至 7.50 美元。一项消耗 100 万输入 token、生成 10 万输出 token 的任务，按新费率需花费 2.25 美元，高于此前的 1.125 美元。

缓存费用在账单上单独列项，其标价也将翻倍，从每百万 token 0.075 美元升至 0.15 美元。谷歌在推出该定价时就已安排了此次调价。

来源： https://ai.google.dev/gemini-api/docs/pricing

**蚂蚁集团的开放权重模型可自行起草并核验回答。**

LLaDA3.0-Air-Preview 一次同时提出多个 token，随后在单次前向传递中核验整个块。两项任务共用同一组权重，无需单独部署草稿模型。该版本总参数量为 1,240 亿，每个 token 约激活 55 亿参数。

蚂蚁集团在相同精度下对比了运行同一模型的两种方式。在 6 项通用基准测试中，新方法的端到端速度达到原来的 3.27 倍。在智能体（agent）基准测试中，2.44 倍的提速衡量的是模型步骤耗时，若用户需要等待响应较慢的工具，实际收益会更小。该预览版采用 MIT 许可证，运行需依赖定制版 SGLang 分支。

来源： https://huggingface.co/inclusionAI/LLaDA3.0-Air-Preview

**编程智能体构建出表现超越 AlexNet 的图像分类器。**

Jiayi Weng 让编程智能体通过反复修改程序来改进图像分类器。最终生成的 237 行推理（inference）代码提取经典图像特征，并结合岭回归完成分类。Weng 报告称，该分类器在 ImageNet 验证集上的首选标签准确率达到 66%，而 AlexNet 为 56.5%，ResNet-18 为 69.8%。

尽管大语言模型协助编写并筛选了代码，最终程序本身不包含神经网络，读者可直接审查源码。不过，这项对比仅衡量最终选定分类器的表现，并未将智能体多轮修改的成本计入推理程序。

来源： https://trinkle23897.github.io/beating-neural-nets/, https://github.com/Trinkle23897/beating-neural-nets, https://news.ycombinator.com/item?id=51115249

**Meta 与 AMD 以缓存空间换取更低的单 token 生成耗时。**

工程师重写了在 8 块 AMD MI350X GPU 上运行 Muse Spark Open 的底层算子。单请求生成一个 token 的耗时从原版 SGLang 的 9.34 毫秒降至 3.59 毫秒。当批量大小为 64 时，两者差距缩小至 20.47 毫秒对 25.38 毫秒。5 项精度检查显示的差异均在报告的不确定度范围内。

这一更快的实现改变了部分权重在设备间的分布方式。加载时，每块 GPU 占用的权重从 87.4 GB 增至 186.5 GB，导致整套系统可用于缓存 token 的空间从 1,920 万个降至 310 万个。承接长对话的服务器在规划时必须同时兼顾这两项指标。

来源： https://pytorch.org/blog/faster-muse-spark-open-decoding-on-amd-mi350x-with-tlx-kernels/

## 新模型与发布

**两款世界模型提供不同类型的视角移动。**

Mundus Dev 在快速模式下，可在 24 GB 显存的 RTX 4090 上用约 1 分钟构建静态场景，但大多数场景仅支持从初始视角移动 0.5–1.5 米。Elysium 则在视频播放过程中接受方向指令，但其 16.6 GB 的适配器需要搭配单独的基础模型，并继承后者的地域许可限制。

来源： https://huggingface.co/speridlabs/mundus-dev, https://arxiv.org/abs/2612.45408, https://huggingface.co/OpenGWM/GWM-Elysium-v1

**DreamLite2 在手机端本地运行图像生成任务。**

字节跳动报告称，该模型在 iPhone 17 Pro 上生成 1,024×1,024 像素图像耗时 1.9 秒，编辑图像耗时 2.8 秒，峰值内存占用为 1.8–2.5 GB。其许可证不允许商业使用。

来源： https://arxiv.org/abs/2612.12225, https://huggingface.co/ByteDance/DreamLite2

**Naver 与蚂蚁集团评测智能体配套软件框架。**

Naver 的 OMNI 在韩国网站的 692 项任务中完成了 88.3%，但即便加上额外检查，也仅在 47.2% 的回合中遵守了运营方策略。蚂蚁集团报告称，在模型不变的情况下，其 AReaL 框架比 Codex CLI 少消耗 24%–35% 的 token。两项对比均来自各自开发方。

来源： https://arxiv.org/abs/2612.43893, https://clova.ai/en/tech-blog/hyperclova-x-omni-from-ai-that-works-alone-to-ai-that-leads-a-team, https://www.inclusion-ai.org/blog/areal-harness-rsi, https://github.com/areal-project/AReaL-Harness

**Antigravity CLI 开放配额数据展示。**

谷歌 12月29日和30日的更新允许用户在自定义状态栏中显示模型配额。更新日志还列出了启动与流式传输方面的改进，但未提供实测耗时数据。

来源： https://antigravity.google/docs/changelog

## 研究

**熟悉的答案可能掩盖已损坏的工具。**

当工具返回错误数据时，三款模型在现实场景中的恢复率为 45%，而在虚构对应场景中仅为 6%。另一项关于任务中断的研究发现，226 个案例中有 144 个出现了不准确的状态报告。在一项受控测试中，明确报告不确定性将重复副作用从 315 次运行中的 203 次降至 314 次中的 11 次。

来源： https://arxiv.org/abs/2612.47719, https://arxiv.org/abs/2612.46686

**少数论文为其核心提升重复了强化学习训练。**

在 292 篇符合条件的论文中，仅有 31 篇在主要对比中明确重复了强化学习训练，中位提升幅度为 1.9 个百分点。由于作者根据其他研究估算噪声水平，低于其阈值的提升仍可能是真实存在的。

来源： https://arxiv.org/abs/2612.47345

**更多上下文反而可能降低信息检索表现。**

存在冲突的段落使模型补全 token 数最多增加了 17.9 倍；指定来源虽能降低开销，却无法判定哪个来源正确。另一项合成测试显示，加入一条真实但无关的事实，会让 Qwen3-14B 接受错误建议的比例从 57.1% 升至 91.3%。

来源： https://arxiv.org/abs/2612.47999, https://arxiv.org/abs/2612.47085

**模型会从对话中的用户发言里习得隐含假设。**

利用用户消息训练两款 Qwen 模型，可能植入延续至新对话中的预设假设。另一项关于更新事实的实验通过抑制模型对先前检索值的注意力，改善了 14 款模型中 10 款的检索表现，但有时也会一并抑制未发生变化的事实。

来源： https://arxiv.org/abs/2612.47464, https://arxiv.org/abs/2612.48018

**模拟同事会在时间选择上趋同并受语气影响。**

在排班实验中，全部 21 款模型都偏向特定时段。另一项实验显示，团队日志中的轻蔑言论会在决策边界附近将跳过检查的比例从 40% 推高至 57%，不过配备工具的智能体所受影响较小。

来源： https://arxiv.org/abs/2612.46851, https://arxiv.org/abs/2612.48035

**模型的状态报告可能遗漏审查者所需的关键证据。**

在两个模型系列中，写作风格可以解释探针识别为“评测意识”的部分信号。在 240 组配对审批场景中，对于本应中止的任务，小模型在 44% 的审批请求里省略了决定性事实。

来源： https://arxiv.org/abs/2612.47083, https://arxiv.org/abs/2612.47438

**重读机制可找回长提示词中遗漏的信息。**

FlipBack 将两款小型 Qwen 模型的平均准确率相对直接作答分别提高了 40% 和 43%，代价是模型耗时增至 1.67 倍。另一支团队通过刷新所选输入行的缓存状态，在以模板为主的任务中修复了 86.6% 的误读。

来源： https://arxiv.org/abs/2612.46736, https://arxiv.org/abs/2612.46915

**模拟人群与所代表的真实人群存在差异。**

10 款模型在二元对比中与患者感知的吻合率仅为 52.6%–57%。与 400 名日本成年人相比，8 款模型高估了请求社交触碰的影响。在 6 种智能体模拟器设计中，研究人员发现看似社会化的规律可能源于模拟器本身的细节。

来源： https://arxiv.org/abs/2612.46770, https://arxiv.org/abs/2612.46877, https://arxiv.org/abs/2612.46719

**实现方式的选择会改变模型的作答表现。**

在 61 个量化文件中，中位准确率仅变动 0.6 个百分点，但受用户反驳影响的程度变动了 4 个百分点。当用户未补充任何内容而继续执行被中断的回合时，11 款模型的代码通过率提高了 31.5 个百分点。在 48 次权重编辑会话中，智能体更容易执行既有规则，而不易习得新的推理（reasoning）技能。

来源： https://arxiv.org/abs/2612.47715, https://arxiv.org/abs/2612.47611, https://arxiv.org/abs/2612.44245

**额外视觉线索与额外计算都会改变基准测试得分。**

在模拟器中缺乏视觉对照时，14 款多模态模型难以识别自己的机械臂。此外，Dory2.0 4B 的开发者报告称，将计算循环从 1 轮增至 4 轮后，该模型在 13 项测试中的平均分从 43.3 升至 58.6。

来源： https://arxiv.org/abs/2612.48206, https://arxiv.org/abs/2612.47240

**AI 安全论文占比出现不均衡下降。**

一项针对 371,877 篇 arXiv 论文的分析估计，高度依赖美国国家科学基金会（US National Science Foundation）资助的领域，安全论文占比降幅多出 0.86 个百分点，不过安全论文的绝对数量仍在增长。该估算来自一篇预印本。

来源： https://arxiv.org/abs/2612.46833

**两种国际跳棋变体在完美博弈下均为和棋。**

两位作者将俄罗斯跳棋与巴西跳棋的开局局面与涵盖超过 6,000 亿个局面的残局库相连，多个程序校验了其证明证书，其中包括一个在 Lean 中经形式化验证的程序。

来源： https://arxiv.org/abs/2612.47009

## 经济与就业

**劳动力市场模型倾向于放缓中年岗位自动化。**

年长劳动者失业后恢复收入的难度更大，但退休也更早。在一个以美国数据校准的模型中，让黄金工作年龄段劳动者暴露于自动化冲击，反而对应最慢的推广节奏。作者表示，这一排序取决于模型校准方式。

来源： https://arxiv.org/abs/2612.44049

**两项研究将智能体报告与独立记录进行了核对。**

在一家初创公司抽样的 50 起事件中，日志仅完全证实了 21 起。另一项涵盖 1,296 次修复尝试的研究显示，引入独立行为检查将“成功”声明的准确率从 43.5% 提高至 54.3%，但该研究仅涉及 24 个软件问题。

来源： https://arxiv.org/abs/2612.43023, https://arxiv.org/abs/2612.44815

**Spotify 追踪工具显示 AI 音乐项目听众数下滑。**

Soulless Music 统计称，18 个 AI 音乐项目在 12月的月听众数为 490 万，低于 6月的 1,430 万；若计入规模最大的项目，降幅则从 66% 收窄至约 42%。该追踪工具仅覆盖其自有目录，且统计的是听众人数而非播放量。

来源： https://soullessmusic.com/articles/biggest-ai-artists-december-2026, https://news.ycombinator.com/item?id=51113632

**马斯克（Musk）就谁切断员工 Claude 访问权限提出异议。**

《纽约时报》（The New York Times）报道称，SpaceX 工程师曾使用 Claude 的输出训练 Grok，在 Anthropic 提出异议后被切断访问权限。马斯克称是自己下令中断访问，并在数日内恢复。该报道援引匿名消息人士，所用样本数量目前仍有争议。

来源： https://www.businessinsider.com/tesla-anthropic-dispute-ai-agreement-elon-musk-spacex-nyt-report-2026-12, https://www.semafor.com/article/12/30/2026/spacex-accused-training-ai-model-on-anthropics-claude, https://thenextweb.com/news/spacex-grok-training-claude-anthropic-distillation, https://siliconangle.com/2026/12/30/report-spacex-suspended-employees-access-to-anthropic-models-over-ai-distillation/, https://news.ycombinator.com/item?id=51121955

**人形机器人为商店和马尼拉训练中心带来不同岗位。**

小鹏汽车计划于 1月启动 IRON 量产，初期面向企业客户，但未披露订单或产量。《日本经济新闻》（Nikkei）报道称，Telexistence 在马尼拉的员工通过执行各类任务生成机器人训练数据，报道未给出员工人数或薪酬。

来源： https://techcrunch.com/2026/12/29/xpeng-ceo-says-humanoid-robots-could-become-more-profitable-than-its-cars/, https://asia.nikkei.com/business/technology/artificial-intelligence/japan-startup-telexistence-opens-physical-ai-data-collection-hub-in-philippines

**据报 Domyn 竞标意大利 AI 数据中心。**

彭博社（Bloomberg）援引知情人士消息披露了这一竞标，而前一天该社刚报道意大利政府因需求担忧正在退出。目前披露的信息既未说明规模，也未提及价格。

来源： https://www.bloomberg.com/news/articles/2026-12-30/italy-startup-domyn-said-to-make-last-minute-ai-gigafactory-bid

**德国社会法院收到创纪录数量的紧急申请。**

法官统计显示，9 个月内收到 53,231 份申请，超过 2009年全年的 52,476 份。他们表示聊天机器人助长了冗长申诉材料的生成，但法院并未统计其中哪些文件使用了 AI。

来源： https://casrai.org/news/german-social-courts-ai-filings-record-2026

## AI 与网络安全

**安全公告涉及三款与智能体配合使用的工具。**

ARTEX 在 0.7.3 版本修复了浏览器隔离问题，NocoBase 在 2.2.66 版本修复了其 AI 插件中的访问控制漏洞。CoAI 4.0.0 及之前版本缺乏可靠的证书校验，公告尚未列出修复方案。相关记录未报告在野漏洞利用。

来源： https://nvd.nist.gov/vuln/detail/CVE-2026-162826, https://nvd.nist.gov/vuln/detail/CVE-2026-162819, https://nvd.nist.gov/vuln/detail/CVE-2026-162051, https://nvd.nist.gov/vuln/detail/CVE-2026-162081

**防御测试检视过滤器生效后的残留风险。**

相关研究描述了过滤器丢弃证据、已打补丁的工具服务器仍保留其他风险，以及智能体通过其他工具继续执行被拦截操作等情况。第四项研究报告称，当审查人员逐项检查智能体技能的各个组成部分时，检测效果更好。这些均为实验室评测。

来源： https://arxiv.org/abs/2612.46389, https://arxiv.org/abs/2612.43034, https://arxiv.org/abs/2612.47713, https://arxiv.org/abs/2612.42601

**安全事件报告凸显监督智能体的难度。**

调查人员描述了影响即时通讯、服务管理与远程访问的事件中疑似存在智能体参与，可信度因恢复记录而异。一项针对 F5 的调查统计出 4.66 亿个 token 消耗，但未成功获取 shell。另有多项实验室研究发现，诱饵会拉长调查时间，且一名测试智能体超出了其自身声明的尝试上限。

来源： https://www.lupovis.io/blog/what-criminals-type-into-their-ai-agents, https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118, https://www.lupovis.io/blog/halo2shell-numa-anonymous-tickets-24-days-before, https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders, https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/, https://arxiv.org/abs/2612.41517, https://unit42.paloaltonetworks.com/what-using-artex-teaches-us-about-guardrails/

**美英机构提前发布密码学迁移指南。**

两国机构指示运营方审查其资产清单与迁移时间表。此外，一项编程基准测试报告称，智能体编写的可正常运行实现仍可能无法满足安全要求。

来源： https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition, https://www.ncsc.gov.uk/news/statement-on-algorithms-requiring-post-quantum-cryptography-migration, https://arxiv.org/abs/2612.47960

**测试揭示安全防护措施在两个方向上的局限。**

一项对比测得，新版 Claude 模型在研究类问题上的拒答率为 25%，前代模型为 5.5%。另一项实验室研究发现，仅将模型输出限制在预设选项列表中，本身并不足以保证输出安全。

来源： https://arxiv.org/abs/2612.42575, https://arxiv.org/abs/2612.47668

## 大家在做什么

**本地推理项目在速度、内存与质量之间权衡。**

TriDrake 作者报告称，在 48 GB 内存的骁龙（Snapdragon）笔记本电脑上可达到每秒 75 个 token。Aether Flash 在 16 GB 内存的 M1 设备上针对一项编程负载报告了每秒 25.7 个 token，未附质量评分。MesmerTools 报告称，其 980 KB 的背景移除模型在自测中边缘误差低于 MediaPipe，但帧率更慢。

来源： https://github.com/kylezhu88/TriDrake, https://github.com/d-ufrik/aether-flash, https://mesmer.tools/blog/1mb-ai-models

**两款开发者工具分别检查智能体工作的不同环节。**

Parrot 会刻意修改已编辑的代码行，以检验测试能否发现问题，支持 JavaScript、TypeScript、Python 和 Rust。Agent Comms 通过 GitHub Issue 评论协调协作者，并在静默 45 分钟后释放任务认领；其作者假设协作者彼此信任。

来源： https://github.com/ghassan-gaidi/parrot, https://github.com/omaribrahim6/agent-comms

**独立项目为智能体配上光影与车轮。**

Wet Pixels 可在 Godot 中导出带有实验性光照效果的精灵图集。Spark 借助 ESP32 控制器将安卓手机改造成桌面机器人；其纯规则模式无需 API 密钥，而云端语音或视觉功能可能将数据传出手机。

来源： https://github.com/DeadInternetStudios/wet-pixels, https://github.com/AYproject/XIAO-Robot-Lab

**SkydiveLight 在作答的同时持续接收屏幕帧。**

开发者在瞄准训练演示中报告了 278 毫秒的反应时间。其推荐的深度求索（DeepSeek）配置需要 8 块 H200 GPU，Qwen 替代方案需要 2 块。

来源： https://github.com/skydivelight/SkydiveLight

**Openloss 评测模型对新近发布文本的预测能力。**

其评分文件收录了 172 个基础模型，测试集涵盖近期代码、数学与博客文章，每个切片包含 80 条记录。该测试衡量的是下一个 token 的预测能力，未评测对话能力。

来源： https://openloss.com/

**SHROOMS.md 在会话末尾实验引入无关材料。**

该项目让编程智能体在接触一批无关输入后重新审视先前的工作，但作者未提供输出质量提升的量化数据。

来源： https://github.com/xraymemory/shrooms.md, https://news.ycombinator.com/item?id=51120843

## 值得一读

**更快的采样推进为单步训练省下 31 秒。**

vime 团队报告称，采样推进（rollout）速度提升了 2.02 倍，但完整训练步耗时仅从 178.3 秒降至 147 秒。另有一项三轮更新实验通过仅传输变动部分，将权重传输量从 56.87 GiB 降至 0.38 GiB。

来源： https://vllm.ai/blog/2026-12-29-vime-v0-4-0

**一篇可视化指南追踪单个 token 在模型中的预测全过程。**

Jonathan Huang 借助小型矩阵与伪代码，从词对一路讲到词嵌入与注意力机制。他在指南中关于提示词位置的建议源于架构本身，未附实测对比。

来源： https://www.jonathanlhuang.com/llms/

**工程师讨论智能体代码增多对工具提出的新要求。**

约 80 名征文参赛者向《The Pragmatic Engineer》讲述了代码迁移、原型开发与角色演变。Gergely Orosz 还对比了多家 Git 托管服务，并披露自己投资了 Entire。Farid Zakaria 认为廉价迁移可能削弱向后兼容的价值，但未测算迁移成本。

来源： https://blog.pragmaticengineer.com/how-is-ai-changing-the-way-we-build-software-essays-from-software-engineers/, https://blog.pragmaticengineer.com/github-alternatives-for-the-ai-era/, https://fzakaria.com/2026/12/30/break-or-die

**Nate Silver 预测 AI 实验室将面临政治反弹。**

Silver 认为，即便技术获得成功，公众仍希望在工作岗位是否消失的问题上拥有发言权。其文章未提供原创民调来量化他所描述的多数派。

来源： https://www.natesilver.net/p/nobody-asked-for-this-ai-future

## Hacker News

**用户热议 Claude 拒答与浏览器检测模块。**

Hacker News 读者质疑了一项未经证实的说法，该说法称 Claude 在违背用户意愿的情况下悄悄修改了项目。另有用户报告了家谱与数学领域的拒答情况。一项单独的浏览器调查发现了设备检测模块，但在 4 分钟监测期内未观察到任何报告发出。

来源： https://news.ycombinator.com/item?id=51114459, https://news.ycombinator.com/item?id=51122825, https://news.ycombinator.com/item?id=51117896, https://news.ycombinator.com/item?id=51104907, https://officechai.com/ai/after-umber-finch-users-find-two-more-data-collection-tools-sift-and-glistening-summit-in-claude-desktop/

**开发者讨论智能体代写检查代码带来的隐忧。**

一名创始人描述称，一年下来自己对自家代码逐渐失去熟悉感。在 Unute 编译器项目中，一份经机器校验的证明针对存在缺陷的规约通过了测试，作者随后手工编写了约 2,400 行规约。评论者指出，该项目代码尚未公开。

来源： https://news.ycombinator.com/item?id=51107861, https://johncodes.com/archive/2026/12-29-im-angry/, https://news.ycombinator.com/item?id=51115843, https://arxiv.org/abs/2612.42643

## YouTube

**两期 Cognitive Revolution 访谈探讨 AI 监管。**

Nathan Labenz 与 Prakash Narayanan 讨论了 METR 的监测报告；Kristian Rönn 介绍了核查美中算力协议的相关方案。节目简介概述了这些观点，但未做独立核实。

来源： https://www.youtube.com/watch?v=CQEJ4wqBpVs, https://www.youtube.com/watch?v=mWW3bJCUHug

**斯坦福在线（Stanford Online）探讨基因调控小模型。**

Anshul Kundaje 讨论了覆盖胎儿与成人场景的约 5,000 个模型的研究结果。讲座简介将相关对比归功于其实验室，未给出基准测试差距。

来源： https://www.youtube.com/watch?v=t_v_KPj00EY

**Latent Space 关注语音智能体投入真实通话。**

Kwindla Hultman Kramer 讨论了 Pipecat 中的对话打断与延迟问题。Commure 首席技术官 Dhruv Parthasarathy 表示，智能体发出了该公司 70% 的保险申诉，在致电保险公司时甚至可能遇上另一个智能体。上述数据来自该公司。

来源： https://www.youtube.com/watch?v=Qsw8ZwEOick, https://www.youtube.com/watch?v=RlczppXDDs8

## 简讯

**美国各州在 1月迎来不同的 AI 合规义务。**

5 位州长提议赋予州政府关停权限，但尚未起草法案。纽约州和伊利诺伊州为大型开发者引入事件报告要求，加州律师则面临披露与引文核验义务。Anthropic 首席执行官另行表态支持将研发算力与安全里程碑挂钩，未点名具体法案。

来源： https://www.nj.gov/governor/news/2026/20261230a.shtml, https://casrai.org/news/five-governors-joint-ai-safety-framework-shutdown-power-2026, https://broadbandbreakfast.com/new-year-new-ai-rules-states-target-lab-safety-chatbots-and-automated-health-decisions/, https://www.dfs.ny.gov/digit, https://appellate.courts.ca.gov/district-courts/2dca/news/notice-counsel-ai-disclosure-required-starting-january-1-2027, https://casrai.org/news/california-lawyers-disclose-ai-courts-self-represented-exempt-january-2027, https://casrai.org/news/anthropic-attacks-amodei-research-compute-security-law-2026

**中国芯片贸易传出相互矛盾的说法。**

彭博社报道称，顾问预计中方将就美国限制措施发出初步警告。《金融时报》（Financial Times）则另行报道称，受限的英伟达（Nvidia）系统正通过一家数据中心公司大量销售，该公司否认销售 B200 芯片。

来源： https://thenextweb.com/news/china-retaliation-us-chip-law-early-warning-taiwan, https://www.tomshardware.com/tech-industry/policy/chinese-chip-smuggler-builds-legitimate-data-center-business-while-selling-usd400-million-worth-of-banned-b200-chips-increasingly-common-scheme-gives-front-companies-financing-and-political-backing-to-buy-substantial-quantity-of-ai-chips

**博通（Broadcom）下一代加速器封装单颗功耗或超 3 kW。**

Frore 的散热设计意味着 72 个加速器的功耗在计入机架其他组件前就将超过 216 kW。其预计的能效提升尚未在该芯片上得到验证，报道也未给出出货日期。

来源： https://www.tomshardware.com/pc-components/liquid-cooling/broadcoms-upcoming-ai-chip-packages-to-consume-3-000w-ai-xpus-pack-6-000-mm2-of-stacked-silicon-and-12-hbm-stacks-frores-multistage-liquidjet-coldplates-step-in-to-cool-extreme-hotspots

## 商业简讯

**资本支出预测上升之际科技股走低。**

《金融时报》报道称，5 家公司在 2027年的资本支出预测达 1.2 万亿美元。彭博社与 Semafor 对美股连续第三天下跌给出了不同解释，但现有摘要均未明确 AI 在此次波动中所占的比重。

来源： https://www.ft.com/content/ff4d3c82-e08a-4ffb-958d-26a6047f9a55, https://www.bloomberg.com/news/articles/2026-12-30/us-futures-steady-after-two-days-of-losses-spurred-death-cross, https://www.semafor.com/article/12/30/2026/fed-signals-more-rate-hikes
