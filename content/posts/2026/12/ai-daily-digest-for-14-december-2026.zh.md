+++
title = "AI 每日简报：2026年12月14日"
slug = "ai-daily-digest-for-14-december-2026"
description = "加州将要求雇主列明因自动化而消失的岗位。GitHub 修正了 Copilot 使用统计，DeepMind 测试了两种缓解电网过载的方法。"
tags = ["business", "tools", "research", "agents"]
date = 2026-12-14T04:04:30+01:00
draft = false
+++

## 要闻

**加州将要求雇主列明因自动化而消失的岗位。**

从 2027年1月1日起，适用新规的雇主如果认定大规模裁员、搬迁或停业完全或在很大程度上源于自动化，就必须在加州 WARN 通知中注明属于技术替代。据劳动法律师事务所 Littler 介绍，通知须写明技术取代了多少个岗位、员工原来的工作地点和职责，以及接手工作的是哪类系统。

一个部门整体撤销时，员工失去岗位的原因可能各不相同，这一区分对他们很重要。自动化的影响达到何种程度才算重大，法律留给雇主自行判断。州就业部门将按季度公布汇总数据，记录雇主申报的情况，细节之多在新闻公告中并不常见。

来源： https://apcp.assembly.ca.gov/media/1199, https://www.littler.com/news-analysis/asap/california-amends-its-warn-act-again

**GitHub 修正了雇主用来跟踪 Copilot 普及情况的两项统计。**

过去，开发者即使没有单独使用云端智能体（agent），只要用 Copilot 做过代码审查，也可能计入云端智能体用户数。一次审查还可能在后台启动多个会话，每个会话都算一次审查。GitHub 从 12月10日的报表起修正了这两项指标。因此，即使开发者的工作方式完全没变，团队当天的活跃度也可能出现下降。

此前的数据仍沿用旧口径。接下来 28 天内，滚动统计可能同时包含新旧两种口径的数据。GitHub 表示，token 总量、请求数、AI 点数和计费均不受影响。另据 GitHub 介绍，符合条件的订阅用户按量使用 GPT-6.3 Astra 时，按提供商的标价付费。更新日志未列出每个 token 的价格。

来源： https://github.blog/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/, https://github.blog/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/

**DeepMind 在模拟电网中将线路过载减少了 31%。**

输电运营商无需新建线路也能重新分配电力，既可以调整移相变压器的设置，也可以断开或闭合开关。DeepMind 分别为这两类决策构建了模型，再将预测结果交给求解器，核查电力在电网中的流向和分布。

在包含 1,000 多座变电站和 29 台可调变压器的模拟电网中，CANOS-PST 缓解过载的效果与传统优化器相当，运行速度约为后者的 100–1,000 倍。CANOS-Switch 将过载减少了 21%，快速近似算法为 10%，速度较慢的求解器约为 20%。这些数据来自 DeepMind 在合成电网上的测试，两项结果都没有衡量实际调度室中的表现。

来源： https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/, https://arxiv.org/abs/2612.08029

**开发者把波兰家乡做成了面积达 144 平方公里的游戏地图。**

Bartosz Kotrys 想带游客看看库多瓦-兹德鲁伊（Kudowa-Zdrój）市中心，女儿们则想步行去祖父母家。他用了三周的业余时间，通过一台旧 Echo Dot 上的语音助手指挥编程智能体开发并测试了一款浏览器游戏。如今地图已越过捷克边境，延伸到一座机场。

Kotrys 称，第一周约有 1,000 名玩家。他导出的用量记录显示，370 个对话线程共消耗 75.4 亿个 token，其中 74.1 亿个是命中缓存的输入 token。他支付的订阅费略低于 100 美元，据他估算，按短上下文 API 费率计算，记录中的工作量需花费 2,791 美元。期间数次重置用量上限，加上一次计量错误，影响了这项比较。

来源： https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/

**Modal 发现，Rubin 吞吐量大幅提高，每焦耳运算量的增幅却小得多。**

据 Modal 工程师估算，Rubin 的稠密 FP4 运算吞吐量约为 Blackwell Ultra 的 2.3 倍，从高带宽内存到处理单元的带宽为后者的 2.4 倍。达到额定上限时，功耗也约为后者的 2.1 倍。作者估计，每焦耳可完成的运算量提高了约 10%。

计算内核从哪里读取数据会影响表现。Modal 测得，本地读取速度为 8.6 TB/s，跨裸片读取则为 3.6 TB/s。在一个验证步骤中，调整数据存放位置使执行时间缩短了 4%–5%，能耗降低了 2%–4%。Modal 销售推理服务，测试用的是自家工作负载。增幅最大的情况只出现在特定内核和批量大小下。

来源： https://modal.com/blog/reprogramming-rubin

## 新模型与发布

**GitHub 为 Copilot CLI 和 SDK 加入决策模型。**

一次调用最多可围绕同一份材料提出 32 道选择题或评分题，并返回每个答案的概率。所有套餐都可通过编程方式使用预览版。GitHub 未公布基准测试结果、价格或模型规模。

来源： https://github.blog/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/

**Claude Code 2.1.346 调整了提示词构建失败时向自动化程序返回的状态。**

遇到这类故障时，文本和 JSON 模式现在都会以状态码 1 退出。新版还禁止沙箱内的程序改写已安装的软件，并修复了超时时间超过 10 分钟的命令提前终止的问题。

来源： https://github.com/anthropics/claude-code/releases

**英伟达（Nvidia）按评测许可发布 EgoHand-v2-EA 权重。**

发布页面显示，这是 12月11日上传的 Cosmos3-Nano 微调版。公开元数据没有说明任务、模型规模或基准测试结果。

来源： https://huggingface.co/nvidia/EgoHand-v2-EA

## 研究

**短至“an”的冠词也能体现模型看似提前做好的规划。**

研究人员用 Qwen3 做职业名称补全测试，重放中间出现的冠词，就能重现名词首个 token 出现概率实测变化的 82%–94%。干预实验还发现，即使固定冠词，模型内部仍有影响。这一结果仅涉及该项语言任务。

来源： https://arxiv.org/abs/2612.17960

**增加循环有助于模型提取事实，却很少能帮它们关联两条从未一起见过的事实。**

在 52,827 条事实性查询中，如果两条事实从未同时出现，受测的循环模型就很难作答。另一篇配套预印本在训练中让尚未执行的操作保持可读，训练最多只涉及两跳，测试时在 2,048 跳下仍达到 99.92% 的准确率。这一结果来自规则受控的合成任务。

来源： https://arxiv.org/abs/2612.17704, https://arxiv.org/abs/2612.15632

**视觉模型对部分平面色彩的敏感度与人相当，在三维物体上仍有差距。**

研究人员让人和 22 种模型配置接受相同的辨异测试，采用相同的判定阈值。模型越大，通常能分辨的色差越小。在渲染物体上，没有一种配置的总体敏感度达到人类水平。这项任务也无法揭示背后的内部机制。

来源： https://arxiv.org/abs/2612.18387

**措辞稍有变化，模型就失去了训练中学会的判断说话者知情范围的能力。**

描述中引入第二组物体后，四个开放模型的平均选择性降到 30% 以下。采用成对样例训练时，在一种 40 亿参数模型配置下，两个样例同时可见时选择性达到 100%，单独呈现时平均为 30%，相差幅度达 25 个百分点。测试只涉及一种语言现象。

来源： https://arxiv.org/abs/2612.14399

**即使没有分级奖励，小模型也能从失败的尝试中学习。**

研究人员称，在高难度数学题上，Qwen3-4B 在 4,096 次尝试内解出的题目多于参数冻结的模型。对于两者都能解出的题目，前者也更早找到首个解。摘要未列出提升百分比，也未与更强的训练方法比较。

来源： https://arxiv.org/abs/2612.15433

**测试模型本该遗忘的内容时，量化发布版的表现可能与原版不同。**

一篇以小模型和 TOFU 基准测试为对象的预印本发现，部分压缩版的答案出现概率回升，幅度相当于此前降幅的 18%–46%，普通量化下则为 0.4%。三种方法中，只有一种让模型重新明显偏向正确答案。检查打包发布的模型需要拿到全精度版本。

来源： https://arxiv.org/abs/2612.13071

**探针在优化代码运行前预测到程序崩溃。**

作者称，受试者工作特征曲线下面积（AUROC）达到 0.85，探针还能迁移到未见过的问题上。测试对象是模型生成的启发式优化算法。 来源： https://arxiv.org/abs/2612.16837

**研究人员教模型只修改因新指令而失效的推理步骤。**

作者称，在训练领域之外的数据集上，模型比未经这项训练时提高了 4.1–8.6 个百分点。评测采用合成数据生成流程。 来源： https://arxiv.org/abs/2612.17973

**优化器利用已保存的梯度统计量减少遗忘。**

作者称，无需重放旧样例，多种架构的表现都有改善，包括预训练的 GPT-2。保存历史记录要占用内存，摘要未说明改善幅度。 来源： https://arxiv.org/abs/2612.16785

**研究人员在预训练中调整了“day to day”等短语的出现频率。**

样例的多样性和频率分布都会影响泛化能力。研究只涉及一种英语结构。 来源： https://arxiv.org/abs/2612.17869

**一项脑电图（EEG）测试将 15 个预训练编码器与随机初始化的同构版本作比较。**

作者称，在不同患者组之间，相关系数达到 0.95。经过多重比较校正，8 项预注册预测中有 6 项成立。该指标在脑电图模型上接受了测试。 来源： https://arxiv.org/abs/2612.16910

## 经济与就业

**工资模型解释了为何单看薪酬无法判断劳动者是否低估了 AI 的影响。**

Joshua Gans 和合著者用模型模拟劳动者如何在受自动化影响程度不同的职业之间做选择。如果人们对风险的看法不同，最乐观的人可能会选择受影响最大的岗位。这篇美国国家经济研究局（NBER）工作论文给出了理论解释，未提供新的工资数据，也未估计影响大小。

来源： https://www.nber.org/papers/w36094

**德国一家移动运营商称，25 人借助数百个智能体搭建了服务系统。**

Simsalasim 创始人 Lars Hinrichs 告诉德国《商报》（Handelsblatt），团队为计划推出的每月 10 欧元不限流量套餐开发了计费和客服软件。自建系统也意味着运营商要承担维护工作和法律责任。服务尚未上线，创始人没有提供正常运行时间、成本或缺陷数据。

来源： https://www.handelsblatt.com/technik/it-internet/simsalasim-xing-gruender-baut-mobilfunkanbieter-mit-ki-agenten/100273730.html

**中国机器人企业付费请表演者反复跳舞，采集训练数据。**

据《南华早报》（South China Morning Post）报道，表演者要在传感器前把一组动作重复七八次，有时甚至几十次。报道对比了机器人娴熟的芭蕾舞动作和拿杯子、处理衣物时的困难。可查阅的报道内容没有给出报酬或成功率数据。

来源： https://www.scmp.com/tech/tech-trends/article/3377814/how-chinese-firms-breathed-life-dancing-robots-will-they-ever-outperform-humans

## 提示词技巧

**一款编程插件帮助了最弱的模型，却提高了最强模型处理每个问题的成本。**

Ajay Chavda 引用了 Randal Olson 对 42 个问题的测试。启用插件后，最强模型的解决率从 65.5% 降至 54.8%，成本中位数从 0.75 美元升至 2.19 美元。最弱模型的解决率从 27.4% 升至 34.5%。Chavda 另称，在自己的系统中，模型外部的检查机制拦下了 3,787 次工具调用。他还没用 Olson 的基准测试检验自己的指令。

来源： https://ajaychavda.com/blog/turn-off-superpowers-frontier-models, https://news.ycombinator.com/item?id=50872677

**Mopan 把像素画设计要求转化为助手可对照截图逐项检查的标准。**

团队要求只用一块画布、按整数倍缩放、调色板包含 32–48 种颜色。建议的行走循环动画用 6–8 帧。这份指南推广团队自己的工具，没有提供实测改进数据。

来源： https://mopan.ai/blog/how-to-make-real-pixel-art-games-with-ai

## 大家在做什么

**Carillon 将一个 350 亿参数模型拆分到 16 台租来的 CPU 服务器上运行。**

Luca Persichini 称，在模拟的千兆网络连接下，单用户速度为每秒 55–80 个 token，8 名用户同时使用时每人每秒 18.2 个 token。单用户对比中，一台 64 核机器更快。原型运行在 Linux 上，尚未在实体办公电脑上试过。

来源： https://github.com/lucapersichini/carillon

**分支输出头只读一次上下文就回答了五个问题。**

在 150 道 SQuAD 问题上，改造后的 Qwen3 0.6B 用时 1.99 秒，完全匹配率为 56.0%，分别调用则用时 10.27 秒，完全匹配率为 56.7%。作者给出的准确率区间上下各约 8 个百分点。测试在一台笔记本电脑上完成，各题答案简短且相互独立。

来源： https://rev0.codes/research/subagents-are-inefficient

**一项 Vulkan 优化让一款 Radeon 显卡提速，在另一款上却没起效。**

vk-evolve 维护者称，在 RX 6800 XT 上，提示词长度为 8,192 个 token 时，注意力计算提速 18%–19%。在 RX 9070 上的独立测试发现，五个通过正确性检查的补丁均未带来可重复的端到端提速。RDNA 3 尚未测试。

来源： https://accursedgalaxy.github.io/vk-evolve/

**OXIL 在一台苹果（Apple）M1 Max 设备上加快了长提示词处理。**

作者称，冷启动处理 16K 个 token 的提示词时，速度达到每秒 717 个 token，oMLX 为每秒 376 个。随着机器升温，持续解码速度下降。首版只支持 MLX 格式的 Qwen4-35B-A3B 架构。

来源： https://github.com/zach0028/oxil

**KennelBench 跟踪编程智能体为犬只日托服务 API 做 18 轮修改的全过程。**

隐藏测试包括强制停止后的恢复，以及每秒 50 次请求的负载。项目列出了 29 次已完成的运行。每种语言只跑三次，结果仍有很大不确定性，未经测试的组合所列成本均为估算值。

来源： https://www.kennelbench.pet/

**一块已有 26 年历史的 GeForce 2 MX 跑起了小型语言模型。**

Mike Ayles 称，他的 2,780 万参数模型每秒可生成 8.4–8.6 个 token，30 道固定问题答对了 27 道。演示需要额外硬件，公开的测试设备也只在开机时可用。

来源： https://www.mikeayles.com/geforce2llm/

**Pirate Face 通过 BitTorrent 分发模型文件。**

项目方称，客户端会对照 Hugging Face 的哈希值校验文件，即使发布页面消失也能找到共享副本。能否持续下载取决于是否有人做种。 来源： https://github.com/pirateface/pirateface_cli

**开发者测试显示，Turbo.cpp 加载一个 30 亿参数量化模型耗时 140 毫秒。**

这款早期的 x86-64 引擎生成的前约 20 个 token 与贪心解码结果一致。项目自述文件未提供与 llama.cpp 的生成速度对比。 来源： https://github.com/rithvik-708/turbo.cpp

## 值得一读

**Eugene Yan 展示了同一项评测如何得出不同分数。**

在同一种 LiveMCPBench 配置下运行 23 次，得分从 57.9% 到 76.8% 不等。在 Anthropic 工作的 Yan 引用其他团队的测量结果，主张审查评分程序，并跟踪人工复核和返工情况。

来源： https://eugeneyan.com/speaking/neurips-2026

**Joan Cabezas 用模型推算 AI 营收再次跃升所需的条件。**

按他的情景推演，如果没有新一轮激增，2027年12月的年化营收将接近 5,000 亿美元。如果出现更强劲的增长，年化营收将达到 1 万亿美元。后者需要约为当前 5.7 倍的算力，或提高单位算力的营收。这项推测性拟合依据的是两次已观察到的激增，两次都由同一家实验室推动，部分营收数据来自估算。

来源： https://epochai.substack.com/p/what-happens-if-ai-revenue-growth

**Simon Willison 用 Astra 和六张生成的图片制作了一段 30 秒的视频。**

他用代码生成声音和动画，没有使用视频模型。在另一次 Blender 试验中，一只鹦鹉的面部与身体动作失去了同步。这些实验反映的是个人使用 200 美元订阅套餐的体验，没有设置对照组。

来源： https://simonwillison.net/2026/Dec/13/astra-is-a-beast/

**Apify 称，10月向工具开发者支付了超过 200 万美元。**

首席执行官 Jan Curn 在《Latent Space》节目中说，支付额约为上年同期的四倍。该数字来自交易平台运营方，未经审计。

来源： https://latent.space/p/apify/

**Shot-scraper 现在可按操作清单录制浏览器会话。**

Simon Willison 开发的命令接受智能体可编写的 YAML 文件。发布说明没有量化录像能帮审查人员节省多少时间。 来源： https://simonwillison.net/2026/Dec/13/shot-scraper-video/

## Hacker News

**围绕 AI 文本总量的争论，焦点在于哪些文字算数。**

SID Research 估计，到 12月，模型累计生成的文本量将达到人类全部数字文本存量的约 1.7 倍。该估算依据 2024 年的数据外推，即使无人阅读或保存也计入生成量。Hacker News 读者质疑这两种存量是否有可比性。 来源： https://news.ycombinator.com/item?id=50879862, https://www.sid.ai/research/llm-output-vs-human-text

**Armin Ronacher 关注谁会阅读智能体为彼此设计的语言。**

他认为，Rust 能在执行前给智能体提供有用的反馈，但编译耗时和磁盘占用会给并行工作带来负担。文章从工程角度展开论证，对另一家公司迁移过程的描述来自转述。 来源： https://news.ycombinator.com/item?id=50878383, https://lucumr.pocoo.org/2026/12/13/a-language-for-nobody/

**一款开放权重音乐模型让音乐人可操控的工具受到关注。**

在 Hacker News 关于 Ace Music V1 Flash 的讨论中，一些参与者更想要音频转 MIDI 功能和可控的乐器，而非整首歌曲生成工具。讨论没有提供对比测试数据。 来源： https://news.ycombinator.com/item?id=50874344, https://github.com/ACE-Music/ACE-Music-V1-Flash

**Grafana 的可观测性模型引发讨论，故障调查人员能看到哪些信息成为焦点。**

一名读者质疑这些模型在 Grafana 自家排行榜上的名次。另一名读者指出，调查故障需要代码和历史工单。这些都是评论者对厂商此次发布提出的异议。 来源： https://news.ycombinator.com/item?id=50843120, https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/

## YouTube

**Baseten 演示如何保留编程客户端并更换推理服务商。**

在《AI Engineer》节目中，Francisco Javier Arceo 跟踪了一条请求经过客户端和 vLLM 服务器的过程。服务器负责处理工具和对话状态。演讲还包括 Codex 演示。 来源： https://www.youtube.com/watch?v=8qaJcrhTraA

**Ivan Leo 介绍如何把重复设置上下文的工作交给可复用的工具。**

这位谷歌（Google）DeepMind 工程师在《AI Engineer》演讲中展示了自己在 Antigravity 中的工作流程，把设定目标和核实结果留给人来做。 来源： https://www.youtube.com/watch?v=GURwzKssTnk

**Databricks 工程师演示如何从代码审查推进到修复并通过测试。**

在《AI Engineer》节目中，Elise Gonzales 和 Bradford Chang 展示了 Omnigent 如何配合 GitHub Actions、可配置的审查规则和人工审批工作。 来源： https://www.youtube.com/watch?v=TqWEJhxcWzk

**微软（Microsoft）AI 部门负责人呼吁美国明年立法。**

Mustafa Suleyman 在《Bloomberg Tech》节目中表达了对欺骗行为的担忧，并介绍了采用更便宜的专用模型的策略。这些是市场参与者的看法和计划。 来源： https://www.youtube.com/watch?v=JQBUv2zvEIU

**据彭博社（Bloomberg）报道，高盛（Goldman Sachs）正考虑缩减初级岗位招聘。**

《Bloomberg Tech》节目称，拟议的缩减幅度至少为 10%，没有给出作为基数的招聘人数。高盛尚未宣布这一政策。 来源： https://www.youtube.com/watch?v=rPQfWxO8dNY

**彭博社报道，旧金山租金中位数同比上涨 22%。**

Sarah Holder 在《Bloomberg This Weekend》节目中将部分涨幅归因于 AI 带来的财富。这是记者对涨价原因的解读。 来源： https://www.youtube.com/watch?v=jbcH7crKutI

**《The Cognitive Revolution》探讨智能体如何动用真实资金。**

本期节目讨论了 Andon Labs 的一项实验，其中自主运行的模型未能盈利。节目还谈到 AI 将如何获取经济价值。这一更广泛的预测来自主持人援引的分析人士。 来源： https://www.youtube.com/watch?v=11fgc9bbytM

**Yanis Varoufakis 主张改变机器和数据的所有权制度。**

他在 Institute of Art and Ideas 的演讲从政治角度讨论了推荐算法和广告。 来源： https://www.youtube.com/watch?v=tjHAQEyXVF4

**Aktuality.sk 探讨斯洛伐克管理者应把哪些经营决策交给他人或系统。**

这期斯洛伐克语《Živé》节目区分了处理发票和向管理层提供建议两类工作。节目简介未提供采用率数据。 来源： https://www.youtube.com/watch?v=ViFwfEhuyJw

**Jack Clark 公开了 Anthropic 面向新员工的演讲。**

在这期《Inside Anthropic》节目中，一位联合创始人从自己的角度介绍了公司。公开简介很少提及演讲的具体内容。 来源： https://www.youtube.com/watch?v=RgXOg5SzkWM

## 简讯

**AIR Research Lab 称，一场攻击波及 400 多个代码仓库。**

这家安全厂商统计，截至 12月10日，约有 50 个账号受影响。厂商表示，公开可检索的记录并不完整，无法确定行动发起者收到了哪些信息。调查结果仅反映当时的情况。 来源： https://www.air.security/blog-posts/ai-hulud
