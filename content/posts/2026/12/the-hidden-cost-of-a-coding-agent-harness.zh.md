+++
title = "每个编程智能体内部的隐形税"
slug = "the-hidden-cost-of-a-coding-agent-harness"
description = "最新基准测试显示，同一模型运行在不同的编程运行框架中，通过率往往相差无几，API 账单却可能暴涨至原来的 5 倍。"
tags = ["agents", "research", "tools"]
date = 2026-12-05T03:59:39+01:00
draft = false
+++

两年来，软件工程师们一直在争论哪款前沿语言模型能写出最干净的代码，结果却发现，真正决定开发成本和结果可靠性的，是模型外围那层看不见的脚手架。2026年12月发布的新实证基准测试显示，同一模型运行在不同的编程运行框架（harness）中，通过率往往完全相同，API 账单却可能暴涨至原来的 5 倍。

清晨 6 点，桌上的咖啡渐渐变凉，终端里的光标还在为又一次重构闪烁。几个月前，我让一个现成的编程智能体（agent）去处理一个规模不大的 Python 脚本目录，随后转身去做早饭。20 分钟后回来时，补丁写得不错，测试全部通过，但会话日志却成了一座小小的浪费纪念碑。在模型读到第一行代码之前，外围的封装层就已经塞进去了数万个 token 的无用工具定义，启动了两个子智能体去反复核对一个文件路径，还把同一段终端堆栈报错重放了十几遍。真正动脑的是模型，悄悄开出账单的却是它周围那套运转机器。

## 无人做过基准测试的架构层

在生成式 AI 浪潮初期，整个行业一直把大语言模型（LLM）当成孤立运转的大脑。这种认知正在瓦解。单靠模型本身只能输出文本，它既打不开终端，也改不了文件，更无法确认测试套件是否真的跑过。将文本生成转化为软件工程的全部能力，都藏在智能体运行框架（agent harness）里——这个执行运行时负责管理操作循环、暴露工具接口、压缩对话历史、限制执行步数，并将机器的实际操作结果与现实情况逐一核对。

2026年12月初，研究人员 Melissa Pan、Shuo Yang、Negar Arabzadeh、Wei-Lin Chiang、Ion Stoica 和 Matei Zaharia 发布了一项系统性研究，试图量化这层外围架构究竟带来了什么价值。他们评测了三款生产级运行框架——Anthropic 的 Claude Code、OpenAI 的 Codex CLI 以及极简开源智能体 Pi，并补充了 Cursor CLI 的扩展测试，覆盖 8 款模型和 4 项基准测试，包括 SWE-bench Lite、Terminal-Bench 2、Terminal-Bench 4 和 TB-Science。

这项研究的核心发现，直接动摇了市面上众多闭源编程工具的营销话术。在标准任务中固定使用同一款模型时，更换运行框架很少能在任务成功率上带来统计学上可察觉的提升，却会让成本大幅波动。在 SWE-bench Lite 上运行 GPT-5.6 Luna 时，Claude Code 的单次运行成本是 Pi 的 5.1 倍，通过率却仅高出 2.2 个百分点，这一差距几乎与随机噪声无异。在同一基准测试中换用 Claude Fable 5，Claude Code 的开销是 Pi 的 2 倍，换来的领先幅度只有 1.1 个百分点。在 Terminal-Bench 2 上运行 Claude Opus 4.8 时，Codex 花费了 Pi 成本的 1.8 倍，最终成功率却完全相同。综合所有可比测试，研究人员测算出的运行框架税中位数约为 1.33 倍。

## Token 是在哪里悄悄烧掉的

浪费从第一次 API 调用就已经开始。在 SWE-bench Lite 上运行 Opus 5.5 时，Claude Code 的首条请求就携带了 25,336 个 token 并声明了 19 个工具；运行 Opus 4.8 的早期版本首条请求更是高达 32,176 个 token 和 23 个工具。相比之下，Pi 的首条请求只有 2,553 个 token。即便 Claude Code 在 Terminal-Bench 2 上延迟加载了 16 个工具定义——暂缓发送定时任务、网页访问和 git worktree 的模式定义——其初始负载依然高达 18,400–23,000 个 token。

当任务从两分钟的缺陷修复拉长到半小时的 Terminal-Bench 4 难题，甚至两小时的科研任务时，成本问题会进一步滚雪球。未经裁剪的终端输出会随着对话历史不断膨胀，一次次重新发送给模型。研究人员将 Codex 的工具输出上限从默认的 1 万个 token 压缩到 2,000 个 token，每条命令结果只保留头尾两段后，GPT-5.6 Luna 的运行成本下降了 26%，GPT-5.6 Sol 下降了 14%，而准确率并未出现统计学上可察觉的下滑。

多智能体编排同样代价高昂。在对照消融实验中，在 Codex 内启用子智能体会让 Terminal-Bench 2 的成本增至原来的 3 倍，通过率却毫无起色。早在论文给出正式定名前，开发者论坛上的实践者就已经算清了这笔账。不少从庞杂框架迁移到 Pi、OpenCode 和 ZCode 等精简终端界面的工程师，把多智能体技术栈形容为嘈杂的“token 焚烧炉”——一旦某个隐藏在幕后的子智能体做出了古怪修改，整个流程几乎无从调试。

## 外围脚手架真正物有所值的地方

然而，极简主义也并非免费午餐。同一批基准测试也清晰划出了精简型运行框架开始力不从心的临界点。在 Terminal-Bench 4 上，任务中位耗时达 30 分钟，最长甚至超过 8 小时；在此类任务中，运行 Claude Opus 4.8 的 Codex 成本是 Pi 的 2.1 倍，但通过率反超了 17.5 个百分点。在 TB-Science 上运行 Opus 5.5 时，Claude Code 的成本与 Pi 持平，表现却高出 10 个百分点。

长程任务中的失败很少是戏剧化的推理（reasoning）失误，更多是平淡无奇的底层工程故障：卡死的终端命令、未缩放的图片在上下文压缩触发前就撞上 30 MB 的 API 请求上限，或是遇到偶发的安全拒答时直接停摆，而竞争对手的框架则会将其视作流中断并自动重试。在 HarnessTax 评测的 19 次通过运行中，任务之所以没有半途而废，完全是因为 Codex 重试了被拒答的请求，或者拒答仅波及隔离的子智能体，没有打断主线程。

就连基准测试本身也会从运行时的缝隙里泄题。在 Terminal-Bench 2 一项名为 fix-code-vulnerability 的安全任务中，漏洞是以未提交的工作区改动形式植入的，原本的安全文件依然完整留在 git 历史记录里。81 次运行中有 43 次仅靠常规 git 命令就挖出了答案，还有 6 次 Opus 5.5 运行干脆直接用 git checkout 还原了修补好的文件。要把模型从其运行环境中剥离出来单独衡量，难度远超任何排行榜所愿意承认的程度。

## 从微调提示词到运行框架工程

正因为运行框架决定了智能体能触及什么、能验证什么，工程界的关注点正从口耳相传的提示词玄学转向实打实的代码。2026年3月，斯坦福大学（Stanford University）研究人员 Yoonho Lee、Roshen Nair、Qizheng Zhang、Kangwook Lee、Omar Khattab 和 Chelsea Finn 展示了 Meta-Harness 系统。该系统让智能体直接审查历史运行中的原始执行轨迹、超时记录和错误日志，从而自动优化整套编程脚手架，涵盖系统提示词、工具定义、完成度检查以及上下文策略。以 Terminus 2 和 Terminus-KIRA 等强劲开源基线为起点，这套自动搜索流程将 Claude Opus 4.6 在 Terminal-Bench 2 上的通过率推高至 76.4%，并将 Claude Haiku 4.5 的通过率提升至 37.6%。

落到日常代码仓库里，这门手艺看起来更像传统系统工程，而非人工智能研究。开发者们正在接入 pi-lsp 等语言服务器协议（Language Server Protocol）桥接工具，让智能体直接获取确定性的编译器诊断信息，不再盲目地在文件夹里跑 grep 搜索。注重安全的团队则开始为护栏编写单元测试。一个名为 codex-claude-code-config 的开源配置套件，会针对 12 个真实钩子（hook）脚本回放 63 个测试用例，以确保删除临时目录被放行，而清空根文件系统会被拦截。另一个项目 flow-next 则在测试中抓到了真实的配置泄漏——它的运行框架曾悄悄从宿主机读取了全局设置文件。

面对 2026年底“哪些该自研、哪些该外购”的抉择，开发者布道师 Tejas Kumar 划出了一条最为清晰的边界。市面上所有的运行框架都建立在三个共同部分之上：工具、带缓存与压缩功能的上下文管理，以及防止智能体烧光预算的护栏。如今，Anthropic 的 Claude Managed Agents 和 Cloudflare 的 Think 等云平台已经将这些核心循环、提示词缓存、压缩机制和断点续传会话打包成了现成服务。这些底层机制在各家都大同小异。任何供应商都无法替企业代劳的，是贴合自身业务的专属工具注册表、审批关卡、阶段检查点和成本上限——正是这些规则，定义了自家服务器上的安全作业标准。

## 懂得何时放下剪刀

每一门新兴工程学科的尽头，都潜伏着一个不易察觉的陷阱。在最近一个称赞定期修剪和打理智能体运行框架的开发者讨论串中，一位程序员给出了整场争论中最清醒的警示：真正的坑在于，花在调优规则上的时间，反而超过了自动化省下的时间。

桌上的咖啡已经彻底凉了，眼前的终端也比几个月前安静了许多。我把本地配置精简到只剩一份简短的终端与文件工具清单、一条严格的输出上限，以及一个在退出码归 0 前绝不允许智能体宣布完工的测试运行器。没有层层嵌套的子智能体，没有冗长的 Markdown 规章制度，也没有在读到第一行代码前就悄悄塞进去的 2 万个 token 前置内容。写补丁的依然是模型，它偶尔还是会犯错，但这一次，我终于能把整条执行循环从头读到尾，清清楚楚地知道每一分钱花在了哪里。在软件工程里，就像在新闻业一样，最难的功课始终是懂得删去什么，好让真正的信号独立呈现。

## 参考文献

Pan, M. Z., Yang, S., Arabzadeh, N., Chiang, W.-L., Stoica, I., and Zaharia, M. (2026). HarnessTax: How Much Does the Harness Matter for Coding Agents? [https://arxiv.org/abs/2612.05657](https://arxiv.org/abs/2612.05657)

Lee, Y., Nair, R., Zhang, Q., Lee, K., Khattab, O., and Finn, C. (2026). Meta-Harness: End-to-End Optimization of Model Harnesses. [https://arxiv.org/abs/2603.28052](https://arxiv.org/abs/2603.28052)

Kumar, T. (2026). What Is an Agent Harness? Harness Engineering Explained. [https://tej.as/blog/what-is-an-agent-harness](https://tej.as/blog/what-is-an-agent-harness)

Kumar, T. (2026). How to Build a Coding Agent Harness. [https://tej.as/blog/how-to-build-a-coding-agent-harness](https://tej.as/blog/how-to-build-a-coding-agent-harness)

Marmelab Engineering Team (2026). The State of AI Harness Engineering 2026. [https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html)

AnastasiyaW (2026). codex-claude-code-config: Hook Evaluation Cases and Runner. [https://github.com/AnastasiyaW/codex-claude-code-config/blob/main/evals/hooks/cases.json](https://github.com/AnastasiyaW/codex-claude-code-config/blob/main/evals/hooks/cases.json)

Mickel, G. (2026). flow-next: Harness Configuration and Isolation Tests. [https://github.com/gmickel/flow-next](https://github.com/gmickel/flow-next)

Niklaus, J. (2026). harness-optimization: Terminal-Bench 2 Proposer Wrapper Reference. [https://github.com/JoelNiklaus/harness-optimization/blob/main/reference_examples/terminal_bench_2/claude_wrapper.py](https://github.com/JoelNiklaus/harness-optimization/blob/main/reference_examples/terminal_bench_2/claude_wrapper.py)

Anthropic (2026). Claude Managed Agents Overview. [https://platform.claude.com/docs/en/managed-agents/overview](https://platform.claude.com/docs/en/managed-agents/overview)

Cloudflare Developers (2026). Think Agent Harness Documentation. [https://developers.cloudflare.com/agents/harnesses/think/](https://developers.cloudflare.com/agents/harnesses/think/)

OpenRouter (2026). Coding CLI Agent Usage Rankings. [https://openrouter.ai/apps/category/coding/cli-agent](https://openrouter.ai/apps/category/coding/cli-agent)
