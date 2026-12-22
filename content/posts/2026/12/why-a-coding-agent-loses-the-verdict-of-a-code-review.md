+++
title = "Why a Coding Agent Loses the Verdict of a Code Review"
description = "A memory benchmark separates two reasons a coding agent can miss an answer. One shows up before the model that ranks search results ever sees the evidence."
tags = ["agents", "research", "tools"]
date = 2026-12-10T06:24:48+01:00
draft = false
+++

Message 341 contains the verdict on a code review. A test meant to exercise a streaming update had created a call whose result was already complete. The reviewer pointed to the lines in the test and recorded the revision under review. Someone returning weeks later might remember the feature: reasoning traces had become clickable in pull request 108. None of those identifying words appear in the message that explains the defect.

David Corvoysier chose that exchange to explain a problem with memory for coding agents. The words that identify the job sit sixteen tool calls and results away from the reviewer's finding. An archive can hold every byte of the session and still give a convincing impression that the answer has been lost. The developer asks about a feature. The words that would help a search engine find the answer describe a test fixture.

## A question someone might actually ask

Corvoysier built recall-eval around this distance between what a person remembers and what the machine recorded. Its questions ask about a decision, an investigation or a verdict. A contributor looking for a past decision is unlikely to remember the precise sentence that announced it. Someone who remembers that sentence may have little need for a memory tool in the first place.

The questions name the subject while withholding the answer. Rules limit how much wording the question can share with the evidence. A correct result may point to the original message or to a later passage that repeats the finding. A commit message that accurately restates the verdict can therefore earn the same credit as the review. That is a useful concession to how software work proceeds. The most accessible record of a decision is often the one written after the decision was made.

The dataset contains 676 questions across six sets. Four draw on actual coding sessions. Two controls use the same programming chats in English and Chinese, without calls to tools. Holding the conversations constant across those languages gives the comparison a useful anchor. A tool can do well on discussions about programming while struggling with the records produced by programming itself.

## Where the answer disappears

The baseline uses a familiar division of labour. A keyword search selects thirty messages. A second model reads that shortlist, estimates how well each message matches the question and returns the best eight. A developer inspecting a disappointing result might reasonably try a stronger second model. That has a chance of helping when the answer finished ninth. Its chance is zero when the first search left the answer out of all thirty.

The controls make that distinction visible. On ShareGPT the search and reranking system put an answer in the top eight for 96% of questions. In the coding-session sets, the initial shortlist lacked an answer for 19% to 33% of questions. Two systems can report the same disappointing final score and require entirely different repairs. Improving the order tackles one failure. Changing what counts as a searchable passage tackles another.

The alternative that Corvoysier tested, funes, indexes sessions locally and returns passages with their origins. It can include neighbouring turns with a match. If a tool result uses a different vocabulary from the instruction that prompted it, retrieving some of their shared exchange can restore the connection. In the published comparisons, including nearby turns added 15 to 30 percentage points on coding records and at most one point on ordinary chat. That difference makes a stronger case for keeping the exchange together than the tool's overall position on a leaderboard would.

## The price of returning more text

A result can contain several messages, which creates a second measurement problem. If the only goal were to include the answer somewhere, a tool could return an entire session. A perfect retrieval score would leave the next agent with the original job of finding the useful sentence. It would also consume the space in which the agent needs to read current files, follow new instructions and explain its decision.

The scorer therefore reports the size of the reply alongside the number of questions answered. In one public run, funes found evidence among eight hits for 87 of a hundred questions, but only 38 searches put it first. The median reply contained 15,656 characters. For a developer choosing how much history to hand to an agent, those three numbers describe different experiences. Finding evidence somewhere in a substantial bundle is useful. Placing the decisive passage first saves the reader another search.

Corvoysier tuned funes on these questions. Its scores of 82% to 92% across the coding sets are therefore evidence of what the design can recover on familiar material. An engineering team considering it for a private repository would learn something different by setting aside real questions before adjusting the tool. A failed build, a rejected design and an exception that someone agreed to make all leave different traces, even in one team's archive.

Back in the review of pull request 108, a search result that simply names the feature can send a developer to the right neighbourhood. The evidence the developer actually needs is smaller and more exacting: the test had supplied a finished result to a call that was supposed to be in progress. That sentence tells the next person what to change. Its distance from the name of the feature is something a memory test can now measure.

## References

- Corvoysier, D. (2026). *Can Your Agent’s Memory Find the Answer?* https://huggingface.co/blog/recall-eval
- Corvoysier, D. (2026). *Funes recall evaluation results*. https://huggingface.co/datasets/dacorvo/funes-recall-eval
- Hugging Face (2026). *Funes*. https://github.com/huggingface/funes
- Hugging Face (2026). *Recall-eval*. https://huggingface.co/datasets/huggingface/recall-eval
