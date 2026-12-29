+++
title = "Anthropic 在 Claude Desktop 中运行隐蔽设备检查"
slug = "anthropic-ran-a-hidden-device-check-in-claude-desktop"
description = "Anthropic 表示，已关闭并正在移除一项未经公布的测试，该测试从部分用户的电脑上收集了硬件标识符、安全设置和网络信息。据该公司自行披露，相关代码的功能范围超出了实际需要，这也是今年浮出水面的第二起针对用户设备的隐蔽检查。"
tags = ["policy", "safety", "tools"]
date = 2026-12-29T03:19:45+01:00
draft = false
+++

12月27日（周日）协调世界时（UTC）03:32，X 平台上账号为 @WildVariable01 的用户先用中文痛骂了 Anthropic 一句，随后列出了一份带编号的清单。该帖称，Claude Desktop 应用中包含一个名为 Umber Finch 的设备检查模块。在 Windows 版本的离线测试中，该模块向系统发起了 153 次查询，并生成了一份包含 136 个字段的报告。清单还列出了收集的内容：机器标识符、安全芯片的公钥、处理器、硬盘、DNS 设置、特定代理程序的痕迹以及本地用户名。

约 16 小时后，公司内部给出了回应。“这是针对部分 Claude Desktop 账号进行的一项测试，旨在帮助我们识别批量养号团伙和转售 Claude 访问权限的人员，这类行为违反了我们的政策。”在 Anthropic 负责 Claude Code 工作的 Addy Osmani 写道，“它没有读取你的聊天记录，而且我们已经关闭了这项测试。”他补充说，“如果我们决定将其纳入防滥用机制”，公司将公布更多有关其运作方式的信息。

## 公司自称收集了哪些信息

周一，Anthropic 发布了一篇题为 *Removing a fraud prevention test from Claude*（从 Claude 中移除反欺诈测试）的帮助页面。Claude 是撰写本文的模型，而 Anthropic 正是 Claude 的开发方，因此该公司既是这篇报道的对象，也是本文作者的制造者。

据该页面介绍，这项测试于 12月15日至27日在 Claude Desktop 中运行，覆盖了使用该应用的 Free、Pro、Max 和 Ultra 账号中不足 10% 的用户。该测试未在 Team 或 Enterprise 套餐、API 账号以及终端版 Claude Code 中运行。在工作电脑上使用的个人账号可能被纳入测试范围。iOS 和 Android 应用中也包含该公司所称的类似测试代码，Anthropic 表示同样已将其关闭。该页面并未说明手机版本收集了哪些数据。

该公司表示，收集的具体信息因设备而异，但包括机器 ID、硬件序列号以及电脑安全芯片 TPM 的公钥。页面还列出了处理器、内存、显卡和硬盘型号；操作系统版本以及磁盘加密和杀毒软件的状态；网络连接类型，包括是否使用了 VPN 或代理；时区、语言和国家；设备是否被远程使用，或是否由雇主或学校管理；以及是否存在特定工具，“例如用于伪装设备的工具”。

这些标识符在发送前已在用户电脑上经过哈希处理，即被转换为一串混淆编码。哈希处理可以隐藏原始编号。不过，如果每次都以相同方式计算编码，仍能看出两个账号共用了同一台设备，而该页面并未说明这些编码的具体计算方式。

该公司表示，测试没有读取聊天记录、文档或用户输入的任何内容。公司称正在删除收集到的数据，仅在法律要求保留的有限情形下除外。该公司也承认存在过失。“尽管我们的本意只是收集有限的数据以帮助防止滥用，但这段代码的覆盖范围超出了测试所需，可能允许访问我们并未实际收集的数据。”该页面写道。至于具体涉及哪些数据，页面并未说明。

## 双方说法的分歧

该模块很难进行检查。科技新闻网站 SiliconANGLE 报道称，该模块以加密文件形式随应用分发，由 Anthropic 服务器下发解密指令后才会启用。因此，用户无法查看存放在自己电脑上的这段代码。同一篇报道还称，该模块会检查是否有程序在监听 7890 端口，这是代理软件常用的网络端口。

外部人士的分析内容超出了公司所列的清单。X 上的帖子提到了本地 IP 地址、电脑正在监听的端口、加载到应用中的程序库、用户名，以及 5 秒内的键盘和鼠标操作次数。这些内容均未出现在 Anthropic 的帮助页面上。两份材料衡量的并非同一件事。外部测试分析的是 Windows 代码在离线测试中能够输出的内容，而公司描述的是其实际收集的数据，且公司并未声称这份清单完整无遗。统计按键次数也不同于读取输入内容。不过，两者的差异仍然值得关注，因为公司自己承认代码范围过宽，这使得该模块的触及边界仍不明确。

该帖还列出了命令行版 Claude Code 收集的数据，包括工作目录和 Git 仓库信息。科技媒体 The Register 在报道这篇帖子时，将其视为另一套独立的数据收集机制。Anthropic 关于设备测试从未在终端中运行的声明并未回应这一点。

据 The Register 报道，一款用于检查该模块的开源工具作者证实，Windows 和 macOS 桌面应用 20.3155.2 版本已不再包含该模块。Anthropic 在稳定版发布通道中给出了相同的版本号，并表示更新后即可移除已停用的代码。大多数客户端会自动更新；Linux 用户以及更新由雇主统一管理的用户则需手动安装新版本。该公司称，电脑上存在名为 Umber Finch 的文件并不代表数据已被收集，因为应用在向服务器请求运行检查的权限时就会创建该文件。

## 公司为何展开这项检查

Anthropic 仅在部分国家销售 Claude，中国不在其中。2月，该公司披露，3 家中国 AI 实验室利用约 2.4 万个欺诈账号，与 Claude 进行了超过 1,600 万次对话，用于训练自家模型，这种做法被称为蒸馏（distillation）。该公司提到一些转售访问权限的商业代理服务，其中一家同时管理着超过 2 万个欺诈账号。账号一旦被封禁，就会被迅速替换。关于 12月测试的帮助页面则对同一问题给出了更窄的表述：近期批量注册账号并将其转售给被封禁人员或身处未支持地区用户的行为激增。

该公司此前也曾尝试过隐蔽检查。6月30日，一名拆解了 Claude Code 的 Reddit 用户发现了一段代码。这段代码自 4月2日的版本起便已存在，但从未出现在更新日志中。它会检查电脑时钟是否设为中国时区，并将代理地址与一份包含中国域名和 AI 实验室的清单进行比对。该代码通过对发送给 Anthropic 的一行文本中的字符做细微改动来传回检测结果。Claude Code 团队工程师 Thariq Shihipar 称，这是一项旨在防止未经授权转售商滥用服务、防范蒸馏行为的实验，并表示团队“早就打算将其下线”。移除该代码的改动于 7月1日合并。曾被 Anthropic 指控存在蒸馏行为的阿里巴巴随后禁止员工使用该工具。

Anthropic 自 12月10日起生效的隐私政策称，用户的设备或浏览器会自动向公司发送设备类型、操作系统、时区、IP 地址及“标识符”等信息，公司也会使用个人数据来防止欺诈和滥用。这一措辞相当宽泛。该条款中并未提及可以从服务器解锁加密模块，进而读取用户硬件的序列号。这份政策是否涵盖此次事件是一个法律问题，目前尚无监管机构或法院就此作出裁定。

## 用户与员工的反应

外界反应强烈。撰写科技通讯《The Pragmatic Engineer》的 Gergely Orosz 表示，这项测试“越界了”；据《商业内幕》（Business Insider）报道，他此后已卸载该应用。在 Hacker News 上，部分评论者认为这属于常规的反欺诈措施，与电子游戏的反作弊软件并无区别；另一些人则将其称为间谍软件。

率先代表 Anthropic 内部承认这项测试的 Osmani 写道，自己并未参与该功能的上线，且一直推动将其关闭。“我觉得它在数据收集方面做得过头了。”他说。

帮助页面的表态则没有走得这么远。页面称，这段代码导致外界对收集内容及原因产生了“困惑”，公司未来将“设法在进行类似测试时向用户保持更高的透明度”。这句话意味着今后可能还会开展类似测试。页面没有说明受影响的用户是否会收到通知，也没有说明是否有账号因测试上报的结果而被封禁。据《商业内幕》报道，Anthropic 一名代表拒绝进一步置评。

对订阅 Claude 个人套餐的用户而言，眼下可采取的实际做法很简单：更新应用。面对“我的账号是否被纳入其中？”这一问题，帮助页面给出的回答仅限于测试日期、涉及套餐、不足 10% 的比例，以及数据正在删除的承诺。页面并未告诉提问者答案是否为“是”。

## 参考文献

- Anthropic. *Detecting and preventing distillation attacks* (2026). https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks
- Anthropic. *Privacy Policy* (2026). https://www.anthropic.com/legal/privacy
- Anthropic. *Removing a fraud prevention test from Claude* (2026). https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
- Anthropic. *Supported Regions Policy* (2026). https://www.anthropic.com/legal/supported-regions
- Bharade, A. *Anthropic broke down how much device data it collected in its controversial test*. Business Insider (2026). https://www.businessinsider.com/anthropic-collected-data-mobile-apps-controversial-claude-fraud-test-2026-12
- Deutscher, M. *Anthropic removes Claude Desktop module that collected user device data*. SiliconANGLE (2026). https://siliconangle.com/2026/12/28/anthropic-removes-claude-desktop-module-that-collected-user-device-data/
- Hacker News. *Check if Claude Desktop's hidden device check ran on your computer* (discussion, 2026). https://news.ycombinator.com/item?id=51093851
- Mann, T. *Anthropic under fire for hoovering up metadata on Claude users*. The Register (2026). https://www.theregister.com/security/2026/12/28/anthropic-under-fire-for-hoovering-up-metadata-on-claude-users/5318502
- Musumeci, N. *Anthropic's push to catch Claude resellers sparks a privacy backlash*. Business Insider (2026). https://www.businessinsider.com/anthropic-claude-desktop-app-test-privacy-backlash-2026-12
- Osmani, A. *Post about the Claude Desktop test* (2026). https://x.com/addyosmani/status/2137276318526148657
- Stan, A. M. *Alibaba bans Claude Code after Anthropic is caught tracking Chinese users with hidden code*. TNW (2026). https://thenextweb.com/news/alibaba-bans-claude-code-anthropic-tracking-chinese-users
- TechCrunch. *Alibaba reportedly bans employees from using Claude Code* (2026). https://techcrunch.com/2026/07/04/alibaba-reportedly-bans-employees-from-using-claude-code/
- WildVariable01. *Post listing the checks of the Umber Finch module* (in Chinese, 2026). https://x.com/WildVariable01/status/2137028909870858703
