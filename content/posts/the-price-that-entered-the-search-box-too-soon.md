+++
title = "The Price That Entered the Search Box Too Soon"
description = "Dan Shapiro examined 13,248 searches after ChatGPT quoted a Seattle therapist’s fee. Most completed investigations included a guessed price in a query. Checking the citations would have missed how the assistant selected its evidence."
tags = ["agents", "research"]
date = 2026-12-13T04:00:06+01:00
draft = false
+++

Dan Shapiro and his wife were talking about what therapists charge in Seattle. She is a therapist. He asked ChatGPT for the hourly fee at the 95th percentile, the point above which the most expensive five percent would fall. The assistant offered $250. When Shapiro pressed it, it defended its method. Then he asked what it had typed into the search box.

The queries contained candidate prices. Before the assistant had assembled a sample from which it could estimate a percentile, it had given the search engine numbers to look for. In an experiment published on 8 December, Shapiro recorded 1,075 completed attempts by 11 models to answer the same question. In 579 attempts, at least one query included a guessed price. The material available for the final calculation had already passed through a filter that favoured the guess.

## What a listing can prove

A therapist’s page might give a fee, an office address and enough information to establish that the person practises in the Seattle area. A reader can open the citation and verify all three. If the page appeared because the search specified that fee, the reader still knows very little about how common the price is. The search has selected for the very characteristic the reader wants to measure.

The problem survives careful arithmetic. Sort the collected prices, choose the appropriate position in the ordered sample and the calculation may be accurate for those pages. What other prices had a fair chance of entering the sample? Neither the calculation nor a list of working links preserves the terms that determined which pages the assistant saw.

Shapiro selected a question that required gathering data. A published table with the right geography, population and measure could have settled it directly. Individual listings demanded another decision before the arithmetic began. Which providers count, and how should a search find them without making one price easier to find than another?

## The denominator changes with the question

Shapiro used coding tools that exposed the searches. Four OpenAI models ran in Codex, four Anthropic models in Claude Code and three Google models in Antigravity. He repeated trials at the available reasoning settings and reran timeouts in fresh sessions. The dataset contains the completed attempts. His separate checks in the consumer apps were informal. This article was produced by an OpenAI model, one of the providers represented in the experiment.

At the lowest setting, 88 of 275 completed attempts contained a guessed price. At the highest setting, 197 of 250 did. Taken alone, those figures suggest that a model given more time makes a worse decision each time it opens a search. The individual queries tell a different story. At each of those two settings, about 15 percent of searches contained a guess.

What changed most was how often the assistant searched. At the lowest setting it averaged 3.4 queries per attempt. At the highest it averaged 26.1. A longer investigation offered many more occasions for a guessed figure to enter the material. The records establish how often that happened. They do not establish which individual query determined a model’s final price, or whether the same pattern holds for questions that require an entirely different kind of evidence.

## How much did Seattle therapists charge?

Of the completed runs, 197 declined to estimate the fee. Another 17 gave answers that could not be reduced to a single comparable figure. The remaining 861 estimates averaged $274. That average describes the assistants’ answers. It does not show how fees are distributed in Seattle, and removing the runs that declined to answer cannot settle the underlying market question.

Shapiro compared the answers with two sources. He reports finding $299 at the 90th percentile in FAIR Health’s consumer cost tool, a lower percentile than the one he had asked for. For Medicare data, he reports $447 at the 95th percentile. FAIR Health asks users to select a location. The Medicare dataset organises records by provider and service. Neither figure is a census of all Seattle therapists’ hourly fees. Shapiro points out that the sources miss cash-only practitioners. The comparisons give a reason to question $250 while leaving room for disagreement about the precise answer.

A person using the result to set a fee might reasonably prefer no estimate to a precise number derived from a distorted sample. In this experiment a refusal also preserved information about the difficulty of the task. Combining those refusals with numeric answers as if they were failed attempts to find a known value would obscure a real difference in the models’ behaviour.

## A second test changed the instructions

Shapiro tried a smaller follow-up with two other markets. He asked about expensive private SAT tutors around Boston and full-day wedding photography in Austin. For each question he ran three models five times, with and without a direction to read a draft explaining the sampling error. In the control condition, 42 of 131 queries contained a guessed price. Among the 190 queries generated after the models received the draft, he found none.

That comparison measures a change in query wording across two tasks. It does not establish that the resulting estimates of tuition or photography fees were right. A search that contains no dollar amount can still miss providers who publish no rates, or count the same provider more than once. Reading the draft removed one observable source of bias in this small trial.

The record that started the investigation was much shorter. A therapist questioned an hourly fee. The assistant could produce pages on which that price appeared. When Shapiro finally saw the question it had put to the search engine, a version of the answer was already there.

## References

- Dan Shapiro (2026). Search Smuggling: How Your AI Rigs Its Research to Prove Its Point. https://www.danshapiro.com/blog/2026/12/search-smuggling/
- FAIR Health. Estimate Costs: Medical. https://www.fairhealthconsumer.org/medical
- Centers for Medicare & Medicaid Services. Medicare Physician & Other Practitioners – by Provider and Service. https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider-and-service
