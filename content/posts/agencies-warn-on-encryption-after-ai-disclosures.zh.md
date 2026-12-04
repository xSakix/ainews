+++
title = "AI 实验室披露新发现，美国机构警示加密风险"
slug = "agencies-warn-on-encryption-after-ai-disclosures"
description = "美国网络安全机构于12月2日表示，AI 企业已向其披露影响部分现用密码技术的新发现，但眼下的风险既不紧迫，也未波及广泛。发现的细节尚未公开，机构却已敦促加快迁移，比特币价格跌至两年低点。"
tags = ["policy", "business", "safety"]
date = 2026-12-04T03:16:59+01:00
draft = false
+++

12月3日星期四早晨，比特币价格约为 5.1 万美元，前一天还在 5.9 万美元以上。据哥伦比亚广播公司新闻部（CBS News）统计，比特币下跌 14%，创两年新低，到上午晚些时候又缓慢回升至 5.4 万美元以上。Coinbase 股价下跌 9.8%，自称持有约 4% 比特币的 Strategy 下跌 14.7%。City AM 当天更早的报道给出的币价为 53,845 美元，跌幅略超 9%。价格因时点而异，报道提到的起因却相同：前一天政府发表了一份简短声明，说 AI 公司向华盛顿通报了一件事，却没说具体是什么。

## 政府机构说了什么

12月2日星期三，美国国家网络总监办公室、国家安全局（NSA）和网络安全与基础设施安全局（CISA）发表联合声明。据 Cybersecurity Dive 引述，其中最关键的一句话是：“近期，美国［AI］公司披露了一些发现，影响到部分现用密码技术的安全性。”声明接着表示，“经与这些技术公司磋商”，有关机构判断，最近的进展“没有给这些密码技术带来迫在眉睫且广泛的威胁”。不过，鉴于这一领域发展迅速，产业界和政府必须“尽快升级”数字基础设施。声明没有点名企业、算法或具体发现。

国家安全局当天另行发布指引，面向国家安全系统的所有者、运营者和承包商，要求他们“立即加快”向后量子密码技术迁移。这类算法的设计目标是抵御量子计算机。该局表示，对手“已经在收集加密信息，以便在具备相应能力后解密”。指引列出了一些未获准用于政府系统的方法，其中部分方法用于保护网站、签署软件，也是某些加密货币的技术基础。据 The Record 报道，指引并未称这些方法已被破解。对于暂时无法升级的系统，指引建议采用成熟算法中规模更大的版本，例如 3,072 位 RSA，作为过渡。

不久后，大型科技公司也发布了只有两句话的联合声明。OpenAI 的版本列出八家签署方：亚马逊（Amazon）、Anthropic、苹果（Apple）、Cloudflare、谷歌（Google）、微软（Microsoft）、OpenAI 和甲骨文（Oracle）。Anthropic 的版本还列有 Meta。这些公司表示“坚决支持”有关指引，希望各组织“尽快”采用美国国家标准与技术研究院（NIST）发布的标准所规定的算法。它们同样没有透露发现的细节。

## 唯一公开的线索

目前只有一组公开成果可能与这些发现有关，政府机构和企业都未确认两者就是同一件事。声明发布前两天，即11月30日，开发 Claude 模型的 Anthropic 发表了四篇关于格密码的理论论文。格密码是 NIST 两项标准 ML-KEM 和 ML-DSA 的数学基础，前者用于密钥交换，后者用于数字签名。据《国家法律评论》（National Law Review）报道，这些成果是在尚未发布的模型协助下取得的。最引人注目的结果是一种量子算法，能在拟多项式时间内求解某些模格问题。据 The Hacker News 报道，论文附有经机器核验的证明，其中 132 个主要命题通过了 Lean 证明助手的验证。

所有评估者都认为，其现实影响有限。由 21 位以个人身份参与的学界和业界密码学家组成的 Cryptography Incident Review Group 发现，若用于已部署的标准，该方法需要“天文级”的计算量。即使有 2^1000 次量子运算，也远远不够应付最小的参数集 ML-KEM-512 和 ML-DSA-44。小组一位成员在 IBM Research 的文章中解释了原因，IBM 的团队曾参与设计这两项标准。标准通过增加结构化组件来提高安全级别，同时将每个组件的大小固定在 256。在这种设计下，新攻击的成本仍随之呈指数增长。Anthropic 表示，在针对任何主流格密码系统的经典攻击上，都没有取得改进。公司称，发生变化的是它对结构化格的长期信心，如今这份信心有所下降。评审小组预计攻击方法会进一步改进，并认为这正是尚待观察的问题。

据 The Hacker News 报道，同一项研究此前还取得过一个结果：借助 Claude 模型推导的攻击从 HAWK-256 中恢复出一把可用的签名密钥。HAWK-256 是 NIST 遴选流程中一个候选签名方案的挑战参数集。HAWK 团队次日撤回了该方案。

## 同一份声明的两种解读

政府的措辞既容得下冷静判断，也容得下警觉解读，专家的看法分属两端。国际计算机科学研究所（International Computer Science Institute）的 Nicholas Weaver 告诉 Cybersecurity Dive，这份声明“听起来其实没有什么新意”，因为国家安全局长期以来一直大力推动后量子算法。该局前网络安全主管 Rob Joyce 表示，人们“对政府指引解读过度了”。他称这是“一次战略动员，并非战术层面的紧急事态”。CISA 前局长 Chris Krebs 则认为，传递的信息是“时间不等人”。

乔治敦大学法学院技术法律与政策研究所的 Steven Bellovin 从另一个方向看待这个问题。他说，相关机构也许预期整数分解或椭圆曲线领域会有进展，并问道：“如果 AI 找到了一种高效的整数分解算法，或者一种不需要做整数分解就能高效破解 RSA 的方法呢？”他补充说，鉴于近来已有 AI 实验室声称解决了重大数学难题，就算真有这样的发现，也不会有多少人震惊。据 Cybersecurity Dive 和 City AM 报道，RSA 和椭圆曲线密码技术保护着银行交易和医疗记录，椭圆曲线也保护着比特币。公开记录中没有证据显示已经取得这样的成果。政府机构自己的表述仅限于：部分密码技术受到影响，威胁并非迫在眉睫。

市场就在这段信息空白里作出了反应。Fed Watch Advisors 的 Ben Emons 在周四的报告中写道，比特币眼下并无直接风险，但投资者“可能会越来越多地将昂贵的协议升级成本计入价格”。

## 时间表是否需要提前

本周之前，迁移时间表依据的是六月签署的第 14412 号行政令。联邦机构须在 2035 年前完成后量子迁移；高价值资产和高影响系统则须在 2030 年前完成密钥迁移，在 2031 年前完成数字签名迁移。制定这些日期时，预期的压力来自量子硬件。一家律师事务所在《国家法律评论》发表分析称，新声明“实质性地改变了风险图景”：威胁不再只来自量子计算，各组织应重新评估时间表，不宜沿用 2030 年和 2031 年的节点。律所还预计采购要求将会收紧，并认为董事会应把准备工作视作治理问题。这是律师的解读，并非新规。声明本身没有设定期限。

更值得长期留意的是信息传递的方式。政府机构称，企业向政府披露了发现，双方磋商后作出了评估。公众从一份未说明发现内容的声明中得知，确实有某项发现存在。Anthropic 的格密码论文表明，实验室也可以公开发表成果，接受外部评审；即便成果已经发表，外界仍可能高估其意义。

由此得出的行动建议倒很明确。企业用两句话呼吁采用 NIST 算法。IBM 的密码学家补充说，设计系统时应确保能迅速替换算法，混合方案可以结合数学基础不同的密码机制。City AM 援引 Cloudflare 的 Matthew Prince 在 X 上的话说：“我们并非在劫难逃”，但“这已经不是演习了”。

## 参考文献

- Anthropic. *Joint statement on post-quantum cryptography*. 2026. https://www.anthropic.com/news/joint-statement-post-quantum-cryptography
- CBS News (Picchi, A.). *Bitcoin is tanking amid rising quantum computing risks. Here's why*. 2026. https://www.cbsnews.com/news/bitcoin-cryptography-ai-nsa-warning/
- City AM. *Bitcoin tumbles to two-year low after encryption bombshell*. 2026. https://www.cityam.com/bitcoin-tumbles-to-two-year-low-after-encryption-bombshell/
- Cybersecurity Dive. *Cybersecurity experts urge calm as government encryption warnings spark confusion*. 2026. https://www.cybersecuritydive.com/news/ai-encryption-quantum-nsa-cisa-oncd-cryptography-warnings/876273/
- IBM Research. *What Anthropic's new research means for PQC*. 2026. https://research.ibm.com/blog/anthropic-pqc-security
- National Law Review. *What the new federal joint statement on AI-driven cryptographic advances means for your organization*. 2026. https://natlawreview.com/article/what-new-federal-joint-statement-ai-driven-cryptographic-advances-means-your
- OpenAI. *Joint statement on transition to post-quantum cryptography*. 2026. https://openai.com/index/joint-statement-post-quantum-cryptography
- Office of the National Cyber Director, NSA and CISA. *Joint statement on recent advances in cryptographic and cybersecurity capabilities*. 2026. https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
- The Hacker News. *Claude AI finds quantum attack on ML-KEM and ML-DSA math, but it is far from practical*. 2026. https://thehackernews.com/2026/12/anthropics-ai-discovers-new-attack-on.html
- The Record (Recorded Future News). *Feds: AI firms disclosed 'recent discoveries' on cryptography; NSA wants quicker switch to quantum resistance*. 2026. https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance
