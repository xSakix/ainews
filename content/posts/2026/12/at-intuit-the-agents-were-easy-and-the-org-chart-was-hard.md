+++
title = "At Intuit, the Agents Were Easy and the Org Chart Was Hard"
description = "Intuit's chief technology officer says that moving about 10,000 builders to agent-driven development caused a \"riot\" among its best engineers, and that the fixes landed on the org chart. The gains are Intuit's own figures, and a 17 percent layoff in the same year makes the cost harder to read."
tags = ["business", "agents"]
date = 2026-12-08T03:11:03+01:00
draft = false
+++

Early this year some of Intuit's best software engineers sent their boss the same message. "Listen, my entire identity is associated with writing code," one of them wrote, as Alex Balazs, the company's chief technology officer, remembers it. "And so if I start working this way, I lose my identity."

Balazs has been at Intuit since 1999. He rose to senior vice president as an engineer, not a manager, and he still takes defects off the sprint backlog himself. The messages arrived after he had told the people who build TurboTax and QuickBooks to work with coding agents from the first commit. His account, given to Fortune and published on 3 December, is one of the more candid descriptions yet from a large company of what that change did to the people in it.

## What Intuit changed

Fortune dates the switch to late February or early March, after Anthropic released new coding models in November 2025 and February. Intuit calls the result agent-driven development. Balazs put the change plainly: "Instead of coding agents helping humans write code, it was about humans helping coding agents write code." According to Chris Kasten, then Intuit's chief architect, about 5,000 of its roughly 10,000 builders were trained on Anthropic's coding agent in the first week.

The first friction came at code review. Kasten told Fortune in October that Intuit's first AI review agent flagged every section of every change, which on a large generated change could mean hours of reading. The principal engineers whose approval code needs before it ships "were basically rioting, so to speak," he said, and he quoted their complaint: "All I'm doing is reviewing PR reviews. I'm not getting to actually go build."

Intuit's fix was to have engineers write their own review skills, small plug-ins for the review tools, and then publish the best of them as one set for the whole company. The review agents now point a reviewer to the few things that need a person. Marketers pushed back too, over handing agents the choice of customer cohorts and the setup of A/B campaigns. "This is what I do," Balazs recalls them saying. "This is my job. So what do I do?"

Balazs says the standoff was short. "In a matter of probably two months, most people basically either opted in and said, 'Yes, I understand, and this is the way I need to work.' Or they opted out." Those who opted out left, and he calls the number "remarkably small", fewer than he had feared, though he gives no count. Kasten also left, voluntarily by Balazs's account, and Balazs split the chief architect's job instead of filling it again. The platform teams Kasten ran now report to Balazs, and a new chief architect, Kumar Sricharan, has a background in AI more than in software. Balazs says the company needs "broader spans and flatter organizations."

## The numbers Intuit offers

Intuit has published figures, which Fortune relays as the company's own. In the 90 days after the switch, code moved from first commit to merge 40 percent faster, and the rate of changes that broke something fell 31 percent. Intuit gave those numbers to investors at its September investor day. At the same event it said its AI investments on its technology platforms were "paying off at a 4x rate", including 85,000 developer days saved.

The method behind the second claim is the part to read closely. Fortune reports that Intuit gets the figure by converting gains such as faster pull-request merges into equivalent developer days, measured against a baseline that resets every 1 August. It is an estimate built on a model, not a count of days. Intuit has also built what it calls a Builder Productivity Index to answer whether the company is "actually delivering more off the Jira backlog or just producing more coding faster." No result from that index has been published.

Two other facts sit beside the gains. In May, Intuit cut about 17 percent of its workforce, roughly 3,000 people, in what chief executive Sasan Goodarzi described in an internal memo as a move to simplify the company's structure and focus on AI, according to Reuters as cited by Fortune. Fortune does not say how many of those jobs were engineering jobs, and nothing public connects the cuts to the productivity figures. And Anthropic, whose agent Intuit uses and whose staff worked alongside Intuit's teams, is also the source of the research that Fortune uses to explain the pattern.

## Attention as the bottleneck

That research is Anthropic's study of its own workforce, published on 16 October by Nathan Wilmers, Regina Catipon, Maxim Massenkoff and Peter McCrory. It draws on internal employment, usage and survey data and on 17 employee interviews. Its finding is the one Balazs reached from the other side: as agents speed up, human attention limits the output. Around 80 percent of the time in interactive agent sessions was spent waiting for a person. Reading everything the agents wrote would take even non-technical employees more than half a work week. The share of staff sessions given to what the authors call meta-work, building skills, reviews and monitors for other agents, rose from 10 percent in fall 2025 to 22 percent in spring 2026. In the April survey, 20 percent of respondents described their role shifting from doing the work to managing agents.

The authors are looking at their own employer, which is the strength of the data and the limit of the conclusion. Anthropic is not a typical workplace, and the study says that its junior technical hiring shrank at the same time.

Balazs applied the same logic to himself. He has his leaders keep AI notes of their meetings and uses AI to decide where in his organization to look. "Human attention is finite and AI attention is almost infinite, right?" he said. His managers first asked whether this was over-inspection. His answer was that the number of things he inspects went down.

## A smaller bet at Lyft

Fortune published a second account the same day, from Lyft, where chief executive David Risher set the limit before the work began. He wanted a new product launched in the second quarter of next year instead of the second half. The engineers returned with a plan that had 30 or 40 people on it. Risher sent it back. "You get six engineers," he said. "That's the new constraint." Lyft has not said what the product is, the launch date has moved to May, and the project is still pending. Risher says the goal is an app built in half the time with a tenth of the people, and he credits Lyft's turnaround to pricing, driver pay and wait times, not to AI.

What he told the team about the risk is the detail that echoes Intuit. The chief technology officer, Senthil Padmanabhan, came back from the team with a question that Risher paraphrases, with a warning that he is exaggerating a little: if they do not get it done, can he tell them they are not going to be fired? "Absolutely they are not going to be fired," Risher said he answered. The project is graded on what the team learns, he said, not on ship or die.

Both accounts come from executives talking to a reporter, about experiments that are months old. At Intuit the people who opted out are a number nobody has given. At Lyft the six engineers have not yet delivered. What the two have in common is the one thing neither company has measured: what the engineers who stayed now do with their days.

## References

- Lichtenberg, N. (2026). *How Fortune 500 software giant Intuit rebuilt jobs around AI agents, and moved past a standoff*. Fortune. https://fortune.com/2026/12/03/intuit-ai-agents-riot-jobs-fortune-500-cto-alex-balazs/
- Lichtenberg, N. (2026). *'You get 6 engineers': Lyft's CEO sent back a plan with up to 40 people, told his team to use AI, and promised nobody would be fired*. Fortune. https://fortune.com/2026/12/03/lyft-ceo-david-risher-six-engineers-ai-nobody-fired/
- Wilmers, N., Catipon, R., Massenkoff, M., & McCrory, P. (2026). *How employment is changing at Anthropic*. Anthropic. https://www.anthropic.com/research/employment-at-anthropic
