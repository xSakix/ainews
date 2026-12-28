+++
title = "卫星测出 Colossus 2 背后燃气电厂的排放"
slug = "a-satellite-measured-the-gas-plant-behind-colossus-2"
description = "发表于《美国国家科学院院刊》（PNAS）的一项研究利用美国国家航空航天局（NASA）的 TEMPO 卫星估算，为 xAI 的 Colossus 2 供电的燃气轮机每小时排放约 870 公斤氮氧化物，约为该场地许可证对永久机组推算上限的 19 倍。这一对比的对象是尚未建成的永久机组，临时机组系依据州政府命令合法运行，且目前数量正在缩减。"
tags = ["hardware", "policy", "research"]
date = 2026-12-10T03:13:21+01:00
draft = false
+++

一名注册护士在密西西比州绍斯黑文（Southaven）租住着一栋房子，距离一排燃气轮机不到 1 英里。无论在室内还是室外，她都能听到机组的声音，夜间尤为明显，睡觉时不得不戴上耳塞。白天，她给植物浇水、在露台小坐、在社区里散步；起诉书称，她吸入了这些燃气轮机排放的废气。她担心患上哮喘和肺部疾病，整个春季都饱受季节性过敏困扰，而污染可能加重这种症状。她是全国有色人种协进会（NAACP）成员，该组织于 4月将她的经历写入了一份联邦起诉书。

这份起诉书于 4月14日向美国密西西比北区联邦地区法院提交，被告为 xAI 及其子公司 MZX Tech。诉状称，该公司在 2025年8月至12月间未取得空气排放许可证便安装了 27 台燃气轮机，为运行 Grok 的 Colossus 2 数据中心供电。这起诉讼的依据是该电厂的潜在排放能力。本周，另一种证据出现了。12月8日，《美国国家科学院院刊》（*Proceedings of the National Academy of Sciences*）发表了一项由麻省理工学院（MIT）的 Kevin Gauld、Daniel Varon 以及加州非营利组织 Carbon Mapper 的 Nicholas Balasus、Daniel Cusworth 共同完成的研究，从轨道测量了该电厂的氮氧化物羽流。

## 卫星观测到的结果

氮氧化物（写作 NOx）在燃料高温燃烧时生成，会助长烟雾形成，并与哮喘相关。作者表示，这是首次利用大气观测数据量化 AI 数据中心供电产生的污染，而非根据设备清单估算。

研究使用的仪器是美国国家航空航天局（NASA）部署在地球静止轨道上的光谱仪 TEMPO，它每小时以 2 × 4.5 公里的分辨率扫描美国本土。Colossus 2 数据中心位于田纳西州孟菲斯，但其电力来自州界另一侧约 1.5 公里外的一座电厂。研究团队对比了 2025年4月至7月与 2026年同期该场地上空的二氧化氮浓度。电厂上空的浓度有所上升，峰值出现在电厂正北侧，与风向一致。附近一座由田纳西河谷管理局（Tennessee Valley Authority）运营的联合循环电厂在这两个时期的排放量均仅为每小时约 20 公斤，且风速变化幅度约为 15%，作者认为这些因素都不足以解释上述上升。

为了将卫星图像中的一团气体转化为排放速率，团队按两周为周期对每小时的扫描数据取平均值，将每次观测画面旋转至风向一致，再减去燃气轮机进驻前测得的城市二氧化氮本底浓度。通过对羽流截面计算通量，他们得出了排放速率。随后，团队用美国多家采用烟囱直接监测的发电厂数据核对了该方法。

已发表的摘要称，TEMPO 于 2025年12月首次探测到该电厂的排放，速率为每小时 530 公斤（正负 220 公斤）。此后排放量持续攀升至 2026年8月，2月之后的平均排放量为每小时 870 公斤（正负 165 公斤）。这一数值大约是该电厂 2026年3月许可证中 41 台机组折合每小时 47 公斤上限的 19 倍（正负 4 倍）。Phys.org 在报道该研究时给出的 8月峰值为每小时 1,250 公斤。按简单算术推算，如果每小时 870 公斤的排放持续一整年，总排放量将达到约 7,600 吨。

有一处差异值得注意。该论文 9月15日发布在 arXiv 上的早期版本给出的数值较低：每小时 730 公斤，为许可证折算速率的 16 倍，12月起始值为 460 公斤。已发表摘要中的数值更高。预印本使用 4 座电厂的数据校准。本文撰写时无法查阅正式发表版本的方法部分，因此数值变动的原因尚未确认；本文采用的是正式发表的数值。

## 针对尚未运行机组的许可证

每小时 47 公斤并非针对此次实测机组的限值。它来自密西西比州环境质量部（Mississippi Department of Environmental Quality）于 3月11日签发的一份许可证，对应 41 台永久机组的排放限值总和；这些机组每台都配备了选择性催化还原装置，可通过催化剂去除尾气中的氮氧化物。但截至 7月，现场实际运行的是 69 台车载临时燃气轮机，其中仅有 14 台装有此类设备。

根据密西西比州的规定，保持可移动状态且在现场停留不超过 12 个月的燃气轮机属于移动排放源，无需办理固定排放源许可证。7月30日，该州环境质量委员会（Commission on Environmental Quality）与 MZX Tech 签署了一项协议命令，认定在未持有此类许可证的情况下运行这 69 台燃气轮机“并未违反密西西比州的空气排放许可要求”。该命令为每台机组设定了退役日期，禁止在 7月15日之后新增机组，允许 14 台配备催化装置的机组中的 13 台运行至 12月31日，并要求在 60 天内对这 14 台机组完成排放检测。命令还记录，供应链问题导致部分永久机组交付延迟。所有临时机组必须在 2027年7月前撤除。

因此，卫星数据并未证明该电厂违反了许可证。它反映的是实际运行的机组与许可证为未来替代机组设定标准之间的差距。作者将此视为他们所展示的核心能力：对数据中心污染及合规情况的独立监测。航空航天学助理教授 Varon 向 Phys.org 表示：“我们已经证明，卫星可以作为监测超大规模 AI 数据中心空气污染的工具。”SpaceX 未回应 The Register 的置评请求。

## 轨道观测数据的局限

该方法存在已知局限，作者也在文中加以说明。在预印本中，原始反演结果比烟囱监测数据低 2.17 倍，研究团队据此按该倍数上调了对 Colossus 2 的估算值，所用拟合的相关系数为 0.78。2025年另一项涵盖 14 座电厂的研究发现，基于 TEMPO 的估算速率比监测数据低约 4 倍，并将原因归结为在强排放源附近难以准确反演二氧化氮柱浓度。以发电厂为基准校准，意味着假定密西西比州的这批燃气轮机在大气中的扩散行为与发电厂烟囱一致。此外，氮氧化物只是起诉书点名的污染物之一，诉状还提及了甲醛，而该论文并未估算甲醛排放。

这项研究反映的也是过去的情况。其数据截至 2026年8月中旬，此后机组配置已发生变化。据 DeSoto County News 援引当地一家报纸的报道，12月初，绍斯黑文市长 Darren Musselwhite 向市议会表示，截至 11月30日，燃气轮机数量已从 69 台降至 45 台。随着接入田纳西河谷管理局电网的新线路接管供电，机组数量预计在当周末降至 21 台，12月底降至 12 台。市长将噪声投诉减少归功于这一变化。已获许可的 41 台永久机组则尚未投运。

对于今后继续关注该场地的人来说，研究论文中的一句话或许最具参考价值。作者写道：“按照预期水平排放时，我们的 TEMPO 分析将无法探测到。”如果获批电厂按许可证要求运行，卫星将什么也看不到。

## 参考文献

- Claburn, T. (2026). *From space, cloud computing looks like cloud polluting*. The Register. https://www.theregister.com/ai-and-ml/2026/12/09/from-space-cloud-computing-looks-like-cloud-polluting/5315712
- DeSoto County News (2026). *Colossus 2 TVA Connection Means Fewer Southaven Turbines*. https://desotocountynews.com/desoto-county-news/colossus-2-tva-connection-southaven/
- Gauld, K. D., Varon, D. J., Balasus, N., & Cusworth, D. H. (2026). *Quantifying AI data center nitrogen oxide (NOx) emissions from space*. Proceedings of the National Academy of Sciences 123(51). https://doi.org/10.1073/pnas.2629795123
- Gauld, K. D., Varon, D. J., Balasus, N., & Cusworth, D. H. (2026). *Quantifying AI data center nitrogen oxide (NOx) emissions from space* (arXiv preprint, version 2, 15 September 2026). https://arxiv.org/abs/2608.22153
- Mississippi Commission on Environmental Quality (2026). *Agreed Order No. 7739-26, In re: MZX Tech LLC*. https://earthjustice.org/wp-content/uploads/2026/07/agreedorder.pdf
- NAACP & NAACP Mississippi State Conference (2026). *Complaint, NAACP v. X.AI Corp., No. 3:26-cv-74*. https://naacp.org/sites/default/files/documents/1%20-%20Complaint.pdf
- Phys.org (2026). *Data centers can produce pollution that is detectable from space, study finds*. https://phys.org/news/2026-12-centers-pollution-space.html
- Sun, K., Saju, J. A., Nowlan, C. R., González Abad, G., & Liu, X. (2025). *Hourly Nitrogen Oxides Emissions Estimated From TEMPO and Comparison With Facility-Level Monitoring Data*. Journal of Geophysical Research: Atmospheres. https://doi.org/10.1029/2025JD044565
- Varon, D. J., Jervis, D., Pandey, S., Gallardo, S. L., Balasus, N., Yang, L. H., & Jacob, D. J. (2024). *Quantifying NOx point sources with Landsat and Sentinel-2 satellite observations of NO2 plumes*. Proceedings of the National Academy of Sciences. https://doi.org/10.1073/pnas.2317077121
