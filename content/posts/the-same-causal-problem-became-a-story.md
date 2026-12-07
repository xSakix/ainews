+++
title = "The Same Causal Problem Became a Story and Models Failed"
description = "Three models solved explicit counterfactual rules at 97.38% accuracy, then fell to 32.46% when the same mechanisms and evidence became narratives. The gap survived a length control and human review."
tags = ["research", "models"]
date = 2026-12-07T04:07:33+01:00
draft = false
+++

A reviewer in Guangzhou scrolls through a story about a tide simulator. A crash has echoed through an exhibition hall; a boat rocks at its mooring; four recorder strips show red, green, green, green. In the margin, the reviewer has three labels to choose from: yes, no or unknown.

*The scenes that open and close this article are illustrations; the people in them are invented.*

The rules that connect the simulator's wires, sensors and calibration lights are all in the incident record. Nothing is missing. Yet the reviewer must recover those rules from the events of a story, keep the observed conditions separate from the hypothetical change and decide whether every state that fits the evidence leads to the same result.

That is the test behind CausalNarrative, a preprint by Bowen Deng, Jingyu Yang and Daifeng Li at Sun Yat-sen University. Three language models averaged 97.38% accuracy when the causal problems were written as explicit rules. Their accuracy fell to 32.46% when the same problems were expressed as natural narratives, close to the 33.33% expected from random guessing.

## The answer comes from every compatible world

Counterfactual reasoning asks what would have happened under an intervention that did not occur. The problem differs from predicting the most likely outcome. A conclusion is definite only when the evidence and causal mechanism rule out every alternative that would produce a different answer.

The researchers built their benchmark from finite structural causal models. Each model contained ten hidden binary conditions, an operating mode, intermediate states and a target outcome. Logical rules using AND, OR, XOR and NOT connected them. Because ten binary conditions produce only 1,024 possible hidden states, the authors could enumerate every state rather than ask another model to supply the answer.

For each problem, the system first finds all hidden states that match the observed operating mode, outcome and diagnostic records. It then changes only the operating mode and recomputes what follows. The correct answer is yes if every compatible state produces the target outcome, no if none does and unknown if the set contains both.

Unknown therefore has a precise meaning. It does not mean that the answering model feels uncertain. It means that the evidence leaves at least two compatible worlds with different counterfactual outcomes. In some benchmark problems, no more than 6.25% of compatible states support the minority outcome. A model that chooses the plausible majority instead of checking for the rare counterexample gives a definite answer where logic permits none.

Earlier benchmarks established formal tests for causal reasoning. CLadder generated questions across association, intervention and counterfactual levels and used a reasoning engine to obtain labels. CounterBench concentrated on counterfactual questions and reported that a guided search method could lift several models above ordinary prompting. CausalNarrative narrows the question further: what happens when the formal structure stays fixed but the reader must extract it from a story?

## One thousand problems became four thousand texts

The authors created 1,000 source problems with a nearly balanced set of yes, no and unknown labels. The core contains triplets that share the causal mechanism and the observed outcome but vary diagnostic evidence enough to produce each of the three answers. Other variants remove a necessary record, duplicate a record or remove the factual outcome. Those changes test whether a model notices when evidence becomes insufficient and whether it ignores redundant information.

Each source problem became one explicit rule text and three narratives, for 4,000 main evaluation texts. Kimi, DeepSeek and GLM each generated one approximately 900-word story from the same mechanism, observations and diagnostic records. The question and reference answer remained attached to the formal source problem.

Natural-language generation creates a risk: a story can accidentally change the evidence. Two annotators therefore reviewed 600 narratives, and a third resolved disagreements. They judged 553, or 92.17%, to preserve the source answer. Agreement between the first two reviewers was 93.17%, although their Cohen's kappa of 0.570 showed that the remaining cases were not trivial to classify.

The paper does not claim that every generated story was equivalent to its rule text. Thirty-five reviewed narratives were invalid and 12 uncertain. Instead, it reports results both for the whole set and for the subset that human reviewers confirmed. On those 553 valid narratives, mean accuracy was still only 33.56%.

## Length did not explain the collapse

Kimi K3, DeepSeek V4.1 Flash and GLM-5.3 served as evaluators. Every combination of evaluator and narrative generator ran three times at high reasoning effort. The main experiment produced 36,000 evaluations. A control added another 9,000.

The explicit rules averaged about 674 words, while the stories averaged about 1,095. A model might simply lose relevant facts inside the longer input. Prior work supports that concern. *Lost in the Middle* found that models often use information less effectively when it sits between the beginning and end of a long context. LongPiBench later separated absolute position from the distance among multiple relevant facts and found that spacing remained a problem even when models handled absolute position better.

CausalNarrative addressed length directly. The authors expanded every rule text deterministically to an average of about 1,089 words, almost the same as the stories, without hiding its structure. Accuracy on these extended rules remained 97.01%. The gap between the long rules and narratives was 64.56 percentage points.

The result isolates representation better than a comparison between unrelated datasets would. The mechanism, evidence, query and correct label stay constant. The narrative adds a separate job before causal inference begins: find the premises, connect statements across sentences and distinguish a fact observed before the intervention from a condition that remains fixed afterward.

## The benchmark cannot say where each model failed

The authors propose several failure paths. A model might overlook one diagnostic record, which expands the set of compatible states and can turn a definite answer into unknown. It might treat a plausible hidden condition as an observed fact, exclude the rare counterexample and answer yes or no without justification. It can also carry a factual outcome across the hypothetical mode change instead of recomputing downstream states.

The aggregate scores do not distinguish among those errors. That requires analysis of predictions within triplets and across evidence variants. The paper also uses one dependency skeleton, Boolean mechanisms and equipment-operation stories. It evaluates three model families whose names and versions belong to late 2026, but it does not test every frontier system or another language.

Human review leaves another boundary. It sampled 600 of 3,000 narratives and confirmed answer preservation in more than nine of ten. Invalid stories still exist, and moderate kappa indicates that deciding whether prose preserves a formal answer can itself demand judgment. The near-random result on the confirmed subset makes those flawed stories an inadequate explanation for the full gap, but it does not turn the benchmark into natural human conversation.

The larger caution concerns what a benchmark score means. A model can perform a counterfactual operation when premises arrive as a list and fail when those premises are distributed through events. High accuracy on explicit mechanisms measures the second half of the task. Many real uses begin with the first half: turning reports, testimony, logs or case histories into the structure on which reasoning depends.

The reviewer marks the story valid and moves to the next row. In the adjacent file, the same mechanism occupies a short list of rules that three models solve almost every time. On this page it still runs through an exhibition hall, scattered among the crash, the boat and four colored strips.

## References

- Chen, Y., Singh, V. K., Ma, J., et al. (2026). *CounterBench: Evaluating and Improving Counterfactual Reasoning in Large Language Models*. https://arxiv.org/abs/2502.11008
- Deng, B., Yang, J., & Li, D. (2026). *CausalNarrative: Benchmarking Counterfactual Reasoning in Large Language Models with Corresponding Rules and Narratives*. https://arxiv.org/abs/2612.07472
- Jin, Z., Chen, Y., Leeb, F., et al. (2023). *CLadder: Assessing Causal Reasoning in Language Models*. https://arxiv.org/abs/2312.04350
- Liu, N. F., Lin, K., Hewitt, J., et al. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. https://doi.org/10.1162/tacl_a_00638
- Tian, R., Li, Y., Fu, Y., et al. (2025). *Distance between Relevant Information Pieces Causes Bias in Long-Context LLMs*. https://aclanthology.org/2025.findings-acl.28/
