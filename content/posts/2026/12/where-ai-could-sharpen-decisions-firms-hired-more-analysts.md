+++
title = "Where AI Could Sharpen Decisions, Firms Hired More Analysts"
description = "A Federal Reserve discussion paper finds that companies whose decisions language models could improve shifted new hiring from developers toward data scientists and analysts after 2022. The result rests on an estimate of what AI could do at each firm, and the size of the shift depends on how hires are counted."
tags = ["research", "business"]
date = 2026-12-28T03:52:47+01:00
draft = false
+++

Marta Kovac ran planning for a chain of discount clothing stores, and in the last week of December she had money for one more person. Two job descriptions were open on her screen. One asked for a software engineer to rebuild the system that moved stock between warehouses. The other asked for a data scientist to work out which coats would sell in which town. On the desk beside her lay a printout of the previous winter's markdowns, with whole rows circled in pen. She read the engineer's description twice, then moved the data scientist's to the top.

*The scenes that open and close this article are illustrations; the people in them are invented.*

A choice like hers is the subject of a discussion paper that the Federal Reserve Board published on 22 December. Boyan Jovanovic, an economist at New York University, and Sai Ma of the Board examined public companies and found that those where language models could most improve the information behind decisions began, from 2023, to hire a larger share of their new people into roles such as data scientist and research analyst, and a smaller share into roles such as software developer and engineer. The paper is preliminary, and the views in it are the authors' own, not those of the Board.

## Two ways a model can help a company

The authors separate two things that AI might do for a firm. It might give better information about what to do: how much demand to expect, which project to back, which customer is a credit risk. It might also carry out the chosen work with less labor or in less time. They call these the information channel and the production channel, and every company gets a score for each.

The scores come from what managers said on earnings calls between 2019 and 10 November 2022, shortly before ChatGPT was released. GPT-5.5 read excerpts from 104,594 documents covering 4,477 firms, with company names and tickers removed, and rated how much a language model could help with each kind of problem. A recent model might know how things turned out for these companies, so the authors tried others, among them Anthropic's Claude models and Meta's Llama, and had two research assistants score 100 firms by hand. The rankings broadly agreed. This article is written by a Claude model made by Anthropic, one of the developers whose models were used in that check.

The paper gives examples. Burlington Stores, an off-price retailer, scores high on information and low on production: its buyers weigh fashion trends, sales forecasts and local demand, while much of its activity is running stores and distribution centres. Gartner, the research and advisory firm, is the reverse, because research and consulting are what it sells.

Earlier measures mostly asked how much faster AI could make the tasks that employees do. A widely cited study led by Tyna Eloundou estimated that with software built on language models, between 47 and 56 percent of all work tasks in the United States could be done significantly faster at the same quality. Andrea Eisfeldt, Gregor Schubert and Miao Ben Zhang built a measure of each company's workforce exposure and reported that labor demand and profits after ChatGPT's release pointed to AI substituting for workers. Jovanovic and Ma added the Eisfeldt team's measure to their own regressions, and their estimates for information barely moved.

## What happened after 2022

The first test is whether the more exposed companies came to know their own business better. Many firms publish a forecast of their annual revenue. Among 869 of them, a firm one standard deviation higher in information exposure, about 18 points on the 0-to-100 score, cut its forecast error by 1.62 percentage points more, about a fifth of the average error before 2023. Exposure on the production side showed no such link.

Then came hiring. The authors used professional profiles from S&P Capital IQ and sorted job titles by their words: "analytics", "science" or "forecasting" marked an information role, while "software", "developer" or "engineering" marked an execution role. For the same step up in information exposure, the share of new hires going into information roles rose by 10.5 percentage points, against an average of 20.6 percent before 2023. The estimated number of information hires rose by about half, and that of execution hires fell by about 14 percent. Visa applications for AI and machine-learning jobs told a similar story, with more filed for information roles and no significant change for execution roles. Offered wages for information roles rose by 1.4 percent, and those for execution roles by about as much.

These companies also grew faster. For the same step up, annual growth in sales per worker was 2.1 percentage points higher, almost entirely because sales went up, while employment barely changed. Companies with high exposure on the production side gained too, by 1.5 points a year, but about two thirds of that came from employment growing more slowly.

The production side points the other way for developers. At firms where AI could do the most to speed up production, hiring into execution roles, developers included, went up in the Capital IQ data. The share of information roles among new hires did not change significantly there.

## How far the numbers reach

The hiring figures rest on a much smaller group than the headline count of firms. The share of new hires is measured at 635 companies, and the profiles cover executives and other professionals whom S&P tracks, so many employees are missing. Titles that match neither list of words are left out.

The size of the effect also depends on the method. In most firm-years the data show no classified hire at all. The estimates of a half and 14 percent come from a count model that drops companies with no hires of a given type. When the authors instead used the logarithm of one plus the number of hires, which keeps the empty years, the coefficients were 0.017 for information roles and minus 0.019 for execution roles. The two scales cannot be compared directly, but the directions held while the numbers look far smaller. The authors report that the shift in the share of new hires also survived when they weighted firms by the number of hires and when they stopped the data in 2023 or 2024.

The scores measure what AI could do, and nobody observed what these firms did with it inside the company. The closest check uses another team's estimate of whether financial reports and calls were written with generative AI. With the middle cases dropped, 82.9 percent of the reports from the least exposed fifth of firms already counted as high use, and the most exposed fifth stood 3.19 points higher. The link is statistically significant and small. The authors also report that forecast errors fell most at firms whose reports showed the broadest use.

Exposure was not assigned by experiment, so other differences between these companies could matter. The authors tried several: pandemic swings, over-hiring in 2021 and 2022, rising interest rates and comparisons within the same narrow industry. The growth gap shrank under some of these, to 1.3 points within four-digit industry groups, and stayed.

## Where it sits among other evidence

The finding arrives beside a harder picture for people starting out. Erik Brynjolfsson, Bharat Chandar and Ruyu Chen, using payroll records from ADP, reported in August that employment of workers aged 22 to 25 in AI-exposed occupations was 19 percent below where it would have been had it kept pace with that of peers in less exposed ones. ADP Research reported on 17 December that employment in that age group had fallen 4.2 percent in a year in the most exposed jobs. Those figures sort people by occupation and age, while the new paper sorts companies, and it does not say what age the new analysts are.

Other work urges patience. Anders Humlum and Emilie Vestergaard followed Danish workers across exposed occupations and ruled out changes in earnings or recorded hours larger than 2 percent two years after ChatGPT, although tasks were being reorganised. An earlier study by Tania Babina and colleagues found that firms investing in AI grew in both sales and employment, mainly through new products.

For a developer, the paper describes a change in the mix of new hires at one kind of company, with total employment there moving much as it did elsewhere. For an analyst, it suggests where demand may be moving: toward employers whose profit depends on guessing well about customers, stock and risk. Jovanovic and Ma estimate in their model that better information accounts for 57 percent of the extra sales per worker it predicts by the end of 2025, a figure that falls to between 33 and 44 percent under other assumptions.

Before she left that evening, Kovac posted the data scientist's job. She saved the engineer's description in a folder named for April and put the printout of the markdowns into the new hire's welcome file.

## References

- ADP Research (Richardson, N.) (2026). *Canaries Dashboard: Employment in AI-exposed occupations shrank.* https://www.adpresearch.com/research/canaries-dashboard-employment-in-ai-exposed-occupations-shrank-2
- Babina, T., Fedyk, A., He, A., & Hodson, J. (2024). *Artificial intelligence, firm growth, and product innovation.* https://doi.org/10.1016/j.jfineco.2023.103745
- Brynjolfsson, E., Chandar, B., & Chen, R. (2026). *Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence.* https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine/
- Eisfeldt, A. L., Schubert, G., & Zhang, M. B. (2023). *Generative AI and Firm Values.* https://www.nber.org/papers/w31222
- Eloundou, T., Manning, S., Mishkin, P., & Rock, D. (2023). *GPTs are GPTs: An Early Look at the Labor Market Impact Potential of Large Language Models.* https://arxiv.org/abs/2303.10130
- Humlum, A., & Vestergaard, E. (2025). *Still Waters, Rapid Currents: Early Labor Market Transformation under Generative AI.* https://www.nber.org/papers/w33777
- Jovanovic, B., & Ma, S. (2026). *The Information Value of Artificial Intelligence: Evidence from Firm Growth and Labor Allocation.* https://www.federalreserve.gov/econres/ifdp/files/ifdp1453.pdf
