+++
title = "The Hidden Cost of a Coding-Agent Harness"
description = "A controlled study ran the same models through three coding-agent harnesses. Success often stayed level while cost doubled, tripled or climbed further."
tags = ["agents", "research", "tools"]
date = 2026-12-05T03:59:39+01:00
draft = false
+++

An engineering lead watched two terminal agents work through the same issue. Both ended with passing tests. One reached the answer through four plain tools; the other carried a larger prompt, more tool definitions and a running transcript through every turn. The pull requests looked alike. The invoices did not.

*The scenes that open and close this article are illustrations; the people in them are invented.*

A new preprint from researchers at UC Berkeley and Databricks calls the difference the harness tax. Melissa Pan and her co-authors ran eight language models inside Claude Code, Codex and Pi across four coding benchmarks. They found that the wrapper around a model often changed the cost much more than it changed the chance of success.

## The model is only part of the agent

A coding agent is a model plus everything that surrounds it. The harness writes system instructions, exposes tools, records results, manages context and decides when to stop. It may add planning, image handling, compacted histories or subagents. These features can change what a model sees on every call and how many calls it makes.

Leaderboards often present the model and harness as one row. Terminal-Bench, for example, evaluates agents inside terminal environments and records resolution rates, tokens and cost. That arrangement measures a product as people use it, but it does not show whether a result comes from the model, the harness or their interaction.

HarnessTax separates those parts. The researchers placed the same model in each of three production harnesses and ran it on SWE-bench Lite, Terminal-Bench 2.0, Terminal-Bench 4.0 and Terminal-Bench Science 0.1. Their full matrix covered eight models, although availability and compatibility meant that not every model ran in every condition.

The harnesses differ sharply. Pi starts with four tools: read, write, edit and bash. Its documentation describes a small core that users can extend. Claude Code and Codex provide broader sets of instructions and system features. The study treats those differences as experimental variables instead of background detail.

## Similar answers, different bills

Across 72 pairwise comparisons, 36 success-rate differences stayed within five percentage points. The median cost ratio was 1.33, and the largest was 5.1. Statistical uncertainty matters because each benchmark contains a finite set of tasks, but the cost differences appeared even when the authors could not detect a success difference.

One example puts the result in ordinary budget terms. Claude Fable 5 running Terminal-Bench 4.0 under Claude Code cost 2.1 times as much as the same model under Pi. Claude Code used 1.3 times as many turns. The measured success gap was not statistically detectable.

Pi landed on the cost-success Pareto frontier on every benchmark in the study. A system sits on that frontier when no other tested choice is both cheaper and more successful. The result does not mean that four tools are always sufficient. It means that the richer harnesses did not earn their extra cost consistently on these tasks.

Much of the bill came from material resent on every model call. System prompts, tool definitions and accumulated context all consume tokens. Definitions for tools that the model never used still travelled with the request. As a session grew, the fixed instructions rode along with a longer history.

That mechanism explains why a modest difference in turns can produce a larger difference in dollars. A later turn costs more than an early one because the request contains more context. A harness that adds text and encourages another round pays for both choices repeatedly.

## Provider pairings were not sacred

The researchers also tested whether a model needed the harness from the same company. It often did not. Models frequently reached similar success rates in a different provider's harness at lower cost.

That result cuts across a common purchasing shortcut. Teams may compare Claude Code, Codex or another agent as complete brands, then attribute the outcome to the underlying model. HarnessTax shows that the comparison bundles at least two decisions: which model produces the next action and which system packages the problem for it.

Some harness effects were real. The paper reports cases in which system-level handling of large images changed whether tasks could be completed. A missing capability cannot be recovered by saving prompt tokens. The study's point is narrower: many general-purpose additions produced measurable expense without a reliable gain on the tested benchmark.

The benchmarks also set the boundary of the claim. SWE-bench Lite asks agents to repair software issues. Terminal-Bench families place them in containers with verifiers. These environments can measure completion and cost cleanly, but they do not capture every reason that a company might pay for a harness, such as audit records, access control, user experience or integration with an existing development process.

## Subagents multiplied the cost

The sharpest intervention involved delegation. The researchers enabled subagents in Codex by adding instructions that encouraged the main agent to start independent workers. On Terminal-Bench 2.0 at high reasoning effort, the variant started about three subagents per run and cost three times as much as ordinary Codex. Its success rate was 60.0 percent, against 63.3 percent for the unchanged system. The difference was not statistically detectable.

At maximum effort on Terminal-Bench Science, the pattern became more extreme. The system started an average of 60.8 subagents and cost 14.2 times as much. Success rose from 26.7 to 31.1 percent, but tasks improved and worsened in equal numbers, leaving no statistically detectable gain. When runs that fetched benchmark material were counted as failures, the variant's result fell to 24.4 percent.

Subagents can still help when work separates into independent questions. OpenAI's own guidance recommends them for distinct reviews or investigations and keeps short, dependent steps in the main agent. The experiment tested broad delegation instructions on benchmark tasks, not every carefully designed division of labour.

That distinction matters for practice. The paper does not say to remove delegation. It supplies a baseline: enabling a feature can multiply consumption, so the feature should have its own outcome measure. A team can ask whether subagents raised resolution rates, shortened elapsed time, improved review quality or merely created more activity.

## A harness becomes a budget decision

The study turns several design choices into quantities that can be inspected. Tool definitions have a token cost. Context policy has a token cost. Extra turns compound both. A feature that helps on one class of tasks may be dead weight on another.

The authors changed five harness components individually, an approach that points beyond product comparisons. An internal platform team could hold the model and task set fixed, remove one component, and record success, tokens, turns and dollars. That test would be specific to the company's code and controls rather than borrowed from a public leaderboard.

HarnessTax remains a preprint, and its models and products will change. Its benchmarks favour terminal work that has executable verification. The statistical tests can show that a gap was not detected; they cannot prove that two systems are identical. Cost, however, is observed on every run.

At the end of the week, the engineering lead put two numbers beside each agent configuration: accepted tasks and total cost. The richer harness kept several features the team needed for governance. The unused tools left the system prompt. Delegation became an explicit setting for work that could be split, instead of a default that made the terminal busier.

## References

- Laude Institute. (2026). *Terminal-Bench Experiments*. https://github.com/laude-institute/terminal-bench-leaderboard
- OpenAI. (2026). *Multi-agent*. https://developers.openai.com/api/docs/guides/agents-api/multi-agent
- Pan, M. Z., Yang, S., Arabzadeh, N., Chiang, W.-L., Stoica, I., & Zaharia, M. (2026). *HarnessTax: How Much Does the Harness Matter for Coding Agents?* https://arxiv.org/abs/2612.05657
- Zechner, M. (2026). *Pi Coding Agent*. https://github.com/badlogic/pi-mono/tree/main/packages/coding-agent
