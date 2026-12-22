+++
title = "Why a Bird Identifier Called a Dog an Owl"
description = "WingDex’s small model edged out its teacher on bird photographs. Twelve pictures of dogs exposed a different decision, and the developer documented which errors he was willing to accept."
tags = ["research", "projects"]
date = 2026-12-20T03:57:43+01:00
draft = false
+++

A sharper photograph should have helped. The first shot was blurry, and WingDex had identified the dog as an American barn owl with a displayed score of 82%. In a clearer, front-facing shot of the same dog, the score fell to 34%. The owl held on to first place. It was still the only animal the app showed the tester.

The two pictures appear in a September bug report on John Lian’s bird identification app. In December, Lian published the story of building its on-device classifier. His small model narrowly beat a much larger teacher in his comparison on Cornell’s NABirds collection. The bug report records a failure that the Cornell test had no reason to catch. Everyone who assembled that collection had already made the first decision for the computer: the photograph contained a bird.

## What the bird test asks

Cornell describes NABirds as a collection of about 48,000 annotated field photographs. A species can have more than one visual category. Males, females and juveniles of the same species can look sufficiently different to warrant separate annotations. That is a hard and useful test. A system that succeeds has learned to recognise meaningful differences between animals that a casual photographer might struggle even to tell apart.

Lian made the task harder in a particular way. Although his evaluation covered 401 North American species, he let both models choose from 11,167 names in a worldwide list. Restricting the menu to the North American species in the test would have given the models information the app would lack in ordinary use. On that larger menu, WingCLIP-0.3 put the right bird first 86.8% of the time. BioCLIP-2 scored 86.3%. Neither result measures the original paid API that Lian wanted to replace.

Making a menu longer is one way of making a question harder. Letting someone reject the entire menu is another. Add ten thousand bird names and the two photographs of the dog still have exactly the same problem. There will always be a highest-ranking bird. A ranking tells the application which label came closest. It cannot by itself tell the person holding the phone whether any of the labels belongs on the photograph.

## A smaller model for a narrower job

The teacher, BioCLIP-2, represents many kinds of life. Lian needed a student that would run on a phone and do one part of that job well. Knowledge distillation gives a smaller model examples of what a larger one produces. Earlier work on the method found that a large gap in model size can make the transfer difficult. The researchers tested an intermediate model, an assistant large enough to learn from the teacher and small enough for a still smaller student to imitate.

WingDex used an intermediate student too, and gave it something beyond the teacher’s answers: labelled bird photos. The final student contained 38.7 million parameters against the teacher’s 304 million. The numerical comparison sounds like a verdict on which model is better until one remembers what disappeared from the exam. A naturalist who wants help identifying a fish or a plant cannot infer much from a bird specialist’s half-point lead.

One other choice matters to anyone trying to read the score. Photographers often take several frames of the same sighting. If one goes into training and its near-identical neighbour goes into validation, a model can look good at recognising a new animal while recognising a familiar picture. Lian kept whole sightings together when dividing his iNaturalist images. For the reported final comparison he used Cornell’s separately curated photographs. Those measures protect against an easy version of the bird question. They leave the dog question open.

## Twelve photographs outside the test

The tester tried twelve dog pictures on the beta app. It rejected four and reported birds for eight. All eight wrong answers were owls, spread over four species. Some scores were low enough for the interface to colour them red. The warning changed the colour of the answer without changing what the person saw in the results list. The report asked whether one weak candidate ought to be shown at all. Twelve photos cannot estimate an error rate across everyone’s camera rolls, but they make that product question concrete.

Lian describes training a small additional classifier to recognise inputs that do not contain a bird. It uses image representations the app already computes. The remaining choice is where to put the threshold. A stricter rule could spare more dog owners a surprising identification and also discard a real bird photographed at a bad angle. Those mistakes cost different people different things. Someone reviewing hundreds of sightings may prefer to correct the odd dog rather than lose the only photograph of a species they saw that day.

The developer answered the tester on September 13. He had tuned the filter to let about a fifth of non-bird pictures through while rejecting fewer than half a percent of legitimate bird pictures. He did not expect to adjust it then. The figures describe his intended operating point, not an assurance about every breed of dog. The issue is closed. Attached to it are the two versions of the same animal: blurred, 82%; sharp, 34%; an American barn owl both times.

## Sources

- https://github.com/jlian/wingdex/issues/387
- https://johnlian.net/posts/wingdex/
- https://dl.allaboutbirds.org/nabirds
- https://arxiv.org/abs/1902.03393
- https://github.com/inaturalist/inaturalist-open-data
