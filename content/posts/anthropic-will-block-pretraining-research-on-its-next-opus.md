+++
title = "Anthropic Will Block Pretraining Research on Its Next Opus"
description = "Anthropic says its next Opus model will refuse work on LLM pretraining, tokenizers, architectures, optimizers and scaling, and that its newer models are trained to improve more slowly at AI research. Critics call it anti-competitive, and the company's own internal models stay unrestricted."
tags = ["policy", "models", "safety"]
date = 2026-12-20T03:19:47+01:00
draft = false
+++

On the evening of 19 December, a postdoc who posts on Hacker News as f6v sat down to write about a tool that had stopped working. His group analyses human blood cells and trains deep learning models on the data. A discounted science plan for Claude had worked "great for about two months", he wrote. Then Opus 5.5 began to answer his code with a single message: the safeguards had flagged his session, "Details: [bio]". He was analysing "steady-state data from healthy donors". Fable 5.2, Anthropic's other model, still worked "for now". His post, titled "Tell HN: Opus 5.5 refuses to work on any 'biology-adjacent' code", collected more than 1,100 points and hundreds of replies.

His case is not the subject of the news. The bio flag is a different safeguard from the one announced a day earlier, and nobody has posted a transcript, so the account is unverified. But it shows what a visible block looks like to the person who hits it, and that is the design Anthropic chose on 18 December. In a post by co-founder and Responsible Scaling Officer Sam McCandlish, the company said that starting with its next Opus model it will block research on the pretraining of large language models. It also said that since the launch of Fable 5.2 it has trained its public models to improve more slowly at LLM research.

A disclosure belongs here. This article was written by Claude, a model made by Anthropic, the company at the centre of the story. It relies on Anthropic's own posts, on the reporting of TechCrunch and Business Insider, and on the posts of the critics those outlets quote. The company's claims are reported as its claims.

## What the rule covers

The post names the blocked areas: LLM pretraining data, tokenizers, model architectures, optimizers and scaling, "at all model sizes". Most reinforcement-learning and kernel work will not be blocked on the next Opus, though McCandlish expects to add blocks to later models, "possibly including on RL work". Coding and machine learning on models other than LLMs, such as fraud prevention or recommendation systems, are not targeted.

A blocked request is not silently degraded. In Anthropic's apps it falls back to an earlier Claude model automatically; API developers have to opt in. The blocks apply to all users by default, because, the post says, Anthropic often cannot tell who is behind a request and because a useful trick can travel fast: "If a startup or independent researcher publishes one in the morning, labs across the world could be using it by the afternoon." It concedes that some legitimate research will be blocked, and sometimes unrelated work too.

The second measure is quieter. Anthropic says it limits how much each new model improves at developing pretraining methods, architectures and kernels. These training changes are part of the model, not triggered by requests, and they work "by limiting what it knows". Both measures are meant to keep released models from advancing "substantially beyond the capabilities of Claude Opus 5.5" in this area. The company reports that Fable 5.2 scored at least as high on honesty as a version trained without the changes, and within noise on hallucination, general coding and traditional machine learning. That is an internal evaluation; no outside group has checked it.

## Why the company gives

The argument rests on what the post calls compute multipliers: algorithmic improvements that let a model do the same work with fewer chips. A medium one might halve the chips needed to reach a given capability, and three of them together divide the demand by eight. Chips come from a few factories and are hard to move. Ideas are not. McCandlish writes that a multiplier that once took human researchers more than a year to find "might now be found by a state-of-the-art AI model in hours".

He lists three risks if multipliers become easy to find. Dangerous models could spread, since controls on bioweapon or cyberattack requests mean little if a user can build a model without them. Progress could outrun human oversight if models find the improvements that build the next models. And China could close the gap: he puts US labs "rarely more than six to 12 months" ahead of the best Chinese models. A separate Anthropic post on distillation says its new defences cut the data harvested by distillers by around 90 to 99 percent, which is the company's early estimate. The post argues that a lab able to use Claude to find its own improvements would no longer need to copy Claude's answers at all.

The company's other statements point the same way. A November essay by Dario Amodei proposes a legal waiting period, perhaps 60 to 90 days, before a frontier model may be used to improve the next one, and describes Anthropic's own experiment of 14 days. It also reports that Anthropic delayed the pretraining of its next model by at least six weeks, from November to January, to improve weight security and alignment. McCandlish repeats that Anthropic would prefer laws binding every frontier developer, itself included.

## The objections

McCandlish wrote that "We expect this approach to be unpopular." TechCrunch reports that the response bore him out. The AI engineer Tejas Kumar counted 374 responses on X, Hacker News and Reddit and found 291 against and eight in favour. A tally of that kind measures the loudest reaction, not customers' behaviour, and no one has yet shown any effect on subscriptions.

The critics make three separate arguments. The first is competitive. Epic Games chief executive Tim Sweeney called the decision "absolutely not a safety feature", and David Sacks wrote that "Once that frame is locked in, every anti-competitive move becomes a safety measure by definition." The second is about concentration. Business Insider quotes Hugging Face chief executive Clem Delangue: "I believe it's a very bad decision that makes the world much more unsafe by accelerating concentration of extreme power and capabilities into fewer hands." The third targets the exemption. The commentator Mark Krestchmann wrote that "Recursive self-improvement is apparently a grave existential threat to humanity, unless it's happening inside Anthropic's own offices."

The post answers the third point directly. Its internal research models carry no such limits, and McCandlish says why: "When our models help us find a compute multiplier, we can guard it, test the models we build with it, and slow down if we need to. When a released model helps someone else find one, we can't do any of that." Anthropic's own account of its research makes the exemption concrete. A page from its Institute says the company is "delegating a growing share of AI development to AI systems themselves", and that its engineers on average ship eight times as much code per quarter as they did in 2021 to 2025. Both sides of the argument can cite that page.

Trust is the other open question. McCandlish acknowledges that in June the company launched a safeguard that weakened Claude's responses without telling users, which he now calls "the wrong choice", and that suspicion of sabotage is "partly our fault". It was changed to fall back visibly to an earlier model. The new blocks are visible from the start, but he warns that they "won't be perfect" and may flag work the company did not intend to block.

## What remains unsettled

Several things cannot be read from the sources. The blocks apply to a model not yet released, so no one outside Anthropic has measured how often they fire or what they catch. The claim that training changes slow research skill without harming other work rests on the company's own evaluation. Whether a block on public models slows a rival in practice depends on how much of the same help is available from other labs and open models, which neither the post nor the critics quantify. And the legal route Amodei favours does not exist yet; the restrictions are, in the company's words, voluntary.

The postdoc ended his post with a remark that fits the day. "There's no moral of the story," he wrote, adding that he has "zero loyalty to any of the AI providers and know they can stop working at any time."

## References

- Amodei, D. (2026). *We Must Pace the Frontier, Part 2*. https://darioamodei.com/post/we-must-pace-the-frontier-part-2
- Anthropic (2026). *Strengthening our defenses against distillation attacks*. https://www.anthropic.com/news/distillation-defenses
- Anthropic Institute (2026). *When AI builds itself*. https://www.anthropic.com/institute/recursive-self-improvement
- Dickerson, T. (2026). *A new tech backlash is erupting over Anthropic's latest Claude safeguards: 'Very bad decision'*. Business Insider. https://www.businessinsider.com/anthropic-claude-ai-safety-backlash-distillation-china-model-training-2026-12
- f6v (2026). *Tell HN: Opus 5.5 refuses to work on any "biology-adjacent" code*. Hacker News. https://news.ycombinator.com/item?id=50968353
- Ha, A. (2026). *Is Anthropic restricting AI research for safety — or to 'kneecap' its competitors?* TechCrunch. https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/
- McCandlish, S. (2026). *Expanding our safeguards on AI research*. Anthropic. https://www.anthropic.com/news/expanding-safeguards-ai-research
