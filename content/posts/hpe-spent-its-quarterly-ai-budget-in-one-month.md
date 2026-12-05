+++
title = "HPE Spent Its Quarterly AI Budget in One Month"
description = "HPE's Hybrid Cloud division says it used up its first-quarter token budget within a month and is on course to double its annual allocation. The account joins Uber, Accenture and others, and shows that companies can see the bill before they can say what it bought."
tags = ["business", "agents"]
date = 2026-12-05T03:13:28+01:00
draft = false
+++

"We are so far out of scope of that budget right now that in the first month of Q1, we have already exceeded the budget for Q1." Cheri Williams said this to a reporter from The Register at the HPE Discover conference in Barcelona this week. She runs Private Cloud and Flex Solutions at HPE, a division of 5,000 people, and she was describing what happens to a plan drawn up for a fiscal year when the people it covers start using AI agents. The company's first quarter of fiscal 2027 began in November. By her account, the division is heading for at least twice its token budget by the end of the year.

Williams declined to give the size of the budget, citing confidentiality, so the overrun cannot be turned into dollars. What the interview does show is how the overrun happened. Every employee in the division uses AI. HPE wants its research and development organisation to become "agentic-first", with AI agents orchestrating work across product, engineering and testing while people set goals and carry accountability. "So we're spending a lot of tokens," Williams said, "but none of it is all coordinated and aligned."

## A pattern with dates on it

HPE is the newest entry in a list that has been growing since spring. In April, Uber's chief technology officer told The Information that the company had already used up its Claude Code budget for 2026. A month later, Uber's chief operating officer, Andrew Macdonald, said in an interview that he could not draw a line from the extra spending to shipped product. "That link is not there yet, right?" he said, adding that he could not say the company was producing "25% more useful consumer features". Business Insider reported that Uber's chief executive had said, on an earnings call that month, that the company was slowing hiring to offset its AI investment.

In October, 404 Media reported that Accenture had told many employees it would spend only $29 a month per person on Claude, even though some of them had been spending as much as $1,000. The Register's HPE story adds two more cases from earlier reports that this article did not open: Walmart replaced unlimited agent use with token allowances, and Booking.com introduced tiered spending controls. The Register also notes that Accenture now requires extra consumption to be tied to project budgets.

Between those events, a research team put numbers on the question Macdonald had raised. On 10 November, researchers from JetBrains, Carnegie Mellon University and the University of California, Irvine posted a preprint that linked five weeks of coding-agent token use to the commits of 404 JetBrains engineers. Token spend varied mostly between people, and the same people stayed the heaviest users. Among weeks with similar commit counts, spend at the 90th percentile ran 39 to 240 times that at the 10th. Within one engineer, doubling spend went with about 10 percent more commits. The authors, who have not been peer reviewed, recommend using token spend for resource accounting and little else.

Read together, these reports describe a budget problem and a measurement problem at once. A department can see the bill. It has much more trouble saying what the bill bought.

## Where the tokens go

Williams offers a partial answer from inside the company. Experiments are often cheaper in the public cloud, she said, but moving into production exposes a business to what she calls "the tokenomics challenge". Many users, she said, are "asking more questions, putting more prompts in, trying to get a better email or a better deck or whatever", and engineering work done with AI adds to the load. She counted herself among them.

She also made an argument about what to count. A model can produce something that is wrong, she said, and then "multiple humans are involved in checking that and rerunning it and rerunning it". So the measure she wants is "the cost of the outcome", which covers the whole chain of work and not only the tokens. HPE says it measures value through shorter development and testing cycles and faster defect resolution. The article gives no figures for either, so the company's own gains remain a claim.

## What HPE is building in response

The company's answer is to route work. Williams said HPE built a router on top of its Intelligent Model Routing capability in Private Cloud AI, which sends each model request to the place that suits it best economically. The same tool lets administrators attribute spend to a user, a group or an organisation. HPE is identifying heavy users and looking at which tasks burn the most tokens, and it plans to move more work to open models on its own private cloud. The company did not name the model providers it uses now.

The same capability is a product. On 1 December, ahead of the Barcelona event, HPE announced hybrid model routing for Private Cloud AI, due in the first quarter of 2027 and based on Nvidia's NeMo Switchyard library. According to HPE, it estimates token costs against budgets and rate limits before it directs a request, and it reports consumption by workload, team, application or agent. Token-based metering and billing for internal chargeback came in the same announcement. HPE sells the infrastructure that these customers are being told to run, so its account of the problem and its product line point the same way, a conflict that readers should keep in mind.

## No silver bullet

There is a way to end the overrun at once, and Williams named it before she was asked. "There's no silver bullet," she said, "unless we cut people off, which is not the intent of what we want to do." Operationalising AI will be critical over the next 12 to 18 months, she added, because the work is moving from experiments into production while a lot of experimentation continues. She said it about one month into a fiscal year that has twelve.

## References

- 404 Media (2026). *Accenture Tells Employees They Can Now Spend Only $29 on Claude Per Month*. https://www.404media.co/accenture-tells-employees-they-can-now-spend-only-29-on-claude-per-month/
- Agarwal, S., Lvova, O., Sergeyuk, A., Serova, A., Bryksin, T., Zimmermann, T., & Vasilescu, B. (2026). *The AI Era's Lines of Code? A Case Study on What an Engineer's Token Spend Measures*. https://arxiv.org/abs/2611.13396
- Bharade, A. (2026). *Uber's COO says it's getting harder to justify the money spent on AI tokenmaxxing*. Business Insider, via Yahoo Finance. https://finance.yahoo.com/sectors/technology/articles/ubers-coo-says-getting-harder-050841491.html
- Kunert, P. (2026). *HPE Hybrid Cloud biz burns through quarterly AI budget in a month*. The Register. https://www.theregister.com/ai-and-ml/2026/12/04/hpe-hybrid-cloud-biz-burns-through-quarterly-ai-budget-in-a-month/5314206
- Robinson, D. (2026). *HPE gives private AI agents tighter reins and a spending limit*. The Register. https://www.theregister.com/on-prem/2026/12/01/hpe-gives-private-ai-agents-tighter-reins-and-a-spending-limit/5313652
