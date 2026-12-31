+++
title = "依然牢固的加密锁，与试探它们的机器"
slug = "the-locks-that-held-and-the-machine-that-tested-them"
description = "长达一周的传言让半个互联网相信，人工智能已经击穿了现代加密体系。当 Anthropic 最终公开这 4 篇由机器撰写的论文时，守护全球银行业与网络流量的密码并未动摇——但其中的数学成果，以及美国国家安全局的回应，都清楚表明密码学已不再按人类的节奏演进。"
tags = ["research", "safety", "policy"]
date = 2026-12-03T06:00:00+01:00
draft = false
+++

感恩节次日清晨，键盘旁的咖啡一口未动，渐渐凉透，社交媒体上却有陌生人宣告互联网已经终结。两个打开的浏览器窗口里，市场因一则传言剧烈震荡——据说某个未具名的人工智能已经攻破了 RSA-2048。这把数学门栓守护着信用卡、外交电报，也守护着我安静躺在账户里的银行存款。我还是刷新了支票账户。地址栏里那枚灰色小锁静静停在原地，对下方滚屏而过的恐慌毫无反应。窗外，一辆快递货车停在路边怠速运转，司机轻点着手持扫描仪，设备通过加密无线电与数英里外的仓库通信。物理世界的一切照常运转，数字世界却仿佛末日将近。

## 一场人造恐慌的剖析

到了11月30日，迷雾散去，这场所谓的灾难收缩成了一种更加奇特、也更难归类的事件。Anthropic 在 GitHub 上发布了 4 篇数学论文，并附带在 Lean 4 证明辅助工具中完成的全部机器验证形式化代码，将这些发现归功于一款内部未发布的 Claude 模型。其中最核心的是一部 283 页的专著，题为 *Galactic quasi-polynomial quantum algorithms for integral and module lattices*（《面向整格与模格的银河级拟多项式量子算法》），提出了一种理论上的量子方法，用于攻击 ML-KEM 和 ML-DSA 背后的代数结构——这两项后量子加密标准刚于不久前获得美国国家标准与技术研究院（NIST）批准。没有任何密码沦陷，经典计算机也没有获得任何优势。守护日常互联网流量的加密锁依然完好；即便是这种量子攻击本身，所需的计算资源也庞大到让数学家借用天文学词汇来调侃其规模。

恐慌的种子早在两周前便已埋下，就在发现成果与公开披露之间的沉默期里。11月16日，Anthropic 悄然将研究成果分享给了密码学事件审查小组（Cryptography Incident Review Group），这是一个由 21 位专家组成的独立委员会，负责评估密码学紧急事件。当漏洞可能危及全球基础设施时，保密是行业惯例，但在高度互联的科技界，秘密很少能彻底守住。10 天后，英格兰银行（Bank of England）行长 Andrew Bailey 公开警告，人工智能的进展可能威胁支撑全球金融体系的加密技术，并承认自己一直与前沿 AI 公司就未发布模型保持定期沟通。短短几小时内，猜测迅速蔓延。埃隆·马斯克（Elon Musk）放大了 RSA-2048 已被攻破的传言。加密货币高管 Charles Hoskinson 则发布了论文早期标题的一个无盐密码学哈希值——这道数字谜题很快被外部好事者破解，他们不断猜测可能的学术措辞，直到算出的哈希值完全匹配。

卷入这场风波的还有得克萨斯大学（University of Texas）理论计算机科学家 Scott Aaronson。20 年来，他的博客一直是量子复杂性理论界的公共广场。在信息封锁期间，面对读者的追问，Aaronson 确认他几乎可以肯定 AI 实验室手握密码学领域的重磅成果，同时提到自己听说过有关经典因数分解的未经证实的传言。这些细微表述一进入社交媒体便荡然无存。《金融时报》（Financial Times）对他的博文不以为然，称其非常烦人，批评者也指责他煽动恐慌。Aaronson 随后发表题为 *Now It Can Be Told*（《现在可以说了》）的文章反击，辩称拒绝向读者撒谎并不等同于喊“狼来了”。在美国另一端的伯克利（Berkeley），计算机科学家 Ben Recht 看到了更为深层的动因。他在题为 *Cryptopocalypse*（《密码末日》）的文章中指出，这场狂热与其说源于迫在眉睫的数学危险，不如说与万亿美元级企业围绕权力操控叙事有关。他提醒读者，在 Shor 著名的量子因数分解算法问世 30 年后，经典加密体系依然安稳运行，而量子硬件至今连在不提前做手脚配置电路的情况下分解数字 21 都十分吃力。

## 走进一份银河级证明

剥离外界的戏剧化渲染，Anthropic 这款模型实际产出的成果，在密码分析与自动化数学两个领域都称得上是真正的里程碑。这 4 篇论文附带的 Lean 4 代码形式化了 132 条主定理陈述和 190 项中间结果——不依赖任何未经证明的猜想，在 12 个处理器核心上从零编译仅需一个多小时。然而，核心成果附带的前提条件却像宇宙一样宽广。ML-KEM 等现代后量子标准将防线建立在结构化格（structured lattice）之上，即由固定次数 256 的多项式构成的几何网格。为了将安全级别从 ML-KEM-512 提升至 ML-KEM-768 和 ML-KEM-1024，工程师保持该多项式块大小不变，仅将模的秩从 2 提高到 3，再提高到 4。Anthropic 的量子算法在理论上会随着多项式次数的增大而大幅加速，在秩固定的条件下达到拟多项式时间。但面对现实中实际部署的“固定次数、递增秩”参数，这种优势便不复存在。

密码学事件审查小组直白地算了一笔账。即便在极其有利于攻击者的假设下，对最小规格的 NIST 标准运行这一新算法，所需量子运算次数也远超 2 的 1,000 次方——这是一个超过 300 位的数字，让可观测宇宙中约 10 的 80 次方个原子相形见绌。仅其中一个子程序在秩为 1,024 时的评估，就需要制备约 2 的 840 次方份量子态副本。12月1日，Cloudflare 密码学家 JP Aumasson、Mari Galicer、Christopher Patton 和 Bas Westerbaan 迅速发声，安抚紧张的网络运维人员。他们指出，流经 Cloudflare 的人类网络流量中已有 73% 采用后量子加密，若想用 Anthropic 的方法将其攻破，需要一台并不存在的量子计算机，配备数十亿个逻辑量子比特，而且其运行速度还会比现有的经典攻击慢上好几个数量级——而那些经典攻击本身就根本无法实现。

即便是受托审查论文的数学家，也在惊叹与疲惫之间反复拉扯。格密码学专家 Noah Stephens-Davidowitz 为审查小组花了两周时间剖析这份手稿。他形容自己那段日子一半时间在担心某种巧妙的捷径会大幅压低那些荒谬的指数，另一半时间则坐在地板上陪外甥和外甥女看《布鲁伊》（Bluey）。他在 Aaronson 博客的一条坦诚评论中解释，该算法将一种在整格中定位单位向量的精巧量子技巧，与一项庞大的经典归约结合起来，后者通过巨大的张量幂不断膨胀模格，直至其维度超过 2 的 10,000 次方。证明中的部分内容显得冗余。Stephens-Davidowitz 直言，论文本身的文笔就像 AI 批量产出的劣质文本（AI slop）——晦涩堆砌、难以读懂，即便 Lean 逐步验证了其逻辑，人脑依然极难消化。关键在于，Anthropic 此次发布的另外 3 篇论文指向了相反方向，加强了非结构化格上从最坏情况到平均情况的归约，而这类格结构完全避开了代数捷径。

## 守夜人为何不再等待

既然这种攻击在现实中荒谬到毫无可行性，一个问题依然萦绕在人们心头：为什么还会有人将其视为紧急事件？答案藏在每一位一线密码学家共有的老焦虑之中。一旦有人在城墙上找到第一道裂缝，建立在巨大常数因子之上的安全保证往往就会开始松动。Aaronson 回忆起读研时的一个苦涩笑话，恰如其分地勾勒出理论界与工程界的鸿沟：理论家证明某种密码在 1,000 轮时安全、在 8 轮时会被攻破，于是工程师直接按 13 轮将其推向市场。NIST 之所以选中结构化格作为标准，正是因为它们的代数对称性能把密钥压缩到足够小，得以装进智能卡、路由器和 TLS 握手中。FrodoKEM 等非结构化格的密钥更庞大、连接速度更慢，因此效率往往占据上风。而现在，一个 AI 系统首次在这种对称性中发现了一条渐近意义上的缝隙。

一些工程师反对把渐近复杂度当成既定命运。Viktor Dukhovni 指出，现代密码学有意将固定参数集标准化，而非提供可无限缩放的旋钮；真正重要的是 ML-KEM-512、768 和 1024 的具体计算工作量是否会跌破安全边界。然而，就在 Anthropic 发布论文两天后，美国国家安全局（NSA）平息了关于此事是否仅具学术意义的争论。12月2日，该机构敦促国家安全系统运营方立即加快向其商业国家安全算法套件 2.0（Commercial National Security Algorithm Suite 2.0）迁移。量子计算机已不再是必须抓紧行动的唯一理由。这份通告援引了 AI 公司的私下披露，并直指 AI 辅助密码分析的进展。次日清晨，亚马逊（Amazon）、Anthropic、苹果（Apple）、Cloudflare、谷歌（Google）、微软（Microsoft）、OpenAI 和甲骨文（Oracle）发表罕见联合声明，支持政府的推动举措，并承诺加快互联网向 NIST 后量子标准的过渡。行业的新共识已转向构建具备密码敏捷性（crypto-agile）的底层架构，不再指望靠一把坚不可摧的锁一劳永逸——借助混合方案和可配置协议，在某种攻击从银河级缩减至人类可执行规模之前，就能及时替换掉变弱的算法。

第一则传言跳上屏幕三个晚上后，我重新坐回同一张餐桌前，打开一个普通新闻网站的网络检查器。在握手详情深处，有一小串字母确认连接采用了混合后量子密钥交换，在屋子渐渐安静下来的几毫秒间，悄无声息地协商好了安全链路。触控板旁的马克杯已经空了。什么都没有崩塌，快递货车依旧准点驶过街头。可这份平静与一周前已截然不同。半个世纪以来，密码学家一直可以按人类灵感的节奏来衡量一把数学锁的寿命，静待多年后某间安静办公室里的研究生发现其中破绽。那间安静的办公室依然还在，只是如今，它身旁多了一位不知疲倦的学徒，在黑暗中通宵达旦地试探着每一扇门上的铰链。

## 参考文献

Aaronson, Scott. Now It Can Be Told. Shtetl-Optimized. [https://scottaaronson.blog/?p=10405](https://scottaaronson.blog/?p=10405)

Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle. Joint statement on transition to post-quantum cryptography. [https://www.anthropic.com/news/joint-statement-post-quantum-cryptography](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)

Anthropic. Galactic quasi-polynomial quantum algorithms for integral and module lattices (Formal Math Lattice Cryptography Repository). GitHub. [https://github.com/anthropics/formal-math/tree/main/lattices](https://github.com/anthropics/formal-math/tree/main/lattices)

Aumasson, JP, Mari Galicer, Christopher Patton, and Bas Westerbaan. Post-quantum cryptography is still safe. Cloudflare Blog. [https://blog.cloudflare.com/pq-is-still-safe/](https://blog.cloudflare.com/pq-is-still-safe/)

Cryptography Incident Review Group (CIRG). Initial Assessment of Anthropic's Findings on Lattice Cryptography. [https://cirg.org/statements/1/](https://cirg.org/statements/1/)

Recht, Ben. Cryptopocalypse: The irresponsible rumor mongering about AI companies cracking encryption. arg min. [https://www.argmin.net/p/cryptopocalypse](https://www.argmin.net/p/cryptopocalypse)

Vigliarolo, Brandon. NSA pushes post-quantum cryptography, but quantum computers not the cause. The Register. [https://www.theregister.com/security/2026/12/02/nsa-pushes-post-quantum-cryptography-but-quantum-computers-not-the-cause/](https://www.theregister.com/security/2026/12/02/nsa-pushes-post-quantum-cryptography-but-quantum-computers-not-the-cause/)
