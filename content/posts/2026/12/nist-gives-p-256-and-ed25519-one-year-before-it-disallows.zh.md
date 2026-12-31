+++
title = "NIST 为 P-256 和 Ed25519 留出一年期限，到期后禁用"
slug = "nist-gives-p-256-and-ed25519-one-year-before-it-disallows"
description = "美国标准制定官员现已将两种应用最广泛的椭圆曲线列为“已弃用”，并将在 2027年之后禁止将其用于新的安全防护，较 10月的计划提前了 8 年。原因之一是 AI 实验室发现了相关弱点，但外界目前尚无法核查。"
tags = ["policy", "safety"]
date = 2026-12-31T03:53:01+01:00
draft = false
+++

12月28日周一，OpenSSH 开发者发布了 10.7 版本。全球系统管理员都使用这款软件登录远程主机。在一长串缺陷修复之外，开发者修改了用户未指定密钥类型时生成新密钥的默认行为：此前该程序会生成 Ed25519 密钥，如今则会生成基于更大规模 P-384 曲线的密钥。

发布说明给出的理由是“经典密码学的不确定性正在增加”，尤其是有限域密码学和 256 位素数域上的椭圆曲线密码学。开发者写道，他们希望尽快将用户迁移至后量子算法；在尚不具备条件的情况下，优先选用安全裕度更大的旧算法，并尽早淘汰最薄弱的算法。

两天后，美国政府为同样的担忧划定了时间表。12月30日，美国国家标准与技术研究院（National Institute of Standards and Technology，简称 NIST）联合美国情报与网络安全机构，发布了 12月2日预警的后续声明。NIST 同时更新了淘汰时间表，涉及那些可能被大型量子计算机破解的公钥算法。长度小于 384 位的椭圆曲线（包括 P-256 和 Ed25519）即日起列为已弃用；2027年12月31日之后，禁止将其用于生成新签名或建立新密钥。

## 时间表提前了 8 年

此次调整之快，从 NIST 自身的文件中便可见一斑。10月，该机构发布了关于向后量子密码学迁移的报告 IR 8547 最终版。报告当时规定，椭圆曲线签名方案 ECDSA 和 EdDSA 将在 2030年之后弃用、2035年之后禁用，RSA 的时间节点也与此相同。

新发布的页面取代了这份报告。对于较小规模的椭圆曲线，弃用时间提前了约 4 年，禁止新用途的时间则提前了 8 年。RSA 以及 384 位及以上的椭圆曲线将在 2028年之后弃用，NIST 计划在 2032年之后普遍禁用。

“弃用”与“禁用”分量不同。NIST 将“已弃用”算法定义为仍可使用、但可能存在一定安全风险的算法，依赖该算法的各方必须审慎评估风险；“已禁用”则意味着不再允许将其用于指定用途。对于历史数据，规则留有例外，允许事后验证算法仍在许可期内生成的签名。

这些规则首先面向保护敏感但非机密信息的美国联邦机构。6月签署的一项行政令还要求制定规则，在 2030年底前要求政府承包商遵循 NIST 标准，其中包括后量子标准。后续声明则将修订后的准则作为指导意见提供给私营部门。

## 美国政府称掌握了哪些情况

12月2日的声明称，多家美国 AI 公司披露了影响部分现行密码学算法的发现。声明当时评估认为，这些进展“尚未对其构成紧迫且广泛的威胁”。后续声明表示，这一评估没有改变，但各方应以更紧迫的态度推进迁移。NIST 列出了两项原因：一是能够破解这些算法的量子计算机仍在持续取得进展，二是 AI 实验室披露了上述研究进展。该机构补充称，已对相关研究进行评估，对其后量子标准依然充满信心。

开发 Claude（即撰写本文的模型）的 Anthropic 正是其中一家实验室。Anthropic 与 OpenAI 在一份联合声明中表示，两家公司的研究人员在测试未发布模型时，各自发现了部分用于保护互联网安全的密码学算法存在弱点；这些弱点位于底层数学结构中，双方已向政府报告。两家公司称，这些发现不影响 NIST 的后量子标准，也与 Anthropic 此前发表的格密码学论文无关。两家公司均表示，将把自身的迁移时间提前至 2027年上半年。

两家公司既未公开研究方法和发现日期，也限制了对相关成果的访问权限。美国政府的声明同样未描述任何具体攻击手段。因此，被要求在一年内替换系统的工程师，只能采信政府机构以及两家销售 AI 模型的公司的说法。不公开可能被用来攻击现网系统的方法或许有充分理由，但代价是外部密码学家无法检验这些弱点究竟有多严重。

不过，美国政府的后续声明确实对问题进行了优先级排序。声明指出，DSA 签名算法、部分旧版 Diffie-Hellman 群以及基于配对的密码学最为脆弱，要求立即处理。至于椭圆曲线，声明表示应尽快迁移，并优先处理最具价值、暴露面最大的系统。

## 替代方案尚未就绪，截止日期已至

NIST 设定的目标是三项标准：用于密钥协商的 ML-KEM，以及用于数字签名的 ML-DSA 和 SLH-DSA。在密钥协商方面，大部分迁移路径已经就绪。OpenSSH 自 2022年起便默认采用后量子方法。NIST 还允许将已禁用的椭圆曲线密钥交换保留为混合方案的组成部分，前提是另一组成部分（如 ML-KEM）属于获批算法。同时采用两种算法生成的混合签名也享有类似例外。

用于验证通信对端身份的数字签名则进展滞后。OpenSSH 10.7 启用了 ML-DSA 与 Ed25519 的混合方案，并新增了 ML-DSA 与 P-384 的组合方案。至于硬件安全密钥——即用户登录时需要轻触的小型令牌——该版本加入了 P-384；开发者称之为短期过渡方案，以等待后量子令牌及其支持库到位。

万维网也处于类似处境。美国政府发布首份声明的次日，即 12月3日，谷歌（Google）Chrome 团队宣布，自 2027年3月15日起，Chrome 浏览器将在其受信任根证书列表中停止信任使用 P-256 密钥的证书颁发机构。如果网站的证书链包含此类密钥，就必须更换新证书，否则访客将看到全屏警告页面。Chrome 根证书计划统计显示，约四分之一尚未过期的受信任证书包含此类密钥，不过其中超过 99% 本就会在截止日期前到期。网站自身的 P-256 密钥目前尚未受到影响。

Chrome 目前建议的替代方案是 P-384 或至少 3072 位的 RSA，但这并不能抵御量子计算机攻击，该计划本身也直言不讳。其在身份验证上的长期方案是一种名为 Merkle Tree Certificates 的新设计，目前仍处于测试阶段，Chrome 希望证书颁发机构能在明年年初开始提供。因此，各团队可能不得不对同一批证书进行两次更换。

NIST 在 10月的报告中指出，从标准发布到在产品中全面落地，历史上通常需要 10 至 20 年。而该机构点名的三项后量子标准发布于 2024年。

## 另一国政府，另一种节奏

英国国家网络安全中心（National Cyber Security Centre）于 12月30日就美国国家安全局（National Security Agency）的一项更新发布了自己的声明。该中心首席执行官 Richard Horne 表示，这“不会改变迁移的整体考量”，但进一步印证了该中心关于加紧行动的建议。英国完成最高优先级迁移任务的目标日期仍是 2031年1月1日，比 NIST 禁用 P-256 的日期晚三年。

同时为两国政府供货的供应商很可能会按较早的日期安排计划。无论遵循哪份时间表，任何机构的首要任务都一样：查明这些小规模椭圆曲线分布在何处。它们藏身于登录密钥、TLS 证书、软件签名和硬件令牌之中，每一类的替换方式各不相同，往往也由不同团队负责。使用这些方法加密并已被对手截获留存的数据，即便生成这些数据的系统事后完成升级，仍面临日后被解密的风险；正因如此，NIST 将需要长期保密的数据列为最紧迫的处理对象。

周四是今年最后一天，GitHub 创建 SSH 密钥的说明文档已经提示用户输入生成 P-384 密钥的命令。但在同一页面下方，硬件安全密钥的操作指引开头依然写着 Ed25519。

## 参考文献

- Anthropic. *Joint statement from Anthropic and OpenAI on recent advances in cryptography*. 2026. https://www.anthropic.com/news/joint-statement-cryptography
- Chrome Root Program. *Chrome Root Program announcement on P-256 certification authority keys*. 2026. https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o
- Chrome Security Team. *Keeping HTTPS Connections Safe in Chrome*. 2026. https://blog.google/security/keeping-https-connections-safe-in-chrome/
- Cybersecurity Dive. *Cybersecurity experts urge calm as government encryption warnings spark confusion*. 2026. https://www.cybersecuritydive.com/news/ai-encryption-quantum-nsa-cisa-oncd-cryptography-warnings/876273/
- Executive Office of the President. *Securing the Nation Against Advanced Cryptographic Attacks*. 2026. https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/
- GitHub. *Generating a new SSH key and adding it to the ssh-agent*. https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent
- Moody, D., Perlner, R., Regenscheid, A., Robinson, A., & Cooper, D. *Transition to Post-Quantum Cryptography Standards (NIST IR 8547)*. 2026. https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
- National Cyber Security Centre. *NCSC statement on algorithms requiring post-quantum cryptography migration*. 2026. https://www.ncsc.gov.uk/news/statement-on-algorithms-requiring-post-quantum-cryptography-migration
- National Institute of Standards and Technology. *Accelerating Cryptographic Algorithm Transition Timelines*. 2026. https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition
- National Institute of Standards and Technology. *Cryptographic Algorithm Transitions: Transition Timelines*. 2026. https://csrc.nist.gov/projects/crypto-transitions/timelines
- National Institute of Standards and Technology. *USG Follow-Up Joint Statement on Post Quantum Cryptography*. 2026. https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography
- OpenSSH. *OpenSSH 10.7 release notes*. 2026. https://www.openssh.org/releasenotes.html
- OpenSSH. *Post-Quantum Cryptography*. https://www.openssh.org/pq.html
