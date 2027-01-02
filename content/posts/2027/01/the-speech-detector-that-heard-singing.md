+++
title = "The speech detector that heard singing"
description = "An 18 KiB detector beat a neural model on one speech test and lost on real recordings. A clean voice mistaken for singing showed its authors exactly what to change."
tags = ["research", "projects"]
date = 2027-01-02T04:05:09+01:00
draft = false
+++

A clean voice recording gave the detector more trouble than a noisy version of the same material. On the clean sample, the program marked speech only 15.3% of the time. Its strongest competing explanation was singing. The researchers could see the numbers that had led there, so they tried an experiment that would be difficult with a sealed speech service. They kept the clean example and exchanged selected measurements with measurements from the noisy one.

Jiasheng Zhuang, Yuan-Hang Zhang and Xinghan Chen describe the experiment in a December preprint about code-vad, a streaming voice activity detector. Its job is one of the least visible in a voice interface. Before a recogniser can turn a sentence into words, something has to decide which parts of the incoming stream might contain someone talking. Code-vad makes that decision in ten-millisecond frames using a C library that occupies 17.9 KiB after stripping. A system can run it without loading a neural-network runtime.

## Ten milliseconds at a time

The gate has two ways to go wrong. Open it for background noise and the next part of the system has to process sound nobody meant as an instruction. Close it while someone is speaking and the recogniser may never receive the missing syllable. A team can reduce one error simply by tolerating more of the other. That makes a bare claim about accuracy hard to interpret. It matters where the team put the threshold and what sounds were playing when it measured the result.

A simple volume threshold would have a particularly bad time with a whisper and a loud fan. The authors instead describe a sound through patterns that change at different rates. They measure aspects of pitch, harmonic structure and motion in the signal, then combine the measurements before comparing them with acoustic classes. The classes give the program more than a single picture of what talking ought to sound like. Quiet speech, reverberant speech and a dialogue can arrive at the same final decision by different routes.

There are thirteen classes in the fitted stage, six for talking and seven for other sounds. The latter include singing, laughter, music and hum. This is a decision about what the application wants to hear. A singer and a speaker both use a human voice. A system waiting for the start of a spoken turn has a reason to treat them differently. In the clean recording that opened the experiment, it was precisely this distinction that the classifier got wrong.

The implementation is small enough to invite a misleading shortcut in describing it. There is learning here. The program carries 857 fitted parameters, even though its signal processing is readable C and there is no neural network to run. The useful engineering distinction is what has to ship alongside the application. In the paper’s size comparison the stripped library is less than one hundredth the size of the Silero v5 weights alone. Comparing whole installations gives a different ratio because a neural runtime can be shared with other parts of an application.

## The ranking changes with the recording

The authors compared their detector with Silero v5 and TEN VAD, two available systems for the same job. On their development split they set the comparison at a common miss rate of 5%. At that point code-vad had a false-alarm rate of 7.8%, Silero about 8.9% and TEN about 25%. A developer who cares about the amount of unwanted audio passed downstream can understand that measurement without knowing the internals of any of the three programs. It answers a specific question at a specific operating point.

The development split had also helped the authors tune the system. A sealed hold-out evaluation was pending. On real-world recordings another measure, the area under the receiver operating characteristic curve, put Silero ahead at 0.902 against 0.850 for code-vad. This measure looks across thresholds. It asks how reliably a score can rank a speech example above a nonspeech one. A well-chosen threshold on familiar data and good separation across a different collection of sounds are two distinct achievements.

A whisper provided another way to see the cost of improving a headline number. In one experiment the researchers gave all thirteen classes equal prior weights instead of using their training shares. Whisper recall rose from 0.336 to 0.819. At the same time the detector more often mistook laughter for talking and more often opened during the pauses in a whisper. Changing all thirteen starting weights together does not identify which single weight was responsible. It does show how an apparently welcome gain can become audible elsewhere.

## Two cues together

For the troublesome clean voice the team could do something more selective. They divided the measurements into groups and substituted them one group at a time. Borrowing only the motion measurements from the noisier version raised the proportion marked as speech to 58%. Borrowing pitch and harmonic measurements alone actually pushed it down to 10.7%. A person looking for the one bad feature might have stopped there and ruled out pitch as a promising place to look.

Then they substituted motion and pitch-related measurements together. The proportion marked as speech reached 100% in that example. The intervention did not turn the noisy recording into a better microphone or the small detector into the winner on real-world audio. It located the interaction that had mattered in one reproducible mistake. On the original record the program’s strongest vote had gone to singing. With the two groups exchanged, the strongest vote went to speech with reverberation.

## References

- Silero Team. *Silero VAD*. https://github.com/snakers4/silero-vad
- TEN Framework. *TEN VAD*. https://github.com/TEN-framework/ten-vad
- Zhuang, J., Zhang, Y.-H., & Chen, X. (2026). *code-vad: Explainable Pure-Code Streaming Voice Activity Detection in 18 KiB of C99*. https://arxiv.org/abs/2612.49265
- Zhuang, J., et al. (2026). *code-vad*. https://github.com/cnbeining/code-vad
