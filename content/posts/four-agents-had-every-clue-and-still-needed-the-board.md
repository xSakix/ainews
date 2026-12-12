+++
title = "Four Agents Had Every Clue and Still Gained From a Shared Board"
description = "Four copies of one model solved 29 of 60 questions with a shared board, against 18 when they voted independently. Hiding the board showed what the agents gained from seeing which facts their teammates chose."
tags = ["agents", "research"]
date = 2026-12-12T04:10:43+01:00
draft = false
+++

Four agents had to choose an evacuation site. Each had evidence to consider. One agent passed along a fact about the landing pads: they had been cleared. All four picked the right answer on that run. It is an easy example to understand. The person choosing where to land would want to hear from the person who had the information about the pads.

A harder result to explain appears further down a December 11 report by Ben Burtenshaw and Kashif Rasul. In a separate experiment the researchers handed all four agents every clue from the start. There was nothing left for one agent to tell another that the others had never seen. Yet letting them post clues on a shared board raised the number of questions their team answered correctly from 18 to 29 out of 60.

## What gets a place on the board

The researchers used a four-bit version of Qwen3-4B, small enough to run on a laptop. Each agent was a separate conversation with the same model. There were no specialists with different training, no privileged reviewer who knew the answer and no new documents arriving halfway through the task. The program running the experiment kept the answer key and shuffled the choices the same way for every team that tackled a given question.

HiddenBench was designed around a problem familiar to anyone who has sat through a meeting: the evidence everybody knows can point towards a plausible mistake. Less widely shared evidence can point somewhere else. In one version of the experiment, each agent had the common material and clues assigned to its seat. In the other, everybody started with everything. That second arrangement makes it possible to ask what a message does beyond delivering information to someone who lacks it.

The researchers gave each member up to four generated tokens to identify a clue or pass. The program copied the original wording onto the board. It removed duplicate entries and rejected references to clues the sender could not see. An agent could draw attention to a piece of evidence. It could not embellish the wording, append a long argument or use the board to announce a confident answer.

What remained of the allowance went towards private reasoning and the final vote. This detail matters because four copies of a model can easily consume four times the resources of a single run. On the sixty held-out questions, the total generation cap for each arrangement was either 64 or 128 tokens. The four-agent setups divided that total. The solo agent had the whole allowance to itself.

## The team that could send but could not read

The cleanest comparison involved a second version of the board. The program kept the exact same choices about which clues to send. It charged the agents for making those choices, and each agent retained its own attempted contribution. Then the program hid the delivered board before asking for the final answers. The agents had already paid for the meeting. What they lost was the chance to see what the others had underlined.

When every clue was available from the beginning, that change took the team from 29 correct answers to 17. Four independent voters got 18. At the larger allowance, a single agent that had all the clues and all the tokens got 24. Across both allowances, the visible board got 29. This gives a fairly specific picture of the benefit in this experiment: identifying a fact for a colleague to read again could change the resulting vote.

There is another way to count the independent attempts. Instead of accepting the majority’s answer, a grader with access to the key can give the group credit whenever any one member got it right. That generous rule raised the independent group’s score on shared evidence to 21. The board team still solved eight more questions. A procedure that merely selected the correct answer from those four existing attempts could not have reached 29.

The more intuitive case, where evidence was split between seats, also produced a less tidy result than the evacuation story suggests. At the larger cap the board recovered fifteen questions the voters had missed. It also lost five the voters had solved. Ten extra correct answers is the net difference. For a team designing a review process, the five losses are worth keeping in the record. A message that redirects attention can redirect it towards the wrong clue.

## What an engineering team could measure

The authors released the scripts and recorded results, including the clues selected and the final votes. On their 64 GB M3 Max, the complete exercise took about forty minutes after the model download. A developer can first inspect one question twice, with shared and divided evidence, and compare the ordinary vote with the answers produced after messages were delivered. The record can show exactly what the agents were allowed to read when their answers diverged.

The controls address the cost of generating words. They do not settle the cost of waiting. Independent agents can work in parallel, whereas a team that consults a board needs to finish choosing messages before anyone can read them. A service with a response deadline would also have to count that pause and the time it takes to select the final result. Equal token budgets answer a narrower and more reproducible question.

The experiment used one model, one set of multiple-choice tasks and a board that accepted only references to facts already in the problem. A software team letting its agents exchange proposals, test output and free-form objections would be trying a different intervention. Here, five questions were reserved for development. The sixty that remained were enough to reveal something more precise than an overall win for teamwork: on some problems, the missing piece was a second look at evidence that had been there all along.

## References

- Burtenshaw, B. (2026). *Training swarms: scripts and recorded results*. https://huggingface.co/buckets/burtenshaw/training-swarms
- Burtenshaw, B., & Rasul, K. (2026). *When does it help to let a swarm talk?* https://huggingface.co/blog/training-swarms-part-2
- *HiddenBench: Assessing Collective Reasoning in Multi-Agent LLMs via Hidden Profile Tasks* (2025). https://arxiv.org/abs/2505.11556
