+++
title = "Google's introductory Gemini 4 prices double on 1 December"
description = "Google's Gemini 4 Carbon and Argon list prices rise from $2 and $10 to $4 and $20 per million tokens on 1 December, ending a three-week introductory rate. In the same week, users of Google's Antigravity coding agent measured a fourfold quota charge nobody had announced. Both changes land on developers who budget in tokens."
tags = ["business", "tools"]
date = 2026-11-30T03:12:00+01:00
draft = false
+++

On 26 November a developer who posts as mascarenhas ran the same job twice from a Fedora 45 machine, once on version 1.5.16 of Google's Antigravity command-line agent and once on 1.5.17. He used a custom agent on Gemini 4 Neon and wrote down what each run took from his weekly quota. On 1.5.16 a percentage point of the weekly allowance covered about $6.00 of API-equivalent usage. On 1.5.17 it covered $1.50. The ratio was 4.001. The token counts were nearly the same, 740 input and 2,441 output tokens on the old version against 737 and 3,066 on the new one, so the usage had not grown. The price per token had.

He filed it as a regression. The next day a maintainer closed the issue with the words "This is intentional, not a regression," and explained that custom-agent conversations "are billed as custom-agent requests, which draw quota at a higher rate than the default agent." The reply collected about 520 thumbs-down reactions.

## The rate that ends on 30 November

The Antigravity change was quiet. The one on Google's Gemini API pricing page is printed in plain sight. Gemini 4 Carbon, the company's most capable reasoning model, became generally available to paying developers on 10 November. The changelog entry that day called the price "introductory": $2.00 per million input tokens and $10.00 per million output tokens "through November 30, 2026". The pricing page now states the next step for both Carbon and Gemini 4 Argon. From 1 December, input costs $4.00 and output $20.00, and the discounted cached-input rate goes from $0.10 to $0.20. The batch and flex tiers move from $1 and $5 to $2 and $10, and the priority tier from $3.60 and $18 to $7.20 and $36. Every line doubles.

Two other models in the family are not on that schedule. Gemini 4 Neon is listed at $3 and $15 and Gemini 4 Hydrogen at $1.50 and $7.50, with no end date on either. So from 1 December Carbon and Argon cost more per token than Neon, the reverse of the order before it.

## What a token buys

A per-token price says little about a bill, and Google's own documentation says so. Carbon, it states, "spends more thinking tokens per turn than Argon on complex tasks," and thinking tokens are billed as output. The migration guide tells developers moving from Argon to keep the thinking level at its default of medium unless a workload needs more. When Google announced Carbon's general release, it described Argon as the "ideal choice for the majority of software engineering and knowledge work," and Carbon as built for tasks "that test the limits of a model's intelligence." Google also claims lower cost per task than the next best external model on the benchmarks it named. Those figures are the company's own, and nothing on the page says whether they assume the introductory price.

That matters for the arithmetic. A team that moved a workload from Argon to Carbon in November paid the same rate per token and more tokens per turn. From December it pays double the rate on top of that. Neither the price sheet nor the documentation states what the combined effect is for a given workload, and that is the figure a budget needs. The only way to find it is to run the workload on both models and read the meter.

## The meter inside the product

The Antigravity thread shows the other half of the problem. Many developers do not pay for tokens at all. They pay a subscription that gives them a weekly allowance and a five-hour allowance, and the number of tokens behind one percentage point is not published. A change in that exchange rate cannot be seen on a price page. It shows up as a gauge that moves faster.

That is what the thread's later posts describe. One user wrote that the five-hour limit drained in 45 minutes instead of the usual four to five hours. Another reported ten minutes. Several wrote that the change appeared in no release note, and one linked an open letter asking Google to announce quota changes before they take effect. A user on a Windows machine saw a burn about 1.05 times normal rather than four times, and a tester on an Enterprise Plus project found custom and default agents drawing the same allowance per token on version 1.5.20. The sample sizes are small, and the effect may depend on plan, platform and version. The maintainer's statement confirms that custom agents draw quota at a higher rate. It does not give the rate, and mascarenhas's 4.00 is one person's measurement on a consumer plan.

The maintainer's advice was to run without the `--agent` flag and to put instructions in AGENTS.md, GEMINI.md or skills instead. Such a workaround is possible only because the default agent's rate stayed the same. The price of the feature moved while the feature was unchanged.

## Two ways a price moves

Together the two events show how developer costs change in this market. One change is announced weeks ahead on a price page, with a date, and applies to a named product. It is the more honest of the two, and it still lands on a team that built a workflow while the rate was low. The other is a multiplier inside a client tool, found by someone with a spreadsheet, confirmed by a maintainer after the fact and, on the evidence of the thread, missing from the release notes.

Neither is unusual. Introductory prices exist to draw usage, and a vendor is free to end them on the date it printed. A bill that rises because usage rose is a different matter from one that rises because the vendor changed the rate, and a subscriber has no instrument for telling them apart. One user in the thread asked how anyone is meant to budget if token pricing can change without warning. On 1 December the first of these prices doubles on a date Google wrote down in advance. The second can change again with no date at all.

## References

- Google. (2026). *Gemini Developer API pricing*. https://ai.google.dev/gemini-api/docs/pricing
- Google. (2026). *Gemini API changelog*. https://ai.google.dev/gemini-api/docs/changelog
- Google. (2026). *What's new in Gemini 4 Carbon*. https://ai.google.dev/gemini-api/docs/whats-new-gemini-4-carbon
- Google. (2026). *Gemini 4 Carbon is now available*. https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/
- mascarenhas et al. (2026). *agy acp --agent custom-agent consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16*, issue 1890, google-antigravity/antigravity-cli. https://github.com/google-antigravity/antigravity-cli/issues/1890
