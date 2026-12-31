+++
title = "HPE 一个月用完季度 AI 预算"
slug = "hpe-spent-its-quarterly-ai-budget-in-one-month"
description = "HPE 混合云部门表示，其第一季度 token 预算在一个月内就已耗尽，全年支出预计将达到原定预算的两倍。这一情况与优步、埃森哲等公司如出一辙，表明企业先看到的是账单，却很难说清这笔钱究竟换来了什么。"
tags = ["business", "agents"]
date = 2026-12-05T03:13:28+01:00
draft = false
+++

“我们现在已经远远超出了预算范围，第一季度才过第一个月，整个第一季度的预算就已经用超了。”Cheri Williams 本周在巴塞罗那举行的 HPE Discover 大会上向 The Register 记者这样表示。她在 HPE 负责 Private Cloud and Flex Solutions 部门，该部门共有 5,000 名员工。她当时谈论的是，当预算覆盖的员工开始使用 AI 智能体（agent）后，原本按财年制定的计划会变成什么样。HPE 的 2027财年第一季度始于 11月。据她介绍，到本财年末，该部门的支出预计至少达到原定 token 预算的两倍。

Williams 以保密为由拒绝透露预算规模，因此无法将超支额换算成具体美元金额。但这次采访确实揭示了超支是如何发生的。该部门的每一名员工都在使用 AI。HPE 希望其研发组织转型为“智能体优先（agentic-first）”，由 AI 智能体统筹产品、工程和测试等环节的工作，员工则负责设定目标并承担责任。“所以我们消耗了大量 token，”Williams 说，“但这一切完全没有得到统筹和协同。”

## 有时间线可循的趋势

自春季以来，出现类似情况的企业名单不断拉长，HPE 是最新的一家。4月，优步（Uber）首席技术官向 The Information 透露，公司已经用完了 2026年全年的 Claude Code 预算。一个月后，优步首席运营官 Andrew Macdonald 在一次采访中表示，他无法将这笔额外支出与实际交付的产品直接挂钩。“这种关联现在还不存在，对吧？”他说，并补充称，他不能说公司产出了“多 25% 的有用消费者功能”。Business Insider 报道称，优步首席执行官在当月的一次财报电话会上表示，公司正在放缓招聘，以抵消 AI 投资带来的成本。

10月，404 Media 报道称，埃森哲（Accenture）已通知许多员工，公司在 Claude 上的支出上限将设为每人每月 29 美元，尽管其中一些人此前花费高达 1,000 美元。The Register 关于 HPE 的报道还引用了此前报道中的另外两个案例（本文未查阅原始报道）：沃尔玛（Walmart）取消了不限量的智能体使用，改为发放 token 额度；Booking.com 则引入了分级支出管控。该媒体还指出，埃森哲现在要求超出额度的消耗必须与项目预算挂钩。

在这些事件之间，一个研究团队用数据回应了 Macdonald 提出的问题。11月10日，来自 JetBrains、卡内基梅隆大学（Carnegie Mellon University）和加州大学欧文分校（University of California, Irvine）的研究人员发布了一篇预印本论文，将五周内编程智能体的 token 消耗与 404 名 JetBrains 工程师的代码提交（commit）关联起来。结果显示，token 支出的差异主要体现在人与人之间，而且消耗最多的一直是同一批人。在代码提交数量相近的周次中，第 90 百分位的支出是第 10 百分位的 39–240 倍。就同一名工程师而言，支出翻倍大约只对应代码提交量增加 10%。该论文尚未经过同行评审，作者建议基本只将 token 支出用于资源核算。

将这些报道放在一起看，它们同时指向了预算问题和衡量问题。部门能清楚地看到账单，却很难说清这笔钱究竟买到了什么。

## token 都花在了哪里

Williams 从企业内部给出了部分答案。她表示，在公有云上进行实验往往成本更低，但一旦转入生产环境，企业就会面临她所说的“token 经济学挑战（tokenomics challenge）”。她说，许多用户“都在问更多问题、输入更多提示词，试图写出更好的邮件、更好的演示文稿或其他什么内容”，而借助 AI 完成的工程工作进一步加重了消耗。她把自己也算在其中。

她还就应该核算什么提出了自己的看法。她说，模型可能会生成错误的结果，随后“就需要多名员工介入检查，并一遍又一遍地重新运行”。因此，她希望采用的衡量标准是“产出成本”，这一指标覆盖整个工作链条，而不仅仅是 token 本身。HPE 表示，公司通过缩短开发和测试周期以及加快缺陷修复速度来衡量价值。但报道并未给出这两方面的具体数据，因此该公司所称的成效目前仍只是单方面说法。

## HPE 的应对方案

HPE 给出的应对办法是对工作负载进行路由。Williams 表示，HPE 基于 Private Cloud AI 中的智能模型路由（Intelligent Model Routing）功能构建了一套路由器，可将每次模型请求分配到最具经济效益的处理位置。同一工具还允许管理员将支出归因到具体用户、团队或组织。HPE 正在识别重度用户，分析哪些任务消耗的 token 最多，并计划将更多工作迁移至部署在自有私有云上的开放模型。该公司未透露目前使用的模型提供商名称。

这项能力本身也是一项产品。12月1日，在巴塞罗那大会开幕前，HPE 发布了面向 Private Cloud AI 的混合模型路由功能，计划于 2027年第一季度推出，基于英伟达（Nvidia）的 NeMo Switchyard 库构建。据 HPE 称，该功能会在分发请求前结合预算和速率限制估算 token 成本，并可按工作负载、团队、应用或智能体汇报消耗情况。同一公告还推出了用于内部成本分摊的按 token 计量与计费功能。HPE 销售的正是它建议客户采用的基础设施，因此其对问题的描述与自身产品线指向同一方向，读者在看待这一说法时应留意其中的利益关联。

## 没有银弹

要立刻止住超支其实有一个办法，Williams 在被问到之前就主动提了出来。“没有银弹，”她说，“除非我们直接切断员工的使用权限，但这并不是我们想做的。”她补充称，未来 12–18 个月里，实现 AI 的规模化落地运营将至关重要，因为工作正从实验转向生产，而大量实验仍在同步进行。说这番话时，一个为期十二个月的财年才刚过去大约一个月。

## 参考文献

- 404 Media (2026). *Accenture Tells Employees They Can Now Spend Only $29 on Claude Per Month*. https://www.404media.co/accenture-tells-employees-they-can-now-spend-only-29-on-claude-per-month/
- Agarwal, S., Lvova, O., Sergeyuk, A., Serova, A., Bryksin, T., Zimmermann, T., & Vasilescu, B. (2026). *The AI Era's Lines of Code? A Case Study on What an Engineer's Token Spend Measures*. https://arxiv.org/abs/2611.13396
- Bharade, A. (2026). *Uber's COO says it's getting harder to justify the money spent on AI tokenmaxxing*. Business Insider, via Yahoo Finance. https://finance.yahoo.com/sectors/technology/articles/ubers-coo-says-getting-harder-050841491.html
- Kunert, P. (2026). *HPE Hybrid Cloud biz burns through quarterly AI budget in a month*. The Register. https://www.theregister.com/ai-and-ml/2026/12/04/hpe-hybrid-cloud-biz-burns-through-quarterly-ai-budget-in-a-month/5314206
- Robinson, D. (2026). *HPE gives private AI agents tighter reins and a spending limit*. The Register. https://www.theregister.com/on-prem/2026/12/01/hpe-gives-private-ai-agents-tighter-reins-and-a-spending-limit/5313652
