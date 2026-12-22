+++
title = "谷歌 Gemini 4 的首发优惠价将于12月1日翻倍"
slug = "googles-introductory-gemini-4-prices-double-on-1-december"
description = "12月1日，谷歌 Gemini 4 Carbon 和 Argon 每百万输入和输出 token 的标价将从 2 美元和 10 美元涨至 4 美元和 20 美元，为期三周的首发优惠届时结束。同一周，谷歌编程智能体 Antigravity 的用户测出，额度扣减速度在没有公告的情况下变为原来的四倍。两项变化都影响按 token 做预算的开发者。"
tags = ["business", "tools"]
date = 2026-11-30T03:12:00+01:00
draft = false
+++

11月26日，一位网名为 mascarenhas 的开发者在 Fedora 45 机器上把同一项任务跑了两遍，一遍用谷歌（Google）命令行智能体 Antigravity 的 1.5.16 版，一遍用 1.5.17 版。他在 Gemini 4 Neon 上使用自定义智能体，记下每次运行扣了多少周额度。在 1.5.16 版中，周额度的一个百分点约相当于价值 6.00 美元的 API 用量；到了 1.5.17 版，只相当于 1.50 美元。两者之比为 4.001。两次运行的 token 数相近：旧版输入 740 个、输出 2,441 个，新版输入 737 个、输出 3,066 个。因此，增长来自每个 token 的价格，而不是用量。

他把问题按版本回归缺陷提交了上去。第二天，一位维护者关闭了这条问题报告，写道：“这是有意设计的，不是回归缺陷。”维护者解释，自定义智能体的对话“按自定义智能体请求计费，扣减额度的速度高于默认智能体”。这条回复收到了大约 520 个踩。

## 11月30日到期的优惠价

Antigravity 的调整悄无声息，另一项变化则明明白白写在谷歌的 Gemini API 定价页上。作为谷歌推理能力最强的模型，Gemini 4 Carbon 从 11月10日起向所有付费开发者开放。当天的更新日志将价格称为“首发优惠价”：每百万输入 token 为 2.00 美元，每百万输出 token 为 10.00 美元，“有效至2026年11月30日”。定价页如今列出了 Carbon 和 Gemini 4 Argon 接下来的价格。12月1日起，输入价格为 4.00 美元，输出为 20.00 美元，缓存输入的折扣价从 0.10 美元涨至 0.20 美元。Batch 和 Flex 两档的输入和输出价格从 1 美元、5 美元涨至 2 美元、10 美元；Priority 档则从 3.60 美元、18 美元涨至 7.20 美元、36 美元。每一项都翻倍。

同系列另两个模型没有这个调价日程。Gemini 4 Neon 的标价为 3 美元和 15 美元，Gemini 4 Hydrogen 为 1.50 美元和 7.50 美元，都没有注明截止日期。因此从 12月1日起，Carbon 和 Argon 的 token 单价将超过 Neon，与此前的高低顺序正好相反。

## 一个 token 能买到什么

只看 token 单价，很难推算账单，谷歌自己的文档也说明了这一点。文档称，在复杂任务上，Carbon“每轮花费的思考 token 比 Argon 多”，而思考 token 按输出计费。迁移指南建议从 Argon 切换过来的开发者保留默认的中等思考强度，除非工作负载确实需要更高强度。谷歌宣布 Carbon 全面开放时，将 Argon 称为“大多数软件工程和知识工作的理想选择”，而 Carbon 面向的是“考验模型智能极限”的任务。谷歌还称，在它列举的基准测试中，Carbon 的单项任务成本低于排名紧随其后的外部模型。这些数字来自谷歌自身，页面没有说明计算时是否采用了首发优惠价。

这一点直接关系到预算。团队若在 11月把工作负载从 Argon 转到 Carbon，每个 token 的费率相同，每轮消耗的 token 却更多。到了 12月，还要再叠加费率翻倍。对某一具体工作负载，两项因素合起来会产生多少开销，价目表和文档都没有给出，而做预算恰恰需要这个数字。要得到答案，只能把工作负载放到两个模型上各跑一遍，再看用量表。

## 产品里的用量表

Antigravity 的讨论串展示了问题的另一面。许多开发者根本不按 token 付费，而是购买同时设有每周额度和五小时额度的订阅。一个百分点的额度对应多少 token，谷歌没有公布。这种兑换率变动时，价格页面看不出任何变化。用户能看到的只是用量表走得更快了。

后续留言描述的正是这种情况。一名用户写道，以往能用四到五个小时的五小时额度，现在 45 分钟就用光了。另一名用户称只用了十分钟。数人表示更新说明里找不到这项变动，其中一人贴出一封公开信，请谷歌在调整生效前公告额度变化。一位使用 Windows 机器的用户发现消耗速度约为正常的 1.05 倍，并非四倍。在 Enterprise Plus 项目中，一位测试者发现，1.5.20 版的自定义智能体和默认智能体每个 token 扣减的额度相同。样本很小，影响可能因套餐、平台和版本而异。维护者的表态证实自定义智能体扣减额度更快，却没有给出费率。mascarenhas 测得的 4.00 倍只是个人用户在一个消费级套餐上的测量结果。

维护者建议运行时不要加 `--agent` 参数，把指令放进 AGENTS.md、GEMINI.md 或技能中。这种替代办法之所以可行，是因为默认智能体的费率没有变化。功能还是原来的功能，使用它的价格却变了。

## 两种调价方式

这两件事放在一起，可以看出这个市场里的开发成本如何变化。一项调整提前数周公布在定价页上，生效日期和产品名称一应俱全。这种做法更坦诚，但仍会影响那些在低价期搭好工作流的团队。另一项调整则是客户端工具里的一个倍率。有人用电子表格发现了它，维护者事后才确认，而按讨论串里的说法，更新说明中没有这项记录。

这两种情况都不罕见。首发优惠旨在吸引用户，供应商当然可以在事先注明的日期结束优惠。账单因为用量增长而上涨，与供应商改变费率导致账单上涨，是两回事。订阅者却没有工具区分两者。讨论串里有用户问，如果 token 价格可以毫无预警地改变，预算要怎么做？12月1日，第一种价格将在谷歌事先写明的日期翻倍。第二种价格则可能再次变化，连日期都不用给。

## 参考文献

- Google. (2026). *Gemini Developer API pricing*. https://ai.google.dev/gemini-api/docs/pricing
- Google. (2026). *Gemini API changelog*. https://ai.google.dev/gemini-api/docs/changelog
- Google. (2026). *What's new in Gemini 4 Carbon*. https://ai.google.dev/gemini-api/docs/whats-new-gemini-4-carbon
- Google. (2026). *Gemini 4 Carbon is now available*. https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/
- mascarenhas et al. (2026). *agy acp --agent custom-agent consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16*, issue 1890, google-antigravity/antigravity-cli. https://github.com/google-antigravity/antigravity-cli/issues/1890
