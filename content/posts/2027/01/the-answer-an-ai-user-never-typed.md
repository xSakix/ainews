+++
title = "The answer an AI user never typed"
description = "An agent offered three file formats. A person asked for a fourth. Three models replaying the conversation all picked Word, revealing a blind spot in user simulation."
tags = ["research", "agents"]
date = 2027-01-01T04:00:00+01:00
draft = false
+++

The agent offered three ways to deliver the work. It could produce a Word document, write Markdown files or record an audio narration. The person at the keyboard typed four letters: html. When researchers replayed that exchange for three models acting as the user, each chose the Word document. All three answered the question. None asked for the file the person wanted.

Zihan Chen and colleagues at Stevens Institute of Technology, Columbia University and the University of Massachusetts Boston drew that example from an actual conversation. Their December 30 preprint asks what happens when an agent writes the question, chooses what to put on the menu and then relies on another model to play the person answering. That arrangement is attractive to anyone testing an assistant. It lets a team replay thousands of conversations without recruiting thousands of people. It also gives a cooperative partner the power to make a poor question look good.

## What a click settles

The team collected 21,289 clarifying questions put to more than 3,000 people. One set of public records followed open-source developers working with coding assistants. The other captured general users. The records preserved something a transcript of the model’s prose alone might lose: which options the interface offered, which one a person clicked and whether they used the space to type an alternative. A click on the second choice looks as brief as a click on the first. It can put the project on a different course.

The distinction matters when a product team asks whether an interruption was worth it. An assistant that asks about an unfamiliar preference might learn something essential in one turn. An assistant that describes the action it had planned anyway and gets a click on its first option might have bought permission, reassurance or very little. Looking only at completed tasks, the two interactions can appear identical. The researchers went back to the answers people actually gave.

Developers confirmed the first option in 59% of questions. In 31% they redirected the assistant, and in 10% the question remained open. Among general users the balance changed: 33% confirmed, 46% redirected and 21% left the question open. A team tuning its assistant on developers’ clicks alone could see confirmation as the usual outcome and miss the largest category in the other group. Even weighting the developer data by person made little difference to that part of the result, although the ten most active developers accounted for more than a quarter of the questions.

## The answer outside the menu

Choosing the second listed option and typing an entirely new one both redirect the assistant. For an evaluator, there is a consequential difference between them. The second option was already within the agent’s view of the job. The free-text field can introduce a requirement the agent has never considered. Remaining silent is different again. The product might have to wait, abandon a step or proceed with whatever default it can justify. A simulator that always clicks an answer scarcely tests any of those situations.

Chen’s team replayed a sample of the observed questions for three Claude models. On that subset, developers typed something else or supplied no answer in 17% of cases. General users did so in 34%. For the model stand-ins, the highest rate was 4%. The models had the conversation leading up to the question. In some conditions the researchers even supplied information an agent normally lacks, including what the person said later in the session or how frequently people depart from the menu. Giving the model a rate to imitate did not make its individual choices resemble the human distribution.

Earlier research by Daeheon Jeong and colleagues explored why an assistant pressed into service as a user might remain unusually helpful. They studied differences inside models when the same dialogue was presented from the assistant’s perspective and from the user’s. Adjusting the resulting signal could make a model exhibit more user-like behaviour. It could also exaggerate that behaviour and swamp the individual profile the simulation was meant to reproduce. A model instructed to be less accommodating can become an equally implausible customer in the opposite direction.

## When a question changes the job

The new study measures something narrower and easier to inspect than whether a simulated person feels real. Take the same menu, in the same context, and count the decisions that the menu failed to anticipate. The authors have published code and answer-rate tables, so an evaluator can distinguish a person who preferred another listed option from one who supplied a new requirement. Counting only the first-option rate would mix the two. Counting only abandoned tasks would miss the person who stayed, typed four letters and rescued the job.

There is a limit to what the logs can establish. An agent’s first option is a plausible guess about what it would do unprompted. For an answered question the researchers cannot go back and observe the same agent doing the same job without that answer. They propose an experiment that withholds some questions at random. That would let a team measure whether the person’s intervention changed the deliverable and whether the agent followed the correction. The published rates describe recorded interactions in two populations, not a universal target for how often an assistant should ask.

In another exchange the agent asked a developer how to handle a duplicate question. It offered to substitute something from the agenda or skip the turn. All three stand-ins chose the substitution. The developer saw something usable in that recommendation and asked whether it could be used to rephrase the original question. The menu had supplied the raw material. The person supplied the third choice.

## References

- Chen, Z., Zhu, D., Li, Z., & Zheng, L. N. (2026). *Asking or Confirming? How People and Simulated Users Answer AI Agents’ Clarifying Questions*. https://arxiv.org/abs/2612.49042
- Chen, Z., et al. (2026). *Asking or Confirming?* Code and answer-rate tables. https://github.com/ZihanChen1995/asking-or-confirming
- Jeong, D., et al. (2026). *Investigating Assistant Bias in LLM User Simulators Using a Role Vector*. https://aclanthology.org/2026.findings-emnlp.2426/
