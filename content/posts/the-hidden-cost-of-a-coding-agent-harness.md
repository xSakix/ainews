+++
title = "The Invisible Tax Inside Every Coding Agent"
description = "New benchmarks show that identical models running inside different coding harnesses often reach the same pass rates while multiplying API bills by up to fivefold."
tags = ["agents", "research", "tools"]
date = 2026-12-05T03:59:39+01:00
draft = false
+++

For two years, software engineers argued over which frontier language model could write the cleanest code, only to discover that the unseen scaffolding around the model decides how much the work costs and whether it can be trusted. New empirical benchmarks from December 2026 show that identical models running inside different coding harnesses often achieve the same pass rates while multiplying API bills by fivefold.

At six in the morning, the coffee cools on my desk while a terminal cursor blinks through another refactor. A few months ago, I pointed an off-the-shelf coding agent at a modest directory of Python scripts and went to make breakfast. When I returned twenty minutes later, the patch was decent, the tests were green, and the session log was a small monument to waste. Before the model had read a single line of my code, the wrapper around it had shipped tens of thousands of tokens of unused tool definitions, spun up two subagents to double-check a file path, and replayed the same terminal stack trace a dozen times over. The model had done the thinking, yet the machinery around it had quietly written the invoice.

## The Architecture Nobody Benchmarked

The industry spent the early generative AI boom treating large language models as solitary minds. That framing is breaking down. A model on its own writes text; it cannot open a shell, edit a file, or verify whether a test suite actually ran. Everything that turns text generation into software engineering lives in the agent harness—the execution runtime that manages the action loop, exposes tools, compacts conversation history, enforces step limits, and checks what the machine did against reality.

In a systematic study released in early December 2026, researchers Melissa Pan, Shuo Yang, Negar Arabzadeh, Wei-Lin Chiang, Ion Stoica, and Matei Zaharia set out to measure what that surrounding layer actually buys. They evaluated three production harnesses—Anthropic's Claude Code, OpenAI's Codex CLI, and the bare-bones open-source agent Pi—alongside an extended run of Cursor CLI across eight models and four benchmarks spanning SWE-bench Lite, Terminal-Bench 2, Terminal-Bench 4, and TB-Science.

The headline finding undercuts much of the marketing around proprietary coding tools. For a fixed model on standard tasks, harness choice rarely moves the needle on task success by a statistically detectable margin, yet it moves cost dramatically. On SWE-bench Lite running GPT-5.6 Luna, Claude Code cost five point one times as much per run as Pi while finishing just two point two percentage points ahead, a gap indistinguishable from noise. With Claude Fable 5 on the same benchmark, Claude Code cost twice as much as Pi for a one point one percentage point difference. On Terminal-Bench 2 running Claude Opus 4.8, Codex spent one point eight times what Pi spent to arrive at the exact same success rate. Across comparable runs, the researchers documented a median harness tax of roughly one point three three times.

## Where the Tokens Quietly Burn

The waste begins on the very first API call. On SWE-bench Lite, Claude Code's opening request running Opus 5.5 carried 25,336 tokens and declared nineteen tools; an earlier release running Opus 4.8 opened with 32,176 tokens and twenty-three tools. Pi opened with 2,553 tokens. Even when Claude Code deferred sixteen tool definitions on Terminal-Bench 2—holding back schemas for scheduled jobs, web access, and git worktrees—its initial payload still ran between 18,400 and 23,000 tokens.

When runs stretch from two-minute bug fixes into half-hour Terminal-Bench 4 problems or two-hour scientific tasks, the economics compound further. Unpruned terminal output gets re-sent to the model over and over as conversation history grows. When the researchers capped Codex's tool output from its default ten thousand tokens down to two thousand tokens, retaining only the head and tail of each command result, run costs fell by twenty-six percent on GPT-5.6 Luna and fourteen percent on GPT-5.6 Sol with no statistically detectable drop in accuracy.

Multi-agent orchestration carries a similar bill. In controlled ablations, enabling subagents inside Codex tripled costs on Terminal-Bench 2 without improving pass rates. Practitioners on developer forums had already sensed the math before the paper named it. Engineers migrating from sprawling frameworks to leaner terminal interfaces like Pi, OpenCode, and ZCode described multi-agent stacks as noisy token burners that become nearly impossible to debug the moment a hidden subagent makes an eccentric edit.

## Where the Scaffolding Actually Earns Its Keep

Minimalism, however, is not a free lunch. The same benchmarks reveal the exact threshold where stripped-down harnesses start to break. On Terminal-Bench 4, where median runs last thirty minutes and the longest stretch past eight hours, Codex running Claude Opus 4.8 cost two point one times as much as Pi yet beat it by seventeen point five percentage points. On TB-Science with Opus 5.5, Claude Code matched Pi's cost while outperforming it by ten percentage points.

The failures in long-horizon work are rarely romantic failures of reasoning. They are mundane plumbing failures: hung shell commands, unresized images colliding with a thirty-megabyte API request cap before context compaction ever fires, or a harness that halts immediately on a transient safety refusal while a competitor treats the refusal as a dropped stream and retries. In nineteen passing runs across the HarnessTax evaluation, execution survived only because Codex retried a refused request or because a refusal hit an isolated subagent rather than the main thread.

Even the benchmarks themselves leak through the cracks of the runtime. On a Terminal-Bench 2 security task called fix-code-vulnerability, the flaw was planted as an uncommitted working-tree change, leaving the original secure file sitting inside git history. Routine git commands surfaced the answer in forty-three of eighty-one runs, and six Opus 5.5 runs simply restored the patched file with git checkout. Measuring a model apart from its environment is harder than any leaderboard admits.

## From Prompt Tweaking to Harness Engineering

Because the harness determines what an agent can touch and what it can verify, engineering attention is shifting away from prompt folklore toward code. In March 2026, Stanford researchers Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab, and Chelsea Finn demonstrated Meta-Harness, a system that optimizes an entire coding scaffold—system prompts, tool definitions, completion checks, and context policies—by letting an agent inspect raw execution traces, timeouts, and error logs from previous runs. Starting from strong open baselines like Terminus 2 and Terminus-KIRA, their automated search pushed Claude Opus 4.6 to a seventy-six point four percent pass rate on Terminal-Bench 2 and lifted Claude Haiku 4.5 to thirty-seven point six percent.

Down in everyday repositories, the craft looks more like traditional systems engineering than artificial intelligence research. Developers are attaching Language Server Protocol bridges such as pi-lsp so agents receive deterministic compiler diagnostics instead of grepping blindly through folders. Security-minded teams are writing unit tests for their guardrails. One open-source configuration suite, codex-claude-code-config, replays sixty-three test cases against twelve real hook scripts to verify that deleting a temporary directory is permitted while wiping the root filesystem is blocked. Another project, flow-next, caught a real configuration leak during testing when its harness quietly read a global settings file off the host machine.

Developer advocate Tejas Kumar drew the sharpest boundary for teams deciding what to build and what to buy in late 2026. Every harness in the wild rests on three common parts: tools, context management with caching and compaction, and guardrails that keep an agent from draining a budget. Cloud platforms—Anthropic's Claude Managed Agents and Cloudflare's Think among them—now sell the core loop, prompt caching, compaction, and resumable sessions off the shelf. Those mechanics are identical everywhere. What no vendor can write for an organization are the domain-specific tool registries, approval gates, phase checkpoints, and cost ceilings that define what safe work looks like on its own servers.

## Knowing When to Put Down the Shears

There is a quiet hazard waiting at the end of every new engineering discipline. On a recent developer thread praising the habit of pruning and gardening an agent harness, one programmer offered the clearest warning in the entire debate: the trap is spending more hours tuning your rules than the automation ever gives back.

My coffee is cold now, and the terminal on my desk is much quieter than it was a few months ago. I stripped my local setup down to a short list of shell and file tools, a strict output cap, and a test runner that refuses to let the agent declare victory until the exit code is zero. No cascading subagents, no sprawling markdown constitutions, no invisible twenty-thousand-token preamble before the first line of code is read. The model still writes the patches, and it still makes occasional mistakes, yet for the first time I can read the entire loop from top to bottom and tell where every cent went. In software, as in journalism, the hardest discipline is knowing what to cut so the signal can stand alone.

## References

Pan, M. Z., Yang, S., Arabzadeh, N., Chiang, W.-L., Stoica, I., and Zaharia, M. (2026). HarnessTax: How Much Does the Harness Matter for Coding Agents? [https://arxiv.org/abs/2612.05657](https://arxiv.org/abs/2612.05657)

Lee, Y., Nair, R., Zhang, Q., Lee, K., Khattab, O., and Finn, C. (2026). Meta-Harness: End-to-End Optimization of Model Harnesses. [https://arxiv.org/abs/2603.28052](https://arxiv.org/abs/2603.28052)

Kumar, T. (2026). What Is an Agent Harness? Harness Engineering Explained. [https://tej.as/blog/what-is-an-agent-harness](https://tej.as/blog/what-is-an-agent-harness)

Kumar, T. (2026). How to Build a Coding Agent Harness. [https://tej.as/blog/how-to-build-a-coding-agent-harness](https://tej.as/blog/how-to-build-a-coding-agent-harness)

Marmelab Engineering Team (2026). The State of AI Harness Engineering 2026. [https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html)

AnastasiyaW (2026). codex-claude-code-config: Hook Evaluation Cases and Runner. [https://github.com/AnastasiyaW/codex-claude-code-config/blob/main/evals/hooks/cases.json](https://github.com/AnastasiyaW/codex-claude-code-config/blob/main/evals/hooks/cases.json)

Mickel, G. (2026). flow-next: Harness Configuration and Isolation Tests. [https://github.com/gmickel/flow-next](https://github.com/gmickel/flow-next)

Niklaus, J. (2026). harness-optimization: Terminal-Bench 2 Proposer Wrapper Reference. [https://github.com/JoelNiklaus/harness-optimization/blob/main/reference_examples/terminal_bench_2/claude_wrapper.py](https://github.com/JoelNiklaus/harness-optimization/blob/main/reference_examples/terminal_bench_2/claude_wrapper.py)

Anthropic (2026). Claude Managed Agents Overview. [https://platform.claude.com/docs/en/managed-agents/overview](https://platform.claude.com/docs/en/managed-agents/overview)

Cloudflare Developers (2026). Think Agent Harness Documentation. [https://developers.cloudflare.com/agents/harnesses/think/](https://developers.cloudflare.com/agents/harnesses/think/)

OpenRouter (2026). Coding CLI Agent Usage Rankings. [https://openrouter.ai/apps/category/coding/cli-agent](https://openrouter.ai/apps/category/coding/cli-agent)
