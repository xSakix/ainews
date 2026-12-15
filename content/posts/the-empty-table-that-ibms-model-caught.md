+++
title = "The Empty Table That IBM’s Model Caught"
description = "IBM trained a small model to write checks for a request before trying to answer it. A missing row shows what the approach can fix. Two ways of grading the same table show where its authority ends."
tags = ["research", "tools", "models"]
date = 2026-12-15T04:05:00+01:00
draft = false
+++

The Moon can be visible in daylight. In an example published by IBM Research on December 14, the request was to explain why in a table. One column would name each reason and another would explain it. Each cell could contain at most 20 words. The first answer had a heading. Underneath it there was nothing.

An ordinary chat could have ended there, leaving the person who asked the question to point out the omission. In IBM’s demonstration, a short Python program had already set the conditions for accepting an answer. One check found that there were too few lines for a table. Another looked for an explanation of the Moon and found none. The system tried again. The next answer contained three rows of reasons and explanations.

## Who writes the test?

The researchers had trained a generator on top of a Granite language model. Its job was to read a request and write a program to fulfil it. The program could do some work in Python and assign other work to a model. It could also attach a check to a particular call. IBM used Mellea, an open-source library for combining ordinary program logic with model calls. A developer inspecting the Moon example can see which conditions must hold before the program accepts the result.

The distinction between two of those conditions is easy to miss when reading a finished table. Counting words is an operation that Python can perform. The check can identify a cell that exceeds its allowance and give the next attempt a specific reason to shorten it. Deciding whether a short sentence actually explains daytime visibility is a different task. In the example, the program assigns that judgment to a model. Both checks return a verdict. Only one of them can be settled by counting.

There is a decision before either verdict. Somebody has to recognise what the request requires. Here, that responsibility belongs to the generator. If it remembers both column names but forgets the word limit, an answer can pass every test the program runs while still violating the request. A person reviewing the trace can compare the checks with the original wording. A green result on its own contains no record of a requirement that never became a test.

## Teaching a model to write a program

Shanmukha Guttula and colleagues described the method in a December 4 preprint. The team trained adapters while keeping the underlying Granite weights fixed. For the initial stage, a larger model generated examples pairing instructions with programs. The team retained programs that ran and passed quality checks. It used about 34,000 pairs for the three-billion-parameter generator and 24,000 for the eight-billion-parameter one. In a subsequent stage it sampled and executed several proposed programs for each instruction.

A programmer usually knows in advance which function a test belongs to. Here the generator also decides how many model calls the job needs, where to put the check and which call to repeat if a result fails. Rerunning the entire program would discard work that had already passed. Regenerating the program itself would even give the system a fresh opportunity to change the conditions for success. Keeping the program fixed lets an observer distinguish a repaired answer from an easier test.

The authors tried simpler alternatives. Asking the base model to write programs without that training, fine-tuning it only on answers and asking it to critique and revise its own answers did not reproduce their instruction-following gains. A separate agent that broke a request into tasks and checked the combined result scored below direct answering at the smaller size and roughly matched it at the larger size. Splitting work into steps was insufficient in those comparisons.

## What another attempt bought

The useful comparison for a retry is what else the system could have done with the extra computation. In one experiment IBM held the generated programs fixed and ran them with and without local repair. On seven instruction-following benchmarks, the smaller model gained 2.0 points over direct answering even before repair. Repair then added 2.3 points. For the larger model the corresponding gains were 1.9 and 1.7 points.

The researchers also sampled several complete answers and selected the best. In their comparison, local repair used about 188 extra generated tokens per task at the smaller size, against about 495 for best-of-several selection. The latter gained slightly more on instruction following. These token counts include model-based validation. They are averages over ten benchmarks and measure generated text, so they cannot settle how long a user would wait. The sampling settings also differed between methods.

Across ten benchmarks in the main evaluation, the smaller model with generated programs averaged 47.2 points, close to the larger model’s 48.4 when it answered directly. The larger model also improved when given the same method. Requests with countable conditions were particularly amenable to repair. There is a concrete difference between telling a model that an answer seems weak and identifying the precise cell that broke a stated limit.

## Two graders read the same answers

On the TreB table benchmark, exact matching and model-based grading moved in opposite directions. For the eight-billion-parameter model, the exact-match score rose from 0.1 to 19.0. The model judge’s score fell from 60.8 to 58.4. The smaller model showed the same disagreement in direction. An evaluation that reported only exact matching would have missed it. Reporting only the judgment score would have obscured a change in how often the output matched the expected answer.

IBM’s hosted demonstration lets a reader inspect the generated program and the retry trace. Another run may produce different checks, and exhausting the retry allowance can still leave an unsatisfactory answer. In the recorded Moon example, the first failure is one a reader can verify without knowing any astronomy. There are two column names and no rows. On the second attempt there is finally something underneath the headings for a reader to judge.

## References

- Guttula, S., et al. (2026). *Programmatic Inference: Compiling Language-Model Requests into Self-Verifying Programs*. https://arxiv.org/abs/2612.08326
- IBM Research (2026). *Programmatic Inference: Compiling Requests into Self-Verifying Programs*. https://huggingface.co/blog/ibm-research/programmatic-inference
- Mellea contributors. *Mellea: a library for writing generative programs*. https://github.com/generative-computing/mellea
