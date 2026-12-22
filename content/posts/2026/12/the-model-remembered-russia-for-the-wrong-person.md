+++
title = "The Model Remembered Russia and Answered for the Wrong Person"
description = "Editing one person's country made nine of ten language models give the new capital for another person whose old country was unchanged. The study traced the error to a sparse routing circuit: the second memory remained intact, but the model read from the first."
tags = ["research", "models"]
date = 2026-12-08T04:10:51+01:00
draft = false
+++

A graduate researcher writes two names on a whiteboard and draws an arrow from each to Russia. The model answers Moscow for either person. The researcher wipes out Amanda's arrow, points it toward France inside the network and leaves Ivy's line untouched. Asked about Ivy, the model says Paris.

*The scenes that open and close this article are illustrations; the people in them are invented.*

The edit touched Amanda. Ivy's country was still Russia inside the network. Yet nine of ten open-weight models answered for the wrong person, according to a preprint by YuJie Huang, WenWu He and Zhuo-Xu Cui. Their experiments reveal a failure that ordinary accuracy tests cannot see: when two entities share one answer, a model can route both questions through the same source and appear correct until one fact changes.

## Correct answers concealed the shared source

The researchers tested ten instruction-tuned models from the Qwen3, Gemma3, Qwen2.5 and hybrid Qwen3.5 families, ranging from 4 billion to 32 billion parameters. Their simplest prompts contained two people with the same country, followed by a question about one person's capital.

Before an edit, Moscow is correct for both Amanda and Ivy. An evaluator sees the right word but cannot tell which sentence supplied it. The model may preserve two independent associations, or it may treat the repeated value as one source and point both people toward it.

The team exposed that hidden choice by replacing the internal representation of only the first person's country. Across a held-out test set, the intervention produced 1,153 cross-person spillovers. Nine models reported the first person's new capital for the unchanged second person. In 99.1% of those failures, the edited person appeared first in the prompt.

The order effect mattered. It suggested that the model did more than spread a new value through nearby activations. Something in the original forward pass had marked the later person as sharing the earlier person's source.

## The memory survived while retrieval moved

The authors call the mechanism Shared-Source Pointer Retrieval. It has two stages, separated across the network.

Early attention heads compare the two statements while both still carry the same country. These heads write a shared-source cue onto the later person. After the edit, a different set of late attention heads reads that cue when the model reaches the question. Those heads steer the query toward the earlier sentence's value.

The late stage is sparse. Depending on the model, eight to 20 softmax attention heads carried most of the effect. Together they operated in a three-dimensional positional subspace that represented sentence slots. Reversing the steering direction did more than repair the test: it swapped distinct-country answers in as many as 99.5% of pairs.

The strongest evidence came from the unchanged memory. A layer-by-layer probe found that Ivy's own country representation remained Russia through the final layer in 97.8% of spillover cases. The model had not erased the fact. It had selected the wrong source when producing the answer.

That distinction separates storage from use. A model can contain the needed information and still fail because its retrieval path points elsewhere. An output-only test cannot identify which part broke.

## Two interventions split the circuit

The researchers tested the early and late stages separately. Blocking the early pointer heads before the edit prevented 1,111 of 1,153 held-out spillovers, a 96.4% rescue rate. Blocking a comparable path only at the late stage repaired 18.3%.

They then steered the final query through four fixed vectors in the three-dimensional sentence-position space. That intervention repaired up to 100% of the synthetic failures. The same vectors could deliberately redirect an answer to the other sentence, providing causal evidence that the subspace controlled source selection rather than merely correlating with it.

The experimental design kept circuit discovery apart from evaluation. A calibration group fixed formatting and the layer at which facts were written. A development group selected heads and fitted the positional space. The researchers froze those choices before evaluating a balanced set of 400 pairs with 800 names that did not appear in the earlier groups.

The two stages also came apart under different editing methods. Weight-editing methods such as ROME, MEMIT and AlphaEdit preserved the two-sentence geometry, so late steering remained effective. A three-shot in-context edit inserted a third sentence and shifted the positions; the fixed late vectors then repaired only 7.2% of failures, while the position-independent early intervention became the stronger one.

## The error crossed editing methods

ROME established that a factual association in a transformer could be changed through a rank-one update to a middle-layer feed-forward module. MEMIT extended that approach to thousands of associations. AlphaEdit later constrained updates to a null space that was meant to preserve unrelated knowledge.

The new study does not show that those methods simply destroyed the neighboring fact. It shows a different failure: the neighbor's representation can survive while the context routes retrieval through the edited entity. The frozen circuit transferred across ROME, MEMIT, AlphaEdit, contrastive activation addition, in-context knowledge editing and plain natural-language updates.

The authors also tested real people drawn from CounterFact citizenship edits. Isolated same-country partners rarely showed spillover. When both people were mentioned together without repeating their country words, spillover rose to between 31.5% and 34.5%, more than twice the rate for different-country pairs. Late steering reduced those failures by 37.1% to 52.7% across 1,755 edits without creating source losses.

The boundary remains narrow. The paper studies country-to-capital prompts, citizenship pairs and models no larger than 32 billion parameters. Its fixed steering vectors depend on short sentence geometry and must be re-indexed when that geometry changes. Multi-relation dialogue, larger models and open-ended generation remain untested.

## A wrong answer can coexist with the right fact

Knowledge editing is often judged by efficacy, generalization and specificity. The edited answer should change, the change should survive paraphrase, and unrelated answers should stay fixed. Shared-source retrieval adds another question: when two facts happen to agree, does the model keep track of which entity owns each one?

The paper's answer is uncomfortable because the original behavior looks perfect. Before the intervention, every route leads to Moscow. The mistake becomes visible only after the two sources cease to agree.

Back at the whiteboard, the researcher draws a small cross through the shared pointer. Amanda's edited arrow still ends at France. Ivy's line still ends at Russia. The model now answers Paris for one and Moscow for the other.

## References

- Fang, J., Jiang, H., Wang, K., et al. (2024). *AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models*. https://arxiv.org/abs/2410.02355
- Huang, Y., He, W., & Cui, Z. (2026). *Right Fact, Wrong Person: Tracing Shared-Source Retrieval Across Model Scales and Architectures*. https://arxiv.org/abs/2612.01038
- Meng, K., Andonian, A., Belinkov, Y., & Bau, D. (2022). *Locating and Editing Factual Associations in GPT*. https://arxiv.org/abs/2202.05262
- Meng, K., Sen Sharma, A., Andonian, A., et al. (2023). *Mass-Editing Memory in a Transformer*. https://arxiv.org/abs/2210.07229


