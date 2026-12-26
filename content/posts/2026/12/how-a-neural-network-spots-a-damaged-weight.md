+++
title = "How a neural network spots a damaged weight"
description = "Berkeley astronomers trained small networks to reconstruct damaged numbers from their neighbours. In simulated faults, they roughly doubled the interval before memory needed refreshing."
tags = ["research", "hardware"]
date = 2026-12-26T04:04:05+01:00
draft = false
+++

A particle passes through a memory chip. A stored bit changes, and the next time a neural network reads that address it gets a different number. The program can finish its calculation and return a perfectly ordinary-looking prediction. On a spacecraft taking a new measurement, nobody has supplied the correct answer against which to check it.

That sequence is the failure Peter Ma and Joshua Bloom of Berkeley’s astronomy department describe in their December account of training networks for use in space. Engineers have long protected memory against radiation. The two astronomers asked what evidence might remain inside a damaged model itself. Could the other numbers in a row of weights tell a processor which entry to distrust, and then help it calculate a usable replacement?

The question has become more immediate as companies design computers for orbit. Ma and Bloom point to NVIDIA’s announcement of a space computing platform with SpaceX. Their own October paper tested much smaller systems. Its most informative result is a time interval. Under the authors’ simulated faults, how long could a quantised network continue to produce predictions within a specified error budget before its memory needed attention?

## A pattern learned before launch

A memory controller and a trained network know different things about the same numbers. A controller equipped with a common error-correcting code can correct one flipped bit in a protected word and detect two. But a particle can disturb a cluster of cells. Stacking memory dies above one another, as in high-bandwidth memory, gives a particle a path through more than one layer. Commodity hardware on small satellites may lack error correction altogether.

The Berkeley method starts earlier, while the numbers are still being learned. Training rewards a network for performing its task and penalises weights and intermediate activations that stray far from a chosen mathematical subspace. This gives neighbouring entries in a vector relationships that will still be available after deployment. The processor can reproduce the basis that defines the subspace without storing another intact copy of the network.

A simple analogy is a column of readings that normally follows a smooth curve. If one reading jumps while the rest still describe the curve, the surrounding readings carry information about the missing value. The researchers impose a relationship during training precisely so that the processor has some basis for making that inference. A network trained freely could use an unusual coordinate for a perfectly good reason. Editing it solely because it looked odd would introduce a new error.

## Why the repair takes two passes

On the first pass, the processor projects the vector into the expected subspace and compares the reconstruction with what it read. A large discrepancy concentrated in a few entries is grounds for further inspection. An ordinary spread of small differences is grounds for leaving the row alone. The comparison can be made while performing a prediction and requires no later observation of what the answer should have been.

It would be tempting to use that first reconstruction as the repaired row. But the reconstruction was calculated from everything in the row, including the damaged entry. Projection mixes the coordinates. A single bad number can therefore contribute a little of its error to several good ones. The first pass has accomplished the useful job of finding a suspect without yet supplying a trustworthy replacement.

In the second pass, the flagged entries contribute less or nothing to the estimate. The surviving coordinates supply the information for reconstruction, and the processor replaces only the suspect values. The difference matters even if both operations are described as projecting onto the same subspace. In one case a bad reading helps decide its own replacement. In the other the estimate comes from the evidence that survived the fault.

## What twice as long means

Ma and Bloom tested six regression benchmarks. Their tolerance was expressed in the increase in root mean squared error, a measure of how far numerical predictions stray from their targets. At a permitted increase of 5%, the median interval between memory refreshes grew to 2.04 times the unprotected interval. The corresponding figure for the conventional code they tested was 1.62. When the tolerance widened to 50%, the two figures were 1.96 and 1.07. These ratios describe a simulation under specified conditions. They cannot tell an operator how many hours a particular satellite can run.

A separate comparison held the trained checkpoint fixed and switched the repair on and off. That separates two possible explanations for better predictions: the network might simply have learned to tolerate faults, or the act of reconstructing values might contribute something further. Switching on the repair reduced the authors’ integrated measure of excess error by roughly another 23%. It matters which number is quoted here. That percentage describes accumulated excess error, while the headline ratio measures time until a chosen threshold.

A flight engineer would still have to decide how often to refresh memory and whether to write a reconstructed value back after using it. The tests do not settle either question, and they leave open how the method scales to larger networks. What changed in the Berkeley experiment was the moment immediately after the memory read. Before a damaged number became part of the next prediction, the rest of its row got a say.

## References

- Ma, P., & Bloom, J. S. (2026). *Hardening Neural Networks for Space*. https://bair.berkeley.edu/blog/2026/12/22/hardening-intelligence/
- Ma, P. X., & Bloom, J. S. (2026). *A Radiation-Hardened, Fault-Aware Quantized Neural Network That Self-Heals*. https://arxiv.org/abs/2610.27621
- NVIDIA (2026). *NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX*. https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex
