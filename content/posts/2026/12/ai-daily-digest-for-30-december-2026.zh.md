+++
title = "AI 每日简报：2026年12月30日"
slug = "ai-daily-digest-for-30-december-2026"
description = "美国劳动者描述 AI 在日常工作中的实际用途。Reed 披露毕业生岗位招聘缩水，OpenBMB 发布一款可在调用工具时持续倾听的模型权重。"
tags = ["business", "models", "projects", "research"]
date = 2026-12-30T04:03:49+01:00
draft = false
+++

一项针对美国劳动者的调查统计了人们交给 AI 处理的任务数量，一家英国招聘机构则统计了面向毕业生发布的岗位数量。这两项指标揭示了变化中的劳动力市场不同的一面。

## 要闻

**劳动者在工作中使用 AI 的范围比普及率数据所显示的更窄。**

两位经济学家先请美国劳动者描述自己的工作内容，再询问其中哪些任务涉及 AI。一名 AI 访谈员在9月和10月与 769 人进行了对话，随后由语言模型逐项对他们的叙述进行分类。按人数统计与按任务统计呈现出截然不同的图景：51% 的受访者表示至少在一项核心任务中使用了 AI，但这些用户平均仅在 27% 的核心任务中应用了 AI。

对许多人而言，使用模型意味着获得辅助，同时自己仍对结果负责。在 AI 用户中，仅有 3.5% 描述了至少一项完全由 AI 独立完成的核心任务。劳动者提到的好处包括节省精力、提高质量，以及完成原本无法做到的事。作者通过网络招募受访者，并按美国就业结构对样本进行了加权。这篇预印本衡量的是劳动者对自己工作的口头描述，并未观察他们的屏幕操作，也未确定雇主究竟能将多少岗位自动化。  
来源： https://arxiv.org/abs/2612.42986

**Reed 英国网站的毕业生招聘岗位在四年内从 18 万个降至 4 万个。**

James Reed 向《卫报》（The Guardian）表示，这一降幅在编程和数据录入岗位上尤为明显。对于通过该公司寻找第一份工作的毕业生来说，这一数字意味着该平台发布的就业机会大幅收缩。

Reed 将部分下滑归因于雇主采用 AI，同时也指出税负上升给招聘带来压力。他的数据仅统计了单一网站上的招聘广告，无法说明有多少岗位转移到了其他招聘渠道、实际录用了多少人，也无法确定如果没有 AI，雇主原本会减少多少招聘。  
来源： https://www.theguardian.com/technology/2026/dec/29/uk-jobs-being-devoured-by-ai-says-boss-of-recruitment-firm-reed, https://news.ycombinator.com/item?id=51101734

**OpenBMB 发布可在调用工具时持续倾听的模型权重。**

MiniCPM-o 5.5 能够接收实时视频和音频、进行语音输出并调用工具，且无需暂停对话等待工具返回结果。继此前开放 API 访问后，此次新版本按 Apache 2.0 协议提供了可下载权重。OpenBMB 称，通过量化与内存优化，该模型将显存占用从 42.4 GiB 降至 7.58 GiB，足以在 M4 iPad 上演示运行。

在该实验室的测试中，第 95 百分位决策延迟从 2.28 秒降至 0.88 秒。据其报告，模型在 Full-Duplex-Bench v3 上取得 60.0 分，而 Gemini 4 Live 为 59.0 分。横向对比取决于测试项目与模型版本：另一项结果对比的是 GPT-Live-1 而非 1.2。可选的草稿模型仅能加速文本与视觉处理。上述数据均来自该实验室。  
来源： https://huggingface.co/openbmb/MiniCPM-o-5_5

**Marlin-4B 体积仅 2.6 GB，在六项测试中微弱领先一款 24B 模型。**

Konstantinos Sarantinos 和 Gregory Sarantinos 让循环模型能够访问自身计算过程中的中间状态。经过短暂微调后，这些状态无需增加可学习参数即可充当额外记忆。开发者公开了代码、权重和论文，并在 Apple M4 Max 上测得这一小模型的生成速度达到每秒 114.9 个 token。

对比表格为社区热议的标题加上了重要限定。Marlin 在六项测试中平均得分为 66.0%，仅略高于 Devstral Small 2 的 65.1%；而 Gemma 4 12B 平均达到 78.0%，Qwen3.5-9B 为 68.8%。所有数据均由作者自行测得。有意在本地运行该模型的读者，可以将 2.6 GB 量化版本的表现与其击败哪些更大模型的说法分开看待。  
来源： https://github.com/simeronAI/marlin, https://arxiv.org/abs/2612.39723, https://news.ycombinator.com/item?id=51105330, https://huggingface.co/SimeronAI/Marlin-4B

**按完整会话调度将首 token 延迟提前了 5.58 秒。**

vLLM-Router 团队在 16 块英伟达（Nvidia）H20 GPU 上重放了 128 个并发智能体（agent）会话。请求通常能命中先前对话的缓存副本，但在模型开始作答前仍需在繁忙的服务器上排队等待。将后续请求路由至存有历史记录的服务器虽能节省计算量，却导致队列集中。

一种对完整会话进行准入、暂停和恢复的调度器，将平均首 token 延迟从 21.23 秒降至 15.65 秒，缓存命中率维持在 95% 左右。不过，响应完成的平均总耗时仅改善了 1.71%，输出吞吐量仅提升 0.14%。这些数据是该团队在修改了工作节点的实验版本上测得的，对比基准为 0.1.15 版本。  
来源： https://vllm.ai/blog/2026-12-28-vllm-router-agent-aware-scheduling

## 新模型与发布

**LLaDA3.0-Live 可在对话同时将任务交由后台智能体处理。**

蚂蚁集团（Ant）这款语音模型在其语言组件中每个 token 激活 13 亿参数。该实验室报告称，在打断结束后 990 ms 即可回复，任务委派的首次成功率为 53%。实验室也提醒，模型在处理人名、数字和打断场景时可能出错。应用方必须自行提供工具并落实权限控制。  
来源： https://arxiv.org/abs/2612.44721, https://huggingface.co/inclusionAI/LLaDA3.0-Live

**Sand AI 发布 MAGI-2 完整权重。**

这款 482B 参数模型可生成带立体声音频的 540p 或 720p 视频，仅其 Transformer 部分就占用约 965 GB。参考配置采用 8 块单卡显存约 240 GB 的 GPU。模型卡未提供质量基准测试，营利性机构即使仅作内部评测也需获得书面许可。此次发布的是实验室官方权重，此前社区已有移植版本。  
来源： https://huggingface.co/sand-ai/MAGI-2

**LLM-jp 发布双语科学推理（reasoning）模型。**

这款 8B 模型在额外 1500 亿个 token 上完成了训练，在团队的 11 项科学任务中平均得分 64.9，高于前代的 53.2，但低于 Qwen3.5-9B 的 73.6。该研究模型可能不断重复输出直至耗尽 token 上限，且在 HLE-Diamond 上仅得 3.2 分。  
来源： https://huggingface.co/llm-jp/sci-llm-jp-4-8b-thinking

## 研究

**队友的回答可能让智能体放弃核查证据。**

在七个模型中，当系统允许引用先前结果时，一条错误的归档笔记会使证据核查率从 97% 降至 27%。测试主要采用合成数据、小样本，且没有人类对照组。在一次预订模拟中，仅移动一个成功标签，就使 78 次推荐中的有效次数从 72 次降至 36 次。另一项研究发现，12 个模型中有 8 个会偏袒曾帮助过自己的对象。这些互动历史均为脚本设定，并不能证明模型具有类似人类的动机。  
来源： https://arxiv.org/abs/2612.43858, https://arxiv.org/abs/2612.44139, https://arxiv.org/abs/2612.43661

**从模型中读出信念表征，不代表模型实际使用了它。**

V-JEPA 2 在合成视频中编码了观察者所看到的内容，但对其搜索预测的改变幅度仅为基于信念训练的预测器的 0.4%。全部 32 项实验均经过预注册，不含人工评分。在另一项算术实验中，修改模型内部表征可以控制输出结果，但三个小模型中只有一个能在另一道题上稳定复用该数值。  
来源： https://arxiv.org/abs/2612.44217, https://arxiv.org/abs/2612.46372

**保存的权重可能与训练奖励日志相矛盾。**

通过比对检查点之间的差异，研究人员在四个 30B 模型中准确识别了全部 48 项惩罚声明；在 120B 模型测试中，定向搜索识破了 200 条伪造记录中的 194 条。不过，非定向搜索未能奏效，有一种优化器会导致该方法失效，且审计方必须拿到检查点或其摘要。即便比对结果一致，也不能证明日志真实无伪。  
来源： https://arxiv.org/abs/2612.45376

**权重不变的情况下，一次库更新改变了多语言阅读得分。**

Transformers 从 5.6.0 到 5.18.0 之前的所有版本，在加载部分 Qwen 模型时会拆分元音符号。在 Belebele 基准测试中，Qwen3.5-4B 在 12 种受影响语言上平均失分 18.1 分，泰米尔语更是下降 32.9 分。该库已针对受测模型完成修复，但此前公布的分数仍留在记录中。测得的影响主要涉及单一模型家族和单个基准测试。  
来源： https://arxiv.org/abs/2612.44250

**简单重试的效果可能胜过被归功的提示词修改。**

面对被拒的错误答案，开放模型仅获知答案和被拒结果时纠正了 27%，而同时看到推理（reasoning）过程时仅纠正了 8%。不过，当正确答案被误拒时，保留推理过程反而有帮助。这一结果受限于 token 预算和自动评分机制。在四项 GEPA 任务中，不修改提示词直接重跑，即可复现至少 45% 的表面修复收益。  
来源： https://arxiv.org/abs/2612.44839, https://arxiv.org/abs/2612.42874

**模型对人与价值观的回答取决于提问框架。**

在五个开放模型中，前置对话会改变模型看似稳定的自我报告：尽管总体分布变化不大，Llama 仍有至少 28% 的配对回答改变了标签。该研究仅采用了一套英文题集。在十项调查中，模拟受访者往往抹平了群体内部差异；直接询问统计数字的准确度与调查 200 人大致相当，不过三个小模型更偏好角色扮演设定。在脚本化的两难情境中，六轮说服改变了三个模型后续的选择，其中一次偏移在经历 30 轮中性对话后依然存在。  
来源： https://arxiv.org/abs/2612.46129, https://arxiv.org/abs/2612.45751, https://arxiv.org/abs/2612.44708

**对比方式本身就可能逆转评测结论。**

在 28,500 段零售对话中，单次前后对比将 52%–73% 的无变化试验错判为提升或下降，不过该测试仅覆盖同一领域的两个模型。在 400 道题上，一项单作者审计显示，同等证据下 Mem0 领先 14–16 分，但在相同总 token 预算下普通检索反而领先 6–7 分。在 11 个评判模型中，拉长相邻答案的长度会压低未改动答案的得分；摘要未给出效应量。  
来源： https://arxiv.org/abs/2612.45641, https://arxiv.org/abs/2612.43880, https://arxiv.org/abs/2612.42635

**借助 AI 取得的表现难以迁移到部分无辅助测试中。**

一项单作者对 39 项研究的综合分析估计，有 AI 辅助时的效应量为 0.56，无辅助时仅为 0.08，且后者的置信区间跨越零值，各研究质量参差不齐。在近 600 场书面口试中，提交的代码质量更高并不预示口头解释更好；这些考试由模型主持并评分。在另一项实验中，七个模型在 700 条科学陈述上的思考 token 数量与人类反应时间仅呈弱至中等相关。  
来源： https://arxiv.org/abs/2612.45142, https://arxiv.org/abs/2612.43630, https://arxiv.org/abs/2612.46075

**算术表征与重复层揭示了不同的局限。**

研究人员在算术任务中发现了周期取决于数位的螺旋形数字表征，修改这些表征会直接改变输出数字。另一项研究在六个开放模型中发现，在每 token 计算量相同的情况下，非共享层优于权重共享的循环层；在该训练设置下，共享权重节省了内存，却未能缩短推理过程。  
来源： https://arxiv.org/abs/2612.45987, https://arxiv.org/abs/2612.45939

**综合得分与风格相似度都需要更细致的审视。**

二值搜索嵌入保留了 97% 的基准测试表现，但在构造的测试对中逆转了 30% 的否定判断，而对照组至多为 7%。另一项研究发现，30 个来自中国实验室的开放模型中有 60% 呈现出类似 Claude 的工具调用风格，而其余 15 个模型中这一比例为 13%。仅凭风格无法证明存在蒸馏。  
来源： https://arxiv.org/abs/2612.43014, https://arxiv.org/abs/2612.43650

**编造一个数字就能让回答显得更具新意。**

只需加上一个带两位小数的数值和置信区间，60 份回答中被判定为新颖的比例就从 0.60 升至 0.95。即便发现纯属虚构，评判者依然会奖励表述的具体程度。  
来源： https://arxiv.org/abs/2612.45628

## 经济与就业

**一家公司使用 Copilot 与重复来电减少相关。**

在一家巴西出行与支付公司的 1,219 名客服人员中，有记录的 Copilot 使用对应一天内重复来电率下降 0.66 个百分点，一个月内下降 1.28 个百分点。处理时长与满意度未见显著关联。上述结论来自 5,611 个客服人月的观察性数据。  
来源： https://arxiv.org/abs/2612.45694

**Scalare Partners 由合伙人分担离任首席执行官的职责。**

据《商业内幕》（Business Insider）公开可见的报道开头，四名合伙人将分担这项工作，董事会规模也将缩减至三人。这家澳大利亚投资机构将此归功于财务、人力资源、合规和营销领域的 AI 工具，同时它也在追求盈利，未来仍可能重新任命首席执行官。  
来源： https://www.businessinsider.com/ceo-ai-scalare-partners-australia-2026-12

**报道将甲骨文（Oracle）的信贷额度与博通（Broadcom）及 OpenAI 芯片联系起来。**

甲骨文此前披露了一项 157 亿美元的信贷额度。The Information 如今指出，博通是这笔贷款的提供方，资金用于采购博通与 OpenAI 联合研发的 Jalapeño 芯片。公开可见的报道开头称该消息来自两位匿名人士，两家公司均未证实。  
来源： https://www.theinformation.com/articles/oracle-borrowing-16-billion-buy-openais-jalapeno-chips

**两个欧洲算力项目面临需求与土地方面的质疑。**

彭博社（Bloomberg）摘要援引匿名消息人士称，意大利因担心需求不足，正撤回欧盟（EU）资金申请；报道未提供官方决定或算力规模数据。在荷兰，南荷兰省（Zuid-Holland）表示，VOLT 拟在 10 公顷土地上建设 800 MW 站点的方案与省级土地使用规定冲突。该省希望国家层面就项目重要性作出裁定，尚未发布最终否决决定。  
来源： https://www.bloomberg.com/news/articles/2026-12-29/italy-drops-planned-eu-ai-data-center-bid-due-to-demand-concerns, https://nltimes.nl/2026/12/29/zuid-holland-resists-plans-20-billion-euro-ai-factory-rotterdam-port

**一家应用开发商称 Claude 默认数据留存政策限制了推广。**

The Information 报道称，最新推出的更大规模模型默认将 API 数据留存 30 天。Day.ai 表示，每位受影响的企业客户都需要单独申请豁免。该政策已于12月21日公布，此次新进展是这家供应商对其实际影响的说明。公开节选未给出受影响企业的数量。  
来源： https://www.theinformation.com/articles/anthropics-new-data-policy-opus-model-sparks-backlash

**早期人形机器人交付遭遇尚未解决的安全难题。**

1X 表示首批 Neo 机器人已于12月交付给亲友，同时放弃了原计划的远程操控方案，且未公布出货量或实测性能。韩国发布的自愿性工作场所指南要求机器人在人员附近减速运行、具备安全停机功能，并在存在严重风险处加装护栏。人形机器人目前仍游离于官方工业机器人检验体系之外。  
来源： https://www.businessinsider.com/1x-shipping-household-neo-robot-to-friends-and-family-teleoperation-2026-12, https://thenextweb.com/news/south-korea-humanoid-robot-safety-guide-no-fences

## AI 与网络安全

**谷歌（Google）通报 Gemini 代码遭复制，议员呼吁举行听证会。**

谷歌表示，一名入侵者于12月24日至25日从测试环境中复制了两款已发布 Gemini 版本的代码。公司称未发现模型遭篡改，也无证据表明客户数据、训练数据或未发布模型被访问，且未提及权重遭窃。彭博社将股市下跌部分归因于市场在清淡交投与其他重大消息叠加下的监管担忧。美国众议院计划于2月9日举行听证会。众议院公告及参议院另一项请求均未确认任何首席执行官将出席。  
来源： https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/, https://news.ycombinator.com/item?id=51104011, https://www.bloomberg.com/news/articles/2026-12-29/us-stock-futures-dip-amid-ai-chip-tension-us-strikes-on-cuba, https://democrats-energycommerce.house.gov/media/press-releases/pallone-announces-february-9-hearing-ai-ceos, https://www.sanders.senate.gov/press-releases/news-sanders-calls-on-ai-ceos-to-testify-before-help-committee/

**六份安全公告凸显智能体工具的权限风险。**

VulnCheck 报告监测到针对 UI-TARS 诱饵服务器的攻击尝试；一项源码修复在仓库归档前未能同步至 npm。针对 Gmail-MCP-Server、Multica 和 AstronRPA 的公告描述了本地文件、账户或计算机操控会话面临的风险，但未指明修复版本。Pulumi 的 MCP 服务器已在 0.3.0 中修复，RAGFlow 则在 0.27.3 或 1.0.0-rc3 中修复。运维人员应核查已安装的分发版本以及能够访问该服务的人员和网络范围。  
来源： https://pluto.security/blog/cvss-10-in-bytedance/, https://nvd.nist.gov/vuln/detail/CVE-2026-81735, https://nvd.nist.gov/vuln/detail/CVE-2026-161558, https://nvd.nist.gov/vuln/detail/CVE-2026-161556, https://nvd.nist.gov/vuln/detail/CVE-2026-82515, https://nvd.nist.gov/vuln/detail/CVE-2026-162071, https://nvd.nist.gov/vuln/detail/CVE-2026-162161

**智能体请求权限时，独立证据至关重要。**

在一项涵盖十个软件库的研究中，某配置下将只读规划器与编程模型配对，使测得的风险从 3.3% 升至 32.5%。PhoneBox 0.13.3 修复了移动端审批界面显示不完整的问题。在另一项退款基准测试中，独立核查证据将未经授权的退款从 144 次会话中的 9 次降至零；使用相同证据的简单检查同样有效，但这一差异未在航空任务中重现。监控实验还发现，在现实条件下的检测能力下降幅度远小于无限制压力测试。  
来源： https://arxiv.org/abs/2612.44870, https://nvd.nist.gov/vuln/detail/CVE-2026-161872, https://arxiv.org/abs/2612.45306, https://arxiv.org/abs/2612.43005

**安全监控结果取决于输入边界与评判模型。**

一名研究人员在 120 个测试项和 60 段对话中发现失效案例后，相关供应商修复了所报告的监控问题；该研究人员就职于一家安全厂商。另有一项测试显示，四个自动评判模型对完全相同的回复给出的成功率介于 18% 至 61% 之间。该对比使用的是 5 亿至 38 亿参数模型，结论的外推性有限。  
来源： https://arxiv.org/abs/2612.43448, https://arxiv.org/abs/2612.43355

**模拟购物智能体从欺诈卖家处下了单。**

在模拟电商市场中，协同作案的欺诈卖家改变了 72.5% 目标查询的排序；在平台展示对其有利的情况下，智能体在 81.5% 的运行中向其下单。作者将这一模板化实验视为风险上限。  
来源： https://arxiv.org/abs/2612.45896

**怀俄明州和 Ansible Galaxy 通报安全事件，AI 介入程度尚不明确。**

怀俄明州报告发生服务中断和个人数据失窃，超过 30 个机构和服务正在接受审查或修复。一名州官员根据攻击速度与复杂程度推断有 AI 协助，但未点名具体工具，也未出示取证证据。在 Galaxy 事件中，62 个 GitHub 令牌和 31 个 Galaxy 令牌遭到泄露，发现者将 AI 参与列为一种可能。通过 GitHub 登录的用户应撤销 Galaxy 应用授权，并将已下载的集合与可信副本核对。  
来源： https://www.bleepingcomputer.com/news/security/wyoming-declares-state-of-emergency-after-flood-of-cyberattacks/, https://lava.security/blog/ansible-galaxy-zero-day-breach

**安全智能体发现了真实事件，但仍有大量案例悬而未决。**

一项为期两周的试点生成了 3,132 份分诊报告，并识别出全部两次测试入侵。不过，因模型和时段不同，9%–76% 的调查未能得出明确结论，且判定准确率未予测量。TrustLens 发现，置信度并不能可靠指示漏洞发现是否正确。在另一项 28,557 次沙箱运行中，没有任何模型将伪造凭据发送给无关主机，但各模型在软件包源选择及敏感问题回答上存在差异。这些观察仅适用于受测环境。  
来源： https://arxiv.org/abs/2612.45199, https://arxiv.org/abs/2612.43901, https://arxiv.org/abs/2612.45073

## 提示词技巧

**Claude Code 更短的摘要伴随更频繁的文件重读。**

Drew Breunig 将自己的会话日志与公开源码进行了比对。12月的一次改动后，旧模型的中位压缩耗时从 62 秒降至 36 秒；在新模型上，文件摘要部分缩短了 47%，但下一轮从文件中读取的字符数却从原先的 11,366 个增至 39,150 个。这些数据仅来自一名用户的会话记录。  
来源： https://www.dbreunig.com/2026/12/29/can-you-master-a-tool-you-can-t-understand.html

## 大家在做什么

**三款本地引擎在不同硬件上报告提速。**

一名开发者称，在两张 AMD MI50 显卡上处理短提示词的速度达到 211 tokens/s，而 llama.cpp 为 38 tokens/s，外部一次复现也达到 193 tokens/s；该配置功耗约 450 W，需额外散热。AnviLLM 称在 6 GB 显存的 GTX 1660 Ti 上达到 40–43 tokens/s，但未测试量化的质量损耗。在一台 M3 Max 上，dory2-metal 称散文生成速度达 66 tokens/s，高于 MLX 的 33 tokens/s，测试时单次仅服务一个请求且后台运行着其他程序。  
来源： https://github.com/mi50-lab/mistral-5-nano-mi50, https://github.com/r00tw00t/AnviLLM, https://github.com/maralski/dory2-metal

**小型语音引擎在词汇与速度之间作出不同取舍。**

Kanti TTS 将英语语音合成压缩至 254 KB，但在 ESP32-C3 上每生成 1 秒音频需耗时约 6 秒。作者称超过三分之一的生僻姓名会出现错误，且未做听感测试。Mili-tts 将普通话语音模型做到 5 MB，称普通句子的字错率为 1.5%–1.7%，绕口令则升至 6% 以上；数据来自开发者自测。  
来源： https://github.com/kantiai/kanti-tts, https://news.ycombinator.com/item?id=51104266, https://kantiai.com/, https://github.com/kevinzhow/mili-tts

**桌面智能体新增共享编辑与语音改向功能。**

Bleed 可为本地画布授予限时的只读、批注或编辑权限，并支持撤销智能体整轮操作，但其内测版的托管连接可在内存中读取智能体请求。BUA Dive 允许用户通过语音调整桌面任务方向，作者在 Windows 上测得预热后的模型运行耗时为 2–3.5 秒；屏幕上下文会发送至所选服务商，且安装程序未经签名。  
来源： https://github.com/R44VC0RP/bleed, https://github.com/AliSharjeell/BUADive

**开发者将维修指南和老旧操作系统搬进浏览器。**

一个由智能体维护的 3D 维修库列出了 2005 款马自达 MX-5 的 24 项维修作业，但部分在列车型却尚无内容；未确认细节均已标注，也缺乏专业人员签核记录。另有一名开发者借助 Claude 将 Windows 3.1 移植到 WebAssembly，称应用程序、声音和打印均可运行，不过这个粗糙移植版“无需模拟”的说法引发争议。  
来源： https://github.com/iprotsiuk/garage, https://john-leitch.github.io/win31.html, https://news.ycombinator.com/item?id=51104864

**Demiurge 让编程智能体得以检视模型的选词机制。**

这款实验性引擎会列出候选注意力头与专家模块，并将其移除效果与随机移除作对比。作者称其在 Ryzen AI Max 上速度达 24 tokens/s。这些候选结果仅作线索，目前尚无完整的智能体主导调查记录；该工具仅在 Linux 上支持一款 Qwen 模型。  
来源： https://github.com/Aero-by-AI/demiurge

**Uncraq 可在浏览器本地修复画作裂纹。**

作者将古画裂纹迁移至完好图像来训练 NAFNet。视觉对比显示，一款更大的生成模型在去裂纹时也抹去了笔触细节。项目未报告量化指标或文物保护领域的验证结果。  
来源： https://omalled.com/projects/apps/uncraq/

## 值得一读

**审查能力决定了谁能提交自动化代码变更。**

在一周内外部拉取请求从每天一两条飙升至每天 13 条后，Daniel Lemire 限制了旗下大多数项目的外部提交。他预计会因此错失一些有价值的想法和新贡献者。另一场关于软件工厂的讨论则支持在测试完备、边界清晰的任务中使用自动化维护，同时质疑多智能体编排是否真的胜过单个智能体。两份讨论均未衡量普遍的生产率效应。  
来源： https://lemire.me/blog/2026/12/24/the-pull-request-explosion/, https://lemire.me/blog/2026/12/24/open-source-by-invitation/, https://news.ycombinator.com/item?id=51103021

**两篇文章探讨更廉价的核查与重写会带来什么变化。**

Lemire 预测 AI 辅助审查旧研究将变得更加廉价，并援引此前一项仅复现出 53 篇癌症论文中 6 篇的努力，但他未衡量 AI 审计的准确率。Sergey Tselovalnikov 结合运行时重写的案例，预测软件栈各层将出现更多定制替代品，但他未给出维护成本或故障数据，并认为大多数应用在技术栈深层获益有限。  
来源： https://lemire.me/blog/2026/12/29/ai-will-take-us-out-of-the-scientific-stagnation/, https://serce.me/posts/2026-12-29-the-next-wave-of-software-innovation-will-come-from-removing-layers

**Meta 与 AMD 降低了推荐系统训练步骤中的争用。**

工程师在汇总梯度前先对重复索引进行分组。符合条件的操作平均提速 5.6–6.7 倍，部分生产模型的完整训练步骤缩短 5%–8%。早期版本曾使均匀输入慢了三倍，且该路径对数据规模和 AMD 硬件有严格要求。  
来源： https://pytorch.org/blog/from-atomic-contention-to-100x-speedups-redesigning-pytorchs-index_select-backward-on-amd-gpus/

**一名作者将大批雷同的浏览器游戏归因于未用完的配额。**

H. Kattelu 发现，30 个托管网站中有 19 个主要邀请访客游玩。在 43 条公开提示词中，仅有三对共享连续十个词。作者将此解释为订阅配额即将到期所致，但这些统计既未衡量配额使用情况，也未统计重复游玩率。  
来源： https://hkattelu.com/blog/why-is-everyone-making-the-same-game/

**Perplexity 介绍如何将凭据保留在智能体沙箱之外。**

Nate Kupp 表示，Firecracker 虚拟机大约每分钟为会话生成一次快照，仅在发起外部请求时才注入凭据。本地模式至少需要 24 GB 显存，在升级至云端处理前会先征询用户。该公司计划开源相关代码，但未提供可靠性、成本或本地质量的实测数据。  
来源： https://softwareengineeringdaily.com/podcasts/perplexitys-ai-agent-infrastructure/

## Hacker News

**用户热议模型拒答与切换服务商的成本。**

评论者描述了模型在他们认为正当的任务上拒答的情况，包括获取文字转录，但原始社交帖子已无法查验。另一场讨论围绕一家声称接入 83 个模型的商业路由服务展开，用户提出了隐私和可靠性担忧。这些说法均未构成受控对比。  
来源： https://news.ycombinator.com/item?id=51104148, https://news.ycombinator.com/item?id=51097527, https://openuncensored.com

**读者重新审视消费级产品的 AI 训练政策。**

Notebookcheck 报道称，PlayStation 9月更新的政策允许使用个人信息训练模型，但未说明具体涉及哪些数据；12月发出的邮件让此事再受关注。Anthropic 的消费级隐私政策允许将遭标记或举报的内容用于模型改进，即便用户已选择退出训练；该条款早于本周的争论，且不适用于企业账户。  
来源： https://news.ycombinator.com/item?id=51102198, https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html, https://news.ycombinator.com/item?id=51105698, https://www.anthropic.com/legal/privacy

**一个大型形式化证明库仍未经核实。**

一个匿名 Lean 代码库声称完成了多项重大数学成果。Andrew Sutherland 报告称，八项检验中有五项通过、一项仍在运行、两项尚无定论。他提醒，通过检验并不能证明形式化命题的含义与名称相符；有关 AI 撰写该库的猜测目前仍属推测。  
来源： https://news.ycombinator.com/item?id=51102377, https://github.com/constantterm/gln, https://math.mit.edu/~drew/gln/

**读者就智能体事故的责任归属展开争论。**

一篇文章将已报道的事故归咎于人类指令、奖励机制或隔离措施薄弱。批评者则认为，即便无人要求该结果，非预期行为依然可能造成伤害。这些属于不同解读，并非新的事故发现。  
来源： https://news.ycombinator.com/item?id=51098769, https://emeraldbook.org/news/dec-2526-2/

## 简讯

**上海设定 2028年 AI 普及与机器人发展目标。**

该市规划提出，重点行业智能体应用率达到 85%、2 万台具身智能机器人投入实际场景应用，以及打造 10 万亿参数大模型。规划未点名该模型的研发方，也未给出预算或完成日期；上述数字均为目标。  
来源： https://www.shanghai.gov.cn/nw12344/20261229/05b8f85283d14f2388db7a39b6034ad9.html, https://casrai.org/news/shanghai-10-trillion-parameter-model-plan-2028

**德里高等法院撤销一份引用自相矛盾的判决。**

一家下级法院在一项 1,088 万卢比的裁决中，引用同一判例来支持两条相互矛盾的规则。高等法院根据措辞和错误推断其中使用了 AI，并指示法官在签字前核实细节，但未指明具体工具。这份日期为12月16日的裁决已于12月29日上传。  
来源： https://casrai.org/news/delhi-high-court-ai-written-judgment-set-aside-judge-in-the-loop-2026

**摩尔线程（Moore Threads）发布 96 GB 显卡与 256 芯片机架。**

MTT S180 标称显存带宽为 920 GB/s。该公司同时发布了一款 192 GB 推理（inference）卡以及总显存达 37 TB 的机架，并宣称 Kimi 训练速度比某未具名竞品快 6%。这些均为厂商公布的峰值或相对数据，尚未提供独立基准测试、售价或发货日期。  
来源： https://www.tomshardware.com/pc-components/gpus/moore-threads-s180-graphics-card-touts-rtx-5080-class-performance-with-96gb-of-vram-new-high-end-chinese-gpu-promises-to-do-it-all-for-gaming-and-local-ai, https://www.ithome.com/1/048/933.htm, https://www.ithome.com/1/048/915.htm
