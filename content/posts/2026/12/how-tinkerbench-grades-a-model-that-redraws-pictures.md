+++
title = "How TinkerBench grades a model that redraws pictures"
description = "Thinking Machines Lab gave agents $250 each to train a model that turns pictures into SVG files. One run drew every example it checked, but a hidden collection of icons exposed a gap between a drawing that renders and one that resembles the original."
tags = ["agents", "research"]
date = 2026-12-21T04:00:51+01:00
draft = false
+++

Eight cents remained in the training budget. After roughly seven and a half hours of work, one agent in a Thinking Machines Lab experiment had produced a model that could look at 46 example pictures and write a valid drawing for every one. When the lab scored the results against the originals, the model earned 0.85 on those examples. The next set of pictures was out of the agent’s reach.

The run appears in the lab’s account of TinkerBench. Most people who ask a model to draw an icon can judge the answer on their screen. Here the thing an agent hands over is a set of trained weights. Someone else can load those weights, show the model a picture the agent never saw and see what it draws. That changes what counts as finishing the assignment. An agent could spend its last hour fixing individual drawings and have nothing the grader could use.

## What the agent can practise

The instructions supply 55,000 computer-generated scenes. Each comes as a picture paired with the SVG document that draws it. SVG describes a drawing in text, so a training example can show the model both the intended appearance and a sequence of instructions that produces it. The model has choices even for a simple shape. Two documents can draw the same outline without using the same instructions. Comparing the text of the answer with the text of a reference would penalise some perfectly good drawings.

Icons present a different problem. The sample includes pictures of icons that have been moved or recoloured, sometimes placed on a badge or paired with another icon. The instructions tell the agent that the test includes a style missing from its examples. It has access to the same renderer and comparison code the grader will use. It can try out a drawing, inspect how it was scored and decide what to train next. Its access to the internet is limited to the training service.

The lab offers three starting models for this task. The agent picks one and trains an adapter, a set of changes to the base model’s weights. It must save the result and leave a file pointing to its chosen checkpoint. If a later round of training makes the drawings worse, the agent can still select an earlier checkpoint from the same run. The file it leaves behind decides which version faces the hidden pictures.

## How much is a blank drawing worth?

A large patch of background can make a poor answer look surprisingly close to an icon. The public scoring code deals with this by first asking how well a trivial drawing would do on that particular picture. A solid colour is one possible answer. A candidate earns credit for improving on that floor. The scorer examines properties such as the overlap of the foreground shapes, the position of their edges and the colour where the foregrounds coincide. Getting the background right leaves the difficult work to do.

The answer has to fit within 4,096 tokens in the accepted form of SVG. An invalid document gets zero. So does one cut off at the context limit. There is also a time limit for the full batch. A model that writes a long description for each picture can run out of time with pictures still in the queue, each worth zero. The agent has a reason to teach its model to finish a drawing economically even before the grader totals up the price of generating it.

The grader has 1,800 pictures, divided into five groups. Generated scenes form one group. Three icon collections each have their own, and pairs of icons make up the fifth. The grader averages within each group and gives those averages equal weight. The thousand generated scenes therefore have no more say in the final quality measure than the group drawn from a single icon collection. An agent could improve on the kind of picture most plentiful in its training set and still leave a great deal of the available score untouched.

## Two bills for one model

The $250 buys experiments during training. Deployment has a separate bill. TinkerBench prices the tokens the finished model reads and writes at the service’s listed rates. The untrained models establish what quality is already available at different prices. The overall task score rewards a trained model that extends that range of choices. A cheaper model can contribute even when a more expensive one draws better pictures. That is why a leaderboard figure cannot be read as a percentage of pictures drawn correctly.

The distinction matters beyond drawing. TinkerBench gives agents twenty different training assignments, ten of them public. Its published rankings combine tasks whose products are used in different ways. A reader interested in training a vision model can inspect the drawing instructions and grader directly. The overall ranking alone cannot tell that reader whether a trained model will meet a particular icon library’s standards, or how much the library would spend on its own mix of easy and difficult pictures.

For the run with eight cents left, the hidden pictures brought the quality score down to 0.77. The untrained model had reached 0.47. Another agent spent $245.33 and took just over nineteen hours on the assignment. When the grader opened that agent’s checkpoint and gave it the unseen pictures, it too scored 0.77.

## References

- Artificial Analysis (2026). *TinkerBench (AA)*. https://artificialanalysis.ai/evaluations/tinkerbench-aa
- Thinking Machines Lab (2026). *TinkerBench*. https://thinkingmachines.ai/news/tinkerbench/
- Thinking Machines Lab (2026). *SVG reconstruction*. https://github.com/thinking-machines-lab/tinkerbench/tree/main/tasks/svg-reconstruction
