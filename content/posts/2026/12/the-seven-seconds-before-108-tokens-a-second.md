+++
title = "The Seven Seconds Before 108 Tokens a Second"
description = "A developer ran Mistral’s 95B model on one RTX 3090. The benchmark records show why the wait for the first word tells a different story from the speed of the next 128 tokens."
tags = ["models", "projects"]
date = 2026-12-19T04:05:13+01:00
draft = false
+++

In the test that made the front page of Hacker News, the computer had to read a passage before it could write a word. Someone had repeated the passage until it filled 4,096 tokens. The machine was a Windows desktop with a single RTX 3090. The builder, who publishes as V3sr, reported 107.92 tokens per second for the answer. The time spent reading the question was outside the measurement.

That exclusion is documented in the project’s benchmark table. So is a second figure, further down the same page. The fastest generation setup in the first version read input at 576 tokens per second. Divide the passage by that rate and the machine spends a little over seven seconds reading. Generating 128 tokens at the advertised rate would then take about 1.2 seconds. Those calculations illustrate the two kinds of wait; they are not an independently timed end-to-end run.

## Where the other weights live

Mistral 5 Nano has 95 billion parameters. The version used for much of the testing occupies 49.72 GiB. The graphics card has 24 GB of memory. A reader looking at those numbers could reasonably wonder whether the builder had left a second graphics card off the equipment list. The part that makes the experiment possible is on the other side of the connector: 64 GB of ordinary system memory, of which about 44.6 GiB holds the model’s expert weights.

A mixture-of-experts model chooses which experts to use as it works through a token. The whole collection must be available somewhere. Only the chosen subset needs to participate in a particular calculation. The project keeps a cache on the GPU and leaves the rest in system memory where it can be fetched. This trades the question of total graphics memory for a more immediate one: will the right weights be on the card by the time the calculation reaches them?

The router knows which experts it has selected before another part of the computation has finished. The patch uses that interval to start a transfer over PCIe. The developer’s comparison kept the cache hit rate at 85.24% on both sides. Generation rose from 62.95 to 69.64 tokens per second with prefetch enabled. The improvement is informative precisely because the cache did not become more accurate. The machine got more of the waiting done while it had something else to do.

## Three rates for three users

The headline figure is the median of three short generations. The project also reports 158.34 tokens per second on a warm code edit and 209.08 with eight simultaneous requests. Those are answers to three different questions. A programmer editing familiar code can benefit from repeated sequences and a warm cache. Someone serving eight people wants to know the total amount of work the machine can deliver. The last figure adds up all eight users’ output before dividing by elapsed time.

Even on the same desktop, a different document changes the result. At a context length of 32,000 tokens, the newer patch raised generation speed from 67.63 to 79.33 tokens per second. Its larger improvement was in reading: prompt processing ran 3.6 to 4.2 times faster across the tested lengths. A developer pasting a long file to ask for a short answer may notice that improvement more than another ten tokens per second once the answer starts scrolling.

There is a cost to some of the shortcuts. A draft can propose several tokens that the target model checks. When it rejects a proposal, the program must restore the state that belonged to the accepted prefix. The project rolls that state back in place. Its records include changes that failed to pay off: one draft configuration at 32K reduced acceptance from 69.48% to 58.55%. A proposal that the target subsequently rejects still consumed time to produce and check.

## What the output checks establish

A fast model that silently changes an answer poses a harder reporting problem than a slow one. The developer tested how closely the model’s next-token probabilities followed a reference on 32 chunks of WikiText-2, each 512 tokens long. The reported average divergence was 0.00211 for Q8_0 and 0.00475 for Q6_K. These describe agreement on a particular body of text. Neither value tells a reader how well the model will edit a difficult program or follow instructions in a long conversation.

The project also records what it did not check. Eleven of twelve configurations in one matrix lack saved output hashes. All twelve recovered a designated substring placed halfway through a context. The one excerpt preserved in the record contains extra text. Recovering a needle shows that it was accessible. Comparing complete outputs would answer the different question of whether an optimisation left everything else intact as well.

For someone trying to repeat the measurement, the public notebook is an invitation with a qualification. It targets a 96 GB RTX PRO 6000 Blackwell. The benchmark was run on the 3090 with a specific llama.cpp revision and a separate patch. A notebook run can demonstrate the software, but a much larger card changes the very memory constraint that made the desktop result interesting. Back at the original machine, the benchmark table still has two places to look: the line for how fast the answer appeared and the line for how long the passage took to read.

## Sources

- https://github.com/V3sr/chonk.cpp
- https://github.com/V3sr/chonk.cpp/blob/main/docs/receipts/rtx3090_arm_e_100tps_finisher_receipt.json
- https://github.com/ggml-org/llama.cpp/pull/35028
