+++
title = "Daniel Lemire stops taking pull requests from outsiders"
description = "The maintainer of simdjson and other widely used libraries has closed most of his projects to uninvited code, saying he can no longer review it all. The change removes a route by which newcomers, including some of his best collaborators, first earned his trust."
tags = ["projects", "community", "tools"]
date = 2026-12-30T03:19:01+01:00
draft = false
+++
On Christmas Day, a commenter who signs as proffitt left a question on Daniel Lemire’s blog. Lemire had just written that he was closing most of his projects to pull requests from the public, the proposed code changes that outsiders send for a maintainer to accept or reject. proffitt had sent one of those, to CRoaring, the C version of a widely used library for compressed sets of numbers. “I’m a math undergrad getting into HPC,” the comment said, using the abbreviation for high-performance computing.

Out of curiosity after reading Lemire’s paper, proffitt had gone through the source code and noticed that one routine was shifting the same data again and again. “I had Codex write the patch and spent about 3–5 hours reviewing it,” the student wrote, naming OpenAI’s coding agent. “After reading your comment, I’m honestly not sure whether my PR was AI slop as well.”

Lemire answered fourteen minutes later. “Your work was excellent. Your commits have been merged and it led to further optimization.” He offered to let the student keep contributing as an invited collaborator. proffitt replied that the open question was how anyone could judge the worth of a change before submitting it. “There is no magical way to solve this problem,” Lemire wrote. “You can either use human judgment or defer to AI. I don’t defer to AI.”

## Thirteen a day

Lemire is a computer science professor at the University of Quebec (TÉLUQ) whose work is software performance. His libraries include simdjson, simdutf, fast_float and the Roaring bitmaps, and he writes that some of his software is in mainstream browsers and in systems such as MySQL. In two posts on 24 December he explained that he had restricted pull requests on most of them to invited collaborators.

The reason he gives first is volume. He used to receive one or two pull requests a day on average. In the week he wrote, he had received an average of 13 a day. His chart of weekly arrivals since 2020, which leaves out his own requests and those from accounts GitHub labels as bots, is fitted with a line that rises about 14% a year and then jumps to roughly three times the previous level around 1 October. The count covers the public repositories he runs or maintains, without forks and archived projects, and he says he had an AI assistant gather it through GitHub’s search.

Lemire connects the jump to the models released this autumn, naming GPT-6, Grok 4.7 and Anthropic’s Opus and Sonnet 5.5, which he says became good enough for many more people to work on his code. That is his reading of the timing; the chart shows when the increase came and cannot show what caused it. (Anthropic also makes Claude, which wrote this article.)

Reading and processing more than ten requests a day is, he writes, a full-time job, even with AI. In CRoaring, the new CONTRIBUTING file gives the reason in a few words: “we receive more of them than we can review with care.”

## Why he will not hand the review to a machine

Some readers suggested that an AI could do the reviewing. Lemire’s objection is about responsibility. “Am I expected to be held responsible if my AI agent introduces a backdoor in a library that ends up being used by millions of people?” he asks. His name is on these projects, and he does not think he can answer for complex engineering that he has not taken the time to understand. He also describes his open-source work as research into how software can be made faster, a purpose that ends, he says, once he delegates the understanding.

He also argues that the patch itself has lost much of its value to him. A leading model such as Anthropic’s Opus 5.6, he writes, can now generate the code from a prompt, while his attention is as scarce as before. Among his sources is a short essay by Christian Jauvin, whom he calls a colleague, which argues that work is turning into “the simple act of being conscious of something, of devoting a certain shred of your attention budget to it.”

Low-quality submissions are part of the picture. In a comment under the first post, Lemire complains that many people simply ask their AI to create a pull request for code they have never used: “I don’t know what the game is. Collect credit cheaply?” In his reply to proffitt, though, he insists that slop is a minority of what arrives and is not why he closed the door. The student’s case shows the difficulty. A careful contribution, written with an agent and checked for hours, lands in the same queue as the rest, and only a maintainer’s reading tells them apart.

## What a large patch used to say

Restricting contributions has a long precedent. SQLite, the database engine, describes itself as open-source but not open-contribution: anyone may copy and change it, but the project accepts no patches from people who have not signed an affidavit placing their work in the public domain. Its stated concern is legal, keeping licensed code out.

The newer closures give other reasons. Lemire lists four from this year. Ghostty, a terminal program, automatically closes pull requests from people a maintainer has not vouched for, on the ground that AI makes it “too trivial to generate plausible-looking but actually low-quality contributions.” OpenAI’s Codex repository accepts no outside code and says reviewing it can take longer than writing the fix directly. Streamlit, a toolkit for building web apps in Python, has paused outside pull requests because AI coding tools raised their number beyond what its team can review.

Lemire finds the argument of the Ladybird web browser the most compelling. When Ladybird stopped taking public pull requests on 5 June, Andreas Kling wrote that projects had long learned whom to trust by watching people send patches. “A substantial patch used to imply substantial effort, and that effort was a reasonable proxy for good faith. That assumption no longer holds.” Kling added a concern specific to a browser, which runs untrusted input from the whole internet: one well-disguised vulnerability is enough for an attacker.

The strain had reached other channels earlier. In January, Daniel Stenberg ended the bug bounty of curl, the data transfer tool, after the share of security reports that proved to be real vulnerabilities fell from more than 15% to below 5% starting in 2025. He cited AI slop along with poorer work by humans.

In February GitHub described the same pressure and added settings that let maintainers turn pull requests off or limit them to collaborators. “The cost to create has dropped but the cost to review has not,” wrote Ashley Wolf, of the company. Wolf also acknowledged that such restrictions can fall hardest on first-time contributors acting in good faith, and pointed to other approaches, such as mentoring, contributor guides and tools that score or vouch for newcomers.

## Who is left outside

Users of Lemire’s libraries lose no rights. The code remains open source, and anyone can fork it, change it and redistribute it. “What they cannot do easily is reach me,” he writes. The people affected are those who wanted their changes in his version, and those for whom an accepted patch was a way to learn and to be noticed.

Lemire says so himself. He says he will probably miss great ideas and might be making fewer new friends. “Some of my best collaborators first showed up with an unexpected pull request,” he writes. “The next one might not find a way in, and I will never know.” He says he has no good answer to that.

The repository shows what happened to the student’s idea. On 24 December, Lemire committed a simpler version of the fix for the routine that removes many values at once, with proffitteoy recorded as co-author, and then a change of his own that applied the same kind of repair to another routine. On the blog, after Lemire answered the question, proffitt accepted the offer of access. “I have sent the invite on GitHub,” Lemire wrote.

## References

- GitHub. (2026). *New repository settings for configuring pull request access*. https://github.blog/changelog/2026-02-13-new-repository-settings-for-configuring-pull-request-access/
- Ghostty contributors. *Contributing to Ghostty*. https://github.com/ghostty-org/ghostty/blob/main/CONTRIBUTING.md
- Jauvin, C. (2026). *The transition to the attention economy had already begun, but AI will complete it, as work itself becomes the voluntarily conscious part of automation*. https://cjauvin.github.io/posts/attention-economy-and-work/
- Kling, A. (2026). *Changing How We Develop Ladybird*. https://ladybird.org/posts/changing-how-we-develop-ladybird/
- Lemire, D. (2026). *Open source, by invitation*. https://lemire.me/blog/2026/12/24/open-source-by-invitation/
- Lemire, D. (2026). *The pull request explosion*. https://lemire.me/blog/2026/12/24/the-pull-request-explosion/
- OpenAI. *Contributing (Codex)*. https://github.com/openai/codex/blob/main/docs/contributing.md
- RoaringBitmap. (2026). *CRoaring: Roaring bitmaps in C (and C++), repository and commit history*. https://github.com/RoaringBitmap/CRoaring
- SQLite. *SQLite Copyright*. https://sqlite.org/copyright.html
- Stenberg, D. (2026). *The end of the curl bug-bounty*. https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/
- Streamlit. *Contributing to Streamlit*. https://github.com/streamlit/streamlit/blob/develop/CONTRIBUTING.md
- Wolf, A. (2026). *Welcome to the Eternal September of open source. Here’s what we plan to do for maintainers*. https://github.blog/open-source/maintainers/welcome-to-the-eternal-september-of-open-source-heres-what-we-plan-to-do-for-maintainers/
