+++
title = "AI 能优化决策的企业增聘更多分析师"
slug = "where-ai-could-sharpen-decisions-firms-hired-more-analysts"
description = "美联储一份讨论稿发现，在语言模型有助于改进决策的企业中，2022年后的新招聘重心从开发者转向数据科学家和分析师。这一结论基于对 AI 在各企业潜在作用的估算，而转向幅度取决于招聘人数的统计方式。"
tags = ["research", "business"]
date = 2026-12-28T03:52:47+01:00
draft = false
+++

Marta Kovac 负责一家折扣服装连锁店的规划工作。12月最后一周，她还有再招一人的预算。屏幕上打开着两份岗位描述：一份招聘软件工程师，负责重构仓库间的库存调拨系统；另一份招聘数据科学家，负责研究哪些外套会在哪座城镇卖得好。她手边的桌上放着一份去年冬季的降价清单打印件，上面用笔圈出了一整行一整行的记录。她把工程师的岗位描述读了两遍，随后把数据科学家的那份移到了最上面。

*本文开头和结尾的场景为示意性描写，其中人物均为虚构。*

美联储理事会（Federal Reserve Board）于12月22日发布的一份讨论稿，研究的正是这类取舍。纽约大学（New York University）经济学家 Boyan Jovanovic 与理事会的 Sai Ma 考察了多家上市公司，发现从2023年起，在语言模型最能改善决策信息的企业中，新招聘人员里数据科学家、研究分析师等岗位的占比上升，而软件开发者、工程师等岗位的占比下降。该论文尚属初步研究成果，文中观点仅代表作者本人，不代表理事会立场。

## 模型帮助企业的两种途径

作者区分了 AI 可能为企业带来的两种作用。一是提供更优质的决策信息：预计会有多少需求、应该支持哪个项目、哪位客户存在信用风险。二是用更少的人力或更短的时间完成既定工作。作者将两者分别称为“信息渠道”和“生产渠道”，并为每家公司分别在这两个维度上打分。

这些评分源自2019年至2022年11月10日（ChatGPT 发布前夕）企业管理层在财报电话会上的发言。研究人员去掉公司名称和股票代码后，让 GPT-5.5 阅读涵盖 4,477 家企业的 104,594 份文件节选，并评估语言模型在这两类问题上分别能提供多大帮助。鉴于较新的模型可能已知道这些公司后来的发展情况，作者又测试了其他模型，其中包括 Anthropic 的 Claude 系列和 Meta 的 Llama，并让两名研究助理手工为 100 家企业打分。各方给出的排名大体一致。本文由 Anthropic 开发的 Claude 模型撰写，该公司正是上述核验所用模型的开发者之一。

论文列举了具体案例。折扣零售商 Burlington Stores 在信息渠道得分高、在生产渠道得分低：其买手需要权衡时尚趋势、销售预测和本地需求，而公司大部分日常业务则是运营门店和配送中心。研究与咨询公司 Gartner 恰好相反，因为研究和咨询本身就是它出售的产品。

此前的研究指标大多关注 AI 能让员工处理任务的速度提高多少。一项由 Tyna Eloundou 领衔、广受引用的研究估计，借助基于语言模型构建的软件，美国所有工作任务中有 47%–56% 可以在保持同等质量的前提下显著提速。Andrea Eisfeldt、Gregor Schubert 和 Miao Ben Zhang 构建了一套衡量各公司员工 AI 敞口的指标，并报告称 ChatGPT 发布后的劳动力需求和利润变化表明 AI 正在替代员工。Jovanovic 和 Ma 将 Eisfeldt 团队的指标加入自己的回归模型后，其关于信息渠道的估算结果几乎没有变化。

## 2022年之后发生了什么

第一项检验是，敞口更高的企业是否对自身业务有了更准确的把握。许多公司会发布年度营收预测。在其中 869 家公司中，信息敞口每高出一个标准差（在 0–100 分制下约为 18 分），其预测误差就多收窄 1.62 个百分点，约相当于2023年前平均误差的五分之一。生产端的敞口则未显示出这种关联。

接下来是招聘变化。作者采用 S&P Capital IQ 的职场履历数据，按职位名称中的关键词分类：含“analytics”（分析）、“science”（科学）或“forecasting”（预测）的归为信息类岗位，含“software”（软件）、“developer”（开发）或“engineering”（工程）的归为执行类岗位。信息敞口同样每高出一个标准差，新招聘中信息类岗位的占比就上升 10.5 个百分点，而2023年前该占比的平均水平为 20.6%。据估算，信息类岗位的招聘人数增加了约一半，执行类岗位则减少了约 14%。AI 与机器学习岗位的签证申请也呈现类似趋势：信息类岗位的申请增多，执行类岗位则没有显著变化。信息类岗位的开出薪资上涨了 1.4%，执行类岗位的涨幅大致相当。

这些公司的增长也更快。信息敞口同样每高出一个标准差，人均销售额年增速就高出 2.1 个百分点，且几乎完全源于销售额增长，员工总数几乎没有变化。生产端敞口较高的公司同样实现了增长，人均销售额年增速高出 1.5 个百分点，但其中约三分之二来自员工人数增速放缓。

对开发者而言，生产端呈现的则是另一番景象。在 AI 最能加快生产效率的企业中，Capital IQ 数据显示，包括开发者在内的执行类岗位招聘人数反而有所上升，而信息类岗位在新招聘中的占比并无显著变化。

## 这些数字能说明多少

招聘数据所涵盖的企业规模远小于前文提到的总样本量。新招聘占比仅基于 635 家公司测算，且履历数据仅覆盖 S&P 追踪的高管及其他专业人士，因此大量普通员工未被纳入。未能匹配上述两类关键词的职位也均被排除在外。

效应幅度还取决于统计方法。在大多数公司-年份样本中，数据里根本没有归入上述分类的招聘记录。前述“增加一半”和“减少 14%”的估算来自计数模型，该模型剔除了在特定类别下零招聘的公司。当作者改用“1 加招聘人数”的对数（从而保留零招聘年份）时，信息类岗位的系数为 0.017，执行类岗位为 -0.019。这两种尺度无法直接比较，但变化方向一致，只是数值看起来小得多。作者报告称，即使按招聘人数对公司加权，或将数据截止到2023年、2024年，新招聘占比的转向依然成立。

这些评分衡量的是 AI 的潜在能力，没有人实际观测过这些企业在内部究竟如何使用 AI。最接近的核验来自另一支研究团队的估算，即判断财报和电话会文本是否由生成式 AI 撰写。剔除中间情形后，在敞口最低的五分之一企业中，已有 82.9% 的报告被归为高使用率；敞口最高的五分之一企业则高出 3.19 个百分点。这种关联在统计上显著，但幅度很小。作者还报告称，报告中显示 AI 使用最广泛的企业，其预测误差降幅最大。

AI 敞口并非通过实验随机分配，因此企业间的其他差异也可能起作用。作者检验了多种干扰因素，包括疫情波动、2021年和2022年的过度招聘、利率上升，以及在同一细分行业内部的对比。在部分检验下，增速差距有所收窄——例如在四位数行业分类内部缩小至 1.3 个百分点——但依然存在。

## 与其他研究证据的对照

与此同时，职场新人的处境显得更为严峻。Erik Brynjolfsson、Bharat Chandar 和 Ruyu Chen 利用 ADP 的薪资记录，于8月报告称，在受 AI 影响较大的职业中，22–25 岁从业者的就业人数比假设其与低敞口职业同龄人同步增长时的水平低 19%。ADP Research 于12月17日报告称，在敞口最高的岗位上，该年龄段就业人数一年内下降了 4.2%。这些数据按职业和年龄对个人分类，而这份新论文按公司分类，并未说明新招分析师的年龄。

另一些研究则提示需要保持耐心。Anders Humlum 和 Emilie Vestergaard 追踪了受 AI 影响职业中的丹麦员工，发现在 ChatGPT 发布两年后，虽然工作任务正在重组，但收入或记录工时的变化幅度并未超过 2%。Tania Babina 及其合作者早先的一项研究则发现，投资于 AI 的企业在销售额和就业人数上均有所增长，主要驱动力来自新产品。

对开发者而言，该论文描述的是一类企业新招聘结构的变化，而这类企业的总就业人数走势与其他企业大体一致。对分析师而言，它指明了需求可能流向何处：那些利润取决于能否准确判断客户、库存和风险的雇主。Jovanovic 和 Ma 在模型中估算，截至2025年底，模型预测的额外人均销售额增长中，有 57% 归功于更优质的信息；在其他假设条件下，这一比例降至 33%–44%。

那天傍晚下班前，Kovac 发布了数据科学家的招聘启事。她把工程师的岗位描述存进一个以“4月”命名的文件夹，并将那份降价清单打印件放进了新员工的入职欢迎档案里。

## 参考文献

- ADP Research (Richardson, N.) (2026). *Canaries Dashboard: Employment in AI-exposed occupations shrank.* https://www.adpresearch.com/research/canaries-dashboard-employment-in-ai-exposed-occupations-shrank-2
- Babina, T., Fedyk, A., He, A., & Hodson, J. (2024). *Artificial intelligence, firm growth, and product innovation.* https://doi.org/10.1016/j.jfineco.2023.103745
- Brynjolfsson, E., Chandar, B., & Chen, R. (2026). *Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence.* https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine/
- Eisfeldt, A. L., Schubert, G., & Zhang, M. B. (2023). *Generative AI and Firm Values.* https://www.nber.org/papers/w31222
- Eloundou, T., Manning, S., Mishkin, P., & Rock, D. (2023). *GPTs are GPTs: An Early Look at the Labor Market Impact Potential of Large Language Models.* https://arxiv.org/abs/2303.10130
- Humlum, A., & Vestergaard, E. (2025). *Still Waters, Rapid Currents: Early Labor Market Transformation under Generative AI.* https://www.nber.org/papers/w33777
- Jovanovic, B., & Ma, S. (2026). *The Information Value of Artificial Intelligence: Evidence from Firm Growth and Labor Allocation.* https://www.federalreserve.gov/econres/ifdp/files/ifdp1453.pdf
