+++
title = "AI Touches Most Jobs but Rarely Most of a Job"
description = "Google's second usage study, drawn from 60 million Gemini interactions in September 2026, finds that 250 work activities carry nearly three-quarters of work-related AI use. Those activities appear in about 78% of occupations, yet fill half or more of a job in only 11%. The authors call it steady augmentation; what the data cannot show is whether anyone is more productive."
tags = ["business", "research"]
date = 2026-12-18T03:20:58+01:00
draft = false
+++

At ten past six in the evening an electrician is standing in a plant room with the panel door open. A pump on the third floor of the building has tripped its breaker twice that week, and the tenant wants a report before the weekend. He photographs the nameplate, types the model number into his phone and asks what the motor should draw at full load. Then he asks for the clause in the local code that covers the disconnect he can see. On the van's tailgate he dictates three sentences about what he found and asks for a tidy maintenance note. The whole exchange takes eleven minutes. The other seven hours of his day involved no AI at all.

*The scenes that open and close this article are illustrations; the people in them are invented.*

On 15 December Google's AI & Economy program published a preprint that describes people like him in numbers. The paper, "Useful, Ubiquitous, Uneven", is the second edition of ATLAS, a study that maps how people use Google's AI products to the official lists of jobs and activities that economists work with. Its summary sentence is that AI "touches most jobs, but rarely most of a job". The authors are Google researchers, among them James Manyika, and the preprint has not been peer reviewed. It thanks Diane Coyle, Michael Spence and David Autor for reviewing it, and that review is not the same as a journal's.

## What was counted

The sample is 60 million de-identified interactions from September 2026, four times the 15 million of the first edition, which appeared in July. They come from the Gemini app, from Google's AI Mode in Search and from the Gemini API in 151 countries. Personal details are removed first. A classifier, Gemini 3.1 Flash Lite, summarises each conversation and sorts it into work or non-work. Google DeepMind's clustering tool then maps the work conversations onto O*NET, the US government's catalogue of occupations and their tasks, and onto the International Labour Organization's occupation codes. No analysis covers a segment with fewer than ten users.

Work is the smaller part of the picture. Nine in ten conversations concern something else. Learning is the second-largest category, at 16.9% of all conversations, behind leisure and ahead of work, at 9.7%.

## The shape of a job

O*NET breaks occupations into tasks that belong to one job, and also into 2,083 detailed work activities that cross job boundaries, such as "write advertising or promotional material" or "analyze business or financial data". Using the second list, the authors find that 250 activities, 12% of the list, account for 73.2% of work-related AI use. Those 250 appear in 722 of 923 occupations, or 78.2%. Yet in only 10.8% of occupations do they make up half or more of the job's activities. The most common ones read like a desk: writing promotional material, modifying software, designing websites, building financial models, preparing contracts and compliance documents, translating, entering data.

The study also finds that use is spreading. Some AI use now shows up in 1,858 of the 2,083 activities. The occupations with the most use per worker, which include software developers, produced about 69% of work conversations in the first edition and about 63% in this one. The authors read that as "steady diffusion rather than sudden, wholesale upheaval". The activities that nobody uses AI for are the ones tied to few occupations: a median of four, against seven for the activities that see use.

White-collar occupations generate around 90% of work-related use. Physical and manual occupations generate just under 10%, with skilled trades, the electricians, plumbers, carpenters and mechanics, contributing 5.9%. Those groups hold 56.9% of the world's jobs, so their share of use is less than one-seventh of their share of employment. Service and sales work is thinner still, 1.9% of use against 17.9% of employment. The paper reports that the trades use AI for diagnosing faults, checking part specifications and safety codes, and drafting maintenance reports.

## What the data cannot say

The authors list their own limits at the start. The logs show what people asked, not whether the answer helped, and telemetry alone "cannot directly capture user intent, productivity outcomes". The sample leaves out enterprise Workspace accounts, Vertex AI, paid API use, AI Overviews, NotebookLM and agentic use, so corporate use may be understated. Classification by a model carries error, and the error grows at the finest level of detail. Comparisons with the first edition are sensitive to the larger sample and to a change of model endpoint, which is why the paper compares coarse aggregates only. In a footnote the authors add that, by their best approximation, neither the share of a job's tasks that AI covers nor the amount of work it does from start to finish has risen substantially since the first study.

That reservation matters for how to read the headline. Broad and shallow describes a count of conversations in one company's products. It does not say how much of a job's value those conversations carry. A single well-aimed query can matter more than a hundred idle ones, and the study has no way to tell them apart.

It does fit earlier work. Microsoft researchers, using 200,000 Bing Copilot conversations, reported in 2025 that "most occupations have information work components" and that AI applicability cut across sectors. Google's first edition, drawn from April 2026 data, found the same breadth and the same shallowness. Two companies' logs pointing the same way is more convincing than one, though both are logs from their owners' products.

## The same year, a different measurement

Worker surveys do not describe a thin slice. A Perceptyx survey of 1,378 employed adults in North America, Europe and Australia, fielded in October and released on 8 December, found that among employees with the most positive experience of AI, 68% worry that using it will make others value their work less. Among other AI users the figure was 42%. Fewer than four in ten AI users said their organisation clearly explains how AI will affect their job. Of executives, 62% said their organisation has explained what AI means for roles, but only about a quarter of individual contributors agreed. This is a vendor survey, reported here second-hand through HR Dive, and it does not publish its subgroup sizes.

The two sources measure different things, and the distance between them is the story. If AI covers a small part of most jobs, then anxiety can run well ahead of what the software does. It can also reflect that a small part is enough to change who gets credit for the work.

## Reach, not depth

The paper's most surprising number is about geography, not jobs. Over 90% of the differences between countries come from how many people use AI each week per capita, not from how much each user does. The top fifth of countries has 26 times the weekly users per head of the bottom fifth, while the people who do use it differ in conversation volume by only 1.3 times. Limiting the comparison to people with internet access reduces the gap from 26 times to 7 times. In the bottom fifth of countries, 28% of residents are online and basic mobile data costs 7% of monthly income. Adults aged 18 to 34 use AI at twice the per capita rate of those aged 45 to 64.

The authors close by saying that the data support "steady task augmentation rather than sudden displacement". They also say that only longitudinal and experimental evidence can show whether time saved becomes productivity, or how reliance on AI reshapes skills, careers and wages.

The electrician in the plant room never sees any of this. He closes the panel, copies the note into the building's log and drives home. Tomorrow he will wire a sub-board by hand. The study counts his eleven minutes as work-related AI use, and it counts correctly. It has no column for the other seven hours.

## References

- Abi-Rafeh, R., Aimard, G., Chen, Y., Codreanu, M., Iscenko, Z., Levine, J., et al. (2026). *Useful, Ubiquitous, Uneven: Findings from Google's AI & Economy ATLAS 2.0*. https://arxiv.org/abs/2612.24667
- Iscenko, Z., Strand, S., Chen, Y., Aimard, G., Codreanu, M., Sampathkumar, V., et al. (2026). *Google's AI & Economy ATLAS v1.0: Mapping Gemini Usage in the Economy*. https://arxiv.org/abs/2608.00038
- Kalser, L. (2026). *Employees worry leaders will give AI the credit for their work, survey finds*. HR Dive, 17 December 2026. https://www.hrdive.com/news/employees-worry-leaders-will-give-ai-the-credit-for-their-work-survey-find/886215/
- Tomlinson, K., Jaffe, S., Wang, W., Counts, S., & Suri, S. (2025). *Working with AI: Measuring the Applicability of Generative AI to Occupations*. https://arxiv.org/abs/2507.07935
