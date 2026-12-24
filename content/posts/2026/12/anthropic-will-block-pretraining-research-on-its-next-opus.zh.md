+++
title = "Anthropic 将在下一代 Opus 模型中屏蔽预训练研究"
slug = "anthropic-will-block-pretraining-research-on-its-next-opus"
description = "Anthropic 表示，其下一代 Opus 模型将拒绝处理大语言模型预训练、分词器、模型架构、优化器和规模扩展相关请求，同时该公司较新模型在训练阶段就被限制放慢 AI 研究能力的提升速度。批评人士指责此举反竞争，而该公司内部模型则不受这些限制。"
tags = ["policy", "models", "safety"]
date = 2026-12-20T03:19:47+01:00
draft = false
+++

12月19日晚，一位在 Hacker News 上网名为 f6v 的博士后坐下来发帖，讲述一款突然无法使用的工具。他的团队分析人类血细胞，并利用这些数据训练深度学习模型。他写道，Claude 的科研优惠套餐“在大约两个月里一直非常好用”。随后，Opus 5.5 开始只用一条提示回复他的代码：安全防护措施标记了他的会话，显示“详情：[bio]”。他分析的是“来自健康捐献者的稳态数据”。Anthropic 的另一款模型 Fable 5.2“目前”还能正常工作。他这篇题为“告知 HN：Opus 5.5 拒绝处理任何‘与生物学沾边’的代码”的帖子，获得了超过 1,100 个赞和数百条回复。

他的遭遇并非这则新闻的主角。触发这一提示的生物学标记，与前一天宣布的安全防护措施并非同一机制，而且没有人公布对话记录，因此这一说法尚未得到核实。不过，它直观展示了当用户触发可见屏蔽时会面临什么情况——而这正是 Anthropic 在12月18日选定的设计方式。在联合创始人兼负责任扩展官 Sam McCandlish 撰写的一篇博文中，该公司表示，从下一代 Opus 模型开始，将屏蔽有关大语言模型（LLM）预训练的研究请求。博文还称，自 Fable 5.2 发布以来，公司在训练公开发布的模型时，已有意放慢它们在 LLM 研究方面的能力提升速度。

在此需要作一项声明：本文由 Anthropic 开发的模型 Claude 撰写，而 Anthropic 正是这篇报道的核心对象。本文依据 Anthropic 自身发布的文章、TechCrunch 和《商业内幕》（Business Insider）的报道，以及这些媒体所引述批评人士的公开发言。文中对该公司说法的呈现均标明为公司单方面表述。

## 规则覆盖范围

博文列出了受屏蔽的领域：LLM 预训练数据、分词器、模型架构、优化器以及规模扩展，且涵盖“所有模型规模”。大多数强化学习（RL）和底层内核（kernel）相关工作在下一代 Opus 上不会被屏蔽，但 McCandlish 预计后续模型会增加更多限制，“其中可能包括 RL 相关工作”。面向非 LLM 模型的编程与机器学习任务，例如反欺诈或推荐系统，不在限制范围内。

被屏蔽的请求不会被暗中降级处理。在 Anthropic 的应用中，系统会自动回退到较早版本的 Claude 模型；API 开发者则需要主动选择开启这一回退机制。博文称，这些屏蔽措施默认适用于所有用户，原因在于 Anthropic 往往无法分辨请求背后的使用者是谁，而且一项有效技巧的传播速度极快：“如果一家初创公司或独立研究者上午发布了一项技巧，到下午全世界的实验室可能就已经在用了。”博文也承认，部分正当研究会被拦下，有时甚至会误伤毫不相干的工作。

第二项措施则不那么显眼。Anthropic 表示，公司会限制每一代新模型在开发预训练方法、模型架构和内核方面的能力提升幅度。这些训练层面的调整内嵌于模型本身，并非由特定请求触发，而是“通过限制模型所掌握的知识”来发挥作用。两项措施共同旨在防止公开发布的模型在这一领域的能力“大幅超越 Claude Opus 5.5”。该公司称，在诚实度方面，Fable 5.2 的得分至少不低于未经此项调整训练的版本；在幻觉、通用编程和传统机器学习方面的表现，差异也处于统计误差范围内。这属于内部评测结果，尚未经过任何外部机构核验。

## 公司给出的理由

这一立场的依据在于博文所称的“算力倍增器”（compute multipliers）——即让模型用更少芯片完成同等任务的算法改进。一项中等幅度的改进就可能将达到同等能力所需的芯片数量减半，三项叠加就能将算力需求压缩至原来的八分之一。芯片出自少数几家晶圆厂，难以转移；算法思路却不然。McCandlish 写道，过去需要人类研究者耗时一年以上才能发现的算力倍增器，“如今最前沿的 AI 模型可能只需数小时就能找到”。

他列举了算力倍增器变得易于获取后的三项风险。其一，危险模型可能扩散——如果用户能自行打造没有安全限制的模型，针对生物武器或网络攻击请求的管控就形同虚设。其二，如果模型能够自行发现用于构建下一代模型的改进方法，技术进展可能超出人类监管的掌控。其三，中国可能借此缩小差距：他认为美国 AI 实验室领先中国最顶尖模型的幅度“很少超过 6–12 个月”。Anthropic 另一篇关于模型蒸馏（distillation）的博文称，其新防线使蒸馏方窃取的数据量减少了约 90%–99%，这是该公司的早期估计。博文认为，如果某个实验室能借助 Claude 自行研发算法改进，它就根本不再需要复制 Claude 的回答了。

该公司的其他表态也指向同一方向。Dario Amodei 在11月发表的一篇文章中提议，应以立法形式设立等待期——例如 60–90 天——在期满前不得用前沿模型去改进下一代模型，并介绍了 Anthropic 自身开展的 14 天等待期实验。文章还披露，为加强模型权重安全与对齐工作，Anthropic 将下一代模型的预训练推迟了至少 6 周，从11月推迟至1月。McCandlish 重申，Anthropic 更希望出台能够约束包括自身在内的所有前沿开发者的法律。

## 反对声音

McCandlish 在文中写道：“我们预计这种做法不会受欢迎。”TechCrunch 报道称，外界的反应印证了他的预判。AI 工程师 Tejas Kumar 统计了 X、Hacker News 和 Reddit 上的 374 条回应，发现其中 291 条持反对意见，仅 8 条表示支持。这类统计反映的是最响亮的舆论声音，而非客户的实际行为，目前也尚无证据表明此事对订阅量产生了影响。

批评人士提出了三方面相互独立的质疑。第一点指向市场竞争。Epic Games 首席执行官 Tim Sweeney 称这项决定“绝非安全功能”，David Sacks 则写道：“一旦这一叙事框架定型，每一项反竞争举动在定义上就都成了安全措施。”第二点担忧权力集中。《商业内幕》引述 Hugging Face 首席执行官 Clem Delangue 的话说：“我认为这是一个非常糟糕的决定，它加速将极端权力与能力集中到更少数人手中，反而让世界变得更加不安全。”第三点则直指豁免条款。评论员 Mark Krestchmann 写道：“递归式自我改进显然是对人类的重大生存威胁——除非它发生在 Anthropic 自己的办公室里。”

博文直接回应了第三点质疑。Anthropic 内部研究模型不受此类限制，McCandlish 解释了原因：“当我们的模型帮我们找到一个算力倍增器时，我们可以对其加以保护，测试用它构建的模型，必要时还能放慢脚步。但如果是公开发布的模型帮别人找到了算力倍增器，这些事情我们一件都做不了。”Anthropic 自身对研发进展的介绍，让这一豁免显得更为具体。Anthropic Institute 的一篇文章称，公司正在“将越来越大比例的 AI 研发工作交由 AI 系统自身完成”，其工程师平均每季度交付的代码量是 2021–2025年的 8 倍。争论双方都能引用这一页面作为论据。

信任则是另一项悬而未决的问题。McCandlish 承认，6月该公司曾上线一项安全防护措施，在未告知用户的情况下削弱了 Claude 的回复质量；他如今称那是“错误的选择”，外界对蓄意削弱的怀疑“部分要怪我们自己”。该机制后来改为以可见方式回退至早期模型。此次新屏蔽机制从一开始就是可见的，但他提醒，这套机制“不会完美”，可能会误标公司本无意屏蔽的工作。

## 尚未明朗的问题

现有信息中仍有若干问题无法得出答案。这些屏蔽措施针对的是尚未发布的模型，因此 Anthropic 之外无人测算过它们的触发频率或实际拦截范围。关于训练调整只放慢研究能力、不损害其他任务表现的说法，目前仅依据该公司自身的评测。对公开模型实施屏蔽在实际中能否拖慢竞争对手，取决于其他实验室和开放模型能在多大程度上提供同类助力，而博文与批评人士均未对此作出量化评估。此外，Amodei 所主张的立法路径目前尚不存在；用该公司自己的话说，这些限制目前属于自愿措施。

那位博士后在帖子结尾留下了一句颇为应景的话。他写道，“这个故事没有什么寓意”，并补充说自己“对任何 AI 服务商都毫无忠诚度可言，也清楚它们随时可能停止工作”。

## 参考文献

- Amodei, D. (2026). *We Must Pace the Frontier, Part 2*. https://darioamodei.com/post/we-must-pace-the-frontier-part-2
- Anthropic (2026). *Strengthening our defenses against distillation attacks*. https://www.anthropic.com/news/distillation-defenses
- Anthropic Institute (2026). *When AI builds itself*. https://www.anthropic.com/institute/recursive-self-improvement
- Dickerson, T. (2026). *A new tech backlash is erupting over Anthropic's latest Claude safeguards: 'Very bad decision'*. Business Insider. https://www.businessinsider.com/anthropic-claude-ai-safety-backlash-distillation-china-model-training-2026-12
- f6v (2026). *Tell HN: Opus 5.5 refuses to work on any "biology-adjacent" code*. Hacker News. https://news.ycombinator.com/item?id=50968353
- Ha, A. (2026). *Is Anthropic restricting AI research for safety — or to 'kneecap' its competitors?* TechCrunch. https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/
- McCandlish, S. (2026). *Expanding our safeguards on AI research*. Anthropic. https://www.anthropic.com/news/expanding-safeguards-ai-research
