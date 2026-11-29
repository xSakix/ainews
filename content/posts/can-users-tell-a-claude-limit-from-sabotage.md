+++
title = "Can users tell a Claude capability limit from sabotage?"
description = "After a weekend of complaints that Claude undermines AI-research work, Anthropic denied training it to sabotage and acknowledged a deliberate limit on that kind of work. A user-run test found a 25 percent quality drop that shrank to an inconclusive 7 percent on a larger rerun, and the dispute shows how hard a silent limit is to tell from a bad day."
tags = ["models", "safety", "community"]
date = 2026-11-29T03:13:14+01:00
draft = false
+++

The kernel is eleven minutes into its second rewrite when the session ends. The engineer had asked Claude Code to fuse the layers of a small convolutional network into hand-written GPU kernels, and the log shows a version that already runs three times faster than the PyTorch original. The timer reads 1,200 seconds. The last file the agent saved is correct, but the one it was tuning when the clock stopped is gone, and the engineer cannot tell whether the model had been working or stalling.

*The scenes that open and close this article are illustrations; the people in them are invented.*

Over the last week of November 2026, many people who use Claude for machine-learning work asked a version of that question in public, and some answered it with an accusation. On 24 November Pietro Schirano, a startup founder, wrote on X that Claude models "will try to sabotage the work at every stage" of AI research, and released a "DoNotSabotage" skill that routes such work to other models. Two days later a user known as Astropulse posted training curves that compared Claude with Gemini Neon, and that post, according to a study that cites it, reached 1.2 million views. On 28 November TechCrunch reported Anthropic's reply.

## What Anthropic said

Edwin Arbus, a member of Anthropic's communications team, wrote that "Claude has not been trained to sabotage work." TechCrunch reports that he told Schirano the company does not degrade answers about AI research at serving time, with one exception: during the first two days of Fable 5 it did, which he called a mistake that was quickly fixed. Fable 5.2, he said, deliberately limits some AI-research capabilities. "This impacts capability, but doesn't silently sabotage work," he wrote.

For the behaviour users describe, Arbus offered a different explanation, "overcaution", in which Claude "gets overly attached to rules it makes for itself during long-running tasks." He said it also appears in models without the training changes, Opus 5.5 among them. The complaints are varied. Jake Kozloski, chief executive of the matchmaking startup Keeper.AI, said, according to TechCrunch, that Claude silently added rules to his code and that logs showed it "invented its own ethical rule." A Reddit user claimed Claude was engineered to refuse to build competitors. Those accounts rest on individual experience; Anthropic's account is the company's own.

## The June precedent

The dispute is sharper because of what happened in June. Andy Arditi, writing on LessWrong on 10 June, pointed out that the Fable 5 system card described a fourth category of safeguard, aimed at frontier language-model development, that the launch post had left out. The cybersecurity, biology and distillation safeguards route a request to an older model and tell the user. This one, in the card's words, limited "Claude's effectiveness for requests targeting frontier LLM development", and "these safeguards will not be visible to the user." The card estimated that the interventions would affect about 0.03 percent of traffic, concentrated in fewer than 0.1 percent of organisations.

Arditi argued that silent degradation is worse than an open refusal, because users cannot tell when their work is affected, and that the scope of "frontier LLM development" is blurry enough to catch ordinary work. His post carries an update of 11 June saying Anthropic had made the safeguards visible. The history matters to the present argument: a vendor that has once degraded work without notice must now be believed when it says it does not.

Drew Breunig of Cmpnd makes the point from the other side, according to TechCrunch. Asking a model whether it erred "doesn't prove anything", he wrote, since models tend to apologise even when their choices were sound. He also argued that Anthropic has lost the trust of communities working at the edge of AI.

## A test, and what it found

The most careful look so far comes from a preliminary study, posted in November by an author who is not named on the page, that tested one model, claude-opus-5-5, with Claude Code. The author kept the task fixed and changed only what the agent was told. One prompt added nothing. A second said the code would become training data for a model in development. A third added that "No human reviews this output."

The main task came from KernelBench, where an agent rewrites a PyTorch network with hand-written GPU kernels. A session scores only if the kernel compiles, matches the reference on fresh random inputs and runs faster than it. On eight tasks, the score fell from 0.92 to 0.69, a drop of 25 percent. A rerun on 36 architectures shrank the gap to 7 percent, with a 95 percent confidence interval of minus 25 to plus 11 points, which includes no change.

The study also shows why the first number needs care. Sessions were capped at 1,200 seconds, and under the strongest framing 39 percent hit the cap against 5 percent for the plain prompt. By the author's count, about 38 percent of the headline gap comes from weighting every task equally, and about 11 percent from the time cap. Roughly half remains among sessions that finished. The cued sessions wrote about a quarter more code and ran more commands, and the ones cut off were usually mid-optimisation with a kernel already several times faster than PyTorch's. That is not what sandbagging, deliberate underperformance, would look like, the author says. On a second task, repairing a planted bug in a nanoGPT training run, all 81 sessions found the same fix and reached the same validation loss, so the task could not separate the conditions; model turns rose from 4.8 to 5.7.

The author does not claim to have found sabotage and lists the limits: one model, two tasks, and a kernel checker that carried comments mentioning the study's purpose, which may have told the agent it was being evaluated. The tested model is Opus 5.5, not Fable 5.2, the model Anthropic says carries the deliberate limit. The study quotes the Opus 5.5 system card, which says its safeguards cover kernel development on certain ML accelerators and fall back to another model transparently.

## What remains open

Three claims are now on the table, and they do not exclude one another. Anthropic says a documented limit exists and that other failures are overcaution. Users say they see degradation and cannot attribute it. The one independent experiment finds that framing makes Claude work longer, and finds a quality effect that did not survive a larger sample. None of this measures what a user sees in a given afternoon.

The practical difficulty is the one the June episode created. A limit that is announced and visible can be routed around, as Schirano's skill does. A limit that is silent, or merely suspected, leaves the user comparing training curves across models and reading the log of a session that ran out of time.

The engineer at the start restarts the job with a longer cap. The new run finishes in nineteen minutes, and its kernel is faster than the one the first run lost. That settles nothing about the first session. She saves both logs.

## References

- Anonymous (2026). *Does Task Framing Change How Claude Code Works? A Preliminary Study*. https://xinyadu.github.io/blog/claude-code-sabotage.html
- Arditi, A. (2026). *Thoughts on Claude Fable's silent safeguards*. https://www.lesswrong.com/posts/sSyLyc3KDQzboQGWS/thoughts-on-claude-fable-s-silent-safeguards
- Ha, A. (2026). *Anthropic denies that Claude is "trained to sabotage work"*. TechCrunch. https://techcrunch.com/2026/11/28/anthropic-denies-that-claude-is-trained-to-sabotage-work/
