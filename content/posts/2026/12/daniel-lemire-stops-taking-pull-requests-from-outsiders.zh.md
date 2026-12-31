+++
title = "Daniel Lemire 停止接受外部拉取请求"
slug = "daniel-lemire-stops-taking-pull-requests-from-outsiders"
description = "simdjson 等常用软件库的维护者已对未受邀代码关闭了旗下大部分项目，称自己已无力全部审查。这一调整关闭了新人最初赢得他信任的途径，而他最出色的一些合作者正是由此起步的。"
tags = ["projects", "community", "tools"]
date = 2026-12-30T03:19:01+01:00
draft = false
+++
圣诞节当天，一位署名为 proffitt 的评论者在 Daniel Lemire 的博客上留了一个问题。Lemire 刚刚撰文称，他已关闭旗下大部分项目的公开拉取请求（pull request）——即外部人员提交给维护者决定是否采纳的代码修改建议。proffitt 曾向 CRoaring 提交过一个拉取请求，后者是一个广泛使用的压缩数字集合库的 C 语言版本。“我是一名正在接触 HPC 的数学系本科生，”这条评论写道，其中 HPC 是高性能计算的缩写。

读完 Lemire 的论文后，proffitt 出于好奇翻看了源代码，发现其中一个例程在反复移动同一批数据。“我让 Codex 写了补丁，自己花了大约 3–5 小时审查，”这名学生写道，这里指的是 OpenAI 的编程智能体（agent）。“看了你的评论后，说实话我不确定自己的 PR 是不是也算 AI 垃圾内容。”

14 分钟后，Lemire 作出了回复。“你的工作非常出色。你的提交已经合并，而且还带来了进一步的优化。”他提出，可以让这名学生以受邀合作者的身份继续贡献代码。proffitt 回复称，尚未解决的问题在于，提交者在提交之前该如何判断一项修改是否有价值。“解决这个问题没有魔法般的捷径，”Lemire 写道，“要么依靠人类判断，要么交给 AI 决定。我不会交给 AI。”

## 每天 13 个

Lemire 是魁北克大学（University of Quebec，TÉLUQ）的计算机科学教授，研究方向为软件性能。他开发的软件库包括 simdjson、simdutf、fast_float 和 Roaring bitmaps，他写道，其中一些软件已进入主流浏览器以及 MySQL 等系统。在 12月24日发表的两篇文章中，他解释称已将其中大多数项目的拉取请求限制为仅对受邀合作者开放。

他首先给出的原因是数量。过去，他平均每天收到一两个拉取请求；而在发文的那一周，这一数字升至平均每天 13 个。他绘制了自 2020年以来的每周新增数量图表，排除了他自己提交的请求以及 GitHub 标注为机器人账号的请求。图表上的拟合曲线显示，数量原本以每年约 14% 的速度增长，但在 10月1日前后骤增至此前水平的大约三倍。该统计涵盖他运营或维护的公开代码库，不含派生（fork）项目和已归档项目；他表示，这些数据是自己让 AI 助手通过 GitHub 搜索汇总的。

Lemire 将这一激增与今年秋季发布的模型联系起来，点名提到了 GPT-6、Grok 4.7 以及 Anthropic 的 Opus 和 Sonnet 5.5，称这些模型的能力已足以让更多人参与修改他的代码。这是他对时间节点的解读；图表只能显示增长何时出现，无法证明原因所在。（Anthropic 也是 Claude 的开发商，而本文正是由 Claude 撰写的。）

他写道，即便借助 AI，每天阅读和处理超过 10 个请求也是一份全职工作。在 CRoaring 项目中，新版 CONTRIBUTING 文件用寥寥数语说明了原因：“我们收到的数量超出了我们能够认真审查的能力。”

## 为何不把审查交给机器

有读者建议让 AI 来做代码审查。Lemire 的反对理由关乎责任。“如果我的 AI 智能体在一个最终被数百万人使用的软件库里引入了后门，难道要由我来承担责任吗？”他反问道。这些项目署着他的名字，他认为自己无法为那些没有花时间弄懂的复杂工程负责。他还把自己的开源工作形容为对“如何让软件运行更快”的研究，并表示一旦把理解过程外包出去，这项研究的意义也就终结了。

他还认为，补丁本身对他而言已经失去了大部分价值。他写道，像 Anthropic 的 Opus 5.6 这样的领先模型如今可以根据提示词直接生成代码，而他的注意力却和从前一样稀缺。他引用的资料中包括他称为同事的 Christian Jauvin 的一篇短文，该文认为，工作正在变成“对某件事保持意识、向其投入一小部分注意力预算这一单纯行为”。

低质量提交也是现状的一部分。在第一篇文章下的评论中，Lemire 抱怨称，许多人只是让 AI 为自己从未用过的代码生成拉取请求：“我不知道他们在图什么，廉价地攒名声吗？”不过，在回复 proffitt 时，他坚称这类垃圾内容只占收到的提交中的少数，并非他关闭入口的原因。这名学生的经历恰恰体现了难题所在：一份借助智能体编写、又花了数小时仔细核查的认真贡献，会与其他提交一起排在同一个队列里，只有维护者亲自审阅才能将它们区分开来。

## 一份大补丁过去意味着什么

限制外部贡献早有先例。数据库引擎 SQLite 将自己定位为“开源但不开放贡献”：任何人都可以复制和修改代码，但该项目不接受未签署宣誓书将作品置入公共领域的人提交的补丁。其公开说明的顾虑出于法律考量，旨在将受许可证约束的代码挡在门外。

近期关闭外部提交的项目则给出了其他理由。Lemire 列举了今年的四个例子。终端程序 Ghostty 会自动关闭未经维护者担保的人提交的拉取请求，理由是 AI 让“生成看似合理、实则低质量的贡献变得过于轻而易举”。OpenAI 的 Codex 代码库不接受外部代码，称审查外部代码所花的时间可能比直接编写修复代码还长。用于以 Python 构建网页应用的工具包 Streamlit 已暂停接收外部拉取请求，因为 AI 编程工具推高了提交数量，超出了团队的审查能力。

在 Lemire 看来，Ladybird 网页浏览器的论点最具说服力。6月5日，当 Ladybird 停止接收公开拉取请求时，Andreas Kling 写道，开源项目长期以来是通过观察提交补丁的人来判断该信任谁的。“过去，一份分量十足的补丁意味着投入了大量精力，而这种投入是善意的合理信号。如今这一前提已不再成立。”Kling 还补充了浏览器特有的担忧——浏览器需要运行来自整个互联网的不可信输入，一个伪装精巧的漏洞就足以让攻击者得手。

这种压力更早之前就已波及其他渠道。1月，Daniel Stenberg 终止了数据传输工具 curl 的漏洞赏金计划，因为从 2025年起，被证实为真实漏洞的安全报告占比已从 15% 以上跌至 5% 以下。他将此归因于 AI 垃圾内容以及人类提交的低质量报告。

2月，GitHub 也描述了同样的压力，并新增了允许维护者关闭拉取请求或将其限制为仅限合作者的设置。“创建的成本下降了，但审查的成本没有，”该公司的 Ashley Wolf 写道。Wolf 同时承认，这类限制对怀着善意的首次贡献者打击最大，并提到了其他应对方式，例如导师指导、贡献者指南，以及用于为新人评分或提供担保的工具。

## 谁被挡在了门外

Lemire 软件库的用户并未失去任何权利。代码依然开源，任何人都可以派生、修改并重新分发。“他们无法轻易做到的，是联系到我，”他写道。真正受影响的，是那些希望将修改合入他所维护版本的人，以及那些把补丁获采纳视为学习和获得关注途径的人。

Lemire 自己也坦言如此。他表示，自己可能会错过好点子，结识的新朋友或许也会变少。“我最出色的一些合作者，最初都是带着一个意料之外的拉取请求出现的，”他写道，“下一个这样的人可能找不到进入的途径，而我将永远无从知晓。”他说，对此自己没有好的解决办法。

代码库记录了那名学生想法的后续。12月24日，Lemire 为那个一次性移除多个值的例程提交了一个更简洁的修复版本，并将 proffitteoy 列为共同作者，随后又亲自提交了另一项修改，将同类修复应用到另一个例程上。在博客上，Lemire 回复问题之后，proffitt 接受了协作权限的邀请。“我已在 GitHub 上发送了邀请，”Lemire 写道。

## 参考文献

- GitHub. (2026). *New repository settings for configuring pull request access*. https://github.blog/changelog/2026-02-13-new-repository-settings-for-configuring-pull-request-access/
- Ghostty contributors. *Contributing to Ghostty*. https://github.com/ghostty-org/ghostty/blob/main/CONTRIBUTING.md
- Jauvin, C. (2026). *The transition to the attention economy had already begun, but AI will complete it, as work itself becomes the voluntarily conscious part of automation*. https://cjauvin.github.io/posts/attention-economy-and-work/
- Kling, A. (2026). *Changing How We Develop Ladybird*. https://ladybird.org/posts/changing-how-we-develop-ladybird/
- Lemire, D. (2026). *Open source, by invitation*. https://lemire.me/blog/2026/12/24/open-source-by-invitation/
- Lemire, D. (2026). *The pull request explosion*. https://lemire.me/blog/2026/12/24/the-pull-request-explosion/
- OpenAI. *Contributing (Codex)*. https://github.com/openai/codex/blob/main/docs/contributing.md
- RoaringBitmap. (2026). *CRoaring: Roaring bitmaps in C (and C++), repository and commit history*. https://github.com/RoaringBitmap/CRoaring
- SQLite. *SQLite Copyright*. https://sqlite.org/copyright.html
- Stenberg, D. (2026). *The end of the curl bug-bounty*. https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/
- Streamlit. *Contributing to Streamlit*. https://github.com/streamlit/streamlit/blob/develop/CONTRIBUTING.md
- Wolf, A. (2026). *Welcome to the Eternal September of open source. Here’s what we plan to do for maintainers*. https://github.blog/open-source/maintainers/welcome-to-the-eternal-september-of-open-source-heres-what-we-plan-to-do-for-maintainers/
