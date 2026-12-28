+++
title = "AI 每日简报：2026年12月12日"
slug = "ai-daily-digest-for-12-december-2026"
description = "在申请供电的得克萨斯州数据中心中，有三分之二表示尚无客户。OpenAI 发布了 GPT-6.3 Astra，谷歌（Google）则为 Gemini 4 提示词缓存写入设定了新价格。"
tags = ["business", "models", "agents", "research"]
date = 2026-12-12T04:06:48+01:00
draft = false
+++

## 要闻

**申请并网供电的 429 座得克萨斯州数据中心中，286 座表示尚无客户**

得克萨斯州电网运营商 ERCOT 询问了开发商，其规划算力中有多少已落实买家。表示尚无客户的 286 座设施占该群体申请用电总需求的 61%。另有 104 座表示全部算力已有客户，39 座表示部分算力已有客户。

对电网规划者而言，设施的并网申请与购买其算力输出的承诺回答的是不同问题。ERCOT 依赖的是开发商自行填报的答复。另一项独立审计批准了 344 个项目继续推进，但并未向此前已研究过的这批项目询问客户情况。两份报告对拟建需求最终能落地多少给出了不同视角。

来源： https://www.ercot.com/files/docs/2026/12/10/ERCOT-Data-Center-State-and-Community-Impact-Report-2026-.pdf, https://www.ercot.com/files/docs/2026/12/10/Batch_Zero_Verification_and_Audit_Report_2026-12-10-.pdf

**OpenAI 将 Astra 套餐内额度增至三倍，基础 API 价格不变**

GPT-6.3 Astra 于 12月11日上线 ChatGPT、Codex 和 API。Plus、Pro 和 Business 订阅用户获得的套餐内用量是前代模型的三倍。标准 API 价格起价为每百万输入 token 8 美元、缓存输入 0.40 美元、输出 40 美元。OpenAI 表示，其服务速度提升了 25%。

在 Artificial Analysis Intelligence Index 基准测试中，Astra 在最高推理强度下获得 64 分，比 Claude Fable 5.2 低 1 分。该评测机构测算，Astra 每项任务成本为 6.13 美元，而 Claude 为 26.54 美元；其中缓存输入占 Astra 账单的 4.28 美元。该机构还在其知识测试中测得更多幻觉现象。OpenAI 维持了对该模型的“严重”（Critical）网络安全评级，并报告其在将操作限制在用户请求范围内方面出现退步。

来源： https://openai.com/index/introducing-gpt-6-3-astra/, https://deploymentsafety.openai.com/gpt-6-3-astra, https://developers.openai.com/api/docs/changelog, https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence, https://openai.com/index/introducing-gpt-6-3-astra, https://news.ycombinator.com/item?id=50857431, https://news.ycombinator.com/item?id=50859326, https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/, https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/

**谷歌对 Gemini 4 缓存写入加收 25% 溢价**

自 2027年1月12日起，将 token 写入 Gemini 4 提示词缓存的费用将是所属服务层级基础输入价格的 1.25 倍。作为回报，谷歌（Google）默认将缓存条目保留至少 5 分钟。读取已缓存 token 的费用为基础价格的 5%。谷歌同时提供退出选项。

最终账单取决于应用是否会再次读取相同内容。重复使用的系统提示词可在后续请求中享受读取折扣；只写入一次且不再复用的提示词则会承担溢价而无法获得节省。一名 Hacker News 评论者按自身历史流量计算，费用将上涨 9%。这一估算仅适用于单一工作负载。

来源： https://aistudio.google.com/docs/changelog, https://news.ycombinator.com/item?id=50858149

**Thinking Machines 发布 Inkling 2 Mini 基础权重**

这一采用 Apache 2.0 许可的检查点（checkpoint）支持图像和文本输入，并输出文本。模型总参数量约 264 亿，每个 token 激活 54 亿参数。研究人员可利用这一阶段的模型研究后续训练的影响，或微调自己的版本。

其架构改变了参数量的解读方式。24 层中有 12 层会运行三次，因此每个 token 实际经过 48 次层计算。约 20 GB 的下载文件采用混合数值精度。模型卡建议至少配备 32 GB 显存，且未提供该基础检查点的基准测试结果。

来源： https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base

**Trio 称进程内可承载 128 路实时通话，经服务器路径为 64 路**

语音模型必须在播放截止时间前交付每一段音频。Trio 将所有活跃对话的各个阶段统一调度，并在其间共享 GPU 显存。其开发者在单张 H100 上测得，128 路并发全双工通话的中位延迟为 46 毫秒，该测试中未出现超时帧。

经过实际服务器的路径会产生影响。在同一张显卡上，该团队报告经服务器路径可支持 64 路通话，延迟约 43 毫秒；若为任意时长通话，则约为 50 路。另一项 H200 对比测试采用了 150 毫秒的截止时间。上述数据均来自开发者的研究预览版测试。

来源： https://github.com/triody-ai/trio

**即便掌握相同线索，四个智能体协作也能取得提升**

Ben Burtenshaw 和 Kashif Rasul 对比了每题共享 64 或 128 个 token 生成预算的智能体（agent）团队。四份独立答案可以直接投票，也可以先让智能体将内容写入共享信息板。他们使用一个量化版 Qwen3-4B 模型和 60 道留出测试题，同时保持总 token 预算固定。

当线索分散在不同智能体手中时，共享信息板帮助团队比单纯投票多解出 10 道题。即便线索完全相同，使用信息板的小组也解出 29 题，而投票组为 18 题；隐藏信息板后得分降至 17 题。该结果在这一小型基准测试上分离出了协作收益，但更大规模的模型或不同任务能否获得同等提升仍有待检验。

来源： https://huggingface.co/blog/training-swarms-part-2

## 新模型与发布

**Dexter-1 利用屏幕视频引导鼠标指针**

Steelman Labs 推出的该模型拥有 8 亿参数，约每 133 毫秒预测一次目标位置和操作手势。开发者在评测中将其与更大的规划模型配合使用，因此评测分数反映的是组合系统的表现。

来源： https://huggingface.co/SteelmanLabs/Dexter-1-0.8B

**Cohere 与 Kakao 分别发布不同用途的小模型**

Cohere 的 4 亿参数模型可为 North Mini Code 每次起草 7 个 token，但其模型卡未公布加速比。Kakao 的模型支持语音、图像和文本输入，并支持韩语与英语之间的流式翻译，其语言组件拥有 12.9 亿参数。

来源： https://huggingface.co/CohereLabs/North-Mini-Code-1.0-dspark, https://huggingface.co/kakaocorp/kanana-2-o-1.3b

**ACE Music 面向本地立体声音频生成**

模型卡显示，该模型可生成最长 10 分钟、采样率 48 kHz 的音轨，支持 30 种语言的人声。运行需约 13 GB 磁盘空间及至少 8 GB 显存。开发者称，在 RTX 5090 上首段音频生成耗时为 4.4 秒。

来源： https://huggingface.co/ACE-Music/ACE-Music-V1-Flash

**Claude Code 加强自身安装保护，Codex 更换默认模型**

Claude Code 2.1.346 在 macOS 和 Linux 沙箱中将自身程序设为只读，需要更新该软件包的项目必须在沙箱外执行。Codex 0.177.3 将其内置目录中的默认模型更改为 GPT-6.3 Astra。

来源： https://github.com/anthropics/claude-code/releases, https://github.com/openai/codex/releases

## 研究

**蒸馏实验检验学生模型从模型输出中学到了什么**

一篇预印本发现，自蒸馏后推理（reasoning）过程变短在某些任务上可能伴随准确率下降。另一项针对 Qwen3.5-9B 的研究显示，97% 的重新生成训练样本中出现了 Markdown 格式，而原始样本中完全没有，这使有关能力提升的说法变得复杂。LessWrong 上的一项小型实验则测试书面规范能否从教师模型迁移到学生模型。

来源： https://arxiv.org/abs/2612.17319, https://arxiv.org/abs/2612.10488, https://www.lesswrong.com/posts/FxBqLa9b3Kq2N5zM6/can-models-align-themselves

**两篇论文测试评测器有多容易被误导**

D² 论文作者提出，将候选证明交给较弱的模型并检验其能否复现。Probe Hygiene 则发现，针对相同的内部激活值，不同的评测选择可能得出相反结论，而其配对对照实验大幅降低了模型在人为植入捷径上的表现。

来源： https://arxiv.org/abs/2612.15466, https://arxiv.org/abs/2612.16903

**视觉测试可能反而奖励忽略图像的模型**

在六个模型家族中，规模更大的系统在三项反事实基准测试中的两项上更严重依赖语言先验预期。另一项不看视频帧的预测器在九项视频测试的中位数上达到了已公开最高分的 79%。还有研究发现，压缩伪影可能暴露视频片段是否在倒放。

来源： https://arxiv.org/abs/2612.12852, https://arxiv.org/abs/2612.11940, https://arxiv.org/abs/2612.17284

**简短笔记更善于保留答案而非保留修正**

在 200 道合成题中，借助 32 个字符的笔记，召回率达到 98%，但当前提改变时，修正率从 91% 降至 57%。在对照比较中，将规则与带标签输入一同存储可改善修正效果。另一项研究发现，即便信息源撤回，缓存答案仍会存留；在更换记忆写入器后，43 个案例中有 10 至 36 个保留了原答案。

来源： https://arxiv.org/abs/2612.16362, https://arxiv.org/abs/2612.12564

**在首次出现重复答案时停止可降低采样成本**

在 15 项基准测试和 8 个模型上，该方法平均生成 2.64 个答案后即停止，以约 4% 的成本收回了多数投票 79.5% 的收益。当模型本身回答已较为一致时，成本节省最为明显。

来源： https://arxiv.org/abs/2612.08857

**研究基准测试检验智能体能否完成一系列连续实验**

Mini-Frontier-Lab 在八 GPU 系统上串联起 29 项任务，使前一步的失误会传导至后续工作。在 OpticsLab 中，专家流程解决了 92%–100% 的模拟任务，而 18 个模型中表现最好的在严格校准条件下仅通过约一半。该模拟器基于单次实测数据进行校准。

来源： https://arxiv.org/abs/2612.17333, https://arxiv.org/abs/2612.13082

**编程模型外围软件的改动可改变单次会话账单**

在 504 次会话中，puq code 开发者称，对其软件的改进使 12 轮会话成本在使用 Claude Opus 5.5 时下降 51%，使用较小模型时下降 28%。部分在单一任务上显现的节省在完整会话中消失。该团队同时构建了这一智能体及其对比基准测试。

来源： https://arxiv.org/abs/2612.11850

**智能体会将旧习惯带入变化中的任务**

在 20 个模型参与奖励机制不断变化的博弈测试中，过时的上下文甚至会拖累表现强劲的模型。另一项自我博弈研究发现，保留先前学到的原则使 Qwen 模型的得分提高了 4.61 分，但该测试仅覆盖 Qwen 和 Gemma。

来源： https://arxiv.org/abs/2612.16519, https://arxiv.org/abs/2612.14114

**FM-Pochi-32B 在六道奥数题中拿到 21 分（满分 42 分）**

一名人类专家对该模型在 2026 年国际数学奥林匹克竞赛（IMO）试题上的解答进行评分，其成绩高于 16 分的铜牌线。该模型的权重、数据和训练检查点均在赛前公开。该结果基于单一评分者和六道试题。

来源： https://arxiv.org/abs/2612.17241

**研究人员从双向检验模型激活值的可解释性**

一项研究通过将两句话写回内部表征，改变了小模型的拒答行为。Anthropic 另行报告称，读取多个网络层改进了其在一组新 Qwen3-8B 测试中大多数项目的解释效果。该实验室称这些结果仍属阶段性进展。

来源： https://arxiv.org/abs/2612.08720, https://transformer-circuits.pub/2026/december-update/index.html

**评测研究从不同角度考察论证、偏见与不确定性**

在 27 个模型中的 26 个上，一种相关性指标区分合理与不合理论证的效果优于条件概率。RAIL 研究了智能体群体如何改变底层模型的偏见。TrajECT 则在六个问答数据集上追踪小模型生成答案过程中的不确定性。

来源： https://arxiv.org/abs/2612.12407, https://arxiv.org/abs/2612.10404, https://arxiv.org/abs/2612.16213

## 经济与就业

**员工反映核查智能体工作往往比亲自动手更费力**

安永（EY）针对 70 多个国家 21,500 名员工的调查显示，58% 的受访者报告存在这一问题，35% 表示雇主已重新设计工作流程。安永同时销售相关咨询服务。谷歌工程师 Bryan Bonnet 另行结合个人经验，就在监督任务间切换带来的精力消耗提出了假设。

来源： https://www.theregister.com/ai-and-ml/2026/12/09/most-workers-say-babysitting-ai-agents-is-more-hassle-than-just-doing-the-job/5315621, https://research.google/pubs/why-agentic-coding-feels-more-draining-than-manual-coding/

**Anthropic 公开招聘的生命科学岗位从 4 个增至 25 个**

Epoch AI 统计了 3月至 12月3日间的招聘启事。在招岗位能反映公司的招聘方向，但无法证明实际录用人数。

来源： https://epoch.ai/data-insights/anthropic-life-sciences-hiring

**GitHub 调整 Copilot 用量报告统计口径**

自 12月10日起，每次代码审查计为一次会话，且不再计入云端智能体活动；缺少可用会话标识符的请求将从会话计数中剔除。GitHub 表示，计费和 token 总量保持不变。滚动 28 天报告将暂时混用新旧两种口径。

来源： https://blog.github.com/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/

**服务器营收近乎翻番，出货量增长 30.7%**

The Register 援引 IDC 数据称，第三季度服务器销售额达 2,276 亿美元，同比增长 97.3%，其中 GPU 加速系统占 1,304 亿美元。单台服务器平均营收上涨约 51%，因此仅靠出货量增长不足以解释销售额增幅。

来源： https://www.theregister.com/systems/2026/12/11/server-industry-revenue-nearly-doubles-as-ai-sucks-the-life-out-of-everything-else/5316095

**密码学研究者呼吁 AI 实验室重新开放研究访问权限**

100 多名联署者指出，对先进模型的访问限制同样阻碍了防御性学术研究。该声明呼吁 OpenAI 和 Anthropic 重新考虑访问政策，阐述了研究人员要求改变现状的理由。

来源： https://www.theregister.com/ai-and-ml/2026/12/11/crypto-wizards-beg-openai-and-anthropic-for-access-to-latest-super-models/5316228, https://cryptography-letter.ai/

## 提示词技巧

**OpenAI 发布长时推理运行使用指南。** GPT-6.3 Astra 指南介绍了一种测试版模式，可围绕单个问题持续运行最长 24 小时。OpenAI 称该模式在其内部高难度数学测试集上取得提升，而 Artificial Analysis 则发现它在限时任务上成本更高。来源： https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra, https://developers.openai.com/api/docs/guides/persistent-reasoning

## 大家在做什么

**两个本地模型项目探索新的信息表征方式**

Pioupiou JEPA 尝试用约 20 亿参数的模型预测表征。奥地利 DASLab 发布了用于本地推理（inference）的 Qwen4-35B-A3B 非均匀量化版本。

来源： https://huggingface.co/Ricuicui/pioupiou-jepa-1.8, https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

**三个项目聚焦编程智能体交互界面**

OpenCola 旨在让速度较慢的本地模型保持响应流畅；Charm 发布了终端智能体 Crush 1.0 版；Verre 则为 22 个智能体提供统一桌面窗口，其开发者称空闲内存占用约 40 MB。

来源： https://github.com/francescobianco/opencola, https://github.com/charmbracelet/crush/releases/tag/v1.0.0, https://github.com/EveningStudy/verre

**Open WebUI 和 ComfyUI 新增团队协作与图像功能**

Open WebUI 0.14.0 支持团队共享文件夹、模型和知识库。ComfyUI 0.48.0 新增 Ideogram 4.6 支持，并面向英伟达（NVIDIA）和 AMD 加入了稀疏注意力节点，但发布说明未提供该改动的速度实测数据。

来源： https://github.com/open-webui/open-webui/releases/tag/v0.14.0, https://github.com/comfyanonymous/ComfyUI/releases/tag/v0.48.0

**两个记忆系统分别留存不同类型的证据**

AmpUp Memory 从成功的智能体运行记录中提炼建议，并在后续运行前返回一项相关技能。Engram 则在由 Git 追踪的 Markdown 知识图谱中，将原始材料与经过审查的论断分开存储。

来源： https://github.com/A79-ai/ampup-memory, https://github.com/kasimlohar/engram

**Pandra 将智能体指令与依赖项打包管理。** 单个配置文件即可定义智能体、工具和钩子（hook），锁文件则记录依赖项，使同一项目可通过 Claude Code 或 Codex 等现有编程工具运行。来源： https://github.com/pandra-io/pandra/

**语音智能体更易识别口头说出的情绪标签而非语气。** Cekura 报告称，当来电者直接说出情绪名称时识别率为 100%，而仅通过语气传达时识别率仅为 2%。该公司与 23 名付费演员合作，在 280 通美式英语通话中测试了 7 个智能体，但未公布单个模型的得分或评分者间的一致性。来源： https://news.ycombinator.com/item?id=50840628

**Sublock 在推理（inference）阶段调整模型行为。** 该工具包在不改动模型权重的情况下修改内部激活值。作者称，在事实编辑模式下最多可同时进行 2,500 处编辑。该数据来自项目自身测试。来源： https://github.com/ramongougis/sublock

**一项 Java 基准测试单独衡量框架开销。** 通过脚本化服务器替代模型 API，Helios 报告其自有框架每分钟可处理 107,434 次会话，LangChain4j 为 103,924 次。测试持续 10 分钟、采用 50 个并发会话，且不含模型推理时间。来源： https://github.com/standardapplied/helios-benchmark

## 值得一读

**研究人员探寻决定事实性答案的网络层。** Fields Institute AI Safety 在 12 个拥有 32 至 94 层的开放权重模型上测试了注意力干预。实验采用事实补全提示词，考察问题主语从哪一层开始影响最终答案。来源： https://www.lesswrong.com/posts/jorjAyedpfN4fgBLM/decision-layers-in-llms

**Nathan Lambert 就开启机器学习职业生涯提出建议。** 在其 NeurIPS 研讨会演讲的文字稿中，Lambert 主张公开发表可供他人检视的成果，并解释了为何资深研究者的职业建议往往更适合提出建议者本人而非新人。来源： https://www.interconnects.ai/p/advice-for-new-people-in-ml

**一期播客探讨视频生成中的注意力计算成本。** 高通（Qualcomm）研究员 Mohsen Ghafoorian 在 TWIML 节目中表示，Wan 14B 超过 86% 的计算量来自自注意力机制。他介绍了团队如何结合多种注意力方法并缩减模型以适配更小规模硬件。来源： https://twimlai.com/podcast/twimlai/hidden-attention-tax-ai-video-generation

## Hacker News

**读者热议拟议《TRACE 法案》对开放模型的影响**

一位评论者认为，注册要求可能波及分发特定模型及其衍生版本的平台。读者对执法方式存在分歧。一份匿名档案也引发了对来源可靠性的质疑。该法案的适用范围仍有待立法解释。

来源： https://news.ycombinator.com/item?id=50852005, https://news.ycombinator.com/item?id=50847856, https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants, https://news.ycombinator.com/item?id=50850418, https://openface.co/

**语言学者剖析被归为 Claude 内部推理的语言。** 作者在文本中识别出与现有语言相似的词汇，并在讨论中给出译文。但仅凭一段可破译的文字，无法确定模型生成它的原因。来源： https://news.ycombinator.com/item?id=50847550

**一则 Kindle 拒答爆料引发用户控制权讨论。** 一名发帖者称，Claude Code 中止了一项涉及已购电子书的任务。评论者对类似请求给出了相互矛盾的经历。该讨论提供的是零散个案，而非系统性的拒答测试。来源： https://news.ycombinator.com/item?id=50855390

**开发者讨论谁应为编程智能体买单**

Earendil 的 Radius 服务引发了关于 Pi 开发团队如何筹措资金的疑问。在另一场讨论中，用户介绍了通过雇主账户路由智能体请求，以便将公司数据与费用纳入同一合同管理。

来源： https://news.ycombinator.com/item?id=50853931, https://news.ycombinator.com/item?id=50856699, https://earendil.com/posts/radius/, https://github.com/charmbracelet/crush/releases/tag/v1.0.0, https://news.ycombinator.com/item?id=50848919

**读者质疑 Waymo 保险数据背后的对比方法。** 讨论引用的瑞士再保险（Swiss Re）数据显示，与同一邮编区域内的人类驾驶者相比，Waymo 的财产损失理赔低 93.7%，人身伤害理赔低 95.2%。读者质疑，仅按地理区域划分能否充分反映不同路线与驾驶条件的差异。来源： https://news.ycombinator.com/item?id=50857341, https://www.swissre.com/reinsurance/insights/waymo-safety.html

## YouTube

**斯坦福大学（Stanford University）CS230 课程讲解如何将模型转化为可用产品。** Kian Katanforoosh 在第八讲中涵盖提示词链、检索与智能体。公开的课程简介说明了工程师可在系统的哪些环节对不同阶段分别进行评测。来源： https://www.youtube.com/watch?v=4nqAwz7TXtE

**两场访谈探讨 AI 业务仍欠缺什么**

Tacit Labs 负责人 Nicole Fitzgerald 在 a16z 节目中指出，科研工作需要更完善的实验记录。Benedict Evans 和 Steven Sinofsky 则讨论了偶尔使用与高频使用 AI 之间的差距。两场访谈均呈现了受访者的个人判断。

来源： https://www.youtube.com/watch?v=MlasZDbo5YQ, https://www.youtube.com/watch?v=RN0RgOeBXNE

**彭博与《经济学人》聚焦芯片与问责议题**

彭博（Bloomberg）旗下 Bloomberg Originals 报道了中国在出口限制下研发先进芯片的努力。《经济学人》（The Economist）则向 Anduril 负责人 Brian Schimpf 提问，涉及自主武器的决策应由谁承担责任。

来源： https://www.youtube.com/watch?v=rXipBpQDQBM, https://www.youtube.com/watch?v=SWKQIBD2AQc

**德语节目探讨 AI 风险与本地语音听写工具**

ARTE 纪录片对比了杰弗里·辛顿（Geoffrey Hinton）、约书亚·本吉奥（Yoshua Bengio）和杨立昆（Yann LeCun）的观点。Heise 旗下 c’t 3003 测试了包括 Handy 和 OpenWhispr 在内的本地听写工具。以上摘要依据节目简介整理。

来源： https://www.youtube.com/watch?v=v5h4Jp_IzbQ, https://www.youtube.com/watch?v=Nh_Onwb4ONk

**捷克与斯洛伐克节目讨论人们如何使用 AI**

在 AI v kostce 节目中，Tom Krcha 演示了一款面向智能体的可视化工作区。在 Aktuality.sk 节目中，科普工作者 Samo Kováčik 探讨了信息过载以及人们如何判断该相信哪些说法。

来源： https://www.youtube.com/watch?v=ntJKNIPlPhE, https://www.youtube.com/watch?v=M9keLpz0NNw

## 简讯

**Mozilla 称在约三周内发现 146 个 Firefox 漏洞**

该项目在一次 AI 辅助审查中识别出 17 个高危问题。工程师核验了相关发现，并在补丁合并前由另一名工程师复审。上述结果由 Mozilla 及其模型提供商公布。

来源： https://openai.com/business/customer-stories/mozilla-firefox-security

**GitHub 修正 5月安全事件的影响范围。** GitHub 表示，该事件波及约 4,300 个内部代码仓库，其中包括一把用于签署 Enterprise Server 更新的密钥。GitHub 已于 5月26日更换该密钥。被复制的记录包含部分客户联系人信息，GitHub 称托管在客户组织中的代码仓库未受影响。来源： https://blog.github.com/security/update-on-the-may-2026-github-security-incident/

**欧洲监管机构关注软件修复与医疗器械更新**

欧盟委员会宣布设立一项 1,500 万欧元的竞赛，用于推动 AI 辅助漏洞修复。英国药品和健康产品管理局（MHRA）另行启动公众咨询，拟允许医疗器械制造商在认证阶段预先商定未来软件变更的范围。该指南目前为草案。

来源： https://digital-strategy.ec.europa.eu/en/news/commission-launches-challenge-ai-powered-cybersecurity, https://www.gov.uk/government/news/mhra-seeks-views-on-software-and-ai-medical-devices-improvements

**IEEE 批准 1.6 太比特以太网标准。** 该标准包含 8 条通道，每条通道速率为每秒 200 吉比特。多家厂商已推出兼容组件。仅凭标准获批本身，无法衡量实际部署情况或互操作性。来源： https://www.theregister.com/networks/2026/12/11/newly-approved-p8023dj-standard-spins-ethernet-to-16-terabits-per-second/5316002

**亚利桑那州一座数据中心许可在未附带额外条件下获批。** 404 Media 报道称，科奇斯县（Cochise County）委员在历时 9 小时、包含约 4 小时公众评议的会议后，未能加入拟议的附加条件。该报道补充了 12月11日所报道审批决定的细节。来源： https://www.404media.co/arizona-county-approved-elon-musks-50-billion-data-center-after-9-hour-meeting/

## 后续关注

谷歌针对 Gemini 4 的新缓存条款将于 2027年1月12日生效。
