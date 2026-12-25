+++
title = "The edit that readers rejected"
description = "Eight model judges favoured essays rewritten sixteen times. A blinded comparison with readers found that the way the editor was allowed to change a draft mattered."
tags = ["research", "tools"]
date = 2026-12-25T04:14:00+01:00
draft = false
+++

A reader sits down with two answers to the same question. Both were written by Claude. Nobody tells the reader which one came first. One answer has already had sixteen opportunities to improve: a model read the whole essay, criticised it and wrote it again. The other is the first draft. If a Claude model were making this choice, the contest would be nearly over before it began. The people who took part in the experiment almost never picked the answer Claude favoured.

Su Hyeong Lee, Jordan Fisher and Ben Levinstein designed that comparison around a familiar editorial decision. A writer can keep working on an explanation almost indefinitely. At some point someone has to decide whether the new version is better enough to replace the old one. A program that runs a test suite has an independent piece of evidence: a test that failed yesterday can pass today. An essay on an open conceptual question comes with no such answer key. A second language model can give a verdict quickly, and the verdict can sound remarkably like an editor’s.

## Two ways to spend an edit

The researchers started from fifty answers written by Opus 4.8. For each answer they kept the original and let the work proceed along two branches. On one branch the model could reconsider everything. Each critique supplied a reason to change an essay whose argument, structure and wording were all available for replacement. By the end, a model judging the result had the accumulated effects of sixteen whole-document decisions in front of it.

The local editor faced a quite different desk. Each round began in a fresh conversation with the task, the rules and a brief record of earlier actions. The essay itself was put away. To change a passage, the editor first had to ask to see it. One replacement could cover at most three consecutive paragraphs. The editor could also leave the text alone. Sixteen visits to that desk gave the model sixteen opportunities to find a defect without requiring it to find sixteen defects.

Keeping both branches mattered. If the study had compared only the first draft with the sixteenth rewrite, a taste for shorter or less edited prose might have explained much of the result. The locally edited draft had also been through sixteen rounds. Readers could choose between two documents that had received repeated attention from a model, with the original subject and starting text held fixed.

The questions put to the judges also separated decisions that an overall score can hide. An answer might contain sound reasoning and still lose the reader halfway through. A reader might find two versions equally useful even while preferring the prose of one. The questionnaire gave people room to say so. That distinction matters when interpreting the headline number. Eight per cent choosing a version on quality does not entitle anyone to assign the remaining ninety-two per cent to a single reason for rejecting it.

## What the judges agreed on

Five Claude judges preferred the deeply rewritten essay to the initial draft in 98–100% of comparisons. Three GPT judges chose it in 69–86%. Changing model family softened the preference but kept its direction. A team looking for a second opinion could have sent the same work to a second supplier and received what appeared to be independent confirmation. Across the blinded human judgments, the corresponding figure was 8%.

The local edits produced a quieter result. Compared with the original draft, 46% of human quality judgments favoured the locally edited version and 38% called them equal. Asked about usefulness, 70% regarded the two as equally useful. By contrast, when people saw the deeply rewritten version beside the locally edited one, they chose the deep rewrite in only 8% of quality judgments. A reader who accepts a repair to a paragraph can reasonably object to what happens when the whole argument is repeatedly recast.

Even the GPT judgments contained a clue to the split. When comparing the two editing methods, those models frequently identified the deeply rewritten document as the one that needed further revision. They nevertheless tended to choose it when asked for the better essay overall. A system that stores only the winning document and its overall grade would discard the very part of the assessment that came closest to the human response.

The experiment does not identify a universally best number of edits. It follows model-written answers to open conceptual questions under specific revision instructions. Someone correcting a wrong date has evidence about that change which none of these essay judges had about overall quality. A person rewriting a paragraph for a named audience also knows something a generic question about better writing leaves out: who must understand the paragraph and what they need it for.

Consider the reader’s pair of essays again. One could tell the reader that eight machine judges examined the work, that two families of models agreed on the winner and that the writer spent sixteen rounds addressing criticism. Every one of those details could inspire confidence in the editorial process. In this experiment the best evidence about the answer that someone would actually choose came from keeping the first draft long enough to put it in front of them.

## References

- Lee, S. H., Fisher, J., & Levinstein, B. (2026). *When Models Prefer What Humans Strongly Reject: Revision in Open-Ended Domains*. https://arxiv.org/abs/2612.40127
