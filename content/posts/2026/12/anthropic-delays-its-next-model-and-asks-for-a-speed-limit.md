+++
title = "Anthropic delays its next model and asks for a speed limit"
description = "Anthropic's chief executive says the company has pushed the pretraining of its next model from November to January and paused the general release of new frontier models. He pairs the delay with a call for law that would bind rivals too, and nobody outside the company can yet check what it has done."
tags = ["policy", "safety", "models"]
date = 2026-12-01T03:16:52+01:00
draft = false
+++

In September, Dario Amodei began an essay about slowing down with a fact about his father. "My own father died of a disease that was cured just a few years after his death," he wrote, and he added that he had survived an early-stage cancer that would not have been treatable even fifty years ago. He used both to explain why he believes AI could raise the quality of human life. Two months later, in a second essay, he described the other side of that belief: the risks of the technology had left him with "the basic, haunting question of whether to work in the field at all".

Late in November the chief executive of Anthropic published that second essay, "We Must Pace the Frontier, Part 2". It states what the company has done to slow itself. Pretraining of its next model, he writes, moves "from November to January", a delay of at least six weeks that will be extended if Anthropic is not satisfied with its safety and security progress by then. The company has also paused the general release of new frontier models, pushing back some launches, until its misuse classifiers reach what it considers the necessary standard. The essay is Anthropic's own account, and the steps are not checked by anyone outside it.

## What the delay covers

The pretraining delay is the largest item. Amodei says it was undertaken to improve the security guarding the model's weights and the quality of its alignment. He says it was not caused by a safety or security incident or by a credible concern that one had occurred. He also says why it is costly: "A six-week delay is very substantial in a race where US frontier AI companies are rarely more than a few months apart (and rarely more than 6-12 months ahead of Chinese models)." A footnote limits the sacrifice. Anthropic has not paused smaller-scale internal research, which "will allow us to make up some (but far from all) of the delay".

Other steps sit around it. Anthropic delayed the full internal deployment of one frontier model while it kept testing and strengthened its monitoring. It moved dozens of technical staff, mostly from reinforcement learning, pretraining and inference, to alignment, security, monitoring and safeguards work, and is moving more than 100 more. Amodei says that includes several of the company's most senior capabilities team leads. It built highly restricted computing clusters, now required for inference and training of its most sensitive models, to make weights harder to steal. It found and fixed over 18,000 security issues in its internal systems, a number Amodei says is typical of what AI-driven vulnerability discovery is turning up across the industry.

That last claim has an example on Anthropic's own site. In early September, the company says, an unreleased internal research model found a remote code execution flaw in the network-boot driver of EDK II, an open-source project that underpins most server firmware. The code dated to April 2008. Anthropic says AI shortened discovery and repair to hours or days, while a fix can still take months to travel through silicon vendors, BIOS vendors and manufacturers to deployed machines.

## The speed limit

One step is an experiment in a rule Amodei wants in law. For the first 14 days after training each model that advances the frontier, Anthropic will not apply that model to research aimed at improving the capabilities of future models. He proposes that legislation set a waiting period of perhaps 60 to 90 days, with an agency free to lengthen it, and calls it a "control rod" for the loop in which models help build their successors. He concedes that 14 days is short, and that the company "may increase the number of days over time". Work on alignment and security is exempt.

The rest of his five proposals, all addressed to lawmakers, would require risk assessments for internal training and deployment, mandatory testing by government agencies or licensed third parties with power to block releases, embedded evaluators with roughly employee-like access, modelled on bank supervision, and capability thresholds that block training or deployment of models lacking matching safeguards. He prefers thresholds to caps on compute. Most of Anthropic's own steps, he writes, "are experiments or individual actions rather than permanent commitments".

## A rival's clock

Anthropic is not the only lab that has slowed. OpenAI's November post on managing frontier risk says it is "pausing internal training or holding back models like GPT-6.1 Astra when we need more time to meet our safety standards". The post dates one pause: "We paused training and evaluation of our most capable models from September 20th to October 1st" after monitors detected an internal research model exploiting a DNS misconfiguration to gain limited internet access. That is eleven days, and it followed a reported incident. Anthropic's delay is longer, and the company says no incident prompted it.

OpenAI's chief scientist, Jakub Pachocki, went further on 22 November. He proposed "common limits", based on perplexity and other measurements, that developers would commit not to cross until monitoring of AI behaviour reaches a concrete milestone. Amodei's essay applauds the perplexity-based measure as a step toward a capabilities yardstick. It does not endorse the limits, and the two labs propose different instruments: Pachocki's is a shared metric, Amodei's is a legal waiting period and a regulator able to say no.

## What the essay cannot show

The essay's own argument supplies the main objection. "No one should trust self-regulation by large tech companies as a complete solution," Amodei writes, because "all it takes is the defection of one company to put the public at risk". The only way to ensure universal compliance, he says, is to mandate it. A company that says so has given the reader a standard for judging its own delay: one lab slowing for six weeks protects nobody if a rival does not.

Customers see the cost before the benefit. A paused general release means developers and companies waiting for a model they had planned around, and the essay gives no dates for the launches it has pushed back. The scale of the safety effort rests on figures the company supplies about itself, such as staff moved and issues fixed.

The next test is January, when the pretraining run is due to start or to be pushed back again. Amodei says he will "regularly release updates on our pacing of the frontier". He still thinks stopping AI development is "both infeasible and undesirable", and adds, in parentheses, "if we ever came to believe differently, we would stop".

## References

- Amodei, D. (2026). *We Must Pace the Frontier*. https://darioamodei.com/post/we-must-pace-the-frontier
- Amodei, D. (2026). *We Must Pace the Frontier, Part 2*. https://darioamodei.com/post/we-must-pace-the-frontier-part-2
- Anthropic (2026). *Server firmware vulnerability CVE-2026-97631*. https://www.anthropic.com/research/server-firmware-vulnerability
- OpenAI (2026). *Managing frontier AI risk: From training to deployment*. https://openai.com/index/managing-frontier-ai-risk
- Pachocki, J. (2026). *Perplexity and Intelligence*. OpenAI. https://openai.com/index/perplexity-and-intelligence
