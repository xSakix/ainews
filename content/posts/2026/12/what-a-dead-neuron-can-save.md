+++
title = "What a dead neuron can save"
description = "Aktor Lab counted inactive neurons in a 240.53 GiB model checkpoint. How much space a user can reclaim depends on one awkward question: must every expert have the same width?"
tags = ["hardware", "tools"]
date = 2026-12-23T04:07:18+01:00
draft = false
+++

Layer 16 stood out in the audit. In that part of Mistral’s NemoChonk-Flash preview, Aktor Lab measured 75.46% of the expert neurons as exactly inactive. Across all 36 layers it examined, the figure was 17.48%. Someone deciding whether the model will fit on a machine now has two quite different percentages and still lacks the number that matters: how many bytes the software on that machine can leave out.

Lasse and Niklas Lenz published the audit with weight-xray, a Python tool that can inspect a public model without first storing hundreds of gigabytes on disk. A checkpoint is the collection of numerical weights a program loads to run a trained model. Large ones are divided among files. The header tells the scanner where a tensor starts, what shape it has and what kind of numbers it holds. With a server that accepts requests for byte ranges, the scanner can ask for that part of the file.

## Which zeros count?

One zero in a column usually saves nothing. Consider a column of weights that carries the output of one intermediate neuron into the next calculation. If every entry in the column is zero, every possible value of that neuron makes the same contribution downstream: zero. Removing that contribution can preserve the calculation. If even one entry survives, the same argument no longer works. A file can contain a great many zeros scattered across its columns without offering a single complete column to remove this way.

There is even a trap in the word zero. Some formats distinguish positive zero from negative zero in the stored bits. Both contribute zero when multiplied by an ordinary finite activation. A scanner looking only for an all-zero bit pattern misses the negative ones. For formats that permit both signs, weight-xray accounts for that encoding before deciding whether a column is empty. It also labels estimates obtained from samples. A sample can make an audit affordable, but it does not turn the part that was never read into an observation.

The authors give a control that makes the distinction concrete. Their audit of a DeepSeek checkpoint counted 11.66% ordinary zero four-bit values and zero dead neurons among the 368,640 examined. In the smaller NemoChonk-Nano preview, meanwhile, the quick sample suggested about 3.39% dead neurons. The exhaustive count across 28 layers came to 1.90%. A developer who multiplied the file size by the first percentage would already be working with the wrong estimate, even before considering the file layout.

## The widest expert sets the size

Imagine two experts that start with eight columns each. One can give up four columns and the other can give up only one. Packing each separately would leave four columns in the first and seven in the second, eleven altogether. A loader that expects the same width for both needs space for seven columns twice. It can recover two columns out of sixteen, even though the count of individually removable columns was five. The arithmetic explains why the number in the scanner’s report can be right and still overstate what an existing installation can save.

Real implementations also round widths up to a multiple that their kernels can handle efficiently. For the Flash preview, the authors estimate a saving of 35.10 GiB if each expert can shrink independently and widths need no rounding. Requiring multiples of 128 reduces the estimate to 34.27 GiB. Keeping that alignment and requiring a uniform width leaves 17.63 GiB. For someone using a stock inference engine, it is the last figure that comes closest to the available option. All three are layout calculations for the same checkpoint.

The alternative is to keep a record of where each expert begins and how wide it is. Weight-xray can write that record alongside the compacted weights. Reading it requires an engine that understands the arrangement. A smaller file on disk does not by itself make a stock installation accept it. Nor does its size determine how much memory a long conversation will consume. The data a running model retains about earlier tokens occupy memory in addition to the weights.

## What the smaller file passed

The project includes another revealing test on an eight-billion-parameter NVIDIA model. This time the authors allowed weights very close to zero to qualify. That changes the claim. An exactly vanishing contribution can be removed by reasoning about the calculation. A tiny contribution is still a contribution, and its importance depends on the inputs. The project’s verifier compares sampled blocks on synthetic inputs. It does not run the entire model through an end-to-end language benchmark.

In the recorded test, allowing different widths by layer saved about 0.145 GiB. Keeping the same width throughout saved nothing because some later layers needed all their original columns. The block comparisons passed the project’s numerical checks. The final hardware estimate in the report is easy to overlook: before pruning, the suggested card for the specified 128K context had 24 GB of memory. After pruning it still had 24 GB.

## References

- Aktor Lab (2026). *Weight-xray audit and pruning results*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/README.md
- Aktor Lab (2026). *Checkpoint pruner*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/weight_xray/pruner.py
- Aktor Lab (2026). *Pruner and structural verification tests*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/tests/test_pruner_v040.py
