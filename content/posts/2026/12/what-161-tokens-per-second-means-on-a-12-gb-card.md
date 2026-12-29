+++
title = "What 161 tokens per second means on a 12 GB card"
description = "A developer published six configurations of a local Qwen model on one RTX 3060. The comparison changes when the draft model stays the same or the copying tasks come out."
tags = ["hardware", "models", "projects"]
date = 2026-12-29T04:08:12+01:00
draft = false
+++

The machine in KyokoTanaami’s benchmark log has a 12 GB RTX 3060, 24 GB of ordinary memory and a SATA solid-state drive. After a warm-up of eight tokens, it received sixteen requests. Four asked the model to copy. On those four requests the machine generated more than 388 tokens per second. Take them out of the run and its rate was just under 135.

Both numbers belong to the same run of the same model. Put the requests back together and the figure is 160.83. That is the number at the top of the strata-relic repository, a Windows adaptation of the Strata inference engine. The author published the request mix and the comparison runs. Between them they answer a question a single tokens-per-second number cannot settle: what would someone actually have to run to see that speed?

The model is Qwen4-35B-A3B. Its sparse architecture calls on a subset of its expert networks for each token, but the computer still needs somewhere to keep the parts it might use next. On this machine those parts compete for space across graphics memory, system memory and disk. The patch changes which experts stay close to the GPU, how the program reads rows of a lookup table from the SSD and when it starts the next read. Time spent waiting for a row matters even if the arithmetic that follows is fast.

## Why copying changes the result

The engine can use a small draft model to propose several tokens for the larger model to verify. When the proposal is good, one verification step can accept multiple tokens. Copying gives the engine a particularly favourable opportunity. A stretch of text that matches an earlier passage supplies a candidate continuation. The server checks the match and can extend a fully accepted one to a window of 64 tokens. It backs off after a failed match.

The patch notes record what happened inside the four copy requests. Their verification steps took an average of about 56 milliseconds. That may sound slow for someone watching text appear, until one sees how much text each step returned. The notes report more than twenty tokens per step on average for wide copying. A person waiting for an original answer cannot assume that its next sentence will contain a long stretch the machine has already seen.

The test also included code, prose and research prompts under four sampling profiles. The published pooled rate divides total generated tokens by total decoding time. It does not include the time a user might spend loading the model or waiting for the prompt to be processed. The patched build produced 7,168 scored tokens. One stock comparison stopped five tokens earlier when the model naturally ended a prose answer. That small discrepancy is visible in the table because the builder left the token counts beside the rates.

## Three comparisons on one desk

The headline improvement of 57.2% compares the patched engine with stock Strata 0.2.37 using its default draft configuration. That stock run reached 102.34 tokens per second. It used the RadixArk drafter, while the patched run used Dari. Someone deciding whether to install the whole bundle may care about exactly that comparison. Someone trying to identify the effect of the engine changes has another variable to account for.

KyokoTanaami also ran the stock engine with Dari. The two Dari runs used the same confidence setting and several matching memory settings. The unmodified engine now reached 114.59 tokens per second. Against that baseline the patched engine’s advantage was 40.4%. One difference remained deliberate: the custom builds kept some frequently used lookup data in ordinary memory. That placement is part of the change a user gets with the patch.

The builder then disabled drafting and verified that neither plain run proposed or accepted any draft tokens. On the code, prose and research comparison, the stock engine returned 77.10 tokens per second and the custom engine 87.52, an improvement of 13.5%. There is still a gain when the little proposer does no work at all. The test does not divide the rest of the difference neatly among individual changes, because memory placement, verification and the choice of proposer interact.

There is a further wrinkle for anyone comparing screenshots. The public benchmark entry and some of the long-context tests used an earlier development build that scored 157.96 tokens per second on the pooled workload. The later patch reached 160.83. The repository identifies which build produced each result. A row from one cannot establish that the other achieved the same accuracy or the same speed at a different context length.

For the owner of another 3060, the most informative result may be a few columns to the right of the headline. On this particular machine, a user asking for code, prose and research text would see a comparison of 106.59 against 127.45 tokens per second with Dari. A user copying a long passage has a different column. Both can now point to the requests their number came from.

## References

- KyokoTanaami (2026). *Five configurations on the same 32K workload*. https://github.com/KyokoTanaami/strata-relic/blob/main/benchmarks/stock_vs_custom/SUMMARY.md
- KyokoTanaami (2026). *Patch notes*. https://github.com/KyokoTanaami/strata-relic/blob/main/patches/PATCH_NOTES.md
- KyokoTanaami (2026). *strata-relic*. https://github.com/KyokoTanaami/strata-relic
