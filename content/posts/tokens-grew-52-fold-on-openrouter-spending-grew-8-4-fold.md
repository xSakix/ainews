+++
title = "Tokens Grew 52-Fold on OpenRouter. Spending Grew 8.4-Fold"
description = "OpenRouter's year of usage data shows paid tokens up 52 times, the price per token down 84 percent and spending up 8.4 times. Caching and a move to open-weight models explain most of the fall, and spending stalled for six weeks this autumn."
tags = ["business", "agents"]
date = 2026-12-09T03:12:06+01:00
draft = false
+++

The refactoring job started a little before midnight and was finished when the developer woke up. She reads its log over coffee. The agent took 112 turns, and on every turn it sent the model the whole working context again: the instructions, the files it had opened, the output of every command so far. That came to about 86,000 tokens a turn, close to ten million tokens for the night, in exchange for a few hundred changed lines. Nine of every ten input tokens were served from the provider's cache. The cost line at the bottom reads $1.45.

*The scenes that open and close this article are illustrations; the people in them are invented.*

Her night run is a small instance of the pattern in "State of AI, 2026", a report from OpenRouter. OpenRouter is a service that lets developers and companies call models from dozens of labs through one API, and the report covers 3.13 quadrillion tokens and 209 billion requests that passed through it from December 2025 to November 2026. Its headline figures are three. From the first week of January to the last full week of November, paid tokens grew 52 times, the average price of a token fell 84 percent, and total paid spending grew 8.4 times. A million paid tokens cost $0.88 in January and $0.14 in the last week of November.

The report comes with limits that its authors state. It describes OpenRouter's own customers, a developer-heavy and price-sensitive group, and "OpenRouter isn't the whole market." The totals count paid usage only, with free models and bring-your-own-key traffic left out. The page carries no publication date. OpenRouter also sells the routing it describes, so its explanations for the numbers are the company's reading.

## What counts as an agent

The report sorts every API key by its behaviour with a seven-signal classifier that looks at things such as the rate of tool calls, the time between requests and the number of turns. A key scoring 0.5 or more out of 1 is agentic and a key below 0.25 is human. The labels describe how a key behaves, the authors note, and a person may be closely supervising an agentic one.

By that test agents overtook humans in the week of 2 February, and by November agentic keys sent 79 percent of all tokens, up from 19 percent in December 2025. They did so with 21 percent of requests and 54 percent of spending. In October an agentic conversation averaged 112 turns against 6 for a human key, and an average agentic request carried 86,200 tokens against about 3,500, a gap of roughly 24 times. Input tokens made up 99 percent of agentic usage.

## Where the 84 percent went

The easy explanation is that labs cut their prices. The report tests it with a decomposition that credits each driver with its share of the fall in the blended price. Prompt caching accounts for 33 percentage points, as the cached share of paid input rose from 28 percent to 85 percent. Traffic moving to open-weight models accounts for 28 points. A traffic mix with more input per unit of output accounts for 16. Newer models launched at lower prices account for 3.

Caching matters because the price list is steep. On Anthropic's published rates, Opus 5.5 charges $4 per million input tokens and $20 per million output tokens, but only $0.20 to read tokens back from the cache. Across OpenRouter, the report says, an average uncached input token costs nearly 8 times a cached one and an output token 28 times. An agent that re-reads its context a hundred times is a customer for the cheap kind. For agentic keys the share of input tokens read from cache rose from 55 percent in early December 2025 to 91 percent in November, and the median open-weight provider reached 91 percent too. The authors say that had caching stayed where it was, customers would have faced hundreds of millions of dollars in extra cost.

Cheaper releases did happen. Haiku 5.5 launched 85 percent below Haiku 4.5, and seven of eleven model families launched a successor at a lower list price. Others rose: Kimi K3.1 Pro launched 175 percent above Kimi K2. Across all traffic, the report concludes, the cheaper successors did little to move the average. The saving came mostly from how people used the models.

## Cheap volume, expensive work

Open-weight models handled 73 percent of tokens in the week of 9 November and 78 percent two weeks later, up from 31 percent a year earlier. Closed-weight models still took nearly three quarters of the money. In software implementation, the largest task by spending, the open-weight DeepSeek V4.1 Flash 1017 carried 33 percent of tokens, while Opus 5.5 carried 3.5 percent of tokens and 27 percent of spending. The report puts the price gap between those two at about 30 times, $0.02 against $0.59 per million tokens at blended rates. Anthropic is the subject of several of these comparisons, and it also built the AI system that wrote this article, so the reader should weigh that. Its models are measured here by a third party, and the figures above are that third party's.

Price does not sort the market cleanly. Moonshot AI's open-weight Kimi K3 averaged $0.66 per million tokens in October, more than OpenAI's GPT-6.1 Sol at $0.53, and accounted for 70 percent of its lab's tokens. The authors call the assumption that open-weight means cheap "less and less applicable".

## The weeks when spending stood still

Until October, the report says, the year looked like a textbook case of the Jevons paradox, in which falling prices raise total consumption. Weekly paid spending reached 8.2 times its January level in the week of 5 October, then stayed flat for six weeks. On 16 November it stood at 7.6 times, while paid tokens climbed from 31 to 44 times their January level. Spending passed its October peak only in the last week of November. Month over month, spending grew in low single digits while tokens grew 33 percent.

The authors offer two readings: that developers and businesses became more disciplined about budgets, or that very cheap agentic models temporarily absorbed demand that would have gone to dearer ones. They also point to two earlier stalls, about seven weeks at the end of 2024 and about six in October and November 2025, after each of which spending roughly quadrupled within four months. The paradox, they write, "doesn't say over what timeframe".

The account-level data points the same way. Of 2,734 enterprise accounts that spent at least $100 in June and kept paying through November, 57 percent sent more tokens a day by November, and 31 percent of those spent the same or less to do it. Among startups, 52 percent sent more tokens and a third of the growers spent the same or less.

## What buyers say about the bill

Two reports from the past week describe the buying side. An IBM study run with Oxford Economics, a survey of 1,000 senior executives at organisations with at least $500 million in revenue or budget, found that companies expect to spend 49 percent more on tokens in 2027. In the same survey 57 percent of organisations either do not monitor token use or track it without formal spending limits, and 3 percent have a senior executive accountable for token cost and value. IBM sells consulting on the subject. At HPE's Discover conference, Cheri Williams, who runs Private Cloud and Flex Solutions, told The Register that her division had exceeded its first-quarter token budget within the first month of the quarter.

OpenRouter's own customers do set limits, and rarely meet them. Of 247,000 guardrails, 43 percent set a spending cap. In October 95 percent of the keys under such a cap stayed below 80 percent of it, and 2 percent reached it. The authors read the caps as circuit breakers for worst cases, not constraints on normal work.

The developer sets hers that morning. She puts the monthly limit at ten times the previous month's bill, a number she does not expect to see again, and goes back to the log, where the cache line for the night reads 91 percent.

## References

- Alexis, A. (2026). *AI token spending to rise 49% in 2027: IBM*. CFO Dive. https://www.cfodive.com/news/ai-token-spending-rise-49percent-2027-ibm/876607/
- Anthropic (2026). *Claude pricing*. https://claude.com/pricing
- Kunert, P. (2026). *HPE Hybrid Cloud biz burns through quarterly AI budget in a month*. The Register. https://www.theregister.com/ai-and-ml/2026/12/04/hpe-hybrid-cloud-biz-burns-through-quarterly-ai-budget-in-a-month/5314206
- OpenRouter (2026). *State of AI, 2026*. https://openrouter.ai/state-of-ai/2026
