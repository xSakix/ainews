+++
title = "Why seven GPUs waited for the eighth"
description = "Engineers running vLLM on AMD hardware nearly rewrote the code that exchanges data between GPUs. Counting the bytes sent them looking for the delay somewhere else."
tags = ["hardware", "tools"]
date = 2026-12-22T04:09:17+01:00
draft = false
+++

In the first traces from an eight-GPU server, the engineers had every reason to circle the same block on the screen. The operation that combined results from the eight devices occupied roughly half of a step that processed incoming text. One participant spent about twice as long in that operation as another. The team was close to rewriting it when someone did the cheaper experiment. They worked out how much data the hardware actually had to move.

The operation, called all-reduce, is a meeting point in a distributed calculation. Each device has computed part of a result. All of them need the combined value before they can proceed. A profiler can record when each device enters and leaves that part of the program. It can therefore tell the truth about elapsed time even when the most obvious explanation for that time is wrong. The first device to finish its own work might spend the longest time in the operation precisely because it was fast.

## What could the links carry?

For a batch of 4,096 input tokens, the team estimated about 39 megabytes of traffic for a two-pass exchange. That gave the communication hypothesis a generous allowance. The estimate used a wider representation than the quantised one in the trace. In a clean test on the same system, the exchange sustained between 150 and 240 gigabytes per second. Take the slower figure, divide 39 megabytes by it, and the time spent moving the bytes comes to about a quarter of a millisecond.

What the engineers had to explain was a 7.81-millisecond difference in arrival times. Starting a collective operation takes time too, and an estimate from a clean run cannot specify the duration of a busy one to the microsecond. But the discrepancy was about thirtyfold even at the slower transfer rate. Rewriting the transfer code could shave a fraction off the smaller number. It offered no explanation for the larger one. The next measurement needed to include what happened before the devices reached the exchange.

The team issued the same serving command twice. GPU compute time per iteration agreed to within 0.7%. Yet the server handled 53.3 requests per second in one run and only 42.9 in the other. In the slower run, all eight devices sometimes sat idle for 130 to 160 milliseconds. A slow link between two busy GPUs would have been one kind of engineering problem. Eight idle GPUs with the CPU responsible for handing them their next jobs called for a different test.

## When the CPU has to launch each step

Some input shapes followed a sequence of operations already captured in a HIP graph. That lets the runtime submit the sequence together. Other shapes fell outside the graph. For those, the CPU had to submit a longer series of individual operations. Competing work on the host could interrupt that series. The delay then surfaced under the name of the next operation that required every participant to be present.

On a host free of the competing workload, the longest such gap was 2.7 milliseconds. The engineers also changed the GPU kernels used for some operations. The arrival gap in the example iteration fell from 7.81 milliseconds to 0.017. Widening graph capture reduced the remaining variation further, although it barely changed cumulative time on the slowest participant in that measurement. Each comparison answered a different question. Adding the savings together would count some of the same time twice.

Only then did the engineers have a steady enough trace to see where the GPU itself was spending time. The expensive work was multiplying matrices for the experts in gpt-oss-120b. Processing a long input gathers many tokens together. Generating the next token can leave fewer rows of work available at once. A layout that pays for itself on a large multiplication may impose enough padding on a smaller one to make it slower.

## The price of using eight devices

The implementation changes are visible in two places. AMD’s AITER library gained tuned configurations for the matrix operations. In vLLM, the choice of layout for the scale values now depends on how many devices split the model. In 23 of 28 tested configurations using four or eight devices, the simpler strided layout won. The more elaborate layout still had uses when the calculation was split less finely. Keeping the decision in one place also kept the weight loader and the code consuming those weights in agreement.

A published baseline covered 32 configurations for this model and hardware. Against those matched runs the complete set of changes increased throughput by a geometric mean of 63% on a workload with equal input and output lengths, and by 48% with a much longer input. The comparison says what happened to requests through the whole system. It cannot assign a share of the improvement to an individual change, much less promise it for a different model.

One final comparison was especially relevant to whoever would pay for the machine. At 256 concurrent requests with the longer input, one eight-GPU instance handled 1.28 times as much traffic as one four-GPU instance. It took twice as many GPUs to do it. Divide by the number installed, and each GPU in the larger instance delivered 64% of the throughput of one in the smaller instance. The eight cards that had looked stuck together in the first trace could also serve customers as two groups of four.

## References

- AMD Team (2026). *When the Trace Blamed All-Reduce*. https://vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce
- ROCm contributors (2026). *Tuned configuration and dispatch for MoE matrix multiplication*. https://github.com/ROCm/aiter/pull/3428
- vLLM contributors (2026). *Hybrid CDNA4 swizzle gate for A8W4 MoE*. https://github.com/vllm-project/vllm/pull/44804
