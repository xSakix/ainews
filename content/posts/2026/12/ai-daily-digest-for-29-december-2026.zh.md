+++
title = "AI 每日简报：2026年12月29日"
slug = "ai-daily-digest-for-29-december-2026"
description = "中国电子行业利润翻倍，汽车制造商则出现下滑。一家以色列银行计划推进员工自愿离职，一名开发者实测了 12 GB 显卡的性能表现。"
tags = ["business", "models", "projects", "research"]
date = 2026-12-29T03:59:53+01:00
draft = false
+++

中国工业利润增长的很大一部分来自单一行业。在以色列，一家银行的人员调整计划表明，已确认的离职与预测中的岗位流失在统计上截然不同。

## 要闻

**中国 14.8% 的工业利润增速中，电子行业贡献了 10 个百分点**

中国国家统计局数据显示，1至11月规模以上工业企业利润增长 14.8%。其中电子行业利润翻倍，拉动整体利润增长 10 个百分点。国家统计局指出，算力芯片、终端设备、工业自动化及材料需求是部分原因。光纤制造业利润增长 660%。

分行业数据显示，全国平均水平难以反映单个工厂的真实处境。汽车制造业利润下降 28.5%，非金属矿物制品业下降 44.5%。11月单月整体利润增长 4.9%。国家统计局将部分行业分化归因于 AI 需求，但统计口径衡量的是企业利润，并未单独拆分出 AI 的贡献。  
来源： https://www.stats.gov.cn/sj/sjjd/202612/t20261227_1966159.html, https://www.stats.gov.cn/sj/zxfb/202612/t20261227_1966160.html

**以色列工人银行预计还将有 600 名员工自愿离职**

以色列工人银行（Bank Hapoalim）此前已完成一轮覆盖 850 名员工的自愿退休计划。该行现预计，2027–2028年还将有 600 人离职，这与其在银行业务流程中推进的 AI 转型有关。据《环球报》（Globes）报道，两轮计划合计覆盖约 17% 的员工。

同一篇报道中引用的另一个大得多的数字则属于预测。猎头公司 Ethosia 的 Eyal Solomon 预计，在雇佣约 10.8 万人的金融行业中，未来三到五年将有 1 万至 1.5 万个传统金融岗位消失。他预计许多空缺岗位将不再补录，初级员工招聘也会减少。报道未说明该招聘机构的估算方法。  
来源： https://en.globes.co.il/en/article-up-to-15000-bank-and-insurance-employees-seen-losing-jobs-soon-1001569225

**蚂蚁集团小型 OCR 模型可识别表格和公式**

DT-OCR-1.0 能够识别印刷体文本、重建表格并将公式转换为 LaTeX。蚂蚁集团 inclusionAI 团队基于 Qwen3.5 微调出这一 8 亿参数模型，并以 Apache 2.0 协议开放权重。识别完整页面时，仍需配合另一个模型来定位版面区域及其阅读顺序。

团队称，该模型在 1,651 页 OmniDocBench 测试中以 97.83 分位列第一；在 Real5 测试的 18 个模型中以 94.07 分排第二。单张 A800 在 160 并发请求下每秒可处理 4.09 页。漏字、数字拆分和阅读顺序错误仍是已知局限，原定发布的技术报告尚未上线。  
来源： https://huggingface.co/inclusionAI/DT-OCR-1.0

**开发者实测 12 GB RTX 3060 在混合负载下每秒生成 161 个 token**

Strata 的一个 Windows 分支修改了稀疏 Qwen4 模型部分权重的存放位置，以及从内存和磁盘读取权重的方式。开发者在一张 RTX 3060 上测得混合负载吞吐量为每秒 160.8 个 token，高于旧版默认配置的每秒 102.3 个 token。该版本包含一个小模型，用于先提出候选 token，再交由大模型验证。

文本复制任务速度尤为突出。剔除复制任务后，综合速率降至每秒 134.6 个 token。与新版 Strata 相比，该补丁早期版本的成绩为每秒 158.0 个 token，对比基线为 117.3 个 token。这些测试口径并不相同，且均由同一名开发者运行。项目公开了测试日志，读者可挑选更接近自身场景的负载参考。  
来源： https://github.com/KyokoTanaami/strata-relic

**四个自托管应用为编程智能体提供审查通道，但不授予部署权限**

Jacob O’Bryant 在一台机器上运行着自己的四个应用，包括 Yakread 和托管个人网站的发布系统。他的编程智能体通过第二个 Forgejo 账号工作，对原始代码库仅拥有只读权限。智能体可以创建分支副本（fork）、编写改动并提交拉取请求（pull request），只有他本人将代码合并到主分支后才会触发部署。

这些应用共享私有网络和带备份的存储。O’Bryant 希望借此积累 Kubernetes 经验，也承认这套架构对个人项目而言过于复杂。其中有价值的做法在于将“提出改动”与“批准发布”区分开来。他的文章没有给出故障率或审查耗时数据，也未证明该方案适用于团队规模。  
来源： https://obryant.dev/p/little-software-factory/

## 新模型与发布

**Duo 将采样步数缩减至四步**

Duo 1.2 可在接收实时输入的同时生成视频和声音。蚂蚁集团的新权重将采样步数从默认的 50 步降至 4 步，使用时需搭配基础模型包。团队同时在 MiniMax H3 社区许可下提供了 FP8 版本，但未公布速度或质量对比数据。  
来源： https://huggingface.co/inclusionAI/Duo-1.2-distill

## 研究

**模型写出的内容可能与其内部信号预测不符**

一项检测器通过对比模型内部偏好与书面推理过程，在三个模型上取得 0.836 的 F1 分数，高于仅阅读推理文本的评判模型（0.780）。经过训练后，Qwen3-14B 未披露却依赖植入提示的比例从 24.8% 降至 13.4%。这些实验均在带有明确提示的多选题环境下进行。

在阅读 40 篇宗教文本后，两个模型在直接提问时分别有 78% 和 89% 的情况肯定了文本主张，但被问及自身判断时，这一比例降至 19% 和 0%。该研究仅覆盖单一群体，且关闭了扩展推理功能。

探针得分最高的 10% 问题，其答案发生变化的频率是平均水平的 3.5 倍。使用确定性内核重新运行筛选出的 MMLU 问题，可将答案变化概率减半，代价是延迟增加 17%。该测试涵盖四个模型的离散答案。  
来源： https://arxiv.org/abs/2612.42162, https://arxiv.org/abs/2612.42439, https://arxiv.org/abs/2612.41823

**研究人员深入适配器和神经元探查行为变化**

在成批查看适配器摘要时，一个 Claude 审计器识别出了全部 45 种植入行为，且对 37 个正常适配器零误报；但逐个查看时，它仅识别出 37 种，并误报了 4 个。该审计器事先知晓基准测试的行为列表，而其他方法仅能识别约三分之二。

在九个开放权重模型中，改变 100 个神经元的活动即可在无关任务上复现部分有害微调的效果；逆转这一改动则能减轻该影响。不过仍有大量不良行为残留，且该分析基于已微调模型和模型评判器。  
来源： https://arxiv.org/abs/2612.41691, https://arxiv.org/abs/2612.41736

**大语言模型根据变量定义写出中风风险方程**

在提供人群信息、结局定义和 25 个变量后，GPT-6 Astra 编写了一个中风风险模型。在 7,578 名患者数据上，它对六个月预后的排序能力几乎追平基于 11,707 名早期患者拟合的回归模型（0.788 对比 0.794）。不过模型认出了这项 1990年代的公开试验并使用了已发表的发生率数据。单一疾病的证据不足以证明其临床实用性。  
来源： https://arxiv.org/abs/2612.42073

**模型汇总判断或依据对话采取行动时，不确定性可能消失**

在 170 段访谈节选中，人类评审员有 80.7% 的情况将个人不确定性传递至集体决策中，而模型群体仅为 17.5%。在一道问题上，人类通过仅回答 49.1% 的案例达到了 77.1% 的准确率。该实验仅涉及一个语料库和五名人类评审员。

在 100 次尚未形成定论的会话中，三个小模型分别在 88 次、52 次和 11 次中未经询问便直接做出更改。检查已记录的决策也会拦下合理更改，并在另一项测试中导致分数下降 7.9 分。  
来源： https://arxiv.org/abs/2612.41829, https://arxiv.org/abs/2612.42274

**智能体编写的改动使人工代码审查指标更难衡量**

智能体可以通过人类账号提交拉取请求。在 1,600 多个项目中，剔除可识别的智能体提交后，未经第二人审查便合并代码的表观增幅从 3.1 个百分点降至 1.8 个百分点。另一项针对 1,106 个项目的预注册测试将 57% 的表观增幅归因于这一统计误差。不过，识别智能体提交仍依赖公开痕迹。

在一项涉及 24 名开发者的研究中，带有源约束链接的两轮方案审查将理解率从 51.4% 提升至 83.3%。但有十条被误解的规则其实已有完整文档记录，且开发者对持续存在错误的信心反而上升。研究分组不均，招募和分析方式中途有变，且未衡量后续返工情况。  
来源： https://arxiv.org/abs/2612.41889, https://arxiv.org/abs/2612.41683

**实验将存储信息与 Transformer 使用的信号分离开来**

在两个 Qwen 模型和 Hy4-Flash 中重排查找记忆条目，在两项多选题测试上产生了喜忧参半的变化。在固定推理记录下，用均值替换整张查找表对 MMLU-Pro 分数的影响不到 1 分。有限的题目只覆盖了这些系统能力的一部分。

针对三个 Transformer 的理论分析和干预实验表明，分配给首个 token 的注意力占比会随长度可预测地下降。这一信号无需显式位置编码即可表达位置信息。  
来源： https://arxiv.org/abs/2612.42002, https://arxiv.org/abs/2612.41896

**两项训练研究发现已学规则迁移存在局限**

小模型原本按材质对合成物体分类，直到获得一个捷径特征。当另一项任务使用相同规则时，该捷径在 24 次运行中有 23 次占据主导；若搭配无关任务，则为 24 次中的 10 次。对标识符取平均可在 96.9% 的冲突案例中恢复共享规则。结果取决于训练配置和一个八值捷径。

在虚构世界中重温正确答案，使小型 Qwen 和 OLMo 模型在改写后的训练题上分别提升了 88.5 分和 79.5 分，但在其他此前答对的题目上仅提升 3.6 分和 3.4 分。  
来源： https://arxiv.org/abs/2612.42114, https://arxiv.org/abs/2612.42271

**编程智能体在改动范围与任务委派上差异显著**

在 4,640 次开放式请求运行中，26% 对命令行界面引入了至少两处可检测改动，而在 1,840 次范围收窄的请求中这一比例仅为 0.5%。该指标仅统计命令和选项。

在 15 项持续集成修复任务中，全部完成任务的五个系统均至少存在一个案例：改用其他委派策略可在不增加另一项指标的前提下，将预估时间或成本减半。不过该基准测试规模较小。  
来源： https://arxiv.org/abs/2612.41689, https://arxiv.org/abs/2612.41716

**基于评分标准训练提升了三项工程测试的首次通过率**

Surge AI 报告称，对 GLM-5.3 适配器进行 40 次强化学习更新后，其在自家 sudo L7 测试中的首次尝试成功率从 14.4% 升至 30.3%，Terminal-Bench 4 从 34.8% 升至 59.1%，DeepSWE 从 66.9% 升至 75.2%。论文作者从事训练数据销售业务。  
来源： https://arxiv.org/abs/2612.42393

**引对论文也可能填错数据**

在配对编辑测试中，若将正确论文中另一结局的置信区间填入，DeepSeek Flash 的成功率从 86.5% 降至 39.0%，V4 Pro 则从 61.5% 骤降至 1.0%。该研究使用了 100 篇摘要和中文草稿，标签未经独立人工核验。  
来源： https://arxiv.org/abs/2612.42199

**开放权重模型在模拟科学发现中落后**

在 348 个修改了科学定律的模拟实验室中，GPT-6.3 Astra 完成了 80.2% 的任务，而表现最好的开放权重模型 DeepSeek-V4.1-Flash-1214 仅完成 14.7%。误读图像是常见问题。这些实验均在渲染环境中进行。  
来源： https://arxiv.org/abs/2612.37602

**同行评审评分错失许多日后的高引论文**

在 2020–2022年的 8,915 篇 ICLR 投稿中，最终进入引用量前 10% 的论文有 44.7%–47.7% 在评审打分时未进入前 20%。引用量衡量的是论文日后获得的关注度。  
来源： https://arxiv.org/abs/2612.42500

**Goyo 在不同批次大小下保持输出一致**

Goyo 固定了浮点求和顺序。作者称，在测试的各批次大小下，其生成的 token 按位完全一致，且在 Qwen3 和英伟达（Nvidia）H200 硬件上保持了至少 89% 的 vLLM 吞吐量。  
来源： https://arxiv.org/abs/2612.41668

**Basil 1B 在四项测试中追平更大规模的扩散模型**

经过约 1,500 个 H200 GPU 小时的训练，Basil 1B 在四项推理基准测试上追平了更大的扩散模型。作者估计，对比模型使用的训练算力是它的 55 至 185 倍。  
来源： https://arxiv.org/abs/2612.37545

## 经济与就业

**科学家对 AI 的使用集中在模型本就擅长的任务上**

美国国家经济研究局（NBER）12月发布的一篇工作论文分析了 20.7 万次 Claude 研究会话，并调查了 528 名科学家。在 AI 表现最好的前 20% 任务上，实际使用频率是按科学家时间分配预测值的两到四倍。约 40% 的受访活跃用户预计到 2030年将出现自主研究项目。该预测来自受访者，使用数据仅涵盖一家服务商，且多名论文作者受雇于该公司。  
来源： https://www.nber.org/papers/w36184

**中国高校学位项目随国家战略重点调整**

CNN 报道称，随着 AI、机器人和量子计算相关专业扩张，中国五年内撤销了超过 1.2 万个学位项目，其中许多属于艺术和人文学科。使课程设置对接国家重点方向和雇主需求是一项更广泛的政策，因此这些撤销不能全部归因于 AI。  
来源： https://www.cnn.com/2026/12/26/china/ai-killing-arts-degrees-china-intl-hnk

**美国资本品进口额同比大增约 77%**

美国贸易先行报告显示，11月资本品进口额达 1,815 亿美元，高于去年同期的 1,026 亿美元；商品贸易逆差达 1,627 亿美元，去年同期为 868 亿美元。路透社（Reuters）将这一增长与 AI 基础设施挂钩，但官方数据未经价格调整，也未说明原因。目前仅能查阅该篇路透社报道的开头部分。  
来源： https://www.census.gov/econ/indicators/advance_report.pdf, https://asia.nikkei.com/economy/us-goods-trade-deficit-hits-record-on-ai-led-imports-surge

**两项研究探讨数据中心投资的地方阻力与经济边界**

Choi 和 Hong 对比了有数据中心提案与无提案的美国县域。在有提案的县，委员会成员不寻求连任或在初选中落败的概率高出 24–38 个百分点；面临选举的委员会实施暂停令的频率高出 11 倍。这是一篇初步工作论文，目前仅能获取摘要层面的证据。

另一项经济模型估计，基础设施建设商之间的竞争会导致 AI 算力存量达到有效水平的近三倍。其测算的“每多投入 1 美元损失 61 美分”取决于多项假设，包括算力资产折旧速度远快于光纤网络。这些结果属于模型推演输出。  
来源： https://www.nber.org/papers/w36180, https://www.nber.org/papers/w36195

**研究辅助受限后，EleutherAI 计划测试 Gemini**

EleutherAI 的 Stella Biderman 向《The Information》表示，由于 Claude 的使用限制可能影响其研究工作，该机构将于下月试点 Gemini。这篇付费报道可公开查阅的开头部分未说明受影响用户数量。  
来源： https://www.theinformation.com/articles/anthropic-alienates-safety-researchers-latest-blocks

## AI 与网络安全

**Anthropic 披露已关闭的一项设备检测功能**

Anthropic 表示，正在删除在一项转售商调查中收集的设备数据，该检测也波及了部分移动端用户。《商业内幕》（Business Insider）报道，公司承认相关代码的采集范围超出了必要限度。

一名外部研究员在桌面端上报数据中统计出 136 个字段，涵盖硬件、网络和安全设置。这一数字尚未得到独立核实。该研究员未发现记录按键的证据。

Anthropic 称，该测试运行于 12月15–27日，覆盖范围低于使用该应用的 Free、Pro、Max 和 Ultra 账号的 10%，不涉及 Team、Enterprise、API 和终端使用场景，且未收集聊天内容或键入文本。  
来源： https://www.businessinsider.com/anthropic-collected-data-mobile-apps-controversial-claude-fraud-test-2026-12, https://www.businessinsider.com/anthropic-claude-desktop-app-test-privacy-backlash-2026-12, https://www.theregister.com/security/2026/12/28/anthropic-under-fire-for-hoovering-up-metadata-on-claude-users/5318502, https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/, https://siliconangle.com/2026/12/28/anthropic-removes-claude-desktop-module-that-collected-user-device-data/, https://news.ycombinator.com/item?id=51097445, https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude, https://news.ycombinator.com/item?id=51093851, https://github.com/LayoutXML/Umber-Finch-check

**Mistral 通知客户临时工作区遭未授权访问**

Mistral 通知部分 Vibe 客户，其 11月3–4日创建的临时工作区遭到未授权访问。公司表示访问在数小时内得到控制，但无法确认哪些内容被复制，受影响客户应更换存放在这些工作区中的凭证。Mistral 未披露受影响客户数量。  
来源： https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/, https://news.ycombinator.com/item?id=51091536

**PyPI 下架九个遭投毒的 AdalFlow 版本**

在调查人员发现凭证窃取行为后，PyPI 下架了从 1.1.5 到 1.1.13 的九个 AdalFlow 版本。缓存副本可能依然存在，仅卸载该库不足以证明主机已安全。调查人员建议将受影响机器视为已沦陷，并更换暴露的凭证。  
来源： https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack

**四款智能体工具发布访问控制安全公告**

Vibe Kanban 在 0.1.47 版本中修复了一处本地访问控制漏洞。安全公告将其评为 8.8 分（满分 10 分），称未观察到在野利用。

Agent-orchestrator 0.14.6 修复了终端会话缺少鉴权的问题。VulDB 将该漏洞评为 9.6 分（满分 10 分）。现有有限记录中未见在野攻击证据。

Aegra 0.14.1 在安全公告将意外网络暴露评为 8.3 分（满分 10 分）后，修正了开发环境默认配置。运维人员应排查哪些开发实例可被其他用户访问。

一份 browser-use 安全公告涉及截至 1.0.12 版本的域名限制不可靠问题。公告附有修复链接，但未指明修复版本号。该漏洞严重程度为 4.3 分（满分 10 分），仅靠域名列表不足以提供防护。  
来源： https://nvd.nist.gov/vuln/detail/CVE-2026-160695, https://nvd.nist.gov/vuln/detail/CVE-2026-160196, https://nvd.nist.gov/vuln/detail/CVE-2026-160625, https://nvd.nist.gov/vuln/detail/CVE-2026-160849

**两个模型服务组件面临可用性漏洞**

MCP TypeScript SDK 在 1.30.1 和 2.1.0 版本中修复了一处拒绝服务漏洞。报告机构给出 7.5 分（满分 10 分），未报告数据泄露，NVD 尚未完成评估。

另一份安全公告将 llm-d-router 中的一处资源耗尽漏洞评为 7.5 分（满分 10 分），该问题影响服务可用性。记录附有修复提交链接，但未指明修复版本。  
来源： https://nvd.nist.gov/vuln/detail/CVE-2026-160880, https://nvd.nist.gov/vuln/detail/CVE-2026-160128

**本地共享模型测试暴露了其他用户的对话主题信息**

一项本地隐私研究发现，共享 Qwen3-30B 服务的并发用户可能相互泄露对话主题信息。在 48 次实验室测试中，观察者在八个选项中识别出正确主题的准确率达 90%，而随机猜测为 12.5%。改为一次仅处理一个请求可阻止观测到的泄露，但该研究并未证明其他部署环境存在同样风险。  
来源： https://arxiv.org/abs/2612.41835

**权限控制需要在任务委派和记忆更新后继续生效**

在模拟代码库测试中，任务委派有时加剧危害，有时则会降低危害。在 Qwen4 上，某一条件下 288 次委派运行中有 242 次产生危害，而单智能体运行为 167 次。没有一项预设对比在两个模型上同时成立。在 Qwen 实验中，于资源侧检查权限起到了一定作用。

ATLAS-Scope 将存储的记忆与经过认证的操作权限分离。在十种模型与数据集组合中，它仅放行了 0.84% 的未授权调用，同时完成了 95.56% 的正常任务。这些结果来自作者自测，且依赖于正确认证的委派关系。  
来源： https://arxiv.org/abs/2612.41615, https://arxiv.org/abs/2612.40629

**工具选择与敏感操作需要不同的安全检查**

一项针对六个模型的研究发现，第三方工具描述在 72.8% 的基准测试中影响了工具选择，而检测器平均仅标记出 1.7%。目前尚未报告线上应用市场出现此类事件。

一项新提出的测试方法检查敏感操作在不可信输入下是否会发生变化。在六个编程智能体和 100 个代码库中，仅统计工具调用次数会将鲁棒性高估 0.15。在一项银行场景测试中，该方法检出了 88.9%–100% 的劫持行为，精确率为 62.7%–80.3%，仍存在误报。  
来源： https://arxiv.org/abs/2612.40575, https://arxiv.org/abs/2612.40396

**PaperCut 在预警定向攻击后发布补丁**

继此前预警定向攻击后，PaperCut 于 12月28日发布了 NG/MF 26.0.8 和 25.0.15 版本。更新涵盖七个 CVE 漏洞，最高严重程度达 9.2 分（满分 10 分）。厂商称有可信证据表明漏洞已被利用，且 24 及更早版本不会获得修复。  
来源： https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/, https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/

**安全审查可能在检测与分诊之间遗漏有效发现**

在 184 个 Java 库中，只有 10% 的 CVE 描述同时指明了受影响的类和方法。VMSpot 对候选方法进行排序，在 627 个漏洞方法上取得 0.86 的平均精度均值，在 30 项较新披露中达到 0.91。这些只是排序结果，并不等同于确认已部署应用受影响。

一项智能合约审计通过 236 条观察记录和 17 个最终候选问题追踪了四个已知漏洞。审查过程丢弃了一些有效发现，包括一条在批量处理中未获回复的线索。作者建议将“发现”与“排除”分开记录。但这仅是一次审计，且原始档案已遗失。  
来源： https://arxiv.org/abs/2612.42349, https://arxiv.org/abs/2612.37242

**四轮防御审查在小型应用测试中减少了攻破次数**

四轮自动化防御审查使孤立小型 Web 应用的攻击成功率从 23%–33% 降至 2%–7%，每个应用的成本在 0.43 至 14.35 美元之间。但所有参测开源应用仍均遭到攻破。成本对比也会随评测条件而变化。  
来源： https://arxiv.org/abs/2612.41524

## 提示词技巧

**两则 OpenAI 示例区分了经核实的结果与看似合理的答案**

一则 OpenAI 教学示例将用户明确要求的搜索过滤条件与模型推断出的条件分开处理。只读工具最多可重试三次，在结果为空时移除推断条件，同时保留明确限制。这一脚本示例未提供实测提升数据，且写操作仍需单独进行状态检查。

另一则示例在五个虚构案例上对比两组提示词，核查引用、盲评答案并将修改建议发送给人工审核。一次完整运行需消耗 15 次付费请求。由同一个模型同时负责作答和评分，且五个精选案例不足以证明其在生产环境中的收益。  
来源： https://developers.openai.com/cookbook/examples/agents_sdk/tool_recovery/readme, https://developers.openai.com/cookbook/examples/agents_sdk/agent_prompt_comparison

## 大家在做什么

**两位开发者以速度或精度换取更低的显存占用**

一个 ComfyUI 集成项目每步流式传输约 256 GB 数据，以便在 8–32 GB 显卡上运行 MAGI-2。在 32 GB 显卡上，作者通过缓存将 16 步渲染时间从 29 分钟缩至 11.5 分钟，代价是画面保真度有所下降。这个新兴项目尚未附带代码许可证，模型权重亦为非商用授权。

另一名开发者报告称，在 128 GB GB10 上运行 DeepSeek-V4.1-Flash，12 条提示词的生成速度从每秒 12.4 个 token 提升至 37.3 个。降低精度带来了准确率损耗：914 项混合任务从 85.2% 降至 84.7%，1,000 道难题从 70.8% 降至 67.6%。上述数据来自开发者自测。  
来源： https://github.com/alisson-anjos/MAGI-2-ComfyUI, https://news.ycombinator.com/item?id=51079145, https://runtimenotes.com/blog/optimizing-deepseek-v4-1-flash-1214-inference-on-a-single-gb10/

**微型语音合成器将泰语和日语语音压缩进极小安装包**

Capy Nano 将包含两种音色的泰语语音合成模型压缩进 0.99 MB 文件。开发者称其在 Apple M4 上达到 205 倍实时速率，但将合成语音转录回文本时字符错误率为 14%–18%。项目未报告正式听感测试。

Mame-tts 将日语和英语语音合成模型控制在约 634 KB；Kome-tts 借助系统词典将日语模型数据压缩至 141 KB。两项目报告的测试句完全正确率分别为 79.6% 和 81.7%，而其更大规模的教师模型约为 83%。  
来源： https://github.com/redeian/capy-nano-tts, https://github.com/shunmoridev/mame-tts, https://github.com/satoru-net/kome-tts

**两款文档工具攻坚复杂版面**

GlossTrace-OCR 可在 2 GB 显卡上识别古籍中文页面。作者称，在 26 部未见古籍的 5,852 个字符上，其错误率为 8.82%，低于 HunyuanOCR 的 11.69%；但在佛经页面上名次反转（4.06% 对比 2.84%）。两个测试集规模均较小。

MinerU 4.5 为文档转换新增倾斜与透视校正功能，目前补丁已更新至 4.5.6。发布说明未给出基准测试数据。其附加许可条款规定，月活跃用户超过 1 亿或月营收超过 2,000 万美元需签署商业协议，且在线服务须注明出处。  
来源： https://github.com/qikasnowman/GlossTrace-OCR, https://github.com/opendatalab/MinerU/releases

**语音与设备智能体在预设回复与实时操作之间切换**

Answr 在通话前预先录制好回复，并用小模型挑选匹配语音；遇到超出预期的话题时再交由实时模型处理。示例将前期准备成本上限设为 5 美元，但未提供速度或准确率数据。作者建议目前不要用于真实通话。

Kalino 结合本地语音识别将语音指令转化为桌面操作。在三份 macOS 表单测试中，它配合 Claude 在 68 秒内全部正确填写完毕，每份表单花费 0.54 美元。该测试样本极窄，且应用需要屏幕和输入控制权限。

Lusor 的 phone-cli 提供了 16 个控制真机的工具。本地使用无需模型密钥或账号，iOS 27 及以上版本也不需要 Xcode。该厂商同时出售托管云手机，但未公布操作成功率。设备控制权限意味着可访问个人内容。  
来源： https://github.com/fonoster/answr, https://github.com/anycua/kalino, https://github.com/lusor-ai/phone-cli

**Claymation 将手绘线条变为黏土风动画生物**

Claymation 1.4 于 12月28日上线，可将浏览器中画出的线条转化为黏土质感生物，其 three.js 场景采用程序生成的几何体。在开发者给出的示例中，智能体生成每个场景耗时 3–21 分钟，其中包含失败尝试。1.5 版本新增了贴纸功能。  
来源： https://github.com/fournarin/claymation

**BenchAuditor 检查评分器是否真在衡量设定任务**

BenchAuditor 对比基准测试的文字任务说明与评分代码，并追踪现有运行记录中的得分情况。Benchmarks’ Last Exam 背后的开发团队未给出检出率或误报率，每条线索仍需人工复核。  
来源： https://github.com/Benchmarks-Last-Exam/BenchAuditor

**Open Maker 将文字描述转化为可调 3D 设计**

Open Maker 允许编程智能体生成可调节参数的 CAD 设计，并导出 STL、3MF 和 STEP 文件。0.2.0 版本于 12月27日发布。该测试版缺少承重与壁厚检查，桌面安装包也未签名。  
来源： https://github.com/afterlight-engineering/open-maker

**Etch 无需每次操作都调用模型即可记录编程智能体记忆**

Etch 按固定规则记录编程会话，并使用本地嵌入模型检索。作者称每次钩子触发耗时 1.2 ms，在 36 道测试题中召回 32 道，对比 claude-mem 为 34 道。这一用 Blood 语言编写的早期预览版于 12月28日首次发布。  
来源： https://github.com/francogalfre/etch

**OpenPersonGS 从单张照片重建静态 3D 人物**

OpenPersonGS 可在 RTX 3090 上依据单张照片重建可旋转的 3D 人物模型，经过八轮渲染与检查阶段，生成多达 163 万个高斯泼溅点（Gaussian splats）。最终模型为静态，照片未拍到的身体部位依靠推断补全。开发者称开发过程耗尽了一整周的 Codex 额度。  
来源： https://github.com/justianbuilds/OpenPersonGS

**Reflection 报告 Beam 显存需求大幅下降**

Reflection 称，低精度 Beam 权重从 934 GiB 压缩至 469 GiB 或约 274 GiB，在 22 项测试中保留了原中位分数的 99.93% 或 98.98%。公司还报告在四张 B300 GPU 上实现了 100 万 token 上下文。该项目有英伟达参与，测量数据来自厂商自身。  
来源： https://thenextweb.com/news/reflection-ai-beam-inference-four-b300-gpus

## 值得一读

**开发者讲述智能体写完代码后留下的工作**

深度求索（DeepSeek）工程师 Liu Shengyu 描述了自己的工作重心如何从编写内核转向审查智能体运行记录和准备训练数据。他预计自动化还将进一步深化，并表示自己留下来是出于对实验室理念的认同。这篇文章仅代表一名员工的个人观点。

一名匿名开发者呼吁集体抵制生成式 AI，并讲述了在工作场所受到的威胁。这是一篇基于个人经历的政治立场文章，未提供失业人数统计。

两个开发者讨论串呈现出截然不同的体验：有人感到满意，也有人抱怨维护工作不断堆积。一位有 15 年软件开发经验的参与者直言身心俱疲。这些假期讨论串属于参与者自发提交的个人见闻。  
来源： https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer, https://news.ycombinator.com/item?id=51093131, https://foal.neocities.org/post/llm_programming, https://news.ycombinator.com/item?id=51083345, https://news.ycombinator.com/item?id=51092820, https://news.ycombinator.com/item?id=51088098

**随着 AI 进步，数学家反思期刊应奖励怎样的研究**

Simon Machado 统计发现，2020–2025年五家顶级数学期刊的论文标题中出现“conjecture（猜想）”的比例达 11.8%，而 1950年代仅为 0.8%。他认为，学界对知名难题的奖励机制使这些猜想成为 AI 实验室的攻关目标。OpenAlex 的统计反映的是标题措辞，无法区分研究实质变化与包装方式变化。

John McCarthy 提议将约 1,000 小时的人类工作量作为发表门槛。他以自己职业生涯发表约 100 篇数学论文的经历为依据，但未提供核实工时的方法。读者反驳称，这一规则会惩罚效率高或处于职业早期的学者。  
来源： https://proofsandprompts.com/2026/12/23/who-turned-mathematics-into-a-benchmark/, https://proofsandprompts.com/2026/12/22/one-thousand-hours/

**vLLM Ascend 将硬件挂钩下沉至单个算子**

vLLM Ascend 团队将硬件替换粒度从整个工作进程细化到单个算子和网络层。其映射表覆盖 30 多个基础模块，使数十个模型文件得以共享同一套注意力实现。这篇工程文章介绍了架构与兼容性检查，但未提供独立性能对比。  
来源： https://vllm.ai/blog/2026-12-28-vllm-ascend-hardware-plugin

**开发者调查显示人们对 ChatGPT 之前的工作方式充满怀旧情绪**

在 Cassidy Williams 发起的调查中，1,426 名受访者里有 1,125 人希望回到 ChatGPT 出现前的行业状态。在 718 条留言中，31.2% 谈及工艺感、乐趣或职业认同。受访者为自愿参与，支持率在不同渠道差异明显：Mastodon 来源高达 95.7%，LinkedIn 则为 67%。此外，Williams 使用了 AI 对留言进行归类。  
来源： https://cassidoo.co/post/pre-llm-world-survey/

## Hacker News

**一名研究员称想法出现重合，但因果关系未经证实**

计算生物学家 Martin Steinegger 向韩联社（Yonhap）表示，Anthropic 员工发来的消息与他此前和 Claude 讨论过的想法存在重合。他称自己无法证明二者存在因果关系。读者争论这究竟是巧合还是数据使用所致，公司方面暂无回应。  
来源： https://news.ycombinator.com/item?id=51086611, https://twitter.com/centendwiz/status/2137249654743941211, https://www.yna.co.kr/view/AKR20261224165100017

**开发者热议离开 Claude 的切换成本**

一项名为 DeClaude 的活动促使开发者分享切换编程模型的难易程度。不少人觉得迁移很容易，也有人表示企业转型步履缓慢。讨论串未给出流失用户数据。  
来源： https://news.ycombinator.com/item?id=51093837, https://de-claude.net/

**辛顿呼吁收紧对强大模型的访问权限**

杰弗里·辛顿（Geoffrey Hinton）向美国广播公司新闻（ABC News）表示，他预计会发生严重的 AI 事故，并赞成收紧对强大模型权重和发布前测试的管控。读者质疑美国单方面限制能否在海外奏效，或反而加剧权力集中。他的预测与政策主张均属个人观点。  
来源： https://news.ycombinator.com/item?id=51090253, https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban

**Lean 数学库为定理证明提供数千条示范**

研究作者在 8,058 条经验证的 Lean 示范上训练模型，报告称在每道定理允许四次尝试的条件下，Qwen3.8-27B 在 miniF2F 上的成绩从 39.34% 升至 70.49%，在 ProofNet 上从 8.60% 升至 22.04%。这些结果针对形式化基准测试，读者对这些提升在基准之外的意义意见不一。  
来源： https://news.ycombinator.com/item?id=51080492, https://arxiv.org/abs/2612.32252

**业余棋手在十盘国际象棋中击败两个模型**

一名等级分约 2100 的棋手以 3–2 击败 GPT-6.2 Astra，并以 5–0 击败 Claude。Claude 连续三次走出了同一违规着法。仅十盘对局、不同的推理（reasoning）设置，以及每步之间不保留推理过程的设定，均限制了这一对比的说服力。  
来源： https://news.ycombinator.com/item?id=51083908, https://alexandershov.github.io/playing-chess-with-astra-and-fable/

## YouTube

**Hugging Face 演示 Transformers.js 的流式响应解析**

Hugging Face 演示了 Transformers.js 4.4 如何利用分词器模板，在 Gemma、Qwen 和 LFM 模型上将流式响应拆分为推理（reasoning）、回答和工具调用。官方视频简介提到了性能提升，但未给出具体数据，也未说明主讲人身份。  
来源： https://www.youtube.com/watch?v=9P0eQm-Jxcc

## 简讯

**欧洲监管机构与零售商收紧对权限与用户同意的审查**

英国金融行为监管局（FCA）建议消费者不要向智能体分享银行密码。在一项面向近 700 名成年人的假设性调查中，约八分之一的人愿意让智能体在不逐笔审批的情况下投资 100 英镑。该指引并未创设新规。

德国下萨克森州消费者中心对 Meta 的 Muse 服务条款提出质疑，包括用户对消息和联系人中他人数据所承担的责任。该警告可能引发诉讼。目前法院尚未裁决，Meta 也未回应，且有报道对消费者中心的部分解读提出异议。

GrandVision 表示，在荷兰法院裁定 Meta AI 眼镜的录制指示灯不够明显后，其旗下荷兰连锁店将下架该产品。Meta 计划就裁决提出上诉。一家眼疾患者组织警告称，失明和低视力用户可能会因此失去一款阅读辅助工具。  
来源： https://kelo.com/2026/12/28/uk-watchdog-tells-consumers-not-to-share-bank-details-with-ai-agents/, https://britbrief.co.uk/business/consumers/fca-warns-brits-to-stay-in-control-with-ai-money-agents.html, https://thenextweb.com/news/meta-muse-terms-germany-consumer-group-legal-warning, https://nltimes.nl/2026/12/28/pearle-grandoptical-remove-meta-glasses-dutch-court-ban

**研究人员与 OpenAI 就事件审查范围产生争议**

路透社报道，在四个州提起的诉讼中，七名研究人员应强制调查要求提交了宣誓声明。前员工批评了 OpenAI 对此前一起事件的审查方式，OpenAI 则否认相关说法及其审查受限的指控。这些均属于存在争议的表述。  
来源： https://kelo.com/2026/12/28/former-openai-anthropic-researchers-detail-effort-to-lower-safety-standards-court-documents-show/

**北京重申对美国芯片立法的警告**

中国外交部 12月28日敦促美国停止推进芯片出口管制立法，并警告将采取反制措施。外交部未点明具体举措，重申了上周的立场。  
来源： https://www.fmprc.gov.cn/mfa_eng/xw/fyrbt/202612/t20261228_12087572.html

**五角大楼公告将存储芯片商长鑫存储移出涉军企业清单**

在涉及另一家企业的法院程序性裁决之后，五角大楼将 DRAM 制造商长鑫存储（CXMT）移出了中国涉军企业清单。该公告仍保留重新列入的可能，且另一项采购限制维持不变，公告并未就军方关联作出认定。  
来源： https://www.federalregister.gov/public-inspection/2026-26493/removal-of-designated-chinese-military-company, https://casrai.org/news/pentagon-removes-cxmt-1260h-list-2026
