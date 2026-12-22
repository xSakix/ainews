+++
title = "30 亿激活参数：“够用”的模型值多少钱"
slug = "three-billion-active-parameters-and-the-price-of-enough"
description = "阿里巴巴以 Apache 2.0 许可证发布了 Qwen4-35B-A3B，将新一代稀疏架构缩小到每生成一个 token 只激活 30 亿个参数。在工程师论坛和本地硬件社区，话题从谁能拿下基准测试第一，转向一个更实际的问题：一个开放模型要便宜到什么程度、跑得多快、用起来多可控，才能让每月 200 美元的云订阅失去吸引力？"
tags = ["models", "community", "business"]
date = 2026-12-04T06:00:00+01:00
draft = false
+++

清晨五点半，暖气片咔哒一声响了。水壶还没烧开，终端窗口的蓝光已经照过桌面。下载计数器慢慢爬过 80 GB，我膝盖旁边，一块消费级显卡的风扇正低速嗡鸣。两年前，等模型权重下完，意味着要腾出整个下午，还得做好失望的准备。今天早上，我看着一个拥有 350 亿参数的稀疏模型一点点写入本地硬盘，浏览器隔壁的标签页里还躺着一封没读的云账单邮件。过去属于旧金山数据中心的东西，如今可以安静地待在书桌上，两者之间只隔着一个量化文件。

## 型号背后是缩小的架构

2026年12月4日，阿里巴巴发布 Qwen4-35B-A3B，这是 Qwen4 一代首个公开提供权重的模型。乍看之下，最醒目的数字并不大：主干有 350 亿参数，每生成一个 token 只激活 30 亿个，却能在 100 万 token 的上下文窗口中原生处理文本、图像和视频。在阿里巴巴自己的发布评测中，它在 DeepSWE 上得到 61.8 分，略高于体量大得多、拥有 1,250 亿参数的上一代 Qwen3.8-Flash-Next。不过，Flash-Next 在 FrontierCode 上仍领先 11 分。

打算在家运行模型的人，很快就会发现型号没有说明的硬件要求。架构中还有一张用于二元和三元词组的 n 元组嵌入表，包含 200 亿参数，另有一个 20 亿参数的多 token 预测模块。因此，Hugging Face 上完整的模型检查点实际存储约 568 亿参数，分为 33 个文件，共 113.6 GB。这部分额外的内存开销直接继承自 Qwen3.8-Flash-Next，后者相当于 Qwen4 架构的一次预演。

早在发布前几周，工程师就从 OpenVINO、SGLang 和 Qwen-Code 的开源合并请求里拼出了架构轮廓。相关提交显示，模型共有 40 层，包括 30 个 Gated DeltaNet 块和 10 个 Qwen Sparse Attention 层。256 个路由专家中，每次激活八个，另加一个共享专家。这个布局正是 Flash-Next 的缩小版，后者有 512 个专家和十个激活位置。首批通过 Unsloth 运行新权重的测试者发现，不同推理预算下的表现差异很大。在低推理强度下，模型下手很快，代码却改得粗糙。调到高推理强度后，它依然很快，也摆脱了先前一些开放模型反复兜圈子的问题。

## 跑分与维护窗口

独立评测很快给新模型找到了坐标。按最高推理强度运行，Qwen4-35B-A3B 在 Artificial Analysis 的 Intelligence Index 上得到 25 分，速度为每秒 238 个 token。按每百万输入 token 6 美分、每百万输出 token 36 至 48 美分的 API 费率折算，每项任务平均花费 55 美分。大型闭源模型仍遥遥领先。Anthropic 的 Claude Fable 5.2 以 65 分位居同一指数之首。Sebastian Raschka 在 12月发表的另一份纵向分析也显示，旗舰开放权重模型发布时，通常落后于最先进的闭源模型两到六个月。

但对看重投入产出而非榜首名次的工程师，这段距离没那么重要。Hacker News 和 Reddit 上，一位系统管理员说，他取消了每月 200 美元的 Claude 套餐，改订 20 美元的 ChatGPT，同时让 Qwen3.8-Flash-Next 承担超过 95% 的日常编程和基础设施工作，涉及 Ansible、Prometheus、VictoriaMetrics、Zabbix 和 Grafana。其他开发者通过 OpenRouter 和 opencode 调用开放权重模型，以每秒 150 至 300 个 token 的速度做漏洞研究，或处理结果可验证的任务。对这些工作而言，速度快、成本低、不随意拒答，比顶尖模型的细腻表现更重要。

真正上线的软件更新得没有舆论那么快。一名基础设施工程师承认，尽管几个月前就下载了 Flash-Next，他仍在 LiteLLM 代理和 vLLM 集群后面跑 Qwen 3.6 27B。为运行中的内部服务协调一次维护窗口，比升级模型能省下的工夫还多。同一批讨论里，怀疑者的反驳更直接：便宜的开放模型在长周期编程任务中仍会悄悄积累技术债，交付能力甚至赶不上半年前的前沿系统。连闭源模型的支持者也透出疲惫。有人回忆，Claude Opus 5.5 把二十个重复函数合并成一个，却悄悄抹掉了十几个好不容易修好的问题，让他忍不住对着模型大喊。

## 免费发放权重，账怎么算

技术比较背后，还有一笔商业账没有答案。欧洲或北美开发者从杭州下载 Apache 2.0 许可的模型检查点，用自己的芯片或第三方服务提供推理，阿里巴巴拿不到一分钱推理收入。Reddit 上，有人拿“Qwen4 终于要淘汰付费闭源模型”的愿望开起了黑色玩笑。一位评论者说这纯属自我安慰，转头又讨着要从吸入器里再来一口。玩笑过后，问题变得直白：如果西方公司采用其权重却从不碰阿里云，阿里巴巴究竟得到了什么？

讨论里没人给出干脆的答案，只有一句务实的观察：企业愿意保持开放，前提是这件事在账上划算。与此同时，与地缘政治相比，硬件限制更让社区用户担心。使用消费级工作站的人恳请阿里巴巴别让未来 Flash 版本的参数量继续膨胀，逼得他们放弃四比特量化，改用损失更大的两比特压缩。路由专家每增加十亿参数，就又有一台机器被挡在本地推理的门外。n 元组查找表或 KV 缓存效率每提升一点，都给这些机器多留了一点余地。

到了七点，显示器后面的窗户被晨光染成灰白色，校验和终于对上了。我载入量化版 Qwen4-35B-A3B，把推理强度调高，将一个从周二就拖着没动的重构脚本交给它。token 在屏幕上接连涌出，没有用量限制提醒，没有上游代理的 429 错误，角落里也没有不停走动的费用计数器。它谈不上世上最聪明的头脑，第二遍检查时，我还是逮到了一个被它略过的边界情况。但它够快，就在我自己的机器上。对今天早上摆在面前的工作，这就够了。

## 参考文献

Alibaba Qwen Team. Qwen/Qwen4-35B-A3B Model Card. [https://huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)

Artificial Analysis. Qwen4 35B A3B — Intelligence, Performance and Price Analysis. [https://artificialanalysis.ai/models/qwen4-35b-a3b](https://artificialanalysis.ai/models/qwen4-35b-a3b)

BenchLM. LLM Price vs Performance: Best Value AI Models (December 2026). [https://benchlm.ai/llm-price-performance](https://benchlm.ai/llm-price-performance)

Hacker News Community. How Far Behind Are Open-Weight Models?. [https://news.ycombinator.com/item?id=50748168](https://news.ycombinator.com/item?id=50748168)

Kazantsev, Roman. OpenVINO Commit c6574311febd99d46775c0b23e3b0530bb8acf59. [https://github.com/rkazants/openvino/commit/c6574311febd99d46775c0b23e3b0530bb8acf59](https://github.com/rkazants/openvino/commit/c6574311febd99d46775c0b23e3b0530bb8acf59)

OpenVINO Toolkit Contributors. Pull Request 40118. [https://github.com/openvinotoolkit/openvino/pull/40118](https://github.com/openvinotoolkit/openvino/pull/40118)

Plotly Engineering. Two Years of LLM Progress on Data Analysis. [https://plotly.com/blog/llm-progress-data-analysis-2024-2026/](https://plotly.com/blog/llm-progress-data-analysis-2024-2026/)

QwenLM Contributors. Qwen-Code Pull Request 15762. [https://github.com/QwenLM/qwen-code/pull/15762](https://github.com/QwenLM/qwen-code/pull/15762)

Reddit r/LocalLLaMA Community. Apsara Conference: Qwen4 Next Week. [https://www.reddit.com/r/LocalLLaMA/comments/1xif6lf/apsara_conference_qwen4_next_week/](https://www.reddit.com/r/LocalLLaMA/comments/1xif6lf/apsara_conference_qwen4_next_week/)

SGLang AMD Contributors. SGLang AMD Mono Pull Request 227. [https://github.com/sgl-project/sgl-amd-mono/pull/227](https://github.com/sgl-project/sgl-amd-mono/pull/227)
