+++
title = "The model knew the word but could not say it"
description = "A bilingual study found that language models often recognised words they repeatedly failed to produce. A one-letter cue unlocked many of those words, while the models' verbal self-reports missed the difference."
tags = ["research", "models"]
date = 2026-11-30T04:15:00+01:00
draft = false
+++

Twenty-one times, Qwen2.5-72B read a definition of the belief that countries should manage international relations independently, without collaboration. Twenty-one times, it answered “isolationism.” The expected word was “unilateralism.”

The model still selected “unilateralism” when researchers put it among four choices and rotated the order of those choices. When they gave the model the first letter, *u*, it produced the target in 20 of 20 new samples. A fresh attempt without the letter produced it zero times. So did a wrong-letter cue.

That episode is one of the examples in *Knowing Without Naming*, a study by Yuhan Xia, Jinming Zhang, Yucheng Lin, Yunfei Long and Massimo Poesio. Their result describes a gap between recognition and production in language models, and between the signals a model computes and what it can say about its own failure. The paper has been accepted to Findings of EACL 2027, and the authors have released their data and code.

## A test of words that would not appear

The researchers built 2,406 definition-to-word items in English and Chinese. They removed proper names and screened definitions for ambiguity. Six instruction-tuned, open-weight models then completed a set of tasks in fresh contexts: naming the word from its definition, estimating whether they could recognise it, choosing it from four options, reporting partial access after a failed answer, describing their own state, and defining a word that was supplied to them.

The production test gave each model 21 chances: one greedy answer and 20 sampled answers. A “strict failure” meant that no acceptable answer appeared. This is a practical threshold rather than proof that the model assigned the target zero probability. With no successes in 20 samples, the paper notes, the one-sided 95 percent upper bound on the per-sample probability is still about 14 percent.

Strict failures were common. Depending on the model, they covered 15 to 29 percent of the English items and 57 to 72 percent of the harder Chinese set. The recognition test then showed the target with three distractors in four different positions. A recognition-positive failure required at least three correct choices; a recognition-negative failure allowed no more than one.

Among failures with a clear recognition result, recognition-positive cases outnumbered recognition-negative ones by 11.2 to one in English and 4.9 to one in Chinese. A later sweep reproduced the taxonomy across 14 models from seven lineages. Larger models failed less often, but the recognition-to-nonrecognition ratio did not rise steadily with scale.

## Recognition alone was not enough

A multiple-choice result can exaggerate what a model knows. A model can compare the definition with four visible options and infer the best fit without holding a retrievable representation of the target. Xia and colleagues therefore treated recognition as a filter, not a diagnosis.

They replaced the target with the strongest definition-compatible non-answer and measured how often the model endorsed that decoy. The models chose it in 27.6 to 41.2 percent of cases. When the target returned, selection rose by 48 to 61 percentage points in English and 48 to 54 points in Chinese. Stronger adversarial and reverse-definition controls compressed the original ratios. Under the harshest combined count, the Chinese result inverted, which the authors report as a boundary condition rather than dismissing it.

The paper also compares its task with human tip-of-the-tongue research. In the classic experiments of Roger Brown and David McNeill, people who could not retrieve a word sometimes knew its first letter, approximate length or sound pattern. Endel Tulving and Zena Pearlstone later separated information that is available in memory from information that a person can access without help. The new study borrows that operational distinction. It does not claim that a model has the subjective experience of a person struggling for a name.

## One letter changed the outcome

The study's strongest test removed the answer choices. After a strict production failure, the researchers supplied the first letter in English or first character in Chinese and asked again. They compared that run with a matched retry that used the same prompt and 20-sample budget but no cue.

The matched retry recovered 11.2 percent of the English targets. The correct first letter raised that rate to 61.6 percent, a gain of 50.3 percentage points. In Chinese, the corresponding rates were 4.5 and 34.3 percent, a gain of 29.8 points. The increase appeared in all 12 combinations of model and language. A wrong first unit pushed production below the uncued retry, showing that the effect depended on the form of the target.

The researchers then aimed the same type of cue at invented strings, stored wrong words and the target. The models produced none of 1,600 English pseudowords and one of 1,596 Chinese pseudowords. They sometimes produced a real-word decoy. On the same source items, however, they produced the target 2.0 to 2.9 times as often in English and 1.6 to 2.0 times as often in Chinese when both answers were scored alike.

These controls narrow the explanation without settling it. The cue may retrieve a stored word, or it may constrain a search through stored vocabulary until the model finds a word that fits both the definition and the supplied form. Both accounts predict almost no pseudoword production. An English comparison matched targets and decoys for definition fit and still favoured the target by 28.9 percentage points, but it rested on 44 items with a wide interval. The Chinese comparison was null.

## The model's report missed the state

The researchers also asked models to label a failure as a tip-of-the-tongue state or as not knowing. If those answers exposed the behavioural distinction, the first label should have appeared more often for recognition-positive failures.

It did not. Asked within the failed naming episode, the pooled odds ratio was 1.06, with an interval from 0.75 to 1.50. A fresh-context analysis across a larger model sweep gave an odds ratio of 0.90, with an interval from 0.74 to 1.09. Report rates varied by more than two orders of magnitude across model families even while the underlying recognition-positive counts stayed within a much narrower range. The authors describe report style as a lineage trait rather than a dependable readout of the failure state.

Other signals carried more information. Candidate entropy, a model's estimated probability that its answer was true, a probe trained on hidden states and a token-level prediction of whether recognition would succeed all separated failed from successful production to some degree. A verbal confidence rating from zero to 100 remained at chance. Two of those useful signals, the hidden-state probe and token-level recognition estimate, were available before the model produced the target.

This does not establish self-knowledge. A simple item-difficulty baseline beat every hidden-state probe in Chinese, and agreement among the other models was a stronger predictor than any probe. The paper presents these signals as possible deployment measurements, not evidence of introspection.

## What the experiment leaves open

The findings apply to single-word retrieval from definitions in two languages. The models had open weights, and most causal tests used the six Qwen 2.5 and Llama 3.1 systems rather than every model in the 14-model sweep. Recognition distractors, answer-key judgments and definition uniqueness all introduce uncertainty. A human audit agreed strongly with machine judgments on synonyms and paraphrases but much less on whether a definition admitted only one answer.

The cross-language difference cannot be assigned to language alone. The English and Chinese datasets differ in difficulty, frequency measures and register, while a first Chinese character carries more information than a first English letter. The paper calls Chinese a boundary condition, not a clean replication. It also lacks a human group tested on the same items, a comparison that would require familiarity norms and a different experimental protocol.

The practical lesson is narrower than a general test of whether a model “knows” something. When naming matters, asking the model whether it knows the answer is weak evidence. Recognition checks, form cues and model-computed signals can expose failures that a verbal confidence report does not. The result also cautions against treating one unsuccessful generation as proof that information is absent.

For the example that opened the study, the behavioural difference fit into a single character. The definition had already produced “isolationism” 21 times. On the next set of attempts, the researchers added *u*, and “unilateralism” appeared 20 times.

## References

- Brown, R., & McNeill, D. (1966). *The “Tip of the Tongue” Phenomenon*. https://doi.org/10.1016/S0022-5371(66)80040-3
- Levelt, W. J. M., Roelofs, A., & Meyer, A. S. (1999). *A Theory of Lexical Access in Speech Production*. https://doi.org/10.1017/S0140525X99001776
- Sok, K., et al. (2026). *Can Language Models Retrieve the Words They Cannot Generate?* https://arxiv.org/abs/2610.23400
- Tulving, E., & Pearlstone, Z. (1966). *Availability versus Accessibility of Information in Memory for Words*. https://doi.org/10.1016/S0022-5371(66)80048-8
- Xia, Y., Zhang, J., Lin, Y., Long, Y., & Poesio, M. (2026). *Knowing Without Naming: Availability Without Accessibility in Language Models, and the Tip-of-the-Tongue Talk That Misses It*. https://arxiv.org/abs/2611.35380
