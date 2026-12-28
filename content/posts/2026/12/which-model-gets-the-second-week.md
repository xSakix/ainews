+++
title = "Which model gets the second week?"
description = "Jeremy Cai tracked which new models kept his coding work after launch. His logs also show what happened to finished changes when his AI output doubled."
tags = ["tools", "models", "essays"]
date = 2026-12-28T04:06:13+01:00
draft = false
+++

On 12 November, one model produced 87% of the AI output in Jeremy Cai’s logs. A day later, its share was 9%. Opus 5.5 would recover some ground over the next few days. It would never again do the largest share of his work. On a weekly chart, the handover looks quite gradual.

Cai had enough records of his coding tools to reconstruct that handover day by day. He could see which model produced each portion of the text that his tools recorded. He could also look at which changes made it into his projects. The two records tell different stories about a developer who likes trying the latest release.

He started with 18 major models that came out between late April and late November. Nearly every maker could count on his attention. He tried 17 of the 18 within three days. A developer who gives a new arrival most of a day’s work might have found a better tool. He might also be spending the day finding out what it can do. From the first few sessions, even the person doing the work can have trouble distinguishing those explanations.

## Coming back

The distinction became visible in the second week. Four models did at least half of Cai’s work during their second week, measured by their share of output tokens. All four still had more than half in week four. None of the other models did. A lower threshold broadened that group only slightly. Just five models still did at least a fifth of his work by their fourth week.

For Cai, there was a simple difference between the two decisions. Trying something new was almost automatic. Coming back meant choosing it again over a tool that already worked. Across the 18 models, the correlation between the first and fourth weeks’ shares was 0.45. Using the second week instead raised it to 0.90. He found the pattern after looking at the data. A small sample from one enthusiastic user offers no assurance that it will predict his next choice, much less another developer’s.

Some changes of allegiance disappear altogether if the unit of analysis is the provider. Neon did 18% of his work in its second week and 42% in its fourth. It had to displace Hydrogen, which had appeared six days earlier. Both came from Google. To a developer that was a change of tools. To someone counting customers by company, the same person kept coming back.

A much larger study illustrates the difference between returning at all and giving a model most of the work. Malika Aubakirova and colleagues analysed more than 100 trillion tokens of usage through OpenRouter. Some early groups of Gemini 2.5 Pro and Claude 4 Sonnet users were unusually persistent. Roughly four in ten were still using those models five months later. A person who returned once could count toward retention even while sending almost every task elsewhere. Cai’s measure would register the loss of that work.

## What changed with the model

In eight of the ten weeks when Cai’s leading model changed, his leading coding application changed too. He used Hydrogen and Neon almost entirely through Antigravity. Most of his Opus 5.5 output came through Claude Code. The application determines which agents, defaults and limits the developer encounters. The logs show which combination he chose. They cannot say how much of his preference belonged to the underlying model.

The 2026 Stack Overflow developer survey gives a reason to take that distinction seriously. Coding assistants and agents were the most commonly reported use of AI, ahead of general-purpose chatbots. For a developer spending hours in a coding application, switching involves the environment in which a task is assigned and checked. Cai describes the cost as learning all over again where a model tends to cut corners and how much explanation a task needs.

One comparison let him follow a switch past the point where the model finished writing. He counted the five weeks before his move to Gemini 4 and the five weeks after. The number of output tokens rose 102%. The count of commits fell 12%. The number of pull requests that he merged went from 567 to 569.

Those totals do not establish that the models were equally productive. Two merged changes can represent very different amounts of work. In one week Cai merged 413 requests and in another he merged two. The work itself may have become harder, and the tools may count tokens differently. What surprised him was that he had seen the increase in activity without noticing how little the count of accepted changes had moved.

His early records also have gaps. May and June together contributed less logged activity than his busiest day in November. Some earlier Claude Code and cloud sessions are missing. Dropping GPT-5.5, whose share may therefore be overstated, weakens the correlation slightly. The second week still tracks the fourth much more closely than the first week does.

At the end of his accounting, Cai had another promising new model on his hands. Opus 5.6 had already produced 70% of his output in its first five days. A few weeks earlier, DeepSeek V4.1 Flash had produced 61% in its first week. By week three he had stopped using it. The logs for Opus had yet to reach the part of the story that distinguished the two.

## References

- Aubakirova, M., Atallah, A., Clark, C., Summerville, J., & Midha, A. (2026). *State of AI: An Empirical 100 Trillion Token Study with OpenRouter*. https://arxiv.org/abs/2601.10088
- Cai, J. (2026). *New Model Decay*. https://jeremycai.com/writing/new-model-decay
- Stack Overflow (2026). *Developer Survey: AI*. https://survey.stackoverflow.co/2026/ai
